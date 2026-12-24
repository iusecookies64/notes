> [!info] Lean Exam Briefing
> **The Big Picture:** Standard machine learning defaults—chasing accuracy, picking black-box models for tiny AUC gains, or balancing data before splitting—break badly in regulated finance, where defaults are rare, mistakes cost wildly unequal amounts, and regulators demand clear reasons for every decline.
> **Read Time:** ~7 min | **Full Deep-Dive:** [Open Original Note](<../../Trimester 4/AI ML Applications In Finance/Week 6 - Supervised Learning, Model Evaluation, and Imbalanced Data in Finance.md>)

---

# The Big Picture: What This Week Is Really About

Imagine you just joined a digital lender as a data scientist, and an intern proudly hands you a loan-default model with **$95.7\%$ accuracy**. Sounds like a slam dunk—until you look under the hood and realize the model simply says *"Approve everyone"* and misses almost every single borrower who runs off with the bank's money. That single trap is the heartbeat of Week 6. Picking up from Week 5's point-in-time data governance and feature pipelines, this week teaches you how to build, evaluate, and govern supervised learning models that actually survive in the real world of banks, credit cards, fraud desks, and BNPL lenders.

The story unfolds in four connected acts. First (**6.1**), you learn how to frame a financial problem, engineer trustworthy tabular features that respect market mechanics, and pick an algorithm regulators will actually let you deploy. Next (**6.2**), you throw out plain accuracy and replace it with ranking metrics, confusion matrices, and rupee-optimal cutoffs driven by asymmetric error costs. Then (**6.3**), you tackle structural class imbalance—why defaults and fraud are inherently rare, how to fix training bias without leaking test data, and why rebalancing silently corrupts predicted probabilities. Finally (**6.4**), you watch all three pieces come alive in the **QuickPay BNPL lab**, auditing that deceptive $95.7\%$ baseline end-to-end and preparing a model for production.

---

# 6.1 Foundations, Features, and Choosing a Model You Can Defend

Every sound financial model rests on three linked choices: matching the prediction target to the business decision, engineering clean tabular features, and selecting an algorithm whose governance profile passes regulatory scrutiny.

## Why Supervised Learning Runs Core Banking

Traditional banking software runs on rigid `if / else if / else` rules. Those work fine for simple statutory limits (like minimum borrower age), but they collapse when you need to spot subtle, non-linear interactions across millions of transactions or behavioral variables in **credit risk** (the risk a borrower fails to repay principal or interest on schedule). Supervised learning flips the workflow: instead of hand-coding rules, you feed historical inputs $x$ and observed outcomes $y$ so the algorithm learns a mapping $y \approx f(x)$ that generalizes to new customers.

Finance leans heavily on **supervised** rather than **unsupervised** learning for a practical reason: banks generate auditable ground-truth labels every day—loan repayments, confirmed fraud chargebacks, and realized prices. Unsupervised learning (clustering transaction logs or grouping news topics) helps with exploratory surveillance, but revenue- and risk-bearing engines in credit, fraud, and forecasting are overwhelmingly supervised. To prevent future macroeconomic regimes from leaking backward, practitioners split data (commonly $70/30$, $80/20$, or $75/25$) and often use chronological (**out-of-time**) splits rather than random shuffles.

Two quick terminology anchors: in finance, **default** does not mean a software setting—it means breaking a contractual repayment obligation (typically missing installments past a grace window like $60+$ or $90+$ days overdue). **Underwriting** is the lender's formal vetting before approving a loan, and in Indian retail lending, **ITRs (Income Tax Returns)** serve as third-party proof of multi-year income stability when applicants lack corporate payslips. For example, evaluating a new applicant earning $\$50{,}000$ with zero debt and three consecutive years of filed ITRs is classic supervised learning: the model compares that profile against thousands of past borrowers with known repayment outcomes.

## Regression vs. Classification: Often Two Sides of One Coin

Once your task is supervised, the target decides whether you use **regression** or **classification**:

