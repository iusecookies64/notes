Applying the imbalanced supervised classification toolkit from Week 6, Week 7 develops banking's core underwriting vertical: **credit risk modelling**. Unlike unstructured black-box classification, regulated lending decomposes credit losses into three modular risk parameters—Probability of Default ($\text{PD}$), Loss Given Default ($\text{LGD}$), and Exposure at Default ($\text{EAD}$)—before transforming non-linear applicant data via Weight of Evidence ($\text{WOE}$) and Information Value ($\text{IV}$) into auditable, integer-points **credit scorecards** governed by stability monitoring and regulatory oversight.

# 7.1 Credit Risk Fundamentals and the Credit Risk Lifecycle

## The Core Economics of Credit Risk

Banking operates on **financial intermediation**: pooling capital from depositors and bond investors at a **cost of funds** and lending that capital to borrowers at a higher rate, earning gross revenue from the **interest spread** (not statistical dispersion, but the percentage-point gap between lending yield and funding cost). Disbursing funds creates **credit risk**: the risk that a borrower fails to repay scheduled principal or interest on time (**default**, a contractual failure event distinct from a software fallback parameter).

Retail lending exhibits extreme **asymmetric error costs**:
- Suppose a bank raises funds at $6\%$ per annum, lends $₹1{,}00{,}000$ at $10\%$ ($4\%$ gross spread), and incurs $1\%$ in operating and underwriting overhead—yielding a **$3\%$ net margin** ($₹3{,}000$/year on a performing loan).
- A single total default forfeits the full $₹1{,}00{,}000$ **principal** (original borrowed sum), erasing the annual net profit of more than **$33$ performing loans** (or $\sim 16$–$17$ loans under $50\%$ recovery).

Standard consumer loans (mortgages, auto, personal) accrue **compound interest** over a contractual **tenure** (lifetime), whereas **simple interest** is restricted to exceptions such as concessional bank-employee loans (e.g., SBI staff loans). Under a standard **amortizing loan**, the borrower pays a constant monthly **Equated Monthly Installment (EMI)** that amortizes principal to zero by maturity. Because monthly interest is charged on the *remaining unpaid principal* and only the residual EMI reduces principal, early payments are heavily interest-weighted: on a $20$-year $₹50{,}00{,}000$ mortgage at $8\%$ annual interest, month-1 interest is $\frac{0.08}{12} \times ₹50{,}00{,}000 \approx ₹33{,}333$ out of an EMI of $\approx ₹41{,}822$, retiring under $₹8{,}500$ of principal. Consequently:
1. Prepaying early (years $1$–$3$) eliminates substantial future interest, whereas prepaying late (after year $15$) saves little.
2. Early defaults occur when nearly $100\%$ of original principal remains outstanding and exposed to loss.

Because default likelihood, recovery severity, and remaining balance vary independently across borrowers, collateral, and tenure, banks replace a single binary classifier with three modular quantitative questions: (1) how likely is default ($\text{PD}$), (2) what fraction of balance is lost if default occurs ($\text{LGD}$), and (3) what balance is at risk at default ($\text{EAD}$)?

## The Three Credit Risk Parameters: PD, LGD, and EAD

### Probability of Default (PD)

> [!abstract] Definition: Probability of Default ($\text{PD}$)
> **Probability of Default ($\text{PD}$)** is the likelihood in $[0, 1]$ that a borrower fails to meet contractual debt obligations within a specified horizon (commonly $12$ months for regulatory capital), estimated empirically as the expected default rate for a homogeneous risk segment or credit-score band.

Because an individual borrower yields only a binary realization ($0$ or $1$), $\text{PD}$ estimation maps directly onto the binary classification, AUC-ROC, KS, and imbalance-handling toolkit of Week 6.

### Loss Given Default (LGD)

Default rarely results in $100\%$ loss because lenders recover funds by seizing and selling pledged assets (**liquidating collateral**), running collections campaigns, or pursuing legal action.

> [!abstract] Definition: Loss Given Default ($\text{LGD}$)
> **Loss Given Default ($\text{LGD}$)** is the fraction in $[0, 1]$ of outstanding exposure lost upon default, complementary to the **Recovery Rate ($\text{RR}$)** (net of depreciation, distress-auction discounts, repossession, legal, and agency costs):
> $$
> \text{LGD} = 1 - \text{RR}
> $$

For example, $\text{RR} = 0.60 \implies \text{LGD} = 0.40$ ($40\%$). Collateral structure drives $\text{LGD}$ dispersion:
- **Secured lending** (mortgages, vehicle loans): Backed by physical **collateral** eligible for repossession, yielding lower $\text{LGD}$.
- **Unsecured lending** (personal loans, credit cards): Backed solely by a promise to pay, relying on collections or litigation and yielding high $\text{LGD}$.

Consequently, a secured loan with $\text{PD} = 6\%$ and $\text{LGD} = 15\%$ ($0.9\%$ expected loss rate) carries lower expected loss per rupee than an unsecured loan with $\text{PD} = 3\%$ and $\text{LGD} = 80\%$ ($2.4\%$ expected loss rate).

### Exposure at Default (EAD)

> [!abstract] Definition: Exposure at Default ($\text{EAD}$)
> **Exposure at Default ($\text{EAD}$)** is the total monetary balance outstanding—and therefore at risk of loss—at the moment of default (where *exposure* denotes unpaid principal balance at risk).

Estimation complexity depends on product mechanics:
- **Amortizing Term Loans:** Scheduled remaining principal at any future month is largely deterministic from the amortization table.
- **Revolving Credit Facilities:** On credit cards or credit lines, distressed borrowers frequently draw down unused limits prior to default (e.g., jumping from a $₹40{,}000$ current balance toward a $₹2{,}00{,}000$ limit via cash advances or urgent spending), requiring dedicated utilization/credit-conversion models separate from $\text{PD}$ and $\text{LGD}$.

## The Expected Loss Equation and Modular Modelling

