In Week 7, we built transparent, regulatory-grade credit scorecards to evaluate whether honest borrowers have the ability and willingness to repay a loan over months or years, making a single deliberate underwriting decision at origination. Week 8 pivots to the second major applied classification vertical in banking—payment and financial fraud detection—which looks superficially like the same binary supervised task ($y = 0$ legitimate versus $y = 1$ fraudulent), yet unfolds inside a radically different operational arena: an adversarial, millisecond-latency battlefield where intelligent attackers actively probe your defenses, exploit gaps in the global payment plumbing, and adapt their tactics the moment a model catches on.

Over the next four sections, we trace the complete engineering and business lifecycle of a modern fraud defense system. Section 8.1 opens by mapping how real payment rails and dispute cycles operate, contrasting the major fraud typologies, and dissecting the four structural forces that break standard machine learning assumptions. Section 8.2 turns bare transaction timestamps into rich predictive context through rolling velocity features, individualized behavioural baselines, and cross-account transaction graphs—including industry-wide mule-account networks like India's `MuleHunter.ai`. Section 8.3 connects modelling paradigms (supervised, unsupervised, and hybrid layers) to $100\text{-millisecond}$ real-time scoring architectures, graded customer responses, cost-sensitive threshold economics, closed-loop retraining, and post-hoc SHAP explanations. Finally, Section 8.4 puts every piece to work in the NovaCard Bank hands-on investigation, hunting card fraud under a strict $1.5\%$ human review budget, uncovering a hidden device-sharing ring, benchmarking inference latency, and simulating label reporting delay.

# 8.1 Fraud Typologies and Why Fraud Detection Is Hard

Before writing a single line of modelling code, we have to understand the financial plumbing that generates fraud data. When a **cardholder** taps a debit or credit card at a physical checkout terminal or clicks "Pay" on an e-commerce website, the transaction travels along a multi-party **payment rail** in two distinct phases that data scientists new to banking frequently conflate: **authorization** and **settlement**. In computer science, *authorization* means checking access-control permissions (like OAuth scopes or role-based access). In payment operations, **authorization** is a real-time financial promise: the **merchant** sends the payment request through its **acquirer** (the merchant's bank) across a **card network** (such as Visa, Mastercard, or RuPay) to the **issuer** (the cardholder's bank), which must decide within a fraction of a second whether the card is valid, funds or credit limits are available, and the transaction looks genuine enough to approve. No actual cash moves at that instant; the issuer merely reserves the funds. Actual inter-bank transfer of money—**settlement**—occurs later in batched clearing cycles, typically hours or a day afterward.

Why does this split matter so deeply for ML design? Because if the issuer approves a fraudulent payment during authorization and lets it settle, clawing back funds afterward requires a formal **chargeback** (a payment reversal initiated when the cardholder later disputes an unauthorized charge with their issuer, triggering an inter-bank claim back to the merchant or leaving the issuer to absorb the loss depending on card-network liability rules). Preventing fraud *before* authorization stops money from ever leaving the vault; detecting it weeks later through chargebacks leaves the bank fighting over already-vanished cash. With that operational lens in place, we can examine *what* we are hunting across distinct fraud typologies and *why* the data-generating process behind fraud breaks conventional ML habits.

## Major Fraud Typologies

Financial fraud is not a single monolithic behaviour. A criminal swiping a cloned credit card at a retail terminal, an adversary quietly incubating a fabricated identity for months before maxing out a credit line, a genuine borrower taking a loan with zero intention of repaying it, and an insider quietly doctoring internal bank ledgers are all forms of fraud—yet the footprints they leave in institutional data look almost nothing alike. Detecting fraud reliably begins with recognizing the exact mechanism and evidentiary signature of each typology.

### Transaction Fraud

> [!abstract] Definition: Transaction Fraud
> **Transaction fraud** occurs when an unauthorized third party uses stolen or compromised payment credentials—such as a stolen credit card number, a cloned physical card, or compromised account login credentials—to execute unauthorized transactions on an existing, genuine customer's account.

