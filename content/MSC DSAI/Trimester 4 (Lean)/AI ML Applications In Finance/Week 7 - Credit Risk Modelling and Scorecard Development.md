> [!info] Beginner-Friendly Lean Notes
> **What This Week Answers:** When someone applies for a loan, how does a bank estimate how much money it expects to lose, turn messy applicant details into clean risk scores (**WOE / IV**), build a 300–900 **points credit scorecard**, and spot when incoming borrowers start changing after launch?
> **Read Time:** ~10 min | **Full Detailed Notes:** [Open Original Note](<../../Trimester 4/AI ML Applications In Finance/Week 7 - Credit Risk Modelling and Scorecard Development.md>)
> *(Currency key: **₹** = Indian Rupees; 1 lakh = 100,000; 1 crore = 100 lakh = 10 million.)*

# The Big Picture: Inside a Bank's Credit Scorecard Engine

Week 6 gave us the rules for classifying rare defaults safely. **Week 7 applies those rules to banking's most important regulated workflow: credit risk modelling.** Instead of letting an opaque black box spit out "Approve" or "Reject," banks break loan risk into **three modular numbers**—how likely default is (**PD**), how much gets lost if it happens (**LGD**), and how much money is still unpaid (**EAD**).

We build the complete credit engine step by step: **loan economics, PD/LGD/EAD & the 3-stage lifecycle** (`7.1`) → **turning messy applicant features into Weight of Evidence (WOE) & picking predictors with Information Value (IV)** (`7.2`) → **Logistic Regression, integer-points scorecards & PSI monitoring** (`7.3`) → **RoadStar Finance's two-wheeler loan scorecard lab** (`7.4`).

```mermaid
flowchart LR
    A["7.1 Loan Data & Lifecycle (PD, LGD, EAD)"] --> B["7.2 Binning, WOE & IV Selection"]
    B --> C["7.3 Logistic Regression → PDO Points Scorecard"]
    C --> D["7.3–7.4 Cut-Off, Reason Codes & PSI Monitoring"]
```

---

# 7.1 Credit Risk Economics, PD/LGD/EAD & the Lifecycle

## Why One Bad Loan Wipes Out Dozens of Good Ones

