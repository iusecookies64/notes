> [!info] Beginner-Friendly Lean Notes
> **What This Week Answers:** When someone taps a credit card or clicks "Pay," how does a bank's AI catch smart, fast-adapting criminals in under **100 milliseconds**—without wrongly blocking honest shoppers or drowning fraud analysts in false alarms?
> **Read Time:** ~10 min | **Full Detailed Notes:** [Open Original Note](<../../Trimester 4/AI ML Applications In Finance/Week 8 - Fraud Detection Systems and Real-Time Scoring.md>)
> *(Currency key: **₹** = Indian Rupees; 1 lakh = 100,000; 1 crore = 100 lakh = 10 million.)*

# The Big Picture: Credit Scorecards vs. Real-Time Cyber-Defense

Week 7 built calm, long-horizon credit scorecards for borrowers who want to repay. **Week 8 steps into a real-time cat-and-mouse battle: payment fraud detection.** Even though both predict a binary outcome ($y = 0$ safe vs. $y = 1$ bad), fraud is completely different—smart attackers actively probe your defenses, change tactics in days, and strike during a $1\text{–}2$ second checkout where your AI gets **under $100\text{ milliseconds}$** to act!

We cover the full defense stack: **how card rails work, 4 fraud types & why fraud is uniquely hard** (`8.1`) → **velocity, personalised baselines & fraud-ring graphs** (`8.2`) → **hybrid models, sub-$100\text{ ms}$ pipelines & 3-part cost math** (`8.3`) → **NovaCard Bank's review-budget fraud lab** (`8.4`).

```mermaid
flowchart LR
    C["Cardholder"] --> M["Merchant"] --> A["Acquirer (Merchant Bank)"] --> N["Card Network (Visa/RuPay)"] --> I["Issuer (Cardholder Bank: <100 ms Fraud AI)"]
```

---

# 8.1 Card Rails, Fraud Typologies & Why Fraud Is So Hard

## Authorization vs. Settlement (Why Speed Saves Cash!)

