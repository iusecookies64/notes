# 10.1 Architecture of an Integrated Financial Model

Think back to a puzzle that can quietly break even the most sophisticated valuation: suppose a discounted cash flow (DCF) model values a company—say, NovaTech Ltd—at $\text{Rs. } 224$ per share while the stock market prices it at just $\text{Rs. } 160$ per share. That looks like a mouth-watering $40\%$ bargain! Yet before celebrating, a sharp analyst asks a tougher question: *where did that bullish projection actually come from?*

In Week 8, NovaTech's initial valuation was built on simple, top-down percentages of revenue. Because each forecast line lived in isolation, those seemingly harmless percentages quietly forced NovaTech's Return on Invested Capital ($ROIC$) to surge from $20\%$ to nearly $25\%$ ($24.9\%$)—an extraordinary level of capital efficiency the company had never achieved in its entire history. Every valuation is only as good as the operational forecast behind it. In this week's module, we replace arbitrary top-down percentages with an **integrated, driver-based financial model** that links all three financial statements into a single, self-checking engine.

## The Silent Failure of Unlinked Spreadsheets

Why do standalone spreadsheets fail so quietly? Imagine building revenue growth on one tab, operating expenses on another, and capital expenditures ($CapEx$) on a third, with no mathematical bridges connecting them. If management raises projected sales volume, revenue rises automatically—but nothing tells the balance sheet to add the factories, machines, inventory, and receivables needed to actually produce and sell those extra units.

> [!warning] Silent Failure in Unlinked Models
> When revenue, operating expenses, and $CapEx$ sit in separate silos without linked statements, revenue and operating profit can grow rapidly while fixed asset investment remains artificially flat. This produces an **unearned $ROIC$ surge**—inflating projected free cash flows and valuations without any automated check flagging that the forecast is physically or economically impossible.

Let us see exactly how an unlinked model creates this illusion—and how integrating the statements exposes and corrects it immediately.

> [!example] Example: Exposing Silent ROIC Drift in NovaTech's 10-Year Projection
> Consider an illustrative 10-year projection for NovaTech from FY2021 to FY2030 with the following baseline assumptions:
> - **FY2021 Baseline:** Revenue $= \$1{,}000\text{ million}$, Net Operating Profit After Tax ($\text{NOPAT}$) $= \$200\text{ million}$ (constant $20\%$ NOPAT margin), $CapEx = \$55\text{ million}$ ($5.5\%$ of revenue, matching initial maintenance needs), and Invested Capital $= \$1{,}000\text{ million}$ (yielding a baseline $ROIC$ of $20.0\%$).
> - **Forecast Assumptions (2021–2030):** Annual revenue growth accelerates from $8\%$ up to $11\%$ terminal growth, operating margins stay constant, and $CapEx$ is held flat at $5.5\%$ of revenue.
> - **FY2030 Unlinked Outcome:** Revenue reaches $\$2{,}158\text{ million}$, $\text{NOPAT}$ expands to $\$432\text{ million}$, and cumulative capital investment raises Invested Capital to only $\$1{,}735\text{ million}$.
>
> 1. Calculate NovaTech's implied FY2030 $ROIC$ under the flat $5.5\%$ $CapEx$ assumption and explain why this signals a modelling failure.
> 2. Explain how an integrated model exposes and resolves this distortion when the $CapEx$ input is adjusted to $7.5\%$ of revenue.

**Solution:**
Let us first compute the implied FY2030 Return on Invested Capital ($ROIC$) by dividing FY2030 $\text{NOPAT}$ by FY2030 Invested Capital:

$$
\begin{aligned}
\text{ROIC}_{2021} &= \frac{\text{NOPAT}_{2021}}{\text{Invested Capital}_{2021}} = \frac{\$200\text{ million}}{\$1{,}000\text{ million}} = 20.0\% \\
\text{ROIC}_{2030} &= \frac{\text{NOPAT}_{2030}}{\text{Invested Capital}_{2030}} = \frac{\$432\text{ million}}{\$1{,}735\text{ million}} \approx 24.9\%
\end{aligned}
$$

Notice what just happened! Between FY2021 and FY2030, $\text{NOPAT}$ grew in lockstep with accelerating revenue, more than doubling from $\$200\text{ million}$ to $\$432\text{ million}$. Meanwhile, because $CapEx$ was left flat at $5.5\%$ of revenue with no link to capacity expansion, Invested Capital lagged far behind sales volume, growing by only $73.5\%$. The math quietly pushed $ROIC$ up by nearly $5\text{ percentage points}$ to $24.9\%$. In a set of unlinked spreadsheets, no alarm sounds—leaving decision-makers with false confidence in an inflated forecast.

In an integrated financial model, an alert rule immediately highlights this return expansion and forces a critical audit question: *did operational efficiency genuinely improve, or did a flat $CapEx$ assumption undercount required capacity investments?* Once we recognize the capacity shortfall, we simply update the single $CapEx$ assumption cell on the Inputs sheet from $5.5\%$ to $7.5\%$ of revenue. Instantly, the linked framework recalculates fixed asset schedules, the balance sheet, cash flows, and valuation outputs—allowing Invested Capital to rise in line with revenue scale and stabilizing $ROIC$ at a realistic $20.5\%$. $\blacksquare$

## Core Structural Building Blocks (Inputs, Calculations, Outputs)

How do professionals engineer spreadsheets so that changing a single assumption cascades cleanly across every statement without breaking? They enforce strict architectural separation into **three structural building blocks**.

> [!abstract] Definition: The Three-Block Integrated Model Architecture
> An auditable integrated financial model is organized into three strictly separated structural blocks:
> 1. **Inputs Block:** A dedicated central area housing every hard-coded historical actual and forecast assumption (such as revenue growth rates, tax rates, and working capital days). Under the **Single Source of Truth (SSOT)** principle, every assumption lives in exactly one cell.
> 2. **Calculations Workspace:** All supporting schedules, operational revenue/cost models, and the three financial statements. Its governing law is **formulas only**—every cell computes values strictly via cell references pointing back to the Inputs block or earlier calculation steps, never containing typed hard-coded numbers.
> 3. **Outputs Section:** Executive dashboards synthesizing key results (such as Free Cash Flow, $NPV$, $ROIC$, and intrinsic value per share) alongside **automated validation checks** (such as the balance sheet check row verifying $\text{Assets} - (\text{Liabilities} + \text{Equity}) = 0$).

When these three blocks are mathematically wired together, they create an **automated dynamic loop**. Suppose an analyst changes one input—raising revenue growth from $8\%$ to $9\%$ on the Inputs sheet. That single edit propagates in real time through the revenue schedule, working capital requirements, tax liabilities, all three financial statements, and the final valuation dashboard, while the check row continuously confirms that the balance sheet stays in equilibrium.

## The Five Structural Layout Rules

Even with a three-block design, messy spreadsheet habits can still introduce silent bugs. Before building or publishing any corporate model, analysts enforce five non-negotiable structural layout rules:

1. **Single Source of Truth (One Cell per Input):** Every assumption lives in exactly one cell on the Inputs block. Every downstream formula references that single address so updating an assumption never requires hunting across tabs.
2. **Zero Hard-Coding Inside Formulas:** Never bury typed numbers inside calculation formulas. Writing `=Revenue * 0.055` conceals the $CapEx$ assumption inside the logic; instead, write `=Revenue * Inputs!CapEx_Pct` so the logic remains transparent, reusable, and auditable.
3. **Standardized Visual Colour-Coding:** Formatting immediately communicates cell type so analysts never accidentally overwrite protected logic:
   - **Blue text (or blue fill):** Hard-coded inputs and assumptions.
   - **Black text:** Same-sheet calculation formulas.
   - **Dark teal or navy text:** Cross-sheet links pulling data from other tabs.
4. **Uniform Temporal Alignment:** Column timelines must match identically across every sheet in the workbook. If Column C represents FY2021 on the Inputs tab, Column C must represent FY2021 on the revenue schedule, supporting schedules, and financial statements. Uniform columns prevent subtle offset errors and allow formulas to be copied horizontally across forecast years seamlessly.
5. **Automated Check Rows:** Place verification rows at the bottom of critical schedules and financial statements—most importantly, a balance sheet check computing $\text{Total Assets} - (\text{Total Liabilities} + \text{Equity})$. Any broken link or unmapped flow immediately triggers a non-zero flag, acting as an early-warning radar before numbers reach executives.

## The Five-Sheet Integrated Model Blueprint and Tool Independence

To see these rules in action, consider the complete **five-sheet blueprint** for NovaTech's integrated model, where data flows sequentially from left to right:

| Sheet | Name | Primary Role & Data Flow |
| :--- | :--- | :--- |
| **Sheet 1** | **Inputs** | Stores baseline historical actuals and all forecast operational/financial drivers (SSOT). |
| **Sheet 2** | **Revenue & Costs** | Pulls volume, pricing, and cost drivers from Sheet 1 to project gross revenue, variable costs, and fixed overhead. |
| **Sheet 3** | **Supporting Schedules** | Computes intermediate schedules—Fixed Assets ($CapEx$, depreciation, net PP&E) and Working Capital (receivables, inventory, payables)—keeping primary statements clean and uncluttered. |
| **Sheet 4** | **Linked Financial Statements** | Houses the Income Statement, Balance Sheet, and Cash Flow Statement in a closed dynamic loop (Net Income $\to$ Retained Earnings; BS changes $\to$ CFS; Closing Cash $\to$ BS). |
| **Sheet 5** | **Valuation Engine & Audit Summary** | Extracts unlevered Free Cash Flow ($FCFF$) to run DCF valuation (intrinsic value per share) and aggregates master check rows from all preceding sheets into one executive integrity dashboard. |

Comparing legacy standalone spreadsheets against this disciplined architecture clarifies why integration transforms forecasting from guesswork into financial engineering:

| Dimension | Legacy Unlinked Spreadsheets | Disciplined Integrated Architecture |
| :--- | :--- | :--- |
| **Statement Linkages** | IS, BS, and CFS built in isolated silos | Explicit mathematical closed loop across all three statements |
| **Assumptions** | Hard-coded or duplicated across sheets | Single Source of Truth (each input lives once) |
| **Error Detection** | Bad assumptions (e.g., $ROIC$ drift) pass silently | Automated check rows continuously audit internal logic |
| **Scenario Testing** | Slow, manual, error-prone | Instantaneous propagation across the entire horizon |

> [!note] Tool Independence: Excel vs. Python
> The principles of integrated financial modelling are completely **tool-independent**. Whether you build in Excel or Python, the exact same three-block architecture applies:
> - **Inputs:** Blue input cells in Excel $\leftrightarrow$ centralized data dictionaries in Python.
> - **Calculations:** Cell-referencing formulas in Excel $\leftrightarrow$ structured functions and loops in Python.
> - **Outputs & Audit Checks:** Balance check rows in Excel $\leftrightarrow$ automated `assert` statements in Python.

---

# 10.2 Driver-Based Revenue and Cost Forecasting

Now that our model architecture is in place, we face the heart of operational forecasting: *how should we project revenue and operating costs?* The easiest shortcut is to type a single headline growth rate—say, "$11\%$ revenue growth"—and scale everything by that percentage. Yet as we are about to see, aggregate percentages hide commercial reality and cripple operational planning.

## Why Drivers Beat Aggregate Percentages

Suppose two financial analysts present next year's revenue forecast to a company's executive board. Both arrive at the exact same headline number: total revenue will grow by $11\%$. **Analyst A** simply plugs in $11\%$ aggregate revenue growth. **Analyst B** refuses to rely on an aggregate guess and decomposes revenue into two underlying operational levers: **$9\%$ physical unit volume growth** and **$2\%$ average selling price (ASP) growth**.

Why is Analyst B's forecast dramatically superior? It comes down to two decisive advantages:

1. **Operational Auditability Against Real-World Constraints:** An aggregate $11\%$ figure cannot be verified against market reality. By contrast, splitting revenue into volume and price lets leadership interrogate three concrete constraints:
   - *Market demand growth:* Is the overall industry growing fast enough to support $9\%$ more units sold?
   - *Manufacturing capacity limits:* Do our factories have the physical throughput to produce $9\%$ additional volume without new $CapEx$?
   - *Customer price elasticity:* Will customers accept a $2\%$ price hike without switching to competitors?
2. **Accurate Cost and Supply-Chain Planning:** Production costs do not scale with top-line revenue percentages—they scale with **physical volume**. Knowing that unit volume rises by $9\%$ lets supply-chain and finance teams accurately plan raw material procurement, factory labour shifts, and warehouse space.

## Revenue Decomposition and Indian Unit Scaling

At its core, top-line revenue is simply physical quantity sold multiplied by the average selling price per unit. In Indian corporate finance—where unit volumes are often reported in **lakhs** ($10^5$), unit prices in **rupees ($\text{Rs.}$)**, and financial statements in **$\text{Rs. crore}$** ($10^7$)—we apply a clean scaling factor of $100$.

