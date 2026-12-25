> [!info] Beginner-Friendly Lean Notes
> **What This Week Answers:** When managers have the flexibility to expand a winning factory, walk away from a flop, or wait before building, how do we put an objective rupee price tag on those choices—without arguing over subjective guesses?
> **Read Time:** ~10 min | **Full Detailed Notes:** [Open Original Note](<../../Trimester 4/Applied Financial Analytics/Week 6 - Real Options Valuation.md>)
> *(Currency key: **₹** = Indian Rupees; 1 lakh = 100,000; 1 crore = 100 lakh = 10 million.)*

# The Big Picture: Putting a Fair Price Tag on Business Flexibility

In Week 5, our decision tree for **NovaTech Ltd's Project A** (a ₹1,000 crore factory) hit a frustrating deadlock: if strong demand had a $60\%$ chance, building the full plant now won (₹121 cr vs. ₹116 cr staged); change that guess to $50\%$, and the winner flipped! Worse, discounting every branch at the same $12\%$ **WACC** (Weighted Average Cost of Capital — average return demanded by lenders and owners) ignored that an exit safety net makes cash flows *safer*, while an expansion bet makes them *riskier*.

**Week 6 completes Part II (Capital Budgeting, Weeks 4–6)** by borrowing a clever idea from stock-market options: **Real Options Valuation (ROV)**. Instead of fighting over personal demand guesses, we measure how wildly project value swings (**volatility $\sigma$**), build a clean **binomial lattice** (a stepping-stone tree of up/down values), and use **risk-neutral pricing** to price NovaTech's three boardroom proposals objectively:
1. **Operations Head:** Build full plant today (₹1,000 cr, zero options).
2. **CFO:** Build half-line today (₹500 cr) with Year 1 rights to **expand** or **abandon**.
3. **Strategy Head:** Hold a 2-year **site lease** (rental right to hold land) and **defer** building until demand clears.

---

# 6.1 Foundations of Real Options & Expanded NPV

## Financial Options vs. Real Options (and Asymmetric Payoffs)
In stock markets, a **financial option** is a traded **derivative** (a contract whose value comes from another asset) giving the buyer the **right, but NOT the obligation**, to buy or sell an asset at a fixed **strike / exercise price ($K$)** by an **expiration date ($T$)**:
- **Call Option (Right to Buy):** If a call lets you buy a share for $K = ₹100$ and it jumps to ₹140, you pocket **₹40**. If it drops to ₹70, you walk away and lose **₹0**!
- **Put Option (Right to Sell):** Like insurance! If a put lets you sell an asset for $K = ₹100$ and it crashes to ₹60, you collect **₹40** above market value. If it rises to ₹140, you ignore the put.

A **real option** brings that exact *"right, not obligation"* to **physical business assets**—expanding a plant (**call**), selling a failing line for **salvage value** (scrap/resale cash — **put**, just like paying a ₹5,000 insurance premium to cap a ₹50,000 loss), or waiting to build.

This flips risk from **symmetric** to **asymmetric**:
- **Fixed Commitment:** Payoff $= V_1 - 500$ (you eat all losses if $V_1 < 500$).
- **Option to Build:** Payoff $= \max(V_1 - 500,\, 0)$ (downside is **floored at ₹0**, while upside stays unlimited!).

> [!warning] Watch Two Big "Sign-Flip" & Overloaded Terms!
> 1. **Volatility ($\sigma$) Flips Sign!** In static NPV (Week 4), more uncertainty raises $r$ and *hurts* value. In real options, **higher volatility ($\sigma$) INCREASES option value!** *Proof:* With a ₹500 cr build cost and average Year 1 value ₹500 cr, low swings $\{450, 550\}$ give option payoffs $\{0, 50\}$ (mean **₹25 cr**), while wild swings $\{300, 700\}$ still floor the bad side at $0$ while lifting upside to $200$ (mean **₹100 cr**)!
> 2. **Option "Intrinsic Value" vs. Time Value:** In options, **intrinsic value** is the immediate exercise payoff ($\max(V-K, 0)$), and **time value** is the extra worth of waiting for good surprises while losses stay floored at 0. *(Note: Starting in **Week 7**, corporate valuation uses "intrinsic value" differently—to mean the DCF fundamental worth of an entire company!)*

