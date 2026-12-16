Building on the point-in-time data governance and feature pipelines established in Week 5, Week 6 develops the supervised learning discipline required for regulated financial deployment. Standard machine learning defaults—optimizing unweighted accuracy, deploying black-box architectures for marginal AUC gains, or resampling prior to data splitting—fail under institutional constraints where defaults are structurally rare, error costs are heavily asymmetric, and adverse decisions carry statutory explainability mandates.

# 6.1 Supervised Learning Foundations and Algorithm Selection in Finance

Effective financial modeling depends on three linked choices: formulating the prediction target to match the operational decision, engineering scale-invariant tabular features that respect market mechanics, and selecting an algorithm whose governance profile satisfies regulatory oversight.

## Supervised vs. Unsupervised Learning and Traditional Programming

Conventional enterprise banking software relies on deterministic `if / else if / else` control flows. Rigid rules suffice for compact statutory policies (such as minimum borrower age), but fail to capture high-dimensional, non-linear interactions across millions of transactions or behavioral variables in **credit risk** (the risk that a borrower fails to repay borrowed principal or interest on schedule). Supervised machine learning inverts this workflow by estimating a mapping $y \approx f(x)$ directly from historical inputs $x$ and observed outcomes $y$.

> [!abstract] Definition: Supervised Learning
> **Supervised learning** estimates a predictive mapping $f: x \mapsto \hat{y}$ from labelled historical observations $(x_i, y_i)$ by minimizing a loss function measuring discrepancy between predictions $\hat{y}_i$ and ground-truth labels $y_i$, enabling generalization to unseen observations.

Production financial models partition labelled data into training and test subsets (commonly $70/30$, $80/20$, or $75/25$), though non-stationary credit portfolios and time series often require chronological (out-of-time) splits rather than random shuffles to prevent future macroeconomic regimes from leaking into training. **Unsupervised learning** operates on unlabelled data to detect latent clusters, topics, or anomalies (e.g., segmenting transaction logs or clustering financial news). While unsupervised methods support exploratory surveillance, core revenue- and risk-bearing production models in credit, fraud, and asset forecasting are predominantly **supervised** because financial operations generate auditable ground-truth labels daily via loan repayments, confirmed fraud chargebacks, and realized prices.

Two domain terms require precision at the outset:
- **Default:** Unlike a software fallback parameter, **default** in finance denotes a borrower breaking a contractual repayment obligation—typically missing scheduled installments past a formal grace threshold (such as $60+$ or $90+$ days overdue).
- **ITRs (Income Tax Returns) & Underwriting:** **Underwriting** is the lender's formal vetting process prior to approving and funding a loan. In Indian retail lending, **ITRs**—official annual tax filings submitted to the tax authority—serve as third-party verification of income stability over consecutive years, particularly for applicants without corporate payslips.

> [!example] Example: Supervised Learning in Retail Credit Evaluation
> A bank holds historical records of past loan applicants, including each applicant's annual salary, existing debt obligations, three-year income tax return (ITR) filing history, income growth trend, and whether the borrower ultimately defaulted. Suppose a new applicant earns $\$50{,}000$ annually, carries zero existing debt, has filed ITRs for the past $3$ consecutive years, and exhibits consistent income growth. How does a supervised learning model evaluate this applicant?

**Solution:**
Because historical applicant features are paired with realized repayment outcomes (default vs. non-default), the task is a supervised learning problem. During training, the algorithm learns an empirical mapping from salary, debt load, ITR consistency, and income trajectory to default outcomes across thousands of historical borrowers. At underwriting, the trained model evaluates the new applicant's feature vector against this learned mapping and assigns a low predicted likelihood of default grounded in historically comparable cohorts. $\blacksquare$

## Regression vs. Classification

Once a problem is framed as supervised, the target specification determines whether it is modeled via **regression** or **classification**.

> [!abstract] Definition: Regression Problem
> A **regression problem** predicts a continuous numerical target $\hat{y} \in \mathbb{R}$, where Euclidean or absolute distance $|y - \hat{y}|$ directly measures economic error.

In finance, regression models forecast continuous monetary quantities such as next-month credit card spend, asset prices, or maximum qualifying loan amounts. Model performance is typically measured in currency units via **Mean Squared Error (MSE)** and **Mean Absolute Error (MAE)**:

$$
\text{MSE} = \frac{1}{N} \sum_{i=1}^{N} (y_i - \hat{y}_i)^2, \qquad \text{MAE} = \frac{1}{N} \sum_{i=1}^{N} |y_i - \hat{y}_i|
$$

where $N$ is the number of evaluated observations, $y_i$ is the realized financial value, and $\hat{y}_i$ is the model forecast. MAE weights each currency unit of residual error linearly, whereas MSE penalizes large tail misses (such as misestimating a high-net-worth exposure) quadratically.

> [!abstract] Definition: Classification Problem
> A **classification problem** assigns each observation to one of a finite set of discrete, mutually exclusive categories:
> - **Binary classification:** Two classes (e.g., default vs. no default, fraud vs. legitimate).
> - **Multi-class classification:** More than two classes (e.g., Low, Medium, and High credit risk tiers).

Binary classification dominates credit underwriting and fraud detection because operational actions are discrete (approve vs. decline, allow vs. block) and carry asymmetric monetary penalties evaluated via confusion matrices, ranking metrics, and cost functions (Section 6.2).

| Dimension | Regression | Classification |
| :--- | :--- | :--- |
| **Target Output ($\hat{y}$)** | Continuous numerical value along a scale | Discrete membership in a fixed set of categories |
| **Subtypes** | Univariate / multivariate continuous targets | Binary ($2$ classes) or Multi-class ($>2$ classes) |
| **Notion of Closeness** | Continuous distance $\|y - \hat{y}\|$ is directly meaningful | Correct vs. incorrect class assignment (with asymmetric error costs) |
| **Core Evaluation Metrics** | Mean Squared Error (MSE), Mean Absolute Error (MAE) | Confusion matrix, AUC-ROC, KS statistic, Precision, Recall, $F_1$, PR-AUC |
| **Typical Finance Use Cases** | Expected monthly card spend, stock price forecasting, qualifying loan value | Loan default (yes/no), transaction fraud (fraud/legitimate), credit risk tiers |

In banking pipelines, regression and classification frequently operate sequentially: a continuous prediction or probability estimate is converted into a discrete operational action via a business threshold.

> [!example] Example: Dual Framing of Credit Card Monthly Spending
> A retail bank wants to model how customers will use their credit cards over the coming month using historical transaction and account data. Compare how the exact same underlying spending behavior can be formulated as (a) a regression problem and (b) a binary classification problem, and explain the relationship between the two framings.

**Solution:**
1. **Regression framing:** Predicts next-month card spend as a continuous rupee value (e.g., $\text{₹}12{,}000$ or $\text{₹}45{,}000$) to set individualized **credit limits** (the maximum revolving balance a cardholder may carry) or aggregate expected portfolio transaction volume.
2. **Binary classification framing:** Defines a binary target $y \in \{0, 1\}$ indicating whether monthly spend exceeds a business threshold (e.g., $\text{₹}50{,}000$) to determine eligibility for premium card tiers or fee waivers.
3. **Structural relationship:** Classification discretizes an underlying continuous variable via a policy cutoff ($\text{₹}50{,}000$). Equivalently, **credit risk scorecards** (standardized underwriting models) estimate a continuous **Probability of Default (PD)**—the likelihood a borrower fails to repay within a fixed horizon—before applying a cutoff to trigger *Approve* or *Decline*. $\blacksquare$

## Domain-Specific Feature Engineering Realities in Finance

Unlike unstructured vision or language tasks, financial ML operates predominantly on **tabular data**, where roughly **$80\%$ of predictive edge ("alpha")** originates from domain-specific feature engineering rather than architecture search. (In statistics, $\alpha$ denotes significance or regularization; in finance, **alpha** denotes risk-adjusted excess return over a benchmark, or commercially viable predictive edge.) Raw financial tables exhibit two structural hazards that invalidate naive pipelines:

1. **Non-Stationarity and Corporate Actions:** Distributions of prices, rates, and default rates drift across macroeconomic regimes, requiring **point-in-time feature discipline** (never leaking post-event restatements backward) and **temporal validation splits**. Additionally, raw equity prices contain artificial discontinuities from **corporate actions** such as **stock splits**. Every share carries a **face value** (par value—the nominal legal accounting value set at share issuance, e.g., $\text{₹}10$, independent of market price). In a $1{:}k$ stock split, each share divides into $k$ shares and the face value and per-share price divide by $k$ to improve retail tradability without altering total economic wealth; comparing unadjusted prices across a split date falsely registers a price crash.
2. **High Market Noise and Exogenous Shocks:** Intraday trading (e.g., Indian equity hours $9{:}00\text{ AM}$–$3{:}15\text{ PM}$) reflects **exogenous shocks**—external events outside firm operations such as central bank **liquidity** operations, geopolitical events, or leadership exits. (Note the overloaded term **liquidity**: *market liquidity* is how rapidly an asset converts to cash without price impact, whereas *systemic banking liquidity* is the pool of surplus cash circulating among commercial banks; when the RBI absorbs excess banking liquidity, borrowing tightens and asset prices reprice.) Production market models therefore combine historical **OHLC** (Open, High, Low, Close) price bars with real-time news and sentiment filtering.

