> [!info] Lean Exam Briefing
> **The Big Picture:** Regulated banks don't feed raw loan applications into a black-box classifier. They break credit loss into three modular questions—will the borrower default ($\text{PD}$), how much do we lose if they do ($\text{LGD}$), and how much balance is at risk ($\text{EAD}$)—and turn messy applicant data into transparent, auditable integer-point **credit scorecards** using $\text{WOE}$, $\text{IV}$, logistic regression, $\text{PDO}$ scaling, and ongoing stability monitoring.
> **Read Time:** ~7 min | **Full Deep-Dive:** [Open Original Note](<../../Trimester 4/AI ML Applications In Finance/Week 7 - Credit Risk Modelling and Scorecard Development.md>)

# The Big Picture: What This Week Is Really About

Imagine running a bank. Your entire business is **financial intermediation**: you borrow money from depositors and bond investors at a **cost of funds**, lend it out at a higher interest rate, and pocket the gap—the **interest spread**. Sounds cozy until you hit banking's brutal asymmetry: if you lend `₹1,00,000` at $10\%$ using $6\%$ funds and spend $1\%$ on overhead, your net profit is just **$3\%$ (`₹3,000` a year)**. If that one borrower walks away without paying (a **default**), you don't just lose `₹3,000`—you lose the whole `₹1,00,000` **principal**, wiping out a full year's profit from **more than 33 good loans** (or about $16\text{–}17$ loans if you recover half).

That single lopsided math problem is why Week 7 exists. Last week gave you the imbalanced classification toolkit; this week puts it to work in banking's core underwriting engine, **credit risk modelling**, where accuracy alone isn't enough—you also need auditability, stability, and regulatory trust.

The story unfolds in four connected acts. First, you break credit loss into three separate building blocks ($\text{PD}$, $\text{LGD}$, $\text{EAD}$) and map them across a loan's life (**7.1**). Next, you discover raw applicant data is too noisy and non-linear for linear models, so you reshape it with **Weight of Evidence ($\text{WOE}$)** and screen it with **Information Value ($\text{IV}$)** (**7.2**). Then you fit a disciplined logistic regression, convert abstract log-odds into a crisp $300\text{–}900$ integer-point scorecard using **Points to Double the Odds ($\text{PDO}$)**, and guard it after launch with **$\text{PSI}$** and **RBI** governance rules (**7.3**). Finally, **7.4** walks the entire pipeline end-to-end on *RoadStar Finance*'s two-wheeler loan portfolio.

```mermaid
flowchart LR
    A["Split Data (Train Only)"] --> B["Fine & Coarse Binning"]
    B --> C["WOE Transform & IV Screening"]
    C --> D["Multivariate Check (Corr / VIF)"]
    D --> E["Logistic Regression (Good Odds)"]
    E --> F["PDO Scaling to Points Table"]
    F --> G["Cut-Off, Pricing & Reason Codes"]
    G --> H["Post-Launch PSI & Vintage Monitoring"]
```

---

# 7.1 Credit Risk Fundamentals and the Credit Risk Lifecycle

Once you appreciate how painful a single default is, you immediately notice why standard binary classification ("will this borrower default: yes or no?") falls short. A borrower who defaults on a house loan after paying for 10 years costs the bank far less than someone who defaults on an unsecured credit card in month 2. That's why lending splits risk into **three modular questions**, each answered by a separate parameter.

Before unpacking them, keep one loan-mechanics quirk in mind: standard consumer loans charge **compound interest** (simple interest is mostly restricted to exceptions like concessional bank-employee loans, such as SBI staff loans) and are repaid as a fixed **Equated Monthly Installment (EMI)** over the loan's **tenure**. Because monthly interest is charged on the *remaining* unpaid principal, early EMIs are heavily interest-weighted. On a 20-year `₹50,00,000` mortgage at $8\%$, month 1 charges roughly `₹33,333` in interest out of an `₹41,822` EMI—retiring under `₹8,500` of principal! Two practical takeaways follow immediately: prepaying in years $1\text{–}3$ saves massive future interest (while prepaying after year $15$ saves little), and **early defaults hurt worst** because almost $100\%$ of the original principal is still on the line.