This is the most familiar form of payment crime, spanning both **card-present (CP)** fraud (for example, using a stolen or physically cloned card at a store terminal), **card-not-present (CNP)** fraud (making online e-commerce purchases with a stolen card number, expiry date, and security code without presenting the physical plastic), and **account takeover (ATO)** (where an attacker steals a genuine customer's online banking or wallet login credentials and hijacks the account remotely). Imagine a customer whose normal **ticket size**—in banking and payments, *ticket size* means the monetary value of a single transaction or loan, not a help-desk support ticket—sits comfortably between ₹$5{,}000$ and ₹$10{,}000$. Suddenly, their card records a ₹$1{,}00{,}000$ spike or three rapid purchases of ₹$70{,}000$, ₹$80{,}000$, and ₹$55{,}000$ within an hour. In institutional logs, transaction fraud characteristically manifests as a sharp, abrupt deviation from that specific customer's established routine: an unusually large purchase, activity in an unfamiliar geography, or a sudden rapid-fire burst of payments.

Because transaction fraud exploits a *genuine existing account*, the primary detection mechanism is fundamentally comparative: we compare each incoming payment against that individual customer's own historical behavioural baseline rather than against a generic population-wide average. What counts as wildly anomalous varies drastically from one cardholder to another—a ₹$50{,}000$ charge might be an emergency red flag for a college student yet completely routine for a frequent corporate traveller.

One major real-world vector for CNP transaction fraud stems directly from e-commerce convenience: shoppers routinely save their card details on merchant portals to avoid re-typing them at checkout. Because any web application or merchant portal is a man-made software system capable of being breached, hackers can exfiltrate stored card credentials in bulk—not merely for a single victim, but across thousands of cardholders simultaneously—setting the stage for coordinated, parallel attacks across the entire payment network.

### Identity Fraud and Synthetic Identities

> [!abstract] Definition: Identity Fraud and Synthetic Identity Fraud
> **Identity fraud** occurs when a fraudster uses another real person's stolen identity—or a **synthetic identity** constructed by blending genuine and fabricated personal attributes—to open brand-new financial accounts fraudulently.

In recent years, **synthetic identity fraud** has emerged as one of the fastest-growing threats across retail lending and cards. Rather than impersonating an entire real person (who might quickly notice strange accounts on their credit report), a fraudster pairs a genuine, valid national ID number—frequently belonging to a child or an individual with a **thin credit file** (someone with little or no prior borrowing history recorded at a **credit bureau**, the centralized agency such as CIBIL, Experian, or Equifax that aggregates repayment records across lenders, meaning no active borrower is routinely monitoring that file)—with a completely fabricated name, phone number, and address. Crucially, the adversary does not steal on day one. Instead, they patiently incubate the fabricated profile over several months, making small purchases and timely repayments to build a clean bureau score and earn progressively higher **credit limits** (the maximum revolving borrowing cap a bank extends on a credit card or credit line), before abruptly maxing out every available rupee of credit and disappearing completely.

Why is identity fraud structurally harder to detect than transaction fraud? Because there is **no genuine prior customer** whose historical baseline you can compare against. The account is fraudulent from the very moment it is opened; there is no earlier "normal" period in internal transaction logs to serve as a clean reference point. Consequently, identity fraud detection leans far more heavily on cross-referencing and validating applicant information at onboarding against external, independent data sources—such as credit bureau records, government identity databases, and automated document-verification platforms. For instance, Indian **Non-Banking Financial Companies (NBFCs)**—regulated financial institutions that extend loans and credit products without holding a full retail banking licence to accept demand deposits—verify online bank statements and salary-credit PDFs through specialized fintech verification services such as **Perfios** or **Novel Patterns**, which inspect underlying bank transaction trails and document metadata to confirm that stated income credits are authentic rather than digitally forged PDFs.

### First-Party Fraud

> [!abstract] Definition: First-Party Fraud
> **First-party fraud** occurs when the genuine account holder, using their own real identity, deliberately intends to defraud the financial institution from the outset—such as taking out a loan with no intention of repaying it, or making legitimate purchases on credit with the premeditated intent to dispute the charges later.

Unlike both transaction fraud and identity fraud, there is **no impersonation** whatsoever in first-party fraud: the real customer is the perpetrator. One common form is **friendly fraud** (abusive chargebacks), where a cardholder buys goods or services intentionally and then falsely files a dispute claiming the charge was unauthorized or never delivered so they can keep both the merchandise and the refund. In even more lucrative **bust-out** schemes (often orchestrated by coordinated groups rather than lone actors), perpetrators use their own authentic identities to cultivate clean, respectable credit histories over one to two years—paying scheduled loan **instalments** faithfully—solely to qualify for a very large personal loan or credit line, draw down the entire limit, and deliberately stop paying.

Here we encounter a classic overloaded concept linking Weeks 7 and 8: **default**. On the bank's accounting ledger, a first-party bust-out looks virtually indistinguishable from ordinary credit default caused by genuine financial distress (such as job loss or a medical emergency). Yet the underlying data-generating process is completely different: distinguishing *deliberate intent to defraud* from *involuntary inability to pay* makes first-party fraud notoriously difficult to isolate. As a result, financial institutions treat it as a specialized hybrid discipline that blends traditional credit risk modelling (from Week 7) with targeted fraud-specific behavioural and investigative signals (such as sudden rapid cash advances or coordinated applications across multiple lenders simultaneously).

### Internal Manipulation and Organised Fraud Rings

Beyond the three primary external typologies, two additional structural realities shape how institutions design fraud defenses:

1. **Internal Fraud:** Employees or trusted insiders quietly manipulating internal bank records, approval workflows, or ledger entries leave entirely different audit trails from external card or loan abuse, requiring internal access-control and audit-log analytics rather than customer-facing payment models.
2. **Organised Fraud Rings:** High-impact financial fraud is rarely committed by an isolated amateur acting alone. Organised syndicates coordinate across dozens or hundreds of seemingly unrelated accounts, deliberately fragmenting their activity so that every individual account stays comfortably beneath single-account alert thresholds. A ring might steal a batch of cards from a compromised e-commerce portal and execute simultaneous small-value purchases in parallel across dozens of cards, reuse a small pool of stolen identity credentials across many synthetic profiles, or route stolen funds through a long chain of connected accounts to obscure the origin of the money before cashing out.

Notice how organised fraud rings cut across all three major external typologies simultaneously—combining stolen credentials, synthetic identities, and coordinated first-party bust-outs. Catching them requires zooming out from isolated transactions to examine inter-account relationships through network and graph features (Section 8.2).

### Comparative Summary and Architectural Implications

Because each fraud typology leaves a fundamentally different evidentiary signature in institutional data, a single one-size-fits-all classifier rarely performs well across all categories. In practice, financial institutions maintain **multiple specialized models**—one tuned for real-time card authorization, another for onboarding identity verification, another for first-party credit abuse, and graph pipelines for syndicate discovery—each engineered around the data sources and signals specific to its target typology.

| Fraud Typology | Perpetrator & Account Status | Core Data Signature | Primary Detection Signals |
| :--- | :--- | :--- | :--- |
| **Transaction Fraud** | External third party exploiting a genuine, existing account (CP, CNP, or ATO) | Sudden deviation from the account's normal ticket size, location, or cadence | Rich per-customer behavioural history, individualized baselines, real-time velocity features |
| **Identity Fraud (incl. Synthetic)** | External third party opening a brand-new account with stolen or blended credentials | No genuine internal baseline; patient credit-building ("incubation") followed by abrupt max-out | Cross-referencing external independent sources (credit bureaus, government ID databases, income/bank statement verification such as Perfios or Novel Patterns) |
| **First-Party Fraud** | Genuine account holder using their own real identity with deliberate intent to defraud | Resembles ordinary credit default on the surface; intentional bust-out non-repayment or abusive chargeback disputes | Blend of credit risk scorecards (Week 7) and fraud-specific behavioural/investigative signals |
| **Organised Fraud Rings** | Coordinated syndicates operating across many accounts simultaneously | Low per-account activity that evades individual thresholds; shared infrastructure or chained fund flows | Network and graph-based features (shared devices, addresses, geolocation coordinates, community clusters) |

Recognizing these distinct typologies explains *what* data signals we must collect. Yet even when you focus on a single typology like card transaction fraud, four structural properties of the fraud environment still break textbook supervised learning workflows far more severely than in credit risk.

## Why Fraud Detection Is Harder Than Credit Risk Modelling

Even though credit default prediction (Week 7) and fraud detection (Week 8) both output a binary probability $P(y = 1 \mid X)$, four operational realities make fraud detection uniquely punishing for naive ML pipelines.

### Extreme Class Imbalance

In Week 6, we saw that class imbalance complicates financial classification; payment fraud pushes that imbalance to an extreme. Whereas credit default rates in a typical retail loan portfolio sit around $2\%$ to $5\%$, healthy payment rails only function when the vast majority of commerce is genuine, so fraud rates typically fall well below $1\%$ of total transaction volume—and in well-defended card systems, considerably below $0.1\%$ (one-tenth of one percent).

To appreciate the scale, consider a bank processing $1{,}000{,}000$ transactions per day. At a $0.1\%$ fraud rate, only $1{,}000$ transactions are fraudulent against $999{,}000$ legitimate ones. A naive classifier trained on untouched raw data achieves $99.9\%$ accuracy simply by predicting "legitimate" for every single swipe, learning virtually nothing useful about the fraud class because positive gradient signals are drowned out by overwhelming negatives. Imbalance-handling strategies from Week 6—such as **SMOTE**, **undersampling**, and **class weighting**—are therefore not optional polish in fraud analytics; they are strictly essential for training models that actually rank rare frauds near the top.

### The Adversarial, Moving-Target Dynamic

What fundamentally separates fraud detection from credit risk modelling is the presence of an **intelligent adversary**. An ordinary retail borrower does not reverse-engineer a bank's credit scorecard to invent clever ways to default undetected; consequently, a well-calibrated credit scorecard remains stable and predictive for long stretches with only periodic recalibration.

A fraudster, by contrast, is engaged in an active strategic game against the bank—often wielding comparable technical tooling, automation scripts, and domain knowledge. The moment a syndicate notices that transactions above ₹$25{,}000$ or rapid bursts on a single card are being declined, they immediately probe for blind spots and adapt their tactics (for example, switching to smaller ticket sizes distributed across dozens of cards). This creates **adversarial concept drift**—notice how *drift* takes on a sharper meaning in fraud than in ordinary ML! Rather than passive seasonal or demographic shifts in feature distributions, adversarial drift means an active opponent deliberately mutating $P(X \mid y = 1)$ within weeks or even days specifically to defeat your decision boundary. Consequently, a fraud model aims at a constantly moving target and demands continuous monitoring and far more frequent retraining than a credit scorecard.

### Label Uncertainty and Reporting Delay

In credit risk, the ground-truth target label is relatively unambiguous and arrives on a predictable clock: a borrower misses scheduled payments, and once a fixed **delinquency window** passes (such as $90$ days past due), the loan is definitively recorded as in default.

In payment fraud detection, ground-truth labels suffer from severe **delay and uncertainty**, driven directly by the customer dispute and chargeback lifecycle:

- **Reporting Delay (Label Maturity Lag):** Unless the bank catches a fraud live or the cardholder spots an instant SMS alert, a fraudulent charge is typically discovered only weeks—or even $30$ to $90$ days—after it occurred, when the victim reviews their monthly billing statement, calls the issuer, and files a formal dispute/chargeback that investigators must verify before flipping the record from $y = 0$ to $y = 1$.
- **Unreported Fraud (Silent Label Noise):** Some genuinely fraudulent transactions—especially small-value probes or subtle recurring charges—are never noticed or reported by customers at all.

As a result, historical training datasets systematically undercount true fraud, quietly injecting **one-sided label noise** by mislabelling genuine fraudulent transactions as legitimate ($y = 0$). Even more dangerously, the most recent days or weeks of any transaction log appear artificially "cleaner" (displaying a lower apparent fraud rate) purely because customer disputes for those days have not yet matured. Any fraud data scientist must explicitly account for this **label maturity lag** when slicing training data and evaluating recent model performance.

### Precision–Recall Trade-Offs at Operational Scale

At the sheer volume of modern payment networks, tiny error rates explode into massive daily business consequences. Suppose a payment processor scores millions of transactions every day. Even a classifier boasting $99\%$ precision—meaning only $1\%$ of flagged transactions are false alarms—still generates a large absolute flood of **false positives** daily.

In payment operations, wrongly blocking or delaying a legitimate transaction is known as a **false decline** (often called **customer insult** in retail banking), and every false positive imposes two distinct economic costs:

1. **Operational Review Cost:** Human fraud investigators or contracted transaction-monitoring call-center agents must be staffed and paid to examine queued alerts and telephone cardholders to verify legitimate payments.
2. **Customer Friction and Attrition Cost:** Notice that **friction** is another overloaded term—not mechanical resistance, as in physics, but any checkout delay, authentication hurdle, or false decline that interrupts an honest shopper. Blocking or holding an urgent, legitimate payment (say, at an airport ticket counter or hospital billing desk) humiliates and frustrates valuable cardholders who generate substantial bank revenue, driving complaints, losing "top-of-wallet" preference (the customer switches to a competitor's card for future purchases), and triggering outright customer **churn** (account closure and attrition to rival banks).

Conversely, every **false negative** (missed fraud) creates direct financial loss—the bank's unrecovered **fraud exposure** (note how *exposure* in finance means the monetary amount at risk of loss, rather than photographic lighting or epidemiological contact). Balancing precision against recall cannot rely on intuition alone, especially when two candidate models exhibit close true-positive ($TP$) and false-positive ($FP$) counts across $1{,}000{,}000$ transactions—for instance, comparing Model 1 ($100\text{ FP}$, $200\text{ TP}$) against Model 3 ($5\text{ FP}$, $100\text{ TP}$). Neither global accuracy nor a single isolated confusion-matrix count tells you which model to deploy; the optimal choice depends on jointly evaluating precision, recall, and the explicit asymmetric rupee cost of every error type (which we formalize mathematically in Section 8.3).

### Diagnostic EDA Habits and Production Evaluation Guardrails

Before training any fraud classifier, disciplined practitioners embed one essential exploratory data analysis (EDA) sanity check and four non-negotiable operational guardrails into every workflow:

> [!warning] Benchmark Your Dataset's Fraud Rate First
> Before training a single model, compare your dataset's observed fraud rate against established industry benchmarks for that specific product and market:
> - **Suspiciously High Fraud Rate:** Often indicates a biased historical sample (such as pre-filtered alert logs rather than all transactions) or a labelling pipeline bug rather than true population incidence.
> - **Suspiciously Low Fraud Rate:** Strongly signals severe underreporting or immature, delayed dispute labels in recent periods.

Alongside that sanity check, four operational guardrails govern honest fraud evaluation:

1. **Split by Time, Never at Random:** Because fraud tactics continuously evolve, random train–test splits leak temporal attack patterns across folds and wildly overstate performance. Only a chronological future holdout window provides an honest simulation of deployment.
2. **Account for Label Delay:** Immature labels make recent days appear cleaner than they truly are, artificially depressing measured precision (because unreported true frauds get scored as false positives) and distorting PR-AUC on recent windows.
3. **Evaluate at Operational Review Capacity:** Human investigation teams have a fixed headcount and therefore a **fixed daily review budget**—they can inspect only the top-$k$ riskiest alerts per day. Judge models by **precision-at-capacity** and **alert capture rate** (how many true frauds and fraudulent rupees land inside that top-$k$ queue), rather than relying solely on global accuracy or ROC-AUC.
4. **Inspect Recall by Fraud Type:** A comforting aggregate recall score can easily mask catastrophic failure ($0\%$ recall) on a newly emerged fraud tactic that the model has never seen before.

Understanding why raw transactions and standard ML assumptions break down points directly to our next challenge: if a single bare payment record rarely reveals intent on its own, how do we manufacture high-signal behavioural and relational context out of streaming transaction logs? That is the craft of Section 8.2.

---

# 8.2 Feature Engineering for Fraud Detection

A single payment viewed in isolation almost never confesses whether it is fraudulent. A ₹$5{,}000$ purchase at an electronics merchant could be completely routine—or it could be the third rapid-fire attempt in ten minutes on a card that sat dormant for three months, initiated from a smartphone that has already tested twelve other cards this morning. Fraud detection models derive the lion's share of their predictive power not from exotic model architectures, but from **contextual feature engineering**: capturing bursty urgency through velocity features, personalizing expectations through individualized behavioural baselines, and exposing coordinated syndicates through network and graph-based features.

## Velocity Features and Sliding Time Windows

Notice first that **velocity** is a classic overloaded term. In physics, velocity is displacement per unit time with direction; in payment risk analytics, velocity describes how fast transactions, rupees, or distinct entities are accumulating on an account right before a new payment arrives.

> [!abstract] Definition: Velocity Feature
> A **velocity feature** measures the rate, frequency, cumulative monetary volume, or entity diversity of a specific activity over a defined sliding (rolling) window of strictly past time $[t - w, t)$ immediately preceding an incoming transaction at timestamp $t$.

Why are velocity features the single most widely used feature family in payment fraud analytics? The intuition follows straight from adversary economics: the instant a criminal acquires compromised card details or hijacks an account, they know the clock is ticking before the genuine cardholder spots an SMS transaction alert and freezes the card. Consequently, fraudsters try to extract maximum monetary value as quickly as possible, generating a bursty, rapid-fire cadence that looks nothing like ordinary human shopping behaviour. Because an attack unfolds over minutes rather than weeks, velocity counters must be updated dynamically in near-real time as each new authorization request streams in.

### Core Velocity Feature Definitions

Four concrete velocity patterns form the operational backbone of production card-fraud engines:

1. **Transaction Count over Short Rolling Windows (e.g., $1\text{ hour}$, $24\text{ hours}$):** Counts how many transactions have occurred on a card or account during $[t - w, t)$, directly exposing sudden, rapid-fire spending sprees.
2. **Cumulative Spend over a Rolling Window:** Sums the total monetary value transacted over $[t - w, t)$, catching adversaries who split a large theft into multiple modest-sized purchases specifically designed to stay beneath single-transaction alert rules.
3. **Distinct Merchant Count over a Short Window:** Counts how many distinct merchants a card has hit in a brief period (such as $10\text{ minutes}$ or $1\text{ hour}$). Rapidly touching many unrelated merchants is the classic signature of **card testing**: when fraudsters buy bulk batches of stolen card numbers from a data breach, many cards are already expired or blocked, so attackers run automated tiny-value probes (such as small online donations or low-cost digital purchases) across dozens of merchants to verify which stolen cards are still active before launching high-value purchases.
4. **Distinct Geographic Locations (or Coordinates) over a Short Window:** Tracks distinct cities or latitude–longitude coordinates associated with recent payments. A card swiped in Mumbai and appearing at a merchant in London twenty minutes later triggers an **impossible travel** signal—a geographic sequence physically impossible for one genuine cardholder to perform.

### Multi-Horizon Window Selection Trade-Offs

Choosing the rolling lookback length $w$ introduces a direct responsiveness-versus-noise trade-off:

- **Very Short Windows (e.g., $5\text{ minutes}$):** Excel at catching automated card-testing bursts almost instantaneously, but generate noisy false positives when a legitimate shopper pays for several genuine items in quick succession (for example, tapping a card at a coffee shop, a bookstore, and a parking kiosk inside a shopping mall).
- **Longer Windows (e.g., $7\text{ days}$):** Smooth out normal short-term shopping bursts and capture slower cumulative account drainage, but react far too sluggishly to stop a fast-moving takeover while it is still underway.

> [!note] Multi-Horizon Feature Engineering
> Rather than guessing a single "optimal" time horizon upfront, strong production fraud platforms compute the exact same velocity statistic across **multiple simultaneous window lengths**—for example, $1\text{ hour}$, $24\text{ hours}$, and $7\text{ days}$—and allow the downstream model to learn which horizon (or interaction across horizons) best separates fraud from legitimate commerce for each attack pattern.

Raw velocity counts already uncover bursty urgency, yet a count of three transactions or ₹$50{,}000$ in spend still lacks one vital anchor: *whose* card is this? To make anomalies comparable across vastly different lifestyles and incomes, we pair short-term velocity with personalized long-term baselines.

## Behavioural Baselines and Personalised Ratios

Velocity features become dramatically more discriminating when anchored to **behavioural baseline features**—long-term statistical profiles summarizing what "normal" looks like for each individual customer over weeks or months. A customer's behavioural baseline captures attributes learned strictly from their own prior history, including:

- Typical average and maximum ticket size (for instance, ₹$5{,}000$–₹$10{,}000$ for a routine retail saver versus ₹$50{,}000$ for a frequent corporate traveller).
- Usual **Merchant Category Codes (MCCs)**—the standardized four-digit industry codes assigned by card networks to classify a merchant's business type (such as grocery stores, airlines, jewellery, or online electronics)—alongside previously visited individual merchants.
- Normal geographic footprint (home cities or countries) and previously seen registered devices.

Consider why universal hard-coded cutoffs fail without baselines: a single ₹$50{,}000$ purchase is completely unremarkable for a high-spending executive whose monthly baseline sits at that level, yet deeply suspicious for a customer who has never spent more than ₹$5{,}000$—even if both payments exhibit the exact same raw $1$-hour velocity count.

To place every cardholder on a unified, comparable anomaly scale, production fraud models engineer **personalised ratio features** that normalize live incoming activity against that customer's own historical baseline:

$$
\text{Velocity Ratio}_{i,t} = \frac{\text{Current-Hour Transaction Count}_{i,t}}{\text{Customer } i\text{'s Typical Average Hourly Transaction Count}}
$$

$$
\text{Amount Ratio}_{i,t} = \frac{\text{Current Transaction Amount}_{i,t}}{\text{Customer } i\text{'s Historical Rolling Average Transaction Amount}}
$$

Let us unpack every piece of these two ratios in plain financial English. The subscript $i$ identifies an individual cardholder or account, and $t$ marks the exact arrival timestamp of the incoming payment. In each fraction, the numerator captures what is happening *right now* (how many swipes hit card $i$ in the current hour, or the rupee ticket size of the transaction awaiting authorization), while the denominator anchors what is *typical* for customer $i$ based strictly on their past history (their historical average hourly swipe count, or their rolling past average spend per transaction). A ratio near $1.0$ means "business as usual" for that specific person; as the ratio climbs sharply to $5$, $10$, or $20$, it signals an extreme personal departure—regardless of whether customer $i$ normally spends ₹$500$ or ₹$50{,}000$. By dividing live behaviour by an individualized historical expectation (with sensible default handling such as $1.0$ when a brand-new card has no history yet, as we will implement in Section 8.4), these dimensionless ratios generalize cleanly across heterogeneous customer bases. This general principle—scoring deviation relative to an individualized baseline rather than a population-wide threshold—recurs across anomaly detection domains well beyond payments.

Even the smartest per-account velocity and baseline features, however, share one fundamental blind spot: they inspect each card one at a time. To catch organised syndicates that spread tiny attacks thinly across dozens of accounts, we have to step up from individual time series to networks.

## Network and Graph-Based Features

Individual velocity and behavioural baselines excel at detecting single-account compromise, yet organised fraud rings deliberately engineer around them. Suppose a syndicate steals $50$ card numbers from a breached e-commerce website and executes only two or three small-ticket purchases per card simultaneously. Examined in isolation, every single card looks completely ordinary and glides past every velocity and baseline threshold—yet in aggregate, the ring quietly extracts a substantial sum. Exposing distributed, coordinated crime demands zooming out from isolated transactions to the **structural relationships connecting entities**.

### Representing Transaction Networks as Graphs

> [!abstract] Definition: Transaction Network Graph
> A **transaction network** is modelled as a graph $G = (V, E)$, where the set of **nodes** (vertices) $V$ represents relevant financial and technical entities—such as customer accounts, payment cards, devices (captured via **device fingerprints**, composite digital signatures assembled from browser, operating-system, screen, and hardware attributes that identify a phone or laptop even if cookies are cleared), phone numbers, IP addresses, latitude–longitude locations, and physical shipping addresses—and the set of **edges** $E$ links any two nodes that share an observed interaction or common attribute (such as a **peer-to-peer (P2P)** fund transfer between two bank accounts, two accounts logging in from the same device fingerprint, or two seemingly unrelated e-commerce orders shipped to the same physical delivery address).

Once transactions and entity metadata are encoded into a graph $G = (V, E)$, organised fraud surfaces through **network topology**. While ordinary retail customers form sparse, mostly independent local neighbourhoods, a coordinated fraud ring forms a **tightly interconnected cluster** of accounts sharing devices, addresses, IP pools, or circular money flows with one another while remaining only loosely connected to the broader legitimate population.

> [!example] Example: Exposing a Fraud Ring Invisible to Velocity Features
> Three separate customer accounts are opened on three different days under what appear to be three completely unrelated individuals. Each account executes modest, unremarkable purchases that comfortably pass every individual velocity and behavioural baseline rule. However, inspecting entity metadata reveals that all three accounts share the exact same registered **device fingerprint** and ship their orders to the exact same **physical delivery address**. Explain how a graph representation surfaces this attack.

**Solution:**
In isolation, each account exhibits low transaction frequency, ordinary spend ratios, and zero single-account anomalies, so per-account velocity and baseline models assign all three low risk scores. When mapped onto a transaction network graph $G = (V, E)$, however, the three account nodes connect directly to a single shared device node and a single shared shipping-address node, forming a dense, tightly knit local cluster. Because three genuinely unrelated retail customers would virtually never share both an identical device fingerprint and an identical physical delivery address by coincidence, graph-derived **shared-attribute counts** and **community detection** features immediately spike for all three accounts, exposing the coordinated ring. $\blacksquare$

### Core Graph Metrics for Fraud Detection

Once the transaction network is constructed, structural properties of the graph are distilled into numerical features and fed directly into downstream classifiers alongside velocity and behavioural baselines:

1. **Degree Centrality:** Counts the number of direct edges connected to a node. A retail savings account transferring money to or receiving transfers from dozens of unrelated counterparties—or a single smartphone device or geolocation linked to twenty distinct payment cards—exhibits abnormally high degree centrality and immediately warrants heightened scrutiny.
2. **Shared Attribute Counts:** Quantifies how many distinct accounts or cards share a specific technical or physical identifier (such as the same device fingerprint, phone number, IP address, geolocation coordinates, or shipping address) within a defined lookback timeframe.
3. **Community Detection:** Unsupervised graph-partitioning algorithms that group a massive network into densely connected subgroups, automatically surfacing tightly knit rings of colluding accounts even when no single member account triggers an individual threshold.

### Operational Architecture: Real-Time vs. Batch Computation

While network features are uniquely lethal against organised syndicates, computing them at retail-bank scale introduces severe systems constraints. A large bank's full customer-entity graph easily spans tens of millions of nodes and billions of edges; running global multi-hop graph algorithms like community detection from scratch on every incoming card swipe would completely shatter millisecond authorization deadlines.

Consequently, real-world production fraud platforms rely on a **hybrid feature-computation architecture**:

- **Fast Real-Time Layer:** Lightweight rolling velocity counters, precomputed customer baselines, and simple streaming shared-attribute counters (for example, counting distinct cards seen on the same device over the preceding $24\text{ hours}$) are updated incrementally in fast-access online in-memory stores to inform immediate, real-time authorization decisions.
- **Periodic Batch Layer:** Computationally expensive global graph analytics (such as full-network community detection and deep multi-hop centrality scores) are recomputed periodically on a scheduled batch cadence—hourly or daily—to flag elevated-risk accounts and rings for proactive investigator review or to write pre-scored network risk flags into fast online lookup tables.

### Shared Industry Defenses: Mule Accounts and MuleHunter.ai

Even the most sophisticated single-bank graph hits a structural boundary: organised cybercrime syndicates rarely keep stolen funds inside one bank. Instead, they rely heavily on **mule accounts**—real bank accounts opened using rented, borrowed, or coaxed identity credentials (such as **PAN**, India's Permanent Account Number tax ID, and **Aadhaar**, India's biometric national ID, often sourced from unsuspecting or modestly compensated individuals in rural areas). Why do syndicates need mules? Because transferring stolen funds directly into the criminal's own bank account would allow law enforcement to trace and freeze the cash instantaneously. By bouncing stolen money rapidly across a multi-hop chain of mule accounts spanning several different banks (**layering**), syndicates obscure the money trail and withdraw cash before the originating bank catches up. Any individual bank sees only its own tiny slice of the graph and remains blind to upstream and downstream hops occurring at other institutions.

To close this cross-institution blind spot in India, the **Reserve Bank of India Innovation Hub (RBIH)** developed **`MuleHunter.ai`**, a shared AI-driven defense platform specifically engineered to detect mule-account networks across banking boundaries:

- It was initially piloted using transaction datasets contributed by two large public sector banks.
- On 12 May 2026, the Cybercrime Center and RBIH signed a Memorandum of Understanding (MoU) to coordinate industry-wide defenses against mule accounts.
- By 28 July, `MuleHunter.ai` had expanded to **29 banks** participating through a shared data platform.

Inter-bank fraud data sharing unlocks dramatically stronger cross-network visibility against syndicates, yet it simultaneously raises three fundamental governance questions that banks and regulators must solve together: how to safeguard customer **data privacy** across institutional boundaries, how to rigorously measure marginal gains in **detection accuracy**, and who bears legal and operational **accountability** when a shared platform triggers a wrongful flag or account freeze on a legitimate customer.

With velocity, behavioural baselines, and graph features assembled, we have rich signals ready for modelling. Yet turning those features into a live system raises three equally crucial questions: which learning paradigm can survive an adaptive adversary, how do we score transactions in under $100\text{ milliseconds}$ without infuriating genuine shoppers, and how do we choose economically optimal decision thresholds? Section 8.3 answers all three.

---

# 8.3 Modelling Approaches, Threshold Economics, and Real-Time Deployment

Turning engineered behavioural and graph signals into a live fraud shield rests on three coupled architectural choices: selecting a **modelling paradigm** resilient against an adaptive opponent, serving predictions within a strict **$100\text{-millisecond}$ real-time scoring pipeline**, and calibrating **cost-sensitive decision thresholds** anchored in customer economics and business governance.

## Supervised, Unsupervised, and Semi-Supervised Paradigms

In credit risk modelling (Week 7), supervised learning dominates almost exclusively because default mechanisms remain relatively stationary over years. In payment fraud detection, however, the adversarial moving-target dynamic gives unsupervised anomaly detection a far more prominent operational role alongside supervised classifiers.

### Supervised Learning and Where Its Assumptions Break

**Supervised learning** (such as Logistic Regression and Gradient Boosted Decision Trees) learns a direct mapping from contextual features $X$ to calibrated fraud probability $P(y = 1 \mid X)$ using confirmed, labelled historical fraud cases. It performs exceptionally well whenever an institution holds a substantial archive of verified labels covering recurring, well-understood attack typologies—such as classic stolen-card spending bursts or standard card-testing runs. Every core discipline from Week 6 transfers directly here: class weighting or resampling to handle sub-$1\%$ prevalence, chronological validation, and evaluation via PR-AUC and precision–recall curves.

Yet supervised classification rests on one fragile mathematical assumption: **the future fraud distribution $P_{\text{future}}(X \mid y = 1)$ will closely resemble the historical training distribution $P_{\text{train}}(X \mid y = 1)$**. Against an intelligent adversary, that assumption routinely shatters. The day a syndicate invents a brand-new attack vector—say, exploiting a fresh mobile wallet loophole or coordinating low-velocity attacks across a shared device farm that never occurred in the training window—a purely supervised model possesses zero positive examples of that behaviour and can silently assign it near-zero risk.

### Unsupervised Anomaly Detection

**Unsupervised anomaly detection** inverts the learning problem entirely. Instead of learning what *fraud* looks like from scarce, delayed historical labels, it learns the density and geometry of *normal, legitimate customer behaviour* from abundant unlabelled transaction streams and flags any payment that deviates sharply from that learned norm—regardless of whether the deviation matches any previously documented scam.

Two unsupervised techniques are workhorses in production fraud teams:

1. **Isolation Forests:** Recursively partition the feature space using random threshold splits across randomly selected features. Because rare, unusual transactions sit isolated far from dense clusters of ordinary shopping activity, they require **far fewer splits** (shorter average path lengths from tree root to leaf) to isolate than normal transactions, yielding high anomaly scores without ever seeing a single fraud label.
2. **Clustering-Based Methods:** Group historical transactions into dense behavioural clusters representing normal customer regimes and flag incoming observations that fall far outside every established cluster centroid.

Because unsupervised detectors require zero fraud labels, they excel at surfacing zero-day tactics and newly emerging fraud rings the very day they begin. Their inherent operational trade-off is lower precision on recurring known fraud compared to a strong supervised classifier, because **statistically unusual does not automatically mean malicious**: a loyal cardholder booking a once-a-year international flight or buying wedding jewellery looks wildly anomalous to an unsupervised model even though the transaction is completely legitimate.

### Semi-Supervised Learning and Hybrid Production Systems

Bridging the two extremes is **semi-supervised learning**, which combines a tiny handful of confirmed fraud labels—often all an institution has during the opening days of a brand-new attack wave—with a massive pool of unlabelled transactions to map out suspicious regions more effectively than either purely supervised or purely unsupervised models could alone.

In live retail banking, mature fraud platforms refuse to treat these paradigms as mutually exclusive; instead, they deploy a **multi-layered hybrid architecture**:

- **Primary Supervised Layer:** Trained on confirmed historical fraud to intercept recurring, well-understood attack typologies with high precision and recall.
- **Parallel Unsupervised Anomaly Layer:** Runs concurrently alongside the supervised classifier specifically to surface novel, previously unseen deviations that the supervised model was never trained to recognize.
- **Human Investigation & Feedback Bridge:** High-scoring alerts from either layer flow into the human fraud-investigation queue. Every confirmed fraud (or verified false positive) adjudicated by analysts is logged back into the labelled training corpus, systematically teaching the supervised layer to recognize the newly discovered tactic in subsequent retraining cycles.

| Paradigm | Label Requirement | Core Mechanism | Strengths | Key Limitations |
| :--- | :--- | :--- | :--- | :--- |
| **Supervised Learning** | Substantial confirmed historical fraud labels | Learns decision boundaries separating labelled fraud from legitimate transactions | High precision and recall on recurring, well-known fraud patterns | Blind to novel, zero-day fraud tactics absent from training data |
| **Unsupervised Anomaly Detection** | None (unlabelled transactions) | Learns normal behavioural density (e.g., Isolation Forests, clustering) and flags sharp deviations | Can catch brand-new, unseen fraud patterns immediately | Higher false-positive rate (unusual legitimate behaviour looks anomalous); lower precision than supervised models on known fraud |
| **Semi-Supervised Learning** | Small set of confirmed labels + large unlabelled pool | Leverages unlabelled distribution structure alongside sparse confirmed fraud examples | Bridges the gap when a new fraud pattern has only a handful of confirmed cases | Greater algorithmic and operational complexity |
| **Hybrid (Supervised + Unsupervised)** | Historical labels + ongoing investigator feedback | Runs supervised and unsupervised layers in parallel; analyst confirmations feed retraining | Combines high precision on known fraud with early detection of novel tactics | Requires investigator capacity and disciplined feedback-loop engineering |

Selecting the right hybrid modelling stack solves only half the deployment challenge. Even an ensemble with extraordinary PR-AUC in an offline notebook prevents zero rupees of loss if it cannot return an authorization score before the payment terminal times out—which brings us to real-time systems engineering.

## Real-Time Scoring Architecture and Production Constraints

When a shopper taps a card at a coffee shop or clicks "Pay Now" online, the entire global payment rail—merchant terminal $\to$ acquirer $\to$ card network $\to$ issuing bank $\to$ back to the terminal—must complete within roughly one to two seconds before the network aborts the transaction for timeout. Inside that brief window, the issuing bank has to check card validity, verify available balance or credit limit, run compliance filters, *and* score fraud risk.

### Strict Latency Constraints and the Feature–Latency Trade-Off

> [!theorem] Real-Time Fraud Scoring Latency Budget
> Production real-time payment fraud scoring operates under a strict end-to-end latency constraint of approximately **$100\text{ milliseconds}$** (one-tenth of a second)—and frequently much less—to avoid introducing noticeable checkout delay or payment-rail timeouts.

That unforgiving $100\text{ ms}$ ceiling directly governs both model design and data engineering:

1. **Inference Speed:** Deployed models must evaluate a single transaction almost instantaneously at runtime, ruling out sluggish multi-second architectures on the synchronous authorization path.
2. **The Feature–Latency Trade-Off:** Every extra engineered feature carries lookup, serialization, or computation overhead. Querying a cold historical database to aggregate rolling $30\text{-day}$ baselines or multi-hour distinct-merchant counts on the fly would shatter the $100\text{ ms}$ budget instantly.

Historically—even a decade ago—many banks ran fraud detection mainly through **overnight batch jobs**, scanning yesterday's settled ledger at night and handing investigators an alert queue the next morning. By the time a fraud was flagged or reported by the victim, inter-bank settlement had already completed, cash had been withdrawn or layered through mule accounts, and rolling back settled transactions was extraordinarily difficult and costly. Modern real-time architectures prevent losses *before* authorization by **precomputing and incrementally updating** customer baselines, sliding velocity counters, and network risk lookup tables inside ultra-fast **online feature stores** (in-memory key-value stores), turning runtime scoring into rapid millisecond lookups rather than heavy historical table scans.

### End-to-End Real-Time Scoring Pipeline and Graded Responses

A production real-time fraud scoring pipeline executes four tightly orchestrated stages inside that $100\text{ ms}$ window:

1. **Transaction Ingestion:** An incoming authorization request triggers an API call to the fraud scoring service carrying raw request fields (amount, timestamp, merchant and MCC, payment channel, card ID, device ID).
2. **Fast Feature Retrieval:** The service fetches precomputed customer behavioural baselines, incrementally updated streaming velocity counters, and recent batch-computed network risk attributes from a low-latency online feature store.
3. **Instantaneous Model Scoring:** The deployed model(s) evaluate the assembled feature vector in milliseconds, outputting a calibrated fraud probability or risk score $s \in [0, 1]$.
4. **Threshold Routing & Graded Response:** Rather than treating every elevated score as an immediate hard decline—which would trigger massive customer insult—the decision engine routes the transaction into a **graded response** using two business-approved thresholds $\tau_{\text{low}} < \tau_{\text{high}}$:
   - **Low Risk ($s < \tau_{\text{low}}$):** Automatically **approve** the payment seamlessly with zero customer friction.
   - **Medium / Elevated Risk ($\tau_{\text{low}} \le s < \tau_{\text{high}}$):** Pause the payment and trigger **step-up authentication / verification**—inserting an extra proof-of-identity hurdle only when risk is elevated so ordinary shoppers experience zero delay—before releasing funds. Concrete step-up mechanisms in retail banking include SMS or email **OTPs (One-Time Passwords)** (commonly delivered inside online **3-D Secure / 3DS** card-checkout challenges), bot/CAPTCHA checks, **multi-factor card-grid verification** (asking the cardholder to enter specific two-digit numbers mapped to alphabet-indexed squares printed on the back of Indian debit or credit cards), instant WhatsApp confirmation prompts, or an **auto-triggered outbound verification call** that pops customer and transaction details directly onto a human transaction-monitoring agent's screen.
   - **High Risk ($s \ge \tau_{\text{high}}$):** Automatically **decline / block** the transaction outright and alert both the cardholder and fraud operations.

> [!note] Defense-in-Depth Beyond Static Security Controls
> Static security checks—such as the **CVV** (Card Verification Value, the three-digit code printed on the back of a payment card), SMS OTPs, and physical card grids—provide vital preventive barriers, yet none is invincible in isolation. A fraudster who obtains a soft copy (photograph) of a card's grid or uses **social engineering** (psychologically manipulating a trusting victim over the phone or via a fake website into reading out an OTP) defeats static authentication completely. Real-time ML risk scoring supplies a dynamic behavioural guardrail operating silently *behind* static controls to catch abnormal behaviour even when credentials appear formally valid.

### Post-Deployment Failure Modes

Passing **User Acceptance Testing (UAT)**—pre-launch validation where business and operations teams test a new model on realistic historical samples—never guarantees smooth sailing once real cardholders hit the system. Four operational failure modes routinely emerge after go-live:

- **Scalability Bottlenecks:** Offline training and UAT test batches are tiny compared to peak live payment traffic (such as payday evenings or holiday flash sales); feature stores, API gateways, and scoring nodes must absorb massive concurrent throughput without request queuing.
- **Latency Degradation:** Appending complex new features, slow external API lookups, or poorly indexed database joins silently pushes tail response times past the $100\text{ ms}$ ceiling, triggering checkout failures.
- **Data and Concept Drift:** Both benign calendar shifts (such as Diwali or holiday gift-shopping surges where ordinary customers abruptly spend more) and adversarial adaptation steadily degrade precision and recall unless monitored continuously.
- **Uncontrolled False-Positive Fallout:** Even a small upward creep in false-positive rates rapidly floods human investigator queues, inflates contracted call-center expenses, and provokes customer complaints, top-of-wallet abandonment, and account closures.

That fourth failure mode exposes a fundamental truth of financial ML: setting the classification cutoff $\tau$ is never just a matter of picking the default $0.5$ or maximizing $F_1$. Because missed fraud, analyst investigation, and customer insult carry wildly asymmetric rupee costs, threshold selection is an explicit economic optimization problem.

## Cost-Sensitive Threshold Optimization and Business Governance

Suppose a bank scores $N$ transactions containing $P$ actual frauds. For any candidate operating threshold $\tau$ that flags $F = TP + FP$ transactions—correctly intercepting $TP$ true frauds, missing $FN = P - TP$ frauds, and wrongly flagging $FP = F - TP$ legitimate customers—the bank's total expected operational cost is:

$$
\text{Total Cost}(\tau) = \underbrace{FN \cdot C_{FN}}_{\text{Missed Fraud Cost}} + \underbrace{(TP + FP) \cdot C_{\text{rev}}}_{\text{Review Cost}} + \underbrace{FP \cdot C_{FP}}_{\text{Customer Friction Cost}}
$$

Let us unpack every variable and economic mechanism in this equation:

- **$FN \cdot C_{FN}$ (Missed Fraud Cost):** Every missed fraud ($FN$) slips past authorization, settles, and turns into direct unrecovered monetary loss, where $C_{FN}$ represents the average rupee fraud exposure lost per missed case.
- **$(TP + FP) \cdot C_{\text{rev}}$ (Operational Review Cost):** Every flagged alert—both true positives ($TP$) and false positives ($FP$)—must be examined by a human analyst or call-center agent *before* the bank knows which ones are genuine, at an average staffing and handling cost of $C_{\text{rev}}$ per alert.
- **$FP \cdot C_{FP}$ (Customer Friction and Attrition Cost):** Every wrongly flagged legitimate customer ($FP$) suffers checkout friction ("insult"), carrying an expected business cost $C_{FP}$ that reflects customer-service complaints, lost future transaction interchange revenue, and the probability that an insulted cardholder churns away to a competing bank.

Notice the economic tug-of-war as you slide $\tau$: raising $\tau$ (making the threshold *stricter*) cuts down $FP$ and alert volume—shrinking both review bills and customer friction—at the expense of letting more $FN$ slip through and inflating direct fraud losses. Lowering $\tau$ (making the threshold *looser*) suppresses missed-fraud losses, yet drives up $FP$, potentially causing review bills and customer churn to dwarf the fraud saved. The worked example below shows dramatically how sensitive the optimal threshold is to customer segment economics.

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
First, let us derive the exact confusion-matrix counts ($TP$, $FN = 200 - TP$, and $FP = \text{Flagged} - TP$) for each candidate threshold:

- **Threshold A (Strict):** $\text{Flagged} = 150$, $TP = 90$, $FN = 200 - 90 = 110$, $FP = 150 - 90 = 60$.
- **Threshold B (Balanced):** $\text{Flagged} = 600$, $TP = 140$, $FN = 200 - 140 = 60$, $FP = 600 - 140 = 460$.
- **Threshold C (Loose):** $\text{Flagged} = 2{,}500$, $TP = 175$, $FN = 200 - 175 = 25$, $FP = 2{,}500 - 175 = 2{,}325$.

**Part 1 ($C_{FN} =$ ₹$10{,}000$, $C_{\text{rev}} =$ ₹$100$, $C_{FP} =$ ₹$300$):**

$$
\begin{aligned}
\text{Cost}(A) &= (110 \times 10{,}000) + (150 \times 100) + (60 \times 300) \\
&= 11{,}00{,}000 + 15{,}000 + 18{,}000 = \text{₹}11{,}33{,}000
\end{aligned}
$$

$$
\begin{aligned}
\text{Cost}(B) &= (60 \times 10{,}000) + (600 \times 100) + (460 \times 300) \\
&= 6{,}00{,}000 + 60{,}000 + 1{,}38{,}000 = \text{₹}7{,}98{,}000
\end{aligned}
$$

$$
\begin{aligned}
\text{Cost}(C) &= (25 \times 10{,}000) + (2{,}500 \times 100) + (2{,}325 \times 300) \\
&= 2{,}50{,}000 + 2{,}50{,}000 + 6{,}97{,}500 = \text{₹}11{,}97{,}500
\end{aligned}
$$

Notice a classic operational trap here: even though Threshold C achieves the highest recall ($87.5\%$) and slashes direct missed-fraud loss all the way down to ₹$2{,}50{,}000$, its flood of $2{,}325$ false positives inflates review staffing and customer friction bills so severely that it turns out to be the *most expensive* option overall! Under a ₹$300$ friction cost, **Threshold B (Balanced)** wins cleanly at **₹$7{,}98{,}000$**.

**Part 2 ($C_{FN} =$ ₹$10{,}000$, $C_{\text{rev}} =$ ₹$100$, $C_{FP} =$ ₹$3{,}000$):**

$$
\begin{aligned}
\text{Cost}(A) &= 11{,}00{,}000 + 15{,}000 + (60 \times 3{,}000) \\
&= 11{,}00{,}000 + 15{,}000 + 1{,}80{,}000 = \text{₹}12{,}95{,}000
\end{aligned}
$$

$$
\begin{aligned}
\text{Cost}(B) &= 6{,}00{,}000 + 60{,}000 + (460 \times 3{,}000) \\
&= 6{,}00{,}000 + 60{,}000 + 13{,}80{,}000 = \text{₹}20{,}40{,}000
\end{aligned}
$$

$$
\begin{aligned}
\text{Cost}(C) &= 2{,}50{,}000 + 2{,}50{,}000 + (2{,}325 \times 3{,}000) \\
&= 2{,}50{,}000 + 2{,}50{,}000 + 69{,}75{,}000 = \text{₹}74{,}75{,}000
\end{aligned}
$$

Once customer attrition costs rise tenfold to ₹$3{,}000$, the economic ranking flips completely: **Threshold A (Strict)** becomes decisively cheapest at **₹$12{,}95{,}000$**, whereas Threshold B surges past ₹$20\text{ lakh}$ and Threshold C explodes to ₹$74.75\text{ lakh}$—driven almost entirely by alienated high-value customers walking out the door.

| Threshold | Flagged | $TP$ | $FN$ | $FP$ | Missed Fraud Cost | Review Cost | Total Cost ($C_{FP} =$ ₹$300$) | Total Cost ($C_{FP} =$ ₹$3{,}000$) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **A (Strict)** | $150$ | $90$ | $110$ | $60$ | ₹$11{,}00{,}000$ | ₹$15{,}000$ | ₹$11{,}33{,}000$ | **₹$12{,}95{,}000$** |
| **B (Balanced)** | $600$ | $140$ | $60$ | $460$ | ₹$6{,}00{,}000$ | ₹$60{,}000$ | **₹$7{,}98{,}000$** | ₹$20{,}40{,}000$ |
| **C (Loose)** | $2{,}500$ | $175$ | $25$ | $2{,}325$ | ₹$2{,}50{,}000$ | ₹$2{,}50{,}000$ | ₹$11{,}97{,}500$ | ₹$74{,}75{,}000$ |

**Part 3 (Governance and Estimation of $C_{FP}$):**
Changing a single economic parameter flips the optimal operating threshold completely—and in retail banking, $C_{FP}$ scales directly with customer-segment profitability (losing a mass-market cardholder earning ₹$50{,}000$/month carries a far smaller revenue hit than losing a premier wealth customer earning ₹$3$–$5\text{ lakh}$/month who holds mortgages, deposits, and multiple high-margin banking products). Setting $C_{FP}$ is **not** a regulatory mandate and **not** a unilateral choice for the data science or AI team; it is strictly a **business / management risk-appetite decision**. Banks estimate $C_{FP}$ empirically from post-deployment **customer complaint volumes**, **customer churn/attrition rates** tracked specifically among cardholders whose genuine payments were falsely blocked, and the resulting lost **Customer Lifetime Value (CLV)**—the net present value of all future fees, interest spreads, and product revenue expected over the customer's relationship with the bank. The data science team's job is to simulate scenarios, quantify these rupee trade-offs transparently, and put clear decision tables in front of business leadership so executives can consciously choose the operating point. $\blacksquare$

Even an economically optimal, sub-$100\text{ ms}$ production system cannot be treated as "deploy and forget." Because attackers continuously adapt and declined customers demand clear answers, the final pillar of fraud engineering is keeping the model fresh and explainable after launch.

## Continuous Monitoring, Retraining, and Explainability

Launching a fraud classifier into live authorization traffic is merely the starting line of its operational life, not the finish line.

### Closing the Feedback Loop

Because adversaries test and evade deployed rules relentlessly, production fraud systems require **continuous, rolling monitoring**—on a vastly tighter cadence than the quarterly or annual recalibration schedule used for credit scorecards. Fraud operations teams track three vital signs daily:

- Rolling **precision** and **recall**, tracked both overall and sliced separately by each known fraud typology so emerging blind spots cannot hide behind a comfortable portfolio average.
- **Data distribution drift** in live feature streams (flagging broken upstream data feeds or sudden behavioural regime shifts).
- **Emerging missed patterns** surfacing through customer chargeback disputes and investigator case escalations.

Whenever metrics sag or analysts identify a novel attack vector, the team retrains and redeploys the model—in fast-moving card and digital-payment institutions, retraining cycles run as frequently as **every week**. Crucially, every alert flagged by either the supervised classifier or the parallel unsupervised anomaly layer and subsequently examined by a human investigator yields a **confirmed ground-truth label** (true fraud or false positive) much faster than waiting months for a billing-statement chargeback. Piping those freshly verified analyst dispositions—alongside maturing customer disputes—directly back into the training store closes the operational lifecycle:

$$
\text{Deploy} \longrightarrow \text{Monitor} \longrightarrow \text{Investigate} \longrightarrow \text{Retrain} \longrightarrow \text{Redeploy}
$$

Without this disciplined closed feedback loop, any fraud system—regardless of how impressive its validation PR-AUC looked on launch day—inevitably decays against an adapting opponent.

### Post-Hoc Explainability and Reason Codes

Reconnecting directly to the interpretability trade-offs we studied in Week 6: whenever a fraud engine declines a customer's card at checkout or forces intrusive step-up verification, the cardholder expects—and banking consumer-protection regulations in many jurisdictions legally require—a coherent, fair explanation of why. While linear models such as Logistic Regression are intrinsically transparent, the strongest production fraud detectors are almost always complex tree ensembles such as Gradient Boosted Decision Trees that capture subtle non-linear interactions across velocity, baselines, and network counts.

Modern fraud platforms reconcile accuracy with transparency by pairing complex ensembles with **post-hoc explainability layers such as SHAP (SHapley Additive exPlanations)**. Alongside every transaction's numerical risk score $s$, the explainability layer emits concise, plain-English **reason codes** surfacing the top contributing features for that specific transaction—for instance, flagging that an *unfamiliar foreign geography* combined with *abnormally high $1$-hour transaction velocity* pushed the payment over the risk cutoff. Reason codes serve a dual mission: they let human investigators **adjudicate** alerts (decide quickly whether a queued transaction is genuine or fraudulent without digging through raw tables) in seconds, while providing an auditable paper trail for customer communication and regulatory scrutiny.

We now have the complete conceptual, architectural, and economic toolkit for real-time fraud defense. In Section 8.4, we step directly into the data scientist's chair at NovaCard Bank to build, diagnose, patch, and benchmark this entire pipeline end-to-end on synthetic card-transaction logs.

---

# 8.4 Experiential Learning: Hunting Card Fraud Under a Review Budget

The Week 8 Experiential Learning Lab (`Week8_ELC_Starter.ipynb`) translates every theoretical pillar of Week 8—causal temporal splitting, velocity and baseline engineering, supervised versus unsupervised layers, network rings, sub-$100\text{ ms}$ serving, and label maturity lag—into a complete fraud analytics investigation at a fictional retail issuer, **NovaCard Bank**.

## Lab Scenario, Constraints, and Evaluation Framework

### Business Context and Operational Constraints

Stepping into the role of a data scientist on NovaCard Bank's fraud analytics team, you are tasked with replacing simple legacy hard-coded rules with a machine learning ranking model across **90 days of time-stamped synthetic card transactions** (`card_transactions.csv`, containing approximately $118{,}000$ transactions; note that as a simplified pedagogical course dataset, all fraud occurs through the online card-not-present channel, so specific numerical values illustrate mechanisms rather than universal bank benchmarks). Fraud investigators have also noticed recent losses slipping past existing rules, though nobody has yet discovered what those missed attacks share in common.

Your pipeline must honour five strict production-realistic constraints that mirror real retail banking operations:

1. **Chronological Time-Ordered Splits:** Train exclusively on days $0$–$44$, validate and select models on days $45$–$59$, and evaluate on the future test window (days $60$–$89$) **only once** for final reporting.
2. **Strict Anti-Leakage Feature Construction:** Every engineered feature for a transaction arriving at timestamp $t$ may read *only* historical information available strictly before $t$.
3. **Fixed Review Budget ($1.5\%$):** In live fraud operations, a bank cannot conjure hundreds of extra investigators overnight when alerts surge; fixed headcount creates an **analyst review queue** with a hard **daily review budget**. Here, investigators can inspect only the **top $1.5\%$** highest-scored transactions in any evaluation window, making the classifier fundamentally a *priority ranker* feeding a bounded queue.
4. **Real-Time Latency Ceiling:** The complete scoring decision must return within approximately **$100\text{ ms}$** so authorization requests never time out at checkout.
5. **Prohibited Post-Investigation Fields:** Never pass `fraud_type` or `fraud_reported_at` as model input features—both columns are populated strictly *after* an investigation or customer dispute completes (`fraud_type` may be used only post-hoc as a diagnostic lens to uncover which attack typologies a model catches or misses).

### Evaluation Metrics Under a Review Budget

Because raw accuracy is meaningless under $\approx 1\%$ fraud prevalence and investigators work under a hard review capacity $b = 0.015$, the lab scores every candidate model with operational capacity-aware ranking metrics implemented in `budget_metrics(y, score, amount, budget=0.015)` and `recall_by_type(ftype, y, score, budget=0.015)`:

- **PR-AUC (Average Precision):** Measures how tightly true frauds pack into the very top of the model's score ranking across all possible cutoffs (a random ranker achieves roughly the base fraud rate, $\approx 0.01$).
- **Recall@Budget (Alert Capture Rate at Capacity):** Among all true frauds occurring during the window, the fraction successfully intercepted inside the top $k = \max(\text{round}(b \cdot N), 1)$ highest-scored alerts routed to investigators:
  $$
  \text{Recall@Budget} = \frac{\sum_{i \in \text{Top-}k} y_i}{\max\left(\sum_{i=1}^{N} y_i,\, 1\right)}
  $$
  Here $N$ is the total transaction count in the window, $k$ is the exact headcount-allowed alert quota ($1.5\%$ of $N$), the numerator counts confirmed frauds caught inside that top-$k$ queue, and the denominator counts all actual frauds in the window (floored at $1$ to avoid division by zero on clean slices). Economically, a higher **capture rate** means stopping a larger share of active attacks without hiring a single extra analyst.
- **Precision@Budget (Precision-at-Capacity / Alert Hit Rate):** Among the top $k$ alerts queued for human investigators, the fraction that actually turn out to be real fraud:
  $$
  \text{Precision@Budget} = \frac{1}{k} \sum_{i \in \text{Top-}k} y_i
  $$
  Because the denominator is fixed at the $k$ cases analysts actually work, precision-at-capacity measures operational efficiency—how much analyst time stops real criminals versus chasing false alarms and irritating legitimate cardholders.
- **Value Caught (%):** The percentage of total fraudulent rupee exposure captured inside the fixed review budget:
  $$
  \text{Value Caught \%} = 100 \times \frac{\sum_{i \in \text{Top-}k} \text{amount}_i \cdot \mathbb{I}(y_i = 1)}{\max\left(\sum_{i=1}^{N} \text{amount}_i \cdot \mathbb{I}(y_i = 1),\, 1\right)}
  $$
  Here $\text{amount}_i$ is the rupee ticket size of transaction $i$ and $\mathbb{I}(y_i = 1)$ equals $1$ for true fraud and $0$ for legitimate spend. The numerator sums total fraudulent rupees intercepted inside the top-$k$ queue, while the denominator sums all fraudulent rupees across the entire window. Tracking value caught alongside count-based recall matters hugely to a bank's bottom line: blocking ten ₹$50{,}000$ fraudulent purchases saves vastly more bank capital than blocking ten ₹$500$ card-testing probes.
- **Recall by Fraud Type:** Evaluates $\text{Recall@Budget}$ separately across fraud types `A`, `B`, and `C` so a healthy aggregate metric can never camouflage a complete blind spot on one emerging typology.

### Anti-Leakage Helper Architecture

Two vectorized helper functions provided in the starter notebook enforce strict causal temporal ordering without slow Python row loops:

1. **`add_past_window(df, key, time_col, value_col, window, prefix)`:** Groups transactions by entity `key` (such as `card_id`), stably sorts timestamps within each group, computes prefix cumulative sums `cs` of `value_col`, and uses `lo = np.searchsorted(tt, tt - w, side="left")` against `hi = np.arange(len(order))` to compute `{prefix}_count = hi - lo` and `{prefix}_sum = cs[hi] - cs[lo]`. Because index `hi` is strictly excluded from the half-open slice `[lo, hi)`, neither the current transaction nor any future transaction can leak into the rolling past history—keeping past burst activity cleanly separated from the current payment's own ticket size.
2. **`add_past_distinct(df, key, value_col, time_col, window, name)`:** Applies the exact same causal lookback boundary `lo = np.searchsorted(tt, tt - w, side="left")` to count distinct values of `value_col` across strictly earlier transactions in the window unioned with the current row's own value (`len(set(vv[lo[i]:i]) | {vv[i]})`). Including `{vv[i]}` here is completely leakage-free and operationally essential: at authorization timestamp $t$, the issuer already knows which merchant or device is submitting *this* request, and needs to know whether the current swipe raises the rolling count of distinct merchants on a card—or distinct cards on a device—to a suspicious threshold right now.

## Structured Lab Workflow (Steps 1–9)

### Step 1: Time-Ordered Splits and Data Audit

Load `card_transactions.csv` with `timestamp` parsed as datetime, sort strictly chronologically, derive `day` (elapsed days since `2026-01-01`) and `hour`, and build boolean masks `TRAIN` ($\text{day} < 45$), `VAL` ($45 \le \text{day} < 60$), and `TEST` ($\text{day} \ge 60$) alongside `BUDGET = 0.015`. Produce an audit summary table reporting transaction count, fraud count, observed fraud rate (a direct application of Section 8.1's fraud-rate benchmarking habit), and allowed review-queue alert count ($1.5\%$) per chronological window.

**Analytical Takeaway (Question 1):** Splitting chronologically rather than at random reproduces real bank deployment—where historical data must detect evolving future tactics—and prevents temporal leakage from splitting a single card-testing burst or coordinated attack across both training and test sets. Dropping `fraud_type` and `fraud_reported_at` prevents **target leakage**, since both columns are populated only *after* a transaction has already been confirmed as fraudulent via investigation or customer dispute.

### Step 2: Baseline Model on Raw Transaction Fields

Assemble the **RAW** feature set using only stateless attributes present directly inside a single authorization payload: `log_amount` ($\ln(1 + \text{amount})$, log-transforming heavily right-skewed rupee ticket sizes so extreme purchases do not dominate linear weights), `is_night` ($\text{hour} < 6$, capturing late-night hours when cardholders are asleep and slower to spot SMS alerts), `online` (whether the payment channel is online CNP rather than physical card-present), one-hot encoded `merchant_category` (capturing merchant-category / MCC risk differences), `hour`, and `is_foreign` (flagging cross-border international charges). Fit a pipeline of `StandardScaler` followed by `LogisticRegression(max_iter=3000, class_weight="balanced")` on `TRAIN` and score `VAL` with `budget_metrics`.

**Analytical Takeaway (Question 2):** This raw-payload baseline benchmarks how far single-transaction inspection can go without historical customer context. Global classification accuracy is intentionally left out because under $\approx 1\%$ fraud prevalence, a useless classifier that approves every transaction achieves $\approx 99\%$ accuracy while intercepting $0\%$ of fraud.

### Step 3: Leakage-Free Velocity and Behavioural Features

Using the causal past-only helpers and causal group operations, engineer nine **VEL** features capturing card-level velocity and individualized behavioural baselines:

| Feature Name | Causal Definition & Edge-Case Handling | Signal Captured |
| :--- | :--- | :--- |
| `c1h_count`, `c1h_sum` | Count and total amount on `card_id` in the strictly preceding $1\text{ hour}$ (`add_past_window`) | Immediate rapid burst spending |
| `c24h_count`, `c24h_sum` | Count and total amount on `card_id` in the strictly preceding $24\text{ hours}$ (`add_past_window`) | Medium-horizon velocity and cumulative account drain |
| `merch_1h` | Distinct merchants on `card_id` in the preceding $1\text{ hour}$ including the current transaction (`add_past_distinct`) | Broad multi-merchant card testing |
| `amount_ratio` | Current `amount` divided by card's past $30\text{-day}$ average amount (`1.0` if no history; capped at $50$) | Personalised ticket-size spike relative to customer baseline |
| `mins_since_last` | Minutes elapsed since `card_id`'s previous transaction (default $30\text{ days}$ if no prior transaction) | Cadence acceleration or sudden reactivation of a dormant card |
| `new_merchant` | $1$ if `card_id` has never transacted at this merchant previously; $0$ otherwise | Novelty against personal merchant footprint |
| `new_device` | $1$ if `card_id` has never used this device previously (online transactions only; $0$ otherwise) | Unrecognized device / account-takeover or CNP credential-theft signal |

Verify causal engineering accuracy against the built-in **Checkpoint** on transaction `T0004114`: `c1h_count = 6`, `c1h_sum = 1048.48`, `merch_1h = 7`, and `amount_ratio = 0.01`. Any mismatch exposes either improperly sorted timestamps or accidental inclusion of the current transaction inside its own lookback window. Notice too what those four checkpoint numbers already tell a fraud analyst in plain English: card `T0004114` just fired $6$ rapid transactions totalling ₹$1{,}048.48$ across $7$ distinct merchants in one hour at $1\%$ of its usual ticket size—textbook automated card testing! Refit the Logistic Regression pipeline on `RAW + VEL` and compare validation `budget_metrics` against the Step 2 baseline.

**Analytical Takeaway (Question 3):** Adding causal velocity and personalized baseline features produces a massive jump in PR-AUC, Recall@Budget, and Value Caught (%) because each incoming payment is now judged against temporal urgency and the cardholder's personal habits. Conversely, computing any summary over the entire dataset without strict causal slicing—such as dividing by a card's *overall $90$-day mean amount* (which peeks into future purchases) or *including the current transaction inside its own $1$-hour cumulative sum*—introduces lookahead leakage that would never exist at live authorization time.

### Step 4: Gradient Boosting vs. Logistic Regression and Feature Importance

Fit `HistGradientBoostingClassifier(random_state=42, class_weight="balanced")` on `RAW + VEL` over `TRAIN`, compare its validation `budget_metrics` against both the RAW baseline and `RAW + VEL` Logistic Regression, and compute `sklearn.inspection.permutation_importance` (`scoring="average_precision"`, `n_repeats=2`) on `VAL` to inspect the top 6 predictive drivers.

**Analytical Takeaway (Question 4):** Gradient boosting typically outperforms linear logistic regression as the primary supervised layer because decision trees naturally capture sharp non-linear risk thresholds and multi-way feature interactions (for instance, a high `amount_ratio` *simultaneously paired with* `new_device` and `is_night`) without tedious manual interaction terms. The trade-off is giving up Logistic Regression's intrinsic, closed-form transparency, which means production deployment must add a post-hoc explainability layer such as SHAP to generate customer and analyst reason codes. Meanwhile, **permutation importance** usefully measures how sharply validation PR-AUC degrades when a feature's signal is scrambled, yet it cannot establish causal relationships and systematically understates the true value of correlated feature pairs (such as `c1h_count` and `merch_1h`) because the unshuffled twin compensates while its partner is permuted.

### Step 5: Test Diagnosis by Fraud Type and Unsupervised Anomaly Layer

Evaluate the selected Gradient Boosting classifier **once** on the held-out `TEST` window (days $60$–$89$), reporting overall `budget_metrics` alongside `recall_by_type` for fraud types `A`, `B`, and `C`. Next, train an unsupervised `IsolationForest(n_estimators=200, random_state=42)` on `TRAIN` using `VEL` features plus `log_amount` **with zero fraud labels**, score `TEST` via `-iso.score_samples(...)` (negating scikit-learn's normality score so higher numbers indicate stronger anomalies), and inspect both overall metrics and `recall_by_type`.

**Analytical Takeaway (Question 5):** Aggregate test metrics drop noticeably relative to validation because a brand-new, coordinated fraud typology (Type `C`) emerges in the later test period with a signature absent from days $0$–$44$—leaving the supervised classifier blind to Type `C` even while it continues catching familiar Types `A` and `B` reliably. Comparing the supervised gradient booster side by side with the unsupervised Isolation Forest crystallizes Section 8.3's central architectural lesson: supervised models deliver superior precision and recall on recurring known typologies, whereas unsupervised anomaly detectors require no labels and can spotlight unusual behaviour—yet **neither** card-level paradigm alone can reliably intercept a coordinated multi-card ring whose individual card-level velocity looks completely ordinary.

### Step 6: Network Feature Engineering, Interim Rule, and Closing the Feedback Loop

Acting on investigator intelligence that a single device was reused across many unrelated cards, engineer a causal **network feature** `cards_per_device_24h`: the number of distinct cards observed on the same device over the preceding $24\text{ hours}$ including the current card (computed via `add_past_distinct` across online transactions, defaulting to `1` when no device identifier is present). Execute three operational responses in sequence:

1. **Distribution Diagnostic:** Compare `cards_per_device_24h` between Fraud Type `C` and legitimate transactions, and examine its distribution inside the `TRAIN` window (confirming why earlier models never learned from it: the coordinated multi-card device-sharing ring either did not exist or barely existed during training days $0$–$44$).
2. **Interim Business Rule:** Deploy a rapid-response deterministic rule flagging any payment with $\text{cards\_per\_device\_24h} \ge k$ across integer cutoffs $k \in \{2, 3, 4, 5\}$. Evaluate on `TEST` the total flagged volume, Type `C` recall, precision, and count of legitimate transactions wrongly flagged (false-decline burden) to select a defensible tactical cutoff.
3. **Close the Feedback Loop (Retraining):** Assuming investigators have verified all ground-truth labels up through day $74$, retrain `HistGradientBoostingClassifier` on days $0$–$74$ both *with* and *without* `cards_per_device_24h`, and compare both models on the future evaluation slice (days $75$–$89$) using `recall_by_type`.

**Analytical Takeaway (Question 6):** Neither prior model could exploit device-sharing because the network feature did not exist yet (and the attack itself had not materialized in days $0$–$44$). An **interim deterministic rule** serves as an immediate tactical tourniquet to stop bleeding while confirmed fraud labels accumulate, yet static rules are inherently brittle: they enforce rigid all-or-nothing cutoffs, cannot weigh interacting contextual clues, and are trivially gamed once adversaries probe out the exact integer cutoff $k$ (for instance, rotating devices after every $k - 1$ stolen cards). Retraining on days $0$–$74$ with the newly engineered network feature closes the operational feedback loop and restores high detection on days $75$–$89$—relying critically on the operational assumption that customer disputes and analyst reviews through day $74$ have already matured into reliable confirmed labels.

### Step 7: Real-Time Latency Benchmarking and Feature-Serving Architecture

Benchmark single-transaction inference latency across roughly $300$ test rows (scoring one transaction at a time via `time.perf_counter()`, matching live authorization arrival rather than vectorized batch arrays) for Logistic Regression, HistGradientBoosting, and Isolation Forest, reporting both **mean** and **99th-percentile (p99)** latency in milliseconds. Why does **p99 tail latency** matter even more than mean latency in payments? Because card networks enforce strict **Service Level Agreements (SLAs)**—binding response-time contracts such as the $100\text{ ms}$ ceiling—and at one million daily payments, even a sluggish $1\%$ tail causes $10{,}000$ delayed or timed-out customer checkouts every single day. Next, map every feature family to its production serving tier:

| Feature Group | Production Serving Source at Authorization Time | Architectural Rationale |
| :--- | :--- | :--- |
| **Raw Transaction Fields** (`log_amount`, `hour`, `is_night`, `online`, `is_foreign`, `merchant_category`) | **In the live transaction request payload** | Immediately available inside the incoming authorization message; requires trivial stateless transformations with sub-millisecond overhead. |
| **Short-Horizon Velocity & Streaming Network Counters** (`c1h_count`, `c1h_sum`, `c24h_count`, `c24h_sum`, `merch_1h`, `mins_since_last`, `cards_per_device_24h`) | **Fast in-memory per-card / per-device online store** (updated incrementally as each transaction streams in) | Must reflect activity from seconds or minutes ago; scanning raw historical transaction databases at authorization time would shatter the $100\text{ ms}$ SLA. |
| **Long-Horizon Behavioural Baselines & History Sets** (`30D` average for `amount_ratio`, seen-merchant/seen-device lookup sets, deep community graphs) | **Scheduled batch / near-real-time periodic store** (refreshed hourly or daily and cached for fast lookup) | Slow-moving customer baselines and large graph structures evolve gradually and are expensive to recompute live; caching them keeps runtime lookups under a few milliseconds. |

**Analytical Takeaway (Question 7):** Single-row model inference for Logistic Regression and HistGradientBoosting typically completes in well under a few milliseconds—comfortably clearing the $100\text{ ms}$ ceiling. Thus, **the ML model itself is rarely the latency bottleneck** in real-time fraud scoring; the true production engineering challenge lies in reliably updating, synchronizing, and fetching stateful velocity and network features across distributed online stores within the network round-trip budget.

### Step 8 (Stretch): Simulating Label Delay and Immature Labels

Using the post-investigation column `fraud_reported_at`, construct the realistic observed label indicator known as of any calendar observation day $d$:

$$
\tilde{y}^{(d)}_i = \mathbb{I}\!\left(\text{is\_fraud}_i = 1 \;\land\; \text{report\_day}_i \le d\right)
$$

Let us read this indicator operationally: for each transaction $i$, $\text{is\_fraud}_i = 1$ means the transaction was genuinely fraudulent, while $\text{report\_day}_i$ is the day the customer or investigator finally reported and confirmed it. On calendar day $d$, the bank's database only marks transaction $i$ as fraud ($\tilde{y}^{(d)}_i = 1$) if it *both* truly was fraud *and* has already been reported on or before day $d$; any true fraud whose dispute arrives later ($\text{report\_day}_i > d$) still sits silently disguised as a legitimate transaction ($\tilde{y}^{(d)}_i = 0$). Using this realistic clock, run two experiments:

1. **Evaluation Distortion:** Train Gradient Boosting on `TRAIN`, score `VAL`, and evaluate those *exact same validation scores* against labels known by day $60$, day $75$, and day $90$, comparing PR-AUC and Precision@Budget across maturity horizons.
2. **Training on Immature Labels:** Calculate what share of `TRAIN`-window frauds (days $0$–$44$) had not yet been reported as of day $45$, then retrain Gradient Boosting using only labels already confirmed by day $45$ and compare validation performance against a model trained on fully matured final labels.

**Analytical Takeaway (Question 8):** Evaluating a live model on very recent days (for instance, judging days $45$–$59$ immediately on day $60$) makes a genuinely accurate classifier look artificially weak in Precision@Budget and PR-AUC, because true frauds caught by the model whose chargebacks have not yet arrived are mistakenly penalized as false positives! Furthermore, even if training on mildly immature labels causes only modest degradation in a clean synthetic lab dataset, practitioners must **never** assume immature labels are harmless in real banking operations—especially when a fast-emerging typology carries longer reporting delays (such as subtle synthetic identity incubation or quiet account takeover), poisoning recent training windows with mislabelled negatives precisely where fresh fraud signal is needed most.

### Step 9 and Reflection: Executive Recommendation and Pre-Deployment Safeguards

Synthesize the entire technical investigation into a crisp ($150$–$250$ word), jargon-free executive memo addressed to the **Head of Fraud Operations** covering five concrete elements:

- Recommended model stack (Gradient Boosting as primary risk ranker inside the $1.5\%$ human review budget, paired with a parallel unsupervised anomaly layer and continuous monitoring).
- Quantitative detection impact inside the review budget alongside transparent disclosure of what the model missed (the coordinated device-sharing ring, Type `C`) and why.
- Tactical **interim rule** on `cards_per_device_24h` combined with the **retraining roadmap** incorporating the causal network feature as investigator labels mature.
- Clear operational caveat regarding **label reporting delay** whenever leadership reviews recent-week precision dashboards.
- At least **two honest limitations** (such as simplified synthetic online-only dataset assumptions, adversarial adaptation against static rules, low-latency distributed feature-store engineering prerequisites, or customer-insult / friction risk prior to automated card blocking).

Finally, the lab closes with two senior-practitioner reflection prompts: identifying which modelling or threshold decision proved hardest and what empirical evidence settled it, and specifying concrete operational safeguards mandatory before granting a scoring model authority to **automatically decline/block** a live customer's card. Essential pre-deployment safeguards include **shadow-mode testing** (running the new model silently alongside live traffic to record what it *would* have declined—and verifying real-world latency and false-decline rates—before touching a single customer payment), graded responses prioritizing step-up authentication over hard declines, formal management sign-off on customer friction cost $C_{FP}$, clear human override and appeal channels, SHAP-backed reason codes for investigators and cardholders, and deterministic fallback rules in case online feature stores degrade under peak traffic.

With Week 8 complete, we wrap up our two-week deep dive into cross-sectional tabular classification in banking—having mastered both long-horizon retail credit scorecards (Week 7) and adversarial, millisecond-latency payment fraud defense (Week 8). In Week 9 (*Time Series Forecasting, Volatility Modelling (GARCH), and Backtesting*), we shift paradigms completely: leaving individual borrower and transaction classification behind to model chronological financial markets, asset return dynamics, and time-varying volatility.

---

# Skeleton Index

## 8.1 Fraud Typologies and Why Fraud Detection Is Hard

**Payment Rails, Authorization vs. Settlement, and Chargebacks**
- Trace the flow of a card payment across cardholder, merchant, acquirer, card network, and issuer, and distinguish payment authorization from inter-bank settlement.
- Define chargebacks and explain why catching fraud prior to authorization differs operationally from recovering losses after settlement.

### Major Fraud Typologies

**Transaction Fraud**
- Define transaction fraud (distinguishing card-present, card-not-present, and account takeover vectors) and characterize the evidentiary pattern it leaves in institutional transaction data.
- Define ticket size in payment analytics and explain why transaction fraud detection relies on individualized customer baselines rather than population-wide averages.
- Describe how e-commerce card-storage breaches enable coordinated transaction fraud attacks.

**Identity Fraud and Synthetic Identities**
- Define identity fraud and synthetic identity fraud, including the role of thin credit files, credit bureaus, and credit limits during synthetic account incubation.
- Explain why identity fraud is structurally harder to detect than transaction fraud and specify the external data sources and document-verification mechanisms used by lenders and NBFCs to counter it.

**First-Party Fraud**
- Define first-party fraud, distinguishing friendly fraud (abusive chargebacks) from coordinated bust-out schemes.
- Contrast first-party fraud against both third-party impersonation fraud and ordinary credit default, and explain why it requires a specialized hybrid modelling approach.

**Internal Manipulation and Organised Fraud Rings**
- Distinguish internal fraud from external payment abuse and explain how organised fraud rings fragment activity across multiple accounts to cut across all three major external fraud typologies.

**Comparative Summary and Architectural Implications**
- Compare transaction fraud, identity fraud, first-party fraud, and organised fraud rings across perpetrator status, data signature, and primary detection signals.
- Explain why financial institutions maintain multiple specialized fraud models rather than a single universal classifier.

### Why Fraud Detection Is Harder Than Credit Risk Modelling

**Extreme Class Imbalance**
- Compare typical class imbalance severity in fraud detection versus credit risk modelling, and explain why naive classifiers fail on raw fraud datasets.
- State the class-imbalance mitigation techniques that become essential in fraud analytics.

**The Adversarial, Moving-Target Dynamic**
- Contrast the strategic behaviour of a fraudster against that of a retail borrower, define adversarial concept drift relative to passive data drift, and explain the implications for model stability, monitoring frequency, and retraining cadence.

**Label Uncertainty and Reporting Delay**
- Contrast ground-truth label generation in credit risk (fixed delinquency windows) versus payment fraud (customer dispute and chargeback lifecycles).
- Explain how reporting delay (label maturity lag) and silent unreported fraud distort historical training sets and recent evaluation windows.

**Precision–Recall Trade-Offs at Operational Scale**
- Define false declines ("customer insult"), operational review cost, customer friction and attrition cost, and fraud exposure, and analyze how tiny error rates scale at payment-network volume.
- Explain why raw accuracy or a single isolated confusion-matrix count is insufficient when comparing candidate fraud models.

**Diagnostic EDA Habits and Production Evaluation Guardrails**
- Describe the pre-modelling fraud-rate benchmarking habit and diagnose what abnormally high versus abnormally low observed fraud rates indicate.
- State the four production evaluation guardrails governing chronological splitting, label maturity, fixed daily review capacity (precision-at-capacity and alert capture rate), and per-typology recall diagnostics.

## 8.2 Feature Engineering for Fraud Detection

### Velocity Features and Sliding Time Windows

**Core Velocity Feature Definitions**
- Define velocity features (contrasting payment velocity against its physics usage) and explain the adversarial incentive that produces bursty fraud signatures.
- List and explain the four core velocity feature types, detailing the specific fraud tactic (such as card testing or impossible travel) that each exposes.

**Multi-Horizon Window Selection Trade-Offs**
- Analyze the responsiveness-versus-noise trade-off between very short sliding windows and longer sliding windows in velocity feature engineering.
- Explain the multi-horizon strategy used in production fraud models to resolve window-length selection.

### Behavioural Baselines and Personalised Ratios

**Personalised Baselines and Relative Normalization**
- Define behavioural baseline features and list key customer-level attributes they profile (including ticket size, Merchant Category Codes, geography, and registered devices).
- Explain why pairing velocity features with individualized baselines outperforms fixed universal cutoffs, and formulate and interpret personalised velocity and amount ratio features.

### Network and Graph-Based Features

**Representing Transaction Networks as Graphs**
- Explain why organised fraud rings evade single-account velocity and behavioural features.
- Define how a transaction network is formally constructed as a graph (specifying entity nodes such as device fingerprints and interaction/shared-attribute edges such as peer-to-peer payments) and describe the structural topology characteristic of a coordinated fraud ring.
- **Worked Example (Exposing a Fraud Ring Invisible to Velocity Features):** Three separate customer accounts are opened on three different days under what appear to be three completely unrelated individuals. Each account executes modest, unremarkable purchases that comfortably pass every individual velocity and behavioural baseline rule. However, inspecting entity metadata reveals that all three accounts share the exact same registered device fingerprint and ship their orders to the exact same physical delivery address. Explain how a graph representation surfaces this attack.

**Core Graph Metrics for Fraud Detection**
- Define degree centrality, shared attribute counts, and community detection, and explain how each contributes engineered features to downstream fraud classifiers.

**Operational Architecture: Real-Time vs. Batch Computation**
- Explain the computational scale constraints of institutional transaction graphs and describe how production fraud platforms combine fast real-time feature layers with periodic batch graph computation.

**Shared Industry Defenses: Mule Accounts and MuleHunter.ai**
- Define mule accounts and multi-bank layering, and explain why single-bank detection suffers from structural blind spots against them.
- Describe RBIH's `MuleHunter.ai` initiative, its deployment milestones across Indian banks, and the key industry governance challenges raised by inter-bank fraud data sharing.

## 8.3 Modelling Approaches, Threshold Economics, and Real-Time Deployment

### Supervised, Unsupervised, and Semi-Supervised Paradigms

**Supervised Learning and Where Its Assumptions Break**
- State the conditions under which supervised learning excels in fraud detection and explain when its core distributional assumption breaks down against an intelligent adversary.

**Unsupervised Anomaly Detection**
- Explain the core framing of unsupervised anomaly detection and contrast it with supervised classification.
- Explain the mechanisms behind Isolation Forests and clustering-based methods, and evaluate their strengths and precision trade-offs.

**Semi-Supervised Learning and Hybrid Production Systems**
- Define semi-supervised learning and identify when it applies to emerging fraud waves.
- Describe the three-component hybrid production architecture combining supervised models, unsupervised anomaly layers, and human investigator feedback, and compare all four paradigms across label requirements, mechanisms, strengths, and limitations.

### Real-Time Scoring Architecture and Production Constraints

**Strict Latency Constraints and the Feature–Latency Trade-Off**
- State the operational latency budget of real-time payment fraud scoring within the end-to-end payment rail and analyze the feature–latency trade-off.
- Contrast modern precomputed online feature stores against legacy overnight batch fraud detection.

**End-to-End Real-Time Scoring Pipeline and Graded Responses**
- Trace the four stages of an end-to-end real-time fraud scoring pipeline from transaction ingestion to threshold routing.
- Explain graded response routing and concrete step-up authentication and verification mechanisms (including OTP/3DS, CAPTCHA, card-grid verification, WhatsApp prompts, and outbound agent calls), and explain why dynamic ML scoring provides defense-in-depth behind static security controls such as CVV codes.

**Post-Deployment Failure Modes**
- Define User Acceptance Testing (UAT) and identify and explain the four primary operational failure modes that emerge after a fraud model goes live in production.

### Cost-Sensitive Threshold Optimization and Business Governance

**Total Cost Formulation and Worked Optimization**
- Derive and interpret the total expected operational cost expression for a fraud classification threshold in terms of confusion-matrix counts and unit costs (missed fraud, alert review, and customer friction), and analyze how tightening or loosening the threshold shifts each cost component.
- **Worked Example (Threshold Cost Optimization Under Varying Friction Costs):** A bank scores $1{,}00{,}000$ ($1\text{ lakh}$) transactions, of which $200$ are actual frauds. Three candidate decision thresholds are evaluated: Threshold A (Strict) flags $150$ transactions ($90$ real frauds); Threshold B (Balanced) flags $600$ transactions ($140$ real frauds); Threshold C (Loose) flags $2{,}500$ transactions ($175$ real frauds). Each missed fraud costs ₹$10{,}000$, and each flagged transaction costs ₹$100$ for analyst review.
  1. Compute the total cost for Thresholds A, B, and C when each wrongly flagged customer incurs a friction cost of ₹$300$, and determine which threshold is cheapest.
  2. Recompute the total cost for A, B, and C when customer churn raises the friction cost to ₹$3{,}000$ per wrongly flagged customer, and determine which threshold is now cheapest.
  3. Explain who inside a bank should decide the customer friction cost, how it varies across customer segments, and how it should be estimated empirically using complaints, attrition, and Customer Lifetime Value (CLV).

### Continuous Monitoring, Retraining, and Explainability

**Closing the Feedback Loop**
- List the metrics and operational signals monitored continuously after deploying a fraud model and explain why retraining cadence is much faster than in credit risk.
- Trace the closed-loop production lifecycle connecting deployment, monitoring, human investigation, retraining, and redeployment.

**Post-Hoc Explainability and Reason Codes**
- Explain the customer and regulatory need for fraud decision explanations and describe how post-hoc explainability tools (such as SHAP) resolve the tension between complex ensembles and human-readable reason codes during alert adjudication.

## 8.4 Experiential Learning: Hunting Card Fraud Under a Review Budget

### Lab Scenario, Constraints, and Evaluation Framework

**Business Context, Constraints, Metrics, and Helpers**
- Summarize the NovaCard Bank lab scenario, dataset scope, chronological windows, fixed analyst review budget, real-time latency ceiling, and prohibited post-investigation fields.
- Define and interpret the capacity-aware evaluation metrics used under a review budget (PR-AUC, Recall@Budget / alert capture rate, Precision@Budget / precision-at-capacity, Value Caught %, and Recall by Fraud Type).
- Explain the causal anti-leakage algorithmic design behind `add_past_window` and `add_past_distinct`, and justify why they differ regarding inclusion of the current transaction row.

### Structured Lab Workflow (Steps 1–9)

**Lab Investigation Tasks and Analytical Questions**
- **Step 1 (Time-Ordered Splits & Data Audit):** Load and sort `card_transactions.csv`, derive `day` and `hour`, construct chronological `TRAIN`, `VAL`, and `TEST` masks, and summarize volume, fraud incidence, and review-budget alert counts per window. Justify splitting chronologically rather than randomly and excluding `fraud_type` and `fraud_reported_at` from model inputs.
- **Step 2 (Raw Baseline):** Build the `RAW` feature pipeline (`log_amount`, `is_night`, `online`, one-hot `merchant_category`, `hour`, `is_foreign`) with `StandardScaler` and class-weighted `LogisticRegression`, evaluate on `VAL`, and explain why global accuracy is omitted.
- **Step 3 (Velocity & Behavioural Features):** Engineer the nine causal `VEL` features (`c1h_count`, `c1h_sum`, `c24h_count`, `c24h_sum`, `merch_1h`, `amount_ratio`, `mins_since_last`, `new_merchant`, `new_device`), verify against the causal checkpoint, refit Logistic Regression on `RAW + VEL`, and give a concrete example of a leaky feature.
- **Step 4 (Gradient Boosting vs. Logistic Regression):** Train class-weighted `HistGradientBoostingClassifier` on `RAW + VEL`, compare validation performance against prior models, compute validation `permutation_importance`, and evaluate what permutation importance can and cannot tell you as well as what you trade off by selecting gradient boosting.
- **Step 5 (Test Diagnosis & Unsupervised Layer):** Score `TEST` once with Gradient Boosting to inspect overall metrics and `recall_by_type`, train an unlabelled `IsolationForest` on `TRAIN` (`VEL` + `log_amount`), compare test performance across fraud types, and diagnose what each paradigm catches and misses.
- **Step 6 (Network Feature, Interim Rule & Feedback Loop):** Engineer `cards_per_device_24h`, analyze its distribution across Fraud Type `C`, legitimate transactions, and `TRAIN`, evaluate an interim rule across integer thresholds $k \in \{2, 3, 4, 5\}$ on `TEST`, and close the feedback loop by retraining Gradient Boosting on days $0$–$74$ (with and without the network feature) for evaluation on days $75$–$89$. Explain why earlier models could not use this feature, analyze the weaknesses of deterministic rules, and state the assumption behind the retraining step.
- **Step 7 (Real-Time Readiness):** Benchmark single-transaction mean and p99 inference latency across Logistic Regression, Gradient Boosting, and Isolation Forest, explain why p99 tail latency matters for payment SLAs, design the feature-serving architecture table (live request vs. fast online store vs. batch store), and determine whether the model itself is the real-time bottleneck.
- **Step 8 Stretch (Label Delay Simulation):** Using `fraud_reported_at`, construct the day-$d$ observed label indicator, evaluate fixed validation scores against labels matured by day $60$, day $75$, and day $90$, compute the unreported training-window fraud share at day $45$, and compare models trained on day-$45$ immature labels versus final labels. Evaluate how label delay distorts evaluation on recent data and whether immature training labels can safely be ignored in production.
- **Step 9 & Reflection (Executive Recommendation & Safeguards):** Draft a concise, jargon-free executive recommendation to the Head of Fraud Operations synthesizing model selection, budget performance, blind spots, interim rule and retraining plan, label-delay caveats, and honest limitations; articulate the operational safeguards (including shadow-mode testing, graded responses, business sign-off on friction cost, human overrides, reason codes, and fallback rules) required before automatically blocking a real customer's card.
