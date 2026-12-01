# 8.1 Fraud Typologies and Why Fraud Detection Is Hard

In Module 7, we built a complete credit risk scorecard using a disciplined supervised learning pipeline. At first glance, fraud detection looks like the exact same mathematical task: given a transaction or an account, output a binary classification—legitimate ($y = 0$) or fraudulent ($y = 1$). Yet in practice, fraud detection is a genuinely different—and in several critical respects, far harder—problem than credit risk modelling. Before writing a single line of modelling code, we must understand both *what* we are looking for across different fraud typologies and *why* the data-generating process behind financial fraud breaks many standard machine learning assumptions.

## Major Fraud Typologies

Financial fraud is not a single monolithic behaviour. A criminal swiping a cloned credit card at a merchant, an adversary quietly incubating a fabricated identity for months before maxing out a credit line, a genuine borrower taking a loan with zero intention of repaying it, and an employee manipulating internal records are all forms of fraud—yet the footprints they leave in institutional data look almost nothing alike. Detecting fraud reliably starts with recognizing how each typology manifests in the data.

### Transaction Fraud

> [!abstract] Definition: Transaction Fraud
> **Transaction fraud** occurs when an unauthorized third party uses stolen or compromised payment credentials—such as a stolen credit card number, a cloned card, or compromised login credentials—to execute unauthorized transactions on an existing, genuine customer's account.

This is the most familiar form of financial fraud. Imagine a customer whose normal spending sits comfortably between ₹$5{,}000$ and ₹$10{,}000$ per transaction, and suddenly their card records a ₹$1{,}00{,}000$ spike or three rapid purchases of ₹$70{,}000$, ₹$80{,}000$, and ₹$55{,}000$ within an hour. In the data, transaction fraud typically appears as a sharp, abrupt deviation from that specific customer's established routine: an unusually large purchase, activity in an unfamiliar geography, or a sudden rapid burst of transactions.

Because transaction fraud exploits a *genuine existing account*, the primary detection mechanism is fundamentally comparative: we compare each incoming transaction against that individual customer's own historical behavioural baseline rather than against a generic population-wide average. What counts as wildly anomalous varies drastically from one cardholder to another.

One common real-world vector for transaction fraud stems from e-commerce convenience: shoppers frequently save their card details on merchant portals to avoid re-entering them. Because any web application or portal is a man-made system capable of being breached, hackers can exfiltrate stored card credentials in bulk—not just for one victim, but across thousands of customers simultaneously—setting the stage for coordinated attacks.

### Identity Fraud and Synthetic Identities

> [!abstract] Definition: Identity Fraud and Synthetic Identity Fraud
> **Identity fraud** occurs when a fraudster uses another real person's stolen identity—or a **synthetic identity** constructed by blending genuine and fabricated personal attributes—to open brand-new financial accounts fraudulently.

In recent years, **synthetic identity fraud** has become a major concern across financial services. A fraudster might pair a genuine, valid national ID number—frequently belonging to a child or an individual with a thin credit file who is unlikely to monitor credit reports—with a completely fabricated name and address. Rather than stealing immediately, the adversary patiently cultivates a plausible credit history over several months, making small charges and timely repayments to earn higher limits, before abruptly maxing out all available credit and disappearing completely.

Why is identity fraud structurally harder to detect than transaction fraud? Because there is **no genuine prior customer** whose historical baseline you can compare against. The account is fraudulent from the very moment it is opened; there is no earlier "normal" period in internal transaction logs to serve as a reference point. Consequently, identity fraud detection leans far more heavily on cross-referencing and validating applicant information against external, independent data sources—such as credit bureau records, government identity databases, and document-verification platforms (for example, NBFCs verifying online bank statements or salary-credit PDFs through specialized verification services such as Perfios or Novel Patterns to confirm whether stated income credits are authentic).

### First-Party Fraud

> [!abstract] Definition: First-Party Fraud
> **First-party fraud** occurs when the genuine account holder, using their own real identity, deliberately intends to defraud the financial institution from the outset—such as taking out a loan with no intention of repaying it, or making legitimate purchases on credit with the premeditated intent to dispute the charges later.

Unlike both transaction fraud and identity fraud, there is **no impersonation** in first-party fraud: the real customer is the perpetrator. In sophisticated real-world schemes (often executed by coordinated groups rather than lone actors), perpetrators use their own authentic identities to build clean, respectable credit profiles over one to two years—paying instalments faithfully—before securing a very large loan and deliberately defaulting ("bust-out").

On the surface, first-party fraud looks remarkably similar to ordinary credit default caused by genuine financial distress. Distinguishing deliberate intent to defraud from involuntary inability to pay makes first-party fraud notoriously difficult to isolate. As a result, it is treated as a specialized discipline that blends traditional credit risk modelling (from Module 7) with targeted fraud-specific behavioural and investigative signals.

### Internal Manipulation and Organised Fraud Rings

Beyond the three primary external typologies, two additional structural realities shape institutional fraud defenses:

1. **Internal Fraud:** Employees or insiders quietly manipulating internal bank records or processes leave entirely different audit trails from external payment abuse.
2. **Organised Fraud Rings:** Fraud is very often not committed by an individual acting alone. Organised syndicates coordinate across dozens or hundreds of seemingly unrelated accounts, deliberately fragmenting their activity to stay beneath any single account's detection thresholds. A ring might steal a batch of cards from a compromised e-commerce site and execute simultaneous small-value transactions in parallel across dozens of cards, share a small pool of stolen credentials across many synthetic identities, or route stolen funds through a long chain of connected accounts to obscure the origin of the money.

Notice that organised fraud rings cut across all three major typologies simultaneously—combining stolen credentials, synthetic identities, and coordinated first-party abuse. Catching them demands stepping back from isolated accounts to examine inter-account relationships via network and graph features (Section 8.2).

### Comparative Summary and Architectural Implications

Because each fraud typology leaves a fundamentally different evidentiary signature in institutional data, a single one-size-fits-all classifier rarely performs well across all categories. In practice, financial institutions maintain **multiple specialized models**, each engineered around the data sources and signals relevant to its target typology.

| Fraud Typology | Perpetrator & Account Status | Core Data Signature | Primary Detection Signals |
| :--- | :--- | :--- | :--- |
| **Transaction Fraud** | External third party exploiting a genuine, existing account | Sudden deviation from the account's normal spend, location, or cadence | Rich per-customer behavioural history, individual baselines, real-time velocity features |
| **Identity Fraud (incl. Synthetic)** | External third party opening a brand-new account with stolen or blended credentials | No genuine internal baseline; patient credit-building followed by abrupt max-out | Cross-referencing external independent sources (credit bureaus, government ID databases, income/bank statement verification) |
| **First-Party Fraud** | Genuine account holder using their own real identity with deliberate intent to defraud | Resembles ordinary credit default on the surface; intentional non-repayment or abusive disputes | Blend of credit risk scorecards (Module 7) and fraud-specific behavioural/investigative signals |
| **Organised Fraud Rings** | Coordinated syndicates operating across many accounts simultaneously | Low per-account activity that evades individual thresholds; shared infrastructure or chained fund flows | Network and graph-based features (shared devices, addresses, geolocation coordinates, community clusters) |

## Why Fraud Detection Is Harder Than Credit Risk Modelling

Even though credit default prediction and fraud detection are both binary classification tasks, four structural characteristics make fraud detection uniquely demanding.

### Extreme Class Imbalance

In Module 6, we saw that class imbalance complicates financial classification. Fraud pushes this imbalance to an extreme. Whereas credit default rates in a typical loan portfolio sit around $2\%$ to $5\%$, fraud rates typically fall well below $1\%$ of total transaction volume—and in well-defended payment systems, considerably below $0.1\%$ (one-tenth of one percent).

To appreciate the scale, consider a bank processing $1{,}000{,}000$ transactions per day. At a $0.1\%$ fraud rate, only $1{,}000$ transactions are fraudulent against $999{,}000$ legitimate ones. A naive classifier trained on untouched raw data can achieve $99.9\%$ accuracy simply by predicting "legitimate" for every transaction, learning essentially nothing useful about the fraud class because positive examples are so scarce. Techniques covered in Module 6—such as **SMOTE**, **undersampling**, and **class weighting**—are therefore not optional enhancements in fraud analytics; they are strictly essential.

### The Adversarial, Moving-Target Dynamic

What fundamentally separates fraud detection from credit risk modelling is the presence of an **intelligent adversary**. A retail borrower does not actively study a bank's credit scorecard to invent new ways to default undetected; consequently, a well-calibrated credit scorecard can remain stable and effective for long stretches with only periodic recalibration.

A fraudster, by contrast, is engaged in an active strategic game against the bank—often wielding comparable technical knowledge and tools. The moment fraudsters observe or suspect that a particular attack pattern is being blocked, they deliberately probe for blind spots and adapt their tactics. Because the patterns defining fraud can shift substantially within weeks or even days, a fraud model is aiming at a moving target and requires continuous monitoring and far more frequent retraining than a credit scorecard.

