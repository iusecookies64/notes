Over the past four weeks, we toured the structural landscape of modern financial services—from India's digital identity rails and Digital Public Infrastructure (Week 1) and enterprise cloud, big data, and blockchain systems (Week 2) to capital markets and asset servicing (Week 3) and investment management and insurance (Week 4). Across every one of those domains, a recurring theme emerged: AI systems—whether flagging settlement anomalies, pricing insurance policies, guiding robo-advisors, or blocking fraudulent card swipes—live or die on the financial data feeding them. Week 5 marks the crucial turning point of the course, bridging those four weeks of industry foundations into hands-on financial data science and machine learning modeling from Week 6 onward.

To build models that survive contact with real money and real regulators, we will follow the exact lifecycle of financial data across four connected stages. In **Section 5.1**, we map the three primary families of financial data—market, alternative, and transactional—and learn how to interrogate any new dataset before writing modeling code. In **Section 5.2**, we confront the messy reality of institutional records, turning ad-hoc data cleaning into systematic quality audits, enterprise data governance, and compliance with Indian regulatory mandates. In **Section 5.3**, we design resilient, auditable financial data pipelines and craft domain-informed features that strictly respect time causality. Finally, in **Section 5.4**, we put every one of these habits into practice inside our Experiential Learning Lab by diagnosing, cleaning, and engineering credit-risk features from a raw, uncurated legacy loan export.

# 5.1 Financial Data Sources: Market, Alternative, and Transactional Data

## Module Context: Why Data Foundations Matter

If you are coming into finance from a data science or computer science background, one practical reality tends to come as an immediate surprise: sourcing, auditing, cleaning, governing, and transforming raw financial data typically consumes far more of a practitioner's time and intellectual rigor than selecting or tuning the machine learning algorithm itself. Whether you are building a credit risk classifier, a real-time payment fraud detector, a financial forecasting engine, or a Generative AI workflow, your model can only ever be as trustworthy as the records flowing into it.

Building directly on the cloud infrastructure, big data scalability, and data lifecycle foundations from Module 2, every applied module from Module 6 onward assumes you can reliably execute five core competencies:

1. **Sourcing** appropriate internal and external financial data for the business question at hand.
2. **Assessing and improving data quality** systematically before touching any modeling library.
3. **Respecting regulatory and governance boundaries** around privacy, residency, consent, and auditability.
4. **Designing reliable, monitorable data pipelines** that move sensitive records safely from operational systems to analytics.
5. **Engineering meaningful, leakage-free features** grounded in genuine financial behavior.

Before we can clean or transform data, however, we need to understand where financial data actually comes from and how the economic nature of a data source dictates both its predictive power and its operational risks.

## Market Data

When most people—even outside finance—picture financial data, they immediately think of scrolling ticker tapes, candlestick stock charts, and multi-screen trading terminals. That traditional core is known as **market data**.

> [!abstract] Definition: Market Data
> **Market data** refers to structured, standardized records of prices, trading volumes, and quotes for traded financial securities.

Let us unpack every piece of that definition in plain financial terms. A **traded financial security** is a standardized, transferable financial contract—such as a company's equity share (stock), a government or corporate bond, or a derivative—that investors buy and sell in public markets. For each security, market data records three core quantities: **prices** (the actual rupee or dollar value at which trades execute—often summarized over intervals like a trading day or minute), **trading volume** (the total number of shares or contracts changing hands during that window, signaling how much conviction or liquidity sits behind a price move), and **quotes** (the live **bid** price—the highest price a buyer is currently willing to pay—and **ask** price—the lowest price a seller is currently willing to accept—before a trade even occurs).

Market data is typically sourced directly from regulated **securities exchanges**—centralized marketplaces such as India's **National Stock Exchange (NSE)** and **Bombay Stock Exchange (BSE)** that match buy and sell orders and broadcast official feeds—from specialized financial data vendors, or increasingly through financial APIs that expose these feeds programmatically for analytical pipelines. Alongside continuous trading feeds, **publicly listed companies** (firms whose shares trade publicly on exchanges like NSE and BSE) are legally required to publish **quarterly and annual financial records**—standardized accounting reports disclosing revenue, expenses, profits, debt, and cash flows every three and twelve months. These scheduled disclosures directly drive **price discovery**: the collective market mechanism by which thousands of buyers and sellers digest new financial information and bid a stock's price up or down until it reflects the market's updated consensus view of the company's worth. For instance, if a listed bank announces unexpectedly high quarterly loan losses, sell orders immediately outpace buy orders and the share price drops within seconds, dominating financial news commentary.

From a data engineering standpoint, market data is clean, well-structured, and remarkably standardized across providers, making it comparatively straightforward to ingest and parse. Yet that very accessibility creates a paradox that often catches data scientists from non-financial fields off guard. In standard machine learning tasks like image recognition, a clean public dataset stays useful forever. In competitive financial markets, precisely because traditional market data is universally available and simultaneously scrutinized by vast numbers of sophisticated trading desks, its standalone predictive value for any single participant erodes rapidly. Whenever an obvious statistical pattern appears in public price and volume series, competing participants act on it simultaneously, pushing prices immediately to their new equilibrium and eliminating the profit opportunity—a phenomenon finance practitioners call **signal decay** (or **alpha decay**).

> [!note] Overloaded Term: "Alpha" in Finance vs. Statistics/ML
> In statistics and machine learning, $\alpha$ typically denotes a significance threshold, a learning rate, or a regularization penalty. In investment finance, **alpha** means something completely different: the excess return an investment strategy earns *above* a fair market benchmark after accounting for risk. When a market signal becomes widely known and "traded away," its **alpha** decays toward zero.

## Alternative Data

If traditional market data is already picked clean by fast, efficient markets, where do analysts and investment funds turn to find genuine signals *before* they are fully reflected in stock prices? This quest leads directly to **alternative data**.

> [!abstract] Definition: Alternative Data
> **Alternative data** refers to non-traditional data sources—outside standard exchange feeds and official corporate financial statements—used to inform financial analysis and investment decisions.

Real-world examples actively deployed across institutional finance illustrate how creatively analysts proxy real-economy activity:
- **Satellite imagery:** Counting vehicles in retail store parking lots or measuring shadow lengths on oil storage tanks to estimate a company's quarterly sales volume or inventory levels *weeks before* the company officially publishes its quarterly earnings report.
- **Social media, online, and print media sentiment:** Applying natural language processing to news articles, investor forums, and public commentary surrounding listed companies to gauge shifting public perception or emerging reputational crises.
- **Aggregated web traffic patterns:** Tracking surges or slumps in consumer visits to e-commerce sites, airline booking portals, or software sign-up pages as an early proxy for revenue growth.
- **Aggregated credit card transaction panels:** Purchasing anonymized, aggregated spending feeds from card-data intermediaries to track real-time consumer spending across retail brands long before quarterly revenue numbers hit the exchanges.

Unlike neat exchange feeds, alternative data is frequently unstructured (images, raw text) or semi-structured (nested web logs, irregular panel extracts), demanding substantial preprocessing, cleaning, and signal extraction before it can enter an analytical model. Even after parsing, raw alternative signals—such as frenzied online stock chatter right after a corporate disclosure—are inherently noisy and prone to hype or manipulation, forcing practitioners to exercise extreme discipline before letting them steer capital or risk decisions.

### Why Alternative Data Has Surged in Importance

Using creative, non-traditional observations to evaluate a business is not a brand-new conceptual idea; investors have always walked store aisles or interviewed suppliers. What *has* transformed the industry over the past decade is the convergence of two structural forces:

1. **Diminishing Information Edge in Traditional Data:** Because standard exchange feeds and financial statements are now universally accessible and parsed within milliseconds by institutional systems, their capacity to confer a unique, exploitable edge has narrowed sharply. Analysts are pushed to look beyond standard feeds for real-world information the broader market has not yet absorbed.
2. **Accessible Cloud and Big Data Infrastructure:** Directly extending the cloud computing and big data foundations from Module 2, cheaper, elastic compute and scalable storage make it economically and technically viable to ingest, store, and process massive, messy alternative datasets—such as terabytes of daily satellite tiles or streaming web clickstreams—tasks that would have been prohibitively expensive even a decade ago. In a very tangible sense, alternative data represents one of the clearest manifestations of big data in finance applied directly to investment insight.

### Practical Risks of Working with Alternative Data

While alternative data can offer an early informational advantage, it brings operational, contractual, and legal hazards that rarely arise with standardized exchange feeds:

- **Variable Quality and Silent Drift:** Consistency and methodological stability vary dramatically across external vendors. For example, a satellite imagery provider might quietly upgrade its image-processing algorithm, swap satellite providers, or alter its geographic coverage area over time without clearly documenting the shift—silently distorting longitudinal models trained on that feed. Notice an important nuance with the overloaded term **drift**: in ML, we usually think of *data drift* as genuine changes in real-world user behavior, whereas with alternative data, vendor-induced *methodological drift* can shift the numbers purely because the measurement instrument changed underneath you.
- **Licensing and Usage Restrictions:** Not all alternative data is freely or legally usable for every analytical task. Commercial data vendors govern their feeds under strict licensing contracts specifying permitted use cases (for example, internal research vs. live trading vs. redistribution), and violating those terms exposes an institution to severe legal liability.
- **Privacy Concerns:** Alternative datasets derived from individual consumer behavior—such as card spending panels or mobile location traces—raise serious personal privacy and consent risks (and in public markets, carelessly sourced non-public vendor feeds can even raise insider-trading compliance red flags). For this reason, responsible educational labs and research environments deliberately rely on public, appropriately licensed datasets rather than sensitive commercial consumer panels.

