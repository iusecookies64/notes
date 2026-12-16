# 13.1 Risk Pricing and RAROC

Week 12 quantified portfolio tail losses via Credit Value at Risk ($\text{Credit VaR}$), rating transition matrices, **CreditMetrics**, and **CreditRisk+**, converting borrower $PD$, $EAD$, $LGD$, and default correlation into an economic solvency buffer ($\text{Credit VaR}_\alpha - \text{EL}$). However, surviving downturns is only half of bank management: an institution must also price credit risk dynamically and allocate scarce equity to generate returns exceeding shareholders' cost of equity. This capstone week converts portfolio risk measures into a management decision framework—first connecting earnings, risk buffers, and loan interest rates via **Risk-Adjusted Return on Capital (RAROC)** (Section 13.1); next formulating the measurement, aggregation, and Euler-grounded allocation of **economic capital** across risk types and business units (Section 13.2); and finally integrating borrower **repricing acceptance** probabilities into loan-level RAROC optimization (Section 13.3).

## Concept of Risk-Adjusted Performance

### Why Raw Profit Is Not Enough

A bank funds its lending primarily through customer deposits (repayable on demand or at fixed maturity) and issued debt, supplemented by a relatively thin layer of **capital**—primarily **shareholders' equity** on the liabilities-and-equity side of the balance sheet. *(In banking, "capital" denotes this loss-absorbing financial cushion that absorbs defaults before depositors or creditors suffer losses, rather than physical assets or idle cash.)*

Evaluating lending divisions solely on raw accounting net profit ignores **capital intensity** (the quantity of loss-absorbing equity required per unit of profit). If a retail lending unit reports $\$10\text{ million}$ in net profit while consuming four times the risk capital of a corporate banking unit reporting $\$8\text{ million}$, rewarding headline dollar profit creates a principal–agent distortion: managers can inflate short-term earnings and bonuses by originating high-yield, tail-heavy exposures that leave the bank undercapitalized during recessions. Financial institutions resolve this distortion using **Risk-Adjusted Performance Measurement (RAPM)**.

> [!abstract] Definition: Risk-Adjusted Performance Measurement (RAPM)
> **Risk-adjusted performance measurement (RAPM)** evaluates the profitability of a business unit or transaction by normalizing expected net return against the risk capital employed. The standard RAPM metric in banking is **Risk-Adjusted Return on Capital (RAROC)**, which divides expected net profit by allocated economic capital.

### Economic Capital as the Internal Currency for Risk-Taking

Three distinct equity concepts coexist inside a bank:
- **Book (accounting) equity:** Historical ledger residual ($\text{Assets} - \text{Liabilities}$), backward-looking and insensitive to forward-looking tail risk.
- **Regulatory capital:** Statutory minimum equity floor mandated by supervisors (e.g., Basel Accords) using standardized rules to safeguard systemic stability.
- **Economic capital (risk capital):** The bank's internal statistical estimate of the equity buffer required to absorb **unexpected losses**—tail losses exceeding average expected defaults—over a one-year horizon at a high target confidence level (e.g., $99.9\%$ or $99.97\%$).

Economic capital functions as an **internal currency for risk-taking**: originating risky loans or holding volatile trading exposures requires committing matching economic capital from the institution's equity pool.

### The RAROC Formula and the RORAC Nuance

> [!abstract] Definition: Risk-Adjusted Return on Capital (RAROC)
> $$
> \text{RAROC} = \frac{\text{Revenues} - \text{Costs} - \text{Expected Losses}}{\text{Economic Capital}}
> $$
> where:
> - $\text{Revenues} - \text{Costs} - \text{Expected Losses}$ is **expected net profit**, computed by taking interest and fee income (net of funding cost), subtracting operating and administrative expenses (underwriting, IT, servicing, staff, premises), and deducting average anticipated credit or operational losses (consistently on a pre-tax or post-tax basis across all units).
> - $\text{Economic Capital}$ is the internal risk buffer allocated to absorb unexpected tail losses beyond expected loss.

Deducting **expected losses** in the numerator treats predictable routine defaults as an operating expense funded via **loan loss provisions** (accounting reserves replenished out of annual revenue). Dividing by **economic capital** standardizes profit per dollar of equity tied up—allowing direct capital-efficiency comparisons across disparate business lines (e.g., a $20\%$ RAROC indicates $\$0.20$ of expected net profit per $\$1.00$ of allocated risk capital).

> [!note] Terminology Subtlety: RAROC vs. RORAC
> Because the numerator is unadjusted expected net profit while the denominator ($\text{Economic Capital}$) carries the risk adjustment, this ratio would formally be termed **RORAC (Return on Risk-Adjusted Capital)**—whereas a literal RAROC would adjust the numerator cash flows for risk. By universal banking convention, however, the ratio above is termed **RAROC**.

To judge whether a realized or projected RAROC creates economic value, banks compare it against a **hurdle rate**—the minimum acceptable return on capital corresponding to shareholders' **cost of equity** (the expected return available in capital markets on investments of comparable risk). A unit with $\text{RAROC} > \text{hurdle rate}$ **creates shareholder value**; a unit with $\text{RAROC} < \text{hurdle rate}$ **destroys shareholder value** even if its raw accounting profit is positive.

> [!example] Example: Why Raw Profit Comparisons Mislead
> Business Unit A earns $\$10\text{ million}$ in annual net profit while consuming $\$200\text{ million}$ of standalone economic capital. Business Unit B earns $\$8\text{ million}$ in annual net profit while consuming only $\$50\text{ million}$ of standalone economic capital. Suppose the bank's institutional hurdle rate (minimum required return on capital) is $10\%$. Evaluate both units on raw profit versus RAROC and determine which unit deserves expansion capital.

**Solution:**
On raw accounting profit, Unit A ($\$10\text{ million}$) outranks Unit B ($\$8\text{ million}$). Normalizing by economic capital reverses the ranking:
$$
\begin{aligned}
\text{RAROC}_A &= \frac{\$10\text{ million}}{\$200\text{ million}} = 5\% \\
\text{RAROC}_B &= \frac{\$8\text{ million}}{\$50\text{ million}} = 16\%
\end{aligned}
$$
Relative to the $10\%$ hurdle rate:
- **Unit B:** Shareholders require $10\% \times \$50\text{ million} = \$5\text{ million}$; Unit B earns $\$8\text{ million}$ ($16\% > 10\%$), generating $\$3\text{ million}$ of excess economic value and warranting expansion capital.
- **Unit A:** Shareholders require $10\% \times \$200\text{ million} = \$20\text{ million}$; Unit A earns $\$10\text{ million}$ ($5\% < 10\%$), destroying $\$10\text{ million}$ of shareholder value despite positive accounting profit and requiring repricing or restructuring. $\blacksquare$

### Ex-Ante vs. Ex-Post RAROC and Strategic Governance

Banks compute RAROC across two complementary timeframes:
1. **Ex-Ante RAROC (Forward-Looking):** Calculated *prior* to loan origination or fiscal-year budgeting using forecasted revenues, costs, expected losses, and economic capital. Used for loan pricing, capital budgeting, and business-line expansion/contraction decisions.
2. **Ex-Post RAROC (Backward-Looking):** Calculated *after* the period closes using realized profits, actual defaults, and realized expenses. Used for performance accountability and incentive compensation.

Comparing ex-ante forecasts against ex-post realizations forms a diagnostic feedback loop to distinguish execution slippage, tail realizations, and model miscalibration (underestimated $PD$, $LGD$, or tail risk).

> [!warning] Pitfall: Making Kneejerk Strategic Decisions on Single-Year Ex-Post RAROC
> Exiting or shrinking a business line immediately after one adverse ex-post year (e.g., RAROC dropping from $15\%$ to $5\%$ due to a temporary interest-rate shock, isolated credit loss, or one-off operational event) destroys long-term franchise value. Capital allocation and strategic exit decisions must be governed by **multi-year trend lines and normalized long-term ex-ante RAROC**, not single-year tail noise.

## RAROC Calculation and Interpretation

### Engineering the Numerator, Denominator, and Capital Credit

Identical portfolio sizes and percentage accounting margins can yield sharply different RAROCs depending on asset volatility. On two $\$100\text{ million}$ loan books each earning $\$15\text{ million}$ ($15\%$ margin), commercial real estate requiring $\$40\text{ million}$ in economic capital earns $\text{RAROC} = \$15\text{M} / \$40\text{M} = 37.5\%$, whereas prime equipment leasing requiring $\$20\text{ million}$ earns $\$15\text{M} / \$20\text{M} = 75\%$.

Constructing a lending portfolio's RAROC from cash-flow parameters relies on the following banking terms:
- **Cost of funds:** The blended interest rate paid by the bank on retail deposits and wholesale debt (typically charged internally by a central treasury desk).
- **Basis points ($\text{bps}$):** Rate unit where $1\text{ percentage point} = 100\text{ bps}$ and $1\text{ bp} = 0.01\%$ ($2.5\% = 250\text{ bps}$).
- **Spread:** In lending, contractual interest rate charged to the borrower minus cost of funds *(distinct from bond/CDS yield spreads over risk-free benchmarks or trading bid–ask spreads)*.
- **Margin:** Profit slice such as net interest margin or profit margin *(distinct from collateral posted on derivatives)*.

The four-step accounting construction proceeds as:
1. **Spread (Net Interest Revenue):** $\text{Interest Rate Charged} - \text{Cost of Funds}$.
2. **Expected Contribution:** $\text{Spread} - \text{Expected Loss}$, where $\text{EL} = PD \times LGD$ (as a percentage of principal, or $PD \times EAD \times LGD$ in dollars).
3. **Expected Profit (Numerator):** $\text{Expected Contribution} - \text{Operating / Administrative Costs}$.
4. **Economic Capital (Denominator):**
   $$
   \text{Economic Capital} = \text{VaR}_\alpha - \text{EL}
   $$

