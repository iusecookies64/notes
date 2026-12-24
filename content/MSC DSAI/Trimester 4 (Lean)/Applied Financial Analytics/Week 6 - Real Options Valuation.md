> [!info] Lean Exam Briefing
> **The Big Picture:** Static NPV treats investments like irreversible bets you can never change once placed. Real options valuation borrows derivative-pricing tools to put an objective price tag on *managerial flexibility*—the right to expand, abandon, or wait—without relying on executive guesswork.
> **Read Time:** ~7 min | **Full Deep-Dive:** [Open Original Note](<../../Trimester 4/Applied Financial Analytics/Week 6 - Real Options Valuation.md>)

# The Big Picture: What This Week Is Really About

Imagine you are sitting in the boardroom of **Nova Tech Limited**, an Indian consumer electronics maker staring at a $₹1{,}000\text{ crore}$ decision: **Project A**, a brand-new factory. In Week 4, static NPV gave you a clean green light ($₹140.2\text{ crore}$). In Week 5, Monte Carlo simulation warned you there is a $35\%$ chance of losing money, and a decision tree got stuck in a food fight—flip one subjective demand guess from $60\%$ to $50\%$, and the winning strategy reverses.

That deadlock is the exact problem **Week 6** solves, completing the capital budgeting trilogy (**Weeks 4–6**). Real managers are not helpless passengers locked into a bet at $t = 0$. If demand explodes, they expand. If demand tanks, they sell off the machines and bail. If the fog is too thick, they wait. **Real options valuation (ROV)** prices these strategic "escape hatches" and "turbo buttons" using the same mathematical machinery Wall Street uses to price stock options—replacing shaky management opinions with **volatility-calibrated binomial lattices** and **risk-neutral pricing**.

Here is the story arc of the week: first, we redefine flexibility as asymmetric option payoffs and add them to NPV (**6.1**). Next, we catalog the six types of real options and see how they interact—and where analysts trip up (**6.2**). Then we build a market-consistent binomial lattice (**6.3**), use it to price Nova Tech's staged expansion and abandonment bundle (**6.4**), connect physical projects to financial options (**6.5**), and settle the big boardroom showdown over waiting two years (**6.6**). Finally, we test these tools on messy real-world cases like a Delhi NCR coffee chain rollout (**6.7**) and lock in the unified Weeks 4–6 verdict (**6.8**).

---

# 6.1 Foundations of Real Options and Managerial Flexibility

Why do Week 5's decision trees break down when valuing flexibility? Two fatal flaws. First, they run on **subjective probabilities**—nobody actually knows whether a brand-new plant has a $50\%$ or $60\%$ chance of strong demand, so a $10\text{ percentage point}$ shift in opinion can flip a $₹1{,}000\text{ crore}$ call (at $0.6$, immediate build EMV is $₹121\text{ crore}$ vs. $₹116\text{ crore}$ for staging; at $0.5$, they swap). Second, they apply a single **corporate cost of capital** (WACC, $r = 12\%$) to every branch, even though holding the right to bail out or scale up dramatically alters the risk at every node.

ROV fixes both by measuring the project's underlying **volatility** ($\sigma$), computing objective **risk-neutral probabilities** ($p$), and discounting at the **risk-free rate** ($r_f = 7\%$, the sovereign bond yield paying purely for time).

## Asymmetric Payoffs and Three Overloaded Terms

A financial option gives you the **right, not the obligation**, to buy (**call**) or sell (**put**) an asset at a fixed **strike price** ($K$) by expiry ($T$). A **real option** applies that exact logic to physical assets, leases, or R&D pipelines—turning a *symmetric* bet (where you eat every rupee of loss) into an *asymmetric* payoff (like an insurance policy where losses stop at zero or at the premium paid):

- **Call-like real option (build/expand):** $\max(V_1 - K,\, 0)$ — you only pay to build if the asset is worth more than it costs.
- **Put-like real option (abandon for salvage):** $\max(A - V_1,\, 0)$ — you walk away with salvage cash if the business sinks below liquidation value.

