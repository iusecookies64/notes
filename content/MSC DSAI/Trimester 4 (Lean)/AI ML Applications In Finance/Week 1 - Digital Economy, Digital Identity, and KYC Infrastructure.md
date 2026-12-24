> [!info] Lean Exam Briefing
> **The Big Picture:** Before you can train a single ML model in finance, you have to understand the digital rails generating the data: how the digital economy turns banking into an always-on, unbundled platform game, how digital identity and KYC/eKYC verify strangers online, and how India's Aadhaar–UPI stack delivers massive inclusion alongside very real privacy, fraud, and exclusion trade-offs.
> **Read Time:** ~7 min | **Full Deep-Dive:** [Open Original Note](<../../Trimester 4/AI ML Applications In Finance/Week 1 - Digital Economy, Digital Identity, and KYC Infrastructure.md>)

# The Big Picture: What This Week Is Really About

Think about what makes **BFSI** (Banking, Financial Services, and Insurance) fundamentally different from predicting movie ratings or classifying cat photos. Every model output moves real money, gets poked by adversarial fraudsters, and answers to central banks and regulators. That means you can't just jump into Python and fit a classifier—you first need to understand the economic, legal, and technical plumbing that produces financial data in the first place.

Week 1 tells one tight, connected story in five acts. First, the **digital economy** flips banking on its head: branches give way to apps, startups peel apart traditional bank bundles, and data becomes the real product. Second, the moment you remove the physical branch counter, a terrifying question pops up—*who is on the other side of this screen?*—which drags us straight into **digital identity, MFA, and KYC/eKYC**. Third, opening an account isn't enough if money still takes days to move, so we look at **Aadhaar and UPI** as India's open **Digital Public Infrastructure (DPI)**—and apply a balanced lens to both its miracles and its risks. Fourth, we glance at how this sets up the rest of the **13-week course**. Finally, we step into a real analyst's shoes in the **experiential lab**, testing whether eKYC actually outperforms branch onboarding across *all* regions—or quietly locks some customers out.

---

# 1.1 The Digital Economy & Reshaping Banking

## Not Just "Banks With Computers"

An easy exam mistake is treating the **digital economy** as "any company that owns laptops." That describes the older **IT-enabled economy**, where computers were just helpful tools bolted onto paper-and-branch workflows. Back then, *initiating* a payment (dropping a cheque) was totally separate from **settlement** (actually moving the legal funds between banks), which dragged on across 1–3 business-day clearing queues.

In a true **digital economy**, digital infrastructure *is* the business—internet, mobile devices, data, and computing run production, distribution, and consumption end-to-end, $24/7$ (think e-commerce, gig apps, streaming, and digital banking).

| Dimension | IT-Enabled Economy (Legacy) | Digital Economy (Modern) |
| :--- | :--- | :--- |
| **Role of Tech** | Sidekick bolted onto analogue workflows | Core infrastructure running the activity |
| **Primary Process** | Paperwork, branches, manual touchpoints | End-to-end digital delivery |
| **Availability** | Branch hours and business-day settlement | Real-time, continuous, always-on |
| **Role of Data** | Passive bookkeeping byproduct | Standalone strategic asset |

Four structural traits explain why firm economics change completely here:

1. **Data as an Asset:** Banks do **financial intermediation**—collecting saver deposits and lending that pool to borrowers. Every cash flow matters (remember the overloaded banking terms: a **credit** to your deposit account is money *in*, like salary; a **debit** is money *out*, like rent). Continuous digital trails let banks price risk and pitch products with surgical precision.
2. **Network Effects:** Each new user or merchant makes the payment network more valuable for everyone already on it—fueling explosive growth, but also creating concentration headaches we'll revisit in Section 1.3.
3. **Platform-Based Models:** Instead of owning the whole supply chain, platforms match two sides (buyers/sellers, borrowers/lenders) and take a cut for facilitating the match.
4. **Always-On Delivery:** $24/7$ instant execution stops being a luxury perk and becomes the minimum expectation.