> [!abstract] Definition: Driver-Based Revenue and Indian Scaling Convention
> When physical unit volume is measured in **lakhs** and average selling price ($\text{ASP}$) in **rupees ($\text{Rs.}$)**, total revenue in **$\text{Rs. crore}$** is given by:
> $$
> \text{Revenue (Rs. crore)} = \frac{\text{Unit Volume (lakhs)} \times \text{Average Selling Price (Rs.)}}{100}
> $$
> *Intuition for dividing by $100$:* Selling $1\text{ lakh}$ units at $\text{Rs. } 1$ each generates $\text{Rs. } 1\text{ lakh} = \text{Rs. } 0.01\text{ crore}$, because $1\text{ crore} = 100\text{ lakhs}$. Dividing the product by $100$ therefore converts directly into $\text{Rs. crore}$.

For instance, take NovaTech's FY2025 baseline anchor: selling $40\text{ lakh}$ units at an average price of $\text{Rs. } 20{,}000$ per unit gives:

$$
\text{Revenue}_{2025} = \frac{40 \times 20{,}000}{100} = \text{Rs. } 8{,}000\text{ crore}
$$

When both unit volume and price grow simultaneously—at rates $g_{\text{vol}}$ and $g_{\text{price}}$, respectively—how does total revenue grow? Expanding the product yields a handy exact identity alongside a rapid mental shortcut:

> [!theorem] Multiplicative Revenue Growth Identity and Additive Approximation
> If unit volume grows by $g_{\text{vol}}$ and average selling price grows by $g_{\text{price}}$, exact revenue growth $g_{\text{rev}}$ satisfies:
> $$
> \begin{aligned}
> 1 + g_{\text{rev}} &= (1 + g_{\text{vol}})(1 + g_{\text{price}}) \\
> g_{\text{rev}} &= g_{\text{vol}} + g_{\text{price}} + g_{\text{vol}} g_{\text{price}} \approx g_{\text{vol}} + g_{\text{price}}
> \end{aligned}
> $$
> The tiny cross-multiplication term $g_{\text{vol}} g_{\text{price}}$ accounts for the price increase applied to the newly added units, while the simple sum $g_{\text{vol}} + g_{\text{price}}$ provides a fast operational sanity check.

Let us apply this driver-based framework to a real-world Indian automotive manufacturer.

> [!example] Example: Driver-Based Revenue and Material Cost Forecast for Maruti Suzuki
> In the current base year, Maruti Suzuki sells $20\text{ lakh}$ cars at an average selling price of $\text{Rs. } 7\text{ lakh}$ ($\text{Rs. } 7{,}00{,}000$) per car. For the upcoming forecast year, management projects:
> - Unit volume growth: $+5\%$
> - Average selling price growth: $+3\%$
> - Material costs anchored historically at $70\%$ of revenue.
>
> Compute base-year revenue, forecasted unit volume, forecasted average selling price, forecasted revenue (in $\text{Rs. crore}$), exact vs. approximate revenue growth, and forecasted material costs.

**Solution:**
Let us walk step by step from the operational drivers up to revenue and variable material costs.

1. **Base-Year Revenue:** Expressing the average selling price in rupees ($\text{Rs. } 7{,}00{,}000$) and applying the lakhs-to-crore scaling formula:
   $$
   \text{Revenue}_0 = \frac{20 \times 7{,}00{,}000}{100} = \text{Rs. } 1{,}40{,}000\text{ crore}
   $$
2. **Forecasted Car Volume:** Compounding $20\text{ lakh}$ units by $5\%$:
   $$
   \text{Volume}_1 = 20 \times 1.05 = 21\text{ lakh cars}
   $$
3. **Forecasted Average Selling Price:** Compounding $\text{Rs. } 7\text{ lakh}$ ($\text{Rs. } 7{,}00{,}000$) by $3\%$:
   $$
   \text{ASP}_1 = 7{,}00{,}000 \times 1.03 = \text{Rs. } 7{,}21{,}000 \quad (\text{Rs. } 7.21\text{ lakh per vehicle})
   $$
4. **Forecasted Revenue and Growth Check:** Multiplying projected volume by projected price and scaling by $100$:
   $$
   \text{Revenue}_1 = \frac{21 \times 7{,}21{,}000}{100} = \text{Rs. } 1{,}51{,}410\text{ crore}
   $$
   Comparing $\text{Revenue}_1$ to $\text{Revenue}_0$ gives exact revenue growth:
   $$
   g_{\text{rev}} = \frac{1{,}51{,}410 - 1{,}40{,}000}{1{,}40{,}000} = 8.15\% \approx 8.2\%
   $$
   This closely matches our additive sanity check of $5\% + 3\% = 8\%$, with the extra $0.15\%$ coming from the cross-term $0.05 \times 0.03 = 0.0015$.
5. **Forecasted Material Costs:** Applying the $70\%$ historical variable-cost anchor to forecasted revenue:
   $$
   \text{Material Costs}_1 = 0.70 \times 1{,}51{,}410 = \text{Rs. } 1{,}05{,}987\text{ crore}
   $$
   Notice that base-year material costs were $0.70 \times 1{,}40{,}000 = \text{Rs. } 98{,}000\text{ crore}$, so material costs also grew by exactly $8.15\%$ ($\approx 8.2\%$). Because variable costs move proportionally with sales, the percentage ratio stays constant while the absolute rupee outlay scales with revenue. $\blacksquare$

## Cost Behaviour, Fixed Cost Compounding, and Operating Leverage

Not every rupee of expense behaves like raw materials. To project operating profit realistically, we split business costs into two distinct behavioural categories:

- **Variable Costs** (e.g., raw materials, cost of goods sold, sales commissions): Move in direct proportion to sales volume. If unit production doubles, variable expenditure doubles. In models, variable costs are projected via **historical ratio anchors** as a percentage of revenue.
- **Fixed Costs** (e.g., corporate office rent, management salaries): Depend on time and operational capacity rather than short-term unit volume. However—and this is a vital modelling point—fixed costs are **not permanently flat over time**. They grow year over year due to price inflation, rent escalations, and gradual headcount additions, so we forecast them by compounding the prior year's base at an annual fixed-cost growth rate $g_{\text{fixed}}$:
  $$
  \text{Fixed Cost}_t = \text{Fixed Cost}_{t-1} \times (1 + g_{\text{fixed}})
  $$

Subtracting all three operating cost blocks from revenue yields operating profit before depreciation and amortization, or **EBITDA**:

$$
\text{EBITDA}_t = \text{Revenue}_t - \text{COGS}_t - \text{Variable OPEX}_t - \text{Fixed OPEX}_t
$$

This split between proportionally scaling variable costs and time-compounding fixed costs immediately unlocks one of the most powerful dynamics in corporate finance: **operating leverage**.

> [!theorem] Operating Leverage Mechanism and Maturity Reversal
> Let $g_{\text{rev}}$ denote annual revenue growth and $g_{\text{fixed}}$ denote annual fixed operating cost growth, assuming variable costs remain a constant share of revenue:
> - **Positive Operating Leverage ($g_{\text{rev}} > g_{\text{fixed}}$):** Fixed overhead is spread over a faster-growing revenue base, absorbing a smaller fraction of every sales rupee. Consequently, $\text{EBITDA}$ grows faster than revenue and the **EBITDA margin expands**.
> - **Operating Leverage Reversal ($g_{\text{rev}} < g_{\text{fixed}}$):** As a market matures and volume growth fades below fixed-cost inflation, fixed overhead consumes a rising share of revenue. $\text{EBITDA}$ grows slower than revenue and the **EBITDA margin compresses**.

Controlling fixed cost growth during expansion phases is therefore the single most potent operational lever for expanding corporate profit margins. Let us watch both halves of this cycle—margin expansion and maturity reversal—unfold in NovaTech's five-year forecast.

> [!example] Example: NovaTech FY2026–FY2030 Operating Forecast and Operating Leverage
> From NovaTech's FY2023–FY2025 historical performance, we establish the following baseline anchors:
> - **FY2025 Actuals:** Units sold $= 40\text{ lakh}$, Average Selling Price $= \text{Rs. } 20{,}000$, Revenue $= \text{Rs. } 8{,}000\text{ crore}$, Fixed operating costs $= \text{Rs. } 800\text{ crore}$, EBITDA $= \text{Rs. } 1{,}600\text{ crore}$ ($20.0\%$ EBITDA margin).
> - **Historical Cost Anchors:** $\text{COGS} = 65\%$ of revenue; Variable operating costs $= 5\%$ of revenue.
> - **Forecast Drivers (FY2026–FY2030):** Unit volume growth starts at $9\%$ in FY2026 and fades as the market matures ($8\%$ in FY2027, $7\%$ in FY2028, $5\%$ in FY2029, and $3\%$ in FY2030); price growth holds steady at $2\%$ annually; fixed operating costs compound at $8\%$ annually.
>
> 1. Compute NovaTech's complete FY2026 income lines through EBITDA and EBITDA margin step by step.
> 2. Explain why EBITDA margin expands in FY2026–FY2028 and why it eases back to $20.2\%$ by FY2030.

**Solution:**
Let us first build NovaTech's FY2026 forecast step by step:

1. **FY2026 Volume:** $40\text{ lakh} \times 1.09 = 43.6\text{ lakh units}$.
2. **FY2026 Average Selling Price:** $\text{Rs. } 20{,}000 \times 1.02 = \text{Rs. } 20{,}400\text{ per unit}$.
3. **FY2026 Revenue:**
   $$
   \text{Revenue}_{2026} = \frac{43.6 \times 20{,}400}{100} = \text{Rs. } 8{,}894.4\text{ crore} \approx \text{Rs. } 8{,}894\text{ crore}
   $$
   This represents exact revenue growth of $1.09 \times 1.02 - 1 = 11.18\% \approx 11.2\%$.
4. **FY2026 Cost of Goods Sold ($65\%$ of revenue):**
   $$
   \text{COGS}_{2026} = 0.65 \times 8{,}894.4 = \text{Rs. } 5{,}781.36\text{ crore} \approx \text{Rs. } 5{,}781\text{ crore}
   $$
5. **FY2026 Variable Operating Costs ($5\%$ of revenue):**
   $$
   \text{Variable OPEX}_{2026} = 0.05 \times 8{,}894.4 = \text{Rs. } 444.72\text{ crore} \approx \text{Rs. } 445\text{ crore}
   $$
6. **FY2026 Fixed Operating Costs ($+8\%$ compounding):**
   $$
   \text{Fixed OPEX}_{2026} = 800 \times 1.08 = \text{Rs. } 864\text{ crore}
   $$
7. **FY2026 EBITDA:**
   $$
   \text{EBITDA}_{2026} = 8{,}894.4 - 5{,}781.36 - 444.72 - 864 = \text{Rs. } 1{,}804.32\text{ crore} \approx \text{Rs. } 1{,}804\text{ crore}
   $$
8. **FY2026 EBITDA Margin:**
   $$
   \text{EBITDA Margin}_{2026} = \frac{1{,}804.32}{8{,}894.4} = 20.29\% \approx 20.3\%
   $$

Notice that NovaTech's EBITDA margin expands by roughly $30\text{ basis points}$ over the FY2025 baseline of $20.0\%$. Because variable costs stay locked at $70\%$ of sales ($65\% + 5\%$), every extra rupee of revenue yields $30\text{ paise}$ of contribution margin—and because revenue grew by $11.2\%$ while fixed overhead grew by only $8.0\%$, operating leverage pushed a larger slice of sales straight to EBITDA.

Now look at what happens when we roll the same driver formulas out through FY2030:

| Metric (Rs. crore unless noted) | FY2025 (Act.) | FY2026 | FY2027 | FY2028 | FY2029 | FY2030 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| Unit Growth | — | $9.0\%$ | $8.0\%$ | $7.0\%$ | $5.0\%$ | $3.0\%$ |
| Price Growth | — | $2.0\%$ | $2.0\%$ | $2.0\%$ | $2.0\%$ | $2.0\%$ |
| Exact Revenue Growth | — | $11.2\%$ | $10.2\%$ | $9.1\%$ | $7.1\%$ | $5.1\%$ |
| Revenue | $8{,}000$ | $8{,}894$ | $9{,}798$ | $10{,}694$ | $11{,}453$ | $12{,}032$ |
| Variable Costs ($70\%$ of Rev.) | $5{,}600$ | $6{,}226$ | $6{,}859$ | $7{,}486$ | $8{,}017$ | $8{,}423$ |
| Fixed Operating Costs ($+8\%$) | $800$ | $864$ | $933$ | $1{,}008$ | $1{,}088$ | $1{,}175$ |
| **EBITDA** | **$1{,}600$** | **$1{,}804$** | **$2{,}006$** | **$2{,}200$** | **$2{,}347$** | **$2{,}434$** |
| **EBITDA Margin** | **$20.0\%$** | **$20.3\%$** | **$20.5\%$** | **$20.6\%$** | **$20.5\%$** | **$20.2\%$** |