Watch out for three **overloaded terms** that trip students up:
1. **Option:** Exchange-traded derivative contract vs. operational right embedded in a physical project.
2. **Intrinsic value:** In Week 6, it means the immediate exercise payoff ($\max(V - K,\, 0)$); any extra worth before expiry is **time value** (value of waiting with downside floored). In **Week 7**, the same phrase means a company's DCF fundamental worth.
3. **Volatility ($\sigma$):** In static NPV, higher uncertainty *hurts* value by pushing up $r$. With an option, higher volatility *boosts* value! Think of a $K = ₹500\text{ crore}$ expansion facing two equally likely outcomes averaging $₹500\text{ crore}$: low spread ($\{450,\, 550\}$) gives payoffs $\{0,\, 50\}$ (mean $₹25\text{ crore}$), while wild spread ($\{300,\, 700\}$) keeps the downside floored at $0$ and lifts upside to $200$ (mean $₹100\text{ crore}$).

## When Flexibility Counts—and the Discipline Test

Managerial flexibility is only valuable when **three conditions** hold together: **high uncertainty** (otherwise you already know the best move today), **irreversibility** (capital is sunk, so downside hurts), and **room to respond** (a real time window $T$ plus new information arriving).

To stop executives from sneaking bad projects past the board with vague hand-waving about "strategic value," every real option must pass the **Three-Question Discipline Test**: name **(1) the underlying asset**, **(2) the exercise cost** ($I$, $K$, or salvage), and **(3) the time window** ($T$). If you cannot specify all three, it is not an option—it is wishful thinking worth strictly $₹0$.

| Dimension | Week 5: Decision Tree | Week 6: Binomial Lattice |
| :--- | :--- | :--- |
| **Branching Driver** | Qualitative labels ("Strong" vs. "Weak") | Asset value $V_t$ scaled by volatility factors ($u, d$) |
| **Probabilities** | Subjective management forecasts | Market-consistent **risk-neutral weights** ($p$) |
| **Discount Rate** | Single static hurdle rate ($r = 12\%$) | **Risk-free rate** ($r_f = 7\%$) |
| **Opinion Sensitivity** | Fragile to $10\text{ pp}$ belief shifts | Robust—depends on $\sigma$, not personal optimism |

## The Unifying Formula: Expanded NPV

$$
\text{Expanded NPV} = \text{Static NPV} + \text{Value of Real Options}
$$

In plain English, a project's true worth equals what it earns if you run it passively today, *plus* the bonus value of being able to adapt later (which is never negative, since you never exercise an option at a loss). In the introductory half-plant walkthrough, a passive static NPV of $₹70\text{ crore}$ paired with a Year 1 expansion option priced at $₹30\text{ crore}$ produces an Expanded NPV of $₹100\text{ crore}$.

---

# 6.2 Taxonomy of Real Options and Strategic Interactions

Once you accept that flexibility has real value, the next job is recognizing *what kind* of options sit inside a proposal—because not all options behave the same way or add together cleanly.

## The Six Fundamental Real Options

*(Indian corporate scale: $1\text{ lakh} = ₹\text{L} = 10^5$ rupees; $1\text{ crore} = ₹\text{cr} = 10^7$ rupees.)*

| Option Type | Direction | What Management Can Do | Financial Analogy | Quick Example |
| :--- | :--- | :--- | :--- | :--- |
| **Expand** | Upside | Add capacity if demand booms | Call | Build second half of Project A for $₹500\text{ cr}$ |
| **Defer (Wait)** | Upside | Delay outlay until fog clears | Call | Hold 2-year site lease before spending $₹1{,}000\text{ cr}$ |
| **Grow** | Upside | Use Stage 1 as a platform for follow-on lines | Compound Call | Option on an option (next-gen electronics / new menus) |
| **Abandon** | Downside | Shut down permanently for salvage cash | Put | Sell Nova Tech half-line for $₹480\text{ cr}$ |
| **Contract** | Downside | Scale down or close losing units | Partial Put | Shut loss-making café Outlet A, keep profitable Outlet B |
| **Switch** | Both | Pivot inputs, outputs, or locations | Call + Put | Dual-fuel plant; café adding pastas and pizzas |

In Nova Tech's boardroom, **three competing proposals** wrap different option packages around the exact same asset ($V_0 = ₹1{,}140.2\text{ cr}$, full build $I = ₹1{,}000\text{ cr}$, static NPV $= ₹140.2\text{ cr}$):
- **Operations Head:** Build the full $₹1{,}000\text{ cr}$ plant immediately. Zero options, zero delay.
- **CFO:** Build half a plant for $₹500\text{ cr}$ now, holding Year 1 rights to expand ($₹500\text{ cr}$) or abandon for salvage ($₹480\text{ cr}$).
- **Strategy Head:** Hold a 2-year **site lease** and wait to see demand before committing $₹1{,}000\text{ cr}$.