| Dimension | Regression | Classification |
| :--- | :--- | :--- |
| **Target ($\hat{y}$)** | Continuous number (e.g., rupees, price) | Discrete category (binary or multi-class) |
| **Closeness Matters?** | Yes—distance $\|y - \hat{y}\|$ directly measures error | Discrete right/wrong, with asymmetric error costs |
| **Core Metrics** | MSE (penalizes big tail misses quadratically), MAE (weights errors linearly) | Confusion matrix, AUC-ROC, KS, Precision, Recall, $F_1$, PR-AUC |
| **Finance Examples** | Monthly card spend, asset prices, max loan size | Loan default (yes/no), fraud alert, Low/Medium/High risk tier |

In practice, banking pipelines chain both ideas together. Consider a bank modeling next-month credit card spending: framed as **regression**, it predicts a continuous amount like $\text{₹}12{,}000$ or $\text{₹}45{,}000$ to set credit limits; framed as **classification**, it asks whether spend exceeds a cutoff like $\text{₹}50{,}000$ to grant premium card perks. **Credit risk scorecards** do the exact same thing—they estimate a continuous **Probability of Default (PD)** first, then apply a policy cutoff to decide *Approve* or *Decline*.

## Feature Engineering: Where ~$80\%$ of the Edge Lives

Unlike image or text AI, financial ML mostly runs on **tabular data**, where roughly **$80\%$ of predictive edge ("alpha")** comes from domain-driven feature engineering rather than chasing fancier architectures. (Note: in statistics $\alpha$ is a significance or regularization parameter; in finance, **alpha** means risk-adjusted excess return or commercially useful predictive edge.)

Raw financial tables hide two classic landmines:
1. **Non-Stationarity and Corporate Actions:** Markets drift across economic regimes, so you need strict **point-in-time** discipline (never leaking later restatements into the past). Raw stock prices also break during **stock splits**, where each share divides into $k$ shares and its nominal **face value** (par value) and price divide by $k$ without changing wealth. In the **SBI split example**, comparing a raw $2020$ price ($\text{₹}2{,}000$, face value $\text{₹}10$) to a $2026$ price ($\text{₹}958$) after a $1{:}5$ split tricks a naive model into seeing a steep crash—when in reality $50$ shares became $250$ shares worth $\text{₹}2{,}39{,}500$ on a $\text{₹}1{,}00{,}000$ investment ($+139.5\%$ gain). Always compute split-adjusted prices and percentage returns.
2. **Market Noise and Exogenous Shocks:** Intraday trading (e.g., Indian equity hours $9{:}00\text{ AM}$–$3{:}15\text{ PM}$) reacts sharply to external shocks—leadership exits, geopolitics, and central bank liquidity moves. (Watch the overloaded word **liquidity**: *market liquidity* is how fast an asset converts to cash without moving its price, whereas *systemic banking liquidity* is surplus cash sloshing between commercial banks—when the RBI absorbs excess liquidity, borrowing tightens and asset prices reprice.) That is why market models blend **OHLC** bars with news and sentiment filters.

To stay scale-invariant across firms of different sizes (say, comparing a $\text{₹}50{,}000\text{ Cr}$ leader against a $\text{₹}10{,}000\text{ Cr}$ peer by market cap), practitioners organize features around **four pillars**:
- **Quantitative / Time-Series:** Split-adjusted returns, trading volume, directional moves, intraday ranges, rolling indicators.
- **Fundamental & Accounting Ratios:** Normalized health metrics from the balance sheet, income statement, and cash flow statement—*liquidity* (Current, Quick), *solvency/leverage* (Debt-to-Equity, Interest Coverage), and *profitability/valuation* (ROE, Net Profit Margin, EBITDA Growth, P/E).
- **Transactional, Behavioral & Alternative Data:** Transaction velocity, **AML (Anti-Money Laundering)** flags, financial/social media sentiment.
- **Structural & Event Context:** Management changes, central bank announcements, corporate actions.

