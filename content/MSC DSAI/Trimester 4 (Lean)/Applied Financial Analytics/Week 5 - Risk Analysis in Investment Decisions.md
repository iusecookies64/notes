> [!info] Lean Exam Briefing
> **The Big Picture:** Static Net Present Value ($\text{NPV}$) gives a comforting single number, yet it hides both the *odds of losing money* and the *value of changing your mind later*. Week 5 upgrades NovaTech's plant decision first with **Monte Carlo simulation** (mapping uncertainty) and then with **decision trees** (pricing staged flexibility)—before setting up **Week 6 (Real Options)** to fix the constant-discount-rate flaw.
> **Read Time:** ~7 min | **Full Deep-Dive:** [Open Original Note](<../../Trimester 4/Applied Financial Analytics/Week 5 - Risk Analysis in Investment Decisions.md>)

# The Big Picture: What This Week Is Really About

Imagine sitting on the board of **NovaTech Ltd**. A proposal lands on your desk: spend Rs 1,000 crore today to build a new manufacturing plant (**Project A**). The spreadsheet says static $\text{NPV} = \text{Rs } 140.25\text{ crore}$ at a $12\%$ **hurdle rate**. Green light, right? Not so fast. The very first question any sharp board member asks is the one a deterministic spreadsheet completely refuses to answer: *"What is the exact probability that we lose money?"*

That tension drives the entire story of Week 5. Week 4 taught you how to compute incremental cash flows and static $\text{NPV}$. This week exposes **two rigid fictions** baked into that static number: first, that a messy, uncertain five-year future can be collapsed into one point estimate; and second, that management becomes a frozen spectator after signing the Day 0 check ("now-or-never"). Everything you study flows naturally as each tool fixes one limitation and immediately reveals the next:

```mermaid
flowchart LR
    A["Static NPV (Rs 140 cr)"] --> B["Monte Carlo Sim (35% loss risk)"]
    B --> C["Decision Trees & Staging (0% loss floor)"]
    C --> D["3-Question Governance"]
    D --> E["Week 6: Real Options"]
```

First, **Section 5.1** diagnoses why static $\text{NPV}$ and classical patches (sensitivity, scenarios, $\text{RADR}$, certainty equivalents) fall short. **Section 5.2** breaks Fiction #1 using **Monte Carlo simulation**, swapping single-guess inputs for probability distributions (an engine Week 11 scales up to whole-firm valuation). **Sections 5.3 and 5.4** break Fiction #2 using **decision trees**, **Expected Monetary Value ($\text{EMV}$)**, and a staged half-scale plant with expand-or-abandon choices. **Section 5.5** brings all three tools into boardroom governance—and spots the theoretical crack that hands the baton to **Week 6 (Real Options Valuation)**. Finally, **Section 5.6** translates the entire pipeline into a four-tab Excel lab workbook.

---

# 5.1 Why Static NPV Breaks Under Uncertainty

Before hunting for risk, remember what we are actually discounting: **incremental after-tax cash flows**, never accrual accounting profits. At Year 0, capital splits into **$\text{CapEx}$** (long-lived physical assets) and **working capital** (inventory and net receivables, recovered tax-free at the end). During operations, you start with **$\text{EBITDA}$**, subtract **cannibalization** (profit stolen from your own existing products), tax it, and add back the **depreciation tax shield** ($D \cdot t$). Depreciation itself isn't a cash outflow—it is distinct from loan or intangible amortization—but tax authorities let you deduct it to shrink taxable **$\text{EBIT}$**, keeping real cash inside the firm. Compare two firms making Rs 100 crore $\text{EBITDA}$ at a $30\%$ tax rate: the one with Rs 25 crore of depreciation pays Rs 7.5 crore less tax and pockets Rs 77.5 crore instead of Rs 70 crore.

For NovaTech's **Project A** (Rs 900 cr CapEx $+$ Rs 100 cr working capital, $20\%$ $\text{EBITDA}$ margin, Rs 40 cr/yr cannibalization, Rs 180 cr/yr straight-line depreciation, $25\%$ tax rate, Rs 175 cr Year 5 recoveries, $r = 12\%$), the base-case cash flows (`-1,000 | 210 | 270 | 315 | 330 | 535`) sum in present value to **Rs 140.25 crore**.