That third proposal exposes a brutal tension: waiting protects $₹1{,}000\text{ cr}$ from a bust, **but waiting is expensive**. Project A throws off $₹210\text{ cr}$ in Year 1 cash flow, and delaying invites **competitive preemption** (a rival moves in first and eats your market).

## When Do Options Add Together?

You can **only sum option values linearly** when they live in **disjoint, mutually exclusive states**—like the CFO's bundle, where you expand *only* in a boom and abandon *only* in a bust. By contrast, **sequential/gated (compound) options** (deferring *then* staging) or **rainbow options** (driven by multiple coupled uncertainties at once, like demand and input prices) interact across time and states, so they **must be priced jointly on one integrated lattice**.

> [!warning] Three Classic Pitfalls
> 1. **Option vs. Hope:** *"This plant opens future growth"* is worth $₹0$. You need a defined trigger, cost, and window.
> 2. **The Infinite Waiting Myth:** Waiting longer is *not* always better. Extra information yields diminishing returns while forgone cash flows and preemption risk compound—creating an **inverted U-shape** for net deferral value over time.
> 3. **Additive Fallacy Across Rival Strategies:** Never add deferral value onto immediate static NPV. Mutually exclusive paths *replace* each other—take the $\max(\text{Immediate},\; \text{Staged},\; \text{Defer})$.

Before modeling anything, run the **Four-Step Screening Checklist**: (1) Verify existence, (2) Specify trigger/cost/window, (3) Map interactions (additive vs. joint), and (4) Check materiality (is $\sigma$ and $T$ big enough to bother?).

---

# 6.3 Discrete-Time Modelling of Uncertainty: The Binomial Lattice

To kill subjective guessing, we replace qualitative demand trees with a **recombining binomial lattice** tracking the project's **gross underlying asset value** ($V_0 = ₹1{,}140.2\text{ cr}$—*before* subtracting the $₹1{,}000\text{ cr}$ build cost).

## Four Inputs, Volatility Calibration, and Recombination

A lattice needs just four ingredients: **initial project value ($V_0$)**, **annual asset volatility ($\sigma$)**, **time step ($\Delta t = 1\text{ yr}$)**, and the **risk-free rate ($r_f = 7\%$)**. Since factories do not trade on the NSE, analysts triangulate $\sigma$ from Week 5 models—here getting $\sigma_{\text{tree}} \approx 13.5\%$ from the half-line's strong/weak Year 1 bounds and $\sigma_{\text{MC}} \approx 9.1\%$ from Monte Carlo spread ($₹104\text{ cr} / ₹1{,}140.2\text{ cr}$)—and rounding conservatively to **$\sigma = 14\%$**.

Under the **Cox–Ross–Rubinstein (CRR)** rule, each period scales value by an up factor $u = e^{\sigma\sqrt{\Delta t}} \approx 1.1503$ or down factor $d = 1/u \approx 0.8694$. Enforcing $d = 1/u$ makes the grid **recombine** (up-then-down lands on the same spot as down-then-up), so nodes grow linearly as $t + 1$ instead of exploding as $2^t$ ($11$ terminal nodes vs. $1{,}024$ at Year 10).

One crucial adjustment: just like a stock drops on its ex-dividend date while an option holder misses the dividend, a firm that waits forfeits interim operating cash flows. We capture this fractional leakage with the **cash yield** ($y$):

$$
y = \frac{CF_1}{V_0(1 + r)}
$$

In plain English, $y$ is the percentage of the project's value that leaks away each year you sit on the sidelines. For Project A ($CF_1 = ₹210\text{ cr}$, $V_0 = ₹1{,}140.2\text{ cr}$, $r = 12\%$), **$y \approx 16.4\%$**—meaning every year of waiting shrinks remaining project value by a factor of $(1 - y) \approx 0.8356$.

## Risk-Neutral Valuation: Why We Discount at $r_f$

How do we price an option without guessing demand odds? By **no-arbitrage** and a **replicating portfolio**. If a mix of the underlying project and risk-free borrowing matches the option's exact payoffs in both up and down states, the option *must* cost the same as that portfolio—no subjective beliefs required. That math produces unique **risk-neutral weights** ($p$ and $1 - p$):

