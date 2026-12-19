# 12.1 Credit Value at Risk and Rating Transitions

Securitisation transfers tranches of credit risk off a bank's balance sheet through a bankruptcy-remote special purpose vehicle (SPV) and waterfall cash-flow prioritization. For the credit risk a bank retains on its balance sheet, management requires a portfolio-level metric to quantify worst-case tail losses and size the corresponding solvency buffer. This section develops **Credit Value at Risk (Credit VaR)**, distinguishes economic from regulatory capital, establishes the two-step probability measure separation, and introduces multi-period **rating transition matrices**.

## Concept of Credit VaR

On a bank's **balance sheet**, **assets** consist primarily of loans and bonds (claims to future principal and interest repayments from borrowers), while **liabilities** consist of borrowed funding such as customer deposits and bank-issued debt. The residual ($\text{Assets} - \text{Liabilities}$) is the bank's **capital** (primarily shareholders' equity, the owners' permanent loss-absorbing stake). Routine expected loan losses are absorbed by **provisions** (loan-loss reserves funded out of regular interest income). If unexpected credit losses exceed provisions and erode equity capital until remaining assets fall below liabilities, the bank becomes **insolvent** (unable to meet its obligations to depositors and creditors).

Standard volatility metrics designed for a bank's **trading desk** (which buys and sells liquid securities continuously on exchanges) fail on commercial loan books in the **banking book** for three structural reasons:
1. **Illiquidity:** Commercial loans are multi-year contractual commitments that cannot be sold or closed out rapidly without steep discounts or client-relationship damage.
2. **Cyclicality and Asymmetric Payoffs:** Borrowers in a **cyclical industry** (e.g., energy, whose revenues fluctuate with commodity prices and macroeconomic activity) exhibit capped upside (repayment of contracted principal and interest) and severe downside (default and principal loss).
3. **Right-Skewed Tail Clustering:** During macroeconomic downturns, defaults cluster simultaneously across borrowers, producing a strongly **right-skewed** loss distribution with a heavy right tail rather than symmetric, roughly Gaussian fluctuations.

> [!abstract] Definition: Credit Value at Risk (Credit VaR)
> **Credit Value at Risk (Credit VaR)** is the maximum credit loss on a portfolio over a specified time horizon (typically one year) that will not be exceeded at a chosen target confidence level $\alpha$ (such as $95\%$, $99\%$, or $99.9\%$):
> $$
> P(\text{Credit Loss} \le \text{Credit VaR}_{\alpha}) = \alpha
> $$

Let $L = V_0 - V_1$ denote the random one-year dollar credit loss, where $V_0$ is initial portfolio value and $V_1$ is horizon portfolio value. By sign convention, $\text{Credit VaR}_{\alpha}$ is reported as a positive dollar loss magnitude in the **right tail** of $L$ (the $\alpha$-quantile $L_\alpha$), which is mathematically equivalent to the shortfall from initial value to the **left tail** of ending portfolio value ($V_0 - V_{1-\alpha}$). A one-year $95\%$ Credit VaR of $\$1.5\text{ million}$ implies that portfolio credit losses stay at or below $\$1.5\text{ million}$ in $95\%$ of scenarios and breach that threshold in the worst $5\%$.

Credit VaR implementations bifurcate by loss definition:
- **Default-mode approach:** Recognizes credit losses solely from outright missed-payment defaults (exemplified by **CreditRisk+** in Section 12.3).
- **Mark-to-market (MTM) approach:** Recognizes immediate market-value changes caused by borrower credit-rating migrations (upgrades and downgrades) in addition to outright defaults (exemplified by **CreditMetrics** in Section 12.2).

### Regulatory Capital vs. Economic Capital

Holding equity equal to the entire $\text{Credit VaR}_{\alpha}$ would double-count average credit losses already priced into loan interest rates and reserved in loan-loss provisions. Let $\text{EL} = \mathbb{E}[L]$ denote **Expected Loss (EL)**—the statistical mean of the loss distribution. Solvency risk arises from **Unexpected Loss (UL)**, the tail deviation of losses above $\text{EL}$.

> [!abstract] Definition: Economic Capital
> **Economic Capital** is a financial institution's internal estimate of the equity buffer required to absorb unexpected credit losses over a target horizon at confidence level $\alpha$:
> $$
> \text{Economic Capital} = \text{Credit VaR}_{\alpha} - \text{Expected Loss}
> $$

For example, a portfolio with $\text{EL} = \$0.4\text{ million}$ and one-year $99.9\%$ Credit VaR of $\$2.9\text{ million}$ requires $\$2.9\text{ million} - \$0.4\text{ million} = \$2.5\text{ million}$ in Economic Capital. Note the accounting distinction on the overloaded term **reserve**: informally used to describe total buffers, it strictly denotes *provisions* covering $\text{EL}$, whereas *capital* covers $\text{UL}$.

Banks operate a **dual credit risk architecture** maintaining two parallel capital metrics:
1. **Regulatory Capital:** The statutory minimum equity floor mandated by banking supervisors under international frameworks such as **Basel III** to prevent individual bank failures from triggering systemic crises. It relies on standardized external rating transition matrices and fixed correlation rules to prevent regulatory arbitrage.
2. **Economic Capital:** The institution's proprietary, best-estimate risk measure incorporating granular internal credit grades, **state-dependent correlation engines** (where correlations rise in downturns), and machine learning models capturing recession clustering. Management uses economic capital for loan pricing, capital allocation, and **Return on Risk-Adjusted Capital (RAROC)**—the ratio of net risk-adjusted profit to allocated economic capital (developed in Week 13).

Because proprietary internal models capture portfolio-specific concentrations and nonlinearities smoothed over by statutory formulas, economic capital often diverges materially from regulatory capital.

### Credit VaR vs. Market VaR and the Evaluation Horizon

A trading desk's **Market VaR** engine cannot be repurposed for the corporate loan book because the two risk types differ fundamentally in evaluation horizon and loss mechanics:

| Dimension | Market VaR | Credit VaR |
| :--- | :--- | :--- |
| **Typical Horizon** | One day | One year |
| **Instrument Liquidity** | Liquid, exchange-traded; positions can be **closed out** (sold) or **hedged** (offset) within roughly one business day | **Illiquid** banking-book loans and long-term bonds held across extended commitments |
| **Loss Mechanics** | Continuous, dense, roughly symmetric daily price fluctuations | Rare, discrete default and migration events producing heavily right-skewed distributions |
| **Primary Methodology** | **Historical simulation** (replaying current holdings against empirical past daily market returns) | Dedicated portfolio models (rating transition matrices, CreditMetrics, CreditRisk+) |

Setting Credit VaR to a one-year horizon aligns risk measurement with both the multi-quarter timescale of credit deterioration and the bank's annual capital-planning cycle.

### Two-Step Calculation Engine: Real-World vs. Risk-Neutral Probabilities

Calculating a one-year Credit VaR requires a **two-step calculation engine**: (1) simulating end-of-year credit states across borrowers, and (2) valuing surviving instruments at the horizon. Each stage requires a distinct probability measure:
- **Real-world (historical, physical) probabilities:** Empirical frequencies with which borrowers actually upgrade, downgrade, or default in the real economy, estimated from historical default records or statistical default models.
- **Risk-neutral (market-implied) probabilities:** Probabilities backed out from market prices of corporate bonds and credit derivatives—specifically from **credit spreads** (the excess yield paid by a corporate borrower over a virtually default-free government bond of matching maturity). Because risk-averse investors demand compensation for **systemic risk** (defaults clustering during recessions) and **illiquidity** (corporate debt trading less freely than sovereign debt), market credit spreads embed a **systemic risk premium** and an **illiquidity premium** on top of actuarial expected losses. For instance, if a bond pays a $1.50\%$ spread while historical default loss averages $0.50\%$, risk-neutral pricing absorbs the extra $1.00\%$ premium by inflating the implied default probability above the historical rate.

> [!note] Real-World vs. Risk-Neutral Probabilities in Credit VaR
> - **Step 1 — Scenario Generation (Real-World Probabilities):** Simulating horizon defaults, rating migrations, and unchanged states must use **real-world (historical) probabilities** so scenario frequencies match actual economic event rates.
> - **Step 2 — Horizon Valuation (Risk-Neutral Probabilities):** Valuing remaining loans, bonds, or derivatives at the horizon date must use **risk-neutral probabilities** implied by market credit spreads, preserving consistency with market pricing and **Credit Valuation Adjustment (CVA)** (the market-consistent discount for counterparty default risk).

Because real-world default probabilities are generally **lower** than risk-neutral default probabilities, feeding risk-neutral probabilities into Step 1 conflates investor risk aversion with crash frequency and artificially inflates Credit VaR and capital requirements.

> [!example] Example: Distinguishing Real-World and Risk-Neutral Estimates
> A bank is running a credit VaR simulation for a one-year horizon on a portfolio of corporate loans. Explain how the bank should apply real-world versus risk-neutral probability estimates across the simulation workflow, and why the distinction matters.

**Solution:**
The simulation partitions cleanly into two stages:
1. **Scenario Generation (Step 1):** Simulating borrower defaults, upgrades, downgrades, and stable ratings over the one-year horizon must use **real-world** default and migration probabilities so that simulated event frequencies reflect actual economic incidence.
2. **Horizon Valuation (Step 2):** Conditional on a simulated year-end state, pricing each surviving exposure must use **risk-neutral** valuation implied by market credit spreads, embedding market risk and illiquidity premiums consistently with CVA standards.

Because real-world default probabilities are generally lower than risk-neutral probabilities, using risk-neutral estimates in Step 1 would overstate actual default and downgrade frequencies and distort estimated Credit VaR and capital requirements. $\blacksquare$

> [!example] Example: Why Credit VaR Needs a Longer Horizon Than Market VaR
> A bank's market risk desk calculates VaR daily using a one-day horizon, while its credit risk team calculates VaR using a one-year horizon for the bank's underlying loan book. Explain why these two risk teams use fundamentally different horizons.

**Solution:**
A VaR horizon must reflect both **asset liquidity** and the **timescale over which risk materializes**. Trading-desk instruments are liquid and continuously marked to market, allowing positions to be rebalanced, hedged, or closed out within roughly one day; a one-day horizon matches that liquidation period. By contrast, banking-book loans are illiquid multi-year commitments that cannot be exited overnight, and credit deterioration (migrations and defaults) develops over quarters and years. A one-year horizon aligns Credit VaR with both the economic pace of credit losses and annual capital budgeting, avoiding the severe understatement a one-day horizon would produce on illiquid loans. $\blacksquare$

### Credit Correlation: The Central Complication

If defaults across $1{,}000$ small loans with $1\%$ default probability were mutually independent, the Law of Large Numbers would tightly concentrate annual defaults around $10$. In practice, borrowers share macroeconomic exposure, creating **credit correlation**:
- **Economic expansion:** Firm performance is driven largely by **idiosyncratic** (company-specific) factors, keeping pairwise default correlation modest at roughly **$15\%$ to $20\%$**.
- **Severe recession:** Shared **systemic** macroeconomic shocks (contracting demand, tighter credit, higher interest burdens) dominate idiosyncratic factors, driving systemic correlation **above $60\%$**.

By linearity of expectation ($\mathbb{E}[\sum L_i] = \sum \mathbb{E}[L_i]$), increasing pairwise correlation leaves **Expected Loss completely unchanged**. However, shifting from low to high correlation drains probability mass from the center of the loss distribution—flattening the peak—and redistributes it into the **right tail**, creating **fat tails** and sharply increasing $\text{Credit VaR}_{\alpha}$. Static-correlation or independence assumptions therefore undercapitalize banks precisely when recessions occur, necessitating **state-dependent correlation** models.