## The Three Doors of Risk (and the Flaw of Averages)

Finance slightly overloads the word **risk**: formally, *risk* has estimable probabilities while *uncertainty* does not; practically, analysts measure **two-sided dispersion** ($\sigma$), while boards obsess over **downside risk**—loss probability $P(\text{NPV} < 0)$ and left-tail severity (like **Value at Risk [$\text{VaR}$]** cutoffs). In either sense, uncertainty sneaks into the $\text{NPV}$ formula through **three distinct doors**:

$$
\text{NPV} = -I_0 + \sum_{t=1}^{T} \frac{CF_t}{(1 + r)^t}
$$

In plain English, every project value balances upfront spending and future cash inflows (numerator) against required return (denominator) and wait time (exponent).

1. **Forecast Risk (Numerator & $I_0$):** Revenues, margins, cannibalization, and build costs are all guesses. On Project A, a $\pm 10\%$ demand swing moves $\text{NPV}$ by $\pm\text{Rs } 97\text{ crore}$, and construction swings move $I_0$ by $\pm\text{Rs } 200\text{ crore}$.
2. **Discount Rate Risk (Denominator $r$):** You can view the hurdle rate $r$ two equivalent ways—either as a blended cost of **debt and equity** (e.g., $75\%$ debt at $12\%$ plus $25\%$ equity at $15\%$ gives $12.75\%$), or as a **risk-free rate plus a risk premium** (like a 1-year GoI bond around $6.14\%$ plus extra yield for project risk, just as smaller banks pay $8.5\%$ versus $7\%$ at SBI, or an untested startup device demands more return than a successor iPhone). Because $(1 + r)^t$ compounds, a tiny $+2\text{ pp}$ bump in $r$ slices **Rs 130 crore** off Project A's $\text{NPV}$.
3. **Timing Risk (Exponent $t$):** Delays hit you with a **double penalty**—compounding discounts erode cash flows while pushing them further out where forecasts are blurrier.

Worse still, plugging "average" inputs into a spreadsheet triggers the **Flaw of Averages**, rooted in **Jensen's Inequality**:

$$
E[f(X)] \neq f(E[X])
$$

In plain English, for any nonlinear payoff (like a capped factory or an optional bailout), the *average outcome* does **not** equal the *outcome at the average input*. Imagine a plant that breaks even at 100 units, caps out at 110 units, and faces a 50/50 shot at 140 or 60 demand: average demand (100) falsely predicts zero profit, while true expected profit is strictly negative because upside is capped at $+10$ units and downside swallows all $-40$. Even in a *linear* model, plugging in **modes** (most likely guesses) instead of **means** biases $\text{NPV}$ whenever risks are skewed.

## Project A vs. Project B and Why Classical Patches Fall Short

Static $\text{NPV}$ also ignores dispersion. Compare **Project A** (new plant: base Rs 140 cr, worst $-\text{Rs } 16\text{ cr}$, best $+\text{Rs } 313\text{ cr}$, span Rs 329 cr) with **Project B** (automation retrofit: base Rs 108 cr, worst $+\text{Rs } 86\text{ cr}$, best $+\text{Rs } 132\text{ cr}$, span Rs 46 cr). The textbook rule blindly picks A. A risk-aware board pauses: A's outcome span is more than $7\times$ wider and can destroy capital, whereas B guarantees at least $+\text{Rs } 86\text{ crore}$.

Analysts historically reached for three quick fixes, yet all three stay trapped inside Fiction #1:

| Traditional Method | What It Actually Does | Core Blind Spot |
| :--- | :--- | :--- |
| **Sensitivity Analysis** | Moves **one** input at a time (shown as a **tornado diagram**). | Ignores variables moving together; no probabilities. |
| **Scenario Analysis** | Shifts **multiple** inputs into discrete Worst/Base/Best bundles (Project A: $-\text{Rs } 34.3\text{ cr}$ to $+\text{Rs } 257.6\text{ cr}$). | Tests only three hand-picked stories with zero probability weights. |
| **Risk-Adjusted Discount Rate ($\text{RADR}$)** | Adds a subjective risk surcharge to $r$ in the denominator. | Compounds exponentially over time, mispricing front-loaded hazards (like Year 0 overruns). |
| **Certainty Equivalent ($\text{CE}$)** | Shrinks risky numerator cash flows to guaranteed amounts and discounts at $r_f$. | Subjective adjustments; still outputs one point estimate with no $P(\text{NPV} < 0)$. |

