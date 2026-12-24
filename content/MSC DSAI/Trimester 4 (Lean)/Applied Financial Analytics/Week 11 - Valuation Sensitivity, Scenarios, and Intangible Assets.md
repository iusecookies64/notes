> [!info] Lean Exam Briefing
> **The Big Picture:** A single DCF number like Rs. 191 per share hides massive forecast risk; this week teaches you how to replace fragile point estimates with a stress-tested valuation range, attach real probabilities, and carve out how much of that value lives in an invisible asset—the company's brand.
> **Read Time:** ~7 min | **Full Deep-Dive:** [Open Original Note](<../../Trimester 4/Applied Financial Analytics/Week 11 - Valuation Sensitivity, Scenarios, and Intangible Assets.md>)

# The Big Picture: What This Week Is Really About

Imagine walking into an investment committee meeting and declaring, *"NovaTech is worth Rs. 191 per share."* The first question you'll get isn't *"Nice spreadsheet!"*—it's *"Sure, but what happens if you're wrong?"* Coming out of Week 10, your audited three-statement **Discounted Cash Flow (DCF)** model says NovaTech Ltd. (an NSE-listed Indian consumer electronics maker) is worth **Rs. 191**, earlier methods from Weeks 8 and 9 scattered between **Rs. 163 and Rs. 224**, and the stock is actually trading on the exchange at **Rs. 160**. Because a corporate DCF depends on more than 20 uncertain future assumptions—what this week calls an expanding **"surface area of being wrong"**—handing a client one rigid number is intellectually dishonest.

So Week 11 builds a five-step pipeline that turns a single fragile guess into an honest, boardroom-ready valuation story. First, you poke one or two dials at a time to see which assumptions can blow up the model (`11.1`). Once you know *that*, a new headache shows up: real markets don't move one dial at a time, so you bundle linked inputs into coherent business stories and compare five valuation methods on one chart (`11.2`). Still, stories don't tell you *odds*, so you run 10,000 simulated futures to measure the probability that NovaTech really beats Rs. 160 (`11.3`). Then, peeking at the balance sheet reveals a fresh mystery—a massive **Rs. 4,800 crore** gap between market value and book equity—so you value the invisible brand moat using **Relief from Royalty** (`11.4`). Finally, you wire the entire toolkit into a clean, modular Excel workbook (`11.5`), setting the stage for Week 12's automated Buy/Hold/Sell dashboard.

```mermaid
flowchart LR
    A["11.1 Sensitivity\n(Tornado & 2-Way Grid)"] --> B["11.2 Scenarios &\nFootball Field"]
    B --> C["11.3 Monte Carlo\n(10,000 Trials)"]
    C --> D["11.4 Brand Value\n(Relief from Royalty)"]
    D --> E["11.5 Excel Lab\n(Parts A, B, C)"]
```

---

# 11.1 Valuation Sensitivity Analysis: Finding the Pressure Points

Before you build elaborate scenarios or run thousands of simulations, you need triage. Which of your 20+ inputs actually steer the ship, and which ones are just background noise? **Sensitivity analysis** answers that question by nudging inputs individually and watching the share price react.

## Why Denominator Inputs Hijack Every DCF

Explicit financial forecasts usually stop at five years, so a standard DCF sweeps everything from Year 6 to infinity into one **Terminal Value ($TV$)** using the Gordon Growth perpetuity formula. Because $TV$ typically represents **60% to 80% of Enterprise Value ($EV$)**—and **75%** for NovaTech—the variables sitting in its denominator act like dynamite:

$$
V = \frac{CF_1}{WACC - g}
$$

In plain English, this just says value equals next year's cash flow divided by the gap between what investors demand ($WACC$) and how fast the business grows forever ($g$). Cash flow in the numerator scales strictly 1-to-1: nudge $CF_1$ up by 1%, and value ticks up by 1%. But the denominator $(WACC - g)$ is **convex**—meaning equal pushes up and down produce lopsided swings, and letting $g$ creep close to $WACC$ sends value exploding upward. In the perpetuity example ($CF_1 = \text{Rs. } 100$ crore, $WACC = 12.7\%$, $g = 5.0\%$), a single 1-percentage-point bump in $g$ to 6.0% blasts value up by roughly **15%** (from Rs. 1,299 crore to Rs. 1,493 crore), whereas a 1% bump in cash flow adds just **1%**. Similarly, shaving $WACC$ by 1 pp adds +Rs. 194 crore, while raising it by 1 pp knocks off only Rs. 149 crore.

