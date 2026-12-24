> [!info] Lean Exam Briefing
> **The Big Picture:** Retail lending runs on massive volume, so banks replace slow one-off corporate underwriting with **homogeneous pooling, statistical scorecards, shared credit bureaus, and reject inference**—while balancing tiny per-loan biases that explode at scale.
> **Read Time:** ~7 min | **Full Deep-Dive:** [Open Original Note](<../../Trimester 4/Financial Risk Analytics/Week 8 - Credit Risk Modelling - Retail Credit Scorecards.md>)

# The Big Picture: What This Week Is Really About

Imagine you run a bank that receives **100,000 personal loan and credit card applications** a month. You can't send an analyst to audit every borrower's life like you would for a corporate borrower seeking a multimillion-dollar facility with bespoke covenants. That approach would bankrupt your operations before you earned a single rupee of interest.

So retail credit flips the script: instead of judging each loan in isolation, you **pool** thousands of similar small-ticket borrowers, score them statistically, share repayment memories with rival banks through **credit bureaus**, and lean on the Law of Large Numbers to make portfolio losses predictable.

That single operational reality drives the entire story arc of Week 8:
1. **The Rules & Capital Math (Section 8.1):** What counts as a "retail" pool under Basel, why retail gets simpler capital rules and lower correlations than corporates, and why small estimation errors multiply catastrophically across millions of accounts.
2. **The Scoring Engine (Section 8.2):** How banks build, calibrate, scale, and monitor **credit scorecards** using Weight of Evidence ($\text{WoE}$), logistic regression, and integer points—translating messy borrower data into auditable yes/no/review decisions.
3. **The External Memory & Human Escape Hatch (Section 8.3):** How **credit bureaus** cure cross-bank blindness via reciprocity, how a two-filter lending pipeline saves time and money, and how **governed policy overrides** rescue edge cases without breaking discipline.
4. **The Blind Spot (Section 8.4):** Since you reject ~38% of applicants, you never observe whether they would have defaulted. **Reject inference** tries to fix that missing-data bias—though doing it carelessly can be worse than doing nothing.

---

# 8.1 Retail Credit Portfolios and the Basel Framework

Calling a loan "retail" just because a human signed it isn't enough for regulators. Under Basel, a **regulatory retail portfolio** has to earn its lower capital treatment by proving real diversification across four structural criteria: **standardisation** (uniform products aimed at individuals/small businesses), **homogeneity** (similar risk behavior amenable to pooled scoring), **granularity** (lots of independent borrowers so no single loan matters), and **low individual exposure size**.

Think of scale like weather insurance: 100,000 mortgages spread across a country easily absorb a cyclone in one state, whereas 200 credit cards issued solely to employees of one contractor are really just a disguised corporate bet on that employer. Basel also explicitly **excludes** four exposures even when held by individuals: **investments** (stocks/bonds), **residential mortgages** (given their own sub-category), **staff advances** (employer + credit concentration), and **capital market / venture capital** exposures.

## Two Simplifications Under Retail IRB

In corporate lending, Basel splits Internal Ratings-Based (IRB) modelling into Foundation IRB (bank estimates $PD$; regulator supplies $LGD$/$EAD$) and Advanced IRB (bank estimates all three). For retail, Basel makes **two big simplifications**:
- **Merged IRB Approach:** Because retail books generate huge standardized histories, there is no F-IRB vs. A-IRB split—*every* retail IRB bank must supply internal pooled estimates of $PD$, $EAD$, and $LGD$.
- **No Maturity Adjustment ($MA = 1$):** Corporate multi-year loans face an explicit Maturity Adjustment ($MA > 1$) for **credit migration** (pre-default mark-to-market loss from rating downgrades). Retail IRB drops it entirely, reflecting standardized amortizing structures and operational scale.

## Basel's Three Retail Sub-Categories and Asset Correlation

Why do different retail products carry very different capital charges even with identical $PD$, $LGD$, and exposure? Because of **asset correlation ($\rho$)**—how tightly borrowers default *together* during a recession (a shared **systematic** macro factor) rather than from **idiosyncratic** life shocks (a local job loss or medical emergency).

