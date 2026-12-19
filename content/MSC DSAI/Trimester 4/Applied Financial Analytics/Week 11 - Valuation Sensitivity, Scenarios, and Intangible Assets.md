# 11.1 Valuation Sensitivity Analysis: Tornado Charts and Two-Way Grids

Week 10's dynamically linked three-statement model produced an audited **Discounted Cash Flow (DCF)** estimate for **NovaTech Ltd.** (an **NSE-listed** consumer electronics manufacturer whose shares trade publicly on India's National Stock Exchange) of **Rs. 191 per share**. Across Weeks 8 and 9, alternative valuation frameworks placed NovaTech between **Rs. 163** and **Rs. 224 per share**, while live exchange trading sits at **Rs. 160 per share**. Because **intrinsic value** is conditioned on uncertain future assumptions, single point estimates conceal substantial forecast risk. Week 11 replaces point estimates with a structured uncertainty and intangible-valuation pipeline: local deterministic sensitivity testing (`11.1`), coherent multi-driver scenarios and Football Field synthesis (`11.2`), Monte Carlo probabilistic valuation (`11.3`), Relief from Royalty brand valuation (`11.4`), and Excel implementation (`11.5`)—preparing for Week 12's automated valuation engine and Buy/Hold/Sell dashboard.

A linked corporate DCF depends on over 20 uncertain forecast inputs—an expanding **"surface area of being wrong"**:
- **Demand and pricing:** **unit volume growth** and **selling price inflation**.
- **Operating costs:** **Cost of Goods Sold ($\text{COGS}$ %)** (direct production costs as a share of revenue; its complement $1 - \text{COGS\%}$ is **gross profit margin**) and **$\text{SG\&A}$ (Selling, General & Administrative) trends** (indirect marketing, sales, and corporate overhead).
- **Capital intensity and cash timing:** **fixed asset turnover** (revenue generated per rupee of net physical fixed assets), **Capital Expenditure ($\text{CAPEX}$)** schedules, and **working capital days**—**inventory days** (warehouse holding period), **receivables days** (customer collection period), and **payables days** (supplier payment period).
- **Macro and terminal anchors:** corporate **tax rates**, **discount rates**, and the **terminal growth rate**.

Before modeling correlated business scenarios or joint probability distributions, sensitivity analysis isolates which individual parameters drive the majority of valuation variance.

## Why Some Inputs Matter Far More Than Others

Because explicit financial statement forecasts rarely extend beyond 5 years, a standard DCF bundles all cash flows from Year 6 onward into a single **Terminal Value ($TV$)** via the **Gordon Growth** perpetuity formula. Since $TV$ typically accounts for $60\%$ to $80\%$ of total **Enterprise Value ($EV$)** (total economic value of core operations to debt and equity holders combined), parameters inside its denominator dominate model sensitivity.

> [!theorem] Numerator Linearity vs. Denominator Non-Linearity in Valuation
> Consider a constant-growth perpetuity with next-period cash flow $CF_1$, **Weighted Average Cost of Capital ($WACC$)** (blended after-tax cost of debt and equity capital), and perpetual growth rate $g < WACC$:
> $$
> V = \frac{CF_1}{WACC - g}
> $$
> 1. **Numerator Elasticity (Linear):** $V$ scales strictly linearly in $CF_1$ ($\frac{\partial V / V}{\partial CF_1 / CF_1} = 1$).
> 2. **Denominator Leverage (Convex / Non-Linear):** Because $\frac{\partial V}{\partial g} = \frac{CF_1}{(WACC - g)^2}$ and $\frac{\partial^2 V}{\partial g^2} = \frac{2CF_1}{(WACC - g)^3} > 0$, $V$ is strictly convex in the spread $(WACC - g)$, diverging rapidly as $WACC \to g^+$.

Because $f(x) = 1/x$ is strictly convex, equal up-and-down shifts in $WACC$ produce asymmetric value changes. With $CF_1 = \text{Rs. } 100\text{ crore}$, $WACC = 12.7\%$, and $g = 5.0\%$, baseline value is $100 / 0.077 \approx \text{Rs. } 1{,}299\text{ crore}$: a $-1\text{ pp}$ reduction to $WACC = 11.7\%$ adds $+\text{Rs. } 194\text{ crore}$ ($\text{Rs. } 1{,}493\text{ crore}$), whereas a $+1\text{ pp}$ increase to $13.7\%$ subtracts only $-\text{Rs. } 149\text{ crore}$ ($\text{Rs. } 1{,}149\text{ crore}$).

> [!example] Example: Numerator Linearity vs. Denominator Non-Linearity in a Perpetuity Model
> A simplified perpetual valuation model has next-year free cash flow $CF_1 = \text{Rs. } 100\text{ crore}$, $WACC = 12.7\%$, and $g = 5.0\%$.
> 1. Compute the baseline enterprise value $V_0$.
> 2. Evaluate $V_1$ and its percentage gain if $g$ increases by $1\text{ percentage point}$ to $6.0\%$, holding $CF_1$ and $WACC$ constant.
> 3. Contrast this with $V_2$ if $CF_1$ increases by $1\%$ to $\text{Rs. } 101\text{ crore}$, holding $WACC$ and $g$ constant.

**Solution:**
1. **Baseline Value:**
   $$
   V_0 = \frac{100}{0.127 - 0.050} = \frac{100}{0.077} \approx \text{Rs. } 1{,}299\text{ crore}
   $$
2. **Denominator Shift ($g: 5.0\% \to 6.0\%$):**
   $$
   V_1 = \frac{100}{0.127 - 0.060} = \frac{100}{0.067} \approx \text{Rs. } 1{,}493\text{ crore}, \qquad \Delta V_1 = +194\text{ crore} \;\; (+14.9\% \approx +15\%)
   $$
3. **Numerator Shift ($CF_1: 100 \to 101$):**
   $$
   V_2 = \frac{101}{0.077} \approx \text{Rs. } 1{,}312\text{ crore}, \qquad \Delta V_2 = +13\text{ crore} \;\; (+1.0\%)
   $$
Numerator changes yield a $1:1$ linear response, while a $1\text{ pp}$ shift in $g$ yields a $+15\%$ nonlinear expansion. $\blacksquare$

> [!note] Review Session Demonstration of Perpetual Growth Explosion
> In the live review session's three-statement DCF ($WACC = 16.04\%$), raising terminal growth $g$ from $5\%$ to $7\%$ lifted company value from $\text{Rs. } 15\text{ lakh}$ to $\text{Rs. } 16.36\text{ lakh}$; pushing $g$ to $15\%$ caused equity value to surge to $\text{Rs. } 72\text{ lakh}$ as $(WACC - g) \to 0^+$.

## One-Way Sensitivity Analysis and Tornado Charts

Starting from the **base case** ($WACC = 12.7\%$, $g = 5.0\% \implies \text{Rs. } 191\text{ per share}$), one-way sensitivity analysis evaluates finite-difference partial derivatives $\frac{\partial V}{\partial x_i}$ across plausible input intervals *ceteris paribus* (all else held equal).

> [!abstract] Definition: One-Way Sensitivity Analysis and Total Swing
> **One-way sensitivity analysis** measures the isolated *ceteris paribus* valuation impact of varying one driver $x_i$ between a plausible low bound $x_i^{\text{low}}$ and high bound $x_i^{\text{high}}$ while holding all other inputs at base-case values. Its **total swing** is:
> $$
> \text{Total Swing}_i = \left| V\left(x_i^{\text{high}}\right) - V\left(x_i^{\text{low}}\right) \right| = V_{\text{max output}} - V_{\text{min output}}
> $$
> For inversely related inputs (e.g., $WACC$, $\text{COGS\%}$), $x_i^{\text{low}}$ generates $V_{\text{max output}}$ and $x_i^{\text{high}}$ generates $V_{\text{min output}}$.

A **tornado chart** ranks drivers by descending total swing via five steps: (1) select material inputs and define plausible low/high bounds, (2) evaluate $V(x_i^{\text{low}})$, (3) evaluate $V(x_i^{\text{high}})$, (4) compute $\text{Total Swing}_i$, and (5) plot horizontal bars centered on the base case sorted from widest swing at the top to narrowest at the bottom.

> [!example] Example: NovaTech One-Way WACC Swing and Tornado Chart Prioritization
> NovaTech's base-case DCF value is $\text{Rs. } 191\text{ per share}$ ($WACC = 12.7\%, g = 5.0\%$). Varying $WACC$ across $\pm 1.0\text{ pp}$ yields $\text{Rs. } 226$ at $11.7\%$ and $\text{Rs. } 164$ at $13.7\%$. Across eight tested inputs:
>
> | Rank | Input Driver | Valuation Range (Rs./share) | Total Swing (Rs./share) |
> | :---: | :--- | :---: | :---: |
> | 1 | $WACC$ ($11.7\%$ to $13.7\%$) | $164 \text{ to } 226$ | ? |
> | 2 | Long-run growth, $g$ | $170 \text{ to } 217$ | $47$ |
> | 3 | Fixed asset turnover | — | $43$ |
> | 4 | COGS % (gross margins) | — | $39$ |
> | 5 | Unit volume growth | $183 \text{ to } 197$ | $14$ |
> | 6–8 | Price growth, inventory days, and minor working-capital levers | — | $< 10\text{ each}$ |
>
> 1. Calculate the total swing for $WACC$ and interpret its rank.
> 2. Explain economically why unit volume growth generates a swing of only $\text{Rs. } 14\text{ per share}$.
> 3. Explain how this hierarchy allocates due diligence effort.

**Solution:**
1. **WACC Total Swing:**
   $$
   \text{Total Swing}_{WACC} = 226 - 164 = \text{Rs. } 62\text{ per share}
   $$
   Around $\text{Rs. } 191$, $-1\text{ pp}$ in $WACC$ adds $+\text{Rs. } 35$ ($226 - 191$) while $+1\text{ pp}$ subtracts $-\text{Rs. } 27$ ($191 - 164$), reflecting denominator convexity. Together, $WACC$ ($\text{Rs. } 62$) and $g$ ($\text{Rs. } 47$) drive nearly half of total valuation dispersion, followed by operational capital efficiency (fixed asset turnover, $\text{Rs. } 43$) and profitability ($\text{COGS\%}$, $\text{Rs. } 39$).
