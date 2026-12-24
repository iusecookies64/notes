> [!info] Lean Exam Briefing
> **The Big Picture:** Clicking "Buy" on a brokerage app only starts the story—behind the scenes, capital markets run an intricate machinery of exchanges, depositories, custodians, and reconcilers to move ownership, manage risk across diverse instruments, and police millions of daily trades with AI under strict regulatory oversight.
> **Read Time:** ~7 min | **Full Deep-Dive:** [Open Original Note](<../../Trimester 4/AI ML Applications In Finance/Week 3 - Capital Markets, Settlement, Custody, and Reconciliation.md>)

# The Big Picture: What This Week Is Really About

Think about the last time someone bought a stock on a phone app. The screen flashes "Order Executed" in milliseconds, so it feels instant—like tapping a card at a coffee shop. In reality, that click only created a *promise*. Moving actual legal ownership of shares, transferring cash between banks, safekeeping those assets for years, handling dividends and shareholder votes, and double-checking that nobody's ledger drifted out of sync takes a small army of institutions.

That hidden plumbing is **capital markets**, the financial vertical where governments and corporations raise long-term money and investors trade transferable claims called **securities** (like equities and bonds). Week 3 builds directly on Week 2's cloud, data-pipeline, and distributed-ledger foundation and walks you through the entire stack in four connected chapters.

First (**3.1**), we follow a trade *after* execution through **asset servicing**: settlement, custody, and reconciliation. Then (**3.2**), we step upstream to see *where* trades happen (primary vs. secondary markets, market makers, circuit breakers) and *what* gets traded (stocks, bonds, hybrids, derivatives, credit spreads). Next (**3.3**), we layer **AI and ML** across back-, middle-, and front-office operations—from catching reconciliation breaks and spoofing to running private RAG and multi-agent architectures under strict governance. Finally (**3.4**), we translate those ideas into a transparent, **rule-based Python reconciliation pipeline** that detects and ranks broken trades before you ever touch supervised ML.

---

# 3.1 Settlement, Custody, and Reconciliation in Asset Servicing

Once an exchange matches a buyer and seller, the job isn't done—it's barely begun. Everything that happens after the match falls under **asset servicing**: verifying balances, transferring legal title, moving cash, safekeeping holdings, managing ongoing payouts, and keeping independent ledgers aligned.

```mermaid
flowchart LR
    A["Trade Execution (Exchange Match)"] --> B["Trade Settlement (T+1 / T+0 Transfer)"]
    B --> C["Custody & Servicing (Safekeeping, Taxes, Voting)"]
    C --> D["Reconciliation (Ledger Match & Break Queue)"]
```

## Trade Execution vs. Trade Settlement

Confusing execution with finality hides **counterparty risk**—the chance that the **counterparty** (the entity on the other side of your trade, or a central clearinghouse standing in the middle) fails to deliver the promised shares or cash when it's time to pay up.

- **Trade execution** *creates* the binding legal contract when a buy order and sell order match on a trading venue.
- **Trade settlement** *discharges* that contract by actually moving shares from seller to buyer and cash from buyer to seller.

Settlement timing is written relative to trade date $T$ in **business days** (skipping weekends and market holidays). Under **$T+1$**, a Friday trade settles on Monday. Markets generally use three conventions: **spot settlement** (standard short cycle like $T+1$ or $T+2$ at prevailing market price, typical for cash equities), **forward settlement** (price locked today, actual swap 30 or 90 days later, common in FX and commodities), and **rolling settlement** (each day's trades settle independently at a fixed offset so obligations don't pile up in a multi-day batch).

## Indian Market Mechanics, Delivery vs. Intraday, and the Push to $T+0$

In India, trades match on electronic **stock exchanges**—mainly **NSE** and **BSE**—through licensed **brokers** who check funds/shares and connect to **clearing systems** that net obligations and guarantee settlement. Paper certificates are history thanks to **dematerialization**: shares live as electronic entries inside a **Demat account**, maintained by two central **depositories**, **CDSL** and **NSDL**.

