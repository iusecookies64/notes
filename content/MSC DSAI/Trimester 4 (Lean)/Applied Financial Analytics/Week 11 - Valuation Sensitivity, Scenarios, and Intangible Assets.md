> [!info] Beginner-Friendly Lean Notes
> **What This Week Answers:** Because every valuation relies on 20+ uncertain guesses about the future, how do we replace one fragile price tag with honest valuation ranges, exact probabilities, and a fair way to measure hidden assets like a company's brand?
> **Read Time:** ~10 min | **Full Detailed Notes:** [Open Original Note](<../../Trimester 4/Applied Financial Analytics/Week 11 - Valuation Sensitivity, Scenarios, and Intangible Assets.md>)
> *(Currency key: **₹** = Indian Rupees; 1 lakh = 100,000; 1 crore = 100 lakh = 10 million.)*

# The Big Picture: Replacing One Fragile Guess With Honest Odds

Week 10's linked three-statement model gave us an audited **DCF** (Discounted Cash Flow) value for **NovaTech Ltd** of **₹191 per share** (versus **₹160** live on India's **NSE** — National Stock Exchange, and ₹163–₹224 across Weeks 8–9).

Here is the catch: a corporate DCF juggles **more than 20 uncertain future guesses**—what analysts call a huge **"surface area of being wrong"** (sales growth, prices, **$COGS\%$** [direct production cost % of sales], **$SG\&A$** [marketing/office overhead], factory spending, working-capital days, taxes, discount rates, and perpetual growth). Handing a boss one single number ("₹191!") hides all that risk.

Week 11 upgrades our toolkit in four steps: find **which single guesses move value most** (`11.1`) $\to$ bundle **correlated business stories** into a multi-method **Football Field** (`11.2`) $\to$ run **10,000 random trials** for exact probabilities (`11.3`) $\to$ price NovaTech's **hidden brand value** without double-counting (`11.4`), then build it all in Excel (`11.5`).

---

# 11.1 Sensitivity Analysis: Tornado Charts & Two-Way Grids

## Why Two Numbers Control Almost Everything

Because forecasts only project 5 years explicitly, everything from Year 6 to infinity gets packed into one **Terminal Value ($TV$)** using the **Gordon Growth** perpetuity formula—typically **$60\%$ to $80\%$ of total Enterprise Value ($EV$)** (**$75\%$** for NovaTech!).

$$
V = \frac{CF_1}{\text{WACC} - g}
$$

- **Numerator ($CF_1$) is Linear ($1:1$):** Raising next year's cash flow by $+1\%$ (₹100 cr $\to$ ₹101 cr at $WACC = 12.7\%, g = 5.0\%$) raises value by **exactly $+1\%$** (₹1,299 cr $\to$ ₹1,312 cr, $+₹13\text{ cr}$).
- **Denominator ($WACC - g$) is Explosive & Asymmetric (Convex):** Raising perpetual growth $g$ by just $+1\text{ pp}$ ($5.0\% \to 6.0\%$) shrinks the denominator ($7.7\% \to 6.7\%$) and jumps value by **$+15\%$** (₹1,299 cr $\to$ **₹1,493 cr**, $+₹194\text{ cr}$)! Worse, shifting $WACC$ down by $1\text{ pp}$ adds **$+₹194\text{ cr}$**, while shifting it up by $1\text{ pp}$ only subtracts **$-₹149\text{ cr}$**. *(In a review-session DCF at $WACC = 16.04\%$, pushing $g$ from $5\% \to 7\% \to 15\%$ exploded company value from ₹15L $\to$ ₹16.36L $\to$ **₹72L**!)*

## One-Way Sensitivity & the Tornado Chart

Start from the **Base Case** (₹191) and wiggle **one input at a time** (*ceteris paribus* — all else equal) between plausible low and high bounds. Measure its **Total Swing** $= V_{\text{max}} - V_{\text{min}}$ *(note: for inverse drivers like $WACC$ and $COGS\%$, a lower input produces a higher value!)*, then sort horizontal bars widest-on-top to build a **Tornado Chart**:

| Rank | Input Wiggled | NovaTech Value Range | Total Swing |
| :---: | :--- | :---: | :---: |
| **1 (Top)** | **$WACC$** ($11.7\%$ to $13.7\%$) | ₹164 to ₹226 | **₹62/share** *(+₹35 up vs. −₹27 down!)* |
| **2** | **Long-Run Growth ($g$)** | ₹170 to ₹217 | **₹47/share** |
| **3** | **Fixed Asset Turnover** | — | **₹43/share** |
| **4** | **$COGS\%$ (Gross Margin)** | — | **₹39/share** |
| **5** | **Unit Volume Growth** | ₹183 to ₹197 | **₹14/share** |
| **6–8** | Price growth, inventory days, minor WC | — | **$< ₹10$ each** |

- **Big Surprise — Why Is Unit Volume Growth Only ₹14?!** Because inside a linked 3-statement model, selling more units forces NovaTech to spend more cash on **new factory $CapEx$** and **extra working capital** (inventory + customer bills), eating up most of the extra profit!
- **Smart Action:** Focus your **due diligence** (deep pre-investment research) on the **top 4 drivers** ($WACC, g$, Fixed Asset Turnover, $COGS\%$)—don't waste days polishing levers worth $<₹10$.

## Two-Way Sensitivity Grid ($WACC \times g$)

Because macro shifts often move interest rates ($WACC$) and economic growth ($g$) together, a **$5 \times 5$ Two-Way Grid** tests 25 pairs of $(WACC, g)$ simultaneously while keeping base cash flows fixed:
- **Center Base Case ($12.7\%, 5.0\%$):** **₹191/share** ($EV = ₹11,129\text{ cr} - ₹1,600\text{ cr Net Debt} = ₹9,529\text{ cr} / 50\text{ cr shares}$).
- **Worst Corner ($13.7\%, 4.0\%$):** **₹148/share** | **Best Corner ($11.7\%, 6.0\%$):** **₹263/share** | **Inner $3 \times 3$ Block ($WACC\ 12.2\%\text{–}13.2\%, g\ 4.5\%\text{–}5.5\%$):** **₹167–₹222**.
- **Decision Colour Zones vs. ₹160 Market Price:** **Green** ($>₹190$) fills the top-right & base; **Yellow** (₹160–₹190) fills the diagonal; **Red ($<₹160$)** hits **only 3 of 25 cells** (₹148, ₹155, ₹159 — requiring *both* $WACC \ge 13.2\%$ AND $g \le 4.5\%$!). That shows a solid **margin of safety** (buying cushion below intrinsic value—distinct from an income-statement **profit margin**!).

> [!warning] A Grid Shows Possibilities, NOT Probabilities! (& 4 Errors to Avoid)
> Each grid cell only answers *"if $WACC$ and $g$ hit these numbers, what is value?"*—it does **not** tell you how likely any cell is! Avoid 4 classic sensitivity errors: **(1)** poorly calibrated ranges, **(2)** ignoring linked operational movements, **(3)** breaking $g < WACC$, and **(4)** showing raw numbers with no market-price anchor. *(Used across M&A due diligence, equity research, and capital budgeting via the 4-step workflow: validate base $\to$ set bounds $\to$ tornado rank $\to$ two-way grid anchored to market price.)*

---

# 11.2 Coherent Scenarios, Football Field & Private Comps

Real-world business shocks hit several lines **at the same time**! A price war slashes selling prices and margins on the **Income Statement**, leaves unsold stock sitting longer on the **Balance Sheet** (higher inventory days), and drains cash on the **Cash Flow Statement**.

| Tool | What Moves? | Underlying Story? | Question Answered |
| :--- | :--- | :--- | :--- |
| **Sensitivity (`11.1`)** | 1 or 2 dials *ceteris paribus* | None (math test) | *"Which single dial moves value most?"* |
| **Scenarios (`11.2`)** | Several linked operational dials | Yes (Bear/Base/Bull) | *"What is it worth under plausible futures?"* |
| **Monte Carlo (`11.3`)** | Random draws from distributions | Statistical odds | *"What is the exact % chance it's worth > ₹160?"* |

## Building the Scenario Triad (Narrative Coherence Rule)

