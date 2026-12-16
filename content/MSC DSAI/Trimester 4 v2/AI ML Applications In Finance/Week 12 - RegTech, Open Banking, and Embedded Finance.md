Weeks 6–11 established the core predictive and generative modeling toolkit for financial applications—disciplined evaluation under class imbalance (Week 6), interpretable credit scorecards (Week 7), real-time fraud detection (Week 8), temporal forecasting (Week 9), financial text mining (Week 10), and auditable generative AI workflows (Week 11). Week 12 shifts from isolated model construction to the institutional, legal, and infrastructural perimeter governing those models in production, closing the loop back to digital identity (KYC) and Digital Public Infrastructure (DPI) from Week 1: compliance automation via **RegTech** and **AML/KYC** monitoring (Section 12.1), consented data sharing via **Open Banking** and global API frameworks (Section 12.2), **Bank 4.0**, **Embedded Finance**, and course synthesis (Section 12.3), and the **Sahyadri Bank** transaction-monitoring lab under capacity limits and selection bias (Section 12.4).

# 12.1 RegTech, AML, and KYC Monitoring

Financial institutions operate under bank charters conditioned on compliance with binding **statutory rules** (legislation enacted by governments and enforced by financial regulators) across every **jurisdiction** (legal territory) in which they operate. Because modern banks process tens of millions of daily transfers and thousands of weekly account openings, manual compliance review cannot scale.

## Automating Compliance with RegTech

> [!abstract] Definition: RegTech (Regulatory Technology)
> **RegTech** is the application of software infrastructure, machine learning, text mining, and generative AI to help regulated financial institutions execute statutory compliance obligations more accurately, scalably, and cost-effectively than manual workflows. By contrast, **SupTech** (*Supervisory Technology*) denotes analytics tools deployed by regulatory agencies themselves to supervise institutions.

Three structural forces made RegTech mandatory rather than optional:

1. **Post-2008 Regulatory Complexity:** Following the 2008 global financial crisis, regulators enacted granular rules requiring banks to continuously prove capital adequacy, risk exposure tracking, and illicit-flow surveillance across product lines.
2. **Transaction Volume Scaling:** Instant payment rails—such as India's **Unified Payments Interface (UPI)**, which settles real-time bank-to-bank transfers at massive daily volume—exceed human inspection capacity by orders of magnitude.
3. **Escalating Enforcement Penalties:** Regulatory breaches trigger formal **enforcement actions** (legal sanctions spanning public censure, business restrictions, and monetary fines). Global Anti-Money Laundering (AML) penalties routinely reach hundreds of millions or billions of dollars, creating a direct balance-sheet incentive for automated controls.

### Four Categories of RegTech Applications

Production RegTech deployments cluster into four operational domains, each adapting course ML techniques under audit and legal constraints:

| RegTech Category | Core Compliance Function | Key Course ML / Tech Connection |
|---|---|---|
| **Transaction Monitoring** | Flagging transactions and account behaviors indicative of money laundering or financial crime | Module 8 fraud detection (stream anomaly detection, velocity features, network graph features) |
| **Regulatory Reporting Automation** | Compiling and submitting mandatory supervisory filings while reducing manual errors | Module 10 text mining (document parsing) and Module 11 generative AI (drafting/reviewing compliance filings) |
| **Identity Verification & KYC** | Automating customer identity checks and due diligence at account onboarding | Module 1 digital identity frameworks (eKYC and VKYC) |
| **Regulatory Change Management** | Monitoring evolving statutory circulars across jurisdictions and mapping affected internal policies | Module 10 text mining and Module 11 generative AI (clause extraction and policy-impact mapping) |

For example, in regulatory change management, NLP pipelines parse a newly issued $150$-page central-bank digital-lending circular and map updated statutory clauses directly to internal credit workflows prior to enforcement deadlines.

### Internal Business Case for RegTech

In corporate finance, departments are classified as either **revenue centers** (business units generating interest income or fees, such as lending desks) or **cost centers** (support units incurring expense to manage operational or legal risk). Because compliance is typically budgeted as a defensive cost center, RegTech proposals frequently face funding friction. Effective business cases reframe RegTech as a measurable risk-reduction and efficiency investment across three quantities:

- **Manual Review Hours Eliminated:** Hours saved by automating repetitive filings and low-risk alert triage.
- **False Positive Reduction:** Reallocating existing investigator capacity from benign alerts toward high-risk cases without linear headcount growth.
- **Regulatory Fines Avoided:** Mitigating compliance gaps before they trigger supervisory enforcement actions and reputational loss.

The largest and technically hardest RegTech domain is monitoring ongoing customer behavior for money laundering.

## AML and KYC Monitoring

**Money laundering** is the process of routing illicit proceeds (from narcotics, tax evasion, corruption, cyber-extortion, or fraud) through legitimate financial rails to disguise their criminal origin. Standard financial-crime frameworks decompose laundering into three stages:

1. **Placement:** Introducing illicit cash into the formal financial system. To evade statutory cash-reporting thresholds, criminals use **structuring** (also called **smurfing**)—splitting a large sum into multiple smaller deposits placed across days or branches just below the reporting trigger. *(Domain note: unlike CS/DS data structuring, **structuring** in AML is a statutory crime.)*
2. **Layering:** Moving placed funds through complex multi-hop transfers to sever the audit trail. Common mechanisms include **mule accounts** (third-party accounts used strictly as transit conduits), **shell companies** (registered entities lacking genuine operations or employees), **rapid pass-through** (funds entering an account and exiting almost immediately), and **round-tripping** (cycling funds offshore and back to appear as legitimate foreign capital). *(Domain note: unlike neural network layering, **layering** in AML denotes obscuring an illicit money trail across intermediate hops.)*
3. **Integration:** Re-entering disguised funds into the legitimate economy via luxury asset purchases, fabricated consulting invoices, or cash-intensive fronts so proceeds appear as lawful income.

For instance, $\text{₹}40{,}00{,}000$ in illicit cash may be placed via ten couriers depositing $\text{₹}95{,}000$ each into retail accounts below a $\text{₹}1{,}00{,}000$ trigger (structuring), wired within hours at $95\%$ pass-through into a shell trading firm (layering), and paid out as a director's salary or commercial real-estate purchase (integration).

> [!abstract] Definition: AML and KYC as a Continuous Lifecycle
> - **Know Your Customer (KYC):** Verifying a customer's identity at onboarding, conducting **due diligence** (evaluating risk profile, beneficial ownership, and **Politically Exposed Person (PEP)** status—senior public officials or close associates carrying elevated bribery/corruption risk), and recording expected legitimate activity.
> - **Anti-Money Laundering (AML):** The statutory obligation to monitor ongoing financial flows for suspicious patterns and submit confidential **Suspicious Activity Reports (SARs)**—termed **Suspicious Transaction Reports (STRs)** in India and several jurisdictions—to the national **Financial Intelligence Unit (FIU)** (e.g., **FIU-IND** in India, **FinCEN** in the US). Strict **anti-tipping-off laws** prohibit disclosing to a customer that they are under investigation or that a SAR/STR has been filed.

Modern compliance replaces one-time onboarding checks with **perpetual KYC (pKYC)** across three continuous stages:

