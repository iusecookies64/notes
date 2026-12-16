Weeks 1–4 mapped the institutional domains of finance—digital public infrastructure, cloud and distributed ledger engineering, capital markets asset servicing, investment management, and insurance. Across every vertical, production AI models depend on the provenance, quality, governance, and causal integrity of incoming financial records. Week 5 bridges domain foundations to applied ML (starting in Week 6) across four stages: categorizing financial data sources (Section 5.1), auditing data quality and Indian regulatory governance (Section 5.2), building auditable pipelines and point-in-time features (Section 5.3), and executing an end-to-end NBFC loan-origination data lab (Section 5.4).

# 5.1 Financial Data Sources: Market, Alternative, and Transactional Data

## Module Context: Why Data Foundations Matter

In regulated financial services, sourcing, auditing, governing, and engineering data consumes more practitioner effort than model selection or hyperparameter tuning. Every applied modeling module from Module 6 onward assumes five core data competencies:
1. **Sourcing** appropriate internal and external financial datasets.
2. **Assessing and remediating data quality** systematically prior to modeling.
3. **Complying with governance and regulatory boundaries** on privacy, residency, consent, and auditability.
4. **Designing resilient, monitorable data pipelines** from operational ledgers to analytical stores.
5. **Engineering leakage-free features** grounded in economic causality.

## Market Data

> [!abstract] Definition: Market Data
> **Market data** consists of structured, standardized records of execution prices, trading volumes, and live quotes for traded financial securities.

A **traded financial security** is a transferable financial contract (equity, bond, or derivative). Market data captures three core primitives: **prices** (execution values over bars such as minute or daily intervals), **trading volume** (shares or contracts transacted, indicating liquidity and conviction), and **quotes** (highest active **bid** and lowest active **ask** prices). Data originates from regulated **securities exchanges** (e.g., **NSE**, **BSE**), specialized market-data vendors, and programmatic APIs. In parallel, **publicly listed companies** publish statutory **quarterly and annual financial statements** (revenue, earnings, debt, cash flows), driving **price discovery** as buyers and sellers reprice securities around unexpected disclosures (e.g., an immediate equity sell-off following elevated quarterly loan losses).

Market data is clean and standardized, yet its universal availability creates an economic paradox: obvious statistical patterns in public price/volume feeds are exploited simultaneously by competing desks, pushing prices to equilibrium and eroding standalone predictive edge—a phenomenon termed **signal decay** (**alpha decay**).

> [!note] Overloaded Term: "Alpha" in Finance vs. Statistics/ML
> In statistics and ML, $\alpha$ typically denotes a significance threshold, learning rate, or regularization weight. In investment finance, **alpha** denotes the risk-adjusted excess return earned above a market benchmark; once a signal is widely traded, its alpha decays toward zero.

## Alternative Data

When public exchange feeds are rapidly arbitraged, analysts seek orthogonal real-economy proxies via **alternative data**.

> [!abstract] Definition: Alternative Data
> **Alternative data** comprises non-traditional datasets outside standard exchange price/volume feeds and statutory corporate financial statements used to inform investment and risk decisions.

Production examples include:
- **Satellite imagery:** Vehicle counts in retail parking lots or shadow lengths on oil storage tanks to estimate sales or inventory ahead of quarterly earnings.
- **Social, online, and print media sentiment:** NLP sentiment extraction over news, investor forums, and commentary to track reputation or demand shifts.
- **Aggregated web traffic:** Consumer traffic trends on e-commerce, airline, or SaaS portals as leading revenue indicators.
- **Aggregated credit card transaction panels:** Anonymized, aggregated card-spend feeds tracking real-time retail revenue before official filings.

Alternative data is typically unstructured (images, text) or semi-structured (web logs, irregular panels), requiring extensive parsing and noise filtering to separate genuine economic signal from promotional hype or manipulation.

### Why Alternative Data Has Surged in Importance

Two structural drivers explain the growth of alternative data:
1. **Diminishing Informational Edge in Traditional Feeds:** Universal, millisecond-level institutional parsing of exchange feeds and financial filings pushes funds toward orthogonal datasets not yet priced in.
2. **Elastic Cloud and Big Data Compute (Module 2):** Scalable cloud storage and distributed processing make ingesting terabytes of daily imagery or clickstreams economically viable.

### Practical Risks of Working with Alternative Data

- **Variable Quality and Silent Methodological Drift:** Vendors may modify image-processing pipelines, switch satellite sensors, or alter geographic sampling without disclosure. Unlike ML *data drift* (shifts in real-world behavior), vendor-induced **methodological drift** alters measurements due to instrumentation changes.
- **Licensing and Usage Restrictions:** Commercial contracts restrict permitted usage (internal research vs. live trading vs. redistribution), creating legal liability if violated.
- **Privacy and Compliance Risk:** Behavioral datasets (card panels, geolocation traces) pose personal privacy and consent hazards—and carelessly acquired non-public vendor feeds can trigger insider-trading compliance violations. Educational labs therefore restrict usage to public, licensed, or synthetic data.

## Source Due Diligence Checklist

Before modeling any dataset—external vendor feed, API, or internal extract—practitioners conduct a four-point **due diligence** audit:
1. **Provenance:** Origin and collection mechanism (e.g., verified payroll bank credits vs. self-reported web forms).
2. **Timeliness:** Refresh cadence and latency relative to the decision horizon (quarterly feeds cannot support daily signals).
3. **Coverage:** Alignment with target population, time span, and geography (e.g., affluent metro card panels misrepresent semi-urban demand).
4. **Known Limitations:** Explicit documentation of sampling biases, outage gaps, or historical methodology changes.

> [!warning] Absence of Documentation Is Itself a Signal
> Missing documentation on gaps, biases, or methodology shifts—whether from an external vendor or an internal team—indicates the dataset has likely never been audited and must be treated as a substantive risk flag.