## The Three Building Blocks: PD, LGD, and EAD

- **Probability of Default ($\text{PD}$):** The chance (in $[0, 1]$) that a borrower fails to pay on time within a fixed window—usually **12 months** for regulatory capital. Individual borrowers either default ($1$) or don't ($0$), so banks estimate $\text{PD}$ as the expected default rate for a risk segment or score band. This is the piece that connects straight back to Week 6's AUC-ROC, KS, and imbalance toolkit.
- **Loss Given Default ($\text{LGD}$):** The fraction (in $[0, 1]$) of the remaining balance you *actually* lose after accounting for what you claw back via collateral liquidation, collections, or legal action—the **Recovery Rate ($\text{RR}$)**, net of depreciation, distress-auction discounts, repossession, legal, and agency costs. So $\text{LGD} = 1 - \text{RR}$. **Secured loans** (mortgages, vehicles) have physical **collateral** and low $\text{LGD}$; **unsecured loans** (personal loans, credit cards) rely on a promise to pay and suffer high $\text{LGD}$. That's why a secured loan with $\text{PD} = 6\%$ and $\text{LGD} = 15\%$ ($0.9\%$ expected loss rate) is *safer* per rupee than an unsecured loan with $\text{PD} = 3\%$ and $\text{LGD} = 80\%$ ($2.4\%$).
- **Exposure at Default ($\text{EAD}$):** The unpaid principal balance sitting at risk at the moment of default. For **amortizing term loans**, you can read scheduled remaining principal right off the amortization table. For **revolving credit** (credit cards, credit lines), it's trickier: financially stressed borrowers often max out unused limits right before defaulting (say, jumping from `₹40,000` toward a `₹2,00,000` limit), so banks build separate drawdown/credit-conversion models.

Put the three together and you get the week's anchor formula:

$$
\text{EL} = \text{PD} \times \text{LGD} \times \text{EAD}
$$

*In plain English, **Expected Loss ($\text{EL}$)** is simply: how likely it goes wrong, times how badly it hurts, times how much money is still on the table.* Across an entire **loan book** (portfolio), expected losses simply add up across every loan. Banks use $\text{EL}$ to set aside **provisions** (**loan-loss reserves**) for normal expected losses, feed **Basel** rules (which hold extra **regulatory capital** equity for *unexpected* recessionary surges above $\text{EL}$), and guide **sanctioning** (approval), tenure design, and **risk-based pricing** (charging riskier borrowers higher spreads).

> [!note] Why Model Them Separately Instead of One Loss Regression?
> Each parameter has different real-world drivers and even different training populations: $\text{PD}$ reflects borrower creditworthiness, $\text{LGD}$ reflects collateral depreciation and recovery operations (trained *only* on defaulted loans), and $\text{EAD}$ reflects amortization or credit-line drawdowns. Modularity gives better accuracy *and* clean regulatory auditability.

Two quick intuition checks from the worked examples nail this home: on a `₹10,00,000` loan with $3\%$ $\text{PD}$ and $60\%$ recovery ($\text{LGD} = 40\%$), you lose `₹0` $97\%$ of the time and `₹4,00,000` $3\%$ of the time—an average $\text{EL}$ of **`₹12,000`**. And if a `₹10,00,000` term loan has amortized down to `₹8,00,000` after $1.5$ years ($4\%$ $\text{PD}$, $45\%$ $\text{LGD}$), you **must** plug in `₹8,00,000` as $\text{EAD}$ (`₹14,400` $\text{EL}$)—using the original sanctioned amount would overstate risk at `₹18,000`.

## The Credit Risk Lifecycle: Same Toolkit, Shifting Data

A loan doesn't stay static after you hand over the cash, and neither does the data you can see. That splits credit risk teams—and their models—across three lifecycle stages:

| Lifecycle Stage | When It Happens | Data You Have | Primary Model | Parameter | Key Decisions |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **1. Origination** | At application (pre-disbursement) | KYC, credit bureau (e.g., CIBIL, Experian), income proofs (3 mo salary slips, 3 yrs ITRs, offer letters, salary-account statements), internal relationship records | **Application Scorecard** | $\text{PD}$ | Approve, decline, manual review, interest rate / terms |
| **2. Ongoing Monitoring** | Active loan (post-disbursement) | Application data **plus** actual payment discipline & credit-line utilization | **Behavioural Scorecard** | $\text{PD}$ (updated) | Portfolio monitoring, limit raises, **cross-sell**, early distress alerts |
| **3. Collections & Recovery** | Post-default (**delinquent / NPA**) | Full repayment history, delinquency progression, collateral & recovery outcomes | **Collections & Recovery Models** | $\text{LGD}$ | Prioritize outreach vs. **write-off** or repossession; update future $\text{LGD}$ |

Notice how **behavioural scorecards** outperform application scorecards on active accounts purely because watching how someone actually pays beats guessing at application time. When an active borrower misses an EMI, the clock starts ticking through **Days Past Due (DPD)** buckets:

1. **$0\text{–}30$ DPD:** Even a 1-day insufficient-funds bounce is logged; internal staff call to collect EMI plus late fees.
2. **$30\text{–}60$ DPD:** Often handed to third-party recovery agencies whose commissions climb with delinquency depth (e.g., rising from ~`₹3,000` toward `₹10,000` on a `₹33,000` EMI)—directly eating into recovery and pushing $\text{LGD}$ up.
3. **$60\text{–}90$ DPD:** Higher agency fees, contractual penalties, and continuous bureau reporting damage the borrower's external credit record.
4. **$90+$ DPD (NPA):** Under banking rules, the loan formally becomes a **Non-Performing Asset (NPA)**—the standard retail definition of **default**.

Week 7 zeroes in on **Stage 1: Application Scorecards**. And even though origination, monitoring, and collections sit with separate teams because their *information sets* differ, all three share the exact same modelling engine we're about to build.

---

# 7.2 Feature Engineering and Variable Selection: WOE and IV

Now we hit our first modelling headache. Origination data is a messy soup: skewed rupee incomes, ages, categorical jobs, and missing bureau histories. If you dump raw income straight into a linear logistic regression on **log-odds** (using **good-to-bad odds**, $p_{\text{good}}/p_{\text{bad}}$, where $90\%$ repayment is $9:1$ and $95\%$ doubles to $19:1$), the model assumes jumping from `₹5 lakh` to `₹6 lakh` changes default log-odds by the exact same amount as jumping from `₹95 lakh` to `₹1 crore`. Reality doesn't work like that—risk sensitivity flattens out.

Enter **Weight of Evidence ($\text{WOE}$)**, credit scoring's Swiss Army knife. You slice each continuous feature into bins (or take native categories) and replace every bin with a single number measuring how heavily good borrowers outweigh bad borrowers compared to the portfolio average:

$$
\text{WOE}_j = \ln\left(\frac{\%\text{Good}_j}{\%\text{Bad}_j}\right)
$$