> [!example] Example: The Stock Split and Face Value Trap in Raw Price Features
> Suppose an analyst builds an equity return model using raw historical closing prices of State Bank of India (SBI) without adjusting for corporate actions. In $2020$, SBI's face value is $\text{₹}10$ and its stock trades at $\text{₹}2{,}000$, so an investor deploying $\text{₹}1{,}00{,}000$ acquires $50$ shares. In $2021$, the company executes a $1{:}5$ stock split, reducing the face value to $\text{₹}2$ (so each share splits into $5$ shares). By $2026$, the stock trades at $\text{₹}958$. A naive model comparing the $2020$ price ($\text{₹}2{,}000$) against the $2026$ price ($\text{₹}958$) concludes the investor suffered a steep loss. Determine the investor's actual economic outcome and explain the implication for feature engineering.

**Solution:**
Upon the $1{:}5$ split in $2021$, share count multiplies by $5$ while the per-share price divides by $5$, preserving initial portfolio value:

$$
\text{New Shares} = 50 \times 5 = 250 \text{ shares}, \qquad \text{Adjusted Split Price} = \frac{\text{₹}2{,}000}{5} = \text{₹}400
$$

At the $2026$ market price of $\text{₹}958$, the investor's realized portfolio value is:

$$
\text{Current Value} = 250 \times \text{₹}958 = \text{₹}2{,}39{,}500
$$

Relative to the $\text{₹}1{,}00{,}000$ principal, the investor earned $\text{₹}1{,}39{,}500$ ($+139.5\%$), reversing the naive model's conclusion. Financial feature pipelines must therefore compute split-adjusted prices and percentage returns rather than raw nominal prices. $\blacksquare$