1. **Verify at Onboarding (KYC):** Authenticate identity (eKYC/VKYC) and screen baseline risk.
2. **Establish a Behavioral Baseline (KYC):** Record expected normal activity, such as a salaried customer's income or a merchant's **declared monthly turnover** (expected monthly business sales inflow).
3. **Monitor Continuously for Deviation (AML):** Compare live transaction streams against the evolving baseline to surface anomalies for human investigation.

### Machine Learning in AML Transaction Monitoring

AML detection adapts Module 8's fraud-detection engineering across three modeling pillars:

- **Velocity Features:** Tracking spikes in transaction count or monetary volume over rolling windows relative to historical baselines or KYC declarations (e.g., an account declared at $\text{₹}20{,}000$/month suddenly receiving $\text{₹}8{,}00{,}000$ in weekly cash deposits).
- **Network-Based Features:** Computing graph metrics across counterparties to detect funneling topologies—such as $20$ unrelated senders routing funds into a single hub account that consolidates payouts to one beneficiary.
- **Hybrid Supervised and Unsupervised Learning:** Supervised classifiers trained on confirmed historical cases detect known criminal **typologies** (established laundering blueprints), while unsupervised anomaly detectors flag novel patterns absent from labeled history.

### Operational Challenges Unique to AML

> [!warning] Structural Pitfalls Unique to AML Monitoring
> 1. **Extreme False Positive Rates (Alert Fatigue):** Production rule-based AML engines routinely exhibit false positive rates exceeding $90\%$ (often $>95\%$), creating **alert flooding** and **alert fatigue** that bury genuine criminal activity inside benign noise.
> 2. **Long-Horizon Adversarial Adaptation:** Unlike payment-card theft (drained in minutes), laundering networks adapt patiently over months, calibrating transaction amounts and spacing transfers to remain beneath short-term velocity thresholds.
> 3. **Cross-Jurisdictional Complexity:** Global banks must reconcile differing statutory cash thresholds, SAR/STR deadlines, data-privacy statutes, and definitions of suspicious activity across national regimes.

### Human-in-the-Loop Alert Prioritization and Precision–Recall

Because false positive rates exceed $90\%$, full end-to-end automated freezing or SAR/STR filing is neither statistically defensible nor regulatorily permitted. Banks also retain deterministic rules rather than replacing them entirely with black-box classifiers because regulators require auditable hard triggers for statutory red flags. Consequently, ML serves a **human-in-the-loop** **alert prioritization (triage)** function: ranking flagged accounts by estimated criminal probability so investigators allocate finite daily capacity to the highest-risk cases first.

Under the extreme asymmetric cost structure of AML—where missing an active laundering ring triggers severe regulatory fines and criminal liability—systems deliberately optimize for **high recall** at the expense of lower precision and higher investigative review volume.

### Sanctions Screening

**Sanctions screening** evaluates customers and payment **counterparties** (the entity on the opposite side of a transfer) against government **watchlists** and **sanctions lists** of restricted individuals, organizations, and jurisdictions. *(Domain note: in finance, **sanctions** denote legally binding economic bans, asset freezes, and transaction prohibitions enforced by authorities such as the UN or US OFAC, not official permission.)*

Unlike behavioral AML prediction over transaction histories, sanctions screening is fundamentally a **matching problem** relying on Module 10 NLP techniques: **fuzzy name matching** across writing scripts, **transliterations** (mapping Arabic, Cyrillic, Chinese, or Devanagari names into Latin characters with multiple valid spellings), token permutations, abbreviations, and typographical errors.

> [!note] Precision–Recall Tension in Sanctions Screening
> - **Overly strict posture** (triggering on weak phonetic/string similarity) floods analysts with false positives on common surnames (low precision).
> - **Overly loose posture** (requiring near-exact string matches) misses sanctioned parties disguised via transliteration variants, omitted middle names, or typos (low recall), exposing the bank to strict-liability legal violations.

> [!summary] Section 12.1 Summary
> RegTech automates compliance across transaction monitoring, reporting, KYC, and regulatory change management, justified via review hours saved, false positives reduced, and fines avoided. AML/KYC operates as a continuous baseline-and-monitoring lifecycle (targeting placement, layering, and integration typologies via confidential SAR/STR reporting to national FIUs). Because AML suffers $>90\%$ false positive rates, long-horizon evasion, and multi-jurisdictional rules, banks combine deterministic rules with human-in-the-loop ML triage, recall-oriented design, and fuzzy NLP sanctions screening.

While RegTech governs compliance *inside* an institution's perimeter, open banking regulations simultaneously transform how customer data moves *between* institutions and external applications.

---

# 12.2 Open Banking, APIs, and Global Regulatory Frameworks

Historically, banks treated customer balance sheets and transaction ledgers as proprietary silos, creating switching friction where customers had to export static PDF statements to apply for external loans or budgeting tools. Open banking transfers data agency from the institution to the customer.

## Open Banking and the Role of APIs

> [!abstract] Definition: Open Banking
> **Open banking** is the standardized practice of banks securely sharing customer financial data (balances, transaction histories, spending patterns) and specific banking functions with authorized third-party providers under explicit customer consent.

### Secure APIs vs. Legacy Screen Scraping

Open banking executes via **Application Programming Interfaces (APIs)**: the bank authenticates the customer directly, issues a scoped authorization token to the third-party application, and returns only the consented data payload over encrypted channels. This architecture replaced **screen scraping**. *(Domain note: unlike scraping public HTML pages in data science, legacy banking **screen scraping** required customers to surrender live online-banking usernames and passwords so an automated bot could impersonate the user and parse private portal HTML.)*

| Dimension | Legacy Screen Scraping | Open Banking Secure APIs |
|---|---|---|
| **Authentication Mechanism** | Customer shares live bank username and password with third party | Tokenized delegation via bank-managed authentication; credentials never shared |
| **Access Scope & Control** | Unbounded, all-or-nothing access matching full portal login | Granular, scoped access restricted to consented endpoints and fields |
| **Bank Visibility** | Automated bot logins indistinguishable from genuine customer sessions | Bank authenticates the third-party provider and logs consented API calls |
| **Revocability** | Customer must change banking password to terminate access | Customer revokes specific provider tokens via permission dashboard |

> [!warning] Failure Modes of Screen Scraping
> Storing raw customer credentials created high-value breach targets, broke bank fraud-detection telemetry by masking bot traffic as customer logins, and caused brittle parsers to fail whenever portal HTML changed.

### Ecosystem Benefits Across Market Participants

- **Customers:** Gain tailored services and fairer credit access. For example, a freelancer lacking a traditional **credit bureau file** (a historical record of past loan repayments) can consent to share real-time **cash flows** (salary/invoice inflows, rent outflows, multi-bank balances)—supplying the **alternative data** used in Module 7 credit scoring.
- **Fintech Challengers:** Launch budgeting, lending, or payment products over open APIs without incurring the multi-year capital and regulatory burden of obtaining a full **banking license** (statutory charter to accept public deposits).
- **Incumbent Traditional Banks:** Gain visibility into external customer accounts via consented cross-bank aggregation, enabling richer multi-institution product design.

### Security Risks and Consent Safeguards

Expanding third-party API integrations enlarges the **security attack surface**: a breach at an accredited third-party application can expose customer data extracted from an otherwise uncompromised bank. Open banking frameworks mitigate this risk through two architectural and legal controls:

1. **Standardized Security Protocols:** Mandatory regulatory accreditation for third parties alongside cryptographic authentication, authorization, and payload encryption.
2. **Explicit, Granular, Time-Limited, and Revocable Consent:** Permissions are scoped in purpose and duration (e.g., $90$-day read-only transaction access without payment initiation rights) and can be revoked at any time. This operationalizes **data minimization**: sharing strictly the minimum dataset required for the specified purpose and duration.

Because incumbent banks viewed customer ledgers as a competitive moat, standardized APIs alone rarely prompted voluntary sharing—making regulatory mandates decisive in most major markets.

## PSD2 and Open Banking Regulation Globally

Under the European Union's **PSD2** (*Second Payment Services Directive*, effective 2018), banks are legally mandated to expose APIs to two licensed third-party categories:

- **Account Information Service Providers (AISPs):** Licensed entities granted *read-only* API access to account balances and transaction histories.
- **Payment Initiation Service Providers (PISPs):** Licensed entities authorized to *initiate direct bank-to-bank payments* from a customer's account on their behalf, bypassing card networks.

PSD2 enforces **Strong Customer Authentication (SCA)**—multi-factor verification combining at least two independent factors (knowledge, possession, or inherence)—whenever consent is granted or a payment is initiated.

India extended its **Digital Public Infrastructure (DPI)** architecture (Module 1) to consented data via the **Account Aggregator (AA)** framework, separating three regulated entities: **Financial Information Providers (FIPs)** (banks, insurers, depositories, and tax platforms holding records), **Financial Information Users (FIUs)** (lenders or wealth apps consuming data), and licensed **Account Aggregators (AAs)** acting as neutral consent managers. Upon customer approval, the AA generates a digitally signed, machine-readable **consent artifact** specifying accounts, date range, purpose, and expiry, and routes **end-to-end encrypted** packets from FIP to FIU while remaining strictly **data-blind** (unable to decrypt or store underlying financial records).

> [!warning] Acronym Collision: "FIU"
> - **AML Compliance (Section 12.1):** **FIU** = *Financial Intelligence Unit* (the national government agency—e.g., FIU-IND or FinCEN—receiving confidential SARs/STRs).
> - **India Account Aggregator (Section 12.2):** **FIU** = *Financial Information User* (a regulated commercial institution consuming consented customer data from an FIP via an AA).

### Comparative Global Regulatory Frameworks

| Region / Framework | Regulatory Philosophy | Key Characteristics & Mechanism |
|---|---|---|
| **European Union — PSD2** (effective 2018) | **Mandatory and prescriptive** | Compelled EU banks to provide standardized API access for AISPs (read) and PISPs (payment initiation) under customer consent and Strong Customer Authentication (SCA). |
| **United Kingdom — Open Banking** | **Mandatory (targeted)** | Applied mandatory standardized open API rules specifically to the UK's largest incumbent retail banks to stimulate competition. |
| **United States** | **Market-driven and voluntary** | Evolved via voluntary industry standards and bilateral commercial agreements between banks and data aggregators rather than a unified federal mandate. |
| **India — Account Aggregator (AA)** | **DPI intermediary model** | Licensed, data-blind AA intermediaries manage digital consent artifacts and encrypted flows between FIPs and FIUs, avoiding bilateral $N \times M$ bank-fintech API integrations. |

### Transition from Open Banking to Open Finance

Initial open banking mandates covered **payment accounts** (checking and savings ledgers). **Open finance** extends identical consented API governance across the broader financial balance sheet:

- **Insurance policies** (health, life, auto, property)
- **Investments and wealth portfolios** (equities, mutual funds, bonds, brokerage holdings)
- **Pensions and retirement accounts** (balances and contribution histories)
- **Mortgages and broader lending products** (real-estate, auto, personal, and business loans)

> [!note] Impact of Open Finance on Financial AI/ML
> Predictive performance in credit scoring (Module 7), fraud detection (Module 8), and forecasting (Module 9) is bounded by feature completeness. Consented cross-product open finance profiles eliminate single-bank blind spots and directly expand feature engineering capacity.

> [!summary] Section 12.2 Summary
> Open banking shifts data ownership from closed bank silos to customers using secure, scoped APIs that eliminate the credential risks of screen scraping, safeguarded by cryptographic protocols, data minimization, and time-limited revocable consent. Regulatory approaches span mandatory EU (PSD2: AISPs, PISPs, SCA) and UK rules, voluntary US bilateralism, and India's DPI-based Account Aggregator model (FIPs, FIUs, data-blind consent artifacts), all expanding into open finance across insurance, investments, pensions, and loans.

Once regulated APIs decouple financial data and capabilities from bank branches and proprietary apps, banking itself dissolves into external digital workflows—defining Bank 4.0 and embedded finance.

---

# 12.3 Bank 4.0, Embedded Finance, and Course Synthesis

The expansion of open APIs reshapes distribution across both **retail finance** (consumer savings, personal credit, payments) and **commercial finance** (working capital, payroll, merchant settlement), culminating in the **Bank 4.0** paradigm before we synthesize the twelve-module curriculum.

## Bank 4.0 and Embedded Finance

Banking distribution has progressed through four structural stages:

| Stage | Primary Delivery Channel | Core Experience & Paradigm |
|---|---|---|
| **Bank 1.0** | Physical branches | All transactions and advisory required in-person branch visits. |
| **Bank 2.0** | Online web portals | Browser-based internet banking largely replicated branch workflows digitally. |
| **Bank 3.0** | Mobile-first smartphone apps | Dedicated banking apps became the primary customer interface. |
| **Bank 4.0** | Embedded & invisible digital contexts | Banking capabilities integrate seamlessly inside non-financial platforms at the point of need. |

### Embedded Finance and Banking-as-a-Service

> [!abstract] Definition: Embedded Finance
> **Embedded finance** is the integration of financial services—payments, instant payouts, lending, insurance, or financial advice—directly within a non-financial platform's user experience at the point of need, eliminating separate visits to a bank or standalone financial app.

Representative examples include:

1. **Instant Driver Payouts:** Ride-hailing platforms disbursing trip earnings immediately inside the driver app, bypassing multi-day bank settlement cycles.
2. **Checkout Financing (BNPL):** E-commerce checkouts offering **Buy Now, Pay Later (BNPL)**—short-term installment credit splitting a purchase into scheduled repayments—inline without redirecting to a bank loan portal.

Operationally, embedded finance relies on **Banking-as-a-Service (BaaS)**: a licensed **sponsor bank** exposes core regulated capabilities (deposit ledgers, payment rails, card issuance, compliance screening) via APIs to a non-bank platform. The platform controls the front-end interface while the sponsor bank holds the charter, safeguards funds, and bears legal accountability inside the **regulatory perimeter** (the statutory boundary defining which activities fall under supervisory oversight and consumer-protection law).

### AI/ML Capabilities in Bank 4.0

- **Real-Time Embedded Credit Scoring (Modules 7 & 8):** Instant checkout **underwriting** (evaluating borrower creditworthiness, verifying cash flows, and setting loan approval, limit, and pricing) requires Module 7 scorecards to run under Module 8 millisecond latency constraints.
- **Continuous Background Fraud Detection (Module 8):** Silent real-time scoring protects one-tap checkouts and instant payouts.
- **Personalized Embedded Advice (Module 11):** Generative AI surfaces context-aware financial guidance within consumer interfaces.
- **Invisible, High-Speed Compliance (Module 12):** Embedded distribution does not relax statutory obligations; KYC, sanctions screening, and AML checks must execute invisibly in real time without adding friction for legitimate users.

