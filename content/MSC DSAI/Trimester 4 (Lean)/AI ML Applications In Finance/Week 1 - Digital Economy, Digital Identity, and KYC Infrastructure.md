> [!info] Beginner-Friendly Lean Notes
> **What This Week Answers:** Why is building AI for banking and finance completely different from consumer tech—and how do India's digital identity (**Aadhaar**), customer checks (**KYC/eKYC**), and instant payments (**UPI**) make 24/7 digital finance possible?
> **Read Time:** ~9 min | **Full Detailed Notes:** [Open Original Note](<../../Trimester 4/AI ML Applications In Finance/Week 1 - Digital Economy, Digital Identity, and KYC Infrastructure.md>)
> *(Currency key: **₹** = Indian Rupees; 1 lakh = 100,000; 1 crore = 100 lakh = 10 million.)*

# The Big Picture: Why Finance Is a Different World for AI

If a movie app recommends a bad film, you lose two hours. If a banking model makes a mistake, real people lose savings, fraudsters drain accounts, and central banks issue massive fines. Every AI system in **BFSI** (Banking, Financial Services, and Insurance — the heavily regulated industry covering deposit/lending banks, payment and investment firms, and insurance companies) lives inside strict legal rules and active fraud battles.

Before writing a single line of ML code, you need to understand the digital "plumbing" that generates financial data. Week 1 walks through that plumbing step by step: how the **digital economy** reshaped banks (`1.1`) → how banks verify strangers online through **digital identity, MFA, and KYC/eKYC** (`1.2`) → how India's **Aadhaar + UPI** stack turned identity and payments into shared national infrastructure (`1.3`) → how the **13-week course** builds on this (`1.4`) → and a real **hands-on data lab** testing whether digital onboarding beats physical branches everywhere (`1.5`).

```mermaid
flowchart LR
    A["1.1 Digital Economy (24/7 & Data-Driven)"] --> B["1.2 Digital Identity & KYC (Trusting Strangers Online)"]
    B --> C["1.3 Aadhaar + UPI (Shared Public Rails / DPI)"]
    C --> D["1.5 Lab: Does eKYC Work Equally in All Regions?"]
```

---

# 1.1 The Digital Economy and How It Reshapes Finance

## IT-Enabled Economy vs. True Digital Economy

Using computers in an office does **not** automatically make a business part of the **digital economy** (economic activity where the internet, mobile devices, data, and software are the *primary* way products are built, delivered, and used). Think of the difference like typing a letter on a computer and mailing it (IT-enabled) versus sending an instant message (true digital economy).

In legacy banking, starting a payment (dropping off a cheque) was separate from **settlement** (the actual legal and accounting transfer of money from the sender's bank to the receiver's bank), which took 1–3 working days. Today's digital services—e-commerce marketplaces, instant digital payments, gig-work apps, streaming, and branchless banking—run continuously as software.

| Feature | IT-Enabled Economy (Old World) | Digital Economy (Modern World) |
| :--- | :--- | :--- |
| **Role of Tech** | Helper tool layered onto paper/physical work | The core engine that *is* the business |
| **Main Process** | Physical branches, printed forms, manual checks | End-to-end digital from start to finish |
| **Availability** | Stuck to branch hours & business-day settlement | Real-time, 24/7, always on |
| **Role of Data** | Passive record-keeping left in filing cabinets | Valuable business asset driving products & risk checks |

**Four defining traits of the digital economy:**
1. **Data as a Strategic Asset:** Banks perform **financial intermediation** (taking deposits from savers and lending that pooled money out to borrowers). *(Watch one tricky banking word: in a deposit account, a **credit** is money coming IN like your salary, while a **debit** is money going OUT like rent!)* Tracking continuous customer inflows and outflows lets banks judge financial stability and design tailored offers.
2. **Network Effects:** A payment app becomes more useful to *you* every time another friend or shop joins it.
3. **Platform Business Models:** Instead of owning the whole supply chain, platforms simply connect two sides (buyers & sellers, borrowers & lenders) and earn fees for matching them.
4. **Always-On Delivery:** Instant 24/7 service is now the baseline expectation, not a luxury.