In regulated lending, features must also satisfy **economic monotonicity** (more past late payments should always raise risk, never wiggle downward from overfitting) and exclude **prohibited variables** (race, religion, gender, caste) and **proxy variables** (pin code, city tier, device price) that smuggle bias back in.

## Picking the Algorithm: Why Boring Often Wins in Banking

Once your features are clean, you face the classic complexity-versus-interpretability trade-off across three algorithm families:

| Algorithm Family | Non-Linear Capacity | Data Needed | Inherent Interpretability | Typical Finance Role |
| :--- | :--- | :--- | :--- | :--- |
| **Linear / Logistic Regression** | Low (additive linear) | Modest to large | **High** (direct coefficients, monotonic) | Gold standard for regulated credit scorecards |
| **Tree Ensembles (Random Forest, Gradient Boosting)** | **High** (interactions) | Moderate to large | **Moderate–Low** (needs post-hoc tools) | Strong lift on complex fraud and tabular credit tasks |
| **Neural Networks** | **Very High** | **Very Large** | **Very Low** (black box) | Rare in core credit underwriting due to audit risk |

Here is the real-world twist: when two models have similar predictive power, **governance—not marginal accuracy—picks the winner**. Beyond accuracy, teams weigh **interpretability**, **speed/latency** (fraud checks have millisecond SLAs), **data size** (complex models overfit portfolios with few hundred defaults), **maintainability** (simpler models reduce institutional *liability* if staff leave—different from balance-sheet debt), and **Model Risk Management (MRM)** audit trails plus monitoring for **drift**.

Regulated finance raises the stakes on interpretability for four reasons: statutory **adverse action notices** (RBI fair-practices/digital lending mandates in India, echoing US ECOA/FCRA rules requiring concrete decline reasons like *"high credit utilization"*), investigator **actionability** for fraud/AML alerts, **fair-lending and proxy-discrimination audits**, and long-term **commercial sustainability**. That is why, in the **loan-approval selection example**, a bank chooses **Logistic Regression** over a slightly more accurate **Neural Network**: transparency by design beats opaque marginal lift.

When you genuinely need tree-ensemble lift (like in fraud detection), **SHAP (SHapley Additive exPlanations)** offers post-hoc, additive feature attributions for individual predictions.

> [!warning] SHAP Is a Bridge, Not a Free Pass
> Post-hoc tools like SHAP complement inherently interpretable models—they do not fully replace them. Core regulated underwriting still frequently demands models that are transparent by design.

---

# 6.2 Evaluation Metrics and Cost-Based Decisions

Once you have a model, a new headache shows up: how do you know if it is actually making you money—especially when bad events are rare?

## The Accuracy Paradox and the Confusion Matrix

Go back to our opening scare. On a loan book with $5\%$ defaulters and $95\%$ good borrowers, a dumb rule that predicts **"No Default" for everyone** scores **$95\%$ accuracy** while catching **$0\%$ of defaults** and eating $100\%$ of credit losses. Plain accuracy breaks under class imbalance because the majority class hogs the score.

To fix this, always crack open the $2 \times 2$ **confusion matrix** at your live cutoff $\tau$:
- **True Positive ($TP$):** Caught defaulter or fraudster.
- **True Negative ($TN$):** Approved good borrower or legitimate swipe.
- **False Positive ($FP$):** False alarm—blocking a good customer or flagging a good loan.
- **False Negative ($FN$):** Missed disaster—funding a defaulter or approving fraud.

From those four cells come the core rates: **Recall / TPR** ($TP/(TP+FN)$—share of actual bad events caught; note *sensitivity* is an ML synonym, but risk teams avoid it since in quant finance sensitivity means Greeks/duration), **FPR** ($FP/(FP+TN)$—share of good customers wrongly disrupted), and **Precision** ($TP/(TP+FP)$—share of alerts that are genuinely bad, which governs investigator workload). Never let a single headline metric hide the raw $TP/TN/FP/FN$ counts.

## Ranking Models Before Picking a Cutoff

