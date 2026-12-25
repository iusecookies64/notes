> [!info] Beginner-Friendly Lean Notes
> **What This Week Answers:** When a bank's balance sheet is full or overloaded with one type of loan, how can it pass credit risk off its books—through loan sales, credit derivatives, or **securitisation** (packaging loans into layered bonds)—what are the real capital benefits, and where can it go dangerously wrong?
> **Read Time:** ~9–10 min | **Full Detailed Notes:** [Open Original Note](<../../Trimester 4/Financial Risk Analytics/Week 11 - Credit Risk Modelling - Securitisation of Loan Portfolios.md>)
> *(Currency key: **₹** = Indian Rupees; 1 lakh = 100,000; 1 crore = 100 lakh = 10 million; **USD** = US Dollars.)*

# The Big Picture: Moving Loans *Off* the Bank's Books

Weeks 8–10 focused on measuring and pricing loans the bank **keeps** on its balance sheet. **Week 11 flips the script:** what if a bank's equity capital is maxed out, or it has lent way too much to one industry (like real estate or infrastructure)? Under old **buy-and-hold** banking, holding every loan to **maturity** (final payoff date) traps spendable cash (**liquidity**) and equity capital, and risks **insolvency** (assets dropping below deposits) if one big sector crashes!

Modern banks practice **active credit portfolio management** using **CRT** (**Credit Risk Transfer**) tools—routine portfolio housekeeping, *not* a sign of panic!

```mermaid
flowchart LR
    A["11.1 CRT Tools (Loan Sales & Credit Derivatives)"] --> B["11.2 Securitisation (True Sale, SPV & Tranching)"]
    B --> C["11.3 Strategy, Capital Relief & 3 Big Fallacies"]
    C --> D["11.4 Tranche Waterfall & ML Surrogate Lab"]
```

---

# 11.1 Credit Risk Transfer (CRT) Mechanisms: Loan Sales vs. Derivatives

## 1. Secondary Loan Sales (Syndication, Novation, Participation & Securitisation)

When a bank sells a loan in the **secondary market** (e.g., selling USD 100M of overweight **CRE** [Commercial Real Estate] loans **at par** [$100\%$ of face value] out of a USD 500M book), it immediately gets USD 100M cash back, slashes CRE concentration from $30\%$ to $10\%$, lowers **RWA** (**Risk-Weighted Assets**), and frees up equity capital (e.g., USD 2M) to fund a great new client—without raising new deposits!

**How to Pick Among the 4 Loan-Transfer Tools:**

| Tool | Timing & Legal Relationship | Borrower Consent? | Best Use Case & Trade-Off |
| :--- | :--- | :---: | :--- |
| **Syndication** | **Before funding:** A lead bank recruits peer banks to co-fund one huge deal under one master contract (all hold direct legal claims). | Built in at Day 1 | **1 huge new loan** (e.g., ₹10,000 cr infra deal: lead keeps $20\%$, peers take $80\%$, lead earns $1.5\%$ = **₹150 cr arrangement fee**). Slow upfront setup. |
| **Novation** | **After funding:** Old contract cancelled on sold slice; buyers sign **new direct contracts** with the borrower. | **Yes (explicit!)** | **Clean legal exit** on a big loan. Slow, exposes client to rivals; seller often keeps a slice (**"skin in the game"**) to prove honest **underwriting** (vetting). |
| **Participation** | **After funding:** Seller stays the **sole legal lender**; buyers only buy **pro-rata** (proportional) cash flows. | **No** (borrower often unaware!) | **Fast + keeps client exclusivity!** Requires a **governance clause** (seller must consult buyers before changing rates/covenants/collateral). *Real-world example:* Indian **NBFC** (non-bank lender like Shriram Transport) **co-lending** with public-sector banks! |
| **Securitisation** | **After funding:** Pools thousands of similar small loans into an **SPV** to issue tradable bonds. | No | **Thousands of retail loans** (e.g., 5,000 auto loans)—where individual consent/contracts would be impossible! |

## 2. Credit Derivatives (Moving Risk *Without* Selling the Loan!)