> [!theorem] The Expected Loss Equation
> For a single credit facility, **Expected Loss ($\text{EL}$)** is the probability-weighted average monetary loss over the target horizon:
> $$
> \text{EL} = \text{PD} \times \text{LGD} \times \text{EAD}
> $$
> Across a portfolio (**loan book**, the bank's active loans on its balance sheet) of $N$ facilities, total expected loss is additive:
> $$
> \text{EL}_{\text{portfolio}} = \sum_{i=1}^{N} \text{PD}_i \times \text{LGD}_i \times \text{EAD}_i
> $$

Dimensionally, dimensionless $\text{PD}$ and $\text{LGD}$ multiply currency-denominated $\text{EAD}$ to yield expected loss in currency units. Portfolio $\text{EL}$ governs balance-sheet **provisions** (**loan-loss reserves** absorbing normal expected losses), feeds **Basel** regulatory frameworks (which require **regulatory capital** equity buffers for *unexpected* recessionary loss surges beyond $\text{EL}$), and drives individual **sanctioning** (formal loan approval), tenure structuring, and **risk-based pricing** (charging riskier borrowers higher interest spreads).

Banks model $\text{PD}$, $\text{LGD}$, and $\text{EAD}$ modularly rather than fitting a single monolithic regression to realized rupee loss because each component responds to distinct causal drivers and training samples: $\text{PD}$ reflects borrower creditworthiness; $\text{LGD}$ reflects collateral depreciation and recovery operations (trained strictly on defaulted loans); and $\text{EAD}$ reflects amortization vs. credit-line drawdown behavior. Modularity yields superior empirical accuracy and regulatory auditability.

> [!example] Example: Single-Loan Expected Loss Calculation
> A bank holds a partially secured loan with a current outstanding exposure of $₹10{,}00{,}000$ ($10\text{ lakh}$ rupees). Based on the borrower's risk profile, the bank estimates a $12$-month $\text{PD}$ of $3\%$. Based on historical recovery experience on similar collateral, the bank expects to recover $60\%$ of the exposure if default occurs. Compute the loan's $\text{LGD}$ and Expected Loss ($\text{EL}$).

**Solution:**
Given $\text{RR} = 0.60$, $\text{PD} = 0.03$, and $\text{EAD} = ₹10{,}00{,}000$:

$$
\text{LGD} = 1 - \text{RR} = 1 - 0.60 = 0.40 \quad (40\%)
$$

$$
\begin{aligned}
\text{EL} &= \text{PD} \times \text{LGD} \times \text{EAD} \\
          &= 0.03 \times 0.40 \times ₹10{,}00{,}000 \\
          &= ₹12{,}000
\end{aligned}
$$

Economically, the bank loses $₹0$ with $97\%$ probability and $₹4{,}00{,}000$ ($40\%$ of $₹10\text{ lakh}$) with $3\%$ probability; averaged across homogeneous exposures, expected $12$-month loss is $₹12{,}000$ per loan for reserve provisioning. $\blacksquare$

> [!example] Example: Expected Loss on a Partially Amortized Term Loan
> Suppose a bank sanctions a $₹10{,}00{,}000$ term loan to a borrower with an estimated $\text{PD}$ of $4\%$ and an estimated $\text{LGD}$ of $45\%$. After paying EMIs regularly for roughly $1.5$ years, the borrower begins to default when the remaining outstanding principal is $₹8{,}00{,}000$. Compute the Expected Loss based on this exposure at default.

**Solution:**
Amortization over $1.5$ years reduced unpaid principal at risk to $\text{EAD} = ₹8{,}00{,}000$ (rather than the initial $₹10{,}00{,}000$ sanction). With $\text{PD} = 0.04$ and $\text{LGD} = 0.45$:

$$
\begin{aligned}
\text{EL} &= \text{PD} \times \text{LGD} \times \text{EAD} \\
          &= 0.04 \times 0.45 \times ₹8{,}00{,}000 \\
          &= ₹14{,}400
\end{aligned}
$$

Using the original $₹10\text{ lakh}$ principal would overstate $\text{EL}$ at $₹18{,}000$ by ignoring retired principal. $\blacksquare$

## The Credit Risk Lifecycle

Data availability evolves across three lifecycle stages, requiring distinct model families:
1. **Origination:** Pre-disbursement **underwriting** using **KYC (Know Your Customer)** identity checks, external **credit bureau** reports (e.g., CIBIL, Experian tracking cross-bank obligations and enquiries), application/income proofs (in Indian retail lending: $3$ months of salary slips, $3$ years of ITRs, offer letters, salary-account statements), and internal relationship records. No account-specific repayment history exists yet.
2. **Ongoing Monitoring:** Post-**disbursement** tracking combining static application data with observed payment discipline and utilization to manage portfolio risk, **cross-sell** products, or raise credit limits.
3. **Collections & Recovery:** Managing **delinquent** (overdue) accounts through **Non-Performing Asset (NPA)** status, legal recovery, or **write-off** (removing an uncollectible loan from performing assets as a realized loss).

| Lifecycle Stage | Point in Time | Data Available | Primary Model Type | Key Risk Parameter | Core Business Decisions |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **1. Origination** | At loan application (pre-disbursement) | Credit bureau history, application form & income/KYC documents, internal relationship history (for existing customers) | **Application Scorecard** | $\text{PD}$ | Approve, decline, route to manual underwriting, set interest rate / loan terms |
| **2. Ongoing Monitoring** | Active loan post-disbursement | Application data **plus** observed account repayment patterns, credit-line utilization, on-time vs. missed payments | **Behavioural Scorecard** | $\text{PD}$ (updated) | Portfolio monitoring, credit limit increases / cross-sell, early financial distress detection |
| **3. Collections & Recovery** | Post-default (delinquent / NPA accounts) | Full historical repayment, delinquency progression, collateral & recovery outcomes | **Collections & Recovery Models** | $\text{LGD}$ | Prioritize recovery outreach vs. write-off or legal action; refine future $\text{LGD}$ estimates |

### Stage 1: Origination and Application Scorecards

An **application scorecard** estimates $\text{PD}$ strictly from application-time information prior to disbursement and is the primary focus of Week 7.

### Stage 2: Ongoing Monitoring and Behavioural Scorecards

A **behavioural scorecard** augments application attributes with observed monthly repayment behavior and credit-line utilization. Because realized payment discipline strongly signals financial health, behavioural scorecards outperform application scorecards on active accounts for early distress alerts and limit increases.

### Stage 3: Collections, Recovery, and Delinquency Buckets

Overdue retail accounts progress through structured **Days Past Due (DPD)** buckets measuring elapsed days past an unpaid EMI due date:
1. **$0\text{–}30$ DPD:** Missed due-date realizations (even $1$-day insufficient-funds bounces) are logged behaviorally; internal staff contact the borrower to collect EMI plus late fees.
2. **$30\text{–}60$ DPD:** Accounts typically route to third-party recovery agencies whose commissions escalate with delinquency depth (e.g., $\sim ₹3{,}000$ early rising toward $₹10{,}000$ on a $₹33{,}000$ EMI), directly eroding net recovery and increasing $\text{LGD}$.
3. **$60\text{–}90$ DPD:** Higher agency commissions and contractual penalties apply while continuous bureau reporting (CIBIL, Experian) degrades the borrower's external credit record.
4. **$90+$ DPD (Non-Performing Asset):** Under banking regulations, $90+$ DPD formally classifies the loan as a **Non-Performing Asset (NPA)**—the standard retail definition of **default** (used for `default_12m` in Section 7.4).

Collections models triage accounts between targeted outreach, **write-off**, or collateral repossession, while realized net recoveries recalibrate future $\text{LGD}$ estimates.

### Why Models Change Across the Lifecycle

> [!note] Data Availability Drives Organizational Structure
> Transitions from application scorecards (application data) to behavioural scorecards (plus observed repayment) to collections models (realized default and recovery) reflect shifting information sets, mirroring separate specialized modelling teams in banks. The underlying $\text{WOE}$, $\text{IV}$, and logistic regression toolkit remains identical across stages.

Because origination features—skewed rupee incomes, debt ratios, categories, and missing bureau histories—rarely relate linearly to default log-odds, Section 7.2 introduces **Weight of Evidence ($\text{WOE}$)** and **Information Value ($\text{IV}$)**.

---

# 7.2 Feature Engineering and Variable Selection: WOE and IV

## Weight of Evidence (WOE)

In credit risk, outcomes are routinely parameterized as **good-to-bad odds**, $\text{Odds} = p_{\text{good}} / p_{\text{bad}} = p_{\text{good}} / (1 - p_{\text{good}})$ (e.g., $90\%$ repayment equals $9:1$ odds; $95\%$ doubles odds to $19:1$), and **log-odds (logit)** $\ln(\text{Odds})$. Feeding raw continuous features such as annual income directly into linear log-odds forces equal marginal impact per rupee across $₹5\text{ lakh} \to ₹6\text{ lakh}$ and $₹95\text{ lakh} \to ₹1\text{ crore}$, contradicting diminishing marginal risk sensitivity. **Weight of Evidence ($\text{WOE}$)** resolves this non-linearity while placing numeric, categorical, and missing values onto a unified risk scale.

> [!abstract] Definition: Weight of Evidence ($\text{WOE}$)
> For a categorical variable or binned continuous variable partitioned into bins $j = 1, \dots, k$, let $G_j$ and $B_j$ be the counts of **good** (non-default) and **bad** (default) borrowers in bin $j$, and $G = \sum_{j=1}^k G_j$, $B = \sum_{j=1}^k B_j$ be training totals. Defining portfolio distribution shares
> $$
> \%\text{Good}_j = \frac{G_j}{G}, \qquad \%\text{Bad}_j = \frac{B_j}{B},
> $$
> the **Weight of Evidence** of bin $j$ is:
> $$
> \text{WOE}_j = \ln\left(\frac{\%\text{Good}_j}{\%\text{Bad}_j}\right)
> $$

Note that $\%\text{Good}_j$ is the share of *all* good borrowers landing in bin $j$ (not the bin-level repayment rate $G_j / (G_j + B_j)$). Rearranging shows that $\text{WOE}_j$ equals the **log-odds lift** of bin $j$ relative to the portfolio baseline:

$$
\frac{\%\text{Good}_j}{\%\text{Bad}_j} = \frac{G_j / G}{B_j / B} = \frac{G_j / B_j}{G / B} = \frac{\text{Bin } j \text{ Good-to-Bad Odds}}{\text{Portfolio Baseline Good-to-Bad Odds}}
$$

Hence:
- **$\text{WOE}_j > 0$ (Lower Risk):** Bin $j$ concentrates a larger share of good borrowers than bad borrowers ($\%\text{Good}_j > \%\text{Bad}_j$).
- **$\text{WOE}_j < 0$ (Higher Risk):** Bin $j$ concentrates disproportionately more bad borrowers ($\%\text{Good}_j < \%\text{Bad}_j$).
- **$\text{WOE}_j \approx 0$ (Uninformative):** Bin $j$ matches portfolio-average odds.

> [!warning] Watch the Good/Bad Sign Convention in WOE
> Some references define $\text{WOE}_j = \ln(\%\text{Bad}_j / \%\text{Good}_j)$, inverting all signs. Throughout Week 7, **Good is in the numerator** ($\ln(\%\text{Good}_j / \%\text{Bad}_j)$), so **higher $\text{WOE}$ always indicates lower default risk and higher credit scores**.

> [!note] Practical Smoothing for Empty Bins
> To prevent division by zero or $\ln(0)$ when a bin has zero good or bad counts in finite training samples, apply additive smoothing (e.g., adding $0.5$ to both $G_j$ and $B_j$ in every bin) prior to computing $\%\text{Good}_j$ and $\%\text{Bad}_j$.

### Why Credit Scoring Relies Heavily on WOE

1. **Common, Unit-Free Risk Scale:** Maps rupees, ages, percentages, and categories onto one dimensionless log-odds-lift scale.
2. **Captures Non-Linearities Upfront:** Binning absorbs non-linear risk curves before fitting linear logistic regression.
3. **Monotonicity and Interpretability:** Ordered coarse bins enforce transparent monotonic relationships auditable by regulators and risk committees.
4. **Seamless Scorecard Conversion:** Log-odds scaling translates $\text{WOE}_j$ linearly into additive integer points.

### Handling Missing Data Naturally via WOE

Rather than distorting risk profiles with mean/median imputation, $\text{WOE}$ isolates missing entries in a dedicated **Missing bin** whose empirical risk is measured directly. In lending, missingness carries genuine economic information: missing income often flags informal/self-employed borrowers, while a missing bureau score identifies **thin-file** (**new-to-credit**) applicants who have never previously held formal credit—distinct from average seasoned borrowers.

### Fine Classing vs. Coarse Classing

Continuous binning proceeds in two stages strictly on `X_train`:
- **Fine Classing:** Split continuous variables into granular quantile buckets (e.g., $6$ quantiles) to inspect empirical risk shapes and initial $\text{IV}$.
- **Coarse Classing:** Merge adjacent noisy fine bins until (1) non-missing ordered bins exhibit **monotonic $\text{WOE}$** and (2) each bin contains sufficient portfolio share for stability, keeping missing values isolated in their own bin.

> [!example] Example: Calculating WOE for Applicant Age
> Suppose a lender bins applicant age into four ranges: $18\text{–}25$, $26\text{–}35$, $36\text{–}50$, and $51+$. In the historical training data:
> - The $18\text{–}25$ bin contains $10\%$ of all good borrowers and $18\%$ of all bad borrowers.
> - The $51+$ bin contains $15\%$ of all good borrowers and $8\%$ of all bad borrowers.
>
> Compute the $\text{WOE}$ for both bins and interpret what the signs indicate about default risk.

**Solution:**
Using $\text{WOE} = \ln(\%\text{Good} / \%\text{Bad})$:
- **$18\text{–}25$ bin:**
  $$
  \text{WOE}_{18\text{–}25} = \ln\left(\frac{0.10}{0.18}\right) = \ln(0.5556) \approx -0.588
  $$
  Negative $\text{WOE}$ indicates elevated default risk relative to the portfolio baseline.
- **$51+$ bin:**
  $$
  \text{WOE}_{51+} = \ln\left(\frac{0.15}{0.08}\right) = \ln(1.875) \approx +0.629
  $$
  Positive $\text{WOE}$ indicates lower-than-average default risk. $\blacksquare$

Once computed strictly on training data, raw feature values are replaced by their training-bin $\text{WOE}$ lookup values; test and production scoring reuse the fixed training bin edges and $\text{WOE}$ map, assigning unseen categories $\text{WOE} = 0$.

## Information Value (IV) and Variable Selection

To screen candidate $\text{WOE}$ variables before modeling, credit risk uses **Information Value ($\text{IV}$)** (a symmetric distributional divergence between good and bad bin distributions).

> [!abstract] Definition: Information Value ($\text{IV}$)
> For a variable partitioned into bins $j = 1, \dots, k$:
> $$
> \text{IV} = \sum_{j=1}^{k} \left(\%\text{Good}_j - \%\text{Bad}_j\right) \times \text{WOE}_j = \sum_{j=1}^{k} \left(\%\text{Good}_j - \%\text{Bad}_j\right) \ln\left(\frac{\%\text{Good}_j}{\%\text{Bad}_j}\right)
> $$

Here $\text{WOE}_j$ captures separation intensity in bin $j$, while $(\%\text{Good}_j - \%\text{Bad}_j)$ weights by bin population gap so tiny outlier bins cannot dominate. Because $(\%\text{Good}_j - \%\text{Bad}_j)$ and $\ln(\%\text{Good}_j / \%\text{Bad}_j)$ always share the same sign, every bin contributes $\ge 0$. Standard empirical benchmarks are:

| Information Value ($\text{IV}$) Range | Predictive Power Classification | Typical Modelling Action |
| :--- | :--- | :--- |
| $\text{IV} < 0.02$ | Useless / Not predictive | Drop from consideration |
| $0.02 \le \text{IV} < 0.10$ | Weak predictive power | Usually dropped unless strong business justification exists |
| $0.10 \le \text{IV} < 0.30$ | Medium predictive power | Strong candidate for inclusion in the scorecard |
| $0.30 \le \text{IV} \le 0.50$ | Strong predictive power | Prime candidate for inclusion in the scorecard |
| $\text{IV} > 0.50$ | Suspiciously high (Warning Sign) | **Investigate immediately for data leakage** before trusting |

### Data Leakage and Suspiciously High IV

> [!warning] Why $\text{IV} > 0.50$ Is a Red Flag, Not a Victory
> Because human repayment behavior is noisy at origination, $\text{IV} > 0.50$ frequently indicates **data leakage**—e.g., joining post-disbursement fields such as "collections referral" or "current DPD" into an origination dataset. Any feature with $\text{IV} > 0.50$ requires immediate audit of **data lineage** (system origin) and **point-in-time availability** prior to approval.

> [!example] Example: Hand-Calculated WOE and IV for Monthly Income
> A lender's historical portfolio contains $1{,}000$ good borrowers and $100$ bad borrowers. Applicant monthly income is partitioned into three coarse bins with the following counts:
> - **Under $₹25{,}000$:** $200$ good borrowers, $40$ bad borrowers
> - **$₹25{,}000\text{–}₹50{,}000$:** $400$ good borrowers, $35$ bad borrowers
> - **Above $₹50{,}000$:** $400$ good borrowers, $25$ bad borrowers
>
> Compute $\%\text{Good}$, $\%\text{Bad}$, $\text{WOE}$, and the $\text{IV}$ contribution for each bin, calculate the total $\text{IV}$ of the income variable, and evaluate both its monotonicity and its predictive tier.

**Solution:**
Dividing bin counts by $G = 1{,}000$ and $B = 100$:

1. **Under $₹25{,}000$:**
   $$
   \begin{aligned}
   \%\text{Good}_1 &= \frac{200}{1{,}000} = 0.20, \qquad \%\text{Bad}_1 = \frac{40}{100} = 0.40 \\
   \text{WOE}_1 &= \ln\left(\frac{0.20}{0.40}\right) = \ln(0.50) \approx -0.693 \\
   \text{IV}_1 &= (0.20 - 0.40) \times (-0.69315) \approx 0.139
   \end{aligned}
   $$
2. **$₹25{,}000\text{–}₹50{,}000$:**
   $$
   \begin{aligned}
   \%\text{Good}_2 &= \frac{400}{1{,}000} = 0.40, \qquad \%\text{Bad}_2 = \frac{35}{100} = 0.35 \\
   \text{WOE}_2 &= \ln\left(\frac{0.40}{0.35}\right) = \ln(1.1429) \approx +0.134 \\
   \text{IV}_2 &= (0.40 - 0.35) \times 0.13353 \approx 0.007
   \end{aligned}
   $$
3. **Above $₹50{,}000$:**
   $$
   \begin{aligned}
   \%\text{Good}_3 &= \frac{400}{1{,}000} = 0.40, \qquad \%\text{Bad}_3 = \frac{25}{100} = 0.25 \\
   \text{WOE}_3 &= \ln\left(\frac{0.40}{0.25}\right) = \ln(1.60) \approx +0.470 \\
   \text{IV}_3 &= (0.40 - 0.25) \times 0.47000 \approx 0.071
   \end{aligned}
   $$

| Income Bin | Good ($G_j$) | Bad ($B_j$) | $\%\text{Good}_j$ | $\%\text{Bad}_j$ | $\text{WOE}_j$ | $\text{IV}_j$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| Under $₹25{,}000$ | $200$ | $40$ | $20\%$ | $40\%$ | $-0.693$ | $0.1386$ |
| $₹25{,}000\text{–}₹50{,}000$ | $400$ | $35$ | $40\%$ | $35\%$ | $+0.134$ | $0.0067$ |
| Above $₹50{,}000$ | $400$ | $25$ | $40\%$ | $25\%$ | $+0.470$ | $0.0705$ |
| **Total** | **$1{,}000$** | **$100$** | **$100\%$** | **$100\%$** | — | **$0.2158 \approx 0.216$** |

Total $\text{IV} \approx 0.216$ places monthly income in the **medium predictive power** band ($0.10\text{–}0.30$). $\text{WOE}$ rises strictly monotonically ($-0.693 \to +0.134 \to +0.470$), confirming lower default risk at higher incomes, with the lowest bracket driving most separation ($0.1386$). $\blacksquare$

> [!note] Why High-Income Borrowers Still Default (Underwriting Nuance)
> High earners still default when existing **liabilities** (binding financial obligations such as active EMIs and card balances) erode **disposable income**. Lenders therefore pair gross income with **income-to-liability ratios (EMI burden)** (e.g., capping total EMIs around $30\%$ of a $₹1{,}00{,}000$ salary) and cross-bank bureau **credit card utilization** (outstanding balance / sanctioned limit, ideally $<20\text{–}30\%$ rather than $₹8\text{ lakh}$ on a $₹10\text{ lakh}$ limit).

### Practical Variable Selection and Limitations of IV

Scorecards typically narrow candidates down to **$8$–$15$ final predictors**. Because $\text{IV}$ is purely **univariate** and ignores redundancy (e.g., loan amount vs. monthly EMI), selection pairs training $\text{IV}$ with four multivariate and governance checks:
1. **Correlation Screening:** Pruning collinear $\text{WOE}$ pairs.
2. **Out-of-Sample $\text{IV}$ Stability:** Recomputing $\text{IV}$ on `X_test` using training edges to verify stability.
3. **Monotonicity:** Confirming economically coherent $\text{WOE}$ ordering across non-missing bins.
4. **Business Plausibility and Non-Discrimination:** Screening out non-causal or proxy-risk attributes (e.g., `region` even if $\text{IV} \ge 0.02$).

Section 7.3 combines these selected $\text{WOE}$ predictors via logistic regression, scales log-odds into integer points, and establishes post-launch governance.

---

# 7.3 Logistic Regression, Points-Based Scorecards, and Model Governance

## Logistic Regression for Credit Scoring

Logistic regression remains the industry standard for production application scorecards due to (1) **inherent interpretability** (direct additive feature weights), (2) **regulatory precedent** smoothing validation, and (3) **synergy with $\text{WOE}$** (since binning captures non-linearities upfront on a common log-odds scale).

### Mathematical Formulation and Sign Conventions

> [!abstract] Definition: Logistic Regression on WOE-Transformed Features
> Let $w_i = \text{WOE}_{i, j(i)}$ be the $\text{WOE}$ of an applicant's bin for predictor $i \in \{1, \dots, n\}$.
> - **Good-Outcome (Scorecard) Convention:** Modelling $p_{\text{good}} = P(\text{Good} \mid \mathbf{w})$ so higher scores signify safer borrowers:
> $$
> \ln\left(\frac{p_{\text{good}}}{1 - p_{\text{good}}}\right) = \ln\left(\text{Odds}_{\text{good:bad}}\right) = \alpha + \sum_{i=1}^{n} \beta_i w_i
> $$
> Under positive-is-safer $\text{WOE}$, every valid predictor carries a **positive coefficient** ($\beta_i > 0$).
> - **Default-Outcome Convention:** Modelling $p_{\text{bad}} = P(\text{Default} \mid \mathbf{w})$:
> $$
> \ln\left(\frac{p_{\text{bad}}}{1 - p_{\text{bad}}}\right) = \alpha' + \sum_{i=1}^{n} \beta'_i w_i
> $$
> Because $\ln(p_{\text{bad}}/p_{\text{good}}) = -\ln(p_{\text{good}}/p_{\text{bad}})$, $\alpha' = -\alpha$ and $\beta'_i = -\beta_i < 0$.

Because every $w_i$ sits on the same dimensionless log-odds-lift scale, $|\beta_i|$ directly quantifies multivariate weight adjusted for inter-feature overlap.

### Multicollinearity and VIF Diagnostics

> [!warning] Multicollinearity and Sign Reversals
> **Multicollinearity** among $\text{WOE}$ predictors can destabilize estimates and trigger **sign reversals** (yielding $\beta_i < 0$ under the good-outcome convention, paradoxically penalizing safer $\text{WOE}$ bins). Credit teams pair correlation screening with the **Variance Inflation Factor ($\text{VIF}$)** diagnostic prior to sign-off.

### Model Validation and Performance Metrics

Evaluating strictly on held-out test data never touched during binning or fitting, credit scorecards track:
- **AUC-ROC:** Probability a random good borrower outscores a random bad borrower.
- **Gini Coefficient:** $\text{Gini} = 2 \times \text{AUC} - 1 \in [0, 1]$ (rescaling $\text{AUC} \in [0.5, 1]$; distinct from CART Gini impurity and economic inequality).
- **KS Statistic:** $100 \times \max(\text{TPR} - \text{FPR}) \in [0, 100]$, typically targeting **$30\text{–}50$** on retail application scorecards.

## Converting Logistic Regression into a Points-Based Scorecard

An exact linear transformation maps log-odds onto a consumer-facing three-digit integer score scale (e.g., $300$–$900$) using one design parameter: **Points to Double the Odds ($\text{PDO}$)**.

### Points to Double the Odds (PDO)

> [!abstract] Definition: Points to Double the Odds ($\text{PDO}$)
> **Points to Double the Odds ($\text{PDO}$)** is a designer-chosen constant (commonly $20$ or $40$) specifying the exact score increment required to double good-to-bad odds ($\text{Odds} = p_{\text{good}} / p_{\text{bad}}$).

$\text{PDO}$ enforces **proportional risk invariance**: adding $\text{PDO}$ points doubles odds anywhere on the scale (e.g., $5:1 \to 10:1$ or $20:1 \to 40:1$) without altering borrower rank ordering or probabilities.

### Scaling Formula: Factor, Offset, and Bin Points

> [!theorem] Scorecard Scaling and Points Allocation Equations
> Given $\text{PDO}$ and a reference anchor $(\text{Base Score}, \text{Base Odds})$, the scaled score is:
> $$
> \text{Score} = \text{Offset} + \text{Factor} \times \ln(\text{Odds})
> $$
> where **Factor** (slope converting log-odds to points) and **Offset** (intercept shift anchoring the base odds) are:
> $$
> \text{Factor} = \frac{\text{PDO}}{\ln 2}, \qquad \text{Offset} = \text{Base Score} - \text{Factor} \times \ln(\text{Base Odds})
> $$
> Distributing the regression intercept $\alpha$ and $\text{Offset}$ evenly across $n$ predictors yields per-bin points:
> $$
> \text{Points}_{ij} = \left(\beta_i \cdot \text{WOE}_{ij} + \frac{\alpha}{n}\right) \times \text{Factor} + \frac{\text{Offset}}{n}
> $$

Doubling the odds adds exactly $\text{PDO}$ points:

$$
\begin{aligned}
\text{Score}(2 \cdot \text{Odds}) - \text{Score}(\text{Odds}) &= \left[\text{Offset} + \text{Factor} \cdot \ln(2 \cdot \text{Odds})\right] - \left[\text{Offset} + \text{Factor} \cdot \ln(\text{Odds})\right] \\
&= \text{Factor} \cdot \ln 2 = \frac{\text{PDO}}{\ln 2} \cdot \ln 2 = \text{PDO}
\end{aligned}
$$

Summing $\text{Points}_{ij}$ across all $n$ variables recovers the exact scaled model score:

$$
\begin{aligned}
\sum_{i=1}^{n} \text{Points}_{ij} &= \sum_{i=1}^{n} \left[\left(\beta_i \cdot \text{WOE}_{ij} + \frac{\alpha}{n}\right) \times \text{Factor} + \frac{\text{Offset}}{n}\right] \\
&= \text{Offset} + \text{Factor} \times \left(\alpha + \sum_{i=1}^{n} \beta_i \cdot \text{WOE}_{ij}\right) = \text{Offset} + \text{Factor} \times \ln(\text{Odds})
\end{aligned}
$$

(Alternatively, some banks retain a single standalone constant for $\text{Offset} + \text{Factor}\cdot\alpha$ and add $\text{Factor}\cdot\beta_i\cdot\text{WOE}_{ij}$ per variable, yielding an identical sum.)

> [!example] Example: Computing Factor, Offset, and Odds Progression
> Consider two standard scorecard scaling specifications:
> 1. **Specification A:** A reference score of $600$ corresponds to good-to-bad odds of $10:1$, with $\text{PDO} = 20$.
> 2. **Specification B (RoadStar Lab):** A reference score of $700$ corresponds to good-to-bad odds of $20:1$, with $\text{PDO} = 40$.
>
> Compute $\text{Factor}$ and $\text{Offset}$ for both specifications, and verify the score corresponding to doubled odds under Specification A.

**Solution:**
- **Specification A** ($\text{Base Score} = 600$, $\text{Base Odds} = 10$, $\text{PDO} = 20$):
  $$
  \begin{aligned}
  \text{Factor}_A &= \frac{20}{\ln 2} \approx \frac{20}{0.69315} \approx 28.854 \\
  \text{Offset}_A &= 600 - 28.854 \times \ln(10) \approx 600 - 28.854 \times 2.30259 \approx 533.56
  \end{aligned}
  $$
  Verifying doubled odds ($20:1$):
  $$
  \text{Score}(20) = 533.56 + 28.854 \times \ln(20) \approx 533.56 + 28.854 \times 2.99573 = 620.00
  $$
  This equals $600 + \text{PDO} = 620$.
- **Specification B** ($\text{Base Score} = 700$, $\text{Base Odds} = 20$, $\text{PDO} = 40$):
  $$
  \begin{aligned}
  \text{Factor}_B &= \frac{40}{\ln 2} \approx 57.708 \\
  \text{Offset}_B &= 700 - 57.708 \times \ln(20) \approx 700 - 57.708 \times 2.99573 \approx 527.12
  \end{aligned}
  $$
  Adding $40$ points ($740$) doubles odds to $40:1$ ($\approx 2.4\%$ PD), while subtracting $40$ points ($660$) halves odds to $10:1$ ($\approx 9.1\%$ PD). $\blacksquare$

### The Scorecard Points Table, Cut-Offs, and Reason Codes

The production output is an additive **points table** mapping each variable's bins to integer points. Decisions apply a policy **score cut-off**: scores at or above the cut-off are approved (with optional **risk-based pricing tiers** charging higher interest to riskier approved bands), borderline cases route to human **manual underwriting**, and lower scores are declined. Choosing the cut-off balances portfolio bad rate against approval volume and spread revenue as a joint business-policy decision. **Adverse-action reason codes** follow directly from the points table: for any declined applicant, variables with the largest shortfall $\max_j(\text{Points}_{ij}) - \text{Points}_{i,\text{earned}}$ supply the top concrete decline reasons.

## Ongoing Monitoring, Population Stability, and Regulatory Governance

### Population Stability Index (PSI)

> [!abstract] Definition: Population Stability Index ($\text{PSI}$)
> Partition development (training) scores into $B$ fixed bins (typically $B = 10$ deciles) and apply identical boundaries to a recent cohort. Let $\%\text{Training}_b$ and $\%\text{Recent}_b$ be bin shares (floored at e.g. $0.0001$ if empty):
> $$
> \text{PSI} = \sum_{b=1}^{B} \left(\%\text{Recent}_b - \%\text{Training}_b\right) \times \ln\left(\frac{\%\text{Recent}_b}{\%\text{Training}_b}\right)
> $$

$\text{PSI}$ shares the exact symmetric functional form of $\text{IV}$: $\text{IV}$ measures divergence between *good and bad* borrowers, whereas $\text{PSI}$ measures score-distribution drift between *recent and training* applicants ($\text{PSI} = 0$ if distributions match).

| $\text{PSI}$ Range | Interpretation | Recommended Governance Action |
| :--- | :--- | :--- |
| $\text{PSI} < 0.10$ | Stable population | No immediate intervention; continue routine monitoring |
| $0.10 \le \text{PSI} \le 0.25$ | Moderate shift | Investigate underlying drivers (e.g., channel mix, thin-file share, macro changes) |
| $\text{PSI} > 0.25$ | Major population shift | Strong signal that the scorecard may require recalibration or a full rebuild on recent data |

> [!warning] PSI Measures Distribution Shift, Not Proven Failure
> Elevated $\text{PSI}$ proves only that incoming applicant composition shifted—not that scorecard rank-ordering failed, since recent loans have not yet matured $12$ months. It triggers root-cause investigation (e.g., rising thin-file share from a new channel) alongside early-delinquency and **vintage** monitoring (tracking loan cohorts originated in the same month/quarter as they season).

### Evolving Regulatory Landscape (RBI) and the Challenger-Model Trade-Off

In India, the **Reserve Bank of India (RBI)** expanded model governance across all institutional ML systems:
- **August 2024:** Draft rules on credit model risk management.
- **August 2025:** **FREE-AI framework** mandating that credit AI be **explainable**, **auditable**, and **fair** (non-discriminatory).
- **June 2026:** Comprehensive draft model risk governance covering all AI/ML models.

In **champion–challenger** testing (benchmarking an experimental **challenger** against the live **champion** scorecard), sticking strictly to logistic regression risks sacrificing non-linear approval lift on creditworthy borrowers. However, migrating to a higher-AUC tree ensemble requires verifying five mandatory checkpoints:
1. **Leakage / Overfitting Audit:** Confirming gains are genuine out-of-sample lift (per the $\text{IV} > 0.50$ principle).
2. **Decision-Level Reason Codes:** Reliable per-applicant decline attributions (e.g., SHAP mapped to adverse-action reasons).
3. **Material Incremental Value:** Verifying that AUC lift yields commercially meaningful loss reduction or volume gain justifying validation overhead.
4. **Fairness and Disparate Impact Testing:** Ensuring no systematic excess denial across protected groups.
5. **Vendor Transparency:** Full feature, logic, auditability, and fairness disclosure for third-party fintech models.

---

# 7.4 Experiential Learning: Building and Validating a Credit Scorecard for Two-Wheeler Loans

## Business Scenario, Objectives, and Constraints

In `Week7_ELC_Starter.ipynb`, **RoadStar Finance**—a **non-bank lender (NBFC)** financing scooters, motorcycles, and premium two-wheelers at wholesale funding costs—seeks to replace inconsistent manual underwriting ($\approx 8.4\%$ $12$-month default rate on **booked loans**) with an origination **points-based application scorecard**. Because vehicles are **rapidly depreciating collateral** with nontrivial repossession costs, underwriting must screen repayment capacity tightly.

RoadStar's **Credit Committee** mandates four constraints:
1. **Validation Split:** Stratified $70/30$ train/test split (`random_state=42`); all binning, $\text{WOE}$, and $\text{IV}$ computed strictly on training data.
2. **Scaling Standard:** $\text{Base Score} = 700$ at $20:1$ good-to-bad odds, $\text{PDO} = 40$.
3. **Portfolio Risk Target:** Approved portfolio bad rate $\le 5\%$.
4. **Explainability:** Transparently explainable to declined applicants, auditors, and the Credit Committee.

*(All lab data is synthetic for pedagogical modeling practice.)*

## Dataset Schema and Environment

Environment: `scikit-learn>=1.2`, `pandas>=2.0`, `numpy>=1.24`, `matplotlib>=3.7` (`imbalanced-learn` not required). Datasets:
- **`two_wheeler_loans.csv` ($8{,}500$ historical loans):** Development data with `default_12m`.
- **`recent_applications.csv` ($2{,}000$ recent applicants):** Unlabelled cohort (`TW20001+`) for Step 9 $\text{PSI}$ monitoring.

Key credit-risk mechanisms: **`down_payment_pct`** lowers **Loan-to-Value ($\text{LTV} = 100\% - \text{down\_payment\_pct}$)** cushion against depreciation; **`bureau_score`** and **`enquiries_6m`** measure external credit track record and recent credit hunger; **`existing_emi_burden_pct`**, **`employment_type`**, and **`months_at_address`** capture debt service capacity, income stability, and residential reachability.

| Column | Type | Description & Modelling Notes |
| :--- | :--- | :--- |
| `loan_id` | string | Unique identifier (`TW00001`, ...); excluded from modelling |
| `age` | integer | Applicant's age in years ($21\text{–}65$) |
| `employment_type` | string | `Salaried`, `Self-Employed`, or `Daily Wage / Other` |
| `monthly_income` | float | Self-reported monthly income in rupees |
| `vehicle_segment` | string | `Scooter`, `Motorcycle`, or `Premium` |
| `loan_amount` | float | Amount financed in rupees (vehicle price less down payment) |
| `down_payment_pct` | float | Down payment as a percentage of vehicle price ($5\text{–}45$) |
| `tenure_months` | integer | Discrete loan term: $12, 18, 24, 36$, or $48$ months |
| `bureau_score` | float | Credit bureau score ($300\text{–}900$); **missing for $\approx 12.7\%$ of applicants** ("thin-file" borrowers with no credit history) |
| `enquiries_6m` | integer | Number of credit enquiries in the last $6$ months ($0\text{–}8$) |
| `existing_emi_burden_pct` | float | Existing monthly loan repayments as a percentage of income ($0\text{–}75$) |
| `months_at_address` | integer | Months lived at current address ($1\text{–}240$) |
| `region` | string | `North`, `South`, `East`, `West`, or `Central` |
| `default_12m` | integer ($0/1$) | **Target:** $1 = \text{bad}$ (loan became $90+$ days overdue within $12$ months); $0 = \text{good}$ |

Embedded challenges: (1) $\approx 8.4\%$ default imbalance, (2) **informative missingness** ($\approx 12.7\%$ thin-file `bureau_score`), and (3) weak, unstable, or questionable variables requiring screening.

## Starter Helper Utilities and Pipeline Architecture

- `ks_stat(y_true, scores)`: Computes $100 \times \max(\text{TPR} - \text{FPR})$ via `roc_curve` (`y_true = 1 - y_bad` for good-outcome scores).
- `bin_series(s, edges=None)`: Applies `pd.cut(..., include_lowest=True)` for numeric edges or native categories (`edges=None`), isolating `NaN` in `'Z) Missing'`.
- `fine_edges(s, q=6)`: Computes training-only unique quantile edges bounded by $[-\infty, +\infty]$.
- `is_monotonic(woe_values)`: Checks `np.all(np.diff(v) >= 0) or np.all(np.diff(v) <= 0)` across non-missing bins.

## Step-by-Step Lab Workflow, Checkpoints, and Core Tasks

1. **Step 1 — Data Loading, Target Inspection, and Stratified Split:** Inspect shapes, $\approx 8.4\%$ bad rate, and `bureau_score` missingness (assessing why mean/median imputation misprices thin-file borrowers). Exclude `loan_id` and `default_12m`, run a stratified $70/30$ split (`random_state=42`), and compute training `GOOD` and `BAD`.
2. **Step 2 — Implementing `woe_iv_table` and Checkpoint Verification:** Implement `woe_iv_table(bins, y_bad, good_total, bad_total, smooth=0.5)` via `pd.crosstab(bins, y_bad)` with $0.5$ additive smoothing.
   - **Checkpoint:** Binning `X_train["enquiries_6m"]` on `[-INF, 0, 1, 2, INF]` yields **$\text{WOE}(0\text{ enquiries}) = 0.508$**, **$\text{WOE}(3+\text{ enquiries}) = -0.56$**, and **total $\text{IV} = 0.127$**.
3. **Step 3 — Fine Classing and $\text{IV}$ Screening:** Rank all features on `X_train` (`fine_edges(..., 6)` for numeric; native categories for `employment_type`, `vehicle_segment`, `region`, `tenure_months`), classify tiers, audit for $\text{IV} > 0.50$ leakage, and flag business/fairness risks (e.g., `region` as a potential geographic proxy).
4. **Step 4 — Coarse Classing:** Define monotonic coarse bins in `COARSE` (starting from `bureau_score: [-INF, 618, 692, 763, INF]` and extending to `existing_emi_burden_pct`, `enquiries_6m`, `down_payment_pct`, `age`, `months_at_address`, plus categoricals). Verify `is_monotonic(...)` on non-missing bins and inspect `bureau_score`'s `'Z) Missing'` bin against scored brackets.
5. **Step 5 — Multi-Criteria Variable Selection and `apply_woe`:** Implement `apply_woe(Xdf, vars_)` mapping bins to training $\text{WOE}$ (defaulting unseen categories to $0$). Screen variables jointly on training $\text{IV}$, test-set $\text{IV}$ stability (with fixed training edges), monotonicity, maximum pairwise $\text{WOE}$ correlation, and business plausibility/fairness.
6. **Step 6 — Fitting and Validating the Logistic Regression Scorecard:** Fit `LogisticRegression(C=1e6, max_iter=2000)` on `W_train` targeting `1 - y_train` (good outcome). Confirm all $\beta_i > 0$ (no multicollinearity sign flips) and compare train vs. test AUC, Gini ($2\text{AUC}-1$), and KS (`ks_stat(1 - y, scores)`) against the $30$–$50$ scorecard benchmark.
7. **Step 7 — Points Conversion, Score Bands, and Cut-Off Selection:** Compute `Factor = 40 / np.log(2)` and `Offset = 700 - Factor * np.log(20)`, construct the $\text{Points}_{ij}$ table, verify `score()` equals $\text{Offset} + \text{Factor} \times \ln(\text{Odds})$ on every test row, confirm monotonic bad-rate decline across five score bands, locate the lowest cut-off achieving approved bad rate $\le 5\%$, evaluate finite test-bad-count uncertainty, and specify thin-file underwriting policy.
8. **Step 8 (Stretch) — Adverse-Action Reason Codes:** Implement `reasons(row, k=2)` via point deficit from per-variable maximums across three declined test loans, addressing fair communication for thin-file declines.
9. **Step 9 (Stretch) — Post-Launch Population Stability Monitoring:** Score `recent_applications.csv`, partition training scores into $10$ deciles, compute $\text{PSI}$ ($0.0001$ floor), diagnose drivers via thin-file share and mean score shift, and distinguish shift investigation from premature model-failure claims.
10. **Step 10 (Stretch) — Accuracy vs. Interpretability Challenger Benchmark:** Train raw-feature `HistGradientBoostingClassifier` (one-hot encoded via `pd.get_dummies`) under default and regularized (`max_depth=2, learning_rate=0.05, max_iter=120, min_samples_leaf=60`) settings, compare test AUC/KS against the scorecard, and apply the five governance checkpoints.
11. **Step 11 — Credit Committee Recommendation & Reflection:** Produce a $150$–$250$ word memo covering unseen metrics, recommended cut-off (approval and bad rates), thin-file policy, and at least two honest limitations—including finite test-sample variance, population drift, and **selection bias / reject inference** (development data covers only historically *approved* booked loans, omitting counterfactual outcomes on historically *declined* "through-the-door" applicants).

