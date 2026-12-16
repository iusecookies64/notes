# 10.1 Architecture of an Integrated Financial Model

Weeks 8 and 9 treated projected revenue, operating profit, capital expenditures, and working capital as pre-supplied rows. In Week 8's simplified DCF for **NovaTech Ltd**, projecting each line as an isolated percentage of revenue forced **Return on Invested Capital ($ROIC$)**—after-tax operating profit divided by cumulative long-term operating capital (factories, equipment, and operating working capital)—to rise from $20\%$ to $24.9\%$, inflating implied equity value to $\text{Rs. } 224$ per share against a $\text{Rs. } 160$ market price. Week 10 resolves this distortion by engineering a **dynamically linked three-statement financial model** from operational drivers, ensuring that every growth assumption propagates consistently across the Income Statement, Balance Sheet, Cash Flow Statement, and DCF valuation.

## The Silent Failure of Unlinked Spreadsheets

When revenue growth, operating expenses, and **Capital Expenditures ($CapEx$)** (cash spent acquiring or upgrading long-lived physical assets) sit in disconnected tabs, raising projected sales volume increases revenue without triggering the corresponding Balance Sheet expansion in plant capacity, **inventory** (raw materials and finished goods held for sale), or **receivables** (unpaid customer credit invoices).

> [!note] "Capital" in Corporate Finance
> - **Invested Capital:** Cumulative long-term operating funding (debt plus equity, net of excess cash) deployed in productive assets; the denominator of $ROIC$.
> - **Capital Expenditure ($CapEx$):** Periodic cash flow spent acquiring or maintaining physical fixed assets (Property, Plant, and Equipment).
> - **Working Capital:** Short-term operating cash tied up in inventory and receivables net of supplier credit (modeled explicitly in Section 10.3).

> [!warning] Silent Failure in Unlinked Models
> When revenue and profit scale independently of fixed-asset and working-capital schedules, projected $ROIC$ rises artificially without an underlying efficiency gain—overstating free cash flows and intrinsic valuation with no automated error alert.

Recall also the distinction between **$ROIC$** (an *accounting operating return* on deployed capital) and **$WACC$** (the *required market return* demanded by debt and equity investors). Artificially inflating $ROIC$ above $WACC$ manufactures phantom economic value. In the example below, **Net Operating Profit After Tax ($\text{NOPAT}$)** denotes pure operating profit after hypothetical unlevered corporate taxes (excluding interest expense), and **terminal growth** denotes the steady long-run growth rate beyond the explicit forecast window.

> [!example] Example: Exposing Silent ROIC Drift in NovaTech's 10-Year Projection
> Consider a 10-year projection for NovaTech (FY2021–FY2030) with the following assumptions:
> - **FY2021 Baseline:** Revenue $= \$1{,}000\text{ million}$, $\text{NOPAT} = \$200\text{ million}$ ($20\%$ constant NOPAT margin), $CapEx = \$55\text{ million}$ ($5.5\%$ of revenue), Invested Capital $= \$1{,}000\text{ million}$ (baseline $ROIC = 20.0\%$).
> - **Forecast Assumptions (2021–2030):** Revenue growth accelerates from $8\%$ to $11\%$ terminal growth, operating margins stay constant, and $CapEx$ remains flat at $5.5\%$ of revenue.
> - **FY2030 Unlinked Outcome:** Revenue $= \$2{,}158\text{ million}$, $\text{NOPAT} = \$432\text{ million}$, and Invested Capital $= \$1{,}735\text{ million}$.
>
> 1. Calculate NovaTech's implied FY2030 $ROIC$ under the flat $5.5\%$ $CapEx$ assumption and explain why it signals a modeling failure.
> 2. Explain how an integrated model exposes and resolves this distortion when $CapEx$ is adjusted to $7.5\%$ of revenue.

**Solution:**
1. **Implied $ROIC$ Drift:**
   $$
   \begin{aligned}
   \text{ROIC}_{2021} &= \frac{\text{NOPAT}_{2021}}{\text{Invested Capital}_{2021}} = \frac{\$200\text{M}}{\$1{,}000\text{M}} = 20.0\% \\
   \text{ROIC}_{2030} &= \frac{\text{NOPAT}_{2030}}{\text{Invested Capital}_{2030}} = \frac{\$432\text{M}}{\$1{,}735\text{M}} \approx 24.9\%
   \end{aligned}
   $$
   Between FY2021 and FY2030, $\text{NOPAT}$ rises by $116\%$ while Invested Capital grows by only $73.5\%$ because $CapEx$ stayed fixed at $5.5\%$ of sales without capacity linkage—quietly manufacturing a $+4.9\text{ percentage-point}$ $ROIC$ surge with no operational justification.

2. **Integrated Resolution:**
   An integrated model flags this $ROIC$ expansion via an automated ratio check. Updating the single $CapEx$ assumption cell on the Inputs sheet from $5.5\%$ to $7.5\%$ of revenue propagates automatically across fixed-asset schedules, the Balance Sheet, cash flows, and valuation—scaling Invested Capital with revenue and stabilizing $ROIC$ at a realistic $20.5\%$. $\blacksquare$

## Core Structural Building Blocks (Inputs, Calculations, Outputs)

Preventing silent drift requires strict separation of concerns across three architectural blocks.