What if you want to shed default risk **without** losing a prized client (and their advisory/cash-management fees), and you don't need upfront cash? **Credit derivatives** transfer default risk **synthetically** (via a side contract) while the actual loan stays on your balance sheet—the borrower (**reference entity**) isn't even part of the trade!
- **Protection buyer** = **short credit risk** (pays periodic fees; gets paid if borrower fails).
- **Protection seller** = **long credit risk** (collects fees; pays default losses).
- *Key trade-off vs. outright loan sale:* Keeps the loan & client relationship, *but* brings in **no upfront cash** and adds **counterparty risk** to the protection seller!

**Three CRT Instrument Families:**
1. **Conventional:** Credit insurance, syndicated loans, participations, **ABS** (Asset-Backed Securities — non-mortgage loan bonds), **MBS** (Mortgage-Backed Securities — home loan bonds).
2. **Market-Oriented ("Pure") Credit Derivatives:** **CDS**, **TRS**, and **credit options**.
3. **Hybrid:** Funded cash bonds containing a credit derivative—like **CLNs** (**Credit-Linked Notes** — investor pays cash upfront and gets less principal back if the reference firm defaults, removing counterparty risk to the buyer!) and **synthetic CDOs** (tranches built on a basket of CDS instead of cash loans).

**Three Core Derivative Structures to Know:**
1. **CDS (Credit Default Swap):** Pure default insurance traded **OTC** (privately). Buyer pays an annual **CDS spread** (e.g., $2\%$ on ₹100 cr = ₹2 cr/yr). Upon a legal **credit event** (bankruptcy, missed payment, or distressed restructuring), seller pays $\text{LGD} \times \text{Notional}$ (e.g., at $40\%$ recovery, pays ₹60 cr). Live CDS spreads act as a real-time market risk gauge!
2. **TRS (Total Return Swap):** Transfers **both** credit deterioration (even *before* default) AND market price swings! The **beneficiary** (bank holding the loan) pays the **guarantor** the loan's *total economic return* (all interest + any price gain), and receives a **floating benchmark rate** (like $\text{LIBOR} + 2\%$ or sovereign **G-Sec** yield) plus full cover for any price drop.
   - *USD 50M TRS Example (10% fixed loan vs. $\text{LIBOR}+2\%$):* If Firm XYZ weakens and loan value drops to **USD 45M**, Bank B pays Bank A **USD 5M** (restoring USD 50M). If Firm XYZ strengthens and value rises to **USD 52M**, Bank A must pay Bank B **USD 2M** (giving up upside!). Bank B gets **synthetic ownership** without paying USD 50M upfront.
3. **Loan Portfolio Swap:** Two banks swap cash-flow streams from baskets of each other's loans to diversify without touching clients! *(Example: Bank X [USD 1B 100% CRE] and Bank Y [USD 1.2B 100% Tech] swap USD 200M baskets $\implies$ Bank X becomes $80\%$ CRE / $20\%$ Tech; Bank Y becomes $83.3\%$ Tech / $16.7\%$ CRE!)*

---

# 11.2 The Securitisation Process: True Sale, SPVs & Tranching

## How a Securitisation Works (Three Nodes + True Sale)

**Securitisation** moves a pool of loans across three entities: **(1) Originator** (bank that lent to borrowers, called **obligors**) $\to$ **(2) SPV (Special Purpose Vehicle)** (a legally separate company/trust—*not* a bank subsidiary—built strictly to hold the pool and issue bonds) $\to$ **(3) Capital Market Investors** (pension funds, insurers, hedge funds).