## Three Conditions for Value — and the "Option vs. Hope" Discipline Test
Flexibility is worth serious money only when **three conditions** hold together: **(1) High uncertainty**, **(2) Irreversibility** (once poured, concrete/machinery is sunk), and **(3) Room to respond** (time window $T$ + incoming information).

> [!note] The 3-Question Discipline Test (Stop Fake "Strategic Value" Claims!)
> A proposed flexibility is a genuine **real option** ONLY if management specifies: **(1) The exact underlying asset**, **(2) The exercise cost ($I$ or salvage $A$)**, and **(3) The time window ($T$)**. Without all three, it is wishful thinking ("hope"), worth strictly **₹0**!

## Decision Trees (Week 5) vs. Real Options Lattices (Week 6)

| Dimension | Week 5: Decision Tree | Week 6: Real Options Binomial Lattice |
| :--- | :--- | :--- |
| **Branches** | Subjective labels ("Strong" vs. "Weak") | Project asset value $V_t$ scaled by volatility factors ($u, d$) |
| **Probabilities** | Personal executive guesses ($0.6$ vs. $0.5$) | Market-consistent **risk-neutral weights** ($p$) from $\sigma$ and $r_f$ |
| **Discount Rate** | Flat corporate cost of capital ($r = 12\%$) | **Risk-free rate** ($r_f = 7\%$, govt bond; risk sits inside $p$) |
| **Sensitivity to Bias** | Fragile (a 10 pp guess change flips the vote!) | Objective (depends on structural volatility $\sigma$, not opinions) |

## The Unifying Formula: Expanded NPV
$$
\text{Expanded NPV} = \text{Static NPV} + \text{Value of Real Options}
$$
Because you never exercise an option at a loss, $\text{Value of Real Options} \ge 0$. *Quick walkthrough:* NovaTech builds half of Project A today for ₹500 cr (passive static NPV = **₹70 cr**) and holds a Year 1 expansion call ($K = ₹500\text{ cr}$). If Year 1 value is ₹700 cr (strong) or ₹400 cr (weak), payoffs are $\max(700-500,0)=₹200\text{ cr}$ and $\max(400-500,0)=₹0$. If rolling back at $r_f = 7\%$ values that call at **₹30 cr**, then $\text{Expanded NPV} = 70 + 30 = \mathbf{₹100\text{ cr}}$!

---

# 6.2 Six Types of Real Options & How They Interact

| Option Type | Direction | Plain-English Right | Financial Twin | Example (NovaTech / Coffee Shop) |
| :--- | :--- | :--- | :--- | :--- |
| **1. Expand** | Upside | Pay extra to add capacity if sales boom | Call | Pay ₹500 cr in Yr 1 for 2nd half-line; open 2nd café after Outlet 1 hits ₹20L profit |
| **2. Defer (Wait)** | Upside (selective) | Delay spending until uncertainty clears | Call | Hold Project A's 2-yr site lease before spending ₹1,000 cr |
| **3. Grow** | Upside (gateway) | Use a platform bet to unlock follow-on projects | **Compound** *(option on an option)* | Project A as a platform for next-gen electronics; brand launching new lines |
| **4. Abandon** | Downside | Shut down permanently & sell for salvage | Put | Sell 1-yr-old half-line for ₹480 cr; close losing café |
| **5. Contract** | Downside | Scale back output or close bad units only | Partial Put | Run half-line slower; close losing Outlet A (−₹5L) while keeping Outlet B (+₹10L) |
| **6. Switch** | Both ways | Pivot inputs, outputs, or locations | Call + Put | Dual-fuel plant (gas vs. oil); café adding pasta & pizza |