## Source Due Diligence Checklist

Given how easily an enticing dataset can hide sampling gaps, stale refreshes, or legal traps, finance borrows the discipline of **due diligence**—a formal, documented pre-commitment audit routinely conducted before buying a company or approving a large loan—and applies it directly to data sourcing. Whenever you encounter a new dataset, whether purchased from an external alternative-data vendor, pulled from a market API, or handed to you as an internal spreadsheet by a colleague in another department, run this systematic four-point due diligence check before writing a single line of modeling code:

1. **Provenance:** Where did the data actually originate, and by what collection mechanism was it generated? Knowing whether an income figure came from a verified bank payroll credit versus a self-reported web form completely changes how much you can trust it.
2. **Timeliness:** How current is the dataset, and what is its update cadence? A dataset refreshed quarterly is fundamentally unsuitable for a workflow requiring daily or real-time signals, regardless of how rich its columns appear.
3. **Coverage:** Does the dataset genuinely span the exact target population, time horizon, and market segment required by your analytical question, or does it merely look relevant on the surface while measuring a different cohort underneath? For example, a credit card panel skewed toward affluent metro shoppers will badly misrepresent consumer demand in smaller semi-urban towns.
4. **Known Limitations:** Has the provider transparently documented known gaps, sampling biases, outage periods, or historical methodology changes?

> [!warning] Absence of Documentation Is Itself a Signal
> If a data provider—whether an external commercial vendor or an internal business team—supplies no documentation of known limitations, gaps, or historical methodology changes, treat that silence as a substantive red flag rather than an administrative formality to ignore. Every real-world financial dataset has quirks; missing documentation usually means nobody has audited them yet. Consistent application of this four-point checklist separates disciplined financial analysts from those misled by a dataset's surface appeal.

## Transactional Data

Market data and alternative data both look *outward* at exchanges, vendors, and external signals that must usually be purchased or licensed. Yet banks, payment networks, insurers, and lenders sit atop an enormous proprietary goldmine generated continuously by their own everyday operations: **transactional data**.

> [!abstract] Definition: Transactional Data
> **Transactional data** is granular, timestamped data generated directly as an unavoidable byproduct of financial activity itself—such as payments, fund transfers, loan repayments, card swipes, and exchange-level trade executions.

Unlike market or alternative feeds acquired from outside vendors, institutional transactional data is generated internally and owned outright by the financial institution simply by virtue of processing everyday customer activity.

