# 5.1 Risk in Investment Decisions and the Limitations of Static NPV

Week 4 established the deterministic capital budgeting engine: isolating incremental after-tax cash flows, computing Net Present Value ($\text{NPV}$) and Internal Rate of Return ($\text{IRR}$), and running deterministic sensitivity and scenario checks. However, static $\text{NPV}$ embeds **two rigid fictions**: (1) an uncertain multi-year future can be collapsed into a single point estimate, and (2) management is passive after committing capital on Day 0 ("now-or-never").

Section 5.1 diagnoses how static $\text{NPV}$ fails under uncertainty and why classical risk adjustments remain incomplete. Section 5.2 resolves the first fiction via **Monte Carlo simulation** (an engine revisited at whole-firm scale in Week 11). Sections 5.3–5.4 resolve the second fiction via **decision trees, Expected Monetary Value ($\text{EMV}$), and staged investments**. Section 5.5 integrates these tools into capital-allocation governance and identifies the constant-discount-rate flaw that motivates **Week 6 (Real Options Valuation)**. Section 5.6 specifies the Excel implementation architecture.

For **NovaTech Ltd**, Project A (a proposed Rs 1,000 crore plant) yields a static base-case $\text{NPV}$ of Rs 140.25 crore at a $12\%$ **hurdle rate** (the minimum annual return required by NovaTech's debt and equity providers). Yet static $\text{NPV} > 0$ provides zero answer to the core board risk question: *"What is the exact probability of losing money?"*

## Refresher: Project A Base-Case Cash Flow Architecture

Project appraisal discounts **incremental after-tax cash flows** rather than accrual **accounting profits**. Recall the two distinct uses of capital at Year 0: **capital expenditure ($\text{CapEx}$)** buys long-lived physical assets, whereas **working capital** funds inventory and unpaid customer receivables (net of supplier payables) and is recovered tax-free at project termination.

Operating cash flow bridges from sales through **$\text{EBITDA}$** (*Earnings Before Interest, Taxes, Depreciation, and Amortization*, with $\text{EBITDA}$ margin $m_{\text{EBITDA}}$), deducts **cannibalization** (lost operating profit on existing product lines), and accounts for **depreciation**. Under **straight-line depreciation**, upfront CapEx is written off evenly across useful life *(distinct from loan amortization, the cash repayment of debt principal, and intangible amortization)*. Although depreciation $D$ is non-cash, tax authorities allow deducting $D$ from $\text{EBITDA}$ to compute taxable **$\text{EBIT}$** ($\text{EBITDA} - D$), lowering cash taxes via the **depreciation tax shield**.

> [!abstract] Definition: After-Tax Operating Cash Flow and Depreciation Tax Shield
> For year $t$ with incremental revenue $R_t$, $\text{EBITDA}$ margin $m_{\text{EBITDA}}$, annual cannibalization $C$, annual depreciation $D$, and corporate tax rate $t$:
> $$
> \text{EBITDA}_t = R_t \cdot m_{\text{EBITDA}} - C
> $$
> $$
> \text{Depreciation Tax Shield}_t = D \cdot t
> $$
> $$
> \text{After-Tax Cash Flow}_t = \text{EBITDA}_t (1 - t) + D \cdot t + \text{Recoveries}_t - \text{Outlay}_t
> $$

Here, $\text{EBITDA}_t(1 - t)$ is after-tax operating cash profit absent depreciation, $D \cdot t$ is the annual tax saving from depreciation, $\text{Recoveries}_t$ captures terminal working-capital release and **after-tax salvage value**, and $\text{Outlay}_t$ deducts capital investments in the year paid. For example, comparing two firms with $\text{EBITDA} = \text{Rs } 100\text{ crore}$, zero interest, and $t = 30\%$: Firm 1 ($D = 0$) pays Rs 30 crore tax and retains Rs 70 crore; Firm 2 ($D = \text{Rs } 25\text{ crore}$) has $\text{EBIT} = \text{Rs } 75\text{ crore}$, pays $0.30 \times 75 = \text{Rs } 22.5\text{ crore}$ tax, and retains Rs 77.5 crore—an extra $\text{Rs } 7.5\text{ crore} = D \cdot t$.

Applying this engine to NovaTech's **Project A** (Rs 1,000 crore Year 0 outlay $=$ Rs 900 cr plant CapEx $+$ Rs 100 cr working capital; $m_{\text{EBITDA}} = 20\%$; $C = \text{Rs } 40\text{ cr/yr}$; $D = 900/5 = \text{Rs } 180\text{ cr/yr}$; $t = 25\% \implies D \cdot t = \text{Rs } 45\text{ cr/yr}$; Year 5 recoveries $= \text{Rs } 175\text{ cr}$ [$100$ WC $+$ $75$ after-tax salvage]; $r = 12\%$) gives:

| Line Item (Rs crore) | Year 0 | Year 1 | Year 2 | Year 3 | Year 4 | Year 5 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| Incremental Revenue ($R_t$) | — | 1,300 | 1,700 | 2,000 | 2,100 | 2,300 |
| Incremental $\text{EBITDA}$ ($0.20 R_t - 40$) | — | 220 | 300 | 360 | 380 | 420 |
| After-Tax Operating Cash ($\text{EBITDA} \times 0.75$) | — | 165 | 225 | 270 | 285 | 315 |
| Depreciation Tax Shield ($180 \times 0.25$) | — | 45 | 45 | 45 | 45 | 45 |
| Year 5 Recoveries / Year 0 Outlay | $-1,000$ | — | — | — | — | 175 |
| **After-Tax Cash Flow ($CF_t$)** | **$-1,000$** | **210** | **270** | **315** | **330** | **535** |
| Discount Factor $1 / (1.12)^t$ | 1.0000 | 0.8929 | 0.7972 | 0.7118 | 0.6355 | 0.5674 |
| **Present Value ($PV_t$)** | **$-1,000.00$** | **187.50** | **215.24** | **224.21** | **209.72** | **303.57** |

Summing present values yields static base-case $\text{NPV} = \text{Rs } 140.25\text{ crore}$ ($\approx \text{Rs } 140\text{ crore}$), valid only if every input matches its base point estimate exactly.

## The Three Doors of Risk in Capital Budgeting

In decision theory, **risk** refers to random outcomes with estimable probability distributions, whereas **uncertainty** refers to unknowns lacking reliable probability assignments. Moreover, finance overloads **risk** in two directions: quantitative models frequently measure **two-sided dispersion** (standard deviation $\sigma$), whereas corporate boards focus on **downside risk**—loss probability $P(\text{NPV} < 0)$ and left-tail severity (such as **Value at Risk [$\text{VaR}$]** tail quantiles). Both dimensions must be tracked explicitly.

Uncertainty enters the valuation equation through **three distinct channels**:

$$
\text{NPV} = -I_0 + \sum_{t=1}^{T} \frac{CF_t}{(1 + r)^t}
$$

1. **Forecast Risk (Numerator & $I_0$):** Projected revenues, margins, cannibalization, and upfront outlays are estimates. For Project A, a $\pm 10\%$ demand shift swings $\text{NPV}$ by $\pm \text{Rs } 97\text{ crore}$, and construction cost swings shift $I_0$ by $\pm \text{Rs } 200\text{ crore}$.
2. **Discount Rate Risk (Denominator $r$):** The hurdle rate $r$ reflects the project's **cost of capital**, viewed through two equivalent lenses:
   - *Capital Structure Cost:* Weighted cost of **debt** (contractual interest on loans/bonds) and **equity** (higher required return on residual risk). E.g., $75\%$ debt at $12\%$ and $25\%$ equity at $15\%$ yields $r = 0.75(12\%) + 0.25(15\%) = 12.75\%$.
   - *Risk-Free Rate Plus Risk Premium:* A default-free benchmark (e.g., 1-year Government of India bond at $\sim 6.14\%$) plus a project-specific **risk premium** (analogous to higher deposit yields at smaller banks [$8.5\%$ vs. $7\%$ at SBI] or steeper hurdle rates for an untested startup device versus a successor iPhone).

   Because $(1 + r)^t$ compounds across $t$, small shifts in $r$ cause disproportionate valuation swings: $\$100$ in Years 1–3 drops from $(\$89.29, \$79.72, \$71.18)$ at $12\%$ to $(\$87.72, \$76.95, \$67.50)$ at $14\%$, and a $+2\text{ pp}$ rise in $r$ cuts Project A's $\text{NPV}$ by **Rs 130 crore**.
3. **Timing Risk (Exponent $t$):** Construction or ramp-up delays impose a **double penalty**: increasing exponent $t$ compounds discounting erosion while pushing cash flows into horizons with wider forecast errors.

Collapsing random inputs into averages triggers the **Flaw of Averages**: whenever the payoff $f(X)$ is nonlinear (e.g., capacity constraints or staged bailout options), **Jensen's Inequality** guarantees:

$$
E[f(X)] \neq f(E[X])
$$

Consider a plant breaking even at $100$ units with a hard capacity cap at $110$ units, facing equal $50\%$ chances of $140$ or $60$ unit demand. Evaluated at average demand ($100$), static profit is $0$; in reality, upside is capped at $+10$ units while downside absorbs the full $-40$-unit shortfall, making true expected profit strictly negative. Furthermore, even when $f(X)$ is linear, substituting input **modes** (most likely estimates) rather than **means** biases $\text{NPV}$ whenever input distributions are skewed.

> [!warning] The Danger of Compressing Risk into a Point Estimate
> Project A's static pessimistic-to-optimistic $\text{NPV}$ spans $-\text{Rs } 16\text{ crore}$ to $+\text{Rs } 313\text{ crore}$ (**Rs 329 crore** range), yet a point estimate hides whether $-\text{Rs } 16\text{ crore}$ is a $1\%$ tail event or a $30\%$ hazard.

## Why the Standard NPV Decision Rule Fails: Project A vs. Project B

> [!example] Example: Comparing Two Positive-NPV Projects at NovaTech
> At a $12\%$ hurdle rate, NovaTech evaluates:
> - **Project A (New Manufacturing Plant):** Base-case $\text{NPV} = \text{Rs } 140\text{ crore}$; scenario range $-\text{Rs } 16\text{ crore}$ (pessimistic) to $+\text{Rs } 313\text{ crore}$ (optimistic).
> - **Project B (Automation Retrofit):** Base-case $\text{NPV} = \text{Rs } 108\text{ crore}$; worst-case $\text{NPV} = +\text{Rs } 86\text{ crore}$; total scenario span $= \text{Rs } 46\text{ crore}$.
>
> Compare both proposals under the standard $\text{NPV}$ rule versus a risk-aware framework.

**Solution:**
Project B's optimistic best case is $86 + 46 = +\text{Rs } 132\text{ crore}$. Comparing both distributions:

| Metric | Project A (New Plant) | Project B (Automation Retrofit) |
| :--- | :---: | :---: |
| Base-Case $\text{NPV}$ | Rs 140 crore | Rs 108 crore |
| Pessimistic (Worst-Case) $\text{NPV}$ | $-\text{Rs } 16\text{ crore}$ | $+\text{Rs } 86\text{ crore}$ |
| Optimistic (Best-Case) $\text{NPV}$ | $+\text{Rs } 313\text{ crore}$ | $+\text{Rs } 132\text{ crore}$ |
| Outcome Span ($\text{Max} - \text{Min}$) | Rs 329 crore | Rs 46 crore |
| Downside Loss Exposure | Yes (loses Rs 16 crore) | None (always positive) |

Under the classical rule, Project A ranks higher ($\text{Rs } 140\text{ cr} > \text{Rs } 108\text{ cr}$). Under a risk-aware lens, Project A's outcome span is $>7\times$ wider and exposes NovaTech to capital destruction ($-\text{Rs } 16\text{ cr}$), whereas Project B provides complete **downside protection** ($+\text{Rs } 86\text{ cr}$ minimum). Static base-case $\text{NPV}$ omits this risk-return trade-off. $\blacksquare$

## Traditional Risk Adjustments and Why They Remain Incomplete

Three classical stress-testing and risk-adjustment methods partially address uncertainty:
1. **Sensitivity and Scenario Analysis:** *Sensitivity analysis* perturbs **one deterministic input at a time** (plotted as a **tornado diagram**, sorting bars from widest to narrowest $\text{NPV}$ swing). *Scenario analysis* shifts **several inputs simultaneously** across discrete **Worst**, **Base**, and **Best** cases calibrated from historical operating ranges without formal probabilities. On Project A:
   - **Base Case:** Outlay Rs 1,000 cr, revenues Rs 1,300–2,300 cr $\implies \text{NPV} = +\text{Rs } 140.2\text{ cr}$.
   - **Worst Case:** Outlay Rs 1,100 cr, revenues $[1200, 1500, 1900, 2000, 2100]$ cr $\implies \text{NPV} = -\text{Rs } 34.3\text{ cr}$.
   - **Best Case:** Outlay Rs 950 cr, revenues $[1400, 1800, 2100, 2250, 2500]$ cr $\implies \text{NPV} = +\text{Rs } 257.6\text{ cr}$.
   *Limitation:* Tests only three discrete combinations with zero probability weights.
2. **Risk-Adjusted Discount Rate ($\text{RADR}$):** Adds a subjective risk surcharge to $r$ in the denominator. Raising $r$ compounds risk exponentially over time, mispricing projects whose primary hazard is front-loaded (e.g., Year 0 CapEx overrun or Year 1 launch failure).
3. **Certainty Equivalent ($\text{CE}$) Approach:** Shrinks each risky numerator cash flow $CF_t$ to its guaranteed equivalent and discounts at the **risk-free rate** $r_f$.

> [!note] Why RADR and Certainty Equivalents Are Still Not Enough
> Both $\text{RADR}$ and $\text{CE}$ remain confined to Fiction #1: they rely on subjective parameter adjustments, fail to model joint interacting drivers, and output only a single adjusted point estimate without quantifying $P(\text{NPV} < 0)$.

Quantifying the exact probability distribution of project outcomes requires replacing discrete deterministic scenarios with **Monte Carlo simulation** (Section 5.2).

---

# 5.2 Monte Carlo Simulation for Project Risk Analysis

**Monte Carlo simulation** resolves Fiction #1 by sampling uncertain drivers simultaneously from continuous probability distributions across $N = 1,000$ to $10,000$ independent trials, generating an empirical distribution of $\text{NPV}$ (an engine scaled to corporate valuation in **Week 11**).

## The Five-Step Monte Carlo Simulation Framework

> [!theorem] Five-Step Monte Carlo Simulation Process
> 1. **Build the Base Model:** Construct the deterministic cash flow model (Project A at $r = 12\%$).
> 2. **Identify Uncertain Inputs:** Isolate high-impact drivers via tornado sensitivity (for Project A: **revenue factor**, **initial capital outlay**, and **annual cannibalization**), keeping structural/statutory parameters (tax rate, depreciation rule, hurdle rate) fixed.
> 3. **Assign Probability Distributions:** Map domain expert estimates into parametric probability distributions.
> 4. **Run the Simulation Engine:** For each trial $i = 1, \dots, N$, draw uniform random variables $u \sim U(0, 1)$, transform via each input's **inverse cumulative distribution function (inverse CDF)**, evaluate the cash flow model, and record $\text{NPV}_i$.
> 5. **Read and Communicate the Output:** Summarize trials via **histogram** and **CDF**, reporting mean $\text{NPV}$, median $\text{NPV}$, standard deviation $\sigma$, tail percentiles ($P_{10}$, $P_{90}$), **probability of loss** $P(\text{NPV} < 0)$, and base-case percentile rank.

**Distribution Selection and Input Correlation:**
- **Distribution Matching:** Use **Normal** for symmetric unbounded fluctuations (e.g., mature unit-price noise); **Lognormal** for strictly positive, right-skewed drivers (commodity prices, CapEx overruns); **Uniform** when only lower/upper bounds are known with flat prior ignorance; and **Triangular** or smoother beta-based **PERT** distributions when experts specify minimum, mode, and maximum.
- **Correlation:** Although baseline Step 4 samples inputs independently, real drivers often co-move (e.g., stagflation causing CapEx overruns alongside weak demand, or higher sales increasing cannibalization). Ignoring negative demand–cost correlations understates tail loss probability $P(\text{NPV} < 0)$; correlated draws use correlation matrices or copulas.

## The Triangular Distribution: Workhorse of Project Appraisal

The **triangular distribution** is standard in project finance because operational experts readily estimate three intuitive values—worst plausible case, most likely guess, and best plausible case—and it naturally models **asymmetry (skewness)**.

> [!abstract] Definition: Triangular Distribution and Inverse Transform Sampling
> A random variable $X \sim \text{Triangular}(a, m, b)$ is parameterized by minimum $a$, mode $m$, and maximum $b$ ($a \le m \le b$).
>
> **Expected Value (Mean):**
> $$
> E[X] = \frac{a + m + b}{3}
> $$
>
> **Inverse CDF (Simulation Draw Formula):** Given $u \sim U(0, 1)$ and mode threshold $F(m) = \dfrac{m - a}{b - a}$:
> $$
> X(u) = \begin{cases}
> a + \sqrt{u(b - a)(m - a)}, & \text{if } u < \dfrac{m - a}{b - a} \\[10pt]
> b - \sqrt{(1 - u)(b - a)(b - m)}, & \text{if } u \ge \dfrac{m - a}{b - a}
> \end{cases}
> $$

Under symmetry ($m - a = b - m$), $E[X] = m$. Under skewness, $E[X]$ shifts toward the longer tail—falling on the unfavorable side of $m$ whenever downside risks exceed upside potential.

## Worked Case: Simulating NovaTech's Project A

> [!example] Example: NovaTech Project A — Input Asymmetry and Expected NPV Reconciliation
> Triangular ranges for Project A (holding $m_{\text{EBITDA}} = 20\%$, $D = \text{Rs } 180\text{ cr/yr}$, $t = 25\%$, Year 5 recoveries $= \text{Rs } 175\text{ cr}$, $r = 12\%$, base revenues $[1300, 1700, 2000, 2100, 2300]$ Rs cr, base-case $\text{NPV} = \text{Rs } 140.25\text{ cr}$):
> 1. **Revenue Factor ($\times$ base forecast):** $a = 0.75$, $m = 1.00$, $b = 1.15$.
> 2. **Initial Capital Outlay (Rs crore):** $a = 950$, $m = 1,000$, $b = 1,200$.
> 3. **Annual Cannibalization (Rs crore/year):** $a = 20$, $m = 40$, $b = 80$.
>
> **(a)** Compute $E[X]$ for each input and identify skewness direction.
> **(b)** Analytically decompose the gap between static base-case $\text{NPV}$ ($\text{Rs } 140.25\text{ cr}$) and expected $\text{NPV}$, and compare against the 10,000-trial simulation mean.

**Solution:**

**(a) Expected Values of Triangular Inputs:**
$$
\begin{aligned}
E[\text{Revenue Factor}] &= \frac{0.75 + 1.00 + 1.15}{3} = \frac{2.90}{3} \approx 0.9667 \\[6pt]
E[\text{Initial Outlay}] &= \frac{950 + 1,000 + 1,200}{3} = \frac{3,150}{3} = \text{Rs } 1,050\text{ crore} \\[6pt]
E[\text{Cannibalization}] &= \frac{20 + 40 + 80}{3} = \frac{140}{3} \approx \text{Rs } 46.67\text{ crore/year}
\end{aligned}
$$

| Uncertain Input | Min ($a$) | Mode / Base ($m$) | Max ($b$) | Expected Value ($E[X]$) | Shift vs. Base Case |
| :--- | :---: | :---: | :---: | :---: | :--- |
| Revenue Factor | 0.75 | 1.00 | 1.15 | 0.9667 | $-3.33\%$ (left-skewed, worse) |
| Initial Outlay (Rs cr) | 950 | 1,000 | 1,200 | 1,050.0 | $+\text{Rs } 50\text{ cr}$ (right-skewed, worse) |
| Cannibalization (Rs cr/yr) | 20 | 40 | 80 | 46.67 | $+\text{Rs } 6.67\text{ cr/yr}$ (right-skewed, worse) |

In all three inputs, the base-case mode lies closer to the favorable boundary, pulling every true mean strictly below/worse than its mode.

**(b) Analytical Decomposition vs. Simulation Mean:**
Because this all-in static $\text{NPV}$ function is linear in the three stochastic drivers, $E[\text{NPV}(X)] = \text{NPV}(E[X])$. Decomposing the shift from $\text{NPV}(m) = 140.25$ to $\text{NPV}(E[X])$:
1. **Lower Expected Revenue Factor ($0.9667$ vs. $1.00$):** Discounting base revenues at $12\%$ gives $PV(\text{Revenue}) = \text{Rs } 6,579.17\text{ crore}$. Multiplying by $m_{\text{EBITDA}} = 0.20$ and $(1 - t) = 0.75$ yields after-tax revenue $PV = 6,579.17 \times 0.15 = \text{Rs } 986.88\text{ crore}$. A $3.333\%$ ($1/30$) drop reduces expected $\text{NPV}$ by $986.88 / 30 = \text{Rs } 32.90\text{ crore}$.
2. **Higher Expected Outlay (Rs 1,050 vs. Rs 1,000 cr):** Occurs at Year 0, reducing $\text{NPV}$ by **Rs 50.00 crore**.
3. **Higher Expected Cannibalization (Rs 46.67 vs. Rs 40 cr/yr):** Extra Rs $6.6667$ cr/yr pre-tax costs $6.6667 \times 0.75 = \text{Rs } 5.00\text{ cr/yr}$ after tax. Multiplying by the 5-year $12\%$ **annuity factor** ($\sum_{t=1}^5 1.12^{-t} = 3.6048$) reduces $\text{NPV}$ by $5.00 \times 3.6048 = \text{Rs } 18.02\text{ crore}$.

Summing all three shifts:
$$
\begin{aligned}
E[\text{NPV}] &\approx 140.25 - 32.90 - 50.00 - 18.02 \\
&= \text{Rs } 39.33\text{ crore} \approx \text{Rs } 39\text{ crore}
\end{aligned}
$$
In execution, the 10,000-trial simulation produces mean $\text{NPV} = \text{Rs } 38\text{ crore}$ (and the 1,000-trial lab yields $\text{Rs } 39\text{ crore}$), confirming the analytical reconciliation. $\blacksquare$

## Reading the Simulation Output: Distribution Shape and Key Risk Metrics

Project A's 10,000-trial output forms a **negatively (left-) skewed** distribution spanning roughly $-\text{Rs } 330$–$338\text{ crore}$ to $+\text{Rs } 362\text{ crore}$, with heavy left-tail density pulling the arithmetic mean below the median ($P_{50}$). Analysts pair the **histogram** (bin frequencies) with the **cumulative distribution function (CDF)** (reading percentiles $P_5$, $P_{10}$, $P_{50}$, $P_{90}$ and $P(\text{NPV} < 0)$ directly off the vertical axis):

| Summary Metric | Project A (10,000 Trials) | Interpretation |
| :--- | :---: | :--- |
| **Mean (Expected) $\text{NPV}$** | Rs 38 crore ($\approx$ Rs 39 cr analytical) | Positive expected value, but $> \text{Rs } 100\text{ cr}$ below static plan |
| **Standard Deviation ($\sigma$)** | Rs 104 crore ($107.2$ cr in 1,000-trial run) | $\approx 3\times$ mean; high two-sided dispersion |
| **10th Percentile ($P_{10}$)** | $-\text{Rs } 101\text{ crore}$ | $10\%$ probability of loss exceeding Rs 101 crore ($\text{VaR}$-style tail metric) |
| **90th Percentile ($P_{90}$)** | $+\text{Rs } 172\text{ crore}$ | $10\%$ probability of exceeding Rs 172 crore; $[P_{10}, P_{90}]$ covers middle $80\%$ |
| **Probability of Loss, $P(\text{NPV} < 0)$** | **$35\%$** ($35.1\%$ in 1,000-trial run) | Roughly **1-in-3 chance** of value destruction |
| **Percentile of Base Case (Rs 140.2 cr)** | **82nd percentile** | Only **$18\%$ chance** of reaching or beating the static base case |

Grouping the 1,000-trial run into Rs 50 crore bins ($-\text{Rs } 350\text{ cr}$ to $+\text{Rs } 400\text{ cr}$) peaks at $+\text{Rs } 50\text{--}100\text{ cr}$ ($181$ trials, $18.1\%$) and $\text{Rs } 0\text{--}50\text{ cr}$ ($169$ trials, $16.9\%$), with $133$ trials ($13.3\%$) in $-\text{Rs } 50\text{--}0\text{ cr}$, $\approx 12\%$ in $-\text{Rs } 100\text{ to }-50\text{ cr}$, and negative bins summing to $351/1,000 = 35.1\% = P(\text{NPV} < 0)$. A **simulation tornado (rank-correlation sensitivity) chart** correlates each simulated input column with output $\text{NPV}$ to rank variance contribution.

> [!warning] Common Misconception: "Mean NPV Must Equal Base-Case NPV"
> Randomness alone does not reduce expected $\text{NPV}$ (symmetric inputs in a linear model preserve $E[\text{NPV}] = \text{Base NPV}$). The Rs 102 crore drop to Rs 38 crore is driven strictly by **downside skewness** inside expert estimates; the static base case implicitly assumed simultaneous realization of every favorable mode (82nd percentile).

> [!note] What Simulation Does—and Does Not—Guarantee
> Simulation does not eliminate uncertainty or guarantee returns. Project finance teams calibrate historically grounded ranges, and analysts quantify the resulting joint loss/gain distribution for risk-aware decisions.

Monte Carlo simulation quantifies the risk of a rigid upfront commitment, yet leaves **Fiction #2** intact—assuming management cannot adapt mid-course. Sections 5.3 and 5.4 model sequential adaptive decisions via decision trees.

---

# 5.3 Sequential Decisions, Decision Trees, and Expected Monetary Value (EMV)

Unlike indivisible outlays (e.g., paying a fixed Rs 25 lakh IIM Ahmedabad tuition regardless of future hiring markets), capital projects can frequently be executed via **staged commitment** (**phase-gate funding**)—analogous to venture tranche financing—investing in a pilot or half-scale line, observing Year 1 demand, and conditioning subsequent capital on realized outcomes. **Decision trees** model alternating choices and random outcomes as a sequential game.

## Probability States and Expected Monetary Value (EMV)

An **outcome** is a realized payoff, whereas a **state** describes the economic environment (*Strong* or *Weak Demand*). States $i \in \{1, \dots, k\}$ must be **mutually exclusive** and **collectively exhaustive**, with probabilities $p_i \in [0, 1]$ satisfying $\sum_{i=1}^k p_i = 1$.

> [!abstract] Definition: Expected Monetary Value (EMV)
> The **Expected Monetary Value ($\text{EMV}$)** of a prospect with $k$ mutually exclusive, collectively exhaustive states (probabilities $p_1, \dots, p_k$, payoffs $V_1, \dots, V_k$) is:
> $$
> \text{EMV} = \sum_{i=1}^{k} p_i V_i
> $$
> For two states ($p$ for payoff $V_1$ and $1 - p$ for payoff $V_2$):
> $$
> \text{EMV} = p V_1 + (1 - p) V_2
> $$

$\text{EMV}$ represents a long-run expected average across repeated identical trials; in a single one-shot plant build, the firm realizes one specific state rather than the weighted average.

> [!warning] Theoretical Limitation of EMV: Risk Neutrality vs. Risk Aversion
> $\text{EMV}$ assumes **risk neutrality**, valuing a guaranteed Rs 121 crore identically to a $60/40$ gamble yielding $+\text{Rs } 239\text{ crore}$ or $-\text{Rs } 57\text{ crore}$. Corporate boards are **risk averse** (sensitive to large losses and insolvency) and must always inspect downside loss probability and severity alongside $\text{EMV}$.

## Decision Tree Anatomy and Rollback (Backward Induction)

| Node Type | Symbol | Controlled By | Valuation Rule During Rollback |
| :--- | :---: | :--- | :--- |
| **Decision Node** | Square ($\square$) | Management | **Maximum Rule:** Select highest-value branch ($\max$); no probabilities assigned. |
| **Chance Node** | Circle ($\bigcirc$) | Market / Nature | **Expectation Rule:** Compute $\text{EMV} = \sum p_i V_i$. |
| **End (Terminal) Node** | Triangle ($\triangle$) | Resolved | Holds terminal path $\text{NPV}$ or cash flow. |

Tree evaluation uses **rollback (backward induction)**—standard dynamic programming / Bellman optimality working from future optimal actions back to Year 0.

> [!theorem] Fundamental Law of Decision Trees (Rollback / Backward Induction)
> 1. **Construction Direction:** Build the tree **forward** in time from **left to right** in chronological sequence.
> 2. **Valuation Direction:** Solve the tree **backward** from **right to left** via **rollback**, applying $\max$ at decision nodes ($\square$) and $\sum p_i V_i$ at chance nodes ($\bigcirc$).
> 3. **Time Value of Money Discipline:** Express every node in the **rupees of its own date**, subtract capital outlays in the year incurred, and **discount once by $(1 + r)$** across each one-year boundary.

## Worked Examples: Full-Build EMV, the Year-Mixing Trap, and Pilot Staging

> [!example] Example: Full-Plant Commitment EMV for NovaTech Project A
> NovaTech commits Rs 1,000 crore at Year 0 to build the full Project A plant immediately. Demand resolves into two states (payoffs stated in Year 0 rupees):
> - **Strong Demand ($p = 0.60$, revenues $+10\%$):** $\text{NPV} = +\text{Rs } 239\text{ crore}$ (exact: $+\text{Rs } 238.94\text{ crore}$).
> - **Weak Demand ($1 - p = 0.40$, revenues $-20\%$):** $\text{NPV} = -\text{Rs } 57\text{ crore}$ (exact: $-\text{Rs } 57.13\text{ crore}$).
>
> Compute $\text{EMV}$ of the full build and explain why it trails the static base-case $\text{NPV}$ of Rs 140.2 crore.

**Solution:**
Because both payoffs are already in Year 0 rupees:
$$
\begin{aligned}
\text{EMV}_{\text{full}} &= 0.60(239) + 0.40(-57) = 143.4 - 22.8 = \text{Rs } 120.6\text{ crore} \quad (\text{exact: Rs } 120.51\text{ crore})
\end{aligned}
$$
$\text{EMV}_{\text{full}}$ sits Rs 19.6 crore below the Rs 140.2 crore base case due to **downside asymmetry**: weak demand penalizes $\text{NPV}$ by Rs 197 crore ($140 - (-57)$) versus a Rs 99 crore upside gain ($239 - 140$), while exposing NovaTech to a $40\%$ chance of losing Rs 57 crore. $\blacksquare$

> [!example] Example: Avoiding the Year-Mixing Trap in Decision Tree Rollback
> A manager evaluates a Year 1 chance node with equiprobable ($50\%$ each) payoffs of Rs 800 crore and Rs 400 crore in Year 1 rupees, following a Rs 500 crore outlay at Year 0 ($r = 12\%$). The manager computes $0.5(800) + 0.5(400) - 500 = \text{Rs } 100\text{ crore}$. Identify the error and compute the true Year 0 $\text{NPV}$.

**Solution:**
Subtracting Year 0 rupees directly from Year 1 rupees commits the **year-mixing trap**. Evaluating the Year 1 node in Year 1 currency, discounting across the Year 1 $\to$ Year 0 boundary by $1.12$, and then subtracting the Year 0 outlay gives:
$$
\begin{aligned}
\text{EMV}_1 &= 0.50(800) + 0.50(400) = \text{Rs } 600\text{ crore (Year 1 rupees)} \\
PV_0 &= \frac{600}{1.12} = \text{Rs } 535.71\text{ crore (Year 0 rupees)} \\
\text{NPV}_0 &= 535.71 - 500 = \text{Rs } 35.71\text{ crore} \approx \text{Rs } 35.7\text{ crore}
\end{aligned}
$$
Failing to discount overstated value by $\text{Rs } 64.3\text{ crore}$. $\blacksquare$

Early experiments (pilot plants, market tests) generate **Value of Information** (early demand visibility before irreversible CapEx) which combines with adaptive choice to produce **Value of Flexibility** ($\text{Flexible Value} - \text{Static Value}$).

> [!example] Example: Illustrative Pilot-Stage Value of Flexibility (Module Opening Preview)
> Instead of an all-in Year 0 commitment ($\text{NPV} = \text{Rs } 140\text{ cr}$, $35\%$ loss risk), NovaTech spends Rs 100 crore on a pilot facility. At Year 1 (in present-value-equivalent terms):
> - $70\%$ probability of high demand $\implies$ expand, yielding downstream $\text{EMV} = \text{Rs } 420\text{ crore}$.
> - $30\%$ probability of low demand $\implies$ abandon and salvage Rs 50 crore.
>
> Compute the net $\text{EMV}$ of the pilot strategy and the implied Value of Flexibility.

**Solution:**
$$
\begin{aligned}
\text{EMV}_{\text{chance}} &= 0.70(420) + 0.30(50) = 294 + 15 = \text{Rs } 309\text{ crore} \\
\text{Net EMV}_{\text{pilot}} &= 309 - 100 = \text{Rs } 209\text{ crore} \\
\text{Value of Flexibility} &= 209 - 140 = \text{Rs } 69\text{ crore}
\end{aligned}
$$
By capturing upside expansion while truncating downside losses via salvage, staging makes the payoff **convex**, turning Jensen's Inequality into a positive value driver. *(In full multi-year cash flow models, Year 1 downstream values are explicitly discounted by $(1+r)^{-1}$ before subtracting Year 0 outlays, as executed in Section 5.4.)* $\blacksquare$

---

# 5.4 Valuing Staged Investments and Managerial Flexibility

To evaluate staging without present-value shortcuts, NovaTech tests committing Rs 500 crore at Year 0 for a **half-scale production line** (Rs 450 cr plant CapEx $+$ Rs 50 cr working capital), observing Year 1 demand, and choosing at Year 1 whether to **expand**, **hold**, or **abandon**. This quantifies the trade-off between the **opportunity cost of waiting** (forfeiting Year 1 second-line inflows in a boom) and **downside protection** (avoiding over-investment in a slump).

## Complete Worked Case: Full Build vs. Staged Half-Scale Strategy

> [!example] Example: Two-Stage Decision Tree Rollback for NovaTech Project A
> NovaTech evaluates two mutually exclusive strategies at $r = 12\%$ and $t = 25\%$ (plus do nothing, $\text{NPV} = 0$), with $p = 60\%$ **Strong Demand** ($1.10\times$ base revenue) and $1 - p = 40\%$ **Weak Demand** ($0.80\times$ base revenue). Half-scale lines scale all operating drivers at $50\%$ of full scale.
>
> | Strategy & Demand State | Year 1 | Year 2 | Year 3 | Year 4 | Year 5 | Standalone $\text{NPV}$ at $12\%$ |
> | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
> | Full Plant, Strong Demand ($+10\%$) | 229.50 | 295.50 | 345.00 | 361.50 | 569.50 | $+238.94$ |
> | Full Plant, Weak Demand ($-20\%$) | 171.00 | 219.00 | 255.00 | 267.00 | 466.00 | $-57.13$ |
> | Half-Scale Line, Strong Demand | 114.75 | 147.75 | 172.50 | 180.75 | 284.75 | $+119.47$ |
> | Half-Scale Line, Weak Demand | 85.50 | 109.50 | 127.50 | 133.50 | 233.00 | $-28.56$ |
>
> **Staged Strategy Mechanics (Year 0 Outlay = Rs 500 crore):**
> - **If Strong Demand (end of Year 1):** **Expand** by investing Rs 500 crore at end of Year 1 for a mirroring second half-scale line (Years 2–5), or **Hold** one half-scale line.
> - **If Weak Demand (end of Year 1):** **Hold** the half-scale line (Years 2–5), or **Abandon** by selling it for Rs 480 crore after tax at end of Year 1.
>
> Roll back the staged tree, determine optimal Year 1 actions, compare $\text{EMV}_{\text{staged}}$ vs. $\text{EMV}_{\text{full}}$, and value the abandonment option.

**Solution:**

**Step 1: Roll Back Strong Demand Branch ($p = 0.60$)**
At end of Year 1, compute the **continuation value** (Year 1 present value of Years 2–5 inflows) of one half-scale line:
$$
\begin{aligned}
PV_{1,\text{strong}}(\text{Years 2--5}) &= \frac{147.75}{1.12^1} + \frac{172.50}{1.12^2} + \frac{180.75}{1.12^3} + \frac{284.75}{1.12^4} \\
&= 131.92 + 137.52 + 128.65 + 180.96 = \text{Rs } 579.05\text{ crore} \approx \text{Rs } 579.1\text{ crore}
\end{aligned}
$$
At the Year 1 decision node (Expand vs. Hold), adding the mirroring second line yields net Year 1 expansion value:
$$
\text{Net Expansion Value at Year 1} = 579.05 - 500 = +\text{Rs } 79.05\text{ crore} \approx +\text{Rs } 79.1\text{ crore}
$$
Since $79.05 > 0$, the maximum rule selects **Expand**. Total Year 1 branch value (Year 1 CF $+$ Line 1 continuation $+$ net expansion value) in Year 1 rupees is:
$$
V_{1,\text{strong}} = 114.75 + 579.05 + 79.05 = \text{Rs } 772.86\text{ crore} \approx \text{Rs } 772.9\text{ crore}
$$
Discounting back to Year 0 and subtracting the Rs 500 crore Year 0 outlay:
$$
\text{NPV}_{\text{staged, strong}} = \frac{772.86}{1.12} - 500 = 690.05 - 500 = +\text{Rs } 190.05\text{ crore} \approx +\text{Rs } 190.1\text{ crore}
$$

**Step 2: Roll Back Weak Demand Branch ($1 - p = 0.40$)**
At end of Year 1, the continuation value of holding the half-scale line over Years 2–5 is:
$$
\begin{aligned}
PV_{1,\text{weak}}(\text{Years 2--5}) &= \frac{109.50}{1.12^1} + \frac{127.50}{1.12^2} + \frac{133.50}{1.12^3} + \frac{233.00}{1.12^4} \\
&= 97.77 + 101.64 + 95.02 + 148.08 = \text{Rs } 442.51\text{ crore} \approx \text{Rs } 442.5\text{ crore}
\end{aligned}
$$
Evaluating the Year 1 decision node ($\max(\text{Hold } 442.5, \text{Abandon } 480.0) = 480.0$) selects **Abandon**, generating an abandonment option value at Year 1 of:
$$
\text{Value of Abandonment Option at Year 1} = 480.0 - 442.5 = \text{Rs } 37.5\text{ crore}
$$
Adding Year 1 operating cash flow ($85.50$) to the buyout proceeds ($480.00$) gives Year 1 branch value:
$$
V_{1,\text{weak}} = 85.50 + 480.00 = \text{Rs } 565.50\text{ crore}
$$
Discounting to Year 0 and subtracting the Rs 500 crore outlay:
$$
\text{NPV}_{\text{staged, weak}} = \frac{565.50}{1.12} - 500 = 504.91 - 500 = +\text{Rs } 4.91\text{ crore} \approx +\text{Rs } 4.9\text{ crore}
$$
Staging plus abandonment turns the $-\text{Rs } 57.1\text{ crore}$ full-build weak-state loss into a $+\text{Rs } 4.9\text{ crore}$ positive floor.

**Step 3: Roll Back to Root Decision Node (Year 0)**
$$
\begin{aligned}
\text{EMV}_{\text{staged}} &= 0.60(190.05) + 0.40(4.91) = 114.03 + 1.96 = \text{Rs } 116.00\text{ crore} \\[6pt]
\text{EMV}_{\text{full}} &= 0.60(238.94) + 0.40(-57.13) = 143.36 - 22.85 = \text{Rs } 120.51\text{ crore} \quad (\approx \text{Rs } 120.6\text{--}121\text{ cr}) \\[6pt]
\text{EMV}_{\text{do nothing}} &= \text{Rs } 0\text{ crore}
\end{aligned}
$$
Under risk-neutral $\text{EMV}$ at $p = 60\%$, the root node selects $\max(120.5, 116.0, 0) = \text{Rs } 120.5\text{ crore}$ (**Build Full Now**), leading staging by Rs 4.5–5 crore. $\blacksquare$

## The Sunk Cost Fallacy at Abandonment Nodes

> [!example] Example: The Sunk Cost Trap on NovaTech's Abandonment Decision
> A director argues: *"If demand is weak at Year 1, NovaTech should abandon only if the resale offer exceeds the Rs 500 crore original outlay. Selling for Rs 480 crore locks in a Rs 20 crore loss, so we should hold instead."* Refute this argument rigorously.

**Solution:**
At Year 1, the Rs 500 crore Year 0 expenditure is an irrecoverable **sunk cost** unaffected by holding or selling. Rational choice compares strictly forward-looking Year 1 values: **Abandon** yields Rs 480.0 crore immediately, whereas **Hold** yields a continuation present value of only Rs 442.5 crore. Refusing to sell destroys $480.0 - 442.5 = \text{Rs } 37.5\text{ crore}$ of shareholder value. $\blacksquare$

## The Risk-Return Trade-Off and Break-Even Probability ($p^*$)

| Decision Criterion | Build Full Now | Build Half, Then Decide (Staged) | Difference (Staged vs. Full) |
| :--- | :---: | :---: | :--- |
| **Expected Monetary Value ($\text{EMV}$)** | Rs 120.5 crore ($\approx 121$) | Rs 116.0 crore | $-\text{Rs } 4.5\text{--}5\text{ crore}$ (modest $\text{EMV}$ sacrifice) |
| **Strong-State $\text{NPV}$ (Upside)** | $+\text{Rs } 238.9\text{ crore}$ | $+\text{Rs } 190.1\text{ crore}$ | $-\text{Rs } 48.9\text{ crore}$ (forfeited Year 1 second-line CF) |
| **Weak-State $\text{NPV}$ (Downside)** | $-\text{Rs } 57.1\text{ crore}$ | $+\text{Rs } 4.9\text{ crore}$ | $+\text{Rs } 62.0\text{ crore}$ (downside protection) |
| **Probability of Loss ($P(\text{NPV} < 0)$)** | $40\%$ | **$0\%$** | Eliminates loss risk |

Relative to a *rigid* half-scale plant ($\text{EMV} = 0.60(119.47) + 0.40(-28.56) = \text{Rs } 60.26\text{ cr}$), Year 1 expand/abandon options add $+\text{Rs } 55.74\text{ crore}$ of flexibility value. Relative to the *full* build, staging acts as insurance and an information-buying mechanism: sacrificing $\approx \text{Rs } 4.5\text{--}5\text{ cr}$ of $\text{EMV}$ buys Rs 62.0 cr of downside protection and cuts loss risk from $40\%$ to $0\%$.

> [!theorem] Break-Even (Crossover) Probability Between Two Strategies
> Let Strategy $A$ (Full Build) pay $(A_S, A_W)$ and Strategy $B$ (Staged Build) pay $(B_S, B_W)$ in Year 0 rupees. Equating $\text{EMV}_A(p^*) = \text{EMV}_B(p^*)$:
> $$
> \begin{aligned}
> p^* A_S + (1 - p^*) A_W &= p^* B_S + (1 - p^*) B_W \\
> p^* \big[(A_S - A_W) - (B_S - B_W)\big] &= B_W - A_W \\
> p^* &= \frac{B_W - A_W}{(A_S - A_W) - (B_S - B_W)}
> \end{aligned}
> $$

Economically, the numerator $B_W - A_W$ is staging's **downside protection**, while the denominator $(A_S - B_S) + (B_W - A_W)$ equals **upside sacrifice plus downside protection** (the reduction in strong-to-weak payoff spread). Substituting NovaTech's Year 0 payoffs ($A_S = 238.94$, $A_W = -57.13$, $B_S = 190.05$, $B_W = 4.91$):

$$
\begin{aligned}
p^* &= \frac{4.91 - (-57.13)}{\big(238.94 - (-57.13)\big) - (190.05 - 4.91)} \\
    &= \frac{62.04}{296.06 - 185.14} = \frac{62.04}{110.92} \approx 0.559 \quad (\approx 56\%)
\end{aligned}
$$

- **If $p > 55.9\%$:** Build Full Now maximizes $\text{EMV}$.
- **If $p < 55.9\%$:** Staged Build maximizes $\text{EMV}$.

At $p = 60\%$, management holds only a **$4.1\text{ percentage point}$ cushion** above $p^* = 55.9\%$, confirming that the full-build preference is fragile.

---

# 5.5 Integrated Risk-Aware Capital Allocation Framework and Governance

Executive **capital allocation**—directing scarce funds across proposals while balancing expected wealth and downside limits—integrates static $\text{NPV}$, Monte Carlo simulation, and decision trees into a unified appraisal.

## The Three-Question Capital Allocation Framework

> [!summary] The Three-Question Framework for Risk-Aware Capital Allocation
> 1. **Is the project worth it on average?** Answered by $\text{NPV}$ and Decision Tree $\text{EMV}$ (both positive for Project A: Rs 38 cr in the skewed continuous simulation; Rs 121 cr in the discrete demand tree).
> 2. **How likely is it to go wrong?** Answered by **Monte Carlo Simulation** ($P(\text{NPV} < 0) = 35\%$, $P_{10} = -\text{Rs } 101\text{ cr}$, static base case at 82nd percentile).
> 3. **Can staging limit the downside?** Answered by **Decision Tree Rollback** (staging sacrifices $\approx \text{Rs } 5\text{ cr}$ $\text{EMV}$ to eliminate loss risk $40\% \to 0\%$ and set a $+\text{Rs } 5\text{ cr}$ floor).

Monte Carlo simulation maps joint continuous input risk across a fixed plan (scaling to firm-level valuation in **Week 11**), whereas decision trees redesign capital staging to incorporate learning over time.

## Strategic Recommendation, Governance, and Bridge to Real Options

NovaTech's board should proceed with Project A only after explicitly stating its **risk appetite** (tolerable downside loss): either fund the full Rs 1,000 crore build for Rs 121 crore expected value while accepting a $\sim 1\text{-in-}3$ loss risk, or stage at half scale for a Rs 5 crore $\text{EMV}$ insurance cost to lock in a zero-loss floor. Ongoing **governance** requires **post-audits**—comparing realized cash flows against frozen forecasts at Year 1 and Year 3 checkpoints—with an operational trigger freezing expansion if Year 1 demand confidence falls below $56\%$.

**Theoretical Tension — Decision Tree Flexibility Value vs. Real Option Value:**
Section 5.4 priced staging using (1) subjective branch probabilities ($p = 60\%$) and (2) a single constant discount rate ($r = 12\%$) at every node. However, managerial flexibility alters risk asymmetry node by node: an abandonment floor truncates downside losses (making cash flows *safer* than $12\%$), whereas an expansion option acts like a leveraged growth claim (making cash flows *riskier* than $12\%$). Re-estimating risk-adjusted discount rates at every node of a multi-stage tree is intractable.

> [!note] Bridge to Week 6: From Decision Tree Branches to Real Options
> Rights (without obligations) to **expand**, **abandon**, or **defer** capital projects are **real options**. Because optionality alters project risk dynamically across nodes, constant-rate decision trees with subjective probabilities cannot price them exactly. **Week 6 (Real Options Valuation)** resolves this flaw via **risk-neutral binomial lattices** and formal option-pricing theory, eliminating node-by-node discount rate estimation.

Section 5.6 details the spreadsheet mechanics implementing both engines in Excel.

---

# 5.6 Experiential Learning (EL) Lab Guide and Excel Modeling Conventions

The Week 5 lab workbook (`AFA1_Week5_Lab_Data.xlsx`) implements both the 1,000-trial Monte Carlo simulator (Part A) and the 10-step decision tree rollback with break-even analysis (Part B) on top of NovaTech's Project A model.

## Workbook Architecture and Universal Conventions

All four linked tabs express values in Rs crore with $r = 12\%$, $t = 25\%$, 5-year life, and **year-end cash flows**:
1. **`Project A Base`:** Deterministic baseline (`-1,000 | 210 | 270 | 315 | 330 | 535`), discount factors `=1/(1+$B$11)^t`, and $\text{NPV} = 140.25$. Downstream sheets reference master parameters via locked **absolute cell references** (`$B$11`).
2. **`Simulation` (Part A):** Triangular parameter block, `NPV at expected inputs` analytical check, summary statistics, and 1,000-trial table (rows 24–1,023).
3. **`Histogram` (Part A):** Rs 50 crore bins spanning $-\text{Rs } 350\text{ cr}$ to $+\text{Rs } 400\text{ cr}$ driving the frequency chart.
4. **`Decision Tree` (Part B):** Four state-contingent cash flow schedules, 10-step rollback template, break-even $p^*$, and $\text{EMV}$-vs.-$p$ sensitivity table.

## Part A: Excel Implementation of Monte Carlo Simulation and Histogram

- **One `RAND()` Cell Per Uncertain Input:** Columns `B`, `C`, `D` store `=RAND()` draws (`u1` revenue factor, `u2` outlay, `u3` cannibalization). Never invoke `RAND()` twice inside an `IF` formula, as Excel recalculates each `RAND()` independently, corrupting the inverse CDF.
- **Triangular Inverse CDF Formula:** Given `a`, `m`, `b`, and stored cell `u`:
  ```excel
  =IF(u < (m - a)/(b - a), a + SQRT(u*(b - a)*(m - a)), b - SQRT((1 - u)*(b - a)*(b - m)))
  ```
- **Single-Cell Trial NPV (`SUMPRODUCT`):**
  ```excel
  =-F24 + SUMPRODUCT(('Project A Base'!$C$14:$G$14*E24*'Project A Base'!$B$6 - G24)*(1 - 'Project A Base'!$B$9) + 'Project A Base'!$B$8*'Project A Base'!$B$9, 'Project A Base'!$C$21:$G$21) + 'Project A Base'!$B$10*'Project A Base'!$G$21
  ```
  Here `-F24` is simulated outlay, `E24` scales base revenues (`$C$14:$G$14`), `$B$6` is $m_{\text{EBITDA}}$, `G24` is cannibalization, `(1 - $B$9)` is $(1 - t)$, `$B$8*$B$9` is $D \cdot t$, `$C$21:$G$21` are discount factors, and `$B$10*$G$21` adds discounted Year 5 recoveries.
- **Summary Formulas (over `$H$24:$H$1023`):**
  - Mean: `=AVERAGE($H$24:$H$1023)` (matches analytical `NPV at expected inputs` $\approx 39.3$ cr).
  - Median: `=MEDIAN($H$24:$H$1023)`.
  - Standard Deviation: `=STDEV.P($H$24:$H$1023)`.
  - Tail Percentiles: `=PERCENTILE.INC($H$24:$H$1023, 0.1)` ($P_{10}$) and `0.9` ($P_{90}$).
  - Loss Probability: `=COUNTIF($H$24:$H$1023, "<0") / COUNT($H$24:$H$1023)`.
  - Share Above Base Case (`140.2`) & Base Percentile: `=COUNTIF($H$24:$H$1023, ">140.2") / COUNT($H$24:$H$1023)` and `=1 - [share above]`.
- **Recalculation:** Pressing `F9` redraws `RAND()`, shifting point metrics by Rs 1–2 crore due to finite-sample variance ($N = 1,000$) while preserving the left-skewed shape and $\approx 35\%$ loss probability.
- **Histogram Bin Counts (`Lower` in `A`, `Upper` in `B`):** Half-open intervals prevent boundary double-counting:
  ```excel
  =COUNTIFS(Simulation!$H$24:$H$1023, ">="&A5, Simulation!$H$24:$H$1023, "<"&B5)
  ```
  Self-checks verify total bin count $= 1,000$ ($100\%$) and sum of negative bins ($-350$ to $0$) $= P(\text{NPV} < 0)$.

## Part B: Excel Implementation of the 10-Step Decision Tree Rollback

| Rollback Step | Modeling Logic / Formula Structure | Target Check (Rs crore) |
| :--- | :--- | :---: |
| 1. Strong, Year 1: $PV_1$ of half line (Years 2–5) | `=C17/(1+$B$13)+D17/(1+$B$13)^2+E17/(1+$B$13)^3+F17/(1+$B$13)^4` | `579.1` |
| 2. Strong, Year 1: Net value of expanding | `Step 1 - Expansion Outlay (500)` | `79.1` |
| 3. Strong branch value at Year 1 | `CF1 (row 17) + Step 1 + MAX(Step 2, 0)` | `772.9` |
| 4. Strong branch value today (Year 0) | `Step 3 / (1 + r) - 500` | `190.1` |
| 5. Weak, Year 1: $PV_1$ of holding (Years 2–5) | Same 4-term discounting applied to row 18 | `442.5` |
| 6. Weak, Year 1: Best of hold or abandon | `=MAX(Step 5, Abandonment Value 480)` | `480.0` (Abandon) |
| 7. Weak branch value today (Year 0) | `(CF1 of row 18 + Step 6) / (1 + r) - 500` | `4.9` |
| 8. $\text{EMV}$ of Build Half, Then Decide | `p * Step 4 + (1 - p) * Step 7` | `116.0` |
| 9. $\text{EMV}$ of Build Full Now | `p * G15 + (1 - p) * G16` | `120.6` (`120.5` exact) |
| 10. Root Decision | `=MAX(Step 9, Step 8, 0)` | `120.5` (Full at $p=0.6$) |

The lower block computes $p^* = \frac{B_W - A_W}{(A_S - A_W) - (B_S - B_W)}$ (`0.559`), safety margin $p - p^*$ (`+0.041`), and evaluates $\text{EMV}$ across $p \in \{0.30, 0.40, 0.50, 0.56, 0.60, 0.70, 0.80\}$ to plot the crossover chart.

---

# Skeleton Index

## 5.1 Risk in Investment Decisions and the Limitations of Static NPV

**Two Rigid Fictions of Static NPV**
- State the two limiting assumptions ("rigid fictions") built into baseline static $\text{NPV}$ analysis, and explain what question static $\text{NPV}$ cannot answer for a corporate board.

### Refresher: Project A Base-Case Cash Flow Architecture
**After-Tax Cash Flow, Capital Types, Cannibalization, and Depreciation Tax Shield**
- Distinguish incremental after-tax cash flows from accounting profits, and distinguish capital expenditure ($\text{CapEx}$) from working capital.
- Define $\text{EBITDA}$, $\text{EBITDA}$ margin, cannibalization, straight-line depreciation (contrasting it with loan amortization and intangible amortization), $\text{EBIT}$, after-tax salvage value, and the depreciation tax shield.
- Explain why cannibalization must be deducted from incremental $\text{EBITDA}$ and why depreciation affects cash flows despite being a non-cash accounting expense.
- Derive the formulas for incremental $\text{EBITDA}_t$, the annual depreciation tax shield, and total after-tax cash flow $CF_t$.
- Demonstrate the cash-saving mechanism of a depreciation tax shield by comparing two firms with identical $\text{EBITDA}$ and tax rate but different depreciation charges.
- State the core limitation of interpreting a single static base-case $\text{NPV}$ as a guaranteed project outcome.

### The Three Doors of Risk in Capital Budgeting
**Sources of Uncertainty, Overloaded Risk Terminology, and the Flaw of Averages**
- Distinguish formal risk from uncertainty, and distinguish the two overloaded meanings of *risk* used by quantitative analysts versus corporate boards.
- Identify and explain the three distinct doors through which risk enters the $\text{NPV}$ equation.
- Explain how forecast risk enters cash flows and analyze Project A's sensitivity to demand and capital outlay shifts.
- Explain what the discount rate represents from both a capital-structure (blended debt-and-equity cost) perspective and a risk-free-rate-plus-risk-premium perspective, and analyze how compounding amplifies discount-rate changes.
- Explain the double penalty imposed by timing risk on project valuation.
- State Jensen's Inequality and explain the Flaw of Averages, analyzing the relationship between evaluating a payoff function at expected inputs versus taking the expected value of the payoff under linearity versus nonlinearity.

### Why the Standard NPV Decision Rule Fails: Project A vs. Project B
**Worked Example: Comparing Two Positive-NPV Projects at NovaTech**
- At a $12\%$ hurdle rate, NovaTech evaluates:
  - **Project A (New Manufacturing Plant):** Base-case $\text{NPV} = \text{Rs } 140\text{ crore}$; scenario range $-\text{Rs } 16\text{ crore}$ (pessimistic) to $+\text{Rs } 313\text{ crore}$ (optimistic).
  - **Project B (Automation Retrofit):** Base-case $\text{NPV} = \text{Rs } 108\text{ crore}$; worst-case $\text{NPV} = +\text{Rs } 86\text{ crore}$; total scenario span $= \text{Rs } 46\text{ crore}$.
  Compare both proposals under the standard $\text{NPV}$ rule versus a risk-aware framework.

### Traditional Risk Adjustments and Why They Remain Incomplete
**Sensitivity Analysis, Scenario Analysis, Simulation, RADR, and Certainty Equivalents**
- Distinguish sensitivity analysis, scenario analysis, and Monte Carlo simulation in terms of how uncertain inputs are perturbed and modeled.
- Explain what a tornado diagram displays and how corporate teams calibrate discrete scenario bounds in practice.
- Compare the Risk-Adjusted Discount Rate ($\text{RADR}$) method and the Certainty Equivalent ($\text{CE}$) method in terms of which part of the $\text{NPV}$ formula each adjusts and the limitations of each.
- Evaluate why scenario analysis, $\text{RADR}$, and $\text{CE}$ adjustments remain incomplete for answering board-level risk questions.

## 5.2 Monte Carlo Simulation for Project Risk Analysis

### The Five-Step Monte Carlo Simulation Framework
**Simulation Methodology, Input Distributions, and Correlation**
- Outline the five structured steps required to execute a Monte Carlo simulation in project appraisal, and explain why analysts simulate only selected key risk drivers rather than every line item.
- Match standard input probability distributions (Normal, Lognormal, Uniform, Triangular, and PERT) to the economic characteristics of different financial drivers.
- Analyze how assuming independence among correlated financial inputs affects estimated project dispersion and tail loss probability.

### The Triangular Distribution: Workhorse of Project Appraisal
**Parameters, Mean, Skewness, and Inverse Transform Sampling**
- Define the triangular distribution, state its three parameters, and explain why it is widely favored over the normal distribution in project appraisal.
- State the formula for the expected value $E[X]$ of a triangular distribution and analyze the relationship between $E[X]$ and the mode $m$ under symmetry versus skewness.
- State the piecewise inverse cumulative distribution function $X(u)$ used to convert a uniform random draw $u \sim U(0, 1)$ into a triangularly distributed sample, and interpret the role of the mode threshold $F(m)$.

### Worked Case: Simulating NovaTech's Project A
**Worked Example: NovaTech Project A — Input Asymmetry and Expected NPV Reconciliation**
- Triangular ranges for Project A (holding $m_{\text{EBITDA}} = 20\%$, $D = \text{Rs } 180\text{ cr/yr}$, $t = 25\%$, Year 5 recoveries $= \text{Rs } 175\text{ cr}$, $r = 12\%$, base revenues $[1300, 1700, 2000, 2100, 2300]$ Rs cr, base-case $\text{NPV} = \text{Rs } 140.25\text{ cr}$):
  1. **Revenue Factor ($\times$ base forecast):** $a = 0.75$, $m = 1.00$, $b = 1.15$.
  2. **Initial Capital Outlay (Rs crore):** $a = 950$, $m = 1,000$, $b = 1,200$.
  3. **Annual Cannibalization (Rs crore/year):** $a = 20$, $m = 40$, $b = 80$.
  **(a)** Compute $E[X]$ for each input and identify skewness direction.
  **(b)** Analytically decompose the gap between static base-case $\text{NPV}$ and expected $\text{NPV}$, and compare against the 10,000-trial simulation mean.

### Reading the Simulation Output: Distribution Shape and Key Risk Metrics
**Output Interpretation, Visual Diagnostics, and Misconceptions**
- Define and interpret each core Monte Carlo summary metric and visual display: histogram, cumulative distribution function (CDF), mean $\text{NPV}$ versus median $\text{NPV}$, standard deviation $\sigma$, tail percentiles ($P_{10}$, $P_{90}$, and $\text{VaR}$-style downside cutoffs), probability of loss $P(\text{NPV} < 0)$, percentile rank of the static base case, and simulation tornado / rank-correlation sensitivity charts.
- Explain how an $\text{NPV}$ histogram is constructed from simulation trials and how its negative loss bands reconcile with $P(\text{NPV} < 0)$.
- Critically evaluate the claim that a Monte Carlo simulation must be erroneous whenever its mean $\text{NPV}$ differs substantially from the static base-case $\text{NPV}$, and analyze whether randomness itself destroys value.
- Clarify the complementary roles of the project finance team versus the data scientist/analyst, and state what simulation can and cannot guarantee regarding future returns.

## 5.3 Sequential Decisions, Decision Trees, and Expected Monetary Value (EMV)

### Probability States and Expected Monetary Value (EMV)
**Staged Commitments, Foundations, and Limitations of EMV**
- Contrast indivisible upfront outlays with staged commitment (phase-gate funding), and explain why static $\text{NPV}$ and passive simulation cannot value sequential managerial adaptability.
- Define an outcome, a state, and the conditions required of state probabilities $p_1, \dots, p_k$.
- State the general and two-state formulas for Expected Monetary Value ($\text{EMV}$).
- Interpret $\text{EMV}$ as a long-run average and explain why a firm executing a single project will not literally realize the $\text{EMV}$.
- Contrast risk neutrality with risk aversion, analyze the primary theoretical limitation of $\text{EMV}$, and state what additional risk metrics must accompany $\text{EMV}$ in board presentations.

### Decision Tree Anatomy and Rollback (Backward Induction)
**Nodes and Rollback Mechanics**
- Compare decision nodes, chance nodes, and end (terminal) nodes in terms of symbol, who controls them, and the mathematical valuation rule applied to each.
- State the Fundamental Law of Decision Trees governing construction direction, rollback (backward induction) direction, and time-value-of-money discounting across year boundaries.

### Worked Examples: Full-Build EMV, the Year-Mixing Trap, and Pilot Staging
**Worked Example: Full-Plant Commitment EMV for NovaTech Project A**
- NovaTech commits Rs 1,000 crore at Year 0 to build the full Project A plant immediately. Demand resolves into two states (payoffs stated in Year 0 rupees): Strong Demand ($p = 0.60$, revenues $+10\%$): $\text{NPV} = +\text{Rs } 239\text{ crore}$ (exact: $+\text{Rs } 238.94\text{ crore}$); Weak Demand ($1 - p = 0.40$, revenues $-20\%$): $\text{NPV} = -\text{Rs } 57\text{ crore}$ (exact: $-\text{Rs } 57.13\text{ crore}$). Compute $\text{EMV}$ of the full build and explain why it trails the static base-case $\text{NPV}$ of Rs 140.2 crore.

**Worked Example: Avoiding the Year-Mixing Trap in Decision Tree Rollback**
- A manager evaluates a Year 1 chance node with equiprobable ($50\%$ each) payoffs of Rs 800 crore and Rs 400 crore in Year 1 rupees, following a Rs 500 crore outlay at Year 0 ($r = 12\%$). The manager computes $0.5(800) + 0.5(400) - 500 = \text{Rs } 100\text{ crore}$. Identify the error and compute the true Year 0 $\text{NPV}$.

**Value of Information and Value of Flexibility**
- Define Value of Information and Value of Flexibility in the context of pilot plants, market tests, and feasibility studies, and analyze how managerial options alter the shape of a project's payoff function.

**Worked Example: Illustrative Pilot-Stage Value of Flexibility (Module Opening Preview)**
- Instead of an all-in Year 0 commitment ($\text{NPV} = \text{Rs } 140\text{ cr}$, $35\%$ loss risk), NovaTech spends Rs 100 crore on a pilot facility. At Year 1 (in present-value-equivalent terms): $70\%$ probability of high demand $\implies$ expand, yielding downstream $\text{EMV} = \text{Rs } 420\text{ crore}$; $30\%$ probability of low demand $\implies$ abandon and salvage Rs 50 crore. Compute the net $\text{EMV}$ of the pilot strategy and the implied Value of Flexibility.

## 5.4 Valuing Staged Investments and Managerial Flexibility

### Complete Worked Case: Full Build vs. Staged Half-Scale Strategy
**Opportunity Cost of Waiting vs. Downside Protection**
- Explain the strategic tension between the opportunity cost of waiting and the value of downside protection when deciding whether to stage an investment, and define continuation value at an interim decision node.

**Worked Example: Two-Stage Decision Tree Rollback for NovaTech Project A**
- NovaTech evaluates two mutually exclusive strategies at $r = 12\%$ and $t = 25\%$ (plus do nothing, $\text{NPV} = 0$), with $p = 60\%$ Strong Demand ($1.10\times$ base revenue) and $1 - p = 40\%$ Weak Demand ($0.80\times$ base revenue). Annual after-tax cash flows (Rs crore) are:
  - Full Plant, Strong Demand: Years 1–5 $= 229.50, 295.50, 345.00, 361.50, 569.50$ (Year 0 outlay $= 1,000$; $\text{NPV} = +238.94$).
  - Full Plant, Weak Demand: Years 1–5 $= 171.00, 219.00, 255.00, 267.00, 466.00$ (Year 0 outlay $= 1,000$; $\text{NPV} = -57.13$).
  - Half-Scale Line, Strong Demand: Years 1–5 $= 114.75, 147.75, 172.50, 180.75, 284.75$.
  - Half-Scale Line, Weak Demand: Years 1–5 $= 85.50, 109.50, 127.50, 133.50, 233.00$.
  Under the **Staged Strategy** (Year 0 outlay $=$ Rs 500 crore for one half-scale line): if demand is strong at end of Year 1, NovaTech may **Expand** (invest Rs 500 crore for a mirroring second half-scale line over Years 2–5) or **Hold**; if demand is weak, it may **Hold** (Years 2–5) or **Abandon** (sell for Rs 480 crore after tax at end of Year 1). Roll back the staged tree, determine optimal Year 1 actions, compare $\text{EMV}_{\text{staged}}$ vs. $\text{EMV}_{\text{full}}$, and value the abandonment option.

### The Sunk Cost Fallacy at Abandonment Nodes
**Sunk Costs and Forward-Looking Valuation**
- Define a sunk cost and explain why historical expenditures must be excluded from rational abandonment decisions.

**Worked Example: The Sunk Cost Trap on NovaTech's Abandonment Decision**
- A director argues: *"If demand is weak at Year 1, NovaTech should abandon only if the resale offer exceeds the Rs 500 crore original outlay. Selling for Rs 480 crore locks in a Rs 20 crore loss, so we should hold instead."* Given a continuation present value of Rs 442.5 crore at Year 1, refute this argument rigorously.

### The Risk-Return Trade-Off and Break-Even Probability ($p^*$)
**Strategic Trade-Off and Crossover Analysis**
- Compare committing to a full build immediately versus a staged half-scale strategy in terms of expected monetary value, upside capture, downside protection, and probability of loss.
- Explain the conceptual roles of staging as insurance and as a mechanism to buy information, and distinguish flexibility value relative to a rigid half-scale plant versus an immediate full build.
- Derive the algebraic formula for the break-even (crossover) probability $p^*$ at which Strategy $A$ (full build) and Strategy $B$ (staged build) yield identical $\text{EMV}$, and interpret its numerator and denominator economically.
- Apply the break-even probability formula to NovaTech's Project A, state the decision rule on either side of $p^*$, and evaluate the sensitivity of the optimal strategy to management's probability estimate.

## 5.5 Integrated Risk-Aware Capital Allocation Framework and Governance

### The Three-Question Capital Allocation Framework
**Synthesizing NPV, Simulation, and Decision Trees**
- Define capital allocation, state the three questions that a complete risk-aware recommendation must answer, and identify which analytical tool answers each question.
- Compare the complementary roles of continuous Monte Carlo simulation versus discrete decision trees in board-level capital allocation.

### Strategic Recommendation, Governance, and Bridge to Real Options
**Lifecycle Governance, Constant-Rate Limitations, and Real Options Intuition**
- Define risk appetite and post-audits, and explain how a risk-aware recommendation translates into ongoing post-approval project governance and threshold-triggered operational directives.
- Critically evaluate the validity of applying subjective branch probabilities and a single constant risk-adjusted discount rate across all nodes of a flexible decision tree, and distinguish decision-tree flexibility value from formal real option valuation.
- Explain how the managerial choices embedded in decision tree branches (expansion, abandonment, deferral) motivate formal real options valuation.

## 5.6 Experiential Learning (EL) Lab Guide and Excel Modeling Conventions

### Workbook Architecture and Universal Conventions
**Model Structure and Integrity Rules**
- Describe the four-sheet dependency structure of the Week 5 Excel lab workbook (`Project A Base`, `Simulation`, `Histogram`, `Decision Tree`) and state the core modeling conventions (year-end cash flows, discounting, live formulas, and locked absolute cell references).

### Part A: Excel Implementation of Monte Carlo Simulation and Histogram
**Spreadsheet Mechanics and Reconciliation Checks**
- Explain why each uncertain input in a trial must reference exactly one `RAND()` cell rather than calling `RAND()` multiple times inside a single triangular draw formula.
- Write the Excel formula pattern for a triangular inverse CDF draw and explain how a single-cell `SUMPRODUCT` trial formula reproduces the multi-year after-tax $\text{NPV}$ equation.
- Identify the Excel functions used to compute mean, median, standard deviation, $P_{10}$, $P_{90}$, probability of loss, and base-case percentile.
- Analyze the relationship between the simulated mean $\text{NPV}$ and the analytical $\text{NPV}$ evaluated at expected inputs for a linear cash flow model, and describe how recalculation (`F9`) affects point statistics versus distribution shape.
- State the Excel `COUNTIFS` formula structure used to build the $\text{NPV}$ histogram and list the two reconciliation checks that validate the histogram counts.

### Part B: Excel Implementation of the 10-Step Decision Tree Rollback
**Rollback Workflow and Crossover Table**
- Outline the 10-step spreadsheet rollback sequence for a two-stage decision tree (covering strong-state expansion, weak-state abandonment, single-year discounting to Year 0, $\text{EMV}$ calculation, and root decision).
- Explain how to construct an $\text{EMV}$-against-probability sensitivity table to visualize the crossover point between full commitment and staged investment.
