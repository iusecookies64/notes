> [!info] Lean Exam Briefing
> **The Big Picture:** Credit VaR translates a bank's loan-book tail risk into a single capital number—and this week builds both flagship engines behind it (**CreditMetrics** for wholesale mark-to-market portfolios and **CreditRisk+** for granular retail books), before showing why ML underwriting models must optimize dollar profit rather than raw accuracy.
> **Read Time:** ~7 min | **Full Deep-Dive:** [Open Original Note](<../../Trimester 4/Financial Risk Analytics/Week 12 - Value at Risk for Credit Risk.md>)

# The Big Picture: What This Week Is Really About

Imagine you run a bank. Last week's securitisation lets you bundle and ship some credit risk off your balance sheet through an SPV—but what about the massive pile of corporate loans, bonds, and mortgages you *keep*? Average losses aren't what kill banks; you already price those into interest rates and stash money aside in loan-loss provisions. What actually pushes a bank into insolvency is a **bad year where defaults cluster together**, eating through equity capital until remaining assets can no longer cover deposits and debt.

This week walks you through the entire toolkit banks use to size that danger and keep it profitable. First, **12.1** adapts Value at Risk from liquid trading desks to slow, lopsided loan books, separates routine expected losses from capital-draining unexpected losses, and introduces **rating transition matrices** to track credit risk across multiple years. Then come two legendary 1997 portfolio engines that consume those transition probabilities differently: **CreditMetrics (12.2)** cares about every rating wobble and revalues wholesale loans and bonds mark-to-market, while **CreditRisk+ (12.3)** borrows actuarial insurance math to blast through millions of small retail loans by counting defaults alone. **12.4** pits them side-by-side so you know when to deploy each—and how banks actually run *both* together. Finally, **12.5** zooms into loan origination with a real ML lab, proving that even the best-ranking classifier can bleed money if you blindly trust its default $0.5$ cutoff.

```mermaid
flowchart LR
    A["Transition Matrix (P)"] --> B["CreditMetrics (MTM + Copula)"]
    A --> C["CreditRisk+ (Default-Mode + Gamma-Poisson)"]
    B --> D["Portfolio Credit VaR & Economic Capital"]
    C --> D
    E["ML Underwriting Lab (Profit Threshold)"] -.->|"Feeds borrower PD & approvals"| D
```

---

# 12.1 Credit Value at Risk and Rating Transitions

## Why Trading-Desk Risk Tools Break on Loan Books

A bank's balance sheet has loans and bonds as **assets**, deposits and issued debt as **liabilities**, and equity **capital** ($\text{Assets} - \text{Liabilities}$) as the permanent loss-absorbing cushion. Day-to-day average credit losses are handled by **provisions** funded from interest income; insolvency hits only when unexpected losses wipe out equity.

You can't just reuse a trading desk's daily **Market VaR** engine on commercial loans in the banking book, for three structural reasons:
- **Illiquidity:** Loans are multi-year commitments you can't dump overnight without steep discounts or damaging client relationships.
- **Cyclical, asymmetric payoffs:** Upside is capped (the borrower simply pays back interest and principal), while downside can erase principal—especially in cyclical industries like energy.
- **Right-skewed tail clustering:** In recessions, borrowers fail together, producing fat right tails rather than tidy, symmetric bell-curve swings.

| Dimension | Market VaR | Credit VaR |
| :--- | :--- | :--- |
| **Typical Horizon** | One day | One year |
| **Liquidity** | Liquid, exchange-traded; closed out or hedged in ~1 day | Illiquid multi-year loans and bonds |
| **Loss Shape** | Continuous, dense, roughly symmetric swings | Rare, discrete defaults and migrations; heavily right-skewed |
| **Core Method** | Historical simulation of past daily returns | Transition matrices, CreditMetrics, CreditRisk+ |

## Defining Credit VaR and Economic Capital

**Credit VaR** asks: *over a given horizon (usually one year), what is the worst credit loss we won't exceed at confidence level $\alpha$ (such as $95\%$, $99\%$, or $99.9\%$)?* In a two-loan simulation worth \$20 million initially, if the 5th-percentile worst-case year-end value is \$18.5 million, the one-year $95\%$ Credit VaR is \$1.5 million.

