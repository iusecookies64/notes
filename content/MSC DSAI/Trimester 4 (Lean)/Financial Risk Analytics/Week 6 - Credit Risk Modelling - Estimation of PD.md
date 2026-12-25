> [!info] Beginner-Friendly Lean Notes
> **What This Week Answers:** How do banks estimate the single most sensitive number in credit risk—the **Probability of Default ($PD$)**—across everyday buckets, statistical equations, data-scarce Bayesian updates, and modern machine learning models without breaking banking laws or failing real-world calibration?
> **Read Time:** ~10 min | **Full Detailed Notes:** [Open Original Note](<../../Trimester 4/Financial Risk Analytics/Week 6 - Credit Risk Modelling - Estimation of PD.md>)
> *(Currency key: **₹** = Indian Rupees; 1 lakh = 100,000; 1 crore = 100 lakh = 10 million.)*

# The Big Picture: Putting a Reliable Number on "Will They Pay Back?"

Every lending decision boils down to three numbers inside the **Expected Loss ($EL$)** formula:
$$
EL = PD \times EAD \times LGD
$$
While **$EAD$** (Exposure at Default — how much is owed on default day) and **$LGD$** (Loss Given Default — the fraction permanently lost after selling collateral) are heavily anchored by the loan contract and pledged property (studied in Week 7), **$PD$** (Probability of Default) depends on a borrower's shifting income, cash flow, and willingness to pay—making it the **most volatile and sensitive** lever of all.

**Week 6** walks up the complete $PD$ modeling ladder: basic banking rules and **risk buckets** (`6.1`) $\to$ smooth **Logistic Regression** and data-scarce **Bayesian updating** (`6.2`) $\to$ **Machine Learning** challengers, **ROC/Gini** scoring, and **regulatory governance** (`6.3`) $\to$ practical **decile calibration** and a **five-model benchmark lab** (`6.4`).

---

# 6.1 Foundations of PD Estimation & Risk Bucketing

In banking, **default** means a borrower legally fails to pay scheduled **principal** (the borrowed amount) or **interest** (the borrowing fee)—typically triggered once payments are **$90$ days past due (DPD)**. **$PD$** is the estimated chance of default over a standard **1-year (12-month) horizon**—chosen so losses match annual accounting/tax cycles and put 3-year personal loans, 10-year corporate loans, and 25-year mortgages on one common yardstick.

When default happens, banks rarely lose $100\%$: selling pledged **collateral** (like a house or machinery, via **liquidation**) or going through **bankruptcy proceedings** recovers some fraction **$R$** (recovery rate), leaving $LGD = 1 - R$.

## Why Small $PD$ Errors Cause Big Banking Trouble