Two legal cornerstones make this work:
- **True Sale & Bankruptcy Remoteness:** The bank permanently transfers full legal ownership to the SPV (**derecognition** — loans vanish from the bank's books, unlike a collateralised loan). If the bank later goes bankrupt, creditors **cannot** touch the SPV's ring-fenced loans! That lets a modest **BBB** bank sponsor **AAA-rated** senior bonds at cheap funding costs!
- **Without Recourse (Non-Recourse):** Once sold, **investors—not the bank—bear pool default losses**.
- **Loan Servicing (4 Steps):** Because an SPV has no branches, the bank stays on as a paid **loan servicer**: `(1)` SPV sells ABS/MBS and wires cash to the bank (e.g., USD 200M auto loan deal) $\to$ `(2)` borrowers keep paying the bank $\to$ `(3)` bank deducts a **servicing fee** (e.g., **$25\text{ bps}$** $= 0.25\%$ = ₹25 lakh/yr on ₹100 cr) $\to$ `(4)` SPV holds a short-term **liquidity buffer** for timing gaps and pays bondholders down the waterfall.

**Homogeneous Pools (ABS) vs. Lumpy Corporate Pools (CDOs/CLOs):**
- **5,000 similar retail auto loans $\to$ ABS:** **Pool homogeneity** invokes the **law of large numbers** (individual random defaults average out; dispersion shrinks like $1/\sqrt{n}$). Banks can also blend tiers (e.g., $30\%$ prime CIBIL $>800$ at $12\%$ + $40\%$ moderate at $14\%$ + $30\%$ weaker at $16\%$ = **$14.0\%$ blended yield**).
- **15 huge, varied CRE or corporate loans $\to$ CDO / CLO** (Collateralised Debt / Loan Obligation): Too lumpy for averages—requires **obligor-by-obligor analysis** and **active management**. *(AI helps via clustering homogeneous pools, testing **prepayment risk** [borrowers refinancing early], and NLP checks on true-sale legal clauses.)*

## Tranching, The Waterfall & Layered Credit Enhancement

A single **uniform pass-through bond** gives every buyer the exact same risk—which fails conservative pension funds (wanting AAA) and aggressive hedge funds (wanting high yield). **Tranching** slices the *exact same loan pool* into priority layers (**tranches**) without changing the underlying loans:

| Tranche | Typical Size & Rating | Paid Order & Loss Order | Coupon vs. Yield Role |
| :--- | :---: | :--- | :--- |
| **Senior** | ~$70\%$, **AAA** | Paid **1st**; takes losses **LAST** | Lowest steady **coupon** (stated rate, e.g., $3.5\%$). |
| **Mezzanine** | ~$20\%$, **BB** | Paid **2nd**; hit only after Equity dies | Medium rate with a **coupon step-up** (e.g., $6.5\%$). |
| **Junior / Equity** | ~$10\%$, **Unrated** | Paid **LAST**; takes **FIRST losses!** | $0\%$ stated coupon—keeps all leftover surplus cash (**residual claim**; e.g., $6\%$ pool yield minus USD 3.75M Senior/Mezz interest leaves USD 2.25M on USD 10M = **$22.5\%$ yield** when defaults stay low!). |

*(Remember: **cash flows TOP-DOWN** [Servicer $\to$ Senior $\to$ Mezz $\to$ Equity], while **default losses hit BOTTOM-UP** [Equity $\to$ Mezz $\to$ Senior]!)*

For pool value $V = E + M + S$ and total pool loss $L$:

$$
L_{\text{Equity}} = \min(L, E), \quad L_{\text{Mezz}} = \min(\max(0, L - E), M), \quad L_{\text{Senior}} = \min(\max(0, L - E - M), S)
$$

Every tranche spans an **attachment point $A$** (the **subordination cushion** below it where losses first start hitting it) to a **detachment point $D$** (where it is $100\%$ wiped out)—mathematically a **call spread** $\max(0, L-A) - \max(0, L-D)$.

> [!note] Conservation of Total Pool Risk (Classic Exam Rule!)
> **Tranching NEVER eliminates credit risk—it only redistributes it!** Across every scenario, $L_{\text{Equity}} + L_{\text{Mezz}} + L_{\text{Senior}} = L$. Unlike normal diversification (which shares losses **pro-rata**), tranching uses **prioritised loss absorption**! *(On a 70/20/10 USD 100M pool: USD 8M loss $\to$ Equity loses 8, Mezz 0, Senior 0; USD 25M loss $\to$ Equity wiped [10], Mezz loses 15 [5 left], Senior 0; USD 35M loss $\to$ Equity & Mezz wiped [30], Senior loses 5 [65 left]! Expanding Mezz to 65/25/10 raises Senior's shield from USD 30M to USD 35M!)*

**Four Layers of Credit Enhancement (Shielding Senior Bonds):**
1. **Over-Collateralisation (OC — Internal):** Put *more* loans in than bonds issued (e.g., **USD 110M loans** backing **USD 100M bonds** = **USD 10M OC cushion**!). On an 80/15/5 deal with USD 10M OC, an USD 8M loss causes **zero loss to all three tranches**, and Mezzanine only attaches at $\text{USD }10\text{M OC} + \text{USD }5\text{M Equity} = \mathbf{\text{USD }15\text{M}}$!
2. **Subordination (Internal):** Stacking Equity and Mezzanine underneath Senior.
3. **Reserve Funds / Liquidity Buffers (Internal):** Cash cushion held inside the SPV.
4. **External Credit Enhancement:** A paid **Letter of Credit (LoC)** from a creditworthy **third-party bank** *(must NOT be the originator, or regulators deny capital relief!)*.
*(Loss absorption order: `1. OC` $\to$ `2. Equity` $\to$ `3. External LoC / Reserve` $\to$ `4. Mezzanine` $\to$ `5. Senior`!)*

---

# 11.3 Strategy, Capital Relief & The Three Big Fallacies

## Hold vs. Diversify vs. Active Transfer — And Correlation Breakdown

Banks choose across three strategies: **(1) Hold & Monitor** (maximises relationships, but traps cash/capital and risks **earnings erosion** if sector provisions wipe out **net interest income**), **(2) Diversify Organically** (cuts sector concentration measured by **$\text{HHI} = \sum w_i^2$**, e.g., $1.00 \to 0.10$ across 10 sectors $\to 0.025$ across 40 sectors, *but* is slow and cannot kill economy-wide risk), and **(3) Active Transfer** (fast relief via sales/securitisation/derivatives, at fee/spread cost).

**The $2 \times 2$ Strategic Decision Matrix:**

| | **Low Concentration Risk** | **High Concentration Risk** |
| :--- | :--- | :--- |
| **High Relationship Value** | **Hold Traditionally** (deep monitoring, keep full fees) | **Hedge via Credit Derivatives (CDS / TRS)** (cut risk while keeping client!) |
| **Low Relationship Value** | **Diversify / Routine Secondary Sales** | **Securitise or Sell Outright** (instant cash & RWA relief!) |

> [!warning] The Correlation Breakdown Trap (Why 40-Sector Diversification Fails in Recessions!)
> Portfolio risk dispersion across $N$ sectors is $\sigma_p = \sqrt{\sum_i \sum_j \rho_{ij} \sigma_i \sigma_j}$ ($N$ diagonal terms vs. $N(N-1)$ off-diagonal terms—for $N=40$, that's $40$ vs. **$1{,}560$**!). Even with $N \to \infty$, $\sigma_p \to s\sqrt{\rho}$—diversification kills **idiosyncratic** (firm-specific) risk, NEVER **systematic** (economy-wide) risk!
> - In calm times ($\rho = 0.10$), the 40-sector multiplier is $\sqrt{0.025 + 0.975(0.10)} = \mathbf{0.35}$.
> - In a severe recession ($\rho$ spikes to **$0.60$**!), it jumps to **$\mathbf{0.78}$** (more than doubling dispersion and thickening the right tail of Portfolio VaR)! That's why an urgent USD 300M single-sector concentration needs **active transfer now** + diversification long-term.

## Real Benefits: Capital Relief, Liquidity Recycling & Balance Sheet vs. Arbitrage CDOs

**Primary Benefits:** (1) **Capital relief** (lower RWA via true sale), (2) **Liquidity** (instant cash without new deposits), (3) **Bilateral diversification**, plus **spin-offs**: offloading fixed-rate interest risk, better **ALM** (Asset-Liability Management — matching long loans to short deposits), shedding **NPAs**, higher **asset turnover & NIM** (Net Interest Margin), and zero-RWA **servicing fees**.

- **Balance Sheet CDO vs. Arbitrage CDO:**
  - **Balance Sheet CDO:** Securitises loans *from the bank's own balance sheet* $\implies$ **delivers genuine regulatory capital relief + cash**!
  - **Arbitrage CDO:** Buys bonds/loans from the *open market* to profit from the yield spread between collateral and issued tranches $\implies$ **ZERO regulatory capital relief** (those loans were never on the bank's books!).
- **Capital Relief Worked Numbers:**
  1. *USD 100M Mortgages ($35\%$ RW, $8\%$ Basel ratio):* $\text{RWA} = \text{USD }35\text{M} \implies$ true sale frees **USD 2.8M capital** + USD 100M cash!
  2. *₹30,000 cr Multi-Grade Portfolio ($11.5\%$ Indian RBI ratio):* ₹10k cr AAA ($20\%$) + ₹10k cr BBB ($100\%$) + ₹10k cr C ($150\%$) $\implies \text{Initial RWA} = \text{₹}27{,}000\text{ cr}$, Capital $= \mathbf{\text{₹}3{,}105\text{ cr}}$. Selling ₹2k cr AAA + ₹1k cr BBB + ₹7k cr C cuts RWA to ₹15,100 cr (Capital ₹1,736.5 cr), freeing **₹1,368.5 cr ($44.1\%$)**! *(If investors only accept ₹5k cr of C-rated loans instead of ₹7k cr, capital released drops by ₹345 cr to **₹1,023.5 cr**!)*
- **Liquidity Recycling Worked Example:** Selling USD 150M of $8\%$ auto loans with $1.5\%$ upfront fee (USD 2.25M) gives **USD 147.75M net cash**. Reinvesting at $10\%$ ($+2\%$ pickup) earns $2\% \times 147.75\text{M} = \text{USD }2.955\text{M}$ in Year 1 $\implies$ **Net Year-1 Surplus = $+\text{USD }705{,}000$**, plus ongoing $+2\%$ spread & servicing fees!

> [!warning] Three Classic Securitisation Fallacies (Plus Moral Hazard!)
> 1. *"Securitisation eliminates credit risk."* **False** — only redistributes it!
> 2. *"Any securitisation automatically gives capital relief."* **False** — if the bank keeps the **first-loss Equity tranche** ("skin in the game") or gives a guarantee, regulators **deny capital relief**!
> 3. *"Pooling protects against recessions."* **False** — in the **2008 Global Financial Crisis (GFC)**, correlations spiked toward $1$, wiping through Equity & Mezzanine into AAA Senior tranches!
>
> *Watch out for **moral hazard** ("originate-and-dump" creating toxic loans) — fixed via regulatory disclosure, risk-transfer tests, and a **4-point executive checklist** (legal true sale, net cost-benefit, pool homogeneity/demand, servicing alignment).*

---

# 11.4 Applied Modelling: Tranche Waterfall & ML Surrogate Lab

## Live-Class Waterfall Simulation ($5{,}000$ Retail Loans, ₹261 cr Pool)

Simulating 2,000 auto loans + 3,000 mortgages (≈ ₹261 cr) sliced into **Senior $75\%$** (₹196 cr, $8.0\%$ coupon, $25\%$ shield), **Mezzanine $15\%$** (₹39.2 cr, $11.5\%$ coupon = $+350\text{ bps}$ step-up, attaches $10\%\to 25\%$), and **Equity $10\%$** (₹26.1 cr, $0\%$ residual):
- **Best Case ($3\%$ loss / ₹7.85 cr):** Equity loses $30\%$; Mezz $0\%$; Senior $0\%$.
- **Adverse ($8\%$ loss / ₹20.9 cr):** Equity loses $80\%$; Mezz $0\%$; Senior $0\%$.
- **Severe ($18\%$ loss / ₹47.1 cr):** Equity **wiped out ($100\%$)**; Mezz loses **$53.3\%$** (₹20.9 cr); Senior still **$0\%$**!
- **Senior Threshold ($25\%$ / ₹65.3 cr):** Equity & Mezz both wiped out; Senior starts taking losses strictly above $25\%$.
- *Structuring trade-off:* Pushing Senior from $75\%$ to $85\%$ saves coupon cost ($8\%$ vs. $11.5\%$), *but* shrinks the shield to $15\%$, exposing Senior to losses in the $18\%$ Severe Case!

## Experiential Lab: XGBoost Tranche Loss Estimator ($6{,}000$ Deals)

Training separate `XGBRegressor` models (75/25 split) on **6,000 simulated whole deals** (8 inputs: `pool_size_cr`, `avg_bureau_score`, `avg_ltv_pct` [**LTV** = Loan-to-Value ratio; higher LTV = thinner collateral cushion = higher LGD], tranche shares, `reserve_fund_pct`, `asset_correlation`) to predict Monte Carlo Senior and Mezzanine loss % reveals three sharp ML lessons:

1. **Zero-Inflation Breaks $R^2$:** Senior loss $>0$ in only **$4.5\%$** of deals ($95.5\%$ are $0\%$!); Mezz loss $>0$ in **$21.2\%$**. On the test set, Senior gets low MAE (**$1.28\text{ pp}$** [percentage points]) yet **negative $R^2 = -0.1331$** (Mezz: $R^2 = 0.0264$, MAE $13.96\text{ pp}$) because squared errors on the rare $4.5\%$ tail spikes dwarf tiny overall variance! $\implies$ **Use ML surrogates ONLY for fast first-pass screening, never to replace Monte Carlo!**
2. **Feature Importance Matches Waterfall Physics:**
   - For **Senior**, the two cushions below it (`equity_tranche_pct` $= 0.156$, `mezzanine_tranche_pct` $= 0.145$) rank **#1 and #2**.
   - For **Mezzanine**, `equity_tranche_pct` stays **#1 ($0.178$)**, `reserve_fund_pct` jumps to **#2 ($0.145$)**, and `mezzanine_tranche_pct` drops to **#8 ($0.089$)**—because Mezzanine cannot shield itself! (`reserve_fund_pct` beats `asset_correlation` on *both* tranches!)
3. **Cliff-Edge Buffering & Extrapolation Risk:** Sweeping Senior share from $65\%$ to $85\%$ (with $15\%$ Mezz) keeps predicted Senior loss near $0\%$ through $75\%$, then spikes sharply at **$75\%$–$77\%$** ($0.42\% \to 1.50\%$ at $79\%$; slight dips at $81\%$–$85\%$ are tree noise violating waterfall physics!). Structurers stay safely left of the cliff (**$67\%$–$71\%$ Senior**) and re-check with full Monte Carlo. For out-of-domain deals (e.g., `pool_size = 5,000 cr` or **subprime** `bureau_score = 550`), trees clamp at boundary leaves and understate losses $\implies$ **fall back to Monte Carlo!**

---

# Quick Exam Cheat Sheet

## Plain-English Word List

| Term | Simple Meaning |
| :--- | :--- |
| **Buy-and-Hold vs. Active CRT** | Keeping loans to maturity (traps cash/capital) vs. actively transferring risk via sales, derivatives, or securitisation. |
| **Syndication / Novation / Participation** | Pre-funding multi-bank split / post-funding clean legal transfer (needs consent) / silent cash-flow sale (keeps client!). |
| **CDS / TRS / Loan Portfolio Swap** | Pure default insurance (pays on credit event) / swaps *total* return + market value swings / two banks swapping loan baskets. |
| **CLN / Synthetic CDO** | Cash bond whose payout drops on default (no counterparty risk) / tranches referencing CDS instead of cash loans. |
| **SPV / True Sale / Bankruptcy Remoteness** | Standalone legal entity holding pooled loans / full legal ownership transfer off bank books / bank creditors can't touch SPV loans. |
| **Without Recourse / Servicing Fee** | Investors (not originator) absorb pool defaults / fee (e.g., $25\text{ bps}$) paid to bank for collecting borrower payments. |
| **ABS vs. MBS vs. CDO/CLO** | Bonds backed by retail non-mortgage loans / home mortgages / lumpy, heterogeneous corporate debt/loans. |
| **Tranching / Attachment & Detachment** | Slicing one pool into Senior, Mezzanine, Equity / loss point where a tranche starts getting hit vs. gets $100\%$ wiped out. |
| **Credit Enhancement (Internal / External)** | Protections for Senior bonds: Over-Collateralisation (OC), Subordination, Reserve Funds / third-party Letter of Credit (LoC). |
| **Balance Sheet vs. Arbitrage CDO** | Securitising bank's *own* loans (gives capital relief!) vs. repackaging open-market bonds for spread (ZERO capital relief!). |
| **HHI / Correlation Breakdown** | Concentration score ($\sum w_i^2$) / crisis correlation spike ($\rho: 0.10\to 0.60$) that breaks diversification! |
| **LTV / Zero-Inflation / Subprime** | Loan $\div$ Collateral Value / $95.5\%$ of Senior losses $= 0$ (making $R^2$ negative!) / high-default low-score borrowers. |

## How to Answer Typical Subjective Exam Questions

1. **"Compare syndication, novation, participation, credit derivatives, and securitisation—when should a bank use each?"** — Use the decision tree: **syndication** for one huge pre-funded loan (arrangement fee); **novation** for full legal exit (needs borrower consent); **participation** for fast transfer keeping client exclusivity (e.g., NBFC co-lending); **credit derivatives (CDS/TRS/portfolio swap)** when relationship value & concentration are *both high* ($2\times 2$ matrix); **securitisation** for thousands of homogeneous retail loans (ABS) or lumpy corporate pools (CDO).
2. **"Explain true sale, bankruptcy remoteness, non-recourse transfer, and the cash-flow vs. loss waterfall in securitisation."** — Show the 3-node setup (Originator $\to$ SPV $\to$ Investors): true sale derecognises loans and isolates them from bank insolvency (letting a BBB bank issue AAA bonds), while non-recourse puts losses on investors. Contrast **top-down cash flow** (Servicer $\to$ Senior $\to$ Mezz $\to$ Equity) with **bottom-up loss absorption** (OC $\to$ Equity $\to$ LoC/Reserve $\to$ Mezz $\to$ Senior), citing **Conservation of Total Pool Risk** ($L_E + L_M + L_S = L$).
3. **"Does securitisation always grant regulatory capital relief and eliminate risk? Address the three classic fallacies."** — **No!** Bust all 3 fallacies: (1) Tranching *redistributes* risk, never deletes it; (2) retaining the **first-loss Equity tranche** or providing guarantees causes regulators to **deny capital relief**, and **Arbitrage CDOs** give zero relief (unlike Balance Sheet CDOs—cite the ₹30,000 cr example releasing ₹1,368.5 cr capital!); (3) **correlation spikes** in crises (2008 GFC; 40-sector $\rho: 0.10 \to 0.60$ doubling dispersion) break pooling/diversification. Mention **moral hazard**.
4. **"How does a bank combine Hold, Diversify, Sell, and Hedge across its portfolio?"** — Draw the **$2\times 2$ Matrix** (`Relationship Value` $\times$ `Concentration Risk`): Hold (high rel, low conc), Hedge via CDS/TRS (high rel, high conc), Diversify/routine sales (low rel, low conc), Securitise/sell outright (low rel, high conc). Explain $\text{HHI}$ and why urgent single-sector exposure (USD 300M example) requires active transfer immediately + diversification over time.
5. **"Why did the XGBoost Senior tranche loss model get negative $R^2 = -0.1331$ despite low MAE ($1.28\text{ pp}$), and how should structurers use it safely?"** — Explain **zero-inflation** ($95.5\%$ of Senior deals have $0\%$ loss; rare $4.5\%$ tail errors blow up squared residuals vs. tiny variance). Show how feature importance confirms waterfall physics (Equity & Mezz rank #1–#2 for Senior; Mezz drops to #8 for itself while Reserve Fund hits #2). Use ML only for **first-pass grid screening**, buffer safely left of the $75\%$–$77\%$ loss cliff (e.g., $67\%$–$71\%$ Senior), and **fall back to full Monte Carlo** for final validation and out-of-domain (subprime/giant) deals!