### Label Uncertainty and Reporting Delay

In credit risk, the ground-truth label is relatively unambiguous and promptly observed: a borrower misses scheduled payments, and after a fixed delinquency window, the loan is definitively marked as in default.

In fraud detection, ground-truth labels suffer from severe **delay and uncertainty**:

- **Reporting Delay:** A fraudulent charge may only be confirmed weeks or even months after it occurred, once the victim notices the statement and formally disputes the transaction.
- **Unreported Fraud (Silent Label Noise):** Some genuinely fraudulent transactions are never spotted or reported by customers at all.

As a result, historical training datasets systematically undercount actual fraud, quietly mislabelling real fraudulent transactions as legitimate ($y = 0$). Furthermore, the most recent days of any transaction log appear artificially "cleaner" (lower apparent fraud rate) simply because disputes for those days have not yet matured. Any fraud data scientist must account for this label maturity lag when constructing training sets and evaluating recent model performance.

### Precision–Recall Trade-Offs at Operational Scale

At the volume of modern payment networks, seemingly minuscule error rates translate into massive daily operational consequences. Suppose a payment processor scores millions of transactions daily. Even a classifier boasting $99\%$ precision—meaning only $1\%$ of flagged transactions are false alarms—still generates a large absolute volume of **false positives** every single day.

Every false positive carries two distinct business costs:

1. **Operational Review Cost:** Analysts or contracted transaction-monitoring call-center agents must be staffed and paid to investigate alerts and call cardholders to verify legitimate payments.
2. **Customer Friction and Attrition Cost:** Blocking or holding an urgent, legitimate transaction for days frustrates valuable customers who generate significant bank revenue, increasing complaints and triggering customer churn to competing banks.

Conversely, every **false negative** (missed fraud) incurs direct financial loss. Balancing precision against recall cannot rely on intuition alone, especially when two candidate models exhibit close true-positive ($TP$) and false-positive ($FP$) profiles across $1{,}000{,}000$ transactions—for instance, comparing Model 1 ($100\text{ FP}$, $200\text{ TP}$) against Model 3 ($5\text{ FP}$, $100\text{ TP}$). Neither raw accuracy nor a single isolated count tells you which model to ship; the optimal choice depends on evaluating precision, recall, and the explicit asymmetric financial cost of each error type (which we formalize in Section 8.3).

### Diagnostic EDA Habits and Production Evaluation Guardrails

Before building any fraud model, practitioners should embed a strict exploratory data analysis (EDA) sanity check and four non-negotiable evaluation guardrails into every workflow:

> [!warning] Benchmark Your Dataset's Fraud Rate First
> Before training a single model, compare your dataset's observed fraud rate against established industry benchmarks for that specific product and market:
> - **Suspiciously High Fraud Rate:** Often indicates a biased historical sample (e.g., pre-filtered data) or a labelling pipeline bug rather than true population incidence.
> - **Suspiciously Low Fraud Rate:** Strongly signals severe underreporting or immature, delayed labels in recent periods.

In addition, four operational guardrails govern honest fraud model evaluation:

1. **Split by Time, Never at Random:** Because fraud tactics continuously evolve, random train–test splits leak temporal patterns and overstate performance. Only a chronological future holdout window provides an honest test.
2. **Account for Label Delay:** Immature labels make recent days look cleaner than they truly are, artificially depressing measured precision and distorting PR-AUC on recent windows.
3. **Evaluate at Operational Review Capacity:** Judge models by how many true frauds (and fraudulent rupees) land inside the top-$k$ alerts investigators can actually review, rather than relying solely on global accuracy or ROC-AUC.
4. **Inspect Recall by Fraud Type:** A strong aggregate recall score can easily mask catastrophic failure ($0\%$ recall) on a newly emerged fraud tactic the model has never seen before.

---

# 8.2 Feature Engineering for Fraud Detection

A single transaction viewed in isolation rarely reveals whether it is fraudulent. A ₹$5{,}000$ purchase at an electronics store could be completely routine—or it could be the third rapid-fire attempt in ten minutes on a card that sat dormant for three months. Fraud detection models derive most of their predictive power from **contextual feature engineering**: capturing temporal bursts through velocity features, personalizing expectations through behavioural baselines, and exposing coordinated syndicates through network and graph-based features.

## Velocity Features and Sliding Time Windows

> [!abstract] Definition: Velocity Feature
> A **velocity feature** measures the rate, frequency, cumulative monetary volume, or diversity of a specific activity over a defined sliding (rolling) window of past time $[t - w, t)$ immediately preceding an incoming transaction at timestamp $t$.

Why are velocity features the single most widely used feature family in fraud analytics? The intuition comes straight from adversary incentives: once a criminal compromises a card or account, they know the clock is ticking before the victim notices and the bank freezes the account. Consequently, fraudsters try to monetize the stolen credential as fast as possible, generating a bursty, rapid-fire activity signature that differs sharply from normal human shopping cadences. To stop attacks while they are still unfolding rather than days afterward, velocity features must be updated dynamically in near-real time as each new transaction arrives.

### Core Velocity Feature Definitions

Four concrete velocity patterns form the backbone of production card-fraud systems:

1. **Transaction Count over Short Rolling Windows (e.g., $1\text{ hour}$, $24\text{ hours}$):** Counts how many transactions have occurred on a card or account in the preceding window, directly exposing rapid, bursty spending sprees.
2. **Cumulative Spend over a Rolling Window:** Sums the total monetary value transacted over $[t - w, t)$, catching criminals who split a large theft into multiple medium-sized purchases below single-transaction alert rules.
3. **Distinct Merchant Count over a Short Window:** Counts how many different merchants a card has hit in a brief period (e.g., $10\text{ minutes}$ or $1\text{ hour}$). Rapidly hitting many distinct merchants is the classic signature of **card testing**, where a fraudster runs small automated probes across merchants to verify whether stolen card details are still active before attempting high-value purchases.
4. **Distinct Geographic Locations (or Coordinates) over a Short Window:** Tracks distinct cities or latitude–longitude coordinates associated with recent transactions. A card appearing in two geographically distant cities within minutes flags a physically impossible travel pattern ("impossible travel") that one genuine cardholder could not perform.

### Multi-Horizon Window Selection Trade-Offs

Selecting the window length $w$ is a deliberate modelling decision involving a direct bias–variance and responsiveness trade-off:

- **Very Short Windows (e.g., $5\text{ minutes}$):** Excel at catching sudden automated card-testing bursts instantaneously, but generate noisy false positives when a genuine shopper pays for several legitimate items in quick succession (e.g., at a mall or transit hub).
- **Longer Windows (e.g., $7\text{ days}$):** Smooth out normal short-term shopping noise, but react far too slowly to halt a fast-moving fraud attack unfolding in real time.

> [!note] Multi-Horizon Feature Engineering
> Rather than guessing a single "correct" time horizon upfront, strong production fraud systems compute the exact same velocity statistic across **multiple simultaneous window lengths**—for example, $1\text{ hour}$, $24\text{ hours}$, and $7\text{ days}$—and allow the downstream model to learn which horizon (or combination of horizons) best separates fraud from legitimate behaviour for each pattern.

## Behavioural Baselines and Personalised Ratios

Velocity features become dramatically more informative when paired with **behavioural baseline features**—long-term statistical profiles of what constitutes "normal" for each individual customer. A customer's behavioural baseline captures attributes learned from their own historical activity, such as:

- Typical average and maximum transaction size (e.g., ₹$5{,}000$–₹$10{,}000$ for a routine saver versus ₹$50{,}000$ for a frequent corporate spender).
- Usual merchant categories and previously visited merchants.
- Normal geographic footprint and registered devices.

Consider why raw thresholds fail without baselines: a ₹$50{,}000$ purchase is entirely ordinary for a high-spending customer whose baseline sits around that level, yet deeply suspicious for a customer who has never spent more than ₹$5{,}000$—even if both transactions exhibit identical raw 1-hour velocity counts.

To make deviations directly comparable across a heterogeneous customer base, the strongest fraud models engineer **personalised ratio features** that normalize current activity against the customer's own baseline:

$$
\text{Velocity Ratio}_{i,t} = \frac{\text{Current-Hour Transaction Count}_{i,t}}{\text{Customer } i\text{'s Typical Average Hourly Transaction Count}}
$$

$$
\text{Amount Ratio}_{i,t} = \frac{\text{Current Transaction Amount}_{i,t}}{\text{Customer } i\text{'s Historical Rolling Average Transaction Amount}}
$$

By dividing current behaviour by an individualized historical expectation, these engineered ratios transform absolute counts and rupee amounts into dimensionless anomaly scores that generalize cleanly across customers with vastly different incomes and lifestyles. This general principle—measuring deviation relative to an individualized baseline rather than a universal cutoff—recurs across anomaly detection domains well beyond payments.

## Network and Graph-Based Features

Individual velocity and behavioural features excel at detecting single-account compromise, yet organised fraud rings deliberately defeat them. Suppose a syndicate steals $50$ card numbers from a breached website and executes only two or three small purchases per card simultaneously. Viewed in isolation, every single card looks completely ordinary and passes every velocity and baseline check—yet in aggregate, the ring extracts substantial stolen value. Detecting distributed, coordinated attacks requires zooming out from isolated transactions to the **relationships between entities**.

### Representing Transaction Networks as Graphs

> [!abstract] Definition: Transaction Network Graph
> A **transaction network** is modelled as a graph $G = (V, E)$, where the set of **nodes** (vertices) $V$ represents relevant financial and technical entities—such as customer accounts, payment cards, devices (device fingerprints), phone numbers, IP addresses, latitude–longitude locations, and physical shipping addresses—and the set of **edges** $E$ links any two nodes that share an observed interaction or common attribute (e.g., a peer-to-peer payment between two accounts, two accounts registered on the same device, or two unrelated orders shipped to the same physical delivery address).

Once transactions and entity metadata are encoded as a graph $G = (V, E)$, organised fraud reveals itself through **structural topology**. A classic structural signature of a coordinated fraud ring is a **tightly interconnected cluster** of accounts sharing devices, addresses, or internal money flows with one another while remaining only loosely connected to the broader legitimate customer population.

> [!example] Example: Exposing a Fraud Ring Invisible to Velocity Features
> Three separate customer accounts are opened on three different days under what appear to be three completely unrelated individuals. Each account executes modest, unremarkable purchases that comfortably pass every individual velocity and behavioural baseline rule. However, inspecting entity metadata reveals that all three accounts share the exact same registered **device fingerprint** and ship their orders to the exact same **physical delivery address**. Explain how a graph representation surfaces this attack.

**Solution:**
In isolation, each account exhibits low transaction frequency, ordinary spend ratios, and zero single-account anomalies, so per-account velocity and baseline models assign all three low risk scores. When mapped onto a transaction network graph $G = (V, E)$, the three account nodes connect directly to a single shared device node and a single shared shipping-address node, forming a dense, tightly knit local cluster. Because three genuinely unrelated retail customers would virtually never share both an identical device fingerprint and an identical physical delivery address by coincidence, graph-derived **shared-attribute counts** and **community detection** features immediately spike for all three accounts, exposing the coordinated ring. $\blacksquare$

### Core Graph Metrics for Fraud Detection

Once constructed, structural properties of the graph are extracted as numerical features and fed directly into downstream classifiers alongside velocity and behavioural features:

1. **Degree Centrality:** Counts the number of direct edges connected to a node. An account transferring funds to or from an unusually large number of distinct accounts—or a single device/location linked to dozens of distinct payment cards—exhibits abnormally high degree centrality and merits heightened scrutiny.
2. **Shared Attribute Counts:** Quantifies how many distinct accounts or cards share a specific identifier (such as the same device fingerprint, phone number, geolocation coordinates, or shipping address) within a given timeframe.
3. **Community Detection:** Algorithms that partition a large network into densely connected subgroups, automatically surfacing tightly knit clusters of colluding accounts even when no single member account looks suspicious on its own.

### Operational Architecture: Real-Time vs. Batch Computation

While network features are uniquely powerful against organised crime, maintaining them at institutional scale introduces heavy computational constraints. A bank's full customer-entity graph can span tens of millions of nodes and billions of edges; recomputing global graph algorithms such as community detection from scratch on every incoming card swipe is far too slow to satisfy millisecond scoring deadlines.

Consequently, real production fraud platforms adopt a **hybrid feature-computation architecture**:

- **Fast Real-Time Layer:** Lightweight velocity features, customer baselines, and simple streaming shared-attribute counters (e.g., distinct cards seen on a device in the last $24\text{ hours}$) are maintained in fast-access online stores to drive immediate, real-time authorization decisions.
- **Periodic Batch Layer:** Computationally expensive global graph features (such as community detection and deep multi-hop network metrics) are recomputed periodically on a scheduled batch cadence—hourly or daily—to flag elevated-risk accounts, rings, and clusters for proactive investigator review or to enrich online risk lookup tables.

### Shared Industry Defenses: Mule Accounts and MuleHunter.ai

A major challenge in network-based fraud detection is that organised rings rarely stay inside a single bank. Cybercrime syndicates frequently rely on **mule accounts**—bank accounts opened using rented or borrowed identity credentials (such as PAN and Aadhaar cards obtained from unsuspecting or compensated individuals, often in rural areas) to rapidly siphon, layer, and launder stolen funds across a chain of accounts spanning multiple banks. Any single bank only sees its own fragment of the graph.

To close this cross-institution blind spot in India, the **Reserve Bank of India Innovation Hub (RBIH)** developed **`MuleHunter.ai`**, a shared AI-driven defense platform specifically targeting mule accounts:

- It was initially piloted using transaction datasets from two large public sector banks.
- On 12 May 2026, the Cybercrime Center and RBIH signed a Memorandum of Understanding (MoU) to coordinate defenses against mule accounts.
- By 28 July, `MuleHunter.ai` had expanded to **29 banks** participating through a shared data platform.

Inter-bank fraud data sharing unlocks far stronger cross-network visibility, yet simultaneously raises fundamental industry governance questions that institutions and regulators must resolve together: how to safeguard customer **data privacy**, how to measure marginal gains in **detection accuracy**, and who bears **accountability** when a shared platform triggers a wrong flag on a legitimate customer.

---

# 8.3 Modelling Approaches, Threshold Economics, and Real-Time Deployment

With velocity, behavioural, and network features engineered, the next two architectural choices determine whether a fraud system succeeds in production: selecting the right **modelling paradigm** (supervised, unsupervised, or hybrid) and deploying it under strict **real-time operational and economic constraints**.

## Supervised, Unsupervised, and Semi-Supervised Paradigms

In credit risk modelling, supervised learning dominates almost exclusively. In fraud detection, however, the adversarial nature of the domain gives unsupervised anomaly detection a far larger operational role.

### Supervised Learning and Where Its Assumptions Break

**Supervised learning** (such as Logistic Regression and Gradient Boosted Decision Trees) learns a mapping from features $X$ to fraud probability $P(y = 1 \mid X)$ using confirmed, labelled historical fraud cases. It performs exceptionally well when an institution possesses a substantial volume of labelled historical examples covering recurring, well-understood fraud typologies—such as classic stolen-card spending bursts. Standard practices from Module 6 apply directly: class weighting or resampling for extreme imbalance, time-ordered validation, and evaluation via PR-AUC and precision–recall curves.

However, supervised learning rests on one foundational assumption: **the future will resemble the past closely enough for historical patterns to remain predictive**. Under an adversarial opponent, this assumption routinely breaks down. When fraudsters invent a genuinely novel attack vector that never appeared in the historical training window, a purely supervised model has zero labelled examples of that tactic and can fail completely to flag it.

### Unsupervised Anomaly Detection

**Unsupervised anomaly detection** flips the framing entirely. Rather than learning what *fraud* looks like from past labels, it learns the structure of *normal, legitimate behaviour* from unlabelled transaction data and flags any observation that deviates sharply from that learned norm—whether or not the deviation resembles any previously documented fraud scheme.

Two widely used unsupervised techniques in fraud analytics are:

1. **Isolation Forests:** Recursively partition the feature space using random splits across randomly chosen features. Because rare, anomalous transactions sit isolated far from dense clusters of ordinary customer behaviour, they require **far fewer splits** (shorter average path lengths from the tree root) to isolate than normal points, producing high anomaly scores without ever seeing a single fraud label.
2. **Clustering-Based Methods:** Partition transactions into dense behavioural clusters representing normal customer regimes and flag observations that lie far away from every established cluster centroid.

Because unsupervised methods need no fraud labels, they excel at surfacing zero-day tactics and newly emerging fraud rings. Their trade-off is typically lower precision on known fraud compared to a well-trained supervised classifier, since not every statistical outlier is malicious (a customer booking a once-a-year international flight is anomalous, not fraudulent).

### Semi-Supervised Learning and Hybrid Production Systems

Between the two extremes lies **semi-supervised learning**, which combines a very small set of confirmed fraud labels—often all an institution has during the early days of an emerging attack—with a massive pool of unlabelled transactions to improve detection beyond what either purely supervised or purely unsupervised methods could accomplish alone.

In practice, the strongest production fraud platforms do not force an either-or choice; they deploy a **multi-layered hybrid architecture**:

- **Primary Supervised Layer:** Trained on confirmed historical fraud to catch well-understood, recurring typologies with high precision and recall.
- **Parallel Unsupervised Anomaly Layer:** Runs alongside the supervised model specifically to surface novel, previously unseen patterns that the supervised classifier was never trained to recognize.
- **Human Investigation & Feedback Bridge:** High-scoring alerts from either layer route to human fraud analysts. Every confirmed fraud (or confirmed false positive) discovered by analysts is logged and fed back into the labelled training corpus, progressively teaching the supervised layer to recognize the newly discovered tactic in future retraining cycles.

| Paradigm | Label Requirement | Core Mechanism | Strengths | Key Limitations |
| :--- | :--- | :--- | :--- | :--- |
| **Supervised Learning** | Substantial confirmed historical fraud labels | Learns decision boundaries separating labelled fraud from legitimate transactions | High precision and recall on recurring, well-known fraud patterns | Blind to novel, zero-day fraud tactics absent from training data |
| **Unsupervised Anomaly Detection** | None (unlabelled transactions) | Learns normal behavioural density (e.g., Isolation Forests, clustering) and flags sharp deviations | Can catch brand-new, unseen fraud patterns immediately | Higher false-positive rate (unusual legitimate behaviour looks anomalous); lower precision than supervised models on known fraud |
| **Semi-Supervised Learning** | Small set of confirmed labels + large unlabelled pool | Leverages unlabelled distribution structure alongside sparse confirmed fraud examples | Bridges the gap when a new fraud pattern has only a handful of confirmed cases | Greater algorithmic and operational complexity |
| **Hybrid (Supervised + Unsupervised)** | Historical labels + ongoing investigator feedback | Runs supervised and unsupervised layers in parallel; analyst confirmations feed retraining | Combines high precision on known fraud with early detection of novel tactics | Requires investigator capacity and disciplined feedback-loop engineering |

## Real-Time Scoring Architecture and Production Constraints

A fraud model that achieves impressive PR-AUC in an offline Jupyter notebook delivers zero preventive value unless it can score a live payment in the fleeting fraction of a second between a customer tapping a card (or clicking "Pay") and the authorization response returning.

### Strict Latency Constraints and the Feature–Latency Trade-Off

> [!theorem] Real-Time Fraud Scoring Latency Budget
> Production real-time payment fraud scoring operates under a strict end-to-end latency constraint of approximately **$100\text{ milliseconds}$** (one-tenth of a second)—and frequently much less—to avoid introducing noticeable checkout delay or payment timeouts.

This constraint directly dictates both feature engineering and model selection:

1. **Inference Speed:** Models must evaluate a single transaction almost instantaneously at inference time (ruling out sluggish architectures that take seconds per request).
2. **The Feature–Latency Trade-Off:** Every additional feature added to a production model adds lookup or computation overhead. Computing rolling $30$-day baselines or multi-hour distinct-merchant counts from raw historical database tables at transaction time would blow past the $100\text{ ms}$ budget immediately.

Historically—even a decade ago—many banks ran fraud detection primarily in **overnight batch jobs**, scanning yesterday's transactions at night and producing alert queues the next morning. By the time fraud was spotted or reported by customers, funds had already been withdrawn and rolling back settled transactions was extraordinarily difficult. Modern real-time scoring solves this by **precomputing and continuously updating** customer profiles, velocity counters, and lookup tables in fast-access online feature stores so that runtime scoring performs fast lookups rather than expensive historical scans.

### End-to-End Real-Time Scoring Pipeline and Graded Responses

A standard production real-time fraud scoring pipeline executes four stages within the $100\text{ ms}$ window:

1. **Transaction Ingestion:** An incoming payment request triggers an API call to the fraud scoring service carrying raw request fields (amount, timestamp, merchant, channel, card ID, device ID).
2. **Fast Feature Retrieval:** The service fetches precomputed customer behavioural baselines, streaming velocity counters, and recent batch-computed network risk attributes from a low-latency online feature store.
3. **Instantaneous Model Scoring:** The deployed model(s) score the assembled feature vector in milliseconds, outputting a calibrated fraud probability or risk score $s \in [0, 1]$.
4. **Threshold Routing & Graded Response:** Rather than treating every alert as an outright hard block, the decision engine applies pre-agreed business thresholds to execute a **graded response**:
   - **Low Risk ($s < \tau_{\text{low}}$):** Automatically **approve** the transaction seamlessly.
   - **Medium / Elevated Risk ($\tau_{\text{low}} \le s < \tau_{\text{high}}$):** Hold or route to **step-up authentication / verification** before releasing funds—such as SMS/email OTP, bot/CAPTCHA challenges, multi-factor card-grid verification (e.g., entering two-digit numbers mapped to specific alphabet squares on the back of a debit/credit card), WhatsApp confirmation prompts, or an **auto-triggered outbound verification call** popping customer and transaction details onto a human transaction-monitoring agent's screen.
   - **High Risk ($s \ge \tau_{\text{high}}$):** Automatically **decline / block** the transaction (and alert the cardholder/investigator).

> [!note] Defense-in-Depth Beyond Static Security Controls
> Static security checks such as CVV codes, OTPs, and physical card grids provide vital preventive layers, yet none is infallible on its own—for instance, if a fraudster obtains a soft copy (photo) of a card's grid or intercepts credentials via social engineering. Real-time ML risk scoring provides a dynamic behavioural guardrail operating silently *behind* these static authentication controls.

### Post-Deployment Failure Modes

Passing User Acceptance Testing (UAT) on historical sample datasets does not guarantee smooth production performance. Once a fraud model goes live, four common operational failure modes emerge:

- **Scalability Bottlenecks:** Offline training and UAT datasets are tiny compared to peak live payment traffic; feature stores, APIs, and scoring servers must handle massive concurrent throughput without queuing delays.
- **Latency Degradation:** Adding complex features or slow database joins pushes response times beyond the $100\text{ ms}$ ceiling.
- **Data and Concept Drift:** Shifting customer spending patterns (e.g., festive seasons) or adversarial adaptation degrade precision and recall silently if unmonitored.
- **Uncontrolled False-Positive Fallout:** Even small upward drifts in false-positive rates rapidly overwhelm human review queues, inflate contract call-center expenses, and provoke customer complaints and account closures.

## Cost-Sensitive Threshold Optimization and Business Governance

Because false negatives (missed fraud), human alert reviews, and false positives (customer friction) carry vastly different rupee costs, choosing the operating classification threshold $\tau$ is an **economic optimization problem**, not a purely statistical one.

Let a bank score $N$ transactions containing $P$ actual frauds. For any candidate decision threshold $\tau$ that flags $F = TP + FP$ transactions—correctly catching $TP$ frauds, missing $FN = P - TP$ frauds, and wrongly flagging $FP = F - TP$ legitimate customers—the total expected operational cost is:

$$
\text{Total Cost}(\tau) = \underbrace{FN \cdot C_{FN}}_{\text{Missed Fraud Cost}} + \underbrace{(TP + FP) \cdot C_{\text{rev}}}_{\text{Review Cost}} + \underbrace{FP \cdot C_{FP}}_{\text{Customer Friction Cost}}
$$

where $C_{FN}$ is the average financial loss per missed fraud, $C_{\text{rev}}$ is the analyst/operational cost to review one flagged alert, and $C_{FP}$ is the customer friction and expected attrition cost per wrongly flagged legitimate customer.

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
First, let us compute the confusion-matrix counts ($TP$, $FN = 200 - TP$, and $FP = \text{Flagged} - TP$) for each threshold:

- **Threshold A (Strict):** $\text{Flagged} = 150$, $TP = 90$, $FN = 200 - 90 = 110$, $FP = 150 - 90 = 60$.
- **Threshold B (Balanced):** $\text{Flagged} = 600$, $TP = 140$, $FN = 200 - 140 = 60$, $FP = 600 - 140 = 460$.
- **Threshold C (Loose):** $\text{Flagged} = 2{,}500$, $TP = 175$, $FN = 200 - 175 = 25$, $FP = 2{,}500 - 175 = 2{,}325$.

**Part 1 ($C_{FN} = ₹10{,}000$, $C_{\text{rev}} = ₹100$, $C_{FP} = ₹300$):**

$$
\begin{aligned}
\text{Cost}(A) &= (110 \times 10{,}000) + (150 \times 100) + (60 \times 300) \\
&= 11{,}00{,}000 + 15{,}000 + 18{,}000 = ₹11{,}33{,}000
\end{aligned}
$$

$$
\begin{aligned}
\text{Cost}(B) &= (60 \times 10{,}000) + (600 \times 100) + (460 \times 300) \\
&= 6{,}00{,}000 + 60{,}000 + 1{,}38{,}000 = ₹7{,}98{,}000
\end{aligned}
$$

$$
\begin{aligned}
\text{Cost}(C) &= (25 \times 10{,}000) + (2{,}500 \times 100) + (2{,}325 \times 300) \\
&= 2{,}50{,}000 + 2{,}50{,}000 + 6{,}97{,}500 = ₹11{,}97{,}500
\end{aligned}
$$

Notice an important trap here: even though Threshold C has the smallest missed-fraud loss (₹$2{,}50{,}000$), its massive false-positive volume ($2{,}325$) inflates review and friction costs so severely that it ends up the *most expensive* option overall! Under ₹$300$ friction cost, **Threshold B (Balanced)** is cheapest at **₹$7{,}98{,}000$**.

**Part 2 ($C_{FN} = ₹10{,}000$, $C_{\text{rev}} = ₹100$, $C_{FP} = ₹3{,}000$):**

$$
\begin{aligned}
\text{Cost}(A) &= 11{,}00{,}000 + 15{,}000 + (60 \times 3{,}000) \\
&= 11{,}00{,}000 + 15{,}000 + 1{,}80{,}000 = ₹12{,}95{,}000
\end{aligned}
$$

$$
\begin{aligned}
\text{Cost}(B) &= 6{,}00{,}000 + 60{,}000 + (460 \times 3{,}000) \\
&= 6{,}00{,}000 + 60{,}000 + 13{,}80{,}000 = ₹20{,}40{,}000
\end{aligned}
$$

$$
\begin{aligned}
\text{Cost}(C) &= 2{,}50{,}000 + 2{,}50{,}000 + (2{,}325 \times 3{,}000) \\
&= 2{,}50{,}000 + 2{,}50{,}000 + 69{,}75{,}000 = ₹74{,}75{,}000
\end{aligned}
$$

Once customer attrition costs rise tenfold to ₹$3{,}000$, **Threshold A (Strict)** becomes decisively cheapest at **₹$12{,}95{,}000$**, whereas Threshold B jumps above ₹$20\text{ lakh}$ and Threshold C explodes to ₹$74.75\text{ lakh}$.

| Threshold | Flagged | $TP$ | $FN$ | $FP$ | Missed Fraud Cost | Review Cost | Total Cost ($C_{FP}=₹300$) | Total Cost ($C_{FP}=₹3{,}000$) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **A (Strict)** | $150$ | $90$ | $110$ | $60$ | ₹$11{,}00{,}000$ | ₹$15{,}000$ | ₹$11{,}33{,}000$ | **₹$12{,}95{,}000$** |
| **B (Balanced)** | $600$ | $140$ | $60$ | $460$ | ₹$6{,}00{,}000$ | ₹$60{,}000$ | **₹$7{,}98{,}000$** | ₹$20{,}40{,}000$ |
| **C (Loose)** | $2{,}500$ | $175$ | $25$ | $2{,}325$ | ₹$2{,}50{,}000$ | ₹$2{,}50{,}000$ | ₹$11{,}97{,}500$ | ₹$74{,}75{,}000$ |

**Part 3 (Governance and Estimation of $C_{FP}$):**
Changing a single business cost flips the optimal decision threshold completely—and in real retail banking, $C_{FP}$ is directly proportional to customer segment value (losing a customer earning ₹$50{,}000$/month carries a far lower revenue loss than losing a premier customer earning ₹$3$–$5\text{ lakh}$/month who holds multiple high-margin products). Setting $C_{FP}$ is **not** a regulatory mandate and **not** a decision for the data science or AI team; it is strictly a **business / management decision**. Banks estimate $C_{FP}$ empirically from post-deployment **customer complaint volumes**, **customer churn/attrition rates** measured specifically among cardholders whose genuine payments were falsely blocked, and the resulting lost customer lifetime value. The data science team's responsibility is to model scenarios, quantify these trade-offs transparently, and present decision tables so business leadership can set the operating risk appetite. $\blacksquare$

## Continuous Monitoring, Retraining, and Explainability

Launching a fraud model into production is the starting line, not the finish line.

### Closing the Feedback Loop

Because adversaries adapt continuously, deployed fraud models require **continuous, rolling monitoring**—far more intensive than the periodic recalibration schedule of credit scorecards. Fraud operations teams continuously monitor:

- Rolling **precision** and **recall** (broken down overall and by known fraud typology).
- **Data distribution drift** in incoming feature streams.
- **Emerging missed patterns** reported through customer disputes or investigator escalations.

Whenever performance degrades or analysts confirm a new fraud tactic, the team retrains and redeploys the model—in fast-moving payment institutions, retraining cycles run as frequently as **every week**. Crucially, every transaction flagged by either the supervised classifier or the unsupervised anomaly layer and subsequently reviewed by a human investigator yields a **confirmed label** (true fraud or false positive). Feeding these freshly verified outcomes directly back into the training dataset closes the operational lifecycle:

$$
\text{Deploy} \longrightarrow \text{Monitor} \longrightarrow \text{Investigate} \longrightarrow \text{Retrain} \longrightarrow \text{Redeploy}
$$

Without this closed feedback loop, any fraud system—no matter how sophisticated at launch—inevitably grows stale against an evolving adversary.

### Post-Hoc Explainability and Reason Codes

Connecting back to the interpretability trade-offs from Module 6: whenever a fraud system declines a customer's payment or triggers intrusive step-up authentication, the customer expects—and regulations in many jurisdictions mandate—a clear, reasonable explanation of why. While linear models like Logistic Regression are inherently transparent, top-performing fraud classifiers are typically complex tree ensembles such as Gradient Boosted Decision Trees.

Production fraud systems bridge this gap by pairing high-accuracy black-box ensembles with **post-hoc explainability tools such as SHAP (SHapley Additive exPlanations)**. Alongside each transaction's numerical risk score, the explainability layer generates concise, human-readable **reason codes** identifying the top features driving that individual alert—for example, highlighting that an *unusual geographic location* combined with *abnormally high 1-hour transaction velocity* drove the flag. These reason codes simultaneously empower human investigators to adjudicate alerts faster and satisfy regulatory and customer-communication requirements.

---

# 8.4 Experiential Learning: Hunting Card Fraud Under a Review Budget

The Week 8 Experiential Learning Lab (`Week8_ELC_Starter.ipynb`) translates every concept in Module 8 into an end-to-end fraud analytics investigation at a fictional institution, **NovaCard Bank**.

## Lab Scenario, Constraints, and Evaluation Framework

### Business Context and Operational Constraints

As a data scientist on NovaCard Bank's fraud analytics team, you are tasked with replacing simple legacy rules with a machine learning ranking model over **90 days of time-stamped synthetic card transactions** (`card_transactions.csv`, containing approximately $118{,}000$ transactions; note that as a simplified course dataset, all fraud occurs online, so numerical conclusions are pedagogical rather than bank-specific). Investigators have also noticed recent fraud cases slipping past existing rules, though nobody has yet identified what those cases share in common.

Your solution must obey five strict production-realistic constraints:

1. **Chronological Time-Ordered Splits:** Train exclusively on days $0$–$44$, validate and select models on days $45$–$59$, and touch the test window (days $60$–$89$) **only once** for final reporting.
2. **Strict Anti-Leakage Feature Construction:** Every engineered feature for a transaction at time $t$ may use *only* information available strictly before $t$.
3. **Fixed Review Budget ($1.5\%$):** Investigators can examine only the **top $1.5\%$** highest-scored transactions in any evaluation window.
4. **Real-Time Latency Ceiling:** The complete scoring decision must return within approximately **$100\text{ ms}$**.
5. **Prohibited Post-Investigation Fields:** Never use `fraud_type` or `fraud_reported_at` as model input features—both are recorded strictly *after* an investigation completes (`fraud_type` may only be used post-hoc to diagnose where models succeed or fail).

### Evaluation Metrics Under a Review Budget

Because accuracy is completely uninformative under $\approx 1\%$ fraud incidence and investigators operate under a hard review capacity $b = 0.015$, the lab evaluates every model using operational ranking metrics implemented in `budget_metrics(y, score, amount, budget=0.015)` and `recall_by_type(ftype, y, score, budget=0.015)`:

- **PR-AUC (Average Precision):** Measures how tightly true frauds are concentrated at the very top of the model's score ranking (a random ranking achieves approximately the base fraud rate, $\approx 0.01$).
- **Recall@Budget:** Among all true frauds in the window, the fraction that land inside the top $k = \max(\text{round}(b \cdot N), 1)$ highest-scored alerts:
  $$
  \text{Recall@Budget} = \frac{\sum_{i \in \text{Top-}k} y_i}{\max\left(\sum_{i=1}^{N} y_i,\, 1\right)}
  $$
- **Precision@Budget:** Among the top $k$ flagged transactions sent to investigators, the fraction that are genuinely fraudulent:
  $$
  \text{Precision@Budget} = \frac{1}{k} \sum_{i \in \text{Top-}k} y_i
  $$
- **Value Caught (%):** The percentage of total fraudulent rupee value captured inside the review budget:
  $$
  \text{Value Caught \%} = 100 \times \frac{\sum_{i \in \text{Top-}k} \text{amount}_i \cdot \mathbb{I}(y_i = 1)}{\max\left(\sum_{i=1}^{N} \text{amount}_i \cdot \mathbb{I}(y_i = 1),\, 1\right)}
  $$
- **Recall by Fraud Type:** Evaluates $\text{Recall@Budget}$ separately across fraud types `A`, `B`, and `C` so an aggregate score cannot conceal blind spots on a specific attack typology.

### Anti-Leakage Helper Architecture

Two vectorized helper functions in the starter notebook enforce strict causal temporal ordering:

1. **`add_past_window(df, key, time_col, value_col, window, prefix)`:** Groups transactions by entity `key` (e.g., `card_id`), stably sorts timestamps within each group, computes prefix cumulative sums `cs` of `value_col`, and uses `lo = np.searchsorted(tt, tt - w, side="left")` against `hi = np.arange(len(order))` to compute `{prefix}_count = hi - lo` and `{prefix}_sum = cs[hi] - cs[lo]`. Because index `hi` is strictly excluded from the half-open slice `[lo, hi)`, the current transaction and all future transactions can never leak into the feature.
2. **`add_past_distinct(df, key, value_col, time_col, window, name)`:** Uses the same causal window boundary `lo = np.searchsorted(tt, tt - w, side="left")` to count the number of distinct values of `value_col` across strictly earlier transactions in the window combined with the current row's own value (`len(set(vv[lo[i]:i]) | {vv[i]})`), which is ideal for counting distinct merchants per card or distinct cards per device.

## Structured Lab Workflow (Steps 1–9)

### Step 1: Time-Ordered Splits and Data Audit

Load `card_transactions.csv` with `timestamp` parsed as datetime, sort chronologically, derive `day` (elapsed days since `2026-01-01`) and `hour`, and construct boolean masks `TRAIN` ($\text{day} < 45$), `VAL` ($45 \le \text{day} < 60$), and `TEST` ($\text{day} \ge 60$) with `BUDGET = 0.015`. Produce a summary table reporting transaction count, fraud count, fraud rate, and allowed alert count ($1.5\%$) per window.

**Analytical Takeaway (Question 1):** Splitting chronologically rather than randomly mirrors real deployment—where past transactions must predict evolving future tactics—and prevents temporal leakage from sharing the same card bursts or attacks across train and test sets. Excluding `fraud_type` and `fraud_reported_at` prevents **target leakage**, since both columns are populated only *after* a transaction is already known to be fraudulent.

### Step 2: Baseline Model on Raw Transaction Fields

Construct the **RAW** feature set from fields available directly in a single transaction payload: `log_amount` ($\ln(1 + \text{amount})$), `is_night` ($\text{hour} < 6$), `online` (channel equals Online), one-hot encoded `merchant_category`, `hour`, and `is_foreign`. Fit a pipeline of `StandardScaler` followed by `LogisticRegression(max_iter=3000, class_weight="balanced")` on `TRAIN` and score `VAL` using `budget_metrics`.

**Analytical Takeaway (Question 2):** This raw baseline sets the benchmark for what single-transaction fields alone can achieve without historical context. Global accuracy is intentionally omitted because under $\approx 1\%$ fraud prevalence, a trivial model predicting "no fraud" everywhere attains $\approx 99\%$ accuracy while catching $0\%$ of fraud.

### Step 3: Leakage-Free Velocity and Behavioural Features

Using the provided past-only helpers and causal group operations, engineer nine **VEL** features capturing card velocity and individual behavioural baselines:

| Feature Name | Causal Definition & Edge-Case Handling | Signal Captured |
| :--- | :--- | :--- |
| `c1h_count`, `c1h_sum` | Count and total amount on `card_id` in the strictly preceding $1\text{ hour}$ (`add_past_window`) | Immediate rapid burst spending |
| `c24h_count`, `c24h_sum` | Count and total amount on `card_id` in the strictly preceding $24\text{ hours}$ (`add_past_window`) | Medium-horizon velocity and cumulative drain |
| `merch_1h` | Distinct merchants on `card_id` in the preceding $1\text{ hour}$ including the current transaction (`add_past_distinct`) | Broad multi-merchant card testing |
| `amount_ratio` | Current `amount` divided by card's past $30\text{-day}$ average amount (`1.0` if no history; capped at $50$) | Personalised spend spike relative to customer baseline |
| `mins_since_last` | Minutes elapsed since `card_id`'s previous transaction (default $30\text{ days}$ if no prior transaction) | Cadence acceleration / dormant-card reactivation |
| `new_merchant` | $1$ if `card_id` has never transacted at this merchant previously; $0$ otherwise | Novelty against personal merchant footprint |
| `new_device` | $1$ if `card_id` has never used this device previously (online transactions only; $0$ otherwise) | Unrecognized device / credential takeover signal |

Verify causal correctness against the built-in **Checkpoint** on transaction `T0004114`: `c1h_count = 6`, `c1h_sum = 1048.48`, `merch_1h = 7`, and `amount_ratio = 0.01`. Any discrepancy indicates either unsorted timestamps or accidental inclusion of the current row inside the lookback window. Refit the Logistic Regression pipeline on `RAW + VEL` and compare validation `budget_metrics` against the Step 2 baseline.

**Analytical Takeaway (Question 3):** Adding velocity and behavioural baselines dramatically lifts PR-AUC, recall@budget, and value caught because individual transactions gain temporal and personal context. Computing any feature over the entire dataset without causal filtering—for example, using a card's *overall 90-day mean amount* (which includes future transactions) or *including the current transaction inside its own 1-hour sum*—would leak future information unavailable at live authorization time.

### Step 4: Gradient Boosting vs. Logistic Regression and Feature Importance

Fit `HistGradientBoostingClassifier(random_state=42, class_weight="balanced")` on `RAW + VEL` over `TRAIN`, compare its validation `budget_metrics` against both the RAW baseline and `RAW + VEL` Logistic Regression, and compute `sklearn.inspection.permutation_importance` (`scoring="average_precision"`, `n_repeats=2`) on `VAL` to inspect the top 6 drivers.

**Analytical Takeaway (Question 4):** Gradient boosting typically outperforms linear logistic regression as the main supervised layer because decision trees naturally model non-linear thresholds and feature interactions (e.g., high `amount_ratio` *combined with* `new_device` and `is_night`) without manual interaction engineering. However, choosing gradient boosting trades away intrinsic linear interpretability (requiring post-hoc tools like SHAP for customer/regulatory reason codes). Meanwhile, **permutation importance** reveals how strongly validation PR-AUC drops when a single feature is shuffled, but it cannot establish causal mechanisms and can underestimate importance among correlated features (such as `c1h_count` and `merch_1h`) because the unshuffled partner compensates when one is permuted.

### Step 5: Test Diagnosis by Fraud Type and Unsupervised Anomaly Layer

Evaluate the chosen Gradient Boosting model **once** on the `TEST` window (days $60$–$89$), reporting overall `budget_metrics` alongside `recall_by_type` for fraud types `A`, `B`, and `C`. Then train an unsupervised `IsolationForest(n_estimators=200, random_state=42)` on `TRAIN` using `VEL` features plus `log_amount` **with no fraud labels**, score `TEST` via `-iso.score_samples(...)` (negating so higher scores signify greater anomaly), and inspect both overall metrics and `recall_by_type`.

**Analytical Takeaway (Question 5):** Aggregate test performance drops relative to validation because an emerging/coordinated fraud typology (Type `C`) appears in the later test period with patterns unseen during training—causing the supervised classifier to miss Type `C` even while catching familiar Types `A` and `B` reliably. Comparing the supervised gradient booster against the unsupervised Isolation Forest directly demonstrates the Module 8 core lesson: supervised models deliver superior precision and recall on recurring known fraud, whereas unsupervised anomaly detectors operate without labels and can highlight unusual patterns—yet neither layer alone can reliably catch a coordinated multi-card attack whose individual card-level velocity looks completely normal.

### Step 6: Network Feature Engineering, Interim Rule, and Closing the Feedback Loop

Acting on investigator intelligence that a single device was reused across many cards, engineer a causal **network feature** `cards_per_device_24h`: the number of distinct cards observed on the same device in the preceding $24\text{ hours}$ including the current card (computed via `add_past_distinct` over online transactions, defaulting to $1$ when no device is present). Execute three sequential actions:

1. **Distribution Diagnostic:** Compare `cards_per_device_24h` between Fraud Type `C` and legitimate transactions, and inspect its distribution in the `TRAIN` window (revealing why earlier models could not learn from it—the coordinated multi-card device-sharing pattern either did not exist or barely existed during training!).
2. **Interim Business Rule:** Design a rapid-response deterministic rule flagging any transaction with $\text{cards\_per\_device\_24h} \ge k$ for $k \in \{2, 3, 4, 5\}$. Evaluate on `TEST` the total flagged count, Type `C` recall, precision, and count of legitimate transactions wrongly flagged to pick a practical threshold balancing recall against false-positive burden.
3. **Close the Feedback Loop (Retraining):** Assuming investigators confirm all labels up through day $74$, retrain `HistGradientBoostingClassifier` on days $0$–$74$ both *with* and *without* `cards_per_device_24h`, and evaluate both models on the future window (days $75$–$89$) via `recall_by_type`.

**Analytical Takeaway (Question 6):** Neither model could exploit device-sharing earlier because the feature was absent (and the attack pattern had not yet appeared in days $0$–$44$). An **interim rule** provides an immediate tactical shield while labelled cases accumulate, though deterministic rules are brittle: they impose binary cutoffs, cannot weigh interacting risk signals, and are easy for adversaries to evade once they learn the threshold $k$ (e.g., rotating devices after $k - 1$ cards). Retraining on days $0$–$74$ with the new network feature closes the feedback loop and restores strong detection on days $75$–$89$—relying critically on the assumption that labels up to day $74$ have already been confirmed and matured.

### Step 7: Real-Time Latency Benchmarking and Feature-Serving Architecture

Benchmark single-transaction inference latency across roughly $300$ test rows (one transaction at a time using `time.perf_counter()`) for Logistic Regression, HistGradientBoosting, and Isolation Forest, reporting both **mean** and **99th-percentile (p99)** latency in milliseconds. Then map each feature group to its production serving tier:

| Feature Group | Production Serving Source at Authorization Time | Architectural Rationale |
| :--- | :--- | :--- |
| **Raw Transaction Fields** (`log_amount`, `hour`, `is_night`, `online`, `is_foreign`, `merchant_category`) | **In the live transaction request payload** | Immediately available in the authorization message; requires trivial stateless transformations with sub-millisecond overhead. |
| **Short-Horizon Velocity & Streaming Network Counters** (`c1h_count`, `c1h_sum`, `c24h_count`, `c24h_sum`, `merch_1h`, `mins_since_last`, `cards_per_device_24h`) | **Fast in-memory per-card / per-device online store** (updated incrementally as each transaction streams in) | Must reflect activity from seconds or minutes ago; scanning raw transaction databases at runtime would violate the $100\text{ ms}$ SLA. |
| **Long-Horizon Behavioural Baselines & History Sets** (`30D` average for `amount_ratio`, seen-merchant/seen-device lookup sets, deep community graphs) | **Scheduled batch / near-real-time periodic store** (refreshed hourly or daily and cached for fast lookup) | Slow-moving customer baselines and large graph structures change gradually and are expensive to recompute live; caching them keeps runtime lookups under a few milliseconds. |

**Analytical Takeaway (Question 7):** Single-row model inference for Logistic Regression and HistGradientBoosting typically runs in well under a few milliseconds—easily clearing the $100\text{ ms}$ ceiling. The **model itself is rarely the latency bottleneck** in real-time fraud scoring; the true engineering bottleneck is assembling, updating, and fetching stateful velocity and network features reliably across distributed stores within the network round-trip budget.

### Step 8 (Stretch): Simulating Label Delay and Immature Labels

Using `fraud_reported_at`, construct the realistic label indicator known at any observation day $d$: $\tilde{y}^{(d)}_i = \mathbb{I}(\text{is\_fraud}_i = 1 \;\land\; \text{report\_day}_i \le d)$. Run two experiments:

1. **Evaluation Distortion:** Train Gradient Boosting on `TRAIN`, score `VAL`, and evaluate those *exact same scores* against labels known by day $60$, day $75$, and day $90$, comparing PR-AUC and precision@budget.
2. **Training on Immature Labels:** Measure what share of `TRAIN`-window frauds (days $0$–$44$) remained unreported as of day $45$, then retrain Gradient Boosting using only labels already known by day $45$ and compare validation performance against training on fully matured final labels.

**Analytical Takeaway (Question 8):** Judging a live model on very recent days (e.g., evaluating days $45$–$59$ immediately on day $60$) makes a genuinely strong model look artificially worse in precision and PR-AUC because true frauds that have not yet been reported are wrongly counted as false positives. Moreover, even if training on slightly immature labels happens to show modest degradation in a clean synthetic dataset, one should **never** assume immature labels are harmless in real banking data—especially if a fast-emerging fraud typology has longer reporting delays (like synthetic or subtle account takeover), causing the model to train heavily on mislabelled negatives right where fresh signal is needed most.

### Step 9 and Reflection: Executive Recommendation and Pre-Deployment Safeguards

Synthesize the entire investigation into a concise ($150$–$250$ word), jargon-free recommendation memo to the **Head of Fraud Operations** covering:

- Recommended model stack (Gradient Boosting as primary ranker inside the $1.5\%$ review budget, supplemented by an unsupervised anomaly layer/monitoring).
- Quantitative effectiveness inside the review budget and transparent disclosure of what the model missed (the device-sharing ring, Type `C`) and why.
- Tactical **interim rule** on `cards_per_device_24h` paired with the **retraining plan** incorporating the network feature as confirmed labels mature.
- Evaluation caveat regarding **label reporting delay** on recent periods.
- At least **two honest limitations** (e.g., simplified synthetic/online-only dataset assumptions, adversarial adaptation against static rules, latency/feature-store engineering prerequisites, or customer friction risk before auto-blocking).

Finally, the lab concludes with two critical reflection prompts: identifying which decision was hardest and what empirical evidence settled it, and specifying concrete operational safeguards required before allowing a scoring model to **automatically block** a real customer's card (such as shadow-mode testing, calibrated graded responses / step-up authentication instead of hard blocks, false-positive friction cost sign-off from business leadership, human override paths, SHAP reason codes, and real-time fallback rules if feature stores degrade).

---

# Skeleton Index

## 8.1 Fraud Typologies and Why Fraud Detection Is Hard

### Major Fraud Typologies

**Transaction Fraud**
- Define transaction fraud and characterize the evidentiary pattern it leaves in institutional transaction data.
- Explain why transaction fraud detection relies on individualized customer baselines rather than population-wide averages.
- Describe how e-commerce card-storage breaches enable coordinated transaction fraud attacks.

**Identity Fraud and Synthetic Identities**
- Define identity fraud and synthetic identity fraud, and trace the typical lifecycle of a synthetic identity attack.
- Explain why identity fraud is structurally harder to detect than transaction fraud and specify the external data sources and verification mechanisms used to counter it.

**First-Party Fraud**
- Define first-party fraud and describe how coordinated bust-out schemes unfold.
- Compare first-party fraud against both transaction/identity fraud and ordinary credit default, and explain why it requires a distinct modelling approach.

**Internal Manipulation and Organised Fraud Rings**
- Explain how organised fraud rings operate across multiple accounts and why their tactics cut across all three major external fraud typologies.

**Comparative Summary and Architectural Implications**
- Compare transaction fraud, identity fraud, first-party fraud, and organised fraud rings across perpetrator status, data signature, and primary detection signals.
- Explain why financial institutions maintain multiple specialized fraud models rather than a single universal model.

### Why Fraud Detection Is Harder Than Credit Risk Modelling

**Extreme Class Imbalance**
- Compare typical class imbalance severity in fraud detection versus credit risk modelling, and explain why naive classifiers fail on raw fraud datasets.
- State the class-imbalance mitigation techniques that become essential in fraud analytics.

**The Adversarial, Moving-Target Dynamic**
- Contrast the strategic behaviour of a fraudster against that of a retail borrower, and explain the implications for model stability, monitoring frequency, and retraining cadence.

**Label Uncertainty and Reporting Delay**
- Contrast ground-truth label availability in credit risk versus fraud detection.
- Explain how reporting delay and unreported fraud distort historical training labels and recent evaluation windows.

**Precision–Recall Trade-Offs at Operational Scale**
- Analyze the operational impact of false positives at payment-network scale, distinguishing operational review costs from customer friction and attrition costs.
- Explain why raw accuracy or a single confusion-matrix count is insufficient when comparing candidate fraud models.

**Diagnostic EDA Habits and Production Evaluation Guardrails**
- Describe the pre-modelling fraud-rate benchmarking habit and diagnose what abnormally high versus abnormally low observed rates indicate.
- State the four production evaluation guardrails governing data splitting, label maturity, review capacity, and per-typology diagnostics.

## 8.2 Feature Engineering for Fraud Detection

### Velocity Features and Sliding Time Windows

**Core Velocity Feature Definitions**
- Define velocity features and explain the adversarial incentive that produces bursty fraud signatures.
- List and explain the four core velocity feature types, including which specific fraud tactic each exposes.

**Multi-Horizon Window Selection Trade-Offs**
- Analyze the trade-off between very short sliding windows and longer sliding windows in velocity feature engineering.
- Explain the multi-horizon strategy used in production fraud models to resolve window-length selection.

### Behavioural Baselines and Personalised Ratios

**Personalised Baselines and Relative Normalization**
- Define behavioural baseline features and list key customer-level attributes they profile.
- Explain why pairing velocity features with behavioural baselines outperforms fixed universal thresholds, and formulate normalised personalised ratio features.

### Network and Graph-Based Features

**Representing Transaction Networks as Graphs**
- Explain why organised fraud rings evade single-account velocity and behavioural features.
- Define how a transaction network is formally constructed as a graph (specifying nodes and edges) and describe the structural topology characteristic of a coordinated fraud ring.
- **Worked Example (Exposing a Fraud Ring Invisible to Velocity Features):** Three separate customer accounts are opened on three different days under what appear to be three completely unrelated individuals. Each account executes modest, unremarkable purchases that comfortably pass every individual velocity and behavioural baseline rule. However, inspecting entity metadata reveals that all three accounts share the exact same registered device fingerprint and ship their orders to the exact same physical delivery address. Explain how a graph representation surfaces this attack.

**Core Graph Metrics for Fraud Detection**
- Define degree centrality, shared attribute counts, and community detection, and explain how each contributes engineered features to fraud classifiers.

**Operational Architecture: Real-Time vs. Batch Computation**
- Explain the computational challenges of large institutional graphs and describe how production fraud systems combine real-time and batch-computed features.

**Shared Industry Defenses: Mule Accounts and MuleHunter.ai**
- Define mule accounts and explain why single-bank detection has structural blind spots against them.
- Describe RBIH's `MuleHunter.ai` initiative, its deployment milestones across Indian banks, and the key governance challenges raised by inter-bank fraud data sharing.

## 8.3 Modelling Approaches, Threshold Economics, and Real-Time Deployment

### Supervised, Unsupervised, and Semi-Supervised Paradigms

**Supervised Learning and Where Its Assumptions Break**
- State the conditions under which supervised learning excels in fraud detection and explain when its core assumption breaks down.

**Unsupervised Anomaly Detection**
- Explain the core framing of unsupervised anomaly detection and contrast it with supervised classification.
- Explain the mechanisms behind Isolation Forests and clustering-based methods, and compare their strengths and trade-offs.

**Semi-Supervised Learning and Hybrid Production Systems**
- Define semi-supervised learning and explain when it applies to emerging fraud patterns.
- Describe the hybrid production architecture combining supervised models, unsupervised anomaly layers, and human investigator feedback.

### Real-Time Scoring Architecture and Production Constraints

**Strict Latency Constraints and the Feature–Latency Trade-Off**
- State the operational latency constraints of real-time payment fraud scoring and analyze the feature–latency trade-off.
- Contrast modern precomputed online feature stores against legacy overnight batch fraud detection.

**End-to-End Real-Time Scoring Pipeline and Graded Responses**
- Trace the four stages of an end-to-end real-time fraud scoring pipeline from request arrival to decision routing.
- Explain the concept of a graded response (listing concrete step-up authentication and human verification mechanisms) and explain why dynamic ML scoring complements static security controls.

**Post-Deployment Failure Modes**
- Identify and explain the primary failure modes that can occur after a fraud model passes UAT and goes live in production.

### Cost-Sensitive Threshold Optimization and Business Governance

**Total Cost Formulation and Worked Optimization**
- Derive the total expected cost expression for a fraud classification threshold in terms of confusion-matrix counts and unit error/review costs.
- **Worked Example (Threshold Cost Optimization Under Varying Friction Costs):** A bank scores $1{,}00{,}000$ ($1\text{ lakh}$) transactions, of which $200$ are actual frauds. Three candidate decision thresholds are evaluated: Threshold A (Strict) flags $150$ transactions ($90$ real frauds); Threshold B (Balanced) flags $600$ transactions ($140$ real frauds); Threshold C (Loose) flags $2{,}500$ transactions ($175$ real frauds). Each missed fraud costs ₹$10{,}000$, and each flagged transaction costs ₹$100$ for analyst review.
  1. Compute the total cost for Thresholds A, B, and C when each wrongly flagged customer incurs a friction cost of ₹$300$, and determine which threshold is cheapest.
  2. Recompute the total cost for A, B, and C when customer churn raises the friction cost to ₹$3{,}000$ per wrongly flagged customer, and determine which threshold is now cheapest.
  3. Explain who inside a bank should decide the customer friction cost, how it varies across customer segments, and how it should be estimated empirically.

### Continuous Monitoring, Retraining, and Explainability

**Closing the Feedback Loop**
- List the metrics and signals monitored continuously after deploying a fraud model and explain why retraining cadence is much faster than in credit risk.
- Trace the closed-loop production lifecycle connecting deployment, monitoring, human investigation, retraining, and redeployment.

**Post-Hoc Explainability and Reason Codes**
- Explain the customer and regulatory need for fraud decision explanations and describe how post-hoc explainability tools (such as SHAP) resolve the tension between complex ensembles and human-readable reason codes.

## 8.4 Experiential Learning: Hunting Card Fraud Under a Review Budget

### Lab Scenario, Constraints, and Evaluation Framework

**Business Context, Constraints, Metrics, and Helpers**
- Summarize the NovaCard Bank lab scenario, dataset scope, chronological windows, review budget, latency ceiling, and prohibited input fields.
- Define the evaluation metrics used under a review budget (PR-AUC, Recall@Budget, Precision@Budget, Value Caught %, and Recall by Fraud Type).
- Explain the causal anti-leakage algorithmic design behind `add_past_window` and `add_past_distinct`.

### Structured Lab Workflow (Steps 1–9)

**Lab Investigation Tasks and Analytical Questions**
- **Step 1 (Time-Ordered Splits & Data Audit):** Load and sort `card_transactions.csv`, derive `day` and `hour`, construct chronological `TRAIN`, `VAL`, and `TEST` masks, and summarize volume, fraud incidence, and review-budget alert counts per window. Justify splitting by time rather than randomly and excluding `fraud_type` and `fraud_reported_at` from model inputs.
- **Step 2 (Raw Baseline):** Build the `RAW` feature pipeline (`log_amount`, `is_night`, `online`, one-hot `merchant_category`, `hour`, `is_foreign`) with `StandardScaler` and class-weighted `LogisticRegression`, evaluate on `VAL`, and explain why global accuracy is omitted.
- **Step 3 (Velocity & Behavioural Features):** Engineer the nine causal `VEL` features (`c1h_count`, `c1h_sum`, `c24h_count`, `c24h_sum`, `merch_1h`, `amount_ratio`, `mins_since_last`, `new_merchant`, `new_device`), verify against the causal checkpoint, refit Logistic Regression on `RAW + VEL`, and give a concrete example of a leaky feature.
- **Step 4 (Gradient Boosting vs. Logistic Regression):** Train class-weighted `HistGradientBoostingClassifier` on `RAW + VEL`, compare validation performance against prior models, compute validation `permutation_importance`, and evaluate what permutation importance can and cannot tell you as well as what you trade off by selecting gradient boosting.
- **Step 5 (Test Diagnosis & Unsupervised Layer):** Score `TEST` once with Gradient Boosting to inspect overall metrics and `recall_by_type`, train an unlabelled `IsolationForest` on `TRAIN` (`VEL` + `log_amount`), compare test performance across fraud types, and diagnose what each paradigm catches and misses.
- **Step 6 (Network Feature, Interim Rule & Feedback Loop):** Engineer `cards_per_device_24h`, analyze its distribution across Fraud Type `C`, legitimate transactions, and `TRAIN`, evaluate an interim rule across integer thresholds $k \in \{2, 3, 4, 5\}$ on `TEST`, and close the feedback loop by retraining Gradient Boosting on days $0$–$74$ (with and without the network feature) for evaluation on days $75$–$89$. Explain why earlier models could not use this feature, analyze the weaknesses of deterministic rules, and state the assumption behind the retraining step.
- **Step 7 (Real-Time Readiness):** Benchmark single-transaction mean and p99 inference latency across Logistic Regression, Gradient Boosting, and Isolation Forest, design the feature-serving architecture table (live request vs. fast online store vs. batch store), and determine whether the model itself is the real-time bottleneck.
- **Step 8 Stretch (Label Delay Simulation):** Using `fraud_reported_at`, evaluate fixed validation scores against labels matured by day $60$, day $75$, and day $90$, compute the unreported training-window fraud share at day $45$, and compare models trained on day-$45$ immature labels versus final labels. Evaluate how label delay distorts evaluation on recent data and whether immature training labels can safely be ignored in production.
- **Step 9 & Reflection (Executive Recommendation & Safeguards):** Draft a concise, jargon-free executive recommendation to the Head of Fraud Operations synthesizing model selection, budget performance, blind spots, interim rule and retraining plan, label-delay caveats, and honest limitations; articulate the operational safeguards required before automatically blocking a real customer's card.
