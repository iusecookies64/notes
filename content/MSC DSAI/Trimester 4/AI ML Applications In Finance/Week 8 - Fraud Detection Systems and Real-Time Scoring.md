Moving from long-horizon retail credit scorecards (Week 7), Week 8 addresses **payment and financial fraud detection**. Although both domains share a binary supervised framing ($y = 0$ legitimate vs. $y = 1$ adverse), fraud detection operates in an adversarial, millisecond-latency environment where intelligent attackers actively probe rules, exploit multi-party payment rails, and shift distributions faster than static scorecards can be recalibrated.

# 8.1 Fraud Typologies and Why Fraud Detection Is Hard

Payment data is generated across a multi-party **payment rail** operating in two distinct phases: **authorization** and **settlement**. When a **cardholder** initiates a payment, the **merchant** routes the request through its **acquirer** (merchant bank) and a **card network** (Visa, Mastercard, RuPay) to the **issuer** (cardholder's bank). Unlike access-control *authorization* in software systems, payment **authorization** is a synchronous real-time financial commitment: within $1\text{–}2$ seconds, the issuer validates the card, reserves funds or credit limit, and scores fraud risk before approving or declining. Actual inter-bank cash transfer—**settlement**—occurs hours or a day later in batched clearing cycles. If fraud settles, recovering funds requires a formal **chargeback** (a cardholder-initiated dispute reversing payment between banks subject to network liability rules). Blocking fraud *prior to authorization* prevents cash from leaving the bank; catching it weeks later via chargebacks leaves the institution pursuing settled losses.

## Major Fraud Typologies

Different fraud mechanisms leave distinct evidentiary footprints in institutional logs, requiring specialized detection logic.

### Transaction Fraud

> [!abstract] Definition: Transaction Fraud
> **Transaction fraud** occurs when an unauthorized third party uses stolen or compromised credentials—via **card-present (CP)** (cloned/stolen physical card), **card-not-present (CNP)** (stolen card number, expiry, and security code used online), or **account takeover (ATO)** (hijacked banking or wallet credentials)—to transact on an existing, genuine customer's account.

In payments, **ticket size** denotes the monetary value of a single transaction. Transaction fraud typically appears as an abrupt departure from a cardholder's personal baseline—e.g., a ₹$1{,}00{,}000$ purchase or rapid burst of ₹$70{,}000$, ₹$80{,}000$, and ₹$55{,}000$ charges on an account whose normal ticket size is ₹$5{,}000$–₹$10{,}000$, or activity in an unfamiliar geography. Because risk is relative to each customer's own baseline (₹$50{,}000$ is routine for a corporate traveller yet anomalous for a student), detection relies on individualized historical comparisons rather than population averages. Moreover, breaches of e-commerce portals storing saved shopper credentials supply bulk stolen cards for coordinated parallel attacks.

### Identity Fraud and Synthetic Identities

> [!abstract] Definition: Identity Fraud and Synthetic Identity Fraud
> **Identity fraud** uses another person's stolen identity—or a **synthetic identity** blending genuine and fabricated personal attributes—to open brand-new accounts fraudulently.

In **synthetic identity fraud**, attackers combine a valid national ID (often belonging to a child or an individual with a **thin credit file**—minimal history at a **credit bureau** such as CIBIL, Experian, or Equifax—so no active consumer monitors the file) with fabricated names, phones, and addresses. Perpetrators **incubate** the synthetic profile for months with small purchases and on-time repayments to earn higher **credit limits** (revolving borrowing caps) before maxing out all credit and disappearing. Because no genuine prior customer baseline exists in internal logs, onboarding detection cross-references external databases (bureaus, government IDs) and automated income/bank-statement verification services—for instance, Indian **NBFCs** (Non-Banking Financial Companies extending credit without full deposit-taking banking licences) use platforms such as **Perfios** or **Novel Patterns** to verify bank transaction trails and document metadata against forged PDFs.

### First-Party Fraud

> [!abstract] Definition: First-Party Fraud
> **First-party fraud** occurs when the genuine account holder uses their own real identity with deliberate intent to defraud—such as **friendly fraud** (intentionally purchasing goods and filing false unauthorized-charge disputes for a refund) or **bust-out** schemes (building clean credit over $1$–$2$ years via timely **instalments** before drawing down and abandoning a large loan or credit limit).

With no impersonation involved, first-party bust-outs appear identical on accounting ledgers to involuntary credit default from financial distress. Separating deliberate intent from inability to pay requires hybrid models blending credit risk scorecards (Week 7) with behavioural fraud indicators (e.g., sudden cash advances or coordinated multi-lender applications).

### Internal Manipulation and Organised Fraud Rings

Two further vectors shape institutional architecture:
1. **Internal Fraud:** Insiders manipulating internal ledgers or approval workflows require internal access-control and audit-log analytics rather than external payment models.
2. **Organised Fraud Rings:** Syndicates coordinate across dozens or hundreds of accounts, deliberately fragmenting activity (e.g., small parallel purchases across breached cards, shared synthetic-identity pools, or multi-hop fund transfers) so every single account stays beneath individual alert thresholds. Detecting rings requires network and graph analytics (Section 8.2).

### Comparative Summary and Architectural Implications

Because each typology leaves a distinct data signature, institutions deploy **multiple specialized models** (real-time card authorization, onboarding identity checks, first-party abuse models, and batch graph pipelines) rather than one universal classifier.

| Fraud Typology | Perpetrator & Account Status | Core Data Signature | Primary Detection Signals |
| :--- | :--- | :--- | :--- |
| **Transaction Fraud** | External third party exploiting a genuine, existing account (CP, CNP, or ATO) | Sudden deviation from the account's normal ticket size, location, or cadence | Rich per-customer behavioural history, individualized baselines, real-time velocity features |
| **Identity Fraud (incl. Synthetic)** | External third party opening a brand-new account with stolen or blended credentials | No genuine internal baseline; patient credit-building ("incubation") followed by abrupt max-out | Cross-referencing external independent sources (credit bureaus, government ID databases, income/bank statement verification such as Perfios or Novel Patterns) |
| **First-Party Fraud** | Genuine account holder using their own real identity with deliberate intent to defraud | Resembles ordinary credit default on the surface; intentional bust-out non-repayment or abusive chargeback disputes | Blend of credit risk scorecards (Week 7) and fraud-specific behavioural/investigative signals |
| **Organised Fraud Rings** | Coordinated syndicates operating across many accounts simultaneously | Low per-account activity that evades individual thresholds; shared infrastructure or chained fund flows | Network and graph-based features (shared devices, addresses, geolocation coordinates, community clusters) |

## Why Fraud Detection Is Harder Than Credit Risk Modelling

Although both credit risk and fraud estimate $P(y = 1 \mid X)$, four operational realities break standard supervised ML assumptions in fraud.

### Extreme Class Imbalance

While retail credit default sits around $2\%$–$5\%$, card fraud typically represents **$<1\%$**—and in mature systems **$<0.1\%$**—of payment volume. Across $1{,}000{,}000$ daily transactions at $0.1\%$ prevalence ($1{,}000$ frauds vs. $999{,}000$ legitimate swipes), an unweighted classifier predicting "legitimate" everywhere achieves $99.9\%$ accuracy while catching zero fraud. Imbalance methods from Week 6 (**SMOTE**, **undersampling**, **class weighting**) are therefore mandatory.

### The Adversarial, Moving-Target Dynamic

Ordinary borrowers do not reverse-engineer credit scorecards to default, so credit models remain stable across long horizons. Fraudsters actively probe deployed boundaries and adapt immediately (e.g., splitting ₹$25{,}000+$ attacks into smaller charges across multiple cards), inducing **adversarial concept drift**—intentional mutation of $P(X \mid y = 1)$ over days or weeks rather than passive seasonal drift—requiring continuous monitoring and frequent retraining.

### Label Uncertainty and Reporting Delay

Whereas credit default follows a fixed delinquency clock (e.g., $90+$ DPD), fraud ground truth suffers from **reporting delay (label maturity lag)** and **unreported fraud**:
- Unless blocked live or caught immediately via SMS, frauds surface $30$–$90$ days later through billing-statement disputes and chargeback verification before labels flip from $y = 0$ to $y = 1$.
- Subtle small-value probes often go unreported entirely.

This injects **one-sided label noise** (true frauds mislabelled as $y = 0$) and makes the most recent transaction days appear artificially clean, distorting training and recent evaluation.

### Precision–Recall Trade-Offs at Operational Scale

At millions of daily transactions, even $99\%$ precision generates substantial absolute **false positives**—termed **false declines** (**customer insult**) in payments. Each false positive carries two costs:
1. **Operational Review Cost:** Staffing analysts and verification call centers to adjudicate alerts.
2. **Customer Friction and Attrition Cost:** Any checkout hurdle or wrongful block (**friction**) risks customer complaints, loss of "top-of-wallet" preference, and account **churn**.

Conversely, each **false negative** creates unrecovered **fraud exposure** (monetary capital at risk). Comparing close models—e.g., Model 1 ($100\text{ FP}, 200\text{ TP}$) vs. Model 3 ($5\text{ FP}, 100\text{ TP}$) across $1{,}000{,}000$ swipes—cannot rely on raw accuracy or a single count; optimal selection minimizes joint expected rupee cost (Section 8.3).

### Diagnostic EDA Habits and Production Evaluation Guardrails

> [!warning] Benchmark Your Dataset's Fraud Rate First
> Always compare observed dataset fraud prevalence against product benchmarks before training:
> - **Suspiciously High Fraud Rate:** Signals biased sampling (e.g., pre-filtered alert logs rather than full traffic) or a labelling bug.
> - **Suspiciously Low Fraud Rate:** Signals severe underreporting or immature dispute labels in recent windows.

Four production guardrails govern honest evaluation:
1. **Split by Time, Never at Random:** Random splits leak contemporaneous attack bursts across folds; only future chronological windows test deployment generalization.
2. **Account for Label Delay:** Immature labels suppress measured recent precision and PR-AUC by misclassifying caught unreported frauds as false positives.
3. **Evaluate at Operational Review Capacity:** Fixed investigator headcount enforces a hard **daily review budget** (top-$k$ alerts), requiring **precision-at-capacity** and **alert capture rate** metrics over global accuracy or ROC-AUC.
4. **Inspect Recall by Fraud Type:** Aggregate recall can conceal $0\%$ recall on an emerging typology.

Because isolated transaction fields rarely reveal malicious intent under these constraints, Section 8.2 builds temporal, baseline, and relational context.

---

# 8.2 Feature Engineering for Fraud Detection

Predictive lift in fraud models originates primarily from **contextual feature engineering** across three families: rolling **velocity features**, **individualized behavioural baselines**, and **network/graph features**.

## Velocity Features and Sliding Time Windows

In payment analytics, **velocity** measures accumulation rate of transactions, currency, or entities immediately prior to a request (distinct from physical displacement per unit time).

> [!abstract] Definition: Velocity Feature
> A **velocity feature** computes the count, cumulative monetary volume, or distinct entity diversity over a strictly past rolling time window $[t - w, t)$ preceding an incoming transaction at timestamp $t$.

Because compromised credentials face imminent card freezes once SMS alerts reach victims, attackers compress value extraction into rapid bursts. Four core velocity features anchor production engines:
1. **Transaction Count over Short Rolling Windows (e.g., $1\text{ h}$, $24\text{ h}$):** Captures rapid spending sprees.
2. **Cumulative Spend over a Rolling Window:** Catches split transactions structured below single-transaction rules.
3. **Distinct Merchant Count over a Short Window (e.g., $10\text{ min}$, $1\text{ h}$):** Detects **card testing**, where attackers run automated tiny probes across many unrelated merchants to identify active cards from bulk data-breach dumps.
4. **Distinct Geographic Locations / Coordinates over a Short Window:** Flags **impossible travel** (e.g., Mumbai followed $20$ minutes later by London).

### Multi-Horizon Window Selection Trade-Offs

Window duration $w$ trades responsiveness against noise: **short windows** (e.g., $5\text{ min}$) intercept automated bursts quickly but trigger false positives on legitimate multi-stop shopping; **longer windows** (e.g., $7\text{ days}$) smooth normal bursts and catch slow drainage but react too slowly to stop live takeovers.

> [!note] Multi-Horizon Feature Engineering
> Production platforms compute identical velocity statistics across **multiple simultaneous horizons** (e.g., $1\text{ hour}$, $24\text{ hours}$, $7\text{ days}$), allowing downstream classifiers to learn horizon interactions per attack pattern.

## Behavioural Baselines and Personalised Ratios

Velocity counts gain precision when normalized against **behavioural baseline features** profiling each customer's own prior history: typical/max ticket size, usual **Merchant Category Codes (MCCs)** (four-digit card-network merchant industry codes) and merchants, home geography, and registered devices. To normalize across heterogeneous spending tiers (e.g., student vs. executive on a ₹$50{,}000$ charge), models compute **personalised ratio features**:

$$
\text{Velocity Ratio}_{i,t} = \frac{\text{Current-Hour Transaction Count}_{i,t}}{\text{Customer } i\text{'s Typical Average Hourly Transaction Count}}
$$

$$
\text{Amount Ratio}_{i,t} = \frac{\text{Current Transaction Amount}_{i,t}}{\text{Customer } i\text{'s Historical Rolling Average Transaction Amount}}
$$

Here $i$ indexes the card/account and $t$ the arrival timestamp, normalizing live activity by historical customer expectation (defaulting to $1.0$ for new cards without history). Values near $1.0$ reflect routine activity, while spikes to $5\text{–}20\times$ measure personal anomaly on a unified dimensionless scale.

## Network and Graph-Based Features

Per-account velocity and baselines fail when syndicates distribute tiny, ordinary-looking transactions across many breached or synthetic cards. Exposing coordinated rings requires relational graph features.

### Representing Transaction Networks as Graphs

> [!abstract] Definition: Transaction Network Graph
> A **transaction network** is a graph $G = (V, E)$ whose **nodes** $V$ represent accounts, cards, **device fingerprints** (composite browser/OS/hardware signatures persisting beyond cookie deletion), phone numbers, IP addresses, geolocations, and shipping addresses, and whose **edges** $E$ link nodes sharing an interaction or attribute (e.g., **P2P** transfers, shared login devices, or shared delivery addresses).

Whereas legitimate shoppers form sparse local neighborhoods, fraud rings form **tightly interconnected clusters** sharing technical or physical infrastructure.

> [!example] Example: Exposing a Fraud Ring Invisible to Velocity Features
> Three separate customer accounts are opened on three different days under what appear to be three completely unrelated individuals. Each account executes modest, unremarkable purchases that comfortably pass every individual velocity and behavioural baseline rule. However, inspecting entity metadata reveals that all three accounts share the exact same registered **device fingerprint** and ship their orders to the exact same **physical delivery address**. Explain how a graph representation surfaces this attack.

**Solution:**
Evaluated independently, each account exhibits low velocity and routine spend ratios, passing per-card filters. In the transaction graph $G = (V, E)$, however, all three account nodes connect to the same device node and same shipping-address node, forming a dense local cluster. Because unrelated consumers virtually never share both an identical device fingerprint and physical delivery address, **shared-attribute counts** and **community detection** features spike across all three accounts, exposing the ring. $\blacksquare$

### Core Graph Metrics for Fraud Detection

1. **Degree Centrality:** Edge count of a node (e.g., one account transacting with dozens of unrelated counterparties, or one device/geolocation tied to $20$ cards).
2. **Shared Attribute Counts:** Count of distinct accounts/cards linked to a shared device fingerprint, phone, IP, geolocation, or address within a lookback window.
3. **Community Detection:** Unsupervised graph partitioning identifying dense colluding subgraphs whose individual members stay below per-account thresholds.

### Operational Architecture: Real-Time vs. Batch Computation

Running global multi-hop community detection over tens of millions of nodes during live card swipes violates millisecond SLAs. Production systems therefore split feature serving into a **hybrid architecture**:
- **Fast Real-Time Layer:** Incremental streaming velocity counters, cached baselines, and lightweight shared-attribute counters (e.g., distinct cards per device over $24\text{ hours}$) stored in low-latency in-memory stores.
- **Periodic Batch Layer:** Hourly or daily global community detection and multi-hop centrality scores written back to fast lookup tables or investigator queues.

### Shared Industry Defenses: Mule Accounts and MuleHunter.ai

Syndicates evade single-bank graphs via **layering** across **mule accounts**—real accounts opened using rented or coaxed credentials (**PAN** tax IDs and **Aadhaar** biometric IDs, often from rural individuals)—bouncing stolen funds across multiple banks before cashing out. Because each bank observes only its local subgraph, the **Reserve Bank of India Innovation Hub (RBIH)** built **`MuleHunter.ai`**, a shared cross-bank AI defense platform:
- Piloted initially on transaction datasets from two large public sector banks.
- **12 May 2026:** Cybercrime Center and RBIH signed an MoU for coordinated industry-wide mule defense.
- **28 July:** Expanded to **29 banks** on the shared data platform.

Inter-bank sharing raises three core governance challenges: cross-institution **data privacy**, rigorous measurement of marginal **detection accuracy**, and legal/operational **accountability** for erroneous account freezes.

---

# 8.3 Modelling Approaches, Threshold Economics, and Real-Time Deployment

Deploying engineered features into production requires pairing adaptive learning paradigms with a sub-$100\text{ ms}$ scoring stack and explicit cost-sensitive thresholding.

## Supervised, Unsupervised, and Semi-Supervised Paradigms

### Supervised Learning and Where Its Assumptions Break

Supervised models (Logistic Regression, Gradient Boosted Decision Trees) excel on well-documented recurring fraud typologies (card testing, spending bursts) using historical labels. However, they assume $P_{\text{future}}(X \mid y = 1) \approx P_{\text{train}}(X \mid y = 1)$; against novel zero-day tactics absent from training data, supervised classifiers can assign near-zero risk.

### Unsupervised Anomaly Detection

Unsupervised detectors learn normal behavioural density from abundant unlabelled transactions and flag sharp deviations without needing fraud labels:
1. **Isolation Forests:** Recursively partition feature space with random axis-aligned splits; isolated anomalies require **fewer splits** (shorter average root-to-leaf path length), yielding high anomaly scores.
2. **Clustering-Based Methods:** Group normal regimes into dense clusters and flag points far from all centroids.

While catching zero-day tactics immediately, unsupervised methods suffer lower precision on known fraud because unusual legitimate events (e.g., annual international travel or wedding jewellery) also appear statistically anomalous.

### Semi-Supervised Learning and Hybrid Production Systems

**Semi-supervised learning** pairs scarce confirmed labels at the onset of a new attack with large unlabelled streams. Mature fraud platforms deploy a **three-component hybrid stack**:
- **Primary Supervised Layer:** High-precision/recall detection of known fraud.
- **Parallel Unsupervised Anomaly Layer:** Early detection of novel zero-day deviations.
- **Human Investigation & Feedback Bridge:** Analyst dispositions on alerts from either layer supply rapid confirmed labels for supervised retraining.

| Paradigm | Label Requirement | Core Mechanism | Strengths | Key Limitations |
| :--- | :--- | :--- | :--- | :--- |
| **Supervised Learning** | Substantial confirmed historical fraud labels | Learns decision boundaries separating labelled fraud from legitimate transactions | High precision and recall on recurring, well-known fraud patterns | Blind to novel, zero-day fraud tactics absent from training data |
| **Unsupervised Anomaly Detection** | None (unlabelled transactions) | Learns normal behavioural density (e.g., Isolation Forests, clustering) and flags sharp deviations | Can catch brand-new, unseen fraud patterns immediately | Higher false-positive rate (unusual legitimate behaviour looks anomalous); lower precision than supervised models on known fraud |
| **Semi-Supervised Learning** | Small set of confirmed labels + large unlabelled pool | Leverages unlabelled distribution structure alongside sparse confirmed fraud examples | Bridges the gap when a new fraud pattern has only a handful of confirmed cases | Greater algorithmic and operational complexity |
| **Hybrid (Supervised + Unsupervised)** | Historical labels + ongoing investigator feedback | Runs supervised and unsupervised layers in parallel; analyst confirmations feed retraining | Combines high precision on known fraud with early detection of novel tactics | Requires investigator capacity and disciplined feedback-loop engineering |

## Real-Time Scoring Architecture and Production Constraints

### Strict Latency Constraints and the Feature–Latency Trade-Off

> [!theorem] Real-Time Fraud Scoring Latency Budget
> Synchronous payment authorization scoring operates under an end-to-end latency budget of approximately **$100\text{ milliseconds}$** (and often less) within the $1\text{–}2\text{ second}$ payment-rail round trip to prevent checkout delays and network timeouts.

This constraint prohibits slow model architectures and cold database scans at runtime, driving the **feature–latency trade-off**: replacing legacy **overnight batch jobs** (which flagged already-settled losses) with precomputed baselines, streaming velocity counters, and batch graph flags served from in-memory **online feature stores**.

### End-to-End Real-Time Scoring Pipeline and Graded Responses

Four sequential stages execute within $100\text{ ms}$:
1. **Transaction Ingestion:** Authorization payload arrives (amount, timestamp, merchant/MCC, channel, card ID, device ID).
2. **Fast Feature Retrieval:** Fetch baselines, streaming velocity counters, and cached network flags from the online feature store.
3. **Instantaneous Model Scoring:** Output calibrated fraud score $s \in [0, 1]$ in milliseconds.
4. **Threshold Routing & Graded Response:** Route via two policy thresholds $\tau_{\text{low}} < \tau_{\text{high}}$:
   - **Low Risk ($s < \tau_{\text{low}}$):** Seamless auto-approval.
   - **Medium Risk ($\tau_{\text{low}} \le s < \tau_{\text{high}}$):** **Step-up authentication / verification**—SMS/email **OTPs** (e.g., **3-D Secure / 3DS** challenges), CAPTCHA, **card-grid verification** (alphabet-indexed two-digit grids on Indian cards), WhatsApp prompts, or **auto-triggered outbound verification calls** populated onto an agent screen.
   - **High Risk ($s \ge \tau_{\text{high}}$):** Auto-decline and alert cardholder/operations.

> [!note] Defense-in-Depth Beyond Static Security Controls
> Static controls (**CVV**, SMS OTPs, card grids) can be bypassed via leaked card images or **social engineering** (tricking victims into sharing OTPs). Real-time ML scoring provides dynamic behavioural defense-in-depth even when static credentials validate.

### Post-Deployment Failure Modes

Passing **User Acceptance Testing (UAT)** does not prevent four production failure modes:
- **Scalability Bottlenecks:** Peak live bursts (payday evenings, holiday sales) overwhelming feature stores or APIs.
- **Latency Degradation:** Added features or unindexed lookups pushing tail response times past $100\text{ ms}$.
- **Data and Concept Drift:** Seasonal spend surges (e.g., Diwali) and adversarial adaptation eroding precision/recall.
- **Uncontrolled False-Positive Fallout:** Small $\text{FPR}$ increases flooding analyst queues, call-center budgets, and customer churn.

## Cost-Sensitive Threshold Optimization and Business Governance

Across $N$ scored transactions containing $P$ true frauds, a threshold $\tau$ flagging $F = TP + FP$ transactions incurs three additive cost components:

$$
\text{Total Cost}(\tau) = \underbrace{FN \cdot C_{FN}}_{\text{Missed Fraud Cost}} + \underbrace{(TP + FP) \cdot C_{\text{rev}}}_{\text{Review Cost}} + \underbrace{FP \cdot C_{FP}}_{\text{Customer Friction Cost}}
$$

where $FN = P - TP$, $FP = F - TP$, $C_{FN}$ is average unrecovered loss per missed fraud, $C_{\text{rev}}$ is analyst/call-center review cost per flagged alert (paid regardless of true label), and $C_{FP}$ is expected customer-friction/attrition cost per false decline. Raising $\tau$ lowers $FP$, review bills, and friction while raising $FN$ fraud losses; lowering $\tau$ reverses the trade-off.

> [!example] Example: Threshold Cost Optimization Under Varying Friction Costs
> A bank scores $1{,}00{,}000$ ($1\text{ lakh}$) transactions, of which $200$ are actual frauds. Three candidate decision thresholds are evaluated:
> - **Threshold A (Strict):** Flags $150$ transactions, of which $90$ are real frauds.
> - **Threshold B (Balanced):** Flags $600$ transactions, of which $140$ are real frauds.
> - **Threshold C (Loose):** Flags $2{,}500$ transactions, of which $175$ are real frauds.
>
> Each missed fraud costs ₹$10{,}000$, and each flagged transaction costs ₹$100$ for analyst review.
> 1. **Part 1:** Suppose each wrongly flagged customer incurs a friction cost of ₹$300$. Compute the total cost for Thresholds A, B, and C, and determine which threshold is cheapest.
> 2. **Part 2:** Suppose wrongly flagged customers now churn and leave the bank, raising the friction cost to ₹$3{,}000$ per wrongly flagged customer (typical of a high-value customer segment). Recompute the total cost for A, B, and C, and determine which threshold is now cheapest.
> 3. **Part 3 (Governance):** Who inside a bank should decide the customer friction cost $C_{FP}$, and how should it be estimated?

**Solution:**
Confusion counts ($FN = 200 - TP$, $FP = \text{Flagged} - TP$):
- **A (Strict):** $\text{Flagged} = 150, TP = 90, FN = 110, FP = 60$.
- **B (Balanced):** $\text{Flagged} = 600, TP = 140, FN = 60, FP = 460$.
- **C (Loose):** $\text{Flagged} = 2{,}500, TP = 175, FN = 25, FP = 2{,}325$.

**Part 1 ($C_{FN} =$ ₹$10{,}000$, $C_{\text{rev}} =$ ₹$100$, $C_{FP} =$ ₹$300$):**

$$
\begin{aligned}
\text{Cost}(A) &= (110 \times 10{,}000) + (150 \times 100) + (60 \times 300) = 11{,}00{,}000 + 15{,}000 + 18{,}000 = \text{₹}11{,}33{,}000 \\
\text{Cost}(B) &= (60 \times 10{,}000) + (600 \times 100) + (460 \times 300) = 6{,}00{,}000 + 60{,}000 + 1{,}38{,}000 = \text{₹}7{,}98{,}000 \\
\text{Cost}(C) &= (25 \times 10{,}000) + (2{,}500 \times 100) + (2{,}325 \times 300) = 2{,}50{,}000 + 2{,}50{,}000 + 6{,}97{,}500 = \text{₹}11{,}97{,}500
\end{aligned}
$$

Despite highest recall ($87.5\%$), Threshold C is costliest due to $2{,}325$ false declines; **Threshold B** minimizes total cost at **₹$7{,}98{,}000$**.

**Part 2 ($C_{FP} =$ ₹$3{,}000$):**

$$
\begin{aligned}
\text{Cost}(A) &= 11{,}00{,}000 + 15{,}000 + (60 \times 3{,}000) = \text{₹}12{,}95{,}000 \\
\text{Cost}(B) &= 6{,}00{,}000 + 60{,}000 + (460 \times 3{,}000) = \text{₹}20{,}40{,}000 \\
\text{Cost}(C) &= 2{,}50{,}000 + 2{,}50{,}000 + (2{,}325 \times 3{,}000) = \text{₹}74{,}75{,}000
\end{aligned}
$$

At ₹$3{,}000$ friction cost, **Threshold A** becomes optimal at **₹$12{,}95{,}000$**.

| Threshold | Flagged | $TP$ | $FN$ | $FP$ | Missed Fraud Cost | Review Cost | Total Cost ($C_{FP} =$ ₹$300$) | Total Cost ($C_{FP} =$ ₹$3{,}000$) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **A (Strict)** | $150$ | $90$ | $110$ | $60$ | ₹$11{,}00{,}000$ | ₹$15{,}000$ | ₹$11{,}33{,}000$ | **₹$12{,}95{,}000$** |
| **B (Balanced)** | $600$ | $140$ | $60$ | $460$ | ₹$6{,}00{,}000$ | ₹$60{,}000$ | **₹$7{,}98{,}000$** | ₹$20{,}40{,}000$ |
| **C (Loose)** | $2{,}500$ | $175$ | $25$ | $2{,}325$ | ₹$2{,}50{,}000$ | ₹$2{,}50{,}000$ | ₹$11{,}97{,}500$ | ₹$74{,}75{,}000$ |

**Part 3 (Governance):** Setting $C_{FP}$ is a **business/management risk-appetite decision** (neither regulatory mandate nor unilateral DS choice), scaled by segment profitability (mass-market vs. high-wealth multi-product clients) and estimated empirically from post-decline **complaint rates**, **attrition rates**, and lost **Customer Lifetime Value (CLV)** (net present value of expected future fees, spreads, and product revenue). Data science supplies cost simulations so leadership selects the operating point. $\blacksquare$

## Continuous Monitoring, Retraining, and Explainability

### Closing the Feedback Loop

Fraud teams monitor daily rolling **precision/recall** (overall and by typology), **feature distribution drift**, and **emerging chargeback/investigator patterns**. Because adversaries adapt rapidly, retraining cycles run up to **weekly**, leveraging fast analyst dispositions alongside slower dispute labels:

$$
\text{Deploy} \longrightarrow \text{Monitor} \longrightarrow \text{Investigate} \longrightarrow \text{Retrain} \longrightarrow \text{Redeploy}
$$

### Post-Hoc Explainability and Reason Codes

Because high-performing fraud detectors are typically non-linear tree ensembles (Gradient Boosted Decision Trees), production systems pair them with **SHAP** to generate transaction-level **reason codes** (e.g., unfamiliar foreign geography + elevated $1$-hour velocity), enabling rapid investigator **adjudication** and regulatory/customer explanations.

---

# 8.4 Experiential Learning: Hunting Card Fraud Under a Review Budget

`Week8_ELC_Starter.ipynb` applies Sections 8.1–8.3 at **NovaCard Bank** across $90$ days of time-stamped synthetic online card-not-present transactions (`card_transactions.csv`, $\approx 118{,}000$ rows).

## Lab Scenario, Constraints, and Evaluation Framework

### Business Context and Operational Constraints

Five production constraints govern the pipeline:
1. **Chronological Splits:** Train on days $0$–$44$, validate/select on days $45$–$59$, evaluate **once** on test days $60$–$89$.
2. **Causal Anti-Leakage Features:** Features at timestamp $t$ access only events strictly prior to $t$.
3. **Fixed Review Budget ($1.5\%$):** Fixed investigator headcount limits the **analyst review queue** to the top $1.5\%$ highest-risk scores per window.
4. **Latency SLA:** End-to-end scoring within $\approx 100\text{ ms}$.
5. **Prohibited Post-Investigation Fields:** Never use `fraud_type` or `fraud_reported_at` as inputs (`fraud_type` is reserved for post-hoc diagnostic slicing).

### Evaluation Metrics Under a Review Budget

Implemented via `budget_metrics(y, score, amount, budget=0.015)` and `recall_by_type(ftype, y, score, budget=0.015)`:
- **PR-AUC (Average Precision):** Ranking concentration of fraud near top scores (random baseline $\approx 0.01$).
- **Recall@Budget (Alert Capture Rate at Capacity):** Fraction of true frauds intercepted in top $k = \max(\text{round}(b \cdot N), 1)$ alerts:
  $$
  \text{Recall@Budget} = \frac{\sum_{i \in \text{Top-}k} y_i}{\max\left(\sum_{i=1}^{N} y_i,\, 1\right)}
  $$
- **Precision@Budget (Precision-at-Capacity / Alert Hit Rate):** True-fraud fraction inside the fixed $k$-alert queue:
  $$
  \text{Precision@Budget} = \frac{1}{k} \sum_{i \in \text{Top-}k} y_i
  $$
- **Value Caught (%):** Share of total fraudulent rupee exposure captured inside top-$k$:
  $$
  \text{Value Caught \%} = 100 \times \frac{\sum_{i \in \text{Top-}k} \text{amount}_i \cdot \mathbb{I}(y_i = 1)}{\max\left(\sum_{i=1}^{N} \text{amount}_i \cdot \mathbb{I}(y_i = 1),\, 1\right)}
  $$
- **Recall by Fraud Type:** Separate $\text{Recall@Budget}$ across types `A`, `B`, and `C`.

### Anti-Leakage Helper Architecture

1. **`add_past_window(df, key, time_col, value_col, window, prefix)`:** Stably sorts timestamps per `key`, computes prefix cumulative sums `cs`, and evaluates `lo = np.searchsorted(tt, tt - w, side="left")` vs. `hi = np.arange(len(order))` so `{prefix}_count = hi - lo` and `{prefix}_sum = cs[hi] - cs[lo]` sum strictly over `[lo, hi)`, excluding row `hi` and all future rows.
2. **`add_past_distinct(df, key, value_col, time_col, window, name)`:** Applies the same boundary `lo` to count `len(set(vv[lo[i]:i]) | {vv[i]})`, including `{vv[i]}` safely since the incoming request's own merchant or device is known at authorization time $t$.

## Structured Lab Workflow (Steps 1–9)

### Step 1: Time-Ordered Splits and Data Audit

Sort `card_transactions.csv` chronologically, derive `day` (since `2026-01-01`) and `hour`, build masks `TRAIN` ($\text{day} < 45$), `VAL` ($45 \le \text{day} < 60$), and `TEST` ($\text{day} \ge 60$) with `BUDGET = 0.015`, and audit transaction count, fraud rate, and allowed $1.5\%$ alerts per window.
- **Analytical Takeaway (Question 1):** Chronological splitting mirrors live deployment and prevents splitting bursts across folds; dropping `fraud_type` and `fraud_reported_at` prevents post-hoc target leakage.

### Step 2: Baseline Model on Raw Transaction Fields

Fit `StandardScaler` + `LogisticRegression(max_iter=3000, class_weight="balanced")` on `RAW` stateless payload fields (`log_amount` $=\ln(1 + \text{amount})$, `is_night` $= \text{hour} < 6$, `online`, one-hot `merchant_category`, `hour`, `is_foreign`) over `TRAIN` and score `VAL`.
- **Analytical Takeaway (Question 2):** Establishes single-payload baseline; global accuracy is omitted because approving all transactions under $\sim 1\%$ prevalence yields $\sim 99\%$ accuracy with $0\%$ recall.

### Step 3: Leakage-Free Velocity and Behavioural Features

Engineer nine causal `VEL` features:

| Feature Name | Causal Definition & Edge-Case Handling | Signal Captured |
| :--- | :--- | :--- |
| `c1h_count`, `c1h_sum` | Count and total amount on `card_id` in the strictly preceding $1\text{ hour}$ (`add_past_window`) | Immediate rapid burst spending |
| `c24h_count`, `c24h_sum` | Count and total amount on `card_id` in the strictly preceding $24\text{ hours}$ (`add_past_window`) | Medium-horizon velocity and cumulative account drain |
| `merch_1h` | Distinct merchants on `card_id` in the preceding $1\text{ hour}$ including the current transaction (`add_past_distinct`) | Broad multi-merchant card testing |
| `amount_ratio` | Current `amount` divided by card's past $30\text{-day}$ average amount (`1.0` if no history; capped at $50$) | Personalised ticket-size spike relative to customer baseline |
| `mins_since_last` | Minutes elapsed since `card_id`'s previous transaction (default $30\text{ days}$ if no prior transaction) | Cadence acceleration or sudden reactivation of a dormant card |
| `new_merchant` | $1$ if `card_id` has never transacted at this merchant previously; $0$ otherwise | Novelty against personal merchant footprint |
| `new_device` | $1$ if `card_id` has never used this device previously (online transactions only; $0$ otherwise) | Unrecognized device / account-takeover or CNP credential-theft signal |

- **Checkpoint (`T0004114`):** `c1h_count = 6`, `c1h_sum = 1048.48`, `merch_1h = 7`, `amount_ratio = 0.01` (classic multi-merchant card testing at $1\%$ of normal ticket size).
- **Analytical Takeaway (Question 3):** Adding `RAW + VEL` sharply increases PR-AUC, Recall@Budget, and Value Caught (%); non-causal summaries (e.g., full $90$-day card mean or including the current row in `c1h_sum`) inject lookahead leakage.

### Step 4: Gradient Boosting vs. Logistic Regression and Feature Importance

Fit `HistGradientBoostingClassifier(random_state=42, class_weight="balanced")` on `RAW + VEL` over `TRAIN`, compare `VAL` metrics, and inspect top-6 drivers via `permutation_importance` (`scoring="average_precision"`, `n_repeats=2`).
- **Analytical Takeaway (Question 4):** Gradient boosting captures non-linear thresholds and interactions (e.g., `amount_ratio` $\times$ `new_device` $\times$ `is_night`), requiring post-hoc SHAP reason codes to replace linear transparency. Permutation importance measures PR-AUC degradation under scrambling, not causality, and understates correlated twins (e.g., `c1h_count` and `merch_1h`).

### Step 5: Test Diagnosis by Fraud Type and Unsupervised Anomaly Layer

Evaluate Gradient Boosting **once** on `TEST` (days $60$–$89$) overall and via `recall_by_type` (`A`, `B`, `C`), and compare against unlabelled `IsolationForest(n_estimators=200, random_state=42)` trained on `VEL` + `log_amount` scored via `-iso.score_samples(...)`.
- **Analytical Takeaway (Question 5):** Aggregate test metrics drop because a novel coordinated typology (Type `C`) emerges after days $0$–$44$, blinding the supervised model while `A` and `B` remain well-caught. Neither single-card supervised nor unsupervised anomaly detection catches distributed multi-card rings with normal per-card velocity.

### Step 6: Network Feature Engineering, Interim Rule, and Closing the Feedback Loop

Engineer causal `cards_per_device_24h` (distinct cards on the same device over preceding $24\text{ h}$ including current card; `1` if missing):
1. **Distribution Diagnostic:** Compare `cards_per_device_24h` across Type `C`, legitimate traffic, and `TRAIN` (confirming absence during days $0$–$44$).
2. **Interim Rule:** Sweep deterministic cutoff $\text{cards\_per\_device\_24h} \ge k$ for $k \in \{2, 3, 4, 5\}$ on `TEST` to balance Type `C` recall against false-decline volume.
3. **Retraining:** Retrain `HistGradientBoostingClassifier` on matured labels through day $74$ with and without `cards_per_device_24h`, evaluating on days $75$–$89$.
- **Analytical Takeaway (Question 6):** Interim rules act as tactical containment while labels mature, but rigid integer cutoffs are brittle and easily gamed (e.g., rotating devices every $k - 1$ cards). Retraining with the network feature closes the feedback loop—assuming disputes through day $74$ have matured.

### Step 7: Real-Time Latency Benchmarking and Feature-Serving Architecture

Benchmark single-row inference (`time.perf_counter()` across $\sim 300$ rows) reporting **mean** and **99th-percentile (p99)** latency in ms for Logistic Regression, HistGradientBoosting, and Isolation Forest. At $1\text{M}$ daily transactions, a slow $1\%$ tail breaches payment **SLAs** for $10{,}000$ checkouts/day.

| Feature Group | Production Serving Source at Authorization Time | Architectural Rationale |
| :--- | :--- | :--- |
| **Raw Transaction Fields** (`log_amount`, `hour`, `is_night`, `online`, `is_foreign`, `merchant_category`) | **In the live transaction request payload** | Immediately available inside the incoming authorization message; requires trivial stateless transformations with sub-millisecond overhead. |
| **Short-Horizon Velocity & Streaming Network Counters** (`c1h_count`, `c1h_sum`, `c24h_count`, `c24h_sum`, `merch_1h`, `mins_since_last`, `cards_per_device_24h`) | **Fast in-memory per-card / per-device online store** (updated incrementally as each transaction streams in) | Must reflect activity from seconds or minutes ago; scanning raw historical transaction databases at authorization time would shatter the $100\text{ ms}$ SLA. |
| **Long-Horizon Behavioural Baselines & History Sets** (`30D` average for `amount_ratio`, seen-merchant/seen-device lookup sets, deep community graphs) | **Scheduled batch / near-real-time periodic store** (refreshed hourly or daily and cached for fast lookup) | Slow-moving customer baselines and large graph structures evolve gradually and are expensive to recompute live; caching them keeps runtime lookups under a few milliseconds. |

- **Analytical Takeaway (Question 7):** Single-row model inference takes well under a few milliseconds; distributed stateful online feature stores—not model math—constitute the true latency bottleneck.

### Step 8 (Stretch): Simulating Label Delay and Immature Labels

Define the day-$d$ observed label indicator:

$$
\tilde{y}^{(d)}_i = \mathbb{I}\!\left(\text{is\_fraud}_i = 1 \;\land\; \text{report\_day}_i \le d\right)
$$

1. **Evaluation Distortion:** Score `VAL` with `TRAIN`-fitted Gradient Boosting against labels known at days $60$, $75$, and $90$.
2. **Training Distortion:** Compute unreported `TRAIN` fraud share at day $45$ and compare models trained on day-$45$ immature labels vs. final labels.
- **Analytical Takeaway (Question 8):** Evaluating recent windows on immature labels depresses measured Precision@Budget and PR-AUC by penalizing caught unreported frauds as false positives; in production, longer-lag typologies (e.g., synthetic incubation) poison recent training windows with mislabelled negatives.

### Step 9 and Reflection: Executive Recommendation and Pre-Deployment Safeguards

- **Executive Memo ($150$–$250$ words to Head of Fraud Operations):** Recommends Gradient Boosting + parallel unsupervised anomaly layer inside the $1.5\%$ budget, reports capture metrics and Type `C` blind spot, details the interim `cards_per_device_24h` rule and retraining roadmap, flags label-delay caveats on recent precision dashboards, and notes at least two limitations (synthetic online-only scope, rule gaming, online feature-store prerequisites, friction risk).
- **Pre-Deployment Safeguards Before Automated Declines:** **Shadow-mode testing** (scoring live traffic silently to verify latency and false-decline rates), graded step-up authentication prior to hard declines, executive sign-off on $C_{FP}$, human override/appeal workflows, SHAP reason codes, and deterministic fallback rules during store degradation.

Having completed cross-sectional tabular classification across credit underwriting (Week 7) and real-time fraud defense (Week 8), **Week 9** transitions to **Time Series Forecasting, Volatility Modelling (GARCH), and Backtesting**.

---

# Skeleton Index

## 8.1 Fraud Typologies and Why Fraud Detection Is Hard

**Payment Rails, Authorization vs. Settlement, and Chargebacks**
- Trace a card payment across cardholder, merchant, acquirer, card network, and issuer, distinguishing authorization from settlement.
- Define chargebacks and explain why pre-authorization prevention differs operationally from post-settlement recovery.

### Major Fraud Typologies

**Transaction Fraud**
- Define transaction fraud (CP, CNP, and ATO), define ticket size, explain why detection relies on individualized baselines rather than population averages, and describe how e-commerce breaches trigger parallel attacks.

**Identity Fraud and Synthetic Identities**
- Define identity fraud and synthetic identity fraud (including thin credit files, credit bureaus, credit limits, and incubation), and explain the external validation mechanisms (including NBFC bank-statement verification) used to counter it.

**First-Party Fraud**
- Define first-party fraud (distinguishing friendly fraud from bust-out schemes), contrast it with third-party fraud and ordinary credit default, and explain its hybrid modelling requirements.

**Internal Manipulation and Organised Fraud Rings**
- Distinguish internal fraud from external abuse and explain how organised fraud rings evade per-account thresholds across external typologies.

**Comparative Summary and Architectural Implications**
- Compare transaction fraud, identity fraud, first-party fraud, and organised fraud rings across perpetrator status, data signature, and detection signals, explaining why banks deploy multiple specialized models.

### Why Fraud Detection Is Harder Than Credit Risk Modelling

**Extreme Class Imbalance**
- Compare class imbalance in fraud detection vs. credit risk, explain why naive classifiers fail, and state essential imbalance-mitigation techniques.

**The Adversarial, Moving-Target Dynamic**
- Contrast fraudster adaptation against borrower behaviour, define adversarial concept drift relative to passive drift, and explain implications for monitoring and retraining cadence.

**Label Uncertainty and Reporting Delay**
- Contrast credit-risk delinquency clocks against fraud dispute/chargeback lifecycles, and explain how label maturity lag and silent unreported fraud distort training and recent evaluation.

**Precision–Recall Trade-Offs at Operational Scale**
- Define false declines (customer insult), operational review cost, customer friction/churn cost, and fraud exposure, and explain why raw accuracy or isolated counts cannot compare fraud models.

**Diagnostic EDA Habits and Production Evaluation Guardrails**
- State the pre-modelling fraud-rate benchmarking diagnostic and the four production evaluation guardrails (chronological splitting, label maturity, review capacity metrics, and per-typology recall).

## 8.2 Feature Engineering for Fraud Detection

### Velocity Features and Sliding Time Windows

**Core Velocity Feature Definitions**
- Define velocity features (contrasting payment velocity with physics), explain the adversarial urgency behind bursty patterns, and explain the four core velocity feature types (including card testing and impossible travel).

**Multi-Horizon Window Selection Trade-Offs**
- Analyze the responsiveness-vs.-noise trade-off across short vs. long rolling windows and explain the multi-horizon production strategy.

### Behavioural Baselines and Personalised Ratios

**Personalised Baselines and Relative Normalization**
- Define behavioural baseline features (including ticket size, MCCs, geography, and devices) and formulate and interpret personalised velocity and amount ratio features.

### Network and Graph-Based Features

**Representing Transaction Networks as Graphs**
- Explain how transaction network graphs ($G=(V,E)$, device fingerprints, P2P edges) surface coordinated rings invisible to single-account features.
- **Worked Example (Exposing a Fraud Ring Invisible to Velocity Features):** Three separate customer accounts are opened on three different days under unrelated identities, each executing modest purchases that pass individual velocity and baseline rules, yet all three share the same registered device fingerprint and physical delivery address. Explain how a graph representation surfaces this attack.

**Core Graph Metrics for Fraud Detection**
- Define degree centrality, shared attribute counts, and community detection for downstream fraud classifiers.

**Operational Architecture: Real-Time vs. Batch Computation**
- Explain why production platforms separate fast real-time counters from periodic batch graph analytics.

**Shared Industry Defenses: Mule Accounts and MuleHunter.ai**
- Define mule accounts (including PAN/Aadhaar sourcing) and multi-bank layering, and describe RBIH's `MuleHunter.ai` milestones and cross-bank governance challenges.

## 8.3 Modelling Approaches, Threshold Economics, and Real-Time Deployment

### Supervised, Unsupervised, and Semi-Supervised Paradigms

**Supervised Learning and Where Its Assumptions Break**
- State when supervised fraud models excel and when adversarial shift breaks their distributional assumption.

**Unsupervised Anomaly Detection**
- Explain unsupervised anomaly detection (Isolation Forests and clustering) and evaluate its zero-day strengths vs. false-positive trade-offs.

**Semi-Supervised Learning and Hybrid Production Systems**
- Define semi-supervised learning and the three-layer hybrid production architecture, comparing all four paradigms.

### Real-Time Scoring Architecture and Production Constraints

**Strict Latency Constraints and the Feature–Latency Trade-Off**
- State the real-time latency budget, analyze the feature–latency trade-off, and contrast online feature stores with legacy overnight batch scoring.

**End-to-End Real-Time Scoring Pipeline and Graded Responses**
- Trace the four stages of the real-time scoring pipeline, graded response routing, step-up verification mechanisms (OTP/3DS, CAPTCHA, card-grid, WhatsApp, outbound calls), and defense-in-depth behind static controls (CVV, social engineering).

**Post-Deployment Failure Modes**
- Define UAT and explain the four post-deployment operational failure modes.

### Cost-Sensitive Threshold Optimization and Business Governance

**Total Cost Formulation and Worked Optimization**
- Formulate the three-part total expected operational cost equation and analyze how sliding $\tau$ shifts each cost term.
- **Worked Example (Threshold Cost Optimization Under Varying Friction Costs):** A bank scores $1{,}00{,}000$ transactions containing $200$ frauds under three thresholds: Threshold A (flags $150$, $90$ true frauds), Threshold B (flags $600$, $140$ true frauds), and Threshold C (flags $2{,}500$, $175$ true frauds). Missed fraud costs ₹$10{,}000$ and alert review costs ₹$100$ per flagged transaction. (1) Compute total cost for A, B, and C at ₹$300$ friction cost and identify the cheapest threshold; (2) recompute at ₹$3{,}000$ friction cost and identify the cheapest threshold; (3) explain who sets friction cost, how it varies by segment, and how it is estimated using complaints, churn, and CLV.

### Continuous Monitoring, Retraining, and Explainability

**Closing the Feedback Loop**
- List the daily monitoring signals, justify rapid retraining cadences, and trace the closed-loop deployment lifecycle.

**Post-Hoc Explainability and Reason Codes**
- Explain how SHAP resolves the accuracy–transparency tension to support investigator adjudication and regulatory reason codes.

## 8.4 Experiential Learning: Hunting Card Fraud Under a Review Budget

### Lab Scenario, Constraints, and Evaluation Framework

**Business Context, Constraints, Metrics, and Helpers**
- Summarize the NovaCard Bank lab scenario, chronological splits, $1.5\%$ review budget, latency SLA, and prohibited post-investigation fields.
- Formulate and interpret PR-AUC, Recall@Budget, Precision@Budget, Value Caught %, and Recall by Fraud Type.
- Explain the causal design of `add_past_window` and `add_past_distinct` and why they differ regarding current-row inclusion.

### Structured Lab Workflow (Steps 1–9)

**Lab Investigation Tasks and Analytical Questions**
- **Step 1 (Time-Ordered Splits & Data Audit):** Sort `card_transactions.csv`, construct `TRAIN`/`VAL`/`TEST` masks, audit fraud rates and review quotas, and justify chronological splitting and dropping `fraud_type`/`fraud_reported_at`.
- **Step 2 (Raw Baseline):** Fit class-weighted `LogisticRegression` on `RAW` payload features, score `VAL`, and explain omitting global accuracy.
- **Step 3 (Velocity & Behavioural Features):** Engineer the nine causal `VEL` features, verify checkpoint `T0004114`, refit Logistic Regression on `RAW + VEL`, and identify a leaky feature example.
- **Step 4 (Gradient Boosting vs. Logistic Regression):** Train class-weighted `HistGradientBoostingClassifier` on `RAW + VEL`, compute `permutation_importance`, and evaluate permutation-importance limits and interpretability trade-offs.
- **Step 5 (Test Diagnosis & Unsupervised Layer):** Score `TEST` once with Gradient Boosting (`recall_by_type`), compare against unlabelled `IsolationForest`, and diagnose what both miss on Type `C`.
- **Step 6 (Network Feature, Interim Rule & Feedback Loop):** Engineer `cards_per_device_24h`, inspect its distribution, evaluate interim rules $k \in \{2, 3, 4, 5\}$ on `TEST`, and retrain on days $0$–$74$ for days $75$–$89$, analyzing rule brittleness and label-maturity assumptions.
- **Step 7 (Real-Time Readiness):** Benchmark single-row mean and p99 latency, explain SLA impact, map feature groups to live/online-store/batch tiers, and identify the true latency bottleneck.
- **Step 8 Stretch (Label Delay Simulation):** Construct $\tilde{y}^{(d)}_i$, evaluate validation distortion across days $60/75/90$, test training on day-$45$ immature labels, and assess production risk.
- **Step 9 & Reflection (Executive Recommendation & Safeguards):** Structure the executive memo to the Head of Fraud Operations and specify mandatory pre-deployment safeguards prior to automated declines.