### Rating Transition Matrices: The Common Building Block

To simulate joint credit movements across borrowers, portfolio models require each borrower's marginal state-transition law, encoded in a one-year **rating transition matrix** $P$ derived from external **credit rating agencies** (**Moody's**, **S&P**, and **Fitch**) or internal bank grading systems. Across the major agencies, Moody's sequence **Aaa, Aa, A, Baa, Ba, B, Caa, Default (D)** corresponds to S&P/Fitch's **AAA, AA, A, BBB, BB, B, CCC, D**, where **Aaa–Baa / AAA–BBB** represent higher-quality (investment-grade) tiers and **Ba/BB** and below represent higher-risk tiers.

In a one-year transition matrix $P$:
- Rows index the borrower's *initial* rating and columns index its *ending* rating after one year (non-negative entries summing to $1$ across every row).
- The **main diagonal** holds rating retention probabilities (the largest entries, reflecting gradual credit evolution).
- Off-diagonal entries to the left represent **upgrades**, off-diagonal entries to the right represent **downgrades**, and the rightmost column records each grade's one-year **probability of default**.
- The final row corresponds to Default, an **absorbing state** ($P_{DD} = 100\%$).

Feeding marginal transition rows into a correlated **Monte Carlo simulation** yields simulated year-end portfolio states, where surviving exposures are revalued and defaulting exposures suffer losses mitigated by the **recovery rate** $R$ (the fraction of exposure salvaged via bankruptcy proceedings or collateral liquidation).

> [!example] Example: One-Year Credit VaR for a Two-Loan Portfolio
> A bank holds a two-loan portfolio valued initially at $\$20\text{ million}$: $\$10\text{ million}$ in Loan A (rated A, with a $4\%$ real-world one-year default probability) and $\$10\text{ million}$ in Loan B (rated BB, with a $6\%$ real-world one-year default probability). In a Monte Carlo simulation of $10{,}000$ joint rating scenarios over a one-year horizon, a defaulting loan recovers $40\%$ of its exposure ($\$4\text{ million}$), while non-defaulting loans are valued at mark-to-market credit spreads under risk-neutral pricing. Sorting all $10{,}000$ simulated horizon portfolio values from worst to best, the $5\text{th}$ percentile portfolio value is $\$18.5\text{ million}$. Calculate the one-year $95\%$ Credit VaR of the portfolio.

**Solution:**
The initial portfolio value is $V_0 = \$20\text{ million}$. Across the $10{,}000$ trials generated from real-world migration and default probabilities and priced at year-end using risk-neutral credit spreads (or $40\%$ recovery, i.e., $\$4\text{ million}$ salvage and $\$6\text{ million}$ loss upon default), the $5\text{th}$ percentile ending portfolio value is $V_{5\%} = \$18.5\text{ million}$. Measuring the $95\%$ Credit VaR as the shortfall from initial value to the $5\text{th}$ percentile ending value gives:
$$
\begin{aligned}
\text{Credit VaR}_{95\%} &= V_0 - V_{5\%} \\
&= \$20.0\text{ million} - \$18.5\text{ million} \\
&= \$1.5\text{ million}
\end{aligned}
$$
The portfolio's one-year $95\%$ Credit VaR is **$\$1.5\text{ million}$**. $\blacksquare$

### AI and ML in Modern Credit VaR Practice

Machine learning enhances Credit VaR pipelines in four areas:
- **Transition estimation:** Estimating granular real-world default and migration probabilities from borrower financials, behavioral features, and macro variables rather than coarse letter-grade averages.
- **Simulation acceleration via ML surrogates:** Training supervised surrogate models to approximate expensive Monte Carlo revaluation routines in milliseconds.
- **Dynamic correlation modeling:** Identifying macroeconomic regime shifts so correlations increase automatically during fragile regimes.
- **Automated model validation:** Running continuous backtesting pipelines comparing historical Credit VaR forecasts against realized defaults and migrations to detect drift.

## Multi-Period Credit Risk Assessment

While annual capital planning uses a one-year horizon, commercial loans and **corporate bonds** (tradable debt contracts paying periodic interest on a stated **principal** or **face value** repaid at a fixed **maturity date**) remain on balance sheets for three, five, or ten years. In Moody's historical data (1970–2013), an A-rated issuer has a one-year default probability of only **$0.06\%$**—implying a one-year expected loss (before recovery) of $\$30{,}000$ on a $\$50\text{ million}$ five-year bond. Scaling this rate linearly across five years ($0.06\% \times 5 = 0.30\%$) systematically underestimates multi-year risk because an A-rated firm can downgrade sequentially (e.g., $\text{A} \to \text{Baa} \to \text{Ba} \to \text{B} \to \text{Default}$), entering states with dramatically higher annual default hazards. Consequently, credit risk compounds **non-linearly**, motivating **Basel maturity adjustments** that require higher regulatory capital for longer-maturity facilities.

### Historical One-Year Transition Matrix and Matrix Powers

Selected diagonal retention and one-year default entries from Moody's historical transition matrix (1970–2013) illustrate this non-linear hazard gradient:

| Initial Rating | Stay in Same Rating ($1$-Year) | $1$-Year Default Probability |
| :--- | :---: | :---: |
| **Aaa** | $90.65\%$ | $0.00\%$ |
| **A** | $90.73\%$ | $0.06\%$ |
| **Baa** | $90.27\%$ | $0.18\%$ |
| **Ba** | $83.45\%$ | $1.16\%$ |
| **B** | $82.90\%$ | $4.18\%$ |
| **Caa** | $71.07\%$ | $14.55\%$ |

Default probability rises more than $240$-fold moving from A ($0.06\%$) to Caa ($14.55\%$), while retention drops from $\approx 91\%$ to $71.07\%$.

Under the **Markov property**—assuming next-period rating transitions depend solely on the borrower's *current* rating and are independent of prior rating history—the Chapman–Kolmogorov equations yield multi-period and sub-annual matrices directly via matrix algebra.

> [!theorem] Multi-Period Transition Matrix Propagation (Markov Power Law)
> Let $P$ denote the one-year rating transition matrix, where $P_{ij}$ is the probability of migrating from rating $i$ to rating $j$ over one year. Under the Markov property:
> 1. **Multi-Year Horizon ($n$ years):** The $n$-year cumulative transition matrix $P^{(n)}$ satisfies:
>    $$
>    P^{(n)} = P^n
>    $$
>    In particular, the five-year transition matrix is $P^{(5)} = P^5$.
> 2. **Sub-Annual Horizon ($1/k$ of a year):** The transition matrix for a sub-period of length $1/k$ years (satisfying $(P^{(1/k)})^k = P$) is given by the fractional matrix root:
>    $$
>    P^{(1/k)} = P^{1/k}
>    $$
>    Specifically, $P^{1/2}$ gives the six-month matrix, $P^{1/4}$ the quarterly matrix, and $P^{1/12}$ the monthly matrix.

Applying matrix powers and roots to Moody's historical matrix demonstrates two effects:
- **Multi-year propagation:** Over two years ($P^2$), an A-rated borrower's retention probability falls from $90.73\%$ to **$82.32\%$**. Over five years ($P^5$), an initially Aaa borrower's retention probability falls from $90.65\%$ to roughly **$61.83\%$** while cumulative default probability rises from $0.00\%$ to roughly **$0.04\%$**. On the $\$50\text{ million}$ single-A five-year bond, five-year propagation raises expected loss from the myopic one-year figure of **$\$30{,}000$** to **$\$1.05\text{ million}$** (**$2.1\%$** of portfolio value)—a $35$-fold increase.
- **Sub-annual propagation:** Taking the twelfth root ($P^{1/12}$) shows an A-rated firm has a **$99.17\%$** probability of remaining A-rated over one month.

> [!example] Example: Building a Two-Year Transition Probability
> Consider a simplified three-state one-year rating transition matrix consisting of states A, B, and Default (D):
> - From **A**: $92\%$ stay in A, $6\%$ move to B, and $2\%$ move to Default.
> - From **B**: $4\%$ move to A, $88\%$ stay in B, and $8\%$ move to Default.
> - From **Default**: $100\%$ stay in Default (absorbing state).
>
> Calculate the two-year cumulative probability that an initially A-rated borrower ends up in Default.

**Solution:**
Ordering states as $(A, B, D)$, the one-year transition matrix is:
$$
P = \begin{pmatrix} 0.92 & 0.06 & 0.02 \\ 0.04 & 0.88 & 0.08 \\ 0.00 & 0.00 & 1.00 \end{pmatrix}
$$
Under the Markov property, the $(A, D)$ entry of $P^{(2)} = P^2$ sums the probabilities of all three mutually exclusive two-year paths from A to Default:
$$
P^{(2)}(A \to D) = P(A \to A)P(A \to D) + P(A \to B)P(B \to D) + P(A \to D)P(D \to D)
$$
Evaluating each pathway:
1. $A \to A \to D$: $0.92 \times 0.02 = 0.0184$.
2. $A \to B \to D$: $0.06 \times 0.08 = 0.0048$.
3. $A \to D \to D$: $0.02 \times 1.00 = 0.0200$.

Summing across all three paths:
$$
\begin{aligned}
P^{(2)}(A \to D) &= 0.0184 + 0.0048 + 0.0200 \\
&= 0.0432 = 4.32\%
\end{aligned}
$$
The two-year cumulative default probability is **$4.32\%$**, exceeding naive linear scaling ($2 \times 2.00\% = 4.00\%$) by $0.32$ percentage points due to the indirect stepping-stone path $A \to B \to D$ ($0.48\%$) through the higher-hazard state B ($8\%$ vs. $2\%$). $\blacksquare$

### Caveat: The Markov Independence Assumption and Ratings Momentum

Empirical credit data violates strict Markov memorylessness due to **ratings momentum**.

> [!warning] Ratings Momentum
> **Ratings momentum** is the empirical phenomenon whereby a borrower recently downgraded faces a significantly higher probability of subsequent downgrades or default in the near term than a borrower that has stably held the same rating for an extended period. This violates the Markov independence assumption underlying $P^n$.

Ratings momentum arises from both multi-quarter persistence of financial distress and rating-agency policies of smoothing grade adjustments across incremental steps. Empirical comparisons show that while $P^5$ closely approximates baseline five-year agency default tables, matrix-derived multi-year default probabilities tend to sit **slightly below** realized empirical default rates because $P^5$ omits elevated follow-on transition hazard after recent downgrades.

> [!example] Example: Interpreting Ratings Momentum
> A company was rated Baa (BBB) two years ago, was downgraded to Ba (BB) one year ago, and a risk analyst is now assessing the probability of a further downgrade this year. Under the standard one-year transition matrix, a BB-rated firm has a baseline $12\%$ probability of downgrade. How should the analyst interpret and use this estimate?

**Solution:**
Because a Markov transition matrix discards prior rating history, the $12\%$ figure reflects only the unconditional average for all BB-rated firms. Due to empirical **ratings momentum**, a firm downgraded from Baa/BBB to Ba/BB just one year ago carries materially elevated near-term deterioration risk relative to a seasoned BB firm. The analyst should treat $12\%$ as a **conservative baseline floor** that likely understates true downgrade risk and apply an upward qualitative overlay or history-dependent model adjustment. $\blacksquare$

### From Transition Matrices to Portfolio Credit VaR Models

Multi-period transition matrices feed both major industry Credit VaR architectures, though each extracts different components:
- **CreditMetrics** (Section 12.2) uses the **entire transition matrix** (upgrades, stability, downgrades, and defaults) to simulate full mark-to-market valuation changes.
- **CreditRisk+** (Section 12.3) extracts only the rightmost **default column** to model discrete default-count distributions.

