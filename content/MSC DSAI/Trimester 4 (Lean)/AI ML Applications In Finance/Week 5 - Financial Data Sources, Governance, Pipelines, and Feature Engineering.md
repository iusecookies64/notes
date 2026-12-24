> [!info] Lean Exam Briefing
> **The Big Picture:** Great financial AI fails or succeeds long before you choose an algorithm—it lives on finding the right data, proving it is trustworthy and legal to use, moving it through auditable pipelines, and engineering features that never peek into the future.
> **Read Time:** ~7 min | **Full Deep-Dive:** [Open Original Note](<../../Trimester 4/AI ML Applications In Finance/Week 5 - Financial Data Sources, Governance, Pipelines, and Feature Engineering.md>)

---

# The Big Picture: What This Week Is Really About

Think of Weeks 1–4 as a tour of the financial building—digital public infrastructure, cloud and distributed ledgers, capital markets, investment management, and insurance. Before Week 6 throws you into actual machine learning models, Week 5 pauses to give you a dose of reality: in regulated finance, **sourcing, auditing, governing, and engineering data takes far more effort than picking models or tuning hyperparameters.** Every model you build from here on assumes five habits: picking the right sources, fixing quality systematically, obeying privacy and regulatory boundaries, building auditable pipelines, and engineering features grounded in real-world causality.

The chapter unfolds as a clean four-stage assembly line. First, you map out **what financial data exists**—public market feeds, quirky alternative proxies, and your own internal transactional logs—and how to vet each one before trusting it (**Section 5.1**). Once you bring data in the door, reality bites: legacy exports are messy, regulators are watching, and personal data is radioactive, so you learn **data quality checks and Indian governance rules** (**Section 5.2**). Next, you move from one-off spreadsheets to **production pipelines and point-in-time feature engineering**, keeping an iron wall against data leakage (**Section 5.3**). Finally, you put all three layers together in an **NBFC loan-origination lab**, turning a broken legacy dump into a modeling-ready table (**Section 5.4**).

---

# 5.1 Financial Data Sources: Market, Alternative, and Transactional Data

If you ask a room of finance students where data comes from, most point straight to stock tickers. That is only one of three distinct universes—and understanding where each shines (and where it bites back) is the foundation of the whole week.

## Market Data and the Curse of Being Public

**Market data** is the clean, structured stuff: execution **prices**, **trading volumes** (how many shares or contracts changed hands, signaling liquidity and conviction), and live **quotes** (highest active **bid** and lowest active **ask**). It comes from regulated exchanges like **NSE** and **BSE**, vendors, and APIs, alongside **quarterly and annual financial statements** from listed firms. Whenever those disclosures surprise investors—say, unexpected loan losses—buyers and sellers reprice the stock immediately, a process called **price discovery**.

Here is the catch: because everyone sees the same public feeds at the same time, any obvious pattern gets traded away almost instantly. Finance calls this **signal decay** (or **alpha decay**).

> [!note] Don't Mix Up "Alpha" in an Exam
> In statistics and ML, $\alpha$ is a significance level, learning rate, or regularization weight. In investment finance, **alpha** means risk-adjusted excess return above a market benchmark—and once a crowd trades a signal, its alpha decays toward zero.

## Alternative Data: Hunting Outside the Exchange

Once public price feeds get picked clean, analysts go looking for real-economy clues nobody else has priced in yet. **Alternative data** covers non-traditional sources outside standard exchange feeds and statutory filings—think **satellite imagery** (counting cars in retail parking lots or measuring shadows on oil storage tanks), **social/news/print sentiment**, **aggregated web traffic**, and **anonymized credit card spend panels**.

Two forces drove this boom: fading informational edge in traditional feeds, and cheap elastic cloud compute (from Module 2) that finally makes chewing through terabytes of daily images or clickstreams affordable. Still, alternative data is usually unstructured or semi-structured, noisy, and carries three major headaches:
- **Silent methodological drift:** Unlike normal ML *data drift* (the world changing), a vendor might quietly swap satellite sensors or change sampling rules, breaking your numbers without warning.
- **Licensing limits:** Using a research-only feed for live trading or redistribution creates legal liability.
- **Privacy and compliance hazards:** Behavioral traces (card panels, geolocation) raise consent risks, and mishandled non-public feeds can cross into insider-trading territory—which is why course labs stick to public, licensed, or synthetic data.