> [!summary] End-to-End Scorecard Engineering Takeaways
> The RoadStar pipeline integrates train-only binning (anti-leakage), dedicated missing bins (thin-file signal), coarse classing and multivariate screening (monotonicity, stability, low collinearity, fairness), positive-coefficient good-outcome logistic regression, lossless $\text{PDO}$ points scaling with native reason codes, and ongoing $\text{PSI}$ and challenger governance.

Having established long-horizon, explainable credit underwriting scorecards, **Week 8** turns to banking's adversarial, millisecond-latency classification domain: **real-time payment fraud detection**.

---

# Skeleton Index

## 7.1 Credit Risk Fundamentals and the Credit Risk Lifecycle

### The Core Economics of Credit Risk
- Explain how banks earn revenue through **financial intermediation**, **cost of funds**, and **interest spread**, and define **credit risk** and **default** in banking (contrasting *spread* and *default* with statistical/CS usage).
- Demonstrate why retail lending faces severe **asymmetric error costs** between interest profit on performing loans and principal loss on defaulted loans.
- Contrast **compound interest** vs. **simple interest** in bank lending, define **principal**, **tenure**, and **amortizing loan**, and analyze how the composition of a fixed **EMI** shifts over a loan's tenure.
- Analyze the effect of early-tenure amortization on prepayment savings and exposure at early default.
- State the three modular quantitative questions a bank asks when evaluating a loan rather than relying on one binary classifier.

