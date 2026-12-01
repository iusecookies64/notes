# 12.1 RegTech, AML, and KYC Monitoring

Across the earlier modules of this course, we focused primarily on building machine learning systems that predict financial risk, detect fraud, forecast markets, extract insight from text, or generate content. In this final module, we pivot to an equally vital pillar of modern financial technology: using AI and software infrastructure to make **regulatory compliance** itself more efficient, accurate, and scalable, before exploring how open banking and embedded finance are reshaping the architecture of banking as a whole.

## Automating Compliance with RegTech

Why has regulatory compliance become an engineering problem rather than purely a legal or administrative one? Modern financial institutions operate under a continuously expanding web of reporting obligations, transaction monitoring duties, sanctions checks, and evolving statutory rules across every jurisdiction in which they do business. Managing this workload purely through manual human review has become operationally impossible at institutional scale. Regulatory technology emerged directly as the industry's technology-driven response to that bottleneck.

> [!abstract] Definition: RegTech (Regulatory Technology)
> **RegTech** refers to the use of technology—including machine learning, automated workflows, text mining, and generative AI—specifically to help financial institutions fulfill their regulatory obligations more efficiently, more accurately, and more scalably than manual, human-driven processes can achieve.

Notice that RegTech is not a single software tool or isolated technical discipline. Rather, it is a broad category of technology-driven solutions united by a single institutional objective: making regulatory compliance genuinely more effective while meaningfully reducing its operational cost and manual burden.

### Why RegTech Has Become Essential

Three converging structural forces have moved RegTech from a nice-to-have efficiency tool to an indispensable core capability across financial services:

1. **Rising Regulatory Complexity Since 2008:** Following the 2008 global financial crisis, regulators worldwide enacted significantly more complex, numerous, and granular rules alongside far heavier reporting mandates.
2. **Explosion in Transaction Volumes:** Digital payment rails have scaled transaction volumes exponentially—much like the remarkable scale of India's UPI discussed in Module 2—making manual review of every transaction or account event practically impossible.
3. **Escalating Cost of Compliance Failures:** Regulatory penalties for compliance breakdowns—particularly anti-money laundering (AML) failures at major global banks—have reached enormous financial figures. These penalties give institutions an urgent, direct financial incentive to invest seriously in automated compliance capabilities.

### Four Major Categories of RegTech Applications

In practice, RegTech deployments cluster into four distinct operational domains, each mapping cleanly onto foundational AI and ML techniques built earlier in this course:

| RegTech Category | Core Compliance Function | Key Course ML / Tech Connection |
|---|---|---|
| **Transaction Monitoring** | Automatically flagging transactions and account behaviors indicative of money laundering or other financial crime | Module 8 fraud detection (stream anomaly detection, velocity features, and network-based features) |
| **Regulatory Reporting Automation** | Streamlining the compilation and regular submission of mandatory regulatory filings while cutting manual effort and human error | Module 10 text mining (document processing for filings) and Module 11 generative AI (drafting and reviewing filings and compliance docs) |
| **Identity Verification & KYC** | Automating customer identity checks and due diligence at onboarding | Module 1 digital identity frameworks (eKYC and VKYC) |
| **Regulatory Change Management** | Continuously tracking evolving statutory rules across all operating jurisdictions and flagging internal policies or workflows needing updates | Module 10 text mining and Module 11 generative AI (parsing regulatory updates and mapping internal policy impacts) |

Look closely at that third column: RegTech does not require an entirely separate mathematical toolkit. Instead, it takes the exact same machine learning foundations—velocity and graph features from fraud detection, document parsing from NLP, and drafting assistance from generative AI—and applies them deliberately within the constraints of the compliance domain.

### Building the Internal Business Case for RegTech

Unlike a new lending or wealth-management product, RegTech does not directly generate top-line revenue. Consequently, organizations often misclassify compliance technology as a purely defensive cost center, which makes securing executive sponsorship and budget difficult.

How do effective practitioners overcome this hurdle? The strongest internal business cases reframe RegTech as a measurable **efficiency and risk-reduction investment** by quantifying three tangible financial outcomes:

- **Manual review hours eliminated** through automation of repetitive reporting and alert triage.
- **False positive rates reduced**, freeing up substantial investigator capacity at institutional scale even from a modest percentage improvement—capacity that can be redirected toward genuinely high-risk cases.
- **Regulatory fines avoided** by catching compliance gaps before they escalate into enforcement actions.

## AML and KYC Monitoring

Among all RegTech domains, the single most widely deployed and mature application is **Anti-Money Laundering (AML)** and **Know Your Customer (KYC)** monitoring. Money laundering is the process by which criminals move illegally obtained funds through the legitimate financial system specifically to disguise their illicit origin and make them appear clean. Financial institutions are legally mandated to detect and report such activity, yet the sheer volume of legitimate transactions makes manual inspection of every transfer impossible.

> [!abstract] Definition: AML and KYC as a Continuous Compliance Lifecycle
> - **Know Your Customer (KYC):** The process of verifying a customer's true identity and establishing an understanding of their expected, legitimate financial behavior at the point of onboarding.
> - **Anti-Money Laundering (AML):** The legal and regulatory obligation requiring financial institutions to actively monitor ongoing financial activity for suspicious patterns potentially connected to money laundering or financial crime, and to report those findings to authorities.

Rather than functioning as separate one-off checklists, KYC and AML operate together as one continuous lifecycle:

1. **Verify at Onboarding (KYC):** Confirm who the customer is (connecting to eKYC and VKYC from Module 1).
2. **Establish a Behavioral Baseline (KYC):** Capture what normal, expected financial activity should reasonably look like for that specific customer (for example, declared income or monthly business turnover).
3. **Monitor Continuously for Deviation (AML):** Compare ongoing transaction streams against the customer's established baseline to surface anomalous behavior warranting formal investigation.

### Applying Machine Learning to AML Transaction Monitoring

If this architecture feels familiar, it should—AML transaction monitoring draws directly on the exact fraud detection methodology introduced in Module 8. In particular, production AML systems rely on three core modeling pillars:

- **Velocity Features:** Tracking unusual spikes in transaction frequency or monetary volume relative to a customer's own historical baseline or declared KYC profile.
- **Network-Based Features:** Analyzing relational structures across accounts. Money laundering frequently routes funds through deliberately engineered networks of connected accounts to obscure the true origin of funds—mirroring the exact structural footprint left by organized fraud rings.
- **Hybrid Supervised and Unsupervised Learning:** Supervised classifiers trained on historically confirmed money laundering cases excel at spotting known typologies, while unsupervised anomaly detection models complement them by surfacing genuinely novel laundering patterns that have never appeared in labeled training data.

### Challenges Specific to AML Beyond Standard Fraud Detection

Although AML shares much of its feature engineering and modeling DNA with payment fraud detection, three domain-specific realities make AML uniquely difficult in production:

> [!warning] Structural Pitfalls Unique to AML Monitoring
> 1. **Extreme False Positive Rates:** Industry benchmarks routinely report well over $90\%$ of automatically generated AML alerts turning out to be entirely legitimate customer activity once investigated. This creates an immense operational review burden.
> 2. **Long-Horizon Adversarial Adaptation:** Like fraudsters, money launderers continuously adapt their tactics to evade detection—but often over **much longer time horizons**. Schemes may unfold slowly over many months specifically to stay beneath short-term velocity thresholds.
> 3. **Cross-Jurisdictional Complexity:** Financial institutions operating internationally must coordinate compliance across multiple legal regimes, where statutory reporting obligations and legal definitions of suspicious thresholds vary significantly from one country to another.

