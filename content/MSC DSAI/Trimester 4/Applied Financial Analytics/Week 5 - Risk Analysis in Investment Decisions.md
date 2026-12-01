# 5.1 Risk in Investment Decisions and the Limitations of Static NPV

In Week 4, we appraised **Project A**—a proposed Rs 1,000 crore manufacturing plant for NovaTech Ltd—and arrived at a clean, confident base-case Net Present Value ($NPV$) of Rs 140.2 crore at a $12\%$ hurdle rate. On paper, the traditional capital budgeting rule ($NPV > 0$) flashes a bright green light. Yet imagine sitting in the boardroom as a director asks a deceptively simple question: *"What is the actual probability that we lose money on this investment?"*

Under a static $NPV$ analysis, the analyst has to stay silent. As the module puts it, a corporate board that approves Rs 1,000 crore based on a single expected number is approving a hope; a board that understands the true range and likelihood of outcomes is starting to manage risk. In this section, we revisit how Project A's baseline cash flows are built, unpack the three channels through which risk enters an investment appraisal, examine why the standard $NPV > 0$ rule breaks down when comparing projects with different risk profiles, and evaluate why classical risk adjustments still fall short.

## Refresher: Project A Base-Case Cash Flow Architecture

Before we stress-test Project A, let us make sure its deterministic cash flow engine is completely transparent. Whenever we compute $NPV$, we discount **incremental after-tax cash flows**, not accounting profits. Two subtle items drive the bridge from incremental revenues to cash flow: **cannibalization** and the **depreciation tax shield**.

When a firm launches a new product, some of its sales come at the expense of its own existing products—just as a newly launched iPhone model pulls sales away from the prior year's model in Years 2 and 3. This lost contribution from existing lines is **cannibalization**, and it must be deducted from incremental $EBITDA$.

Meanwhile, **depreciation** is a non-cash accounting charge that spreads an asset's upfront capital outlay (spent at Year 0) across its useful life. Even though depreciation involves no cash outflow in Years 1 through 5, it is tax-deductible, which lowers taxable income and saves real cash taxes every year. That annual cash saving is the **depreciation tax shield**.

> [!abstract] Definition: After-Tax Operating Cash Flow and Depreciation Tax Shield
> For a project with incremental revenue $R_t$, incremental $EBITDA$ margin $m_{\text{EBITDA}}$, annual cannibalization $C$, annual depreciation $D$, and corporate tax rate $t$:
> $$
> \text{EBITDA}_t = R_t \cdot m_{\text{EBITDA}} - C
> $$
> $$
> \text{Depreciation Tax Shield}_t = D \cdot t
> $$
> $$
> \text{After-Tax Cash Flow}_t = \text{EBITDA}_t (1 - t) + D \cdot t + \text{Recoveries}_t - \text{Outlay}_t
> $$

To see why the depreciation tax shield adds real cash, consider a quick comparison from the review session: suppose two otherwise identical firms each earn $EBITDA = \text{Rs } 100\text{ crore}$ with zero interest and a $30\%$ tax rate, except Firm 1 charges zero depreciation while Firm 2 charges $D = \text{Rs } 25\text{ crore}$. Firm 1 pays taxes of $30\% \times 100 = \text{Rs } 30\text{ crore}$, whereas Firm 2's $EBIT = 75$ crore attracts taxes of only $30\% \times 75 = \text{Rs } 22.5\text{ crore}$. Firm 2 keeps an extra $\text{Rs } 7.5\text{ crore}$ in cash—which equals $D \cdot t = 25 \times 0.30 = \text{Rs } 7.5\text{ crore}$. Every rupee of depreciation shields $t$ rupees of cash taxes.

Applying this framework to NovaTech's **Project A** (Rs 1,000 crore Year 0 outlay consisting of Rs 900 crore plant + Rs 100 crore working capital; $m_{\text{EBITDA}} = 20\%$; $C = \text{Rs } 40\text{ crore/year}$; straight-line depreciation $D = 900 / 5 = \text{Rs } 180\text{ crore/year}$; tax rate $t = 25\%$, giving an annual tax shield of $180 \times 0.25 = \text{Rs } 45\text{ crore}$; Year 5 recoveries of Rs 175 crore comprising Rs 100 crore working capital + Rs 75 crore after-tax salvage; discount rate $r = 12\%$) produces the baseline schedule below:

| Line Item (Rs crore) | Year 0 | Year 1 | Year 2 | Year 3 | Year 4 | Year 5 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| Incremental Revenue ($R_t$) | — | 1,300 | 1,700 | 2,000 | 2,100 | 2,300 |
| Incremental $EBITDA$ ($0.20 R_t - 40$) | — | 220 | 300 | 360 | 380 | 420 |
| After-Tax Operating Cash ($EBITDA \times 0.75$) | — | 165 | 225 | 270 | 285 | 315 |
| Depreciation Tax Shield ($180 \times 0.25$) | — | 45 | 45 | 45 | 45 | 45 |
| Year 5 Recoveries / Year 0 Outlay | $-1,000$ | — | — | — | — | 175 |
| **After-Tax Cash Flow ($CF_t$)** | **$-1,000$** | **210** | **270** | **315** | **330** | **535** |
| Discount Factor $1 / (1.12)^t$ | 1.0000 | 0.8929 | 0.7972 | 0.7118 | 0.6355 | 0.5674 |
| **Present Value ($PV_t$)** | **$-1,000.00$** | **187.50** | **215.24** | **224.21** | **209.72** | **303.57** |

Summing the present values gives the static base-case $NPV = \text{Rs } 140.25\text{ crore}$ ($\approx \text{Rs } 140\text{ crore}$). Notice what this number actually represents: it is the value of Project A **if and only if** every single forecast—revenues, margins, cannibalization, capital outlay, timing, and discount rate—materializes exactly as planned.

## The Three Doors of Risk in Capital Budgeting

Where does risk actually enter an $NPV$ calculation? Risk is not a monolith; it enters through **three distinct doors**, each attacking a different part of the valuation equation:

$$
NPV = -I_0 + \sum_{t=1}^{T} \frac{CF_t}{(1 + r)^t}
$$

1. **Forecast Risk (Cash Flow Uncertainty):** Revenues, sales volumes, unit pricing, operating costs, raw material inflation, cannibalization, and initial capital outlays are forward-looking projections, not certainties. For Project A, sensitivity testing shows that a mere $10\%$ shift in demand swings revenues/value by $\pm \text{Rs } 97\text{ crore}$, while initial capital outlays can swing by $\pm \text{Rs } 200\text{ crore}$. Every forecast deviation in the numerator propagates directly into $NPV$.
2. **Discount Rate Risk:** The $12\%$ discount rate is not a physical constant—it is a management judgment reflecting the project's **cost of capital** and risk profile. A discount rate has two conceptual layers:
   - *Capital Structure Cost:* The weighted cost of funding the investment across debt and equity. For instance, if a Rs 1,000 crore project is funded with Rs 750 crore ($75\%$) bank debt at $12\%$ and Rs 250 crore ($25\%$) equity requiring $15\%$, the blended cost of capital is:
     $$
     r = 0.75(12\%) + 0.25(15\%) = 9.00\% + 3.75\% = 12.75\%
     $$
   - *Risk-Free Rate Plus Risk Premium:* Every required return starts from a risk-free benchmark (such as a 1-year Government of India bond yielding around $6.14\%$) and adds a risk premium reflecting the project's uncertainty—just as a riskier bank offers a higher fixed-deposit rate (e.g., $8.5\%$ vs. $7\%$ at SBI) and an early-stage firm launching an untested wearable AI device faces a higher borrowing/hurdle rate than an established firm like Apple launching a successor iPhone.

   Because the discount rate sits in the denominator and compounds every year, small changes have large valuation consequences. For example, $\$100$ received in Year 1, Year 2, or Year 3 is worth $\$89.29$, $\$79.72$, and $\$71.18$ today at $r = 12\%$, but drops to $\$87.72$, $\$76.95$, and $\$67.50$ at $r = 14\%$. On Project A, a $2$ percentage point increase in $r$ (from $12\%$ to $14\%$) swings $NPV$ by **Rs 130 crore**.
3. **Timing Risk:** Construction delays, slower plant capacity ramp-up, or delayed working capital recovery push cash inflows further into the future. Timing risk inflicts a double penalty: first, compounding in $(1 + r)^t$ discounts delayed rupees far more heavily; second, forecasting accuracy degrades with horizon, making Year 5 cash flows inherently more uncertain than Year 1 cash flows.

> [!warning] The Danger of Compressing Risk into a Point Estimate
> A single base-case $NPV$ compresses forecast deviations, discount rate volatility, and timing delays into one static figure. For Project A, testing static pessimistic and optimistic scenarios reveals that $NPV$ swings from $-\text{Rs } 16\text{ crore}$ to $+\text{Rs } 313\text{ crore}$—a massive span of **Rs 329 crore**. Worse still, a point estimate tells us nothing about whether the $-\text{Rs } 16\text{ crore}$ loss is a $1\text{-in-}100$ fluke or a $30\%$ probability hazard.

## Why the Standard NPV Decision Rule Fails: Project A vs. Project B

The classical rule—*"accept any project with $NPV > 0$, and rank projects by higher $NPV$"*—is blind to outcome dispersion and downside exposure. Let us see how easily it can mislead a board.