### The Three Credit Risk Parameters: PD, LGD, and EAD
- Define **Probability of Default ($\text{PD}$)**, state its typical horizon and units, distinguish individual outcomes from score-band estimation, and connect it to Week 6 classification methods.
- Define **Loss Given Default ($\text{LGD}$)** and state its exact formula in terms of **Recovery Rate ($\text{RR}$)**, noting why net recovery falls below $100\%$.
- Compare $\text{LGD}$ across **secured** vs. **unsecured** lending and explain why a higher-$\text{PD}$ loan can carry lower expected loss than a lower-$\text{PD}$ loan.
- Define **Exposure at Default ($\text{EAD}$)** and contrast $\text{EAD}$ estimation for **amortizing term loans** versus **revolving credit facilities**.

### The Expected Loss Equation and Modular Modelling
- State the **Expected Loss ($\text{EL}$)** equation for an individual loan and a **loan book**, verify its units, and explain its use in **provisions/reserves**, **Basel** capital (expected vs. unexpected loss), **sanctioning**, and **risk-based pricing**.
- Justify modular modelling of $\text{PD}$, $\text{LGD}$, and $\text{EAD}$ over a single monolithic loss regression.
- **Worked Example — Single-Loan Expected Loss Calculation:** A bank holds a partially secured loan with a current outstanding exposure of $₹10{,}00{,}000$. Based on the borrower's risk profile, the bank estimates a $12$-month $\text{PD}$ of $3\%$. Based on historical recovery experience on similar collateral, the bank expects to recover $60\%$ of the exposure if default occurs. Compute the loan's $\text{LGD}$ and Expected Loss ($\text{EL}$).
- **Worked Example — Expected Loss on a Partially Amortized Term Loan:** Suppose a bank sanctions a $₹10{,}00{,}000$ term loan to a borrower with an estimated $\text{PD}$ of $4\%$ and an estimated $\text{LGD}$ of $45\%$. After paying EMIs regularly for roughly $1.5$ years, the borrower begins to default when the remaining outstanding principal is $₹8{,}00{,}000$. Compute the Expected Loss based on this exposure at default.

