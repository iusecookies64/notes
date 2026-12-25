> [!info] Beginner-Friendly Lean Notes
> **What This Week Answers:** For the loans and bonds a bank keeps on its balance sheet, how do you measure the worst-case portfolio credit loss over a year (**Credit VaR**), model how defaults bunch up in recessions (**CreditMetrics** vs. **CreditRisk+**), and set profit-maximising loan approval cutoffs in machine learning?
> **Read Time:** ~9–10 min | **Full Detailed Notes:** [Open Original Note](<../../Trimester 4/Financial Risk Analytics/Week 12 - Value at Risk for Credit Risk.md>)

# The Big Picture: Measuring Worst-Case Portfolio Credit Crashes

Week 11 showed how to move credit risk off the balance sheet. **Week 12 measures worst-case tail losses on the loans a bank keeps!** On a bank's balance sheet, **assets** (loans/bonds) minus **liabilities** (deposits/debt) equals **capital** (shareholders' equity — the owners' safety cushion). Average routine defaults are covered by **provisions** (reserves funded from interest income); if a recession causes huge **unexpected losses** that eat through equity capital, the bank becomes **insolvent** (unable to pay depositors!).

```mermaid
flowchart LR
    A["12.1 Credit VaR & Transition Matrices"] --> B["12.2 CreditMetrics (MTM + Copula)"]
    A --> C["12.3 CreditRisk+ (Default-Only + Poisson)"]
    B --> D["12.4 Comparison & Portfolio Strategy"]
    C --> D
    D --> E["12.5 Lab: Profit-Optimal ML Thresholding"]
```

---

# 12.1 Credit Value at Risk (Credit VaR) & Rating Transition Matrices

## What Credit VaR Is — And Why Market VaR Cannot Be Reused

**Credit VaR** is the maximum portfolio credit loss over a chosen horizon (typically **1 year**) that will not be exceeded at a high confidence level $\alpha$ (e.g., $95\%, 99\%, 99.9\%$):

$$
P(\text{Credit Loss} \le \text{Credit VaR}_\alpha) = \alpha, \qquad \text{Economic Capital} = \text{Credit VaR}_\alpha - \text{Expected Loss (EL)}
$$

- *Sign convention:* Reported as a positive dollar loss in the **right tail** of losses $L_\alpha$ (same as initial value minus left-tail ending value, $V_0 - V_{1-\alpha}$). *Example:* USD 20M portfolio (USD 10M A-loan + USD 10M BB-loan); across 10,000 trials, the $5\text{th}$ percentile ending value is USD 18.5M $\implies$ 1-yr $95\%$ Credit VaR $= 20.0 - 18.5 = \mathbf{\text{USD }1.5\text{M}}$!
- *Why subtract EL?* Routine average losses (**EL**) are already covered by **loan spreads & provisions** (*reserves*); **Economic Capital** (internal equity) covers only **Unexpected Loss (UL)** so you don't double-count! *(Example: $\text{EL} = \text{USD }0.4\text{M}$, $99.9\%$ Credit VaR $= \text{USD }2.9\text{M} \implies \text{EC} = \mathbf{\text{USD }2.5\text{M}}$.)*
- **Dual Capital Architecture:** Banks track **Regulatory Capital** (Basel III statutory floor using standard rules) alongside **Economic Capital** (internal proprietary model feeding loan pricing and **RAROC** [Return on Risk-Adjusted Capital]).

**Why Trading-Desk Market VaR Fails on Commercial Loans:**

| Dimension | Market VaR (Trading Book) | Credit VaR (Banking Book) |
| :--- | :--- | :--- |
| **Time Horizon** | **1 day** (liquid stocks/bonds can be sold or **hedged** overnight) | **1 year** (illiquid multi-year loans; matches annual capital planning) |
| **Loss Distribution** | Smooth, roughly symmetric bell curve | Rare discrete events; **heavily right-skewed** fat right tail (capped upside, huge downside in **cyclical** downturns!) |
| **Core Method** | Historical simulation of daily returns | Transition matrices, **CreditMetrics** (**mark-to-market** [captures downgrades + defaults]), **CreditRisk+** (**default-mode** [defaults only]) |