### Neobanks and Human–AI Division of Labor

**Neobanks** are branchless, digital-only banks built natively on cloud infrastructure (Module 2) rather than patched onto **legacy mainframes** (rigid, batch-oriented core banking systems at traditional banks that are slow and risky to modify), enabling faster product iteration. However, neobanks lack physical branch networks for cash handling or in-person support and must build customer trust without decades of **brand equity** *(note: in finance, **equity** denotes ownership value—assets minus liabilities, or shares—whereas brand equity borrows this term to denote the economic value of accumulated reputation and customer trust)*.

> [!note] Role of Human Expertise in Bank 4.0
> Automation handles routine high-frequency transactions, while human advisors remain essential for complex, high-stakes decisions—such as mortgage origination, retirement planning, and commercial loan structuring. Durable financial institutions combine automated workflows with human judgment at critical decision points.

## Course Synthesis

Across Modules 1–12, the curriculum builds a cumulative operational stack:

1. **Conceptual & Technical Foundations (Modules 1–2):** Digital identity (eKYC/VKYC), DPI (UPI), cloud systems, big data, and blockchain.
2. **Industry Disruption (Modules 3–4):** Structural change across asset servicing, capital markets, investment management, and insurance.
3. **Data & Core ML Foundations (Modules 5–6):** Data quality auditing, split discipline, leakage prevention, precision–recall trade-offs, and interpretability.
4. **End-to-End Financial ML Systems (Modules 7–10):** Credit scorecards (Module 7), real-time fraud detection (Module 8), time-series forecasting (Module 9), and financial text mining (Module 10).
5. **Generative AI (Module 11):** LLM drafting and analysis under auditability and prompt-testing controls.
6. **Regulatory & Ecosystem Context (Module 12):** RegTech, AML/KYC, Open Banking/PSD2/AA, and Bank 4.0/Embedded Finance.

### Two Cross-Cutting Themes

> [!theorem] Theme 1: Interpretability Paired with Human-in-the-Loop Judgment
> In regulated finance, ML augments rather than replaces human accountability:
> - **Module 6:** Interpretability vs. model-complexity trade-offs.
> - **Module 7:** Points-based credit scorecards and human-governed approval cutoffs.
> - **Module 8:** Fraud decline reason codes and human investigation queues.
> - **Module 11:** Auditability and human oversight over generative AI outputs.
> - **Module 12:** ML alert triage supporting human investigator dispositions in AML.

> [!theorem] Theme 2: Honest, Disciplined Validation Without Hindsight Leakage
> Validating financial models requires separating **decision-time observable information** from **post-outcome hindsight**:
> - **Module 6:** Leakage-free train–test splitting.
> - **Module 7:** Resampling discipline in credit scorecard construction.
> - **Module 9:** Walk-forward temporal validation and guarding against **backtest overfitting** (tuning strategies on historical market noise until random fluctuations are memorized).
> - **Module 11:** Systematic prompt testing and evaluation for generative AI.

### Enduring Practitioner Framework

Because specific libraries, architectures, and statutory deadlines evolve rapidly, practitioners anchor every financial AI deployment to four invariant questions:

1. **Problem & Metric Alignment:** *What is actually being predicted or generated?* Map the financial mechanism first and align metrics to operational constraints (e.g., investigator capacity, default loss).
2. **Validation Integrity:** *What does honest, leakage-free validation require here?* Enforce strict point-in-time boundaries.
3. **Human Oversight:** *Where must human judgment stay in the loop?* Calibrate automation to financial, legal, and consumer-harm severity.
4. **Trust & Auditability:** *What evidence would a regulator or skeptical reviewer require to trust this system?*

> [!summary] Section 12.3 Summary
> Banking evolved from physical branches (1.0) through web (2.0) and mobile (3.0) to invisible embedded finance (4.0) powered by open APIs, BaaS sponsor banks, and cloud-native neobanks operating inside statutory perimeters. Across all twelve modules, durable financial AI rests on two invariant principles—interpretability with human-in-the-loop accountability, and hindsight-free validation—operationalized through a four-question practitioner framework.

Section 12.4 applies both the RegTech concepts of Section 12.1 and the enduring themes of Section 12.3 directly in code inside a realistic transaction-monitoring lab.

---

# 12.4 Experiential Learning: Catching What the Rules Miss — A Rule + ML Transaction-Monitoring System

The Week 12 lab (`Week12_ELC_Starter.ipynb`) models the financial-crime analytics dilemma at **Sahyadri Bank** (a synthetic Indian bank dataset denominated in Indian Rupees, where $\text{₹}1{,}00{,}000 = 1\text{ lakh}$ and $\text{₹}7{,}00{,}000 = 7\text{ lakh}$). The bank's legacy engine runs four deterministic rules (`R1`–`R4`), while compliance investigators have fixed capacity to review only **$5\%$ of customers per cycle**. Because legacy rules flag far more than $5\%$ of accounts with high false-positive noise, the **Chief Compliance Officer (CCO)** (the senior executive accountable to the board and regulators for AML/KYC compliance) poses four executive questions:

1. **Rule Efficacy:** How many alerts do legacy rules raise, how many are genuine, and which rules perform effectively?
2. **ML Ranking Value:** Can an ML model allocate the fixed $5\%$ investigator capacity more effectively?
3. **Rule Blind Spots & Selection Bias:** Which suspicious customers evade all rules, and can a model trained solely on past investigations detect them?
4. **Deployable Governance Design:** What hybrid rule-plus-ML queue architecture ensures every queued customer has auditable explanations?

## Lab Scenario, Dataset Schema, and Feature Engineering

### Data Files and Banking-Ledger Conventions

Three CSV tables span a $90$-day ($3$-month) observation window. On a **customer bank ledger**, conventions are strictly directional from the customer's balance perspective: a **`credit`** is an inflow *into* the account (cash deposit, salary, incoming wire increasing the balance), while a **`debit`** is an outflow *from* the account (withdrawal, bill payment, outgoing transfer decreasing the balance). Customers are grouped by **customer segment** (e.g., salaried individuals, small retail merchants, commercial traders) and carry a KYC **`declared_monthly_turnover`** (expected monthly incoming volume declared at onboarding), while transactions log **`counterparty_id`** (the external sender or recipient).

| File | Scale / Granularity | Key Fields & Meaning |
|---|---|---|
| `customers.csv` | $2{,}400$ customers (indexed by `customer_id`) | Customer segment and KYC `declared_monthly_turnover` |
| `transactions.csv` | $\approx 178{,}000$ transactions over $90$ days | `customer_id`, `txn_type` (e.g., `"cash_deposit"`), `direction` (`"credit"` / `"debit"`), `amount`, `counterparty_id`, `hour` (hours since start), and `day` $= \lfloor \text{hour} / 24 \rfloor$ |
| `labels.csv` | $2{,}400$ customers (complete retrospective senior-investigator audit) | Binary ground truth `confirmed_suspicious` ($y \in \{0,1\}$) and `case_type` for confirmed cases |

