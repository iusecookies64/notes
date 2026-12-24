> [!info] Lean Exam Briefing
> **The Big Picture:** Risk measurement means nothing unless it drives decisions—Week 13 turns Credit VaR and tail losses into an internal currency (**economic capital**), a profit scorecard (**RAROC**), a loan-pricing rule, and a realistic repricing strategy that accounts for borrowers walking away.
> **Read Time:** ~7 min | **Full Deep-Dive:** [Open Original Note](<../../Trimester 4/Financial Risk Analytics/Week 13 - Risk Pricing, RAROC and Economic Capital Modelling.md>)

# The Big Picture: What This Week Is Really About

Imagine running a bank where one lending desk hands you \$10 million in profit and another hands you \$8 million. Which desk manager gets the bigger bonus and more money to lend next year? If you instantly picked the \$10 million desk, congratulations—you just accidentally encouraged your staff to take massive hidden tail risk. Because what if that \$10 million desk tied up four times as much safety cushion as the \$8 million desk to survive a recession?

That exact headache is what Week 13—the capstone of the entire course—is built to solve. In Week 12, you learned how to measure terrifying portfolio downturns using Credit VaR, CreditMetrics, and CreditRisk+. Surviving downturns, though, is only half the job. A bank also has to decide **what interest rate to charge**, **which business lines deserve scarce shareholder equity**, and **whether raising rates will actually make money once real customers start defecting to competitors**.

The story unfolds in three clean chapters that lock together like gears. First (**13.1**), you learn to score every division on return *per dollar of risk cushion* using **RAROC**, and flip that formula backward to price loans properly. Next (**13.2**), you open the hood on that denominator—figuring out how to estimate, standardize, aggregate, and fairly split **economic capital** across very different risk types (market, credit, operational, and business). Finally (**13.3**), you step into the applied Python lab to fix a classic textbook blind spot: assuming borrowers passively swallow every rate hike you throw at them.

```mermaid
flowchart LR
    A["Risk Models (Market, Credit, Op, Business)"] --> B["Standalone EC (1-yr, alpha)"]
    B --> C["Aggregation (Copula / Hybrid)"]
    C --> D["Allocation (Proportional / Euler)"]
    D --> E["Risk-Based Pricing & RAROC vs. Hurdle"]
    E --> F["Acceptance-Aware Repricing Lab"]
```

---

# 13.1 Risk Pricing and RAROC

## Why Raw Profit Lies (and What Capital Actually Means)

In everyday speech, "capital" sounds like cash sitting in a vault or physical buildings. In banking, **capital** means the thin layer of **shareholders' equity** on the balance sheet that absorbs unexpected defaults *before* depositors or bondholders lose a dime. Because banks fund most loans with deposits and borrowed debt, equity is scarce and expensive.

Rewarding raw accounting profit creates a **principal–agent distortion**: managers chase high-yield, crash-prone loans to inflate short-term bonuses while hiding **capital intensity** (how much equity cushion each dollar of profit consumes). Banks fix this with **Risk-Adjusted Performance Measurement (RAPM)**—judging profit relative to the risk cushion required to earn it.

Before building the scorecard, keep three versions of "equity" straight:
- **Book (accounting) equity:** Historical ledger leftover (Assets minus Liabilities)—backward-looking and blind to tail risk.
- **Regulatory capital:** The statutory minimum safety floor demanded by supervisors (like Basel) using standardized rules.
- **Economic capital (risk capital):** The bank's *own* statistical estimate of the equity cushion needed to absorb **unexpected losses** beyond routine average defaults over one year at a chosen confidence level (such as $99.9\%$ or $99.97\%$). Think of it as the bank's **internal currency for risk-taking**.

## RAROC: Profit Per Dollar of Risk Cushion

The flagship RAPM metric is **Risk-Adjusted Return on Capital (RAROC)**:

$$
\text{RAROC} = \frac{\text{Revenues} - \text{Costs} - \text{Expected Losses}}{\text{Economic Capital}}
$$

In plain English, this just says: *take interest and fee income (minus funding and operating costs), subtract the routine defaults you already expect to happen, and divide what is left by the safety cushion locked up for surprise crashes.* Routine **expected losses** ($\text{EL}$) are treated like an ordinary cost of doing business—funded out of annual revenue via **loan loss provisions**—not as an equity hit.