> [!note] Golden Two-Step Rule: Real-World vs. Risk-Neutral Probabilities!
> Running a 1-year Credit VaR simulation uses **two different probability types**:
> 1. **Step 1 — Scenario Generation (Use REAL-WORLD historical probabilities):** Simulating who upgrades, downgrades, or defaults must reflect *actual* real-economy frequencies!
> 2. **Step 2 — Year-End Valuation (Use RISK-NEUTRAL market-implied probabilities):** Repricing surviving loans/bonds/derivatives at Year 1 must use market **credit spreads** (which include **systemic risk & illiquidity premiums**, matching **CVA**).
>
> *Why it matters:* Risk-neutral PDs are **higher** than real-world PDs (e.g., $1.50\%$ market spread vs. $0.50\%$ historical loss). Using risk-neutral PDs in Step 1 wildly exaggerates crash frequency and inflates Credit VaR!

**Credit Correlation — The Central Danger:** In booms, company-specific (**idiosyncratic**) risk dominates and default correlation stays low ($\approx 15\%$–$20\%$). In severe recessions, shared economy-wide (**systemic**) shocks push correlation **above $60\%$**! Raising correlation leaves **Expected Loss completely unchanged**, *but* flattens the middle of the loss curve and shoves mass into the **fat right tail**—spiking Credit VaR!

## Multi-Period Transition Matrices & Ratings Momentum