### The Credit Risk Lifecycle
- Compare the three stages of the credit risk lifecycle (**Origination**, **Ongoing Monitoring**, **Collections & Recovery**) across timing, available data, model type, key parameter, and decisions (defining **underwriting**, **KYC**, **credit bureau**, **disbursement**, **cross-sell**, **delinquency**, **NPA**, and **write-off**).
- Define an **application scorecard** and list origination data sources.
- Define a **behavioural scorecard** and compare its predictive power with an application scorecard.
- Trace retail delinquency progression across **Days Past Due (DPD)** buckets ($0\text{–}30$, $30\text{–}60$, $60\text{–}90$, $90+$ DPD / **NPA**), including recovery commissions and bureau reporting.
- Explain how collections outcomes close the feedback loop and shape banking team structure.

## 7.2 Feature Engineering and Variable Selection: WOE and IV

### Weight of Evidence (WOE)
- Distinguish **good-to-bad odds** and **log-odds** from probability, and explain why raw continuous financial features misbehave in linear logistic regression.
- Define **Weight of Evidence ($\text{WOE}$)** mathematically, relate bin $\text{WOE}$ to portfolio baseline odds, interpret positive, negative, and near-zero values, and explain the **Good/Bad sign convention**.
- Explain the purpose of **additive smoothing** in finite samples.
- Enumerate the four reasons $\text{WOE}$ is heavily used in credit scoring.
- Explain how $\text{WOE}$ treats missing values, define **thin-file** applicants, and contrast a dedicated Missing bin with mean/median imputation.
- Distinguish **fine classing** from **coarse classing**, including monotonicity and missing-bin rules.
- **Worked Example — Calculating WOE for Applicant Age:** Suppose a lender bins applicant age into four ranges: $18\text{–}25$, $26\text{–}35$, $36\text{–}50$, and $51+$. In the historical training data, the $18\text{–}25$ bin contains $10\%$ of all good borrowers and $18\%$ of all bad borrowers, while the $51+$ bin contains $15\%$ of all good borrowers and $8\%$ of all bad borrowers. Compute the $\text{WOE}$ for both bins and interpret what the signs indicate about default risk.
- Describe leak-free $\text{WOE}$ mapping across training and production datasets.

