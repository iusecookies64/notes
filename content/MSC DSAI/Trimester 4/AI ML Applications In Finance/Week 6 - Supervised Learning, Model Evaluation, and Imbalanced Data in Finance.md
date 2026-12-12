In Week 5, we learned how financial datasets are sourced, governed, audited, and transformed into clean, point-in-time features. Having built that data foundation, Week 6 launches our supervised machine learning journey—the predictive engine behind nearly every production model in modern finance, from retail loan underwriting and payment fraud detection to asset forecasting. Yet the moment an MSc data scientist steps from benchmark ML competitions into a regulated financial institution, familiar habits begin to break down. Maximizing plain accuracy can endorse a model that misses $100\%$ of loan defaults; deploying the highest-AUC deep neural network can violate banking law; and applying SMOTE before a train-test split can conjure spectacular notebook scores that implode the day the model touches live customer money.

This week establishes the financial modeling discipline that prevents those failures across four connected stages. In **Section 6.1**, we frame supervised financial tasks, unpack why tabular financial data behaves so differently from images or text, and see why legal accountability—not raw accuracy alone—governs algorithm selection. **Section 6.2** replaces generic classification metrics with banking's native evaluation language—AUC-ROC, the credit-risk Gini coefficient, the Kolmogorov–Smirnov (KS) statistic, and cost-based threshold optimization grounded in asymmetric rupee or dollar error costs. **Section 6.3** tackles finance's permanent structural class imbalance, explaining how resampling distorts predicted probability calibration and enforcing the golden rule against resampling data leakage. Finally, **Section 6.4** puts the entire toolkit to work in an end-to-end Buy Now, Pay Later (BNPL) early-default lab for QuickPay, turning code and statistical scores into an executive risk recommendation.

# 6.1 Supervised Learning Foundations and Algorithm Selection in Finance

Every applied financial modeling vertical we will build across the rest of the course rests on three foundational pillars: framing the learning problem accurately, engineering tabular features that respect financial reality, and choosing an algorithm whose governance profile matches the regulatory stakes of the decision. Let us start by anchoring how supervised learning replaces rigid legacy banking software—and where its boundaries lie.

## Supervised vs. Unsupervised Learning and Traditional Programming

What fundamentally separates machine learning from conventional financial software? In traditional enterprise programming (such as deterministic Java-based core banking systems), engineers explicitly encode business policies as rigid `if / else if / else` control flows: if condition $A$ holds, execute action $X$; otherwise execute action $Y$. Deterministic rules work reliably when decision logic is compact, linear, and slow-changing (such as enforcing a statutory minimum borrower age), but modern financial institutions operate under massive data volume, velocity, variety, and non-linear pattern complexity. Catching fraudulent card swipes among millions of daily payments or pricing **credit risk**—the risk that a borrower fails to repay borrowed principal or interest on schedule—across dozens of interacting behavioral variables cannot be captured exhaustively by hand-crafted conditional trees.

Machine learning inverts this workflow. Rather than hand-coding rules and feeding in data to obtain outputs, we supply historical inputs $x$ and—in supervised settings—observed outcomes $y$ to a learning algorithm so it estimates an underlying mathematical mapping $y \approx f(x)$ directly from data. As borrower profiles or transaction behaviors shift, the learned function adjusts its predictions systematically rather than waiting for an engineer to patch another `if` branch.

> [!abstract] Definition: Supervised Learning
> **Supervised learning** is a machine learning paradigm in which a model learns a mapping from input features $x$ to a target outcome $y$ using **labelled historical examples**, where the true answer (the **label** or **target**) is already known. During training, the model iteratively compares its predictions $\hat{y}$ against the known true labels $y$ and adjusts its internal parameters to minimize the discrepancy between them, so that it can generalize to predict outcomes for new, previously unseen data.

In standard production workflows, we partition our labelled dataset into a **training set** and a **test set**—commonly in a $70/30$ or $80/20$ split (or $75/25$ in this week's lab), though as we will see later, financial time series and credit portfolios often require strict temporal (out-of-time) splits rather than purely random shuffles so future macroeconomic regimes never leak into training. During training, the model sees both inputs and labels and learns decision boundaries; during testing, we evaluate its predictions on held-out features against the true outcomes to measure real generalization.

By contrast, **unsupervised learning** operates on **unlabelled data**, where no ground-truth target $y$ exists. Instead of matching historical outcomes, an unsupervised algorithm searches autonomously for latent structure, clusters, or anomalies in raw inputs—for instance, grouping financial news articles into thematic topics, building similarity-based product recommendations, or flagging unusual clusters in unlabelled transaction logs. While unsupervised methods play valuable supporting roles in exploratory surveillance and anomaly discovery, almost all core revenue- and risk-bearing production models in credit risk, fraud detection, and asset forecasting fall under **supervised learning**. The reason is institutional: financial systems automatically generate auditable historical labels every day—which borrowers defaulted, which card charges were confirmed as fraud via customer disputes, and how security prices actually moved.

Before walking through our first example, notice a crucial **overloaded term** that trips up CS students entering finance: **default**. In software engineering, a *default* is simply a preset fallback parameter (like `threshold=0.5`). In finance, **default** means a borrower has broken their contractual promise to repay a debt—typically by failing to pay scheduled installments beyond a formal grace period (such as $60+$ or $90+$ days overdue). Similarly, in Indian retail lending, you will frequently encounter **ITRs (Income Tax Returns)**—official annual income declarations filed with India's tax authority; banks treat consecutive years of ITR filings as hard-to-forge third-party verification of income stability, especially for applicants without corporate payslips.

> [!example] Example: Supervised Learning in Retail Credit Evaluation
> A bank holds historical records of past loan applicants, including each applicant's annual salary, existing debt obligations, three-year income tax return (ITR) filing history, income growth trend, and whether the borrower ultimately defaulted. Suppose a new applicant earns $\$50{,}000$ annually, carries zero existing debt, has filed ITRs for the past $3$ consecutive years, and exhibits consistent income growth. How does a supervised learning model evaluate this applicant?

**Solution:**
Because the bank possesses historical applicant profiles paired with known repayment outcomes (default vs. non-default), the dataset is labelled and directly suited to supervised learning. During training, the algorithm examines thousands of past borrowers across comparable income brackets, debt loads, and filing histories, learning a mathematical relationship between those attributes (salary level, debt burden, ITR consistency, and income trajectory) and realized default. When the new applicant's feature vector arrives during **underwriting**—the bank's formal vetting process before approving and funding a loan—the trained model passes those inputs through its learned function and infers a very low likelihood of default, grounded empirically in how historically similar borrowers repaid. $\blacksquare$

## Regression vs. Classification

Once you confirm that a financial task is supervised, the immediate structural decision is whether to formulate it as a **regression** problem or a **classification** problem. You already know the mathematical difference from general ML, so focus here on how that choice maps directly onto financial decisions—credit limits, loan sizing, approvals, and risk tiers—and why the two framings are often two halves of the same banking pipeline.

> [!abstract] Definition: Regression Problem
> A **regression problem** is a supervised learning task in which the model predicts a **continuous numerical value** $\hat{y} \in \mathbb{R}$ along an open or bounded numerical scale. There is no fixed, finite set of discrete categories, and numerical closeness to the observed target $y$ is directly meaningful and measurable.

In finance, classic regression applications include forecasting how many rupees a customer will spend on a credit card next month, predicting a stock's future price, or estimating the maximum loan amount an applicant qualifies for. Because numerical distance directly reflects monetary error—predicting $\text{₹}12{,}500$ when true spend is $\text{₹}12{,}000$ is vastly closer to economic reality than predicting $\text{₹}40{,}000$—regression models are evaluated with magnitude-based error metrics such as **Mean Squared Error (MSE)** and **Mean Absolute Error (MAE)**:

$$
\text{MSE} = \frac{1}{N} \sum_{i=1}^{N} (y_i - \hat{y}_i)^2, \qquad \text{MAE} = \frac{1}{N} \sum_{i=1}^{N} |y_i - \hat{y}_i|
$$

Here $N$ is the number of evaluated observations (accounts, loans, or trading days), $y_i$ is the actual realized financial figure for observation $i$, $\hat{y}_i$ is the model's prediction, and $(y_i - \hat{y}_i)$ is the residual error in currency units. Both metrics average prediction misses across the portfolio, but they imply different risk tolerances: MAE weights every rupee of error linearly, whereas MSE squares each residual and therefore penalizes rare, massive misses—such as wildly misestimating the spend or exposure of a high-net-worth borrower—disproportionately heavily. As either metric falls toward $0$, forecasts hug realized values more tightly; as they rise, dollar-denominated planning errors widen.

> [!abstract] Definition: Classification Problem
> A **classification problem** is a supervised learning task in which the model assigns each input observation to one of a **fixed, discrete set of predefined categories** (classes).
> - **Binary classification:** Exactly $2$ possible classes (e.g., default vs. no default, fraudulent vs. legitimate transaction, spam vs. non-spam email).
> - **Multi-class classification:** More than $2$ mutually exclusive classes (e.g., assigning a loan applicant to Low, Medium, or High risk tiers).

Binary classification is by far the workhorse framing across credit underwriting and payment fraud detection. Because the operational outcome is discrete (approve vs. decline, block vs. allow) rather than a continuous currency amount, error-magnitude metrics like MSE or MAE cannot capture what matters; instead, financial teams rely on confusion matrices, ranking separation metrics, and asymmetric monetary cost functions (Section 6.2).

| Dimension | Regression | Classification |
| :--- | :--- | :--- |
| **Target Output ($\hat{y}$)** | Continuous numerical value along a scale | Discrete membership in a fixed set of categories |
| **Subtypes** | Univariate / multivariate continuous targets | Binary ($2$ classes) or Multi-class ($>2$ classes) |
| **Notion of Closeness** | Continuous distance $\|y - \hat{y}\|$ is directly meaningful | Correct vs. incorrect class assignment (with asymmetric error costs) |
| **Core Evaluation Metrics** | Mean Squared Error (MSE), Mean Absolute Error (MAE) | Confusion matrix, AUC-ROC, KS statistic, Precision, Recall, $F_1$, PR-AUC |
| **Typical Finance Use Cases** | Expected monthly card spend, stock price forecasting, qualifying loan value | Loan default (yes/no), transaction fraud (fraud/legitimate), credit risk tiers |

Crucially, regression and classification are not siloed worlds in banking operations—many production systems convert a continuous forecast or risk probability into a binary decision by imposing a business-driven cutoff.

> [!example] Example: Dual Framing of Credit Card Monthly Spending
> A retail bank wants to model how customers will use their credit cards over the coming month using historical transaction and account data. Compare how the exact same underlying spending behavior can be formulated as (a) a regression problem and (b) a binary classification problem, and explain the relationship between the two framings.

**Solution:**
1. **Regression framing:** The bank asks, *"How many rupees will this customer spend next month?"* The model outputs a continuous currency forecast—such as $\text{₹}12{,}000$ or $\text{₹}45{,}000$. This directly supports setting individualized **credit limits** (the maximum revolving balance a cardholder is permitted to carry) or rolling up customer-level forecasts into the bank's total expected monthly transaction volume.
2. **Binary classification framing:** Using the exact same underlying spending behavior and virtually identical input features, the bank instead asks, *"Will this customer spend more than $\text{₹}50{,}000$ next month (yes or no)?"*—perhaps to decide eligibility for a premium card tier or fee waiver. The target becomes a binary label in $\{0, 1\}$.
3. **Structural connection:** Classification compresses an underlying continuous quantity by imposing a concrete, business-meaningful threshold ($\text{₹}50{,}000$) on top of it. This exact two-step architecture powers modern **credit risk scorecards**—the standardized underwriting models banks use to score loan applicants—which first estimate a continuous **Probability of Default (PD)** (the likelihood a borrower fails to repay within a set window) and then apply a policy cutoff to trigger an operational *Approve* or *Decline* action. $\blacksquare$

## Domain-Specific Feature Engineering Realities in Finance

Having framed the prediction target cleanly, we immediately confront a reality that separates financial ML from deep learning in vision or language: **roughly $80\%$ of model performance ("alpha") originates in feature engineering rather than algorithm tuning.** Note the **overloaded term "alpha"** here: in statistics, $\alpha$ denotes a significance level or regularization penalty, whereas in finance, **alpha** refers to genuine excess return or risk-adjusted edge earned above a market benchmark—used here to capture the real predictive edge that separates a commercially viable model from random noise. Unlike computer vision or NLP, where deep architectures ingest raw pixel grids or token embeddings, core financial data is overwhelmingly **tabular** (P/E ratios, traded share volumes, balance-sheet items, repayment histories) and carries domain-specific traps that break off-the-shelf ML pipelines.

Two structural properties make financial data especially treacherous if fed raw into a supervised algorithm:

1. **Non-Stationarity and Corporate Actions (Time-Series Shifts):** Statistical distributions of equity prices, interest rates, and default rates drift over time as macroeconomic regimes shift—which is why financial pipelines must respect **point-in-time feature discipline** (never leaking future accounting restatements or post-event data backward) and validate on **temporal splits** rather than shuffling across calendar years. Worse still, raw historical stock prices contain artificial cliffs caused by **corporate actions** such as **stock splits**. Every corporate share carries a **face value** (also called par value—the nominal legal accounting value assigned when the company originally issues shares, e.g., $\text{₹}10$, which has nothing to do with its current trading price of $\text{₹}2{,}000$). In a stock split, a company divides each existing share into multiple smaller shares and cuts the face value proportionally—much like exchanging one $\text{₹}500$ banknote for five $\text{₹}100$ notes—to lower the per-share ticket price and make the stock easier for retail investors to trade. No economic wealth is created or destroyed at the moment of the split, yet comparing raw unadjusted prices across a split date makes a booming stock look like it crashed overnight.
2. **High Market Noise and Exogenous Shocks:** During active trading hours (for example, Indian equity market hours from $9{:}00\text{ AM}$ to $3{:}15\text{ PM}$), asset prices swing violently in response to **exogenous shocks**—external events originating outside the company's own business operations—such as central bank liquidity interventions (for instance, the Reserve Bank of India absorbing excess banking **liquidity**), geopolitical shocks (such as military strikes), or sudden corporate leadership exits. Pause on the **overloaded term liquidity**: in finance, *market liquidity* measures how quickly an asset can be converted to cash without moving its price, while *systemic banking liquidity* refers to the pool of readily available surplus cash circulating among commercial banks. When the RBI "absorbs excess liquidity" (for example, by pulling surplus cash out of banks through monetary operations), borrowing conditions tighten across the economy and asset prices reprice abruptly. Institutional trading desks managing large real-money volumes therefore cannot rely on raw historical **OHLC** (Open, High, Low, Close) price bars alone; production pipelines must iterate continuously, integrate real-time news and sentiment feeds, and filter true economic signal from transient market noise.

> [!example] Example: The Stock Split and Face Value Trap in Raw Price Features
> Suppose an analyst builds an equity return model using raw historical closing prices of State Bank of India (SBI) without adjusting for corporate actions. In $2020$, SBI's face value is $\text{₹}10$ and its stock trades at $\text{₹}2{,}000$, so an investor deploying $\text{₹}1{,}00{,}000$ acquires $50$ shares. In $2021$, the company executes a $1{:}5$ stock split, reducing the face value to $\text{₹}2$ (so each share splits into $5$ shares). By $2026$, the stock trades at $\text{₹}958$. A naive model comparing the $2020$ price ($\text{₹}2{,}000$) against the $2026$ price ($\text{₹}958$) concludes the investor suffered a steep loss. Determine the investor's actual economic outcome and explain the implication for feature engineering.

**Solution:**
Immediately upon the $1{:}5$ split in $2021$, each share breaks into $5$ shares while the per-share price divides by $5$, preserving the investor's total wealth at the instant of the split:

$$
\text{New Shares} = 50 \times 5 = 250 \text{ shares}, \qquad \text{Adjusted Split Price} = \frac{\text{₹}2{,}000}{5} = \text{₹}400
$$

At the $2026$ market price of $\text{₹}958$ per share, the investor's actual portfolio value is:

$$
\text{Current Value} = 250 \times \text{₹}958 = \text{₹}2{,}39{,}500
$$

Against the initial $\text{₹}1{,}00{,}000$ investment, the investor has earned a profit of $\text{₹}1{,}39{,}500$ ($+139.5\%$), the exact opposite of the loss inferred from raw prices. (Of course, splitting a stock never guarantees future gains—prices can still fall afterward—but unadjusted prices destroy temporal comparability.) Feeding raw year-and-price columns straight into a supervised learner corrupts both features and labels; financial feature engineering must compute split-adjusted prices and percentage returns rather than raw nominal price levels. $\blacksquare$

To produce scale-invariant, economically coherent inputs across banking, markets, and payments, practitioners organize financial feature engineering around **four core pillars**. Because raw accounting figures depend heavily on firm size—comparing the absolute rupee profit of a giant $\text{₹}50{,}000\text{ Cr}$ ($1\text{ Crore} = 10^7$, so $\text{₹}500\text{ billion}$) market-capitalization leader in India's gold-loan industry directly against a fast-growing $\text{₹}10{,}000\text{ Cr}$ peer is meaningless without scaling (**market capitalization** is a firm's share price multiplied by its total shares outstanding)—the second pillar leans heavily on normalized ratios pulled from three standard corporate financial statements: the **balance sheet** (a point-in-time snapshot of what the firm owns—assets—and owes—liabilities—with the residual belonging to owners), the **income statement** (revenues minus expenses over a quarter or year), and the **cash flow statement** (actual cash inflows and outflows).

