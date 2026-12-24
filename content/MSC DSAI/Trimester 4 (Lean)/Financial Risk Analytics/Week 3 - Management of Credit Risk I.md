> [!info] Lean Exam Briefing
> **The Big Picture:** Week 3 follows a bank loan across its entire life cycle—from pricing expected credit losses before disbursement, to catching overdue accounts with strict 90-day rules, to absorbing defaults through provisions, write-offs, and capital buffers, and finally using an unsupervised autoencoder to spot disguised bad loans before regulators arrive.
> **Read Time:** ~7 min | **Full Deep-Dive:** [Open Original Note](<../../Trimester 4/Financial Risk Analytics/Week 3 - Management of Credit Risk I.md>)

# The Big Picture: What This Week Is Really About

Imagine you run a bank. Every time you hand a borrower ₹1 crore, you are taking a lopsided bet: if everything goes right, you earn a thin slice of interest; if it goes wrong, you can lose the entire ₹1 crore. Last week (Week 2) gave you the regulatory shield—Basel capital rules, $\text{RWA}$, and $\text{CAR}$. This week zooms inside the bank's actual lending trenches to answer one question: **how does credit risk move from a handshake at origination to a hit on equity capital—and how do we catch it before it blows up?**

The chapter tells a tight, four-act story. In **Section 3.1**, we start *before* money leaves the vault: why lending is asymmetric, how banks price predictable losses into interest rates while reserving equity for surprises, and the five interacting forces that turn a healthy loan sour. In **Section 3.2**, the borrower stops paying, so regulators step in with rigid, calendar-driven rules (RBI's IRAC norms) that strip away bank discretion and flip a "master switch" on revenue recognition.

Once a loan crosses that line, **Section 3.3** shows what breaks inside the financial statements: mandatory provisions drain profit, write-offs trigger a surprising tax shield, and defaults squeeze the Capital Adequacy Ratio ($\text{CAR}$) from both ends at once. Finally, **Section 3.4** reveals the dark side of all that accounting pain—banks are tempted to hide bad loans through *evergreening*—and walks through an unsupervised autoencoder lab built to smoke out disguised stress inside the "Standard" book *ahead* of a central-bank Asset Quality Review (AQR).

---

# 3.1 Understanding Credit Risk

Credit risk is simply the chance that a borrower or **counterparty** (the other side of a financial contract) fails to pay as promised. It lives not only in regular loans, but also in corporate bonds, financial guarantees, trade-finance letters of credit ($\text{LCs}$), and derivative contracts. Because lending carries thin margins, the goal is never *zero* risk (that kills interest income)—it is **maximizing risk-adjusted return** inside a continuous three-stage loop: **identify (mark)**, **quantify (measure)**, and **manage**.

## Why Lending Is an Asymmetric Bet

If you buy a company's shares, your downside is capped at what you invested while your upside is unlimited. Bank lending flips that geometry upside down: the lender's upside is capped at principal plus contractual interest, while the downside can wipe out $100\%$ of principal (net of recoveries). At a razor-thin $2\%$ annual net profit margin (₹2 lakh earned per ₹1 crore lent), a single ₹1 crore default with zero recovery erases the annual profits of **50 performing ₹1 crore loans**.

> [!note] Watch the Two Meanings of "Margin"
> In lending, **profit margin** (net interest margin) is earnings per unit lent, while **collateral margin** is the safety cushion between pledged asset value and loan size (lending ₹75 against ₹100 of gold gives a $25\%$ collateral margin).

## Expected Loss vs. Unexpected Loss

Because defaults happen regularly on some loans and catastrophically on others, banks split future losses into two buckets during **underwriting** (pre-disbursement credit evaluation):

- **Expected Loss ($\text{EL}$):** The average, predictable loss over a horizon—treated like a routine cost of doing business, priced directly into loan interest rates, and covered by regular **provisions**.
- **Unexpected Loss ($\text{UL}$):** The volatile upper-tail spike *above* $\text{EL}$ during recessions. Because credit losses are **heavily right-skewed** (most years stay near $\text{EL}$, rare crashes surge far right), pricing full tail risk would make loans uncompetitively expensive—so **equity capital** absorbs $\text{UL}$ to prevent **insolvency** ($\text{Assets} < \text{Liabilities}$).

$$
\text{EL} = \text{PD} \times \text{EAD} \times \text{LGD}
$$

In plain English, this just says: *your average expected loss equals the chance the borrower defaults ($\text{PD}$), times how much they owe when they do ($\text{EAD}$), times the fraction you permanently fail to recover ($\text{LGD} = 1 - \text{Recovery Rate}$).*

Notice the clean split in what drives each lever. **$\text{PD}$** belongs to the *borrower* (credit history, bureau score like CIBIL, solvency) and drives **risk-based pricing**—stronger CIBIL scores get tighter spreads, weaker scores pay steeper premia. (Just remember: "credit spread" means the default-risk yield premium at origination, and in secondary bond trading a *widening* spread pushes bond prices *down*.) **$\text{LGD}$** belongs to the *deal structure* (collateral quality, depreciation, legal enforceability). That means a secured home loan and an unsecured personal loan to the **exact same borrower** share the same $\text{PD}$ but carry wildly different $\text{LGD}$—and therefore very different $\text{EL}$ and interest rates. Meanwhile, **$\text{EAD}$** is predictable on an amortizing term loan, yet sneaky on revolving credit lines or guarantees because distressed borrowers rush to max out unused limits right before defaulting.

In the corporate loan example, a ₹1,000 crore portfolio with $1\%$ $\text{PD}$ and $50\%$ recovery ($\text{LGD} = 50\%$) generates ₹5 crore of annual $\text{EL}$—a $0.50\%$ loss spread. Added onto a $10\%$ base rate ($7\%$ deposit funding $+ 3\%$ operating overheads), the bank charges **$10.50\%$** just to break even before profit margin and capital accretion. Under Week 2's Standardised Approach, banks must also juggle **capital efficiency**: AAA corporates carry a $20\%$ risk weight versus $100\%$ for BBB/unrated firms, letting a bank lend five times more to AAA borrowers on the same capital base—though fiercer competition compresses AAA spreads.

## Beyond One Borrower: Portfolio Risk, Seven Risk Types, and Books

Analyzing one borrower handles **standalone risk**, where $\text{EL}$ adds up cleanly across loans. **Portfolio risk** is trickier because $\text{UL}$ depends on **default correlation** (whether borrowers crash together—low in calm times, spiking in recessions and wrecking diversification right when you need it), **credit migration risk** (a rating downgrade widens spreads and cuts a bond's *market value* immediately even without a missed payment), and **concentration risk** (putting too many eggs in one borrower, group, sector, or region).

Across a bank's three compartments—the **banking book** (loans, bonds, trade bills, inter-bank placements held to maturity), **off-balance-sheet commitments** (guarantees, $\text{LCs}$, underwriting promises, undrawn credit lines), and the **trading book** (derivatives, $\text{FX}$, swaps, futures, options valued daily at **mark-to-market ($\text{MTM}$)**)—credit risk shows up in seven flavors:

| Credit Risk Type | What Goes Wrong in Plain English |
| :--- | :--- |
| **1. Default** | Borrower misses scheduled principal or interest. |
| **2. Counterparty** | Other side of a derivative/swap/$\text{FX}$ contract fails before maturity (hurts only when bank's **$\text{MTM}$ is positive**, meaning they owe us net value). |
| **3. Settlement** | You pay your leg of a trade across time zones, then the other side never delivers theirs. |
| **4. Concentration** | Overexposure to one borrower, group, sector, or region. |
| **5. Spread / Migration** | Credit quality slips (downgrade) without defaulting, dragging down market price. |
| **6. Country / Sovereign** | Politics or currency controls stop even willing borrowers from paying foreign debt. |
| **7. Liquidity in Credit** | Thin secondary market traps you from selling or hedging an exposure. |

Governance spans **three tiers**—**individual** (loan officers setting protective **covenants** and legally **perfecting collateral**), **portfolio** (risk teams capping correlations and concentrations), and **systemic** (central-bank exposure limits)—following a six-step origination workflow: estimate $\text{PD}$, $\text{EAD}$, $\text{LGD}$ $\to$ price $\text{EL}$ $\to$ check concentration limits $\to$ allocate equity capital for $\text{UL}$.

## Why Loans Actually Go Bad: Five Compounding Sources

A Non-Performing Loan ($\text{NPL}$, international sibling of India's NPA) is a late-stage *symptom*, not a disease. Creditworthiness rests on **ability to pay** (cash flow) and **willingness to pay** (integrity), shaped by five interacting sources:

1. **Borrower-related (drives $\text{PD}$):** Thin operating cash flows, heavy leverage (such as high **Total Debt-to-EBITDA**, showing how many years of raw pre-debt operating earnings are needed to repay principal), eroding margins, weak governance, customer concentration, or **diversion of funds**.
2. **Transaction-related (entirely in the bank's control; drives $\text{LGD}$):** Sloppy documentation, weak due diligence, poorly matched repayment schedules, illiquid collateral, and missing **Early Warning Signals ($\text{EWS}$)** like bounced checks.
3. **Sector-level:** Cyclical downturns (real estate, textiles) or sudden policy shocks hitting whole industries at once—capped via the **Sector Concentration Ratio**.
4. **Macroeconomic & external:** Recessions, rate hikes, tariffs, "black swans," and two-way currency shocks—*domestic depreciation* inflates foreign-debt burdens, while *domestic appreciation* squeezes exporters' local-currency revenues.
5. **Off-balance-sheet crystallization:** Unfunded guarantees, $\text{LCs}$, or underwriting backstops suddenly turning into cash payouts right when clients stumble.

> [!warning] Collateral Never Replaces Cash Flow
> **Operating cash flow is the primary repayment source.** Collateral is only a secondary fallback—and during downturns, collateral values drop at the exact moment defaults surge.

The textile exporter case makes this painfully concrete: a borrower with thin $5\%$ margins and $3.5\times$ Total Debt-to-EBITDA borrows against *cancellable* export orders and *specialized* textile inventory. When a $15\%$ domestic currency appreciation hits, foreign buyers cancel orders, profits vanish, and specialized inventory sells for pennies—all four risk dimensions compounding into a near-total loss. To defend against deliberate fraud (**malafide intent** and collusion), banks pair underwriting checklists and automated $\text{EWS}$ dashboards with dual controls: two randomly assigned independent valuers above collateral thresholds, two independent rating-agency viability checks before large restructurings, and shared fraud alerts through the **Indian Banks' Association (IBA)**.

---

# 3.2 Loan Classification and Impairment

Once you solve pricing before disbursement, a new headache shows up: *what happens when a borrower actually stops paying?* Left to human discretion, banks are tempted into **window-dressing**—pretending weak loans are fine to keep reported profits glowing. So India's **RBI IRAC norms** (*Income Recognition, Asset Classification, and Provisioning*, aligned with global **IFRS / Ind AS** "impaired asset" concepts) replace judgment with a cold, calendar-based **master switch** controlling three things at once: **income recognition**, **provisioning**, and **$\text{CAR}$**.

## The 90-Day Line: Standard Assets vs. NPAs

A **Standard Asset** is a performing loan with normal business risk (still carrying a tiny general provision for unseen portfolio risk). Cross the delinquency line and it becomes a **Non-Performing Asset (NPA)**—and crucially, missing even a *single* interest installment drags the **entire outstanding loan principal** into NPA status.

| Loan Product | When It Becomes an NPA |
| :--- | :--- |
| **Term Loans & Bills Purchased/Discounted** | Interest and/or principal overdue for **more than 90 days** |
| **Overdraft ($\text{OD}$) / Cash Credit ($\text{CC}$)** | **"Out of order"** for **more than 90 days** (balance sits above limit/drawing power, or credits fail to cover debited interest) |
| **Agricultural Crop Loans** | Overdue **2 crop seasons** (short-duration) or **1 crop season** (long-duration) |

Before Day 90, regulators force banks to watch the runway using **Special Mention Accounts (SMAs)**—still *Standard Assets* technically, so interest still accrues and zero NPA-specific provision applies, but escalating alarms ring: **SMA-0** (1–30 days), **SMA-1** (31–60 days), and **SMA-2** (61–90 days). And remember the **partial-payment rule** from the worked example: if a borrower owes ₹1 lakh and pays ₹50,000 on Day 75, the clock does **not** reset—only paying $100\%$ of overdue dues cures the account.

## The Revenue Flip and the Shadow Ledger

The moment a loan hits NPA, **income recognition switches from accrual to cash basis**. The bank stops booking unpaid interest as income, **reverses all previously accrued unrealized interest** straight out of current-period profit, and tracks future interest, compound interest, and legal/auction costs inside an off-P&L **shadow (subsidiary) ledger**. That protects honest profit reporting *without* surrendering legal claims while pursuing collateral auctions (e.g., under India's **SARFAESI Act**, which bypasses slow civil-court decrees). If an auction raises more than total shadow-ledger dues, the surplus legally returns to the borrower.

## Aging Into Deeper Trouble: Substandard, Doubtful, and Loss

The longer a loan stays broken, the worse recovery odds get. Once classified as an NPA, unresolved loans slide automatically down a calendar escalator—except for the bottom rung:

- **Substandard ($\le 12$ months as NPA):** Well-defined weaknesses; illustrative recovery $\sim 70\%$.
- **Doubtful (beyond 12 months as NPA):** Full recovery highly improbable, split by *time spent in Doubtful*: **D1** ($\le 1$ yr; Year 2 total), **D2** ($1\text{–}3$ yrs; Years 3–4 total), **D3** ($>3$ yrs; beyond Year 4).
- **Loss Asset:** Uncollectible and no longer a bankable asset (even with negligible salvage value). Unlike earlier automatic steps, **Loss requires formal identification** by the bank, auditors, or RBI inspectors—and can happen *immediately* if fraud or gross collateral overvaluation surfaces.

Globally, regulators use five similar labels (Special Mention, Substandard, Doubtful, Loss/*charge-off*, and Partially Charged-Off Loans) mapped onto the **Basel III / IFRS 9 three-stage model**: **Stage 1** (Standard), **Stage 2** (SMA / early Substandard—crucially *forward-looking*, flagging rising credit risk even *before* a missed payment!), and **Stage 3** (Doubtful D1–D3 and Loss).

---

# 3.3 Provisioning Norms, Write-Offs, and Financial Statement Impact

Classifying a loan as an NPA immediately forces the bank to pay the accounting bill—because if a bank distributed operating profits as **dividends** without deducting bad-loan losses, depositors would be left holding an empty bag.

## Mandatory Provisions: Locking Profits Inside the Bank

A **loan loss provision** is a non-cash expense carved out of current profit while the loan stays on the books for recovery. Under double-entry accounting, it cuts **P&L net profit** (shrinking **Retained Earnings** in Equity) and builds **Accumulated Provisions** (a contra-asset reducing **Net Loans**) on the Asset side—keeping cash inside the bank.

| Category | Condition / Sub-Stage | Minimum RBI Provision Rate |
| :--- | :--- | :--- |
| **Standard** | Agri & SME / General / Commercial Real Estate (CRE) | **$0.25\%$ / $0.40\%$ / $1.00\%$** *(contingent reserve; excluded from Net NPA)* |
| **Substandard** | Secured / Infrastructure (escrow) / Unsecured ($\le 10\%$ security) | **$15\%$ / $20\%$ / $25\%$** of total outstanding |
| **Doubtful** | Unsecured portion *(all D1–D3)* | **$100\%$** immediately |
| **Doubtful** | Secured portion — **D1 / D2 / D3** | **$25\%$ / $40\%$ / $100\%$** of realizable security value |
| **Loss** | Confirmed uncollectible / fraud | **$100\%$** (or full write-off) |

Watch the **split rule** on partially secured Doubtful loans: carve off the unsecured shortfall and provision it at $100\%$ right away, then apply the D1/D2/D3 rate only to the realizable collateral value. As the housing-loan example shows, a ₹1 crore fully secured loan aging from Substandard through D3 steps cumulatively from ₹15L $\to$ ₹25L $\to$ ₹40L $\to$ ₹100L, charging **incremental P&L hits** of ₹15L, ₹10L, ₹15L, and ₹60L.

On top of the baseline schedule, regulators deploy **floating provisions** (voluntary countercyclical reserves barred from *earnings smoothing*, usable only in systemic crises with Board and regulator approval), **accelerated provisioning** (punishment for concealed stress or *evergreening*), and a minimum **Provisioning Coverage Ratio (PCR)** of **$70\%$**:

$$
\text{PCR} = \frac{\text{Specific Provisions} + \text{Floating Provisions}}{\text{Gross NPAs}} \times 100\%
$$

In plain English, PCR just asks: *what percentage of your raw bad loans is already cushioned by real NPA reserves?* (Standard-asset contingent provisions stay out of the numerator.)

## Write-Offs vs. Waivers — and the Tax Asymmetry Trap

A **write-off** permanently clears an unrecoverable loan off the balance sheet—reducing headline Gross NPA—but it is **not a loan waiver**. A *waiver* legally cancels the debt; a *write-off* is purely an **accounting derecognition** that moves the claim into an off-balance-sheet **memorandum (recovery) pool** while credit-bureau flags and lawsuits keep chasing repayment. (Any later cash recovery gets booked as *Other Income* and taxed.) If the loan was already $100\%$ provisioned, writing it off causes zero extra P&L hit; if unprovisioned, it hits P&L immediately.

Here is the crucial financial twist that shapes bank strategy:

$$
\text{Tax Shield} = \text{Write-Off} \times \text{Tax Rate}
$$

In plain English, *tax authorities refuse to let banks deduct estimated NPA provisions—but qualifying write-offs count as realized losses and cut your tax bill rupee-for-rupee by the tax rate.*

In the **Bank Y example** (₹500 crore operating profit, $30\%$ tax rate, ₹250 crore total NPA hit): booking all ₹250 crore as a *provision* leaves full ₹500 crore taxable (₹150 crore tax), slicing **PAT by ~71.4%** down to **₹100 crore** (a brutal $60\%$ effective tax rate!). Switching ₹50 crore into a qualifying *write-off* drops taxable income to ₹450 crore, saves **₹15 crore in tax**, and lifts PAT (and core equity capital) to **₹115 crore**. Tax law limits and auditor/RBI proof of uncollectibility stop banks from abusing Day-91 write-offs purely to harvest tax shields.

## The Domino Cascade and the Dual Squeeze on CAR

Because customer deposits are contractually fixed, asset write-downs hammer equity disproportionately: in the simplified balance sheet example, just a **$2.5\%$ asset drop** (₹100 cr $\to$ ₹97.5 cr) wipes out **$25\%$ of equity** (₹10 cr $\to$ ₹7.5 cr). Asset quality ratios separate raw scale from leftover exposure: **Gross NPA Ratio** (`Gross NPA / Gross Advances`) reveals how badly origination broke down, while **Net NPA Ratio** (`Net NPA / Net Advances`, subtracting NPA provisions from both) shows the unprovisioned overhang still hanging over capital.

```mermaid
flowchart LR
    A["Loan Turns NPA (>90 Days)"] --> B["Accrual Stops + Reversal"]
    B --> C["Tax-Inefficient Provisions"]
    C --> D["Tier 1 Capital Shrinks"]
    A --> E["Risk Weights Rise (RWA Up)"]
    D --> F["Dual Squeeze: CAR Drops"]
    E --> F
    F --> G["PCA Curbs & Funding Costs Up"]
```

That **dual squeeze on $\text{CAR}$** (`Regulatory Capital / RWA`) hits from *both* sides: the **numerator** shrinks (non-deductible provisions erode Tier 1 retained earnings), while the **denominator** swells (defaulted loans carry higher risk weights). In the worked example, ₹150 crore of provisions plus ₹500 crore higher $\text{RWA}$ knock $\text{CAR}$ from $10.00\%$ down to **$8.10\%$**—a **$190\text{ bps}$** drop ($1$ percentage point $= 100\text{ bps}$), leaving just $10\text{ bps}$ above the $8.0\%$ global Basel floor and *below* India's $11.5\%$ benchmark. Edge too close and defensive moves kick in: halting new lending, buying safe government bonds, **securitizing** loans to shed $\text{RWA}$, issuing discounted equity, or falling under RBI's **Prompt Corrective Action (PCA)** curbs. Second-order market ripples—rating downgrades, costlier **wholesale funding**, thinner **Net Interest Margin ($\text{NIM}$)**, and falling share prices—then feed right back into a slower macro economy and even more defaults.

> [!summary] Four-Step Stress-Cycle Playbook
> Track both Gross and Net NPA ratios $\to$ forecast P&L with non-deductible provisions in mind $\to$ stress-test $\text{CAR}$ on *both* numerator and denominator $\to$ execute qualifying write-offs on truly uncollectible accounts to capture the tax shield and defend Tier 1 capital.

---

# 3.4 Detecting Hidden Stress Before an AQR

Look back at the brutal cascade in Section 3.3—now put yourself in a stressed banker's shoes. No wonder weak banks are tempted toward **forbearance** (repeatedly stretching repayment schedules) and **evergreening** (slipping a borrower a fresh loan right before Day 90 so they can pay overdue interest and reset the clock). In India, years of disguised bad loans fueled the **twin balance sheet problem**, paralyzing both over-leveraged corporates and capital-starved banks.

Central banks smash that concealment cycle with an **Asset Quality Review (AQR)**—an aggressive inspection that audits borrower cash flows directly, cross-checks shared borrowers across banks, unmasks cosmetic restructurings, and forces mass reclassifications with catch-up provisions. The Week 3 lab asks: *can analytics spot disguised stress hiding inside the `"Standard"` book **before** the AQR knocks on the door?*

## Why Unsupervised Learning? Setting Up the Lab

The simulated dataset (`corporate_financials_preaqr.csv`) tracks $N = 500$ corporate borrowers across **six financial ratios**: profitability (`ebitda_margin`), leverage (`debt_to_ebitda`), debt servicing (`interest_coverage`, where $\le 1\times$ screams evergreening!), short-term liquidity (`current_ratio`), demand momentum (`revenue_growth`), and **`promoter_pledge_pct`** (controlling shareholders pledging their own equity shares as collateral—a red flag for exhausted bank credit and forced-sale risk).

Why not train a **supervised** classifier? Two fatal blockers before a bank's *first* AQR: (1) **no ground truth** (`post_aqr_classification` doesn't exist yet), and (2) **label bias** (`pre_aqr_classification` is polluted by the very evergreening and forbearance we're hunting). Assuming most `"Standard"` borrowers are genuinely healthy while hidden stress is an atypical minority, **unsupervised anomaly detection** learns what "normal" looks like without trusting internal stress labels.

## The Autoencoder Pipeline and Bottleneck Logic

An **autoencoder** compresses each standardized 6-ratio borrower vector through a narrower **bottleneck layer** ($h = 4 < p = 6$) and tries to rebuild it on the other side. For a credit committee, it learns the *normal multivariate financial blueprint* tying profitability, leverage, coverage, liquidity, growth, and promoter pledges together. Healthy firms compress and reconstruct cleanly; weird mismatched firms (say, steady reported sales paired with bloated leverage, dismal interest coverage, and sky-high promoter pledges) produce a high Mean Squared Error (**reconstruction error**):

$$
\text{Reconstruction Error}_i = \frac{1}{p} \sum_{j=1}^{p} \left(x_{ij}^{\text{scaled}} - \hat{x}_{ij}^{\text{scaled}}\right)^2
$$

In plain English, this is just the *average squared gap between a borrower's actual standardized ratios and what the model thinks a normal firm with that profile should look like.*

```mermaid
flowchart LR
    A["Filter: Standard Book Only"] --> B["StandardScaler (6 Ratios)"]
    B --> C["MLPRegressor Bottleneck (h=4 < p=6)"]
    C --> D["MSE Reconstruction Error"]
    D --> E["Human Forensic Credit Review"]
```

Two design traps matter for the exam. First, **keep the bottleneck tight ($h < p$):** if you widen `hidden_layer_sizes` to `(6,)`, the network memorizes a lazy **identity mapping** ($\hat{\mathbf{x}} \approx \mathbf{x}$) and gives stressed firms near-zero error too. Second, **MSE is two-sided:** a freakishly *strong* hyper-growth, zero-debt superstar can also look "abnormal" and score high error—so high MSE routes accounts to **human forensic review**, never automatic NPA downgrades. (And `StandardScaler` is mandatory so big-scale variables like `promoter_pledge_pct` in $[0, 100]$ don't drown out tight ratios like `current_ratio`.)

## Checking If Complexity Actually Pays Off

Once AQR results arrive post-hoc (`reclassified_at_aqr`), the lab evaluates scores using **ROC-AUC** (threshold-free ranking power), **top-decile lift** (downgrade rate in the top $10\%$ riskiest scores versus the other $90\%$, proving audit efficiency), and overlaid **density histograms**—and tests them against a dead-simple baseline: just sorting `"Standard"` firms by **`debt_to_ebitda`**.

The takeaway is refreshingly honest: **a fancy neural net doesn't automatically beat one smart ratio.** When hidden stress stems mostly from one dominant driver like leverage, ranking by `debt_to_ebitda` can match or outperform the autoencoder. Multivariate anomaly detection earns its keep when distress shows up as *moderate, simultaneous mismatches across several ratios* that slip quietly past single-ratio alarms.

---

# Exam Cheat Sheet: Key Points to Write

## Key Terms & Plain-English Meanings

| Term / Acronym | Plain-English Meaning |
| :--- | :--- |
| **$\text{EL}$ / $\text{UL}$** | Predictable average loss priced into rates & provisions ($\text{EL} = \text{PD} \times \text{EAD} \times \text{LGD}$) vs. recession tail loss absorbed by equity capital ($\text{UL}$). |
| **$\text{PD}$ / $\text{EAD}$ / $\text{LGD}$** | Default probability (borrower-driven) / amount owed at default / fraction permanently lost ($1 - \text{Recovery Rate}$, structure-driven). |
| **$\text{MTM}$ (Mark-to-Market)** | Daily close-out market value of derivatives; counterparty default hurts only when bank's $\text{MTM}$ is **positive**. |
| **RBI IRAC Norms** | Objective calendar-based rules for Income Recognition, Asset Classification, and Provisioning (aligned with IFRS / Ind AS). |
| **SMA-0 / 1 / 2** | Early-warning Standard Asset buckets: $1\text{–}30$, $31\text{–}60$, and $61\text{–}90$ days overdue (pre-NPA intervention zone). |
| **Shadow Ledger & SARFAESI** | Off-P&L ledger tracking legal dues after NPA accrual halts; SARFAESI lets secured banks seize/auction collateral without waiting for civil courts. |
| **Substandard / D1–D3 / Loss** | NPA $\le 12$ mos / Doubtful yrs 2, 3–4, >4 (automatic aging) / Loss (requires formal identification). |
| **PCR ($\ge 70\%$)** | `(Specific + Floating Provisions) / Gross NPAs` — excludes Standard general contingent provisions. |
| **Write-Off vs. Waiver** | Write-off = accounting derecognition (legal claim stays alive, **tax-deductible**); waiver = legally cancels debt. |
| **PCA** | RBI's Prompt Corrective Action—lending, branch, and dividend curbs triggered when capital/asset quality breaches red lines. |
| **Evergreening & Forbearance** | Extending weak schedules or lending fresh money right before Day 90 to reset the clock—driving the twin balance sheet problem. |
| **AQR & Autoencoder** | Central-bank Asset Quality Review auditing true loan health; bottleneck neural net flagging multivariate anomalies via MSE reconstruction error. |

## If Asked in the Exam

1. **"Explain Expected Loss vs. Unexpected Loss and how banks price/absorb each."**
   Open with asymmetric lending payoffs (thin $2\%$ margin $\implies$ 1 default erases 50 good loans). Quote $\text{EL} = \text{PD} \times \text{EAD} \times \text{LGD}$, contrast borrower-specific $\text{PD}$ vs. facility-specific $\text{LGD}$ (secured vs. unsecured to same borrower), explain base rate + $\text{EL}$ spread pricing, and contrast right-skewed credit losses where equity capital absorbs $\text{UL}$ (plus AAA vs. BBB risk-weight efficiency).
2. **"Trace what happens when a loan misses payments past 90 days."**
   Walk through SMA-0/1/2 (still Standard, accrual on, partial payments never reset the clock), exact Day >90 triggers (term loans/bills, $\text{OD}/\text{CC}$ "out of order," 1–2 crop seasons), accrual-to-cash flip with unrealized interest reversal and shadow ledger, automatic aging (Substandard $\to$ D1 $\to$ D2 $\to$ D3) vs. formally identified Loss, and contrast with forward-looking **IFRS 9 Stage 2**.
3. **"Compare provisions vs. write-offs and explain the dual squeeze on CAR."**
   Give key RBI provision tiers (Standard $0.25\text{–}1.00\%$, Substandard $15/20/25\%$, Doubtful $100\%$ unsecured & $25/40/100\%$ secured, Loss $100\%$), emphasize the **tax asymmetry** (provisions non-deductible vs. write-offs tax-deductible $\implies$ cash tax shield, Bank Y PAT ₹100 cr vs. ₹115 cr), clarify write-off $\neq$ waiver, and explain $\text{CAR}$'s numerator shrink + $\text{RWA}$ expansion (plus PCA & macro feedback loop).
4. **"Why use an unsupervised autoencoder before an AQR instead of supervised ML—and what are its limits?"**
   Hit both blockers (missing `post_aqr_classification` + biased `pre_aqr_classification`), explain the $h = 4 < p = 6$ bottleneck and `StandardScaler` necessity, describe the MSE credit-committee intuition, flag the identity-mapping trap ($h = p$) and two-sided MSE (route to *human forensic review*), and cite ROC-AUC, top-decile lift, and the `debt_to_ebitda` baseline trade-off.
5. **"Why can't collateral rescue a badly underwritten loan? Analyze compounding credit risk sources."**
   Use the 5 dimensions (Borrower, Transaction, Sector, Macro, Off-Balance Sheet), stress that cash flow is primary and collateral is secondary (losing value in downturns), and illustrate with the textile exporter ($5\%$ margin + $3.5\times$ Debt/EBITDA + cancellable orders + specialized inventory + $15\%$ currency appreciation).

## Common Traps to Avoid

- **Assuming partial payments reset the 90-day clock—or that guaranteed loans dodge NPA status:** Neither is true. Only $100\%$ overdue repayment cures delinquency; government guarantees cut *provisioning*, not NPA classification (and restructuring talks never pause the clock).
- **Saying NPAs earn zero income or that provisions are "just a paper entry":** NPAs *do* recognize income on a **cash basis** when cash actually arrives. Provisions require no cash outflow, yet slash retained earnings and Tier 1 capital rupee-for-rupee—and even a **$100\%$ PCR** only prevents *future* surprises, proving the bank already burned equity on the loss.
- **Confusing Gross/Standard provisions with Net NPA and PCR:** Standard-asset contingent provisions sit separately and are **excluded** from both the Net NPA deduction and the PCR numerator.
- **Treating high autoencoder MSE as an automatic downgrade:** MSE is unsigned/two-sided (ultra-healthy outliers trigger it too), and single-ratio baselines like `debt_to_ebitda` can rival it when one factor dominates—so always position the model as a **human-in-the-loop forensic triage tool**.