> [!note] Role of Complete Retrospective Labels
> In live banking production, confirmed outcomes exist *only* for alerted and investigated accounts (mirroring reject-inference censoring in Week 7). The lab supplies complete labels in `labels.csv` solely to benchmark an idealized **all-labels oracle** (Step 4) against a realistic **alerted-labels-only model** (Step 5) and quantify selection bias directly.

### Customer-Level Feature Engineering (`build_features`)

The provided helper `build_features(cust, txn)` aggregates $15$ customer-level behavioral features (`FEATURES`) over the $90$-day window:

| Feature Group | Feature Names | Definition / Mathematical Formulation |
|---|---|---|
| **Activity & Cash Volume** | `n_txn`, `total_credit`, `total_debit`, `n_cash_dep`, `max_cash_dep`, `cash_dep_total`, `max_credit`, `small_credit_count` | Transaction count, credit/debit totals, cash deposit count/max/sum, max single credit, count of credits $< \text{₹}50{,}000$ |
| **Structuring Band** | `n_band_dep` | Count of cash deposits with $\text{₹}55{,}000 \le \text{amount} < \text{₹}1{,}00{,}000$ |
| **Network Structure** | `distinct_senders`, `distinct_recipients`, `fan_ratio` | Unique credit/debit counterparties and $\text{fan\_ratio} = \frac{\text{distinct\_senders}}{\text{distinct\_recipients} + 1}$ |
| **KYC & Flow Ratios** | `credit_to_declared`, `cash_share_credit`, `retention` | $\text{credit\_to\_declared} = \frac{\text{total\_credit}}{3 \cdot \text{declared\_monthly\_turnover}}$; $\text{cash\_share\_credit} = \frac{\text{cash\_dep\_total}}{\text{total\_credit}}$; $\text{retention} = \text{clip}\!\left(\frac{\text{total\_credit} - \text{total\_debit}}{\text{total\_credit}}, -1, 1\right)$ |

Domain interpretation of the engineered ratios:

- **`n_band_dep`:** Probes placement **structuring/smurfing** in $[\text{₹}55{,}000,\; \text{₹}1{,}00{,}000)$ beneath a $\text{₹}1{,}00{,}000$ cash reporting trigger.
- **`fan_ratio`:** Adding $1$ prevents division by zero; high values indicate a **fan-in collection hub** (many senders funneling into one mule account consolidating to few controllers), whereas low values indicate normal consumer spending or fan-out disbursement.
- **`credit_to_declared`:** Normalizes $90$-day (`3`-month) actual credits against expected $90$-day KYC turnover ($3 \times \text{declared\_monthly\_turnover}$); values $\gg 1$ signal unexplained inflows.
- **`cash_share_credit`:** Measures fraction of inflows arriving as physical cash—normal for retail merchants, anomalous for salaried accounts or consulting shells.
- **`retention`:** Measures net inflow retained rather than spent/wired out, clipped to $[-1, 1]$ to bound spend-down of prior savings; values near $0$ signify a **pass-through/mule** layering pipe.

Because monetary and count features span multiple orders of magnitude across retail and commercial accounts, an $8$-feature subset `LOG_FEATURES` (`total_credit`, `total_debit`, `max_cash_dep`, `cash_dep_total`, `max_credit`, `credit_to_declared`, `small_credit_count`, `fan_ratio`) is transformed prior to `StandardScaler` **only for logistic regression**:

$$
x' = \ln(1 + x) \quad (\texttt{np.log1p})
$$

This prevents large commercial accounts from dominating linear log-odds weights. `HistGradientBoostingClassifier` runs on raw `FEATURES` because tree split thresholds are invariant to strictly monotonic feature transformations.

## Lab Workflow, Code Logic, and Analytical Insights

### Step 1: Exploratory Profiling of Customers and Suspicious Typologies

Load and join `customers.csv`, `transactions.csv`, and `labels.csv` by `customer_id`; tabulate customer counts by segment, transaction counts by `txn_type`, overall suspicious rate, and counts by `case_type`. Compute `F = build_features(cust, txn)` and compare class means across normal customers and each `case_type` for `credit_to_declared`, `n_band_dep`, `distinct_senders`, `retention`, `max_credit`, and `small_credit_count`.

**Analytical Focus (Question 1):** Identify which features separate each `case_type` from normal behavior, and determine which `case_type` appears least distinguishable on aggregate means.

### Step 2: Implementing and Auditing the Four Legacy Rules

Implement `rule_flags(txn, cust, band=(90000, 100000), band_n=5, big_cash=700000, turnover_mult=3, pt_min=200000, pt_n=3)` returning a binary $0/1$ DataFrame across four rules mapping directly to Section 12.1 typologies:

| Rule | Scenario Name | Trigger Condition (Default Parameters) | Helper / Implementation Pattern |
|---|---|---|---|
| **R1** | Large cash | Single cash deposit $\ge \text{₹}7{,}00{,}000$ | Customer max of `cash_deposit` $\ge \text{big\_cash}$ |
| **R2** | Structuring | $\ge 5$ cash deposits in $[\text{₹}90{,}000,\; \text{₹}99{,}999]$ within any sliding $7$-day ($168$-hour) window | Provided `peak_band_deposits(txn, lo, hi, window_hours=168)` $\ge \text{band\_n}$ |
| **R3** | Rapid pass-through | $\ge 3$ credits $\ge \text{₹}2{,}00{,}000$, each followed within $24$ hours by debits summing to $\ge 90\%$ of that credit | Provided `rapid_passthrough_count(txn, min_credit=200000, out_share=0.9, within_hours=24)` $\ge \text{pt\_n}$ |
| **R4** | Turnover deviation | Total credits in any fixed $30$-day block (days $0\text{--}29$, $30\text{--}59$, $60\text{--}89$) $> 3\times$ `declared_monthly_turnover` | Group credits by `customer_id` and `day // 30`; max block sum $> \text{turnover\_mult} \times \text{declared\_monthly\_turnover}$ |

Customer $i$ is alerted if $\text{alert}_i = \mathbb{I}(R1_i + R2_i + R3_i + R4_i \ge 1)$. Letting $\mathcal{A}$ be the set of alerted customers and $\mathcal{P}$ the set of confirmed suspicious customers ($y_i = 1$):

$$
\text{Precision} = \frac{|\mathcal{A} \cap \mathcal{P}|}{|\mathcal{A}|}, \qquad \text{Recall} = \frac{|\mathcal{A} \cap \mathcal{P}|}{|\mathcal{P}|}
$$

Here precision measures *investigator efficiency* (true cases per opened alert) while recall measures *regulatory coverage* (fraction of true launderers flagged). Evaluate total alerted customers, overall precision/recall, per-rule alert counts/TPs/precision, recall by `case_type`, and segment mix of false alerts.

**Analytical Focus (Question 2):** Distinguish high-signal rules from noisy ones, explain why legitimate customers in certain segments (e.g., cash-heavy merchants or businesses exceeding outdated KYC turnover declarations) trigger false alarms, and identify which suspicious typology the rules miss most severely.

### Step 3: Threshold Sensitivity Sweep