By convention, Credit VaR is reported as a positive loss magnitude in the right tail of the loss distribution—equivalently, the shortfall from initial value $V_0$ to the $(1 - \alpha)$ left tail of ending portfolio value. Two philosophies define what counts as a "loss": **default-mode** (only outright missed payments) and **mark-to-market** (rating upgrades and downgrades too).

Now comes a crucial distinction: don't hold equity equal to the *entire* Credit VaR, or you'll double-count average **Expected Loss (EL)** already covered by loan pricing and provisions. Capital exists for **Unexpected Loss (UL)** above the mean:

$$
\text{Economic Capital} = \text{Credit VaR}_{\alpha} - \text{Expected Loss}
$$

In plain English, this just says your equity cushion only needs to cover the *surprise* tail loss beyond what you already expected to lose in a normal year. (For example, a \$2.9 million $99.9\%$ Credit VaR with \$0.4 million EL needs \$2.5 million of economic capital.)

Banks actually maintain a **dual capital architecture**:
- **Regulatory Capital:** The statutory floor mandated by supervisors (e.g., **Basel III**) using standardized rating matrices and fixed correlation rules to prevent systemic failures and regulatory arbitrage.
- **Economic Capital:** The bank's own internal best estimate using granular internal grades, state-dependent correlations, and ML models—driving loan pricing, capital allocation, and **RAROC** (Return on Risk-Adjusted Capital, covered in Week 13).

## The Two-Step Engine: Real-World vs. Risk-Neutral Probabilities

Running a one-year Credit VaR simulation splits cleanly into two steps, and mixing up their probability measures is a classic exam mistake:
1. **Step 1 — Scenario Generation (Real-World / Historical):** Simulate whether borrowers upgrade, downgrade, or default using actual historical frequencies.
2. **Step 2 — Horizon Valuation (Risk-Neutral / Market-Implied):** Value each surviving loan, bond, or derivative at year-end using probabilities backed out of market **credit spreads** (excess yield over a matching risk-free government bond), matching market pricing and **CVA** (Credit Valuation Adjustment).

Why are risk-neutral default probabilities higher than real-world ones? Because investors dislike defaults clustering in recessions and dislike illiquid corporate debt, so spreads embed a **systemic risk premium** and an **illiquidity premium** on top of actuarial loss. (If a bond pays a $1.50\%$ spread while historical loss averages $0.50\%$, risk-neutral pricing packs the extra $1.00\%$ into an inflated implied default probability.) Feed risk-neutral probabilities into Step 1 by mistake, and you confuse investor fear with crash frequency—overstating Credit VaR and capital needs.

## Credit Correlation: The Real Villain

If $1{,}000$ small loans with $1\%$ default probability were independent, the Law of Large Numbers would pin defaults right around $10$. In reality, shared macroeconomic shocks pull firms down together. Pairwise correlation sits around **$15\%$–$20\%$** in calm expansions (where firm-specific, **idiosyncratic** factors dominate), but jumps **above $60\%$** in severe recessions (where **systemic** shocks dominate).

Here's the nasty twist: raising correlation leaves **Expected Loss completely unchanged** (averages simply add up), yet drains probability mass out of the safe middle and dumps it into the **right tail**—fattening tails and spiking Credit VaR. Assuming static correlation or independence leaves banks undercapitalized right when a crisis hits.

## Rating Transition Matrices and Multi-Period Risk