Notably, specialized transactional records at the securities exchange level also carry powerful analytical signals for equity investors—especially in Indian capital markets:
- **Bulk deals and block deals:** A **bulk deal** is a large transaction executed on the normal exchange trading screen where the total shares bought or sold by a single client in a day exceed a statutory threshold (such as $0.5\%$ of the company's listed shares), disclosed publicly after market hours. A **block deal** is a single, high-value trade negotiated privately between two large parties (typically institutional funds) and executed through a dedicated exchange window so that a massive order does not violently disrupt regular screen prices. Both reveal where large institutional money is moving.
- **Promoter buying, buybacks, and promoter selling:** In Indian corporate governance, **company promoters** are not marketing staff—they are the founding individuals, families, or controlling corporate groups who hold major ownership stakes and direct long-term strategy. Because promoters possess complete internal visibility into a firm's balance-sheet health, upcoming project pipeline, and strategic roadmap, high-volume promoter share purchases—or **share buybacks**, where the company uses its own cash to repurchase its shares from the market—often signal insider confidence, whereas heavy promoter selling can raise caution flags among outside investors.
- **Promoter share pledging:** Promoters sometimes pledge their own shares in the company as **collateral** (a security deposit) to obtain personal or business loans from banks or lenders. Investors watch pledging closely because if the stock price declines sharply, lenders may invoke the collateral and force-sell those pledged shares on the open market, triggering a self-reinforcing price crash and signaling financial stress at the promoter level.

### Defining Characteristics of Transactional Data

Back inside a retail bank, payment processor, or lender, three defining attributes set institutional transactional data apart from other financial data families:

1. **High Volume and Velocity:** Generated continuously—often in real time across every business day—rather than arriving in neat scheduled batches, directly echoing the big data scalability challenges explored in Module 2.
2. **Structured Yet Highly Granular:** Recorded at the individual event level with exact timestamps (every swipe, transfer, or installment) rather than pre-aggregated monthly summaries. While this fine granularity powers rich behavioral modeling, raw tables balloon to massive sizes rapidly.
3. **High Sensitivity:** Almost always tied directly to **Personally Identifiable Information (PII)**—names, account numbers, tax IDs, phone numbers, locations—and confidential personal financial histories, mandating strict access controls, encryption, and statutory regulatory compliance.

### Primary Analytical Applications

Because transactional records capture what customers *actually do with their money* rather than what they claim on a survey, they form the operational backbone of the flagship financial ML applications we will build later in this course:

- **Fraud Detection (Module 8):** Spotting anomalous, potentially fraudulent transactions demands granular, real-time, timestamped trails. In production banking workflows, the instant a customer initiates a transaction and completes authentication—for example, via a **One-Time Password (OTP)** sent to their mobile phone—real-time APIs forward the user ID, transaction amount, latitude/longitude, device metadata, and contextual behavioral features into a binary fraud classifier. Suppose a customer who normally transacts from one city using two or three familiar devices suddenly initiates a high-value transfer at an odd hour from a brand-new device far away. The classifier flags elevated fraud probability and triggers a downstream automated voice-call agent to the customer's registered mobile number. The customer's binary verbal confirmation ($1$/Yes or $0$/No) is fed back into the decision loop to either block the payment as confirmed fraud or clear it and log the alert as a **false positive**—a critical operational metric in banking, since falsely blocking legitimate urgent payments frustrates customers and burdens call centers.
- **Credit Risk Modeling (Module 7):** A borrower's historical repayment track record is itself transactional data and remains one of the single strongest predictors of future **credit default risk**—the likelihood that a borrower will fail to meet scheduled loan payments. (Notice an **overloaded term**: in computer science, *default* simply means a fallback preset parameter; in finance, *default* means breaching a legally binding debt obligation, directly triggering financial loss for the lender.)
- **Customer Segmentation and Personalization:** Observed spending, saving, and repayment behavior enables institutions to group customers by real financial habits and tailor credit offers, wealth products, or proactive communications accordingly.

> [!note] Institutional Data vs. Safe Course Labs
> Real institutional transactional records are strictly confidential and never released into public educational environments. Consequently, applied finance labs rely on either genuinely public anonymized transactional datasets (such as anonymized credit card records released for research) or realistically engineered synthetic datasets. This allows practitioners to master the exact end-to-end analytical workflow—and even learn from mistakes safely—before transferring those techniques to live governed institutional data.

## Comparative Synthesis: Market, Alternative, and Transactional Data

Stepping back, the structural contrasts across these three data families explain why mature financial analytics rarely rely on a single category in isolation:

| Dimension | Market Data | Alternative Data | Transactional Data |
| :--- | :--- | :--- | :--- |
| **Origin & Ownership** | External (exchanges, vendors, financial APIs); licensed/purchased | External (commercial vendors, web, satellites, panels); licensed/purchased | Internal byproduct of core operations; owned outright by institution |
| **Data Structure** | Highly structured and standardized | Often unstructured or semi-structured | Structured, event-level, highly granular, precisely timestamped |
| **Velocity & Timeliness** | Real-time to periodic scheduled feeds | Periodic, delayed, or irregular refresh schedules | High volume and high velocity; continuous/near-real-time |
| **Scope & Coverage** | Broad market-wide view of traded securities | Broad external economic, sector, or consumer context | Deep visibility into own customers; blind to non-customers and wider market |
| **Processing Effort** | Comparatively low | High (heavy cleaning, parsing, noise filtering) | High scalability/engineering effort due to volume and granularity |
| **Key Governance Risks** | Licensing terms; rapid signal decay | Quality/methodology drift, licensing limits, consumer privacy | Severe PII and financial confidentiality sensitivity |

In practice, internal transactional data gives an institution deep, granular behavioral visibility into its own customers, yet leaves it blind to non-customers and broader macroeconomic shifts. Conversely, external market and alternative feeds supply the wider industry and economic context that internal logs cannot observe. The strongest analytical systems in finance deliberately combine internal transactional depth with external market or alternative breadth.

> [!summary] Section 5.1 Takeaways
> Financial data falls into three primary categories: structured, standardized **market data** (whose standalone alpha erodes quickly once widely observed), non-traditional **alternative data** (made feasible by cheaper cloud compute and offering early signals at the cost of heavy cleaning, licensing scrutiny, and privacy risk), and internally owned, granular, high-velocity **transactional data** (driving fraud detection, credit risk, and customer personalization, alongside exchange-level signals like bulk/block deals and promoter activity). Every source—internal or external—must pass a four-point due diligence audit covering provenance, timeliness, coverage, and known limitations.

Knowing *where* financial data comes from is only the first battle. Even when you have sourced the right market, alternative, or transactional records, real-world institutional extracts arrive riddled with missing fields, conflicting formats, duplicates, and legal constraints—which brings us directly to data quality and governance.

---

# 5.2 Data Quality Considerations and Data Governance Frameworks

## Data Quality in Financial Datasets

Having vast quantities of market, alternative, and transactional data yields zero business value if the underlying records are corrupt, incomplete, or inconsistent. Unlike curated academic benchmarks, financial datasets pass through a patchwork of legacy core servers, branch entry terminals, third-party payment switches, and manual underwriting desks—and wherever complex system integrations or human data entry occur, unintentional defects inevitably creep in.

### Four Common Data Quality Defects

Across banking, lending, and capital markets workflows, data quality problems repeatedly surface in four recognizable forms:

1. **Missing Values:** Incomplete fields caused by upstream system capture failures, customers skipping optional form fields, or branch operators leaving entries blank when supporting documents were unavailable at capture time.
2. **Duplicate Records:** Identical transactions or customer profiles appearing multiple times, frequently triggered by network timeouts and payment retries, flawed database merges across merged legacy systems, or two branch operators entering the same loan application independently.
3. **Inconsistent Formats:** The exact same real-world concept—such as calendar dates, currency amounts, or customer identifiers—encoded under conflicting conventions across upstream systems. Classic examples include a legacy loan portal storing dates as `DD-MM-YYYY` while a newer mobile onboarding service stores `YYYY-MM-DD` without metadata flagging the convention, or an operator typing a free-text note into a CSV/Excel column expected to hold a date.
4. **Outliers and Impossible Values:** Verifiably erroneous or physically implausible entries, such as a negative customer age, an age recorded as $0$, $>120$, or $1700$ (often a typo in a birth year), or a negative or wildly unrealistic transaction amount.

### Consequences of Poor Data Quality

Treating data quality as an optional administrative chore carries severe operational, financial, and regulatory penalties in finance.

> [!theorem] Garbage In, Garbage Out (GIGO) Principle
> Models trained on flawed, unverified input data produce unreliable predictions regardless of algorithmic sophistication. This principle holds universally across classical statistical models, machine learning classifiers, AutoML pipelines, and modern Generative AI systems.

In financial services specifically, poor data quality translates directly into flawed credit approvals or investment allocations, inaccurate **regulatory filings**—mandatory statutory reports submitted periodically to regulators like the RBI or SEBI, where errors trigger formal audits, fines, or business restrictions—and measurable monetary losses. Equally critical is the **asymmetric cost of late detection**: catching a swapped date format or duplicate record close to ingestion takes minutes to fix, whereas an error that silently propagates downstream into a credit scorecard, quarterly risk report, and customer pricing engine forces engineering and compliance teams to painstakingly trace, unwind, restate, and re-run every single downstream artifact individually.

### The Three Foundational Data Quality Checks

Before writing a single line of modeling code, disciplined financial data practitioners run three baseline checks as a non-negotiable upfront habit:

1. **Completeness Checks:** Quantify how much data is missing across each field and—crucially—diagnose whether missingness is random or **systematic and meaningful**. If a variable is disproportionately missing for one specific customer segment or acquisition channel, that missingness pattern is itself an informative business signal rather than ignorable noise.
2. **Consistency Checks:** Verify that all values adhere to expected formats, standardized category labels, valid domains, and plausible numeric bounds (for instance, a single unified calendar date format and legally/biologically plausible ages or positive loan principals).
3. **Uniqueness Checks:** Verify the absence of unintended duplicate rows or duplicated customer profiles. In retail banking, preventative uniqueness controls are ideally enforced *before* data ever enters the database—for example, guaranteeing one unique Customer ID per person by verifying unique government identifiers during onboarding, such as **Aadhaar** (India's 12-digit biometric-linked national resident identifier from Week 1) and **PAN (Permanent Account Number)** (India's mandatory 10-character alphanumeric tax ID required for bank accounts, investments, and loans). Validating both prevents a borrower from accidentally—or fraudulently—creating duplicate accounts under slightly varied spellings of their name.

Importantly, remediating defects uncovered by these checks is rarely a purely mechanical exercise. Deciding whether to drop corrupted rows, impute using a cohort median, fill with a constant, or encode missingness as an explicit indicator variable is a **domain-informed judgment call** that no generic one-size-fits-all cleaning script should blindly automate.

To see these three checks in action, consider two Indian retail finance scenarios where messy source exports threaten downstream predictive models. The first involves an **NBFC (Non-Banking Financial Company)**—a regulated Indian financial institution that extends loans, credit lines, and asset financing much like a commercial bank, but without a full banking license (so it cannot accept ordinary checking or savings demand deposits). The second involves a **mutual fund distributor** managing retail **Systematic Investment Plans (SIPs)**, automated wealth-building facilities in which investors commit to investing a fixed rupee amount at regular intervals (typically monthly). In India, distributors operate under the self-regulatory standards of **AMFI (Association of Mutual Funds in India)** and must pass the mandatory **NISM Series V-A** certification exam administered by the National Institute of Securities Markets. Because distributors earn recurring trail commissions only while investors stay invested, early **SIP discontinuation (churn)** directly hits revenue.

> [!example] Example: Diagnosing Data Quality in Loan Applications and SIP Investor Exports
> Consider two real-world financial data audits:
> 1. **NBFC Loan Application Dataset:** Before training a credit model, an analyst inspects raw loan applications and discovers that $15\%$ of `income` values are missing, concentrated almost entirely among self-employed applicants rather than salaried applicants. Additionally, a handful of records list customer age as $0$ or above $120$.
> 2. **Mutual Fund SIP Distributor Export:** A large mutual fund distributor (operating under AMFI regulations with NISM Series V-A certified distribution) wants to predict which retail investors will discontinue their Systematic Investment Plan (SIP) within $12$ months—a major business problem where roughly $40\%$–$50\%$ of new SIP investors drop out. Before modeling, the analyst audits the raw investor export.
>
> Explain how the three foundational checks diagnose these issues and why domain judgment is required to resolve them.

**Solution:**
In the **NBFC loan application dataset**, a **completeness check** immediately flags the $15\%$ overall missingness in `income`, and stratifying missingness by employment status reveals that the gap is systematic rather than random: salaried borrowers routinely submit standardized monthly payslips during underwriting, whereas self-employed borrowers (such as shopkeepers or freelancers) often have irregular cash flows and lack uniform salary documentation. Simply deleting rows with missing income would severely bias the model against self-employed borrowers, while replacing missing values with a global dataset average would flatten real risk differences between salaried and self-employed cohorts. Instead, the analyst applies domain judgment—combining segment-specific imputation with an explicit binary missingness indicator, or modeling employment status directly alongside income disclosure. Simultaneously, a **consistency check** traps the impossible ages ($0$ and $>120$) before they distort model weights or demographic risk bands.

In the **SIP investor export**, the analyst executes the exact same three-pillar audit before touching any churn classifier: a **uniqueness check** surfaces and removes duplicated investor rows that would otherwise double-count investor attrition; a **consistency check** catches and unifies two conflicting date formats embedded in the raw export; and a **completeness check** uncovers that investor income is missing disproportionately for one specific **onboarding channel** (for example, a quick mobile signup flow where the income field was left optional, unlike branch agent forms). Rather than mechanically applying global median imputation, row removal, or constant replacement, the analyst investigates the channel-specific root cause and documents a defensible remediation rule tailored to downstream $12$-month churn prediction. $\blacksquare$

## Data Governance Frameworks

Individual analysts running quality checks on ad-hoc spreadsheets can clean a single project, yet they cannot safeguard an entire bank or NBFC across hundreds of databases and models. Sustaining trust, security, and legal compliance at organizational scale requires **data governance**.

> [!abstract] Definition: Data Governance
> **Data governance** is the overarching framework of policies, defined roles, accountability structures, and formal processes that ensures data is managed responsibly, securely, and compliantly across an organization over its entire lifecycle.

### Data Governance vs. Data Management

Although practitioners frequently conflate these two phrases in casual meetings, they represent two distinct layers of institutional control:

| Dimension | Data Governance | Data Management |
| :--- | :--- | :--- |
| **Primary Role** | Sets the rules, policies, standards, and formal accountability | Executes those rules operationally in day-to-day technical practice |
| **Core Activities** | Defining access policies, assigning ownership, setting retention mandates, adjudicating consent and compliance questions | Running quality checks, enforcing access permissions, maintaining ETL pipelines, executing archival/deletion jobs |
| **Analogy** | Legislative and oversight layer | Operational and engineering execution layer |

### Four Core Components of a Governance Framework

A functioning financial data governance framework coordinates four interdependent pillars:

1. **Data Ownership:** Assigning explicit accountability to a named individual or business unit for every critical dataset. Clear ownership eliminates the classic organizational failure mode where data quality is "everyone's vague responsibility"—and therefore, in practice, nobody's.
2. **Access Controls:** Enforcing strict, condition-based permissions defining exactly who may view, query, or modify specific tables. Under **least-privilege** principles, a branch teller or marketing analyst neither needs nor should hold open access to every customer's complete card and loan transaction history.
3. **Data Lineage:** Recording an end-to-end map of where each data point originated, every cleaning or aggregation transformation applied across systems, and *which user ID or service ID* executed each modification at what timestamp. Directly tied to the data pipelines of Module 2 and mandatory quarterly regulatory audits, lineage in large-scale big data environments is routinely captured programmatically via dedicated metadata and lineage platforms such as **Apache Atlas**.
4. **Retention and Disposal Policies:** Specifying both the minimum period a financial record must be preserved for statutory audit trails and the maximum horizon after which personal data must be securely, irreversibly purged once its legitimate purpose expires. Hoarding customer financial records indefinitely by default violates both cybersecurity hygiene and modern privacy statutes.

### Layered Organizational Implementation and Model Governance

Well-governed financial institutions put these four pillars into action through a two-tier organizational structure:

- **Data Governance Committee (Policy Level):** A cross-functional oversight body uniting Legal, Compliance, IT, and Business Units to ratify corporate policies and adjudicate gray-area governance questions—for example, deciding whether repurposing historical payment records to train a brand-new cross-sell model is permissible under existing customer disclosures or legally requires collecting fresh consent.
- **Data Stewards (Operational Level):** Practitioners embedded directly inside individual business lines who enforce governance rules day-to-day on their domain's datasets—for instance, verifying that a team building a real-time fraud model strictly honors corporate access controls, masking rules, and data retention ceilings.

Crucially, modern financial governance no longer ends at database tables; it extends directly into **model governance** for AI and machine learning systems. Because a misbehaving pricing, lending, or fraud model can inflict immediate financial harm or discriminatory outcomes, institutions track formal model-governance checkpoints: who independently validated and signed off on a model before production launch, what data snapshot trained it, and how its live predictive performance is continuously monitored for degradation. At its core, a well-governed AI model is simply a well-governed use of well-governed data.

## Regulatory and Industry Governance Context in India

In consumer tech, data governance is often framed as engineering best practice; in financial services, it is a binding legal mandate backed by periodic supervisory inspections and steep financial penalties. Institutions operating in India navigate an active regulatory environment anchored by three major pillars.

### RBI Guidelines, Data Residency, and Production GenAI Safeguards

The **Reserve Bank of India (RBI)**—India's central bank and chief regulator of banks, payment networks, and NBFCs—issues binding directives covering **data localization** (mandating that specified categories of Indian payment and financial transaction data be physically stored on servers within India) and **third-party outsourcing** (requiring strict institutional oversight of cloud and software vendors, directly reinforcing the Module 2 **Shared Responsibility Model**: a bank may outsource cloud operations, but it can never outsource regulatory accountability).

Inside banking architecture, these mandates translate into strict **data residency**: confidential customer records collected by a bank must never leak outside the institution's controlled network perimeter. That single principle imposes immediate architectural guardrails whenever a bank deploys Large Language Models (LLMs) and Generative AI in production:

1. **Private Network Mounting:** A bank cannot transmit live customer records directly to an external public LLM endpoint (such as a standard consumer or public Azure GPT-4 subscription). Instead, the model instance must be privately mounted inside the bank's isolated network boundary so raw prompts never traverse uncontrolled external endpoints.
2. **RAG and Automated PII Masking:** When an internal employee submits a query, the application first retrieves authorized organization-specific policy or account context from an internal **Retrieval-Augmented Generation (RAG)** vector database, augments the prompt, and routes it through an automated **PII masking layer** that detects and redacts customer-identifying details (names, account numbers, tax IDs) before forwarding the sanitized prompt to the LLM.

### The Digital Personal Data Protection (DPDP) Act

India's **Digital Personal Data Protection (DPDP) Act** establishes overarching statutory rules governing how personal data is collected, consented to, processed, stored, and protected. Two statutory roles sit at the center of the Act: a **data fiduciary**—the organization (such as a bank or NBFC) that determines the purpose and means of processing personal data and bears legal compliance obligations (note that in law and finance, **fiduciary** denotes a heightened legal duty to handle another party's assets or personal data responsibly)—and a **consent manager**, a registered, interoperable digital intermediary enabling individuals to grant, track, manage, and revoke data-sharing permissions transparently.

