Weeks 1–12 assembled the infrastructure, domain mechanics, data governance, evaluation rigor, and modeling toolkits of financial AI—from digital identity, DPI, capital markets, and insurance (Weeks 1–4) through financial data auditing and honest validation (Weeks 5–6), applied modeling across credit, fraud, time series, NLP, and GenAI (Weeks 7–11), and institutional compliance and open-banking rails (Week 12). Week 13 removes guided lab specifications and requires translating an ambiguous institutional problem into an auditable, decision-ready capstone analysis: project scoping and course integration (Section 13.1), data sourcing, EDA, and rationale documentation (Section 13.2), evaluation criteria, mixed-audience presentation, and practitioner discipline (Section 13.3), and the checkpoint-driven **End-to-End Capstone Workbook** (Section 13.4).

# 13.1 Capstone Requirements, Course Integration, and Topic Scoping

In operational finance, problem statements arrive as business symptoms (rising delinquency rates, overflowing manual fraud queues) rather than curated datasets with pre-specified targets. The capstone evaluates practitioner judgment in framing a single actionable question, auditing messy data under point-in-time constraints, benchmarking against operational baselines, and stating explicit limits on model reliability.

## Core Capstone Requirements

> [!abstract] Definition: Core Capstone Mandate
> A complete capstone project identifies one genuine financial services problem, applies at least one substantive AI/ML technique from the course, and delivers an end-to-end analysis across four integrated pillars:
> 1. **Problem Framing:** A clearly stated, decision-linked business question.
> 2. **Data and Methodology:** Transparent sourcing, exploratory auditing, feature engineering, and disciplined modeling.
> 3. **Actual Results:** Honest, problem-appropriate empirical evaluation benchmarked against realistic baselines.
> 4. **Limitation Assessment:** A candid appraisal of model boundaries, failure modes, and assumptions.

The capstone rewards **depth on one focused problem** rather than superficial breadth across multiple algorithms. Crucially, a financial **baseline** is not a dummy majority-class predictor; it is the incumbent production decision policy—such as a deterministic rule-based fraud filter, a fixed debt-to-income cutoff, or an interpretable logistic regression scorecard.

### Course Integration: Foundational vs. Applied Modules

Every capstone combines **foundational discipline modules** (Modules 5 and 6, mandatory across all tracks) with one or more **applied domain modules** (Modules 7–12). Key domain mechanisms linking the modules include:

- **Reconciliation matching logic (Modules 2–3):** Comparing two independent financial records (e.g., an internal bank ledger against a card-network settlement file) to resolve discrepancies prior to closing books.
- **Credit risk modeling (Module 7):** Predicting **default** (borrower contractual failure to repay principal or interest, conventionally $90+$ days past due, distinct from software preset defaults), mapping probabilities to point-based **scorecards**, and executing **cutoff analysis** (selecting approval thresholds balancing interest revenue against credit losses).
- **Card-testing fraud & velocity features (Module 8):** Detecting rapid bursts of small authorization probes (e.g., $\text{₹}50$ or $\$1$) testing stolen card validity via rolling short-window transaction count and spend **velocity features**.
- **Walk-forward validation & backtesting (Module 9):** Chronological historical simulation enforcing strictly point-in-time information availability at each decision date.
- **RegTech & model risk governance (Module 12):** Compliance automation (e.g., AML monitoring) and institutional **governance** (independent challenge committees, audit trails, and regulatory accountability over customer- and capital-affecting models, rather than mere IT permissions).

| Course Module(s) | Core Technical Focus | Role in the Capstone Project |
|---|---|---|
| **Module 2 & Module 3** | Data pipelines, reconciliation matching logic, governance foundations | Reusable engineering patterns for structured pipelines, matching, and regulatory framing |
| **Module 5** | Data quality assessment and exploratory analysis | Mandatory foundation across *all* tracks: auditing missingness, duplicates, outliers, formatting |
| **Module 6** | Supervised evaluation discipline, honest train–test splits, class imbalance | Mandatory foundation across *all* tracks: leakage-free validation, appropriate metrics, precision–recall trade-offs |
| **Module 7** | Credit risk modeling, scorecards, and explainability | Applied foundation for credit scoring, default prediction, and cutoff analysis |
| **Module 8** | Fraud and anomaly detection analytics | Applied foundation for transaction fraud, card-testing velocity features, and anomaly detection |
| **Module 9** | Time-series forecasting and backtesting discipline | Applied foundation for market/financial forecasting, stationarity/differencing, walk-forward validation |
| **Module 10** | Natural language processing and financial text mining | Applied foundation for document classification, sentiment extraction, and financial NLP pipelines |
| **Module 11** | Generative AI applications and responsible deployment | Potential applied extension (often paired with Module 10) and governance controls |
| **Module 12** | Financial crime, RegTech, governance, practitioner judgment | Compliance framing, model risk governance, and analytical discipline |

## Timeline, Support Channels, and Format

Planning backward from the submission deadline prevents data-cleaning or hyperparameter tuning from compressing business interpretation into the final hours. The project spans four sequential phases:

1. **Topic Selection and Initial Scoping:** Defining the business question, verifying data feasibility, and setting boundaries.
2. **Data Sourcing and Exploratory Analysis:** Acquiring data, auditing quality and leakage, and extracting modeling signals.
3. **Model Building and Evaluation:** Enforcing honest splits, benchmarking baselines prior to complex candidates, and logging design rationale.
4. **Writing Up and Presenting Findings:** Translating metrics to business decisions, documenting limitations, and preparing mixed-audience deliverables.

> [!note] Front-Loading Scoping Effort
> Rushing past scoping to begin coding typically fails on vague objectives or inaccessible data; thorough upfront validation prevents downstream rework that technical execution cannot salvage.

### Support Channels and Review

Course **live sessions** (for pressure-testing scoping, sourcing, and methodological trade-offs) and **module discussion prompts** (for articulating approach and reviewing peer designs) mirror pre-coding design reviews with institutional sponsors and risk teams, surfacing hidden data gaps or sharper problem formulations early.