> [!abstract] Definition: The Three-Block Integrated Model Architecture
> 1. **Inputs Block:** Centralizes all **hard-coded** historical actuals and forecast assumptions (growth rates, tax rates, working capital days—the average days sales or costs remain tied up in receivables, inventory, or payables). Under the **Single Source of Truth (SSOT)** rule, each assumption resides in exactly one cell.
> 2. **Calculations Workspace:** Contains all supporting schedules, operational projections, and financial statements. Every cell uses **dynamic formulas** referencing Inputs or prior calculations—zero hard-coded constants.
> 3. **Outputs Section:** Aggregates executive metrics—Free Cash Flow, **Net Present Value ($NPV$)** (present value of future cash inflows net of initial outlay), $ROIC$, and **intrinsic value per share**—alongside **automated validation checks**, notably $\text{Total Assets} - (\text{Total Liabilities} + \text{Shareholders' Equity}) = 0$.

A company's **Balance Sheet** records everything owned (**Assets**) against claims owed to creditors (**Liabilities**) and residual claims of stockholders (**Shareholders' Equity**), enforcing the accounting identity $\text{Assets} = \text{Liabilities} + \text{Equity}$ in every period. Stock accounts (Fixed Assets, Debt, Equity, Cash) evolve across time via a **roll-forward (corkscrew) schedule**:

$$
\text{Closing Balance}_t = \text{Opening Balance}_t + \text{Additions}_t - \text{Deductions}_t, \qquad \text{Opening Balance}_t = \text{Closing Balance}_{t-1}
$$

Outputs must also distinguish **book value** (historical accounting net worth), **market value** (live exchange price, e.g., NovaTech's $\text{Rs. } 160$), and **intrinsic value** (DCF-derived fundamental worth). With all three blocks wired together, updating any single input triggers an **automated dynamic loop** across all schedules while the balance check continuously verifies equilibrium.

## The Five Structural Layout Rules

1. **Single Source of Truth (SSOT):** Each assumption lives in exactly one Inputs cell; all downstream formulas reference that address.
2. **Zero Hard-Coding Inside Formulas:** Never embed literal constants inside calculation formulas (e.g., use `=Revenue * Inputs!CapEx_Pct`, never `=Revenue * 0.055`). Enforce uniform **sign conventions** throughout (either positive deductions subtracted, or negative deductions summed).
3. **Standardized Visual Colour-Coding:**
   - **Blue text (or blue fill):** Hard-coded inputs and assumptions.
   - **Black text:** Same-sheet calculation formulas.
   - **Dark teal or navy text** *(or **green text** in Wall Street investment banking templates)*: Cross-sheet links pulling from other tabs.
4. **Uniform Temporal Alignment:** Column timelines align identically across every sheet (e.g., Column C is FY2021 on every tab) so formulas copy horizontally without offset errors.
5. **Automated Check Rows:** Place balance-sheet and cash-tie-out checks ($\text{Assets} - (\text{Liabilities} + \text{Equity}) = 0$) at the bottom of primary schedules to flag broken links or sign errors immediately.

## The Five-Sheet Integrated Model Blueprint and Tool Independence

In NovaTech's five-sheet architecture, data flows monotonically left to right. Key terms in the workflow include: **Gross revenue** (total sales before operating costs), **variable costs** (volume-proportional outlays such as raw materials), **fixed overhead** (capacity costs such as rent and salaried staff), **Net PP&E** (Gross Property, Plant, and Equipment minus accumulated depreciation), **Retained Earnings** (cumulative net profits kept in the firm rather than paid as dividends), and **Unlevered Free Cash Flow ($FCFF$)** (operating cash flow after taxes and reinvestment available to all capital providers before debt service).

| Sheet | Name | Primary Role & Data Flow |
| :--- | :--- | :--- |
| **Sheet 1** | **Inputs** | Stores historical actuals and all forecast operational/financial drivers (SSOT). |
| **Sheet 2** | **Revenue & Costs** | Pulls volume, pricing, and cost drivers from Sheet 1 to project gross revenue, variable costs, and fixed overhead. |
| **Sheet 3** | **Supporting Schedules** | Computes roll-forward schedules for Fixed Assets ($CapEx$, depreciation, Net PP&E) and Working Capital (receivables, inventory, payables). |
| **Sheet 4** | **Linked Financial Statements** | Houses the Income Statement, Balance Sheet, and Cash Flow Statement in a closed dynamic loop (Net Income $\to$ Retained Earnings; BS changes $\to$ CFS; Closing Cash $\to$ BS). |
| **Sheet 5** | **Valuation Engine & Audit Summary** | Extracts $FCFF$ for DCF valuation (intrinsic value per share) and aggregates master check rows across all tabs. |

| Dimension | Legacy Unlinked Spreadsheets | Disciplined Integrated Architecture |
| :--- | :--- | :--- |
| **Statement Linkages** | IS, BS, and CFS built in isolated silos | Explicit closed mathematical loop across all three statements |
| **Assumptions** | Hard-coded or duplicated across tabs | Single Source of Truth (each input lives once) |
| **Error Detection** | Bad assumptions (e.g., $ROIC$ drift) pass silently | Automated check rows continuously audit internal logic |
| **Scenario Testing** | Slow, manual, error-prone | Instantaneous propagation across the full horizon |

> [!note] Tool Independence: Excel vs. Python
> The three-block architecture is tool-independent:
> - **Inputs:** Blue input cells in Excel $\leftrightarrow$ centralized configuration dictionaries in Python.
> - **Calculations:** Cell-referencing formulas in Excel $\leftrightarrow$ deterministic functions and loops in Python.
> - **Outputs & Audit Checks:** Balance check rows in Excel $\leftrightarrow$ automated `assert` statements in Python.

To avoid the arbitrary "% of revenue" shortcuts that distorted Week 8, Sheet 2 must derive top-line sales and operating costs directly from physical volume and pricing drivers in Section 10.2.

---

# 10.2 Driver-Based Revenue and Cost Forecasting

## Why Drivers Beat Aggregate Percentages

Two forecasts yielding identical $+11\%$ headline revenue growth differ fundamentally in analytical utility: an aggregate $+11\%$ extrapolation is opaque, whereas a bottom-up **unit-driver decomposition**—splitting growth into $+9\%$ physical unit volume and $+2\%$ **Average Selling Price ($\text{ASP} = \text{Total Revenue} / \text{Units Sold}$)**—provides two critical advantages:

1. **Operational Auditability Against Constraints:** Separately stress-tests *market demand growth* (industry absorption for $+9\%$ units), *manufacturing capacity limits* (whether existing PP&E supports $+9\%$ volume without extra $CapEx$), and *customer price elasticity* (whether a $+2\%$ price hike triggers volume attrition).
2. **Accurate Cost and Supply-Chain Planning:** Production inputs, assembly labor, and warehouse inventory scale with **physical units** ($+9\%$), not price-driven revenue inflation ($+11\%$).

## Revenue Decomposition and Indian Unit Scaling

In Indian corporate reporting, physical volume is typically quoted in **lakhs** ($10^5$ units), $\text{ASP}$ in **rupees ($\text{Rs.}$)**, and financial statements in **$\text{Rs. crore}$** ($10^7\text{ Rs.} = 100\text{ lakhs}$).

> [!abstract] Definition: Driver-Based Revenue and Indian Scaling Convention
> With unit volume in **lakhs** ($10^5\text{ units}$) and $\text{ASP}$ in **rupees ($\text{Rs.}$)** per unit, revenue in **$\text{Rs. crore}$** ($10^7\text{ Rs.}$) is:
> $$
> \text{Revenue (Rs. crore)} = \frac{\text{Unit Volume (lakhs)} \times \text{Average Selling Price (Rs.)}}{100}
> $$
> Dimensionally, $\frac{10^5 \times 1}{10^7} = \frac{1}{100}$, converting $\text{Rs. lakhs}$ directly into $\text{Rs. crore}$.

For NovaTech's FY2025 baseline ($40\text{ lakh}$ units at $\text{ASP} = \text{Rs. } 20{,}000$), $\text{Revenue}_{2025} = \frac{40 \times 20{,}000}{100} = \text{Rs. } 8{,}000\text{ crore}$.

> [!theorem] Multiplicative Revenue Growth Identity and Additive Approximation
> When unit volume grows at $g_{\text{vol}}$ and average selling price grows at $g_{\text{price}}$, exact annual revenue growth $g_{\text{rev}}$ satisfies:
> $$
> \begin{aligned}
> 1 + g_{\text{rev}} &= (1 + g_{\text{vol}})(1 + g_{\text{price}}) \\
> g_{\text{rev}} &= g_{\text{vol}} + g_{\text{price}} + g_{\text{vol}} g_{\text{price}} \approx g_{\text{vol}} + g_{\text{price}}
> \end{aligned}
> $$
> where $g_{\text{vol}} g_{\text{price}}$ captures the price increase earned on incremental units.

> [!example] Example: Driver-Based Revenue and Material Cost Forecast for Maruti Suzuki
> In the base year, Maruti Suzuki sells $20\text{ lakh}$ cars at $\text{ASP} = \text{Rs. } 7\text{ lakh}$ ($\text{Rs. } 7{,}00{,}000$) per car. Projected next-year drivers are $+5\%$ unit volume growth, $+3\%$ $\text{ASP}$ growth, and material costs anchored historically at $70\%$ of revenue.
>
> Compute base-year revenue, forecasted volume, forecasted $\text{ASP}$, forecasted revenue ($\text{Rs. crore}$), exact vs. approximate revenue growth, and forecasted material costs.

**Solution:**
1. **Base-Year Revenue:** $\text{Revenue}_0 = \frac{20 \times 7{,}00{,}000}{100} = \text{Rs. } 1{,}40{,}000\text{ crore}$.
2. **Forecasted Volume:** $\text{Volume}_1 = 20 \times 1.05 = 21\text{ lakh cars}$.
3. **Forecasted $\text{ASP}$:** $\text{ASP}_1 = 7{,}00{,}000 \times 1.03 = \text{Rs. } 7{,}21{,}000$ ($\text{Rs. } 7.21\text{ lakh}$).
4. **Forecasted Revenue & Growth Check:**
   $$
   \text{Revenue}_1 = \frac{21 \times 7{,}21{,}000}{100} = \text{Rs. } 1{,}51{,}410\text{ crore}, \qquad g_{\text{rev}} = \frac{1{,}51{,}410 - 1{,}40{,}000}{1{,}40{,}000} = 8.15\% \approx 8.2\%
   $$
   This matches $5\% + 3\% + (0.05 \times 0.03) = 8.15\%$, closely tracked by the $8\%$ additive check.
5. **Forecasted Material Costs:** $\text{Material Costs}_1 = 0.70 \times 1{,}51{,}410 = \text{Rs. } 1{,}05{,}987\text{ crore}$ (up $8.15\%$ from $\text{Rs. } 98{,}000\text{ crore}$, keeping the revenue ratio constant). $\blacksquare$

## Cost Behaviour, Fixed Cost Compounding, and Operating Leverage

Operating expenses divide by volume sensitivity into two buckets (**semi-variable** or mixed costs—e.g., utility base charges plus usage fees, or base salary plus sales commission—are decomposed into their fixed and variable components):

- **Variable Costs:** Scale linearly with sales volume, comprising **Cost of Goods Sold ($\text{COGS}$)** (direct materials and assembly labor) and **Variable Operating Expenses ($\text{Variable OPEX}$)** (commissions, freight, packaging), projected via **historical ratio anchors** (% of revenue).
- **Fixed Costs ($\text{Fixed OPEX}$):** Capacity overhead (office rent, salaried staff, core software licenses) insensitive to short-term unit swings, but compounding annually due to wage inflation and lease escalations at rate $g_{\text{fixed}}$:
  $$
  \text{Fixed Cost}_t = \text{Fixed Cost}_{t-1} \times (1 + g_{\text{fixed}})
  $$

Deducting all operating cost blocks yields **$\text{EBITDA}$** (**Earnings Before Interest, Taxes, Depreciation, and Amortization**) and **EBITDA margin** ($\text{EBITDA}_t / \text{Revenue}_t$):

$$
\text{EBITDA}_t = \text{Revenue}_t - \text{COGS}_t - \text{Variable OPEX}_t - \text{Fixed OPEX}_t
$$

Because variable costs scale proportionally while fixed costs stay sticky within a period, a business with $\text{Revenue} = 100$, $\text{Variable Costs} = 60$, and $\text{Fixed Costs} = 30$ ($\text{EBITDA} = 10$, $10\%$ margin) sees a $+10\%$ revenue jump ($\to 110$) raise $\text{EBITDA}$ by $+40\%$ ($\to 14$, $12.7\%$ margin), while a $-10\%$ drop ($\to 90$) cuts $\text{EBITDA}$ by $-40\%$ ($\to 6$, $6.7\%$ margin). This amplification is **operating leverage**.

> [!note] Operating Leverage vs. Financial Leverage
> - **Operating Leverage:** Magnification of $\text{EBITDA}$/$\text{EBIT}$ relative to revenue swings caused by **fixed operating costs** above the operating line (present even with zero debt).
> - **Financial Leverage:** Magnification of Net Profit and $\text{ROE}$ relative to $\text{EBIT}$ swings caused by **fixed interest obligations** below the operating line.

> [!theorem] Operating Leverage Mechanism and Maturity Reversal
> Let $g_{\text{rev}}$ be annual revenue growth and $g_{\text{fixed}}$ be annual fixed operating cost growth, with variable costs fixed as a constant share of revenue:
> - **Positive Operating Leverage ($g_{\text{rev}} > g_{\text{fixed}}$):** Fixed costs dilute over a faster-growing revenue base; $\text{EBITDA}$ grows faster than revenue and **EBITDA margin expands**.
> - **Operating Leverage Reversal ($g_{\text{rev}} < g_{\text{fixed}}$):** As unit growth matures below fixed-cost inflation, fixed overhead consumes an increasing share of sales; $\text{EBITDA}$ grows slower than revenue and **EBITDA margin compresses**.

In the example below, **contribution margin** denotes the fraction of revenue remaining after variable costs ($100\% - 70\% = 30\%$), and **basis points ($\text{bps}$)** measure hundredths of a percent ($100\text{ bps} = 1\text{ percentage point}$).

> [!example] Example: NovaTech FY2026–FY2030 Operating Forecast and Operating Leverage
> Baseline anchors from NovaTech's FY2023–FY2025 history:
> - **FY2025 Actuals:** Volume $= 40\text{ lakh}$, $\text{ASP} = \text{Rs. } 20{,}000$, Revenue $= \text{Rs. } 8{,}000\text{ crore}$, Fixed OPEX $= \text{Rs. } 800\text{ crore}$, EBITDA $= \text{Rs. } 1{,}600\text{ crore}$ ($20.0\%$ margin).
> - **Historical Cost Anchors:** $\text{COGS} = 65\%$ of revenue; $\text{Variable OPEX} = 5\%$ of revenue.
> - **Forecast Drivers (FY2026–FY2030):** Unit growth fades ($9\%, 8\%, 7\%, 5\%, 3\%$); $\text{ASP}$ growth $= 2\%$ annually; Fixed OPEX growth $= 8\%$ annually.
>
> 1. Compute NovaTech's FY2026 forecast through EBITDA and EBITDA margin.
> 2. Explain why EBITDA margin expands through FY2028 and compresses back to $20.2\%$ by FY2030.

**Solution:**
1. **FY2026 Step-by-Step Forecast:**
   - **Volume:** $40\text{ lakh} \times 1.09 = 43.6\text{ lakh units}$.
   - **$\text{ASP}$:** $\text{Rs. } 20{,}000 \times 1.02 = \text{Rs. } 20{,}400$.
   - **Revenue:** $\frac{43.6 \times 20{,}400}{100} = \text{Rs. } 8{,}894.4\text{ crore} \approx \text{Rs. } 8{,}894\text{ crore}$ ($g_{\text{rev}} = 1.09 \times 1.02 - 1 = 11.18\% \approx 11.2\%$).
   - **$\text{COGS}$ ($65\%$):** $0.65 \times 8{,}894.4 = \text{Rs. } 5{,}781.36\text{ crore} \approx \text{Rs. } 5{,}781\text{ crore}$.
   - **$\text{Variable OPEX}$ ($5\%$):** $0.05 \times 8{,}894.4 = \text{Rs. } 444.72\text{ crore} \approx \text{Rs. } 445\text{ crore}$.
   - **$\text{Fixed OPEX}$ ($+8\%$):** $800 \times 1.08 = \text{Rs. } 864\text{ crore}$.
   - **$\text{EBITDA}$:** $8{,}894.4 - 5{,}781.36 - 444.72 - 864 = \text{Rs. } 1{,}804.32\text{ crore} \approx \text{Rs. } 1{,}804\text{ crore}$.
   - **EBITDA Margin:** $\frac{1{,}804.32}{8{,}894.4} = 20.29\% \approx 20.3\%$ ($+30\text{ bps}$ over FY2025).

2. **Five-Year Margin Trajectory (FY2025–FY2030):**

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

   From FY2026 to FY2028, $g_{\text{rev}} \in \{11.2\%, 10.2\%, 9.1\%\} > g_{\text{fixed}} = 8.0\%$, so positive operating leverage expands EBITDA margin to $20.6\%$. In FY2029–FY2030, $g_{\text{rev}}$ slows to $7.1\%$ and $5.1\%$ ($< 8.0\%$), reversing operating leverage and compressing margin back to $20.2\%$. $\blacksquare$

## Forecasting Pitfalls and Systematic Workflow

> [!warning] Four Major Operational Forecasting Pitfalls
> 1. **Perpetual High Volume Growth:** Extrapolating early growth indefinitely past **addressable market** saturation (the total feasible customer demand pool).
> 2. **Ignoring Price Elasticity:** Projecting aggressive price hikes alongside high volume gains without accounting for demand sensitivity.
> 3. **Static Fixed Costs:** Holding fixed overhead flat indefinitely while ignoring wage inflation, lease escalations, and headcount scaling.
> 4. **Blind Historical Anchoring:** Applying past cost ratios mechanically after product mix or business model shifts.

A disciplined **six-step operational forecasting workflow** avoids these errors: (1) establish historical ratio anchors, (2) project physical unit volumes against addressable market maturity, (3) set selling prices based on competitive elasticity, (4) scale variable costs with sales/volume, (5) compound fixed costs at expected inflation, and (6) stress-test key assumptions.

Having projected $\text{EBITDA}$ on Sheet 2, an Income Statement alone cannot reveal how much cash is absorbed by $CapEx$ and working capital or whether internal cash supports planned dividends. Section 10.3 wires Sheet 2 into supporting schedules (Sheet 3) and closes the loop across all three financial statements (Sheet 4).

---

# 10.3 Dynamically Linking the Three Financial Statements

On the FY2026 Income Statement, NovaTech earns **Net Profit** (**Net Income / Profit After Tax, $\text{PAT}$**—bottom-line earnings after operating costs, depreciation, interest, and taxes) of $\text{Rs. } 954\text{ crore}$. Evaluating whether NovaTech can simultaneously pay a $55\%$ **dividend payout ratio** ($\text{Rs. } 525\text{ crore}$ in cash **dividends**) and finance capacity expansion requires linking accrual profits to cash flows and Balance Sheet stocks.

## Why Accounting Profit Alone Cannot Guide Liquidity Decisions

- **Accrual Accounting (Income Statement):** Records revenue when earned (e.g., $\text{Rs. } 100\text{ crore}$ credit sales delivered on March 25 under 60-day terms) and deducts non-cash **depreciation** (allocating historical physical asset cost over useful life) without immediate cash movement. *(Distinguish **depreciation** of tangible fixed assets from **intangible amortization** of finite-lived intangibles like patents and **loan amortization**—scheduled cash principal repayment.)*
- **Cash Accounting (Cash Flow Statement):** Tracks physical cash inflows and outflows. Upfront $CapEx$ and inventory build-up consume cash immediately even though they do not hit Net Profit in full on day one.

Consequently, a profitable firm can still face a **liquidity** shortfall—meaning insufficient cash on hand to meet near-term obligations *(distinct from **market-trading liquidity**, the ease of trading a stock without price impact)*.

## The Five Core Cross-Statement Linkages

The **Cash Flow Statement (CFS)** partitions cash movements into **Cash Flow from Operations ($\text{CFO}$)** (core operations), **Cash Flow from Investing ($\text{CFI}$)** (long-lived assets, principally $-\text{CapEx}$), and **Cash Flow from Financing ($\text{CFF}$)** ($\text{Net Borrowing} - \text{Dividends}$). Five linkages tie the Income Statement (IS), Balance Sheet (BS), and CFS into a closed system:

1. **Link 1 (IS $\to$ CFS — Operating Cash Starting Point):** Net Profit and non-cash Depreciation flow from IS to the top of $\text{CFO}$ (adding back Depreciation since it reduced Net Profit without current-period cash outflow).
2. **Link 2 (IS & CFS $\to$ BS — Equity Roll-Forward):** Retained Earnings update Shareholders' Equity via:
   $$
   \text{Closing Equity}_t = \text{Opening Equity}_t + \text{Net Profit}_t - \text{Dividends}_t, \qquad \text{Opening Equity}_t = \text{Closing Equity}_{t-1}
   $$
3. **Link 3 (Working Capital Schedule $\to$ BS & CFS):** Increases in Inventory and Accounts Receivable minus increases in **Accounts Payable** (short-term unpaid supplier bills) yield $\Delta \text{NWC}$, updating current Balance Sheet lines and entering $\text{CFO}$ as $-\Delta \text{NWC}$ (e.g., a $\text{Rs. } 100\text{ crore}$ rise in unpaid receivables deducts $\text{Rs. } 100\text{ crore}$ in $\text{CFO}$).
4. **Link 4 (Fixed Asset Schedule $\to$ BS & CFS):** $CapEx$ updates Net PP&E (Gross PP&E less Accumulated Depreciation) on the BS and enters $\text{CFI}$ as $-\text{CapEx}$.
5. **Link 5 (CFS $\to$ BS — Cash as Dynamic Balancing Item):** Closing Cash is computed on the CFS via a cash corkscrew and linked directly to Balance Sheet Cash:
   $$
   \text{Closing Cash}_t = \text{Opening Cash}_t + \text{CFO}_t + \text{CFI}_t + \text{CFF}_t, \qquad \text{Opening Cash}_t = \text{Closing Cash}_{t-1}
   $$
   Under double-entry accounting, all five links guarantee $\text{Assets} = \text{Liabilities} + \text{Equity}$ automatically.

## Supporting Operational Schedules and Circularity Prevention

### Turnover-Driven Fixed Asset and CapEx Schedule

Rather than fixing $CapEx$ as an arbitrary percentage of sales, capacity investment is anchored to **Fixed Asset Turnover ($\text{FAT} = \text{Revenue} / \text{Net Fixed Assets}$)**. Combining $\text{FAT}$ with the PP&E corkscrew ($\text{Closing FA}_t = \text{Opening FA}_t + \text{CapEx}_t - \text{Depreciation}_t$) yields:

> [!theorem] Turnover-Driven Fixed Asset and CapEx Equations
> Given $\text{FAT}$ and depreciation rate $d$ applied to $\text{Opening Fixed Assets}_t = \text{Closing Fixed Assets}_{t-1}$:
> $$
> \begin{aligned}
> \text{Closing Fixed Assets}_t &= \frac{\text{Revenue}_t}{\text{FAT}} \\
> \text{Depreciation}_t &= \text{Opening Fixed Assets}_t \times d \\
> \text{CapEx}_t &= \underbrace{(\text{Closing Fixed Assets}_t - \text{Opening Fixed Assets}_t)}_{\text{Growth CapEx (New Capacity)}} + \underbrace{\text{Depreciation}_t}_{\text{Maintenance CapEx (Replacement)}}
> \end{aligned}
> $$

### Operational-Days Working Capital Schedule

Operating working capital accounts scale via historical **operating days** over a $365$-day year:
- **Days Inventory Outstanding ($\text{DIO}$):** Average warehouse holding days, scaled against $\text{COGS}_t$ (inventory cost basis).
- **Days Sales Outstanding ($\text{DSO}$):** Average customer collection days, scaled against $\text{Revenue}_t$ (invoice price basis).
- **Days Payable Outstanding ($\text{DPO}$):** Average supplier payment days, scaled against $\text{COGS}_t$ (interest-free vendor financing).
- **Other Current Assets ($\text{Other CA}_t$) and Liabilities ($\text{Other CL}_t$):** Minor operating accounts (prepaids, tax advances, accrued salaries) scaled as percentages of revenue.

$$
\begin{aligned}
\text{Inventory}_t &= \frac{\text{COGS}_t \times \text{DIO}}{365}, \qquad
\text{Receivables}_t = \frac{\text{Revenue}_t \times \text{DSO}}{365}, \qquad
\text{Payables}_t = \frac{\text{COGS}_t \times \text{DPO}}{365} \\
\text{NWC}_t &= (\text{Inventory}_t + \text{Receivables}_t + \text{Other CA}_t) - (\text{Payables}_t + \text{Other CL}_t) \\
\Delta \text{NWC}_t &= \text{NWC}_t - \text{NWC}_{t-1}
\end{aligned}
$$

When $\Delta \text{NWC}_t > 0$, expansion absorbs cash ($-\Delta \text{NWC}_t$ in $\text{CFO}$); when $\Delta \text{NWC}_t < 0$, working capital contraction releases cash.

### Opening-Debt Interest Convention (Preventing Circular References)

Computing interest on *closing* or *average* debt/cash introduces a fixed-point dependency cycle ($x = f(x)$):

$$
\text{Closing Debt / Cash} \longrightarrow \text{Interest} \longrightarrow \text{Net Profit} \longrightarrow \text{CFO} \longrightarrow \text{Closing Cash / Net Borrowing} \longrightarrow \text{Closing Debt / Cash}
$$

In spreadsheets, this **circularity** triggers circular reference warnings and traps transient `#DIV/0!` or `#REF!` errors inside iterative loops. Institutional models sever the cycle by computing interest strictly on **opening debt** (and opening cash if interest income is modeled):

$$
\text{Interest Expense}_t = \text{Opening Debt}_t \times r_d
$$

Below $\text{EBITDA}$, **$\text{EBIT}$** (**Earnings Before Interest and Taxes**) equals $\text{EBITDA} - \text{Depreciation}$, and **$\text{PBT}$** (**Profit Before Tax**) equals $\text{EBIT} - \text{Interest}$.

> [!example] Example: Constructing NovaTech's Linked FY2026 Financial Statements and Multi-Year Cash Runway
> Continuing NovaTech's FY2026 forecast ($\text{Revenue} = \text{Rs. } 8{,}894.4\text{ crore}$, $\text{COGS} = \text{Rs. } 5{,}781.36\text{ crore}$, $\text{EBITDA} = \text{Rs. } 1{,}804.32\text{ crore}$), use FY2025 closing balances ($\text{Rs. crore}$): Fixed Assets $= 4{,}000$; Inventory $= 900$; Receivables $= 800$; Other CA $= 300$; Cash $= 400$ ($\text{Total Assets} = 6{,}400$); Payables $= 700$; Other CL $= 400$; Total Borrowings $= 2{,}000$ (flat); Other Non-Current Liabilities $= 100$ (flat); Shareholders' Equity $= 3{,}200$ ($\text{Total L\&E} = 6{,}400$); baseline $\text{NWC}_{2025} = 900$.
>
> FY2026 drivers: $\text{FAT} = 2.0\times$; Depreciation $= 8.3\%$ of opening FA; $\text{DIO} = 63\text{ days}$; $\text{DSO} = 37\text{ days}$; $\text{DPO} = 49\text{ days}$; Other CA $= 3.75\%$ of revenue; Other CL $= 5.0\%$ of revenue; Interest rate $= 10\%$ on opening debt; Tax rate $= 25\%$; Dividend payout $= 55\%$ of Net Profit.
>
> 1. Derive FY2026 Fixed Assets, Depreciation, and linked $CapEx$ (comparing against a naive $5.5\%$ of revenue budget).
> 2. Derive FY2026 Net Working Capital and $\Delta \text{NWC}$.
> 3. Complete the FY2026 Income Statement, Cash Flow Statement, and Balance Sheet check.
> 4. Evaluate closing cash if dividend payout rises to $65\%$, or if $11\%$ revenue growth persists indefinitely at $55\%$ payout.

**Solution:**
1. **Fixed Asset Schedule and Linked $CapEx$:**
   $$
   \begin{aligned}
   \text{Closing Fixed Assets}_{2026} &= \frac{8{,}894.4}{2.0} = \text{Rs. } 4{,}447.2\text{ crore} \approx \text{Rs. } 4{,}447\text{ crore} \\
   \text{Depreciation}_{2026} &= 4{,}000 \times 0.083 = \text{Rs. } 332.0\text{ crore} \\
   \text{CapEx}_{2026} &= (4{,}447.2 - 4{,}000) + 332.0 = 447.2 + 332.0 = \text{Rs. } 779.2\text{ crore} \approx \text{Rs. } 779\text{ crore}
   \end{aligned}
   $$
   Linked $CapEx$ ($\text{Rs. } 779\text{ crore}$) is $\sim 60\%$ higher than a naive $5.5\%$ cap ($\text{Rs. } 488\text{ crore}$), which would restrict closing FA to $4{,}000 + 488 - 332 = \text{Rs. } 4{,}156\text{ crore}$ and cap revenue capacity at $4{,}156 \times 2.0 = \text{Rs. } 8{,}312\text{ crore}$.

2. **Working Capital Schedule:**
   $$
   \begin{aligned}
   \text{Inventory}_{2026} &= \frac{5{,}781.36 \times 63}{365} = \text{Rs. } 997.88\text{ cr}, \qquad \text{Receivables}_{2026} = \frac{8{,}894.4 \times 37}{365} = \text{Rs. } 901.62\text{ cr} \\
   \text{Other CA}_{2026} &= 8{,}894.4 \times 0.0375 = \text{Rs. } 333.54\text{ cr}, \qquad \text{Payables}_{2026} = \frac{5{,}781.36 \times 49}{365} = \text{Rs. } 776.13\text{ cr} \\
   \text{Other CL}_{2026} &= 8{,}894.4 \times 0.05 = \text{Rs. } 444.72\text{ cr} \\
   \text{NWC}_{2026} &= (997.88 + 901.62 + 333.54) - (776.13 + 444.72) = \text{Rs. } 1{,}012.19\text{ cr} \\
   \Delta \text{NWC}_{2026} &= 1{,}012.19 - 900.00 = +\text{Rs. } 112.19\text{ cr} \approx +\text{Rs. } 112\text{ cr}
   \end{aligned}
   $$

3. **Linked Statements (FY2026):**
   - *Income Statement:* $\text{EBIT} = 1{,}804.32 - 332.00 = 1{,}472.32$; $\text{Interest} = 2{,}000 \times 0.10 = 200.00$; $\text{PBT} = 1{,}472.32 - 200.00 = 1{,}272.32$; $\text{Tax } (25\%) = 318.08$; $\text{Net Profit} = 954.24\text{ cr} \approx \text{Rs. } 954\text{ cr}$.
   - *Cash Flow Statement:*
     $$
     \begin{aligned}
     \text{CFO} &= 954.24 + 332.00 - 112.19 = \text{Rs. } 1{,}174.05\text{ cr} \\
     \text{CFI} &= -\text{Rs. } 779.20\text{ cr} \\
     \text{Dividends } (55\%) &= 0.55 \times 954.24 = \text{Rs. } 524.83\text{ cr}, \qquad \text{CFF} = -\text{Rs. } 524.83\text{ cr} \\
     \text{Net Cash Change} &= 1{,}174.05 - 779.20 - 524.83 = -\text{Rs. } 129.99\text{ cr} \approx -\text{Rs. } 130\text{ cr} \\
     \text{Closing Cash}_{2026} &= 400.00 - 129.99 = \text{Rs. } 270.01\text{ cr} \approx \text{Rs. } 270\text{ cr}
     \end{aligned}
     $$
   - *Equity & Balance Check:* $\text{Closing Equity}_{2026} = 3{,}200 + 954.24 - 524.83 = \text{Rs. } 3{,}629.41\text{ cr}$. $\text{Total Assets} = 4{,}447.20 + 997.88 + 901.62 + 333.54 + 270.01 = \text{Rs. } 6{,}950.26\text{ cr}$; $\text{Total L\&E} = 776.13 + 444.72 + 2{,}000.00 + 100.00 + 3{,}629.41 = \text{Rs. } 6{,}950.26\text{ cr}$; Balance Check $= 0.00$.

4. **Liquidity & Multi-Year Runway:**
   Despite $\text{PAT} = \text{Rs. } 954\text{ cr}$, cash falls by $\text{Rs. } 130\text{ cr}$ because $CapEx + \text{Dividends} > \text{CFO}$. Raising payout to $65\%$ ($\text{Rs. } 620\text{ cr}$ dividend, $+\text{Rs. } 95\text{ cr}$ outflow) drops FY2026 closing cash to $\text{Rs. } 175\text{ cr}$. Sustaining $11\%$ revenue growth at $55\%$ payout erodes cash to $\text{Rs. } 140\text{ cr}$ in FY2027 and turns cash negative in FY2028, requiring external debt financing (lifting borrowings to $\text{Rs. } 2{,}050\text{ cr}$). $\blacksquare$

## Classic Linking Errors to Avoid

> [!warning] Four Classic Three-Statement Linking Pitfalls
> 1. **Omitting or Subtracting Depreciation in $\text{CFO}$:** Double-counts past $CapEx$ cash outflows.
> 2. **Deducting Dividends on the Income Statement:** Dividends distribute Net Profit to owners and must not appear as P&L expenses.
> 3. **Computing Interest on Closing Debt:** Injects a circular reference loop; always compute interest on opening debt.
> 4. **Manual "Plug" Hard-Coding:** Forcing Balance Check to zero via an arbitrary plug hides structural bugs; Cash must derive dynamically from CFS.

> [!note] Dishonest Balance-Sheet "Plug" vs. Legitimate Revolver / Cash Sweep
> - **Dishonest Balancing Plug (Forbidden):** Writing `Cash = Total L&E - All Other Assets` conceals sign errors and omitted lines.
> - **Legitimate Revolver / Cash Sweep:** Automated treasury debt logic that draws on a **revolving credit facility (revolver)** when cash falls below a minimum buffer (or sweeps excess cash to repay debt), routed transparently through the Debt Schedule and $\text{CFF}$.

Zero balance-sheet error confirms mechanical consistency, but does not verify liquidity solvency or economic plausibility; Section 10.4 introduces a three-tier integrity firewall before extracting $FCFF$ for valuation.

---

# 10.4 Model Integrity Auditing, FCFF Extraction, and Valuation

Mechanical balance alone cannot detect **sign-flip bugs**, unsustainable cash burn, or unearned $ROIC$ drift. Every integrated model must clear a three-tier audit before feeding a DCF valuation.

## The Three-Tier Integrity Audit Framework

> [!theorem] The Three-Tier Model Integrity Hierarchy
> A forecast model is valid for valuation **if and only if** all three tiers pass across every period $t$:
> 1. **Tier 1 — Balance Sheet Check (Mechanical Integrity):**
>    $$
>    \text{Balance Check}_t = \text{Total Assets}_t - (\text{Total Liabilities}_t + \text{Shareholders' Equity}_t) = 0
>    $$
>    Any non-zero value diagnoses a broken link, sign flip, or unmapped line item.
> 2. **Tier 2 — Cash Tie-Out & Liquidity Check (Cross-Statement Reconciliation):**
>    $$
>    \text{Cash Tie-Out}_t = \text{Closing Cash}_{\text{CFS},t} - \text{Cash}_{\text{BS},t} = 0
>    $$
>    Verifies cash reconciliation and inspects cash *levels* across all periods to rule out **liquidity insolvency** (negative cash balances despite positive Net Profit).
> 3. **Tier 3 — Ratio Sanity Check (Economic Plausibility):**
>    Benchmarks projected $ROIC$, $\text{EBIT}$ margin, and $\text{FAT}$ against historical performance and peer economics to reject unexplained ratio drift.

> [!example] Example: Auditing NovaTech's Five-Year Linked Model (Mechanical, Cash Stress Test, and Ratio Checks)
> Using NovaTech's five-year linked model (FY2026–FY2030, fading unit growth $9\% \to 8\% \to 7\% \to 5\% \to 3\%$, $2\%$ price growth, $8\%$ fixed cost growth, $\text{FAT} = 2.0\times$, $d = 8.3\%$, constant debt $= \text{Rs. } 2{,}000\text{ crore}$):
> - **Historical Benchmarks (FY2023–FY2025):** $ROIC \in [20.0\%, 21.0\%]$, $\text{EBIT}$ margin $\approx 16.0\%$, $\text{FAT} \in [1.87\times, 2.0\times]$.
> - **Week 8 Simplified Model:** $ROIC$ rose $20.0\% \to 24.9\%$ ($+4.9\text{ pp}$), $\text{FAT}$ rose annually, FY2026 $CapEx = \text{Rs. } 488\text{ crore}$.
> - **Dividend Stress Test:** Compare closing cash under NovaTech's historical $63\%$ payout versus a $55\%$ payout.
>
> Audit all three tiers and identify the strategic liquidity boundary.

**Solution:**
- **Tier 1 (Balance Sheet Check):** $\text{Total Assets} - \text{Total L\&E} = 0$ across FY2026–FY2030.
- **Tier 2 (Cash Tie-Out & Liquidity Stress Test):**

  | Metric (Rs. crore) | FY2025 (Act.) | FY2026 | FY2027 | FY2028 | FY2029 | FY2030 |
  | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
  | **Closing Cash ($55\%$ Payout)** | $400$ | $270$ | $200$ | $189$ | $298$ | $535$ |
  | **Closing Cash ($63\%$ Payout)** | $400$ | $194$ | $38$ | **$-70$** | **$-63$** | $70$ |
  | **Cash Tie-Out ($\text{CFS} - \text{BS}$)** | $0$ | $0$ | $0$ | $0$ | $0$ | $0$ |

  Both policies tie out to zero, yet the $63\%$ payout drives cash negative in FY2028 ($-\text{Rs. } 70\text{ cr}$) and FY2029 ($-\text{Rs. } 63\text{ cr}$). Moderating payout to $55\%$ preserves positive cash throughout (troughing at $\text{Rs. } 189\text{ cr}$ in FY2028 before recovering to $\text{Rs. } 535\text{ cr}$).

- **Tier 3 (Ratio Sanity Check):**

  | Ratio / Metric | Historical (FY23–FY25) | Week 8 Simplified Model | Week 10 Linked Model | Audit Verdict |
  | :--- | :---: | :---: | :---: | :--- |
  | **$ROIC$** | $20.0\%\text{–}21.0\%$ | Surges to $24.9\%$ ($+4.9\text{ pp}$) | $20.2\%\text{–}20.8\%$ | Stays inside proven range |
  | **EBIT Margin** | $16.0\%$ | Stretched | $16.2\%\text{–}16.8\%$ | Modest operating leverage only |
  | **Fixed Asset Turnover** | $1.87\times\text{–}2.0\times$ | Rises every year | Held steady at $2.0\times$ | Grounded in capacity |
  | **FY2026 $CapEx$** | — | $\text{Rs. } 488\text{ crore}$ | $\text{Rs. } 779\text{ crore}$ | Realistic reinvestment |

  Turnover-linked $CapEx$ eliminates Week 8's unearned $24.9\%$ $ROIC$, passing all three tiers. $\blacksquare$

## Extracting Free Cash Flow to the Firm (FCFF) and DCF Valuation

Because **$\text{WACC}$** already incorporates debt interest cost and the **interest tax shield** (tax savings from deductible interest), unlevered $FCFF$ is computed directly from $\text{EBIT}$ to avoid double-counting financing flows.

> [!abstract] Definition: Unlevered Free Cash Flow to the Firm (FCFF)
> $$
> \begin{aligned}
> \text{NOPAT}_t &= \text{EBIT}_t \times (1 - \tau) \\
> \text{FCFF}_t &= \text{NOPAT}_t + \text{Depreciation}_t - \text{CapEx}_t - \Delta \text{NWC}_t
> \end{aligned}
> $$
> where $\tau$ is the corporate tax rate.

Discounting explicit cash flows ($t = 1, \dots, N$) and the Gordon Growth **Terminal Value ($\text{TV}_N$)** ($g < \text{WACC}$) yields **Enterprise Value ($\text{EV}$)**, which bridges via $\text{Net Debt} = \text{Total Debt} - \text{Cash}$ to **Equity Value** and **Intrinsic Value per Share**:

$$
\begin{aligned}
\text{TV}_N &= \frac{\text{FCFF}_N (1 + g)}{\text{WACC} - g} \\
\text{EV} &= \sum_{t=1}^{N} \frac{\text{FCFF}_t}{(1 + \text{WACC})^t} + \frac{\text{TV}_N}{(1 + \text{WACC})^N} \\
\text{Equity Value} &= \text{EV} - \text{Net Debt} = \text{EV} - (\text{Total Debt} - \text{Cash}) \\
\text{Intrinsic Value per Share} &= \frac{\text{Equity Value}}{\text{Shares Outstanding}}
\end{aligned}
$$

> [!note] Enterprise Value ($\text{EV}$) vs. Equity Value
> **$\text{EV}$** values core operating assets across all capital providers (lenders + shareholders); **Equity Value** is the residual claim of common shareholders after subtracting Net Debt ($\text{Total Debt} - \text{Cash}$).

> [!example] Example: NovaTech FY2026–FY2030 FCFF Extraction, Revised DCF Valuation, and Three-Way Verdict
> From NovaTech's audited five-year linked model:
> - **FY2026 Inputs:** $\text{EBIT} = \text{Rs. } 1{,}472.32\text{ cr}$, $\tau = 25\%$, Depreciation $= \text{Rs. } 332\text{ cr}$, Linked $CapEx = \text{Rs. } 779.20\text{ cr}$, $\Delta \text{NWC} = +\text{Rs. } 112.19\text{ cr}$.
> - **FY2027–FY2030 Audited $FCFF$:** $\text{Rs. } 673\text{ cr}$, $\text{Rs. } 796\text{ cr}$, $\text{Rs. } 962\text{ cr}$, $\text{Rs. } 1{,}114\text{ cr}$.
> - **Valuation Parameters (identical to Week 8):** $\text{WACC} = 12.7\%$, $g = 5.0\%$, FY2025 Net Debt $= \text{Rs. } 1{,}600\text{ cr}$ ($\text{Debt } 2{,}000 - \text{Cash } 400$), Shares $= 50\text{ cr}$, Market Price $= \text{Rs. } 160$, Week 8 DCF $= \text{Rs. } 224$.
> - **Given PVs:** $\text{PV}(\text{Explicit 5-Year FCFF}) = \text{Rs. } 2{,}798\text{ cr}$; $\text{TV}_{2030} = \text{Rs. } 15{,}084\text{ cr}$; $\text{PV}(\text{TV}_{2030}) = \text{Rs. } 8{,}352\text{ cr}$.
>
> 1. Derive FY2026 $FCFF$ and explain the $-\text{Rs. } 288\text{ cr}$ gap relative to Week 8 ($\text{Rs. } 833\text{ cr}$).
> 2. Compute revised $\text{EV}$, Equity Value, and Intrinsic Value per Share.
> 3. Interpret the three-way verdict across market price, Week 8 DCF, and Week 10 linked DCF.

**Solution:**
1. **FY2026 $FCFF$ Derivation:**
   $$
   \begin{aligned}
   \text{NOPAT}_{2026} &= 1{,}472.32 \times (1 - 0.25) = \text{Rs. } 1{,}104.24\text{ cr} \\
   \text{Gross Operating Cash Flow} &= 1{,}104.24 + 332.00 = \text{Rs. } 1{,}436.24\text{ cr} \\
   \text{FCFF}_{2026} &= 1{,}436.24 - 779.20 - 112.19 = \text{Rs. } 544.85\text{ cr} \approx \text{Rs. } 545\text{ cr}
   \end{aligned}
   $$

   | Year | FY2026 | FY2027 | FY2028 | FY2029 | FY2030 |
   | :--- | :---: | :---: | :---: | :---: | :---: |
   | **$FCFF$ (Rs. crore)** | $545$ | $673$ | $796$ | $962$ | $1{,}114$ |

   The $-\text{Rs. } 288\text{ cr}$ reduction from Week 8's $\text{Rs. } 833\text{ cr}$ stems from turnover-linked $CapEx$ ($\text{Rs. } 779\text{ cr}$ vs. $\text{Rs. } 488\text{ cr}$, a $+\text{Rs. } 291\text{ cr}$ reinvestment requirement).

2. **DCF Valuation and Equity Bridge:**
   $$
   \begin{aligned}
   \text{EV} &= 2{,}798 + 8{,}352 = \text{Rs. } 11{,}150\text{ cr} \\
   \text{Equity Value} &= 11{,}150 - 1{,}600 = \text{Rs. } 9{,}550\text{ cr} \\
   \text{Intrinsic Value per Share} &= \frac{9{,}550}{50} = \text{Rs. } 191\text{ per share}
   \end{aligned}
   $$

3. **Three-Way Verdict:**

   | Valuation Benchmark | Price / Value per Share | Premium vs. Market | Interpretation |
   | :--- | :---: | :---: | :--- |
   | **Current Market Price** | $\text{Rs. } 160$ | — | Market's baseline consensus |
   | **Week 8 Simplified DCF** | $\text{Rs. } 224$ | $+40\%$ | Inflated by flat $CapEx$ and $24.9\%$ $ROIC$ |
   | **Week 10 Linked Driver DCF** | **$\text{Rs. } 191$** | **$+19\%$** | Grounded, reality-tested intrinsic value |

   Linking $CapEx$ halves the market gap, confirming that investors were discounting Week 8's impossible $ROIC$ spike while still leaving a $19\%$ discount to $\text{Rs. } 191$. $\blacksquare$

## Four Valuation Discipline Rules

1. **Audit Before Valuing:** Never feed un-audited cash flows into a DCF engine until all three integrity tiers pass.
2. **Isolate Operational Changes (*Ceteris Paribus*):** Hold $\text{WACC}$ and $g$ fixed when revising operational assumptions to isolate causal valuation impact.
3. **Rigour, Not Weakness:** A lower DCF estimate after enforcing physical reinvestment reflects improved model accuracy, not business deterioration.
4. **Dividend Policy Invariance of Enterprise Value:** Payout ratios alter cash balances and retained equity, never unlevered $FCFF$ or $\text{EV}$.

Section 10.5 synthesizes these valuation pillars and walks through building and debugging a linked model from a blank spreadsheet.

---

# 10.5 Live Practice Walkthrough: Scratch-Built Three-Statement Model and Valuation Synthesis

## Synthesis of Valuation Frameworks (Intrinsic vs. Relative)

1. **Intrinsic Valuation (Cash-Flow Based):**
   - **DCF:** Discounts $FCFF$ at $\text{WACC}$ (for $\text{EV}$) or $FCFE$ at $k_e$ (for Equity Value) across an explicit horizon plus Terminal Value.
   - **DDM:** Includes finite-horizon DDM (limited by forecasting exit price $P_n$), **preferred share perpetuity** ($P_0 = D / r_p$ for fixed prioritized dividends), and the **Gordon Growth Model** ($P_0 = \frac{D_0(1+g)}{k_e - g} = \frac{D_1}{k_e - g}$, $g < k_e$).
2. **Relative Valuation (Multiples):** Benchmarks against **Trading Comparables** ($P/\text{Revenue}$, $P/E$, $P/B$, $\text{EV}/\text{EBITDA}$—distinct from DuPont's balance-sheet equity multiplier $\text{Assets}/\text{Equity}$) and **Precedent Transactions** (historical private funding or M&A deal multiples).

> [!example] Example: Triangulating Enterprise Value Using EV/EBITDA Multiples
> A comparable peer has Equity Value $= \text{Rs. } 5{,}000\text{ crore}$, Total Debt $= \text{Rs. } 2{,}500\text{ crore}$ (ignoring cash), and $\text{EBITDA} = \text{Rs. } 250\text{ crore}$.
> 1. Compute the peer's $\text{EV}/\text{EBITDA}$ multiple.
> 2. Apply it to a target firm generating $\text{EBITDA} = \text{Rs. } 333.33\text{ crore}$ and explain multi-ratio triangulation.

**Solution:**
1. $\text{EV}_{\text{peer}} = 5{,}000 + 2{,}500 = \text{Rs. } 7{,}500\text{ crore} \implies \frac{\text{EV}}{\text{EBITDA}} = \frac{7{,}500}{250} = 30\times$.
2. $\text{EV}_{\text{target}} = 30 \times 333.33 \approx \text{Rs. } 10{,}000\text{ crore}$. Analysts compute averages across $P/\text{Revenue}$, $P/E$, $P/B$, and $\text{EV}/\text{EBITDA}$ to triangulate a valuation range. $\blacksquare$

## Building an Integrated Model and DCF Valuation from Scratch

Constructing CFS from IS (**SG&A** denotes **Selling, General, and Administrative Expenses**—non-manufacturing overhead) relies on two operational rules:

1. **The Two-Question Operating Cash Test (starting from $\text{PAT}$):** Ask *(a) Is it non-cash?* and *(b) Is it non-operating?*
   - **COGS, SG&A, Taxes:** Operating and cash $\implies$ no adjustment.
   - **Interest Expense:** Cash, but financing $\implies$ add back in $\text{CFO}$ (deduct in $\text{CFF}$).
   - **Depreciation & Amortization:** Non-cash (e.g., $\text{Rs. } 1\text{ lakh}$ phone depreciated at $\text{Rs. } 33{,}333/\text{yr}$ over $3$ years) $\implies$ add back in $\text{CFO}$.
2. **Working Capital Cash-Flow Sign Convention:** Cash inflows are positive ($+$), outflows negative ($-$):
   - Increase in current operating asset (AR, Inventory) $\implies$ outflow: $-(\text{Current}_t - \text{Current}_{t-1})$.
   - Increase in current operating liability (AP) $\implies$ inflow: $+(\text{Current}_t - \text{Current}_{t-1})$.

Discounting via CAPM ($k_e = R_f + \beta \times \text{ERP}$) uses the 10-year Government of India Bond (G-Sec) yield for $R_f$, market sensitivity $\beta$ relative to Nifty 50, and **Prof. Aswath Damodaran's (NYU Stern)** country risk database for $\text{ERP}$. In the case below, **Share Capital** is initial paid-in equity and **straight-line depreciation** deducts a fixed annual amount over asset life.

> [!example] Example: Scratch-Built Five-Year Three-Statement Model and DCF Valuation (Private Business Case)
> An early-stage private firm is founded in FY2024 with $\text{Rs. } 10{,}00{,}000$ equity (FY2024 Closing Cash $= \text{Rs. } 10{,}00{,}000$, Share Capital $= \text{Rs. } 10{,}00{,}000$, zero debt, $0\%$ dividend payout).
> - **Operating Assumptions (FY2025 Base, FY2026–FY2030 Forecast):** FY2025 Revenue $= \text{Rs. } 10{,}00{,}000$ ($+10\%$/yr); $\text{COGS} = 55\%$ of revenue; FY2025 $\text{SG\&A} = \text{Rs. } 2{,}50{,}000$ ($+8\%$/yr); FY2025 $CapEx = \text{Rs. } 7{,}50{,}000$ (Building $\text{Rs. } 4{,}50{,}000$ + Furniture $\text{Rs. } 3{,}00{,}000$; zero $CapEx$ thereafter); straight-line Depreciation $= \text{Rs. } 50{,}000$/yr ($\text{Rs. } 25{,}000$ each) starting FY2025; zero interest; tax rate $= 30\%$.
> - **Working Capital:** FY2025 Inventory $= \text{Rs. } 1{,}00{,}000$ (hold implied $\text{DIO}$ constant); $\text{DSO} = 30\text{ days}$; $\text{DPO} = 60\text{ days}$.
> - **DCF/CAPM Inputs:** $R_f = 7.19\%$ (10-yr G-Sec), $\beta = 1.25$, $\text{ERP} = 7.08\%$, $0\%$ debt weight, $100\%$ equity weight, $g = 5.0\%$. Given: FY2030 $FCFF \approx \text{Rs. } 2{,}51{,}000$; $\text{EV} = \text{Rs. } 11{,}90{,}703$; FY2025 Closing Cash $= \text{Rs. } 3{,}13{,}219$.
>
> 1. Compute FY2025 and FY2030 Income Statement lines through $\text{PAT}$ and verify operating leverage.
> 2. Compute FY2025 implied $\text{DIO}$ and FY2026 working capital cash impacts ($\Delta \text{AR}$, $\Delta \text{Inventory}$, $\Delta \text{AP}$).
> 3. Identify the two balance sheet debugging errors caught live and how fixing them restores zero balance check.
> 4. Compute $k_e$, $\text{WACC}$, and Equity Value (explaining why $\text{FCFF} = \text{CFO} - \text{CapEx}$ holds).

**Solution:**
1. **Income Statement (FY2025 vs. FY2030):**
   - **FY2025:** $\text{Revenue} = 10{,}00{,}000$; $\text{COGS} = 5{,}50{,}000$; $\text{Gross Profit} = 4{,}50{,}000$; $\text{SG\&A} = 2{,}50{,}000$; $\text{EBITDA} = 2{,}00{,}000$ ($20.0\%$ margin); $\text{EBIT} = 2{,}00{,}000 - 50{,}000 = 1{,}50{,}000$; $\text{PBT} = 1{,}50{,}000$; $\text{PAT} = 1{,}50{,}000 \times 0.70 = \text{Rs. } 1{,}05{,}000$.
   - **FY2030:** $\text{Revenue} = 10{,}00{,}000 \times 1.10^5 = \text{Rs. } 16{,}10{,}510$; $\text{Gross Profit } (45\%) = \text{Rs. } 7{,}24{,}730$; $\text{SG\&A} = 2{,}50{,}000 \times 1.08^5 = \text{Rs. } 3{,}67{,}332$; $\text{EBITDA} = \text{Rs. } 3{,}57{,}398$ ($22.2\%$ margin—positive operating leverage since $10\% > 8\%$); $\text{EBIT} = \text{Rs. } 3{,}07{,}398$; $\text{PAT} = 3{,}07{,}398 \times 0.70 = \text{Rs. } 2{,}15{,}178$. Cumulative retained earnings (FY2025–FY2030) reach $\text{Rs. } 9{,}36{,}630$.

2. **Working Capital Days and FY2026 Cash Impacts:**
   $$
   \text{DIO} = \frac{1{,}00{,}000}{5{,}50{,}000} \times 365 = 66.36 \approx 66\text{ days}
   $$
   For FY2026 ($\text{Revenue}_{2026} = \text{Rs. } 11{,}00{,}000$, $\text{COGS}_{2026} = \text{Rs. } 6{,}05{,}000$):
   - **Accounts Receivable ($\text{DSO} = 30$):** $\frac{30 \times 10{,}00{,}000}{365} = 82{,}192 \to \frac{30 \times 11{,}00{,}000}{365} = 90{,}411 \implies -\text{Rs. } 8{,}219$ cash outflow.
   - **Inventory (constant $\text{DIO}$):** $1{,}00{,}000 \to 1{,}10{,}000 \implies -\text{Rs. } 10{,}000$ cash outflow.
   - **Accounts Payable ($\text{DPO} = 60$):** $\frac{60 \times 5{,}50{,}000}{365} = 90{,}411 \to \frac{60 \times 6{,}05{,}000}{365} = 99{,}452 \implies +\text{Rs. } 9{,}041$ cash inflow.

3. **Live Model Debugging Insights:**
   - *Omitted Base-Year Working Capital Flows:* Excluding FY2025 WC changes from FY2025 $\text{CFO}$ mismatched Closing Cash against Balance Sheet WC lines.
   - *Undepreciated Fixed Assets on BS:* Adding back $\text{Rs. } 50{,}000$ depreciation in $\text{CFO}$ without reducing Net PP&E by $\text{Rs. } 50{,}000/\text{yr}$ caused an annual $\text{Rs. } 50{,}000$ imbalance; deducting depreciation from FY2025 onward drives the check to zero.

4. **CAPM, WACC, and Equity Bridge:**
   With zero debt, interest $= 0$, so $\text{PAT} = \text{NOPAT}$ and $\text{CFO} - \text{CapEx} = \text{NOPAT} + \text{D\&A} - \Delta \text{NWC} - \text{CapEx} = \text{FCFF}$:
   $$
   k_e = 7.19\% + 1.25 \times 7.08\% = 16.04\% = \text{WACC}
   $$
   $$
   \text{Equity Value} = \text{EV} + \text{Cash} - \text{Debt} = 11{,}90{,}703 + 3{,}13{,}219 - 0 = \text{Rs. } 15{,}03{,}922
   $$
   $\blacksquare$

## Financial Models vs. AI/Simulation Frameworks and Sensitivity Preview

- **Deterministic Accounting Core vs. Statistical/ML Predictors:** Three-statement models obey exact conservation laws ($\text{Assets} = \text{Liabilities} + \text{Equity}$, cash tie-out). Independent black-box ML predictions of financial statements violate accounting identities; ML belongs *upstream*, forecasting uncertain Sheet 1 inputs (demand, churn, elasticity) fed into the deterministic accounting core.
- **Uncertainty Frameworks (Preview of Week 11):** **Sensitivity Analysis** varies one or two inputs *ceteris paribus*; **Scenario Analysis** shifts correlated assumption bundles into coherent stories (Bull, Base, Bear); **Monte Carlo Simulation** samples joint input distributions across thousands of trials to map a valuation distribution.

Section 10.6 implements NovaTech's complete linked engine in Excel.

---

# 10.6 Experiential Learning Lab: NovaTech Five-Year Linked Model in Excel

The Week 10 Excel lab (`AFA1_Week10_Lab_Data.xlsx`) encodes NovaTech's FY2026–FY2030 linked model anchored on FY2025 actuals.

## Workbook Architecture, Colour Legend, and Sign Conventions

The workbook separates inputs and logic across three tabs:
1. **`ReadMe`:** Case brief, color legend, modeling conventions, and core conceptual takeaways.
2. **`NovaTech Data`:** Read-only FY2023–FY2025 historical statements, FY2025 closing Balance Sheet ($\text{Total Assets} = \text{Rs. } 6{,}400\text{ cr}$), and FY2026–FY2030 assumptions.
3. **`Model`:** Stacked **Part A** (Income Statement), **Part B** (Balance Sheet), **Part C** (Cash Flow Statement), and **Part D** ($FCFF$), plus the Cash Check and Payout Test.

**Visual Colour Legend:** **Grey** (FY2025 actuals), **Blue** (FY2026 worked formulas), **Yellow** (FY2027–FY2030 student formulas), **Orange (`B4`)** (interactive Dividend Payout Ratio switch, default $55\%$).

> [!note] Negative-Deduction Sign Convention and IEEE-754 Rounding
> All deductions (COGS, Variable OPEX, Fixed OPEX, Depreciation, Interest, Tax, $\Delta \text{NWC}$ outflows, $CapEx$, Dividends) are stored as **negative numbers** (displayed in parentheses), turning subtotals into clean additions (`=SUM(...)`):
> - Inventory and Payables negate negative COGS (`C11`): `=-C11*'NovaTech Data'!B35/365`.
> - $\text{CFO}$ adds back Depreciation (`C16`) via `=-C16`; linked $CapEx$ uses `=-(C26-B26-C16)`.
> - Equity roll-forward sums negative Dividends (`C48`) directly: `=B36+C21+C48`, where `C48` anchors to `$B$4` (`=-C21*$B$4`).
> - Balance Check uses `=ROUND(C31-C37, 6)` to prevent $10^{-12}$ binary floating-point residuals from triggering false alarms.

## Complete FY2026 Worked Formula Pattern and Core Lab Insights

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

> [!summary] Three Core Takeaways of the Week 10 Lab
> 1. **Reinvestment Follows Growth:** $CapEx$ (via $\text{FAT}$) and working capital (via operating days) scale automatically with revenue growth.
> 2. **Cash Balances the System:** Linking CFS Closing Cash to BS Cash confirms via the zero Balance Check that all cross-statement links are intact.
> 3. **Dividend Policy Moves Cash, Never $FCFF$:** Switching `B4` from $55\%$ to $63\%$ drives Closing Cash negative in **FY2028** (low of $-\text{Rs. } 70\text{ crore}$) while leaving FY2030 **$FCFF$ ($\text{Rs. } 1{,}114\text{ crore}$)** unchanged.

With an audited, dynamically linked three-statement engine producing $\text{Rs. } 191$ per share, **Week 11** moves beyond a single deterministic point estimate to quantify valuation uncertainty via Tornado sensitivity charts, two-way grids, coherent scenarios, Monte Carlo simulation, and intangible brand valuation.

---

# Skeleton Index

## 10.1 Architecture of an Integrated Financial Model

### The Silent Failure of Unlinked Spreadsheets
**Unlinked Models, Capital Terminology, and Unearned ROIC Drift**
- Explain why standalone, unlinked financial spreadsheets fail silently and analyze how they distort projected $ROIC$ and valuation reliability.
- Distinguish **Invested Capital**, **Capital Expenditure ($CapEx$)**, and **Working Capital**, and contrast an accounting operating return ($ROIC$) against a required market return ($\text{WACC}$).

**Worked Example: Exposing Silent ROIC Drift in NovaTech's 10-Year Projection**
- Consider an illustrative 10-year projection for NovaTech from FY2021 to FY2030 with FY2021 Revenue $= \$1{,}000\text{ million}$, $\text{NOPAT} = \$200\text{ million}$ (constant $20\%$ NOPAT margin), $CapEx = \$55\text{ million}$ ($5.5\%$ of revenue), and Invested Capital $= \$1{,}000\text{ million}$ (baseline $ROIC = 20.0\%$). Under forecast assumptions, revenue growth accelerates from $8\%$ up to $11\%$ terminal growth, operating margins stay constant, and $CapEx$ is held flat at $5.5\%$ of revenue. By FY2030, revenue reaches $\$2{,}158\text{ million}$, $\text{NOPAT}$ expands to $\$432\text{ million}$, and Invested Capital rises to $\$1{,}735\text{ million}$. (1) Calculate NovaTech's implied FY2030 $ROIC$ under the flat $5.5\%$ $CapEx$ assumption and explain why this signals a modeling failure. (2) Explain how an integrated model exposes and resolves this distortion when $CapEx$ is adjusted to $7.5\%$ of revenue.

### Core Structural Building Blocks (Inputs, Calculations, Outputs)
**Three-Block Architecture, Corkscrew Schedules, and Dynamic Loop**
- Define the three structural building blocks of an integrated financial model, state the governing rule of each block, and explain the Single Source of Truth (SSOT) principle.
- Define a **roll-forward (corkscrew) schedule**, state its general governing equation, and distinguish **book value**, **market value**, and **intrinsic value**.
- Trace how modifying a single assumption propagates through the automated dynamic loop of an integrated model.

### The Five Structural Layout Rules
**Structural Layout Standards**
- State and justify each of the five structural layout rules required for reliable financial models, including uniform sign conventions.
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
- Identify the three real-world commercial constraints testable when revenue growth is decomposed into volume and price drivers.

### Revenue Decomposition and Indian Unit Scaling
**Revenue Scaling and Growth Identity**
- State the driver-based revenue formula converting unit volume in lakhs and average selling price in rupees into $\text{Rs. crore}$, and derive the conversion factor dimensionally.
- Derive the exact multiplicative revenue growth identity in terms of volume growth $g_{\text{vol}}$ and price growth $g_{\text{price}}$, and compare it with the additive approximation.

**Worked Example: Driver-Based Revenue and Material Cost Forecast for Maruti Suzuki**
- In the current base year, Maruti Suzuki sells $20\text{ lakh}$ cars at an average selling price of $\text{Rs. } 7\text{ lakh}$ ($\text{Rs. } 7{,}00{,}000$) per car. For the upcoming forecast year, management projects $+5\%$ unit volume growth, $+3\%$ average selling price growth, and material costs anchored historically at $70\%$ of revenue. Compute base-year revenue, forecasted unit volume, forecasted average selling price, forecasted revenue (in $\text{Rs. crore}$), exact vs. approximate revenue growth, and forecasted material costs.

### Cost Behaviour, Fixed Cost Compounding, and Operating Leverage
**Variable vs. Fixed Costs and Operating Leverage**
- Distinguish variable operating costs ($\text{COGS}$ and $\text{Variable OPEX}$), fixed operating costs, and semi-variable costs in terms of short-term volume sensitivity and long-term forecasting mechanics.
- State the formulas for compounding fixed operating costs over time and calculating $\text{EBITDA}$, explaining what each letter of $\text{EBITDA}$ excludes.
- Define **operating leverage**, distinguish it from **financial leverage**, and analyze the conditions under which $\text{EBITDA}$ margin expands versus compresses as a market matures.

**Worked Example: NovaTech FY2026–FY2030 Operating Forecast and Operating Leverage**
- From NovaTech's FY2023–FY2025 historical performance, FY2025 actuals are: Units sold $= 40\text{ lakh}$, Average Selling Price $= \text{Rs. } 20{,}000$, Revenue $= \text{Rs. } 8{,}000\text{ crore}$, Fixed operating costs $= \text{Rs. } 800\text{ crore}$, EBITDA $= \text{Rs. } 1{,}600\text{ crore}$ ($20.0\%$ EBITDA margin). Historical cost anchors are $\text{COGS} = 65\%$ of revenue and Variable operating costs $= 5\%$ of revenue. Forecast drivers (FY2026–FY2030) are: unit volume growth of $9\%$ (FY2026), $8\%$ (FY2027), $7\%$ (FY2028), $5\%$ (FY2029), and $3\%$ (FY2030); steady price growth of $2\%$ annually; and fixed operating cost growth of $8\%$ annually. (1) Compute NovaTech's complete FY2026 income lines through EBITDA and EBITDA margin step by step. (2) Explain why EBITDA margin expands in FY2026–FY2028 and why it eases back to $20.2\%$ by FY2030.

### Forecasting Pitfalls and Systematic Workflow
**Pitfalls and Six-Step Framework**
- Identify the four major operational forecasting pitfalls analysts must avoid.
- Outline the six-step systematic operational forecasting workflow.

## 10.3 Dynamically Linking the Three Financial Statements

### Why Accounting Profit Alone Cannot Guide Liquidity Decisions
**Accrual vs. Cash Disconnect and Liquidity**
- Explain why strong reported Net Profit on an accrual-basis Income Statement cannot determine whether a firm can simultaneously fund dividends and capital expansion without draining cash or borrowing.
- Distinguish **depreciation**, **intangible amortization**, and **loan amortization**, and contrast **balance-sheet liquidity** against **market-trading liquidity**.

### The Five Core Cross-Statement Linkages
**Closing the Three-Statement Loop**
- Define the three sections of the Cash Flow Statement ($\text{CFO}$, $\text{CFI}$, $\text{CFF}$) and trace each of the five structural linkages connecting the Income Statement, Balance Sheet, and Cash Flow Statement.
- State the equity roll-forward equation and the closing cash balancing equation.

### Supporting Operational Schedules and Circularity Prevention
**Fixed Asset, Working Capital, and Interest Schedules**
- Derive the formulas for closing fixed assets, annual depreciation, and total linked $CapEx$ from Fixed Asset Turnover ($\text{FAT}$) and opening-asset depreciation rate $d$, identifying the two economic components of total $CapEx$.
- Define $\text{DIO}$, $\text{DSO}$, and $\text{DPO}$ (including their respective scaling bases) and state the operating-days formulas for Inventory, Receivables, Payables, Net Working Capital ($\text{NWC}$), and $\Delta \text{NWC}$.
- Trace the exact spreadsheet feedback loop triggered by computing interest on closing debt or cash balances, distinguish spreadsheet **circularity** from logical circular reasoning, and state the standard convention used to prevent circular references.

**Worked Example: Constructing NovaTech's Linked FY2026 Financial Statements and Multi-Year Cash Runway**
- Continuing NovaTech's FY2026 forecast ($\text{Revenue} = \text{Rs. } 8{,}894.4\text{ crore}$, $\text{COGS} = \text{Rs. } 5{,}781.36\text{ crore}$, $\text{EBITDA} = \text{Rs. } 1{,}804.32\text{ crore}$), use the FY2025 closing balance sheet ($\text{Rs. crore}$): Fixed Assets $= 4{,}000$; Inventory $= 900$; Receivables $= 800$; Other Current Assets $= 300$; Cash $= 400$ ($\text{Total Assets} = 6{,}400$); Payables $= 700$; Other Current Liabilities $= 400$; Total Borrowings $= 2{,}000$ (held flat); Other Non-Current Liabilities $= 100$ (held flat); Shareholders' Equity $= 3{,}200$ ($\text{Total L\&E} = 6{,}400$); baseline $\text{NWC}_{2025} = 900$. FY2026 drivers: $\text{FAT} = 2.0\times$; Depreciation $= 8.3\%$ of opening fixed assets; $\text{DIO} = 63\text{ days}$; $\text{DSO} = 37\text{ days}$; $\text{DPO} = 49\text{ days}$; Other CA $= 3.75\%$ of revenue; Other CL $= 5.0\%$ of revenue; Interest rate $= 10\%$ on opening debt; Tax rate $= 25\%$; Dividend payout ratio $= 55\%$ of Net Profit. (1) Derive FY2026 Fixed Assets, Depreciation, and linked $CapEx$ (and compare linked $CapEx$ against a naive $5.5\%$ of revenue cap). (2) Derive FY2026 Net Working Capital and $\Delta \text{NWC}$. (3) Complete the FY2026 Income Statement (through Net Profit), Cash Flow Statement (through Closing Cash), and Balance Sheet check. (4) Evaluate what happens to closing cash if the board raises dividend payout to $65\%$, or if $11\%$ revenue growth continues indefinitely at a $55\%$ payout.

### Classic Linking Errors to Avoid
**Four Recurring Linking Mistakes and Plug Terminology**
- Identify and explain the exact accounting or structural damage caused by each of the four classic three-statement linking errors.
- Distinguish a forbidden hard-coded balance-sheet **plug** from a legitimate automated **revolving credit facility (revolver) / cash sweep**.

## 10.4 Model Integrity Auditing, FCFF Extraction, and Valuation

### The Three-Tier Integrity Audit Framework
**Verification Hierarchy**
- Explain why visual tidiness does not guarantee financial validity and why integrity checks act as a firewall prior to DCF valuation.
- Define each tier of the three-tier model integrity hierarchy, state the exact mathematical checks for Tiers 1 and 2, and explain what failure in each tier diagnoses.

**Worked Example: Auditing NovaTech's Five-Year Linked Model (Mechanical, Cash Stress Test, and Ratio Checks)**
- Using NovaTech's complete five-year linked model (FY2026–FY2030 with fading unit growth $9\% \to 8\% \to 7\% \to 5\% \to 3\%$, $2\%$ price growth, $8\%$ fixed cost growth, $\text{FAT} = 2.0\times$, $d = 8.3\%$, and constant debt of $\text{Rs. } 2{,}000\text{ crore}$), historical benchmarks (FY2023–FY2025) are $ROIC \in [20.0\%, 21.0\%]$, $\text{EBIT}$ margin $\approx 16.0\%$, and $\text{FAT} \in [1.87\times, 2.0\times]$. Under the Week 8 simplified model, $ROIC$ rose from $20.0\%$ to $24.9\%$ by FY2030, $\text{FAT}$ rose every year, and FY2026 $CapEx$ was $\text{Rs. } 488\text{ crore}$. Compare closing cash balances under NovaTech's historical $63\%$ dividend payout ratio versus a moderated $55\%$ payout ratio, audit the five-year model across all three integrity tiers, and explain what strategic boundary the cash check reveals.

### Extracting Free Cash Flow to the Firm (FCFF) and DCF Valuation
**FCFF Formula and Enterprise-to-Equity Bridge**
- Define unlevered Free Cash Flow to the Firm ($FCFF$), explain why interest expense and debt flows must be excluded to avoid double-counting when discounting at $\text{WACC}$, and state its complete formula starting from $\text{EBIT}$.
- Distinguish **Enterprise Value ($\text{EV}$)** from **Equity Value**, and state the formulas for Gordon Growth Terminal Value, Enterprise Value, Equity Value, and Intrinsic Value per Share.

**Worked Example: NovaTech FY2026–FY2030 FCFF Extraction, Revised DCF Valuation, and Three-Way Verdict**
- From NovaTech's audited five-year linked model, FY2026 inputs are $\text{EBIT} = \text{Rs. } 1{,}472.32\text{ crore}$, Tax rate $\tau = 25\%$, Depreciation $= \text{Rs. } 332\text{ crore}$, Linked $CapEx = \text{Rs. } 779.20\text{ crore}$, and $\Delta \text{NWC} = +\text{Rs. } 112.19\text{ crore}$. Audited $FCFF$ for FY2027–FY2030 are $\text{Rs. } 673\text{ crore}$, $\text{Rs. } 796\text{ crore}$, $\text{Rs. } 962\text{ crore}$, and $\text{Rs. } 1{,}114\text{ crore}$, respectively. Valuation parameters (held identical to Week 8) are $\text{WACC} = 12.7\%$, $g = 5.0\%$, FY2025 Net Debt $= \text{Rs. } 1{,}600\text{ crore}$ ($\text{Rs. } 2{,}000\text{ crore}$ debt minus $\text{Rs. } 400\text{ crore}$ cash), Shares Outstanding $= 50\text{ crore}$, Current Market Price $= \text{Rs. } 160/\text{share}$, and Week 8 Simplified DCF Value $= \text{Rs. } 224/\text{share}$. Given $\text{PV}(\text{Explicit 5-Year FCFF}) = \text{Rs. } 2{,}798\text{ crore}$, $\text{TV}_{2030} = \text{Rs. } 15{,}084\text{ crore}$, and $\text{PV}(\text{TV}_{2030}) = \text{Rs. } 8{,}352\text{ crore}$: (1) Derive FY2026 $FCFF$ step by step and explain why it differs from Week 8's projection ($\text{Rs. } 833\text{ crore}$). (2) Compute NovaTech's revised Enterprise Value, Equity Value, and Intrinsic Value per Share. (3) Interpret the three-way verdict comparing market price, Week 8 DCF, and Week 10 linked DCF.

### Four Valuation Discipline Rules
**Governance of Valuation Testing**
- State and justify the four discipline rules governing model auditing, *ceteris paribus* parameter isolation, valuation revisions, and dividend policy invariance of Enterprise Value.

## 10.5 Live Practice Walkthrough: Scratch-Built Three-Statement Model and Valuation Synthesis

### Synthesis of Valuation Frameworks (Intrinsic vs. Relative)
**Intrinsic and Relative Valuation Overview**
- Compare intrinsic valuation approaches ($FCFF$/$FCFE$ DCF, finite-horizon DDM, preferred perpetuity, Gordon Growth Model) against relative valuation approaches (trading comparables and precedent transactions), distinguishing market valuation **multiples** from DuPont's **equity multiplier**.

**Worked Example: Triangulating Enterprise Value Using EV/EBITDA Multiples**
- Suppose a comparable peer in the same industry has an Equity Value of $\text{Rs. } 5{,}000\text{ crore}$, Total Debt of $\text{Rs. } 2{,}500\text{ crore}$ (ignoring cash for simplicity), and $\text{EBITDA}$ of $\text{Rs. } 250\text{ crore}$. (1) Compute the peer's $\text{EV}/\text{EBITDA}$ multiple. (2) Apply this multiple to a target company generating $\text{EBITDA}$ of $\text{Rs. } 333.33\text{ crore}$ to estimate its implied Enterprise Value, and explain how analysts synthesize multiple ratios into a final valuation estimate.

### Building an Integrated Model and DCF Valuation from Scratch
**Cash Flow Classification, Sign Conventions, and CAPM/WACC Sourcing**
- State the two-question diagnostic test used to decide whether an Income Statement line item requires an adjustment when computing Cash Flow from Operations ($\text{CFO}$) starting from $\text{PAT}$, and classify COGS, SG&A, taxes, interest, and depreciation under this test.
- State the cash flow sign conventions for changes in current operating assets versus changes in current operating liabilities.
- State the CAPM formula for cost of equity $k_e$, define each component ($R_f$, $\beta$, $\text{ERP}$), and specify standard real-world Indian market data sources for $R_f$ and $\text{ERP}$.

**Worked Example: Scratch-Built Five-Year Three-Statement Model and DCF Valuation (Private Business Case)**
- An early-stage private company is founded in FY2024 with an equity raise of $\text{Rs. } 10{,}00{,}000$ (Opening Cash $= 0 \to$ FY2024 Closing Cash $= \text{Rs. } 10{,}00{,}000$, Share Capital $= \text{Rs. } 10{,}00{,}000$, zero debt, $0\%$ dividend payout). Operating assumptions (FY2025 base, FY2026–FY2030 forecast): FY2025 Revenue $= \text{Rs. } 10{,}00{,}000$ growing $10\%$ annually; $\text{COGS} = 55\%$ of revenue; $\text{SG\&A} = \text{Rs. } 2{,}50{,}000$ in FY2025 growing $8\%$ annually; FY2025 fixed asset purchases of Building ($\text{Rs. } 4{,}50{,}000$) and Furniture ($\text{Rs. } 3{,}00{,}000$) with zero subsequent $CapEx$; annual straight-line depreciation $= \text{Rs. } 50{,}000$ starting FY2025; zero interest; tax rate $= 30\%$. Working capital schedule: FY2025 Inventory $= \text{Rs. } 1{,}00{,}000$ (hold implied $\text{DIO}$ constant), $\text{DSO} = 30\text{ days}$, $\text{DPO} = 60\text{ days}$. DCF/CAPM inputs: India 10-year G-Sec yield $R_f = 7.19\%$, $\beta = 1.25$, India $\text{ERP} = 7.08\%$, $0\%$ debt weight, $100\%$ equity weight, $g = 5.0\%$. Given FY2030 $FCFF \approx \text{Rs. } 2{,}51{,}000$, $\text{EV} = \text{Rs. } 11{,}90{,}703$, and FY2025 Closing Cash $= \text{Rs. } 3{,}13{,}219$: (1) Compute FY2025 and FY2030 Income Statement lines through $\text{PAT}$ and verify operating leverage. (2) Compute FY2025 implied $\text{DIO}$ and the FY2026 working capital cash flow impacts ($\Delta \text{AR}$, $\Delta \text{Inventory}$, $\Delta \text{AP}$). (3) Identify the two balance sheet debugging errors caught when wiring the live model and explain how fixing them achieves zero balance check. (4) Compute $k_e$, $\text{WACC}$, and the Equity Value of the business, and explain why $\text{FCFF} = \text{CFO} - \text{CapEx}$ holds exactly here.

### Financial Models vs. AI/Simulation Frameworks and Sensitivity Preview
**Deterministic Engines and Uncertainty Testing**
- Contrast deterministic three-statement financial models against statistical/ML black-box predictors, explaining where ML forecasting legitimately enters an integrated model.
- Distinguish **Sensitivity Analysis**, **Scenario Analysis**, and **Monte Carlo Simulation** in testing parameter uncertainty atop a linked financial model.

## 10.6 Experiential Learning Lab: NovaTech Five-Year Linked Model in Excel

### Workbook Architecture, Colour Legend, and Sign Conventions
**Excel Lab Structure and Formula Idioms**
- Describe the tab structure, four sections of the `Model` sheet, and cell colour legend of the Week 10 Excel lab workbook.
- Explain how storing all deductions as negative numbers alters Excel formula signs for Inventory/Payables, Depreciation add-back, linked $CapEx$, and Equity roll-forward, the purpose of absolute cell anchoring on the payout switch, and why the Balance Check wraps its difference in a rounding function.

### Complete FY2026 Worked Formula Pattern and Core Lab Insights
**Payout Test and Three Core Lab Takeaways**
- Explain the design of the interactive Dividend Payout Test and evaluate the impact of changing the payout ratio on closing cash balances versus unlevered $FCFF$.
- State the three foundational financial modeling takeaways demonstrated by the Week 10 Experiential Learning Lab.
