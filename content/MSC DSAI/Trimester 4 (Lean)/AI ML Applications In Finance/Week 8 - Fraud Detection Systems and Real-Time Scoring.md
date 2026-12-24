> [!info] Lean Exam Briefing
> **The Big Picture:** Payment fraud detection is real-time, adversarial supervised-plus-unsupervised defence operating inside a $100\text{ ms}$ checkout window—where contextual features, graph networks, and cost-sensitive thresholds beat raw model accuracy.
> **Read Time:** ~7 min | **Full Deep-Dive:** [Open Original Note](<../../Trimester 4/AI ML Applications In Finance/Week 8 - Fraud Detection Systems and Real-Time Scoring.md>)

# The Big Picture: What This Week Is Really About

Imagine you spent Week 7 building a calm, patient retail credit scorecard. You evaluate a borrower, approve a loan, and wait months to see if they default. Week 8 drops you into the exact opposite world: the same binary framing ($y = 0$ legitimate vs. $y = 1$ adverse), but now the bad guys are awake, clever, and attacking at checkout speed. Every time someone taps a card or hits "Pay Now," your bank has roughly **$1\text{–}2$ seconds** end to end to approve or decline—and your ML stack gets only about **$100\text{ milliseconds}$** of that budget.

That single shift changes everything, and it gives this week a crystal-clear four-part story arc. First, you map the **fraud battlefield**—the payment rails, the main fraud types, and the four operational headaches that break textbook ML assumptions. Next, because a single transaction row rarely looks suspicious on its own, you build **context** through velocity counters, personalised baselines, and fraud-ring graphs. Then you assemble the **production engine**: pairing supervised and unsupervised models inside a $100\text{ ms}$ scoring stack, tuning thresholds by rupee cost rather than accuracy, and keeping the model fresh as fraudsters adapt. Finally, the **NovaCard Bank lab** puts every piece through its paces on $90$ days of card-not-present transactions under a strict $1.5\%$ analyst review budget.

---

# 8.1 The Battlefield: Fraud Typologies and Why Standard ML Breaks

Before talking models, you need to know where the money actually moves. A card payment travels across a multi-party **payment rail**: **cardholder** $\rightarrow$ **merchant** $\rightarrow$ **acquirer** (the merchant's bank) $\rightarrow$ **card network** (Visa, Mastercard, RuPay) $\rightarrow$ **issuer** (the cardholder's bank). Crucially, this happens in two distinct phases:

- **Authorization (Real-Time):** Unlike software login *authorization*, payment authorization is a live financial commitment. Within $1\text{–}2$ seconds, the issuer validates the card, reserves funds or credit limit, scores fraud risk, and says yes or no.
- **Settlement (Batched):** Actual inter-bank cash transfer happens hours or a day later in clearing cycles.

Once fraud settles, the bank can only chase its money back through a **chargeback**—a formal cardholder-initiated dispute reversing payment between banks under network liability rules. That is why pre-authorization prevention is king: stop fraud *before* approval and cash never leaves the bank; catch it weeks later and you are fighting over settled losses.

## Four Flavours of Fraud (and Why One Model Won't Cut It)

Think of fraudsters like different kinds of burglars—some steal your key, some forge a brand-new ID, some rent an apartment planning to trash it, and some run a whole syndicate. Because each leaves a completely different trail in institutional logs, banks deploy **multiple specialized models** instead of one universal classifier.

