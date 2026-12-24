> [!info] Lean Exam Briefing
> **The Big Picture:** Banks don't have to sit on every loan until maturity—they actively move credit risk off their books through loan sales, credit derivatives, and **securitisation** (pooling loans into a ring-fenced SPV and slicing them into prioritised tranches). The catch? Securitisation only **redistributes** risk rather than erasing it, breaks down when recession correlations spike, and requires strict regulatory checks and Monte Carlo validation beyond fast ML surrogates.
> **Read Time:** ~7 min | **Full Deep-Dive:** [Open Original Note](<../../Trimester 4/Financial Risk Analytics/Week 11 - Credit Risk Modelling - Securitisation of Loan Portfolios.md>)

# The Big Picture: What This Week Is Really About

Think of a traditional commercial bank like a warehouse that makes wooden crates (loans), stacks them on its floor (the balance sheet), and refuses to sell a single crate until it naturally expires years later. Over two weeks of Weeks 8–10, you learned how to measure, price, provision, and hold capital against those crates while they sit in the warehouse. Eventually, though, two walls slam into the bank: its **capital ceiling** (regulators force it to lock up equity capital against **risk-weighted assets**, $RWA$, so lending grinds to a halt) and **concentration risk** (if 30% of the warehouse is packed with one sector against an 8%–12% equity buffer, one bad crash can wipe the bank out).

Week 11 is the story of how modern banks break out of that buy-and-hold cage. First, you meet the toolkit of **credit risk transfer (CRT)**—moving individual loans via **syndication**, **novation**, or **participation**, or keeping the loan and quietly hedging its default risk with **credit derivatives** like CDS, TRS, and portfolio swaps (**11.1**). When thousands of tiny retail loans make one-by-one deals impossible, **securitisation** enters as the heavy-duty engine: packing homogeneous loans into a bankruptcy-remote **Special Purpose Vehicle (SPV)** and slicing the cash flows into Senior, Mezzanine, and Equity **tranches** (**11.2**).

Once you know *how* the machine works, you zoom out to ask *when* to pull the lever, how much capital it genuinely frees, and where the traps hide—like correlation spikes during recessions, moral hazard, and **arbitrage CDOs** that offer zero capital relief (**11.3**). Finally, you step into the risk-modelling lab to stress-test a single-pool waterfall and see why fast **ML surrogate estimators** trained on simulated deals are great first-pass screeners—yet dangerous if you trust them blindly on rare tail losses or out-of-domain pools (**11.4**).

---

# 11.1 Credit Risk Transfer Mechanisms

To escape the buy-and-hold ceiling, banks practise **active credit portfolio management**—treating their loan book as a portfolio to be rebalanced, not a static ledger. Importantly, routine credit risk transfer is a sign of smart capital management, not panic over bad loans.

## Selling Loans in the Secondary Market

Once a loan is originated in the primary market, a bank can convert it into immediate cash in the secondary market, cutting sector concentration and shrinking $RWA$ in proportion to the sold loan's risk weight. For single large loans, there are three classic legal flavours—and choosing between them comes down to **timing** and **whether you want the borrower to know**:

| Mechanism | When It Happens | Borrower Relationship & Consent | Main Friction / Edge |
| :--- | :--- | :--- | :--- |
| **Syndication** | Pre-funding (day one) | Direct contract with every syndicate bank under one master agreement; built in upfront | High upfront multi-bank coordination; lead arranger earns an upfront **arrangement fee** (e.g., 1.5% on a ₹10,000 cr deal = ₹150 cr) |
| **Novation** | Post-origination | Old contract extinguished for the sold slice; **explicit borrower consent required** | Clean legal exit, but slower and exposes the client to peer banks; seller often keeps **"skin in the game"** (e.g., ₹2,000 cr of ₹10,000 cr) to reassure buyers |
| **Participation** | Post-origination | Originator stays the **sole legal lender of record**; borrower usually unaware, no consent needed | Fast and preserves client exclusivity, but participants buy only pro-rata economic rights and require a **governance consultation clause** before term changes |