### Individual vs. Group Capstone Formats

| Dimension | Individual Capstone | Group Capstone |
|---|---|---|
| **Decision Ownership** | Unilateral control over scoping, modeling, and narrative | Shared ownership requiring early consensus on methodology and narrative |
| **Feasible Scope** | Must be tightly bounded to solo bandwidth | Can accommodate broader workstreams via task division |
| **Primary Risk** | Over-scoping beyond individual capacity | Coordination overhead and fragmented integration into one unified report |

## Choosing and Scoping a Capstone Topic

A well-scoped financial question respects **materiality**: in finance and auditing, an effect is *material* only if its economic magnitude (losses avoided, margin preserved, review capacity freed) is large enough to alter an institutional decision.

> [!abstract] Definition: Criteria for a Well-Scoped Capstone Topic
> 1. **Single Clear Business Question:** Addresses one focused decision rather than bundled sub-questions.
> 2. **Realistic Data Path:** Verified access to public, documented synthetic, or authorized organizational data.
> 3. **Time-Bounded Feasibility:** Executable within weeks rather than months.
> 4. **Direct Course Alignment:** Anchored to at least one substantive AI/ML technique covered in the curriculum.

### Three-Stage Narrowing Framework

Broad domain interests convert into falsifiable analytical hypotheses via a three-stage funnel:

1. **Stage 1 — Broad Domain:** Select a general financial area (credit risk, fraud, forecasting, financial NLP).
2. **Stage 2 — Specific Subtype or Operational Context:** Isolate one operational problem subtype or product line.
3. **Stage 3 — Concrete, Answerable Question:** Formulate a testable comparative question specifying features, a baseline, and a course technique.

> [!example] Example: Narrowing a Broad Fraud Idea into a Scoped Capstone Question
> Suppose you are interested in fraud analytics from Module 8, and your initial idea is simply *"build a fraud detection model."* Apply the three-stage narrowing framework to transform this broad idea into a concrete, achievable capstone question.

**Solution:**
1. **Broad Domain:** Fraud detection. In finance, "fraud" spans incompatible schemas and stakeholders—**application fraud** (fabricated loan/card identities), **insider trading** (trading on confidential corporate data), **money laundering** (layering illicit proceeds), **insurance claims fraud** (inflated/staged losses), and **payment fraud** (compromised live cards/accounts).
2. **Specific Subtype:** Transaction fraud on real-time payment authorization logs.
3. **Concrete, Testable Question:** *"Can velocity-based features meaningfully improve detection of card-testing fraud specifically, compared to a baseline model without them?"*

This formulation pins down the target phenomenon (rapid micro-probes testing stolen cards), the technical mechanism (rolling-window velocity features from Module 8), and the exact comparative benchmark. $\blacksquare$

### Common Scoping Traps

> [!warning] Three Classic Capstone Scoping Traps
> 1. **Committing Before Confirming Data Availability:** Selecting a topic prior to verifying that accessible, labeled data exists.
> 2. **Chasing Breadth Over Depth:** Bundling multiple techniques superficially instead of executing one focused problem rigorously.
> 3. **Choosing for Impressiveness Over Feasibility and Interest:** Selecting buzzword-heavy architectures that stall under practical data constraints.

### Topic Inspiration and Data Ethics Constraints

Two reliable sources for topic ideas are **professional context** (operational bottlenecks witnessed directly) and **unresolved course tensions**—such as **eKYC onboarding friction** vs. fraud prevention (Week 1), **cloud concentration risk** (Week 2 systemic vulnerability when multiple banks rely on identical cloud providers), or Modules 6–12 discussion prompts. Drawing on workplace experience never relaxes confidentiality or legal constraints: financial records contain strictly regulated **Personally Identifiable Information (PII)** (names, national tax IDs, phone/account numbers) and **Material Non-Public Information (MNPI)** (confidential market-moving corporate figures governed by insider-trading statutes). Capstones must rely strictly on public, synthetic, or formally authorized anonymized/aggregated datasets.

> [!summary] Section 13.1 Summary
> A rigorous capstone delivers depth on one focused financial question anchored to an operational baseline, uniting mandatory Module 5–6 data/validation discipline with one applied module. Plan backward to front-load scoping, apply the three-stage narrowing funnel, verify data access and PII/MNPI compliance before committing, and avoid breadth-over-depth or buzzword traps.

Once a decision-ready question is scoped, the next stage requires securing compliant data, auditing its statistical integrity, and documenting why every modeling decision serves the target business action.

---

# 13.2 Data Sourcing, Exploratory Analysis, and Modelling Documentation

Even a sharply scoped question fails if underlying records violate licensing terms, encode survivorship or selection distortions, or leak post-outcome information, or if modeling choices lack written justification tied to the financial decision.

## Practical Data Sourcing Options

| Sourcing Path | Examples & Typical Use Cases | Key Verification & Documentation Requirements |
|---|---|---|
| **Public Datasets** | Kaggle, government open-data portals, academic repositories | Verify quality, license/terms of use, and fit to the specific question prior to commitment |
| **Synthetic Data** | Programmatically generated tables mirroring course labs when real data is restricted | Explicitly document data-generation assumptions, structural patterns, and extrapolation limits |
| **Organizational Data** | Proprietary workplace or institutional extracts | Obtain formal coursework authorization and verify complete anonymization or aggregation |

Three financial data hazards require explicit verification across all sourcing paths:

1. **Data Licensing and Redistribution Terms:** Publicly viewable regulatory or exchange tables often prohibit scraping or external redistribution.
2. **Survivorship Bias:** Historical market or credit tables omitting bankrupt firms, delisted equities, or closed funds artificially inflate backtested performance.
3. **Selection Bias:** Lending datasets record repayment outcomes exclusively for *approved* applicants, never rejected ones, distorting population risk distributions.

Documented synthetic data is fully valid when real labeled records (e.g., granular card-testing logs or internal underwriting files) cannot be shared, provided generation rules and limits are transparently stated.