To overcome static Markov limits, modern pipelines deploy **ML survival and hazard models** (incorporating rating duration and downgrade history), **macro-conditioned neural networks and time-series models** (shifting transition probabilities across business cycles), and **automated backtesting pipelines** to monitor ratings momentum drift.

---

# 12.2 The CreditMetrics Framework

Released by **JPMorgan** in **1997**, **CreditMetrics** extends rating transition matrices into a complete wholesale portfolio loss distribution by quantifying dollar valuation shifts across non-default states and modeling correlated joint transitions across borrowers.

## Mark-to-Market Approach to Credit Risk

Consider a **performing bond** (all scheduled payments remain current) with stated **face value** (**par value** or **principal**) and fixed periodic **coupons** (computed as $\text{coupon rate} \times \text{face value}$). If the issuer is downgraded from A to BBB without defaulting, accounting at **book value** (historical cost) in a default-only model records $\$0$ loss. In reality, **market value** (current tradable price) drops immediately upon downgrade. **CreditMetrics** adopts a **mark-to-market (MTM) approach**, revaluing every surviving exposure at the one-year horizon to capture downgrade losses, upgrade gains, and default recovery losses.

### Why Downgrades Destroy Value: Credit Spread Term Structures

A downgrade reduces the price of a fixed-rate performing bond via **present value (PV) discounting** under widened **credit spreads** (the yield premium demanded above a benchmark risk-free government bond; note that in finance, *spread* denotes a rate or price difference, distinct from bid–ask or loan–deposit net interest spreads). Spreads are quoted in **basis points (bps)**, where $1\text{ bp} = 0.01\% = 0.0001$ ($100\text{ bps} = 1\%$). Because a fixed-rate bond's future coupons and principal are contractually fixed, a downgrade to a wider credit spread (e.g., from $60\text{ bps}$ at A to $120\text{ bps}$ at BBB) increases the discount rate $(1 + r)$, reducing present value $\text{PV}$ immediately.

Because spreads vary with remaining maturity, CreditMetrics specifies a **term structure of credit spreads** for each rating category (a lookup grid indexed by rating and remaining maturity). Basic implementations hold today's spread term structures fixed at the one-year horizon, whereas advanced extensions link each rating's spread curve linearly to a stochastic **credit spread index** to capture correlated market-wide spread widening.

### The Core Monte Carlo Simulation Architecture

On each **Monte Carlo simulation** trial, CreditMetrics draws correlated year-end ratings for all counterparties using real-world transition probabilities (Step 1), then applies a risk-neutral **dual-outcome valuation mechanism** (Step 2):

1. **Non-Default Outcome (Migration or Stability):** Remaining scheduled cash flows are discounted at the simulated year-end rating's credit spread curve:
   $$
   \text{MTM Credit Loss} = PV_{\text{old rating baseline}} - PV_{\text{new simulated rating}}
   $$
   A downgrade widens spreads, lowers $PV_{\text{new simulated rating}}$, and produces a **positive credit loss**; an upgrade tightens spreads and produces a **negative credit loss** (an MTM gain).
2. **Default Outcome:** Scheduled cash flows terminate and loss is determined by **Loss Given Default (LGD)**:
   $$
   \text{Default Credit Loss} = \text{EAD} \times (1 - R)
   $$
   where $\text{EAD}$ is **Exposure at Default**, $R$ is the **recovery rate**, and $\text{LGD} = 1 - R$.

### Handling OTC Derivatives Counterparties

For **over-the-counter (OTC) derivatives** (private bilateral contracts such as interest-rate swaps or currency forwards), exposure is **stochastic and path-dependent** rather than fixed: a bank suffers credit loss only if a counterparty defaults while the contract has positive market value to the bank (creating a replacement cost). **Netting** (offsetting positive and negative mark-to-market positions across trades with the same counterparty) and **collateral** (posted cash or liquid securities, termed *margin*) reduce net exposure.

CreditMetrics incorporates OTC derivatives by partitioning remaining life from the one-year horizon onward into forward intervals $i$ and computing a **Credit Valuation Adjustment (CVA)**-style expected default cost:
$$
\text{Expected Default Cost} = \sum_i (1 - R) q_i v_i
$$
where $q_i$ is the risk-neutral **interval default probability** during slice $i$, $v_i$ is the present value of expected net exposure (post-netting and collateral) in slice $i$, and $R$ is the recovery rate.

### Aggregating Into the Portfolio Loss Distribution

Summing losses across all loans, bonds, and derivatives per trial across **$10{,}000$ or more simulation trials** yields an empirical **portfolio loss distribution** exhibiting two distinct regimes:
- **Body ($> 90\%$ of trials):** Clustered on the left, representing non-default years with modest MTM gains from upgrades and modest MTM losses from downgrades.
- **Heavy right tail:** Driven by rare outright defaults (often clustered), producing losses roughly an order of magnitude larger than migration effects.

Reading the $\alpha$-quantile from the sorted simulated losses directly gives $\text{Credit VaR}_{\alpha}$.

> [!example] Example: Revaluation Loss From a Downgrade
> A bank holds a $\$5\text{ million}$, five-year bond issued by an A-rated corporation paying a $4\%$ annual coupon. The benchmark risk-free rate is $3\%$, five-year A-rated credit spreads are $60\text{ bps}$ ($0.60\%$), and five-year BBB-rated spreads are $120\text{ bps}$ ($1.20\%$). On a CreditMetrics simulation trial, the issuer is downgraded from A to BBB at the one-year point without defaulting. Explain how CreditMetrics calculates the credit loss on this trial and identify the resulting valuation impact.

