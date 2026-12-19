# 5.1 Approaches to Credit Risk Modelling

*Core References: John C. Hull, Chapters 19 & 21; Padmalatha Suresh & Justin Paul, Chapter 9*

Week 4 decomposed single-loan loss into $\text{PD}$, $\text{EAD}$, and $\text{LGD}$, derived correlated portfolio tail risk (Vasicek $\text{WCDR}$ and concentration charges), and tested $\text{PD}$ model stability under drift. What remains is how dynamic, forward-looking $\text{PD}$s and credit transfers are modeled in practice when quarterly accounting ratios lag reality. This week develops market-based corporate modeling philosophies (Section 5.1), multi-year credit rating migrations (Section 5.2), Merton option-theoretic default and Credit Default Swaps (Section 5.3), and empirical retail origination and behavioural scoring with profit-optimal cut-offs (Section 5.4).

Credit modeling spans three families: **accounting/empirical scoring models** (estimating $\text{PD}$ statistically from historical financial ratios and repayment records, revisited in Section 5.4), **structural models**, and **reduced-form models**. Because audited financial statements arrive quarterly or annually, structural and reduced-form frameworks extract forward-looking signals continuously from traded financial markets.

## Structural vs. Reduced-Form Models

Corporations raise large-scale debt via **corporate bonds**—tradable IOUs specifying **face (par) value** (principal repaid at maturity), **maturity** (due date), and periodic interest payments (**coupons**). A bond's market **price** and **yield** (annualized return if held to maturity) move inversely: a one-year $\$100$ zero-coupon bond bought at $\$95$ yields $(\$100 - \$95)/\$95 \approx 5.3\%$, whereas the same bond repriced to $\$80$ yields $(\$100 - \$80)/\$80 = 25\%$ to compensate for higher perceived default risk.

Structural and reduced-form models both estimate $PD$, but differ in whether default is modeled from internal balance-sheet solvency or treated as an exogenous statistical arrival.

### Structural Models: Asking *Why* a Firm Defaults

> [!abstract] Definition: Structural Credit Risk Model
> A **structural model** treats default as an **endogenous** economic event governed by the firm's balance sheet: default occurs when the market value of the firm's assets ($V$) falls below its debt obligations ($D$). Rooted in corporate finance and option pricing, it explains both *why* and *when* default is triggered.

Under the balance-sheet identity:

$$
\text{Assets} = \text{Liabilities (Debt)} + \text{Equity}
$$

**assets** represent total economic value, **debt** represents fixed creditor claims, and **equity** represents the owners' residual cushion. Unlike historical **book value** recorded on quarterly statements, structural models use the continuous **market value** of assets ($V$). Because creditors rank ahead of shareholders and corporate **limited liability** shields shareholders' personal wealth from corporate shortfalls (e.g., if assets drop to $V =$ ₹$75$ crore against $D =$ ₹$100$ crore of debt, shareholders cannot be forced to inject ₹$25$ crore personally), shareholders rationally surrender the firm when $V < D$ and capture all upside above $D$. Equity therefore mirrors a **call option** (the right, without obligation, to buy an asset at a preset **strike price**) on the firm's assets with strike $D$, formalized in Section 5.3.

Flagship frameworks—the **Merton model** and **Moody's KMV model**—summarize solvency via **Distance to Default**, measuring how many standard deviations asset value sits above the debt barrier. Structural models provide causal intuition linking equity markets, **leverage** (debt relative to assets), regulatory capital, and stress testing, but face a key estimation constraint: total asset market value $V_0$ and asset volatility $\sigma$ are unobservable and must be inverted from equity data under simplified capital-structure assumptions, making outputs sensitive to $\sigma$ and imperfect at matching exact market credit spreads.

### Reduced-Form Models: Asking *When* a Firm Defaults

> [!abstract] Definition: Reduced-Form (Intensity) Model
> A **reduced-form model** does not model the balance-sheet cause of default. Instead, it treats default as an **exogenous**, unpredictable random arrival event governed by a **hazard rate** (or **default intensity**) $\lambda$, calibrated directly to observed market prices such as corporate bond spreads or CDS spreads.

Prominent frameworks—the **Jarrow–Turnbull model** and **Duffie–Singleton model**—bypass unobservable asset values and fit $\lambda$ directly to market spreads, achieving high precision for pricing and **hedging** (offsetting risk) on trading desks. Under a constant hazard rate $\lambda > 0$, time to default $\tau \sim \text{Exponential}(\lambda)$ with expected waiting time $1/\lambda$ years and instantaneous conditional default probability $\lambda\,dt$ over $[t, t + dt]$ given survival to $t$.

> [!theorem] Constant Hazard Rate Survival and Default Probability
> Under a constant annual hazard rate $\lambda > 0$, survival probability $S(t) = \mathbb{P}(\tau > t)$ and cumulative default probability $PD(t) = \mathbb{P}(\tau \le t)$ over horizon $t \ge 0$ years are:
> $$
> S(t) = e^{-\lambda t}, \qquad PD(t) = 1 - S(t) = 1 - e^{-\lambda t}
> $$

For small $\lambda t$, $1 - e^{-\lambda t} \approx \lambda t$, so $\lambda$ and $1$-year $PD$ are numerically close; as $t$ increases, $PD(t)$ grows concavely toward $1$ because the surviving cohort shrinks exponentially along $S(t)$.

> [!warning] Misconceptions: Accuracy and Non-Linear Accumulation
> 1. **Structural models are not automatically more accurate at pricing:** Unobservable $(V_0, \sigma)$ and simplified debt structures typically make structural models less accurate at fitting live spreads than reduced-form models.
> 2. **Cumulative $PD$ does not scale linearly as $\lambda \cdot t$:** A borrower can default only once and must survive earlier periods to remain at risk, so $PD(t)$ increases non-linearly at a decreasing rate.

> [!example] Example: Multi-Horizon Default Probabilities under a Constant Hazard Rate
> Assume a corporate borrower has a constant annual hazard rate $\lambda = 0.02$ per year (a $2\%$ annualized default intensity). Calculate the borrower's survival probability and cumulative probability of default over:
> 1. A $1$-year horizon ($t = 1$).
> 2. A $5$-year horizon ($t = 5$).

**Solution:**
1. At $t = 1$ ($\lambda t = 0.02$):
   $$
   \begin{aligned}
   S(1) &= e^{-0.02 \times 1} = e^{-0.02} \approx 0.9802 \\
   PD(1) &= 1 - 0.9802 = 0.0198 \approx 1.98\%
   \end{aligned}
   $$
2. At $t = 5$ ($\lambda t = 0.10$):
   $$
   \begin{aligned}
   S(5) &= e^{-0.02 \times 5} = e^{-0.10} \approx 0.9048 \\
   PD(5) &= 1 - 0.9048 = 0.0952 \approx 9.52\%
   \end{aligned}
   $$
Notice $PD(5) = 9.52\% < 5 \times 2\% = 10\%$ due to progressive cohort attrition. $\blacksquare$

### Comparing and Combining Both Approaches

Institutions pair both paradigms: structural models for economic causality and balance-sheet stress analysis, reduced-form models for market-consistent derivative pricing (incorporating recovery rate $R = 1 - LGD$ and structural inputs $V_0, \sigma, D, T, r$ developed in Section 5.3):

| Dimension | Structural Models | Reduced-Form Models |
| :--- | :--- | :--- |
| **Core Question** | *Why* does a firm default? | *When* will a firm default? |
| **Default Mechanism** | Endogenous economic event: asset value $V$ falls below debt $D$ | Exogenous statistical arrival event driven by hazard rate $\lambda$ |
| **Primary Inputs** | Asset value $V_0$, asset volatility $\sigma$ (inferred from equity), debt $D$, maturity $T$, risk-free rate $r$ | Observed market prices: corporate bond spreads, CDS spreads, recovery rate $R$ |
| **Flagship Frameworks** | Merton model, Moody's KMV model | Jarrow–Turnbull model, Duffie–Singleton model |
| **Key Strengths** | Grounded in economic causality; links equity markets to solvency | Easy to calibrate to live market data; fits observed credit spreads tightly |
| **Key Limitations** | Unobservable asset value/volatility; simplified capital structure; sensitive to $\sigma$ | Does not explain the fundamental balance-sheet cause of default |
| **Primary Applications** | Long-term risk management, regulatory capital, stress testing, corporate actions | Pricing, hedging, and trading credit derivatives (e.g., CDS) and corporate bonds |

## Market-Based Measures of Credit Risk

