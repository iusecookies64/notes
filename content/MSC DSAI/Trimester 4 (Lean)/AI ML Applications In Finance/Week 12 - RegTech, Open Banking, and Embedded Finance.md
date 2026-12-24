> [!info] Lean Exam Briefing
> **The Big Picture:** Week 12 zooms out from building isolated models to the legal, data-sharing, and distribution perimeter that decides whether financial AI can actually run in production—covering compliance automation (RegTech & AML/KYC), consented data sharing (Open Banking, PSD2, India's AA), invisible banking (Bank 4.0 & Embedded Finance), and a realistic capacity-constrained AML lab at Sahyadri Bank.
> **Read Time:** ~7 min | **Full Deep-Dive:** [Open Original Note](<../../Trimester 4/AI ML Applications In Finance/Week 12 - RegTech, Open Banking, and Embedded Finance.md>)

# The Big Picture: What This Week Is Really About

Think of Weeks 6–11 as learning how to build really good engines: leakage-free evaluation (Week 6), interpretable credit scorecards (Week 7), real-time fraud detectors (Week 8), temporal forecasters (Week 9), financial text mining (Week 10), and auditable generative AI (Week 11). Week 12 asks a different, tougher question: **how do you actually put those engines on the road inside a heavily regulated, fast-moving financial system?** It closes the loop right back to Week 1's digital identity (KYC) and Digital Public Infrastructure (DPI).

The chapter follows a clean, connected story arc across four acts. First, it looks *inside* the bank's walls: banks can't survive on manual compliance anymore, so **RegTech** and **AML/KYC** automate crime surveillance under strict legal accountability. Once you see how compliance guards the perimeter, the second act opens the walls *between* institutions: **Open Banking** replaces risky password-sharing ("screen scraping") with secure, customer-consented APIs—governed differently in the EU, UK, US, and India—and expands toward **Open Finance**.

Once regulated APIs free financial data and capabilities from physical branches and standalone bank apps, banking itself dissolves into everyday apps—ride-hailing payouts, checkout credit, cloud-native neobanks. That third act (**Bank 4.0 & Embedded Finance**) culminates in a full 12-week course synthesis. Finally, the fourth act puts you in the analyst's chair at **Sahyadri Bank**, discovering firsthand why static AML rules flood investigators, how learning only from past alerts quietly breeds **selection bias**, and how a hybrid **triage + exploration** queue paired with explainable reason codes saves the day.

---

# 12.1 RegTech, AML, and KYC Monitoring

Every bank operates under a charter tied to binding **statutory rules** across every **jurisdiction** (legal territory) where it does business. Processing tens of millions of transfers a day and thousands of weekly account openings makes manual compliance impossible. Enter **RegTech** (*Regulatory Technology*): software, ML, text mining, and generative AI that help regulated firms meet statutory obligations accurately and scalably. (Its regulatory mirror image is **SupTech**, *Supervisory Technology*—the analytics regulators themselves use to supervise banks.)

## Why RegTech Became Mandatory—and How It's Justified

Three structural pressures pushed RegTech from "nice to have" to survival gear:

1. **Post-2008 regulatory complexity:** After the 2008 crisis, banks had to continuously prove capital adequacy, risk exposure tracking, and illicit-flow surveillance across every product line.
2. **Transaction volume scaling:** Instant payment rails like India's **Unified Payments Interface (UPI)** settle real-time transfers at volumes orders of magnitude beyond human inspection.
3. **Escalating enforcement penalties:** Slipping up triggers formal **enforcement actions** (public censure, business restrictions, or massive fines), with global AML penalties routinely hitting hundreds of millions or billions of dollars.

In practice, RegTech clusters into four domains that directly recycle earlier course modules:

| RegTech Category | Core Compliance Job | Earlier Course Link |
|---|---|---|
| **Transaction Monitoring** | Flag transfers and account behaviors pointing to money laundering or financial crime | Module 8 fraud (stream anomaly, velocity, graph features) |
| **Regulatory Reporting Automation** | Compile and submit mandatory supervisory filings with fewer manual errors | Module 10 text mining & Module 11 GenAI (parsing/drafting) |
| **Identity Verification & KYC** | Automate onboarding identity checks and due diligence | Module 1 digital identity (eKYC & VKYC) |
| **Regulatory Change Management** | Track new circulars across jurisdictions and map clauses to internal policies (e.g., parsing a $150$-page digital-lending circular) | Module 10 text mining & Module 11 GenAI |

There's a classic internal budget wrinkle here: lending desks are **revenue centers** (they earn interest and fees), while compliance is usually budgeted as a defensive **cost center**. That creates funding friction. Strong RegTech business cases reframe the spend around three measurable wins: **manual review hours eliminated**, **false positive reduction** (freeing existing investigators for real risk without hiring linearly), and **regulatory fines avoided**.

## The Money-Laundering Lifecycle & Perpetual KYC

The hardest, biggest RegTech job is catching **money laundering**—routing illicit proceeds through legitimate rails so criminal cash looks clean. Standard frameworks break it into three stages:

1. **Placement:** Sneaking dirty cash into the formal banking system. Criminals dodge cash-reporting thresholds via **structuring** (also called **smurfing**)—splitting a big sum into smaller deposits below the trigger across days or branches. *(Watch the wording: in AML, structuring is a crime, not data engineering!)*
2. **Layering:** Shuffling placed money through messy multi-hop transfers to break the audit trail—using **mule accounts** (third-party transit pipes), **shell companies** (registered firms with no real operations), **rapid pass-through** (money enters and exits almost immediately), and **round-tripping** (cycling funds offshore and back to look like legitimate foreign capital).
3. **Integration:** Spending the disguised money back in the legitimate economy via luxury assets, fake consulting invoices, or cash-intensive fronts.

Picture $\text{₹}40{,}00{,}000$ in illicit cash: ten couriers deposit $\text{₹}95{,}000$ each to stay under a $\text{₹}1{,}00{,}000$ trigger (**placement/structuring**), those accounts wire $95\%$ straight out within hours to a shell trading firm (**layering/rapid pass-through**), and the firm buys commercial real estate or pays a director's salary (**integration**).

To catch this, banks run a continuous **perpetual KYC (pKYC)** lifecycle rather than a one-time onboarding check:

- **Verify at Onboarding (KYC):** Authenticate identity (eKYC/VKYC) and run **due diligence**—checking beneficial ownership and **Politically Exposed Person (PEP)** status (senior public officials or close associates with elevated bribery/corruption risk).
- **Establish a Behavioral Baseline (KYC):** Record expected normal activity, like a salaried employee's income or a merchant's **declared monthly turnover**.
- **Monitor Continuously for Deviation (AML):** Compare live transactions to that baseline and file confidential **Suspicious Activity Reports (SARs)**—called **Suspicious Transaction Reports (STRs)** in India—with the national **Financial Intelligence Unit (FIU)** (such as **FIU-IND** or US **FinCEN**). Strict **anti-tipping-off laws** make it illegal to tell the customer they're being investigated or that a SAR/STR was filed.

## How ML Helps—and Why AML Is Brutally Hard

AML modeling adapts Module 8's fraud engineering through three pillars: **velocity features** (rolling spikes vs. baselines—e.g., $\text{₹}20{,}000$/month declared vs. $\text{₹}8{,}00{,}000$ weekly cash deposits), **network-based features** (graph topologies like $20$ unrelated senders funneling into $1$ hub account paying $1$ beneficiary), and a **hybrid supervised + unsupervised** setup (supervised models spot known laundering **typologies**; unsupervised detectors catch novel patterns with no past labels).

> [!warning] Three Headaches Unique to AML
> 1. **Extreme false positives (alert fatigue):** Legacy rule engines routinely exceed $90\%$ false positive rates (often $>95\%$), drowning genuine criminals in benign **alert flooding**.
> 2. **Long-horizon adversarial adaptation:** Unlike card thieves who drain a card in minutes, launderers patiently space and size transfers over months to sneak under short-term thresholds.
> 3. **Cross-jurisdictional complexity:** Global banks must juggle conflicting cash thresholds, SAR/STR deadlines, privacy laws, and definitions of "suspicious" across borders.

Because false positive rates exceed $90\%$ and regulators demand auditable hard triggers for statutory red flags, banks don't replace rules with black-box automation or auto-freeze accounts. Instead, ML acts as **human-in-the-loop alert prioritization (triage)**: ranking flagged accounts so limited investigator hours hit the riskiest cases first. And because missing a real laundering ring carries catastrophic fines and criminal liability, AML deliberately tilts toward **high recall**—accepting lower precision and more review noise.

## Sanctions Screening: A Matching Problem, Not Behavior

Don't confuse behavioral AML with **sanctions screening**. Sanctions screening checks customers and payment **counterparties** against government **watchlists** and **sanctions lists** (legally binding bans, asset freezes, and transaction prohibitions enforced by bodies like the UN or US OFAC). Instead of analyzing spending history, it's a **Module 10 NLP fuzzy-matching problem** grappling with **transliterations** (Arabic, Cyrillic, Chinese, or Devanagari names spelled multiple ways in Latin script), token swaps, abbreviations, and typos.

Set the similarity threshold too **strict** (flagging weak matches) and common surnames bury analysts in false alarms (low precision). Set it too **loose** (demanding near-exact matches) and a typo or alternate spelling slips a sanctioned entity past the gate (low recall), triggering strict-liability legal violations.

---

# 12.2 Open Banking, APIs, and Global Regulatory Frameworks

Once you lock down compliance *inside* the bank, a second shift hits the data *between* institutions. Historically, banks treated customer ledgers as locked silos—forcing you to export PDF statements just to apply for an external loan or budgeting app. **Open banking** hands data agency back to the customer by letting banks share financial data and specific banking functions with authorized third parties under explicit consent.

## Breaking Open the Bank Silo: Secure APIs vs. Screen Scraping

Open banking runs on standardized **Application Programming Interfaces (APIs)**, which finally killed off **screen scraping**—the legacy hack where you handed your real online-banking username and password to a bot that impersonated you and parsed private HTML pages. *(Again, mind the domain difference: this isn't scraping public web pages in data science!)*

| Dimension | Legacy Screen Scraping | Open Banking Secure APIs |
|---|---|---|
| **Authentication** | Customer surrenders live username & password | Bank authenticates customer and issues scoped token; credentials stay private |
| **Access Scope** | Unbounded, all-or-nothing full portal login | Granular, restricted to consented endpoints and fields |
| **Bank Visibility** | Bots mimic real user sessions, blinding fraud telemetry | Bank verifies third party and logs consented API calls |
| **Revocability** | Must change banking password to cut access | Revoke a single provider's token in a permission dashboard |

Screen scraping was a ticking security bomb: storing raw passwords created juicy breach targets, broke bank fraud telemetry by disguising bots as humans, and shattered whenever portal HTML changed.

With secure APIs, everybody gets something useful: **customers** gain fairer credit access (e.g., a freelancer with no traditional **credit bureau file** can share live **cash flows** as Module 7 alternative data); **fintech challengers** can build lending, budgeting, or payment tools without spending years pursuing a full **banking license**; and **incumbent banks** gain cross-bank visibility into external accounts.

The trade-off? Connecting to more third parties widens the **security attack surface**—a breach at an accredited app can leak data pulled from an untouched bank. Open banking reins that in with two controls: mandatory **standardized security protocols** (accreditation, cryptographic auth, encryption) and **explicit, granular, time-limited, revocable consent** (say, $90$-day read-only access with no payment rights). That operationalizes **data minimization**: sharing only the minimum data needed for that specific purpose and window.

## Four Global Playbooks—and the Move to Open Finance

Because incumbents treated customer ledgers as a competitive moat, APIs alone rarely triggered voluntary sharing—regulation had to force the door open. Here is how four major regions approached it:

| Region / Framework | Philosophy | Key Mechanism & Roles |
|---|---|---|
| **EU — PSD2** (effective 2018) | Mandatory & prescriptive | Compels banks to expose APIs to **AISPs** (read-only access) and **PISPs** (direct bank-to-bank payment initiation), protected by **Strong Customer Authentication (SCA)** (2+ independent factors) |
| **United Kingdom** | Mandatory (targeted) | Requires standardized open APIs specifically from the largest incumbent retail banks to spark competition |
| **United States** | Market-driven & voluntary | Built on voluntary industry standards and bilateral commercial deals rather than a single federal mandate |
| **India — Account Aggregator (AA)** | DPI intermediary model | Licensed, **data-blind** AAs manage digital **consent artifacts** and route end-to-end encrypted data between **FIPs** and **FIUs**, avoiding $N \times M$ bilateral API tangles |

```mermaid
flowchart LR
    FIP["FIP (Bank / Insurer / Tax)"] -- "End-to-End Encrypted Data" --> AA["Account Aggregator (Data-Blind)"]
    AA -- "Encrypted Packet Only" --> FIU["FIU (Lender / Wealth App)"]
    Customer["Customer"] -- "Signs Consent Artifact" --> AA
```

> [!warning] Acronym Trap: "FIU" Means Two Different Things!
> - In **AML compliance (12.1):** **FIU** = *Financial Intelligence Unit* (the national government agency—e.g., FIU-IND or FinCEN—receiving SARs/STRs).
> - In **India's Account Aggregator (12.2):** **FIU** = *Financial Information User* (a regulated commercial institution consuming consented data from an FIP).

Notice the natural next step: initial open banking covered only **payment accounts** (checking and savings). **Open finance** extends the exact same consented API rules across the full balance sheet—**insurance policies**, **investments & wealth portfolios**, **pensions & retirement accounts**, and **mortgages/broader loans**. For financial AI/ML, that's huge: credit scoring (Module 7), fraud detection (Module 8), and forecasting (Module 9) stop flying blind with single-bank snapshots and get full, consented cross-product features.

---

# 12.3 Bank 4.0, Embedded Finance, and Course Synthesis

Once open APIs unbundle banking data and rails from physical branches and bank-owned apps, distribution transforms across both **retail finance** (consumer savings, personal credit, payments) and **commercial finance** (working capital, payroll, merchant settlement).

## From Branches to Invisible Banking

Banking distribution evolved through four eras:

| Stage | Primary Channel | Core Experience |
|---|---|---|
| **Bank 1.0** | Physical branches | In-person visits for every transaction and bit of advice |
| **Bank 2.0** | Online web portals | Browser banking copying branch workflows onto a screen |
| **Bank 3.0** | Mobile-first apps | Dedicated banking smartphone apps as the main interface |
| **Bank 4.0** | Embedded & invisible contexts | Financial services woven inside non-financial apps at the point of need |

That invisible ideal is **embedded finance**: dropping payments, instant payouts, lending, insurance, or advice directly into a non-financial platform—like a ride-hailing app sending **instant driver payouts** (skipping multi-day settlements) or an e-commerce checkout offering **Buy Now, Pay Later (BNPL)** installments without redirecting to a bank portal.

Under the hood, embedded finance runs on **Banking-as-a-Service (BaaS)**. A licensed **sponsor bank** exposes regulated core capabilities (ledgers, rails, card issuance, compliance screening) over APIs to a non-bank platform. The platform owns the front-end experience; the sponsor bank holds the charter, guards the funds, and carries legal accountability inside the **regulatory perimeter** (the statutory boundary defining what regulators supervise).

In Bank 4.0, your earlier ML modules don't vanish—they just speed up and disappear into the background:
- **Real-time embedded credit scoring (Modules 7 & 8):** Instant checkout **underwriting** runs Module 7 scorecards under Module 8 millisecond latency.
- **Continuous background fraud (Module 8):** Silent scoring guards one-tap checkouts and instant payouts.
- **Personalized embedded advice (Module 11):** GenAI delivers context-aware nudges inside consumer apps.
- **Invisible, high-speed compliance (Module 12):** Embedded distribution never relaxes law—KYC, sanctions screening, and AML still have to run instantaneously without annoying genuine users.

Meanwhile, **neobanks**—branchless, digital-only banks built natively on cloud infrastructure (Module 2) rather than creaky, batch-oriented **legacy mainframes**—iterate way faster than incumbents. Their trade-off? No physical branches for cash or in-person help, and no decades of **brand equity** (accumulated reputation and trust—distinct from finance's core meaning of *equity* as ownership value). Even in Bank 4.0, automation handles routine speed while **human advisors remain essential** for high-stakes, complex choices like mortgages, retirement planning, and commercial loan structuring.

## Tying Together All 12 Weeks

Step back and the whole semester clicks into a six-layer stack:
1. **Foundations (Modules 1–2):** eKYC/VKYC, DPI (UPI), cloud, big data, blockchain.
2. **Industry Disruption (Modules 3–4):** Asset servicing, capital markets, investment management, insurance.
3. **Data & Core ML (Modules 5–6):** Data quality audits, split discipline, leakage prevention, precision–recall, interpretability.
4. **End-to-End Financial ML (Modules 7–10):** Credit scorecards, real-time fraud, time-series forecasting, financial text mining.
5. **Generative AI (Module 11):** Auditable LLM drafting and prompt-testing controls.
6. **Regulatory & Ecosystem Perimeter (Module 12):** RegTech, AML/KYC, Open Banking/PSD2/AA, and Bank 4.0.

Two cross-cutting themes tie every single module together:
- **Theme 1 — Interpretability + Human-in-the-Loop Judgment:** ML augments accountability rather than replacing it (Module 6 complexity trade-offs → Module 7 points-based scorecards → Module 8 decline reason codes → Module 11 GenAI oversight → Module 12 AML triage for human investigators).
- **Theme 2 — Honest, Hindsight-Free Validation:** Strictly separate decision-time observables from post-outcome hindsight (Module 6 clean splits → Module 7 resampling discipline → Module 9 walk-forward validation against **backtest overfitting** → Module 11 systematic prompt evaluation).

When tools and laws change next year, four **invariant practitioner questions** stay constant: (1) *What are we actually predicting or generating, and does the metric match operational constraints?* (2) *What does honest, leakage-free validation require?* (3) *Where must human judgment stay in the loop?* (4) *What evidence would make a regulator or skeptical reviewer trust this system?*

---

# 12.4 The Sahyadri Bank Lab: Catching What the Rules Miss

The Week 12 lab (`Week12_ELC_Starter.ipynb`) brings Section 12.1 and Theme 1 & 2 straight into code at **Sahyadri Bank** (a synthetic Indian bank dataset; remember $\text{₹}1{,}00{,}000 = 1\text{ lakh}$, $\text{₹}7{,}00{,}000 = 7\text{ lakh}$). Investigators can review **only $5\%$ of customers per cycle**, while legacy deterministic rules (`R1`–`R4`) bury them in false positives. The **Chief Compliance Officer (CCO)** wants answers on rule efficacy, ML ranking lift, rule blind spots/selection bias, and an auditable hybrid queue design.

## The Setup, the Data, and the Feature Toolkit

Three CSVs cover a $90$-day ($3$-month) window: `customers.csv` ($2{,}400$ customers with segment and KYC `declared_monthly_turnover`), `transactions.csv` ($\approx 178{,}000$ transactions), and `labels.csv` (a complete retrospective senior-investigator audit with `confirmed_suspicious` and `case_type`). Note the banking-ledger convention: **`credit`** = money flowing *in*, **`debit`** = money flowing *out*.

> [!note] Why Complete Labels Are a Lab Luxury
> In real banking, confirmed outcomes exist *only* for alerted and investigated accounts (just like reject-inference censoring in Week 7). The lab includes full `labels.csv` purely so you can compare an idealized **all-labels oracle** against a realistic **alerted-labels-only model** and measure selection bias directly.

The helper `build_features` rolls transactions into $15$ customer-level features (`FEATURES`) across four groups:
- **Activity & cash volume** (counts, totals, maxes, `small_credit_count` $< \text{₹}50{,}000$).
- **Structuring band:** `n_band_dep` counts cash deposits in $[\text{₹}55{,}000,\; \text{₹}1{,}00{,}000)$ probing just below the ₹1 lakh trigger.
- **Network structure:** unique senders/recipients and `fan_ratio` (adding $1$ to avoid zero division—high values spot **fan-in collection hubs** funneling to few controllers).
- **KYC & flow ratios:** `credit_to_declared` ($90$-day credits vs. $3 \times \text{declared\_monthly\_turnover}$), `cash_share_credit`, and `retention` (clipped to $[-1, 1]$—values near $0$ flag **pass-through/mule** pipes).

Because monetary and count features span huge scales, only **Logistic Regression** applies `np.log1p` to an $8$-feature `LOG_FEATURES` subset before `StandardScaler` (stopping big commercial accounts from hijacking linear weights). `HistGradientBoostingClassifier` runs on raw features because tree splits don't care about strictly monotonic transforms.

## The 7-Step Story: Rules Fail, ML Lifts, and Selection Bias Bites

- **Step 1 (Exploratory Profiling):** Join all three tables and compare mean features across normal customers vs. each `case_type` to see which typologies jump out—and which stealthy `case_type` blends right into normal averages.
- **Step 2 (Legacy Rules `R1`–`R4`):** Customer is alerted if any one rule fires:

| Rule | Typology | Trigger Condition |
|---|---|---|
| **R1** | Large cash | Single cash deposit $\ge \text{₹}7{,}00{,}000$ |
| **R2** | Structuring | $\ge 5$ cash deposits in $[\text{₹}90{,}000,\; \text{₹}99{,}999]$ within any sliding $7$-day ($168$-hour) window |
| **R3** | Rapid pass-through | $\ge 3$ credits $\ge \text{₹}2{,}00{,}000$, each followed within $24$ hours by debits $\ge 90\%$ of that credit |
| **R4** | Turnover deviation | Credits in any fixed $30$-day block ($0\text{--}29$, $30\text{--}59$, $60\text{--}89$) $> 3\times$ `declared_monthly_turnover` |

  Here **precision** = investigator efficiency (true cases per opened alert), and **recall** = regulatory coverage (fraction of true launderers caught). Cash-heavy merchants or growing businesses with stale KYC turnover easily trip false alarms.
- **Step 3 (Threshold Sweep):** Holding `R1`/`R3` fixed, sweeping `R2`'s lower band down ($\{\text{₹}90\text{k}, \text{₹}80\text{k}, \text{₹}70\text{k}, \text{₹}60\text{k}, \text{₹}50\text{k}\}$) and `R4`'s multiple ($\{2, 3, 4, 6\}$) tests whether static tuning can ever hit $>80\%$ recall inside the $5\%$ cap. Spoiler from the design: adaptive structurers sit right outside static bands, so widening rules just explodes false alerts.
- **Step 4 (Capacity-Constrained All-Labels Benchmark):** On a $60/40$ stratified split with test capacity $\text{CAP} = \lfloor 0.05 \times N_{\text{test}} \rfloor$, fit both `HistGradientBoostingClassifier` (`max_iter=150, learning_rate=0.08`) and balanced `LogisticRegression` (`max_iter=5000, class_weight="balanced"`) using *all* training labels. Score via `PR-AUC` and `capacity_metrics` (`Found@n`, `Recall@n`, `Precision@n`), and compare against reviewing unranked legacy alerts at random:

$$
\mathbb{E}[\text{Found}_{\text{rules}}] = \text{TP}_{\text{alerts}} \times \min\!\left(1,\; \frac{\text{CAP}}{N_{\text{alerts}}}\right)
$$

*In plain English:* if rules flood more alerts than investigators can open ($N_{\text{alerts}} > \text{CAP}$), the fraction $\text{CAP}/N_{\text{alerts}}$ acts as a **dilution factor**—forcing investigators to randomly discard real criminals trapped inside the noise.

- **Step 5 (Diagnosing Selection Bias):** Now face reality—retrain `HistGradientBoostingClassifier` using **only rule-alerted training customers**. When you test it on both alerted and never-alerted suspicious cases, **legacy rule blind spots become ML blind spots**: the model never saw unalerted typologies in training, so its recall collapses on them.

## Hybrid Queues, Reason Codes, and Out-of-Distribution Warnings

To fight both alert flooding and selection bias, **Step 6** uses the realistic alerted-labels boosting model to compare five review queues under fixed `CAP`:

| Queue | Policy | Role / Trade-Off |
|---|---|---|
| **A. Rules Only** | Random sample of rule alerts up to `CAP` | Legacy baseline; suffers dilution under flooding |
| **B. Triage** | Top `CAP` *rule-alerted* accounts by ML score | Beats random alert review, but still blind to unalerted typologies |
| **C. Triage + Exploration** | Reserve share $\alpha$ (base $20\%$) of `CAP` for top *unalerted* accounts; rest for top *alerted* | Discovers blind-spot cases & gathers unbiased labels for retraining, trading some short-term precision |
| **D. Model Only** | Global top `CAP` by score, ignoring rules | Drops deterministic statutory guardrails & audit anchors |
| **E. Oracle Reference** | Top `CAP` from Step 4 all-labels model | Upper bound only—*not deployable* in production |

Queue C is swept across $\alpha \in \{0\%, 10\%, 20\%, 30\%, 50\%\}$ **strictly without tuning $\alpha$ on the test set** (Theme 2!). Keeping deterministic rules alongside ML still matters for auditability, statutory guardrails, and curbing wild extrapolation.

```mermaid
flowchart LR
    Pool["All Customers"] --> Split{"Legacy Rules (R1-R4)"}
    Split -- "Alerted" --> Triage["Top (1 - alpha) x CAP by ML Score"]
    Split -- "Unalerted" --> Explore["Top alpha x CAP by ML Score"]
    Triage --> Queue["Human Investigator Queue (CAP = 5%)"]
    Explore --> Queue
    Queue -- "New Unbiased Labels" --> Retrain["Future Model Retraining"]
```

Finally, **Step 7** asks: *can we explain every single flag to a regulator?* Retrain **Logistic Regression** on the alerted training set so every customer gets transparent, additive **reason codes** in standardized log-odds space:

$$
c_j = \beta_j \, z_j
$$

*In plain English:* each feature's contribution is just its learned weight ($\beta_j$) times how far above or below average this customer sits ($z_j$). Sorting descending $c_j$ immediately prints the top three reasons a customer landed in the queue!

Alongside legacy rule triggers and top three reason codes, the lab checks an **out-of-distribution (OOD) diagnostic**:

$$
\text{largest\_abs\_z} = \max_{j} |z_j|
$$

*In plain English:* how extreme is this customer's weirdest feature compared to the alerted accounts the model trained on? A huge `largest_abs_z`—especially on the unalerted **exploration slice**—warns investigators that the model is **extrapolating** outside its training support, making its rankings and reason codes untrustworthy.

The lab closes with a $150\text{--}250$ word **CCO executive recommendation** balancing architecture, quantified lift, blind spots, reason-code accuracy trade-offs, and honest limitations (small suspicious test count, synthetic data, criminal adaptation), plus reflection on **adversarial drift** (criminals actively mutating behavior to dodge top features) versus ordinary passive economic/seasonal drift.

---

# Exam Cheat Sheet: Key Points to Write

## Key Terms & Plain-English Meanings

| Term / Acronym | Plain-English Meaning |
|---|---|
| **RegTech / SupTech** | RegTech = tech used by *banks* to comply; SupTech = tech used by *regulators* to supervise |
| **Structuring (Smurfing)** | Splitting illicit cash into smaller deposits just under reporting thresholds (*placement* stage) |
| **Layering / Mule / Round-tripping** | Obscuring money trails via multi-hop transfers, transit accounts, shell firms, or cycling offshore & back |
| **pKYC (Perpetual KYC)** | Continuous 3-stage cycle: onboard verification → baseline → ongoing live monitoring |
| **PEP** | *Politically Exposed Person* — senior official/associate with elevated bribery/corruption risk |
| **SAR / STR** | Confidential suspicious activity/transaction report filed with a national FIU under anti-tipping-off laws |
| **FIU (AML vs. India AA)** | *Financial Intelligence Unit* (govt AML agency) **vs.** *Financial Information User* (commercial data consumer) |
| **Sanctions Screening** | NLP fuzzy name matching of counterparties against legal watchlists (transliteration/typo challenge) |
| **Screen Scraping** | Legacy password-sharing bot hack; replaced by scoped, revocable **Open Banking APIs** |
| **Data Minimization** | Sharing strictly the minimum data needed for a specific purpose and time window |
| **PSD2 (AISP / PISP / SCA)** | EU law (2018): read-only AISPs, payment-initiating PISPs, 2+ factor Strong Customer Authentication |
| **Account Aggregator (AA)** | India's data-blind DPI consent manager linking **FIPs** to **FIUs** via signed **consent artifacts** |
| **Open Finance** | Extending consented API sharing beyond payment accounts to insurance, investments, pensions, loans |
| **Embedded Finance & BaaS** | Banking inside non-financial apps (e.g., BNPL, instant payouts) powered by a licensed **sponsor bank** |
| **Neobank** | Branchless, cloud-native digital bank (vs. legacy-mainframe incumbents); lacks branches & brand equity |
| **Backtest Overfitting** | Tuning models on historical noise until random fluctuations are memorized (violates Theme 2) |
| **Alert Dilution** | When $N_{\text{alerts}} > \text{CAP}$, unranked reviews randomly drop genuine criminals inside the noise |
| **Selection Bias (AML)** | Training only on past rule-alerted customers causes legacy rule blind spots to become ML blind spots |
| **Exploration Share ($\alpha$)** | Slice of investigator capacity reserved for top-scoring *unalerted* accounts to catch blind spots & gather labels |
| **Reason Codes & `largest_abs_z`** | Additive log-odds drivers ($c_j = \beta_j z_j$) + OOD check ($\max_j \lvert z_j \rvert$) flagging unreliable extrapolation |

## If Asked in the Exam

1. **"Explain how RegTech and ML tackle AML—and why full automation fails."**
   Hit: 3 drivers (post-2008 rules, UPI-scale volume, massive fines) → 3 laundering stages (placement, layering, integration) → pKYC + SAR/STR + anti-tipping-off → velocity + graph + hybrid supervised/unsupervised ML → why $>90\%$ false positives, long-horizon adaptation, and legal accountability force **human-in-the-loop triage**, **recall-oriented posture**, and keeping deterministic rules.
2. **"Compare Open Banking frameworks globally and contrast APIs with screen scraping."**
   Hit: auth, scope, visibility, revocability table → screen scraping failure modes → attack-surface risk + consent/data minimization safeguards → EU PSD2 (mandatory; AISP/PISP/SCA), UK (targeted mandatory), US (voluntary bilateral), India AA (DPI data-blind intermediary, FIP/FIU/consent artifact, kills $N \times M$ problem) → expansion to **Open Finance**.
3. **"What is Bank 4.0 / Embedded Finance, and how do AI/ML and humans divide the work?"**
   Hit: Bank 1.0 → 4.0 table → BNPL & instant driver payouts → BaaS sponsor bank owning charter/perimeter while platform owns UX → real-time underwriting, silent fraud, GenAI advice, invisible compliance → cloud neobanks vs. legacy mainframes (brand equity gap) → humans still handle complex high-stakes decisions (mortgages, retirement, commercial loans).
4. **"How do you fix alert flooding *and* selection bias in an AML lab like Sahyadri Bank?"**
   Hit: Static rule sweeps (`R2`/`R4`) fail against adaptive structurers → unranked rules suffer alert dilution → all-labels ML oracle looks great *until* realistic alerted-only training copies rule blind spots → **Queue C (Triage + Exploration $\alpha$)** beats random review, uncovers blind-spot typologies, and refreshes unbiased labels—without tuning $\alpha$ on the test set!
5. **"How do the two cross-cutting course themes show up in Week 12?"**
   Hit: *Interpretability + Human-in-the-Loop* (AML triage, deterministic rules, logistic reason codes $c_j = \beta_j z_j$, `largest_abs_z` OOD checks) + *Honest Validation Without Hindsight* (alerted-only vs. oracle realism, not tuning $\alpha$ on the test set, small suspicious test count, distinguishing adversarial drift from passive drift), tied to the 4 invariant practitioner questions.

## Common Traps to Avoid

- **Acronym collision on "FIU":** Always specify *Financial Intelligence Unit* (govt AML regulator receiving SARs/STRs) vs. *Financial Information User* (India AA data consumer).
- **CS vs. Finance terminology shifts:** In AML, **structuring** is a crime (not data prep) and **layering** hides money trails (not neural-net layers); **screen scraping** means sharing live banking passwords (not public HTML scraping); **sanctions** mean legal bans/freezes (not approval); **brand equity** borrows *equity* from ownership value.
- **Confusing AML monitoring with sanctions screening:** AML is behavioral anomaly/typology detection on transaction history; sanctions screening is NLP fuzzy name/transliteration matching against watchlists.
- **Tuning $\alpha$ on the test set or trusting exploration-slice scores blindly:** Sensitivity sweeps report trade-offs—never pick $\alpha$ by peeking at test results—and large `largest_abs_z` on unalerted exploration accounts signals OOD extrapolation where linear log-odds reason codes may mislead.