Holding `R1` and `R3` fixed, sweep `R2`'s lower band edge across $\{\text{₹}90{,}000,\; \text{₹}80{,}000,\; \text{₹}70{,}000,\; \text{₹}60{,}000,\; \text{₹}50{,}000\}$ and `R4`'s turnover multiple across $\{2, 3, 4, 6\}$, tabulating total alerts, precision, overall recall, and `structuring` recall.

**Analytical Focus (Question 3):** Determine whether any static threshold achieves $>80\%$ recall within the $5\%$ capacity cap, compare the false-alert cost of widening `R2` versus lowering `R4`, and assess the futility of static thresholds against adaptive structurers.

### Step 4: Capacity-Constrained ML Ranking (All-Labels Benchmark)

Split the $2{,}400$ customers $60/40$ (`train_test_split(..., test_size=0.4, random_state=42, stratify=y)`) with test-set investigator capacity $\text{CAP} = \lfloor 0.05 \times N_{\text{test}} \rfloor$. Using **all** training labels (an idealized oracle benchmark), fit two models on `FEATURES`:

1. **Gradient Boosted Trees:** `HistGradientBoostingClassifier(random_state=42, max_iter=150, learning_rate=0.08)` on raw features.
2. **Logistic Regression:** `np.log1p` on `LOG_FEATURES` $\to$ `StandardScaler` $\to$ `LogisticRegression(max_iter=5000, class_weight="balanced")`.

Evaluate on the test set using $\text{PR-AUC}$ (`average_precision_score`) and `capacity_metrics(scores, y, n)`, which orders customers via `rank_desc(scores)` (rounding to $8$ decimals with deterministic positional tie-breaking) and evaluates the top $n = \text{CAP}$ queued customers:

$$
\text{Found}@n = \sum_{i \in \text{Top}_n} y_i, \qquad \text{Recall}@n = \frac{\text{Found}@n}{\sum_{i=1}^{N_{\text{test}}} y_i}, \qquad \text{Precision}@n = \frac{\text{Found}@n}{n}
$$

To benchmark unranked legacy rules under the same capacity $\text{CAP}$, assume investigators sample alerted test customers in random order until capacity is exhausted. Given $\text{TP}_{\text{alerts}}$ truly suspicious alerted test customers out of $N_{\text{alerts}}$ total alerted test customers, expected true catches are:

$$
\mathbb{E}[\text{Found}_{\text{rules}}] = \text{TP}_{\text{alerts}} \times \min\!\left(1,\; \frac{\text{CAP}}{N_{\text{alerts}}}\right)
$$

When alert flooding drives $N_{\text{alerts}} > \text{CAP}$, the dilution factor $\text{CAP}/N_{\text{alerts}} < 1$ discards genuine alerted criminals due to unranked false-positive noise.

**Analytical Focus (Question 4):** Quantify ML ranking lift over unranked rules under identical capacity $\text{CAP}$, and measure the gap between gradient boosting and logistic regression.

### Step 5: Diagnosing Label (Selection) Bias Under Realistic Training Data

In production, ground-truth labels exist *only* for alerted and investigated customers. Retrain `HistGradientBoostingClassifier` (identical hyperparameters) using **only rule-alerted training customers**, score the full test set, partition suspicious test customers into *rule-alerted* vs. *never-alerted* subsets, and compare `case_type` capture against the Step 4 all-labels oracle.

> [!warning] Selection Bias Feedback Loop in AML
> Training exclusively on historically alerted customers restricts supervision to the feature subspace flagged by `R1`–`R4`. Consequently, **legacy rule blind spots become ML blind spots**, causing sharp recall collapse on unalerted typologies at test time.

**Analytical Focus (Question 5):** Explain mechanistically how alerted-only training degrades detection of unalerted typologies and identify which `case_type` suffers the sharpest drop.

### Step 6: Designing and Comparing Hybrid Review Queues