$$
p = \frac{(1 + r_f) - d}{u - d}
$$

In plain English, $p$ is the artificial weight that makes the project's expected growth rate equal the risk-free rate $r_f$ (valid whenever $d < 1 + r_f < u$). For Nova Tech, **$p \approx 0.714$** and $1 - p \approx 0.286$.

> [!warning] Never Confuse $p$ With a Demand Forecast
> $p = 0.714$ does **not** mean there is a $71.4\%$ chance of strong demand! Standard DCF puts risk in the **denominator** ($r = 12\%$). Risk-neutral pricing moves the risk adjustment into the **numerator** ($p$) so every node discounts cleanly at **$r_f = 7\%$**. Discounting risk-neutral expectations at $12\%$ double-counts risk and underprices every option.

Rolling Nova Tech's 2-year lattice forward with $\sigma = 14\%$ and $y = 16.4\%$ yields $t = 1$ nodes of $₹1{,}095.9\text{ cr}$ and $₹828.3\text{ cr}$, and $t = 2$ nodes of $₹1{,}053.3\text{ cr}$, $₹796.1\text{ cr}$ (recombined!), and $₹601.7\text{ cr}$. Notice the sting of cash yield: only the single best Year 2 outcome ($₹1{,}053.3\text{ cr}$) stays above the $₹1{,}000\text{ cr}$ build cost!

---

# 6.4 Valuing Expansion and Abandonment Options on a Lattice

With the lattice built, we value options via **backward induction**: calculate the obvious $\max(\cdot,\, 0)$ payoffs at expiry, then roll backward one step at a time by taking the risk-neutral average and dividing by $(1 + r_f)$.

## Pricing the CFO's Staged Half-Line Strategy

Building a half-capacity plant costs $I_{\text{half}} = ₹500\text{ cr}$ for half the value ($V_{0,\text{half}} = ₹570.1\text{ cr}$, static NPV $= ₹70.1\text{ cr}$). Halving Section 6.3's post-yield Year 1 nodes gives **$₹548.0\text{ cr}$** (up) and **$₹414.1\text{ cr}$** (down):

- **Option to Expand (call, $K_{\text{exp}} = ₹500\text{ cr}$):** Pays $₹48.0\text{ cr}$ in the up state and $₹0$ in the down state. Rolled back at $p = 0.714$ and $r_f = 7\%$, it is worth **$₹32.0\text{ cr}$** today.
- **Option to Abandon (put, salvage $A = ₹480\text{ cr}$):** Exiting trades away the running half-line ($V_1$) for $₹480\text{ cr}$, paying $\max(A - V_1,\, 0)$—that is, $₹0$ in the up state and $₹65.9\text{ cr}$ in the down state. Rolled back, it is worth **$₹17.6\text{ cr}$** today.

Because expansion fires *only* in the boom and abandonment *only* in the bust, they are disjoint and **additive**: total option value $= 32.0 + 17.6 = \mathbf{₹49.6\text{ cr}}$. Adding that to the half-line's static NPV gives **Expanded NPV $= 70.1 + 49.6 = ₹119.7\text{ cr}$**.

## Surprise Verdict & Reconciliation With Week 5

Even though flexibility boosts the half-line by over $70\%$ ($₹70.1\text{ cr} \to ₹119.7\text{ cr}$), the **immediate full plant still wins** at $₹140.2\text{ cr}$—beating staging by **$₹20.5\text{ cr}$** because starting small forfeits too much full-scale Year 1 cash flow.

Why did Week 5's decision tree price these same options at **$₹55.8\text{ cr}$** instead of **$₹49.6\text{ cr}$** ($-₹6.2\text{ cr}$)? Because $\sigma = 14\%$ calibration shifted both Year 1 nodes lower than the tree's subjective guesses ($₹548.0$ vs. $₹579.1\text{ cr}$ up; $₹414.1$ vs. $₹442.5\text{ cr}$ down), shrinking the expansion payoff while enlarging abandonment—and removing subjective demand bias altogether.

> [!warning] Trap: "Expanded NPV Always Wins"
> Adding a non-negative option value guarantees a flexible project beats **its own** rigid version ($119.7 > 70.1$). It does *not* guarantee it beats a **different project design** with stronger immediate cash flows ($140.2 > 119.7$).