### Information Value (IV) and Variable Selection
- Define **Information Value ($\text{IV}$)** mathematically, explain each factor's role, and prove every bin's contribution is non-negative.
- State the standard empirical interpretation bands for $\text{IV}$.
- Explain why $\text{IV} > 0.50$ signals **data leakage**, define **data lineage** and **point-in-time availability**, and give a credit-scoring leakage example.
- **Worked Example — Hand-Calculated WOE and IV for Monthly Income:** A lender's historical portfolio contains $1{,}000$ good borrowers and $100$ bad borrowers. Applicant monthly income is partitioned into three coarse bins: Under $₹25{,}000$ ($200$ good, $40$ bad), $₹25{,}000\text{–}₹50{,}000$ ($400$ good, $35$ bad), and Above $₹50{,}000$ ($400$ good, $25$ bad). Compute $\%\text{Good}$, $\%\text{Bad}$, $\text{WOE}$, and the $\text{IV}$ contribution for each bin, calculate the total $\text{IV}$ of the income variable, and evaluate both its monotonicity and its predictive tier.
- Explain why high-income borrowers still default and how **liabilities**, **income-to-liability ratios (EMI burden)**, **disposable income**, and **credit card utilization** capture debt strain.
- State the univariate limitation of $\text{IV}$ and list the four additional selection criteria paired with $\text{IV}$.

