> [!info] Beginner-Friendly Lean Notes
> **What This Week Answers:** How does a bank price credit risk upfront, classify unpaid loans objectively once they cross 90 days, handle provisioning and write-off tax shields without breaking its **Capital Adequacy Ratio (CAR)**, and use machine learning to spot hidden bad loans before a central-bank audit?
> **Read Time:** ~10 min | **Full Detailed Notes:** [Open Original Note](<../../Trimester 4/Financial Risk Analytics/Week 3 - Management of Credit Risk I.md>)
> *(Currency key: **₹** = Indian Rupees; 1 lakh = 100,000; 1 crore = 100 lakh = 10 million.)*

# The Big Picture: Inside the Bank's Daily Loan-Book Kitchen

Week 2 zoomed out to global Basel safety shields. **Week 3 steps inside the bank's daily loan operations**—tracing what happens from the moment a loan is priced to the moment a regulator arrives to inspect hidden defaults.

First, we map how credit risk is priced and where defaults really come from (`3.1`) → next, we see how **RBI's IRAC** rules objectively label overdue loans as **NPAs** and stop fake interest income (`3.2`) → then we trace how **provisions**, **write-off tax shields**, and rising risk weights squeeze a bank's **CAR** (`3.3`) → finally, we build an **unsupervised autoencoder** to catch disguised bad loans before a central-bank **Asset Quality Review (AQR)** (`3.4`).

```mermaid
flowchart LR
    A["Loan Turns NPA (>90 Days)"] --> B["Accrual Stops + Interest Reversed"]
    B --> C["Tax-Inefficient Provisions Cut PAT"]
    C --> D["Tier 1 Shrinks + RWA Jumps (Dual Squeeze!)"]
    D --> E["CAR Falls -> PCA Curbs / Costlier Funding"]
```

---

# 3.1 Understanding Credit Risk, Pricing & Five Root Causes