Once you get a percentage (say $20\%$, meaning \$0.20 of expected net profit per \$1.00 of risk capital), you test it against a **hurdle rate**—the bank's minimum acceptable return, tied to shareholders' **cost of equity**. Beat the hurdle and you *create* shareholder value; fall below it and you *destroy* value, even when raw accounting profit looks positive. In the classic two-unit example (hurdle $10\%$), Unit A earns \$10M on \$200M of capital (**$5\%$ RAROC**, destroying \$10M of value), while Unit B earns \$8M on just \$50M (**$16\%$ RAROC**, creating \$3M of excess value)—completely flipping the raw-profit ranking.

> [!note] Textbook Nuance: RAROC vs. RORAC
> Strictly speaking, adjusting the *denominator* for risk while keeping unadjusted expected profit on top makes this metric **RORAC** (Return on Risk-Adjusted Capital). In real-world banking, however, everyone universally calls this formula **RAROC**.

Banks compute RAROC across two timeframes: **ex-ante** (forward-looking, used before lending for pricing and budgeting) and **ex-post** (backward-looking, used after the year closes for accountability and bonuses). Comparing the two creates a diagnostic feedback loop to spot model errors or execution slippage. Just avoid a classic governance blunder: never shut down a business line after one ugly **ex-post** year (like a temporary rate shock). Strategic exits must follow **multi-year trends and normalized ex-ante RAROC**.

## Building the Numbers, Adding a Capital Credit, and Beating Old Metrics

From a loan desk's perspective, you build RAROC in four steps: subtract **cost of funds** from the borrower's rate to get the **spread** (note: in lending, *spread* means loan rate minus funding cost—distinct from bond/CDS yield spreads or bid–ask spreads, and $1\%$ equals $100$ **basis points**, or `bps`), subtract **expected loss** ($\text{EL} = PD \times LGD$ as a percentage) for expected contribution, subtract operating/admin costs for expected profit, and divide by $\text{EC} = \text{VaR}_\alpha - \text{EL}$.

Because that equity cushion doesn't sit under a mattress—it is parked in safe government T-bills—banks often add a **capital credit** ($r_f \times \text{EC}$, an income addition unrelated to borrower creditworthiness) to the numerator. Algebraically, that just bumps *every* unit's RAROC up by the constant risk-free rate $r_f$. The golden rule: whether you calculate RAROC pre-tax or post-tax, with or without $r_f$, apply the **exact same convention across every unit** and match the hurdle rate.

Here is why RAROC replaced older ratios:

| Metric | What It Measures | Credit-Risk Blind Spot | How RAROC Fixes It |
| :--- | :--- | :--- | :--- |
| **ROE** | Net income ÷ book equity | Ignores asymmetric tail risk; uses backward-looking equity | Replaces book equity with tail-risk-sized economic capital |
| **NIM** | Net interest income ÷ earning assets | Ignores expected losses and capital tied up | Deducts EL and costs; scales by economic capital |
| **Sharpe Ratio** | Excess return ÷ standard deviation | Penalizes upside and downside swings equally | Focuses strictly on downside tail loss via $\text{VaR}_\alpha$ |

One neat lesson from comparing a **`AA`-rated** bank ($\alpha = 99.97\%$) and a **`BBB`-rated** bank ($\alpha = 99.8\%$) in the worked examples: even though the `BBB` bank faces higher expected losses ($1.5\%$ vs. $1.0\%$) and holds more capital (\$4.50 vs. \$4.00 per \$100), its wider spread ($3.0\%$ vs. $2.5\%$) and leaner admin cost ($0.5\%$ vs. $0.7\%$) lift its baseline RAROC **above** the `AA` bank ($22.2\%$ vs. $20.0\%$). That instantly busts a favorite exam misconception: *higher risk does not automatically mean lower RAROC* if the spread compensates for it.

> [!warning] Don't Confuse EC with RWA
> **Economic capital** is *not* the same as Basel **risk-weighted assets (RWA)**. RWA multiplies loans by statutory regulator weights to enforce a legal floor; economic capital comes from the bank's own tail-loss distribution and target rating.