A great real-world version of participation is Indian **co-lending**: a retail **NBFC** (like Shriram Transport Finance) has boots-on-the-ground truck-loan recovery networks but pricier funding, while public-sector banks have cheap deposits but less retail reach. The NBFC originates and services the loans, passing pro-rata cash flows to the funding banks and keeping a servicing commission or interest spread.

In a classic secondary sale, offloading USD 100M of overweight commercial real estate (CRE) loans **at par** (100% of face value) from a USD 500M fully tapped book turns illiquid debt into USD 100M cash, frees USD 2M of regulatory capital, trims CRE share from 30% to 10%, and funds a premier client's new USD 100M loan without raising a single new deposit or dollar of equity.

**The scaling headache:** Syndication, novation, and participation work smoothly on *one* giant infrastructure loan—they collapse under the legal and consent paperwork of 5,000 tiny auto loans or mortgages. That operational bottleneck is precisely why **securitisation** exists.

## Decoupling Risk from Ownership with Credit Derivatives

Selling a loan solves concentration, yet it introduces a new headache: it **severs the client relationship** (and loses future advisory fees) while dumping cash on a bank that might already be flush with liquidity. **Credit derivatives** solve that by **decoupling credit risk from legal ownership**. The loan stays physically on the bank's balance sheet, the borrower never hears a whisper, and default risk transfers **synthetically** to a protection seller.

- **Protection buyer** = **short credit risk** (pays ongoing premiums; collects a payout when credit deteriorates).
- **Protection seller** = **long credit risk** (collects steady fees; absorbs losses if things go south).

The trade-off? Unlike a loan sale, derivatives generate **no upfront cash** and create **counterparty credit risk**—if the protection seller blows up right when the borrower defaults, your shield vanishes.

| Instrument | What Risk Moves? | How It Pays Out |
| :--- | :--- | :--- |
| **Credit Default Swap (CDS)** | Binary default risk only | Buyer pays annual **CDS spread** on notional (never exchanged). On a legal **credit event** (bankruptcy, payment default, or distressed restructuring), seller pays $LGD \times \text{Notional}$. Market-implied spread $\approx PD \times LGD$. |
| **Total Return Swap (TRS)** | Full credit deterioration *plus* market-price swings | Beneficiary (buyer) pays loan's total return (interest + appreciation); guarantor (seller) pays a floating benchmark (e.g., $\text{LIBOR}$ or G-Sec + spread) and absorbs depreciation. Beneficiary keeps the loan but swaps away upside *and* downside. |
| **Loan Portfolio Swap** | Cross-sector/geographic cash flows | Two banks swap payment streams on baskets of loans (e.g., USD 200M CRE for USD 200M Tech), rebalancing concentration while keeping every title, borrower, and fee intact. |

The chapter groups CRT instruments into three buckets: **conventional** (credit insurance, syndicated loans, participations, ABS, MBS), **market-oriented / "pure"** (CDS, TRS, credit options), and **hybrid** (funded bonds embedding derivatives—**Credit-Linked Notes [CLNs]**, which eliminate issuer counterparty risk to the buyer because cash is paid upfront, and **synthetic CDOs** tied to CDS portfolios). Across both secondary sales and derivatives, AI/ML helps desks rank candidate loans, parse dense contracts (**NLP** on novation/participation clauses and **ISDA** master agreements), forecast spreads, and optimise whether selling or hedging is cheaper.

---

# 11.2 The Securitisation Process

Once you need to shift thousands of smaller loans *and* raise upfront cash, you turn to **securitisation**: pooling illiquid loans inside a legally separate **Special Purpose Vehicle (SPV)** and selling prioritised, tradable bonds (**ABS** for non-mortgage loans like auto loans; **MBS** for property mortgages) whose payouts depend solely on the pool.

## The Three-Node Architecture, True Sale, and Servicing