Banks often refine the numerator by adding a **capital credit**—the risk-free return $r_f \times \text{EC}$ earned by investing the equity buffer in virtually default-free government securities such as Treasury bills *(here "credit" denotes an accounting income addition, unrelated to borrower creditworthiness)*:
$$
\text{RAROC}_{\text{adjusted}} = \frac{\text{Expected Profit} + r_f \times \text{Economic Capital}}{\text{Economic Capital}} = \text{RAROC}_{\text{base}} + r_f
$$
Adding the capital credit shifts every business unit's RAROC upward by the constant $r_f$ without altering underlying risk. Regardless of whether an institution computes RAROC pre-tax or post-tax, and with or without the $r_f$ capital credit, conventions must be applied **uniformly across all business units** and aligned with the hurdle rate.

In the following examples, external bank ratings map to solvency confidence levels: `AA` denotes a top-tier institution targeting $\alpha = 99.97\%$, while `BBB` denotes a lower investment-grade institution targeting $\alpha = 99.8\%$.

> [!example] Example: Full RAROC Calculation for a AA-Rated Bank (Hull)
> A AA-rated bank lends into a region where it estimates average annual credit losses of $1\%$ of outstanding loan principal. The one-year $99.97\%$ VaR on this lending is estimated at $5\%$ of outstanding principal. The spread between the interest charged to borrowers and the bank's cost of funds is $2.5\%$, and administrative costs total $0.7\%$ of the amount loaned.
> 1. Calculate the baseline RAROC per $\$100$ loaned (ignoring diversification benefits).
> 2. Recalculate RAROC if the bank credits the numerator with a risk-free return of $2\%$ on the allocated economic capital.

**Solution:**
Expressing all quantities per $\$100$ of loan principal:
1. **Baseline RAROC:**
   $$
   \begin{aligned}
   \text{Economic Capital} &= 5\% - 1\% = 4\% \quad (\$4.00 \text{ per } \$100 \text{ loaned}) \\
   \text{Expected Contribution} &= 2.5\% - 1.0\% = 1.5\% \quad (\$1.50 \text{ per } \$100) \\
   \text{Expected Profit} &= \$1.50 - \$0.70 = \$0.80 \text{ per } \$100 \\
   \text{RAROC} &= \frac{\$0.80}{\$4.00} = 20\%
   \end{aligned}
   $$
2. **RAROC with $r_f = 2\%$ Capital Credit:**
   The $\$4.00$ economic capital reserve earns $2\% \times \$4.00 = \$0.08$:
   $$
   \begin{aligned}
   \text{Adjusted Numerator} &= \$0.80 + \$0.08 = \$0.88 \\
   \text{RAROC}_{\text{adjusted}} &= \frac{\$0.88}{\$4.00} = 22\%
   \end{aligned}
   $$
   which satisfies $\text{RAROC}_{\text{base}} + r_f = 20\% + 2\% = 22\%$. $\blacksquare$

> [!example] Example: RAROC Calculation for a BBB-Rated Bank
> A BBB-rated bank lends into a region with average annual expected losses of $1.5\%$ of outstanding loans. Its one-year $99.8\%$ VaR (matching its BBB solvency target) is $6\%$ of outstanding loans. The spread between the cost of funds and the interest charged is $3.0\%$, and administrative costs are $0.5\%$ of the amount loaned.
> 1. Calculate the baseline RAROC per $\$100$ loaned.
> 2. Calculate the adjusted RAROC assuming a risk-free rate of $2.5\%$ earned on economic capital.

**Solution:**
Per $\$100$ of loan principal:
1. **Baseline RAROC:**
   $$
   \begin{aligned}
   \text{Economic Capital} &= 6.0\% - 1.5\% = 4.5\% \quad (\$4.50 \text{ per } \$100) \\
   \text{Expected Contribution} &= 3.0\% - 1.5\% = 1.5\% \quad (\$1.50 \text{ per } \$100) \\
   \text{Expected Profit} &= \$1.50 - \$0.50 = \$1.00 \text{ per } \$100 \\
   \text{RAROC} &= \frac{\$1.00}{\$4.50} \approx 22.2\%
   \end{aligned}
   $$
2. **Adjusted RAROC with $r_f = 2.5\%$:**
   $$
   \begin{aligned}
   \text{Interest on Economic Capital} &= 2.5\% \times \$4.50 = \$0.1125 \\
   \text{Adjusted Numerator} &= \$1.00 + \$0.1125 = \$1.1125 \\
   \text{RAROC}_{\text{adjusted}} &= \frac{\$1.1125}{\$4.50} \approx 24.7\%
   \end{aligned}
   $$
   Notice that despite higher expected loss ($1.5\%$ vs. $1.0\%$) and higher economic capital ($\$4.50$ vs. $\$4.00$) than the AA bank, the BBB bank's wider spread ($3.0\%$ vs. $2.5\%$) and lower administrative costs ($0.5\%$ vs. $0.7\%$) produce a higher baseline RAROC ($22.2\%$ vs. $20.0\%$). $\blacksquare$

### Advantages Over Traditional Metrics and Common Misconceptions

RAROC addresses structural flaws in three traditional banking and portfolio-theory ratios:

| Performance Metric | What It Measures | Key Limitation for Credit Risk | How RAROC Improves on It |
| :--- | :--- | :--- | :--- |
| **Return on Equity (ROE)** | Net income divided by accounting book equity | Relies on book equity rather than risk-based capital; ignores asymmetric tail exposure | Replaces book equity with internal economic capital sized to extreme tail risk |
| **Net Interest Margin (NIM)** | Net interest income divided by earning assets | Ignores both expected credit losses and capital consumption entirely | Deducts expected losses and operating costs, then normalizes by economic capital |
| **Sharpe Ratio** | Excess return divided by return standard deviation | Treats upside volatility and downside volatility symmetrically | Focuses explicitly on asymmetric downside tail loss via Value at Risk ($\text{VaR}_\alpha$) |

> [!warning] Two Common Misconceptions About RAROC
> 1. **"Higher risk automatically lowers RAROC."** False: while higher risk expands the economic capital denominator, a sufficiently wide credit spread can increase expected net profit in the numerator proportionally faster, maintaining or raising RAROC.
> 2. **"Economic capital is the same as regulatory risk-weighted assets (RWA)."** False: under Basel rules, **risk-weighted assets (RWA)** multiply each loan exposure by statutory risk weights to set a minimum legal capital floor, whereas economic capital is the bank's internal statistical tail-risk estimate calibrated to its own portfolio distribution and target solvency level.

## Linking Pricing with Risk and Capital

### The Foundational Rule of Risk-Based Loan Pricing

> [!note] Core Principle of Risk-Based Pricing
> **Expected losses are priced into the spread; unexpected losses are capitalized.**
> Routine expected default losses ($\text{EL}$) must be funded directly through the interest spread (supporting loan loss provisions), while shareholders' economic capital ($\text{VaR}_\alpha - \text{EL}$) is reserved exclusively for unpredictable tail deviations beyond $\text{EL}$.

Using full $\text{VaR}_\alpha$ as economic capital while also subtracting $\text{EL}$ from the spread would double-count expected losses. Connecting borrower rate to RAROC:
$$
\begin{aligned}
\text{Spread} &= \text{Interest Rate Charged} - \text{Cost of Funds} \\
\text{Expected Profit} &= \text{Spread} - \text{Expected Loss} - \text{Administrative Costs} \\
\text{RAROC} &= \frac{\text{Expected Profit}}{\text{Economic Capital}} = \frac{\text{Spread} - \text{EL} - \text{Admin Costs}}{\text{VaR}_\alpha - \text{EL}}
\end{aligned}
$$
Imposing $\text{RAROC} \ge h$ (where $h$ is the hurdle rate / cost of equity) and solving for $\text{Interest Rate Charged}$ yields the four-layer risk-based pricing equation:
$$
\text{Interest Rate Charged} \ge \underbrace{\text{Cost of Funds}}_{\text{pay depositors \& debt}} + \underbrace{\text{Admin Costs}}_{\text{pay bank overhead}} + \underbrace{\text{EL}}_{\text{fund routine defaults}} + \underbrace{h \times (\text{VaR}_\alpha - \text{EL})}_{\text{capital charge for shareholders}}
$$

For example, given a $6.5\%$ loan rate, $4.0\%$ cost of funds ($2.5\%$ spread), $\text{EL} = 1.0\%$, administrative costs $= 0.4\%$, and one-year $99.97\%$ $\text{VaR} = 5.0\%$ ($\text{EC} = 4.0\%$), expected profit is $1.1\%$ and $\text{RAROC} = 1.1\% / 4.0\% = 27.5\%$, clearing a $21\%$ hurdle rate ($27.5\% > 21\%$). Equivalently, the break-even rate is $4.0\% + 0.4\% + 1.0\% + 0.21 \times 4.0\% = 6.24\%$, leaving $26\text{ bps}$ of surplus value.

### Testing a Priced Loan Against a Hurdle Rate

> [!example] Example: Testing a Priced Loan Against a Hurdle Rate
> A bank quotes a rate to a corporate borrower that generates an expected profit of $\$0.95$ per $\$100$ loaned against $\$5.00$ of required economic capital. The bank's hurdle rate for this business line is $21\%$. Evaluate whether the loan is adequately priced and identify the practical management options available to the bank.

**Solution:**
Computing RAROC gives:
$$
\text{RAROC} = \frac{\text{Expected Profit}}{\text{Economic Capital}} = \frac{\$0.95}{\$5.00} = 19\%
$$
At $19\%$, the loan falls $2$ percentage points ($200\text{ bps}$) below the $21\%$ hurdle rate (requiring $0.21 \times \$5.00 = \$1.05$ per $\$100$, a $\$0.10$ shortfall). Management has three options:
1. **Reprice upward (increase numerator):** Raise the interest spread or add upfront commitment/structuring fees to lift expected profit from $\$0.95$ to at least $\$1.05$ per $\$100$ ($+10\text{ bps}$ net return), subject to borrower attrition risk (Section 13.3).
2. **Mitigate risk (reduce denominator and $\text{EL}$):** Require **collateral** (pledged assets seized upon default), third-party **guarantees** (repayment commitments from a stronger guarantor), or stricter **covenants** (contractual limits, e.g., debt caps, enabling early intervention). Compressing $\text{EC}$ from $\$5.00$ to $\$0.95 / 0.21 \approx \$4.52$ restores a $21\%$ RAROC at unchanged profit.
3. **Decline or justify via relationship value:** Reject the facility, or approve only if documented **ancillary cross-sell** revenues (cash management, payroll, trade finance, FX hedging fees with minimal extra capital) offset the shortfall at the total client-relationship level. $\blacksquare$