| Fraud Typology | Who & What Account | Core Footprint | Primary Detection Signals |
| :--- | :--- | :--- | :--- |
| **Transaction Fraud** | External attacker using stolen credentials on an existing genuine account (**CP**, **CNP**, or **ATO**) | Abrupt jump from the customer's normal **ticket size**, location, or cadence | Personalised baselines, rich per-customer history, real-time velocity |
| **Identity Fraud (incl. Synthetic)** | External attacker opening a brand-new account using stolen or blended attributes | No internal history; months of patient **incubation** followed by sudden max-out | External cross-checks: credit bureaus, government IDs, bank-statement checks (e.g., Perfios, Novel Patterns) |
| **First-Party Fraud** | Genuine customer using their real identity with deliberate intent to defraud (**friendly fraud**, **bust-out**) | Looks like ordinary credit default on the ledger; intentional non-repayment or false disputes | Hybrid of Week 7 credit risk scorecards + behavioural fraud cues |
| **Organised Fraud Rings** | Coordinated syndicates operating across dozens or hundreds of accounts | Low per-account activity dodging single-card rules; shared infrastructure or chained transfers | Network/graph analytics (shared devices, addresses, geolocations, communities) |

A few subtle nuances show up regularly in exams:

- **Transaction fraud** spans **card-present (CP)** cloned/stolen cards, **card-not-present (CNP)** stolen card numbers used online, and **account takeover (ATO)** hijacked logins. Breached e-commerce portals dump stolen cards in bulk for parallel attacks. Risk is always *relative* to the person: a ₹$50{,}000$ charge is routine for a corporate traveller, screaming red flag for a student.
- **Synthetic identity fraud** blends a real national ID—often from a child or someone with a **thin credit file** at a **credit bureau** (CIBIL, Experian, Equifax)—with fake names, phones, and addresses. Attackers **incubate** the profile with small on-time payments to win higher **credit limits**, then max out and vanish. Indian **NBFCs** (Non-Banking Financial Companies) fight this during onboarding with automated verification platforms like **Perfios** and **Novel Patterns** to check bank transaction trails and catch forged PDFs.
- **First-party fraud** removes impersonation altogether. In **friendly fraud**, the customer buys goods and files a fake unauthorized-charge dispute for a refund; in a **bust-out**, they pay **instalments** cleanly for $1\text{–}2$ years before draining a large limit and disappearing. Spotting intent versus genuine distress requires mixing Week 7 credit scorecards with behavioural clues (like sudden cash advances or multi-lender applications).
- **Internal manipulation** (insiders tweaking ledgers or approvals) is a fifth vector, handled by internal access-control and audit-log analytics rather than external payment models.

## Four Headaches That Break Standard Supervised ML

Even though fraud models estimate $P(y = 1 \mid X)$ just like credit scorecards, four real-world realities sabotage naive textbook pipelines:

1. **Extreme Class Imbalance:** Retail default rates hover around $2\%\text{–}5\%$, whereas card fraud is usually **$<1\%$**—and in mature systems **$<0.1\%$**. Across $1{,}000{,}000$ daily swipes at $0.1\%$ fraud ($1{,}000$ frauds vs. $999{,}000$ legitimate), predicting "legitimate" every time gives **$99.9\%$ accuracy** and catches *zero* fraud. Week 6 fixes (**SMOTE**, **undersampling**, **class weighting**) are mandatory.
2. **Adversarial, Moving-Target Drift:** Normal borrowers don't reverse-engineer credit scorecards just to default. Fraudsters *actively probe* your rules and mutate overnight—splitting ₹$25{,}000+$ attacks into smaller charges across cards. That creates **adversarial concept drift**: deliberate shifts in $P(X \mid y = 1)$ over days or weeks, demanding continuous monitoring and frequent retraining.
3. **Label Uncertainty and Reporting Delay:** Credit defaults follow a neat delinquency clock (like $90+$ DPD). Fraud suffers from **label maturity lag** ($30\text{–}90$ days until billing-statement disputes and chargebacks flip a label from $y = 0$ to $y = 1$) and **unreported fraud** (tiny probes customers never notice). The result is **one-sided label noise**: real frauds masquerading as legitimate transactions, making the newest days look falsely clean.
4. **Precision–Recall Pain at Operational Scale:** At millions of swipes a day, even $99\%$ precision leaves a mountain of **false declines** (**customer insult**). Every false positive hurts twice—**operational review cost** (analysts and call centers) plus **customer friction and attrition** (complaints, losing "top-of-wallet" status, **churn**). Every false negative leaves unrecovered **fraud exposure**. Accuracy or single counts can't settle close calls like Model 1 ($100\text{ FP}, 200\text{ TP}$) vs. Model 3 ($5\text{ FP}, 100\text{ TP}$); you must minimize total rupee cost (Section 8.3).