> [!example] Example: Comparing Two Positive-NPV Projects at NovaTech
> NovaTech is evaluating two capital proposals at its $12\%$ hurdle rate:
> - **Project A (New Manufacturing Plant):** Base-case $NPV = \text{Rs } 140\text{ crore}$; scenario outcomes range from $-\text{Rs } 16\text{ crore}$ (pessimistic) to $+\text{Rs } 313\text{ crore}$ (optimistic).
> - **Project B (Automation Retrofit for an Existing Line):** Base-case $NPV = \text{Rs } 108\text{ crore}$; worst-case $NPV = +\text{Rs } 86\text{ crore}$; total scenario span = $\text{Rs } 46\text{ crore}$.
>
> Compare both projects under the standard $NPV$ decision rule versus a risk-aware lens.

**Solution:**

Let us lay out the two projects side by side to see what the static rule misses:

| Metric | Project A (New Plant) | Project B (Automation Retrofit) |
| :--- | :---: | :---: |
| Base-Case $NPV$ | Rs 140 crore | Rs 108 crore |
| Pessimistic (Worst-Case) $NPV$ | $-\text{Rs } 16\text{ crore}$ | $+\text{Rs } 86\text{ crore}$ |
| Optimistic (Best-Case) $NPV$ | $+\text{Rs } 313\text{ crore}$ | $+\text{Rs } 132\text{ crore}$ |
| Outcome Span ($\text{Max} - \text{Min}$) | Rs 329 crore | Rs 46 crore |
| Downside Loss Exposure (in tested scenarios) | Yes (loses Rs 16 crore) | None (always strongly positive) |

Under the standard $NPV > 0$ rule, both projects look acceptable, and a naive board ranking purely by base-case $NPV$ puts Project A ($\text{Rs } 140\text{ crore}$) ahead of Project B ($\text{Rs } 108\text{ crore}$). Yet Project A's outcome span ($\text{Rs } 329\text{ crore}$) is **more than seven times wider** than Project B's ($\text{Rs } 46\text{ crore}$)! Project B delivers solid downside protection with zero loss in tested scenarios, whereas Project A exposes the company to real capital destruction. Ranking by base-case $NPV$ alone ignores the risk-return trade-off completely. $\blacksquare$

## Traditional Risk Adjustments and Why They Remain Incomplete

Before turning to simulation, analysts historically used three classical techniques to acknowledge uncertainty:

1. **Sensitivity and Scenario Analysis:** Sensitivity analysis varies one input at a time (visualized via a tornado diagram) to see which variable moves $NPV$ most, while scenario analysis constructs discrete **Worst**, **Base**, and **Best** cases using domain experts' judgment and historical experience (there is no magical formula that guarantees future best/worst bounds; corporate finance teams rely on experience across past launches). For example, in the review session's scenario walkthrough on Project A:
   - **Base Case:** Outlay Rs 1,000 crore, revenues Rs 1,300–2,300 crore $\implies NPV = +\text{Rs } 140.2\text{ crore}$.
   - **Worst Case:** Outlay overruns to Rs 1,100 crore, revenues fall to Rs 1,200, 1,500, 1,900, 2,000, and 2,100 crore $\implies NPV = -\text{Rs } 34.3\text{ crore}$ (reject).
   - **Best Case:** Outlay drops to Rs 950 crore, revenues rise to Rs 1,400, 1,800, 2,100, 2,250, and 2,500 crore $\implies NPV = +\text{Rs } 257.6\text{ crore}$.
   - *Limitation:* Testing three arbitrary combinations ignores how variables interact simultaneously and assigns **no probability** to any scenario.
2. **Risk-Adjusted Discount Rate ($RADR$):** Penalizes the **denominator** of the $NPV$ formula by raising the discount rate $r$ for riskier projects (higher risk $\implies$ higher required return $\implies$ lower $PV$).
3. **Certainty Equivalent ($CE$) Approach:** Scales down individual risky annual cash flows in the **numerator** to their smaller, risk-free equivalent amounts, then discounts them at the risk-free rate.

> [!note] Why RADR and Certainty Equivalents Are Still Not Enough
> Both $RADR$ (penalizing the denominator) and Certainty Equivalents (scaling down the numerator) shrink the static $NPV$ to make it more conservative. However, both methods still output only a **single adjusted number**. They rely on subjective adjustments, cannot model multiple interacting uncertainties simultaneously, and—most critically—still cannot answer the director's question: *"What is the exact probability that we lose money?"* To get a true probability distribution of outcomes, we need **Monte Carlo simulation**.

---

# 5.2 Monte Carlo Simulation for Project Risk Analysis

If testing three hand-picked scenarios is like looking at a dark room through three pinholes, **Monte Carlo simulation** turns on the lights. Instead of plugging in one static best guess or extreme worst-case combination, we let a computer sample realistic values for our uncertain inputs directly from their probability distributions and recalculate $NPV$ thousands of times (typically $1,000$ to $10,000$ independent trials). Each trial represents one plausible future. Aggregating all trials transforms a single fragile point estimate into a rich continuous probability distribution of $NPV$.

## The Five-Step Monte Carlo Simulation Framework

A disciplined Monte Carlo appraisal follows five structured steps:

> [!theorem] Five-Step Monte Carlo Simulation Process
> 1. **Build the Base Model:** Construct the static deterministic cash flow model (e.g., Project A discounted at $r = 12\%$).
> 2. **Identify Uncertain Inputs:** Do not simulate every line item. Use sensitivity analysis (such as a tornado diagram) to isolate the handful of high-impact risk drivers (for Project A: **revenue factor**, **initial outlay**, and **annual cannibalization**), holding known or contractual items (like tax rate, straight-line depreciation, and stated discount rate) at base values.
> 3. **Assign Probability Distributions:** Translate domain experts' qualitative beliefs into formal probability distributions (e.g., triangular distributions) that capture both the plausible range and where the center of gravity lies.
> 4. **Run the Simulation Engine:** For each trial $i = 1, \dots, N$ (typically $N = 1,000$ or $10,000$), draw an independent uniform random number $u \in (0, 1)$ for each uncertain input, transform $u$ via the inverse CDF into a simulated input value, plug those values into the cash flow model, and record the resulting $NPV_i$.
> 5. **Read and Communicate the Output:** Aggregate the $N$ simulated $NPV$s into a **histogram** and compute actionable decision statistics: expected (mean) $NPV$, median $NPV$, standard deviation $\sigma$, tail percentiles ($P_{10}$ and $P_{90}$), the **probability of loss** $P(NPV < 0)$, and the percentile rank of the static base case.

## The Triangular Distribution: Workhorse of Project Appraisal

Why do project finance practitioners favor the **triangular distribution** over a symmetric normal (bell) curve? Simply put, when you ask a sales director or plant engineer about an uncertain forecast, they never hand you a standard deviation—they give you three intuitive numbers: a worst-case boundary, a best-guess peak, and a best-case boundary. The triangular distribution maps directly to how experts think and speak, and—crucially—it naturally captures **asymmetry (skewness)**.

> [!abstract] Definition: Triangular Distribution and Inverse Transform Sampling
> A continuous random variable $X \sim \text{Triangular}(a, m, b)$ is defined by three parameters: minimum $a$, most likely value (mode) $m$, and maximum $b$, where $a \le m \le b$.
>
> **Expected Value (Mean):**
> $$
> E[X] = \frac{a + m + b}{3}
> $$
>
> **Inverse Cumulative Distribution Function (Simulation Draw Formula):** Given a uniform random draw $u \sim U(0, 1)$ and the mode threshold $F(m) = \dfrac{m - a}{b - a}$, the simulated value $X(u)$ is:
> $$
> X(u) = \begin{cases}
> a + \sqrt{u(b - a)(m - a)}, & \text{if } u < \dfrac{m - a}{b - a} \\[10pt]
> b - \sqrt{(1 - u)(b - a)(b - m)}, & \text{if } u \ge \dfrac{m - a}{b - a}
> \end{cases}
> $$

Pause and admire the mean formula $E[X] = (a + m + b)/3$. When a distribution is **symmetric** ($m - a = b - m$), the mean equals the mode ($E[X] = m$). But whenever a distribution is **skewed**, the mean gets pulled away from the mode toward the longer tail! If downside misses can stretch much further than upside beats, the expected value will inevitably sit on the unfavorable side of the base-case mode.

## Worked Case: Simulating NovaTech's Project A

Let us apply the five-step framework to NovaTech's Project A using the expert ranges provided by the sales, engineering, and product teams.

> [!example] Example: NovaTech Project A — Input Asymmetry and Expected NPV Reconciliation
> Consulting NovaTech's domain teams yields the following triangular input ranges for Project A (all other base-case drivers remain fixed at $m_{\text{EBITDA}} = 20\%$, $D = \text{Rs } 180\text{ crore/year}$, $t = 25\%$, Year 5 recoveries $= \text{Rs } 175\text{ crore}$, $r = 12\%$, base-case $NPV = \text{Rs } 140.25\text{ crore}$):
> 1. **Revenue Factor ($\times$ base forecast):** Minimum $a = 0.75$ ($-25\%$), Most Likely $m = 1.00$, Maximum $b = 1.15$ ($+15\%$).
> 2. **Initial Capital Outlay (Rs crore):** Minimum $a = 950$, Most Likely $m = 1,000$, Maximum $b = 1,200$ (engineering warns cost overruns are much likelier than savings).
> 3. **Annual Cannibalization (Rs crore/year):** Minimum $a = 20$, Most Likely $m = 40$, Maximum $b = 80$.
>
> **(a)** Compute the expected value $E[X]$ of each uncertain input and identify the direction of skewness.
> **(b)** Analytically decompose why the expected $NPV$ diverges from the static base-case $NPV$ of Rs 140.25 crore, and compare this with the 10,000-trial Monte Carlo simulation results.