## Data Quality Assessment and Exploratory Analysis

### Module 5 Data Quality Audits

Every dataset must undergo systematic inspection across four Module 5 dimensions before modeling:

1. **Missing Values and Informative Missingness:** Test whether missingness is random or target-correlated before imputing. In lending, a missing bureau score frequently identifies a "thin-file" first-time borrower; naive median imputation destroys a genuine risk signal.
2. **Duplicate Records:** Detect exact or near-duplicate rows (e.g., retried payment-gateway settlement messages) that double-count volume or leak entities across train–test splits.
3. **Implausible Outliers:** Separate data corruption (negative counts, paise/rupee or cent/dollar unit mismatches) from valid extreme events (corporate treasury wires, market crashes).
4. **Inconsistent Formatting:** Standardize mixed types, unnormalized category strings, currency symbols inside numeric fields, and mismatched UTC vs. local exchange timestamps.

### Requirements for Exploratory Data Analysis

Strong Exploratory Data Analysis (EDA) delivers three substantive outputs:

- **Transparent Issue Surfacing and Resolution:** Explicit decision logs recording every defect found and its remediation.
- **Purposeful, Question-Driven Visualizations:** Charts directly answering analytical hypotheses rather than decorative heatmaps.
- **Honest Data Limitations:** Candid documentation of sample size limits, selection bias, or narrow historical windows spanning only specific **market regimes** (distinct macroeconomic environments—e.g., low-rate credit booms vs. high-inflation rate-hike downturns—across which correlations shift).

### Linking EDA Findings to Modeling Decisions

Every exploratory finding must visibly govern downstream pipeline choices:

- Severe **class imbalance** ($<1\%$ fraud or rare prime defaults) dictates precision–recall metrics and imbalance strategies (Module 6).
- Time-series **non-stationarity** (drifting mean/variance) justifies differencing or transformation prior to forecasting (Module 9).
- **Informative missingness** or heavy-tailed distributions dictate missingness indicators, transformations, or robust scalers.

> [!note] Time-Boxing Exploratory Analysis
> Because financial datasets yield endless exploratory paths, set a strict time-box deadline to finalize core features and initiate baseline modeling.

## Structuring and Documenting Modeling and Analysis

### Progression of the Modeling Section

1. **Restating the Research Question and Model Fit:** Re-anchor the business question and justify the candidate algorithm family.
2. **Feature Engineering and Domain Justification:** Explain why each constructed feature captures financial signal (e.g., velocity indicators for card-testing, Module 8).
3. **Training Pipeline and Strict Operation Ordering:** Specify the train–test splitting scheme and confirm all scaling, imputation, and resampling occur strictly *after* splitting to prevent **look-ahead bias** (future statistics bleeding into training).
4. **Structured Evaluation and Comparison:** Benchmark candidates on out-of-sample data against transparent baselines (deterministic rules or logistic regression).

### Documenting Rationale ("Why" Over "What")

Code documents *what* ran; narrative must explain **why** each choice fits institutional governance—the standard enforced by a bank's **Model Risk Management (MRM)** team and external auditors:

- **Model Selection Rationale:** Justify trade-offs (e.g., choosing logistic regression for small sample stability or regulatory explainability). Under consumer-lending **adverse action** rules, institutions must furnish declined applicants with specific intelligible denial reasons (e.g., high revolving utilization, recent delinquency), favoring transparent scorecards over opaque black boxes.
- **Metric Selection Rationale:** Align metrics to the decision mechanism—**AUC-ROC** or the **Kolmogorov–Smirnov (KS) statistic** (maximum vertical separation between cumulative score distributions of "bads" and "goods", measuring cutoff discrimination power) for binary credit/fraud ranking, **average precision** for rare-event capture under steep false-alarm costs, and **walk-forward RMSE** for chronological out-of-sample forecasting.

### Honest Result Evaluation and Business Translation

Report problem-appropriate metrics alongside brief summaries of unsuccessful experiments and real limitations—avoiding decontextualized best-run cherry-picking. Crucially, translate statistical lift into **financial materiality** on a stakeholder's profit-and-loss (P&L) statement:

> [!warning] The Most Commonly Missed Step in Capstone Projects
> Failing to translate statistical metrics back into the original business decision leaves stakeholders without an actionable policy. An AUC or RMSE score must be mapped to concrete operational thresholds—such as a recommended loan approval cutoff justified via Module 6's precision–recall cost trade-off.

In credit underwriting, shifting a score cutoff maps to **expected credit loss avoided** versus interest foregone from declined good borrowers, measured in **basis points** ($1\text{ bp} = 0.01\% = 0.0001$; e.g., cutting credit losses from $2.40\%$ to $2.15\%$ equals a $25\text{ bps}$ improvement) of net lending **margin** saved. *(Domain note: unlike SVM geometric boundary margins, financial **margin** means either profitability spread—e.g., net interest margin between lending yields and funding costs—or collateral posted against leveraged trading risk.)* In payment fraud, threshold tuning balances prevented fraud losses against **false-decline revenue preserved** (avoiding customer abandonment from erroneous card blocks) and **analyst review hours saved**.

### Thoughtful Reuse of Course Lab Code

Reusing course infrastructure (Module 2 pipelines, Module 3 reconciliation logic, Module 7 scorecards) is encouraged as *thoughtful adaptation*: every reused block must be understood, tailored to the target schema, and explicitly justified.

> [!summary] Section 13.2 Summary
> Source public, documented synthetic, or authorized organizational data after auditing licenses, survivorship bias, and selection bias. Run Module 5 quality checks, time-box EDA while linking findings directly to pipeline choices, enforce leakage-free operation ordering, document *why* models and metrics fit MRM/adverse-action requirements, report unsuccessful runs honestly, and translate statistical metrics into financially material P&L actions.

Having established sound data auditing and modeling documentation, Section 13.3 details how submissions are graded, which pitfalls trigger rejection, and how to defend findings before mixed institutional audiences.

---