India rode this wave unusually fast thanks to two compounding forces: cheap mobile data (sparked by Reliance Jio's $2016$ 4G launch and budget smartphones) and open **payment rails**—the underlying clearing and settlement pipes that apps sit on top of. Rather than leaving users trapped inside private "walled gardens," India built shared government-backed **Digital Public Infrastructure (DPI)**.

## Three Shifts Restructuring Financial Services

Consider the source note's personal loan story: a salaried worker wants ₹$10\text{ lakh}$ at $11\%$ interest. Ten years ago, that meant visiting a branch with paper proofs, waiting for manual **underwriting** (verifying identity, income, debt, and repayment capacity), and waiting days or weeks for **disbursement** (releasing the cash). Today, if that borrower has a **salary account** (receiving regular employer payroll credits), the bank already sees their live cash flow, flashes a pre-approved offer inside the app, and disburses funds in $10$ minutes to an hour—or the same day.

That everyday loan captures **three massive shifts**:

### Shift 1: Branch-First to Digital-First
The mobile app is now the primary relationship, and the branch is the fallback. That opened the door for branchless **neobanks**, which dodge the heavy real-estate and staffing overhead of **incumbent** banks—slashing **Customer Acquisition Cost (CAC)** and **onboarding friction** (delays and paperwork that make applicants quit).

### Shift 2: Disintermediation
**Disintermediation** happens when digital players step right between a customer and their money, bypassing traditional bank touchpoints. Why does that hurt incumbents? Look at a bank's **balance sheet**: deposits are a *liability* (money owed back to you), while loans are an *asset* (earning future interest). Historically, banks pocketed the full **net interest spread**—say, paying $4\%$ on deposits, lending at $11\%$, and keeping the $7\%$ difference. *(Careful: financial "spread" means a gap between two rates, not statistical variance!)*

Through **unbundling** (peeling off high-margin verticals), **P2P lending platforms** match lenders and borrowers directly without a bank balance sheet, and **standalone payment apps** own daily customer engagement on top of bank rails. Banks still carry the compliance burden, yet they no longer automatically own the customer relationship.

### Shift 3: Data-Driven Personalization
Behavioral telemetry and ledger histories power two ML engines: **personalized product recommendations** (replacing cold sales calls) and **alternative data in credit decisioning**. Traditional **credit bureau scores** (CIBIL, Experian, Equifax) rely on formal borrowing history—meaning **thin-file** borrowers (students, first-time earners, small merchants) look *unscoreable*, not necessarily risky. Adding bill-payment consistency, cash-flow patterns, or telecom footprints widens the feature space and opens credit to people previously locked out.

## The Three-Way Competitive Landscape

Unbundling sparked a three-way showdown—though in reality, it often settles into layered **"coopetition,"** where banks supply the licensed balance sheet and compliance backbone while FinTechs or Big Tech own the sleek front-end interface.

| Competitor | Defining Setup | Core Edge |
| :--- | :--- | :--- |
| **Traditional Banks** | Licensed, full-service deposit and lending institutions | Regulatory trust, balance sheet, risk-management scale |
| **Focused FinTechs** | Venture-funded specialists unbundling one vertical | Product agility, sharp focus, slick UX |
| **Big Tech Platforms** | Tech giants *rebundling* finance into everyday apps | Huge user bases, constant engagement, cross-domain data |

---

# 1.2 Digital Identity, Access Control & KYC/eKYC

Once you close the branch counter, a new headache hits immediately: *how do you know the person tapping "Open Account" isn't a fraudster?* In finance, **digital identity**—the online representation of who you are—isn't just a convenience login. It's a legal prerequisite for binding contracts, stopping **synthetic identity** fraud (fake personas built to borrow and vanish), and holding accounts legally accountable.

It combines three attribute layers: **demographic** (name, DOB, address), **biometric** (fingerprint, face, iris), and **issued digital credentials** (cryptographic tokens tied to an official government registry).

## The Three Pillars of Access Control

Every secure financial session walks through three strict gates in order. Financial engineers separate them sharply because failures at each gate represent *different* crimes:

| Stage | Core Question | Typical Mechanism | What Goes Wrong If It Fails |
| :--- | :--- | :--- | :--- |
| **Identification** | *"Who do you claim to be?"* | Username, Customer ID, mobile number | Unverified claim recorded (no proof yet) |
| **Authentication** | *"Can you prove it?"* | Password/PIN, OTP, biometric scan | Attacker with stolen password/OTP breaks in |
| **Authorization** | *"What are you allowed to do?"* | Role permissions, account access, transfer limits | Logged-in junior accountant wires ₹$5\text{ crore}$ past a ₹$50{,}000$ ceiling |

Picture a net-banking login (or a teller withdrawal): typing your Customer ID *identifies* you (saying your account number); entering your password/OTP *authenticates* you (showing photo ID + matching signature); and being allowed to touch *only* your own account within transfer limits *authorizes* you (teller checks your balance and restrictions).

## Authentication Factors & The Social Engineering Loophole

Every proof belongs to one of three factor buckets, each with its own Achilles' heel:

- **Knowledge (*"something you know"*):** Password or PIN — vulnerable to guessing, leaks, and phishing.
- **Possession (*"something you have"*):** Registered phone or hardware token — vulnerable to theft or **SIM-swapping** (tricking a telecom carrier into porting your number onto a scammer's SIM to steal OTPs).
- **Inherence (*"something you are"*):** Fingerprint, face, or iris — vulnerable to sensor noise, worn fingerprints, or spoofing.

That's why regulators demand **Multi-Factor Authentication (MFA)**—mixing **two or more *distinct* factor categories**. Two passwords? Still *single*-factor (both are knowledge). A standard **UPI payment**, however, is genuine MFA: your registered phone/SIM (*possession*) plus your secret UPI PIN (*knowledge*).

> [!warning] Technical MFA Doesn't Stop Human Manipulation
> Even rock-solid OTP-based MFA gets shattered by **social engineering**. Scammers impersonate bank staff, scream urgency about a "blocked account" or "expired KYC," and trick victims—often elderly users—into reading the OTP out loud. Once the victim hands over the possession proof voluntarily, the system sees a perfectly valid login and drains the account.

## KYC, eKYC & The Risk-Shift Principle

MFA protects ongoing logins, but **Know Your Customer (KYC)** checks you *before* onboarding even finishes. Regulators enforce it with heavy fines for three jobs: (1) **identity verification** (tying every account to a real person), (2) **risk assessment** (flagging income mismatches, politically exposed persons, or **high-risk jurisdictions**), and (3) **financial crime defense** under **AML** (Anti-Money Laundering—stopping dirty cash from getting washed through formal accounts) and **CFT** (Countering the Financing of Terrorism). Strong front-door KYC also feeds downstream **RegTech** monitoring.

Traditional branch KYC meant photocopies plus manual **In-Person Verification (IPV)**—taking days and multiple visits. India eased the pain with **Central KYC (cKYC)** (a shared registry so you don't repeat paperwork across institutions), **Video KYC (V-KYC)** (live, recorded, geo-tagged video checks), and **eKYC** (checking directly against Aadhaar electronically).

| Dimension | Traditional Branch KYC | Electronic KYC (eKYC) |
| :--- | :--- | :--- |
| **Artifacts & Mode** | Paper copies + manual IPV | Digital DB check via biometrics or OTP |
| **Speed & Cost** | Days, multiple visits; high staff cost | Minutes, remote; drastically lower unit cost |
| **Inclusion** | High friction excludes remote/low-balance users | Makes low-balance & rural accounts viable |
| **Primary Risk** | Local human error, paper forgery | Scaled data privacy risk & remote social engineering |

Here's the crucial nuance exams love: **eKYC does NOT eliminate risk—it *shifts* risk.** Instead of localized forged photocopies, you now face concentrated database exposure and automated remote fraud. That's why regulators tightened the screws instead of pretending friction is always bad:

- **RBI August $2025$ Amendment:** Labels **OTP-based Aadhaar eKYC as non-face-to-face onboarding**, automatically triggering **Enhanced Due Diligence (EDD)**—tighter balance/transaction caps, extra checks, and closer monitoring.
- **Layered Safeguards & UIDAI Redesign:** Banks pair OTPs with secondary checks (like debit card details) and V-KYC for full online activation, while UIDAI is redesigning offline verification so residents don't have to reveal their Aadhaar number or read out OTPs.

Adding targeted friction back isn't eKYC "failing"—it's a healthy equilibrium between easy access and adversarial defense. And eKYC reaches far beyond banks: it powers **insurance** (higher policyholder conversion), **mutual funds & capital markets** (fast retail onboarding), and **telecom**—creating a self-reinforcing loop where an Aadhaar-verified SIM establishes the mobile number that then anchors OTPs, digital banking, and UPI. Together, these rails underpin RegTech and **Open Banking** (consent-based API data sharing).

---

# 1.3 Aadhaar, UPI & Digital Public Infrastructure (DPI)

Verifying who someone is gets them *in the door*. Next, they need to move money cheaply and instantly—without waiting for private apps to win a turf war. That's where India's two-layer **DPI** stack shines.

## Aadhaar: Foundational Identity (Not a Bank Account!)

**Aadhaar** is a unique $12$-digit resident ID issued by **UIDAI**, tied to biometric (fingerprints, iris) and demographic (name, address, DOB) records. **Crucial exam distinction:** Aadhaar is *not* a bank account, card, or currency—it holds zero money and settles zero payments. It's strictly a verification utility offering two distinct calls:

- **Aadhaar Authentication:** Returns a simple binary yes/no match.
- **Aadhaar eKYC:** With resident consent, returns a digitally signed packet of verified demographic data + photo to satisfy KYC laws.

Three major services ride on top: **Aadhaar-based eKYC** (paperless onboarding), **Aadhaar Pay** (cardless, phoneless biometric merchant payments for inclusion), and **Direct Benefit Transfer (DBT)** (welfare routed straight to verified bank accounts, cutting **welfare leakage** and **ghost beneficiaries**).

## UPI: Open, Real-Time Payment Rails

Launched on **August $25$, $2016$** and run by **NPCI** (a not-for-profit umbrella entity backed by the RBI and major banks), the **Unified Payments Interface (UPI)** sits on top of India's $24/7$ **IMPS** rail so people can transfer bank-to-bank without typing raw account numbers or $11$-character **IFSC** branch codes.

```mermaid
flowchart LR
    A["Aadhaar (UIDAI)\nIdentity & eKYC"] --> B["Verified Bank Account\nNo Branch Needed"]
    B --> C["Front-End PSP App\nVPA e.g. meera@okhdfcbank"]
    C --> D["NPCI Central Switch\nRoutes via IMPS Rails"]
    D --> E["Recipient Bank Ledger\nReal-Time Settlement"]
```

Its superpower is **interoperability by design**. Unlike **closed-loop wallets** (where cash stays trapped inside one vendor's app), *any* UPI app can pay *any* other UPI app or bank. That instantly killed the **two-sided coordination problem**—merchants and buyers no longer had to gamble on which wallet would win.

### Scale, Zero-MDR, and the $30\%$ Cap

Combined with cheap 4G data and post-COVID habits, UPI swept past cheques, **bank challans** (teller-stamped deposit slips), and many card swipes—hitting roughly **₹$29.82\text{ lakh crore}$ per month** (nearly ₹$30\text{ trillion}$), **$791\text{ million}$ daily** (**$20\text{–}24\text{ billion}$ monthly**) transactions, over **$13{,}000\times$ growth** since launch, and about **$49\%$ of global real-time payment volume**.

Two major policy decisions shaped that boom—and its controversies:

- **Zero-MDR Policy ($2019$):** Normally, card payments charge a **Merchant Discount Rate (MDR)**—on a ₹$1{,}000$ card purchase at $2\%$ MDR, the merchant gets ₹$980$ while ₹$20$ splits across the card network, issuing bank, and acquiring bank. Setting UPI MDR to zero (up to a ₹$1\text{ lakh}$ per-transaction cap, under ongoing policy review) let merchants keep the whole ₹$1{,}000$. That pulled volume away from Visa/MasterCard and bolstered India's domestic **RuPay** rail (also run by NPCI). *The catch?* Running $24/7$ switches for $20\text{–}24\text{ billion}$ monthly transactions is expensive—sparking debate over sustainable fees while keeping small-ticket payments up to ₹$2{,}000$ exempt.
- **NPCI's $30\%$ Market Share Cap:** Open rails didn't stop front-end volume from piling into a few giants (like PhonePe and Google Pay). To cap concentration, NPCI limited any single third-party app to **$30\%$** of UPI volume.
  - *For the cap:* Cuts single-point-of-failure **systemic risk** (one outage shouldn't freeze the economy) and stops global giants from using **cross-subsidization** (funding free payments with ad/cloud profits) to crush domestic FinTechs.
  - *Against the cap:* Punishes apps that simply built better UX/reliability and forces artificial throttling that can hurt users.

## The DPI Reference Model & The Dual-Lens Principle

Put Aadhaar + UPI together and you get a modular stack (like TCP/IP): **Aadhaar** deletes account-opening friction, **UPI** deletes transaction friction, and private innovators build on open APIs instead of rebuilding silos. That's why India's **DPI** serves as a global reference model.

Still, never write a one-sided cheerleader essay—or a purely cynical rant. Notice the **digital exclusion risk** (a real-world version of statistical *coverage bias*): if access demands connectivity, a linked phone, and clean fingerprints, manual laborers with worn fingerprints or offline citizens get shut out.

| Genuine Transformational Benefits | Genuine Ongoing Trade-Offs & Risks |
| :--- | :--- |
| **National-scale inclusion:** Brings hundreds of millions into formal finance | **Privacy & centralization:** Centralized biometric stores heighten misuse/data risk |
| **Speed & cost collapse:** Minutes to onboard; zero-cost instant settlement | **Digital exclusion:** Poor connectivity, unlinked SIMs, biometric failures lock people out |
| **Open innovation:** Startups & banks share one interoperable rail | **Concentration & fraud:** Huge scale concentrates outages and draws social engineering |

> [!note] The Practitioner's Dual-Lens Principle
> Every big financial tech or AI system carries **real breakthroughs** and **real structural risks at the same time**—they don't cancel each other out. Strong exam answers always articulate *both*.

---

# 1.4 Where the Course Goes Next

Zooming out briefly, every week follows the same rhythm: short **recorded videos** (early week), a non-repetitive ~1-hour **live session** (late week, for fresh updates and deeper Q&A), and a **hands-on coding lab**—paired with low-stakes **formative** quizzes plus graded **summative** quizzes, a take-home assignment, and exams anchored in the labs. (Take conceptual questions to live sessions and technical setup bugs to support promptly.)

| Phase | Weeks | What You Build |
| :--- | :--- | :--- |
| **1. Digital Foundations** | Week $1$ | Digital economy, identity, MFA, KYC/eKYC, Aadhaar & UPI (DPI) |
| **2. Infrastructure & Disruption** | Weeks $2\text{–}4$ | Cloud, big data & blockchain at scale; AI disruption in **asset servicing** (custody, dividends, fund accounting), **capital markets**, **investment management**, and insurance |
| **3. Data Engineering** | Week $5$ | Financial data sourcing, quality audits, governance, first pipeline |
| **4. Applied AI/ML & Capstone** | Weeks $6\text{–}13$ | **Credit risk scorecards** (predicting **default**—failing to repay debt on time, *not* a CS default value!), fraud detection, forecasting, text mining, GenAI/LLMs, RegTech, Open Banking, and Capstone |

---

# 1.5 Lab Case Study: eKYC vs. Branch Onboarding

The Week 1 lab (`Week1_ELC_Starter.ipynb`) puts Week 1's big tension under a microscope. You play a Data Analyst at a mid-sized Indian bank that ran **Aadhaar eKYC** and **branch KYC** side by side for $12$ months across **$3$ regions**. The **Head of Operations** wants to know: *should we phase out branches in some (or all) regions?*

The raw log (`onboarding_attempts.csv` + `data_dictionary.md`) hides two classic real-world traps before you even compute a metric:

1. **Attempt-level vs. Customer-level rows:** `attempt_id` counts *attempts*, not unique people. If a rural applicant fails twice and succeeds on try #3, attempt completion looks like $33.3\%$ even though the bank *won* that customer—whereas one failed attempt followed by quitting is permanent **drop-off**.
2. **System-merge messiness:** Stitching legacy branch exports with mobile logs produces mixed date formats (`attempt_date`), duplicate IDs, and bogus durations (`time_to_complete_minutes` ≤ 0 or extreme outliers from timeouts/clock skew).

## The Six-Step Analytical Flow (In Plain English)

1. **Load & Inspect:** Check shape, column types, sample rows, and raw summaries before touching anything.
2. **Audit Data Quality (No Blind `dropna()`!):** Separate exact duplicates from conflicting IDs; parse mixed date strings safely (watching for unintended `NaT`s); flag non-positive/extreme durations; and **check missingness by channel and region**. Rejected attempts *legitimately* have no completion duration, and successful ones have no `rejection_reason`—so running `df.dropna()` silently erases failures and fakes a sky-high success rate!
3. **Stratified Completion Rate:** Measure overall rates *and* split by channel $\times$ region so booming metro eKYC doesn't hide struggling rural regions:
   $$
   \text{Completion Rate}_{c,r} = \frac{\text{Completed Onboarding Attempts in Channel } c \text{ and Region } r}{\text{Total Onboarding Attempts in Channel } c \text{ and Region } r}
   $$
   *In plain English, out of every attempt started in a given channel and region, what fraction actually ended in a verified account?*
4. **Turnaround Time (TAT):** Filter to *completed* attempts with valid positive durations (never let speed cleanup shrink your completion-rate denominator!). Because digital times are fast and manual/retry tails stretch long (right-skewed), report **median + $\text{IQR}$ ($Q_3 - Q_1$)** for typical customer wait and predictability, *plus* **mean** for total staffing/capacity load.
5. **Channel-Normalized Rejection Breakdown:** Raw failure counts mislead when volumes differ, so normalize within each channel's failures:
   $$
   \text{Rejection Share}_{k \mid c} = \frac{\text{Failed Attempts with Reason } k \text{ in Channel } c}{\text{Total Failed Attempts in Channel } c} \times 100\%
   $$
   *In plain English, when channel $c$ fails, what percentage of the time is reason $k$ to blame?* This separates **fixable UX/ops bugs** (OTP timeouts, retryable glitches) from **structural access barriers** (missing linked mobile, weak connectivity) and branch paperwork errors.
6. **Executive Memo ($150\text{–}250$ words):** Recommend *where* to phase out branches (all, targeted regions, or nowhere yet), back it with completion + equity + TAT + rejection evidence, state your **confidence level & caveats**, and spell out **falsification criteria**—specifically missing business data like **unit cost per onboarded customer**, retry vs. drop-off rates, demographics, and **post-onboarding fraud/compliance error rates**.

> [!summary] Week 1 in One Breath
> Digital rails turn banking into an always-on, unbundled data game; digital identity, MFA, and KYC/eKYC keep remote finance legal; Aadhaar + UPI pair up as open DPI that demands dual-lens judgment; and the lab proves you should never close branches on averages alone without checking regional equity and data quality.

---

# Exam Cheat Sheet: Key Points to Write

## Key Terms & Plain-English Meanings

| Term / Acronym | Plain-English Meaning |
| :--- | :--- |
| **BFSI** | Banking, Financial Services, and Insurance — regulated sector spanning deposits, loans, payments, investments, insurance |
| **Settlement vs. Initiation** | Starting a payment instruction vs. legally moving actual funds between banks |
| **Disintermediation & Unbundling** | New digital players stepping between customer and bank, peeling off single verticals (payments, P2P loans) |
| **Thin-File Borrower** | Person/small merchant with little formal credit bureau history — unscoreable, not necessarily high-risk |
| **Net Interest Spread** | Gap between lending rate and deposit rate (not statistical variance/dispersion) |
| **Synthetic Identity** | Fabricated persona stitched together to obtain and default on credit |
| **SIM-Swapping** | Tricking a carrier to port a victim's number onto an attacker's SIM to intercept OTPs |
| **MFA (3 Factors)** | Requiring 2+ *distinct* factor types: Knowledge (know), Possession (have), Inherence (are) |
| **KYC / eKYC / cKYC / V-KYC** | Pre-onboarding identity + risk check; Aadhaar-digital, shared central registry, live geo-tagged video |
| **AML / CFT / EDD** | Anti-Money Laundering / Countering Terrorism Financing / Enhanced Due Diligence (stricter checks for non-face-to-face onboarding) |
| **DPI** | Shared, publicly backed digital rails (Aadhaar + UPI) enabling open private/public innovation |
| **VPA / IFSC / IMPS** | Human-readable UPI alias (`name@bank`) / $11$-char branch code / $24/7$ interbank rail under UPI |
| **MDR & Zero-MDR** | Merchant percentage fee on digital payments; zero on UPI (up to ₹$1\text{ lakh}$ cap, policy debate ongoing) |
| **DBT & Ghost Beneficiaries** | Direct welfare deposits cutting intermediary leakage and fake/deceased recipients |
| **TAT & IQR** | Turnaround Time (completion duration) & Interquartile Range ($Q_3 - Q_1$) for skewed times |

## If Asked in the Exam

1. **Contrast the IT-enabled vs. digital economy, and explain how banking changed.**
   Hit the 4 traits (data as asset, network effects, platforms, $24/7$), the 3 shifts (digital-first/neobanks, disintermediation/unbundling vs. bank balance sheet spread, personalization + alternative data for thin-file borrowers), and the 3-way landscape (*coopetition*).
2. **Walk through Identification vs. Authentication vs. Authorization + MFA.**
   Use the 3 questions (*claim*, *prove*, *allowed actions*), net-banking/UPI examples, why two passwords ≠ MFA, and how **social engineering** and **SIM-swapping** break OTP setups.
3. **Evaluate eKYC vs. traditional KYC (including recent RBI/UIDAI rules).**
   Contrast speed, cost, IPV, inclusion, and hit the **Risk-Shift Principle** (not zero risk!). Cite **RBI's August $2025$ amendment** (OTP eKYC = non-face-to-face $\to$ EDD), V-KYC, secondary checks, and UIDAI's offline redesign—framing friction as adaptive balance.
4. **Analyze India's Aadhaar–UPI DPI stack (benefits, MDR, $30\%$ cap, trade-offs).**
   Clarify Aadhaar is *not* a bank account (authentication yes/no vs. eKYC packet); trace UPI interoperability vs. closed-loop wallets + solving two-sided coordination; discuss zero-MDR economics (Visa/MasterCard vs. RuPay, cost sustainability) and *both sides* of NPCI's $30\%$ cap; close with the **Dual-Lens Principle** (inclusion/speed/innovation vs. privacy/exclusion/concentration/fraud).
5. **Design a fair eKYC vs. branch evaluation (Lab scenario).**
   Cover attempt-level vs. customer-level retries, avoiding silent selection bias from `dropna()`, stratifying completion rates by channel $\times$ region, reporting median/IQR *and* mean for skewed TAT, channel-normalized rejection shares (fixable UX vs. structural exclusion), and falsification criteria (unit cost, post-onboarding fraud/compliance).

## Common Traps to Avoid

- **Trap 1 — Saying "eKYC eliminates KYC risk":** Wrong! It *shifts* localized paper/human errors into scaled privacy exposure and remote social engineering.
- **Trap 2 — Calling Aadhaar a bank account or payment instrument:** Aadhaar holds no money and settles nothing—it only verifies identity (binary auth or signed eKYC attributes).
- **Trap 3 — Calling two passwords "MFA":** Both are *knowledge* factors, so that's still single-factor authentication.
- **Trap 4 — Dropping nulls blindly or averaging across regions:** `df.dropna()` wipes out failed/rejected rows and inflates completion rates, while bank-wide averages let metro eKYC hide rural exclusion.
