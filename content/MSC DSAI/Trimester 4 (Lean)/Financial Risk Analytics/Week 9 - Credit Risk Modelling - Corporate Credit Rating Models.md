> [!info] Lean Exam Briefing
> **The Big Picture:** Unlike retail loans, corporate loans are huge, unique, and unforgiving—so banks build two-pillar internal rating systems that turn financial ratios and human judgement into calibrated default probabilities, driving pricing, early-warning monitoring, capital reserves, and model governance.
> **Read Time:** ~7 min | **Full Deep-Dive:** [Open Original Note](<../../Trimester 4/Financial Risk Analytics/Week 9 - Credit Risk Modelling - Corporate Credit Rating Models.md>)

# The Big Picture: What This Week Is Really About

In Week 8, retail credit risk worked like an insurance pool: thousands of lookalike borrowers, standard bureau files, and the law of large numbers smoothing out individual surprises. Corporate lending blows up that comfort zone. A bank might lend hundreds or thousands of crores to a single company whose business model, industry cycle, debt stack, and management team look like nobody else's—and if that one bet goes sour, it can punch straight through the bank's equity cushion and threaten its **solvency** (keeping total assets above total liabilities).

This week tells the complete life story of a corporate credit rating inside a bank, across four tightly connected chapters. First (**9.1**), you see *why* ratings exist even when external agencies already publish them, why agencies deliberately keep ratings steady across economic bumps, and how ordinal letter grades get converted into concrete **Probabilities of Default ($\text{PD}$)**. Once you know you need a rating, **9.2** shows you *how to build one* by pairing hard cash-flow analysis (**Pillar 1**) with forward-looking management, industry, governance, and deal-structure judgement (**Pillar 2**). Then **9.3** puts that rating to work across the loan's life—pricing out default drag, spotting distress early through continuous monitoring, updating accounting provisions, and reserving **Economic Capital** against rare wipeout years. Finally (**9.4**), the story steps into the Model Risk Committee room: how quantitative rating models behave on small corporate datasets, why over-rating hurts far more than under-rating, and why a boring Linear Regression can beat Random Forest and XGBoost in both accuracy and regulatory accountability.

---

# 9.1 Why Internal Ratings Exist — and How Grades Become Probabilities

## Debt Payoffs, the Repayment Waterfall, and Information Asymmetry

A **credit rating** is simply a standardised shorthand (like $\text{AAA}$, $\text{AA}$, or $\text{BBB}$) estimating how likely a specific debt instrument is to miss promised interest or principal payments—its **$\text{PD}$**. It is *not* a stock tip. Buying **equity** gives you uncapped upside if a firm explodes with growth; lending **debt** caps your upside at principal plus interest while exposing you to losing everything. That is why a dull utility with rock-steady cash flow routinely out-rates a flashy tech startup.

Equally important: a rating belongs to a **specific debt instrument**, not blindly to the whole company. Inside a borrower's **capital structure pyramid**, liquidation cash flows down a strict **repayment waterfall** governed by **seniority** and **collateral protection**:

- **Senior secured loans** sit on top with dedicated pledged assets and earn the highest rating.
- **Unsecured bonds** sit in the middle with a claim only on leftover unpledged assets.
- **Subordinated debt** sits just above equity and absorbs debt losses first.

In the note's ₹$75\text{ crore}$ liquidation example (against ₹$60\text{ crore}$ senior secured, ₹$40\text{ crore}$ unsecured, and ₹$30\text{ crore}$ subordinated debt), the *exact same default* delivers $0\%$ loss to senior lenders, $62.5\%$ loss to unsecured bondholders, and $100\%$ loss to subordinated lenders.