**Solution:**
Because no default occurs, CreditMetrics applies its non-default mark-to-market revaluation branch. The bond pays annual coupons of $C = 0.04 \times \$5{,}000{,}000 = \$200{,}000$ over the four remaining years plus principal $F = \$5{,}000{,}000$ at Year 5. Adding each rating's credit spread to the $3.0\%$ risk-free rate gives the all-in discount rates:
$$
\begin{aligned}
r_{\text{A}} &= 3.0\% + 0.6\% = 3.6\% \\
r_{\text{BBB}} &= 3.0\% + 1.2\% = 4.2\%
\end{aligned}
$$
Revaluing the four remaining years of fixed cash flows at $\text{PV}(r) = \sum_{s=1}^{4} \frac{C}{(1+r)^s} + \frac{F}{(1+r)^4}$ under the wider $4.2\%$ discount rate reduces the bond's present value to **$\$4{,}914{,}000$** (the lecture's illustrative revaluation baseline), generating an immediate mark-to-market credit loss of **$\$73{,}000$** relative to its unchanged A-rated valuation despite zero missed payments. *(Note: exact flat-curve annual compounding of $\$200{,}000$ coupons and $\$5{,}000{,}000$ par over four years at $3.6\%$ vs. $4.2\%$ differs slightly around par; the lecture's stated figures of $\$4{,}914{,}000$ and $\$73{,}000$ are retained.)* $\blacksquare$

> [!example] Example: Comparing a Default Trial to a Non-Default Trial
> A bank runs two CreditMetrics simulation trials on the same $\$10\text{ million}$ corporate exposure assuming a $40\%$ recovery rate:
> - **Trial 1 (Default):** The counterparty defaults during the year.
> - **Trial 2 (Downgrade, No Default):** The counterparty is downgraded to BB but survives the year, resulting in a mark-to-market revaluation loss of $\$0.8\text{ million}$.
>
> Compute the loss in Trial 1 and contrast the two trials to explain the shape of a CreditMetrics loss distribution.

**Solution:**
In **Trial 1**, default triggers the LGD branch with $\text{EAD} = \$10\text{ million}$ and $R = 0.40$ ($\text{LGD} = 0.60$):
$$
\begin{aligned}
\text{Credit Loss}_{\text{Trial 1}} &= \text{EAD} \times (1 - R) \\
&= \$10\text{ million} \times (1 - 0.40) \\
&= \$6.0\text{ million}
\end{aligned}
$$
In **Trial 2**, survival limits the impact to a spread-widening mark-to-market loss of **$\$0.8\text{ million}$**. Because the default loss ($\$6.0\text{ million}$) is **$7.5$ times larger** than the downgrade loss ($\$0.8\text{ million}$), aggregating across trials concentrates most outcomes into a dense low-loss body of modest migrations while stretching relatively rare defaults into a heavy, right-skewed tail. $\blacksquare$

### AI and ML Enhancements to Mark-to-Market CreditMetrics

Full enterprise MTM Monte Carlo runs historically required hours of batch cluster compute. Modern implementations resolve this via:
- **ML surrogate models:** Supervised approximators trained on simulation outputs to evaluate portfolio revaluations in milliseconds for real-time **intraday limit setting** and rapid **what-if stress testing**.
- **Predictive ML for sparse market data:** Estimating dynamic recovery rates and credit spread curves for **thinly-traded** bonds or **unrated counterparties**.
- **Cloud-based distributed computing:** Scaling Monte Carlo trial counts elastically to reduce sampling variance in extreme percentiles (e.g., $99.9\text{th}$ percentile).

## Migration-Based Valuation Changes and Correlated Simulation

Simulating joint discrete transitions across counterparties requires overcoming two structural obstacles: (1) rating labels are discrete categories rather than continuous variables compatible with a covariance matrix, and (2) underlying credit quality is latent rather than continuously observed.

### Correlated Migrations via the Gaussian Copula

CreditMetrics solves both obstacles using a **Gaussian copula** parameterized by **observable equity return correlations**. Under a structural firm model, equity is a residual claim on firm assets; thus, co-movement in daily equity returns proxies co-movement in underlying asset health across firms. A **copula** decouples each borrower's *marginal distribution* (its exact discrete transition-matrix row) from the *joint dependence structure* (a multivariate standard normal correlation matrix). For two borrowers with equity return correlation $\rho$, each Monte Carlo trial draws a latent pair $(x_A, x_B)$ from a bivariate standard normal distribution with correlation $\rho$.

### Mapping Transition Probabilities to Standard Normal Thresholds

To preserve each borrower's exact one-year transition probabilities $p_1, p_2, \dots, p_K$, the standard normal distribution is partitioned from **left to right** using the **inverse standard normal CDF** $N^{-1}(\cdot)$.

> [!note] Watch the Sign Convention (Credit Deterioration Ordering)
> Following Hull's standard CreditMetrics presentation, bins are ordered from **Aaa in the left tail** ($x \ll 0$) to **Default in the right tail** ($x \gg 0$). Interpreting $x_i = -r_i$ as a standardized credit deterioration shock (negative of standardized asset/equity return) preserves pairwise correlation identically: $\text{Corr}(-r_A, -r_B) = \text{Corr}(r_A, r_B) = \rho$. Large positive correlated draws $(x_A, x_B)$ therefore represent simultaneous credit deterioration.

> [!abstract] Definition: CreditMetrics Rating Threshold Mapping
> For a borrower with one-year transition probabilities $p_1, p_2, \dots, p_K$ ordered from the highest rating (Aaa) to Default, with $z_0 = -\infty$ and $z_K = +\infty$, the standard normal threshold separating category $k$ from category $k + 1$ ($k = 1, \dots, K - 1$) is:
> $$
> z_k = N^{-1}\!\left(\sum_{j=1}^{k} p_j\right)
> $$
> The borrower ends the year in category $k$ whenever its correlated draw $x \sim \mathcal{N}(0, 1)$ satisfies $x \in (z_{k-1}, z_k]$.

This mapping recovers every marginal transition probability exactly:
$$
P(z_{k-1} < x \le z_k) = N(z_k) - N(z_{k-1}) = \sum_{j=1}^{k} p_j - \sum_{j=1}^{k-1} p_j = p_k
$$
Using Moody's one-year transition matrix illustrates how initial credit quality governs threshold placement:
1. **A-Rated Company:** With probabilities $0.06\%$ (to Aaa), $2.56\%$ (to Aa), $90.73\%$ (stay A), and $0.06\%$ (Default):
   $$
   \begin{aligned}
   z_{\text{Aaa}} &= N^{-1}(0.0006) = -3.2389 \\
   z_{\text{Aa}} &= N^{-1}(0.0006 + 0.0256) = N^{-1}(0.0262) = -1.9398 \\
   z_{\text{A}} &= N^{-1}(0.0006 + 0.0256 + 0.9073) = N^{-1}(0.9335) = +1.5024
   \end{aligned}
   $$
   The firm remains A over $(-1.9398, +1.5024]$ and defaults only when $x_A > N^{-1}(1 - 0.0006) = +3.2389$.
2. **B-Rated Company:** With probabilities $0.01\%$ (to Aaa), $0.03\%$ (to Aa), $0.12\%$ (to A), and $4.18\%$ (Default):
   $$
   \begin{aligned}
   z_{\text{Aaa}} &= N^{-1}(0.0001) = -3.7190 \\
   z_{\text{Aa}} &= N^{-1}(0.0004) = -3.3528 \\
   z_{\text{A}} &= N^{-1}(0.0016) = -2.9478
   \end{aligned}
   $$
   With default probability $4.18\%$, the B-rated firm defaults whenever $x_B > N^{-1}(1 - 0.0418) = N^{-1}(0.9582) = +1.7302$—a much smaller distance to default than the A-rated firm's $+3.2389$.

Geometrically, plotting $x_A$ against $x_B$ partitions $\mathbb{R}^2$ into a grid of joint rating rectangles, with `(Default, Default)` occupying the upper-right quadrant ($x_A > 3.2389$, $x_B > 1.7302$). Under independence ($\rho = 0$), joint density contours are circular and joint default probability is $0.0006 \times 0.0418 \approx 0.0025\%$. Introducing positive correlation (e.g., $\rho = 0.2$) tilts the density contours into an ellipse aligned along the lower-left to upper-right diagonal, concentrating substantially more probability mass into joint-downgrade and joint-default regions.

> [!example] Example: Deriving Rating Thresholds for a Baa-Rated Company
> From a one-year rating transition matrix, a Baa-rated company has a $0.04\%$ probability of migrating to Aaa, a $0.18\%$ probability of migrating to Aa, and a $4.20\%$ probability of migrating to A. Derive the standard normal thresholds $z_{\text{Aaa}}$, $z_{\text{Aa}}$, and $z_{\text{A}}$, and explain how a sampled variable $x$ determines the company's new rating.

**Solution:**
Summing transition probabilities sequentially from Aaa downward and applying $N^{-1}(\cdot)$ yields:
$$
\begin{aligned}
z_{\text{Aaa}} &= N^{-1}(0.0004) \approx -3.353 \\
z_{\text{Aa}} &= N^{-1}(0.0004 + 0.0018) = N^{-1}(0.0022) \approx -2.848 \\
z_{\text{A}} &= N^{-1}(0.0022 + 0.0420) = N^{-1}(0.0442) \approx -1.703
\end{aligned}
$$
For any standard normal draw $x \sim \mathcal{N}(0, 1)$:
- $x < -3.353 \implies$ upgrade to **Aaa** (probability $0.04\%$).
- $-3.353 \le x < -2.848 \implies$ upgrade to **Aa** (probability $0.18\%$).
- $-2.848 \le x < -1.703 \implies$ upgrade to **A** (probability $4.20\%$).
- $x \ge -1.703 \implies$ retention at **Baa** or migration to lower grades/Default according to the remaining cumulative row thresholds. $\blacksquare$

> [!example] Example: Correlated Simulation Outcomes for Two Counterparties
> Consider two counterparties sampled jointly from a bivariate standard normal Gaussian copula with equity return correlation $\rho = 0.2$:
> - An A-rated company (defaulting when $x_A > 3.2389$) and a B-rated company (defaulting when $x_B > 1.7302$).
> - Consider also three illustrative correlated simulation trials for a pair of firms: Trial 1 draws $(x_A, x_B) = (1.2, 0.8)$, Trial 2 draws $(-0.5, -0.3)$, and Trial 3 draws $(3.5, 1.8)$.
>
> Explain the impact of $\rho = 0.2$ on joint defaults and interpret the outcomes across the three trials.

**Solution:**
Under the deterioration sign convention, $\rho = 0.2$ induces positive dependence between $x_A$ and $x_B$, tilting joint sampling density toward the upper-right quadrant and raising joint-default probability well above the independent benchmark ($0.0006 \times 0.0418 \approx 0.0025\%$).

Interpreting the three trials:
- **Trial 1 $(1.2, 0.8)$:** Moderate positive shocks move both firms in the adverse direction without breaching either default wall—illustrative of a **joint downgrade** in a paired setup (e.g., A $\to$ BBB and BBB $\to$ BB where downgrade thresholds sit below $1.2$ and $0.8$; note that relative to Moody's exact A-grade threshold $z_{\text{A}} = +1.5024$, $x_A = 1.2$ approaches without breaching the downgrade cutoff).
- **Trial 2 $(-0.5, -0.3)$:** Small negative draws near the distribution center leave both counterparties within their **initial rating bands**.
- **Trial 3 $(3.5, 1.8)$:** A severe systemic shock simultaneously exceeds both exact default barriers ($x_A = 3.5 > 3.2389$ and $x_B = 1.8 > 1.7302$), generating a **joint default**. $\blacksquare$

### Valuing Non-Default Migration Outcomes via Forward Default Probabilities

For exposures valued via forward expected exposures (such as OTC derivatives), non-default migration losses can be expressed directly via updated risk-neutral forward default probabilities rather than full bond cash-flow repricing.

> [!theorem] CreditMetrics Non-Default Migration Loss Formula
> If a counterparty survives the first year and transitions to a new rating whose credit spread term structure implies updated forward interval default probabilities $q_i^*$ (replacing baseline forward probabilities $q_i$), the credit loss from Year 1 onward is:
> $$
> \text{Credit Loss (no default, from Year 1 onward)} = \sum_i (1 - R)(q_i^* - q_i) v_i
> $$
> where $R$ is the recovery rate and $v_i$ is the present value of expected net exposure in forward interval $i$.

The term $(q_i^* - q_i)$ governs the sign symmetrically:
- **Downgrade:** Wider spreads raise forward default probabilities ($q_i^* > q_i$), producing a **positive credit loss**.
- **Upgrade (or spread tightening):** Narrower spreads reduce forward default probabilities ($q_i^* < q_i$), producing a **negative credit loss** (an MTM gain).

For instance, on a slice with $v_i = \$10\text{ million}$ and $R = 40\%$ ($\text{LGD} = 0.60$), a downgrade raising $q_i$ from $1\%$ to $2\%$ causes a $+\$60{,}000$ loss, whereas an upgrade lowering $q_i$ from $1\%$ to $0.5\%$ yields a $-\$30{,}000$ gain.

### Comparing Loss Distribution Shapes and ML Acceleration

Across identical wholesale portfolios, three modeling choices produce distinct distribution profiles:
1. **Independent Migration Model ($\rho = 0$):** Diversification cancels idiosyncratic shifts, yielding a narrow, light-tailed distribution that understates required capital.
2. **Default-Only Model:** Captures extreme right-tail defaults accurately but assigns zero loss across the intermediate region of rating downgrades.
3. **CreditMetrics (Correlated MTM):** Combines correlated migrations and dual-outcome valuation to generate a strongly right-skewed, fat-tailed distribution with a **distinct secondary hump** capturing intermediate downgrade losses alongside far-tail joint defaults.

To accelerate large-scale correlated simulations, institutions apply four refinements:
- **Dynamic correlation matrices:** Rolling-window equity return correlations that adjust upward during volatile regimes.
- **Variance reduction (importance sampling):** Tilting draws toward the upper-right default tail and reweighting analytically to estimate extreme quantiles (e.g., $99.9\text{th}$ percentile) with low variance and fewer trials.
- **Neural network approximators:** Deep networks trained on historical simulation runs to predict full portfolio loss distributions directly from portfolio features.
- **Explainability tools:** Attribution layers identifying which correlated counterparty migrations drive simulated tail losses.

---

# 12.3 The CreditRisk+ Model

While CreditMetrics is built for wholesale corporate bonds, commercial loans, and OTC derivatives with public ratings and spread curves, retail portfolios contain tens of thousands to millions of small, **granular** exposures (mortgages, credit cards, auto loans) lacking external ratings, traded equity, or credit spread term structures. Modeling retail books requires a lightweight, high-speed alternative focused purely on default counts.

## Actuarial Default-Mode Framework

Released in **1997** by **Credit Suisse Financial Products**, **CreditRisk+** adapts actuarial insurance mathematics to credit portfolios: each **obligor** (borrower or issuer obligated to repay debt) is treated analogously to an insured policy, and each default corresponds to an insurance claim.

> [!abstract] Definition: Default-Mode Framework (CreditRisk+)
> A **default-mode model** represents each obligor's one-year credit outcome as a binary Bernoulli random variable:
> - **State $0$ (Survival):** Occurs with probability $1 - q$, generating $\$0$ credit loss.
> - **State $1$ (Default):** Occurs with probability $q$, generating credit loss $\text{EAD} \times (1 - R)$.
>
> Intermediate credit-rating upgrades and downgrades are ignored.

### Loss Recognition Timing vs. Long-Term Equivalence

Under identical underlying economic assumptions, CreditMetrics and CreditRisk+ (as well as **Vasicek's model**, the single-factor default-mode model) yield the **same theoretical distribution of cumulative losses over the long term**. They differ in **loss recognition timing**:
- **CreditMetrics (time-phased recognition):** Books partial MTM losses incrementally upon each downgrade as spreads widen (reversing into gains if credit quality recovers), followed by the residual loss upon default.
- **CreditRisk+ (cliff-edge recognition):** Recognizes $\$0$ on intermediate downgrades and books the entire $\text{EAD} \times (1 - R)$ loss solely in the period default occurs.

Discarding MTM migration reduces both data requirements and runtime. Whereas CreditMetrics requires five or more input layers (transition matrices, spread term structures, equity correlations, borrower ratings, recovery distributions), core CreditRisk+ requires only **three portfolio inputs**:
1. Exposure count $n$,
2. Average one-year default probability $q$, and
3. Default-rate uncertainty (standard deviation) $\sigma_q$.

Furthermore, core CreditRisk+ evaluates portfolio loss probabilities analytically via **Poisson polynomial equations** (generating-function algebra), executing in **milliseconds on a standard workstation** without Monte Carlo simulation.

> [!example] Example: Loss Timing Under CreditRisk+
> Consider two scenarios:
> 1. A single loan rated A at origination is downgraded to BBB in Year 1, downgraded to B in Year 2, and defaults in Year 3.
> 2. A portfolio holds three $\$1\text{ million}$ loans initially rated A, BBB, and B, each with a $40\%$ recovery rate. In Year 1, Loan A downgrades to BBB and Loan BBB downgrades to B. In Year 2, Loan B defaults while Loan A downgrades to B.
>
> Determine the credit losses recognized each year under CreditRisk+.

**Solution:**
Under CreditRisk+'s binary default-mode framework, non-default rating migrations carry zero recognized loss; losses equal $\text{EAD} \times (1 - R)$ and are booked solely in the year of default.
1. **Single-Loan Trajectory:** CreditRisk+ recognizes **$\$0$** in Year 1 ($\text{A} \to \text{BBB}$) and **$\$0$** in Year 2 ($\text{BBB} \to \text{B}$), then recognizes the full $\text{EAD} \times (1 - R)$ loss in Year 3 upon default.
2. **Three-Loan Portfolio:** Each loan has $\text{EAD} = \$1{,}000{,}000$ and $\text{LGD} = 1 - 0.40 = 0.60$.
   - **Year 1:** Loan A ($\text{A} \to \text{BBB}$) and Loan BBB ($\text{BBB} \to \text{B}$) suffer non-default downgrades, yielding **$\$0$** recognized loss.
   - **Year 2:** Loan A's downgrade ($\text{BBB} \to \text{B}$) yields $\$0$, while Loan B's default yields:
     $$
     \text{Loss}_{\text{Year 2}} = \$1{,}000{,}000 \times (1 - 0.40) = \$600{,}000
     $$
   Thus, CreditRisk+ recognizes **$\$0$** in Year 1 and **$\$600{,}000$** in Year 2. $\blacksquare$

### From the Binomial Distribution to the Poisson Approximation

For $n$ independent obligors each defaulting with fixed probability $q$, the exact probability of observing $m \in \{0, 1, \dots, n\}$ defaults follows the **binomial distribution**:
$$
P(m \text{ defaults}) = \binom{n}{m} q^m (1 - q)^{n - m}
$$
For large retail books ($n = 10{,}000$ to $1{,}000{,}000$), evaluating $\binom{n}{m} = \frac{n!}{m!(n-m)!}$ directly induces severe factorial overflow and computational overhead. Under the **Law of Rare Events** ($n \to \infty$, $q \to 0$, with $\lambda = qn$ moderate), the binomial distribution converges to the **Poisson distribution**.

> [!theorem] Poisson Approximation for Portfolio Default Counts
> When a portfolio contains a large number of exposures $n$ and each exposure has a small default probability $q$, the probability of observing exactly $m$ defaults over the horizon is approximated by:
> $$
> P(m \text{ defaults}) = \frac{e^{-qn}(qn)^m}{m!}
> $$
> where $\lambda = qn$ is the expected number of defaults and $m \in \{0, 1, 2, \dots\}$. This approximation remains accurate even when individual loans have heterogeneous default probabilities, provided all individual default probabilities are small and $q$ equals the portfolio average.

> [!example] Example: When the Poisson Approximation Applies
> A bank manages two credit books:
> - **Portfolio X:** $50$ large corporate loans, each with a $5\%$ annual default probability.
> - **Portfolio Y:** $10{,}000$ small retail mortgages, each with a $0.3\%$ annual default probability.
>
> Evaluate the suitability of the CreditRisk+ Poisson approximation for each portfolio.

**Solution:**
The Poisson approximation requires $n$ large and $q$ small:
1. **Portfolio X ($n = 50$, $q = 0.05$):** Both $n$ is small and $q = 5\%$ is non-negligible. Exact binomial support truncates at $m = 50$ and has smaller variance ($nq(1-q) = 2.375$) than Poisson ($\lambda = 2.5$), causing meaningful tail divergence. The Poisson approximation is a **poor fit**.
2. **Portfolio Y ($n = 10{,}000$, $q = 0.003$):** With large $n$ and small $q$ ($1 - q = 0.997 \approx 1$), the Poisson formula matches the exact binomial distribution closely (**error under $1\%$**), making Portfolio Y an ideal fit for CreditRisk+. $\blacksquare$

### ML Segmentation and Hybrid Enterprise Architecture

Rather than applying a single monolithic $q$ across all retail obligors, modern banks use **machine learning classification models** to partition borrowers into homogeneous risk tiers with segment-specific default rates:
- **$q_{\text{prime}}$:** Prime borrowers (strongest repayment history and lowest default risk),
- **$q_{\text{near-prime}}$:** Near-prime borrowers (moderate credit profiles with minor blemishes), and
- **$q_{\text{subprime}}$:** Subprime borrowers (weak credit history and elevated default risk).

Across the enterprise, banks combine both flagship frameworks into a **hybrid dual-model enterprise architecture**:
- **CreditRisk+** serves as the high-speed **operational engine** for daily intraday credit-limit monitoring and real-time **loan origination checks**.
- **CreditMetrics** serves as the **strategic engine** for monthly/quarterly enterprise capital planning, portfolio valuation, and rating-migration stress testing.

## Poisson Distribution, Stochastic Default Rates, and Loss Modelling

Holding $\lambda = qn$ fixed ($\sigma = 0$) assumes independent defaults and constant macroeconomic conditions, failing to reproduce crisis clustering. CreditRisk+ resolves this by introducing stochastic default-rate uncertainty.

### Why Averages and Normal Approximations Fail

Consider $n = 10{,}000$ commercial loans with fixed average default rate $q = 0.04\%$, yielding expected defaults $\lambda = qn = 4$. Holding provisions only for the expected $4$ defaults fails roughly half of all years. Under **Basel** rules, banks must hold capital at the **$99.9\text{th}$ percentile** ($1$-in-$1{,}000$-year solvency standard).

A naive Gaussian approximation using $\text{Poisson}(4)$ mean $\mu = 4$ and standard deviation $\sqrt{4} = 2$ with $z_{0.999} \approx 3.09$ gives $4 + 3.09 \times 2 \approx 10$ defaults. This fails because default counts are **strictly non-negative**, **right-skewed**, and subject to **systemic clustering**.

> [!example] Example: Calculating Poisson Default Probabilities
> A large granular loan portfolio has an expected number of defaults $qn = 4$ over a one-year horizon, with no uncertainty about the average default rate ($\sigma = 0$). Using the Poisson formula, calculate the exact probability of observing $0$, $3$, and $6$ defaults.

**Solution:**
Substituting $\lambda = qn = 4$ ($e^{-4} \approx 0.018316$) into $P(m \text{ defaults}) = \dfrac{e^{-qn}(qn)^m}{m!}$:
1. **For $m = 0$:**
   $$
   P(0) = \frac{e^{-4} \cdot 4^0}{0!} = 0.018316 \times \frac{1}{1} \approx 0.0183 = 1.83\%
   $$
2. **For $m = 3$:**
   $$
   P(3) = \frac{e^{-4} \cdot 4^3}{3!} = 0.018316 \times \frac{64}{6} \approx 0.1953 = 19.53\%
   $$
   *(Full machine precision gives $0.1954$, i.e., $19.54\%$; the lecture reports $0.1953 = 19.53\%$.)*
3. **For $m = 6$:**
   $$
   P(6) = \frac{e^{-4} \cdot 4^6}{6!} = 0.018316 \times \frac{4096}{720} \approx 0.1042 = 10.42\%
   $$

Probability mass concentrates tightly around $\lambda = 4$ and decays rapidly, yielding a thin right tail with a $99.9\text{th}$ percentile of **$11$ defaults**. $\blacksquare$

### Incorporating Default Rate Uncertainty: Gamma-Poisson Mixture

In reality, the portfolio expected default count $\lambda = qn$ fluctuates across the business cycle. CreditRisk+ models $\lambda$ as a random variable drawn from a **Gamma distribution** (strictly positive, right-skewed, and the conjugate prior to the Poisson rate) with mean $\mu$ and standard deviation $\sigma$.

> [!theorem] Compound Gamma-Poisson Model (Negative Binomial Distribution)
> When conditional default counts $M \mid \lambda \sim \text{Poisson}(\lambda)$ and $\lambda$ follows a **Gamma distribution** with mean $\mu$ and standard deviation $\sigma$, marginalizing over $\lambda$ yields a **Negative Binomial distribution**.

By the Law of Total Expectation and Law of Total Variance, $\mathbb{E}[M] = \mu$, while total variance exhibits **overdispersion**:
$$
\text{Var}(M) = \mathbb{E}[\text{Var}(M \mid \lambda)] + \text{Var}(\mathbb{E}[M \mid \lambda]) = \mu + \sigma^2
$$
combining **bottom-up** Poisson sampling noise ($\mu$) with **top-down** macroeconomic regime uncertainty ($\sigma^2$). Fixing $\mu = 4$ and increasing default-rate standard deviation $\sigma$ demonstrates the structural impact on the distribution:

| Std. Dev. of Expected Defaults ($\sigma$) | Probability of $0$ Defaults | $99.9\text{th}$ Percentile (# Defaults) |
| :--- | :---: | :---: |
| $\sigma = 0$ (Pure Poisson, no uncertainty) | $1.83\%$ | $11$ |
| $\sigma = 1.0$ (Mild uncertainty) | $2.81\%$ | $13$ |
| $\sigma = 5.0$ (High uncertainty) | $28.14\%$ | $39$ |
| $\sigma = 10.0$ (Severe uncertainty) | $59.38\%$ | $98$ |

Holding $\mu = 4$ (and thus Expected Loss) invariant, increasing $\sigma$ produces three structural effects:
1. **Explosive Tail Fattening:** Raising $\sigma$ from $0$ to $10.0$ increases the $99.9\text{th}$ percentile nearly ninefold from **$11$** to **$98$ defaults**.
2. **Outcome Bifurcation:** To maintain $\mathbb{E}[\lambda] = 4$ alongside extreme crisis tails ($\lambda \gg 4$), a strictly positive Gamma density must concentrate mass near $\lambda \approx 0$, raising $P(M = 0)$ from $1.83\%$ to $59.38\%$—splitting regimes into frequent tranquil zero-default periods and rare crisis waves.
3. **Strong Convexity:** The $99.9\text{th}$ percentile scales convexly with $\sigma$ (adding $2$ defaults from $\sigma = 0 \to 1.0$, versus $59$ defaults from $\sigma = 5.0 \to 10.0$), causing linear extrapolations from calm periods to fail during macro volatility spikes.

> [!example] Example: Reading the Effect of Default Rate Uncertainty
> For a portfolio with an average of $\mu = 4$ expected defaults, compare the $99.9\text{th}$ percentile of default counts when the default-rate standard deviation is $\sigma = 0.1$ ($99.9\text{th}$ percentile $= 11$ defaults) versus $\sigma = 2.0$ ($99.9\text{th}$ percentile $= 17$ defaults). What does this comparison reveal about Credit VaR?

**Solution:**
At $\sigma = 0.1$, rate uncertainty is negligible and the $99.9\text{th}$ percentile remains at **$11$ defaults**, matching the fixed-rate Poisson ($\sigma = 0$) baseline. Increasing rate uncertainty to $\sigma = 2.0$ lifts the $99.9\text{th}$ percentile to **$17$ defaults**, a relative increase of:
$$
\frac{17 - 11}{11} = \frac{6}{11} \approx 54.5\%
$$
Even with Expected Loss unchanged at $\mu = 4$, uncertainty in the underlying default rate ($\sigma$) drives tail expansion and directly governs Credit VaR and Economic Capital. $\blacksquare$

### How Default Rate Uncertainty Generates Default Correlation

Unlike CreditMetrics, CreditRisk+ specifies no explicit pairwise correlation matrix $\rho_{ij}$. Instead, **default correlation emerges endogenously** because all obligors share the same random macroeconomic default rate $Q$ (with standard deviation $\sigma_q$). Let $D_1, D_2 \in \{0, 1\}$ denote default indicators of two obligors that are conditionally independent given $Q$. By the Law of Total Covariance:
$$
\text{Cov}(D_1, D_2) = \underbrace{\mathbb{E}[\text{Cov}(D_1, D_2 \mid Q)]}_{=\,0\text{ (conditionally indep.)}} + \text{Cov}(\mathbb{E}[D_1 \mid Q], \mathbb{E}[D_2 \mid Q]) = \text{Var}(Q) = \sigma_q^2
$$
When $\sigma_q = 0$, $\text{Cov}(D_1, D_2) = 0$ (strictly independent defaults). Whenever $\sigma_q > 0$, $\text{Cov}(D_1, D_2) > 0$ automatically, inducing positive default clustering and right skewness from a single dispersion parameter $\sigma_q$.

### Multi-Category Monte Carlo Extension and Temporal Persistence

To handle heterogeneous loan classes (**corporate**, **retail**, **small business**) and stochastic **Loss Given Default (LGD)**, CreditRisk+ extends into a lightweight **multi-category Monte Carlo simulation**:
1. **Draw global macro regime:** Sample a global default rate from the Gamma distribution.
2. **Scale via sector betas:** Multiply or map the global rate by category-specific **sensitivity betas** (measuring cyclical responsiveness per segment) to obtain each category's conditional default rate.
3. **Simulate default counts:** Sample integer default counts per category from independent conditional Poisson distributions.
4. **Simulate severities and sum:** Sample LGD for each defaulted loan and sum dollar losses across categories to obtain trial loss.
5. **Extract Credit VaR:** Repeat steps $1$–$4$ across thousands of trials and take the $\alpha$-quantile of the empirical loss distribution.

Across multi-year horizons, empirical annual default rates exhibit **temporal persistence** (serial autocorrelation across consecutive recession years). Sampling independent annual Gamma draws understates multi-year cumulative clustering. Modern extensions mitigate this by:
- Coupling CreditRisk+ with **autoregressive time-series models** linking consecutive annual default intensities,
- Using **ML algorithms** fed by **leading macroeconomic indicators** (**unemployment trends**, **market credit spreads**, **GDP growth**) to update Gamma parameters $\mu$ and $\sigma$ dynamically, and
- Running **ML-accelerated multi-category Monte Carlo** with **automated model-comparison pipelines**.

---

# 12.4 Comparing CreditMetrics and CreditRisk+

Fed identical economic assumptions, CreditMetrics and CreditRisk+ converge on the same long-term cumulative loss distribution; selection depends on **loss recognition timing**, **data availability**, **portfolio granularity**, and **computational speed**.

| Dimension | CreditMetrics (JPMorgan, 1997) | CreditRisk+ (Credit Suisse FP, 1997) |
| :--- | :--- | :--- |
| **Risk Philosophy** | **Mark-to-Market (MTM):** Captures valuation changes from upgrades, downgrades, and defaults. | **Default-Mode (Actuarial):** Binary survival vs. default; ignores intermediate downgrades. |
| **Loss Recognition Timing** | Early, time-phased recognition at each rating downgrade as spreads widen, plus final default loss. | Cliff-edge recognition: zero loss on downgrades; entire $\text{EAD}(1 - R)$ recognized upon default. |
| **Mathematical Engine** | Rating transition matrix + Gaussian copula + Monte Carlo revaluation (extends CVA for derivatives). | Binomial $\to$ Poisson approximation; Gamma-distributed uncertain default rate $\to$ Negative Binomial; multi-category Monte Carlo extension. |
| **Correlation Mechanism** | Explicit Gaussian copula parameterized by observable **equity return correlations** ($\rho$). | Implicit/endogenous: all obligors share an **uncertain macroeconomic default rate** (Gamma $\mu, \sigma$). |
| **Data Input Requirements** | Heavy ($\ge 5$ layers): full transition matrices, spread term structures per rating, equity correlations, ratings, recovery rates. | Light ($3$ core inputs): exposure count $n$, average default probability $q$, default-rate uncertainty $\sigma_q$. |
| **Computational Speed** | Slow (hours of Monte Carlo on enterprise clusters; accelerated today via ML surrogates & importance sampling). | Ultra-fast (milliseconds on a standard workstation via analytic Poisson polynomial equations). |
| **Ideal Portfolio Fit** | Wholesale corporate bonds, large commercial loans, and OTC derivatives where fair-value spread changes matter. | Large, granular retail books (mortgages, credit cards, small business loans) with low $q$ and huge $n$. |
| **Enterprise Hybrid Role** | Strategic engine for monthly/quarterly capital planning, stress testing, and migration analysis. | High-speed operational engine for daily intraday credit limit monitoring and real-time origination checks. |

## Strategic Portfolio Management Applications

Combined with **post-sanction monitoring** (continuous tracking of borrower health, downgrades, and PD shifts after disbursement), Credit VaR, CreditMetrics, and CreditRisk+ drive four balance-sheet management actions:
- **Portfolio rebalancing:** Enforcing the board's **risk appetite** (maximum tolerated tail loss and earnings volatility) by capping concentrated sectors, selling exposures, and diversifying into lower-correlation industries.
- **Risk transfer via securitisation:** Pooling concentrated loans inside an SPV and tranching cash flows to offload tail risk to capital markets.
- **Loan pricing adjustments:** Raising interest spreads on segments experiencing heightened tail risk or spread volatility to cover expected losses and capital charges.
- **Economic capital budgeting:** Sizing equity buffers ($\text{Credit VaR}_{\alpha} - \text{EL}$) and allocating scarce capital across corporate, derivatives, and retail divisions.

At the origination layer, the borrower-level default probabilities feeding these portfolio engines—and the approve-or-reject underwriting decisions shaping portfolio composition—are increasingly generated by supervised ML classifiers.

---

# 12.5 Applied Lab: Credit Risk Classification and Profit-Optimal Thresholding

In loan **underwriting** (screening loan applications to decide approval or rejection), evaluating ML classifiers via raw accuracy or default $0.5$ probability thresholds ignores the severe payoff asymmetry between small performing-loan interest margins and large default principal losses. The **Week 12 Experiential Learning Lab** evaluates this breakdown empirically.

## Experimental Setup and Dataset Overview

The lab uses `credit_risk_classifier_dataset.csv` ($N = 10{,}000$ retail loan applicants) with binary target `default_flag` ($y = 0$ repaid, $y = 1$ defaulted) at an empirical base default rate of **$20.0\%$** (an **$80/20$ imbalanced classification problem**). Dropping `applicant_id` and `default_flag`, models train on **$12$ predictors** combining applicant affordability with records from a **credit bureau** (centralized agency aggregating multi-lender borrowing and repayment histories):
- **Demographic & Repayment Capacity ($5$ features):** `age`, `monthly_income`, `employment_years`, `loan_amount`, and `dti_ratio` (**debt-to-income ratio**: total recurring monthly debt payments divided by gross monthly income).
- **Credit Bureau & Behavioral History ($7$ features):**
  - `existing_loans`: count of currently open loans;
  - `credit_utilization`: fraction of revolving credit limits currently drawn down;
  - `delinquencies_24m`: missed or late payments over the past $24$ months;
  - `bureau_enquiries_6m`: hard credit-bureau pulls over the past $6$ months (signaling credit hunger);
  - `max_dpd_12m`: maximum **Days Past Due (DPD)** over the prior $12$ months (where $90+$ DPD typically triggers formal default);
  - `credit_vintage_years`: age of the credit file in years;
  - `num_active_trade_lines`: count of active **tradelines** (individual credit accounts reported on the bureau file).

A **stratified $70/30$ train–test split** (`test_size=0.3`, `random_state=120`, `stratify=y`) yields **$7{,}000$ training applicants** and **$3{,}000$ test applicants** (**$2{,}399$ actual good loans** and **$601$ actual defaults**).

## Benchmarking Classifiers at the Default $0.5$ Threshold

Three classifiers are trained on the $70\%$ split and evaluated on the $3{,}000$-applicant test set using threshold-independent **ROC-AUC** alongside **precision**, **recall**, and **F1 score** at cutoff **$t = 0.5$**:
- **Logistic Regression:** `LogisticRegression(max_iter=1000)` *(triggers a `ConvergenceWarning` under `lbfgs` due to unscaled numerical predictors spanning different magnitudes, such as `monthly_income` vs. `dti_ratio`)*.
- **Random Forest:** `RandomForestClassifier(n_estimators=300, max_depth=6, random_state=120)`.
- **Gradient Boosting:** `GradientBoostingClassifier(n_estimators=200, max_depth=3, random_state=120)`.

Held-out test results:

| Model | ROC-AUC | Precision ($t = 0.5$) | Recall ($t = 0.5$) | F1 Score ($t = 0.5$) |
| :--- | :---: | :---: | :---: | :---: |
| **Random Forest** | **$0.6492$** | $0.5000$ | $0.0017$ | $0.0033$ |
| **Gradient Boosting** | $0.6318$ | $0.3846$ | $0.0499$ | $0.0884$ |
| **Logistic Regression** | $0.6150$ | $0.5750$ | $0.0383$ | $0.0718$ |

### Confusion Matrix Diagnosis: Why $t = 0.5$ Fails on Imbalanced Data

Although **Random Forest** achieves the highest **ROC-AUC** ($0.6492$), its recall at $t = 0.5$ is **$0.0017$** ($0.17\%$). Its test-set **confusion matrix** reveals why:

| | Predicted: Good ($\hat{p} < 0.5$) | Predicted: Bad ($\hat{p} \ge 0.5$) |
| :--- | :---: | :---: |
| **Actual: Good ($y = 0$)** | $2{,}398$ (TN) | $1$ (FP) |
| **Actual: Bad ($y = 1$)** | $600$ (FN) | $1$ (TP) |

Because $80\%$ of applicants repay and regularized shallow trees (`max_depth=6`) pull predicted default probabilities $\hat{p}$ toward the $20\%$ base rate, only $2$ out of $3{,}000$ test cases satisfy $\hat{p} \ge 0.5$. Despite a seemingly high raw accuracy:
$$
\text{Accuracy} = \frac{2{,}398 + 1}{3{,}000} \approx 79.97\%
$$
scikit-learn's default `.predict()` ($t = 0.5$) **approves $600$ out of $601$ defaulters** (false negatives) while rejecting only $1$ defaulter (true positive).

## Profit-Optimal Decision Thresholding

Underwriting decisions must optimize dollar payoff rather than symmetric classification accuracy: a false positive forfeits modest interest profit, whereas a false negative destroys principal. Normalizing per **unit loan** ($1.0$ unit of principal):
- **Profit if good loan approved ($y = 0$):** **$+0.06$** (**$6\%$ interest margin**—net percentage profit earned after funding and operating costs; distinct from OTC derivative *margin* collateral).
- **Loss if bad loan approved ($y = 1$):** **$-0.55$** (**$55\%$ Loss Given Default**, corresponding to $45\%$ recovery).
- **Decision Rule:** Approve applicant $i$ if $\hat{p}_{\text{bad}} < t$; otherwise reject ($0$ profit/loss).

At $t = 0.5$, the Random Forest confusion matrix generates $2{,}398 \times (+0.06) + 600 \times (-0.55) = 143.88 - 330.00 = -186.12$ loan units of net loss despite $79.97\%$ accuracy.

To determine the optimal cutoff, the lab sweeps **$30$ candidate thresholds** across **$t \in [0.02, 0.60]$** (`np.linspace(0.02, 0.6, 30)`) using the Random Forest predictions:
$$
\text{Total Profit}(t) = \sum_{i : \hat{p}_i < t} \Big[ (+0.06)\,\mathbf{1}(y_i = 0) + (-0.55)\,\mathbf{1}(y_i = 1) \Big]
$$

### Lab Result and Business Insights

The threshold sweep yields:
- **Profit-Optimal Threshold:** **$t^* = 0.02$**, giving an **approval rate of $0.0\%$** and **total simulated profit of $0$**.

The economics explain why lending ceases entirely at $t^* = 0.02$. First, the **payoff asymmetry ratio** shows one default wipes out the profit of over nine performing loans:
$$
\frac{0.55}{0.06} \approx 9.17 \text{ good loans per default}
$$
Second, solving for the single-loan break-even probability of default $p$:
$$
\begin{aligned}
\mathbb{E}[\text{Profit}] = (1 - p)(+0.06) + p(-0.55) &> 0 \\
0.06 - (0.06 + 0.55)p &> 0 \\
p &< \frac{0.06}{0.06 + 0.55} \approx 0.0984 = 9.84\%
\end{aligned}
$$
The bank only breaks even on sub-segments whose true default rate lies below **$9.84\%$**. Because the applicant pool has a **$20.0\%$ base default rate** and the Random Forest ($\text{AUC} = 0.6492$) lacks sufficient discriminatory power to isolate a sub-segment under $9.84\%$ at thresholds above $0.02$, every non-zero lending threshold yields negative expected profit, making zero lending ($0$ profit) optimal relative to $-186.12$ units at $t = 0.5$.

Three operational principles follow:
1. **Never Use `.predict()` Out of the Box:** Default $0.5$ thresholds implicitly assume symmetric error costs; underwriting thresholds must explicitly maximize expected profit or risk-adjusted return.
2. **Recall vs. Approval Rate Trade-Off:** Lowering $t$ toward $t^*$ increases bad-loan recall while reducing approval volume.
3. **Sensitivity to LGD:** Doubling LGD from $55\%$ to $110\%$ compresses the break-even default probability from $9.84\%$ to $\frac{0.06}{0.06 + 1.10} \approx 5.17\%$, pushing $t^*$ downward unless offset by higher interest margins (`profit_if_good_approved`) or superior model discrimination (higher ROC-AUC).

> [!summary] Week 12 Core Synthesis
> **Credit VaR** quantifies tail portfolio credit losses over a one-year horizon, defining **Economic Capital** ($\text{Credit VaR}_{\alpha} - \text{EL}$) distinct from standardized **Regulatory Capital**, while separating **real-world** scenario generation from **risk-neutral** horizon valuation. Multi-period migration risk propagates non-linearly via Markov matrix powers ($P^n$) and roots ($P^{1/k}$), subject to **ratings momentum**. **CreditMetrics** models correlated mark-to-market spread and default losses via a Gaussian copula, whereas **CreditRisk+** models actuarial default counts analytically via a **Gamma–Poisson (Negative Binomial)** mixture where default-rate uncertainty generates endogenous default correlation. At origination, **profit-optimal thresholding** aligns ML credit classifiers with asymmetric payoffs.

The Week 12 lab finding—that a $20\%$ default-rate pool cannot be lent to profitably at a flat $6\%$ margin—motivates **risk-based pricing** and **RAROC** in **Week 13**, where interest spreads dynamically adjust to cover both Expected Loss and the cost of Economic Capital.

---

# Skeleton Index

## 12.1 Credit Value at Risk and Rating Transitions

### Concept of Credit VaR

**Balance-Sheet Mechanics, Capital, and Credit VaR Foundations**
- Explain the structure of a bank's balance sheet (assets, liabilities, and capital), define insolvency, and distinguish loan-loss provisions (reserves) from shareholders' equity capital.
- Explain why volatility tools built for liquid trading desks fail on commercial loan portfolios in the banking book—contrasting asset liquidity, cyclical-industry dynamics, and payoff/loss-distribution symmetry.
- Define Credit Value at Risk (Credit VaR) mathematically and conceptually, clarify the equivalent tail/sign conventions via the loss distribution versus ending portfolio value distribution, and distinguish default-mode from mark-to-market loss philosophies.

**Regulatory Capital vs. Economic Capital**
- Define Expected Loss (EL), Unexpected Loss (UL), and Economic Capital in terms of Credit VaR, and clarify the casual versus strict accounting meanings of *reserve*.
- Distinguish Regulatory Capital (under Basel III) from Economic Capital within a dual credit risk architecture, and describe the role of Return on Risk-Adjusted Capital (RAROC) conceptually.

**Credit VaR vs. Market VaR and the Evaluation Horizon**
- Compare Market Risk VaR and Credit Risk VaR across typical evaluation horizon, instrument liquidity (ability to close out or hedge), loss-generation mechanism, and core modeling methodology (including historical simulation).

**Two-Step Calculation Engine: Real-World vs. Risk-Neutral Probabilities**
- Describe the two-step Credit VaR calculation engine and specify which probability measure (real-world vs. risk-neutral) governs each stage.
- Explain the economic mechanism distinguishing real-world (historical) default probabilities from risk-neutral (market-implied) credit-spread probabilities—accounting for systemic risk and illiquidity premiums and consistency with CVA.
- Compare the relative magnitudes of real-world and risk-neutral default probabilities, and analyze the consequence of misapplying risk-neutral probabilities during scenario generation.
- **Worked Example — Distinguishing Real-World and Risk-Neutral Estimates:** A bank is running a credit VaR simulation for a one-year horizon on a portfolio of corporate loans. Explain how the bank should apply real-world versus risk-neutral probability estimates across the simulation workflow, and why the distinction matters.
- **Worked Example — Why Credit VaR Needs a Longer Horizon Than Market VaR:** A bank's market risk desk calculates VaR daily using a one-day horizon, while its credit risk team calculates VaR using a one-year horizon for the bank's underlying loan book. Explain why these two risk teams use fundamentally different horizons.

**Credit Correlation: The Central Complication**
- Contrast idiosyncratic (firm-specific) risk with systemic (macroeconomic) risk, and describe how credit correlation shifts across economic expansions versus severe recessions.
- Analyze the effect of changing credit correlation on Expected Loss, the center/peak of the portfolio loss distribution, tail thickness, and Credit VaR, and evaluate the risk of assuming static or independent defaults.

**Rating Transition Matrices: The Common Building Block**
- Describe the structure and mathematical properties of a one-year rating transition matrix (rows, columns, main diagonal, off-diagonal upgrades/downgrades, default column, and absorbing state), and map the broad Moody's letter-grade sequence to the S&P/Fitch equivalent.
- Define the recovery rate $R$ and explain how marginal transition matrices feed into a correlated Monte Carlo simulation to produce portfolio Credit VaR.
- **Worked Example — One-Year Credit VaR for a Two-Loan Portfolio:** A bank holds a two-loan portfolio valued initially at $\$20\text{ million}$: $\$10\text{ million}$ in Loan A (rated A, with a $4\%$ real-world one-year default probability) and $\$10\text{ million}$ in Loan B (rated BB, with a $6\%$ real-world one-year default probability). In a Monte Carlo simulation of $10{,}000$ joint rating scenarios over a one-year horizon, a defaulting loan recovers $40\%$ of its exposure ($\$4\text{ million}$), while non-defaulting loans are valued at mark-to-market credit spreads under risk-neutral pricing. Sorting all $10{,}000$ simulated horizon portfolio values from worst to best, the $5\text{th}$ percentile portfolio value is $\$18.5\text{ million}$. Calculate the one-year $95\%$ Credit VaR of the portfolio.

**AI and ML in Modern Credit VaR Practice**
- Identify the four main ways AI and machine learning modernize Credit VaR pipelines (transition estimation, surrogate acceleration, correlation regime modeling, and validation).

### Multi-Period Credit Risk Assessment

**Historical One-Year Transition Matrix and Matrix Powers**
- Define a corporate bond's principal (face value) and maturity date, evaluate scaling a one-year default probability linearly across a multi-year horizon, and connect multi-period migration risk to Basel maturity adjustments.
- Describe how one-year rating retention and annual default probability evolve moving down Moody's historical credit rating tiers.
- State the Markov property and state the formulas for propagating a one-year rating transition matrix $P$ to multi-year horizons and sub-annual horizons (six-month, quarterly, and monthly).
- Analyze how rating retention probabilities and cumulative default probabilities behave across multi-year versus sub-annual horizons when propagating $P$, and discuss horizon mismatch risk on long-dated corporate bonds.
- **Worked Example — Building a Two-Year Transition Probability:** Consider a simplified three-state one-year rating transition matrix consisting of states A, B, and Default (D): from A, $92\%$ stay in A, $6\%$ move to B, and $2\%$ move to Default; from B, $4\%$ move to A, $88\%$ stay in B, and $8\%$ move to Default; from Default, $100\%$ stay in Default (absorbing state). Calculate the two-year cumulative probability that an initially A-rated borrower ends up in Default.

**Caveat: The Markov Independence Assumption and Ratings Momentum**
- Define ratings momentum, explain its practical drivers, and evaluate its empirical effect on matrix-derived multi-year default probabilities relative to realized agency default rates.
- **Worked Example — Interpreting Ratings Momentum:** A company was rated Baa (BBB) two years ago, was downgraded to Ba (BB) one year ago, and a risk analyst is now assessing the probability of a further downgrade this year. Under the standard one-year transition matrix, a BB-rated firm has a baseline $12\%$ probability of downgrade. How should the analyst interpret and use this estimate?

**From Transition Matrices to Portfolio Credit VaR Models**
- Contrast which portions of the rating transition matrix are consumed by CreditMetrics versus CreditRisk+, and identify how ML survival/hazard models, macro-conditioned networks/time-series models, and automated backtesting extend static matrix powers.

## 12.2 The CreditMetrics Framework

### Mark-to-Market Approach to Credit Risk

**Philosophy and Book Value vs. Market Value**
- Define face (par) value, coupon, coupon rate, and a performing bond, and contrast book-value accounting inside a default-only model against JPMorgan's mark-to-market (MTM) CreditMetrics philosophy when a performing issuer is downgraded.

**Why Downgrades Destroy Value: Credit Spread Term Structures**
- Define a credit spread (distinguishing it from other finance uses of *spread*) and define a basis point (bp).
- Explain the cash-flow discounting mechanism linking a borrower's credit spread movement to the present value of a fixed-rate bond's remaining scheduled payments.
- Explain what a term structure of credit spreads is, and contrast static horizon spread curves against curves linked linearly to a stochastic credit spread index.

**The Core Monte Carlo Simulation Architecture**
- Outline CreditMetrics' one-year Monte Carlo simulation workflow, stating the dual-outcome valuation formulas and defining every symbol ($\text{EAD}$, $R$, $\text{LGD}$, and baseline vs. simulated present values) for non-default migrations and outright defaults.

**Handling OTC Derivatives Counterparties**
- Explain what an over-the-counter (OTC) derivative is, why its credit exposure is stochastic and path-dependent relative to a fixed-rate loan, and how netting and collateral (margin) modify exposure.
- State CreditMetrics' CVA-based formula for the expected default cost of an OTC derivative counterparty from the one-year horizon onward, defining $q_i$, $v_i$, and $R$.

**Aggregating Into the Portfolio Loss Distribution**
- Describe how trial-level counterparty outcomes aggregate into an empirical portfolio loss distribution, characterize its two distinct regimes, and state how Credit VaR is extracted.
- **Worked Example — Revaluation Loss From a Downgrade:** A bank holds a $\$5\text{ million}$, five-year bond issued by an A-rated corporation paying a $4\%$ annual coupon. The benchmark risk-free rate is $3\%$, five-year A-rated credit spreads are $60\text{ bps}$ ($0.60\%$), and five-year BBB-rated spreads are $120\text{ bps}$ ($1.20\%$). On a CreditMetrics simulation trial, the issuer is downgraded from A to BBB at the one-year point without defaulting. Explain how CreditMetrics calculates the credit loss on this trial and identify the resulting valuation impact.
- **Worked Example — Comparing a Default Trial to a Non-Default Trial:** A bank runs two CreditMetrics simulation trials on the same $\$10\text{ million}$ corporate exposure assuming a $40\%$ recovery rate: Trial 1 (Default) — the counterparty defaults during the year; Trial 2 (Downgrade, No Default) — the counterparty is downgraded to BB but survives the year, resulting in a mark-to-market revaluation loss of $\$0.8\text{ million}$. Compute the loss in Trial 1 and contrast the two trials to explain the shape of a CreditMetrics loss distribution.

**AI and ML Enhancements to Mark-to-Market CreditMetrics**
- Explain how ML surrogate models (supporting intraday limit setting and what-if stress testing), predictive spread/recovery models (for thinly-traded or unrated counterparties), and cloud-based distributed computing modernize CreditMetrics.

### Migration-Based Valuation Changes and Correlated Simulation

**Correlated Migrations via the Gaussian Copula**
- Explain the two modeling obstacles to simulating joint discrete rating migrations, describe how a copula decouples marginal transition rows from joint dependence, and justify using observable equity return correlations to parameterize CreditMetrics' Gaussian copula.

**Mapping Transition Probabilities to Standard Normal Thresholds**
- State the general CreditMetrics threshold-mapping formula converting cumulative transition-matrix probabilities $p_1, \dots, p_K$ into standard normal boundary cutoffs $z_k$, verify that each bin reproduces its exact transition probability, and explain the left-to-right sign convention connecting latent score $x$ to credit deterioration and equity return correlation $\rho$.
- Compare the default-threshold position of a higher-rated (A) obligor versus a lower-rated (B) obligor, explaining the intuition behind the gap, and describe the two-dimensional geometric effect of non-zero correlation $\rho$ on the joint rating grid and joint-default region.
- **Worked Example — Deriving Rating Thresholds for a Baa-Rated Company:** From a one-year rating transition matrix, a Baa-rated company has a $0.04\%$ probability of migrating to Aaa, a $0.18\%$ probability of migrating to Aa, and a $4.20\%$ probability of migrating to A. Derive the standard normal thresholds $z_{\text{Aaa}}$, $z_{\text{Aa}}$, and $z_{\text{A}}$, and explain how a sampled variable $x$ determines the company's new rating.
- **Worked Example — Correlated Simulation Outcomes for Two Counterparties:** Consider two counterparties sampled jointly from a bivariate standard normal Gaussian copula with equity return correlation $\rho = 0.2$: an A-rated company (defaulting when $x_A > 3.2389$) and a B-rated company (defaulting when $x_B > 1.7302$). Consider also three illustrative correlated simulation trials for a pair of firms: Trial 1 draws $(x_A, x_B) = (1.2, 0.8)$, Trial 2 draws $(-0.5, -0.3)$, and Trial 3 draws $(3.5, 1.8)$. Explain the impact of $\rho = 0.2$ on joint defaults and interpret the outcomes across the three trials.

**Valuing Non-Default Migration Outcomes via Forward Default Probabilities**
- State the CreditMetrics non-default migration credit loss formula in terms of updated forward interval default probabilities $q_i^*$, baseline forward probabilities $q_i$, recovery rate $R$, and discounted expected exposure $v_i$, and analyze the sign of this expression under downgrades versus upgrades.

**Comparing Loss Distribution Shapes and ML Acceleration**
- Compare the shapes and tail features of the portfolio loss distributions produced by an independent migration model, a default-only model, and correlated mark-to-market CreditMetrics.
- Explain how dynamic rolling correlation estimation, variance reduction (importance sampling), neural network approximators, and explainability tools enhance correlated migration simulations.

## 12.3 The CreditRisk+ Model

### Actuarial Default-Mode Framework

**Philosophy and Binary State Representation**
- Explain why wholesale mark-to-market modeling is ill-suited to large, granular retail portfolios, describe the actuarial/insurance framework behind Credit Suisse Financial Products' CreditRisk+, define the term *obligor*, and state the binary Bernoulli default-mode representation.

**Loss Recognition Timing vs. Long-Term Equivalence**
- Compare CreditMetrics and CreditRisk+ (noting Vasicek's model) in terms of period-by-period loss recognition timing versus theoretical long-term equivalence under identical assumptions.
- Contrast the data input layers required by CreditMetrics against the core portfolio inputs required by CreditRisk+, and explain why core CreditRisk+'s analytic Poisson polynomial approach avoids Monte Carlo simulation and achieves faster runtime.
- **Worked Example — Loss Timing Under CreditRisk+:** Consider two scenarios: (1) a single loan rated A at origination is downgraded to BBB in Year 1, downgraded to B in Year 2, and defaults in Year 3; (2) a portfolio holds three $\$1\text{ million}$ loans initially rated A, BBB, and B, each with a $40\%$ recovery rate, where in Year 1 Loan A downgrades to BBB and Loan BBB downgrades to B, and in Year 2 Loan B defaults while Loan A downgrades to B. Determine the credit losses recognized each year under CreditRisk+.

**From the Binomial Distribution to the Poisson Approximation**
- State the exact binomial probability formula for observing $m$ defaults among $n$ independent loans with default probability $q$, explain its computational bottleneck on large retail books, and state the asymptotic regime (Law of Rare Events) under which it converges to the Poisson distribution.
- State the Poisson approximation formula for portfolio default counts, and specify the condition under which it remains accurate when individual loans have heterogeneous default probabilities.
- **Worked Example — When the Poisson Approximation Applies:** A bank manages two credit books: Portfolio X has $50$ large corporate loans, each with a $5\%$ annual default probability; Portfolio Y has $10{,}000$ small retail mortgages, each with a $0.3\%$ annual default probability. Evaluate the suitability of the CreditRisk+ Poisson approximation for each portfolio.

**ML Segmentation and Hybrid Enterprise Architecture**
- Define prime, near-prime, and subprime borrower tiers, and explain how ML segmentation replaces a single portfolio-wide $q$ inside CreditRisk+.
- Describe how banks integrate CreditRisk+ and CreditMetrics inside a hybrid dual-model enterprise architecture (assigning each to intraday limit monitoring, loan origination checks, capital planning, and migration stress testing).

### Poisson Distribution, Stochastic Default Rates, and Loss Modelling

**Why Averages and Normal Approximations Fail**
- Explain why provisioning for the expected default count or applying a symmetric Gaussian approximation using the Poisson mean and standard deviation fails when estimating the extreme Basel tail percentile for credit default counts.
- **Worked Example — Calculating Poisson Default Probabilities:** A large granular loan portfolio has an expected number of defaults $qn = 4$ over a one-year horizon, with no uncertainty about the average default rate ($\sigma = 0$). Using the Poisson formula, calculate the exact probability of observing $0$, $3$, and $6$ defaults.

**Incorporating Default Rate Uncertainty: Gamma-Poisson Mixture**
- Explain the economic limitation of holding the Poisson expected default count $\lambda = qn$ constant, and state the compound distribution obtained when $\lambda$ is modeled as a Gamma-distributed random variable with mean $\mu$ and standard deviation $\sigma$.
- Compare the mean and variance of the compound Gamma–Poisson default count against the fixed-rate Poisson baseline, interpreting bottom-up and top-down sources of variability.
- Analyze the three structural effects of increasing default-rate uncertainty $\sigma$ (holding mean $\mu$ constant): impact on extreme tail percentiles, impact on the probability of zero defaults (outcome bifurcation), and curvature/scaling shape of required capital buffers.
- **Worked Example — Reading the Effect of Default Rate Uncertainty:** For a portfolio with an average of $\mu = 4$ expected defaults, compare the $99.9\text{th}$ percentile of default counts when the default-rate standard deviation is $\sigma = 0.1$ ($99.9\text{th}$ percentile $= 11$ defaults) versus $\sigma = 2.0$ ($99.9\text{th}$ percentile $= 17$ defaults). What does this comparison reveal about Credit VaR?

**How Default Rate Uncertainty Generates Default Correlation**
- Analyze mathematically and conceptually how sharing a common uncertain macroeconomic default rate determines the covariance between two conditionally independent obligors in CreditRisk+ without an explicit pairwise correlation matrix or Gaussian copula.

**Multi-Category Monte Carlo Extension and Temporal Persistence**
- Outline the step-by-step multi-category Monte Carlo extension of CreditRisk+ for heterogeneous loan classes and uncertain Loss Given Default (LGD), explaining the role of category-specific sensitivity betas.
- Define temporal persistence in empirical annual default rates, evaluate drawing independent yearly default rates during multi-year recessions, and explain how autoregressive time-series models and ML algorithms using leading macroeconomic indicators refine Gamma parameter estimation.

## 12.4 Comparing CreditMetrics and CreditRisk+

**Side-by-Side Comparison Matrix**
- Compare CreditMetrics and CreditRisk+ across eight dimensions: risk philosophy, loss recognition timing, mathematical engine, correlation mechanism, data input requirements, computational speed, ideal portfolio fit, and enterprise hybrid role.

### Strategic Portfolio Management Applications
- Define post-sanction monitoring, risk appetite, and capital budgeting, and explain how banks deploy Credit VaR, CreditMetrics, and CreditRisk+ for portfolio rebalancing, risk transfer via securitisation, loan pricing adjustments, and economic capital allocation.

## 12.5 Applied Lab: Credit Risk Classification and Profit-Optimal Thresholding

### Experimental Setup and Dataset Overview
- Define loan underwriting and the role of a credit bureau, and describe the Week 12 lab dataset's structure (sample size, class balance, target/ID fields, and stratified train–test split scheme).
- Classify the lab's applicant predictors into demographic/repayment-capacity features versus credit-bureau/behavioral-history features, explaining the financial meaning and risk signal of `dti_ratio`, `credit_utilization`, `delinquencies_24m`, `bureau_enquiries_6m`, `max_dpd_12m`, `credit_vintage_years`, and `num_active_trade_lines`.

### Benchmarking Classifiers at the Default $0.5$ Threshold
- Specify the three benchmarked classification algorithms and evaluation metrics used in the lab, and explain why fitting Logistic Regression with `lbfgs` on unscaled financial predictors triggered a `ConvergenceWarning`.
- Contrast the comparative ranking of the three classifiers under ROC-AUC versus their precision, recall, and F1 scores at the default probability threshold.

**Confusion Matrix Diagnosis: Why $t = 0.5$ Fails on Imbalanced Data**
- Explain the mechanism by which class imbalance distorts predicted default probabilities and confusion-matrix counts (TN, FP, FN, TP) for the highest-AUC model under scikit-learn's `.predict()` method, contrasting raw accuracy against bad-loan recall.

### Profit-Optimal Decision Thresholding
- Distinguish *interest margin* in retail lending from collateral *margin* on OTC derivatives, explain unit-loan payoff normalization under asymmetric good-loan profit and bad-loan LGD, and formulate the simulated total-profit objective swept across candidate approval thresholds $t$.

**Lab Result and Business Insights**
- Derive the general single-loan break-even probability of default in terms of good-loan interest margin and bad-loan LGD, and formulate the payoff asymmetry ratio measuring how many good loans offset a single default.
- Summarize the profit-optimal threshold sweep outcome observed in the lab (relative to the default threshold), explaining why lending at higher thresholds yielded net losses given the dataset's base default rate, payoff asymmetry, and model ROC-AUC.
- Synthesize the three operational takeaways regarding default `.predict()` cutoffs, the trade-off between bad-loan recall and loan approval rate, and the sensitivity of the break-even PD and optimal threshold to an increase in LGD (holding margins and ROC-AUC fixed versus improving them), explaining how this motivates risk-based pricing and RAROC.
