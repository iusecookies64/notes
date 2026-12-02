# 12.1 Credit Value at Risk and Rating Transitions

Up to this point in credit risk management, we have examined how banks evaluate individual retail and corporate borrowers, account for counterparty credit risk, and transfer risk through securitisation. Now we take a crucial step upward: how does a bank measure the overall credit risk sitting across its entire balance sheet in a single, actionable number? That is the core purpose of **Credit Value at Risk (Credit VaR)**—quantifying how much capital a financial institution must hold to survive extreme credit loss events.

## Concept of Credit VaR

Imagine a commercial bank holding a multi-billion-dollar corporate loan portfolio while its sales teams push aggressively to expand lending into a cyclical industry like energy. Executive management asks a simple, urgent question: *what reserve threshold do we need to survive worst-case credit losses?* If you tried to answer this using standard market-risk volatility tools built for liquid trading desks, you would walk straight into a dangerous trap. Trading assets reprice continuously every day and can be liquidated quickly, whereas commercial loans are illiquid commitments that cannot be closed out overnight. Even worse, loan defaults do not trickle in smoothly; during severe macroeconomic downturns, defaults cluster abruptly across borrowers, pushing portfolio losses far beyond linear expectations.

To capture these portfolio-wide exposure dynamics rigorously, we formalize the concept of Credit VaR.

> [!abstract] Definition: Credit Value at Risk (Credit VaR)
> **Credit Value at Risk (Credit VaR)** is the maximum credit loss on a portfolio over a specified time horizon (typically one year) that will not be exceeded at a chosen target confidence level $\alpha$ (such as $95\%$, $99\%$, or $99.9\%$):
> $$
> P(\text{Credit Loss} \le \text{Credit VaR}_{\alpha}) = \alpha
> $$

In plain language, if a bank quotes a one-year $95\%$ Credit VaR of $\$1.5\text{ million}$, it means that in $95$ out of $100$ years, portfolio credit losses are expected to remain at or below $\$1.5\text{ million}$; only in the worst $5\%$ of scenarios will losses breach that threshold. Depending on the modeling philosophy, some Credit VaR models capture losses solely from outright defaults (the default-mode approach, such as CreditRisk+), whereas others also incorporate valuation losses from credit rating downgrades and spread widening (the mark-to-market approach, such as CreditMetrics).

### Regulatory Capital vs. Economic Capital

Once a bank computes Credit VaR, how does it translate that tail threshold into capital buffers? Notice that a bank already anticipates—and provisions for in its loan pricing—its average or **Expected Loss (EL)**. What threatens solvency is the surge of unexpected losses during an extreme stress event. That gap defines economic capital.

> [!abstract] Definition: Economic Capital
> **Economic Capital** is a financial institution's internal estimate of the capital buffer required to absorb unexpected losses at its target confidence level, defined as the difference between Credit VaR and Expected Loss:
> $$
> \text{Economic Capital} = \text{Credit VaR}_{\alpha} - \text{Expected Loss}
> $$

In practice, corporate banks operate a **dual credit risk architecture** that distinguishes between two forms of capital:

1. **Regulatory Capital:** The standardized solvency baseline mandated by international supervisory frameworks such as Basel III. Regulatory models rely on standardized external rating transition matrices and fixed correlation rules to enforce uniform safety floors across the entire banking system.
2. **Economic Capital:** The bank's proprietary internal view of its true risk profile. Internal economic capital models incorporate granular internal rating grades, state-dependent correlation engines, and machine learning models to capture severe recession clustering. Banks use economic capital to price loans accurately, allocate capital across business units, and measure **Return on Risk-Adjusted Capital (RAROC)**.

Because a bank's internal view of borrower risk often differs from a one-size-fits-all regulatory formula, the VaR model used for economic capital frequently differs from the one prescribed for regulatory capital.

### Credit VaR vs. Market VaR and the Evaluation Horizon

Why can't a risk manager simply take a desk's Market VaR engine and point it at the loan book? The answer lies in both the **time horizon** and the **nature of the loss process**. Market risk VaR is usually measured over a **one-day horizon** using **historical simulation**, because liquid trading positions fluctuate continuously and can be hedged or closed out within a day or so. Non-trading credit instruments—such as corporate loans and long-term bonds—cannot be liquidated overnight. Credit deterioration, rating migrations, and defaults unfold over extended periods, so Credit VaR is typically evaluated over a **one-year horizon** (matching annual capital planning cycles). Furthermore, because credit losses are driven by discrete default and migration events rather than smooth, continuous price moves, simple historical simulation is inadequate; dedicated portfolio frameworks built around rating transition matrices, CreditMetrics, and CreditRisk+ are required.

### Two-Step Calculation Engine: Real-World vs. Risk-Neutral Probabilities

Modern Credit VaR engines separate risk estimation into a **two-step process**: first generating future credit states across thousands of scenarios, and second valuing the portfolio conditional on each realized state. A subtle but critical theoretical question immediately arises: *which probability measure should we use at each step?*

> [!note] Real-World vs. Risk-Neutral Probabilities in Credit VaR
> - **Step 1 — Scenario Generation (Real-World Probabilities):** Simulating which borrowers stay stable, migrate across ratings, or default by the horizon date must use **real-world (historical) probabilities**, because Credit VaR is a scenario analysis measure reflecting actual event frequencies.
> - **Step 2 — Horizon Valuation (Risk-Neutral Probabilities):** Once a horizon scenario is realized, valuing the remaining loans, bonds, or derivatives on that horizon date requires **risk-neutral probabilities** derived from market credit spreads and prices, which embed market risk premiums (consistent with CVA and standard derivative valuation).

Why does keeping these two measures strictly separated matter? Empirically, real-world default probabilities are generally **lower** than risk-neutral default probabilities, because market spreads compensate investors not just for expected default losses but also for systemic risk premiums and illiquidity. If you mistakenly used risk-neutral probabilities to generate scenarios, you would artificially inflate how frequently defaults and severe downgrades occur, severely distorting capital requirements.

> [!example] Example: Distinguishing Real-World and Risk-Neutral Estimates
> A bank is running a credit VaR simulation for a one-year horizon on a portfolio of corporate loans. Explain how the bank should apply real-world versus risk-neutral probability estimates across the simulation workflow, and why the distinction matters.

**Solution:**
We split the simulation into its two natural stages so each probability measure performs its proper role. First, to generate the possible one-year horizon scenarios—determining which borrowers default, which suffer downgrades, and which remain stable—the bank must use **real-world default and migration probabilities**, since these capture how often credit events actually occur in practice. Second, once a specific horizon scenario is generated (for example, a given borrower has migrated or defaulted), the bank applies **risk-neutral valuation techniques** (via market credit spreads) to price the surviving exposures on the horizon date, ensuring consistency with market valuation and CVA standards. Because real-world default probabilities are generally lower than risk-neutral default probabilities, restricting real-world estimates to the scenario-generation step prevents the model from overstating the frequency of severe credit losses. $\blacksquare$

> [!example] Example: Why Credit VaR Needs a Longer Horizon Than Market VaR
> A bank's market risk desk calculates VaR daily using a one-day horizon, while its credit risk team calculates VaR using a one-year horizon for the bank's underlying loan book. Explain why these two risk teams use fundamentally different horizons.

**Solution:**
The horizon of a VaR metric must match the liquidity and risk-realization timescale of the underlying positions. Market risk VaR measures the risk of liquid, actively traded instruments whose market prices fluctuate continuously and which can be rebalanced or closed out within roughly a day, making a one-day horizon appropriate. By contrast, credit exposures in a banking book cannot typically be sold or closed out rapidly; the bank remains committed to its borrowers over extended periods, and genuine credit quality deterioration—rating migrations and outright defaults—plays out over a year or more. Calculating Credit VaR over a one-year horizon aligns the capital defense measure with the actual timescale over which credit losses materialize, avoiding the false sense of security that a one-day metric would create on illiquid loans. $\blacksquare$

### Credit Correlation: The Central Complication

If individual corporate borrowers defaulted independently like separate coin flips, a large diversified loan portfolio would be remarkably predictable: random defaults would cancel out across borrowers, keeping actual losses tightly clustered around Expected Loss. In reality, **credit correlation** breaks that comfort completely. Borrowers are linked by shared macroeconomic conditions. When the economy expands, earnings are driven mostly by idiosyncratic, company-specific factors, keeping default correlation relatively low—roughly $15\%$ to $20\%$. When a severe recession hits, company-specific advantages fade as cash flows deteriorate across entire industries simultaneously, causing systemic correlation to surge **above $60\%$**.

What does rising correlation do to the portfolio loss distribution? Consider two portfolios with the exact same average default rate (and therefore the exact same Expected Loss) but different correlation levels:

- Under **low correlation**, defaults rarely coincide, producing a narrow, tall loss distribution tightly centered around Expected Loss.
- Under **high correlation**, defaults cluster together in stressed scenarios. While Expected Loss remains unchanged, the distribution peak flattens and the **right tail stretches sharply outward**, generating severe **fat tails** and driving the Credit VaR threshold dramatically higher.

A naive model that assumes independent defaults—or relies on a single static correlation parameter—will leave a bank dangerously undercapitalized precisely when a recession strikes. Modern credit risk frameworks must therefore model state-dependent correlation explicitly.

### Rating Transition Matrices: The Common Building Block