Here's a neat invariant examiners love: **secondary trading never creates or destroys shares**. If a company has $N$ outstanding shares, trading only shuffles them among seven participant groups—**promoters/management**, **FIIs** (foreign institutional investors), **DIIs** (domestic institutional investors), **mutual funds**, **PMS** (customized portfolios managed inside a client's Demat account), **AIFs** (private pools for high-net-worth/sophisticated investors), and **retail investors**. Sum the net share changes across every Demat account at day's end and you always get zero.

Equity trades also split by intent, and this introduces three finance terms that mean something *very* different from their ML/CS namesakes:
- **Margin:** Not an SVM geometric margin—it's upfront cash or collateral posted with a broker to borrow the rest of a trade. Posting ₹10,000 to control ₹1,00,000 of stock is a $10\%$ margin and $10\times$ **leverage**, magnifying gains *and* losses symmetrically ($\pm 5\%$ on the stock becomes $\pm 50\%$ on your margin).
- **Position:** Your net open holding or commitment (e.g., $+100$ shares long, $-100$ short).
- **Notional exposure:** The full face value of the asset driving profit and loss (the full ₹1,00,000, not just the ₹10,000 deposit).

With **delivery (cash) trading**, you pay $100\%$ upfront and receive the shares in your Demat account. With **intraday trading**, you open and close the trade within the same session using broker-supplied leverage ($5\times$ or $10\times$). Since you don't have enough cash for delivery, you must **square off** (place an equal and opposite trade leaving only cash P&L to settle) before market close—otherwise the broker forces an automatic square-off so an unfunded obligation never enters settlement.

> [!note] Takeaway from the Worked Examples (SBI Delivery & Pledged Collateral)
> The first example traces how a ₹1,00,000 cash buyer and a 100-share seller cancel out exactly ($-100 + 100 = 0$) at CDSL while a ₹10,000 intraday trader with $10\times$ margin carries ₹1,00,000 of notional risk (₹100 P&L per ₹1 move) requiring a same-day square-off. The second example shows why **real-time depository locks** matter: if a borrower pledges ₹20,00,000 of stock as collateral and the depository fails to lock it, they could sell the shares, pocket the cash, and default—leaving the lender with zero recovery.