## Transactional Data

> [!abstract] Definition: Transactional Data
> **Transactional data** is granular, timestamped event data generated as an operational byproduct of financial activity—including payments, transfers, loan repayments, card swipes, and exchange-level trade executions.

Unlike licensed external feeds, institutional transactional logs are generated and owned outright by banks, payment processors, and lenders. At the securities exchange level, specialized transactional disclosures also carry predictive signals in Indian markets:
- **Bulk Deals and Block Deals:** A **bulk deal** is an on-screen exchange trade where a single client's daily buy or sell quantity exceeds a statutory threshold (e.g., $0.5\%$ of listed shares), disclosed post-market. A **block deal** is a single privately negotiated high-value institutional trade executed through a dedicated exchange window to prevent screen-price disruption.
- **Promoter Buying, Buybacks, and Selling:** **Company promoters** (founding individuals, families, or controlling corporate groups with internal operational visibility) purchasing shares—or corporate **share buybacks** using company cash—often signal confidence, whereas sustained promoter selling flags caution.
- **Promoter Share Pledging:** Promoters pledging equity as loan **collateral** introduce forced-liquidation risk: sharp stock declines can trigger lender margin calls and open-market collateral sales, accelerating price drops.

### Defining Characteristics of Transactional Data

1. **High Volume and Velocity:** Continuous, near-real-time event generation requiring Module 2 big-data scalability.
2. **Structured Yet Event-Level Granular:** Timestamped individual actions (swipes, transfers, installments) causing rapid table growth.
3. **High Sensitivity:** Tightly coupled to **Personally Identifiable Information (PII)**—names, account numbers, tax IDs, phone numbers, and geolocation—mandating encryption, strict access control, and statutory compliance.

### Primary Analytical Applications

- **Fraud Detection (Module 8):** Upon transaction initiation and authentication (e.g., mobile **One-Time Password [OTP]**), real-time APIs pass user ID, amount, geolocation (latitude/longitude), and device metadata to a binary fraud classifier. Anomalous behavior (e.g., high-value off-hours transfer from an unfamiliar device in a distant city) triggers automated voice-call verification to the customer's registered phone; the binary confirmation ($1$/Yes or $0$/No) either blocks confirmed fraud or clears the payment and logs a **false positive** (minimizing customer friction and call-center load).
- **Credit Risk Modeling (Module 7):** Historical repayment logs are primary predictors of **credit default risk** (breaching a legally binding debt obligation, distinct from a CS default parameter).
- **Customer Segmentation and Personalization:** Observed spending, saving, and repayment behavior informs tailored credit and wealth offers.

> [!note] Institutional Data vs. Safe Course Labs
> Live banking logs are strictly confidential; applied finance labs therefore use anonymized public research benchmarks or realistic synthetic datasets to teach end-to-end engineering safely.

## Comparative Synthesis: Market, Alternative, and Transactional Data

| Dimension | Market Data | Alternative Data | Transactional Data |
| :--- | :--- | :--- | :--- |
| **Origin & Ownership** | External (exchanges, vendors, financial APIs); licensed/purchased | External (commercial vendors, web, satellites, panels); licensed/purchased | Internal byproduct of core operations; owned outright by institution |
| **Data Structure** | Highly structured and standardized | Often unstructured or semi-structured | Structured, event-level, highly granular, precisely timestamped |
| **Velocity & Timeliness** | Real-time to periodic scheduled feeds | Periodic, delayed, or irregular refresh schedules | High volume and high velocity; continuous/near-real-time |
| **Scope & Coverage** | Broad market-wide view of traded securities | Broad external economic, sector, or consumer context | Deep visibility into own customers; blind to non-customers and wider market |
| **Processing Effort** | Comparatively low | High (heavy cleaning, parsing, noise filtering) | High scalability/engineering effort due to volume and granularity |
| **Key Governance Risks** | Licensing terms; rapid signal decay | Quality/methodology drift, licensing limits, consumer privacy | Severe PII and financial confidentiality sensitivity |

Strong production systems combine internal transactional depth (invisible to competitors) with external market and alternative context (invisible in internal customer logs).

> [!summary] Section 5.1 Takeaways
> Financial data spans standardized **market data** (subject to rapid **alpha/signal decay**), external **alternative data** (powered by cloud compute but exposed to methodological drift, licensing limits, and privacy risk), and internally owned **transactional data** (high-volume, granular, PII-sensitive event logs driving fraud, credit, and segmentation, alongside exchange bulk/block and promoter signals). Every dataset requires a four-point due diligence audit covering provenance, timeliness, coverage, and known limitations.

---

# 5.2 Data Quality Considerations and Data Governance Frameworks

## Data Quality in Financial Datasets

Financial datasets aggregate across legacy core systems, branch terminals, third-party payment switches, and manual desks, introducing systematic defects.

### Four Common Data Quality Defects

1. **Missing Values:** Incomplete fields from capture failures, optional web forms, or missing physical documents at onboarding.
2. **Duplicate Records:** Repeated transactions or customer entries from network retries, flawed database merges, or duplicate branch submissions.
3. **Inconsistent Formats:** Conflicting encodings of identical concepts (e.g., `DD-MM-YYYY` vs. `YYYY-MM-DD` dates without schema metadata, or free-text notes inside date columns).
4. **Outliers and Impossible Values:** Physically or legally invalid entries (e.g., negative ages, age $0$, $>120$, or birth-year typos like $1700$; negative or implausible transaction amounts).

### Consequences of Poor Data Quality

> [!theorem] Garbage In, Garbage Out (GIGO) Principle
> Models built on unverified or corrupted inputs produce unreliable predictions regardless of algorithmic complexity—holding universally across classical statistics, supervised ML, AutoML, and Generative AI.

