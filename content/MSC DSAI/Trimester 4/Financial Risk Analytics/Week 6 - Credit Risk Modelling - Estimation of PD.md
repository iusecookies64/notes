# 6.1 Foundations of Probability of Default (PD) Estimation

## Definition and Strategic Role of PD in Credit Risk

Imagine you are a senior risk officer at a commercial bank that has just agreed to lend $\$1{,}000{,}000$ to a corporate borrower—or perhaps you are managing a logistics loan book when a sudden maritime port strike stalls dozens of borrowers overnight. Before the ink dries on a new contract, or the moment a systemic shock hits, one central question governs the bank's survival: *how much money should we expect to lose?* Answering that question rigorously requires moving away from guesswork and into quantitative credit risk modelling, where everything begins with the **Probability of Default (PD)**.

> [!abstract] Definition: Probability of Default (PD)
> **Probability of Default ($PD$)** is the likelihood that a borrower will fail to meet their debt obligations within a specified time horizon, conventionally expressed as a percentage over a **one-year ($12$-month) period**.

Why do commercial banks standardize around a $12$-month horizon? Because a one-year window aligns cleanly with annual financial reporting cycles and gives risk managers a consistent yardstick for comparing vastly different loan products and portfolios. More importantly, unlike the other components of credit loss—which are heavily shaped by loan structuring and collateral agreements—$PD$ is a direct reflection of the borrower's underlying financial health. That makes it the single most volatile, sensitive, and challenging credit risk parameter to estimate.

To see exactly how $PD$ drives institutional decision-making, we plug it into the foundational credit loss equation:

> [!abstract] Definition: Expected Loss (EL)
> **Expected Loss ($EL$)** is the mathematical average credit loss a lender expects to incur over a given time horizon, computed as the product of three risk drivers:
> $$
> EL = PD \times EAD \times LGD
> $$
> where:
> - $PD$ is the **Probability of Default** (how likely default is to occur),
> - $EAD$ is the **Exposure at Default** (the total amount owed at the moment default occurs), and
> - $LGD = 1 - R$ is the **Loss Given Default** (the proportion of the exposure not recovered through collateral liquidation or bankruptcy proceedings, with $R$ denoting the recovery rate).

In plain terms, this equation separates credit risk into three intuitive questions: *how often* will default happen ($PD$), *how much* is on the line when it happens ($EAD$), and *how severe* will the unrecovered loss be ($LGD$)? Notice that $EL$ is a linear function of all three inputs. If $EAD$ and $LGD$ are relatively anchored by the product structure and collateral cushions (as is common in standardized loans), even a modest percentage-point error in $PD$ scales $EL$ directly and cascades through every downstream banking function:

1. **Risk-Based Pricing and Market Competitiveness:** Expected loss is built directly into the interest rate a lender charges, alongside the cost of funds and operational expenses. If your $PD$ model is overly conservative, you overestimate $EL$, overprice loans, and drive away high-quality borrowers to sharper competitors. If your $PD$ model is overly optimistic, you underprice loans, attract high-risk borrowers who find your cheap rates irresistible, accumulate toxic credit risk, and suffer uncompensated losses.
2. **Expected Credit Loss (ECL) Provisioning:** Modern accounting frameworks such as **IFRS 9** rely directly on $PD$ estimates to compute forward-looking loss provisions.
3. **Regulatory Capital Planning:** Under the **Basel** framework—specifically the **Internal Ratings-Based (IRB)** approaches—banks are required to estimate their own $PD$ parameters, validate and backtest them regularly, and meet strict supervisory minimum standards to compute capital reserves.

Let us make the Expected Loss formula and its sensitivity to $PD$ concrete through two worked examples.

> [!example] Example: Single-Loan Expected Loss and PD Sensitivity
> A commercial bank originates a corporate mortgage with an exposure at default ($EAD$) of $\$1{,}000{,}000$. The risk department estimates the borrower's annual probability of default ($PD$) at $2\%$. If the borrower defaults, the bank expects to recover $55\%$ of the outstanding balance.
> 1. Calculate the expected loss ($EL$) on this loan.
> 2. Determine how the expected loss changes if a recession raises $PD$ to $3\%$, or if improved credit conditions lower $PD$ to $1\%$.

**Solution:**
First, we translate the expected recovery rate $R = 55\%$ into the Loss Given Default:

$$
LGD = 1 - R = 1 - 0.55 = 0.45 \quad (45\%)
$$

Now we combine $PD = 0.02$, $EAD = \$1{,}000{,}000$, and $LGD = 0.45$ in the Expected Loss formula:

$$
\begin{aligned}
EL &= PD \times EAD \times LGD \\
   &= 0.02 \times \$1{,}000{,}000 \times 0.45 \\
   &= \$20{,}000 \times 0.45 \\
   &= \$9{,}000
\end{aligned}
$$

Think carefully about what this $\$9{,}000$ figure represents. In reality, this single borrower will either repay in full (producing $\$0$ loss) or default and trigger a loss near $\$450{,}000$. The $\$9{,}000$ is a *statistical average*: across a large portfolio of identical loans, the average loss per loan converges to $\$9{,}000$, which is why the bank must provision for it on average.

Next, observe how linearly sensitive $EL$ is to shifts in $PD$ while $EAD$ and $LGD$ stay fixed:

$$
\begin{aligned}
EL_{\text{recession}} &= 0.03 \times \$1{,}000{,}000 \times 0.45 = \$13{,}500 \\
EL_{\text{improved}}  &= 0.01 \times \$1{,}000{,}000 \times 0.45 = \$4{,}500
\end{aligned}
$$

A mere one-percentage-point shift in $PD$ swings the required expected loss reserve by $50\%$ in either direction—demonstrating why $PD$ accuracy sits at the center of credit risk management. $\blacksquare$

In practice, banks rarely evaluate a single loan in isolation; they manage portfolios containing thousands of exposures segmented into risk tiers. Calculating portfolio expected loss and an exposure-weighted average $PD$ reveals how risk concentrates in the riskiest segments.

> [!example] Example: Multi-Tier Portfolio Expected Loss and Risk Concentration
> A bank manages a portfolio of $1{,}000$ small business loans, each with an exposure at default ($EAD$) of $500{,}000$ ($5\text{ lakh}$) and a loss given default ($LGD$) of $50\%$. Based on financial strength, the portfolio is segmented into three risk tiers:
> - **Tier A:** $300$ borrowers with $PD = 0.5\%$
> - **Tier B:** $500$ borrowers with $PD = 2.0\%$
> - **Tier C:** $200$ borrowers with $PD = 5.0\%$
>
> Compute the expected loss for each tier, the total portfolio expected loss, Tier C's share of total expected loss, and the portfolio exposure-weighted average $PD$.

**Solution:**
Since each loan carries an exposure of $500{,}000$ and an $LGD$ of $50\%$, the loss severity per defaulting borrower is $EAD \times LGD = 500{,}000 \times 0.50 = 250{,}000$. We compute the expected loss for each tier by multiplying its borrower count, its tier $PD$, and the per-borrower loss severity:

$$
\begin{aligned}
EL_A &= 300 \times 0.005 \times 250{,}000 = 375{,}000 \\
EL_B &= 500 \times 0.020 \times 250{,}000 = 2{,}500{,}000 \\
EL_C &= 200 \times 0.050 \times 250{,}000 = 2{,}500{,}000
\end{aligned}
$$

Summing across all three tiers gives the total portfolio expected loss:

$$
EL_{\text{total}} = 375{,}000 + 2{,}500{,}000 + 2{,}500{,}000 = 5{,}375{,}000
$$

Now notice the striking risk concentration: Tier C accounts for only $200 / 1{,}000 = 20\%$ of the borrowers, yet it generates

$$
\frac{EL_C}{EL_{\text{total}}} = \frac{2{,}500{,}000}{5{,}375{,}000} \approx 46.5\% \quad (\text{nearly } 47\%)
$$

of the entire portfolio's expected loss! Finally, because every borrower has the same exposure ($500{,}000$), weighting each tier's $PD$ by its exposure share is equivalent to weighting by its share of borrowers:

$$
\begin{aligned}
\overline{PD}_{\text{portfolio}} &= \frac{300(0.5\%) + 500(2.0\%) + 200(5.0\%)}{1{,}000} \\
&= \frac{1.5 + 10.0 + 10.0}{1{,}000} = \frac{21.5}{1{,}000} = 2.15\%
\end{aligned}
$$

Senior management can track this $2.15\%$ portfolio-level weighted average $PD$ as a high-level summary metric while monitoring Tier C closely as the primary driver of loss exposure. $\blacksquare$

### Point-in-Time (PIT) vs. Through-the-Cycle (TTC) PD

Even once we agree on a one-year horizon, a subtle conceptual question arises: *should our $PD$ reflect today's economic weather, or the long-run climate?* Banks intentionally maintain two distinct estimation frameworks because different decisions demand different sensitivities to the business cycle.

| Dimension | Point-in-Time (PIT) PD | Through-the-Cycle (TTC) PD |
| :--- | :--- | :--- |
| **Intuitive Analogy** | **Weather forecast** | **Climate average** |
| **Economic Sensitivity** | Incorporates current macroeconomic conditions (unemployment, GDP growth) and current borrower health | Smooths out short-term macroeconomic expansions and recessions |
| **Behavior Over Time** | Highly cyclical and volatile; spikes in downturns and drops in booms | Stable and slow-moving; shifts only when structural changes occur in the borrower's business model |
| **Primary Applications** | Loan pricing, real-time credit approval decisions, and forward-looking provisioning | Regulatory capital computation and long-term capital planning under Basel frameworks |