## Turning RAROC Backwards into Risk-Based Loan Pricing

Once you trust RAROC, pricing a loan follows one unforgettable rule: **expected losses are priced into the spread; unexpected losses are capitalized.** If you kept full $\text{VaR}_\alpha$ in the denominator *and* subtracted $\text{EL}$ in the numerator, you would double-count expected losses.

Demand that $\text{RAROC} \ge h$ (the hurdle rate) and solve for the loan rate:

$$
\text{Interest Rate Charged} \ge \text{Cost of Funds} + \text{Admin Costs} + \text{EL} + h \times (\text{VaR}_\alpha - \text{EL})
$$

In plain English, this just says: *every loan must pay back four bills—depositor funding cost, bank overhead, average expected defaults, and the shareholders' rent on the unexpected-loss cushion.*

What if a quoted corporate loan fails that test—say, earning \$0.95 profit on \$5.00 of capital ($19\%$ vs. a $21\%$ hurdle, a $200\text{ bps}$ shortfall)? A banker has three levers:
1. **Reprice upward** (higher spread or upfront fees—though borrowers may walk away, as Section 13.3 shows).
2. **Mitigate risk** to shrink both $\text{EL}$ and $\text{EC}$ via **collateral** (seizable pledged assets), third-party **guarantees**, or tighter **covenants** (contractual limits enabling early intervention).
3. **Decline, or justify with relationship value**—approving only if low-capital **ancillary cross-sell** fees (cash management, payroll, trade finance, FX hedging) make the whole client profitable.

And notice the sneak preview into Section 13.2: because different divisions rarely blow up simultaneously, the bank's **diversified enterprise capital** is smaller than the sum of standalone capitals. How headquarters splits those diversification savings—**simple proportional** scaling versus **incremental (component)** allocation—directly shifts unit RAROCs and changes who can price aggressively (in the two-unit example, moving Unit 1 from proportional $80.1$ to component $68.2$ pushes its RAROC from $15.0\%$ to $17.6\%$ on the exact same \$12 profit).

---

# 13.2 Economic Capital Framework

Section 13.1 handed us "economic capital" like a magic number on a platter. Section 13.2 explains how a real bank actually builds that number—picking a target rating, modelling wildly different risk distributions, combining them without wrecking the tails, and splitting the bill fairly back to divisions.

## Defining EC, Choosing a Rating, and Mapping the Risks

| Capital Lens | Core Question | How It's Set | Primary Audience |
| :--- | :--- | :--- | :--- |
| **Book Equity** | What's left on the historical ledger? | Accounting Assets − Liabilities | Accountants & investors |
| **Regulatory Capital** | What's the legal minimum floor? | Standardized Basel rules | Supervisors |
| **Economic Capital** | What buffer do *our* actual risks need? | Internal statistical loss distribution | Management, risk committees & pricing desks |

Formally, over a one-year horizon at confidence level $\alpha$:

$$
\text{Economic Capital} = \text{VaR}_\alpha - \text{Expected Loss}
$$

In plain English, this just says: *draw the bank's one-year loss curve and measure the horizontal gap between an average year ($\text{EL}$) and a once-in-a-blue-moon disaster year ($\text{VaR}_\alpha$).*

Where do you put that disaster line $\alpha$? Straight from the board's **target external credit rating**:
- **`AA` target:** $\approx 0.03\%$ annual default odds ($3$ in $10{,}000$) → **$\alpha = 99.97\%$**.
- **`BBB` target:** $\approx 0.2\%$ annual default odds ($20$ in $10{,}000$) → **$\alpha = 99.8\%$**.

Because financial loss tails are heavy, required capital grows **non-linearly** with the target rating. In the worked example, dropping the exact same loan book from `AA` ($\text{VaR}=5.5\%$) to `BBB` ($\text{VaR}=3.8\%$) with $\text{EL}=1.2\%$ slashes required capital from $4.3\%$ to $2.6\%$—a massive **$39.5\%$ reduction** without touching a single loan. That creates a classic boardroom trade-off: chasing `AA` lowers **wholesale borrowing costs** on bank debt, whereas targeting `BBB` frees up cash for lending or **share buybacks** (as in the lecture vignette cutting capital from \$87M to \$54.4M) at the price of higher insolvency risk.