**NovaTech's Deferral Tension (Proposal 3):** Delaying via a 2-year lease protects ₹1,000 cr from a bust—**but waiting is NOT free!** Project A earns **₹210 cr** in Year 1 cash flow; waiting forfeits that cash and risks **competitive preemption** (a rival jumps in first, grabs customers/distributors, and steals **first-mover advantage**).

**When Can You Add Options Together?**
- **Non-overlapping (disjoint) states $\implies$ Additive:** In the CFO's staged plan, you expand *only* if demand is up and abandon *only* if demand is down $\implies \text{Total Option Value} = C_{0,\text{expand}} + P_{0,\text{abandon}}$.
- **Sequential / Gated (**compound**) or multi-uncertainty (**rainbow**) $\implies$ Non-Additive:** You can't expand a factory you haven't built yet! Coupled options must be priced together on one combined lattice.

> [!warning] Three Real-Options Pitfalls (+ 4-Step Screening Checklist)
> 1. **Option vs. Hope:** *"Opens strategic growth"* = ₹0. *"Physical layout to add Line 2 in Year 2 for ₹200 cr if utilization > 80%"* = Real Option!
> 2. **The "Infinite Waiting" Myth:** Waiting longer isn't always better—extra information slows down while lost cash flows and rival preemption pile up, giving net deferral value an **inverted U-shape** over time.
> 3. **The Additive Fallacy Across Competing Plans:** Never add deferral value (₹30 cr) onto Immediate Static NPV (₹140 cr) to claim ₹170 cr! Competing strategies *replace* each other—pick $\max(\text{Immediate},\; \text{Staged},\; \text{Deferral})$.
>
> *4-Step Screening Checklist:* (1) Verify real contractual/physical right → (2) Specify trigger, cost, window → (3) Map interactions (additive vs. coupled) → (4) Check materiality (if $\sigma$ is tiny, static NPV is fine).

---

# 6.3 Building the Binomial Lattice & Risk-Neutral Pricing

Instead of guessing "Strong" or "Weak," a **recombining binomial lattice** tracks the project's **gross underlying asset value** $V_t$ (PV of operating cash flows *before* subtracting build cost $I$: for Project A, $V_0 = ₹1{,}140.2\text{ cr}$, so $V_0 - I = ₹140.2\text{ cr}$). It needs **4 inputs**: $V_0 = ₹1{,}140.2\text{ cr}$, annual **volatility ($\sigma$)**, step size $\Delta t = 1\text{ yr}$, and **risk-free rate** $r_f = 7\%$ (10-yr Indian government bond).

- **How to estimate $\sigma$ when factories aren't traded on a stock exchange:** Triangulate from Week 5! Decision tree gives $\sigma_{\text{tree}} = \frac{1}{2}\ln(579.1 / 442.5) \approx 13.5\%$; Monte Carlo gives $\sigma_{\text{MC}} = 104 / 1{,}140.2 \approx 9.1\%$. Rounding conservatively gives **$\sigma = 14\%$**.
- **Up ($u$) & Down ($d$) Multipliers (Cox–Ross–Rubinstein):**
  $$
  u = e^{\sigma\sqrt{\Delta t}} = e^{0.14} \approx 1.1503, \qquad d = \frac{1}{u} = e^{-0.14} \approx 0.8694
  $$
  Because $u \cdot d = 1$, an up-then-down move lands on the exact same node as down-then-up (**recombining**—only $t+1$ nodes at step $t$ instead of $2^t$!).
- **Cash Yield ($y$) — The Cost of Waiting:** Waiting forfeits Year 1's ₹210 cr cash flow, just like a stock dropping when it pays a dividend that option holders don't receive:
  $$
  y = \frac{CF_1}{V_0(1+r)} = \frac{210}{1{,}140.2 \times 1.12} \approx \mathbf{16.4\%} \qquad (1 - y \approx 0.8356)
  $$
  So after $k$ up moves and $t-k$ down moves, $V_{t,k} = V_0 u^k d^{t-k}(1-y)^t$.