Why do regulators strongly favor TTC $PD$ for capital requirements? Imagine what would happen if capital buffers were tied to volatile PIT $PD$ estimates: the moment a recession arrived, PIT $PD$ would surge, regulatory capital requirements would spike simultaneously, and banks would be forced to slash lending precisely when the economy needs credit most. Maintaining both lenses lets banks price current stress accurately with PIT $PD$ while preserving systemic stability with TTC $PD$.

### Retail vs. Corporate PD, Data Sources, and Dynamic Monitoring

Although $PD$ carries the same formal definition across every loan book, its operational character differs sharply between **retail exposures** and **corporate exposures**, and between **borrower-level** and **portfolio-level** perspectives.

In **retail lending** (such as housing loans or personal loans), workflows are highly standardized and structured across geographies. Because loan structures are uniform, $EAD$ on a term loan is well defined at every point in time, and $LGD$ can be estimated stably from historical collateral values (for example, imposing an $80\%$–$90\%$ loan-to-value cap creates a built-in equity cushion). Consequently, controlling and predicting $PD$ is the single most decisive lever in retail credit risk management. Retail models draw on credit bureau scores (such as CIBIL scores), income, debt ratios, demographic attributes, and behavioral repayment patterns, typically mapped directly to default probabilities via statistical scorecards.

In **corporate lending**, by contrast, every large exposure is customized and requires independent scrutiny. Not only is $PD$ unique to the firm, but $EAD$ and $LGD$ are idiosyncratic too—and all three interact with industry business cycles, seasonal revenue swings, and sector-specific regulatory pressures. Corporate $PD$ estimation draws on financial statements (leverage, profitability, cash flow ratios), market data, and external credit ratings from agencies such as Moody's, Standard & Poor's, or CRISIL. Mapping qualitative credit ratings to empirical historical default frequencies (for instance, mapping a $\text{BBB}$ rating to an annual $PD$ of $0.5\%$, or looking up Moody's historical $\text{BBB}$ rate of $0.17\%$ versus CRISIL's India-specific $\text{BBB}$ rate of $3.30\%$) bridges qualitative judgment and quantitative risk measurement.