### Human-in-the-Loop Alert Prioritization and the Precision–Recall Trade-Off

Given false positive rates exceeding $90\%$, full end-to-end automation of AML disposition decisions is neither reliable nor regulatorily acceptable. Instead, human investigators remain strictly central—exemplifying the **human-in-the-loop** principle that runs throughout this entire course.

In this collaborative workflow, the AI model's job is not to render the final legal judgment, but to **prioritize alerts**—ranking flagged customers by their likelihood of representing genuine financial crime so that investigators allocate their scarce review capacity to the highest-risk cases first, rather than processing alerts in an arbitrary order.

This operational reality connects directly back to the **precision–recall trade-off** introduced in Module 6 and applied to fraud in Module 8. Because letting a real money laundering operation slip through undetected triggers severe regulatory fines and reputational damage, AML monitoring systems deliberately tilt toward **higher recall** (catching as much genuine suspicious activity as reasonably possible), knowingly accepting lower precision and higher investigative overhead as the cost of avoiding catastrophic misses.

### Sanctions Screening

A closely related compliance function is **sanctions screening**, which checks customers and payment counterparties against government-maintained lists of sanctioned individuals, entities, and countries subject to legal restrictions.

Technically, sanctions screening is simpler than behavioral AML monitoring because it is fundamentally a **matching problem**—determining whether a customer or counterparty name matches or closely resembles an entry on a restricted list—rather than a complex behavioral modeling problem. However, it introduces a challenging linguistic problem directly connected to **Module 10 text processing**: accurate fuzzy name matching across different writing scripts, transliterations, and common misspellings.

> [!note] The Precision–Recall Tension in Sanctions Screening
> Even a seemingly straightforward name-matching engine obeys the exact same precision–recall trade-off as behavioral ML models:
> - A screening engine configured to be **too strict** in its compliance posture (triggering alerts on weak or distant name resemblances) buries analysts under overwhelming false positives (low precision).
> - A screening engine configured to be **too loose** (requiring overly exact matches) risks missing a genuine sanctioned party disguised by a transliteration variant or spelling typo (low recall).

> [!summary] Section 12.1 Summary
> RegTech leverages machine learning, text mining, and generative AI to scale regulatory compliance amid rising post-2008 rules, surging transaction volumes, and heavy non-compliance fines. Its core domains span transaction monitoring, regulatory reporting automation, KYC identity verification, and regulatory change management, justified internally through quantifiable efficiency and risk-reduction metrics. AML and KYC operate as a continuous baseline-and-monitor cycle built on Module 8's velocity, network, supervised, and unsupervised techniques, yet face $>90\%$ false positive rates, long-horizon adversarial evolution, and multi-jurisdictional rules—making human-in-the-loop alert prioritization and recall-focused design indispensable alongside NLP-driven sanctions screening.

---

# 12.2 Open Banking, APIs, and Global Regulatory Frameworks

Having examined how technology modernizes internal regulatory compliance, we now turn to an equally transformative structural shift in financial services: **open banking**. For most of modern banking history, a bank treated a customer's financial history—balances, transactions, and spending behavior—as proprietary property locked inside closed internal systems accessible only to that single bank. Open banking overturns that arrangement by transferring meaningful control over financial data from the institution to the customer.

## Open Banking and the Role of APIs

> [!abstract] Definition: Open Banking
> **Open banking** is the structured practice of banks securely sharing customer financial data (such as account balances, transaction histories, and spending patterns) and specific banking functionalities with authorized third-party providers, strictly under the customer's explicit consent.

Under this paradigm, a customer can authorize a specialized budgeting app—or a competing lender evaluating a loan request—to securely access specific portions of their financial history held at their primary bank. The strategic shift is profound: data control moves from exclusive institutional ownership to direct customer agency, fundamentally reshaping who is able to build and distribute financial products.

### Technical Architecture: Secure APIs vs. Legacy Screen Scraping