Following post-enactment regulatory rollout milestones, India's phased DPDP implementation unfolds across three key dates:

- **November 2025:** DPDP rules published and the Data Protection Board formally established.
- **13 November 2026:** Consent managers permitted to begin registering with the Data Protection Board.
- **13 May 2027:** Core statutory compliance obligations on data fiduciaries take full effect.

### RBI's Unified Lending Interface (ULI)

For decades, lending in India suffered from severe data silos: one bank had no real-time visibility into loans or deposits a prospective borrower held across other banks, NBFCs, or regional institutions. To bridge this gap, the RBI launched the **Unified Lending Interface (ULI)**—a standardized, consent-based digital credit rail modeled conceptually on **UPI (Unified Payments Interface)** from Week 1—allowing registered banks and NBFCs to pull verified borrower data from multiple financial sources through one unified connection. By **27 February 2026**, $100$ lenders had already onboarded onto the ULI platform.

Understanding exactly what ULI adds to India's financial stack requires contrasting it against two pre-existing infrastructures:

- **Central KYC (CKYC):** A central registry where the first financial institution to verify a customer's **Know Your Customer (KYC)** identity and address proofs uploads those verified documents once, allowing subsequent institutions to fetch them instead of forcing the customer to repeat identity verification from scratch.
- **Credit Bureaus (e.g., CIBIL):** Regulated credit information agencies (such as CIBIL—Credit Information Bureau (India) Limited) that aggregate borrowers' existing credit lines, recent loan applications (credit inquiries), and monthly repayment track records. Bureaus track overdue payments in standardized **delinquency buckets**—$0$–$30$ days, $30$–$60$ days, and $60$–$90$ days past due—while loans overdue beyond $90$ days are formally classified as **Non-Performing Assets (NPAs)**. (Watch for an **overloaded term** here: in everyday life a loan feels like a *debt*, yet on a bank's balance sheet a loan it issued is an **asset** because the borrower's scheduled repayments generate income for the bank; once repayments stall beyond $90$ days, that asset stops "performing" and becomes an NPA!) Crucially, however, lenders typically report updates to credit bureaus on roughly a $30$-day cycle, leaving a dangerous blind window for rapid real-time lending events.
- **Unified Lending Interface (ULI):** A runtime, consent-driven lending-data rail connecting banks, NBFCs, and verified financial asset repositories at the exact moment of **underwriting** (the lender's formal assessment of whether to approve a loan and at what terms). Beyond closing the $30$-day blind window, ULI expands credit inclusion: consider a small-business borrower with modest documented salary income who nonetheless holds substantial **Fixed Deposits (FDs)**—term savings locked at a bank for a fixed duration earning guaranteed interest—inside local **cooperative banks** (member-owned regional banks whose records historically sat isolated from mainstream bureaus). Previously, a mainstream lender might reject that applicant due to thin bureau files; with consent-based cross-institution visibility over ULI, the lender sees the borrower's true financial cushion and underwrites far more fairly.

To see why closing that $30$-day blind window matters so urgently in live underwriting, trace what happens when a borrower abuses repayment-capacity limits. Lenders evaluate affordability by checking a borrower's **EMI (Equated Monthly Installment)**—the fixed monthly payment combining principal repayment and interest—against their verified income through the **Fixed Obligation to Income Ratio (FOIR)**, which caps the share of monthly income committed to recurring debt obligations so enough earnings remain for basic living costs. Once a lender formally approves a credit limit, the loan is **sanctioned**; when funds are actually transferred to the borrower, it is **disbursed**. If a borrower stacks multiple approvals simultaneously and borrows far more than their income can service, they become **over-leveraged**—another **overloaded term**, since *leverage* in finance means using borrowed capital relative to one's income or equity base. (Keep in mind India's standard banking currency units as well: $1\text{ lakh} = 10^5 = 100{,}000$ and $1\text{ crore} = 10^7 = 10{,}000{,}000$, so ₹$1.2\text{ crore}$ equals exactly three times ₹$40\text{ lakh}$.)

> [!example] Example: Simultaneous Loan-Stacking Fraud and Shared Accountability on ULI
> Suppose a borrower's verified income supports a maximum safe EMI obligation corresponding to a ₹$40\text{ lakh}$ loan (based on their Fixed Obligation to Income Ratio [FOIR]). Intending to bypass credit limits, the borrower works through an agent (and potentially colluding insiders) to apply simultaneously to three different NBFCs or automated-approval digital lenders before the standard $30$-day credit bureau refresh reflects the newly sanctioned loans. All three lenders independently approve ₹$40\text{ lakh}$, disbursing a combined ₹$1.2\text{ crore}$.
>
> 1. What financial risk does this scenario create, and how does ULI mitigate it?
> 2. Suppose SBI, HDFC, and ICICI all contribute borrower data over ULI, and a data error originates in SBI's record. Under RBI's governance stance on ULI, who bears accountability among the data provider (SBI), the platform (ULI), and the consuming lender?

**Solution:**
1. **Default Risk and ULI Mitigation:** This scheme—known in credit risk as **loan-stacking**—exploits the latency gap in traditional reporting. Because the borrower's genuine repayment capacity tops out at ₹$40\text{ lakh}$, borrowing ₹$1.2\text{ crore}$ triples their monthly debt service and pushes their FOIR far past sustainable income. After paying one or two EMIs, the borrower will almost certainly default, turning all three loans toward NPA status. Because credit bureaus typically refresh only every $30$ days, fast automated lenders evaluating the borrower on the same day or within the same billing cycle remain blind to concurrent approvals. By providing runtime, consent-based cross-lender queries across a single rail, ULI allows any participating lender at disbursement time to spot simultaneous sanctions or newly active obligations at peer institutions and halt an over-leveraged payout before the cash leaves the bank.
2. **Governance and Shared Accountability:** The RBI has explicitly clarified that ULI operates strictly as a data-sharing rail and **does not store customer data or customer consent**. Consequently, participating banks and NBFCs remain legally responsible for securing verifiable customer consent, governing downstream usage, and handling customer grievances. When a data defect originates in one contributor's feed (SBI), accountability follows a **shared responsibility model** in which each participant answers for the layer under its control:
   - **Data Provider (SBI):** Accountable for source accuracy, completeness, and timely remediation of the erroneous customer record.
   - **Platform (ULI):** Accountable for rail availability and reliable, secure, unaltered transmission of payloads between endpoints.
   - **Consuming Lender:** Accountable for executing downstream validation checks, verifying whether incoming external records align coherently with its underwriting decision, and maintaining appropriate human-in-the-loop oversight rather than blindly trusting third-party feeds. $\blacksquare$

> [!summary] Section 5.2 Takeaways
> Financial data quality depends on systematically catching missing values, duplicates, inconsistent formats, and impossible outliers through upfront **completeness, consistency, and uniqueness** audits—guided by domain judgment rather than blind automation. At institutional scale, **data governance** establishes ownership, least-privilege access controls, end-to-end lineage (e.g., Apache Atlas), and retention/disposal mandates through cross-functional committees and embedded data stewards, extending seamlessly into AI model governance. In India, RBI data localization and residency rules (requiring private network mounting and PII masking for production LLMs), the phased DPDP Act (2025–2027), and the consent-driven ULI rail make governance a binding, shared-accountability legal obligation.

With clean-data criteria defined and governance guardrails firmly in place, our next engineering challenge is operationalizing them at scale: how do we automate the safe movement of raw financial records into analytical tables, and how do we convert those cleaned tables into predictive features without accidentally peering into the future? That is the focus of Section 5.3.

---

# 5.3 Financial Data Pipelines and Feature Engineering Basics

## Designing a Financial Data Pipeline

Once data sources have been audited (Section 5.1) and data quality and governance standards have been established (Section 5.2), financial institutions need repeatable, automated engineering infrastructure to move raw records safely from operational systems into analytical and machine learning environments. That infrastructure is a **financial data pipeline**.

### The ETL Architecture

Building directly on the data pipeline and lifecycle concepts introduced in Module 2, the classic financial data pipeline follows three sequential stages abbreviated **ETL**:

1. **Extraction (E):** Pulling raw records out of heterogeneous upstream operational systems. In banking and lending, these typically include **core banking transaction logs** (the central master ledger tracking every customer deposit, withdrawal, transfer, and interest posting across branches and digital channels), **legacy loan origination exports** (historical application records pulled from older systems that handled **origination**—the end-to-end banking workflow of capturing an application, underwriting the borrower, and creating a new loan), or real-time market data feeds.
2. **Transformation (T):** Cleaning, standardizing, reshaping, and applying business logic to the raw extracted records. Crucially, the foundational data quality checks from Section 5.2—resolving missing values, deduplicating records, and enforcing consistent formats—execute inside this transformation layer.
3. **Loading (L):** Writing the refined, validated output into a target analytical database or data warehouse engineered for fast querying, regulatory reporting, and downstream model training.

### Architectural Evolution: ETL vs. ELT and Medallion Architecture

As scalable cloud data lakes became standard across banking and capital markets, financial engineering teams widely adopted a complementary architectural pattern: **ELT (Extract, Load, Transform)**. While you already know the mechanical difference between ETL and ELT from general data engineering, finance has a uniquely urgent reason for preferring ELT. In traditional ETL, filtering or collapsing columns *before* storage permanently discards granular raw attributes. If a bank regulator arrives two years later asking how a specific credit risk figure was calculated—or if a data science team later discovers a new fraud signal hidden in a raw field that an old script dropped—traditional ETL leaves you unable to replay history. In **ELT**, raw data is first extracted and landed intact inside a scalable data lake as an immutable historical record, and transformations run downstream inside the analytical engine.

Paired closely with cloud data lakes in modern financial institutions is the **Medallion Architecture**, which structures pipeline storage into three progressive quality tiers:

- **Bronze Layer:** Raw, unaltered ingested source data preserved untouched as the immutable historical system of record for audits and replayability.
- **Silver Layer:** Cleaned, deduplicated, schema-validated, and standardized datasets where Section 5.2's quality rules have been enforced.
- **Gold Layer:** Aggregated, feature-engineered, business-ready tables optimized directly for executive dashboards, statutory regulatory reports, and ML models.

### Finance-Specific Pipeline Design Requirements

While every data-intensive industry builds pipelines, financial pipelines operate under three sharply heightened design mandates:

1. **End-to-End Data Sensitivity:** Because pipelines carry PII and confidential account activity, security controls—encryption in transit and at rest, strict role-based access, and PII masking—must protect records at *every intermediate staging layer*, not merely inside the final warehouse.
2. **Auditability:** Financial institutions must be able to trace precisely and reproducibly how any reported metric, risk score, or model input was derived—linking every Gold-layer number back to exact Bronze-layer source records and every transformation script applied—to satisfy both internal risk audits and external regulatory inspections.
3. **Use-Case-Driven Timeliness:** Pipeline latency must match the economic horizon of the financial decision. Card and UPI fraud detection demands a **near-real-time** streaming pipeline capable of scoring and flagging suspicious transfers within seconds or minutes *before* funds settle irrevocably, whereas periodic portfolio trend analysis or monthly management reporting runs far more cost-effectively on scheduled **batch** pipelines executing nightly or weekly.

### Common Pipeline Failure Modes and Active Monitoring

Designing resilient financial pipelines requires anticipating the three failure modes that most frequently break production banking infrastructure:

1. **Upstream Schema Changes:** A source system adds columns or alters a field's format without notifying downstream analytics teams—for instance, a legacy export expected to deliver $10$ columns suddenly appends $5$ new fields and sends $15$ columns into a rigid loader expecting $10$. At best, the ingestion job crashes visibly and pages an engineer; at worst, silent column misalignment maps values into the wrong fields and produces subtly corrupted outputs with zero error alerts.
2. **Volume Spikes:** Seasonal surges—such as Indian festival shopping peaks noted in Module 2—or abrupt bouts of stock market volatility can overwhelm a pipeline sized only for average daily loads. Suppose an ingestion layer is provisioned to absorb $50\text{ million}$ records every $10$ minutes, and a festival sale pushes incoming volume to $80\text{ million}$ records. Much like a $10$-liter bucket overflowing under a wide-open tap, the overwhelmed pipeline experiences backpressure, queuing failures, dropped transactions, or uncaptured data loss.
3. **Silent Partial Failures:** Arguably the most hazardous failure mode in finance occurs when a pipeline successfully ingests *most*—say, $90\%$—of the expected records without throwing any visible exception. Imagine an overnight risk pipeline silently dropping records from one regional branch server: downstream risk dashboards and credit models continue to refresh on schedule and look superficially healthy while quietly making financial decisions on incomplete books.

> [!warning] Never "Build Once and Trust Forever"
> Because schema drift, volume surges, and silent partial failures can poison downstream risk reports and models without triggering an obvious crash, active reliability monitoring—automated row-count reconciliations against upstream ledgers, strict schema assertions, and data-freshness alerts—is a mandatory ongoing operational discipline in finance, never an optional post-launch afterthought.

## Feature Engineering Basics for Analytical Models

Clean, governed Silver-layer tables emerging from a reliable pipeline are essential, yet raw ledger columns alone rarely expose the behavioral patterns a predictive model needs to learn effectively. Turning clean records into high-signal model inputs is the craft of **feature engineering**—the step that populates the Gold layer.

> [!abstract] Definition: Feature Engineering
> **Feature engineering** is the process of transforming raw or cleaned data into structured numerical inputs (**features**) that represent domain-relevant signals more effectively for analytical and machine learning models.

A foundational lesson of applied financial machine learning is that **feature engineering very often exerts a larger impact on final model performance than the choice of machine learning algorithm itself**. Strong financial feature engineering requires blending two distinct strengths: solid technical data manipulation paired with genuine **financial domain knowledge**—understanding the economic and behavioral drivers behind creditworthiness, investor churn, or payment fraud rather than firing off blind, domain-agnostic transformations.

### Core Financial Feature Engineering Techniques

Across credit risk, fraud detection, and retail customer analytics, four core families of engineered features appear repeatedly:

1. **Aggregation Features:** Summarizing granular transaction logs across a defined historical lookback window—for example, computing a customer's average transaction size over the past $90$ days. Aggregations smooth out single-day noise into stable portraits of normal financial habits, making sudden deviations far easier for a classifier to spot.
2. **Recency and Frequency Features:** Capturing the timing cadence of financial behavior—such as days elapsed since a customer's most recent transaction (**recency**) or total transaction count within a recent rolling window (**frequency**). Both consistently rank among the strongest predictors in fraud and credit models: for instance, a flurry of tiny high-frequency card authorizations within minutes often signals automated stolen-card testing, whereas months of account dormancy followed by a large transfer raises account-takeover suspicion.
3. **Categorical Encoding:** Translating raw categorical business attributes—such as merchant category (e.g., groceries versus luxury jewelry), transaction channel (branch, ATM, mobile app, UPI), or borrower employment type—into numerical representations (such as binary flags or one-hot indicators) required by numerical ML algorithms.
4. **Advanced Time-Based Features (Trend and Seasonality):** Measuring how financial behavior evolves and repeats across the calendar. **Trend features** capture directional momentum—for example, whether a borrower's monthly discretionary spending or credit card utilization has been steadily climbing over the past three months, a classic early warning sign of cash-flow stress. **Seasonality features** capture predictable recurring bursts, such as elevated retail spending around major festivals or sharp transaction spikes right after monthly salary credit dates.

### Preventing Data Leakage

Because financial behavior unfolds irreversibly along a timeline, computing rolling aggregations, date differences, or borrower ratios exposes practitioners to one of the most destructive bugs in applied finance: **data leakage**.

> [!abstract] Definition: Data Leakage
> **Data leakage** occurs when a model's training features inadvertently incorporate information that would not genuinely have been available at the specific point in time $t$ when the prediction must be made.

In financial data engineering, preventing leakage means enforcing strict **point-in-time** discipline—reconstructing the exact state of the world as it was genuinely known on timestamp $t$, never retroactively using post-decision updates, future balances, or later-restated records. Formally, let $t$ denote the exact decision timestamp (for example, the date a loan application is underwritten or the millisecond a card swipe is authorized). Every engineered feature $x_j(t)$ used to predict an outcome $y$ must satisfy the strict point-in-time causality constraint:

$$
x_j(t) = f\!\left(\mathcal{I}_{\le t}\right)
$$

Let us translate every piece of this compact equation into concrete financial meaning:
- $t$ is the exact moment the business decision is made (e.g., loan approval time).
- $\mathcal{I}_{\le t}$ is the **information set** containing *only* the records, transactions, and balances genuinely generated, recorded, and observable on or before timestamp $t$.
- $f(\cdot)$ is the deterministic transformation or aggregation rule producing the $j$-th feature $x_j(t)$.

If $x_j(t)$ sneaks in even a tiny sliver of post-$t$ information (from $\mathcal{I}_{> t}$)—say, accidentally feeding a borrower's *average post-origination EMI delay* or *total interest eventually collected* into a model meant to predict loan default at application time—the causality constraint breaks. The model appears uncannily accurate during historical **backtesting** (simulating how a credit or trading model *would* have performed on past data), because it is quietly peeking at the answer sheet.

> [!warning] Why Data Leakage Is Deceptively Dangerous
> A model contaminated by data leakage typically posts impressively high validation scores during offline cross-validation and historical backtesting—lulling both data scientists and business stakeholders into false confidence—only to collapse silently in live production where that future information does not yet exist. Always audit every engineered variable—especially date differences, target-linked ratios, and rolling aggregations—against one ruthless test: *"Would this exact number have been known at decision time $t$?"*

## Bridging Forward to Machine Learning Foundations (Module 6 and Beyond)

Together, the five pillars built across Sections 5.1 through 5.3—disciplined data sourcing, systematic quality auditing, enterprise and regulatory governance, resilient pipelines, and leakage-free feature engineering—form the complete engineering bedrock for the rest of the course. Starting next week in Module 6, we place **supervised learning and classification** directly atop this bedrock and confront **imbalanced data** in finance: key target events like fraudulent payments or loan defaults represent a tiny fraction of millions of normal daily records, causing textbook overall accuracy to become severely misleading. Every applied domain from Module 7 onward—credit risk, fraud detection, forecasting, financial text mining, and Generative AI—relies continuously on the data discipline forged right here.

> [!summary] Section 5.3 Takeaways
> Financial pipelines follow **ETL** (or cloud-native **ELT** layered via the **Bronze/Silver/Gold Medallion Architecture** so immutable raw records survive for regulatory audits), constrained by heightened financial requirements for end-to-end sensitivity, strict auditability, and use-case-aligned timeliness (real-time vs. batch). Defending against **upstream schema changes, volume spikes, and silent partial failures** requires active monitoring. Downstream, **feature engineering** (aggregations, recency/frequency, categorical encoding, trend/seasonality) frequently matters more than algorithm selection—provided every feature strictly obeys point-in-time causality $x_j(t) = f(\mathcal{I}_{\le t})$ to eliminate **data leakage**.

Before stepping into supervised classification next week, however, we need to experience firsthand how messy raw financial records look in the wild. In Section 5.4, we apply every single audit, cleaning, and feature-engineering principle from this week to a real-world NBFC legacy loan origination dump.

---

# 5.4 Experiential Learning: Sourcing, Cleaning, and Engineering Features from Raw Loan Data

## Lab Scenario, Role, and Deliverables

In the Module 5 Experiential Learning Lab (`Week5_ELC_Starter.ipynb`), you step into the shoes of a **Data Analyst / Data Engineer** at a mid-sized **Non-Banking Financial Company (NBFC)**. Your institution is decommissioning its legacy loan origination system, and before the old servers are shut down, you receive a raw, uncurated system dump of historical loan applications (`loan_applications.csv`) paired with a column reference (`data_dictionary.md`) and a guided starter notebook.

Your mission is to turn this messy export into a clean, auditable, feature-enriched Silver/Gold-ready dataset prepared to feed a future **credit risk model** (which we build in Module 7). Mirroring real institutional practice, the lab deliberately gives you uncleaned records: discovering hidden defects, weighing remediation trade-offs with financial domain reasoning, and documenting every decision transparently *is* the core analytical exercise.

The lab requires two concrete deliverables:
1. A completed Jupyter notebook containing clean, reproducible data-audit, cleaning, and feature-engineering code alongside written analytical observations in Markdown cells.
2. A concise **$150$–$250$ word executive data quality summary** written for a manager, detailing every defect uncovered, how each was resolved, and any residual risks worth flagging prior to downstream credit modeling.

*(Note: During the Week 5 Live Review, the instructor also highlighted a complementary "Data Detective" practice scenario—auditing a mutual fund distributor's raw SIP investor export to predict $12$-month SIP discontinuation by applying the exact same uniqueness, dual-date-format consistency, and channel-stratified income completeness workflow.)*

## Dataset Schema and Known Quality Defects

From the starter notebook (`Week5_ELC_Starter.ipynb`), the raw legacy export `loan_applications.csv` records core applicant and loan attributes at the moment of origination, with intentional real-world defects planted across columns and rows. Each field captures a concrete underwriting dimension: `loan_amount` records the **principal**—the original rupee sum borrowed before interest charges accrue—which directly determines the lender's **credit exposure** (an **overloaded term** that in finance means the maximum monetary loss a lender faces if a borrower defaults, not media or physical exposure). Alongside exposure, `monthly_income` gauges repayment capacity while `employment_type` distinguishes **salaried** applicants (whose predictable monthly paychecks are verifiable via payslips and bank credits) from **self-employed** applicants (whose business or freelance cash flows fluctuate and often lack uniform salary slips). Together with the origination date and applicant age, the table below summarizes the full schema and the exact defects awaiting remediation:

| Column / Scope | Analytical Role | Embedded Quality Defect to Diagnose & Remediate |
| :--- | :--- | :--- |
| `monthly_income` | Applicant repayment capacity | Contains missing values that must be checked for systematic (non-random) missingness across `employment_type` |
| `employment_type` | Borrower income stability segment | Inconsistently recorded text variants that must be standardized into **exactly two** consistent categories |
| `application_date` | Origination timestamp | Contains **two conflicting date formats** requiring unified parsing into a proper `datetime` type |
| `customer_age` | Demographic risk attribute | Contains implausible/impossible numeric values (e.g., zero, underage, or unrealistically extreme ages) |
| `loan_amount` | Principal credit exposure | Contains **negative values** that violate domain validity |
| Row-level records | Observation uniqueness | Contains **exact duplicate rows** originating from the legacy dump |

## End-to-End Seven-Step Lab Workflow and Implementation Patterns

To move systematically from raw Bronze-style extract to clean, model-ready credit features, the starter notebook organizes the pipeline into seven structured stages echoing Sections 5.2 and 5.3.

### Step 1: Load and Initial Structural Inspection

Begin by loading `loan_applications.csv` with `pandas` and establishing baseline diagnostics before mutating any column:

```python
import pandas as pd
import numpy as np

df = pd.read_csv("loan_applications.csv")
print("Shape:", df.shape)
display(df.head())
print(df.dtypes)
display(df.describe(include="all"))
```

Inspecting `shape`, `dtypes`, and `describe()` immediately exposes object-typed date strings, numeric min/max anomalies (such as negative `loan_amount` principals or extreme `customer_age` entries), and non-null count shortfalls.

### Step 2: Initial Completeness Check

Next, quantify overall missingness across all columns and run a preliminary group-level diagnostic to test whether `monthly_income` is missing at random or systematically across `employment_type`:

```python
missing_summary = pd.DataFrame({
    "missing_count": df.isna().sum(),
    "missing_pct": (df.isna().mean() * 100).round(2),
})
display(missing_summary)

# Rough initial check before standardizing employment_type
df.groupby("employment_type", dropna=False)["monthly_income"].apply(lambda s: s.isna().mean())
```

Because `employment_type` still contains inconsistent raw text variants at this stage, this initial groupby only hints at the underlying pattern; we formally re-verify the exact stratified missingness rate in Step 5 once categories are standardized.

### Step 3: Consistency Check and Standardization

Step 3 executes four domain-validity transformations inside the pipeline's transformation layer:

1. **Standardize `employment_type` into Exactly Two Categories:** Inspect unique raw strings (`df["employment_type"].value_counts(dropna=False)`), normalize whitespace and casing (`.str.strip().str.lower()`), and map every spelling, hyphenation, or abbreviation variant cleanly into two canonical borrower segments (e.g., `"Salaried"` and `"Self-Employed"`).
2. **Parse Mixed `application_date` Formats:** Unify both conflicting origination date conventions into a single `datetime64` column—for example using `pd.to_datetime(df["application_date"], format="mixed", dayfirst=False)` (or parsing format A explicitly and filling `NaT` entries with format B via `combine_first`, confirming zero unexpected `NaT` coercions afterward).
3. **Identify and Handle Implausible `customer_age` Values:** Flag records outside legally and biologically plausible adult borrowing bounds (e.g., age $< 18$ or age $> 100$—under Indian contract law, minors below $18$ cannot enter legally binding loan agreements, while ages like $0$ or $> 100$ point to broken data capture). Depending on the volume affected, either nullify implausible entries to `NaN` (paired with documented imputation and an anomaly flag) or remove demonstrably corrupt records while logging the exact row count dropped.
4. **Identify and Handle Negative `loan_amount` Values:** Inspect every row where `loan_amount <= 0`. A negative loan principal violates basic lending reality—and **blindly flipping signs with `abs()` is a serious financial error**: in legacy banking and accounting exports, a negative figure frequently marks a loan **reversal**, a **cancelled disbursement**, a credit adjustment, or export corruption rather than a genuine loan missing a plus sign. Either drop these invalid rows or quarantine/nullify them with explicit written documentation for audit review.

### Step 4: Uniqueness Check

After standardizing formats and labels, identify and eliminate exact duplicate rows so the same application is never double-counted in portfolio risk statistics or accidentally split across both training and test folds later:

```python
dup_count = df.duplicated().sum()
print(f"Exact duplicate rows found: {dup_count}")
df = df.drop_duplicates().reset_index(drop=True)
```

### Step 5: Re-Check Completeness After Cleaning and Handle Missing Income

With `employment_type` standardized cleanly into two cohorts and exact duplicates purged, recompute the exact missingness rate of `monthly_income` stratified by `employment_type`:

```python
df.groupby("employment_type")["monthly_income"].agg(
    total="size",
    missing=lambda s: s.isna().sum(),
    missing_rate=lambda s: s.isna().mean()
)
```

Confirming that missing income clusters heavily inside one segment (such as self-employed borrowers) rules out two naive shortcuts: **listwise deletion** would selectively discard an entire strategic customer segment, while **global mean imputation** would ignore both the structural difference between salaried and self-employed earnings and the strong right-skew of personal income distributions (where a handful of ultra-high earners pull the arithmetic mean well above a typical borrower's salary). A disciplined credit-risk remediation pattern pairs two steps:
- Add a binary missingness indicator (`income_missing_flag = df["monthly_income"].isna().astype(int)`), preserving the real underwriting signal embedded in non-disclosed income; and
- Apply **group-specific median imputation** (filling missing `monthly_income` with the median income of the applicant's own standardized `employment_type`—remembering that inside a Module 7 supervised ML workflow, those cohort medians must be estimated strictly on the *training split* to prevent train/test statistical leakage).

### Step 6: Build a Leakage-Free Feature-Engineering Pipeline

Now translate the cleaned Silver-layer columns into at least **four** credit-risk-relevant features while strictly obeying point-in-time causality ($x_j(t) = f(\mathcal{I}_{\le t})$, using *only* facts genuinely known at `application_date`):

1. **Loan-to-Income Ratio (`loan_to_income_ratio`):** Quantifies the borrower's requested credit exposure relative to their annualized earnings:
   $$
   \text{LTI} = \frac{\text{loan\_amount}}{\text{monthly\_income} \times 12}
   $$
   Let us read this core underwriting ratio economically. The numerator (`loan_amount`) is the total requested loan principal, and the denominator (`monthly_income` $\times 12$) is the borrower's gross annual income. Thus, $\text{LTI}$ measures **how many full years of gross income** would be needed to repay the principal alone before even counting interest. When $\text{LTI}$ is low (say, $0.4$), the loan equals under five months of income and is generally comfortable to service; as $\text{LTI}$ climbs (say, to $3.5$ or $5.0$), repayment pressure escalates sharply relative to earnings, signaling heightened default risk—capturing the same debt-capacity intuition behind FOIR from Section 5.2.
2. **Income Bracket (`income_bracket`):** Discretizes `monthly_income` into business-meaningful affordability tiers (e.g., via `pd.cut` using fixed thresholds). Economically, debt stress is highly non-linear with respect to income: basic household living expenses consume a much steeper proportion of lower incomes, so explicit income brackets help linear and tree models distinguish affordability regimes across low-, middle-, and high-income cohorts.
3. **Application Date-Derived Feature (e.g., `app_month`, `app_quarter`, or `is_quarter_end`):** Extracts origination calendar seasonality directly from `application_date` (`df["application_date"].dt.month`, `.dt.quarter`, or `.dt.dayofweek`). In Indian retail lending, borrowing patterns shift noticeably around major festivals, fiscal year-end closing in March, and quarter-end branch sales pushes when loan origination targets peak. Crucially, these calendar features rely *solely* on `application_date` itself—avoiding subtle leakage traps like computing elapsed time relative to a future export date or referencing post-origination repayment status. (Notice why elapsed time since origination is especially treacherous in credit risk: lenders group loans by **vintage**—an **overloaded term** meaning the calendar cohort in which a loan was originated, much like wine vintages, rather than "retro"—and older vintages have mechanically lived through longer **default maturation windows**, giving them more elapsed months to miss payments and default than brand-new applications.)
4. **Encoded Categorical Feature (`is_self_employed` or one-hot encoded `employment_type`):** Converts standardized `employment_type` (and optionally `income_bracket`) into numerical $0$/$1$ indicators ready for supervised classification algorithms.

### Step 7: Executive Data Quality Summary ($150$–$250$ Words)

Finally, translate your technical audit into crisp managerial prose covering three essential elements: (i) the exact completeness, consistency, and uniqueness defects uncovered in the legacy export, (ii) the specific remediation decisions implemented and their business rationale, and (iii) residual caveats to flag ahead of Module 7 credit risk modeling—such as potential uncertainty from imputed self-employed incomes, checking with operations whether negative loan amounts represented cancelled applications, and remembering to refit group imputation medians exclusively on training folds once model training begins.

## Curated Lab Design Problems

Before closing out the week, test your mastery of systematic missingness and point-in-time leakage auditing on two concise lab design problems.

### Problem 5.1: Handling Systematic Missing Income

> [!abstract] Problem Statement
> After standardizing `employment_type` into two categories (`Salaried` and `Self-Employed`) and removing exact duplicates from `loan_applications.csv`, you observe that `monthly_income` is missing far more frequently among `Self-Employed` applicants than `Salaried` applicants. Evaluate three candidate remediation strategies—(a) dropping all rows with missing income, (b) imputing with the overall dataset mean, and (c) adding a binary missingness indicator alongside group-specific median imputation—and state the leakage precaution required when deploying strategy (c) in a train/test credit risk workflow.

**Solution:**
- **(a) Listwise deletion:** Invalidates population representativeness by disproportionately removing `Self-Employed` borrowers, inducing selection bias and degrading model generalization on self-employed applicants.
- **(b) Global mean imputation:** Conflates distinct income distributions across employment segments and is distorted by right-skewed high-income outliers; it also erases the distinction between observed and unreported income.
- **(c) Binary missingness indicator + group-specific median imputation:** Preserves all valid borrower records, uses a robust central tendency estimate tailored to each employment cohort, and retains the systematic non-disclosure pattern as an explicit feature `income_missing_flag` $\in \{0, 1\}$.
- **Leakage precaution:** In any downstream supervised learning pipeline, the group medians must be computed exclusively on the training set and applied unchanged to validation and test sets; computing medians across the full dataset prior to splitting leaks test-distribution statistics into training features. $\blacksquare$

### Problem 5.2: Auditing Date-Derived Features for Data Leakage

> [!abstract] Problem Statement
> Given `application_date` in `loan_applications.csv`, compare the point-in-time validity of two candidate engineered features for predicting loan default at origination time $t$:
> - Feature A: `app_month` $= \text{month}(\text{application\_date})$ and `app_quarter` $= \text{quarter}(\text{application\_date})$.
> - Feature B: `days_since_application` $= \max(\text{application\_date}) - \text{application\_date}$ computed across the entire historical export.

**Solution:**
- **Feature A (`app_month`, `app_quarter`):** Strictly valid and leakage-free. Both quantities are deterministic functions solely of `application_date` $= t$, hence measurable with respect to $\mathcal{I}_{\le t}$. They legitimately capture origination seasonality (e.g., festival or fiscal quarter-end credit surges).
- **Feature B (`days_since_application` using dataset maximum):** Introduces temporal data leakage and non-stationarity. The quantity $\max(\text{application\_date})$ depends on future applications arriving after time $t$, violating $x_j(t) = f(\mathcal{I}_{\le t})$. Moreover, older applications mechanically receive larger values than recent applications, which can spuriously correlate with observed default maturation windows in historical exports while collapsing to $0$ for every live application scored in production. $\blacksquare$

> [!summary] Section 5.4 Takeaways
> The Module 5 Experiential Learning Lab translates data quality, pipeline transformation, and feature engineering theory into a complete seven-step workflow on a raw NBFC loan origination export (`loan_applications.csv`). By sequentially executing structural inspection, completeness checks, consistency standardization (employment categories, dual date formats, implausible ages, negative loan principals), exact deduplication, cohort-stratified missing-income remediation, leakage-free credit feature engineering (LTI, income brackets, calendar seasonality, categorical encoding), and concise executive reporting, you establish the exact production-ready data foundation required for downstream modeling.

With clean, governed, leakage-free financial datasets now firmly in our hands, we are ready to put machine learning models on top of them: in **Week 6 (Supervised Learning, Model Evaluation, and Imbalanced Data in Finance)**, we train classification models on financial datasets like this one and confront why textbook ML accuracy breaks down dramatically on rare, high-cost financial events such as loan defaults and payment fraud.

---

# Skeleton Index

## 5.1 Financial Data Sources: Market, Alternative, and Transactional Data

### Module Context: Why Data Foundations Matter
- State the five core data competencies established in Module 5 that every subsequent applied module assumes.
- Compare the typical practitioner time and effort spent on foundational data work versus algorithm selection and tuning.

### Market Data
- Define **market data**, unpack its three core recorded quantities (prices, trading volumes, and bid/ask quotes) for traded financial securities, and list its primary external sources (including NSE and BSE).
- Explain **price discovery** in relation to quarterly and annual corporate financial disclosures and financial media commentary.
- Analyze the strategic trade-off created by market data's structure and accessibility, and contrast the investment meaning of **alpha** (and **alpha/signal decay**) against its statistical/ML meanings.

### Alternative Data
- Define **alternative data**, list four real-world examples actively used in finance, and contrast its structure, preprocessing burden, and noise profile against traditional market data.
- State the two structural forces driving the rising importance of alternative data in finance.
- Identify and evaluate three practical operational, contractual, and privacy risks when working with alternative data, distinguishing vendor-induced methodological **drift** from standard ML data drift.

### Source Due Diligence Checklist
- Define **due diligence** in financial data sourcing and state the four-point checklist applied to any new dataset.
- Explain why this checklist applies equally to internally generated datasets and externally purchased feeds, and interpret the significance of absent limitation documentation.

### Transactional Data
- Define **transactional data** and contrast its generation and ownership model against market and alternative data.
- Define and explain the market-signaling role of exchange-level transactional events: **bulk deals**, **block deals**, **company promoters**, **share buybacks**, and **promoter share pledging**.
- State the three defining characteristics of institutional transactional data.
- Explain how transactional data powers fraud detection (including real-time OTP authentication, API scoring, automated voice-call verification, and **false positives**), credit risk modeling (distinguishing financial **default** from CS defaults), and customer segmentation/personalization.
- Explain why educational finance labs rely on public anonymized or synthetic transactional datasets instead of live institutional records.

### Comparative Synthesis: Market, Alternative, and Transactional Data
- Compare market data, alternative data, and transactional data across origin/ownership, structure, velocity/timeliness, scope/coverage, processing effort, and key governance risks.
- Explain why combining internal transactional depth with external market or alternative breadth produces stronger financial models than relying on a single data family.

## 5.2 Data Quality Considerations and Data Governance Frameworks

### Data Quality in Financial Datasets
- Identify and illustrate the four common data quality defects encountered in financial datasets.
- State the **Garbage In, Garbage Out (GIGO)** principle and analyze its concrete credit/investment, **regulatory filing**, monetary, and late-detection cost consequences across classical ML, AutoML, and Generative AI.
- Define and contrast the three foundational data quality checks, explaining why missingness patterns must be tested for randomness versus systematic structure, how preventative uniqueness checks operate at retail banking onboarding (via **Aadhaar** and **PAN**), and why remediation requires domain-informed human judgment.
- Define **NBFC**, **SIP**, **AMFI**, and **NISM Series V-A**, and explain the commercial impact of early SIP discontinuation for mutual fund distributors.
- **Worked Example — Diagnosing Data Quality in Loan Applications and SIP Investor Exports:** Consider two real-world financial data audits: (1) an NBFC loan application dataset where an analyst discovers that $15\%$ of `income` values are missing—concentrated almost entirely among self-employed applicants rather than salaried applicants—and a handful of records list customer age as $0$ or above $120$; and (2) a mutual fund distributor's raw SIP investor export (operating under AMFI regulations with NISM Series V-A certified distribution) used to predict which retail investors will discontinue their SIP within $12$ months, where roughly $40\%$–$50\%$ of new SIP investors drop out. Explain how the three foundational checks diagnose these issues and why domain judgment is required to resolve them.

### Data Governance Frameworks
- Define **data governance** and contrast it explicitly with **data management**.
- State and describe the four core components of a financial data governance framework, including automated big-data lineage tracking (**Apache Atlas**) and the statutory-retention versus privacy-disposal balance.
- Explain the two-tier organizational implementation of data governance through a **Data Governance Committee** and embedded **Data Stewards**, and explain how data governance extends into **AI/ML model governance**.

### Regulatory and Industry Governance Context in India
- Explain why data governance in Indian finance is a binding regulatory mandate rather than voluntary best practice.
- Describe RBI guidelines on **data localization**, **data residency**, and third-party vendor outsourcing (including the Module 2 **Shared Responsibility Model**).
- Explain the two production architectural safeguards banks apply when deploying LLMs and Generative AI to enforce data residency and protect customer PII.
- Outline the statutory scope, key roles (**data fiduciary** and **consent manager**), and phased implementation milestones of India's **Digital Personal Data Protection (DPDP) Act**.
- Define the RBI's **Unified Lending Interface (ULI)** and contrast its function against **Central KYC (CKYC)** and **Credit Bureaus** (including delinquency buckets, **Non-Performing Assets [NPAs]**, why loans are **assets** on a bank's balance sheet, refresh-cycle latency, **Fixed Deposits**, **cooperative banks**, and **underwriting**).
- Define **EMI**, **FOIR**, **sanctioned** versus **disbursed**, **over-leveraged**, and **loan-stacking** in retail credit underwriting.
- **Worked Example — Simultaneous Loan-Stacking Fraud and Shared Accountability on ULI:** Suppose a borrower's verified income supports a maximum safe EMI obligation corresponding to a ₹$40\text{ lakh}$ loan (based on their Fixed Obligation to Income Ratio [FOIR]). Intending to bypass credit limits, the borrower works through an agent (and potentially colluding insiders) to apply simultaneously to three different NBFCs or automated-approval digital lenders before the standard $30$-day credit bureau refresh reflects the newly sanctioned loans. All three lenders independently approve ₹$40\text{ lakh}$, disbursing a combined ₹$1.2\text{ crore}$. (1) What financial risk does this scenario create, and how does ULI mitigate it? (2) Suppose SBI, HDFC, and ICICI all contribute borrower data over ULI, and a data error originates in SBI's record; under RBI's governance stance on ULI, who bears accountability among the data provider (SBI), the platform (ULI), and the consuming lender?

## 5.3 Financial Data Pipelines and Feature Engineering Basics

### Designing a Financial Data Pipeline
- Describe the three sequential stages of an **ETL** financial data pipeline (including **core banking** logs and **loan origination** exports) and specify where data quality checks execute.
- Compare **ETL** versus **ELT** from a financial auditability standpoint, and describe the three progressive layers of the **Medallion Architecture**.
- State and explain the three finance-specific pipeline design requirements, contrasting near-real-time versus batch latency choices across financial use cases.
- Identify and analyze the three common production failure modes of financial data pipelines and explain why active ongoing reliability monitoring is mandatory.

### Feature Engineering Basics for Analytical Models
- Define **feature engineering**, evaluate its relative impact compared to algorithm selection, and identify the two skillsets required to execute it effectively.
- Identify and describe four core financial feature engineering families (aggregations, recency/frequency, categorical encoding, trend/seasonality), explaining their domain intuition in fraud and credit modeling.
- Define **data leakage** and **point-in-time** discipline, state the formal causality condition for an engineered feature at decision time $t$, unpack every symbol in that condition, and analyze the effect of leakage on historical **backtesting** versus live production performance.

### Bridging Forward to Machine Learning Foundations (Module 6 and Beyond)
- Summarize how Module 5's five-pillar data foundation connects forward to Module 6 (supervised learning, classification, evaluation metrics, and rare-event class imbalance in finance) and subsequent applied modules.

## 5.4 Experiential Learning: Sourcing, Cleaning, and Engineering Features from Raw Loan Data

### Lab Scenario, Role, and Deliverables
- Describe the NBFC business scenario, analyst role, input files, complementary SIP "Data Detective" practice scenario, and two required deliverables of the Module 5 Experiential Learning Lab (`Week5_ELC_Starter.ipynb`).

### Dataset Schema and Known Quality Defects
- Define **principal** and **credit exposure** in retail lending, and list the five key columns and row-level scope audited in `loan_applications.csv` alongside each embedded quality defect.

### End-to-End Seven-Step Lab Workflow and Implementation Patterns
- Outline the complete seven-step workflow of the starter notebook, specifying structural inspection, completeness diagnostics, consistency standardization (including why blindly applying `abs()` to negative `loan_amount` entries is risky), exact deduplication, post-cleaning stratified missing-income remediation, four leakage-free credit-risk features (including the definition and economic interpretation of the **Loan-to-Income [LTI] ratio**, non-linear income affordability tiers, calendar seasonality, and loan **vintage** / **default maturation windows**), and the three required components of the executive data quality summary.

### Curated Lab Design Problems
- **Problem 5.1 (Handling Systematic Missing Income):** After standardizing `employment_type` into two categories (`Salaried` and `Self-Employed`) and removing exact duplicates from `loan_applications.csv`, you observe that `monthly_income` is missing far more frequently among `Self-Employed` applicants than `Salaried` applicants. Evaluate three candidate remediation strategies—(a) dropping all rows with missing income, (b) imputing with the overall dataset mean, and (c) adding a binary missingness indicator alongside group-specific median imputation—and state the leakage precaution required when deploying strategy (c) in a train/test credit risk workflow.
- **Problem 5.2 (Auditing Date-Derived Features for Data Leakage):** Given `application_date` in `loan_applications.csv`, compare the point-in-time validity of two candidate engineered features for predicting loan default at origination time $t$: Feature A (`app_month` $= \text{month}(\text{application\_date})$ and `app_quarter` $= \text{quarter}(\text{application\_date})$) versus Feature B (`days_since_application` $= \max(\text{application\_date}) - \text{application\_date}$ computed across the entire historical export).