A **1-year rating transition matrix $P$** (from Moody's/S&P/Fitch or internal grades) lists starting grades on rows and ending grades on columns (rows sum to $100\%$, **main diagonal** = staying put, left = upgrades, right = downgrades, rightmost column = 1-yr default, bottom row = Default **absorbing state** [$100\%$ stays in Default]). Notice Moody's 1970–2013 data jumps >240-fold from **A** ($0.06\%$ 1-yr PD) to **Caa** ($14.55\%$)!

**Why Multi-Year Risk Compounds Non-Linearly:** You *cannot* multiply a 1-yr PD by 5 ($0.06\% \times 5 = 0.30\%$) for a 5-year bond! An A-rated firm can step down $\text{A}\to\text{Baa}\to\text{Ba}\to\text{B}\to\text{D}$, hitting much higher default odds along the way! Under the **Markov property** (next year depends only on *current* rating):

$$
n\text{-Year Matrix: } P^{(n)} = P^n \qquad \Big(\text{e.g., } P^5\Big) \qquad\qquad \text{Sub-Annual Matrix: } P^{(1/k)} = P^{1/k} \qquad \Big(\text{e.g., } P^{1/12}\text{ monthly}\Big)
$$

- *Multi-Year Impact:* On a USD 50M 5-yr A-rated bond, 1-yr EL is just USD 30,000, but 5-yr propagation ($P^5$) jumps EL $35$-fold to **USD 1.05M ($2.1\%$)**—which is why Basel adds **maturity adjustments** for longer loans!
- *2-Year Path Example (States A, B, D):* From A: $92\%$ stay A, $6\% \to\text{B}$, $2\% \to\text{D}$. From B: $4\% \to\text{A}$, $88\%$ stay B, $8\% \to\text{D}$. Two-year default probability from A adds all 3 paths: $(A\to A\to D: 0.92\times 0.02 = 1.84\%) + (A\to B\to D: 0.06\times 0.08 = 0.48\%) + (A\to D\to D: 0.02\times 1.00 = 2.00\%) = \mathbf{4.32\%}$ (higher than naive $2 \times 2\% = 4.00\%$ because of the stepping-stone path through B!).

> [!warning] Caveat: Ratings Momentum Breaks the Markov Assumption!
> **Ratings momentum** means a firm *recently downgraded* (e.g., $\text{BBB}\to\text{BB}$ last year) is **much more likely to fall again** than a firm that has stably sat at $\text{BB}$ for years! Because Markov $P^n$ forgets past history, $P^5$ sits **slightly below** actual empirical 5-year default rates. Treat a static matrix's $12\%$ BB-downgrade rate as a **conservative floor** and apply an upward overlay (or ML survival models with downgrade history) for recently downgraded firms!

---

# 12.2 The CreditMetrics Framework (JPMorgan, 1997)

**CreditMetrics** uses the **entire transition matrix** under a **Mark-to-Market (MTM)** philosophy: if an A-rated bond is downgraded to BBB *without defaulting*, a default-only model books USD 0 loss—but its real tradable market price drops immediately because investors now demand a wider **credit spread** (e.g., $+60\text{ bps} \to +120\text{ bps}$, where **$1\text{ bp}=0.01\%$**), pushing up the discount rate on its fixed future coupons and **face value** (principal)!

## Dual-Outcome Revaluation & OTC Derivatives

On each Monte Carlo trial (10,000+ runs), Step 1 simulates correlated year-end ratings (real-world), and Step 2 values every exposure (risk-neutral):
1. **Non-Default (Migration/Stability):** Discount remaining cash flows using the new grade's **credit spread term structure** (grid by rating & maturity):
   - *Downgrade Example:* USD 5M, 5-yr A-rated bond ($4\%$ coupon, $3\%$ risk-free rate). Downgrade $\text{A}\to\text{BBB}$ lifts discount rate from $3.6\%$ to $4.2\%$, cutting Year-1 bond value to **USD 4,914,000** = an instant **USD 73,000 MTM loss** with zero missed payments!
   - *Forward-Probability Form (for derivatives/exposures with discounted expected net exposure $v_i$):*
     $$
     \text{Migration Loss (no default)} = \sum_i (1 - R)(q_i^* - q_i)\, v_i
     $$
     Downgrade ($q_i^* > q_i$) $\implies$ positive loss; upgrade ($q_i^* < q_i$) $\implies$ negative loss (MTM gain!).
2. **Default:** Scheduled payments stop $\implies \text{Default Loss} = \text{EAD} \times (1 - R)$. *(Comparison on USD 10M loan, $40\%$ recovery: Default loses **USD 6.0M**—$7.5\times$ bigger than a **USD 0.8M** downgrade loss! That creates a loss curve with a dense low-loss **body** [>90% of years] plus a **secondary hump** for downgrades and a **heavy right tail** for clustered defaults!)*
3. **OTC Derivatives:** Incorporates netting and collateral (margin) via a CVA-style formula $\sum_i (1-R)q_i v_i$ from Year 1 onward.

## Correlated Migrations via the Gaussian Copula

How do you correlate discrete letter grades across companies? CreditMetrics uses a **Gaussian copula** fed by observable **equity return correlations ($\rho$)** (since stock movements reflect underlying firm asset health). Each borrower's transition row $p_1, \dots, p_K$ (ordered **left-to-right from Aaa to Default**) maps onto standard normal cutoffs using the inverse normal CDF $N^{-1}(\cdot)$:

$$
z_k = N^{-1}\!\left(\sum_{j=1}^{k} p_j\right)
$$

*(Sign convention: $x = -r$ is a credit deterioration shock—so **large positive $x$** means bad news / default, preserving $\text{Corr}(-r_A, -r_B) = \rho$!)*

- **Threshold Examples:**
  - **A-rated firm** ($0.06\%$ Aaa, $2.56\%$ Aa, $90.73\%$ stay A, $0.06\%$ Default): $z_{\text{Aaa}} = -3.2389$, $z_{\text{Aa}} = -1.9398$, $z_{\text{A}} = +1.5024$; defaults only if **$x_A > +3.2389$**!
  - **B-rated firm** ($4.18\%$ Default): defaults whenever **$x_B > +1.7302$** (much closer wall!).
  - **Baa-rated firm** ($0.04\%$ Aaa, $0.18\%$ Aa, $4.20\%$ A): $z_{\text{Aaa}} = -3.353$, $z_{\text{Aa}} = -2.848$, $z_{\text{A}} = -1.703$.
- **Why Correlation $\rho = 0.2$ Matters:** Under $\rho = 0$, joint default is tiny ($0.0006 \times 0.0418 = 0.0025\%$). With $\rho = 0.2$, the bell-curve oval tilts into the upper-right `(Default, Default)` corner! *(Three paired trials: `(1.2, 0.8)` = adverse move / joint downgrade zone; `(-0.5, -0.3)` = stays in initial bands; `(3.5, 1.8)` = breaches both walls $3.5>3.2389$ & $1.8>1.7302$ $\implies$ **joint default**!)* *(Modern speedups: ML surrogates, **importance sampling** [focusing trials in the tail], rolling correlations, and cloud scaling.)*

---

# 12.3 The CreditRisk+ Model (Credit Suisse FP, 1997)

Wholesale CreditMetrics doesn't fit **retail portfolios** (100,000s of mortgages/cards with no public ratings, stock prices, or spread curves). **CreditRisk+** borrows **actuarial insurance math** (each **obligor** [borrower] = an insured policy; default = an insurance claim) in a super-fast **default-mode** model (binary: $0$ = survive [USD 0 loss], $1$ = default [$\text{EAD}(1-R)$ loss]).

- **Timing vs. Long-Term Equivalence:** Over the long run, CreditMetrics, CreditRisk+, and Vasicek's model give the **same total loss distribution**—they only differ in **timing**! CreditMetrics books partial losses at each downgrade (**time-phased**), whereas CreditRisk+ books **USD 0 on downgrades** and the full loss strictly on default (**cliff-edge**). *(3-loan USD 1M example, $40\%$ recovery: Yr 1 downgrades $\to$ **USD 0**; Yr 2 Loan B defaults $\to$ **USD 600,000**!)*
- **Only 3 Core Inputs & Ultra-Fast Speed:** Needs just exposure count $n$, average PD $q$, and default-rate uncertainty $\sigma_q$—solving analytically via **Poisson polynomials** in **milliseconds**!

## Binomial $\to$ Poisson $\to$ Gamma-Poisson (Negative Binomial)

For huge $n$ and tiny $q$ (**Law of Rare Events**), exact binomial defaults $\binom{n}{m}q^m(1-q)^{n-m}$ simplify to the **Poisson distribution** with expected defaults $\lambda = qn$:

$$
P(m \text{ defaults}) = \frac{e^{-qn}(qn)^m}{m!}
$$

- *When it works:* **Great** for 10,000 retail mortgages at $q=0.3\%$ (<1% error); **poor** for 50 large corporate loans at $q=5\%$ (small $n$, non-tiny $q$).
- *Poisson Example ($\lambda = qn = 4$, fixed $\sigma=0$):* $P(0) = 1.83\%$, $P(3) = 19.53\%$, $P(6) = 10.42\%$; $99.9\text{th}$ percentile = **$11$ defaults** (a symmetric normal guess gives $\approx 10$—ignoring skewness and crisis clustering!).

**Adding Recession Uncertainty (The Gamma-Poisson Mixture):** In real life, the economy-wide default count $\lambda$ isn't constant—it fluctuates across recessions! Modelling $\lambda$ with a **Gamma distribution** (mean $\mu$, std. dev. $\sigma$) turns default counts into a **Negative Binomial distribution** with mean $\mu$ and **overdispersed variance** $\text{Var}(M) = \mu + \sigma^2$ (bottom-up randomness $\mu$ + top-down macro risk $\sigma^2$):

| Default-Rate Uncertainty ($\sigma$, fixed $\mu=4$) | Chance of $0$ Defaults | $99.9\text{th}$ Percentile (# Defaults) |
| :--- | :---: | :---: |
| $\sigma = 0$ (Pure Poisson) | $1.83\%$ | **$11$** |
| $\sigma = 1.0$ (Mild) | $2.81\%$ | **$13$** |
| $\sigma = 2.0$ *(Worked Ex. vs. $\sigma=0.1 \to 11$)* | — | **$17$** ($+54.5\%$ jump!) |
| $\sigma = 5.0$ (High) | $28.14\%$ | **$39$** |
| $\sigma = 10.0$ (Severe) | **$59.38\%$** | **$98$** (nearly $9\times$ jump!) |

Notice three big effects at the *exact same Expected Loss* ($\mu=4$): **(1) explosive tail fattening** ($11\to 98$), **(2) outcome bifurcation** (more quiet zero-default years $1.83\%\to 59.38\%$ offset by giant crash waves!), and **(3) strong convexity** (capital shoots up faster as $\sigma$ grows).

**How Correlation Appears *Without* a Correlation Matrix:** Because all borrowers share the same random macro default rate $Q$ (std. dev. $\sigma_q$), the Law of Total Covariance gives **$\text{Cov}(D_1, D_2) = \text{Var}(Q) = \sigma_q^2 > 0$** automatically! *(Extensions: ML splits retail pools into **prime, near-prime, subprime** $q$'s; a lightweight **multi-category Monte Carlo** uses sector **sensitivity betas** + stochastic LGD; autoregressive/ML macro models fix **temporal persistence** across multi-year recessions.)*

---

# 12.4 Comparing CreditMetrics vs. CreditRisk+ (and Enterprise Strategy)

| Dimension | CreditMetrics (JPMorgan, 1997) | CreditRisk+ (Credit Suisse FP, 1997) |
| :--- | :--- | :--- |
| **Philosophy & Timing** | **Mark-to-Market:** Time-phased losses at every downgrade + default. | **Default-Mode:** Cliff-edge loss only upon default. |
| **Engine & Correlation** | Full transition matrix + **Gaussian copula** (explicit **equity correlations $\rho$**) + Monte Carlo. | **Gamma–Poisson (Negative Binomial)**; **implicit correlation** via shared uncertain macro default rate ($\sigma_q$). |
| **Inputs & Speed** | Heavy ($\ge 5$ layers); slow (hours $\to$ ML surrogates). | Light ($3$ inputs: $n, q, \sigma_q$); ultra-fast (milliseconds!). |
| **Best Fit & Hybrid Role** | **Wholesale** corporate bonds, large loans, OTC derivatives $\to$ **Monthly/Quarterly Strategic Engine**. | **Granular retail** mortgages/cards/SMEs $\to$ **Daily Intraday Operational & Origination Engine**. |

**Four Strategic Balance-Sheet Actions** (paired with **post-sanction monitoring**): **(1) Portfolio rebalancing** within board **risk appetite**, **(2) Securitisation** of concentrated pools, **(3) Loan spread repricing**, and **(4) Economic capital budgeting** ($\text{Credit VaR}_\alpha - \text{EL}$).

---

# 12.5 Applied Lab: ML Credit Classification & Profit-Optimal Thresholding

In loan **underwriting** (approve vs. reject), default ML rules fail badly! The Week 12 Lab tests 3 classifiers on **10,000 retail applicants** (**$80/20$ imbalanced**: $20\%$ default rate; 70/30 stratified split $\to$ 3,000 test cases = 2,399 good, 601 bad) using 12 predictors: 5 affordability (`age`, `monthly_income`, `employment_years`, `loan_amount`, `dti_ratio` [debt-to-income]) + 7 **credit bureau** features (`existing_loans`, `credit_utilization`, `delinquencies_24m`, `bureau_enquiries_6m` [credit hunger], `max_dpd_12m` [max Days Past Due; $90+$ DPD = default], `credit_vintage_years`, `num_active_trade_lines`).

| Model (Test Set, $N=3{,}000$) | ROC-AUC | Precision ($t=0.5$) | Recall ($t=0.5$) | F1 ($t=0.5$) |
| :--- | :---: | :---: | :---: | :---: |
| **Random Forest** | **$0.6492$ (Best)** | $0.5000$ | **$0.0017$ (Terrible!)** | $0.0033$ |
| **Gradient Boosting** | $0.6318$ | $0.3846$ | $0.0499$ | $0.0884$ |
| **Logistic Regression** *(unscaled `lbfgs` warning!)* | $0.6150$ | $0.5750$ | $0.0383$ | $0.0718$ |

> [!warning] Why Default `.predict()` ($t = 0.5$) Causes Disaster!
> Even though Random Forest won ROC-AUC ($0.6492$) and scored **$79.97\%$ raw accuracy**, shallow trees pulled predicted probabilities toward the $20\%$ base rate—so only **2 out of 3,000** applicants had $\hat{p} \ge 0.5$! Its confusion matrix (`TN=2,398, FP=1, FN=600, TP=1`) **approved 600 out of 601 defaulters!**

**Profit-Optimal Thresholding (Asymmetric Unit-Loan Payoffs):**
- Good loan approved: **$+0.06$** ($6\%$ **interest margin** — net profit after funding/costs).
- Bad loan approved: **$-0.55$** ($55\%$ LGD) $\implies$ **Payoff Asymmetry Ratio** $= 0.55 / 0.06 = \mathbf{9.17\text{ good loans}}$ wiped out by **1 single default!**
- At $t = 0.5$, Random Forest loses $2{,}398(0.06) - 600(0.55) = \mathbf{-186.12\text{ units}}$ despite $80\%$ accuracy!
- **Single-Loan Break-Even PD:** $(1-p)(0.06) + p(-0.55) > 0 \implies$
  $$
  p < \frac{0.06}{0.06 + 0.55} = \mathbf{9.84\%}
  $$
- **Sweep Result ($30$ cutoffs $t \in [0.02, 0.60]$):** Optimal cutoff = **$t^* = 0.02$** (**$0\%$ approval, USD 0 profit**)! Why? Because the pool has a **$20\%$ base default rate** and $\text{AUC}=0.6492$ cannot carve out a slice below $9.84\%$ PD—so lending at a flat $6\%$ margin loses money at every active threshold! *(And doubling LGD to $110\%$ crushes break-even PD further to $5.17\%$!)* **Bridge to Week 13:** To lend profitably to riskier pools, banks must replace flat $6\%$ margins with **risk-based pricing & RAROC**!

---

# Quick Exam Cheat Sheet

## Plain-English Word List

| Term | Simple Meaning |
| :--- | :--- |
| **Credit VaR / Economic Capital** | Max 1-yr credit loss at confidence $\alpha$ / internal equity for unexpected tail losses ($\text{Credit VaR}_\alpha - \text{EL}$). |
| **Real-World vs. Risk-Neutral PD** | Actual historical crash odds (Step 1 simulation) vs. higher market-spread-implied odds (Step 2 valuation). |
| **Markov Property ($P^n, P^{1/k}$)** | Next rating depends only on *today's* rating—lets you compute multi-year ($P^n$) and monthly ($P^{1/12}$) matrices. |
| **Ratings Momentum** | Recently downgraded firms are far more likely to downgrade again—violates Markov memorylessness! |
| **CreditMetrics / Gaussian Copula** | JPMorgan's MTM model (downgrades + defaults) correlating discrete grades via **equity correlations ($\rho$)** & $N^{-1}(\cdot)$ cutoffs. |
| **CreditRisk+ / Negative Binomial** | Credit Suisse's fast default-mode model mixing Poisson counts with a Gamma random macro default rate ($\text{Var}=\mu+\sigma^2$). |
| **Outcome Bifurcation / Temporal Persistence** | High $\sigma$ creates more quiet $0$-default years AND giant crash tails / recession defaults clustering across consecutive years. |
| **DPD / DTI / Credit Bureau** | Days Past Due ($90+$ = default) / monthly debt $\div$ gross income / agency tracking multi-lender borrowing history. |
| **Payoff Asymmetry / Break-Even PD** | One $55\%$ LGD default wipes out $9.17$ good loans ($6\%$ margin); profitable only if $p < \text{margin}/(\text{margin}+\text{LGD}) = 9.84\%$. |

## How to Answer Typical Subjective Exam Questions

1. **"Contrast Credit VaR with Market VaR, and explain the two-step real-world vs. risk-neutral probability rule."** — Compare horizons (**1 year** for illiquid, right-skewed banking-book loans vs. **1 day** for liquid, symmetric trading assets). Explain $\text{EC} = \text{Credit VaR}_\alpha - \text{EL}$ (avoids double-counting provisions). Detail **Step 1 (real-world PDs for scenario frequency)** vs. **Step 2 (risk-neutral spread-implied PDs for valuation/CVA)**—noting risk-neutral PDs include systemic/illiquidity premiums and would wildly inflate VaR if misused in Step 1.
2. **"Why can't you multiply a 1-year default probability by 5 for a 5-year bond? Explain matrix powers and ratings momentum."** — Show stepping-stone downgrades ($\text{A}\to\text{B}\to\text{D}$ gave $4.32\%$ vs. linear $4.00\%$; USD 50M 5-yr A-bond EL jumped $35\times$ from USD 30k to USD 1.05M) justifying **$P^{(n)} = P^n$**, **$P^{(1/k)} = P^{1/k}$**, and Basel maturity adjustments. Flag **ratings momentum**: recent downgrades raise near-term fall risk, making Markov $P^5$ slightly understate real multi-year defaults.
3. **"Walk through how CreditMetrics computes portfolio Credit VaR, including the Gaussian copula and MTM revaluation."** — Explain MTM downgrade loss via wider credit spreads (USD 5M bond $\text{A}\to\text{BBB}$ loses USD 73k with zero missed payments; forward-PD formula $\sum(1-R)(q_i^*-q_i)v_i$) vs. default loss $\text{EAD}(1-R)$. Show how $z_k = N^{-1}(\sum_{j=1}^k p_j)$ maps discrete transition rows onto standard normal cutoffs (A default $x>3.2389$ vs. B default $x>1.7302$) and how equity correlation $\rho>0$ tilts density into joint-default tails.
4. **"How does CreditRisk+ model default correlation without a correlation matrix, and when should a bank pick CreditRisk+ over CreditMetrics?"** — Show Binomial $\to$ Poisson ($P(m)=e^{-qn}(qn)^m/m!$, valid for large $n$, small $q$) mixed with a **Gamma** random default rate $\to$ **Negative Binomial** ($\text{Var}=\mu+\sigma^2$). By Law of Total Covariance, shared macro rate $Q$ creates **$\text{Cov}(D_1,D_2) = \sigma_q^2 > 0$** endogenously—spiking $99.9\text{th}$ percentile defaults ($11\to 98$) and causing **outcome bifurcation**. Use the **hybrid enterprise architecture**: CreditRisk+ for fast daily retail/origination checks; CreditMetrics for strategic monthly/quarterly wholesale capital & MTM stress tests.
5. **"Why did a Random Forest with $79.97\%$ accuracy and top ROC-AUC ($0.6492$) lose $-186.12$ units at $t=0.5$, and why was $0\%$ lending optimal in the Week 12 Lab?"** — Explain **class imbalance ($80/20$)** + shallow trees pulling $\hat{p}$ toward $0.20$ $\to$ approving **600 of 601 defaulters** ($0.17\%$ recall!). Derive the **payoff asymmetry ratio ($9.17\times$)** and **break-even PD ($9.84\%$)** from $+0.06$ margin vs. $-0.55$ LGD: with $20\%$ pool default rate and modest AUC, no non-zero cutoff finds a $<9.84\%$ sub-pool $\implies t^*=0.02$ ($0\%$ approval) beats losing money—proving why banks need **risk-based pricing (Week 13)**!