Corporate correlations hover around $12\%\text{–}30\%$ (often benchmarked near $20\%$). Retail correlations are roughly **3 to 5 times lower**, and Basel splits retail into three sub-categories:

| Retail Sub-Category | Risk Character & $PD$ Drivers | $EAD$ Behavior | Typical $LGD$ | Asset Correlation ($\rho$) |
| :--- | :--- | :--- | :--- | :--- |
| **Residential Mortgages** | Collateral-driven (LTV, income, repayment) | Predictable; shrinks via **scheduled amortization** | Low ($15\%\text{–}30\%$); real-estate liquidity | Fixed $0.15$ |
| **QRE (Credit Cards)** | Behavior-driven (utilization, full pay vs. MPD, delinquency) | Dynamic; **expands under distress** before charge-off (needs LEQ/$EAD$ model) | High ($40\%\text{–}80\%$, often $65\%\text{–}80\%$); unsecured | Fixed $0.04$ |
| **All Other Retail (Personal / Auto)** | Income-driven (DTI, existing debt, tenure) | Predictable; shrinks via scheduled amortization | Personal: $40\%\text{–}65\%$; Auto: lower (but depreciating asset) | Dynamic exponential curve |

For **All Other Retail**, Basel uses a decaying curve:

$$
\rho_{\text{other retail}} = 0.03 + 0.13 \times e^{-35 \times PD}
$$

In plain English, this just says **safe borrowers fail with the economy, while risky borrowers fail for their own reasons**. At a tiny $PD = 0.1\%$, $\rho$ sits near its ceiling ($\approx 0.156$)—prime customers only break during severe recessions. By $PD = 10\%$, $\rho$ collapses near its floor ($\approx 0.034$)—subprime defaults happen from personal shocks regardless of GDP.

## Expected Loss, Worst-Case Default Rate, and Capital

Banks price and provision for **Expected Loss** ($EL = PD \times LGD \times EAD$) as a normal cost of doing business, and hold equity **regulatory capital** for **Unexpected Loss** ($UL$)—crisis spikes above the mean.

Using the single-factor Gaussian (Vasicek) model at a **$99.9\%$ one-year confidence level**, Basel calculates the **Worst-Case Default Rate ($WCDR$)** and turns unexpected crisis defaults into **Risk-Weighted Assets ($RWA$)**:

$$
RWA = 12.5 \times EAD \times LGD \times (WCDR - PD)
$$

In plain English, this just multiplies your dollar loss during a 1-in-1,000-year downturn—specifically the *surprise* portion above average default $(WCDR - PD)$—by $12.5$ ($= 1/0.08$) so that holding $8\%$ capital against $RWA$ covers the exact unexpected dollar loss.

- **Mortgage example takeaway:** On a \$50M mortgage pool ($PD = 0.5\%$, $LGD = 20\%$, $\rho = 0.15$), $WCDR \approx 6.7\%$ gives $RWA \approx \$7.8\text{M}$ (capital \$0.62M)—over **3× lower** than Basel I's flat 50% weight (\$25M RWA) and less than half of Basel II Standardised's 35% weight (\$17.5M RWA).
- **Equal-$LGD$ comparison takeaway:** Holding $EAD = \$100\text{M}$, $PD = 1\%$, and $LGD = 25\%$ constant, mortgages ($\rho = 0.15$) need \$31.25M RWA, all other retail ($\rho \approx 0.122$) needs \$25.31M, and QRE ($\rho = 0.04$) needs just \$9.69M—raising $\rho$ from 4% to 15% more than triples $RWA$.

> [!warning] Don't Fall for the "Credit Cards Are Safer" Trap
> QRE looks cheap only when you artificially freeze $LGD$ at $25\%$. In reality, unsecured credit cards carry brutal loss severity ($65\%$ vs. $20\%$ for mortgages). At $EAD = \$100\text{M}$ and $PD = 1\%$, cards at $65\%$ $LGD$ require **\$25.19M RWA** ($EL = \$0.65\text{M}$)—*more* than mortgages at $20\%$ $LGD$ (**\$25.00M RWA**, $EL = \$0.20\text{M}$).

## Why Scale Turns Tiny Biases Into Disasters (and 4 Misconceptions)