2. **Low Leverage of Unit Volume Growth ($\text{Rs. } 14$):**
   In a linked three-statement model, higher physical volume requires proportional **capital expenditures** (capacity expansion via fixed asset turnover) and incremental **working capital** (inventory and receivables). These reinvestment outflows absorb most of the incremental operating profit, leaving **$FCFF$** only modestly higher.
3. **Due Diligence Allocation:**
   **Due diligence** (investigative verification prior to capital commitment) should focus on the top four drivers—$WACC$, $g$, fixed asset turnover, and gross margins ($\text{COGS\%}$)—rather than minor levers shifting value by less than $\text{Rs. } 10$. $\blacksquare$

## Two-Way Sensitivity Grids (Matrices)

Because macroeconomic shifts alter multiple parameters jointly (e.g., monetary tightening raises $WACC$ while slowing perpetual growth $g$), a **two-way sensitivity grid** (or two-variable **Excel What-If Data Table**) evaluates equity value per share across simultaneous combinations of $(WACC, g)$. Discounting **Free Cash Flow to the Firm ($FCFF_t$)** at $WACC$ yields **Enterprise Value ($EV$)**; subtracting **Net Debt** ($\text{Total Debt} - \text{Cash and Marketable Securities}$) converts $EV$ into **Equity Value**, and dividing by **Shares Outstanding** yields per-share intrinsic value:

$$
V_{\text{per share}}(WACC, g) = \frac{\displaystyle \sum_{t=1}^{5} \frac{FCFF_t}{(1 + WACC)^t} + \frac{FCFF_5 (1 + g)}{(WACC - g)(1 + WACC)^5} - \text{Net Debt}}{\text{Shares Outstanding}}
$$

where $FCFF_t$ holds base-case operational cash flows fixed while $(WACC, g)$ vary across the grid.

> [!example] Example: NovaTech $5 \times 5$ Two-Way Sensitivity Grid and Decision Colour Zoning
> NovaTech's base-case $FCFF$ (FY2026–FY2030) is $\text{Rs. } 544.8$, $673.2$, $795.6$, $961.7$, and $1{,}113.5\text{ crore}$, with Net Debt $= \text{Rs. } 1{,}600\text{ crore}$, Shares Outstanding $= 50\text{ crore}$, and current market price $= \text{Rs. } 160\text{ per share}$. A $5 \times 5$ grid evaluates $WACC \in \{11.7\%, 12.2\%, 12.7\%, 13.2\%, 13.7\%\}$ against $g \in \{4.0\%, 4.5\%, 5.0\%, 5.5\%, 6.0\%\}$.
> 1. Verify share value at the base case ($12.7\%, 5.0\%$), pessimistic corner ($13.7\%, 4.0\%$), and optimistic corner ($11.7\%, 6.0\%$).
> 2. Interpret the colour zones relative to $\text{Rs. } 160$: **Green** ($> \text{Rs. } 190$), **Yellow** ($\text{Rs. } 160\text{--}190$), and **Red** ($< \text{Rs. } 160$).
> 3. Explain the risk signal revealed by the Red zone.

**Solution:**
1. **Corner and Center Verifications:**
   - **Base Case ($WACC = 12.7\%, g = 5.0\%$, $1.127^5 \approx 1.8181$):**
     $$
     \begin{aligned}
     \text{PV}(FCFF_{1\text{--}5}) &= \frac{544.8}{1.127} + \frac{673.2}{1.127^2} + \frac{795.6}{1.127^3} + \frac{961.7}{1.127^4} + \frac{1{,}113.5}{1.127^5} \\
     &\approx 483.4 + 530.0 + 555.8 + 596.1 + 612.4 = \text{Rs. } 2{,}777.7\text{ crore} \\
     TV_5 &= \frac{1{,}113.5 \times 1.05}{0.127 - 0.050} = \frac{1{,}169.175}{0.077} \approx \text{Rs. } 15{,}184.1\text{ crore}, \qquad \text{PV}(TV_5) = \frac{15{,}184.1}{1.8181} \approx \text{Rs. } 8{,}351.6\text{ crore} \\
     V_{\text{base}} &= \frac{2{,}777.7 + 8{,}351.6 - 1{,}600}{50} = \frac{9{,}529.3}{50} \approx \text{Rs. } 190.6 \approx \text{Rs. } 191\text{ per share}
     \end{aligned}
     $$
     ($\text{PV}(TV_5)$ constitutes $8{,}351.6 / 11{,}129.3 \approx 75\%$ of Enterprise Value.)
   - **Pessimistic Corner ($WACC = 13.7\%, g = 4.0\%$, spread $= 0.097$, $1.137^5 \approx 1.9006$):**
     $$
     \begin{aligned}
     \text{PV}(FCFF_{1\text{--}5}) &\approx \text{Rs. } 2{,}709\text{ crore}, \qquad TV_5 = \frac{1{,}113.5 \times 1.04}{0.097} \approx \text{Rs. } 11{,}938.6\text{ crore}, \qquad \text{PV}(TV_5) \approx \text{Rs. } 6{,}281.6\text{ crore} \\
     V_{\text{pessimistic}} &= \frac{2{,}709 + 6{,}281.6 - 1{,}600}{50} \approx \text{Rs. } 147.8 \approx \text{Rs. } 148\text{ per share}
     \end{aligned}
     $$
   - **Optimistic Corner ($WACC = 11.7\%, g = 6.0\%$, spread $= 0.057$, $1.117^5 \approx 1.7388$):**
     $$
     \begin{aligned}
     \text{PV}(FCFF_{1\text{--}5}) &\approx \text{Rs. } 2{,}850\text{ crore}, \qquad TV_5 = \frac{1{,}113.5 \times 1.06}{0.057} \approx \text{Rs. } 20{,}707.2\text{ crore}, \qquad \text{PV}(TV_5) \approx \text{Rs. } 11{,}908.8\text{ crore} \\
     V_{\text{optimistic}} &= \frac{2{,}850 + 11{,}908.8 - 1{,}600}{50} \approx \text{Rs. } 263.2 \approx \text{Rs. } 263\text{ per share}
     \end{aligned}
     $$

2. **Complete $5 \times 5$ Sensitivity Matrix and Colour Zoning:**

   | $WACC \setminus g$ | $4.0\%$ | $4.5\%$ | $5.0\%$ | $5.5\%$ | $6.0\%$ |
   | :---: | :---: | :---: | :---: | :---: | :---: |
   | **$11.7\%$** | $198$ | $211$ | $226$ | $243$ | $263$ |
   | **$12.2\%$** | $184$ | $195$ | $207$ | $222$ | $238$ |
   | **$12.7\%$** | $171$ | $180$ | **$191$** | $203$ | $217$ |
   | **$13.2\%$** | $159$ | $167$ | $176$ | $187$ | $199$ |
   | **$13.7\%$** | $148$ | $155$ | $164$ | $173$ | $183$ |

   The inner $3 \times 3$ block ($WACC \in [12.2\%, 13.2\%]$, $g \in [4.5\%, 5.5\%]$) spans **Rs. 167 to Rs. 222**. Relative to $\text{Rs. } 160$: **Green** ($> \text{Rs. } 190$) covers the upper-right region and base case; **Yellow** ($\text{Rs. } 160\text{--}190$) spans the lower-central diagonal; **Red** ($< \text{Rs. } 160$) occupies **only 3 of 25 cells** ($\text{Rs. } 148, 155, 159$).

3. **Risk Signal:** Under base-case cash flows, value drops below $\text{Rs. } 160$ only if **both** $WACC \ge 13.2\%$ **and** $g \le 4.5\%$ occur simultaneously, indicating a meaningful **margin of safety** at $\text{Rs. } 160$ against single-parameter macro shifts. $\blacksquare$

> [!note] Profit Margin vs. Margin of Safety
> - **Profit Margin:** An income-statement efficiency ratio (e.g., gross margin $= 1 - \text{COGS\%}$ or operating margin) measuring profit per rupee of revenue.
> - **Margin of Safety:** A valuation cushion measuring the percentage discount between estimated intrinsic value ($\text{Rs. } 191$) and market purchase price ($\text{Rs. } 160$).

> [!warning] A Grid Maps Possibilities, Not Probabilities
> Each grid cell is a conditional "if–then" calculation, not a likelihood forecast. Assessing which parameter pairs are probable requires macroeconomic and industry analysis.

## Practical Applications, Pitfalls, and Best-Practice Workflow

Sensitivity tools support **M&A (Mergers & Acquisitions) due diligence** (exposing bid vulnerabilities via tornado charts), **Equity Research** (framing target price ranges across interest-rate regimes), and **Capital Budgeting** (testing project **Net Present Value ($NPV$)** resilience).

> [!warning] Four Widespread Sensitivity Analysis Errors
> 1. **Poorly Calibrated Bounds:** Overly narrow intervals understate risk; arbitrarily wide intervals create noise.
> 2. **Ignoring Operational Correlations:** Shifting linked operational inputs independently produces economically inconsistent combinations.
> 3. **Violating the Perpetuity Condition ($g \ge WACC$):** Causes $\frac{CF}{WACC - g}$ to diverge or invert sign.
> 4. **Context-Free Grids:** Presenting raw matrices without anchoring against market price or decision thresholds.

**Four-Step Workflow:** (1) validate the base-case model, (2) set defensible bounds for material drivers, (3) rank drivers via a tornado chart, and (4) construct two-way grids for top pairs anchored to decision benchmarks.

Because one- and two-way sensitivities freeze base-case operations ($FCFF_1, \dots, FCFF_5$) and ignore co-moving operational shocks, Section 11.2 shifts to coherent multi-driver **Scenario Analysis**.

---

# 11.2 Scenario Analysis, Valuation Ranges, and the Football Field Chart

Real operational shocks alter revenue, margins, and working capital simultaneously rather than one parameter at a time. For example, a price war lowers selling prices and compresses margins on the **Income Statement**, slows unit sell-through and lengthens inventory days on the **Balance Sheet**, and absorbs cash via rising working capital on the **Cash Flow Statement**, reducing $FCFF$.

## Sensitivity Analysis vs. Scenario Analysis

