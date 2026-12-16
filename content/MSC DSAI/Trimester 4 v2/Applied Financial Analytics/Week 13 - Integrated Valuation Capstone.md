# 13.1 Capstone Overview: Synthesising the Valuation Toolkit

Week 13 integrates the full **Applied Financial Analytics – I** toolkit into an end-to-end corporate valuation of a listed firm: **Part I (Weeks 1–3)** provides financial statement decomposition, accrual-to-cash reconciliation, and ratio diagnostics; **Part II (Weeks 4–6)** provides discounting, capital allocation, and risk-adjusted hurdle rates; and **Part III (Weeks 7–12)** provides Discounted Cash Flow ($\text{DCF}$) valuation, comparable multiples, dynamically linked three-statement modelling, sensitivity/scenario stress testing, and automated decision rules.

The subject of this capstone is **Maruti Suzuki India Limited**, India's largest passenger vehicle manufacturer, accounting for roughly half of India's car exports. In **FY2026** (Indian fiscal year ended 31 March 2026), Maruti Suzuki sold over $24\text{ lakh}$ vehicles ($1\text{ lakh} = 10^5$, including nearly $4.5\text{ lakh}$ exports), generating revenue above $\text{Rs. } 1{,}83{,}000\text{ crore}$ ($1\text{ crore} = 10^7$) and net profit exceeding $\text{Rs. } 14{,}400\text{ crore}$. At the **NSE close** (final market-clearing price on India's National Stock Exchange) on 18 November 2026, shares traded at $\text{Rs. } 12{,}632$—approximately **$27\text{x}$ trailing earnings** ($\text{Rs. } 27$ paid per $\text{Rs. } 1$ of trailing twelve-month net profit). Because headline scale and trailing earnings do not establish whether a stock is undervalued or overvalued, the analysis addresses one decision question: **at $\text{Rs. } 12{,}632$ per share, should an investor Buy, Hold, or Sell Maruti Suzuki?**

To produce an institutional **investment committee memo** (a structured pitch defending a Buy/Hold/Sell verdict to portfolio managers), the capstone proceeds through four sequential analytical stages and an Excel implementation lab:

1. **Historical Analysis and Business Narrative (Lesson 30, Part 1 — Section 13.2):** Decompose three years of financial statements (FY2024–FY2026) into core operational drivers versus financial structures to establish business quality and implied market expectations.
2. **Integrated Driver-Based Forecasting (Lesson 30, Part 2 — Section 13.3):** Enforce **narrative-to-numbers discipline** by mapping strategic claims into explicit drivers inside a dynamically linked five-year model (FY2027–FY2031) spanning the Income Statement, Balance Sheet, and Cash Flow Statement, verifying zero balance checks and deriving **Free Cash Flow to the Firm ($\text{FCFF}$)** (unlevered operating cash flow available to all capital providers after plant and working-capital reinvestment).
3. **Multi-Method Valuation (Lesson 31, Part 1 — Section 13.4):** Estimate Maruti's **Weighted Average Cost of Capital ($\text{WACC}$)**, compute intrinsic share value via **$\text{DCF}$**, benchmark relative market pricing via peer **Price-to-Earnings ($\text{P/E}$)** and **Enterprise Value-to-$\text{EBITDA}$ ($\text{EV/EBITDA}$)** multiples, and **triangulate** the divergence between intrinsic and relative methods.
4. **Risk Assessment and Investment Recommendation (Lesson 31, Part 2 — Section 13.5):** Rank individual levers via one-way sensitivity (**tornado analysis**), map macroeconomic co-movement via a two-way sensitivity matrix, bundle correlated operational drivers into **Bear, Base, and Bull scenarios**, and apply an explicit **Margin of Safety** rule with rupee-quantified risks and objective revision triggers.
5. **Integrated Valuation Workbook Architecture (Capstone EL Lab — Section 13.6):** Implement the entire four-stage pipeline in Excel (`AFA1_Week13_Lab_Data.xlsx`) using non-circular formulas, zero balance checks, and dynamic scenario switching.

> [!note] The Capstone Philosophy: Process Over Point Estimates
> A valuation model enforces internal consistency between qualitative business strategy and mathematical cash flows, exposes what the current stock price implicitly assumes about the future, and anchors an investment call on a transparent valuation range and quantified downside risks rather than a single unverified point estimate.

Stage 1 begins by decomposing Maruti Suzuki's FY2024–FY2026 published financial statements.

---

# 13.2 Reading Financial Statements and Constructing the Business Narrative

Headline **topline revenue** (total sales billed to customers before deducting costs)—such as Maruti Suzuki's $\text{Rs. } 1{,}83{,}266\text{ crore}$ in FY2026—cannot diagnose business health in isolation. Identical percentage revenue growth can arise from rising physical unit demand, inflationary price increases, product-mix shifts toward higher-priced models, or changes in corporate consolidation scope. Historical statement analysis separates causal operating economics from accounting and balance-sheet effects before any forward projection is built.

## Operational Drivers vs. Financial Structures

Every corporate Income Statement (flows over a fiscal period) and Balance Sheet (stock snapshot at period-end) reflects two distinct engines that must be evaluated separately:
- **Operational Drivers:** Core manufacturing and commercial economics—physical unit volumes, pricing power, product mix, operating cost structure, and asset reinvestment requirements.
- **Financial Structures:** Treasury and capital-structure management—cash reserves, marketable non-operating investments, debt borrowings, and resulting balance-sheet leverage.

Conflating these engines distorts capital-efficiency diagnostics: holding large low-yielding treasury cash dilutes headline return on shareholders' equity even when factory operations are highly profitable, whereas high debt leverage (Week 2 DuPont analysis) can inflate return on equity despite weak underlying unit economics.

## The Four Pillars of Financial Statement Analysis

### Pillar 1: Revenue Mechanics (Volume, Segment Mix, and Price Realisation)

For an automotive manufacturer, operating revenue links physical throughput to per-unit commercial pricing.

> [!abstract] Definition: Automotive Revenue Decomposition
> For any fiscal period $t$, total operating revenue ($\text{Revenue}_t$) equals total physical units sold ($\text{Volume}_t$) multiplied by average revenue collected per vehicle ($\text{Realisation}_t$):
> $$
> \text{Revenue}_t = \text{Volume}_t \times \text{Average Revenue per Vehicle}_t
> $$
> In Indian automotive reporting, with $\text{Volume}_t$ in lakhs ($1\text{ lakh} = 10^5$) and $\text{Realisation}_t$ in $\text{Rs. lakh}$ per vehicle, converting to $\text{Rs. crore}$ ($1\text{ crore} = 10^7$) uses $1\text{ lakh} \times 1\text{ lakh} = 10^{10} = 1{,}000\text{ crore}$:
> $$
> \text{Revenue}_t\ (\text{Rs. crore}) = \text{Volume}_t\ (\text{lakh}) \times \text{Realisation}_t\ (\text{Rs. lakh}) \times 1{,}000
> $$

Decomposing revenue separates growth drivers with different durability:
- **Volume growth** backed by assembly capacity and dealer reach reflects durable market expansion.
- **Price and mix growth** combines sticker-price increases (which face affordability and input-cost limits) with **product-mix shift** (e.g., consumer migration from $\text{Rs. } 5\text{ lakh}$ hatchbacks to $\text{Rs. } 12\text{ lakh}$ SUVs, lifting average realisation even at constant individual model prices).

Domestic and export volumes carry distinct pricing, currency exposure, margin profiles, and demand cycles, requiring separate tracking.

### Pillar 2: Profitability Trends and Reporting Basis Normalisation

Revenue growth generates equity value only if incremental sales convert into operating profit, measured via the **$\text{EBITDA}$ margin**:

$$
\text{EBITDA Margin}_t = \frac{\text{EBITDA}_t}{\text{Revenue}_t}
$$

Here, **$\text{EBITDA}_t$** (*Earnings Before Interest, Taxes, Depreciation, and Amortisation*) measures pre-tax operating profit before financing costs and non-cash write-downs of capitalised assets ($\text{D\&A}$). Subtracting $\text{D\&A}$ yields **$\text{EBIT}_t$** (*Earnings Before Interest and Taxes*, or core operating profit). *(Terminology distinction: Income Statement **depreciation** allocates historical fixed-asset costs like plant machinery, and **intangible amortisation** allocates software or patent costs—both non-cash charges—whereas **loan amortisation** is scheduled cash repayment of debt principal.)*

When $\text{EBITDA}$, $\text{EBIT}$, or **net profit** (residual earnings after interest and taxes) grows significantly slower than revenue, rising input costs (steel, aluminium, semiconductors), elevated depreciation from newly commissioned plants, or higher tax rates are compressing margins, signalling deteriorating quality of growth.

Multi-year tables must also be audited for **reporting scope changes**: a **standalone financial statement** covers only the parent legal entity, whereas a **consolidated financial statement** merges the parent and controlled subsidiaries. Mergers and **restatements** (retrospective revisions aligning prior years to a new corporate boundary) alter year-over-year comparability. For Maruti Suzuki, FY2025 and FY2026 standalone statements were restated to incorporate the December 2025 merger of **Suzuki Motor Gujarat (SMG)**—bringing SMG's plants and depreciation into Maruti's standalone boundary—while FY2024 remains pre-merger standalone. Analysts must flag reporting-scope shifts before extrapolating trends or depreciation jumps.

### Pillar 3: Capital Health — ROIC, Economic Profit Spread, and Cash Drag on ROE

To isolate core factory productivity from treasury cash and debt financing, after-tax operating profit (**$\text{NOPAT}$**) is measured relative to operating **Invested Capital ($\text{IC}$)**.

> [!abstract] Definition: Invested Capital, ROIC, and Economic Profit Spread
> **Net Operating Profit After Tax ($\text{NOPAT}$)** measures unlevered after-tax operating earnings generated purely by core operations, excluding non-operating investment income and debt interest:
> $$
> \text{NOPAT} = \text{EBIT} \times (1 - T)
> $$
> where $\text{EBIT}$ is post-depreciation operating profit and $T$ is the effective corporate tax rate.
>
> **Invested Capital ($\text{IC}$)** measures net operating assets deployed in the business, computed identically from the operating-asset or financing side via the balance sheet identity ($\text{Assets} = \text{Liabilities} + \text{Equity}$):
> $$
> \text{IC} = \text{Fixed Assets} + \text{Net Working Capital} = \text{Debt} + \text{Shareholders' Equity} - \text{Cash \& Investments}
> $$
> **Return on Invested Capital ($\text{ROIC}$)** and the **Economic Profit Spread** over the firm's **Weighted Average Cost of Capital ($\text{WACC}$)** are:
> $$
> \text{ROIC} = \frac{\text{NOPAT}}{\text{IC}}, \qquad \text{Economic Profit Spread} = \text{ROIC} - \text{WACC}
> $$

Three distinct usages of **"capital"** must be kept separate: **Invested Capital ($\text{IC}$)** is the total *stock* of long- and short-term net operating assets on the balance sheet; **Net Working Capital ($\text{NWC}$)** is the *short-term* operating liquidity stock (inventories and receivables minus payables); and **Capital Expenditure ($\text{CapEx}$)** is the *annual cash flow* spent acquiring fixed assets.

A wide, persistent positive spread ($\text{ROIC} > \text{WACC}$) indicates a **durable competitive moat**—structural advantages (scale, brand, distribution, or cost leadership) preventing competitors from eroding excess economic returns. Comparing $\text{ROIC}$ to headline **Return on Equity ($\text{ROE} = \text{Net Profit} / \text{Shareholders' Equity}$)** exposes **cash drag**: if a near-debt-free firm holds large cash and financial investments earning low treasury yields (e.g., $6\%$), insolvency risk is minimal, but the low-yielding cash dilutes total equity returns, pulling headline $\text{ROE}$ well below core operating $\text{ROIC}$.

### Pillar 4: Enterprise Value vs. Market Capitalisation

An equity share bundles claims on core operating factories and net financial assets (cash/investments minus debt). Valuing core operations consistently across firms with different cash and debt levels requires separating **Enterprise Value ($\text{EV}$)** from **Market Capitalisation**.

> [!abstract] Definition: Enterprise Value (EV)
> **Market Capitalisation** (**Equity Value**, $\text{Share Price} \times \text{Shares Outstanding}$) is the live market value of common equity. **Enterprise Value ($\text{EV}$)** measures the market valuation of *core operating assets* across all capital providers:
> $$
> \text{EV} = \text{Market Capitalisation} + \text{Debt} - \text{Cash \& Non-Operating Investments}
> $$

Two core distinctions apply:
- **Enterprise Value vs. Equity Value:** Equity Value captures shareholders' claim to both operations and net cash/debt; $\text{EV}$ isolates pure operating assets (acquiring the entire firm requires paying Market Capitalisation plus assuming Debt, offset by Cash & Non-Operating Investments acquired).
- **Book Value vs. Market Value vs. Intrinsic Value:** **Shareholders' Equity** on the balance sheet is backward-looking accounting *book value*; **Market Capitalisation** is the live exchange *market value*; **Intrinsic Value** is the fundamental present-value estimate of future cash flows.

Using $\text{Market Cap} / \text{EBITDA}$ instead of $\text{EV} / \text{EBITDA}$ mixes an equity-level numerator (which includes surplus cash) with an operating-level denominator, systematically overstating valuation multiples for cash-rich firms.

## Worked Example: Decomposing Maruti Suzuki's Historical Financial Narrative (FY2024–FY2026)

> [!example] Example: Reading Maruti Suzuki's FY2024–FY2026 Standalone Statements
> You are given Maruti Suzuki India Limited's standalone financial summary (all monetary figures in $\text{Rs. crore}$ unless stated; FY2025 and FY2026 are restated for the December 2025 Suzuki Motor Gujarat merger, while FY2024 is original standalone):
>
> | Metric | FY2024 | FY2025 | FY2026 |
> |---|---:|---:|---:|
> | Vehicles sold (lakh) | $21.353$ | $22.343$ | $24.227$ |
> | — Domestic (lakh) | — | — | $19.75$ ($+12\%$ over 2 yrs) |
> | — Exports (lakh) | — | — | $4.48$ ($+22\%$ over 2 yrs) |
> | Revenue from operations | $1{,}40{,}933$ | $1{,}52{,}868$ | $1{,}83{,}266$ |
> | EBITDA | $16{,}449$ | $20{,}217$ | $21{,}524$ |
> | Depreciation & Amortisation (D&A) | $3{,}022$ | $5{,}607$ | $6{,}740$ |
> | Other income | $3{,}807$ | $4{,}997$ | $4{,}318$ |
> | Net profit | $13{,}209$ | $14{,}298$ | $14{,}445$ |
> | EPS (Rs.) | $420.14$ | $454.75$ | $459.46$ |
>
> **Balance Sheet as of 31 March 2026 ($\text{Rs. crore}$):** Fixed Assets (incl. CWIP, i.e., *Capital Work-in-Progress* representing plants and tooling under construction) $= 44{,}350$; Net Working Capital $= -13{,}904$; Cash & Investments $= 74{,}766$; Debt $= 102$; Shareholders' Equity $= 1{,}05{,}110$.
>
> **Market Data (18 Nov 2026):** Share price $= \text{Rs. } 12{,}632$; Shares outstanding $= 31.44\text{ crore}$; Market Capitalisation $= \text{Rs. } 3{,}97{,}153\text{ crore}$. Assume a $25\%$ effective tax rate and an initial cost of capital range of $8\%$–$10\%$.
>
> Perform a complete four-pillar diagnostic:
> 1. Decompose FY2024–FY2026 revenue growth into volume and price/mix components, and interpret domestic vs. export dynamics.
> 2. Analyse profitability trends and $\text{EBITDA}$ margin trajectory from FY2024 to FY2026.
> 3. Compute FY2026 $\text{NOPAT}$, Invested Capital, $\text{ROIC}$, economic profit spread, cash share of equity, and headline $\text{ROE}$.
> 4. Compute FY2026 Enterprise Value ($\text{EV}$) and compare $\text{EV}/\text{EBITDA}$ against the distorted $\text{Market Cap}/\text{EBITDA}$ ratio.

**Solution:**

*(Note: **Other income** represents non-operating treasury interest/investment gains on cash holdings, and **$\text{EPS}$** is Earnings Per Share $= \text{Net Profit} / \text{Shares Outstanding}$, e.g., $14{,}445 / 31.44 \approx \text{Rs. } 459.46$.)*

**1. Revenue Mechanics (Volume vs. Price/Mix):**
Using $\text{Realisation} = \text{Revenue} / (\text{Volume} \times 1{,}000)$:

$$
\begin{aligned}
\text{Realisation}_{\text{FY24}} &= \frac{1{,}40{,}933}{21.35323 \times 1{,}000} = \text{Rs. } 6.60\text{ lakh/vehicle} \\
\text{Realisation}_{\text{FY26}} &= \frac{1{,}83{,}266}{24.22713 \times 1{,}000} = \text{Rs. } 7.56\text{ lakh/vehicle}
\end{aligned}
$$

Decomposing two-year revenue growth:

$$
\begin{aligned}
\text{Total Revenue Growth} &= \frac{1{,}83{,}266}{1{,}40{,}933} - 1 = 30.0\% \\
\text{Volume Growth} &= \frac{24.227}{21.353} - 1 = 13.5\% \\
\text{Price/Mix Growth} &= \frac{7.56}{6.60} - 1 = 14.5\%
\end{aligned}
$$

Multiplicatively, $1.135 \times 1.145 \approx 1.300$ ($+30.0\%$). Physical volume contributed $13.5\%$—led by exports ($+22\%$ over two years to $4.48\text{ lakh}$ units) outpacing domestic sales ($+12\%$ to $19.75\text{ lakh}$ units)—while pricing and SUV mix-upgrading contributed $14.5\%$.

**2. Profitability Trends and Margin Compression:**

$$
\begin{aligned}
\text{EBITDA Margin}_{\text{FY24}} &= \frac{16{,}449}{1{,}40{,}933} = 11.7\% \\
\text{EBITDA Margin}_{\text{FY25}} &= \frac{20{,}217}{1{,}52{,}868} = 13.2\% \\
\text{EBITDA Margin}_{\text{FY26}} &= \frac{21{,}524}{1{,}83{,}266} = 11.7\%
\end{aligned}
$$

On the identical post-SMG restated basis between FY2025 and FY2026, revenue grew $19.9\%$, whereas $\text{EBITDA}$ rose only $6.5\%$ ($21{,}524 / 20{,}217 - 1 = 6.46\%$) and net profit rose $1.0\%$. $\text{EBITDA}$ margin compressed by **$150\text{ bps}$** ($1.5\text{ pp}$) from $13.2\%$ to $11.7\%$ due to raw-material inflation, alongside elevated post-merger $\text{D\&A}$ (rising from $\text{Rs. } 3{,}022\text{ crore}$ pre-merger in FY2024 to $\text{Rs. } 5{,}607\text{ crore}$ in restated FY2025 and $\text{Rs. } 6{,}740\text{ crore}$ in FY2026).

**3. Capital Health ($\text{ROIC}$ vs. $\text{ROE}$):**

$$
\begin{aligned}
\text{EBIT}_{\text{FY26}} &= \text{EBITDA} - \text{D\&A} = 21{,}524 - 6{,}740 = \text{Rs. } 14{,}784\text{ crore} \\
\text{NOPAT}_{\text{FY26}} &= 14{,}784 \times (1 - 0.25) = \text{Rs. } 11{,}088\text{ crore} \\
\text{IC}_{\text{FY26}} &= \text{Fixed Assets} + \text{NWC} = 44{,}350 + (-13{,}904) = \text{Rs. } 30{,}446\text{ crore}
\end{aligned}
$$

Cross-checking $\text{IC}$ from the financing side confirms exact reconciliation: $\text{Debt} + \text{Equity} - \text{Cash \& Investments} = 102 + 1{,}05{,}110 - 74{,}766 = \text{Rs. } 30{,}446\text{ crore}$. Negative $\text{NWC}$ ($\text{Rs. } -13{,}904\text{ crore}$) reduces Invested Capital below Fixed Assets alone via supplier financing. Computing return metrics:

$$
\begin{aligned}
\text{ROIC}_{\text{FY26}} &= \frac{11{,}088}{30{,}446} = 36.4\% \\
\text{Cash Share of Equity} &= \frac{74{,}766}{1{,}05{,}110} = 71.1\% \approx 71\% \\
\text{ROE}_{\text{FY26}} &= \frac{14{,}445}{1{,}05{,}110} = 13.7\%
\end{aligned}
$$

Core operations generate $36.4\%$ $\text{ROIC}$, yielding an economic profit spread exceeding $26$ percentage points over an $8\%$–$10\%$ cost of capital and confirming a wide competitive moat. Debt is negligible ($\text{Rs. } 102\text{ crore}$), while holding $\text{Rs. } 74{,}766\text{ crore}$ in cash ($71\%$ of equity) creates substantial cash drag, pulling headline $\text{ROE}$ down to $13.7\%$.

**4. Enterprise Value and Multiple Distortion:**

$$
\begin{aligned}
\text{EV} &= \text{Market Cap} - \text{Cash \& Investments} + \text{Debt} \\
&= 3{,}97{,}153 - 74{,}766 + 102 = \text{Rs. } 3{,}22{,}489\text{ crore} \\
\frac{\text{Market Cap}}{\text{EBITDA}} &= \frac{3{,}97{,}153}{21{,}524} = 18.4\text{x} \\
\frac{\text{EV}}{\text{EBITDA}} &= \frac{3{,}22{,}489}{21{,}524} = 15.0\text{x}
\end{aligned}
$$

Omitting the $\text{Rs. } 74{,}766\text{ crore}$ cash balance overstates the operating multiple by $3.4\text{x}$ ($18.4\text{x}$ vs. $15.0\text{x}$). $\blacksquare$

## Mapping Management Guidance into Stress-Tested Scenarios and Implied Market Expectations

Historical mechanics anchor evaluation of forward **management guidance** (executive volume, margin, and investment targets). For FY2027, Maruti Suzuki guided toward **mid-teens volume growth** supported by **greenfield capacity expansion** (new plants built on newly acquired sites, vs. *brownfield* upgrades of existing facilities) at **Kharkhoda** and **Hansalpur** adding $5.0\text{ lakh}$ units/year ($2.5\text{ lakh}$ units each), **$35\%$ export volume growth**, and rising SUV mix.

Guidance must be weighed against two explicit constraints:
1. **Persistent raw material inflation**, pressuring near-term FY2027 margins.
2. **Sustained $\text{CapEx}$**, required to commission new capacity and tool electric vehicle ($\text{EV}$) lines, depressing near-term free cash flow.

Rather than relying on a single point estimate, strategic claims map into three scenarios:
- **Base Case:** Mid-teens initial volume growth with margins stabilising at historical norms ($11.7\%$–$12.0\%$ steady state after ramp-up pressure).
- **Downside Case:** Capacity execution delays and sustained input inflation compressing operating margins to $10.5\%$.
- **Upside Case:** Realisation of the $35\%$ export target and margin expansion toward $13.0\%$.

This enables **testing implied market expectations**: at $\text{Rs. } 3{,}97{,}153\text{ crore}$ Market Cap ($\text{Rs. } 12{,}632$/share), the market implicitly prices mid-teens volume expansion, margin recovery, and productive cash deployment. Comparing a cash-flow-backed model against these embedded expectations determines whether a safety cushion exists.

## Five Common Financial Statement Reading Pitfalls

> [!warning] Five Pitfalls When Reading Company Statements
> 1. **Equating topline revenue growth with profit quality:** Failing to inspect operating margins misses the $150\text{ bps}$ compression behind Maruti's $30\%$ two-year revenue growth.
> 2. **Treating surplus cash as core operating value:** Omitting the $\text{Rs. } 74{,}766\text{ crore}$ cash deduction distorts multiples ($18.4\text{x}$ Market Cap/$\text{EBITDA}$ vs. $15.0\text{x}$ $\text{EV/EBITDA}$).
> 3. **Ignoring restatement footnotes across multi-year series:** Comparing pre-merger FY2024 standalone numbers directly with post-merger restated FY2025–FY2026 numbers (including SMG) corrupts growth and depreciation trends.
> 4. **Adopting management guidance uncritically as a base forecast:** Guidance represents management targets that must be verified against physical plant capacity and demand.
> 5. **Projecting revenue growth without matching $\text{CapEx}$:** Volume expansion requires corresponding assembly capacity and tooling; decoupling sales growth from $\text{CapEx}$ violates physical consistency.

## The Master Financial Story Workflow

1. Decompose historical revenue into physical volume (split by domestic vs. exports) and average price/mix realisation.
2. Normalise reporting perimeters by checking footnotes for mergers, demergers, and restatements.
3. Track $\text{EBITDA}$ and $\text{EBIT}$ margins over multi-year cycles to audit earnings quality.
4. Compute $\text{ROIC}$ and compare against $\text{WACC}$ to measure the economic profit spread.
5. Separate core operating assets from surplus cash/investments and quantify cash drag on $\text{ROE}$.
6. Compute Enterprise Value ($\text{EV}$) to ground operating valuation multiples.
7. Benchmark management guidance against capacity and $\text{CapEx}$ requirements, framing Base, Downside, and Upside scenarios to test implied market expectations.

With Maruti Suzuki's historical narrative established ($36.4\%$ $\text{ROIC}$, near-term margin pressure, heavy greenfield $\text{CapEx}$, and $\text{Rs. } 74{,}766\text{ crore}$ net cash), Stage 2 translates these qualitative drivers into a dynamically linked five-year financial forecast and $\text{FCFF}$ schedule.

---

# 13.3 Building the Integrated 5-Year Forecast and Free Cash Flow

Qualitative strategic narratives are flexible and can conceal internal contradictions, whereas double-entry accounting enforces exact mathematical consistency. Building a linked three-statement forecast (Weeks 7, 8, and 10) converts strategic claims into testable drivers and isolates future $\text{FCFF}$.

## Bridging Qualitative Narrative to Quantitative Drivers

Enforcing **narrative-to-numbers discipline** performs three functions:
1. **Quantification:** Translates qualitative claims (plant commissioning, SUV mix shift, input inflation) into explicit numerical drivers.
2. **Dynamic Linkage & Consistency Testing:** Couples Income Statement, Balance Sheet, and Cash Flow Statement so accounting identities expose inconsistent assumptions (e.g., high volume growth with declining $\text{CapEx}$).
3. **Scenario & Sensitivity Testing:** Enables exact measurement of per-share valuation impact when individual operational levers are shocked.

## Forecast Driver Mechanics and Accounting Linkages

### Driver Matrix and Revenue Disaggregation

Each qualitative claim from Section `13.2` maps to a quantitative driver and statement output:

| Qualitative Strategic Claim | Quantitative Model Driver | Core Financial Output |
|---|---|---|
| Greenfield plant expansion (Kharkhoda & Hansalpur) | Annual vehicle volume growth (%) | Unit sales ($\text{Volume}_t$) |
| Pricing power & SUV product-mix shift | Annual revenue per vehicle growth (%) | Unit realisation ($\text{Realisation}_t$) |
| Input inflation, plant ramp-up, and scale recovery | Annual $\text{EBITDA}$ margin trajectory (%) | Operating profit ($\text{EBITDA}_t$, $\text{EBIT}_t$) |
| Capacity expansion & EV tooling investment | $\text{CapEx}$ as % of revenue & $\text{D\&A}$ as % of revenue | Fixed assets, depreciation, reinvestment |
| Fast dealer collections & extended supplier credit | Net Working Capital ($\text{NWC}$) as % of revenue | Working capital cash release/absorption |

Annual topline revenue builds from volume and realisation independently:

$$
\begin{aligned}
\text{Volume}_t &= \text{Volume}_{t-1} \times (1 + g_{\text{vol}, t}) \\
\text{Realisation}_t &= \text{Realisation}_{t-1} \times (1 + g_{\text{price}, t}) \\
\text{Revenue}_t &= \text{Volume}_t \times \text{Realisation}_t \times 1{,}000
\end{aligned}
$$

where $\text{Volume}_{t-1}$ is prior-year units (lakhs), $\text{Realisation}_{t-1}$ is prior-year average selling price ($\text{Rs. lakh}$/vehicle), $g_{\text{vol}, t}$ is unit growth, $g_{\text{price}, t}$ is price/mix growth, and $1{,}000$ converts $\text{lakh} \times \text{Rs. lakh}$ into $\text{Rs. crore}$.

### Operational Realism: Margin Ramp-Up, CapEx, and Depreciation

Commissioning new factories activates fixed overheads (utilities, maintenance, engineering staff, line leases) immediately while output ramps gradually, creating **operating leverage** (magnification of operating profit fluctuations from fixed production costs—distinct from **financial leverage**, which arises from fixed debt interest). Weak initial **fixed-cost absorption** depresses margins before volume scaling restores profitability. Maruti's Base Case therefore models $\text{EBITDA}$ margin dipping to **$10.0\%$ in FY2027**, recovering to **$11.0\%$ in FY2028**, and stabilising at **$12.0\%$ in FY2029–FY2031**.

Matching physical expansion, $\text{CapEx}$ stands at **$6.0\%$ of revenue in FY2027–FY2028**, tapers to **$5.5\%$ in FY2029**, and settles at **$5.0\%$ in FY2030–FY2031**, while $\text{D\&A}$ tracks at **$3.7\%$ of revenue**. Fixed Assets roll forward via stock-and-flow conservation:

$$
\text{Fixed Assets}_t = \text{Fixed Assets}_{t-1} + \text{CapEx}_t - \text{D\&A}_t
$$

### Negative Net Working Capital Dynamics

> [!abstract] Definition: Net Working Capital and Cash Flow Effect
> **Net Working Capital ($\text{NWC}$)** equals short-term operating current assets (inventory and accounts receivable) minus short-term operating current liabilities (trade payables and customer/dealer advances), excluding cash and debt:
> $$
> \text{NWC}_t = \text{Operating Assets}_t - \text{Operating Liabilities}_t
> $$
> The annual working capital investment is:
> $$
> \Delta\text{NWC}_t = \text{NWC}_t - \text{NWC}_{t-1}
> $$
> Because $\Delta\text{NWC}_t$ is subtracted in $\text{FCFF}$, $\Delta\text{NWC}_t > 0$ absorbs cash (**working capital drag**), whereas $\Delta\text{NWC}_t < 0$ **releases cash** into the business.

Unlike typical manufacturers with positive $\text{NWC}$ (funding inventory and receivables), Maruti Suzuki collects dealer advances rapidly while securing extended supplier credit, creating **structurally negative $\text{NWC}$** (FY2026: $\text{Rs. } -13{,}904\text{ crore}$, or **$-7.59\%$ of revenue**). As revenue expands, negative $\text{NWC}$ becomes more negative (e.g., $-13{,}904 \to -16{,}476$), yielding $\Delta\text{NWC} = \text{Rs. } -2{,}572\text{ crore}$. Subtracting $\Delta\text{NWC}$ ($-(-2{,}572) = +2{,}572$) injects cash into $\text{FCFF}$, meaning suppliers effectively provide interest-free growth financing.

### Three-Statement Linkage and the Balance Check

Closing the three-statement model uses **Cash and Investments** as the **balancing plug** (absorbing net annual cash inflows, reinvestment, and dividends):

> [!theorem] Three-Statement Integration and FCFF Identities
> 1. **Income Statement:**
>    $$
>    \begin{aligned}
>    \text{EBIT}_t &= \text{EBITDA}_t - \text{D\&A}_t \\
>    \text{PBT}_t &= \text{EBIT}_t + \text{Treasury Income}_t - \text{Interest}_t \\
>    \text{Net Profit}_t &= \text{PBT}_t \times (1 - T)
>    \end{aligned}
>    $$
>    where $\text{PBT}_t$ is Profit Before Tax, $T$ is the effective tax rate, $\text{Interest}_t$ is debt interest expense, and $\text{Treasury Income}_t = y_{\text{treasury}} \times \text{Cash \& Investments}_{t-1}$ (calculated on *opening* cash to prevent circularity, entering Net Profit but excluded from $\text{FCFF}$).
> 2. **Cash Flow and Balance Sheet Roll-Forwards:**
>    $$
>    \begin{aligned}
>    \text{CFO}_t &= \text{Net Profit}_t + \text{D\&A}_t - \Delta\text{NWC}_t \\
>    \text{Cash \& Investments}_t &= \text{Cash \& Investments}_{t-1} + \text{CFO}_t - \text{CapEx}_t - \text{Dividends}_t \\
>    \text{Shareholders' Equity}_t &= \text{Shareholders' Equity}_{t-1} + \text{Net Profit}_t - \text{Dividends}_t
>    \end{aligned}
>    $$
>    where $\text{CFO}_t$ is **Cash Flow from Operations** and $\text{Net Profit}_t - \text{Dividends}_t$ represents *retained earnings* reinvested into equity.
> 3. **Zero Balance Check (must hold identically in every forecast year):**
>    $$
>    \text{Fixed Assets}_t + \text{NWC}_t + \text{Cash \& Investments}_t - \text{Debt}_t - \text{Shareholders' Equity}_t = 0
>    $$
> 4. **Free Cash Flow to the Firm ($\text{FCFF}$):**
>    $$
>    \text{FCFF}_t = \text{NOPAT}_t + \text{D\&A}_t - \text{CapEx}_t - \Delta\text{NWC}_t
>    $$

Two structural rules govern treasury income:
1. **Opening-Cash Basis:** Computing $\text{Treasury Income}_t$ on $\text{Cash \& Investments}_{t-1}$ rather than closing $\text{Cash \& Investments}_t$ breaks the circular dependency graph ($\text{Closing Cash} \to \text{Treasury Income} \to \text{Net Profit} \to \text{CFO} \to \text{Closing Cash}$).
2. **Exclusion from $\text{FCFF}$:** $\text{FCFF}_t$ starts from unlevered operating $\text{NOPAT}_t$ rather than Net Profit. Because opening Cash & Investments ($\text{Rs. } 74{,}766\text{ crore}$) is added directly in the $\text{EV}$-to-Equity bridge (Section `13.4`)—and its market balance already equals the present value of future treasury interest—including treasury income in $\text{FCFF}$ would double-count cash.

## Worked Example: Maruti Suzuki FY2027 Integrated Forecast and FCFF Derivation

> [!example] Example: Constructing Maruti Suzuki's FY2027 Base Case Forecast and FCFF
> Starting from Maruti Suzuki's FY2026 baseline:
> - Vehicles sold $= 24.22713\text{ lakh}$; Revenue per vehicle $= \text{Rs. } 7.56449\text{ lakh}$; Revenue $= \text{Rs. } 1{,}83{,}266\text{ crore}$.
> - FY2026 Balance Sheet ($\text{Rs. crore}$): Fixed Assets $= 44{,}350$; NWC $= -13{,}904$; Cash & Investments $= 74{,}766$; Debt $= 102$ (held constant); Shareholders' Equity $= 1{,}05{,}110$.
>
> Apply the **FY2027 Base Case drivers**:
> - Volume growth $= 15.0\%$; Revenue per vehicle growth $= 3.0\%$.
> - $\text{EBITDA}$ margin $= 10.0\%$; $\text{D\&A} = 3.7\%$ of revenue; $\text{CapEx} = 6.0\%$ of revenue; $\text{NWC} = -7.59\%$ of revenue.
> - Corporate tax rate $= 25.0\%$; Treasury yield $= 6.0\%$ on opening cash & investments; Interest cost $= \text{Rs. } 240\text{ crore}$; Dividend payout $= 30.0\%$ of net profit.
>
> Compute step by step: (1) FY2027 Revenue, $\text{EBITDA}$, $\text{EBIT}$, and $\text{NOPAT}$; (2) FY2027 Net Profit and Dividends; (3) FY2027 $\text{CapEx}$, $\text{NWC}$, $\Delta\text{NWC}$, and $\text{FCFF}$; and (4) FY2027 Balance Sheet items and verify the zero balance check.

**Solution:**

*(Intermediate steps retain full unrounded precision; rounded displays match model tables.)*

**Step 1: Revenue, Operating Profit, and $\text{NOPAT}$**

$$
\begin{aligned}
\text{Volume}_{2027} &= 24.22713 \times 1.15 = 27.8612\text{ lakh} \approx 27.86\text{ lakh vehicles} \\
\text{Realisation}_{2027} &= 7.56449 \times 1.03 = \text{Rs. } 7.79143\text{ lakh} \approx \text{Rs. } 7.79\text{ lakh/vehicle} \\
\text{Revenue}_{2027} &= 27.8612 \times 7.79143 \times 1{,}000 = \text{Rs. } 2{,}17{,}079\text{ crore} \\
\text{EBITDA}_{2027} &= 10.0\% \times 2{,}17{,}079 = \text{Rs. } 21{,}708\text{ crore} \\
\text{D\&A}_{2027} &= 3.7\% \times 2{,}17{,}079 = \text{Rs. } 8{,}032\text{ crore} \\
\text{EBIT}_{2027} &= 21{,}708 - 8{,}032 = \text{Rs. } 13{,}676\text{ crore} \\
\text{NOPAT}_{2027} &= 13{,}676 \times (1 - 0.25) = \text{Rs. } 10{,}257\text{ crore}
\end{aligned}
$$

**Step 2: Non-Operating Items, Net Profit, and Dividends**

$$
\begin{aligned}
\text{Treasury Income}_{2027} &= 6.0\% \times 74{,}766 = \text{Rs. } 4{,}486\text{ crore} \\
\text{PBT}_{2027} &= 13{,}676 + 4{,}486 - 240 = \text{Rs. } 17{,}922\text{ crore} \\
\text{Tax}_{2027} &= 25.0\% \times 17{,}922 = \text{Rs. } 4{,}480\text{ crore} \\
\text{Net Profit}_{2027} &= 17{,}922 - 4{,}480 = \text{Rs. } 13{,}441\text{ crore} \\
\text{Dividends}_{2027} &= 30.0\% \times 13{,}441 = \text{Rs. } 4{,}032\text{ crore}
\end{aligned}
$$

*(Unrounded precision: $\text{PBT} = 17{,}921.91$, $\text{Tax} = 4{,}480.48$, $\text{Net Profit} = 13{,}441.43$, $\text{Dividends} = 4{,}032.43$.)*

**Step 3: Capital Reinvestment, Working Capital Release, and $\text{FCFF}$**

$$
\begin{aligned}
\text{CapEx}_{2027} &= 6.0\% \times 2{,}17{,}079 = \text{Rs. } 13{,}025\text{ crore} \\
\text{NWC}_{2027} &= -7.59\% \times 2{,}17{,}079 = \text{Rs. } -16{,}476\text{ crore} \\
\Delta\text{NWC}_{2027} &= -16{,}476 - (-13{,}904) = \text{Rs. } -2{,}572\text{ crore} \\
\text{FCFF}_{2027} &= \text{NOPAT}_{2027} + \text{D\&A}_{2027} - \text{CapEx}_{2027} - \Delta\text{NWC}_{2027} \\
&= 10{,}257 + 8{,}032 - 13{,}025 - (-2{,}572) = \text{Rs. } 7{,}836\text{ crore}
\end{aligned}
$$

$\text{FCFF}_{2027}$ ($\text{Rs. } 7{,}836\text{ crore}$) is lower than Net Profit ($\text{Rs. } 13{,}441\text{ crore}$) because $\text{FCFF}$ excludes $\text{Rs. } 4{,}486\text{ crore}$ of treasury income and deducts heavy greenfield $\text{CapEx}$ ($\text{Rs. } 13{,}025\text{ crore} > \text{D\&A}$ of $\text{Rs. } 8{,}032\text{ crore}$).

**Step 4: Closing Balance Sheet and Zero Balance Check**

$$
\begin{aligned}
\text{Fixed Assets}_{2027} &= 44{,}350 + 13{,}024.71 - 8{,}031.91 = \text{Rs. } 49{,}342.81\text{ crore} \\
\text{CFO}_{2027} &= 13{,}441.43 + 8{,}031.91 - (-2{,}572.26) = \text{Rs. } 24{,}045.60\text{ crore} \\
\text{Cash \& Investments}_{2027} &= 74{,}766 + 24{,}045.60 - 13{,}024.71 - 4{,}032.43 = \text{Rs. } 81{,}754.46\text{ crore} \\
\text{Debt}_{2027} &= \text{Rs. } 102.00\text{ crore} \\
\text{Shareholders' Equity}_{2027} &= 1{,}05{,}110 + 13{,}441.43 - 4{,}032.43 = \text{Rs. } 1{,}14{,}519.00\text{ crore} \\
\text{Balance Check} &= 49{,}342.81 + (-16{,}476.26) + 81{,}754.46 - 102.00 - 1{,}14{,}519.00 = 0.00
\end{aligned}
$$

The zero balance check confirms exact double-entry conservation. $\blacksquare$

## Five-Year Cash Flow Trajectory: Non-Linear Scaling and Phase Transition

Executing the Base Case across FY2027–FY2031 demonstrates **non-linear scaling of $\text{FCFF}$ relative to revenue**:

| Base Case Metric | FY2027 | FY2028 | FY2029 | FY2030 | FY2031 |
|---|---:|---:|---:|---:|---:|
| Volume growth | $15.0\%$ | $8.0\%$ | $7.0\%$ | $6.0\%$ | $6.0\%$ |
| Price/mix growth | $3.0\%$ | $3.0\%$ | $3.0\%$ | $3.0\%$ | $3.0\%$ |
| Revenue ($\text{Rs. crore}$) | $2{,}17{,}079$ | $2{,}41{,}478$ | $2{,}66{,}133$ | $2{,}90{,}564$ | $3{,}17{,}238$ |
| $\text{EBITDA}$ margin | $10.0\%$ | $11.0\%$ | $12.0\%$ | $12.0\%$ | $12.0\%$ |
| $\text{CapEx}$ (% of revenue) | $6.0\%$ | $6.0\%$ | $5.5\%$ | $5.0\%$ | $5.0\%$ |
| **$\text{FCFF}$ ($\text{Rs. crore}$)** | **$7{,}836$** | **$9{,}519$** | **$13{,}648$** | **$16{,}165$** | **$17{,}649$** |

While volume growth decelerates from $15.0\%$ to $6.0\%$ and revenue grows at a $\sim 10\%$ **Compound Annual Growth Rate ($\text{CAGR}$)**, $\text{FCFF}$ more than doubles from $\text{Rs. } 7{,}836\text{ crore}$ to $\text{Rs. } 17{,}649\text{ crore}$ ($\sim 22\%$ $\text{CAGR}$) as Maruti transitions across two phases:
- **Intensive Growth Phase (FY2027–FY2028):** Elevated $\text{CapEx}$ ($6.0\%$) and greenfield ramp-up margin compression ($10\%$–$11\%$) restrain $\text{FCFF}$.
- **Mature Harvest Phase (FY2029–FY2031):** Operating leverage restores $\text{EBITDA}$ margin to $12.0\%$ as $\text{CapEx}$ tapers to $5.0\%$, converting a much larger fraction of $\text{NOPAT}$ into free cash flow.

## Beyond Mathematical Balance: Strategic Sanity Checks and Operational Stress Tests

> [!warning] A Balanced Model Is Not Automatically a Sensible Strategy
> A zero balance check verifies *mathematical* consistency across all forecast years; it does **not** guarantee *strategic* or economic plausibility.

By FY2031 under the Base Case, Cash and Investments accumulate from $\text{Rs. } 81{,}754\text{ crore}$ (FY2027) to **$\text{Rs. } 1{,}30{,}152\text{ crore}$**, while core $\text{ROIC}$ rises to **$47.7\%$**. Without an explicit capital-allocation mechanism—higher dividends, **share buybacks** (repurchasing shares to return excess cash), or **value-accretive investments** earning above $\text{WACC}$—excess idle cash persists indefinitely.

Operational stress testing also reveals working-capital fragility: if supplier credit terms tighten (e.g., from $60$ days to $30$ days), moving $\text{NWC}$ from $-7.59\%$ of revenue toward **$-4.0\%$**, $\Delta\text{NWC}$ turns positive, reversing supplier-funded cash inflows into an immediate **working capital drag**.

## Common Forecasting Pitfalls and the Seven-Step Forecasting Workflow

> [!warning] Four Classic Forecasting Errors
> 1. **Assuming $\text{FCFF}$ grows linearly with revenue:** Misses operating leverage and tapering $\text{CapEx}$ intensity (revenue $10\%$ $\text{CAGR}$ vs. $\text{FCFF}$ $22\%$ $\text{CAGR}$).
> 2. **Getting the sign wrong on negative working capital:** When $\text{NWC} < 0$, rising revenue makes $\text{NWC}$ more negative ($\Delta\text{NWC} < 0$), *releasing* supplier-funded cash into $\text{FCFF}$.
> 3. **Copying last year's margin flat into the future:** Ignores fixed-cost under-absorption during greenfield capacity ramp-ups.
> 4. **Decoupling volume growth from $\text{CapEx}$:** Raising unit volume forecasts without funding plant capacity violates physical constraints.

The **seven-step forecasting workflow**:
1. Extract management's qualitative narrative claims.
2. Map each claim to an explicit quantitative forecast driver.
3. Derive revenue (volume $\times$ realisation) and $\text{FCFF}$ mechanics (verifying $\Delta\text{NWC}$ sign).
4. Build dynamically linked three-statement projections.
5. Verify the zero balance check across every forecast year.
6. Run strategic sanity checks (cash accumulation, $\text{ROIC}$ trajectory, capital deployment).
7. Stress test key operational shocks (e.g., supplier credit tightening, margin compression).

With the five-year $\text{FCFF}$ schedule verified ($\text{Rs. } 7{,}836\text{ crore}$ to $\text{Rs. } 17{,}649\text{ crore}$), Stage 3 converts future cash flows into present per-share value and reconciles the result against peer multiples.

---

# 13.4 Multi-Method Valuation: Discounted Cash Flows and Comparable Multiples

Running Maruti Suzuki through three standard valuation methodologies (Weeks 8–9) yields dispersed estimates relative to the live quote ($\text{Rs. } 12{,}632$):
- **Discounted Cash Flow ($\text{DCF}$):** $\text{Rs. } 9{,}664$ per share.
- **Peer $\text{P/E}$ Multiple:** $\text{Rs. } 13{,}462$ per share.
- **Peer $\text{EV/EBITDA}$ Multiple:** $\text{Rs. } 14{,}766$ per share.

Reconciling this $\text{Rs. } 5{,}102$ ($> 50\%$) spread requires understanding the distinct questions answered by absolute and relative paradigms.

## Why Valuation Methods Disagree: Absolute vs. Relative Paradigms

| Valuation Approach | Paradigm | Core Question Answered | Key Dependency |
|---|---|---|---|
| **$\text{DCF}$ ($\text{FCFF}$)** | Absolute / Intrinsic | What is the firm worth strictly from its own future cash generation? | Internal cash flows, $\text{WACC}$, and terminal growth $g$ (peer prices have zero effect). |
| **Peer $\text{P/E}$ Multiple** | Relative (Equity-level) | What are investors paying per rupee of current earnings across comparable peers? | Assumes peer companies are fairly priced on average. |
| **Peer $\text{EV/EBITDA}$ Multiple** | Relative (Firm-level) | What is the operating firm worth per rupee of operating cash earnings, independent of capital structure? | Sector sentiment, plus explicit cash and debt bridge to equity value. |
| **Market Price** | Live Consensus | What is the aggregate market currently willing to pay today? | Trader expectations, liquidity, and sector momentum. |

Maruti's live price ($\text{Rs. } 12{,}632$) sits $31\%$ above standalone $\text{DCF}$ and $6\%$–$14\%$ below peer averages. **Valuation triangulation** compares absolute cash-flow value against relative peer pricing to diagnose implied market optimism rather than naively averaging conflicting estimates.

## Estimating the Cost of Capital (CAPM and WACC)

Future $\text{FCFF}$ streams are discounted at the **Weighted Average Cost of Capital ($\text{WACC}$)** using *market-value* capital weights.

> [!abstract] Definition: CAPM Cost of Equity and WACC
> Under the **Capital Asset Pricing Model ($\text{CAPM}$)**, the cost of equity ($k_e$) compensates investors for the time value of money ($r_f$) and systematic market risk ($\beta \times \text{ERP}$):
> $$
> k_e = r_f + \beta \times \text{ERP}
> $$
> where $k_e$ is the **cost of equity**, $r_f$ is the **risk-free rate** (long-term sovereign government bond yield), $\beta$ is **equity beta** (systematic co-movement with the broad equity market that cannot be diversified away), and $\text{ERP}$ is the **Equity Risk Premium** (expected market return above $r_f$).
>
> **$\text{WACC}$** blends $k_e$ and the **after-tax cost of debt** ($k_d(1 - T)$) by market values of equity ($E$) and debt ($D$), with $V = E + D$:
> $$
> \text{WACC} = \left(\frac{E}{V}\right) k_e + \left(\frac{D}{V}\right) k_d (1 - T)
> $$

Only debt cost is multiplied by $(1 - T)$ because corporate interest expense is tax-deductible (**interest tax shield**), whereas equity dividends are not.

## Worked Example: Estimating Maruti Suzuki's Cost of Equity and WACC

> [!example] Example: Computing Maruti Suzuki's CAPM Cost of Equity and WACC
> Given the following market and capital structure inputs for Maruti Suzuki:
> - Risk-free rate ($r_f$) $= 7.0\%$; Equity Risk Premium ($\text{ERP}$) $= 5.0\%$; Estimated equity beta ($\beta$) $= 0.8$.
> - Market value of equity ($E$) $= \text{Rs. } 3{,}97{,}153\text{ crore}$; Total debt ($D$) $= \text{Rs. } 102\text{ crore}$.
>
> Compute Maruti Suzuki's cost of equity ($k_e$) and Weighted Average Cost of Capital ($\text{WACC}$), and interpret the economic meaning of $\beta = 0.8$ and the capital structure weights.

**Solution:**

$$
k_e = r_f + \beta \times \text{ERP} = 7.0\% + 0.8 \times 5.0\% = 11.0\%
$$

A beta of $\beta = 0.8 < 1.0$ indicates lower systematic sensitivity than the broad market index (a $10\%$ market move corresponds historically to an $\sim 8\%$ move in Maruti's stock), reflecting relatively resilient middle-class passenger-car demand.

Computing market-value capital weights with $V = 3{,}97{,}153 + 102 = \text{Rs. } 3{,}97{,}255\text{ crore}$:

$$
\frac{E}{V} = \frac{3{,}97{,}153}{3{,}97{,}255} = 99.97\%, \qquad \frac{D}{V} = \frac{102}{3{,}97{,}255} \approx 0.03\%
$$

$$
\text{WACC} = 0.9997 \times 11.0\% + 0.0003 \times k_d(1 - T) \approx 11.0\%
$$

Because debt represents only $0.03\%$ of total capital, the after-tax debt term is negligible and $\text{WACC} = k_e = 11.0\%$. $\blacksquare$

## Intrinsic Valuation: Five-Year DCF Model and Validation Guardrails

Each explicit cash flow $\text{FCFF}_t$ is discounted by $DF_t = \frac{1}{(1 + \text{WACC})^t}$ (at $11\%$, $DF_5 = 0.59345$). Post-horizon cash flows ($t > 5$) are valued via the **Gordon Growth perpetuity** ($\text{TV}_5$), anchored conservatively to long-run nominal economic growth ($g = 5.0\% < \text{WACC}$, distinct from explicit-window $\text{FCFF}$ growth of $22\%$ $\text{CAGR}$).

The six-step Enterprise Value $\text{DCF}$ sequence:
1. **Discount Explicit Cash Flows:** $\text{PV}(\text{Explicit FCFF}) = \sum_{t=1}^{5} \frac{\text{FCFF}_t}{(1 + \text{WACC})^t}$.
2. **Compute Terminal Value ($\text{TV}_5$):**
   $$
   \text{TV}_5 = \frac{\text{FCFF}_5 \times (1 + g)}{\text{WACC} - g}
   $$
3. **Discount Terminal Value:**
   $$
   \text{PV}(\text{TV}) = \frac{\text{TV}_5}{(1 + \text{WACC})^5}
   $$
4. **Assemble Enterprise Value ($\text{EV}$):**
   $$
   \text{EV} = \sum_{t=1}^{5} \frac{\text{FCFF}_t}{(1 + \text{WACC})^t} + \frac{\text{TV}_5}{(1 + \text{WACC})^5}
   $$
5. **Bridge $\text{EV}$ to Equity Value:**
   $$
   \text{Equity Value} = \text{EV} + \text{Cash \& Investments} - \text{Debt}
   $$
6. **Compute Intrinsic Value per Share:** Divide Equity Value by Shares Outstanding.

Every $\text{DCF}$ model must clear **four mandatory validation guardrails**:
1. **Perpetuity convergence:** $g < \text{WACC}$ strictly.
2. **Positive terminal cash flow:** $\text{FCFF}_5 > 0$.
3. **Terminal value share of $\text{EV}$:** $\text{PV}(\text{TV}) / \text{EV} \in [50\%, 85\%]$.
4. **Operating margin realism:** Terminal $\text{EBITDA}$ margin aligns with historical and industry norms.

## Worked Example: Step-by-Step DCF Valuation of Maruti Suzuki

> [!example] Example: Five-Year Base Case DCF Valuation of Maruti Suzuki
> Using Maruti Suzuki's Base Case 5-year $\text{FCFF}$ projections ($\text{Rs. crore}$):
> - FY2027 ($t=1$): $7{,}836$; FY2028 ($t=2$): $9{,}519$; FY2029 ($t=3$): $13{,}648$; FY2030 ($t=4$): $16{,}165$; FY2031 ($t=5$): $17{,}649$.
>
> Given $\text{WACC} = 11.0\%$, long-run perpetual growth rate $g = 5.0\%$, FY2026 Cash & Investments $= \text{Rs. } 74{,}766\text{ crore}$, Debt $= \text{Rs. } 102\text{ crore}$, and Shares outstanding $= 31.44\text{ crore}$:
> 1. Calculate the Present Value of the five explicit cash flows.
> 2. Calculate the Terminal Value at FY2031 and its Present Value.
> 3. Compute Enterprise Value, Equity Value, and Intrinsic $\text{DCF}$ Value per Share.
> 4. Perform all four $\text{DCF}$ model validation checks.

**Solution:**

**Step 1: Present Value of Explicit 5-Year $\text{FCFF}$s ($\text{WACC} = 11.0\%$)**

| Forecast Year | Period ($t$) | $\text{FCFF}_t$ ($\text{Rs. crore}$) | Discount Factor $\frac{1}{1.11^t}$ | Present Value ($\text{Rs. crore}$) |
|---|---:|---:|---:|---:|
| FY2027 | $1$ | $7{,}836$ | $0.90090$ | $7{,}060$ |
| FY2028 | $2$ | $9{,}519$ | $0.81162$ | $7{,}726$ |
| FY2029 | $3$ | $13{,}648$ | $0.73119$ | $9{,}979$ |
| FY2030 | $4$ | $16{,}165$ | $0.65873$ | $10{,}648$ |
| FY2031 | $5$ | $17{,}649$ | $0.59345$ | $10{,}474$ |
| **Total Explicit PV** | | | | **$45{,}886$** |

*(Summing unrounded PVs yields $\text{Rs. } 45{,}886\text{ crore}$.)*

**Steps 2 & 3: Terminal Value and Its Present Value**

$$
\begin{aligned}
\text{TV}_{2031} &= \frac{17{,}649 \times 1.05}{0.11 - 0.05} \approx \text{Rs. } 3{,}08{,}814\text{ crore} \quad (\text{unrounded model: } 3{,}08{,}849) \\
\text{PV}(\text{TV}) &= \frac{3{,}08{,}849}{1.11^5} = 3{,}08{,}849 \times 0.59345 = \text{Rs. } 1{,}83{,}287\text{ crore}
\end{aligned}
$$

*(Implied exit-multiple sanity check: with FY2031 Revenue $= \text{Rs. } 3{,}17{,}238\text{ crore}$ and $12.0\%$ $\text{EBITDA}$ margin giving $\text{EBITDA}_{2031} \approx \text{Rs. } 38{,}069\text{ crore}$, $\text{TV}_{2031}/\text{EBITDA}_{2031} \approx 8.1\text{x}$—a conservative exit multiple relative to current $15.0\text{x}$–$19.5\text{x}$ market multiples.)*

**Steps 4, 5 & 6: Enterprise Value, Equity Bridge, and Value per Share**

$$
\begin{aligned}
\text{Enterprise Value (EV)} &= 45{,}886 + 1{,}83{,}287 = \text{Rs. } 2{,}29{,}173\text{ crore} \\
\text{Equity Value} &= 2{,}29{,}173 + 74{,}766 - 102 = \text{Rs. } 3{,}03{,}837\text{ crore} \\
\text{DCF Value per Share} &= \frac{3{,}03{,}837}{31.44} = \text{Rs. } 9{,}664\text{ per share}
\end{aligned}
$$

Net cash of $\text{Rs. } 74{,}664\text{ crore}$ contributes $\text{Rs. } 2{,}375$ per share ($\sim 25\%$ of total $\text{DCF}$ value).

**Validation Guardrails:**
1. **$g < \text{WACC}$:** $5.0\% < 11.0\%$ — **Pass**.
2. **Positive terminal cash flow:** $\text{FCFF}_{2031} = \text{Rs. } 17{,}649\text{ crore} > 0$ — **Pass**.
3. **Terminal value share of $\text{EV}$:** $\frac{1{,}83{,}287}{2{,}29{,}173} = 80.0\% \in [50\%, 85\%]$ — **Pass**.
4. **Operating margin alignment:** Terminal $12.0\%$ $\text{EBITDA}$ margin matches FY2024–FY2026 history ($11.7\%$–$13.2\%$) — **Pass**.

Passing all four guardrails confirms the gap between $\text{Rs. } 9{,}664$ and $\text{Rs. } 12{,}632$ reflects genuine economic divergence rather than a formula bug. $\blacksquare$

## Relative Valuation: Comparable Peer Multiples (P/E and EV/EBITDA)

Comparable multiples benchmark Maruti against listed Indian passenger-vehicle peers on a **consistent FY2026 standalone basis** (NSE close 18 November 2026, treating financial investments uniformly as non-operating cash equivalents):

| Peer Company (FY2026 Standalone) | Revenue ($\text{Rs. crore}$) | $\text{EBITDA}$ Margin | $\text{P/E}$ Multiple | $\text{EV/EBITDA}$ Multiple |
|---|---:|---:|---:|---:|
| **Hyundai Motor India** | $68{,}991$ | $12.1\%$ | $32.0\text{x}$ | $19.5\text{x}$ |
| **Mahindra & Mahindra** | $1{,}47{,}765$ | $15.2\%$ | $26.6\text{x}$ | $16.7\text{x}$ |
| **Peer Average Benchmark** | — | — | **$29.3\text{x}$** | **$18.1\text{x}$** |

The two multiple equations differ in balance-sheet level:
- **$\text{P/E}$ Valuation (directly yields Equity Value per Share):**
  $$
  \text{Implied Share Price}_{P/E} = \text{Peer Average } P/E \times \text{Company EPS}
  $$
- **$\text{EV/EBITDA}$ Valuation (yields $\text{EV}$ first, requiring the Cash/Debt bridge):**
  $$
  \text{Implied Share Price}_{EV/EBITDA} = \frac{(\text{Peer Average } EV/EBITDA \times \text{Company EBITDA}) + \text{Cash \& Investments} - \text{Debt}}{\text{Shares Outstanding}}
  $$

## Worked Example: Peer Multiple Valuation of Maruti Suzuki (P/E and EV/EBITDA)

> [!example] Example: Valuing Maruti Suzuki Using Comparable Peer Multiples
> Using the FY2026 standalone peer benchmarks above ($\text{Peer Average } P/E = 29.3\text{x}$, $\text{Peer Average } EV/EBITDA = 18.1\text{x}$) and Maruti Suzuki's FY2026 metrics ($\text{EPS} = \text{Rs. } 459.46$, $\text{EBITDA} = \text{Rs. } 21{,}524\text{ crore}$, $\text{Cash \& Investments} = \text{Rs. } 74{,}766\text{ crore}$, $\text{Debt} = \text{Rs. } 102\text{ crore}$, $\text{Shares} = 31.44\text{ crore}$):
> 1. Compute Maruti's implied share price from the peer average $\text{P/E}$ multiple and compare it to both the market price ($\text{Rs. } 12{,}632$) and $\text{DCF}$ value ($\text{Rs. } 9{,}664$).
> 2. Compute Maruti's implied Enterprise Value, Equity Value, and share price from the peer average $\text{EV/EBITDA}$ multiple.
> 3. Explain economically why peer multiples exceed $\text{DCF}$ by up to $52\%$.

**Solution:**

**1. Peer Average $\text{P/E}$ Valuation:**

$$
\text{Value per Share}_{P/E} = 29.3 \times 459.46 = \text{Rs. } 13{,}462\text{ per share}
$$

This sits $6.6\%$ above market price ($\text{Rs. } 12{,}632$) and $39.3\%$ ($\approx 39\%$) above $\text{DCF}$ ($\text{Rs. } 9{,}664$).

**2. Peer Average $\text{EV/EBITDA}$ Valuation:**

$$
\begin{aligned}
\text{Implied EV} &= 18.1 \times 21{,}524 = \text{Rs. } 3{,}89{,}584\text{ crore} \\
\text{Implied Equity Value} &= 3{,}89{,}584 + 74{,}766 - 102 = \text{Rs. } 4{,}64{,}248\text{ crore} \\
\text{Value per Share}_{EV/EBITDA} &= \frac{4{,}64{,}248}{31.44} = \text{Rs. } 14{,}766\text{ per share}
\end{aligned}
$$

Omitting the $\text{EV}$-to-Equity bridge ($3{,}89{,}584 / 31.44 = \text{Rs. } 12{,}391$) would omit $\text{Rs. } 2{,}375$/share of net balance-sheet cash.

**3. Economic Cause of the $52.8\%$ Gap ($\text{Rs. } 14{,}766$ vs. $\text{Rs. } 9{,}664$):**
Comparable multiples import prevailing sector-wide market sentiment (Hyundai at $32.0\text{x}$ $\text{P/E}$ / $19.5\text{x}$ $\text{EV/EBITDA}$; Mahindra at $26.6\text{x}$ / $16.7\text{x}$), whereas $\text{DCF}$ values standalone steady-state cash generation at an $11.0\%$ hurdle rate regardless of sector pricing. $\blacksquare$

## Triangulating Divergent Signals, Common Pitfalls, and the Eight-Step Valuation Pipeline

> [!warning] Four Critical Multi-Method Valuation Pitfalls
> 1. **Blindly averaging divergent valuation outputs:** Averaging $\text{DCF}$ ($\text{Rs. } 9{,}664$), $\text{P/E}$ ($\text{Rs. } 13{,}462$), and $\text{EV/EBITDA}$ ($\text{Rs. } 14{,}766$) yields $\text{Rs. } 12{,}631$—mimicking the market price while concealing the $52\%$ conflict between fundamentals and sector sentiment.
> 2. **Forgetting the $\text{EV}$-to-Equity bridge:** Omitting net cash ($\text{Rs. } 74{,}664\text{ crore}$) severely undervalues cash-rich firms.
> 3. **Mixing standalone and consolidated scopes across peers:** Comparing standalone Maruti accounts against consolidated Mahindra & Mahindra (which bundles tractors, IT, and financial services) invalidates peer multiples.
> 4. **Treating a two-company peer group as statistical law:** A narrow peer set offers directional context rather than a definitive valuation anchor.

The **eight-step valuation reconciliation pipeline**:
1. Estimate $\text{WACC}$ via $\text{CAPM}$ and market-value weights.
2. Build the 5-year $\text{DCF}$ model with Gordon Growth terminal value.
3. Run all four $\text{DCF}$ guardrails and verify implied terminal exit multiples.
4. Select peers on a strictly matched reporting basis (standalone vs. standalone).
5. Compute peer benchmark multiples ($\text{P/E}$ and $\text{EV/EBITDA}$).
6. Bridge implied $\text{EV}$ to Equity Value accurately.
7. Compare all estimates against live market price to diagnose sources of divergence.
8. Establish a contextualised valuation range rather than a single arbitrary target.

> [!note] Interpreting Multi-Method Tension: Contextual Range vs. Disciplined Intrinsic Rule
> Across the broad multi-method band ($\sim\text{Rs. } 10{,}000$ $\text{DCF}$ to $\sim\text{Rs. } 14{,}000$ peer comps), $\text{Rs. } 12{,}632$ sits inside the spectrum. Section `13.5` resolves this tension by testing sensitivity grids, operational scenarios, and an explicit intrinsic Margin of Safety rule.

To test whether realistic Bull operations or lower discount rates could justify $\text{Rs. } 12{,}632$, Stage 4 executes full sensitivity and scenario stress testing.

---

# 13.5 Sensitivity Analysis, Scenario Modeling, and the Investment Recommendation

Modest perturbations to $\text{CapEx}$, operating margins, or discount rates shift intrinsic share value by thousands of rupees. Quantifying these bounds turns a point estimate into a defensible investment decision.

## Escaping False Precision: From Point Estimates to Valuation Ranges

Quoting $\text{Rs. } 9{,}664$ without bounds commits **false precision**. Valuation uncertainty is mapped via two distinct tools:
- **Sensitivity analysis:** Perturbs one input (one-way) or two inputs (two-way) systematically *ceteris paribus* (holding all other inputs fixed) to measure partial sensitivity.
- **Scenario modelling:** Changes multiple *correlated* operational variables jointly within coherent business states (Bear, Base, Bull).

The four-stage risk-assessment pipeline:
1. **One-way sensitivity analysis (Tornado ranking):** Rank individual levers by valuation variance.
2. **Two-way sensitivity matrix:** Evaluate co-moving macro parameters ($\text{WACC}$ and $g$).
3. **Coherent scenario modelling (Bear / Base / Bull):** Bundle correlated volume growth and $\text{EBITDA}$ margin paths.
4. **Multi-method validation & Margin of Safety rule:** Align all valuation ranges on a unified scale, apply the Margin of Safety rule, and specify triggers and rupee-quantified risks.

## One-Way Sensitivity Analysis and the Tornado Chart

Perturbing each input around the Base Case ($\text{Rs. } 9{,}664$) and sorting horizontal bars from widest total swing at the top to narrowest at the bottom produces a **Tornado Chart** (where **$\text{pp}$** denotes **percentage points**, e.g., shifting $\text{CapEx}$ from $6.0\%$ to $7.0\%$ of revenue is $+1\text{ pp}$):

| Sensitivity Rank | Input Driver | Impact Magnitude / Value Swing | Analytical Priority |
|---|---|---|---|
| **1 (Top)** | **$\text{CapEx}$ (% of revenue)** | $\pm 1\text{ pp}$ shifts value by **$\text{Rs. } 1{,}355$/share** ($2\text{ pp}$ total swing: $\text{Rs. } 8{,}309$ to $\text{Rs. } 11{,}019$ = **$\text{Rs. } 2{,}710$** range) | **Highest:** Scrutinise plant & EV $\text{CapEx}$ discipline |
| **2** | **$\text{EBITDA}$ Margin** | $\pm 1\text{ pp}$ shifts value by **$\text{Rs. } 1{,}016$/share** ($2\text{ pp}$ total swing: $\text{Rs. } 8{,}648$ to $\text{Rs. } 10{,}680$ = **$\text{Rs. } 2{,}032$** range) | **Highest:** Monitor raw-material inflation & pricing power |
| **3–4** | **Volume Growth / $\text{WACC}$** | $\text{WACC}$ shifts generate a **$\text{Rs. } 1{,}286$** range; $-2\text{ pp}$ volume growth lowers value by $\text{Rs. } 767$ (to $\text{Rs. } 8{,}897$) | **Moderate:** Track capacity ramp & interest rates |
| **5** | **Terminal Growth ($g$)** | Generates **$\text{Rs. } 1{,}034$** total variance | **Lower:** Long-run macro anchor |
| **6 (Bottom)** | **Revenue per Vehicle** | Smallest valuation swing among the six inputs | **Lower:** Secondary refinement |

Operational parameters ($\text{CapEx}$ intensity and $\text{EBITDA}$ margin) dominate valuation variance relative to $\text{WACC}$ and $g$, directing analytical focus toward plant capital discipline and margin preservation.

## Two-Way Macroeconomic Sensitivity Analysis (WACC vs. Terminal Growth)

A **$5 \times 5$ two-way sensitivity matrix** ($25$ cells) crosses $\text{WACC} \in [10.0\%, 12.0\%]$ against $g \in [4.0\%, 6.0\%]$ holding Base Case cash flows fixed:
- **Monetary Tightening Regime ($\text{WACC} = 11.5\%, g = 4.5\%$):** **$\text{Rs. } 8{,}676$/share**.
- **Base Macro Environment ($\text{WACC} = 11.0\%, g = 5.0\%$):** **$\text{Rs. } 9{,}664$/share**.
- **Accommodative Regime ($\text{WACC} = 10.5\%, g = 5.5\%$):** **$\text{Rs. } 11{,}045$/share**.
- **Extreme Optimistic Corner ($\text{WACC} = 10.0\%, g = 6.0\%$):** **$\text{Rs. } 13{,}114$/share**.

Against the live market price ($\text{Rs. } 12{,}632$), **24 out of 25 macroeconomic combinations sit strictly below market price**. However, this matrix holds operating cash flows fixed and does not capture co-movement in volumes and margins.

## Bundling Correlated Drivers: Bear, Base, and Bull Scenarios

Because demand shocks and pricing power move unit volumes and margins together, bundling correlated FY2027–FY2031 operational paths (holding the $\text{CapEx}$ schedule, $\text{WACC} = 11.0\%$, and $g = 5.0\%$ fixed) yields three scenarios:

| Scenario | Volume Growth Path (FY27–FY31) | $\text{EBITDA}$ Margin Path (FY27–FY31) | FY2031 Revenue ($\text{Rs. crore}$) | FY2031 $\text{FCFF}$ ($\text{Rs. crore}$) | **Intrinsic $\text{DCF}$ Value / Share** |
|---|---|---|---:|---:|---:|
| **1 — Bear** | $10\%, 5\%, 5\%, 4\%, 4\%$ | $9.5\%, 10.0\%, 10.5\%, 10.5\%, 10.5\%$ | $2{,}78{,}680$ | $11{,}996$ | **$\text{Rs. } 7{,}366$** |
| **2 — Base** | $15\%, 8\%, 7\%, 6\%, 6\%$ | $10.0\%, 11.0\%, 12.0\%, 12.0\%, 12.0\%$ | $3{,}17{,}238$ | $17{,}649$ | **$\text{Rs. } 9{,}664$** |
| **3 — Bull** | $17\%, 10\%, 8\%, 8\%, 7\%$ | $10.5\%, 12.0\%, 13.0\%, 13.0\%, 13.0\%$ | $3{,}41{,}254$ | $21{,}766$ | **$\text{Rs. } 11{,}348$** |

Even the Bull case ($\text{Rs. } 11{,}348$) remains $\text{Rs. } 1{,}284$ below the live stock quote ($\text{Rs. } 12{,}632$), confirming that market pricing lies outside the entire defensible $\text{DCF}$ scenario band ($\text{Rs. } 7{,}366$–$\text{Rs. } 11{,}348$).

## Worked Example: Sensitivity, Scenario Valuation, and Football-Field Comparison for Maruti Suzuki

Aligning all intrinsic and relative valuation intervals on a unified axis produces a **Football-Field Chart** benchmarked against $P_{\text{market}} = \text{Rs. } 12{,}632$.

> [!example] Example: Aligning Multi-Method Valuation Ranges (Football-Field Analysis)
> Align all four valuation ranges for Maruti Suzuki on a unified $\text{Rs. } 6{,}000$ to $\text{Rs. } 16{,}000$ per-share scale, given:
> - **$\text{DCF}$ Operational Scenarios (Bear to Bull):** $\text{Rs. } 7{,}366$ to $\text{Rs. } 11{,}348$.
> - **$\text{DCF}$ Macro Parameter Sensitivity (Tightening to Accommodative $\text{WACC}$/$g$):** $\text{Rs. } 8{,}676$ to $\text{Rs. } 11{,}045$.
> - **Peer $\text{P/E}$ Range:** Mahindra ($26.6\text{x}$) to Hyundai ($32.0\text{x}$), applied to Maruti's FY2026 $\text{EPS} = \text{Rs. } 459.46$.
> - **Peer $\text{EV/EBITDA}$ Range:** Mahindra ($16.7\text{x}$) to Hyundai ($19.5\text{x}$), applied to Maruti's FY2026 $\text{EBITDA} = \text{Rs. } 21{,}524\text{ crore}$, with Cash & Investments $= \text{Rs. } 74{,}766\text{ crore}$, Debt $= \text{Rs. } 102\text{ crore}$, and $31.44\text{ crore}$ shares.
>
> Compute the exact low-to-high per-share bands for both peer multiple methods, compare all four bands against Maruti's live market price of $\text{Rs. } 12{,}632$, and explain what the disagreement between intrinsic and relative bands tells an investor.

**Solution:**

**1. Peer $\text{P/E}$ Range ($26.6\text{x}$ to $32.0\text{x}$):**

$$
\begin{aligned}
\text{Low (Mahindra } 26.6\text{x)} &= 26.6 \times 459.46 = \text{Rs. } 12{,}222\text{ per share} \\
\text{High (Hyundai } 32.0\text{x)} &= 32.0 \times 459.46 = \text{Rs. } 14{,}703\text{ per share}
\end{aligned}
$$

**2. Peer $\text{EV/EBITDA}$ Range ($16.7\text{x}$ to $19.5\text{x}$):**
Adding net cash ($\text{Rs. } 74{,}766 - 102 = \text{Rs. } 74{,}664\text{ crore}$) before dividing by $31.44\text{ crore}$ shares:

$$
\begin{aligned}
\text{Low (Mahindra } 16.7\text{x)} &= \frac{16.7 \times 21{,}524 + 74{,}664}{31.44} = \frac{3{,}59{,}451 + 74{,}664}{31.44} = \text{Rs. } 13{,}808\text{ per share} \\
\text{High (Hyundai } 19.5\text{x)} &= \frac{19.5 \times 21{,}524 + 74{,}664}{31.44} = \frac{4{,}19{,}718 + 74{,}664}{31.44} = \text{Rs. } 15{,}725\text{ per share}
\end{aligned}
$$

**3. Unified Multi-Method ("Football-Field") Comparison vs. Market Price ($\text{Rs. } 12{,}632$):**

| Valuation Methodology | Low ($\text{Rs.}$) | Mid / Base ($\text{Rs.}$) | High ($\text{Rs.}$) | Position of Market Price ($\text{Rs. } 12{,}632$) |
|---|---:|---:|---:|---|
| **$\text{DCF}$ Operational Scenarios** | $7{,}366$ | $9{,}664$ | $11{,}348$ | **Above entire band** ($+\text{Rs. } 1{,}284$ over Bull) |
| **$\text{DCF}$ Macro Sensitivity ($\text{WACC}$/$g$)** | $8{,}676$ | $9{,}664$ | $11{,}045$ | **Above entire band** ($+\text{Rs. } 1{,}587$ over Accommodative) |
| **Peer $\text{P/E}$ Multiples ($26.6\text{x}$–$32.0\text{x}$)** | $12{,}222$ | $13{,}462$ | $14{,}703$ | **Inside band** (near lower end) |
| **Peer $\text{EV/EBITDA}$ ($16.7\text{x}$–$19.5\text{x}$)** | $13{,}808$ | $14{,}766$ | $15{,}725$ | **Below entire band** |

**4. Economic Interpretation:**
Market pricing sits strictly above both intrinsic $\text{DCF}$ bands while falling inside peer $\text{P/E}$ and below peer $\text{EV/EBITDA}$, indicating that equity investors are anchoring Maruti to stretched Indian auto sector multiples rather than standalone cash flows. If industry multiples undergo **sector-wide de-rating** (compression across all auto peers), relative multiples provide no downside protection, whereas $\text{DCF}$ flags overvaluation early. $\blacksquare$

## Formalising the Investment Call: Margin of Safety, Triggers, and Named Risks

*(Terminology note: **profit margin** measures Income Statement profitability per rupee of sales; **Margin of Safety ($\text{MoS}$)** measures the valuation discount relative to intrinsic value.)*

> [!abstract] Definition: Margin of Safety and Rating Decision Rule
> The **Margin of Safety ($\text{MoS}$)** measures the percentage cushion between Base Case intrinsic value ($V_{\text{base}}$) and live market price ($P_{\text{market}}$):
> $$
> \text{Margin of Safety (MoS)} = \frac{V_{\text{base}} - P_{\text{market}}}{V_{\text{base}}}
> $$
> Under the formal rating decision rule:
> - **BUY:** $\text{MoS} \ge +15\%$ (at least a $15\%$ discount below intrinsic value).
> - **HOLD:** $-10\% < \text{MoS} < +15\%$ (trading near intrinsic value).
> - **SELL:** $\text{MoS} \le -10\%$ (trading at $\ge 10\%$ premium above intrinsic value).

This rule enforces the **Value Bargain vs. Value Trap** distinction: a low price is a *value bargain* only when backed by durable $\text{ROIC}$ and cash flows rather than structural decay (a *value trap*). Conversely, Maruti represents **an exceptional operating business ($36.4\%$ $\text{ROIC}$, net cash fortress) trading as an overpriced stock** ($> 30\%$ above cash-flow intrinsic value).

Every institutional call must specify:
1. **Explicit Revision Triggers (Catalysts):** Exact price levels and observable operational milestones (**catalysts**) that force a rating upgrade or revision.
2. **Quantified Named Risks:** Rupee-per-share impact of specific operating shocks relative to the Base Case.

## Worked Example: Margin of Safety, Price/Fundamental Triggers, and Risk Quantification

> [!example] Example: Finalising the Maruti Suzuki Investment Recommendation
> Using Maruti Suzuki's Base Case $\text{DCF}$ value ($V_{\text{base}} = \text{Rs. } 9{,}664$) and current market price ($P_{\text{market}} = \text{Rs. } 12{,}632$), together with the sensitivity results from Section 13.5:
> 1. Compute the Margin of Safety and apply the formal decision rule ($\text{Buy} \ge +15\%$, $\text{Hold}$ between $-10\%$ and $+15\%$, $\text{Sell} \le -10\%$) to issue the headline rating.
> 2. Derive the exact market-price trigger points to upgrade the call from **Sell to Hold** and from **Hold to Buy**, and state the fundamental operating trigger.
> 3. Quantify the three primary named downside risks to the Base Case valuation.

**Solution:**

**1. Margin of Safety and Headline Rating:**

$$
\text{MoS} = \frac{9{,}664 - 12{,}632}{9{,}664} = \frac{-2{,}968}{9{,}664} = -30.7\%
$$

Since $-30.7\% \le -10\%$, the decision rule issues an unambiguous **SELL** rating (reinforced by $P_{\text{market}}$ exceeding $24/25$ macro sensitivity cells and $\text{Rs. } 1{,}284$ above the Bull case).

**2. Explicit Revision Triggers:**
Solving $\frac{V_{\text{base}} - P}{V_{\text{base}}} = \text{MoS}_{\text{target}}$ for $P = V_{\text{base}} \times (1 - \text{MoS}_{\text{target}})$:
- **Price Trigger — Upgrade Sell $\to$ Hold ($\text{MoS} = -10\%$):**
  $$
  P_{\text{Hold}} = 9{,}664 \times (1 - (-0.10)) = 9{,}664 \times 1.10 = \text{Rs. } 10{,}630\text{ per share}
  $$
- **Price Trigger — Upgrade to Buy ($\text{MoS} = +15\%$):**
  $$
  P_{\text{Buy}} = 9{,}664 \times (1 - 0.15) = 9{,}664 \times 0.85 = \text{Rs. } 8{,}214\text{ per share}
  $$
- **Fundamental Operating Trigger — Upgrade Sell $\to$ Hold:** Sustaining **$\text{EBITDA}$ margins $> 13.0\%$ for a full fiscal year**, demonstrating pricing power and cost recovery above the $12.0\%$ Base Case steady state.

**3. Quantified Named Downside Risks (Relative to Base Case $\text{Rs. } 9{,}664$):**
- **Heavier $\text{CapEx}$ ($+1\text{ pp}$ of revenue):** Reduces intrinsic value by $\text{Rs. } 1{,}355$/share to **$\text{Rs. } 8{,}309$**.
- **Lasting Cost Pressure ($-1\text{ pp}$ $\text{EBITDA}$ margin):** Reduces intrinsic value by $\text{Rs. } 1{,}016$/share to **$\text{Rs. } 8{,}648$**.
- **Slower Volume Growth ($-2\text{ pp}$ annually):** Reduces intrinsic value by $\text{Rs. } 767$/share to **$\text{Rs. } 8{,}897$**. $\blacksquare$

## The One-Page Recommendation Brief and Common Analytical Pitfalls

> [!summary] Maruti Suzuki India Ltd — Capstone Recommendation Brief (18 Nov 2026)
> - **Headline Rating:** **SELL** (under formal Margin of Safety rule)
> - **Current Market Price:** $\text{Rs. } 12{,}632$ | **Base $\text{DCF}$ Intrinsic Value:** $\text{Rs. } 9{,}664$ | **Margin of Safety:** $-30.7\%$
> - **$\text{DCF}$ Scenario Range:** $\text{Rs. } 7{,}366$ (Bear) – $\text{Rs. } 9{,}664$ (Base) – $\text{Rs. } 11{,}348$ (Bull)
> - **Peer Relative Range:** $\text{Rs. } 12{,}222$–$\text{Rs. } 14{,}703$ ($\text{P/E}$, avg. $\text{Rs. } 13{,}462$) | $\text{Rs. } 13{,}808$–$\text{Rs. } 15{,}725$ ($\text{EV/EBITDA}$, avg. $\text{Rs. } 14{,}766$)
> - **Core Thesis:** Maruti is an exceptional operating franchise ($36.4\%$ $\text{ROIC}$, near-zero debt, $\text{Rs. } 74{,}766\text{ crore}$ cash cushion), but at $\text{Rs. } 12{,}632$ the stock trades above $24/25$ macro sensitivity cells and $\text{Rs. } 1{,}284$ above the Bull $\text{DCF}$ case, supported only by stretched sector multiples.
> - **Top Named Risks:** $+1\text{ pp}$ $\text{CapEx}$ ($\to \text{Rs. } 8{,}309$); $-1\text{ pp}$ $\text{EBITDA}$ margin ($\to \text{Rs. } 8{,}648$); $-2\text{ pp}$ volume growth ($\to \text{Rs. } 8{,}897$).
> - **Revision Triggers:** Upgrade to **Hold** if price falls to $\text{Rs. } 10{,}630$ or full-year $\text{EBITDA}$ margin exceeds $13.0\%$; upgrade to **Buy** if price falls to $\text{Rs. } 8{,}214$.

> [!warning] Four Recommendation Pitfalls to Avoid
> 1. **Equating business quality with a "Buy at any price":** High $\text{ROIC}$ ($36.4\%$) does not justify paying $> 30\%$ above intrinsic value.
> 2. **Quoting $\text{DCF}$ without peer multiples:** Multiples diagnose sector sentiment driving the market-price gap.
> 3. **Leaving risks unquantified:** Operational risks must be stated in exact rupee-per-share impact.
> 4. **Treating calls as permanent verdicts:** Every rating is time-bound to explicit dates, prices, and assumptions.

Section `13.6` implements this complete four-stage pipeline inside the live Capstone Excel workbook.

---

# 13.6 Experiential Learning (EL) Lab: Integrated Valuation Workbook Architecture

The Week 13 workbook (`AFA1_Week13_Lab_Data.xlsx`) operationalises Sections `13.2`–`13.5` in a dynamically linked Excel model embodying three principles: (1) compact operational drivers generate balanced statements and $\text{FCFF}$, (2) $\text{DCF}$ and peer multiples answer distinct questions, and (3) investment ratings pair Margin of Safety with valuation ranges, explicit triggers, and rupee-quantified risks.

## Workbook Structure and Color Conventions

The workbook separates documentation, immutable inputs, and computational logic across **three tabs**:
- **`ReadMe`:** Case brief, **data provenance** (FY2026 standalone statements restated for the December 2025 SMG merger; $31.44\text{ crore}$ shares; NSE closing prices on 18 November 2026), modelling conventions, and formula references.
- **`Maruti Data`:** Read-only single source of truth storing FY2024–FY2026 historicals, 31 March 2026 balance sheet, 5-year drivers across three scenarios (`1` Bear, `2` Base, `3` Bull), constant parameters (tax rate, treasury yield, interest cost, dividend payout, $\text{CAPM}$ inputs, $g$), market price, and FY2026 standalone peer multiples (Hyundai Motor India, Mahindra & Mahindra).
- **`Model`:** Four-part computational engine—**Part A:** Forecast & Income Statement; **Part B:** Balance Sheet, Cash Flow & $\text{FCFF}$; **Part C:** $\text{WACC}$, $\text{DCF}$ & Peer Multiples; and **Part D:** Scenario Recording & Recommendation.

`Model` uses a **four-colour visual convention**:
- **Grey cells:** Fixed constants or direct links to read-only `Maruti Data` figures.
- **Blue cells:** Worked FY2027 template formulas to audit and drag across FY2028–FY2031.
- **Yellow cells:** Target computation cells populated exclusively with dynamic Excel formulas (zero hardcoding).
- **Orange cell (`Model!B4`):** Master scenario selector (`1` = Bear, `2` = Base, `3` = Bull); initialised at `2`, cycled through `1` and `3` in Part D, and reset to `2` before saving.

## Model Design, Unit Conventions, and Core Formula Architecture (Parts A–D)

Absolute `$` anchors lock references to `$B$4` and fixed `Maruti Data` parameters while allowing formulas to drag horizontally across FY2028–FY2031:

1. **Dynamic Scenario Switching (`CHOOSE`):**
   Volume Growth (Row 7) and $\text{EBITDA}$ Margin (Row 11) query `$B$4` via `CHOOSE`:
   ```excel
   =CHOOSE($B$4, 'Maruti Data'!C21, 'Maruti Data'!C22, 'Maruti Data'!C23)
   ```
   `$B$4` remains anchored while column `C` shifts across `D:G` (FY2028–FY2031), updating all downstream statements instantaneously.

2. **Part A — Forecast & Income Statement Linkages:**
   - **Disaggregated Revenue & Unit Conversion:** `=C8*C9*1000` multiplies volume (lakhs, Row 8) by realisation ($\text{Rs. lakh}$/vehicle, Row 9) and scales by $1{,}000$ into $\text{Rs. crore}$.
   - **Non-Circular Treasury Income:** `='Maruti Data'!$B$34*B27` applies the $6.0\%$ yield (`$B$34`) to *opening* Cash & Investments (`B27`), preventing circular references and keeping treasury income below $\text{EBIT}$ (entering Net Profit, excluded from $\text{NOPAT}$ and $\text{FCFF}$).
   - **Financing & Taxes:** Constant Interest Cost ($\text{Rs. } 240\text{ crore}$/year), $25\%$ tax rate, and $30\%$ dividend payout complete the Income Statement.

3. **Part B — Balance Sheet, Cash Plug, Zero Balance Check, and $\text{FCFF}$:**
   - **Fixed Assets Roll-Forward:** `=B23+C22-C13` ($\text{Opening} + \text{CapEx} - \text{D\&A}$).
   - **Negative $\text{NWC}$ & $\Delta\text{NWC}$:** `=-7.59% * Revenue` and $\Delta\text{NWC} = \text{NWC}_t - \text{NWC}_{t-1}$, releasing cash when $\Delta\text{NWC} < 0$.
   - **Operating Cash Flow & Cash Plug:** $\text{CFO}$ (`=C19+C13-C25`) feeds Cash & Investments as the balancing plug (`=B27+C29-C22-C26`). Debt remains $\text{Rs. } 102\text{ crore}$, and Equity rolls forward via $\text{Opening} + \text{Net Profit} - \text{Dividends}$.
   - **Zero Balance Check (Row 31):** `=C23+C24+C27-C28-C30` must equal **`0`** across all five forecast columns and all three scenarios.
   - **Free Cash Flow to the Firm (Row 33):** `=C32+C13-C22-C25` ($\text{NOPAT} + \text{D\&A} - \text{CapEx} - \Delta\text{NWC}$).

4. **Part C — $\text{WACC}$, $\text{DCF}$, Guardrails, and Relative Multiples:**
   - **Cost of Capital:** $k_e = r_f + \beta \times \text{ERP} = 11.0\%$, with $\text{WACC} = k_e$ due to negligible debt ($0.03\%$).
   - **Explicit $\text{PV}$ (`SUMPRODUCT`):** Inner product of the five $\text{FCFF}$ cells and five discount factors $1/(1+\text{WACC})^t$.
   - **Terminal Value & Guardrail:** `=FCFF_FY2031 * (1 + g) / (WACC - g)`, discounted by $DF_5$, verifying $\text{PV}(\text{TV})/\text{EV} \in [50\%, 85\%]$ ($80.0\%$ in Base Case).
   - **Symmetric $\text{EV}$-to-Equity Bridge:** Both $\text{DCF}$ and Peer $\text{EV/EBITDA}$ apply `=(EV + FY2026 Cash & Investments - FY2026 Debt) / 31.44`, retaining $\text{Rs. } 2{,}375$/share of net cash.
   - **Comparable Peer Benchmarks:** Uses `AVERAGE` across FY2026 standalone $\text{P/E}$ and $\text{EV/EBITDA}$ multiples for Hyundai Motor India and Mahindra & Mahindra.

## Scenario Switching and Sanity-Check Protocol

In Part D, cycling `Model!B4` through `1` (Bear), `2` (Base), and `3` (Bull) enforces three audit checkpoints:
1. Verify **Zero Balance Check (Row 31) $= 0$** across all five years under Bear, Base, and Bull.
2. Verify **$\text{PV}(\text{TV}) / \text{EV} \in [50\%, 85\%]$** across scenarios.
3. Record the operational band (**Bear $\text{Rs. } 7{,}366$**, **Base $\text{Rs. } 9{,}664$**, **Bull $\text{Rs. } 11{,}348$**) alongside peer benchmarks (**$\text{Rs. } 13{,}462$** $\text{P/E}$, **$\text{Rs. } 14{,}766$** $\text{EV/EBITDA}$), compute $\text{MoS} = -30.7\%$ against $\text{Rs. } 12{,}632$, **reset `B4` to `2` (Base)**, and document the **SELL** verdict with price/operating triggers and rupee-quantified downside risks.

## Closing the 13-Week Arc: From Raw Annual Report to Boardroom Verdict

Across the three parts of **Applied Financial Analytics – I**, the full valuation stack integrates:
- **Part I (Weeks 1–3):** Isolating operational $\text{ROIC}$ from balance-sheet cash drag ($\text{ROE}$) and reconciling accrual earnings to cash flow.
- **Part II (Weeks 4–6):** Discounting future cash flows at risk-adjusted hurdle rates ($\text{WACC}$).
- **Part III (Weeks 7–13):** Linking strategy to zero-balance-checked three-statement models, triangulating absolute $\text{DCF}$ against relative peer multiples without naive averaging, stress-testing sensitivities and correlated scenarios, and enforcing Margin of Safety rules with falsifiable triggers and quantified risks.

---

# Skeleton Index

## 13.1 Capstone Overview: Synthesising the Valuation Toolkit

**End-to-End Capstone Architecture**
- Synthesise how the three Parts of Applied Financial Analytics – I connect into the end-to-end Week 13 valuation capstone.
- Outline the sequential analytical stages (including the EL Lab implementation) that transform raw published financial statements into a defensible investment recommendation.
- Explain why headline revenue, net profit, and trailing earnings multiples alone are insufficient to determine whether a stock is a Buy, Hold, or Sell.
- Articulate the core philosophy of integrated valuation regarding point estimates versus internally consistent ranges and embedded market expectations.

## 13.2 Reading Financial Statements and Constructing the Business Narrative

### Operational Drivers vs. Financial Structures
- Distinguish between operational drivers and financial structures in a company's financial statements, and explain why analysts must evaluate them separately before combining them.

### The Four Pillars of Financial Statement Analysis
- State the four interconnected pillars used to convert raw financial statements into a grounded strategic business narrative.

**Pillar 1: Revenue Mechanics (Volume, Segment Mix, and Price Realisation)**
- State the operational revenue identity for an automotive manufacturer, including the exact unit-conversion factor relating lakh vehicles and $\text{Rs. lakh}$ per vehicle to $\text{Rs. crore}$.
- Compare the structural durability of volume-driven revenue growth versus price- and product-mix-driven revenue growth.
- Explain why domestic and export unit volumes should be analysed independently.

**Pillar 2: Profitability Trends and Reporting Basis Normalisation**
- Define $\text{EBITDA}$, $\text{EBITDA}$ margin, and $\text{EBIT}$, and diagnose what is signalled when operating profit and net profit growth lag topline revenue growth.
- Distinguish among physical asset depreciation, intangible asset amortisation, and loan amortisation.
- Contrast standalone versus consolidated financial statements, and explain why auditing footnote disclosures for mergers and restatements is critical when evaluating multi-year trends.

**Pillar 3: Capital Health — ROIC, Economic Profit Spread, and Cash Drag on ROE**
- Define $\text{NOPAT}$, Invested Capital (from both the operating-asset side and the financing side), $\text{ROIC}$, and Economic Profit Spread.
- Distinguish among the three distinct meanings of "capital" in corporate valuation: Invested Capital, Net Working Capital, and Capital Expenditure.
- Explain how comparing $\text{ROIC}$ against $\text{WACC}$ diagnoses the presence or absence of a durable competitive moat.
- Analyse how accumulating large, low-yielding cash and investment reserves affects insolvency risk, operating $\text{ROIC}$, and headline $\text{ROE}$.

**Pillar 4: Enterprise Value vs. Market Capitalisation**
- Define Enterprise Value ($\text{EV}$) and Market Capitalisation, explaining what economic claim each isolates and why debt is added while cash is subtracted in $\text{EV}$.
- Distinguish among Book Value, Market Value, and Intrinsic Value.
- Analyse the valuation distortion created when operating multiples are computed using Market Capitalisation instead of Enterprise Value for a cash-rich company.

### Worked Example: Decomposing Maruti Suzuki's Historical Financial Narrative (FY2024–FY2026)
- **Complete Problem Statement:** Given Maruti Suzuki India Limited's standalone financial summary ($\text{Rs. crore}$ unless stated; FY2025 and FY2026 restated for the December 2025 Suzuki Motor Gujarat merger; FY2024 original standalone):
  - FY2024: Vehicles sold $= 21.353\text{ lakh}$; Revenue $= 1{,}40{,}933$; $\text{EBITDA} = 16{,}449$; $\text{D\&A} = 3{,}022$; Other income $= 3{,}807$; Net profit $= 13{,}209$; $\text{EPS} = \text{Rs. } 420.14$.
  - FY2025: Vehicles sold $= 22.343\text{ lakh}$; Revenue $= 1{,}52{,}868$; $\text{EBITDA} = 20{,}217$; $\text{D\&A} = 5{,}607$; Other income $= 4{,}997$; Net profit $= 14{,}298$; $\text{EPS} = \text{Rs. } 454.75$.
  - FY2026: Vehicles sold $= 24.227\text{ lakh}$ ($19.75\text{ lakh}$ domestic, $+12\%$ over 2 yrs; $4.48\text{ lakh}$ exports, $+22\%$ over 2 yrs); Revenue $= 1{,}83{,}266$; $\text{EBITDA} = 21{,}524$; $\text{D\&A} = 6{,}740$; Other income $= 4{,}318$; Net profit $= 14{,}445$; $\text{EPS} = \text{Rs. } 459.46$.
  - Balance Sheet (31 March 2026, $\text{Rs. crore}$): Fixed Assets (incl. CWIP) $= 44{,}350$; $\text{NWC} = -13{,}904$; Cash & Investments $= 74{,}766$; Debt $= 102$; Shareholders' Equity $= 1{,}05{,}110$.
  - Market Data (18 Nov 2026): Share price $= \text{Rs. } 12{,}632$; Shares $= 31.44\text{ crore}$; Market Cap $= \text{Rs. } 3{,}97{,}153\text{ crore}$; Tax rate $= 25\%$; Initial cost of capital estimate $= 8\%$–$10\%$.
  1. Decompose FY2024–FY2026 revenue growth into volume and price/mix components and interpret domestic vs. export dynamics.
  2. Analyse profitability trends and $\text{EBITDA}$ margin trajectory from FY2024 to FY2026.
  3. Compute FY2026 $\text{NOPAT}$, Invested Capital, $\text{ROIC}$, economic profit spread, cash share of equity, and headline $\text{ROE}$.
  4. Compute FY2026 Enterprise Value and compare $\text{EV}/\text{EBITDA}$ against $\text{Market Cap}/\text{EBITDA}$.

### Mapping Management Guidance into Stress-Tested Scenarios and Implied Market Expectations
- Explain how to test management's forward guidance (including greenfield expansion and export targets) against operational constraints such as input-cost inflation and $\text{CapEx}$ commitments.
- Explain how to frame Base, Downside, and Upside scenarios around guidance and use them to test implied market expectations embedded in a live stock price.

### Five Common Financial Statement Reading Pitfalls
- Identify and explain five common mistakes analysts make when reading published financial statements.

### The Master Financial Story Workflow
- State the seven-step sequential workflow for converting published company statements into a stress-tested business narrative.

## 13.3 Building the Integrated 5-Year Forecast and Free Cash Flow

### Bridging Qualitative Narrative to Quantitative Drivers
- Explain the principle of narrative-to-numbers discipline and state the three essential functions performed by an integrated three-statement forecast.

### Forecast Driver Mechanics and Accounting Linkages
- Construct a driver-mapping matrix connecting qualitative strategic claims to explicit quantitative model drivers and financial statement outputs.
- Write the disaggregated revenue forecast equations separating physical volume growth from unit realisation growth.
- Distinguish between operating leverage and financial leverage, explain why flat extrapolation of historical operating margins is flawed during greenfield capacity ramp-up, and write the Fixed Assets roll-forward identity.
- Define Net Working Capital ($\text{NWC}$) and $\Delta\text{NWC}$, and analyse the cash-flow mechanism of revenue growth when a firm operates with negative $\text{NWC}$ versus positive $\text{NWC}$.
- Derive the complete three-statement linkage equations (Income Statement, $\text{CFO}$, Cash & Investments as the balancing plug, Shareholders' Equity roll-forward, Zero Balance Check, and $\text{FCFF}$).
- Explain which cash balance base is used to compute treasury income to prevent circularity, and justify why treasury income enters Net Profit but must be excluded from $\text{FCFF}$.

### Worked Example: Maruti Suzuki FY2027 Integrated Forecast and FCFF Derivation
- **Complete Problem Statement:** Starting from Maruti Suzuki's FY2026 baseline (Vehicles sold $= 24.22713\text{ lakh}$; Revenue per vehicle $= \text{Rs. } 7.56449\text{ lakh}$; Revenue $= \text{Rs. } 1{,}83{,}266\text{ crore}$; Fixed Assets $= 44{,}350$; $\text{NWC} = -13{,}904$; Cash & Investments $= 74{,}766$; Debt $= 102$ held constant; Shareholders' Equity $= 1{,}05{,}110$, all in $\text{Rs. crore}$), apply the FY2027 Base Case drivers:
  - Volume growth $= 15.0\%$; Revenue per vehicle growth $= 3.0\%$.
  - $\text{EBITDA}$ margin $= 10.0\%$; $\text{D\&A} = 3.7\%$ of revenue; $\text{CapEx} = 6.0\%$ of revenue; $\text{NWC} = -7.59\%$ of revenue.
  - Tax rate $= 25.0\%$; Treasury yield $= 6.0\%$ on opening cash & investments; Interest cost $= \text{Rs. } 240\text{ crore}$; Dividend payout $= 30.0\%$ of net profit.
  Compute step by step: (1) FY2027 Revenue, $\text{EBITDA}$, $\text{EBIT}$, and $\text{NOPAT}$; (2) FY2027 Net Profit and Dividends; (3) FY2027 $\text{CapEx}$, $\text{NWC}$, $\Delta\text{NWC}$, and $\text{FCFF}$; and (4) FY2027 closing Balance Sheet items and verify the zero balance check.

### Five-Year Cash Flow Trajectory: Non-Linear Scaling and Phase Transition
- Analyse why $\text{FCFF}$ growth can diverge sharply from topline revenue and physical volume growth as a business transitions from an intensive capacity-building phase to a mature harvest phase.

### Beyond Mathematical Balance: Strategic Sanity Checks and Operational Stress Tests
- Explain why achieving a zero balance check across every forecast year is necessary but insufficient to validate a financial forecast.
- Evaluate what large projected cash accumulation and rising $\text{ROIC}$ imply about strategic capital allocation, and analyse the cash-flow impact if supplier credit terms tighten.

### Common Forecasting Pitfalls and the Seven-Step Forecasting Workflow
- Identify and explain four classic forecasting errors.
- State the seven-step integrated forecasting workflow in sequence.

## 13.4 Multi-Method Valuation: Discounted Cash Flows and Comparable Multiples

### Why Valuation Methods Disagree: Absolute vs. Relative Paradigms
- Compare $\text{DCF}$, Peer $\text{P/E}$, Peer $\text{EV/EBITDA}$, and Live Market Price in terms of valuation paradigm, the exact economic question each answers, and core dependencies.
- Explain the purpose of valuation triangulation when methodologies yield divergent estimates.

### Estimating the Cost of Capital (CAPM and WACC)
- State the $\text{CAPM}$ formula for cost of equity ($k_e$) and the formula for $\text{WACC}$, defining every variable and explaining how beta captures systematic risk.
- Explain the economic mechanism behind applying an after-tax adjustment to the cost of debt but not to the cost of equity.

### Worked Example: Estimating Maruti Suzuki's Cost of Equity and WACC
- **Complete Problem Statement:** Given risk-free rate $r_f = 7.0\%$, Equity Risk Premium $\text{ERP} = 5.0\%$, equity beta $\beta = 0.8$, market value of equity $E = \text{Rs. } 3{,}97{,}153\text{ crore}$, and total debt $D = \text{Rs. } 102\text{ crore}$, compute Maruti Suzuki's cost of equity ($k_e$) and $\text{WACC}$, and interpret the economic meaning of $\beta = 0.8$ and the capital structure weights.

### Intrinsic Valuation: Five-Year DCF Model and Validation Guardrails
- Distinguish between explicit forecast-period growth and long-run terminal perpetual growth ($g$).
- State the six sequential steps of a five-year Enterprise Value $\text{DCF}$ model, including discounting mechanics, the Gordon Growth Terminal Value equation, and the $\text{EV}$-to-Equity bridge.
- State the four mandatory validation guardrails used to audit $\text{DCF}$ model integrity, and explain how to cross-check a Gordon Growth Terminal Value using its implied exit multiple.

### Worked Example: Step-by-Step DCF Valuation of Maruti Suzuki
- **Complete Problem Statement:** Given Maruti Suzuki's Base Case 5-year $\text{FCFF}$ projections ($\text{Rs. crore}$): FY2027 $= 7{,}836$; FY2028 $= 9{,}519$; FY2029 $= 13{,}648$; FY2030 $= 16{,}165$; FY2031 $= 17{,}649$, together with $\text{WACC} = 11.0\%$, long-run perpetual growth rate $g = 5.0\%$, FY2026 Cash & Investments $= \text{Rs. } 74{,}766\text{ crore}$, Debt $= \text{Rs. } 102\text{ crore}$, and Shares outstanding $= 31.44\text{ crore}$:
  1. Calculate the Present Value of the five explicit cash flows.
  2. Calculate the Terminal Value at FY2031 and its Present Value.
  3. Compute Enterprise Value, Equity Value, and Intrinsic $\text{DCF}$ Value per Share.
  4. Perform all four $\text{DCF}$ model validation checks.

### Relative Valuation: Comparable Peer Multiples (P/E and EV/EBITDA)
- State the formulas for deriving implied share price from Peer $\text{P/E}$ and Peer $\text{EV/EBITDA}$, explaining why one lands directly at Equity Value while the other requires an explicit balance-sheet bridge.

### Worked Example: Peer Multiple Valuation of Maruti Suzuki (P/E and EV/EBITDA)
- **Complete Problem Statement:** Given FY2026 standalone peer multiples (18 Nov 2026): Hyundai Motor India ($\text{P/E} = 32.0\text{x}$, $\text{EV/EBITDA} = 19.5\text{x}$) and Mahindra & Mahindra ($\text{P/E} = 26.6\text{x}$, $\text{EV/EBITDA} = 16.7\text{x}$), and Maruti Suzuki's FY2026 standalone metrics ($\text{EPS} = \text{Rs. } 459.46$, $\text{EBITDA} = \text{Rs. } 21{,}524\text{ crore}$, Cash & Investments $= \text{Rs. } 74{,}766\text{ crore}$, Debt $= \text{Rs. } 102\text{ crore}$, Shares $= 31.44\text{ crore}$, Market Price $= \text{Rs. } 12{,}632$, Base $\text{DCF} = \text{Rs. } 9{,}664$):
  1. Compute Maruti's implied share price from the peer average $\text{P/E}$ multiple and compare it to both market price and $\text{DCF}$ value.
  2. Compute Maruti's implied Enterprise Value, Equity Value, and share price from the peer average $\text{EV/EBITDA}$ multiple.
  3. Explain economically why peer multiples can diverge substantially from $\text{DCF}$.

### Triangulating Divergent Signals, Common Pitfalls, and the Eight-Step Valuation Pipeline
- Identify and critique four critical pitfalls analysts must avoid when triangulating intrinsic and relative valuation methods.
- Outline the eight-step practical valuation reconciliation pipeline.

## 13.5 Sensitivity Analysis, Scenario Modeling, and the Investment Recommendation

### Escaping False Precision: From Point Estimates to Valuation Ranges
- Define false precision in equity valuation, distinguish between sensitivity analysis and scenario modelling, and list the four stages of the risk-assessment pipeline.

### One-Way Sensitivity Analysis and the Tornado Chart
- Explain how one-way sensitivity analysis is executed, distinguish percentage points ($\text{pp}$) from relative percent changes, and explain how a tornado chart is constructed and interpreted.
- Evaluate the relative valuation sensitivity of Maruti Suzuki's operational drivers versus macroeconomic/pricing drivers, and explain how that ranking guides research allocation.

### Two-Way Macroeconomic Sensitivity Analysis (WACC vs. Terminal Growth)
- Explain how a two-way $\text{WACC}$-vs.-$g$ sensitivity matrix captures co-moving central-bank policy regimes (tightening versus accommodative) and how overlaying market price tests embedded optimism.
- State the key structural limitation of a two-way macroeconomic sensitivity matrix.

### Bundling Correlated Drivers: Bear, Base, and Bull Scenarios
- Explain why real-world risk analysis bundles correlated operational assumptions into Bear, Base, and Bull scenarios rather than perturbing inputs independently.
- Explain what comparing a live market price against the Bear-to-Bull $\text{DCF}$ range reveals about investor expectations.

### Worked Example: Sensitivity, Scenario Valuation, and Football-Field Comparison for Maruti Suzuki
- **Complete Problem Statement:** Align four valuation ranges for Maruti Suzuki on a unified $\text{Rs. } 6{,}000$ to $\text{Rs. } 16{,}000$ per-share scale, given:
  - $\text{DCF}$ Operational Scenarios (Bear to Bull): $\text{Rs. } 7{,}366$ to $\text{Rs. } 11{,}348$.
  - $\text{DCF}$ Macro Parameter Sensitivity (Tightening to Accommodative $\text{WACC}$/$g$): $\text{Rs. } 8{,}676$ to $\text{Rs. } 11{,}045$.
  - Peer $\text{P/E}$ range: $26.6\text{x}$ to $32.0\text{x}$, applied to FY2026 $\text{EPS} = \text{Rs. } 459.46$.
  - Peer $\text{EV/EBITDA}$ range: $16.7\text{x}$ to $19.5\text{x}$, applied to FY2026 $\text{EBITDA} = \text{Rs. } 21{,}524\text{ crore}$, with Cash & Investments $= \text{Rs. } 74{,}766\text{ crore}$, Debt $= \text{Rs. } 102\text{ crore}$, and $31.44\text{ crore}$ shares.
  Compute the exact low-to-high per-share bands for both peer multiple methods, compare all four bands against Maruti's live market price of $\text{Rs. } 12{,}632$, and explain what the divergence between intrinsic and relative ranges reveals about sector-wide de-rating risk.

### Formalising the Investment Call: Margin of Safety, Triggers, and Named Risks
- Distinguish between profit margin and Margin of Safety ($\text{MoS}$), define $\text{MoS}$ mathematically, and state the rating decision rule thresholds for Buy, Hold, and Sell.
- Contrast a value bargain, a value trap, and an overpriced quality franchise.
- Explain why an institutional investment call requires both explicit revision triggers (catalysts) and rupee-quantified named risks.

### Worked Example: Margin of Safety, Price/Fundamental Triggers, and Risk Quantification
- **Complete Problem Statement:** Using Maruti Suzuki's Base Case $\text{DCF}$ value ($V_{\text{base}} = \text{Rs. } 9{,}664$), current market price ($P_{\text{market}} = \text{Rs. } 12{,}632$), and one-way sensitivity impacts ($+1\text{ pp}$ $\text{CapEx} = -\text{Rs. } 1{,}355$/share; $-1\text{ pp}$ $\text{EBITDA}$ margin $= -\text{Rs. } 1{,}016$/share; $-2\text{ pp}$ volume growth $= -\text{Rs. } 767$/share):
  1. Compute the Margin of Safety and apply the formal decision rule ($\text{Buy} \ge +15\%$, $\text{Hold}$ between $-10\%$ and $+15\%$, $\text{Sell} \le -10\%$) to determine the headline rating.
  2. Derive the exact market-price triggers to upgrade from Sell to Hold and to Buy, and state the fundamental operating trigger for an upgrade.
  3. Quantify the resulting per-share intrinsic value under each of the three named downside risks.

### The One-Page Recommendation Brief and Common Analytical Pitfalls
- List the essential components of a boardroom-ready one-page investment recommendation brief.
- Identify and explain four common analytical pitfalls to avoid when issuing an investment call.

## 13.6 Experiential Learning (EL) Lab: Integrated Valuation Workbook Architecture

### Workbook Structure and Color Conventions
- Describe the architectural separation of the three tabs (`ReadMe`, `Maruti Data`, `Model`) and explain the four-colour cell convention enforced across the Week 13 capstone workbook.

### Model Design, Unit Conventions, and Core Formula Architecture (Parts A–D)
- Explain how the dynamic scenario switch and absolute cell references drive Parts A–D of the linked Excel model without hardcoded intermediates.
- State the exact formula architecture for disaggregated Revenue, non-circular Treasury Income, Fixed Assets, negative $\text{NWC}$, Cash & Investments as the balancing plug, the Zero Balance Check, $\text{FCFF}$, explicit $\text{PV}$ discounting, Terminal Value and its sanity guardrail, and the symmetric $\text{EV}$-to-Equity per-share bridge.

### Scenario Switching and Sanity-Check Protocol
- Outline the audit and recording checkpoints required when cycling the scenario switch across Bear, Base, and Bull cases in Part D of the lab.

### Closing the 13-Week Arc: From Raw Annual Report to Boardroom Verdict
- Synthesise how financial diagnostics (Part I), capital allocation and risk principles (Part II), and integrated valuation and stress-testing (Part III) combine into a unified workflow for an MSc DSAI analyst.