> [!warning] Never Let $g$ Meet or Beat $WACC$
> In the live review session ($WACC = 16.04\%$), nudging $g$ from 5% to 7% gently lifted firm value from Rs. 15 lakh to Rs. 16.36 lakh—but pushing $g$ to 15% sent it skyrocketing to **Rs. 72 lakh**. If $g \ge WACC$, the formula breaks completely (dividing by zero or turning negative).

## Tornado Charts: Ranking What Deserves Your Time

**One-way sensitivity analysis** varies one input between a plausible low and high bound *ceteris paribus* (holding everything else frozen at the base case) and records its **total swing** ($V_{\max} - V_{\min}$). Stack those horizontal bars from widest swing at the top to narrowest at the bottom, and you get a **tornado chart**.

For NovaTech (base case Rs. 191/share), testing eight inputs produced a vivid lesson in prioritization:

| Rank | Input Driver | Key Takeaway / Total Swing |
| :---: | :--- | :--- |
| 1 | **$WACC$** (11.7% to 13.7%) | **Rs. 62/share** (Rs. 164–226; asymmetric around Rs. 191) |
| 2 | **Terminal growth ($g$)** | **Rs. 47/share** (Rs. 170–217) |
| 3 | **Fixed asset turnover** | **Rs. 43/share** (capital efficiency lever) |
| 4 | **COGS % (gross margin)** | **Rs. 39/share** (profitability lever) |
| 5 | **Unit volume growth** | **Rs. 14/share** (Rs. 183–197) |
| 6–8 | Price growth, inventory days, minor WC | **< Rs. 10/share each** |

Notice the counterintuitive surprise at Rank 5: **faster unit volume growth barely moves the needle (Rs. 14)!** Why? Because in a linked three-statement model, selling more physical gadgets forces NovaTech to spend proportionally more on **CAPEX** (new capacity) and **working capital** (extra inventory and receivables). Those cash outflows swallow most of the extra profit. The practical payoff for **due diligence** is clear: spend your time grilling $WACC$, $g$, fixed asset turnover, and gross margins—not agonizing over minor working-capital tweaks.

## Two-Way Sensitivity Grids: When Macro Moves Together

One-way tests hit a wall because interest rates and growth rarely move alone—monetary tightening tends to push $WACC$ *up* and $g$ *down* together. A **two-way sensitivity grid** evaluates a whole matrix of $(WACC, g)$ pairs simultaneously, holding base-case operating cash flows ($FCFF$) fixed, subtracting **Net Debt** (Rs. 1,600 crore), and dividing by **Shares Outstanding** (50 crore) to map **Enterprise Value $\to$ Equity Value per share**.

Across NovaTech's $5 \times 5$ grid ($WACC$ from 11.7% to 13.7%; $g$ from 4.0% to 6.0%), share value runs from **Rs. 148** (pessimistic corner) to **Rs. 263** (optimistic corner), with the central $3 \times 3$ block spanning **Rs. 167 to Rs. 222**. Color-coding against the **Rs. 160** market price tells the story at a glance:
- **Green (> Rs. 190):** upper-right region and base case (Rs. 191).
- **Yellow (Rs. 160–190):** lower-central diagonal.
- **Red (< Rs. 160):** only **3 of 25 cells** (Rs. 148, 155, 159).