Inside those ratios sit several finance terms worth unpacking right before you see them in the table:
- **Liquidity ratios** gauge whether a company can pay its short-term bills coming due within a year: the **Current Ratio** divides current assets by current liabilities, while the stricter **Quick Ratio** strips out unsold inventory (which cannot be converted to cash overnight).
- **Solvency and leverage ratios** measure long-term debt sustainability—**leverage** means funding operations with borrowed money to amplify returns (at the cost of higher bankruptcy risk). Note the **overloaded term equity**: unlike fairness in ethics, corporate **equity** means shareholders' net ownership stake ($\text{Assets} - \text{Liabilities}$). Thus the **Debt-to-Equity Ratio** compares borrowed funds against owners' capital cushion, while the **Interest Coverage Ratio** divides operating earnings by interest expense to show how many times over the firm can comfortably pay its lenders before facing distress.
- **Profitability and valuation ratios** assess earnings efficiency and market pricing: **Return on Equity (ROE)** measures net profit generated per rupee of shareholders' equity; **Net Profit Margin** measures the fraction of every revenue rupee kept as final profit (flagging another **overloaded term: margin**—whereas an SVM *margin* is a geometric boundary gap, in finance *margin* denotes profit retained per unit of revenue or lending spread, or collateral posted in trading); **EBITDA Growth** tracks the expansion of *Earnings Before Interest, Taxes, Depreciation, and Amortization*, a widely used proxy for core operating cash profitability stripped of financing structure and non-cash accounting charges; and the **P/E Ratio (Price-to-Earnings)** divides a stock's market price per share by its annual earnings per share, showing how many rupees investors are willing to pay today for $\text{₹}1$ of current corporate earnings.
- On the customer and compliance side, **transaction velocity** tracks how rapidly transactions occur in a tight window (e.g., six card purchases across three cities in ten minutes), while **AML (Anti-Money Laundering)** behavioral flags look for patterns used to disguise illicit funds as legitimate cash flows (such as splitting large cash deposits just below regulatory reporting thresholds).

| Feature Engineering Pillar | What It Captures | Representative Financial Features & Transformations |
| :--- | :--- | :--- |
| **1. Quantitative / Time-Series** | Mathematical transformations of market price and trading activity | Split-adjusted percentage returns, trading volume, directional movement (up, down, sideways), intraday price ranges, rolling vs. stationary indicators |
| **2. Fundamental & Accounting Ratios** | Scale-normalized financial health from balance sheets, income statements, and cash flows—enabling apples-to-apples comparison across firms of vastly different market caps (e.g., comparing a $\text{₹}50{,}000\text{ Cr}$ leader against a $\text{₹}10{,}000\text{ Cr}$ growing peer in the gold-loan sector) | **Liquidity:** Current Ratio, Quick Ratio; **Solvency/Leverage:** Debt-to-Equity Ratio, Interest Coverage Ratio; **Profitability & Valuation:** Return on Equity (ROE), Net Profit Margin, EBITDA Growth, P/E Ratio |
| **3. Transactional & Behavioral / Alternative Data** | Customer activity, fraud/AML patterns, and external market sentiment | Transaction velocity and size patterns, anti-money laundering (AML) behavioral flags, financial media and social media (e.g., Twitter) sentiment scores |
| **4. Structural & Event Context** | Regime shifts and qualitative corporate catalysts | Management or leadership changes, central bank policy announcements, corporate actions |

Equally important in regulated credit modeling is **economic monotonicity**: credit risk committees expect key risk drivers to behave monotonically—all else equal, accumulating *more* prior late payments should consistently increase predicted default risk rather than curving erratically up and down due to local tree overfitting. Likewise, feature engineering must actively screen out **regulatory prohibited variables** (such as race, religion, gender, or caste) and watch for **proxy variables** (like granular geography or device pricing) that indirectly recreate prohibited bias. Those exact domain constraints carry straight into our next question: once your features are clean, which model family are you actually allowed to deploy?

## Choosing the Right Algorithm in Finance

Suppose two candidate models are trained on the exact same historical credit portfolio and achieve nearly identical out-of-sample predictive accuracy—yet one sails through risk-committee sign-off into production while the other is permanently shelved. Why does banking so routinely reject the slightly more accurate algorithm? Because in a heavily regulated, high-stakes capital business, **raw predictive accuracy is only one of several binding selection criteria.**

### Survey of Common Supervised Algorithm Families

Most applied financial ML pipelines draw from three core algorithm families spanning the complexity–interpretability frontier:

1. **Linear and Logistic Regression:** Linear regression predicts continuous targets; logistic regression models binary event probabilities via the log-odds link. Because each feature enters through a single explicit coefficient whose sign and magnitude immediately reveal both direction and strength—naturally guaranteeing global **monotone relationships**—they are **inherently interpretable** and estimate reliably even on modest sample sizes.
2. **Tree-Based Methods:** Single decision trees and their ensemble extensions—**Random Forests** and **Gradient Boosting** (such as histogram-based gradient boosting or XGBoost)—automatically uncover complex, non-linear interactions across tabular financial variables without hand-engineering interaction terms. They typically achieve stronger raw predictive lift on complex fraud and credit tables, though at a meaningful cost to direct transparency (and without explicit monotonicity constraints, unconstrained splits can behave counterintuitively in sparse regions).
3. **Neural Networks:** Multi-layer and deep neural networks offer the highest representational capacity for intricate non-linear manifolds, but demand very large training volumes to generalize cleanly and sit at the **opaque extreme** of the interpretability spectrum.

| Algorithm Family | Primary Tasks | Non-Linear Pattern Capacity | Data Volume Requirement | Inherent Interpretability | Typical Finance Trade-Off |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Linear / Logistic Regression** | Regression / Binary Classification | Low (linear additive structure) | Modest to large | **High** (direct feature coefficients) | Gold standard for regulated credit scorecards; may miss complex interactions |
| **Tree Ensembles (Random Forest, Gradient Boosting)** | Regression & Classification | **High** (non-linear interactions) | Moderate to large | **Moderate to Low** (requires post-hoc tools) | Strong accuracy on tabular fraud/credit data; harder to explain directly |
| **Neural Networks** | Complex Regression & Classification | **Very High** | **Very Large** | **Very Low** (opaque / black-box) | Rare in core regulated credit underwriting due to opacity and audit risk |

### Practical Selection Criteria Beyond Accuracy

Before an algorithm can move from a research notebook into a live banking system, practitioners must evaluate five operational and governance dimensions alongside predictive lift:

- **Interpretability:** Can a credit risk manager, external auditor, or rejected borrower understand *exactly why* the model produced a specific decision?
- **Training and Inference Speed:** A card-payment fraud engine must score incoming authorizations in **milliseconds** while the customer stands at the checkout terminal; an accurate but computationally heavy architecture that blows the real-time latency budget is disqualified on the spot.
- **Data Requirements:** High-capacity models like deep neural networks overfit or behave unstably on small or moderately sized credit portfolios (especially when defaults themselves number only in the hundreds), whereas logistic regression stays well-behaved with far fewer observations.
- **Maintainability:** Simpler architectures are far easier for an enterprise risk team to monitor, debug, and recalibrate as economic cycles turn. An intricate custom model understood only by its original creator becomes a severe operational **liability**—note another **overloaded term**: on a balance sheet, a *liability* is a legal debt owed to creditors, whereas in operations it means an unhedged institutional risk exposure—the moment that developer leaves the firm.
- **Model Governance and Auditability:** Deploying a financial model is never a one-off Kaggle submission. Banks operate formal **model governance** and **Model Risk Management (MRM)** frameworks requiring documented training-data lineage, independent validation teams challenging assumptions, sign-off from internal risk committees, external audit trails, and ongoing monitoring for **drift** (distribution shift in applicant profiles or default rates caused by inflation, policy changes, or new borrower cohorts). Transparent models are dramatically faster and less risky to document, defend before regulators, and diagnose when live distributions shift.

### Why Interpretability Matters Uniquely in Finance

In consumer tech, an opaque recommendation model carries minimal legal risk: if a streaming app suggests a mediocre movie, nobody files a regulatory complaint. Regulated finance operates under completely different statutory and fiduciary duties:

1. **Adverse Action Notices and Regulatory Compliance:** When a lender rejects a loan application (or grants credit on worse terms), consumer-protection and banking regulations in many jurisdictions—**including India** (under RBI fair-practices and digital lending rules, paralleling US ECOA/FCRA adverse-action mandates)—require the institution to issue a genuine, concrete **adverse action reason** explaining *why* the applicant was declined, rather than citing a mysterious internal score. Saying *"the model said no"* fails compliance outright; the bank must be able to point to verifiable drivers such as *"high existing credit utilization"* or *"prior late repayments."*
2. **Operational Actionability:** When a transaction-monitoring engine flags a suspected fraud or money-laundering alert, human investigators must see *which concrete behavioral anomalies fired* so they can verify or clear the alert quickly instead of guessing blindly.
3. **Non-Discrimination, Fair Lending, and Proxy Audits:** Regulators and internal compliance teams scrutinize automated lending decisions to verify adherence to **non-discrimination laws** and fair-lending principles. Even if explicit protected characteristics are dropped from the dataset, complex black-box models can combine seemingly neutral inputs (such as residential pin code, city tier, or smartphone type) to recreate **proxy discrimination** against protected groups. Without transparent decision logic, a bank cannot credibly prove to a regulator that its model is free of prohibited bias.
4. **Long-Term Commercial Sustainability:** Even as institutions adopt modern AI and Generative AI workflows, verifiable explainability remains the bedrock of regulatory survival, sustained enterprise revenue, and customer trust.

> [!example] Example: Production Algorithm Selection for Bank Loan Approval
> You are an engineering manager at a regulated retail bank building an automated loan approval system. Two technical leads present competing prototypes evaluated on historical loan data:
> - **Option A:** A **Logistic Regression** model with slightly lower raw predictive accuracy.
> - **Option B:** A **Neural Network** model with higher raw predictive accuracy.
>
> Which model should the bank deploy into production, and why?

**Solution:**
The bank should deploy **Option A (Logistic Regression)** rather than chasing marginal raw accuracy with Option B. A neural network operates as an opaque black box: despite slightly stronger headline accuracy, the bank cannot directly trace or justify the exact factors driving an individual applicant's rejection. In regulated retail banking, live credit decisions must satisfy four binding institutional constraints: (1) **model interpretability** to deliver defensible adverse-action reasons to declined applicants, (2) **regulatory compliance** with central bank and lending oversight, (3) **non-discrimination compliance** demonstrating that rejections do not stem from unfair or hidden proxy variables, and (4) **auditability** before internal risk committees and external auditors. Logistic regression fulfills all four requirements natively by architectural design, which is why it remains the workhorse of regulated credit underwriting even when higher-capacity algorithms exist. $\blacksquare$

### Bridging the Gap: Post-Hoc Explainability (SHAP)

Thankfully, the choice between predictive power and transparency is not strictly all-or-nothing. **Post-hoc explainability tools** inspect a complex model *after* training to decompose individual case-level predictions back into feature contributions, preserving much of a tree ensemble's non-linear lift while giving investigators and risk managers readable attributions.

> [!abstract] Definition: SHAP (SHapley Additive exPlanations)
> **SHAP** is a post-hoc explainability framework that estimates the marginal contribution of each individual input feature to a specific prediction produced by a complex model (such as a gradient boosting ensemble). By decomposing a case-level prediction into additive feature attributions, SHAP helps bridge the gap between high predictive accuracy and business or regulatory explanation needs.

> [!warning] Complement, Not Complete Substitute
> Although post-hoc tools like SHAP are increasingly adopted across financial services (especially in fraud investigation and challenger models), they are generally treated as a **complement** to inherently interpretable models—not a complete substitute. In the most heavily regulated, highest-stakes domains (such as core retail credit underwriting), regulators and internal risk committees still frequently prefer models like logistic regression whose decision logic is transparent by architectural design rather than approximated after the fact.

Now that we know how to frame a supervised financial problem, engineer domain-safe tabular features, and choose a model architecture that can survive regulatory validation, a second critical challenge immediately appears: how do we *measure* whether our trained classifier is actually any good—and how do we convert its risk scores into rupee-optimal approve, decline, or review decisions? That is the focus of Section 6.2.

---

# 6.2 Classification Model Evaluation and Business Trade-Offs

Once you have framed a financial classification problem and trained a candidate model, how do you verify whether it is genuinely worth deploying? In banking and payments, answering that question with naive metrics can silently hemorrhage millions. Plain classification accuracy routinely masks total failure on rare defaults or fraud, while picking a model purely on a statistical score without connecting it to asymmetric rupee or dollar error costs leaves the business mispricing risk at every transaction.

## The Accuracy Paradox on Imbalanced Financial Data

Consider a retail credit portfolio—the bank's collection of active, funded loans—where $5\%$ of borrowers default and $95\%$ repay on schedule. Suppose a junior analyst reports that a newly trained credit model achieves **$95\%$ accuracy**. Should the bank take it live?

> [!example] Example: The $95\%$-Accurate Useless Credit Model
> A loan dataset contains $5\%$ actual defaulters and $95\%$ non-defaulters. Evaluate the accuracy and real business value of a trivial classifier that ignores all borrower features and predicts **"No Default"** for every single applicant.

**Solution:**
Because $95\%$ of all borrowers genuinely repay on time, predicting "No Default" indiscriminately classifies every non-defaulter correctly while missing every single actual defaulter:

$$
\text{Accuracy} = \frac{\text{Correct Predictions}}{\text{Total Predictions}} = 0.95 \; (95\%)
$$

Despite boasting an impressive-sounding $95\%$ accuracy, this classifier extracts zero credit-risk signal, catches **$0\%$ of actual defaults**, and delivers **zero business value** (leaving the bank exposed to the full principal loss of every bad loan). Plain accuracy is therefore structurally deceptive whenever classes are imbalanced: aggregate correctness is dominated by the majority class while completely hiding catastrophic failure on the rare minority event that drives financial losses. $\blacksquare$

## The Confusion Matrix Foundation

To escape the accuracy paradox, we have to stop counting *how many* mistakes a model makes and start distinguishing *which kind* of financial mistake it makes. Every classification metric in banking—AUC-ROC, credit-risk Gini, the KS statistic, precision, recall, and expected error cost—is constructed directly from the $2 \times 2$ **confusion matrix** evaluated at a specific decision threshold $\tau$. You already know its mechanics from general ML, so focus squarely on how each cell translates into operational money and risk.