Every **scenario** must obey **narrative coherence** (every changed number must logically match the story—no cutting prices while mysteriously boosting margins!). Separate **Dynamic Drivers** (volume, price, $COGS\%$, inventory days) from **Structural Constants** (lock $WACC = 12.7\%$, $g = 5.0\%$, fixed overhead, AR days, tax $25\%$ across all scenarios so you don't mix operating risk with macro rate changes!):

| Scenario & Story | Volume Path | Price / $COGS\%$ / Inv Days | FY30 Sales | Intrinsic Value |
| :--- | :---: | :---: | :---: | :---: |
| **Bear** (*Price War*) | $6\% \to 3\%$ | $1.0\%$ / $66\%$ / 70 days | ₹10,325 cr | **₹138/share** |
| **Base** (*Steady Execution*) | $9\% \to 3\%$ | $2.0\%$ / $65\%$ / 63 days | ₹12,032 cr | **₹191/share** |
| **Bull** (*Strong New Range*) | $11\% \to 4\%$ | $2.5\%$ / $64\%$ / 55 days | ₹13,158 cr | **₹228/share** |

- **Decoding the Market at ₹160:** ₹160 sits ₹31 below Base (₹191) and only ₹22 above Bear (₹138)—meaning the stock market is already pricing in tough price-war headwinds!
- **Avoid 3 Scenario Traps:** (1) Changing only one variable (that's sensitivity, not a scenario!), (2) contradicting your own story, (3) absurd extremes (bankruptcy or infinite hyper-growth). *(Note: Sensitivity and scenarios have no strict order; **equity research analysts** use strictly public filings [using secret info = illegal **insider trading**], whereas **investment bankers** advising on private M&A get confidential CFO data for deeper scenarios.)*

## Synthesizing Everything: NovaTech's Football Field Chart

A **Football Field Chart** lines up every valuation method's horizontal range on one price axis next to the ₹160 market price line:
- **DCF Scenarios (Bear–Bull):** ₹138–₹228 (widest: ₹90 spread)
- **Two-Way Sensitivity (Inner $3\times 3$):** ₹167–₹222
- **Monte Carlo ($P_{10}$–$P_{90}$):** ₹165–₹217
- **Peer Multiples (Week 9):** ₹163–₹207
- **Two-Stage DDM (Week 9):** ₹169 (narrow anchor)

Where most bars overlap defines the **Overlap Zone (₹167–₹207)** and **Client Summary Range (₹165–₹200)**. Because ₹160 sits **below 4 of the 5 bars** and below the entire overlap zone, NovaTech looks genuinely undervalued unless hidden operational trouble is worse than expected.

## Private Company Relative Valuation Case (**XYZ FMCG**)

What if a company is **private** (no stock-market quote)? Use listed peer **medians** (outlier-resistant!) to build a negotiation range! Across 8 listed Indian **FMCG** (Fast-Moving Consumer Goods) peers (HUL, ITC, Emami, Bajaj Consumer, Marico, Tata Consumer, Nestlé, Godrej Consumer), applying median multiples to private **XYZ FMCG** (Sales ₹1,000 cr, EBITDA ₹250 cr, PAT ₹120 cr, Book Equity ₹750 cr, Debt ₹500 cr, zero excess cash):
- **$P/\text{Revenue}$ ($5.473\times$):** ₹5,473 cr Equity
- **$EV/EBITDA$ ($24.648\times$):** ₹6,162 cr **EV** $\to$ **subtract ₹500 cr Debt** = **₹5,662 cr Equity** *(Crucial bridge: $EV/EBITDA$ gives Enterprise Value, NOT Equity Value!)*
- **$P/E$ ($40.1\times$):** **₹4,812 cr** Equity | **$P/B$ ($6.912\times$):** ₹5,184 cr Equity

Result: **Negotiation Range = ₹4,812 cr to ₹5,662 cr** (the **sell-side advisor** representing XYZ FMCG's owners opens near ₹5,662 cr with ₹4,812 cr as the walk-away floor).

---

# 11.3 Monte Carlo Simulation & the 5-Point Reliability Audit

Discrete Bear/Base/Bull scenarios still can't answer: *"What is the % probability NovaTech is worth more than ₹160?"* **Monte Carlo simulation** solves this by running **10,000 random trials** (iterations), drawing random values from specified **input distributions** each time, calculating share value, and counting outcomes:

$$
\hat{P}(\text{Event}) = \frac{\text{Trials satisfying Event}}{N}
$$

**NovaTech 10,000-Trial Setup & Results:** Rather than randomizing minor cells, we vary the two main operating drivers using Normal distributions—**Unit Volume Growth** ($\sigma = 2\text{ pp}$ around 9% initial) and **$COGS\%$** ($\sigma = 1\text{ pp}$ around 65%)—while holding $WACC$ (12.7%) and $g$ (5.0%) fixed:
- **Center & Shape:** Mean **₹190.3** $\approx$ Median ($P_{50}$) **₹189.8** $\approx$ Base ₹191 (symmetric bell curve; SD = ₹20.5; most common band **₹180–₹200** with 3,764 trials = $37.6\%$).
- **80% Empirical Range ($P_{10}$ to $P_{90}$):** **₹165 to ₹217** (exact: ₹164.6–₹217.1).
- **Odds vs. ₹160 Market Price:** Only 643 trials ($49 + 594$) fell at or below ₹160 $\implies$ **$\hat{P}(V \le 160) = 6.4\%$** downside risk, and **$\hat{P}(V > 160) = 93.6\%$ (~94%)**!
- **Reality Check on Week 8's ₹224:** ₹224 sits at the **$95\text{th}$ percentile ($P_{95} = ₹224.7$)**—only a **$5.4\%$** chance of coming true!

> [!warning] Three Monte Carlo Traps (& 5-Point Reliability Audit)
> 1. **Conditionality Trap:** "94% chance" really means *"94% chance **IF** our guessed distributions are right"*—not an unconditional guarantee!
> 2. **Fixed $WACC$/$g$ Blind Spot:** Freezing the top 2 tornado drivers artificially shrinks the spread and inflates upside odds! *(If you simulate $WACC$ & $g$, enforce $g < WACC$ on every trial!)*
> 3. **More Trials $\neq$ Right Assumptions:** Raising $N$ reduces random sampling jitter at $O(1/\sqrt{N})$ but never fixes wrong input averages or spreads!
>
> **5-Point Reliability Audit:** (1) Include key tornado drivers + guardrails ($g < WACC$), (2) calibrate distributions to history, (3) correlate co-moving drivers (don't assume independence!), (4) check percentile stability across seeds, (5) confirm median aligns with base case (₹189.8 vs. ₹191).

---

# 11.4 Intangible Assets & Brand Valuation (Relief from Royalty)

NovaTech's **Market Cap** is **₹8,000 cr** ($50\text{ cr} \times ₹160$), but its Balance Sheet **Book Equity** is only **₹3,200 cr** ($P/B = 2.5\times$)—an invisible **₹4,800 cr** gap!

**Why Aren't Brands on the Balance Sheet?** Under **IFRS** (International Financial Reporting Standards):
- **Acquired brands** (bought in M&A) are **capitalised** (put on the Balance Sheet at purchase price).
- **Internally built brands** (and most internal R&D) are **expensed** right away on the Income Statement because auditors can't cleanly separate long-term brand building from short-term sales promos.
- *Quick Term Check:* **Accounting Goodwill** only appears after buying another company above its fair asset value (never from internal reputation). **Intangible amortisation** writes down finite-lived acquired patents/software (indefinite brands & goodwill are checked yearly for impairment instead)—distinct from physical **depreciation** and **loan amortisation** (repaying debt principal).
- A **brand** creates cash via **(1) Pricing Power** (higher prices than generics) and **(2) Volume Lift** (easier sales, loyal repeat buyers). *Warning: Never claim the entire ₹4,800 cr Market-to-Book gap is brand value—it also includes tech, distribution, customer relationships, and talent!*

| Approach | Core Question | Strength | Weakness |
| :--- | :--- | :--- | :--- |
| **Cost Approach** | What would rebuilding the brand from scratch cost? | Objective ad-spend trail (good sanity check) | **Money spent $\neq$ value created!** |
| **Market Approach** | What did buyers pay for similar standalone brands? | Real deal prices | Standalone brand sales are rare & private |
| **Income Approach** | What is the PV of future cash created by the brand? | Grounded in true cash power | Hard to isolate brand cash from factory cash |

## The Relief from Royalty (RfR) Method

**Relief from Royalty (RfR)** cleverly blends Income + Market approaches using an **"owning vs. renting"** thought experiment: *If NovaTech didn't own its brand name, what annual **royalty** (licensing fee, $r_{\text{royalty}}$ % of branded sales) would it have to pay a third party?* Owning the brand saves that fee—**BUT** since paying a royalty would have been tax-deductible, owning the brand forfeits that tax saving (**tax shield**). So net annual savings are **after-tax** (multiply by $1 - \tau$!):

$$
R^{\text{after-tax}}_t = \text{Branded Revenue}_t \times r_{\text{royalty}} \times (1 - \tau), \qquad TV_T = \frac{R^{\text{after-tax}}_T (1 + g)}{\text{WACC} - g}, \qquad V_{\text{brand}} = \sum_{t=1}^{T} \frac{R^{\text{after-tax}}_t}{(1 + \text{WACC})^t} + \frac{TV_T}{(1 + \text{WACC})^T}
$$

- **Choosing a Fair Royalty Rate:** Global giants charge **$3\%$–$5\%$** in India (**Nestlé India** pays $\sim 4.5\%$; **HUL** pays $\sim 3.5\%$). Because NovaTech is younger and regional, **$r_{\text{royalty}} = \mathbf{3.0\%}$** is realistic (discounted at firm $WACC = 12.7\%$, $g = 5.0\%$, $\tau = 25\%$).
- **NovaTech Brand Value:** Explicit 5-year PV (FY26–FY30) = **₹828 cr** + Discounted Terminal Value = **₹2,031 cr** $\implies$ **Total Brand Value = ₹2,858 cr** (**₹57/share**, or **~26% of ₹11,129 cr Enterprise Value**!).
- **Linear Royalty Sensitivity:** At $2\%$ royalty $\to$ **₹1,906 cr** (₹38/share); at $4\%$ $\to$ **₹3,811 cr** (₹76/share).

> [!warning] The Cardinal Rule of Brand Valuation (& 4 Fatal RfR Mistakes)
> **NEVER add Brand Value on top of Enterprise Value!** NovaTech's ₹11,129 cr Enterprise DCF *already* includes branded sales and prices—brand value (₹2,858 cr, 26%) is a **slice inside EV**, not an extra add-on!
>
> **4 RfR Pitfalls:** (1) Double-counting on top of EV, (2) using a global-giant rate (4.5%) for a regional brand, (3) applying royalties to unbranded / **white-label** sales (generic items made for other retailers), (4) forgetting the **$(1 - \tau)$ tax adjustment**.

---

# 11.5 Week 11 Excel Lab (`AFA1_Week11_Lab_Data.xlsx`)

Three tabs: **`ReadMe`** (colour legend: Yellow = student formulas, Blue = worked templates, Grey = fixed inputs, **Orange `Model!B4`** = live royalty rate switch at `3%`), **`NovaTech Data`** (Bear/Base/Bull $FCFF$, Monte Carlo bands, Week 9 benchmarks), and **`Model`**:
- **Part A (Two-Way Grid):** One copyable mixed-reference formula (`$B8` pins $WACC$ column, `C$7` pins $g$ row) using `NPV($B8, FCFF_range)` + discounted $TV_5$ minus Net Debt divided by Shares, plus `COUNTIF(range, "<160")` (`3` of `25`). *(Full 3-statement alternative: Excel **Data $\to$ What-If Analysis $\to$ Data Table**.)*
- **Part B (Scenarios & Football Field):** Apply DCF to Bear/Base/Bull with locked $WACC$ & $g$ *(or wire a live **Data Validation** dropdown `Worst/Base/Best` with nested `IF`s)*, then assemble the 5-method Football Field (`MIN`/`MAX` on inner $3\times 3$).
- **Part C (Relief from Royalty):** Branded revenue $\times$ `$B$4` $\times (1 - \tau)$, discount to PV + $TV$, divide by Base EV (~26%). Toggle `B4` to `2%` (₹1,906 cr) and `4%` (₹3,811 cr), then reset to `3%` (₹2,858 cr).

*(Bridge to Week 12: Next we automate this entire valuation & risk pipeline into a multi-company engine, executive dashboard, and formal Buy/Hold/Sell rules!)*

---

# Quick Exam Cheat Sheet

## Plain-English Word List

| Term | Simple Meaning |
| :--- | :--- |
| **Surface Area of Being Wrong** | The 20+ uncertain future guesses inside a DCF model that make a single point estimate fragile. |
| **Denominator Convexity** | Because $TV = CF/(WACC - g)$, tiny changes in $WACC$ or $g$ cause huge, asymmetric value swings. |
| **Tornado Chart / Total Swing** | Horizontal bar chart sorting one-at-a-time input swings ($V_{\text{max}} - V_{\text{min}}$) widest-on-top to guide due diligence. |
| **Two-Way Sensitivity Grid** | Matrix showing value across pairs of $(WACC, g)$—maps **possibilities**, NOT probabilities! |
| **Narrative Coherence** | Rule that every changed input in a scenario (prices, margins, inventory) must fit one logical business story. |
| **Football Field / Overlap Zone** | Parallel horizontal bars comparing all valuation methods vs. market price; overlap = consensus range (₹167–₹207). |
| **Monte Carlo Simulation** | Running 10,000 random input trials to measure exact odds like $\hat{P}(V > 160) = 93.6\%$. |
| **Conditionality Trap** | Forgetting that Monte Carlo probabilities depend 100% on your assumed input distributions and fixed $WACC/g$. |
| **Capitalised vs. Expensed** | Recording an acquired brand as a Balance Sheet asset vs. writing off internal ad spend immediately on the IS (IFRS). |
| **Relief from Royalty (RfR)** | Valuing a brand by the **after-tax** licensing fees ($1-\tau$) you save by owning it instead of renting it. |
| **Cardinal Brand Rule** | Brand value is a **slice inside Enterprise Value** (~26% for NovaTech)—**NEVER add it on top of EV!** |

## How to Answer Typical Subjective Exam Questions

1. **"Why do $WACC$ and $g$ dominate NovaTech's Tornado Chart, while unit volume growth moves share value by only ₹14?"** — Because Terminal Value is 75% of EV and $1/(WACC - g)$ is nonlinear/convex (raising $g$ by $+1\text{ pp}$ adds $+15\%$ vs. $+1\%$ for $CF_1$!). Thus $WACC$ (₹62 swing) and $g$ (₹47) rank #1–#2. Meanwhile, in a linked 3-statement model, faster volume forces proportional **$CapEx$ and working-capital outflows** that absorb most extra profit, leaving $FCFF$ only slightly higher!
2. **"Compare One-Way Sensitivity, Two-Way Grids, Scenarios, and Monte Carlo Simulation."** — Sensitivity moves 1–2 dials *ceteris paribus* (shows driver leverage & possibilities, no odds). Scenarios bundle **correlated operational drivers** around coherent Bear/Base/Bull stories (NovaTech: ₹138–₹228, locking $WACC$/$g$). Monte Carlo samples thousands of random trials to give continuous distributions and **empirical probabilities** ($\hat{P}(V > 160) = 93.6\%$, 80% range ₹165–₹217).
3. **"Why is NovaTech's 94% Monte Carlo probability not a guarantee? List the 5-Point Reliability Audit."** — State the **3 traps**: (1) Conditionality (only as good as input assumptions), (2) holding top-2 drivers $WACC$ & $g$ fixed artificially shrinks dispersion, (3) more trials reduce jitter ($O(1/\sqrt{N})$) without fixing biased inputs. Audit: (1) include key drivers + $g < WACC$, (2) validate distributions vs. history, (3) correlate inputs, (4) check seed stability, (5) match median to base case (₹189.8 vs. ₹191).
4. **"Why doesn't NovaTech's brand appear on its Balance Sheet, and how does Relief from Royalty value it?"** — Under IFRS, acquired M&A brands are capitalised, but internally built brands are expensed immediately (hard to separate from short-term ads). RfR prices the brand via after-tax royalty fees avoided: $\text{Branded Sales} \times r_{\text{royalty}} \times (1 - \tau)$ discounted at $WACC$ plus $TV$. At $3\%$ (conservative vs. Nestlé 4.5% / HUL 3.5%), NovaTech's brand = **₹2,858 cr** (₹57/share, 26% of EV; ₹1,906–₹3,811 cr across 2%–4%).
5. **"Explain the Cardinal Rule of Brand Valuation and the 4 classic RfR mistakes."** — **Never add brand value on top of Enterprise Value**—EV already captures branded prices and volumes, so adding ₹2,858 cr onto ₹11,129 cr double-counts! Avoid: (1) double-counting, (2) over-benchmarking royalty rates, (3) applying royalties to unbranded/white-label sales, and (4) omitting the $(1 - \tau)$ tax shield adjustment.