None of these can tell the board whether a negative outcome is a $1\%$ freak event or a $35\%$ hazard. To answer *that*, we need simulation.

---

# 5.2 Monte Carlo Simulation: Mapping the Odds of Losing

Once you stop trusting a single scenario, the natural next move is **Monte Carlo simulation**: run Project A's cash flow model $1,000$ to $10,000$ times, drawing uncertain inputs simultaneously from probability distributions, and look at the full shape of possible $\text{NPV}$s.

## The Five-Step Engine & Choosing Distributions

Every Monte Carlo model follows five disciplined steps:
1. **Build the Base Model:** Verify the deterministic spreadsheet (Project A at $r = 12\%$).
2. **Isolate Key Risk Drivers:** Use a tornado chart to pick only high-impact unknowns—for Project A, **revenue factor**, **initial outlay**, and **annual cannibalization**—leaving statutory/structural parameters (tax rate, depreciation rule, hurdle rate) fixed.
3. **Assign Probability Distributions:** Match each driver to reality rather than forcing everything into a bell curve.
4. **Run the Simulation Engine:** Draw uniform random numbers $u \sim U(0, 1)$, translate them through each distribution's **inverse CDF**, and record $\text{NPV}_i$ across all trials.
5. **Communicate the Output:** Present both the **histogram** and **cumulative distribution function (CDF)** alongside mean, median, $\sigma$, tail percentiles ($P_{10}$, $P_{90}$), $P(\text{NPV} < 0)$, and the base case's percentile rank.

| Distribution | Best Used For | Key Intuition |
| :--- | :--- | :--- |
| **Normal** | Symmetric, unbounded noise (e.g., mature unit prices). | Equal upside and downside tails. |
| **Lognormal** | Strictly positive, right-skewed drivers (commodity prices, CapEx overruns). | Can't go below zero; long overrun tail. |
| **Uniform** | Pure bounded ignorance (only min and max known). | Every value in range is equally likely. |
| **Triangular / PERT** | Expert estimates of worst, most likely, and best cases. | Captures skewness intuitively; PERT smooths the triangular corners. |

> [!warning] Don't Forget Correlation
> The baseline engine draws inputs independently, yet real-world storms hit together—stagflation causes CapEx overruns *at the same time* demand falls, and booming sales often push cannibalization up. Assuming independence can dangerously understate tail loss risk $P(\text{NPV} < 0)$; correlated simulations fix this with correlation matrices or copulas.

## The Triangular Distribution & Project A's Reality Check

The **triangular distribution** $\text{Triangular}(a, m, b)$ is the project-finance workhorse because managers intuitively think in three numbers: minimum ($a$), most likely mode ($m$), and maximum ($b$). Its mean is refreshingly simple:

$$
E[X] = \frac{a + m + b}{3}
$$

In plain English, the true average pulls *toward the longer tail*. When downside risks stretch further than upside hopes, the expected value sits strictly worse than management's "most likely" guess. Look at NovaTech's three expert ranges:

| Uncertain Input | Min ($a$) | Mode / Base ($m$) | Max ($b$) | True Mean ($E[X]$) | Direction of Skew |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Revenue Factor** | $0.75$ | $1.00$ | $1.15$ | $0.9667$ | Left-skewed (worse by $3.33\%$) |
| **Initial Outlay (Rs cr)** | $950$ | $1,000$ | $1,200$ | $1,050$ | Right-skewed (worse by Rs 50 cr) |
| **Cannibalization (Rs cr/yr)** | $20$ | $40$ | $80$ | $46.67$ | Right-skewed (worse by Rs 6.67 cr/yr) |