## 7.3 Logistic Regression, Points-Based Scorecards, and Model Governance

### Logistic Regression for Credit Scoring
- State the three reasons **logistic regression** dominates application scorecards.
- Formulate logistic regression on $\text{WOE}$ features under both **good-outcome** and **default-outcome** conventions, and state expected coefficient signs.
- Explain how $\text{WOE}$ puts logistic regression coefficients on a comparable scale.
- Analyze how **multicollinearity** affects coefficient signs and name the diagnostic used alongside correlation screening.
- State the validation metrics (**AUC-ROC**, **Gini coefficient** vs. CART Gini impurity/economic inequality, and **KS statistic**) and typical application scorecard KS range.

### Converting Logistic Regression into a Points-Based Scorecard
- Define **Points to Double the Odds ($\text{PDO}$)** and explain **proportional risk invariance**.
- State the score scaling equation in terms of **Offset**, **Factor**, and log-odds, derive **Factor** and **Offset** from $\text{PDO}$ and a reference anchor, and prove adding $\text{PDO}$ points doubles good-to-bad odds.
- State the per-bin points allocation formula distributing $\alpha$ and $\text{Offset}$ across $n$ variables and verify algebraically that summed bin points match the scaled log-odds score.
- **Worked Example — Computing Factor, Offset, and Odds Progression:** Consider two scorecard scaling specifications: (1) Specification A: a reference score of $600$ corresponds to good-to-bad odds of $10:1$ with $\text{PDO} = 20$; (2) Specification B: a reference score of $700$ corresponds to good-to-bad odds of $20:1$ with $\text{PDO} = 40$. Compute $\text{Factor}$ and $\text{Offset}$ for both specifications, and verify the score corresponding to doubled odds under Specification A.
- Describe how a **scorecard points table** integrates with **risk-based pricing**, **manual underwriting**, and collaborative **cut-off** policy.
- Explain how a points-based scorecard generates **adverse-action reason codes**.

