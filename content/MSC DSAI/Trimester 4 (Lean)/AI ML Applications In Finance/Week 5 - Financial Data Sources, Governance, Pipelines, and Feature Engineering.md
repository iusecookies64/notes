> [!info] Beginner-Friendly Lean Notes
> **What This Week Answers:** Before any AI model predicts a loan default or catches fraud, where does financial data actually come from, how do we clean and legally govern it in India, and how do we build features without accidentally "cheating" with future information?
> **Read Time:** ~9 min | **Full Detailed Notes:** [Open Original Note](<../../Trimester 4/AI ML Applications In Finance/Week 5 - Financial Data Sources, Governance, Pipelines, and Feature Engineering.md>)
> *(Currency key: **₹** = Indian Rupees; 1 lakh = 100,000; 1 crore = 100 lakh = 10 million.)*

# The Big Picture: Why Clean Data Beats Fancy AI in Finance

Weeks 1–4 toured how financial institutions work. **Week 5 is the bridge into real machine learning (ML).** In regulated banking and investing, picking a trendy AI algorithm is the *smallest* part of the job—**sourcing, auditing, governing, and engineering data** takes far more effort. If messy or illegal data enters a model, even the smartest AI produces dangerous decisions.

Every applied modeling week ahead relies on **five data skills** built across this note: **sourcing** the right datasets (`5.1`) → **cleaning quality bugs & obeying Indian data laws** (`5.2`) → **building audit-ready pipelines & leak-free features** (`5.3`) → **cleaning a real NBFC loan file end-to-end** (`5.4`).

```mermaid
flowchart LR
    S["5.1 Source Data (Market, Alt, Transactional)"] --> Q["5.2 Audit Quality & Govern (RBI, DPDP, ULI)"]
    Q --> P["5.3 Medallion Pipeline & Point-in-Time Features"]
    P --> L["5.4 Clean ML-Ready Table (Week 6+ Models)"]
```

---

# 5.1 Three Types of Financial Data (and How to Vet Them)

Financial AI pulls from three very different worlds of data. The strongest real-world systems blend **internal customer depth** (which rivals cannot see) with **external market and economic context** (which internal bank logs miss).

## 1. Market Data (Public Exchange Feeds)

**Market data** is the clean, standardized record of traded financial **securities** (transferable financial contracts like shares, bonds, or derivatives). It captures three core primitives: **prices** (e.g., minute or daily trade values), **trading volume** (how many shares changed hands—showing market activity and conviction), and **quotes** (highest active **bid** [buyer's offer] and lowest active **ask** [seller's price]).