---

# 6.5 Mapping Financial Options to Real Investments

Before tackling the 2-year deferral showdown, pause to admire how cleanly every real project mirrors a dividend-paying stock option—six parameters, exact one-to-one match:

| # | Stock Option Parameter | Real Project Counterpart | Nova Tech Value |
| :-: | :--- | :--- | :--- |
| **1** | Share price ($S$) | Gross PV of cash flows ($V_0$) | $₹1{,}140.2\text{ cr}$ |
| **2** | Strike price ($K$) | Build cost ($I$) or salvage ($A$) | $₹1{,}000$ / $₹500$ / $₹480\text{ cr}$ |
| **3** | Time to expiry ($T$) | Lease / decision window ($T$) | $2\text{ yrs}$ (defer) / $1\text{ yr}$ (staged) |
| **4** | Volatility ($\sigma$) | Project value volatility ($\sigma_{\text{project}}$) | $14\%$ |
| **5** | Risk-free rate ($r_f$) | Gov. bond yield ($r_f$) | $7\%$ |
| **6** | **Dividend yield ($q$)** | **Project cash yield ($y$)** | $16.4\%$ |

Notice the difference between **European-style** options (exercisable *only* at $T$) and **American-style** options (exercisable *anytime* up to $T$). Even though the **Black-Scholes formula** prices European options in closed form—and CRR binomial lattices converge to Black-Scholes as $\Delta t \to 0$—practitioners prefer **binomial lattices** for two practical reasons: managers can inspect decisions node by node, and lattices handle **American early exercise** effortlessly.

## How Each Input Moves Call vs. Put Value (Comparative Statics)

An option is **in the money** when exercising today pays positively ($V > I$ for a call, $V < A$ for a put) and **out of the money** otherwise. Raise one parameter at a time, holding everything else fixed:

| Parameter $\uparrow$ | Real Call (Expand / Defer) | Real Put (Abandon / Contract) | Why It Moves That Way |
| :--- | :---: | :---: | :--- |
| **$V_0$** | $\uparrow$ | $\downarrow$ | Higher value lifts call upside and moves away from salvage floor |
| **$I$ or $A$** | $\downarrow$ ($I \uparrow$) | $\uparrow$ ($A \uparrow$) | Costlier build hurts calls; richer salvage boosts puts |
| **$T$** | $\uparrow$ *(if $y$ is low)* | $\uparrow$ | More time means wider upside potential with floored downside |
| **$\sigma$** | **$\uparrow$** | **$\uparrow$** | **Both love volatility:** fatter winning tail, losses still capped at $0$ |
| **$r_f$** | $\uparrow$ | $\downarrow$ | Discounts future build cost (good for calls) and salvage cash (bad for puts) |
| **$y$** | $\downarrow$ | $\uparrow$ | Value leakage erodes $V_t$, shrinking calls and deepening puts |

## Four Real-World Gaps & The Seven-Step Validation Audit

Traded options run on auto-pilot inside clearinghouses; physical projects do not. Keep four frictions in mind: **(1) estimated $V_0$** (DCF model error), **(2) estimated $\sigma$** (estimation risk), **(3) execution & financing access** (if a **credit crunch** blocks expansion funding during a boom, option value collapses toward $₹0$), and **(4) uncertain strike $I$** (inflation or contractor shortages turn build cost into a second moving target).

Before pitching an option-driven plan, run the **Seven-Step Validation Framework**: Is flexibility real? Is $T$ meaningful? Is $\sigma$ material? Can we execute and finance it? What is $y$? Are inputs defensible? Does the answer survive sensitivity tests?

---

# 6.6 Valuing the Option to Defer: Static NPV vs. Expanded NPV

