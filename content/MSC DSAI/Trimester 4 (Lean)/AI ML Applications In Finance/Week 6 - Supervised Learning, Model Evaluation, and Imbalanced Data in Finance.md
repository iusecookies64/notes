> [!info] Beginner-Friendly Lean Notes
> **What This Week Answers:** Once financial data is clean, how do we pick a model regulators will actually approve, grade it honestly when bad events (defaults/fraud) are super rare, and handle severe class imbalance without faking our results?
> **Read Time:** ~10 min | **Full Detailed Notes:** [Open Original Note](<../../Trimester 4/AI ML Applications In Finance/Week 6 - Supervised Learning, Model Evaluation, and Imbalanced Data in Finance.md>)
> *(Currency key: **₹** = Indian Rupees; 1 lakh = 100,000; 1 crore = 100 lakh = 10 million.)*

# The Big Picture: Why Everyday ML Habits Fail in Banking

In Week 5 we built clean, leak-free data. **Week 6 teaches how supervised machine learning actually works inside a regulated bank.** Standard textbook ML habits—maximizing plain accuracy, picking a black-box neural network for a tiny score bump, or balancing data *before* splitting—blow up in finance for three reasons:
1. **Bad events are naturally rare:** Only ~2%–5% of approved loans default, and <1% of payments are fraud.
2. **Mistakes have wildly lopsided rupee costs:** Missing one defaulted loan wipes out the profit of 15–20 good loans!
3. **Regulators demand clear explanations:** If you reject a borrower, the law requires concrete reasons—not *"the neural network said no."*

We tackle this across four steps: **problem framing, financial features & model choice** (`6.1`) → **honest metrics & rupee-based cutoffs** (`6.2`) → **leak-free imbalance handling & calibration** (`6.3`) → **the QuickPay BNPL early-default lab** (`6.4`).

---

# 6.1 Supervised Learning, Financial Features & Picking the Right Model

Traditional banking software uses rigid `if / else` rules (fine for legal cutoffs like *"age $\ge 18$"*, useless for spotting subtle patterns across millions of transactions). **Supervised learning** learns a mapping $y \approx f(x)$ from past **labelled** examples (inputs $x$ + real outcomes $y$). While **unsupervised learning** explores *unlabelled* data to group customers or spot oddballs, core production finance models are overwhelmingly **supervised** because banking creates verified real-world labels daily (paid vs. defaulted loans, real vs. fake transactions).

*(Note: Because economic conditions shift over time, finance often splits data **chronologically**—train on older months, test on newer months—rather than random shuffles!)*

**Two quick finance definitions:**
- **Default:** Breaking a legal loan promise (typically missing installments past $60+$ or $90+$ days overdue—not a software setting!).
- **Underwriting & ITRs:** **Underwriting** is the bank's vetting process before approving a loan; **ITRs** (Income Tax Returns) are official annual tax filings proving steady income when applicants lack company payslips. *(Example: Given a new applicant earning USD 50,000 with zero debt, 3 straight years of ITRs, and rising income, a supervised credit model compares them against thousands of historical borrowers to assign a low default probability.)*

## Regression vs. Classification (and How They Connect)

| Dimension | Regression | Classification |
| :--- | :--- | :--- |
| **Output ($\hat{y}$)** | Continuous number (rupees, price) | Discrete bucket (**Binary:** 2 classes; **Multi-class:** 3+ risk tiers) |
| **Error Metrics** | **MAE** (linear rupee error) & **MSE** (heavily punishes big tail misses!) | Confusion matrix, **AUC-ROC**, **Gini**, **KS**, **PR-AUC**, Precision, Recall, $F_1$ |
| **Finance Uses** | Next-month card spend, stock price, max loan amount | Default (yes/no), payment fraud (yes/no), Low/Med/High credit risk |

$$
\text{MSE} = \frac{1}{N} \sum_{i=1}^{N} (y_i - \hat{y}_i)^2, \qquad \text{MAE} = \frac{1}{N} \sum_{i=1}^{N} |y_i - \hat{y}_i|
$$