Because low correlations let the **Law of Large Numbers** kick in, aggregate retail loss rates are remarkably predictable. The flip side is ruthless: on 1,000,000 loans averaging ₹5 lakh (₹50,000 crore) at $PD = 2\%$, underestimating $LGD$ by a seemingly trivial $0.01$ loses just ₹100 per loan—yet blows a **₹10 crore expected-loss hole** (and a ₹50 crore capital shortfall if $WCDR - PD = 10\%$).

Also remember the four classic misconceptions:
1. Retail risk is **not** simpler than wholesale (scale magnifies tiny biases).
2. Equal $PD$ does **not** mean equal risk (unsecured $LGD$ and revolving $EAD$ can more than triple $EL$: e.g., at $PD = 0.5\%$ on \$100, a card at $65\%$ $LGD$ loses \$0.325 vs. \$0.10 for a mortgage at $20\%$ $LGD$).
3. Credit **utilization** isn't just a $PD$ signal—distressed cardholders draw down unused limits toward default, simultaneously inflating **$EAD$** (unlike a fully disbursed term loan, which amortizes downward).
4. ML models are **not** "set and forget"—macro, channel, and behavioral drift erode them continuously.

Modern retail stacks layer AI/ML across three stages (segment $\to$ quantify $PD$/$EAD$/$LGD$/$\rho$ $\to$ embed in scorecards) using unsupervised clustering, automated origination pricing, streaming utilization monitors, **Automated Valuation Models (AVMs)** for property LTV, and explainability tools that generate plain-English **reason codes** for adverse credit decisions.

---

# 8.2 Retail Credit Scorecards: Architecture, Feature Selection, and Calibration

Once you know how Basel pools retail risk, the practical question hits: *how do you actually assign a default probability to each applicant?*

Credit scoring evolved through three waves: **pre-1960s judgemental lending** (inconsistent branch-manager gut feel), **early-1960s statistical scoring** (fast, consistent, but strictly **ordinal** rankings like 300–850 with no true probability meaning), and **mid-1980s $PD$-calibrated scoring**—pushed by **Risk-Adjusted Return on Capital (RAROC)**, which forced scores to map onto real empirical default rates so they could feed $EL$, provisions, capital, and risk-based pricing.

Why aren't scorecard cut-offs set at a naive $0.50$ probability? Because of **asymmetric loss**: approving one defaulter loses principal ($LGD \times EAD$), whereas rejecting a good borrower only loses the **net interest margin (NIM)** (lending yield minus funding cost—*not* trading collateral "margin"). At $4\%$ NIM and $60\%$ $LGD$ on a ₹1 lakh loan, **one default (₹60,000 loss) wipes out the annual net interest from 15 performing loans (₹4,000 each)**. Management therefore picks cut-offs around a target cohort default rate within Board-approved risk appetite.

## Application vs. Behavioural Scorecards

Origination data goes stale fast, so banks maintain two workhorse scorecards (plus a post-delinquency **collections scorecard**):

| Dimension | Application Scorecard | Behavioural Scorecard |
| :--- | :--- | :--- |
| **Who & When** | New applicants at origination | Existing customers (monthly or streaming) |
| **Data** | Static declarations (income, job) + external bureau | Internal repayment timeliness, utilization, spending velocity |
| **Predictive Power** | Moderate | High (consistently higher **Gini** $= 2 \times \text{AUC} - 1$) |
| **Decisions** | Accept/decline, starting limit, initial price | Limit hikes/cuts, early warnings, repricing, cross-sell, collections |

Both scorecards strictly separate an **observation window** (past data to build features) from a **performance window** (typically 12 months forward to label `"bad" = 1`, e.g., $90+$ DPD, vs. `"good" = 0`). Banks **blend** the two over tenure: Month 0 uses 100% application score; early cycles shift ~20% weight to behavioural; by Month 12, the behavioural score carries **80%–90%** of the weight.

