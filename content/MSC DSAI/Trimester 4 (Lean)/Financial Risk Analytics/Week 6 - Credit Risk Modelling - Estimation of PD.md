> [!info] Lean Exam Briefing
> **The Big Picture:** Every bank's credit loss engine hinges on estimating the Probability of Default ($PD$)—and this week walks you up the entire modeling ladder, from simple risk buckets to logistic scorecards, Bayesian updates, machine learning challengers, regulatory governance, and real-world calibration.
> **Read Time:** ~7 min | **Full Deep-Dive:** [Open Original Note](<../../Trimester 4/Financial Risk Analytics/Week 6 - Credit Risk Modelling - Estimation of PD.md>)

# The Big Picture: What This Week Is Really About

Imagine you run a bank's lending desk. Before you hand a borrower a single dollar (or rupee), you need to answer one deceptively simple question: *how likely is this borrower to stop paying us back within the next year?* That number—the **Probability of Default ($PD$)**—is the heartbeat of modern credit risk. Unlike how much money is left on the loan or what collateral you can seize, $PD$ depends on messy, shifting human and corporate behavior, which makes it the most volatile and error-prone number in your entire loss calculation.

This week tells one continuous story about how banks solve that problem—and how each clever solution bumps into a new headache that forces the next leap forward:

```mermaid
flowchart LR
    A["Risk Buckets (6.1)"] -->|"Too sparse & cliffy"| B["Logistic Regression (6.2)"]
    B -->|"Fails with sparse data"| C["Bayesian PD (6.2)"]
    B -->|"Misses non-linearities"| D["ML Models (6.3)"]
    D -->|"Black-box & drift risk"| E["Governance & Calibration (6.3–6.4)"]
```