Watch the exact crossover point! From FY2026 through FY2028, revenue growth ($11.2\%$, $10.2\%$, $9.1\%$) stays above $8\%$ fixed-cost inflation, so operating leverage works in NovaTech's favour and EBITDA margin climbs to a peak of $20.6\%$. Starting in FY2029, however, fading unit growth pulls revenue growth down to $7.1\%$ and then $5.1\%$—*below* the $8\%$ fixed-cost growth rate. Operating leverage reverses, and EBITDA margin gently compresses back to $20.2\%$ by FY2030 as total revenue reaches $\text{Rs. } 12{,}032\text{ crore}$. $\blacksquare$

## Forecasting Pitfalls and Systematic Workflow

Before moving on to balance sheet integration, keep a sharp eye out for four classic forecasting errors that can derail even clean driver models:

> [!warning] Four Major Operational Forecasting Pitfalls
> 1. **Perpetual High Volume Growth:** Extrapolating early-stage high unit growth indefinitely into maturing addressable markets.
> 2. **Ignoring Price Elasticity:** Projecting aggressive price hikes and strong volume gains simultaneously without testing customer resistance.
> 3. **Static Fixed Costs:** Holding fixed overhead flat indefinitely while ignoring persistent wage inflation, rent escalations, and hiring needs.
> 4. **Blind Historical Anchoring:** Applying past cost ratios mechanically even when the company's underlying business model or product mix has changed.

To avoid these traps, professional analysts follow a disciplined **six-step operational forecasting workflow**:
1. Establish **historical ratio anchors** from verified past financial statements.
2. Forecast **physical unit volumes** grounded in addressable market size and maturity curves.
3. Set **selling prices** based on competitive reality and elasticity.
4. Scale **variable costs** proportionally with sales volume/revenue.
5. Compound **fixed costs** annually by expected inflation and capacity hiring.
6. **Stress-test** key assumptions to verify operational auditability and protect profit margins from persistent inflation.

---

# 10.3 Dynamically Linking the Three Financial Statements

Having projected NovaTech's revenue and operating profit, suppose we look at the bottom of the FY2026 Income Statement and see a healthy projected Net Profit of $\text{Rs. } 954\text{ crore}$. The board of directors now faces two competing strategic demands: paying a planned dividend of $\text{Rs. } 525\text{ crore}$ ($55\%$ payout) *and* funding new factory expansion to support $9\%$ unit growth. Can NovaTech afford both out of internal cash, or will cash reserves drain and force external borrowing?

## Why Accounting Profit Alone Cannot Guide Liquidity Decisions

Looking solely at the Income Statement cannot answer that question. Why? Because financial statements operate on two fundamentally different accounting bases:

- **Accrual Accounting (Income Statement):** Recognizes revenue when earned and expenses when incurred, regardless of when money moves. Non-cash expenses like **depreciation** reduce reported Net Profit without a single rupee leaving the bank account.
- **Cash Accounting (Cash Flow Statement):** Tracks money only when it physically changes hands. Buying machinery ($CapEx$) or stocking extra raw material inventory drains cash immediately without instantly reducing Net Profit.

When the Income Statement, Balance Sheet, and Cash Flow Statement sit in isolation, we lose sight of how profits accumulate into equity, how $CapEx$ builds productive assets, and how sales growth locks up cash in working capital. Linking all three statements closes these gaps completely.

## The Five Core Cross-Statement Linkages

An integrated three-statement model connects the Income Statement (IS), Balance Sheet (BS), and Cash Flow Statement (CFS) through **five explicit mathematical bridges**:

1. **Link 1 (IS $\to$ CFS — Operating Cash Starting Point):** Net Profit and non-cash Depreciation flow from the Income Statement to the top of Cash Flow from Operations ($\text{CFO}$).
2. **Link 2 (IS & CFS $\to$ BS — Equity Roll-Forward):** Net Profit increases Shareholders' Equity via retained earnings after subtracting cash dividends distributed to shareholders:
   $$
   \text{Closing Equity}_t = \text{Opening Equity}_t + \text{Net Profit}_t - \text{Dividends}_t
   $$