$PD$ drives three core banking engines:
1. **Risk-Based Loan Pricing:** Interest rates must cover **cost of funds** (interest paid to depositors), **operating costs**, profit margin, and **$EL$**. Overestimate $PD$ $\to$ you overprice and lose good borrowers to rivals. Underestimate $PD$ $\to$ you underprice risky borrowers, attract bad loans, and lose money!
2. **IFRS 9 Expected Credit Loss (ECL) Provisions:** Accounting rules force banks to deduct **loss provisions** (safety reserves taken out of current profit) upfront to cover *expected* average losses.
3. **Basel IRB Regulatory Capital:** While provisions cover *expected* losses, **regulatory capital** (mainly shareholders' equity) absorbs *unexpected* crisis losses. Under **Basel's Internal Ratings-Based (IRB)** rules, approved banks use their own audited $PD$ models to size capital buffers.

**Two Quick Number Checks:**
- **Single-Loan Sensitivity:** USD 1M mortgage, $PD = 2\%$, recovery $R = 55\% \implies LGD = 45\%$. Then $EL = 0.02 \times 1\text{M} \times 0.45 = \mathbf{\text{USD }9{,}000}$. *(On one loan, you either lose USD 0 [98% chance] or USD 450,000 [2% chance]; USD 9,000 is the portfolio average!)* Shifting $PD$ by just $\pm 1$ percentage point ($3\%$ in a recession or $1\%$ in a boom) swings $EL$ by **$\pm 50\%$** (USD 13,500 vs. USD 4,500)!
- **Multi-Tier Portfolio Concentration:** $1{,}000$ small business loans of ₹5 lakh each ($LGD = 50\%$, so each default loses ₹2.5 lakh):
  - **Tier A:** 300 loans at $0.5\%$ $PD \to EL = \text{₹}3.75\text{ lakh}$.
  - **Tier B:** 500 loans at $2.0\%$ $PD \to EL = \text{₹}25.00\text{ lakh}$.
  - **Tier C:** 200 loans at $5.0\%$ $PD \to EL = \text{₹}25.00\text{ lakh}$.
  - **Total $EL = \text{₹}53.75\text{ lakh}$**, with exposure-weighted average $PD = \mathbf{2.15\%}$. Notice the punchline: Tier C is only **$20\%$** of borrowers, yet causes **$46.5\%$** (nearly half!) of total expected loss!

## Point-in-Time (PIT) vs. Through-the-Cycle (TTC) $PD$

| Dimension | Point-in-Time (PIT) $PD$ | Through-the-Cycle (TTC) $PD$ |
| :--- | :--- | :--- |
| **Macro Sensitivity** | Reflects *today's* economy (unemployment, GDP) + borrower health | Smooths out booms and recessions across a full economic cycle |
| **Behavior Over Time** | Volatile—spikes in downturns, drops in booms | Stable—moves mainly on permanent structural shifts |
| **Main Banking Use** | Real-time approval, loan pricing, **IFRS 9** provisioning | **Basel** regulatory capital & long-term capital planning |

> [!note] Why Regulators Prefer TTC $PD$ for Capital (Avoiding Procyclicality)
> If mandatory capital jumped every time volatile PIT $PD$ spiked in a recession, every bank would suddenly need fresh equity at the worst possible moment—forcing them to stop lending, causing even more defaults, and deepening the crash (**procyclicality**). Using **PIT** for honest pricing/provisions and **TTC** for stable Basel capital gives banks the best of both worlds!

## Retail vs. Corporate $PD$, Market Signals & Early Warnings

- **Retail Lending (Individuals):** High-volume standardized **term loans** (lump-sum loans with fixed monthly payoffs, keeping $EAD$ predictable) and mortgages with **$80\%\text{–}90\%$ LTV caps** (Loan-to-Value = loan divided by property value, leaving a $10\%\text{–}20\%$ borrower **equity cushion** that keeps $LGD$ low). Because $EAD$ and $LGD$ are well behaved, **$PD$ is king**—estimated from **credit bureau scores** (like **CIBIL**), income, debt, and repayment scorecards.
- **Corporate Lending (Businesses):** Bespoke deals pulling from **(1) financial statements** (**cash flow ratios**—real cash vs. paper profit—and **leverage** [debt vs. equity/assets, distinct from outlier leverage in regression!]), **(2) live markets** (stock volatility, bond **yield spreads** in **basis points** where $1\% = 100\text{ bps}$), and **(3) agency ratings** (**Moody's, S&P, CRISIL**). *Watch the scale gap:* Moody's global historical BBB $PD$ is **$0.17\%$**, while CRISIL's India-specific domestic BBB $PD$ is **$3.30\%$**!
  - **Kaveri Steels Cross-Check:** A bond yielding $8\%$ over a $5\%$ risk-free rate ($s = 300\text{ bps}$) at $R = 40\%$ gives hazard rate $\lambda = s/(1-R) = 5\% \implies 1$-yr $PD = 1 - e^{-0.05} = \mathbf{4.88\%}$ (5-yr $22.12\%$), Merton structural $PD = \mathbf{6.66\%}$, versus Moody's $0.17\%$ and CRISIL's $3.30\%$—proving market signals jump way ahead of lagging global ratings (though spreads also include downturn and liquidity premia).
- **Dynamic Post-Sanction Monitoring:** After **loan sanction** (approval), especially on revolving **corporate cash-credit facilities** (working-capital lines where businesses draw and deposit daily), banks watch **early warning signals** before 90-DPD default hits: **SMA** (Special Mention Account — Indian pre-default tags for 1–90 days overdue), **cheque bounces**, and **falling account turnover**—responding with **repricing** (higher rates) or **limit tightening**.
- **Key Distinctions & Challenges:** Separate forward-looking ***ex-ante* $PD$** from backward-looking ***ex-post* realized default rate**. Three core headaches remain: **Low-Default Portfolios (LDPs)** (like **sovereign** government loans with ~0 past defaults), **economic cycle distortion** (training only on boom years), and **accuracy vs. explainability**—policed via mandatory **annual out-of-sample backtesting** (failure risks losing IRB approval and facing capital penalties).

## Risk Segmentation & Risk Bucketing

Charging one pooled $5\%$ $PD$ rate to a mix of **prime** ($1\%$ $PD$) and **subprime** ($25\%$ $PD$) borrowers causes **adverse selection**: prime borrowers leave for cheaper rivals, while risky borrowers flood in! Banks stop this with **risk segmentation** (finding risk-driving traits like income, CIBIL score, loan **tenure**, industry, leverage via **decision trees**, **clustering**, or **expert rules**) and **risk bucketing** (grouping similar borrowers into homogeneous risk grades).

Freeze an **initial cohort** at Day 1 (so mid-year new loans don't distort the denominator):
$$
PD_{\text{bucket}} = \frac{\text{Defaults}_{\text{bucket}}}{\text{Total Borrowers}_{\text{bucket}}}
$$
Via the **inheritance mechanism**, new applicants placed in that bucket inherit its $PD$ (e.g., $80 / 4{,}000 = \mathbf{2\%}$).
- **Why multi-variable homogeneity matters:** Crossing corporate **industry $\times$ leverage (debt-to-assets)** separates risk $25$-fold—from low-leverage finance ($0.6\%$) to medium-leverage manufacturing ($3\%$) to high-leverage retail ($15\%$). Similarly, if a "junior corporate" bucket averages **$8\%$** but actually hides Tech firms at **$12\%$** and Manufacturing at **$5\%$**, it fails **within-bucket homogeneity** and must be split into two buckets!
- **7-Step Workflow & Design Trade-offs:** `(1) Define criteria` $\to$ `(2) Freeze cohort` $\to$ `(3) Track 1 yr` $\to$ `(4) Compute bucket PD` $\to$ `(5) Validate homogeneity` $\to$ `(6) Apply to new loans` $\to$ `(7) Monitor & recalibrate`.
  - *Granularity vs. Precision (Bias–Variance):* Too few buckets ($2$) = mixed risk; too many ($50$) = tiny noisy cells. Sweet spot: **$8\text{–}12$ buckets**.
  - *Data vs. Judgment:* Industry uses a **hybrid**—empirical history + documented expert overlays for new shifts.

> [!warning] Three Classic Bucketing Myths (and the Dimensionality Ceiling)
> 1. **Bucket $PD$ is NOT permanent**—recessions can triple prime defaults, requiring annual recalibration.
> 2. **Never bucket on one variable alone**—income without debt or history misprices risk.
> 3. **A $10\%$ $PD$ bucket does NOT mean losing $10\%$ of one loan**—an individual either defaults ($1$) or doesn't ($0$); $10\%$ is the *group* default rate (loss size is $LGD$!).
>
> *Why move beyond buckets?* Crossing just 4 variables with 5 tiers each creates $5^4 = 625$ sparse cells and ugly pricing cliffs—pushing banks toward smooth statistical models!

---

# 6.2 Statistical Approaches: Logistic Regression & Bayesian $PD$

## Why Logistic Regression Beats OLS & Altman Z-Score

- **OLS Linear Regression** fails for binary default ($0$ or $1$) because straight lines shoot below $0\%$ and above $100\%$.
- **Discriminant Analysis (e.g., Altman Z-Score)** outputs an unbounded **ordinal score** (e.g., $> 1.86\text{–}2.0$ = healthy), NOT a probability in $(0, 1)$, so it cannot plug straight into $EL = PD \times EAD \times LGD$ without extra calibration.
- **Probabilistic Models (Logit & Probit)** squeeze any score smoothly into $(0, 1)$—**Logit** (logistic regression) via the logistic S-curve (log-odds), and **Probit** via the normal bell-curve CDF $\Phi(\cdot)$ (thinner tails, mirroring Merton).

**Logistic Regression** models the **log-odds (logit)** of default linearly and converts it to $p \in (0, 1)$ via the **sigmoid function**:
$$
\text{logit}(p) = \ln\!\left(\frac{p}{1 - p}\right) = \beta_0 + \beta_1 x_1 + \dots + \beta_k x_k, \qquad p = \frac{1}{1 + e^{-\text{logit}(p)}}
$$
- **Key S-curve landmarks:** $\text{logit} = 0 \to 50\%$, $+3 \to 95\%$, $-3 \to 5\%$ *(healthy bank books live in the left tail $\le -3$!)*.
- **Auditable signs:** $\beta_j > 0$ raises default odds by factor $e^{\beta_j}$ (expected for **DTI** [monthly debt / income], **credit utilization**, and **delinquencies**); $\beta_j < 0$ lowers risk (expected for income and **employment tenure**).
- **MLE & Non-Linear Slope:** Fitted via **Maximum Likelihood Estimation (MLE)** (which guarantees average predicted $PD$ equals the training default rate!). Because $\frac{\partial p}{\partial x_j} = p(1-p)\beta_j$, sensitivity peaks at $p = 50\%$ and flattens near $0\%$ and $100\%$:
  - *Worked Example ($\beta_0 = -3$, $\beta_1 = 0.04$ on DTI $x$):* $x = 25 \to \mathbf{11.9\%}$; $x = 30 \to \mathbf{14.2\%}$; $x = 50 \to \mathbf{26.9\%}$; $x = 70 \to \mathbf{45.0\%}$. Notice the same $+20$-point DTI jump adds $+12.7\text{ pp}$ from $30 \to 50$, but $+18.1\text{ pp}$ from $50 \to 70$!
- **In Production:** Scores applications in milliseconds against a **credit policy threshold** (e.g., $< 8\%$ auto-approve, $\ge 8\%$ auto-decline or send to **manual underwriting**). *Main limit:* assumes **linear, additive, monotonic** effects in log-odds—missing curved thresholds and interactions!

## Bayesian $PD$ Estimation: Solving Cold-Start & Low-Default Portfolios

Standard frequentist MLE needs **at least $\sim 50$ observed defaults** to be stable (at $0.5\%$ default rate, that takes $10{,}000$ loan-years!). When launching a brand-new **fintech** microloan (**cold-start dilemma**) or scoring **sovereign / blue-chip LDPs** with $0\text{–}2$ defaults, frequentist math collapses to a ridiculous $0\%$ estimate—while pure guesswork fails regulator audits.

**Bayesian inference** treats $PD$ as an evolving probability distribution in **belief space**: start with a **Prior** (structured expert belief/benchmark) $\to$ multiply by the **Likelihood** (how likely the new evidence is under default vs. non-default) $\to$ get an updated **Posterior**! Next period, **today's posterior becomes tomorrow's prior**.

Using **Bayes' Theorem** and the **Law of Total Probability**:
$$
P(\text{Default} \mid \text{Evidence}) = \frac{P(\text{Evidence} \mid \text{Default}) \cdot P(\text{Default})}{P(\text{Evidence} \mid \text{Default}) P(\text{Default}) + P(\text{Evidence} \mid \text{No Default}) P(\text{No Default})}
$$
*(Plain English: $\text{True Alarms} \div [\text{True Alarms} + \text{False Alarms}]$!)*

- **Worked Example 1 (Late Payment Update):** Prior $P(\text{Default}) = 5\%$ ($95\%$ safe). $70\%$ of defaulters pay late ($P(\text{Late}\mid\text{Def}) = 70\%$), vs. $10\%$ of safe borrowers ($P(\text{Late}\mid\text{No Def}) = 10\%$).
  - Total late probability $P(\text{Late}) = (0.70 \times 0.05) + (0.10 \times 0.95) = 0.035 + 0.095 = \mathbf{13\%}$.
  - Posterior $P(\text{Default}\mid\text{Late}) = 0.035 / 0.13 \approx \mathbf{26.9\%}$! *(Check on 1,000 borrowers: 35 true-alarm late defaulters out of $35 + 95 = 130$ total late payers $\to 35/130 = 26.9\%$. Risk jumped $>5\times$, yet stayed well below $70\%$—avoiding **base-rate neglect**!)*
- **Worked Example 2 (3-Year Microlending):** Expert prior = **$3.0\%$**. Year 1 ($0/100$ defaults) nudges posterior down modestly to **$2.5\%$** (preventing a naive $0\%$ rate!). Year 2 ($1/200$) lifts it to **$2.8\%$**; Year 3 ($2/500$) lifts it to **$3.2\%$**. As data grows, empirical evidence outweighs the prior and **credible intervals narrow**.

| Feature | Frequentist (e.g., Logistic) | Bayesian Approach |
| :--- | :--- | :--- |
| **View of $PD$** | Fixed unknown number | Probability distribution (belief + uncertainty) |
| **Data Needed** | Pure history ($\ge 50$ defaults) | Blends structured priors + live data |
| **Updating** | Batch re-fitting | Continuous sequential updating |
| **Best Fit** | Mature, data-rich retail & **SME** books | Cold-start launches, LDPs (sovereigns), **stress testing** |

*Regulatory acceptance for Bayesian priors requires 4 safeguards:* **(1) document prior sources**, **(2) justify likelihoods**, **(3) run prior sensitivity tests**, and **(4) backtest posteriors** against actual defaults.

---

# 6.3 Machine Learning, Model Comparison & Governance

When datasets are large and risk factors interact non-linearly (e.g., high DTI hurts a young borrower with zero savings far more than a senior executive with huge reserves), linear models **underfit**—creating an **asymmetric double-sided penalty**: wrongly rejecting a safe borrower (**false negative**) loses modest interest margin, whereas wrongly approving a defaulter (**false positive**) wipes out huge principal (USD 45,000 lost on a USD 100,000 loan at 45% LGD!).

## Three Core ML Families for $PD$

1. **Support Vector Machines (SVM):** Draws a boundary maximizing the **margin** (widest gap to nearest points = **support vectors**; *note: in banking, "margin" means profit spread or collateral!*). **RBF kernels** bend boundaries smoothly in higher dimensions. *Catch:* Slow on big books, hard to explain, and raw outputs are distances—requiring an extra calibration step to get probabilities!
2. **Random Forests:** Averages many decision trees built on random borrower/feature subsets, slicing space into **axis-aligned step rectangles** (e.g., `utilization > 75%` AND `tenure < 2 yrs`). Uses **majority vote** for yes/no labels ($\hat{y} = \operatorname{mode}\{T_1(x), \dots, T_M(x)\}$) or **averaged leaf probabilities** for continuous $PD$. *Sweet spot:* Handles interactions/noise well; moderately explainable with overlays.
3. **Neural Networks (MLPs):** Layers of neurons computing $z = \sum w_i x_i + b$ and $\hat{p} = \sigma(z) = 1/(1+e^{-z})$ to draw fluid non-linear boundaries. Great on huge **alternative data** (mobile wallets, utility bills), but severe **black boxes** needing massive data and heavy tuning.
   - *Worked Check:* Single neuron with $x_1=0.6, x_2=0.3, w_1=0.8, w_2=0.5, b=-0.2 \implies z = 0.48 + 0.15 - 0.20 = 0.43 \implies \hat{p} = 1/(1+e^{-0.43}) \approx \mathbf{60.6\%}$ (identical to logistic regression until hidden layers stack!). Five-tree RF voting `[Def, No, Def, Def, No]` $\to$ **`Default`** ($3$ vs. $2$).

## Grading Models: Discrimination (ROC/AUC/Gini) vs. Calibration

Always test on **out-of-sample holdout data**, checking **two separate skills**:
- **Discriminatory Power (Ranking):** Do defaulters score higher than non-defaulters? The **ROC curve** plots **True Positive Rate** (defaulters caught) vs. **False Positive Rate** (good borrowers wrongly flagged). **AUC** spans $[0.5, 1.0]$ and equals the chance a random defaulter scores higher than a random non-defaulter. Banks convert AUC to the **Gini coefficient** *(distinct from economic income inequality!)*:
  $$
  \text{Gini} = 2 \times \text{AUC} - 1
  $$
  $\text{Gini} = 0$ is random guessing; $\approx \mathbf{0.50}$ is the standard credit-scoring bar for good separation!
- **Calibration (Exact % Accuracy):** Do predicted $PD$ percentages match real default rates? *Crucial warning:* Dividing every predicted $PD$ in half leaves ROC-AUC and Gini **100% unchanged**, yet slices loss reserves in half!
- *Challenger Example:* Baseline Logistic AUC $0.75$ ($\text{Gini} = \mathbf{0.50}$) vs. ML Challenger AUC $0.80$ ($\text{Gini} = \mathbf{0.60}$). Before switching for that $+0.10$ Gini gain, weigh higher profit against compute cost, opacity, and heavier regulatory validation!

## Comparison, Explainability & Model Governance (SR 11-7)

| Model Family | Pattern Shape | Data Needed | Explainability | Compute Cost | Typical Role |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Logistic Regression** | Linear in log-odds | Moderate, clean | **High** | **Low** | Production baseline, Basel IRB, audited underwriting |
| **Bayesian $PD$** | Belief updating | **Low / Sparse** | **High** | Low–Mod | Cold-start products, LDPs, stress testing |
| **SVM (RBF)** | Smooth curves | Mod–High | **Low** | **High** | High-dimensional benchmarks / challengers |
| **Random Forest** | Step rectangles | Mod–Large, noisy | **Mod–Low** (+SHAP) | Mod–High | Top ML compromise under regulation |
| **Neural Network** | Deep fluid curves | **Very High** | **Very Low** | **Very High** | Fintech alternative data / financial inclusion |

*(Remember: **data quality** limits performance just as hard as data volume!)*

- **Why Explainability & Fairness Are Non-Negotiable:** Under **Basel III** and **GDPR**, denying a borrower (e.g., an emergency corporate credit line requested by a **CFO**) requires clear **adverse-action reasons**, and models must never exploit proxies for **protected attributes** (race, gender, religion, region). Teams pair ML with **variable importance**, **SHAP** (exact per-applicant additive feature credits), or **LIME** (local linear approximations). Thus a **regulated European bank** chooses **Random Forest + SHAP**, whereas an **emerging-market fintech** scoring **unbanked** citizens via mobile data may use a **Deep Neural Network** for **financial inclusion**.
- **3-Step Selection & Purpose Alignment:** `(1) Is it truly non-linear?` (No $\to$ Logistic) $\to$ `(2) Sparse data?` (Yes $\to$ Bayesian; else RF over NN on noisy data) $\to$ `(3) Strict regulation?` (Logistic or RF + SHAP). Within one bank: **Pricing** wants granular accuracy; **IFRS 9 provisioning** wants quarterly stability; **Basel IRB capital** wants conservative transparency! Banks blend worlds via **champion–challenger** shadow testing, **ensemble blending**, or **hybrid pipelines** (ML discovers interactions $\to$ fed into an auditable logistic scorecard).
- **Concept Drift & SR 11-7 Governance:** When inflation or rate hikes make a previously safe $30\%$ DTI turn distressed (**concept drift**), formal frameworks like **SR 11-7** require **(1) independent validation**, **(2) continuous tracking/benchmarking**, and **(3) preset retraining triggers**.

---

# 6.4 Applied Labs: Decile Calibration & Five-Model Benchmark

## Live Class Workflow (8,000 Retail Applicants, 17% Default Rate, 8 Features)

1. **Check Spread First (`describe()`):** Tightly clustered variables like `existing_loans` (mostly 1–2) separate poorly compared with widely spread features like `dti_ratio` and `employment_years`.
2. **Audit Coefficient Signs:** Expected positives (`credit_utilization`, `delinquencies_24m`, `existing_loans`) and negatives (`employment_years`, `age`, `monthly_income`) appear—**except `dti_ratio` flips negative** due to **multicollinearity** with `loan_amount`, `monthly_income`, and `credit_utilization`! Unexplained sign flips fail SR 11-7 soundness and ruin rejection notices. Out-of-sample AUROC hovers near $0.69$ ($\text{Gini} \approx 0.38 < 0.50$), proving basic origination fields need bureau data.
3. **Decile Calibration Plot:** Sort borrowers from safest (**Decile 1**) to riskiest (**Decile 10**) and overlay **average predicted $PD$** (smooth sigmoid curve) against **realized default rate** (jagged step-like curve). This catches **localized miscalibration** invisible to global AUC—e.g., over-predicting Deciles 1–4 means overpricing prime customers!

## Five-Model Comparison Lab (`pd_model_bureau_extended.csv`: 9,000 Rows, 12 Features)

Augmenting the 8 baseline fields with **4 credit bureau features**—`bureau_enquiries_6m` (credit hunger), `max_dpd_12m` (worst recent lateness), `credit_vintage_years` (age of oldest credit line), and `num_active_trade_lines` (open credit facilities)—and using a **stratified $70/30$ split** with train-only `StandardScaler` (zero data leakage!), the lab benchmarks five models:
1. **Logistic Regression (`C=10.0`):** Weakly regularized frequentist baseline.
2. **Bayesian-Style Logistic (`C=0.05`):** $200\times$ stronger L2 penalty—mathematically equivalent to a **Bayesian MAP** model with a tight zero-centered **Gaussian prior**! Shrinks noisy weights conservatively with virtually identical (or better) AUC.
3. **SVM (`RBF`, `probability=True`):** Slowest by far (adds internal cross-validation calibration atop quadratic kernel math) $\to$ best kept for offline benchmarking, not live high-volume scoring!
4. **Random Forest (`300` trees, `max_depth=6`):** Depth-capped to capture interactions without overfitting.
5. **Neural Network / MLP (`(32, 16)`):** Two-layer network with light L2 weight decay.

*Evaluation trio:* **(1) AUC/Gini leaderboard**, **(2) overlayed ROC curves** (checking the low-FPR zone crucial for selective prime lending), and **(3) score density histograms** for non-defaulters vs. defaulters—where **smaller histogram overlap directly mirrors higher AUC and Gini**!

---

# Quick Exam Cheat Sheet

## Plain-English Word List

| Term | Simple Meaning |
| :--- | :--- |
| **Default / $PD$** | Missing payments (usually $90+$ DPD) / estimated chance of default over 1 year. |
| **Expected Loss ($EL$)** | Average statistical loss: $EL = PD \times EAD \times LGD$ (where $LGD = 1 - R$). |
| **PIT vs. TTC $PD$** | Today's macro-sensitive $PD$ (pricing/IFRS 9) vs. cycle-averaged $PD$ (Basel capital to avoid **procyclicality**). |
| **Adverse Selection** | Pooled pricing drives away safe **prime** borrowers and attracts risky **subprime** ones. |
| **Risk Bucketing / Homogeneity** | Grouping borrowers with truly similar risk (8–12 buckets) so new loans safely inherit $PD_{\text{bucket}}$. |
| **LDP / Cold-Start Dilemma** | Low-Default Portfolios (sovereigns) or brand-new loans with too few defaults ($< 50$) for frequentist MLE. |
| **Logit / Sigmoid** | Natural log of default odds $\ln(p/(1-p))$, squeezed into $(0, 1)$ by $1/(1+e^{-\text{logit}})$. |
| **Bayesian Updating** | Blending a **Prior** with new **Likelihood** evidence to get a **Posterior** (which becomes tomorrow's prior). |
| **Discrimination vs. Calibration** | Ranking defaulters higher (**ROC-AUC**, $\text{Gini} = 2\text{AUC}-1$) vs. predicting accurate exact $PD\%$ (decile plots). |
| **SHAP / LIME** | Post-hoc explainability overlays explaining individual ML credit decisions for Basel III / GDPR compliance. |
| **Concept Drift / SR 11-7** | Economic shifts changing how borrower traits predict default / US supervisory rulebook for independent validation. |

## How to Answer Typical Subjective Exam Questions

1. **"Explain Expected Loss, why $PD$ is its most sensitive parameter, and compare PIT vs. TTC $PD$."** — State $EL = PD \times EAD \times LGD$ ($LGD = 1-R$). Give the USD 1M mortgage example ($PD: 2\% \to 3\%$ jumps $EL$ by $+50\%$ from USD 9k to 13.5k) and note how $PD$ drives pricing, IFRS 9 provisions (expected loss), and Basel IRB capital (unexpected loss). Contrast PIT (cyclical, pricing/IFRS 9) vs. TTC (stable, Basel capital) and trace the **procyclicality** credit-crunch loop.
2. **"Why do banks use risk bucketing, and when must they move to Logistic Regression?"** — Explain **adverse selection** from pooled pricing (prime 1% + subprime 25% priced at 5%), define frozen cohort $PD_{\text{bucket}}$, **inheritance mechanism**, and **within-bucket homogeneity** (cite splitting the 8% junior-corporate bucket into 12% Tech and 5% Manufacturing). Note the 8–12 bucket bias–variance sweet spot and the dimensionality cliff ($5^4 = 625$ cells) that motivates smooth Logistic Regression (bounding $(0,1)$ unlike OLS and outputting direct $PD$ unlike Altman Z-Score).
3. **"When and why should a bank choose Bayesian $PD$ over frequentist Logistic Regression?"** — Cite **cold-start** launches (fintech/microlending) and **Low-Default Portfolios** (sovereigns) where frequentist MLE breaks down below ~50 defaults (giving naive 0%). Write Bayes' Theorem + Law of Total Probability, cite the **late-payment example** ($5\%$ prior $\to 26.9\%$ posterior, avoiding $70\%$ base-rate neglect) and 3-year microlending sequence ($3.0\% \to 2.5\% \to 2.8\% \to 3.2\%$), plus the 4 prior-governance rules.
4. **"Compare Logistic Regression, Random Forests, SVMs, and Neural Networks for $PD$ modelling under banking regulations."** — Explain non-linear interactions + the asymmetric double-sided penalty (losing small margin vs. losing 45% LGD principal). Contrast all four on accuracy, data volume, compute/latency (flagging slow `probability=True` SVMs), and transparency. Explain **Basel III / GDPR** adverse-action and anti-bias mandates, post-hoc **SHAP/LIME**, and the **European bank (RF + SHAP)** vs. **emerging-market fintech (Deep NN)** contrast + champion–challenger/hybrid setups.
5. **"Why isn't high ROC-AUC/Gini enough to approve a $PD$ model? Walk through practical validation diagnostics."** — Separate **discrimination** ($\text{Gini} = 2\text{AUC}-1$, benchmark $0.50$) from **calibration** (halving every $PD$ leaves AUC unchanged while halving reserves!). Detail the lab's three checks: **(1) feature dispersion (`describe()`)**, **(2) auditing coefficient signs** (catching `dti_ratio` multicollinearity sign flips), and **(3) decile calibration plots** (spotting localized over-prediction in Deciles 1–4) + score histograms and SR 11-7 drift triggers.