While retail bureau scores (e.g., **CIBIL**) refresh automatically every $15\text{–}30\text{ days}$, corporate ratings—such as **CRISIL's Corporate Credit Rating (CCR)** scale ($\text{AAA}, \text{AA}, \text{A}, \text{BBB}, \text{BB}, \text{B}, \text{C}, \text{D}$, refined with $+/-$ **notches** and outlooks)—rely on deliberate human committee reviews. Agencies monitor **material events** (CEO/CFO exits, regulatory raids, large debt issuances), yet formal rating transitions lag fast-moving crises. Because ratings define the boundary between **investment grade** ($\text{AAA}$ to $\text{BBB-}$) and **speculative / sub-investment grade** ($\text{BB}$ to $\text{C}$, with $\text{D}$ denoting default) and drive Basel risk weights (e.g., $20\%$ for $\text{AAA}$, $50\%$ for $\text{AA}$, $100\%$ for $\text{BBB}$, $150\%$ below $\text{BBB}$), waiting for formal downgrades exposes banks to severe timing gaps.

> [!abstract] Definition: Market-Based Credit Risk Measures
> **Market-based measures of credit risk** are continuous, forward-looking creditworthiness signals extracted from traded securities, aggregating market participants' real-time consensus as new information arrives.

### The Three Primary Market Signals