*In plain English, $\text{WOE}_j$ is the **log-odds lift** of bin $j$ compared to the whole portfolio.* Here $\%\text{Good}_j = G_j / G$ is the share of **all good borrowers** in the portfolio who land in bin $j$ (not the bin's own repayment rate!). Because the portfolio baseline odds cancel out neatly, $\text{WOE}_j > 0$ means **safer than average**, $\text{WOE}_j < 0$ means **riskier than average**, and $\text{WOE}_j \approx 0$ means **uninformative**. To avoid dividing by zero or taking $\ln(0)$ on tiny bins, practitioners add small **additive smoothing** (like $+0.5$ to both $G_j$ and $B_j$).

> [!warning] Check the Sign Convention!
> Some textbooks put Bad on top ($\ln(\%\text{Bad}/\%\text{Good})$), flipping every sign. Week 7 puts **Good in the numerator**—so **higher $\text{WOE}$ always means lower risk and a higher credit score**.

Why does banking love $\text{WOE}$ so much? Four reasons: it puts rupees, ages, percentages, and categories on one **unit-free risk scale**; binning absorbs **non-linearities** before logistic regression even runs; ordered bins enforce **monotonicity** that regulators can read at a glance; and linear weights on $\text{WOE}$ translate seamlessly into **additive integer points**. Even better, it handles **missing data** brilliantly: instead of fudging a missing bureau score with the mean or median, you park missing values in their own **Missing bin** and measure their true risk. In lending, missingness is *signal*—a missing bureau score flags a **thin-file** (**new-to-credit**) applicant with zero formal credit history, and missing income can flag informal or self-employed earners.

## Fine Classing vs. Coarse Classing (and Leak-Free Mapping)

Binning happens in two steps strictly on `X_train`:
- **Fine classing:** Slice continuous variables into granular quantile buckets (say, 6 quantiles) to peek at the raw risk shape and initial predictive strength.
- **Coarse classing:** Merge noisy adjacent bins until non-missing ordered bins show **monotonic $\text{WOE}$** (risk consistently goes one way) and every bin holds enough borrowers to be stable—keeping Missing isolated in its own bin.

In the age worked example, applicants aged $18\text{–}25$ hold $10\%$ of goods and $18\%$ of bads ($\text{WOE} \approx -0.588$, riskier), while $51+$ holds $15\%$ of goods and $8\%$ of bads ($\text{WOE} \approx +0.629$, safer). In test and production, you **freeze** those training bin edges and $\text{WOE}$ lookup values—any unseen category simply gets $\text{WOE} = 0$.

## Information Value (IV): Screening Features—and Catching Cheaters

Once features are $\text{WOE}$-encoded, you need a quick yardstick to decide which ones earn a seat in the scorecard. That's **Information Value ($\text{IV}$)**, a symmetric divergence between the good and bad bin distributions:

$$
\text{IV} = \sum_{j=1}^{k} \left(\%\text{Good}_j - \%\text{Bad}_j\right) \times \text{WOE}_j
$$

*In plain English, $\text{IV}$ adds up how far apart goods and bads sit in each bin ($\text{WOE}_j$), weighted by how big that bin's share gap actually is—so tiny outlier bins can't hijack the score.* Because both factors in each term always share the same sign, every bin contributes $\ge 0$. In the monthly-income worked example, binning income into under `₹25,000`, `₹25,000–₹50,000`, and above `₹50,000` gave monotonic $\text{WOE}$s ($-0.693 \to +0.134 \to +0.470$) and total $\text{IV} \approx 0.216$—right in the medium sweet spot, with the lowest bracket doing most of the separating. (Quick underwriting reality check: high earners still default when existing **liabilities** eat their **disposable income**, so lenders pair income with **EMI burden**—e.g., capping total EMIs around $30\%$ of salary—and bureau **credit card utilization**, ideally $<20\text{–}30\%$.)

| $\text{IV}$ Range | Predictive Power | Typical Action |
| :--- | :--- | :--- |
| $< 0.02$ | Useless / Not predictive | Drop |
| $0.02\text{–}0.10$ | Weak | Usually drop unless strong business case |
| $0.10\text{–}0.30$ | Medium | Strong scorecard candidate |
| $0.30\text{–}0.50$ | Strong | Prime scorecard candidate |
| **$> 0.50$** | **Suspiciously high (Red Flag!)** | **Audit immediately for data leakage** |

> [!warning] $\text{IV} > 0.50$ Is Usually a Bug, Not a Victory
> Human repayment at origination is noisy. If a feature suddenly clears $\text{IV} > 0.50$, suspect **data leakage**—like accidentally joining post-disbursement columns ("collections referral" or "current DPD") into an application table. Audit **data lineage** and **point-in-time availability** before celebrating.

Finally, remember $\text{IV}$ is **univariate**—it can't spot two redundant features like loan amount and monthly EMI. Scorecards usually keep **$8\text{–}15$ final predictors** by pairing training $\text{IV}$ with four checks: **correlation screening**, **out-of-sample $\text{IV}$ stability** (on `X_test` using frozen training edges), **monotonicity**, and **business plausibility / non-discrimination** (dropping proxies like `region` even if $\text{IV} \ge 0.02$).

---

# 7.3 Logistic Regression, Points-Based Scorecards, and Model Governance

With clean, monotonic $\text{WOE}$ features in hand, why do banks still reach for humble **logistic regression** instead of fancy deep nets? Three hard-nosed reasons: **inherent interpretability** (simple additive weights), **regulatory precedent** (validators already understand it), and **synergy with $\text{WOE}$** (since binning already absorbed non-linearities on one common log-odds scale).

Under Week 7's **good-outcome convention** (modelling $p_{\text{good}}$ so higher scores mean safer borrowers), the model writes:

$$
\ln\left(\frac{p_{\text{good}}}{1 - p_{\text{good}}}\right) = \alpha + \sum_{i=1}^{n} \beta_i w_i
$$

*In plain English, an applicant's log-odds of repaying equal a baseline intercept plus a weighted sum of their $\text{WOE}$ bin scores.* Because higher $\text{WOE}$ means lower risk, **every healthy predictor should have $\beta_i > 0$**. (If you instead model $p_{\text{bad}}$—the default-outcome convention—every sign flips: $\alpha' = -\alpha$ and $\beta'_i = -\beta_i < 0$.) And since every $w_i$ shares the same dimensionless scale, $|\beta_i|$ directly compares feature strength after controlling for overlap.

Watch out for **multicollinearity**: two correlated $\text{WOE}$ variables can cause **sign reversals** ($\beta_i < 0$ under the good-outcome convention), absurdly *penalizing* safer bins! Always pair correlation screening with **Variance Inflation Factor ($\text{VIF}$)** checks before sign-off.

To validate strictly on held-out test data never touched during binning or fitting, credit teams check three discrimination metrics:
- **AUC-ROC:** Probability a random good borrower outscores a random bad borrower.
- **Gini Coefficient:** $2 \times \text{AUC} - 1$ (rescales AUC from $[0.5, 1]$ to $[0, 1]$—totally distinct from CART Gini impurity or economic inequality).
- **KS Statistic:** $100 \times \max(\text{TPR} - \text{FPR})$, ranging $0\text{–}100$; retail application scorecards typically aim for **$30\text{–}50$**.

## Turning Log-Odds into a 3-Digit Scorecard via PDO

No loan officer wants to read a log-odds of $+2.996$. Banks run an exact, lossless linear rescaling onto an intuitive integer scale (like $300\text{–}900$) anchored by one designer knob: **Points to Double the Odds ($\text{PDO}$)** (commonly $20$ or $40$). Because $\text{PDO}$ enforces **proportional risk invariance**, adding $\text{PDO}$ points doubles good-to-bad odds *anywhere* on the scale ($5:1 \to 10:1$ or $20:1 \to 40:1$) without changing borrower rankings or probabilities.

$$
\text{Score} = \text{Offset} + \text{Factor} \times \ln(\text{Odds})
$$

*In plain English, **Factor** ($\text{PDO}/\ln 2$) stretches log-odds into points, and **Offset** ($\text{Base Score} - \text{Factor}\times\ln(\text{Base Odds})$) pins your chosen reference score to your chosen reference odds.* Splitting $\alpha$ and $\text{Offset}$ evenly across all $n$ predictors gives each bin its exact integer points—so summing an applicant's bin points across the table recovers the exact model score! (Alternatively, some banks keep $\text{Offset} + \text{Factor}\cdot\alpha$ as one standalone constant.) From the worked examples: anchoring $600$ at $10:1$ with $\text{PDO} = 20$ gives $\text{Factor} \approx 28.854$ and $\text{Offset} \approx 533.56$ (so $20:1$ lands on $620$); anchoring $700$ at $20:1$ with $\text{PDO} = 40$ (RoadStar's lab spec) gives $\text{Factor} \approx 57.708$ and $\text{Offset} \approx 527.12$ ($40:1 \to 740$, $10:1 \to 660$).