In finance, defective inputs cause mispriced credit/investments, inaccurate **regulatory filings** to RBI or SEBI (triggering audits, fines, and sanctions), direct monetary losses, and an **asymmetric cost of late detection**: fixing a schema mismatch at ingestion takes minutes, whereas errors propagating into scorecards, quarterly risk reports, and pricing engines require unwinding and restating every downstream artifact.

### The Three Foundational Data Quality Checks

1. **Completeness Checks:** Measure missingness per field and test whether missingness is random or **systematic and informative** across cohorts or acquisition channels.
2. **Consistency Checks:** Enforce uniform date/currency formats, canonical category labels, and valid domain bounds.
3. **Uniqueness Checks:** Detect and remove duplicate rows/entities—ideally enforced preventatively at onboarding by validating unique identifiers such as India's 12-digit **Aadhaar** and 10-character alphanumeric **PAN (Permanent Account Number)** to block duplicate profiles.

Remediation (dropping rows, cohort-median imputation, constant fill, or missingness flags) is always a domain-informed decision rather than a blind script.

Two Indian retail finance contexts illustrate these checks:
- **NBFC (Non-Banking Financial Company):** A regulated lender extending loans and credit lines without a full banking license (cannot accept demand deposits).
- **Mutual Fund SIP Distribution:** **Systematic Investment Plans (SIPs)** automate fixed periodic mutual fund investments; Indian distributors are regulated by **AMFI (Association of Mutual Funds in India)** and certified via **NISM Series V-A**, earning trail commissions only while investors remain active ($40\%$–$50\%$ early discontinuation within $12$ months creates major revenue attrition).

> [!example] Example: Diagnosing Data Quality in Loan Applications and SIP Investor Exports
> Consider two real-world financial data audits:
> 1. **NBFC Loan Application Dataset:** Before training a credit model, an analyst inspects raw loan applications and discovers that $15\%$ of `income` values are missing, concentrated almost entirely among self-employed applicants rather than salaried applicants. Additionally, a handful of records list customer age as $0$ or above $120$.
> 2. **Mutual Fund SIP Distributor Export:** A large mutual fund distributor (operating under AMFI regulations with NISM Series V-A certified distribution) wants to predict which retail investors will discontinue their Systematic Investment Plan (SIP) within $12$ months—a major business problem where roughly $40\%$–$50\%$ of new SIP investors drop out. Before modeling, the analyst audits the raw investor export.
>
> Explain how the three foundational checks diagnose these issues and why domain judgment is required to resolve them.

**Solution:**
In the **NBFC dataset**, a **completeness check** identifies $15\%$ overall missingness in `income`, and stratifying by employment type proves missingness is systematic: salaried applicants supply standardized monthly payslips, whereas self-employed applicants have irregular cash flows and lack uniform pay documentation. Dropping missing rows biases the model against self-employed borrowers, while global mean imputation collapses distinct income distributions; domain remediation pairs cohort-specific imputation with a binary missingness flag (or explicit segment modeling). Concurrently, a **consistency check** traps impossible ages ($0$ and $>120$) before modeling.

In the **SIP export**, a **uniqueness check** removes duplicate investor rows to prevent double-counting attrition; a **consistency check** reconciles conflicting date formats; and a **completeness check** identifies channel-specific income missingness (e.g., optional fields in a mobile signup flow vs. mandatory branch forms). Remediation requires investigating the channel root cause and documenting a domain-aligned rule rather than applying blind global imputation. $\blacksquare$

## Data Governance Frameworks

> [!abstract] Definition: Data Governance
> **Data governance** is the institutional framework of policies, roles, accountability structures, and processes ensuring data is managed securely, accurately, and compliantly across its lifecycle.

### Data Governance vs. Data Management

| Dimension | Data Governance | Data Management |
| :--- | :--- | :--- |
| **Primary Role** | Sets the rules, policies, standards, and formal accountability | Executes those rules operationally in day-to-day technical practice |
| **Core Activities** | Defining access policies, assigning ownership, setting retention mandates, adjudicating consent and compliance questions | Running quality checks, enforcing access permissions, maintaining ETL pipelines, executing archival/deletion jobs |
| **Analogy** | Legislative and oversight layer | Operational and engineering execution layer |

### Four Core Components of a Governance Framework

1. **Data Ownership:** Naming explicit owners accountable for each critical dataset.
2. **Access Controls:** Enforcing **least-privilege** role/condition-based permissions over PII and transaction tables.
3. **Data Lineage:** Tracking origin, every transformation, and executing user/service IDs with timestamps—implemented in big-data stacks via metadata tools such as **Apache Atlas** to support regulatory audits.
4. **Retention and Disposal Policies:** Balancing minimum statutory audit retention ceilings against mandatory secure deletion once legitimate retention periods expire.

### Layered Organizational Implementation and Model Governance

Institutions implement governance across two tiers: a cross-functional **Data Governance Committee** (Legal, Compliance, IT, Business Units) setting policy and adjudicating consent reuse (e.g., whether historical payment logs can train a cross-sell model), and domain-embedded **Data Stewards** enforcing access, masking, and retention rules daily. Governance extends directly to **model governance**—tracking pre-launch independent validation, exact training data snapshots, and post-deployment drift monitoring.

## Regulatory and Industry Governance Context in India

### RBI Guidelines, Data Residency, and Production GenAI Safeguards