Every card payment runs in two very different phases across the **payment rail**:
1. **Authorization ($1\text{–}2$ seconds, live):** The **issuer** (cardholder's bank) checks the card, reserves funds/limit, and scores fraud risk *before* saying Yes or No. Stopping fraud here keeps cash safely inside the bank!
2. **Settlement (hours or a day later, batched):** Actual bank-to-bank cash transfer. Once fraud settles, getting money back requires a slow **chargeback** (formal customer dispute reversing payment under card-network liability rules), leaving the bank chasing already-gone cash!

## Major Fraud Typologies (Why One Model Never Fits All)

Because each scam leaves a totally different footprint, banks run **multiple specialized models** (real-time swipes, new-account onboarding, first-party abuse, and batch graph engines):

| Fraud Type | Who Does It & How | Signature Clue | Main Defenses |
| :--- | :--- | :--- | :--- |
| **1. Transaction Fraud** | Outsider hijacks a real customer's existing account: **CP** (stolen physical card), **CNP** (stolen online card details), or **ATO** (Account Takeover login hijack) | Sudden spike vs. *that user's* normal **ticket size** (single purchase value)—e.g., ₹1L or ₹70k/₹80k/₹55k bursts on a ₹5k–₹10k card! *(₹50k is normal for an executive, crazy for a student!)* | Personalised baselines + real-time velocity features |
| **2. Identity & Synthetic Identity Fraud** | Outsider opens a *brand-new* account using a stolen ID or **synthetic identity** (real national ID—often a child or **thin-file** person nobody monitors—mixed with fake name/address) | Zero genuine internal history; attackers **incubate** the fake profile for months with tiny on-time payments to earn higher **credit limits**, then max out and vanish! | Cross-check credit bureaus, government IDs & bank-statement verifiers (**Perfios**, **Novel Patterns** used by Indian NBFCs to spot forged PDFs) |
| **3. First-Party Fraud** | Real customer using their *own* real ID intentionally: **friendly fraud** (fake "unauthorized" chargeback for free goods) or **bust-out** (paying clean **instalments** for 1–2 yrs, then taking a big loan and vanishing) | Looks identical to genuine financial hardship default on accounting ledgers! | Hybrid blend of credit scorecards (Week 7) + behavioral fraud clues (sudden cash advances, multi-lender bursts) |
| **4. Organised Fraud Rings** *(+ Internal Fraud)* | Coordinated syndicates spreading tiny, normal-looking charges across dozens/hundreds of cards *(Internal rogue staff need access/audit logs)* | Every single card stays quietly below individual alert rules—but accounts share devices, addresses, or chained money trails! | **Network & graph analytics** (Section 8.2) |

## Four Reasons Fraud Is Much Harder Than Credit Risk

1. **Extreme Class Imbalance:** Credit defaults sit around $2\%$–$5\%$, whereas fraud is **$<1\%$** (often **$<0.1\%$**). Across $1{,}000{,}000$ daily swipes at $0.1\%$ fraud ($1{,}000$ frauds), predicting "legitimate" everywhere hits **$99.9\%$ accuracy** and catches **$0\%$ of fraud**!
2. **Adversarial Concept Drift (Moving Target):** Normal borrowers don't reverse-engineer credit scorecards to default. Fraudsters *actively* probe rules (e.g., splitting ₹25,000+ attacks into smaller charges across cards), intentionally mutating $P(X \mid y = 1)$ in days or weeks!
3. **Label Uncertainty & Reporting Delay:** Instead of a neat $90+$ DPD clock, unblocked fraud often surfaces **$30\text{–}90$ days later** via monthly billing disputes and chargebacks—and tiny probes go unreported forever. This causes **one-sided label noise** (real frauds sitting as $y = 0$), making the newest days look falsely clean!
4. **False-Decline Pain at Scale:** At $1\text{M}$ daily swipes, even $99\%$ precision triggers heaps of **false declines** (**customer insult**), creating **(a) analyst/call-center review costs** and **(b) customer friction & churn** (losing "top-of-wallet" card preference).

> [!warning] Benchmark Your Fraud Rate & Follow 4 Evaluation Guardrails!
> Always check your dataset's fraud rate *first*: **suspiciously high** means biased sampling (e.g., pre-filtered alert logs) or a label bug; **suspiciously low** signals underreporting or immature recent labels!
> 1. **Split by time, NEVER at random:** Random splits scatter the same attack burst across train and test (huge leakage!).
> 2. **Account for label delay:** Recent immature labels mislabel caught-but-unreported frauds as "false positives," making recent precision look artificially bad!
> 3. **Grade at fixed daily review capacity:** Fixed investigator headcount caps daily alerts (**top-$k$**), so prioritize **Precision@Budget** and **Recall@Budget** over accuracy or ROC-AUC.
> 4. **Slice Recall by Fraud Type:** High overall recall can hide **$0\%$ recall** on a brand-new attack!

---

# 8.2 Fraud Feature Engineering: Velocity, Baselines & Graphs

A single swipe (`₹4,500`, `11:15 PM`, `Online`) rarely screams "fraud." Predictive power comes from **three layers of context**:

## 1. Velocity Features (Strictly Past Sliding Windows $[t - w, t)$)

Stolen cards get frozen fast once SMS alerts ping the victim—so criminals sprint! **Velocity features** count how fast activity piles up *strictly before* timestamp $t$:
1. **Transaction Count** ($1\text{ h}$, $24\text{ h}$): catches rapid spending sprees.
2. **Cumulative Spend** over a rolling window: catches attacks split below single-swipe rules.
3. **Distinct Merchant Count** ($10\text{ min}$, $1\text{ h}$): catches automated **card testing** (tiny ₹10–₹50 probes across random shops to find live cards from data-breach dumps!).
4. **Distinct Geographic Locations / GPS** over a short window: catches **impossible travel** (Mumbai then London $20$ minutes later!).

**Multi-Horizon Trick:** Short windows ($5\text{ min}$) react fast to bursts but trigger false alarms during normal mall trips; long windows ($7\text{ days}$) stay calm and spot slow drains but react too late. Production systems therefore compute **multiple windows simultaneously** ($1\text{ h}$, $24\text{ h}$, $7\text{ d}$) so the model learns patterns per attack!

## 2. Personalised Behavioural Baselines & Ratios

Profile each card's own normal ticket size, **MCCs** (Merchant Category Codes—4-digit merchant industry tags), home city, and devices, then divide live activity by *that card's* history (defaulting to `1.0` for brand-new cards):

$$
\text{Velocity Ratio}_{i,t} = \frac{\text{Current-Hour Tx Count}_{i,t}}{\text{Customer } i\text{'s Typical Hourly Average}}, \qquad \text{Amount Ratio}_{i,t} = \frac{\text{Current Amount}_{i,t}}{\text{Customer } i\text{'s Rolling Average Amount}}
$$

Values near $1.0$ look routine; spikes of $5\text{–}20\times$ put students and executives on one unified anomaly scale!

## 3. Network & Graph Features (Catching Fraud Rings & Mules)

Represent transactions as a **graph $G = (V, E)$** where **nodes ($V$)** are cards, accounts, **device fingerprints** (hardware/OS/browser signatures that survive cookie deletion), phones, IPs, and addresses, and **edges ($E$)** link shared attributes or **P2P** transfers.
- *Fraud-Ring Example:* Three "unrelated" accounts opened on 3 different days make small, boring purchases that easily pass every single-card velocity and baseline check—yet all three share the exact same **device fingerprint** and **delivery address**! In the graph, they collapse into one tight, suspicious cluster!

**Three Core Graph Metrics:** **(1) Degree Centrality** (edges per node—e.g., 1 device tied to $20$ cards), **(2) Shared Attribute Counts** (distinct cards on one device/IP/address in a lookback window), and **(3) Community Detection** (finding hidden colluding clusters).
- **Hybrid Real-Time + Batch Serving:** Global multi-hop community detection over millions of nodes is way too slow for a $100\text{ ms}$ swipe! Banks compute **lightweight shared-attribute counts** in real-time memory, while running **heavy community detection hourly/daily in batch** and caching risk flags for fast lookup!

> [!note] Cross-Bank Mule Accounts & RBIH's `MuleHunter.ai`
> Syndicates dodge single-bank graphs by **layering** stolen cash across **mule accounts**—real bank accounts opened using rented or coaxed rural **PAN** and **Aadhaar** IDs—bouncing funds across multiple banks before cashing out. Because each bank only sees its own slice, the **RBI Innovation Hub (RBIH)** launched **`MuleHunter.ai`** (piloted on $2$ public sector banks $\to$ **12 May 2026** MoU with the Cybercrime Center $\to$ **28 July** expanded to **$29$ banks**!). Sharing cross-bank intelligence requires balancing three governance pillars: **data privacy**, proving **marginal accuracy**, and **accountability** for wrongful account freezes.

---

# 8.3 Hybrid Models, Sub-100 ms Pipelines & Cost Economics

## Four Learning Paradigms (Why Mature Banks Run a Hybrid Stack)

| Paradigm | Labels Needed | How It Works | Superpower & Catch |
| :--- | :--- | :--- | :--- |
| **Supervised** *(LR, Gradient Boosting)* | Lots of confirmed fraud labels | Learns boundaries separating known fraud from legit swipes | Sharp precision/recall on *known* tactics—**blind to zero-day attacks!** |
| **Unsupervised** *(Isolation Forest, Clustering)* | **None!** | Learns normal behavior (**Isolation Forests** isolate weird points in *fewer* random splits / shorter paths; clustering flags points far from dense normal centers) | Catches brand-new tactics immediately—*but* high false alarms on rare legit events (foreign trips, wedding jewelry)! |
| **Semi-Supervised** | Tiny set of labels + huge unlabelled stream | Blends early confirmed cases with unlabelled structure | Bridges early onset of a new attack; more complex to run. |
| **Hybrid Stack (Gold Standard!)** | Historical labels + live analyst feedback | Runs **Supervised + Unsupervised in parallel**, with human investigator decisions feeding **weekly retraining**! | Combines high precision on known fraud with fast discovery of new attacks! |

## The Sub-100 ms Real-Time Pipeline & Graded Responses

Inside a $1\text{–}2$ second checkout, fraud scoring gets **$\approx 100\text{ milliseconds}$**—impossible for legacy **overnight batch jobs** (which only spot already-settled losses!) or slow database scans. Production systems use fast in-memory **online feature stores** across 4 millisecond stages:
1. **Ingestion:** Live payload arrives (amount, time, MCC, channel, card ID, device ID).
2. **Feature Retrieval:** Instant lookup of streaming velocity counters, cached baselines, and graph flags.
3. **Model Scoring:** Output fraud score $s \in [0, 1]$ (paired with **SHAP reason codes** so investigators see exact triggers like foreign city + 1h velocity burst!).
4. **Graded Routing ($\tau_{\text{low}} < \tau_{\text{high}}$):**
   - **Low ($s < \tau_{\text{low}}$):** Seamless auto-approve.
   - **Medium ($\tau_{\text{low}} \le s < \tau_{\text{high}}$):** **Step-up verification**—SMS/email **OTP** (**3-D Secure / 3DS**), CAPTCHA, Indian **card-grid**, WhatsApp prompt, or an auto-triggered outbound verification call!
   - **High ($s \ge \tau_{\text{high}}$):** Auto-decline & alert customer/ops.

*(Defense-in-depth: Static tools like CVV or OTPs fail against leaked card photos or **social engineering** [tricking victims into sharing OTPs]—real-time behavioral ML still catches them!)*

**Four Post-UAT Production Traps:** Passing **UAT** (User Acceptance Testing) won't stop (1) **Scalability bursts** (payday/festival sales), (2) **Latency creep** ($> 100\text{ ms}$), (3) **Data/Concept drift** (Diwali spending or adaptive criminals $\to$ run continuous loop `Deploy → Monitor → Investigate → Retrain → Redeploy` up to **weekly**!), and (4) **False-positive queue meltdowns**.

## Three-Part Threshold Cost Math (and Who Picks Friction Cost!)

Across $N$ swipes with $P$ true frauds, flagging $F = TP + FP$ alerts incurs **three additive costs**:

$$
\text{Total Cost}(\tau) = \underbrace{FN \cdot C_{FN}}_{\text{Missed Fraud}} + \underbrace{(TP + FP) \cdot C_{\text{rev}}}_{\text{Analyst Review}} + \underbrace{FP \cdot C_{FP}}_{\text{Customer Friction}}
$$

*Worked Showdown ($1\text{ lakh}$ swipes, $200$ real frauds; $C_{FN} = ₹10,000$ missed fraud, $C_{\text{rev}} = ₹100$ review per alert):*

| Threshold | Flagged | $TP$ | $FN$ | $FP$ | Missed Fraud + Review | Total Cost ($C_{FP} = ₹300$) | Total Cost ($C_{FP} = ₹3,000$, VIP Churn!) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **A (Strict)** | $150$ | $90$ | $110$ | $60$ | $₹11.00\text{L} + ₹0.15\text{L}$ | $₹11,33,000$ | **$₹12,95,000$ (WINNER!)** |
| **B (Balanced)** | $600$ | $140$ | $60$ | $460$ | $₹6.00\text{L} + ₹0.60\text{L}$ | **$₹7,98,000$ (WINNER!)** | $₹20,40,000$ |
| **C (Loose)** | $2,500$ | $175$ | $25$ | $2,325$ | $₹2.50\text{L} + ₹2.50\text{L}$ | $₹11,97,500$ | $₹74,75,000$ |

**Key Lesson:** Threshold C catches the most fraud ($87.5\%$ recall!) yet is **always the most expensive** because $2,325$ false declines destroy economics! When friction rises from ₹300 (normal segment) to ₹3,000 (high-value clients who churn), the optimal setting flips from **B** to **A**!
- **Who sets $C_{FP}$?** **Business leadership / risk management** (NOT regulators or data scientists alone!)—estimated from post-decline **complaints**, **attrition rates**, and lost **CLV (Customer Lifetime Value)**, using data-science cost tables!

---

# 8.4 Week 8 Lab: NovaCard Fraud Under a 1.5% Budget (`card_transactions.csv`)

**Scenario:** **NovaCard Bank** scores $90$ days of synthetic online CNP swipes ($\approx 118{,}000$ rows) under **5 production constraints**: (1) Chronological splits (`TRAIN` days $0\text{–}44$, `VAL` $45\text{–}59$, `TEST` $60\text{–}89$ touched **once**!), (2) Strictly causal past-only features (`add_past_window` sums strictly over `[lo, hi)`, excluding current/future rows; `add_past_distinct` safely includes current merchant/device known at time $t$), (3) Fixed **$1.5\%$ daily review budget** (top-$k$ alerts), (4) $\approx 100\text{ ms}$ latency SLA, and (5) **Never feed post-investigation columns** (`fraud_type`, `fraud_reported_at`).

**Budget-Aligned Metrics:** **PR-AUC** (random baseline $\approx 0.01$), **Recall@Budget** (share of frauds caught in top-$k$), **Precision@Budget** (hit rate inside queue), **Value Caught (%)** (share of fraudulent *rupees* caught in top-$k$), and **Recall by Fraud Type** (`A`, `B`, `C`).

## Key Takeaways Across the 9 Lab Steps

- **Steps 1–3 (Raw Baseline $\to$ 9 Causal `VEL` Features):** Stateless Logistic Regression on raw fields (`log_amount`, `is_night`, `online`, `is_foreign`, `merchant_category`, `hour`) gives the baseline. Adding 9 causal `VEL` features (`c1h/c24h` count & sum, `merch_1h`, `amount_ratio` [30-day average, capped at $50$], `mins_since_last`, `new_merchant`, `new_device`) drives massive lift! *(Checkpoint **`T0004114`**: `c1h_count=6`, `c1h_sum=1048.48`, `merch_1h=7`, `amount_ratio=0.01` = textbook multi-merchant card testing at $1\%$ of normal ticket size!)*
- **Step 4 (Gradient Boosting vs. LR):** `HistGradientBoostingClassifier` outperforms LR by capturing non-linear combos (`amount_ratio × new_device × is_night`), needing SHAP for transparency. *(Caution: `permutation_importance` measures PR-AUC drop when shuffled—not causality—and understates correlated twins like `c1h_count` and `merch_1h`!)*
- **Step 5 (The Plot Twist — Unseen Type `C`!):** On `TEST` (days $60\text{–}89$), overall metrics drop sharply because a brand-new coordinated multi-card ring (**Type `C`**) appears *after* day $44$! Neither single-card Gradient Boosting nor unlabelled `IsolationForest` catches it because every single card looks completely normal on its own!
- **Step 6 (Network Feature, Interim Rule & Retraining):** Adding causal **`cards_per_device_24h`** exposes Type `C` immediately! Deploy a quick **interim rule** ($\text{cards\_per\_device\_24h} \ge k$) for immediate containment while labels mature (warning: rigid integer rules are brittle and easily gamed by rotating devices every $k - 1$ cards!), then **retrain** through day $74$ with the network feature to close the feedback loop.
- **Step 7 (Latency Benchmark — Where Bottlenecks Actually Live):** Benchmarking single-row mean and **99th-percentile (p99)** latency *(at $1\text{M}$ swipes/day, a slow $1\%$ tail fails SLAs for $10{,}000$ shoppers/day!)* proves model inference takes **under a few milliseconds**! The *real* bottleneck is the **3-tier feature-serving stack**: **(1) Live payload** (`log_amount`, `is_foreign`) $\to$ **(2) In-memory streaming store** (`c1h/c24h`, `merch_1h`, `cards_per_device_24h`) $\to$ **(3) Cached periodic batch store** (30-day baselines, seen-device sets, deep community graphs).
- **Step 8 (Label Delay Simulation):** Filtering labels by $\tilde{y}^{(d)}_i = \mathbb{I}(\text{is\_fraud}_i = 1 \land \text{report\_day}_i \le d)$ shows immature recent labels depress measured Precision@Budget and PR-AUC (unfairly scoring caught unreported frauds as $FP$!) and poison recent training windows with hidden frauds.
- **Step 9 (Pre-Deployment Safeguards):** Executive memo + **shadow-mode testing** (scoring live traffic silently), graded step-up before hard declines, executive sign-off on $C_{FP}$, customer appeal workflows, SHAP reason codes, and deterministic fallback rules if the feature store slows down!

---

# Quick Exam Cheat Sheet

## Plain-English Word List

| Term | Simple Meaning |
| :--- | :--- |
| **Authorization vs. Settlement** | Live $1\text{–}2\text{ s}$ approval + fraud check (stops cash leaving!) vs. batched next-day bank transfer. |
| **Chargeback** | Formal cardholder dispute reversing a settled payment after fraud slipped through. |
| **Ticket Size / MCC** | Rupee value of one swipe / 4-digit Merchant Category Code tagging store industry. |
| **CP / CNP / ATO** | Card-Present (physical), Card-Not-Present (online), Account Takeover (hijacked login). |
| **Synthetic Identity & Incubation** | Real ID + fake info patiently building clean credit for months before maxing out and vanishing. |
| **First-Party Fraud (Friendly / Bust-Out)** | Real customer cheating with their own ID via fake disputes or planned loan abandonment. |
| **Adversarial Concept Drift** | Smart criminals actively probing rules and mutating fraud patterns over days/weeks. |
| **One-Sided Label Noise & Label Delay** | Unreported or 30–90-day delayed chargebacks sitting falsely as $y = 0$ in recent data. |
| **False Decline (Customer Insult)** | Wrongly blocking an honest shopper—causes call-center cost, friction, and CLV churn. |
| **Velocity & Card Testing** | Rolling past swipe/spend/merchant/GPS counts catching rapid bursts or tiny multi-store probes. |
| **Device Fingerprint & MuleHunter.ai** | Persistent device ID linking fraud rings / RBIH's 29-bank shared AI catching cross-bank mule accounts. |
| **Isolation Forest** | Unsupervised detector isolating anomalies via *fewer* random splits (shorter tree paths). |
| **Step-Up Authentication (3DS / OTP)** | Extra verification challenge for medium-risk swipes before resorting to hard decline. |
| **Recall@Budget / Precision@Budget / p99** | Fraud capture & hit rate inside fixed top-$k$ analyst queue / 99th-percentile tail latency SLA. |

## How to Answer Typical Subjective Exam Questions

1. **"Compare the four major fraud typologies and explain why banks never rely on one universal fraud model."** — Contrast **Transaction Fraud** (CP/CNP/ATO: sudden jump vs. personal baseline), **Identity/Synthetic Fraud** (no internal baseline, incubation $\to$ bureaus + Perfios/Novel Patterns), **First-Party Fraud** (friendly/bust-out looks like default $\to$ blend credit + fraud signals), and **Organised Fraud Rings** (calm per-card activity $\to$ graph analytics + `MuleHunter.ai`). Each leaves a totally different data signature!
2. **"Why is fraud detection harder than credit risk modelling, and what four evaluation guardrails are required?"** — Detail the 4 hurdles: **extreme imbalance** ($<0.1\%$–$1\%$), **adversarial concept drift**, **30–90 day label delay / one-sided noise**, and **massive false-decline friction** at scale. State the 4 guardrails: chronological splits (never random!), adjusting for label delay, grading at **fixed review capacity** (Precision@Budget, Recall@Budget, Value Caught %), and slicing **Recall by Fraud Type** (e.g., NovaCard's unseen Type `C`).
3. **"Explain the three families of fraud features (velocity, personalised baselines, graphs) and how they are served under 100 ms."** — Define multi-horizon causal velocity ($[t-w, t)$: counts, spend, distinct merchants for card testing, GPS for impossible travel), personalised ratios (`amount_ratio`, `velocity_ratio`), and graphs (`cards_per_device_24h`, degree centrality, community detection). Map the **3-tier serving stack**: live payload $\to$ in-memory streaming counters $\to$ cached periodic batch baselines/communities (explaining why feature stores—not model math—are the real p99 latency bottleneck!).
4. **"Why do mature fraud platforms run a Hybrid (Supervised + Unsupervised) stack with graded responses and weekly retraining?"** — Contrast Supervised (high precision on known tactics, blind to zero-day attacks) vs. Unsupervised (**Isolation Forest**/clustering catches novel tactics, high false alarms on rare legit events) $\to$ run both in parallel with analyst feedback feeding **weekly retraining** (`Deploy → Monitor → Investigate → Retrain → Redeploy`) and SHAP reason codes. Describe **graded routing** ($\tau_{\text{low}}, \tau_{\text{high}}$: Approve / Step-Up 3DS-OTP-Call / Auto-Decline) + defense-in-depth against social engineering.
5. **"Write the 3-part fraud threshold cost formula and explain how customer friction shifts the optimal cutoff."** — State $\text{Total Cost}(\tau) = FN\cdot C_{FN} + (TP+FP)\cdot C_{\text{rev}} + FP\cdot C_{FP}$. Cite the $1\text{ lakh}$-swipe example: Loose Threshold C ($87.5\%$ recall) is costliest due to $2,325$ false declines; Balanced **B** wins at $C_{FP} = ₹300$ (₹7.98L), while Strict **A** wins when VIP churn raises $C_{FP} = ₹3,000$ (₹12.95L). Conclude that **business leadership** sets $C_{FP}$ via complaints, attrition, and lost **CLV**.