External ratings also solve a massive coordination headache called **information asymmetry** (company insiders know far more than outside lenders). Without a shared public grade, $50$ lenders evaluating the same firm would duplicate due diligence $50$ times, scaling market-wide costs linearly and widening **funding spreads** (the extra interest rate over a safe benchmark). Since **John Moody** first rated US railroad bonds in **$1909$**, global agencies (**S&P**, **Moody's**, **Fitch**) and domestic players (**CRISIL** in India) have cut that down to one standardised evaluation.

## Why Banks Build Internal Rating Systems

If Moody's and CRISIL already exist, why do banks still spend fortunes building internal rating engines? Three reasons:

1. **The Coverage Gap:** External agencies cover roughly $10{,}000$ large public bond issuers globally—leaving over $300\text{ million}$ SMEs and middle-market firms (**over $99\%$** of commercial borrowers) completely unrated.
2. **Relationship Banking Data:** Agencies mostly read periodic public filings from a distance. A bank holding a borrower's **operating accounts** sees live proprietary cash flows every single day—deposit balances, incoming/outgoing transactions, unpaid customer invoice lists (**accounts receivable ledgers**), and direct conversations with management.
3. **Basel II Capital Efficiency:** Banks must hold equity (**regulatory capital**) as a minimum share of **Risk-Weighted Assets ($\text{RWA}$)**—exposures multiplied by risk weights (under India's Standardised Approach, $20\%$ for $\text{AAA}$, $30\%$ for $\text{AA}$, $50\%$ for $\text{A}$, and $100\%$ for $\text{BBB}$ corporates). Fixed weights can overcharge well-underwritten portfolios, so Basel II's **Internal Ratings-Based (IRB)** approaches reward qualifying banks that estimate risk drivers internally:

| Basel II Approach | $\text{PD}$ | $\text{LGD}$ (Loss Severity) | $\text{EAD}$ (Exposure at Default) | $M$ (Maturity Adjustment) |
| :--- | :--- | :--- | :--- | :--- |
| **Standardised** | External rating maps to fixed risk weight | Regulator-fixed | Regulator-fixed | Regulator-fixed |
| **Foundation IRB (F-IRB)** | **Internal** | Regulator-prescribed | Regulator-prescribed | Regulator-prescribed |
| **Advanced IRB (A-IRB)** | **Internal** | **Internal** | **Internal** | **Internal** |

## Deliberate Stability: Through-the-Cycle (TTC) vs. Point-in-Time (PIT)

Ever noticed how bond markets panic during a sudden dip while agency ratings barely budge? That is not laziness—it is **Through-the-Cycle (TTC)** design. Agencies judge debt-servicing capacity across a **$3$-to-$5$-year cycle** to filter out temporary recessions. If they knee-jerk downgraded healthy cyclical firms from $\text{BBB}$ to $\text{BB}$, pension funds and insurers bound by **investment-grade mandates** would be forced into fire-sale liquidations below fundamental value, only to buy the bonds back later.

By contrast, **Point-in-Time (PIT)** signals react instantly to today's news, equity drops, and widened credit spreads. Smart banks use *both*: calm TTC internal grades anchor underwriting and regulatory capital so lending doesn't whipsaw every quarter, while jittery PIT market signals and account alerts drive live surveillance.

In practice, an internal rating engine blends financial ratios (from the balance sheet, income statement, and **restated cash flow statement**) with qualitative factors that nudge the baseline up or down by **notches** (single-rung moves like $\text{BBB} \to \text{BBB}-$), maps the grade to a $\text{PD}$, and logs everything in an **audit trail**. In the **MedTech Corporation** example, solid leverage, profitability, liquidity, and $4.0\times$ Free Cash Flow interest coverage earn a $\text{BBB}$ baseline—but relying on just three clients for $40\%$ of revenue triggers a one-notch qualitative cut to **$\text{BBB}-$** ($1$-year $\text{PD} = 0.75\%$). Modern banks layer **AI/NLP** on top to ingest filings automatically, spot divergence between live news and slower TTC grades, and run backtests checking predicted $\text{PD}$s against real defaults.

## The Standardised Scale, Calibration, and Hazard Rates

To keep everyone speaking the same language (mandated in India by **SEBI**), long-term ratings span **eight primary categories**—$\text{AAA}$, $\text{AA}$, $\text{A}$, $\text{BBB}$, $\text{BB}$, $\text{B}$, $\text{C}/\text{CCC}$, and $\text{D}$—with $+$ and $-$ notch modifiers across $\text{AA}$ through $\text{C}$. Two big facts jump off the scale: the **$\text{BBB}/\text{BB}$ cliff** splits **investment-grade** from **speculative-grade** debt, and default risk climbs **exponentially** rather than smoothly down the ladder.

Still, letter grades are only **ordinal rankings**—they tell you $\text{BB}$ is riskier than $\text{BBB}$, not *how many times* riskier. You cannot plug letters into pricing, **$\text{RAROC}$** (expected net profit divided by economic capital), or **Expected Loss**:

$$
\text{EL} = \text{PD} \times \text{LGD} \times \text{EAD}
$$

In plain English, this just says: *average expected loss equals the chance of default, times the share lost after recovery ($\text{LGD} = 1 - R$), times the dollar balance at risk.* **Calibration** bridges the gap by mapping each ordinal grade to a cardinal **$\text{PD}$** using historical default tables such as **Moody's $1970$–$2013$ corporate study**. For a $\$10\text{M}$, $5$-year $\text{BBB}$ ($\text{Baa}$) loan with a $5$-year $\text{PD}$ of $1.862\%$ and $40\%$ recovery ($\text{LGD} = 60\%$), Expected Loss comes to $\$111{,}720$—a real statistical cost that must be built into the loan spread.

Look at how cumulative default curves behave over time:
- **Investment-grade curves are convex (back-loaded):** Near-term default is tiny ($\text{Aaa}$ shows **$0.000\%$** at $1$ year, which is why regulators impose **$\text{PD}$ floors**!), then creeps up over $5$–$20$ years as businesses age. Going from Year $1$ to Year $10$, Moody's **$\text{A}$** defaults multiply **$44.5\times$** ($0.062\% \to 2.759\%$).
- **Speculative-grade curves are concave (front-loaded):** Weak firms face immediate survival shocks ($\text{Caa}$–$\text{C}$ loses $15.894\%$ in Year $1$ and $48.828\%$ by Year $5$); survivors have usually restructured, so later jumps flatten. Over the same $10$ years, **$\text{Ba}$** defaults multiply only **$17.4\times$** ($1.110\% \to 19.323\%$).

Once a loan has already *survived* to the end of year $n-1$, you no longer care about defaults relative to the original cohort—you want the **conditional hazard rate**, the chance of defaulting specifically during year $n$ given survival so far:

$$
h(n) = \frac{\text{CumPD}(n) - \text{CumPD}(n - 1)}{1 - \text{CumPD}(n - 1)}
$$

In plain English, this just says: *take the extra slice of defaults in year $n$ and divide it by the share of borrowers still alive entering year $n$.* Because the surviving pool shrinks over time, $h(n)$ is always at least as big as the unconditional Year-$n$ default slice—noticeably higher for distressed **$\text{Caa}$–$\text{C}$** ($8.797\%$ unconditional vs. **$12.05\%$** conditional in Year $3$, yet still below Year $1$'s $15.894\%$!) and barely different for healthier **$\text{Ba}$** ($2.300\%$ vs. $2.373\%$). Increasingly, banks pair static historical tables with **ML survival models** and automated drift alerts when realised defaults outrun calibrated benchmarks.

---

# 9.2 Building the Grade: The Two-Pillar Rating Architecture

Knowing how grades map to $\text{PD}$ still leaves the core analytical problem: *how do you score a real company from scratch?* Banks split the job into a **two-pillar architecture**: **Pillar 1** crunches audited numbers and cash flows; **Pillar 2** interrogates the humans, the industry, and the legal contract.

## Pillar 1: Cash Flow, Ratios, and Altman's Z-Score

Pillar 1 asks whether a firm's earnings and cash can survive ordinary bumps. Alongside historical statements, analysts stress-test business-plan projections, check **promoter equity stake** ("skin in the game," since founders absorb losses first at the bottom of the waterfall), and—for standalone **project finance** deals like power plants or highways—verify **Net Present Value ($\text{NPV} > 0$)** and **Internal Rate of Return ($\text{IRR}$)** above funding costs.

> [!warning] Profit Does Not Pay Loans — Cash Does
> Under *accrual accounting*, a company can post $\$2\text{M}$ of net profit while holding only $\$50{,}000$ in cash against a $\$500{,}000$ debt maturity because its money is trapped in unpaid **accounts receivable** and **unsold inventory**. That is **illiquidity** (no cash today) as opposed to **insolvency** (liabilities exceed assets). Because banks are repaid in cash—not paper profit—IRB teams build **restated cash flow statements** alongside ratios.

Banks read Pillar 1 across four complementary ratio families:

| Dimension | Key Ratios | What It Checks (and Key Caveat) |
| :--- | :--- | :--- |
| **Liquidity** | Current Ratio; Working Capital | Covers obligations due within $12$ months; stale inventory can flatter it |
| **Leverage & Coverage** | Debt-to-Equity; Debt/$\text{EBITDA}$; Interest Coverage; **$\text{DSCR}$** | Equity cushion & years to repay debt; **$\text{DSCR}$** covers *principal + interest* (target $>1.25\times$), not just interest |
| **Profitability** | $\text{ROA}$; $\text{EBITDA}$ Margin; $\text{EBIT}$/Total Assets | Earnings power relative to sales or asset base |
| **Asset Efficiency** | Sales / Total Assets | Revenue per dollar of assets (benchmark within sector: supermarkets $\gg$ steel plants) |

To combine ratios into a single distress gauge, **Edward Altman ($1968$)** used **Linear Discriminant Analysis (LDA)** on publicly traded manufacturers to build the classic **Z-Score**:

$$
Z = 1.2X_1 + 1.4X_2 + 3.3X_3 + 0.6X_4 + 0.999X_5
$$

In plain English, this just says: *add up weighted scores for liquidity ($X_1 = \text{Working Capital}/\text{Assets}$), cumulative reinvested profit ($X_2 = \text{Retained Earnings}/\text{Assets}$), current operating productivity ($X_3 = \text{EBIT}/\text{Assets}$, carrying the heaviest weight at $3.3$), market-based leverage ($X_4 = \text{Market Value of Equity}/\text{Book Liabilities}$), and sales turnover ($X_5 = \text{Sales}/\text{Assets}$)—the higher the total, the safer the firm.* Because $X_4$ uses share price, the original formula only fits **publicly listed manufacturers**.

| $Z$-Score Range | Zone | Credit Interpretation |
| :--- | :--- | :--- |
| **$Z > 3.0$** | Safe (Green) | Unlikely to default in the near term |
| **$2.7 \le Z \le 3.0$** | On Alert (Upper Grey/Yellow) | Monitor covenants closely |
| **$1.8 \le Z < 2.7$** | Likely Default (Lower Grey/Yellow) | Good chance of default; heightened scrutiny |
| **$Z < 1.8$** | Distress (Red) | High bankruptcy probability within $2$ years |

*(Some summaries lump $1.8 \le Z \le 3.0$ together as one "Grey/Alert Zone".)*

A crucial takeaway from the note's worked examples: **never trust the headline $Z$ blindly.** One firm scored a glowing **$5.46$** (Safe Zone), yet asset turnover ($X_5$) alone supplied $3.28$ points ($\approx 60\%$ of the score); strip it out and the rest drops to $2.18$, deep inside the *Likely Default* zone if sales hit a tariff or strike. Meanwhile, the other examples cleanly separate a balanced healthy manufacturer ($Z = 3.67$) from a distressed one ($Z = 1.44$). Today, bank **AI/ML pipelines** extend linear scores by extracting statements automatically, learning non-linear ratio interactions, and tracking multi-quarter trends.

## Pillar 2: Qualitative Judgement and Risk Modifiers

Financial ratios are **lagging indicators**—rear-view mirrors of last year. Two companies can show identical ratios today yet head in opposite directions over the next $24$ months. Pillar 2 adds forward-looking judgement over **endogenous risks** (inside the firm) and **exogenous risks** (outside the firm):

- **Management & Corporate Governance:** Analysts check leadership track record, **succession planning**, board independence, internal audit controls, and promoter standing.
  > [!warning] Governance Red Flags Override Good Ratios
  > Single-person unchecked decision-making, a passive board, sudden senior resignations without successors, refusing to share budgets or board minutes, or unexplained **off-balance-sheet items** (like sister-company guarantees or pending lawsuits hidden in footnotes) immediately knock down a borrower regardless of past profit.
- **Industry & Competitive Dynamics:** Covers legal **constitution** (proprietary unlimited liability, partnership, or limited liability company), differentiation, **pricing power**, **life-cycle maturity** (emerging/growing/mature/declining—a different meaning of *maturity* than loan tenure!), **barriers to entry**, technological obsolescence, cyclicality, and tariff/policy shocks.
- **Risk Modifiers (Deal Structure):** Contractual terms that mostly reduce **loss severity ($\text{LGD}$)** and create early intervention levers rather than lowering borrower $\text{PD}$:
  - *Facility structure:* **Amortising term loans** steadily shrink exposure, whereas **revolving credit lines** get fully drained right before default.
  - *Security & collateral:* **First-lien fixed real estate** recovers far more than **floating inventory** prone to shrinkage or obsolescence.
  - *Restrictive covenants:* Legal tripwires (like $\text{Debt}/\text{EBITDA} \le 3.5\times$) letting the bank freeze lines or force restructuring *before* a missed payment.
  - *Third-party guarantees:* Useful only if legally enforceable and backed by an *independently* solvent guarantor.

## Blending Both Pillars and the Due Diligence Workflow

To keep analyst subjectivity in check, banks score four qualitative blocks—**Management ($25\%$)**, **Industry ($25\%$)**, **Governance ($25\%$)**, and **Risk Modifiers ($25\%$)**—on a $1$-to-$5$ scale and blend them with Pillar 1 (often **$50\% / 50\%$**). Standard corporate due diligence runs over **four weeks**: Week 1 information intake, Week 2 desk review and restated cash flows, Week 3 CEO/CFO interviews, and Week 4 physical site visits culminating at the **Credit Committee**.

The qualitative examples drive home why this matters:
- **Financial Twins (Company A vs. B):** Both report identical financials ($2\text{M}$ $\text{EBITDA}$, $2.5\times$ Debt/$\text{EBITDA}$, $3.2\times$ interest coverage) in the same sector. Experienced leadership and an independent board land Company A at $4.0/5$ (**$\text{LIBOR} + 175\text{ bps}$**, where $1\text{ bp} = 0.01\%$); an inexperienced founder, family-member CFO, and three manager exits push Company B to $2.5/5$ (**$\text{LIBOR} + 300\text{ bps}$**, tighter covenants, and monthly reporting).
- **Company X vs. Y:** Strong governance and high barriers to entry clearly outrank senior resignations, opaque budgets, and tech obsolescence even before opening ratio sheets.
- **Physical Site Visit:** Deferred factory maintenance is a classic cash-squeeze tell—not proof on its own, but if a **second warning sign** appears in another area (like receivables or accounting), escalate immediately to an **out-of-cycle rating review**.

Modern banks also run **NLP/LLM scanners** over filings, news, and audit footnotes to spot delayed disclosures, executive exits, and sneaky **related-party transactions**—always as diagnostic alerts for human review, never blind auto-decisions.

---

# 9.3 Putting Ratings to Work: Pricing, Monitoring, and Capital

A rating sitting in a folder does nothing; regulators specifically look for the "use test." This section tracks the four jobs an internal rating performs once approved: **pricing**, **monitoring**, **provisioning**, and **capital allocation**.

## Risk-Based Loan Pricing

Under the **Price Leadership Model**, a corporate loan quote stacks four layers: (1) **base/reference rate (cost of funds)**, (2) **operating and servicing costs**, (3) **capital buffer return**, and (4) the **credit risk premium**. Skip that fourth layer and charge everyone a flat rate (say $11\%$ when safe loans deserve $8\%$ and risky ones deserve $14\%$), and safe borrowers **cross-subsidise** risky ones. Safe borrowers walk away to cheaper competitors, leaving the bank stuck with underpriced risky loans—classic **adverse selection**.

Model a one-period loan with contracted rate $r$, repayment probability $P(R)$, default probability $P(D) = 1 - P(R)$, and recovery fraction $R$ (of principal plus accrued interest owed). Principal cancels right out, giving the **expected rate of return**:

$$
E(r) = P(R)\cdot r + P(D)\bigl[R(1 + r) - 1\bigr]
$$

In plain English, this just says: *your true expected return blends the happy outcome (earning $r$ if repaid) with the default outcome (getting back only fraction $R$ of what you were owed, which is usually negative—though if both $R$ and $r$ are high enough that $R(1+r) > 1$, even default can earn a tiny positive return!).* The gap **$r - E(r)$** is the **credit risk premium** (expected return haircut—distinct from a *collateral haircut*), and to break even before profit markup, $E(r)$ must cover cost of funds plus servicing costs.

The three pricing examples deliver one unforgettable lesson: **headline spreads lie.**
- On a $\$5{,}000$ loan quoted at $14\%$ ($P(R)=95\%$, $R=85\%$, funding $12\%$, servicing $0.25\%$), default drag trims $0.85\%$ off the headline, leaving $E(r)=13.15\%$—profitable by roughly $90\text{ bps}$ above the $13.10\%$ breakeven floor.
- On an $\$8{,}000$ loan at $13\%$ ($P(R)=92\%$, $R=80\%$), a naive $2.70\%$ spread over funding and servicing shrinks to just **$0.89\%$ net profit** once the $1.81\%$ risk premium hits.
- Quote the *exact same* $15\%$ rate to **Borrower A** ($P(R)=98\%$, $R=90\%$) and **Borrower B** ($P(R)=90\%$, $R=60\%$), and A earns **$14.77\%$** while B earns only **$10.40\%$** ($437\text{ bps}$ worse!). Eliminating cross-subsidisation means charging B **$19.55\%$** ($\approx 20\%$–$21\%$).

Today, **dynamic ML pricing engines** update $\text{PD}$ and $R$ continuously and pair them with **win-rate sensitivity curves** (how likely the client is to accept a quote), bounded by explainability guardrails for fair lending.

## Continuous Monitoring, Early Warning Signals, and Migration

An origination grade is just a **sanction-day snapshot**, whereas loans run for $3$–$7$ years. Waiting for annual reviews invites blind spots, so banks run a **four-layer continuous monitoring dashboard** covering (1) financial trends, (2) management/governance stability, (3) industry position, and (4) payment behaviour. Catching trouble early unlocks protective levers—most importantly **freezing or cutting undrawn credit commitments** before a panicked borrower drains them, demanding extra collateral, tightening covenants, or stepping up margins where contracts allow.

Banks sort **Early Warning Signals (EWS)** into three buckets:

| EWS Category | What to Watch For |
| :--- | :--- |
| **Endogenous (Internal)** | Weak technical execution, cost overruns, falling **plant capacity utilisation**, board passivity, key resignations, slowing receivables collection, unusual accounting items |
| **Exogenous (External)** | Tech disruption, aggressive new entrants, regulatory/tariff shocks, sector-wide contraction |
| **Behavioural (Account & Relationship)** | Covenant-relaxation requests, shifting supplier payment dates (e.g., from the $10\text{th}$ to the $20\text{th}$ patched by unexplained inflows on the $19\text{th}$), **diverting loan funds** to unapproved uses, paying **liberal dividends** despite falling earnings, visible physical neglect on site visits |

One glitch warrants a check; **multiple signals firing across different categories compound** and demand an **immediate out-of-cycle rating review**. In the note's $\text{BBB}$ example, covenant renegotiations (*behavioural*), a $90$-day receivables slowdown (*endogenous financial*), and two senior resignations (*endogenous governance*) trigger an immediate review, potential downgrade to $\text{BB}$, line freezes, and watch-list status.

Every grade move is **rating migration**, tracked across the portfolio in a **Markov rating transition matrix** (rows = starting grade, columns = ending grade, rows sum to $100\%$, diagonal = stability). A downgrade hits the bank's financials twice at once:
1. **IFRS $9$ Accounting Provisions:** Moving from performing **Stage $1$** ($12$-month Expected Credit Loss) to **Stage $2$** (significant increase in credit risk, e.g., $\text{BBB}$ at $0.5\%$ $\text{PD}$ dropping to $\text{BB}$ at $2.0\%$ $\text{PD}$) forces the bank to reserve **Lifetime Expected Credit Loss** immediately, slamming quarterly profit.
2. **Basel IRB Capital:** Higher $\text{PD}$ directly inflates $\text{RWA}$, requiring more minimum equity capital.

## Expected Loss, Unexpected Loss, and Economic Capital

On a bank's balance sheet, **capital** is shareholders' equity ($\text{Assets} - \text{Liabilities}$)—a shock absorber protecting depositors, *not* idle cash. Because corporate credit losses are **heavily right-skewed**, banks split the distribution in two:

| Loss Region | Meaning | How It Is Funded |
| :--- | :--- | :--- |
| **Expected Loss ($\text{EL}$)** | Average annual credit loss | Priced into **loan spreads** + absorbed by **loan loss provisions** |
| **Unexpected Loss ($\text{UL}$)** | Rare tail losses beyond $\text{EL}$ in downturns | Absorbed by **Economic Capital** (shareholders' equity) |

While *regulatory capital* is the statutory minimum, **Economic Capital ($\text{EC}$)** is the bank's own target equity buffer at confidence level $\alpha$ (commonly **$99.9\%$**, surviving all but a $1$-in-$1{,}000$-year catastrophe):

$$
\text{Economic Capital}(\alpha) = \text{Loss}_{\alpha} - \text{Expected Loss}
$$

In plain English, this just says: *take the worst-case tail loss at your target safety percentile (Value-at-Risk) and subtract average Expected Loss so you don't double-count what loan pricing already covers.* Pushing confidence from $99\%$ ($\text{Loss}=\$180\text{M}$) to $99.9\%$ ($\text{Loss}=\$230\text{M}$) with $\text{EL}=\$50\text{M}$ jumps $\text{EC}$ from $\$130\text{M}$ to **$\$180\text{M}$**—safer funding ratings, but lower return on equity because equity is expensive. Worse, because $\text{PD}$ rises exponentially, downgrading one $\$100\text{M}$ loan from $\text{BBB}$ to $\text{BB}$ can **triple** its allocated $\text{EC}$ ($\$20\text{M} \to \$60\text{M}$), slashing its **$\text{RAROC}$** from a healthy $15\%$ to a value-destroying **$5\%$**.

```mermaid
flowchart LR
    A["Pillar 1 + 2 Rating & PD Calibration"] --> B["Risk-Based Pricing & Stage 1 Provisions"]
    B --> C["4-Layer EWS Monitoring & AI/NLP Surveillance"]
    C --> D["Out-of-Cycle Review & Rating Migration"]
    D --> E["Updated IFRS 9 ECL, IRB RWA & Economic Capital"]
    E --> C
```

Banks scale this closed loop with **ML early-warning models**, **NLP scanning of earnings call transcripts**, automated migration analytics, and **pre-booking capital simulations** before sanctioning big deals.

---

# 9.4 Applied Modelling, Model Governance, and Accuracy vs. Explainability

Once you put statistical rating models into production, you answer to an independent **Model Risk Committee** guarding against **model risk** (losses from flawed, unstable, or misused models). Unlike retail datasets packed with millions of loans, corporate portfolios often have only a few hundred borrowers—with barely a handful in the $\text{AAA}$ tail.

## The Live-Class Rating Prediction Case Study

The class case study predicts internal ratings across **$700$ corporate borrowers** ($10$ sectors, only **$14$ $\text{AAA}$ firms**), mapping ordered grades from **$\text{AAA} = 0$** (safest) to **$\text{D} = 7$** (default) using six predictors: `ebitda_margin`, `debt_to_ebitda`, `interest_coverage`, `current_ratio`, `revenue_growth`, and `promoter_holding`. An **OLS linear regression** gets every economic sign right: higher leverage (`debt_to_ebitda`) pushes the score *up* toward default (positive slope), while stronger margins, coverage, liquidity, growth, and promoter equity pull it *down* toward $\text{AAA}$ (negative slopes). It hits **$R^2 = 0.530$**, **$38.4\%$** exact-letter accuracy, **$84\%$** within one notch, and a **$68\%$ Spearman rank correlation**—with slightly larger errors in the asset-light **IT sector**.

The real insight hides in the error plot: OLS predicted **zero** of the $14$ $\text{AAA}$ firms as $\text{AAA}$ (shrinking them to $\text{AA}$) while occasionally predicting $\text{BBB}$ firms as $\text{A}$. Both are $1$-notch misses, yet their dollar impacts are wildly lopsided:

> [!warning] Asymmetric Error Cost in Credit Models
> **Over-rating a weaker borrower ($\text{BBB} \to \text{A}$) is far costlier than under-rating a strong one ($\text{AAA} \to \text{AA}$).** Over-rating underprices default risk, shrinks capital buffers, and locks in uncompensated losses—and you cannot easily hike rates after sanction. Under-rating just starts negotiation at a higher quote you can always walk down. Symmetric metrics like $R^2$ miss this completely.

In production banking, the **Model Selection Priority Triad** therefore runs **Stability $\to$ Predictive Power $\to$ Interpretability**—you want consistent out-of-sample behaviour (checked via **Population Stability** from Week 8) before chasing tiny accuracy gains. Converting model scores into Basel IRB capital then requires multi-year transition matrices, **regulatory $\text{PD}$ floors** (so near-zero $\text{AAA}$ defaults never yield zero capital), realised $\text{LGD}$, **$\text{CRAR}$** checks (such as **$9\%$** and **$11.5\%$**), and **Credit Conversion Factors ($\text{CCF}$)** for undrawn limits:

$$
\text{EAD} = \text{Drawn} + \text{CCF} \times \text{Undrawn}
$$

In plain English, this just says: *assume the borrower keeps what they already drew, plus a realistic fraction ($\text{CCF}$) of their unused credit line before defaulting.* On a ₹$100\text{ crore}$ limit with ₹$60\text{ crore}$ drawn and $\text{CCF} = 50\%$, $\text{EAD}$ jumps to **₹$80\text{ crore}$** (not ₹$60\text{ crore}$).

## Model Governance Lab: Linear Regression vs. Tree Ensembles

In the Week 9 lab (`Lab_ModelGovernance_ThreeModelComparison.ipynb`), a Model Risk Committee tests whether fancy tree ensembles beat transparent OLS enough to justify extra validation pain—using **$800$ simulated corporates** ($560$ train / $240$ holdout test) and the same six predictors:

| Candidate Model | Test $\text{MAE}$ (Notches) | Spearman $\rho$ | vs. Linear Baseline | Explainability & Governance Burden |
| :--- | :---: | :---: | :---: | :--- |
| **Linear Regression** | **$0.806$** | **$0.739$** | Baseline | **High / Low burden:** exact sign, size, and per-borrower breakdown |
| **Random Forest** | $0.856$ | $0.706$ | **$-6.2\%$** worse | **Medium / Medium burden:** needs permutation/post-hoc tooling + monitoring pack |
| **XGBoost** | $0.843$ | $0.705$ | **$-4.6\%$** worse | **Medium-Low / Medium-High burden:** post-hoc tools + heavy hyperparameter validation |

Both ensembles **lose** to plain Linear Regression. On moderate-sized corporate data ($n_{\text{train}} = 560$) with mostly smooth, monotonic ratio-to-notch relationships, jagged tree splits overfit noise (classic **bias-variance trade-off**).

The lab also exposes a sneaky explainability trap. **Unstandardised OLS slopes** depend on raw units (`ebitda_margin` stored as decimals looks huge at $-3.215$, even though a $+0.10$ jump moves the notch less than a $+1.0\times$ jump in `debt_to_ebitda` at $+0.414$). **Test-set permutation importance** strips out unit-scale distortion—revealing that Random Forest and XGBoost lean hardest on `debt_to_ebitda`, `current_ratio`, and `interest_coverage`—*but* it throws away **directional sign ($+$ vs. $-$)** and **single-borrower additive attribution**. When a regulator asks, *"Why was this firm rated $\text{BB}$ instead of $\text{BBB}$?"*, OLS answers straight from the equation; tree ensembles need validated local post-hoc tools (like **SHAP**), **override/explainability packs**, and strict hyperparameter documentation.

> [!summary] The Overarching Governance Rule
> Deploy complex ML in corporate credit rating **only** when it delivers a meaningful, stable out-of-sample gain that pays for its extra validation and explainability burden. Otherwise, run the transparent model in production and keep tree ensembles as **challenger benchmarks**.

*Looking ahead to Week 10:* Weeks 8 and 9 dealt strictly with **one-directional loan risk** (only the borrower can default). Next week moves to OTC derivatives, where market swings turn credit risk bilateral—**Counterparty Credit Risk (CCR)**, **IFRS 9 ECL** in depth, and **Credit Value Adjustment (CVA)**.

---

# Exam Cheat Sheet: Key Points to Write

## Key Terms & Plain-English Meanings

| Term / Acronym | Plain-English Meaning (and Exam Alert) |
| :--- | :--- |
| **$\text{PD}$ / $\text{LGD}$ / $\text{EAD}$ / $\text{CCF}$** | Default chance / loss share after recovery ($1-R$) / balance at default / share of undrawn line pulled before default |
| **TTC vs. PIT** | Through-the-Cycle ($3$–$5\text{ yr}$ stable agency/capital grades) vs. Point-in-Time (reactive live market/surveillance risk) |
| **Notch / Cliff** | One-rung grade step (e.g., $\text{BBB} \to \text{BBB}-$); the $\text{BBB}/\text{BB}$ boundary separates investment-grade from speculative-grade |
| **Hazard Rate $h(n)$** | Conditional chance of defaulting *in year $n$* given survival through year $n-1$ |
| **$\text{DSCR}$ vs. Interest Coverage** | $\text{DSCR}$ covers *principal + interest* (buffer $>1.25\times$); Interest Coverage covers *interest only* |
| **Illiquidity vs. Insolvency** | No liquid cash today vs. total liabilities exceeding total assets (negative equity) |
| **Altman Z-Score** | $1968$ LDA score for *public manufacturers*; $>3.0$ safe, $1.8$–$3.0$ alert/grey ($2.7$–$3.0$ on alert, $1.8$–$2.7$ likely default), $<1.8$ distress |
| **Risk Modifiers** | Collateral, covenants, facility structure, guarantees — mostly cut **$\text{LGD}$**, not $\text{PD}$ |
| **Adverse Selection** | Flat pricing chases safe borrowers away and concentrates underpriced risky borrowers |
| **EWS & Out-of-Cycle Review** | Endogenous/Exogenous/Behavioural distress signals; cross-category compounding triggers immediate re-rating |
| **$\text{EL}$ vs. $\text{UL}$ vs. $\text{EC}$** | Average loss (priced/provisioned) vs. rare tail loss (covered by equity $\text{EC} = \text{Loss}_\alpha - \text{EL}$) |
| **$\text{RAROC}$ / $\text{CRAR}$** | Risk-adjusted return on economic capital / Qualifying Capital divided by Total $\text{RWA}$ |
| **Overloaded Words!** | *Spread* = credit markup over benchmark (not bid-ask); *credit/debit* in operating accounts = inflow/outflow; *maturity* = loan tenure vs. industry life cycle; *margin* = profit/sales vs. loan pricing spread; *haircut* = return drag ($r-E(r)$) vs. collateral discount |

## If Asked in the Exam

1. **"Why do banks maintain internal rating systems if S&P/Moody's/CRISIL exist?"** → Hit all three: **$99\%$+ SME coverage gap**, **relationship banking real-time operating account data**, and **Basel II IRB capital efficiency** (compare Standardised vs. F-IRB vs. A-IRB on $\text{PD}, \text{LGD}, \text{EAD}, M$). Mention combining external TTC with internal PIT.
2. **"Contrast TTC vs. PIT ratings, and IG vs. speculative default curves."** → TTC ($3$–$5\text{ yrs}$) prevents forced fire-sales by investment-grade mandates; IG curves are **convex** (back-loaded risk, $44.5\times$ jump for $\text{A}$ vs. $17.4\times$ for $\text{Ba}$), HY curves are **concave** (front-loaded survival shock, shrinking hazard rate for survivors). Quote `h(n)` in words.
3. **"Walk through the two-pillar rating architecture and Altman Z-Score limits."** → Pillar 1 (cash flow over accrual profit, restated CF, 4 ratio families, $\text{DSCR} > 1.25\times$, Altman Z-score zones + concentration/public-manufacturer limits) + Pillar 2 (management/governance red flags, industry life cycle & pricing power, LGD-focused risk modifiers, $4\times 25\%$ $1$–$5$ scorecard blended $50/50$, $4$-week diligence to Credit Committee).
4. **"Explain risk-based pricing, EWS monitoring, and Economic Capital."** → Price Leadership 4 layers + cross-subsidisation/adverse selection + `E(r)` formula (headline spread hides default drag); 3 EWS buckets + compounding → out-of-cycle review → IFRS $9$ Stage $1 \to 2$ & IRB $\text{RWA}$ double hit; right-skewed loss curve splitting $\text{EL}$ (spread/provisions) vs. $\text{UL}$ ($\text{EC} = \text{Loss}_\alpha - \text{EL}$).
5. **"Why did Linear Regression beat Random Forest and XGBoost in the Week 9 governance lab?"** → Moderate corporate sample ($n_{\text{train}}=560$) with smooth monotonic links makes trees overfit (bias-variance); cite lower $\text{MAE}$ ($0.806$ vs. $0.856/0.843$) & higher Spearman ($0.739$); discuss **asymmetric error cost** ($\text{BBB}\to\text{A}$ worse than $\text{AAA}\to\text{AA}$), **Model Selection Triad** (Stability $\to$ Predictive Power $\to$ Interpretability), scale sensitivity vs. permutation importance (loses sign & local attribution), and SHAP/challenger-testing governance burden.

## Common Traps to Avoid

- **Treating ratings as issuer-wide stock grades:** Debt has capped upside; a single firm holds *multiple* ratings across senior secured, unsecured, and subordinated debt due to the repayment waterfall.
- **Forgetting the $P(D)$ weight or assuming default always loses money:** In $E(r)$, always weight the default branch by $P(D)$, and remember $R(1+r) > 1$ can make the default return slightly positive even though it's still below $r$.
- **Confusing profit with liquidity, or $\text{EC}$ with regulatory capital:** Accrual profit trapped in receivables/inventory causes illiquid default; **Economic Capital** covers *unexpected* tail loss ($\text{Loss}_\alpha - \text{EL}$), never double-counting $\text{EL}$ already covered by spreads/provisions.
- **Blindly picking complex ML or trusting raw OLS slopes:** Raw OLS magnitudes reflect unit scales (standardise first to compare!), while permutation importance drops sign; without a stable gain beating governance overhead, keep OLS live and ensembles as challengers.