| Analytical Dimension | One-Way Sensitivity Analysis | Scenario Analysis |
| :--- | :--- | :--- |
| **Mechanism** | Moves one isolated input along a numerical range | Bundles multiple correlated inputs moving jointly |
| **Underlying Story** | None (partial derivative test) | Anchored in an explicit qualitative business narrative |
| **Operational Realism** | Ignores co-movement among sales, margins, and WC | Captures cross-statement economic cascades |
| **Primary Question Answered** | *"Which single dial moves valuation the most?"* | *"What is the company worth under plausible business futures?"* |

> [!note] Sensitivity vs. Scenario vs. Monte Carlo Simulation
> - **Sensitivity Analysis (`11.1`):** Local $1\text{D}$/$2\text{D}$ *ceteris paribus* perturbations ranking individual driver leverage.
> - **Scenario Analysis (`11.2`):** Coherent multi-driver narrative bundles across discrete states (Bear, Base, Bull).
> - **Monte Carlo Simulation (`11.3`):** Sampling thousands of random vectors from joint input distributions to estimate a continuous valuation distribution and explicit probabilities.

> [!abstract] Definition: Scenario and Narrative Coherence
> A **scenario** is a coordinated vector of interconnected inputs shifting together around a single business narrative. **Narrative coherence** requires every parameter shift within a scenario to follow logically from that underlying story (e.g., rapid sales growth cannot assume zero incremental selling cost or shrinking working capital without explicit operational justification).

## Designing the Scenario Triad: Dynamic Drivers vs. Structural Constants

The standard **scenario triad** constructs three plausible states: **Base Case** (central trajectory), **Bear Case** (plausible competitive/macro headwinds, not bankruptcy), and **Bull Case** (plausible operational tailwinds, not unbounded hyper-growth). Model architecture separates:
- **Dynamic Drivers** (vary with narrative): unit volume growth path, price growth, $\text{COGS\%}$, inventory days (and $\text{CAPEX}$/WC levers where warranted).
- **Structural Constants** (locked across scenarios): $WACC$ ($12.7\%$), terminal growth $g$ ($5.0\%$), fixed corporate overhead, receivables days, and corporate tax rate $\tau$ ($25\%$). Locking $WACC$ and $g$ prevents confounding operational risk with macroeconomic discount-rate shifts.

> [!example] Example: Constructing NovaTech's Bear, Base, and Bull Scenarios and Decoding Market Expectations
> With structural constants locked at $WACC = 12.7\%$, $g = 5.0\%$, $\tau = 25\%$, Net Debt $= \text{Rs. } 1{,}600\text{ crore}$, and $50\text{ crore}$ shares outstanding:
>
> | Metric / Driver | Bear Case (*Price War*) | Base Case (*Steady Execution*) | Bull Case (*Strong New Range*) |
> | :--- | :---: | :---: | :---: |
> | Unit Volume Growth (FY2026–FY2030) | $6\%, 5\%, 4\%, 3\%, 3\%$ | $9\%, 8\%, 7\%, 5\%, 3\%$ | $11\%, 10\%, 8\%, 6\%, 4\%$ |
> | Annual Price Growth | $1.0\%$ | $2.0\%$ | $2.5\%$ |
> | COGS (% of Revenue) | $66\%$ | $65\%$ | $64\%$ |
> | Inventory Days | $70$ | $63$ | $55$ |
> | Projected FCFF (FY2026–FY2030, Rs. cr) | $497.1,\; 684.3,\; 749.6,\; 804.5,\; 804.5$ | $544.8,\; 673.2,\; 795.6,\; 961.7,\; 1{,}113.5$ | $663.6,\; 707.3,\; 907.9,\; 1{,}110.9,\; 1{,}305.1$ |
> | FY2030 Revenue (Rs. cr) | $10{,}325$ | $12{,}032$ | $13{,}158$ |
>
> 1. Trace the five-step narrative construction of the Bear Case and compute Bear, Base, and Bull equity values per share.
> 2. Overlay NovaTech's $\text{Rs. } 160$ market price to decode market expectations.

**Solution:**
1. **Five-Step Bear Case Build and Scenario Valuations:**
   - *Step 1 (Narrative Anchor):* Low-cost competition triggers a price war, forcing discounts and higher inventory retention.
   - *Steps 2–3 (Correlated Dynamic Drivers):* Unit growth slows ($6\% \to 3\%$); price growth drops to $1.0\%$; $\text{COGS}$ rises to $66\%$ (compressing FY2030 **$\text{EBITDA}$ margin**—operating profit before interest, taxes, depreciation, and amortisation divided by revenue—to $13.6\%$); inventory days rise to $70$.
   - *Step 4 (Lock Structural Constants):* $WACC = 12.7\%$, $g = 5.0\%$, fixed overhead, AR days, and $\tau = 25\%$ remain unchanged.
   - *Step 5 (Discount Cash Flows, $1.127^5 \approx 1.8181$, $WACC - g = 0.077$):*
     $$
     \begin{aligned}
     \text{PV}(FCFF_{\text{Bear}}) &= \frac{497.1}{1.127} + \frac{684.3}{1.127^2} + \frac{749.6}{1.127^3} + \frac{804.5}{1.127^4} + \frac{804.5}{1.127^5} \\
     &\approx 441.1 + 538.8 + 523.7 + 498.7 + 442.5 = \text{Rs. } 2{,}444.7\text{ crore} \\
     TV_{5,\text{Bear}} &= \frac{804.5 \times 1.05}{0.077} \approx \text{Rs. } 10{,}970.5\text{ crore}, \qquad \text{PV}(TV_{5,\text{Bear}}) = \frac{10{,}970.5}{1.8181} \approx \text{Rs. } 6{,}034.0\text{ crore} \\
     V_{\text{Bear}} &= \frac{2{,}444.7 + 6{,}034.0 - 1{,}600}{50} = \frac{6{,}878.7}{50} \approx \text{Rs. } 137.57 \approx \text{Rs. } 138\text{ per share}
     \end{aligned}
     $$
     From Section 11.1, $V_{\text{Base}} \approx \text{Rs. } 191\text{ per share}$. For the **Bull Case**:
     $$
     \begin{aligned}
     \text{PV}(FCFF_{\text{Bull}}) &= \frac{663.6}{1.127} + \frac{707.3}{1.127^2} + \frac{907.9}{1.127^3} + \frac{1{,}110.9}{1.127^4} + \frac{1{,}305.1}{1.127^5} \\
     &\approx 588.8 + 556.9 + 634.3 + 688.6 + 717.8 = \text{Rs. } 3{,}186.4\text{ crore} \\
     TV_{5,\text{Bull}} &= \frac{1{,}305.1 \times 1.05}{0.077} \approx \text{Rs. } 17{,}796.8\text{ crore}, \qquad \text{PV}(TV_{5,\text{Bull}}) = \frac{17{,}796.8}{1.8181} \approx \text{Rs. } 9{,}788.6\text{ crore} \\
     V_{\text{Bull}} &= \frac{3{,}186.4 + 9{,}788.6 - 1{,}600}{50} = \frac{11{,}375.0}{50} \approx \text{Rs. } 227.5 \approx \text{Rs. } 228\text{ per share}
     \end{aligned}
     $$
     The scenario triad spans **Rs. 138 (Bear)** to **Rs. 228 (Bull)** (a $\text{Rs. } 90$ operational spread).

2. **Decoding Market Expectations at Rs. 160:**
   $\text{Rs. } 160$ sits $\text{Rs. } 31$ below Base Case ($\text{Rs. } 191$) and $\text{Rs. } 22$ above Bear Case ($\text{Rs. } 138$), indicating that market pricing already embeds substantial competitive headwinds akin to the price-war narrative. $\blacksquare$

## Three Common Scenario Traps and Diagnostic Rules

> [!warning] Three Common Scenario Modelling Traps
> 1. **The Single-Variable Fallacy:** Shifting one input while holding co-moving drivers static is a sensitivity test, not a scenario.
> 2. **Internally Contradictory Narratives:** Projecting price cuts alongside expanding margins without documented cost reductions.
> 3. **Implausible Extremes:** Choosing bankruptcy or hyper-growth bounds that produce uninformative ranges.

Every scenario model must enforce: (1) narrative coherence across correlated inputs, (2) internal economic consistency linking revenue to costs and working capital, and (3) plausible, defensible Bear/Bull bounds.

> [!note] Sequence, Depth, and Role Context (Review Session)
> - **Sequence & Variable Count:** Neither sensitivity nor scenario analysis precedes the other by rule; focus effort on high-impact levers rather than minor parameters (e.g., AR days moving between 28 and 32 days).
> - **Information Access & Granularity:** An **equity research analyst** covering multiple listed stocks uses strictly public filings (using non-public corporate information constitutes **insider trading**), keeping models leaner. An **investment banker** advising on a private M&A deal or fundraising accesses confidential internals and direct **CFO (Chief Financial Officer)** guidance, enabling granular multi-lever scenarios.

## Synthesizing Multiple Valuation Methods: The Football Field Chart

> [!abstract] Definition: Football Field Chart and Overlap Zone
> A **football field chart** plots horizontal valuation ranges from independent methodologies on a common per-share price axis against a vertical reference line at the current market price. The **valuation overlap zone** is the price interval where the majority of methodology bars intersect.

> [!example] Example: NovaTech's Five-Method Football Field Chart and Consensus Valuation Range
> NovaTech's valuation ranges across five methodologies (market price $= \text{Rs. } 160\text{ per share}$):
>
> | Valuation Methodology | Low (Rs./share) | High (Rs./share) | Spread (Rs.) |
> | :--- | :---: | :---: | :---: |
> | DCF Scenarios (Bear to Bull) | $138$ | $228$ | $90$ |
> | Two-Way Sensitivity (Inner $3 \times 3$: $WACC\; 12.2\%\text{--}13.2\%$, $g\; 4.5\%\text{--}5.5\%$) | $167$ | $222$ | $55$ |
> | Monte Carlo Simulation ($10\text{th}$ to $90\text{th}$ percentile) | $165$ | $217$ | $52$ |
> | Peer Trading Multiples (Week 9) | $163$ | $207$ | $44$ |
> | Two-Stage Dividend Discount Model (Week 9) | $169$ | $169$ | $0$ (narrow anchor) |
>
> Identify the overlap zone, state the client summary range, and interpret the $\text{Rs. } 160$ market price.