## Transactional Data: What Only You Can See

Unlike external feeds you buy, **transactional data** is the granular, timestamped exhaust of your own business—payments, transfers, card swipes, loan repayments. It comes with three defining traits: **high volume and velocity**, **event-level granularity** (growing huge, fast), and **extreme sensitivity** because it is tied directly to **PII** (names, account numbers, tax IDs, phones, geolocation).

That proprietary depth powers three headline applications: **fraud detection** (scoring a transfer via real-time APIs after **OTP** authentication, triggering automated voice-call checks for anomalies, and balancing blocks against annoying **false positives**), **credit risk modeling** (repayment history predicts **credit default risk**—missing a legal debt obligation, not a Python default parameter!), and **customer segmentation**.

On Indian stock exchanges, specialized transactional disclosures also carry predictive weight: **bulk deals** (one client's daily on-screen trade exceeding a threshold like $0.5\%$ of listed shares, disclosed post-market), **block deals** (privately negotiated high-value institutional trades through a dedicated window so they do not shock screen prices), **promoter buying and corporate buybacks** (insider confidence, whereas sustained promoter selling flags caution), and **promoter share pledging** (using equity as loan **collateral**—if the stock drops, lender margin calls force collateral sales and accelerate the crash).

## Comparing the Three Worlds (and Vetting Any Feed)

| Dimension | Market Data | Alternative Data | Transactional Data |
| :--- | :--- | :--- | :--- |
| **Ownership** | External (exchanges, vendors); licensed | External (vendors, web, panels); licensed | Internal byproduct; owned outright |
| **Structure** | Highly structured, standardized | Unstructured or semi-structured | Structured, event-level, timestamped |
| **Velocity** | Real-time to scheduled | Periodic, delayed, or irregular | Very high volume & near-real-time |
| **Coverage** | Broad traded securities | Broad external economic context | Deep on own customers; blind outside |
| **Main Risks** | Licensing; rapid **alpha decay** | **Methodological drift**, licensing, privacy | Severe **PII** and confidentiality risk |

Strong production systems combine internal transactional depth (invisible to rivals) with external market and alternative context (invisible in internal logs). Before trusting *any* dataset, run the **four-point due diligence checklist**: **provenance** (how was it collected—verified payroll vs. self-reported web form?), **timeliness** (does refresh speed match the decision horizon?), **coverage** (does it match your target population, dates, and geography?), and **known limitations** (gaps, biases, past methodology shifts).

> [!warning] Silence Is a Red Flag
> If a vendor or internal team has **no documentation** of gaps, biases, or methodology changes, assume the dataset has never been audited—and treat that missing documentation itself as a major risk flag.

---

# 5.2 Data Quality Considerations and Data Governance Frameworks

Great—you picked promising datasets. Now you open them and find they are pulled from legacy core systems, branch terminals, third-party payment switches, and manual desks. Things are broken.

## Garbage In, Garbage Out—and the Three Quality Checks

Financial datasets reliably suffer from **four classic defects**: **missing values**, **duplicate records** (retries, flawed merges), **inconsistent formats** (mixing `DD-MM-YYYY` and `YYYY-MM-DD`, free text inside date columns), and **outliers/impossible values** (age $0$ or $>120$, birth year $1700$, negative amounts).

That matters because of the **GIGO (Garbage In, Garbage Out) principle**: no amount of algorithmic sophistication—classical stats, supervised ML, AutoML, or GenAI—rescues unverified inputs. Worse, finance has an **asymmetric cost of late detection**: catching a schema mismatch at ingestion takes minutes, while fixing it after it poisons scorecards, pricing engines, and RBI/SEBI regulatory filings means unwinding and restating everything downstream.

To catch defects early, run **three foundational checks**—always applying domain judgment, never blind scripts:
1. **Completeness checks:** Measure missingness and ask whether gaps are random or **systematic and informative** across cohorts or channels.
2. **Consistency checks:** Enforce uniform date/currency formats, canonical category labels, and valid domain bounds.
3. **Uniqueness checks:** Remove duplicate rows/entities—ideally prevented at onboarding via unique IDs like India's 12-digit **Aadhaar** and 10-character alphanumeric **PAN**.

**Two Worked Examples in Plain English:** In an **NBFC** (a regulated lender without a full banking license that cannot take demand deposits), an analyst spots $15\%$ missing `income`—nearly all **self-employed** applicants who lack uniform payslips—plus ages of $0$ and $>120$. Dropping missing rows biases the model against self-employed borrowers, and global mean imputation blurs two distinct income worlds; the smart fix is cohort-specific imputation plus a binary missingness flag (while trapping impossible ages via consistency checks). In a **mutual fund SIP** distributor export (under **AMFI** rules and **NISM Series V-A** certification, where $40\%$–$50\%$ of new investors quit within $12$ months), uniqueness removes duplicate rows, consistency aligns mixed date formats, and completeness catches optional-field gaps in mobile signup flows versus mandatory branch forms.

## Data Governance vs. Data Management

Once quality rules exist, who sets them and who enforces them? **Data governance** is the institutional framework of policies, roles, and accountability; **data management** is the hands-on technical execution.

| Dimension | Data Governance | Data Management |
| :--- | :--- | :--- |
| **Role** | Legislative / oversight layer (sets rules) | Operational / engineering layer (executes rules) |
| **Activities** | Ownership, access policies, retention mandates, consent decisions | Quality checks, permissions, ETL pipelines, archival/deletion jobs |

A working governance framework rests on **four core pillars**: **data ownership** (named accountability), **access controls** (**least-privilege** permissions on PII), **data lineage** (tracking origin, transforms, users, and timestamps—e.g., via **Apache Atlas** for audits), and **retention and disposal** (keeping records long enough for statutory audits, then securely deleting them). In practice, institutions split this into two tiers: a cross-functional **Data Governance Committee** (Legal, Compliance, IT, Business) setting policy and deciding consent reuse, and embedded **Data Stewards** enforcing masking, access, and retention day to day. This extends to **model governance** too—independent pre-launch validation, training data snapshots, and post-deployment drift monitoring.

## India's Regulatory Triad: RBI, DPDP Act, and ULI

Because you are studying finance in India, expect exam questions anchored in three regulatory pillars:

- **RBI Data Localization & Residency:** Designated Indian payment/transaction records must stay physically in India. Under the **Shared Responsibility Model**, you can outsource cloud infrastructure, *never* regulatory accountability. For banking **LLMs/GenAI**, that translates into two hard guardrails: **private network mounting** (no sending customer data to public LLM endpoints) and **internal RAG + automated PII masking** (redacting names, accounts, and tax IDs before inference).
- **DPDP Act (Digital Personal Data Protection):** Defines two statutory roles—the **data fiduciary** (the regulated institution deciding processing purposes and bearing legal duty) and the **consent manager** (an interoperable intermediary letting citizens grant, view, and revoke consent). Remember the phased timeline: **November 2025** (rules published, Data Protection Board established), **13 November 2026** (consent manager registration opens), and **13 May 2027** (core fiduciary obligations take full effect).
- **RBI's Unified Lending Interface (ULI):** A consent-driven, UPI-like digital credit rail ($100$ lenders onboarded by **27 February 2026**). It sits alongside **Central KYC (CKYC)** (centralized verified identity/address proofs) and **credit bureaus** like **CIBIL** (tracking **delinquency buckets** of $0$–$30$, $30$–$60$, $60$–$90$ days past due; anything overdue $>90$ days becomes a **Non-Performing Asset [NPA]**). Because bureaus refresh roughly every ~$30$ days, they leave a dangerous blind window. ULI closes that gap with real-time, consent-based checks at underwriting—even unlocking assets like **Fixed Deposits (FDs)** stuck in cooperative banks.

**The Loan-Stacking Example (Must-Know Story):** Suppose a borrower's **FOIR (Fixed Obligation to Income Ratio)** supports a safe **EMI** for just **₹$40\text{ lakh}$**. Exploiting the $30$-day bureau lag, they apply simultaneously at three lenders before the first **sanction** (approval) or **disbursement** (payout) hits CIBIL—and walk away with **₹$1.2\text{ crore}$** ($3\times$ their safe capacity; note $1\text{ lakh} = 10^5$, $1\text{ crore} = 10^7$). That **over-leveraged loan-stacking** practically guarantees rapid NPA default across all three lenders. ULI stops it by revealing concurrent obligations in real time. And if an error enters from SBI's feed, **ULI does not store customer data or consent**—so accountability is *shared*: **SBI** (data provider) owns source accuracy and correction; **ULI** (platform) owns uptime and unaltered transmission; and the **consuming lender** owns verifiable consent, downstream validation, grievances, and human-in-the-loop oversight.

---

# 5.3 Financial Data Pipelines and Feature Engineering Basics

Checking data once in a notebook is fine for a class project. Running a bank means data arrives nonstop—so you need an auditable pipeline that turns raw logs into clean, leakage-free model inputs.

## From ETL to ELT and the Medallion Architecture

Classic pipelines run **ETL** (**Extract** from core banking logs or legacy loan origination systems, **Transform** with Section 5.2 checks, **Load** into a warehouse). The flaw? Filtering before you load *permanently throws away raw attributes*, ruining audit replay and future feature ideas. Modern cloud finance stacks therefore flip the order to **ELT (Extract, Load, Transform)** paired with the three-tier **Medallion Architecture**:

```mermaid
flowchart LR
    Src["Core Banking & Legacy Logs"] --> B["Bronze (Immutable Raw Data)"]
    B --> S["Silver (Cleaned & Validated)"]
    S --> G["Gold (Features & BI / ML Ready)"]
```

- **Bronze** keeps unaltered raw extracts forever (for regulatory replay).
- **Silver** holds deduplicated, schema-validated, standardized records.
- **Gold** serves aggregated, feature-engineered tables to dashboards, statutory filings, and ML models.

Finance adds **three non-negotiable pipeline rules**: **end-to-end sensitivity** (encryption, access control, and PII masking at *every* stage, not just Gold), **auditability** (tracing any Gold number back to exact Bronze rows and code), and **use-case-driven timeliness** (near-real-time streaming for card/UPI fraud *before* settlement vs. nightly/weekly **batch** jobs for portfolio reports).

Never adopt a "build once and trust forever" mindset. Watch for **three classic failure modes**: **upstream schema changes** (e.g., $10$ expected columns suddenly becoming $15$), **volume spikes** (e.g., festival traffic pushing $80\text{M}$ records into a pipeline sized for $50\text{M}$ per $10\text{ min}$, causing overflow and drops), and **silent partial failures** (job reports "success" while quietly dropping one branch server and loading only $90\%$). Counter them with active monitoring: automated row-count reconciliations, schema assertions, and freshness SLAs.

## Feature Engineering and the Cardinal Sin of Data Leakage

**Feature engineering** transforms cleaned records into numerical variables isolating behavioral or economic signals—and in financial ML, it typically moves the needle *more* than swapping model families. Four workhorse techniques cover most problems: **aggregations** (rolling baselines like $90$-day mean transaction size), **recency & frequency** (days since last event and rolling counts—great for spotting rapid micro-authorizations from stolen-card testing or sudden transfers after dormancy), **categorical encoding** (binary/one-hot flags for channel, merchant, employment), and **trend & seasonality** ($3$-month rising credit utilization hinting at liquidity stress, or festival and post-salary calendar spikes).

Now comes the single biggest trap in financial ML: **data leakage**—accidentally letting future information sneak into features used at decision time $t$. Every feature $x_j(t)$ must pass the strict **point-in-time** rule:

$$
x_j(t) = f\!\left(\mathcal{I}_{\le t}\right)
$$

In plain English, this just says: **at decision moment $t$, a feature may only use information ($\mathcal{I}_{\le t}$) that was genuinely recorded and observable on or before $t$.** Sneaking in post-origination EMI delays or total interest collected makes offline cross-validation and **backtesting** look brilliantly accurate—only for the model to collapse silently in live production where the future hasn't happened yet. Always ask: *"Was this exact value observable at time $t$?"*

---

# 5.4 Experiential Learning: Raw Loan Data Lab

Everything clicks together in the Week 5 lab (`Week5_ELC_Starter.ipynb`). You play a **Data Analyst / Data Engineer** at a mid-sized **NBFC** retiring its legacy loan origination system. Your job: turn a messy dump (`loan_applications.csv`, documented in `data_dictionary.md`) into a Silver/Gold-ready table for Module 7 credit risk modeling, plus a crisp **$150\text{--}250$ word executive data quality summary**. *(A companion "Data Detective" exercise applies the same playbook to a mutual fund SIP export for $12$-month churn prediction.)*

## The Seven-Step Cleaning & Engineering Workflow

| Step | What You Actually Do | Key Lesson / Exam Takeaway |
| :--- | :--- | :--- |
| **1. Inspect** | Load CSV; check shape, types, head, summary stats | Understand schema before touching a single value |
| **2. Completeness** | Measure missingness overall and by raw `employment_type` | Spot *systematic* gaps early, before labels are cleaned |
| **3. Consistency** | Standardize `employment_type` to **two** canonical labels (`Salaried`, `Self-Employed`); parse **two mixed** `application_date` formats; flag ages $<18$ or $>100$; inspect `loan_amount <= 0` | Minors cannot legally contract loans in India; **never run `abs()` on negative loan amounts**—they usually signal reversals, cancelled disbursements, or accounting adjustments |
| **4. Uniqueness** | Detect and drop exact duplicate rows | Prevents double-counting borrowers or risk exposure |
| **5. Re-Check & Impute** | Confirm `monthly_income` missingness concentrates in `Self-Employed` | Pair `income_missing_flag` ($0/1$) with **group-specific median imputation**—fit medians strictly on the **training split** in Module 7 |
| **6. Feature Engineering** | Build $\ge 4$ point-in-time features from `application_date` and cleaned columns | Capture debt burden, brackets, seasonality, and segment flags with zero leakage |
| **7. Executive Summary** | Write $150\text{--}250$ words on defects, fixes, and residual risks | Translate technical hygiene into business caveats (e.g., confirming negative principals with operations) |

The star engineered feature measures how many years of gross annual income it takes to cover the requested principal (`loan_amount`, which is the lender's **credit exposure**):

$$
\text{LTI} = \frac{\text{loan\_amount}}{\text{monthly\_income} \times 12}
$$

In plain English, this just measures **repayment stretch**: a bigger **Loan-to-Income (LTI)** ratio means more years of income needed to repay the loan, echoing FOIR affordability stress. Alongside LTI, the lab adds **income brackets** (catching non-linear stress across tiers), **calendar seasonality features** (`app_month`, `app_quarter`, `is_quarter_end`), and **encoded flags** (`is_self_employed` / one-hot indicators).

## Two Lab Design Questions Worth Remembering

- **Why not drop missing incomes or fill with the global mean? (Problem 5.1):** Dropping rows disproportionately deletes `Self-Employed` applicants (selection bias). Filling with the overall mean blurs two very different income cohorts, gets skewed by rich outliers, and erases the informative "income undisclosed" signal. **Group-specific median + binary missingness flag** wins—provided you compute the medians on the *training split only* so test statistics never leak back into training.
- **Which date feature leaks the future? (Problem 5.2):** `app_month` and `app_quarter` depend solely on `application_date` $= t$—clean and point-in-time safe. By contrast, `days_since_application = max(application_date) - application_date` uses future applications to compute `max(application_date)`. Older loan **vintages** get larger values tied to longer **default maturation windows**, inflating historical metrics while collapsing to $0$ in live scoring.

With clean, governed, leakage-free tables in hand, **Week 6** kicks off **supervised learning, model evaluation, and imbalanced data in finance**—where rare defaults and fraud make plain classification accuracy deeply misleading.

---

# Exam Cheat Sheet: Key Points to Write

## Key Terms & Plain-English Meanings

| Term / Acronym | Plain-English Meaning |
| :--- | :--- |
| **Alpha / Signal Decay** | Risk-adjusted excess return over a benchmark; fades toward zero once everyone trades the same public signal |
| **Methodological Drift** | Measurement shift caused by a vendor changing sensors/pipelines (distinct from real-world ML data drift) |
| **Bulk / Block Deal** | Bulk: large on-screen daily trade (e.g., $>0.5\%$ shares), disclosed post-market. Block: private high-value institutional window trade |
| **Promoter Share Pledging** | Founders using stock as loan collateral; sharp price drops trigger margin calls and forced selling |
| **GIGO** | *Garbage In, Garbage Out*—corrupt inputs break every model regardless of algorithm sophistication |
| **NBFC** | *Non-Banking Financial Company*—regulated lender that issues loans without a full banking license (no demand deposits) |
| **SIP / AMFI / NISM V-A** | Automated periodic mutual fund plan; Indian distributor regulator (AMFI) and required certification (NISM Series V-A) |
| **Data Lineage (Apache Atlas)** | Audit trail of where data came from, every transformation, and who/what ran it with timestamps |
| **DPDP Act** | India's privacy law defining **data fiduciaries** and **consent managers** (rollout: Nov 2025 $\to$ 13 Nov 2026 $\to$ 13 May 2027) |
| **ULI / CKYC / CIBIL / NPA** | Real-time consent lending rail (ULI), shared KYC vault (CKYC), credit bureau (CIBIL), loan overdue $>90$ days (NPA) |
| **FOIR / EMI / Loan-Stacking** | Debt-to-income affordability check via monthly installment; grabbing simultaneous loans inside the $30$-day bureau lag |
| **Medallion (ELT)** | Raw **Bronze** (immutable audit replay) $\to$ cleaned **Silver** $\to$ feature/BI-ready **Gold** |
| **Data Leakage / Point-in-Time** | Letting post-decision info ($\mathcal{I}_{>t}$) enter a feature; violates $x_j(t)=f(\mathcal{I}_{\le t})$ and ruins live performance |
| **LTI Ratio** | Loan principal divided by annual income; gauges repayment stretch and credit exposure pressure |

## If Asked in the Exam

1. **Compare Market, Alternative, and Transactional Data:** Walk through ownership, structure, velocity, coverage, and governance risks (table above), mention **alpha decay** vs. **methodological drift** vs. **PII**, and close with the **four-point due diligence checklist** (provenance, timeliness, coverage, known limitations).
2. **Design a Data Quality & Governance Plan for a Bank/NBFC:** Anchor on **GIGO** and asymmetric late-detection costs; list the **four defects** and **three checks** (completeness, consistency, uniqueness with Aadhaar/PAN); distinguish **Governance** (Committee, policy) from **Management** (Stewards, execution); cover the **four pillars** (ownership, least-privilege access, Apache Atlas lineage, retention/disposal).
3. **Explain Indian Regulatory Safeguards for AI/GenAI & Lending:** Tie **RBI localization** and the **Shared Responsibility Model** to private LLM mounting + RAG + PII masking; give **DPDP Act** roles and the 2025–2027 dates; walk through **loan-stacking** (₹$40\text{ lakh}$ $\to$ ₹$1.2\text{ crore}$) and **ULI's shared accountability** across provider, platform, and consuming lender.
4. **Architect an Auditable Financial Pipeline:** Contrast **ETL** (loses raw data) vs. **ELT + Bronze/Silver/Gold Medallion**; hit end-to-end sensitivity, lineage, and latency matching (streaming fraud vs. batch reporting); diagnose **schema changes, volume spikes, and silent partial failures** with active monitoring (row counts, schema assertions, freshness SLAs).
5. **Prevent Leakage in Feature Engineering:** Name the four feature families (aggregation, recency/frequency, encoding, trend/seasonality); quote **$x_j(t)=f(\mathcal{I}_{\le t})$** in plain English; prove it using **group median imputation on the training split only** and why **`app_month` works while `max(application_date) - application_date` leaks future data**.

## Common Traps to Avoid

- **Never use `abs()` on negative loan amounts:** Negative principals in legacy dumps usually represent reversals, cancelled disbursements, or accounting adjustments—flag/drop/quarantine them with documentation, do not flip the sign.
- **Don't confuse vendor methodological drift with ML data drift:** One is the instrument/vendor changing how it measures; the other is real-world behavior shifting.
- **Don't skip cohort stratification on missingness:** Always test whether missing data is *systematic* (e.g., self-employed incomes, mobile signup flows) before dropping rows or imputing globally.
- **Don't blame ULI as a data store or assume cloud outsources compliance:** ULI stores *neither* customer data nor consent (accountability is shared), and under RBI's Shared Responsibility Model, accountability is *never* outsourced.
