> [!info] Beginner-Friendly Lean Notes
> **What This Week Answers:** When you tap "Buy" on a stock app, what massive backstage machine actually moves shares and cash safely, what are the main financial instruments traded in **capital markets**, and how does AI spot mismatched trades and market cheating?
> **Read Time:** ~10 min | **Full Detailed Notes:** [Open Original Note](<../../Trimester 4/AI ML Applications In Finance/Week 3 - Capital Markets, Settlement, Custody, and Reconciliation.md>)
> *(Currency key: **₹** = Indian Rupees; 1 lakh = 100,000; 1 crore = 100 lakh = 10 million.)*

# The Big Picture: The Invisible Relay Behind One "Buy" Click

Clicking "Buy" on a stock trading app feels instant—like ordering food. In reality, you just kicked off a tightly choreographed institutional relay across exchanges, brokers, clearinghouses, banks, and share vaults inside **capital markets** (the financial arena where companies and governments raise long-term money and investors buy and sell tradable claims called **securities**, such as stocks and bonds).

Week 3 breaks this world into four clear pieces: what happens *after* a trade matches—**settlement, custody, and reconciliation** (`3.1`) → how **primary vs. secondary markets** and core instruments (**stocks, bonds, hybrids, derivatives**) actually work (`3.2`) → how **AI/ML, multi-modal surveillance, RAG, and Agents** automate operations under strict governance (`3.3`) → and a **hands-on Python lab** scoring mismatched trades so human analysts fix the riskiest bugs first (`3.4`).

```mermaid
flowchart LR
    A["1. Trade Execution (Exchange Matches Buyer & Seller)"] --> B["2. Settlement (Cash & Shares Swap via CDSL/NSDL)"]
    B --> C["3. Custody (Safekeeping, Dividends, Taxes, Voting)"]
    C --> D["4. Reconciliation (Catching Ledger Mismatches / Breaks)"]
```

---

# 3.1 Settlement, Custody, and Reconciliation in Asset Servicing

Everything happening *after* a buy order meets a sell order is called **asset servicing** (the back-office engine that settles trades, safekeeps holdings, collects dividends/interest, handles taxes and voting, and matches ledgers).

## Trade Execution vs. Trade Settlement

- **Trade Execution:** Matching a buyer and seller on an exchange—this **creates** a binding legal promise to swap shares for cash.
- **Trade Settlement:** Actually moving the shares from seller to buyer and the cash from buyer to seller—this **finishes (discharges)** the promise.