```mermaid
flowchart LR
    OB["Obligors (Borrowers)"] -->|"1. P&I repayments"| OR["Originator / Loan Servicer"]
    OR -->|"2. True sale (non-recourse)"| SPV["Bankruptcy-Remote SPV"]
    OR -.->|"3. Net cash minus servicing fee"| SPV
    SPV -->|"4. Cash flow waterfall (Top-Down)"| INV["Investors (Senior -> Mezz -> Equity)"]
    INV -->|"Upfront purchase cash"| SPV
    SPV -->|"Sale proceeds"| OR
```

Two legal pillars hold this entire structure upright:
1. **True Sale & Derecognition:** The loans are legally *sold*—not pledged as collateral—so they vanish from the bank's balance sheet. Because the SPV is **bankruptcy remote** (a standalone trust or company, *not* a bank subsidiary), if the originating bank goes bust, courts and creditors cannot touch the pool. That is how a modest BBB-rated bank can sponsor **AAA-rated** senior bonds!
2. **Without Recourse:** Risk permanently flips to the SPV and its investors. If borrowers default, investors have zero claim on the bank's general assets.

Because an SPV has no branches, the originating bank usually stays on as the **loan servicer**, collecting borrower payments, skimming a small **servicing fee** (e.g., $25\text{ bps} = 0.25\%$ per year, or ₹25 lakh/year on a ₹100 cr pool), and forwarding net cash to the SPV (which holds a small liquidity buffer to smooth timing mismatches).

### Why Homogeneity Matters: ABS vs. CDOs