> [!note] Closing the Day-One Gap: India's Account Aggregator (AA)
> For **new-to-bank (NTB)** applicants with no internal history, the RBI-regulated **Account Aggregator (AA)** acts as a consent-based encrypted pipe (like CKYC's spirit for identity, but prohibited from reading, storing, or scoring data). It streams machine-readable bank statements straight from the applicant's existing bank, letting lenders score salary inflows, month-end balance depletion, and recurring EMIs on **Day One** instead of waiting for lagging monthly bureau summaries.

## Calibration, Logistic Regression, and Feature Selection

Raw scores alone only rank borrowers—you **calibrate** them by slicing development accounts into score bands and assigning the historical band default rate ($PD_{\text{band}} = \text{Defaults in Band} / \text{Accounts in Band}$). Just remember two exam caveats: a low calibrated $PD$ like $1.2\%$ is **never zero** (~12 defaults per 1,000 borrowers), and historical calibration is **backward-looking**—recessions lift realized defaults across every band at once.

Because households don't issue traded equity or bonds/CDS, retail can't use structural or reduced-form market models. It relies strictly on **empirical** default models—shifting from **discriminant analysis** (like Altman's Z-score, which outputs unconstrained separation scores and needs normality assumptions) to **logistic regression** (which naturally outputs bounded $(0, 1)$ probabilities via linear log-odds; probit swaps in a normal CDF).

Before fitting logistic regression on 60+ noisy, correlated candidate features, banks avoid overfitting and widening the **generalisation gap** by binning every variable—**fine classing** (granular buckets) followed by **coarse classing** (merging adjacent bins for smooth **monotonic** risk trends, isolating `"Missing"` as its own bin, and shielding slopes from outliers)—and measuring separation with **Weight of Evidence ($\text{WoE}$)** and **Information Value ($\text{IV}$)**:

$$
\text{WoE}_i = \ln\left(\frac{\%\text{Good}_i}{\%\text{Bad}_i}\right), \qquad \text{IV} = \sum_{i=1}^{m} \left(\%\text{Good}_i - \%\text{Bad}_i\right) \times \text{WoE}_i
$$

In plain English, **$\text{WoE}_i$** measures how heavily non-defaulters outnumber defaulters inside bin $i$ compared to the overall pool (positive = safer, negative = riskier, zero = average). **$\text{IV}$** rolls all bins into one symmetric KL-divergence score telling you how strong the whole feature is at separating goods from bads. *(Careful: $\%\text{Good}_i$ and $\%\text{Bad}_i$ are conditional **column shares** summing to 1 across bins, NOT row default rates!)*

- **IV Screening Rules:** $<0.02$ negligible (drop), $0.02\text{–}0.10$ weak, $0.10\text{–}0.30$ medium, $0.30\text{–}0.50$ strong, and **$>0.50$ suspicious** (audit immediately for **target leakage**, bias, or over-binning).
- **Three-Stage Pipeline Example ($60 \to 12$ features):**
  1. Drop redundant correlated duplicates (e.g., $|\text{corr}| > 0.95$: $60 \to 52$).
  2. Filter weak univariate predictors ($\text{IV} < 0.02$: $52 \to 37$).
  3. Run **Recursive Feature Elimination (RFE)** checking Gini, **out-of-time stability** (later cohort, not a random split!), and credit-committee interpretability ($37 \to 12$).

## Scaling Into Points (PDO, Factor, Offset) and Decision Zones

Business teams prefer auditable integer points (higher = safer) over log-odds. Using **good-to-bad odds** ($\frac{1-PD}{PD}$), management picks three anchors—**Base Score** (e.g., 600), **Base Odds** (e.g., 50:1), and **Points to Double the Odds ($\text{PDO}$)** (commonly 20):

$$
\text{Score} = \text{Offset} + \text{Factor} \times \ln(\text{Odds}), \qquad \text{Factor} = \frac{\text{PDO}}{\ln(2)}, \quad \text{Offset} = \text{Base Score} - \text{Factor} \times \ln(\text{Base Odds})
$$

In plain English, every time a borrower's odds of being good **double** (say from 50:1 to 100:1), their score rises by exactly $\text{PDO}$ points. For Base 600, Odds 50:1, and $\text{PDO} = 20$, $\text{Factor} \approx 28.85$ and $\text{Offset} \approx 487.12$—so 100:1 odds scores exactly **620**. Because this is a positive linear transformation of log-odds, it **never changes AUC, Gini, or KS**, and each $\text{WoE}$ feature decomposes cleanly into additive table points.

In production, banks split scores into **three decision bands** (e.g., on a 0–100 scale): **Auto-Approve** ($>75$), **Manual Review / Grey Zone** ($50\text{–}75$, handled by humans), and **Auto-Decline** ($<50$).

## Drift Monitoring & Modern AI Trade-Offs

Once live, scorecards are watched on two axes:
1. **Discriminatory Power:** Tracks **AUC**, **Gini**, and the **Kolmogorov–Smirnov (KS) statistic** (max vertical gap between cumulative good and bad curves).
2. **Population Drift ($\text{PSI}$):** The **Population Stability Index** uses the same symmetric KL math as $\text{IV}$ to compare today's incoming feature/score mix against the training baseline *every month*—without waiting 12 months for defaults to materialize. Crossing **$\text{PSI} \ge 0.25$** (or persistent Gini/AUC decay) signals major drift: if rank-ordering holds and only default *levels* moved, **recalibrate**; if drift or discrimination fails, **redevelop** the scorecard.

Meanwhile, modern AI adds **thin-file scoring** (alternative utility/telecom/rent data for financial inclusion), **streaming behavioural engines** (instant flags for consecutive cash advances), tree ensembles for **non-linear feature discovery** managed in **feature stores**—all bounded by the regulatory **black-box trade-off**, where consumer-protection rules demand clear adverse-action explanations.

---

# 8.3 Credit Bureaus, Bureau Reports, and Policy Overrides

Even the slickest scorecard goes blind if a bank only sees its own ledger. Without shared inter-bank memory, **information asymmetry** triggers duplicated verification, inconsistent decisions, and wide $PD$ uncertainty that overprices and scares away prime borrowers.

**Credit bureaus**—legally called **Credit Information Companies (CICs)** in India—fix this with a **hub-and-spoke** monthly database. Commercial banks, **NBFCs**, housing finance firms, and card issuers upload consumer and commercial records, wilful defaulters, and recovery suits. **Entity resolution** stitches records onto one primary identity key using deterministic ID/DOB rules plus **NLP** fuzzy matching—avoiding both **unmerged duplicates** (which hide debt) and **false merges** (which ruin innocent borrowers' histories).

India's milestone timeline: **1994** (RBI Defaulter Disclosure Scheme) $\to$ **2000** (**CIBIL** founded) $\to$ **2005** (**CIC Regulation Act**, rules notified Dec 2006, establishing licensing, privacy, and borrower dispute rights). Today, four RBI-licensed CICs (**CIBIL, Experian, Equifax, High Mark**) provide competition and redundancy.

## Reciprocity and Structural Limitations

What stops a bank from peeking at everyone else's data without uploading its own? The **reciprocity principle**: *only members who regularly upload complete files may query reports*. It solves the **free-rider problem** automatically—if Bank B skips reporting for 6 months, it gets locked out and flies blind into adverse selection while compliant Bank A keeps full visibility and borrowers enjoy a **portable reputation**.

Still, bureaus have **three built-in blind spots**: a **1–2 month reporting lag** from monthly batch uploads, **coverage gaps** (non-members and informal lending), and the **thin-file problem** (new-to-credit borrowers with no history).

## Two Bureau Products & the Four-Step Lending Workflow

Don't confuse a generic **bureau score** (calculated solely from shared bureau data) with a bank's proprietary **internal application scorecard**. CIBIL delivers two complementary tools:
1. **Numeric Bureau Score (CIBIL TransUnion Score, 300–900):** Fast and **backward-looking** (historical repayment discipline), tiered into **300–500** (high risk), **500–700** (moderate), and **700–900** (low risk)—with **700** as the classic triage cutoff.
2. **Credit Information Report (CIR):** Detailed, **present & forward-looking** (current debt-servicing capacity) across **4 sections**: (1) ID & summary metrics, (2) **account history ledger** of every **tradeline** with monthly **Days Past Due (DPD)** strings (`000` on time, `030` late, `090+` default), (3) **enquiry log** separating **hard enquiries** (loan applications; clusters signal credit hunger) from **soft enquiries** (self-checks/routine reviews; no penalty), and (4) **disputes, delinquencies, and write-offs**.

> [!note] Know the CIR Distress Distinction: Write-Off vs. Waiver vs. Settlement
> - **Write-off:** Bank removes bad debt from active balance-sheet assets, **but the legal debt still exists**.
> - **Waiver:** Bank voluntarily **extinguishes** the legal claim.
> - **Settlement:** Partial lump-sum closure below the full balance. Both write-offs and settlements remain severe red flags on a CIR.

These two products drive a sequential **two-filter, four-step lending workflow**:

```mermaid
flowchart LR
    A["Step 1: Score Triage (Filter 1: Speed Gate)"] --> B["Step 2: CIR Check (Filter 2: Capacity Gate)"]
    B --> C["Step 3: Document Verification"]
    C --> D["Step 4: Final Policy Sanction"]
    B -. "Verified off-model facts" .-> E["Governed Policy Override"]
    E -. "Audit & outcome tracking" .-> D
    E -. "Closed-loop retraining" .-> A
```

In the triage example (1,000 monthly applications), filtering at **$>700$** immediately routes 380 weak files ($\le 700$) away before paying CIR query fees or analyst time—forwarding only **620 files ($62\%$)** to Step 2.

## Policy Overrides and AI Fraud Defense

Rigid scores can't see real-time context (a sudden layoff or a ring-fenced contract), so under a **Board-authorised Loan Policy**, trained officers can issue a **policy override**—either **low-side** (approving/upgrading a flagged file; tightly capped with higher sign-off) or **high-side** (declining/downgrading an auto-approved file). Remember *why* banks care: loans are **assets** on the balance sheet, so officers constantly balance loan-book growth against **asset quality**.

- **Raj Override Example:** Raj clears Step 1 with a **740 CIBIL score**, but Step 2's CIR reveals a brand-new ₹10 lakh loan that crushes his residual debt ratio. Step 3 documents prove it funds a short-term, **self-liquidating business expansion backed by confirmed receivables** (invoiced customer payments automatically retiring the loan). An officer approves a documented **low-side override** logged for audit and post-disbursement tracking.

Modern AI augments this layer with **dual-layer risk engines**, **NLP parsing of CIRs**, **fraud detection** (catching **loan-stacking attacks** exploiting the 1–2 month bureau lag and **synthetic identity fraud** combining real IDs with fake personas), and **closed-loop override analytics** that feed validated override outcomes back into policy updates and model retraining.

---

# 8.4 Applied Lab: Reject Inference and Building a Quality Retail Portfolio

Remember that ~38% of applicants who got cut at Step 1 and Step 2? Twelve months later, you only know whether the **approved 62%** defaulted—the **"known good/bad" (KGB)** population. You have *zero* default labels for the rejected 38%, even though you eventually want your scorecard to rank the full **"through-the-door" (TTD)** applicant stream accurately.

In the applied lab (`Lab_RejectInference_RetailPortfolio.ipynb`), 12 years of simulated industry data (`credit_bureau_market_trends.csv`) first confirm macro cyclicality: **average bureau scores** and **aggregate $90+$ DPD delinquency rates** move in strict **inverse lockstep** across economic cycles (alongside **new-to-credit share**), showing visually why static calibrations drift in downturns.

Then, using 10,000 applicants (`underwriting_applicants_with_rejects.csv`: ~62% approved, ~38% rejected) and five features (`age`, `monthly_income`, `credit_utilization`, `delinquencies_24m`, `employment_years`), the lab tackles **sample selection bias**—missing outcomes that are **MAR** (missing depends only on observed features) or **MNAR** (unobserved soft factors influenced the decline).

## The Four-Step Parceling Workflow

1. **Fit baseline (`approved_only_model`):** Train logistic regression strictly on the labelled ~62% approved cohort.
2. **Apply probabilistic parceling:** Score rejected applicants to get $\hat{p}_i = \hat{P}(\text{Default} \mid \mathbf{x}_i)$, then draw random binary labels proportional to predicted risk rather than applying a crude $0.50$ hard cutoff (which would absurdly label a risky $\hat{p}_i = 0.35$ reject as `"good"`):
   $$
   y_i^{\text{inferred}} \sim \text{Bernoulli}(\hat{p}_i)
   $$
   In plain English, if the model thinks a rejected applicant has a 35% chance of defaulting, parceling flips a weighted coin that lands on `"bad"` 35% of the time. Diagnostics verify rejected applicants have higher mean $\hat{p}_i$ than approved ones and that drawn `1`s match that mean.
3. **Refit (`augmented_model`):** Stack approved rows (observed outcomes) with rejected rows (inferred outcomes) into all 10,000 rows, refit logistic regression, and compare coefficients side by side (watching weights like `credit_utilization` shift).
4. **Ground-truth backtest (simulation only):** Using the withheld synthetic column `true_default_flag_backtest_only`, compare ROC-AUC on the rejected cohort and verify the rejects' true bad rate sits above the approved cohort's.

## Why Reject Inference Remains Controversial

Even with clean math, regulators and risk teams debate reject inference for three sharp reasons:
- **Extrapolation & self-training risk:** Parceling gets $\hat{p}_i$ from the *approved-only model itself*. Under MNAR confounders or out-of-support feature regions, it adds Bernoulli noise and can **reinforce existing bias** without bringing in any new real-world information.
- **Unverifiable ground truth:** Live banks don't have a `true_default_flag_backtest_only` column. To actually validate reject inference, they must run costly controlled experiments (approving a small random slice of rejects) or track rejected applicants' future tradelines via external credit bureaus.
- **Why naive deterministic shortcuts fail badly:**

| Shortcut Approach | Core Assumption | Portfolio Consequence |
| :--- | :--- | :--- |
| **All-Rejects-Bad** (all $= 1$) | Every declined applicant would default | Overly pessimistic; pushes cut-offs too high and loses good customers to rivals |
| **All-Rejects-Good** (all $= 0$) | Every declined applicant would repay | **Far more dangerous:** understates risk, triggers severe **adverse selection** (attracting rejects turned away elsewhere), and violates asymmetric lending loss |

> [!summary] Bridge to Week 9
> Week 8 is the high-volume retail machine: Basel pooling & $WCDR/RWA$, $\text{WoE}/\text{IV}$ and $\text{PDO}$ scorecards, bureau reciprocity & governed overrides, and KGB-vs.-TTD reject inference. **Week 9 (Corporate Credit Rating Models)** swings back to wholesale lending—low default counts, no standardized bureau scores, and higher asset correlations ($12\%\text{–}30\%$) demanding financial-ratio models blended with structured qualitative judgment.

---

# Exam Cheat Sheet: Key Points to Write

## Key Terms & Plain-English Meanings

| Term / Acronym | Plain-English Meaning |
| :--- | :--- |
| **Asset Correlation ($\rho$)** | How tightly borrowers default *together* in a recession (macro factor vs. personal shocks). |
| **QRE** | Qualifying Revolving Exposures—unsecured consumer lines like credit cards ($\rho = 0.04$). |
| **$WCDR$ / $RWA$** | 99.9% 1-year Worst-Case Default Rate; Risk-Weighted Assets ($12.5 \times$ unexpected dollar loss). |
| **LTV / DTI / MPD** | Loan-to-Value (mortgage collateral); Debt-to-Income (term-loan affordability); Minimum Payment Due (~5% card stress signal). |
| **RAROC / NIM** | Risk-Adjusted Return on Capital (why $PD$ calibration began); Net Interest Margin (lending yield minus funding cost). |
| **$\text{WoE}$ / $\text{IV}$** | Bin-level log good/bad share ratio; variable-level symmetric KL score separating goods from bads. |
| **$\text{PDO}$ / Factor / Offset** | Points to Double the Odds; linear scaling parameters turning log-odds into integer scorecard points. |
| **Gini / KS / $\text{PSI}$** | Rank-ordering power ($2\text{AUC}-1$); max good-vs.-bad CDF gap; monthly population drift index ($\ge 0.25$ = major shift). |
| **CIC / CIR / DPD** | Credit Information Company (bureau); 4-section Credit Information Report; Days Past Due (`000`, `030`, `090+`). |
| **Reciprocity Principle** | "Give data to get data"—solves the free-rider problem among bureau members. |
| **Account Aggregator (AA)** | RBI-regulated consent-based encrypted pipe sharing bank cash-flow data for Day-One NTB scoring. |
| **Policy Override** | Governed human departure from automated decision (low-side = approve flagged file; high-side = reject approved file). |
| **KGB vs. TTD / Parceling** | Known Good/Bad (approved) vs. Through-the-Door (all applicants); Bernoulli sampling to infer missing reject outcomes. |

## If Asked in the Exam

1. **"How does Basel treat retail portfolios differently from corporate ones, and why?"** Hit the 4 regulatory retail criteria (plus 4 exclusions), the 2 IRB simplifications (merged F-IRB/A-IRB, $MA = 1$), 3–5× lower $\rho$ (idiosyncratic vs. macro), the 3 sub-categories (fixed $0.15$, fixed $0.04$, decaying $0.03 + 0.13 e^{-35 \cdot PD}$), and the realistic-$LGD$ caveat for credit cards.
2. **"Compare Application vs. Behavioural Scorecards and explain how scorecards are built and scaled."** Contrast static origination vs. dynamic internal data (plus lifecycle blending 0→12 months and AA for Day-One NTB). Walk through observation/performance windows, logistic regression over discriminant analysis, fine/coarse classing + $\text{WoE}$/$\text{IV}$, 3-stage selection (correlation $\to$ IV $\to$ RFE with out-of-time validation), and $\text{PDO}$/Factor/Offset affine scaling.
3. **"How do banks monitor deployed scorecards and decide between recalibration vs. redevelopment?"** Pair discriminatory power (AUC/Gini/KS) with early-warning monthly drift ($\text{PSI} \ge 0.25$, symmetric KL form). Rank-ordering intact + level shift $\to$ **recalibrate**; population shift $\ge 0.25$ or decaying Gini/KS $\to$ **redevelop**. Mention cost asymmetry (NIM vs. $LGD$) and the AI black-box explainability trade-off.
4. **"Explain the role of credit bureaus, the four-step lending workflow, and governed policy overrides."** Information asymmetry $\to$ hub-and-spoke CICs (1994/2000/2005 Act, 4 CICs), entity resolution, reciprocity, 3 limitations (1–2 month lag, coverage gaps, thin files). Contrast backward-looking score (300–900, 700 triage) vs. forward-looking 4-section CIR (tradelines, DPD, hard/soft enquiries, write-off vs. waiver vs. settlement). Add the Raj self-liquidating-receivables low-side override and closed-loop analytics.
5. **"What is reject inference, how does parceling work, and why is it controversial?"** Define KGB vs. TTD bias (MAR/MNAR), outline the 4-step lab workflow (approved-only $\to$ Bernoulli parceling $\to$ augmented refit $\to$ simulated backtest), explain extrapolation/self-training/unverifiable ground truth (plus real-world alternatives: random accept tests & bureau tracking), and contrast "All-Rejects-Bad" vs. the far deadlier "All-Rejects-Good" (adverse selection).

## Common Traps to Avoid

- **Trap 1 — "Lower QRE RWA means credit cards are safer than mortgages."** False! Cards only look cheaper when $LGD$ is held equal; realistic unsecured $LGD$ ($65\%$ vs. $20\%$) makes cards carry *higher* $EL$ and slightly *higher* $RWA$.
- **Trap 2 — Treating $\%\text{Good}_i$ and $\%\text{Bad}_i$ in $\text{WoE}$/$\text{IV}$ as row default rates.** They are conditional *column shares* summing to 1 across bins. Also never forget that $\text{IV} > 0.50$ is a **leakage warning**, not a trophy!
- **Trap 3 — Calling a bureau "write-off" debt forgiveness, or confusing hard/soft enquiries.** Write-off is accounting only (legal claim remains); **waiver** extinguishes debt; **settlement** closes partially. Soft enquiries never penalize scores.
- **Trap 4 — Using a hard $0.50$ threshold in reject inference (or assuming all rejects are good).** A hard threshold turns risky $\hat{p}_i = 0.35$ rejects into `"good"`; probabilistic Bernoulli parceling avoids that, while "All-Rejects-Good" invites catastrophic adverse selection.