To drop below Rs. 160 under base-case operations, NovaTech must suffer **both** $WACC \ge 13.2\%$ **and** $g \le 4.5\%$ at once—a meaningful **margin of safety** (valuation cushion between intrinsic value and market price; don't confuse it with *profit margin*, which measures profit per rupee of sales!).

> [!note] A Grid Maps Possibilities, Not Probabilities
> Every cell in a sensitivity grid is a conditional "if–then" calculation—not a forecast of how likely that macro pair is. And remember the four classic sensitivity traps: poorly calibrated bounds, ignoring correlations, violating $g < WACC$, and showing raw grids with no market-price anchor.

---

# 11.2 Scenario Analysis, Football Fields, and Private Comps

Once you finish testing $WACC$ and $g$, a bigger headache appears: two-way grids freeze *every* operating cash flow at the base case. Real business shocks don't politely stay in one cell. If a low-cost rival sparks a price war, selling prices drop and margins squeeze on the **Income Statement**, unsold stock piles up as inventory days stretch on the **Balance Sheet**, and cash gets trapped on the **Cash Flow Statement**—all at once.

## One-Way Sensitivity vs. Scenario Analysis vs. Monte Carlo

| Framework | What Moves? | Underlying Story | Question Answered |
| :--- | :--- | :--- | :--- |
| **Sensitivity (`11.1`)** | 1 or 2 isolated dials | None (partial derivative test) | *"Which single dial moves value the most?"* |
| **Scenario (`11.2`)** | Correlated bundle of drivers | Explicit qualitative narrative | *"What is it worth under plausible business futures?"* |
| **Monte Carlo (`11.3`)** | Random draws from distributions | Joint statistical uncertainty | *"How likely is intrinsic value to beat the market price?"* |

The golden rule of scenario building is **narrative coherence**: every number that shifts inside a scenario must follow logically from one business story. You can't project slashing prices while margins mysteriously expand unless you document the cost cuts making that happen.

## The Scenario Triad: Dynamic Drivers vs. Structural Constants

You build three plausible futures—**Bear** (real headwinds, not bankruptcy), **Base** (steady execution), and **Bull** (real tailwinds, not fantasy hyper-growth). The key architectural trick is splitting inputs into two buckets:
- **Dynamic Drivers** (move with the story): unit volume growth, price growth, COGS %, and inventory days.
- **Structural Constants** (locked across all three): $WACC$ (12.7%), $g$ (5.0%), tax rate $\tau$ (25%), fixed overhead, and receivables days. Locking $WACC$ and $g$ keeps you from mixing up *operational* risk with *macro discount-rate* swings.

Running NovaTech's triad yields a **Rs. 90 operational spread**:
- **Bear Case (*Price War*):** Slower volume, 1.0% price growth, higher COGS (66%, squeezing FY2030 EBITDA margin to 13.6%), 70 inventory days $\implies$ **Rs. 138/share**.
- **Base Case (*Steady Execution*):** Baseline projections $\implies$ **Rs. 191/share**.
- **Bull Case (*Strong New Range*):** Faster volume, 2.5% price growth, leaner COGS (64%), 55 inventory days $\implies$ **Rs. 228/share**.

Overlaying the **Rs. 160** market price immediately decodes what the market believes: Rs. 160 sits Rs. 31 below Base and only Rs. 22 above Bear, meaning investors are already pricing in serious competitive pain. Watch out for the three scenario traps: the **single-variable fallacy** (changing one input isn't a scenario), **internally contradictory narratives**, and **implausible extremes**. Also note your seat at the table matters: public **equity research analysts** are restricted to public filings (non-public tips are **insider trading**), keeping models leaner, whereas private **M&A investment bankers** access confidential internals and CFO guidance for deeper scenarios.

## The Football Field Chart: Putting Five Methods Side by Side

No single valuation method has a monopoly on truth. A **football field chart** stacks horizontal range bars from independent methodologies on one shared price axis with a vertical line marking the current stock price. Where most bars line up is the **valuation overlap zone**.

| Methodology | Low (Rs./share) | High (Rs./share) | Note |
| :--- | :---: | :---: | :--- |
| **DCF Scenarios** (Bear–Bull) | 138 | 228 | Widest band (Rs. 90 spread) |
| **Two-Way Sensitivity** (inner $3 \times 3$) | 167 | 222 | Macro uncertainty around base ops |
| **Monte Carlo** ($P_{10}$–$P_{90}$) | 165 | 217 | 80% empirical interval |
| **Peer Trading Multiples** (Week 9) | 163 | 207 | Market-anchored comps |
| **Two-Stage DDM** (Week 9) | 169 | 169 | Narrow single-point anchor |

Intersecting the bands gives an **overlap zone of Rs. 167 to Rs. 207** and a clean client summary range of **Rs. 165 to Rs. 200 per share**. Because NovaTech trades at **Rs. 160**—below four of the five bars and below the entire overlap zone—it looks undervalued on consensus fundamentals unless hidden operational risks are worse than the evidence shows.

## Valuing a Private Firm Without a Stock Price (XYZ FMCG Case)

What if your company isn't listed and has no market price to benchmark? The review session solved that for private **XYZ FMCG** using eight listed Indian FMCG peers (including Hindustan Unilever, ITC, Marico, Nestlé India, and others). Compute four multiples—$P/\text{Revenue}$, $EV/\text{EBITDA}$, $P/E$, and $P/B$—and aggregate across peers using the **median** so outliers don't skew the benchmark. Remember the **Book vs. Market vs. Intrinsic** distinction: Book Value is backward-looking accounting net worth, Market Cap is live trading price, and Intrinsic Value is forward-looking DCF.

> [!warning] Watch the Enterprise-to-Equity Bridge
> $P/\text{Revenue}$, $P/E$, and $P/B$ hand you **Equity Value** directly. **$EV/\text{EBITDA}$ hands you Enterprise Value**—you *must* subtract Debt (Rs. 500 crore for XYZ FMCG, assuming zero excess cash) to get Equity Value! That puts XYZ FMCG's negotiation range at **Rs. 4,812 crore ($P/E$ floor) to Rs. 5,662 crore ($EV/\text{EBITDA}$ anchor)**.

---

# 11.3 Monte Carlo Simulation: From Stories to Odds

Discrete Bear, Base, and Bull cases still dodge the investor's sharpest question: *"Sure, I see Rs. 138 to Rs. 228—but what are the actual **odds** that NovaTech is worth more than Rs. 160?"* **Monte Carlo simulation** scales Week 5's single-project simulation up to the entire integrated firm DCF.

Think of it like stress-testing a bridge across 10,000 different weather days. On each **trial** (iteration), the model draws random values from chosen **input distributions** for the key risk drivers, runs them through the linked DCF, and records the resulting share price. Afterward, you sort all 10,000 prices to read **percentiles** ($P_p$, the threshold below which $p\%$ of trials fall) and **empirical probabilities**:

$$
\hat{P}(\text{Event}) = \frac{\text{Number of trials satisfying Event}}{N}
$$

In plain English, it's just counting what fraction of your simulated futures beat a benchmark.

## Reading NovaTech's 10,000 Trials

Rather than randomizing every trivial cell, NovaTech models its two biggest operational uncertainties—**unit volume growth** (Normal centered at 9% fading to 3%, $\sigma = 2$ pp) and **COGS %** (Normal centered at 65%, $\sigma = 1$ pp)—while holding $WACC$ (12.7%) and $g$ (5.0%) fixed.

- **Shape & Center:** Prices span Rs. 120–280 with the modal peak at **Rs. 180–200** (37.6% of trials). Because symmetric Normal drivers enter the numerator, the histogram is nearly symmetric: **Mean (Rs. 190.3) $\approx$ Median (Rs. 189.8)**, matching Week 10's deterministic Rs. 191, with **SD = Rs. 20.5**.
- **80% Confidence Interval ($P_{10}$–$P_{90}$):** **Rs. 165 to Rs. 217 per share** (Rs. 164.6–217.1).
- **The Market-Price Odds:** Only **643 of 10,000 trials** land at or below Rs. 160 ($\hat{P}(V \le 160) = \mathbf{6.4\%}$), so **$\hat{P}(V > 160) = \mathbf{93.6\%}$ ($\approx 94\%$)**. Rs. 160 sits between $P_5$ (Rs. 157.2) and $P_{10}$ (Rs. 164.6).
- **Reality Check on Week 8:** Week 8's aggressive deterministic DCF (**Rs. 224**) sits right at $P_{95}$ (Rs. 224.7), with just a **5.4%** chance of being beaten—meaning it requires a rare lucky draw of booming demand and cheap costs at the same time.

## Why You Should Never Blindly Trust "94%"

> [!warning] Three Classic Monte Carlo Traps
> 1. **The Conditionality Trap:** $\hat{P}(V > 160) = 94\%$ is *not* an unconditional real-world guarantee—it means 94% *given the distributions you assumed*.
> 2. **Artificially Narrow Spread:** Fixing $WACC$ and $g$—the **top two** nonlinear tornado drivers in a DCF where $TV$ is 75% of $EV$—artificially squeezes the distribution and hides right-tail skewness. Letting them vary (with strict $g < WACC$ guardrails!) widens the spread and reduces upside certainty.
> 3. **Precision vs. Accuracy:** Cranking up $N$ shrinks sampling noise at $O(1/\sqrt{N})$, but a million trials built on biased assumptions just give you a very precise *wrong* answer.

Before putting simulation numbers in front of a board, run the **Five-Point Reliability Audit**: (1) verify top tornado drivers are included or stress-tested (enforcing $g < WACC$), (2) validate input distributions against historical data, (3) link correlated drivers instead of assuming independence, (4) check percentile stability across random seeds, and (5) confirm the simulation median (Rs. 189.8) anchors back to your deterministic base case (Rs. 191).

---

# 11.4 Intangible Asset & Brand Valuation: Relief from Royalty

Stepping back from the DCF, check NovaTech's balance sheet. With 50 crore shares at Rs. 160, its **Market Capitalization is Rs. 8,000 crore**—yet its **Book Value of Equity is only Rs. 3,200 crore** ($P/B = \mathbf{2.5\times}$). Where did the missing **Rs. 4,800 crore** go?

## Why Brands Are Invisible on Balance Sheets

Under **IFRS**, accounting conservatism and verifiability draw a sharp line between **capitalising** (putting an asset on the Balance Sheet) and **expensing** (writing it off immediately on the Income Statement). If you **buy** another company's brand in an M&A deal, you have a verifiable arm's-length invoice, so it gets capitalised. If you **build** your own brand internally (say, spending Rs. 100 crore on ads), auditors can't objectively separate lasting brand equity from short-term sales promos—so it is **expensed immediately**, leaving homegrown brands invisible on the balance sheet.

Two vocabulary traps worth keeping straight: **Goodwill** only appears after an M&A acquisition (purchase price minus fair value of identifiable net assets)—never from organic customer love. And **intangible amortisation** is the systematic non-cash write-down of finite-lived intangibles like patents or software (different from *loan amortisation*, which is paying back debt principal). Indefinite-lived acquired brands and Goodwill aren't routinely amortised under IFRS; they're tested annually for impairment.

A brand creates real economic value through two levers—**pricing power** (charging more than generic rivals) and **volume lift** (cheaper customer acquisition, higher repeat buying)—but **never claim the entire Rs. 4,800 crore market-to-book gap is brand value!** That gap bundles *all* off-balance-sheet drivers together: technology, distribution, human capital, customer relationships, and brand equity.

## Three Approaches to Valuing Intangibles

| Approach | Core Question | Strength | Weakness |
| :--- | :--- | :--- | :--- |
| **Cost** | *"What would it cost to rebuild this brand from scratch?"* | Objective accounting trail (good sanity check) | Cost spent $\ne$ value created |
| **Market** | *"What did buyers pay for standalone brands in M&A?"* | Anchored in real transaction prices | Standalone brand sales are rare and terms private |
| **Income** | *"What is the PV of future brand-driven cash flows?"* | Theoretically tied to cash generation | Hard to isolate brand cash flows from firm profits |

## Relief from Royalty (RfR): The "Owning vs. Renting" Trick

The **Relief from Royalty (RfR)** method cleverly blends the Income and Market approaches using one crisp counterfactual: *if NovaTech didn't own its trademark, it would have to rent it from a third party for a royalty percentage ($r_{\text{royalty}}$) of branded sales.* Owning the brand saves you that royalty—except a third-party royalty would have been **tax-deductible**, so owning the brand forfeits that corporate **tax shield**. That leaves the **after-tax royalty saved**:

$$
R^{\text{after-tax}}_t = \text{Branded Revenue}_t \times r_{\text{royalty}} \times (1 - \tau)
$$

In plain English, multiply branded sales by the licensing fee rate you'd pay a stranger, then keep only the after-tax portion $(1 - \tau)$ because the taxman would have subsidized the rest. Discount those five years of savings plus a Year-5 perpetual terminal value at firm $WACC$ (12.7%), and you get total brand value.

**Benchmarking the rate:** Real licensing contracts show global consumer giants paying roughly **3% to 5%** (e.g., Nestlé India pays ~4.5% to Nestlé Switzerland; Hindustan Unilever pays ~3.5% to Unilever UK). Since NovaTech is younger and regional, picking a conservative **3.0%** avoids inflating the brand. At $\tau = 25\%$, $WACC = 12.7\%$, and $g = 5.0\%$, NovaTech's brand is worth **Rs. 2,858 crore** (~**Rs. 57/share**, or roughly **26% of Enterprise Value**)—with tangible and operating assets making up the other 74%. Because $r_{\text{royalty}}$ sits linearly in the numerator, toggling it to **2.0%** yields **Rs. 1,906 crore** (Rs. 38/share), while **4.0%** yields **Rs. 3,811 crore** (Rs. 76/share).

> [!warning] The Cardinal Rule of Brand Valuation (Plus 4 Fatal Errors)
> **Never add brand value on top of Enterprise Value!** NovaTech's Rs. 11,129 crore EV *already* captures branded pricing power and volume—brand value (Rs. 2,858 crore) is a **slice inside EV**, never an extra layer. Avoid all four classic RfR blunders: (1) **double counting** on top of EV, (2) **mis-benchmarking** a regional brand with a global leader's 4.5% rate, (3) applying royalties to **unbranded / white-label sales** instead of branded revenue only, and (4) **forgetting taxes** $(1 - \tau)$.

---

# 11.5 Putting It Together: The Excel Lab Framework

The Week 11 workbook (`AFA1_Week11_Lab_Data.xlsx`) separates data, documentation, and live math across three clean sheets: **`ReadMe`** (case brief and color key: **Yellow** = student formula, **Blue** = template formula, **Grey** = fixed input, **Orange `Model!B4`** = interactive royalty rate toggle), **`NovaTech Data`** (read-only inputs, scenarios, MC stats, Week 9 benchmarks), and **`Model`** (Parts A, B, and C).

- **Part A (Two-Way Sensitivity Grid):** One copyable formula combines `NPV` (which assumes cash flows start at $t = 1$), the discounted Year-5 Gordon Growth $TV$, Net Debt, and Shares using mixed cell references (`$B8` pinning $WACC$, `C$7` pinning $g$), paired with `COUNTIF` to flag the 3 downside cells below Rs. 160. *(Review-session alternative for a live three-statement model: Excel's **Data $\to$ What-If Analysis $\to$ Data Table**.)*
- **Part B (Scenarios & Football Field):** Evaluates Bear, Base, and Bull DCF values with locked $WACC$ and $g$ constants (in a full 3-statement workbook, wired to a **Data Validation** dropdown + nested `IF` switch), then pulls Bear–Bull, inner $3 \times 3$ `MIN`/`MAX` sensitivity bounds, Monte Carlo $P_{10}$–$P_{90}$, and Week 9 benchmarks into the Football Field summary table.
- **Part C (Relief from Royalty):** Pulls branded revenue, applies `$B$4` and `(1 - tax)`, discounts at $WACC$, adds discounted Year-5 $TV$, reconciles Base EV to report Brand Share of EV, and tests `B4` at 2% and 4% before resetting to 3%.

> [!summary] The Executive Deliverable (Bridging to Week 12)
> Never hand a board an isolated point estimate. Report **Rs. 165–200/share** (inside the Rs. 167–207 overlap zone), backed by top tornado risks ($WACC$, $g$, fixed asset turnover, COGS %), operational scenarios (Rs. 138–228), conditional odds ($\hat{P}(V > 160) \approx 94\%$), and a brand moat carving out ~26% of EV—setting up Week 12's automated **Buy / Hold / Sell** dashboard.

---

# Exam Cheat Sheet: Key Points to Write

## Key Terms & Plain-English Meanings

| Term | Plain-English Meaning |
| :--- | :--- |
| **Tornado Chart** | Horizontal bar chart ranking drivers by *ceteris paribus* total swing ($V_{\max} - V_{\min}$) to prioritize due diligence. |
| **Denominator Convexity** | Value explodes nonlinearly as $(WACC - g)$ shrinks; $WACC$ and $g$ dominate DCF sensitivity. |
| **Margin of Safety** | Valuation cushion between intrinsic value (Rs. 191) and market price (Rs. 160)—*not* profit margin. |
| **Narrative Coherence** | Every shifting input in a scenario must follow logically from one underlying business story. |
| **Dynamic Drivers vs. Structural Constants** | Operating story levers (volume, price, COGS %, inventory days) vary; $WACC$, $g$, tax stay locked across scenarios. |
| **Football Field Chart & Overlap Zone** | Stacked range bars across independent valuation methods; the overlap zone (Rs. 167–207) marks consensus. |
| **Empirical Probability ($\hat{P}$)** | Share of Monte Carlo trials meeting a condition (e.g., 9,357 / 10,000 = 93.6% above Rs. 160). |
| **Capitalising vs. Expensing** | Recording an outlay as a Balance Sheet asset (acquired brands) vs. deducting immediately on the Income Statement (internal brands). |
| **Goodwill** | M&A-only accounting asset: purchase price paid above fair value of identifiable net assets. |
| **Relief from Royalty (RfR)** | Brand valuation via present value of after-tax licensing fees avoided by owning rather than renting. |

## If Asked in the Exam

1. **"Why do $WACC$ and $g$ dominate DCF sensitivity—and why does unit volume growth matter so little?"**
   Hit: $TV$ is 60–80% of EV (75% for NovaTech); numerator $CF_1$ is linear (1:1), denominator $(WACC - g)$ is convex (asymmetric swings, explodes as $g \to WACC^-$); unit volume growth forces offsetting CAPEX and working-capital reinvestment, leaving $FCFF$ swing small (Rs. 14 vs. Rs. 62 for $WACC$).
2. **"Compare sensitivity analysis, scenario analysis, and Monte Carlo simulation."**
   Hit: 1D/2D isolated perturbations (no story, finds top levers) vs. coherent multi-driver narrative bundles (Bear/Base/Bull, dynamic drivers vs. locked structural constants) vs. 10,000 random draws (continuous distribution, percentiles, conditional $\hat{P}(V > P_{\text{mkt}})$).
3. **"How do you turn multiple valuation methods into a single recommendation—especially for a private firm?"**
   Hit: Football field chart + overlap zone (NovaTech: Rs. 167–207 overlap, Rs. 165–200 client range vs. Rs. 160 market price). For unlisted firms (XYZ FMCG): peer *medians* across $P/\text{Rev}$, $EV/\text{EBITDA}$, $P/E$, $P/B$, remembering to subtract Debt from $EV/\text{EBITDA}$ to reach Equity Value.
4. **"Interpret NovaTech's Monte Carlo results and critique the '94% probability' claim."**
   Hit: 80% CI Rs. 165–217, mean $\approx$ median $\approx$ Rs. 190, $\hat{P}(V > 160) = 93.6\%$, Week 8's Rs. 224 sits at $P_{95}$ (5.4%). Critique via the conditionality trap, artificially narrow spread from fixing $WACC$/$g$, $O(1/\sqrt{N})$ precision vs. assumption accuracy, and the 5-point reliability audit.
5. **"Explain why internal brands are missing from the balance sheet and value a brand via Relief from Royalty."**
   Hit: IFRS verifiability (acquired = capitalised, internal = expensed); Goodwill ≠ brand reputation; pricing power & volume lift; Cost vs. Market vs. Income; RfR owning-vs-renting counterfactual, after-tax $(1 - \tau)$ royalty saved, benchmarked rate (3% for NovaTech $\implies$ Rs. 2,858 cr / ~26% of EV); cardinal rule (slice of EV, never added on top!).

## Common Traps to Avoid

- **Double-counting brand value:** Never add Rs. 2,858 crore onto Enterprise Value (Rs. 11,129 crore)—EV *already* includes branded cash flows.
- **Equating the market-to-book gap to brand value:** Rs. 4,800 crore includes tech, distribution, talent, and customer relationships—not just brand.
- **Violating RfR fundamentals:** Don't forget the $(1 - \tau)$ tax adjustment, don't apply royalties to unbranded/white-label sales, and don't assign global-leader rates (4.5%) to regional brands.
- **Misreading grids, scenarios, or simulations:** Grids show possibilities, not probabilities; changing one variable is sensitivity, not a scenario; and subtracting Debt from $EV/\text{EBITDA}$ is mandatory to reach Equity Value.
