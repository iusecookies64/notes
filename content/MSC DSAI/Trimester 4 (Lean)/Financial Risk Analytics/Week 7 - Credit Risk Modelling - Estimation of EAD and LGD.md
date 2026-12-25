> [!info] Beginner-Friendly Lean Notes
> **What This Week Answers:** Once a borrower defaults, **how much money is actually unpaid on that day ($EAD$)** and **what fraction does the bank permanently lose after selling collateral and paying legal fees ($LGD$)**—and why do recessions, loan length, and messy records blow up simple estimates?
> **Read Time:** ~10 min | **Full Detailed Notes:** [Open Original Note](<../../Trimester 4/Financial Risk Analytics/Week 7 - Credit Risk Modelling - Estimation of EAD and LGD.md>)
> *(Currency key: **₹** = Indian Rupees; 1 lakh = 100,000; 1 crore = 100 lakh = 10 million.)*

# The Big Picture: Finishing the Expected Loss Engine

Week 6 tackled **$PD$** (Probability of Default — *will* the borrower fail?). **Week 7** completes the Expected Loss formula:
$$
EL = PD \times EAD \times LGD
$$
- **$EAD$** (Exposure at Default): Total unpaid **principal** plus unpaid **accrued interest** owed on the exact day default strikes.
- **$LGD$** (Loss Given Default): The fraction of $EAD$ permanently lost after selling pledged assets (**collateral**) and subtracting collection/legal costs.

Why does $EAD$ matter *before* $LGD$? Because a $40\%$ $LGD$ barely scratches a tiny balance, yet wipes out **₹40 crore** of bank equity (**capital reserves**) on a ₹100 crore loan! And unlike $PD$ (driven mostly by borrower health), $EAD$ and $LGD$ depend heavily on **loan contract design**. Week 7 explores **facility types** (`7.1`) $\to$ **behavioral & legal drivers** (`7.2`) $\to$ **LGD waterfalls, Downturn LGD & Basel Maturity Adjustments** (`7.3`) $\to$ **EAD behavioral vs. regulatory models** (`7.4`) $\to$ **data bias, model clashes & governance** (`7.5`) $\to$ **applied CCF, discounted LGD & MRM validation labs** (`7.6`).

---

# 7.1 Types of Exposures: Term Loans vs. Revolving Credit

First, split all bank **credit facilities** (lending arrangements) across the balance-sheet line:
- **Fund-Based Lending:** Direct cash leaves the bank (short-term loans, term loans, cash credits, overdrafts, credit cards).
- **Non-Fund-Based Lending:** **Off-balance-sheet** promises—such as **Letters of Credit (LCs)** and **Bank / Performance Guarantees**—where the bank earns fee income upfront with zero cash out, acting as a **contingent liability** (a backup payment promise that turns into a real defaulted loan *only* if the client fails to pay a third party). Banks bring these into $EAD$ and **RWA** (Risk-Weighted Assets — risk-scaled exposure setting required equity) by multiplying by a **Credit Conversion Factor ($CCF \in [0, 1]$)**.

## Three Types of Funded Loans (and the Evergreen Trap)

| Dimension | Short-Term Loans | Long-Term (Term) Loans | Revolving Credit Facilities |
| :--- | :--- | :--- | :--- |
| **Length (Tenure)** | $\le 1$ year | $> 1$ year (often 3–5 yrs, up to ~10 yrs) | Multi-year ($\ge 1$ yr; may be **evergreen**) |
| **Purpose** | Seasonal **working capital** (**inventory** & unpaid customer bills) | **Fixed assets** (factories, machinery) | Ongoing daily cash-flow liquidity (**Cash Credit [CC]**, **Overdraft [OD]**, **Credit Cards**) |
| **Cash Flow & Payoff** | Paid when short-term **current assets** turn into cash | Lump-sum out; repaid on a fixed **amortizing schedule** (shrinking principal) | Draw, repay, and redraw repeatedly up to a **sanctioned limit**; interest charged only on daily drawn balance |
| **Pre-Default $EAD$** | Cyclical within 1 year | Predictably shrinks over time | **Volatile—spikes sharply right before default!** |

> [!warning] The Danger of "Evergreen" Revolving Lines
> An **evergreen clause** renews a credit line automatically at maturity unless the bank cancels it. That skips mandatory annual credit reviews—hiding slow financial decay until disaster strikes!