**Solution:**

**(a) Expected Values of the Three Triangular Inputs**

Applying $E[X] = (a + m + b)/3$ to each input:

$$
\begin{aligned}
E[\text{Revenue Factor}] &= \frac{0.75 + 1.00 + 1.15}{3} = \frac{2.90}{3} \approx 0.9667 \\[6pt]
E[\text{Initial Outlay}] &= \frac{950 + 1,000 + 1,200}{3} = \frac{3,150}{3} = \text{Rs } 1,050\text{ crore} \\[6pt]
E[\text{Cannibalization}] &= \frac{20 + 40 + 80}{3} = \frac{140}{3} \approx \text{Rs } 46.67\text{ crore/year}
\end{aligned}
$$

Look closely at the pattern across all three variables:

| Uncertain Input | Minimum ($a$) | Mode / Base ($m$) | Maximum ($b$) | Expected Value ($E[X]$) | Shift vs. Base Case |
| :--- | :---: | :---: | :---: | :---: | :--- |
| Revenue Factor | 0.75 | 1.00 | 1.15 | 0.9667 | $-3.33\%$ (worse: left-skewed) |
| Initial Outlay (Rs crore) | 950 | 1,000 | 1,200 | 1,050.0 | $+\text{Rs } 50\text{ crore}$ (worse: right-skewed) |
| Cannibalization (Rs crore/yr) | 20 | 40 | 80 | 46.67 | $+\text{Rs } 6.67\text{ crore/yr}$ (worse: right-skewed) |

In every single input, the base-case mode sits closer to the **favorable** end of the range! Sales can fall $25\%$ but only rise $15\%$; outlays can overrun by Rs 200 crore but only save Rs 50 crore; cannibalization can worsen by Rs 40 crore/year but only improve by Rs 20 crore/year. Thus, every input's expected value is strictly **worse** than its base-case mode.

**(b) Exact Decomposition of the Base Case vs. Expected NPV Divergence**

Because Project A's $NPV$ is a linear function of the revenue factor, initial outlay, and annual cannibalization, the $NPV$ evaluated at the expected inputs equals the theoretical mean $NPV$ of an infinitely large simulation:

1. **Impact of Lower Expected Revenue Factor ($0.9667$ vs. $1.00$):** The present value of the base revenue stream at $12\%$ is $\text{Rs } 6,579.17\text{ crore}$, and after applying the $20\%$ $EBITDA$ margin and $(1 - 0.25) = 0.75$ tax factor, its after-tax present value is $6,579.17 \times 0.15 = \text{Rs } 986.88\text{ crore}$. A $3.333\%$ drop ($1/30$) reduces expected $NPV$ by $986.88 / 30 = \text{Rs } 32.90\text{ crore}$ ($\approx \text{Rs } 33\text{ crore}$).
2. **Impact of Higher Expected Outlay (Rs 1,050 vs. Rs 1,000 crore):** An extra Rs 50 crore spent at Year 0 reduces $NPV$ rupee-for-rupee by **Rs 50.00 crore**.
3. **Impact of Higher Expected Cannibalization (Rs 46.67 vs. Rs 40 crore/year):** An extra Rs $6.67$ crore/year of lost contribution costs $6.6667 \times (1 - 0.25) = \text{Rs } 5.00\text{ crore/year}$ after tax. Discounted over 5 years at $12\%$ (annuity factor $= 3.6048$), this reduces $NPV$ by $5.00 \times 3.6048 = \text{Rs } 18.02\text{ crore}$ ($\approx \text{Rs } 18\text{ crore}$).

Combining all three unfavorable shifts:

$$
\begin{aligned}
E[NPV] &\approx 140.25 - 32.90 - 50.00 - 18.02 \\
       &= \text{Rs } 39.33\text{ crore} \approx \text{Rs } 39\text{ crore}
\end{aligned}
$$