The **Reserve Bank of India (RBI)** mandates **data localization** (storing designated Indian payment/transaction records physically within India) and strict oversight of **third-party outsourcing** (reinforcing Module 2's **Shared Responsibility Model**: cloud infrastructure may be outsourced, regulatory accountability cannot). Enforcing **data residency** requires two production guardrails for banking LLMs/GenAI:
1. **Private Network Mounting:** Hosting LLM instances inside the bank's isolated network perimeter rather than sending customer records to public external endpoints.
2. **RAG and Automated PII Masking:** Retrieving authorized context from an internal **Retrieval-Augmented Generation (RAG)** vector store and passing prompts through an automated **PII masking layer** (redacting names, account numbers, tax IDs) before LLM inference.

### The Digital Personal Data Protection (DPDP) Act

India's **DPDP Act** regulates personal data collection, consent, processing, and protection through two statutory roles: the **data fiduciary** (the regulated institution determining processing purposes and carrying legal compliance duties) and the **consent manager** (a registered interoperable intermediary enabling citizens to grant, view, and revoke data-sharing consents). Key phased rollout dates:
- **November 2025:** DPDP rules published and Data Protection Board established.
- **13 November 2026:** Consent manager registration opens.
- **13 May 2027:** Core fiduciary compliance obligations take full effect.

### RBI's Unified Lending Interface (ULI)

To eliminate cross-lender data silos, the RBI introduced the **Unified Lending Interface (ULI)**—a consent-driven digital credit rail modeled conceptually on UPI, with $100$ lenders onboarded by **27 February 2026**. ULI complements two existing rails:
- **Central KYC (CKYC):** Centralized repository of verified **Know Your Customer (KYC)** identity/address proofs preventing duplicate onboarding verification.
- **Credit Bureaus (e.g., CIBIL):** Agencies aggregating credit lines, inquiries, and repayment track records across **delinquency buckets** ($0$–$30$, $30$–$60$, $60$–$90$ days past due), classifying loans overdue $>90$ days as **Non-Performing Assets (NPAs)** (on a bank's balance sheet, issued loans are income-generating *assets*; non-repayment past $90$ days renders the asset non-performing). Bureaus typically refresh on a ~$30$-day cycle, creating a blind window for concurrent borrowing.
- **ULI:** Real-time, consent-based underwriting rail connecting lenders and asset repositories at loan **underwriting** time—closing the $30$-day lag and improving credit access for borrowers holding assets such as **Fixed Deposits (FDs)** in isolated **cooperative banks**.

In retail underwriting, affordability is governed by the borrower's **Equated Monthly Installment (EMI)** relative to income via the **Fixed Obligation to Income Ratio (FOIR)**. Loans move from **sanctioned** (credit limit approved) to **disbursed** (funds transferred); taking debt exceeding income capacity leaves a borrower **over-leveraged** (standard Indian units: $1\text{ lakh} = 10^5$, $1\text{ crore} = 10^7$).

> [!example] Example: Simultaneous Loan-Stacking Fraud and Shared Accountability on ULI
> Suppose a borrower's verified income supports a maximum safe EMI obligation corresponding to a ₹$40\text{ lakh}$ loan (based on their Fixed Obligation to Income Ratio [FOIR]). Intending to bypass credit limits, the borrower works through an agent (and potentially colluding insiders) to apply simultaneously to three different NBFCs or automated-approval digital lenders before the standard $30$-day credit bureau refresh reflects the newly sanctioned loans. All three lenders independently approve ₹$40\text{ lakh}$, disbursing a combined ₹$1.2\text{ crore}$.
>
> 1. What financial risk does this scenario create, and how does ULI mitigate it?
> 2. Suppose SBI, HDFC, and ICICI all contribute borrower data over ULI, and a data error originates in SBI's record. Under RBI's governance stance on ULI, who bears accountability among the data provider (SBI), the platform (ULI), and the consuming lender?

**Solution:**
1. **Loan-Stacking Default Risk and Mitigation:** Exploiting the $30$-day bureau reporting lag (**loan-stacking**) triples the borrower's debt service to ₹$1.2\text{ crore}$ ($3\times$ their ₹$40\text{ lakh}$ FOIR capacity), virtually guaranteeing rapid default and NPA migration across all three loans. Real-time, consent-based cross-lender queries over ULI expose concurrent sanctions or active obligations at disbursement time, blocking over-leveraged payouts before funds leave the lender.
2. **Shared Accountability:** Because ULI operates strictly as a transmission rail and **does not store customer data or consent**, accountability follows a **shared responsibility model**:
   - **Data Provider (SBI):** Accountable for accuracy, completeness, and timely correction of source records.
   - **Platform (ULI):** Accountable for rail availability and secure, unaltered payload transmission.
   - **Consuming Lender:** Accountable for obtaining verifiable consent, running downstream validation checks against its underwriting decision, handling grievances, and maintaining human-in-the-loop oversight. $\blacksquare$

> [!summary] Section 5.2 Takeaways
> Data quality relies on systematic **completeness, consistency, and uniqueness** audits guided by domain judgment to uphold GIGO and avoid asymmetric late-detection costs. Enterprise **data governance** separates policy (**Data Governance Committee**) from execution (**Data Stewards** and data management), enforcing ownership, least-privilege access, **Apache Atlas** lineage, retention/disposal, and model governance under binding Indian mandates (RBI data localization/residency with private LLM hosting and PII masking, DPDP Act 2025–2027 milestones, and shared-accountability ULI underwriting).

---

# 5.3 Financial Data Pipelines and Feature Engineering Basics

## Designing a Financial Data Pipeline

### The ETL Architecture

Standard financial pipelines follow three sequential stages (**ETL**):
1. **Extraction (E):** Ingesting records from **core banking transaction logs** (master deposit/transfer/interest ledgers), **legacy loan origination exports** (capturing **origination**: application, underwriting, and loan creation), or market feeds.
2. **Transformation (T):** Executing Section 5.2 quality checks (missingness handling, deduplication, format/schema standardization) and business rules.
3. **Loading (L):** Writing validated tables to analytical databases or data warehouses for BI, regulatory reporting, and ML training.

### Architectural Evolution: ETL vs. ELT and Medallion Architecture

Because pre-load filtering in traditional ETL irreversibly discards raw attributes—preventing regulatory audit replay or future feature discovery—cloud financial platforms favor **ELT (Extract, Load, Transform)** paired with the three-tier **Medallion Architecture**:
- **Bronze Layer:** Immutable, unaltered raw source extracts preserved for full auditability and replay.
- **Silver Layer:** Cleaned, deduplicated, schema-validated, standardized records enforcing Section 5.2 quality rules.
- **Gold Layer:** Aggregated, feature-engineered, business-ready datasets serving dashboards, statutory filings, and ML models.

### Finance-Specific Pipeline Design Requirements

1. **End-to-End Data Sensitivity:** Encryption in transit/at rest, role-based access control, and PII masking enforced across *every* intermediate stage, not solely final tables.
2. **Auditability:** Full lineage linking every Gold metric or prediction back to exact Bronze source records and transformation code.
3. **Use-Case-Driven Timeliness:** Matching latency to decision economics—**near-real-time** streaming for card/UPI fraud scoring prior to settlement vs. scheduled **batch** jobs (nightly/weekly) for portfolio reporting.

### Common Pipeline Failure Modes and Active Monitoring

1. **Upstream Schema Changes:** Unannounced upstream column additions or type changes (e.g., $10$ expected columns expanding to $15$) causing loader crashes or silent positional misalignment.
2. **Volume Spikes:** Seasonal surges (festival sales) or volatility bursts exceeding provisioned ingestion capacity (e.g., $80\text{M}$ records hitting a pipeline sized for $50\text{M}$ per $10\text{ min}$), causing backpressure, queue overflow, and dropped records.
3. **Silent Partial Failures:** Jobs succeeding superficially while dropping a subset of records (e.g., ingesting $90\%$ and silently omitting one regional branch server), corrupting downstream risk models without raising alerts.

> [!warning] Never "Build Once and Trust Forever"
> Production financial pipelines require continuous active monitoring: automated row-count reconciliations against upstream source ledgers, strict schema assertions, and data-freshness SLAs.

## Feature Engineering Basics for Analytical Models

> [!abstract] Definition: Feature Engineering
> **Feature engineering** is the transformation of cleaned raw records into structured numerical variables (**features**) that isolate domain-relevant behavioral or economic signals for predictive models.

In financial ML, feature engineering typically drives larger performance gains than model-family selection, requiring both data manipulation skill and financial domain reasoning.

### Core Financial Feature Engineering Techniques

1. **Aggregation Features:** Rolling historical summaries (e.g., $90$-day mean transaction size) that smooth daily noise into stable behavioral baselines.
2. **Recency and Frequency Features:** **Recency** (days since last event) and **frequency** (event count over a rolling window)—capturing patterns such as rapid micro-authorizations (stolen-card testing) or sudden large transfers after dormancy (account takeover).
3. **Categorical Encoding:** Converting merchant category, channel (branch, ATM, mobile, UPI), or employment segment into binary/one-hot numerical indicators.
4. **Trend and Seasonality Features:** **Trend features** measure directional momentum (e.g., $3$-month rising credit utilization indicating liquidity stress); **seasonality features** capture calendar cycles (festival spikes, post-salary-date activity).

### Preventing Data Leakage

> [!abstract] Definition: Data Leakage
> **Data leakage** occurs when training or scoring features incorporate information that would not genuinely have been observable at the decision timestamp $t$.

Enforcing strict **point-in-time** discipline requires every feature $x_j(t)$ used at decision time $t$ (e.g., loan underwriting or card authorization) to satisfy:

$$
x_j(t) = f\!\left(\mathcal{I}_{\le t}\right)
$$

where $t$ is the decision timestamp, $\mathcal{I}_{\le t}$ is the information set of events genuinely recorded and observable on or before $t$, and $f(\cdot)$ is a deterministic transformation. Including any post-decision record from $\mathcal{I}_{> t}$ (e.g., post-origination EMI delays or total interest collected when predicting default at origination) violates causality.

> [!warning] Why Data Leakage Is Deceptively Dangerous
> Leaked features produce inflated offline cross-validation and **backtesting** metrics while collapsing silently in live production where future information is absent. Every feature—especially date differences, target ratios, and rolling windows—must pass the point-in-time test: *"Was this exact value observable at time $t$?"*

## Bridging Forward to Machine Learning Foundations (Module 6 and Beyond)

Sections 5.1–5.3 establish the data engineering bedrock for Module 6 (**Supervised Learning, Model Evaluation, and Imbalanced Data in Finance**), where rare target events (defaults, fraud) render raw classification accuracy misleading, and for Modules 7+ (credit risk, fraud, forecasting, financial NLP, GenAI).

> [!summary] Section 5.3 Takeaways
> Cloud financial pipelines adopt **ELT** and the **Bronze/Silver/Gold Medallion Architecture** for audit replayability, enforcing end-to-end sensitivity, lineage, use-case timeliness, and active monitoring against schema drift, volume spikes, and silent partial failures. **Feature engineering** (aggregations, recency/frequency, encoding, trend/seasonality) must strictly satisfy point-in-time causality $x_j(t) = f(\mathcal{I}_{\le t})$ to eliminate **data leakage**.

---

# 5.4 Experiential Learning: Sourcing, Cleaning, and Engineering Features from Raw Loan Data

## Lab Scenario, Role, and Deliverables

In `Week5_ELC_Starter.ipynb`, acting as a **Data Analyst / Data Engineer** at a mid-sized **NBFC** decommissioning its legacy origination system, you transform a raw export (`loan_applications.csv`, documented in `data_dictionary.md`) into a Silver/Gold-ready table for Module 7 credit risk modeling. Deliverables:
1. Completed, reproducible Jupyter notebook with audit, cleaning, and feature-engineering code plus analytical Markdown notes.
2. A **$150\text{--}250$ word executive data quality summary** detailing defects found, remediation choices, and residual modeling risks.

*(Note: A complementary "Data Detective" practice applies the identical uniqueness, dual-date-format consistency, and channel-stratified completeness workflow to a mutual fund SIP export for $12$-month churn prediction.)*

## Dataset Schema and Known Quality Defects

In `loan_applications.csv`, `loan_amount` captures loan **principal**—directly measuring the lender's **credit exposure** (maximum monetary loss upon borrower default)—while `monthly_income` and `employment_type` (**salaried** with verifiable payslips vs. **self-employed** with irregular cash flows) capture repayment capacity and stability.

| Column / Scope | Analytical Role | Embedded Quality Defect to Diagnose & Remediate |
| :--- | :--- | :--- |
| `monthly_income` | Applicant repayment capacity | Contains missing values requiring tests for systematic missingness across `employment_type` |
| `employment_type` | Borrower income stability segment | Inconsistent text variants requiring standardization into **exactly two** canonical categories |
| `application_date` | Origination timestamp | Contains **two conflicting date formats** requiring unified parsing to `datetime64` |
| `customer_age` | Demographic risk attribute | Contains implausible/impossible numeric values (zero, underage, or extreme ages) |
| `loan_amount` | Principal credit exposure | Contains **negative values** violating lending domain validity |
| Row-level records | Observation uniqueness | Contains **exact duplicate rows** from the legacy dump |

## End-to-End Seven-Step Lab Workflow and Implementation Patterns

### Step 1: Load and Initial Structural Inspection

```python
import pandas as pd
import numpy as np

df = pd.read_csv("loan_applications.csv")
print("Shape:", df.shape)
display(df.head())
print(df.dtypes)
display(df.describe(include="all"))
```

### Step 2: Initial Completeness Check

Quantify column-level missingness and run a preliminary check of `monthly_income` missingness across raw `employment_type` values prior to label standardization:

```python
missing_summary = pd.DataFrame({
    "missing_count": df.isna().sum(),
    "missing_pct": (df.isna().mean() * 100).round(2),
})
display(missing_summary)

# Preliminary check before standardizing employment_type
df.groupby("employment_type", dropna=False)["monthly_income"].apply(lambda s: s.isna().mean())
```

### Step 3: Consistency Check and Standardization

1. **Standardize `employment_type` into Two Categories:** Normalize whitespace/casing (`.str.strip().str.lower()`) and map all spelling/abbreviation variants into `"Salaried"` and `"Self-Employed"`.
2. **Parse Mixed `application_date` Formats:** Unify both date formats into `datetime64` (e.g., `pd.to_datetime(df["application_date"], format="mixed", dayfirst=False)` or sequential parsing with `combine_first`, verifying zero unintended `NaT` coercions).
3. **Handle Implausible `customer_age`:** Flag ages $< 18$ (minors lack legal capacity to contract loans in India) or $> 100$; nullify or drop with logged counts.
4. **Handle Negative `loan_amount`:** Inspect rows with `loan_amount <= 0`. **Never apply `abs()`**: negative principals in legacy banking dumps typically represent **reversals**, **cancelled disbursements**, or accounting adjustments rather than sign errors. Drop or quarantine with audit documentation.

### Step 4: Uniqueness Check

```python
dup_count = df.duplicated().sum()
print(f"Exact duplicate rows found: {dup_count}")
df = df.drop_duplicates().reset_index(drop=True)
```

### Step 5: Re-Check Completeness After Cleaning and Handle Missing Income

```python
df.groupby("employment_type")["monthly_income"].agg(
    total="size",
    missing=lambda s: s.isna().sum(),
    missing_rate=lambda s: s.isna().mean()
)
```

Stratified missingness concentrated in `Self-Employed` rules out listwise deletion (induces selection bias) and global mean imputation (merges distinct cohorts and is distorted by right-skewed income outliers). Instead, pair:
- Binary missingness flag: `income_missing_flag = df["monthly_income"].isna().astype(int)`.
- **Group-specific median imputation** by standardized `employment_type` (in Module 7 train/test pipelines, medians must be fit strictly on the *training split* to avoid statistical leakage).

### Step 6: Build a Leakage-Free Feature-Engineering Pipeline

Construct at least **four** credit-risk features strictly obeying $x_j(t) = f(\mathcal{I}_{\le t})$ at `application_date`:

1. **Loan-to-Income Ratio (`loan_to_income_ratio`):**
   $$
   \text{LTI} = \frac{\text{loan\_amount}}{\text{monthly\_income} \times 12}
   $$
   Measures years of gross annual income required to cover requested principal (mirroring FOIR debt-capacity pressure).
2. **Income Bracket (`income_bracket`):** Discretize `monthly_income` into fixed affordability tiers (`pd.cut`) to capture non-linear debt stress across income levels.
3. **Application Date-Derived Calendar Features (`app_month`, `app_quarter`, `is_quarter_end`):** Extract origination seasonality (festival cycles, March fiscal year-end, quarter-end pushes) strictly from `application_date`. Avoid elapsed-time features relative to export date: older loan **vintages** (origination cohorts) mechanically experience longer **default maturation windows**, inducing leakage and production drift.
4. **Encoded Categorical Indicators (`is_self_employed` / one-hot `employment_type`):** Numerical $0/1$ flags for downstream classifiers.

### Step 7: Executive Data Quality Summary ($150\text{--}250$ Words)

Summarize: (i) completeness, consistency, and uniqueness defects uncovered; (ii) chosen remediations and domain rationale; and (iii) residual caveats for Module 7 (uncertainty in imputed self-employed incomes, operational confirmation of negative loan principals, and training-fold-only median refitting).

## Curated Lab Design Problems

### Problem 5.1: Handling Systematic Missing Income

> [!abstract] Problem Statement
> After standardizing `employment_type` into two categories (`Salaried` and `Self-Employed`) and removing exact duplicates from `loan_applications.csv`, you observe that `monthly_income` is missing far more frequently among `Self-Employed` applicants than `Salaried` applicants. Evaluate three candidate remediation strategies—(a) dropping all rows with missing income, (b) imputing with the overall dataset mean, and (c) adding a binary missingness indicator alongside group-specific median imputation—and state the leakage precaution required when deploying strategy (c) in a train/test credit risk workflow.

**Solution:**
- **(a) Listwise deletion:** Disproportionately removes `Self-Employed` applicants, inducing selection bias and degrading generalization on that cohort.
- **(b) Global mean imputation:** Conflates heterogeneous employment income distributions, is distorted by right-skewed high-income outliers, and destroys the informative non-disclosure signal.
- **(c) Binary missingness indicator + group-specific median imputation:** Retains all records, imputes a robust cohort-specific central tendency, and preserves non-disclosure information explicitly via `income_missing_flag` $\in \{0, 1\}$.
- **Leakage precaution:** Group medians must be estimated exclusively on the training split and applied unchanged to validation and test splits; estimating medians across the combined dataset leaks test-set distribution statistics into training features. $\blacksquare$

### Problem 5.2: Auditing Date-Derived Features for Data Leakage

> [!abstract] Problem Statement
> Given `application_date` in `loan_applications.csv`, compare the point-in-time validity of two candidate engineered features for predicting loan default at origination time $t$:
> - Feature A: `app_month` $= \text{month}(\text{application\_date})$ and `app_quarter` $= \text{quarter}(\text{application\_date})$.
> - Feature B: `days_since_application` $= \max(\text{application\_date}) - \text{application\_date}$ computed across the entire historical export.

**Solution:**
- **Feature A (`app_month`, `app_quarter`):** Strictly point-in-time valid and leakage-free; both depend deterministically on `application_date` $= t$ ($\mathcal{I}_{\le t}$) and legitimately capture origination seasonality.
- **Feature B (`days_since_application` using dataset maximum):** Violates $x_j(t) = f(\mathcal{I}_{\le t})$ because $\max(\text{application\_date})$ depends on future applications arriving after $t$. Moreover, older records mechanically receive larger values correlated with longer default maturation windows in historical extracts while collapsing to $0$ during live scoring. $\blacksquare$

> [!summary] Section 5.4 Takeaways
> The Module 5 lab operationalizes financial data hygiene and feature engineering on `loan_applications.csv` via seven steps: structural audit, completeness diagnostics, domain-informed standardization (employment categories, mixed date parsing, age bounds, non-`abs` handling of negative principals), deduplication, cohort-stratified income remediation, point-in-time feature creation (LTI, income brackets, calendar seasonality, categorical flags), and executive reporting.

With governed, leakage-free datasets prepared, **Week 6** introduces **supervised learning, model evaluation, and imbalanced data in finance**, addressing why standard classification accuracy breaks down on rare defaults and fraud.

---

# Skeleton Index

## 5.1 Financial Data Sources: Market, Alternative, and Transactional Data

### Module Context: Why Data Foundations Matter
- State the five core data competencies established in Module 5 and compare practitioner effort allocated to data foundations versus model selection and tuning.

### Market Data
- Define **market data**, specify its three recorded primitives for traded securities and primary external sources (including NSE and BSE), and explain how quarterly/annual disclosures drive **price discovery**.
- Explain **signal decay** (**alpha decay**) and contrast the investment definition of **alpha** against its statistical/ML meanings.

### Alternative Data
- Define **alternative data**, list four production examples, and contrast its structure and preprocessing burden against market data.
- State the two structural forces driving alternative data adoption.
- Evaluate three practical risks of alternative data, distinguishing vendor-induced **methodological drift** from standard ML data drift.

### Source Due Diligence Checklist
- Define **due diligence** in data sourcing, state the four-point checklist, and interpret the significance of missing limitation documentation.

### Transactional Data
- Define **transactional data** and contrast its generation and ownership model with market and alternative data.
- Define and explain the market-signaling role of exchange-level transactional events: **bulk deals**, **block deals**, **company promoters**, **share buybacks**, and **promoter share pledging**.
- State the three defining characteristics of institutional transactional data, explain its roles in fraud detection (including OTP, real-time API scoring, voice verification, and **false positives**), credit risk modeling (distinguishing financial **default** from CS defaults), and segmentation, and state why labs use anonymized or synthetic datasets.

### Comparative Synthesis: Market, Alternative, and Transactional Data
- Compare market, alternative, and transactional data across origin/ownership, structure, velocity/timeliness, scope/coverage, processing effort, and governance risks, and explain why production systems combine internal and external sources.

## 5.2 Data Quality Considerations and Data Governance Frameworks

### Data Quality in Financial Datasets
- Identify the four common data quality defects in financial datasets.
- State the **Garbage In, Garbage Out (GIGO)** principle and analyze its impact on credit/investment decisions, **regulatory filings**, monetary losses, and the cost profile of late detection.
- Define the three foundational data quality checks, explain systematic vs. random missingness and preventative onboarding uniqueness controls (**Aadhaar** and **PAN**), and justify domain-informed remediation.
- Define **NBFC**, **SIP**, **AMFI**, and **NISM Series V-A**, and explain the commercial impact of early SIP churn.
- **Worked Example (Diagnosing Data Quality in Loan Applications and SIP Investor Exports):** Consider two real-world financial data audits: (1) an NBFC loan application dataset where $15\%$ of `income` values are missing—concentrated almost entirely among self-employed applicants rather than salaried applicants—and a handful of records list customer age as $0$ or above $120$; and (2) a mutual fund distributor's raw SIP investor export (operating under AMFI regulations with NISM Series V-A certified distribution) used to predict which retail investors will discontinue their SIP within $12$ months, where roughly $40\%$–$50\%$ of new SIP investors drop out. Explain how the three foundational checks diagnose these issues and why domain judgment is required to resolve them.

### Data Governance Frameworks
- Define **data governance** and contrast it against **data management**.
- Enumerate and explain the four core pillars of data governance (including **least-privilege** access, **Apache Atlas** lineage, and retention vs. disposal rules), the two-tier organizational structure (**Data Governance Committee** and **Data Stewards**), and extension to **model governance**.

### Regulatory and Industry Governance Context in India
- Describe RBI mandates on **data localization**, third-party outsourcing (**Shared Responsibility Model**), and **data residency**, including the two production LLM/GenAI architectural safeguards (private network mounting and RAG with automated PII masking).
- Outline the statutory roles (**data fiduciary**, **consent manager**) and phased implementation dates of India's **DPDP Act**.
- Define RBI's **Unified Lending Interface (ULI)** and contrast it against **CKYC** and **Credit Bureaus** (delinquency buckets, **NPAs**, balance-sheet loan assets, refresh lag, **Fixed Deposits**, **cooperative banks**, **underwriting**), as well as **EMI**, **FOIR**, **sanctioned** vs. **disbursed**, and **over-leveraged** status.
- **Worked Example (Simultaneous Loan-Stacking Fraud and Shared Accountability on ULI):** Suppose a borrower's verified income supports a maximum safe EMI obligation corresponding to a ₹$40\text{ lakh}$ loan (based on their Fixed Obligation to Income Ratio [FOIR]). Intending to bypass credit limits, the borrower works through an agent (and potentially colluding insiders) to apply simultaneously to three different NBFCs or automated-approval digital lenders before the standard $30$-day credit bureau refresh reflects the newly sanctioned loans. All three lenders independently approve ₹$40\text{ lakh}$, disbursing a combined ₹$1.2\text{ crore}$. (1) What financial risk does this scenario create, and how does ULI mitigate it? (2) Suppose SBI, HDFC, and ICICI all contribute borrower data over ULI, and a data error originates in SBI's record; under RBI's governance stance on ULI, who bears accountability among the data provider (SBI), the platform (ULI), and the consuming lender?

## 5.3 Financial Data Pipelines and Feature Engineering Basics

### Designing a Financial Data Pipeline
- Describe the three stages of an **ETL** financial pipeline (including **core banking logs** and **origination** exports) and locate where quality checks execute.
- Compare **ETL** versus **ELT** for financial auditability and describe the three tiers of the **Medallion Architecture**.
- State the three finance-specific pipeline design requirements (sensitivity, auditability, and near-real-time vs. batch timeliness).
- Identify the three common production pipeline failure modes and specify required active reliability monitoring controls.

### Feature Engineering Basics for Analytical Models
- Define **feature engineering**, compare its performance impact against algorithm selection, and identify the four core financial feature families (aggregations, recency/frequency, categorical encoding, trend/seasonality).
- Define **data leakage** and **point-in-time** discipline, state the formal causality equation at decision time $t$, unpack every term, and analyze the discrepancy between leaked **backtesting** metrics and live production performance.

### Bridging Forward to Machine Learning Foundations (Module 6 and Beyond)
- Explain how Module 5's data foundations connect to Module 6 (supervised classification and rare-event class imbalance) and subsequent applied modules.

## 5.4 Experiential Learning: Sourcing, Cleaning, and Engineering Features from Raw Loan Data

### Lab Scenario, Role, and Deliverables
- Describe the NBFC scenario, files (`loan_applications.csv`, `data_dictionary.md`), complementary SIP practice scenario, and two required deliverables of `Week5_ELC_Starter.ipynb`.

### Dataset Schema and Known Quality Defects
- Define **principal**, **credit exposure**, **salaried**, and **self-employed**, and list all six audited fields/scopes and their embedded defects in `loan_applications.csv`.

### End-to-End Seven-Step Lab Workflow and Implementation Patterns
- Outline the seven-step notebook workflow: structural inspection, completeness diagnostics, consistency standardization (including evaluating the validity of applying `abs()` to negative `loan_amount` entries), deduplication, cohort-stratified missing-income remediation, four leakage-free credit-risk features (stating and interpreting the **Loan-to-Income [LTI] ratio**, non-linear income brackets, calendar seasonality vs. loan **vintages** and **default maturation windows**, and categorical encoding), and the three elements of the executive data quality summary.

### Curated Lab Design Problems
- **Problem 5.1 (Handling Systematic Missing Income):** After standardizing `employment_type` into two categories (`Salaried` and `Self-Employed`) and removing exact duplicates from `loan_applications.csv`, you observe that `monthly_income` is missing far more frequently among `Self-Employed` applicants than `Salaried` applicants. Evaluate three candidate remediation strategies—(a) dropping all rows with missing income, (b) imputing with the overall dataset mean, and (c) adding a binary missingness indicator alongside group-specific median imputation—and state the leakage precaution required when deploying strategy (c) in a train/test credit risk workflow.
- **Problem 5.2 (Auditing Date-Derived Features for Data Leakage):** Given `application_date` in `loan_applications.csv`, compare the point-in-time validity of two candidate engineered features for predicting loan default at origination time $t$: Feature A (`app_month` $= \text{month}(\text{application\_date})$ and `app_quarter` $= \text{quarter}(\text{application\_date})$) versus Feature B (`days_since_application` $= \max(\text{application\_date}) - \text{application\_date}$ computed across the entire historical export).