**India's distinctive path:** While many countries relied on private companies building closed **"walled gardens"** (ecosystems that trap users and data inside one company's apps), India combined two massive drivers: (1) cheap 4G mobile data and smartphones (sparked by Reliance Jio in 2016) and (2) government-backed **Digital Public Infrastructure (DPI)**—open national **payment rails** (the underlying transfer pipes moving money between banks) like **UPI** paired with **Aadhaar** identity, on which any private or public company can build.

## Three Structural Shifts Reshaping Banking

> [!example] Example: A ₹10 Lakh Personal Loan (10 Years Ago vs. Today)
> Extending a ₹10 lakh loan at $11\%$ yearly interest is simply the bank selling money (at an $11\%$ price).
> - **Old Branch-First Way:** Visit a branch, fill paper forms, submit printed pay slips. Staff ran slow manual **underwriting** (checking identity, income stability, existing debts, and ability to repay before approving and pricing a loan), followed days or weeks later by **disbursement** (sending the approved loan money into the borrower's account).
> - **Modern Digital-First Way:** If you hold a **salary account** (an account receiving regular employer paychecks), the bank already sees your monthly income and spending live. Automated models pre-approve you inside the mobile app, and cash lands in 10 minutes to an hour—zero branch visit!

This shift reflects three deep changes across banking:

1. **Shift 1 — Branch-First to Digital-First:** Mobile apps are now the main bank relationship, while branches are backup support. This birthed **neobanks** (digital-only banks with zero physical branches), which skip rent and branch staff costs that weigh down **incumbents** (traditional full-service banks). Neobanks achieve much lower **CAC** (Customer Acquisition Cost — total marketing and processing cost to win one active customer) and minimal **onboarding friction** (paperwork and waiting delays that make applicants quit).
2. **Shift 2 — Disintermediation (Cutting Out the Middleman):** **Disintermediation** happens when new digital apps step directly between a customer and their bank. Look at a bank's **balance sheet** (its list of what it owns vs. owes): your savings deposit is a bank **liability** (money the bank owes back to you), while a loan it gives out is a bank **asset** (money owed to the bank). Traditionally, banks kept the entire **net interest spread**—for example, paying $4\%$ on deposits, lending at $11\%$, and keeping the $7\%$ gap *(note: financial **spread** means the gap between two rates/prices, NOT statistical spread like variance!)*. Digital startups **unbundle** (peel off) profitable slices—like **P2P (Peer-to-Peer) lending** matching lenders and borrowers directly, or standalone payment apps owning the user screen—leaving the licensed bank stuck with boring back-end compliance while FinTechs own daily customer engagement.
3. **Shift 3 — Data-Driven Personalization & Alternative Data:** Every tap and payment feeds ML recommendation engines. Even bigger: traditional lending relied strictly on payslips and a **credit bureau score** (a formal borrowing/repayment grade from agencies like CIBIL, Experian, or Equifax). That locked out **thin-file** customers (new graduates, first-time earners, small shopkeepers with no formal loan history—not risky, just invisible!). Adding **alternative data** (bill-payment regularity, account cash flows, telecom patterns) lets ML score and include them.

## The Three-Way Competitive Landscape

While FinTechs **unbundle** single services out of banks, Big Tech platforms **rebundle** payments, credit, and insurance back inside shopping, chat, and search apps:

| Player | What They Are | Main Superpowers |
| :--- | :--- | :--- |
| **Traditional Banks** | Licensed full-service deposit & lending banks | Regulatory trust, deep balance sheets, large-scale risk management |
| **Focused FinTechs** | Venture-backed startups focused on one slice (payments, lending, wealth) | Speed, sharp focus, smooth app design |
| **Big Tech Platforms** | Tech giants embedding finance inside everyday apps | Huge user bases, daily habit engagement, rich cross-app data |

> [!note] A Layered "Coopetition" World
> Banks, FinTechs, and Big Tech rarely wipe each other out—they form a **layered value chain** of simultaneous competition and partnership (**"coopetition"**). Regulated banks often provide the licensed balance sheet and compliance engine behind the scenes while FinTechs or Big Tech own the customer screen.

---

# 1.2 Digital Identity, Authentication, and KYC/eKYC

When nobody walks into a branch anymore, how does a bank know you are a real person—not a scammer running a **synthetic identity** (a fake persona pieced together to steal a loan and vanish)?

## Digital Identity & The Three Pillars of Access Control

**Digital identity** is your online representation built from three pieces: **demographic details** (name, birth date, address), **biometrics** (fingerprints, face, iris), and **issued digital credentials** (verified tokens linked to an official government registry).

Every secure banking session runs a strict three-stage pipeline. Separate these carefully—exam questions love testing which stage failed!

| Stage | Plain-English Question | Everyday Example | What Failure Looks Like |
| :--- | :--- | :--- | :--- |
| **1. Identification** | *"Who do you claim to be?"* | Typing Customer ID, account number, or phone number | Just an unverified claim |
| **2. Authentication** | *"Can you prove it?"* | Typing password/PIN, OTP, or scanning fingerprint | Thief steals password + OTP to log in |
| **3. Authorization** | *"What are you allowed to do?"* | Viewing *only* your balance; staying under transfer caps | Logged-in junior accountant wires ₹5 crore past a ₹50,000 role cap! |

*(Branch parallel: telling the teller your account number = **identification**; showing photo ID & matching signature = **authentication**; teller checking balance & limits before handing cash = **authorization**.)*

## Authentication Factors & Multi-Factor Authentication (MFA)

Every proof of identity falls into one of three buckets—and each has a weakness on its own:
1. **Knowledge (*"Something you know"*):** Password or PIN. *Risk:* Guessed, leaked, or phished.
2. **Possession (*"Something you have"*):** Registered phone/SIM receiving an OTP. *Risk:* Theft or **SIM-swapping** (a scammer tricks your telecom company into moving your phone number onto their SIM card to steal bank OTPs).
3. **Inherence (*"Something you are"*):** Fingerprint, face, or iris scan. *Risk:* Sensor glitches, worn fingerprints, or spoofing.

**MFA (Multi-Factor Authentication)** requires proof from **at least two different buckets** at once. *(Trick question alert: asking for TWO passwords is NOT MFA—both are still Knowledge!)* A normal **UPI** payment is real MFA: your bound phone/SIM (**Possession**) + your secret UPI PIN (**Knowledge**).

> [!warning] The Social Engineering Loophole (Why MFA Still Fails!)
> Even strong MFA breaks when criminals hack *humans* instead of software. In **social engineering** (psychological trickery), a scammer calls posing as a bank officer warning of a "blocked account" or "expired KYC" and pressures the victim into reading their OTP aloud—handing over the Possession proof voluntarily so the account is drained in seconds!

## KYC, eKYC, and the Risk-Shift Principle

Before letting a new customer open an account or borrow money—a process called **onboarding**—regulators legally mandate **KYC (Know Your Customer)** to do three things:
1. **Verify real identity** so every account ties legally to an accountable person.
2. **Assess customer risk** (checking income mismatches, political exposure, or ties to **high-risk jurisdictions** — countries flagged for weak crime controls or sanctions).
3. **Stop financial crime** under **AML** (Anti-Money Laundering — blocking criminals from disguising illegal cash from fraud/drugs/tax evasion as clean bank money) and **CFT** (Countering the Financing of Terrorism). Accurate KYC powers downstream **RegTech** (Regulatory Technology — software automating compliance monitoring).

India evolved from paper **Traditional KYC** (photocopies + manual **IPV** [In-Person Verification]) toward **cKYC** (Central KYC — a shared central registry so you don't repeat paperwork at every bank/fund), **V-KYC** (Video KYC — a live, recorded, geo-tagged video call replicating face-to-face checks), and **eKYC** (Electronic KYC — paperless verification straight against Aadhaar's government database):

| Dimension | Traditional Branch KYC | Electronic KYC (eKYC) |
| :--- | :--- | :--- |
| **Documents & Mode** | Paper copies + in-person branch/agent check (IPV) | Digital Aadhaar database check via biometric or OTP in an app |
| **Time & Unit Cost** | Days (multiple visits); expensive staff & paper storage | Minutes (remote); drastically lower cost per account |
| **Financial Inclusion** | High cost shuts out remote/low-balance customers | Makes serving rural & low-balance customers profitable |
| **Main Risk Profile** | Local human error, forged paper copies | Large-scale data privacy risk & remote social-engineering fraud |

> [!warning] The Risk-Shift Principle & RBI's 2025 Tightening
> **eKYC does NOT eliminate risk—it shifts its shape** from local paper forgery to massive remote OTP fraud and centralized data exposure!
> - **RBI August 2025 Amendment:** Officially treats **OTP-based Aadhaar eKYC as non-face-to-face onboarding**, triggering **EDD** (Enhanced Due Diligence — tighter account balance/transaction caps, extra checks, and closer monitoring).
> - **New Guardrails:** Banks now add secondary checks (like debit-card verification) and require **V-KYC** for full online activation, while **UIDAI** (the government agency running Aadhaar) is redesigning offline checks so users never have to share their Aadhaar number or read out OTPs.
> - *Exam insight:* Adding smart friction back into eKYC is **healthy adaptation**, not a failure of digital onboarding!

**Cross-sector ripple effect:** eKYC is general-purpose infrastructure—boosting **conversion rates** (applicants finishing sign-up instead of quitting) for insurance **policyholders**, rapidly onboarding **retail investors** (ordinary individuals) into **mutual funds** (pooled stock/bond funds) and **capital markets** (regulated exchanges), and powering telecom SIM issuance. That creates a **self-reinforcing loop**: verified telecom KYC gives you a trusted mobile number, which then unlocks OTP banking, UPI, **RegTech**, and **Open Banking** (consent-based data sharing across financial apps).

---

# 1.3 Aadhaar, UPI, and Digital Public Infrastructure (DPI)

## Aadhaar: The Identity Layer

**Aadhaar** is a unique 12-digit resident ID issued by **UIDAI**, linked to biometrics (fingerprints/iris) and basic demographics (name, address, date of birth).
- **Crucial distinction:** Aadhaar is **NOT** a bank account, a payment card, or money—it holds zero rupees. It is strictly a digital verification utility with two modes: **Aadhaar authentication** (returns a simple yes/no match) vs. **Aadhaar eKYC** (returns a digitally signed profile package with user consent).
- **Three services built on Aadhaar:** (1) **Aadhaar eKYC** (paperless account opening), (2) **Aadhaar Pay** (merchant payments using just Aadhaar + fingerprint—no smartphone or card needed, huge for **financial inclusion**), and (3) **DBT (Direct Benefit Transfer)** (sending government welfare directly into verified bank accounts, cutting out **welfare leakage** [middlemen skimming cash] and **ghost beneficiaries** [fake or deceased people on paper lists]).

## UPI: The Interoperable Real-Time Payments Layer

Launched on **August 25, 2016** and run by **NPCI** (National Payments Corporation of India — a not-for-profit umbrella body backed by the RBI and major banks), **UPI (Unified Payments Interface)** enables instant bank-to-bank transfers from a phone without sharing bank account numbers or 11-character **IFSC** (Indian Financial System Code — branch routing code) details.

Built on India's 24/7 **IMPS** (Immediate Payment Service) interbank rail, UPI connects three layers:
1. **VPA (Virtual Payment Address):** A simple alias like `meera@okhdfcbank` hiding your real account number.
2. **PSPs (Payment Service Providers) & Apps:** Bank apps and third-party apps (Google Pay, PhonePe, Paytm via partner banks).
3. **NPCI Central Switch:** Routes instant debit/credit messages between banks in seconds (your money stays safely inside regulated banks, not inside the app).

**Its superpower — Open Interoperability:** Unlike **closed-loop wallets** (where cash loaded into App A is trapped inside App A and can't pay App B), any UPI app pays any other UPI app or bank seamlessly. That instantly killed the **two-sided coordination problem** (where shoppers wait for shops and shops wait for shoppers before adopting a wallet).

**Scale & Economics:** UPI replaced paper **cheques**, teller-stamped **bank challans**, and many **debit/credit card** payments—reaching roughly **₹29.82 lakh crore/month** (~₹30 trillion), **791 million daily / 20–24 billion monthly transactions** (over **$13,000\times$** growth since launch), and **~49% of all global real-time payments**.

- **Zero-MDR Policy (2019):** Normally, merchants pay an **MDR** (Merchant Discount Rate — e.g., $2\%$ on a ₹1,000 credit-card swipe means the merchant gets ₹980 and ₹20 goes to Visa/MasterCard and banks). India set UPI's MDR to **zero** (up to a ₹1 lakh transaction cap), making UPI free for both sides. This pulled volume away from Visa/MasterCard, boosted India's domestic **RuPay** network, and sparked an ongoing debate over how to fund massive 24/7 server/cybersecurity costs while keeping small payments ($\le$ ₹2,000) free.
- **NPCI's 30% Market Share Cap (Classic Exam Debate):** Because network effects concentrated UPI heavily in PhonePe and Google Pay, NPCI capped any single third-party app at $30\%$ of total UPI volume:
  - *For the cap:* Limits **systemic risk** (one app crashing won't freeze half the nation's payments) and blocks global Big Tech from **cross-subsidizing** (using ad/cloud profits to crush local FinTechs and build a monopoly).
  - *Against the cap:* Punishes apps that simply built better, faster UX and creates operational friction if apps have to throttle new users.

## Aadhaar + UPI = The DPI Reference Model (and the Dual-Lens Rule)

Together, **Aadhaar** removes account-opening friction and **UPI** removes ongoing payment friction—acting like open internet protocols (TCP/IP) on which any startup or bank can build. That shared, publicly backed foundation is called **Digital Public Infrastructure (DPI)**.

| Genuine Transformational Benefits | Genuine Ongoing Trade-Offs & Risks |
| :--- | :--- |
| **Massive financial inclusion:** Brings hundreds of millions into formal banking & payments | **Privacy & centralization risk:** Central biometric databases raise data-protection stakes |
| **Speed & cost collapse:** Minutes to open accounts; zero-cost instant transfers | **Digital exclusion (coverage bias):** Weak mobile signal, unlinked numbers, or worn manual-labor fingerprints lock vulnerable citizens *out* |
| **Open innovation:** Any bank or startup builds on shared open rails | **Concentration & fraud adaptation:** Giant scale attracts social engineering & single-app outage risk |

> [!note] The Practitioner's Dual-Lens Principle
> Every large digital or AI system in finance has **real breakthroughs AND real structural risks at the exact same time**—they don't cancel each other out. In exams (and real jobs), always argue *both* sides rigorously.

---

# 1.4 Course Roadmap & 1.5 Hands-On Lab: eKYC vs. Branch Onboarding

## Quick Map of the 13-Week Course (`1.4`)

Each week combines **recorded concept videos**, a non-repetitive **1-hour live session** (industry updates + extended examples), and a **hands-on coding lab**, assessed via low-stakes **formative** practice quizzes and graded **summative** exams/assignments across 4 phases:
1. **Week 1 (Digital Foundations):** Digital economy, identity, KYC/eKYC, Aadhaar & UPI.
2. **Weeks 2–4 (Infrastructure & Industry Disruption):** Cloud, big data, blockchain (Week 2); AI disruption across **asset servicing** (back-office custody & dividends), **capital markets**, **investment management**, and **insurance** (Weeks 3–4).
3. **Week 5 (Data Engineering):** Financial data sourcing, quality, governance, and pipelines.
4. **Weeks 6–13 (Applied AI/ML & Capstone):** **Credit risk scorecards** (models predicting **default** — legally failing to repay a loan, NOT a preset computer setting!), fraud detection, forecasting, text mining, GenAI/LLMs, RegTech, Open Banking, and Capstone.

## The Week 1 Lab: Should the Bank Shut Down Branch Onboarding? (`1.5`)

In `Week1_ELC_Starter.ipynb`, you act as a **Data Analyst** advising the **Head of Operations** on 12 months of parallel onboarding logs (`onboarding_attempts.csv`, paired with `data_dictionary.md`) comparing **Aadhaar eKYC** vs. **Branch KYC** across **3 regions** before deciding whether to phase out branches.

**Watch two domain data traps right away:**
- **Attempt vs. Customer Granularity:** Each row is one `attempt_id`, NOT one unique person! If a rural user fails twice and succeeds on try #3, attempt completion looks like $33.3\%$ even though the customer got onboarded—whereas failing once and leaving is permanent **drop-off**.
- **System-Merge Messiness:** Stitching old branch logs and mobile app logs creates mixed date formats (`attempt_date`) and impossible durations (`time_to_complete_minutes` $\le 0$ or huge timeout outliers).

**The 6-Step Analytical Workflow:**
1. **Load & Inspect:** Check shape, column types, sample rows, and summary stats.
2. **Audit Data Quality:** Separate exact duplicate rows from conflicting IDs; standardize mixed dates safely into `datetime64`; remove impossible durations *only* from speed calculations (keep those rows inside completion-rate denominators!).
   > [!warning] Never Blindly Run `df.dropna()`!
   > Failed attempts legitimately have *blank* completion times, and successful attempts legitimately have *blank* rejection reasons! Blindly dropping rows with nulls silently deletes failures and artificially inflates your completion rate (**selection bias**). Always check missingness split by channel and region first!
3. **Compare Completion Rates by Channel AND Region:**
   $$
   \text{Completion Rate}_{c,r} = \frac{\text{Completed Attempts in Channel } c \text{ and Region } r}{\text{Total Attempts in Channel } c \text{ and Region } r}
   $$
   Never stop at one overall bank average—high metro eKYC volume can hide severe rural eKYC drop-offs!
4. **Compare Turnaround Time (TAT):** Restrict to valid completed attempts. Because wait times are right-skewed (fast digital times vs. long manual tails), report **median + IQR** (typical customer wait & middle-50% predictability) alongside **mean** (total staffing/capacity load).
5. **Analyze Rejection Reasons (Normalized Within Each Channel):**
   $$
   \text{Rejection Share}_{k \mid c} = \frac{\text{Failed Attempts with Reason } k \text{ in Channel } c}{\text{Total Failed Attempts in Channel } c} \times 100\%
   $$
   Putting both channels on a $100\%$ scale separates **fixable app/UX bugs** (OTP timeouts, retryable biometric glitches) from **structural exclusion** (no Aadhaar-linked mobile number, weak rural network) and branch errors (incomplete paperwork).
6. **Executive Memo (150–250 words):** Recommend exact scope (phase out branches *everywhere*, only in *high-performing regions*, or *nowhere yet*), cite multi-metric evidence, state confidence & data caveats, and list what **missing business data** could flip the decision (**unit cost per onboarded customer / CAC**, unique-customer retry vs. drop-off rates, demographics, and **post-onboarding fraud & V-KYC/EDD compliance error rates**).

---

# Quick Exam Cheat Sheet

## Plain-English Word List

| Term | Simple Meaning |
| :--- | :--- |
| **BFSI** | Banking, Financial Services, and Insurance — heavily regulated money/risk industries. |
| **Settlement / Payment Rails** | Final legal transfer of funds between banks / the underlying transfer pipes moving money. |
| **Financial Intermediation / Spread** | Taking deposits (bank liability) and making loans (bank asset) / gap between two rates (e.g., $11\% - 4\% = 7\%$). |
| **Disintermediation / Unbundling** | New digital apps stepping between customer and bank by peeling off high-value slices like payments or lending. |
| **Thin-File / Alternative Data** | People with no formal credit bureau score / non-traditional clues (bills, cash flow, telecom) used to judge credit risk. |
| **Neobank / Incumbent / CAC** | Branchless digital bank / legacy branch bank / Customer Acquisition Cost per new active customer. |
| **Identification / Authentication / Authorization** | Claiming who you are / proving it / enforcing what actions & limits you are allowed to do. |
| **MFA / SIM-Swapping / Social Engineering** | Using 2+ *different* proof buckets / hijacking a victim's phone number / tricking humans into handing over OTPs. |
| **KYC / eKYC / cKYC / V-KYC / EDD** | Mandatory customer check / digital Aadhaar check / central shared KYC registry / live video KYC / stricter rules for non-face-to-face checks. |
| **AML / CFT / RegTech** | Anti-Money Laundering / Countering Terrorism Financing / software automating regulatory compliance. |
| **Aadhaar / UPI / NPCI / DPI** | 12-digit UIDAI identity utility / instant interoperable bank-to-bank payment rail / body running UPI / shared public digital infrastructure. |
| **VPA / IFSC / MDR** | Human-readable UPI alias (`name@bank`) / 11-char bank-branch code / Merchant Discount Rate (% fee merchants pay on cards; $0\%$ on UPI). |
| **Dual-Lens Principle / Coverage Bias** | Holding real benefits and real risks together / digital rails accidentally locking out citizens lacking signal or scannable biometrics. |

## How to Answer Typical Subjective Exam Questions

1. **"How does the digital economy differ from an IT-enabled economy, and what three shifts is it causing in banking?"** — Contrast auxiliary computer tools + branch hours + multi-day settlement against always-on digital core infrastructure (4 traits: data asset, network effects, platforms, 24/7 delivery). Explain the 3 shifts: (1) **digital-first** inversion (neobanks lowering CAC/friction), (2) **disintermediation/unbundling** (P2P lending & payment apps eating the customer interface around the bank's balance sheet), and (3) **data-driven personalization** (alternative data scoring thin-file borrowers)—ending in a 3-way **"coopetition"** landscape (Banks, FinTechs, Big Tech).
2. **"Distinguish identification, authentication, and authorization, and explain why MFA still gets bypassed."** — Define the 3 sequential stages with a banking example (ID claim $\to$ password/OTP proof $\to$ account/transfer limit enforcement; highlight that a junior employee exceeding a ₹50K limit is an *authorization* flaw). Define MFA (2+ *distinct* categories: Knowledge, Possession, Inherence—e.g., UPI phone + PIN), then explain **social engineering** (tricking victims into reading OTPs aloud) and **SIM-swapping**.
3. **"Does eKYC eliminate KYC risk? Discuss using the Risk-Shift Principle and recent RBI/UIDAI rules."** — State clearly: **No—it shifts risk!** Paper forgery and slow branch IPV give way to concentrated privacy/security risk and large-scale remote OTP fraud. Cite RBI's **Aug 2025 amendment** classifying OTP Aadhaar eKYC as non-face-to-face (triggering **EDD** caps/monitoring), **V-KYC** + secondary checks, and **UIDAI's** offline redesign—framing added friction as healthy adaptive balance rather than failure.
4. **"Explain why India's Aadhaar + UPI stack is a global DPI reference model, and evaluate it using the Dual-Lens Principle (including NPCI's 30% cap)."** — Clarify Aadhaar (identity utility, NOT a bank account; powers eKYC, Aadhaar Pay, DBT) + UPI (NPCI interoperable VPA rail killing closed-wallet friction, boosted by 2019 zero-MDR to 20–24B txns/month). Apply the **Dual-Lens Principle**: weigh inclusion, speed, and open innovation against privacy/centralization, **digital exclusion** (worn biometrics/poor signal), and app concentration (arguing both sides of NPCI's $30\%$ cap: systemic risk & cross-subsidy vs. UX efficiency & throttling).
5. **"In the Week 1 onboarding lab, what analytical traps would mislead a bank considering closing regional branches?"** — Point out four traps: (1) blindly using `df.dropna()` creates **selection bias** by deleting failed attempts; (2) looking only at aggregate bank completion rates hides **regional exclusion**; (3) confusing attempt-level rows with unique customers confuses retries with permanent **drop-off**; (4) ignoring skewed TAT (**median/IQR** vs. mean), channel-normalized rejection causes, unit CAC, and post-onboarding fraud/EDD compliance leads to premature, harmful branch closures.