In *every single input*, the base-case mode leaned closer to the rosy side. Because Project A's all-in cash flow model is linear in these three inputs, those tiny shifts add up cleanly: lower expected revenue trims **Rs 32.90 cr**, higher expected outlay trims **Rs 50.00 cr**, and extra cannibalization trims **Rs 18.02 cr**. Subtract them from Rs 140.25 cr and you land right at **Rs 39.33 crore**—matching the 10,000-trial simulation mean of **Rs 38 crore** (and the 1,000-trial lab mean of **Rs 39 crore**) almost to the rupee!

Here is what the board actually sees across 10,000 trials (a **left-skewed** curve spanning roughly $-\text{Rs } 330$–$338\text{ cr}$ to $+\text{Rs } 362\text{ cr}$):
- **Mean $\text{NPV}$:** **Rs 38 crore**—still positive, yet over Rs 100 cr below the static plan.
- **Standard Deviation ($\sigma$):** **Rs 104 crore** (nearly $3\times$ the mean—huge swing!).
- **Middle $80\%$ Range:** $P_{10} = -\text{Rs } 101\text{ crore}$ (a $10\%$ chance of losing more than Rs 101 cr) to $P_{90} = +\text{Rs } 172\text{ crore}$.
- **Probability of Loss, $P(\text{NPV} < 0)$:** **$35\%$**—roughly a **1-in-3 chance** of destroying value.
- **Base-Case Rank:** Rs 140.2 cr sits at the **82nd percentile** (only an **$18\%$ chance** of even hitting the static pitch deck!).

> [!note] Randomness Doesn't Destroy Value—Skewness Does
> A common exam trap is claiming Monte Carlo mean must equal static base-case $\text{NPV}$ (or that uncertainty magically lowers average value). Neither is true: symmetric noise in a linear model keeps $E[\text{NPV}] = \text{Base NPV}$. Here, the Rs 102 cr plunge came entirely from **asymmetric downside skew** hidden inside the expert estimates.

A **simulation tornado (rank-correlation) chart** then ranks which input drives most of that variance. Simulation finally kills Fiction #1—yet it still assumes you blindly build the whole plant on Day 0 and never react. Time to break Fiction #2.

---

# 5.3 Decision Trees & EMV: Playing the Game Sequentially

Not every investment is an indivisible, all-or-nothing bet like paying Rs 25 lakh for IIM Ahmedabad tuition regardless of how hiring looks a year later. In industry, smart managers use **staged commitment (phase-gate funding)**—like venture tranche financing. Build a pilot or half-scale line, watch Year 1 demand unfold, and *then* decide whether to double down or bail out. **Decision trees** turn that sequential game into a picture you can actually solve.

## States, EMV, and Tree Anatomy

A **state** describes the world (Strong or Weak demand), and states must be **mutually exclusive** and **collectively exhaustive** (probabilities sum to $1$). Given state probabilities $p_i$ and payoffs $V_i$, **Expected Monetary Value ($\text{EMV}$)** is simply the probability-weighted average:

$$
\text{EMV} = \sum_{i=1}^{k} p_i V_i
$$

In plain English, it is the long-run average payoff if you could replay this exact gamble forever. That exposes a vital caveat: **$\text{EMV}$ assumes risk neutrality** (it treats a sure Rs 121 cr the same as a $60/40$ coin flip between $+\text{Rs } 239\text{ cr}$ and $-\text{Rs } 57\text{ cr}$). Real boards are **risk averse**, so always pair $\text{EMV}$ with loss probability and downside severity.

| Node Type | Symbol | Who Controls It? | Rollback Rule |
| :--- | :---: | :--- | :--- |
| **Decision Node** | Square ($\square$) | Management | **Maximum (`MAX`):** pick the richest branch (no probabilities). |
| **Chance Node** | Circle ($\bigcirc$) | Market / Nature | **Expectation (`EMV`):** weighted average $\sum p_i V_i$. |
| **Terminal Node** | Triangle ($\triangle$) | Already resolved | Holds the ending cash flow or $\text{NPV}$. |