**Dual-Framing Example (Monthly Card Spend):** The exact same card history can be **regression** (predict exact next-month spend like ₹12,000 or ₹45,000 to set a **credit limit** [max borrowing cap]) OR **binary classification** (will spend beat ₹50,000 to qualify for a premium card?). In fact, credit scorecards link both: they first estimate a continuous **PD (Probability of Default)**, then apply a cutoff to trigger *Approve* or *Decline*!

## Why ~80% of Financial Edge ("Alpha") Comes From Features

Finance runs mostly on **tabular data** (tables of numbers and categories), where smart domain features drive ~80% of predictive edge (**alpha** = excess return / commercial edge). Watch out for **two classic data traps**:
1. **Non-Stationarity & Corporate Actions (Stock Split Trap):** Markets drift over time, and raw stock prices break on **stock splits**. Every share has a nominal legal **face value** (e.g., ₹10). In a $1:5$ split, 1 share splits into 5 shares and the price divides by 5 without changing real wealth!
   - *SBI Worked Example:* In 2020, ₹1,00,000 buys 50 shares at ₹2,000 (face value ₹10). In 2021, a $1:5$ split turns that into **250 shares** (adjusted price ₹400, face value ₹2). By 2026 at ₹958/share, the portfolio is worth $250 \times ₹958 = \mathbf{₹2,39,500}$ (**+139.5% profit!**)—yet a naive model comparing raw ₹2,000 vs. ₹958 falsely thinks the investor crashed! Always use **split-adjusted prices and % returns**.
2. **Market Noise & Exogenous Shocks:** Trading prices jump on outside (**exogenous**) shocks like geopolitical news or central bank **liquidity** moves. *(Watch the overloaded word **liquidity**: **market liquidity** = how fast you can sell an asset without moving its price; **systemic banking liquidity** = spare cash circulating among banks!)* Combine **OHLC** (Open, High, Low, Close) price bars with news/sentiment context.

**The Four Pillars of Financial Features:**
*(To compare a giant ₹50,000 cr company against a ₹10,000 cr peer by **market capitalization** [share price $\times$ total shares], always normalize raw rupee totals into accounting ratios from the **balance sheet**, **income statement**, and **cash flow statement**!)*