# 13.3 Evaluation Criteria, Common Pitfalls, Presenting Findings, and Course Closure

Even rigorous modeling fails to influence capital allocation or underwriting policy if reviewers detect overclaimed generalization, retroactive analysis, or unclear mixed-audience communication.

## Evaluation Rubric

Capstone evaluation mirrors the pre-deployment review checklist of a bank's **Model Risk Management (MRM)** team or **Credit Committee** across four dimensions:

| Evaluation Dimension | What Reviewers Assess | Signal of Strong Performance |
|---|---|---|
| **1. Problem Framing and Business Relevance** | Clarity, motivation, and answerability of the question using selected data and methods | Tightly scoped financial decision, verified data fit, clear question–method alignment |
| **2. Technical Execution** | Correct application of course techniques, split integrity, and imbalance/data handling | Leakage-free pipeline order, realistic baselines, domain-justified features, matched metrics |
| **3. Critical Thinking and Honest Limitation Assessment** | Candid engagement with model boundaries rather than uncritical overconfidence | Explicit discussion of data gaps, generalization limits, failed runs, and concrete next steps |
| **4. Communication and Clarity** | Standalone readability and clear linkage from technical outputs to practical decisions | Clean structure, purposeful visuals, transparent logs, explicit business translation |

Algorithmic complexity is not a rubric criterion; an airtight logistic regression or gradient-boosted baseline with clean validation and a clear policy recommendation outscores an unexamined complex model lacking decision linkage. Reading the grading rubric line by line prior to finalization is a high-leverage verification habit.

## Common Evaluation Pitfalls and Pre-Submission Self-Check

Two predictable failure modes undermine otherwise sound technical work:

> [!warning] Pitfall 1: Overclaiming Results
> Asserting live production readiness without candid caveats ignores **assumption risk** (the assumption that future regimes match historical training data). Deploying an unguarded model when rates, inflation, or fraud tactics shift creates unhedged financial **exposure** *(domain note: unlike ordinary publicity/contact, financial **exposure** is the concrete monetary amount at risk of loss upon default, counterparty failure, or fraud)*. Risk committees trust **failure-mode honesty**—explicitly defining where the model must not be trusted (e.g., unseen new-to-credit segments or macro shocks).

> [!warning] Pitfall 2: Insufficient or Retroactive Exploratory Analysis
> Skipping upfront EDA leaves silent data defects in the pipeline and produces token post-hoc charts that reviewers immediately recognize as disconnected from modeling decisions.

### Pre-Submission Self-Check

Audit the finalized submission against four decisive questions:

1. **Question-to-Result Alignment:** Does the initial business framing connect logically to final empirical outputs and policy recommendations?
2. **Decision Justification:** Is *why* each data, feature, split, and modeling choice was made explicitly documented?
3. **Honest Limitations:** Are inconvenient data or modeling caveats stated plainly rather than omitted?
4. **Standalone Clarity:** Can an unfamiliar reviewer follow the full chain of reasoning independently?

## Presenting Findings to a Mixed Audience

Institutional financial reviews convene three distinct stakeholder groups simultaneously:

- **Business Leaders:** **Credit Committee** chairs (approving lending policy), **Underwriting Leads** (setting risk acceptance rules), **Portfolio Managers** (allocating investment capital), and **Operations Heads** (managing fraud/collections staffing)—focused on P&L impact, customer friction, and operational feasibility.
- **Risk and Compliance Reviewers:** **Chief Risk Officers (CROs)** (accountable for firm-wide risk appetite), **Heads of Compliance**, independent **MRM** reviewers, internal **auditors**, and **regulatory examiners**—focused on legal defensibility, explainability, subgroup fairness, audit trails, and tail-risk controls.
- **Technical Peers:** Data scientists and quantitative researchers—probing split integrity, leakage, baseline fairness, statistical uncertainty, and reproducibility.

To serve all three groups, practitioners separate deliverables into a decision-first **executive summary** (question, headline finding with uncertainty, concrete recommendation, explicit non-claims) backed by a reproducible **technical appendix** (feature audits, validation benchmarks, calibration diagnostics, code).

### Presentation Guidelines

1. **Lead with the Business Question and Key Finding First:** State the decision problem and headline result in plain language before presenting algorithms or pipelines.
2. **Use Visuals Over Dense Numeric Tables:** Communicate distributions, trade-offs, and model behavior via clean, purposeful plots.
3. **Pass the One-Sentence Simplicity Test:** Distill your most complex technical mechanism into one clear, jargon-free sentence; inability to do so signals incomplete conceptual clarity.

### Handling Limitation Questions

Inside an MRM committee, challenging model assumptions is an explicit reviewer mandate. Responses must avoid both defensive deflection and excessive hedging. Note the overloaded term **validation**: in ML notebooks, it refers to a holdout split for tuning; in regulated banking, **model validation** is a formal independent review (conducted separately from model developers) testing conceptual soundness, data lineage, stress-scenario sensitivity, and out-of-time stability across distinct **market cycles** (multi-year expansions, credit booms, slowdowns, and recessions).

> [!example] Example: Responding Confidently to a Production-Readiness Limitation Question
> During your capstone presentation, a business stakeholder or risk reviewer asks whether your top-performing financial model is ready to deploy directly into live production. Craft a confident, balanced response that acknowledges real boundaries without undermining the genuine value of your findings.

**Solution:**
*"This model performs well specifically on the historical period I tested, but I would want to validate it further across an additional, different market cycle before fully trusting it in live production use."*

This response defends the empirical result on its tested domain, refuses to extrapolate backtest performance unconditionally, and specifies the exact institutional validation step required prior to live capital or customer exposure. $\blacksquare$

## Enduring Practitioner Discipline