Practitioners structure financial features around **four core pillars**. Because raw accounting magnitudes depend on firm size—e.g., comparing a $\text{₹}50{,}000\text{ Cr}$ ($1\text{ Crore} = 10^7$) leader against a $\text{₹}10{,}000\text{ Cr}$ peer by **market capitalization** (share price $\times$ total shares outstanding)—the second pillar relies on normalized ratios derived from the **balance sheet** (snapshot of assets and liabilities), **income statement** (revenues minus expenses over a period), and **cash flow statement** (actual cash inflows and outflows):
- **Liquidity ratios** (short-term bill-paying capacity): **Current Ratio** (current assets / current liabilities) and **Quick Ratio** (excluding illiquid inventory).
- **Solvency and leverage ratios** (long-term debt sustainability, where **leverage** denotes funding operations with debt, and **equity** denotes shareholders' net ownership $\text{Assets} - \text{Liabilities}$): **Debt-to-Equity Ratio** and **Interest Coverage Ratio** (operating earnings / interest expense).
- **Profitability and valuation ratios**: **Return on Equity (ROE)** (net profit / shareholders' equity); **Net Profit Margin** (net profit / revenue—distinguishing financial *margin* from an SVM boundary margin or trading collateral); **EBITDA Growth** (expansion in *Earnings Before Interest, Taxes, Depreciation, and Amortization*, a proxy for core operating cash profit); and **P/E Ratio** (share price / annual earnings per share).
- **Compliance and behavioral metrics**: **transaction velocity** (event frequency/volume in short rolling windows) and **AML (Anti-Money Laundering)** flags (patterns disguising illicit funds, such as structuring deposits below reporting thresholds).

| Feature Engineering Pillar | What It Captures | Representative Financial Features & Transformations |
| :--- | :--- | :--- |
| **1. Quantitative / Time-Series** | Mathematical transformations of market price and trading activity | Split-adjusted percentage returns, trading volume, directional movement (up, down, sideways), intraday price ranges, rolling vs. stationary indicators |
| **2. Fundamental & Accounting Ratios** | Scale-normalized financial health from balance sheets, income statements, and cash flows (e.g., comparing a $\text{₹}50{,}000\text{ Cr}$ leader against a $\text{₹}10{,}000\text{ Cr}$ peer in the gold-loan sector) | **Liquidity:** Current Ratio, Quick Ratio; **Solvency/Leverage:** Debt-to-Equity Ratio, Interest Coverage Ratio; **Profitability & Valuation:** Return on Equity (ROE), Net Profit Margin, EBITDA Growth, P/E Ratio |
| **3. Transactional & Behavioral / Alternative Data** | Customer activity, fraud/AML patterns, and external market sentiment | Transaction velocity and size patterns, anti-money laundering (AML) behavioral flags, financial media and social media (e.g., Twitter) sentiment scores |
| **4. Structural & Event Context** | Regime shifts and qualitative corporate catalysts | Management or leadership changes, central bank policy announcements, corporate actions |

In regulated lending, engineered features must also preserve **economic monotonicity** (e.g., more prior late payments should strictly increase predicted default risk rather than oscillating due to local overfitting) and exclude **prohibited variables** (race, religion, gender, caste) and **proxy variables** (granular geography or device price) that reconstruct protected bias. These constraints directly govern algorithm selection.

## Choosing the Right Algorithm in Finance

When two models exhibit comparable out-of-sample predictive power on the same credit dataset, banking governance—not marginal accuracy—determines which model deploys.

### Survey of Common Supervised Algorithm Families

Financial pipelines span three primary algorithm families across the complexity–interpretability frontier:

1. **Linear and Logistic Regression:** Linear regression models continuous targets; logistic regression models binary event log-odds. Explicit scalar coefficients enforce global monotonicity and direct attribution while fitting reliably on modest sample sizes.
2. **Tree-Based Methods:** Single decision trees, **Random Forests**, and **Gradient Boosting** (e.g., `HistGradientBoostingClassifier`, XGBoost) capture non-linear tabular interactions automatically without manual cross-terms, delivering higher lift on complex fraud or credit tables at the expense of direct transparency and guaranteed monotonicity without explicit constraints.
3. **Neural Networks:** Multi-layer architectures provide peak non-linear capacity but require very large datasets and sit at the opaque black-box extreme.

| Algorithm Family | Primary Tasks | Non-Linear Pattern Capacity | Data Volume Requirement | Inherent Interpretability | Typical Finance Trade-Off |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Linear / Logistic Regression** | Regression / Binary Classification | Low (linear additive structure) | Modest to large | **High** (direct feature coefficients) | Gold standard for regulated credit scorecards; may miss complex interactions |
| **Tree Ensembles (Random Forest, Gradient Boosting)** | Regression & Classification | **High** (non-linear interactions) | Moderate to large | **Moderate to Low** (requires post-hoc tools) | Strong accuracy on tabular fraud/credit data; harder to explain directly |
| **Neural Networks** | Complex Regression & Classification | **Very High** | **Very Large** | **Very Low** (opaque / black-box) | Rare in core regulated credit underwriting due to opacity and audit risk |

### Practical Selection Criteria Beyond Accuracy

Production selection evaluates five operational and governance criteria alongside predictive lift:
- **Interpretability:** Whether risk managers, auditors, and declined applicants can trace the exact drivers of a decision.
- **Training and Inference Speed:** Real-time fraud engines must score authorizations in milliseconds; architectures exceeding the latency SLA are disqualified.
- **Data Requirements:** High-capacity models overfit small credit portfolios with few hundred defaults, whereas logistic regression remains stable.
- **Maintainability:** Simpler models reduce operational **liability** (an unhedged institutional exposure when key personnel depart, distinct from an accounting balance-sheet debt) and simplify recalibration across economic cycles.
- **Model Governance and Auditability:** Formal **Model Risk Management (MRM)** requires documented data lineage, independent validation challenges, risk-committee sign-off, audit trails, and ongoing monitoring for **drift** (distribution shifts caused by inflation, policy changes, or new cohorts).

### Why Interpretability Matters Uniquely in Finance

Regulated finance imposes statutory and fiduciary constraints absent in consumer tech:
1. **Adverse Action Notices and Regulatory Compliance:** Banking rules (including RBI fair-practices and digital lending mandates in India, paralleling US ECOA/FCRA rules) require lenders to provide concrete **adverse action reasons** for credit declines or worse terms (e.g., *"high existing credit utilization"* or *"prior late repayments"*).
2. **Operational Actionability:** Fraud and AML investigators require explicit feature triggers to adjudicate alerts rapidly.
3. **Non-Discrimination, Fair Lending, and Proxy Audits:** Regulators audit automated models for **proxy discrimination**, where combinations of seemingly neutral features (e.g., pin code, city tier, device price) replicate bias against protected groups.
4. **Long-Term Commercial Sustainability:** Verifiable explainability underpins regulatory continuity and customer trust across modern AI and GenAI workflows.

> [!example] Example: Production Algorithm Selection for Bank Loan Approval
> You are an engineering manager at a regulated retail bank building an automated loan approval system. Two technical leads present competing prototypes evaluated on historical loan data:
> - **Option A:** A **Logistic Regression** model with slightly lower raw predictive accuracy.
> - **Option B:** A **Neural Network** model with higher raw predictive accuracy.
>
> Which model should the bank deploy into production, and why?

**Solution:**
The bank should deploy **Option A (Logistic Regression)**. Despite marginally higher raw accuracy, Option B is an opaque black box unable to trace individual feature contributions cleanly. Live retail lending requires: (1) **interpretability** to issue valid adverse-action reasons, (2) **regulatory compliance** with central bank oversight, (3) **non-discrimination compliance** proving absence of hidden proxy bias, and (4) **auditability** before internal risk committees and external auditors. Logistic regression satisfies all four requirements by architectural design. $\blacksquare$

### Bridging the Gap: Post-Hoc Explainability (SHAP)

Where non-linear lift is essential (e.g., fraud detection or challenger benchmarking), post-hoc attribution frameworks decompose individual predictions after training.

> [!abstract] Definition: SHAP (SHapley Additive exPlanations)
> **SHAP** is a post-hoc explainability framework that estimates each feature's marginal contribution to an individual prediction from a complex model (such as gradient boosting), decomposing case-level outputs into additive feature attributions.

> [!warning] Complement, Not Complete Substitute
> Post-hoc tools like SHAP complement—but do not wholly replace—inherently interpretable models. In core regulated credit underwriting, risk committees and regulators still frequently require architectures like logistic regression whose decision logic is transparent by design rather than approximated post-hoc.

Having established problem framing, tabular feature discipline, and governance-aligned model selection, we next address how to evaluate classifiers under severe class skew and translate scores into rupee-optimal decisions.

---

# 6.2 Classification Model Evaluation and Business Trade-Offs

Evaluating financial classifiers with generic accuracy obscures total failure on rare defaults or fraud, and selecting thresholds without explicit error costs misprices risk.

## The Accuracy Paradox on Imbalanced Financial Data

> [!example] Example: The $95\%$-Accurate Useless Credit Model
> A loan dataset contains $5\%$ actual defaulters and $95\%$ non-defaulters. Evaluate the accuracy and real business value of a trivial classifier that ignores all borrower features and predicts **"No Default"** for every single applicant.

**Solution:**
Predicting "No Default" for all applicants correctly classifies every non-defaulter and misses every defaulter:

$$
\text{Accuracy} = \frac{\text{Correct Predictions}}{\text{Total Predictions}} = 0.95 \; (95\%)
$$

Despite $95\%$ accuracy, the model captures $0\%$ of defaults, extracts zero credit signal, and exposes the lender to $100\%$ of principal losses, delivering zero business value. Plain accuracy is structurally misleading under class imbalance because majority-class counts dominate the numerator. $\blacksquare$

## The Confusion Matrix Foundation

Evaluation must separate error *types* rather than counting aggregate errors. At a fixed decision threshold $\tau$, predictions partition into a $2 \times 2$ **confusion matrix**:

> [!abstract] Definition: Confusion Matrix
> For a binary classifier at threshold $\tau$, the **confusion matrix** records:
> - **True Positives ($TP$):** Actual positives correctly predicted positive (caught defaults or frauds).
> - **True Negatives ($TN$):** Actual negatives correctly predicted negative (approved creditworthy borrowers or legitimate payments).
> - **False Positives ($FP$):** Actual negatives wrongly predicted positive (false alarms—blocking legitimate swipes or flagging good borrowers).
> - **False Negatives ($FN$):** Actual positives wrongly predicted negative (missed events—approving defaulters or passing fraud).

| | **Predicted Positive ($\hat{y} = 1$)** | **Predicted Negative ($\hat{y} = 0$)** |
| :--- | :---: | :---: |
| **Actual Positive ($y = 1$)** | True Positive ($TP$) | False Negative ($FN$) |
| **Actual Negative ($y = 0$)** | False Positive ($FP$) | True Negative ($TN$) |

The four core rates derived from these counts are:

$$
\text{Accuracy} = \frac{TP + TN}{TP + TN + FP + FN}, \qquad \text{TPR (Recall)} = \frac{TP}{TP + FN}, \qquad \text{FPR} = \frac{FP}{FP + TN}, \qquad \text{Precision} = \frac{TP}{TP + FP}
$$

Operationally:
- **True Positive Rate ($\text{TPR}$, Recall):** Fraction of actual adverse events intercepted. (Note: **sensitivity** is a common ML synonym for $\text{TPR}$, whereas in quantitative finance *sensitivity* denotes portfolio value change per unit factor shock, such as duration or option Greeks; risk teams prefer *Recall* or *TPR*.)
- **False Positive Rate ($\text{FPR}$):** Fraction of genuine negatives wrongly disrupted, driving customer friction and lost volume.
- **Precision:** Fraction of positive alerts that are genuinely adverse, governing investigator workload efficiency.

> [!note] Always Inspect the Confusion Matrix Directly
> Summary metrics should never substitute for inspecting the raw confusion matrix at the live operating threshold $\tau$, which exposes the exact trade-off between $FP$ and $FN$.

## Threshold-Independent Discrimination Metrics: AUC-ROC, Credit-Risk Gini, and KS Statistic

Before locking in a production cutoff $\tau$, risk teams compare candidate models on threshold-independent **discriminative power**—how cleanly risky observations rank above safe ones across all score levels.

### The ROC Curve, AUC-ROC, and Credit-Risk Gini

> [!abstract] Definition: ROC Curve and AUC-ROC
> The **Receiver Operating Characteristic (ROC) curve** plots $\text{TPR}$ against $\text{FPR}$ across all thresholds $\tau$. The **Area Under the ROC Curve ($\text{AUC-ROC}$)** compresses this curve into a scalar in $[0, 1]$ equal to the probability that a randomly drawn positive observation scores strictly higher than a randomly drawn negative observation:
> - $\text{AUC} = 0.5$: random guessing.
> - $\text{AUC} = 1.0$: perfect class separation.

In credit risk, AUC-ROC is routinely rescaled into the **Credit-Risk Gini Coefficient** (Somers' $D$ / Accuracy Ratio):

$$
\text{Gini} = 2 \cdot \text{AUC} - 1
$$

This maps $\text{AUC} \in [0.5, 1.0]$ linearly onto $\text{Gini} \in [0, 1]$ (e.g., $\text{AUC} = 0.80 \implies \text{Gini} = 0.60$).

> [!warning] Overloaded Term Alert: Credit-Risk Gini vs. Decision-Tree Gini Impurity
> Do **not** confuse the credit-risk **Gini coefficient** ($2\,\text{AUC} - 1$) with CART **Gini impurity** ($1 - \sum_k p_k^2$) or the macroeconomic Gini index of income inequality. In credit scoring, higher Gini indicates stronger risk ranking (retail unsecured scorecards commonly target $\text{Gini} \ge 0.40\text{–}0.60$, i.e., $\text{AUC} \ge 0.70\text{–}0.80$).

### The Kolmogorov–Smirnov (KS) Statistic

While AUC-ROC averages performance across all cutoffs, credit risk pairs it with the **Kolmogorov–Smirnov (KS) statistic** to measure separation at the model's single sharpest cutoff point.

> [!abstract] Definition: Kolmogorov-Smirnov (KS) Statistic
> The **KS statistic** is the maximum vertical distance between the cumulative score distributions of positive (bad/default) and negative (good/non-default) observations across all score thresholds $\tau$:
> $$
> KS = \max_{\tau} \left| F_{\text{bad}}(\tau) - F_{\text{good}}(\tau) \right| = \max_{\tau} \bigl( TPR(\tau) - FPR(\tau) \bigr)
> $$
> In credit scoring, KS is commonly scaled to $0\text{–}100$: $KS_{100} = 100 \times \max_{\tau}(TPR(\tau) - FPR(\tau))$.

Sorting applicants from highest to lowest predicted risk and sweeping $\tau$ downward, $TPR(\tau)$ tracks the cumulative fraction of defaulters captured while $FPR(\tau)$ tracks the cumulative fraction of non-defaulters swept into the high-risk zone. For example, capturing $72\%$ of defaulters ($TPR = 0.72$) while sweeping in $24\%$ of good borrowers ($FPR = 0.24$) yields a separation of $0.48$ ($KS_{100} = 48$). Random scoring yields $KS \approx 0$; perfect separation yields $KS = 1$ ($KS_{100} = 100$). KS remains a standard regulatory benchmark because it directly quantifies peak separation at a single underwriting cutoff.

### Complementarity of AUC-ROC, Gini, KS, and PR-AUC

Under severe class imbalance (e.g., $4.3\%$ defaults or $0.2\%$ fraud), $\text{FPR} = FP/(FP + TN)$ divides false positives by a massive $TN$ pool, allowing AUC-ROC to appear optimistic even when top risk deciles contain many false alarms. Pairing ROC/Gini and KS with **PR-AUC (Average Precision)** closes this blind spot: PR-AUC's no-skill baseline equals the **minority prevalence** itself (e.g., $0.043$ on a $4.3\%$-default book, rather than $0.50$), directly reflecting precision retention as recall rises.

| Metric | What It Measures | Scope | Primary Role in Financial Modeling |
| :--- | :--- | :--- | :--- |
| **AUC-ROC / Gini ($2\text{AUC}-1$)** | Global ability to rank positive cases above negative cases | Across **all** thresholds | Comparing candidate models during development before fixing a cutoff |
| **KS Statistic** | Maximum separation between good and bad cumulative score distributions | At the **single peak** operating threshold | Gauging peak separation directly relevant to setting a loan approval cutoff |
| **PR-AUC (Average Precision)** | Area under the Precision–Recall curve (benchmarked against the base minority rate) | Across **all** thresholds (minority-focused) | Highlighting minority-class detection quality under severe class imbalance |
| **Confusion Matrix** | Exact counts of $TP, TN, FP, FN$ | At the **production** threshold $\tau^*$ | Revealing exact error mix and computing expected business cost |

## Precision, Recall, and the $F_1$ Score

Deploying a model requires choosing a concrete cutoff $\tau$, where performance is governed by **Precision**, **Recall**, and **$F_1$**.

> [!abstract] Definition: Precision, Recall, and $F_1$ Score
> At a fixed threshold $\tau$:
> $$
> \text{Precision} = \frac{TP}{TP + FP}, \qquad \text{Recall} = \frac{TP}{TP + FN}, \qquad F_1 = \frac{2 \cdot \text{Precision} \cdot \text{Recall}}{\text{Precision} + \text{Recall}}
> $$

Operationally, **Precision** measures alert trustworthiness (controlling investigator workload and false-decline friction), while **Recall** measures adverse-event coverage (prevented monetary losses). The **$F_1$ score** uses the harmonic mean so extreme weakness in either component cannot be masked (e.g., $98\%$ recall with $4\%$ precision averages arithmetically to $51\%$ but yields $F_1 = 7.7\%$).

### The Inherent Precision–Recall Trade-Off

Sliding the threshold $\tau$ creates an unavoidable inverse movement:
- **Lowering $\tau$** flags more cases: **Recall increases**, while sweeping in more negatives causes **Precision to decrease**.
- **Raising $\tau$** flags only extreme scores: **Precision increases**, while more true positives fall below the cutoff so **Recall decreases**.

Because $F_1$ weights $FP$ and $FN$ errors symmetrically, blind $F_1$ optimization is inappropriate in finance.

## Asymmetric Error Costs and Cost-Based Threshold Selection

Threshold selection is a joint business decision uniting data science, risk, compliance, and product leadership around asymmetric unit economics:
- **Missed default ($FN$ under risk-flagging):** The lender disburses full **principal** upfront and loses unrecovered principal plus **collections/recovery costs**, typically wiping out the net interest margin of $10$–$20$ performing loans.
- **Wrongly flagged good borrower ($FP$ under risk-flagging):** Sacrifices thin **interest margin / fee profit**, incurs manual review overhead, or causes **customer churn / friction**.

Sign conventions depend critically on which event is labelled $y = 1$:
- **Payment Fraud (Positive = Fraud):** $FN$ incurs direct fraud loss; $FP$ causes customer friction/churn—often cheap to resolve via an automated **OTP** (One-Time Password) or verification call—pushing thresholds lower toward higher recall.
- **Credit Underwriting — *Approval* Framing (Positive = Approve):** $FP$ approves a defaulter (large principal loss); $FN$ rejects a good borrower (lost margin), pushing toward higher precision on approvals.
- **Credit Default Flagging — *Risk-Flag* Framing (Positive = Flag Default/High Risk):** $FN$ misses a defaulter (large loss); $FP$ triggers manual review or lost margin, pushing toward lower thresholds and higher recall on defaults.

> [!note] Human-in-the-Loop in Financial Services
> Production lending and fraud pipelines routinely route flagged cases ($TP$ and $FP$) to human underwriters or verification vendors for income/employer checks. This creates an explicit per-alert manual review cost $C_{FP}$ weighed against catastrophic default losses $C_{FN}$.

### Cost-Based Threshold Selection

> [!theorem] Cost-Based Threshold Optimization
> Let $C_{FN}$ and $C_{FP}$ be the average monetary costs of a single false negative and false positive, respectively. For threshold $\tau$ with error counts $FN(\tau)$ and $FP(\tau)$, total expected error cost is:
> $$
> \text{Total Cost}(\tau) = FN(\tau) \cdot C_{FN} + FP(\tau) \cdot C_{FP}
> $$
> The optimal operating threshold $\tau^*$ solves:
> $$
> \tau^* = \arg\min_{\tau} \bigl[ FN(\tau) \cdot C_{FN} + FP(\tau) \cdot C_{FP} \bigr]
> $$

Sweeping $\tau$ traces a U-shaped monetary cost curve whose minimum identifies $\tau^*$ while forcing departments to align on explicit values for $C_{FN}$ and $C_{FP}$.

> [!example] Example: Cost-Based Threshold Thinking in Fraud and Credit Default
> Compare two financial classification deployments where the positive class ($y = 1$) represents the adverse event (fraud or default):
> 1. **Payment Fraud:** Each missed fraud case ($FN$) costs the bank an average of $\text{₹}8{,}000$ in direct loss, while each false fraud alert ($FP$) costs roughly $\text{₹}50$ in customer service overhead and mild friction.
> 2. **Credit Default with Manual Review:** Each missed default ($FN$) costs the bank $\$10{,}000$ in credit loss, while each false positive ($FP$) triggers a human-in-the-loop manual review by associates or vendors costing $\$150$.
>
> In both scenarios, explain the cost asymmetry and how the model's classification threshold $\tau$ should be adjusted relative to a neutral threshold.

**Solution:**
The cost asymmetry ratios are $C_{FN} / C_{FP} = \text{₹}8{,}000 / \text{₹}50 = 160{:}1$ for payment fraud and $\$10{,}000 / \$150 \approx 66.7{:}1$ for credit default. Because missing a positive case ($FN$) is vastly costlier than raising a false alarm ($FP$), the institution should **lower the flagging threshold $\tau$** relative to a neutral $0.5$ cutoff to raise recall on adverse events while tolerating a controlled volume of cheaper verifications or manual reviews, locating the exact minimum of $\text{Total Cost}(\tau) = FN(\tau) \cdot C_{FN} + FP(\tau) \cdot C_{FP}$. $\blacksquare$

While cost-based thresholding solves the decision boundary given model rankings, severe class imbalance also distorts training dynamics, data splitting, and **probability calibration**—addressed in Section 6.3.

---

# 6.3 Class Imbalance in Finance and Resampling Strategies

Class imbalance in finance is not a sampling artifact; it is an endogenous consequence of underwriting filters and fraud controls that distorts optimization, evaluation, and probability calibration unless handled without leakage.

## Why Class Imbalance Is a Structural Reality of Finance

- **Credit Risk:** Pre-disbursement **origination** (eligibility checks, bureau screening, and underwriting) filters out the riskiest applicants upfront. Because repayment labels are observed only on the **funded portfolio**, defaults naturally constitute **$2\%$–$5\%$** of booked loans. Operationally, default is measured via **DPD (Days Past Due)**—calendar days an installment is overdue—typically defined at **$60+$ DPD** (for short-term credit like BNPL) or **$90+$ DPD** (the Basel/RBI regulatory standard for non-performing loans).
- **Payment Fraud:** Active security controls keep fraud **$<1\%$** (often $<0.5\%$) of volume to preserve merchant and consumer trust in payment rails.

| Financial Domain | Minority Event ($y = 1$) | Typical Incidence Rate | Structural Cause |
| :--- | :--- | :--- | :--- |
| **Credit Default Prediction** | Borrower defaults (e.g., 60+ or 90+ DPD) | $\sim 2\%$–$5\%$ | Pre-origination underwriting filters out highest-risk applicants |
| **Payment / Transaction Fraud** | Fraudulent transaction | $< 1\%$ | Payment security controls actively suppress fraud to preserve trust |
| **Insurance Claims Fraud** | Fraudulent insurance claim (fabricated or inflated loss) | Very low ($< 1\%$–few $\%$) | Most policyholders file legitimate claims; claims controls deter abuse |
| **Customer Churn Prediction** | Customer closes account / moves balance to a rival | Meaningful minority | Vast majority of active customers remain retained in any single period |

## How Imbalance Disrupts Model Training and Data Splitting

### Training-Time Majority-Class Bias

Standard loss functions weight all rows equally. When $96\%$–$99\%$ of rows are negative, unweighted gradient or cross-entropy minimization achieves low aggregate loss by fitting the majority class while allocating insufficient capacity to rare minority patterns.

### The Random-Split Pitfall and Stratified Splitting

Unstratified random splits on rare-event datasets introduce sampling variance that alters minority prevalence between training and test partitions, destabilizing precision, recall, KS, and cost estimates.

> [!abstract] Definition: Stratified Splitting
> **Stratified splitting** partitions a dataset into training and test subsets (or cross-validation folds) while preserving the exact empirical class proportions of the full dataset in every partition.

Stratified splitting (`train_test_split(..., stratify=y)` and `StratifiedKFold`) is mandatory baseline practice, paired with temporal out-of-time validation across newer cohorts prior to production launch.

## Two Complementary Categories of Remedies

Practitioners combine two complementary levers:
1. **Data-Level Techniques:** Modify training-set class proportions prior to fitting via **random undersampling**, **SMOTE**, or **hybrid resampling**.
2. **Model-Level and Evaluation-Level Techniques:** Keep observed training data intact while reweighting loss penalties (**class weighting**), optimizing the decision boundary (**cost-based thresholding**), and evaluating with **imbalance-robust metrics** (AUC-ROC, Gini, KS, PR-AUC).

## Concrete Techniques: Undersampling, SMOTE, Hybrid Resampling, and Class Weighting

### Random Undersampling

**Random undersampling** retains $100\%$ of minority-class rows and randomly discards majority-class rows in the training set.

> [!example] Example: Undersampling a Transaction Fraud Training Set
> Suppose a training set contains $10{,}000$ legitimate transactions and $100$ fraudulent transactions (a $100{:}1$ imbalance). How does random undersampling rebalance this training set, and what trade-off does it introduce?

**Solution:**
Random undersampling keeps all $100$ fraudulent transactions and randomly samples a subset of legitimate transactions—e.g., $500$ legitimate rows—producing a $5{:}1$ training set of $600$ rows. Training accelerates and minority gradient signal increases, but discarding $9{,}500$ ($95\%$) of legitimate behavioral diversity risks misclassifying normal legitimate patterns upon deployment, inflating false positives. $\blacksquare$

### SMOTE (Synthetic Minority Oversampling Technique)

> [!abstract] Definition: SMOTE (Synthetic Minority Oversampling Technique)
> **SMOTE** addresses class imbalance without discarding majority records by generating synthetic minority observations in the training set via linear interpolation between neighboring minority-class points in feature space (rather than exact row duplication).

SMOTE preserves all original data while expanding minority density, but linear interpolation across noisy boundaries or mixed discrete/categorical credit features can synthesize implausible borrower profiles.

### Hybrid Resampling

On massive, severely skewed datasets, **hybrid resampling** combines moderate majority undersampling with moderate SMOTE oversampling to balance training speed, majority diversity, and synthetic bloat.

### Class Weighting (Model-Level Alternative)

**Class weighting** (e.g., `class_weight="balanced"`, scaling class loss weights inversely proportional to class frequency) modifies the training objective without altering data rows—avoiding both lost majority diversity and synthetic artifacts. Risk modelers routinely test class weighting as the primary baseline before resampling.

| Technique | Level | Mechanism | Key Advantages | Key Risks / Trade-Offs | When to Prefer |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Random Undersampling** | Data-level | Randomly discards majority-class rows in training data | Faster training; forces strong minority attention | Discards genuine majority-class diversity $\to$ higher false positives in production | When majority-class data is truly massive and abundant |
| **SMOTE** | Data-level | Interpolates new synthetic minority points between neighboring minority rows | Retains $100\%$ of original majority and minority observations | Synthetic rows are not real observed events; can generate unrealistic cases if misused | Modest overall datasets where discarding majority records is costly |
| **Hybrid (Undersampling + SMOTE)** | Data-level | Moderately trims majority excess and moderately oversamples minority | Balances training speed, diversity retention, and synthetic volume | Requires tuning two resampling ratios | Very large, heavily imbalanced datasets |
| **Class Weighting** | Model-level | Increases training loss penalty for minority-class errors | Zero data loss; zero synthetic artifacts; effortless to implement | Alters predicted probability calibration (scores must not be read as raw true PDs without recalibration) | **Recommended first approach** before trying data-level resampling |

### Why Resampling and Class Weighting Distort Probability Calibration

All three rebalancing approaches—undersampling, SMOTE, and `class_weight="balanced"`—break **probability calibration** (the property that among borrowers assigned $\hat{p} = 0.05$, approximately $5\%$ actually default). Rebalancing a $4\%$ default dataset shifts the effective training prior toward $50\%$, shifting predicted log-odds upward via Bayes' rule so a $4\%$ borrower may receive a raw score near $0.45$–$0.50$.

While rank-order preservation suffices for simple cutoff screening, banking requires calibrated PDs for two core calculations:
1. **Risk-Based Loan Pricing:** Mapping true expected default risk to interest rates.
2. **Expected Loss (EL) and Accounting Provisions / Reserves:** Under Basel capital rules and IFRS 9 accounting, banks must set aside **provisions** (**reserves**—earnings charged against profit to absorb anticipated defaults) equal to:

$$
\text{Expected Loss (EL)} = \text{PD} \times \text{LGD} \times \text{EAD}
$$

where **PD** is calibrated Probability of Default, **LGD** (*Loss Given Default*) is the unrecovered fraction upon default, and **EAD** (*Exposure at Default*) is the outstanding balance at default. If $\text{EAD} = \text{₹}10{,}000$, $\text{LGD} = 0.90$, and true $\text{PD} = 0.04$, true $\text{EL} = \text{₹}360$; plugging in an uncalibrated $0.45$ score inflates $\text{EL}$ to $\text{₹}4{,}050$ ($>11\times$ error). Rebalanced models must therefore be used strictly as **rank-order scores** (with thresholds tuned on the untouched real distribution) or recalibrated post-hoc (via Bayes prior-odds adjustment, Platt scaling, or isotonic regression) prior to pricing or provisioning.

## The Golden Rule Against Resampling Data Leakage

> [!warning] Critical Rule: Never Resample Before Splitting (Zero Data Leakage)
> Resampling (**SMOTE** or **undersampling**)—alongside all data-dependent preprocessing (imputation, scaling)—must be fitted and applied **strictly to the training set, strictly AFTER the train-test split**, and **NEVER to the test set**.

Applying SMOTE before splitting causes two simultaneous failures:
1. **Cross-Boundary Information Leakage:** Interpolated synthetic minority points sit adjacent to their real parent rows; splitting afterward places near-twins across the train-test boundary, allowing flexible classifiers to memorize test-set neighborhoods.
2. **Corrupted Test Distribution:** Evaluating on a synthetically balanced $50/50$ test set destroys real-world rarity ($2\%$–$5\%$ default or $<1\%$ fraud), inflating precision and masking production false-alarm volume.

Wrapping preprocessing, resampling, and estimation inside `imblearn.pipeline.Pipeline` (`ImbPipeline`) guarantees by construction that samplers execute solely inside `.fit()` on training folds and are bypassed during `.predict_proba(X_test)`.

---

# 6.4 Experiential Learning: Predicting Early Default on Imbalanced BNPL Data (QuickPay Lab)

This section synthesizes the end-to-end lab (`Week6_ELC_Starter.ipynb`, `data_dictionary.md`, `requirements.txt`, `bnpl_loans.csv`), applying Sections 6.1–6.3 to Buy Now, Pay Later (BNPL) early-default modeling.

## Lab Scenario, BNPL Unit Economics, and Business Constraints

**QuickPay** is a mobile **Buy Now, Pay Later (BNPL)** lender splitting consumer purchases into $3$, $6$, $9$, or $12$ monthly installments. On **Day $0$ (disbursement)**, QuickPay pays the merchant upfront. Revenue comes primarily from thin **Merchant Discount Rates (MDR)** ($\sim 2\%$–$6\%$ merchant fees), supplemented by modest consumer fees or late charges. Consequently, **early default** (**first-payment default**—here $60+$ DPD within $90$ days of disbursement, `default_90d == 1`, occurring in $\approx 1$ in $23$ loans or $\approx 4.35\%$) leaves nearly the entire disbursed principal unpaid net of partial **recoveries**.

QuickPay's external cost parameters are:
- **Missed default ($FN$):** $C_{FN} = \text{₹}9{,}000$ net credit loss after recoveries.
- **Wrongly flagged good customer ($FP$):** $C_{FP} = \text{₹}600$ forgone margin.
- **Asymmetry ratio:** $C_{FN} / C_{FP} = 15{:}1$ (one default erases the profit of $15$ good loans).

Auditing an intern's $95.7\%$-accuracy baseline, the lab addresses four deliverables: (1) diagnose accuracy failure and select aligned metrics, (2) evaluate class weighting, SMOTE, and undersampling leak-free on an untouched test set, (3) demonstrate pre-split SMOTE leakage empirically, and (4) deliver a $150$–$250$ word executive recommendation respecting statutory adverse-action explainability.

**Environment (`requirements.txt`):** Python $3.9+$, `scikit-learn>=1.2`, `imbalanced-learn>=0.10`, `pandas>=2.0`, `numpy>=1.24`, `matplotlib>=3.7`, with `RANDOM_STATE = 42`.

## Dataset Schema and Data Quality Nuances

`bnpl_loans.csv` contains $12{,}000$ synthetic BNPL loans with zero customer **PII** (Personally Identifiable Information):
- **Loan terms (`loan_amount`, `tenure_months`):** Disbursed principal and contractual term ($3$–$12$ months).
- **Capacity & employment (`monthly_income`, `employment_type`, `age`):** Income is missing for $\approx 2.7\%$ of rows, concentrated among `Gig Worker` applicants lacking formal payslips; median imputation must be fitted strictly on `X_train`.
- **On-us history (`prior_loans_repaid`, `prior_late_payments`):** Internal QuickPay repayment record.
- **Utilization & engagement (`credit_limit_utilisation_pct`, `account_age_months`, `app_sessions_30d`):** **Credit utilization** (drawn balance / approved credit limit) signals cash-flow strain; account seasoning and app opens distinguish established users from thin-file or hit-and-run risks.
- **Geography & device (`city_tier`, `device_type`):** Indian urban tiers ($1$–$3$) and device OS (`Android`, `iOS`, `Other`), requiring fairness scrutiny for proxy bias.

| Column | Type | Role | Description & Intentional Nuances |
| :--- | :--- | :--- | :--- |
| `customer_id` | string | Identifier | Unique loan/customer ID (e.g., `BNPL000001`). **Excluded** from modeling features. |
| `age` | integer | Numerical (`NUM_COLS`) | Applicant age in years ($21$–$60$). |
| `monthly_income` | float | Numerical (`NUM_COLS`) | Self-reported monthly income in rupees. **Intentional challenge:** $\approx 2.7\%$ missing values (more frequent for `Gig Worker` applicants); must be imputed strictly from training data. |
| `loan_amount` | float | Numerical (`NUM_COLS`) | Disbursed loan principal in rupees ($\text{₹}3{,}000$–$\text{₹}60{,}000$). |
| `tenure_months` | integer | Numerical (`NUM_COLS`) | Loan term: $3$, $6$, $9$, or $12$ months. |
| `prior_loans_repaid` | integer | Numerical (`NUM_COLS`) | Count of earlier QuickPay loans fully repaid ($0$–$8$). |
| `prior_late_payments` | integer | Numerical (`NUM_COLS`) | Count of late payments on prior QuickPay loans ($0$–$5$). |
| `app_sessions_30d` | integer | Numerical (`NUM_COLS`) | App opens in the prior $30$ days. |
| `account_age_months` | integer | Numerical (`NUM_COLS`) | Months since initial registration ($1$–$180$). |
| `credit_limit_utilisation_pct` | float | Numerical (`NUM_COLS`) | Percentage of current BNPL credit limit utilized ($0$–$100$). |
| `city_tier` | integer | Numerical (`NUM_COLS`) | City tier classification from $1$ (largest metros) to $3$. |
| `employment_type` | string | Categorical (`CAT_COLS`) | `Salaried`, `Self-Employed`, or `Gig Worker`. |
| `device_type` | string | Categorical (`CAT_COLS`) | `Android`, `iOS`, or `Other`. |
| `default_90d` | integer ($0/1$) | **Target (`TARGET`)** | $1$ if loan went $60+$ days past due within $90$ days of disbursement; $0$ otherwise ($\approx 4.3\%$ positive rate). |

## Starter Pipeline Architecture and Evaluation Utilities

```python
def ks_stat(y_true, scores):
    """KS statistic (0-100): max gap between cumulative score distributions."""
    fpr, tpr, _ = roc_curve(y_true, scores)
    return 100 * np.max(tpr - fpr)

def evaluate(name, y_true, scores, threshold=0.5):
    """Compute a unified dictionary of imbalance-aware and threshold-specific metrics."""
    pred = (scores >= threshold).astype(int)
    return {
        "model": name,
        "accuracy": accuracy_score(y_true, pred),
        "AUC": roc_auc_score(y_true, scores),
        "KS": ks_stat(y_true, scores),
        "PR-AUC": average_precision_score(y_true, scores),
        "precision": precision_score(y_true, pred, zero_division=0),
        "recall": recall_score(y_true, pred),
        "flagged %": 100 * pred.mean(),
    }

def make_prep():
    """Leak-free preprocessing fitted on training data only inside a Pipeline."""
    num = Pipeline([
        ("impute", SimpleImputer(strategy="median")),
        ("scale", StandardScaler()),
    ])
    return ColumnTransformer([
        ("num", num, NUM_COLS),
        ("cat", OneHotEncoder(handle_unknown="ignore", sparse_output=False), CAT_COLS),
    ])
```

`make_prep()` confines median imputation and standardization to training folds, while `ImbPipeline` (`[("prep", make_prep()), ("sampler", ...), ("clf", ...)]`) ensures resampling runs exclusively inside `.fit()`.

## Step-by-Step Lab Workflow and Analytical Takeaways

### Step 1: Stratified Split and Locking the Test Set

```python
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, stratify=y, random_state=RANDOM_STATE
)
```

- **Analytical Takeaway (Question 1):** Stratifying preserves the $\sim 4.3\%$ default prevalence identically across train ($9{,}000$ rows) and locked test ($3{,}000$ rows). Unstratified random splitting on rare events introduces sampling variance that skews test default counts, destabilizing precision, recall, and cost estimates.

### Step 2: Auditing the Intern's Baseline Model

Fitting `Pipeline([("prep", make_prep()), ("clf", LogisticRegression(max_iter=2000))])` on `X_train, y_train` and scoring `X_test` at threshold $0.5$:
- **Analytical Takeaway (Question 2):** At a $\approx 4.35\%$ default rate, a trivial "predict $0$ everywhere" model achieves $1 - 0.0435 \approx 95.65\%$ ($\approx 95.7\%$) accuracy with $0\%$ recall. At $\tau = 0.5$, the unweighted baseline flags very few loans, achieving $\sim 95.7\%$ accuracy by missing nearly all defaults—rendering it operationally useless despite non-trivial underlying AUC/KS.

### Step 3: Choosing Business-Aligned Evaluation Metrics

- **Analytical Takeaway (Question 3):** Rely on **AUC-ROC / Gini** (global ranking), **KS** (peak score separation), **PR-AUC** (benchmarked against the $\sim 0.043$ random baseline), and threshold-specific **Recall, Precision, and Expected Cost per $1{,}000$ applicants** tied to $C_{FN} = \text{₹}9{,}000$ and $C_{FP} = \text{₹}600$. Discard **plain accuracy**, which rewards ignoring rare defaults.

### Step 4: Comparing Imbalance Remedies on an Untouched Test Set

Comparing four logistic regression variants via `ImbPipeline` at $\tau = 0.5$:
1. **Baseline LR:** `LogisticRegression(max_iter=2000)`.
2. **Class Weighting:** `LogisticRegression(max_iter=2000, class_weight="balanced")`.
3. **SMOTE:** `ImbPipeline([("prep", make_prep()), ("smote", SMOTE(random_state=42)), ("clf", LogisticRegression(max_iter=2000))])`.
4. **Random Undersampling:** `ImbPipeline([("prep", make_prep()), ("under", RandomUnderSampler(random_state=42)), ("clf", LogisticRegression(max_iter=2000))])`.

- **Analytical Takeaway (Question 4):** At $\tau = 0.5$, recall and `% flagged` jump sharply while precision drops under all three remedies, yet **AUC-ROC and KS remain nearly invariant**. For a linear classifier, balancing class priors primarily shifts the logistic **intercept** upward toward a $50/50$ prior without substantially altering the relative feature-weight ratios that determine rank order. Consequently, threshold-independent ranking metrics barely move, while $\tau = 0.5$ intercepts far more scores.

### Step 5: Deliberate Data-Leakage Experiment (SMOTE Before Split)

Comparing two `HistGradientBoostingClassifier(random_state=42)` pipelines:
- **Leaky:** Fit `make_prep()` and `SMOTE(random_state=42)` on full `X, y` *before* the $75/25$ split, then train and score on the resampled test set.
- **Correct:** `ImbPipeline([("prep", make_prep()), ("smote", SMOTE(random_state=42)), ("clf", HistGradientBoostingClassifier(random_state=42))])` fit on `X_train, y_train` and scored on untouched `X_test, y_test`.

- **Analytical Takeaway (Question 5):** The leaky pipeline produces artificially inflated AUC, KS, precision, and recall due to (1) **cross-split synthetic leakage** (parent defaulters and interpolated synthetic children straddle the train-test boundary, letting the tree ensemble memorize test neighborhoods, alongside leaked scaling/imputation statistics) and (2) an **artificially $50/50$ test distribution** masking false positives. Only the `ImbPipeline` score on untouched `X_test` is valid.

### Step 6: Model Selection via Stratified Cross-Validation and Explainability

Comparing `class_weight="balanced"` Logistic Regression and `HistGradientBoostingClassifier` strictly on `X_train, y_train`:

```python
cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=RANDOM_STATE)
cv_auc = cross_val_score(pipe, X_train, y_train, cv=cv, scoring="roc_auc")
```

- **Analytical Takeaway (Question 6):** Selection balances mean CV AUC, fold-to-fold standard deviation (stability), and **explainability**. Inspecting standardized logistic coefficients via `get_feature_names_out()` verifies economic plausibility (positive weights increasing default risk on `prior_late_payments`, `credit_limit_utilisation_pct`, `loan_amount`; negative weights lowering risk on `prior_loans_repaid`, `account_age_months`, `monthly_income`). Where Logistic Regression matches or beats Gradient Boosting on CV AUC and stability, it wins decisively due to native adverse-action transparency without SHAP/MRM overhead.

### Step 7: Cost-Based Threshold Optimization and Break-Even Probability

Sweeping $\tau \in [0.05, 0.95]$ on the finalized model's test scores minimizes:

$$
\text{Expected Cost per } 1{,}000(\tau) = \frac{FN(\tau) \times \text{₹}9{,}000 + FP(\tau) \times \text{₹}600}{N_{\text{test}}} \times 1{,}000
$$

This is benchmarked against two trivial policies:
- **Approve Everyone:** $\approx \text{default rate} \times 1{,}000 \times \text{₹}9{,}000 \approx 43.5 \times \text{₹}9{,}000 \approx \text{₹}3{,}91{,}300$ per $1{,}000$ applicants.
- **Decline Everyone:** $\approx (1 - \text{default rate}) \times 1{,}000 \times \text{₹}600 \approx 956.5 \times \text{₹}600 \approx \text{₹}5{,}73{,}900$ per $1{,}000$ applicants.

> [!example] Example: Bayes-Optimal Break-Even Default Probability for QuickPay
> Suppose a credit model outputs **perfectly calibrated** default probabilities $p = P(\text{default} \mid x)$. Given QuickPay's fixed error costs ($C_{FN} = \text{₹}9{,}000$ for a missed default and $C_{FP} = \text{₹}600$ for wrongly flagging a good customer), derive the exact break-even default probability $p^*$ above which flagging an applicant reduces expected cost. Then explain why the optimal cutoff on a `class_weight="balanced"` model's raw scores differs from $p^*$, and how threshold choice responds if business costs change.

**Solution:**
Expected error costs for an applicant with calibrated default probability $p$ are:
- **Approve:** $\mathbb{E}[\text{Cost} \mid \text{Approve}] = 9{,}000\,p$
- **Flag:** $\mathbb{E}[\text{Cost} \mid \text{Flag}] = 600(1 - p)$

Flagging reduces expected cost when $\mathbb{E}[\text{Cost} \mid \text{Flag}] \le \mathbb{E}[\text{Cost} \mid \text{Approve}]$:

$$
\begin{aligned}
600(1 - p) &\le 9{,}000\,p \\
600 &\le 9{,}600\,p \\
p &\ge \frac{C_{FP}}{C_{FN} + C_{FP}} = \frac{600}{9{,}000 + 600} = \frac{600}{9{,}600} = 0.0625 \; (6.25\%)
\end{aligned}
$$

Thus the Bayes break-even probability is $p^* = 6.25\%$. By contrast, a `class_weight="balanced"` model trains against an effective $50\%$ prior, monotonically inflating raw output scores into **uncalibrated rank-order scores** rather than true PDs; consequently, its cost-optimal threshold $\tau^*$ lands much higher (often near or above $0.50$) while selecting the same underlying risk quantile. If unit costs shift—e.g., higher collection recoveries lowering $C_{FN}$ or higher margins raising $C_{FP}$—$p^* = \frac{C_{FP}}{C_{FN} + C_{FP}}$ increases (stricter flagging), whereas larger default losses lower $p^*$ (more aggressive flagging). $\blacksquare$

### Step 8 and Pre-Production Reflection

- **Executive Recommendation ($150$–$250$ words to the Head of Risk):** Presents the chosen model and imbalance method (class-weighted Logistic Regression for discrimination, zero synthetic rows, and direct adverse-action transparency), selected threshold $\tau^*$, operational impact (`% flagged`, default recall, cost per $1{,}000$ loans vs. baseline and approve-all), and at least two explicit limitations (synthetic/static data, uncalibrated class-weighted scores, `Gig Worker` income missingness, fixed cost assumptions, and tuning $\tau^*$ on `X_test`).
- **Pre-Production Readiness Gates:**
  1. **Out-of-time (OOT) validation** across newer loan **vintages** (cohorts of loans originated in the same month/quarter) to verify stability under macroeconomic drift.
  2. **Validation-set threshold tuning** separate from final test evaluation.
  3. **Fairness and proxy audits** across `employment_type`, `city_tier`, `age`, and `device_type`.
  4. **Probability calibration** prior to risk-based pricing or IFRS 9 / Basel Expected Loss provisioning.
  5. **Adverse-action reason-code mapping**, **shadow-mode testing** (scoring live applications silently without altering decisions), **human-in-the-loop review workflows**, and **PSI (Population Stability Index)** monitoring for score and feature drift.

> [!summary] Module 6 Synthesis
> Supervised financial modeling requires framing continuous **regression** vs. discrete **classification** around operational decisions, enforcing scale-normalized tabular features (split adjustments, accounting ratios, monotonicity, proxy screening), and selecting governance-compliant architectures (logistic regression vs. tree ensembles with SHAP). Under structural class imbalance ($2\%$–$5\%$ default, $<1\%$ fraud), evaluation replaces plain accuracy with **AUC-ROC / Gini**, **KS**, **PR-AUC**, confusion matrices, and **cost-based threshold optimization**. Any rebalancing (**class weighting**, **SMOTE**, **undersampling**) distorts **probability calibration** (critical for pricing and Expected Loss reserves) and must execute strictly inside training folds (`ImbPipeline`) on **stratified** splits to prevent leakage.

Having established supervised classification, evaluation, calibration, and leak-free imbalance handling, **Week 7** applies these foundations to banking's primary regulated underwriting domain: modular credit risk modeling ($\text{PD}, \text{LGD}, \text{EAD}$) and Weight-of-Evidence points-based scorecards.

---

# Skeleton Index

## 6.1 Supervised Learning Foundations and Algorithm Selection in Finance

### Supervised vs. Unsupervised Learning and Traditional Programming

**Traditional Programming vs. Machine Learning**
- Contrast deterministic rule-based programming with machine learning in terms of how decision logic is produced and why hand-coded rules break down on complex credit-risk and payment-fraud data.

**Supervised vs. Unsupervised Learning**
- Define supervised learning and explain the role of labels during training and train-test evaluation.
- Contrast supervised learning with unsupervised learning and state financial examples of each.
- Explain why core production financial models are predominantly supervised, and define the financial meanings of *default*, *underwriting*, and *ITRs*.

**Worked Example: Supervised Learning in Retail Credit Evaluation**
- A bank holds historical records of past loan applicants, including each applicant's annual salary, existing debt obligations, three-year income tax return (ITR) filing history, income growth trend, and whether the borrower ultimately defaulted. Suppose a new applicant earns $\$50{,}000$ annually, carries zero existing debt, has filed ITRs for the past $3$ consecutive years, and exhibits consistent income growth. Explain how a supervised learning model evaluates this applicant.

### Regression vs. Classification

**Definitions and Distinctions**
- Define a regression problem, state its typical financial use cases, and formulate MSE and MAE (including how they weight large monetary residuals differently).
- Define a classification problem, distinguish between binary and multi-class classification, and state typical financial use cases for each.
- Compare regression and classification across target structure, notion of closeness, evaluation metrics, and finance applications (including how credit scorecards link continuous PD estimates to discrete decisions).

**Worked Example: Dual Framing of Credit Card Monthly Spending**
- A retail bank wants to model how customers will use their credit cards over the coming month using historical transaction and account data. Compare how the exact same underlying spending behavior can be formulated as (a) a regression problem and (b) a binary classification problem, and explain the structural relationship between the two framings.

### Domain-Specific Feature Engineering Realities in Finance

**Tabular Data and Failure Modes**
- Explain why feature engineering drives the majority of model performance ("alpha") in tabular financial data, and define the financial meaning of *alpha*.
- Explain how non-stationarity, point-in-time leakage, corporate actions (stock splits and face value), market noise, central bank liquidity interventions (distinguishing market liquidity from systemic banking liquidity), and exogenous shocks disrupt naive financial ML pipelines.

**Worked Example: The Stock Split and Face Value Trap in Raw Price Features**
- Suppose an analyst builds an equity return model using raw historical closing prices of State Bank of India (SBI) without adjusting for corporate actions. In $2020$, SBI's face value is $\text{₹}10$ and its stock trades at $\text{₹}2{,}000$, so an investor deploying $\text{₹}1{,}00{,}000$ acquires $50$ shares. In $2021$, the company executes a $1{:}5$ stock split, reducing the face value to $\text{₹}2$ (each share splits into $5$ shares). By $2026$, the stock trades at $\text{₹}958$. Determine the investor's actual economic outcome and explain the implication for financial feature engineering.

**Four Pillars of Financial Feature Engineering**
- Enumerate the four pillars of financial feature engineering with representative features, explaining why normalized accounting ratios (liquidity, solvency/leverage, profitability, and valuation—noting the meanings of *equity*, *margin*, *EBITDA*, *P/E*, and *market capitalization*) are required across firms of different sizes.
- Explain the role of economic monotonicity and screening for prohibited variables and proxy variables.

### Choosing the Right Algorithm in Finance

**Algorithm Families**
- Compare linear/logistic regression, tree-based ensembles (decision trees, random forests, gradient boosting), and neural networks across non-linear capacity, monotonicity, data volume requirements, and inherent interpretability.

**Selection Factors Beyond Raw Accuracy**
- Enumerate and explain the selection factors beyond raw accuracy governing deployment (interpretability, speed/latency, data requirements, maintainability and operational *liability*, and Model Governance / MRM and drift monitoring).

**Interpretability in Regulated Finance**
- Explain why interpretability carries higher stakes in finance than in consumer tech, citing adverse action notices, investigator actionability, fair-lending and proxy-discrimination audits, and commercial sustainability.

**Worked Example: Production Algorithm Selection for Bank Loan Approval**
- You are an engineering manager at a regulated retail bank building an automated loan approval system. Two technical leads present competing prototypes evaluated on historical loan data: Option A is a Logistic Regression model with slightly lower raw predictive accuracy; Option B is a Neural Network model with higher raw predictive accuracy. Determine which model the bank should deploy into production and justify your choice across institutional and regulatory criteria.

**Post-Hoc Explainability (SHAP)**
- Define SHAP (SHapley Additive exPlanations) and evaluate its role relative to inherently interpretable models in regulated financial domains.

## 6.2 Classification Model Evaluation and Business Trade-Offs

### The Accuracy Paradox on Imbalanced Financial Data

**Limitations of Plain Accuracy**
- Explain why plain accuracy is misleading on imbalanced financial datasets.

**Worked Example: The $95\%$-Accurate Useless Credit Model**
- A loan dataset contains $5\%$ actual defaulters and $95\%$ non-defaulters. Evaluate the accuracy and real business value of a trivial classifier that ignores all borrower features and predicts "No Default" for every single applicant.

### The Confusion Matrix Foundation

**Matrix Structure and Core Rates**
- Define the four cells of a binary confusion matrix ($TP$, $TN$, $FP$, $FN$) with financial examples.
- State the formulas and operational interpretations for Accuracy, $TPR$ (Recall), $FPR$, and Precision, and distinguish the classification meaning of *sensitivity* from its quantitative-finance meaning.
- Explain why direct inspection of the confusion matrix at the production threshold remains essential.

### Threshold-Independent Discrimination Metrics: AUC-ROC, Credit-Risk Gini, and KS Statistic

**ROC Curve, AUC-ROC, and Credit-Risk Gini**
- Define the ROC curve and AUC-ROC, state its probabilistic interpretation and boundary values, and explain its role during model development.
- Define the credit-risk Gini coefficient in terms of AUC-ROC and distinguish it from CART Gini impurity and the macroeconomic Gini index.

**Kolmogorov-Smirnov (KS) Statistic**
- Define the KS statistic conceptually and mathematically, explain its mechanics across cutoffs, and explain its prominence in credit risk modeling.

**Complementarity of AUC-ROC, Gini, KS, and PR-AUC**
- Compare AUC-ROC / credit-risk Gini, the KS statistic, PR-AUC (including its no-skill baseline under severe imbalance), and the confusion matrix.

### Precision, Recall, and the $F_1$ Score

**Definitions and Trade-Off Mechanism**
- Define precision, recall, and the $F_1$ score, interpret precision and recall operationally, and explain why $F_1$ uses the harmonic mean.
- Analyze the effect of lowering versus raising the decision threshold $\tau$ on precision and recall.

### Asymmetric Error Costs and Cost-Based Threshold Selection

**Context-Dependent Asymmetry and Human-in-the-Loop**
- Explain the financial anatomy of false-negative vs. false-positive costs in retail lending.
- Contrast error-cost asymmetries in payment fraud detection versus credit underwriting under Approval vs. Risk-Flag framing.
- Explain the role of OTP verification and human-in-the-loop manual review in shaping false-positive costs.

**Cost-Based Threshold Optimization**
- Formulate the cost-based threshold selection objective, interpret each term economically, and explain its organizational benefits.

**Worked Example: Cost-Based Threshold Thinking in Fraud and Credit Default**
- Compare two financial classification deployments where the positive class ($y = 1$) represents the adverse event: (1) Payment Fraud, where each missed fraud ($FN$) costs $\text{₹}8{,}000$ and each false alert ($FP$) costs $\text{₹}50$; and (2) Credit Default with Manual Review, where each missed default ($FN$) costs $\$10{,}000$ and each false positive ($FP$) triggers a manual review costing $\$150$. Analyze the cost asymmetry in each case and determine how the classification threshold $\tau$ should be adjusted relative to a neutral threshold.

## 6.3 Class Imbalance in Finance and Resampling Strategies

### Why Class Imbalance Is a Structural Reality of Finance

**Economic and Behavioral Causes**
- Explain why class imbalance in credit default and payment fraud is structural rather than a sampling error.
- Define DPD (Days Past Due) and explain how $60+$ or $90+$ DPD thresholds operationalize default.
- Identify major financial classification domains exhibiting class imbalance and compare their structural causes.

### How Imbalance Disrupts Model Training and Data Splitting

**Training Bias and Stratified Splitting**
- Explain how class imbalance degrades minority-class learning under standard unweighted loss minimization.
- Identify the pitfall of unstratified random splitting on rare-event datasets and define stratified splitting.

### Two Complementary Categories of Remedies

**Data-Level vs. Model-Level Responses**
- Distinguish data-level from model/evaluation-level remedies for class imbalance.

### Concrete Techniques: Undersampling, SMOTE, Hybrid Resampling, and Class Weighting

**Random Undersampling**
- Explain how random undersampling works, its benefits, its deployment risk, and when it is appropriate.

**Worked Example: Undersampling a Transaction Fraud Training Set**
- Suppose a training set contains $10{,}000$ legitimate transactions and $100$ fraudulent transactions. Demonstrate how random undersampling rebalances this training set (retaining $500$ legitimate transactions alongside all fraud cases) and evaluate the specific trade-offs introduced.

**SMOTE, Hybrid Resampling, and Class Weighting**
- Define SMOTE, contrast it with record duplication, and evaluate its advantages and risks.
- Explain hybrid resampling.
- Define class weighting, compare it against SMOTE and undersampling, and state which approach to attempt first.

**Probability Calibration Distortion Under Rebalancing**
- Define probability calibration and explain why undersampling, SMOTE, and balanced class weighting distort predicted probabilities.
- State the Expected Loss framework and explain why calibrated default probabilities are required for risk-based pricing and accounting provisions/reserves.
- Describe how practitioners handle uncalibrated scores from rebalanced classifiers in production.

### The Golden Rule Against Resampling Data Leakage

**Leakage Mechanism and Pipeline Safeguards**
- State the rule governing when and where resampling and preprocessing must be applied relative to the train-test split.
- Explain the two mechanisms by which pre-split resampling inflates test metrics.
- Explain how `ImbPipeline` enforces zero leakage programmatically.

## 6.4 Experiential Learning: Predicting Early Default on Imbalanced BNPL Data (QuickPay Lab)

### Lab Scenario, BNPL Unit Economics, and Business Constraints

**QuickPay Case Setup, BNPL Mechanics, and Schema**
- Explain BNPL unit economics (Day $0$ disbursement, MDR vs. consumer interest, and why early/first-payment default is severe).
- Summarize the QuickPay target definition (`default_90d`), cost parameters, explainability constraint, and credit-risk meaning of features in `bnpl_loans.csv` (including PII exclusion and `Gig Worker` missingness).
- Describe the preprocessing and evaluation utilities (`make_prep()`, `ks_stat()`, `evaluate()`, `ImbPipeline`).

### Step-by-Step Lab Workflow and Analytical Takeaways

**Step 1 — Stratified Split & Test-Set Lock**
- Partition `bnpl_loans.csv` into a stratified $75/25$ split (`random_state=42`) excluding `customer_id`, lock `X_test`, and justify stratification over random splitting.

**Step 2 — Auditing the Intern's Baseline**
- Fit unweighted Logistic Regression on `X_train`, evaluate on `X_test` at $\tau = 0.5$ against a trivial majority classifier, and diagnose why the intern's $95.7\%$ accuracy is misleading.

**Step 3 — Metric Selection**
- Compute AUC, KS, and PR-AUC (benchmarked against the base default rate), and justify which metrics to prioritize vs. discard given QuickPay's error costs.

**Step 4 — Comparing Imbalance Remedies**
- Fit and compare Baseline LR, Class Weighting (`class_weight="balanced"`), SMOTE, and Random Undersampling inside `ImbPipeline` on untouched `X_test` at $\tau = 0.5$, explaining why recall/precision shift while AUC/KS barely change.

**Step 5 — Deliberate Data-Leakage Experiment**
- Compare a leaky pre-split `make_prep()` + `SMOTE` + `HistGradientBoostingClassifier` workflow against a leak-free `ImbPipeline` workflow on untouched `X_test`, explaining the two leakage mechanisms.

**Step 6 — Model Selection via Cross-Validation and Interpretability**
- Compare class-weighted Logistic Regression and `HistGradientBoostingClassifier` via 5-fold stratified CV (`scoring="roc_auc"`) on `X_train`, inspect standardized logistic coefficients via `get_feature_names_out()`, and justify model selection across accuracy, stability, and explainability.

**Step 7 — Cost-Based Threshold Optimization & Break-Even Probability**
- Sweep $\tau \in [0.05, 0.95]$ to minimize expected rupee cost per $1{,}000$ applicants and benchmark against "approve everyone" and "decline everyone".
- Worked Example: *Suppose a credit model outputs perfectly calibrated default probabilities $p = P(\text{default} \mid x)$, with $C_{FN} = \text{₹}9{,}000$ for a missed default and $C_{FP} = \text{₹}600$ for wrongly flagging a good customer. Derive the exact break-even default probability $p^*$ above which flagging reduces expected cost. Then explain why the optimal cutoff on a `class_weight="balanced"` model's raw scores differs from $p^*$, and how threshold choice responds if business costs change.*

**Step 8 & Pre-Production Reflection**
- Outline the required structure, operational metrics, and honest limitations for a $150$–$250$ word executive recommendation to QuickPay's Head of Risk.
- Enumerate the pre-production readiness gates required prior to deployment (OOT validation across loan *vintages*, validation-set threshold tuning, fairness/proxy audits, probability calibration, adverse-action mapping, shadow-mode testing, human-in-the-loop workflows, and PSI drift monitoring).
