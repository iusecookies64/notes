> [!info] Beginner-Friendly Lean Notes
> **What This Week Answers:** When a bank lends to millions of everyday consumers (cards, personal loans, mortgages), how does it pool them under **Basel** rules, convert raw borrower traits into a transparent **point scorecard**, use **credit bureaus** and human **overrides** wisely, and handle the hidden blind spot of **rejected applicants**?
> **Read Time:** ~10 min | **Full Detailed Notes:** [Open Original Note](<../../Trimester 4/Financial Risk Analytics/Week 8 - Credit Risk Modelling - Retail Credit Scorecards.md>)
> *(Currency key: **₹** = Indian Rupees; 1 lakh = 100,000; 1 crore = 100 lakh = 10 million.)*

# The Big Picture: Lending at Mass Scale Without Losing Control

In **wholesale (corporate)** lending, teams of analysts examine financial statements and write custom legal **covenants** for each multi-crore loan. In **retail (consumer)** lending—millions of small credit cards, auto loans, personal loans, and home mortgages—manual case-by-case review is far too slow and expensive. Instead, banks **pool** similar borrowers together and score them statistically!

**Week 8** builds the complete retail credit machine in four stages: **Basel pooling and capital rules** (`8.1`) $\to$ **building, calibrating, and scaling retail credit scorecards** using $\text{WoE}$, $\text{IV}$, and $\text{PDO}$ (`8.2`) $\to$ **credit bureaus (CIBIL/CIR), two-filter triage, and governed human overrides** (`8.3`) $\to$ **reject inference** to fix the bias of never seeing how declined applicants would have performed (`8.4`).

---

# 8.1 Retail Credit Portfolios & the Basel Framework

## What Qualifies as "Regulatory Retail" (and Simplified Retail IRB)