To estimate enterprise EC, a **top-down** approach treats the whole bank like one stock using **Merton's structural model** (equity as a call option on firm assets)—clever, but too blurry to assign capital to individual units for RAROC. So banks almost universally go **bottom-up**: model each risk and business unit separately, then fuse them via correlations or **copulas** (multivariate functions joining different skewed/fat-tailed marginals).

Watch the **scope difference** between Basel and internal EC:
- **Both regulatory & economic:** **Credit risk**, **market risk**, and **operational risk** (Basel's operational bucket explicitly *includes* **model risk** and **legal risk**, while *excluding* strategic and reputational risk).
- **Internal economic capital *only*:** **Business risk**—losses from bad **strategic** decisions or **reputational** fallout (deposit runs, client exits).

Once built, EC serves a **dual governance role**: (1) **disciplining risk-taking** as an internal budget (if stress tests breach limits, desks cut exposure, buy **hedges**, or request extra capital), and (2) **benchmarking performance and solvency** (whenever internal EC exceeds regulatory capital, risk committees dig into the gap, reprice, or hold extra buffers).

## Four Risks, Four Completely Different Loss Shapes

Before combining risks, you must standardize every distribution onto two shared coordinates: a **one-year horizon** and the **same confidence level $\alpha$**. Why? Because trading desks, loan books, and fraud events behave like completely different beasts:

| Risk Type | Distribution Shape | Std. Dev. (2nd) | Skewness (3rd) | Raw Kurtosis (4th) | Core Modelling Approach |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Market Risk** | Symmetrical; fits Student's $t$ ($df=11$) | **High** | $\approx 0$ | **Low** ($\approx 3$) | Daily P&L scaled by $\sqrt{252}$ (CLT) |
| **Credit Risk** | Right-skewed (default clustering) | **Moderate** | **Moderate** ($\approx 1.5$) | **Moderate** ($\approx 5$) | CreditMetrics, CreditRisk+, Monte Carlo |
| **Operational Risk** | Spike near zero + huge right tail | **Low** | **Extreme** ($\approx 3.0$) | **Extreme** ($>12$) | AMA (internal data + scenarios + EVT) |

*(Quick trap check: **raw kurtosis** is $3$ for a normal bell curve, whereas **excess kurtosis** subtracts $3$ so normal is $0$. The table uses raw kurtosis!)*

Let's walk through why each model works the way it does:
- **Market risk** tracks daily mark-to-market **P&L**. Assuming $252$ i.i.d. trading days per year, variance scales by $252$, so volatility scales by $\sqrt{252}$ (and the **Central Limit Theorem** nudges the annual sum toward symmetric normality, with $\text{EL} \approx 0$). In the example, a \$5M daily standard deviation becomes $\approx\$79.37\text{M}$ annually, giving a $99.8\%$ VaR/EC of $\approx\$228.6\text{M}$.
- **Credit risk** lives mostly in the **banking book** (loans held, not traded). Because borrowers default together in recessions (**default clustering**), independence breaks down and closed-form CLT scaling fails—you need **Monte Carlo simulation** using **CreditMetrics** (migrations + defaults) or **CreditRisk+** (Poisson default counts). Notice the cyclical choice too: **unconditional (through-the-cycle)** models use long-run average PDs for stable capital, whereas **conditional (point-in-time)** models react to today's macro stress (doubling PD from $1\%$ to $2\%$ pushes the lecture's $99.97\%$ tail figure from \$93M to \$133M).
- **Operational risk** looks boring for nine years and catastrophic in year ten (e.g., nine \$1M years plus one \$200M fraud jumps the average to \$20.9M, kurtosis to $\approx 12$, and capital to \$150M). Under Basel's **Advanced Measurement Approach (AMA)**, banks blend historical losses, forward-looking **scenario analysis**, and **Extreme Value Theory (EVT)**—so operational EC and regulatory capital often match. Meanwhile, **business risk** has no clean historical loss database, keeping it largely judgment-based.