**Solution:**
DCF Scenarios provide the widest band ($\text{Rs. } 138\text{--}228$), while Two-Stage DDM anchors narrowly at $\text{Rs. } 169$. Intersecting the overlapping bands (from $\text{Rs. } 167$ up to $\text{Rs. } 207$) defines an **overlap zone of Rs. 167 to Rs. 207 per share** and a client recommendation range of **Rs. 165 to Rs. 200 per share**. Because $\text{Rs. } 160$ sits below four of the five methodology bars and below the entire overlap zone (exceeded downward only by the Bear Case at $\text{Rs. } 138$), NovaTech appears undervalued relative to consensus fundamentals unless operational risk exceeds current evidence. $\blacksquare$

## Building a Valuation Range via Relative Valuation (Review Session Case Study)

For an unlisted **private company** without an exchange quote—illustrated in the review session by private Indian **FMCG** (*Fast-Moving Consumer Goods*) firm **XYZ FMCG**—peer trading multiples establish a negotiation range. Using eight listed Indian FMCG peers (**Hindustan Unilever, ITC, Emami, Bajaj Consumer, Marico, Tata Consumer, Nestlé India, Godrej Consumer**), analysts extract **Market Capitalization** ($\text{Share Price} \times \text{Shares Outstanding}$), **Debt**, **Revenue**, **EBITDA**, **Profit After Tax (PAT)** (net income to equity after interest and taxes), and **Book Value of Equity** ($\text{Share Capital} + \text{Reserves}$).

> [!note] Book Value vs. Market Value vs. Intrinsic Value
> - **Book Value of Equity:** Backward-looking historical accounting net worth ($\text{Assets} - \text{Liabilities}$).
> - **Market Value (Market Cap):** Live public trading price of all equity shares.
> - **Intrinsic Value:** Forward-looking DCF present value estimate.

Four multiples are computed across peers (where $EV = \text{Market Cap} + \text{Debt} - \text{Cash}$, approximated in the quick demo as $\text{Market Cap} + \text{Debt}$):

$$
P/\text{Revenue} = \frac{\text{Market Cap}}{\text{Revenue}}, \qquad EV/\text{EBITDA} = \frac{EV}{\text{EBITDA}}, \qquad P/E = \frac{\text{Market Cap}}{\text{PAT}}, \qquad P/B = \frac{\text{Market Cap}}{\text{Book Value of Equity}}
$$

For example, Hindustan Unilever's multiples ($P/\text{Revenue} = 7.3\times$, $EV/\text{EBITDA} = 31.6\times$, $P/E = 44.4\times$, $P/B = 10.0\times$) are aggregated across peers using the **median** to resist outliers.

> [!warning] Enterprise Value to Equity Value Bridge
> $P/\text{Revenue}$, $P/E$, and $P/B$ produce **Equity Value** directly, whereas $EV/\text{EBITDA}$ produces **Enterprise Value**. Converting $EV/\text{EBITDA}$ to an equity negotiation range requires subtracting **Debt** (and adding Cash if available).

> [!example] Example: Relative Valuation Range for Private Company XYZ FMCG
> Private firm **XYZ FMCG** reports Revenue $= \text{Rs. } 1{,}000\text{ crore}$, EBITDA $= \text{Rs. } 250\text{ crore}$, PAT $= \text{Rs. } 120\text{ crore}$, Book Value of Equity $= \text{Rs. } 750\text{ crore}$, and Debt $= \text{Rs. } 500\text{ crore}$ (zero excess cash assumed). Across eight listed FMCG peers, median multiples are $P/\text{Revenue} = 5.473\times$ ($\approx 5.5\times$), $EV/\text{EBITDA} = 24.648\times$ ($\approx 24.6\times$), $P/E = 40.1\times$, and $P/B = 6.912\times$.
>
> Compute implied **Equity Value** under each multiple and formulate a negotiation range.

**Solution:**
$$
\begin{aligned}
\text{Equity Value}_{P/\text{Rev}} &= 1{,}000 \times 5.473 = \text{Rs. } 5{,}473\text{ crore} \quad (\approx \text{Rs. } 5{,}500\text{ crore}) \\
\text{Implied } EV &= 250 \times 24.648 = \text{Rs. } 6{,}162\text{ crore} \implies \text{Equity Value}_{EV/\text{EBITDA}} = 6{,}162 - 500 = \text{Rs. } 5{,}662\text{ crore} \\
\text{Equity Value}_{P/E} &= 120 \times 40.1 = \text{Rs. } 4{,}812\text{ crore} \\
\text{Equity Value}_{P/B} &= 750 \times 6.912 = \text{Rs. } 5{,}184\text{ crore}
\end{aligned}
$$

| Valuation Multiple | Peer Median | XYZ FMCG Metric (Rs. cr) | Implied Enterprise Value (Rs. cr) | Implied Equity Value (Rs. cr) |
| :--- | :---: | :---: | :---: | :---: |
| $P/\text{Revenue}$ | $5.473\times$ | $1{,}000$ | — | $5{,}473$ |
| $EV/\text{EBITDA}$ | $24.648\times$ | $250$ | $6{,}162$ | $5{,}662$ |
| $P/E$ | $40.1\times$ | $120$ | — | $4{,}812$ |
| $P/B$ | $6.912\times$ | $750$ | — | $5{,}184$ |