> [!note] Connecting Market-Implied, Structural, and Rating-Implied PD Estimates
> Different credit risk frameworks can produce markedly different $PD$ estimates for the exact same corporate borrower—a tension illustrated in the **Kaveri Steels** comparison bridging reduced-form, structural, and rating-based approaches:
> - **Reduced-Form (Hazard Rate) Model (*when* default occurs):** Approximates the hazard rate as $\lambda = \frac{s}{1 - R}$, where $s$ is the bond yield spread over the risk-free rate and $1 - R$ is the loss rate, giving survival probability $S(T) = e^{-\lambda T}$ and cumulative default probability $PD(T) = 1 - e^{-\lambda T}$. For a spread of $s = 8\% - 5\% = 3\%$ ($300\text{ bps}$) and recovery rate $R = 40\%$ ($LGD = 60\%$), $\lambda = \frac{0.03}{0.60} = 5\%$ per year, yielding a $1$-year $PD = 1 - e^{-0.05} \approx 4.88\%$ and a $5$-year $PD = 1 - e^{-0.25} \approx 22.12\%$.
> - **Structural (Merton) Model (*why* default occurs):** Treats equity as a call option on firm assets with debt as the strike price, yielding an option-implied $PD$ of $6.66\%$.
> - **Credit Rating Benchmarks:** Historical agency default rates for the $\text{BBB}$ grade sit at $0.17\%$ (Moody's) and $3.30\%$ (CRISIL).
>
> Notice that market-implied hazard rates typically exceed real-world historical default rates because bond spreads compensate investors for broader risk premia beyond pure expected default. Relying blindly on an overly optimistic $0.17\%$ rate when true default risk is closer to $4.88\%$ leaves a lender severely under-prepared for losses.

Crucially, $PD$, $EAD$, and $LGD$ are **never static** over the life of a loan. While they are treated as fixed inputs at the moment of loan sanction to set initial pricing and limits, borrower risk evolves continuously. For a corporate cash-credit facility, banks monitor **early warning signals** well before the formal $90$-day default trigger—watching for Special Mention Account (SMA) classifications, cheque bounces, or declining account turnover—and reassess financial statements periodically (quarterly or annually) to reprice facilities or tighten limits when $EL$ shifts.

### Common Misconceptions, Estimation Challenges, and Model Validation

One of the most frequent conceptual mistakes in credit risk is conflating **Probability of Default** with the **Realized Default Rate**. A realized default rate is an *ex-post* historical fact—it tells you what fraction of borrowers actually defaulted last year. $PD$, on the other hand, is an *ex-ante* forecast made before outcomes are known. Even a perfectly calibrated $PD$ model will diverge from realized defaults in any single year due to macroeconomic shocks or pure randomness.

Beyond that conceptual trap, risk modellers confront three persistent practical hurdles:
- **Low-Default Portfolios (LDPs):** In sovereign lending or top-tier large corporate banking, defaults are extremely rare, leaving sparse historical data on which standard statistical models struggle to fit reliable estimates.
- **Economic Cycle Distortion:** A model trained solely on data from an economic boom will systematically underestimate default risk when a recession strikes, necessitating conservative adjustments.
- **Accuracy vs. Regulatory Interpretability:** Increasing model complexity to capture subtle risk patterns can jeopardize transparency and regulatory approval.

To keep models trustworthy despite these challenges, banks are required to perform **annual model validation and backtesting** on holdout samples, comparing predicted $PD$ values against actual realized default rates. If a model consistently forecasts a $1\%$ default rate while $3\%$ of borrowers actually default, it is systematically underestimating risk—prompting regulators to reject the model and mandate higher capital reserves.

## Risk Segmentation and Bucketing

Suppose you manage a retail lending portfolio of $10{,}000$ diverse customers: some earn $\$300{,}000$ annually with spotless $800$ credit scores (true $PD \approx 1\%$), while others earn $\$20{,}000$ with missed payments and $500$ credit scores (true $PD \approx 25\%$). What happens if you take a shortcut and price the entire portfolio using a single pooled average $PD$ of $5\%$?

You trigger a classic, two-sided **adverse selection failure**:
- **Overpricing Prime Borrowers:** Charging a $5\%$-$PD$ interest rate to a $1\%$-$PD$ customer makes your loan uncompetitive. Your safest, most profitable borrowers walk away to competitors offering fair risk-based rates.
- **Underpricing High-Risk Borrowers:** Charging that same $5\%$-$PD$ rate to a $25\%$-$PD$ customer hands them an underpriced bargain. High-risk borrowers eagerly accept and flood your loan book, generating massive, uncompensated defaults that erode capital.

To escape this one-size-fits-all trap, lenders organize chaotic borrower populations into structured, homogeneous risk groups through **risk segmentation** and **risk bucketing**. Although frequently used interchangeably, they represent two distinct stages in credit risk architecture:

> [!abstract] Definition: Risk Segmentation vs. Risk Bucketing
> - **Risk Segmentation** is the *analytical process* of identifying which borrower characteristics (e.g., income, credit score, industry sector, leverage) are statistically meaningful predictors of default risk—analogous to deciding *how* to sort your files.
> - **Risk Bucketing** is the *operational translation* of those segments into discrete, labeled risk grades or pools (e.g., Prime through High Risk), where each bucket represents a homogeneous level of default risk—analogous to the physical *folders* into which sorted files are placed.

### Segmentation Variables, Statistical Methods, and Empirical Bucket PD

How do lenders draw objective, reproducible boundaries in feature space (say, mapping annual income against credit score) instead of relying on arbitrary lines? They select domain-relevant segmentation variables—**industry sector, geography, and leverage** for corporates; **income, CIBIL/credit score, credit history, and repayment behavior** for retail borrowers; plus **loan size, tenure, and collateral type**—and partition them using **decision trees** (splitting on key risk drivers), **cluster analysis** (such as $k$-means clustering, which uncovers natural homogeneous groupings and strong discriminatory features even before default labels are overlaid), and **documented expert judgment**.

Once borrowers are grouped into discrete buckets, each bucket receives a reusable empirical risk estimate directly from its historical default experience:

> [!abstract] Definition: Empirical Bucket-Level PD
> Over a fixed observation period (typically one year), the empirical probability of default for a risk bucket is the ratio of observed defaults to the initial cohort size in that bucket:
> $$
> PD_{\text{bucket}} = \frac{\text{Defaults}_{\text{bucket}}}{\text{Total Borrowers}_{\text{bucket}}}
> $$

Why is this ratio so powerful operationally? Because of the **inheritance mechanism**: whenever a new applicant arrives, you evaluate their characteristics, place them into the matching bucket, and assign them that bucket's empirical $PD$ for immediate, objective pricing and provisioning. Note the underlying assumption here—historical performance projects cleanly into the future *only as long as the bucket remains homogeneous and macroeconomic conditions do not shift dramatically*.

> [!example] Example: Empirical Bucket-Level PD Calculation
> A retail loan risk bucket contained $4{,}000$ borrowers at the start of the year. Over the course of the year, $80$ of these borrowers defaulted.
> 1. Calculate the empirical bucket-level $PD$.
> 2. Explain how this estimate is used for a new borrower assigned to the same bucket, and how further segmentation (for example, by salary or CIBIL score) refines risk pricing.

**Solution:**
Applying the empirical bucket-level $PD$ formula directly:

$$
PD_{\text{bucket}} = \frac{\text{Defaults}_{\text{bucket}}}{\text{Total Borrowers}_{\text{bucket}}} = \frac{80}{4{,}000} = 0.02 = 2\%
$$

Every new applicant matching this bucket's risk profile initially inherits a $PD$ of $2\%$ for loan pricing and provisioning, until either the bucket definition changes or fresh performance data triggers recalibration.

However, if those $4{,}000$ borrowers span wide differences in income or credit scores, the $2\%$ figure is only an aggregate average. Segmenting them further into ordered salary tiers or CIBIL bands (e.g., $<600$, $600\text{–}700$, $700\text{–}800$, and $>800$) might reveal that the lowest-income tier defaults at $4\%$ while the highest-income tier defaults at just $0.25\%$—allowing the bank to price each tier far more accurately. $\blacksquare$

### Homogeneity Testing and Multi-Dimensional Corporate Bucketing

A bucket is only statistically sound if it exhibits **within-bucket homogeneity**: borrowers inside the same grade should share similar default behavior. Excess variation inside a bucket silently brings back mispricing.

> [!example] Example: Multi-Dimensional Corporate Segmentation and Homogeneity Refinement
> 1. A corporate lender segments borrowers along two dimensions—industry sector and leverage ratio (debt-to-assets)—over a three-year observation period and observes three distinct profiles: low-leverage finance firms ($PD = 0.6\%$), medium-leverage manufacturing firms ($PD = 3\%$), and high-leverage retail firms ($PD = 15\%$). Why does this matrix outperform single-variable segmentation?
> 2. Separately, a lender maintains a broad "junior corporate borrower" bucket with an average observed default rate of $8\%$. Deeper analysis reveals that technology firms inside the bucket default at $12\%$, while manufacturing firms default at $5\%$. What problem does this reveal, and how should the lender fix it?

**Solution:**
1. Combining industry sector and leverage into a two-dimensional risk matrix captures the joint risk profile of a corporate borrower far better than either variable alone—a firm's debt load behaves very differently depending on the stability and cyclicality of its sector, explaining the sharp separation from $0.6\%$ to $15\%$.
2. The wide gap between $12\%$ (technology) and $5\%$ (manufacturing) inside a single $8\%$ bucket proves that the bucket is **statistically heterogeneous**. Keeping them pooled means overpricing manufacturing borrowers and underpricing technology borrowers. Splitting the junior bucket into two refined sub-buckets (technology at $12\%$ $PD$ and manufacturing at $5\%$ $PD$) restores homogeneity and aligns assigned $PD$s with reality. $\blacksquare$

### Implementation Workflow, Design Trade-Offs, and Pitfalls

Building and maintaining a regulator-approved bucketing system follows a disciplined **seven-step workflow**:
1. **Define bucket criteria** using statistically predictive borrower characteristics.
2. **Establish a starting observation cohort** for each bucket.
3. **Track the cohort** over the observation window (typically one year) and count default events.
4. **Calculate empirical $PD$** for each bucket.
5. **Validate within-bucket homogeneity** to ensure borrowers behave similarly.
6. **Apply the bucket $PD$** to new matching applicants for pricing and provisioning.
7. **Continuously monitor and recalibrate** estimates as economic conditions evolve.

*(In day-to-day governance, risk teams condense this into a six-step blueprint: define variables, validate homogeneity, ensure data sufficiency, document rules, monitor performance, and recalibrate continuously.)*

When architecting buckets, two structural trade-offs demand careful judgment:
- **Granularity vs. Statistical Precision:** Creating too few buckets (say, just "Prime" and "Subprime") yields large, stable counts but highly heterogeneous pools that hide crucial risk differences. Creating too many buckets (say, $50$ grades) fragments the dataset so severely that a single default causes wild, unstable swings in estimated $PD$. Industry practice typically targets an optimal middle ground of **$8$ to $12$ risk buckets**, balancing clear risk differentiation against statistical reliability.
- **Empirical Data vs. Expert Judgment:** Purely empirical bucketing is objective and auditable, yet blind to emerging structural shifts absent from historical data. Pure expert judgment is subjective, inconsistent, and impossible to audit reliably. The industry gold standard is a **hybrid approach**: anchor the baseline $PD$ in empirical history, then apply a structured, documented expert review to adjust for forward-looking shifts.

> [!warning] Three Classic Misconceptions in Risk Bucketing
> 1. **Treating Bucket $PD$ as Permanent:** A bucket's $PD$ reflects a specific economic environment. A prime mortgage bucket with a $0.5\%$ $PD$ in a booming economy can jump to $1.5\%$ during a severe recession when unemployment climbs and property values drop. Skipping annual recalibration leads to severe downturn underpricing.
> 2. **Single-Variable Bucketing:** Grouping borrowers on one metric alone—like annual income—is dangerous; a high-income borrower with a terrible payment history remains highly risky. Sound buckets require multivariable profiles.
> 3. **Confusing Group Expectation with Individual Certainty:** A $10\%$ bucket $PD$ does not mean an individual borrower will "default $10\%$." Every individual either defaults or pays; the probability is a portfolio-level statistical expectation used to manage aggregate expected loss.

---

# 6.2 Statistical Approaches to PD Estimation

## Discriminant Analysis vs. Probabilistic Modelling

Risk bucketing organizes borrowers into discrete pools, but how do we move from manual buckets to continuous, multivariate statistical models that estimate a tailored $PD$ for every individual applicant? Historically, statistical credit risk modelling evolved along two broad tracks:

- **Discriminant Analysis (e.g., Altman Z-Score):** Combines specific financial attributes of a corporate borrower into a composite score with classification cutoffs—for instance, a score above roughly $1.86\text{–}2.0$ flags a financially sound company unlikely to default, while a score below signals high default distress. Discriminant models separate groups cleanly, yet they output an ordinal score rather than a direct probability.
- **Probabilistic Models (Logit and Probit):** Fit a probability distribution directly to binary default outcomes ($Y \in \{0, 1\}$, where $1$ denotes default and $0$ denotes non-default) to produce a calibrated probability of default conditional on borrower characteristics.

You might wonder: *why not just run standard Ordinary Least Squares (OLS) linear regression on the $0/1$ default flag?* Because a straight line extends indefinitely in both directions without boundaries. At the extremes of a real loan book, OLS fails catastrophically: for exceptionally safe borrowers it can predict impossible negative default probabilities (like $-20\%$), while for deeply distressed borrowers it can predict probabilities above $100\%$ (like $120\%$). Such nonsensical numbers cannot be plugged into expected loss equations or pricing engines. We need a curve that remains linear in its internal scoring logic while smoothly bending to stay strictly inside $(0, 1)$. That requirement leads directly to **Logistic Regression**.

## Logistic Regression for PD Estimation

Logistic regression is the foundational workhorse of credit scoring and the universal regulatory benchmark against which more advanced models are judged. It solves the boundedness problem through an elegant **two-stage transformation**.

> [!abstract] Definition: Logistic Regression PD Model
> Logistic regression models the **log-odds of default** (called the **logit**) as a linear combination of borrower characteristics $x_1, x_2, \dots, x_k$, and then maps that unbounded score into a probability $p \in (0, 1)$ via the **logistic (sigmoid) function**:
> $$
> \text{logit}(p) = \ln\left(\frac{p}{1 - p}\right) = \beta_0 + \beta_1 x_1 + \beta_2 x_2 + \dots + \beta_k x_k
> $$
> $$
> p = \frac{1}{1 + e^{-\text{logit}(p)}} = \frac{1}{1 + e^{-(\beta_0 + \beta_1 x_1 + \dots + \beta_k x_k)}}
> $$
> where $\beta_0$ is the baseline intercept and each coefficient $\beta_j$ measures the change in the log-odds of default for a one-unit increase in predictor $x_j$.

Geometrically, plotting $p$ against the raw logit score (from $-\infty$ to $+\infty$) traces a smooth, symmetrical **S-curve** that asymptotically approaches $0$ on the left and $1$ on the right. Three handy numerical landmarks anchor your intuition on this curve:
- When $\text{logit}(p) = 0$, the predicted default probability is exactly $p = 0.50$ ($50\%$).
- When $\text{logit}(p) = +3$, $p = \frac{1}{1 + e^{-3}} \approx 0.95$ ($95\%$).
- When $\text{logit}(p) = -3$, $p = \frac{1}{1 + e^{3}} \approx 0.05$ ($5\%$).

### Interpreting Coefficients, Estimation via MLE, and Non-Linear Probability Response

Model inputs span financial ratios (such as leverage and profitability) for corporate borrowers and demographic or behavioral metrics (such as debt-to-income ratio, credit utilization, delinquency count, income, and employment tenure) for retail borrowers. The sign of every coefficient tells an immediate, auditable risk story:
- **Positive coefficient ($\beta_j > 0$):** Increasing $x_j$ raises the log-odds and increases predicted default risk (e.g., higher debt-to-income ratio or more prior delinquencies).
- **Negative coefficient ($\beta_j < 0$):** Increasing $x_j$ lowers the log-odds and decreases predicted default risk (e.g., longer employment history or higher stable income).

Unlike linear regression's least-squares minimization, logistic regression estimates $\beta_0, \beta_1, \dots, \beta_k$ via **Maximum Likelihood Estimation (MLE)**. MLE searches over historical records of borrower profiles and observed default outcomes to find the exact parameter values that maximize the probability of observing the actual sequence of historical defaults and non-defaults.

Even though the logit is linear in the predictors, the sigmoid function makes the final predicted **probability non-linear** with respect to the inputs—a property that shows up vividly in the worked example below.

> [!example] Example: Computing PD with Logistic Regression and Non-Linear Sensitivity
> A retail bank estimates a single-variable logistic regression PD model with intercept $\beta_0 = -3$ and coefficient $\beta_1 = 0.04$ on the borrower's debt-to-income ratio $x$ (expressed in percentage points).
> 1. Calculate the predicted $PD$ for an applicant with a debt-to-income ratio of $x = 50$.
> 2. Compare this applicant with **Borrower A** ($x = 30$), **Borrower B** ($x = 70$), and an applicant with $x = 25$. What does the comparison reveal about how logistic regression responds to changes in risk factors?

**Solution:**
1. For the applicant with $x = 50$, we first compute the linear logit score and then apply the logistic transformation:
   $$
   \begin{aligned}
   \text{logit}(p) &= \beta_0 + \beta_1 x = -3 + 0.04(50) = -3 + 2 = -1 \\
   p &= \frac{1}{1 + e^{-(-1)}} = \frac{1}{1 + e^{1}} \approx \frac{1}{1 + 2.718} = \frac{1}{3.718} \approx 0.269 \quad (26.9\%)
   \end{aligned}
   $$
   Thus, this applicant carries an estimated one-year probability of default of approximately $26.9\%$.

2. Repeating the two-stage calculation for the comparison profiles:
   - **Borrower A ($x = 30$):**
     $$
     \text{logit}(p_A) = -3 + 0.04(30) = -1.8 \implies p_A = \frac{1}{1 + e^{1.8}} \approx \frac{1}{1 + 6.050} \approx 0.142 \quad (14.2\%)
     $$
   - **Borrower B ($x = 70$):**
     $$
     \text{logit}(p_B) = -3 + 0.04(70) = -0.2 \implies p_B = \frac{1}{1 + e^{0.2}} \approx \frac{1}{1 + 1.221} \approx 0.450 \quad (45.0\%)
     $$
   - **Low-DTI Applicant ($x = 25$):**
     $$
     \text{logit}(p_{25}) = -3 + 0.04(25) = -2.0 \implies p_{25} = \frac{1}{1 + e^{2}} \approx \frac{1}{1 + 7.389} \approx 0.119 \quad (\approx 12\%)
     $$

Look at the change in $PD$ across equal $20$-point jumps in debt-to-income ratio: moving from $x = 30$ to $x = 50$ raises $PD$ by $+12.7$ percentage points ($14.2\% \to 26.9\%$), whereas the identical $20$-point increase from $x = 50$ to $x = 70$ raises $PD$ by $+18.1$ percentage points ($26.9\% \to 45.0\%$). This highlights a fundamental property of logistic regression: predicted probability is **most sensitive near the steep middle of the S-curve ($p \approx 50\%$)** and progressively flattens out near the $0\%$ and $100\%$ tails. $\blacksquare$

### Production Deployment, Strengths, and Limitations

In automated loan origination systems, logistic regression runs in real time: an applicant submits financial details, the engine computes $p$ instantaneously, and if $p$ falls below a predetermined credit policy threshold (for example, $8\%$), the loan is auto-approved; otherwise, it is declined or routed to manual underwriting. Out-of-sample discriminatory performance is tracked via the **ROC curve (AUC)** and the **Gini coefficient**.

Logistic regression remains the industry's favorite baseline because it is computationally lightweight, mathematically well understood, transparent to federal auditors and business stakeholders, and makes discriminatory bias easy to inspect and eliminate. Its primary limitation is structural: it assumes a **linear, additive, and monotonic relationship** between predictor variables and the log-odds of default. When credit risk depends on intricate non-linear interactions across features, plain logistic regression underfits and lags behind machine learning models.

## Bayesian Approaches to PD Estimation

Now consider a completely different problem—the **cold-start dilemma**. Suppose a lender launches a brand-new credit line for electric short-haul trucking fleets or a novel fintech microloan segment where historical default data is completely empty. Or consider a sovereign or specialized corporate lending portfolio where defaults are so rare that years pass with zero defaults.

Traditional **frequentist** models (including standard logistic regression) treat $PD$ as a fixed, unknown constant estimated purely from observed historical frequencies. In practice, a frequentist model typically needs **at least $50$ observed defaults** to achieve statistical stability. Feed sparse data into a frequentist engine, and parameter estimates break down into wildly wide, unusable confidence intervals. On the other hand, falling back on unstructured expert judgment—a senior credit officer simply declaring "let's assume a $5\%$ default rate"—is an opaque, subjective guess that cannot be updated systematically as data arrives and crumbles under regulatory scrutiny.

**Bayesian inference** resolves this exact tension by operating in **belief space**: rather than estimating a single fixed point number, it represents our knowledge about $PD$ as a probability distribution and mathematically fuses expert judgment with incoming empirical evidence.

### Prior, Likelihood, Posterior, and Continuous Updating

Every Bayesian credit risk model rests on three interacting components:
1. **Prior Distribution:** Formalizes existing knowledge, comparable-product benchmarks, or expert judgment *before* observing new data. Crucially, the spread (width) of the prior distribution encodes our exact level of uncertainty—a wide curve says "our best guess is $5\%$, but many other values remain plausible."
2. **Likelihood ("Voice of the Data"):** Quantifies how probable the newly observed borrower behavior (such as a late payment or a clean repayment cycle) would be under default versus non-default. The ratio of these conditional likelihoods determines how forcefully the new evidence shifts our belief.
3. **Posterior Distribution:** Combines the prior and likelihood to yield our updated belief about $PD$. As informative evidence arrives, the posterior curve shifts toward the data and becomes taller and narrower—reflecting higher confidence and reduced uncertainty.

What makes Bayesian modelling uniquely agile in banking is its **continuous learning cycle**: once next month's or next year's repayment records arrive, **today's posterior naturally becomes tomorrow's prior**. The model adapts continuously to evolving borrower behavior and macroeconomic regimes without ever requiring a full from-scratch rebuild.

> [!theorem] Bayes' Theorem for Credit Risk PD Updating
> Given an event of interest $A$ (borrower default) and observed evidence $B$ (such as a late payment), the posterior probability of default is given by **Bayes' Theorem**:
> $$
> P(A \mid B) = \frac{P(B \mid A) \cdot P(A)}{P(B)}
> $$
> Written explicitly in credit risk terms:
> $$
> P(\text{Default} \mid \text{Evidence}) = \frac{P(\text{Evidence} \mid \text{Default}) \cdot P(\text{Default})}{P(\text{Evidence})}
> $$
> where the overall probability of the evidence is computed via the **Law of Total Probability**:
> $$
> P(\text{Evidence}) = P(\text{Evidence} \mid \text{Default}) P(\text{Default}) + P(\text{Evidence} \mid \text{No Default}) P(\text{No Default})
> $$

Let us trace how powerfully a single piece of behavioral evidence updates a prior belief using both the exact formula and a concrete population count view.

> [!example] Example: Bayesian PD Update After Observing a Late Payment
> For a newly launched borrower segment, a bank establishes a prior probability of default of $P(\text{Default}) = 5\%$ (so $P(\text{No Default}) = 95\%$). Based on industry behavioral benchmarks, $70\%$ of borrowers who eventually default make an early late payment, so $P(\text{Late} \mid \text{Default}) = 70\%$, whereas only $10\%$ of non-defaulting borrowers pay late due to temporary cash-flow timing, so $P(\text{Late} \mid \text{No Default}) = 10\%$.
>
> Calculate the updated (posterior) probability of default for a borrower who makes a late payment, $P(\text{Default} \mid \text{Late})$.

**Solution:**
First, we calculate the overall probability of observing a late payment across the portfolio using the Law of Total Probability:

$$
\begin{aligned}
P(\text{Late}) &= P(\text{Late} \mid \text{Default}) P(\text{Default}) + P(\text{Late} \mid \text{No Default}) P(\text{No Default}) \\
               &= (0.70 \times 0.05) + (0.10 \times 0.95) \\
               &= 0.035 + 0.095 = 0.13 \quad (13\%)
\end{aligned}
$$

Next, we substitute the joint probability of defaulting and paying late ($0.035$) and the total probability of paying late ($0.13$) into Bayes' Theorem:

$$
P(\text{Default} \mid \text{Late}) = \frac{0.035}{0.13} \approx 0.2692 \quad (26.9\%)
$$

To verify this intuitively with concrete counts, picture a cohort of $1{,}000$ borrowers: $50$ eventually default (of whom $35$ pay late and $15$ pay on time) and $950$ do not default (of whom $95$ pay late and $855$ pay on time). In total, $35 + 95 = 130$ borrowers pay late, and $35$ of those $130$ default—giving $\frac{35}{130} \approx 26.9\%$. Observing a single strongly diagnostic late payment causes the estimated $PD$ to surge more than fivefold, from a $5\%$ prior to $26.9\%$. $\blacksquare$

Over multi-year product lifecycles, sequential updating gracefully transitions a portfolio from expert-driven estimation to data-driven estimation.

> [!example] Example: Sequential Multi-Year Bayesian Updating for a New Microlending Product
> A bank launches a new microlending product with an initial expert prior $PD$ of $3.0\%$. Over the first three years of operation, the bank records the following empirical outcomes and performs annual Bayesian updates:
> - **Year 1:** $0$ defaults out of $100$ loans $\longrightarrow$ posterior $PD$ updates to $2.5\%$.
> - **Year 2:** $1$ default out of $200$ loans $\longrightarrow$ posterior $PD$ updates to $2.8\%$.
> - **Year 3:** $2$ additional defaults out of $500$ loans $\longrightarrow$ posterior $PD$ updates to $3.2\%$.
>
> Explain the qualitative behavior of the $PD$ estimate and its uncertainty over this three-year horizon.

**Solution:**
In Year 1, seeing zero defaults in $100$ loans nudges the estimate downward from $3.0\%$ to $2.5\%$, yet the prior prevents the model from recklessly dropping $PD$ to $0\%$ on a small sample. As fresh defaults emerge in Years 2 and 3 ($1$ in $200$, then $2$ more in $500$), each year's posterior serves as the next year's prior, pulling the estimate upward toward $2.8\%$ and then $3.2\%$. Across the three years, two things happen simultaneously: the growing volume of empirical data progressively dominates the initial expert prior, and the **uncertainty bands around the posterior $PD$ narrow steadily**, giving the bank a more confident, data-backed estimate without ever suffering from a Year 1 cold-start breakdown. $\blacksquare$

### Frequentist vs. Bayesian Paradigms and Governance

| Feature | Frequentist Approach (e.g., Standard Logistic Regression) | Bayesian Approach |
| :--- | :--- | :--- |
| **View of $PD$** | Fixed, unknown physical constant estimated from long-run frequencies | Probability distribution representing degree of belief and uncertainty |
| **Data Reliance** | Relies solely on observed historical data (typically needs $\ge 50$ defaults) | Blends prior beliefs/expert judgment with observed empirical data |
| **Output Format** | Point estimate (with asymptotic confidence intervals) | Full posterior probability distribution quantifying uncertainty |
| **Updating Mechanism** | Batch re-estimation on accumulated historical stock | Continuous sequential updating (posterior $\to$ next prior) |
| **Best Use Cases** | Mature, data-rich retail and SME portfolios | New products (cold start), low-default portfolios (sovereign/specialized), stress testing |

A common criticism is that Bayesian models are "unscientific" or overly subjective because results can be sensitive to the choice of prior (and Bayesian inference can be more computationally demanding and harder to explain to non-technical stakeholders). In truth, the opposite holds when properly governed: Bayesian frameworks force subjective assumptions out of hidden heuristics and into explicit, mathematically testable objects. To earn regulatory credibility, risk teams must clearly **document the source of their priors**, **justify likelihood assumptions**, run **prior sensitivity analyses** (showing how much alternative reasonable priors move the final credit decision), and continuously **backtest posterior estimates** against realized defaults over time.

---

# 6.3 Machine Learning Approaches, Model Comparison, and Governance

## Why Machine Learning for PD Estimation?

Recall the structural constraint of logistic regression: it draws a straight, linear decision boundary in feature space, assuming every predictor acts independently and monotonically on the log-odds of default. Real-world credit portfolios rarely obey such tidy rules. A high debt-to-income ratio, for example, might signal imminent distress for a young borrower with volatile employment, yet represent very low risk for an older borrower holding substantial retirement assets.

When borrower behavior forms nested clusters, curved boundaries, and intricate multi-variable interactions, forcing a straight line through the data causes **systematic underfitting**. That underfitting carries an immediate double-sided financial penalty: low-risk borrowers sitting on the wrong side of the line are wrongly rejected (lost revenue), while high-risk pockets are mistakenly approved (unexpected default losses). **Machine learning (ML)** architectures close this predictive gap by letting the decision boundary adapt organically to the true non-linear geometry of the data.

## Core Machine Learning Architectures for PD

Credit risk practitioners commonly evaluate three core ML model families alongside traditional statistical scorecards (in addition to tree-boosting methods such as gradient-boosted decision trees, which also capture non-linearities at the cost of black-box opacity). Notice how each architecture carves up the exact same risk landscape in a fundamentally different way.

### Support Vector Machines (SVM)

Rather than settling for *any* boundary that separates defaulters from non-defaulters, a **Support Vector Machine (SVM)** searches for the optimal separating hyperplane that **maximizes the margin**—the widest empty safety buffer between the decision boundary and the closest observations from each class. Those critical, boundary-defining data points are called **support vectors**. Maximizing this safety buffer improves out-of-sample generalization on unseen loan applications. When classes are not linearly separable, SVMs apply **kernel functions** (such as the radial basis function, RBF) to construct a smooth, globally optimized curved boundary.

- **Strengths:** Highly effective in high-dimensional datasets with many variables (where traditional logistic regression can struggle); strong generalization via margin maximization.
- **Limitations:** Computationally intensive and slow to train on very large datasets; mathematically unintuitive and difficult to explain to business stakeholders or regulators.

### Random Forests

Instead of relying on a single global boundary, a **Random Forest** builds an ensemble of many independent decision trees. Each tree is trained on a random subset of borrowers and a random subset of features, forcing different trees to specialize in different aspects of credit risk and carving the feature space into **sharp, step-like, axis-aligned partitions** based on feature thresholds. When scoring a new applicant, every tree evaluates the profile independently and casts a vote (Default or No Default) or probability estimate; the forest outputs the **majority vote** (for classification) or the **average probability** across trees.

- **Strengths:** Captures complex non-linearities and feature interactions effortlessly; averaging across diverse trees cancels out individual tree errors, making it robust to noisy or missing data and well suited even to moderate-sized datasets.
- **Limitations:** Harder to interpret directly than a single decision tree or logistic regression scorecard; higher computational and maintenance footprint than linear models.

### Neural Networks

**Neural Networks** (such as Multi-Layer Perceptrons and deep networks) mimic layered biological processing. Raw borrower inputs enter the **input layer**, pass through one or more **hidden layers** where interconnected **neurons** combine and transform signals into increasingly abstract risk representations, and converge at the **output layer** to yield a predicted default probability. Geometrically, neural networks produce **highly fluid, continuous non-linear boundaries**.

> [!abstract] Definition: Single Neural Network Neuron and Random Forest Aggregation
> 1. **Single Neuron Computation:** Given borrower inputs $x_1, \dots, x_n$, learned weights $w_1, \dots, w_n$, and a bias term $b$, a single neuron computes a weighted linear combination $z$ and passes it through a non-linear activation function such as the sigmoid:
>    $$
>    z = \sum_{i=1}^{n} w_i x_i + b, \qquad \hat{p} = \sigma(z) = \frac{1}{1 + e^{-z}}
>    $$
> 2. **Random Forest Ensemble Vote:** Across $M$ independent decision trees $T_1, \dots, T_M$, the ensemble prediction aggregates individual tree outcomes via majority vote (mode) for classification—or averaging for predicted $PD$:
>    $$
>    \hat{y}_{\text{RF}} = \operatorname{mode}\{T_1(x), T_2(x), \dots, T_M(x)\}
>    $$

- **Strengths:** Capable of achieving top predictive accuracy on massive, intricate, high-frequency or alternative datasets (for example, mobile transaction logs).
- **Limitations:** Classic "black box" with severe interpretability obstacles; requires large data volumes to avoid overfitting, careful hyperparameter tuning, and substantial computational infrastructure.

Let us demystify how these two architectures compute predictions using their core building blocks.

> [!example] Example: Single Neural Network Neuron Output and Random Forest Majority Vote
> 1. **Neural Network Neuron:** An applicant has normalized income $x_1 = 0.6$ and debt-to-income ratio $x_2 = 0.3$. A single neuron uses weights $w_1 = 0.8$ and $w_2 = 0.5$, a bias $b = -0.2$, and a sigmoid activation function. Compute the neuron's predicted probability of default.
> 2. **Random Forest Vote:** A five-tree Random Forest evaluates an applicant, and the individual trees predict: `Default`, `No Default`, `Default`, `Default`, `No Default`. Determine the ensemble's final classification.

**Solution:**
1. For the neural network neuron, we first compute the weighted sum plus bias $z$, then pass $z$ through the sigmoid activation function:
   $$
   \begin{aligned}
   z &= w_1 x_1 + w_2 x_2 + b \\
     &= (0.8 \times 0.6) + (0.5 \times 0.3) - 0.2 \\
     &= 0.48 + 0.15 - 0.2 = 0.43
   \end{aligned}
   $$
   Applying the sigmoid activation yields:
   $$
   \hat{p} = \frac{1}{1 + e^{-0.43}} \approx \frac{1}{1 + 0.6505} \approx 0.606 \quad (60.6\%)
   $$
   This single neuron outputs a predicted default probability of $60.6\%$. (Notice that a single sigmoid neuron has the exact mathematical form of logistic regression; neural networks gain their non-linear power by stacking many such neurons across hidden layers.)

2. For the Random Forest, tallying the five individual tree votes gives $3$ votes for `Default` and $2$ votes for `No Default`. Taking the majority vote ($\operatorname{mode}$), the ensemble outputs **`Default`** (corresponding to a $3/5 = 60\%$ vote share). $\blacksquare$

## Evaluating Discriminatory Power: ROC Curve, AUC, and the Gini Coefficient

To compare statistical and machine learning models objectively—without analyst bias—we must test every model on **out-of-sample holdout data** (never solely on training data, which rewards overfitting) and measure **discriminatory power**: how cleanly the model ranks actual defaulters above non-defaulters.

The standard visual tool is the **Receiver Operating Characteristic (ROC) curve**, which plots the **True Positive Rate (TPR)** on the vertical axis against the **False Positive Rate (FPR)** on the horizontal axis across every possible probability threshold. The **Area Under the ROC Curve (AUC)** summarizes that curve into a single number between $0.5$ (pure random guessing, the diagonal line) and $1.0$ (perfect separation). In credit scoring practice, institutions commonly rescale AUC into the **Gini coefficient**:

> [!abstract] Definition: Gini Coefficient from AUC
> The **Gini coefficient** quantifies a PD model's discriminatory separation between defaulters and non-defaulters directly from the ROC AUC:
> $$
> \text{Gini} = 2 \times \text{AUC} - 1
> $$
> A Gini of $0$ ($\text{AUC} = 0.5$) represents zero discriminatory power (no better than flipping a coin), whereas a Gini approaching $1$ ($\text{AUC} \to 1$) indicates near-perfect separation. In credit scoring practice, a Gini around $0.50$ indicates reasonable-to-good separation, whereas a Gini below $0.50$ generally signals scope for model improvement.

> [!example] Example: Benchmarking Baseline vs. Challenger PD Models Using Gini
> A bank evaluates a baseline logistic regression PD model on a holdout dataset and records an $\text{AUC}$ of $0.75$. A more complex machine learning challenger model tested on the same holdout sample achieves an $\text{AUC}$ of $0.80$.
> 1. Calculate the Gini coefficient for both models.
> 2. Interpret the gain and explain the strategic trade-off management must weigh before switching models.

**Solution:**
Applying $\text{Gini} = 2 \times \text{AUC} - 1$ to both models:

$$
\begin{aligned}
\text{Gini}_{\text{baseline}}   &= 2(0.75) - 1 = 1.50 - 1 = 0.50 \\
\text{Gini}_{\text{challenger}} &= 2(0.80) - 1 = 1.60 - 1 = 0.60
\end{aligned}
$$

The baseline model's Gini of $0.50$ already represents reasonable-to-good discriminatory power in credit scoring practice. The complex challenger improves separation by $10$ Gini points ($+0.10$) to $0.60$—a meaningful, yet modest, lift. Management must now decide whether that $0.10$ Gini gain justifies the challenger's higher computational and maintenance costs, reduced transparency, and heavier regulatory documentation burden. $\blacksquare$

## Model Comparison, Strategic Trade-Offs, Hybrid Architectures, and Governance

No single PD model family dominates every lending scenario. Choosing the right architecture requires balancing five competing dimensions: **predictive accuracy**, **interpretability**, **data volume and quality**, **computational cost**, and **regulatory acceptance**.

| Model Family | Pattern Complexity | Data Requirements | Interpretability | Computational Cost | Typical Role in Credit Risk |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Logistic Regression** | Linear in log-odds; additive/monotonic | Moderate; performs well on clean, structured data | **High** (transparent coefficients) | **Low** (lightweight) | Production baseline, regulatory capital (Basel IRB), audited underwriting |
| **Bayesian PD Models** | Flexible probabilistic belief updating | **Low / Sparse** (excels with limited defaults) | **High** (explicit priors & uncertainty) | Low to Moderate | Cold-start products, low-default portfolios (sovereign/specialized), stress testing |
| **Support Vector Machine (SVM)** | Smooth curved non-linear boundaries (via kernels) | Moderate to High; handles high dimensions | **Low** (unintuitive margin/kernel) | **High** (slow on large datasets) | High-dimensional classification benchmarks; pedagogical/challenger comparisons |
| **Random Forest** | Step-like non-linear partitions & interactions | Moderate to Large; robust to noisy/missing data | **Moderate-Low** (improved with feature importance / SHAP) | Moderate to High | Industry favorite ML compromise when paired with explainability overlays |
| **Neural Networks** | Fluid, deep non-linear representations | **Very High** (large datasets required) | **Very Low** (black box) | **Very High** (tuning, hardware, latency) | Alternative/high-frequency data (e.g., emerging-market fintech scoring) |

*(Across every model family, remember that **data quality matters just as much as data volume**—no algorithm can rescue corrupted or unrepresentative records.)*

### Why Regulatory Explainability and Fairness Are Non-Negotiable

Why do regulators care so deeply about opening the black box—even when a complex model posts a higher Gini? Imagine an automated ML engine suddenly rejecting a $\$4{,}000{,}000$ emergency credit line for a long-standing corporate client whose audited cash-flow ratios easily pass a logistic scorecard, and the client's CFO demands to know why.

Two institutional imperatives make explainability mandatory:
1. **Auditability and Adverse-Action Transparency:** Under regimes such as **Basel III** and **GDPR**, lenders and auditors must be able to articulate precisely *why* a specific applicant or firm was denied credit.
2. **Preventing Algorithmic Bias and Unfair Exclusion:** Machine learning algorithms learn purely from historical data with no inherent ethical filter. If historical lending records embed racial, religious, gender, or regional biases correlated with past defaults, an unconstrained ML model will latch onto those patterns as strong predictive features and systematically perpetuate the exclusion of protected groups. Regulators therefore prohibit protected/discriminatory variables and require clear attribution of which features drove every decision.

To bridge the gap between ML accuracy and regulatory expectations, institutions deploy post-hoc explainability overlays such as **variable importance scores**, **SHAP (SHapley Additive exPlanations)**, and **LIME**. Consider how two real-world institutions navigate this trade-off differently:
- A **large European bank** operating under Basel III and GDPR must justify every loan denial, so it deploys a **Random Forest paired with feature importance and SHAP values**—capturing non-linear risk while staying compliant.
- An **emerging-market fintech** scoring unbanked borrowers from massive, highly complex alternative mobile transaction data under lighter regulatory constraints deploys a **deep neural network**, prioritizing raw predictive power to expand financial inclusion.

### Structured Selection, Purpose Alignment, and Hybrid Architectures

Rather than picking a model ad hoc, credit risk teams follow a **three-step decision framework**:
1. *Do genuine non-linear interactions exist in the portfolio?* If not, stick with **Logistic Regression**.
2. *How large and clean is the dataset?* On smaller or noisier non-linear datasets, **Random Forest** is far more robust than deep neural networks (and **Bayesian** methods shine when defaults are extremely sparse).
3. *How strict are regulatory explainability mandates?* Strict regimes rule out unassisted neural networks, favoring Logistic Regression or Random Forest with explainability overlays.

Furthermore, model choice must match the **specific business purpose**:
- **Risk-Based Pricing:** Predictive precision directly drives profitability, making complex ML models easier to justify.
- **Provisioning (IFRS 9 / ECL):** Longitudinal stability across reporting periods is paramount.
- **Regulatory Capital (Basel IRB):** Conservative, well-documented, highly interpretable models are strictly enforced.

Best-in-class banks rarely treat statistical and ML models as an all-or-nothing choice. Instead, they combine them through three institutional patterns:
- **Champion–Challenger Frameworks:** Deploy ML models in parallel as *challengers* to continuously benchmark and stress-test the established *champion* production scorecard.
- **Ensemble Blending:** Synthesize complementary signals across multiple model families.
- **Hybrid Architectures:** Use complex ML algorithms *upstream* to discover intricate non-linear interactions and engineer informative features, then feed those transformed features *downstream* into a transparent **logistic regression** scorecard—capturing higher discriminatory power while keeping the final underwriting model fully explainable.

### Model Governance and Lifecycle Monitoring

Deployment is never the finish line. Credit markets shift constantly across recessions, inflation spikes, and interest rate shocks, causing **concept drift**—a model trained during an economic expansion will steadily degrade when a downturn arrives. Formal model risk governance frameworks such as **SR 11-7** require every credit model (regardless of complexity) to undergo:
- **Independent model validation** and **conceptual soundness reviews**,
- **Ongoing longitudinal performance tracking** and **out-of-sample benchmarking**, and
- **Predefined retraining and recalibration triggers** to keep credit limits, provisions, and capital reserves sound across all economic cycles.

---

# 6.4 Applied Lab & Practical Workflows: PD Calibration and Five-Model Comparison

## Live Class Workflow: Logistic Regression, Feature Diagnostics, and Decile Calibration

Putting theory into code reveals practical nuances that textbooks often gloss over. In the Week 6 live modelling walkthrough, a retail credit portfolio of **$8{,}000$ loan applicants** (with an overall default rate of $17\%$ and default-flag standard deviation of $0.37$) is modelled using eight borrower features: `age` ($21\text{–}70$), `monthly_income` ($30{,}000\text{–}287{,}000$), `existing_loans` ($1\text{–}7$), `credit_utilization` ($20\%\text{–}97\%$), `delinquencies_24m` ($0\text{–}5$), `employment_years` (up to $35$), `loan_amount` (up to $431{,}000$), and `dti_ratio` (up to $31\%$), predicting the binary `default_flag`.

Three practical modelling lessons emerge directly from this hands-on workflow:

1. **Inspect Feature Dispersion Before Fitting:** Your very first step on any credit dataset should be running summary statistics (`describe()`) to check whether candidate predictors exhibit meaningful dispersion across borrowers. Variables tightly clustered in a narrow band (such as `existing_loans`, where most applicants cluster at $1$ or $2$ loans) carry less standalone discriminatory power than well-dispersed features like `dti_ratio` and `employment_years`.
2. **Audit Coefficient Signs Against Domain Logic:** Fitting a multivariate logistic regression produces intuitive positive signs on risk-elevating features (`credit_utilization`, `delinquencies_24m`, `existing_loans`) and intuitive negative signs on stabilizing features (`employment_years`, `age`, `monthly_income`). Crucially, however, `dti_ratio` exhibited a *counterintuitive negative sign* in the full fit (and `loan_amount` was nearly zero). When `dti_ratio` or `employment_years` were iteratively removed, remaining coefficients and calibration profiles shifted noticeably even though overall AUROC hovered near $0.69$ ($\text{Gini} \approx 0.38$, below the $0.50$ benchmark—signaling clear room for improvement). The takeaway is vital: never blindly dump every available column into a model; **domain expertise and economic logic** must govern feature selection alongside statistical fit.
3. **Evaluate Calibration via Decile Analysis (Not Just Global AUC):** A single global metric like AUC or Gini tells you how well a model *ranks* borrowers, not whether its predicted probabilities match reality across the risk spectrum. To diagnose **calibration**, sort all scored borrowers into **$10$ equal-sized risk buckets (deciles)**—from the lowest-risk applicants in Decile 1 to the highest-risk applicants in Decile 10—and plot each decile's **average predicted $PD$** against its **actual realized default rate**:
   - A sound model displays monotonically rising realized default rates across deciles, with risk heavily concentrated in Decile 10.
   - Because predicted $PD$ comes from a smooth parametric function, its curve rises smoothly, whereas realized default rates exhibit step-like empirical variation.
   - Comparing the two curves exposes localized miscalibration immediately—for example, observing that the logistic model systematically *over-predicts* $PD$ across the cleanest four deciles (Deciles 1–4) pinpoints exactly where recalibration or richer features are needed.

## Experiential Learning Lab: Side-by-Side Comparison of Five PD Model Families

To evaluate how statistical and machine learning paradigms perform head-to-head on richer credit bureau data, the Week 6 Experiential Learning lab (`Lab_PDModelComparison_FiveModels.ipynb`) trains and compares **five PD model families** on `pd_model_bureau_extended.csv`—a simulated population of **$9{,}000$ applicants** spanning **$12$ predictors**. Building on the $8$ baseline variables from the live class, this extended dataset adds four high-signal credit bureau features: `bureau_enquiries_6m`, `max_dpd_12m` (maximum days past due in the last $12$ months), `credit_vintage_years`, and `num_active_trade_lines`.

### Experimental Pipeline and Preprocessing Discipline

Every model is evaluated under an identical, leakage-free experimental protocol:
- **Stratified Train–Test Split:** The dataset is split $70\%$ training / $30\%$ holdout (`test_size=0.3`, `stratify=y`, `random_state=66`), ensuring the exact same default prevalence in both training and evaluation samples.
- **Leakage-Free Feature Scaling:** `StandardScaler` is fit strictly on `X_train` and then applied to transform `X_test`. Standardization is essential so that margin-based models (SVM), gradient-based optimizers (MLP neural networks), and L2-regularized regressions treat all features on a comparable scale without leaking test-set distribution statistics into training.

### The Five Compared Model Configurations

| Model Family | Implementation & Key Hyperparameters | Methodological Role in the Comparison |
| :--- | :--- | :--- |
| **1. Logistic Regression** | `LogisticRegression(max_iter=1000, C=10.0)` | Weakly regularized frequentist linear-log-odds baseline |
| **2. Bayesian-Style Logistic** | `LogisticRegression(max_iter=1000, C=0.05)` | Lightweight stand-in for a full Bayesian PD model: strong L2 regularization acts mathematically as an approximate zero-centered Gaussian prior shrinking coefficients toward conservative values |
| **3. SVM (RBF Kernel)** | `SVC(probability=True, kernel="rbf", C=1.0, gamma="scale")` | Non-linear maximum-margin classifier using a radial basis function kernel with probability calibration |
| **4. Random Forest** | `RandomForestClassifier(n_estimators=300, max_depth=6, random_state=66)` | Bagged ensemble of $300$ depth-capped trees capturing non-linear interactions while curbing overfitting |
| **5. Neural Network (MLP)** | `MLPClassifier(hidden_layer_sizes=(32, 16), alpha=1e-4, max_iter=1500, random_state=66)` | Two-hidden-layer feedforward network ($32 \to 16$ neurons) with light L2 weight decay learning layered non-linear representations |

### Evaluation Diagnostics and Analytical Insights

Each trained model outputs predicted out-of-sample default probabilities `predict_proba(X_test_s)[:, 1]`, which are assessed through three complementary lenses:

1. **Quantitative Leaderboard (AUC & Gini):** Models are ranked by holdout `roc_auc_score` and $\text{Gini} = 2 \times \text{AUC} - 1$.
2. **Overlayed ROC Curves:** Plotting all five ROC curves on a single canvas against the dashed random-guessing diagonal ($y = x$) shows whether one model dominates globally across all thresholds or only in specific false-positive regimes.
3. **Predicted PD Score Distribution Histograms:** For each model, normalized histograms overlay the predicted $PD$ distribution of actual **Non-Defaulters** (`actual == 0`) against actual **Defaulters** (`actual == 1`).

> [!summary] Key Analytical Takeaways from the Five-Model Lab
> 1. **Visual Separation Mirrors AUC:** The cleaner the separation (less overlap) between the Non-Default and Default score density histograms, the higher the model's ROC AUC and Gini coefficient—giving risk committees an intuitive visual confirmation of discriminatory power.
> 2. **Computational Cost vs. Production Value (The SVM Trade-Off):** The RBF-kernel SVM (with `probability=True`) is noticeably the slowest model to train. Unless it delivers a substantial out-of-sample AUC advantage over faster, more transparent alternatives, its main value in large-scale credit scoring is pedagogical and benchmarking rather than real-time production deployment.
> 3. **Regularization as a Conservative Bayesian Prior:** Comparing the strongly regularized "Bayesian-style" logistic model (`C=0.05`) against plain logistic regression (`C=10.0`) directly illustrates the bias–variance trade-off: strong L2 shrinkage trades a little training-set fit for a simpler, more conservative coefficient vector, often preserving nearly identical (or even improved) out-of-sample AUC at virtually zero accuracy penalty.

---

# Skeleton Index

## 6.1 Foundations of Probability of Default (PD) Estimation

### Definition and Strategic Role of PD in Credit Risk

**Core Definition & Expected Loss**
- Define Probability of Default ($PD$) and state the standard time horizon used in commercial banking, explaining why that horizon is chosen.
- Explain why $PD$ is considered the most volatile and difficult-to-estimate component of credit risk compared to $EAD$ and $LGD$.
- State the Expected Loss ($EL$) formula, define each of its three components (including the relationship between $LGD$ and recovery rate $R$), and analyze how $EL$ responds to changes in $PD$.
- Explain the three primary institutional uses of $PD$: risk-based loan pricing, accounting loss provisioning, and regulatory capital computation.
- Analyze the symmetric business consequences of systematically overestimating versus underestimating $PD$.
- **Worked Example (Single-Loan Expected Loss and PD Sensitivity):** A commercial bank originates a corporate mortgage with $EAD = \$1{,}000{,}000$, an estimated annual $PD$ of $2\%$, and an expected recovery rate of $55\%$. (1) Calculate the expected loss ($EL$) and interpret what it means for a single loan versus a portfolio. (2) Calculate how $EL$ changes if a recession raises $PD$ to $3\%$ or if improved conditions lower $PD$ to $1\%$.
- **Worked Example (Multi-Tier Portfolio Expected Loss and Risk Concentration):** A portfolio consists of $1{,}000$ small business loans, each with $EAD = 500{,}000$ and $LGD = 50\%$, segmented into Tier A ($300$ borrowers, $PD = 0.5\%$), Tier B ($500$ borrowers, $PD = 2.0\%$), and Tier C ($200$ borrowers, $PD = 5.0\%$). Compute the expected loss for each tier, the total portfolio expected loss, Tier C's share of total expected loss, and the exposure-weighted average $PD$ of the portfolio.

**Point-in-Time (PIT) vs. Through-the-Cycle (TTC) PD**
- Contrast Point-in-Time (PIT) $PD$ and Through-the-Cycle (TTC) $PD$ in terms of economic sensitivity, cyclicality, analogy, and intended banking applications.
- Explain why financial regulators prefer TTC $PD$ over PIT $PD$ for determining regulatory capital buffers.

**Retail vs. Corporate PD, Data Sources, and Dynamic Monitoring**
- Compare retail credit exposures and corporate credit exposures with respect to workflow standardization, predictability of $EAD$ and $LGD$, data sources, and the role of $PD$ modelling.
- Explain how qualitative external credit ratings are linked to quantitative $PD$ estimates.
- Contrast reduced-form (hazard rate), structural (Merton), and rating-implied approaches to estimating corporate $PD$, and explain why market-implied hazard rates typically differ from real-world historical default rates.
- Explain why $PD$, $EAD$, and $LGD$ are dynamic rather than static over a loan's lifecycle, and identify early warning signals banks monitor prior to formal default triggers.

**Misconceptions, Estimation Challenges, and Validation**
- Distinguish between Probability of Default ($PD$) and the realized default rate.
- Identify the major practical challenges in estimating $PD$ (including low-default portfolios, economic cycle distortion, and the accuracy–interpretability tension).
- Explain the purpose and regulatory consequences of annual $PD$ model validation and backtesting on holdout samples.

### Risk Segmentation and Bucketing

**Motivation & Core Definitions**
- Explain the two-sided adverse selection failure that occurs when a lender prices a diverse borrower portfolio using a single pooled average $PD$.
- Distinguish between risk segmentation and risk bucketing.
- List the common segmentation variables for retail and corporate portfolios and identify the statistical techniques used to construct buckets (including how unsupervised clustering helps when $PD$ labels are absent).

**Empirical Bucket-Level PD & Homogeneity**
- State the formula for empirical bucket-level $PD$ and explain the inheritance mechanism for scoring new applicants, along with its key underlying assumption.
- **Worked Example (Empirical Bucket-Level PD Calculation):** A retail loan risk bucket contained $4{,}000$ borrowers at the start of the year, of whom $80$ defaulted during the year. (1) Calculate the empirical bucket-level $PD$. (2) Explain how this estimate applies to a new borrower placed in the bucket and how further segmentation (e.g., by salary or credit score) improves pricing accuracy.
- **Worked Example (Multi-Dimensional Corporate Segmentation and Homogeneity Refinement):** (1) A corporate lender segments borrowers by industry sector and leverage ratio over three years, observing low-leverage finance firms ($PD = 0.6\%$), medium-leverage manufacturers ($PD = 3\%$), and high-leverage retail firms ($PD = 15\%$). Explain why multi-dimensional segmentation outperforms single-variable bucketing. (2) A broad junior corporate borrower bucket has an average default rate of $8\%$, but deeper inspection shows technology firms default at $12\%$ while manufacturing firms default at $5\%$. Diagnose the issue and specify the corrective action.

**Workflows, Design Trade-Offs, and Pitfalls**
- Outline the disciplined seven-step workflow (and six-step governance checklist) for implementing and maintaining a risk bucketing system.
- Analyze the trade-off between bucket granularity and statistical precision, and explain the consequences of having too few versus too many buckets.
- Contrast purely empirical bucketing, purely expert-judgment bucketing, and the hybrid industry best practice.
- Explain why risk buckets require periodic recalibration across economic cycles.
- Identify and refute the three common misconceptions regarding risk buckets and bucket-level $PD$.

## 6.2 Statistical Approaches to PD Estimation

### Discriminant Analysis vs. Probabilistic Modelling

**Foundations of Statistical Credit Models**
- Compare discriminant-based credit models (such as the Altman Z-score) with probabilistic models (logit and probit).
- Explain why Ordinary Least Squares (OLS) linear regression is structurally unsuitable for predicting binary default probabilities.

### Logistic Regression for PD Estimation

**Mathematical Formulation & Estimation**
- State the two-stage mathematical formulation of logistic regression for $PD$ estimation (the linear logit equation and the logistic/sigmoid transformation).
- Describe the geometric shape of the logistic curve, state its key probability landmarks, and analyze how marginal sensitivity of predicted $PD$ varies along the curve.
- Explain how to interpret the sign and magnitude of logistic regression coefficients ($\beta_0$ and $\beta_j$).
- Explain how Maximum Likelihood Estimation (MLE) fits logistic regression parameters from historical default data.
- **Worked Example (Single-Variable Logistic Regression PD and Non-Linear Sensitivity):** A retail bank's logistic regression PD model has intercept $\beta_0 = -3$ and coefficient $\beta_1 = 0.04$ on debt-to-income ratio $x$ (in percentage points). (1) Calculate the predicted $PD$ for an applicant with $x = 50$. (2) Compute and compare the predicted $PD$ for Borrower A ($x = 30$), Borrower B ($x = 70$), and an applicant with $x = 25$, explaining what the comparison reveals about the model's sensitivity.

**Production Use, Strengths, and Limitations**
- Explain how logistic regression is deployed in automated loan origination systems using policy decision thresholds.
- Evaluate the key advantages and structural limitations of logistic regression as a credit scoring benchmark.

### Bayesian Approaches to PD Estimation

**Motivation, Ingredients, and Updating Mechanics**
- Explain the cold-start and low-default portfolio problems, and analyze why both frequentist models and unstructured expert judgment fail in sparse-data environments.
- Define the three core ingredients of Bayesian inference (prior, likelihood, and posterior) in belief space, and explain how the sequential updating cycle works as new repayment data accumulates.
- State Bayes' Theorem and the Law of Total Probability in the context of updating $PD$ given observed borrower evidence.
- **Worked Example (Bayesian PD Update After a Late Payment):** A new borrower segment has a prior default probability $P(\text{Default}) = 5\%$ and $P(\text{No Default}) = 95\%$. Historical benchmarks indicate $P(\text{Late} \mid \text{Default}) = 70\%$ and $P(\text{Late} \mid \text{No Default}) = 10\%$. Calculate the posterior probability of default given a late payment, $P(\text{Default} \mid \text{Late})$, and verify the result using a $1{,}000$-borrower count intuition.
- **Worked Example (Multi-Year Bayesian Updating in Microlending):** A bank launches a microlending product with an initial expert prior $PD$ of $3.0\%$. After Year 1 ($0$ defaults in $100$ loans) the posterior is $2.5\%$; after Year 2 ($1$ default in $200$ loans) it is $2.8\%$; after Year 3 ($2$ more defaults in $500$ loans) it is $3.2\%$. Analyze how the balance between prior belief and empirical data, as well as uncertainty bands, evolve over the three years.

**Paradigm Comparison & Governance**
- Contrast Bayesian and frequentist paradigms across their interpretation of $PD$, data requirements, output structure, updating mechanisms, and ideal credit risk use cases.
- Evaluate the advantages, limitations, and governance requirements (documentation, prior sensitivity analysis, and backtesting) needed for regulatory acceptance of Bayesian PD models.

## 6.3 Machine Learning Approaches, Model Comparison, and Governance

### Why Machine Learning for PD Estimation?

**Non-Linearity and Underfitting**
- Explain why linear credit models suffer from systematic underfitting on complex real-world borrower profiles, and describe the resulting two-sided financial penalty.

### Core Machine Learning Architectures for PD

**Support Vector Machines, Random Forests, and Neural Networks**
- Explain how Support Vector Machines (SVMs) classify defaulters using maximum-margin boundaries, support vectors, and kernel functions, and evaluate their strengths and limitations.
- Explain how Random Forests construct and aggregate an ensemble of decision trees, describe the geometry of their decision boundaries, and evaluate their strengths and limitations.
- Explain the layered architecture of Neural Networks, write the single-neuron weighted sum and sigmoid activation equations, and evaluate their strengths and limitations.
- **Worked Example (Neural Network Neuron and Random Forest Vote):** (1) A single sigmoid neuron receives normalized income $x_1 = 0.6$ and debt-to-income ratio $x_2 = 0.3$, with weights $w_1 = 0.8$, $w_2 = 0.5$, and bias $b = -0.2$; compute the neuron's predicted default probability. (2) A five-tree Random Forest predicts `Default`, `No Default`, `Default`, `Default`, `No Default` for an applicant; determine the ensemble's final classification.

### Evaluating Discriminatory Power: ROC Curve, AUC, and the Gini Coefficient

**Out-of-Sample Discrimination Metrics**
- Define the Receiver Operating Characteristic (ROC) curve and Area Under the Curve (AUC), and explain why evaluation must occur on out-of-sample holdout data.
- State the formula relating the Gini coefficient to AUC and explain how to interpret Gini values across the range from random guessing to perfect separation.
- **Worked Example (Comparing Baseline vs. Challenger Models via Gini):** On a holdout dataset, a baseline logistic regression PD model achieves an AUC of $0.75$ while a complex ML challenger achieves an AUC of $0.80$. Compute both Gini coefficients and evaluate the business trade-off involved in deciding whether to adopt the challenger.

### Model Comparison, Strategic Trade-Offs, Hybrid Architectures, and Governance

**Comparative Trade-Offs & Regulatory Explainability**
- Compare Logistic Regression, Bayesian PD, SVM, Random Forest, and Neural Networks across pattern complexity, data requirements, interpretability, computational cost, and typical use cases.
- Explain why regulators mandate explainability in credit underwriting, including auditability of adverse actions and prevention of algorithmic bias and unfair exclusion.
- Explain the role of post-hoc explainability tools (feature importance, SHAP, LIME) and contrast how regulatory environment shapes model selection (e.g., regulated European bank vs. emerging-market fintech).

**Selection Frameworks, Hybrid Designs, and Lifecycle Governance**
- Outline the structured decision framework for selecting a PD model family and explain how model choice aligns with specific business purposes (pricing, provisioning, and regulatory capital).
- Distinguish between champion–challenger frameworks, ensemble approaches, and hybrid architectures (upstream ML feature discovery feeding downstream logistic regression).
- Explain the concept of concept drift across economic cycles and describe the core elements of formal model risk governance frameworks (such as SR 11-7).

## 6.4 Applied Lab & Practical Workflows: PD Calibration and Five-Model Comparison

### Live Class Workflow: Logistic Regression, Feature Diagnostics, and Decile Calibration

**Diagnostics & Calibration**
- Explain why exploratory dispersion checks (`describe()`) are essential before fitting a credit scoring model.
- Explain how domain logic and economic intuition should be applied when auditing multivariate logistic regression coefficient signs and selecting features.
- Describe decile calibration analysis (comparing average predicted $PD$ against realized default rates across ten risk buckets) and explain what diagnostic insights it provides beyond global AUC/Gini.

### Experiential Learning Lab: Side-by-Side Comparison of Five PD Model Families

**Five-Model Experimental Setup & Insights**
- Describe the extended bureau feature set, stratified train–test split, and leakage-free feature standardization workflow used to compare five PD model families.
- Explain how strongly regularized L2 logistic regression acts as a lightweight stand-in for a Bayesian PD model, and state the role of each of the five compared architectures.
- Explain how overlayed ROC curves and actual-versus-predicted $PD$ score distribution histograms complement AUC and Gini when evaluating model separation.
- Evaluate the three core analytical trade-offs highlighted in the lab: visual histogram separation versus AUC, computational training cost versus production practicality of kernel SVMs, and the bias–variance effect of strong L2 regularization relative to standard logistic regression.