Using the realistic **alerted-labels gradient boosting model** (retaining Step 4's all-labels oracle solely as a non-deployable reference), compare five queue architectures under fixed test capacity $\text{CAP}$. Two operational concepts govern the hybrid design: **triage** (ranking rule alerts by risk score rather than random order) and **exploration** (reserving share $\alpha$ of capacity for top-scoring *unalerted* accounts to surface blind-spot typologies and collect unbiased labels for future retraining):

| Queue | Architecture | Capacity Allocation Policy |
|---|---|---|
| **A. Rules Only** | Legacy baseline | Sample rule-alerted customers in random order up to $\text{CAP}$ (expected hits from Step 4) |
| **B. Triage** | Rule-gated ML ranking | Inspect *only* rule-alerted customers, ordered highest model score first up to $\text{CAP}$ |
| **C. Triage + Exploration** | Hybrid queue | Reserve share $\alpha$ (base $\alpha = 20\%$) of $\text{CAP}$ for top-scoring *unalerted* customers; allocate $(1-\alpha)$ of $\text{CAP}$ to top-scoring *alerted* customers |
| **D. Model Only** | Pure ML replacement | Inspect global top $\text{CAP}$ customers by score, ignoring rule flags |
| **E. Reference Only** | Oracle upper bound (*not deployable*) | Top $\text{CAP}$ customers scored by Step 4's all-labels model |

Sweep Queue C's exploration share across $\alpha \in \{0\%, 10\%, 20\%, 30\%, 50\%\}$ and report hits, recall, precision, and `case_type` mix—strictly reporting the sensitivity table **without tuning $\alpha$ on the test set** (Theme 2).

**Analytical Focus (Question 6):** Evaluate what triage (Queue B) gains over random alert review and what it misses, weigh the discovery/retraining value of exploration (Queue C) against its short-term precision cost, and justify retaining deterministic rules alongside ML (auditability, statutory guardrails, protection against extrapolation).

### Step 7: Explainable Reason Codes, Out-of-Distribution Diagnostics, and CCO Recommendation

Regulators and investigators require transparent case-level explanations for queued flags (Theme 1). Fit `LogisticRegression(max_iter=5000, class_weight="balanced")` (`np.log1p` on `LOG_FEATURES`, `StandardScaler`) on the **alerted** training customers and compare test $\text{PR-AUC}$ and capacity metrics against alerted-labels gradient boosting.

Because logistic regression is additive in standardized log-odds space, letting $z_j$ be customer $i$'s standardized feature $j$ (computed using the alerted-training scaler) and $\beta_j$ its fitted coefficient, the **reason-code contribution** of feature $j$ is:

$$
c_j = \beta_j \, z_j
$$

Positive $c_j > 0$ increases estimated suspicion log-odds; negative $c_j < 0$ decreases it. Ranking features by descending $c_j$ provides auditable **reason codes** per queued customer. For the top $5$ customers in Queue C ($\alpha = 20\%$, logistic-scored) and the top $3$ exploration-slice customers, print:

1. Legacy rules (`R1`–`R4`) triggered.
2. Top three features with largest positive contributions $c_j = \beta_j z_j$.
3. The out-of-distribution (OOD) diagnostic:
   $$
   \text{largest\_abs\_z} = \max_{j} |z_j|
   $$

> [!warning] Extrapolation Risk on Exploration-Slice Customers
> Because the logistic model and `StandardScaler` are fitted strictly on *alerted* training accounts, unalerted exploration-slice accounts may exhibit large `largest_abs_z`, indicating extrapolation outside the training support where linear log-odds rankings and reason codes become unreliable.

**Analytical Focus (Question 7 & CCO Recommendation):** Quantify the accuracy loss of replacing alerted-labels gradient boosting with alerted-labels logistic regression, interpret `largest_abs_z` on exploration accounts, and evaluate whether the interpretability gain justifies the accuracy cost. Draft a **$150\text{--}250$ word executive recommendation** to the Chief Compliance Officer covering: deployment architecture and capacity split, quantified performance lift and confidence level, model blind spots, reason-code generation and accuracy–interpretability trade-off, and at least two honest limitations (small suspicious test-set count, synthetic data, criminal adaptation).

Three ungraded **Reflection Questions** conclude the lab: (1) identifying the hardest design decision and settling evidence, (2) designing a pre-deployment validation plan given only a few dozen suspicious test cases, and (3) anticipating and detecting **adversarial drift** when criminals adapt to top review features *(distinguishing active adversarial feature mutation from passive economic or seasonal data drift)*.

> [!summary] Section 12.4 Summary
> The Sahyadri Bank lab executes the end-to-end compliance workflow under a $5\%$ investigator capacity cap: implementing rules `R1`–`R4`, demonstrating static-threshold failure against structuring, benchmarking ML ranking via $\text{PR-AUC}$ and `capacity_metrics`, isolating alerted-only selection bias, constructing a triage-plus-exploration hybrid queue, and pairing logistic reason codes ($\beta_j z_j$) with OOD diagnostics ($\max_j |z_j|$).

Having completed the technical and regulatory stack across Weeks 1–12, Week 13 transitions from guided labs to independent scoping, data auditing, modeling, and executive defense in the capstone project.

---

# Skeleton Index

## 12.1 RegTech, AML, and KYC Monitoring

### Automating Compliance with RegTech
**[Definition and Drivers of RegTech]**
- Define RegTech, distinguish it from SupTech, and explain its institutional purpose relative to statutory rules, jurisdictions, and enforcement actions.
- State and explain the three structural drivers behind RegTech adoption.

**[Four Categories of RegTech Applications]**
- Enumerate the four major categories of RegTech applications, describe the compliance function each automates, and map each to earlier course ML/infrastructure modules.

**[Internal Business Case for RegTech]**
- Contrast revenue centers with cost centers to explain internal budget resistance to RegTech, and state the three quantifiable outcomes used to justify RegTech investments.

### AML and KYC Monitoring
**[AML and KYC Lifecycle]**
- Define money laundering and trace its three stages, explaining how structuring (smurfing), mule accounts, shell companies, rapid pass-through, and round-tripping operate within them.
- Define KYC (including due diligence, PEPs, and declared monthly turnover) and AML, explaining SAR/STR filings to a national FIU and anti-tipping-off laws.
- Trace the three-stage continuous lifecycle of perpetual KYC (pKYC).

**[Machine Learning in AML Transaction Monitoring]**
- Explain how velocity features, network-based features, supervised typology models, and unsupervised anomaly detection operate together in AML monitoring.

**[Operational Challenges Unique to AML]**
- Identify and analyze the three structural challenges that make AML monitoring harder than payment fraud detection (alert fatigue, long-horizon adversarial adaptation, cross-jurisdictional complexity).

**[Human-in-the-Loop Alert Prioritization and Precision–Recall]**
- Explain why banks pair deterministic rules with ML alert triage rather than replacing rules outright, and justify which side of the precision–recall trade-off AML systems favor.

**[Sanctions Screening]**
- Define sanctions screening (clarifying sanctions, counterparties, and watchlists), contrast it technically with behavioral AML monitoring, explain the NLP fuzzy-matching and transliteration challenges, and analyze the precision–recall tension of strict versus loose thresholds.

## 12.2 Open Banking, APIs, and Global Regulatory Frameworks

### Open Banking and the Role of APIs
**[Data-Control Shift and Technical Architecture]**
- Define open banking and explain how it shifts data control from closed bank silos to customers.
- Define banking screen scraping (contrasting it with public web scraping), compare it against secure APIs across authentication, scope, bank visibility, and revocability, and state the operational and security risks screen scraping introduced.

**[Ecosystem Benefits, Risks, and Safeguards]**
- Analyze open banking benefits for customers (real-time cash flows vs. credit bureau files), fintech challengers (banking license barriers), and incumbent banks.
- Explain the cybersecurity attack-surface risk of open banking and state the core safeguards (standardized security protocols, consent properties, and data minimization).

### PSD2 and Open Banking Regulation Globally
**[Comparative Global Regulatory Frameworks]**
- Explain why regulatory intervention drove open banking adoption over voluntary cooperation.
- Define the regulated roles (AISPs, PISPs) and authentication requirement (SCA) under EU PSD2.
- Compare the regulatory philosophies and mechanisms of EU PSD2, UK Open Banking, the US market-driven model, and India's Account Aggregator (AA) DPI model (FIPs, FIUs, data-blind AAs, and consent artifacts).
- Disambiguate the two distinct meanings of the acronym FIU across AML compliance and India's Account Aggregator framework.

**[Transition from Open Banking to Open Finance]**
- Define open finance, name the additional product categories beyond payment accounts it covers, and explain how it improves financial AI/ML modeling inputs.

## 12.3 Bank 4.0, Embedded Finance, and Course Synthesis

### Bank 4.0 and Embedded Finance
**[Evolution, Embedded Finance, and BaaS]**
- Distinguish retail finance from commercial finance, and contrast Bank 1.0 through Bank 4.0 across delivery channels and interaction paradigms.
- Define embedded finance, give two concrete examples, and explain how open banking APIs and Banking-as-a-Service (BaaS) sponsor-bank partnerships operate within the regulatory perimeter.

**[AI/ML Capabilities and Neobanks]**
- Map credit underwriting, fraud detection, generative AI advice, and compliance onto the latency and invisibility demands of Bank 4.0.
- Define neobanks, compare their cloud architecture and constraints (physical footprint, brand equity—disambiguating financial equity) against legacy-mainframe incumbents, and evaluate the ongoing role of human expertise in high-stakes decisions.

### Course Synthesis
**[Two Cross-Cutting Themes and Practitioner Framework]**
- Trace the cumulative six-part progression across Modules 1–12.
- State the two overarching cross-cutting themes uniting financial AI practice and illustrate each across multiple course modules (including backtest overfitting and hindsight leakage).
- State the four diagnostic questions comprising the enduring practitioner framework.

## 12.4 Experiential Learning: Catching What the Rules Miss — A Rule + ML Transaction-Monitoring System

### Lab Scenario, Dataset Schema, and Feature Engineering
**[Sahyadri Bank Context, Ledger Conventions, and Features]**
- Describe Sahyadri Bank's operational bottleneck, the CCO's role, the fixed capacity constraint, and the four executive questions structuring the lab.
- Distinguish banking-ledger `credit` from `debit`, summarize `customers.csv`, `transactions.csv`, and `labels.csv`, and explain why complete retrospective labels rarely exist in live banking.
- Define the engineered features in `build_features` (including `n_band_dep`, `fan_ratio`, `credit_to_declared`, `cash_share_credit`, and `retention`), and justify the `np.log1p` + `StandardScaler` preprocessing difference between logistic regression and gradient boosting.

### Lab Workflow, Code Logic, and Analytical Insights
**[Step 1 — Exploratory Profiling]**
- **Lab Task 1:** Load `customers.csv` ($2{,}400$ customers with KYC `declared_monthly_turnover`), `transactions.csv` ($\approx 178{,}000$ transactions over $90$ days), and `labels.csv` (`confirmed_suspicious`, `case_type`); join labels to customers indexed by `customer_id`; report customer counts by segment, transactions by type, suspicious rate, and counts by `case_type`. Build customer features via `build_features(cust, txn)` and compare feature means across normal customers and each `case_type` for `credit_to_declared`, `n_band_dep`, `distinct_senders`, `retention`, `max_credit`, and `small_credit_count`. Answer: *Which features separate which case types from normal customers? Which case type looks least different from normal behavior, and why might that matter later?*

**[Step 2 — Legacy Rules Implementation & Evaluation]**
- **Lab Task 2:** Implement `rule_flags(txn, cust, ...)` returning binary $0/1$ flags per customer for four rules:
  - `R1` (large cash): any single cash deposit $\ge \text{₹}7{,}00{,}000$.
  - `R2` (structuring): $\ge 5$ cash deposits in $[\text{₹}90{,}000,\; \text{₹}99{,}999]$ within any $7$-day ($168$-hour) window using `peak_band_deposits`.
  - `R3` (rapid pass-through): $\ge 3$ credits of $\ge \text{₹}2{,}00{,}000$, each followed within $24$ hours by debits totaling $\ge 90\%$ of the credit amount using `rapid_passthrough_count`.
  - `R4` (turnover): credits in any fixed $30$-day block (days $0\text{--}29$, $30\text{--}59$, $60\text{--}89$) exceeding $3\times$ declared monthly turnover.
  Evaluate total alerted customers, overall precision and recall, per-rule alerts/true positives/precision, recall by `case_type`, and segment mix of false alerts. Answer: *Which rules earn their keep and which are mostly noise? Which segments generate most of the false alerts, and why would legitimate customers in those segments look suspicious to a rule? Which type of suspicious customer do the rules miss most, and why?*

**[Step 3 — Threshold Sensitivity Sweep]**
- **Lab Task 3:** Holding `R1` and `R3` fixed, sweep `R2`'s lower band edge across $\{\text{₹}90\text{k}, \text{₹}80\text{k}, \text{₹}70\text{k}, \text{₹}60\text{k}, \text{₹}50\text{k}\}$ and `R4`'s turnover multiple across $\{2, 3, 4, 6\}$, tabulating alerts, precision, overall recall, and `structuring` recall for each setting. Answer: *Did any setting solve the problem? Compare what it cost (in extra alerts) to lower `R2`'s band with what it cost to loosen `R4`'s multiple, and what each bought in recall. What does the structuring result say about trying to out-guess people who design their behavior to sit just outside a rule? Could any setting get recall above $80\%$ inside investigators' capacity, and what would you actually change, if anything?*

**[Step 4 — Capacity-Constrained ML Ranking]**
- Derive precision and recall at fixed investigator capacity $n$, and derive the expected suspicious catches when unranked rule alerts are sampled in random order under capacity $\text{CAP}$, interpreting the dilution effect of alert flooding.
- **Lab Task 4:** Split customers $60/40$ into train/test (`test_size=0.4`, `random_state=42`, `stratify=y`) with test investigator capacity equal to $5\%$ of test customers. Train `HistGradientBoostingClassifier(random_state=42, max_iter=150, learning_rate=0.08)` on raw `FEATURES` and `LogisticRegression(max_iter=5000, class_weight="balanced")` on `log1p`-transformed `LOG_FEATURES` plus `StandardScaler`, using all training labels. Report test $\text{PR-AUC}$ and capacity metrics for both models alongside the expected result of reviewing default rule alerts in random order. Answer: *Compare the three approaches. How much better does a model rank customers than the rules at the same investigator capacity? By how much does gradient boosting differ from logistic regression here, and why might that gap matter later when you must explain every flag?*

**[Step 5 — Label / Selection Bias Diagnosis]**
- **Lab Task 5:** Retrain the Step 4 `HistGradientBoostingClassifier` using *only* the training customers alerted by the legacy rules, then score the full test set. Report $\text{PR-AUC}$ and capacity metrics; split suspicious test customers into rule-alerted vs. never-alerted subsets; and compare how many cases of each `case_type` the capacity-limited queue finds under the Step 4 model versus the alerted-labels model. Answer: *What happened when the model could only learn from investigated customers? Explain in your own words why the rules' blind spots become the model's blind spots, and identify which case type was hit hardest.*

**[Step 6 — Hybrid Review Queue Design]**
- **Lab Task 6:** Using the alerted-labels gradient boosting model under fixed test capacity $\text{CAP}$, build and compare five queues—(A) Rules only in random order, (B) Triage (alerted customers ranked by model score), (C) Triage plus exploration ($20\%$ of capacity reserved for top-scoring unalerted customers, rest to top-scoring alerted customers), (D) Model only (global top $\text{CAP}$ by score), and (E) Oracle reference (all-labels model from Step 4)—reporting hits, recall, precision, and `case_type` mix. Also tabulate Queue C across exploration shares of $0\%, 10\%, 20\%, 30\%, 50\%$ without tuning the share on the test set. Answer: *Rank the queues. What does triage gain over reviewing alerts at random, and what does it still miss? What does the exploration slice buy, and what does it cost? Why might a bank keep rules in place even when a model ranks customers better?*

**[Step 7 — Explainable Reason Codes, Governance, and Recommendation]**
- Derive the additive per-feature reason-code contribution formula for standardized logistic regression and explain the diagnostic role of `largest_abs_z` on out-of-distribution exploration-slice customers.
- **Lab Task 7:** Train `LogisticRegression(max_iter=5000, class_weight="balanced")` (with `log1p` on `LOG_FEATURES` and `StandardScaler`) on the alerted training customers and compare its test $\text{PR-AUC}$ and capacity metrics against the alerted-labels gradient boosting model. For the five highest-scoring customers in Queue C ($20\%$ exploration, scored with the logistic model) and the three highest-scoring exploration-slice customers, print the legacy rules fired, `largest_abs_z`, and the three features with the largest positive reason-code contributions. Answer: *Compare the logistic and boosting models trained on the same alerted customers—how large is the accuracy gap, and how much of Step 4's picture does it change? Evaluate what an unusually large `largest_abs_z` on an exploration-slice customer indicates about model trustworthiness on customers unlike its training population. Justify whether you would accept the accuracy trade-off in exchange for reason codes.*
- **Executive Recommendation Task:** Draft a $150\text{--}250$ word recommendation to the Chief Compliance Officer covering deployment architecture and capacity allocation, quantified improvement and confidence level, what the model cannot see, how reason codes are provided and the accuracy–interpretability trade-off, and at least two honest limitations (test-set sample size of suspicious cases, synthetic data generation, and criminal adaptation).
- **Lab Reflection Prompts:**
  - Identify which design decision in the lab was hardest and state what evidence settled it.
  - Design a pre-deployment validation plan for trusting this transaction-monitoring system on real bank customers given that the test set contains only a few dozen suspicious cases.
  - Analyze what would happen if criminals learn which top features trigger review (adversarial drift versus ordinary passive drift), and specify how you would detect that adversarial shift in production.