Now we settle the showdown between **Operations** (build now to grab Year 1's $₹210\text{ cr}$) and **Strategy** (wait up to 2 years under the site lease). It all boils down to one hidden assumption: the **market window regime**.

- **Fixed Window (Operations):** Rivals and product cycles do not pause. Every year of delay permanently burns cash flows (**$y = 16.4\%$**).
- **Open Window (Strategy):** Patents or concessions let you shift the whole cash-flow stream forward intact (**$y = 0\%$**).

We price the 2-year lease as an **American-style call option** using a Bellman rollback rule at every node prior to expiry:

$$
C_{t,k} = \max\!\left(\text{Build Now},\;\; \text{Keep Waiting (discounted risk-neutral value)}\right)
$$

In plain English, at every single year and state on the lattice, management asks: *"Do I make more money pulling the trigger today, or keeping my options open one more year?"* The result at $t = 0$ ($C_0$) is total **Expanded NPV**, and $C_0 - \text{Static NPV}$ is the pure **value of the deferral option**.

## The Dramatic Two-Case Verdict

| Regime | Cash Yield ($y$) | Wait Value at $t = 0$ | Build Now (Static NPV) | Option to Defer | Optimal Move |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Case A: Fixed Window** | $16.4\%$ | $₹64.0\text{ cr}$ | $₹140.2\text{ cr}$ | **$₹0\text{ cr}$** | **Build Immediately** |
| **Case B: Open Window** | $0\%$ | $₹276.7\text{ cr}$ | $₹140.2\text{ cr}$ | **$₹136.5\text{ cr}$** | **Defer / Wait** |

Why the $₹136.5\text{ cr}$ swing? Under the fixed window ($y = 16.4\%$), compounding value leakage crushes future payoffs so hard that even at the Year 1 up node, building immediately beats waiting ($95.9$ vs. $35.6\text{ cr}$). Under the open window ($y = 0\%$), keeping $₹1{,}000\text{ cr}$ parked earning $r_f = 7\%$ while preserving time value makes waiting dominant at *both* Year 1 nodes!

## The Strategic Flip Point ($y^* = 7.7\%$) and the Volatility Myth

Plot waiting value $C_0^{\text{wait}}(y)$ against cash yield $y$: it slopes downward and crosses the flat $₹140.2\text{ cr}$ immediate-build line at one sharp **strategic flip point**: **$y^* = 7.7\%$**. Below $7.7\%$, defer. Above $7.7\%$, build immediately.

> [!warning] High Volatility Does NOT Always Mean "Wait!"
> At Project A's fixed-window leak of $y = 16.4\%$, **more than doubling volatility from $\sigma = 14\%$ to $\sigma = 30\%$ still leaves the deferral option worth near $₹0$**. Heavy annual cash-yield drag overwhelms uncertainty. Never argue for waiting based on $\sigma$ alone without checking $y$.

In the wild, you see this exact logic in **pharmaceutical R&D** (Phase I $\to$ II $\to$ III trials as compound options before building factories) and **toll-road concessions** (widening 4 lanes to 6 lanes later). When presenting to a board, show *both* Static and Expanded NPV and apply the **Three-Step Boardroom Deferral Checklist**: (1) Is $y < 7.7\%$? (2) Can rivals preempt us? (3) Do we have the discipline to actually walk away in a bust—avoiding **sunk-cost bias** from lease fees already spent?

---

# 6.7 Applied Perspectives: Review Session Case Studies and Practical Implementation

Theory turns into jobs when you connect Weeks 4–6 into a single real-world workflow. On an illustrative $₹100\text{ cr}$ project at $12\%$, analytics climb a **four-stage ladder**:

```mermaid
flowchart LR
    A["1. Static NPV (Single Forecast)"] --> B["2. Scenario Analysis (Worst / Base / Best)"]
    B --> C["3. Monte Carlo (1,000 Trials & Loss Prob.)"]
    C --> D["4. Real Options (Active Staging)"]
```

In the review-session Monte Carlo example ($1{,}000$ trials), the distribution gives management both the peak profit bucket ($+₹20\text{ to }+₹50\text{ cr}$, $60.0\%$ of runs) and exact left-tail danger—summing the three negative buckets yields a **$10.2\%$ probability of loss**. Stage 4 (real options) then actively *cuts* that left tail.

## Case Study: Delhi NCR Coffee Shop Rollout

Opening 5 outlets on Day 0 (Airport, CyberHub, Noida, HUDA City) sinks $₹1\text{ crore}$ ($₹20\text{ L}$ each). If Year 1 flops ($-₹5\text{ L}$ operating loss per outlet, $30\%$ chance), you lose $₹100\text{ L} + ₹25\text{ L} = \mathbf{₹1.25\text{ crore}}$. Switch to a **staged real-options rollout**—1 pilot outlet for $₹20\text{ L}$, expand only if it hits $+₹20\text{ L}$ profit, abandon if it loses $-₹5\text{ L}$—and worst-case loss drops to $₹20\text{ L} + ₹5\text{ L} = \mathbf{₹25\text{ L}}$: an **$80\%$ cut in downside destruction**. All six real options appear naturally (expand, abandon, defer, contract by closing losing Outlet A, switch to pastas/pizzas, grow the brand platform), and **leasing** instead of buying real estate keeps exit costs low.

Two real-world constraints complicate staging:
- **Competitive Preemption:** If a pilot proves great unit economics, expanding too slowly while raising VC or bank debt lets a deep-pocketed rival (**Third Wave Coffee** watching **Blue Tokai**) lock up $100$ prime sites first.
- **Capital Rationing:** With a hard $₹50\text{ L}$/year budget cap, you cannot fund every positive-NPV idea—use **NPV**, **IRR**, and **payback** to choose between 10 mall kiosks ($₹5\text{ L}$ each), 5 small stores ($₹10\text{ L}$), or 1 flagship store ($₹50\text{ L}$).

## Estimating Unobservable Inputs & Cross-Functional Teams

When there is no traded ticker or sales history, ground inputs in **commercial due diligence**: benchmark nearby competitors and run **bottom-up market sizing**. In the CyberHub café example: $50{,}000$ daily workers $\times 5\%$ needing a meeting spot $\times 20\%$ formal corporate meetings $\times 20\%$ capture $= 100$ customers/day; at $₹500$ **average order value (AOV)**, that projects $₹50{,}000$/day in sales. Always exclude pre-decision consulting fees (e.g., $₹5\text{ L}$)—they are **sunk costs**.

Inside large firms (think **Prestige Group** allocating $₹500\text{ cr}$ across Bengaluru towers like MG Road vs. Indiranagar), capital budgeting is a team sport: **Operations** gives build costs and benchmarks, **Legal** flags zoning caps (e.g., 20 floors allowed vs. 35 modeled, slashing **enterprise value**), **Finance/CAs** build cash-flow/NPV/IRR models, **Data Scientists** run Monte Carlo simulations and binomial lattices at scale, and the **CIO/CFO $\to$ CEO** make the final call.

---

# 6.8 Integrated Capital Budgeting Verdict: Weeks 4–6 Synthesis

Zoom all the way out to see how the three weeks of Part II interlock on Nova Tech's $₹1{,}000\text{ cr}$ Project A:

| Module | Question Answered | Tool | Nova Tech Project A Result |
| :--- | :--- | :--- | :--- |
| **Week 4** | *Is it worth building?* | Static NPV ($r = 12\%$) | **Yes:** $₹140.2\text{ cr}$ ($V_0 = ₹1{,}140.2\text{ cr}$) |
| **Week 5** | *How sure are we?* | Monte Carlo & Decision Trees | **Risky:** E[NPV] $= ₹38\text{ cr}$, SD $= ₹104\text{ cr}$, **$35\%$ loss probability** |
| **Week 6** | *What are our choices worth?* | Binomial Lattice ($\sigma = 14\%$, $r_f = 7\%$, $p = 0.714$) | Staged: $₹119.7\text{ cr}$ ($C_{\text{expand}} = 32.0$, $P_{\text{abandon}} = 17.6$)<br>Deferral: $₹0$ (fixed $y = 16.4\%$); $₹136.5\text{ cr}$ (open $y = 0\%$); **$y^* = 7.7\%$** |

> [!summary] Final Recommendation & Bridge to Week 7
> **Build Project A immediately.** Under realistic competitive leakage ($y = 16.4\%$), immediate Static NPV ($₹140.2\text{ cr}$) beats staging ($₹119.7\text{ cr}$) by $₹20.5\text{ cr}$, and deferral is worth $₹0$. Notice what real options *cannot* do: they do **not** erase Week 5's $35\%$ probability of loss—they simply prove that buying downside protection via staging or delay costs more in lost immediate cash flows than it saves. Next up, **Week 7** launches **Part III (Corporate Valuation)**—stepping up from single projects to valuing whole companies (Market Price vs. Intrinsic Value, Enterprise Value to Equity Value, ROIC, reinvestment, and growth).

---

# Exam Cheat Sheet: Key Points to Write

## Key Terms & Plain-English Meanings

| Term | Plain-English Meaning |
| :--- | :--- |
| **Real Option** | Right (not obligation) to expand, abandon, defer, contract, grow, or switch a physical project within window $T$ at cost $I$/$K$ (or salvage $A$). |
| **Expanded NPV** | $\text{Static NPV} + \text{Value of Real Options}$ — passive value plus active flexibility. |
| **Risk-Neutral Probability ($p$)** | Mathematical pricing weight making expected growth equal $r_f$ — *not* a real-world demand forecast. |
| **Cash Yield ($y$)** | Fraction of project value leaking away per year of delay (like a stock's dividend yield $q$). |
| **Recombining Lattice** | CRR grid where $u \cdot d = 1$, keeping node count linear ($t + 1$) instead of $2^t$. |
| **Backward Induction** | Pricing from expiry back to $t = 0$, picking $\max(\text{Exercise},\; \text{Wait})$ at American-style nodes. |
| **Strategic Flip Point ($y^*$)** | Break-even cost of delay where waiting value equals immediate build NPV ($7.7\%$ for Project A). |
| **Compound / Rainbow Option** | *Option on an option* (sequential stages) / option driven by multiple coupled uncertainties; must be priced jointly. |
| **Competitive Preemption** | Risk that waiting lets a rival capture prime sites, customers, and first-mover share. |
| **Capital Rationing** | Fixed budget ceiling forcing rank-ordering across projects using NPV, IRR, and payback. |
| **Sunk-Cost Bias** | Throwing good money after bad because lease or study fees were already spent. |

## If Asked in the Exam

1. **"Why use Real Options instead of Decision Trees or Static NPV?"** — Static NPV ignores active adaptation and treats volatility purely as a negative. Decision trees rely on subjective probabilities (fragile rankings) and a single static WACC ($12\%$) even though flexibility changes risk at every node. ROV calibrates a recombining lattice to $\sigma$, embeds risk in $p$, and discounts cleanly at $r_f$.
2. **"Explain the six-parameter bridge and why volatility raises option value."** — Map $S \leftrightarrow V_0$, $K \leftrightarrow I/A$, $T \leftrightarrow T$, $\sigma \leftrightarrow \sigma_{\text{project}}$, $r_f \leftrightarrow r_f$, $q \leftrightarrow y$. Higher $\sigma$ raises *both* real calls and real puts because downside stays truncated at $0$ (or salvage) while upside stretches further.
3. **"Does higher uncertainty always justify waiting to invest?"** — No! Weigh $\sigma$ against the **cash yield ($y$)** and **competitive preemption**. On Nova Tech at $y = 16.4\%$, doubling $\sigma$ from $14\%$ to $30\%$ still leaves deferral worth near $₹0$. Always find the flip point $y^*$ ($7.7\%$) first.
4. **"When can you add multiple real options together—and how do you compare strategies?"** — Sum options *only* when they operate in disjoint, mutually exclusive states (e.g., expand in boom + abandon in bust $= 32.0 + 17.6 = ₹49.6\text{ cr}$). Price sequential/gated or coupled options jointly. Across mutually exclusive strategies (Immediate vs. Staged vs. Defer), take the $\max(\cdot)$, never sum them.
5. **"Apply real options qualitatively to a real-world startup/rollout case."** — Use the Delhi NCR coffee shop case: staging cuts worst-case loss by $80\%$ ($₹1.25\text{ cr} \to ₹25\text{ L}$), leasing boosts exit flexibility, map all 6 option types, flag preemption (Third Wave vs. Blue Tokai), mention capital rationing ($₹50\text{ L}$ across formats), and ground unobservable inputs via bottom-up commercial due diligence.

## Common Traps to Avoid

- **Discounting risk-neutral expectations at WACC ($r = 12\%$):** Double-counts risk! Always pair $p$ with **$r_f$** ($7\%$).
- **Calling vague "strategic value" a real option:** Fails the Three-Question Discipline Test (Asset, Cost, Window) $\implies$ value is **$₹0$**.
- **Assuming "Expanded NPV always beats Static NPV" across *different* designs:** It only beats its *own* rigid baseline; here, immediate full build ($₹140.2\text{ cr}$) beats staged half-line ($₹119.7\text{ cr}$).
- **Forgetting real-world execution frictions:** Credit crunches (no funding during a boom), uncertain build costs ($I$), and sunk-cost bias can wipe out theoretical option value in practice.