How does open banking work under the hood? Technically, it relies on **Application Programming Interfaces (APIs)**—standardized, secure software interfaces that allow two separate systems (a bank's core platform and an authorized third-party application) to communicate directly over well-defined channels. When a customer grants consent, the authorized third-party app requests only the permitted data via the bank's published API, and the bank returns strictly that scoped payload.

To appreciate why standardized APIs mattered so deeply, it helps to examine the risky workaround they replaced: **screen scraping**.

| Dimension | Legacy Screen Scraping | Open Banking Secure APIs |
|---|---|---|
| **Authentication Mechanism** | Customer hands over actual bank login username and password to the third-party app | Tokenized, authorized delegation via bank-managed authentication; credentials are never shared |
| **Access Scope & Control** | Broad, all-or-nothing access equivalent to the customer logging into web banking | Granular, scoped access restricted strictly to consented data or functions |
| **Bank Visibility** | Bank cannot distinguish third-party automated logins from genuine customer logins | Bank explicitly authenticates the authorized third-party provider and logs consented API calls |
| **Revocability** | Customer must change their banking password to cut off access | Customer can view active permissions and revoke a specific provider's access cleanly at any time |

> [!warning] Why Screen Scraping Was Unsustainable
> Before open banking regulations matured, screen scraping functioned in a narrow technical sense—an app logged into the bank's web portal on the user's behalf and scraped HTML data. Yet it introduced severe security risks: the third party possessed the customer's real banking credentials, and the bank had no reliable way to tell whether a given login session belonged to the customer or an automated third-party script.

### Ecosystem Benefits Across Market Participants

Opening bank data through standardized APIs generates distinct value across all three tiers of the financial ecosystem:

- **Customers** gain greater choice, tailored services, and better access to credit. For example, a competing lender can assess an applicant's actual, real-time cash flows across multiple accounts and institutions rather than relying solely on a backward-looking traditional credit bureau file—directly supplying the kind of **alternative data** highlighted in Module 7 credit risk modeling.
- **Newer Fintech Challengers** can launch innovative financial products directly on top of established banks' open APIs without first incurring the massive capital and regulatory cost of obtaining a full banking license.
- **Incumbent Traditional Banks** also benefit: rather than being confined exclusively to their own internal customer data, they can build new data-driven products incorporating open banking data from external institutions.

### Security Risks and Consent Safeguards

Opening data channels inevitably introduces new risks. Even when every connection requires explicit customer consent, expanding the number of authorized third-party applications widens the overall **security attack surface**. A cybersecurity vulnerability at any single authorized third party can expose sensitive customer financial data originating from a bank whose own internal security remains completely intact.

To contain this risk, open banking frameworks embed two core consumer protection principles directly into their technical and legal architecture:

1. **Standardized Security Protocols:** Strict authentication, authorization, and encryption standards governing third-party onboarding and API communication.
2. **Explicit, Granular, Time-Limited, and Revocable Consent:** Consent is never a permanent, all-or-nothing blank check. For instance, a customer might authorize a budgeting application to read transaction history for exactly $90$ days without granting any permission to initiate payments. Customers must be able to inspect who holds active access and revoke it easily at any time. This operationalizes the broader regulatory principle of **data minimization**: a third party should receive only the exact data necessary for its stated purpose, and only for as long as it needs it.

## PSD2 and Open Banking Regulation Around the World

Open banking did not materialize purely through spontaneous voluntary market cooperation. In most leading jurisdictions, deliberate regulatory intervention was required to compel incumbent banks to open their proprietary data silos. Yet different regions adopted distinctly different regulatory philosophies, producing markedly different market structures and adoption speeds.

### Comparative Global Regulatory Frameworks

| Region / Framework | Regulatory Philosophy | Key Characteristics & Mechanism |
|---|---|---|
| **European Union — PSD2** (*Second Payment Services Directive*, effective 2018) | **Mandatory and prescriptive** | Widely credited as the single largest global catalyst for open banking. Legally required EU banks to expose secure API access to customer account data for authorized third parties upon explicit customer consent, enforcing detailed technical standards and compliance timelines far faster than voluntary adoption would achieve. |
| **United Kingdom — Open Banking** | **Mandatory (targeted)** | Developed independently outside the EU as a closely related mandatory framework applying specifically to the UK's largest incumbent banks. |
| **United States** | **Market-driven and voluntary** | Historically developed organically through voluntary industry standards and bilateral commercial agreements between individual institutions, rather than a single unified nationwide regulatory mandate. |
| **India — Account Aggregator (AA) Framework** | **Digital Public Infrastructure (DPI) intermediary model** | Connects directly to Module 1's DPI theme. Introduces licensed, regulated intermediary entities (Account Aggregators) that securely manage customer consent and orchestrate standardized data flows across financial institutions and third-party apps—eliminating the need for every bank to build separate bilateral APIs with every third party. |

Notice the architectural elegance of India's **Account Aggregator** model. Just as UPI created shared, standardized public payment rails so every bank did not have to build separate one-to-one payment links with every other bank, the Account Aggregator framework applies that exact same Digital Public Infrastructure philosophy to consented financial data sharing.

### Beyond Payment Accounts: The Shift to Open Finance

Open banking initially focused narrowly on everyday payment accounts. Globally, regulators and ecosystems are now extending these same consented API principles into **open finance**—broadening standardized data sharing across a much wider spectrum of financial products, including:

- **Insurance policies**
- **Investments and wealth portfolios**
- **Pensions and retirement accounts**
- **Mortgages and broader lending products**

> [!note] How Open Finance Directly Supercharges Financial AI/ML
> Every machine learning model built across this course—credit risk scorecards (Module 7), fraud detection engines (Module 8), and forecasting systems (Module 9)—is fundamentally bounded by the richness and completeness of its input data. As open banking expands into open finance, legitimate, consented access to holistic cross-product customer profiles dramatically enriches model features and elevates real-world predictive power.

> [!summary] Section 12.2 Summary
> Open banking transfers control of financial data from closed bank silos to customers via explicit consent, technically powered by standardized secure APIs that eliminate the credential-sharing hazards of legacy screen scraping. While widening access expands the security attack surface—mitigated through strict security standards, data minimization, and granular, time-limited, revocable consent—it unlocks major innovation for consumers, fintechs, and incumbents alike. Globally, adoption reflects contrasting regulatory philosophies: mandatory prescriptive rules in Europe (PSD2) and the UK, voluntary market-driven bilateralism in the US, and India's DPI-based Account Aggregator intermediary model—all converging toward broader open finance that directly enriches AI/ML modeling inputs.

---

# 12.3 Bank 4.0, Embedded Finance, and Course Synthesis

With RegTech, AML monitoring, and open banking APIs in place, we can now zoom out to see the broader structural transformation reshaping retail and commercial finance—commonly framed as **Bank 4.0**—and synthesize the unifying engineering and practitioner principles that bind all twelve modules of this course together.

## Bank 4.0 and Embedded Finance

Think about how banking has transformed across just a couple of generations: from standing in line at a physical branch teller window to completing financial transactions inside apps that do not even look like banks. That transformation unfolded across four recognizable evolutionary stages:

| Stage | Primary Delivery Channel | Core Experience & Paradigm |
|---|---|---|
| **Bank 1.0** | Physical branches | Traditional, purely branch-based banking; every interaction required visiting a physical branch location. |
| **Bank 2.0** | Online web portals | Internet banking allowed balance checks and basic transactions through a browser, though largely replicating the underlying branch workflow on a screen. |
| **Bank 3.0** | Mobile-first smartphone apps | Dedicated mobile banking apps became the customer's primary day-to-day interface with their bank. |
| **Bank 4.0** | Embedded & invisible digital contexts | Banking ceases to be a destination you visit and becomes a seamless, invisible capability woven directly into everyday digital experiences—eliminating the need to open a separate banking app for routine financial actions. |

### What Is Embedded Finance?

> [!abstract] Definition: Embedded Finance
> **Embedded finance** is the integration of financial services—such as payments, instant payouts, lending, or advice—directly inside a non-financial company's own product or digital platform, allowing customers to access financial capabilities at the point of need without separately visiting a bank or standalone financial app.

Two everyday examples illustrate embedded finance in action:

1. **Instant Driver Payouts:** A ride-hailing platform enabling drivers to access their daily earnings instantaneously inside the driver app.
2. **Checkout Financing:** An e-commerce platform offering buy-now-pay-later (BNPL) credit directly during checkout without redirecting the shopper to apply separately at a traditional bank.

Notice the direct structural link to Section 12.2: embedded finance operates at scale **specifically because open banking APIs exist**. APIs let non-financial platforms securely invoke underlying banking infrastructure, payment rails, and consented data without having to obtain a full banking license themselves.

### Where Course AI/ML Techniques Power Bank 4.0

Every technical capability built across this course plugs directly into the operational backbone of Bank 4.0:

- **Real-Time Embedded Credit Scoring (Modules 7 & 8):** Instant point-of-purchase lending requires the credit risk scorecards developed in Module 7 to execute under the millisecond real-time latency constraints emphasized for fraud scoring in Module 8—replacing multi-day manual underwriting cycles.
- **Continuous Background Fraud Detection (Module 8):** Embedded financial interactions require silent, real-time fraud scoring running invisibly behind every checkout or instant payout.
- **Personalized Embedded Advice (Module 11):** Generative AI powers context-aware, personalized financial guidance directly within everyday digital interfaces.
- **Invisible, High-Speed Compliance (Module 12):** Embedding finance inside consumer platforms does *not* reduce legal or regulatory obligations one bit—it demands that KYC, sanctions screening, and AML compliance execute dramatically faster and more invisibly in the background.

### Neobanks and the Balanced Human–AI Future

**Neobanks**—digital-only banks operating without any physical branch network—represent Bank 4.0 principles taken to their logical conclusion. Built from the ground up on modern cloud infrastructure (Module 2) rather than patched onto decades-old legacy mainframes, neobanks can iterate on product features and respond to customer needs considerably faster than legacy incumbents.

Yet neobanks are not strictly superior on every dimension. They lack the physical branch footprint that many customers still value, and they must earn deep customer trust from scratch without decades of established brand equity.

> [!note] Why Traditional Human Expertise Still Matters in Bank 4.0
> Bank 4.0 does not mean human bankers disappear. Even as routine payments and micro-lending become embedded and invisible, customers continue to value genuine human relationships and judgment for complex, high-stakes life milestones—such as buying a first home, planning retirement, or structuring a major business loan. The most successful financial institutions going forward will thoughtfully pair embedded AI-driven automation for routine workflows with authentic human expertise reserved for high-stakes decisions—the exact same balanced philosophy running throughout this course since Module 6.

## Bringing the Entire Course Together

Looking back across the twelve modules of *AI & ML Applications in Finance*, the curriculum was never a set of disconnected topics. Instead, it built one continuous, cumulative argument showing how AI operates in real financial practice:

1. **Conceptual & Technical Foundations (Modules 1–2):** The digital economy, digital identity (eKYC/VKYC), Digital Public Infrastructure (UPI), cloud computing, big data, and blockchain.
2. **Industry Disruption (Modules 3–4):** Structural transformation underway in asset servicing, capital markets, investment management, and insurance.
3. **Data & Core ML Foundations (Modules 5–6):** Practical financial data engineering, train–test discipline, data leakage prevention, precision–recall trade-offs, and model interpretability.
4. **End-to-End Working Financial ML Systems (Modules 7–10):** Building a points-based credit scorecard (Module 7), a real-time fraud detection system (Module 8), a time-series forecasting pipeline (Module 9), and a financial text mining pipeline (Module 10).
5. **Generative AI (Module 11):** Applying LLMs to financial drafting and analysis alongside auditability, oversight, and disciplined prompt testing.
6. **Regulatory & Ecosystem Context (Module 12):** RegTech, AML/KYC monitoring, Open Banking/PSD2/Account Aggregator frameworks, and Bank 4.0/Embedded Finance—preparing directly for Week 13's Capstone Project.

### Two Enduring Cross-Cutting Themes

Across every single module and application domain, two foundational principles recurred relentlessly:

> [!theorem] Theme 1: Interpretability Paired with Human-in-the-Loop Judgment
> In regulated finance, machine learning models augment rather than replace human accountability. This principle appeared consistently in:
> - **Module 6:** Foundational interpretability vs. complexity trade-offs.
> - **Module 7:** Transparent points-based credit scorecards and human-governed approval cutoffs.
> - **Module 8:** Reason codes attached to fraud declines and human fraud investigation queues.
> - **Module 11:** Auditability and human oversight over generative AI outputs.
> - **Module 12:** AML alert prioritization keeping human investigators firmly in control of final compliance decisions.

> [!theorem] Theme 2: Honest, Disciplined Validation Without Hindsight Leakage
> Validating a financial AI model requires rigorously separating **what the system could legitimately have known at decision time** from **what the analyst knows now with the unfair benefit of hindsight**. While specific techniques vary by problem, the underlying discipline never changes:
> - **Module 6:** Clean train–test splitting and eliminating data leakage.
> - **Module 7:** Resampling discipline in credit scorecard construction.
> - **Module 9:** Walk-forward temporal validation for forecasting and caution against backtest overfitting.
> - **Module 11:** Rigorous prompt testing and evaluation for generative AI systems.

### The Enduring Practitioner Framework

Specific libraries, model names, market adoption statistics, and regulatory deadlines will inevitably age—some within months. What will continue serving you throughout your career is the underlying **practitioner's checklist**. Whenever you confront a new financial AI application, systematically ask four questions before deploying anything:

1. **Problem & Metric Alignment:** *What is actually being predicted or generated?* Understand the underlying business problem before reaching for an algorithm, and select evaluation metrics aligned with real operational constraints.
2. **Validation Integrity:** *What does honest, disciplined validation look like here?* Enforce the boundary between decision-time availability and hindsight.
3. **Human Oversight:** *Where must human judgment stay firmly in the loop?* Calibrate automation to the severity of the financial and legal stakes.
4. **Trust & Auditability:** *What would a regulator—or a skeptical colleague—reasonably need to see in order to trust this system's output?*

> [!summary] Section 12.3 Summary
> Banking has evolved from physical branches (Bank 1.0) through web portals (Bank 2.0) and mobile apps (Bank 3.0) to invisible, embedded finance woven into non-financial platforms (Bank 4.0)—enabled by open banking APIs and exemplified by cloud-native neobanks. Every AI/ML capability from the course powers Bank 4.0 in real time, yet durable success pairs automated routine workflows with human expertise for high-stakes decisions. Across all twelve modules, two timeless principles stand out: interpretability paired with human judgment, and honest validation free of hindsight leakage—forming a practitioner framework that outlasts any specific tool.

---

# 12.4 Experiential Learning: Catching What the Rules Miss — A Rule + ML Transaction-Monitoring System

This week's hands-on lab (`Week12_ELC_Starter.ipynb`) translates the RegTech and AML concepts of Section 12.1 into a realistic financial-crime analytics engineering problem. Rather than merely training a classifier on a clean Kaggle-style dataset, you confront the exact operational, statistical, and governance dilemmas faced by real bank compliance teams: fixed investigator capacity, adversarial threshold evasion, **label (selection) bias** caused by learning only from past rule alerts, and the auditability cost of explainable reason codes.

## Lab Scenario, Objectives, and Dataset Schema

You act as an analyst on the financial-crime analytics team at **Sahyadri Bank** (a synthetic banking dataset). The bank's legacy transaction-monitoring engine runs four deterministic rules (`R1`–`R4`). However, investigators have capacity to review only **$5\%$ of customers per review cycle**, while the rules alert on far more than $5\%$—and most alerts turn out to be legitimate customers.

The Chief Compliance Officer (CCO) poses four core executive questions that structure the entire lab:

1. **Rule Efficacy:** How good are the current rules—how many alerts do they raise, how many are genuine, and which rules earn their keep?
2. **ML Ranking Value:** Can a machine learning model help investigators spend their fixed $5\%$ capacity better?
3. **Rule Blind Spots & Selection Bias:** What suspicious customers never trigger a rule, and would a model trained only on past investigations ever find them?
4. **Deployable Governance Design:** What hybrid architecture should be deployed so that every queued customer is explainable to investigators and auditors?

### Data Files and Schema

The lab draws on three synthetic CSV tables spanning a $90$-day observation window:

| File | Scale / Granularity | Key Fields & Meaning |
|---|---|---|
| `customers.csv` | $2{,}400$ customers (indexed by `customer_id`) | Customer segment and KYC `declared_monthly_turnover` |
| `transactions.csv` | $\approx 178{,}000$ transactions over $90$ days | `customer_id`, `txn_type` (e.g., `"cash_deposit"`), `direction` (`"credit"` / `"debit"`), `amount`, `counterparty_id`, `hour` (hours since start), and `day` $= \lfloor \text{hour} / 24 \rfloor$ |
| `labels.csv` | $2{,}400$ customers (complete retrospective senior-investigator audit) | Binary ground truth `confirmed_suspicious` ($y \in \{0,1\}$) and `case_type` for confirmed suspicious cases |

> [!note] Why Full Retrospective Labels Exist in This Lab
> In real-world production AML operations, a bank almost never possesses ground-truth labels for all customers—only for those who were alerted and investigated. The lab includes a complete retrospective audit in `labels.csv` specifically so that you can compare an idealized **all-labels oracle** (Step 4) against a realistic **alerted-labels-only model** (Step 5) and directly quantify selection bias.

### Provided Customer-Level Feature Engineering (`build_features`)

To keep your analytical focus on rules, evaluation, bias diagnosis, and queue design, the starter notebook provides `build_features(cust, txn)`, which aggregates $15$ customer-level features (`FEATURES`) over the $90$-day window:

| Feature Group | Feature Names | Definition / Mathematical Formulation |
|---|---|---|
| **Activity & Cash Volume** | `n_txn`, `total_credit`, `total_debit`, `n_cash_dep`, `max_cash_dep`, `cash_dep_total`, `max_credit`, `small_credit_count` | Transaction counts, total credit/debit sums, cash deposit count/max/sum, max single credit, and count of credits $< \text{₹}50{,}000$ |
| **Structuring Band** | `n_band_dep` | Count of cash deposits with $\text{₹}55{,}000 \le \text{amount} < \text{₹}1{,}00{,}000$ |
| **Network Structure** | `distinct_senders`, `distinct_recipients`, `fan_ratio` | Unique credit/debit counterparties and $\text{fan\_ratio} = \frac{\text{distinct\_senders}}{\text{distinct\_recipients} + 1}$ |
| **KYC & Flow Ratios** | `credit_to_declared`, `cash_share_credit`, `retention` | $\text{credit\_to\_declared} = \frac{\text{total\_credit}}{3 \cdot \text{declared\_monthly\_turnover}}$; $\text{cash\_share\_credit} = \frac{\text{cash\_dep\_total}}{\text{total\_credit}}$; $\text{retention} = \text{clip}\!\left(\frac{\text{total\_credit} - \text{total\_debit}}{\text{total\_credit}}, -1, 1\right)$ |

Because monetary amounts and transaction counts are heavily right-tailed, the notebook defines an $8$-feature subset `LOG_FEATURES` (`total_credit`, `total_debit`, `max_cash_dep`, `cash_dep_total`, `max_credit`, `credit_to_declared`, `small_credit_count`, `fan_ratio`). For the **logistic regression** model only, each column $x \in \text{LOG\_FEATURES}$ is transformed via:

$$
x' = \ln(1 + x) \quad (\texttt{np.log1p})
$$

prior to standardization with `StandardScaler`. Tree-based gradient boosting (`HistGradientBoostingClassifier`) operates directly on raw features since split-based trees are invariant to monotonic transformations.

## Step-by-Step Lab Workflow, Code Logic, and Analytical Insights

### Step 1: Exploratory Profiling of Customers and Suspicious Typologies

You begin by loading and joining `customers.csv`, `transactions.csv`, and `labels.csv` indexed by `customer_id`, reporting customer counts by segment, transaction counts by `txn_type`, the overall suspicious rate, and counts by `case_type`. After computing `F = build_features(cust, txn)`, you compare the class means of six diagnostic features (`credit_to_declared`, `n_band_dep`, `distinct_senders`, `retention`, `max_credit`, and `small_credit_count`) across normal customers and each suspicious `case_type`.

**Analytical Focus (Question 1):** Identify which behavioral features cleanly separate each suspicious `case_type` from legitimate customers—and critically, identify which `case_type` looks *least* distinguishable from normal behavior on aggregate summary means, anticipating why subtle typologies challenge both rigid rules and linear models later.

### Step 2: Implementing and Auditing the Four Legacy Rules

Next, you implement `rule_flags(txn, cust, band=(90000, 100000), band_n=5, big_cash=700000, turnover_mult=3, pt_min=200000, pt_n=3)`, returning a binary $0/1$ DataFrame across four legacy AML scenarios:

| Rule | Scenario Name | Trigger Condition (Default Parameters) | Helper / Implementation Pattern |
|---|---|---|---|
| **R1** | Large cash | Any single cash deposit $\ge \text{₹}7{,}00{,}000$ | Customer-level max of `cash_deposit` amounts $\ge \text{big\_cash}$ |
| **R2** | Structuring | $\ge 5$ cash deposits in $[\text{₹}90{,}000,\; \text{₹}99{,}999]$ within any sliding $7$-day ($168$-hour) window | Provided `peak_band_deposits(txn, lo, hi, window_hours=168)` $\ge \text{band\_n}$ |
| **R3** | Rapid pass-through | $\ge 3$ credits of $\ge \text{₹}2{,}00{,}000$, each followed within $24$ hours by debits summing to $\ge 90\%$ of that credit | Provided `rapid_passthrough_count(txn, min_credit=200000, out_share=0.9, within_hours=24)` $\ge \text{pt\_n}$ |
| **R4** | Turnover deviation | Total credits in any fixed $30$-day block (days $0\text{--}29$, $30\text{--}59$, or $60\text{--}89$) $> 3\times$ `declared_monthly_turnover` | Group credits by `customer_id` and `day // 30`, take max block sum $> \text{turnover\_mult} \times \text{declared\_monthly\_turnover}$ |

A customer is flagged as alerted if any rule fires ($\text{alert}_i = \mathbb{I}(R1_i + R2_i + R3_i + R4_i \ge 1)$). Let $\mathcal{A}$ be the set of alerted customers and $\mathcal{P}$ the set of confirmed suspicious customers ($y_i = 1$). Overall rule performance is measured via:

$$
\text{Precision} = \frac{|\mathcal{A} \cap \mathcal{P}|}{|\mathcal{A}|}, \qquad \text{Recall} = \frac{|\mathcal{A} \cap \mathcal{P}|}{|\mathcal{P}|}
$$

You also evaluate each individual rule's alert count, true positives, and precision, compute recall broken down by `case_type`, and inspect the customer-segment distribution of false alerts.

**Analytical Focus (Question 2):** Separate high-signal rules from noisy ones, diagnose *why* legitimate customers in certain segments (such as cash-heavy or seasonal/high-turnover segments) trip static rules, and pinpoint which suspicious typology the legacy rules miss most severely.

### Step 3: Threshold Sensitivity Sweep — Can Better Rules Fix It?

Compliance teams frequently try to rescue failing rules by tuning thresholds. Using `rule_flags`, you hold `R1` and `R3` fixed while sweeping:

- `R2`'s lower band edge across $\{\text{₹}90{,}000,\; \text{₹}80{,}000,\; \text{₹}70{,}000,\; \text{₹}60{,}000,\; \text{₹}50{,}000\}$ (trying to catch smarter structurers depositing well below $\text{₹}1{,}00{,}000$).
- `R4`'s turnover multiple across $\{2, 3, 4, 6\}$.

For each setting, you tabulate total alerts, precision, overall recall, and `structuring` recall.

**Analytical Focus (Question 3):** Evaluate whether *any* threshold combination achieves $>80\%$ recall within the $5\%$ investigator capacity constraint, compare the false-alert cost of widening `R2` versus loosening `R4`, and reflect on the adversarial futility of chasing criminals who deliberately engineer their transaction sizes and timing to sit just outside fixed static boundaries.

### Step 4: Capacity-Constrained ML Ranking (All-Labels Benchmark)

Because legacy rules output unranked binary flags, investigators cannot prioritize which alerts to open first. You split the $2{,}400$ customers into a $60\%$ training set and $40\%$ test set via `train_test_split(..., test_size=0.4, random_state=42, stratify=y)`, setting fixed test-set investigator capacity to $\text{CAP} = \lfloor 0.05 \times N_{\text{test}} \rfloor$.

Using **all** training labels, you fit two contrasting models on `FEATURES`:

1. **Gradient Boosted Trees:** `HistGradientBoostingClassifier(random_state=42, max_iter=150, learning_rate=0.08)` on raw features.
2. **Logistic Regression:** `np.log1p` on `LOG_FEATURES` $\to$ `StandardScaler` $\to$ `LogisticRegression(max_iter=5000, class_weight="balanced")`.

Both models are evaluated on the test set using $\text{PR-AUC}$ (`average_precision_score`) and the provided capacity-constrained helper `capacity_metrics(scores, y, n)`, which orders customers deterministically via `rank_desc(scores)` (rounding to $8$ decimals and breaking ties reproducibly by position) and evaluates the top $n = \text{CAP}$ customers:

$$
\text{Found}@n = \sum_{i \in \text{Top}_n} y_i, \qquad \text{Recall}@n = \frac{\text{Found}@n}{\sum_{i=1}^{N_{\text{test}}} y_i}, \qquad \text{Precision}@n = \frac{\text{Found}@n}{n}
$$

To establish an apples-to-apples baseline against the unranked legacy rules under the same capacity $\text{CAP}$, assume investigators inspect alerted test customers in **random order** until capacity is exhausted. Letting $\text{TP}_{\text{alerts}}$ denote the number of suspicious test customers alerted by the default rules and $N_{\text{alerts}}$ the total number of alerted test customers, the expected number of suspicious customers caught is:

$$
\mathbb{E}[\text{Found}_{\text{rules}}] = \text{TP}_{\text{alerts}} \times \min\!\left(1,\; \frac{\text{CAP}}{N_{\text{alerts}}}\right)
$$

**Analytical Focus (Question 4):** Quantify how dramatically ML ranking improves detection under identical investigator headcount compared to unranked rule review, and assess the performance gap between gradient boosting and logistic regression—setting up the interpretability trade-off examined in Step 7.

### Step 5: Diagnosing Label (Selection) Bias Under Realistic Training Data

Step 4 enjoyed an unrealistic luxury: ground-truth labels for all $100\%$ of training customers. In production, a bank knows confirmed outcomes *only* for customers who triggered an alert and underwent human investigation; unalerted customers remain uninvestigated.

To simulate this real-world data-generating regime, you retrain `HistGradientBoostingClassifier` (identical hyperparameters) using **only the training customers alerted by the legacy rules**, then score the full test set. You partition suspicious test customers into *rule-alerted* vs. *never-alerted* subsets and compare `case_type` capture between the Step 4 all-labels oracle and the Step 5 alerted-labels model.

> [!warning] The Selection Bias Feedback Loop in AML Modeling
> When a supervised AML classifier is trained strictly on historically alerted customers, it only ever observes positive and negative examples *inside the region flagged by legacy rules*. Consequently, **the legacy rules' blind spots automatically become the ML model's blind spots**: suspicious typologies that systematically evade `R1`–`R4` rarely appear as labeled positives during training, causing sharp drops in recall for those unalerted case types at test time.

**Analytical Focus (Question 5):** Explain in concrete mechanistic terms why training solely on investigated alerts degrades discovery of unalerted suspicious typologies and identify which `case_type` suffers most severely.

### Step 6: Designing and Comparing Hybrid Review Queues

Using the realistic **alerted-labels gradient boosting model** (with Step 4's all-labels model retained solely as an unachievable production reference), you compare five review queue strategies under the identical test capacity $\text{CAP}$:

| Queue | Architecture | Capacity Allocation Policy |
|---|---|---|
| **A. Rules Only** | Legacy baseline | Review rule-alerted customers in random order up to $\text{CAP}$ (expected hits from Step 4) |
| **B. Triage** | Rule-gated ML ranking | Review *only* rule-alerted customers, ordered highest model score first up to $\text{CAP}$ |
| **C. Triage + Exploration** | Hybrid queue | Reserve share $\alpha$ (base trial $\alpha = 20\%$) of $\text{CAP}$ for highest-scoring *unalerted* customers; allocate remaining $(1-\alpha)$ of $\text{CAP}$ to highest-scoring *alerted* customers |
| **D. Model Only** | Pure ML replacement | Review the global top $\text{CAP}$ customers by model score, ignoring rule flags entirely |
| **E. Reference Only** | Oracle upper bound (*not deployable*) | Top $\text{CAP}$ customers scored by Step 4's all-labels model |

You also sweep Queue C's exploration share across $\alpha \in \{0\%, 10\%, 20\%, 30\%, 50\%\}$ and report hits, recall, precision, and `case_type` mix—strictly adhering to validation hygiene by **reporting the table without tuning $\alpha$ on the test set**.

**Analytical Focus (Question 6):** Analyze why triage (Queue B) delivers large precision gains over random alert review yet cannot escape the rules' blind spots; weigh what the exploration slice (Queue C) buys (discovering unalerted typologies and generating unbiased future labels) against its short-term precision cost; and articulate why banks keep deterministic rules alongside ML (regulatory auditability, guaranteed guardrails for known statutory patterns, and protection against biased or extrapolating models).

### Step 7: Explainable Reason Codes, Out-of-Distribution Diagnostics, and CCO Recommendation

Finally, regulators, auditors, and investigators require transparent explanations for *why* each queued customer was selected. You train a `LogisticRegression(max_iter=5000, class_weight="balanced")` model (with `np.log1p` on `LOG_FEATURES` and `StandardScaler`) on the exact same **alerted** training customers and compare its $\text{PR-AUC}$ and capacity metrics against the alerted-labels gradient boosting model.

Because logistic regression is linear in the standardized feature space, each customer's predicted log-odds decomposes additively across features. Letting $z_j$ denote customer $i$'s standardized value for feature $j$ (computed using the training scaler's mean and standard deviation) and $\beta_j$ its fitted logistic coefficient, the **reason-code contribution** of feature $j$ is:

$$
c_j = \beta_j \, z_j
$$

For the top $5$ highest-scoring customers in Queue C ($20\%$ exploration, scored with the logistic model) and the top $3$ highest-scoring exploration-slice customers, you print:

1. Which legacy rules (`R1`–`R4`) fired.
2. The top three features with the largest positive contributions $c_j = \beta_j z_j$.
3. The out-of-distribution diagnostic:
   $$
   \text{largest\_abs\_z} = \max_{j} |z_j|
   $$

> [!warning] Extrapolation Risk on Exploration-Slice Customers
> Because the logistic model and `StandardScaler` were fitted exclusively on *alerted* training customers, an unalerted customer surfaced in the exploration slice may exhibit a very large `largest_abs_z`. An extreme $|z_j|$ signals that the customer lies far outside the feature distribution seen during training—meaning the linear score $\sum_j \beta_j z_j$ is **extrapolating** and may produce unreliable rankings or misleading reason codes.

**Analytical Focus (Question 7 & CCO Recommendation):** Measure how much accuracy is sacrificed by replacing alerted-labels gradient boosting with alerted-labels logistic regression, interpret `largest_abs_z` as an extrapolation warning for exploration-slice customers, and decide whether the accuracy cost is justified to obtain auditable reason codes. You conclude by drafting a concise **$150\text{--}250$ word executive recommendation** to the Chief Compliance Officer detailing:

- Your proposed deployment architecture and capacity split.
- Quantified performance gain and your confidence level.
- Blind spots the model cannot see.
- How reason codes are generated and your stance on the accuracy–interpretability trade-off.
- At least two honest limitations (such as the small absolute count of suspicious test customers, the synthetic nature of the dataset, and adversarial criminal adaptation).

The lab closes with three ungraded **Reflection Questions** probing: (1) which design decision was hardest and what empirical evidence settled it, (2) how you would validate the system rigorously prior to real-world bank deployment given only a few dozen suspicious test cases, and (3) how you would anticipate and detect adversarial drift once criminals learn which top features trigger investigator review.

> [!summary] Section 12.4 Summary
> The Week 12 Experiential Learning lab demonstrates end-to-end financial-crime analytics under real operational and regulatory constraints: building four deterministic AML rules (`R1`–`R4`), proving that static threshold tuning fails against adversarial structuring under a $5\%$ capacity cap, quantifying ML ranking lift via `capacity_metrics` and $\text{PR-AUC}$, exposing how training only on past alerts injects selection bias that replicates rule blind spots, designing a hybrid triage-plus-exploration queue, and auditing logistic reason codes ($\beta_j z_j$) alongside out-of-distribution diagnostics ($\max_j |z_j|$) for governance-ready deployment.

---

# Skeleton Index

## 12.1 RegTech, AML, and KYC Monitoring

### Automating Compliance with RegTech
**[Definition and Drivers of RegTech]**
- Define RegTech and explain why it is best understood as a category of solutions rather than a single technology.
- Explain why purely manual compliance processes fail at modern institutional scale.
- State and explain the three converging structural factors driving RegTech adoption across financial institutions.

**[RegTech Application Categories and ML Connections]**
- Enumerate the four major categories of RegTech applications and describe the compliance activity each automates.
- Map each major RegTech category to the corresponding machine learning or digital infrastructure techniques covered earlier in the course.

**[Internal Business Case for RegTech]**
- Explain why RegTech proposals often face budget resistance inside financial institutions and identify the three quantifiable savings metrics used to reframe RegTech as an efficiency and risk-reduction investment.

### AML and KYC Monitoring
**[AML and KYC Lifecycle]**
- Define money laundering, Anti-Money Laundering (AML), and Know Your Customer (KYC).
- Trace the three-stage continuous lifecycle linking KYC onboarding to ongoing AML transaction monitoring.

**[ML Techniques in AML Transaction Monitoring]**
- Explain how velocity features, network-based features, supervised models, and unsupervised anomaly detection work together in AML transaction monitoring, and relate them to fraud detection.

**[AML-Specific Operational Challenges]**
- Identify and analyze the three structural challenges that make AML monitoring harder than standard payment fraud detection (addressing false positive burden, adversarial time horizons, and multi-jurisdictional operations).

**[Human-in-the-Loop Alert Prioritization and Precision–Recall]**
- Explain the operational role of AI models relative to human investigators in AML monitoring.
- Analyze the precision–recall trade-off in AML systems and justify which metric AML monitoring deliberately favors.

**[Sanctions Screening]**
- Define sanctions screening and explain how it differs technically from behavioral AML monitoring.
- Explain why text processing techniques are required for sanctions screening and analyze the precision–recall tension caused by overly strict versus overly loose matching configurations.

## 12.2 Open Banking, APIs, and Global Regulatory Frameworks

### Open Banking and the Role of APIs
**[Definition and Data-Control Shift]**
- Define open banking and explain the fundamental shift in financial data control it represents compared to traditional proprietary banking.

**[APIs vs. Legacy Screen Scraping]**
- Explain how APIs technically enable open banking data sharing.
- Define screen scraping, compare it against secure open banking APIs across authentication, scope, bank visibility, and revocability, and explain the specific security risks screen scraping introduced.

**[Ecosystem Benefits and Risks]**
- Analyze the distinct benefits open banking creates for customers (including its link to alternative data in credit risk), fintech challengers, and established incumbent banks.
- Explain the primary cybersecurity risk introduced by expanding third-party access to banking data.
- State the key consumer protection safeguards—including consent properties and the data minimization principle—used to mitigate open banking security risks.

### PSD2 and Open Banking Regulation Around the World
**[Comparative Global Regulatory Frameworks]**
- Explain why regulatory intervention rather than voluntary market forces drove open banking adoption in many jurisdictions.
- Compare the regulatory philosophies and operational structures of the European Union's PSD2, the United Kingdom's Open Banking framework, the United States' approach, and India's Account Aggregator framework.
- Explain how India's Account Aggregator framework parallels UPI and connects to the Digital Public Infrastructure (DPI) philosophy.

**[Evolution Toward Open Finance]**
- Define open finance, distinguish it from payment-focused open banking by naming the broader financial product categories it encompasses, and analyze its effect on the predictive power of financial AI/ML models.

## 12.3 Bank 4.0, Embedded Finance, and Course Synthesis

### Bank 4.0 and Embedded Finance
**[Evolution from Bank 1.0 to Bank 4.0]**
- Trace and contrast the four evolutionary stages of banking from Bank 1.0 through Bank 4.0 in terms of delivery channel and customer interaction paradigm.

**[Embedded Finance and Open Banking Enablement]**
- Define embedded finance, provide two concrete real-world examples of embedded financial services inside non-financial platforms, and explain how open banking APIs technically enable embedded finance at scale.

**[AI/ML Capabilities in Bank 4.0]**
- Map credit risk scoring, fraud detection, generative AI, and regulatory compliance onto the operational requirements (including latency and visibility) of Bank 4.0 and embedded finance.

**[Neobanks and the Balanced Human–AI Future]**
- Define neobanks and compare their architectural advantages and competitive limitations relative to traditional incumbent banks.
- Evaluate the ongoing role of human expertise alongside embedded AI automation, identifying the types of financial decisions where customers continue to value human relationships.

### Bringing the Entire Course Together
**[Cumulative Course Architecture and Enduring Themes]**
- Trace the cumulative progression across the twelve modules of the course from foundational infrastructure through working ML systems and generative AI to regulatory and ecosystem context.
- Identify the two overarching cross-cutting themes uniting financial AI practice across the twelve modules of the course, and illustrate each theme with concrete examples from multiple modules.

**[Enduring Practitioner Framework]**
- State the four diagnostic questions comprising the enduring practitioner framework for evaluating any future financial AI system after specific tools and metrics age.

## 12.4 Experiential Learning: Catching What the Rules Miss — A Rule + ML Transaction-Monitoring System

### Lab Scenario, Dataset Schema, and Feature Engineering
**[Sahyadri Bank Scenario and Schema]**
- Describe the operational bottleneck at *Sahyadri Bank*, the fixed investigator capacity constraint, and the four core questions posed by the Chief Compliance Officer.
- Summarize the schema and role of `customers.csv`, `transactions.csv`, and `labels.csv`, and explain why complete retrospective labels rarely exist in real banking production.
- Define the engineered customer-level features in `build_features` (including `fan_ratio`, `credit_to_declared`, `cash_share_credit`, and `retention`), and determine what preprocessing transformations are required for heavy-tailed features under logistic regression versus gradient boosted trees, justifying the difference.

### Step-by-Step Lab Tasks and Analytical Questions
**[Step 1 — Exploratory Profiling (Lab Task & Question 1)]**
- **Lab Task 1:** Load `customers.csv` (2,400 customers with KYC `declared_monthly_turnover`), `transactions.csv` ($\approx 178{,}000$ transactions over 90 days), and `labels.csv` (`confirmed_suspicious`, `case_type`); join labels to customers indexed by `customer_id`; report customer counts by segment, transactions by type, suspicious rate, and counts by `case_type`. Build customer features via `build_features(cust, txn)` and compare feature means across normal customers and each `case_type` for `credit_to_declared`, `n_band_dep`, `distinct_senders`, `retention`, `max_credit`, and `small_credit_count`. Answer: *Which features separate which case types from normal customers? Which case type looks least different from normal behavior, and why might that matter later?*

**[Step 2 — Legacy Rules Implementation & Evaluation (Lab Task & Question 2)]**
- **Lab Task 2:** Implement `rule_flags(txn, cust, ...)` returning binary 0/1 flags per customer for four rules:
  - `R1` (large cash): any single cash deposit $\ge \text{₹}7{,}00{,}000$.
  - `R2` (structuring): $\ge 5$ cash deposits in $[\text{₹}90{,}000,\; \text{₹}99{,}999]$ within any 7-day ($168$-hour) window using `peak_band_deposits`.
  - `R3` (rapid pass-through): $\ge 3$ credits of $\ge \text{₹}2{,}00{,}000$, each followed within 24 hours by debits totaling $\ge 90\%$ of the credit amount using `rapid_passthrough_count`.
  - `R4` (turnover): credits in any fixed 30-day block (days 0–29, 30–59, 60–89) exceeding $3\times$ declared monthly turnover.
  Evaluate total alerted customers, overall precision and recall, per-rule alerts/true positives/precision, recall by `case_type`, and segment mix of false alerts. Answer: *Which rules earn their keep and which are mostly noise? Which segments generate most of the false alerts, and why would legitimate customers in those segments look suspicious to a rule? Which type of suspicious customer do the rules miss most, and why?*

**[Step 3 — Threshold Sensitivity Sweep (Lab Task & Question 3)]**
- **Lab Task 3:** Holding `R1` and `R3` fixed, sweep `R2`'s lower band edge across $\{\text{₹}90\text{k}, \text{₹}80\text{k}, \text{₹}70\text{k}, \text{₹}60\text{k}, \text{₹}50\text{k}\}$ and `R4`'s turnover multiple across $\{2, 3, 4, 6\}$, tabulating alerts, precision, overall recall, and `structuring` recall for each setting. Answer: *Did any setting solve the problem? Compare what it cost (in extra alerts) to lower `R2`'s band with what it cost to loosen `R4`'s multiple, and what each bought in recall. What does the structuring result say about trying to out-guess people who design their behavior to sit just outside a rule? Could any setting get recall above $80\%$ inside investigators' capacity, and what would you actually change, if anything?*

**[Step 4 — Capacity-Constrained ML Ranking (Lab Task & Question 4)]**
- Derive the expression for precision and recall at fixed investigator capacity $n$, and derive the expected number of suspicious customers found when unranked rule alerts are reviewed in random order under capacity $\text{CAP}$.
- **Lab Task 4:** Split customers 60/40 into train/test (`test_size=0.4`, `random_state=42`, `stratify=y`) with test investigator capacity equal to $5\%$ of test customers. Train `HistGradientBoostingClassifier(random_state=42, max_iter=150, learning_rate=0.08)` on raw `FEATURES` and `LogisticRegression(max_iter=5000, class_weight="balanced")` on `log1p`-transformed `LOG_FEATURES` plus `StandardScaler`, using all training labels. Report test $\text{PR-AUC}$ and capacity metrics for both models alongside the expected result of reviewing default rule alerts in random order. Answer: *Compare the three approaches. How much better does a model rank customers than the rules at the same investigator capacity? By how much does gradient boosting differ from logistic regression here, and why might that gap matter later when you must explain every flag?*

**[Step 5 — Label / Selection Bias Diagnosis (Lab Task & Question 5)]**
- **Lab Task 5:** Retrain the Step 4 `HistGradientBoostingClassifier` using *only* the training customers alerted by the legacy rules, then score the full test set. Report $\text{PR-AUC}$ and capacity metrics; split suspicious test customers into rule-alerted vs. never-alerted subsets; and compare how many cases of each `case_type` the capacity-limited queue finds under the Step 4 model versus the alerted-labels model. Answer: *What happened when the model could only learn from investigated customers? Explain in your own words why the rules' blind spots become the model's blind spots, and identify which case type was hit hardest.*

**[Step 6 — Hybrid Review Queue Design (Lab Task & Question 6)]**
- **Lab Task 6:** Using the alerted-labels gradient boosting model under fixed test capacity $\text{CAP}$, build and compare five queues—(A) Rules only in random order, (B) Triage (alerted customers ranked by model score), (C) Triage plus exploration ($20\%$ of capacity reserved for top-scoring unalerted customers, rest to top-scoring alerted customers), (D) Model only (global top $\text{CAP}$ by score), and (E) Oracle reference (all-labels model from Step 4)—reporting hits, recall, precision, and `case_type` mix. Also tabulate Queue C across exploration shares of $0\%, 10\%, 20\%, 30\%, 50\%$ without tuning the share on the test set. Answer: *Rank the queues. What does triage gain over reviewing alerts at random, and what does it still miss? What does the exploration slice buy, and what does it cost? Why might a bank keep rules in place even when a model ranks customers better?*

**[Step 7 — Explainable Reason Codes, Governance, and Recommendation (Lab Task, Question 7, & Reflection)]**
- Derive the additive per-feature reason-code contribution formula for a standardized logistic regression model and explain the diagnostic role of `largest_abs_z`.
- **Lab Task 7:** Train `LogisticRegression(max_iter=5000, class_weight="balanced")` (with `log1p` on `LOG_FEATURES` and `StandardScaler`) on the alerted training customers and compare its test $\text{PR-AUC}$ and capacity metrics against the alerted-labels gradient boosting model. For the five highest-scoring customers in Queue C ($20\%$ exploration, scored with the logistic model) and the three highest-scoring exploration-slice customers, print the legacy rules fired, `largest_abs_z`, and the three features with the largest positive reason-code contributions. Answer: *Compare the logistic and boosting models trained on the same alerted customers—how large is the accuracy gap, and how much of Step 4's picture does it change? Evaluate what an unusually large `largest_abs_z` on an exploration-slice customer indicates about model trustworthiness on customers unlike its training population. Justify whether you would accept the accuracy trade-off in exchange for reason codes.*
- **Executive Recommendation Task:** Draft a 150–250 word recommendation to the Chief Compliance Officer covering deployment architecture and capacity allocation, quantified improvement and confidence level, what the model cannot see, how reason codes are provided and the accuracy–interpretability trade-off, and at least two honest limitations (test-set sample size of suspicious cases, synthetic data generation, and criminal adaptation).
- **Lab Reflection Prompts:**
  - Identify which design decision in the lab was hardest and state what evidence settled it.
  - Design a pre-deployment validation plan for trusting this transaction-monitoring system on real bank customers given that the test set contains only a few dozen suspicious cases.
  - Analyze what would happen if criminals learn which top features trigger review, and specify how you would detect that adversarial shift in production.