Once you have that points table, business policy plugs straight in: applicants at or above the **score cut-off** are approved (often tiered with **risk-based pricing**), borderline scores go to **manual underwriting**, and lower scores are declined. Choosing the cut-off is a joint business trade-off between bad rate, approval volume, and spread revenue. Even better, **adverse-action reason codes** fall out for free: for any declined applicant, simply rank variables by the biggest gap between the bin's maximum possible points and the points the applicant earned.

## Post-Launch Monitoring, PSI, and RBI Governance

A great launch doesn't guarantee a stable future—applicant mixes shift as new marketing channels, macros, or thin-file cohorts roll in. To detect drift, banks compute the **Population Stability Index ($\text{PSI}$)** across fixed development score deciles ($B = 10$, floored at $0.0001$ for empty bins). Fun fact: **$\text{PSI}$ uses the exact same symmetric formula as $\text{IV}$**, except instead of comparing *Good vs. Bad*, it compares *Recent vs. Training* score shares ($\text{PSI} = 0$ means identical distributions).

| $\text{PSI}$ Range | What It Means | Governance Action |
| :--- | :--- | :--- |
| $< 0.10$ | Stable population | Routine monitoring |
| $0.10\text{–}0.25$ | Moderate shift | Investigate drivers (channel mix, thin-file share, macro changes) |
| $> 0.25$ | Major shift | Strong signal to consider recalibration or a full rebuild |