The equity valuation range spans **Rs. 4,812 crore to Rs. 5,662 crore**: the **sell-side advisor** (investment bank representing XYZ FMCG's owners) anchors negotiations at **Rs. 5,662 crore** ($EV/\text{EBITDA}$) with **Rs. 4,812 crore** ($P/E$) as the walk-away floor. $\blacksquare$

Discrete scenario triads assign zero formal probabilities, leaving unanswered how likely it is that intrinsic value falls below $\text{Rs. } 160$. Section 11.3 resolves this gap using **Monte Carlo simulation**.

---

# 11.3 Monte Carlo Simulation and Model Reliability Audits

Because discrete Bear ($\text{Rs. } 138$), Base ($\text{Rs. } 191$), and Bull ($\text{Rs. } 228$) cases assign no probabilities, they cannot quantify $\hat{P}(V_{\text{intrinsic}} > P_{\text{market}})$. Scaling Week 5's single-project capital-budgeting simulation ($\hat{P}(NPV > 0)$) to the entire integrated firm DCF maps a continuous distribution of equity value per share.

## Core Concepts and Simulation Mechanics

> [!abstract] Definition: Core Monte Carlo Valuation Terminology
> 1. **Trial (Iteration):** One execution of the valuation model using a randomly sampled input vector, yielding one simulated share price.
> 2. **Input Distribution:** A specified probability distribution (shape, mean, dispersion) modeling an uncertain driver.
> 3. **Percentile ($P_p$):** The value threshold below which $p\%$ of sorted trials fall (e.g., $P_{10}$ in $N = 10{,}000$ trials marks the $1{,}000\text{th}$ sorted outcome).
> 4. **Empirical Probability:** The observed proportion of trials satisfying a valuation condition:
>    $$
>    \hat{P}(\text{Event}) = \frac{\text{Number of trials satisfying Event}}{N}
>    $$

Across $N = 10{,}000$ trials, each iteration draws random operating drivers (e.g., Trial 1 yields $\text{Rs. } 185$, Trial 2 $\text{Rs. } 162$, Trial 3 $\text{Rs. } 204$, ..., Trial 10,000 $\text{Rs. } 178$), propagates them through the linked DCF, and aggregates sorted outputs into histograms and empirical quantiles.

## Parameterizing NovaTech's Simulation

Analysts classify inputs rather than randomizing low-impact parameters, assigning distributions to major risk drivers while fixing secondary inputs at Week 10 base-case levels. For NovaTech, two primary operating drivers are randomized while $WACC$ ($12.7\%$) and $g$ ($5.0\%$) remain fixed:
1. **Unit Volume Growth Path:** Normal distribution centered at the base-case initial growth rate ($9\%$, fading to $3\%$ by FY2030) with $\sigma = 2\text{ pp}$ ($\pm 3\sigma \implies 3\%\text{--}15\%$ initial growth).
2. **$\text{COGS}$ % of Revenue:** Normal distribution centered at $65\%$ with $\sigma = 1\text{ pp}$ ($\pm 3\sigma \implies 62\%\text{--}68\%$).

> [!example] Example: Interpreting NovaTech's 10,000-Trial Monte Carlo Valuation Output
> Running $N = 10{,}000$ trials produces the following frequency distribution (current market price $= \text{Rs. } 160$; Week 8 deterministic DCF $= \text{Rs. } 224$):
>
> | Valuation Band (Rs./share) | Number of Trials |
> | :--- | :---: |
> | $120 \text{ to } 140$ | $49$ |
> | $140 \text{ to } 160$ | $594$ |
> | $160 \text{ to } 180$ | $2{,}471$ |
> | $180 \text{ to } 200$ | $3{,}764$ |
> | $200 \text{ to } 220$ | $2{,}343$ |
> | $220 \text{ to } 240$ | $660$ |
> | $240 \text{ to } 260$ | $114$ |
> | $260 \text{ to } 280$ | $5$ |
> | **Total** | **$10{,}000$** |
>
> Summary statistics: Mean $= \text{Rs. } 190.3$, SD $= \text{Rs. } 20.5$, $P_5 = \text{Rs. } 157.2$, $P_{10} = \text{Rs. } 164.6$, $P_{25} = \text{Rs. } 176.4$, Median ($P_{50}$) $= \text{Rs. } 189.8$, $P_{75} = \text{Rs. } 203.7$, $P_{90} = \text{Rs. } 217.1$, $P_{95} = \text{Rs. } 224.7$, $\hat{P}(V > 224) = 5.4\%$.
>
> 1. Compute $\hat{P}(V \le 160)$ and $\hat{P}(V > 160)$.
> 2. Identify the modal band, explain why mean and median coincide, and state the $80\%$ empirical confidence interval.
> 3. Assess downside risk at $\text{Rs. } 160$ and the realism of Week 8's $\text{Rs. } 224$ valuation.

**Solution:**
1. **Threshold Probabilities:**
   $$
   \begin{aligned}
   \text{Trials}_{V \le 160} &= 49 + 594 = 643 \implies \hat{P}(V \le 160) = \frac{643}{10{,}000} = 6.43\% \approx 6.4\% \\
   \text{Trials}_{V > 160} &= 10{,}000 - 643 = 9{,}357 \implies \hat{P}(V > 160) = \frac{9{,}357}{10{,}000} = 93.57\% \approx 93.6\% \;\; (\approx 94\%)
   \end{aligned}
   $$
2. **Distribution Shape & $80\%$ Interval:**
   Outcomes span $\text{Rs. } 120\text{--}280$ with modal band **$\text{Rs. } 180\text{--}200$** ($3{,}764$ trials, $37.6\%$). Because both uncertain drivers enter via numerator cash flows using symmetric Normal distributions, the output distribution is nearly symmetric: Mean ($\text{Rs. } 190.3 \approx 190$) $\approx$ Median ($\text{Rs. } 189.8 \approx 190$), aligning with Week 10's deterministic base case ($\text{Rs. } 191$) with $\text{SD} = \text{Rs. } 20.5$. The $80\%$ empirical interval ($P_{10}$ to $P_{90}$) spans **Rs. 165 to Rs. 217 per share** ($\text{Rs. } 164.6\text{--}217.1$).
3. **Downside & Week 8 Hurdle Assessment:**
   $\text{Rs. } 160$ sits between $P_5$ ($\text{Rs. } 157.2$) and $P_{10}$ ($\text{Rs. } 164.6$), indicating a $6.4\%\text{--}7\%$ downside tail risk. Conversely, Week 8's $\text{Rs. } 224$ lies at $P_{95}$ ($\text{Rs. } 224.7$) with only a $5.4\%$ ($\approx 5\%$) probability of exceedance, requiring an unusually favorable joint draw of demand and low costs. $\blacksquare$

## Critical Limitations and the Five-Point Reliability Audit

> [!warning] Three Critical Monte Carlo Traps
> 1. **Conditionality Trap:** $\hat{P}(V > 160) = 94\%$ is strictly conditional ($\hat{P}(V > 160 \mid \text{assumed distributions})$), not an unconditional real-world forecast.
> 2. **Artificially Narrow Dispersion from Fixed Sensitivities:** Holding $WACC$ and $g$ fixed—the top two nonlinear tornado drivers in a model where $TV$ is $75\%$ of $EV$—suppresses dispersion and right-tail skewness. Simulating $WACC$ and $g$ (with strict $g < WACC$ guardrails) widens the distribution and lowers upside certainty.
> 3. **Sampling Stability vs. Specification Accuracy:** Raising $N$ reduces Monte Carlo standard error at $O(1/\sqrt{N})$ without correcting biased input distributions; assumption risk dominates trial-count risk.

**Five-Point Model Reliability Audit Checklist:**
1. **Verify Variable Inclusion (and Guardrails):** Confirm top tornado drivers are modeled or stress-tested, enforcing $g < WACC$ on every trial if discount/terminal rates vary.
2. **Validate Input Distributions:** Benchmark means, standard deviations, and shapes against historical empirical data.
3. **Link Correlated Inputs:** Sample co-moving drivers (e.g., volume growth, pricing, margins) with realistic correlation rather than independence.
4. **Confirm Trial Stability:** Verify $P_{10}, P_{50}, P_{90}$ stability across random seeds.
5. **Anchor Check Against Baseline:** Confirm simulation median ($\text{Rs. } 189.8$) aligns with the deterministic base case ($\text{Rs. } 191$).

Comparing NovaTech's Balance Sheet **Book Value of Equity** ($\text{Rs. } 3{,}200\text{ crore}$) against its public **Market Capitalization** ($\text{Rs. } 8{,}000\text{ crore}$) exposes an unrecorded **Rs. 4,800 crore** gap—motivating intangible asset and brand valuation in Section 11.4.

---

# 11.4 Intangible Asset and Brand Valuation: The Relief from Royalty Method

NovaTech's $50\text{ crore}$ shares at $\text{Rs. } 160$ imply a Market Capitalization of $\text{Rs. } 8{,}000\text{ crore}$ against Book Equity of $\text{Rs. } 3{,}200\text{ crore}$:

$$
P/B = \frac{\text{Market Equity}}{\text{Book Equity}} = \frac{8{,}000}{3{,}200} = 2.5\times
$$

Accounting balance sheets omit $\text{Rs. } 4{,}800\text{ crore}$ of unrecorded economic value.

## Why Brands Do Not Appear on Balance Sheets

Under **IFRS** (*International Financial Reporting Standards*), conservatism and verifiability dictate whether spending is **capitalised** (recorded as a Balance Sheet asset) or **expensed** (deducted immediately on the Income Statement):
- **Acquired Brands** (purchased in M&A) are capitalised on the acquirer's Balance Sheet at verifiable arm's-length transaction cost.
- **Internally Generated Brands** (and most internal R&D) are **expensed** immediately because auditors cannot objectively separate long-term brand-building outlays from short-term sales promotions (e.g., a $\text{Rs. } 100\text{ crore}$ advertising outlay is expensed in full).

> [!note] Goodwill and Amortisation
> - **Goodwill:** Accounting Goodwill appears *only* after an M&A acquisition, equal to purchase price paid above the fair value of identifiable net assets—never from internally built customer reputation.
> - **Amortisation:** Systematic non-cash write-down of finite-lived acquired intangibles (e.g., patents, software licenses), analogous to depreciation on physical assets—distinct from **loan amortisation** (cash repayment of debt principal). Indefinite-lived acquired brands and Goodwill are tested annually for impairment rather than routinely amortised under IFRS.

> [!abstract] Definition: Intangible Asset and Brand Economic Levers
> An **intangible asset** is an identifiable, non-physical resource controlled by a firm that generates future economic benefits (patents, software, trademarks, customer relationships, brands). A **brand** generates value through:
> 1. **Pricing Power:** Price premium over unbranded/generic substitutes.
> 2. **Volume Lift:** Lower customer acquisition friction and higher repeat purchase rates.

> [!warning] Never Equate the Entire Market-to-Book Gap with Brand Value
> NovaTech's $\text{Rs. } 4{,}800\text{ crore}$ market-to-book gap reflects *all* off-balance-sheet value drivers—technology, distribution, human capital, customer relationships, and brand equity—not brand value alone.

## Three Standard Approaches to Valuing Intangible Assets

| Approach | Core Valuation Question | Primary Strength | Critical Weakness |
| :--- | :--- | :--- | :--- |
| **Cost Approach** | *"What would it cost to rebuild this brand from scratch today (summing historical marketing, advertising, and development spend)?"* | Objective accounting trail; useful as a rough **sanity check** | **Cost spent $\ne$ value created**—ineffective spend creates little brand equity |
| **Market Approach** | *"What multiples have buyers paid for comparable standalone brands in recent M&A transactions?"* | Anchored in observed transaction prices | Standalone brand sales are rare, terms private, and brand strength varies |
| **Income Approach** | *"What is the present value of future net cash flows attributable to the brand, discounted at an appropriate cost of capital?"* | Theoretically grounded in cash generation | Requires isolating brand-specific cash flows from total firm profits |

## The Relief from Royalty Method: Mechanics and Formulas

The **Relief from Royalty (RfR) Method** bridges the Income and Market Approaches via an owning-versus-renting counterfactual: if NovaTech did not own its trademark, it would license it from a third party for an annual **royalty** (licensing fee for intellectual property use) equal to a market **royalty rate** ($r_{\text{royalty}}$) of branded sales. Owning the brand relieves that royalty outflow—but because a third-party royalty payment is a **tax-deductible operating expense**, owning the brand forfeits the associated corporate **tax shield** ($\tau \times \text{Pre-Tax Royalty}$). Net cash saved therefore equals the **after-tax royalty saved**, $(1 - \tau)$ times pre-tax royalty (e.g., $\text{Rs. } 100\text{ crore}$ royalty at $\tau = 25\%$ yields $\text{Rs. } 75\text{ crore}$ net savings).

> [!theorem] Relief from Royalty (RfR) Brand Valuation Formulas
> Let $\text{Branded Revenue}_t$ be projected brand-attributable sales in year $t \in \{1, \dots, T\}$, $r_{\text{royalty}}$ be the market pre-tax royalty rate, $\tau$ be the corporate tax rate, $WACC$ be the discount rate, and $g < WACC$ be the perpetual growth rate:
> 1. **Annual After-Tax Royalty Saved:**
>    $$
>    R^{\text{after-tax}}_t = \text{Branded Revenue}_t \times r_{\text{royalty}} \times (1 - \tau)
>    $$
> 2. **Terminal Value of Brand at Year $T$ (Indefinite-Life Perpetuity):**
>    $$
>    TV_T = \frac{R^{\text{after-tax}}_T \cdot (1 + g)}{WACC - g}
>    $$
> 3. **Total Brand Value:**
>    $$
>    V_{\text{brand}} = \sum_{t=1}^{T} \frac{R^{\text{after-tax}}_t}{(1 + WACC)^t} + \frac{TV_T}{(1 + WACC)^T}
>    $$

**Benchmarking Royalty Rates:** Disclosed arm's-length licensing agreements in India—such as **Nestlé India** paying Nestlé Switzerland $\sim 4.5\%$ of net sales and **Hindustan Unilever (HUL)** paying Unilever UK $\sim 3.5\%$ of turnover—indicate that established global consumer brands command **$3\%$ to $5\%$** royalty rates. Because NovaTech is younger and regional, applying a $4.5\%$ global-leader rate would overstate value; a conservative benchmark is **$r_{\text{royalty}} = 3.0\%$** (discounted at firm $WACC = 12.7\%$ for consistency with Enterprise Value).

> [!example] Example: Valuing the NovaTech Brand via Relief from Royalty and Testing Royalty Sensitivity
> NovaTech's base-case branded revenue (Rs. crore) for FY2026–FY2030 is $8{,}894.4$, $9{,}798.1$, $10{,}693.6$, $11{,}452.9$, and $12{,}032.4$. Given $r_{\text{royalty}} = 3.0\%$, $\tau = 25\%$, $WACC = 12.7\%$, $g = 5.0\%$, base-case Enterprise Value $\approx \text{Rs. } 11{,}129\text{ crore}$ ($\sim \text{Rs. } 11{,}150\text{ crore}$ rounded), and $50\text{ crore}$ shares:
> 1. Compute annual pre-tax royalty avoided, after-tax royalty saved, discount factor, and present value for FY2026–FY2030.
> 2. Compute $TV_5$, $\text{PV}(TV_5)$, total brand value, brand value per share, and brand share of $EV$.
> 3. Evaluate brand value at $r_{\text{royalty}} = 2.0\%$ and $4.0\%$.

**Solution:**
1. **Explicit Five-Year RfR Schedule ($3.0\%$ royalty, $\times 0.75$ after-tax):**

   | Metric (Rs. crore) | FY2026 ($t=1$) | FY2027 ($t=2$) | FY2028 ($t=3$) | FY2029 ($t=4$) | FY2030 ($t=5$) |
   | :--- | :---: | :---: | :---: | :---: | :---: |
   | Base Case Revenue | $8{,}894.4$ | $9{,}798.1$ | $10{,}693.6$ | $11{,}452.9$ | $12{,}032.4$ |
   | Pre-Tax Royalty Avoided ($3.0\%$) | $266.83$ | $293.94$ | $320.81$ | $343.59$ | $360.97$ |
   | After-Tax Royalty Saved ($\times 0.75$) | $200.12$ | $220.46$ | $240.61$ | $257.69$ | $270.73$ |
   | Discount Factor ($1 / 1.127^t$) | $0.8873$ | $0.7873$ | $0.6986$ | $0.6199$ | $0.5500$ |
   | **Present Value of Royalty Saved** | **$177.57$** | **$173.57$** | **$168.09$** | **$159.74$** | **$148.91$** |

   $$
   \text{PV}_{\text{explicit}} = 177.57 + 173.57 + 168.09 + 159.74 + 148.91 = \text{Rs. } 827.88\text{ crore} \approx \text{Rs. } 828\text{ crore}
   $$

2. **Terminal Value, Total Brand Value, and EV Share:**
   $$
   \begin{aligned}
   R^{\text{after-tax}}_6 &= 270.729 \times 1.05 = \text{Rs. } 284.27\text{ crore} \\
   TV_5 &= \frac{284.265}{0.127 - 0.050} = \frac{284.265}{0.077} = \text{Rs. } 3{,}691.76\text{ crore} \\
   \text{PV}(TV_5) &= 3{,}691.76 \times 0.550022 = \text{Rs. } 2{,}030.55\text{ crore} \\
   V_{\text{brand}}(3\%) &= 827.88 + 2{,}030.55 = \text{Rs. } 2{,}858.4\text{ crore} \approx \text{Rs. } 2{,}858\text{ crore}
   \end{aligned}
   $$
   *(Rounding intermediate Year 5 savings to $\text{Rs. } 271\text{ crore}$ and Year 6 to $\text{Rs. } 285\text{ crore}$ as in Video 5 yields $TV_5 \approx \text{Rs. } 3{,}701\text{ crore}$, $\text{PV}(TV_5) \approx \text{Rs. } 2{,}036\text{ crore}$, and total brand value $\approx \text{Rs. } 2{,}864\text{ crore}$.)*

   $$
   \text{Brand Value per Share} = \frac{2{,}858.4}{50} \approx \text{Rs. } 57.17 \approx \text{Rs. } 57, \qquad \text{Brand Share of EV} = \frac{2{,}858.4}{11{,}129} \approx 25.7\% \approx 26\%
   $$
   Brand equity accounts for $\sim 26\%$ of Enterprise Value ($\sim \text{Rs. } 57$ per share), with tangible and operational assets comprising the remaining $74\%$.

3. **Royalty Rate Sensitivity ($2.0\%$ and $4.0\%$):**
   Because $r_{\text{royalty}}$ enters strictly linearly in the numerator of all cash flows:
   $$
   \begin{aligned}
   V_{\text{brand}}(2\%) &= 2{,}858.43 \times \frac{2}{3} \approx \text{Rs. } 1{,}906\text{ crore} \quad (\approx \text{Rs. } 38\text{ per share}) \\
   V_{\text{brand}}(4\%) &= 2{,}858.43 \times \frac{4}{3} \approx \text{Rs. } 3{,}811\text{ crore} \quad (\approx \text{Rs. } 76\text{ per share})
   \end{aligned}
   $$
   Brand value spans **Rs. 1,906 crore to Rs. 3,811 crore** across $r_{\text{royalty}} \in [2\%, 4\%]$. $\blacksquare$

## The Cardinal Rule of Brand Valuation and Four Fatal Pitfalls

> [!warning] The Cardinal Rule: Never Add Brand Value on Top of Enterprise Value
> **Brand value is a subset (slice) of Enterprise Value—never an additive component.** NovaTech's Enterprise DCF ($\sim \text{Rs. } 11{,}150\text{ crore}$) already capitalizes branded pricing power and volume; adding $\text{Rs. } 2{,}858\text{ crore}$ on top double-counts the brand.

Four classic RfR errors must be avoided:
1. **Double Counting:** Adding brand value onto Enterprise DCF rather than expressing it as a share of $EV$.
2. **Mis-Benchmarking Royalty Rate:** Assigning mature global-leader rates ($4.5\%$) to regional brands.
3. **Wrong Revenue Base:** Applying royalties to total sales including unbranded or **white-label** products (generic goods manufactured for third-party retail labels) instead of strictly **branded revenue**.
4. **Forgetting Taxes:** Omitting $(1 - \tau)$ overlooks the forfeited corporate tax shield on royalty expenses.

Best practice uses the **Cost Approach** as a sanity check, **Market Comps** where available, and **Relief from Royalty** as the primary valuation engine, reporting results as a sensitivity range. Section 11.5 codifies these modules in Excel.

---

# 11.5 Experiential Learning (EL) Lab Framework and Excel Methodology

The Week 11 workbook (`AFA1_Week11_Lab_Data.xlsx`) implements two-way sensitivity grids, coordinated scenarios, Football Field synthesis, and Relief from Royalty brand valuation using modular spreadsheet separation.

## Workbook Architecture and Conventions

- **`ReadMe`:** Case brief ($\text{Rs. } 191$ base case vs. $\text{Rs. } 160$ market price, $\text{Rs. crore}$), key principles, and color legend: **Yellow** (student formula cells), **Blue** (worked template formulas), **Grey** (fixed inputs), **Orange (`Model!B4`)** (interactive brand royalty rate $r_{\text{royalty}}$, initialized at $3\%$, toggled to $2\%$ and $4\%$ then reset to $3\%$).
- **`NovaTech Data`:** Read-only inputs storing Bear/Base/Bull $FCFF$ (FY2026–FY2030), Base Case revenue, valuation constants ($WACC = 12.7\%$, $g = 5.0\%$, Net Debt $= 1{,}600$, Shares $= 50\text{ cr}$, Price $= \text{Rs. } 160$, Tax $= 25\%$), scenario narratives, $10{,}000$-trial Monte Carlo statistics/histogram bands, and Week 9 benchmarks (Peer Multiples $\text{Rs. } 163\text{--}207$; Two-Stage DDM $\text{Rs. } 169$).
- **`Model`:** Live calculation sheet organized into Parts A, B, and C.

## Formula Patterns Across Parts A, B, and C

### Part A — Two-Way Sensitivity Grid ($WACC \times g$)

Mixed absolute/relative references (`$B8` pinning the $WACC$ column; `C$7` pinning the $g$ row) populate all 25 grid cells from one copyable formula:

```excel
=(NPV($B8,'NovaTech Data'!$B$6:$F$6)+'NovaTech Data'!$F$6*(1+C$7)/($B8-C$7)/(1+$B8)^5-'NovaTech Data'!$B$13)/'NovaTech Data'!$B$14
```

- `NPV($B8,'NovaTech Data'!$B$6:$F$6)` discounts $FCFF_1, \dots, FCFF_5$ at row $WACC$ (`$B8`; Excel's `NPV` assumes the first entry occurs at $t = 1$).
- `'NovaTech Data'!$F$6*(1+C$7)/($B8-C$7)/(1+$B8)^5` computes and discounts $TV_5$ using $FCFF_5$ (`$F$6`) and column $g$ (`C$7`).
- Subtracting Net Debt (`$B$13`) and dividing by Shares (`$B$14`) yields per-share Equity Value; `COUNTIF(range, "<160")` counts downside cells (`3` of `25`).

*Live Three-Statement Data Table Alternative (Review Session):* Link the grid's top-left corner to the live Equity Value cell, enter $WACC$ and $g$ headers as values, and apply **Data $\to$ What-If Analysis $\to$ Data Table** (assigning **Row input cell** to $WACC$ and **Column input cell** to $g$).

### Part B — Coordinated Scenarios and Football Field Synthesis

- **Scenario Per-Share Values:** Apply the same DCF formula to `Bear`, `Base`, and `Bull` $FCFF$ rows with structural constants locked at `'NovaTech Data'!$B$11` ($12.7\%$) and `$B$12` ($5.0\%$).
- **Dynamic Scenario Switch (Review Session):** In a full three-statement workbook, create a **Data Validation (`List: Worst, Base, Best`)** dropdown and route dynamic driver lines (volume growth, $\text{COGS\%}$, $\text{CAPEX}$, WC days) via nested `IF` formulas keyed to the selector.
- **Football Field Table:** Combine Bear/Bull bounds, inner $3 \times 3$ `MIN`/`MAX` sensitivity bounds ($WACC \in [12.2\%, 13.2\%]$, $g \in [4.5\%, 5.5\%]$), Monte Carlo $P_{10}$–$P_{90}$ and $\hat{P}(V > 160)$, and Week 9 Peer Multiples and DDM into the consensus overlap range.

### Part C — Brand Valuation via Relief from Royalty

1. Pull FY2026–FY2030 Base Case branded revenue from `'NovaTech Data'`.
2. Multiply by `$B$4` ($r_{\text{royalty}}$) and `(1 - 'NovaTech Data'!$B$16)` ($1 - \tau = 75\%$) to obtain annual after-tax royalty saved.
3. Compute discount factors `=1/(1+'NovaTech Data'!$B$11)^t` and present values.
4. Sum explicit PVs and add discounted Year-5 Gordon Growth $TV$ to obtain **Total Brand Value**, reconcile **Base EV** (`Base Value/Share * Shares + Net Debt`), and compute **Brand Value/Share** and **Brand Share of EV**.
5. Toggle `B4` to `2%` ($\text{Rs. } 1{,}906\text{ cr}$) and `4%` ($\text{Rs. } 3{,}811\text{ cr}$), then reset to `3%` ($\text{Rs. } 2{,}858\text{ cr}$).

> [!summary] Week 11 Synthesis — Answering the Core Advisory Dilemma
> Executive valuation deliverables must report an **honest valuation range with explicit probabilities and key risk drivers**, never an isolated point estimate:
> - **Top Risk Drivers (Tornado):** $WACC$ ($\text{Rs. } 62$ swing), $g$ ($\text{Rs. } 47$), fixed asset turnover ($\text{Rs. } 43$), and $\text{COGS\%}$ ($\text{Rs. } 39$).
> - **Operational Scenarios:** $\text{Rs. } 138$ (Bear) to $\text{Rs. } 228$ (Bull); $\text{Rs. } 160$ market price prices in heavy competitive headwinds.
> - **Monte Carlo Odds:** $80\%$ confidence interval $\text{Rs. } 165\text{--}217$; $\hat{P}(V > 160) \approx 94\%$ conditional on fixed $WACC$ and $g$.
> - **Brand Moat:** $\text{Rs. } 2{,}858\text{ crore}$ ($\approx \text{Rs. } 57/\text{share}$, $26\%$ of $EV$) at $3\%$ royalty—strictly a slice of $EV$.
> - **Client Summary Range:** **Rs. 165 to Rs. 200 per share** (within the $\text{Rs. } 167\text{--}207$ overlap zone), indicating undervaluation at $\text{Rs. } 160$ unless operating risk exceeds available evidence.

**Week 12** packages this integrated, stress-tested valuation pipeline into an automated workflow and executive dashboard that translates valuation distributions and risk metrics into disciplined **Buy / Hold / Sell** recommendations.

---

# Skeleton Index

## 11.1 Valuation Sensitivity Analysis: Tornado Charts and Two-Way Grids

### Why Some Inputs Matter Far More Than Others
**Point Estimate Fragility and Perpetuity Elasticity**
- Explain why a single DCF point estimate conceals valuation risk, define the "surface area of being wrong," and identify the four major operational and macro input categories inside an integrated DCF model.
- State the constant-growth perpetuity valuation identity and contrast the mathematical elasticity of numerator changes versus denominator changes.
- Analyze geometrically how enterprise value responds as $WACC$ approaches $g$ from above versus when $WACC$ rises, and explain the directional asymmetry produced by equal upward and downward shifts in $WACC$.

**Worked Example: Numerator Linearity vs. Denominator Non-Linearity in a Perpetuity Model**
- Consider a simplified perpetual valuation model for a firm whose expected next-year free cash flow is $CF_1 = \text{Rs. } 100\text{ crore}$, with a baseline weighted average cost of capital $WACC = 12.7\%$ and a long-run perpetual growth rate $g = 5.0\%$. (1) Compute the baseline enterprise value $V_0$. (2) Evaluate the new enterprise value $V_1$ and percentage gain if long-run growth $g$ increases by $1$ percentage point (to $6.0\%$), holding $CF_1$ and $WACC$ constant. (3) Contrast this with $V_2$, the enterprise value if next-year cash flow $CF_1$ increases by $1\%$ (to $\text{Rs. } 101\text{ crore}$), holding $WACC$ and $g$ constant.

### One-Way Sensitivity Analysis and Tornado Charts
**Definitions, Procedure, and Interpretation**
- Define the base case, *ceteris paribus* one-way sensitivity analysis, and total swing, explaining the connection to finite-difference partial derivatives.
- State the five-step procedure for constructing a valuation tornado chart.
- Explain how inversely related inputs behave when mapping low and high input bounds to valuation outputs.

**Worked Example: NovaTech One-Way WACC Swing and Tornado Chart Prioritization**
- NovaTech's integrated DCF model yields a base-case equity value of $\text{Rs. } 191\text{ per share}$ at $WACC = 12.7\%$ and $g = 5.0\%$. Testing $WACC$ across a $\pm 1.0$ percentage point range gives a share value of $\text{Rs. } 226$ at $WACC = 11.7\%$ and $\text{Rs. } 164$ at $WACC = 13.7\%$. Across eight key tested inputs, NovaTech's one-way sensitivity outputs are: Rank 1 $WACC$ ($11.7\%$ to $13.7\%$, range $164$ to $226$); Rank 2 Long-run growth $g$ (range $170$ to $217$, swing $47$); Rank 3 Fixed asset turnover (swing $43$); Rank 4 COGS % / gross margins (swing $39$); Rank 5 Unit volume growth (range $183$ to $197$, swing $14$); Ranks 6–8 Price growth, inventory days, and minor working-capital levers (swing $< 10$ each). (1) Calculate the total swing for $WACC$ and interpret its position in the tornado hierarchy. (2) Explain economically why faster unit volume growth creates a small swing of only $\text{Rs. } 14\text{ per share}$. (3) Explain how an analyst should use this tornado chart to allocate due diligence effort.

### Two-Way Sensitivity Grids (Matrices)
**Simultaneous Driver Testing, EV-to-Equity Bridge, and Decision Zoning**
- Explain the limitation of one-way sensitivity analysis that motivates constructing a two-way sensitivity grid.
- Distinguish between Enterprise Value and Equity Value, and state the five-year DCF per-share valuation equation evaluated inside each cell of a $WACC \times g$ sensitivity grid (identifying every variable and term).
- Distinguish between Profit Margin and Margin of Safety in financial valuation.
- Evaluate the common misconception regarding what a two-way sensitivity grid can and cannot tell an analyst about likelihood or correctness.

**Worked Example: NovaTech $5 \times 5$ Two-Way Sensitivity Grid and Decision Colour Zoning**
- NovaTech's base-case Free Cash Flows to the Firm ($FCFF$) for FY2026–FY2030 are $\text{Rs. } 544.8$, $673.2$, $795.6$, $961.7$, and $1{,}113.5\text{ crore}$, with Net Debt $= \text{Rs. } 1{,}600\text{ crore}$, Shares Outstanding $= 50\text{ crore}$, and a current market trading price of $\text{Rs. } 160\text{ per share}$. A $5 \times 5$ two-way sensitivity grid tests $WACC \in \{11.7\%, 12.2\%, 12.7\%, 13.2\%, 13.7\%\}$ down the rows against long-run growth $g \in \{4.0\%, 4.5\%, 5.0\%, 5.5\%, 6.0\%\}$ across the columns. (1) Verify the equity value per share at the center base case ($WACC = 12.7\%, g = 5.0\%$), the pessimistic bottom-left corner ($WACC = 13.7\%, g = 4.0\%$), and the optimistic top-right corner ($WACC = 11.7\%, g = 6.0\%$). (2) Interpret the decision colour zones defined relative to the Rs. 160 price benchmark: Green ($> \text{Rs. } 190$), Yellow ($\text{Rs. } 160$ to $\text{Rs. } 190$), and Red ($< \text{Rs. } 160$). (3) Explain the risk signal revealed by the location of the Red zone.

### Practical Applications, Pitfalls, and Best-Practice Workflow
**Applications, Errors, and Disciplined Process**
- Identify three major domains of corporate finance where sensitivity analysis is applied and explain how each uses tornado charts or two-way grids.
- Identify and explain four widespread errors valuers must avoid when running sensitivity analyses.
- Outline the four-step best-practice workflow for executing robust sensitivity analysis.

## 11.2 Scenario Analysis, Valuation Ranges, and the Football Field Chart

### Sensitivity Analysis vs. Scenario Analysis
**Correlated Shocks, Method Comparison, and Narrative Coherence**
- Explain how a real-world competitive shock cascades across the Income Statement, Balance Sheet, and Cash Flow Statement, and compare one-way sensitivity analysis and scenario analysis across mechanism, narrative foundation, operational realism, and primary analytical question.
- Distinguish between sensitivity analysis, scenario analysis, and Monte Carlo simulation as distinct valuation stress-testing frameworks.
- Define a financial scenario and state the foundational rule of narrative coherence.

### Designing the Scenario Triad: Dynamic Drivers vs. Structural Constants
**Scenario Architecture**
- Define the three standard scenarios in the scenario triad and distinguish plausible boundaries from unrealistic extremes.
- Distinguish between dynamic drivers and structural constants in scenario modeling, giving examples of each, and justify why structural constants are held fixed across scenarios.

**Worked Example: Constructing NovaTech's Bear, Base, and Bull Scenarios and Decoding Market Expectations**
- Using NovaTech's linked DCF framework with structural constants locked at $WACC = 12.7\%$, $g = 5.0\%$, corporate tax rate $\tau = 25\%$, Net Debt $= \text{Rs. } 1{,}600\text{ crore}$, and $50\text{ crore}$ shares outstanding, three scenarios are specified:
  - Bear Case (*Price War*): Unit volume growth (FY2026–FY2030) $= 6\%, 5\%, 4\%, 3\%, 3\%$; Price growth $= 1.0\%$; COGS $= 66\%$; Inventory days $= 70$; FCFF $= 497.1,\; 684.3,\; 749.6,\; 804.5,\; 804.5\text{ Rs. cr}$; FY2030 Revenue $= \text{Rs. } 10{,}325\text{ cr}$.
  - Base Case (*Steady Execution*): Unit volume growth $= 9\%, 8\%, 7\%, 5\%, 3\%$; Price growth $= 2.0\%$; COGS $= 65\%$; Inventory days $= 63$; FCFF $= 544.8,\; 673.2,\; 795.6,\; 961.7,\; 1{,}113.5\text{ Rs. cr}$; FY2030 Revenue $= \text{Rs. } 12{,}032\text{ cr}$.
  - Bull Case (*Strong New Range*): Unit volume growth $= 11\%, 10\%, 8\%, 6\%, 4\%$; Price growth $= 2.5\%$; COGS $= 64\%$; Inventory days $= 55$; FCFF $= 663.6,\; 707.3,\; 907.9,\; 1{,}110.9,\; 1{,}305.1\text{ Rs. cr}$; FY2030 Revenue $= \text{Rs. } 13{,}158\text{ cr}$.
  (1) Walk through the five-step narrative construction of the Bear Case and compute the Bear, Base, and Bull intrinsic equity values per share. (2) Overlay NovaTech's current market trading price of $\text{Rs. } 160\text{ per share}$ onto the resulting valuation range and decode what the market is implicitly pricing in.

### Three Common Scenario Traps and Diagnostic Rules
**Pitfalls, Checklist, and Context-Dependent Depth**
- Identify and explain three common scenario modeling traps.
- State the three diagnostic rules every financial scenario model must satisfy.
- Discuss whether there is a mandatory sequence between sensitivity and scenario analysis, and explain how information access and model granularity differ between public equity research analysts and private investment bankers.

### Synthesizing Multiple Valuation Methods: The Football Field Chart
**Multi-Method Convergence**
- Define a football field chart and its valuation overlap zone.

**Worked Example: NovaTech's Five-Method Football Field Chart and Consensus Valuation Range**
- NovaTech's valuation ranges across five methodologies (with current market price $= \text{Rs. } 160\text{ per share}$) are: DCF Scenarios (Bear to Bull): $\text{Rs. } 138\text{--}228$; Two-Way Sensitivity (inner $3 \times 3$: $WACC\; 12.2\%\text{--}13.2\%$, $g\; 4.5\%\text{--}5.5\%$): $\text{Rs. } 167\text{--}222$; Monte Carlo Simulation ($10\text{th}$ to $90\text{th}$ percentile): $\text{Rs. } 165\text{--}217$; Peer Trading Multiples (Week 9): $\text{Rs. } 163\text{--}207$; Two-Stage Dividend Discount Model (Week 9): narrow anchor at $\text{Rs. } 169$. Identify the valuation overlap zone, state the definitive client summary range, and interpret what the Rs. 160 market price implies relative to fundamental consensus.

### Building a Valuation Range via Relative Valuation (Review Session Case Study)
**Peer Multiples, Value Definitions, and the Enterprise-to-Equity Bridge**
- Distinguish between Book Value of Equity, Market Value (Market Capitalization), and Intrinsic Value.
- State the formulas for $P/\text{Revenue}$, $EV/\text{EBITDA}$, $P/E$, and $P/B$, justify using peer medians over means, and explain the adjustment required when converting an implied value from $EV/\text{EBITDA}$ into an equity valuation range.

**Worked Example: Relative Valuation Range for Private Company XYZ FMCG**
- A private Indian consumer goods company, XYZ FMCG, reports Revenue $= \text{Rs. } 1{,}000\text{ crore}$, EBITDA $= \text{Rs. } 250\text{ crore}$, Profit After Tax (PAT) $= \text{Rs. } 120\text{ crore}$, Book Value of Equity $= \text{Rs. } 750\text{ crore}$, and Debt $= \text{Rs. } 500\text{ crore}$ (assuming zero excess cash). Across eight listed Indian FMCG peers, the median industry multiples are $P/\text{Revenue} = 5.473\times$, $EV/\text{EBITDA} = 24.648\times$, $P/E = 40.1\times$, and $P/B = 6.912\times$. Compute the implied Equity Value under each multiple and formulate a negotiation valuation range for XYZ FMCG's owners.

## 11.3 Monte Carlo Simulation and Model Reliability Audits

### Core Concepts and Simulation Mechanics
**From Discrete Scenarios to Continuous Distributions**
- Identify the critical decision question that discrete scenario analysis leaves unanswered, contrast single-project Monte Carlo simulation with whole-company valuation simulation, and explain how Monte Carlo simulation resolves the probability gap.
- Define trial, input distribution, percentile, and empirical probability (stating the empirical probability expression).

### Parameterizing NovaTech's Simulation
**Variable Classification and Output Interpretation**
- Explain how analysts classify model variables before running a Monte Carlo simulation rather than randomizing every cell.

**Worked Example: Interpreting NovaTech's 10,000-Trial Monte Carlo Valuation Output**
- Running $N = 10{,}000$ trials of NovaTech's DCF model (with unit volume growth and COGS % varying simultaneously via symmetric Normal distributions) produces the following trial counts across Rs. 20 price bands: $120\text{--}140$: $49$; $140\text{--}160$: $594$; $160\text{--}180$: $2{,}471$; $180\text{--}200$: $3{,}764$; $200\text{--}220$: $2{,}343$; $220\text{--}240$: $660$; $240\text{--}260$: $114$; $260\text{--}280$: $5$ (Total $= 10{,}000$). Additional summary metrics: Mean $= \text{Rs. } 190.3$, Standard Deviation $= \text{Rs. } 20.5$, $5\text{th}$ percentile $= \text{Rs. } 157.2$, $10\text{th}$ percentile $= \text{Rs. } 164.6$, $25\text{th}$ percentile $= \text{Rs. } 176.4$, Median $= \text{Rs. } 189.8$, $75\text{th}$ percentile $= \text{Rs. } 203.7$, $90\text{th}$ percentile $= \text{Rs. } 217.1$, $95\text{th}$ percentile $= \text{Rs. } 224.7$, and $\hat{P}(V > 224) = 5.4\%$. Current market price $= \text{Rs. } 160\text{ per share}$; Week 8 deterministic DCF $= \text{Rs. } 224\text{ per share}$. (1) Compute the empirical probabilities that NovaTech's intrinsic value falls below Rs. 160 and exceeds Rs. 160. (2) Identify the modal band, explain the relationship between mean and median, and state the $80\%$ empirical confidence interval. (3) Evaluate downside risk at Rs. 160 and assess how realistic the Week 8 deterministic valuation of Rs. 224 appears in light of the simulation.

### Critical Limitations and the Five-Point Reliability Audit
**Analytical Caveats and Audit Checklist**
- Explain the conditionality trap in interpreting Monte Carlo empirical probabilities.
- Analyze the effect of holding $WACC$ and $g$ fixed during a Monte Carlo simulation on the resulting valuation distribution and upside probability, and state the boundary guardrail required when both are simulated.
- Distinguish between sampling stability and model accuracy when increasing the number of simulation trials.
- State the five-point reliability audit checklist required before using simulation outputs for valuation or capital allocation decisions.

## 11.4 Intangible Asset and Brand Valuation: The Relief from Royalty Method

### Why Brands Do Not Appear on Balance Sheets
**Accounting Treatment, Overloaded Terms, and Economic Levers**
- Contrast how accounting standards (such as IFRS) treat acquired brands versus internally generated brands on the balance sheet—explaining expensing versus capitalising—and state the underlying accounting rationale.
- Distinguish between accounting Goodwill and colloquial brand reputation, and contrast intangible asset amortisation with physical asset depreciation and loan amortisation.
- Define an intangible asset and explain the two economic levers through which a brand creates financial value.
- Critique the claim that the entire gap between market capitalization and book equity represents brand value.

### Three Standard Approaches to Valuing Intangible Assets
**Cost, Market, and Income Frameworks**
- Compare the Cost Approach, Market Approach, and Income Approach for valuing intangible assets in terms of their core valuation question, primary strength, and critical weakness.

### The Relief from Royalty Method: Mechanics and Formulas
**Owning vs. Renting Intuition, Formulas, and Benchmarking**
- Explain the "owning versus renting" counterfactual mechanism behind the Relief from Royalty method, define a corporate royalty rate, and explain why the corporate tax rate must be incorporated into annual royalty savings.
- State the three governing equations of the Relief from Royalty method—annual after-tax royalty saved, terminal brand value, and total brand value—identifying every variable and parameter.
- Explain how market royalty rates are benchmarked from observable licensing contracts and why brand profile matching is essential.

**Worked Example: Valuing the NovaTech Brand via Relief from Royalty and Testing Royalty Sensitivity**
- NovaTech's base-case branded revenue forecast (Rs. crore) for FY2026–FY2030 is $8{,}894.4$, $9{,}798.1$, $10{,}693.6$, $11{,}452.9$, and $12{,}032.4$. Given a benchmark royalty rate $r_{\text{royalty}} = 3.0\%$, corporate tax rate $\tau = 25\%$, $WACC = 12.7\%$, long-run perpetual growth $g = 5.0\%$, base-case Enterprise Value $\approx \text{Rs. } 11{,}129\text{ crore}$ ($\sim \text{Rs. } 11{,}150\text{ crore}$ rounded), and $50\text{ crore}$ shares outstanding: (1) Compute the annual pre-tax royalty avoided, after-tax royalty saved, discount factor, and present value for FY2026–FY2030. (2) Calculate the terminal value at FY2030, its present value, total brand value, brand value per share, and the brand's share of total Enterprise Value. (3) Determine how NovaTech's brand value shifts if the defensible royalty rate is $2.0\%$ or $4.0\%$ instead of $3.0\%$.

### The Cardinal Rule of Brand Valuation and Four Fatal Pitfalls
**Relationship to Enterprise Value and Common Mistakes**
- State the cardinal corporate finance rule governing the relationship between brand value and Enterprise Value, and explain the valuation error caused by violating it.
- Identify and explain four common mistakes analysts must avoid when applying the Relief from Royalty method.
- Explain how an analyst should combine the Cost, Market, and Relief from Royalty approaches into a complete intangible valuation framework.

## 11.5 Experiential Learning (EL) Lab Framework and Excel Methodology

### Workbook Architecture and Conventions
**Sheet Layout and Color Coding**
- Describe the three-sheet separation (`ReadMe`, `NovaTech Data`, `Model`) and the cell color-coding conventions used in the Week 11 Experiential Learning workbook.

### Formula Patterns Across Parts A, B, and C
**Part A — Two-Way Sensitivity Grid ($WACC \times g$)**
- Explain how mixed cell referencing enables a single copyable Excel formula (using `NPV`) for a $5 \times 5$ two-way sensitivity grid, and contrast this with Excel's What-If Data Table method for a full three-statement DCF model.

**Part B — Coordinated Scenarios and Football Field Synthesis**
- Explain how to implement a dynamic scenario switcher in Excel using Data Validation and conditional formulas, and how to assemble the five-row Football Field summary table.

**Part C — Brand Valuation via Relief from Royalty and Executive Synthesis**
- Trace the step-by-step Excel computation sequence for Part C (Relief from Royalty brand valuation, Base Enterprise Value reconciliation, brand share of EV, and royalty-rate toggling).
- Evaluate and justify whether an analyst presenting to a corporate board or client should deliver a single definitive valuation figure or a structured range with probabilities attached.