## Why Facility Type Drives BOTH $EAD$ and $LGD$

- **Term Loan $EAD$:** Fully handed out on Day 1, zero unused room left, balance shrinks down the repayment schedule:
  $$
  EAD_{\text{term loan}} \approx \text{Outstanding Principal} + \text{Accrued Interest}
  $$
- **Revolving Credit $EAD$:** Splits into **Drawn Balance** + **Undrawn Commitment** ($\text{Limit} - \text{Drawn}$). When trouble hits, cash-starved companies and distressed cardholders do a **"run to default"**—grabbing every remaining rupee of unused credit before other banks shut them out! *(This creates a real-time bank dilemma: freezing the line too early can accidentally kill a temporarily stretched good client, while waiting lets them max out the line before failing!)* Therefore:
  $$
  EAD_{\text{revolving}} = \text{Drawn Amount} + \left(\text{Undrawn Commitment} \times CCF\right)
  $$
  Empirically, $CCF$ averages ~**$0.25$** for healthy firms in calm times, but jumps toward **$0.85$** in severe distress!
- **Spillover into $LGD$ (Double Blow!):** Since $LGD = 1 - \frac{\text{Net Recovery}}{EAD}$, extra pre-default borrowing dilutes fixed collateral! Example: a ₹20 cr line secured by an ₹8 cr warehouse—if drawn $EAD$ doubles from ₹8 cr to ₹16 cr right before default, recovery drops from $100\%$ to $50\%$ and **$LGD$ jumps from $0\%$ to $50\%$**! Under **Basel III**, this sparks a 4-stage drain: `Distress` $\to$ `Run to default spikes EAD` $\to$ `Diluted collateral spikes LGD` $\to$ `Higher PD, EAD & LGD multiply into severe unexpected losses draining capital`.