Credit risk management runs as a continuous **3-step loop**: **Identify (mark)** $\to$ **Quantify (measure)** $\to$ **Manage**. Formally, **credit risk** is the chance that a borrower or **counterparty** (the other side of a financial contract) fails to pay as promised. It shows up on the **balance sheet** (loans, **corporate bonds**) *and* **off-balance-sheet** (**financial guarantees**, trade **letters of credit [LCs]** where an importer's bank promises to pay an overseas exporter, and **derivatives**). The goal is **NOT zero risk** (that earns zero interest!), but **maximizing risk-adjusted return** inside safe limits.

## Asymmetric Payoffs, Expected Loss (EL) & Unexpected Loss (UL)

Lending has a brutal **one-sided payoff** (exact opposite of buying stocks): if everything goes great, you only earn fixed interest; if things fail, you can lose **$100\%$ of the principal**! At a $2\%$ annual net profit margin (₹2 lakh profit per ₹1 crore lent), **one full ₹1 crore default wipes out the profits of 50 good loans!** *(Word check: **profit margin** = net earnings per rupee lent; **collateral margin** = extra asset safety buffer, e.g., lending ₹75 against ₹100 gold = $25\%$ buffer.)*

During **underwriting** (pre-loan screening), banks split future losses into two parts:
1. **Expected Loss (EL) — Predictable average yearly loss:** Treated like a normal operating cost, priced directly into the loan interest rate, and covered by routine **provisions** (profit set aside for expected losses):
   $$
   \text{EL} = \text{PD} \times \text{EAD} \times \text{LGD}
   $$
   - **PD** (*Probability of Default*): Chance the *borrower* defaults within 1 year (e.g., Indian **CIBIL** scores drive **risk-based pricing** via a **risk premium / credit spread**: $8.60\%$ for $\ge 750$, $8.70\%$ for $740\text{–}750$, and $+1.65\%$ extra for $550\text{–}649$).
   - **EAD** (*Exposure at Default*): Rupee balance owed when default hits (predictable on fixed **amortizing term loans**, uncertain on **revolving credit cards/overdrafts** where struggling clients drain unused limits first!).
   - **LGD** (*Loss Given Default* = $1 - \text{Recovery Rate}$): Fraction lost after selling collateral and legal recovery. Because **PD belongs to the borrower** while **LGD belongs to the loan structure**, two loans to the *same* borrower (one secured by property, one unsecured) have very different ELs and interest rates! *(Word check: **credit spread** = risk markup added to a loan rate, OR extra yield bond investors demand—when spreads "widen," bond prices fall!)*
2. **Unexpected Loss (UL) — Rare crisis tail spikes above EL:** Credit losses follow a **heavily right-skewed curve** (mostly tiny losses, rare huge recession crashes). You can't charge recession-crash rates in normal times, so **UL is absorbed by the bank's equity capital!** *(Example: If $\text{EL} = \text{₹}40\text{ cr}$ and actual losses hit ₹120 cr, provisions cover ₹40 cr and **equity capital** absorbs the extra ₹80 cr—which is why loan rates also need a profit margin for **capital accretion** [retaining earnings]!)*

**Worked Pricing Example:** A bank lends ₹1,000 cr ($\text{EAD}$) with $1\%$ $\text{PD}$ and $50\%$ recovery ($\text{LGD} = 50\%$):
- $\text{EL} = 0.01 \times 1{,}000 \times 0.50 = \mathbf{\text{₹}5\text{ cr/yr}}$ ($0.50\%$ of exposure).
- If deposits cost $7\%$ and operating overhead is $3\%$ ($10\%$ break-even base rate), adding the $0.50\%$ EL spread sets the loan rate at **$10.50\%$** (₹105 cr revenue = ₹70 cr depositors + ₹30 cr overheads + ₹5 cr EL!).
- *Capital efficiency trade-off:* Under Standardised risk weights (FD/gold $\approx 0\%$, homes $25\%\text{–}75\%$, AAA $20\%$, BBB/unrated $100\%$), a bank can lend **$5\times$ more** to AAA firms than BBB firms on the same capital—but AAA interest spreads are much thinner!

## Portfolio Risk, 7 Credit Risk Types & Bank Books

While **EL adds linearly**, **portfolio UL does NOT** because of three portfolio forces:
- **Default Correlation:** Borrowers failing together (stays low in good times, **spikes in recessions** right when you need diversification!).
- **Credit Migration (Transition) Risk:** A rating downgrade (e.g., BBB $\to$ BB) widens market spreads and drops a bond's **market value** (resale price) immediately—even before any missed payment (while ledger **book value** stays unchanged)!
- **Concentration Risk:** Putting too many eggs in one borrower, corporate group, industry, or region.

**The Seven Types of Credit Risk:**

| Risk Type | Plain-English Meaning |
| :--- | :--- |
| **1. Default Risk** | Borrower fails to pay scheduled principal or interest on time. |
| **2. Counterparty Risk** | Other party in a derivative, swap, or foreign-exchange (**FX**) contract defaults before it ends. |
| **3. Settlement Risk** | You send your payment leg first, and the other side fails before sending theirs (e.g., across time zones). |
| **4. Concentration Risk** | Too much exposure to one borrower, group, industry, or region. |
| **5. Credit Spread / Migration Risk** | Downgrade or worsening reputation widens spreads and cuts resale value without immediate default. |
| **6. Country / Sovereign Risk** | Foreign political chaos or currency freezes block willing borrowers from sending foreign-currency payments. |
| **7. Liquidity Risk in Credit** | Can't sell or hedge a loan/bond quickly in a thin **secondary market** (resale market). |

**Where Credit Risk Lives Across a Bank's Three Books:**
1. **Banking Book (On-Balance Sheet):** Loans, investment bonds, trade **acceptances / bills of exchange** (short-term written trade payment promises), and inter-bank loans held to maturity.
2. **Off-Balance Sheet Commitments:** Guarantees, LCs, **underwriting commitments** (promises to buy unsold client bonds/shares), undrawn credit lines.
3. **Trading Book:** Marketable FX, futures, **interest rate swaps** (swapping fixed for floating rates), and **options**—revalued daily at **mark-to-market (MTM)** (current market close-out price). **Key rule:** Counterparty default hurts the bank ONLY when the derivative's MTM is **positive** (they owe *us* net value!).

**Governance & Origination:** Managed across **3 tiers** (**Individual** [covenants + **perfecting collateral**, i.e., finishing legal/lien filings so court priority holds] $\to$ **Portfolio** $\to$ **Systemic** central-bank caps) via a **6-step workflow**: `(1) Estimate PD → (2) Find EAD → (3) Assess LGD → (4) Price EL → (5) Check concentration caps → (6) Allocate equity for UL`.

## Five Root Sources of Credit Risk (Why Loans Really Fail)

A **Non-Performing Loan (NPL)** is a late symptom, not the disease. Creditworthiness requires both **ability to pay** (cash flow) and **willingness to pay** (integrity), driven by **five interacting dimensions**:
1. **Borrower-Related (drives PD):** Weak **operating cash flow**, high **leverage** (debt vs. equity), shrinking profit margins, thin net worth; weak management/**corporate governance**, single-customer reliance, or **diversion of funds**.
2. **Transaction-Related (100% in bank's control — drives LGD):** Broken legal titles blocking **foreclosure** (seizing/selling collateral), illiquid collateral, mismatched repayment schedules, sloppy **due diligence**, or ignoring post-disbursal **Early Warning Signals (EWS)**.
3. **Industry / Sector-Level:** **Cyclical sectors** (real estate, textiles) swing wildly vs. **defensive** essentials; sudden tax/environmental rule shifts. Capped via **Sector Concentration Ratio** $= \text{Sector Exposure} / \text{Total Portfolio}$.
4. **Macroeconomic / External:** Recessions, rate hikes, tariffs, **"black swan"** shocks (pandemics/wars), and **two-sided exchange-rate shocks**:
   - *Rupee weakens* (USD 1 rises ₹80 $\to$ ₹92): crushes domestic firms with unhedged USD debt (USD 1M jumps ₹8.0 cr $\to$ ₹9.2 cr!).
   - *Rupee strengthens* (USD 1 drops ₹85 $\to$ ₹72): squeezes **exporters** (USD 10 earns only ₹720 instead of ₹850 against fixed rupee wages!).
5. **Off-Balance Sheet:** **Non-funded** guarantees/LCs **crystallize** into real funded cash payouts when clients fail!

> [!warning] Golden Rule: Collateral NEVER Replaces Cash Flow!
> **Operating cash flow is the primary repayment source; collateral is only a backup.** Foreclosure is slow and costly—and during recessions, collateral prices crash right when defaults spike!

**Case Study — Compounding Risk in a USD 5M Textile Exporter Default:** Thin $5\%$ profit margins + high $3.5\times$ **Total Debt-to-EBITDA** *(EBITDA = pre-debt, pre-tax operating cash proxy; $3.5\times$ means 3.5 years of raw earnings just to cover debt)* (**Borrower**) + *cancellable* export orders and *specialized* textile inventory collateral (**Transaction**) + cyclical FX-sensitive sector (**Sector**) + $15\%$ domestic currency appreciation (**Macro**). Foreign buyers cancel orders, thin margins turn negative, and specialized stock sells for pennies ($\text{LGD} \to 100\%$) $\to$ near-total USD 5M loss!

*Fraud & Operational Controls:* Pre-disbursal checklists, automated EWS dashboards, and anti-**malafide intent** (deliberate fraud/collusion) rules: **two random independent valuers** on large collateral, **two independent rating-agency viability reviews** before big corporate restructurings, and sharing fraud tactics (**modus operandi**) across banks via the **Indian Banks' Association (IBA)**.

---

# 3.2 Loan Classification & Impairment (RBI IRAC & IFRS 9)

Leaving bad-loan labels to bank discretion invites **window-dressing** (hiding rotten loans to fake profits). RBI's **IRAC Norms** (*Income Recognition, Asset Classification, and Provisioning*)—aligned with global **IFRS** and **Ind AS** (**impaired assets**)—set strict calendar triggers acting as a **master switch** controlling **(1) income recognition**, **(2) provisioning**, and **(3) CAR**.

## Standard Assets, SMAs & Objective NPA Triggers

- **Standard Asset:** Performing normally (still carries a small **general provision** for hidden latent risk).
- **Special Mention Accounts (SMAs — 90-Day Early Warning Runway inside Standard Assets):**
  - **SMA-0** ($1\text{–}30$ days overdue): First alert; contact borrower.
  - **SMA-1** ($31\text{–}60$ days): Persistent delay; intense cash-flow check.
  - **SMA-2** ($61\text{–}90$ days): Final pre-NPA rescue/restructuring window.
- **Non-Performing Asset (NPA) — Product-Specific Triggers:**
  1. **Term Loans & Bills Purchased/Discounted:** Interest or principal overdue **$>90$ days**.
  2. **Overdraft (OD) / Cash Credit (CC):** **"Out of order" for $>90$ days** (balance stays past sanctioned limit/**drawing power**, or deposited *credits* don't cover interest *debited*).
  3. **Agricultural Crop Loans:** Overdue **2 crop seasons** (short-duration) or **1 crop season** (long-duration).

**Two Must-Know Calendar Rules (Worked Examples):**
1. **Entire Loan Turns NPA:** A ₹5 cr term loan misses its March 31 ₹15L interest installment $\to$ Apr 30 (30d), May 31 (61d), Jun 29 (90d), **Jun 30 / Jul 1 ($>90$d)**: the **entire ₹5 cr principal** (not just ₹15L!) turns NPA!
2. **Partial Payment Trap:** Paying ₹50,000 of an overdue ₹1,00,000 installment on Day 75 does **NOT reset the 90-day clock!** Only paying **$100\%$ of overdue dues** cures the account!

## Accrual-to-Cash Shift, Shadow Ledger & NPA Tiers

When a loan turns NPA, **accrual accounting stops immediately**: interest switches to strict **cash basis** (counted ONLY when real cash arrives), and **all previously accrued unrealized interest is reversed** out of profit (e.g., ₹3L accrued during Jan–Mar SMA on a ₹1 cr $12\%$ loan is reversed on April 1).

To protect legal claims without faking P&L profits, the bank moves billing to an off-P&L **shadow (subsidiary) ledger** tracking unpaid principal, normal/**compound interest** (interest on unpaid interest), and legal/auction fees while seizing collateral under India's **SARFAESI Act** (allowing secured banks to seize & auction property without waiting years in civil court). If an auction fetches ₹1.20 cr against ₹1.00 cr of total shadow-ledger dues, the bank keeps ₹1.00 cr and **legally refunds the ₹20 lakh surplus** to the borrower!

> [!warning] Three Classic NPA Myths (All FALSE!)
> 1. *"Government-guaranteed loans can't turn NPA."* **False!** They still turn NPA past 90 days, stop accrual, and reverse unrealized interest; guarantees reduce *provisioning*, not NPA status!
> 2. *"Banks can pause the 90-day clock while negotiating restructuring."* **False!** The 90-day trigger is automatic and non-negotiable.
> 3. *"NPAs earn zero income."* **False!** NPAs recognize interest strictly on a **cash basis** whenever actual cash arrives.

**Three Progressive NPA Tiers (Automatic Aging vs. Formal Finding):**
- **Substandard:** NPA for **$\le 12$ months** (illustrative ~70% recovery).
- **Doubtful:** Stuck in Substandard for **$>12$ months** — splits by *time inside Doubtful*:
  - **D1 ($\le 1$ yr in Doubtful):** Months 13–24 as NPA (Year 2).
  - **D2 ($1\text{–}3$ yrs in Doubtful):** Months 25–48 as NPA (Years 3–4).
  - **D3 ($>3$ yrs in Doubtful):** Beyond Year 4 as NPA.
- **Loss Asset:** Formally declared uncollectible by **bank, auditors, or RBI** (no longer a **bankable asset** despite tiny **salvage value**). *Unlike automatic calendar aging from Substandard $\to$ D3, Loss requires formal identification—and can happen immediately on fraud or huge collateral overvaluation!* *(Example: A ₹10 cr loan turning NPA on Apr 1, 2023 ages automatically: Substandard [2023–24] $\to$ D1 [2024–25] $\to$ D2 [2025–27] $\to$ D3 [Apr 2027+] until formally tagged Loss.)*

**Global Alignment (Basel III / IFRS 9 3-Stage Model):**
- **Stage 1** (low risk) $\leftrightarrow$ **Standard Assets** | **Stage 2** (significant risk jump — *forward-looking even before missed payments!*) $\leftrightarrow$ **SMA / Early Substandard** | **Stage 3** (credit-impaired) $\leftrightarrow$ **Doubtful (D1–D3) & Loss** *(international tiers also track **charge-offs** [write-offs] and **partially charged-off** loans)*.

---

# 3.3 Provisioning, Write-Off Tax Shields & the CAR Dual Squeeze

## Escalating Provisioning Rules & PCR

A **loan loss provision** charges expected bad-loan losses against today's profit so the bank doesn't pay out fake profits as **dividends**. Crucially, booking a provision causes **ZERO cash outflow**: on the P&L it lowers net profit & Retained Earnings (Equity), and on the Balance Sheet it adds to **Accumulated Provisions** (a contra-asset shrinking Net Loans).

| Asset Category | Condition | RBI Minimum Provision | Key Rule |
| :--- | :--- | :---: | :--- |
| **Standard** | Agri & SME / General / Commercial Real Estate | **$0.25\%$ / $0.40\%$ / $1.00\%$** | Held as **contingent provisions** — **NOT** deducted from GNPA to get Net NPA! |
| **SMA (0–2)** | $1\text{–}90$ days overdue | **$0\%$ NPA-specific** | Still Standard; no extra NPA reserve yet |
| **Substandard** | Secured / Unsecured / Escrow Infrastructure | **$15\%$ / $25\%$ / $20\%$** | Unsecured if **realizable security $\le 10\%$**; **escrow** ring-fences infra cash flows |
| **Doubtful** | **Unsecured portion** (always!) | **$100\%$** | Split loan into unsecured ($100\%$) + secured slices! |
| **Doubtful** | **Secured portion:** D1 / D2 / D3 | **$25\%$ / $40\%$ / $100\%$** | E.g., ₹100L D1 with ₹60L security = $100\%(40) + 25\%(60) = \mathbf{\text{₹}55\text{L}}$ |
| **Loss** | Identified uncollectible / fraud | **$100\%$** (or write off) | Full loss recognized immediately |

*Worked Sequential Example (₹1 cr fully secured housing loan):* **Cumulative** vs. **Incremental** P&L charges: Substandard ₹15L (**+₹15L**) $\to$ D1 ₹25L (**+₹10L**) $\to$ D2 ₹40L (**+₹15L**) $\to$ D3 ₹100L (**+₹60L**) — total charges = ₹100L!

- **Floating Provisions:** Voluntary boom-time cushions; **banned from earnings smoothing**; usable *only* in systemic crises with Board + RBI sign-off.
- **Accelerated Provisioning:** Punitive step-up charged when RBI catches concealed stress or **evergreening** (giving fresh top-up loans right before Day 90 so the borrower pays old interest with the bank's own cash!).
- **Provisioning Coverage Ratio (PCR — RBI minimum $\ge 70\%$):** Countercyclical safety cushion (excludes Standard contingent provisions!):
  $$
  \text{PCR} = \frac{\text{Specific Provisions} + \text{Floating Provisions}}{\text{Gross NPAs}} \times 100\% \ge 70\%
  $$
  *(Bank Z Check: ₹700 cr specific + ₹50 cr floating on ₹1,000 cr GNPA $\to \text{PCR} = 750/1{,}000 = \mathbf{75\%} \ge 70\%$ — compliant!)*

## Write-Offs vs. Waivers & The Huge Tax Shield

- **Write-Off $\neq$ Loan Waiver!** A **waiver** legally cancels the debt; a **write-off** only cleans the balance sheet while moving the claim into an off-balance-sheet **memorandum recovery pool** (borrower still legally owes $100\%$, CIBIL stays flagged, and later cash collections enter taxable **Other Income**).
  - *Already $100\%$-provisioned loan:* Writing off ₹10 cr shrinks Gross Loans & Accumulated Provisions by ₹10 cr each — **zero extra P&L hit**, lowers headline Gross NPA!
  - *Unprovisioned direct write-off:* Hits P&L directly for ₹10 cr.
- **The Tax Asymmetry (Exam Favorite!):** Tax rules view provisions as guesses, so **NPA provisions are NOT tax-deductible**, whereas **qualifying loan write-offs ARE tax-deductible**, creating a real cash **tax shield**:
  $$
  \text{Tax Shield} = \text{Write-Off} \times \text{Tax Rate}
  $$
  *(Guardrails stopping premature Day-91 tax-harvesting write-offs: Income Tax statutory limits + RBI/auditor proof of uncollectibility!)*

**Worked Tax Example (Bank Y: ₹500 cr Operating Profit, $30\%$ Tax Rate, ₹250 cr NPA Hit):**

| Line Item (₹ crore) | Baseline (No NPA) | Option 1: ₹250 cr Provision | Option 2: ₹200 cr Provision + ₹50 cr Write-Off |
| :--- | :---: | :---: | :---: |
| **Profit Before Tax (PBT)** | $500$ | $250$ | $250$ |
| **Taxable Income** *(Provisions added back!)* | $500$ | $500$ | $500 - 50 = \mathbf{450}$ |
| **Corporate Tax ($30\%$)** | $(150)$ | $(150)$ *(effective $60\%$!)* | **$(135)$** *(saves ₹15 cr!)* |
| **Profit After Tax (PAT)** | **$350$** | **$100$** *(down $71.4\%$!)* | **$115$** *(+₹15 cr core equity saved!)* |

## Financial Statement Ripple & The CAR Dual Squeeze

Because **customer deposits stay fixed**, losses hit owners' equity hard! On a ₹100 cr bank (₹90 cr deposits, ₹10 cr equity), a ₹0.5 cr interest reversal + ₹2.0 cr provision ($2.5\%$ asset drop) wipes out **$25\%$ of equity** (₹10 cr $\to$ ₹7.5 cr)!

**Gross vs. Net Asset Quality Ratios:**
$$
\text{Net NPA} = \text{Gross NPA} - \text{NPA Provisions}, \qquad \text{Gross NPA Ratio} = \frac{\text{Gross NPA}}{\text{Gross Advances}}, \qquad \text{Net NPA Ratio} = \frac{\text{Net NPA}}{\text{Gross Advances} - \text{NPA Provisions}}
$$
*Worked Check (Bank Y — ₹10,000 cr Gross Advances, ₹500 cr GNPA, ₹300 cr Provisions):* Net NPA = **₹200 cr**, Net Advances = **₹9,700 cr**, **GNPA Ratio = $5.00\%$**, **NNPA Ratio = $200/9{,}700 = 2.06\%$**.

**The CAR Dual Squeeze (Worked Example):** NPAs hit $\text{CAR} = \text{Capital} / \text{RWA}$ from **both sides at once**:
- Starting Tier 1 = ₹1,000 cr, RWA = ₹10,000 cr $\to \text{CAR} = \mathbf{10.00\%}$.
- ₹150 cr provisioning charge cuts **numerator** to ₹850 cr ($-150\text{ bps}$), while higher risk weights on bad loans inflate **denominator** to ₹10,500 cr ($-40\text{ bps}$) $\to \text{CAR}_{\text{post}} = 850/10{,}500 = \mathbf{8.10\%}$ (**$-190\text{ bps}$ crash**, just $10\text{ bps}$ above the $8\%$ global floor!).

Low CAR forces banks to freeze lending, buy govt bonds, **securitize** (pool & sell) loans, or sell discounted shares—and triggers RBI **PCA** curbs. Outside, rating downgrades make **wholesale funding** costlier, squeezing **Net Interest Margin (NIM)** and feeding a **macro slowdown loop**.

> [!warning] Two Provisioning Myths (All FALSE!)
> 1. *"Provisioning is just a harmless paper entry."* **False!** It shrinks retained earnings & Tier 1 rupee-for-rupee, crashing CAR and raising borrowing costs!
> 2. *"$100\%$ PCR means the bank was unharmed."* **False!** It only means no *future* surprises on current NPAs—reaching $100\%$ confirms equity was *already burned*!

*(4-Step Executive NPA Playbook: track GNPA & NNPA $\to$ forecast tax-inefficient P&L $\to$ stress-test CAR both sides $\to$ write off truly dead loans to capture the tax shield.)*

---

# 3.4 Applied Lab: Catching Disguised Stress Before an AQR

Harsh NPA penalties tempt weak banks into **forbearance** (endless schedule extensions) and **evergreening**—which created India's **Twin Balance Sheet Problem** (debt-choked corporations + NPA-choked banks). Central banks break this cycle via an **Asset Quality Review (AQR)**: deep audits checking borrower cash flows directly, cross-checking shared borrowers across banks, exposing hidden evergreening, and forcing catch-up provisions.

## Unsupervised Autoencoder Workflow (`corporate_financials_preaqr.csv`)

We score $N = 500$ firms across **6 financial ratios**—scoring **ONLY** borrowers currently labeled `"Standard"` (`pre_aqr_classification`):
1. `ebitda_margin` (operating profit cushion)
2. `debt_to_ebitda` (overall debt load)
3. `interest_coverage` ($\text{EBIT}/\text{Interest}$ — **$\le 1\times$ screams evergreening!**)
4. `current_ratio` (short-term liquidity)
5. `revenue_growth` (top-line sales momentum)
6. `promoter_pledge_pct` (% of founding owners' shares pledged as loan collateral — signals cash desperation & forced-sale risk!)

**Why Unsupervised (Not Supervised)?** Before a bank's *first* AQR: **(1) ground truth (`post_aqr_classification`) doesn't exist yet**, and **(2) internal `pre_aqr` tags are contaminated by the very evergreening we want to expose!** Assuming most `"Standard"` firms are genuinely healthy, an **autoencoder** learns the normal 6-ratio blueprint and flags weird mismatches via **MSE reconstruction error**:
$$
\text{Reconstruction Error}_i = \frac{1}{p} \sum_{j=1}^{p} \left(x_{ij}^{\text{scaled}} - \hat{x}_{ij}^{\text{scaled}}\right)^2
$$

**4-Step `scikit-learn` Pipeline & Two Critical Rules:**
1. Filter strictly to `pre_aqr_classification == "Standard"`.
2. Apply **`StandardScaler`** (so wide-range `promoter_pledge_pct` $[0,100]$ doesn't drown out small `current_ratio` $[0.5,3]$ in MSE!).
3. Train **`MLPRegressor(hidden_layer_sizes=(4,), activation="tanh", alpha=1e-3)`** mapping scaled inputs back to themselves through a **compressed $h = 4 < p = 6$ bottleneck**.
4. Score **in-sample** MSE across the same `"Standard"` pool to rank audit priority.

- **Rule 1 (Must Compress, $h < p$):** If you set `hidden_layer_sizes=(6,)`, the network learns a lazy copy (**identity mapping**, $\hat{\mathbf{x}} \approx \mathbf{x}$) with near-zero error for *everyone*, ruining anomaly detection!
- **Rule 2 (Human Triage Only):** MSE is **two-sided**—super-healthy zero-debt superstars also look unusual! Always send high-MSE accounts to **human forensic review**, never auto-downgrade!

**Post-Hoc Validation & Single-Ratio Benchmark:** Evaluated against `reclassified_at_aqr` via **ROC-AUC**, **Top-Decile Lift** (downgrade rate in top $10\%$ vs. bottom $90\%$), and density histograms—then benchmarked against simply sorting by **`debt_to_ebitda`**. *Key insight:* If one factor (like raw leverage) drives hidden stress, a simple ratio can match or beat the autoencoder; the autoencoder adds real value when sneaky distress hides across *multiple* moderately distorted ratios at once!

---

# Quick Exam Cheat Sheet

## Plain-English Word List

| Term | Simple Meaning |
| :--- | :--- |
| **Expected vs. Unexpected Loss** | Average predictable loss ($\text{PD}\times\text{EAD}\times\text{LGD}$, covered by pricing/provisions) vs. crisis tail spikes (covered by **equity**). |
| **Credit Migration / MTM** | Downgrade cutting bond resale price before default / daily **mark-to-market** value (default hurts when MTM $> 0$). |
| **5 Risk Sources** | Borrower (PD), Transaction (LGD — bank-controlled!), Sector, Macro (FX asymmetry!), Off-Balance Sheet (crystallization). |
| **IRAC & Shadow Ledger** | RBI objective 90-day NPA rules / off-P&L ledger tracking legal dues & SARFAESI auction costs without faking profit. |
| **SARFAESI Act** | Indian law letting secured banks seize & auction collateral directly without years of civil-court delay. |
| **Substandard / D1–D3 / Loss** | NPA $\le 12$m / Doubtful ($\le 1$yr, $1\text{–}3$yrs, $>3$yrs in Doubtful) / formally identified uncollectible asset. |
| **Floating / Accelerated Prov.** | Voluntary boom buffer (crisis-only, no smoothing) / punitive RBI penalty for hiding stress or evergreening. |
| **PCR ($\ge 70\%$)** | $(\text{Specific} + \text{Floating Provisions}) \div \text{Gross NPAs}$ — excludes Standard contingent provisions! |
| **Write-Off Tax Shield** | Write-offs (unlike NPA provisions!) are tax-deductible, saving $\text{Write-Off} \times \text{Tax Rate}$ in cash taxes! |
| **CAR Dual Squeeze** | NPAs shrink Tier 1 (numerator) AND swell RWA (denominator) at the exact same time. |
| **Twin Balance Sheet & AQR** | Over-indebted firms + NPA-choked banks / central-bank deep audit exposing forbearance & evergreening. |
| **Autoencoder Bottleneck ($h<p$)** | Neural net compressing 6 ratios into 4 to learn normal structure; high MSE flags multivariate anomalies for human audit. |

## How to Answer Typical Subjective Exam Questions

1. **"Explain asymmetric lending payoffs, Expected vs. Unexpected Loss, and how five credit risk sources compound."** — Show capped interest upside vs. $100\%$ principal loss (1 full default = 50 good loans at $2\%$ margin). Contrast **EL** ($\text{PD}\times\text{EAD}\times\text{LGD}$ in spreads/provisions; ₹1,000 cr example $\to 10.50\%$ rate) vs. **UL** (right-skewed tail in equity). Map all 5 sources (stress **cash flow $>$ collateral** & FX asymmetry) using the **USD 5M textile exporter** case study.
2. **"Explain RBI's 90-day NPA triggers, partial-payment rule, cash-basis switch, and progressive impairment tiers."** — Give triggers (Term/Bills $>90$d, OD/CC out of order $>90$d, Crop 2 short/1 long), prove partial payment on Day 75 doesn't reset the clock, explain accrual-to-cash shift + interest reversal + **shadow ledger/SARFAESI**, trace automatic aging (**Substandard $\to$ D1 $\to$ D2 $\to$ D3**) vs. formal **Loss** identification, and map to **IFRS 9 Stages 1–3**.
3. **"Compare loan provisions vs. write-offs—including legal liability, tax asymmetry, and impact on Bank Y's PAT."** — Stress **Write-off $\neq$ Waiver** (legal claim stays alive in memorandum pool; recoveries = taxable Other Income). Prove **provisions are NOT tax-deductible** while **write-offs ARE** using **Bank Y** (₹500 cr profit, $30\%$ tax: ₹250 cr provision gives ₹100 cr PAT vs. ₹200 cr prov + ₹50 cr write-off gives ₹115 cr PAT via **₹15 cr tax shield**!), and note the two anti-abuse tax/RBI guardrails.
4. **"How do rising NPAs trigger a 'dual squeeze' on CAR and create a macroeconomic feedback loop?"** — Walk through the ₹100 cr balance-sheet proof (fixed deposits amplify equity loss $10\times$) and the **CAR Dual Squeeze** example (Tier 1 ₹1,000 $\to$ ₹850 cr [$-150\text{ bps}$] + RWA ₹10,000 $\to$ ₹10,500 cr [$-40\text{ bps}$] $\to$ CAR $10.00\% \to 8.10\%$). Connect to **PCA** curbs, costlier **wholesale funding**, thinner **NIMs**, credit contraction, and debunk both provisioning myths.
5. **"Why use an unsupervised bottleneck autoencoder (rather than supervised ML) ahead of an RBI AQR, and what are its key safeguards?"** — Explain **forbearance/evergreening** $\to$ **Twin Balance Sheet Problem** $\to$ AQR. Justify unsupervised learning (missing post-AQR ground truth + biased pre-AQR tags). Detail `StandardScaler`, $h=4 < p=6$ bottleneck (avoiding identity copying), **two-sided MSE** requiring **human forensic review**, validation via ROC-AUC/Top-Decile Lift, and benchmarking against single-ratio **`debt_to_ebitda`**.