To translate individual borrower credit quality into portfolio loss distributions, financial institutions rely on a **rating transition matrix**—constructed either from external rating agencies (Moody's, S&P, Fitch) or the bank's own internal rating grades. The rows represent a borrower's current rating, and the columns represent potential future ratings (including Default) over a fixed period such as one year. Large values along the main diagonal indicate rating stability, while nonzero off-diagonal entries capture upgrades, downgrades, and default probabilities.

While transition matrices supply the marginal migration and default probabilities for individual borrowers, feeding them into a correlated Monte Carlo simulation yields joint portfolio outcomes: stable borrowers keep their value, downgraded borrowers lose value as credit spreads widen, and defaulting borrowers incur immediate recovery losses. Aggregating these mark-to-market outcomes across thousands of simulated trials constructs the full credit loss distribution from which Credit VaR is extracted.

> [!example] Example: One-Year Credit VaR for a Two-Loan Portfolio
> A bank holds a two-loan portfolio valued initially at $\$20\text{ million}$: $\$10\text{ million}$ in Loan A (rated A, with a $4\%$ real-world one-year default probability) and $\$10\text{ million}$ in Loan B (rated BB, with a $6\%$ real-world one-year default probability). In a Monte Carlo simulation of $10{,}000$ joint rating scenarios over a one-year horizon, a defaulting loan recovers $40\%$ of its exposure ($\$4\text{ million}$), while non-defaulting loans are valued at mark-to-market credit spreads under risk-neutral pricing. Sorting all $10{,}000$ simulated horizon portfolio values from worst to best, the $5\text{th}$ percentile portfolio value is $\$18.5\text{ million}$. Calculate the one-year $95\%$ Credit VaR of the portfolio.

**Solution:**
We begin with an initial portfolio value of $V_0 = \$20\text{ million}$. Across $10{,}000$ joint scenarios generated with real-world migration and default probabilities and priced at the one-year horizon using risk-neutral credit spreads (or the $40\%$ recovery valuation of $\$4\text{ million}$ upon default), the $5\text{th}$ percentile worst-case portfolio value is $V_{5\%} = \$18.5\text{ million}$. Since $95\%$ of all simulated scenarios finish at or above $\$18.5\text{ million}$, the maximum credit loss not exceeded with $95\%$ confidence is the shortfall from initial value:
$$
\begin{aligned}
\text{Credit VaR}_{95\%} &= V_0 - V_{5\%} \\
&= \$20.0\text{ million} - \$18.5\text{ million} \\
&= \$1.5\text{ million}
\end{aligned}
$$
Thus, the portfolio's one-year $95\%$ Credit VaR is $\$1.5\text{ million}$. $\blacksquare$

### AI and ML in Modern Credit VaR Practice

In modern banking practice, machine learning enhances traditional Credit VaR pipelines in four key ways: estimating more precise real-world default and migration probabilities using rich borrower and macroeconomic features rather than simple historical averages; accelerating heavy Monte Carlo engines through **ML surrogate models**; capturing regime shifts in stressed credit correlations dynamically instead of assuming static correlation; and running automated model validation pipelines that continuously check Credit VaR estimates against realized default and downgrade experience.

## Multi-Period Credit Risk Assessment

A one-year Credit VaR snapshot is useful for annual capital planning, yet real loan books and bond portfolios contain facilities maturing in three, five, or ten years. Consider a commercial bank holding a $\$50\text{ million}$ single-A corporate bond with a five-year maturity. According to Moody's historical data (1970–2013), an A-rated company has only a $0.06\%$ one-year default probability—making the bond look almost risk-free over the next twelve months.

A common mistake is to scale that annual risk linearly by multiplying $0.06\% \times 5 = 0.30\%$. Why is linear scaling mathematically wrong? Because a borrower does not stay frozen at an A rating for five years. During years one through four, the borrower can be downgraded to Baa or Ba, where its subsequent annual probability of default is vastly higher. Credit decay compounds **non-linearly** across intermediate migration paths, and Basel regulations explicitly require banks to account for this longer-horizon migration exposure through maturity adjustments.

### Historical One-Year Transition Matrix and Matrix Powers

To see the scale of one-year rating stability versus default risk across credit grades, look at key entries from Moody's historical one-year transition matrix (1970–2013):

| Initial Rating | Stay in Same Rating ($1$-Year) | $1$-Year Default Probability |
| :--- | :---: | :---: |
| **Aaa** | $90.65\%$ | $0.00\%$ |
| **A** | $90.73\%$ | $0.06\%$ |
| **Baa** | $90.27\%$ | $0.18\%$ |
| **Ba** | $83.45\%$ | $1.16\%$ |
| **B** | $82.90\%$ | $4.18\%$ |
| **Caa** | $71.07\%$ | $14.55\%$ |

How do we project a one-year transition matrix $P$ across an arbitrary multi-year horizon without manually enumerating millions of intermediate rating trajectories? If we assume that rating transitions in one period are independent of transitions in prior periods (the **Markov property**), matrix multiplication handles every possible intermediate path automatically.

> [!theorem] Multi-Period Transition Matrix Propagation (Markov Power Law)
> Let $P$ denote the one-year rating transition matrix, where entry $P_{ij}$ is the probability of migrating from rating $i$ to rating $j$ over one year. Under period-to-period independence (the Markov property):
> 1. **Multi-Year Horizon ($n$ years):** The $n$-year transition matrix is the $n\text{th}$ matrix power of $P$:
>    $$
>    P^{(n)} = P^n
>    $$
>    In particular, the five-year transition matrix is $P^{(5)} = P^5$.
> 2. **Sub-Annual Horizon ($1/k$ of a year):** The transition matrix for a shorter period of length $1/k$ years is given by the fractional matrix root:
>    $$
>    P^{(1/k)} = P^{1/k}
>    $$
>    Thus, a six-month matrix is $P^{1/2}$, a three-month (quarterly) matrix is $P^{1/4}$, and a one-month matrix is $P^{1/12}$.

Let's see what happens when we apply this propagation to Moody's data:

- **Two-Year Horizon ($P^2$):** For a single-A borrower, the probability of remaining A-rated drops from $90.73\%$ (1 year) to $82.32\%$ (2 years), while cumulative default probability rises by capturing both direct defaults and indirect defaults via intermediate downgrades to Baa or Ba.
- **Five-Year Horizon ($P^5$):** For an initially Aaa-rated borrower, the probability of still holding Aaa after five years falls from $90.65\%$ to roughly $61.83\%$, and its cumulative default probability rises from $0.00\%$ to about $0.04\%$. Returning to our $\$50\text{ million}$ single-A corporate bond, a one-year view implies an expected loss of just $\$30{,}000$, whereas scaling across the full five-year holding period via matrix powers reveals a five-year expected loss of $\$1.05\text{ million}$ ($2.1\%$ of portfolio value)—demonstrating how severely horizon mismatch can undercapitalize a bank.
- **Sub-Annual Horizon ($P^{1/12}$):** Over a short one-month window, genuine credit quality changes are rare; taking the twelfth root of $P$ shows an A-rated company has a $99.17\%$ probability of remaining A-rated after one month (compared to $90.73\%$ over a full year).

> [!example] Example: Building a Two-Year Transition Probability
> Consider a simplified three-state one-year rating transition matrix consisting of states A, B, and Default (D):
> - From **A**: $92\%$ stay in A, $6\%$ move to B, and $2\%$ move to Default.
> - From **B**: $4\%$ move to A, $88\%$ stay in B, and $8\%$ move to Default.
> - From **Default**: $100\%$ stay in Default (absorbing state).
>
> Calculate the two-year cumulative probability that an initially A-rated borrower ends up in Default.

**Solution:**
Under the Markov assumption, the entry $(A, D)$ of the two-year transition matrix $P^2$ sums the probabilities of all distinct two-step paths starting at A and ending at Default:
$$
P^{(2)}(A \to D) = P(A \to A)P(A \to D) + P(A \to B)P(B \to D) + P(A \to D)P(D \to D)
$$
Evaluating each path individually:
1. **Stay A in Year 1, then default in Year 2 ($A \to A \to D$):** $0.92 \times 0.02 = 0.0184$.
2. **Downgrade to B in Year 1, then default in Year 2 ($A \to B \to D$):** $0.06 \times 0.08 = 0.0048$.
3. **Default directly in Year 1 and remain in Default ($A \to D \to D$):** $0.02 \times 1.00 = 0.0200$.

Summing all three paths gives:
$$
\begin{aligned}
P^{(2)}(A \to D) &= 0.0184 + 0.0048 + 0.0200 \\
&= 0.0432 = 4.32\%
\end{aligned}
$$
Notice the non-linear compounding: the two-year default probability is $4.32\%$, exceeding twice the one-year rate ($4.00\%$) specifically because of the indirect downgrade path $A \to B \to D$ ($0.48\%$). $\blacksquare$

### Caveat: The Markov Independence Assumption and Ratings Momentum

While raising $P$ to a power is computationally elegant, we need to ask a critical empirical question: *are rating transitions truly independent from one year to the next?* In real credit markets, the answer is no.

> [!warning] Ratings Momentum
> **Ratings momentum** is the empirical phenomenon whereby a company that has been downgraded recently is significantly more likely to suffer a further downgrade (or default) in the near future than a company that has stably held the same rating for years. This violates the strict Markov independence assumption behind matrix powers.

Comparing matrix-derived five-year transition matrices ($P^5$) against actual published five-year agency data shows that the Markov approximation is still reasonably close for most practical purposes, but matrix-derived multi-year default probabilities tend to be **slightly lower than actual realized rates**, precisely because of ratings momentum.

> [!example] Example: Interpreting Ratings Momentum
> A company was rated Baa (BBB) two years ago, was downgraded to Ba (BB) one year ago, and a risk analyst is now assessing the probability of a further downgrade this year. Under the standard one-year transition matrix, a BB-rated firm has a baseline $12\%$ probability of downgrade. How should the analyst interpret and use this estimate?

**Solution:**
Under the strict Markov independence assumption underlying simple matrix-power calculations, the borrower's downgrade probability this year depends solely on its current Ba/BB rating, yielding the $12\%$ baseline estimate and ignoring its recent trajectory. However, empirical credit studies demonstrate **ratings momentum**: a borrower that was downgraded last year faces a materially higher likelihood of another near-term downgrade than a peer that has held a BB rating steadily for years. Consequently, the analyst should treat the matrix-derived $12\%$ figure as a reasonable baseline floor rather than the final answer, recognizing that it likely understates true near-term downgrade risk and applying an upward qualitative or model-based adjustment overlay where appropriate. $\blacksquare$

### From Transition Matrices to Portfolio Credit VaR Models

Multi-period rating transition matrices form the shared architectural input for the two major portfolio Credit VaR frameworks we study next, though each model uses the matrix differently: **CreditMetrics** uses the *entire* transition matrix (upgrades, downgrades, and defaults) to construct a mark-to-market loss distribution, whereas **CreditRisk+** extracts only the *default column* to build an actuarial default-mode model. In modern practice, banks further enhance multi-period migration modeling with **ML survival and hazard models** (relaxing strict Markov independence), **macro-conditioned neural networks and time-series models** (adjusting transitions across the economic cycle), and **automated backtesting pipelines** that flag ratings momentum distortions over time.

---

# 12.2 The CreditMetrics Framework

## Mark-to-Market Approach to Credit Risk

Suppose a bank holds a $\$5\text{ million}$ corporate bond issued by an A-rated company, and midway through the year severe industry headwinds trigger a rating downgrade from A to BBB. Every coupon payment still arrives on time—no default has occurred. Under a traditional default-only model, this event registers as a **zero loss** because credit risk is viewed as a binary step function (zero loss until sudden default). Yet ask any portfolio manager and they will tell you immediately that real economic damage has already occurred: the market value of the bond has dropped right in front of their eyes.

To solve this limitation, **JPMorgan proposed CreditMetrics in 1997**. CreditMetrics adopts a **mark-to-market (MTM) approach** to portfolio credit risk, quantifying value changes from both rating migrations (upgrades and downgrades) and outright defaults.

### Why Downgrades Destroy Value: Credit Spread Term Structures

Why does a downgrade immediately reduce the value of a performing bond or loan? The bridge from credit rating to market price is the **credit spread**—the extra yield investors demand above the risk-free rate to compensate for default risk. Lower-rated debt carries wider credit spreads. When a borrower is downgraded from A to BBB, discounting its fixed remaining cash flows at the wider BBB credit spread lowers its present value immediately, inflicting a mark-to-market loss.

To perform this revaluation systematically across any bond or loan maturity, CreditMetrics requires a **term structure of credit spreads** for every rating category—essentially a lookup matrix mapping each simulated rating and cash-flow maturity to an appropriate discount rate. A simple implementation assumes today's observed spread curves remain unchanged at the horizon date; a more sophisticated extension links all credit spreads linearly to a stochastic **credit spread index** with its own probability distribution.

### The Core Monte Carlo Simulation Architecture

How does CreditMetrics build a one-year Credit VaR for a multi-counterparty portfolio? It runs tens of thousands of Monte Carlo simulation trials. Starting at time $t = 0$ with each counterparty's initial rating and exposures, every trial determines a simulated end-of-year rating for each counterparty (drawn using the correlated transition process examined in the next section) and then applies a **dual-outcome valuation mechanism**:

1. **Non-Default Outcome (Migration or Stability):** If a counterparty finishes Year 1 in any non-default rating, all remaining cash flows with that counterparty are revalued at the one-year horizon using the credit spread term structure of its new simulated rating:
   $$
   \text{MTM Credit Loss} = PV_{\text{old rating baseline}} - PV_{\text{new simulated rating}}
   $$
   A downgrade widens the spread and lowers $PV_{\text{new}}$, creating a positive loss; an upgrade narrows the spread and raises $PV_{\text{new}}$, producing a negative loss (a mark-to-market gain).
2. **Default Outcome:** If a counterparty enters default during the year, revaluation gives way to the standard Loss Given Default (LGD) formula:
   $$
   \text{Default Credit Loss} = \text{EAD} \times (1 - R)
   $$
   where $\text{EAD}$ is Exposure at Default and $R$ is the recovery rate reclaimed through legal proceedings or collateral liquidation.

### Handling OTC Derivatives Counterparties

Loans and fixed-rate bonds have deterministic future cash flows, but over-the-counter (OTC) derivatives have path-dependent, stochastic exposures. CreditMetrics accommodates derivatives counterparties by extending the **Credit Valuation Adjustment (CVA)** framework. Future time from the one-year horizon onward is partitioned into forward intervals $i$. For each interval, let $q_i$ denote the interval default probability, $v_i$ denote the present value of expected net exposure (after collateral), and $R$ denote the recovery rate. As viewed from time zero, the expected cost of defaults from the one-year point onward is:
$$
\text{Expected Default Cost} = \sum_i (1 - R) q_i v_i
$$
Summing these interval losses brings complex OTC derivatives seamlessly into the exact same portfolio Credit VaR engine as loans and bonds.

### Aggregating Into the Portfolio Loss Distribution

On each simulation trial, the individual credit losses (or gains) across all counterparties—whether from spread revaluation or outright default—are summed to obtain the total portfolio loss for that trial. Stacking the results of $10{,}000$ or more trials builds a continuous empirical **portfolio loss distribution** composed of two distinct regimes: over $90\%$ of trials cluster on the left with small gains or modest migration losses, while a small fraction of trials populate a heavy right tail caused by severe joint default events. Reading the target quantile (such as the $99\text{th}$ percentile) directly from this distribution gives the portfolio's one-year Credit VaR.

> [!example] Example: Revaluation Loss From a Downgrade
> A bank holds a $\$5\text{ million}$, five-year bond issued by an A-rated corporation paying a $4\%$ annual coupon. The benchmark risk-free rate is $3\%$, five-year A-rated credit spreads are $60\text{ bps}$ ($0.60\%$), and five-year BBB-rated spreads are $120\text{ bps}$ ($1.20\%$). On a CreditMetrics simulation trial, the issuer is downgraded from A to BBB at the one-year point without defaulting. Explain how CreditMetrics calculates the credit loss on this trial and identify the resulting valuation impact.

**Solution:**
Because the borrower survives Year 1 without defaulting, CreditMetrics applies the mark-to-market revaluation branch rather than the LGD default formula. First, we identify the updated discount rate corresponding to the borrower's new BBB rating by adding the wider BBB credit spread to the risk-free rate:
$$
r_{\text{BBB}} = 3.0\% + 1.2\% = 4.2\%
$$
compared to the baseline A-rated discount rate of $3.0\% + 0.6\% = 3.6\%$. Next, discounting the bond's remaining four years of coupon and principal cash flows at the wider $4.2\%$ discount rate reduces the bond's present value to $\$4{,}914{,}000$ (per the lecture's revaluation baseline), inflicting an immediate mark-to-market credit loss of $\$73{,}000$ relative to its unchanged A-rated valuation—even though every coupon payment remains completely current. $\blacksquare$

> [!example] Example: Comparing a Default Trial to a Non-Default Trial
> A bank runs two CreditMetrics simulation trials on the same $\$10\text{ million}$ corporate exposure assuming a $40\%$ recovery rate:
> - **Trial 1 (Default):** The counterparty defaults during the year.
> - **Trial 2 (Downgrade, No Default):** The counterparty is downgraded to BB but survives the year, resulting in a mark-to-market revaluation loss of $\$0.8\text{ million}$.
>
> Compute the loss in Trial 1 and contrast the two trials to explain the shape of a CreditMetrics loss distribution.

**Solution:**
In Trial 1, because default occurs, CreditMetrics applies the LGD formula:
$$
\begin{aligned}
\text{Credit Loss}_{\text{Trial 1}} &= \text{EAD} \times (1 - R) \\
&= \$10\text{ million} \times (1 - 0.40) \\
&= \$6.0\text{ million}
\end{aligned}
$$
In Trial 2, the counterparty survives in a lower rating grade, so the wider BB credit spread produces a far smaller revaluation loss of $\$0.8\text{ million}$. Comparing the two outcomes, the default loss ($\$6.0\text{ million}$) is $7.5$ times larger than the downgrade loss ($\$0.8\text{ million}$). This stark contrast explains why a CreditMetrics portfolio loss distribution combines a large mass of modest migration gains and losses in the body with a severe, heavy right-hand tail driven by relatively rare default trials. $\blacksquare$

### AI and ML Enhancements to Mark-to-Market CreditMetrics

Full Monte Carlo revaluation across large enterprise portfolios historically required hours of cluster computation. Modern banks accelerate CreditMetrics using **machine learning surrogate models** that approximate complex revaluations in milliseconds for real-time intraday limit setting and what-if stress testing, **predictive ML models** that generate dynamic recovery rates and credit spread term structures for thinly-traded or unrated counterparties, and **cloud-based distributed computing** to execute far larger trial counts for superior tail precision.

## Migration-Based Valuation Changes and Correlated Simulation

So far we have seen how CreditMetrics values a single counterparty once its new rating is known. Now we unpack the mathematical engine at the heart of CreditMetrics: *how do we simulate correlated rating transitions simultaneously across an entire portfolio?*

### Correlated Migrations via the Gaussian Copula

Suppose a bank lends to two firms in seemingly separate sectors—say, an airline and a retailer. Under macroeconomic stress, their equity returns decline together, pulling both companies toward lower credit ratings at the same time. Assuming independent migrations would drastically understate the probability of joint downgrades and cluster defaults.

Because day-to-day changes in unobservable credit quality cannot be directly observed, CreditMetrics relies on a **Gaussian copula** parameterized by **observable equity return correlations**. If an A-rated company and a B-rated company have an empirical equity return correlation of $\rho = 0.2$, then on each simulation trial CreditMetrics draws a pair of standard normal variables $(x_A, x_B)$ from a bivariate standard normal distribution with correlation $\rho = 0.2$.

### Mapping Transition Probabilities to Standard Normal Thresholds

How does a continuous standard normal draw $x$ translate into a discrete rating category like Aaa, Aa, A, or Default? CreditMetrics slices the standard normal distribution (total area $= 1$) from left to right using the cumulative probabilities from each borrower's row of the one-year transition matrix, converting them into exact boundary thresholds via the inverse standard normal CDF, $N^{-1}(\cdot)$.

> [!abstract] Definition: CreditMetrics Rating Threshold Mapping
> For a borrower with one-year transition probabilities $p_1, p_2, \dots, p_K$ ordered from highest rating (Aaa) to Default, the standard normal threshold separating category $k$ from category $k+1$ is:
> $$
> z_k = N^{-1}\!\left(\sum_{j=1}^{k} p_j\right)
> $$
> The borrower ends the year in rating category $k$ whenever its correlated standard normal draw $x$ falls in the interval $(z_{k-1}, z_k]$.

Let's walk through the exact threshold derivations for an **A-rated company** versus a **B-rated company** using Moody's transition probabilities:

1. **A-Rated Company:** From the one-year transition matrix, the probabilities of migrating to Aaa, Aa, or staying A are $0.06\%$, $2.56\%$, and $90.73\%$, respectively. Converting cumulative probabilities into standard normal quantiles:
   $$
   \begin{aligned}
   z_{\text{Aaa}} &= N^{-1}(0.0006) = -3.2389 \\
   z_{\text{Aa}} &= N^{-1}(0.0006 + 0.0256) = N^{-1}(0.0262) = -1.9398 \\
   z_{\text{A}} &= N^{-1}(0.0006 + 0.0256 + 0.9073) = N^{-1}(0.9335) = +1.5024
   \end{aligned}
   $$
   Thus, the A-rated firm upgrades to Aaa if $x_A < -3.2389$, upgrades to Aa if $-3.2389 < x_A \le -1.9398$, remains A if $-1.9398 < x_A \le 1.5024$, and continues down the rating scale until it **defaults only when $x_A > +3.2389$**.

2. **B-Rated Company:** From the same transition matrix, the probabilities of jumping to Aaa, Aa, or A are much smaller—$0.01\%$, $0.03\%$, and $0.12\%$, respectively:
   $$
   \begin{aligned}
   z_{\text{Aaa}} &= N^{-1}(0.0001) = -3.7190 \\
   z_{\text{Aa}} &= N^{-1}(0.0001 + 0.0003) = N^{-1}(0.0004) = -3.3528 \\
   z_{\text{A}} &= N^{-1}(0.0001 + 0.0003 + 0.0012) = N^{-1}(0.0016) = -2.9478
   \end{aligned}
   $$
   Crucially, look at the opposite tail: the B-rated firm **defaults whenever $x_B > +1.7302$**—a dramatically lower threshold than $+3.2389$, reflecting its much higher underlying probability of default and compressed distance to default.

Geometrically, imagine plotting $x_A$ on the horizontal axis and $x_B$ on the vertical axis. Vertical and horizontal threshold lines partition this 2D plane into a grid of joint rating boxes. Because $x_A$ and $x_B$ are positively correlated ($\rho = 0.2$), simulated pairs form a **tilted ellipse** rather than a circle, pushing simultaneous downward migrations and joint defaults into the upper-right quadrant far more frequently than independent sampling would ever allow.

> [!example] Example: Deriving Rating Thresholds for a Baa-Rated Company
> From a one-year rating transition matrix, a Baa-rated company has a $0.04\%$ probability of migrating to Aaa, a $0.18\%$ probability of migrating to Aa, and a $4.20\%$ probability of migrating to A. Derive the standard normal thresholds $z_{\text{Aaa}}$, $z_{\text{Aa}}$, and $z_{\text{A}}$, and explain how a sampled variable $x$ determines the company's new rating.

**Solution:**
We accumulate the transition probabilities from the top rating downward and apply the inverse standard normal CDF $N^{-1}(\cdot)$ to each cumulative total:
$$
\begin{aligned}
z_{\text{Aaa}} &= N^{-1}(0.0004) \approx -3.353 \\
z_{\text{Aa}} &= N^{-1}(0.0004 + 0.0018) = N^{-1}(0.0022) \approx -2.848 \\
z_{\text{A}} &= N^{-1}(0.0022 + 0.0420) = N^{-1}(0.0442) \approx -1.703
\end{aligned}
$$
On any simulation trial, the Baa-rated borrower is upgraded to Aaa if $x < -3.353$, upgraded to Aa if $-3.353 \le x < -2.848$, upgraded to A if $-2.848 \le x < -1.703$, and mapped to Baa or lower grades for values above $-1.703$. Each interval's probability mass under the standard normal curve matches the transition matrix exactly. $\blacksquare$

> [!example] Example: Correlated Simulation Outcomes for Two Counterparties
> Consider two counterparties sampled jointly from a bivariate standard normal Gaussian copula with equity return correlation $\rho = 0.2$:
> - An A-rated company (defaulting when $x_A > 3.2389$) and a B-rated company (defaulting when $x_B > 1.7302$).
> - Consider also three illustrative correlated simulation trials for a pair of firms: Trial 1 draws $(x_A, x_B) = (1.2, 0.8)$, Trial 2 draws $(-0.5, -0.3)$, and Trial 3 draws $(3.5, 1.8)$.
>
> Explain the impact of $\rho = 0.2$ on joint defaults and interpret the outcomes across the three trials.

**Solution:**
Because $x_A$ and $x_B$ carry a positive correlation of $\rho = 0.2$, a trial producing a high positive realization for one borrower is meaningfully more likely to produce a high positive realization for the other compared to independent draws. Even though both default thresholds ($3.2389$ and $1.7302$) lie deep in the right tail, positive correlation raises the joint default probability substantially above the product of individual default probabilities. Examining the three illustrative trials:
- **Trial 1 $(1.2, 0.8)$:** Moderate positive shocks push both counterparties downward simultaneously (illustrative of a joint downgrade scenario, e.g., A $\to$ BBB and BBB $\to$ BB in a paired setup, without triggering default).
- **Trial 2 $(-0.5, -0.3)$:** Mild negative draws near the center keep both counterparties safely inside their original rating bands.
- **Trial 3 $(3.5, 1.8)$:** A severe systemic shock pushes $x_A = 3.5 > 3.2389$ and $x_B = 1.8 > 1.7302$ simultaneously, triggering a **joint default** of both counterparties.

Repeating thousands of correlated trials and aggregating losses builds a portfolio loss distribution that captures genuine systemic clustering. $\blacksquare$

### Valuing Non-Default Migration Outcomes via Forward Default Probabilities

When a counterparty survives Year 1 without defaulting, we can also express its mark-to-market credit loss directly in terms of forward interval default probabilities implied by its new credit spread curve.

> [!theorem] CreditMetrics Non-Default Migration Loss Formula
> If a counterparty survives the first year and transitions to a new rating whose credit spread term structure implies updated forward default probabilities $q_i^*$ (compared to the original forward probabilities $q_i$), the credit loss on that trial from Year 1 onward is:
> $$
> \text{Credit Loss (no default, from Year 1 onward)} = \sum_i (1 - R)(q_i^* - q_i) v_i
> $$
> where $R$ is the recovery rate and $v_i$ is the present value of expected exposure in forward interval $i$.

Notice how cleanly this formula works in both directions! If the counterparty is downgraded, its credit spreads widen so $q_i^* > q_i$, producing a positive valuation loss. Conversely, if the counterparty is upgraded—or even remains stable when time passes favorably—we can have $q_i^* < q_i$, yielding a **negative credit loss (a mark-to-market gain)**. Migration risk genuinely cuts both ways.

### Comparing Loss Distribution Shapes and ML Acceleration

Bringing correlation and migration together reveals three distinct portfolio loss distribution shapes:

1. **Independent Migration Model:** Produces a narrow, light-tailed curve that drastically underestimates capital needs.
2. **Default-Only Model:** Captures extreme losses in the far right tail, but misses the intermediate region of credit deterioration completely.
3. **CreditMetrics (Correlated MTM):** Generates a positively skewed, fat-tailed distribution featuring a **distinct secondary hump** representing correlated migration losses alongside the far-tail joint default regime—capturing the full spectrum of credit risk.

Because simulating thousands of correlated counterparties creates severe computational bottlenecks, modern institutions deploy four ML-driven refinements: estimating **dynamic, time-varying equity correlation matrices** from rolling return windows rather than static historical correlations; applying **variance reduction techniques** (such as importance sampling) to concentrate simulation draws in the high-loss tail; training **neural network approximators** on past simulation runs to predict entire portfolio loss distributions directly from portfolio composition in milliseconds; and deploying **explainability tools** to trace large simulated tail losses back to the specific correlated migrations that drove them.

---

# 12.3 The CreditRisk+ Model

## Actuarial Default-Mode Framework

Now shift perspective from a corporate bond desk to a retail bank managing tens of thousands—or millions—of small credit cards, mortgages, and personal loans. Tracking daily credit spread curves and rating migration matrices for every individual micro-loan would create massive operational overhead with little practical benefit. Banks need a streamlined, ultra-fast framework designed specifically for discrete default events in large, granular books.

Proposed by **Credit Suisse Financial Products in 1997**, **CreditRisk+** takes an entirely different philosophy from CreditMetrics. Rather than borrowing from market-risk valuation, CreditRisk+ borrows analytic approximations long established in the **insurance and actuarial industry**. Just as a life insurer holding one million policies does not track each policyholder's daily health trajectory—instead modeling the aggregate frequency of discrete claim events—CreditRisk+ treats every loan as an exposure and every default as a discrete claim event.

> [!abstract] Definition: Default-Mode Framework (CreditRisk+)
> A **default-mode model** reduces credit risk for each obligor over the risk horizon to a binary, two-state Bernoulli outcome:
> - **State $0$ (Survival):** Occurs with probability $1 - q$, generating zero credit loss.
> - **State $1$ (Default):** Occurs with probability $q$, generating the full loss $\text{EAD} \times (1 - R)$.
>
> Intermediate credit rating upgrades and downgrades are ignored entirely.

### Loss Recognition Timing vs. Long-Term Equivalence

Wait—if CreditRisk+ ignores downgrades while CreditMetrics counts them immediately, does that mean one model predicts higher total losses than the other? Surprisingly, **no**. Suppose CreditMetrics and CreditRisk+ were built on identical underlying assumptions. In theory, they should predict the **same total probability distribution of losses over the long term**. What truly differs is the **timing of loss recognition**:

- Imagine a loan rated A at origination, downgraded to BBB in Year 1, downgraded further to B in Year 2, and defaulting in Year 3.
- **CreditMetrics** recognizes partial mark-to-market revaluation losses in Year 1 and Year 2 as spreads widen, followed by the final recovery loss in Year 3 (early, time-phased risk recognition).
- **CreditRisk+** (like Vasicek's model) records zero loss in Years 1 and 2, then hits the portfolio with the entire cliff-edge loss in Year 3 when default actually occurs.

Because CreditRisk+ bypasses intermediate rating states, its data footprint shrinks dramatically. Whereas CreditMetrics requires at least five complex data layers (full transition matrices, credit spread term structures across every rating class, equity return correlations, individual ratings, and recovery distributions), CreditRisk+ requires only **three basic portfolio inputs**: total exposure count $n$, average default probability $q$, and default-rate uncertainty $\sigma_q$. Analytically solving the loss distribution using Poisson polynomial equations takes **milliseconds on a standard workstation**, compared to hours of heavy Monte Carlo simulation for CreditMetrics.

> [!example] Example: Loss Timing Under CreditRisk+
> Consider two scenarios:
> 1. A single loan rated A at origination is downgraded to BBB in Year 1, downgraded to B in Year 2, and defaults in Year 3.
> 2. A portfolio holds three $\$1\text{ million}$ loans initially rated A, BBB, and B, each with a $40\%$ recovery rate. In Year 1, Loan A downgrades to BBB and Loan BBB downgrades to B. In Year 2, Loan B defaults while Loan A downgrades to B.
>
> Determine the credit losses recognized each year under CreditRisk+.

**Solution:**
Under CreditRisk+'s default-mode framework, credit loss is recognized exclusively in the period when an actual default occurs; downgrades carry zero recognized loss.
1. **Single-Loan Trajectory:** CreditRisk+ recognizes $\$0$ loss in Year 1 (downgrade to BBB) and $\$0$ loss in Year 2 (downgrade to B). In Year 3, upon default, it recognizes the entire credit loss $\text{EAD} \times (1 - R)$ at once (contrasting with CreditMetrics, which spreads partial revaluation losses across Years 1 and 2 before Year 3).
2. **Three-Loan Portfolio:**
   - **Year 1:** Both rating changes (A $\to$ BBB and BBB $\to$ B) are non-default downgrades, so CreditRisk+ recognizes **$\$0$** total loss.
   - **Year 2:** Loan A's further downgrade to B still generates $\$0$ recognized loss. Loan B defaults, triggering a loss of:
     $$
     \text{Loss}_{\text{Year 2}} = \$1{,}000{,}000 \times (1 - 0.40) = \$600{,}000
     $$
   Thus, CreditRisk+ records $\$0$ in Year 1 and $\$600{,}000$ in Year 2. $\blacksquare$

### From the Binomial Distribution to the Poisson Approximation

Suppose a bank holds $n$ independent loans, each with one-year default probability $q$, so each loan is a simple Bernoulli trial and the expected number of defaults is $\lambda = qn$. Counting the exact number of defaults $m$ across $n$ loans follows the classic **binomial distribution**:
$$
P(m \text{ defaults}) = \binom{n}{m} q^m (1 - q)^{n - m}
$$
For a tiny portfolio of $n = 5$ loans with $m = 2$ defaults, this is effortless: there are $\binom{5}{2} = 10$ distinct ways two defaults can occur, each with probability $q^2(1-q)^3$, giving $10 q^2 (1-q)^3$. However, for a real retail book with $n = 10{,}000$ loans, evaluating factorials like $10{,}000!$ creates a severe computational bottleneck.

Here is where the **Law of Rare Events** rescues us: when the number of exposures $n$ is large and the individual default probability $q$ is small, the two-parameter binomial distribution converges smoothly to the single-parameter **Poisson distribution**.

> [!theorem] Poisson Approximation for Portfolio Default Counts
> When a portfolio contains a large number of exposures $n$ and each exposure has a small default probability $q$, the probability of observing exactly $m$ defaults over the horizon is closely approximated by:
> $$
> P(m \text{ defaults}) = \frac{e^{-qn}(qn)^m}{m!}
> $$
> where $\lambda = qn$ is the expected number of defaults. Remarkably, this approximation remains accurate even when default probabilities vary somewhat across individual loans, provided every probability is small and $q$ is set equal to the portfolio's average default probability.

> [!example] Example: When the Poisson Approximation Applies
> A bank manages two credit books:
> - **Portfolio X:** $50$ large corporate loans, each with a $5\%$ annual default probability.
> - **Portfolio Y:** $10{,}000$ small retail mortgages, each with a $0.3\%$ annual default probability.
>
> Evaluate the suitability of the CreditRisk+ Poisson approximation for each portfolio.

**Solution:**
The Poisson approximation to the binomial distribution requires $n$ to be large and $q$ to be small:
1. **Portfolio X ($n = 50, q = 0.05$):** Here $n$ is relatively small and $q = 5\%$ is not especially small, causing noticeable divergence between Poisson and exact binomial tail probabilities. The Poisson approximation is therefore a poor fit here.
2. **Portfolio Y ($n = 10{,}000, q = 0.003$):** Here $n$ is massive and $q$ is tiny ($0.3\%$). The Poisson formula $P(m) = e^{-qn}(qn)^m / m!$ matches the exact binomial distribution almost perfectly (with error under $1\%$).

This demonstrates precisely why CreditRisk+ is ideally suited to large, granular retail portfolios like Portfolio Y, where the Poisson assumption is mathematically justified and operationally far lighter than tracking individual rating migrations. $\blacksquare$

### ML Segmentation and Hybrid Enterprise Architecture

Modern banks enhance CreditRisk+ by replacing a single portfolio-wide $q$ with **machine learning classification models** that estimate dynamic, segment-specific default probabilities ($q_{\text{prime}}$, $q_{\text{near-prime}}$, $q_{\text{subprime}}$). Each segment feeds its own Poisson engine, and the resulting distributions are aggregated into a portfolio loss curve. Moreover, rather than viewing CreditRisk+ and CreditMetrics as mutually exclusive rivals, leading institutions deploy a **hybrid dual-model architecture**: CreditRisk+ runs as the high-speed operational engine for daily intraday limit monitoring and real-time loan origination checks, while CreditMetrics operates as the strategic engine for monthly or quarterly capital planning and migration stress testing.

## Poisson Distribution, Stochastic Default Rates, and Loss Modelling

Let's now push the math of CreditRisk+ one step deeper—because a pure Poisson model with a *fixed* default rate hides a major real-world danger.

### Why Averages and Normal Approximations Fail

Consider a bank managing $n = 10{,}000$ commercial loans with an average annual default probability of $q = 0.04\%$, yielding an expected count of $qn = 4$ defaults per year. Under Basel frameworks, banks cannot merely reserve for the average of $4$ defaults; they must hold capital to survive an extreme $1$-in-$1{,}000$-year event—the **$99.9\text{th}$ percentile** of the loss distribution.

A tempting shortcut is to approximate default counts with a symmetric normal (Gaussian) bell curve. Using the Poisson variance equal to its mean ($\text{std dev} = \sqrt{4} = 2$), a standard Gaussian quantile ($z_{0.999} \approx 3.09$) suggests:
$$
4 + 3.09 \times 2 \approx 10 \text{ defaults}
$$
Why is this normal shortcut dangerously wrong? Because credit default counts are strictly non-negative, strongly right-skewed, and prone to systemic clustering during recessions. A symmetric bell curve drastically understates extreme tail risk. Let's first evaluate the exact pure Poisson model before relaxing its fixed-rate assumption.

> [!example] Example: Calculating Poisson Default Probabilities
> A large granular loan portfolio has an expected number of defaults $qn = 4$ over a one-year horizon, with no uncertainty about the average default rate ($\sigma = 0$). Using the Poisson formula, calculate the exact probability of observing $0$, $3$, and $6$ defaults.

**Solution:**
Applying $P(m \text{ defaults}) = \dfrac{e^{-qn}(qn)^m}{m!}$ with $qn = 4$ and $e^{-4} \approx 0.018316$:
1. **Exactly $0$ defaults:**
   $$
   P(0) = \frac{e^{-4} \cdot 4^0}{0!} = 0.018316 \times \frac{1}{1} \approx 0.0183 = 1.83\%
   $$
2. **Exactly $3$ defaults:**
   $$
   P(3) = \frac{e^{-4} \cdot 4^3}{3!} = 0.018316 \times \frac{64}{6} \approx 0.1953 = 19.53\%
   $$
3. **Exactly $6$ defaults:**
   $$
   P(6) = \frac{e^{-4} \cdot 4^6}{6!} = 0.018316 \times \frac{4096}{720} \approx 0.1042 = 10.42\%
   $$
Notice how rapidly the pure Poisson probabilities decay past the mean of $4$ defaults, producing a relatively thin right tail. $\blacksquare$

### Incorporating Default Rate Uncertainty: Gamma-Poisson Mixture

Why is the pure Poisson tail still too thin? Because it assumes the expected default count $qn$ is fixed and known with certainty ($\sigma = 0$). In the real economy, default rates fluctuate dramatically across business cycles. To capture this macroeconomic volatility, CreditRisk+ treats the expected number of defaults $qn$ itself as a **random variable following a Gamma distribution** with mean $\mu$ and standard deviation $\sigma$.

> [!theorem] Compound Gamma-Poisson Model (Negative Binomial Distribution)
> When the conditional number of defaults given expected count $\lambda = qn$ follows a $\text{Poisson}(\lambda)$ distribution, and $\lambda$ itself is uncertain and follows a **Gamma distribution** with mean $\mu$ and standard deviation $\sigma$, integrating the Poisson distribution over all possible Gamma-distributed values of $\lambda$ yields a **Negative Binomial distribution**.

This compound distribution merges bottom-up loan-level randomness with top-down macroeconomic uncertainty. Look at what happens to our portfolio with an average of $\mu = 4$ expected defaults as the standard deviation $\sigma$ of the default rate increases:

| Std. Dev. of Expected Defaults ($\sigma$) | Probability of $0$ Defaults | $99.9\text{th}$ Percentile (# Defaults) |
| :--- | :---: | :---: |
| $\sigma = 0$ (Pure Poisson, no uncertainty) | $1.83\%$ | $11$ |
| $\sigma = 1.0$ (Mild uncertainty) | $2.81\%$ | $13$ |
| $\sigma = 5.0$ (High uncertainty) | $28.14\%$ | $39$ |
| $\sigma = 10.0$ (Severe uncertainty) | $59.38\%$ | $98$ |

Pause and study that table—it contains three of the most striking insights in all of portfolio credit risk:

1. **Explosive Tail Fattening:** Even though the *average* expected default count stays frozen at $4$, pushing $\sigma$ from $0$ to $10.0$ sends the $99.9\text{th}$ percentile rocketing from $11$ defaults to **$98$ defaults**—nearly nine times higher!
2. **Outcome Bifurcation (Rising Zero-Default Probability):** Counterintuitively, as $\sigma$ grows, the probability of experiencing *zero* defaults jumps from $1.83\%$ all the way to $59.38\%$. Why? Because a highly uncertain macro default rate spends many benign years at very low levels (producing long tranquil stretches with zero defaults), only to spike violently in rare recession years when defaults cluster together. High uncertainty bifurcates reality into calm periods and catastrophic loss waves.
3. **Strong Convexity:** Plotting $\sigma$ against the $99.9\text{th}$ percentile capital requirement reveals a sharply convex curve. Increasing $\sigma$ from $0$ to $1$ adds only $2$ defaults to the capital buffer ($11 \to 13$), whereas increasing $\sigma$ from $5$ to $10$ adds **$59$ defaults** ($39 \to 98$). Linear extrapolation fails catastrophically under macroeconomic instability.

> [!example] Example: Reading the Effect of Default Rate Uncertainty
> For a portfolio with an average of $\mu = 4$ expected defaults, compare the $99.9\text{th}$ percentile of default counts when the default-rate standard deviation is $\sigma = 0.1$ ($99.9\text{th}$ percentile $= 11$ defaults) versus $\sigma = 2.0$ ($99.9\text{th}$ percentile $= 17$ defaults). What does this comparison reveal about Credit VaR?

**Solution:**
At $\sigma = 0.1$ (minimal uncertainty around the mean default rate), the $99.9\text{th}$ percentile remains at $11$ defaults—essentially identical to the pure Poisson ($\sigma = 0$) benchmark. When uncertainty rises to $\sigma = 2.0$, the $99.9\text{th}$ percentile jumps to $17$ defaults, an increase of over $50\%$ ($\frac{17 - 11}{11} \approx 54.5\%$) despite the expected default rate remaining completely unchanged at $4$. This confirms concretely that **uncertainty in the default rate itself**, rather than the average default rate alone, drives the fat right tail of the credit loss distribution and the resulting Credit VaR capital buffer. $\blacksquare$

### How Default Rate Uncertainty Generates Default Correlation

Notice something remarkable about CreditRisk+: we never wrote down an explicit pairwise correlation matrix or Gaussian copula, yet we still got massive default clustering and positive skewness. How? In CreditRisk+, **default correlation emerges endogenously** because all borrowers share exposure to the same uncertain macroeconomic default rate. When $\sigma = 0$, defaults are independent and the loss distribution is nearly symmetric. Once $\sigma > 0$, a booming economy pulls the shared default rate down across all obligors simultaneously, while a recession pushes the shared default rate up across unrelated borrowers at once—mechanically creating positive default correlation and a positively skewed, fat-tailed loss distribution.

### Multi-Category Monte Carlo Extension and Temporal Persistence

Real banking books hold diverse exposure classes—corporate, retail, and small business—with differing default sensitivities and uncertain Loss Given Default (LGD). To handle heterogeneous severities and multiple sectors, CreditRisk+ extends naturally into a **multi-category Monte Carlo simulation**:

1. Sample a global macroeconomic default rate from the Gamma distribution.
2. Apply category-specific sensitivity betas to translate the global rate into sector-level default rates.
3. Sample realized default counts for each category using Poisson generators.
4. Sample a Loss Given Default (LGD) for each defaulted exposure and sum losses across categories.
5. Repeat thousands of times to build the full portfolio loss distribution and read Credit VaR directly.

Finally, empirical data reveals one important refinement: historical default rates are **not independent from year to year**. Bad default years cluster consecutively across multi-year recessions (time-series persistence). Simply drawing an independent default rate from a static historical table each year can understate multi-year clustering risk. Modern institutions address this by combining CreditRisk+ with **autoregressive time-series models** (linking this year's default rate to last year's rate) and **machine learning algorithms** that ingest leading macroeconomic indicators (unemployment trends, credit spreads, GDP growth) to dynamically estimate Gamma parameters $\mu$ and $\sigma$, paired with ML-accelerated multi-category Monte Carlo and automated model-comparison pipelines.

---

# 12.4 Comparing CreditMetrics and CreditRisk+

Now that we have examined both flagship portfolio Credit VaR frameworks in depth, let's place them side by side. Remember the overarching principle: choosing between CreditMetrics and CreditRisk+ is not about asking which model is "more correct"—under identical underlying assumptions, both converge on the same long-term cumulative losses. Rather, the choice depends on **loss recognition timing**, **data availability**, **portfolio granularity**, and **operational speed**.

| Dimension | CreditMetrics (JPMorgan, 1997) | CreditRisk+ (Credit Suisse FP, 1997) |
| :--- | :--- | :--- |
| **Risk Philosophy** | **Mark-to-Market (MTM):** Captures valuation changes from upgrades, downgrades, and defaults. | **Default-Mode (Actuarial):** Binary survival vs. default; ignores intermediate downgrades. |
| **Loss Recognition Timing** | Early, time-phased recognition at each rating downgrade as spreads widen, plus final default loss. | Cliff-edge recognition: zero loss on downgrades; entire $\text{EAD}(1-R)$ recognized upon default. |
| **Mathematical Engine** | Rating transition matrix + Gaussian copula + Monte Carlo revaluation (extends CVA for derivatives). | Binomial $\to$ Poisson approximation; Gamma-distributed uncertain default rate $\to$ Negative Binomial; multi-category Monte Carlo extension. |
| **Correlation Mechanism** | Explicit Gaussian copula parameterized by observable **equity return correlations** ($\rho$). | Implicit/endogenous: all obligors share an **uncertain macroeconomic default rate** (Gamma $\mu, \sigma$). |
| **Data Input Requirements** | Heavy ($\ge 5$ layers): full transition matrices, spread term structures per rating, equity correlations, ratings, recovery rates. | Light ($3$ core inputs): exposure count $n$, average default probability $q$, default-rate uncertainty $\sigma_q$. |
| **Computational Speed** | Slow (hours of Monte Carlo on enterprise clusters; accelerated today via ML surrogates & importance sampling). | Ultra-fast (milliseconds on a standard workstation via analytic Poisson polynomial equations). |
| **Ideal Portfolio Fit** | Wholesale corporate bonds, large commercial loans, and OTC derivatives where fair-value spread changes matter. | Large, granular retail books (mortgages, credit cards, small business loans) with low $q$ and huge $n$. |
| **Enterprise Hybrid Role** | Strategic engine for monthly/quarterly capital planning, stress testing, and migration analysis. | High-speed operational engine for daily intraday credit limit monitoring and real-time origination checks. |

### Strategic Portfolio Management Applications

Taken together, Credit VaR, CreditMetrics, and CreditRisk+ serve a unified strategic objective: quantifying portfolio-level credit risk so bank management can make proactive balance-sheet decisions. By monitoring post-sanction rating transitions and tail-loss thresholds, risk teams know when rising default probabilities require **rebalancing the portfolio** back to an acceptable risk appetite, offloading concentrated exposures through **securitisation**, **adjusting loan pricing** to remain competitive while covering risk, and sizing **economic capital** buffers accurately against extreme tail events.

---

# 12.5 Applied Lab: Credit Risk Classification and Profit-Optimal Thresholding

While CreditMetrics and CreditRisk+ aggregate obligor default probabilities into portfolio-level Credit VaR, those obligor-level probability estimates (and daily loan approval decisions) must originate from somewhere—increasingly from machine learning classifiers. Yet a classic pitfall occurs when data scientists evaluate credit classifiers purely on raw accuracy or rely on a model's default $0.5$ probability cutoff without tying predictions to the asymmetric economics of lending. The Week 12 Experiential Learning Lab demonstrates this gap end-to-end.

## Experimental Setup and Dataset Overview

The lab analyzes a retail credit underwriting dataset (`credit_risk_classifier_dataset.csv`) containing **$N = 10{,}000$ loan applicants** with an empirical default rate of **$20.0\%$** (`default_flag` mean $= 0.200$), representing an $80/20$ imbalanced classification problem ($80\%$ good loans, $20\%$ bad/defaulting loans). Excluding `applicant_id` and the binary target `default_flag`, the models use $12$ applicant and credit-bureau predictors:

- **Demographic & Capacity:** `age`, `monthly_income`, `employment_years`, `loan_amount`, `dti_ratio`.
- **Credit Bureau & Behavioral History:** `existing_loans`, `credit_utilization`, `delinquencies_24m`, `bureau_enquiries_6m`, `max_dpd_12m`, `credit_vintage_years`, `num_active_trade_lines`.

The dataset is partitioned using a stratified $70/30$ train-test split (`test_size=0.3`, `random_state=120`, `stratify=y`), producing **$3{,}000$ test applicants** ($2{,}399$ actual good loans and $601$ actual defaults).

## Benchmarking Classifiers at the Default 0.5 Threshold

Three standard classifiers are trained on the $70\%$ training split and benchmarked on the $3{,}000$-applicant test set using ROC-AUC (threshold-independent ranking quality) alongside precision, recall, and F1 score evaluated at the default decision threshold $t = 0.5$:

- **Logistic Regression:** `LogisticRegression(max_iter=1000)` *(note: emits a `ConvergenceWarning` under `lbfgs` because unscaled features like `monthly_income` and `dti_ratio` differ by orders of magnitude, illustrating the practical importance of feature scaling)*.
- **Random Forest:** `RandomForestClassifier(n_estimators=300, max_depth=6, random_state=120)`.
- **Gradient Boosting:** `GradientBoostingClassifier(n_estimators=200, max_depth=3, random_state=120)`.

| Model | ROC-AUC | Precision ($t = 0.5$) | Recall ($t = 0.5$) | F1 Score ($t = 0.5$) |
| :--- | :---: | :---: | :---: | :---: |
| **Random Forest** | **$0.6492$** | $0.5000$ | $0.0017$ | $0.0033$ |
| **Gradient Boosting** | $0.6318$ | $0.3846$ | $0.0499$ | $0.0884$ |
| **Logistic Regression** | $0.6150$ | $0.5750$ | $0.0383$ | $0.0718$ |

### Confusion Matrix Diagnosis: Why $t = 0.5$ Fails on Imbalanced Data

Looking strictly at ROC-AUC, **Random Forest** ranks first ($0.6492$). Yet look at its recall at the default threshold $t = 0.5$: a staggering **$0.0017$** ($0.17\%$)! Inspecting its test-set confusion matrix reveals exactly what went wrong:

| | Predicted: Good ($\hat{p} < 0.5$) | Predicted: Bad ($\hat{p} \ge 0.5$) |
| :--- | :---: | :---: |
| **Actual: Good ($y = 0$)** | $2{,}398$ (TN) | $1$ (FP) |
| **Actual: Bad ($y = 1$)** | $600$ (FN) | $1$ (TP) |

Because $80\%$ of applicants are good, the majority class pulls predicted default probabilities downward so strongly that only $2$ out of $3{,}000$ test applicants cross $\hat{p} \ge 0.5$. Even though raw accuracy appears superficially respectable ($\frac{2{,}398 + 1}{3{,}000} \approx 79.97\%$), the model approves **$600$ out of $601$ bad loans** and catches just $1$ defaulter! Deploying scikit-learn's out-of-the-box `.predict()` method (which hardcodes $t = 0.5$) would expose the lender to catastrophic credit losses.

## Profit-Optimal Decision Thresholding

In lending, false negatives (approving a bad borrower) and false positives (rejecting a good borrower) do **not** carry equal cost. The lab formalizes this asymmetric payoff structure per unit loan:

- **Profit if a good loan is approved ($y = 0$):** $+0.06$ ($6\%$ interest margin).
- **Loss if a bad loan is approved ($y = 1$):** $-0.55$ ($55\%$ loss given default).
- **Decision Rule:** Approve an applicant whenever their predicted default probability satisfies $\hat{p}_{\text{bad}} < t$; reject otherwise (yielding $0$ profit/loss).

To find the business-optimal cutoff, the lab sweeps $30$ candidate thresholds across $t \in [0.02, 0.60]$ (`np.linspace(0.02, 0.6, 30)`) for the best-ranked classifier (Random Forest), summing total simulated test-set profit across all approved loans at each threshold:
$$
\text{Total Profit}(t) = \sum_{i : \hat{p}_i < t} \Big[ (+0.06)\,\mathbf{1}(y_i = 0) + (-0.55)\,\mathbf{1}(y_i = 1) \Big]
$$

### Lab Result and Business Insights

Executing the threshold sweep on the test set produces a striking economic result:

- **Profit-Optimal Threshold:** $t^* = 0.02$ with an **approval rate of $0.0\%$** (and total simulated profit $= 0$).

Why does the profit curve peak at $t^* = 0.02$ with $0\%$ approvals rather than somewhere near $t = 0.5$? Because the payoff asymmetry is severe: losing $55\%$ on one bad loan wipes out the $6\%$ profit from more than nine good loans ($\frac{0.55}{0.06} \approx 9.17$). On a single loan, positive expected profit requires the probability of default to sit below the break-even threshold $\frac{0.06}{0.06 + 0.55} \approx 9.84\%$. Given this dataset's high $20\%$ base default rate and the Random Forest's modest discriminatory power ($\text{AUC} = 0.6492$), approving loans at higher thresholds admits far too many defaults, generating net losses across the test set; thus, refusing to lend (zero profit) strictly dominates lending at $t = 0.5$.

This experiment highlights three essential operational takeaways for credit risk analytics:

1. **Never Use `.predict()` Out of the Box:** A model's default $0.5$ threshold ignores class imbalance and asymmetric loss severities; optimal thresholds must always be tuned directly against expected profit or risk-adjusted return.
2. **Recall vs. Approval Rate Trade-Off:** Lowering the decision threshold from $0.5$ toward the profit-optimal cutoff dramatically increases bad-loan recall (catching nearly all $601$ defaulters rather than just $1$), at the direct cost of sharply reducing loan approval volume.
3. **Sensitivity to Loss Given Default (LGD):** If the LGD assumption were doubled (making each approved bad loan even more destructive), the break-even default probability would fall even further, shifting the profit-optimal threshold even lower and tightening underwriting standards unless loan margins (`profit_if_good_approved`) or model discriminatory power (AUC) improved substantially.

> [!summary] Week 12 Core Synthesis
> Credit risk at the portfolio level cannot be managed with daily Market VaR tools or naive classification thresholds. **Credit VaR** establishes an annual capital defense threshold against clustered, fat-tailed losses, separating **Economic Capital** ($\text{Credit VaR} - \text{EL}$) from standardized **Regulatory Capital**. Extending one-year transition matrices via matrix powers ($P^n$) and fractional roots ($P^{1/k}$) enables multi-period assessment while requiring vigilance against **ratings momentum**. **CreditMetrics** models correlated mark-to-market spread and default losses via a Gaussian copula and Monte Carlo simulation, whereas **CreditRisk+** delivers rapid actuarial default-mode loss curves where **Gamma-distributed default-rate uncertainty** transforms Poisson counts into fat-tailed Negative Binomial distributions and endogenously generates default correlation. At the origination layer, **profit-optimal thresholding** ensures obligor-level ML classifiers align with asymmetric credit economics rather than misleading default accuracy metrics.

---

# Skeleton Index

## 12.1 Credit Value at Risk and Rating Transitions

### Concept of Credit VaR
**Foundations, Capital Types, and Horizon**
- Explain why daily Market VaR tools fail when applied to commercial loan portfolios during economic downturns.
- Define Credit Value at Risk (Credit VaR) mathematically and conceptually.
- Define Economic Capital in terms of Credit VaR and Expected Loss, and distinguish between Regulatory Capital and Economic Capital in a bank's dual credit risk architecture.
- Compare Market Risk VaR and Credit Risk VaR in terms of time horizon, instrument liquidity, loss-generation mechanism, and modeling methodology.

**Two-Step Engine and Probability Measures**
- Describe the two-step Credit VaR calculation engine and specify which probability measure (real-world vs. risk-neutral) belongs to each step.
- Compare the relative magnitudes of real-world and risk-neutral default probabilities and analyze the consequence of misapplying risk-neutral probabilities during scenario generation.
- **Worked Example:** A bank is running a credit VaR simulation for a one-year horizon on a portfolio of corporate loans. Explain how the bank should apply real-world versus risk-neutral probability estimates across the simulation workflow, and why the distinction matters.
- **Worked Example:** A bank's market risk desk calculates VaR daily using a one-day horizon, while its credit risk team calculates VaR using a one-year horizon for the bank's underlying loan book. Explain why these two risk teams use fundamentally different horizons.

**Credit Correlation and Rating Transition Matrices**
- Explain how credit correlation behaves across macroeconomic regimes (expansions vs. severe recessions) and analyze its effect on Expected Loss, distribution peak, tail shape, and Credit VaR.
- Explain the structure and role of a one-year rating transition matrix in portfolio Credit VaR modeling.
- **Worked Example:** A bank holds a two-loan portfolio valued initially at $\$20\text{ million}$: $\$10\text{ million}$ in Loan A (rated A, with a $4\%$ real-world one-year default probability) and $\$10\text{ million}$ in Loan B (rated BB, with a $6\%$ real-world one-year default probability). In a Monte Carlo simulation of $10{,}000$ joint rating scenarios over a one-year horizon, a defaulting loan recovers $40\%$ of its exposure ($\$4\text{ million}$), while non-defaulting loans are valued at mark-to-market credit spreads under risk-neutral pricing. Sorting all $10{,}000$ simulated horizon portfolio values from worst to best, the $5\text{th}$ percentile portfolio value is $\$18.5\text{ million}$. Calculate the one-year $95\%$ Credit VaR of the portfolio.
- Identify how AI and machine learning enhance modern Credit VaR estimation, simulation speed, correlation modeling, and validation.

### Multi-Period Credit Risk Assessment
**Horizon Scaling via Matrix Powers and Roots**
- Explain why scaling a one-year default probability linearly to a multi-year horizon is mathematically invalid, and connect multi-period migration to regulatory maturity adjustments.
- State the Markov property and state the formulas for extending a one-year transition matrix $P$ to multi-year horizons and to sub-annual horizons (six-month, quarterly, monthly).
- Describe how rating retention probabilities and cumulative default probabilities behave over longer vs. shorter horizons using historical agency data.
- **Worked Example:** Consider a simplified three-state one-year rating transition matrix consisting of states A, B, and Default (D): from A, $92\%$ stay in A, $6\%$ move to B, and $2\%$ move to Default; from B, $4\%$ move to A, $88\%$ stay in B, and $8\%$ move to Default; from Default, $100\%$ stay in Default. Calculate the two-year cumulative probability that an initially A-rated borrower ends up in Default.

**Ratings Momentum and Modern Extensions**
- Define ratings momentum and evaluate its empirical impact on the accuracy of matrix-power multi-year default probabilities.
- **Worked Example:** A company was rated Baa (BBB) two years ago, was downgraded to Ba (BB) one year ago, and a risk analyst is now assessing the probability of a further downgrade this year. Under the standard one-year transition matrix, a BB-rated firm has a baseline $12\%$ probability of downgrade. How should the analyst interpret and use this estimate?
- Contrast how CreditMetrics and CreditRisk+ utilize multi-period transition matrices, and identify how ML survival models, macro-conditioned networks, and backtesting extend traditional matrix powers.

## 12.2 The CreditMetrics Framework

### Mark-to-Market Approach to Credit Risk
**Philosophy, Spreads, and Simulation Mechanics**
- Explain the core flaw of default-only models on performing downgraded debt and describe how CreditMetrics resolves it.
- Define a credit spread and explain the role of the credit spread term structure (both static and spread-index linked) in CreditMetrics revaluation.
- Outline the CreditMetrics one-year Monte Carlo simulation pipeline, specifying the dual-outcome loss formulas for non-default migrations and outright defaults.
- State how CreditMetrics extends its valuation methodology to OTC derivatives counterparties via the CVA framework.
- Describe the shape and two distinct loss regimes of the aggregated CreditMetrics portfolio loss distribution.
- **Worked Example:** A bank holds a $\$5\text{ million}$, five-year bond issued by an A-rated corporation paying a $4\%$ annual coupon. The benchmark risk-free rate is $3\%$, five-year A-rated credit spreads are $60\text{ bps}$, and five-year BBB-rated spreads are $120\text{ bps}$. On a CreditMetrics simulation trial, the issuer is downgraded from A to BBB at the one-year point without defaulting. Explain how CreditMetrics calculates the credit loss on this trial and identify the resulting valuation impact.
- **Worked Example:** A bank runs two CreditMetrics simulation trials on the same $\$10\text{ million}$ corporate exposure assuming a $40\%$ recovery rate: Trial 1 experiences default during the year; Trial 2 suffers a downgrade to BB without default, resulting in a mark-to-market revaluation loss of $\$0.8\text{ million}$. Compute the loss in Trial 1 and contrast the two trials to explain the shape of a CreditMetrics loss distribution.
- Explain how AI/ML surrogate models, predictive spread/recovery models, and cloud computing modernize CreditMetrics execution.

### Migration-Based Valuation Changes and Correlated Simulation
**Gaussian Copula and Threshold Mapping**
- Explain how CreditMetrics uses a Gaussian copula and equity return correlations to simulate joint rating migrations across counterparties.
- State the general formula for mapping cumulative transition matrix probabilities onto standard normal threshold boundaries, and interpret the geometric effect of positive correlation in a two-company rating grid.
- Compare the default threshold location for a high-rated (A) vs. lower-rated (B) obligor and explain the intuition behind the difference.
- **Worked Example:** From a one-year rating transition matrix, a Baa-rated company has a $0.04\%$ probability of migrating to Aaa, a $0.18\%$ probability of migrating to Aa, and a $4.20\%$ probability of migrating to A. Derive the standard normal thresholds $z_{\text{Aaa}}$, $z_{\text{Aa}}$, and $z_{\text{A}}$, and explain how a sampled variable $x$ determines the company's new rating.
- **Worked Example:** Consider two counterparties sampled jointly from a bivariate standard normal Gaussian copula with equity return correlation $\rho = 0.2$: an A-rated company (defaulting when $x_A > 3.2389$) and a B-rated company (defaulting when $x_B > 1.7302$), along with three illustrative simulation trials drawing $(1.2, 0.8)$, $(-0.5, -0.3)$, and $(3.5, 1.8)$. Explain the impact of $\rho = 0.2$ on joint defaults and interpret the outcomes across the three trials.

**Migration Valuation Formula and Distribution Comparisons**
- State the non-default migration credit loss formula in terms of updated and original forward default probabilities, recovery rate, and exposure, and explain when this quantity produces a gain.
- Compare the portfolio loss distribution shapes generated by an independent migration model, a default-only model, and correlated CreditMetrics.
- Identify how dynamic correlation estimation, variance reduction (importance sampling), neural network approximators, and explainability tools enhance correlated migration simulations.

## 12.3 The CreditRisk+ Model

### Actuarial Default-Mode Framework
**Philosophy, Loss Timing, and Inputs**
- Explain the actuarial insurance analogy behind CreditRisk+ and define its binary default-mode state representation.
- Compare loss recognition timing and theoretical long-term equivalence between CreditMetrics and CreditRisk+.
- List the core portfolio inputs required by CreditRisk+ and explain its computational and operational advantages over CreditMetrics.
- **Worked Example:** Consider two scenarios: (1) a single loan rated A at origination is downgraded to BBB in Year 1, downgraded to B in Year 2, and defaults in Year 3; (2) a portfolio holds three $\$1\text{ million}$ loans initially rated A, BBB, and B, each with a $40\%$ recovery rate, where in Year 1 Loan A downgrades to BBB and Loan BBB downgrades to B, and in Year 2 Loan B defaults while Loan A downgrades to B. Determine the credit losses recognized each year under CreditRisk+.

**Binomial-to-Poisson Convergence and Hybrid Deployment**
- State the exact binomial default count distribution, explain its computational bottleneck on large portfolios, and state the conditions under which it converges to the Poisson distribution.
- **Worked Example:** A bank manages two credit books: Portfolio X has $50$ large corporate loans each with a $5\%$ annual default probability, while Portfolio Y has $10{,}000$ small retail mortgages each with a $0.3\%$ annual default probability. Evaluate the suitability of the CreditRisk+ Poisson approximation for each portfolio.
- Explain how ML segment-specific PD models enhance CreditRisk+ and describe how banks combine CreditRisk+ and CreditMetrics in a hybrid dual-model enterprise architecture.

### Poisson Distribution, Stochastic Default Rates, and Loss Modelling
**Poisson Baseline and Failure of Normal Approximations**
- Explain why reserving for average defaults or applying a symmetric Gaussian approximation fails to determine Basel tail capital buffers.
- State the Poisson default probability formula and specify how it accommodates slightly heterogeneous individual default probabilities.
- **Worked Example:** A large granular loan portfolio has an expected number of defaults $qn = 4$ over a one-year horizon, with no uncertainty about the average default rate ($\sigma = 0$). Using the Poisson formula, calculate the exact probability of observing $0$, $3$, and $6$ defaults.

**Gamma-Distributed Default Rates, Tail Behavior, and Correlation**
- Derive conceptually how assuming a Gamma-distributed expected default count generalizes the Poisson model into a Negative Binomial distribution.
- Analyze how increasing default-rate uncertainty $\sigma$ affects extreme tail percentiles, the probability of zero defaults, and the scaling shape of required capital buffers.
- **Worked Example:** For a portfolio with an average of $\mu = 4$ expected defaults, compare the $99.9\text{th}$ percentile of default counts when the default-rate standard deviation is $\sigma = 0.1$ ($99.9\text{th}$ percentile $= 11$ defaults) versus $\sigma = 2.0$ ($99.9\text{th}$ percentile $= 17$ defaults). What does this comparison reveal about Credit VaR?
- Explain how CreditRisk+ captures default correlation and shapes the credit loss distribution without an explicit pairwise correlation matrix.
- Outline the step-by-step multi-category Monte Carlo extension of CreditRisk+ for diverse asset classes and stochastic LGDs.
- Explain the empirical violation of year-to-year default-rate independence (temporal persistence) and describe how autoregressive time-series and ML models refine Gamma parameter estimation.

## 12.4 Comparing CreditMetrics and CreditRisk+
- Compare CreditMetrics and CreditRisk+ systematically across risk philosophy, loss timing, mathematical engine, correlation mechanism, data inputs, computational speed, ideal portfolio fit, and enterprise role.
- Explain how banks use Credit VaR, CreditMetrics, and CreditRisk+ collectively for post-sanction monitoring, portfolio rebalancing, securitisation, pricing, and capital budgeting.

## 12.5 Applied Lab: Credit Risk Classification and Profit-Optimal Thresholding
- Describe the experimental setup of the credit risk classifier lab (sample size, class imbalance, feature groups, stratified split, and benchmarked algorithms).
- Evaluate the limitations of raw accuracy and a default decision threshold on imbalanced lending datasets using ROC-AUC, precision, recall, and confusion-matrix analysis.
- Formulate the expected-profit objective function for sweeping probability approval thresholds under asymmetric good-loan margins and bad-loan LGDs.
- Explain the trade-off between bad-loan recall and loan approval rate as the decision threshold shifts from the default cutoff to the profit-optimal cutoff, and analyze how doubling LGD shifts the optimal threshold.