### Why Capital Allocation Directly Affects Pricing and RAROC

Because risks across business lines are imperfectly correlated, **diversified enterprise economic capital** is strictly less than the sum of **standalone economic capitals**. Headquarters must allocate that smaller diversified total back to individual units to compute unit RAROCs, choosing between two paradigms (formalized in Section 13.2):
- **Simple Proportional Allocation:** Scales every unit's standalone economic capital by the identical enterprise diversification ratio.
- **Incremental (Component) Allocation:** Allocates capital according to each unit's marginal impact on total enterprise capital, rewarding diversifying units with lower charges and assigning higher charges to units driving enterprise tail risk.

> [!example] Example: Comparing Proportional vs. Incremental Capital Allocation (Two Business Units)
> A bank has two business units with standalone economic capitals of $100$ (Unit 1) and $153.7$ (Unit 2). Because their risks are imperfectly correlated, the bank's properly aggregated diversified enterprise economic capital is $203.2$.
> 1. Compute the capital allocated to each unit under simple proportional allocation.
> 2. Contrast these figures with the component (incremental) allocation results of approximately $68.2$ for Unit 1 and $135.3$ for Unit 2, and explain the strategic implication for RAROC and pricing.

**Solution:**
1. **Simple Proportional Allocation:**
   Total standalone capital is $100 + 153.7 = 253.7$, giving a diversification discount of $253.7 - 203.2 = 50.5$ and scaling factor $203.2 / 253.7 \approx 80.09\%$:
   $$
   \begin{aligned}
   \text{Allocated EC}_1^{\text{prop}} &= \frac{100}{253.7} \times 203.2 \approx 80.1 \\
   \text{Allocated EC}_2^{\text{prop}} &= \frac{153.7}{253.7} \times 203.2 \approx 123.1
   \end{aligned}
   $$
   ($80.1 + 123.1 = 203.2$).