> [!warning] High PSI ≠ Proven Model Failure
> Elevated $\text{PSI}$ only proves the *incoming applicant mix* changed—recent loans haven't matured 12 months yet, so you can't declare rank-ordering broken. Treat it as a smoke alarm that triggers root-cause analysis alongside early-delinquency and **vintage** monitoring (tracking loan cohorts originated in the same month/quarter as they season).

Regulation reinforces this discipline. In India, the **Reserve Bank of India (RBI)** moved from **August 2024** draft credit model risk rules, to the **August 2025 FREE-AI framework** (requiring credit AI to be **explainable**, **auditable**, and **fair**), to **June 2026** comprehensive draft model risk governance covering all AI/ML models. That shapes **champion–challenger** testing (pitting an experimental challenger against the live champion scorecard). Before replacing a logistic scorecard with a higher-AUC tree ensemble, banks must clear **five mandatory checkpoints**:
1. **Leakage / overfitting audit** (prove the lift is real out-of-sample gain).
2. **Decision-level reason codes** (e.g., mapping SHAP to reliable per-applicant decline reasons).
3. **Material incremental value** (does the AUC lift justify validation overhead?).
4. **Fairness & disparate impact testing** (no systematic excess denial across protected groups).
5. **Vendor transparency** (full feature/logic disclosure for third-party fintech models).

---

# 7.4 Experiential Learning: Two-Wheeler Loan Scorecard Lab

Theory clicks fastest when you watch every safeguard run in a real workflow. In `Week7_ELC_Starter.ipynb`, **RoadStar Finance**—an **NBFC** (non-bank lender) financing scooters, motorcycles, and premium two-wheelers (rapidly depreciating collateral!)—wants to replace inconsistent manual underwriting (**~8.4%** 12-month default rate on **booked loans**) with an origination application scorecard.

The **Credit Committee** sets four non-negotiable guardrails on the synthetic data (`two_wheeler_loans.csv`: $8{,}500$ historical loans with `default_12m` = $90+$ DPD within 12 months; `recent_applications.csv`: $2{,}000$ unlabelled applicants for drift monitoring):
1. Stratified $70/30$ train/test split (`random_state=42`); all binning, $\text{WOE}$, and $\text{IV}$ strictly on training data.
2. Scaling spec: **Base Score $700$ at $20:1$ odds, $\text{PDO} = 40$**.
3. Approved portfolio bad rate **$\le 5\%$**.
4. Full explainability to declined applicants, auditors, and the Credit Committee.

The lab bakes in three realistic headaches: $8.4\%$ class imbalance, **$\approx 12.7\%$ missing `bureau_score`** (thin-file applicants you must *not* blindly impute!), and weak/unstable/questionable features like `region`. Key domain signals include `down_payment_pct` (lowering **Loan-to-Value, $\text{LTV} = 100\% - \text{down\_payment\_pct}$**), `bureau_score`, `enquiries_6m` (recent credit hunger), `existing_emi_burden_pct`, `employment_type`, and `months_at_address`.

## How the 11-Step Lab Pipeline Fits Together