When we run 10,000 independent Monte Carlo trials (Video 3), the simulated mean $NPV$ lands at **Rs 38 crore** (and in the review session's 1,000-trial run, **Rs 39 crore**)—matching our analytical expectation almost identically! The massive gap of over Rs 100 crore between the Rs 140 crore base case and the Rs 38–39 crore expected $NPV$ is not a bug; it is the direct, honest mathematical consequence of compounding downside skew across all three inputs. $\blacksquare$

## Reading the Simulation Output: Distribution Shape and Key Risk Metrics

Running 10,000 trials for Project A produces a lopsided, **negatively skewed** histogram—far from a neat symmetric bell curve. Its heavy left tail stretches deep into negative territory (down to roughly $-\text{Rs } 330\text{ crore}$ to $-\text{Rs } 338\text{ crore}$), while its right tail thins rapidly beyond $+\text{Rs } 200\text{ crore}$ (reaching a maximum around $+\text{Rs } 362\text{ crore}$).

To communicate this risk profile clearly to a corporate board, we summarize the simulation using five core metrics (shown below for Project A's 10,000-trial run alongside the review session's 1,000-trial histogram):

| Summary Metric | Project A (10,000 Trials) | Interpretation for the Board |
| :--- | :---: | :--- |
| **Mean (Expected) $NPV$** | Rs 38 crore ($\approx$ Rs 39 crore analytical) | True probability-weighted average value; still positive, so valuable on average, but over Rs 100 crore below the static plan. |
| **Standard Deviation ($\sigma$)** | Rs 104 crore ($107.2$ crore in 1,000-trial run) | Nearly $3\times$ the mean—signals extreme volatility and wide dispersion around the expected return. |
| **10th Percentile ($P_{10}$)** | $-\text{Rs } 101\text{ crore}$ | A $10\%$ chance the project performs worse than a Rs 101 crore loss (severe downside tail risk). |
| **90th Percentile ($P_{90}$)** | $+\text{Rs } 172\text{ crore}$ | A $10\%$ chance of beating Rs 172 crore; together, $[P_{10}, P_{90}]$ brackets the middle $80\%$ of outcomes. |
| **Probability of Loss, $P(NPV < 0)$** | **$35\%$** ($35.1\%$ in 1,000-trial histogram) | **The director's number:** roughly a **1-in-3 chance** that Project A destroys shareholder value. |
| **Percentile of Base Case (Rs 140.2 crore)** | **82nd percentile** | Only an **$18\%$ chance** of achieving or beating the approved base case ($82\%$ of futures underperform it). |

To visualize these frequencies in Excel, we bin the trials into Rs 50 crore intervals spanning $-\text{Rs } 350\text{ crore}$ to $+\text{Rs } 400\text{ crore}$. In the review session's 1,000-trial run, the densest bands clustered around $+\text{Rs } 50\text{ to } 100\text{ crore}$ ($181$ trials, $18.1\%$) and $\text{Rs } 0\text{ to } 50\text{ crore}$ ($169$ trials, $16.9\%$), while $133$ trials ($13.3\%$) fell in $-\text{Rs } 50\text{ to } 0\text{ crore}$, roughly $12\%$ fell in $-\text{Rs } 100\text{ to } -50\text{ crore}$, and summing all negative ("loss") bands accounted for $351 / 1,000 = 35.1\%$ of all trials—reconciling exactly with $P(NPV < 0)$.

> [!warning] Common Misconception: "Mean NPV Must Equal Base-Case NPV"
> Suppose an analyst sees Project A's simulated mean $NPV$ of Rs 38 crore against the static base case of Rs 140 crore and objects: *"The simulation must be broken—randomness shouldn't wipe out Rs 102 crore, and the expected value should equal the base case!"*
>
> **Why this objection is wrong:** Randomness itself does **not** destroy value (if all three triangular inputs were symmetric around their modes, the mean $NPV$ would equal the base case). What drives the expected $NPV$ down from Rs 140 crore to Rs 38 crore is **downside skewness** in the experts' own ranges. The base case assumes NovaTech hits the optimistic peak (mode) of every single input simultaneously—an unlikely outcome sitting at the 82nd percentile. The simulation acts as an honest mirror, exposing that experts expect misses to be larger and more frequent than beats.

> [!note] What Simulation Does—and Does Not—Guarantee
> As emphasized in the review session, Monte Carlo simulation cannot predict or *guarantee* a future profit, nor is there a mathematical model that eliminates commercial uncertainty. Rather, the project finance team supplies domain-informed input ranges based on historical experience, and the financial analyst / data scientist uses simulation to rigorously quantify the distribution of possible losses and gains so management makes informed, eyes-wide-open bets.

---

# 5.3 Sequential Decisions, Decision Trees, and Expected Monetary Value (EMV)

Our Monte Carlo simulation delivered an honest diagnosis of Project A, yet it still rested on one rigid assumption: that NovaTech must commit the entire Rs 1,000 crore on Day 0 and passively endure whatever demand materializes. In reality, while some commitments truly are fixed upfront (like paying a fixed Rs 25 lakh MBA tuition at IIM Ahmedabad), many capital projects can be **structured in stages**—much like a startup raising Rs 20 crore first to prove product-market fit before raising another Rs 80 crore, or a manufacturer building a pilot or half-scale line before committing full capital.

Static $NPV$ cannot value this managerial adaptability because it treats future uncertainty as a passive risk to be endured. **Decision trees**, by contrast, model managerial choices and market outcomes as a **sequential game**, enabling us to plan optimal responses for every contingency before committing a single rupee.

## Probability States and Expected Monetary Value (EMV)

To build a decision tree, we begin with two clean definitions: an **outcome** is a specific future event, and a **state** is a complete description of the economic environment (for NovaTech, either *Strong Demand* or *Weak Demand*). Each mutually exclusive, collectively exhaustive state $i \in \{1, \dots, k\}$ receives a probability $p_i \in [0, 1]$ satisfying $\sum_{i=1}^{k} p_i = 1$.

> [!abstract] Definition: Expected Monetary Value (EMV)
> The **Expected Monetary Value ($EMV$)** of an uncertain prospect with $k$ mutually exclusive states having probabilities $p_1, \dots, p_k$ (with $\sum_{i=1}^k p_i = 1$) and monetary values $V_1, \dots, V_k$ is the probability-weighted average of all possible outcomes:
> $$
> EMV = \sum_{i=1}^{k} p_i V_i
> $$
> For two states (probability $p$ for State 1 and $1 - p$ for State 2):
> $$
> EMV = p V_1 + (1 - p) V_2
> $$

It is essential to interpret $EMV$ accurately. $EMV$ is a **long-run average**: if NovaTech could repeat this exact investment 1,000 times under identical conditions, its average payoff would converge to the $EMV$. Because NovaTech builds the plant only once, it will **never** actually earn the $EMV$—it will realize one specific state (either strong demand or weak demand).

> [!warning] Theoretical Limitation of EMV: Risk Neutrality vs. Risk Aversion
> $EMV$ assumes complete **risk neutrality**: it treats a guaranteed Rs 121 crore return as strictly identical to a $60/40$ gamble that yields $+\text{Rs } 239\text{ crore}$ or loses $-\text{Rs } 57\text{ crore}$. Real corporate boards are **risk averse**—they are deeply sensitive to severe losses or solvency threats and may rationally reject a positive-$EMV$ project if its downside exposure is unacceptable. Consequently, you must **always** report the downside probability and loss magnitude alongside $EMV$.

## Decision Tree Anatomy and Rollback (Backward Induction)

Every decision tree is a horizontal timeline constructed from three standardized node elements:

| Node Type | Symbol | Controlled By | Valuation Rule During Rollback |
| :--- | :---: | :--- | :--- |
| **Decision Node** | Square ($\square$) | Management (active choice) | **Maximum Rule:** Choose the branch with the highest value ($\max$). No probabilities are assigned. |
| **Chance Node** | Circle ($\bigcirc$) | Market / Nature / Competitors | **Expectation Rule:** Compute the probability-weighted average ($EMV = \sum p_i V_i$). |
| **End (Terminal) Node** | Block / Terminal value | Uncertainty resolved | Holds the final path $NPV$ or cash flow value. |

> [!theorem] Fundamental Law of Decision Trees (Rollback / Backward Induction)
> 1. **Construction Direction:** Draw the decision tree **forward** in time, from **left to right**, mapping every decision and chance event in chronological sequence.
> 2. **Valuation Direction:** Value the tree **backward** in time, from **right to left**, via **rollback (backward induction)**—a dynamic programming procedure that applies the maximum rule at every square and the expectation rule at every circle.
> 3. **Time Value of Money Discipline:** Value every node in the **rupees of its own date**. Subtract any future capital outlay in the year it occurs (in that year's rupees), and **discount once by $(1 + r)$** every time you step backward across a one-year boundary.

## Worked Examples: Full-Build EMV, the Year-Mixing Trap, and Pilot Staging

Let us put these mechanics to work on three concrete examples from the lectures.

> [!example] Example: Full-Plant Commitment EMV for NovaTech Project A
> Suppose NovaTech commits Rs 1,000 crore at Year 0 to build the full Project A plant immediately (no staging flexibility). Market demand resolves into one of two states:
> - **Strong Demand ($p = 0.60$, revenues $+10\%$ above base):** $NPV = +\text{Rs } 239\text{ crore}$ (exact: $+\text{Rs } 238.94\text{ crore}$).
> - **Weak Demand ($1 - p = 0.40$, revenues $-20\%$ below base):** $NPV = -\text{Rs } 57\text{ crore}$ (exact: $-\text{Rs } 57.13\text{ crore}$).
>
> Both payoffs are already stated in Year 0 rupees. Compute the $EMV$ of building the full plant now, and explain why it is lower than the base-case $NPV$ of Rs 140.2 crore.

**Solution:**

Because both terminal values are already expressed in today's (Year 0) rupees, no additional discounting is needed. We compute each branch's probability-weighted contribution and sum them at the chance node:

$$
\begin{aligned}
\text{Strong Demand Contribution} &= 0.60 \times 239 = +\text{Rs } 143.4\text{ crore} \\
\text{Weak Demand Contribution} &= 0.40 \times (-57) = -\text{Rs } 22.8\text{ crore} \\
EMV_{\text{full}} &= 143.4 + (-22.8) = \text{Rs } 120.6\text{ crore} \quad (\text{exact unrounded: Rs } 120.51\text{ crore})
\end{aligned}
$$

Notice that $EMV_{\text{full}} \approx \text{Rs } 120.6\text{ crore}$ sits **Rs 19.6 crore below** the static base-case $NPV$ of Rs 140.2 crore. Why? Again, **downside asymmetry**: weak demand wipes out Rs 197 crore relative to the base case ($140 - (-57)$), whereas strong demand adds only Rs 99 crore ($239 - 140$). Even with a $60\%$ probability of strong demand, the severe downside drags the expected value down—and exposes NovaTech to a $40\%$ probability of losing Rs 57 crore. $\blacksquare$

> [!example] Example: Avoiding the Year-Mixing Trap in Decision Tree Rollback
> A NovaTech manager evaluates a chance node occurring at the **end of Year 1** with two equiprobable ($50\%$ each) branches worth Rs 800 crore and Rs 400 crore in Year 1 rupees. The plant leading to this node requires an initial outlay of Rs 500 crore at **Year 0**, and the cost of capital is $r = 12\%$. The manager calculates $0.5(800) + 0.5(400) = 600$, immediately subtracts the Rs 500 crore outlay, and reports a net value of Rs 100 crore.
>
> Identify the exact flaw in the manager's calculation and compute the true Year 0 $NPV$.

**Solution:**

The manager fell into the single most common error in decision tree valuation: **mixing rupees of different years**. The Rs 600 crore expected value is denominated in **Year 1 rupees**, whereas the Rs 500 crore outlay occurs in **Year 0 rupees**. Subtracting them directly ignores one year of discounting at $r = 12\%$.

Following our time-value discipline, we first compute the chance node's $EMV$ in Year 1 rupees:

$$
EMV_1 = 0.50(800) + 0.50(400) = \text{Rs } 600\text{ crore (in Year 1 rupees)}
$$

Next, we step backward across the Year 1 $\to$ Year 0 boundary by discounting once at $12\%$:

$$
PV_0 = \frac{600}{1.12} = \text{Rs } 535.71\text{ crore (in Year 0 rupees)}
$$

Only now—when both numbers are in Year 0 rupees—do we subtract the Year 0 outlay:

$$
NPV_0 = 535.71 - 500 = \text{Rs } 35.71\text{ crore} \approx \text{Rs } 35.7\text{ crore}
$$

By failing to discount across the year boundary, the manager overstated the project's net value by $\text{Rs } 64.3\text{ crore}$ (exactly $12\%$ of the discounted value Rs 535.7 crore)—nearly tripling the apparent profit! Always label every node with its exact year and never add or subtract across dates. $\blacksquare$

> [!example] Example: Illustrative Pilot-Stage Value of Flexibility (Module Opening Preview)
> Before examining NovaTech's full cash-flow staged tree, consider the simplified pilot-staging illustration from the module introduction: instead of committing all-in at Year 0 for an expected $NPV$ of Rs 140 crore (with a $35\%$ chance of loss), management spends Rs 100 crore on a pilot facility to observe market demand. At the Year 1 chance node (stated in present-value-equivalent terms):
> - With $70\%$ probability, demand is high $\implies$ expand, yielding a downstream $EMV$ of Rs 420 crore.
> - With $30\%$ probability, demand is low $\implies$ abandon and salvage Rs 50 crore.
>
> Compute the net $EMV$ of the pilot strategy and the implied value of staging flexibility.

**Solution:**

Rolling back the chance node:

$$
\begin{aligned}
EMV_{\text{chance}} &= 0.70(420) + 0.30(50) = 294 + 15 = \text{Rs } 309\text{ crore} \\
\text{Net } EMV_{\text{pilot}} &= 309 - 100 = \text{Rs } 209\text{ crore}
\end{aligned}
$$

Comparing this Rs 209 crore net $EMV$ against the naive all-in baseline of Rs 140 crore yields a difference of $209 - 140 = \text{Rs } 69\text{ crore}$, illustrating how the option to expand in good markets and abandon in weak markets creates quantifiable financial value. *(Note: In real multi-year models, as enforced in the previous example and the full NovaTech case below, any Year 1 downstream value must be discounted by $1/(1+r)$ before subtracting a Year 0 outlay.)* $\blacksquare$

---

# 5.4 Valuing Staged Investments and Managerial Flexibility

Now let us bring full quantitative rigor to the boardroom debate at NovaTech. Facing a $40\%$ chance of losing Rs 57 crore on a full Rs 1,000 crore upfront build, NovaTech's CFO proposes a **staged strategy**: invest Rs 500 crore today to build a **half-scale line** (plant Rs 450 crore + working capital Rs 50 crore), observe actual demand during Year 1, and only then decide at the end of Year 1 whether to **expand**, **hold**, or **abandon**.

The Operations Head immediately pushes back: *"If demand turns out to be strong, starting at half scale means we forfeit a full year of second-line cash flows!"* Both executives have a valid point. The Operations Head sees the **opportunity cost of waiting**; the CFO sees the **value of downside protection**. A multi-stage decision tree resolves this debate with exact numbers.

## Complete Worked Case: Full Build vs. Staged Half-Scale Strategy

> [!example] Example: Two-Stage Decision Tree Rollback for NovaTech Project A
> NovaTech evaluates two mutually exclusive ways to execute Project A at $r = 12\%$ and $t = 25\%$ (plus the option to do nothing, $NPV = 0$). Management estimates a $p = 60\%$ probability of **Strong Demand** (revenue factor $1.10\times$ base) and a $1 - p = 40\%$ probability of **Weak Demand** (revenue factor $0.80\times$ base). Every operating driver of a half-scale line scales at exactly $50\%$ of the full plant.
>
> **Given Annual After-Tax Cash Flows by Strategy and Demand State (Rs crore):**
>
> | Strategy & Demand State | Year 1 | Year 2 | Year 3 | Year 4 | Year 5 | Standalone $NPV$ at $12\%$ |
> | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
> | Full Plant, Strong Demand ($+10\%$) | 229.50 | 295.50 | 345.00 | 361.50 | 569.50 | $+238.94$ |
> | Full Plant, Weak Demand ($-20\%$) | 171.00 | 219.00 | 255.00 | 267.00 | 466.00 | $-57.13$ |
> | Half-Scale Line, Strong Demand | 114.75 | 147.75 | 172.50 | 180.75 | 284.75 | $+119.47$ |
> | Half-Scale Line, Weak Demand | 85.50 | 109.50 | 127.50 | 133.50 | 233.00 | $-28.56$ |
>
> **Staged Strategy Mechanics (Year 0 Outlay = Rs 500 crore):**
> - **If Demand Is Strong (end of Year 1 decision node):** Management may either **Expand** by investing Rs 500 crore at the end of Year 1 to add a mirroring second half-scale line (which generates identical cash flows to the first half-scale line in Years 2–5), or **Hold** the single half-scale line.
> - **If Demand Is Weak (end of Year 1 decision node):** Management may either **Hold** the half-scale line for Years 2–5, or **Abandon** by selling the line to a competitor who has offered Rs 480 crore after tax (all-in) at the end of Year 1.
>
> Perform a complete rollback of the staged decision tree, determine the optimal Year 1 action in each demand state, compute the $EMV$ of the staged strategy versus the full build, and quantify the value of the abandonment option.

**Solution:**

We roll the staged tree backward from Years 2–5 $\to$ Year 1 $\to$ Year 0, keeping every number strictly in the rupees of its own date.

### Step 1: Roll Back the Strong Demand Branch ($p = 0.60$)

First, compute the present value **at the end of Year 1** of one half-scale line's remaining cash flows in Years 2 through 5. Because we are discounting to Year 1 (not Year 0), Year 2 is discounted by 1 period, Year 3 by 2 periods, Year 4 by 3 periods, and Year 5 by 4 periods:

$$
\begin{aligned}
PV_{1,\text{strong}}(\text{Years 2--5}) &= \frac{147.75}{1.12^1} + \frac{172.50}{1.12^2} + \frac{180.75}{1.12^3} + \frac{284.75}{1.12^4} \\
&= 131.92 + 137.52 + 128.65 + 180.96 = \text{Rs } 579.05\text{ crore} \approx \text{Rs } 579.1\text{ crore}
\end{aligned}
$$

Now evaluate the **Year 1 Decision Node** (Expand vs. Hold). Because the second half-scale line mirrors the first from Year 2 to Year 5, its present value at Year 1 is also Rs 579.05 crore, while its expansion outlay at Year 1 is Rs 500 crore:

$$
\text{Net Expansion Value at Year 1} = 579.05 - 500 = +\text{Rs } 79.05\text{ crore} \approx +\text{Rs } 79.1\text{ crore}
$$

Since $+79.05 > 0$, the maximum rule selects **Expand**. Adding Year 1's cash flow from the first line ($114.75$ crore), the continuation value of the first line ($579.05$ crore), and the net expansion gain ($79.05$ crore)—equivalently, $114.75 + 2(579.05) - 500$—gives the total value of the strong branch in **Year 1 rupees**:

$$
V_{1,\text{strong}} = 114.75 + 579.05 + 79.05 = \text{Rs } 772.86\text{ crore} \approx \text{Rs } 772.9\text{ crore}
$$

Finally, step across the Year 1 $\to$ Year 0 boundary by discounting once at $12\%$, then subtract the Year 0 half-scale outlay of Rs 500 crore:

$$
NPV_{\text{staged, strong}} = \frac{772.86}{1.12} - 500 = 690.05 - 500 = +\text{Rs } 190.05\text{ crore} \approx +\text{Rs } 190.1\text{ crore}
$$

### Step 2: Roll Back the Weak Demand Branch ($1 - p = 0.40$)

First, compute the present value **at the end of Year 1** of holding (continuing to operate) the half-scale line through Years 2–5 under weak demand:

$$
\begin{aligned}
PV_{1,\text{weak}}(\text{Years 2--5}) &= \frac{109.50}{1.12^1} + \frac{127.50}{1.12^2} + \frac{133.50}{1.12^3} + \frac{233.00}{1.12^4} \\
&= 97.77 + 101.64 + 95.02 + 148.08 = \text{Rs } 442.51\text{ crore} \approx \text{Rs } 442.5\text{ crore}
\end{aligned}
$$

Now evaluate the **Year 1 Decision Node** (Hold vs. Abandon):
- **Hold value at Year 1:** Rs 442.5 crore.
- **Abandonment value at Year 1:** Rs 480.0 crore.

By the maximum rule, $\max(442.5, 480.0) = \text{Rs } 480.0\text{ crore}$, so the optimal choice is **Abandon**. Notice the exact economic value of the abandonment option at Year 1:

$$
\text{Value of Abandonment Option at Year 1} = 480.0 - 442.5 = \text{Rs } 37.5\text{ crore}
$$

Adding the Year 1 operating cash flow ($85.50$ crore) to the abandonment proceeds ($480.00$ crore) gives the total value of the weak branch in **Year 1 rupees**:

$$
V_{1,\text{weak}} = 85.50 + 480.00 = \text{Rs } 565.50\text{ crore}
$$

Discounting once back to Year 0 at $12\%$ and subtracting the Year 0 outlay of Rs 500 crore:

$$
NPV_{\text{staged, weak}} = \frac{565.50}{1.12} - 500 = 504.91 - 500 = +\text{Rs } 4.91\text{ crore} \approx +\text{Rs } 4.9\text{ crore}
$$

Look at that remarkable transformation: even in the weak demand state, staging delivers a **positive** $NPV$ of $+\text{Rs } 4.9\text{ crore}$, completely eliminating the $-\text{Rs } 57.1\text{ crore}$ loss suffered by the full upfront build!

### Step 3: Roll Back to the Root Decision Node (Year 0)

Weighting the strong and weak Year 0 branch values by their $60\%$ and $40\%$ probabilities:

$$
\begin{aligned}
EMV_{\text{staged}} &= 0.60(190.05) + 0.40(4.91) = 114.03 + 1.96 = \text{Rs } 116.00\text{ crore} \\[6pt]
EMV_{\text{full}} &= 0.60(238.94) + 0.40(-57.13) = 143.36 - 22.85 = \text{Rs } 120.51\text{ crore} \quad (\approx \text{Rs } 120.6\text{--}121\text{ crore}) \\[6pt]
EMV_{\text{do nothing}} &= \text{Rs } 0\text{ crore}
\end{aligned}
$$

Under a pure risk-neutral $EMV$ rule at $p = 60\%$, the root decision node picks $\max(120.5, 116.0, 0) = \text{Rs } 120.5\text{ crore}$ (**Build Full Now**), winning by roughly Rs 4.5–5 crore on average. Yet as we are about to see, the risk-return trade-off and probability sensitivity tell a much deeper story. $\blacksquare$

## The Sunk Cost Fallacy at Abandonment Nodes

Before comparing the two strategies, let us pause to dismantle a classic psychological trap that frequently sabotages real-world abandonment decisions.

> [!example] Example: The Sunk Cost Trap on NovaTech's Abandonment Decision
> During the board review, a director argues: *"If demand is weak at the end of Year 1, we should abandon only if the resale offer exceeds the Rs 500 crore we originally paid for the half-scale line. Selling for Rs 480 crore locks in a Rs 20 crore loss, so we should hold instead."*
>
> Explain rigorously why this director's reasoning is wrong.

**Solution:**

At the end of Year 1, the Rs 500 crore spent at Year 0 is a **sunk cost**—the cash is already gone, and no future action (neither holding nor selling) can undo or recover that past expenditure. Rational economic decision-making at Year 1 must compare **only forward-looking values**:
- **Abandon now:** Receive Rs 480.0 crore immediately.
- **Hold and operate (Years 2–5):** Receive a continuation present value of only Rs 442.5 crore.

Refusing to sell for Rs 480 crore because it is below the historical Rs 500 crore cost forces shareholders to settle for Rs 442.5 crore instead—destroying an additional $480.0 - 442.5 = \text{Rs } 37.5\text{ crore}$ of value! Ignoring sunk costs makes NovaTech's shareholders Rs 37.5 crore wealthier at Year 1 (and actually leaves the weak branch with a net positive Year 0 $NPV$ of $+\text{Rs } 4.9\text{ crore}$ once Year 1's Rs 85.5 crore operating cash flow is included). $\blacksquare$

## The Risk-Return Trade-Off and Break-Even Probability ($p^*$)

Let us lay the full upfront build and the staged build side by side to see the complete strategic trade-off at $p = 60\%$:

| Decision Criterion | Build Full Now | Build Half, Then Decide (Staged) | Difference (Staged vs. Full) |
| :--- | :---: | :---: | :--- |
| **Expected Monetary Value ($EMV$)** | Rs 120.5 crore ($\approx 121$) | Rs 116.0 crore | $-\text{Rs } 4.5\text{--}5\text{ crore}$ (modest $EMV$ sacrifice) |
| **Strong-State $NPV$ (Upside)** | $+\text{Rs } 238.9\text{ crore}$ | $+\text{Rs } 190.1\text{ crore}$ | $-\text{Rs } 48.9\text{ crore}$ (forfeited Year 1 second-line CF) |
| **Weak-State $NPV$ (Downside)** | $-\text{Rs } 57.1\text{ crore}$ | $+\text{Rs } 4.9\text{ crore}$ | $+\text{Rs } 62.0\text{ crore}$ (massive downside protection) |
| **Probability of Loss ($P(NPV < 0)$)** | $40\%$ | **$0\%$** | Eliminates loss risk (creates a positive floor) |

Think of staging as an **insurance policy**—and as a way of **buying information**. By waiting one year before committing the second Rs 500 crore, NovaTech gives up roughly Rs 5 crore of expected value (and Rs 49 crore of best-case upside) in exchange for Rs 62 crore of downside protection, converting a Rs 57 crore loss into a positive Rs 5 crore floor and cutting its probability of loss from $40\%$ to **$0\%$**.

Naturally, whether the full build beats staging on $EMV$ depends heavily on management's estimated probability $p$ of strong demand. That motivates a vital sensitivity question: *at what exact break-even (crossover or flip-point) probability $p^*$ are both strategies tied on $EMV$?*

> [!theorem] Break-Even (Crossover) Probability Between Two Strategies
> Let Strategy $A$ (Full Build) deliver Year 0 payoffs $A_S$ in the strong state and $A_W$ in the weak state, and let Strategy $B$ (Staged Build) deliver $B_S$ and $B_W$, respectively. Setting $EMV_A(p^*) = EMV_B(p^*)$:
> $$
> \begin{aligned}
> p^* A_S + (1 - p^*) A_W &= p^* B_S + (1 - p^*) B_W \\
> p^* (A_S - A_W) + A_W &= p^* (B_S - B_W) + B_W \\
> p^* \big[(A_S - A_W) - (B_S - B_W)\big] &= B_W - A_W \\
> p^* &= \frac{B_W - A_W}{(A_S - A_W) - (B_S - B_W)}
> \end{aligned}
> $$

Substituting NovaTech's exact Year 0 branch values ($A_S = 238.94$, $A_W = -57.13$, $B_S = 190.05$, $B_W = 4.91$):

$$
\begin{aligned}
p^* &= \frac{4.91 - (-57.13)}{\big(238.94 - (-57.13)\big) - (190.05 - 4.91)} \\
    &= \frac{62.04}{296.06 - 185.14} = \frac{62.04}{110.92} \approx 0.559 \quad (\approx 56\%)
\end{aligned}
$$

The decision rule is crystal clear:
- **If $p > 55.9\%$:** Build Full Now has the higher $EMV$ (upside capture dominates).
- **If $p < 55.9\%$:** Build Half, Then Decide (Staged) has the higher $EMV$ (downside protection dominates).

Look at what this crossover analysis reveals to the board: management's current confidence of $p = 60\%$ sits **only $4.1$ percentage points** above the flip point $p^* = 55.9\%$! That means the full-build recommendation is **fragile**—even a slight downward revision in market confidence flips the mathematically optimal strategy to staging.

---

# 5.5 Integrated Risk-Aware Capital Allocation Framework and Governance

We have now built three distinct lenses on the exact same project: static $NPV$ ($\text{Rs } 140.2\text{ crore}$), continuous Monte Carlo simulation (mean $\text{Rs } 38\text{ crore}$, $P(\text{loss}) = 35\%$), and discrete multi-stage decision trees ($EMV_{\text{full}} = \text{Rs } 121\text{ crore}$ vs. $EMV_{\text{staged}} = \text{Rs } 116\text{ crore}$ with a zero-loss floor). Rather than competing, these tools synthesize into a unified board-level decision framework.

## The Three-Question Capital Allocation Framework

A complete, defensible investment recommendation must answer three questions simultaneously:

> [!summary] The Three-Question Framework for Risk-Aware Capital Allocation
> 1. **Is the project worth it on average?** Answered by $NPV$ and Decision Tree $EMV$. For Project A, expected value is positive across both models (spanning Rs 38 crore in the continuous skewed simulation to Rs 121 crore in the discrete demand tree). Both are valid: the simulation captures continuous asymmetric input risks, while the tree maps directly to discrete board-level staging options.
> 2. **How likely is it to go wrong?** Answered by **Monte Carlo Simulation**. Project A carries a $35\%$ probability of loss ($\approx 1\text{-in-}3$ chance), a $P_{10}$ downside of $-\text{Rs } 101\text{ crore}$, and a static base case sitting at the optimistic 82nd percentile.
> 3. **Can staging limit the downside?** Answered by **Decision Tree Rollback**. Staging sacrifices only $\approx \text{Rs } 5\text{ crore}$ of $EMV$ to eliminate downside loss ($40\% \to 0\%$) and convert a $-\text{Rs } 57\text{ crore}$ weak-state loss into a $+\text{Rs } 5\text{ crore}$ floor.

## Strategic Recommendation, Governance, and Bridge to Real Options

Applying this three-question synthesis to NovaTech yields a sharp board-level verdict: **proceed with Project A, but force the board to explicitly declare its risk appetite.** Either approve the full build to chase the Rs 121 crore expected prize while consciously accepting a roughly $1\text{-in-}3$ chance of loss, or approve the staged build to secure a guaranteed zero-loss floor for an insurance cost of just Rs 5 crore in expected value.

Equally important, risk-aware analysis is **not a set-and-forget exercise**—it establishes an ongoing **governance framework** across the project's lifecycle. Concretely, management must institute formal demand reviews and post-audits (for instance, at designated checkpoints such as Year 1 for expansion/abandonment and a formal Year 3 checkpoint). Whenever realized demand trends below the $56\%$ confidence threshold, staging transitions from a theoretical hedge into an active operational directive: freeze expansion to preserve capital. If demand confirms strength, execute expansion with confidence.

> [!note] Bridge to Week 6: From Decision Tree Branches to Real Options
> Take a step back and recognize what the branches in our decision tree truly represent: the managerial rights (without obligation) to **expand** a plant in strong markets, **abandon** an asset for salvage in weak markets, or **delay** construction until uncertainty resolves. Those rights are not merely arrows on a tree—they are **real options**. In Week 6, we transition from decision-tree rollback to formal **real options valuation**, using option pricing models to put an exact financial price on managerial flexibility and determine when waiting to invest is mathematically worth more than building today.

---

# 5.6 Experiential Learning (EL) Lab Guide and Excel Modeling Conventions

Week 5's hands-on Excel lab (`AFA1_Week5_Lab_Data.xlsx`) implements both the 1,000-trial Monte Carlo simulation (Part A) and the two-stage decision tree rollback with crossover analysis (Part B) directly on top of NovaTech's Project A model. Understanding its sheet architecture, exact formula syntax, and built-in reconciliation checks ensures clean, audit-ready financial models.

## Workbook Architecture and Universal Conventions

The workbook is organized into four linked tabs (all values in Rs crore, $r = 12\%$, $t = 25\%$, 5-year project life, year-end cash flows):

1. **`Project A Base` (Given Drivers):** Holds the deterministic Week 4 cash flow build (`-1,000 | 210 | 270 | 315 | 330 | 535`), discount factors `=1/(1+$B$11)^t`, and base $NPV = 140.25$. Every subsequent sheet references these driver cells directly—never hardcode numbers where a formula belongs.
2. **`Simulation` (Part A — 1,000-Trial Monte Carlo):** Contains the triangular input block, the analytical expected-input $NPV$ check, the summary output block, and a 1,000-row trial table (rows 24 to 1,023).
3. **`Histogram` (Part A Continued):** Bins the 1,000 simulated $NPV$s into Rs 50 crore intervals from $-\text{Rs } 350\text{ crore}$ to $+\text{Rs } 400\text{ crore}$ and feeds a live histogram chart.
4. **`Decision Tree` (Part B — Staged Alternative):** Holds the state cash flows, a 10-step rollback template, break-even probability $p^*$, and an $EMV$-vs.-probability sensitivity table feeding a crossover chart.

## Part A: Excel Implementation of Monte Carlo Simulation and Histogram

- **One `RAND()` Per Uncertain Input:** Columns `B`, `C`, and `D` store independent uniform draws `=RAND()` (`u1` for revenue factor, `u2` for outlay, `u3` for cannibalization). *Critical rule:* never call `RAND()` twice inside a single triangular draw formula—Excel evaluates each `RAND()` independently, yielding two different random numbers and corrupting the inverse CDF!
- **Triangular Inverse CDF Formula:** Given minimum `a`, most likely `m`, maximum `b`, and uniform cell `u`:
  ```excel
  =IF(u < (m - a)/(b - a), a + SQRT(u*(b - a)*(m - a)), b - SQRT((1 - u)*(b - a)*(b - m)))
  ```
- **Compact Trial NPV Formula:** Rather than repeating a 6-column cash flow table 1,000 times, each trial row computes its $NPV$ in one cell using `SUMPRODUCT` over the five annual base revenues, the trial's simulated revenue factor (`E24`), simulated outlay (`F24`), simulated cannibalization (`G24`), and the base sheet's discount factors (`C21:G21`), plus discounted Year 5 recoveries:
  ```excel
  =-F24 + SUMPRODUCT(('Project A Base'!$C$14:$G$14*E24*'Project A Base'!$B$6 - G24)*(1 - 'Project A Base'!$B$9) + 'Project A Base'!$B$8*'Project A Base'!$B$9, 'Project A Base'!$C$21:$G$21) + 'Project A Base'!$B$10*'Project A Base'!$G$21
  ```
- **Output Block Formulas (over `$H$24:$H$1023`):**
  - Mean $NPV$: `=AVERAGE($H$24:$H$1023)` (reconciles closely with the analytical `NPV at expected inputs` $\approx 39.3$ crore because the model is linear).
  - Median $NPV$: `=MEDIAN($H$24:$H$1023)`.
  - Standard Deviation: `=STDEV.P($H$24:$H$1023)`.
  - Tail Percentiles: `=PERCENTILE.INC($H$24:$H$1023, 0.1)` ($P_{10}$) and `=PERCENTILE.INC($H$24:$H$1023, 0.9)` ($P_{90}$).
  - Probability of Loss: `=COUNTIF($H$24:$H$1023, "<0") / COUNT($H$24:$H$1023)`.
  - Share Above Base Case (`140.2`) & Base-Case Percentile: `=COUNTIF($H$24:$H$1023, ">140.2") / COUNT($H$24:$H$1023)` and `=1 - [share above]`.
- **Recalculation Behavior:** Pressing `F9` redraws every `RAND()` cell, so summary point estimates move by Rs 1–2 crore across runs, while the skewed distribution shape and $\approx 35\%$ probability of loss remain stable (hence lab self-checks specify ranges rather than exact single values).
- **Histogram Band Counts & Reconciliation:** Each Rs 50 crore band (`Lower` in column `A`, `Upper` in column `B`) uses:
  ```excel
  =COUNTIFS(Simulation!$H$24:$H$1023, ">="&A5, Simulation!$H$24:$H$1023, "<"&B5)
  ```
  Self-checks: total counts must sum to `1,000` ($100\%$), and the sum of the seven negative loss bands (`-350 to -300` through `-50 to 0`) must equal `P(NPV < 0)` on the `Simulation` tab identically.

## Part B: Excel Implementation of the 10-Step Decision Tree Rollback

The `Decision Tree` sheet standardizes rollback into ten sequential cells (all referencing live state cash flows in rows 15–18 and inputs in `B5:B13`):

| Rollback Step | Modeling Logic / Formula Structure | Target Check (Rs crore) |
| :--- | :--- | :---: |
| 1. Strong, Year 1: $PV_1$ of half line (Years 2–5) | `=C17/(1+$B$13)+D17/(1+$B$13)^2+E17/(1+$B$13)^3+F17/(1+$B$13)^4` | `579.1` |
| 2. Strong, Year 1: Net value of expanding | `Step 1 - Expansion Outlay (500)` | `79.1` |
| 3. Strong branch value at Year 1 | `CF1 (row 17) + Step 1 + MAX(Step 2, 0)` | `772.9` |
| 4. Strong branch value today (Year 0) | `Step 3 / (1 + r) - 500` | `190.1` |
| 5. Weak, Year 1: $PV_1$ of holding (Years 2–5) | Same 4-term discounting applied to row 18 | `442.5` |
| 6. Weak, Year 1: Best of hold or abandon | `=MAX(Step 5, Abandonment Value 480)` | `480.0` (Abandon) |
| 7. Weak branch value today (Year 0) | `(CF1 of row 18 + Step 6) / (1 + r) - 500` | `4.9` |
| 8. $EMV$ of Build Half, Then Decide | `p * Step 4 + (1 - p) * Step 7` | `116.0` |
| 9. $EMV$ of Build Full Now | `p * G15 + (1 - p) * G16` | `120.6` (`120.5` exact) |
| 10. Root Decision | `=MAX(Step 9, Step 8, 0)` | `120.5` (Full at $p=0.6$) |

Finally, the sheet computes the algebraic break-even probability $p^* = \frac{B_W - A_W}{(A_S - A_W) - (B_S - B_W)}$ (check: `0.559`), the margin $p - p^*$ (`+0.041`, showing full build barely leads at management's $60\%$ estimate), and evaluates both strategies' $EMV$ across $p \in \{0.30, 0.40, 0.50, 0.56, 0.60, 0.70, 0.80\}$ to plot the crossover chart visually highlighting the $55.9\%$ flip point.

---

# Skeleton Index

## 5.1 Risk in Investment Decisions and the Limitations of Static NPV

### Refresher: Project A Base-Case Cash Flow Architecture
**After-Tax Cash Flow, Cannibalization, and Depreciation Tax Shield**
- Define cannibalization in capital budgeting and explain why it must be reflected in incremental cash flows.
- Explain why depreciation affects cash flows despite being a non-cash accounting expense.
- Derive the formula for incremental $EBITDA_t$, the annual depreciation tax shield, and total after-tax cash flow $CF_t$.
- Demonstrate the cash-saving effect of a depreciation tax shield by comparing two firms with identical $EBITDA$ and tax rate but different depreciation charges.
- State the core limitation of interpreting a single static base-case $NPV$ as a guaranteed project outcome.

### The Three Doors of Risk in Capital Budgeting
**Sources of Uncertainty in NPV**
- Identify and explain the three distinct doors through which risk enters an $NPV$ calculation.
- Explain how forecast risk enters cash flows and how sensitive Project A is to demand and outlay changes.
- Explain what the discount rate represents from both a capital-structure (blended debt-and-equity cost) perspective and a risk-free-rate-plus-risk-premium perspective.
- Analyze why two projects promising identical expected future cash flows but differing in risk should or should not be discounted at the same rate.
- Explain the double penalty imposed by timing risk on project valuation.

### Why the Standard NPV Decision Rule Fails: Project A vs. Project B
**Worked Example: Comparing Two Positive-NPV Projects at NovaTech**
- NovaTech is evaluating two capital proposals at its $12\%$ hurdle rate:
  - **Project A (New Manufacturing Plant):** Base-case $NPV = \text{Rs } 140\text{ crore}$; scenario outcomes range from $-\text{Rs } 16\text{ crore}$ (pessimistic) to $+\text{Rs } 313\text{ crore}$ (optimistic).
  - **Project B (Automation Retrofit for an Existing Line):** Base-case $NPV = \text{Rs } 108\text{ crore}$; worst-case $NPV = +\text{Rs } 86\text{ crore}$; total scenario span $= \text{Rs } 46\text{ crore}$.
  Compare both projects under the standard $NPV$ decision rule versus a risk-aware lens.

### Traditional Risk Adjustments and Why They Remain Incomplete
**Scenario Analysis, Sensitivity Analysis, RADR, and Certainty Equivalents**
- Distinguish between sensitivity analysis and scenario analysis, and explain where scenario bounds originate in corporate practice.
- Compare the Risk-Adjusted Discount Rate ($RADR$) method and the Certainty Equivalent ($CE$) method in terms of which part of the $NPV$ formula each adjusts.
- Evaluate why scenario analysis, $RADR$, and $CE$ adjustments remain incomplete for answering board-level risk questions.

## 5.2 Monte Carlo Simulation for Project Risk Analysis

### The Five-Step Monte Carlo Simulation Framework
**Simulation Methodology**
- Outline the five structured steps required to execute a Monte Carlo simulation in project appraisal.
- Explain why analysts simulate only selected key risk drivers rather than every line item in a cash flow model.

### The Triangular Distribution: Workhorse of Project Appraisal
**Parameters, Mean, Skewness, and Inverse Transform Sampling**
- Define the triangular distribution, state its three parameters, and explain why it is widely preferred over the normal distribution in project appraisal.
- State the formula for the expected value $E[X]$ of a triangular distribution and analyze the relationship between $E[X]$ and the mode $m$ under symmetry versus skewness.
- Derive or state the piecewise inverse cumulative distribution function $X(u)$ used to convert a uniform random draw $u \sim U(0, 1)$ into a triangularly distributed sample.

### Worked Case: Simulating NovaTech's Project A
**Worked Example: NovaTech Project A — Input Asymmetry and Expected NPV Reconciliation**
- Consulting NovaTech's domain teams yields the following triangular input ranges for Project A (all other base-case drivers remain fixed at $m_{\text{EBITDA}} = 20\%$, $D = \text{Rs } 180\text{ crore/year}$, $t = 25\%$, Year 5 recoveries $= \text{Rs } 175\text{ crore}$, $r = 12\%$, base revenues Years 1–5 $= 1,300, 1,700, 2,000, 2,100, 2,300$ Rs crore, base-case $NPV = \text{Rs } 140.25\text{ crore}$):
  1. **Revenue Factor ($\times$ base forecast):** Minimum $a = 0.75$, Most Likely $m = 1.00$, Maximum $b = 1.15$.
  2. **Initial Capital Outlay (Rs crore):** Minimum $a = 950$, Most Likely $m = 1,000$, Maximum $b = 1,200$.
  3. **Annual Cannibalization (Rs crore/year):** Minimum $a = 20$, Most Likely $m = 40$, Maximum $b = 80$.
  **(a)** Compute the expected value $E[X]$ of each uncertain input and identify the direction of skewness.
  **(b)** Analytically decompose the divergence between the static base-case $NPV$ and the expected $NPV$, and compare it with the Monte Carlo simulation mean.

### Reading the Simulation Output: Distribution Shape and Key Risk Metrics
**Output Interpretation and Misconceptions**
- Define and interpret each core Monte Carlo summary metric: mean $NPV$, median $NPV$, standard deviation $\sigma$, $P_{10}$ and $P_{90}$ percentiles, probability of loss $P(NPV < 0)$, and percentile rank of the static base case.
- Explain how an $NPV$ histogram is constructed from simulation trials and how loss bands relate to $P(NPV < 0)$.
- Critically evaluate the claim that a Monte Carlo simulation must be erroneous whenever its mean $NPV$ differs substantially from the static base-case $NPV$, and analyze whether randomness itself destroys value.
- Clarify the roles of the project finance team versus the data scientist/analyst, and state what simulation can and cannot guarantee regarding future returns.

## 5.3 Sequential Decisions, Decision Trees, and Expected Monetary Value (EMV)

### Probability States and Expected Monetary Value (EMV)
**Foundations and Limitations of EMV**
- Define an outcome, a state, and the conditions required of state probabilities $p_1, \dots, p_k$.
- State the general and two-state formulas for Expected Monetary Value ($EMV$).
- Interpret $EMV$ as a long-run average and explain why a firm executing a single project will not literally realize the $EMV$.
- Analyze the primary theoretical limitation of $EMV$ with respect to risk neutrality versus risk aversion, and state what additional risk metrics must accompany $EMV$ in board presentations.

### Decision Tree Anatomy and Rollback (Backward Induction)
**Nodes and Rollback Mechanics**
- Compare decision nodes, chance nodes, and end nodes in terms of symbol, who controls them, and the mathematical valuation rule applied to each.
- State the Fundamental Law of Decision Trees governing construction direction, rollback (backward induction) direction, and time-value-of-money discounting across year boundaries.

### Worked Examples: Full-Build EMV, the Year-Mixing Trap, and Pilot Staging
**Worked Example: Full-Plant Commitment EMV for NovaTech Project A**
- Suppose NovaTech commits Rs 1,000 crore at Year 0 to build the full Project A plant immediately. Market demand resolves into one of two states:
  - **Strong Demand ($p = 0.60$, revenues $+10\%$ above base):** $NPV = +\text{Rs } 239\text{ crore}$ (exact: $+\text{Rs } 238.94\text{ crore}$).
  - **Weak Demand ($1 - p = 0.40$, revenues $-20\%$ below base):** $NPV = -\text{Rs } 57\text{ crore}$ (exact: $-\text{Rs } 57.13\text{ crore}$).
  Both payoffs are stated in Year 0 rupees. Compute the $EMV$ of building the full plant now, and analyze why it differs from the base-case $NPV$ of Rs 140.2 crore.

**Worked Example: Avoiding the Year-Mixing Trap in Decision Tree Rollback**
- A NovaTech manager evaluates a chance node occurring at the **end of Year 1** with two equiprobable ($50\%$ each) branches worth Rs 800 crore and Rs 400 crore in Year 1 rupees. The plant leading to this node requires an initial outlay of Rs 500 crore at **Year 0**, and the cost of capital is $r = 12\%$. The manager calculates $0.5(800) + 0.5(400) = 600$, immediately subtracts the Rs 500 crore outlay, and reports a net value of Rs 100 crore. Identify the flaw in the manager's calculation and compute the true Year 0 $NPV$.

**Worked Example: Illustrative Pilot-Stage Value of Flexibility (Module Opening Preview)**
- Instead of committing all-in at Year 0 for an expected $NPV$ of Rs 140 crore (with a $35\%$ probability of loss), management spends Rs 100 crore on a pilot facility to observe market demand. At the Year 1 chance node (stated in present-value-equivalent terms), demand is high with $70\%$ probability (expand, yielding a downstream $EMV$ of Rs 420 crore) and low with $30\%$ probability (abandon and salvage Rs 50 crore). Compute the net $EMV$ of the pilot strategy and the implied value of staging flexibility.

## 5.4 Valuing Staged Investments and Managerial Flexibility

### Complete Worked Case: Full Build vs. Staged Half-Scale Strategy
**Worked Example: Two-Stage Decision Tree Rollback for NovaTech Project A**
- NovaTech evaluates two mutually exclusive ways to execute Project A at $r = 12\%$ and $t = 25\%$ (plus doing nothing, $NPV = 0$). Management estimates a $p = 60\%$ probability of **Strong Demand** (revenue factor $1.10\times$ base) and a $1 - p = 40\%$ probability of **Weak Demand** (revenue factor $0.80\times$ base). Annual after-tax cash flows (Rs crore) are:
  - Full Plant, Strong Demand: Years 1–5 $= 229.50, 295.50, 345.00, 361.50, 569.50$ (Year 0 outlay $= 1,000$; $NPV = +238.94$).
  - Full Plant, Weak Demand: Years 1–5 $= 171.00, 219.00, 255.00, 267.00, 466.00$ (Year 0 outlay $= 1,000$; $NPV = -57.13$).
  - Half-Scale Line, Strong Demand: Years 1–5 $= 114.75, 147.75, 172.50, 180.75, 284.75$.
  - Half-Scale Line, Weak Demand: Years 1–5 $= 85.50, 109.50, 127.50, 133.50, 233.00$.
  Under the **Staged Strategy**, NovaTech invests Rs 500 crore at Year 0 for one half-scale line. At the end of Year 1: if demand is strong, it may **Expand** by investing Rs 500 crore to add a mirroring second half-scale line (Years 2–5) or **Hold**; if demand is weak, it may **Hold** (Years 2–5) or **Abandon** by selling the line for Rs 480 crore after tax. Perform a complete rollback of the staged decision tree, determine the optimal Year 1 action in each demand state, compute the $EMV$ of the staged strategy versus the full build, and quantify the value of the abandonment option at Year 1.

### The Sunk Cost Fallacy at Abandonment Nodes
**Worked Example: The Sunk Cost Trap on NovaTech's Abandonment Decision**
- During the board review, a director argues: *"If demand is weak at the end of Year 1, we should abandon only if the resale offer exceeds the Rs 500 crore we originally paid for the half-scale line. Selling for Rs 480 crore locks in a Rs 20 crore loss, so we should hold instead."* Given a continuation present value of Rs 442.5 crore at Year 1, evaluate and refute the director's reasoning rigorously.

### The Risk-Return Trade-Off and Break-Even Probability ($p^*$)
**Strategic Trade-Off and Crossover Analysis**
- Compare committing to a full build immediately versus a staged half-scale strategy in terms of expected monetary value, upside capture, downside protection, and probability of loss.
- Explain the conceptual roles of staging as an insurance policy and as a mechanism to buy information.
- Derive the algebraic formula for the break-even (crossover) probability $p^*$ at which Strategy $A$ (full build) and Strategy $B$ (staged build) yield identical $EMV$.
- Compute $p^*$ for NovaTech's Project A, state the decision rule on either side of $p^*$, and evaluate the fragility of the recommendation given management's probability estimate.

## 5.5 Integrated Risk-Aware Capital Allocation Framework and Governance

### The Three-Question Capital Allocation Framework
**Synthesizing NPV, Simulation, and Decision Trees**
- State the three questions that a complete, risk-aware capital allocation recommendation must answer, and identify which analytical tool answers each question.
- Compare the roles of continuous Monte Carlo simulation versus discrete decision trees in board-level discussions.

### Strategic Recommendation, Governance, and Bridge to Real Options
**Lifecycle Governance and Real Options Intuition**
- Explain how a risk-aware recommendation translates into post-approval project governance (including demand reviews, post-audits, and threshold-triggered operational directives).
- Explain how the managerial choices embedded in decision tree branches (expansion, abandonment, deferral) connect to the concept of **real options**.

## 5.6 Experiential Learning (EL) Lab Guide and Excel Modeling Conventions

### Workbook Architecture and Universal Conventions
**Model Structure and Integrity Rules**
- Describe the four-sheet dependency structure of the Week 5 Excel lab workbook (`Project A Base`, `Simulation`, `Histogram`, `Decision Tree`) and state the core modeling conventions (cash flow timing, discounting, live formulas).

### Part A: Excel Implementation of Monte Carlo Simulation and Histogram
**Spreadsheet Mechanics and Reconciliation Checks**
- Explain why each uncertain input in a trial must reference exactly one `RAND()` cell rather than calling `RAND()` multiple times inside a single triangular draw formula.
- Write the Excel formula pattern for a triangular inverse CDF draw and identify the Excel functions used to compute mean, median, standard deviation, $P_{10}$, $P_{90}$, probability of loss, and base-case percentile.
- Explain why the simulated mean $NPV$ converges to the analytical $NPV$ evaluated at expected inputs for a linear cash flow model, and describe how recalculation (`F9`) affects point statistics versus distribution shape.
- State the Excel formula structure used to build the $NPV$ histogram and list the two reconciliation checks that validate the histogram counts.

### Part B: Excel Implementation of the 10-Step Decision Tree Rollback
**Rollback Workflow and Crossover Table**
- Outline the 10-step spreadsheet rollback sequence for a two-stage decision tree (covering strong-state expansion, weak-state abandonment, single-year discounting to Year 0, $EMV$ calculation, and root decision).
- Explain how to construct an $EMV$-against-probability table to visualize the crossover point between full commitment and staged investment.