It comes from regulated stock exchanges (like India's **NSE** and **BSE**), data vendors, and APIs, alongside companies' mandatory **quarterly and annual financial statements** (revenue, profit, debt, cash flows). When a bank suddenly reports high loan losses, traders instantly reprice its shares (**price discovery**).

> [!warning] The Paradox of Market Data: Signal Decay (Alpha Decay)
> Because market data is clean and available to *everyone* in milliseconds, any obvious pattern gets traded by hundreds of firms at once—pushing prices to equilibrium and wiping out the profit edge. Finance calls this **signal decay** or **alpha decay**.
> *(Overloaded term alert: In statistics/ML, $\alpha$ is a significance cutoff or learning rate. In investing, **alpha** means extra risk-adjusted return above a market benchmark!)*

## 2. Alternative Data (Real-World Clues Outside Exchanges)

When public exchange data stops giving an easy edge, analysts hunt for **alternative data**—non-traditional external clues not found in stock feeds or company reports:
- **Satellite imagery:** Counting cars in retail parking lots or measuring shadows on oil tanks to guess sales/inventory *before* official earnings drop.
- **Media & social sentiment:** Using text analysis (**NLP**) on news and investor forums to track reputation or demand shifts.
- **Aggregated web traffic:** Watching visits to e-commerce, airline, or software sites as early revenue clues.
- **Anonymized credit card spend panels:** Tracking real-time retail sales across millions of shoppers.

**Why it exploded:** (1) Traditional exchange feeds lost easy predictive edge, and (2) cheap, scalable **cloud & big-data computing** made processing terabytes of daily images and web clicks affordable. Unlike tidy market data, alternative data is usually **unstructured** (images, text) or **semi-structured** (messy web logs), requiring heavy cleaning.

**Three big risks of alternative data:**
1. **Silent Methodological Drift:** A vendor secretly changes satellite sensors, image-processing code, or geographic coverage. *(Unlike ML **data drift**—where real people change habits—**methodological drift** happens because the measuring tool quietly changed!)*
2. **Licensing Limits:** Contracts often restrict whether data can be used for internal research vs. live trading vs. sharing.
3. **Privacy & Compliance Risk:** Consumer location or card logs create privacy hazards, and carelessly bought non-public feeds can trigger illegal **insider-trading** violations.

## 3. Transactional Data (The Bank's Own Operational Goldmine)

**Transactional data** is detailed, timestamped event data created naturally by everyday operations—card swipes, bank transfers, loan repayments, and exchange trade logs. Unlike bought external feeds, banks **generate and own this data outright**.

Even on stock exchanges, special transactional disclosures carry strong signals in India:
- **Bulk Deals & Block Deals:** A **bulk deal** is a regular-market trade where one client buys/sells over a set share limit (e.g., $0.5\%$ of a company's shares) in a day, disclosed after market close. A **block deal** is a single large, privately negotiated institutional trade executed in a special exchange window so it doesn't violently shake screen prices.
- **Promoter Buying, Buybacks & Selling:** **Promoters** (company founders/controlling groups who know the business best) buying shares—or a company buying back its own shares (**share buyback**)—signals confidence; heavy promoter selling signals caution.
- **Promoter Share Pledging:** When promoters use their own shares as **collateral** (pledged safety asset) for loans, a stock drop can force lenders to dump those shares on the open market (**margin calls**), crashing the price further!

**Three defining traits of bank transactional data:** (1) **Huge volume & high speed** (continuous near-real-time streams), (2) **Structured yet hyper-granular** (every swipe/EMI is a timestamped row), and (3) **Extreme sensitivity**—packed with **PII** (Personally Identifiable Information: names, account numbers, tax IDs, phone numbers, GPS locations).

**Three core uses:**
- **Fraud detection (Week 8):** When a transfer happens (even after an **OTP** [One-Time Password]), a real-time API sends amount, location, and device details to a fraud model. A weird late-night transfer from an unfamiliar city triggers an automated verification call to the customer ($1$ = Yes / $0$ = No), blocking fraud or clearing legitimate payments while logging **false positives** (false alarms that annoy customers).
- **Credit risk (Week 7):** Past repayment logs are the best predictor of **credit default** (breaking a legal promise to repay a loan—not a software default setting!).
- **Customer segmentation:** Tailoring loan and wealth offers from real spending/saving habits.

## Side-by-Side Comparison & The 4-Point Due Diligence Check

| Dimension | Market Data | Alternative Data | Transactional Data |
| :--- | :--- | :--- | :--- |
| **Origin & Ownership** | External (exchanges, vendors); licensed | External (satellites, web, panels); licensed | Internal operational byproduct; **owned outright** |
| **Structure** | Clean & standardized | Unstructured or semi-structured | Structured, timestamped, hyper-granular events |
| **Speed** | Real-time to scheduled feeds | Periodic, delayed, or irregular | Continuous, very high volume & speed |
| **Scope** | Broad market-wide security view | Broad outside economy/consumer view | Deep view of *own* customers; blind to outsiders |
| **Cleaning Effort** | Low | **High** (heavy parsing & noise filtering) | **High engineering scale** (huge row volume) |
| **Top Risk** | Licensing limits; fast **signal decay** | **Methodological drift**, licensing, privacy | Severe **PII** & financial confidentiality risk |

> [!note] The 4-Point Source Due Diligence Checklist (Before Modeling Anything!)
> Audit every external vendor feed *and* internal export on four points: **(1) Provenance** (how was it collected—verified payroll bank credits vs. self-typed web forms?), **(2) Timeliness** (does refresh speed match your decision speed?), **(3) Coverage** (does it match your real target customers—metro card users don't represent rural towns!), and **(4) Known Limitations** (gaps, biases, past rule changes).
> **Red Flag:** If a vendor or internal team has *no* documentation on gaps or limitations, assume the data was **never audited**!

---

# 5.2 Data Quality, Governance & Indian Regulatory Rules

Because bank data is stitched together from old core software, branch desks, and payment networks, four classic defects show up constantly: **(1) Missing values** (optional forms, missing papers), **(2) Duplicate records** (network retries, bad merges), **(3) Inconsistent formats** (`DD-MM-YYYY` mixed with `YYYY-MM-DD`, text notes inside date columns), and **(4) Outliers & impossible values** (age `0` or `> 120`, birth year `1700`, negative loan amounts).

**Why poor data hurts so badly in finance:** Under **GIGO (Garbage In, Garbage Out)**, bad inputs ruin *every* model—classical stats, ML, or GenAI. Worse, finance has an **asymmetric cost of late detection**: fixing a column mismatch on Day 1 takes minutes, whereas bad data sneaking into loan scorecards or mandatory **RBI / SEBI** regulatory filings causes wrong pricing, money losses, audits, fines, and painful restatements.

## The Three Foundational Data Quality Checks

1. **Completeness Check:** Measure missingness—and always test whether missingness is random or **systematic and meaningful** across groups!
2. **Consistency Check:** Enforce one format for dates/currencies, standardized category spellings, and realistic numeric bounds.
3. **Uniqueness Check:** Catch and remove duplicate rows—best prevented upfront at signup using unique IDs like India's 12-digit **Aadhaar** (biometric ID) and 10-character **PAN** (Permanent Account Number tax ID).

**Two Real-World Indian Audits (Why Domain Judgment Beats Blind Scripts):**
- **NBFC Loan Applications:** *(An **NBFC** [Non-Banking Financial Company] is a regulated lender that gives loans without a full deposit-taking bank licence.)* Suppose `income` is missing in $15\%$ of applications—almost entirely among **self-employed** applicants (who lack standardized monthly payslips) rather than salaried staff—and a few rows show age `0` or `> 120`. Dropping missing rows unfairly biases the model against self-employed borrowers, while filling with the overall average blurs two totally different groups! Instead, keep the rows, fill with **group-specific medians**, and add a binary **missingness flag** (while consistency checks catch impossible ages).
- **Mutual Fund SIP Export:** *(An **SIP** [Systematic Investment Plan] automates fixed monthly mutual fund investments; Indian distributors follow **AMFI** rules and **NISM Series V-A** certification, earning trail fees only while investors stay active—yet $40\%$–$50\%$ quit within 12 months!)* Before predicting dropouts, uniqueness checks drop duplicate investor rows, consistency checks unify mixed dates, and completeness checks spot channel-specific missing incomes (e.g., optional on mobile signup vs. mandatory in branches).

## Data Governance vs. Data Management

**Data governance** is the institution's system of rules, roles, and accountability keeping data safe, accurate, and legal across its entire life. Don't confuse it with **data management**:

| Dimension | Data Governance ("The Lawmakers") | Data Management ("The Engineers") |
| :--- | :--- | :--- |
| **Role** | Sets rules, policies, standards, and accountability | Executes those rules in daily technical work |
| **Activities** | Defining who can access what, naming owners, retention rules, approving consent reuse | Running quality scripts, setting database permissions, running pipelines, deleting expired archives |

**Four Governance Pillars:** **(1) Data Ownership** (named accountable owner per dataset), **(2) Least-Privilege Access Controls** (only grant minimum PII access needed), **(3) Data Lineage** (tracking where every number started, every transformation, and who ran it—using tools like **Apache Atlas** for audits), and **(4) Retention & Disposal** (keeping records long enough for legal audits, then securely deleting them when required).

Banks organize this in two layers: a cross-department **Data Governance Committee** (Legal, Compliance, IT, Business) sets policy and approves consent reuse (e.g., *"Can old payment logs train a marketing model?"*), while **Data Stewards** enforce masking and access daily. This extends to **Model Governance**: independent pre-launch validation, saved training data snapshots, and post-launch drift tracking.

## Indian Regulatory Guardrails (RBI, DPDP Act & ULI)

1. **RBI Data Localization & Banking GenAI Safeguards:** The **RBI** (Reserve Bank of India) mandates **data localization / residency** (Indian payment/transaction records must stay physically stored inside India) and strict outsourcing rules (**Shared Responsibility Model**: a bank can outsource cloud servers, *never* legal accountability!). Therefore, banking **LLMs** (Large Language Models) require two guardrails: **(a) Private Network Mounting** (host the LLM inside the bank's private network—never send customer data to public APIs) and **(b) Internal RAG + Automated PII Masking** (fetch context from an internal **RAG** [Retrieval-Augmented Generation] store and automatically scrub names/accounts/PANs before the prompt reaches the LLM).
2. **Digital Personal Data Protection (DPDP) Act:** Sets India's privacy and consent rules via two roles: the **Data Fiduciary** (the bank/company legally responsible for processing data) and the **Consent Manager** (a registered platform letting citizens easily grant, check, or cancel data-sharing consent). **Key timeline:** **Nov 2025** (rules & Data Protection Board) → **13 Nov 2026** (consent manager registration opens) → **13 May 2027** (full fiduciary compliance takes effect).
3. **RBI's Unified Lending Interface (ULI):** A real-time, consent-driven credit data highway (built like UPI; $100$ lenders onboarded by **27 Feb 2026**) that joins two older rails: **CKYC** (Central Know Your Customer ID vault avoiding repeated paperwork) and **Credit Bureaus** like **CIBIL** (tracking loan **delinquency buckets** of $0\text{–}30$, $30\text{–}60$, $60\text{–}90$ days overdue, with $>90$ days classed as an **NPA** [Non-Performing Asset — a loan no longer generating income]).

> [!warning] Real-World Case: Loan-Stacking Fraud & Shared Accountability on ULI
> Credit bureaus only refresh roughly every **$30$ days**. Suppose a borrower's safe monthly repayment limit—measured by **FOIR** (Fixed Obligation to Income Ratio, comparing monthly loan **EMIs** [Equated Monthly Installments] to income)—supports at most a **₹40 lakh** loan. Exploiting the 30-day blind window, they apply simultaneously at 3 lenders; all three **sanction** (approve) and **disburse** (pay out) ₹40 lakh = **₹1.2 crore** total! This **loan-stacking** leaves the borrower $3\times$ **over-leveraged**, guaranteeing rapid default across all three lenders.
> - **How ULI fixes it:** Real-time, consent-based cross-lender queries at **underwriting** (vetting) expose concurrent approvals *before* money leaves, while also letting honest borrowers prove assets like **Fixed Deposits (FDs)** held in small cooperative banks.
> - **Who is accountable if SBI sends a wrong record over ULI?** Because ULI is strictly a transport rail that **stores zero customer data or consent**, accountability is **shared**: **Data Provider (SBI)** = source accuracy & fast fixes; **Platform (ULI)** = uptime & unaltered secure delivery; **Consuming Lender** = valid consent, downstream underwriting checks, grievances, and human oversight.

---

# 5.3 Financial Data Pipelines & Leakage-Free Features

## From ETL to ELT and the Medallion Architecture

Old pipelines used **ETL (Extract → Transform → Load)**: pull raw data from **core banking logs** (master deposit/transfer ledgers) or **loan origination systems** (application & approval systems), clean/filter it *first*, and load only the final table. The fatal flaw? Throwing away raw fields early makes regulatory audit replays or future feature ideas impossible!

Modern cloud banks therefore use **ELT (Extract → Load → Transform)** with the three-layer **Medallion Architecture**:
- **Bronze Layer:** Exact, untouched raw copies saved forever for regulatory audit replay.
- **Silver Layer:** Cleaned, deduplicated, standardized tables passing all Section 5.2 quality checks.
- **Gold Layer:** Aggregated, feature-engineered, business-ready tables feeding dashboards, statutory filings, and ML models.

**Three finance-specific pipeline rules:** **(1) End-to-end security** (encryption, access controls, and PII masking at *every* stage, not just Gold), **(2) Full auditability** (tracing any Gold prediction right back to exact Bronze rows), and **(3) Use-case-matched speed** (**near-real-time** streaming for card/UPI fraud vs. scheduled **nightly/weekly batch** jobs for portfolio reports).

> [!warning] Three Classic Pipeline Failures (Never "Build Once and Trust Forever"!)
> 1. **Upstream Schema Changes:** A source table silently grows from $10$ columns to $15$, crashing loaders or scrambling column positions.
> 2. **Volume Spikes:** Festival surges push $80\text{M}$ rows into a pipeline sized for $50\text{M}$ per $10$ minutes, causing overflows and dropped records.
> 3. **Silent Partial Failures:** A job reports "Success" after loading only $90\%$ of rows while silently skipping one branch server!
> **Fix:** Active monitoring—automated row-count reconciliations against source ledgers, strict schema checks, and freshness alerts.

## Feature Engineering & Preventing Data Leakage

**Feature engineering** turns cleaned raw records into smart numerical inputs (**features**) that capture real financial behavior—often delivering far bigger accuracy gains than switching ML algorithms:
1. **Aggregation features:** Rolling averages (e.g., $90$-day average spend) to smooth noisy daily swings.
2. **Recency & Frequency:** Days since last transaction (**recency**) and count over a recent window (**frequency**)—catching rapid tiny **card-testing** probes or sudden big transfers after dormancy (**account takeover**).
3. **Categorical encoding:** Turning text labels (UPI/ATM/branch, salaried/self-employed) into `0/1` numeric flags.
4. **Trend & Seasonality:** Direction of change (e.g., credit usage climbing for $3$ straight months = cash squeeze) and calendar cycles (festival spikes, payday bursts).

> [!warning] The Cardinal Sin of Financial ML: Data Leakage
> **Data leakage** happens whenever a feature sneaks in information that did **not yet exist** at the moment of the decision $t$. Every feature $x_j(t)$ must strictly obey the **point-in-time rule**:
> $$
> x_j(t) = f\!\left(\mathcal{I}_{\le t}\right)
> $$
> meaning it can ONLY use information $\mathcal{I}_{\le t}$ genuinely recorded on or before decision time $t$. Using post-approval EMI delays or total interest paid to predict default *at loan application* creates dazzling offline **backtesting** (historical test) scores that crash completely in live production! Always ask: *"Did we truly know this exact number at time $t$?"*

---

# 5.4 Week 5 Lab: Cleaning Legacy NBFC Loan Data (`loan_applications.csv`)

Acting as a Data Engineer at a mid-sized **NBFC** retiring its legacy origination system (`Week5_ELC_Starter.ipynb`), you turn a messy export (`loan_applications.csv`) into a Silver/Gold table for Week 7 credit modeling—plus a **$150\text{–}250$ word executive data quality summary** (defects found, fixes chosen, residual risks). *(A matching "Data Detective" drill applies the exact same checks to a mutual fund SIP churn export.)*

## Six Embedded Defects & The 7-Step Cleanup Workflow

| Column / Scope | Business Meaning | Embedded Bug & Correct Domain Fix |
| :--- | :--- | :--- |
| `monthly_income` | Repayment capacity | Missing mostly in `Self-Employed` → **add `income_missing_flag` + group-specific median** *(fit medians strictly on training split!)* |
| `employment_type` | Income stability | Messy spelling/casing variants → strip/lowercase & map into **exactly 2 categories** (`Salaried`, `Self-Employed`) |
| `application_date` | Origination timestamp | **Two conflicting date formats** → unify cleanly to `datetime64` (check zero unintended `NaT` nulls!) |
| `customer_age` | Demographic risk | Impossible ages (`< 18` minors cannot legally sign loan contracts in India, or `> 100`) → flag & drop/nullify with logged counts |
| `loan_amount` | Principal (**credit exposure** = max loss if borrower defaults) | **Negative values** → **NEVER use `abs()`!** Negative principals in legacy dumps are usually **reversals or cancelled disbursements**—quarantine/drop with documentation! |
| Full rows | Observation uniqueness | **Exact duplicate rows** → count & remove via `drop_duplicates()` |

**The 7 Steps:** `(1) Load & inspect` (`shape`, `dtypes`, `describe`) → `(2) Initial completeness check` → `(3) Consistency & standardization` (categories, mixed dates, age bounds, negative loans) → `(4) Deduplication` → `(5) Re-check stratified missingness & fix missing income` → `(6) Engineer 4+ point-in-time features` → `(7) Write executive quality summary`.

**Four Leakage-Free Engineered Features (all strictly known at `application_date`):**
1. **Loan-to-Income Ratio (`LTI`):** Years of annual income needed to cover the loan (mirrors FOIR pressure):
   $$
   \text{LTI} = \frac{\text{loan\_amount}}{\text{monthly\_income} \times 12}
   $$
2. **Income Bracket (`income_bracket`):** Fixed tiers (`pd.cut`) to capture non-linear debt stress.
3. **Origination Calendar Features (`app_month`, `app_quarter`, `is_quarter_end`):** Capture festival and March fiscal year-end cycles strictly from `application_date`.
4. **Encoded Categorical Flags (`is_self_employed`):** Clean `0/1` numbers for ML models.

> [!warning] Two Classic Exam Traps from the Lab (Problems 5.1 & 5.2)
> 1. **Missing Income Trap:** Dropping missing rows creates **selection bias** against self-employed borrowers; filling with the **overall mean** mixes two different groups, gets pulled by rich outliers, and erases the non-disclosure clue. Use **missingness flag + group median**, and compute medians **only on `X_train`** (never on full data, or test stats leak into training!).
> 2. **Date-Feature Leakage Trap:** `app_month` and `app_quarter` are $100\%$ point-in-time safe. By contrast, `days_since_application = max(application_date) - application_date` **violates point-in-time causality**! Using the dataset's maximum date peeks into future applications, unfairly correlates older loan **vintages** (origination cohorts) with longer windows to default, and collapses to `0` on every live loan!

---

# Quick Exam Cheat Sheet

## Plain-English Word List

| Term | Simple Meaning |
| :--- | :--- |
| **Market / Alternative / Transactional Data** | Public exchange feeds / outside non-traditional clues (satellites, web) / bank's own customer event logs. |
| **Signal Decay (Alpha Decay)** | Profit edge vanishing fast once everyone spots and trades the same public market signal. |
| **Methodological Drift** | Vendor quietly changing how they measure/process alternative data (vs. real-world behavior change). |
| **Bulk / Block Deal & Promoter Pledging** | Big daily exchange trade / private institutional window trade / founders pledging shares as loan safety (forced-sale risk). |
| **GIGO (Garbage In, Garbage Out)** | Bad input data guarantees bad model output, no matter how fancy the AI algorithm is. |
| **NBFC / SIP / FOIR / NPA** | Non-bank lender / automated monthly mutual fund plan / debt-to-income ratio / loan overdue $>90$ days. |
| **Data Governance vs. Management** | Setting rules, ownership & compliance (Committee) vs. daily technical execution (engineers & Stewards). |
| **Data Lineage (Apache Atlas)** | Full audit trail showing where a number came from, every edit applied, and who ran it. |
| **RBI Localization & RAG/PII Masking** | Keeping Indian payment data inside India; hosting banking LLMs privately and scrubbing PII before prompting. |
| **DPDP Act (Fiduciary / Consent Manager)** | India's data privacy law: accountable bank vs. citizen consent platform (full fiduciary compliance May 2027). |
| **ULI & Loan-Stacking** | RBI's real-time consent lending highway stopping borrowers from grabbing multiple loans inside the 30-day bureau lag. |
| **ELT & Medallion (Bronze/Silver/Gold)** | Load raw data first (**Bronze** for audits), clean (**Silver**), then engineer business features (**Gold**). |
| **Data Leakage & Point-in-Time** | Accidentally feeding future info ($\mathcal{I}_{>t}$) into a time-$t$ decision—inflates backtests, fails live. |

## How to Answer Typical Subjective Exam Questions

1. **"Compare Market, Alternative, and Transactional data—and explain what due diligence is needed before modeling."** — Contrast ownership, structure, speed, cleaning effort, and key risks (signal decay in market; methodological drift/licensing/privacy in alternative; PII & scale in transactional). Close with the **4-point Due Diligence Checklist** (Provenance, Timeliness, Coverage, Known Limitations—flagging missing docs as a major warning sign).
2. **"How do you audit and fix financial data quality? Illustrate with NBFC loans and SIP data."** — State **GIGO** and the asymmetric cost of late detection, then walk through **Completeness** (test if missingness is systematic, e.g., self-employed income → group median + binary flag, never drop/global-mean), **Consistency** (mixed dates, impossible ages `<18`/`>100`, never `abs()` negative loans—they are reversals!), and **Uniqueness** (deduplication + Aadhaar/PAN checks).
3. **"Distinguish Data Governance from Data Management, and explain RBI localization, DPDP Act, and ULI."** — Contrast policy/accountability (Committee + 4 pillars: ownership, least privilege, Apache Atlas lineage, retention) vs. technical execution (Stewards/management). Detail RBI localization + private LLM/RAG/PII masking, DPDP roles & 2025–2027 timeline, and how **ULI** stops **loan-stacking** (₹40L → ₹1.2 Cr across 3 lenders during 30-day bureau lag) under **shared accountability** (provider accuracy, rail transmission, consumer consent/oversight).
4. **"Why do modern banks prefer ELT with Medallion Architecture over classic ETL, and what breaks pipelines?"** — Classic ETL permanently discards raw fields, breaking audit replay and future features; **ELT + Bronze/Silver/Gold** keeps immutable raw data for audits while securing PII end-to-end and matching speed to use case (real-time fraud vs. batch reporting). Name the **3 failure modes** (schema changes, volume spikes, silent partial failures) and active monitoring fixes.
5. **"Explain Data Leakage using the point-in-time rule and give concrete examples of safe vs. leaky features."** — State $x_j(t) = f(\mathcal{I}_{\le t})$ and why leakage creates fake backtest accuracy that fails live. Contrast safe features (`LTI`, `app_month`, `app_quarter`, training-only medians) against leaky ones (post-disbursement EMI delays, full-dataset imputation medians, or `days_since_application` using `max(application_date)` which peeks into future rows and breaks across vintages).