And notice *which* risk rules the roost by business line: credit dominates lending and derivatives; market dominates trading; and **operational risk** is paramount in **asset management** (clients eat market drops, while negligence or mandate breaches spark lawsuits against the firm's own equity). Worse, risks **collide non-linearly** in crises:
1. **Credit × Market (Wrong-Way Risk):** Derivative credit losses spike only when markets move in your favor, and **wrong-way risk** hits when a counterparty's default odds surge at the exact moment they owe you the most (e.g., buying crash protection from a firm crippled by that same crash).
2. **Liquidity × Market:** **Market illiquidity** traps leveraged funds in fire-sale spirals and margin calls—the textbook **LTCM** collapse.
3. **Operational × Market:** Rogue trading hides behind paper gains until prices reverse.

## Combining the Pieces (Without Breaking the Tails)

Because risk silos rarely crash in lockstep, total enterprise capital is less than the sum of standalone capitals—the gap is the **diversification benefit**. For non-negative correlations ($\rho_{ij} \ge 0$), total EC sits between the **independence lower bound** ($\sqrt{\sum \text{EC}_i^2}$) and the **perfect-correlation upper bound** ($\sum \text{EC}_i$).

Banks pick among four aggregation recipes:

| Aggregation Method | How It Works | Accuracy / Bias (Rosenberg & Schuermann) | Practical Trade-Off |
| :--- | :--- | :--- | :--- |
| **Simple Summation** | Add standalone ECs ($\rho=1$) | **Overstates** capital by $\approx 40\%$ | Mandated by Basel; transparent but wasteful |
| **Normal Approach** | Quadratic sum of $\sigma_i$, times $z_\alpha$ | **Understates** capital by $\approx 40\%$ | Erases skewness & fat tails—dangerous! |
| **Copula Approach** | Map marginals to percentiles ($u_i=F_i(L_i)$), simulate jointly | Preserves tails & tail dependence | Gold standard, but slow and hard to calibrate |
| **Hybrid Approach** | Plug standalone $\text{EC}_i$ into correlation quadratic form | Close to copula; exact under normality | Fast, intuitive, preserves non-normal tails |

The **Hybrid Aggregation Formula** is the crowd favorite in practice:

$$
\text{EC}_{\text{total}} = \sqrt{\sum_i \sum_j \rho_{ij} \, \text{EC}_i \, \text{EC}_j}
$$

In plain English, this just says: *run the familiar portfolio-variance formula, except feed in each unit's real fat-tailed economic capital instead of a plain bell-curve standard deviation.*

See how this looks in the real world with **Deutsche Bank's 2013 annual report**: credit (€12,013M), market (€12,738M), and operational (€5,253M) summed to **€30,004M**; cross-risk diversification shaved off **€4,515M** ($\approx 15\%$); and **business risk** (€1,682M) was bolted on with **zero diversification credit** (since strategic/reputational shocks strike during crises). Total EC landed at **€27.2B** against **€38.5B** of **Core Tier 1 capital** (common equity and retained earnings), proving an $\approx$ €11.3B solvency cushion.

## Splitting the Bill Back to Divisions (and the 8-Step Program)

Once you have the smaller diversified total, how do you assign capital back to divisions for their RAROC denominators?
- **Simple Proportional Allocation:** Gives every unit the exact same percentage diversification discount based on its standalone share. Easy to explain, but ignores who actually caused the tail risk.
- **Incremental (Component) Allocation (Euler's Theorem):** Grounded in **Euler's theorem** for homogeneous risk measures, it measures each unit's "with-and-without" removal impact ($\Delta \text{EC}_i = \text{EC}_{\text{total}} - \text{EC}_{\text{total} \setminus \{i\}}$). Because removing one unit at a time makes every unit look like the last addition, those drops usually sum to *less* than total EC—so banks rescale them up proportionally to allocate $100\%$.

The managerial impact is dramatic. In the three-unit example (standalone \$80M, \$120M, \$60M → diversified \$180M, an \$80M / $30.8\%$ saving), Unit 2 causes the biggest removal drop (\$90M vs. \$40M and \$20M). Switching from proportional (\$83.1M) to scaled incremental allocation (\$108.0M) slashes Unit 2's reported RAROC on \$10M profit from **$12.0\%$ to $9.3\%$**—flipping it from "value-creating" to "value-destroying" relative to a $10\%$ hurdle! Diversifying Unit 3, meanwhile, gets rewarded with far lower capital (\$24.0M vs. \$41.5M).

> [!summary] The 8-Step Enterprise EC Program (Quick Recall)
> 1. Measure standalone EC (1-yr, common $\alpha$). 2. Pick a tail-preserving aggregator (copula/hybrid). 3. Compute diversified enterprise EC. 4. Choose proportional vs. incremental allocation. 5. Allocate back & compute unit RAROCs. 6. Link RAROC to budgeting & pay. 7. Audit correlations continuously across regimes. 8. Stress-test allocations when crisis correlations spike and diversification evaporates.

---

# 13.3 Applied Lab: RAROC-Based Decisions with Borrower Repricing Acceptance

Once you solve *measuring* RAROC and allocating capital, a very real street-level headache shows up. Static theory says: "That loan earns below hurdle? Hike the rate!" Real borrowers, however, have **price elasticity**—they can **refinance** elsewhere (**attrition**). Worse, blanket hikes spark **adverse selection**: your safest, cleanest clients easily grab cheaper rival offers and bolt, leaving behind the risky clients with nowhere else to go.

The Week 13 Python lab (`Lab_RAROC_RepricingAcceptance.ipynb`) fixes this by plugging a machine-learning acceptance predictor right into a loan-level RAROC engine.

## The Data, Loan Engine, and Acceptance Classifier

The dataset (`loan_level_repricing_decisions.csv`) tracks **1,500 loans** across four segments (**SME**, **Retail Mortgage**, **Retail Unsecured**, **Corporate Large**) with a **$71.0\%$** historical acceptance rate ($29.0\%$ rejection). Three fixed bank settings apply: capital multiplier **$1.06 \times 8\% = 0.0848$** of risk-weighted exposure (RWE) as the EC proxy, a **$14.0\%$ hurdle rate**, and **$1.2\%$ operating cost**. For any candidate spread $s$, the pipeline computes RWE → EC → EL → net revenue minus funding cost, operating cost, and EL (**Risk-Adjusted Income, RAI**) → **RAROC($s$)**.

To predict each borrower's probability of accepting a rate hike ($\hat{p}_{\text{accept}}$), the lab runs a **logistic regression** on a **stratified $70\%/30\%$ split** (`random_state=131`) using four behavioral/competitive features, hitting a test **ROC-AUC of $0.7994$**:

| Feature | Logistic Coef. | Odds-Ratio Intuition (per +1 unit) |
| :--- | :---: | :--- |
| `relationship_years` | $+0.089$ | $\approx +9\%$ acceptance odds (tenure creates mild switching friction) |
| `num_products_held` | $+0.603$ | **$> 80\%$ higher odds** ($e^{0.603} \approx 1.83$—cross-sell makes clients sticky!) |
| `competitor_rate_gap_pct` | $-0.798$ | Odds drop **over half** ($\approx 0.45\times$) — fuels **adverse selection** |
| `proposed_spread_increase_pct` | $-0.788$ | Odds drop **over half** ($\approx 0.45\times$) — sticker shock pushes exits |

## Acceptance-Weighted RAROC and the Naive-vs-Aware Showdown

When you propose a hike, the borrower either stays (probability $\hat{p}_{\text{accept}}$, earning $\text{RAROC}_{\text{repriced}}$) or leaves in **runoff** (winding down via refinancing/prepayment, earning $\text{RAROC}_{\text{runoff}}$, set to $0.0\%$ in the baseline lab):

$$
\mathbb{E}[\text{RAROC}_{\text{reprice}}] = \hat{p}_{\text{accept}} \cdot \text{RAROC}_{\text{repriced}} + (1 - \hat{p}_{\text{accept}}) \cdot \text{RAROC}_{\text{runoff}}
$$

In plain English, this just says: *a proposed rate hike is only worth the weighted average of the new return if they stay and the runoff return if they walk.*

Filtering to the **356 sub-hurdle loans** ($\text{RAROC}_{\text{current}} < 14.0\%$), the lab pits a **naive policy** (reprice everyone, assuming $100\%$ acceptance) against an **acceptance-aware policy** (reprice *only* when $\mathbb{E}[\text{RAROC}_{\text{reprice}}] > \text{RAROC}_{\text{current}}$):

| Metric (356 Sub-Hurdle Loans) | Value | Takeaway |
| :--- | :---: | :--- |
| **Average Current RAROC** | $-5.6\%$ | Deeply value-destroying as currently priced |
| **Naive Repriced RAROC** | $+15.7\%$ | Looks above the $14\%$ hurdle on paper |
| **Acceptance-Weighted Expected RAROC** | $+10.2\%$ | Falls back *below* hurdle once attrition hits |
| **Loans Repriced (Naive vs. Aware)** | $356$ vs. $350$ | Aware policy skips $6$ value-destroying hikes |
| **Average Gain (Naive vs. Realistic, all 356)** | $+21.4$ vs. $+15.8$ pts | **$5.6$ pts of attrition value leakage** |
| **Realistic Gain (350 Selected Only)** | $+16.1$ pts | Skipping bad hikes lifts portfolio gain |

Why did **no single cutoff** (like "reprice whenever $\hat{p}_{\text{accept}} > 60\%$") work across every loan? Setting expected repriced RAROC equal to current RAROC gives each loan its own break-even probability:

$$
\hat{p}^* = \frac{\text{RAROC}_{\text{current}} - \text{RAROC}_{\text{runoff}}}{\text{RAROC}_{\text{repriced}} - \text{RAROC}_{\text{runoff}}}
$$

In plain English, this just says: *the higher your current return already is—and the nastier the loss if the client leaves—the more confident you must be they will accept before daring to hike their rate.* Under the baseline $\text{RAROC}_{\text{runoff}} = 0.0\%$, deeply negative loans actually improve even if the borrower leaves (jumping from negative to $0\%$), which is why $350$ of $356$ still got repriced. The $6$ skipped loans sat in the positive-but-sub-hurdle zone ($0\% < \text{RAROC}_{\text{current}} < 14\%$), where losing a profitable client destroys existing return.

> [!warning] The Hidden Catch: Negative Runoff
> Assuming $\text{RAROC}_{\text{runoff}} = 0.0\%$ flatters repricing. In real banking, losing a multi-product client destroys cross-sell fees, triggers **deposit runoff** (losing cheap checking/savings funding), and creates reputational spillover—making $\text{RAROC}_{\text{runoff}} < 0$. That pushes every loan's $\hat{p}^*$ higher and makes the bank much more selective, favoring retention pricing or collateral/covenants over blunt hikes.

With that, Week 13 closes the loop all the way back to **Week 1's four lending variables** (**product**, **quantum**, **pricing**, and **tenure**) and the single-rupee journey: credit risk models size expected losses and non-price levers, portfolio tail models and Basel rules size capital, economic capital + RAROC price the risk, and behavioral models keep pricing anchored in real customer choices.

---

# Exam Cheat Sheet: Key Points to Write

## Key Terms & Plain-English Meanings

| Term / Acronym | Plain-English Meaning |
| :--- | :--- |
| **RAPM / RAROC** | Return per dollar of economic capital after deducting costs and expected losses (formally RORAC in theory) |
| **Hurdle Rate** | Minimum acceptable RAROC, equal to shareholders' cost of equity |
| **Economic Capital (EC)** | Internal statistical buffer for *unexpected* tail losses ($\text{VaR}_\alpha - \text{EL}$) at target-rating confidence $\alpha$ |
| **Loan Loss Provisions** | Accounting reserves replenished from revenue to absorb routine *expected* losses |
| **Capital Credit** | Risk-free return ($r_f \times \text{EC}$) added to the RAROC numerator; shifts all units up by $r_f$ |
| **Ex-Ante vs. Ex-Post RAROC** | Forward-looking (pricing/budgeting) vs. backward-looking (accountability/bonuses) |
| **Copula** | Function joining different skewed/fat-tailed marginal risk distributions via percentiles & tail dependence |
| **AMA / EVT** | Basel Advanced Measurement Approach for operational risk, pairing internal data, scenarios, and Extreme Value Theory |
| **Wrong-Way Risk** | Counterparty default risk rising at the exact same moment derivative exposure rises |
| **Euler / Component Allocation** | Allocating diversified EC by each unit's marginal ("with-and-without") contribution, rewarding diversifiers |
| **Adverse Selection (Repricing)** | Low-risk borrowers leave for cheaper rivals after a hike; high-risk borrowers accept and stay |
| **Runoff / Deposit Runoff** | Loans leaving the balance sheet via refinancing/non-renewal, often dragging cheap deposits & cross-sell out too |

## If Asked in the Exam

1. **Explain why RAROC beats raw profit, ROE, NIM, and Sharpe—and link it to risk-based pricing.**
   Hit: capital intensity & principal–agent risk; book equity vs. RWA vs. EC; hurdle rate / cost of equity; EL priced into spread vs. UL capitalized (no double-counting); four-layer pricing rule; collateral/guarantees/covenants/cross-sell levers when sub-hurdle.
2. **Compare Market, Credit, and Operational risk loss distributions and modelling approaches.**
   Hit: standardize to 1-year & common $\alpha$; Market (symmetric, Student's $t$ $df=11$, raw kurtosis $\approx 3$, $\sqrt{252}$ CLT); Credit (right-skewed, default clustering, Monte Carlo, CreditMetrics vs. CreditRisk+, TTC vs. PIT); Operational (skew $\approx 3$, kurtosis $>12$, outliers, AMA + scenario + EVT); Business risk (subjective, no Basel charge); Asset management → operational risk; wrong-way risk & LTCM fire-sale spirals.
3. **Compare the four enterprise capital aggregation methods and Deutsche Bank's 2013 EC case.**
   Hit: diversification benefit & bounds ($\rho=1$ vs. $\rho=0$); Rosenberg & Schuermann (simple sum $+40\%$ overstate, Basel; normal $-40\%$ understate); copula (exact, costly); hybrid formula (exact under normality, preserves fat tails); DB 2013 (€30,004M sum − €4,515M diversification + €1,682M business risk with *zero* diversification = €27.2B vs. €38.5B Core Tier 1).
4. **Contrast Proportional vs. Incremental (Euler) capital allocation and its impact on RAROC/pricing.**
   Hit: identical discount % (proportional) vs. marginal removal $\Delta \text{EC}_i$ rescaled to 100% (incremental, Euler's theorem); sum of discrete removals $< \text{EC}_{\text{total}}$; diversifiers get lower charges & price competitively while concentrators can flip below hurdle (3-unit Unit 2: $12.0\% \to 9.3\%$); mention the 8-step framework & crisis correlation stress-testing.
5. **Explain how borrower repricing acceptance changes loan-level RAROC decisions (Week 13 Lab).**
   Hit: static repricing fails under elasticity/attrition/adverse selection; logistic regression (AUC $0.7994$, tenure $+$, products $++$, competitor gap $--$, hike size $--$); acceptance-weighted $\mathbb{E}[\text{RAROC}_{\text{reprice}}]$; naive $+15.7\%$ vs. expected $+10.2\%$ ($5.6$ pts attrition leakage, $350/356$ repriced); loan-specific $\hat{p}^*$ (no single cutoff) & negative runoff sensitivity.

## Common Traps to Avoid

- **Assuming higher risk automatically lowers RAROC:** False—wider spreads and lower costs can push the numerator up faster than capital (like the `BBB` vs. `AA` example).
- **Equating EC with Basel RWA, or normal aggregation with "better than simple sum":** RWA is a statutory floor; Gaussian aggregation *understates* fat-tailed capital by $\approx 40\%$, making it far more dangerous to solvency than simple summation's $\approx 40\%$ conservatism.
- **Forgetting raw vs. excess kurtosis:** Normal raw kurtosis is **$3$** (not $0$). Mixing them up wrecks operational-risk comparisons.
- **Double-counting EL, making kneejerk single-year exits, or using a fixed $\hat{p}_{\text{accept}}$ cutoff:** Keep EL in the spread and UL in EC; judge business exits on multi-year normalized ex-ante RAROC; and always use the loan-specific break-even $\hat{p}^*$.