Banks earn money through **financial intermediation**—borrowing from depositors/investors at a **cost of funds** (say $6\%$) and lending at a higher rate (say $10\%$). The gap ($4\%$) is the **interest spread** (banking's revenue margin—not statistical spread!). After ~$1\%$ operating costs, the bank keeps only a **$3\%$ net margin** ($₹3,000$/year on a $₹1,00,000$ loan). If **one** borrower **defaults** (breaks their repayment contract) and never pays back the $₹1,00,000$ **principal** (borrowed sum), that single loss wipes out the yearly profit of **more than $33$ good loans** (or ~$16\text{–}17$ loans even if half is recovered)!

**How EMIs Work (Amortizing Loans):** Almost all consumer loans charge **compound interest** over their **tenure** (lifetime)—only rare exceptions like concessional bank-staff loans (e.g., SBI employee loans) use **simple interest**. Under an **amortizing loan**, you pay a fixed monthly **EMI (Equated Monthly Installment)** until the loan hits zero. Because each month's interest is calculated on the *remaining unpaid principal*, early EMIs are mostly interest!
- *Concrete check:* On a $20$-year $₹50\text{ lakh}$ home loan at $8\%$, Month-1 interest alone is $\frac{0.08}{12} \times ₹50\text{L} \approx ₹33,333$ out of a $₹41,822$ EMI—leaving under $₹8,500$ to shrink principal!
- **Two huge takeaways:** (1) Prepaying in years $1\text{–}3$ saves massive future interest (prepaying after year $15$ barely helps), and (2) **early defaults** happen when almost **$100\%$ of the original loan** is still at risk!

## The Three Modular Parameters & Expected Loss ($\text{EL}$)

Rather than predicting rupee loss with one messy model, banks model **three separate risk components** (each has different drivers and training datasets—e.g., LGD trains *only* on defaulted loans!):

1. **Probability of Default ($\text{PD}$):** The chance (between $0$ and $1$) that a borrower defaults within a set window (usually $12$ months)—estimated per risk tier using Week 6's classification tools.
2. **Loss Given Default ($\text{LGD}$):** The fraction of owed money actually lost after **liquidating collateral** (seizing and selling pledged assets like houses/bikes), collections, and legal costs—the flip side of the **Recovery Rate ($\text{RR}$)**:
   $$
   \text{LGD} = 1 - \text{RR}
   $$
   **Secured loans** (home/auto backed by physical **collateral**) have much lower $\text{LGD}$ than **unsecured loans** (personal loans/credit cards backed only by a written promise to pay). *Surprise insight:* A secured loan with $6\%$ $\text{PD}$ and $15\%$ $\text{LGD}$ ($0.9\%$ expected loss rate) loses *less* per rupee than an unsecured loan with $3\%$ $\text{PD}$ and $80\%$ $\text{LGD}$ ($2.4\%$)!
3. **Exposure at Default ($\text{EAD}$):** Total rupees still unpaid at the moment of default. Easy to predict for **amortizing term loans** (follows the EMI schedule), much trickier for **revolving credit** (credit cards/credit lines where struggling borrowers often max out a $₹40,000$ balance up to their $₹2,00,000$ limit right before defaulting!).

$$
\text{Expected Loss (EL)} = \text{PD} \times \text{LGD} \times \text{EAD}, \qquad \text{EL}_{\text{portfolio}} = \sum_{i=1}^{N} \text{PD}_i \times \text{LGD}_i \times \text{EAD}_i
$$

**Why $\text{EL}$ runs the bank:** Across a bank's **loan book** (all active loans), $\text{EL}$ sets **provisions / loan-loss reserves** (cash set aside for normal expected losses), feeds **Basel regulatory capital** (extra shareholder equity buffers protecting against *unexpected* recession spikes), and drives **sanctioning** (approvals) and **risk-based pricing** (charging higher interest rates to riskier tiers).

- *Worked Example 1:* Partially secured loan, $\text{EAD} = ₹10\text{L}$, $\text{PD} = 3\%$, $\text{RR} = 60\% \implies \text{LGD} = 1 - 0.60 = 40\% \implies \text{EL} = 0.03 \times 0.40 \times ₹10,00,000 = \mathbf{₹12,000}$.
- *Worked Example 2 (Amortized Loan):* Original $₹10\text{L}$ loan ($\text{PD} = 4\%$, $\text{LGD} = 45\%$) is paid down over $1.5$ years to **$₹8\text{L}$ remaining principal** $\implies \text{EL} = 0.04 \times 0.45 \times ₹8,00,000 = \mathbf{₹14,400}$ *(using the original $₹10\text{L}$ would wrongly overstate $\text{EL}$ at $₹18,000$!)*.

## The Three-Stage Credit Risk Lifecycle

As a loan ages, the bank gains brand-new data—so specialized teams run different models at each stage (using the same WOE/IV/logistic toolkit):

| Stage | Timing | Data Available | Main Model & Target | Core Decisions |
| :--- | :--- | :--- | :--- | :--- |
| **1. Origination** | At application (before payout) | **KYC** ID checks, **credit bureau** (CIBIL/Experian), application form, $3$ mo payslips / $3$ yr ITRs | **Application Scorecard** ($\text{PD}$) | Approve, decline, manual review, set interest rate |
| **2. Ongoing Monitoring** | Active loan after **disbursement** | Application data **+ actual monthly payments & credit usage** | **Behavioural Scorecard** (updated $\text{PD}$ — *more accurate!*) | Credit limit raises, **cross-sell** offers, early distress warnings |
| **3. Collections & Recovery** | Overdue / defaulted loan | Full payment trail, overdue depth, collateral & recovery history | **Collections / Recovery Models** ($\text{LGD}$) | Prioritize calls vs. legal action vs. **write-off** (recording an uncollectible loss); update future $\text{LGD}$ |

**The Overdue Ladder — Days Past Due (DPD) Buckets:**
1. **$0\text{–}30$ DPD:** Even a 1-day bounced EMI is logged; bank staff call to collect EMI + late fee.
2. **$30\text{–}60$ DPD:** Sent to external recovery agencies whose commissions climb steeply (e.g., ~$₹3,000$ rising toward $₹10,000$ on a $₹33,000$ EMI)—directly increasing $\text{LGD}$!
3. **$60\text{–}90$ DPD:** Higher agency fees, penalties, and heavy damage to the borrower's external CIBIL/Experian score.
4. **$90+$ DPD = Non-Performing Asset (NPA):** Official regulatory definition of **retail default** (used as `default_12m` in Section 7.4!).

---

# 7.2 Feature Engineering & Variable Selection: WOE and IV

Credit models speak in **good-to-bad odds** ($\text{Odds} = p_{\text{good}} / p_{\text{bad}}$; e.g., $90\%$ repayment $= 9:1$, $95\%$ $= 19:1$) and **log-odds** $\ln(\text{Odds})$. Feeding raw rupees directly into linear logistic regression wrongly assumes earning an extra $₹1\text{ lakh}$ changes risk identically at $₹5\text{L} \to ₹6\text{L}$ and at $₹95\text{L} \to ₹1\text{ cr}$!

## Weight of Evidence ($\text{WOE}$)

**Weight of Evidence ($\text{WOE}$)** groups every numeric or categorical feature into bins $j = 1, \dots, k$ (strictly on training data!) and replaces each bin with one universal risk number:

$$
\%\text{Good}_j = \frac{G_j}{G}, \qquad \%\text{Bad}_j = \frac{B_j}{B}, \qquad \text{WOE}_j = \ln\left(\frac{\%\text{Good}_j}{\%\text{Bad}_j}\right)
$$

*(Be careful! $\%\text{Good}_j$ is the share of **all** good borrowers in the training set who landed in bin $j$—NOT the bin's own repayment rate! Add **$0.5$ smoothing** to empty bins so you never divide by zero or take $\ln(0)$.)*

Algebraically, $\frac{\%\text{Good}_j}{\%\text{Bad}_j} = \frac{\text{Bin } j \text{ Good:Bad Odds}}{\text{Portfolio Baseline Good:Bad Odds}}$, so $\text{WOE}_j$ is literally the bin's **log-odds lift** vs. average!
- **$\text{WOE}_j > 0$ = Safer than average** (bigger share of goods than bads).
- **$\text{WOE}_j < 0$ = Riskier than average** (bigger share of bads than goods).
- **$\text{WOE}_j \approx 0$ = Average / uninformative.**

> [!warning] Sign Convention Alert!
> Some textbooks put Bad on top ($\ln(\%\text{Bad} / \%\text{Good})$), flipping every sign. In Week 7, **Good is ALWAYS on top**, so **higher $\text{WOE}$ = safer borrower = higher credit score!**

- *Quick Age Example:* Age $18\text{–}25$ holds $10\%$ of Goods and $18\%$ of Bads $\implies \text{WOE} = \ln(0.10/0.18) \approx \mathbf{-0.588}$ (higher risk). Age $51+$ holds $15\%$ of Goods and $8\%$ of Bads $\implies \text{WOE} = \ln(0.15/0.08) \approx \mathbf{+0.629}$ (lower risk).

**Four reasons credit teams love $\text{WOE}$:** (1) Puts rupees, ages, ratios, and categories onto one **unit-free scale**, (2) **absorbs non-linear curves** before linear regression, (3) enforces **monotonic, auditable bins** (**Fine Classing** splits into ~6 quantiles to explore $\to$ **Coarse Classing** merges noisy bins until non-missing bins move strictly one direction and have solid size), and (4) converts cleanly into **integer scorecard points**.

**Missing Data Superpower:** Never blind-fill missing `bureau_score` with the mean or median! $\text{WOE}$ places missing values in their own **Missing bin** to measure their true empirical risk—crucial for **thin-file** (**new-to-credit**) borrowers who have zero prior credit history and behave very differently from average seasoned borrowers! *(Test/production scoring always reuses frozen training bin edges and $\text{WOE}$ values; unseen categories get $\text{WOE} = 0$.)*

## Information Value ($\text{IV}$) & Variable Selection

To rank which $\text{WOE}$ variables actually separate good borrowers from bad ones, compute **Information Value ($\text{IV}$)**:

$$
\text{IV} = \sum_{j=1}^{k} \left(\%\text{Good}_j - \%\text{Bad}_j\right) \times \text{WOE}_j
$$

Because $(\%\text{Good}_j - \%\text{Bad}_j)$ and $\text{WOE}_j$ always share the same sign, every bin adds $\ge 0$—and tiny outlier bins can't distort the total!

| $\text{IV}$ Range | Predictive Power | Action |
| :--- | :--- | :--- |
| $< 0.02$ | Useless | Drop |
| $0.02 \text{–} 0.10$ | Weak | Usually drop unless strong business need |
| $0.10 \text{–} 0.30$ | **Medium** | Strong scorecard candidate |
| $0.30 \text{–} 0.50$ | **Strong** | Prime scorecard candidate |
| **$> 0.50$** | **Suspiciously High (RED FLAG!)** | **Stop & audit for Data Leakage!** |

> [!warning] Why $\text{IV} > 0.50$ Is a Red Flag, Not a Victory!
> Real human repayment behavior is messy at application time—an $\text{IV} > 0.50$ usually means **data leakage** (e.g., accidentally joining post-loan "collections referral" or "current DPD" into application data!). Always check **data lineage** (where the column came from) and **point-in-time availability**!

**Hand-Calculated Income Example ($1{,}000$ Good, $100$ Bad):**

| Income Bin | Good ($G_j$) | Bad ($B_j$) | $\%\text{Good}_j$ | $\%\text{Bad}_j$ | $\text{WOE}_j$ | $\text{IV}_j$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| Under $₹25,000$ | $200$ | $40$ | $20\%$ | $40\%$ | $-0.693$ | $0.1386$ |
| $₹25,000\text{–}₹50,000$ | $400$ | $35$ | $40\%$ | $35\%$ | $+0.134$ | $0.0067$ |
| Above $₹50,000$ | $400$ | $25$ | $40\%$ | $25\%$ | $+0.470$ | $0.0705$ |
| **Total** | **$1{,}000$** | **$100$** | **$100\%$** | **$100\%$** | — | **$0.216$ (Medium!)** |

Notice $\text{WOE}$ rises cleanly ($-0.693 \to +0.134 \to +0.470$ = monotonic!). *(Underwriting tip: Even rich borrowers default if heavy **liabilities** [existing EMIs/cards] eat their **disposable income**—so banks pair income with **EMI burden** [e.g., $\le 30\%$ of a $₹1\text{L}$ salary] and bureau **credit card utilization** [ideally $< 20\text{–}30\%$, not $₹8\text{L}$ used on a $₹10\text{L}$ limit]!)*

**Final Selection ($8\text{–}15$ Predictors):** Because $\text{IV}$ looks at one variable at a time (**univariate**) and ignores redundant twins (like loan amount vs. EMI), combine training $\text{IV}$ with **4 extra checks**: (1) **Correlation screening**, (2) **Test-set $\text{IV}$ stability** (using fixed training bins), (3) **Monotonicity**, and (4) **Business plausibility & fairness** (e.g., dropping `region` as a possible geographic bias proxy even if $\text{IV} \ge 0.02$!).

---

# 7.3 Logistic Regression, Points Scorecards & Governance

## Logistic Regression on $\text{WOE}$ Features

Logistic regression remains the gold standard for application scorecards because it is **transparent**, **regulator-accepted**, and **synergizes with $\text{WOE}$** (since binning already captured non-linear curves!). Under the **Good-Outcome (Scorecard) Convention**:

$$
\ln\left(\frac{p_{\text{good}}}{1 - p_{\text{good}}}\right) = \ln\left(\text{Odds}_{\text{good:bad}}\right) = \alpha + \sum_{i=1}^{n} \beta_i w_i
$$

Because higher $\text{WOE}$ ($w_i$) means *safer*, every valid predictor MUST get a **positive weight ($\beta_i > 0$)**! *(If you instead predict $p_{\text{bad}}$, all signs simply flip: $\alpha' = -\alpha$ and $\beta'_i = -\beta_i < 0$.)*

> [!warning] Multicollinearity & Sign Reversals
> If two correlated $\text{WOE}$ variables enter together (**multicollinearity**), one can flip negative ($\beta_i < 0$)—absurdly *punishing* safer bins! Always screen with pairwise correlations and **VIF (Variance Inflation Factor)** before sign-off. Validate strictly on held-out test data via **AUC-ROC**, **Gini** ($2\cdot\text{AUC}-1$), and **KS** (typical retail scorecard target: **$KS_{100} = 30\text{–}50$**).

## Turning Log-Odds into an Integer Points Scorecard (`PDO`)

No branch manager wants to read `log-odds = 2.41`. Banks apply a lossless linear scale using **Points to Double the Odds ($\text{PDO}$)**—a chosen constant (typically $20$ or $40$) so **adding $\text{PDO}$ points ALWAYS doubles good-to-bad odds anywhere on the scale** (**proportional risk invariance**, e.g., $5:1 \to 10:1$ or $20:1 \to 40:1$):

$$
\text{Factor} = \frac{\text{PDO}}{\ln 2}, \qquad \text{Offset} = \text{Base Score} - \text{Factor} \times \ln(\text{Base Odds}), \qquad \text{Score} = \text{Offset} + \text{Factor} \times \ln(\text{Odds})
$$

Splitting intercept $\alpha$ and $\text{Offset}$ evenly across $n$ predictors gives exact **per-bin integer points** (whose sum equals the exact scaled score!):

$$
\text{Points}_{ij} = \left(\beta_i \cdot \text{WOE}_{ij} + \frac{\alpha}{n}\right) \times \text{Factor} + \frac{\text{Offset}}{n}
$$

- *Spec A ($600$ at $10:1$, $\text{PDO} = 20$):* $\text{Factor} = 20/\ln 2 \approx \mathbf{28.854}$; $\text{Offset} = 600 - 28.854\ln(10) \approx \mathbf{533.56}$. Check doubled odds ($20:1$): $533.56 + 28.854\ln(20) = \mathbf{620}$ ($600 + 20$)!
- *Spec B (RoadStar Lab: $700$ at $20:1$, $\text{PDO} = 40$):* $\text{Factor} \approx \mathbf{57.708}$; $\text{Offset} \approx \mathbf{527.12}$ $\implies 740 = 40:1$ ($\approx 2.4\%$ PD), $660 = 10:1$ ($\approx 9.1\%$ PD).

**How It Works Live:** Sum an applicant's bin points and compare against a **score cut-off** (balancing approval volume against bad rate): approve above (with **risk-based pricing** tiers), send borderline cases to **manual underwriting**, and decline below. **Adverse-action reason codes** are automatic: rank the variables with the biggest point shortfall, $\max_j(\text{Points}_{ij}) - \text{Points}_{i,\text{earned}}$!

## Post-Launch Monitoring (`PSI`) & RBI Governance

After launch, applicant profiles change (new sales channels, economy shifts). Banks track score drift monthly using the **Population Stability Index ($\text{PSI}$)** across $B = 10$ fixed training score deciles (floor empty bins at $0.0001$):

$$
\text{PSI} = \sum_{b=1}^{10} \left(\%\text{Recent}_b - \%\text{Training}_b\right) \times \ln\left(\frac{\%\text{Recent}_b}{\%\text{Training}_b}\right)
$$

*(Exact same math shape as $\text{IV}$! $\text{IV}$ compares Good vs. Bad; $\text{PSI}$ compares **Recent vs. Training**!)*

| $\text{PSI}$ Range | Meaning | Action |
| :--- | :--- | :--- |
| **$< 0.10$** | Stable | Routine monitoring |
| **$0.10 \text{–} 0.25$** | Moderate shift | Investigate drivers (channel mix, thin-file share, macro) |
| **$> 0.25$** | **Major shift** | Strong signal to recalibrate or rebuild on recent data |

> [!warning] High PSI $\neq$ Proven Model Failure!
> Because recent loans haven't aged $12$ months yet, high $\text{PSI}$ only proves the **incoming applicant mix shifted**—not that ranking broke! Investigate root causes and track early-delinquency **vintages** (monthly/quarterly origination cohorts) before panicking.

**RBI AI Governance & Champion–Challenger Rules:** RBI rolled out draft credit MRM rules (**Aug 2024**), the **FREE-AI framework** (**Aug 2025**: credit AI must be **explainable, auditable, and fair**), and broad AI/ML model-risk rules (**Jun 2026**). Before replacing a live Logistic Regression **champion** with a higher-AUC tree-ensemble **challenger**, pass **5 mandatory checkpoints**: (1) leakage/overfitting audit, (2) reliable per-applicant reason codes (e.g., SHAP), (3) material commercial value justifying complexity, (4) fairness / **disparate impact** testing, and (5) full transparency on any third-party fintech vendor model.

---

# 7.4 Week 7 Lab: RoadStar Two-Wheeler Scorecard (`two_wheeler_loans.csv`)

**Scenario:** **RoadStar Finance** (an NBFC financing scooters, motorcycles, and premium bikes) wants to replace inconsistent manual lending ($\approx 8.4\%$ $12$-month default rate across $8{,}500$ historical booked loans; `default_12m` $= 90+$ DPD) with an explainable application scorecard, plus monitor $2{,}000$ recent unlabelled applicants (`recent_applications.csv`). Because bikes **depreciate fast** and repossession is pricey, underwriting must be tight!

**Credit Committee's 4 Mandates:** (1) Stratified $70/30$ split (`random_state=42`, train-only binning/WOE/IV), (2) $700 = 20:1$ odds with $\text{PDO} = 40$, (3) approved portfolio bad rate **$\le 5\%$**, (4) fully explainable to declined applicants and auditors.

**Key Predictors & Built-In Challenges:**
- `down_payment_pct` shrinks **LTV (Loan-to-Value $= 100\% - \text{down\_payment\_pct}$)** cushioning depreciation; `bureau_score` is **missing for $\approx 12.7\%$** (**thin-file** applicants isolated in `'Z) Missing'` via `bin_series`); `enquiries_6m` tracks credit hunger *(Step 2 verification checkpoint on `[-INF, 0, 1, 2, INF]`: $\text{WOE}(0) = 0.508$, $\text{WOE}(3+) = -0.56$, $\text{IV} = 0.127$)*; `existing_emi_burden_pct`, `employment_type`, `months_at_address` capture repayment capacity/stability; `region` is scrutinized as a potential fairness/proxy risk!

**11-Step Lab Highlights:**
- **Steps 1–5 (Binning & Selection):** Train-only $6$-quantile fine classing $\to$ monotonic coarse classing (`bureau_score: [-INF, 618, 692, 763, INF]`, keeping `'Z) Missing'` separate) $\to$ `apply_woe` (unseen categories $\to 0$) screened jointly on train IV, test IV stability, monotonicity, pairwise correlation, and fairness.
- **Steps 6–8 (Fit, Points & Reasons):** Fit `LogisticRegression(C=1e6)` targeting `1 - y_train` (verify all $\beta_i > 0$, benchmark test AUC/Gini/KS vs. $30\text{–}50$ KS target) $\to$ convert to `700 / 20:1 / PDO=40` integer points table, check monotonic bad rates across 5 score bands, find lowest cut-off achieving bad rate $\le 5\%$ $\to$ generate top-2 decline reasons via `reasons(row, k=2)` point shortfalls (using fair wording for thin-file declines!).
- **Steps 9–11 (PSI, Challenger & Memo):** Compute 10-decile **PSI** on `recent_applications.csv` (checking thin-file share & mean score shift) $\to$ benchmark regularized `HistGradientBoostingClassifier` (`max_depth=2, learning_rate=0.05, max_iter=120, min_samples_leaf=60`) against the 5 governance gates $\to$ write a $150\text{–}250$ word Credit Committee memo flagging finite-sample uncertainty, drift, and **selection bias / reject inference** (development data only contains historically *approved* booked loans—never observing how historically *declined* applicants would have performed!).

---

# Quick Exam Cheat Sheet

## Plain-English Word List

| Term | Simple Meaning |
| :--- | :--- |
| **Financial Intermediation & Spread** | Borrowing deposits at cost of funds and lending higher; gap = spread (thin margin vs. huge principal loss!). |
| **Amortizing Loan & EMI** | Fixed monthly payment where early months are mostly interest—so early defaults leave ~100% principal unpaid! |
| **PD / LGD / EAD / EL** | Default chance / % lost after recovery ($1-\text{RR}$) / rupees owed at default; **$\text{EL} = \text{PD}\times\text{LGD}\times\text{EAD}$**. |
| **Application vs. Behavioural Scorecard** | Origination PD model (bureau + form) vs. active-loan PD model (adds real payment habits — more accurate!). |
| **DPD & NPA** | Days Past Due overdue ladder ($0\text{–}30, 30\text{–}60, 60\text{–}90$); **$90+$ DPD = NPA** (standard retail default). |
| **WOE (Weight of Evidence)** | $\ln(\%\text{Good}_j / \%\text{Bad}_j)$ — bin's log-odds lift vs. average; **higher WOE = safer** (Good on top!). |
| **Thin-File & Missing Bin** | New-to-credit borrower lacking bureau history; isolated in its own WOE bin rather than median-imputed. |
| **Fine vs. Coarse Classing** | Initial granular bins (e.g., 6 quantiles) merged into stable, **monotonic** final bins strictly on `X_train`. |
| **IV (Information Value)** | $\sum(\%\text{Good}_j - \%\text{Bad}_j)\cdot\text{WOE}_j$ — predictive strength ($0.10\text{–}0.50$ good; **$>0.50$ = leakage red flag!**). |
| **PDO (Points to Double Odds)** | Chosen score step (e.g., $20$ or $40$) that always doubles good-to-bad odds anywhere on the scorecard. |
| **PSI (Population Stability Index)** | Score-distribution drift between recent and training applicants ($<0.10$ stable, $>0.25$ major shift!). |
| **RBI FREE-AI & Champion–Challenger** | RBI rules requiring explainable, auditable, fair AI; testing a complex challenger against the live scorecard. |
| **Reject Inference / Selection Bias** | Bias because historical loan data only includes *approved* booked loans, never outcomes of declined applicants. |

## How to Answer Typical Subjective Exam Questions

1. **"Explain the Expected Loss equation and why banks model PD, LGD, and EAD separately."** — State $\text{EL} = \text{PD} \times \text{LGD} \times \text{EAD}$ ($\text{LGD} = 1 - \text{RR}$) with a quick ₹10L worked example ($3\% \times 40\% \times ₹10\text{L} = ₹12,000$). Explain that each parameter has different drivers and datasets (PD = borrower creditworthiness; LGD = secured collateral vs. unsecured recovery trained only on defaults; EAD = EMI amortization vs. credit-card drawdowns) and feeds provisions, Basel capital, and risk-based pricing.
2. **"Compare the three stages of the Credit Risk Lifecycle and trace the DPD bucket ladder."** — Contrast **Origination** (Application Scorecard, PD), **Ongoing Monitoring** (Behavioural Scorecard adding real payments, stronger PD), and **Collections & Recovery** (LGD, write-offs). Walk through $0\text{–}30$, $30\text{–}60$ (rising agency commissions raising LGD), $60\text{–}90$ (bureau damage), and **$90+$ DPD = NPA**.
3. **"Define WOE and IV, explain how WOE handles thin-file borrowers, and state why $\text{IV} > 0.50$ is dangerous."** — Give both formulas (Good in numerator $\implies$ higher WOE = safer; $0.5$ smoothing), explain Fine $\to$ Coarse monotonic binning and the 4 WOE benefits, show why a dedicated **Missing bin** beats mean/median imputation for thin-file applicants, list IV tiers, and explain why **$\text{IV} > 0.50$ flags data leakage** (e.g., post-loan DPD in application data) + why IV must be paired with correlation, test-IV stability, monotonicity, and fairness checks.
4. **"How does a Logistic Regression model convert into a 300–900 points scorecard with adverse-action reason codes?"** — Show Good-outcome logistic regression ($\beta_i > 0$; warn on multicollinearity/VIF sign reversals), define **PDO**, give **Factor** $= \text{PDO}/\ln 2$, **Offset**, and $\text{Points}_{ij}$ (illustrate $700 = 20:1, \text{PDO}=40 \implies 740 = 40:1$), and show how decline reason codes come natively from per-variable point deficits $\max_j(\text{Points}_{ij}) - \text{Points}_{i,\text{earned}}$.
5. **"Explain PSI monitoring, RBI's FREE-AI expectations, and the 5 checkpoints before deploying a Gradient Boosting challenger."** — Define 10-decile **PSI** bands ($<0.10$ / $0.10\text{–}0.25$ / $>0.25$) and stress that high PSI signals **applicant mix shift**, not proven ranking failure (verify via thin-file share & vintage tracking!). Cite RBI **FREE-AI** (explainable, auditable, fair) and list the **5 champion–challenger checkpoints** (leakage audit, reason codes, material lift, disparate-impact fairness, vendor transparency) plus **reject inference** bias.