| Steps | What You Do | Key Takeaway / Checkpoint |
| :--- | :--- | :--- |
| **1–2** | Load data, stratified $70/30$ split, build `woe_iv_table(..., smooth=0.5)` | `enquiries_6m` checkpoint on `[-INF, 0, 1, 2, INF]`: $\text{WOE}(0) = 0.508$, $\text{WOE}(3+) = -0.56$, $\text{IV} = 0.127$ |
| **3–4** | Fine classing ($6$ quantiles) & $\text{IV}$ screening $\to$ monotonic coarse classing (`COARSE`) | Audit $\text{IV} > 0.50$ leakage; flag `region` proxy risk; isolate `'Z) Missing'` to price thin-file borrowers fairly |
| **5–6** | Screen predictors via `apply_woe`, fit `LogisticRegression(C=1e6, max_iter=2000)` on `1 - y_train` | Combine train $\text{IV}$, test stability, monotonicity, corr, fairness; verify all $\beta_i > 0$ & check train/test AUC, Gini, KS ($30\text{–}50$) |
| **7** | Scale via $\text{PDO}=40$, build points table, pick lowest cut-off with bad rate $\le 5\%$ | Verify exact additive sum = scaled log-odds; check monotonic bad-rate bands, finite test-bad uncertainty & thin-file policy |
| **8–10** *(Stretch)* | Reason codes (`reasons(row, k=2)`), 10-decile $\text{PSI}$ on `recent_applications.csv`, `HistGradientBoostingClassifier` challenger | Operationalize adverse-action explanations, diagnose drift drivers (e.g., thin-file share), apply 5 governance gates |
| **11** | $150\text{–}250$ word Credit Committee memo & reflection | Report unseen metrics, cut-off, thin-file policy & limitations—especially **selection bias / reject inference** |

> [!summary] One Big Honest Limitation: Reject Inference
> Development data only contains historically *approved* **booked loans**—you never observe whether historically *declined* "through-the-door" applicants would have repaid or defaulted. That **selection bias** (addressed via **reject inference**) belongs in every thoughtful Credit Committee memo alongside finite-sample variance and population drift.

With explainable, long-horizon underwriting locked down, the next stop (**Week 8**) jumps to banking's adversarial, millisecond-latency arena: **real-time payment fraud detection**.

---

# Exam Cheat Sheet: Key Points to Write

## Key Terms & Plain-English Meanings

| Term | Plain-English Meaning |
| :--- | :--- |
| **Financial Intermediation / Interest Spread** | Gathering funds at a cost of funds and lending higher; spread is the percentage-point revenue gap. |
| **Default / NPA ($90+$ DPD)** | Contractual failure to pay principal/interest on time; $90+$ Days Past Due classifies a retail loan as a Non-Performing Asset. |
| **$\text{PD}$ / $\text{LGD}$ / $\text{EAD}$ / $\text{EL}$** | Default probability; fraction lost given default ($1 - \text{RR}$); balance at risk at default; $\text{EL} = \text{PD}\times\text{LGD}\times\text{EAD}$. |
| **Provisions vs. Regulatory Capital** | Loan-loss reserves cover *expected* losses ($\text{EL}$); Basel equity capital covers *unexpected* recessionary surges. |
| **Application vs. Behavioural Scorecard** | Pre-disbursement ($\text{PD}$ from KYC/bureau/application) vs. active-loan ($\text{PD}$ updated with actual repayments & utilization). |
| **$\text{WOE}$ (Weight of Evidence)** | $\ln(\%\text{Good}/\%\text{Bad})$—a bin's log-odds lift vs. portfolio baseline; higher = safer (Good in numerator). |
| **Thin-File Applicant** | New-to-credit borrower with missing bureau score; parked in a dedicated Missing bin, not imputed. |
| **Fine vs. Coarse Classing** | Granular quantile binning to inspect shapes, followed by merging into stable, monotonic bins. |
| **$\text{IV}$ (Information Value)** | Univariate measure of a feature's good-vs-bad separation power; $>0.50$ flags suspected data leakage. |
| **Gini & KS Statistic** | $\text{Gini} = 2\text{AUC}-1$ (ranking power, not CART impurity); $\text{KS} = 100\max(\text{TPR}-\text{FPR})$ (target $30\text{–}50$). |
| **$\text{PDO}$ (Points to Double the Odds)** | Score points needed to double good-to-bad odds anywhere on the scale (proportional risk invariance). |
| **Adverse-Action Reason Codes** | Concrete decline reasons derived from largest variable point shortfalls below each bin's max points. |
| **$\text{PSI}$ & Vintage Monitoring** | Score-distribution drift between recent and training deciles (same formula as $\text{IV}$); vintage tracks cohorts as they season. |
| **FREE-AI (RBI, Aug 2025)** | Regulatory framework requiring credit AI to be **explainable**, **auditable**, and **fair** (non-discriminatory). |
| **Champion–Challenger / Reject Inference** | Benchmarking a new model against the live scorecard; accounting for missing counterfactuals on historically declined loans. |