Before choosing an operating cutoff $\tau$, risk teams compare how cleanly candidate models **rank** risky cases above safe ones:

- **AUC-ROC and Credit-Risk Gini:** The **ROC curve** plots TPR against FPR across every threshold. **AUC-ROC** is the probability that a random bad borrower scores higher than a random good one ($0.5$ = coin flip, $1.0$ = perfection). Credit teams rescale it into the **Credit-Risk Gini coefficient** (Somers' $D$ / Accuracy Ratio):
  $$
  \text{Gini} = 2 \cdot \text{AUC} - 1
  $$
  In plain English, this simply stretches the useful half of AUC ($[0.5, 1.0]$) onto a cleaner $0$-to-$1$ scale (so $\text{AUC} = 0.80$ becomes $\text{Gini} = 0.60$). Unsecured retail scorecards commonly target $\text{Gini} \ge 0.40$–$0.60$.
- **Kolmogorov–Smirnov (KS) Statistic:** While AUC averages across all cutoffs, **KS** zooms in on the model's single sharpest separation point between cumulative bad and good score distributions:
  $$
  KS = \max_{\tau} \bigl( TPR(\tau) - FPR(\tau) \bigr)
  $$
  In plain English, it asks: *at the best possible cutoff, how big is the percentage gap between the defaulters we catch and the good borrowers we accidentally sweep in?* (For example, catching $72\%$ of defaulters while flagging $24\%$ of good borrowers gives $KS = 0.48$, often quoted as $KS_{100} = 48$.)
- **PR-AUC (Average Precision):** Under extreme rarity (like $4.3\%$ defaults or $0.2\%$ fraud), a giant $TN$ pool shrinks FPR and makes AUC-ROC look deceptively rosy. **PR-AUC** fixes that blind spot because its random no-skill baseline equals the **minority rate itself** (e.g., $0.043$, not $0.50$).

| Metric | What It Measures | Scope | Best Job in Finance |
| :--- | :--- | :--- | :--- |
| **AUC-ROC / Gini** | Global ranking of bad above good | All thresholds | Comparing candidate models during development |
| **KS Statistic** | Peak gap between bad and good curves | Single best cutoff | Gauging peak separation for a loan approval cutoff |
| **PR-AUC** | Precision retention as recall rises | All thresholds (minority-focused) | Exposing false-alarm weakness under severe imbalance |
| **Confusion Matrix** | Exact counts of $TP, TN, FP, FN$ | Live production cutoff $\tau^*$ | Seeing exact error mix and computing real rupee cost |

> [!warning] Don't Mix Up "Gini" Definitions
> Credit-risk **Gini** ($2\,\text{AUC} - 1$) is a ranking score where *higher is better*. It is **not** decision-tree CART Gini impurity or the macroeconomic Gini index of income inequality.

## Turning Scores Into Decisions: Asymmetric Costs Beat Blind $F_1$

Once you lock a threshold $\tau$, **Precision** and **Recall** pull in opposite directions: lowering $\tau$ catches more bad cases (higher Recall) but sweeps in more false alarms (lower Precision); raising $\tau$ does the reverse. The **$F_1$ score** blends them with a harmonic mean so terrible performance on one side cannot hide (e.g., $98\%$ recall with $4\%$ precision gives an arithmetic average of $51\%$, but $F_1$ exposes it at $7.7\%$). Still, $F_1$ treats $FP$ and $FN$ as equally costly—which is dead wrong in finance.

One missed default typically wipes out the net interest profit of **$10$–$20$ good loans**. Always check how your positive class ($y = 1$) is framed before setting $\tau$:
- **Payment Fraud (`y = 1` = Fraud):** Missing fraud ($FN$) costs direct loss; a false alert ($FP$) is often just a cheap **OTP** check or call. In the lab's example, $\text{₹}8{,}000$ vs. $\text{₹}50$ ($160{:}1$) pushes $\tau$ **down** for higher recall.
- **Credit Risk-Flagging (`y = 1` = Default):** Missing a defaulter ($FN$) costs principal plus recovery; flagging a good customer ($FP$) triggers a **human-in-the-loop** manual review or lost margin. In the example, $\$10{,}000$ vs. $\$150$ ($66.7{:}1$) again pushes $\tau$ **down** to catch more defaults.
- **Credit Approval (`y = 1` = Approve):** Signs flip! Now $FP$ approves a defaulter (huge loss) while $FN$ rejects a good borrower (thin lost margin), pushing toward **higher precision** on approvals.

Instead of guessing $\tau = 0.5$, sweep $\tau$ to minimize total monetary error cost:
$$
\text{Total Cost}(\tau) = FN(\tau) \cdot C_{FN} + FP(\tau) \cdot C_{FP}
$$
In plain English, this just adds up the bill for every missed bad guy plus the bill for every wrongly annoyed good guy, tracing a U-shaped curve whose bottom is your optimal threshold $\tau^*$—and forcing data science, risk, and product teams to agree on explicit numbers for $C_{FN}$ and $C_{FP}$.

---

# 6.3 Class Imbalance, Resampling, and Calibration Traps

Cost-based thresholding picks the best cutoff *given* a model's ranking. Now comes the next problem: severe imbalance also warps how a model *learns*, how you *split* your data, and whether its output probabilities mean what you think they mean.

## Why Imbalance Is Structural, Not a Bug

In finance, rare positives are not sampling accidents—they are proof your controls are working. Pre-origination **underwriting** screens out the riskiest applicants, leaving only **$2\%$–$5\%$ defaults** inside the funded book (tracked via **DPD, Days Past Due**, typically **$60+$ DPD** for short-term/BNPL credit or **$90+$ DPD** under Basel/RBI rules). Active security controls similarly keep **payment fraud below $1\%$** (often $<0.5\%$). Insurance claims fraud and customer churn share this same structural skew.

Unweighted training losses reward models for ignoring those rare rows, and unstratified random splits inject wild variance into test default counts. That is why **stratified splitting** (`train_test_split(..., stratify=y)` and `StratifiedKFold`)—preserving exact class ratios in every split and fold—is mandatory baseline practice, later backed by temporal out-of-time checks.

## Your Toolkit: Data-Level vs. Model-Level Remedies

Practitioners fight imbalance from two angles—altering the training **data** or adjusting the **model/objective**:

| Technique | Level | How It Works | Upside | Main Risk / Watchout | When to Use |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Class Weighting** (`class_weight="balanced"`) | Model | Raises loss penalty on minority errors | Zero data loss, zero synthetic rows, fast | Inflates raw predicted probabilities | **Start here first** |
| **Random Undersampling** | Data | Keeps all minority rows, drops random majority rows | Fast training, sharper minority focus | Drops legit diversity (e.g., $10{,}000\text{:}100 \to 500\text{:}100$ throws away $95\%$ of normal behavior $\to$ more FPs) | Truly massive majority sets |
| **SMOTE** | Data | Interpolates synthetic minority points between neighbors (not copies) | Keeps $100\%$ of real rows | Can invent implausible profiles on noisy or categorical features | Modest datasets where dropping rows hurts |
| **Hybrid Resampling** | Data | Moderate undersampling + moderate SMOTE | Balances speed, diversity, and synthetic bloat | Extra ratios to tune | Very large, heavily skewed datasets |

## The Silent Trap: Rebalancing Breaks Probability Calibration

Here is the catch many students miss: **undersampling, SMOTE, and `class_weight="balanced"` all destroy probability calibration**. A model is calibrated when borrowers assigned a $5\%$ score actually default about $5\%$ of the time. When you rebalance a $4\%$ default book toward $50/50$, Bayes' rule shoves predicted log-odds sharply upward—so a borrower with a true $4\%$ risk can suddenly spit out a raw score around $0.45$–$0.50$.

For simple approve/decline ranking, that is fine. For **risk-based pricing** and **Expected Loss (EL)** reserves under Basel and IFRS 9, it is disastrous:
$$
\text{Expected Loss (EL)} = \text{PD} \times \text{LGD} \times \text{EAD}
$$
In plain English, a bank's expected loss (the **provision/reserve** charged against profit) equals the chance of default (**PD**) times the share it fails to recover (**LGD**, Loss Given Default) times the balance owed (**EAD**, Exposure at Default). Plugging a raw uncalibrated $0.45$ score instead of a true $0.04$ PD into an $\text{EAD} = \text{₹}10{,}000$, $\text{LGD} = 0.90$ loan blows the reserve from **$\text{₹}360$ to $\text{₹}4{,}050$**—over an **$11\times$ error**! Treat rebalanced outputs strictly as rank-order scores (tuning thresholds on the untouched real distribution), or recalibrate them post-hoc (Bayes prior-odds adjustment, Platt scaling, or isotonic regression) before pricing or provisioning.

## The Golden Rule Against Resampling Leakage

> [!warning] Never Resample Before Splitting
> Preprocessing (imputation, scaling) and resampling (SMOTE, undersampling) must run **strictly on `X_train`, strictly AFTER the train-test split**, and **NEVER on `X_test`**.

Resampling before splitting causes two simultaneous lies: (1) **cross-boundary synthetic leakage**, where an interpolated SMOTE child lands in train while its real parent lands in test (letting flexible models memorize neighborhoods), and (2) a **fake $50/50$ test set** that hides real-world false alarms. Wrapping everything in `imblearn.pipeline.Pipeline` (`ImbPipeline`) guarantees safety automatically:

```mermaid
flowchart LR
    A["Raw Data"] --> B["Stratified Split"]
    B -->|"Train Only"| C["ImbPipeline Fit: Impute/Scale -> Resample -> Model"]
    B -->|"Locked Untouched Test"| D["Predict Scores (No Resampling)"]
    C --> D
    D --> E["Cost-Optimal Cutoff & Metrics"]
    E --> F["Recalibrate PD if Pricing / EL"]
```

---

# 6.4 Putting It Together: The QuickPay BNPL Lab

The QuickPay lab turns Sections 6.1–6.3 into a concrete workflow using `bnpl_loans.csv` ($12{,}000$ synthetic Buy Now, Pay Later loans, zero PII). QuickPay pays merchants upfront on **Day $0$** and earns thin **Merchant Discount Rates (MDR)** of roughly $2\%$–$6\%$. That makes **early default** (`default_90d`, defined as $60+$ DPD within $90$ days, occurring in $\approx 4.35\%$ or $1$ in $23$ loans) brutal: a missed default costs **$C_{FN} = \text{₹}9{,}000$** net credit loss, while flagging a good borrower costs **$C_{FP} = \text{₹}600$** lost margin—a **$15{:}1$ asymmetry**. Watch for the intentional data wrinkle: roughly $2.7\%$ of `monthly_income` values are missing, mostly among `Gig Worker` applicants, so median imputation must stay strictly inside training folds. And `customer_id` is excluded; `city_tier`, `employment_type`, `age`, and `device_type` require fairness/proxy checks.

Here is the eight-step arc and what each step proves:
1. **Stratified Split (`75/25`):** Locks $3{,}000$ test rows while keeping the $\approx 4.3\%$ default rate identical across train ($9{,}000$) and test.
2. **Audit the Intern's Baseline:** An unweighted Logistic Regression at $\tau = 0.5$ mirrors the trivial "predict $0$" rule—scoring $\approx 95.7\%$ accuracy by missing nearly every default.
3. **Pick Real Metrics:** Ditch plain accuracy; report AUC/Gini, KS, PR-AUC (benchmarked against $\approx 0.043$, not $0.50$), Recall, Precision, and Expected Cost per $1{,}000$ applicants.
4. **Compare Remedies Leak-Free:** Running Baseline LR, `class_weight="balanced"`, SMOTE, and Random Undersampling inside `ImbPipeline` at $\tau = 0.5$ makes Recall and `% flagged` surge while Precision drops—yet **AUC and KS barely move**. Why? For a linear model, rebalancing mostly shifts the intercept toward $50/50$ without changing relative feature-weight rankings.
5. **Prove Leakage Hurts (`HistGradientBoostingClassifier`):** Fitting `make_prep()` + `SMOTE` *before* splitting yields fake, inflated AUC, KS, precision, and recall from cross-split synthetic leakage and a balanced test set. Only the `ImbPipeline` result on untouched `X_test` counts.
6. **5-Fold Stratified CV & Explainability:** Compare balanced Logistic Regression against `HistGradientBoostingClassifier` on `X_train` using CV AUC mean and stability, and check standardized LR coefficients for economic sense (late payments, high utilization, and larger loans push risk *up*; prior repaid loans, account age, and income push risk *down*). When LR matches or beats boosting, LR wins decisively on native adverse-action explainability.
7. **Cost-Based Threshold & Bayes Break-Even:** Sweeping $\tau \in [0.05, 0.95]$ minimizes rupee cost per $1{,}000$ loans versus two dumb benchmarks: **Approve Everyone** ($\approx \text{₹}3{,}91{,}300$) and **Decline Everyone** ($\approx \text{₹}5{,}73{,}900$). If a model were **perfectly calibrated**, you should flag an applicant whenever their default probability crosses the Bayes break-even point:
   $$
   p^* = \frac{C_{FP}}{C_{FN} + C_{FP}} = \frac{600}{9{,}000 + 600} = 6.25\%
   $$
   In plain English, once there is at least a $6.25\%$ chance a borrower defaults, the expected credit loss beats the margin you give up by flagging them. On a `class_weight="balanced"` model, however, the raw optimal cutoff $\tau^*$ lands much higher (often near or above $0.50$) because class weighting inflates scores upward without changing the underlying risk quantile selected.
8. **Executive Memo & Pre-Production Gates:** Summarize the model choice, $\tau^*$, cost savings, and honest limitations (synthetic data, uncalibrated scores, `Gig Worker` missingness, tuning $\tau^*$ on test) in $150$–$250$ words. Before going live, clear these gates: **out-of-time (OOT) validation** on newer loan *vintages*, separate validation-set threshold tuning, fairness/proxy audits, probability calibration, adverse-action reason codes, **shadow-mode testing**, human-in-the-loop review, and **PSI (Population Stability Index)** drift monitoring.

> [!summary] Looking Ahead to Week 7
> Week 6 gives you the evaluation, calibration, and leak-free imbalance toolkit. **Week 7** plugs it straight into regulated banking's signature problem: modular credit risk modeling ($\text{PD}, \text{LGD}, \text{EAD}$) and Weight-of-Evidence scorecards.

---

# Exam Cheat Sheet: Key Points to Write

## Key Terms & Plain-English Meanings

| Term | Plain-English Meaning |
| :--- | :--- |
| **Alpha (Finance)** | Risk-adjusted excess return or commercially useful predictive edge (different from statistical $\alpha$). |
| **Underwriting & ITRs** | Formal pre-loan vetting; in India, Income Tax Returns verify multi-year income without payslips. |
| **DPD (Days Past Due)** | Calendar days an installment is overdue; defaults are typically $60+$ (BNPL) or $90+$ DPD (Basel/RBI). |
| **Face Value & Stock Split** | Nominal legal share value; $1{:}k$ splits cut price and face value by $k$ without changing total wealth. |
| **Market vs. Banking Liquidity** | Fast asset-to-cash conversion without price impact vs. surplus cash circulating among commercial banks. |
| **Adverse Action Notice** | Mandatory concrete reasons given to a declined applicant (RBI rules; US ECOA/FCRA). |
| **SHAP** | Post-hoc method decomposing a complex model's single prediction into additive feature contributions. |
| **Credit-Risk Gini** | $2\,\text{AUC} - 1$; ranks risk from $0$ (random) to $1$ (perfect). Distinct from CART Gini impurity. |
| **KS Statistic** | Max gap between cumulative bad and good score curves across cutoffs ($0$–$100$ in credit scoring). |
| **PR-AUC** | Minority-focused area under Precision–Recall curve; baseline equals the base minority rate. |
| **SMOTE** | Creates synthetic minority points by interpolating between neighbors (not duplicating rows). |
| **Expected Loss (EL)** | $\text{PD} \times \text{LGD} \times \text{EAD}$; requires *calibrated* PD for pricing and IFRS 9 / Basel reserves. |
| **MDR & Vintage** | Merchant Discount Rate (BNPL fee revenue, $2\%$–$6\%$); loan cohort originated in the same period. |
| **Shadow Mode & PSI** | Scoring live apps silently without acting; Population Stability Index tracking score/feature drift. |

## If Asked in the Exam

- **"Why shouldn't we deploy a more accurate Neural Network for loan approval?"** Hit the 4 finance interpretability pillars (*adverse action notices*, *investigator actionability*, *fair-lending/proxy audits*, *commercial sustainability*), plus *MRM/auditability*, *data requirements*, *speed/latency*, *maintainability*, and note **SHAP** complements rather than replaces glass-box models like Logistic Regression.
- **"Why is $95.7\%$ accuracy useless on loan/fraud data, and what should we report instead?"** Explain the **accuracy paradox** (majority class dominates; predicting all $0$s misses $100\%$ of losses). Replace with the raw **confusion matrix**, **AUC-ROC / Gini** (global ranking), **KS** (single-cutoff separation), **PR-AUC** (minority-rate baseline), and **cost per $1{,}000$ applicants**.
- **"How do we choose the right decision threshold $\tau^*$?"** Contrast blind $F_1$ (symmetric) with **cost-based optimization** minimizing $FN \cdot C_{FN} + FP \cdot C_{FP}$. Clarify sign conventions (*Approval* vs. *Risk-Flag* vs. *Fraud* framing), human-in-the-loop/OTP costs, and derive the calibrated Bayes break-even $p^* = C_{FP}/(C_{FN}+C_{FP})$.
- **"Compare class weighting, undersampling, SMOTE, and hybrid resampling—and explain calibration."** Start with **class weighting** (no data loss, no synthetic rows); note undersampling drops majority diversity and SMOTE can invent unrealistic points. Explain why *all* rebalancing inflates raw scores toward a $50/50$ prior, breaking **EL = PD × LGD × EAD** reserves unless recalibrated or used only as rank-order scores.
- **"What happens if you run SMOTE before splitting?"** Name both failure modes: (1) **cross-boundary synthetic leakage** (parent/child across train-test) and (2) a **corrupted $50/50$ test set** hiding real false alarms. Fix: stratified split first, then wrap preprocessing + resampling + model inside **`ImbPipeline`**.

## Common Traps to Avoid

- **Confusing overloaded terms:** Finance *Gini* ($2\text{AUC}-1$) $\neq$ CART impurity; ML *sensitivity* (Recall) $\neq$ quant sensitivity (Greeks/duration); *market liquidity* $\neq$ *systemic banking liquidity*; financial *margin* $\neq$ SVM margin; operational *liability* $\neq$ accounting debt.
- **Expecting AUC/KS to jump after `class_weight="balanced"`:** On linear models like Logistic Regression, balancing shifts the **intercept** and boosts recall at $\tau = 0.5$, while threshold-independent ranking metrics (**AUC/KS**) stay nearly flat.
- **Plugging raw balanced-model scores into $\text{EL} = \text{PD} \times \text{LGD} \times \text{EAD}$:** Uncalibrated scores can overstate reserves by $>10\times$ (e.g., $\text{₹}4{,}050$ vs. $\text{₹}360$ in the note).
- **Optimizing thresholds on the final test set or raw stock prices:** Tune $\tau^*$ on a separate validation set, and always adjust prices for stock splits before engineering return features.