Both flagship models start from a one-year **rating transition matrix** $P$ (from Moody's, S&P, Fitch, or internal bank grades). Moody's scale **Aaa, Aa, A, Baa, Ba, B, Caa, D** mirrors S&P/Fitch's **AAA, AA, A, BBB, BB, B, CCC, D**, with **Aaa–Baa / AAA–BBB** as investment-grade. Each row gives probabilities summing to $1$ from an initial rating to every ending rating: the largest numbers sit on the **main diagonal** (staying put), upgrades sit left, downgrades sit right, the rightmost column is one-year default probability, and the bottom row (Default) is an **absorbing state** ($100\%$ chance of staying in Default).

In Moody's 1970–2013 data, one-year default probability jumps more than **$240$-fold** from A ($0.06\%$) to Caa ($14.55\%$), while retention drops from roughly $91\%$ to $71.07\%$. That's why scaling a one-year rate linearly over a five-year bond (e.g., $0.06\% \times 5 = 0.30\%$) wildly understates risk: a borrower can step *down* the ladder first ($\text{A} \to \text{Baa} \to \text{Ba} \to \text{B} \to \text{D}$) into far riskier hazard zones. Under the **Markov property** (tomorrow depends only on *today's* rating, not past history), multi-year and sub-annual matrices follow matrix powers and fractional roots:

$$
P^{(n)} = P^n \qquad \text{and} \qquad P^{(1/k)} = P^{1/k}
$$

In plain English, this just says multiplying the one-year matrix by itself $n$ times chains all possible stepping-stone paths over $n$ years (and taking a $1/k$ root slices it into six-month, quarterly, or monthly steps). On a \$50 million five-year A-rated bond, five-year propagation blows expected loss up from the myopic one-year \$30,000 figure to **\$1.05 million** ($2.1\%$ of value)—a $35$-fold jump! Even in a tiny 3-state two-year example, the indirect path $A \to B \to D$ pushes cumulative default to **$4.32\%$** instead of the naive $4.00\%$. That compounding hazard is why **Basel maturity adjustments** charge more capital for longer loans.

> [!warning] The Markov Blind Spot: Ratings Momentum
> Real borrowers aren't memoryless. **Ratings momentum** means a firm *recently downgraded* is much more likely to slide again than a firm sitting stably at that same rating—driven by lingering distress and agencies' habit of adjusting grades in small steps. Because $P^n$ erases history, matrix-derived multi-year default rates sit **slightly below** realized empirical rates. Treat the raw matrix number for a freshly downgraded firm as a **conservative floor**, not the whole story.

Today, ML upgrades this pipeline in four places: granular transition/hazard models (capturing downgrade history and macro cycles), ML surrogates that approximate expensive simulations in milliseconds, dynamic regime-switching correlation engines, and automated backtesting for drift.

---

# 12.2 The CreditMetrics Framework

Released by **JPMorgan in 1997**, **CreditMetrics** takes the *entire* transition matrix and builds a full wholesale portfolio loss distribution—covering corporate bonds, commercial loans, and OTC derivatives.

## Mark-to-Market: Why Downgrades Hurt Before Default

Suppose you hold a performing \$5 million, five-year A-rated bond paying a $4\%$ coupon. If the issuer gets downgraded to BBB—no missed payments, no default—a default-only book-value model logs **\$0 loss**. In reality, the bond's market price drops right away! CreditMetrics uses a **mark-to-market (MTM)** approach because a downgrade widens the issuer's **credit spread** (quoted in **basis points**, where $100\text{ bps} = 1\%$), bumping up the discount rate applied to fixed future coupons and principal.

In the lecture's illustration, widening from $60\text{ bps}$ (A) to $120\text{ bps}$ (BBB) knocks the bond's value down to \$4,914,000—an immediate **\$73,000 MTM loss** with zero missed payments. Because spreads vary with maturity, CreditMetrics assigns a full **term structure of credit spreads** to each rating (either frozen today or linked to a stochastic credit spread index).

## Dual-Outcome Monte Carlo Valuation

On every trial of a **$10{,}000+$ run Monte Carlo simulation**, CreditMetrics simulates correlated year-end ratings using real-world probabilities (Step 1), then prices every exposure at risk-neutral values (Step 2) using one of two branches:
- **No default (migration or unchanged):** Revalue remaining cash flows at the new rating's spread curve; loss equals baseline PV minus new PV (positive for downgrades, negative/gain for upgrades).
- **Default:** Scheduled cash flows stop, and the bank takes a **Loss Given Default (LGD)** hit:

$$
\text{Default Credit Loss} = \text{EAD} \times (1 - R)
$$

In plain English, this says you lose whatever portion of your Exposure at Default ($\text{EAD}$) you *can't* salvage via the recovery rate $R$. Compare both branches on a \$10 million exposure with $40\%$ recovery: a downgrade might cost \$0.8 million, whereas default costs **\$6.0 million**—$7.5\times$ bigger. Across thousands of trials, that gap creates a **two-regime loss distribution**: a crowded low-loss body ($>90\%$ of trials) from small migrations, and a long, heavy right tail from rare clustered defaults.

What about **OTC derivatives** like swaps or forwards? Unlike a fixed loan, their exposure swings randomly—you only lose money if the counterparty defaults *when the contract is worth something to you*. **Netting** (offsetting trades with the same counterparty) and **collateral (margin)** shrink that net exposure. CreditMetrics slices future time into forward intervals $i$ and books a **CVA-style expected default cost** (summing LGD $\times$ forward default probability $q_i$ $\times$ discounted net exposure $v_i$). For non-default rating shifts, the migration loss simply tracks the change in those forward default probabilities $(q_i^* - q_i)$: positive loss when spreads widen ($q_i^* > q_i$), and a gain when they tighten. (For example, on a \$10 million slice at $40\%$ recovery, $q_i$ rising from $1\%$ to $2\%$ costs \$60,000, while dropping to $0.5\%$ gains \$30,000.)

## Simulating Correlated Migrations: The Gaussian Copula

Rating labels are discrete letters, not continuous numbers you can plug into a covariance matrix. CreditMetrics solves this with a **Gaussian copula** powered by observable **equity return correlations** ($\rho$)—since equity is a residual claim on firm assets, stocks moving together signal underlying credit health moving together.

Each trial draws correlated standard normal shocks $(x_A, x_B)$ and slices the bell curve left-to-right from **Aaa** (far left, $x \ll 0$) to **Default** (far right, $x \gg 0$) using the inverse standard normal CDF $N^{-1}(\cdot)$:

$$
z_k = N^{-1}\!\left(\sum_{j=1}^{k} p_j\right)
$$

In plain English, this stacks each rating's transition probability side-by-side along the standard normal curve so that a random bell-curve draw lands in rating $k$ with the exact right probability $p_k$. Under Hull's deterioration sign convention ($x_i = -r_i$), big *positive* draws mean trouble—and positive correlation $\rho$ keeps both firms moving toward bad outcomes together.

An A-rated firm sits far from default ($x_A > +3.2389$), whereas a B-rated firm sits much closer to the cliff ($x_B > +1.7302$). With $\rho = 0$, the joint bell curve is circular and joint default is tiny ($\approx 0.0025\%$); turn on positive correlation ($\rho = 0.2$), and the ellipse tilts straight into the upper-right `(Default, Default)` quadrant, clustering joint downgrades and joint defaults.

Comparing three modeling choices on the same portfolio highlights why this matters:
- **Independent migrations ($\rho = 0$):** Shocks cancel out, giving a dangerously narrow distribution that understates capital.
- **Default-only:** Captures far-tail defaults, but misses the entire middle band of downgrade losses.
- **CreditMetrics (correlated MTM):** Right-skewed, fat-tailed, with a **secondary hump** capturing intermediate downgrade losses alongside far-tail defaults.

Because full enterprise Monte Carlo historically took *hours* on clusters, modern teams speed it up with **ML surrogate models** (millisecond approximations for intraday limits), **importance sampling** (focusing trials on the extreme tail), **neural network approximators**, **dynamic rolling correlations**, **cloud scaling**, **explainability layers**, and ML-estimated spreads/recoveries for thinly traded or unrated names.

---

# 12.3 The CreditRisk+ Model

Flip from Wall Street corporate bonds to Main Street retail banking: tens of thousands or millions of small, **granular** mortgages, credit cards, and auto loans. There are no public ratings, no traded stocks, and no credit spread curves. That's where **CreditRisk+**—released in **1997** by **Credit Suisse Financial Products**—shines.

## Actuarial Default-Mode: Fast, Minimal, and Cliff-Edge

CreditRisk+ borrows straight from insurance: each borrower (**obligor**) is like a policy, and each default is a claim. It's a strict binary **default-mode** model—either you survive (\$0 loss) or you default ($\text{EAD} \times (1 - R)$). Intermediate downgrades are completely ignored.

Here's a subtle exam favorite: under identical economic assumptions, **CreditMetrics**, **CreditRisk+**, and **Vasicek's model** produce the **same theoretical cumulative loss distribution over the long run**. They differ purely in **loss recognition timing**:
- **CreditMetrics (time-phased):** Books small losses gradually at every downgrade (reversing them on upgrades).
- **CreditRisk+ (cliff-edge):** Books \$0 through downgrade after downgrade—like three \$1 million loans (40% recovery) logging \$0 in Year 1 despite downgrades, then suddenly eating \$600,000 in Year 2 when the B-rated loan defaults.

Dropping MTM migrations slashes complexity. Instead of five-plus data layers and hours of simulation, core CreditRisk+ needs just **three inputs**—exposure count $n$, average default probability $q$, and default-rate uncertainty $\sigma_q$—and solves loss probabilities analytically in **milliseconds** using Poisson polynomial equations.

## From Binomial to Poisson (Law of Rare Events)

With $n$ independent loans defaulting at rate $q$, exact default counts follow a **binomial distribution**, which explodes computationally with factorials when $n$ hits $10{,}000$ to $1{,}000{,}000$. When $n$ is large and $q$ is small (the **Law of Rare Events**), it collapses cleanly to the **Poisson distribution** (even if individual loans have slightly different small default rates):

$$
P(m \text{ defaults}) = \frac{e^{-qn}(qn)^m}{m!}
$$

In plain English, this gives the probability of seeing exactly $m$ defaults when you expect $\lambda = qn$ defaults on average. Know when *not* to use it: on **50 large corporate loans at $5\%$ PD**, $n$ is too small and $q$ too large (poor fit); on **10,000 retail mortgages at $0.3\%$ PD**, the error is under **$1\%$** (ideal fit).

## The Secret Sauce: Gamma–Poisson and Endogenous Correlation

A fixed-rate Poisson model ($\sigma = 0$) fails badly at Basel's **$99.9\text{th}$ percentile** ($1$-in-$1{,}000$-year standard)—and a naive symmetric bell-curve approximation fails too (on $\text{Poisson}(4)$, mean $4$, std dev $2$, naive normal gives $\approx 10$ defaults). CreditRisk+ captures real-world recession clustering by letting the expected default count $\lambda = qn$ itself be **random**, drawn from a strictly positive, right-skewed **Gamma distribution** with mean $\mu$ and standard deviation $\sigma$.

Mixing Poisson counts with a Gamma rate yields a **Negative Binomial distribution** with unchanged mean $\mu$, but **overdispersed** variance:

$$
\text{Var}(M) = \mu + \sigma^2
$$

In plain English, total swinginess equals bottom-up random noise ($\mu$) *plus* top-down macroeconomic uncertainty ($\sigma^2$). Watch what happens when we hold $\mu = 4$ fixed and dial up macro uncertainty $\sigma$:

| Default-Rate Std. Dev. ($\sigma$) | Chance of $0$ Defaults | $99.9\text{th}$ Percentile (# Defaults) |
| :--- | :---: | :---: |
| $\sigma = 0$ (Pure Poisson) | $1.83\%$ | $11$ |
| $\sigma = 1.0$ (Mild uncertainty) | $2.81\%$ | $13$ |
| $\sigma = 5.0$ (High uncertainty) | $28.14\%$ | $39$ |
| $\sigma = 10.0$ (Severe uncertainty) | $59.38\%$ | $98$ |

Three massive takeaways jump off that table:
1. **Explosive tail fattening:** Even from $\sigma = 0.1$ to $\sigma = 2.0$, the $99.9\text{th}$ percentile jumps from $11$ to $17$ defaults (**$+54.5\%$**)—and by $\sigma = 10$, it hits **$98$** (nearly $9\times$ higher!), all with the *exact same* average loss of $4$.
2. **Outcome bifurcation:** To keep the average at $4$ while allowing rare disasters, a positive Gamma curve packs mass near zero—pushing zero-default years from $1.83\%$ to $59.38\%$. You get long stretches of calm punctuated by sudden crisis waves.
3. **Strong convexity:** Moving $\sigma$ from $0 \to 1$ adds just $2$ defaults to the tail, while $5 \to 10$ adds **$59$**. Calm-period linear extrapolations get obliterated in volatile regimes.

And notice the magic trick: **CreditRisk+ has NO correlation matrix $\rho_{ij}$!** Positive default correlation emerges **endogenously** because every borrower shares the same uncertain macro default rate $Q$. Given $Q$, defaults are conditionally independent—yet unconditional covariance equals $\text{Var}(Q) = \sigma_q^2$. If $\sigma_q = 0$, defaults are independent; the moment $\sigma_q > 0$, defaults cluster automatically.

To handle mixed loan types (corporate, retail, small business) and random LGD, a lightweight **multi-category Monte Carlo extension** draws a global Gamma macro regime, scales it by each sector's **sensitivity beta**, draws conditional Poisson default counts, samples LGD, and sums losses. Because real recessions persist across consecutive years (**temporal persistence**), modern setups add **autoregressive time-series** links and **ML models** fed by leading indicators (unemployment, credit spreads, GDP growth)—plus ML segmentation into **prime, near-prime, and subprime** tiers instead of one flat $q$.

---

# 12.4 Comparing CreditMetrics and CreditRisk+

Banks don't treat these two as mortal enemies—they run a **hybrid dual-model enterprise architecture**, matching each tool to the job it does best:

| Dimension | CreditMetrics (JPMorgan, 1997) | CreditRisk+ (Credit Suisse FP, 1997) |
| :--- | :--- | :--- |
| **Risk Philosophy** | **Mark-to-Market (MTM):** Upgrades, downgrades, and defaults | **Default-Mode (Actuarial):** Survival vs. default only |
| **Loss Timing** | Early, time-phased at each downgrade | Cliff-edge: \$0 on downgrades, full loss at default |
| **Math Engine** | Transition matrix + Gaussian copula + Monte Carlo (+ CVA) | Binomial $\to$ Poisson; Gamma–Poisson (Negative Binomial) |
| **Correlation** | Explicit Gaussian copula via **equity return correlations** ($\rho$) | Implicit/endogenous via shared **uncertain default rate** ($\sigma_q$) |
| **Data Inputs** | Heavy ($\ge 5$ layers: matrices, spreads, correlations, ratings, recoveries) | Light ($3$ core inputs: $n$, $q$, $\sigma_q$) |
| **Speed** | Slow (hours on clusters; ML surrogates accelerate) | Ultra-fast (milliseconds analytically via polynomials) |
| **Best Fit** | Wholesale corporate bonds, large loans, OTC derivatives | Granular retail books (mortgages, cards, small business) |
| **Hybrid Role** | **Strategic engine:** monthly/quarterly capital & stress tests | **Operational engine:** intraday limits & real-time origination checks |

Paired with **post-sanction monitoring** (watching borrower health after disbursement), these engines drive four real-world decisions: **portfolio rebalancing** to stay inside the board's **risk appetite**, **risk transfer via securitisation**, **loan pricing adjustments** for riskier segments, and **economic capital budgeting** across divisions.

---

# 12.5 Applied Lab: Credit Risk Classification and Profit-Optimal Thresholding

Up to now we've taken borrower default probabilities as given—but at loan **underwriting**, ML classifiers *produce* those probabilities and decide who gets approved. This week's lab tests whether standard ML evaluation actually makes money.

## Experimental Setup and Model Benchmark

The dataset (`credit_risk_classifier_dataset.csv`) holds $10{,}000$ retail applicants with an **$80/20$ class imbalance** (**$20.0\%$** default rate). Dropping `applicant_id` and target `default_flag`, models train on **$12$ predictors**:
- **Affordability & Demographics (5):** `age`, `monthly_income`, `employment_years`, `loan_amount`, `dti_ratio` (debt-to-income).
- **Credit Bureau & Behavior (7):** `existing_loans`, `credit_utilization`, `delinquencies_24m`, `bureau_enquiries_6m` (hard pulls signaling credit hunger), `max_dpd_12m` (max days past due; $90+$ usually means default), `credit_vintage_years`, and `num_active_trade_lines`.

A stratified $70/30$ split (`random_state=120`) produces a $3{,}000$-applicant test set ($2{,}399$ good loans, $601$ defaults):

| Model | ROC-AUC | Precision ($t = 0.5$) | Recall ($t = 0.5$) | F1 ($t = 0.5$) |
| :--- | :---: | :---: | :---: | :---: |
| **Random Forest** | **$0.6492$** | $0.5000$ | $0.0017$ | $0.0033$ |
| **Gradient Boosting** | $0.6318$ | $0.3846$ | $0.0499$ | $0.0884$ |
| **Logistic Regression** | $0.6150$ | $0.5750$ | $0.0383$ | $0.0718$ |

*(Side note: Logistic Regression threw a `ConvergenceWarning` under `lbfgs` because numerical features like `monthly_income` and `dti_ratio` weren't scaled first.)*

## Why the Default $0.5$ Threshold Fails Spectacularly

Random Forest wins on **ROC-AUC** ($0.6492$), yet its recall at $t = 0.5$ is a catastrophic **$0.0017$**! Its confusion matrix exposes the trap: with $80\%$ good borrowers and shallow trees (`max_depth=6`) pulling predicted probabilities toward the $20\%$ base rate, only **2 out of 3,000** applicants even cross $\hat{p} \ge 0.5$. So scikit-learn's `.predict()` boasts **$79.97\%$ accuracy**—while approving **600 out of 601 defaulters** (FN) and catching just **1** (TP)!

## Profit-Optimal Thresholding and the Break-Even Formula

Lending payoffs are brutally asymmetric. Per unit loan ($1.0$), approving a good loan earns **$+0.06$** ($6\%$ **interest margin**—distinct from OTC *margin* collateral), while approving a default loses **$-0.55$** ($55\%$ LGD, $45\%$ recovery). That's a payoff asymmetry ratio of $0.55 / 0.06 \approx \mathbf{9.17}$ good loans wiped out by *one* default. At $t = 0.5$, Random Forest's $79.97\%$ accuracy loses **$-186.12$ loan units**.

Sweeping 30 thresholds across $t \in [0.02, 0.60]$ finds the profit-optimal cutoff at **$t^* = 0.02$**—an approval rate of **$0.0\%$** and profit of **$0$**! The single-loan break-even PD tells you instantly why lending stops completely:

$$
p < \frac{0.06}{0.06 + 0.55} \approx 9.84\%
$$

In plain English, you only make money on borrower segments whose true default rate stays **below $9.84\%$**. Because the pool averages **$20.0\%$** defaults and an AUC of $0.6492$ can't cleanly carve out a sub-$9.84\%$ pocket at thresholds above $0.02$, *not lending at all* beats every active cutoff.

> [!summary] Three Lab Rules to Carry Into the Exam
> 1. **Never use `.predict()` ($t = 0.5$) out of the box** on imbalanced lending data—it assumes symmetric error costs.
> 2. **Expect the recall vs. volume trade-off:** Lowering $t$ catches more defaulters but shrinks approval rates.
> 3. **LGD squeezes break-even PD brutally:** Doubling LGD from $55\%$ to $110\%$ slams break-even PD from $9.84\%$ down to $5.17\%$—which is exactly why **Week 13** introduces **risk-based pricing** and **RAROC** instead of a flat $6\%$ margin.

---

# Exam Cheat Sheet: Key Points to Write

## Key Terms & Plain-English Meanings

| Term / Acronym | Plain-English Meaning |
| :--- | :--- |
| **Credit VaR ($\text{Credit VaR}_\alpha$)** | Worst credit loss over a horizon (typically 1 year) not exceeded with confidence $\alpha$. |
| **EL vs. UL** | Expected Loss (mean, covered by provisions/pricing) vs. Unexpected Loss (tail surprise above EL, covered by capital). |
| **Economic vs. Regulatory Capital** | Internal best-estimate equity buffer ($\text{Credit VaR}_\alpha - \text{EL}$) vs. Basel III statutory minimum floor. |
| **Real-World vs. Risk-Neutral PD** | Historical event frequency (for Step 1 simulation) vs. spread-implied price (for Step 2 valuation; higher due to risk & illiquidity premiums). |
| **Rating Transition Matrix ($P$)** | Grid of 1-year upgrade/stay/downgrade/default probabilities; Default row is absorbing; powers $P^n$ assume Markov memorylessness. |
| **Ratings Momentum** | Recently downgraded firms keep sliding faster than seasoned peers—violating the Markov assumption. |
| **Credit Spread & Basis Point** | Excess corporate yield over risk-free government debt; $1\text{ bp} = 0.01\%$ ($100\text{ bps} = 1\%$). |
| **Gaussian Copula** | Maps discrete transition rows onto correlated standard normal draws using equity return correlations ($\rho$). |
| **EAD, $R$, LGD** | Exposure at Default, Recovery Rate, and Loss Given Default ($\text{LGD} = 1 - R$). |
| **CVA / Netting / Collateral** | Market-consistent discount for counterparty default risk; netting & margin reduce OTC derivative exposure. |
| **Negative Binomial (Gamma–Poisson)** | Compound default-count model in CreditRisk+ mixing Poisson noise with uncertain Gamma default rate; creates overdispersion & endogenous correlation. |
| **Temporal Persistence** | Consecutive recession years stay correlated; naive independent yearly Gamma draws understate multi-year clustering. |
| **DPD / `dti_ratio` / Credit Bureau** | Days Past Due ($90+$ typically default), debt-to-income ratio, and multi-lender repayment history agency. |

## If Asked in the Exam

- **"Why can't Market VaR be used for a corporate loan book?"** — Contrast 1-day liquid, symmetric, closeable trading-desk positions vs. 1-year illiquid, cyclical, asymmetric, right-skewed banking-book loans; cite historical simulation vs. portfolio credit models.
- **"Explain the two-step Credit VaR engine and probability measures."** — Step 1 uses **real-world** probabilities to simulate credit states; Step 2 uses **risk-neutral** spread-implied probabilities for year-end valuation (consistent with CVA). Explain the systemic + illiquidity premium gap.
- **"How does correlation affect EL, Credit VaR, and CreditMetrics vs. CreditRisk+?"** — Higher correlation keeps EL unchanged but shifts mass to the right tail (spiking VaR). CreditMetrics uses an explicit Gaussian copula ($\rho$ from equity returns); CreditRisk+ generates correlation endogenously via shared uncertain macro rate $Q$ ($\text{Cov} = \sigma_q^2$).
- **"Compare CreditMetrics and CreditRisk+ (and how banks use both)."** — Hit all 8 table rows: philosophy, timing (time-phased vs. cliff-edge, noting long-term equivalence including Vasicek), engine, correlation, inputs ($5+$ vs. $3$), speed (hours vs. ms), portfolio fit (wholesale vs. retail), and hybrid enterprise roles.
- **"Why did the highest-AUC lab model lose money at $t = 0.5$?"** — Explain $80/20$ imbalance + shallow trees pulling $\hat{p}$ below $0.5$ (79.97% accuracy, 0.17% recall, 600/601 defaulters approved, $-186.12$ loss). Derive break-even PD ($9.84\%$) vs. $20\%$ pool rate and $9.17\times$ payoff asymmetry, explaining why $t^* = 0.02$ gave $0\%$ approval and motivates Week 13 risk-based pricing.

## Common Traps to Avoid

- **Double-counting EL in Economic Capital:** Economic Capital is $\text{Credit VaR}_\alpha - \text{EL}$, *not* full Credit VaR. (Provisions cover EL; equity capital covers UL.)
- **Feeding risk-neutral PDs into Step 1:** Inflates simulated crash frequency because risk-neutral PDs bake in risk aversion and illiquidity premiums.
- **Scaling 1-year PD linearly over $n$ years:** Ignores stepping-stone downgrades into higher-hazard tiers; use $P^n$—and remember *even* $P^n$ slightly understates realized multi-year defaults due to **ratings momentum**.
- **Using Poisson on small, high-PD corporate books or confusing *margin*:** Poisson needs large $n$ and small $q$; and retail lending *interest margin* (profit rate) is completely different from OTC derivative *margin* (posted collateral).
