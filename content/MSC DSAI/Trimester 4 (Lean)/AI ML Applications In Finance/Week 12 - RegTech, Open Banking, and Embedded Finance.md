> [!info] Beginner-Friendly Lean Notes
> **What This Week Answers:** How do banks use AI to obey financial laws and catch money laundering (**RegTech/AML**), how do **Open Banking APIs** safely unlock customer data across apps, how does banking become invisible (**Bank 4.0 / Embedded Finance**), and how do we beat selection bias in real transaction monitoring?
> **Read Time:** ~10 min | **Full Detailed Notes:** [Open Original Note](<../../Trimester 4/AI ML Applications In Finance/Week 12 - RegTech, Open Banking, and Embedded Finance.md>)
> *(Currency key: **₹** = Indian Rupees; 1 lakh = 100,000; 1 crore = 100 lakh = 10 million.)*

# The Big Picture: Stepping Outside the Model into the Real Banking Ecosystem

Weeks 6–11 built individual financial AI models. **Week 12 zooms out** to the legal, data-sharing, and business walls surrounding every live banking model—closing the loop back to Week 1's digital identity and **DPI** (*Digital Public Infrastructure*): compliance automation (**RegTech & AML/KYC**, `12.1`) → customer-consented data rails (**Open Banking & APIs**, `12.2`) → invisible banking (**Bank 4.0, Embedded Finance & Course Synthesis**, `12.3`) → solving real AML alert flooding at **Sahyadri Bank** (`12.4`).

---

# 12.1 RegTech, AML, and KYC Monitoring

Banks keep their legal license only by obeying **statutory rules** (binding government laws enforced by regulators) in every **jurisdiction** (country/legal territory) where they operate. With millions of instant transfers every day, manual compliance checks simply cannot keep up.

**RegTech** (*Regulatory Technology*) uses software, ML, text mining, and GenAI to help banks fulfill compliance duties accurately and cheaply. *(Contrast: **SupTech** [*Supervisory Technology*] = analytics tools used by the **regulators themselves** to inspect banks!)*

