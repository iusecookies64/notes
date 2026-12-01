# 6.1 Supervised Learning Foundations and Algorithm Selection in Finance

Week 6 marks a pivotal transition in applying artificial intelligence and machine learning to finance. After establishing business context, industry disruption, and data-engineering foundations in earlier weeks, we now begin building, evaluating, and governing machine learning models directly. Every subsequent applied financial modeling task—whether credit risk scorecards, payment fraud detection, or market forecasting—builds directly on three foundational pillars: framing the learning problem accurately, choosing algorithms that fit financial constraints beyond raw predictive accuracy, and applying evaluation and imbalance-handling discipline rigorously.

## Supervised vs. Unsupervised Learning and Traditional Programming

Before comparing specific model families, let us step back and ask a deceptively simple question: what fundamentally separates machine learning from conventional financial software? In traditional enterprise programming (such as deterministic Java-based banking systems), engineers explicitly encode domain rules using rigid `if / else if / else` control flows: if condition $A$ holds, execute action $X$; otherwise execute action $Y$. Deterministic rules work reliably when decision logic is compact and stable, but modern financial institutions operate under massive data volume, velocity, variety, and non-linear pattern complexity. Identifying fraudulent transactions among millions of daily payments or pricing credit risk across dozens of interacting behavioral variables cannot be captured exhaustively by hand-crafted conditional statements.

Machine learning flips this paradigm. Rather than writing rules by hand and feeding in data to get outputs, we feed historical inputs $x$ and—in supervised settings—known outcomes $y$ into a learning algorithm so the machine discovers an underlying mathematical mapping $y \approx f(x)$ directly from data. When inputs change, the learned function updates its predicted output systematically, mimicking how humans learn patterns from repeated experience.

> [!abstract] Definition: Supervised Learning
> **Supervised learning** is a machine learning paradigm in which a model learns a mapping from input features $x$ to a target outcome $y$ using **labelled historical examples**, where the true answer (the **label** or **target**) is already known. During training, the model iteratively compares its predictions $\hat{y}$ against the known true labels $y$ and adjusts its internal parameters to minimize the discrepancy between them, so that it can generalize to predict outcomes for new, previously unseen data.