The **Fundamental Law of Decision Trees** is pure backward induction:
1. **Build forward** in time (left to right).
2. **Solve backward** via **rollback** (right to left), taking `MAX` at squares and `EMV` at circles.
3. **Respect the calendar:** keep every node in the *rupees of its own date*, subtract outlays in the year paid, and discount **once by $(1 + r)$** each time you cross a year boundary backward.

## Three Quick Lessons From the Worked Examples

1. **Full-Build $\text{EMV}$ Exposes Asymmetry:** With a $60\%$ chance of Strong Demand ($+\text{Rs } 238.94\text{ cr}$) and a $40\%$ chance of Weak Demand ($-\text{Rs } 57.13\text{ cr}$), committing fully to Project A yields $\text{EMV}_{\text{full}} = \text{Rs } 120.51\text{ crore}$ ($\approx 120.6\text{ cr}$). That trails the static Rs 140.2 cr base case because weak demand hurts way more ($-197$ cr) than strong demand helps ($+99$ cr)—plus you carry a $40\%$ chance of losing Rs 57 cr.
2. **The Year-Mixing Trap:** Suppose a Year 1 chance node pays 50/50 Rs 800 cr or Rs 400 cr (Year 1 rupees) after a Rs 500 cr Year 0 outlay ($r = 12\%$). Subtracting carelessly gives $600 - 500 = \text{Rs } 100\text{ crore}$—wrong! Discounting first gives $600/1.12 - 500 = \text{Rs } 35.71\text{ crore}$. Mixing dates overstated value by **Rs 64.3 crore**.
3. **Pilots Buy Information & Convexity:** Experiments (pilot plants, market tests) create **Value of Information**, which combines with adaptive choices to deliver **Value of Flexibility** ($\text{Flexible Value} - \text{Static Value}$). In the module's quick preview—spending Rs 100 cr on a pilot with a $70\%$ chance to expand ($420$ cr) and $30\%$ chance to salvage ($50$ cr)—net $\text{EMV}$ jumps to Rs 209 cr, worth **Rs 69 crore** above static Project A. Notice the flip: optionality makes payoffs **convex**, turning Jensen's Inequality from a penalty into a **value creator**.

---

# 5.4 Staged Investments: Trading a Little Upside for a Safety Net

Now let's run the full, no-shortcuts NovaTech showdown: **Build Full Now** (Rs 1,000 cr at Year 0) versus **Build Half, Then Decide** (Rs 500 cr at Year 0 for a half-scale line scaled at $50\%$, learn Year 1 demand, then adapt). Staging pits the **opportunity cost of waiting** (missing half a boom year's cash flows) against **downside protection** (not overbuilding in a bust).

Rolling the two-stage tree back at $r = 12\%$ produces a crystal-clear optimal game plan at Year 1:
- **If Strong Demand hits ($p = 0.60$):** Holding one half-scale line has a **continuation value** (PV of Years 2–5) of Rs 579.1 cr. Building a mirroring second line costs Rs 500 cr—a net Year 1 gain of **$+\text{Rs } 79.1\text{ crore}$**—so management chooses **Expand**. Rolled back to Year 0, this branch delivers **$+\text{Rs } 190.1\text{ crore}$** (Rs 48.9 cr lower than the full build, the cost of waiting a year).
- **If Weak Demand hits ($1 - p = 0.40$):** Keeping the half-scale line yields a continuation value of only Rs 442.5 cr, while selling (abandoning) it fetches Rs 480.0 cr after tax. Management chooses **Abandon**, worth **Rs 37.5 crore** at Year 1. Rolled back to Year 0, that turns a $-\text{Rs } 57.1\text{ cr}$ disaster into a **$+\text{Rs } 4.9\text{ crore}$ positive floor**!

> [!warning] Defeating the Sunk Cost Fallacy
> What if a director objects: *"Don't sell at Rs 480 cr—we paid Rs 500 cr, so selling locks in a Rs 20 cr loss!"* That is the textbook **sunk cost fallacy**. At Year 1, the Rs 500 cr spent at Year 0 is gone forever whether you hold or sell. Your only forward-looking choice is Rs 480.0 cr cash today versus Rs 442.5 cr of future value. Refusing to sell literally burns **Rs 37.5 crore** of shareholder wealth.

## The Head-to-Head Scorecard & Crossover Probability ($p^*$)