**Worked Examples:**
1. *Facility Classification:* A 4-year machinery loan repaid from operating cash is a **term loan** (predictable shrinking $EAD$, stronger collateral coverage); a flexible working-capital line is **revolving** (needs $CCF$ and collateral-dilution adjustments).
2. *USD 5M Showdown:* **Borrower A** (term loan amortized to USD 4.2M) $\implies EAD_A = \mathbf{\text{USD }4.20\text{M}}$. **Borrower B** (USD 5M revolver, USD 2M drawn, USD 3M undrawn):
   - Baseline $CCF = 0.65 \implies EAD_B = 2 + 3(0.65) = \mathbf{\text{USD }3.95\text{M}}$ (nearly double its ledger balance!).
   - Accelerating distress ($CCF = 0.85$) $\implies EAD_B = \mathbf{\text{USD }4.55\text{M}}$ (now **higher** than Borrower A's term loan!).
   - Strict covenant controls ($CCF = 0.20$) $\implies EAD_B = \mathbf{\text{USD }2.60\text{M}}$ (saves USD 1.95M of exposure!).

> [!warning] Three Classic Exposure Myths
> 1. **Sanctioned limit $\neq EAD$:** The limit is roughly a ceiling; expected $EAD$ blends drawn balance plus $CCF$-weighted undrawn room.
> 2. **Flexibility itself isn't the villain:** The danger comes specifically from **distress drawdowns** and unmonitored **evergreen** rollovers.
> 3. **$EAD$ is never static:** It shifts daily via repayments or liquidity drawdowns—which modern banks monitor using **NLP contract parsing** (reading credit agreements/**term sheets**), **transactional anomaly detection** (spotting sudden jumps like USD 50k $\to$ 200k), **dynamic ML $CCF$ models**, and automated line-freeze alerts.

---

# 7.2 Key Drivers of $EAD$ and $LGD$

Static Day-1 numbers fail miserably in recessions because $PD$, $EAD$, and $LGD$ **rise together**. *Truck-fleet story:* A USD 20M line has USD 8M drawn and $35\%$ $LGD$ in calm times (conditional loss $= 8 \times 0.35 = \mathbf{\text{USD }2.8\text{M}}$). In a freight crash, the firm draws to USD 15M while flooded truck auctions cut recovery from $65\%$ to $50\%$ ($LGD = 50\%$)—pushing loss to $15 \times 0.50 = \mathbf{\text{USD }7.5\text{M}}$ (**$2.6\times$** higher!).

## Three Core Drivers of $EAD$
1. **Outstandings vs. Undrawn Commitments & Moral Hazard:** **Moral hazard** (taking riskier actions when someone else eats the loss) pushes dying firms to grab unused credit lines—if emergency cash saves them, owners win; if they still fail, the bank eats the extra loss!
2. **Loan Equivalency Factor ($LEF$ or $LEQ$):** Think of an unused credit line as a borrower's **option** to grab cash whenever needed. **$LEF \in [0, 1]$** is the internal **behavioral** version of $CCF$ (calibrated from past defaulters):
   $$
   EAD \approx \text{Outstandings} + \left(LEF \times \text{Undrawn Commitment}\right)
   $$
   Typical $LEF$ ranges: **Investment-grade corporates** ($\ge \text{BBB-}$, other funding options) $\approx \mathbf{10\%}$; **mid-market firms** $\approx \mathbf{40\%}$; **distressed high-yield / credit cards** **$> 80\%$**.
   - *Worked check:* USD 20M line, USD 8M drawn (USD 12M undrawn): at $LEF = 0.40 \implies EAD = \mathbf{\text{USD }12.8\text{M}}$; downgrade to $LEF = 0.60 \implies \mathbf{\text{USD }15.2\text{M}}$ (every $+0.10$ in $LEF$ adds $+0.10 \times 12\text{M} = \mathbf{+\text{USD }1.2\text{M}}$!).
3. **Loan Covenants vs. Information Asymmetry:** **Loan covenants** (legal clauses—affirmative reporting, negative bans on new debt/asset sales, financial ratios like **debt-to-EBITDA**) give the bank a counter-**embedded option** to freeze unused limits. *Catch:* Because of **information asymmetry** (borrowers see cash drying up weeks before quarterly statements reach the bank), borrowers often win the race and draw cash before legal freezes take effect!

## Three Core Drivers of $LGD$ (Post-Default Workout)

After default, the bank runs a **workout** (collections, restructuring, or court liquidation) where $LGD = 1 - \text{Net Recovery Rate}$:
1. **Collateral Quality, Liquidity & Haircuts:** Liquid assets (cash, government bonds, prime homes) sell fast near market price; specialized factories or half-built plants suffer steep forced-sale discounts called **collateral haircuts** *(distinct from a debt-restructuring haircut where lenders forgive debt!)*—and prices collapse right when recessions hit.
2. **Seniority & Liens:** In bankruptcy, assets flow down the **capital structure** (shareholders wiped out first!). Lenders holding a registered **lien** (**first-lien senior secured**) collect first ($LGD \approx 20\%$), while **junior unsecured** lenders wait behind senior debt and statutory **super-priority** claims (unpaid wages and taxes), suffering $LGD \approx 80\%\text{–}90\%$.
3. **Direct & Indirect Workout Costs:** Subtract **direct costs** (lawyers, auctioneers, security) from **gross recovery** to get **net recovery**—and remember **indirect opportunity costs**: workouts drag on for **$2\text{–}5$ years** depending on national **insolvency/bankruptcy laws**, tying up cash and eroding its **time value**. *Golden banking rule:* Certain cash today beats slightly bigger, delayed, uncertain cash years later!

**Three Quick $LGD$ Number Checks:**
- *Recovery Waterfall:* USD 10M default; gross collateral sale USD 6.5M minus USD 0.5M legal/auction fees $=$ **USD 6.0M net recovery** ($60\%$) $\implies LGD = \mathbf{40\%}$, loss = USD 4.0M. *(Using gross USD 6.5M wrongly understates $LGD$ as $35\%$!)*
- *Normal vs. Downturn:* USD 10M secured loan; recovery falls $65\% \to 50\%$ in a recession $\implies$ loss jumps USD 3.5M $\to$ **USD 5.0M** (**$+43\%$**!).
- *Seniority Gap:* Two USD 5M loans in a downturn—senior secured ($70\%$ recovery $\to$ **USD 1.5M** loss) vs. junior unsecured ($10\%$ recovery $\to$ **USD 4.5M** loss — **$3\times$** worse!).

*(Modern AI/ML operationalizes this via a 4-step loop: dynamic $LEF$ models using debt-to-EBITDA, segmented recovery ML + **text mining** workout files for costs, NLP tracking of covenants and legal **charges** on **syndicated** multi-bank loans, and macro stress linkage.)*

---

# 7.3 $LGD$ Modelling: Waterfalls, Downturn $LGD$ & Maturity Adjustments

## Market $LGD$ vs. Workout $LGD$ & The Corporate Waterfall

- **Market $LGD$ (Traded Bonds):** Measured from a defaulted bond's trading price **~30 days after default** as a % of **face (par) value** (waiting 30 days avoids day-1 panic selling by funds banned from holding defaulted debt; e.g., USD 380 on USD 1,000 $\to 38\%$ recovery, $62\%$ $LGD$).
- **Workout (Economic) $LGD$ (Bank Loans):** Actual multi-year recoveries minus workout costs, **discounted back to default day** as a fraction of $EAD$. *(Desks also occasionally infer pre-default **implied market $LGD$** from bond yields.)*

**Historical US Corporate Bond Recovery Waterfall** (payout flows strictly top-down—senior tiers get $100\%$ before junior tiers get a cent!):

| Seniority Tier (**Tranche**) | Average Recovery | Average $LGD$ |
| :--- | :---: | :---: |
| **Senior Secured** | $52.2\%$ | $47.8\%$ |
| **Senior Unsecured** | $37.2\%$ | $62.8\%$ |
| **Senior Subordinated** | $31.0\%$ | $69.0\%$ |
| **Subordinated** | $31.4\%$ *(tiny sample noise)* | $68.6\%$ |
| **Junior Subordinated** | $24.7\%$ | $75.3\%$ |

*(Worked check: Three USD 10M bonds on the same issuer lose USD 4.78M [senior secured], USD 6.28M [senior unsecured], and USD 6.86M [subordinated] $\to$ total loss USD 17.92M / blended $LGD = \mathbf{59.7\%}$! Lower priority demands wider **credit spreads**.)*
- **Bimodal reality:** Individual bank loan $LGD$s aren't bell-shaped—they are **U-shaped (bimodal)**, piling up near **$0\%$** (strong collateral or **cures**—borrowers who pay back arrears after 90 DPD and return to normal!) and near **$100\%$** (unsecured wiped-out estates).

## Negative Default–Recovery Correlation & Downturn $LGD$

In recessions, defaults surge *and* flooded asset auctions crush recovery rates at the exact same time (**strong negative correlation**):
- **High-yield boom:** $1\%$ default rate, $45\%$ $LGD \implies$ ₹0.45 cr loss per ₹100 cr.
- **High-yield recession:** $10\%$ default rate, $70\%$ $LGD \implies$ **₹7.00 cr** loss (**$15.56\times$** jump—over $55\%$ worse than assuming calm-period $LGD$!).

Using boom-period averages creates a **pro-cyclical trap** (too little capital before a crash). So alongside normal **Through-the-Cycle (TTC) $LGD$**, Basel mandates **Downturn $LGD$** (anchored to peak-recession recovery lows) for capital!

> [!warning] Four Dangerous $LGD$ Myths
> 1. **$LGD$ is NOT constant**—it spikes in recessions.
> 2. **Senior secured does NOT mean $0\%$ $LGD$**—haircuts & legal costs leave ~48% average bond loss!
> 3. **Unsecured does NOT mean $100\%$ $LGD$**—unsecured corporate debt still recovers **$20\%\text{–}40\%$** on average.
> 4. **Loan length (maturity) is NOT minor**—extending tenure can raise capital by **$> 50\%$**!

## The Basel II Maturity Adjustment ($MA$)

Why is a 5-year loan riskier than an identical 1-year loan even over a 1-year capital window? Because of **(1) tenor risk** (more years for bad luck) and **(2) credit migration risk**: if a borrower gets downgraded (e.g., $\text{AAA} \to \text{BBB}$), market spreads jump—and under **mark-to-market** pricing, a 5-year loan locked into an old low interest rate drops far more in value than a 1-year loan maturing soon!

Under **Basel II IRB**, Risk-Weighted Assets multiply by the **Maturity Adjustment ($MA$)** (calibrated from **KMV** structural migration models):
$$
RWA = 12.5 \times EAD \times LGD \times (WCDR - PD) \times MA
$$
$$
MA = \frac{1 + (M - 2.5) \times b}{1 - 1.5 \times b}, \qquad b = \left[0.11852 - 0.05478 \times \ln(PD)\right]^2
$$
- **$12.5 = 1/0.08$** converts unexpected capital to $RWA$; **$(WCDR - PD)$** isolates unexpected crisis defaults; **$M$** is effective maturity in years (decimal $PD$ inside $\ln(PD)$).
- **Two key algebraic facts:**
  1. At **$M = 1$ year**, $MA(1) = 1.0$, and $MA = 1 + \frac{(M-1)b}{1-1.5b}$ grows **linearly** with $M$.
  2. **$MA$ moves INVERSELY with $PD$!** Lower $PD$ (safer AAA borrower) makes $b$ larger and $MA$ higher—because an AAA borrower has *far more room to get downgraded* than a BBB firm already near junk! *(Total dollar $RWA$ for AAA is still much smaller because $WCDR - PD$ is tiny.)*
- **Worked Example:** A-rated book, $PD = 0.1\% = 0.001$, $M = 2.5$ yrs:
  - $\ln(0.001) = -6.9078 \implies b = [0.11852 - 0.05478(-6.9078)]^2 = (0.49693)^2 \approx \mathbf{0.247}$.
  - $MA = \frac{1 + (2.5 - 2.5)(0.247)}{1 - 1.5(0.247)} = \frac{1}{0.6295} \approx \mathbf{1.59}$ — extending maturity from 1 to 2.5 years hikes capital by **$+59\%$**!

*(Modern 7-step $LGD$ pipeline: (1) seniority baseline $\to$ (2) collateral quality & **LTV** [Loan/Value] $\to$ (3) Downturn $LGD$ $\to$ (4) Basel $MA$ $\to$ (5) workout costs & **survival analysis** for **right-censored** open court cases [never drop unfinished slow workouts!] $\to$ (6) **AVMs** [Automated Valuation Models] for live collateral tracking $\to$ (7) stress-tested ML models.)*

---

# 7.4 $EAD$ Modelling: Behavioural $LEF$ vs. Regulatory $CCF$

- **Behavioural $LEF$ (Retrospective on Past Defaults):** Track historical defaulters from observation-day utilization $a\%$ (e.g., 12 months before default) to default-day utilization $b\%$:
  $$
  LEF = \frac{b\% - a\%}{100\% - a\%} = \frac{\text{Drawn}_{\text{default}} - \text{Drawn}_{\text{obs}}}{\text{Sanctioned Limit} - \text{Drawn}_{\text{obs}}}
  $$
  *(Edge case: when $a\% \approx 100\%$, denominator $\approx 0 \to$ unstable!)*
  - *Worked Example:* Utilization jumps from $a = 30\%$ to $b = 90\% \implies LEF = (90 - 30)/(100 - 30) = 60/70 \approx \mathbf{85.7\%}$ (used ₹60 cr of ₹70 cr spare room on a ₹100 cr line!).
- **Regulatory $CCF$ (Standardised Credit Equivalent):** Converts undrawn room via fixed regulator tables: $\text{Credit Equivalent} = CCF \times \text{Undrawn}$, $EAD = \text{Drawn} + (CCF \times \text{Undrawn})$, $RWA = EAD \times \text{Risk Weight}$.
  - *Worked Example:* ₹250 lakh cash credit, ₹150 lakh drawn (₹100 lakh undrawn), $20\%$ $CCF \implies$ Undrawn equivalent $= \text{₹}20\text{ lakh} \implies$ **$EAD = \text{₹}170\text{ lakh}$** (at $100\%$ RW and $8\%$ capital = ₹13.6 lakh capital).

| Dimension | Behavioural $LEF$ | Regulatory $CCF$ Table |
| :--- | :--- | :--- |
| **Basis** | Bank's own past default drawdown data | Fixed supervisory % by facility class |
| **Granularity & Scope** | Borrower/rating specific (**Advanced IRB** with floors) | Uniform (**Standardised** & IRB floor/benchmark) |
| **Trade-off** | Precise & risk-sensitive; heavy data/validation cost | Simple & comparable; ignores individual behavior |

## Critical Contract Trap: Staged Project-Loan Disbursements!

In **project finance**, banks release big loans in milestone-gated stages (the second banking meaning of **tranche**!) where **the bank holds the option** to unlock future stages only after checking progress. Because the borrower *cannot* touch locked stages in distress, **$CCF$ applies ONLY to the active stage ($0\%$ on locked stages)!**
- *Worked Example:* ₹700 cr project loan; **only Stage 1 (₹150 cr)** is active (₹50 cr drawn, ₹100 cr undrawn); Stages 2–3 (₹550 cr) are locked; $20\%$ $CCF$:
  - **Correct $EAD$:** $50 + 20\%(100) = \mathbf{\text{₹}70\text{ cr}}$.
  - **Erroneous naive $EAD$ (applying $CCF$ to full ₹650 cr unused):** $50 + 20\%(650) = \mathbf{\text{₹}180\text{ cr}}$—overstating exposure by **₹110 cr ($> 2.5\times$)**! *(Modern **NLP contract parsing** scans PDFs to separate active vs. bank-gated tranches automatically, alongside sequence ML models and XAI.)*

---

# 7.5 Real-World Issues: Data Bias, Model Uncertainty & Governance

Two hidden traps sit beneath $EL = PD \times EAD \times LGD$: **(1) Temporal disconnect** (fitting on calm 2015–19 data and suffering $55\%$ $LGD$ vs. $30\%$ predicted in a 2020 shock), and **(2) Broken independence** (multiplying standalone averages assumes independence, yet $PD$, $EAD$, and $LGD$ jump *together* in crises!).

1. **Data Quality & MNAR Proxy Bias (The #1 Constraint):** $PD$ suffers from sparse defaults/class imbalance; $EAD$ suffers from unlogged mid-year limit cuts; $LGD$ suffers from messy collateral files and **censoring** (open 2–5 yr workouts). Replacing missing files with benign industry averages creates huge bias because missingness is **Missing Not at Random (MNAR)** (problem assets have missing files!).
   - *Worked Audit (500 defaulted loans):* $70\%$ clean ($35\%$ true $LGD$); $30\%$ missing assigned a $30\%$ industry proxy $\implies$ modelled $LGD = 0.70(35\%) + 0.30(30\%) = \mathbf{33.5\%}$. Audit finds the missing $30\%$ are distressed niche properties with **$50\%$ true $LGD$** $\implies$ true $LGD = \mathbf{39.5\%}$—a **$6.0\text{ pp}$ ($15.2\%$ relative) under-provisioning shortfall**!
2. **Model Uncertainty (TTC vs. PIT Clash) & Frontline Intelligence:**
   - *XYZ Inc. (BB-rated) Example:* Empirical TTC rating assigns **$1.5\%$ $PD$** (lags sudden stress), while widening bond spreads ($300 \to 500\text{ bps}$) imply **$8.0\%$ PIT $PD$** (overshoots due to panic **liquidity premia**). Banks resolve the $6.5\text{ pp}$ gap via **regime-aware ensembles** (e.g., $\sim 3.0\%$) plus **frontline branch intelligence**—fresh balance sheets, certified **stock statements** (inventory/receivable checks on cash credits), and fast covenant action.
3. **Basel Tiers, IFRS 9 & RAROC Materiality:**

| Requirement | Standardised | Foundation IRB (F-IRB) | Advanced IRB (A-IRB) |
| :--- | :--- | :--- | :--- |
| **$PD$** | External ratings | **Bank internal** (+ floor) | **Bank internal** (+ floor) |
| **$LGD$, $EAD$/$CCF$, $M$** | Supervisory weights/tables | **Supervisory fixed** | **Bank internal** (Downturn $LGD$, dynamic $EAD$) |

Under **RAROC** ($\frac{\text{Revenue} - \text{Funding} - \text{OpEx} - EL}{\text{Economic Capital}} > \text{Hurdle Rate}$), modeling complexity must match **economic materiality**: vault-secured **gold loans** at $60\%\text{–}70\%$ LTV don't need heavy ML, whereas multi-hundred-crore corporate and housing books under A-IRB earn huge capital savings from precision modeling. All A-IRB ML requires **4 governance pillars**: pre-model data screening, ensemble uncertainty checks, **SHAP** XAI monotonicity checks, and automated backtesting/drift alerts.

---

# 7.6 Applied Labs: $CCF$ Regression, Discounted $LGD$ & MRM Validation

## Part 1: Simulating $CCF$ & Economic $LGD$ (`Live_EAD_LGD_Simulation1.ipynb`)

- **Empirical $CCF$ Regression ($1{,}200$ revolvers $\to$ only $130$ defaulted):** Always compute realized $CCF$ **strictly on defaulted accounts**, clipped to $[0, 1]$ (fixing negative paydowns and $>1$ over-limit fees/cuts). Mean realized $CCF = \mathbf{14.1\%}$. Univariate OLS predicting $CCF$ from `utilization_pre_default` alone bombs with test **$R^2 = \mathbf{-0.102}$** (worse than guessing the average!)—proving static utilization misses drawdown speed, rating drops, and covenants!
- **Undiscounted vs. Economic (Discounted) $LGD$ ($400$ defaults, $r = 9\%$):** Discounting delayed recovery via $\text{Recovered}_{\text{total}} / (1 + r)^{t_i/12}$ (single-payment timing proxy; real banks discount each cash flow on its exact date) lifts mean $LGD$ from **$76.8\%$ to $79.4\%$ ($+2.6\text{ pp}$)**. Since $(1+r)^{t/12} > 1$, **Economic $LGD \ge$ Undiscounted $LGD$ always**, with the biggest gap on slow multi-year workouts—explaining why Basel mandates **economic (discounted) $LGD$**!

## Part 2: Independent MRM Validation Under Drift (`Lab_ModelValidation_TwoModelComparison.ipynb`)

An independent **Model Risk Management (MRM)** team benchmarks **Logistic Regression** vs. **Random Forest** (`300` trees, `max_depth=6`) across development vs. drifted current data on **three pillars**:
1. **Pillar 1 — Feature Drift via PSI (Population Stability Index):** Cut dev data into 10 quantile bins (outer edges $\pm\infty$, floor proportions at $10^{-4}$):
   $$
   \text{PSI} = \sum_{j=1}^{10} (p_{\text{cur}, j} - p_{\text{dev}, j}) \ln\!\left(\frac{p_{\text{cur}, j}}{p_{\text{dev}, j}}\right) \ge 0
   $$
   *(Symmetric KL divergence!)* Zones: **`< 0.10` STABLE**, **`0.10–0.25` WATCH**, **`>= 0.25` SIGNIFICANT SHIFT**.
2. **Pillar 2 — Discrimination Stability ($\Delta\text{AUC} = \text{AUC}_{\text{dev}} - \text{AUC}_{\text{cur}}$):** Random Forests often score higher in dev yet decay faster when top split features drift!
3. **Pillar 3 — Calibration Back-Test (Exact Binomial Test):** Tests $H_0: p_{\text{true}} = \bar{p}$ comparing observed defaults $k$ vs. mean predicted $\bar{p}$ (`binomtest(k, n, p=avg_pd)`): **$p > 0.05$ passes**; **$p \le 0.05$ fails** (under-prediction = reserve shortage; over-prediction = lost business).

*MRM Sign-Off Rule:* For capital/provisions, **passing calibration beats a tiny AUC edge** (pick the stable, calibrated model for interim approval; biased high-AUC rivals need **recalibration**). Full production sign-off also needs **4 extra checks**: **(1) score-level PSI**, **(2) decile/bucket calibration** (**Hosmer–Lemeshow** / **Brier score**—so tail errors can't cancel in the mean!), **(3) correlated defaults / macro stress** (binomial test assumes independent defaults), and **(4) XAI / fairness / governance**.

---

# Quick Exam Cheat Sheet

## Plain-English Word List

| Term | Simple Meaning |
| :--- | :--- |
| **Fund-Based vs. Non-Fund-Based** | Direct cash loan vs. off-balance-sheet promise (**LC / Bank Guarantee**) converting only if client fails. |
| **Term Loan vs. Revolving Line** | Fixed shrinking payoff schedule vs. reusable limit (**CC/OD/card**) prone to **run to default** & **evergreen** risk. |
| **$CCF$ vs. $LEF$ ($LEQ$)** | Fraction of unused credit drawn before default: supervisory table ($CCF$) vs. internal behavioral estimate ($LEF$). |
| **Covenants / Moral Hazard** | Bank's legal freeze clauses (counter-option) vs. distressed borrower's incentive to grab spare cash first. |
| **Collateral Haircut / Lien / Seniority** | Forced-sale asset discount / legal claim on an asset / repayment priority order in bankruptcy (**waterfall**). |
| **Market vs. Economic (Workout) $LGD$** | Bond price ~30 days post-default vs. multi-year net recoveries **discounted** back to default day. |
| **Downturn $LGD$ / Cure Rate** | Peak-recession $LGD$ mandated by Basel / share of technical $90$-DPD defaults that repay and recover. |
| **Basel II Maturity Adjustment ($MA$)** | Multi-year capital multiplier for **credit migration** risk ($MA = 1$ at $M = 1$; higher in % for low-$PD$ AAA loans!). |
| **Staged Tranche / MNAR Proxy Bias** | Bank-gated loan installment ($0\%$ $CCF$ while locked!) / missing distressed records wrongly filled with calm averages. |
| **PSI / Exact Binomial Back-Test** | Input drift score (`<0.10` stable, `>=0.25` shift) / portfolio-level calibration check ($p > 0.05$ passes). |

## How to Answer Typical Subjective Exam Questions

1. **"Contrast Term Loans and Revolving Credit Facilities, and explain how distress drawdowns hit both $EAD$ and $LGD$."** — Show $EAD_{\text{term}} \approx \text{Principal} + \text{Accrued Interest}$ (shrinks predictably) vs. $EAD_{\text{rev}} = \text{Drawn} + (CCF \times \text{Undrawn})$ (spikes via **run to default** and **moral hazard**; cite USD 5M example where $CCF = 0.85$ pushes revolver $EAD$ to USD 4.55M > USD 4.20M term loan). Explain collateral dilution (doubling $EAD$ on an ₹8 cr warehouse jumps $LGD$ from $0\% \to 50\%$) + evergreen risk and the bank's freeze dilemma.
2. **"Explain the key drivers of $LGD$, Market vs. Workout $LGD$, and why Basel mandates Downturn $LGD$ and Economic discounting."** — Cover collateral liquidity/haircuts, seniority waterfall (52.2% senior secured down to 24.7% junior subordinated; bimodal bank $LGD$ from cures), and direct + indirect workout costs (USD 6.5M gross − USD 0.5M costs $\to 40\%$ net $LGD$, not 35%). Explain negative default–recovery correlation (high-yield loss jumps $15.56\times$ in recessions $\to$ **Downturn $LGD$** stops pro-cyclicality) and lab discounting ($r = 9\%$ lifts mean $LGD$ from $76.8\% \to 79.4\%$).
3. **"Explain the Basel II Maturity Adjustment ($MA$)—why does longer maturity raise capital, and why is $MA$ higher for AAA than BBB?"** — Cite tenor risk + 1-year **credit migration** downgrade causing steeper mark-to-market price drops on longer fixed loans. Write $RWA = 12.5 \times EAD \times LGD \times (WCDR - PD) \times MA$ and $MA = \frac{1 + (M-2.5)b}{1-1.5b}$ ($b = [0.11852 - 0.05478\ln(PD)]^2$). Note $MA(1) = 1$, linear rise in $M$, and inverse link with $PD$ (AAA has more notches to fall; cite A-rated $PD = 0.1\%, M = 2.5 \implies b = 0.247, MA = 1.59$ = $+59\%$ capital!).
4. **"Compare Behavioural $LEF$ vs. Regulatory $CCF$, and explain the Staged Disbursement trap."** — Give $LEF = (b\%-a\%)/(100\%-a\%)$ ($30\% \to 90\% \implies 85.7\%$) vs. supervisory $CCF$ tables (₹250L CC, ₹150L drawn, $20\%$ $CCF \to$ ₹170L $EAD$). Contrast A-IRB precision vs. Standardised simplicity. Explain project-finance bank-gated tranches (bank holds option $\to 0\%$ $CCF$ on locked Stages 2–3: **₹70 cr** correct vs. **₹180 cr** naive error!). Mention univariate $CCF$ OLS failing ($R^2 = -0.102$).
5. **"Explain how data bias, model clashes, and MRM validation govern $PD/EAD/LGD$ models in production."** — Cite **MNAR proxy bias** (30% missing distressed loans imputed at 30% instead of 50% $\to$ 6 pp / 15.2% shortfall), **TTC vs. PIT clash** (XYZ Inc. 1.5% vs. 8.0% resolved by ensembles + stock statements), **RAROC materiality** (gold loans vs. large corporate A-IRB), and **MRM's 3 pillars** (**PSI** `<0.10 / >=0.25`, **$\Delta\text{AUC}$**, **Exact Binomial calibration** $p > 0.05$) + why calibration beats tiny AUC gains and 4 extra sign-off checks.