> [!theorem] Core Pillars of Enduring Financial AI Practitioner Discipline
> 1. **Problem First, Model Second:** Anchor every project in a concrete, decision-relevant financial question before selecting algorithms.
> 2. **Problem-Matched Evaluation:** Align validation splits, operational baselines, and metrics to real decision constraints.
> 3. **Point-in-Time Honesty:** Enforce strict boundaries between information observable at decision time (e.g., accounting for delayed earnings releases or post-delinquency collections flags) and hindsight knowledge.
> 4. **Transparent Communication:** Present evidence-bounded results and explicit limitations clearly to non-specialist decision-makers.

### Continuing Education and Regulatory Monitoring

Sustaining practitioner competence requires tracking evolving technical and regulatory standards—including supervisory circulars and annual reports issued by central banks such as the **Reserve Bank of India (RBI)** (India's central bank and primary banking, credit, and payments regulator governing AI governance, digital lending, fraud controls, and operational risk) alongside global supervisory bodies.

> [!summary] Section 13.3 Summary
> Capstones are graded on problem framing, technical execution, critical limitation assessment, and communication clarity. Avoid overclaiming production readiness (assumption risk and unguarded exposure) and retroactive EDA, apply the four-question self-check, separate executive summaries from technical appendices for mixed audiences, apply the one-sentence simplicity test, distinguish ML validation splits from cross-cycle institutional model validation, and uphold the four pillars of practitioner discipline.

Section 13.4 operationalizes every rubric criterion, helper diagnostic, and governance checkpoint inside the End-to-End Capstone Workbook.

---

# 13.4 Experiential Learning: End-to-End Capstone Workbook

The Week 13 lab (`Week13_Capstone_Workbook.ipynb`) provides an analytical scaffold, five reusable diagnostic helpers, and mandatory checkpoints across an $11$-hour recommended workflow, leaving the financial question, dataset, and modeling method to the practitioner.

## Lab Scenario, Audience, Tracks, and Effort Budget

The deliverable targets the three-stakeholder **mixed audience**—a **business head** (decisions, friction, value), a **risk and compliance reviewer** (leakage, fairness, explainability, monitoring, governance), and a **technical peer** (split integrity, baselines, uncertainty, reproducibility). A companion file (`Week13_Worked_Example.ipynb`) demonstrates target execution standards; **copying its topic is prohibited**. Only Python, `pandas`, `numpy`, `scikit-learn`, and `matplotlib` are required, with no paid services needed (any voluntary paid tool must be disclosed in Section 1 alongside a free alternative).

### Three Project Tracks

| Track | Approach | Ideal When |
|---|---|---|
| **Track A: Public Dataset** | Source a public financial dataset from `dataset_guide.md` or independently (verifying license/terms) | Seeking realistic external sourcing, schema, and bias verification |
| **Track B: Extend an Earlier Lab** | Reuse a Week 5–12 lab dataset to answer a **new** question via a **different** modeling method | External access is restricted or timeline is compressed |
| **Track C: Own Synthetic Data** | Programmatically generate a dataset with documented assumptions and at least one deliberately planted flaw (e.g., informative missingness, severe imbalance, temporal shift) | No suitable public dataset exists for the target hypothesis |

## Diagnostic and Evaluation Helper Functions

The Setup cell sets `RANDOM_STATE = 42` and provides five helpers enforcing Module 5, 6, and 13 discipline:

### 1. Data Quality Audit: `quality_report(df)`

For a DataFrame `df` with $N$ rows and $p$ columns, prints $N$, $p$, and exact duplicate row count, returning a per-column summary:

- `dtype`: Stored data type string (detecting numeric amounts or dates ingested as text).
- `missing_%`: $100 \cdot \text{mean}(\text{isna})$ rounded to $1$ decimal place (flagging informative-missingness checks).
- `distinct`: `nunique()` non-null unique value count (separating binary flags, zero-variance constants, and near-unique IDs).
- `example`: `df.iloc[0]` sample entry for rapid unit and format inspection.

### 2. Automated Target Leakage Screening: `leakage_scan(df, target, threshold=0.75)`

Screens candidate predictors against binary target $y \in \{0, 1\}$ to catch post-outcome fields (e.g., `collections_status`, `chargeoff_amount`, `dispute_resolution_code`):

1. **Identifier Filtering:** Skips any column $c$ with $\text{nunique}(c) \ge 0.95 \cdot N$.
2. **Uniform Numeric Preparation:** Encodes non-numeric columns via `astype("category").cat.codes` and temporarily imputes missing values with the column median.
3. **Symmetric Single-Column ROC-AUC:** Computes standalone ROC-AUC $a_c = \text{AUC}(y, x_c)$ and folds inverse monotonic relationships symmetrically:
   $$
   \text{AUC}_{\text{sym}}(c) = \max\bigl(a_c,\; 1 - a_c\bigr) \in [0.5, 1.0]
   $$
   Thus, strongly inverse post-outcome leaks (e.g., `days_before_writeoff` with $a_c = 0.08$) receive the same suspicion score ($0.92$) as positively correlated leaks.
4. **Suspicion Flagging:** Sorts features descending by $\text{AUC}_{\text{sym}}(c)$ and flags `suspicious = True` whenever $\text{AUC}_{\text{sym}}(c) \ge 0.75$.

> [!note] Interpreting Flagged Columns
> A flagged column ($\text{AUC}_{\text{sym}}(c) \ge 0.75$) is either an unusually strong legitimate driver or a hindsight leak; domain point-in-time auditing determines whether to retain or drop it.

### 3. Quantifying Metric Uncertainty: `bootstrap_ci(metric_fn, y, scores, n=1000, seed=RANDOM_STATE, level=95)`

Computes a non-parametric **percentile bootstrap confidence interval** for any scalar `metric_fn(y, scores)`:

1. Initialize NumPy RNG with `seed=42`.
2. Repeat $n = 1000$ iterations: sample $N$ indices uniformly with replacement from $\{0, \dots, N-1\}$.
3. **Single-Class Guard:** Evaluate `metric_fn(y[i], scores[i])` only when $\min(y_i) \neq \max(y_i)$, preventing undefined ROC-AUC on rare-event resamples containing zero positives or zero negatives.
4. Return empirical percentile bounds rounded to $3$ decimal places:
   $$
   \text{CI}_{\text{level}} = \left[\, Q_{\frac{100 - \text{level}}{2}}(\text{vals}),\;\; Q_{100 - \frac{100 - \text{level}}{2}}(\text{vals}) \,\right]
   $$
   For `level=95`, this yields $[Q_{2.5}(\text{vals}), Q_{97.5}(\text{vals})]$. Overlapping CIs (e.g., an ensemble's $[0.740, 0.840]$ vs. logistic regression's $[0.750, 0.830]$) indicate insufficient statistical evidence to justify higher model complexity and governance overhead.

### 4. Probability Calibration Check: `calibration_table(y, p, bins=5)`

When decisions rely on calibrated probabilities $\hat{p}_i$ (loan pricing, reserve sizing, insurance underwriting) rather than rank ordering alone, AUC is insufficient. `calibration_table` ranks predictions deterministically (`d.p.rank(method="first")`), partitions into $k = 5$ quintiles via `pd.qcut`, and reports per bin $b$:

- `cases`: Observation count in bin $b$.
- `mean_predicted`: Average predicted probability $\bar{p}_b$.
- `observed_rate`: Empirical event rate $\bar{y}_b$.

Well-calibrated models exhibit tight alignment between $\bar{p}_b$ and $\bar{y}_b$ and monotonic progression across bins $1\text{--}5$; systematic divergence requires post-hoc calibration or warns against treating raw scores as true probabilities.

### 5. Operational Capacity Evaluation: `capacity_report(y, scores, share=0.10)`

Evaluates operational impact when staffing restricts action to the top fraction $s = \text{share}$ (default $10\%$) of volume $N$:

1. Set queue size $n = \text{round}(s \cdot N)$.
2. Rank descending by score (rounded to $8$ decimals) with deterministic index tie-breaking via `np.lexsort((np.arange(len(y)), -np.round(scores, 8)))`, selecting the top $n$ indices $T$.
3. Compute five operational metrics, where $\bar{y} = \frac{1}{N}\sum_{i=1}^N y_i$ is the portfolio base rate:
   $$
   \begin{aligned}
   \text{acted\_on} &= n \\
   \text{found} &= \sum_{i \in T} y_i \\
   \text{precision} &= \frac{1}{n} \sum_{i \in T} y_i = \bar{y}_T \\
   \text{recall} &= \frac{\sum_{i \in T} y_i}{\sum_{i=1}^{N} y_i} \\
   \text{lift} &= \frac{\bar{y}_T}{\bar{y}}
   \end{aligned}
   $$

For example, if $N = 10{,}000$ daily transactions have a $1\%$ fraud base rate ($\bar{y} = 0.01$, $100$ true frauds) and capacity allows inspecting $s = 10\%$ ($n = 1{,}000$), a model capturing $70$ true frauds in $T$ achieves $\text{precision} = 7.0\%$, $\text{recall} = 70\%$, and $\text{lift} = 0.07 / 0.01 = 7.0\times$ over random sampling.

## Eight-Section Capstone Workflow and Checkpoints

Four institutional risk controls anchor Sections 0–7: **temporal drift** checks (monitoring shifts in borrower demographics, inflation, or fraud tactics across time), **group-based splits** (keeping all records per entity/customer strictly on one side of train–test to prevent memorization), **subgroup error analysis** (auditing disproportionate false declines or misses across segments for fair-lending/reputational risk), and **Model Cards** with **post-launch monitoring and review triggers** (quantitative tripwires on hit rate, calibration, or score stability mandating re-validation or shutdown).

| Section | Suggested Time | Core Deliverable & Analytical Tasks | Mandatory Checkpoint Question |
|---|---|---|---|
| **Section 0: Scope Your Project** | $\sim 1$ hour | One-page statement covering: (1) stakeholder & decision, (2) exact question, target, unit of analysis, (3) decision-aligned success measure vs. simple alternative, (4) constraints (capacity, horizon, permitted/prohibited data), (5) $\ge 2$ explicit out-of-scope items, (6) dated checkpoint plan | **Checkpoint 0:** Could someone else tell, from your statement alone, what a *failed* project would look like? |
| **Section 1: Source Data & Keep a Log** | $\sim 1$ hour | Complete 6-field **Data Source Log** (source & link, license & terms, date accessed, size & period, target definition/recording method, known limitations); explain what the data can and cannot answer | **Checkpoint 1:** Do you have the right to use and to share (or describe) this data in your project? (If unsure, switch datasets.) |
| **Section 2: Understand Data Before Modelling** | $\sim 2$ hours | Run `quality_report` and test target-dependent missingness; check target balance and temporal drift; run `leakage_scan` and drop post-prediction columns; build $\ge 3$ purposeful charts titled with the question each answers | **Checkpoint 2:** Write down every column you removed or changed, and why. |
| **Section 3: Plan & Build Your Model** | $\sim 2.5$ hours | Justify deployment-matched split (random, time-based, or group-based) touching test set *once* at end; build $\ge 2$ baselines (trivial + simple explainable rule/logistic regression); compare candidates via training-only CV/validation; complete 4-column decision table (`choice \| alternatives \| evidence \| decision`) | **Checkpoint 3:** If your stronger model is not clearly better than the simple one, what will you recommend? |
| **Section 4: Evaluate Honestly** | $\sim 1.5$ hours | Single untouched test-set run: report decision-aligned metrics vs. baselines (using `capacity_report` under review constraints), attach `bootstrap_ci` to headline metric, run `calibration_table` if using probabilities (+ remediation plan if miscalibrated), conduct subgroup error analysis, list broader trust checks | **Checkpoint 4:** State your result in one sentence a business head would understand, including the uncertainty. |
| **Section 5: Limitations, Risks & Governance** | $\sim 1$ hour | Complete 7-item **Model Card**: intended & non-intended use, data & limits, performance with uncertainty, worse-performing segments, user/auditor explainability, post-launch monitoring & review triggers, governance risks (Modules 7, 11, 12) | **Checkpoint 5:** Which single limitation worries you most, and what would reduce it? |
| **Section 6: Present to a Mixed Audience** | $\sim 1$ hour | Draft a $\le 200$-word business-head executive summary (question, answer, uncertainty, recommendation, explicit non-claims) plus a **five-slide** outline (each slide's title and single core point) | *(Communication deliverable bridging business, risk, and technical audiences)* |
| **Section 7: Carrying Your Skills Forward** | $\sim 1$ hour *(ungraded)* | Complete 3-step career reflection: (1) rate confidence ($1$–$5$) with evidence across $8$ skill areas, (2) choose $2$ of $7$ financial career pathways, (3) build a concrete **90-day** learning plan with success criteria | *(Personal career roadmap; ungraded)* |

### Section 7 Deep Dive: Skills Inventory and Career Pathways

1. **Step 1 — Eight Course Skill Areas:** Rate confidence ($1$ = *just met it* to $5$ = *could teach it*) with one concrete piece of evidence across:
   - Data quality, sourcing, and pipelines (Modules 2, 5)
   - Supervised models and honest evaluation (Modules 6, 13)
   - Credit risk, scorecards, and explainability (Modules 7, 4)
   - Fraud and financial-crime analytics (Modules 8, 12)
   - Time series and market analytics (Module 9)
   - Text mining and generative AI (Modules 10, 11)
   - Governance, regulation, and responsible AI (Modules 3, 7, 11, 12)
   - Communicating results to non-specialists (Module 13)
2. **Step 2 — Seven Financial Services Pathways:** Select two pathways from the unranked map (e.g., **model-validation work** inside MRM independently stress-testing models; **compliance, governance, and RegTech analytics** building KYC/AML surveillance and reporting):
   - Credit-risk and model-validation work (Modules 6–7)
   - Fraud and financial-crime analytics (Modules 8, 12)
   - Quantitative and market analytics (Modules 4, 9)
   - Data and machine-learning engineering (Modules 2, 5, 11)
   - Text and generative-AI applications (Modules 10–11)
   - Compliance, governance, and RegTech analytics (Modules 11–12)
   - Product and strategy roles requiring critical evaluation of AI systems (Modules 1–3, 12)
3. **Step 3 — Grounded 90-Day Plan:** Define next skills, domain knowledge, and tools for each chosen pathway, one concrete $90$-day deliverable, and an explicit verification signal, cross-checked against practitioner conversations and live job specifications.

## Final Pre-Submission Verification Checklist

Every finalized workbook must pass five pre-flight gates:

1. **End-to-End Reproducibility:** Clean top-to-bottom execution without errors.
2. **Single-Touch Test Integrity:** Held-out test partition evaluated *exactly once* after locking all modeling choices.
3. **Full Feature Audit Trail:** Every dropped or transformed column explicitly logged with rationale.
4. **Contextualized Headline Performance:** Headline test metric paired with `bootstrap_ci` bounds and benchmarked against baselines.
5. **Evidence-Bounded Claims:** Limitations stated candidly with zero unsubstantiated claims.

Across Weeks 1–13, durable competence in financial AI rests not on algorithmic novelty, but on **falsifiable scoping, leakage-free validation, quantified uncertainty, subgroup accountability, governance awareness, and candid executive communication**.

---

# Skeleton Index

## 13.1 Capstone Requirements, Course Integration, and Topic Scoping

### Core Capstone Requirements
- Define the core capstone mandate, list its four integrated analytical pillars, and contrast an institutional financial baseline against a generic ML baseline.
- Explain why depth on one focused problem outperforms breadth across techniques in capstone evaluation.
- Map how foundational course modules integrate with applied modules, defining reconciliation matching logic, default and scorecard cutoff analysis, card-testing velocity features, walk-forward backtesting, and RegTech/model risk governance.

### Timeline, Support Channels, and Format
- Outline the four stages of a backward-planned capstone timeline and justify front-loading scoping effort.
- Identify the course support channels and explain the value of early verbal design reviews.
- Compare individual versus group capstone formats across decision ownership, feasible scope, and primary risks.

### Choosing and Scoping a Capstone Topic
- Define financial materiality in project scoping and state the four criteria of a well-scoped capstone topic.
- Outline the three-stage narrowing framework for converting a broad interest into a falsifiable question.
- **Worked Example (Narrowing a Broad Fraud Idea into a Scoped Capstone Question):** Suppose you are interested in fraud analytics from Module 8, and your initial idea is simply *"build a fraud detection model."* Apply the three-stage narrowing framework to transform this broad idea into a concrete, achievable capstone question.
- Identify the three common capstone scoping traps and explain why each undermines execution.
- Explain how to draw topic inspiration from professional context and course discussions (including eKYC onboarding friction and cloud concentration risk) while upholding PII, MNPI, and confidentiality obligations.

## 13.2 Data Sourcing, Exploratory Analysis, and Modelling Documentation

### Practical Data Sourcing Options
- Compare public datasets, synthetic data, and organizational data across typical use cases and verification/documentation duties.
- Explain how licensing restrictions, survivorship bias, and selection bias distort financial datasets.

### Data Quality Assessment and Exploratory Analysis
- List the four Module 5 data quality audit checks and explain how informative missingness differs from random missingness in financial records.
- State the three hallmarks of strong exploratory analysis, including why shifting market regimes constrain historical generalization.
- Explain how EDA findings must shape downstream modeling choices across class imbalance, non-stationarity, and informative missingness, and justify time-boxing EDA.

### Structuring and Documenting Modeling and Analysis
- Outline the four-step progression of a modeling section, including strict pipeline ordering relative to train–test splits to prevent look-ahead bias.
- Distinguish documenting *what* ran from documenting *why* choices fit institutional review—covering adverse action rules, MRM scrutiny, AUC-ROC, the Kolmogorov–Smirnov (KS) statistic, average precision, and walk-forward RMSE.
- State the principles of honest result evaluation and identify the most commonly missed capstone step: translating statistical lift into financial materiality (expected loss avoided, basis points of margin saved—disambiguating financial vs. ML *margin*—false-decline revenue preserved, and analyst hours saved).
- State the criteria separating thoughtful reuse of course code from blind copy-pasting.

## 13.3 Evaluation Criteria, Common Pitfalls, Presenting Findings, and Course Closure

### Evaluation Rubric
- Define the four capstone evaluation dimensions and the signals of strong performance in each, and explain why reviewing the rubric proactively matters.

### Common Evaluation Pitfalls and Pre-Submission Self-Check
- Analyze the two major evaluation pitfalls—overclaiming results (assumption risk, financial exposure, and failure-mode honesty) and insufficient/retroactive EDA.
- State the four questions in the pre-submission self-check.

### Presenting Findings to a Mixed Audience
- Contrast the priorities of business leaders, risk/compliance reviewers, and technical peers, and explain why deliverables separate an executive summary from a technical appendix.
- State the three practical presentation guidelines, including the diagnostic role of the one-sentence simplicity test.
- Explain how to handle limitation questions constructively without defensive deflection or excessive hedging, distinguishing ML validation splits from cross-cycle institutional model validation.
- **Worked Example (Responding Confidently to a Production-Readiness Limitation Question):** During your capstone presentation, a business stakeholder or risk reviewer asks whether your top-performing financial model is ready to deploy directly into live production. Craft a confident, balanced response that acknowledges real boundaries without undermining the genuine value of your findings.

### Enduring Practitioner Discipline
- State the four pillars of enduring financial AI practitioner discipline, highlighting point-in-time honesty, and identify post-course channels for tracking technical and regulatory developments (including central bank circulars such as RBI reports).

## 13.4 Experiential Learning: End-to-End Capstone Workbook

### Lab Scenario, Audience, Tracks, and Effort Budget
- Describe the analyst role, the three target stakeholder perspectives, and the rules governing `Week13_Worked_Example.ipynb` and paid services.
- Compare Tracks A, B, and C across analytical approach and optimal use cases.

### Diagnostic and Evaluation Helper Functions
- Explain the outputs of `quality_report(df)` and the financial data defects each field surfaces.
- Trace the algorithm of `leakage_scan(df, target, threshold)` (identifier filtering, encoding/imputation, symmetric single-column ROC-AUC, flagging) and explain why flagged columns require domain point-in-time judgment.
- Explain the resampling mechanism, single-class guard, percentile interval construction, and decision interpretation of `bootstrap_ci(metric_fn, y, scores, n, seed, level)`.
- Explain how `calibration_table(y, p, bins)` partitions predictions, diagnoses miscalibration, and protects downstream pricing and reserving.
- Derive the five operational quantities computed by `capacity_report(y, scores, share)` (including tie-breaking, precision, recall, and lift) and interpret their value under constrained staffing.

### Eight-Section Capstone Workflow and Checkpoints
- Explain the institutional roles of temporal drift checks, group-based splits, subgroup error analysis, and Model Cards with post-launch monitoring and review triggers.
- **EL Lab Task (Section 0 — Scope Your Project):** Produce a complete one-page project statement covering the stakeholder and decision, exact question/target/unit, decision-aligned success measure against a simple alternative, operational and data constraints, explicit out-of-scope items, and a dated checkpoint plan. Then answer Checkpoint 0: could someone else tell, from your statement alone, what a *failed* project would look like?
- **EL Lab Task (Section 1 — Source Data and Keep a Log):** Complete the six-field Data Source Log (source and link, license and terms of use, date accessed, size and period covered, target definition/recording method, known limitations), explain why the dataset can answer your question and what it cannot tell you, and verify Checkpoint 1 regarding your right to use and share or describe the data.
- **EL Lab Task (Section 2 — Understand Data Before Modelling):** Execute `quality_report` and test whether missingness depends on the target, inspect target class balance and temporal behavior, run `leakage_scan` to perform a point-in-time feature audit, construct purposeful charts titled with the specific question each answers, and fulfill Checkpoint 2 by documenting every removed or modified column and its rationale.
- **EL Lab Task (Section 3 — Plan and Build Your Model):** Select and justify a deployment-matched split (random, time-based, or group-based) keeping the test split untouched until final evaluation; build trivial and simple explainable baselines; compare stronger candidate models using training-only cross-validation or validation splits; compile a four-column modeling decision table (`choice | alternatives | evidence | decision`); and answer Checkpoint 3 on what you will recommend if the stronger model does not clearly beat the simple baseline.
- **EL Lab Task (Section 4 — Evaluate Honestly):** Perform a single test-set evaluation comparing candidate models against baselines (using `capacity_report` if action capacity is constrained), attach a `bootstrap_ci` uncertainty range to the headline metric, inspect probability calibration via `calibration_table` with a remediation plan if miscalibrated, run subgroup error analysis to assess uneven mistake burdens, identify broader trust checks, and answer Checkpoint 4 by stating the result and its uncertainty in one sentence for a business head.
- **EL Lab Task (Section 5 — Limitations, Risks, and Governance):** Complete the seven-item Model Card (intended and non-intended uses, data and limits, performance with uncertainty, worse-performing segments, user/auditor explainability, post-launch monitoring and review triggers, and governance risks) and answer Checkpoint 5 identifying the single most concerning limitation and how to reduce it.
- **EL Lab Task (Section 6 — Present to a Mixed Audience):** Draft a concise one-page executive summary for a business head (within the $200$-word limit covering question, answer, uncertainty, recommendation, and explicit non-claims) and design a five-slide deck outline specifying each slide's title and single core message.
- **EL Lab Task (Section 7 — Carrying Your Skills Forward):** Complete the three-step self-reflection: rate confidence ($1$–$5$) with evidence across the eight course skill areas, select two of the seven financial-services career pathways, and draft a concrete $90$-day learning plan with verifiable success criteria.

### Final Pre-Submission Verification Checklist
- List all five verification gates in the final pre-submission checklist and explain the methodological failure each check prevents.