Straightforward **ABS** relies on **pool homogeneity** and the **law of large numbers**: group 5,000 similar retail auto loans together and individual quirks average out, shrinking aggregate volatility roughly like $1/\sqrt{n}$. Banks even blend credit bands (e.g., CIBIL >800, 700–800, 600–700) to hit a sweet-spot blended yield (14.0% in the note's illustration). Put 15 lumpy, wildly different CRE loans together, though, and the law of large numbers fails—so heterogeneous corporate/CRE debt needs **CDOs** or **CLOs** built on obligor-by-obligor analysis and active management.

## Tranching, the Waterfall, and Credit Enhancement

Sell one **uniform pass-through bond** and every buyer gets identical risk and return—turning away ultra-safe pension funds *and* high-yield hedge funds alike. **Tranching** solves that mismatch without altering a single loan by slicing claims into three tiers:

- **Senior Tranche (e.g., 70%, AAA, lowest yield):** Paid first, absorbs losses *last*.
- **Mezzanine Tranche (e.g., 20%, BB, coupon step-up):** Paid second; absorbs losses after Equity is gone.
- **Junior / Equity Tranche (e.g., 10%, unrated, 0% stated coupon):** The **first-loss** shock absorber capturing all leftover residual cash (not bank stock, just SPV residual $\text{Assets} - \text{Liabilities}$). Note the incentive trap: retaining Equity gives investors confidence ("skin in the game"), yet can trigger regulators to **deny capital relief**.

The **cash flow waterfall** moves in opposite directions: **cash pours top-down** (servicing fee → Senior → Mezzanine → Equity), while **default losses climb bottom-up** (Equity → Mezzanine → Senior). Each tranche sits between an **attachment point** $A$ (where losses first hit it, i.e., its **subordination cushion**) and a **detachment point** $D$ (where it is wiped out)—a payoff structure equivalent to a call spread.

$$
L_{\text{Equity}} + L_{\text{Mezz}} + L_{\text{Senior}} = L
$$

In plain English, this is the **Conservation of Total Pool Risk**: *tranching never shrinks or erases total default loss—it only reallocates who eats the loss first.* On a 70/20/10 structure (USD 100M pool), an 8M loss hurts only Equity; a 25M loss wipes out Equity (10M) and bites 15M out of Mezzanine; a 35M loss wipes out both cushions and finally costs Senior 5M. Shrink Equity/Mezz to widen Senior and you lower funding cost, but move Senior's cliff closer.

Because transfers are non-recourse, deals stack four **credit enhancement** shields in order before losses ever touch Senior principal: **(1) over-collateralisation** (internal—e.g., USD 110M of loans backing USD 100M of bonds for a USD 10M cushion), **(2) the Equity tranche** (internal subordination), **(3) a reserve fund / external third-party Letter of Credit (LoC)** (from a bank *distinct* from the originator to protect capital relief), and **(4) the Mezzanine tranche**. In structuring and live surveillance, AI/ML powers clustering to build homogeneous pools, prepayment/default simulation, NLP true-sale contract checks, automated waterfall engines, and real-time 30/60/90-day **delinquency** alerts to the **trustee**.

---

# 11.3 Strategic Approaches, Benefits, and Limitations of Securitisation

Knowing how to build an SPV is half the battle; strategy decides *when* to pull the trigger—and warns you when the magic stops working.

## Hold, Diversify, Sell, or Hedge?

Banks pick among three broad risk-management philosophies:

| Strategy | Unit & Core Benefit | Main Trade-Off |
| :--- | :--- | :--- |
| **Traditional (Hold & Monitor)** | Loan-by-loan; books **provisions** for expected loss ($EL$) and **capital** for unexpected loss ($UL$). Maximises relationship value. | Locks up cash and capital; sector crashes trigger **earnings erosion** wiping out net interest income. |
| **Portfolio Diversification** | Spreads new lending across sectors, lowering the **Herfindahl-Hirschman Index** ($\text{HHI} = \sum w_i^2$). Preserves relationships. | Slow to execute; cannot kill **systematic risk**. |
| **Active Risk Transfer** | Sales, securitisation, or derivatives for fast concentration relief, liquidity, and (via true sales) $RWA$ relief. | Structuring, legal, and spread costs; outright sales hurt client ties unless servicing is kept. |

In practice, banks combine all four actions using a **$2 \times 2$ Strategic Matrix**:

| | **Low Concentration Risk** | **High Concentration Risk** |
| :--- | :--- | :--- |
| **High Relationship Value** | **Hold Traditionally** (deep monitoring, keep full fees) | **Hedge via Credit Derivatives** (CDS/TRS cut risk, keep client) |
| **Low Relationship Value** | **Diversify / Routine Sales** (gradual balance) | **Securitise or Sell Outright** (fast capital relief & cash) |

### The Correlation Breakdown Trap

Diversification crushes **idiosyncratic risk** (one borrower stumbling), yet leaves **systematic risk** (economy-wide recessions) untouched. Portfolio risk dispersion across $N$ exposures is:

$$
\sigma_p = \sqrt{\sum_{i=1}^{N} \sum_{j=1}^{N} \rho_{ij}\,\sigma_i\,\sigma_j}
$$

In plain English, your total portfolio risk isn't driven mainly by the $N$ standalone variances on the diagonal—it is dominated by the $N(N-1)$ **pairwise default correlations** $\rho_{ij}$ off the diagonal (for $N = 40$ sectors, that's 40 diagonal terms vs. **1,560** off-diagonal terms!). In calm times ($\rho \approx 0.10$), the correlation multiplier across 40 equal sectors sits around $0.35$. When a severe recession drives correlations to $\rho \approx 0.60$, that multiplier jumps to **$\approx 0.78$**—more than *doubling* risk dispersion and fattening the right tail of **Portfolio VaR** before individual $PD$s even rise.

## Capital Relief, Liquidity Recycling, and CDO Flavours

True-sale securitisation delivers three core wins—**capital relief** (removing $RWA$), **liquidity generation** (upfront cash), and **bilateral diversification**—plus spin-off perks in **Asset-Liability Management (ALM)**, shedding **NPAs**, transferring interest rate risk, lifting **asset turnover** and **net interest margin (NIM)**, and earning recurring servicing fees at zero $RWA$.

Under global **Basel** standards ($8\%$ minimum capital) or India's **RBI** standard ($11.5\%$ including buffer), capital released is simply the sold slice's weighted $RWA$ times the capital ratio:

- **Worked takeaway:** Under RBI's $11.5\%$, selling ₹10,000 cr of loans tilted toward riskier C-rated credits (₹2k AAA at 20%, ₹1k BBB at 100%, ₹7k C at 150%) from a ₹30,000 cr book slashes $RWA$ from ₹27,000 cr to ₹15,100 cr and frees **₹1,368.5 cr** (44.1% of capital). If investors only take ₹5,000 cr of C-rated loans, capital relief drops by ₹345 cr!
- **Liquidity recycling:** Selling USD 150M of 8% auto loans for a 1.5% fee (USD 2.25M) leaves USD 147.75M net deployable cash. Reinvesting into 10% commercial loans earns a $+2\%$ spread (USD 2.955M/yr)—paying off the entire fee in Year 1 with **USD 705,000 net surplus**.

Crucially, don't confuse **Balance Sheet CDOs** (moving the bank's *own* originated loans off-book → **genuine capital relief**) with **Arbitrage CDOs** (buying *open-market* bonds/loans to harvest yield-spread arbitrage → **zero capital relief**, since those assets never sat on the lending balance sheet).

> [!warning] Three Classic Securitisation Fallacies (and Moral Hazard)
> 1. **"It eliminates credit risk."** False—it only redistributes risk via Conservation of Total Pool Risk.
> 2. **"Every securitisation grants capital relief."** False—retaining the first-loss equity slice or offering explicit guarantees causes regulators to deny relief.
> 3. **"Pooling beats macro crashes."** False—in crises like the **2008 Global Financial Crisis (GFC)**, correlations spike toward $1$, smashing right through Equity and Mezzanine into AAA Senior bonds.
>
> Worse, "originate-and-dump" **moral hazard** can erode underwriting and breed **toxic portfolios**—which is why regulators enforce loan-level disclosures, significant risk-transfer tests, and a four-point executive checklist (legal true-sale check, net fee hurdle, pool homogeneity/demand, and servicing alignment).

---

# 11.4 Applied Modelling: Tranche Loss Simulation and ML Surrogate Estimation

The final section turns the theory into two contrasting hands-on exercises. Don't mix up their datasets: the **Live Class workshop** models **5,000 individual loans inside one deal** ($\approx$ ₹261 cr; 2,000 auto + 3,000 mortgages), while the **Experiential Learning Lab** models **6,000 whole simulated deals** (one deal per row).

## Live Class Workshop: Single-Pool Waterfall Stress Test

The workshop splits the $\approx$ ₹261 cr pool into **Senior 75%** (₹196.0 cr, 8.0% coupon), **Mezzanine 15%** (₹39.2 cr, 11.5%—a $+3.5\%$ / 350 bps **coupon step-up**), and **Equity 10%** (₹26.1 cr, 0% residual coupon). Running iterative reverse-seniority loss allocation shows the cushion at work:

| Scenario | Pool Loss Rate | Equity Absorbs | Mezzanine Absorbs | Senior Absorbs |
| :--- | :---: | :---: | :---: | :---: |
| **Best Case** | 3% (≈ ₹7.85 cr) | 30% of tranche | 0% | 0% |
| **Adverse Case** | 8% (≈ ₹20.9 cr) | 80% of tranche | 0% | 0% |
| **Severe Case** | 18% (≈ ₹47.1 cr) | **100%** (wiped out) | ≈ 53.3% | **0%** |
| **Senior Threshold** | 25% (≈ ₹65.3 cr) | **100%** | **100%** | 0% (breached *above* 25%) |

**Structuring takeaway:** Pushing Senior up from 75% to 85% lowers coupon expense, but shrinks the subordination cushion from 25% to 15%—so Senior suddenly takes hits in the 18% Severe Case. Sizing balances pool loss physics against investor appetite.

## Experiential Learning Lab: Fast ML Tranche Loss Estimator