In plain terms, the word *supervised* refers specifically to the presence of those known historical answers acting as a teacher during training. In practice, we partition our labelled dataset into a **training set** and a **test set**—commonly in a $70/30$ or $80/20$ split (or $75/25$ in this week's lab). During training, the model sees both inputs and labels and derives decision rules from the data. During testing, we supply only the unseen input features, record the model's predictions, and compare them against the held-out true labels to measure generalization performance.

By contrast, **unsupervised learning** operates on **unlabelled data**, where no ground-truth target $y$ is supplied. Instead of learning to match known outcomes, an unsupervised algorithm searches autonomously for latent structure, clusters, or anomalies in the raw inputs—for instance, grouping financial news articles into thematic topics, building similarity-based product recommendations, or flagging unusual clusters in unlabelled transaction logs. While unsupervised methods have valuable niche roles in finance, almost all core production models in credit risk, fraud detection, and asset forecasting fall under **supervised learning**, precisely because financial institutions continuously record rich historical outcomes: which borrowers defaulted, which card transactions were confirmed as fraud, and how security prices actually moved.

> [!example] Example: Supervised Learning in Retail Credit Evaluation
> A bank holds historical records of past loan applicants, including each applicant's annual salary, existing debt obligations, three-year income tax return (ITR) filing history, income growth trend, and whether the borrower ultimately defaulted. Suppose a new applicant earns $\$50{,}000$ annually, carries zero existing debt, has filed ITRs for the past $3$ consecutive years, and exhibits consistent income growth. How does a supervised learning model evaluate this applicant?

**Solution:**
Because the bank possesses historical applicant profiles paired with known repayment outcomes (default vs. non-default), the dataset is labelled and suitable for supervised learning. During training, the model examines many past borrowers across similar income brackets and financial profiles, learning a mathematical relationship between input attributes (income level, debt burden, ITR consistency, income trajectory) and default outcome. When presented with the new applicant's feature vector, the trained model maps those inputs through its learned function and infers a very low likelihood of default, grounded directly in patterns observed among comparable historical borrowers. $\blacksquare$

## Regression vs. Classification

Once you recognize that a financial problem is supervised, the very first modeling decision is determining whether it is a **regression** problem or a **classification** problem. Both rely on the same underlying labelled training process, yet they predict fundamentally different types of targets, demand different algorithm families, and require completely different evaluation metrics.

> [!abstract] Definition: Regression Problem
> A **regression problem** is a supervised learning task in which the model predicts a **continuous numerical value** $\hat{y} \in \mathbb{R}$ along an open or bounded numerical scale. There is no fixed, finite set of discrete categories, and numerical closeness to the observed target $y$ is directly meaningful and measurable.

In finance, classic regression applications include predicting how much a customer will spend on a credit card next month, forecasting a stock's future price, or estimating the maximum loan amount an applicant qualifies for. Because numerical distance matters—predicting $\text{₹}12{,}500$ when the true spend is $\text{₹}12{,}000$ is demonstrably better than predicting $\text{₹}40{,}000$—regression models are evaluated using error-magnitude metrics such as **Mean Squared Error (MSE)** and **Mean Absolute Error (MAE)**:

$$
\text{MSE} = \frac{1}{N} \sum_{i=1}^{N} (y_i - \hat{y}_i)^2, \qquad \text{MAE} = \frac{1}{N} \sum_{i=1}^{N} |y_i - \hat{y}_i|
$$

Both metrics summarize the average size of prediction errors across $N$ observations; they differ primarily in how heavily they penalize large errors, with MSE squaring residuals and thus weighting extreme misses much more strongly than MAE.

> [!abstract] Definition: Classification Problem
> A **classification problem** is a supervised learning task in which the model assigns each input observation to one of a **fixed, discrete set of predefined categories** (classes).
> - **Binary classification:** Exactly $2$ possible classes (e.g., default vs. no default, fraudulent vs. legitimate transaction, spam vs. non-spam email).
> - **Multi-class classification:** More than $2$ mutually exclusive classes (e.g., assigning a loan applicant to Low, Medium, or High risk tiers).

Binary classification is by far the dominant supervised framing across credit risk and fraud detection. Because predictions represent discrete class memberships rather than continuous magnitudes, error metrics like MSE or MAE are inappropriate; instead, we use specialized classification metrics derived from confusion matrices, probability rankings, and business error costs (covered in Section 6.2).

| Dimension | Regression | Classification |
| :--- | :--- | :--- |
| **Target Output ($\hat{y}$)** | Continuous numerical value along a scale | Discrete membership in a fixed set of categories |
| **Subtypes** | Univariate / multivariate continuous targets | Binary ($2$ classes) or Multi-class ($>2$ classes) |
| **Notion of Closeness** | Continuous distance $\|y - \hat{y}\|$ is directly meaningful | Correct vs. incorrect class assignment (with asymmetric error costs) |
| **Core Evaluation Metrics** | Mean Squared Error (MSE), Mean Absolute Error (MAE) | Confusion matrix, AUC-ROC, KS statistic, Precision, Recall, $F_1$, PR-AUC |
| **Typical Finance Use Cases** | Expected monthly card spend, stock price forecasting, qualifying loan value | Loan default (yes/no), transaction fraud (fraud/legitimate), credit risk tiers |

Notice that regression and classification are not isolated worlds—many practical financial systems bridge the two by applying a business threshold to a continuous estimate.

> [!example] Example: Dual Framing of Credit Card Monthly Spending
> A retail bank wants to model how customers will use their credit cards over the coming month using historical transaction and account data. Compare how the exact same underlying spending behavior can be formulated as (a) a regression problem and (b) a binary classification problem, and explain the relationship between the two framings.

**Solution:**
1. **Regression framing:** The bank asks, *"How many rupees will this customer spend next month?"* The model outputs a continuous numerical prediction—such as $\text{₹}12{,}000$ or $\text{₹}45{,}000$. This framing directly supports setting individualized credit limits or aggregating customer-level forecasts into the bank's total expected transaction volume for the month.
2. **Binary classification framing:** Using the exact same underlying spending behavior and largely the same input features, the bank instead asks, *"Will this customer spend more than $\text{₹}50{,}000$ next month (yes or no)?"* The output is now a binary category ($\{0, 1\}$).
3. **Structural connection:** Classification effectively simplifies an underlying continuous regression problem by imposing a concrete, business-meaningful cutoff ($\text{₹}50{,}000$) on top of it. This exact pattern reappears in credit risk scorecards, where a model first estimates a continuous probability of default (PD) and then applies a business-chosen decision cutoff to produce an actionable *Approve* or *Decline* decision. $\blacksquare$

## Domain-Specific Feature Engineering Realities in Finance

While selecting an algorithm family is essential, practical modeling experience in core financial services highlights a crucial truth: **roughly $80\%$ of model performance ("alpha") originates in feature engineering rather than algorithm tuning.** Unlike computer vision or natural language processing—where deep neural networks ingest raw pixel arrays or token sequences—core financial data is predominantly **tabular** (e.g., P/E ratios, traded share volumes, balance-sheet figures, payment histories) and exhibits domain-specific pathologies that cause naive, off-the-shelf ML pipelines to fail.

Two structural properties make financial data uniquely treacherous if fed raw into a supervised model:

1. **Non-Stationarity and Corporate Actions (Time-Series Shifts):** Financial time series such as equity prices and interest rates change their statistical properties over time. Worse, raw historical price series undergo structural discontinuities from corporate actions such as **stock splits**, where a company reduces its share **face value** and multiplies the share count proportionally. Comparing raw historical prices across a split without adjustment produces entirely false signals.
2. **High Market Noise and Exogenous Shocks:** During active trading hours (e.g., Indian equity market hours from $9{:}00\text{ AM}$ to $3{:}15\text{ PM}$), asset prices react violently to exogenous news—central bank liquidity actions (such as the RBI absorbing excess banking liquidity), geopolitical shocks (such as military strikes), or abrupt corporate leadership changes. Institutional trading desks managing large real-money volumes cannot rely on raw historical OHLC (open, high, low, close) prices alone; production pipelines must iterate continuously, integrate real-time news and sentiment feeds, and separate genuine signal from market noise.

> [!example] Example: The Stock Split and Face Value Trap in Raw Price Features
> Suppose an analyst builds an equity return model using raw historical closing prices of State Bank of India (SBI) without adjusting for corporate actions. In $2020$, SBI's face value is $\text{₹}10$ and its stock trades at $\text{₹}2{,}000$, so an investor deploying $\text{₹}1{,}00{,}000$ acquires $50$ shares. In $2021$, the company executes a $1{:}5$ stock split, reducing the face value to $\text{₹}2$ (so each share splits into $5$ shares). By $2026$, the stock trades at $\text{₹}958$. A naive model comparing the $2020$ price ($\text{₹}2{,}000$) against the $2026$ price ($\text{₹}958$) concludes the investor suffered a steep loss. Determine the investor's actual economic outcome and explain the implication for feature engineering.

**Solution:**
Immediately upon the $1{:}5$ split in $2021$, the investor's share count multiplies by $5$ while the per-share price divides by $5$, preserving total value at the instant of the split:

$$
\text{New Shares} = 50 \times 5 = 250 \text{ shares}, \qquad \text{Adjusted Split Price} = \frac{\text{₹}2{,}000}{5} = \text{₹}400
$$

At the $2026$ market price of $\text{₹}958$ per share, the investor's total portfolio value is:

$$
\text{Current Value} = 250 \times \text{₹}958 = \text{₹}2{,}39{,}500
$$

Against the initial investment of $\text{₹}1{,}00{,}000$, the investor has realized a substantial profit of $\text{₹}1{,}39{,}500$ ($+139.5\%$), not a loss. (Note that splitting a stock does not guarantee future profit—prices can still decline afterward—but unadjusted raw prices break temporal comparability.) Feeding raw year-and-price columns directly into an ML model corrupts the target and features; financial feature engineering must normalize for splits, face-value changes, and percentage returns rather than raw price levels. $\blacksquare$

To build scale-invariant, economically meaningful inputs across financial domains, practitioners structure financial feature engineering around **four core pillars**:

| Feature Engineering Pillar | What It Captures | Representative Financial Features & Transformations |
| :--- | :--- | :--- |
| **1. Quantitative / Time-Series** | Mathematical transformations of market price and trading activity | Split-adjusted percentage returns, trading volume, directional movement (up, down, sideways), intraday price ranges, rolling vs. stationary indicators |
| **2. Fundamental & Accounting Ratios** | Scale-normalized financial health from balance sheets, income statements, and cash flows—enabling apples-to-apples comparison across firms of vastly different market caps (e.g., comparing a $\text{₹}50{,}000\text{ Cr}$ leader against a $\text{₹}10{,}000\text{ Cr}$ growing peer in the gold-loan sector) | **Liquidity:** Current Ratio, Quick Ratio; **Solvency/Leverage:** Debt-to-Equity Ratio, Interest Coverage Ratio; **Profitability & Valuation:** Return on Equity (ROE), Net Profit Margin, EBITDA Growth, P/E Ratio |
| **3. Transactional & Behavioral / Alternative Data** | Customer activity, fraud/AML patterns, and external market sentiment | Transaction velocity and size patterns, anti-money laundering (AML) behavioral flags, financial media and social media (e.g., Twitter) sentiment scores |
| **4. Structural & Event Context** | Regime shifts and qualitative corporate catalysts | Management or leadership changes, central bank policy announcements, corporate actions |

## Choosing the Right Algorithm in Finance

Suppose two candidate models are trained on the exact same credit risk dataset and achieve nearly identical predictive accuracy—yet one is approved for production deployment while the other never leaves the research notebook. Why does this happen so frequently in banking and financial services? Because in a heavily regulated, high-stakes industry, **raw predictive accuracy is only one of several decisive selection criteria.**

### Survey of Common Supervised Algorithm Families

At a conceptual level, most applied financial ML problems draw from three broad algorithm families, each representing a distinct point on the complexity–interpretability frontier:

1. **Linear and Logistic Regression:** Linear regression models continuous targets; logistic regression models binary classification probabilities. They are among the simplest and most **inherently interpretable** methods: each input feature carries an explicit coefficient whose sign and magnitude directly explain how that variable pushes the prediction up or down. They also train reliably even on modest dataset sizes.
2. **Tree-Based Methods:** Single decision trees and their powerful ensemble extensions—**Random Forests** and **Gradient Boosting** (such as histogram-based gradient boosting or XGBoost)—capture rich, non-linear interactions in tabular data without extensive manual interaction terms. They generally deliver stronger raw predictive power on complex datasets, at a meaningful cost to direct interpretability (though they remain more transparent than neural networks).
3. **Neural Networks:** Deep and multi-layer neural networks can approximate highly intricate, non-linear relationships, typically achieving the highest modeling flexibility at the **greatest cost to interpretability** and requiring very large training datasets to generalize reliably.

| Algorithm Family | Primary Tasks | Non-Linear Pattern Capacity | Data Volume Requirement | Inherent Interpretability | Typical Finance Trade-Off |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Linear / Logistic Regression** | Regression / Binary Classification | Low (linear additive structure) | Modest to large | **High** (direct feature coefficients) | Gold standard for regulated credit scorecards; may miss complex interactions |
| **Tree Ensembles (Random Forest, Gradient Boosting)** | Regression & Classification | **High** (non-linear interactions) | Moderate to large | **Moderate to Low** (requires post-hoc tools) | Strong accuracy on tabular fraud/credit data; harder to explain directly |
| **Neural Networks** | Complex Regression & Classification | **Very High** | **Very Large** | **Very Low** (opaque / black-box) | Rare in core regulated credit underwriting due to opacity and audit risk |

### Practical Selection Criteria Beyond Accuracy

When selecting an algorithm for financial deployment, practitioners must weigh five operational and governance factors alongside predictive power:

- **Interpretability:** Can a risk manager, auditor, or declined applicant understand *why* the model produced a specific decision?
- **Training and Inference Speed:** A payment fraud model may need to score incoming card transactions in **milliseconds** in real time; an accurate but computationally heavy architecture that breaches latency budgets is immediately disqualified.
- **Data Requirements:** Complex models like deep neural networks overfit or behave erratically on modest datasets, whereas logistic regression performs stably with far fewer observations.
- **Maintainability:** Simpler models are far easier for a team to monitor, debug, and recalibrate over time. An overly intricate model understood only by its original developer becomes an acute operational liability the moment that developer leaves the team.
- **Model Governance and Auditability:** Choosing an algorithm is never a one-time notebook exercise. Financial institutions maintain formal **model governance** frameworks documenting training data lineage, deployment sign-off authorities, ongoing performance drift monitoring, internal risk committee approvals, and external audit trails. Transparent models are substantially easier to document, defend before risk committees, and diagnose when real-world distributions shift.

### Why Interpretability Matters Uniquely in Finance

In consumer technology, an opaque black-box model is often harmless: an e-commerce recommendation engine suggesting a product rarely needs to justify its reasoning to a customer or government regulator. Finance operates under fundamentally different legal, ethical, and operational obligations:

1. **Adverse Action and Regulatory Compliance:** When a bank declines a loan application, regulations in many jurisdictions—**including India**—require the lender to supply a genuine, substantive reason for the decline, not merely an unexplained numeric score. Saying *"the model said so"* is unacceptable under regulatory frameworks.
2. **Operational Actionability:** When a fraud model flags a transaction, a human investigator must understand *which behavioral anomalies triggered the alert* in order to verify or clear it efficiently.
3. **Non-Discrimination and Auditability:** Regulators and internal auditors scrutinize automated credit decisions to verify compliance with **non-discrimination laws** and fair-lending standards. Without transparent reasoning, a bank cannot prove that its model is free from prohibited bias.
4. **Long-Term Commercial Sustainability:** Even across modern AI and Generative AI initiatives, explainability remains a foundational requirement for sustained enterprise revenue and institutional trust in regulated domains.

> [!example] Example: Production Algorithm Selection for Bank Loan Approval
> You are an engineering manager at a regulated retail bank building an automated loan approval system. Two technical leads present competing prototypes evaluated on historical loan data:
> - **Option A:** A **Logistic Regression** model with slightly lower raw predictive accuracy.
> - **Option B:** A **Neural Network** model with higher raw predictive accuracy.
>
> Which model should the bank deploy into production, and why?

**Solution:**
The bank should select **Option A (Logistic Regression)** rather than chasing raw accuracy alone with Option B. A neural network functions as an opaque black box: while it may achieve marginally higher accuracy, the bank cannot directly trace or articulate the exact factors driving an individual rejection. In regulated retail banking, production loan decisions must satisfy four binding institutional requirements: (1) **model interpretability** to give declined customers substantive reasons, (2) **regulatory compliance** with central bank and lending authorities, (3) **non-discrimination compliance** ensuring decisions do not rely on unfair or unexplainable proxies, and (4) **auditability** for internal risk committees and external auditors. Logistic regression satisfies all four by design, which is precisely why it remains the workhorse of regulated credit scoring even when more complex algorithms exist. $\blacksquare$

### Bridging the Gap: Post-Hoc Explainability (SHAP)

Thankfully, interpretability is not strictly a binary choice between a simple transparent model and a completely opaque black box. **Post-hoc explainability tools** analyze a complex model *after* training to attribute individual predictions back to input features without forfeiting the model's non-linear predictive power.

> [!abstract] Definition: SHAP (SHapley Additive exPlanations)
> **SHAP** is a post-hoc explainability framework that estimates the marginal contribution of each individual input feature to a specific prediction produced by a complex model (such as a gradient boosting ensemble). By decomposing a case-level prediction into additive feature attributions, SHAP helps bridge the gap between high predictive accuracy and business or regulatory explanation needs.

> [!warning] Complement, Not Complete Substitute
> Although post-hoc tools like SHAP are increasingly adopted across financial services, they are generally treated as a **complement** to inherently interpretable models—not a complete substitute. In the most heavily regulated, highest-stakes domains (such as core retail credit underwriting), regulators and internal risk committees still frequently prefer models like logistic regression whose decision logic is transparent by architectural design rather than approximated after the fact.

---

# 6.2 Classification Model Evaluation and Business Trade-Offs

Once you have framed a classification problem and trained a candidate model, how do you know whether it is genuinely useful? In finance, answering that question poorly can cost millions. Standard off-the-shelf metrics like plain accuracy routinely mask catastrophic failures on imbalanced financial datasets, while optimizing a purely statistical score without linking it to real-world rupee or dollar error costs can leave an institution bleeding money.

## The Accuracy Paradox on Imbalanced Financial Data

Consider a retail credit portfolio where only $5\%$ of borrowers default and $95\%$ repay on time. Suppose a junior analyst proudly reports that a new credit model achieves **$95\%$ accuracy**. Should the bank deploy it?

> [!example] Example: The $95\%$-Accurate Useless Credit Model
> A loan dataset contains $5\%$ actual defaulters and $95\%$ non-defaulters. Evaluate the accuracy and real business value of a trivial classifier that ignores all borrower features and predicts **"No Default"** for every single applicant.

**Solution:**
Because $95\%$ of all borrowers genuinely do not default, predicting "No Default" indiscriminately classifies every non-defaulter correctly and misses every single defaulter:

$$
\text{Accuracy} = \frac{\text{Correct Predictions}}{\text{Total Predictions}} = 0.95 \; (95\%)
$$

Despite boasting an impressive-sounding $95\%$ accuracy, this model learns nothing about credit risk, catches **$0\%$ of actual defaults**, and provides **zero business value**. Plain accuracy is therefore severely misleading whenever classes are imbalanced, because aggregate correctness is dominated by the majority class while completely hiding total failure on the rare minority event that actually matters. $\blacksquare$

## The Confusion Matrix Foundation

Every single classification metric in finance—AUC-ROC, the KS statistic, precision, recall, and expected error cost—is built directly from one foundational $2 \times 2$ table evaluated at a specific decision threshold $\tau$: the **confusion matrix**.

> [!abstract] Definition: Confusion Matrix
> For a binary classifier evaluated at a chosen decision threshold $\tau$, the **confusion matrix** partitions all predictions into four mutually exclusive counts comparing predicted class labels against actual ground-truth outcomes:
> - **True Positives ($TP$):** Actual positive cases correctly predicted as positive (e.g., an actual default or fraud correctly flagged).
> - **True Negatives ($TN$):** Actual negative cases correctly predicted as negative (e.g., a legitimate transaction or good borrower correctly cleared).
> - **False Positives ($FP$):** Actual negative cases incorrectly predicted as positive (a *false alarm*—e.g., a legitimate transaction wrongly flagged as fraud).
> - **False Negatives ($FN$):** Actual positive cases incorrectly predicted as negative (a *missed event*—e.g., an actual fraud or default that slipped through unflagged).

| | **Predicted Positive ($\hat{y} = 1$)** | **Predicted Negative ($\hat{y} = 0$)** |
| :--- | :---: | :---: |
| **Actual Positive ($y = 1$)** | True Positive ($TP$) | False Negative ($FN$) |
| **Actual Negative ($y = 0$)** | False Positive ($FP$) | True Negative ($TN$) |

From these four counts, we derive the core classification rates:

$$
\text{Accuracy} = \frac{TP + TN}{TP + TN + FP + FN}, \qquad \text{TPR (Recall)} = \frac{TP}{TP + FN}, \qquad \text{FPR} = \frac{FP}{FP + TN}, \qquad \text{Precision} = \frac{TP}{TP + FP}
$$

> [!note] Always Inspect the Confusion Matrix Directly
> Never rely exclusively on aggregate summary metrics when validating a production model. Inspecting the raw confusion matrix at the actual deployment threshold lets you see **what kind of mistakes** the model is making ($FP$ vs. $FN$), rather than merely how many mistakes occur in aggregate.

## Threshold-Independent Discrimination Metrics: AUC-ROC and KS Statistic

During model development and candidate comparison—well before business stakeholders finalize an operational approval or fraud cutoff—we want to evaluate a model's intrinsic **discriminative power**: how cleanly do its predicted risk scores rank bad cases above good cases across *all* possible thresholds? Finance relies heavily on two complementary discrimination metrics: **AUC-ROC** and the **Kolmogorov-Smirnov (KS) statistic**.

### The ROC Curve and AUC-ROC

> [!abstract] Definition: ROC Curve and AUC-ROC
> The **Receiver Operating Characteristic (ROC) curve** plots a classifier's **True Positive Rate ($TPR$)** on the vertical axis against its **False Positive Rate ($FPR$)** on the horizontal axis across every possible decision threshold $\tau$.
>
> The **Area Under the ROC Curve (AUC-ROC)** summarizes the entire curve into a single scalar value in $[0, 1]$ representing the model's threshold-independent discriminative ability to distinguish positive cases from negative cases:
> - $\text{AUC} = 0.5$: performance no better than random guessing.
> - $\text{AUC} = 1.0$: perfect separation between the two classes, with zero score overlap.

Why is AUC-ROC so valuable in financial modeling? Because it is **threshold-independent**. Rather than locking your assessment to an arbitrary default cutoff like $\tau = 0.5$, AUC-ROC measures whether the model fundamentally assigns higher risk scores to true defaulters or fraudsters than to clean cases across the entire score spectrum. This makes it ideal for comparing competing model architectures (e.g., logistic regression vs. gradient boosting) during development.

### The Kolmogorov-Smirnov (KS) Statistic

While AUC-ROC is standard across all of machine learning, credit risk teams almost universally pair it with a second metric rooted in decades of banking practice: the **KS statistic**.

> [!abstract] Definition: Kolmogorov-Smirnov (KS) Statistic
> The **KS statistic** measures the **maximum vertical separation** between the cumulative score distributions of positive (bad/default) cases and negative (good/non-default) cases across all possible score thresholds $\tau$:
> $$
> KS = \max_{\tau} \left| F_{\text{bad}}(\tau) - F_{\text{good}}(\tau) \right| = \max_{\tau} \bigl( TPR(\tau) - FPR(\tau) \bigr)
> $$
> In credit scoring practice, KS is frequently expressed on a $0$ to $100$ scale by multiplying by $100$: $KS_{100} = 100 \times \max_{\tau}(TPR(\tau) - FPR(\tau))$. A higher KS indicates stronger separation between good and bad borrowers at the peak operating point.

The KS statistic holds enduring prominence in credit risk for two reasons. First, it has been a standardized regulatory and industry benchmark in credit scorecards for decades—predating modern machine learning. Second, it directly answers a highly concrete question that credit risk managers care about: **at the single best possible cutoff point, how cleanly does this model separate good borrowers from bad borrowers?**

### Complementarity of AUC-ROC, KS, and PR-AUC

In thorough credit risk validation, neither AUC-ROC nor KS is reported in isolation:

| Metric | What It Measures | Scope | Primary Role in Financial Modeling |
| :--- | :--- | :--- | :--- |
| **AUC-ROC** | Global ability to rank positive cases above negative cases | Across **all** thresholds | Comparing candidate models during development before fixing a cutoff |
| **KS Statistic** | Maximum separation between good and bad cumulative score distributions | At the **single peak** operating threshold | Gauging peak separation directly relevant to setting a loan approval cutoff |
| **PR-AUC (Average Precision)** | Area under the Precision–Recall curve (benchmarked against the base minority rate) | Across **all** thresholds (minority-focused) | Highlighting minority-class detection quality under severe class imbalance |
| **Confusion Matrix** | Exact counts of $TP, TN, FP, FN$ | At the **production** threshold $\tau^*$ | Revealing exact error mix and computing expected business cost |

## Precision, Recall, and the $F_1$ Score

Knowing how well a model *ranks* risk (AUC-ROC and KS) is only half the story. The moment you deploy a model into production, you must pick an actual decision threshold $\tau$ that turns continuous scores into concrete actions—blocking a payment, declining a loan, or routing an application for manual review. At that operating threshold, two metrics capture the exact operational trade-off: **Precision** and **Recall**.

> [!abstract] Definition: Precision, Recall, and $F_1$ Score
> At a fixed decision threshold $\tau$:
> - **Precision** measures the trustworthiness of positive flags—of all cases flagged as positive, what fraction were genuinely positive?
>   $$
>   \text{Precision} = \frac{TP}{TP + FP}
>   $$
> - **Recall** measures coverage of actual positive events—of all truly positive cases in the population, what fraction did the model successfully catch?
>   $$
>   \text{Recall} = \frac{TP}{TP + FN}
>   $$
> - The **$F_1$ Score** combines precision and recall into a single metric using their **harmonic mean**:
>   $$
>   F_1 = \frac{2 \cdot \text{Precision} \cdot \text{Recall}}{\text{Precision} + \text{Recall}}
>   $$

Why does $F_1$ use the *harmonic mean* rather than a simple arithmetic average? Suppose a classifier flags almost everything, yielding $98\%$ recall but only $4\%$ precision. A simple average would report a deceptively comfortable $51\%$, whereas the harmonic mean heavily penalizes the weak link and drops sharply to $7.7\%$. Thus, $F_1$ is high only when *both* precision and recall are simultaneously strong.

### The Inherent Precision–Recall Trade-Off

Understanding *why* precision and recall move in opposite directions as you slide the decision threshold $\tau$ is far more important than memorizing the rule:

- **Lowering the threshold $\tau$** (making the model more aggressive—casting a wider net to flag more cases) catches more genuine positive cases (**Recall increases**), but that broader net inevitably sweeps up more clean negative cases as false alarms (**Precision decreases**).
- **Raising the threshold $\tau$** (making the model stricter and more selective) means fewer clean cases get wrongly flagged (**Precision increases**), but genuine positive cases whose risk scores fall just below the higher cutoff now slip through undetected (**Recall decreases**).

Because improving one metric typically degrades the other, **there is no single universally optimal threshold** across all financial problems.

## Asymmetric Error Costs and Cost-Based Threshold Selection

If precision and recall trade off against each other, how should a financial institution choose its production threshold? Not by defaulting blindly to $\tau = 0.5$, and not by letting a data scientist optimize $F_1$ in mathematical isolation. Choosing a threshold is a **collaborative business decision** bringing together data scientists, risk officers, compliance teams, and business stakeholders around one governing reality: **false positives and false negatives carry wildly asymmetric real-world financial costs.**

Consider how error-cost structures differ across financial use cases (and pay careful attention to how the positive class is defined!):

- **Payment Fraud Detection (Positive = Fraud Flag):** A false negative ($FN$, missing genuine fraud) causes an immediate, direct financial loss to the bank or customer. A false positive ($FP$, blocking a legitimate payment) creates customer frustration and verification friction, which is real but typically far less costly because a quick OTP or call resolves it. This asymmetry typically pushes fraud systems toward **higher recall** (a lower flagging threshold).
- **Credit Underwriting — *Approval* Framing (Positive = Approve Loan):** If the positive class is defined as *approving* a creditworthy applicant, then wrongly approving a defaulter is an $FP$ causing a large direct principal loss, whereas wrongly declining a good borrower is an $FN$ causing a smaller lost-margin opportunity. Under this framing, the cost asymmetry pushes the model toward **higher precision** on approvals.
- **Credit Default Flagging — *Risk-Flag* Framing (Positive = Flag as High-Risk / Default):** Conversely, when the positive class is defined as *flagging a potential defaulter* (as in both our Week 6 Review case and the QuickPay BNPL lab), missing an actual defaulter is an **$FN$** (massive direct default loss), whereas wrongly flagging a good applicant is an **$FP$** (a much smaller manual-review cost or lost margin). Under this framing, lowering the flagging threshold raises recall on defaulters at the manageable cost of extra false alarms.

> [!note] Human-in-the-Loop in Financial Services
> Regardless of how sophisticated a financial machine learning model becomes, real-world banking and lending operations almost always maintain a **human-in-the-loop** layer. Flagged applications ($FP$s and $TP$s alike) are frequently routed to internal risk associates or external verification vendors for manual review. This creates a concrete operational cost per false positive (manpower and review overhead) that must be weighed explicitly against the catastrophic capital loss of a missed default.

### Cost-Based Threshold Selection

Rather than guessing a cutoff by eye or defaulting to $\tau = 0.5$, rigorous financial risk teams use **cost-based threshold selection**.

> [!theorem] Cost-Based Threshold Optimization
> Let $C_{FN}$ denote the average real-world financial cost of a single false negative and $C_{FP}$ denote the average financial cost of a single false positive. For any candidate decision threshold $\tau$ producing confusion-matrix error counts $FN(\tau)$ and $FP(\tau)$, the **total expected error cost** is:
> $$
> \text{Total Cost}(\tau) = FN(\tau) \cdot C_{FN} + FP(\tau) \cdot C_{FP}
> $$
> The economically optimal decision threshold $\tau^*$ minimizes total expected cost across all candidate thresholds:
> $$
> \tau^* = \arg\min_{\tau} \bigl[ FN(\tau) \cdot C_{FN} + FP(\tau) \cdot C_{FP} \bigr]
> $$

Beyond producing a financially justified operating point, this framework delivers an immense organizational benefit: it forces risk, compliance, and business stakeholders to put explicit numbers on error costs. Frequently, different teams inside the same institution discover they had been operating under completely different implicit cost assumptions all along.

> [!example] Example: Cost-Based Threshold Thinking in Fraud and Credit Default
> Compare two financial classification deployments where the positive class ($y = 1$) represents the adverse event (fraud or default):
> 1. **Payment Fraud:** Each missed fraud case ($FN$) costs the bank an average of $\text{₹}8{,}000$ in direct loss, while each false fraud alert ($FP$) costs roughly $\text{₹}50$ in customer service overhead and mild friction.
> 2. **Credit Default with Manual Review:** Each missed default ($FN$) costs the bank $\$10{,}000$ in credit loss, while each false positive ($FP$) triggers a human-in-the-loop manual review by associates or vendors costing $\$150$.
>
> In both scenarios, explain the cost asymmetry and how the model's classification threshold $\tau$ should be adjusted relative to a neutral threshold.

**Solution:**
In the fraud scenario, the cost ratio is $C_{FN} / C_{FP} = \text{₹}8{,}000 / \text{₹}50 = 160{:}1$; in the credit-default scenario, the cost ratio is $\$10{,}000 / \$150 \approx 66.7{:}1$. In both cases, missing a single adverse event ($FN$) is vastly more expensive than investigating or experiencing a single false alarm ($FP$). Consequently, the bank should **lower the classification threshold $\tau$** required to flag a case as positive. Lowering $\tau$ increases recall—catching far more costly frauds or defaults—while accepting a controlled increase in much cheaper false alarms (customer verification calls or $\$150$ manual reviews). At the same time, the threshold cannot be lowered recklessly to zero (which would deny or review nearly every eligible customer); sweeping $\text{Total Cost}(\tau) = FN(\tau) \cdot C_{FN} + FP(\tau) \cdot C_{FP}$ pinpoints the exact balance that minimizes total financial outflow. $\blacksquare$

---

# 6.3 Class Imbalance in Finance and Resampling Strategies

We saw in Section 6.2 that class imbalance makes plain accuracy treacherous during evaluation. Now let us look deeper: *why* is financial data so consistently imbalanced in the first place, how does imbalance corrupt model training and train-test splitting, and how do we fix it safely without introducing fatal data leakage?

## Why Class Imbalance Is a Structural Reality of Finance

A common misconception among newcomers is that class imbalance is a data-collection flaw—something that could be cured simply by sampling more records. In finance, **class imbalance is not a sampling accident; it is a permanent, structural reflection of economic and behavioral reality.**

- **Credit Risk (Deliberate Pre-Screening):** Financial institutions actively filter out the highest-risk applicants through underwriting rules, eligibility criteria, and credit checks *before* disbursing a loan. Because the funded portfolio is already a heavily screened subset of all original applicants, observed defaults naturally represent a small minority—typically **$2\%$ to $5\%$** of loans.
- **Payment Fraud (System Design):** Fraud must remain a tiny fraction—typically **well under $1\%$** of transactions—because payment networks are continuously engineered and policed precisely to keep fraud rare. If fraud were ever common, trust in the payment infrastructure would collapse completely.

Because of these structural forces, expect class imbalance to be the norm—not an edge case—across nearly every applied financial classification task:

| Financial Domain | Minority Event ($y = 1$) | Typical Incidence Rate | Structural Cause |
| :--- | :--- | :--- | :--- |
| **Credit Default Prediction** | Borrower defaults (e.g., 60+ or 90+ DPD) | $\sim 2\%$–$5\%$ | Pre-origination underwriting filters out highest-risk applicants |
| **Payment / Transaction Fraud** | Fraudulent transaction | $< 1\%$ | Payment security controls actively suppress fraud to preserve trust |
| **Insurance Claims Fraud** | Fraudulent insurance claim | Very low ($< 1\%$–few $\%$) | Most policyholders file legitimate claims; controls deter abuse |
| **Customer Churn Prediction** | Customer closes account / churns | Meaningful minority | Vast majority of active customers remain retained in any single period |

## How Imbalance Disrupts Model Training and Data Splitting

### Training-Time Majority-Class Bias

Most standard machine learning algorithms are engineered by default to minimize aggregate error (loss) across the entire training set treated as one undifferentiated pool. When $96\%$–$99\%$ of training rows belong to the majority class, a naive algorithm can achieve extremely low total training loss simply by predicting the majority class nearly everywhere and largely ignoring minority-class patterns. As a result, a model trained without countermeasures underperforms most severely on the exact rare class—defaults or fraud—that carries the greatest financial consequence.

### The Random-Split Pitfall and Stratified Splitting

Class imbalance also introduces an insidious hazard *before* training even starts: during the train-test split. If you partition an imbalanced dataset—especially a smaller one—using a purely random split, sheer chance can produce a test set with a distorted class ratio, potentially containing far fewer (or almost zero) minority-class examples than the training set. Any evaluation metric computed on such a non-representative test set becomes noisy and unreliable.

> [!abstract] Definition: Stratified Splitting
> **Stratified splitting** partitions a dataset into training and test sets (or cross-validation folds) while preserving, as closely as possible, the **exact same class proportions** in every partition as exist in the full original dataset.

Stratified splitting is natively supported in standard libraries (e.g., `train_test_split(..., stratify=y)` and `StratifiedKFold`) and is mandatory default best practice for every imbalanced financial classification project.

## Two Complementary Categories of Remedies

Addressing class imbalance effectively rarely relies on a single trick in isolation; practitioners combine two complementary categories of techniques:

1. **Data-Level Techniques:** Modify the class balance seen by the model *during training* prior to fitting—via **undersampling**, **SMOTE**, or a hybrid of both.
2. **Model-Level and Evaluation-Level Techniques:** Keep the original dataset untouched while modifying the training objective (**class weighting**), adjusting the production operating point (**cost-based threshold tuning**), and judging models with **imbalance-robust metrics** (AUC-ROC, KS, PR-AUC).

## Concrete Techniques: Undersampling, SMOTE, Hybrid Resampling, and Class Weighting

### Random Undersampling

**Random undersampling** rebalances the training set by randomly discarding a large portion of majority-class records while keeping all minority-class records.

> [!example] Example: Undersampling a Transaction Fraud Training Set
> Suppose a training set contains $10{,}000$ legitimate transactions and $100$ fraudulent transactions (a $100{:}1$ imbalance). How does random undersampling rebalance this training set, and what trade-off does it introduce?

**Solution:**
Random undersampling retains all $100$ fraudulent transactions and randomly selects a smaller subset of legitimate transactions—for example, $500$ legitimate transactions—yielding a much more balanced $5{:}1$ training dataset of $600$ total rows. Training becomes considerably faster because there is far less data to process, and the classifier is forced to pay much stronger proportional attention to fraud patterns. However, the model deliberately discards $9{,}500$ real legitimate transactions ($95\%$ of normal behavioral diversity). Once deployed, it may misclassify completely normal legitimate patterns it never saw during training, potentially inflating false positives. $\blacksquare$

### SMOTE (Synthetic Minority Oversampling Technique)

> [!abstract] Definition: SMOTE (Synthetic Minority Oversampling Technique)
> **SMOTE** addresses class imbalance without removing any majority-class records by generating **new, synthetic minority-class examples** in the training set. Rather than creating exact duplicate copies of existing minority points, SMOTE identifies existing minority-class observations that are close neighbors in feature space and interpolates new synthetic points lying between them.

By synthesizing plausible intermediate minority points, SMOTE retains $100\%$ of your original real data—both majority and minority—while increasing minority representation during training. Its trade-off is that synthetic examples are mathematical interpolations rather than real observed events; if applied carelessly (especially in noisy or overlapping feature regions), SMOTE can fabricate cases that do not correspond to realistic real-world borrowers or transactions.

### Hybrid Resampling

Rather than choosing purely between undersampling and SMOTE, many practitioners combine both: applying moderate undersampling to trim an overwhelming excess of majority-class rows while simultaneously applying moderate SMOTE oversampling to boost the minority class, meeting halfway without suffering the extremes of either approach.

### Class Weighting (Model-Level Alternative)

There is a third, exceptionally clean technique that **does not touch the underlying dataset at all**: **class weighting**. Most standard financial classifiers—including logistic regression and tree-based ensembles—allow you to assign a higher loss penalty to misclassifications on the minority class during training (e.g., `class_weight="balanced"`). Conceptually, you instruct the optimization algorithm that missing a default or fraud hurts much more than misclassifying a normal case.

Class weighting avoids **both** the information loss of undersampling and the synthetic-artifact risks of SMOTE because the real observed dataset remains completely intact. For this reason, experienced practitioners very often **try class weighting first** as a clean, low-friction baseline before escalating to SMOTE or undersampling if minority-class performance still falls short.

| Technique | Level | Mechanism | Key Advantages | Key Risks / Trade-Offs | When to Prefer |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Random Undersampling** | Data-level | Randomly discards majority-class rows in training data | Faster training; forces strong minority attention | Discards genuine majority-class diversity $\to$ higher false positives in production | When majority-class data is truly massive and abundant |
| **SMOTE** | Data-level | Interpolates new synthetic minority points between neighboring minority rows | Retains $100\%$ of original majority and minority observations | Synthetic rows are not real observed events; can generate unrealistic cases if misused | Modest overall datasets where discarding majority records is costly |
| **Hybrid (Undersampling + SMOTE)** | Data-level | Moderately trims majority excess and moderately oversamples minority | Balances training speed, diversity retention, and synthetic volume | Requires tuning two resampling ratios | Very large, heavily imbalanced datasets |
| **Class Weighting** | Model-level | Increases training loss penalty for minority-class errors | Zero data loss; zero synthetic artifacts; effortless to implement | Alters predicted probability calibration (scores must not be read as raw true PDs without recalibration) | **Recommended first approach** before trying data-level resampling |

## The Golden Rule Against Resampling Data Leakage

Before running a single line of resampling code, internalize the single most important methodological rule of this module—a mistake that even experienced practitioners still make in the wild:

> [!warning] Critical Rule: Never Resample Before Splitting (Zero Data Leakage)
> Resampling (**SMOTE** or **undersampling**)—along with all data-dependent preprocessing steps such as median imputation and feature scaling—must be fitted and applied **strictly to the training data, strictly AFTER the train-test split**, and **NEVER to the test set** under any circumstances.

Why is resampling before splitting catastrophic? Suppose you run SMOTE across the full dataset and *then* split into training and test sets. Two fatal distortions happen simultaneously:

1. **Cross-Boundary Information Leakage:** SMOTE creates synthetic minority points by interpolating between pairs of nearby real minority points. When you split afterward, an original minority point can land in the training set while its synthetic child—sitting millimeters away in feature space—lands in the test set (or vice versa). The model effectively trains on near-copies of test observations, memorizing the test set rather than generalizing.
2. **Corrupted Test Distribution:** Evaluating a model on a resampled, artificially $50/50$-balanced test set no longer reflects real-world rarity ($2\%$–$5\%$ default or $<1\%$ fraud), grossly inflating precision and obscuring real false-alarm volume.

The resulting test metrics appear spectacular in the notebook while completely collapsing in live production. To enforce zero leakage programmatically, always wrap preprocessing, resampling, and classification inside an **`imblearn.pipeline.Pipeline`** (`ImbPipeline`), which automatically applies resampling *only* inside `.fit()` on training data (or training folds during cross-validation) and leaves validation and test sets completely untouched during scoring.

---

# 6.4 Experiential Learning: Predicting Early Default on Imbalanced BNPL Data (QuickPay Lab)

This section synthesizes the complete hands-on lab (`Week6_ELC_Starter.ipynb`, `data_dictionary.md`, `requirements.txt`, and `bnpl_loans.csv`), translating every theoretical concept from Sections 6.1–6.3 into an end-to-end credit risk workflow.

## Lab Scenario, Objectives, and Business Constraints

You step into the role of a **credit data scientist at *QuickPay***, a mobile-app buy-now-pay-later (BNPL) lender approving thousands of small short-term loans daily. Roughly **1 in 23 loans** ($\approx 4.35\%$, or roughly $4$ in $100$) ends up **$60+$ days past due within $90$ days of disbursement** (`default_90d == 1`).

QuickPay's risk team faces an asymmetric cost structure that is fixed as an external business input:
- **Missed default ($FN$):** $C_{FN} = \text{₹}9{,}000$ average direct loss after recoveries.
- **Wrongly flagged good customer ($FP$):** $C_{FP} = \text{₹}600$ in lost business margin.
- **Cost asymmetry ratio:** $C_{FN} / C_{FP} = 15{:}1$.

An intern previously built a baseline model reporting **$95.7\%$ accuracy**. Skeptical of that headline figure, the Head of Risk tasks you with four core deliverables:
1. **Diagnose** why the intern's accuracy figure is misleading and select business-aligned evaluation metrics.
2. **Apply and compare** class weighting, SMOTE, and random undersampling properly on a strictly untouched test set.
3. **Demonstrate empirically** how applying SMOTE before the train-test split leaks information and inflates reported performance.
4. **Justify** a final model, imbalance strategy, and cost-optimal decision threshold in a plain-language $150$–$250$ word executive recommendation—respecting QuickPay's constraint that **declined applicants must be given explainable reasons**.

**Technical Environment (`requirements.txt`):** Python $3.9+$ (verified identically across `scikit-learn>=1.2`, `imbalanced-learn>=0.10`, `pandas>=2.0`, `numpy>=1.24`, `matplotlib>=3.7`). Fixed `RANDOM_STATE = 42` ensures reproducibility across all splits, samplers, and cross-validation folds.

## Dataset Schema and Data Quality Nuances

The dataset `bnpl_loans.csv` contains **$12{,}000$ synthetic BNPL loans** (one row per loan; realistic in structure, containing no real customer PII).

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

The lab establishes clean, leak-free engineering patterns from the outset:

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

Two engineering details deserve special attention:
1. **Leak-free preprocessing:** Wrapping `SimpleImputer(strategy="median")` and `StandardScaler()` inside `make_prep()` ensures that the median income used to impute missing `monthly_income` values—and all scaling means/standard deviations—are estimated strictly on `X_train` (or each CV training fold), never absorbing test-set information.
2. **Safe resampling via `ImbPipeline`:** Using `from imblearn.pipeline import Pipeline as ImbPipeline` with steps `[("prep", make_prep()), ("sampler", ...), ("clf", ...)]` guarantees that `SMOTE` or `RandomUnderSampler` executes *exclusively* during `.fit()` on training data and is bypassed automatically when calling `.predict_proba(X_test)`.

## Step-by-Step Lab Workflow and Analytical Takeaways

### Step 1: Stratified Split and Locking the Test Set

We load `bnpl_loans.csv`, inspect its shape ($12{,}000 \times 14$) and target prevalence ($\approx 4.3\%$ defaults), separate `X` (`NUM_COLS + CAT_COLS`, excluding `customer_id`) and `y` (`default_90d`), and create a **stratified $75/25$ train-test split** (`stratify=y, random_state=42`):

```python
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, stratify=y, random_state=RANDOM_STATE
)
```

Immediately after splitting, we verify that `y_train.mean()` and `y_test.mean()` are virtually identical, and **lock the test set**—using it solely for final reporting, never for feature selection, model comparison, or tuning.

- **Key Analytical Takeaway (Question 1):** Stratifying preserves the exact $\sim 4.3\%$ minority rate across train ($9{,}000$ rows) and test ($3{,}000$ rows). Under a purely random split on rare events, sampling variance could allocate noticeably more or fewer defaults to the test set, making test precision, recall, and expected cost estimates noisy and non-representative of the true portfolio.

### Step 2: Auditing the Intern's Baseline Model

We fit a plain `Pipeline([("prep", make_prep()), ("clf", LogisticRegression(max_iter=2000))])` on `X_train, y_train`, score `X_test` using `pipe.predict_proba(X_test)[:, 1]`, and evaluate at the default threshold $0.5$ alongside the confusion matrix and a trivial "predict nobody defaults" baseline.

- **Key Analytical Takeaway (Question 2):** Because roughly $1$ in $23$ loans defaults ($\approx 4.35\%$), a trivial classifier that predicts `0` ("No Default") for every applicant automatically achieves $1 - \frac{1}{23} \approx 95.65\%$ ($\approx 95.7\%$) accuracy while catching **$0\%$ of defaults**! At the default $0.5$ cutoff, the intern's unweighted logistic regression flags very few loans, yielding nearly identical $\sim 95.7\%$ accuracy precisely because it misses the overwhelming majority of actual defaulters (extremely low recall). Even if its underlying ranking ability (AUC and KS) is genuinely above random, operating it as-is at threshold $0.5$ fails the business objective completely.

### Step 3: Choosing Business-Aligned Evaluation Metrics

Using `evaluate()`, we inspect AUC, KS, PR-AUC, precision, recall, and `% flagged` on the baseline, comparing **PR-AUC** directly against the baseline default rate ($\approx 0.043$, which is the PR-AUC of a random no-skill classifier).

- **Key Analytical Takeaway (Question 3):**
  - **Metrics to rely on:** **AUC-ROC** (threshold-independent global ranking for comparing models), **KS statistic** (peak separation between defaulters and non-defaulters), **PR-AUC** (minority-class precision-recall quality relative to the $\sim 4.3\%$ baseline), and—at the operating cutoff—**Recall, Precision, and Expected Rupee Cost per $1{,}000$ applicants** tied directly to $C_{FN} = \text{₹}9{,}000$ and $C_{FP} = \text{₹}600$.
  - **Metric to set aside:** **Plain accuracy**, because it is dominated by the $95.7\%$ non-default majority and actively rewards missing rare, $\text{₹}9{,}000$ defaults.

### Step 4: Comparing Imbalance Remedies on an Untouched Test Set

Using `ImbPipeline` fitted strictly on `(X_train, y_train)` and scored on the untouched `(X_test, y_test)` at threshold $0.5$, we compare four logistic regression variants side by side:
1. **Baseline LR:** `LogisticRegression(max_iter=2000)` (no imbalance handling).
2. **Class Weighting:** `LogisticRegression(max_iter=2000, class_weight="balanced")`.
3. **SMOTE:** `ImbPipeline([("prep", make_prep()), ("smote", SMOTE(random_state=42)), ("clf", LogisticRegression(max_iter=2000))])`.
4. **Random Undersampling:** `ImbPipeline([("prep", make_prep()), ("under", RandomUnderSampler(random_state=42)), ("clf", LogisticRegression(max_iter=2000))])`.

- **Key Analytical Takeaway (Question 4 — Why Recall/Precision Jump While AUC/KS Barely Move):** When you inspect the comparison table, a striking pattern emerges: **recall shoots up dramatically** (and precision drops while `% flagged` rises) under class weighting, SMOTE, and undersampling at threshold $0.5$, yet **AUC-ROC and KS barely change relative to the baseline!** Why? Because for a linear classifier like logistic regression, balancing class priors (whether by upweighting minority errors, oversampling minority rows, or undersampling majority rows) primarily **shifts the model's intercept upward**, inflating all predicted probabilities toward a $50/50$ prior without drastically altering the relative feature weights that *rank* riskier borrowers above safer ones. Since AUC and KS depend only on rank ordering, they remain nearly invariant—whereas threshold-dependent metrics at $\tau = 0.5$ change dramatically because far more applicants now exceed $0.5$.

### Step 5: Deliberate Data-Leakage Experiment (SMOTE Before Split)

To see data leakage with our own eyes, we intentionally run a colleague's flawed suggestion using `HistGradientBoostingClassifier(random_state=42)`:
- **Leaky workflow:** Fit `make_prep()` on the *entire* dataset `X`, transform it, apply `SMOTE(random_state=42)` to the *entire* dataset, *then* perform a stratified $75/25$ split, train `HistGradientBoostingClassifier`, and evaluate on the resampled test split.
- **Correct workflow:** Build `ImbPipeline([("prep", make_prep()), ("smote", SMOTE(random_state=42)), ("clf", HistGradientBoostingClassifier(random_state=42))])`, fit strictly on `X_train, y_train`, and evaluate on the original untouched `X_test, y_test`.

- **Key Analytical Takeaway (Question 5):** In the leaky workflow, reported AUC, KS, precision, and recall skyrocket to deceptively optimistic levels compared to the honest pipeline. Two mechanisms drive this mirage:
  1. **Cross-split synthetic leakage:** SMOTE interpolates synthetic defaulters between nearby real defaulters *before* the split, so near-identical parent/child minority observations end up on opposite sides of the train-test boundary—allowing a flexible tree ensemble (`HistGradientBoostingClassifier`) to memorize test-set neighborhoods. (Preprocessing median/scaling statistics also leak across the split.)
  2. **Artificial test-set balance:** The leaky test set is $50\%$ defaults instead of the real $4.3\%$, artificially inflating precision and hiding real false-alarm rates.
  
  Only the **correct `ImbPipeline` result on untouched `X_test`** is trustworthy; to explain this to a colleague mesmerized by the higher leaky score, point out that the first workflow allowed the model to peek at synthetic twins of the exam answers and graded it on an imaginary $50\%$-default portfolio that does not exist at QuickPay.

### Step 6: Model Selection via Stratified Cross-Validation and Explainability

To choose between **Logistic Regression** and **Histogram Gradient Boosting** (both with `class_weight="balanced"`) *without peeking at the test set*, we evaluate both pipelines using **5-fold stratified cross-validation on `X_train, y_train` only**:

```python
cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=RANDOM_STATE)
cv_auc = cross_val_score(pipe, X_train, y_train, cv=cv, scoring="roc_auc")
```

We compare both the **mean CV AUC** and **standard deviation across folds** (stability), and we extract the trained logistic regression coefficients aligned with `pipe.named_steps["prep"].get_feature_names_out()` to inspect which standardized features push default risk up (positive coefficients, e.g., `prior_late_payments`, high `credit_limit_utilisation_pct`, `loan_amount`) or down (negative coefficients, e.g., `prior_loans_repaid`, `account_age_months`, higher `monthly_income`). Only after finalizing our choice do we fit the chosen model on full `X_train` and evaluate it once on `X_test`.

- **Key Analytical Takeaway (Question 6):** Model selection weighs three dimensions simultaneously: (1) cross-validated discriminative power (mean AUC), (2) fold-to-fold stability (low CV standard deviation), and (3) **regulatory/customer explainability**. If Logistic Regression achieves comparable (or superior) CV AUC and stability to Gradient Boosting, it wins decisively because its additive coefficients map directly into transparent, auditable adverse-action reasons for declined QuickPay applicants without needing post-hoc approximations. (Even if Gradient Boosting held a slight AUC edge, the team would have to judge whether that marginal gain justifies losing inherent transparency and adding SHAP/governance overhead.)

### Step 7: Cost-Based Threshold Optimization and Break-Even Probability

Using the final model's test-set scores, we sweep candidate thresholds $\tau \in [0.05, 0.95]$ and compute the **expected business cost per $1{,}000$ applicants** at every cutoff:

$$
\text{Expected Cost per } 1{,}000(\tau) = \frac{FN(\tau) \times \text{₹}9{,}000 + FP(\tau) \times \text{₹}600}{N_{\text{test}}} \times 1{,}000
$$

We benchmark the cost curve against two extreme trivial policies:
- **Approve Everyone (flag nobody):** Every true defaulter becomes an $FN$ ($FP = 0$), incurring an expected cost of approximately $\text{default rate} \times 1{,}000 \times \text{₹}9{,}000$ ($\approx 43.5 \times \text{₹}9{,}000 \approx \text{₹}3{,}91{,}300$ per $1{,}000$ applicants).
- **Decline Everyone (flag everyone):** Every good borrower becomes an $FP$ ($FN = 0$), incurring an expected cost of approximately $(1 - \text{default rate}) \times 1{,}000 \times \text{₹}600$ ($\approx 956.5 \times \text{₹}600 \approx \text{₹}5{,}73{,}900$ per $1{,}000$ applicants).

Plotting expected cost per $1{,}000$ against $\tau$ yields a U-shaped curve whose minimum identifies the cost-optimal threshold $\tau^*$, sitting well below the cost of either trivial policy.

> [!example] Example: Bayes-Optimal Break-Even Default Probability for QuickPay
> Suppose a credit model outputs **perfectly calibrated** default probabilities $p = P(\text{default} \mid x)$. Given QuickPay's fixed error costs ($C_{FN} = \text{₹}9{,}000$ for a missed default and $C_{FP} = \text{₹}600$ for wrongly flagging a good customer), derive the exact break-even default probability $p^*$ above which flagging an applicant reduces expected cost. Then explain why the optimal cutoff on a `class_weight="balanced"` model's raw scores differs from $p^*$, and how threshold choice responds if business costs change.

**Solution:**
Compare the expected cost of the two possible actions for an applicant with true default probability $p$:
- **Do not flag (approve):** If the applicant defaults (probability $p$), QuickPay loses $C_{FN} = \text{₹}9{,}000$; if they repay (probability $1 - p$), the error cost is $0$. Thus, $\mathbb{E}[\text{Cost} \mid \text{Approve}] = 9{,}000\,p$.
- **Flag (decline / limit):** If the applicant is actually a good customer (probability $1 - p$), QuickPay loses $C_{FP} = \text{₹}600$ in margin; if they would have defaulted, the error cost is $0$. Thus, $\mathbb{E}[\text{Cost} \mid \text{Flag}] = 600(1 - p)$.

Flagging is economically worthwhile whenever its expected cost does not exceed the expected cost of approving:

$$
\begin{aligned}
600(1 - p) &\le 9{,}000\,p \\
600 &\le 9{,}600\,p \\
p &\ge \frac{C_{FP}}{C_{FN} + C_{FP}} = \frac{600}{9{,}000 + 600} = \frac{600}{9{,}600} = 0.0625 \; (6.25\%)
\end{aligned}
$$

Thus, for a **perfectly calibrated** model, any applicant with an estimated default probability $p \ge 6.25\%$ should be flagged—far lower than the arbitrary $0.50$ default!

Now consider what a score from a **`class_weight="balanced"`** model actually means: by upweighting minority defaults so both classes carry equal total weight during training, the model behaves as if the portfolio base rate were $50\%$ rather than $4.35\%$. Its output score is therefore an **uncalibrated risk-ranking score** (monotonically inflated relative to true posterior probability via Bayes' odds shift), *not* a true default probability. Consequently, the optimal cutoff $\tau^*$ on class-weighted scores lands much higher (often near or slightly above $0.50$) than $0.0625$, even though both cutoffs correspond to the same underlying risk quantile! Finally, because $p^* = \frac{C_{FP}}{C_{FN} + C_{FP}}$ depends directly on the cost ratio, **the chosen threshold will not remain optimal if business costs change**: higher recovery rates (lower $C_{FN}$) or richer customer margins (higher $C_{FP}$) raise $p^*$ (requiring a stricter flagging threshold), whereas worsening default losses lower $p^*$. $\blacksquare$

### Step 8 and Pre-Production Reflection

The lab concludes with two critical real-world discipline exercises:
- **Executive Recommendation ($150$–$250$ words to the Head of Risk):** Must communicate plainly without ML jargon: (1) recommended model and imbalance strategy (e.g., class-weighted Logistic Regression for strong discrimination, zero synthetic artifacts, and direct applicant explainability), (2) chosen decision threshold, (3) concrete operational impact (share of applicants flagged, share of defaults caught, expected rupee cost per $1{,}000$ loans compared with the intern's baseline and "approve everyone"), and (4) **at least two honest limitations**—such as reliance on synthetic/historical static data, uncalibrated scores from class weighting unless recalibrated, missing self-reported income concentrated among gig workers, sensitivity to fixed cost assumptions ($\text{₹}9{,}000 / \text{₹}600$), and the fact that the threshold itself was evaluated on the test set (warranting validation-set tuning in production).
- **Pre-Production Readiness Checks (Reflection):** Before letting any credit model touch real customers, a responsible risk team must verify:
  1. **Out-of-time validation** across newer loan vintages to confirm stability under macroeconomic drift.
  2. **Threshold selection on a separate validation set** (not the test set) to avoid slight threshold overfitting.
  3. **Fairness and non-discrimination audits** across segments (e.g., `employment_type`, `city_tier`, `age`, `device_type`).
  4. **Probability calibration** if downstream systems require true default probabilities (e.g., for pricing or provisioning) rather than just rank scores.
  5. **Adverse-action reason-code mapping**, **shadow-mode testing**, **human-in-the-loop manual review workflows**, and **ongoing drift/PSI monitoring** in production.

> [!summary] Module 6 Synthesis
> Supervised learning in finance begins by distinguishing continuous **regression** from discrete **classification**, recognizing that tabular financial data demands domain-aware feature engineering (handling non-stationarity, splits, ratios, and noise). Algorithm selection extends well beyond accuracy to **interpretability**, latency, data volume, maintainability, and **governance**—making logistic regression a cornerstone in regulated lending, complemented (not wholly replaced) by post-hoc tools like SHAP. Because class imbalance ($2\%$–$5\%$ default, $<1\%$ fraud) is a structural feature of finance, plain accuracy fails; honest evaluation pairs threshold-independent metrics (**AUC-ROC**, **KS**, **PR-AUC**) with confusion matrices and **cost-based threshold optimization**. Finally, whether handling imbalance via **class weighting**, **SMOTE**, or **undersampling**, every preprocessing and resampling transformation must occur strictly *inside the training split* (via `ImbPipeline`) on a **stratified** partition to prevent catastrophic data leakage.

---

# Skeleton Index

## 6.1 Supervised Learning Foundations and Algorithm Selection in Finance

### Supervised vs. Unsupervised Learning and Traditional Programming

**Traditional Programming vs. Machine Learning**
- Contrast deterministic rule-based programming with machine learning in terms of how decision logic is produced and why traditional rules break down on complex financial data.

**Supervised vs. Unsupervised Learning**
- Define supervised learning and explain the specific role of labels during training and train-test evaluation.
- Contrast supervised learning with unsupervised learning and give financial examples of each.
- Explain why most core applied modeling problems in finance fall under supervised learning.

**Worked Example: Supervised Learning in Retail Credit Evaluation**
- A bank holds historical records of past loan applicants, including each applicant's annual salary, existing debt obligations, three-year income tax return (ITR) filing history, income growth trend, and whether the borrower ultimately defaulted. Suppose a new applicant earns $\$50{,}000$ annually, carries zero existing debt, has filed ITRs for the past $3$ consecutive years, and exhibits consistent income growth. Explain how a supervised learning model evaluates this applicant.

### Regression vs. Classification

**Definitions and Distinctions**
- Define a regression problem, state its typical financial use cases, and name the standard error metrics used to evaluate it (including how they weight large errors differently).
- Define a classification problem, distinguish between binary and multi-class classification, and state typical financial use cases for each.
- Compare regression and classification across target structure, notion of closeness, evaluation metrics, and finance applications.

**Worked Example: Dual Framing of Credit Card Monthly Spending**
- A retail bank wants to model how customers will use their credit cards over the coming month using historical transaction and account data. Compare how the exact same underlying spending behavior can be formulated as (a) a regression problem and (b) a binary classification problem, and explain the structural relationship between the two framings.

### Domain-Specific Feature Engineering Realities in Finance

**Tabular Data and Failure Modes**
- Explain why feature engineering drives the majority of model performance ("alpha") in tabular financial data compared to unstructured domains.
- Explain how non-stationarity, corporate actions (such as stock splits and face-value changes), market noise, and exogenous shocks disrupt naive financial ML pipelines.

**Worked Example: The Stock Split and Face Value Trap in Raw Price Features**
- Suppose an analyst builds an equity return model using raw historical closing prices of State Bank of India (SBI) without adjusting for corporate actions. In $2020$, SBI's face value is $\text{₹}10$ and its stock trades at $\text{₹}2{,}000$, so an investor deploying $\text{₹}1{,}00{,}000$ acquires $50$ shares. In $2021$, the company executes a $1{:}5$ stock split, reducing the face value to $\text{₹}2$ (each share splits into $5$ shares). By $2026$, the stock trades at $\text{₹}958$. Determine the investor's actual economic outcome and explain the implication for financial feature engineering.

**Four Pillars of Financial Feature Engineering**
- Enumerate the four pillars of financial feature engineering and provide concrete examples of features or ratios within each pillar (including why accounting ratios are needed to compare firms of different sizes).

### Choosing the Right Algorithm in Finance

**Algorithm Families**
- Compare linear/logistic regression, tree-based ensembles (decision trees, random forests, gradient boosting), and neural networks across non-linear pattern capacity, data volume requirements, and inherent interpretability.

**Selection Factors Beyond Raw Accuracy**
- Enumerate and explain the practical factors beyond predictive accuracy that govern algorithm choice in financial deployment (interpretability, speed/latency, data requirements, maintainability, and model governance/auditability).

**Interpretability in Regulated Finance**
- Explain why interpretability carries far higher stakes in finance than in industries such as product recommendations, citing regulatory, operational, non-discrimination, and auditability obligations.

**Worked Example: Production Algorithm Selection for Bank Loan Approval**
- You are an engineering manager at a regulated retail bank building an automated loan approval system. Two technical leads present competing prototypes evaluated on historical loan data: Option A is a Logistic Regression model with slightly lower raw predictive accuracy; Option B is a Neural Network model with higher raw predictive accuracy. Determine which model the bank should deploy into production and justify your choice across institutional and regulatory criteria.

**Post-Hoc Explainability (SHAP)**
- Define SHAP (SHapley Additive exPlanations) and describe how it bridges predictive accuracy and explainability.
- Evaluate the role of post-hoc explainability tools relative to inherently interpretable models in high-stakes, heavily regulated financial use cases.

## 6.2 Classification Model Evaluation and Business Trade-Offs

### The Accuracy Paradox on Imbalanced Financial Data

**Limitations of Plain Accuracy**
- Explain why plain accuracy is misleading on imbalanced financial datasets.

**Worked Example: The $95\%$-Accurate Useless Credit Model**
- A loan dataset contains $5\%$ actual defaulters and $95\%$ non-defaulters. Evaluate the accuracy and real business value of a trivial classifier that ignores all borrower features and predicts "No Default" for every single applicant.

### The Confusion Matrix Foundation

**Matrix Structure and Core Rates**
- Define the four cells of a binary confusion matrix ($TP$, $TN$, $FP$, $FN$) with financial examples for each.
- State the formulas for Accuracy, True Positive Rate ($TPR$ / Recall), False Positive Rate ($FPR$), and Precision in terms of $TP, TN, FP, FN$.
- Explain why direct inspection of the confusion matrix at the production threshold remains essential even when summary metrics are reported.

### Threshold-Independent Discrimination Metrics: AUC-ROC and KS Statistic

**ROC Curve and AUC-ROC**
- Define the ROC curve and AUC-ROC, state the interpretation of its boundary values, and explain why threshold independence is valuable during model development.

**Kolmogorov-Smirnov (KS) Statistic**
- Define the KS statistic both conceptually and mathematically, and explain why it is heavily favored specifically in credit risk modeling.

**Complementary Usage**
- Compare AUC-ROC, the KS statistic, PR-AUC, and the confusion matrix in terms of what each measures and how credit risk teams combine them in practice.

### Precision, Recall, and the $F_1$ Score

**Definitions and Trade-Off Mechanism**
- Define precision, recall, and the $F_1$ score, and explain why $F_1$ uses the harmonic mean rather than a simple arithmetic average.
- Analyze the effect of lowering versus raising the decision threshold $\tau$ on precision and recall, explaining the underlying mechanism.

### Asymmetric Error Costs and Cost-Based Threshold Selection

**Context-Dependent Asymmetry and Human-in-the-Loop**
- Contrast error-cost asymmetries in payment fraud detection versus credit underwriting (carefully noting how defining the positive class as "Approve" versus "Flag Default" affects which cell represents which error).
- Explain the role of human-in-the-loop manual review in financial services and how it shapes false-positive costs.

**Cost-Based Threshold Optimization**
- Formulate the cost-based threshold selection objective in terms of error counts and error costs, and explain its organizational benefits over optimizing purely statistical metrics or using a default cutoff.

**Worked Example: Cost-Based Threshold Thinking in Fraud and Credit Default**
- Compare two financial classification deployments where the positive class ($y = 1$) represents the adverse event: (1) Payment Fraud, where each missed fraud ($FN$) costs $\text{₹}8{,}000$ and each false alert ($FP$) costs $\text{₹}50$; and (2) Credit Default with Manual Review, where each missed default ($FN$) costs $\$10{,}000$ and each false positive ($FP$) triggers a manual review costing $\$150$. Analyze the cost asymmetry in each case and determine how the classification threshold $\tau$ should be adjusted relative to a neutral threshold.

## 6.3 Class Imbalance in Finance and Resampling Strategies

### Why Class Imbalance Is a Structural Reality of Finance

**Economic and Behavioral Causes**
- Explain why class imbalance in credit default and payment fraud is a structural feature of finance rather than a data quality or sampling error.
- Identify major financial classification domains where class imbalance occurs and compare their relative rarity.

### How Imbalance Disrupts Model Training and Data Splitting

**Training Bias and Stratified Splitting**
- Explain the mechanism by which class imbalance degrades minority-class learning during standard model training.
- Identify the pitfall of purely random train-test splitting on imbalanced datasets and define stratified splitting as the standard remedy.

### Two Complementary Categories of Remedies

**Data-Level vs. Model-Level Responses**
- Distinguish between data-level techniques and model/evaluation-level techniques for handling class imbalance, and explain how practitioners combine them.

### Concrete Techniques: Undersampling, SMOTE, Hybrid Resampling, and Class Weighting

**Random Undersampling**
- Explain how random undersampling works, its benefits, its key risk upon deployment, and when it is appropriate.

**Worked Example: Undersampling a Transaction Fraud Training Set**
- Suppose a training set contains $10{,}000$ legitimate transactions and $100$ fraudulent transactions. Demonstrate how random undersampling rebalances this training set (e.g., retaining $500$ legitimate transactions alongside all fraud cases) and evaluate the specific trade-offs introduced.

**SMOTE, Hybrid Resampling, and Class Weighting**
- Define SMOTE, explain how it differs from simple duplication of minority records, and evaluate its advantages and risks.
- Explain how hybrid resampling combines undersampling and SMOTE.
- Define class weighting, compare it against SMOTE and undersampling across data retention and artifact risk, and state practical guidance on which technique to attempt first.

### The Golden Rule Against Resampling Data Leakage

**Leakage Mechanism and Pipeline Safeguards**
- State the strict rule governing when and where resampling and preprocessing must be applied relative to the train-test split.
- Explain the two mechanisms by which resampling before splitting produces misleadingly inflated test metrics.
- Explain how `imblearn.pipeline.Pipeline` (`ImbPipeline`) enforces zero leakage programmatically.

## 6.4 Experiential Learning: Predicting Early Default on Imbalanced BNPL Data (QuickPay Lab)

### Lab Scenario, Dataset Schema, and Pipeline Architecture

**QuickPay Case Setup and Schema**
- Summarize the QuickPay BNPL business context, target definition, fixed error-cost parameters, explainability constraint, and intentional data quality challenges in `bnpl_loans.csv`.
- Describe the preprocessing architecture (`make_prep()`) and explain why imputation and scaling must be placed inside a pipeline alongside `ImbPipeline`.

### Step-by-Step Lab Tasks and Analytical Questions

**Step 1 — Stratified Split & Test-Set Lock**
- Partition `bnpl_loans.csv` into a stratified $75/25$ train-test split (`random_state=42`) excluding `customer_id`, and lock the test set. Answer: *Why did we stratify the split, and what could go wrong with a purely random split on a dataset with a default rate this low?*

**Step 2 — Auditing the Intern's Baseline**
- Fit a plain logistic regression pipeline on training data only, evaluate it on the test set at threshold $0.5$, inspect the confusion matrix, and compute the accuracy of a "predict nobody defaults" model. Answer: *The intern reports $95.7\%$ accuracy. Is this model any good? Use the computed numbers to explain.*

**Step 3 — Metric Selection**
- Compute AUC, KS, and PR-AUC for the baseline and compare PR-AUC against the baseline default rate. Answer: *Which metrics will you rely on, which will you set aside, and why? Link your answer directly to the business costs.*

**Step 4 — Comparing Imbalance Remedies**
- Fit and compare Baseline Logistic Regression, Class Weighting (`class_weight="balanced"`), SMOTE, and Random Undersampling inside `ImbPipeline` on the untouched test set at threshold $0.5$. Answer: *Analyze what changed and what did not across AUC, KS, recall, and precision, and explain the mechanism behind the observed difference.*

**Step 5 — Deliberate Data-Leakage Experiment**
- Compare a leaky workflow (fitting `make_prep()` and `SMOTE` on full `X` before a $75/25$ split and training `HistGradientBoostingClassifier`) against the leak-free `ImbPipeline` workflow evaluated on untouched `X_test`. Answer: *Analyze what happens to reported performance under pre-split SMOTE, explain the underlying mechanism, state which result to trust, and explain it clearly to a colleague.*

**Step 6 — Model Selection via Cross-Validation and Interpretability**
- Compare class-weighted Logistic Regression and class-weighted `HistGradientBoostingClassifier` using 5-fold stratified cross-validation (`scoring="roc_auc"`) strictly on training data, then inspect logistic regression coefficients via `get_feature_names_out()`. Answer: *Recommend a model considering predictive performance, fold stability, and explainability to declined applicants.*

**Step 7 — Cost-Based Threshold Optimization & Break-Even Probability**
- Sweep decision thresholds $\tau \in [0.05, 0.95]$ on the final model's test scores, compute expected cost per $1{,}000$ applicants given $C_{FN} = \text{₹}9{,}000$ and $C_{FP} = \text{₹}600$, and benchmark against "approve everyone" and "decline everyone".
- Worked Problem: *Suppose a credit model outputs perfectly calibrated default probabilities $p = P(\text{default} \mid x)$, with $C_{FN} = \text{₹}9{,}000$ for a missed default and $C_{FP} = \text{₹}600$ for wrongly flagging a good customer. Derive the exact break-even default probability $p^*$ that makes flagging worthwhile. Then explain what a score from a class-weighted model actually represents, how its optimal threshold compares with $p^*$ and $0.5$, and how the optimal threshold responds if business costs change.*

**Step 8 & Pre-Production Reflection**
- Outline the essential components, operational metrics, and honest limitations required in a jargon-free $150$–$250$ word recommendation to QuickPay's Head of Risk.
- Enumerate the key pre-production validation, fairness, calibration, and monitoring checks required before deploying a credit risk model to real customers.