Over time, India compressed settlement from $T+3$ to $T+2$, hit **full $T+1$ in January 2023**, launched an **optional $T+0$ beta in March 2024** under **SEBI** (India's capital markets regulator) for 25 stocks, and expanded further from **2025 onward**. Same-day $T+0$ leaves zero room for sloppy checks—systems must synchronize in real time to verify **unencumbered shares** (preventing **short-delivery**, where a seller fails to deliver promised shares), **lock buyer cash**, and protect **pledged shares** held as **collateral** against **default**.

Because stock collateral moves in price, lenders cap loan sizes using **Loan-to-Value (LTV)** and a safety cushion called a **haircut**:

$$
\text{LTV} = \frac{\text{Loan Amount}}{\text{Market Value of Collateral}}, \qquad \text{Haircut} = 1 - \text{LTV}
$$

In plain English, **LTV** is the fraction of your collateral's value you can borrow, and the **haircut** is the safety buffer left over to absorb price drops. A higher LTV (smaller haircut) leaves less cushion, raising lender loss risk and pushing up the interest rate charged.

## Custody, Proxy Voting, and Global Reach

Once shares settle into your account, **custody** takes over: specialized banks or custodians safekeep assets and run ongoing administration. Crucially, *custody is not ownership*. Under **legal asset segregation**, client assets stay off the custodian's own balance sheet, so even if the custodian goes bankrupt, its creditors cannot touch client holdings.

Beyond safekeeping, custodians handle four recurring jobs:
1. **Corporate actions:** Issuer events like **stock splits** (splitting 100 shares at ₹1,000 into 200 at ₹500—same total value, finer granularity), **M&A**, and **rights issues** (discounted pro-rata share offers to prevent dilution).
2. **Income collection:** Discretionary **dividends** on stocks and contractual **coupon (interest) payments** on bonds.
3. **Tax processing and reporting:** Statutory **tax withholding**, treaty-based **tax reclaims** for over-withheld foreign taxes, and regulatory statements.
4. **Proxy voting at scale:** At **AGMs** and special votes, custodians notify beneficial owners, collect *conflicting* instructions across different funds holding the same stock (say, Pension Fund A votes "For" while Mutual Fund B votes "Against"), and split/submit ballots accurately before statutory deadlines.

When investments cross borders, **global custody** takes the stage. Instead of connecting directly to every foreign depository, a global custodian works through **local sub-custodians** in each market. Every extra handoff invites friction across four dimensions: **differing settlement cycles** ($T+1$ vs. $T+2$), **non-overlapping holidays and time zones** (a Mumbai holiday can freeze INR cash legs while London and New York stay open), **divergent regulations**, and **local tax/withholding rules**. Fees reflect this network complexity plus services like **FX conversion**.

## Operational Risks, Regulation, and Reconciliation

All those controls guard against three distinct hazards, overseen in India by **RBI** (banking, payments, monetary policy) and **SEBI** (exchanges, brokers, depositories, custodians). Violations bring heavy fines or market debarment.

| Risk Category | What Goes Wrong | Typical Trigger | Primary Control |
| :--- | :--- | :--- | :--- |
| **Settlement Risk** | Cash or shares aren't delivered inside $T+1$/$T+2$. | Counterparty default, insufficient funds/shares, unlocked collateral. | Real-time balance/pledge locks, clearing guardrails, failure-prediction models. |
| **Operational Risk** | Processing or record-keeping errors despite good faith. | Manual re-keying, partial-fill glitches, mismatched cutoffs. | Straight-through processing (STP), automated reconciliation, root-cause logs. |
| **Custody Risk** | Loss, theft, or mishandling while safekept. | **Asset commingling** (mixing client and firm assets), missed corporate actions or votes. | Legal asset segregation, independent reconciliation, regulatory audits. |

To catch errors before they snowball, firms run **reconciliation**: comparing their internal **book** (official trading ledger) against external counterparty and custodian statements across settlement, custody, and accounting. Any mismatch is a **reconciliation break**, and they come in three flavors:

| Break Type | What Mismatches | Typical Severity | Usual Cause |
| :--- | :--- | :--- | :--- |
| **Timing Break** | Same quantity and value, different dates. | **Low** (often self-resolving). | Different batch cutoff schedules (e.g., 17:00 vs. 18:00). |
| **Quantity / Value Break** | Both systems see the trade, but share count or cash differs. | **Medium–High**. | Partial-fill booking bugs, mis-keyed numbers, fee/price mismatch. |
| **Missing Trade Break** | Present in one ledger, completely absent in the other. | **Highest**. | Unrecorded, untransmitted, or unauthorized trade. |

Once you reach millions of daily tickets, checking exceptions one by one collapses. **Anomaly detection** steps in to rank outliers for human analysts (never auto-editing ledgers), unlocking **Straight-Through Processing (STP)**—trades flowing cleanly from execution to settlement with zero manual touchpoints:

$$
\text{STP Rate} = \frac{\text{Transactions Settled Without Manual Intervention}}{\text{Total Transactions}} \times 100\%
$$

In plain English, STP Rate is the percentage of trades that sail through automatically without a human having to fix them. Every flagged break then moves through a four-stage loop: **log and categorize $\to$ prioritize $\to$ investigate root cause $\to$ resolve and document** (so teams fix upstream bugs permanently instead of patching symptoms).

---

# 3.2 Capital Markets Structure and Financial Instruments

Now that we know how trades settle and stay safe, step back upstream: *where* do those trades originate, how do markets stay fluid minute by minute, and *what* are people actually buying?

## Primary vs. Secondary Markets

The clearest way to split capital markets is by asking one question: *is the issuing company actually in the room?*

| Dimension | Primary Market | Secondary Market |
| :--- | :--- | :--- |
| **Transaction** | First-time issuance of brand-new securities (e.g., **IPO**). | Trading already-issued securities. |
| **Counterparties** | Issuer (firm/government) $\leftrightarrow$ Initial investors. | Investor $\leftrightarrow$ Investor (issuer isn't involved). |
| **Capital Flow** | Fresh cash goes onto the issuer's **balance sheet**. | Cash swaps between investors; no new issuer capital. |
| **Economic Role** | **Capital formation** (funding growth or debt payoff). | **Liquidity** and continuous **price discovery**. |
| **Cadence & Data** | Episodic / infrequent. | Continuous (e.g., Mon–Fri, ~09:00–15:15/15:30 IST); powers most ML time-series data. |

Take an **IPO**: a private bank valued on its **loan books** and **receivables** offers shares within a declared **price band** (say, ₹480–₹500) to discover demand and raise growth capital. Those investors only feel confident writing that check because a liquid **secondary market** (NSE, BSE, NASDAQ) lets them exit later quickly near quoted value (**liquidity**) while continuously folding news and earnings into live prices (**price discovery**).

## Market Microstructure Safeguards: Market Makers and Circuit Breakers

Continuous trading doesn't just happen by magic—two buyers and sellers rarely arrive at the exact same millisecond. That's where **market microstructure** steps in.

A **market maker** continuously quotes two prices: a **bid** ($P_{\text{bid}}$, highest price it'll *buy* at) and a slightly higher **ask** ($P_{\text{ask}}$, lowest price it'll *sell* at). The gap between them is the **bid-ask spread** (distinct from statistical spread):

$$
\text{Spread} = P_{\text{ask}} - P_{\text{bid}} > 0
$$

In plain English, the spread is the immediate cost of demanding instant liquidity—narrow in calm, busy stocks, wide when markets turn choppy. It compensates the market maker for **inventory risk** (buying stock right before bad news tanks its price). Today, market making is mostly **algorithmic**, and regulators (including in India) enforce quoting duties so registered market makers don't vanish during stress.

When prices still swing wildly—from genuine news, software glitches, or runaway algos—**circuit breakers** automatically pause trading for cooling-off halts. Indian exchanges (NSE/BSE) run tiered percentage halts at both the **individual stock level** and the **market index level** (like Nifty 50 and Sensex) to stop self-reinforcing flash crashes.

## Capital Market Instruments: Risk, Seniority, and Payoffs

Think of securities as sitting along a spectrum of legal claim, cash-flow predictability, and payoff shape.

| Instrument | Legal Nature | Claim Priority in Liquidation | Return & Payoff Profile | Standout Feature |
| :--- | :--- | :--- | :--- | :--- |
| **Common Equity** | Fractional ownership (`Assets − Liabilities`). | Lowest (**residual / subordinate**). | Capital gains + discretionary dividends; **uncapped upside**, higher risk. | Carries corporate **voting rights**. |
| **Debt (Bonds / Debentures)** | Contractual loan to issuer. | **Senior** (paid first). | Fixed **coupons** + **principal (face value)** at **maturity**; capped, lower risk. | *Debenture* = Indian term for long-term corporate debt. |
| **Preference Shares** | Hybrid ownership (no fixed maturity). | Middle (behind debt, ahead of common). | Fixed dividend rate; bounded return, intermediate risk. | Treated closer to **equity** in accounting/regulation. |
| **Convertible Bonds** | Hybrid debt with equity option. | Senior until converted to equity. | Fixed coupons + option to convert into shares; debt floor + equity upside. | Bridges pure debt and pure equity. |
| **Derivatives** | Contract tied to an **underlying asset**. | Contractual / clearing obligation. | Magnified, often **non-linear** payoff (from leverage / option kinks). | Used for **hedging** risk or **speculation**. |

Two derivatives dominate the discussion: **futures** *obligate* both sides to transact at a fixed price on a future date, while **options** give the buyer the *right without obligation* to transact at a **strike price** in exchange for an upfront premium (capping buyer loss at the premium).

> [!warning] Exam Nuance: Preference Shares Are Not Debt
> Even though preference shares pay a fixed dividend, most jurisdictions classify them closer to **equity**—they lack a fixed maturity date, and skipping a dividend doesn't automatically trigger insolvency. Always judge instruments jointly by seniority, cash flows, maturity, and regulatory treatment.

## Credit Ratings and Credit Spreads

For bonds, you don't chase massive upside—you evaluate default risk via the bond's **yield** (effective annualized return implied by price and scheduled payments). Independent agencies stamp borrowers with standardized **credit ratings** (AAA down to D), splitting debt into **investment grade** (low default risk, lower borrowing cost) and **below investment grade / high-yield / "junk"** (elevated default risk, higher cost).

Bond markets price that risk relative to a near-risk-free **sovereign bond** of the same maturity using the **credit spread**:

$$
\text{Credit Spread} = y_{\text{issuer}} - y_{\text{benchmark}}
$$

In plain English, it's the extra yield investors demand for trusting a riskier borrower instead of the government. A $2.5\%$ gap is quoted as **250 basis points (bps)**, where $1\text{ bps} = 0.01\%$—removing any confusion between percentage points and relative percentages. Retail and commercial **credit risk modeling** simply generalizes this exact default-probability question from corporate bonds to individual loan portfolios.

---

# 3.3 AI and ML Disruption in Asset Servicing and Capital Markets Operations

Inside a capital markets firm, people sit in three tiers: the **front office** (revenue-generating traders, algo execution, sales), the **middle office** (risk, compliance, market surveillance), and the **back office** (post-trade settlement, custody, reconciliation). At millisecond speeds and millions of daily tickets, manual queues simply don't scale—which opens the door to AI/ML, though always inside tight regulatory guardrails.

## AI/ML in the Back Office: Human Augmentation, Not Autopilot

Post-trade AI/ML tackles three practical headaches:
1. **Anomaly detection for reconciliation breaks** (scoring incoming exceptions against historical timing, quantity, and value baselines).
2. **Predictive settlement-failure modeling** (spotting at-risk trades *before* $T+1$/$T+2$ deadlines so teams fix missing confirmations, funding gaps, or unpledged shortfalls preemptively).
3. **NLP for trade documentation** (extracting structured fields from messy confirmation emails and scanned PDFs).

Crucially, production reconciliation AI is **human augmentation**, not autonomous replacement. It slashes manual scanning and brings real-time monitoring, *but* it faces three stubborn limits: trading off **false positives** (alert fatigue from benign lags) against **false negatives** (missed monetary/regulatory hits), **data drift** as volumes shift and cycles compress ($T+1 \to T+0$), and **legal accountability** (humans still investigate root causes and approve ledger edits).

> [!note] Takeaway from the Worked Example (10,000 vs. 9,500 Shares)
> A 500-share mismatch triggers a high-priority **quantity break** because it's far outside normal timing noise. An analyst investigates and finds a **partial fill**: only 9,500 shares executed, and the internal engine failed to update from ordered to filled quantity. The analyst amends the internal book and logs the upstream bug so it gets fixed at the source.

## Front- and Middle-Office AI & Market Surveillance

In the front and middle office, AI powers **algorithmic trading** (like slicing giant parent orders into smaller child orders to limit market impact), **real-time risk management** (continuous intraday exposure tracking instead of end-of-day snapshots), and **market surveillance** over live **order books** and trade tapes.

> [!warning] Speed Amplifies Bugs as Fast as Value
> At millisecond latencies, a flawed assumption, software bug, or feedback loop doesn't stay small—it can rack up huge losses or destabilize prices before a human blinks. That's why hard pre-trade risk limits and exchange circuit breakers are non-negotiable.

Middle-office surveillance proves that one core idea—pattern-based anomaly detection—generalizes brilliantly once paired with domain features. Models watch **top of the book** moves (best active bid/ask) and trades around **material non-public information** to flag four illegal **market abuse** typologies:

| Abuse Typology | What They're Doing | Statistical Signature Models Flag |
| :--- | :--- | :--- |
| **Spoofing** | Posting big fake orders to nudge price, then cancelling before execution. | Sky-high **order-to-cancellation ratios**; rapid add/cancel bursts near top of book. |
| **Wash Trading** | Coordinated self-trading across linked accounts to fake volume. | Circular trade loops and offsetting fills with zero net ownership change. |
| **Insider Trading** | Trading on material non-public info ahead of announcements. | Unusual volume/directional spikes right before news with no public catalyst. |
| **Pump-and-Dump** | Buying early, hyping via media/tips, dumping into retail buyers. | Clustered buying paired with promo spikes, followed by concentrated selling. |

In India, **SEBI** mandates automated surveillance at both exchanges and brokers across **three data modalities**: (1) **market microstructure signals** (volumes, open interest, algo flags, broker audit trails), (2) **metadata and geolocation** (latitude/longitude geotags spotting coordinated pockets—e.g., synchronized spikes from Gujarat and Delhi), and (3) **external unstructured/social signals** (NLP sentiment over X, Instagram, Telegram, SMS, and news wires to catch hype early before crashes spill into pledged collateral and credit). Models only raise alerts; compliance officers and regulators make legal determinations.

## Enterprise AI Architectures in Banking: Privacy, RAG, and Agents

Banking secrecy changes how you deploy modern AI. Classical ML models (typically trained on 70–80% of warehouse history) sit behind internal **APIs**. Adding **LLMs**, **RAG**, and **Agentic AI** adds three strict rules:
- **On-ecosystem hosting:** You cannot send **PII** or confidential ledgers to public LLM APIs—models must live inside private cloud or on-prem perimeters.
- **RAG over internal data:** Since base LLMs can't see proprietary books, banks index internal records in **in-house vector databases**. Prompts are tokenized, embedded, matched via **cosine similarity**, and grounded in retrieved context.
- **Multi-agent orchestration + legacy access:** Specialized agents (reconciliation, live monitoring, news scanning) collaborate end-to-end, connecting to legacy Java databases safely via **Model Context Protocol (MCP) servers** instead of risky rewrites.

## Model Governance, Explainability, and the Recurring Course Pattern

Under regulatory scrutiny, **model governance** assigns clear accountability, monitoring, change approvals, and escalation paths, while **explainability (interpretability)** means explaining *why* a model flagged or acted in plain terms auditors and regulators accept. SEBI even requires **algorithmic strategy registration** and auditable logs so malfunctions can be reconstructed forensically.

Across the entire course, every vertical repeats one simple chain:

$$
\text{Domain \& Tech Context} \;\longrightarrow\; \text{Operational Disruption} \;\longrightarrow\; \text{Core AI/ML Technique}
$$

The same compact toolkit—**anomaly detection, predictive modeling, classification, and NLP**—recurs everywhere, always balanced against the trade-off between raw accuracy and explainability.

---

# 3.4 Experiential Learning: Detecting and Prioritizing Reconciliation Breaks

Section 3.4 puts everything into action via `Week3_ELC_Starter.ipynb`, where you play an **Operations Analyst (Asset Servicing)** reconciling two synthetic two-month CSV extracts (`internal_trades.csv` with 1,760 rows vs. `custodian_trades.csv` with 1,751 rows, assuming $T+2$ settlement and `value = quantity × price`). Because formal supervised ML waits until Module 6, the lab deliberately builds a **deterministic, rule-based matching and scoring pipeline**—nailing domain logic, data hygiene, and explainability first.

```mermaid
flowchart LR
    A["1. Deduplicate Independently"] --> B["2. Full Outer Join (on trade_id)"]
    B --> C["3. Classify Breaks (4 Categories)"]
    C --> D["4. Composite Priority Score (Top 15)"]
    D --> E["5. Limitations & Backtest Plan"]
```

## The Five-Step Pipeline (Conceptual Takeaways)

1. **Clean each file independently first.** Both CSVs contain exact duplicate rows (upstream export/replay artifacts, *not* true cross-ledger breaks). Always check that duplicate `trade_id`s don't hold conflicting values, then drop duplicates separately—merging *before* deduplicating creates a Cartesian explosion that wrecks counts and STP metrics.
2. **Match with a full outer join.** Use an **outer join** on `trade_id` with a merge indicator. An inner join silently drops `left_only` and `right_only` rows—erasing your *highest-severity* missing-trade breaks! *(Reality check: exact `trade_id` joins break in production when custodians use their own IDs, formatting differs, or one internal **block trade** splits into multiple partial fills. Real systems add composite/fuzzy matching on security, counterparty, date, quantity, and price.)*
3. **Classify deterministically.** Tag each row into one of four buckets: **Missing Trade** (absent from custodian or internal), **Quantity/Value Break** (using a small floating-point tolerance like `atol=1e-2` so rounding cents don't cause fake breaks), **Timing Break**, or **Clean Match**. Checking `value_counts()` acts as a quick STP sanity check—clean matches should dominate.
4. **Rank breaks with an explainable composite score.** Combine three dimensions—**monetary value at risk** ($V_{\text{risk}}$, log-scaled and min-max normalized to $\widetilde{V}_{\text{risk}} \in [0, 1]$ so mega-trades don't crush mid-sized exceptions), **relative discrepancy magnitude** ($\delta_{\text{rel}} \in [0, 1]$, equal to $1.0$ for missing trades, proportional diff for qty/value, or normalized date lag $|\Delta t|$ for timing), and **break-type severity weight** ($w_{\text{type}}$, e.g., $1.0$ missing, $0.85$ qty/value, $0.25$ timing):

$$
\text{PriorityScore} = w_{\text{type}} \times \left(\alpha \cdot \widetilde{V}_{\text{risk}} + (1 - \alpha) \cdot \delta_{\text{rel}}\right), \qquad \alpha \in (0, 1)
$$

In plain English, the score takes a weighted blend of *how big the rupee risk is* and *how large the mismatch is relative to the ticket*, then multiplies by how nasty that break type is. Sliding $\alpha$ toward $1$ favors absolute rupees; sliding toward $0$ favors proportional errors. Sort descending to surface the **top 15 exceptions**, each with a concise justification.
5. **Write an honest limitations note (100–150 words).** Every rule-based ranker has blind spots:
   - **False negatives:** Heavy rupee weighting buries frequent tiny mismatches—like systemic fee bugs or **"salami-slicing" fraud** (skimming tiny sums like ₹50 per trade across hundreds of tickets). Skipping `security_id` or `counterparty` checks also misses metadata mismatches, and mismatched `trade_id`s split one trade into two fake missing trades.
   - **False positives:** Huge institutional tickets with harmless 1-day cutoff lags, corporate actions, partial settlements, or holiday gaps still bubble to the top and burn analyst time.
   - **Before production:** **Backtest** on historical resolved breaks, run $\alpha$/weight sensitivity checks, log analyst feedback, and monitor drift.

**Lab deliverables:** Completed notebook, the **top 15 prioritized exceptions** with one-line justifications, and the **100–150 word limitations note**. *(Next up in Week 4: combining individual securities into portfolios for investment management, and pooling risk in insurance.)*

---

# Exam Cheat Sheet: Key Points to Write

## Key Terms & Plain-English Meanings

| Term | Plain-English Exam Definition |
| :--- | :--- |
| **Execution vs. Settlement** | Execution creates the binding contract on the exchange; settlement discharges it by transferring shares and cash ($T+1$/$T+0$). |
| **Demat / CDSL / NSDL** | Electronic share accounts (dematerialization) maintained by India's central depositories to preserve share conservation. |
| **Margin / Leverage / Notional** | Upfront collateral posted with a broker, the multiplier it unlocks, and the full asset face value driving P&L. |
| **LTV & Haircut** | Loan-to-Value (loan $\div$ collateral value) and the protective discount buffer ($1 - \text{LTV}$). |
| **Legal Asset Segregation** | Keeping client securities off the custodian's balance sheet so creditors can't seize them in insolvency (opposite of **commingling**). |
| **STP Rate** | Percentage of trades completing execution-to-settlement automatically with zero manual fixes. |
| **Bid-Ask Spread** | $P_{\text{ask}} - P_{\text{bid}}$; immediate liquidity cost compensating market makers for inventory risk. |
| **Credit Spread & bps** | Yield gap above a matching sovereign benchmark; $1\text{ bps} = 0.01\%$. |
| **Spoofing / Wash / Insider / Pump-and-Dump** | Fake cancelable orders / self-trading for fake volume / trading on non-public material info / hype-then-dump manipulation. |
| **RAG / Cosine Similarity / MCP** | Grounding private LLMs in vector-DB records via embedding similarity; MCP safely exposes legacy DBs to agents. |
| **Salami-Slicing Fraud** | High-frequency, tiny-value siphoning across many trades that dollar-weighted rankings miss. |

## If Asked in the Exam

1. **Trace a trade end-to-end and explain India's move to $T+0$:** Contrast execution vs. settlement, walk through Demat/CDSL/NSDL share conservation, distinguish delivery vs. intraday square-off, list the $T+3 \to T+1$ (Jan 2023) $\to T+0$ beta (Mar 2024) milestones, and tie in real-time unencumbered-share checks, cash locks, pledge locks, and LTV/haircut risk.
2. **Compare capital market instruments and market tiers:** Contrast primary (IPO, capital formation) vs. secondary (liquidity, price discovery, market makers, circuit breakers). Compare equity, debt, preference shares (noting the equity-like regulatory nuance!), convertible bonds, and derivatives (futures vs. options; hedging vs. speculation). Add credit ratings and spreads in bps.
3. **Explain custody, risks, and reconciliation breaks:** Separate ownership from custody via legal asset segregation; name the four servicing functions (corporate actions, income, tax withholding/reclaims, proxy voting at scale); list global custody's four cross-border frictions; build the risk table (settlement/operational/custody) and break table (timing/qty-value/missing) linked to STP and anomaly detection.
4. **Discuss AI/ML disruption, surveillance, and governance:** Split front/middle/back office roles; cite back-office tasks (anomaly detection, settlement-failure prediction, NLP) with human-augmentation limits; detail all four abuse typologies and SEBI's three surveillance modalities (microstructure, geotags, social media NLP); mention private hosting (PII), RAG, MCP, model governance, explainability, and algo registration.
5. **Walk through the Week 3 reconciliation Python pipeline:** Justify deterministic rules before ML; cover independent deduplication (avoiding Cartesian blowup), **full outer join** (preserving missing trades), `atol=1e-2` classification, composite `PriorityScore` ($\log$-scaled $V_{\text{risk}}$, $\delta_{\text{rel}}$, $w_{\text{type}}$, $\alpha$), plus false negatives (salami-slicing), false positives, and backtesting.

## Common Traps to Avoid

- **Inner-joining reconciliation files:** Never use an inner join—it silently deletes missing-trade breaks, the *highest-severity* exception class. Always use a **full outer join** after **independent deduplication**.
- **Calling preference shares "debt":** Despite fixed dividends, preference shares have no fixed maturity and missed dividends don't trigger insolvency—most regulators classify them closer to **equity**.
- **Mixing up ML vs. finance jargon:** In finance, **margin** is collateral posted for leverage (not an SVM hyperplane margin), **spread** is a gap between two prices/yields (not variance), and **short** means selling an asset you don't own.
- **Treating AI as an autonomous judge:** Neither reconciliation anomaly detectors nor market surveillance models edit ledgers or declare guilt on their own—they prioritize queues for accountable human analysts, compliance officers, and regulators.