## If Asked in the Exam

1. **"Why decompose credit risk into PD, LGD, and EAD instead of predicting rupee loss directly?"**
   Hit asymmetric error costs (>33 performing loans wiped out by 1 total default), distinct causal drivers and training samples ($\text{LGD}$ uses only defaulted loans; $\text{EAD}$ separates amortizing vs. revolving drawdowns), secured vs. unsecured contrast (high-$\text{PD}$ secured can beat low-$\text{PD}$ unsecured), plus accuracy, provisioning/Basel use, and regulatory auditability.
2. **"Compare credit models across the loan lifecycle."**
   Contrast Origination (Application Scorecard, pre-disbursement, $\text{PD}$), Ongoing Monitoring (Behavioural Scorecard, adds repayment & utilization, stronger $\text{PD}$), and Collections & Recovery (DPD buckets $0\text{–}30, 30\text{–}60, 60\text{–}90, 90+$ NPA, agency commissions erode net recovery, $\text{LGD}$ & write-off). Note same core toolkit, shifting data availability.
3. **"Explain WOE, IV, missing data, and how you select scorecard variables."**
   Give the Good-in-numerator $\text{WOE}$ definition, additive smoothing, 4 benefits (unit-free scale, non-linearity, monotonicity, points conversion), thin-file Missing bin vs. mean/median imputation, fine vs. coarse classing, $\text{IV}$ bands ($>0.50$ leakage audit + lineage/point-in-time check), and the 4 multivariate/governance additions (correlation, test-set $\text{IV}$ stability, monotonicity, business plausibility/fairness).
4. **"How do you turn logistic regression into an integer scorecard and govern it after launch?"**
   Explain good-outcome convention ($\beta_i > 0$), multicollinearity/$\text{VIF}$ sign-flip check, AUC/Gini/KS ($30\text{–}50$), $\text{PDO}$ scaling ($\text{Factor}, \text{Offset}$, additive bin points, proportional risk invariance), cut-off/risk-based pricing/manual review/reason codes, then $\text{PSI}$ bands + vintage monitoring + RBI timeline.
5. **"Should a bank replace a logistic regression scorecard with gradient boosting (higher AUC)?"**
   Acknowledge the accuracy-vs-interpretability trade-off, reference RBI FREE-AI (Aug 2025) and champion–challenger testing, and list all **5 mandatory governance checkpoints** (leakage audit, decision-level reason codes like SHAP, material incremental value, fairness/disparate impact testing, vendor transparency).

## Common Traps to Avoid

- **Confusing $\%\text{Good}_j$ with bin repayment rate:** $\%\text{Good}_j$ is $G_j / G$ (share of *all* good borrowers in bin $j$), **not** $G_j / (G_j + B_j)$! Also double-check the **sign convention** (Good on top = higher $\text{WOE}$ is safer).
- **Treating $\text{IV} > 0.50$ as a great feature:** In retail origination data, it's a red flag for **data leakage**—audit lineage and point-in-time availability first.
- **Imputing missing `bureau_score` or using original loan principal for $\text{EAD}$:** Mean/median imputation misprices thin-file borrowers; using sanctioned principal instead of remaining amortized balance overstates $\text{EL}$.
- **Claiming high $\text{PSI}$ proves the model is broken:** $\text{PSI}$ only proves incoming applicant *distribution shifted* (recent loans haven't matured 12 months yet). Also don't confuse scorecard **Gini** ($2\text{AUC}-1$) with CART Gini impurity or economic inequality, or ignore **reject inference / selection bias** in booked-loan data.