Until settlement finishes, there is **counterparty risk** (the danger that the **counterparty**—the person/firm on the other side, or the clearinghouse guaranteeing the trade—fails to deliver cash or shares on time). Settlement speed is counted in **business days** after trade day $T$: under **$T+1$**, a Friday trade settles on Monday. Markets use three styles: **Spot** (standard short cycle like $T+1$/$T+2$ at today's price), **Forward** (lock price today, swap 30–90 days later—common in currency/commodities), and **Rolling** (each day's trades settle independently at fixed $T+1$/$T+2$ so debts don't pile up).

## Indian Market Plumbing, Delivery vs. Intraday, and $T+0$

In India, orders match on regulated exchanges (**NSE** and **BSE**) through licensed **brokers**, backed by **clearing systems** (which net trades and guarantee settlement). Paper share certificates were replaced by **dematerialization** (electronic share records held in a **Demat account**), guarded by two central **depositories**—**CDSL** and **NSDL**.

**Share Conservation Rule:** Trading existing shares on an exchange *never* creates or destroys shares—total shares $N$ stay constant ($\sum \Delta = 0$) as ownership merely shifts among 7 participant types: **Promoters** (founders/controllers), **FIIs** (Foreign Institutional Investors), **DIIs** (Domestic Institutional Investors), **Mutual Funds** (pooled funds), **PMS** (Portfolio Management Services — custom managed accounts inside a client's Demat), **AIFs** (Alternative Investment Funds — private pools for wealthy/sophisticated investors like VC/PE), and **Retail Investors** (everyday individuals).

**Delivery vs. Intraday Trading** *(watch three finance words that differ from ML/CS meanings!)*:
- **Delivery (Cash) Trading:** Pay $100\%$ cash upfront and receive legal shares in your Demat account.
- **Intraday Trading:** Open and close a **position** (your net open holding, e.g., $+100$ shares bought or $-100$ sold) on the *same day* using broker **margin** (upfront cash/collateral posted to borrow the rest—NOT an SVM margin!) and **leverage**. Your full **notional exposure** (total stock value on which profit/loss is calculated) is magnified: e.g., ₹10,000 margin at $10\times$ leverage controls ₹1,00,000 of stock, so a $\pm 5\%$ stock move means a $\pm 50\%$ gain or loss on your cash! Because you lack cash to take delivery, you must **square off** (make an equal opposite trade before market close) or the broker automatically squares you off.

> [!example] Example: SBI Shares — Delivery Conservation vs. Intraday Leverage
> SBI has $10{,}000{,}000$ shares at ₹1,000/share.
> 1. **Delivery:** Investor A buys $100$ shares from Investor B for ₹1,00,000. Cash moves A $\to$ B; CDSL moves $100$ shares B $\to$ A. Total market shares change by $-100 + 100 = 0$ (strict conservation at $10{,}000{,}000$).
> 2. **Intraday:** Investor C puts up ₹10,000 at $10\times$ margin $\to$ controls ₹1,00,000 (**notional exposure** = $100$ shares). Every ₹1 share move equals ₹100 profit/loss. Must be **squared off** before close so no unfunded delivery hits settlement!

**India's Speedup ($T+3 \to T+2 \to T+1 \to T+0$):** Under **SEBI** (Securities and Exchange Board of India — India's capital markets regulator), India moved fully to **$T+1$ in Jan 2023**, launched an optional same-day **$T+0$ beta in Mar 2024** (25 stocks), and expanded it from **2025 onward**. Instant $T+0$ requires three real-time locks *before* settlement:
1. **Unencumbered Share Check:** Proving the seller owns free shares—stopping **short-delivery** (failing to deliver shares you sold without owning them; **short** = selling an asset you don't currently hold).
2. **Real-Time Cash Lock:** Blocking buyer funds so they aren't withdrawn mid-day.
3. **Pledge Integrity:** Blocking **pledged shares**—shares locked as **collateral** (an asset a lender can seize if the borrower **defaults** by failing to repay). Because share prices swing, lenders set a **Loan-to-Value (LTV)** limit and safety buffer called a **haircut**:
   $$
   \text{LTV} = \frac{\text{Loan Amount}}{\text{Market Value of Collateral}}, \qquad \text{Haircut} = 1 - \text{LTV}
   $$
   *Pledging Example:* On ₹20 lakh of shares, a ₹10 lakh loan = $50\%$ LTV ($50\%$ haircut, safer $\to$ $8\text{–}9\%$ interest), while a ₹15 lakh loan = $75\%$ LTV ($25\%$ haircut, riskier $\to$ $11\%$ interest). Without real-time depository locks, a borrower could sell pledged shares, pocket ₹20 lakh, and default!

## Custody, Global Custody, and Three Asset-Servicing Risks

**Custody** is the professional safekeeping and administration of financial assets by a bank/custodian—**legally separate from ownership**. Under **legal asset segregation**, client holdings stay off the custodian's own balance sheet, so even if the custodian goes bankrupt, its creditors cannot touch client assets!

**Four administrative jobs of a custodian:**
1. **Corporate Actions:** Handling company-wide share events—**stock splits** (e.g., $100$ shares @ ₹1,000 become $200$ shares @ ₹500; same total value), **M&A** (mergers/acquisitions swapping shares for cash/acquirer stock), and **rights issues** (letting existing owners buy new discounted shares to avoid dilution).
2. **Income Collection:** Collecting equity **dividends** and bond **interest (coupons)**.
3. **Tax Processing:** Handling statutory **tax withholding** and filing **tax reclaims** under international treaties.
4. **Proxy Voting at AGMs:** At Annual General Meetings, notifying institutional owners, recording even *opposing* votes across funds (Pension Fund A votes "For" while Mutual Fund B votes "Against"), and submitting split ballots on time.

**Global Custody:** For overseas holdings, a **global custodian** works through **local sub-custodians** in each country—reconciling 4 cross-border headaches (**different settlement cycles**, **mismatched holidays/time zones** like a Mumbai bank holiday freezing INR cash while London trades, **different reporting laws**, and **local tax rules**) and charging fees including **FX (foreign exchange) conversion**.

| Risk Category | What Goes Wrong | Common Trigger | Key Control |
| :--- | :--- | :--- | :--- |
| **Settlement Risk** | Shares or cash aren't delivered on time | Counterparty default, short shares, unblocked pledged shares | Real-time balance/pledge locks, clearinghouse guarantees, failure prediction |
| **Operational Risk** | Processing/record errors despite good intentions | Manual typos, unrecorded partial fills, mismatched cutoffs | Straight-Through Processing (STP), automated reconciliation |
| **Custody Risk** | Loss, theft, or mishandling during safekeeping | **Asset commingling** (mixing client & custodian assets), missed voting/actions | **Legal asset segregation**, independent audits, custodian reconciliation |

*(Regulator split in India: **RBI** oversees banking, payments, and monetary policy; **SEBI** oversees capital markets—exchanges, brokers, depositories, and custodians.)*

## Reconciliation, Break Types, and Straight-Through Processing (STP)

**Reconciliation** compares two independent records of the same trade—typically the firm's internal **book** (trade ledger) vs. the custodian's statement. Any mismatch is a **Reconciliation Break**:

| Break Type | What Happened | Severity | Root Cause |
| :--- | :--- | :--- | :--- |
| **Timing Break** | Same quantity & value, but different dates | **Low** (often self-fixes) | Different end-of-day batch cutoffs (e.g., 17:00 vs. 18:00) |
| **Quantity / Value Break** | Both sides have the trade, but share count or cash differs | **Medium–High** | Partial-fill booking bug, typo, fee/price mismatch |
| **Missing Trade Break** | Trade exists in one ledger, totally absent in the other | **Highest** | Unconfirmed/untransmitted trade, settlement failure, or unauthorized trade |

Manual checking fails at millions of daily trades. Automated reconciliation + ML anomaly scoring power **Straight-Through Processing (STP)** (trades flowing end-to-end from execution to settlement with zero human touches):

$$
\text{STP Rate} = \frac{\text{Transactions Settled Without Manual Intervention}}{\text{Total Transactions}} \times 100\%
$$

Every flagged break runs a **4-step resolution loop:** `(1) Log & Categorize` → `(2) Prioritize` (by money at risk & anomaly score) → `(3) Investigate Root Cause` → `(4) Resolve & Document` (fix the upstream bug, not just today's symptom!).

---

# 3.2 Capital Markets Structure and Financial Instruments

## Primary vs. Secondary Markets

| Feature | Primary Market (Brand-New Securities) | Secondary Market (Resale Market) |
| :--- | :--- | :--- |
| **What Happens** | Company/government sells *new* stocks or bonds (e.g., **IPO**) | Investors trade *existing* securities on NSE, BSE, NASDAQ |
| **Where Cash Goes** | Directly onto the issuer's **balance sheet** (growth/debt paydown) | Moves purely investor $\leftrightarrow$ investor (issuer gets ₹0) |
| **Economic Job** | **Capital formation** (turning savings into productive business) | **Liquidity** (fast, cheap exit into cash) & **price discovery** (live fair price) |
| **Frequency & ML Role** | Periodic / infrequent | Continuous daily trading — main source of ML market data! |

*(IPO example: A private bank valued on its **loan books** [active loans owed to it] and **receivables** [contracted incoming payments] sells shares in a declared **price band** like ₹480–₹500 to gauge investor demand. Liquid secondary exit makes investors willing to buy primary IPOs!)*

## Market Microstructure Safeguards: Market Makers & Circuit Breakers

- **Market Makers & Bid-Ask Spread:** A **market maker** continuously posts two prices: the **Bid** ($P_{\text{bid}}$, highest price it will *buy* at, e.g., ₹99.95) and the **Ask** ($P_{\text{ask}}$, slightly higher price it will *sell* at, e.g., ₹100.05). The gap—**Bid-Ask Spread** $= P_{\text{ask}} - P_{\text{bid}}$ (₹0.10)—is the cost of instant liquidity and pays the market maker for **inventory risk** (the stock crashing right after it buys shares onto its book). Mostly algorithmic today; Indian regulators require registered market makers to keep quoting even during stress!
- **Circuit Breakers:** Automated exchange pause buttons halting a stock or whole **market index** (weighted benchmark like Nifty 50 or Sensex) if prices swing past tiered % limits—giving humans time to verify news and stopping runaway algorithmic flash crashes.

## Five Capital Market Instruments Compared

| Instrument | Legal Nature | Priority if Firm Fails (**Liquidation**) | Return & Risk Profile | Key Feature |
| :--- | :--- | :--- | :--- | :--- |
| **Common Equity (Stocks)** | Fractional ownership ($\text{Assets} - \text{Liabilities}$) | **Last** (residual/subordinate—often ₹0) | Uncapped upside + optional **dividends**; higher risk | Shareholder voting rights |
| **Debt (Bonds / Debentures)** | Loan to issuer | **First / Senior** (paid ahead of equity) | Capped contractual **coupons** + **principal (face value)** at **maturity**; lower risk | Illustrates the **risk-return trade-off** |
| **Preference Shares** | Hybrid ownership (no maturity) | Middle (after debt, ahead of common) | Fixed dividend rate; intermediate risk | **Warning:** Treated closer to *equity* in accounting/regulation! |
| **Convertible Bonds** | Hybrid debt + equity option | Senior as debt $\to$ equity if converted | Bond downside floor + stock upside if converted | Bridges debt & equity |
| **Derivatives** *(Futures / Options)* | Contract tied to an **underlying asset** | Contractual / clearing obligation | Magnified, often **non-linear** payoff | **Hedging** (locking input costs) vs. **Speculation** (betting) |

*(Derivatives quick check: **Futures** obligate BOTH sides to trade at a fixed future price; **Options** give the buyer the right WITHOUT obligation at a **strike price** for an upfront premium—e.g., a ₹1,000 call option wins big at ₹1,200, or expires at ₹800 capping loss at the premium.)*

## Credit Ratings and Credit Spreads

Bond investors care about default risk, graded by **Credit Ratings** (`AAA` down to `D`)—split into **Investment Grade** (low default risk, cheaper borrowing) vs. **Below Investment Grade / High-Yield / "Junk"** (higher default risk, costlier borrowing). The extra **yield** (annualized return) demanded over a safe government **sovereign bond** is the **Credit Spread**:

$$
\text{Credit Spread} = y_{\text{issuer}} - y_{\text{benchmark}}
$$

*Example:* Corporate bond at $9.5\%$ minus government benchmark at $7.0\%$ = $2.5\%$ = **$250$ basis points (bps)** (where $1\text{ bps} = 0.01\%$, avoiding ambiguity between percentage points and relative %!). Estimating corporate bond default is the exact same core problem as retail **credit risk modeling**.

---

# 3.3 AI/ML Disruption, Surveillance, and Enterprise Banking AI

Capital markets firms split into three layers: **Front Office** (traders & sales making revenue), **Middle Office** (risk control, compliance & surveillance), and **Back Office** (post-trade settlement, custody & reconciliation).

## Back-, Middle-, and Front-Office AI Applications

- **Back Office (Settlement & Reconciliation):** (1) **Anomaly detection** scoring breaks; (2) **Predictive settlement-failure models** catching missing confirmations or short shares *before* $T+1$/$T+2$; (3) **NLP** reading unstructured emails/PDFs into structured trade fields.
  - *Partial-Fill Walkthrough Example:* Internal book says $10{,}000$ shares; custodian says $9{,}500$. System flags a $500$-share **quantity break** $\to$ anomaly model scores it **high priority** $\to$ human analyst discovers a **partial fill** (only $9{,}500$ executed, internal system failed to update) $\to$ analyst fixes book to $9{,}500$ and logs the internal sync bug.
  - *Limits:* Always **human augmentation**—must balance **false positives** (alert fatigue) vs. **false negatives** (missed losses), retrain for **data drift** ($T+1 \to T+0$), and keep legal sign-off human.
- **Front & Middle Office:** **Algorithmic trading** (slicing giant orders into small child orders), **real-time risk management** (live intraday loss limits), and automated **order-book** surveillance.

> [!warning] Speed Amplifies Bugs Just as Fast as Profits
> At millisecond speeds, one bad rule or feedback loop can cause huge losses or crash market prices before any human can hit stop—which is why circuit breakers and hard pre-trade risk caps are mandatory.

## Automated Market Surveillance & Multi-Modal SEBI Monitoring

Surveillance models watch **top of the book** quotes (highest bid / lowest ask) and activity around **MNPI** (Material Non-Public Information — secret earnings/mergers) to catch four illegal **market abuse** schemes:

| Abuse Type | How Cheaters Do It | Red-Flag Pattern Models Catch |
| :--- | :--- | :--- |
| **Spoofing** | Place huge fake orders near top of book to push price, then cancel before fill | Sky-high **order-to-cancellation ratios** |
| **Wash Trading** | Trade back and forth among linked accounts to fake high volume with zero real ownership change | Circular trade loops with zero net position change |
| **Insider Trading** | Trade on secret MNPI right before public news breaks | Sudden volume/directional bets right before announcements |
| **Pump-and-Dump** | Buy quietly, hype stock via tips/social media, then dump at peak onto retail buyers | Clustered buying + promo hype followed by sharp concentrated selling |

**SEBI's 3-Modality Surveillance:** Combines (1) **Market microstructure** (orders, derivatives open interest, algo flags), (2) **Metadata & Geolocation** (lat/long geotags catching synchronized trading pockets across Gujarat & Delhi), and (3) **External Social/News NLP** (scanning **X, Instagram, Telegram**, SMS, and news early to protect retail investors and stop crashes spilling into pledged collateral). *(Final legal judgment always stays with human compliance officers & regulators!)*

## Enterprise Banking AI (RAG, Agents, MCP) & Model Governance

In production banking, classical ML models (trained on $70\text{–}80\%$ of warehouse records) sit behind internal APIs. Adding **LLMs, RAG, and Agentic AI** enforces three strict banking rules:
1. **Private Perimeter Hosting:** Never send **PII** or bank ledgers to public LLMs—host models inside private cloud/on-premise walls (e.g., dedicated private Azure GPT-4).
2. **RAG (Retrieval-Augmented Generation):** Index internal ledgers/policies in **in-house vector databases**; user prompts are tokenized, embedded, matched by **cosine similarity**, and grounded strictly in retrieved bank records.
3. **Multi-Agent Orchestration + MCP:** Specialized agents (reconciliation, live monitoring, external news) talk safely to old mission-critical legacy Java databases via **MCP (Model Context Protocol) servers** without risky core rewrites.

**Model Governance & Explainability:** Institutions must assign named owners, archive training snapshots, monitor drift, register trading algorithms with **SEBI** (with forensic replay logs), and clearly explain *why* any model flagged or acted. Across the course, the same master chain repeats:
$$
\text{Financial Domain \& Tech Context} \;\longrightarrow\; \text{Operational Disruption} \;\longrightarrow\; \text{Core AI/ML Technique}
$$

---

# 3.4 Hands-On Lab: Detecting and Prioritizing Reconciliation Breaks

In `Week3_ELC_Starter.ipynb`, you are an **Operations Analyst (Asset Servicing)** reconciling two months of synthetic CSVs—`internal_trades.csv` ($1{,}760$ rows) vs. `custodian_trades.csv` ($1{,}751$ rows)—under $T+2$ settlement ($\text{value} = \text{quantity} \times \text{price}$). Before formal ML (Module 6), you build a transparent, rule-based priority scorer.

**Five-Step Pipeline & Classic Exam Traps:**
1. **Clean Each File Independently FIRST:**
   > [!warning] Never Merge Before Deduplicating!
   > Both files contain independent exact duplicate rows (an upstream export glitch, NOT a cross-ledger break!). Merging first causes a **Cartesian explosion** of fake duplicate matches/breaks that destroys your STP rate! Also verify no duplicate `trade_id` carries conflicting values.
2. **Full Outer Join (`how="outer"`, `indicator=True`):** Never use an inner join—it silently deletes `left_only` and `right_only` rows, erasing your **highest-severity Missing Trade breaks**! *(Real-world caveat: exact `trade_id` joins fail when custodians use different IDs, formatting differs, or one internal **block trade** settles as multiple partial fills—production uses composite/fuzzy keys like `security_id + counterparty + trade_date + quantity + price`.)*
3. **Classify Deterministically:** Tag absent side for missing trades, compare dates/quantities, and use `np.isclose(..., atol=1e-2)` so tiny 2-decimal floating-point rounding noise never triggers fake value breaks. Verify `Clean Match` dominates (`value_counts()`).
4. **Multi-Factor Composite Priority Score (Top-15 Ranking):** Combine three risk pieces:
   - **Monetary risk ($V_{\text{risk}}$):** Full value for missing/timing; $|V_{\text{int}} - V_{\text{cust}}|$ for qty/value breaks—compressed via **log min-max scaling** ($\log(1 + V_{\text{risk}}) \to \widetilde{V}_{\text{risk}} \in [0, 1]$) so one mega-trade doesn't crush medium breaks to zero!
   - **Relative discrepancy ($\delta_{\text{rel}} \in [0,1]$):** $1.0$ for missing trade; $|V_{\text{int}} - V_{\text{cust}}| / \max(V_{\text{int}}, V_{\text{cust}})$ for qty/value; normalized $|\Delta t|$ for timing.
   - **Break-type severity weight ($w_{\text{type}}$):** e.g., Missing $= 1.0$, Qty/Val $= 0.85$, Timing $= 0.25$.
   $$
   \text{PriorityScore} = w_{\text{type}} \times \left(\alpha \cdot \widetilde{V}_{\text{risk}} + (1 - \alpha) \cdot \delta_{\text{rel}}\right), \qquad \alpha \in (0, 1)
   $$
   Sort descending for the **top 15 breaks**, each with a 1-line justification!
5. **Honest Limitations Note (100–150 words):**
   - *False Negatives:* Heavy value weighting misses tiny high-frequency errors like **"salami-slicing" fraud** (stealing ₹50 across hundreds of trades) or systemic fee bugs; ignoring `security_id`/`counterparty` misses metadata swaps; mismatched `trade_id`s split one trade into two fake missing trades.
   - *False Positives:* Huge institutional tickets with harmless 1-day cutoff/holiday timing lags still score high and waste analyst time.
   - *Pre-Production Checks:* **Backtest** on past resolved breaks, test sensitivity to $\alpha$/weights, log analyst feedback, and monitor score drift.

---

# Quick Exam Cheat Sheet

## Plain-English Word List

| Term | Simple Meaning |
| :--- | :--- |
| **Execution vs. Settlement** | Matching buy/sell contract on exchange vs. actually transferring cash & shares ($T+1$, $T+0$). |
| **Demat / CDSL & NSDL** | Electronic share account / India's two central depositories keeping authoritative share records. |
| **Delivery vs. Intraday / Square Off** | Paying 100% cash to hold shares vs. using **margin/leverage** and closing same day (**square off**). |
| **LTV / Haircut / Pledged Shares** | $\text{Loan} / \text{Collateral}$ / protective buffer ($1 - \text{LTV}$) / shares locked as loan security. |
| **Custody / Legal Asset Segregation** | Safekeeping & servicing without owning / keeping client shares off custodian's balance sheet (stops **commingling**). |
| **Reconciliation Break / STP Rate** | Mismatch between internal & custodian ledgers (Timing, Qty/Value, Missing) / % trades settling with zero manual touches. |
| **Primary vs. Secondary Market** | New issuance (IPO $\to$ capital formation) vs. investor resale (NSE/BSE $\to$ liquidity & price discovery). |
| **Market Maker / Bid-Ask Spread / Circuit Breaker** | Always-on two-sided quoter / $P_{\text{ask}} - P_{\text{bid}}$ (pays for inventory risk) / automatic trading pause stopping crashes. |
| **Equity / Debt / Hybrids / Derivatives** | Residual ownership / senior loan / preference shares & convertibles / contracts derived from underlying asset (futures/options). |
| **Credit Spread / Basis Points (bps)** | Extra bond yield above risk-free government bond ($y_{\text{issuer}} - y_{\text{benchmark}}$) / $1\text{ bps} = 0.01\%$. |
| **Front / Middle / Back Office** | Trading & sales / risk, compliance & surveillance / post-trade settlement, custody & reconciliation. |
| **Spoofing / Wash / Insider / Pump-and-Dump** | Fake cancelled orders / circular self-trades / trading on secret MNPI / hyping & dumping on retail buyers. |
| **RAG / MCP Server** | Grounding private LLMs via vector search (cosine similarity) / safe bridge letting AI agents query legacy databases. |

## How to Answer Typical Subjective Exam Questions

1. **"Contrast trade execution vs. settlement, and explain what real-time controls India needs to move from $T+1$ to $T+0$."** — Execution creates the legal contract; settlement discharges it via cash & CDSL/NSDL Demat transfer (reducing counterparty risk). Trace India's shift ($T+3 \to T+1$ Jan 2023 $\to$ optional $T+0$ Mar 2024 under SEBI). Name the 3 real-time invariants: unencumbered share checks (preventing short-delivery), real-time cash locking, and **pledged-share locks** (illustrating with the ₹20L LTV/haircut example where unlocked pledged shares let a borrower sell and default).
2. **"Explain custody, global custody complexity, and the three asset-servicing risks."** — Clarify custody $\neq$ ownership (**legal asset segregation** prevents **commingling** loss in bankruptcy), and list 4 services (corporate actions, dividends/coupons, tax withholding/reclaims, AGM proxy voting). Explain global sub-custodian friction (cycles, holidays/time zones, reporting, taxes, FX). Compare **Settlement, Operational, and Custody risks** plus RBI vs. SEBI jurisdictions.
3. **"Compare common equity, debt, hybrids, and derivatives—and explain credit spreads."** — Contrast equity (ownership, last claim, uncapped upside, voting) vs. debt (senior loan, fixed coupons/maturity, capped return). Highlight the **preference share** trap (fixed dividend yet classified closer to equity!) and **convertible bonds** (bond floor + stock upside). Distinguish **futures** (obligation) vs. **options** (right at strike price) and **hedging vs. speculation**. Define **credit ratings** (Investment Grade vs. High-Yield) and **credit spread** in **bps** ($9.5\% - 7.0\% = 250\text{ bps}$).
4. **"How does AI/ML disrupt post-trade reconciliation and market surveillance—and why is human oversight non-negotiable?"** — Cover back-office anomaly detection (walk through the $10{,}000$ vs. $9{,}500$ partial-fill break), settlement-failure prediction, and NLP; plus middle-office surveillance (spoofing, wash trading, insider trading, pump-and-dump) and **SEBI's 3-modality setup** (microstructure, geotags, social NLP) alongside private RAG + MCP agents. Emphasize **false positives vs. false negatives**, millisecond speed risk, data drift, SEBI algo registration, **model governance/explainability**, and human legal sign-off.
5. **"In the Week 3 reconciliation lab, justify your join, cleaning, priority formula, and key blind spots."** — Deduplicate each CSV *independently* before joining (prevents Cartesian explosion & corrupted STP); use a **full outer join** (inner join deletes Missing Trade breaks!) and `np.isclose` rounding tolerance. Present the composite priority score combining log-scaled monetary risk ($\widetilde{V}_{\text{risk}}$), relative discrepancy ($\delta_{\text{rel}}$), and severity weights ($w_{\text{type}}$). Flag blind spots: **salami-slicing fraud** / small recurring bugs (false negatives), big tickets with harmless 1-day timing lags (false positives), non-matching `trade_id`s / block-trade partial fills, and need for **backtesting** before deployment.