Lending to an individual does *not* automatically earn lower retail capital charges. Under **Basel**, a **regulatory retail portfolio** must meet **four criteria**: **(1) standardisation** (uniform products for individuals/small businesses), **(2) homogeneity** (similar risk behavior), **(3) granularity** (huge number of small independent borrowers), and **(4) low individual exposure size**.
- *Why scale & granularity matter:* $100{,}000$ nationwide home loans easily absorb a local cyclone, whereas $200$ credit cards given only to employees of *one* company are secretly a concentrated corporate loan!
- *Four explicit exclusions* (even if the borrower is an individual): **investments** (stocks/bonds), **residential mortgages** (get their own dedicated retail bucket), **staff advances** (loans to the bank's own workers), and **capital market / venture capital** loans.

Under **Basel IRB** (Internal Ratings-Based capital rules), retail portfolios get **two major simplifications** compared to corporate loans:
1. **No F-IRB vs. A-IRB split:** Because retail generates huge standardized histories, **every retail IRB bank must internally estimate its own pooled $PD$, $EAD$, and $LGD$**.
2. **No Maturity Adjustment ($MA = 1$):** Retail IRB drops the corporate multi-year migration multiplier ($MA > 1$).

## Basel's Three Retail Sub-Categories & Asset Correlation ($\rho$)

**Asset correlation ($\rho$)** measures how tightly borrowers default *together* during a recession (shared **systematic** macro risk). Corporate correlations sit high ($12\%\text{–}30\%$), while retail defaults mostly stem from **idiosyncratic** (personal) shocks like local job loss or medical bills—keeping retail $\rho$ **$3\text{–}5\times$ lower**:

1. **Residential Mortgages** (home-backed): fixed **$\rho = 0.15$**.
2. **Qualifying Revolving Exposures (QRE)** (unsecured credit cards): fixed **$\rho = 0.04$**.
3. **All Other Retail** (personal & auto loans): dynamic curve shrinking as $PD$ rises:
   $$
   \rho_{\text{other retail}} = 0.03 + 0.13 \times e^{-35 \times PD}
   $$
   *(At ultra-safe $PD = 0.1\%$, $\rho \approx 0.156$—prime borrowers usually fail only in big recessions! At risky $PD = 10\%$, $\rho \approx 0.034$—subprime borrowers default from personal shocks in any economy!)*

Using the **Vasicek single-factor model** at a **$99.9\%$ confidence level** ($N^{-1}(0.999) \approx 3.090$), Basel computes **Worst-Case Default Rate ($WCDR$)**, **Risk-Weighted Assets ($RWA$)**, and **$8\%$ minimum capital** (covering **Unexpected Loss [$UL$]**, while pricing/provisions cover **Expected Loss [$EL$]**):
$$
WCDR = N\!\left(\frac{N^{-1}(PD) + \sqrt{\rho}\cdot 3.090}{\sqrt{1 - \rho}}\right), \qquad RWA = 12.5 \times EAD \times LGD \times (WCDR - PD), \qquad \text{Capital} = 0.08 \times RWA
$$
*(Along the "all other retail" curve, as $PD$ jumps $20\times$ from $0.1\% \to 2.0\%$, $WCDR$ rises less than $6\times$ from $2.1\% \to 12.3\%$ because falling $\rho$ dampens clustering!)*

**Two Quick Capital Benchmarks:**
- *Residential Mortgage Book (USD 50M, $PD = 0.5\%$, $LGD = 20\%$, $\rho = 0.15$):* $WCDR = N(-1.496) \approx \mathbf{6.7\%} \implies RWA = 12.5 \times 50 \times 0.20 \times (0.067 - 0.005) = \mathbf{\text{USD }7.75\text{M}}$ $\implies$ **Capital = USD 0.62M**—over **$3\times$ lower** than Basel I ($50\%$ flat weight $\to$ USD 2.0M) and less than half of Basel II Standardised ($35\%$ weight $\to$ USD 1.4M)!
- *Holding $EAD = \text{USD }100\text{M}$, $PD = 1\%$, $LGD = 25\%$ fixed across all 3 segments:* $\rho_{\text{other}} = 12.2\%$. Rankings: **Mortgages ($\rho = 15\%$)** $WCDR = 11.0\%, RWA = \mathbf{\text{USD }31.25\text{M}}$ $>$ **Other Retail ($\rho = 12.2\%$)** $WCDR = 9.1\%, RWA = \mathbf{\text{USD }25.31\text{M}}$ $>$ **QRE ($\rho = 4\%$)** $WCDR = 4.1\%, RWA = \mathbf{\text{USD }9.69\text{M}}$ (higher $\rho$ more than triples $RWA$!).

> [!warning] Don't Fall for the "Credit Cards Are Safer" Myth!
> QRE only looked cheaper above because we artificially forced $LGD = 25\%$! In real life, homes back mortgages ($LGD \approx 15\%\text{–}30\%$) while unsecured credit cards lose **$40\%\text{–}80\%$** (often $65\%\text{–}80\%$). At realistic $LGD$ ($20\%$ mortgage vs. $65\%$ card) on USD 100M at $1\%$ $PD$, credit cards produce **higher $RWA$ (USD 25.19M vs. 25.00M)** and **$3.25\times$ higher $EL$ (USD 0.65M vs. 0.20M)**!

## Segment Risk Drivers, Huge Scale & Four Misconceptions

Although low correlation lets the **Law of Large Numbers** make aggregate retail losses steady, massive scale turns tiny errors into disasters: on $1{,}000{,}000$ loans averaging ₹5 lakh (₹50,000 cr) at $2\%$ $PD$, underestimating $LGD$ by just **$0.01$** creates a **₹10 crore** annual $EL$ hole (and **₹50 crore** capital shortfall at $10\%$ $WCDR - PD$)!

| Retail Segment | Core Character | Key $PD$ Drivers | $EAD$ Behavior | Typical $LGD$ | Asset $\rho$ |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Residential Mortgages** | Collateral-driven | **LTV** (Loan/Value), income, history | Shrinks predictably (**amortization**) | Low ($15\%\text{–}30\%$) | Fixed $0.15$ |
| **QRE (Credit Cards)** | Behavior-driven | **Utilization**, full pay vs. **MPD** (Min Payment Due $\sim 5\%$), delinquency | **Expands under distress** before **charge-off** (needs $LEQ$) | High ($40\%\text{–}80\%$, unsecured) | Fixed $0.04$ |
| **Other Retail (Personal/Auto)** | Income-driven | **DTI** (monthly EMIs / income), tenure, score | Shrinks via amortization | Personal $40\%\text{–}65\%$; Auto lower (depreciating car) | $0.03 + 0.13e^{-35\cdot PD}$ |

*(Quick comparisons: At identical $0.5\%$ $PD$ on USD 100, a $65\%$ $LGD$ card has $3.25\times$ the $EL$ of a $20\%$ $LGD$ mortgage [USD 0.325 vs. USD 0.10]. Under distress, a USD 50k term loan shrinks toward USD 48k, while a USD 50k card with USD 15k drawn spikes toward USD 45k–50k!)*

**Four Industry Myths to Avoid:** `(1)` Retail isn't simpler than corporate (scale magnifies tiny bias); `(2)` Same $PD \neq$ same risk ($LGD$ and $EAD$ differ wildly); `(3)` Credit card utilization drives **both** $PD$ and $EAD$; `(4)` ML models aren't "set and forget" (drift degrades them!). Modern banks pair clustering, streaming monitors, **AVMs** (Automated Valuation Models for live home prices), and **reason codes** for **adverse credit decisions**.

---

# 8.2 Retail Credit Scorecards: Architecture, $\text{WoE}/\text{IV}$ & Point Scaling

## Evolution, Cost Asymmetry & Application vs. Behavioural Scorecards

Retail scoring evolved through **three eras**: **(1) Pre-1960s judgemental** (inconsistent branch managers) $\to$ **(2) Early 1960s statistical ordinal scores** (fast $300\text{–}850$ rankings, but no exact $PD\%$) $\to$ **(3) Mid-1980s $PD$-calibrated scorecards**—driven by **RAROC** (Risk-Adjusted Return on Capital = net profit after $EL$ divided by economic capital), linking scores directly into pricing, provisions, and Basel capital.

**Why Cut-Offs Are Never $50\%$ (Cost Asymmetry):** Approving one defaulter loses huge principal ($LGD \times EAD$), while rejecting a good applicant only loses thin **net interest margin (NIM)** (lending rate minus funding cost). On a ₹1 lakh loan with $4\%$ NIM and $60\%$ $LGD$, **one ₹60,000 default wipes out the annual profit of $15$ good loans (₹4,000 each)**! So management picks cut-offs using **target portfolio default rates** and Board **risk appetite**.

| Dimension | Application Scorecard | Behavioural Scorecard |
| :--- | :--- | :--- |
| **Who & When** | New applicants at **loan origination** | Existing borrowers (monthly or real-time) |
| **Inputs** | Static declarations (income, job) + external bureau | Live repayment habits (full pay vs. **MPD**, **curing**, **transaction velocity**), utilization trends |
| **Accuracy & Uses** | Moderate Gini; accept/decline, starter limit, pricing | **High Gini**; limit hikes, early warnings, **repricing**, **cross-selling**, collections *(plus dedicated **collections scorecard**)* |

- **Strict Time Windows:** Always separate the historical **observation window** (inputs) from the future **performance window** (typically 12 months forward to tag `"bad" = 1` at $90+$ DPD).
- **Lifecycle Blending & India's Account Aggregator (AA):** Banks blend scores as accounts age: **Month 0** = $100\%$ Application $\to$ early cycles $\sim 20\%$ Behavioural $\to$ **Month 12** = $80\%\text{–}90\%$ Behavioural. For **new-to-bank (NTB)** applicants, India's RBI-regulated **Account Aggregator (AA)**—a consent-based encrypted pipe (unlike **CKYC** identity registry or delayed monthly **CIBIL**; AA cannot read or store data!)—streams live bank statements so lenders detect salary inflows, **month-end balance depletion**, and EMIs for a **day-one behavioural score**!
- **Score-Band Calibration:** Map raw score bands to empirical $PD_{\text{band}} = \text{Defaults}/\text{Total}$ (e.g., score $720$ in band $650\text{–}749 \to \mathbf{1.2\%}$ $PD$). *Two caveats:* $1.2\%$ is non-zero (~12 per 1,000 still default), and past bands shift upward in recessions!

## Feature Selection ($\text{WoE}$ & $\text{IV}$) and Logistic Scorecards

Because consumers lack traded stocks/bonds/CDS, retail scorecards belong strictly to the **empirical model family**—using **Logistic Regression** over **Discriminant Analysis (Altman Z-Score)** because it outputs direct $(0,1)$ probabilities without normality assumptions. *(Note: Modeling default uses bad-to-good odds $\frac{PD}{1-PD}$; point scorecards flip to **good-to-bad odds** $\frac{1-PD}{PD}$ so higher points = safer!)*

To stop **multicollinearity** and **overfitting** (the **generalisation gap**) across 60–hundreds of raw fields, banks discretize variables via **fine classing** (many tiny buckets) $\to$ **coarse classing** (merging into smooth **monotonic** risk bins, isolating `"Missing"` as its own bin, blocking extreme outliers) and compute **Weight of Evidence ($\text{WoE}$)** and **Information Value ($\text{IV}$)**:
$$
\text{WoE}_i = \ln\!\left(\frac{\%\text{Good}_i}{\%\text{Bad}_i}\right), \qquad \text{IV} = \sum_{i=1}^{m} \left(\%\text{Good}_i - \%\text{Bad}_i\right) \times \text{WoE}_i
$$
- **Watch the shares!** $\%\text{Good}_i = N_{\text{Good}, i} / N_{\text{Good, total}}$ and $\%\text{Bad}_i = N_{\text{Bad}, i} / N_{\text{Bad, total}}$ are **column shares** summing to $100\%$ down each class (NOT row default rates!). Positive $\text{WoE}_i$ = safer than average; negative = riskier. Algebraically, $\text{IV} \ge 0$ is **symmetric KL divergence**! *(Quick check: 900 goods, 100 bads; Bin 1 has 540 goods [60%] & 40 bads [40%] $\implies \text{WoE}_1 = \ln(1.5) = +0.4055$; Bin 2 has 360 goods & 60 bads $\implies$ total $\text{IV} = 0.081 + 0.081 = \mathbf{0.162}$.)*
- **$\text{IV}$ Screening Benchmarks:** **`< 0.02`** useless (drop); **`0.02–0.10`** weak; **`0.10–0.30`** medium; **`0.30–0.50`** strong; **`> 0.50`** **suspicious—audit for target leakage or over-binning!**
- **3-Stage Selection Pipeline ($60 \to 12$ features):** `Stage 1` Drop pairwise duplicates with $|\text{corr}| > 0.95$ ($60 \to 52$) $\to$ `Stage 2` Drop $\text{IV} < 0.02$ ($52 \to 37$) $\to$ `Stage 3` **Recursive Feature Elimination (RFE)** checking AUC/Gini, **out-of-time stability** (testing on a *later* calendar period, not just random split!), and committee interpretability ($37 \to \mathbf{12}$).

## Translating Logistic Log-Odds Into Points ($\text{PDO}$, Factor & Offset)

Pick three business anchors: **Base Score** (e.g., $600$), **Base Good-to-Bad Odds** (e.g., $50:1$, i.e., $PD = 1/51 \approx 1.96\%$), and **Points to Double the Odds ($\text{PDO}$)** (usually $20$):
$$
\text{Score} = \text{Offset} + \text{Factor} \times \ln(\text{Odds}), \qquad \text{Factor} = \frac{\text{PDO}}{\ln(2)}, \qquad \text{Offset} = \text{Base Score} - \text{Factor} \times \ln(\text{Base Odds})
$$
- **Additive Scorecard Magic:** Substituting $\ln(\text{Odds}) = -\beta_0 - \sum \beta_j \text{WoE}_j$ breaks total score into a base number plus **additive integer bin points** $(-\text{Factor}\cdot\beta_j\cdot\text{WoE}_j)$! Because $\text{Factor} > 0$, this linear rescaling leaves **AUC, Gini, and KS 100% unchanged**.
- **Worked Example ($\text{Base} = 600$ at $50:1$, $\text{PDO} = 20$):**
  - $\text{Factor} = 20 / 0.6931 \approx \mathbf{28.85}$; $\text{Offset} = 600 - 28.8539 \times 3.9120 \approx \mathbf{487.12}$.
  - Check doubling odds to $100:1$: $\text{Score}(100) = 600 + 28.8539 \times \ln(2) = \mathbf{620}$ (exact $+20$ jump!).
- **Production Three-Zone Bands** (e.g., on a $0\text{–}100$ scale): **Auto-Approve ($> 75$)**, **Grey Zone / Manual Review ($50\text{–}75$)**, **Auto-Decline ($< 50$)**.
- **Ongoing Governance & AI Trade-Offs:** Monitor **(1) Discrimination** (**AUC**, **Gini**, and **KS statistic** = max gap between cumulative good and cumulative bad curves; alert if Gini $< 0.40$) and **(2) Monthly Input/Score Drift** via **PSI** (same symmetric KL formula as $\text{IV}$!). If rank order holds and only average default rate shifted $\to$ **recalibrate**; if **$\text{PSI} \ge 0.25$** or Gini collapses $\to$ full **redevelopment**. Modern teams use alternative data (telecom/utility) for **thin-file financial inclusion**, real-time streaming alerts (consecutive **cash advances**), tree ensembles to discover interactions + centralized **feature stores**—while keeping transparent $\text{WoE}$ scorecards or explainability overlays to satisfy adverse-action laws.

---

# 8.3 Credit Bureaus, Bureau Reports & Policy Overrides

Without shared industry memory, **information asymmetry** causes slow manual checks, inconsistent decisions, and cautious overpricing that scares away good borrowers. **Credit bureaus**—legally **Credit Information Companies (CICs)** in India—fix this via a **hub-and-spoke** monthly database where banks, **NBFCs** (Non-Banking Financial Companies — regulated lenders that don't take checking deposits), housing financiers, and card issuers upload consumer/commercial loans, **wilful defaulters** (able but refusing to pay), and recovery suits. **Entity resolution** (ID/DOB rules + **NLP** fuzzy name/address matching) links records cleanly—avoiding **unmerged duplicates** (hiding debt) or **false merges** (ruining an innocent person's file).

- **India's Regulatory Milestones:** `1994` RBI Defaulter Disclosure Scheme $\to$ `2000` **CIBIL** launched $\to$ `2005` (rules Dec 2006) **CIC (Regulation) Act** (licensing, privacy, consumer dispute rights) $\to$ multi-bureau competition: **CIBIL, Experian, Equifax, High Mark**.
- **The Reciprocity Principle (Give Data to Get Data!):** Only lenders who regularly upload their complete loan files may pull reports—stopping **free-riders** automatically! *(If Bank B stops uploading for 6 months, its query access gets blocked, blinding it to hidden debts; meanwhile, a clean borrower from Banks D & E carries a **portable reputation** into Bank C for faster, cheaper approval!)*
- **Three Structural Limits:** **(1) 1–2 month reporting lag**, **(2) coverage gaps** (informal/non-member loans missing), and **(3) thin-file borrowers** (zero history).

## Two Bureau Products & The 4-Step Two-Filter Lending Pipeline

*(Remember: a generic **bureau score** uses only shared bureau data; a bank's **internal application scorecard** adds salary, job, and internal history!)*
1. **Numeric Bureau Score (CIBIL $300\text{–}900$; higher = safer):** Tiers: $300\text{–}500$ high risk, $500\text{–}700$ moderate, $700\text{–}900$ low risk (**$700$** = standard triage bar). Fast & **backward-looking** (past repayment discipline).
2. **Credit Information Report (CIR):** Detailed **present & forward-looking** capacity check across **4 sections**: **(a) Identity & summary**, **(b) Account ledger** (every active/closed **tradeline** + monthly **DPD** strings: `000` on time, `090+` default), **(c) Enquiry log** (**hard enquiries** from loan applications—bursts signal credit hunger—vs. **soft enquiries** like self-checks that don't hurt scores), and **(d) Disputes & adverse statuses**:
   - **Write-off:** Removed from active bank books on paper, *legal debt still exists* (huge red flag!).
   - **Settlement:** Closed for a partial lump sum below full balance (severe red flag!).
   - **Waiver:** Bank voluntarily cancels the legal claim.

```mermaid
flowchart LR
    A["Step 1: Score Triage\n(Speed Gate: CIBIL > 700)\ne.g., 620/1,000 pass"] --> B["Step 2: CIR Check\n(Capacity Gate)\nEMIs, DPD, Enquiries"]
    B --> C["Step 3: Document\nVerification\nPay slips, Tax, Collateral"]
    C --> D["Step 4: Policy Sanction\n(or Governed Override)"]
```

*(Why two sequential filters? In the 1,000-applicant example, Step 1 auto-filters the 380 applicants $\le 700$ immediately—saving CIR fees and analyst hours on 38% of intake—while Step 2 catches over-indebted high scorers before Step 3 verification and Step 4 sanction!)*

## Governed Policy Overrides & Bureau AI

Operating under a **Board-authorised Loan Policy** balancing **loan-book growth** against **asset quality** (remember: loans are *assets* on a bank's balance sheet!), a **policy override** occurs when an authorized officer departs from the automated decision using verified off-model facts:
- **Low-side override:** Approving a flagged/declined file *(strictly capped, needs higher sign-off!)*.
- **High-side override:** Declining an auto-approved file (e.g., verified recent layoff).
- **Applicant Raj Case Study:** Passes Step 1 with **CIBIL $740$** ($> 700$), but Step 2 CIR spots a brand-new ₹10 lakh loan at another bank—triggering an automated capacity decline. Step 3 documents prove the ₹10 lakh loan funds a **short-term, self-liquidating business deal backed by confirmed receivables** (contracted customer invoices that will automatically pay off the ₹10 lakh debt without touching personal salary!). The officer executes a **low-side override** within Board limits, logging full written justification and proof for audit and tracking.

*Modern Bureau AI:* **Dual-layer** bureau + proprietary ML scoring, **NLP CIR parsing** in seconds, fraud engines catching **loan-stacking** (applying at 5 banks at once to exploit the 1–2 month reporting lag!) and **synthetic identity fraud** (real ID + fake persona), and **closed-loop override analytics** feeding proven override patterns back into model retraining.

---

# 8.4 Applied Lab: Reject Inference (Handling Unseen Declines)

## Macro Lockstep & The KGB vs. TTD Selection Bias

Twelve years of simulated bureau trends (`credit_bureau_market_trends.csv`) show average bureau scores and **$90+$ DPD delinquency rates** move in strict **inverse lockstep** across economic cycles (alongside **new-to-credit share**), proving static score bands drift in recessions.

Inside a bank (`underwriting_applicants_with_rejects.csv`: $10{,}000$ applicants), roughly **$62\%$ are approved** (**KGB = "known good/bad"** with observed outcomes) and **$38\%$ are rejected** (missing outcomes!), creating **sample selection bias** between KGB and the full **"through-the-door" (TTD)** applicant pool. Missingness is **MAR** (Missing at Random) if declines used only recorded features $\mathbf{x}_i$, or **MNAR** (Missing Not at Random) if unrecorded officer impressions/rules drove declines. Training purely on KGB biases coefficients whenever cut-offs are later relaxed!

## Four-Step Parceling Workflow & Why Reject Inference Is Debated

**Reject inference** estimates missing default labels for rejected applicants and refits the scorecard (lab uses 5 features: `age`, `monthly_income`, `credit_utilization`, `delinquencies_24m`, `employment_years`):
1. **Fit `approved_only_model`:** Logistic regression on the $62\%$ approved rows.
2. **Probabilistic Parceling:** Score the $38\%$ rejected rows to get $\hat{p}_i$, then draw **random binary labels** proportional to risk rather than a naive $0.50$ cutoff (which would wrongly tag risky $\hat{p}_i = 0.35$ rejects as `0`!):
   $$
   y_i^{\text{inferred}} \sim \text{Bernoulli}(\hat{p}_i)
   $$
   *(Verify rejects show higher average $\hat{p}_i$ than approves and simulated `1`s match mean $\hat{p}_i$.)*
3. **Refit `augmented_model`:** Stack all $10{,}000$ rows (observed approves + inferred rejects), refit logistic regression, and inspect how weights (like `credit_utilization`) shift.
4. **Simulation-Only Ground-Truth Backtest:** Using the withheld `true_default_flag_backtest_only` column (impossible in real life!), compare `approved_only_model` vs. `augmented_model` ROC-AUC on rejected applicants and verify true bad-rate separation.

> [!warning] Why Reject Inference Remains Controversial (and Two Worse Extremes)
> 1. **Extrapolation / Self-Training Bias:** Parceling gets $\hat{p}_i$ from `approved_only_model` itself—under MNAR hidden factors or out-of-range rejects, it reinforces existing bias while adding random Bernoulli noise without true new data!
> 2. **Unverifiable Ground Truth:** Real banks never see declined defaults unless they run costly **random-accept experiments** or track rejected applicants' future loans at other banks via **credit bureaus**.
> 3. **Still Better Than Naive Extremes:** Labeling **"All-Rejects-Bad" (`1`)** is too pessimistic (over-tightens cut-offs, loses good clients); labeling **"All-Rejects-Good" (`0`)** is **far more dangerous**—it understates $PD$, lowers capital, triggers severe **adverse selection**, and wrecks profits under asymmetric lending losses!

*(Bridge to Week 9: Retail pooling ends here—Week 9 returns to wholesale **corporate credit rating models**, where tiny default counts, no CIBIL scores, and high $12\%\text{–}30\%$ asset correlations demand financial ratios plus structured qualitative judgment!)*

---

# Quick Exam Cheat Sheet

## Plain-English Word List

| Term | Simple Meaning |
| :--- | :--- |
| **Regulatory Retail / $\rho$** | Standardised, homogeneous, granular, small-ticket pool; low **asset correlation** ($\rho = 0.15$ mortgage, $0.04$ QRE, dynamic other retail). |
| **$WCDR$ / $MA = 1$** | $99.9\%$ crisis default rate (Vasicek) feeding $RWA = 12.5\cdot EAD\cdot LGD\cdot(WCDR - PD)$; retail IRB skips Maturity Adjustment. |
| **Application vs. Behavioural** | Day-1 static origination scorecard vs. dynamic existing-customer repayment scorecard (higher Gini; blended over Months 0–12). |
| **Account Aggregator (AA)** | RBI consent-based encrypted bank-statement pipe enabling day-1 cash-flow behavioural scoring for NTB borrowers. |
| **$\text{WoE}$ / $\text{IV}$** | Bin log-odds strength $\ln(\%\text{Good}/\%\text{Bad})$ / total feature separation (`<0.02` drop, `>0.50` check target leakage!). |
| **$\text{PDO}$ / Factor / Offset** | Points to Double Good-to-Bad Odds (e.g., 20) converting log-odds into transparent additive integer scorecard points. |
| **KS Statistic / PSI** | Max separation between good & bad cumulative curves / monthly drift score (`>= 0.25` triggers redevelopment). |
| **CIC / Reciprocity / Entity Resolution** | Licensed credit bureau (CIBIL/Experian/Equifax/High Mark) / give data to query data / linking fragmented records cleanly. |
| **CIBIL Score vs. CIR** | Backward-looking $300\text{–}900$ triage score (Filter 1, $>700$) vs. present/forward-looking EMI & tradeline report (Filter 2). |
| **Write-off / Settlement / Waiver** | Accounting removal (debt still owed!) / partial discounted payoff (red flag) / voluntary legal forgiveness. |
| **Policy Override (Low vs. High)** | Documented human exception: approving a flagged file (**low-side**, strictly capped) vs. declining an auto-approve (**high-side**). |
| **Reject Inference / Parceling (KGB vs. TTD)** | Inferring unobserved default labels ($y \sim \text{Bernoulli}(\hat{p}_i)$) on rejected applicants to bridge approved (KGB) and total (TTD) pools. |

## How to Answer Typical Subjective Exam Questions

1. **"How does Basel classify retail portfolios, simplify retail IRB, and set asset correlation ($\rho$) across sub-categories?"** — List the 4 qualification rules (standardisation, homogeneity, granularity, low ticket size), 4 exclusions (investments, mortgages, staff, VC/capital markets), and 2 IRB simplifications (merged F/A-IRB = internal $PD/EAD/LGD$; $MA = 1$). Give the 3 $\rho$ formulas ($0.15$ mortgage, $0.04$ QRE, $0.03 + 0.13e^{-35\cdot PD}$ other retail) and debunk the **"credit cards are safer" myth** (unsecured $65\%$ $LGD$ makes card $RWA$ and $EL$ exceed mortgages!).
2. **"Contrast Application vs. Behavioural Scorecards, and explain how $\text{WoE}$, $\text{IV}$, and $\text{PDO}$ build a transparent retail scorecard."** — Contrast static origination vs. dynamic repayment/utilization/MPD behavior (Month 0 $\to$ 12 blending + **Account Aggregator** closing the NTB gap). Explain fine/coarse monotonic classing, column-share $\text{WoE}/\text{IV}$ (`<0.02` drop, `>0.50` leakage check), 3-stage pipeline ($60 \to 52 \to 37 \to 12$ via corr/IV/RFE + out-of-time stability), and $\text{PDO}$ scaling ($\text{Base }600$ at $50:1$, $\text{PDO }20 \implies \text{Factor }28.85, \text{Offset }487.12$; leaves AUC/Gini unchanged!).
3. **"Why don't banks use a $0.50$ scorecard cut-off, and how do they monitor deployed scorecards?"** — Explain **cost asymmetry**: at $4\%$ NIM and $60\%$ $LGD$, 1 default wipes out **15** good loans! Thus cut-offs follow target default rates and 3-zone bands (Auto-Approve / Grey Zone / Auto-Decline). Monitor **discrimination** (AUC, Gini, KS) vs. monthly **drift (PSI)**: recalibrate if rank holds, redevelop if $\text{PSI} \ge 0.25$ or discrimination breaks.
4. **"Explain how Credit Bureaus (CICs), Reciprocity, Two-Filter Triage, and Governed Policy Overrides work together."** — Explain information asymmetry, India's CIC Act (2005) & 4 bureaus, **reciprocity** (Bank A vs. Bank B), entity resolution, and bureau limits (1–2 mo lag $\to$ **loan-stacking**, informal gaps, thin-file). Contrast backward-looking **CIBIL score** (Filter 1: $>700$ cuts 38% cheaply) vs. forward-looking **CIR** (Filter 2: tradelines, DPD, hard vs. soft enquiries, write-off vs. settlement vs. waiver). Illustrate **Applicant Raj** ($740$ score, ₹10L new loan, verified self-liquidating receivables $\to$ documented low-side override!).
5. **"What is Reject Inference, how does Parceling work, and why is it controversial?"** — Define **KGB (62% approved)** vs. **TTD (100% applicants)** sample selection bias (MAR vs. MNAR). Walk through the 4-step **parceling** workflow (`approved_only_model` $\to$ stochastic $y_i \sim \text{Bernoulli}(\hat{p}_i)$ avoiding $0.50$ cutoff $\to$ `augmented_model` $\to$ simulation-only backtest). Critique its self-training/extrapolation limits and unverifiable ground truth in real life (random-accept tests / bureau tracking), while proving why **"All-Rejects-Good"** is far more dangerous than **"All-Rejects-Bad"** (adverse selection + asymmetric losses).