> [!warning] EDA & Evaluation Guardrails
> Always **benchmark your dataset's fraud rate** first: suspiciously *high* rates point to pre-filtered alert logs or labelling bugs; suspiciously *low* rates hint at underreporting or immature labels. Then enforce four non-negotiables: **split by time (never randomly)**, **account for label delay**, **evaluate at operational review capacity** (top-$k$ budget), and **inspect recall by fraud type** so a $0\%$ blind spot on a new attack can't hide inside an aggregate score.

---

# 8.2 Seeing the Invisible: Context, Baselines, and Graph Networks

Once you realize a single transaction payload ("₹$2{,}000$, online, electronics") rarely confesses to fraud, the game shifts from fancy algorithms to **contextual feature engineering**. In production fraud systems, predictive lift comes primarily from three escalating layers of context.

## Layer 1: Velocity Features (Watching the Clock)

Here, **velocity** means how fast transactions, money, or distinct entities pile up right before an incoming swipe at time $t$—always measured over a strictly past rolling window $[t - w, t)$. Why? Because once an SMS alert wakes the real cardholder, the card gets frozen—so attackers sprint to drain value fast. Four velocity signals anchor most engines:

- **Transaction count** over short windows (e.g., $1\text{ h}$, $24\text{ h}$): spots sudden spending sprees.
- **Cumulative spend** over a rolling window: catches split purchases ducking under single-transaction limits.
- **Distinct merchant count** over a short window (e.g., $10\text{ min}$, $1\text{ h}$): nails **card testing**, where bots run tiny probes across unrelated merchants to find live cards from breach dumps.
- **Distinct locations/coordinates**: flags **impossible travel** (Mumbai, then London $20$ minutes later).

Choosing the window size $w$ is a classic trade-off: **short windows** (e.g., $5\text{ min}$) stop bots fast but annoy legitimate multi-stop shoppers; **long windows** (e.g., $7\text{ days}$) smooth normal bursts and catch slow drainage but react too slowly to live takeovers. So production teams compute the same stats across **multiple horizons simultaneously** ($1\text{ h}$, $24\text{ h}$, $7\text{ days}$) and let the model learn the right combination.

## Layer 2: Behavioural Baselines and Personalised Ratios

Raw counts still confuse high spenders with compromised students. So you profile each customer's own history—typical/max ticket size, usual **Merchant Category Codes (MCCs)** (four-digit industry codes), home geography, and registered devices—and divide live activity by personal expectation:

$$
\text{Amount Ratio}_{i,t} = \frac{\text{Current Transaction Amount}_{i,t}}{\text{Customer } i\text{'s Historical Rolling Average Transaction Amount}}
$$

In plain English, this puts every card on the same dimensionless ruler (defaulting to $1.0$ for brand-new cards): values near $1.0$ mean business as usual, while $5\text{–}20\times$ screams personal anomaly. The exact same idea gives **Velocity Ratio**, comparing the current-hour transaction count to that customer's typical hourly average.

## Layer 3: Network and Graph Features (Exposing Rings)

Now suppose a syndicate outsmarts Layers 1 and 2 by spreading small, completely ordinary purchases across dozens of breached or synthetic cards. Every individual card looks spotless. To catch them, you zoom out and model a **transaction network graph** $G = (V, E)$, where **nodes** $V$ are accounts, cards, **device fingerprints** (composite browser/OS/hardware signatures that survive cookie clearing), phones, IPs, geolocations, and shipping addresses, and **edges** $E$ link entities sharing an interaction or attribute (like **P2P** transfers or shared logins).

Think of the worked example in the notes: **three separate accounts** opened on three different days place modest, unremarkable orders that pass every velocity and baseline rule. Zoom out to the graph, though, and all three connect to the **exact same device fingerprint** and **exact same shipping address**—a tight little cluster ordinary strangers almost never form. Three core graph metrics expose these clusters:

1. **Degree centrality:** how many edges touch a node (e.g., one device or geolocation tied to $20$ cards).
2. **Shared-attribute counts:** distinct cards/accounts sharing a device, phone, IP, geolocation, or address inside a lookback window.
3. **Community detection:** unsupervised partitioning that flags dense colluding subgraphs whose members individually stay under the radar.

Running multi-hop community detection over millions of nodes during a live checkout would obliterate the $100\text{ ms}$ SLA. So production stacks use a **hybrid split**: a **fast real-time layer** tracks streaming velocity counters, cached baselines, and lightweight shared-attribute counts in memory, while a **periodic batch layer** runs hourly/daily global community detection and writes flags back to fast lookup tables.

> [!note] Beyond One Bank: Mule Accounts and `MuleHunter.ai`
> Syndicates dodge single-bank graphs by **layering** stolen cash across **mule accounts**—real accounts opened using rented or coaxed credentials (**PAN** and **Aadhaar**, often from rural individuals)—bouncing money across banks before cashing out. Because each bank only sees its own slice, the **Reserve Bank of India Innovation Hub (RBIH)** built **`MuleHunter.ai`**, a shared cross-bank AI defence platform. It piloted on two large public-sector banks, gained a **12 May 2026** MoU between the Cybercrime Center and RBIH, and expanded by **28 July** to **29 banks**. Sharing data across banks solves the blind spot—while introducing three real governance headaches: **data privacy**, proving marginal **detection accuracy**, and **accountability** when an innocent account gets frozen.

---

# 8.3 Catching Fraud in 100 Milliseconds: Models, Economics, and Drift

With rich features ready, the next challenge is turning them into a live decision inside **$100\text{ milliseconds}$**—and choosing *where* to draw the block line so the bank saves money instead of infuriating its best customers.

## Supervised, Unsupervised, Semi-Supervised, and Hybrid Stacks

Relying purely on historical labels leaves a fatal blind spot: if fraudsters invent a brand-new attack, a supervised classifier assumes the future looks like training data and can score it near zero. That's why mature fraud teams layer paradigms instead of betting on one.

| Paradigm | Needs Labels? | How It Works | Superpower | Catch |
| :--- | :--- | :--- | :--- | :--- |
| **Supervised** (LogReg, GBDTs) | Yes, lots | Learns decision boundaries from confirmed fraud vs. legit history | High precision & recall on known, recurring patterns | Blind to brand-new **zero-day** tactics |
| **Unsupervised** (Isolation Forests, clustering) | None | Models normal density; flags sharp outliers (shorter random-split paths in Isolation Forests) | Catches unseen attacks immediately | Higher false positives (weddings, rare foreign trips look weird) |
| **Semi-Supervised** | Few + big unlabelled pool | Combines sparse confirmed cases with unlabelled data structure | Bridges the gap right as a new attack starts | More algorithmic & operational complexity |
| **Hybrid Production Stack** | History + live analyst feedback | Runs **supervised + unsupervised in parallel**, linked by a human investigation bridge | Best of both worlds: sharp on known fraud, alert to novel tactics | Needs analyst capacity and disciplined feedback loops |

## The 100 ms Real-Time Scoring Pipeline

Legacy overnight batch jobs only told you about stolen money *after* it settled. Modern synchronous authorization runs four sequential stages inside roughly **$100\text{ ms}$** using precomputed baselines and in-memory **online feature stores**:

```mermaid
flowchart LR
    A["1. Authorization Payload"] --> B["2. Online Feature Store (Baselines & Velocity)"]
    B --> C["3. Model Scoring (Score s in 0..1)"]
    C --> D["Low (s < low): Auto-Approve"]
    C --> E["Medium (low..high): Step-Up Auth"]
    C --> F["High (s >= high): Auto-Decline & Alert"]
```

Notice the **graded response** using two policy thresholds, $\tau_{\text{low}} < \tau_{\text{high}}$. You don't have to swing a sledgehammer at every mildly suspicious purchase! Medium-risk transactions trigger **step-up authentication**—SMS/email **OTPs** (e.g., **3-D Secure / 3DS**), CAPTCHAs, **card-grid verification** (alphabet-indexed two-digit grids on Indian cards), WhatsApp prompts, or **outbound verification calls** pushed onto an agent's screen. That gives **defence-in-depth** beyond static controls like CVV or SMS OTPs (which can still be stolen via leaked images or **social engineering**).

Passing **User Acceptance Testing (UAT)** doesn't mean you're safe. Four post-deployment failure modes routinely bite live systems: **scalability bottlenecks** (payday or holiday bursts), **latency degradation** (feature bloat pushing tail times past $100\text{ ms}$), **data/concept drift** (e.g., Diwali spend spikes or new attacks), and **false-positive fallout** (tiny FPR bumps flooding call centers and driving churn).

## Cost-Sensitive Thresholding (Rupees, Not Accuracy)

When you pick a single decision cutoff $\tau$ across $N$ transactions with $P$ true frauds, flagging $F = TP + FP$ transactions hits the bank with three additive bills:

$$
\text{Total Cost}(\tau) = FN \cdot C_{FN} + (TP + FP) \cdot C_{\text{rev}} + FP \cdot C_{FP}
$$

In plain English, total cost is **(missed fraud losses)** $+$ **(review cost paid on *every* flagged alert, right or wrong)** $+$ **(customer friction/churn cost on false declines)**. Raising $\tau$ trims review bills and friction but lets more fraud slip through; lowering $\tau$ catches more fraud but buries analysts and annoys shoppers.

Look how dramatically business context flips the "best" threshold in the worked **₹$10{,}000$ missed-fraud / ₹$100$ review-cost** example ($1\text{ lakh}$ transactions, $200$ real frauds):

| Threshold | Flagged | $TP$ | $FN$ | $FP$ | Total Cost ($C_{FP} =$ ₹$300$) | Total Cost ($C_{FP} =$ ₹$3{,}000$) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **A (Strict)** | $150$ | $90$ | $110$ | $60$ | ₹$11{,}33{,}000$ | **₹$12{,}95{,}000$** (winner) |
| **B (Balanced)** | $600$ | $140$ | $60$ | $460$ | **₹$7{,}98{,}000$** (winner) | ₹$20{,}40{,}000$ |
| **C (Loose)** | $2{,}500$ | $175$ | $25$ | $2{,}325$ | ₹$11{,}97{,}500$ | ₹$74{,}75{,}000$ |

Threshold C boasts the highest recall ($87.5\%$) yet finishes dead last *both* times because of $2{,}325$ false declines. At moderate friction (₹$300$), **Balanced (B)** wins; when high-value customers churn (₹$3{,}000$ friction), **Strict (A)** immediately takes the crown. And crucially, who picks $C_{FP}$? **Not** regulators and **not** data scientists acting alone—it is a **business/management risk-appetite decision**, differentiated by segment profitability and estimated empirically from post-decline **complaints**, **attrition**, and lost **Customer Lifetime Value (CLV)**. Data science supplies the simulation curves; leadership picks the operating point.

## Closing the Loop and Explaining the "Why"

Because attackers adapt quickly, fraud systems live on a fast loop—**Deploy $\rightarrow$ Monitor $\rightarrow$ Investigate $\rightarrow$ Retrain $\rightarrow$ Redeploy**—monitoring rolling precision/recall (overall and by typology), feature drift, and emerging chargebacks, with retraining running up to **weekly** using fast analyst dispositions alongside slower dispute labels. And because top performers are usually non-linear tree ensembles (Gradient Boosted Decision Trees), teams attach **SHAP** to produce plain-English transaction **reason codes** (e.g., unfamiliar foreign country + elevated $1$-hour velocity) for fast investigator **adjudication** and customer/regulatory explanations.

---

# 8.4 Lab Walkthrough: NovaCard Bank Under a 1.5% Review Budget

The experiential lab (`Week8_ELC_Starter.ipynb`) brings Sections 8.1–8.3 to life on $90$ days of synthetic online CNP transactions at **NovaCard Bank** (`card_transactions.csv`, $\approx 118{,}000$ rows). Five strict rules mirror real banking ops: chronological splits (Train days $0\text{–}44$, Val $45\text{–}59$, Test **once** on $60\text{–}89$), strictly causal past-only features, a hard **$1.5\%$ daily analyst review budget**, a $\approx 100\text{ ms}$ latency SLA, and dropping prohibited post-investigation fields (`fraud_type` and `fraud_reported_at`, keeping `fraud_type` strictly for post-hoc slicing).

Instead of accuracy, the lab grades models at fixed queue capacity using **PR-AUC**, **Recall@Budget** (fraction of true frauds captured inside top-$k$), **Precision@Budget** (hit rate inside that top-$k$ queue), **Value Caught (%)** (share of fraudulent rupee exposure captured), and **Recall by Fraud Type** (`A`, `B`, `C`). Anti-leakage helper functions (`add_past_window` and `add_past_distinct`) sort rows per key and slice strictly before row `i`, letting `add_past_distinct` safely include the incoming transaction's own merchant/device because that field *is* known at checkout.

## How the 9 Steps Unfold (Key Takeaways)

- **Steps 1–2 (Audit & Raw Baseline):** Time-ordered splits keep attack bursts from leaking across folds. A class-weighted Logistic Regression on stateless raw fields (`log_amount`, `hour`, `is_night`, `online`, `is_foreign`, `merchant_category`) sets the floor—omitting accuracy because approving everything at $\sim 1\%$ prevalence looks $\sim 99\%$ accurate.
- **Step 3 (Causal Velocity & Baselines):** Adding nine past-only `VEL` features—`1 h`/`24 h` counts and sums, `merch_1h`, `amount_ratio` (vs. $30$-day mean, capped at $50$), `mins_since_last`, `new_merchant`, and `new_device`—sharply lifts capture metrics. Checkpoint `T0004114` nails a textbook card-testing burst: $6$ prior swipes in $1$ hour (`c1h_count = 6`, `c1h_sum = 1048.48`), $7$ distinct merchants (`merch_1h = 7`), at just **$1\%$** of normal ticket size (`amount_ratio = 0.01`).
- **Step 4 (GBDT vs. LogReg):** `HistGradientBoostingClassifier` captures non-linear interactions (like `amount_ratio` $\times$ `new_device` $\times$ `is_night`), creating the need for SHAP reason codes. `permutation_importance` checks which features hurt PR-AUC when scrambled—remember it signals sensitivity, not causality, and understates correlated twins like `c1h_count` and `merch_1h`.
- **Steps 5–6 (The Type `C` Blind Spot & Network Fix):** Opening `TEST` once exposes a classic surprise: overall metrics drop because a **novel fraud type (`C`)** emerges after day $44$. Neither the supervised model nor an unlabelled `IsolationForest` reliably catches coordinated multi-card rings whose single-card stats look normal! The lab introduces causal **`cards_per_device_24h`**, sweeps a quick **interim rule** ($\ge k$ for $k \in \{2,3,4,5\}$) to stop the bleeding immediately (noting rigid rules are brittle and easily gamed by rotating devices), and then **retrains** on matured labels through day $74$ to close the feedback loop on days $75\text{–}89$.
- **Step 7 (Latency Reality Check):** Benchmarking single-row inference (mean and **p99** latency) proves model math takes well under a few milliseconds. At $1\text{M}$ daily transactions, a slow $1\%$ tail breaches SLAs for $10{,}000$ checkouts a day—confirming that **distributed stateful online feature stores**, not model inference, are the real bottleneck:

| Feature Group | Where It Lives at Checkout Time | Why |
| :--- | :--- | :--- |
| **Raw fields** (`log_amount`, `hour`, `is_foreign`, etc.) | Inside the live request payload | Available immediately; sub-millisecond stateless transforms |
| **Short-horizon velocity & streaming network** (`c1h_*`, `c24h_*`, `merch_1h`, `mins_since_last`, `cards_per_device_24h`) | Fast in-memory online store (streaming updates) | Needs seconds-old freshness without scanning raw DBs |
| **Long-horizon baselines & history sets** ($30$-day mean, seen merchants/devices, deep graphs) | Periodic batch / cached store (hourly or daily) | Evolves slowly; too costly to recompute live |

- **Step 8 (Stretch: Label Delay):** Simulating observed labels known by day $d$,
  $$
  \tilde{y}^{(d)}_i = \mathbb{I}\!\left(\text{is\_fraud}_i = 1 \;\land\; \text{report\_day}_i \le d\right)
  $$
  simply marks a fraud as "known" only once it has been reported by day $d$. Testing `VAL` against premature snapshots (days $60$, $75$, $90$) makes **Precision@Budget and PR-AUC look artificially worse**, because the model's genuine catches on unreported fraud get wrongly counted as false positives—and immature training labels sneak disguised frauds into recent negatives.
- **Step 9 (Executive Memo & Safeguards):** Before switching on automated declines, recommend the hybrid GBDT + unsupervised layer inside the $1.5\%$ budget, state the Type `C` caveat, interim rule, and label-delay warning clearly, and require **shadow-mode testing** (silent live scoring), graded step-up auth, executive sign-off on $C_{FP}$, human override/appeal flows, SHAP reason codes, and deterministic fallback rules if the feature store degrades.

*(And looking ahead: after cross-sectional classification across credit in Week 7 and real-time fraud in Week 8, **Week 9** shifts to Time Series Forecasting, Volatility Modelling / GARCH, and Backtesting.)*

---

# Exam Cheat Sheet: Key Points to Write

## Key Terms & Plain-English Meanings

| Term / Acronym | Plain-English Meaning |
| :--- | :--- |
| **Authorization vs. Settlement** | Real-time yes/no commitment ($1\text{–}2\text{ s}$) vs. batched inter-bank cash transfer hours/day later |
| **Chargeback** | Formal cardholder dispute reversing settled payment between banks under network liability rules |
| **CP / CNP / ATO** | Card-Present (physical card), Card-Not-Present (online details), Account Takeover (hijacked login) |
| **Synthetic Identity & Incubation** | Blending a real ID (often thin-file) with fake details, then building credit patiently before maxing out |
| **First-Party / Bust-Out / Friendly Fraud** | Real customer intentionally defrauding: building credit to abandon debt (bust-out) or false dispute for refund (friendly) |
| **Adversarial Concept Drift** | Attackers intentionally mutating $P(X \mid y = 1)$ to dodge deployed rules/models |
| **Label Maturity Lag** | $30\text{–}90$ day delay before disputes flip true frauds from $y = 0$ to $y = 1$ (causes one-sided label noise) |
| **False Decline (Customer Insult)** | Legitimate transaction wrongly blocked—triggers review costs, lost top-of-wallet status, and churn |
| **Card Testing** | Automated tiny probes across many distinct merchants to see which breached cards still work |
| **Device Fingerprint** | Composite browser/OS/hardware signature that persists even after clearing cookies |
| **Mule Account & Layering** | Rented/coaxed real account (PAN/Aadhaar) used to bounce stolen funds across banks; defended via **`MuleHunter.ai`** (RBIH) |
| **Step-Up Authentication (3DS / Card Grid)** | Extra verification (OTP, 3-D Secure, two-digit grid, outbound call) for medium-risk scores |
| **PR-AUC / Recall@Budget / Value Caught %** | Ranking quality and fraud/rupee capture strictly inside a fixed top-$k$ daily analyst review queue |
| **CLV (Customer Lifetime Value)** | Net present value of a customer's future revenue—anchors business estimation of friction cost $C_{FP}$ |
| **Shadow Mode** | Running a new model silently on live traffic to check latency and false declines before blocking real payments |

## If Asked in the Exam

1. **"Why can't we just reuse a credit scorecard / standard ML pipeline for fraud?"**
   - Hit the four breaks: extreme imbalance ($<1\%$ / $<0.1\%$), adversarial concept drift, $30\text{–}90$ day label maturity lag (one-sided noise), and massive absolute false-decline volume at scale. Contrast credit's long horizon and fixed $90+$ DPD clock with fraud's $100\text{ ms}$ pre-authorization window.
2. **"Compare fraud typologies and design the right detection features for each."**
   - Contrast transaction (baselines + velocity), synthetic/identity (external bureau/ID/bank-statement checks like Perfios/Novel Patterns), first-party (credit scorecard + behavioural blend), and fraud rings/mules (graph features: degree centrality, shared attributes, community detection, plus cross-bank sharing like `MuleHunter.ai` and its privacy/accuracy/accountability trade-offs).
3. **"Why do fraud systems combine supervised and unsupervised models—and how do they run in $100\text{ ms}$?"**
   - Supervised nails known patterns but misses zero-days; unsupervised (e.g., Isolation Forests) spots novel outliers at higher FP rates; hybrid runs both in parallel with analyst feedback feeding weekly retraining. Sketch the 4-stage pipeline, hybrid real-time/batch feature store, and graded $\tau_{\text{low}}/\tau_{\text{high}}$ routing with step-up auth + SHAP reason codes.
4. **"How should a bank pick its fraud threshold $\tau$?"**
   - Quote $\text{Total Cost}(\tau) = FN \cdot C_{FN} + (TP + FP) \cdot C_{\text{rev}} + FP \cdot C_{FP}$. Explain why highest recall can still lose (threshold C example), why raising $C_{FP}$ from ₹$300$ to ₹$3{,}000$ shifts optimum from Balanced (B) to Strict (A), and why setting $C_{FP}$ is a **management risk-appetite decision** tied to segment CLV—not a DS or regulatory formula.
5. **"How do you evaluate a fraud model honestly in production (and in the NovaCard lab)?"**
   - Chronological splits, strictly causal past-only features (no `fraud_type` / `fraud_reported_at`, no future rows), capacity-aware metrics (`Recall@Budget`, `Precision@Budget`, `Value Caught %`), slicing recall by fraud type (to catch emerging blind spots like Type `C`), checking p99 latency and online feature-store bottlenecks, and warning dashboards about immature-label distortion.

## Common Traps to Avoid

- **Reporting global accuracy (or ignoring capacity):** At $0.1\%$ fraud, "approve all" gets $99.9\%$ accuracy and $0\%$ recall; even strong ROC-AUC ignores a fixed daily analyst review cap.
- **Random train/test splits or non-causal features:** Random splits leak contemporaneous attack bursts; including the current transaction's amount in `c1h_sum` or using a $90$-day global mean poisons validation with lookahead leakage.
- **Treating recent precision dips or "clean" days as ground truth:** Immature dispute labels make recent windows look artificially fraud-free while punishing genuine catches of unreported fraud as false positives.
- **Assuming model math is the latency bottleneck:** Single-row inference is tiny; **stateful online feature stores** and tail **p99** bursts break the $100\text{ ms}$ SLA.