| Decision Criterion | Build Full Now | Build Half, Then Decide | Staged vs. Full Difference |
| :--- | :---: | :---: | :--- |
| **Expected Monetary Value ($\text{EMV}$)** | **Rs 120.5 cr** | Rs 116.0 cr | $-\text{Rs } 4.5\text{--}5\text{ cr}$ (tiny insurance cost) |
| **Strong-State $\text{NPV}$ (Upside)** | $+\text{Rs } 238.9\text{ cr}$ | $+\text{Rs } 190.1\text{ cr}$ | $-\text{Rs } 48.9\text{ cr}$ (forfeited Year 1 CF) |
| **Weak-State $\text{NPV}$ (Downside)** | $-\text{Rs } 57.1\text{ cr}$ | **$+\text{Rs } 4.9\text{ cr}$** | **$+\text{Rs } 62.0\text{ cr}$** (downside shield) |
| **Probability of Loss** | $40\%$ | **$0\%$** | Loss risk wiped out |

Relative to a *rigid* half-scale plant ($\text{EMV} = \text{Rs } 60.26\text{ cr}$), the expand/abandon options add **$+\text{Rs } 55.74\text{ cr}$** of flexibility value. Relative to the *full* build, staging acts like cheap insurance: you give up roughly **Rs 5 crore** of $\text{EMV}$ to buy **Rs 62 crore** of downside protection and slash loss probability from $40\%$ to **$0\%$**.

Even better, how confident do you have to be in Strong Demand before **Build Full** beats **Staged** on pure $\text{EMV}$? Equating $\text{EMV}_A(p^*) = \text{EMV}_B(p^*)$ gives the **break-even (crossover) probability**:

$$
p^* = \frac{B_W - A_W}{(A_S - A_W) - (B_S - B_W)}
$$

In plain English, the numerator is staging's **downside protection**, and the denominator is **upside sacrifice plus downside protection** (how much staging narrows the best-to-worst spread). Plugging in NovaTech's Year 0 payoffs yields $p^* = \frac{62.04}{110.92} \approx \mathbf{55.9\%}$ ($\approx 56\%$).
- If $p > 55.9\%$: **Build Full** wins on $\text{EMV}$.
- If $p < 55.9\%$: **Staged Build** wins on $\text{EMV}$.

At management's $60\%$ guess, the full-build lead rests on a razor-thin **$4.1\text{ percentage point}$ cushion**! If optimism is even slightly overstated, staging wins outright—even for a risk-neutral investor.

---

# 5.5 Capital Allocation Governance & the Bridge to Real Options

Real executive **capital allocation** weaves all three tools together into one disciplined boardroom checklist—the **Three-Question Framework**:

| Board Question | Tool That Answers It | NovaTech Project A Verdict |
| :--- | :--- | :--- |
| **1. Is it worth it on average?** | Static $\text{NPV}$ & Decision Tree $\text{EMV}$ | Yes (Rs 38 cr skewed sim mean; Rs 121 cr tree $\text{EMV}$). |
| **2. How likely is it to go wrong?** | **Monte Carlo Simulation** | $35\%$ loss risk, $P_{10} = -\text{Rs } 101\text{ cr}$, base case at 82nd pct. |
| **3. Can staging limit the downside?** | **Decision Tree Rollback** | Yes—give up $\sim$Rs 5 cr $\text{EMV}$ to cut loss risk $40\% \to 0\%$. |

The recommendation depends explicitly on NovaTech's **risk appetite**: take the Rs 1,000 cr full build and stomach a ~1-in-3 loss chance, or stage at half scale for a Rs 5 cr insurance fee and a zero-loss floor. Whichever path the board signs, governance doesn't end on Day 0—teams must run **post-audits** comparing actual cash flows against frozen forecasts at Year 1 and Year 3, with a pre-set trigger freezing expansion if Year 1 demand confidence dips below $56\%$.