Full **Monte Carlo simulation** of correlated defaults across thousands of candidate deal structures is slow. So `Lab_TrancheLoss_MLEstimator.ipynb` trains fast separate `XGBRegressor` surrogates (alongside `RandomForestRegressor` in the broader workflow) on `tranche_loss_scenario_library.csv`—6,000 deals with 8 deal-level features (pool size, average bureau score, **Loan-to-Value [LTV]** ratio, the three tranche percentages, reserve fund %, and asset correlation $\rho$) predicting two Monte Carlo targets: Senior loss % and Mezzanine loss %.

**The zero-inflation shock:** Because subordination cushions block most losses, **95.5%** of Senior losses are *literally zero* (only **4.5%** > 0), and **78.8%** of Mezzanine losses are zero (only **21.2%** > 0). That drives an eyebrow-raising test result:
- **Senior estimator:** $\text{MAE} = 1.2804\text{ pp}$, yet **$R^2 = -0.1331$** (negative!).
- **Mezzanine estimator:** $\text{MAE} = 13.9612\text{ pp}$, **$R^2 = 0.0264$**.

Why negative $R^2$ alongside small MAE? Because average loss $\bar{y}$ hugs zero, giving tiny total variance in the denominator of $R^2$—so even a few squared misses on rare extreme-tail defaults blow past total variance. **Lesson:** on rare-event tail targets, ML surrogates are **first-pass screening tools only**, never blind Monte Carlo replacements.

### What Actually Protects Each Tranche? (Feature Importance)

- **`equity_tranche_pct` is Rank 1 for both** Senior ($0.156$) and Mezzanine ($0.178$)—first-loss depth drives everything.
- **Classic waterfall surprise:** `mezzanine_tranche_pct` is **Rank 2 for Senior** ($0.145$) but plunges to **Rank 8 for Mezzanine** ($0.089$). Why? Because Mezzanine *cannot shield itself*—what protects Mezzanine is the Equity (Rank 1) and Reserve Fund (Rank 2, $0.145$) stacked *below* it!
- **`reserve_fund_pct` outranks `asset_correlation`** on both tranches (and collateral `avg_ltv_pct` climbs from Rank 5 on Senior to Rank 3 on Mezzanine, since Mezzanine gets breached far more often).

### Grid Screening, Cliff Edges, and Extrapolation Danger

Sweeping `senior_tranche_pct` from 65% to 85% (fixing Mezzanine at 15%) shows Senior loss staying tiny through 75% (0.02%–0.17%), then leaping off a **cliff at 75%–77%** (0.4245% → 1.5032% at 79%). Beyond 79%, predictions wobble down slightly (1.05% → 0.71% → 0.77%)—**finite-sample tree noise violating waterfall monotonicity**. Two hard production rules follow:
1. **Buffer left of the cliff** (e.g., 67%–71% Senior) and always **re-validate shortlisted deals with full Monte Carlo**.
2. **Watch for extrapolation risk:** Give an axis-aligned tree ensemble (`XGBRegressor` / `RandomForestRegressor`) an out-of-domain deal—say, `pool_size_cr = 5,000` or **subprime** `avg_bureau_score = 550`—and it simply **clamps** to boundary training leaves, dangerously understating losses. Check training quantiles first and fall back to Monte Carlo outside domain support.

Up next in **Week 12 (Value at Risk for Credit Risk)**: quantifying those full correlation-driven tail distributions with **Credit VaR**, transition matrices, **CreditMetrics**, and **CreditRisk+**.

---

# Exam Cheat Sheet: Key Points to Write

## Key Terms & Plain-English Meanings