### Ongoing Monitoring, Population Stability, and Regulatory Governance
- Define **Population Stability Index ($\text{PSI}$)** mathematically, compare its structure with $\text{IV}$, state empirical interpretation bands, define **vintage** monitoring, and explain why high $\text{PSI}$ does not alone prove model failure.
- Summarize the **Reserve Bank of India's (RBI)** evolving AI governance milestones and **FREE-AI** principles.
- Define **champion–challenger** testing and **disparate impact**, evaluate what a bank sacrifices by avoiding complex models, and list the five mandatory governance checkpoints before replacing a logistic regression scorecard.

## 7.4 Experiential Learning: Building and Validating a Credit Scorecard for Two-Wheeler Loans

### Business Scenario, Objectives, and Constraints
- Summarize the *RoadStar Finance* NBFC scenario, two-wheeler secured lending economics (depreciation, **LTV**, **enquiries**, **EMI burden**, residential stability), **Credit Committee** constraints, target bad rate, split rule, scaling standard, and explainability mandate.
- Identify the two lab datasets, target definition, starter utilities, and embedded challenges (thin-file missingness and **selection bias / reject inference**).

### Step-by-Step Lab Workflow, Checkpoints, and Core Tasks
- **Step 1 (Data Loading & Split):** Load `two_wheeler_loans.csv`, inspect missingness and bad-loan rate, perform a stratified $70/30$ split (`random_state=42`), compute training `GOOD` and `BAD`, and evaluate why mean/median imputation fails for missing `bureau_score`.
- **Step 2 (WOE/IV Implementation & Checkpoint):** Implement `woe_iv_table(bins, y_bad, good_total, bad_total, smooth=0.5)` and verify the `enquiries_6m` checkpoint on `[-INF, 0, 1, 2, INF]`.
- **Step 3 (Fine Classing & IV Screening):** Compute training $\text{IV}$ via $6$-quantile fine classing and native categories, rank features, check for $\text{IV} > 0.50$ leakage, and flag business/fairness cautions (`region`).
- **Step 4 (Coarse Classing):** Merge fine bins into monotonic coarse bins (`bureau_score: [-INF, 618, 692, 763, INF]`, etc.), isolate `'Z) Missing'`, verify non-missing monotonicity, and interpret the thin-file `'Z) Missing'` bin.
- **Step 5 (Variable Selection & `apply_woe`):** Implement `apply_woe(Xdf, vars_)`, evaluate candidates jointly across train $\text{IV}$, test $\text{IV}$ stability, monotonicity, pairwise correlation, and plausibility/fairness, and justify kept vs. dropped predictors.
- **Step 6 (Logistic Regression & Validation):** Fit `LogisticRegression(C=1e6, max_iter=2000)` on `W_train` targeting `1 - y_train`, verify positive coefficients, and compare train vs. test AUC, Gini, and KS against industry benchmarks.
- **Step 7 (Points Conversion & Cut-Off Policy):** Build the $700 = 20:1$, $\text{PDO} = 40$ points table, verify exact additive point equality against scaled log-odds, inspect bad-rate monotonicity across five score bands, find the lowest cut-off with approved bad rate $\le 5\%$, assess finite-sample uncertainty, and define thin-file policy.
- **Step 8 (Stretch — Reason Codes):** Implement `reasons(row, k=2)` using point deficits on three declined test loans and address transparent communication for thin-file declines.
- **Step 9 (Stretch — PSI Monitoring):** Score `recent_applications.csv`, compute $10$-decile $\text{PSI}$ ($0.0001$ floor), diagnose drivers via thin-file share and mean score, and recommend monitoring actions.
- **Step 10 (Stretch — Challenger Model Comparison):** Benchmark default and shallow regularized `HistGradientBoostingClassifier` on one-hot raw features against the scorecard on test AUC and KS, and specify governance gates before switching.
- **Step 11 (Credit Committee Recommendation & Reflection):** Write a $150$–$250$ word memo covering unseen metrics, recommended cut-off, thin-file treatment, and at least two limitations (including reject inference / selection bias), plus pre-deployment reflection.