You start in **Section 6.1** with banking fundamentals and discrete **risk buckets**, which fix pooled-average pricing disasters—until combining too many variables explodes into empty cells. **Section 6.2** swaps clunky buckets for smooth **logistic regression** (the industry's auditable workhorse) and introduces **Bayesian updating** for brand-new products or rare-default loans where historical data barely exists. **Section 6.3** brings in **machine learning**—SVMs, Random Forests, and Neural Networks—to capture twisted real-world interactions, immediately balancing accuracy against regulatory explainability, fairness, and drift governance. Finally, **Section 6.4** puts everything onto real retail and credit-bureau datasets to show what separates a textbook model from a safe, calibrated, leakage-free bank scorecard.

---

# 6.1 Foundations of PD Estimation & Risk Bucketing

## What PD Is—and Why a 1% Error Hurts So Much

In commercial banking, **default** means legally failing to honor scheduled principal or interest payments—commonly triggered once an account hits **$90$ days past due**. **Probability of Default ($PD$)** is the chance that happens, almost universally standardized to a **12-month horizon**. Banks pick one year for two practical reasons: it matches annual financial reporting, tax, and budgeting cycles, and it puts a $3$-year personal loan, a $10$-year corporate facility, and a $25$-year mortgage on the same yardstick.

$PD$ enters every bank balance sheet through the foundational **Expected Loss ($EL$)** equation:

$$
EL = PD \times EAD \times LGD
$$

In plain English, this just says: *your average expected loss equals the chance of default ($PD$), times how much is owed when default hits (**Exposure at Default**, $EAD$), times the fraction you cannot recover after liquidating collateral or going through bankruptcy (**Loss Given Default**, $LGD = 1 - R$, where $R$ is the recovery rate).*

Because $EL$ is strictly linear in $PD$, small errors echo loudly. In the source's **single-loan example** (a \$1,000,000 mortgage, $2\%$ $PD$, $55\%$ recovery so $LGD = 45\%$), expected loss is \$9,000. Remember, no single loan actually loses \$9,000—it either pays back (\$0 loss, $98\%$ chance) or defaults (losing \$450,000, $2\%$ chance)—so \$9,000 is the *portfolio average*. Yet nudging $PD$ by just $\pm 1$ percentage point swings $EL$ by $\pm \$4,500$ ($\pm 50\%$). Across a **multi-tier portfolio** (1,000 small-business loans of 5 lakh each at $50\%$ $LGD$), the riskiest Tier C borrowers ($PD = 5\%$) are only $20\%$ of the customer count but drive **$46.5\%$ of total expected loss**—pushing the exposure-weighted average $PD$ to $2.15\%$.

That sensitivity feeds three core banking jobs:
- **Risk-Based Pricing:** Interest rates must cover funding costs, operating expenses, profit margin, and $EL$. Overestimate $PD$ and safe borrowers walk to competitors; underestimate it and risky borrowers pile in.
- **ECL Provisioning (IFRS 9):** Accounting reserves deducted from current profits to absorb *expected* average losses.
- **Regulatory Capital (Basel IRB):** Shareholders' equity buffers held to survive *unexpected* downturn losses without insolvency.

## One Borrower, Two Time Horizons: PIT vs. TTC

Because defaults spike in recessions and calm down in booms, banks actually track *two* flavors of $PD$:

| Dimension | Point-in-Time (PIT) $PD$ | Through-the-Cycle (TTC) $PD$ |
| :--- | :--- | :--- |
| **What It Uses** | Borrower fundamentals *plus* current macro conditions (unemployment, GDP) | Smooths out short-term booms and recessions over a full cycle |
| **Behavior** | Volatile; jumps in recessions, drops in booms | Stable; moves mainly on permanent structural shifts |
| **Main Uses** | Real-time pricing, loan approval, forward-looking **IFRS 9** provisioning | **Basel** regulatory capital and long-term solvency planning |

Why do regulators insist on TTC for capital buffers? To prevent **procyclicality**. If capital charges jumped every time PIT $PD$ spiked during a recession, every bank would scramble for expensive equity at the exact same moment, slash lending, trigger more defaults, and turn a downturn into a full-blown credit crunch.

## Retail vs. Corporate PD—and Watching Loans After Sanction

Estimating $PD$ looks very different depending on who is borrowing. **Retail lending** (mortgages, personal loans) deals with high volumes of standardized **term loans** on fixed repayment schedules. Mortgages also enforce **$80\%\text{–}90\%$ Loan-to-Value (LTV) caps**, creating a $10\%\text{–}20\%$ borrower equity cushion. Because $EAD$ and $LGD$ are mostly pinned down by contract and collateral, $PD$—driven by **credit bureau scores** (like **CIBIL** in India), income, and repayment history—does the heavy lifting.

**Corporate lending** is bespoke and messy, combining three data streams: **financial statements** (focusing on *cash flow ratios* rather than accrual profit, plus corporate *leverage*—debt relative to equity/assets), **market data** (equity volatility and bond spreads), and **external ratings** (Moody's, S&P, CRISIL). Those sources rarely agree, as the **Kaveri Steels** comparison shows: a $\text{BBB}$ historical rating maps to **$0.17\%$** (Moody's global scale) or **$3.30\%$** (CRISIL domestic scale), whereas a **reduced-form hazard-rate model** using a $300\text{ bps}$ ($3\%$) bond yield spread and $40\%$ recovery ($\lambda = s / (1 - R) = 5\%$) implies **$4.88\%$** 1-year $PD$ ($22.12\%$ over 5 years, less than $5 \times 4.88\%$ because a firm can only default once!), and a **structural Merton model** puts it at **$6.66\%$**. Market-implied numbers run higher than historical defaults because bond spreads bake in downturn risk premia and illiquidity premia.

And the job doesn't end at **loan sanction**. Especially on revolving **corporate cash-credit facilities**, banks watch **early warning signals** well before the $90$-day default line: **Special Mention Account (SMA)** tags ($1\text{–}90$ days overdue in India), **cheque bounces**, and **declining account turnover**—reacting quickly with **repricing** or **limit tightening**.

> [!warning] Three Real-World Reality Checks
> First, never confuse **ex-ante $PD$** (a forward-looking forecast) with the **realized default rate** (ex-post history). Second, watch out for **low-default portfolios (LDPs)** like sovereign debt (almost zero defaults), **economic cycle distortion** (boom-only training data), and the **accuracy vs. interpretability** tug-of-war. Third, regulators require annual **out-of-sample backtesting**—repeatedly under-predicting defaults can cost a bank its IRB approval.

## Risk Segmentation and Bucketing

Suppose you blend **prime** borrowers ($1\%$ $PD$) and **subprime** borrowers ($25\%$ $PD$) into one pool and price everyone at a $5\%$ average. Prime borrowers realize they're being overcharged and leave; subprime borrowers realize they're getting a bargain and flood in. That death spiral is **adverse selection**.

Banks stop it with two steps: **risk segmentation** (finding the attributes that predict default) and **risk bucketing** (grouping similar borrowers into homogeneous grades, typically via decision trees, $k$-means clustering, or documented expert rules). To measure a bucket's empirical $PD$, you freeze an **initial cohort** at Day 1—so mid-year new loans don't artificially inflate the denominator—and compute:

$$
PD_{\text{bucket}} = \frac{\text{Defaults}_{\text{bucket}}}{\text{Total Borrowers}_{\text{bucket}}}
$$

In plain English: *take the cohort you started the year with and count what fraction defaulted before year-end.* Under the **inheritance mechanism**, new applicants placed in that bucket inherit $PD_{\text{bucket}}$ (e.g., $80 / 4,000 = 2\%$).

The catch is **within-bucket homogeneity**. In the corporate matrix example, crossing **industry sector** with **leverage** (debt-to-assets) separates risk across a $25$-fold span—from $0.6\%$ (low-leverage finance) to $15\%$ (high-leverage retail). Conversely, lumping junior tech firms ($12\%$) and junior manufacturing firms ($5\%$) into one "$8\%$ junior corporate" bucket fails homogeneity and recreates adverse selection until you split them.

Building a bucketing system follows a **seven-step workflow** (define criteria $\to$ freeze starting cohort $\to$ track for 1 year $\to$ compute empirical $PD$ $\to$ validate homogeneity $\to$ apply via inheritance $\to$ monitor and recalibrate). Two big design compromises shape it:
- **Granularity vs. Precision:** Like bias–variance, too few buckets blur distinct risks; too many starve cells of data. Banks typically settle on **$8\text{–}12$ buckets**.
- **Data vs. Expert Judgment:** Pure history is objective but backward-looking; pure opinion adapts fast but isn't auditable. Industry favors a **hybrid approach**.

> [!note] Don't Fall Into the Bucket Traps
> Bucket $PD$ is **never permanent** (recalibrate annually), **never single-variable** (combine attributes), and **never means a borrower defaults on $10\%$ of their loan**—default is binary ($0$ or $1$), not partial.

Once you try to slice four features into five tiers each, you get $5^4 = 625$ mostly empty cells and harsh pricing cliffs at every border. We need something smooth.

---

# 6.2 Statistical & Bayesian Approaches to PD

## Why OLS and Altman Z-Score Fall Short

Early statistical credit models like **discriminant analysis** (think **Altman Z-Score**, where scores above $\sim 1.86\text{–}2.0$ signal soundness) output an unbounded *ordinal score*, not a true probability between $0$ and $1$—so you can't plug them straight into $EL = PD \times EAD \times LGD$. Standard **OLS linear regression** is even worse for binary default flags: its straight line shoots below $0\%$ for safe borrowers and past $100\%$ for distressed ones.

That pushes banks to **probabilistic models** that squash linear scores cleanly into $(0, 1)$ using S-shaped cumulative distribution functions: **Probit** (standard normal CDF, slightly thinner tails) and the reigning industry king, **Logit** (**logistic regression**).

## Logistic Regression: The Auditable Workhorse

Instead of predicting $p$ directly, logistic regression predicts the **log-odds (logit)** of default as a straight line, then bends it back into a probability with the **sigmoid S-curve**:

$$
\text{logit}(p) = \ln\left(\frac{p}{1 - p}\right) = \beta_0 + \beta_1 x_1 + \dots + \beta_k x_k
$$

In plain English: *every unit bump in a feature adds a fixed step to the borrower's log-odds score, which the S-curve smoothly converts into a valid probability strictly between $0\%$ and $100\%$.*

Three key curve landmarks keep your intuition anchored: logit $= 0$ gives $p = 50\%$, logit $= +3$ gives $\approx 95\%$, and logit $= -3$ gives $\approx 5\%$. Because healthy bank portfolios typically default at $0.5\%\text{–}5\%$, **almost every real borrower lives in the flat lower-left tail**.

Coefficients are estimated by **Maximum Likelihood Estimation (MLE)** (which, when unregularized with an intercept, automatically guarantees the portfolio's average predicted $PD$ matches its sample default rate). Every sign tells a clean, regulator-friendly story: **$\beta_j > 0$** pushes default odds up by $e^{\beta_j}$ (expected for **DTI**, **credit utilization**, and **delinquencies**); **$\beta_j < 0$** pushes odds down (expected for **income** and **employment tenure**).

Here's the sneaky part about the S-curve, shown by the **DTI worked example** ($\beta_0 = -3$, $\beta_1 = 0.04$): moving DTI from $30\%$ to $50\%$ raises $PD$ by **$+12.7$ percentage points** ($14.2\% \to 26.9\%$), whereas the exact same $20$-point jump from $50\%$ to $70\%$ raises $PD$ by **$+18.1$ percentage points** ($26.9\% \to 45.0\%$). Equal steps in log-odds do *not* mean equal steps in probability—sensitivity peaks right at $p = 50\%$ and flattens toward both extremes.

In production, logistic regression scores applications in sub-milliseconds against a **credit policy threshold** (say, $8\%$): auto-approve below, auto-decline or route to **manual underwriting** above. It's fast, transparent, and easy to audit—its main blind spot is assuming features act **linearly, additively, and monotonically** in log-odds.

## Bayesian PD: Solving Cold Starts and Rare Defaults

Now flip the problem on its head. What if you launch a brand-new **fintech** microloan product with *zero* history (the **cold-start dilemma**), or lend to sovereign governments with $0\text{–}1$ defaults in a decade (**LDPs**)? Frequentist MLE typically needs **at least $50$ observed defaults** to behave reliably (at a $0.5\%$ rate, that's $10,000$ loan-years!). With zero defaults, MLE naively declares the loan risk-free ($0\%$).

**Bayesian inference** fixes this by working in **belief space**: it treats $PD$ as an evolving probability distribution rather than one fixed number, blending a structured **prior** (benchmarks or expert belief) with observed evidence (**likelihood**) to produce an updated **posterior**. And **today's posterior becomes tomorrow's prior**. For discrete signals, **Bayes' Theorem** drives the update:

$$
P(\text{Default} \mid \text{Evidence}) = \frac{P(\text{Evidence} \mid \text{Default}) \cdot P(\text{Default})}{P(\text{Evidence})}
$$

In plain English: *your updated default risk equals the "true-alarm" probability divided by total alarms (both true defaults and false-alarm non-defaulters who showed the same warning sign).*

Look at the **late-payment example**: start with a $5\%$ prior; $70\%$ of eventual defaulters pay late, versus $10\%$ of good borrowers. Seeing a late payment jumps $PD$ more than fivefold—to **$26.9\%$** (not $70\%$!). Checking $1,000$ borrowers makes it crystal clear: $35$ true alarms plus $95$ false alarms equals $130$ late payers, and $35/130 \approx 26.9\%$. The low $5\%$ base rate protects you from **base-rate neglect**. Over multiple years (the **microlending example**: prior $3.0\% \to$ Year 1 $0/100$ gives $2.5\% \to$ Year 2 $1/200$ gives $2.8\% \to$ Year 3 $2/500$ gives $3.2\%$), the data gradually takes over from the prior and credible intervals steadily tighten.

| Feature | Frequentist (e.g., Standard Logistic) | Bayesian Approach |
| :--- | :--- | :--- |
| **View of $PD$** | Fixed unknown constant | Probability distribution over beliefs/uncertainty |
| **Data Needed** | Data-heavy (typically $\ge 50$ defaults) | Works with sparse / zero internal history |
| **Output** | Point estimate (+ asymptotic CIs) | Full posterior distribution |
| **Updating** | Batch re-estimation | Continuous sequential updates (posterior $\to$ next prior) |
| **Best Fit** | Mature retail & SME portfolios | Cold starts, LDPs (sovereign/specialized), stress testing |

Regulators accept Bayesian subjectivity *only* with strict paper trails: document prior sources, justify likelihoods, run **prior sensitivity analyses**, and backtest posteriors against actual defaults.

---

# 6.3 Machine Learning, Evaluation & Governance

## Why ML? The Cost of Being Straight in a Curved World

Real credit risk refuses to stay linear. High DTI screams danger for a fresh grad with zero savings, yet barely registers for a late-career executive sitting on cash reserves. Forcing a single flat log-odds line across curved interactions causes **systematic underfitting**—and banks pay on *both* sides: **false negatives** (rejecting good borrowers) sacrifice steady interest income, while **false positives** (approving bad borrowers) torch principal (one \$100,000 default at $45\%$ $LGD$ wipes out \$45,000!).

Three ML architectures step in to bend the boundary:
- **Support Vector Machines (SVMs):** Draw the widest-corridor (**maximum-margin**) boundary around the closest edge cases (**support vectors**), using **kernel functions** like **RBF** to curve smoothly in high dimensions. *(Exam note: in banking, "margin" means interest spread or posted collateral—not corridor width.)* Because SVMs spit out signed distances rather than probabilities, you must bolt on a calibration layer to get $PD$. Great in high dimensions, slow on big loan books, hard to explain.
- **Random Forests:** Train an ensemble of decorrelated decision trees on bootstrapped samples and random feature subsets, slicing space into **axis-aligned step rectangles** (e.g., utilization $> 75\%$ and tenure $< 2$ years). For credit risk, you **average leaf probabilities** across trees rather than taking a raw majority vote (though the worked example illustrates voting: $3$ `Default` vs. $2$ `No Default` $\to$ `Default`). Naturally captures interactions and resists noise/missing data, at the cost of lower transparency and heavier compute.
- **Neural Networks (MLPs):** Stack layers of weighted sums and non-linear activations to carve fluid boundaries. Fun twist from the worked example: a *single* sigmoid neuron ($\hat{p} \approx 60.6\%$ there) is algebraically identical to logistic regression! Opacity arrives only when deep hidden layers twist and invert feature weights—shining on huge **alternative datasets** (mobile wallets, utility bills), yet suffering severe black-box opacity and data hunger.

## Measuring Success: Discrimination vs. Calibration

Always compare models strictly on **out-of-sample holdout data**, and never mix up two completely separate skills:
- **Discriminatory power:** *Ranking* accuracy—do real defaulters score higher than non-defaulters?
- **Calibration:** *Level* accuracy—if you predict $10\%$ $PD$, do roughly $10\%$ actually default? (Halving every predicted $PD$ leaves ranking metrics identical while gutting your loan-loss reserves!)

To judge ranking across every threshold at once, plot the **ROC curve** (**True Positive Rate** vs. **False Positive Rate**). Its area, **AUC** $\in [0.5, 1.0]$, is the chance a randomly chosen defaulter outranks a randomly chosen non-defaulter. Banks usually rescale AUC into the **Gini coefficient** (distinct from macroeconomic income inequality):

$$
\text{Gini} = 2 \times \text{AUC} - 1
$$

In plain English: *Gini stretches AUC from $[0.5, 1.0]$ onto $[0, 1]$, where $0$ is coin-flip guessing, $1$ is perfection, and $\text{Gini} \approx 0.50$ marks the practical floor for reasonable credit separation.*

In the **challenger example**, a logistic baseline hits $\text{AUC} = 0.75$ ($\text{Gini} = 0.50$) while an ML challenger hits $\text{AUC} = 0.80$ ($\text{Gini} = 0.60$). That $+0.10$ Gini lift isn't automatically a green light—management has to weigh extra profit against compute cost, opacity, and heavier regulatory validation.

## Choosing Wisely: Trade-Offs, Explainability & Governance

| Model Family | Pattern Complexity | Data Needs | Interpretability | Compute Cost | Typical Banking Role |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Logistic Regression** | Linear in log-odds | Moderate, clean | **High** | **Low** | Production baseline, Basel IRB, audited underwriting |
| **Bayesian PD** | Belief updating | **Low / Sparse** | **High** | Low–Moderate | Cold starts, LDPs, stress testing |
| **SVM (RBF)** | Smooth curved kernels | Moderate–High | **Low** | **High** | High-dimensional benchmarks & challengers |
| **Random Forest** | Step partitions & interactions | Moderate–Large | **Mod–Low** (+SHAP) | Mod–High | Practical ML compromise with explainability |
| **Neural Networks** | Deep non-linear | **Very High** | **Very Low** | **Very High** | Massive/alternative data (e.g., fintech) |

Across *every* model, **data quality beats raw volume**—corrupted balances or boom-only histories break fancy networks and simple lines alike.

Why can't banks just deploy the highest-AUC black box? Suppose an algorithm denies an emergency corporate **credit line**—both the CFO and the regulator demand concrete reasons. Under **Basel III** and **GDPR** (**adverse-action transparency**), lenders must explain denials and avoid **algorithmic bias** (indirectly excluding protected groups via proxies). Teams crack open black boxes using post-hoc overlays: **variable importance** (global), **SHAP** (exact game-theoretic attribution per applicant), and **LIME** (local linear surrogate). Context picks the winner: a **large European bank** pairs a **Random Forest with SHAP** to stay compliant, while an **emerging-market fintech** scoring **unbanked borrowers** on mobile logs may run a **deep neural network** to boost **financial inclusion**.

To pick a model in practice, follow the **three-step framework**: (1) test if log-odds is genuinely non-linear (if not, keep Logistic Regression); (2) check data volume/quality (sparse $\to$ Bayesian; moderate/noisy non-linear $\to$ Random Forest); (3) apply regulatory limits (strict mandates rule out unassisted black boxes). Align with business purpose too: **pricing** prizes granular discrimination, **IFRS 9 provisioning** prizes cycle-to-cycle stability, and **Basel IRB** prizes conservative auditability. Many banks avoid an all-or-nothing choice using **champion–challenger** shadow runs, **ensemble blending**, or **hybrid architectures** (using ML to discover interactions fed into a transparent logistic scorecard).

Finally, remember **concept drift**: macro shocks change what ratios mean (a $30\%$ DTI feels safe at low interest rates and lethal after rate hikes). Frameworks like **SR 11-7** require three standing guardrails: **independent validation** (separate from developers), **ongoing out-of-sample monitoring**, and **predefined retraining triggers**.

---

# 6.4 Applied Lab: Calibration & Five-Model Comparison

## Live Class Workflow: Diagnosing Logistic Regression in the Wild

The walkthrough starts with **$8,000$ retail applicants** (synthetic $17\%$ default rate, std $0.37$) across **eight origination features** (`age`, `monthly_income`, `existing_loans`, `credit_utilization`, `delinquencies_24m`, `employment_years`, `loan_amount`, `dti_ratio`) and exposes three habits every credit analyst needs:

1. **Check Dispersion First:** Running `describe()` spots low-variance predictors immediately—`existing_loans` clusters tightly around $1\text{–}2$, offering weaker standalone separation than widely spread `dti_ratio` or `employment_years`.
2. **Audit Coefficient Signs Against Common Sense:** Most signs behave (`credit_utilization`, `delinquencies_24m`, `existing_loans` positive; `employment_years`, `age`, `monthly_income` negative), yet **`dti_ratio` flips negative** due to **multicollinearity** with `loan_amount`, `monthly_income`, and `credit_utilization` (while `loan_amount` hovers near zero). Unexplained sign reversals fail SR 11-7 soundness and ruin adverse-action explanations. Even tweaking variables leaves holdout AUROC stuck around **$0.69$** ($\text{Gini} \approx 0.38 < 0.50$)—proof that basic origination features hit an information ceiling.
3. **Run Decile Calibration Plots:** Sort borrowers from lowest to highest predicted $PD$ into **10 equal deciles** and plot average predicted $PD$ (smooth sigmoid curve) against realized default rate (jagged empirical steps). This catches **localized miscalibration** that global AUC and portfolio averages hide—like systematically over-predicting prime Deciles $1\text{–}4$ and scaring away your best customers.

## Five-Model Lab: Adding Credit Bureau Power

To break past $\text{Gini} \approx 0.38$, the lab (`pd_model_bureau_extended.csv`, **$9,000$ applicants**) adds **four credit bureau features**—**`bureau_enquiries_6m`** (recent hunger for credit), **`max_dpd_12m`** (worst days past due), **`credit_vintage_years`** (age of oldest line), and **`num_active_trade_lines`** (open facilities)—making $12$ predictors total.

To stop **data leakage** (which falsely inflates AUC and causes under-provisioning), every model shares one disciplined pipeline: a **stratified 70/30 train–test split** preserving identical default rates, plus **`StandardScaler` fit strictly on `X_train`** before transforming `X_test`.

| Model | Key Setup | Role in the Lab |
| :--- | :--- | :--- |
| **1. Logistic Regression** | `C=10.0` | Weakly regularized frequentist baseline |
| **2. Bayesian-Style Logistic** | `C=0.05` | MAP proxy: $200\times$ stronger L2 penalty acts like a zero-centered Gaussian prior |
| **3. SVM (RBF)** | `probability=True`, `gamma="scale"` | Non-linear max-margin classifier with internal probability calibration |
| **4. Random Forest** | `300` trees, `max_depth=6` | Depth-capped ensemble capturing interactions without overfitting |
| **5. Neural Network (MLP)** | Hidden layers `(32, 16)` | Compact two-layer MLP with light L2 weight decay |

Beyond the **AUC/Gini leaderboard**, the lab overlays **ROC curves** (pay close attention to the **low-FPR regime**, crucial for selective prime lending) and **predicted-score density histograms** comparing actual non-defaulters vs. defaulters.

> [!summary] Three Lab Takeaways to Quote in Your Exam
> 1. **Histogram Overlap Mirrors AUC:** Less overlap between non-default and default score densities maps directly to higher AUC/Gini.
> 2. **SVM Runtime Reality:** Setting `probability=True` forces internal cross-validation calibration atop quadratic kernel math—far too slow to justify production unless it delivers a major AUC win.
> 3. **L2 Regularization = Conservative Bayesian Prior:** Shrinking `C` from `10.0` to `0.05` tames noisy weights via a Gaussian prior and delivers virtually identical (or slightly stronger) out-of-sample AUC.

*(Next up in Week 7: modeling the other two legs of $EL$—$EAD$ via CCFs/LEFs, and $LGD$ across seniority, collateral, and downturn stress.)*

---

# Exam Cheat Sheet: Key Points to Write

## Key Terms & Plain-English Meanings

| Term | Plain-English Meaning |
| :--- | :--- |
| **$PD$ (Ex-Ante) vs. Realized Rate** | Forecast chance of default (usually 12-month) vs. actual historical fraction that defaulted. |
| **$EL = PD \times EAD \times LGD$** | Expected average loss; $EAD$ = owed at default, $LGD = 1 - R$ = unrecovered fraction. |
| **PIT vs. TTC $PD$** | PIT moves with current macro (pricing, IFRS 9); TTC smooths cycles (Basel capital, avoids procyclicality). |
| **LTV Cap / Equity Cushion** | Mortgage rule ($80\%\text{–}90\%$ cap) giving a $10\%\text{–}20\%$ buffer that stabilizes $LGD$. |
| **SMA / Early Warning Signals** | Pre-default flags ($1\text{–}90$ DPD in India, cheque bounces, falling turnover) triggering repricing/limit cuts. |
| **Adverse Selection** | Pooled pricing drives low-risk borrowers away and attracts high-risk ones. |
| **Initial Cohort & Inheritance** | Frozen Day-1 pool used to compute $PD_{\text{bucket}}$; new applicants inherit that bucket's $PD$. |
| **LDPs & Cold-Start Dilemma** | Portfolios with near-zero defaults (sovereigns) or zero history (new products) where MLE fails. |
| **Logit / MLE / MAP** | Log-odds linear score; MLE fits frequencies ($\ge 50$ defaults ideal); L2 penalty = Bayesian Gaussian MAP prior. |
| **Base-Rate Neglect** | Confusing $P(\text{Late} \mid \text{Default})$ with $P(\text{Default} \mid \text{Late})$ by ignoring low prior default rates. |
| **Discrimination vs. Calibration** | Ranking order (AUC/Gini) vs. actual probability level accuracy (decile plots). |
| **SHAP / LIME** | Post-hoc explainability overlays turning ML decisions into defensible reason codes. |
| **Concept Drift & SR 11-7** | Shifting feature-to-default links from macro shocks; Fed governance requiring independent validation & retraining triggers. |
| **Data Leakage & Credit Vintage** | Leaking test statistics into training/scaling (inflates AUC); age/seasoning of a borrower's oldest credit line. |

## If Asked in the Exam

1. **"Compare PIT and TTC $PD$ and explain why regulators prefer TTC."** Define both, link PIT to pricing/IFRS 9 and TTC to Basel IRB, and trace the **procyclicality** feedback loop (recession $\to$ capital spike $\to$ lending crunch $\to$ more defaults).
2. **"Why do banks segment and bucket borrowers—and when do buckets break down?"** Start with **adverse selection** (prime vs. subprime pooled average), define **initial cohort**, **inheritance**, and **within-bucket homogeneity** (cite the 2D corporate industry $\times$ leverage matrix), mention the $8\text{–}12$ bucket bias–variance sweet spot, and end with the dimensionality ceiling ($5^4 = 625$ cells) motivating logistic regression.
3. **"Contrast Logistic Regression, Bayesian PD, and Machine Learning models for PD."** Explain why OLS/Altman Z-Score don't yield probabilities; contrast frequentist data needs ($\ge 50$ defaults) vs. Bayesian sequential updating (cold starts/LDPs, prior governance); summarize SVM/RF/MLP strengths, double-sided P&L penalty from underfitting, and the **3-step selection framework** (non-linearity $\to$ data $\to$ regulation).
4. **"How do you validate and govern a PD model?"** Separate **discrimination** (holdout ROC, AUC, $\text{Gini} = 2\text{AUC}-1$, $\approx 0.50$ benchmark) from **calibration** (decile plots catching prime over-prediction), mention coefficient-sign audits (multicollinearity flip on `dti_ratio`), leakage-free preprocessing (stratified split + train-only scaling), **Basel III/GDPR** + **SHAP/LIME**, and **SR 11-7** against **concept drift**.
5. **"Explain how market-implied, structural, and rating-based corporate $PD$s differ."** Use the **Kaveri Steels** contrast: historical ratings (global Moody's $0.17\%$ vs. domestic CRISIL $3.30\%$), reduced-form hazard rate from yield spread ($\lambda = s/(1-R) \to 4.88\%$ 1-yr), and Merton option model ($6.66\%$), noting why market spreads sit higher (downturn risk & illiquidity premia).

## Common Traps to Avoid

- **High AUC $\neq$ Good Calibration:** Halving every predicted $PD$ keeps AUC and Gini completely unchanged while cutting IFRS 9 provisions in half. Always check **decile calibration plots** alongside AUC/Gini.
- **Overloaded Terms:** Don't mix up banking **margin** (spread/collateral) vs. SVM **margin** (hyperplane corridor); corporate **leverage** (debt/assets) vs. regression leverage; yield **spread** vs. statistical dispersion; or credit-scoring **Gini** vs. income inequality.
- **Confusing Base Rates in Bayes:** Never treat $P(\text{Late} \mid \text{Default}) = 70\%$ as the default chance of a late payer—a $5\%$ prior keeps $P(\text{Default} \mid \text{Late})$ at $26.9\%$.
- **Fitting Scalers Before Splitting:** Scaling on the full dataset leaks test distribution stats into training and produces misleadingly optimistic holdout AUC.