2. **Comparison with Incremental Allocation and Pricing Impact:**
   Under component allocation, Unit 1 receives $\approx 68.2$ ($-11.9$ vs. proportional) and Unit 2 receives $\approx 135.3$ ($+12.2$ vs. proportional; $68.2 + 135.3 = 203.5$ reflects rounding in the source's component approximation). Unit 1 diversifies the enterprise portfolio and receives a larger share of diversification savings, whereas Unit 2 dominates total tail risk. In RAROC, if Unit 1 earns $\$12$, its RAROC rises from $\$12 / 80.1 \approx 15.0\%$ to $\$12 / 68.2 \approx 17.6\%$ purely from the allocation rule—allowing Unit 1 to price loans more competitively while forcing Unit 2 to widen spreads or reduce concentration. $\blacksquare$

> [!summary] Key Takeaway: One Connected Framework
> Loan pricing, capital allocation, and RAROC form a single closed system: pricing covers expected losses and delivers target RAROC on allocated economic capital, which depends directly on cross-unit risk interaction.

---

# 13.2 Economic Capital Framework

Section 13.1 treated standalone and diversified economic capital as given inputs. This section details how banks define, calibrate, model, aggregate, and allocate economic capital across risk silos and business units.

## Definition and Purpose of Economic Capital

### Economic Capital vs. Regulatory Capital

While routine expected losses (e.g., $1\%$ annual default rate, or $\$1\text{ million}$ on a $\$100\text{ million}$ book) are priced into spreads and covered by provisions, correlated downturn losses (e.g., $5\%$ or $\$5\text{ million}$) create a $\$4\text{ million}$ unexpected loss hole requiring pre-funded equity. Because **regulatory capital** relies on standardized Basel formulas that ignore bank-specific underwriting and concentration profiles, and **book equity** reflects backward-looking historical accounting, internal risk management requires **economic capital**.

| Capital Lens | Core Question Answered | How It Is Determined | Primary Audience |
| :--- | :--- | :--- | :--- |
| **Book (Accounting) Equity** | What is left over for owners on the historical balance sheet? | Recorded accounting assets minus liabilities | Accountants & financial-statement readers |
| **Regulatory Capital (RC)** | What is the legal minimum safety floor the bank must hold? | Standardized or regulator-approved statutory formulas (e.g., Basel) | Banking supervisors safeguarding system stability |
| **Economic Capital (EC)** | What loss buffer does this bank *actually* need given its own risks? | Internal statistical estimate from the institution's loss distribution | Senior management, risk committees & pricing desks |

> [!abstract] Definition: Economic Capital
> **Economic capital** (or *risk capital*) is a financial institution's internal quantitative estimate of the capital required to absorb unexpected losses over a specified horizon (typically one year) at a chosen confidence level $\alpha$:
> $$
> \text{Economic Capital} = \text{VaR}_\alpha - \text{Expected Loss}
> $$
> where $\text{VaR}_\alpha$ is the $\alpha$-quantile of the one-year loss distribution and $\text{Expected Loss}$ is its mean.

Geometrically, Economic Capital is the horizontal distance on the one-year loss density curve between the mean ($\text{EL}$) and the extreme right-tail quantile ($\text{VaR}_\alpha$, leaving tail area $1 - \alpha$).

### Confidence Level and Target Credit Rating

Management calibrates $\alpha$ directly to the bank's **target external credit rating**, matching the implied one-year insolvency probability $1 - \alpha$ to historical rating-agency default rates:
- **AA Target Rating:** Implies $\approx 0.03\%$ annual insolvency probability ($3$ in $10{,}000$), requiring **$\alpha = 99.97\%$**.
- **BBB Target Rating:** Implies $\approx 0.2\%$ annual insolvency probability ($20$ in $10{,}000$), requiring **$\alpha = 99.8\%$**.

Because credit and operational loss distributions exhibit heavy right tails, required economic capital increases **non-linearly** with target rating. Selecting a rating target represents a board-level trade-off: targeting **`AA`** lowers **wholesale borrowing costs** (yields demanded by institutional lenders on bank debt) while locking up substantial equity; targeting **`BBB`** releases excess capital for lending or **share buybacks** (repurchasing equity to return cash to shareholders—for instance, reducing required reserves from $\$87\text{ million}$ to $\$54.4\text{ million}$ in the lecture vignette) at the cost of higher insolvency exposure.

> [!example] Example: Economic Capital for Two Target Credit Ratings
> A bank is deciding between targeting a AA credit rating ($\alpha = 99.97\%$) or a BBB credit rating ($\alpha = 99.8\%$) for the exact same underlying loan portfolio. Historical and modelled data for this portfolio show an expected annual loss of $1.2\%$ of loans, a one-year $99.97\%$ VaR of $5.5\%$, and a one-year $99.8\%$ VaR of $3.8\%$. Calculate the economic capital required under each target rating and quantify the relative capital difference.

**Solution:**
Applying $\text{Economic Capital} = \text{VaR}_\alpha - \text{EL}$:
$$
\begin{aligned}
\text{EC}_{\text{AA}} &= 5.5\% - 1.2\% = 4.3\% \quad (\$4.30 \text{ per } \$100 \text{ loaned}) \\
\text{EC}_{\text{BBB}} &= 3.8\% - 1.2\% = 2.6\% \quad (\$2.60 \text{ per } \$100 \text{ loaned})
\end{aligned}
$$
Lowering the target rating from `AA` to `BBB` reduces required economic capital by $4.3\% - 2.6\% = 1.7\text{ percentage points}$ ($170\text{ bps}$), a relative reduction of:
$$
\frac{1.7\%}{4.3\%} \approx 39.5\%
$$
with zero change to the underlying loan portfolio. $\blacksquare$

### Top-Down vs. Bottom-Up Measurement Approaches

Two paradigms exist for estimating enterprise economic capital:
1. **Top-Down Approach:** Models the entire bank as a single balance sheet, estimating aggregate asset volatility directly to compute the probability that assets fall below liabilities over one year. Anchored in **Merton's structural model** (treating equity as a call option on firm assets with debt face value as the strike), it lacks granularity to attribute capital to individual business lines and cannot support unit-level RAROC or pricing.
2. **Bottom-Up Approach:** Dominant in banking practice. Separate one-year loss distributions are built for each risk category and business unit, then combined via correlation matrices or **copulas** (multivariate functions joining distinct skewed/fat-tailed marginals while specifying joint tail dependence). For example, standalone capitals of $\$200\text{M}$ (corporate lending), $\$150\text{M}$ (trading), and $\$100\text{M}$ (retail)—summing to $\$450\text{M}$—might aggregate via a copula to $\$380\text{M}$ (yielding $\$70\text{M}$ diversification savings), enabling unit RAROC comparisons (e.g., $\$50\text{M}/\$200\text{M} = 25\%$ corporate vs. $\$35\text{M}/\$100\text{M} = 35\%$ retail).

### Categorizing Bank Risks: Regulatory vs. Economic Scope

Risk taxonomies differ between statutory Basel rules and internal economic capital:
- **Mandatory Regulatory Capital & Internal Economic Capital:**
  - **Credit Risk:** Losses from borrower or counterparty default/deterioration.
  - **Market Risk:** Losses from adverse movements in traded market prices (rates, FX, equities, commodities, spreads).
  - **Operational Risk:** Losses from inadequate or failed internal processes, people, systems, or external events. Crucially, Basel operational risk *includes* **model risk** (flawed or misused quantitative models) and **legal risk** (fines, settlements, lawsuits), while explicitly *excluding* strategic and reputational risk.
- **Internal Economic Capital Only (No Basel Regulatory Charge):**
  - **Business Risk:** Losses from poor **strategic decisions** (unprofitable product launches, revenue drops against fixed overhead) and **reputational risk** (deposit withdrawals or client attrition following public scandals).

### The Dual Governance Purpose of Economic Capital

Economic capital serves two core governance functions:
1. **Disciplining Risk-Taking:** Acts as an internal capital budget. If conditional stress tests breach assigned limits, units must reduce exposures, execute portfolio **hedges** (offsetting derivatives or credit protection), or seek formal committee approval for additional capital.
2. **Benchmarking Performance & Capital Adequacy:** Powers RAROC comparisons across units and acts as a sanity check against regulatory minimums. Whenever internal economic capital exceeds regulatory capital, risk committees investigate the discrepancy, reprice exposures, or hold supplementary buffers.

## Loss Distribution Modelling

### Standardizing Distinct Risk Profiles

Because traded securities, banking-book loans, and operational processes obey fundamentally different statistical dynamics, banks build tailored loss models per risk type and standardize every distribution onto two common coordinates before aggregation:
1. A **common one-year time horizon**, and
2. A **common confidence level $\alpha$** (e.g., $99.97\%$ for an `AA` bank).

### Market Risk Economic Capital

Trading-desk **market risk** is initially measured via daily **P&L** (*profit and loss* from daily mark-to-market revaluation). Assuming daily P&Ls are **independent and identically distributed (i.i.d.)** across $252$ trading days per year, annual variance scales linearly ($252\,\sigma_{\text{daily}}^2$), scaling standard deviation by the **square root of time**:
$$
\sigma_{\text{1yr}} = \sigma_{\text{daily}} \times \sqrt{252}
$$
By the **Central Limit Theorem (CLT)**, summing $252$ i.i.d. daily shocks pushes the annual distribution toward normality. Empirically, market risk distributions are **symmetrical around zero**, with slightly heavier tails captured well by a **Student's $t$-distribution with $11$ degrees of freedom** ($df = 11$).

> [!example] Example: Scaling Daily Volatility to One-Year Market Risk Economic Capital
> A trading desk's daily P&L exhibits a standard deviation of $\$5\text{ million}$. Assuming daily gains and losses are independent and identically distributed over $252$ business days per year and follow an approximately normal annual distribution, calculate the desk's one-year $99.8\%$ VaR (where the normal quantile is $z_{0.998} = 2.88$).

**Solution:**
Scaling daily standard deviation to one year:
$$
\sigma_{\text{1yr}} = \$5\text{ million} \times \sqrt{252} \approx \$79.37\text{ million} \quad (\text{or } \approx \$79.35\text{ million using } \sqrt{252} \approx 15.87)
$$
Multiplying by the $99.8\%$ standard normal quantile $z_{0.998} = 2.88$:
$$
\text{VaR}_{99.8\%} = 2.88 \times \sqrt{252} \times \$5\text{ million} \approx \$228.6\text{ million}
$$
Since expected daily/annual trading P&L mean is approximately zero ($\text{EL} \approx 0$), one-year market risk economic capital at $99.8\%$ is $\$228.6\text{ million}$. $\blacksquare$

### Credit Risk Economic Capital

In the **banking book** (loans held rather than actively traded), **default clustering** during recessions produces a strongly **right-skewed** loss distribution, modelled via Week 12's two paradigms:
- **CreditMetrics:** Mark-to-market model capturing both credit migrations (downgrades/upgrades) and defaults.
- **CreditRisk+:** Actuarial Poisson-based default-mode model capturing default counts only.

Because correlation violates independence, closed-form CLT scaling fails and banks rely on **Monte Carlo simulation**. For instance, simulating $1{,}000$ loans of $\$300{,}000$ each ($\$300\text{ million}$ total, $1\%$ annual PD, full loss upon default) across $100{,}000$ trials produces $\text{EL} = \$3\text{ million}$ and an empirical $99.97\%$ VaR of $\$93\text{ million}$.

Modellers also choose between two cyclical sensitivities:
- **Unconditional (Through-the-Cycle) Model:** Uses long-run average PDs across economic cycles, producing stable capital (e.g., $\text{EL} = \$3\text{M}$, $99.97\%$ tail capital $= \$93\text{M}$).
- **Conditional (Point-in-Time) Model:** Updates PDs to current macro conditions (credit spreads, unemployment). Under severe stress doubling PDs from $1\%$ to $2\%$, $99.97\%$ capital jumps from $\$93\text{ million}$ to $\$133\text{ million}$. *(Note: this lecture illustration quotes total $99.97\%$ tail-loss/VaR figures—$\$93\text{M}$ and $\$133\text{M}$—directly as capital shorthand rather than subtracting $\text{EL}$, which yields $\$90\text{M}$ excess capital in the baseline.)*

### Operational and Business Risk Economic Capital

**Operational risk** (process failures, fraud, cyberattacks, outages, regulatory fines) exhibits near-zero routine losses punctuated by extreme outliers. Under Basel's **Advanced Measurement Approach (AMA)**, internal models combine three ingredients: internal historical loss data, forward-looking **scenario analysis**, and **Extreme Value Theory (EVT)** to fit extreme tails. Because AMA is tailored internally, operational economic capital and regulatory capital often coincide.

To illustrate outlier sensitivity, if nine years incur $\$1\text{ million}$ annual operational losses and year ten suffers a $\$200\text{ million}$ fraud loss, the $10$-year average jumps to $(9 \times \$1\text{M} + \$200\text{M})/10 = \$20.9\text{ million}$, standard deviation surges (cited around $\$67\text{ million}$), kurtosis reaches $\approx 12$, and capital allocation hits $\$150\text{ million}$—far beyond what a thin-tailed normal fit to quiet years would predict.

**Business risk** lacks repeatable empirical loss databases, leaving its economic capital estimates largely subjective.

### Characterizing Loss Distributions by Statistical Moments

The three quantitative risk distributions differ sharply across their **second moment** (standard deviation), **third moment** (skewness), and **fourth moment** (**raw kurtosis**, where a normal distribution equals $3$, rather than Fisher excess kurtosis $[\text{kurtosis} - 3] = 0$):

| Risk Type | Distribution Shape & Fit | Standard Deviation (2nd Moment) | Skewness (3rd Moment) | Kurtosis (4th Moment) | Primary Modelling Approach |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Market Risk** | Symmetrical; roughly normal (fits Student's $t$ with $df = 11$) | **High** (continuous daily price swings) | **Close to zero** ($\approx 0$, balanced gains/losses) | **Low** ($\approx 3$) | $1$-day model scaled by $\sqrt{252}$ (CLT) |
| **Credit Risk** | Moderately right-skewed (default clustering) | **Moderate** | **Moderate positive** ($\approx 1.5$) | **Moderate** ($\approx 5$) | CreditMetrics, CreditRisk+, Monte Carlo simulation |
| **Operational Risk** | Steep near zero with an extreme, elongated right tail | **Low** (routine losses tightly near zero) | **High / Extreme positive** ($\approx 3.0$) | **High / Extreme** ($> 12$) | AMA, historical losses + scenario analysis + EVT |

Moving from market to credit to operational risk, typical dispersion decreases while skewness and kurtosis escalate sharply.

> [!example] Example: Comparing Loss Distribution Shapes Across 10 Years of Internal Data
> A bank reviews ten years of internal loss history across its market, credit, and operational risk books. Describe the empirical pattern expected for each risk type and explain why a single generic normal model fails across all three.

**Solution:**
- **Market risk:** Symmetrical annual gains and losses of comparable magnitude around a near-zero mean, driven by continuous liquid price movements.
- **Credit risk:** Most years show modest losses near $\text{EL}$, punctuated by roughly two recessionary years with sharp spikes from correlated default clustering.
- **Operational risk:** Nine years cluster near zero with minor glitches, while one anomalous year exhibits a severe loss spike (e.g., fraud, cyber breach, major outage).

Because credit risk is right-skewed and operational risk is heavily right-skewed and fat-tailed (kurtosis $> 12$ vs. $3$ for normal), applying a generic normal distribution severely understates extreme quantiles such as $\text{VaR}_{99.97\%}$ and leaves the bank undercapitalized. $\blacksquare$

### Relative Importance and Cross-Risk Interactions

Risk dominance tracks business mix: **credit risk** dominates commercial lending, retail lending, and derivatives; **market risk** dominates trading and securities underwriting; and **operational risk** (cyber risk, legal disputes, regulatory fines) is increasingly viewed as the most consequential bank-wide risk—and is paramount in **asset management**, where clients bear market declines while negligence, fraud, or mandate breaches trigger lawsuits against the firm's own capital.

Furthermore, risk silos interact non-linearly during crises:
- **Credit and Market Risk (Derivatives & Wrong-Way Risk):** Derivative default losses occur only when market moves create positive replacement value. **Wrong-way risk** arises when counterparty default probability increases simultaneously with the bank's positive exposure (e.g., buying commodity-crash protection from a counterparty whose solvency depends on high commodity prices).
- **Liquidity and Market Risk:** During crises, **market illiquidity** forces leveraged institutions to liquidate positions via discounted fire sales, depressing prices further and triggering cascading margin calls—exemplified by the collapse of **Long-Term Capital Management (LTCM)**.
- **Operational and Market Risk:** Unauthorized ("rogue") trading or control failures often remain hidden while market trends generate paper profits, erupting into severe market losses upon price reversal.

## Capital Aggregation and Allocation Across Business Units

### The Enterprise Aggregation Problem and Diversification Benefit

Given standalone economic capitals $\text{EC}_1, \dots, \text{EC}_n$ standardized to one year and confidence $\alpha$, imperfect correlation across risk types and divisions ensures total enterprise economic capital $\text{EC}_{\text{total}}$ is strictly smaller than the simple sum. The difference $\sum_i \text{EC}_i - \text{EC}_{\text{total}}$ is the **diversification benefit**.

Assuming non-negative pairwise correlations ($\rho_{ij} \ge 0$), $\text{EC}_{\text{total}}$ is bounded between:
- **Upper Bound (Perfect Correlation, $\rho = 1$):** $\text{EC}_{\text{total}} = \sum_i \text{EC}_i$ (zero diversification benefit).
- **Lower Bound (Complete Independence, $\rho = 0$):** $\text{EC}_{\text{total}} = \sqrt{\sum_i \text{EC}_i^2}$ under quadratic aggregation. *(Negative correlations $\rho < 0$ could lower total capital further mathematically, though broad enterprise risk buckets rarely correlate negatively.)*

### Four Enterprise Capital Aggregation Methods

1. **Simple Summation Approach:** Sets $\text{EC}_{\text{total}} = \sum_i \text{EC}_i$ ($\rho = 1$). Mandated by the **Basel Committee** for regulatory capital across credit, market, and operational charges due to transparency and auditability, yet empirical work by **Rosenberg and Schuermann** shows it **overstates** true required capital by roughly **$40\%$**.
2. **Normal Distribution Approach:** Assumes joint normality, computes aggregate standard deviation:
   $$
   \sigma_p = \sqrt{\sum_i \sum_j \rho_{ij} \sigma_i \sigma_j}
   $$
   and scales by the normal quantile (e.g., $3.09\,\sigma_p$ for $99.9\%$). By erasing skewness and kurtosis, **Rosenberg and Schuermann** show it **understates** true required capital by roughly **$40\%$**.
3. **Copula Approach:** Transforms each marginal loss $L_i$ onto a common reference scale on a percentile-to-percentile basis ($u_i = F_i(L_i)$ via probability integral transform) and links them using a **copula function** to simulate joint losses. Preserves exact marginal skewness and kurtosis alongside tail dependence, at high calibration and compute cost.
4. **Hybrid Approach:** Substitutes each unit's **standalone economic capital $\text{EC}_i$** (computed from its true skewed, fat-tailed marginal at $\alpha$) directly into the quadratic correlation form.

> [!theorem] Hybrid Aggregation Formula
> $$
> \text{EC}_{\text{total}} = \sqrt{\sum_i \sum_j \rho_{ij} \, \text{EC}_i \, \text{EC}_j}
> $$
> where $\rho_{ij}$ is the correlation between risk/unit $i$ and $j$ ($\rho_{ii} = 1$). This formula is **exact** under joint normality ($\text{EC}_i = z_\alpha \sigma_i$) and preserves non-normal tail heaviness when marginals are skewed or fat-tailed, closely approximating full multidimensional copula models efficiently.

In the lecture's three-unit bank (standalone sum $\$260\text{M}$), simple summation gives $\$260\text{M}$, the normal approach underestimates at $\$200\text{M}$, and hybrid aggregation gives $\$203.2\text{M}$ (matching the two-unit example $100$ and $153.7$ aggregating to $203.2$).

### Real-World Case Study: Deutsche Bank's Economic Capital (2013)

Deutsche Bank's year-end **2013** annual report provides an audited bottom-up economic capital breakdown:

| Risk Category / Component | Reported Amount ($€$ Millions) | Notes |
| :--- | :---: | :--- |
| **Credit Risk** | $€12{,}013$ | Standalone credit economic capital |
| **Market Risk** | $€12{,}738$ | Standalone market economic capital |
| **Operational Risk** | $€5{,}253$ | Standalone operational economic capital |
| *Subtotal (Before Diversification)* | *$€30{,}004$* | *Simple sum of the three regulatory risk types* |
| **Diversification Benefit** | $-€4{,}515$ | Cross-risk correlation savings across credit, market, and operational risk |
| **Business Risk** | $+€1{,}682$ | Assumed to have **no** diversification benefit |
| **Total Economic Capital** | **$€27{,}171$ ($\approx €27.2\text{ billion}$)** | Compared against actual Core Tier $1$ capital of **$\approx €38.5\text{ billion}$** |

Cross-risk diversification saved $€4{,}515\text{ million}$ ($\approx 15\%$ of the $€30{,}004\text{M}$ subtotal), while **business risk** ($€1{,}682\text{M}$) was added with **zero diversification offset** since strategic/reputational shocks often coincide with financial crises. Comparing total economic capital ($€27.2\text{ billion}$) against **Core Tier $1$ capital** ($\approx €38.5\text{ billion}$—common equity and retained earnings capable of immediate loss absorption) indicated an $\approx €11.3\text{ billion}$ capital surplus.

### Allocating Diversified Capital Back to Business Units

Headquarters allocates $\text{EC}_{\text{total}}$ back to divisions (for RAROC denominators) using one of two methods:

1. **Simple Proportional Allocation:**
   $$
   \text{EC}_i^{\text{prop}} = \frac{\text{EC}_i^{\text{standalone}}}{\sum_k \text{EC}_k^{\text{standalone}}} \times \text{EC}_{\text{total}}
   $$
   Transparent and simple, but hands every unit an identical diversification discount percentage regardless of whether it diversifies or concentrates enterprise tail risk.

2. **Incremental / Component Allocation (Grounded in Euler's Theorem):**
   For risk measures positively homogeneous of degree $1$, **Euler's theorem** guarantees that infinitesimal marginal allocations $w_i \frac{\partial \text{EC}_{\text{total}}}{\partial w_i}$ sum identically to $\text{EC}_{\text{total}}$. In discrete practice, banks compute each unit's "with-and-without" removal impact:
   $$
   \Delta \text{EC}_i = \text{EC}_{\text{total}} - \text{EC}_{\text{total} \setminus \{i\}}
   $$
   Because removing one unit at a time treats every unit as the marginal last addition, $\sum_k \Delta \text{EC}_k < \text{EC}_{\text{total}}$ generally holds; banks rescale impacts proportionally so $100\%$ of enterprise capital is allocated:
   $$
   \text{EC}_i^{\text{inc}} = \frac{\Delta \text{EC}_i}{\sum_k \Delta \text{EC}_k} \times \text{EC}_{\text{total}}
   $$
   Diversifying units (small $\Delta \text{EC}_i$) receive lighter capital charges and higher RAROCs, aligning division-level incentives with enterprise diversification.

> [!example] Example: Allocating Diversified Capital Across Three Business Units
> A bank consists of three business units with standalone economic capitals of $\$80\text{ million}$ (Unit 1), $\$120\text{ million}$ (Unit 2), and $\$60\text{ million}$ (Unit 3). After accounting for imperfect correlation across divisions, the bank's actual diversified enterprise economic capital is $\$180\text{ million}$.
> 1. Calculate the diversification benefit and the simple proportional capital allocation for each unit.
> 2. Suppose removing each unit individually reduces enterprise economic capital by $\$40\text{ million}$ (Unit 1), $\$90\text{ million}$ (Unit 2), and $\$20\text{ million}$ (Unit 3). Calculate the scaled incremental capital allocation for each unit.
> 3. If Unit 2 generates $\$10\text{ million}$ in annual expected profit, compare its reported RAROC under both allocation methods.

**Solution:**
1. **Diversification Benefit and Simple Proportional Allocation:**
   Total standalone capital is $\$80\text{M} + \$120\text{M} + \$60\text{M} = \$260\text{ million}$. The diversification benefit is $\$260\text{M} - \$180\text{M} = \$80\text{ million}$ ($80/260 \approx 30.8\%$ savings; scaling ratio $180/260 \approx 69.23\%$):
   $$
   \begin{aligned}
   \text{Unit 1} &= \frac{80}{260} \times \$180\text{M} \approx \$55.4\text{ million} \\
   \text{Unit 2} &= \frac{120}{260} \times \$180\text{M} \approx \$83.1\text{ million} \\
   \text{Unit 3} &= \frac{60}{260} \times \$180\text{M} \approx \$41.5\text{ million}
   \end{aligned}
   $$
   (Sum: $\$55.4\text{M} + \$83.1\text{M} + \$41.5\text{M} = \$180.0\text{M}$.)
2. **Scaled Incremental Allocation:**
   Raw removal impacts sum to $\$40\text{M} + \$90\text{M} + \$20\text{M} = \$150\text{ million}$ ($\$30\text{M}$ below $\$180\text{M}$). Scaling by $180/150 = 1.2$:
   $$
   \begin{aligned}
   \text{Unit 1} &= \frac{40}{150} \times \$180\text{M} = \$48.0\text{ million} \\
   \text{Unit 2} &= \frac{90}{150} \times \$180\text{M} = \$108.0\text{ million} \\
   \text{Unit 3} &= \frac{20}{150} \times \$180\text{M} = \$24.0\text{ million}
   \end{aligned}
   $$
   (Sum: $\$48.0\text{M} + \$108.0\text{M} + \$24.0\text{M} = \$180.0\text{M}$.) Unit 2 absorbs $\$24.9\text{M}$ more capital due to high enterprise co-movement, while diversifying Unit 3 drops by $\$17.5\text{M}$.
3. **Unit 2 RAROC Comparison:**
   $$
   \begin{aligned}
   \text{RAROC}_2^{\text{prop}} &= \frac{\$10\text{M}}{\$83.1\text{M}} \approx 12.0\% \\
   \text{RAROC}_2^{\text{inc}} &= \frac{\$10\text{M}}{\$108.0\text{M}} \approx 9.3\%
   \end{aligned}
   $$
   Incremental allocation reduces Unit 2's reported RAROC by $2.7\text{ percentage points}$ ($270\text{ bps}$)—flipping it below a $10\%$ hurdle rate from value-creating ($12.0\%$) to value-destroying ($9.3\%$). $\blacksquare$

### Misconceptions and the Eight-Step Implementation Framework

> [!warning] Four Common Misconceptions in Capital Allocation
> 1. **Total capital is *not* the simple sum of individual risks**—ignoring cross-risk diversification overstates required capital.
> 2. **Allocation is *not* purely a mechanical math exercise**—it reflects strategic trade-offs between transparency (proportional) and risk-incentive alignment (incremental).
> 3. **High standalone capital does *not* guarantee high allocated capital**—strong diversifiers receive steep reductions under incremental allocation.
> 4. **Normal aggregation is *not* superior to simple summation**—Gaussian assumptions understate fat-tailed capital by $\approx 40\%$, posing greater solvency danger than simple summation's $\approx 40\%$ conservatism.

An enterprise economic capital program follows an **eight-step implementation framework**:
1. Measure standalone economic capital per risk type and unit (one-year horizon, common confidence $\alpha$).
2. Select an aggregation model (copula or hybrid) preserving correlation and tail heaviness.
3. Compute enterprise-wide diversified economic capital.
4. Select proportional or incremental allocation aligned with governance goals.
5. Allocate diversified capital back to units and compute unit RAROC.
6. Tie RAROC directly to capital budgeting and executive compensation.
7. Audit correlation assumptions continuously across market regimes.
8. Stress-test allocations under crisis conditions where correlations spike and diversification shrinks.

---

# 13.3 Applied Lab: RAROC-Based Decisions with Borrower Repricing Acceptance

Static RAROC pricing prescribes raising interest spreads on sub-hurdle loans. In competitive lending markets, borrowers exhibit **price elasticity**: when a bank attempts **repricing** (raising the rate on an existing loan at renewal or reset), borrowers may **refinance** with a rival lender or leave (**attrition**). Blanket rate hikes also trigger **adverse selection**: low-risk borrowers qualify easily for cheaper competitor offers and exit, whereas riskier borrowers without alternatives accept the higher rate. The **Week 13 Experiential Learning Lab** (`Lab_RAROC_RepricingAcceptance.ipynb`) embeds a behavioral acceptance classifier directly inside a loan-level RAROC decision engine.

## Lab Setup, Data, and Loan-Level RAROC Mechanics

The dataset (`loan_level_repricing_decisions.csv`) tracks **$1{,}500$ loans** across four segments—**SME**, **Retail Mortgage**, **Retail Unsecured**, and **Corporate Large**—with a **$71.0\%$** historical repricing acceptance rate ($29.0\%$ rejection/attrition). Each loan record includes two feature groups:
- **Credit & Pricing Inputs:** Exposure ($EAD$), one-year probability of default (`pd_1y`), loss given default (`lgd`), Basel **regulatory risk weight** (`risk_weight`), current pricing spread (`pricing_spread_pct`), and bank funding cost (`funding_cost_pct`).
- **Behavioral & Relationship Features:** Relationship tenure (`relationship_years`), multi-product count (`num_products_held`), spread premium over competitors (`competitor_rate_gap_pct`), proposed rate increase (`proposed_spread_increase_pct`), and binary target (`accepted_repricing_flag`: $1$ accepted, $0$ rejected).

Three fixed institutional parameters apply portfolio-wide:
- **Capital Multiplier:** $1.06 \times 8\%$ Basel minimum capital ratio ($0.0848$ of RWE, serving as loan-level economic capital proxy).
- **Hurdle Rate (Cost of Equity):** $14.0\%$.
- **Operating Cost:** $1.2\%$ of loan exposure.

For any candidate percentage spread $s$, loan-level RAROC is evaluated via:
$$
\begin{aligned}
\text{RWE} &= \text{Exposure} \times \text{Risk Weight} \\
\text{EC} &= \text{RWE} \times 0.08 \times 1.06 \\
\text{EL} &= \text{Exposure} \times \text{PD}_{1\text{y}} \times \text{LGD} \\
\text{Revenue} &= \text{Exposure} \times \frac{\text{Funding Cost}\% + s}{100}, \qquad \text{Funding Cost} = \text{Exposure} \times \frac{\text{Funding Cost}\%}{100} \\
\text{Operating Cost} &= \text{Exposure} \times 0.012 \\
\text{Risk-Adjusted Income (RAI)} &= \text{Revenue} - \text{Funding Cost} - \text{Operating Cost} - \text{EL} \\
\text{RAROC}(s) &= \frac{\text{RAI}}{\text{EC}} \times 100\%
\end{aligned}
$$
*(Note that $\text{Revenue} - \text{Funding Cost}$ simplifies to $\text{Exposure} \times s/100$.)* Evaluating this pipeline at $s = \text{pricing\_spread\_pct}$ yields **current RAROC**, and at $s = \text{pricing\_spread\_pct} + \text{proposed\_spread\_increase\_pct}$ yields **repriced RAROC**. For example, a $\$100{,}000$ SME loan with $\text{Risk Weight} = 1.0$ ($\text{EC} = \$8{,}480$), $\text{PD}_{1\text{y}} = 1\%$, $\text{LGD} = 40\%$ ($\text{EL} = \$400$), operating cost $\$1{,}200$, and $5.0\%$ funding cost earns $\text{RAI} = \$400$ ($\text{RAROC} \approx 4.7\%$) at $s = 2.0\%$, climbing to $\text{RAI} = \$1{,}400$ ($\text{RAROC} \approx 16.5\%$) at $s = 3.0\%$ if retained.

## Predicting Repricing Acceptance with Logistic Regression

To estimate individual acceptance probabilities $\hat{p}_{\text{accept}}$, the $1{,}500$ loans are partitioned via a **stratified $70\% / 30\%$ train–test split** (`random_state=131`, preserving the $71.0\%$ acceptance rate). A **logistic regression** model trained on the four behavioral/competitive predictors achieves a test-set **ROC-AUC of $0.7994$**, with coefficients matching economic intuition:

| Behavioral Feature | Logistic Coefficient | Behavioral Interpretation |
| :--- | :---: | :--- |
| `relationship_years` | $+0.089$ | Longer client tenure increases switching friction and loyalty, modestly raising acceptance probability |
| `num_products_held` | $+0.603$ | Deeper multi-product relationships create strong stickiness, substantially boosting acceptance |
| `competitor_rate_gap_pct` | $-0.798$ | A wider rate gap relative to competitors makes refinancing elsewhere more attractive, sharply reducing acceptance |
| `proposed_spread_increase_pct` | $-0.788$ | Larger proposed rate hikes provoke stronger borrower pushback, sharply lowering acceptance |

In odds-ratio terms ($\exp(\beta)$ holding other predictors fixed), each additional relationship year increases acceptance odds by $\approx 9\%$ ($e^{0.089} \approx 1.09$), and each extra bundled product increases odds by $> 80\%$ ($e^{0.603} \approx 1.83$). Conversely, a $+1$ percentage-point increase in either competitor rate gap ($e^{-0.798} \approx 0.45$) or proposed spread hike ($e^{-0.788} \approx 0.45$) reduces acceptance odds by over half—demonstrating **adverse selection** as prime clients with wide competitor rate gaps exit most readily.

## Acceptance-Weighted Expected RAROC and Policy Comparison

When offered a rate hike, the borrower accepts with probability $\hat{p}_{\text{accept}}$ (yielding $\text{RAROC}_{\text{repriced}}$) or declines and exits with probability $1 - \hat{p}_{\text{accept}}$, leaving the bank with post-attrition **runoff** return $\text{RAROC}_{\text{runoff}}$ (where **runoff** denotes loan balances winding down off the balance sheet via prepayment, refinancing, or non-renewal; the baseline lab sets $\text{RAROC}_{\text{runoff}} = 0.0\%$).

> [!abstract] Definition: Acceptance-Weighted Expected RAROC
> $$
> \mathbb{E}[\text{RAROC}_{\text{reprice}}] = \hat{p}_{\text{accept}} \cdot \text{RAROC}_{\text{repriced}} + (1 - \hat{p}_{\text{accept}}) \cdot \text{RAROC}_{\text{runoff}}
> $$
> where $\hat{p}_{\text{accept}} \in [0, 1]$ is the logistic regression's predicted acceptance probability, $\text{RAROC}_{\text{repriced}}$ is the loan's RAROC at the proposed spread, and $\text{RAROC}_{\text{runoff}}$ is the return earned if the borrower departs.

Filtering to the **$356$ sub-hurdle loans** ($\text{RAROC}_{\text{current}} < 14.0\%$), the lab compares:
1. **Naive Policy:** Reprice all $356$ loans assuming $\hat{p}_{\text{accept}} = 100\%$.
2. **Acceptance-Aware Policy:** Reprice a loan *only* when expected gain is strictly positive:
   $$
   \text{Realistic Policy Gain} = \mathbb{E}[\text{RAROC}_{\text{reprice}}] - \text{RAROC}_{\text{current}} > 0
   $$

| Portfolio Metric ($356$ Below-Hurdle Loans) | Value | Strategic Meaning |
| :--- | :---: | :--- |
| **Average Current RAROC** | $-5.6\%$ | Deeply value-destructive on average at current pricing |
| **Average Repriced RAROC (Naive, Ignoring Attrition)** | $+15.7\%$ | Appears on paper to clear the $14.0\%$ hurdle rate |
| **Average Acceptance-Weighted Expected RAROC** | $+10.2\%$ | Drops $5.5$ points once attrition is priced in; still below hurdle |
| **Naive Policy: Loans Repriced** | $356$ ($100.0\%$) | Reprices every sub-hurdle loan indiscriminately |
| **Acceptance-Aware Policy: Loans Repriced** | $350$ ($98.3\%$) | Leaves $6$ loans untouched where repricing destroys expected value |
| **Average Naive RAROC Gain (Ignoring Acceptance Risk)** | $+21.4\text{ pts}$ | Paper gain assuming zero borrower defection |
| **Average Realistic RAROC Gain (All $356$ Loans)** | $+15.8\text{ pts}$ | $5.6\text{ pts}$ lower than naive—quantifying attrition value leakage |
| **Average Realistic Gain ($350$ Selected Loans Only)** | $+16.1\text{ pts}$ | Skipping negative-gain repricings improves realized portfolio gain |

*(Differences of $0.1\text{ pts}$ across rounded rows reflect underlying full-precision averages.)* Pricing in borrower attrition drops average expected RAROC from $+15.7\%$ (above the $14.0\%$ hurdle) to $+10.2\%$ (below hurdle), quantifying **$5.6$ percentage points of attrition value leakage** ($+21.4$ vs. $+15.8\text{ pts}$). Skipping the $6$ value-destroying loans lifts average realistic gain on repriced accounts to $+16.1\text{ pts}$.

### Diagnostic Takeaways and Runoff Sensitivity

Plotting $\hat{p}_{\text{accept}}$ against realistic RAROC gain shows that a single fixed probability cutoff (e.g., $\hat{p}_{\text{accept}} > 60\%$) cannot govern all loans. Setting $\mathbb{E}[\text{RAROC}_{\text{reprice}}] = \text{RAROC}_{\text{current}}$ (for $\text{RAROC}_{\text{repriced}} > \text{RAROC}_{\text{runoff}}$) yields a loan-specific break-even probability:
$$
\hat{p}^* = \frac{\text{RAROC}_{\text{current}} - \text{RAROC}_{\text{runoff}}}{\text{RAROC}_{\text{repriced}} - \text{RAROC}_{\text{runoff}}}
$$
Under $\text{RAROC}_{\text{runoff}} = 0.0\%$, any loan with $\text{RAROC}_{\text{current}} < 0\%$ improves even upon exit (climbing to $0.0\%$), explaining why $350$ of $356$ loans still clear repricing. The $6$ skipped loans lie in the positive-yet-sub-hurdle band ($0\% < \text{RAROC}_{\text{current}} < 14\%$), where high attrition destroys positive existing returns (e.g., repricing from $+10\%$ to $+16\%$ requires $\hat{p}^* = 10/16 = 62.5\%$, so $\hat{p}_{\text{accept}} = 50\%$ yields $8\% < 10\%$).

> [!note] Sensitivity to the Runoff Assumption ($\text{RAROC}_{\text{runoff}} < 0$)
> Setting $\text{RAROC}_{\text{runoff}} = 0.0\%$ is conservative only relative to balance-sheet liquidation; losing a multi-product customer typically imposes a strictly *negative* runoff impact by forfeiting cross-sell fee income, triggering **deposit runoff** (loss of low-cost checking/savings deposits), and causing reputational spillovers. Making $\text{RAROC}_{\text{runoff}} < 0$ lowers $\mathbb{E}[\text{RAROC}_{\text{reprice}}]$, raises every loan's $\hat{p}^*$, and makes the acceptance-aware policy substantially **more selective**—steering relationship managers toward retention pricing or non-price risk mitigants (collateral, guarantees, covenants).

> [!summary] Course Capstone: Closing the Loop from Week 1 to Week 13
> Week 13 closes the analytical loop introduced in **Week 1** around the **single-rupee journey** and the four lending variables—**product**, **quantum**, **pricing**, and **tenure**:
> - **Credit Measurement, Scoring & Risk Transfer:** Rating scales, retail scorecards, $PD$, $EAD$, $LGD$, $\text{EL}$, provisions, CVA/wrong-way risk, and securitisation parameterize **expected-loss charges** and non-price **product**, **quantum**, and **tenure** levers.
> - **Portfolio Tail Risk & Capital Adequacy:** Default correlation, rating migrations, **Credit VaR**, **CreditMetrics**, and **CreditRisk+**—aggregated across market, credit, operational, and business risks via copula or hybrid models and benchmarked against **Basel regulatory capital**—size **economic capital** ($\text{VaR}_\alpha - \text{EL}$) and allocate it via proportional or Euler-grounded incremental rules.
> - **Value-Creating Decisions:** Risk-based **pricing** translates funding cost, overhead, $\text{EL}$, and the hurdle-rate capital charge into contractual rates; **RAROC** evaluates shareholder value creation; and acceptance-aware repricing anchors pricing optimization in empirical borrower behavior.

---

# Skeleton Index

## 13.1 Risk Pricing and RAROC

### Concept of Risk-Adjusted Performance
**Why Raw Profit Is Not Enough**
- Explain the balance-sheet mechanism of bank **capital** (distinguishing the banking meaning from everyday speech) and contrast the roles of depositors versus equity shareholders when borrowers default.
- Analyze how evaluating business units strictly on raw accounting profit affects managerial incentives, hidden tail risk-taking, and visibility into capital intensity.
- Define **Risk-Adjusted Performance Measurement (RAPM)** and state its core objective.

**Economic Capital as the Internal Currency for Risk-Taking**
- Distinguish between **book (accounting) equity**, **regulatory capital**, and **economic capital**, and explain the role of economic capital as an internal currency for risk-taking inside a bank.

**The RAROC Formula and the RORAC Nuance**
- State the standard **RAROC** formula and explain the economic role of every term in its numerator and denominator, including how **loan loss provisions** treat routine defaults.
- Contrast **RAROC** and **RORAC** conceptually, and identify which naming convention dominates market practice.
- Define **hurdle rate** and **cost of equity**, and explain what it means for a division with positive accounting profit to create versus destroy shareholder value.
- **Worked Example — Why Raw Profit Comparisons Mislead:** Business Unit A earns $\$10\text{ million}$ in annual net profit while consuming $\$200\text{ million}$ of standalone economic capital. Business Unit B earns $\$8\text{ million}$ in annual net profit while consuming only $\$50\text{ million}$ of standalone economic capital. Suppose the bank's institutional hurdle rate (minimum required return on capital) is $10\%$. Evaluate both units on raw profit versus RAROC and determine which unit deserves expansion capital.

**Ex-Ante vs. Ex-Post RAROC and Strategic Governance**
- Compare **ex-ante RAROC** and **ex-post RAROC** in terms of timing, inputs, and managerial uses.
- Explain how tracking ex-ante and ex-post RAROC together forms a diagnostic feedback loop for investigating divergence.
- Evaluate the risks of basing strategic expansion, contraction, or exit decisions on a single year's ex-post RAROC, and outline the multi-year governance rule using hurdle rates.

### RAROC Calculation and Interpretation
**Engineering the Numerator, Denominator, and Capital Credit**
- Explain how two lending divisions holding identically sized loan portfolios and identical percentage accounting margins can exhibit markedly different capital efficiencies.
- Define **cost of funds**, **basis points**, **spread**, **margin**, and **capital credit**, noting the overloaded meanings of *spread*, *margin*, and *credit* across finance contexts.
- Trace the step-by-step construction of spread, expected contribution, expected profit, and economic capital from interest charged, cost of funds, expected loss, administrative costs, and Value at Risk ($\text{VaR}_\alpha$).
- Explain the economic mechanism and formula for adding a risk-free return on economic capital to the RAROC numerator, determine its algebraic effect on RAROC, and state the cross-unit consistency requirements (including pre-tax versus post-tax conventions).
- **Worked Example — Full RAROC Calculation for a AA-Rated Bank (Hull):** A AA-rated bank lends into a region where it estimates average annual credit losses of $1\%$ of outstanding loan principal. The one-year $99.97\%$ VaR on this lending is estimated at $5\%$ of outstanding principal. The spread between the interest charged to borrowers and the bank's cost of funds is $2.5\%$, and administrative costs total $0.7\%$ of the amount loaned. (1) Calculate the baseline RAROC per $\$100$ loaned (ignoring diversification benefits). (2) Recalculate RAROC if the bank credits the numerator with a risk-free return of $2\%$ on the allocated economic capital.
- **Worked Example — RAROC Calculation for a BBB-Rated Bank:** A BBB-rated bank lends into a region with average annual expected losses of $1.5\%$ of outstanding loans. Its one-year $99.8\%$ VaR (matching its BBB solvency target) is $6\%$ of outstanding loans. The spread between the cost of funds and the interest charged is $3.0\%$, and administrative costs are $0.5\%$ of the amount loaned. (1) Calculate the baseline RAROC per $\$100$ loaned. (2) Calculate the adjusted RAROC assuming a risk-free rate of $2.5\%$ earned on economic capital.

**Advantages Over Traditional Metrics and Common Misconceptions**
- Compare **Return on Equity (ROE)**, **Net Interest Margin (NIM)**, and the **Sharpe Ratio** against **RAROC** in terms of definition, structural limitations for asymmetric credit portfolios, and how RAROC addresses each limitation.
- Critically evaluate the claims that (1) higher risk necessarily produces a lower RAROC, and (2) economic capital is identical to regulatory **risk-weighted assets (RWA)**.

### Linking Pricing with Risk and Capital
**The Foundational Rule of Risk-Based Loan Pricing**
- State the foundational rule governing how expected losses versus unexpected losses are handled in loan pricing and capitalization, and explain the double-counting problem avoided by this division of labor.
- Trace the complete loan pricing engine connecting borrower interest rate charged, cost of funds, expected loss, administrative costs, and economic capital to RAROC, and rearrange the hurdle-rate condition to state the multi-component break-even loan interest rate.

**Testing a Priced Loan Against a Hurdle Rate**
- Explain the mechanisms of **collateral**, third-party **guarantees**, **covenants**, and **ancillary cross-sell** as management responses to a sub-hurdle loan quote.
- **Worked Example — Testing a Priced Loan Against a Hurdle Rate:** A bank quotes a rate to a corporate borrower that generates an expected profit of $\$0.95$ per $\$100$ loaned against $\$5.00$ of required economic capital. The bank's hurdle rate for this business line is $21\%$. Evaluate whether the loan is adequately priced and identify the practical management options available to the bank.

**Why Capital Allocation Directly Affects Pricing and RAROC**
- Contrast **standalone economic capital** with **diversified enterprise economic capital**, explain how they compare in a multi-division bank, and contrast **simple proportional allocation** with **incremental (component) allocation**.
- **Worked Example — Comparing Proportional vs. Incremental Capital Allocation (Two Business Units):** A bank has two business units with standalone economic capitals of $100$ (Unit 1) and $153.7$ (Unit 2). Because their risks are imperfectly correlated, the bank's properly aggregated diversified enterprise economic capital is $203.2$. (1) Compute the capital allocated to each unit under simple proportional allocation. (2) Contrast these figures with the component (incremental) allocation results of approximately $68.2$ for Unit 1 and $135.3$ for Unit 2, and explain the strategic implication for RAROC and pricing.

## 13.2 Economic Capital Framework

### Definition and Purpose of Economic Capital
**Economic Capital vs. Regulatory Capital**
- Define **economic capital** mathematically and geometrically on a loss probability distribution.
- Compare **book (accounting) equity**, **regulatory capital**, and **economic capital** in terms of core question answered, determination method, and primary audience.
- Analyze the risks a bank faces if it relies solely on standardized Basel regulatory minimums rather than an internal economic capital model.

**Confidence Level and Target Credit Rating**
- Explain the link between a bank's target external credit rating (such as AA versus BBB), its implied one-year insolvency probability, and the confidence level $\alpha$ used to compute economic capital.
- Describe the shape of the relationship between target credit rating and required economic capital, and analyze the board-level trade-off involving **wholesale borrowing costs**, capital availability, **share buybacks**, and solvency exposure.
- **Worked Example — Economic Capital for Two Target Credit Ratings:** A bank is deciding between targeting a AA credit rating ($\alpha = 99.97\%$) or a BBB credit rating ($\alpha = 99.8\%$) for the exact same underlying loan portfolio. Historical and modelled data for this portfolio show an expected annual loss of $1.2\%$ of loans, a one-year $99.97\%$ VaR of $5.5\%$, and a one-year $99.8\%$ VaR of $3.8\%$. Calculate the economic capital required under each target rating and quantify the relative capital difference.

**Top-Down vs. Bottom-Up Measurement Approaches**
- Contrast the **top-down approach** (including the mechanism of **Merton's structural model**) and the **bottom-up approach** (including the working role of **copulas**) for estimating enterprise economic capital, evaluating which dominates banking practice and why.

**Categorizing Bank Risks: Regulatory vs. Economic Scope**
- Define and classify **credit risk**, **market risk**, **operational risk**, and **business risk** according to whether they carry mandatory Basel regulatory capital charges versus optional internal economic capital estimates.
- Specify which sub-risks (among **model risk**, **legal risk**, **strategic risk**, and **reputational risk**) regulators include in versus exclude from the definition of operational risk.

**The Dual Governance Purpose of Economic Capital**
- Explain the two core governance purposes of economic capital: disciplining risk-taking (including managerial responses—such as exposure reduction, portfolio **hedges**, or capital approval—after stress-test budget breaches) and benchmarking performance and capital adequacy (including how risk committees respond when internal economic capital exceeds regulatory capital).

### Loss Distribution Modelling
**Standardizing Distinct Risk Profiles**
- Explain why banks construct separate loss distributions for distinct risk types and identify the two shared coordinates standardized prior to enterprise aggregation.

**Market Risk Economic Capital**
- Define trading desk **P&L**, state the scaling equation converting daily market volatility to a one-year horizon, identify the underlying statistical assumption and theorem, and name the empirical parametric distribution (with its shape characteristics) that fits market risk losses well.
- **Worked Example — Scaling Daily Volatility to One-Year Market Risk Economic Capital:** A trading desk's daily P&L exhibits a standard deviation of $\$5\text{ million}$. Assuming daily gains and losses are independent and identically distributed over $252$ business days per year and follow an approximately normal annual distribution, calculate the desk's one-year $99.8\%$ VaR (where the normal quantile is $z_{0.998} = 2.88$).

**Credit Risk Economic Capital**
- Distinguish the **banking book** from the **trading book** and explain why **default clustering** shapes the portfolio credit loss distribution the way it does.
- Compare **CreditMetrics** and **CreditRisk+** in terms of loss events modelled and underlying modelling paradigm.
- Explain why **Monte Carlo simulation** is typically required to generate a banking-book credit loss distribution.
- Contrast **unconditional (through-the-cycle)** and **conditional (point-in-time)** credit risk models and analyze how macroeconomic stress affects conditional capital estimates.

**Operational and Business Risk Economic Capital**
- Describe the three modelling ingredients combined under the **Advanced Measurement Approach (AMA)** for operational risk—historical loss data, **scenario analysis**, and **Extreme Value Theory (EVT)**—and state how operational economic capital typically relates to operational regulatory capital.
- Characterize the empirical loss pattern of operational risk (and the effect of rare outliers on sample moments) and explain why **business risk** estimation remains largely subjective.

**Characterizing Loss Distributions by Statistical Moments**
- Distinguish between **raw kurtosis** and **excess kurtosis**, and compare **market risk**, **credit risk**, and **operational risk** across distribution shape, second moment (standard deviation), third moment (skewness), fourth moment (kurtosis), and primary modelling approach.
- **Worked Example — Comparing Loss Distribution Shapes Across 10 Years of Internal Data:** A bank reviews ten years of internal loss history across its market, credit, and operational risk books. Describe the empirical pattern expected for each risk type and explain why a single generic normal model fails across all three.

**Relative Importance and Cross-Risk Interactions**
- Identify which risk category dominates commercial lending, retail lending, derivatives, trading, investment banking, and **asset management** (explaining the structural reason behind asset management's primary risk exposure).
- Explain three cross-risk interaction mechanisms that challenge naive independence assumptions: (1) credit and market risk in derivatives (including replacement cost and **wrong-way risk**), (2) **market illiquidity** and market risk (including fire-sale spirals and the **LTCM** historical case), and (3) operational and market risk in unauthorized trading or unmonitored errors.

### Capital Aggregation and Allocation Across Business Units
**The Enterprise Aggregation Problem and Diversification Benefit**
- Define the enterprise **diversification benefit** and state the theoretical correlation-based upper bound and quadratic-aggregation independence bound on total enterprise economic capital (noting the conceptual caveat for negative correlations).

**Four Enterprise Capital Aggregation Methods**
- Compare **simple summation** (including its regulatory role under the Basel Committee), the **normal distribution approach**, the **copula approach**, and the **hybrid approach** in terms of mathematical mechanism, directional estimation bias relative to true required capital (citing **Rosenberg and Schuermann**), and practical trade-offs.
- State the **Hybrid Aggregation Formula**, identify every symbol, and analyze its accuracy relative to exact normal aggregation and multidimensional copula models for both normal and skewed/fat-tailed distributions.

**Real-World Case Study: Deutsche Bank's Economic Capital (2013)**
- Explain how Deutsche Bank organized its **2013** disclosed economic capital across credit risk, market risk, operational risk, diversification benefit, and business risk (specifically noting its diversification assumption for business risk).
- Define **Core Tier 1 capital** and describe the capital-adequacy conclusion drawn by comparing Deutsche Bank's actual Core Tier 1 capital against its total internal economic capital.

**Allocating Diversified Capital Back to Business Units**
- State the formulas for **simple proportional allocation** and **scaled incremental (component) allocation** and explain the theoretical foundation linking component allocation to **Euler's theorem** for positively homogeneous functions.
- Analyze how the sum of discrete "with-and-without" incremental impacts compares to total diversified enterprise economic capital, why rescaling is required, and how proportional versus incremental allocation affects managerial incentives, reported RAROC, and competitive pricing.
- **Worked Example — Allocating Diversified Capital Across Three Business Units:** A bank consists of three business units with standalone economic capitals of $\$80\text{ million}$ (Unit 1), $\$120\text{ million}$ (Unit 2), and $\$60\text{ million}$ (Unit 3). After accounting for imperfect correlation across divisions, the bank's actual diversified enterprise economic capital is $\$180\text{ million}$. (1) Calculate the diversification benefit and the simple proportional capital allocation for each unit. (2) Suppose removing each unit individually reduces enterprise economic capital by $\$40\text{ million}$ (Unit 1), $\$90\text{ million}$ (Unit 2), and $\$20\text{ million}$ (Unit 3). Calculate the scaled incremental capital allocation for each unit. (3) If Unit 2 generates $\$10\text{ million}$ in annual expected profit, compare its reported RAROC under both allocation methods.

**Misconceptions and the Eight-Step Implementation Framework**
- Critically evaluate four common analyst claims about enterprise capital aggregation and allocation: (1) total capital equals the simple sum of individual risks, (2) capital allocation is purely a mechanical math exercise, (3) high standalone capital guarantees high allocated capital, and (4) normal aggregation is superior to simple summation.
- Outline the disciplined eight-step framework for implementing an enterprise economic capital allocation program, including why correlation assumptions must be audited and stress-tested.

## 13.3 Applied Lab: RAROC-Based Decisions with Borrower Repricing Acceptance

### Lab Setup, Data, and Loan-Level RAROC Mechanics
- Define **repricing**, **refinancing**, **attrition**, **price elasticity**, and **adverse selection**, and explain why pure static accounting RAROC is insufficient when repricing live loans.
- Identify the lending segments, the two families of features (credit/pricing inputs, including **regulatory risk weights**, versus behavioral/relationship features), and the three fixed institutional parameters used in the Week 13 repricing lab.
- Write out the full step-by-step loan-level accounting pipeline mapping a candidate percentage spread $s$ to **Risk-Weighted Exposure (RWE)**, economic capital proxy, expected loss, revenue, funding cost, operating cost, **Risk-Adjusted Income (RAI)**, and $\text{RAROC}(s)$, explaining how current and repriced RAROC are computed.

### Predicting Repricing Acceptance with Logistic Regression
- Outline the supervised classification workflow used to estimate borrower repricing acceptance probability (splitting strategy, model choice, feature inputs, target flag, and evaluation metric).
- Predict and explain the directional impact (and relative odds-multiplier intuition) of relationship tenure, number of products held, competitor rate gap, and proposed spread increase on repricing acceptance probability, linking the competitor rate gap to **adverse selection**.

### Acceptance-Weighted Expected RAROC and Policy Comparison
**Expected-Value Formulation and Competing Policies**
- Define **runoff** and state the formula for **acceptance-weighted expected RAROC**, identifying every variable.
- Contrast the **naive repricing policy** against the **acceptance-aware repricing policy** on sub-hurdle loans, state the decision inequality defining realistic policy gain, and explain how ignoring acceptance risk gives rise to **attrition value leakage** across the portfolio results.

**Diagnostic Takeaways and Runoff Sensitivity**
- Derive the loan-specific break-even acceptance probability $\hat{p}^*$ from the acceptance-aware decision rule and evaluate whether a single rigid acceptance-probability cutoff can govern repricing decisions across all sub-hurdle loans.
- Analyze how shifting the runoff RAROC assumption affects expected repricing RAROC, each loan's break-even acceptance probability, policy selectivity, and the balance between rate hikes versus retention or non-price risk mitigants (accounting for lost cross-sell income, **deposit runoff**, and reputational spillovers).
- Synthesize how Week 13's framework—**risk-based pricing**, **RAROC**, **economic capital**, and **behavioral repricing acceptance**—closes the loop with **Week 1's four core lending variables** (product, quantum, pricing, tenure), the single-rupee journey, credit risk measurement, portfolio tail modelling, and Basel regulation.