3. **Link 3 (Working Capital Schedule $\to$ BS & CFS):** Operational growth requires additional receivables and inventory (net of supplier payables). The resulting increase in Net Working Capital ($\Delta \text{NWC}$) updates current operating accounts on the Balance Sheet and appears as a cash outflow inside $\text{CFO}$.
4. **Link 4 (Fixed Asset Schedule $\to$ BS & CFS):** Capacity expansion and equipment replacement determine Capital Expenditure ($CapEx$), which appears as an investing cash outflow ($\text{CFI}$) while rolling Net Fixed Assets forward on the Balance Sheet.
5. **Link 5 (CFS $\to$ BS — Cash as the Dynamic Balancing Item):** Instead of guessing or manually plugging closing cash on the Balance Sheet, we derive it explicitly at the bottom of the Cash Flow Statement and link it back to the asset side of the Balance Sheet:
   $$
   \text{Closing Cash}_t = \text{Opening Cash}_t + \text{CFO}_t + \text{CFI}_t + \text{CFF}_t
   $$
   When all five links are wired properly, $\text{Total Assets} = \text{Total Liabilities} + \text{Shareholders' Equity}$ holds automatically in every forecast period!

## Supporting Operational Schedules and Circularity Prevention

To keep the primary financial statements clean and uncluttered, three critical items—Fixed Assets/$CapEx$, Working Capital, and Interest Expense—are governed by explicit schedule rules.

### Turnover-Driven Fixed Asset and CapEx Schedule

Rather than guessing $CapEx$ as an arbitrary percentage of sales, an integrated model links productive assets directly to the revenue they must generate using **Fixed Asset Turnover** ($\text{FAT}$). If $\text{FAT} = 2.0\times$, every $\text{Rs. } 2$ of revenue requires $\text{Rs. } 1$ of net fixed assets.

> [!theorem] Turnover-Driven Fixed Asset and CapEx Equations
> Given Fixed Asset Turnover ($\text{FAT}$) and an annual depreciation rate $d$ applied to opening fixed assets:
> $$
> \begin{aligned}
> \text{Closing Fixed Assets}_t &= \frac{\text{Revenue}_t}{\text{FAT}} \\
> \text{Depreciation}_t &= \text{Opening Fixed Assets}_t \times d \\
> \text{CapEx}_t &= \underbrace{(\text{Closing Fixed Assets}_t - \text{Opening Fixed Assets}_t)}_{\text{Growth CapEx (New Capacity)}} + \underbrace{\text{Depreciation}_t}_{\text{Maintenance CapEx (Replacement)}}
> \end{aligned}
> $$

Look at the intuition inside that third line! Total $CapEx$ is never just net asset growth—it must fund **both** new factory capacity ($\text{Closing FA} - \text{Opening FA}$) **and** the replacement of worn-out equipment ($\text{Depreciation}$).

### Operational-Days Working Capital Schedule

Similarly, instead of holding current assets flat, we derive each operating working capital line from its historical **operating days** metrics—Days Inventory Outstanding ($\text{DIO}$), Days Sales Outstanding ($\text{DSO}$), and Days Payable Outstanding ($\text{DPO}$)—alongside revenue-scaled other current items:

$$
\begin{aligned}
\text{Inventory}_t &= \frac{\text{COGS}_t \times \text{DIO}}{365}, \qquad
\text{Receivables}_t = \frac{\text{Revenue}_t \times \text{DSO}}{365}, \qquad
\text{Payables}_t = \frac{\text{COGS}_t \times \text{DPO}}{365} \\
\text{NWC}_t &= (\text{Inventory}_t + \text{Receivables}_t + \text{Other CA}_t) - (\text{Payables}_t + \text{Other CL}_t) \\
\Delta \text{NWC}_t &= \text{NWC}_t - \text{NWC}_{t-1}
\end{aligned}
$$

Whenever $\Delta \text{NWC}_t > 0$, growing sales have tied up additional rupees in customer credit and warehouse stock—cash that cannot be spent on factories or dividends.

### Opening-Debt Interest Convention (Preventing Circular References)

Why do professional modellers calculate interest expense on **opening debt** rather than closing debt?

$$
\text{Interest Expense}_t = \text{Opening Debt}_t \times r_d
$$

Trace what happens if you try to base interest on *closing* debt: Closing Debt depends on Net Borrowing $\to$ Net Borrowing depends on Ending Cash $\to$ Ending Cash depends on Net Profit $\to$ Net Profit depends on Interest Expense $\to$ which loops right back to Closing Debt! That creates a **circular reference error** that destabilizes spreadsheets. Computing interest strictly on **opening debt** (the balance carried in from the end of year $t-1$) breaks the feedback loop cleanly while keeping the model transparent and auditable.

Let us put all five linkages and supporting schedules together to solve NovaTech's FY2026 boardroom dilemma!

> [!example] Example: Constructing NovaTech's Linked FY2026 Financial Statements and Multi-Year Cash Runway
> Continuing NovaTech's FY2026 forecast ($\text{Revenue} = \text{Rs. } 8{,}894.4\text{ crore}$, $\text{COGS} = \text{Rs. } 5{,}781.36\text{ crore}$, $\text{EBITDA} = \text{Rs. } 1{,}804.32\text{ crore}$), use the following FY2025 closing balance sheet and operational drivers:
> - **FY2025 Closing Balances ($\text{Rs. crore}$):** Fixed Assets $= 4{,}000$; Inventory $= 900$; Receivables $= 800$; Other Current Assets $= 300$; Cash $= 400$ ($\text{Total Assets} = 6{,}400$). Payables $= 700$; Other Current Liabilities $= 400$; Total Borrowings $= 2{,}000$ (held flat); Other Non-Current Liabilities $= 100$ (held flat); Shareholders' Equity $= 3{,}200$ ($\text{Total L\&E} = 6{,}400$). Baseline $\text{NWC}_{2025} = 900$.
> - **FY2026 Drivers:** Fixed Asset Turnover $= 2.0\times$; Depreciation $= 8.3\%$ of opening fixed assets; $\text{DIO} = 63\text{ days}$; $\text{DSO} = 37\text{ days}$; $\text{DPO} = 49\text{ days}$; Other CA $= 3.75\%$ of revenue; Other CL $= 5.0\%$ of revenue; Interest rate $= 10\%$ on opening debt; Tax rate $= 25\%$; Dividend payout ratio $= 55\%$ of Net Profit.
>
> 1. Derive FY2026 Fixed Assets, Depreciation, and linked $CapEx$ (and compare linked $CapEx$ against a naive $5.5\%$ of revenue cap).
> 2. Derive FY2026 Net Working Capital and $\Delta \text{NWC}$.
> 3. Complete the FY2026 Income Statement (through Net Profit), Cash Flow Statement (through Closing Cash), and Balance Sheet check.
> 4. Evaluate what happens to closing cash if the board raises dividend payout to $65\%$, or if $11\%$ revenue growth continues indefinitely at a $55\%$ payout.

**Solution:**
Let us execute the complete integrated derivation step by step (showing exact unrounded values alongside rounded $\text{Rs. crore}$ figures for clarity):

**1. Fixed Asset Schedule and Linked $CapEx$:**
Using $\text{FAT} = 2.0\times$ and $d = 8.3\%$ on opening fixed assets of $\text{Rs. } 4{,}000\text{ crore}$:

$$
\begin{aligned}
\text{Closing Fixed Assets}_{2026} &= \frac{8{,}894.4}{2.0} = \text{Rs. } 4{,}447.2\text{ crore} \approx \text{Rs. } 4{,}447\text{ crore} \\
\text{Depreciation}_{2026} &= 4{,}000 \times 0.083 = \text{Rs. } 332.0\text{ crore} \\
\text{CapEx}_{2026} &= (4{,}447.2 - 4{,}000) + 332.0 = 447.2 + 332.0 = \text{Rs. } 779.2\text{ crore} \approx \text{Rs. } 779\text{ crore}
\end{aligned}
$$

Look at the strategic revelation here: linked $CapEx$ is $\text{Rs. } 779\text{ crore}$—comprising $\text{Rs. } 447\text{ crore}$ of growth $CapEx$ and $\text{Rs. } 332\text{ crore}$ of replacement $CapEx$. That is roughly **$60\%$ higher** than a naive $5.5\%$ of revenue budget of $\text{Rs. } 488\text{ crore}$! If management had capped $CapEx$ at $\text{Rs. } 488\text{ crore}$, closing fixed assets would have been restricted to $4{,}000 + 488 - 332 = \text{Rs. } 4{,}156\text{ crore}$, capping future revenue capacity at $4{,}156 \times 2.0 = \text{Rs. } 8{,}312\text{ crore}$—far below NovaTech's $\text{Rs. } 8{,}894\text{ crore}$ target.

**2. Working Capital Schedule:**
Computing each operating account from its days/revenue driver:

$$
\begin{aligned}
\text{Inventory}_{2026} &= \frac{5{,}781.36 \times 63}{365} = \text{Rs. } 997.88\text{ crore} \approx \text{Rs. } 998\text{ crore} \\
\text{Receivables}_{2026} &= \frac{8{,}894.4 \times 37}{365} = \text{Rs. } 901.62\text{ crore} \approx \text{Rs. } 902\text{ crore} \\
\text{Other CA}_{2026} &= 8{,}894.4 \times 0.0375 = \text{Rs. } 333.54\text{ crore} \approx \text{Rs. } 334\text{ crore} \\
\text{Payables}_{2026} &= \frac{5{,}781.36 \times 49}{365} = \text{Rs. } 776.13\text{ crore} \approx \text{Rs. } 776\text{ crore} \\
\text{Other CL}_{2026} &= 8{,}894.4 \times 0.05 = \text{Rs. } 444.72\text{ crore} \approx \text{Rs. } 445\text{ crore}
\end{aligned}
$$

Summing current operating assets minus current operating liabilities yields:

$$
\begin{aligned}
\text{NWC}_{2026} &= (997.88 + 901.62 + 333.54) - (776.13 + 444.72) = \text{Rs. } 1{,}012.19\text{ crore} \approx \text{Rs. } 1{,}012\text{ crore} \\
\Delta \text{NWC}_{2026} &= 1{,}012.19 - 900.00 = +\text{Rs. } 112.19\text{ crore} \approx +\text{Rs. } 112\text{ crore}
\end{aligned}
$$

Operations therefore absorb $\text{Rs. } 112\text{ crore}$ of additional cash into working capital.

**3. Completing the Three Linked Statements (FY2026):**
- **Income Statement (below EBITDA):**
  $$
  \begin{aligned}
  \text{EBIT} &= 1{,}804.32 - 332.00 = \text{Rs. } 1{,}472.32\text{ crore} \\
  \text{Interest} &= 2{,}000 \times 10\% = \text{Rs. } 200.00\text{ crore} \quad (\text{on opening debt}) \\
  \text{PBT} &= 1{,}472.32 - 200.00 = \text{Rs. } 1{,}272.32\text{ crore} \\
  \text{Tax } (25\%) &= 1{,}272.32 \times 0.25 = \text{Rs. } 318.08\text{ crore} \\
  \text{Net Profit} &= 1{,}272.32 - 318.08 = \text{Rs. } 954.24\text{ crore} \approx \text{Rs. } 954\text{ crore}
  \end{aligned}
  $$
- **Cash Flow Statement and Closing Cash:**
  $$
  \begin{aligned}
  \text{CFO} &= \text{Net Profit} + \text{Depreciation} - \Delta \text{NWC} = 954.24 + 332.00 - 112.19 = \text{Rs. } 1{,}174.05\text{ crore} \approx \text{Rs. } 1{,}174\text{ crore} \\
  \text{CFI} &= -\text{CapEx} = -\text{Rs. } 779.20\text{ crore} \\
  \text{Dividends } (55\%) &= 0.55 \times 954.24 = \text{Rs. } 524.83\text{ crore} \approx \text{Rs. } 525\text{ crore} \\
  \text{CFF} &= -\text{Dividends} + \text{Net Borrowing} = -524.83 + 0 = -\text{Rs. } 524.83\text{ crore} \\
  \text{Net Cash Change} &= 1{,}174.05 - 779.20 - 524.83 = -\text{Rs. } 129.99\text{ crore} \approx -\text{Rs. } 130\text{ crore} \\
  \text{Closing Cash}_{2026} &= 400.00 - 129.99 = \text{Rs. } 270.01\text{ crore} \approx \text{Rs. } 270\text{ crore}
  \end{aligned}
  $$
- **Equity Roll-Forward and Balance Sheet Check:**
  $$
  \text{Closing Equity}_{2026} = 3{,}200 + 954.24 - 524.83 = \text{Rs. } 3{,}629.41\text{ crore} \approx \text{Rs. } 3{,}629\text{ crore}
  $$
  Now verify both sides of the FY2026 Balance Sheet:
  - **Total Assets:** $4{,}447.20 + 997.88 + 901.62 + 333.54 + 270.01 = \text{Rs. } 6{,}950.26\text{ crore} \approx \text{Rs. } 6{,}950\text{ crore}$.
  - **Total Liabilities & Equity:** $776.13 + 444.72 + 2{,}000.00 + 100.00 + 3{,}629.41 = \text{Rs. } 6{,}950.26\text{ crore} \approx \text{Rs. } 6{,}950\text{ crore}$.
  - **Balance Check:** $\text{Total Assets} - \text{Total L\&E} = 0.00$.

**4. Strategic Trade-Offs and Multi-Year Cash Runway:**
Even though Net Profit ($\text{Rs. } 954\text{ crore}$) comfortably exceeds the $\text{Rs. } 525\text{ crore}$ dividend, cash reserves still fall by $\text{Rs. } 130\text{ crore}$ (from $\text{Rs. } 400\text{ crore}$ to $\text{Rs. } 270\text{ crore}$) because $CapEx$ ($\text{Rs. } 779\text{ crore}$) plus dividends ($\text{Rs. } 525\text{ crore}$) exceed $\text{CFO}$ ($\text{Rs. } 1{,}174\text{ crore}$).
- If the board raises the payout ratio to **$65\%$** (paying $\text{Rs. } 620\text{ crore}$ in dividends—an extra $\text{Rs. } 95\text{ crore}$ outflow), FY2026 closing cash plummets to $\text{Rs. } 175\text{ crore}$, creating severe liquidity vulnerability.
- If NovaTech sustains $11\%$ annual revenue growth while keeping a $55\%$ dividend payout, operating cash flow cannot keep pace with continuous $CapEx$ and working capital expansion: closing cash drops to $\text{Rs. } 140\text{ crore}$ in FY2027 and turns negative in FY2028, signalling an explicit external borrowing requirement (pushing total borrowings to $\text{Rs. } 2{,}050\text{ crore}$) before a liquidity crisis strikes. $\blacksquare$

## Classic Linking Errors to Avoid

When three-statement models fail to balance—or worse, balance for the wrong reasons—four recurring errors are almost always the culprit:

> [!warning] Four Classic Three-Statement Linking Pitfalls
> 1. **Failing to Add Back Depreciation (or Treating It as a Cash Outflow):** Depreciation is a non-cash accounting allocation of past $CapEx$. Subtracting it from $\text{CFO}$—or omitting the add-back—double-counts an expenditure whose cash already left the company when the asset was purchased.
> 2. **Deducting Dividends on the Income Statement:** Dividends are a *distribution of net profit to equity owners*, never an operating expense. Listing dividends on the P&L artificially depresses Net Profit and double-counts dividends when rolling equity forward.
> 3. **Computing Interest on Closing Debt:** Creates a circular reference loop (Closing Debt $\to$ Net Borrowing $\to$ Ending Cash $\to$ Net Profit $\to$ Interest $\to$ Closing Debt). Always base interest on **opening debt**.
> 4. **Manual "Plug" Hard-Coding:** Forcing the Balance Sheet to balance by typing a manual plug into cash or equity hides structural bugs and ruins sensitivity analysis. Cash must always be dynamically derived from the Cash Flow Statement.

---

# 10.4 Model Integrity Auditing, FCFF Extraction, and Valuation

Here is a sobering truth of corporate finance: *visual tidiness does not equal financial validity.* A spreadsheet can boast crisp fonts, shaded headers, and neat tables while hiding a typo in one growth formula, a broken link, a silent cash deficit, or impossible ratio drift. Once flawed numbers flow into a DCF valuation, small forecast errors compound exponentially into wildly distorted enterprise values. Before any model reaches executives or investors, it must pass through a mandatory **integrity firewall**.

## The Three-Tier Integrity Audit Framework

Professional analysts validate integrated models through a **three-tier verification hierarchy** testing mechanical structure, cross-statement reconciliation, and economic realism simultaneously:

> [!theorem] The Three-Tier Model Integrity Hierarchy
> A financial forecast model is trustworthy for valuation **if and only if** all three verification tiers pass across every forecast period:
> 1. **Tier 1 — Balance Sheet Check (Mechanical / Structural Integrity):**
>    $$
>    \text{Balance Check}_t = \text{Total Assets}_t - (\text{Total Liabilities}_t + \text{Shareholders' Equity}_t) = 0
>    $$
>    Any non-zero value instantly signals a broken link, unmapped balance sheet line, or missing accounting flow.
> 2. **Tier 2 — Cash Tie-Out & Liquidity Check (Cross-Statement Reconciliation):**
>    $$
>    \text{Cash Tie-Out}_t = \text{Closing Cash}_{\text{CFS},t} - \text{Cash}_{\text{BS},t} = 0
>    $$
>    Confirms the bridge between cash flows and balance sheet liquidity. Furthermore, inspecting the closing cash trajectory ensures the firm never breaches zero cash (liquidity insolvency) under its planned policies.
> 3. **Tier 3 — Ratio Sanity Check (Economic Plausibility):**
>    Compares projected operating ratios—especially $ROIC$, $\text{EBIT}$ margin, and Fixed Asset Turnover—against the firm's **demonstrated historical capability** and industry benchmarks. Unexplained ratio surges flag unsupported "stretch assumptions" even when Tiers 1 and 2 equal zero!

Notice why you can never skip Tier 3! A model can be mechanically $100\%$ balanced (Tiers 1 and 2 pass) yet still predict an economically absurd world—or an unsustainable cash deficit under a generous dividend policy. Let us run NovaTech's full five-year model through all three tiers.

> [!example] Example: Auditing NovaTech's Five-Year Linked Model (Mechanical, Cash Stress Test, and Ratio Checks)
> Using NovaTech's complete five-year linked model (FY2026–FY2030 with fading unit growth $9\% \to 8\% \to 7\% \to 5\% \to 3\%$, $2\%$ price growth, $8\%$ fixed cost growth, $\text{FAT} = 2.0\times$, $d = 8.3\%$, and constant debt of $\text{Rs. } 2{,}000\text{ crore}$):
> - **Historical Benchmarks (FY2023–FY2025):** $ROIC \in [20.0\%, 21.0\%]$, $\text{EBIT}$ margin $\approx 16.0\%$, Fixed Asset Turnover $\in [1.87\times, 2.0\times]$.
> - **Week 8 Simplified Model Output:** $ROIC$ rose from $20.0\%$ to $24.9\%$ by FY2030 ($+4.9\text{ percentage points}$), $\text{FAT}$ rose every year, and FY2026 $CapEx$ was $\text{Rs. } 488\text{ crore}$.
> - **Dividend Policy Stress Test:** Compare closing cash balances under NovaTech's historical $63\%$ dividend payout ratio versus a moderated $55\%$ payout ratio.
>
> Audit the five-year model across all three integrity tiers and explain what strategic boundary the cash check reveals.

**Solution:**
Let us walk through each tier of the audit systematically.

**Tier 1 — Balance Sheet Check (Mechanical Integrity):**
Across all five forecast years (FY2026 through FY2030), Total Assets exactly match Total Liabilities plus Equity (beginning at $\text{Rs. } 6{,}950\text{ crore}$ in FY2026), yielding $\text{Total Assets} - \text{Total L\&E} = 0$ in every period. Tier 1 passes completely.

**Tier 2 — Cash Tie-Out and Dividend Policy Liquidity Stress Test:**
Comparing Cash Flow Statement ending cash against Balance Sheet cash confirms a zero difference across all five years under both payout assumptions. However, inspecting the **level** of closing cash uncovers a critical operational boundary:

| Metric (Rs. crore) | FY2025 (Act.) | FY2026 | FY2027 | FY2028 | FY2029 | FY2030 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Closing Cash ($55\%$ Payout)** | $400$ | $270$ | $200$ | $189$ | $298$ | $535$ |
| **Closing Cash ($63\%$ Payout)** | $400$ | $194$ | $38$ | **$-70$** | **$-63$** | $70$ |
| **Cash Tie-Out ($\text{CFS} - \text{BS}$)** | $0$ | $0$ | $0$ | $0$ | $0$ | $0$ |

Look closely at that comparison! Although the model balances mechanically under both policies, maintaining NovaTech's historical **$63\%$ dividend payout** drains cash rapidly into negative territory during the heavy reinvestment years—hitting $-\text{Rs. } 70\text{ crore}$ in FY2028 and $-\text{Rs. } 63\text{ crore}$ in FY2029. Reducing the dividend payout to **$55\%$** keeps closing cash safely positive throughout the entire five-year horizon (bottoming out in FY2028 at $\text{Rs. } 189\text{ crore}$ before recovering strongly to $\text{Rs. } 535\text{ crore}$ by FY2030 as growth matures). Integrity checks therefore act as far more than administrative housekeeping: they expose funding gaps early enough for management to adjust dividend policy before a liquidity shortfall occurs.

**Tier 3 — Ratio Sanity Check (Economic Plausibility):**
Comparing the Week 8 simplified forecast against our Week 10 linked model side by side shows why Tier 3 is indispensable:

| Ratio / Metric | Historical (FY23–FY25) | Week 8 Simplified Model | Week 10 Linked Model | Audit Verdict |
| :--- | :---: | :---: | :---: | :--- |
| **$ROIC$** | $20.0\%\text{–}21.0\%$ | Surges to $24.9\%$ ($+4.9\text{ pp}$) | $20.2\%\text{–}20.8\%$ | Week 10 stays inside proven range |
| **EBIT Margin** | $16.0\%$ | Stretched | $16.2\%\text{–}16.8\%$ | Modest operating leverage only |
| **Fixed Asset Turnover** | $1.87\times\text{–}2.0\times$ | Rises every year | Held steady at $2.0\times$ | Grounded in demonstrated capacity |
| **FY2026 $CapEx$** | — | $\text{Rs. } 488\text{ crore}$ | $\text{Rs. } 779\text{ crore}$ | Realistic reinvestment to fund growth |

The Week 8 model manufactured its $24.9\%$ $ROIC$ purely by underestimating FY2026 $CapEx$ at $\text{Rs. } 488\text{ crore}$. By requiring $\text{Rs. } 779\text{ crore}$ of capacity investment in FY2026, the Week 10 linked model keeps $ROIC$ tightly anchored between $20.2\%$ and $20.8\%$—eliminating unearned efficiency gains while preserving NovaTech's genuine competitive strength. All three tiers pass! $\blacksquare$

## Extracting Free Cash Flow to the Firm (FCFF) and DCF Valuation

Only after all three integrity tiers pass do we extract cash flows for valuation. For enterprise-level DCF valuation, we compute **Unlevered Free Cash Flow to the Firm ($FCFF$)**—the operating cash available to *all* capital providers (both debt and equity holders) after funding necessary reinvestment in fixed assets and working capital.

> [!abstract] Definition: Unlevered Free Cash Flow to the Firm (FCFF)
> $$
> \begin{aligned}
> \text{NOPAT}_t &= \text{EBIT}_t \times (1 - \tau) \\
> \text{FCFF}_t &= \text{NOPAT}_t + \text{Depreciation}_t - \text{CapEx}_t - \Delta \text{NWC}_t
> \end{aligned}
> $$
> where $\tau$ is the corporate tax rate. Notice that $FCFF$ starts from operating profit ($\text{EBIT}$), completely independent of interest expense, debt repayments, or dividend payouts.

We then discount the explicit 5-year $FCFF$ stream and the Gordon Growth **Terminal Value** ($\text{TV}_N$) at the Weighted Average Cost of Capital ($WACC$) to obtain Enterprise Value ($\text{EV}$), and bridge to Intrinsic Equity Value per Share:

$$
\begin{aligned}
\text{TV}_N &= \frac{\text{FCFF}_N (1 + g)}{\text{WACC} - g} \\
\text{EV} &= \sum_{t=1}^{N} \frac{\text{FCFF}_t}{(1 + \text{WACC})^t} + \frac{\text{TV}_N}{(1 + \text{WACC})^N} \\
\text{Equity Value} &= \text{EV} - \text{Net Debt} = \text{EV} - (\text{Total Debt} - \text{Cash}) \\
\text{Intrinsic Value per Share} &= \frac{\text{Equity Value}}{\text{Shares Outstanding}}
\end{aligned}
$$

Let us now solve NovaTech's complete DCF valuation and uncover the final three-way verdict!

> [!example] Example: NovaTech FY2026–FY2030 FCFF Extraction, Revised DCF Valuation, and Three-Way Verdict
> From NovaTech's audited five-year linked model:
> - **FY2026 Inputs:** $\text{EBIT} = \text{Rs. } 1{,}472\text{ crore}$ ($1{,}472.32$), Tax rate $\tau = 25\%$, Depreciation $= \text{Rs. } 332\text{ crore}$, Linked $CapEx = \text{Rs. } 779\text{ crore}$ ($779.20$), $\Delta \text{NWC} = +\text{Rs. } 112\text{ crore}$ ($112.19$).
> - **FY2027–FY2030 Audited $FCFF$:** $\text{Rs. } 673\text{ crore}$ (FY2027), $\text{Rs. } 796\text{ crore}$ (FY2028), $\text{Rs. } 962\text{ crore}$ (FY2029), and $\text{Rs. } 1{,}114\text{ crore}$ (FY2030).
> - **Valuation Parameters (held identical to Week 8):** $\text{WACC} = 12.7\%$, long-run perpetuity growth rate $g = 5.0\%$, FY2025 Net Debt $= \text{Rs. } 1{,}600\text{ crore}$ ($\text{Rs. } 2{,}000\text{ crore}$ borrowings minus $\text{Rs. } 400\text{ crore}$ cash), Shares Outstanding $= 50\text{ crore}$, Current Market Price $= \text{Rs. } 160\text{ per share}$, Week 8 Simplified DCF Value $= \text{Rs. } 224\text{ per share}$.
> - **Given Present Value Outputs:** $\text{PV}(\text{Explicit 5-Year FCFF}) = \text{Rs. } 2{,}798\text{ crore}$; $\text{TV}_{2030} = \text{Rs. } 15{,}084\text{ crore}$; $\text{PV}(\text{TV}_{2030}) = \text{Rs. } 8{,}352\text{ crore}$.
>
> 1. Derive FY2026 $FCFF$ step by step and explain why it is $\text{Rs. } 288\text{ crore}$ lower than Week 8's projection ($\text{Rs. } 833\text{ crore}$).
> 2. Compute NovaTech's revised Enterprise Value, Equity Value, and Intrinsic Value per Share.
> 3. Interpret the **three-way verdict** comparing the market price, Week 8 DCF, and Week 10 linked DCF.

**Solution:**
**1. Step-by-Step FY2026 $FCFF$ Derivation:**
Starting from operating profit ($\text{EBIT}$) and adjusting for tax, non-cash depreciation, and reinvestment outflows:

$$
\begin{aligned}
\text{NOPAT}_{2026} &= 1{,}472.32 \times (1 - 0.25) = \text{Rs. } 1{,}104.24\text{ crore} \approx \text{Rs. } 1{,}104\text{ crore} \\
\text{Gross Operating Cash Flow} &= 1{,}104.24 + 332.00 = \text{Rs. } 1{,}436.24\text{ crore} \approx \text{Rs. } 1{,}436\text{ crore} \\
\text{FCFF}_{2026} &= 1{,}436.24 - 779.20 - 112.19 = \text{Rs. } 544.85\text{ crore} \approx \text{Rs. } 545\text{ crore}
\end{aligned}
$$

Across the full five-year horizon, $FCFF$ expands steadily as operating profits grow and growth-driven $CapEx$ tapers:

| Year | FY2026 | FY2027 | FY2028 | FY2029 | FY2030 |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **$FCFF$ (Rs. crore)** | $545$ | $673$ | $796$ | $962$ | $1{,}114$ |

Why is FY2026 $FCFF$ ($\text{Rs. } 545\text{ crore}$) $\text{Rs. } 288\text{ crore}$ lower than Week 8's simplified projection of $\text{Rs. } 833\text{ crore}$? Almost the entire gap stems from realistic capital expenditure: Week 8 assumed only $\text{Rs. } 488\text{ crore}$ of $CapEx$, whereas our turnover-linked schedule requires $\text{Rs. } 779\text{ crore}$ ($\text{Rs. } 291\text{ crore}$ higher reinvestment). Lower $FCFF$ is not bad news about NovaTech—it is honest, defensible modelling!

**2. DCF Valuation and Equity Bridge:**
Combining the present values of explicit cash flows and terminal value (with $\text{WACC} = 12.7\%$ and $g = 5.0\%$ held constant from Week 8):

$$
\begin{aligned}
\text{Enterprise Value} &= \text{PV}(\text{Explicit FCFF}) + \text{PV}(\text{TV}_{2030}) \\
&= 2{,}798 + 8{,}352 = \text{Rs. } 11{,}150\text{ crore} \\
\text{Equity Value} &= \text{EV} - \text{Net Debt} = 11{,}150 - 1{,}600 = \text{Rs. } 9{,}550\text{ crore} \\
\text{Intrinsic Value per Share} &= \frac{9{,}550\text{ crore}}{50\text{ crore shares}} = \text{Rs. } 191\text{ per share}
\end{aligned}
$$

**3. The Three-Way Verdict:**

| Valuation Benchmark | Price / Value per Share | Premium vs. Market | Interpretation |
| :--- | :---: | :---: | :--- |
| **Current Market Price** | $\text{Rs. } 160$ | — | Market's baseline consensus |
| **Week 8 Simplified DCF** | $\text{Rs. } 224$ | $+40\%$ | Inflated by flat $CapEx$ and impossible $24.9\%$ $ROIC$ |
| **Week 10 Linked Driver DCF** | **$\text{Rs. } 191$** | **$+19\%$** | Grounded, reality-tested intrinsic value |

Incorporating realistic $CapEx$ cuts the valuation gap to the market in half—explaining over half of investors' scepticism and confirming that the market was rightly discounting an impossible $ROIC$ spike. Yet even after stripping out unearned optimism, NovaTech still trades at a $19\%$ discount to its defensible intrinsic value of $\text{Rs. } 191$ per share. $\blacksquare$

## Four Valuation Discipline Rules

Notice how clean our Week 8 vs. Week 10 comparison was! That clarity came from following **four strict rules of modelling discipline**:

1. **Audit Before Valuing:** Never pass cash flows into a DCF engine until all three integrity tiers (balance check, cash tie-out, ratio sanity check) pass.
2. **Isolate Operational Changes (*Ceteris Paribus*):** When upgrading an operational model, hold discount rates ($WACC$) and terminal growth ($g$) constant. Changing operational drivers and valuation parameters simultaneously makes it impossible to tell which factor moved the share price.
3. **Rigour, Not Weakness:** A lower intrinsic valuation after linking statements reflects stronger modelling discipline, not a weaker underlying company.
4. **Dividend Policy Invariance of Enterprise Value:** Changing a company's dividend payout ratio changes cash balances and equity retention, **never** unlevered $FCFF$ or Enterprise Value. Operating value depends on how much cash the business generates after reinvestment—not how it splits distributions between retained cash and dividends.

---

# 10.5 Live Practice Walkthrough: Scratch-Built Three-Statement Model and Valuation Synthesis

In the live review session, we zoomed out to connect all valuation pillars taught across the course—intrinsic and relative valuation—and then built a complete, linked three-statement model and DCF valuation **from scratch in Excel** for an early-stage private business, including live debugging of balance sheet discrepancies and real-world Indian CAPM/WACC sourcing.

## Synthesis of Valuation Frameworks (Intrinsic vs. Relative)

Every equity valuation framework falls into one of two broad families:

1. **Intrinsic Valuation (Cash-Flow Based):** Traces directly back to capital budgeting—discounting future cash flows back to present value at an appropriate risk-adjusted cost of capital:
   - **Discounted Cash Flow (DCF):** Values either the entire firm using Unlevered Free Cash Flow to the Firm ($FCFF$, discounted at $WACC$) or equity holders directly using Free Cash Flow to Equity ($FCFE$, discounted at cost of equity $k_e$), combining an explicit 5-year forecast with a Terminal Value capturing cash flows beyond Year 5.
   - **Dividend Discount Models (DDM):** Values equity from investor cash distributions:
     - *Finite-Horizon DDM:* Discounts expected dividends plus an estimated terminal share price $P_n$ (practical limitation: predicting exact share price $P_2$ years out is notoriously hard).
     - *Preferred Share Perpetuity:* For a constant perpetual dividend $D$ and required preferred yield $r_p$, $P_0 = \frac{D}{r_p}$.
     - *Gordon Growth Model (Constant-Growth Equity):* When equity dividends grow at a steady perpetual rate $g < k_e$:
       $$
       P_0 = \frac{D_0 (1 + g)}{k_e - g} = \frac{D_1}{k_e - g}
       $$
2. **Relative Valuation (Comparable Multiples):** Estimates a company's value by benchmarking it against similar businesses using standardized valuation multiples:
   - **Trading Comparables:** Compares public peers in the same industry (for example, benchmarking Maruti Suzuki against Tata Motors, Hyundai, and Mahindra & Mahindra) using ratios such as $P/\text{Revenue}$, $P/E$, $P/B$, and $\text{EV}/\text{EBITDA}$.
   - **Precedent Transactions:** Uses valuation multiples observed in private funding rounds or mergers and acquisitions (M&A)—especially valuable when valuing unlisted private companies without public share prices.

> [!example] Example: Triangulating Enterprise Value Using EV/EBITDA Multiples
> Suppose a comparable peer in the same industry has an Equity Value of $\text{Rs. } 5{,}000\text{ crore}$, Total Debt of $\text{Rs. } 2{,}500\text{ crore}$ (ignoring cash for simplicity), and $\text{EBITDA}$ of $\text{Rs. } 250\text{ crore}$.
> 1. Compute the peer's $\text{EV}/\text{EBITDA}$ multiple.
> 2. Apply this multiple to a target company generating $\text{EBITDA}$ of $\text{Rs. } 333.33\text{ crore}$ to estimate its implied Enterprise Value, and explain how analysts synthesize multiple ratios into a final valuation estimate.

**Solution:**
First, calculate the peer's Enterprise Value and $\text{EV}/\text{EBITDA}$ multiple:

$$
\begin{aligned}
\text{EV}_{\text{peer}} &= \text{Equity Value} + \text{Debt} = 5{,}000 + 2{,}500 = \text{Rs. } 7{,}500\text{ crore} \\
\frac{\text{EV}}{\text{EBITDA}} &= \frac{7{,}500}{250} = 30\times
\end{aligned}
$$

Applying this $30\times$ industry multiple to our target company's $\text{EBITDA}$ of $\text{Rs. } 333.33\text{ crore}$ gives an implied Enterprise Value of:

$$
\text{EV}_{\text{target}} = 30 \times 333.33 \approx \text{Rs. } 10{,}000\text{ crore}
$$

In practice, analysts never rely on a single ratio in isolation: they compute peer averages across several multiples—$P/\text{Revenue}$, $P/E$ (on PAT), $P/B$ (on book value), and $\text{EV}/\text{EBITDA}$—apply each average multiple to the target's own metric, and average or triangulate the resulting valuations to establish a balanced value range. $\blacksquare$

## Building an Integrated Model and DCF Valuation from Scratch

When constructing a Cash Flow Statement from an Income Statement from scratch, two practical diagnostic rules prevent nearly all sign and classification mistakes:

1. **The Two-Question Operating Cash Test:** Starting from Profit After Tax ($\text{PAT}$), test every Income Statement line item above $\text{PAT}$ by asking: *(a) Is it non-cash?* and *(b) Is it non-operating?*
   - **COGS, SG&A, and Taxes:** Operational *and* paid in cash $\implies$ **no adjustment**.
   - **Interest Expense:** Paid in cash, but **financing** in nature (a transaction with capital providers) $\implies$ **add back** in $\text{CFO}$ (and show as a financing outflow in $\text{CFF}$).
   - **Depreciation & Amortization:** **Non-cash** expense allocating an upfront capital purchase over its useful life (for example, buying a $\text{Rs. } 1\text{ lakh}$ phone used for 3 years records $\text{Rs. } 33{,}333/\text{year}$ in depreciation even though the entire $\text{Rs. } 1\text{ lakh}$ cash left upfront) $\implies$ **add back** in $\text{CFO}$.
2. **The Working Capital Cash-Flow Sign Convention:** Always display cash **inflows as positive ($+$)** and cash **outflows as negative ($-$)**:
   - An **increase in a current asset** (Accounts Receivable or Inventory) means more cash is tied up $\implies$ **negative (outflow)**: $-(\text{Current}_t - \text{Current}_{t-1})$.
   - An **increase in a current liability** (Accounts Payable) means vendors are financing us longer $\implies$ **positive (inflow)**: $+(\text{Current}_t - \text{Current}_{t-1})$.

For the DCF discount rate ($WACC$), equity cost is derived via the **Capital Asset Pricing Model (CAPM)**:

$$
k_e = R_f + \beta \times \text{ERP}
$$

where $R_f$ is the risk-free rate (India's 10-year Government Bond yield), $\beta$ measures the stock's sensitivity to a $1\%$ move in the broader market (such as the Nifty 50), and $\text{ERP}$ is the Equity Risk Premium—widely sourced in industry from **Prof. Aswath Damodaran's (NYU Stern)** country risk premium database.

Let us walk through the entire live scratch-built model and DCF valuation from the review session!

> [!example] Example: Scratch-Built Five-Year Three-Statement Model and DCF Valuation (Private Business Case)
> An early-stage private company is founded in FY2024 with an equity raise of $\text{Rs. } 10{,}00{,}000$ (Opening Cash $= 0 \to$ FY2024 Closing Cash $= \text{Rs. } 10{,}00{,}000$, Share Capital $= \text{Rs. } 10{,}00{,}000$, zero debt, $0\%$ dividend payout).
> - **Operating Assumptions (FY2025 Base, FY2026–FY2030 Forecast):**
>   - FY2025 Revenue $= \text{Rs. } 10{,}00{,}000$, growing $10\%$ annually through FY2030.
>   - $\text{COGS} = 55\%$ of revenue; $\text{SG\&A} = \text{Rs. } 2{,}50{,}000$ in FY2025, growing $8\%$ annually.
>   - FY2025 Fixed Asset Purchases: Building $= \text{Rs. } 4{,}50{,}000$ and Furniture $= \text{Rs. } 3{,}00{,}000$ (total $CapEx = \text{Rs. } 7{,}50{,}000$ in FY2025; zero $CapEx$ in FY2026–FY2030). Annual straight-line Depreciation $= \text{Rs. } 50{,}000$ ($\text{Rs. } 25{,}000$ each on Building and Furniture) starting FY2025.
>   - Interest $= 0$ (no debt); Corporate Tax Rate $= 30\%$.
> - **Working Capital Schedule:**
>   - FY2025 Inventory $= \text{Rs. } 1{,}00{,}000$ (compute implied $\text{DIO}$ on FY2025 $\text{COGS}$ and hold constant); $\text{DSO} = 30\text{ days}$ (on revenue); $\text{DPO} = 60\text{ days}$ (on $\text{COGS}$).
> - **DCF & CAPM Inputs (India Market Data):**
>   - 10-year Indian Government Bond yield $R_f = 7.19\%$; Private company $\beta = 1.25$; Prof. Aswath Damodaran India $\text{ERP} = 7.08\%$; Debt weight $= 0\%$, Equity weight $= 100\%$; Long-term terminal growth rate $g = 5.0\%$.
>   - Given Valuation Outputs: FY2030 $FCFF \approx \text{Rs. } 2{,}51{,}000$; $\text{Enterprise Value} = \text{Rs. } 11{,}90{,}703$; FY2025 Closing Cash $= \text{Rs. } 3{,}13{,}219$ ($\approx \text{Rs. } 3{,}13{,}000$).
>
> 1. Compute FY2025 and FY2030 Income Statement lines through $\text{PAT}$ and verify operating leverage.
> 2. Compute FY2025 implied Inventory Days ($\text{DIO}$) and the FY2026 working capital cash flow impacts ($\Delta \text{AR}$, $\Delta \text{Inventory}$, $\Delta \text{AP}$).
> 3. Identify the two balance sheet debugging errors caught when wiring the live model and explain how fixing them achieves zero balance check.
> 4. Compute $k_e$, $WACC$, and the Equity Value of the business (explaining why $\text{FCFF} = \text{CFO} - \text{CapEx}$ is exact for this company).

**Solution:**
**1. Income Statement (FY2025 vs. FY2030):**
- **FY2025:**
  - $\text{Revenue} = \text{Rs. } 10{,}00{,}000$; $\text{COGS } (55\%) = \text{Rs. } 5{,}50{,}000$; $\text{Gross Profit} = \text{Rs. } 4{,}50{,}000$.
  - $\text{SG\&A} = \text{Rs. } 2{,}50{,}000 \implies \text{EBITDA} = 4{,}50{,}000 - 2{,}50{,}000 = \text{Rs. } 2{,}00{,}000$ ($20.0\%$ margin).
  - $\text{EBIT} = 2{,}00{,}000 - 50{,}000 = \text{Rs. } 1{,}50{,}000$; $\text{PBT} = \text{Rs. } 1{,}50{,}000$ (zero interest).
  - $\text{PAT} = 1{,}50{,}000 \times (1 - 0.30) = \text{Rs. } 1{,}05{,}000$.
- **FY2030 (after 5 years of $10\%$ revenue growth and $8\%$ SG\&A growth):**
  - $\text{Revenue} = 10{,}00{,}000 \times 1.10^5 = \text{Rs. } 16{,}10{,}510$; $\text{Gross Profit } (45\%) = \text{Rs. } 7{,}24{,}730$.
  - $\text{SG\&A} = 2{,}50{,}000 \times 1.08^5 = \text{Rs. } 3{,}67{,}332$.
  - $\text{EBITDA} = 7{,}24{,}730 - 3{,}67{,}332 = \text{Rs. } 3{,}57{,}398$ ($22.2\%$ margin—positive operating leverage since $10\% > 8\%$!).
  - $\text{EBIT} = 3{,}57{,}398 - 50{,}000 = \text{Rs. } 3{,}07{,}398$.
  - $\text{PAT} = 3{,}07{,}398 \times 0.70 = \text{Rs. } 2{,}15{,}178$.
  - Because $100\%$ of profits are retained (zero dividends), cumulative retained earnings across FY2025–FY2030 grow to $\text{Rs. } 9{,}36{,}630$.

**2. Working Capital Days and FY2026 Cash Impacts:**
First, extract FY2025 Inventory Days ($\text{DIO}$):

$$
\text{DIO} = \frac{\text{Inventory}_{2025}}{\text{COGS}_{2025}} \times 365 = \frac{1{,}00{,}000}{5{,}50{,}000} \times 365 = 66.36 \approx 66\text{ days}
$$

Now compare FY2025 balances against FY2026 balances ($\text{Revenue}_{2026} = \text{Rs. } 11{,}00{,}000$, $\text{COGS}_{2026} = \text{Rs. } 6{,}05{,}000$):
- **Accounts Receivable ($\text{DSO} = 30\text{ days}$):** Rises from $\frac{30 \times 10{,}00{,}000}{365} = \text{Rs. } 82{,}192$ to $\frac{30 \times 11{,}00{,}000}{365} = \text{Rs. } 90{,}411 \implies$ increase of $\text{Rs. } 8{,}219 \implies$ **cash outflow of $-\text{Rs. } 8{,}219$**.
- **Inventory (constant $\text{DIO}$):** Rises $10\%$ with $\text{COGS}$ from $\text{Rs. } 1{,}00{,}000$ to $\text{Rs. } 1{,}10{,}000 \implies$ increase of $\text{Rs. } 10{,}000 \implies$ **cash outflow of $-\text{Rs. } 10{,}000$**.
- **Accounts Payable ($\text{DPO} = 60\text{ days}$):** Rises from $\frac{60 \times 5{,}50{,}000}{365} = \text{Rs. } 90{,}411$ to $\frac{60 \times 6{,}05{,}000}{365} = \text{Rs. } 99{,}452 \implies$ increase of $\text{Rs. } 9{,}041 \implies$ **cash inflow of $+\text{Rs. } 9{,}041$**.

**3. Live Model Debugging Insights:**
When running the Balance Sheet Check (`Total Assets - Total L&E`) live, two classic mistakes surfaced and were immediately exposed by non-zero check values:
- *Omitted Base-Year Working Capital Flows:* Initially leaving FY2025 working capital changes out of FY2025 $\text{CFO}$ left a mismatch between closing cash and balance sheet working capital accounts.
- *Undepreciated Fixed Assets on the Balance Sheet:* Adding back $\text{Rs. } 50{,}000$ depreciation in $\text{CFO}$ without subtracting $\text{Rs. } 50{,}000$ annually from Net Fixed Assets (Building and Furniture) produced a recurring $\text{Rs. } 50{,}000$ annual imbalance. Deducting depreciation from net fixed assets every year (including FY2025 when the assets were acquired) drove the balance check to exact zero in every period!

**4. CAPM, WACC, and DCF Equity Bridge:**
Because this company carries **zero debt**, interest expense is zero, so $\text{PAT} = \text{NOPAT}$ and $\text{CFO} - \text{CapEx}$ equals exact unlevered $FCFF$ ($\text{NOPAT} + \text{D\&A} - \Delta \text{NWC} - \text{CapEx}$). Computing cost of equity via CAPM:

$$
k_e = R_f + \beta \times \text{ERP} = 7.19\% + 1.25 \times 7.08\% = 7.19\% + 8.85\% = 16.04\%
$$

With $0\%$ debt weight and $100\%$ equity weight, $\text{WACC} = 16.04\%$. Discounting FY2026–FY2030 $FCFF$ (each via $\frac{\text{FCFF}_t}{(1.1604)^t}$) and the Gordon Growth terminal value $\text{TV}_5 = \frac{\text{FCFF}_5 (1.05)}{0.1604 - 0.05}$ discounted by $(1.1604)^5$ yields $\text{Enterprise Value} = \text{Rs. } 11{,}90{,}703$. Finally, bridging from Enterprise Value to Equity Value by **adding back Cash** and **subtracting Debt**:

$$
\text{Equity Value} = \text{EV} + \text{Cash} - \text{Debt} = 11{,}90{,}703 + 3{,}13{,}219 - 0 = \text{Rs. } 15{,}03{,}922
$$

Thus, the estimated equity value of the private business today is $\text{Rs. } 15{,}03{,}922$. $\blacksquare$

## Financial Models vs. AI/Simulation Frameworks and Sensitivity Preview

During Q&A, an insightful cross-disciplinary question arose: *how do deterministic financial models relate to machine learning or AI models?* The distinction is fundamental:

- **Deterministic Accounting Core:** Financial models are governed by exact, immutable accounting identities (working capital schedules, double-entry balance equations, cash flow bridges). Those formulas never "learn" or drift—they enforce domain-truth consistency.
- **Handling Uncertainty:** Rather than replacing accounting logic with black-box predictors, financial analysts test parameter uncertainty on top of the deterministic engine through **Sensitivity Analysis** (e.g., testing how Enterprise Value changes if $WACC$ moves from $16\%$ to $15\%$, or if revenue growth and cost efficiency shift) and **Monte Carlo Simulation** (running thousands of randomized trials across uncertain revenue and cost parameters to map out a full probability distribution of outcomes—a bridge straight into Week 11!).

---

# 10.6 Experiential Learning Lab: NovaTech Five-Year Linked Model in Excel

To cement these principles hands-on, the Week 10 Experiential Learning Lab (`AFA1_Week10_Lab_Data.xlsx`) tasks you with building NovaTech Ltd's complete five-year linked model (FY2026–FY2030, anchored on FY2025 actuals) in Microsoft Excel.

## Workbook Architecture, Colour Legend, and Sign Conventions

The workbook separates data from logic across three clean tabs:
1. **`ReadMe`:** States the case brief, cell colour legend, modelling conventions, and the three core conceptual ideas the lab is designed to prove.
2. **`NovaTech Data`:** Read-only inputs tab containing FY2023–FY2025 historical statements, the FY2025 closing balance sheet ($\text{Total Assets} = \text{Rs. } 6{,}400\text{ crore}$), and all FY2026–FY2030 forecast assumptions alongside their explicit historical anchors.
3. **`Model`:** Four vertically stacked linked sections—**Part A** (Income Statement), **Part B** (Balance Sheet), **Part C** (Cash Flow Statement), and **Part D** (Free Cash Flow to the Firm, linking back to Week 8)—followed by the **Cash Check and Payout Test**.

The sheet enforces an intuitive **visual colour legend**:
- **Grey cells:** FY2025 historical actuals.
- **Blue cells (FY2026 column):** Fully worked reference formulas to inspect and copy across to FY2030.
- **Yellow cells (FY2027–FY2030 & test outputs):** Student formula cells to complete.
- **Orange cell (`B4`):** Interactive **Dividend Payout Ratio** switch (default $55\%$; changed temporarily to $63\%$ during the payout stress test).

> [!note] Negative-Deduction Sign Convention and Floating-Point Rounding in Excel
> In the lab workbook, **all deductions are stored as negative numbers** (displayed in brackets): COGS, Variable OPEX, Fixed OPEX, Depreciation, Interest, Tax, $\Delta \text{NWC}$ cash outflows, $CapEx$, and Dividends. This makes subtotals clean additions (`=C15+C16` or `=SUM(...)`), but watch the signs carefully when referencing negative cells!
> - Because COGS (`C11`) is negative, Inventory and Payables negate it back to positive: `=-C11*'NovaTech Data'!B35/365`.
> - Because Depreciation (`C16`) is negative, adding it back in $\text{CFO}$ uses `=-C16`, and linked $CapEx$ outflow uses `=-(C26-B26-C16)` (subtracting negative depreciation *adds* positive replacement $CapEx$!).
> - Because Dividends (`C48`) are already negative, Equity roll-forward adds directly: `=B36+C21+C48`.
> - Finally, the Balance Sheet Check uses `=ROUND(B31-B37, 6)` so microscopic binary floating-point residuals (like $10^{-12}$) never trigger false alarms.

## Complete FY2026 Worked Formula Pattern and Core Lab Insights

The table below summarizes the key Excel formula architecture from the worked FY2026 column (`Column C`, with FY2025 actuals in `Column B` and `NovaTech Data` assumptions in `Column B`):

| Model Part | Line Item | FY2026 Excel Formula (`Col C`) | FY2026 Value (Rs. cr.) |
| :--- | :--- | :--- | :---: |
| **Part A (IS)** | Revenue (`C10`) | `=C8*C9/100` | $8{,}894.40$ |
| **Part A (IS)** | Depreciation (`C16`) | `=-B26*'NovaTech Data'!B34` | $-332.00$ |
| **Part A (IS)** | Interest (`C18`) | `=-B34*'NovaTech Data'!B40` | $-200.00$ |
| **Part A (IS)** | Net Profit (`C21`) | `=C19+C20` | $954.24$ |
| **Part B (BS)** | Fixed Assets (`C26`) | `=C10/'NovaTech Data'!B33` | $4{,}447.20$ |
| **Part B (BS)** | Inventory (`C27`) | `=-C11*'NovaTech Data'!B35/365` | $997.88$ |
| **Part B (BS)** | Cash (`C30`) | `=C53` *(links from CFS)* | $270.01$ |
| **Part B (BS)** | Shareholders' Equity (`C36`) | `=B36+C21+C48` | $3{,}629.41$ |
| **Part B (BS)** | Balance Check (`C38`) | `=ROUND(C31-C37,6)` | $0$ |
| **Part C (CFS)** | Less: Increase in NWC (`C45`) | `=-(C39-B39)` | $-112.19$ |
| **Part C (CFS)** | CapEx (`C47`) | `=-(C26-B26-C16)` | $-779.20$ |
| **Part C (CFS)** | Dividends Paid (`C48`) | `=-C21*$B$4` | $-524.83$ |
| **Part C (CFS)** | Closing Cash (`C53`) | `=C52+C51` | $270.01$ |
| **Part D (FCFF)** | NOPAT (`C59`) | `=C57+C58` | $1{,}104.24$ |
| **Part D (FCFF)** | **FCFF (`C63`)** | `=SUM(C59:C62)` | **$544.85$** |

Completing the lab and executing the **Payout Test** (switching orange cell `B4` from $55\%$ to the FY2025 historical payout of $63\%$, recording the lowest closing cash, first negative cash year, and FY2030 $FCFF$, then resetting `B4` back to $55\%$) proves three foundational financial modelling truths:

> [!summary] Three Core Takeaways of the Week 10 Lab
> 1. **Reinvestment Follows Growth:** Both $CapEx$ (via fixed asset turnover) and working capital (via operating days) rise automatically to support the sales growth they fund.
> 2. **Cash Balances the System:** Closing cash derived on the Cash Flow Statement links back to the Balance Sheet, and the Balance Check row immediately proves whether every cross-statement bridge is intact.
> 3. **Dividend Policy Moves Cash, Never FCFF:** Raising the payout ratio from $55\%$ to $63\%$ drives NovaTech's closing cash negative for the first time in **FY2028** (reaching a low of $-\text{Rs. } 70\text{ crore}$), yet leaves FY2030 **$FCFF$ ($\text{Rs. } 1{,}114\text{ crore}$)** completely unchanged—confirming that dividend policy is a financing choice that affects liquidity, not unlevered enterprise value.

---

# Skeleton Index

## 10.1 Architecture of an Integrated Financial Model

### The Silent Failure of Unlinked Spreadsheets
**Unlinked Models and Unearned ROIC Drift**
- Explain the core cause of silent failures in standalone, unlinked financial spreadsheets and analyze how they affect projected $ROIC$ and valuation reliability.
- **Worked Example — Exposing Silent ROIC Drift in NovaTech's 10-Year Projection:** Consider an illustrative 10-year projection for NovaTech from FY2021 to FY2030 with the following baseline assumptions: FY2021 Revenue $= \$1{,}000\text{ million}$, $\text{NOPAT} = \$200\text{ million}$ (constant $20\%$ NOPAT margin), $CapEx = \$55\text{ million}$ ($5.5\%$ of revenue), and Invested Capital $= \$1{,}000\text{ million}$ (baseline $ROIC = 20.0\%$). Under the forecast assumptions, annual revenue growth accelerates from $8\%$ up to $11\%$ terminal growth, operating margins stay constant, and $CapEx$ is held flat at $5.5\%$ of revenue. By FY2030, revenue reaches $\$2{,}158\text{ million}$, $\text{NOPAT}$ expands to $\$432\text{ million}$, and Invested Capital rises to only $\$1{,}735\text{ million}$. (1) Calculate NovaTech's implied FY2030 $ROIC$ under the flat $5.5\%$ $CapEx$ assumption and explain why this signals a modelling failure. (2) Explain how an integrated model exposes and resolves this distortion when the $CapEx$ input is adjusted to $7.5\%$ of revenue.

### Core Structural Building Blocks (Inputs, Calculations, Outputs)
**Three-Block Architecture and Dynamic Loop**
- Define the three structural building blocks of an integrated financial model, state the governing rule of each block, and explain the Single Source of Truth (SSOT) principle.
- Trace how modifying a single assumption parameter propagates through the automated dynamic loop of an integrated model.

### The Five Structural Layout Rules
**Structural Layout Standards**
- State and justify each of the five structural layout rules required for reliable financial models.
- Specify the standard visual colour-coding conventions used to distinguish hard-coded inputs, same-sheet formulas, and cross-sheet links.

### The Five-Sheet Integrated Model Blueprint and Tool Independence
**Five-Sheet Architecture and Tool Comparison**
- Outline the role and left-to-right data flow of each sheet in the five-sheet integrated financial model blueprint.
- Compare legacy unlinked spreadsheets against disciplined integrated architectures across statement linkages, assumption management, error detection, and scenario testing.
- Map the three architectural blocks of an integrated model between Microsoft Excel and Python to demonstrate tool independence.

## 10.2 Driver-Based Revenue and Cost Forecasting

### Why Drivers Beat Aggregate Percentages
**Aggregate vs. Driver Decomposition**
- Contrast an aggregate top-line revenue growth forecast against a volume-and-price driver breakdown in terms of operational auditability and cost planning.
- Identify the three real-world commercial constraints that leadership can test when revenue growth is decomposed into volume and price drivers.

### Revenue Decomposition and Indian Unit Scaling
**Revenue Scaling and Growth Identity**
- State the driver-based revenue formula converting unit volume in lakhs and average selling price in rupees into $\text{Rs. crore}$, and derive the conversion factor.
- Derive the exact multiplicative revenue growth identity in terms of volume growth $g_{\text{vol}}$ and price growth $g_{\text{price}}$, and compare it with the additive approximation.
- **Worked Example — Driver-Based Revenue and Material Cost Forecast for Maruti Suzuki:** In the current base year, Maruti Suzuki sells $20\text{ lakh}$ cars at an average selling price of $\text{Rs. } 7\text{ lakh}$ ($\text{Rs. } 7{,}00{,}000$) per car. For the upcoming forecast year, management projects $+5\%$ unit volume growth, $+3\%$ average selling price growth, and material costs anchored historically at $70\%$ of revenue. Compute base-year revenue, forecasted unit volume, forecasted average selling price, forecasted revenue (in $\text{Rs. crore}$), exact vs. approximate revenue growth, and forecasted material costs.

### Cost Behaviour, Fixed Cost Compounding, and Operating Leverage
**Variable vs. Fixed Costs and Operating Leverage**
- Distinguish variable operating costs from fixed operating costs in terms of short-term volume sensitivity and long-term forecasting mechanics.
- State the formulas for compounding fixed operating costs over time and calculating $\text{EBITDA}$.
- Define operating leverage and analyze the conditions under which $\text{EBITDA}$ margin expands versus compresses as a market matures.
- **Worked Example — NovaTech FY2026–FY2030 Operating Forecast and Operating Leverage:** From NovaTech's FY2023–FY2025 historical performance, FY2025 actuals are: Units sold $= 40\text{ lakh}$, Average Selling Price $= \text{Rs. } 20{,}000$, Revenue $= \text{Rs. } 8{,}000\text{ crore}$, Fixed operating costs $= \text{Rs. } 800\text{ crore}$, EBITDA $= \text{Rs. } 1{,}600\text{ crore}$ ($20.0\%$ EBITDA margin). Historical cost anchors are $\text{COGS} = 65\%$ of revenue and Variable operating costs $= 5\%$ of revenue. Forecast drivers (FY2026–FY2030) are: unit volume growth of $9\%$ (FY2026), $8\%$ (FY2027), $7\%$ (FY2028), $5\%$ (FY2029), and $3\%$ (FY2030); steady price growth of $2\%$ annually; and fixed operating cost growth of $8\%$ annually. (1) Compute NovaTech's complete FY2026 income lines through EBITDA and EBITDA margin step by step. (2) Explain why EBITDA margin expands in FY2026–FY2028 and why it eases back by FY2030.

### Forecasting Pitfalls and Systematic Workflow
**Pitfalls and Six-Step Framework**
- Identify the four major operational forecasting pitfalls professional analysts must avoid.
- Outline the six-step systematic operational forecasting workflow.

## 10.3 Dynamically Linking the Three Financial Statements

### Why Accounting Profit Alone Cannot Guide Liquidity Decisions
**Accrual vs. Cash Disconnect**
- Explain why strong reported Net Profit on an accrual-basis Income Statement cannot determine whether a firm can simultaneously fund dividends and capital expansion without draining cash or borrowing.

### The Five Core Cross-Statement Linkages
**Closing the Three-Statement Loop**
- Trace each of the five structural linkages connecting the Income Statement, Balance Sheet, and Cash Flow Statement.
- State the equity roll-forward equation and the closing cash balancing equation.

### Supporting Operational Schedules and Circularity Prevention
**Fixed Asset, Working Capital, and Interest Schedules**
- Derive the formulas for closing fixed assets, annual depreciation, and total linked $CapEx$ from Fixed Asset Turnover ($\text{FAT}$) and opening-asset depreciation rate $d$, identifying the two economic components of total $CapEx$.
- State the operating-days formulas for Inventory, Receivables, Payables, Net Working Capital ($\text{NWC}$), and $\Delta \text{NWC}$.
- Explain how calculating interest expense on closing debt triggers a circular reference loop in spreadsheets, and state the standard modelling convention used to prevent it.
- **Worked Example — Constructing NovaTech's Linked FY2026 Financial Statements and Multi-Year Cash Runway:** Continuing NovaTech's FY2026 forecast ($\text{Revenue} = \text{Rs. } 8{,}894.4\text{ crore}$, $\text{COGS} = \text{Rs. } 5{,}781.36\text{ crore}$, $\text{EBITDA} = \text{Rs. } 1{,}804.32\text{ crore}$), use the FY2025 closing balance sheet ($\text{Rs. crore}$): Fixed Assets $= 4{,}000$; Inventory $= 900$; Receivables $= 800$; Other Current Assets $= 300$; Cash $= 400$ ($\text{Total Assets} = 6{,}400$); Payables $= 700$; Other Current Liabilities $= 400$; Total Borrowings $= 2{,}000$ (held flat); Other Non-Current Liabilities $= 100$ (held flat); Shareholders' Equity $= 3{,}200$ ($\text{Total L\&E} = 6{,}400$); baseline $\text{NWC}_{2025} = 900$. FY2026 drivers: $\text{FAT} = 2.0\times$; Depreciation $= 8.3\%$ of opening fixed assets; $\text{DIO} = 63\text{ days}$; $\text{DSO} = 37\text{ days}$; $\text{DPO} = 49\text{ days}$; Other CA $= 3.75\%$ of revenue; Other CL $= 5.0\%$ of revenue; Interest rate $= 10\%$ on opening debt; Tax rate $= 25\%$; Dividend payout ratio $= 55\%$ of Net Profit. (1) Derive FY2026 Fixed Assets, Depreciation, and linked $CapEx$ (and compare linked $CapEx$ against a naive $5.5\%$ of revenue cap). (2) Derive FY2026 Net Working Capital and $\Delta \text{NWC}$. (3) Complete the FY2026 Income Statement (through Net Profit), Cash Flow Statement (through Closing Cash), and Balance Sheet check. (4) Evaluate what happens to closing cash if the board raises dividend payout to $65\%$, or if $11\%$ revenue growth continues indefinitely at a $55\%$ payout.

### Classic Linking Errors to Avoid
**Four Recurring Linking Mistakes**
- Identify and explain the exact accounting or structural damage caused by each of the four classic three-statement linking errors.

## 10.4 Model Integrity Auditing, FCFF Extraction, and Valuation

### The Three-Tier Integrity Audit Framework
**Verification Hierarchy**
- Explain why visual tidiness does not guarantee financial validity and why integrity checks must act as a firewall prior to DCF valuation.
- Define each tier of the three-tier model integrity hierarchy, state the exact mathematical checks for Tiers 1 and 2, and explain what failure in each tier diagnoses.
- **Worked Example — Auditing NovaTech's Five-Year Linked Model (Mechanical, Cash Stress Test, and Ratio Checks):** Using NovaTech's complete five-year linked model (FY2026–FY2030 with fading unit growth $9\% \to 8\% \to 7\% \to 5\% \to 3\%$, $2\%$ price growth, $8\%$ fixed cost growth, $\text{FAT} = 2.0\times$, $d = 8.3\%$, and constant debt of $\text{Rs. } 2{,}000\text{ crore}$), historical benchmarks (FY2023–FY2025) are $ROIC \in [20.0\%, 21.0\%]$, $\text{EBIT}$ margin $\approx 16.0\%$, and $\text{FAT} \in [1.87\times, 2.0\times]$. Under the Week 8 simplified model, $ROIC$ rose from $20.0\%$ to $24.9\%$ by FY2030, $\text{FAT}$ rose every year, and FY2026 $CapEx$ was $\text{Rs. } 488\text{ crore}$. Compare closing cash balances under NovaTech's historical $63\%$ dividend payout ratio versus a moderated $55\%$ payout ratio, audit the five-year model across all three integrity tiers, and explain what strategic boundary the cash check reveals.

### Extracting Free Cash Flow to the Firm (FCFF) and DCF Valuation
**FCFF Formula and Enterprise-to-Equity Bridge**
- Define unlevered Free Cash Flow to the Firm ($FCFF$) and state its complete formula starting from $\text{EBIT}$.
- State the formulas for Gordon Growth Terminal Value, Enterprise Value, Equity Value, and Intrinsic Value per Share.
- **Worked Example — NovaTech FY2026–FY2030 FCFF Extraction, Revised DCF Valuation, and Three-Way Verdict:** From NovaTech's audited five-year linked model, FY2026 inputs are $\text{EBIT} = \text{Rs. } 1{,}472.32\text{ crore}$, Tax rate $\tau = 25\%$, Depreciation $= \text{Rs. } 332\text{ crore}$, Linked $CapEx = \text{Rs. } 779.20\text{ crore}$, and $\Delta \text{NWC} = +\text{Rs. } 112.19\text{ crore}$. Audited $FCFF$ for FY2027–FY2030 are $\text{Rs. } 673\text{ crore}$, $\text{Rs. } 796\text{ crore}$, $\text{Rs. } 962\text{ crore}$, and $\text{Rs. } 1{,}114\text{ crore}$, respectively. Valuation parameters (held identical to Week 8) are $\text{WACC} = 12.7\%$, $g = 5.0\%$, FY2025 Net Debt $= \text{Rs. } 1{,}600\text{ crore}$ ($\text{Rs. } 2{,}000\text{ crore}$ debt minus $\text{Rs. } 400\text{ crore}$ cash), Shares Outstanding $= 50\text{ crore}$, Current Market Price $= \text{Rs. } 160/\text{share}$, and Week 8 Simplified DCF Value $= \text{Rs. } 224/\text{share}$. Given $\text{PV}(\text{Explicit 5-Year FCFF}) = \text{Rs. } 2{,}798\text{ crore}$, $\text{TV}_{2030} = \text{Rs. } 15{,}084\text{ crore}$, and $\text{PV}(\text{TV}_{2030}) = \text{Rs. } 8{,}352\text{ crore}$: (1) Derive FY2026 $FCFF$ step by step and explain why it differs from Week 8's projection ($\text{Rs. } 833\text{ crore}$). (2) Compute NovaTech's revised Enterprise Value, Equity Value, and Intrinsic Value per Share. (3) Interpret the three-way verdict comparing market price, Week 8 DCF, and Week 10 linked DCF.

### Four Valuation Discipline Rules
**Governance of Valuation Testing**
- State and justify the four discipline rules governing model auditing, parameter isolation, valuation revisions, and dividend policy invariance.

## 10.5 Live Practice Walkthrough: Scratch-Built Three-Statement Model and Valuation Synthesis

### Synthesis of Valuation Frameworks (Intrinsic vs. Relative)
**Intrinsic and Relative Valuation Overview**
- Compare intrinsic valuation approaches ($FCFF$/$FCFE$ DCF, finite-horizon DDM, preferred perpetuity, Gordon Growth Model) against relative valuation approaches (trading comparables and precedent transactions).
- **Worked Example — Triangulating Enterprise Value Using EV/EBITDA Multiples:** Suppose a comparable peer in the same industry has an Equity Value of $\text{Rs. } 5{,}000\text{ crore}$, Total Debt of $\text{Rs. } 2{,}500\text{ crore}$ (ignoring cash for simplicity), and $\text{EBITDA}$ of $\text{Rs. } 250\text{ crore}$. (1) Compute the peer's $\text{EV}/\text{EBITDA}$ multiple. (2) Apply this multiple to a target company generating $\text{EBITDA}$ of $\text{Rs. } 333.33\text{ crore}$ to estimate its implied Enterprise Value, and explain how analysts synthesize multiple ratios into a final valuation estimate.

### Building an Integrated Model and DCF Valuation from Scratch
**Cash Flow Classification, Sign Conventions, and CAPM/WACC Sourcing**
- State the two-question diagnostic test used to decide whether an Income Statement line item requires an adjustment when computing Cash Flow from Operations ($\text{CFO}$) starting from $\text{PAT}$, and classify COGS, SG&A, taxes, interest, and depreciation under this test.
- State the cash flow sign conventions for changes in current operating assets versus changes in current operating liabilities.
- State the CAPM formula for cost of equity $k_e$, define each component, and specify standard real-world Indian market data sources for $R_f$ and $\text{ERP}$.
- **Worked Example — Scratch-Built Five-Year Three-Statement Model and DCF Valuation (Private Business Case):** An early-stage private company is founded in FY2024 with an equity raise of $\text{Rs. } 10{,}00{,}000$ (Opening Cash $= 0 \to$ FY2024 Closing Cash $= \text{Rs. } 10{,}00{,}000$, Share Capital $= \text{Rs. } 10{,}00{,}000$, zero debt, $0\%$ dividend payout). Operating assumptions (FY2025 base, FY2026–FY2030 forecast): FY2025 Revenue $= \text{Rs. } 10{,}00{,}000$ growing $10\%$ annually; $\text{COGS} = 55\%$ of revenue; $\text{SG\&A} = \text{Rs. } 2{,}50{,}000$ in FY2025 growing $8\%$ annually; FY2025 fixed asset purchases of Building ($\text{Rs. } 4{,}50{,}000$) and Furniture ($\text{Rs. } 3{,}00{,}000$) with zero subsequent $CapEx$; annual straight-line depreciation $= \text{Rs. } 50{,}000$ starting FY2025; zero interest; tax rate $= 30\%$. Working capital schedule: FY2025 Inventory $= \text{Rs. } 1{,}00{,}000$ (hold implied $\text{DIO}$ constant), $\text{DSO} = 30\text{ days}$, $\text{DPO} = 60\text{ days}$. DCF/CAPM inputs: India 10-year G-Sec yield $R_f = 7.19\%$, $\beta = 1.25$, India $\text{ERP} = 7.08\%$, $0\%$ debt weight, $100\%$ equity weight, $g = 5.0\%$. Given FY2030 $FCFF \approx \text{Rs. } 2{,}51{,}000$, $\text{EV} = \text{Rs. } 11{,}90{,}703$, and FY2025 Closing Cash $= \text{Rs. } 3{,}13{,}219$: (1) Compute FY2025 and FY2030 Income Statement lines through $\text{PAT}$ and verify operating leverage. (2) Compute FY2025 implied $\text{DIO}$ and the FY2026 working capital cash flow impacts ($\Delta \text{AR}$, $\Delta \text{Inventory}$, $\Delta \text{AP}$). (3) Identify the two balance sheet debugging errors caught when wiring the live model and explain how fixing them achieves zero balance check. (4) Compute $k_e$, $WACC$, and the Equity Value of the business, and explain why $\text{FCFF} = \text{CFO} - \text{CapEx}$ holds exactly here.

### Financial Models vs. AI/Simulation Frameworks and Sensitivity Preview
**Deterministic Engines and Uncertainty Testing**
- Contrast deterministic three-statement financial models against machine learning/AI models, and explain the roles of Sensitivity Analysis and Monte Carlo simulation in testing forecast uncertainty.

## 10.6 Experiential Learning Lab: NovaTech Five-Year Linked Model in Excel

### Workbook Architecture, Colour Legend, and Sign Conventions
**Excel Lab Structure and Formula Idioms**
- Describe the tab structure, four sections of the `Model` sheet, and cell colour legend of the Week 10 Excel lab workbook.
- Explain how storing all deductions as negative numbers affects Excel formulas for Inventory/Payables, Depreciation add-back, linked $CapEx$, Equity roll-forward, and why the Balance Check wraps the difference in `ROUND(..., 6)`.

### Complete FY2026 Worked Formula Pattern and Core Lab Insights
**Payout Test and Three Core Lab Takeaways**
- Explain the design of the interactive Dividend Payout Test and evaluate the impact of changing the payout ratio on closing cash balances versus unlevered $FCFF$.
- State the three foundational financial modelling takeaways demonstrated by the Week 10 Experiential Learning Lab.