1. **Corporate Bond Spreads:** Yield difference over a matching-maturity sovereign **risk-free benchmark**:
   $$
   \text{Credit Spread} = \text{Corporate Bond Yield} - \text{Risk-Free Government Bond Yield}
   $$
   Quoted in **basis points (bps)** ($1\text{ bp} = 0.01\% = 0.0001$; $100\text{ bps} = 1\%$) to eliminate relative vs. additive percentage ambiguity. Widening spreads reflect falling bond prices and rising demanded compensation, though bond spreads are impure signals contaminated by bond-market illiquidity and sentiment. *(Overloaded term: **credit spread** is extra yield over a risk-free rate; **bid–ask spread** is a dealer's buy–sell gap; **CDS spread** is an annual protection fee.)*
2. **Credit Default Swap (CDS) Spreads:** Annual protection fee rate (in bps/year of notional) on a **reference entity** (Section 5.3). Because CDS require no upfront bond funding and avoid coupon/inventory quirks, they provide a purer credit-risk signal.
3. **Equity Market Signals:** Because shareholders sit at the bottom of the **seniority** ladder as **residual claimants** who absorb initial losses—and stocks trade with higher liquidity than corporate bonds—falling share prices paired with surging realized or **implied volatility** (extracted from traded option prices) often lead bond spreads and agency downgrades.

### Extracting Implied Default Probabilities from Spreads

Under a risk-neutral undiscounted break-even approximation on a $\$1$ face-value bond, extra annual yield ($\text{Spread}$) balances expected annual default loss $\text{Implied } PD \times (1 - R)$, yielding the credit-triangle approximation (matching $\lambda$ via $1 - e^{-\lambda} \approx \lambda$ for small $\lambda$).

> [!theorem] Implied Default Probability from Credit Spreads
> Given an observed annual credit spread (as a decimal, $100\text{ bps} = 0.01$) and expected recovery rate $R$, the approximate market-implied annual default probability (and hazard rate $\lambda$) is:
> $$
> \text{Implied } PD \approx \frac{\text{Spread}}{1 - R}
> $$

Holding recovery fixed, higher spread raises $\text{Implied } PD$; holding spread fixed, higher assumed $R$ shrinks $LGD = 1 - R$ in the denominator, *increasing* $\text{Implied } PD$. For **senior unsecured** corporate bonds (priority ahead of subordinated claims, without specific physical collateral), recovery is conventionally benchmarked around $R = 40\%$.

> [!example] Example: Computing Market-Implied PD from a Corporate Bond Spread
> A senior corporate bond trades at a credit spread of $200\text{ basis points}$ ($0.02$) over the risk-free benchmark. Assuming a standard recovery rate of $R = 40\%$ ($0.40$), estimate the bond's annual market-implied probability of default.

**Solution:**
With $LGD = 1 - 0.40 = 0.60$ and $\text{Spread} = 0.02$:
$$
\text{Implied } PD \approx \frac{0.02}{0.60} = 0.0333 \approx 3.33\% \text{ per year}
$$
The bond market implies roughly a $3.33\%$ annual default probability. $\blacksquare$

> [!example] Example: Market vs. Agency Divergence — The Kaveri Steels Case
> Kaveri Steels carries a reaffirmed $\text{BBB-}$ (Stable) credit rating from CRISIL. Historical agency data places the $1$-year default rate for $\text{BBB}$-rated borrowers at $0.17\%$ (and $0.43\%$ in CRISIL's transition study). However, over the past quarter, Kaveri Steels' bond spread doubled from $150\text{ bps}$ to $300\text{ bps}$ ($0.03$) over the risk-free rate, and its share price fell by $35\%$. Assuming senior unsecured lenders expect a $40\%$ recovery rate ($R = 0.40$):
> 1. Compute the implied annual hazard rate $\lambda$.
> 2. Estimate the market-implied $1$-year and $5$-year cumulative default probabilities.
> 3. Compare the market-implied $1$-year $PD$ against the agency's historical $\text{BBB}$ default rate.

**Solution:**
1. **Implied Hazard Rate:** With $\text{Spread} = 0.03$ and $LGD = 1 - 0.40 = 0.60$:
   $$
   \lambda \approx \frac{0.03}{0.60} = 0.05 \quad (5\% \text{ per year})
   $$
2. **Multi-Horizon Cumulative $PD$:** Applying $PD(t) = 1 - e^{-\lambda t}$:
   $$
   \begin{aligned}
   PD(1) &= 1 - e^{-0.05 \times 1} \approx 1 - 0.9512 = 0.0488 \approx 4.88\% \\
   PD(5) &= 1 - e^{-0.05 \times 5} = 1 - e^{-0.25} \approx 1 - 0.7788 = 0.2212 \approx 22.1\%
   \end{aligned}
   $$
3. **Comparison with Agency Rates:** Market-implied $1$-year $PD$ ($4.88\%$) is $4.88/0.17 \approx \mathbf{28.7\times}$ the $0.17\%$ historical benchmark and $4.88/0.43 \approx \mathbf{11.35\times}$ CRISIL's $0.43\%$ empirical $\text{BBB}$ rate, signaling acute perceived credit deterioration despite the unchanged $\text{BBB-}$ Stable rating. $\blacksquare$

### Why Market-Implied PDs Systematically Exceed Historical PDs

> [!note] Risk-Neutral vs. Physical Default Probabilities
> Market-implied default probabilities ($\mathbb{Q}$, **risk-neutral**) systematically exceed historical default frequencies ($\mathbb{P}$, **physical**) because $\text{Spread}/(1 - R)$ attributes the entire spread to expected default loss, whereas investors also demand compensation for:
> - **Risk aversion and systematic risk:** Defaults cluster in recessions when investor wealth and income decline.
> - **Liquidity risk:** Corporate bonds trade thinly relative to sovereign bonds, requiring an exit-cost premium.
> - **Volatility and downside sentiment:** Fear of sudden price jumps widens demanded spreads beyond actuarial loss.

### Multi-Signal Triangulation and Practical Limitations

Because market prices mix credit fundamentals with liquidity noise, analysts triangulate across asset classes:
- **Converging Distress:** Simultaneous corporate bond spread widening (e.g., $+70\text{ bps}$), rising CDS spreads, falling stock prices ($-12\%$), and spiking equity volatility indicate genuine credit stress—triggering **watchlist** escalation, fundamental balance-sheet review, and exposure reduction or hedging.
- **Diverging Signals:** Isolated bond spread widening while CDS spreads and equities remain stable typically reflects technical illiquidity (e.g., forced mutual-fund redemptions).

A structural boundary remains: market-based signals exist only for issuers with **publicly traded securities**, motivating empirical scoring (Section 5.4) for private firms and retail borrowers.

> [!summary] Key Takeaways — Approaches & Market-Based Measures
> - Structural models treat default as endogenous ($V < D$); reduced-form models treat default as an exogenous arrival driven by $\lambda$, with $S(t) = e^{-\lambda t}$ and non-linear $PD(t) = 1 - e^{-\lambda t}$.
> - Bond spreads, CDS spreads, and equity signals provide real-time warnings ahead of lagging agency ratings.
> - $\text{Implied } PD \approx \text{Spread}/(1 - R)$ yields a risk-neutral $PD$ that systematically exceeds physical $PD$ (due to systematic risk aversion, liquidity, and volatility premia) and requires cross-market triangulation.

---

# 5.2 Credit Migration Models

Constant-hazard survival ($S(t) = e^{-\lambda t}$) treats credit as binary—performing or defaulted—with fixed $\lambda$. Over multi-year loans (e.g., a $3$-year $\text{A}$-rated loan with $2\%$ annual $PD$), borrowers do not merely default from $\text{A}$ at a constant rate: they upgrade (e.g., to $\text{AA}$) or downgrade (e.g., to $\text{B}$, multiplying default odds), and downgrades inflict immediate capital and valuation losses prior to any default. **Credit migration models** track all intermediate state transitions systematically.

## Rating Transition Matrices

> [!abstract] Definition: Credit Migration and Rating Transition Matrix
> **Credit migration** is the movement of a borrower's credit quality across rating grades over time. A **rating transition matrix** $P$ is a square matrix whose $(i, j)$-th entry $p_{ij}$ is the conditional probability that a borrower starting a period (typically one year) in rating $i$ (row) ends the period in rating $j$ (column).

Empirical transition matrices are constructed from historical **cohorts** (fixed borrower groups tracked from a common start date) by normalizing observed transition counts by starting row totals (e.g., $500$ $\text{A}$-rated loans splitting into $450$ $\text{A}$, $40$ $\text{B}$, and $10$ $\text{D}$ gives row $[0.90, 0.08, 0.02]$).

### Anatomy and Structural Properties of a Transition Matrix

Ordering rows and columns from highest quality ($\text{AAA}$) down to Default ($\text{D}$), empirical matrices exhibit four structural properties:

1. **Row-Stochastic Property:** $\sum_j p_{ij} = 1$ for every starting rating $i$ (columns do not sum to $1$).
2. **Diagonal Dominance (Rating Stability):** Diagonal entries $p_{ii}$ are largest in each row (e.g., CRISIL $\text{AA}$ retains $\sim 96.5\%$, upgrades $2.28\%$ to $\text{AAA}$, defaults $0.02\%$; $\text{AAA}$ downgrades $0.97\%$ to $\text{AA}$). Stability weakens sharply below **investment grade ($\text{BBB}$)**.
3. **Off-Diagonal Entries and Downside Asymmetry:** Entries above/left of the diagonal are **upgrades**; entries below/right are **downgrades**; the rightmost column gives one-year default probabilities ($p_{i,D}$). Empirically, downgrades occur more frequently and span more notches than upgrades (**downside asymmetry**).
4. **Default as an Absorbing State:** The bottom row is $[0, 0, \dots, 0, 1]$ ($p_{DD} = 1$, $p_{Dj} = 0$ for $j \neq D$). Although some defaulted firms later **restructure** in bankruptcy court, treating $\text{D}$ as absorbing reflects failure of the original contract and ensures cumulative default probabilities are non-decreasing.

### Extending to Multi-Year Horizons via Matrix Multiplication

Summing over all mutually exclusive intermediate states $k$ between Year $0$ ($i$) and Year $2$ ($j$) gives $p_{ij}^{(2)} = \sum_k p_{ik} p_{kj} = (P^2)_{ij}$ (the Chapman–Kolmogorov equation), avoiding explicit enumeration of e.g. $8^5 = 32{,}768$ paths across $5$ years on $8$ grades.

> [!theorem] Multi-Year Transition Probabilities (Homogeneous Markov Chain)
> Under a homogeneous Markov chain, the $n$-year rating transition matrix $P^{(n)}$ for long-dated exposures (e.g., $5$-year bonds or $30$-year **mortgages**) is the $n$-th matrix power of the one-year matrix $P$:
> $$
> P^{(2)} = P \times P = P^2, \qquad P^{(n)} = \underbrace{P \times P \times \dots \times P}_{n \text{ times}} = P^n
> $$

With $\text{D}$ absorbing, the rightmost column of $P^n$ gives exact $n$-year cumulative default probabilities (direct plus multi-step downgrade paths).

> [!warning] Homogeneous Markov Chain Assumptions and Real-World Breakdowns
> Computing $P^{(n)} = P^n$ assumes:
> 1. **Stationarity (Time-Homogeneity):** $P$ is invariant across economic regimes, whereas empirical downgrade/default rates fall in booms and spike in recessions.
> 2. **Memorylessness (Markov Property):** Next-period transitions depend solely on the current rating, ignoring **rating momentum** (serial correlation in downgrades, where recently downgraded firms face elevated further downgrade/default risk relative to stable peers in the same grade).

> [!example] Example: Two-Year Cumulative Default Probability via a Transition Matrix
> Consider a simplified credit system with three states: Rating $\text{A}$, Rating $\text{B}$, and Default ($\text{D}$). The historical one-year transition matrix $P$ is:
>
> | From \ To | $\text{A}$ | $\text{B}$ | $\text{D}$ |
> | :--- | :---: | :---: | :---: |
> | **$\text{A}$** | $0.90$ | $0.08$ | $0.02$ |
> | **$\text{B}$** | $0.05$ | $0.85$ | $0.10$ |
> | **$\text{D}$** | $0.00$ | $0.00$ | $1.00$ |
>
> Calculate the two-year cumulative probability that a borrower currently rated $\text{A}$ ends up in Default ($\text{D}$), i.e., $P^2(\text{A} \to \text{D})$.

**Solution:**
Taking the dot product of Row $\text{A}$ ($[0.90, 0.08, 0.02]$) with Column $\text{D}$ ($[0.02, 0.10, 1.00]^\top$) sums the three mutually exclusive two-year default pathways:
1. **$\text{A} \to \text{A} \to \text{D}$:** $0.90 \times 0.02 = 0.018$.
2. **$\text{A} \to \text{B} \to \text{D}$:** $0.08 \times 0.10 = 0.008$.
3. **$\text{A} \to \text{D} \to \text{D}$:** $0.02 \times 1.00 = 0.020$.

$$
P^2(\text{A} \to \text{D}) = 0.018 + 0.008 + 0.020 = 0.046 = 4.6\%
$$
The indirect downgrade path $\text{A} \to \text{B} \to \text{D}$ adds $0.8\%$ above the $3.8\%$ constant-$2\%$ rate ($0.020 + 0.98 \times 0.02 \approx 0.0396$, or $0.020 + 0.018 = 0.038$ under $0.90$ retention). $\blacksquare$

> [!example] Example: One-Year Portfolio Distribution Projection
> Using the same one-year transition matrix $P$ from the previous example, suppose a commercial bank currently holds $1{,}000$ borrowers rated $\text{A}$, $500$ borrowers rated $\text{B}$ ($1{,}500$ performing borrowers in total), and $100$ borrowers already in Default ($\text{D}$). Project the number of borrowers in each state after one year and compute the aggregate one-year default rate of the performing portfolio.

**Solution:**
Multiplying the starting row vector $\mathbf{v}_0 = [1{,}000, \, 500, \, 100]$ by row-stochastic $P$ ($\mathbf{v}_1 = \mathbf{v}_0 P$):
- **From $\text{A}$ ($1{,}000$):** $900 \to \text{A}$, $80 \to \text{B}$, $20 \to \text{D}$.
- **From $\text{B}$ ($500$):** $25 \to \text{A}$, $425 \to \text{B}$, $50 \to \text{D}$.
- **From $\text{D}$ ($100$):** $100 \to \text{D}$.

Summing by destination column:
$$
\text{Ending } \text{A} = 925, \qquad \text{Ending } \text{B} = 505, \qquad \text{Ending } \text{D} = 170
$$
Total borrowers remain conserved ($925 + 505 + 170 = 1{,}600$). Excluding the $100$ already-defaulted accounts, $20 + 50 = 70$ out of $1{,}500$ **performing borrowers** newly default:
$$
\text{One-Year Performing Default Rate} = \frac{70}{1{,}500} \approx 0.0467 \approx 4.7\%
$$
This projection feeds Basel capital planning and IFRS 9 lifetime expected credit loss reserves. $\blacksquare$

## Migration Probabilities and Portfolio Implications

### Why Portfolio Migration Matters Immediately

Widespread downgrades impair a bank financially *before* any missed payment through three channels:
1. **Regulatory Capital (Basel RWAs):** Downgrades shift exposures into steeper risk-weight buckets (e.g., $100\% \to 150\%$ below $\text{BBB}$), immediately increasing $\text{RWA}$ and capital charges.
2. **Accounting Provisions (IFRS 9 / ECL):** Under **IFRS 9**'s **Expected Credit Loss (ECL)** standard, material credit deterioration shifts loans to probability-weighted **lifetime expected loss** reserves, reducing current P&L profit immediately.
3. **Commercial Loan Pricing:** Multi-year loan spreads must price future downgrade probability, capital consumption, and bond mark-to-market price drops.

### Quantifying Portfolio Expected Loss

> [!theorem] Portfolio Expected Loss
> Across rating buckets $i = 1, \dots, m$, Portfolio Expected Loss is strictly additive by linearity of expectation (independent of correlation):
> $$
> EL_{\text{portfolio}} = \sum_{i} EAD_i \times PD_i \times LGD_i
> $$

> [!example] Example: Portfolio Expected Loss and the Cost of Credit Migration
> A loan portfolio is divided into three rating buckets—$\text{A}$, $\text{B}$, and $\text{C}$—each with an assumed Loss Given Default of $LGD = 45\%$ ($0.45$):
>
> | Bucket | Exposure ($EAD$) | One-Year $PD$ | $LGD$ |
> | :--- | :---: | :---: | :---: |
> | **$\text{A}$** | $500$ | $1\%$ | $45\%$ |
> | **$\text{B}$** | $300$ | $3\%$ | $45\%$ |
> | **$\text{C}$** | $200$ | $8\%$ | $45\%$ |
>
> 1. Compute the baseline Portfolio Expected Loss (in currency units).
> 2. Calculate the new Portfolio Expected Loss if $50$ units of exposure downgrade from Bucket $\text{A}$ to Bucket $\text{B}$.
> 3. What would Bucket $\text{A}$'s expected loss contribution become if the *entire* $500$ units of Bucket $\text{A}$ migrated to Bucket $\text{B}$'s $PD$?

**Solution:**
1. **Baseline Portfolio Expected Loss:**
   $$
   \begin{aligned}
   EL_A &= 500 \times 0.01 \times 0.45 = 2.25 \\
   EL_B &= 300 \times 0.03 \times 0.45 = 4.05 \\
   EL_C &= 200 \times 0.08 \times 0.45 = 7.20 \\
   EL_{\text{portfolio}} &= 2.25 + 4.05 + 7.20 = 13.50
   \end{aligned}
   $$
2. **$50$ Units Migrating from $\text{A}$ to $\text{B}$ ($EAD'_A = 450$, $EAD'_B = 350$):**
   $$
   \begin{aligned}
   EL'_A &= 450 \times 0.01 \times 0.45 = 2.025 \\
   EL'_B &= 350 \times 0.03 \times 0.45 = 4.725 \\
   EL'_C &= 7.200 \\
   EL'_{\text{portfolio}} &= 2.025 + 4.725 + 7.200 = 13.95
   \end{aligned}
   $$
   Expected loss rises by $\Delta EAD \times \Delta PD \times LGD = 50 \times (0.03 - 0.01) \times 0.45 = +0.45$ units immediately.
3. **Full Bucket $\text{A}$ Downgrade to $PD = 3\%$:**
   $$
   EL''_A = 500 \times 0.03 \times 0.45 = 6.75
   $$
   raising portfolio expected loss by $+4.50$ units ($+33.3\%$) to $18.00$. $\blacksquare$

### Expected Rating Drift Over Multiple Periods

Repeatedly applying a transition matrix with absorbing default and empirical downside asymmetry induces **expected rating drift**: progressive erosion of portfolio credit quality over time. Starting from $[500, 300, 200, 0]$ across $(\text{A}, \text{B}, \text{C}, \text{D})$ where Bucket $\text{A}$ retains $80\%$ and receives $15\%$ upgrades from $\text{B}$ (zero from $\text{C}, \text{D}$), Year $1$ yields $0.80(500) + 0.15(300) = 445$ in $\text{A}$, $280$ in $\text{B}$, $175$ in $\text{C}$, and $60$ in $\text{D}$; Year $2$ yields $0.80(445) + 0.15(280) = 398$ in $\text{A}$, $275.5$ in $\text{B}$, $174$ in $\text{C}$, and $112.5$ in $\text{D}$. *(Note: Year $1$ and Year $2$ buckets in this source projection sum to $960$ rather than $1{,}000$, reflecting a $40$-unit Year-$1$ runoff/exit while strictly conserving $960$ from Year $1$ to Year $2$.)* Multi-year compounding causes cumulative defaults to escalate well beyond single-period extrapolations.

### Concentration Risk, Correlated Migration, and Stress Testing

Standard matrix projections assume independent transitions, whereas macro shocks trigger **correlated migration**—synchronized downgrades magnified by sector, geographic, or grade **concentration risk**. **Diversification** across imperfectly correlated sectors/regions mitigates joint migration waves. To quantify recessionary tail risk, banks construct **stressed transition matrices** $P_{\text{stress}}$ (elevating downgrade and default probabilities while paring upgrade/retention probabilities to preserve row-stochasticity), run **periodic recalibration** on updated data, and embed migration models into a **four-step dynamic risk decision loop**: (1) **Assess** current rating mix and baseline $EL$; (2) **Forecast** multi-period rating drift; (3) **Stress-test** via $P_{\text{stress}}$; and (4) **Act** proactively via spread repricing, provisions, and capital buffers.

> [!summary] Key Takeaways — Credit Migration Models
> - Rating transition matrices are row-stochastic ($\sum_j p_{ij} = 1$), diagonally dominant (weakening below $\text{BBB}$), downside-asymmetric, and terminate in an absorbing default state ($p_{DD} = 1$).
> - Multi-year transitions ($P^n$) automate path sums under homogeneous Markov assumptions (stationarity and memorylessness, challenged by macro cycles and rating momentum).
> - Portfolio $EL = \sum_i EAD_i \times PD_i \times LGD_i$ increases immediately on downgrades prior to default, driving Basel $\text{RWA}$, IFRS 9 provisions, and loan pricing; stressed matrices and periodic recalibration guard against correlated migration.

---

# 5.3 Option Pricing and Credit Derivatives

Agency transition matrices lag fast corporate deterioration (Section 5.2). This section develops the two market-driven engines of modern credit risk: **Robert Merton's (1974) structural option-pricing model** (building on Black–Scholes, 1973) to infer continuous $PD$ from live equity markets, and **Credit Default Swaps ($\text{CDS}$)** to price and transfer default risk synthetically without selling underlying assets.

## The Merton Structural Model: Firm Value as an Option

### Equity as a Call Option and Debt as a Short Put

A **derivative** is a contract whose payoff depends on an underlying asset price $S$. A **European option** grants a right exercisable *only* at expiration $T$ at a preset **strike price** $K$, purchased for an upfront **premium**. *(Overloaded terms: in equities, **long** means owning the asset; in options, **long** means the option buyer holding a right without obligation, and **short** means the option writer/seller bearing the counterparty obligation.)* Terminal payoffs at $T$ are:
- **Long European Call (right to buy at $K$):** $\max(S_T - K, \, 0)$.
- **Long European Put (right to sell at $K$):** $\max(K - S_T, \, 0)$.
- **Short European Put (obligation to buy at $K$ if exercised):** $-\max(K - S_T, \, 0)$.

Now model a firm financed solely by **equity** and a single **zero-coupon debt** issue (no interim coupons) of face value $D$ due at maturity $T$, with terminal asset value $V_T$:
- **Equity ($E_T$):** If $V_T > D$, shareholders pay $D$ and retain $V_T - D$; if $V_T \le D$, limited liability caps shareholder payout at $0$:
  $$
  E_T = \max(V_T - D, \, 0)
  $$
- **Risky Debt ($B_T$):** Bondholders receive $\min(V_T, D) = D - \max(D - V_T, \, 0)$—equivalent to holding a risk-free zero-coupon bond of face value $D$ plus a **short European put option** on firm assets at strike $D$.

Verification for $D = K = \$80$ demonstrates put–call balance-sheet identity $E_T + B_T = V_T$:

| Terminal Asset Value ($V_T$) | Outcome | Equity $E_T = \max(V_T - 80, \, 0)$ *(Long Call)* | Risk-Free Debt ($D = 80$) | Short Put $-\max(80 - V_T, \, 0)$ | Risky Debt $B_T = \min(V_T, \, 80)$ *(Risk-Free + Short Put)* | Check: $E_T + B_T$ |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| $\$50$ | Default ($V_T \le D$) | $\$0$ | $\$80$ | $-\$30$ | $\$50$ | $\$50$ |
| $\$80$ | At Barrier ($V_T = D$) | $\$0$ | $\$80$ | $\$0$ | $\$80$ | $\$80$ |
| $\$100$ | Solvent ($V_T > D$) | $\$20$ | $\$80$ | $\$0$ | $\$80$ | $\$100$ |
| $\$120$ | Solvent ($V_T > D$) | $\$40$ | $\$80$ | $\$0$ | $\$80$ | $\$120$ |

> [!abstract] Definition: Merton Option-Theoretic View of the Firm
> In the **Merton model**:
> - **Equity holders** hold a **long European call option** on firm assets $V$ with strike $D$ and maturity $T$.
> - **Debt holders** hold risk-free debt of face value $D$ plus a **short European put option** on firm assets with strike $D$, receiving $\min(V_T, D) = D - \max(D - V_T, 0)$.

Economically, the **credit spread** demanded by risky bondholders is the fair market price (premium) of the short put option they grant to limited-liability shareholders.

### Model Inputs, Distance to Default, and Implied PD

The model takes five inputs: current asset market value $V_0$, annualized asset volatility $\sigma$, debt face value $D$, time to maturity $T$ (years), and continuously compounded risk-free rate $r$ (discounting $\$1$ at $T$ to present value $\$e^{-rT}$). Under Black–Scholes risk-neutral dynamics, $V_T$ is **log-normal** (ensuring $V_T > 0$ under multiplicative returns):

$$
\ln V_T \sim \mathcal{N}\!\left(\ln V_0 + \left(r - \frac{1}{2}\sigma^2\right)T, \; \sigma^2 T\right)
$$

where $-\frac{1}{2}\sigma^2$ is the Itô volatility drag converting arithmetic expected return into compounded median log return. Standardizing $\mathbb{P}(V_T \le D) = \mathbb{P}(\ln V_T \le \ln D)$ yields $d_1$, $d_2$, and $PD$.

> [!theorem] Merton Model Formulas for Distance to Default and Probability of Default
> Given asset value $V_0$, debt face value $D$, asset volatility $\sigma$, risk-free rate $r$, and horizon $T$:
> $$
> d_1 = \frac{\ln(V_0 / D) + \left(r + \frac{1}{2}\sigma^2\right)T}{\sigma\sqrt{T}}
> $$
> $$
> d_2 = d_1 - \sigma\sqrt{T} = \frac{\ln(V_0 / D) + \left(r - \frac{1}{2}\sigma^2\right)T}{\sigma\sqrt{T}}
> $$
> $$
> PD = N(-d_2) = 1 - N(d_2)
> $$
> where $N(\cdot)$ is the standard normal cumulative distribution function.

Here $\ln(V_0 / D)$ is the log solvency cushion, $(r \pm \frac{1}{2}\sigma^2)T$ is horizon drift ($N(d_1)$ gives the call option's hedge *delta*), $\sigma\sqrt{T}$ is cumulative horizon uncertainty, and **$d_2$ is the Distance to Default ($DD$)**—measuring how many standard deviations expected terminal log asset value sits above $\ln D$. Using $r$ rather than real-world asset drift $\mu$ makes $N(-d_2)$ a **risk-neutral $PD$**. Because $V_0$ and $\sigma$ are unobservable, commercial implementations like **Moody's KMV** invert the two Black–Scholes equations relating observable equity value $E_0$ and equity volatility $\sigma_E$ to solve simultaneously for $(V_0, \sigma)$.

> [!example] Example: Computing Distance to Default and PD in the Merton Model
> A firm has current asset value $V_0 = 100$ (e.g., $\$100\text{ million}$), debt face value $D = 80$ ($\$80\text{ million}$) maturing in $T = 1\text{ year}$, annual asset volatility $\sigma = 25\%$ ($0.25$), and a risk-free interest rate of $r = 5\%$ ($0.05$). Calculate $d_1$, the Distance to Default $d_2$, and the one-year implied probability of default $PD$.

**Solution:**
1. $\ln(V_0 / D) = \ln(100/80) = \ln(1.25) \approx 0.2231$.
2. $\left(r + \frac{1}{2}\sigma^2\right)T = (0.05 + 0.5 \times 0.25^2)(1) = 0.08125$.
3. $d_1 = \dfrac{0.2231 + 0.08125}{0.25\sqrt{1}} = \dfrac{0.30435}{0.25} \approx 1.2174$.
4. $d_2 = d_1 - \sigma\sqrt{T} = 1.2174 - 0.25 = 0.9674$.
5. Using a standard two-decimal $z$-table ($N(0.97) \approx 0.8340$; exact numerical value $N(0.9674) \approx 0.8333$, giving $16.67\%$):
   $$
   PD = N(-d_2) = 1 - 0.8340 = 0.1660 \approx 16.6\%
   $$
Despite a $25\%$ raw asset cushion over debt, $\sigma = 25\%$ leaves $DD < 1$ standard deviation, yielding a $16.6\%$ implied default probability. $\blacksquare$

### Sensitivity and Stress Testing in the Merton Model

> [!example] Example: Stress Testing Volatility and Leverage in the Merton Framework
> Starting from the baseline firm in the previous example ($V_0 = 100$, $D = 80$, $\sigma = 25\%$, $r = 5\%$, $T = 1$, where $d_2 \approx 0.9674$ and $PD \approx 16.6\%$):
> 1. **Volatility Shock:** Suppose competitive pressures double annual asset volatility from $\sigma = 25\%$ to $\sigma = 50\%$, holding all other parameters constant. Recompute $d_2$ and $PD$.
> 2. **Leverage Shock:** Returning to $\sigma = 25\%$, suppose the firm increases its debt from $D = 80$ to $D = 90$ (for example, to fund a share buyback), holding $V_0 = 100$ constant. Recompute $d_2$ and $PD$.

**Solution:**
1. **Volatility Shock ($\sigma = 0.50$):** With $\frac{1}{2}\sigma^2 = 0.1250$:
   $$
   \begin{aligned}
   d_1 &= \frac{\ln(100/80) + (0.05 + 0.1250)(1)}{0.50} = \frac{0.2231 + 0.1750}{0.50} = 0.7962 \\
   d_2 &= 0.7962 - 0.50 = 0.2962 \\
   PD &= N(-0.2962) \approx 38.4\%
   \end{aligned}
   $$
   Doubling $\sigma$ lowers the $d_2$ numerator via $-\frac{1}{2}\sigma^2$ while doubling the denominator, more than doubling $PD$ (highlighting why high-risk projects enrich shareholders' call option while harming bondholders' short put).
2. **Leverage Shock ($D = 90$, debt-funded share buyback leaving $V_0 = 100$ unchanged):**
   $$
   \begin{aligned}
   \ln(100/90) &\approx 0.1054 \\
   d_1 &= \frac{0.1054 + 0.08125}{0.25} = \frac{0.18665}{0.25} = 0.7466 \\
   d_2 &= 0.7466 - 0.25 = 0.4966 \\
   PD &= N(-0.4966) \approx 31.0\%
   \end{aligned}
   $$
   Halving the equity cushion ($20 \to 10$) halves $DD$ and nearly doubles $PD$. Likewise, in the **Kaveri Steels** sensitivity grid ($V_0 = 100$ vs. $90$, $\sigma = 25\%$ vs. $35\%$, baseline $DD = 1.5$ and $PD = N(-1.5) \approx 6.7\%$), falling $V_0$ and rising $\sigma$ compound non-linearly to compress $DD$ and spike $PD$. $\blacksquare$

### Strengths and Limitations of the Merton Approach

Merton's framework delivers causal balance-sheet intuition and real-time equity-driven risk tracking, but relies on simplifying assumptions: a single zero-coupon debt maturity $T$ (ignoring multi-maturity debt ladders, periodic coupons, and pre-maturity covenant/coupon default triggers) and unobservable $(V_0, \sigma)$.

## Basics of Credit Derivatives: Credit Default Swaps (CDS)

> [!abstract] Definition: Credit Derivative and Credit Default Swap (CDS)
> A **credit derivative** is a financial contract whose value depends on an underlying borrower's credit risk, isolating and transferring credit risk without selling the underlying asset.
>
> A **Credit Default Swap (CDS)** is a **bilateral** (over-the-counter) **synthetic** (cash-settled/derivative) contract between a **protection buyer** and a **protection seller** providing default protection on a specified **reference entity** (corporate or sovereign issuer/debt).

The **reference entity** is not a party to the CDS, need not consent, and receives no funding from it.

### Contract Mechanics, Cash Flows, and Credit Events

No principal changes hands on Day $1$; the **notional amount** serves strictly to scale fees and payouts:
- **No Credit Event:** The protection buyer pays a periodic fee (typically quarterly or semi-annually) equal to the annualized **CDS spread** $\times$ notional until maturity, when the contract expires.
- **Credit Event:** Ongoing premium payments halt immediately, the protection seller pays a single **contingent payout**, and the CDS terminates:
  $$
  \text{CDS Payout} = (1 - R) \times \text{Notional}
  $$
  where $R$ is the post-default recovery rate ($1 - R = LGD$).

Standardized **International Swaps and Derivatives Association (ISDA)** definitions recognize three primary **credit events**: (1) **Bankruptcy** (legal insolvency filing), (2) **Failure to Pay** (missed coupon/principal uncured past any contractual **grace period**), and (3) **Restructuring** (distressed principal **haircut**, rate cut, or maturity extension).

### Pricing the Approximate CDS Spread

Exact CDS pricing discounts future cash flows by the time value of money and weights each periodic fee by survival probability $S(t)$. Neglecting discounting and survival curvature, fair break-even equates the buyer's annual premium $s$ per unit notional to the seller's expected annual payout $(1 - R)\lambda$.

> [!theorem] Approximate CDS Spread Formula
> Neglecting discounting, the fair annual CDS spread $s$ (as a decimal) is approximately:
> $$
> s \approx (1 - R) \times \lambda
> $$

> [!example] Example: Pricing a CDS Spread and Computing Contract Cash Flows
> A portfolio manager wants to hedge a $\$10\text{ million}$ corporate bond exposure using a Credit Default Swap with quarterly premium payments. Suppose the reference entity has an annual hazard rate $\lambda = 3\%$ ($0.03$) and an expected recovery rate $R = 40\%$ ($0.40$).
> 1. Calculate the approximate annual CDS spread (in decimal form and basis points).
> 2. Calculate the annual and quarterly premium payments made by the protection buyer.
> 3. Calculate the protection seller's contingent payout if a credit event occurs.

**Solution:**
1. With $LGD = 1 - 0.40 = 0.60$:
   $$
   s \approx 0.60 \times 0.03 = 0.018 = 1.80\% = 180\text{ bps per year}
   $$
2. On $\$10\text{ million}$ notional:
   $$
   \text{Annual Premium} = 0.018 \times \$10{,}000{,}000 = \$180{,}000, \qquad \text{Quarterly Premium} = \frac{\$180{,}000}{4} = \$45{,}000
   $$
3. Upon a credit event at $R = 40\%$:
   $$
   \text{CDS Payout} = (1 - 0.40) \times \$10{,}000{,}000 = \$6{,}000{,}000
   $$
   offsetting the $\$6\text{ million}$ bond principal loss. Comparing $180\text{ bps}$ against a **market-maker** quote of $220\text{ bps}$ immediately flags that protection is $40\text{ bps}$ expensive relative to the model estimate. $\blacksquare$

### CDS–Bond Basis, Speculation, and Systemic Risks

Because corporate bond spreads and CDS spreads price the same issuer's default risk, they should align closely; technical frictions (bond illiquidity, funding costs, hedging demand) create small discrepancies termed the **CDS–bond basis**, which **arbitrageurs** trade to push spreads back toward parity.

> [!warning] Why a CDS Is Not Traditional Insurance
> 1. **No Insurable Interest Required:** Buyers need not hold the reference debt; buying protection unhedged creates a **naked CDS** used for pure credit speculation.
> 2. **Absence of Insurance Reserve Regulations:** Bilateral CDS sellers historically lacked mandatory **statutory reserves**, enabling high leverage and acute **counterparty risk** (risk that the protection seller defaults during correlated stress).

CDS serve three market functions: **hedging** debt without disturbing client relationships, **speculating** via naked CDS (e.g., buying $\$10\text{M}$ protection at $100\text{ bps}$ and **unwinding** by selling matching protection when spreads widen to $300\text{ bps}$, locking in $+200\text{ bps} = \$200{,}000$/year), and real-time distress monitoring. During the **2008 Global Financial Crisis**, **American International Group (AIG)** sold massive volumes of CDS on **mortgage-backed securities** (pooled home-mortgage bonds) without adequate statutory reserves; synchronized nationwide housing defaults triggered overwhelming collateral/payout calls, demonstrating systemic counterparty risk.

> [!summary] Key Takeaways — Merton Model & Credit Default Swaps
> - Merton models equity as a long European call (strike $D$) and risky debt as risk-free debt plus a short European put, giving Distance to Default $d_2$ and $PD = N(-d_2)$; higher $\sigma$, higher $D$, or lower $V_0$ compresses $d_2$ and elevates $PD$.
> - CDS decouple credit risk from asset ownership under ISDA credit events (bankruptcy, failure to pay, restructuring), with approximate spread $s \approx (1 - R)\lambda$ and payout $(1 - R)\times\text{Notional}$.
> - CDS track bond spreads (CDS–bond basis), enable hedging, naked speculation, and live monitoring, and carry bilateral counterparty risk (illustrated by AIG in 2008).

---

# 5.4 Applied Credit Analytics Lab: Origination Scoring, Behavioural Lift, and Profit-Optimal Cut-Offs

*Based on the Week 5 Experiential Learning Lab (`Hands-On Credit Analytics I and II`)*

Because retail borrowers lack traded equity, bonds, or CDS, banks estimate consumer default risk empirically across the three-stage retail loan lifecycle: **origination** (underwriting/screening before lending), **disbursal** (releasing funds), and **servicing** (collecting monthly payments and tracking delinquency).

## Dataset and Workflow Overview

The lab mirrors **German-Credit** and **Lending-Club** records across two linked extracts covering $6{,}000$ retail applicants:

- **Origination Extract (`loan_applicant_origination_data.csv`):** $6{,}000$ rows captured at application with a $24.2\%$ **bad rate** (`default_flag`), $8$ numeric features (`age`, `employment_years`, `num_dependents`, `previous_defaults_count`, `monthly_income_inr`, `loan_amount_inr`, `loan_term_months`, `installment_to_income_ratio`), and $4$ categorical features (`checking_account_status`, `savings_account_status`, `housing_status`, `loan_purpose`).
- **Servicing Repayment Trail (`loan_servicing_repayment_trail.csv`):** $72{,}000$ monthly rows ($12 \text{ months} \times 6{,}000$ accounts) tracking `days_past_due` (**DPD**): $\text{DPD} = 0$ is current, $\text{DPD} > 0$ signals **delinquency**, and $\text{DPD} \ge 90$ defines retail default.

## Part I: Application-Level Default Classification

### Leakage-Free Preprocessing and Model Comparison

Data is split via a **stratified $70/30$ train–test split** ($4{,}200$ train / $1{,}800$ test, preserving the $24.2\%$ bad rate). Inside a `scikit-learn` `Pipeline`, a `ColumnTransformer` applies `StandardScaler` to numeric features and `OneHotEncoder(handle_unknown="ignore")` to categoricals, fitted strictly on the training fold to prevent **preprocessing leakage**. Benchmarking test **ROC-AUC** (probability a random defaulter ranks riskier than a random non-defaulter):

| Model Family | Configuration Summary | Test ROC-AUC |
| :--- | :--- | :---: |
| **Logistic Regression** | Interpretable linear baseline (`max_iter=1000`) | **$0.6470$** |
| **Random Forest** | Bagged trees (`n_estimators=400`, `max_depth=8`) | $0.6286$ |
| **XGBoost (Baseline)** | Gradient boosted trees (`n_estimators=300`, `max_depth=4`, `lr=0.05`) | $0.6186$ |
| **Neural Network (MLP)** | Two hidden layers `(64, 32)`, L2 $\alpha = 10^{-4}$ | $0.5486$ |

On $4{,}200$ noisy tabular origination rows with predominantly monotonic relationships, regularized **Logistic Regression** ($0.6470$) outperforms higher-capacity nonlinear models (especially MLP at $0.5486$).

### Hyperparameter Tuning and Permutation Feature Importance

Tuning XGBoost via `RandomizedSearchCV` ($6$ draws, $3$-fold CV, optimizing ROC-AUC over `n_estimators` $\in \{150, 300, 450\}$, `max_depth` $\in \{3, 4, 5, 6\}$, `learning_rate` $\in \{0.02, 0.05, 0.1\}$) selects `n_estimators=300, max_depth=4, learning_rate=0.02`, lifting test ROC-AUC from $0.6186$ to **$0.6330$**—still below Logistic Regression ($0.6470$).

**Permutation feature importance** ($8$ shuffles per feature) is evaluated on the *pre-encoded* input columns rather than expanded one-hot dummies so multi-category variables remain intact:
1. **Liquidity & Deposit Signals:** `checking_account_status` ($0.0514$) and `savings_account_status` ($0.0322$).
2. **Core Income & History Drivers:** `monthly_income_inr` ($0.0204$), `previous_defaults_count` ($0.0188$), `age` ($0.0108$), `loan_purpose` ($0.0071$), `num_dependents` ($0.0063$).
3. **Minimal Signals:** `loan_term_months` ($0.0028$), `loan_amount_inr` ($0.0004$), `employment_years` ($0.0004$), `housing_status` ($-0.00003$), `installment_to_income_ratio` ($-0.0015$; slight negatives reflect finite-sample shuffle noise).

## Part II: Behavioural Risk Modelling and Preventing Leakage

> [!warning] Circular Target Leakage in Behavioural Scorecards
> Computing `max(days_past_due)` over all $12$ months to define `max_dpd >= 90` while feeding that same `max_dpd` as a feature causes **circular target leakage**, producing near-$1.00$ offline AUC that fails completely in production where future payments are unknown.

### Observation Window vs. Performance Window Design

Behavioural scoring freezes an "as-of" date at the end of Month $6$, separating past predictors from future targets:
- **Observation Window (Months $1\text{–}6$):** `max_dpd_obs` (worst DPD in Months $1$–$6$), `months_delinquent_obs` (count of months with $\text{DPD} > 0$), and `last_dpd_obs` (Month $6$ DPD snapshot).
- **Performance Window (Months $7\text{–}12$):** Binary target `ever_90dpd_next6m` $= \mathbb{I}(\max(\text{DPD}_{7\text{–}12}) \ge 90)$, with a $13.1\%$ forward bad rate.

### Measuring the Predictive Lift of Behavioural Data

Holding XGBoost (`n_estimators=300, max_depth=4, learning_rate=0.05`), split, and target fixed:
- **Application features only:** Test ROC-AUC $= \mathbf{0.6777}$.
- **Application + $6$-month behavioural features:** Test ROC-AUC $= \mathbf{0.8566}$.
- **Behavioural Predictive Lift:** **$+\mathbf{0.1789}$ ROC-AUC**.

This $+18$-point AUC gain underpins conservative starter credit limits at origination followed by data-driven limit increases, renewals, and early collection interventions during servicing.

## Part III: From Model Ranking to Profit-Optimal Approval Thresholds

Because ROC-AUC is threshold-free, converting predicted default probabilities $p_{\text{bad}}$ into lending decisions requires balancing asymmetric payoffs: a small **net interest margin** (interest earned minus funding and operating costs—distinct from trading collateral margin) on performing loans versus large default loss severity ($LGD$) on defaults.

> [!example] Example: Expected-Profit Threshold Optimization
> Using the behavioural XGBoost model's predicted probabilities $p_{\text{bad}}$ on the test set (predicting `ever_90dpd_next6m`), suppose every approved good loan ($y = 0$) earns a net interest margin of $+6\%$ ($+0.06$ per unit of exposure), every approved bad loan ($y = 1$) suffers a default loss of $-55\%$ ($-0.55$ per unit of exposure), and rejected applications earn $0$.
> 1. Derive the theoretical break-even default probability $p^*$ for approving a marginal loan.
> 2. Describe how the lab sweeps approval thresholds $t$ (approving whenever $p_{\text{bad}} < t$) to find the empirical profit-maximizing operating point and state the lab's result.

**Solution:**
1. **Theoretical Break-Even Probability:** Setting expected approval profit to zero for marginal probability $p$:
   $$
   \begin{aligned}
   (1 - p)(0.06) + p(-0.55) &= 0 \\
   0.06 - 0.61p &= 0 \\
   p^* &= \frac{0.06}{0.61} \approx 0.0984 \quad (\approx 9.84\%)
   \end{aligned}
   $$
   (In general, for good-loan gain $G$ and bad-loan loss $L$, $p^* = G/(G + L)$.) One default erases the profit of $0.55/0.06 \approx 9.17$ performing loans.
2. **Empirical Profit Sweep:** Sweeping $30$ thresholds $t \in [0.02, 0.60]$ on the test set (approving $p_{\text{bad}} < t$, scoring $+0.06$ for $y=0$ and $-0.55$ for $y=1$) peaks at **$t^* = 0.08$**, yielding a **$64.8\%$ approval rate** and **$45.56$ units total profit** (deviating slightly from $0.0984$ due to the $0.02$ grid step, finite test noise, and raw probability miscalibration). $\blacksquare$

### Strategic and Governance Takeaways

1. **Profit-Optimal vs. Symmetric Cut-Offs:** Asymmetric payoffs push $t^* = 0.08$ far below symmetric $0.50$ thresholds. If default loss severity doubles ($-55\% \to -110\%$), break-even $p^*$ drops to $0.06/1.16 \approx 5.17\%$, contracting approvals.
2. **Model Governance Trade-Off:** Replacing transparent linear scorecards with complex ensembles incurs regulatory audit overhead and **adverse-action explainability** obligations (statutory requirement to provide specific rejection reasons).

> [!summary] Key Takeaways — Applied Credit Analytics Lab
> - Leakage-free `Pipeline` + `ColumnTransformer` preprocessing protects evaluation; Logistic Regression ($0.6470$ AUC) outperformed untuned trees and MLP ($0.5486$; tuned XGBoost $0.6330$), led by deposit liquidity signals.
> - Enforcing non-overlapping observation (Months $1$–$6$) and performance (Months $7$–$12$) windows prevents circular target leakage and yields $+0.1789$ ROC-AUC lift ($0.6777 \to 0.8566$).
> - Asymmetric payoffs ($+6\%$ vs. $-55\%$, $p^* \approx 9.84\%$) yield an empirical profit peak at $t^* = 0.08$ ($64.8\%$ approval, $45.56$ profit), requiring well-calibrated probabilities—developed directly in **Week 6 (*Credit Risk Modelling — Estimation of $PD$*)**.

---

# Skeleton Index

## 5.1 Approaches to Credit Risk Modelling

### Structural vs. Reduced-Form Models

**Bond Mechanics and Modelling Philosophies**
- Contrast the three credit risk modeling families: accounting/empirical scoring, structural, and reduced-form models.
- Define a corporate bond and its core features: face (par) value, maturity, coupon, and yield.
- Explain the inverse relationship between a bond's market price and its yield.

**Structural Models**
- Define a structural credit risk model, clarify **endogenous** default, and state its balance-sheet trigger.
- Distinguish book value from market value of assets within $\text{Assets} = \text{Liabilities} + \text{Equity}$.
- Explain how limited liability links shareholders' equity payoff to a call option with debt face value as strike.
- Name flagship structural frameworks and identify their primary solvency metric.
- Evaluate the strengths, limitations (unobservable inputs, capital-structure simplifications), and applications of structural models.

**Reduced-Form Models**
- Define a reduced-form (intensity) model and clarify **exogenous** default arrival.
- Name flagship reduced-form frameworks and explain their use on trading desks.
- State the survival probability $S(t)$ and cumulative default probability $PD(t)$ formulas under constant hazard rate $\lambda$, defining all symbols.
- Refute common misconceptions regarding relative pricing accuracy and linear scaling $\lambda \cdot t$.
- **Worked Example:** Assume a corporate borrower has a constant annual hazard rate $\lambda = 0.02$ per year ($2\%$ annualized default intensity). Calculate the borrower's survival probability and cumulative probability of default over: (1) a $1$-year horizon ($t = 1$), and (2) a $5$-year horizon ($t = 5$).

**Comparing and Combining Both Approaches**
- Compare structural vs. reduced-form models across core question, mechanism, inputs, flagship frameworks, strengths, limitations, and applications.

### Market-Based Measures of Credit Risk

**Ratings Lag vs. Market Signals**
- Contrast refresh mechanics and review processes of retail credit bureaus (CIBIL) vs. corporate credit agencies (CRISIL CCR scale).
- Define rating notches, outlooks, investment-grade vs. speculative-grade thresholds, and Basel risk-weight mapping.
- Define market-based credit risk measures and explain timing lags in agency ratings.
- Define risk-free benchmark, credit spread, and basis points ($\text{bps}$), and distinguish the overloaded meanings of *spread*.
- Explain how corporate bond spreads, CDS spreads, and equity market signals (seniority, residual claims, implied volatility) convey credit risk.

**Market-Implied Default Probability & Triangulation**
- State and derive the break-even approximation for market-implied $PD$ ($\lambda$) from credit spread and recovery rate $R$, analyzing sensitivity to numerator and denominator.
- Define *senior unsecured* corporate debt.
- **Worked Example:** A senior corporate bond trades at a credit spread of $200\text{ basis points}$ ($0.02$) over the risk-free benchmark. Assuming a standard recovery rate of $R = 40\%$ ($0.40$), estimate the bond's annual market-implied probability of default.
- **Worked Example:** Kaveri Steels carries a reaffirmed $\text{BBB-}$ (Stable) credit rating from CRISIL. Historical agency data places the $1$-year default rate for $\text{BBB}$-rated borrowers at $0.17\%$ (and $0.43\%$ in CRISIL's transition study). However, over the past quarter, Kaveri Steels' bond spread doubled from $150\text{ bps}$ to $300\text{ bps}$ ($0.03$) over the risk-free rate, and its share price fell by $35\%$. Assuming senior unsecured lenders expect a $40\%$ recovery rate ($R = 0.40$): (1) compute the implied annual hazard rate $\lambda$; (2) estimate the market-implied $1$-year and $5$-year cumulative default probabilities; and (3) compare the market-implied $1$-year $PD$ against the agency's historical $\text{BBB}$ default rate.
- Distinguish risk-neutral ($\mathbb{Q}$) vs. physical ($\mathbb{P}$) default probabilities and explain the non-default components embedded in spreads.
- Contrast converging multi-asset distress signals (watchlist escalation) vs. diverging isolated spread moves, and state the main applicability boundary of market-based measures.

## 5.2 Credit Migration Models

### Rating Transition Matrices

**Anatomy and Structural Properties**
- Explain why static binary default models misstate multi-year corporate loan risk.
- Define credit migration and a rating transition matrix $P$, and describe cohort-based construction.
- State and interpret the four structural properties of $P$ ordered from highest quality to default: row-stochasticity, diagonal dominance, off-diagonal asymmetry, and absorbing default (noting real-world restructuring).

**Multi-Year Horizons & Markov Assumptions**
- Derive two-year transition probabilities from $P$ and state the $n$-year homogeneous Markov transition formula.
- Explain how $P^n$ produces multi-year cumulative default probabilities.
- State the stationarity and memorylessness assumptions of homogeneous Markov chains and how business cycles and rating momentum violate them.
- **Worked Example:** Consider a simplified credit system with three states: Rating $\text{A}$, Rating $\text{B}$, and Default ($\text{D}$). The historical one-year transition matrix $P$ has Row $\text{A} = [0.90, \, 0.08, \, 0.02]$, Row $\text{B} = [0.05, \, 0.85, \, 0.10]$, and Row $\text{D} = [0.00, \, 0.00, \, 1.00]$. Calculate the two-year cumulative probability that a borrower currently rated $\text{A}$ ends up in Default ($\text{D}$), i.e., $P^2(\text{A} \to \text{D})$.
- Distinguish performing vs. defaulted borrowers and explain portfolio vector–matrix projection.
- **Worked Example:** Using the same one-year transition matrix $P$ from the previous example (Row $\text{A} = [0.90, \, 0.08, \, 0.02]$, Row $\text{B} = [0.05, \, 0.85, \, 0.10]$, Row $\text{D} = [0.00, \, 0.00, \, 1.00]$), suppose a commercial bank currently holds $1{,}000$ borrowers rated $\text{A}$, $500$ borrowers rated $\text{B}$ ($1{,}500$ performing borrowers in total), and $100$ borrowers already in Default ($\text{D}$). Project the number of borrowers in each state after one year and compute the aggregate one-year default rate of the performing portfolio.

### Migration Probabilities and Portfolio Implications

**Immediate Institutional Impact & Portfolio Expected Loss**
- Explain the immediate financial impacts of credit migration prior to default across Basel $\text{RWA}$, IFRS 9 / ECL provisions, and commercial loan pricing.
- State the Portfolio Expected Loss formula across rating buckets and contrast its correlation invariance with Unexpected Loss.
- **Worked Example:** A loan portfolio is divided into three rating buckets—$\text{A}$, $\text{B}$, and $\text{C}$—each with an assumed Loss Given Default of $LGD = 45\%$ ($0.45$): Bucket $\text{A}$ has $EAD = 500$ and one-year $PD = 1\%$; Bucket $\text{B}$ has $EAD = 300$ and one-year $PD = 3\%$; Bucket $\text{C}$ has $EAD = 200$ and one-year $PD = 8\%$. (1) Compute the baseline Portfolio Expected Loss (in currency units). (2) Calculate the new Portfolio Expected Loss if $50$ units of exposure downgrade from Bucket $\text{A}$ to Bucket $\text{B}$. (3) What would Bucket $\text{A}$'s expected loss contribution become if the entire $500$ units of Bucket $\text{A}$ migrated to Bucket $\text{B}$'s $PD$?

**Expected Rating Drift, Correlated Migration, and Stress Testing**
- Define multi-period expected rating drift and explain why single-period snapshots underestimate long-run loss build-up.
- Define correlated migration, relate it to concentration risk, and explain how diversification mitigates it.
- Describe stressed transition matrices, periodic recalibration, and the four-step dynamic portfolio risk decision loop.

## 5.3 Option Pricing and Credit Derivatives

### The Merton Structural Model: Firm Value as an Option

**Option Payoff Foundations & Balance-Sheet Mapping**
- Contrast Merton (1974) / Black–Scholes (1973) with backward-looking accounting ratios such as Altman's Z-score.
- Define a derivative, European option, strike price, expiration date, premium, and the overloaded meanings of *long* and *short*.
- State terminal payoff functions for a long call, long put, and short put.
- Derive terminal payoffs to equity ($E_T$) and zero-coupon debt ($B_T$) of a limited-liability firm, proving the call/short-put equivalence and balance-sheet identity.
- Explain economically how bondholders' short put generates a corporate credit spread.

**Model Inputs, Distance to Default, and Implied PD**
- List and define the five Merton inputs ($V_0, \sigma, D, T, r$).
- Explain why $V_T$ is modeled as log-normal and interpret the $-\frac{1}{2}\sigma^2$ drift adjustment.
- State Merton's $d_1$, Distance to Default $d_2$, and $PD$ formulas, interpreting every term.
- Identify whether raw Merton $PD$s are risk-neutral or physical, and explain how Moody's KMV infers unobservable $(V_0, \sigma)$ from $(E_0, \sigma_E)$.

**Calculations, Stress Testing, and Trade-Offs**
- **Worked Example:** A firm has current asset value $V_0 = 100$ (e.g., $\$100\text{ million}$), debt face value $D = 80$ ($\$80\text{ million}$) maturing in $T = 1\text{ year}$, annual asset volatility $\sigma = 25\%$ ($0.25$), and a risk-free interest rate of $r = 5\%$ ($0.05$). Calculate $d_1$, the Distance to Default $d_2$, and the one-year implied probability of default $PD$.
- Explain the balance-sheet impact of a debt-funded share buyback.
- **Worked Example:** Starting from the baseline firm ($V_0 = 100$, $D = 80$, $\sigma = 25\%$, $r = 5\%$, $T = 1$): (1) suppose competitive pressures double annual asset volatility from $\sigma = 25\%$ to $\sigma = 50\%$, holding all other parameters constant—recompute $d_2$ and $PD$; (2) returning to $\sigma = 25\%$, suppose the firm increases its debt from $D = 80$ to $D = 90$ (for example, to fund a share buyback), holding $V_0 = 100$ constant—recompute $d_2$ and $PD$.
- Analyze how shifts in $V_0$, $D$, and $\sigma$ affect $d_2$ and $PD$ (including shareholder–bondholder incentive conflicts).
- Evaluate the strengths and simplifying structural limitations of Merton's model.

### Basics of Credit Derivatives: Credit Default Swaps (CDS)

**Mechanics, Triggers, and Approximate Pricing**
- Explain the portfolio management dilemma motivating credit risk transfer without asset sales.
- Define a credit derivative and a CDS (*bilateral*, *synthetic*), and distinguish protection buyer, protection seller, and reference entity.
- Define notional amount, CDS spread, and contingent payout, and trace cash flows with and without a credit event.
- Identify ISDA and define its three primary credit events (including grace period and restructuring haircuts).
- Contrast exact discounted/survival-weighted CDS pricing with the undiscounted approximate spread formula $s \approx (1 - R)\lambda$.
- **Worked Example:** A portfolio manager wants to hedge a $\$10\text{ million}$ corporate bond exposure using a Credit Default Swap with quarterly premium payments. Suppose the reference entity has an annual hazard rate $\lambda = 3\%$ ($0.03$) and an expected recovery rate $R = 40\%$ ($0.40$). (1) Calculate the approximate annual CDS spread (in decimal form and basis points). (2) Calculate the annual and quarterly premium payments made by the protection buyer. (3) Calculate the protection seller's contingent payout if a credit event occurs.
- Explain how the approximate fair-spread formula benchmarks market-maker quotes.

**CDS–Bond Basis, Uses, and Systemic Risks**
- Define the CDS–bond basis and explain arbitrageur convergence pressure.
- Contrast a CDS with regulated insurance across insurable interest (naked CDS) and statutory reserves.
- Explain the three primary uses of CDS (hedging, speculating/unwinding, real-time monitoring).
- Explain bilateral counterparty risk, mortgage-backed securities, and AIG's 2008 systemic failure.

## 5.4 Applied Credit Analytics Lab: Origination Scoring, Behavioural Lift, and Profit-Optimal Cut-Offs

### Dataset and Workflow Overview

**Retail Lifecycle and Data Structure**
- Explain why retail lending requires empirical scoring and distinguish origination, disbursal, and servicing.
- Define *bad rate*, *installment-to-income ratio*, *days past due (DPD)*, and *delinquency*, and describe the origination and repayment-trail datasets.

### Part I: Application-Level Default Classification

**Pipeline Design, Benchmarking, and Interpretability**
- Justify stratified $70/30$ splitting and training-only `Pipeline` + `ColumnTransformer` (`StandardScaler` + `OneHotEncoder`) preprocessing.
- Interpret ROC-AUC in credit scoring and compare the benchmarked results of Logistic Regression, Random Forest, baseline XGBoost, and MLP.
- Summarize the `RandomizedSearchCV` XGBoost tuning outcome relative to the baseline and linear model.
- Justify evaluating permutation feature importance on pre-encoded columns and summarize the top vs. negligible predictors.

### Part II: Behavioural Risk Modelling and Preventing Leakage

**Temporal Split and Behavioural Lift**
- Define circular target leakage in longitudinal repayment data.
- Describe the non-overlapping observation window (Months $1$–$6$) vs. performance window (Months $7$–$12$) design, engineered behavioural features, and forward target.
- Quantify the controlled ROC-AUC lift of adding behavioural features and explain its operational impact on starter limits, limit increases, renewals, and early collections.

### Part III: From Model Ranking to Profit-Optimal Approval Thresholds

**Economic Cut-Off Optimization and Governance**
- Explain why ROC-AUC cannot select an approval cut-off, distinguish *net interest margin* from trading margin, and describe asymmetric lending payoffs.
- **Worked Example:** Using the behavioural XGBoost model's predicted probabilities $p_{\text{bad}}$ on the test set (predicting `ever_90dpd_next6m`), suppose every approved good loan ($y = 0$) earns a net interest margin of $+6\%$ ($+0.06$ per unit of exposure), every approved bad loan ($y = 1$) suffers a default loss of $-55\%$ ($-0.55$ per unit of exposure), and rejected applications earn $0$. (1) Derive the theoretical break-even default probability $p^*$ for approving a marginal loan. (2) Describe how the lab sweeps approval thresholds $t$ (approving whenever $p_{\text{bad}} < t$) to find the empirical profit-maximizing operating point and state the lab's result.
- Explain why the empirical profit-maximizing threshold differs slightly from theoretical $p^*$ (including probability calibration).
- Contrast profit-optimal vs. symmetric cut-offs and analyze how higher $LGD$ shifts $p^*$ and approval volume.
- Define adverse-action explainability and evaluate governance trade-offs between linear scorecards and black-box ensembles.
