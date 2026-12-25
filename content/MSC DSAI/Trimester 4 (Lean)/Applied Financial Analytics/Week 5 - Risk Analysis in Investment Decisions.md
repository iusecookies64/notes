> [!info] Beginner-Friendly Lean Notes
> **What This Week Answers:** A single "best guess" NPV hides how badly a project can go wrong—so how do we measure the exact *odds* of losing money, and how do we price the smart option to start small and adapt later?
> **Read Time:** ~9–10 min | **Full Detailed Notes:** [Open Original Note](<../../Trimester 4/Applied Financial Analytics/Week 5 - Risk Analysis in Investment Decisions.md>)
> *(Currency key: **₹** = Indian Rupees; 1 lakh = 100,000; 1 crore = 100 lakh = 10 million.)*

# The Big Picture: Breaking Two Rigid Myths of Static NPV

In Week 4, we found that **NovaTech Ltd's Project A** (a ₹1,000 crore new factory) produces a positive base-case **NPV** (Net Present Value — extra wealth created in today's rupees) of **₹140.25 crore** at a $12\%$ **hurdle rate** (the minimum yearly return required by the company's lenders and owners).

Sounds like an easy "Yes," right? Not to a nervous boardroom! Standard static NPV secretly relies on **two rigid fictions**:
1. **Fiction #1 (Fake Certainty):** Pretending five uncertain years can be squeezed into one single "best-guess" number—giving zero answer to the board's real question: *"What is the exact probability we lose money?"*
2. **Fiction #2 (Passive Management):** Pretending once you sign the check on Day 0, you must sit on your hands for five years ("now-or-never") instead of starting small, watching demand, and expanding or quitting mid-way.

```mermaid
flowchart LR
    A["Week 4: Static NPV<br/>(Single guess, rigid plan)"] --> B["5.2 Monte Carlo Simulation<br/>(Fixes Fiction #1: exact odds of loss)"]
    B --> C["5.3-5.4 Decision Trees & Staging<br/>(Fixes Fiction #2: adapt mid-course)"]
    C --> D["Week 6: Real Options<br/>(Fixes constant-rate flaw)"]
```

---

# 5.1 Why Static NPV Fails Under Risk (and the Three Doors of Risk)

## Quick Refresher: How Project A's Cash Flows Work
Project appraisal uses **incremental after-tax cash flows** (actual extra cash in and out), never paper **accounting profits**. Recall the two Day-0 outlays: **CapEx** (Capital Expenditure — buying long-lived machines/factories) and **working capital** (cash temporarily tied up in inventory and unpaid customer bills minus unpaid supplier bills, which comes back tax-free at the end).

We start from **EBITDA** (Earnings Before Interest, Taxes, Depreciation, and Amortization — operating cash profit) minus **cannibalization** (sales stolen from NovaTech's own older products), and add the **depreciation tax shield** (cash tax saved because non-cash paper **depreciation** $D$ lowers taxable profit **EBIT** = $\text{EBITDA} - D$). *(Note: **straight-line depreciation** spreads an asset's cost evenly on paper—do not confuse it with **loan amortization**, which is actual cash loan repayment, or **intangible amortization** for patents/licenses.)*

$$
\text{After-Tax Cash Flow}_t = \text{EBITDA}_t(1 - t) + D \cdot t + \text{Recoveries}_t - \text{Outlay}_t
$$

*Quick proof of the tax shield:* Take two firms with ₹100 cr EBITDA and $30\%$ tax. Firm 1 ($D=0$) pays ₹30 cr tax and keeps ₹70 cr. Firm 2 ($D=₹25\text{ cr}$) has taxable EBIT of ₹75 cr, pays ₹22.5 cr tax, and keeps **₹77.5 cr**—an extra **₹7.5 cr** ($D \times t$).

For **Project A** (₹900 cr plant + ₹100 cr working capital; $20\%$ EBITDA margin; ₹40 cr/yr cannibalization; $D = ₹180\text{ cr/yr}$; $25\%$ tax $\implies ₹45\text{ cr/yr}$ tax shield; ₹175 cr Year 5 recovery of ₹100 cr WC + ₹75 cr **after-tax salvage** [scrap sale cash after tax]; $r = 12\%$):
- **Cash flows (Years 0–5):** `[-1,000, +210, +270, +315, +330, +535]` $\implies$ **Static NPV = ₹140.25 cr** (only if *every* guess hits the bullseye!).

## Formal Risk vs. Uncertainty — and the Three Doors of Risk
In decision theory, **risk** means unknowns with measurable odds (like rolling dice), while **uncertainty** means unknowns without reliable odds. Also notice two meanings of "risk" in finance: data scientists often track **two-sided spread** (standard deviation $\sigma$), while boards mostly fear **downside risk**—loss probability $P(\text{NPV} < 0)$ and severe left-tail losses like **VaR** (Value at Risk — the worst loss at a chosen tail percentile).

Risk enters $\text{NPV} = -I_0 + \sum_{t=1}^{T} \frac{CF_t}{(1+r)^t}$ through **three doors**:
1. **Forecast Risk (Numerator $CF_t$ & Outlay $I_0$):** Sales, margins, cannibalization, and build costs are guesses. On Project A, a $\pm 10\%$ demand move swings NPV by $\pm ₹97\text{ cr}$, and CapEx swings shift $I_0$ by $\pm ₹200\text{ cr}$.
2. **Discount Rate Risk (Denominator $r$):** Think of $r$ in two equivalent ways:
   - *Blended funding cost:* Weighted cost of **debt** (loans/bonds) + **equity** (owner capital, riskier so higher required return). E.g., $75\%$ debt at $12\%$ + $25\%$ equity at $15\%$ = $12.75\%$.
   - *Safe rate + Risk premium:* A default-free government bond ($\sim 6.14\%$ in India) plus extra reward for risk (just like smaller banks pay $8.5\%$ on deposits vs. SBI's $7\%$, or a new startup gadget demands a steeper return than a new iPhone).
   - Because $(1+r)^t$ compounds over time, raising $r$ just $+2\text{ pp}$ ($12\% \to 14\%$) slashes Project A's NPV by **₹130 cr**!
3. **Timing Risk (Exponent $t$):** Construction or launch delays deal a **double penalty**: bigger $t$ shrinks present value harder *and* pushes cash flows into fuzzier future years.

> [!warning] The Flaw of Averages (Jensen's Inequality)
> Plugging average guesses into a model often gives the **wrong** average NPV whenever payoffs are curved/capped ($E[f(X)] \neq f(E[X])$):
> - *Simple example:* A factory breaks even at 100 units and has a hard capacity cap at 110 units. Demand has a 50/50 chance of being 140 or 60 (average = 100). Static profit at average demand = **0**. In reality, upside is capped at **+10 units**, while downside eats the full **−40 units**—so true expected profit is **strictly negative**!
> - Even without caps (a linear model), plugging in "most likely" **modes** instead of true **means** biases NPV whenever risks are lopsided (**skewed**)!

## Why Standard NPV Misleads: Project A vs. Project B
At $r = 12\%$, static NPV picks **Project A** (₹140 cr) over **Project B** (automation retrofit, ₹108 cr). Look at the risk picture:

| Metric | Project A (New Plant) | Project B (Automation Retrofit) |
| :--- | :---: | :---: |
| Base-Case NPV | **₹140 cr** | ₹108 cr |
| Worst-Case (Pessimistic) NPV | **−₹16 cr** *(loses wealth!)* | **+₹86 cr** *(always safe!)* |
| Best-Case (Optimistic) NPV | +₹313 cr | +₹132 cr |
| Total Swing (Max − Min) | **₹329 cr** *(>7× wilder!)* | **₹46 cr** *(rock steady)* |

## Why Traditional Risk Tools Are Still Incomplete
1. **Sensitivity & Scenarios:** Sensitivity wiggles **one input** at a time (ranked in a **tornado chart**). Scenarios shift **several inputs together** (for Project A: Worst −₹34.3 cr, Base +₹140.2 cr, Best +₹257.6 cr)—but test only 3 snapshots with **zero probabilities**.
2. **RADR (Risk-Adjusted Discount Rate):** Adds a subjective extra % to $r$. Flaw: compounding $r$ punishes late years heavily, mispricing projects whose biggest danger hits early (Year 0 CapEx overrun or Year 1 flop).
3. **CE (Certainty Equivalent):** Shrinks each risky cash flow $CF_t$ to a "guaranteed" amount and discounts at the **risk-free rate** ($r_f$).

*Bottom line:* All three still rely on subjective tweaks and output **one single number**—never telling you $P(\text{NPV} < 0)$. Enter **Monte Carlo simulation**.

---

# 5.2 Monte Carlo Simulation: Finding the Exact Odds of Loss

Think of **Monte Carlo simulation** like running Project A **10,000 times in parallel universes**. In each trial, the computer randomly draws values for all risky inputs *at the same time* from realistic probability curves, computes NPV, and collects all 10,000 outcomes into one clear picture.

## The Five-Step Simulation Blueprint
1. **Build the Base Model:** Start with the clean static cash-flow spreadsheet (Project A at $r = 12\%$).
2. **Pick Key Uncertain Drivers:** Use the tornado chart to pick the biggest movers (for Project A: **revenue factor**, **initial outlay**, **cannibalization**). Keep legal/fixed rules (tax rate, depreciation rule, hurdle rate) constant.
3. **Assign Probability Curves:** Match each risky driver to the right shape:
   - **Normal:** Symmetric bell curve (e.g., mature unit-price wiggles).
   - **Lognormal:** Strictly positive with a long high tail (commodity prices, CapEx cost overruns).
   - **Uniform:** Flat range when you only know min and max.
   - **Triangular / PERT:** Best workhorses for project finance—experts easily give three numbers: **minimum ($a$)**, **most likely / mode ($m$)**, and **maximum ($b$)**, capturing lopsided (**skewed**) risks naturally!
4. **Run $N = 1{,}000\text{–}10{,}000$ Trials:** Draw a random decimal $u \sim U(0,1)$, convert it via the **inverse CDF** (formula translating a 0–1 random number into a realistic draw from your chosen curve), and record $\text{NPV}_i$. *(Watch **correlation**: in real life, bad inflation can cause CapEx overruns AND weak sales at the same time! Treating linked drivers as independent understates real loss probability—advanced models link them via correlation matrices or copulas.)*
5. **Read & Report Results:** Show the **histogram** (bar chart of outcomes) and **CDF** (cumulative curve to read percentiles directly), plus mean, median, $\sigma$, $P_{10}$, $P_{90}$, and **$P(\text{NPV} < 0)$**.

## The Triangular Distribution & NovaTech's Shocking ₹100 Cr Drop
For a triangular curve $\text{Triangular}(a, m, b)$, the true **expected value (mean)** is simply the average of the three points:
$$
E[X] = \frac{a + m + b}{3}
$$
*(To draw a random sample from $u \sim U(0,1)$, compare $u$ against the mode split $F(m) = \frac{m-a}{b-a}$: if $u < F(m)$ draw from the left slope $a + \sqrt{u(b-a)(m-a)}$, else draw from the right slope $b - \sqrt{(1-u)(b-a)(b-m)}$.)*

Look at NovaTech's expert estimates for Project A—notice how **every single one is skewed toward the bad side**:

| Uncertain Input | Min ($a$) | Base / Mode ($m$) | Max ($b$) | True Mean $E[X]$ | Shift vs. Base Case | NPV Impact |
| :--- | :---: | :---: | :---: | :---: | :--- | :---: |
| **Revenue Factor** | 0.75 | 1.00 | 1.15 | **0.9667** | −3.33% *(left-skewed, worse)* | −₹32.90 cr |
| **Initial Outlay (₹ cr)** | 950 | 1,000 | 1,200 | **1,050.0** | +₹50 cr *(right-skewed, worse)* | −₹50.00 cr |
| **Cannibalization (₹ cr/yr)** | 20 | 40 | 80 | **46.67** | +₹6.67 cr/yr *(worse)* | −₹18.02 cr |

*Exact analytical check (since this static NPV is linear in all 3 inputs):*
- Lower revenue: $PV(\text{Base Revenue}) = ₹6{,}579.17\text{ cr} \times 0.20\text{ margin} \times 0.75\text{ after-tax} = ₹986.88\text{ cr}$; a $3.333\%$ drop cuts NPV by **₹32.90 cr**.
- Higher Year-0 outlay: cuts NPV directly by **₹50.00 cr**.
- Higher cannibalization: extra ₹6.67 cr/yr $\times 0.75$ after-tax $= ₹5.00\text{ cr/yr} \times 3.6048$ (5-yr $12\%$ annuity factor) = **₹18.02 cr**.
- **True Expected NPV:** $140.25 - 32.90 - 50.00 - 18.02 = \mathbf{₹39.33\text{ cr}}$! *(Matches the 10,000-trial simulation mean of **₹38 cr** and 1,000-trial lab mean of **₹39 cr**!)*

## Reading NovaTech's 10,000-Trial Dashboard
Project A's simulated outcomes form a **left-skewed** curve from roughly **−₹330 cr to +₹362 cr** (mean pulled below median $P_{50}$):

| Key Simulation Metric | Project A Result | Plain-English Meaning for the Board |
| :--- | :---: | :--- |
| **Mean (Expected) NPV** | **₹38 cr** *(₹39 cr analytical)* | Still positive—but **>₹100 cr lower** than the static pitch! |
| **Standard Deviation ($\sigma$)** | **₹104 cr** *(~3× mean)* | Huge two-sided swing around the average. |
| **10th Percentile ($P_{10}$)** | **−₹101 cr** | 10% chance of losing **more than ₹101 cr** (VaR-style warning!). |
| **90th Percentile ($P_{90}$)** | **+₹172 cr** | 10% chance of beating ₹172 cr (middle 80% sits in $[P_{10}, P_{90}]$). |
| **Probability of Loss $P(\text{NPV}<0)$** | **$35\%$** *(35.1% in 1,000-run)* | Roughly a **1-in-3 chance** of destroying wealth! |
| **Rank of Base Case (₹140.2 cr)** | **82nd percentile** | Only an **$18\%$ chance** of actually hitting or beating the static plan! |

*(In the 1,000-trial histogram with ₹50 cr bins, the peak sits in `+₹50 to +₹100 cr` [18.1%] and `₹0 to +₹50 cr` [16.9%], while all negative bins sum to `351/1,000 = 35.1%`. A **simulation tornado / rank-correlation chart** ranks which uncertain driver causes the biggest share of NPV variance.)*

> [!warning] Myth Buster: "Randomness Destroyed ₹102 Crore of Value!"
> **False!** Pure symmetric randomness in a linear model keeps Mean NPV = Base NPV. The ₹102 cr drop happened **strictly because all three expert ranges were skewed toward the downside**—the static base case quietly assumed every favorable "most likely" guess happened at once! *(Also remember: simulation doesn't *guarantee* returns; finance teams set realistic bounds, and data scientists map the resulting odds.)*

Simulation fixed Fiction #1, but still assumes management sits passively. Now let's fix **Fiction #2**!

---

# 5.3 Sequential Decisions, Decision Trees & EMV

Unlike an all-at-once commitment (such as paying a fixed ₹25 lakh IIM Ahmedabad tuition regardless of future job markets), many factory projects can use **staged commitment / phase-gate funding** (investing in tranches like venture capital): build a small pilot or half-scale line, watch Year 1 demand, and *then* decide whether to expand, hold, or quit!

## States, Outcomes, and Expected Monetary Value (EMV)
A **state** is the world outside (e.g., Strong vs. Weak demand—must be **mutually exclusive** and **collectively exhaustive**, with probabilities summing to $1$). An **outcome** is your rupee payoff in that state.
$$
\text{EMV} = \sum_{i=1}^{k} p_i V_i \qquad \text{(for two states: } \text{EMV} = p V_1 + (1-p)V_2 \text{)}
$$

> [!warning] Big Limitation of EMV: Risk Neutrality vs. Risk Aversion
> **EMV** assumes **risk neutrality**—it treats a guaranteed **₹121 cr** as identical to a 60/40 gamble paying **+₹239 cr** or **−₹57 cr**! In a one-shot factory bet, you never "receive the average"—you hit *one* branch. Because real boards are **risk averse** (they fear painful losses), ALWAYS pair EMV with loss probability and worst-case downside!

## Decision Tree Anatomy & The Fundamental Rollback Law
- **Decision Node ($\square$ Square):** Controlled by **management** $\implies$ pick the **maximum (`MAX`)** branch (never put probabilities on decision branches!).
- **Chance Node ($\bigcirc$ Circle):** Controlled by **market / nature** $\implies$ compute probability-weighted **EMV** ($\sum p_i V_i$).
- **End Node ($\triangle$ Triangle):** Final resolved payoff.

> [!note] Fundamental Law of Decision Trees (Rollback / Backward Induction)
> 1. **Build FORWARD (left $\to$ right)** in time order.
> 2. **Solve BACKWARD (right $\to$ left = rollback / backward induction):** At the future end, assume management acts smartly (`MAX` at squares, `EMV` at circles), and work back to Year 0.
> 3. **Never Mix Years!** Keep every node in *its own year's rupees*, subtract investments in the year paid, and **discount once by $(1+r)$** each time you step back across a 1-year boundary!

## Three Quick Worked Examples
1. **Full-Build EMV (NovaTech Project A):** Spend ₹1,000 cr Day 0. Demand is $60\%$ Strong (Year 0 NPV $= +₹239\text{ cr}$, exact $238.94$) or $40\%$ Weak (Year 0 NPV $= -₹57\text{ cr}$, exact $-57.13$).
   $$\text{EMV}_{\text{full}} = 0.60(239) + 0.40(-57) = 143.4 - 22.8 = \mathbf{₹120.6\text{ cr}} \quad (\text{exact: } ₹120.51\text{ cr})$$
   *(Lower than ₹140.2 cr base case because weak demand hurts by ₹197 cr while strong demand helps by only ₹99 cr—plus a $40\%$ chance of losing ₹57 cr!)*
2. **Classic Trap — The Year-Mixing Error:** A Year 1 chance node pays 50/50 of ₹800 cr or ₹400 cr *(in Year 1 rupees)* after a ₹500 cr Year 0 outlay ($r=12\%$).
   - **WRONG:** $0.5(800) + 0.5(400) - 500 = ₹100\text{ cr}$ *(mixed Year 1 and Year 0 rupees!)*.
   - **RIGHT:** $\text{EMV}_1 = ₹600\text{ cr} \implies PV_0 = 600/1.12 = ₹535.71\text{ cr} \implies \text{NPV}_0 = 535.71 - 500 = \mathbf{₹35.7\text{ cr}}$ (the mistake inflated value by ₹64.3 cr!).
3. **Value of Information & Value of Flexibility (Pilot Preview):** Spending ₹100 cr on a pilot lets NovaTech observe demand first: 70% high demand $\to$ expand (PV-equivalent downstream ₹420 cr) vs. 30% low demand $\to$ quit and salvage ₹50 cr.
   - $\text{Net EMV}_{\text{pilot}} = [0.70(420) + 0.30(50)] - 100 = 309 - 100 = \mathbf{₹209\text{ cr}}$.
   - **Value of Flexibility** ($\text{Flexible} - \text{Static}$) $= 209 - 140 = \mathbf{₹69\text{ cr}}$! By keeping upside while chopping off downside, staging makes the payoff **convex**—turning Jensen's Inequality from an enemy into a *value creator*!

---

# 5.4 Valuing Staged Investments & Break-Even Probability ($p^*$)

Now let's run the full, exact 2-stage rollback for NovaTech ($r = 12\%$, $25\%$ tax, $p = 60\%$ Strong [$+10\%$ sales] vs. $40\%$ Weak [$-20\%$ sales]):
- **Strategy A — Build Full Now:** Spend ₹1,000 cr Day 0. Year 0 NPV = **+₹238.94 cr** (Strong) or **−₹57.13 cr** (Weak).
- **Strategy B — Build Half, Then Decide (Staged):** Spend **₹500 cr** Day 0 for a half-scale line (50% of full cash flows). At end of Year 1:
  - *If Strong:* **Expand** (spend ₹500 cr at Year 1 for a matching 2nd half-line over Years 2–5) OR **Hold** one line.
  - *If Weak:* **Hold** (Years 2–5) OR **Abandon** (sell the half-line for **₹480 cr** after tax at end of Year 1).

## Exact Rollback (Right $\to$ Left)
1. **Strong Demand Branch ($60\%$):**
   - **Continuation value** (Year 1 present value of Years 2–5 cash flows `[147.75, 172.50, 180.75, 284.75]` at $12\%$): $PV_{1,\text{strong}} = \mathbf{₹579.05\text{ cr}}$.
   - *Expand vs. Hold?* 2nd line gives $579.05 - 500 = \mathbf{+₹79.05\text{ cr} > 0} \implies$ **Expand!**
   - Total Year 1 branch value: Year 1 CF ($114.75$) + Line 1 ($579.05$) + Expansion gain ($79.05$) = **₹772.86 cr**.
   - Discount to Year 0 & subtract ₹500 cr: $772.86/1.12 - 500 = \mathbf{+₹190.05\text{ cr}}$.
2. **Weak Demand Branch ($40\%$):**
   - Continuation value of holding Years 2–5 `[109.50, 127.50, 133.50, 233.00]` at $12\%$: $PV_{1,\text{weak}} = \mathbf{₹442.51\text{ cr}}$.
   - *Hold vs. Abandon?* $\max(\text{Hold } 442.5,\; \text{Abandon } 480.0) = \mathbf{₹480.0\text{ cr}} \implies$ **Abandon!** *(Year 1 abandonment option value = $480.0 - 442.5 = \mathbf{₹37.5\text{ cr}}$!)*
   - Total Year 1 branch value: Year 1 CF ($85.50$) + Resale ($480.00$) = **₹565.50 cr**.
   - Discount to Year 0 & subtract ₹500 cr: $565.50/1.12 - 500 = \mathbf{+₹4.91\text{ cr}}$! *(Turns a −₹57.1 cr loss into a positive +₹4.9 cr floor!)*
3. **Root Decision at Year 0:**
   - **Build Full Now:** $\text{EMV} = 0.60(238.94) + 0.40(-57.13) = \mathbf{₹120.51\text{ cr}}$ ($\approx ₹120.6\text{–}121\text{ cr}$).
   - **Staged Build:** $\text{EMV} = 0.60(190.05) + 0.40(4.91) = \mathbf{₹116.00\text{ cr}}$. *(Compared to a rigid half-line's EMV of ₹60.26 cr, the Year 1 expand/abandon options add **+₹55.74 cr**!)*
   - **Do Nothing:** ₹0.

> [!warning] The Sunk Cost Trap at Abandonment Nodes
> A director objects: *"Don't sell for ₹480 cr—we paid ₹500 cr last year, so selling locks in a ₹20 cr loss! Let's hold!"*
> **Why that's dead wrong:** The ₹500 cr spent last year is a **sunk cost** (gone forever either way). Looking *forward* at Year 1, **Abandon** gives **₹480.0 cr** cash while **Hold** is worth only **₹442.5 cr**. Refusing to sell destroys **₹37.5 cr** of real value!

## The Strategic Trade-Off & Break-Even Probability ($p^*$)

| Decision Metric | Build Full Now | Staged Half-Line | Staged vs. Full Trade-Off |
| :--- | :---: | :---: | :--- |
| **Expected Value (EMV)** | **₹120.5 cr** | ₹116.0 cr | Costs ~₹4.5–5 cr in EMV ("insurance premium") |
| **Strong-Demand NPV** | **+₹238.9 cr** | +₹190.1 cr | Gives up ₹48.9 cr (**opportunity cost of waiting**: missed Year 1 2nd-line cash) |
| **Weak-Demand NPV** | −₹57.1 cr | **+₹4.9 cr** | Gains **+₹62.0 cr downside protection** |
| **Loss Probability** | $40\%$ | **$0\%$** | **Completely eliminates loss risk!** |

At what strong-demand probability **$p^*$** do both strategies tie? Equate $\text{EMV}_{\text{Full}}(p^*) = \text{EMV}_{\text{Staged}}(p^*)$:
$$
p^* = \frac{B_W - A_W}{(A_S - A_W) - (B_S - B_W)} = \frac{\text{Downside Protection}}{\text{Upside Sacrifice} + \text{Downside Protection}} = \frac{4.91 - (-57.13)}{(238.94 + 57.13) - (190.05 - 4.91)} = \frac{62.04}{110.92} \approx \mathbf{55.9\%}
$$
- **If $p > 55.9\%$:** Build Full Now wins on EMV.
- **If $p < 55.9\%$:** Staged Build wins on EMV.
- At $p = 60\%$, the Full Build lead has only a **razor-thin $4.1\text{ pp}$ safety cushion**—meaning one slight dip in executive confidence flips the entire ₹1,000 cr choice!

---

# 5.5 Putting It Together: Governance & Bridge to Week 6

## The Three-Question Capital Allocation Framework
Good **capital allocation** (directing limited company money wisely) answers three questions together:
1. **Is it worth it on average?** $\to$ **NPV & Decision Tree EMV** (Positive: ₹38 cr simulated mean; ₹121 cr tree EMV).
2. **How likely is it to go wrong?** $\to$ **Monte Carlo Simulation** ($35\%$ loss risk, $P_{10} = -₹101\text{ cr}$, base case at 82nd percentile).
3. **Can staging protect the downside?** $\to$ **Decision Tree Rollback** (Sacrifice ₹5 cr EMV to cut loss chance from $40\% \to 0\%$ and set a +₹5 cr floor).

*Board governance:* Don't just vote "yes"—state the firm's **risk appetite** (how much loss it can stomach), schedule **Year 1 and Year 3 post-audits** comparing actual cash flows against the frozen forecast, and set a clear operational rule: *freeze expansion if Year 1 demand confidence drops below $56\%$!*

> [!note] Why Decision Trees Still Need Week 6 (Real Options)
> Our decision tree had two hidden cracks:
> 1. It relied on a **subjective guess** ($p = 60\%$) that easily causes boardroom arguments.
> 2. It used **one constant $12\%$ discount rate** at every node—even though an abandonment floor makes cash flows *safer* than $12\%$ while an expansion right acts like a risky growth bet (*riskier* than $12\%$).
>
> **Week 6 (Real Options Valuation)** fixes both cracks using **risk-neutral binomial lattices**!

---

# 5.6 Week 5 Excel Lab Guide (`AFA1_Week5_Lab_Data.xlsx`)

The workbook uses 4 linked tabs (`Project A Base`, `Simulation`, `Histogram`, `Decision Tree`) with year-end cash flows, $r=12\%$, $t=25\%$, and locked absolute references (`$B$11`).

- **Part A — 1,000-Trial Monte Carlo & Histogram:**
  - **Golden Rule:** Put **one `=RAND()` cell per uncertain input** (Columns `B`, `C`, `D`). *Never* write `RAND()` twice inside an `IF()` triangular inverse-CDF formula—Excel recalculates each `RAND()` separately and breaks the distribution!
  - **Triangular Draw:** `=IF(u<(m-a)/(b-a), a+SQRT(u*(b-a)*(m-a)), b-SQRT((1-u)*(b-a)*(b-m)))`.
  - **Single-Cell Trial NPV:** Use `SUMPRODUCT` multiplying simulated annual after-tax cash flows by the 5 discount factors, plus discounted Year 5 recovery minus simulated Year 0 outlay.
  - **Summary Stats (over `$H$24:$H$1023`):** `AVERAGE` (cross-check against analytical `NPV at expected inputs` $\approx 39.3\text{ cr}$), `MEDIAN`, `STDEV.P`, `PERCENTILE.INC(..., 0.1)` and `0.9`, `COUNTIF(..., "<0")/COUNT(...)` for loss probability. Pressing `F9` redraws random numbers (wiggling mean by ₹1–2 cr while keeping the ~35% loss shape).
  - **Histogram:** Half-open bins `=COUNTIFS(range, ">="&Lower, range, "<"&Upper)` avoid double-counting boundary values; verify total counts = 1,000 and negative bins = $P(\text{NPV}<0)$.
- **Part B — 10-Step Decision Tree Rollback:** Steps 1–4 roll back the Strong branch (`579.1` $\to$ `+79.1` $\to$ `772.9` $\to$ `190.1`); Steps 5–7 roll back Weak (`442.5` $\to$ `MAX(442.5, 480)=480` $\to$ `4.9`); Steps 8–10 compute Staged EMV (`116.0`), Full EMV (`120.5`), and Root `MAX` (`120.5`), plus $p^* = 0.559$, cushion `+0.041`, and an EMV-vs.-$p$ crossover table (`0.30` to `0.80`).

---

# Quick Exam Cheat Sheet

## Plain-English Word List

| Term | Simple Meaning |
| :--- | :--- |
| **Two Rigid Fictions of Static NPV** | (1) Collapsing an uncertain future into one guess; (2) Assuming management cannot adapt after Day 0. |
| **Three Doors of Risk** | Where uncertainty enters NPV: Forecast risk ($CF_t, I_0$), Discount rate risk ($r$), and Timing risk ($t$). |
| **Jensen's Inequality (Flaw of Averages)** | Plugging average inputs into a curved/capped model gives the wrong average output ($E[f(X)] \neq f(E[X])$). |
| **RADR / Certainty Equivalent (CE)** | Raising $r$ for risk (punishes late years too hard) / shrinking $CF_t$ to guaranteed equivalents discounted at $r_f$. |
| **Monte Carlo Simulation** | Running 1,000–10,000 random trials drawing all risky inputs at once to see the full NPV probability curve. |
| **Triangular Distribution $(a, m, b)$** | Simple 3-point expert curve (Min, Mode, Max) with mean $(a+m+b)/3$; great for lopsided/skewed risks. |
| **VaR / $P_{10}$ / $P(\text{NPV}<0)$** | Value at Risk tail cutoff / 10th-percentile downside loss (−₹101 cr) / exact probability of losing money (35%). |
| **EMV (Expected Monetary Value)** | Probability-weighted average payoff ($\sum p_i V_i$); assumes **risk neutrality**, so always report downside too. |
| **Rollback (Backward Induction)** | Solving a decision tree right-to-left (`MAX` at decision squares, `EMV` at chance circles, discount by $1+r$ each year). |
| **Year-Mixing Trap** | Subtracting Year 0 outlay directly from Year 1 cash without discounting Year 1 back by $(1+r)$ first. |
| **Continuation Value** | Present value of keeping a project running over its remaining years (compared against resale/abandonment cash). |
| **Break-Even Probability ($p^*$)** | Exact probability where Full Build and Staged Build tie on EMV (`55.9%` for NovaTech). |
| **Sunk Cost Fallacy (at Abandonment)** | Refusing to sell a weak asset for ₹480 cr just because it cost ₹500 cr last year—even when holding is worth only ₹442.5 cr! |
| **Risk Appetite / Post-Audit** | How much downside loss a board can tolerate / checking Year 1 & 3 actuals vs. frozen plan to guide decisions. |

## How to Answer Typical Subjective Exam Questions

1. **"Why isn't a positive static NPV enough? Explain the Three Doors of Risk and the Flaw of Averages."** — State the two fictions (single point, passive management). Show the 3 doors (forecast $CF_t/I_0$, compounding $r$, timing $t$'s double penalty). Give the 100-unit breakeven / 110-cap plant example of Jensen's Inequality and contrast Project A (NPV ₹140 cr, swing ₹329 cr, −₹16 cr worst case) vs. Project B (₹108 cr, swing ₹46 cr, +₹86 cr floor).
2. **"Why did NovaTech's Monte Carlo mean NPV drop by ₹102 cr below its ₹140.2 cr static base case?"** — Clarify that randomness itself does *not* destroy value; **downside skewness** inside all three triangular inputs pulled every true mean worse than its mode (revenue 0.9667 → −₹32.9 cr, outlay ₹1,050 cr → −₹50 cr, cannibalization ₹46.67 cr → −₹18 cr; total analytical mean ₹39.3 cr vs. simulated ₹38 cr). Highlight the 35% loss chance and 82nd-percentile base case!
3. **"How do you solve a decision tree, and what two classic traps ruin rollback math?"** — Build left-to-right, roll back right-to-left (`MAX` at $\square$, `EMV` at $\bigcirc$). Trap 1: **Year-mixing** (forgetting to discount Year 1 rupees by $1.12$ before subtracting Year 0 outlay—inflated ₹35.7 cr to ₹100 cr!). Trap 2: **Sunk-cost bias at abandonment** (ignoring the past ₹500 cr and comparing forward-looking resale ₹480 cr vs. hold ₹442.5 cr to save ₹37.5 cr).
4. **"Compare Build Full Now vs. Staged Half-Line on NovaTech and explain the break-even probability $p^*$."** — Full Build leads EMV slightly (₹120.5 cr vs. ₹116.0 cr), but carries a 40% chance of losing ₹57.1 cr. Staging sacrifices ~₹4.5–5 cr of EMV (giving up ₹48.9 cr Year 1 boom cash) to buy ₹62 cr of downside protection and cut loss risk to **0%** (+₹4.9 cr floor). Show $p^* = \frac{62.04}{110.92} = 55.9\%$—at $p=60\%$, the 4.1 pp cushion is fragile!
5. **"Explain the Three-Question Capital Allocation Framework and why decision trees lead into Week 6 Real Options."** — (1) Worth it on average? (NPV/EMV); (2) How likely to go wrong? (Monte Carlo: 35% loss); (3) Can staging limit downside? (Decision Tree: 0% loss floor). Then note decision trees' two flaws—subjective $p$ and one flat $12\%$ discount rate across branches whose risk shifts when you can expand or quit—setting up Week 6's risk-neutral binomial lattices.