> [!summary] The Theoretical Crack That Launches Week 6
> Look back closely at Section 5.4: we priced staging using (1) **subjective probabilities** ($p = 60\%$) and (2) **one constant $12\%$ discount rate** at every node. Wait—an abandonment floor *cuts* risk (making cash flows safer than $12\%$), while an expansion option acts like a leveraged growth claim (*riskier* than $12\%$). Re-estimating discount rates node by node is impossible in practice. Rights (without obligations) to **expand, abandon, or defer** are **real options**—and **Week 6 (Real Options Valuation)** solves this exact flaw with **risk-neutral binomial lattices**.

---

# 5.6 Inside the Excel Lab (`AFA1_Week5_Lab_Data.xlsx`)

The Excel lab builds both engines cleanly across four linked tabs using year-end cash flows and locked **absolute cell references** (like `$B$11`) pointing back to `Project A Base` (`-1,000 | 210 | 270 | 315 | 330 | 535`, $\text{NPV} = 140.25$):

- **`Simulation` & `Histogram` (Part A — 1,000 Trials):** Store exactly **one `=RAND()` cell** per uncertain input—never call `RAND()` twice inside an `IF` statement, or Excel draws two different random numbers and breaks the triangular inverse CDF formula! Evaluate each trial's multi-year after-tax $\text{NPV}$ in a single `SUMPRODUCT` cell, then summarize with `AVERAGE`, `MEDIAN`, `STDEV.P`, `PERCENTILE.INC`, and `COUNTIF`. Pressing `F9` redraws finite-sample noise (shifting metrics by Rs 1–2 cr) while keeping the left-skewed shape and $\approx 35\%$ loss risk. Build histogram bins with half-open `COUNTIFS` (`>= Lower` and `< Upper`) so boundary values aren't double-counted; self-check that counts sum to $1,000$ and negative bins match $P(\text{NPV} < 0)$.
- **`Decision Tree` (Part B — 10-Step Rollback):** Compute Year 1 continuation PV for Strong (`579.1`) and Weak (`442.5`), take `MAX` for Expand (`+79.1` net) and Abandon (`480.0`), discount once by `(1 + r)` before subtracting the Year 0 Rs 500 cr outlay (`190.1` and `4.9`), compute `EMV` for Staged (`116.0`) vs. Full (`120.5`), and pick `MAX(Full, Staged, 0)`. Finish with the break-even formula (`0.559`) and a sensitivity table across $p = 30\%$ to $80\%$ plotting the crossover chart.

---

# Exam Cheat Sheet: Key Points to Write

## Key Terms & Plain-English Meanings

| Term / Acronym | Plain-English Meaning |
| :--- | :--- |
| **Depreciation Tax Shield ($D \cdot t$)** | Real cash saved each year because non-cash depreciation lowers taxable $\text{EBIT}$. |
| **Hurdle Rate ($r$)** | Minimum return demanded by debt and equity investors; cost of capital ($r_f$ + risk premium). |
| **Flaw of Averages / Jensen's Inequality** | For nonlinear payoffs, $E[f(X)] \neq f(E[X])$—average inputs hide capped upside or downside shocks. |
| **$\text{RADR}$ / Certainty Equivalent ($\text{CE}$)** | Traditional patches adjusting denominator ($r$) or numerator ($CF_t$); still single-point estimates. |
| **Triangular Distribution $(a, m, b)$** | Min, mode, max distribution for expert estimates; mean $(a+m+b)/3$ shifts toward the longer tail. |
| **$\text{VaR}$ / $P_{10}$ Tail Cutoff** | Downside severity gauge; e.g., $P_{10} = -\text{Rs } 101\text{ cr}$ means a $10\%$ chance of losing more than Rs 101 cr. |
| **$\text{EMV}$** | Probability-weighted average payoff ($\sum p_i V_i$); assumes **risk neutrality**, unlike risk-averse boards. |
| **Rollback (Backward Induction)** | Solve trees right-to-left: `MAX` at decision ($\square$), `EMV` at chance ($\bigcirc$), discount once per year. |
| **Continuation Value** | Present value at an interim node of keeping the asset running over remaining years (e.g., Rs 442.5 cr). |
| **Sunk Cost** | Past, irrecoverable spending (Year 0 Rs 500 cr); irrelevant to forward-looking abandon/hold choices. |
| **Break-Even Probability ($p^*$)** | Strong-demand probability where Full Build and Staged Build tie on $\text{EMV}$ ($55.9\%$ for NovaTech). |
| **Value of Information / Flexibility** | Extra value created by learning early (pilots) and adapting (expand/abandon) instead of locking in. |
| **Post-Audit** | Comparing realized cash flows against frozen forecasts (e.g., Year 1 & Year 3) to govern spending. |