| Term / Acronym | Plain-English Meaning |
| :--- | :--- |
| **$RWA$ (Risk-Weighted Assets)** | Loan exposures multiplied by regulatory risk weights; drives required equity capital ($8\%$ Basel / $11.5\%$ RBI). |
| **Syndication / Novation / Participation** | Pre-funding shared loan / post-origination legal exit with borrower consent / post-origination cash-flow share keeping bank as sole lender of record. |
| **CDS / TRS / Loan Portfolio Swap** | Binary default hedge ($\approx PD \times LGD$) / total-return swap (credit + market swings) / bilateral sector-basket cash-flow swap. |
| **SPV & True Sale** | Standalone, **bankruptcy-remote** vehicle buying pooled loans via an absolute **non-recourse** sale (derecognised from bank books). |
| **ABS / MBS vs. CDO / CLO** | Securities backed by homogeneous retail pools (law of large numbers) vs. heterogeneous corporate/CRE debt needing obligor-level analysis. |
| **Attachment / Detachment Point** | Loss threshold where a tranche *starts* taking hits (its subordination cushion) vs. where it is 100% wiped out. |
| **OC & LoC** | **Over-collateralisation** (pool > issued bonds) and third-party **Letter of Credit** (external guarantee distinct from originator). |
| **HHI** | Herfindahl-Hirschman Index ($\sum w_i^2$) measuring sector concentration ($1.0$ = single sector; shrinks with diversification). |
| **Balance Sheet vs. Arbitrage CDO** | Own originated loans (gives capital relief) vs. open-market assets bought for yield-spread arbitrage (zero capital relief). |
| **LTV / $\text{pp}$ / Zero-Inflation** | Loan-to-Value ratio (higher LTV → less collateral cushion → higher $LGD$) / percentage points / target mostly equal to zero ($95.5\%$ Senior, $78.8\%$ Mezz). |

## If Asked in the Exam

1. **Compare Syndication, Novation, and Participation (plus when to pick Securitisation):** Hit timing (pre- vs. post-funding), legal title, borrower consent, "skin in the game," governance consultation clauses, Indian NBFC co-lending, and why thousands of small retail loans force securitisation.
2. **Explain Securitisation Architecture, Waterfall & Credit Enhancement:** Cover the three nodes, true sale, bankruptcy remoteness, non-recourse, ABS vs. CDO (law of large numbers), Senior/Mezz/Equity roles, dual-direction waterfall, **Conservation of Total Pool Risk**, and the 4-layer protection sequence (OC → Equity → reserve fund / external LoC → Mezzanine → Senior).
3. **Evaluate Benefits vs. Strategic Limitations (incl. $2 \times 2$ Matrix):** Pair capital relief ($RWA$ drop), liquidity recycling, and Balance Sheet vs. Arbitrage CDOs against transaction fees, moral hazard, regulatory risk-transfer tests, and **correlation spikes** ($\rho = 0.10 \to 0.60$ doubling dispersion across 40 sectors; 2008 GFC).
4. **Calculate Tranche Losses or Capital Relief:** Track Equity → Mezzanine → Senior sequentially (don't forget OC first if present!). For capital relief, sum $(\text{sold slice} \times RW) \times \text{capital ratio}$ ($8\%$ Basel or $11.5\%$ RBI).
5. **Critique ML Surrogate Estimators for Tranche Loss:** Contrast the two datasets (5,000 loans in 1 deal vs. 6,000 whole deals), explain why **zero-inflation** produces negative $R^2$ alongside low MAE, interpret why `mezzanine_tranche_pct` drops from Rank 2 (Senior) to Rank 8 (Mezz), note cliff-edge buffering & tree monotonicity noise, and warn about **extrapolation clamping** on subprime/oversized pools.

## Common Traps to Avoid

- **Saying securitisation "eliminates" credit risk or guarantees capital relief:** By Conservation of Total Pool Risk it only *redistributes* risk, and retaining first-loss Equity or giving guarantees can void capital relief.
- **Confusing Arbitrage CDOs with Balance Sheet CDOs:** Buying external bonds for spread arbitrage gives **zero** regulatory capital relief.
- **Assuming Equity in securitisation = bank common stock or fixed coupon:** It is the SPV's unrated residual claim ($0\%$ stated coupon; $\text{Assets} - \text{Liabilities}$).
- **Trusting low MAE / negative $R^2$ or out-of-domain tree predictions:** Axis-aligned trees (`XGBRegressor` / `RandomForestRegressor`) violate monotonicity slightly near cliffs and clamp to boundary leaves on subprime or oversized pools—always fall back to Monte Carlo.