> [!abstract] Definition: Confusion Matrix
> For a binary classifier evaluated at a chosen decision threshold $\tau$, the **confusion matrix** partitions all predictions into four mutually exclusive counts comparing predicted class labels against actual ground-truth outcomes:
> - **True Positives ($TP$):** Actual positive cases correctly predicted as positive (e.g., an actual default or fraudulent payment correctly intercepted).
> - **True Negatives ($TN$):** Actual negative cases correctly predicted as negative (e.g., a legitimate card swipe or creditworthy borrower smoothly approved).
> - **False Positives ($FP$):** Actual negative cases incorrectly predicted as positive (a *false alarm*—e.g., blocking a real customer's card at checkout or flagging a reliable borrower as high risk).
> - **False Negatives ($FN$):** Actual positive cases incorrectly predicted as negative (a *missed event*—e.g., letting a fraudster drain an account or approving a borrower who defaults).

| | **Predicted Positive ($\hat{y} = 1$)** | **Predicted Negative ($\hat{y} = 0$)** |
| :--- | :---: | :---: |
| **Actual Positive ($y = 1$)** | True Positive ($TP$) | False Negative ($FN$) |
| **Actual Negative ($y = 0$)** | False Positive ($FP$) | True Negative ($TN$) |

From these four counts we derive four core rates, each answering a distinct business question:

$$
\text{Accuracy} = \frac{TP + TN}{TP + TN + FP + FN}, \qquad \text{TPR (Recall)} = \frac{TP}{TP + FN}, \qquad \text{FPR} = \frac{FP}{FP + TN}, \qquad \text{Precision} = \frac{TP}{TP + FP}
$$

Read each ratio economically rather than purely algebraically:
- **True Positive Rate ($\text{TPR}$, also called Recall or Sensitivity)** puts caught adverse events ($TP$) over *all actual adverse events* ($TP + FN$). It answers: *"Of every $100$ real defaults or frauds that hit our doors, how many did we catch?"* Watch out for the **overloaded term sensitivity**: in medical testing and ML classification, *sensitivity* is a synonym for Recall ($TPR$), whereas in quantitative finance and risk management, **sensitivity** usually refers to how strongly a portfolio's monetary value moves when a market factor shocks by one unit (such as bond duration or option Greeks). Credit and risk teams therefore prefer saying *Recall* or *TPR* to avoid ambiguity.
- **False Positive Rate ($\text{FPR}$)** puts false alarms ($FP$) over *all genuinely good cases* ($FP + TN$). It answers: *"Of every $100$ honest customers, how many did we wrongly block or reject?"* As $\text{FPR}$ rises, customer friction and lost business volume escalate.
- **Precision** puts genuine catches ($TP$) over *everything the model flagged* ($TP + FP$). It answers: *"Of every $100$ alerts our model sends to fraud investigators or loan reviewers, how many are genuinely bad?"* Low precision overwhelms human ops teams with false alarms.

> [!note] Always Inspect the Confusion Matrix Directly
> Never rely exclusively on aggregate summary metrics when validating a production model. Inspecting the raw confusion matrix at the actual deployment threshold lets you see **what kind of mistakes** the model is making ($FP$ vs. $FN$), rather than merely how many mistakes occur in aggregate.

## Threshold-Independent Discrimination Metrics: AUC-ROC, Credit-Risk Gini, and KS Statistic

Before business stakeholders ever lock in a final production cutoff $\tau$, risk modelers need to compare competing architectures (say, logistic regression vs. gradient boosting) on their intrinsic **discriminative power**: across the entire spectrum of scores, how cleanly does the model rank risky borrowers above safe borrowers? Finance centers this evaluation on **AUC-ROC**, its banking-native rescaling known as the **Gini coefficient**, and credit risk's signature benchmark, the **Kolmogorov–Smirnov (KS) statistic**.

### The ROC Curve, AUC-ROC, and Credit-Risk Gini

> [!abstract] Definition: ROC Curve and AUC-ROC
> The **Receiver Operating Characteristic (ROC) curve** plots a classifier's **True Positive Rate ($TPR$)** on the vertical axis against its **False Positive Rate ($FPR$)** on the horizontal axis across every possible decision threshold $\tau$.
>
> The **Area Under the ROC Curve (AUC-ROC)** summarizes the entire curve into a single scalar value in $[0, 1]$ representing the model's threshold-independent discriminative ability to distinguish positive cases from negative cases:
> - $\text{AUC} = 0.5$: performance no better than random guessing.
> - $\text{AUC} = 1.0$: perfect separation between the two classes, with zero score overlap.

Economically, AUC-ROC has a crisp probabilistic meaning: it is the probability that a randomly selected defaulter receives a strictly higher predicted risk score than a randomly selected non-defaulter. Because it sweeps over *every* cutoff rather than locking you into an arbitrary $\tau = 0.5$, AUC-ROC cleanly isolates ranking quality during model development.

In retail banking and credit scorecard validation, you will almost always hear risk officers translate AUC-ROC into the **Credit-Risk Gini Coefficient** (also called Somers' $D$ or the Accuracy Ratio):

$$
\text{Gini} = 2 \cdot \text{AUC} - 1
$$

Here $\text{AUC} \in [0.5, 1.0]$ for any model at least as good as random, so rescaling via $2 \cdot \text{AUC} - 1$ stretches the useful range cleanly onto $[0, 1]$ (or $0\%$ to $100\%$): random guessing maps to $\text{Gini} = 0$, while perfect ranking separation maps to $\text{Gini} = 1$. For instance, a credit model with $\text{AUC} = 0.80$ reports a credit-risk Gini of $2(0.80) - 1 = 0.60$ ($60\%$), meaning it achieves $60\%$ of the theoretically possible discrimination gain above random chance.

> [!warning] Overloaded Term Alert: Credit-Risk Gini vs. Decision-Tree Gini Impurity
> Do **not** confuse a banker's **Gini coefficient** with the **Gini impurity** ($1 - \sum_k p_k^2$) that CART decision trees minimize at each split—nor with the macroeconomic Gini index of income inequality! In credit scoring, "Gini" exclusively refers to the discrimination metric $\text{Gini} = 2\,\text{AUC} - 1$ (higher is better; a strong retail unsecured scorecard often targets $\text{Gini} \ge 0.40$–$0.60$, i.e., $\text{AUC} \ge 0.70$–$0.80$).

### The Kolmogorov–Smirnov (KS) Statistic

While AUC-ROC and Gini average separation across *all* thresholds, credit risk teams almost universally pair them with a second benchmark rooted in decades of banking practice: the **Kolmogorov–Smirnov (KS) statistic**. Why? Because a bank does not operate at every threshold simultaneously—when setting a credit policy cutoff, a Chief Risk Officer wants to know how sharply good and bad borrowers pull apart at the model's *single strongest operating zone*.

> [!abstract] Definition: Kolmogorov-Smirnov (KS) Statistic
> The **KS statistic** measures the **maximum vertical separation** between the cumulative score distributions of positive (bad/default) cases and negative (good/non-default) cases across all possible score thresholds $\tau$:
> $$
> KS = \max_{\tau} \left| F_{\text{bad}}(\tau) - F_{\text{good}}(\tau) \right| = \max_{\tau} \bigl( TPR(\tau) - FPR(\tau) \bigr)
> $$
> In credit scoring practice, KS is frequently expressed on a $0$ to $100$ scale by multiplying by $100$: $KS_{100} = 100 \times \max_{\tau}(TPR(\tau) - FPR(\tau))$. A higher KS indicates stronger separation between good and bad borrowers at the peak operating point.

Let us unpack the exact mechanism behind that formula so it feels concrete rather than abstract. Imagine sorting all $10{,}000$ loan applicants from highest predicted risk score at the top down to lowest risk score at the bottom, then sliding a cutoff line $\tau$ gradually downward from the riskiest applicants toward the safest:
- At any threshold $\tau$, $TPR(\tau)$ is the **cumulative fraction of all actual defaulters** sitting above the cutoff (already caught in the high-risk zone), corresponding to the cumulative capture curve of bad borrowers.
- At that exact same threshold $\tau$, $FPR(\tau)$ is the **cumulative fraction of all good (non-defaulting) borrowers** sitting above the cutoff (unavoidably swept into the high-risk zone).
- Equivalently, if you plot standard cumulative distribution functions $F_{\text{bad}}(\tau)$ and $F_{\text{good}}(\tau)$ along the score axis (moving from lowest to highest risk score), the vertical gap $\left| F_{\text{bad}}(\tau) - F_{\text{good}}(\tau) \right|$ equals $TPR(\tau) - FPR(\tau)$ for a properly ordered risk score.
- Suppose that at a cutoff $\tau$ corresponding to the riskiest $26\%$ of applicants, the model has already captured $72\%$ of all eventual defaults ($TPR = 0.72$) while sweeping in only $24\%$ of good borrowers ($FPR = 0.24$). The vertical separation at that point is $0.72 - 0.24 = 0.48$ (or $48$ on the $0$–$100$ scale). Sweeping across every possible cutoff and taking the largest gap yields the model's KS statistic—say $KS_{100} = 48$. If a model assigns scores randomly, bad and good borrowers accumulate at the exact same rate, so $TPR(\tau) \approx FPR(\tau)$ everywhere and $KS \approx 0$; if a model separates all defaulters cleanly above all good borrowers, there exists a cutoff with $TPR = 1$ and $FPR = 0$, giving $KS = 1$ ($KS_{100} = 100$).

The KS statistic holds enduring prominence in credit risk for two reasons. First, it has been a standardized regulatory and industry benchmark in credit scorecards for decades—predating modern machine learning. Second, it directly answers a highly concrete question credit risk managers live by: **at the single best possible cutoff point, how cleanly does this model pull good borrowers apart from bad borrowers?**

### Complementarity of AUC-ROC, Gini, KS, and PR-AUC

In thorough credit risk validation, no single metric is reported in isolation. Under severe class imbalance (say, $4.3\%$ defaults or $0.2\%$ fraud), AUC-ROC can occasionally look comfortably high even when false alarms overwhelm true catches in the top risk deciles, because $FPR = FP / (FP + TN)$ divides false positives by a gigantic pool of true negatives. Pairing AUC-ROC/Gini and KS with **PR-AUC (Average Precision)** closes that blind spot: unlike ROC (where random guessing always scores $0.50$), PR-AUC's no-skill random baseline equals the **minority prevalence itself** (e.g., $0.043$ on a $4.3\%$-default portfolio), directly exposing how reliably the model maintains precision as recall climbs on the rare positive class.

| Metric | What It Measures | Scope | Primary Role in Financial Modeling |
| :--- | :--- | :--- | :--- |
| **AUC-ROC / Gini ($2\text{AUC}-1$)** | Global ability to rank positive cases above negative cases | Across **all** thresholds | Comparing candidate models during development before fixing a cutoff |
| **KS Statistic** | Maximum separation between good and bad cumulative score distributions | At the **single peak** operating threshold | Gauging peak separation directly relevant to setting a loan approval cutoff |
| **PR-AUC (Average Precision)** | Area under the Precision–Recall curve (benchmarked against the base minority rate) | Across **all** thresholds (minority-focused) | Highlighting minority-class detection quality under severe class imbalance |
| **Confusion Matrix** | Exact counts of $TP, TN, FP, FN$ | At the **production** threshold $\tau^*$ | Revealing exact error mix and computing expected business cost |

## Precision, Recall, and the $F_1$ Score

Knowing how well a model *ranks* risk (AUC-ROC, Gini, and KS) is only half of the job. The instant you push a model into production, you must pick a concrete decision threshold $\tau$ that converts continuous risk scores into irreversible operational actions—declining a loan, blocking a card swipe, or routing an application to an underwriter. At that live operating threshold, two metrics capture the exact business tension: **Precision** and **Recall**.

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

Economically, **Precision** tells a fraud or credit-ops manager what fraction of their flagged alerts or rejections are justified (low precision means angry good customers and wasted investigator hours), while **Recall** tells the Chief Risk Officer what fraction of actual monetary losses were prevented before money left the door. The $F_1$ score uses the *harmonic mean* rather than a simple arithmetic average so a weak link cannot hide: if a hyper-aggressive classifier flags almost every transaction, hitting $98\%$ recall but only $4\%$ precision, a plain arithmetic mean reports a comforting $51\%$, whereas the harmonic mean crashes to $7.7\%$. Thus $F_1$ stays high only when *both* precision and recall are simultaneously strong.

### The Inherent Precision–Recall Trade-Off

Understanding *why* precision and recall pull against each other as you slide the decision threshold $\tau$ is essential for setting credit and fraud policy:

- **Lowering the threshold $\tau$** (casting a wider net to flag more applications or transactions) catches more genuine defaults or frauds (**Recall increases**), but that wider net inevitably sweeps in more innocent customers as false alarms (**Precision decreases**).
- **Raising the threshold $\tau$** (flagging only the most extreme risk scores) ensures fewer honest customers are wrongly disrupted (**Precision increases**), but genuine defaults or fraudsters whose scores fall just below the stricter bar now slip through undetected (**Recall decreases**).

Because improving one rate almost always degrades the other, **there is no single universally optimal threshold** across all financial domains—and optimizing $F_1$ blindly assumes false positives and false negatives hurt equally, which is almost never true in finance.

## Asymmetric Error Costs and Cost-Based Threshold Selection

How, then, should a financial institution choose its production threshold $\tau^*$? Never by accepting scikit-learn's arbitrary `0.5` preset, and never by letting a data scientist optimize $F_1$ in a vacuum. Selecting a cutoff is a **collaborative business decision** uniting data scientists, risk officers, compliance teams, and product leaders around one inescapable economic law: **false positives and false negatives carry wildly asymmetric real-world financial costs.**

Look directly at the financial anatomy of the two mistakes on a retail loan:
- **Cost of a missed default ($FN$ under risk-flagging):** When a lender disburses a loan, it hands over the full **principal** (the actual borrowed sum, say $\text{₹}15{,}000$) upfront. If the borrower defaults, the lender stands to lose the unrecovered principal *plus* **recovery and collections costs** (outbound calling, legal notices, third-party collection agency fees), salvaging only whatever partial recovery comes back months later.
- **Cost of turning away or reviewing a good customer ($FP$ under risk-flagging):** By contrast, declining a good borrower forfeits only the **interest margin / fee profit** that the loan would have generated—typically a thin slice of principal (say $\text{₹}600$ to $\text{₹}1{,}000$)—or incurs a modest manual review expense, plus potential **customer churn / friction** (an insulted legitimate customer taking their future business to a rival bank or card). Because lending runs on thin unit margins, **the principal loss on a single defaulted loan routinely wipes out the net interest margin earned across $10$ to $20$ performing loans.**

Pay close attention to how the positive class ($y = 1$) is defined before interpreting $FP$ vs. $FN$, because flipping the label flips the asymmetry:

- **Payment Fraud Detection (Positive = Fraud Flag):** A false negative ($FN$, missing genuine fraud) produces an immediate, direct monetary loss to the bank or cardholder. A false positive ($FP$, temporarily blocking a legitimate swipe) causes customer irritation and friction—a real churn risk ("false-decline churn"), yet normally far cheaper per incident because an automated **OTP** (One-Time Password SMS/app confirmation) or quick verification call clears it in seconds. This steep asymmetry pushes fraud engines toward **higher recall** (a lower flagging threshold).
- **Credit Underwriting — *Approval* Framing (Positive = Approve Loan):** If the positive class is defined as *approving* a creditworthy applicant, then wrongly approving a defaulter is an **$FP$** causing a massive principal loss, whereas wrongly declining a good borrower is an **$FN$** causing a smaller lost-margin opportunity. Under approval framing, cost asymmetry pushes the model toward **higher precision** on approvals.
- **Credit Default Flagging — *Risk-Flag* Framing (Positive = Flag as High-Risk / Default):** Conversely, when the positive class is defined as *flagging a potential defaulter* (the standard ML risk-modeling convention used in both our worked examples below and the QuickPay BNPL lab), missing an actual defaulter is an **$FN$** (massive direct default loss), whereas wrongly flagging a good applicant is an **$FP$** (a much smaller manual-review cost or forgone lending margin). Under risk-flag framing, lowering the flagging threshold raises recall on defaulters at the manageable price of extra false alarms.

> [!note] Human-in-the-Loop in Financial Services
> Regardless of how sophisticated a financial machine learning model becomes, real-world banking and lending operations almost always maintain a **human-in-the-loop** layer. Flagged applications ($FP$s and $TP$s alike) are frequently routed to internal credit underwriters or external verification vendors for manual review (income-document checks, employer verification calls). This creates a concrete operational cost per false positive (manpower and vendor overhead) that must be weighed explicitly against the catastrophic capital loss of a missed default.

### Cost-Based Threshold Selection

Rather than eyeballing a cutoff or defaulting to $\tau = 0.5$, disciplined credit and fraud teams formulate threshold selection directly as a monetary minimization problem.

> [!theorem] Cost-Based Threshold Optimization
> Let $C_{FN}$ denote the average real-world financial cost of a single false negative and $C_{FP}$ denote the average financial cost of a single false positive. For any candidate decision threshold $\tau$ producing confusion-matrix error counts $FN(\tau)$ and $FP(\tau)$, the **total expected error cost** is:
> $$
> \text{Total Cost}(\tau) = FN(\tau) \cdot C_{FN} + FP(\tau) \cdot C_{FP}
> $$
> The economically optimal decision threshold $\tau^*$ minimizes total expected cost across all candidate thresholds:
> $$
> \tau^* = \arg\min_{\tau} \bigl[ FN(\tau) \cdot C_{FN} + FP(\tau) \cdot C_{FP} \bigr]
> $$

Read every piece of this objective economically: $FN(\tau) \cdot C_{FN}$ sums total expected credit or fraud write-offs sneaking past threshold $\tau$, while $FP(\tau) \cdot C_{FP}$ sums total manual-review bills or lost profit margin from flagging good customers. If $\tau$ is pushed too high, $FN(\tau) \cdot C_{FN}$ explodes; if $\tau$ is dragged too low, $FP(\tau) \cdot C_{FP}$ swells until you are rejecting or manually reviewing your entire profitable customer base. Sweeping $\tau$ traces a U-shaped rupee-cost curve whose trough $\tau^*$ pins down the exact economically optimal policy. Beyond yielding a profit-maximizing operating point, this equation delivers a major organizational side benefit: it forces risk, finance, compliance, and product stakeholders to agree on explicit dollar/rupee numbers for $C_{FN}$ and $C_{FP}$—often uncovering that different departments had been operating on completely contradictory implicit cost assumptions.

> [!example] Example: Cost-Based Threshold Thinking in Fraud and Credit Default
> Compare two financial classification deployments where the positive class ($y = 1$) represents the adverse event (fraud or default):
> 1. **Payment Fraud:** Each missed fraud case ($FN$) costs the bank an average of $\text{₹}8{,}000$ in direct loss, while each false fraud alert ($FP$) costs roughly $\text{₹}50$ in customer service overhead and mild friction.
> 2. **Credit Default with Manual Review:** Each missed default ($FN$) costs the bank $\$10{,}000$ in credit loss, while each false positive ($FP$) triggers a human-in-the-loop manual review by associates or vendors costing $\$150$.
>
> In both scenarios, explain the cost asymmetry and how the model's classification threshold $\tau$ should be adjusted relative to a neutral threshold.

**Solution:**
In the payment fraud deployment, the cost ratio is $C_{FN} / C_{FP} = \text{₹}8{,}000 / \text{₹}50 = 160{:}1$; in the credit-default deployment, the cost ratio is $\$10{,}000 / \$150 \approx 66.7{:}1$. In both cases, missing a single adverse event ($FN$) is vastly more damaging than investigating or verifying a single false alarm ($FP$). Consequently, the bank should **lower the classification threshold $\tau$** required to flag a case as positive. Lowering $\tau$ increases recall—intercepting far more costly frauds or defaults—while accepting a controlled rise in much cheaper false alarms (customer verification calls/OTPs or $\$150$ manual reviews). At the same time, the threshold cannot be pushed recklessly to zero (which would block or manually review virtually every good customer); sweeping $\text{Total Cost}(\tau) = FN(\tau) \cdot C_{FN} + FP(\tau) \cdot C_{FP}$ locates the exact sweet spot that minimizes total financial outflow. $\blacksquare$

We now have the financial evaluation and thresholding machinery to judge a classifier honestly—yet we have left a deeper root cause untouched. Why are defaults ($2\%$–$5\%$) and fraud ($<1\%$) so rare in the first place, how does that extreme skew distort both model learning and **probability calibration** (which banks need for pricing and reserves, not just ranking!), and how do we rebalance training data without committing catastrophic data leakage? Section 6.3 tackles those exact questions.

---

# 6.3 Class Imbalance in Finance and Resampling Strategies

We saw in Section 6.2 that class imbalance turns plain accuracy into a dangerous illusion during evaluation. Now let us dig one layer deeper: *why* is financial data so consistently lopsided in the first place, how does severe skew distort model training, data splitting, and **probability calibration**, and how do we counteract imbalance safely without leaking test information into training?

## Why Class Imbalance Is a Structural Reality of Finance

A common misconception among data scientists entering banking is that class imbalance is merely a messy sampling artifact—something you might fix by scraping more data. In finance, **class imbalance is not a data-collection bug; it is a permanent, structural reflection of how lending and payment businesses survive.**

- **Credit Risk (Deliberate Pre-Origination Screening):** Before disbursing a single rupee, lenders run **origination**—the end-to-end process of evaluating an application through eligibility checks, bureau scores, income verification, and underwriting rules to decide whether to issue the loan. Because underwriting actively filters out the riskiest applicants up front, the **funded portfolio** (the only population for which we ever observe repayment labels!) is already a heavily pre-screened subset of all applicants. Consequently, observed defaults naturally represent a small minority—typically **$2\%$ to $5\%$** of funded loans. Notice also how banks operationally define "default" in the table below: **DPD (Days Past Due)** counts how many calendar days a scheduled installment is overdue past its payment date. A borrower $5$ days past due might simply have experienced a salary delay or missed a reminder; crossing **$60+$ DPD** (standard for fast-moving short-term products like BNPL) or **$90+$ DPD** (the global Basel and RBI regulatory benchmark for serious delinquency and formal non-performing loans) defines technical default.
- **Payment Fraud (Active System Defense):** Fraud must stay a tiny fraction—typically **well under $1\%$** (often $<0.5\%$) of card or digital payment volume—because payment rails, banks, and card networks continuously engineer security controls specifically to keep fraud rare. If fraud ever climbed to $10\%$ of transactions, merchants and consumers would abandon the payment network overnight.

Because of these structural economic forces, class imbalance is the everyday norm across virtually every applied financial classification task:

| Financial Domain | Minority Event ($y = 1$) | Typical Incidence Rate | Structural Cause |
| :--- | :--- | :--- | :--- |
| **Credit Default Prediction** | Borrower defaults (e.g., 60+ or 90+ DPD) | $\sim 2\%$–$5\%$ | Pre-origination underwriting filters out highest-risk applicants |
| **Payment / Transaction Fraud** | Fraudulent transaction | $< 1\%$ | Payment security controls actively suppress fraud to preserve trust |
| **Insurance Claims Fraud** | Fraudulent insurance claim (fabricated or inflated loss) | Very low ($< 1\%$–few $\%$) | Most policyholders file legitimate claims; claims controls deter abuse |
| **Customer Churn Prediction** | Customer closes account / moves balance to a rival | Meaningful minority | Vast majority of active customers remain retained in any single period |

## How Imbalance Disrupts Model Training and Data Splitting

### Training-Time Majority-Class Bias

Standard supervised algorithms are formulated by default to minimize aggregate training loss across all rows weighted equally. When $96\%$–$99\%$ of training examples belong to the non-default or legitimate majority, an unweighted optimizer can push total cross-entropy or classification error near zero simply by hugging the majority class across most of the feature space and giving scant capacity to rare minority patterns. The result is a classifier that looks clean in aggregate while performing worst on the exact rare event—defaults or fraud—that carries the institution's existential downside.

### The Random-Split Pitfall and Stratified Splitting

Severe skew also creates a quiet hazard *before* fitting even starts: during the train-test split. Partitioning a rare-event dataset—especially a modest credit portfolio—using a purely unstratified random split exposes you to sampling variance that can leave the test set with noticeably fewer (or occasionally almost zero) defaults than the training set. Any precision, recall, KS, or expected rupee-cost estimate computed on a distorted test split becomes noisy and untrustworthy.

> [!abstract] Definition: Stratified Splitting
> **Stratified splitting** partitions a dataset into training and test sets (or cross-validation folds) while preserving, as closely as possible, the **exact same class proportions** in every partition as exist in the full original dataset.

Stratified splitting is natively supported in standard libraries (e.g., `train_test_split(..., stratify=y)` and `StratifiedKFold`) and is non-negotiable default practice for every imbalanced financial classification task (complemented by out-of-time validation across later loan cohorts before live deployment).

## Two Complementary Categories of Remedies

Handling financial class imbalance effectively rarely relies on a single trick in isolation; practitioners combine two complementary levers:

1. **Data-Level Techniques:** Modify the class balance seen by the algorithm *during training* before fitting—via **undersampling**, **SMOTE**, or a hybrid of both.
2. **Model-Level and Evaluation-Level Techniques:** Leave the real observed dataset untouched while modifying the training loss (**class weighting**), shifting the production operating point (**cost-based threshold tuning**), and evaluating candidates strictly with **imbalance-robust metrics** (AUC-ROC, credit-risk Gini, KS, PR-AUC).

## Concrete Techniques: Undersampling, SMOTE, Hybrid Resampling, and Class Weighting

### Random Undersampling

**Random undersampling** rebalances the training set by randomly discarding a large fraction of majority-class records while keeping $100\%$ of minority-class records.

> [!example] Example: Undersampling a Transaction Fraud Training Set
> Suppose a training set contains $10{,}000$ legitimate transactions and $100$ fraudulent transactions (a $100{:}1$ imbalance). How does random undersampling rebalance this training set, and what trade-off does it introduce?

**Solution:**
Random undersampling retains all $100$ fraudulent transactions and randomly selects a smaller subset of legitimate transactions—for example, $500$ legitimate transactions—yielding a much more balanced $5{:}1$ training dataset of $600$ total rows. Training becomes considerably faster because there is far less data to process, and the classifier is forced to pay much stronger proportional attention to fraud patterns. However, the model deliberately discards $9{,}500$ real legitimate transactions ($95\%$ of normal behavioral diversity). Once deployed, it may misclassify completely normal legitimate patterns it never saw during training, potentially inflating false positives. $\blacksquare$

### SMOTE (Synthetic Minority Oversampling Technique)

> [!abstract] Definition: SMOTE (Synthetic Minority Oversampling Technique)
> **SMOTE** addresses class imbalance without removing any majority-class records by generating **new, synthetic minority-class examples** in the training set. Rather than creating exact duplicate copies of existing minority points, SMOTE identifies existing minority-class observations that are close neighbors in feature space and interpolates new synthetic points lying between them.

By synthesizing intermediate minority profiles, SMOTE keeps $100\%$ of your real majority and minority observations while boosting minority exposure during training. Its trade-off is domain realism: synthetic points are linear interpolations in feature space rather than genuine historical borrowers or transactions; in noisy or overlapping regions—especially on mixed discrete/categorical credit features—SMOTE can invent economically implausible borrower profiles that never exist in production.

### Hybrid Resampling

Rather than committing purely to undersampling or purely to SMOTE, practitioners working with massive, severely skewed tables often combine both: moderately trimming the excess majority class while moderately oversampling the minority class via SMOTE, meeting in the middle without suffering the full information loss or synthetic bloat of either extreme.

### Class Weighting (Model-Level Alternative)

There is a third, remarkably clean technique that **never alters a single row of the training dataset**: **class weighting**. Most production financial classifiers—including logistic regression and tree-based ensembles—accept a loss multiplier that penalizes minority-class errors much more heavily during optimization (e.g., `class_weight="balanced"`, which scales each class inversely proportional to its training frequency). Economically, you tell the optimizer directly that missing a default or fraud hurts far more than misclassifying a good account.

Class weighting avoids **both** the lost majority diversity of undersampling and the synthetic-borrower artifacts of SMOTE while keeping training pipelines lean and auditable. For that reason, experienced risk modelers almost always **try class weighting first** as a clean baseline before testing SMOTE or undersampling.

| Technique | Level | Mechanism | Key Advantages | Key Risks / Trade-Offs | When to Prefer |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Random Undersampling** | Data-level | Randomly discards majority-class rows in training data | Faster training; forces strong minority attention | Discards genuine majority-class diversity $\to$ higher false positives in production | When majority-class data is truly massive and abundant |
| **SMOTE** | Data-level | Interpolates new synthetic minority points between neighboring minority rows | Retains $100\%$ of original majority and minority observations | Synthetic rows are not real observed events; can generate unrealistic cases if misused | Modest overall datasets where discarding majority records is costly |
| **Hybrid (Undersampling + SMOTE)** | Data-level | Moderately trims majority excess and moderately oversamples minority | Balances training speed, diversity retention, and synthetic volume | Requires tuning two resampling ratios | Very large, heavily imbalanced datasets |
| **Class Weighting** | Model-level | Increases training loss penalty for minority-class errors | Zero data loss; zero synthetic artifacts; effortless to implement | Alters predicted probability calibration (scores must not be read as raw true PDs without recalibration) | **Recommended first approach** before trying data-level resampling |

### Why Resampling and Class Weighting Distort Probability Calibration

Look closely at the risk column of the table above, because it highlights a subtlety that catches even strong ML engineers off guard when moving into banking: **every single rebalancing technique above—undersampling, SMOTE, and `class_weight="balanced"`—breaks probability calibration.** Note the **overloaded term calibration**: whereas a hardware engineer calibrates a physical sensor to zero out measurement drift, in probabilistic ML and credit risk **calibration** means that predicted probabilities match true realized frequencies—if a credit model assigns $1{,}000$ borrowers a predicted default probability of $\hat{p} = 0.05$, roughly $50$ of them ($5\%$) should actually default.

Why does rebalancing destroy calibration? When you undersample, run SMOTE, or pass `class_weight="balanced"` on a $4\%$ default portfolio, you mathematically shift the effective class prior inside the training objective from $4\%$ up to $50\%$. By Bayes' rule, shifting the prior pushes the model's log-odds sharply upward, inflating every output score: a borrower whose true default probability is $4\%$ might suddenly receive a raw model score of $0.45$ or $0.50$.

In consumer tech (say, ranking movies or search results), miscalibrated scores rarely matter as long as the rank order stays intact. **In banking, rank order alone is not enough—banks desperately need true calibrated PDs for two core financial calculations:**

1. **Risk-Based Loan Pricing:** To decide whether a borrower should be quoted a $12\%$ or $19\%$ annual interest rate, the lender must know their true expected probability of default, not merely that they rank in the top risk decile.
2. **Expected Loss (EL) and Accounting Provisions / Reserves:** Under banking capital frameworks (such as Basel rules) and accounting standards (such as IFRS 9), banks must hold cash cushions on their balance sheet called **provisions** or **reserves** (flagging another **overloaded term**: in finance, a *provision* or *reserve* is not an emergency food supply or backup player, but money formally charged against profits and set aside to absorb anticipated loan defaults). Expected credit loss is governed by the foundational formula:

$$
\text{Expected Loss (EL)} = \text{PD} \times \text{LGD} \times \text{EAD}
$$

Here **PD** is the borrower's calibrated *Probability of Default*, **LGD** (*Loss Given Default*) is the fraction of the balance that will ultimately be lost after collection recoveries (for example, $0.75$ if the bank recovers $25\%$), and **EAD** (*Exposure at Default*) is the rupee loan balance still outstanding when default occurs. Suppose a borrower owes $\text{EAD} = \text{₹}10{,}000$ with $\text{LGD} = 0.90$ and a true $\text{PD} = 0.04$: their true Expected Loss is $0.04 \times 0.90 \times \text{₹}10{,}000 = \text{₹}360$. If an analyst blindly plugs an uncalibrated SMOTE or class-weighted score of $0.45$ into the equation, the bank calculates $\text{EL} = \text{₹}4{,}050$—overstating required reserves by more than $11\times$ and pricing the product completely out of the market! Consequently, whenever you rebalance training data, you must either treat raw outputs strictly as **rank-order risk scores** (paired with a threshold tuned on the untouched real distribution, as we do in Section 6.4) or apply **post-hoc probability recalibration** (such as Bayes prior-odds correction, Platt scaling, or isotonic regression) before feeding scores into pricing or provisioning engines.

## The Golden Rule Against Resampling Data Leakage

Before writing a single line of resampling code, lock in the single most important methodological discipline of this week—a mistake that still slips past seasoned practitioners and completely invalidates model validation:

> [!warning] Critical Rule: Never Resample Before Splitting (Zero Data Leakage)
> Resampling (**SMOTE** or **undersampling**)—along with all data-dependent preprocessing steps such as median imputation and feature scaling—must be fitted and applied **strictly to the training data, strictly AFTER the train-test split**, and **NEVER to the test set** under any circumstances.

Why is running SMOTE before splitting fatal? Suppose you apply SMOTE across the full dataset and *then* execute a train-test split. Two severe distortions strike simultaneously:

1. **Cross-Boundary Information Leakage:** SMOTE builds synthetic minority points by interpolating between pairs of neighboring real minority points. When you split afterward, an original real defaulter often lands in the training set while its synthetic child—sitting right next to it in feature space—lands in the test set (or vice versa). A flexible learner effectively trains on near-twins of held-out test records, memorizing test-set neighborhoods instead of learning generalizable risk patterns.
2. **Corrupted Test Distribution:** Scoring a model on an artificially $50/50$-balanced test set erases real-world rarity ($2\%$–$5\%$ default or $<1\%$ fraud), dramatically inflating reported precision and concealing the true flood of false alarms that will hit operations in production.

The outcome is a textbook mirage: dazzling AUC, KS, and precision in the development notebook that collapse the week the model goes live. To guarantee zero leakage by construction, always wrap preprocessing, resampling, and classification inside an **`imblearn.pipeline.Pipeline`** (`ImbPipeline`), which executes resampling *exclusively* inside `.fit()` on training data (or training folds during cross-validation) and automatically bypasses the sampler when calling `.predict_proba(X_test)`.

With supervised framing, regulatory explainability, financial discrimination metrics, cost-based thresholding, calibration awareness, and leak-free imbalance handling all in place, we are ready to see every concept collide on a real-world lending problem. In Section 6.4, we step into the risk team at **QuickPay**, a Buy Now, Pay Later lender fighting early defaults on razor-thin margins.

---

# 6.4 Experiential Learning: Predicting Early Default on Imbalanced BNPL Data (QuickPay Lab)

This section synthesizes the complete hands-on lab (`Week6_ELC_Starter.ipynb`, `data_dictionary.md`, `requirements.txt`, and `bnpl_loans.csv`), translating every theoretical concept from Sections 6.1–6.3 into an end-to-end credit risk workflow.

## Lab Scenario, BNPL Unit Economics, and Business Constraints

You step into the role of a **credit data scientist at *QuickPay***, a mobile-app **Buy Now, Pay Later (BNPL)** lender approving thousands of small, short-term installment loans daily. Before touching a single line of Python, make sure you understand the underlying business model—because BNPL unit economics explain *every* modeling constraint in this lab.

How does a BNPL lender actually work and make money? At checkout inside an e-commerce app or retail store, a BNPL platform lets a shopper split a purchase (say, a $\text{₹}15{,}000$ smartphone or appliance) into $3$, $6$, $9$, or $12$ small monthly installments—frequently marketed to the consumer as low-interest or "zero-cost EMI" credit. On **Day $0$ (disbursement—the moment funds are actually paid out)**, QuickPay pays the merchant upfront so the customer walks away with the item immediately. Unlike traditional credit cards that rely heavily on $30\%$–$42\%$ annual consumer interest, BNPL lenders earn razor-thin revenue primarily through **Merchant Discount Rates (MDR) / merchant fees** (charging the merchant roughly $2\%$–$6\%$ of the order value because split payments lift checkout conversion and cart size), supplemented by modest consumer processing fees, longer-tenure interest, or late fees.

That revenue structure makes **early default** (often called **first-payment default** or **early payment default**) existentially dangerous. In QuickPay's portfolio, roughly **1 in 23 loans** ($\approx 4.35\%$, or roughly $4$ in $100$) goes **$60+$ days past due (DPD) within $90$ days of disbursement** (`default_90d == 1`)—meaning the borrower stops paying almost immediately after receiving the merchandise, often missing the very first installment and never catching up. Because QuickPay already wired the full purchase **principal** to the merchant on Day $0$, an early defaulter leaves almost the entire principal unpaid; even after collection calls and agencies salvage partial **recoveries** (the fraction of defaulted debt recovered later), QuickPay suffers a steep net write-off. Conversely, flagging and declining a genuinely good customer sacrifices only QuickPay's thin merchant-fee and interest **margin** on that loan.

QuickPay's risk team therefore operates under a fixed, sharply asymmetric cost structure supplied as an external business input:
- **Missed default ($FN$):** $C_{FN} = \text{₹}9{,}000$ average direct loss after recoveries.
- **Wrongly flagged good customer ($FP$):** $C_{FP} = \text{₹}600$ in lost business margin.
- **Cost asymmetry ratio:** $C_{FN} / C_{FP} = 15{:}1$—meaning a single early default wipes out the net profit earned on **$15$ performing BNPL loans**.

An intern previously built a baseline model reporting **$95.7\%$ accuracy**. Skeptical of that headline figure, the Head of Risk tasks you with four core deliverables:
1. **Diagnose** why the intern's accuracy figure is misleading and select business-aligned evaluation metrics.
2. **Apply and compare** class weighting, SMOTE, and random undersampling properly on a strictly untouched test set.
3. **Demonstrate empirically** how applying SMOTE before the train-test split leaks information and inflates reported performance.
4. **Justify** a final model, imbalance strategy, and cost-optimal decision threshold in a plain-language $150$–$250$ word executive recommendation—respecting QuickPay's legal and customer-trust constraint that **declined applicants must be given explainable adverse-action reasons**.

**Technical Environment (`requirements.txt`):** Python $3.9+$ (verified identically across `scikit-learn>=1.2`, `imbalanced-learn>=0.10`, `pandas>=2.0`, `numpy>=1.24`, `matplotlib>=3.7`). Fixed `RANDOM_STATE = 42` ensures reproducibility across all splits, samplers, and cross-validation folds.

## Dataset Schema and Data Quality Nuances

The dataset `bnpl_loans.csv` contains **$12{,}000$ synthetic BNPL loans** (one row per loan; realistic in statistical structure, containing no real customer **PII**—Personally Identifiable Information such as names, phone numbers, Aadhaar/PAN IDs, or home addresses).

Before examining the schema table, understand the credit-risk signal carried by each family of columns so none of these fields look like generic tabular numbers:
- **Loan terms (`loan_amount`, `tenure_months`):** `loan_amount` is the disbursed **principal** (the original rupee amount lent, excluding fees/interest), while `tenure_months` is the contractual repayment duration ($3$, $6$, $9$, or $12$ months). Larger principals raise debt-service burden, and longer tenures reduce monthly payments while exposing the lender to macroeconomic and behavioral risk over a longer horizon.
- **Capacity & employment stability (`monthly_income`, `employment_type`, `age`):** `monthly_income` gauges repayment capacity, while `employment_type` distinguishes `Salaried` employees (predictable monthly paychecks), `Self-Employed` business owners (variable cash flows), and `Gig Worker` earners (delivery partners, ride-hail drivers, and platform freelancers whose earnings fluctuate day to day without formal payslips). That real-world friction creates an intentional data challenge: $\approx 2.7\%$ of `monthly_income` entries are missing—disproportionately among `Gig Worker` applicants—so median imputation must be fitted strictly on `X_train` (and missingness itself reflects genuine segment structure).
- **On-us repayment history (`prior_loans_repaid`, `prior_late_payments`):** QuickPay's internal ("on-us") behavioral record of whether a repeat borrower honored earlier loans. In consumer credit, prior delinquency is consistently one of the strongest predictors of future default, whereas a track record of fully repaid loans strongly lowers risk.
- **Credit utilization & platform engagement (`credit_limit_utilisation_pct`, `account_age_months`, `app_sessions_30d`):** **Credit utilization** measures what percentage of a borrower's approved BNPL credit line is currently drawn down (e.g., owing $\text{₹}45{,}000$ on a $\text{₹}50{,}000$ limit equals $90\%$ utilization); maxing out available credit is a classic early warning of household cash-flow distress. Meanwhile, `account_age_months` (account seasoning) and `app_sessions_30d` (recent app activity) help distinguish established, loyal users from newly created accounts vulnerable to thin-file uncertainty or hit-and-run first-party default.
- **Geographic & digital-footprint attributes (`city_tier`, `device_type`):** In India, `city_tier` classifies urban centers from Tier $1$ (largest metros like Mumbai, Delhi-NCR, and Bengaluru) to Tier $2$ and Tier $3$ (mid-sized and smaller cities with distinct income distributions and collections infrastructure). `device_type` (`Android`, `iOS`, `Other`) is a common fintech **alternative data** signal correlated with device price and affluence. Because both geography and device tier can correlate with socioeconomic or protected demographics, they also require explicit fairness scrutiny before deployment.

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
2. **Safe resampling via `ImbPipeline`:** Using `from imblearn.pipeline import Pipeline as ImbPipeline` with steps `[("prep", make_prep()), ("sampler", ...), ("clf", ...)]` guarantees that `SMOTE` or `RandomUnderSampler` executes *exclusively* during `.fit()` on training data and is bypassed automatically when calling `.predict_proba(X_test)`. Notice also how cleanly `ks_stat` implements the mathematical definition from Section 6.2 in two lines: `roc_curve` yields the full paired vectors of `fpr` and `tpr` across every threshold $\tau$, and `100 * np.max(tpr - fpr)` extracts $KS_{100}$ directly.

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
  - **Metrics to rely on:** **AUC-ROC** (and its banking equivalent $\text{Gini} = 2\,\text{AUC} - 1$, measuring threshold-independent global ranking for comparing models), **KS statistic** (peak vertical separation between cumulative defaulter and non-defaulter score distributions), **PR-AUC** (minority-class precision-recall quality benchmarked against the $\sim 4.3\%$ base default rate), and—at the operating cutoff—**Recall, Precision, and Expected Rupee Cost per $1{,}000$ applicants** tied directly to $C_{FN} = \text{₹}9{,}000$ and $C_{FP} = \text{₹}600$.
  - **Metric to set aside:** **Plain accuracy**, because it is dominated by the $95.7\%$ non-default majority and actively rewards missing rare, $\text{₹}9{,}000$ defaults.

### Step 4: Comparing Imbalance Remedies on an Untouched Test Set

Using `ImbPipeline` fitted strictly on `(X_train, y_train)` and scored on the untouched `(X_test, y_test)` at threshold $0.5$, we compare four logistic regression variants side by side:
1. **Baseline LR:** `LogisticRegression(max_iter=2000)` (no imbalance handling).
2. **Class Weighting:** `LogisticRegression(max_iter=2000, class_weight="balanced")`.
3. **SMOTE:** `ImbPipeline([("prep", make_prep()), ("smote", SMOTE(random_state=42)), ("clf", LogisticRegression(max_iter=2000))])`.
4. **Random Undersampling:** `ImbPipeline([("prep", make_prep()), ("under", RandomUnderSampler(random_state=42)), ("clf", LogisticRegression(max_iter=2000))])`.

- **Key Analytical Takeaway (Question 4 — Why Recall/Precision Jump While AUC/KS Barely Move):** When you inspect the comparison table, a striking pattern emerges: **recall shoots up dramatically** (and precision drops while `% flagged` rises) under class weighting, SMOTE, and undersampling at threshold $0.5$, yet **AUC-ROC and KS barely change relative to the baseline!** Why? Because for a linear classifier like logistic regression, balancing class priors (whether by upweighting minority errors, oversampling minority rows, or undersampling majority rows) primarily **shifts the model's intercept upward**, inflating all predicted probabilities toward a $50/50$ prior without drastically altering the relative feature weights that *rank* riskier borrowers above safer ones. Since AUC and KS depend solely on rank ordering, they remain nearly invariant—whereas threshold-dependent metrics at $\tau = 0.5$ swing sharply because far more applicants now cross $0.5$. This is the empirical counterpart to our calibration warning in Section 6.3: rebalancing changed the *scale* of the scores much more than the *ranking* of the borrowers.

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

We compare both the **mean CV AUC** and **standard deviation across folds** (stability), and we extract the trained logistic regression coefficients aligned with `pipe.named_steps["prep"].get_feature_names_out()` to inspect which standardized features push default risk up (positive coefficients—such as `prior_late_payments`, high `credit_limit_utilisation_pct`, and `loan_amount`) or down (negative coefficients—such as `prior_loans_repaid`, `account_age_months`, and higher `monthly_income`). Checking that those signs match credit-risk common sense (monotonicity and economic intuition) is itself a vital model validation step. Only after finalizing our choice do we fit the chosen model on full `X_train` and evaluate it once on `X_test`.

- **Key Analytical Takeaway (Question 6):** Model selection weighs three dimensions simultaneously: (1) cross-validated discriminative power (mean AUC), (2) fold-to-fold stability (low CV standard deviation), and (3) **regulatory/customer explainability**. If Logistic Regression achieves comparable (or superior) CV AUC and stability to Gradient Boosting, it wins decisively because its additive coefficients map directly into transparent, auditable adverse-action reasons for declined QuickPay applicants without needing post-hoc approximations. (Even if Gradient Boosting held a slight AUC edge, the team would have to judge whether that marginal gain justifies losing inherent transparency and adding SHAP/governance overhead.)

### Step 7: Cost-Based Threshold Optimization and Break-Even Probability

Using the final model's test-set scores, we sweep candidate thresholds $\tau \in [0.05, 0.95]$ and compute the **expected business cost per $1{,}000$ applicants** at every cutoff:

$$
\text{Expected Cost per } 1{,}000(\tau) = \frac{FN(\tau) \times \text{₹}9{,}000 + FP(\tau) \times \text{₹}600}{N_{\text{test}}} \times 1{,}000
$$

Read this normalization economically: the numerator totals the rupee cost of all missed defaults ($FN(\tau) \times \text{₹}9{,}000$) plus all wrongly flagged good borrowers ($FP(\tau) \times \text{₹}600$) across the test cohort of size $N_{\text{test}}$; dividing by $N_{\text{test}}$ and multiplying by $1{,}000$ translates that total into an executive-friendly unit—expected rupees lost for every $1{,}000$ incoming QuickPay loan applications.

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

Look closely at the closed-form break-even rule $p^* = \frac{C_{FP}}{C_{FN} + C_{FP}}$: the numerator is the small margin lost when turning away a good borrower, while the denominator sums both error costs. Whenever default losses ($C_{FN}$) dwarf unit profit margins ($C_{FP}$), the break-even default probability $p^*$ collapses far below $50\%$. Here, for a **perfectly calibrated** model, any applicant with even a $6.25\%$ chance of defaulting should be flagged—vastly stricter than the arbitrary $0.50$ default!

Now consider what a score from a **`class_weight="balanced"`** model actually means: by upweighting minority defaults so both classes carry equal total weight during training, the model behaves as if the portfolio base rate were $50\%$ rather than $4.35\%$. Its output score is therefore an **uncalibrated risk-ranking score** (monotonically inflated relative to true posterior probability via Bayes' odds shift), *not* a true default probability. Consequently, the optimal cutoff $\tau^*$ on class-weighted scores lands much higher (often near or slightly above $0.50$) than $0.0625$, even though both cutoffs select the exact same underlying risk quantile! Finally, because $p^* = \frac{C_{FP}}{C_{FN} + C_{FP}}$ depends directly on the cost ratio, **the chosen threshold will not remain optimal if business costs change**: higher collection recovery rates (lower $C_{FN}$) or richer merchant/interest margins (higher $C_{FP}$) raise $p^*$ (requiring a stricter flagging bar so fewer good applicants are turned away), whereas worsening default losses lower $p^*$ (requiring QuickPay to flag more aggressively). $\blacksquare$

### Step 8 and Pre-Production Reflection

The lab concludes with two critical real-world discipline exercises that separate an academic notebook from a bank-grade production release:
- **Executive Recommendation ($150$–$250$ words to the Head of Risk):** Must communicate plainly without ML jargon: (1) recommended model and imbalance strategy (e.g., class-weighted Logistic Regression for strong discrimination, zero synthetic artifacts, and direct applicant explainability), (2) chosen decision threshold, (3) concrete operational impact (share of applicants flagged, share of defaults caught, expected rupee cost per $1{,}000$ loans compared with the intern's baseline and "approve everyone"), and (4) **at least two honest limitations**—such as reliance on synthetic/historical static data, uncalibrated scores from class weighting unless recalibrated, missing self-reported income concentrated among gig workers, sensitivity to fixed cost assumptions ($\text{₹}9{,}000 / \text{₹}600$), and the fact that the threshold itself was evaluated on the test set (warranting validation-set tuning in production).
- **Pre-Production Readiness Checks (Reflection):** Before letting any credit model touch real customers, a responsible risk team must verify five institutional gates:
  1. **Out-of-time (OOT) validation across newer loan vintages:** Flagging another **overloaded term**, a **vintage** in credit banking has nothing to do with wine—it denotes a cohort of loans originated in the same month or quarter (for example, the "Q1 2026 vintage"). Testing on newer, temporally held-out vintages confirms whether the model stays stable under macroeconomic drift (inflation, rate hikes, or layoffs) rather than merely generalizing within a single historical snapshot.
  2. **Threshold selection on a separate validation set** (not the test set) to avoid even slight threshold overfitting.
  3. **Fairness and non-discrimination audits** across segments (e.g., `employment_type`, `city_tier`, `age`, `device_type`) to verify that seemingly neutral features are not producing unintended proxy discrimination.
  4. **Probability calibration** if downstream systems require true default probabilities—for instance, for risk-based loan **pricing** or IFRS 9 / Basel loss **provisioning** (setting aside accounting reserves for Expected Loss)—rather than purely rank-ordered cutoff scores.
  5. **Adverse-action reason-code mapping**, **shadow-mode testing** (scoring live incoming applications silently alongside the legacy system without altering real customer decisions until behavior is proven), **human-in-the-loop manual review workflows**, and ongoing drift monitoring via **PSI (Population Stability Index)**—credit banking's standard distribution-shift metric (closely related to symmetric KL divergence) that alerts risk teams whenever live applicant scores or input features drift meaningfully away from the training population.

> [!summary] Module 6 Synthesis
> Supervised learning in finance begins by distinguishing continuous **regression** from discrete **classification**, recognizing that tabular financial data demands domain-aware feature engineering (handling non-stationarity, corporate-action splits, scale-normalized accounting ratios, monotonicity, and market noise). Algorithm selection extends well beyond accuracy to **interpretability**, latency, data volume, maintainability, and **governance**—making logistic regression a cornerstone in regulated lending, complemented (not wholly replaced) by post-hoc tools like SHAP. Because class imbalance ($2\%$–$5\%$ default, $<1\%$ fraud) is a structural feature of finance, plain accuracy fails; honest evaluation pairs threshold-independent metrics (**AUC-ROC / Credit-Risk Gini**, **KS**, **PR-AUC**) with confusion matrices and **cost-based threshold optimization**. Finally, whether handling imbalance via **class weighting**, **SMOTE**, or **undersampling**, teams must respect its distortion of **probability calibration** (essential for pricing and Expected Loss reserves) and apply every preprocessing and resampling transformation strictly *inside the training split* (via `ImbPipeline`) on a **stratified** partition to prevent catastrophic data leakage.

With this supervised classification, evaluation, calibration, and imbalance-handling toolkit firmly in hand, we are ready for **Week 7 ("Credit Risk Modelling and Scorecard Development")**, where we apply these exact principles inside banking's oldest and most strictly regulated modeling vertical: constructing transparent, regulator-ready credit risk scorecards from Weight of Evidence (WoE) binning through scaled points-based scoring.

---

# Skeleton Index

## 6.1 Supervised Learning Foundations and Algorithm Selection in Finance

### Supervised vs. Unsupervised Learning and Traditional Programming

**Traditional Programming vs. Machine Learning**
- Contrast deterministic rule-based programming with machine learning in terms of how decision logic is produced and why hand-coded rules break down on complex credit-risk and payment-fraud data.

**Supervised vs. Unsupervised Learning**
- Define supervised learning and explain the specific role of labels during training and train-test evaluation.
- Contrast supervised learning with unsupervised learning and give financial examples of each.
- Explain why most core production modeling problems in finance fall under supervised learning, and distinguish the financial meaning of *default* (alongside underwriting and ITR verification) from its everyday software meaning.

**Worked Example: Supervised Learning in Retail Credit Evaluation**
- A bank holds historical records of past loan applicants, including each applicant's annual salary, existing debt obligations, three-year income tax return (ITR) filing history, income growth trend, and whether the borrower ultimately defaulted. Suppose a new applicant earns $\$50{,}000$ annually, carries zero existing debt, has filed ITRs for the past $3$ consecutive years, and exhibits consistent income growth. Explain how a supervised learning model evaluates this applicant.

### Regression vs. Classification

**Definitions and Distinctions**
- Define a regression problem, state its typical financial use cases, and formulate the standard error metrics used to evaluate it (including how they weight large monetary errors differently).
- Define a classification problem, distinguish between binary and multi-class classification, and state typical financial use cases for each.
- Compare regression and classification across target structure, notion of closeness, evaluation metrics, and finance applications (including how credit scorecards link continuous Probability of Default estimates to discrete decisions).

**Worked Example: Dual Framing of Credit Card Monthly Spending**
- A retail bank wants to model how customers will use their credit cards over the coming month using historical transaction and account data. Compare how the exact same underlying spending behavior can be formulated as (a) a regression problem and (b) a binary classification problem, and explain the structural relationship between the two framings.

### Domain-Specific Feature Engineering Realities in Finance

**Tabular Data and Failure Modes**
- Explain why feature engineering drives the majority of model performance ("alpha") in tabular financial data compared to unstructured domains, and clarify the financial meaning of *alpha*.
- Explain how non-stationarity, point-in-time leakage, corporate actions (such as stock splits and face-value changes), high market noise, central bank liquidity interventions (distinguishing market liquidity from systemic banking liquidity), and exogenous shocks disrupt naive financial ML pipelines.

**Worked Example: The Stock Split and Face Value Trap in Raw Price Features**
- Suppose an analyst builds an equity return model using raw historical closing prices of State Bank of India (SBI) without adjusting for corporate actions. In $2020$, SBI's face value is $\text{₹}10$ and its stock trades at $\text{₹}2{,}000$, so an investor deploying $\text{₹}1{,}00{,}000$ acquires $50$ shares. In $2021$, the company executes a $1{:}5$ stock split, reducing the face value to $\text{₹}2$ (each share splits into $5$ shares). By $2026$, the stock trades at $\text{₹}958$. Determine the investor's actual economic outcome and explain the implication for financial feature engineering.

**Four Pillars of Financial Feature Engineering**
- Enumerate the four pillars of financial feature engineering and give concrete examples within each pillar, explaining why normalized accounting ratios (liquidity, solvency/leverage, profitability, and valuation—noting the financial meanings of *equity*, *margin*, and *market capitalization*) are required to compare firms of different sizes.
- Explain the role of economic monotonicity and screening for prohibited variables and proxy variables during financial feature engineering.

### Choosing the Right Algorithm in Finance

**Algorithm Families**
- Compare linear/logistic regression, tree-based ensembles (decision trees, random forests, gradient boosting), and neural networks across non-linear pattern capacity, monotonicity, data volume requirements, and inherent interpretability.

**Selection Factors Beyond Raw Accuracy**
- Enumerate and explain the practical factors beyond predictive accuracy that govern algorithm choice in financial deployment (interpretability, speed/latency, data requirements, maintainability and operational *liability*, and Model Governance / Model Risk Management and drift monitoring).

**Interpretability in Regulated Finance**
- Explain why interpretability carries far higher stakes in finance than in consumer-tech domains, citing adverse action notices, operational actionability for investigators, fair-lending and proxy-discrimination audits, and long-term commercial sustainability.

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
- State the formulas and economic interpretations for Accuracy, True Positive Rate ($TPR$ / Recall), False Positive Rate ($FPR$), and Precision in terms of $TP, TN, FP, FN$, and distinguish the classification meaning of *sensitivity* from its quantitative-finance meaning.
- Explain why direct inspection of the confusion matrix at the production threshold remains essential even when summary metrics are reported.

### Threshold-Independent Discrimination Metrics: AUC-ROC, Credit-Risk Gini, and KS Statistic

**ROC Curve, AUC-ROC, and Credit-Risk Gini**
- Define the ROC curve and AUC-ROC, state the probabilistic ranking interpretation and boundary values of AUC-ROC, and explain why threshold independence is valuable during model development.
- Define the credit-risk Gini coefficient in terms of AUC-ROC and distinguish it explicitly from decision-tree Gini impurity and the macroeconomic Gini index.

**Kolmogorov-Smirnov (KS) Statistic**
- Define the KS statistic both conceptually (via cumulative Good vs. Bad score distributions) and mathematically, explain its mechanics across cutoffs, and explain why it is heavily favored specifically in credit risk modeling.

**Complementarity of AUC-ROC, Gini, KS, and PR-AUC**
- Compare AUC-ROC / credit-risk Gini, the KS statistic, PR-AUC (including its no-skill baseline under severe imbalance), and the confusion matrix in terms of what each measures and how credit risk teams combine them in practice.

### Precision, Recall, and the $F_1$ Score

**Definitions and Trade-Off Mechanism**
- Define precision, recall, and the $F_1$ score, interpret precision and recall operationally in banking/fraud teams, and explain why $F_1$ uses the harmonic mean rather than a simple arithmetic average.
- Analyze the effect of lowering versus raising the decision threshold $\tau$ on precision and recall, explaining the underlying mechanism.

### Asymmetric Error Costs and Cost-Based Threshold Selection

**Context-Dependent Asymmetry and Human-in-the-Loop**
- Explain the underlying financial anatomy of false-negative vs. false-positive costs in retail lending (unrecovered principal and collection costs vs. forgone interest margin and customer churn).
- Contrast error-cost asymmetries in payment fraud detection versus credit underwriting (carefully noting how defining the positive class as "Approve" versus "Flag Default" affects which cell represents which error).
- Explain the role of OTP verification and human-in-the-loop manual review in financial services and how they shape false-positive costs.

**Cost-Based Threshold Optimization**
- Formulate the cost-based threshold selection objective in terms of error counts and error costs, interpret each term economically, and explain its organizational benefits over optimizing purely statistical metrics or using a default cutoff.

**Worked Example: Cost-Based Threshold Thinking in Fraud and Credit Default**
- Compare two financial classification deployments where the positive class ($y = 1$) represents the adverse event: (1) Payment Fraud, where each missed fraud ($FN$) costs $\text{₹}8{,}000$ and each false alert ($FP$) costs $\text{₹}50$; and (2) Credit Default with Manual Review, where each missed default ($FN$) costs $\$10{,}000$ and each false positive ($FP$) triggers a manual review costing $\$150$. Analyze the cost asymmetry in each case and determine how the classification threshold $\tau$ should be adjusted relative to a neutral threshold.

## 6.3 Class Imbalance in Finance and Resampling Strategies

### Why Class Imbalance Is a Structural Reality of Finance

**Economic and Behavioral Causes**
- Explain why class imbalance in credit default (via pre-origination underwriting and funded-portfolio selection) and payment fraud (via active security defense) is a structural feature of finance rather than a sampling error.
- Define DPD (Days Past Due) and explain how $60+$ or $90+$ DPD thresholds operationalize default.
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

**Probability Calibration Distortion Under Rebalancing**
- Define probability calibration in credit risk and explain why undersampling, SMOTE, and balanced class weighting distort predicted probabilities.
- State the Expected Loss framework (in terms of PD, LGD, and EAD) and explain why banks require calibrated default probabilities for risk-based pricing and accounting provisions/reserves rather than relying on rank order alone.
- Describe how practitioners handle uncalibrated scores from rebalanced classifiers in production.

### The Golden Rule Against Resampling Data Leakage

**Leakage Mechanism and Pipeline Safeguards**
- State the strict rule governing when and where resampling and preprocessing must be applied relative to the train-test split.
- Explain the two mechanisms by which resampling before splitting produces misleadingly inflated test metrics.
- Explain how `imblearn.pipeline.Pipeline` (`ImbPipeline`) enforces zero leakage programmatically.

## 6.4 Experiential Learning: Predicting Early Default on Imbalanced BNPL Data (QuickPay Lab)

### Lab Scenario, BNPL Unit Economics, Dataset Schema, and Pipeline Architecture

**QuickPay Case Setup, BNPL Mechanics, and Schema**
- Explain how a Buy Now, Pay Later (BNPL) lender generates revenue (merchant discount rates vs. consumer interest) and why early / first-payment default severely damages BNPL unit economics.
- Summarize the QuickPay business context, target definition (`default_90d`), fixed error-cost parameters, explainability constraint, and credit-risk meaning of every feature group in `bnpl_loans.csv` (including PII exclusion and why missing `monthly_income` concentrates among `Gig Worker` applicants).
- Describe the preprocessing and evaluation architecture (`make_prep()`, `ks_stat()`, `evaluate()`, and `ImbPipeline`) and explain why imputation, scaling, and resampling must live strictly inside a pipeline.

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
- Compare class-weighted Logistic Regression and class-weighted `HistGradientBoostingClassifier` using 5-fold stratified cross-validation (`scoring="roc_auc"`) strictly on training data, then inspect logistic regression coefficients via `get_feature_names_out()`. Answer: *Recommend a model considering predictive performance, fold stability, economic sign plausibility, and explainability to declined applicants.*

**Step 7 — Cost-Based Threshold Optimization & Break-Even Probability**
- Sweep decision thresholds $\tau \in [0.05, 0.95]$ on the final model's test scores, compute expected cost per $1{,}000$ applicants given $C_{FN} = \text{₹}9{,}000$ and $C_{FP} = \text{₹}600$, and benchmark against "approve everyone" and "decline everyone".
- Worked Problem: *Suppose a credit model outputs perfectly calibrated default probabilities $p = P(\text{default} \mid x)$, with $C_{FN} = \text{₹}9{,}000$ for a missed default and $C_{FP} = \text{₹}600$ for wrongly flagging a good customer. Derive the exact break-even default probability $p^*$ that makes flagging worthwhile. Then explain what a score from a class-weighted model actually represents, how its optimal threshold compares with $p^*$ and $0.5$, and how the optimal threshold responds if business costs change.*

**Step 8 & Pre-Production Reflection**
- Outline the essential components, operational metrics, and honest limitations required in a jargon-free $150$–$250$ word recommendation to QuickPay's Head of Risk.
- Enumerate and explain the key pre-production readiness gates required before deploying a credit risk model to real customers (out-of-time validation across newer loan *vintages*, validation-set threshold tuning, fairness/proxy audits, probability calibration for pricing/provisioning, adverse-action mapping, shadow-mode testing, human-in-the-loop review, and PSI drift monitoring).