## If Asked in the Exam

1. **"Why isn't positive static $\text{NPV}$ enough—and why don't scenarios/$\text{RADR}$/$\text{CE}$ solve it?"**
   Hit the **two rigid fictions** (single point estimate + passive management), **three doors of risk** (forecast, discount rate compounding, timing double penalty), **Flaw of Averages / Jensen's Inequality**, Project A vs. B (same positive sign, $7\times$ wider span), and why scenarios lack probabilities while $\text{RADR}$ compounds exponentially and both still hide $P(\text{NPV} < 0)$.
2. **"Walk through a Monte Carlo simulation and interpret Project A's surprising Rs 38 cr mean."**
   Outline the **5-step framework** (tornado to pick key drivers, inverse CDF, correlation caveat). Emphasize **triangular skewness** pulling all three means worse than base modes ($140.25 - 32.90 - 50.00 - 18.02 \approx \text{Rs } 39\text{ cr}$). Quote key metrics: mean Rs 38 cr, $\sigma = 104\text{ cr}$, $P_{10} = -\text{Rs } 101\text{ cr}$, $35\%$ loss risk, base case at **82nd percentile**.
3. **"Compare Build Full vs. Staged Half-Scale using Decision Trees."**
   Explain **decision ($\square$) vs. chance ($\bigcirc$) nodes**, **rollback**, and forward-looking choices (Expand $+79.1$ cr net when strong; Abandon at $480$ vs. $442.5$ cr = $+37.5$ cr option when weak). Summarize trade-off: staging gives up $\approx\text{Rs } 5\text{ cr}$ $\text{EMV}$ ($116.0$ vs. $120.5$) for **Rs 62 cr downside protection** and **$0\%$ loss risk**, with $p^* = 55.9\%$ (only a $4.1\text{ pp}$ cushion at $p = 60\%$).
4. **"How do you defend abandoning below original cost, and connect Week 5 to Week 6?"**
   Refute the **sunk cost fallacy** (compare Rs 480 cr salvage vs. Rs 442.5 cr continuation; holding destroys Rs 37.5 cr). Frame the **Three-Question Framework** (worth it? / loss odds? / can staging protect downside?), **post-audits**, and the **constant-discount-rate flaw** (abandonment lowers risk, expansion raises risk) motivating **Week 6 Real Options binomial lattices**.
5. **"Highlight key Excel modeling safeguards for simulation and decision trees."**
   Mention **one `RAND()` cell per input**, **half-open `COUNTIFS` bins** (avoid double-counting; check sum $= 1,000$ and negative bins $= P(\text{NPV}<0)$), **single-cell `SUMPRODUCT` NPV**, locked absolute refs, and **`F9` finite-sample jitter** (Rs 1–2 cr at $N=1,000$).

## Common Traps to Avoid

- **Mixing Dates in Rollback (Year-Mixing Trap):** Never subtract a Year 0 outlay from an undiscounted Year 1 $\text{EMV}$; always discount across each year boundary by $(1 + r)$ first (otherwise you overstate NPV wildly—Rs 100 cr vs. Rs 35.7 cr).
- **Blaming "Randomness" for the Drop in Mean $\text{NPV}$:** Noise alone doesn't lower mean $\text{NPV}$ in a linear model; **downside skewness** inside expert estimates did.
- **Letting Sunk Costs Drive Abandonment:** Comparing a Rs 480 cr resale offer against the Rs 500 cr *past* outlay instead of the Rs 442.5 cr *future* continuation value throws away Rs 37.5 cr.
- **Treating `RAND()` Inside `IF(...)` as One Draw (or Treating $\text{EMV}$ as Risk-Averse):** Calling `RAND()` twice corrupts the triangular inverse CDF; presenting $\text{EMV}$ without loss probability hides board-level downside exposure.