**Three forces made RegTech mandatory:** (1) **Post-2008 rule complexity** (continuous proof of capital safety and crime tracking), (2) **Massive real-time payment volumes** (like India's **UPI** [*Unified Payments Interface*]), and (3) **Huge enforcement actions** (legal sanctions and AML fines routinely reaching hundreds of millions or billions of USD!).

| RegTech Category | What It Automates | Course Link |
| :--- | :--- | :--- |
| **Transaction Monitoring** | Spotting money laundering & financial crime in payment streams | Week 8 Fraud (velocity & network features) |
| **Regulatory Reporting** | Building & filing mandatory regulator reports with fewer errors | Weeks 10–11 NLP & GenAI drafting |
| **Identity & KYC** | Automating customer identity checks at onboarding | Week 1 eKYC / VKYC |
| **Regulatory Change Management** | Reading new circulars (e.g., 150-page digital-lending rule) & mapping policy impact | Weeks 10–11 NLP & GenAI extraction |

**Making the internal business case:** Lending desks are **revenue centers** (making money), while compliance is budgeted as a **cost center** (spending money to prevent legal trouble), which causes budget pushback. Smart RegTech proposals measure three hard payoffs: **(1) manual review hours saved**, **(2) false positives cut** (freeing investigators for real criminals), and **(3) regulatory fines avoided**.

## Money Laundering, KYC & AML Monitoring

**Money laundering** hides dirty criminal cash (drugs, corruption, fraud, tax evasion) inside normal banks so it looks clean. It follows **three stages** *(example: disguising ₹40 lakh dirty cash)*:
1. **Placement:** Sneaking cash into the banking system—often via **structuring / smurfing** (breaking large cash into smaller deposits just under the legal reporting threshold, e.g., 10 couriers depositing ₹$95{,}000$ under a ₹$1{,}00{,}000$ trigger; *note: in AML, structuring is a crime, not data formatting!*).
2. **Layering:** Moving money through confusing multi-hop transfers to break the audit trail—using **mule accounts** (third-party transit accounts), **shell companies** (fake firms with no real business/staff), **rapid pass-through** (money enters and $95\%$ leaves within hours), and **round-tripping** (sending money offshore and back as "foreign capital"; *note: not neural-net layers!*).
3. **Integration:** Spending disguised money as "clean" income (luxury real estate, fake consulting invoices, director salaries).

**KYC & AML work as one continuous loop — Perpetual KYC (pKYC):**
- **KYC (Know Your Customer):** Verify identity at onboarding, run **due diligence** (risk check, real owner, **PEP** [*Politically Exposed Person* — senior government officials/associates with higher bribery risk]), and record expected normal activity (like salary or a merchant's **declared monthly turnover**).
- **AML (Anti-Money Laundering):** Continuously monitor live transactions against that KYC baseline and file confidential **SARs** (*Suspicious Activity Reports* — called **STRs** [*Suspicious Transaction Reports*] in India) with the national **FIU** (*Financial Intelligence Unit* — e.g., **FIU-IND** in India, **FinCEN** in the US). Strict **anti-tipping-off laws** forbid telling the customer they are under investigation!

**ML in AML:** Combines **velocity features** (sudden spikes vs. KYC turnover), **network/graph features** ($20$ unrelated senders funneling into $1$ mule hub paying $1$ controller), and **hybrid supervised + unsupervised ML** (supervised catches known laundering **typologies** [blueprints]; unsupervised spots brand-new tricks).

> [!warning] Three Things That Make AML Harder Than Card Fraud
> 1. **Extreme False Positives ($>90\%$, often $>95\%$):** Legacy rules create **alert flooding** and **alert fatigue**, burying real criminals in harmless alerts.
> 2. **Slow, Patient Criminals:** Card thieves drain cards in minutes; launderers space transfers patiently over months to dodge short-term rules.
> 3. **Cross-Border Rule Chaos:** Cash thresholds, SAR deadlines, and privacy laws differ across countries.

**Why banks keep rules + human-in-the-loop ML triage:** Because $>90\%$ of alerts are false alarms and regulators demand auditable hard triggers for statutory red flags, banks do NOT blindly freeze accounts or delete rules. ML **ranks (triages)** alerts so limited investigators inspect the riskiest cases first—leaning heavily toward **high recall** because missing a laundering ring risks massive fines and criminal liability!

**Sanctions Screening:** Checks customers and payment **counterparties** (the other side of a transfer) against government **watchlists / sanctions lists** (legally binding UN/US OFAC asset freezes and bans—NOT permission!). Unlike behavioral AML, sanctions screening is an **NLP matching problem** using Week 10 **fuzzy name matching** across alphabets and **transliterations** (spelling Arabic/Devanagari/Chinese names in English). *Tension:* Too strict = floods staff on common surnames (low precision); too loose = misses a disguised sanctioned person (low recall → strict-liability legal breach!).

---

# 12.2 Open Banking, APIs, and Global Frameworks

For decades, banks locked your transaction history inside closed silos. **Open Banking** flips data ownership to the customer: banks securely share balances, transaction history, and specific actions with authorized third-party apps **only under explicit customer consent**.

## Secure APIs vs. Legacy Screen Scraping

In legacy **banking screen scraping** *(different from scraping public web pages!)*, customers literally handed their live bank username and password to a third-party app whose bot logged in as them! **Open Banking APIs** fix every flaw:

| Dimension | Legacy Screen Scraping | Open Banking Secure APIs |
| :--- | :--- | :--- |
| **Login Safety** | Customer surrenders raw bank password | Bank authenticates user & issues scoped token (password never shared!) |
| **Access Scope** | All-or-nothing full account control | Granular, limited to consented endpoints/fields |
| **Bank Visibility** | Bot looks like real user (breaks fraud detection!) | Bank verifies third-party app & logs every API call |
| **Revoking Access** | Must change bank password | One-click token revocation on consent dashboard |

*(Screen scraping also broke whenever a bank tweaked its website HTML and created giant password-breach targets.)*

**Who wins?** **Customers** get better apps and fairer loans (a freelancer with no **credit bureau file** shares live **cash flows** as Week 7 alternative data!); **Fintechs** build products without needing a multi-year **banking license**; **Traditional banks** see cross-bank customer profiles. **Main risk:** Bigger **cybersecurity attack surface** (a hacked third-party app can leak bank data). **Safeguards:** Mandatory accreditation + encryption, plus **explicit, granular, time-limited, revocable consent** enforcing **data minimization** (sharing only the minimum data needed, e.g., 90-day read-only access).

## Global Open Banking Rules (and the Move to Open Finance)

Because incumbents viewed customer data as a moat, regulation forced adoption in most markets:

| Region / Model | Approach | How It Works |
| :--- | :--- | :--- |
| **EU — PSD2 (2018)** | Mandatory & prescriptive | Forces banks to open APIs to licensed **AISPs** (read-only account info) & **PISPs** (initiate direct bank payments bypassing card networks) with **SCA** (*Strong Customer Authentication* $\ge 2$ factors). |
| **UK — Open Banking** | Mandatory (targeted) | Forced standardized APIs specifically on the UK's largest incumbent retail banks. |
| **United States** | Market-driven & voluntary | Grew via voluntary standards and bilateral bank–aggregator contracts. |
| **India — Account Aggregator (AA)** | DPI intermediary model | Licensed, **data-blind AAs** manage digitally signed **consent artifacts** and route end-to-end encrypted data from **FIPs** (*Financial Information Providers* — banks, insurers, tax) to **FIUs** (*Financial Information Users* — lenders/apps), avoiding $N\times M$ bilateral integrations! |

> [!warning] Classic Exam Acronym Trap: "FIU" Means Two Different Things!
> - In **AML (Section 12.1):** **FIU** = **Financial Intelligence Unit** (national government agency like FIU-IND or FinCEN receiving confidential SARs/STRs).
> - In **India Account Aggregator (Section 12.2):** **FIU** = **Financial Information User** (regulated commercial lender/app consuming consented customer data from an FIP).

**Open Banking → Open Finance:** Open banking covered checking/savings payment accounts; **Open Finance** extends identical consented APIs across **insurance**, **investments/wealth**, **pensions**, and **mortgages/loans**—giving Week 7–9 AI models a complete cross-product customer picture!

---

# 12.3 Bank 4.0, Embedded Finance, and Course Synthesis

Banking distribution evolved across four eras (serving both **retail finance** [consumers] and **commercial finance** [businesses]):
- **Bank 1.0:** Physical branches → **Bank 2.0:** Web portals → **Bank 3.0:** Mobile apps → **Bank 4.0:** **Embedded & invisible** inside everyday non-financial apps!

**Embedded Finance** plugs payments, instant payouts, loans, or insurance straight into non-bank platforms at the exact moment of need—e.g., **ride-hailing apps paying drivers instantly** after trips, or e-commerce checkouts offering inline **BNPL** (*Buy Now, Pay Later* installment credit). Under the hood runs **BaaS** (*Banking-as-a-Service*): a licensed **sponsor bank** provides regulated ledgers, payment rails, and compliance via APIs inside the **regulatory perimeter** (legal boundary of banking supervision), while the tech platform owns the user interface.

**Bank 4.0 AI demands:** Real-time checkout **underwriting** (Week 7 scorecards at Week 8 millisecond speed), silent background fraud checks, embedded GenAI advice, and **invisible instant KYC/AML/sanctions compliance**. Meanwhile, branchless cloud-native **neobanks** iterate faster than traditional banks stuck on **legacy mainframes**, yet lack physical branches and decades of **brand equity** *(note: distinct from financial **equity** = assets minus liabilities!)*. Human advisors still stay vital for complex, high-stakes choices like mortgages, retirement, and business loans.

## Course Synthesis (Modules 1–12): Two Unbreakable Themes & Four Questions

Across all twelve weeks (Foundations/DPI → Industry Disruption → Data Quality & Honest ML → Credit/Fraud/Time Series/NLP → GenAI → RegTech/Open Banking), **two universal rules** govern every financial AI system:
1. **Theme 1 — Interpretability + Human-in-the-Loop:** ML assists humans rather than replacing legal accountability (scorecards + cutoffs, fraud reason codes, GenAI audit logs, AML triage).
2. **Theme 2 — Honest, Hindsight-Free Validation:** Strictly separate decision-time data from future hindsight (leak-free splits, resampling inside CV, walk-forward tests avoiding **backtest overfitting**, prompt test suites).

**Four Enduring Practitioner Questions:** *(1) What exact financial decision & metric are we aligning to? (2) What does leak-free, point-in-time validation require here? (3) Where must a human stay in the loop? (4) What evidence would make a regulator or skeptic trust this?*

---

# 12.4 Sahyadri Bank Lab: Catching What Legacy Rules Miss

In `Week12_ELC_Starter.ipynb`, **Sahyadri Bank** ($2{,}400$ synthetic customers, $\approx 178{,}000$ transactions over $90$ days) has fixed staff capacity to investigate only **$5\%$ of customers (`CAP`)**. *(Ledger convention: **`credit`** = money IN, **`debit`** = money OUT!)* Complete ground-truth `labels.csv` exists *only* so we can measure real-world selection bias against an idealized oracle.

- **Engineered Features (`build_features`):** Includes `n_band_dep` (cash deposits in $[₹55\text{k}, ₹1\text{L})$ structuring band), `fan_ratio = distinct_senders / (distinct_recipients + 1)` (high = fan-in mule hub), `credit_to_declared` ($90$-day credits $\div$ $3\times$ KYC monthly turnover), `cash_share_credit`, and `retention` (near $0$ = pass-through mule). `np.log1p` + `StandardScaler` is applied to $8$ skewed `LOG_FEATURES` **only for Logistic Regression** (gradient-boosted trees are invariant to monotonic transforms!).
- **Steps 2–3 (Four Legacy Rules & Threshold Failure):**
  - `R1` (Large cash $\ge ₹7\text{L}$), `R2` (Structuring: $\ge 5$ deposits in $[₹90\text{k}, ₹99{,}999]$ within $7$ days/$168$ hrs), `R3` (Rapid pass-through: $\ge 3$ credits $\ge ₹2\text{L}$ with $\ge 90\%$ debited within $24$ hrs), `R4` ($30$-day block credits $> 3\times$ declared monthly turnover).
  - Sweeping `R2`'s lower edge down to $₹50\text{k}$ or `R4`'s multiple across $\{2,3,4,6\}$ proves static rules **cannot** reach $>80\%$ recall inside $5\%$ capacity—adaptive structurers simply sit just outside the rule, while widening rules floods benign cash merchants with false alerts!
- **Steps 4–5 (Capacity Ranking & Selection Bias):** Unranked rule review under flooding loses true catches via dilution: $\mathbb{E}[\text{Found}_{\text{rules}}] = \text{TP}_{\text{alerts}} \times \min(1, \text{CAP}/N_{\text{alerts}})$. On all training labels (`60/40` split), ML (`HistGradientBoosting` & `LogisticRegression`) hugely boosts `Found@n`, `Recall@n`, `Precision@n`, and `PR-AUC`. **The realistic twist (Step 5):** Real banks only have labels for *previously alerted/investigated* customers! Retraining exclusively on alerted customers causes **selection bias**: **legacy rule blind spots become ML blind spots**, collapsing recall on never-alerted typologies!
- **Step 6 (Hybrid Review Queues):** Compare five queues at fixed `CAP` using the realistic alerted-only model: **(A) Rules Only (random)**, **(B) Triage** (rank alerted accounts by ML score), **(C) Triage + Exploration** (reserve $\alpha = 20\%$ of `CAP` for top-scoring *unalerted* accounts to uncover blind spots & collect unbiased labels for future retraining—report $\alpha \in \{0\%, 10\%, 20\%, 30\%, 50\%\}$ sensitivity *without* tuning $\alpha$ on test!), **(D) Model Only**, and **(E) All-Labels Oracle** (non-deployable upper bound). Keeping rules alongside ML preserves statutory guardrails and auditability.
- **Step 7 (Reason Codes & OOD Warning):** Alerted-only `LogisticRegression` gives transparent additive **reason codes** per customer: $c_j = \beta_j z_j$ (top 3 positive contributors!). Always pair exploration-slice reviews with the **out-of-distribution (OOD) diagnostic** $\text{largest\_abs\_z} = \max_j |z_j|$—huge values warn that an unalerted customer sits far outside the alerted training population, making linear scores unreliable! *(Also watch for **adversarial drift**—criminals actively dodging your top features, distinct from passive seasonal drift!)*

---

# Quick Exam Cheat Sheet

## Plain-English Word List

| Term | Simple Meaning |
| :--- | :--- |
| **RegTech / SupTech** | Compliance automation tech used by **banks** vs. supervisory analytics used by **regulators**. |
| **Placement / Layering / Integration** | Money laundering's 3 stages: sneak cash in (**structuring/smurfing**), hide trail (**mules, shells, pass-through, round-tripping**), spend as "clean." |
| **KYC / pKYC / PEP** | Identity & baseline check / continuous perpetual KYC / Politically Exposed Person (higher corruption risk). |
| **SAR / STR / Anti-Tipping-Off** | Confidential suspicious report sent to national FIU / law forbidding telling the customer they are investigated. |
| **FIU (Dual Meaning!)** | **AML:** Financial Intelligence Unit (govt agency) vs. **India AA:** Financial Information User (commercial data consumer). |
| **Sanctions Screening / Counterparty** | NLP fuzzy name-matching of customers & transfer partners against legal ban/freeze watchlists. |
| **Open Banking / Screen Scraping** | Consented, scoped **APIs** replacing dangerous password-sharing login bots. |
| **EU PSD2 (AISP / PISP / SCA)** | Mandatory EU open-banking law: read-only providers, payment initiators, and 2-factor authentication. |
| **India Account Aggregator (AA)** | Data-blind DPI consent manager passing encrypted packets via **consent artifacts** from **FIPs** to **FIUs**. |
| **Open Finance** | Extending open banking beyond bank accounts to insurance, investments, pensions, and loans. |
| **Bank 4.0 / Embedded Finance / BaaS** | Invisible banking inside non-bank apps (BNPL, instant payouts) powered by a licensed **sponsor bank** via APIs. |
| **Selection Bias (AML)** | Training ML only on historically alerted cases turns legacy rule blind spots into ML blind spots. |
| **Triage + Exploration ($\alpha$)** | Ranking alerts by ML while reserving slice $\alpha$ of capacity for unalerted accounts to uncover blind spots. |
| **Reason Codes ($c_j=\beta_j z_j$) & OOD ($\max\|z_j\|$)** | Additive logistic feature explanations + warning flag when exploration accounts look unlike training data. |

## How to Answer Typical Subjective Exam Questions

1. **"Explain the three stages of money laundering, how pKYC/AML fights it, and why banks keep rules alongside ML."** — Trace **Placement** (structuring/smurfing), **Layering** (mules, shells, rapid pass-through, round-tripping), and **Integration**. Explain continuous **pKYC** (onboarding + baseline turnover + live monitoring → confidential SAR/STR to national FIU under anti-tipping-off laws). Banks keep rules for auditable statutory red flags and add **ML alert triage** to cut $>90\%$ false-positive alert fatigue while staying **high-recall**.
2. **"Why are Open Banking APIs safer than screen scraping, and how do EU PSD2, US, and India's AA differ?"** — Screen scraping shares live bank passwords, gives unbounded access, breaks fraud telemetry, and fails on HTML changes; APIs use scoped, revocable tokens (**data minimization**). Compare **EU PSD2** (mandatory AISPs/PISPs/SCA), **UK** (mandatory big banks), **US** (voluntary bilateral), and **India AA** (data-blind DPI intermediaries using consent artifacts between FIPs and FIUs—note dual FIU acronym!).
3. **"Define Bank 4.0, Embedded Finance, and BaaS—and explain what AI capabilities they require."** — Evolution 1.0 (branch) → 2.0 (web) → 3.0 (mobile) → 4.0 (invisible embedded). Give examples (**BNPL checkout**, **instant driver payouts**) powered by a licensed **sponsor bank** (**BaaS**) inside the regulatory perimeter. Needs millisecond underwriting, silent fraud scoring, embedded GenAI, and invisible real-time KYC/AML/sanctions—while humans stay essential for complex mortgages/advisory.
4. **"In the Sahyadri Bank AML lab, why did ML trained on alerted customers fail on some criminals—and how does a Hybrid Queue fix it?"** — Real banks only investigate alerted customers, creating **selection bias**: ML never sees unalerted typologies, so **rule blind spots become ML blind spots**. A **Triage + Exploration** queue (Queue C, e.g., $80\%$ ranked alerts + $20\%$ top unalerted accounts) improves short-term hit rate over random review while discovering hidden typologies and gathering unbiased labels for retraining.
5. **"How do you provide regulator-ready explanations in AML—and what diagnostic warns you not to trust them?"** — Standardize features and train **Logistic Regression** to compute additive **reason codes** $c_j = \beta_j z_j$ (listing top positive drivers alongside fired rules `R1`–`R4`). Pair this with the **OOD check** $\text{largest\_abs\_z} = \max_j |z_j|$: large values on exploration-slice accounts warn of extrapolation outside the alerted training distribution!
