# 6.1 Foundations of Probability of Default (PD) Estimation

Building on Week 5's survey of credit migration models, structural Merton pricing, credit default swaps (CDS), and origination scorecards, this module isolates the most sensitive parameter in a bank's credit loss engine: the **Probability of Default ($PD$)**. We progress from banking definitions and discrete bucket estimates (Section 6.1), to parametric statistical and Bayesian models (Section 6.2), to non-linear machine learning architectures under regulatory governance (Section 6.3), and finally to empirical calibration and five-model benchmarking on retail and credit-bureau data (Section 6.4).

## Definition and Strategic Role of PD in Credit Risk

In commercial banking, **default** occurs when a borrower legally fails to honor scheduled debt obligations—most commonly by missing contractual payments of **principal** (the original borrowed sum) or **interest** (the fee charged for borrowing it), formalized once an overdue balance crosses a regulatory trigger such as $90$ days past due (unlike software engineering, where *default* denotes a preset configuration). Quantifying credit loss begins with defining the likelihood of this event.

> [!abstract] Definition: Probability of Default (PD)
> **Probability of Default ($PD$)** is the likelihood that a borrower will fail to meet debt obligations within a specified time horizon, conventionally expressed as a percentage over a **one-year ($12$-month) period**.

Commercial banks standardize around a $12$-month horizon for two operational reasons: (1) it aligns directly with annual financial reporting, budgeting, and tax cycles, enabling direct comparison between projected credit losses and annual earnings; and (2) it establishes a uniform yardstick across heterogeneous loan tenures, placing a $3$-year personal loan, a $10$-year corporate loan, and a $25$-year mortgage on the same one-year risk scale.

Unlike the other components of credit loss—which are anchored by legal contract terms and pledged physical assets—$PD$ reflects the borrower's dynamic financial health, cash-flow stability, and willingness to pay, making it the most volatile and sensitive parameter to estimate.

$PD$ enters bank risk management and accounting through the foundational expected credit loss identity:

> [!abstract] Definition: Expected Loss (EL)
> **Expected Loss ($EL$)** is the statistical mean credit loss a lender expects to incur over a given time horizon:
> $$
> EL = PD \times EAD \times LGD
> $$
> where:
> - $PD \in [0, 1]$ is the **Probability of Default** over the horizon (expressed as a decimal in calculations),
> - $EAD \ge 0$ is the **Exposure at Default** (the total monetary amount owed by the borrower at the moment default occurs), and
> - $LGD = 1 - R \in [0, 1]$ is the **Loss Given Default** (the fraction of $EAD$ permanently lost, where $R$ is the **recovery rate** salvaged via collateral liquidation or bankruptcy proceedings).

A default rarely causes a $100\%$ loss. If the borrower pledged **collateral** (a specific asset—such as real estate, equipment, or inventory—that the lender has the legal right to seize and sell via **liquidation** upon default), sale proceeds offset part of the unpaid debt. On unsecured corporate loans, **bankruptcy proceedings** (court-supervised restructuring or asset liquidation) typically return partial recoveries to creditors. Whatever fraction remains unrecovered is $LGD = 1 - R$. (Week 6 treats $EAD$ and $LGD$ as given; Week 7 models them explicitly.)

Because $EL$ is linear in $PD$, even a one-percentage-point estimation error shifts $EL$ proportionally when $EAD$ and $LGD$ are pinned down by contract structure, affecting three core banking functions:

1. **Risk-Based Pricing and Market Competitiveness:** Loan interest rates must cover the bank's **cost of funds** (interest paid to depositors or debt investors), **operational expenses** (origination, servicing, and infrastructure), target profit margin, and $EL$ treated as an expected operating cost. Overestimating $PD$ inflates $EL$ and interest quotes, driving low-risk borrowers to competitors; underestimating $PD$ underprices high-risk applicants, attracting adverse borrower selection and uncompensated losses.
2. **Expected Credit Loss (ECL) Provisioning:** Banks set aside **loss provisions** (accounting allowances deducted from current profits and held as a balance-sheet reserve) to absorb anticipated average defaults before they materialize. Accounting standards such as **IFRS 9** mandate forward-looking **ECL** provisioning, feeding live $PD$ estimates directly into financial statements each reporting period.
3. **Regulatory Capital Planning:** Whereas provisions absorb *expected* (mean) losses, **regulatory capital** (primarily shareholders' equity, which absorbs losses without triggering insolvency) covers *unexpected* tail losses during severe downturns. Under the international **Basel** framework's **Internal Ratings-Based (IRB)** approaches, approved banks estimate their own $PD$ inputs to compute mandatory capital reserves, subject to regular validation, backtesting, and supervisory minimum standards.

> [!example] Example: Single-Loan Expected Loss and PD Sensitivity
> A commercial bank originates a corporate mortgage with an exposure at default ($EAD$) of $\$1{,}000{,}000$. The risk department estimates the borrower's annual probability of default ($PD$) at $2\%$. If the borrower defaults, the bank expects to recover $55\%$ of the outstanding balance.
> 1. Calculate the expected loss ($EL$) on this loan.
> 2. Determine how the expected loss changes if a recession raises $PD$ to $3\%$, or if improved credit conditions lower $PD$ to $1\%$.

**Solution:**
1. Convert the recovery rate $R = 0.55$ to Loss Given Default:
   $$
   LGD = 1 - R = 1 - 0.55 = 0.45 \quad (45\%)
   $$
   Substituting $PD = 0.02$, $EAD = \$1{,}000{,}000$, and $LGD = 0.45$ into the Expected Loss formula:
   $$
   \begin{aligned}
   EL &= PD \times EAD \times LGD \\
      &= 0.02 \times \$1{,}000{,}000 \times 0.45 \\
      &= \$20{,}000 \times 0.45 = \$9{,}000
   \end{aligned}
   $$
   On a single loan, $\$9{,}000$ is a statistical expectation rather than a realizable single-loan outcome: the borrower either repays ($\$0$ loss, probability $98\%$) or defaults (loss near $\$1{,}000{,}000 \times 0.45 = \$450{,}000$, probability $2\%$). Across a large homogeneous portfolio, average loss per loan converges to $\$9{,}000$, justifying its use in pricing and provisioning.
2. Holding $EAD$ and $LGD$ fixed under $PD = 3\%$ and $PD = 1\%$:
   $$
   \begin{aligned}
   EL_{\text{recession}} &= 0.03 \times \$1{,}000{,}000 \times 0.45 = \$13{,}500 \\
   EL_{\text{improved}}  &= 0.01 \times \$1{,}000{,}000 \times 0.45 = \$4{,}500
   \end{aligned}
   $$
   A $1$-percentage-point shift in $PD$ produces a $\pm 50\%$ relative change in $EL$ ($\pm\$4{,}500$), demonstrating why minor $PD$ calibration errors generate material mispricing and reserve shortfalls. $\blacksquare$

At the portfolio level, linearity of expectation implies that total $EL$ equals the sum of tier-level expected losses, and portfolio-level risk is summarized by the **exposure-weighted average $PD$** (weighting each tier's $PD$ by its share of total exposure). (In South Asian banking contexts, amounts are frequently quoted in **lakhs**, where $1\text{ lakh} = 100{,}000$.)

> [!example] Example: Multi-Tier Portfolio Expected Loss and Risk Concentration
> A bank manages a portfolio of $1{,}000$ small business loans, each with an exposure at default ($EAD$) of $500{,}000$ ($5\text{ lakh}$) and a loss given default ($LGD$) of $50\%$. Based on financial strength, the portfolio is segmented into three risk tiers:
> - **Tier A:** $300$ borrowers with $PD = 0.5\%$
> - **Tier B:** $500$ borrowers with $PD = 2.0\%$
> - **Tier C:** $200$ borrowers with $PD = 5.0\%$
>
> Compute the expected loss for each tier, the total portfolio expected loss, Tier C's share of total expected loss, and the portfolio exposure-weighted average $PD$.

**Solution:**
Each defaulted loan incurs a severity of $EAD \times LGD = 500{,}000 \times 0.50 = 250{,}000$. Multiplying each tier's borrower count $N_i$ by $PD_i$ gives expected defaults per tier, and multiplying by $250{,}000$ yields tier expected loss:
$$
\begin{aligned}
EL_A &= 300 \times 0.005 \times 250{,}000 = 1.5 \times 250{,}000 = 375{,}000 \\
EL_B &= 500 \times 0.020 \times 250{,}000 = 10.0 \times 250{,}000 = 2{,}500{,}000 \\
EL_C &= 200 \times 0.050 \times 250{,}000 = 10.0 \times 250{,}000 = 2{,}500{,}000
\end{aligned}
$$
Summing across tiers gives total portfolio expected loss:
$$
EL_{\text{total}} = 375{,}000 + 2{,}500{,}000 + 2{,}500{,}000 = 5{,}375{,}000
$$
Although Tier C represents only $200 / 1{,}000 = 20\%$ of borrowers, its share of total expected loss is:
$$
\frac{EL_C}{EL_{\text{total}}} = \frac{2{,}500{,}000}{5{,}375{,}000} \approx 0.4651 = 46.5\% \quad (\text{nearly } 47\%)
$$
matching Tier B ($500$ borrowers) and nearly seven times Tier A. Because all loans have identical $EAD = 500{,}000$, exposure weights equal borrower-count weights, giving the exposure-weighted average $PD$:
$$
\begin{aligned}
\overline{PD}_{\text{portfolio}} &= \frac{300(0.5\%) + 500(2.0\%) + 200(5.0\%)}{1{,}000} \\
&= \frac{1.5 + 10.0 + 10.0}{1{,}000} = \frac{21.5}{1{,}000} = 0.0215 = 2.15\%
\end{aligned}
$$
Verification: $0.0215 \times (1{,}000 \times 500{,}000) \times 0.50 = 5{,}375{,}000 = EL_{\text{total}}$. $\blacksquare$

### Point-in-Time (PIT) vs. Through-the-Cycle (TTC) PD

Because default risk fluctuates with the **business cycle** (macroeconomic expansions and contractions), banks distinguish two estimation horizons that differ in macroeconomic conditioning:

- **Point-in-Time (PIT) $PD$:** Conditions on both borrower-specific fundamentals and *current* macroeconomic state variables (e.g., current unemployment and GDP growth). PIT $PD$ rises during recessions and falls during expansions.
- **Through-the-Cycle (TTC) $PD$:** Filters out temporary cyclical fluctuations to measure average default risk *across a full economic cycle*. A cyclically sensitive firm experiencing a temporary recessionary revenue dip sees its PIT $PD$ jump while its TTC $PD$ remains stable; a firm facing permanent structural obsolescence sees *both* PIT and TTC $PD$ surge.

| Dimension | Point-in-Time (PIT) PD | Through-the-Cycle (TTC) PD |
| :--- | :--- | :--- |
| **Economic Sensitivity** | Incorporates current macroeconomic conditions (unemployment, GDP growth) and current borrower health | Smooths out short-term macroeconomic expansions and recessions |
| **Behavior Over Time** | Highly cyclical and volatile; spikes in downturns and drops in booms | Stable and slow-moving; shifts primarily on structural changes in borrower creditworthiness |
| **Primary Applications** | Loan pricing, real-time credit approval decisions, and forward-looking provisioning (IFRS 9) | Regulatory capital computation and long-term capital planning under Basel frameworks |

Regulators favor **TTC $PD$** over PIT $PD$ for mandatory regulatory capital buffers to prevent **procyclicality** (amplifying economic downturns). If capital charges scaled directly with volatile PIT $PD$s, recessions would trigger simultaneous industry-wide spikes in capital requirements just as raising equity becomes prohibitively expensive, forcing banks to curtail lending, triggering further defaults, and deepening the credit crunch. Maintaining both metrics allows honest real-time pricing and IFRS 9 provisioning (via PIT) alongside stable Basel solvency buffers (via TTC).

### Retail vs. Corporate PD, Data Sources, and Dynamic Monitoring

$PD$ estimation methodologies diverge sharply between **retail exposures** (individual consumers) and **corporate exposures** (business enterprises):

- **Retail Lending:** Consists of high-volume standardized contracts (housing mortgages, personal loans). Most retail installment products are **term loans** (disbursed as a lump sum and repaid on a fixed amortization schedule), pinning down $EAD$ at every date. Collateralized retail products such as mortgages enforce an $80\%\text{–}90\%$ **loan-to-value (LTV) cap** (maximum ratio of loan principal to appraised property value), establishing a $10\%\text{–}20\%$ borrower **equity cushion** that absorbs initial collateral price drops and stabilizes $LGD$. Because $EAD$ and $LGD$ are structurally constrained, $PD$ is the dominant risk lever. Retail $PD$ models rely on **credit bureau scores** (standardized cross-bank credit registries such as **CIBIL** in India), personal income, debt ratios, demographics, and repayment behavior fed into **statistical scorecards**.
- **Corporate Lending:** Involves bespoke, heterogeneous contracts where $PD$, $EAD$, and $LGD$ co-move with industry cycles and seniority structures. Corporate $PD$ estimation integrates three data streams:
  1. **Financial statements:** Profitability metrics, **cash flow ratios** (actual cash generated to service debt, distinct from accrual accounting profit), and **leverage** (in corporate finance, total debt relative to equity or assets—distinct from the statistical *leverage* of an outlier in regression design space).
  2. **Market data:** Traded equity prices/volatility and corporate bond spreads.
  3. **External credit ratings:** Alphabetical grades issued by agencies such as **Moody's**, **Standard & Poor's (S&P)**, and **CRISIL** (India). Banks convert letter grades into numerical inputs via a **rating-to-$PD$ mapping** calibrated to empirical default frequencies—for instance, mapping $\text{BBB}$ to an illustrative $0.5\%$ annual $PD$, Moody's global historical $\text{BBB}$ rate of $0.17\%$, or CRISIL's domestic India-specific $\text{BBB}$ rate of $3.30\%$ (the gap reflects global comparability versus domestic relative-scale calibration).

When market prices exist alongside ratings, reduced-form credit models infer default intensity from fixed-income **yield spreads**. A bond's **yield** is its annualized return to maturity; subtracting the **risk-free rate** (yield on a default-free government bond of equal maturity) gives the **yield spread** (or credit spread) $s$ (distinct from statistical dispersion), typically quoted in **basis points ($\text{bps}$)** where $1\% = 100\text{ bps}$. Modeling default as a Poisson arrival with constant annualized **hazard rate** $\lambda$ gives survival probability $S(T) = e^{-\lambda T}$ and cumulative default probability $PD(T) = 1 - e^{-\lambda T}$ over horizon $T$. Under risk-neutral no-arbitrage pricing, $s \approx \lambda(1 - R)$, yielding $\lambda = \frac{s}{1 - R}$.

> [!note] Connecting Market-Implied, Structural, and Rating-Implied PD Estimates
> Different credit risk frameworks yield divergent $PD$ estimates for the same corporate borrower, as illustrated by the **Kaveri Steels** comparison:
> - **Reduced-Form (Hazard Rate) Model (*when* default occurs):** With $\lambda = \frac{s}{1 - R}$, a corporate bond yielding $8\%$ over a $5\%$ risk-free rate ($s = 3\% = 300\text{ bps}$) and recovery $R = 40\%$ ($LGD = 60\%$) gives $\lambda = \frac{0.03}{0.60} = 5\%$ per year. Thus $S(T) = e^{-0.05T}$ and $PD(T) = 1 - e^{-0.05T}$, yielding a $1$-year $PD = 1 - e^{-0.05} \approx 4.88\%$ and a $5$-year cumulative $PD = 1 - e^{-0.25} \approx 22.12\%$ (strictly below $5 \times 4.88\% = 24.40\%$ because a borrower can default at most once).
> - **Structural (Merton) Model (*why* default occurs):** Models equity as a call option on firm assets struck at the face value of debt, yielding an option-implied $PD$ of $6.66\%$.
> - **Credit Rating Benchmarks:** Historical $\text{BBB}$ default rates sit at $0.17\%$ (Moody's) and $3.30\%$ (CRISIL).
>
> Market-implied hazard rates typically exceed historical actuarial default rates because bond spreads embed systematic downturn risk premia and illiquidity premia beyond expected default loss. Relying solely on low historical global benchmarks ($0.17\%$) when market signals indicate $4.88\%$–$6.66\%$ understates risk.

Operationally, $PD$, $EAD$, and $LGD$ evolve continuously after **loan sanction** (formal internal authorization to lend). Particularly on a **corporate cash-credit facility** (a revolving working-capital line where borrowers draw up to a limit and deposit daily receipts), banks monitor **early warning signals** prior to the formal $90$-day past-due default trigger:
- **Special Mention Account (SMA) classifications:** Regulatory pre-default categories (in Indian banking) flagging accounts $1$–$90$ days overdue.
- **Cheque bounces:** Dishonored payments due to insufficient funds, indicating acute short-term liquidity stress.
- **Declining account turnover:** Shrinking cash inflows through the operating account, signaling falling sales or revenue diversion to competing banks.

Combined with periodic financial-statement reviews, these triggers prompt **repricing** (increasing interest spreads) or **limit tightening** (capping drawdowns) whenever $EL$ rises.

### Common Misconceptions, Estimation Challenges, and Model Validation

Analysts must separate **$PD$** (*ex-ante* forward-looking probability forecast) from the **realized default rate** (*ex-post* observed historical proportion of defaults). Even a perfectly calibrated model exhibits year-to-year variance between ex-ante $PD$ and ex-post realized rates due to finite-sample noise and macroeconomic shocks.

Three persistent practical challenges constrain $PD$ modeling:
- **Low-Default Portfolios (LDPs):** Segments such as **sovereign lending** (loans to national governments) and top-tier multinational corporates record zero or near-zero historical defaults over long horizons, starving frequentist estimators of event counts.
- **Economic Cycle Distortion:** Training exclusively on economic-expansion cohorts yields artificially low default rates that underpredict downturn losses unless conservatively adjusted.
- **Accuracy vs. Regulatory Interpretability:** Algorithmic complexity captures non-linearities at the expense of auditability required for supervisory approval.

To enforce accuracy, regulators mandate **annual model validation and backtesting** on out-of-sample holdout data—comparing historical ex-ante $PD$ forecasts against ex-post $12$-month default rates. Persistent systematic under-prediction can lead supervisors to revoke IRB model approval and impose punitive capital add-ons.

## Risk Segmentation and Bucketing

Pricing a heterogeneous loan book at a single pooled average $PD$ creates **adverse selection**. If a portfolio blends **prime** borrowers (high creditworthiness, e.g., $PD = 1\%$) and **subprime** borrowers (elevated default risk, e.g., $PD = 25\%$) and prices every loan at a $5\%$ pooled average, prime borrowers are overpriced and migrate to competitors, while subprime borrowers are underpriced and flood the portfolio, driving realized defaults well above $5\%$.

Lenders prevent this via **risk segmentation** and **risk bucketing**:

> [!abstract] Definition: Risk Segmentation vs. Risk Bucketing
> - **Risk Segmentation:** The analytical process of identifying borrower and deal characteristics (e.g., income, credit score, industry sector, leverage) that statistically predict default risk.
> - **Risk Bucketing:** The operational partitioning of borrowers into discrete, labeled risk grades or pools where each bucket exhibits a homogeneous level of default risk.

### Segmentation Variables, Statistical Methods, and Empirical Bucket PD

Standard **segmentation variables** include industry sector, geography, and leverage for corporate borrowers; income, CIBIL/credit score, credit history, and repayment behavior for retail borrowers; and structural deal attributes—loan size, **tenure** (contractual duration from disbursement to maturity), and collateral type—across both.

Bucket boundaries are constructed via three complementary methods: **decision trees** (recursive supervised splits maximizing default separation), **cluster analysis** (unsupervised algorithms such as $k$-means identifying homogeneous cohorts prior to overlaying default labels), and **documented expert judgment** (auditable domain rules).

Once buckets are defined, empirical $PD$ is computed over a fixed window (typically $12$ months) by tracking an **initial cohort**—the frozen set of active, non-defaulted borrowers in the bucket at Day $1$ (freezing prevents mid-year originations from inflating the denominator before a full observation window elapses):

> [!abstract] Definition: Empirical Bucket-Level PD
> Over a fixed observation period (typically one year), the empirical probability of default for a risk bucket is:
> $$
> PD_{\text{bucket}} = \frac{\text{Defaults}_{\text{bucket}}}{\text{Total Borrowers}_{\text{bucket}}}
> $$
> where $\text{Defaults}_{\text{bucket}}$ is the count of defaults from the initial cohort during the window and $\text{Total Borrowers}_{\text{bucket}}$ is the cohort size at window start.

Under the **inheritance mechanism**, any new applicant mapped into a bucket inherits $PD_{\text{bucket}}$ for pricing and ECL provisioning—valid only under stationarity (within-bucket homogeneity and stable macroeconomic conditions).

> [!example] Example: Empirical Bucket-Level PD Calculation
> A retail loan risk bucket contained $4{,}000$ borrowers at the start of the year. Over the course of the year, $80$ of these borrowers defaulted.
> 1. Calculate the empirical bucket-level $PD$.
> 2. Explain how this estimate is used for a new borrower assigned to the same bucket, and how further segmentation (for example, by salary or CIBIL score) refines risk pricing.

**Solution:**
1. Applying the empirical bucket-level $PD$ formula:
   $$
   PD_{\text{bucket}} = \frac{\text{Defaults}_{\text{bucket}}}{\text{Total Borrowers}_{\text{bucket}}} = \frac{80}{4{,}000} = 0.02 = 2\%
   $$
2. Via the inheritance mechanism, any newly originated borrower classified into this bucket receives a baseline $PD$ of $2\%$ for pricing and provisioning until migration, bucket redesign, or annual recalibration. However, if the $4{,}000$-borrower pool spans wide income or credit-score variation, $2\%$ is merely a blended average. Sub-segmenting by salary tiers or CIBIL bands (e.g., $<600$, $600\text{–}700$, $700\text{–}800$, $>800$) can uncover sub-tier defaults ranging from $4\%$ down to $0.25\%$, eliminating cross-subsidization and adverse selection. $\blacksquare$

### Homogeneity Testing and Multi-Dimensional Corporate Bucketing

Valid bucketing requires **within-bucket homogeneity** (comparable default risk within a grade) alongside between-bucket separation. If a bucket aggregates distinct risk subpopulations (**heterogeneity**), pooled pricing recreates adverse selection. In corporate books, homogeneity typically requires crossing multiple dimensions, such as industry sector and **leverage ratio** (**debt-to-assets**, i.e., total debt divided by total assets).

> [!example] Example: Multi-Dimensional Corporate Segmentation and Homogeneity Refinement
> 1. A corporate lender segments borrowers along two dimensions—industry sector and leverage ratio (debt-to-assets)—over a three-year observation period and observes three distinct profiles: low-leverage finance firms ($PD = 0.6\%$), medium-leverage manufacturing firms ($PD = 3\%$), and high-leverage retail firms ($PD = 15\%$). Why does this matrix outperform single-variable segmentation?
> 2. Separately, a lender maintains a broad "junior corporate borrower" bucket with an average observed default rate of $8\%$. Deeper analysis reveals that technology firms inside the bucket default at $12\%$, while manufacturing firms default at $5\%$. What problem does this reveal, and how should the lender fix it?

**Solution:**
1. Crossing industry sector with leverage captures the *interaction* between debt burden and cash-flow cyclicality/margins. A leverage ratio sustainable in diversified finance can be fatal in thin-margin retail. The two-dimensional matrix separates default risk across a $25$-fold span ($0.6\%$ to $15\%$) that neither variable captures in isolation.
2. The $8\%$ pooled average masks a $7$-percentage-point gap between junior technology firms ($12\%$) and junior manufacturing firms ($5\%$), indicating a failure of **within-bucket homogeneity**. Pooling them overprices manufacturing firms and underprices technology firms. The lender must split the pool into two homogeneous buckets—junior technology ($PD = 12\%$) and junior manufacturing ($PD = 5\%$)—restoring risk-accurate pricing and reserves. $\blacksquare$

### Implementation Workflow, Design Trade-Offs, and Pitfalls

Production risk bucketing follows a **seven-step implementation workflow** (often condensed in governance checklists into six pillars: define variables, validate homogeneity, ensure data sufficiency, document rules, monitor performance, and recalibrate continuously):
1. **Define bucket criteria** using predictive, domain-justified attributes.
2. **Establish a starting observation cohort** of active, non-defaulted accounts.
3. **Track the cohort** over the observation window (typically $1$ year) and count realized defaults.
4. **Calculate empirical $PD$** per bucket.
5. **Validate within-bucket homogeneity** and split heterogeneous pools.
6. **Apply bucket $PD$** to incoming applicants via the inheritance mechanism.
7. **Continuously monitor and recalibrate** estimates as portfolio composition and macro conditions evolve.

Two core design trade-offs govern bucket construction:
- **Granularity vs. Statistical Precision:** Analogous to the bias–variance trade-off, too few buckets (e.g., $2$) yield low sampling variance but high heterogeneity/bias; too many buckets (e.g., $50$) fragment the sample into small cells with high estimation variance. Banking practice typically targets **$8$ to $12$ risk buckets**.
- **Empirical Data vs. Expert Judgment:** Purely empirical bucketing is auditable and objective yet purely backward-looking; pure expert judgment adapts quickly to structural shifts yet lacks auditability. Industry practice uses a **hybrid approach**: anchoring baseline bucket $PD$s in empirical history while layering documented expert overlays for structural changes.

> [!warning] Three Classic Misconceptions in Risk Bucketing
> 1. **Treating Bucket $PD$ as Permanent:** Empirical bucket $PD$ reflects a specific economic regime and requires annual recalibration; prime mortgage buckets can triple during recessions.
> 2. **Single-Variable Bucketing:** Segmenting on one attribute (e.g., income alone) ignores repayment history and debt load; robust grades require multivariable profiles.
> 3. **Confusing Group Expectation with Individual Certainty:** Assigning an applicant to a $10\%$ $PD$ bucket does not mean the borrower will "default on $10\%$ of the loan"; default is binary ($0$ or $1$), whereas $10\%$ is the expected default frequency across the cohort (severity given default is $LGD$).

Discrete bucketing hits a dimensionality ceiling: crossing four predictors partitioned into five tiers yields $5^4 = 625$ sparse cells and introduces artificial pricing cliffs at bucket boundaries. To estimate smooth, individualized $PD$s conditioned on many continuous features simultaneously, we turn to parametric statistical models.

---

# 6.2 Statistical Approaches to PD Estimation

## Discriminant Analysis vs. Probabilistic Modelling

Overcoming the combinatorial sparsity and boundary discontinuities of manual buckets requires statistical models that map a multivariate feature vector $\mathbf{x} = (x_1, \dots, x_k)$ smoothly onto credit risk:

- **Discriminant Analysis (e.g., Altman Z-Score):** Computes a weighted linear combination of corporate accounting ratios and classifies firms against fixed score thresholds (e.g., scores above $\sim 1.86\text{–}2.0$ indicate financial soundness). However, discriminant analysis produces an unbounded **ordinal score** rather than a calibrated probability in $(0, 1)$, so it cannot enter $EL = PD \times EAD \times LGD$ directly without an auxiliary calibration mapping.
- **Probabilistic Models (Logit and Probit):** Fit cumulative distribution functions directly to binary default outcomes $Y \in \{0, 1\}$, yielding calibrated conditional default probabilities $P(Y = 1 \mid \mathbf{x}) \in (0, 1)$. **Logit** (logistic regression) applies the logistic CDF, yielding log-odds interpretations; **probit** applies the standard normal CDF $\Phi(\cdot)$, giving a similar S-shaped response with thinner tails (paralleling the Gaussian latent barrier in Merton's structural model).

Standard **Ordinary Least Squares (OLS)** linear regression is structurally unsuitable for binary default targets because a linear predictor $\mathbf{x}^\top\boldsymbol{\beta}$ is unbounded on $(-\infty, +\infty)$, producing invalid negative probabilities ($< 0$) for prime borrowers and probabilities exceeding $1$ ($> 100\%$) for distressed borrowers.

## Logistic Regression for PD Estimation

Logistic regression models the **odds of default**, $\frac{p}{1 - p} \in (0, +\infty)$, via its natural logarithm—the **log-odds** or **logit** spanning $(-\infty, +\infty)$—as a linear function of predictors, then inverts via the **logistic (sigmoid) function**.

> [!abstract] Definition: Logistic Regression PD Model
> Logistic regression models the **log-odds of default** linearly in features $x_1, \dots, x_k$ and maps the score to $p \in (0, 1)$ via the sigmoid function:
> $$
> \text{logit}(p) = \ln\left(\frac{p}{1 - p}\right) = \beta_0 + \beta_1 x_1 + \beta_2 x_2 + \dots + \beta_k x_k
> $$
> $$
> p = \frac{1}{1 + e^{-\text{logit}(p)}} = \frac{1}{1 + e^{-(\beta_0 + \beta_1 x_1 + \dots + \beta_k x_k)}}
> $$
> where $p = P(Y = 1 \mid x_1, \dots, x_k)$ is the predicted one-year $PD$, $\beta_0$ is the baseline intercept, and each $\beta_j$ measures the change in log-odds per unit increase in $x_j$ holding all other predictors fixed.

Key landmarks along the sigmoid S-curve are $\text{logit}(p) = 0 \implies p = 0.50$, $\text{logit}(p) = +3 \implies p \approx 0.95$, and $\text{logit}(p) = -3 \implies p \approx 0.05$. Because healthy commercial loan books typically exhibit annual default rates of $0.5\%$–$5\%$, most borrowers lie in the lower-left tail ($\text{logit}(p) \le -3$).

### Interpreting Coefficients, Estimation via MLE, and Non-Linear Probability Response

Corporate logistic models ingest financial-statement ratios (leverage, profitability), whereas retail models combine demographic and credit-behavior variables:
- **Debt-to-income (DTI) ratio:** Total recurring monthly debt payments divided by monthly income.
- **Credit utilization:** Fraction of available revolving credit limits currently drawn.
- **Delinquency count:** Count of prior late or missed payments on file.
- **Income and employment tenure:** Earnings capacity and continuous job duration.

Every coefficient sign is directly auditable: $\beta_j > 0$ raises log-odds (multiplying default odds by $e^{\beta_j} > 1$) and increases $PD$ (expected for DTI, utilization, and delinquencies); $\beta_j < 0$ lowers log-odds (multiplying default odds by $e^{\beta_j} < 1$) and decreases $PD$ (expected for income and employment tenure).

Parameters $\boldsymbol{\beta}$ are estimated via **Maximum Likelihood Estimation (MLE)** on historical binary cohorts. Unregularized MLE with an intercept guarantees that the average predicted $PD$ across the training sample matches the sample's realized overall default rate. Although the logit is linear in $x_j$, the sigmoid link implies $\frac{\partial p}{\partial x_j} = p(1 - p)\beta_j$, so marginal probability sensitivity varies across the risk spectrum.

> [!example] Example: Computing PD with Logistic Regression and Non-Linear Sensitivity
> A retail bank estimates a single-variable logistic regression PD model with intercept $\beta_0 = -3$ and coefficient $\beta_1 = 0.04$ on the borrower's debt-to-income ratio $x$ (expressed in percentage points).
> 1. Calculate the predicted $PD$ for an applicant with a debt-to-income ratio of $x = 50$.
> 2. Compare this applicant with **Borrower A** ($x = 30$), **Borrower B** ($x = 70$), and an applicant with $x = 25$. What does the comparison reveal about how logistic regression responds to changes in risk factors?

**Solution:**
1. For $x = 50$:
   $$
   \begin{aligned}
   \text{logit}(p) &= \beta_0 + \beta_1 x = -3 + 0.04(50) = -1 \\
   p &= \frac{1}{1 + e^{1}} \approx \frac{1}{3.718} \approx 0.269 \quad (26.9\%)
   \end{aligned}
   $$
2. Evaluating the remaining profiles:
   - **Borrower A ($x = 30$):** $\text{logit}(p_A) = -3 + 0.04(30) = -1.8 \implies p_A = \frac{1}{1 + e^{1.8}} \approx 0.142$ ($14.2\%$).
   - **Borrower B ($x = 70$):** $\text{logit}(p_B) = -3 + 0.04(70) = -0.2 \implies p_B = \frac{1}{1 + e^{0.2}} \approx 0.450$ ($45.0\%$).
   - **Low-DTI Applicant ($x = 25$):** $\text{logit}(p_{25}) = -3 + 0.04(25) = -2.0 \implies p_{25} = \frac{1}{1 + e^{2}} \approx 0.119$ ($\approx 12\%$).

   Both $20$-point increases ($30 \to 50$ and $50 \to 70$) add $+0.80$ to the logit, yet $PD$ rises by $+12.7$ percentage points ($14.2\% \to 26.9\%$) in the lower region versus $+18.1$ percentage points ($26.9\% \to 45.0\%$) near the middle. Because $\frac{\partial p}{\partial x} = p(1 - p)\beta_1$, marginal sensitivity peaks at $p = 0.50$ and tapers in the $0\%$ and $100\%$ tails. $\blacksquare$

### Production Deployment, Strengths, and Limitations

In an **automated loan origination system**, logistic regression scores applications in sub-millisecond latency and compares $p$ against a **credit policy threshold** (e.g., $8\%$): applicants below threshold are auto-approved and risk-priced, while those at or above are auto-declined or routed to **manual underwriting** by human credit officers. Out-of-sample discriminatory power is monitored via the **ROC curve (AUC)** and **Gini coefficient** (Section 6.3).

Logistic regression remains the industry benchmark because it is computationally lightweight, statistically well understood, transparent to regulators, and straightforward to audit for bias. Its structural limitation is imposing a **linear, additive, and monotonic** relationship in log-odds space: without explicit manual feature engineering, it cannot capture curved risk regions or multi-variable interactions, leading to underfitting on complex portfolios.

## Bayesian Approaches to PD Estimation

A distinct failure mode arises in data-sparse regimes—the **cold-start dilemma** (e.g., launching a new commercial fleet program or **fintech** microloan product with zero internal history) and **low-default portfolios (LDPs)** (e.g., sovereign or blue-chip corporate debt with zero or one default over many years).

Frequentist estimators (including standard MLE logistic regression) treat $PD$ as a fixed unknown parameter estimated strictly from historical frequencies, typically requiring **at least $50$ observed defaults** for stable estimation (at a $0.5\%$ default rate, $10{,}000$ loan-years are needed to collect $50$ defaults). With $0$–$2$ observed defaults, MLE collapses to degenerate $0\%$ estimates or unusable confidence intervals. Conversely, **unstructured expert judgment** lacks formal updating rules and fails regulatory auditability.

**Bayesian inference** resolves both limitations by operating in **belief space**, modeling $PD$ as a full probability distribution that systematically combines structured expert priors with incoming empirical data.

### Prior, Likelihood, Posterior, and Continuous Updating

A Bayesian credit risk model connects three components:
1. **Prior Distribution:** Encodes institutional benchmarks or structured expert beliefs prior to observing new data, with spread reflecting prior uncertainty.
2. **Likelihood:** Quantifies the probability of observed borrower evidence (e.g., late payments or clean repayment) under default versus non-default states.
3. **Posterior Distribution:** Combines prior and likelihood into an updated probability distribution for $PD$; as empirical observations accumulate, the posterior concentrates and shifts toward the data.

In ongoing operations, **today's posterior becomes tomorrow's prior**, enabling continuous sequential adaptation as each repayment cycle arrives. For discrete event updating, the mapping from prior to posterior is governed by **Bayes' Theorem**:

> [!theorem] Bayes' Theorem for Credit Risk PD Updating
> Given default event $A$ and observed evidence $B$, the posterior probability of default is:
> $$
> P(A \mid B) = \frac{P(B \mid A) \cdot P(A)}{P(B)}
> $$
> In credit risk notation:
> $$
> P(\text{Default} \mid \text{Evidence}) = \frac{P(\text{Evidence} \mid \text{Default}) \cdot P(\text{Default})}{P(\text{Evidence})}
> $$
> where the marginal evidence probability is computed via the **Law of Total Probability**:
> $$
> P(\text{Evidence}) = P(\text{Evidence} \mid \text{Default}) P(\text{Default}) + P(\text{Evidence} \mid \text{No Default}) P(\text{No Default})
> $$

The numerator captures the joint probability of true defaults exhibiting the signal ("true alarms"), while the denominator adds true alarms to non-defaulters exhibiting the signal ("false alarms").

> [!example] Example: Bayesian PD Update After Observing a Late Payment
> For a newly launched borrower segment, a bank establishes a prior probability of default of $P(\text{Default}) = 5\%$ (so $P(\text{No Default}) = 95\%$). Based on industry behavioral benchmarks, $70\%$ of borrowers who eventually default make an early late payment, so $P(\text{Late} \mid \text{Default}) = 70\%$, whereas only $10\%$ of non-defaulting borrowers pay late due to temporary cash-flow timing, so $P(\text{Late} \mid \text{No Default}) = 10\%$.
>
> Calculate the updated (posterior) probability of default for a borrower who makes a late payment, $P(\text{Default} \mid \text{Late})$.

**Solution:**
Compute the unconditional probability of a late payment via the Law of Total Probability:
$$
\begin{aligned}
P(\text{Late}) &= P(\text{Late} \mid \text{Default}) P(\text{Default}) + P(\text{Late} \mid \text{No Default}) P(\text{No Default}) \\
               &= (0.70 \times 0.05) + (0.10 \times 0.95) \\
               &= 0.035 + 0.095 = 0.13 \quad (13\%)
\end{aligned}
$$
Applying Bayes' Theorem:
$$
P(\text{Default} \mid \text{Late}) = \frac{0.035}{0.13} \approx 0.2692 \quad (26.9\%)
$$
Cohort verification across $1{,}000$ borrowers ($50$ defaulters, $950$ non-defaulters): $0.70 \times 50 = 35$ true-alarm late payers and $0.10 \times 950 = 95$ false-alarm late payers yield $130$ total late accounts, of which $\frac{35}{130} \approx 26.9\%$ default. Observing the late payment raises $PD$ more than fivefold ($5\% \to 26.9\%$), while the low $5\%$ base rate prevents base-rate neglect (which would erroneously equate $P(\text{Default} \mid \text{Late})$ with $P(\text{Late} \mid \text{Default}) = 70\%$). $\blacksquare$

Sequential Bayesian updating also governs portfolio-level **microlending** (small loans to micro-entrepreneurs or thin-file borrowers) across initial operating years.

> [!example] Example: Sequential Multi-Year Bayesian Updating for a New Microlending Product
> A bank launches a new microlending product with an initial expert prior $PD$ of $3.0\%$. Over the first three years of operation, the bank records the following empirical outcomes and performs annual Bayesian updates:
> - **Year $1$:** $0$ defaults out of $100$ loans $\longrightarrow$ posterior $PD$ updates to $2.5\%$.
> - **Year $2$:** $1$ default out of $200$ loans $\longrightarrow$ posterior $PD$ updates to $2.8\%$.
> - **Year $3$:** $2$ additional defaults out of $500$ loans $\longrightarrow$ posterior $PD$ updates to $3.2\%$.
>
> Explain the qualitative behavior of the $PD$ estimate and its uncertainty over this three-year horizon.

**Solution:**
In **Year $1$**, observing $0 / 100$ defaults nudges the $3.0\%$ prior down modestly to $2.5\%$; unlike a naive frequentist rate ($0 / 100 = 0\%$), the prior prevents falsely treating the product as risk-free. In **Years $2$ and $3$**, each year's posterior serves as the next year's prior, so newly observed defaults ($1 / 200$ and $2 / 500$) pull the posterior upward to $2.8\%$ and $3.2\%$. Across the three-year trajectory: (1) weight shifts progressively from the initial expert prior to accumulated empirical data, and (2) posterior **credible intervals narrow steadily** as sample size grows, yielding sharper statistical confidence. $\blacksquare$

### Frequentist vs. Bayesian Paradigms and Governance

Typical applications below include **SME portfolios** (loans to Small and Medium-sized Enterprises) and **stress testing** (evaluating portfolio resilience under severe hypothetical macroeconomic scenarios).

| Feature | Frequentist Approach (e.g., Standard Logistic Regression) | Bayesian Approach |
| :--- | :--- | :--- |
| **View of $PD$** | Fixed, unknown constant estimated from long-run frequencies | Probability distribution representing belief and uncertainty |
| **Data Reliance** | Purely empirical historical data (typically $\ge 50$ defaults) | Combines prior knowledge/expert judgment with empirical data |
| **Output Format** | Point estimate (with asymptotic confidence intervals) | Full posterior distribution quantifying parameter uncertainty |
| **Updating Mechanism** | Batch re-estimation on accumulated data | Continuous sequential updating (posterior $\to$ next prior) |
| **Best Use Cases** | Mature, data-rich retail and SME portfolios | Cold-start products, low-default portfolios (sovereign/specialized), stress testing |

While Bayesian models can be computationally heavier and sensitive to prior specification, formal governance turns subjective assumptions into auditable objects. Regulatory acceptance requires four disciplines: **documenting prior sources** (benchmarks or expert panels), **justifying likelihood assumptions**, running **prior sensitivity analyses** across plausible priors, and **backtesting posterior estimates** against realized defaults.

When a bank holds large historical datasets where default risk is governed by non-linear thresholds and multi-feature interactions rather than sparse-data constraints, linear log-odds hyperplanes underfit—motivating machine learning architectures.

---

# 6.3 Machine Learning Approaches, Model Comparison, and Governance

## Why Machine Learning for PD Estimation?

Logistic regression partitions feature space with a single linear hyperplane in log-odds, forcing predictors to act additively and monotonically. In practice, risk factors interact non-linearly: a high DTI ratio signals severe distress for an early-career borrower without savings yet modest risk for a late-career borrower with substantial liquid reserves.

Forcing a linear boundary across curved contours and interactions causes **systematic underfitting**, inflicting an asymmetric **double-sided financial penalty**:
- **False negatives (wrongly rejecting safe borrowers):** Forfeits low-risk interest revenue and market share.
- **False positives (wrongly approving risky borrowers):** Triggers severe principal losses—approving one $\$100{,}000$ loan that defaults at $45\%$ $LGD$ erases $\$45{,}000$, far exceeding the modest annual net margin earned on a performing loan of identical size.

**Machine learning (ML)** architectures (including kernel methods, tree ensembles such as Random Forests and **gradient-boosted decision trees**, and neural networks) relax linearity to capture complex feature-space geometry.

## Core Machine Learning Architectures for PD

### Support Vector Machines (SVM)

A **Support Vector Machine (SVM)** finds the separating hyperplane maximizing the **margin**—the geometric corridor width to the nearest boundary observations (**support vectors**). *(In banking, **margin** instead denotes either an interest-rate profit spread over funding cost or cash/equity collateral posted on a loan or derivative.)* Using **kernel functions** such as the **radial basis function (RBF)** implicitly maps features into higher dimensions to trace smooth non-linear boundaries. Because raw SVMs output signed hyperplane distances rather than probabilities in $(0, 1)$, generating $PD$ inputs for $EL$ requires an additional probability-calibration layer.

- **Strengths:** Effective in high-dimensional feature spaces; strong generalization via margin maximization.
- **Limitations:** Slow to train on large loan portfolios; unintuitive geometry, hindering regulatory explainability.

### Random Forests

A **Random Forest** trains an ensemble of decorrelated decision trees on bootstrapped borrower samples and random feature subsets at each split, partitioning feature space into **axis-aligned step-function rectangles** defined by threshold rules (e.g., $\text{credit utilization} > 75\%$ and $\text{employment tenure} < 2$ years). Predictions aggregate across trees via **majority vote** for discrete labels or **mean leaf probability** for continuous $PD$ (required for pricing, IFRS 9, and Basel IRB).

- **Strengths:** Captures interactions and non-linear thresholds natively; variance reduction across trees provides robustness to noisy or missing records on moderate-to-large datasets.
- **Limitations:** Less transparent than single trees or logistic scorecards; higher computational and maintenance footprint.

### Neural Networks

**Neural Networks** (including **Multi-Layer Perceptrons [MLPs]**) compose layers of weighted linear combinations and non-linear activations to learn fluid, continuous non-linear boundaries.

> [!abstract] Definition: Single Neural Network Neuron and Random Forest Aggregation
> 1. **Single Neuron Computation:** Given inputs $x_1, \dots, x_n$, weights $w_1, \dots, w_n$, and bias $b$, a sigmoid neuron computes:
>    $$
>    z = \sum_{i=1}^{n} w_i x_i + b, \qquad \hat{p} = \sigma(z) = \frac{1}{1 + e^{-z}}
>    $$
> 2. **Random Forest Ensemble Vote:** Across $M$ trees $T_1, \dots, T_M$, the ensemble classification aggregates via majority vote (or averages leaf probabilities for continuous $PD$):
>    $$
>    \hat{y}_{\text{RF}} = \operatorname{mode}\{T_1(x), T_2(x), \dots, T_M(x)\}
>    $$

- **Strengths:** High predictive accuracy on massive, high-frequency, or **alternative datasets** (e.g., mobile digital-wallet transaction logs and utility payments).
- **Limitations:** Severe black-box opacity; requires large labeled volumes to prevent overfitting; heavy tuning and infrastructure demands.

> [!example] Example: Single Neural Network Neuron Output and Random Forest Majority Vote
> 1. **Neural Network Neuron:** An applicant has normalized income $x_1 = 0.6$ and debt-to-income ratio $x_2 = 0.3$. A single neuron uses weights $w_1 = 0.8$ and $w_2 = 0.5$, a bias $b = -0.2$, and a sigmoid activation function. Compute the neuron's predicted probability of default.
> 2. **Random Forest Vote:** A five-tree Random Forest evaluates an applicant, and the individual trees predict: `Default`, `No Default`, `Default`, `Default`, `No Default`. Determine the ensemble's final classification.

**Solution:**
1. Computing the pre-activation score $z$ and sigmoid output $\hat{p}$:
   $$
   \begin{aligned}
   z &= w_1 x_1 + w_2 x_2 + b \\
     &= (0.8 \times 0.6) + (0.5 \times 0.3) - 0.2 = 0.48 + 0.15 - 0.2 = 0.43 \\
   \hat{p} &= \frac{1}{1 + e^{-0.43}} \approx \frac{1}{1 + 0.6505} \approx 0.606 \quad (60.6\%)
   \end{aligned}
   $$
   A standalone sigmoid neuron is algebraically identical to logistic regression; non-linearity emerges only across multi-layer compositions (where hidden-layer weights like $w_1 = 0.8 > 0$ on income may invert across downstream layers, driving opacity).
2. Tallying the five trees gives $3$ `Default` votes and $2$ `No Default` votes; taking the mode yields **`Default`** ($60\%$ vote share). $\blacksquare$

## Evaluating Discriminatory Power: ROC Curve, AUC, and the Gini Coefficient

Model comparison must be performed strictly on **out-of-sample holdout data** to prevent overfitting bias. Credit validation separates two orthogonal properties:
- **Discriminatory power:** Rank-ordering accuracy—whether actual defaulters systematically receive higher predicted $PD$s than non-defaulters.
- **Calibration:** Level accuracy—whether predicted $PD$ percentages match realized default frequencies (assessed via decile plots in Section 6.4; multiplying all $PD$s by $0.5$ leaves rank order and AUC unchanged while halving loss provisions).

The **Receiver Operating Characteristic (ROC) curve** plots the **True Positive Rate (TPR)** (fraction of actual defaulters flagged) against the **False Positive Rate (FPR)** (fraction of actual non-defaulters falsely flagged) across all thresholds. The **Area Under the ROC Curve (AUC)** spans $[0.5, 1.0]$ (random guessing to perfect separation) and equals the probability that a randomly drawn defaulter is scored higher than a randomly drawn non-defaulter. Credit committees rescale AUC to the **Gini coefficient** (adapted from Lorenz-curve concentration geometry, distinct from macroeconomic income inequality):

> [!abstract] Definition: Gini Coefficient from AUC
> The **Gini coefficient** rescales ROC $\text{AUC} \in [0.5, 1.0]$ onto $[0, 1]$:
> $$
> \text{Gini} = 2 \times \text{AUC} - 1
> $$
> $\text{Gini} = 0$ ($\text{AUC} = 0.5$) represents random guessing; $\text{Gini} \to 1$ ($\text{AUC} \to 1$) represents perfect separation. In credit scoring practice, $\text{Gini} \approx 0.50$ indicates reasonable-to-good separation, while values below $0.50$ indicate room for improvement.

> [!example] Example: Benchmarking Baseline vs. Challenger PD Models Using Gini
> A bank evaluates a baseline logistic regression PD model on a holdout dataset and records an $\text{AUC}$ of $0.75$. A more complex machine learning challenger model tested on the same holdout sample achieves an $\text{AUC}$ of $0.80$.
> 1. Calculate the Gini coefficient for both models.
> 2. Interpret the gain and explain the strategic trade-off management must weigh before switching models.

**Solution:**
1. Converting holdout $\text{AUC}$ to Gini:
   $$
   \begin{aligned}
   \text{Gini}_{\text{baseline}}   &= 2(0.75) - 1 = 0.50 \\
   \text{Gini}_{\text{challenger}} &= 2(0.80) - 1 = 0.60
   \end{aligned}
   $$
2. The baseline already meets the $0.50$ industry benchmark, while the challenger adds $+0.10$ Gini ($+0.05$ AUC). Before switching, management must weigh the incremental profit from improved risk separation against higher compute/maintenance costs, reduced transparency, and heavier regulatory validation and documentation overhead. $\blacksquare$

## Model Comparison, Strategic Trade-Offs, Hybrid Architectures, and Governance

No single $PD$ model family dominates every banking context; selection balances predictive accuracy, interpretability, data volume/quality, computational cost (including real-time scoring **latency**), and regulatory acceptance. (**SHAP** denotes a post-hoc feature attribution overlay defined below.)

| Model Family | Pattern Complexity | Data Requirements | Interpretability | Computational Cost | Typical Role in Credit Risk |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Logistic Regression** | Linear in log-odds; additive/monotonic | Moderate; clean structured data | **High** (transparent coefficients) | **Low** | Production baseline, Basel IRB capital, audited underwriting |
| **Bayesian PD Models** | Probabilistic belief updating | **Low / Sparse** | **High** (explicit priors & uncertainty) | Low to Moderate | Cold-start products, LDPs (sovereign/specialized), stress testing |
| **Support Vector Machine (SVM)** | Smooth curved boundaries (kernels) | Moderate to High; high-dimensional | **Low** | **High** (slow on large books) | High-dimensional benchmarks; challenger comparisons |
| **Random Forest** | Axis-aligned step partitions & interactions | Moderate to Large; robust to noise/missingness | **Moderate-Low** (improved via importance / SHAP) | Moderate to High | Industry ML compromise when paired with explainability overlays |
| **Neural Networks** | Deep, continuous non-linear representations | **Very High** | **Very Low** (black box) | **Very High** (tuning, hardware, latency) | Alternative/high-frequency data (e.g., emerging-market fintech scoring) |

Across all architectures, **data quality constrains performance as strongly as data volume**: corrupted balances, misrecorded default dates, or boom-only training samples invalidate complex and linear models alike.

### Why Regulatory Explainability and Fairness Are Non-Negotiable

Automated denials—such as rejecting an emergency corporate **credit line** (standby working-capital borrowing facility)—require concrete, defensible reasons acceptable to clients (such as a corporate **CFO**, Chief Financial Officer) and supervisors. Two mandates enforce explainability:
1. **Auditability and Adverse-Action Transparency:** Frameworks such as **Basel III** (global post-2008 capital and risk-governance accord) and **GDPR** (European Union data-protection regulation granting rights to explanations of automated decisions) require lenders to specify concrete drivers whenever taking an adverse action (denial, limit cut, or rate increase).
2. **Preventing Algorithmic Bias and Unfair Exclusion:** Unconstrained ML models trained on historical approvals can exploit proxies for **protected/discriminatory attributes** (race, religion, gender, region), automating illegal exclusion. Regulators forbid protected attributes and require traceable feature attribution.

Teams bridge ML accuracy and transparency using **post-hoc explainability overlays**: **variable importance scores** (global feature impact), **SHAP (SHapley Additive exPlanations)** (game-theoretic exact additive feature attributions per individual decision), and **LIME** (local linear surrogate approximations around an applicant). Institutional context governs the resulting trade-off: a **large European bank** under Basel III and GDPR pairs a **Random Forest with feature importance and SHAP** to capture interactions while preserving adverse-action explanations, whereas an **emerging-market fintech** scoring **unbanked borrowers** (citizens without formal bank or bureau history) via massive mobile transaction streams under lighter rules may deploy a **deep neural network** to maximize **financial inclusion**.

### Structured Selection, Purpose Alignment, and Hybrid Architectures

Model selection follows a **three-step decision framework**:
1. *Test for genuine non-linearity:* If log-odds relationships are approximately linear and additive, retain **Logistic Regression**.
2. *Assess data volume and quality:* Under severe sparsity (cold start / LDPs), use **Bayesian** methods; on moderate/noisy non-linear data, **Random Forests** generalize more reliably than deep neural networks.
3. *Apply regulatory explainability constraints:* Under strict supervisory mandates, exclude unassisted black-box networks in favor of **Logistic Regression** or **Random Forests with SHAP/LIME**.

Model priorities also vary by **business purpose** within the same bank:
- **Risk-Based Pricing:** Rewards granular borrower-level discrimination (subject to fair-lending law).
- **Provisioning (IFRS 9 / ECL):** Prioritizes **longitudinal stability** across quarterly reporting cycles to avoid volatile profit-and-loss swings.
- **Regulatory Capital (Basel IRB):** Enforces **conservative, well-documented, interpretable models** so solvency buffers cannot be understated via opaque parameters.

Banks combine statistical transparency and ML lift through three institutional patterns: **champion–challenger frameworks** (running an approved scorecard live as *champion* while scoring parallel *challenger* ML models silently), **ensemble blending** across model families, and **hybrid architectures** (using ML upstream to discover non-linear interactions and engineer features fed downstream into an auditable logistic scorecard).

### Model Governance and Lifecycle Monitoring

Macroeconomic shifts (recessions, inflation, rate hikes) alter the mapping from borrower attributes to default risk—a phenomenon known as **concept drift** in ML (e.g., a $30\%$ DTI manageable at low interest rates becomes distressed under rate hikes). Formal **model risk governance frameworks** such as **SR 11-7** (U.S. Federal Reserve Supervisory Letter $11\text{-}7$) mandate three continuous lifecycle safeguards:
- **Independent model validation** (by a team organizationally separate from model developers) and **conceptual soundness reviews**,
- **Ongoing longitudinal performance tracking** and **out-of-sample benchmarking** of discrimination and calibration, and
- **Predefined retraining and recalibration triggers** forcing intervention when drift thresholds are breached.

---

# 6.4 Applied Lab & Practical Workflows: PD Calibration and Five-Model Comparison

## Live Class Workflow: Logistic Regression, Feature Diagnostics, and Decile Calibration

The live retail walkthrough models binary `default_flag` ($1 =$ default, $0 =$ non-default) across **$8{,}000$ loan applicants** with a $17\%$ portfolio default rate and `default_flag` standard deviation $0.37$ ($\sqrt{0.17 \times 0.83} \approx 0.376$; synthetic teaching books use elevated default prevalence to expose diagnostic patterns).

Each record contains **eight origination features**: `age` ($21\text{–}70$ years), `monthly_income` ($30{,}000\text{–}287{,}000$), `existing_loans` ($1\text{–}7$ active loans), `credit_utilization` ($20\%\text{–}97\%$ of revolving limits drawn), `delinquencies_24m` ($0\text{–}5$ missed/late payments in $24$ months), `employment_years` (up to $35$ years), `loan_amount` (up to $431{,}000$), and `dti_ratio` (up to $31\%$).

End-to-end execution establishes three operational diagnostics:

1. **Inspect Feature Dispersion Before Fitting:** Reviewing summary statistics (`describe()`) identifies low-dispersion predictors. Variables tightly concentrated around one or two values (such as `existing_loans`, clustered at $1$–$2$) offer limited standalone separation compared with broadly dispersed features like `dti_ratio` and `employment_years`.
2. **Audit Coefficient Signs Against Domain Logic:** Multivariate logistic regression yields expected **positive coefficients** ($\beta_j > 0$) on `credit_utilization`, `delinquencies_24m`, and `existing_loans`, and expected **negative coefficients** ($\beta_j < 0$) on `employment_years`, `age`, and `monthly_income`. However, `dti_ratio` flips to a **counterintuitive negative sign** due to multicollinearity with `loan_amount`, `monthly_income`, and `credit_utilization`, while `loan_amount` sits near zero. Unexplained sign reversals fail SR 11-7 conceptual soundness and distort adverse-action notices. Iteratively dropping `dti_ratio` or `employment_years` shifts remaining coefficients and calibration even while out-of-sample AUROC hovers near $0.69$ ($\text{Gini} \approx 0.38 < 0.50$), signaling the need for richer predictors alongside domain-guided selection.
3. **Evaluate Calibration via Decile Analysis:** Because AUC/Gini measures only ranking, validation ranks borrowers by predicted $PD$, partitions them into **$10$ equal-sized deciles** (Decile $1 =$ lowest risk to Decile $10 =$ highest risk), and plots each decile's **average predicted $PD$** against its **realized default rate**:
   - Well-ordered scorecards display monotonically increasing realized default rates concentrating in Decile $10$.
   - The parametric sigmoid predicted-$PD$ curve ascends smoothly, whereas the empirical realized-rate curve climbs in a jagged, step-like path due to finite-sample variance.
   - Overlaying both curves exposes **localized miscalibration** invisible to portfolio-wide averages or global AUC—for instance, systematic over-prediction across Deciles $1\text{–}4$ indicates prime-borrower overpricing and adverse-selection risk.

## Experiential Learning Lab: Side-by-Side Comparison of Five PD Model Families

To overcome the $\text{Gini} \approx 0.38$ ceiling of basic origination variables, `Lab_PDModelComparison_FiveModels.ipynb` evaluates `pd_model_bureau_extended.csv` (**$9{,}000$ applicants**, **$12$ predictors**), augmenting the $8$ baseline features with **four credit bureau attributes**:
- `bureau_enquiries_6m`: Hard credit checks over the past $6$ months across all lenders (spikes signal liquidity-driven credit demand).
- `max_dpd_12m`: Maximum Days Past Due across all accounts in the past $12$ months (proximity to the $90$-DPD default trigger).
- `credit_vintage_years`: Age in years of the oldest bureau credit line (**credit vintage** in banking denotes credit-history seasoning or origination cohort).
- `num_active_trade_lines`: Count of open **trade lines** (active bureau facilities such as credit cards, mortgages, auto loans, or personal loans).

### Experimental Pipeline and Preprocessing Discipline

To prevent **data leakage** (which inflates holdout AUC and causes under-provisioning), all five models share one pipeline:
- **Stratified Train–Test Split:** $70\%$ train / $30\%$ test (`test_size=0.3`, `stratify=y`, `random_state=66`), preserving identical default prevalence across splits.
- **Leakage-Free Feature Scaling:** `StandardScaler` is fit strictly on `X_train` and applied to `X_test`, preventing large-scale features (`loan_amount`) from dominating fractional ratios (`dti_ratio`) for SVM, MLP, and L2-regularized models without leaking test statistics.

### The Five Compared Model Configurations

In scikit-learn's `LogisticRegression`, `C` denotes the *inverse* of L2 regularization strength; reducing `C` from `10.0` to `0.05` increases the quadratic penalty $200$-fold. Under Bayesian Maximum A Posteriori (MAP) equivalence, strong L2 regularization imposes a tight zero-centered **Gaussian prior** on $\boldsymbol{\beta}$, shrinking noisy estimates toward conservative values.

| Model Family | Implementation & Key Hyperparameters | Methodological Role in the Comparison |
| :--- | :--- | :--- |
| **1. Logistic Regression** | `LogisticRegression(max_iter=1000, C=10.0)` | Weakly regularized frequentist linear-log-odds baseline |
| **2. Bayesian-Style Logistic** | `LogisticRegression(max_iter=1000, C=0.05)` | Lightweight MAP proxy for a Bayesian $PD$ model via strong zero-centered Gaussian prior shrinkage |
| **3. SVM (RBF Kernel)** | `SVC(probability=True, kernel="rbf", C=1.0, gamma="scale")` | Non-linear maximum-margin RBF kernel classifier with probability calibration |
| **4. Random Forest** | `RandomForestClassifier(n_estimators=300, max_depth=6, random_state=66)` | Bagged ensemble of $300$ depth-capped trees capturing interactions while curbing overfitting |
| **5. Neural Network (MLP)** | `MLPClassifier(hidden_layer_sizes=(32, 16), alpha=1e-4, max_iter=1500, random_state=66)` | Two-hidden-layer MLP ($32 \to 16$ neurons) with light L2 weight decay |

### Evaluation Diagnostics and Analytical Insights

Each model outputs holdout probabilities via `predict_proba(X_test_s)[:, 1]`, evaluated through three diagnostics:
1. **Quantitative Leaderboard (AUC & Gini):** Holdout `roc_auc_score` and $\text{Gini} = 2 \times \text{AUC} - 1$.
2. **Overlayed ROC Curves:** Plots all five curves against the random diagonal ($y = x$) to inspect dominance across thresholds, particularly in the low-FPR regime critical for selective prime lending.
3. **Predicted PD Score Distribution Histograms:** Overlays normalized density histograms for actual **Non-Defaulters** (`actual == 0`) versus **Defaulters** (`actual == 1`), where sharper separation compresses overlap in the middle range.

> [!summary] Key Analytical Takeaways from the Five-Model Lab
> 1. **Visual Separation Mirrors AUC:** Smaller overlap between Non-Default and Default predicted-score density histograms corresponds directly to higher holdout ROC AUC and Gini.
> 2. **Computational Cost vs. Production Value (SVM Trade-Off):** Enabling `probability=True` on an RBF-kernel SVM adds internal cross-validation calibration atop quadratic kernel optimization, making it markedly slower to train; without a large AUC advantage, its banking role remains benchmarking rather than high-volume production.
> 3. **Regularization as a Conservative Bayesian Prior:** Comparing `C=0.05` against `C=10.0` demonstrates the bias–variance trade-off: strong L2 shrinkage yields simpler, conservative weights with virtually identical or slightly improved out-of-sample AUC.

This completes the $PD$ estimation pipeline (buckets, logistic/Bayesian inference, ML challengers, explainability, governance, and calibration). Week 7 addresses the remaining two factors of $EL = PD \times EAD \times LGD$: modeling Exposure at Default ($EAD$) via Credit Conversion Factors and Loan Equivalency Factors, and modeling Loss Given Default ($LGD$) across seniority, collateral, downturn stress, and Basel maturity adjustments.

---

# Skeleton Index

## 6.1 Foundations of Probability of Default (PD) Estimation

### Definition and Strategic Role of PD in Credit Risk

**Core Definition & Expected Loss**
- Define **default** in commercial banking (distinguishing principal, interest, and its overloaded meaning in computing), define **Probability of Default ($PD$)**, and state the conventional standardization horizon along with the institutional reasons for adopting it.
- Compare the volatility and estimation difficulty of $PD$ relative to $EAD$ and $LGD$, explaining what drives each component.
- State the **Expected Loss ($EL$)** formula, define each component (including how $LGD$ relates to the recovery rate $R$, collateral liquidation, and bankruptcy proceedings), and analyze how $EL$ scales with shifts in $PD$.
- Explain the mechanisms linking $PD$ to three core banking functions: risk-based loan pricing (incorporating cost of funds and operational expenses), forward-looking **Expected Credit Loss (ECL)** provisioning under **IFRS 9** (distinguishing loan-loss provisions from accounting profit), and regulatory capital planning under the **Basel** **Internal Ratings-Based (IRB)** approach (distinguishing capital cushions from provisions).
- Contrast the business and portfolio consequences of systematically overestimating versus underestimating $PD$.
- **Worked Example (Single-Loan Expected Loss and PD Sensitivity):** A commercial bank originates a corporate mortgage with an exposure at default ($EAD$) of $\$1{,}000{,}000$. The risk department estimates the borrower's annual probability of default ($PD$) at $2\%$. If the borrower defaults, the bank expects to recover $55\%$ of the outstanding balance. (1) Calculate the expected loss ($EL$) on this loan and interpret what it means for a single loan versus a large portfolio. (2) Determine how the expected loss changes if a recession raises $PD$ to $3\%$, or if improved credit conditions lower $PD$ to $1\%$.
- Define the exposure-weighted average $PD$ of a portfolio and explain how portfolio-level $EL$ is aggregated across risk tiers (and state the definition of a lakh).
- **Worked Example (Multi-Tier Portfolio Expected Loss and Risk Concentration):** A bank manages a portfolio of $1{,}000$ small business loans, each with an exposure at default ($EAD$) of $500{,}000$ ($5\text{ lakh}$) and a loss given default ($LGD$) of $50\%$. Based on financial strength, the portfolio is segmented into three risk tiers: **Tier A** ($300$ borrowers with $PD = 0.5\%$), **Tier B** ($500$ borrowers with $PD = 2.0\%$), and **Tier C** ($200$ borrowers with $PD = 5.0\%$). Compute the expected loss for each tier, the total portfolio expected loss, Tier C's share of total expected loss, and the portfolio exposure-weighted average $PD$.

**Point-in-Time (PIT) vs. Through-the-Cycle (TTC) PD**
- Contrast **Point-in-Time (PIT) $PD$** and **Through-the-Cycle (TTC) $PD$** across economic sensitivity, behavior across the business cycle, response to cyclical downturns versus structural decline, and primary banking applications.
- Trace the macroeconomic feedback mechanism (**procyclicality**) that explains regulators' preference between PIT and TTC $PD$ for setting mandatory capital buffers.

**Retail vs. Corporate PD, Data Sources, and Dynamic Monitoring**
- Compare **retail exposures** and **corporate exposures** across workflow standardization, $EAD$ and $LGD$ predictability (explaining **term loans** and how a **loan-to-value [LTV] cap** creates an equity cushion), data sources (including **credit bureau scores** such as CIBIL, financial statements, market data, and external ratings), and the operational centrality of $PD$ modelling.
- Define **leverage** in corporate finance (contrasting it with its overloaded meaning in linear regression) and explain why corporate analysts inspect **cash flow ratios** separately from accounting profit.
- Explain how qualitative external credit ratings from agencies such as Moody's, S&P, and CRISIL are mapped to quantitative $PD$ estimates, and account for why global-scale ratings and domestic national-scale ratings yield different historical default rates for the same letter grade.
- Define **bond yield**, **risk-free rate**, **yield/credit spread** (contrasting *spread* with statistical dispersion), **basis points ($\text{bps}$)**, **hazard rate**, **survival probability**, and **cumulative default probability**, and write the reduced-form approximations linking spread, recovery rate, hazard rate, survival probability, and multi-year cumulative $PD$.
- Contrast the reduced-form (hazard-rate), structural (Merton), and rating-implied corporate $PD$ approaches illustrated by the **Kaveri Steels** comparison, compare market-implied $PD$s against real-world historical rating default rates, and explain the economic drivers behind any divergence.
- Explain why $PD$, $EAD$, and $LGD$ are dynamic rather than static after **loan sanction**, distinguish a **corporate cash-credit facility** from a fixed term loan, identify the early warning signals monitored prior to the formal past-due default trigger (including **Special Mention Account [SMA]** classifications, cheque bounces, and declining account turnover), and describe how banks respond operationally (repricing and limit tightening).

**Common Misconceptions, Estimation Challenges, and Model Validation**
- Distinguish between **Probability of Default ($PD$)** (*ex-ante*) and the **realized default rate** (*ex-post*).
- Analyze the core practical challenges in $PD$ estimation: **low-default portfolios (LDPs)** (such as sovereign and top-tier corporate lending), **economic cycle distortion** (and the role of conservative adjustments), and the trade-off between model accuracy and regulatory interpretability.
- Explain the purpose, methodology, and potential regulatory consequences of annual $PD$ model validation and **backtesting** on holdout samples.

### Risk Segmentation and Bucketing

**Motivation & Core Definitions**
- Explain the two-sided **adverse selection** failure that arises when a lender prices a mixed portfolio of **prime** and **subprime** borrowers using a single pooled average $PD$.
- Distinguish between **risk segmentation** and **risk bucketing**.
- Identify common segmentation variables for retail and corporate portfolios (including loan **tenure**) and describe the statistical and qualitative methods used to construct bucket boundaries (decision trees, unsupervised cluster analysis prior to overlaying default labels, and documented expert judgment).

**Empirical Bucket-Level PD & Homogeneity**
- Define an **initial cohort** (explaining why it is frozen at window start), state the formula for **empirical bucket-level $PD$**, explain the **inheritance mechanism** for scoring new applicants, and state the key assumptions required for it to hold.
- **Worked Example (Empirical Bucket-Level PD Calculation):** A retail loan risk bucket contained $4{,}000$ borrowers at the start of the year. Over the course of the year, $80$ of these borrowers defaulted. (1) Calculate the empirical bucket-level $PD$. (2) Explain how this estimate is used for a new borrower assigned to the same bucket, and how further segmentation (for example, by salary or CIBIL score) refines risk pricing.
- Define **within-bucket homogeneity** and explain the pricing distortion caused by statistical heterogeneity inside a risk grade, including the role of combining industry sector with leverage (**debt-to-assets ratio**).
- **Worked Example (Multi-Dimensional Corporate Segmentation and Homogeneity Refinement):** (1) A corporate lender segments borrowers along two dimensions—industry sector and leverage ratio (debt-to-assets)—over a three-year observation period and observes three distinct profiles: low-leverage finance firms ($PD = 0.6\%$), medium-leverage manufacturing firms ($PD = 3\%$), and high-leverage retail firms ($PD = 15\%$). Why does this matrix outperform single-variable segmentation? (2) Separately, a lender maintains a broad "junior corporate borrower" bucket with an average observed default rate of $8\%$. Deeper analysis reveals that technology firms inside the bucket default at $12\%$, while manufacturing firms default at $5\%$. What problem does this reveal, and how should the lender fix it?

**Implementation Workflow, Design Trade-Offs, and Pitfalls**
- Outline the end-to-end operational workflow (and condensed governance blueprint) for building, validating, deploying, and maintaining a risk bucketing system.
- Analyze the trade-off between **bucket granularity** and **statistical precision** (connecting it to the bias–variance trade-off), state the consequences of having too few versus too many buckets, and recall the typical industry range for bucket count.
- Compare purely empirical bucketing, purely expert-judgment bucketing, and the **hybrid approach**.
- Identify and refute the classic misconceptions surrounding risk bucketing and bucket-level $PD$.

## 6.2 Statistical Approaches to PD Estimation

### Discriminant Analysis vs. Probabilistic Modelling

**Foundations of Statistical Credit Models**
- Contrast **discriminant analysis** models (such as the **Altman Z-Score**, noting the nature of its output and classification cutoff) with **probabilistic models** (**logit** and **probit**, contrasting the cumulative distribution functions they apply) in terms of usability within the Expected Loss framework.
- Evaluate the structural suitability of **Ordinary Least Squares (OLS)** linear regression for modelling binary default outcomes.

### Logistic Regression for PD Estimation

**Mathematical Formulation & Estimation**
- Define **odds of default** and **log-odds (logit)**, and write the two-stage mathematical formulation of the **logistic regression $PD$ model** (both the linear logit equation and the logistic/sigmoid mapping), defining every variable and parameter.
- Sketch the geometry of the logistic **S-curve**, evaluate its key logit landmarks, note where typical low-default banking portfolios lie along the curve, and analyze how marginal sensitivity of predicted $PD$ varies across probability regions.
- Define typical retail predictors used in logistic scorecards (**debt-to-income [DTI] ratio**, **credit utilization**, **delinquency count**, income, and **employment tenure**), and explain how to interpret the sign and magnitude of the intercept and predictor coefficients (in terms of both log-odds and odds).
- Explain how **Maximum Likelihood Estimation (MLE)** estimates logistic regression coefficients from historical binary default cohorts, and state the aggregate portfolio-average prediction property of unregularized MLE with an intercept.
- **Worked Example (Computing PD with Logistic Regression and Non-Linear Sensitivity):** A retail bank estimates a single-variable logistic regression PD model with intercept $\beta_0 = -3$ and coefficient $\beta_1 = 0.04$ on the borrower's debt-to-income ratio $x$ (expressed in percentage points). (1) Calculate the predicted $PD$ for an applicant with a debt-to-income ratio of $x = 50$. (2) Compare this applicant with **Borrower A** ($x = 30$), **Borrower B** ($x = 70$), and an applicant with $x = 25$. What does the comparison reveal about how logistic regression responds to changes in risk factors?

**Production Deployment, Strengths, and Limitations**
- Explain how logistic regression operates inside an **automated loan origination system** using a **credit policy threshold** and routing to **manual underwriting**, and identify the standard metrics used to monitor out-of-sample discriminatory power.
- Evaluate the primary strengths and structural assumptions (linearity, additivity, and monotonicity in log-odds) of logistic regression as a credit scoring benchmark.

### Bayesian Approaches to PD Estimation

**Motivation, Ingredients, and Updating Mechanics**
- Explain the **cold-start dilemma** (e.g., new product launches or **fintech** segments) and the **low-default portfolio** challenge, recalling the typical minimum default volume needed for frequentist stability, and evaluate why both frequentist models and unstructured expert judgment break down under sparse data.
- Define **belief space** and the three core components of Bayesian inference (**prior distribution**, **likelihood**, and **posterior distribution**), explaining how the continuous sequential updating cycle incorporates fresh repayment records and how uncertainty evolves with incoming evidence.
- State **Bayes' Theorem** and the **Law of Total Probability** in credit risk notation, interpreting the numerator and both terms of the denominator conceptually (true alarms versus false alarms).
- **Worked Example (Bayesian PD Update After Observing a Late Payment):** For a newly launched borrower segment, a bank establishes a prior probability of default of $P(\text{Default}) = 5\%$ (so $P(\text{No Default}) = 95\%$). Based on industry behavioral benchmarks, $70\%$ of borrowers who eventually default make an early late payment, so $P(\text{Late} \mid \text{Default}) = 70\%$, whereas only $10\%$ of non-defaulting borrowers pay late due to temporary cash-flow timing, so $P(\text{Late} \mid \text{No Default}) = 10\%$. Calculate the updated (posterior) probability of default for a borrower who makes a late payment, $P(\text{Default} \mid \text{Late})$, verify the result intuitively using a cohort of $1{,}000$ borrowers, and explain the role of base-rate neglect.
- **Worked Example (Sequential Multi-Year Bayesian Updating for a New Microlending Product):** A bank launches a new microlending product with an initial expert prior $PD$ of $3.0\%$. Over the first three years of operation, the bank records the following empirical outcomes and performs annual Bayesian updates: **Year $1$** ($0$ defaults out of $100$ loans $\longrightarrow$ posterior $PD$ updates to $2.5\%$), **Year $2$** ($1$ default out of $200$ loans $\longrightarrow$ posterior $PD$ updates to $2.8\%$), and **Year $3$** ($2$ additional defaults out of $500$ loans $\longrightarrow$ posterior $PD$ updates to $3.2\%$). Explain the qualitative behavior of the $PD$ estimate and its uncertainty over this three-year horizon.

**Frequentist vs. Bayesian Paradigms and Governance**
- Contrast the **frequentist** and **Bayesian** paradigms across interpretation of $PD$, data reliance, output format, updating mechanism, and best-fit credit risk use cases (defining **SME portfolios** and **stress testing**).
- Respond to common criticisms regarding subjectivity, computation, and explainability of Bayesian $PD$ models, and enumerate the core governance practices required for regulatory acceptance.

## 6.3 Machine Learning Approaches, Model Comparison, and Governance

### Why Machine Learning for PD Estimation?

**Non-Linearity and Underfitting**
- Explain how multi-variable borrower interactions and curved boundaries lead linear log-odds models into **systematic underfitting**, and analyze the resulting asymmetric, double-sided financial penalty on a bank's profit-and-loss statement.

### Core Machine Learning Architectures for PD

**Support Vector Machines, Random Forests, and Neural Networks**
- Explain how **Support Vector Machines (SVMs)** separate defaulters via maximum-margin hyperplanes, **support vectors**, and **kernel functions** (such as **RBF**); distinguish the SVM meaning of **margin** from its overloaded meanings in banking; note the extra calibration requirement for producing $PD$s; and evaluate SVM strengths and limitations.
- Explain how **Random Forests** build and aggregate an ensemble of decision trees, describe the geometry of their partitions in feature space, distinguish majority-vote classification from averaged tree probabilities in a banking context, and evaluate Random Forest strengths and limitations.
- Explain the layered architecture and boundary geometry of **Neural Networks** (including **MLPs** and their use of alternative datasets such as mobile transaction logs), write the defining equations for a single sigmoid neuron and for Random Forest majority-vote aggregation (defining every symbol), and evaluate Neural Network strengths and limitations.
- **Worked Example (Single Neural Network Neuron Output and Random Forest Majority Vote):** (1) **Neural Network Neuron:** An applicant has normalized income $x_1 = 0.6$ and debt-to-income ratio $x_2 = 0.3$. A single neuron uses weights $w_1 = 0.8$ and $w_2 = 0.5$, a bias $b = -0.2$, and a sigmoid activation function. Compute the neuron's predicted probability of default. (2) **Random Forest Vote:** A five-tree Random Forest evaluates an applicant, and the individual trees predict: `Default`, `No Default`, `Default`, `Default`, `No Default`. Determine the ensemble's final classification.

### Evaluating Discriminatory Power: ROC Curve, AUC, and the Gini Coefficient

**Out-of-Sample Discrimination Metrics**
- Explain why $PD$ model comparison must be performed on **out-of-sample holdout data**, and distinguish clearly between **discriminatory power** and **calibration** in credit risk modelling.
- Define the **Receiver Operating Characteristic (ROC) curve** (translating **True Positive Rate [TPR]** and **False Positive Rate [FPR]** into credit-risk outcomes) and state the range and probabilistic interpretation of **Area Under the ROC Curve (AUC)**.
- Distinguish the credit-scoring **Gini coefficient** from its overloaded macroeconomic meaning, state the formula converting **AUC** to **Gini**, interpret the endpoints of the scale, and state the practical credit-scoring benchmark separating adequate separation from models needing improvement.
- **Worked Example (Benchmarking Baseline vs. Challenger PD Models Using Gini):** A bank evaluates a baseline logistic regression PD model on a holdout dataset and records an $\text{AUC}$ of $0.75$. A more complex machine learning challenger model tested on the same holdout sample achieves an $\text{AUC}$ of $0.80$. (1) Calculate the Gini coefficient for both models. (2) Interpret the gain and explain the strategic trade-off management must weigh before switching models.

### Model Comparison, Strategic Trade-Offs, Hybrid Architectures, and Governance

**Comparative Trade-Offs & Regulatory Explainability**
- Compare Logistic Regression, Bayesian $PD$ models, SVMs, Random Forests, and Neural Networks across pattern complexity, data requirements, interpretability, computational cost (including scoring **latency**), and typical credit risk role, and comment on the importance of data quality relative to data volume.
- Explain the two core institutional imperatives requiring explainability in automated credit underwriting (illustrated by denying a corporate emergency **credit line**): auditability and **adverse-action transparency** under regimes such as **Basel III** and **GDPR**, and preventing **algorithmic bias** and unfair exclusion of protected groups.
- Differentiate the major post-hoc explainability overlays (**variable importance scores**, **SHAP**, and **LIME**), and contrast how regulatory environment shapes architecture choice for a large regulated European bank versus an emerging-market fintech scoring **unbanked borrowers** for **financial inclusion**.

**Structured Selection, Purpose Alignment, and Hybrid Architectures**
- Outline the structured sequential decision framework for selecting a $PD$ model family based on interaction structure, data characteristics, and regulatory constraints.
- Align model-family priorities with specific banking business purposes: **risk-based pricing**, **provisioning (IFRS 9 / ECL)**, and **regulatory capital (Basel IRB)**.
- Contrast three institutional patterns for combining statistical and ML models: **champion–challenger frameworks**, **ensemble blending**, and **hybrid architectures**.

**Model Governance and Lifecycle Monitoring**
- Define **concept drift** in credit portfolios, explain how macroeconomic shocks induce it, identify the purpose of formal model risk governance frameworks such as **SR 11-7**, and list the ongoing lifecycle safeguards they require.

## 6.4 Applied Lab & Practical Workflows: PD Calibration and Five-Model Comparison

### Live Class Workflow: Logistic Regression, Feature Diagnostics, and Decile Calibration

**Diagnostics & Calibration**
- Identify the typical retail origination variables used in the live logistic regression workflow and explain why inspecting feature dispersion (`describe()`) is a critical first step prior to model fitting.
- Explain how to audit multivariate logistic regression coefficient signs against domain logic, discuss why counterintuitive sign reversals can arise statistically, evaluate their validation implications, and explain why domain expertise must guide iterative feature selection alongside global metrics.
- Describe **decile calibration analysis** (how borrowers are sorted, grouped, and plotted), contrast the shapes of the parametric predicted $PD$ curve and the empirical realized default rate curve, and explain what localized diagnostic flaws decile plots reveal that global AUC/Gini and portfolio-wide averages miss.

### Experiential Learning Lab: Side-by-Side Comparison of Five PD Model Families

**Five-Model Experimental Setup & Insights**
- Define the four additional **credit bureau** features introduced in the extended five-model comparison lab (`bureau_enquiries_6m`, `max_dpd_12m`, `credit_vintage_years` including the banking meaning of **vintage**, and `num_active_trade_lines` including **trade line**) and explain the credit-risk signal captured by each.
- Describe the leakage-free preprocessing pipeline used to compare the five $PD$ model families—explaining the role of a **stratified train–test split** and fitting `StandardScaler` strictly on the training split—and explain why data leakage is hazardous in credit validation.
- Summarize the methodological role of each of the five compared model families (weakly regularized logistic regression, strongly L2-regularized Bayesian-style logistic regression, RBF-kernel SVM with probability calibration, depth-capped Random Forest, and multi-layer perceptron [MLP]).
- Describe how **overlayed ROC curves** (including focusing on low false-positive regimes) and **predicted $PD$ score distribution histograms** (for non-defaulters versus defaulters) complement a quantitative AUC/Gini leaderboard.
- Evaluate the three core analytical takeaways from the five-model comparison: the link between histogram overlap and AUC/Gini, the computational runtime trade-off of probability-calibrated kernel SVMs (and why enabling probability outputs slows training), and the Bayesian MAP interpretation and bias–variance trade-off of strong versus weak L2 regularization in logistic regression.