- **Risk-Neutral Weight ($p$) & Why We Discount at $r_f$:** By the **replicating portfolio** & **no-arbitrage** principle (matching an option's payoffs using the asset + safe borrowing means no free lunch—so subjective demand odds drop out!), we find the unique weight $p$ where expected 1-year growth equals $r_f$:
  $$
  p = \frac{(1 + r_f) - d}{u - d} = \frac{1.07 - 0.8694}{1.1503 - 0.8694} = \mathbf{0.714}, \qquad 1 - p = \mathbf{0.286}
  $$
  *(Requires no-arbitrage check $d < 1 + r_f < u$ so $0 < p < 1$. Verify: $0.714(1{,}311.6) + 0.286(991.3) = ₹1{,}220.0\text{ cr} = 1{,}140.2 \times 1.07$!)*

> [!warning] Crucial Trap: $p = 0.714$ Is NOT a Real-World Forecast!
> - **Standard DCF** puts real-world expectations in the top and adjusts for risk in the **bottom** ($r = 12\%$).
> - **Risk-Neutral Option Pricing** already baked the risk adjustment into the **top** via $p$, so you MUST discount at **$r_f = 7\%$**! Discounting risk-neutral payoffs at $12\%$ **double-counts risk** and severely underprices every option!

**Project A's 2-Year Post-Yield Lattice ($y = 16.4\%$, multiplying each step by $0.8356$):**

| Lattice Level | Year 0 | Year 1 | Year 2 |
| :--- | :---: | :---: | :---: |
| **Upper ($u / uu$)** | — | ₹1,095.9 cr | **₹1,053.3 cr** *(only node > ₹1,000 cr!)* |
| **Middle ($0 / ud$)** | ₹1,140.2 cr | — | ₹796.1 cr *(recombines!)* |
| **Lower ($d / dd$)** | — | ₹828.3 cr | ₹601.7 cr |

---

# 6.4 Pricing Expand & Abandon Options (CFO's Staged Half-Line)

Building half a plant today costs $I_{\text{half}} = ₹500\text{ cr}$, with $V_{0,\text{half}} = 1{,}140.2/2 = ₹570.1\text{ cr}$ (passive static NPV = **₹70.1 cr**). Halving Year 1's post-yield lattice nodes gives $V_{1,u} = \mathbf{₹548.0\text{ cr}}$ and $V_{1,d} = \mathbf{₹414.1\text{ cr}}$. Now solve by **backward induction** (find terminal payoffs $\to$ roll back using $p=0.714$ and $r_f = 7\%$):

1. **Option to Expand (Call, strike $K_{\text{exp}} = ₹500\text{ cr}$):** Payoff $= \max(V_1 - 500,\, 0)$.
   - Up: $548.0 - 500 = ₹48.0\text{ cr}$; Down: ₹0.
   - Value today: $C_{0,\text{expand}} = \frac{0.714(48.0) + 0.286(0)}{1.07} = \mathbf{₹32.0\text{ cr}}$.
2. **Option to Abandon (Put, salvage $A = ₹480\text{ cr}$):** Exiting trades **continuation value** $V_1$ for $A$, so Payoff $= \max(480 - V_1,\, 0)$.
   - Up: ₹0; Down: $480 - 414.1 = ₹65.9\text{ cr}$.
   - Value today: $P_{0,\text{abandon}} = \frac{0.714(0) + 0.286(65.9)}{1.07} = \mathbf{₹17.6\text{ cr}}$.
3. **Combined Staged Value vs. Immediate Full Build:** Because expand & abandon occur in separate states, they add cleanly:
   $$
   \text{Total Options} = 32.0 + 17.6 = \mathbf{₹49.6\text{ cr}} \implies \text{Expanded NPV}_{\text{staged}} = 70.1 + 49.6 = \mathbf{₹119.7\text{ cr}}
   $$
   *(Why ₹49.6 cr vs. Week 5 decision tree's ₹55.8 cr? Volatility calibration shifted up/down nodes slightly and risk-neutral pricing removed subjective 60/40 bias—yet the ₹49.6 cr answer never depends on executive opinion!)*
   **Verdict:** Even with +₹49.6 cr of flexibility, staging (**₹119.7 cr**) still trails **Immediate Full Build (₹140.2 cr)** by **₹20.5 cr**!

> [!warning] Trap: "Expanded NPV Always Wins!"
> False! Real options always lift a project above *its own* passive baseline (`119.7 > 70.1`), **not** automatically above a *different* design with stronger early cash flows (`140.2` full build)!

---

# 6.5 Mapping Stock Options to Real Projects (and What Moves Value)

Every stock option and real option runs on the **exact same 6 levers**:

| Stock Option Lever | Real Project Twin | Call (Expand/Defer) if $\uparrow$ | Put (Abandon/Contract) if $\uparrow$ | Plain-English Why |
| :--- | :--- | :---: | :---: | :--- |
| Share Price ($S$) | Project PV ($V_0$) | **Up ($\uparrow$)** | **Down ($\downarrow$)** | Higher value boosts calls, moves away from salvage floor |
| Strike ($K$) | Build Cost ($I$) / Salvage ($A$) | **Down ($\downarrow$)** ($I\uparrow$) | **Up ($\uparrow$)** ($A\uparrow$) | Costlier build hurts calls; better resale helps puts |
| Time ($T$) | Decision Window ($T$) | **Up ($\uparrow$)** *(less yield)* | **Up ($\uparrow$)** | More time = more upside chance with 0 floor |
| Volatility ($\sigma$) | Project Volatility ($\sigma$) | **Up ($\uparrow$)** | **Up ($\uparrow$)** | **Helps BOTH!** Wider good tail, bad tail stays capped at 0 |
| Risk-Free Rate ($r_f$) | Govt Bond Yield ($r_f$) | **Up ($\uparrow$)** | **Down ($\downarrow$)** | Shrinks PV of delayed build bill $I$ (good for calls) & delayed salvage $A$ (bad for puts) |
| Dividend Yield ($q$) | **Cash Yield ($y$)** | **Down ($\downarrow$)** | **Up ($\uparrow$)** | Lost cash while waiting shrinks $V_t$ (hurts calls, helps puts) |

*(Vocabulary: **In-the-money** = positive payoff if exercised right now; **out-of-the-money** = would lose money if exercised now. **European-style** = exercise at $T$ only; **American-style** = exercise any time up to $T$. Practitioners prefer **binomial lattices** over the continuous **Black-Scholes formula** because lattices are visual and handle American early exercise—and mathematically converge to Black-Scholes as $\Delta t \to 0$!)*

**Four Real-World Gaps vs. Traded Options:** (1) $V_0$ is estimated (model error); (2) $\sigma$ is estimated; (3) **Execution & Credit-Crunch Risk** (unlike automatic exchange clearing, if a bank lending freeze hits during a boom and you can't raise funds to expand, option value collapses toward ₹0!); (4) Future build cost $I$ can inflate too. *(Always audit recommendations with the **7-Step Validation Checklist**: real flexibility? enough $T$? material $\sigma$? can we execute/fund it? quantified $y$? solid inputs? robust sensitivity?)*

---

# 6.6 Valuing the 2-Year Option to Defer (Fixed vs. Open Window)

Why did Operations ("build now!") and Strategy ("wait 2 years!") clash on Proposal 3? One hidden assumption: **cash yield ($y$)**!
- **Fixed Market Window ($y = 16.4\%$):** Competitors and product cycles don't wait—every year of delay permanently loses a year of cash flows.
- **Open Market Window ($y = 0\%$):** Patents or patient demand simply slide the cash flows forward with zero loss.

This 2-year lease is an **American-style call option** ($K = ₹1{,}000\text{ cr}$). At Year 2, $C_{2,k} = \max(V_{2,k} - 1{,}000,\, 0)$. At earlier nodes ($t=0,1$), compare **Build Now** vs. **Keep Waiting**:
$$
C_{t,k} = \max\!\left(V_{t,k} - K,\;\; \frac{p \cdot C_{t+1,k+1} + (1-p) \cdot C_{t+1,k}}{1 + r_f}\right)
$$
Here $C_0$ is **Expanded NPV**, and **Value of Option to Defer** $= C_0 - \text{Static NPV}$.

| Case | Year 2 Payoffs (`uu / ud / dd`) | Year 1 (`u / d`) Optimal Action | Year 0 (`Build Now` vs. `Wait`) | Deferral Option Value | Verdict |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **A: Fixed Window ($y=16.4\%$)** | `53.3 / 0 / 0` | Up: $\max(95.9, 35.6)=\mathbf{95.9}$ (Build)<br/>Down: $\mathbf{0}$ (Wait) | $\max(140.2,\; \frac{0.714(95.9)}{1.07}=64.0) = \mathbf{140.2}$ | **₹0 cr** | **Build Immediately!** |
| **B: Open Window ($y=0\%$)** | `508.7 / 140.2 / 0` | Up: $\max(311.6, 377.0)=\mathbf{377.0}$ (Wait)<br/>Down: $\max(-8.7, 93.6)=\mathbf{93.6}$ (Wait) | $\max(140.2,\; \frac{0.714(377)+0.286(93.6)}{1.07}=276.7) = \mathbf{276.7}$ | **₹136.5 cr** | **Defer / Wait!** |

**The Strategic Flip Point ($y^*$):** Plotting waiting value against $y$ crosses ₹140.2 cr at **$y^* = 7.7\%$**! If $y < 7.7\%$, **Defer**; if $y > 7.7\%$, **Build Now**.

> [!warning] Myth: "High Volatility Always Means Wait!"
> **False!** At $y = 16.4\%$, even **doubling volatility** from $14\%$ to $30\%$ leaves Project A's deferral option near **₹0**—because losing $16.4\%$ of value every year crushes the upside of waiting! Never advise waiting on $\sigma$ alone without checking $y$.

*Real-world uses:* **Pharma R&D** (Phase I $\to$ II $\to$ III clinical trials = compound options) and **toll roads** (4-to-6 lane widening). Before deferring, pass the **3-Step Boardroom Checklist**: (1) $y < 7.7\%$? (2) Safe from rival preemption? (3) Execution discipline to actually walk away if demand flops (no **sunk-cost bias** over lease fees)?

---

# 6.7 Real-World Case Studies & Practice

- **4-Stage Analytic Ladder:** Static NPV (point guess) $\to$ Scenarios (Worst/Base/Best) $\to$ Monte Carlo (1,000-run bucket example: modal peak $+₹20\text{–}50\text{ cr}$ at $60\%$, total loss odds $0.2\%+2.5\%+7.5\% = \mathbf{10.2\%}$) $\to$ Decision Trees & Real Options (active flexibility).
- **Coffee Shop Rollout (Delhi NCR):** Opening 5 outlets Day 0 costs ₹1 cr (₹20L each; Year 1 outcomes: 20% +₹20L, 50% +₹10L, 30% −₹5L).
  - *Worst-case loss:* 5 outlets Day 0 loses ₹100L outlay + ₹25L operating loss = **₹1.25 cr** vs. 1 pilot outlet (₹20L + ₹5L) = **₹25 lakh** — an **$80\%$ drop in worst-case capital destruction**! **Leasing** space instead of buying real estate keeps exit costs low.
  - *All 6 options in action:* Expand (Outlet 2 at ₹20L profit), Abandon (close −₹5L shop), Defer (wait for target sales), Contract (close losing Outlet A while keeping +₹10L Outlet B), Switch (add pasta/pizza), Grow (brand platform).
  - *Preemption & Capital Rationing:* Moving too slowly while raising **VC** (venture capital — private funding for fast-growing startups) lets a cash-rich rival (**Third Wave Coffee** watching **Blue Tokai**) lock up prime sites first! Under a ₹50L/yr budget cap (**capital rationing**), compare NPV, IRR, and payback across 10 Kiosks (₹5L each) vs. 5 Small Stores (₹10L) vs. 1 Flagship (₹50L).
- **Commercial Due Diligence & Market Sizing (No History?):** Benchmark rivals and build a bottom-up funnel (exclude pre-decision diligence fees like ₹5L as **sunk costs**!). *CyberHub Café:* $50{,}000$ daily workers $\times 5\%$ seeking meeting spot ($2{,}500$) $\times 20\%$ formal meetings ($500$) $\times 20\%$ share ($100$ customers/day) $\times ₹500$ **AOV** (Average Order Value) $= \mathbf{₹50{,}000\text{/day}}$ sales!
- **Cross-Functional Teamwork (Prestige Group ₹500 cr Bengaluru case):** Operations (costs/history) + Legal (zoning risk, e.g., 20-floor cap vs. 35 modeled hits **enterprise value** — total business worth) + Finance/CA (NPV/IRR model) + **Data Scientists** (mining store data, Monte Carlo & option lattices) $\to$ CIO/CFO $\to$ CEO.

---

# 6.8 Weeks 4–6 Master Synthesis & Final NovaTech Verdict

| Week | Core Question | Tool | NovaTech Project A Verdict |
| :--- | :--- | :--- | :--- |
| **Week 4** | *Is it worth building?* | Static NPV ($r=12\%$) | **Yes:** Static NPV = **₹140.2 cr** ($V_0 = ₹1{,}140.2\text{ cr}$, $I = ₹1{,}000\text{ cr}$) |
| **Week 5** | *How sure are we?* | Monte Carlo & Decision Tree | **Risky:** Mean ₹38 cr, $\sigma = ₹104\text{ cr}$, **35% loss risk**; tree fragile to subjective $p$ |
| **Week 6** | *What are choices worth?* | Binomial Lattice ($\sigma=14\%, r_f=7\%, p=0.714$) | **Staged:** $70.1 + 49.6 = \mathbf{₹119.7\text{ cr}}$ ($C=32.0, P=17.6$). **Deferral:** **₹0** fixed ($y=16.4\%$); **₹136.5 cr** open ($y=0\%$); flip **$y^* = 7.7\%$**. |

**Final Recommendation:** **Build the full plant immediately** (₹140.2 cr beats staged ₹119.7 cr by ₹20.5 cr, and fixed-window deferral = ₹0). *Crucial reminder:* Real options do **not** magically erase Week 5's $35\%$ loss chance—they prove that paying to hedge it via staging or waiting costs more in lost immediate cash than the protection is worth! *(Next up in **Part III, Week 7**: scaling from a single factory to valuing an entire company!)*

---

# Quick Exam Cheat Sheet

## Plain-English Word List

| Term | Simple Meaning |
| :--- | :--- |
| **Real Option** | The *right, not obligation*, to expand, abandon, defer, contract, or switch a physical business project. |
| **Call / Put Option** | Right to **buy** (expand/defer: $\max(V-K, 0)$) / Right to **sell** (abandon for salvage: $\max(A-V, 0)$). |
| **Expanded NPV** | $\text{Static NPV} + \text{Value of Real Options}$ (always $\ge$ its own Static NPV). |
| **Compound / Rainbow Option** | An option that unlocks another option (growth/phased R&D) / option driven by multiple linked risks. |
| **3-Question Discipline Test** | Real option requires (1) Underlying asset, (2) Exercise cost ($I/A$), (3) Time window ($T$) — else "hope" = ₹0! |
| **Recombining Binomial Lattice** | Up/down value grid where $u = e^{\sigma\sqrt{\Delta t}}$ and $d = 1/u$, so up-then-down meets down-then-up. |
| **Cash Yield ($y$)** | Fraction of project value lost each year you wait ($CF_1 / [V_0(1+r)]$; like dividend drag on a stock). |
| **Risk-Neutral Weight ($p$)** | Math weight $\frac{(1+r_f)-d}{u-d}$ allowing safe discounting at $r_f$ — **NOT** a real-world demand probability! |
| **European vs. American Option** | Exercisable only at end date $T$ vs. exercisable any time up to $T$ (why lattices beat Black-Scholes!). |
| **Competitive Preemption** | A rival moving first while you wait and permanently stealing market share / prime sites. |
| **Strategic Flip Point ($y^*$)** | Exact annual delay cost where waiting and building now tie (`7.7%` for NovaTech). |
| **Credit Crunch / Sunk-Cost Bias** | Lending freeze that kills real expansion ability / refusing to quit after spending lease or study fees. |

## How to Answer Typical Subjective Exam Questions

1. **"Why do real options beat decision trees, and why does higher volatility INCREASE option value?"** — Decision trees rely on subjective $p$ (causing stalemates) and one constant $12\%$ discount rate even though flexibility changes risk node by node. ROV uses volatility-calibrated lattices, risk-neutral weights $p$, and safe discounting at $r_f$. Higher $\sigma$ raises both calls and puts because payoffs are asymmetric: losses stay floored at 0 while the winning tail grows wider!
2. **"Explain all six real options and when multiple options can (or cannot) be added together."** — List **Expand** (call), **Defer** (call), **Grow** (compound), **Abandon** (put), **Contract** (partial put), and **Switch** (call+put) using NovaTech or the Delhi NCR coffee shop. Add values *only* when exercise states don't overlap (e.g., Expand in up, Abandon in down $\to 32.0 + 17.6 = ₹49.6\text{ cr}$); sequential/gated options must be solved jointly, and never add competing strategies (use $\max$)!
3. **"Why is $p = 0.714$ paired with $r_f = 7\%$ instead of $r = 12\%$? What error occurs if you use $12\%$?"** — By replicating portfolios and no-arbitrage, $p$ is a risk-adjusted pricing weight (not a demand forecast) that already adjusts for risk in the **numerator**. Therefore you discount only for pure time at $r_f = 7\%$. Discounting risk-neutral expectations at $12\%$ **double-counts risk** and severely undervalues every option.
4. **"Why did NovaTech's 2-year deferral option swing from ₹0 to ₹136.5 cr, and does high volatility always justify waiting?"** — Contrast **Fixed Window** ($y = 16.4\%$ lost Year 1 cash → Wait = ₹64 cr < Build ₹140.2 cr → option = **₹0**) vs. **Open Window** ($y = 0\%$ → Wait = ₹276.7 cr → option = **₹136.5 cr**), pinpointing flip point **$y^* = 7.7\%$**. Refute the volatility myth: at $y = 16.4\%$, doubling $\sigma$ to $30\%$ still gives ~₹0 deferral value because compounding cash loss overwhelms variance!
5. **"Use the Coffee Shop & NovaTech cases to explain staging's downside benefit, preemption risk, and real-world limits of ROV."** — Coffee shop staging cuts worst-case Year 1 loss by **80%** (₹1.25 cr $\to$ ₹25L), yet waiting too slowly risks rival preemption (**Blue Tokai vs. Third Wave**). On NovaTech, full build (₹140.2 cr) still beats staged (₹119.7 cr) because lost early cash outweighs ₹49.6 cr flexibility. Note 4 practical limits: estimated $V_0$, estimated $\sigma$, credit-crunch execution risk, and uncertain future build costs $I$.