| Pillar | What It Captures | Key Examples |
| :--- | :--- | :--- |
| **1. Quantitative / Time-Series** | Math on market prices & trading | Split-adjusted % returns, trading volume, intraday ranges, rolling trends |
| **2. Fundamental Accounting Ratios** | Scale-free financial health | **Liquidity:** Current & Quick Ratios; **Solvency/Leverage** (debt vs. **equity** [owners' net worth]): Debt-to-Equity, Interest Coverage; **Profitability/Valuation:** **ROE** (profit/equity), **Net Profit Margin** (profit/sales), **EBITDA** (core operating cash profit) growth, **P/E** (price/earnings) |
| **3. Transactional / Behavioral / Alt** | Live customer & market behavior | **Transaction velocity** (speed/frequency of swipes), **AML** (Anti-Money Laundering) flags, media/social sentiment |
| **4. Structural & Event Context** | Big outside shifts | CEO changes, RBI policy announcements, corporate actions |

In regulated lending, features must also obey **economic monotonicity** (more past late payments should *always* push risk higher, never zig-zag!) and exclude **prohibited variables** (race, religion, gender, caste) and **proxy variables** (pin code, device price) that sneak bias back in.

## Picking an Algorithm: Why Accuracy Isn't Enough

| Algorithm Family | Non-Linear Power | Data Needed | Transparency | Finance Verdict |
| :--- | :--- | :--- | :--- | :--- |
| **Linear / Logistic Regression** | Low (additive) | Modest–Large | **High** (clear weights) | **Gold standard for regulated credit scorecards** |
| **Tree Ensembles** *(Random Forest, Gradient Boosting)* | **High** | Moderate–Large | Moderate–Low (needs SHAP) | Great for complex fraud/challenger models |
| **Neural Networks** | **Very High** | **Very Large** | **Very Low** (black box) | Rare in core loan approvals due to audit risk |

Banks weigh **five non-accuracy criteria**: **(1) Interpretability**, **(2) Inference speed** (fraud models must score in milliseconds!), **(3) Data size** (complex models overfit tiny default counts), **(4) Maintainability** (reducing operational **liability**—institutional risk when key engineers leave), and **(5) Model Governance / MRM** (Model Risk Management: audit trails, independent validation, and **drift** monitoring).

**Why Interpretability Rules Finance:** (1) Law requires **adverse action reasons** when rejecting credit (e.g., *"high credit usage"*, *"past late payments"*—under RBI fair-practices rules and US ECOA/FCRA), (2) fraud analysts need clear clues to review alerts fast, (3) regulators audit for hidden **proxy discrimination**, and (4) transparency builds long-term trust.
- *Bank Loan Example:* Between **Logistic Regression** (slightly lower accuracy) and a **Neural Network** (slightly higher accuracy), the bank deploys **Logistic Regression** because it natively satisfies explainability, compliance, fairness, and audit rules!

> [!warning] SHAP Complements—Never Fully Replaces—Transparent Models
> **SHAP (SHapley Additive exPlanations)** breaks down an individual prediction from a complex model (like Gradient Boosting) into per-feature contributions *after* training. It's invaluable for fraud alerts and challenger benchmarks, yet in core regulated lending, risk committees still often prefer Logistic Regression—transparent **by design**, not approximated afterward.

---

# 6.2 Grading Classifiers & Cost-Based Cutoffs

## The Accuracy Paradox & The Confusion Matrix

Suppose $5\%$ of loans default and $95\%$ repay. A lazy dummy model that predicts **"No Default" for everyone** scores **$95\%$ accuracy**—yet catches **$0\%$ of defaults** and loses $100\%$ of bad principal! **Plain accuracy is broken on imbalanced data.**

Always inspect the **$2 \times 2$ Confusion Matrix** at your live cutoff $\tau$:
- **True Positive ($TP$):** Real bad event caught (caught default/fraud).
- **True Negative ($TN$):** Real good case cleared (approved good borrower/legit payment).
- **False Positive ($FP$):** False alarm (blocked legit swipe / wrongly flagged good borrower).
- **False Negative ($FN$):** Missed bad event (approved a defaulter / let fraud slip through).

$$
\text{Recall (TPR)} = \frac{TP}{TP + FN}, \qquad \text{FPR} = \frac{FP}{FP + TN}, \qquad \text{Precision} = \frac{TP}{TP + FP}, \qquad F_1 = \frac{2 \cdot \text{Precision} \cdot \text{Recall}}{\text{Precision} + \text{Recall}}
$$

- **Recall ($TPR$):** Fraction of actual bad events you caught. *(Avoid calling it "sensitivity" in banking—finance uses "sensitivity" for portfolio price change per factor shock!)*
- **Precision:** Fraction of your alerts that are *actually* bad (controls investigator workload & false alarms).
- **$F_1$ Score:** Uses the **harmonic mean** so weak precision can't hide behind high recall (e.g., $98\%$ recall + $4\%$ precision $\implies F_1 = 7.7\%$!). However, $F_1$ treats $FP$ and $FN$ as equally expensive—which is **false** in finance!

## Threshold-Independent Ranking Metrics (Before Picking a Cutoff)

| Metric | Plain-English Meaning | Best Role |
| :--- | :--- | :--- |
| **AUC-ROC** & **Credit-Risk Gini** | Chance a random defaulter outscores a random safe borrower ($0.5$ = guessing, $1.0$ = perfect). **$\text{Gini} = 2 \cdot \text{AUC} - 1$** *(retail target $\text{Gini} \ge 0.40\text{–}0.60$)*. | Comparing candidate models across *all* cutoffs. |
| **KS Statistic** | Widest vertical gap between bad and good cumulative score curves: **$KS = \max_\tau (TPR(\tau) - FPR(\tau))$** (often $\times 100$; e.g., $72\%$ bads vs. $24\%$ goods $\implies KS_{100} = 48$). | Gauging sharpest single separation for a loan cutoff! |
| **PR-AUC** *(Average Precision)* | Area under Precision–Recall curve; its random baseline equals the **actual minority rate** (e.g., $0.043$, NOT $0.50$!). | Catching false-alarm blowups that AUC-ROC hides when $TN$ is huge! |

> [!warning] Overloaded Word Alert: Credit-Risk Gini $\neq$ Tree Gini Impurity!
> Never mix up **Credit-Risk Gini** ($2 \cdot \text{AUC} - 1$, where *higher* = better ranking) with Decision-Tree **Gini impurity** ($1 - \sum p_k^2$) or economic income-inequality Gini!

## Asymmetric Error Costs & Cost-Based Threshold Selection

Lowering cutoff $\tau$ catches more bads (**Recall $\uparrow$**) but triggers more false alarms (**Precision $\downarrow$**); raising $\tau$ does the reverse. Which way should you slide $\tau$? Follow the **rupee math**—and check what $y = 1$ means!
- **Payment Fraud ($y=1$ Fraud) or Credit Risk-Flagging ($y=1$ Flag Default):** Missing a bad case ($FN$) causes a huge loss, while a false alarm ($FP$) costs a cheap **OTP** check, verification call, or **human-in-the-loop** manual review → **lower $\tau$** for higher recall!
- **Credit *Approval* Framing ($y=1$ Approve):** Here $FP$ = approving a defaulter (huge loss!) and $FN$ = rejecting a good customer (lost profit) → **raise $\tau$** for higher precision!

$$
\text{Total Cost}(\tau) = FN(\tau) \cdot C_{FN} + FP(\tau) \cdot C_{FP} \qquad \Longrightarrow \qquad \tau^* = \arg\min_{\tau} \text{Total Cost}(\tau)
$$

*Worked Cost Examples:* (1) **Payment fraud:** $C_{FN} = ₹8,000$ loss vs. $C_{FP} = ₹50$ verification friction (**$160:1$ ratio**). (2) **Credit default with manual review:** $C_{FN} = \text{USD } 10,000$ loss vs. $C_{FP} = \text{USD } 150$ human review (**$66.7:1$ ratio**). In both cases, because $FN$ is vastly costlier than $FP$, sweep $\tau$ well **below $0.5$** to minimize total monetary cost!

---

# 6.3 Class Imbalance, Resampling & Probability Calibration

Class imbalance isn't a data bug—it's **built into finance**:
- **Credit Default ($2\%$–$5\%$):** Pre-loan screening already weeds out the riskiest applicants; defaults are only seen on funded loans (defined via **DPD** [Days Past Due]—commonly **$60+$ DPD** for short-term BNPL or **$90+$ DPD** standard).
- **Payment Fraud ($<1\%$)** & **Insurance Claims Fraud ($<1\%$–few $\%$):** Active security controls keep fraud rare to protect customer trust.

**Two hidden dangers during setup:** (1) Equal-weighted loss functions let the model get lazy and mostly fit the $96\%$–$99\%$ majority class. (2) Unstratified random splits can accidentally put too few defaults into the test set—always use **stratified splitting** (`stratify=y` / `StratifiedKFold`, keeping exact class ratios in every split) plus **out-of-time** testing before launch!

## Four Remedies for Class Imbalance

| Technique | Type | How It Works | Catch / When to Use |
| :--- | :--- | :--- | :--- |
| **Class Weighting** *(`balanced`)* | Model-level | Multiplies minority error penalty in training loss | **Try FIRST!** Zero dropped rows, zero fake data—*but distorts probabilities!* |
| **Random Undersampling** | Data-level | Keeps $100\%$ of minority rows; randomly drops majority rows *(e.g., $10{,}000$ legit + $100$ fraud $\to 500 + 100$)* | Fast, but tossing $95\%$ of normal variety inflates live false alarms! Use only when majority data is massive. |
| **SMOTE** *(Synthetic Minority Oversampling)* | Data-level | Creates *synthetic* minority rows by interpolating between nearby minority points (not exact duplicates) | Keeps all real rows, but can invent unrealistic profiles across noisy or mixed categorical features. |
| **Hybrid Resampling** | Data-level | Moderate undersampling + moderate SMOTE | Balances speed & variety on huge, severely skewed datasets. |

> [!warning] Two Golden Rules of Imbalance Handling (Exam Favorites!)
> 1. **NEVER Resample Before Splitting (Zero Leakage!):** Resampling (SMOTE/undersampling) and preprocessing (imputation/scaling) MUST run **strictly on `X_train` AFTER the train–test split**—never on `X_test`! Running SMOTE before splitting causes **(a) cross-boundary leakage** (interpolated synthetic twins sit across train & test, letting models memorize test neighborhoods) and **(b) a fake $50/50$ test set** that hides real-world false alarms! Always wrap inside **`ImbPipeline`** so resampling happens only inside `.fit()`.
> 2. **Rebalancing Breaks Probability Calibration!** Undersampling, SMOTE, and `class_weight="balanced"` trick the model into thinking defaults happen $50\%$ of the time instead of $4\%$—pushing raw scores way up (a true $4\%$ borrower looks like $0.45$!). That ruins **risk-based pricing** and **Expected Loss reserves** ($\text{EL} = \text{PD} \times \text{LGD} \times \text{EAD}$, where **LGD** = % lost on default and **EAD** = rupees owed): for ₹10,000 EAD and $0.90$ LGD, true $\text{PD} = 0.04$ gives **$\text{EL} = ₹360$**, whereas uncalibrated $0.45$ gives **₹4,050** (**$>11\times$ wrong!**). Use rebalanced scores strictly for **ranking**, or recalibrate afterward (Platt scaling, isotonic regression, or Bayes prior-odds adjustment).

---

# 6.4 Week 6 Lab: QuickPay BNPL Early Default (`bnpl_loans.csv`)

**The Scenario:** **QuickPay** is a mobile **BNPL (Buy Now, Pay Later)** app splitting purchases into $3, 6, 9$, or $12$ EMIs. QuickPay pays the merchant upfront on Day 0 and earns thin **MDR** (Merchant Discount Rate: ~$2\%$–$6\%$ merchant fees). Target **`default_90d`** = going $60+$ DPD within $90$ days (**early / first-payment default**, occurring in $\approx 4.35\%$ or $1$ in $23$ of $12{,}000$ synthetic loans with zero PII).
- **Error costs:** Missed default $C_{FN} = ₹9,000$ net loss; wrongly flagged good user $C_{FP} = ₹600$ lost profit (**$15:1$ ratio** — 1 default wipes out 15 good loans!).
- **Data quirks:** `monthly_income` is missing for $\approx 2.7\%$ of rows, concentrated in `Gig Worker` applicants (impute median strictly on `X_train` via `make_prep()`); `city_tier` and `device_type` need fairness checks for proxy bias; `customer_id` is excluded.

## Key Takeaways Across the 8-Step Lab

1. **Stratified 75/25 Split (`random_state=42`):** Keeps the exact $4.35\%$ default rate across $9{,}000$ train and $3{,}000$ locked test rows.
2. **Exposing the Intern's $95.7\%$-Accurate Model:** Unweighted Logistic Regression at $\tau = 0.5$ gets ~$95.7\%$ accuracy by barely flagging anyone—catching almost zero defaults!
3. **Right Metrics:** Drop plain accuracy; track **AUC-ROC / Gini**, **KS**, **PR-AUC** (benchmarked against the $0.043$ random baseline!), Recall, Precision, and **Expected Cost per $1{,}000$ loans**.
4. **Imbalance Shootout (`ImbPipeline` on untouched `X_test`):** Class weighting, SMOTE, and undersampling all boost Recall (and lower Precision) at $\tau = 0.5$, yet **AUC-ROC and KS barely move**! *Why?* On linear Logistic Regression, balancing priors mainly shifts the **intercept** upward without changing the relative feature weights that control rank order.
5. **Deliberate Leakage Demo:** Fitting `make_prep()` + `SMOTE` on full data *before* splitting `HistGradientBoostingClassifier` fakes inflated AUC, KS, and precision via cross-split synthetic twins + a $50/50$ test set.
6. **5-Fold Stratified CV & Explainability:** Class-weighted Logistic Regression matches/beats Gradient Boosting in CV AUC stability *and* gives transparent, sensible weights (`prior_late_payments` +, `credit_limit_utilisation_pct` +, `loan_amount` +; `prior_loans_repaid` −, `account_age_months` −, `monthly_income` −) for instant adverse-action reasons!
7. **Cost-Based Cutoff & Bayes Break-Even Probability:** Sweep $\tau \in [0.05, 0.95]$ to beat trivial policies (*Approve Everyone* $\approx ₹3,91,300$ per $1{,}000$ loans; *Decline Everyone* $\approx ₹5,73,900$). On **perfectly calibrated** probabilities $p$, flagging is cheaper whenever $600(1 - p) \le 9{,}000\,p$:
   $$
   p^* = \frac{C_{FP}}{C_{FN} + C_{FP}} = \frac{600}{9{,}000 + 600} = \frac{600}{9{,}600} = 0.0625 \; (6.25\%)
   $$
   *(On `class_weight="balanced"` raw scores, the optimal cutoff $\tau^*$ lands much higher—often near $0.50+$—because scores are inflated, yet it selects the exact same riskiest borrowers! Higher recoveries lowering $C_{FN}$ push $p^*$ up; bigger default losses pull $p^*$ down.)*
8. **Executive Memo & Pre-Production Gates:** Before live launch, pass **5 gates**: (1) **Out-of-time (OOT)** testing on newer loan **vintages**, (2) tune $\tau^*$ on a separate validation split (not `X_test`!), (3) **fairness/proxy audits** (`employment_type`, `city_tier`, `age`, `device_type`), (4) **probability calibration** before pricing/reserves, and (5) **reason-code mapping, shadow-mode testing** (scoring silently live), human review workflows, and **PSI** (Population Stability Index) drift monitoring.

---

# Quick Exam Cheat Sheet

## Plain-English Word List

| Term | Simple Meaning |
| :--- | :--- |
| **Supervised vs. Unsupervised** | Learning from labelled past outcomes (defaults/fraud) vs. finding patterns in unlabelled data. |
| **Regression vs. Classification** | Predicting a continuous number (rupees; MAE/MSE) vs. discrete buckets (Default Yes/No; AUC/KS/PR-AUC). |
| **Stock Split & Face Value** | Dividing 1 share into $k$ cheaper shares (dividing legal face value & price by $k$)—total wealth doesn't change! |
| **Market vs. Banking Liquidity** | How easily an asset sells without price drop vs. spare cash circulating across commercial banks. |
| **Adverse Action Notice / Proxy Bias** | Legal reason given for declining credit / neutral fields (pin code, device) secretly recreating unfair bias. |
| **SHAP** | Post-hoc tool splitting a complex model's individual prediction into per-feature contributions. |
| **Accuracy Paradox** | Getting $95\%$–$99\%$ accuracy on rare events simply by predicting "No Default / No Fraud" for everyone! |
| **AUC-ROC / Credit Gini / KS** | Global ranking score / $2\cdot\text{AUC}-1$ (not tree impurity!) / peak separation $\max(TPR - FPR)$. |
| **PR-AUC** | Minority-focused Precision–Recall area (no-skill baseline = actual minority rate, e.g., $4.3\%$). |
| **DPD (Days Past Due)** | Calendar days an installment is overdue ($60+$ DPD for BNPL, $90+$ DPD standard default). |
| **Stratified Split / `ImbPipeline`** | Splitting while keeping exact class % / pipeline guaranteeing resampling runs strictly inside training folds. |
| **SMOTE / Class Weighting** | Interpolating synthetic minority rows / up-weighting minority errors in loss (**try weighting first!**). |
| **Probability Calibration & EL** | Predicted $5\%$ truly defaults $5\%$ of the time; essential for pricing & Expected Loss ($\text{PD}\times\text{LGD}\times\text{EAD}$). |
| **MDR & Break-Even $p^*$** | Merchant fee funding BNPL / calibrated cutoff $C_{FP}/(C_{FN}+C_{FP})$ where flagging beats approving ($6.25\%$ for QuickPay). |

## How to Answer Typical Subjective Exam Questions

1. **"Why do banks often deploy Logistic Regression over a slightly more accurate Neural Network for loan approvals?"** — Explain the 4 regulated-finance imperatives: statutory **adverse action notices**, investigator actionability, **fair-lending / proxy-discrimination audits**, and **MRM** auditability/maintainability. Note that **SHAP** helps explain complex models (e.g., fraud), but does not fully replace inherent transparency in core underwriting.
2. **"Why is $95\%$ accuracy useless on a $5\%$-default dataset, and which metrics should replace it?"** — Show the trivial "No Default" model ($95\%$ accuracy, $0\%$ recall, $100\%$ credit loss). Replace it with **AUC-ROC / Credit-Risk Gini** ($2\text{AUC}-1$, global rank), **KS** ($\max(TPR-FPR)$, peak cutoff separation), **PR-AUC** (baseline = minority rate, exposing false alarms hidden by huge $TN$), and the raw **confusion matrix** + **expected rupee cost**.
3. **"How should a bank choose its classification threshold $\tau$ under asymmetric error costs?"** — Contrast framing ($y=1$ Fraud/Risk-Flag vs. Approval). State $\text{Total Cost}(\tau) = FN\cdot C_{FN} + FP\cdot C_{FP}$ and derive the Bayes break-even cutoff $p^* = \frac{C_{FP}}{C_{FN}+C_{FP}}$ (QuickPay: $\frac{600}{9,000+600} = 6.25\%$; Fraud ₹8,000 vs. ₹50 = $160:1$). Explain why uncalibrated `class_weight="balanced"` scores require a different raw $\tau^*$ to pick the same risk slice.
4. **"Compare Class Weighting, SMOTE, and Undersampling—and explain the two fatal mistakes with imbalance handling."** — Compare mechanisms & trade-offs (try **class weighting** first: zero data loss/fake rows; undersampling loses majority diversity; SMOTE can invent unrealistic profiles). Detail the 2 fatal traps: **(1) Pre-split resampling leakage** (cross-boundary synthetic twins + fake $50/50$ test set → always use `ImbPipeline` on stratified splits) and **(2) Calibration distortion** (inflating true $4\%$ PD to $45\%$ ruins pricing & $\text{EL} = \text{PD}\times\text{LGD}\times\text{EAD}$ reserves by $>11\times$!).
5. **"Why does raw financial data break naive ML features? Give the Stock Split Trap and the 4 feature pillars."** — Walk through the SBI $1:5$ split example (50 shares @ ₹2,000 $\to$ 250 shares @ ₹958 = $+139.5\%$ gain, falsely read as a crash without split adjustment). Summarize the **4 pillars** (quant/time-series, scale-normalized accounting ratios, behavioral/AML/alt data, structural events) plus monotonicity and screening prohibited/proxy features.
