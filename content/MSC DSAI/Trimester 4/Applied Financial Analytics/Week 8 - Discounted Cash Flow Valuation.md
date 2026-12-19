# 8.1 Foundations of Valuation and Cash Flow Selection (FCFF vs. FCFE)

Week 7 established the conceptual boundaries between **Market Price** and **Intrinsic Value**, separated **Enterprise Value** from **Equity Value**, and linked $\text{ROIC}$, reinvestment, and growth to free cash flow. **Week 8** operationalizes those foundations into a complete, five-year **Discounted Cash Flow (DCF)** valuation engine for **NovaTech Ltd.** (NSE share price: $\text{Rs. } 160$):
1. Cash flow selection and reconciliation ($\text{FCFF}$ vs. $\text{FCFE}$, `8.1`);
2. Baseline normalization, five-year forecasting, and $\text{ROIC}$ auditing (`8.2`);
3. Cost of capital estimation via CAPM and $\text{WACC}$ (`8.3`);
4. Terminal Value estimation and the Enterprise-to-Equity bridge (`8.4`);
5. Formula-driven spreadsheet architecture in the Experiential Learning lab (`8.5`).

Every cash-generating asset—capital project, **fixed-income bond** (paying scheduled interest **coupons** and returning borrowed **principal** at maturity), or **equity share**—has an intrinsic value equal to the present value of its expected future cash flows.

## The Valuation Landscape: Three Core Approaches

1. **Intrinsic Valuation (DCF and DDM):** Values a business strictly on its cash-generating capacity, independent of market sentiment. **DCF** forecasts firm- or equity-level free cash flows and discounts them at a risk-adjusted rate; a **Dividend Discount Model (DDM)** discounts future **dividends** (periodic cash distributions to shareholders) plus any terminal sale price.
2. **Relative Valuation (Comparables / Multiples):** Applies market scaling ratios—such as $\text{EV}/\text{EBITDA}$ or Price-to-Profit-After-Tax ($\text{P}/\text{PAT}$)—observed across peer firms or recent acquisitions to the target's revenue ($1\text{ crore} = 10\text{ million}$), $\text{EBITDA}$, or earnings.
3. **Asset-Based Valuation (Liquidation Method):** Estimates net realizable proceeds from dismantling and auctioning tangible assets, destroying going-concern brand and network value; used primarily in bankruptcy or distressed liquidation.

DCF serves as the analytical benchmark because it requires explicit, auditable assumptions for growth, margins, taxes, reinvestment, discount rates, and steady-state fade.

## Financial Statement Foundations and Cash Flow Mechanics

Because DCF discounts *cash* rather than accrual earnings, free cash flows must be extracted cleanly from the three financial statements:

- **Income Statement (Flow over a fiscal period):** $\text{Revenue}$ minus direct **cost of goods sold (COGS)** yields **gross profit**. Subtracting indirect **selling, general, and administrative expenses (SG&A)** gives **$\text{EBITDA}$** (*Earnings Before Interest, Taxes, Depreciation, and Amortization*). Subtracting **depreciation and amortization ($\text{D\&A}$)** leaves **$\text{EBIT}$** (operating profit). Deducting **interest** gives **Earnings Before Tax ($\text{EBT}$)**, and deducting taxes yields **Earnings After Tax ($\text{EAT}$)**, also termed **Net Income** or **Profit After Tax ($\text{PAT}$)**.

> [!note] Watch the Overloaded Term: "Amortization" and "Depreciation"
> **Depreciation** allocates the historical cost of *tangible* fixed assets across their useful lives; **amortization** allocates the cost of finite-lived *intangible* assets (patents, licenses, copyrights). Both are non-cash accounting charges (cash exited when the asset was purchased). By contrast, **loan amortization** denotes scheduled principal repayment on debt—an actual cash outflow.

- **Balance Sheet (Point-in-time snapshot, e.g., March 31 fiscal year-end):** Lists **non-current (fixed) assets**—tangible (land, buildings, plant, machinery) and intangible (goodwill, patents, trademarks)—and **current assets** (**accounts receivable**, **inventory**, **cash**) against **non-current liabilities** (long-term debt), **current liabilities** (**trade payables**, accrued expenses, short-term borrowings), and **shareholders' equity** (**share capital** plus **reserves and surplus**, i.e., cumulative retained earnings).

> [!note] Watch the Overloaded Term: "Goodwill"
> On a Balance Sheet, **goodwill** is an accounting line item created solely when an acquirer buys a target for more than the fair market value of its identifiable net assets (e.g., paying $\text{Rs. } 500\text{ crore}$ for $\text{Rs. } 350\text{ crore}$ of identifiable net assets records $\text{Rs. } 150\text{ crore}$ of goodwill).

- **Cash Flow Statement (Bridges opening to closing cash):**
  - **Cash Flow from Operations ($\text{CFO}$):** Cash generated or absorbed by core operations (collections, supplier/employee payments, operating taxes).
  - **Cash Flow from Investing ($\text{CFI}$):** Long-term **capital expenditures ($\text{CapEx}$)** on productive fixed assets plus treasury investments in financial securities.
  - **Cash Flow from Financing ($\text{CFF}$):** Debt issuance/repayment, equity/preferred issuance/repurchases, and interest/dividend distributions.

> [!note] Watch the Overloaded Term: "Capital" vs. "Working Capital" vs. "CapEx"
> - **Capital** (as in *capital structure* or *cost of capital*): Long-term funding pools (debt, preferred stock, common equity).
> - **Working Capital ($\text{NWC}$):** Short-term operating cash tied up in receivables and inventory net of trade payables.
> - **Capital Expenditure ($\text{CapEx}$):** Cash invested in long-lived productive fixed assets.

> [!note] Excluding Idle Cash Investments from Operating Cash Flows
> Corporations frequently park surplus treasury cash in fixed deposits or marketable securities (e.g., Maruti Suzuki holding liquid investments earmarked for future needs). Free cash flow calculations include productive $\text{CapEx}$ and exclude passive financial investments, which represent liquidity management rather than operating cash consumption.

Operating **net working capital ($\text{NWC}$)** equals operating current assets (receivables, inventory, excluding cash) minus operating current liabilities (trade payables, accrued expenses, excluding short-term debt). Because **accrual accounting** books revenues at invoicing and expenses when incurred rather than at cash settlement, changes in $\text{NWC}$ ($\Delta\text{NWC}$) directly alter cash flow.

> [!example] Example: Working Capital Movements and Cash Impact
> Suppose a company's accounts receivable rise from $\text{Rs. } 10\text{ crore}$ to $\text{Rs. } 12\text{ crore}$ during the year, while its trade payables to vendors rise from $\text{Rs. } 8\text{ crore}$ to $\text{Rs. } 10\text{ crore}$. Determine the cash flow impact of each movement independently.

**Solution:**
- **Accounts Receivable ($+2\text{ crore}$):** An additional $\text{Rs. } 2\text{ crore}$ of booked revenue remains uncollected from customers, representing a **$\text{Rs. } 2\text{ crore}$ cash outflow**.
- **Trade Payables ($+2\text{ crore}$):** An additional $\text{Rs. } 2\text{ crore}$ of booked expenses remains unpaid to vendors, retaining cash inside the firm as a **$\text{Rs. } 2\text{ crore}$ cash inflow**.

In general, $\Delta\text{NWC} > 0$ consumes cash (subtracted in FCF) and $\Delta\text{NWC} < 0$ releases cash. $\blacksquare$

## Free Cash Flow to the Firm (FCFF) vs. Free Cash Flow to Equity (FCFE)

Valuation separates **unlevered** (firm-level) cash flows from **levered** (equity-level) cash flows.

> [!note] Watch the Overloaded Pair: "Unlevered" vs. "Levered"
> **Leverage** refers to debt financing alongside equity. An **unlevered** metric measures operating performance or cash flow *before* debt service—independent of financing mix. A **levered** metric measures residual cash flow belonging to common shareholders *after* interest payments and **net borrowing** ($\text{New Debt Issued} - \text{Debt Principal Repaid}$).

> [!abstract] Definition: Free Cash Flow to the Firm ($\text{FCFF}$) and Free Cash Flow to Equity ($\text{FCFE}$)
> **Free Cash Flow to the Firm ($\text{FCFF}$)** is the unlevered operating cash flow available to *all* capital providers (debt holders, **preferred stockholders**—hybrid investors receiving a fixed dividend prior to common equity—and common shareholders) after operating taxes, $\text{CapEx}$, and $\Delta\text{NWC}$. It is invariant to **capital structure**.
>
> **Free Cash Flow to Equity ($\text{FCFE}$)** is the levered residual cash flow available solely to common shareholders after reinvestment, after-tax interest (and any preferred dividends), and **net borrowing**.

Keeping $\text{FCFF}$ and $\text{FCFE}$ distinct is critical because financing inflows can mask operating deterioration: if $\text{FCFF}$ falls while the firm borrows $\text{Rs. } 300\text{ crore}$, net borrowing inflates $\text{FCFE}$ despite weakening core operations. Computing $\text{FCFF}$ via two independent accounting routes provides an exact reconciliation check.

> [!theorem] Cash Flow Calculation Routes and the FCFF–FCFE Bridge
> Let $\text{EBIT}$ be operating profit, $t$ the effective corporate tax rate, $\text{D\&A}$ non-cash depreciation and amortization, $\text{CapEx}$ productive capital expenditures, $\Delta\text{NWC}$ change in operating net working capital, $\text{CFO}$ cash flow from operations (under conventions deducting interest paid inside $\text{CFO}$), $\text{Interest}$ pre-tax interest expense, and $\text{Net Borrowing} = \text{New Debt Issued} - \text{Debt Repaid}$.
>
> 1. **$\text{FCFF}$ via Route 1 (From Operating Profit / $\text{EBIT}$):**
>    $$
>    \text{NOPAT} = \text{EBIT}(1 - t)
>    $$
>    $$
>    \text{FCFF} = \text{EBIT}(1 - t) + \text{D\&A} - \text{CapEx} - \Delta\text{NWC}
>    $$
>
> 2. **$\text{FCFF}$ via Route 2 (From Cash Flow from Operations / $\text{CFO}$):**
>    $$
>    \text{FCFF} = \text{CFO} + \text{Interest}(1 - t) - \text{CapEx}
>    $$
>    *(In expanded form, $\text{CFO} = \text{Net Income} + \text{Non-Cash Charges} - \Delta\text{NWC}$. When interest paid is classified under financing cash flows—as permitted under IFRS—$\text{FCFF} = \text{CFO} - \text{CapEx}$.)*
>
> 3. **Bridging $\text{FCFF}$ to $\text{FCFE}$:**
>    $$
>    \text{FCFE} = \text{FCFF} - \text{Interest}(1 - t) + \text{Net Borrowing}
>    $$
>    *(When preferred stock exists, subtract preferred dividends and add net preferred stock issuance.)*

Economic rationale of each adjustment:
- **$\text{NOPAT} = \text{EBIT}(1 - t)$:** Applies unlevered corporate tax to operating profit to yield **Net Operating Profit After Tax ($\text{NOPAT}$)**.
- **$+\text{D\&A}$:** Restores non-cash accounting deductions.
- **$-\text{CapEx} - \Delta\text{NWC}$:** Deducts fixed and working capital reinvestment required to sustain and expand operations.
- **$\text{Interest}(1 - t)$:** Because interest is tax-deductible, paying $\text{Rs. } 200\text{ crore}$ at $t = 25\%$ yields a $\text{Rs. } 50\text{ crore}$ **interest tax shield**, leaving a net cash cost of $\text{Rs. } 150\text{ crore}$. Route 2 adds $\text{Interest}(1 - t)$ back to $\text{CFO}$ to reconstruct unlevered $\text{FCFF}$; the $\text{FCFF}\text{--}\text{FCFE}$ bridge subtracts it to isolate residual equity cash.

> [!note] Going-Concern $\text{FCFF}$ vs. Liquidation Priority
> For a healthy **going concern**, $\text{FCFF}$ measures total cash available to all capital providers collectively without requiring claim-priority ordering. Claim seniority (government taxes, employees, secured/unsecured lenders, preferred holders, common equity) governs asset-based liquidation valuations during bankruptcy (e.g., Kingfisher Airlines).

## The Cash Flow–Discount Rate Matching Rule and Metric Selection

> [!theorem] The Cash Flow–Discount Rate Matching Principle
> - **Firm-Level Path (Unlevered):** Discount **$\text{FCFF}$** at the **Weighted Average Cost of Capital ($\text{WACC}$)** $\to$ **Enterprise Value ($\text{EV}$)**, then subtract Net Debt (and preferred equity) $\to$ **Equity Value**.
> - **Equity-Level Path (Levered):** Discount **$\text{FCFE}$** at the **Cost of Equity ($k_e$)** $\to$ **Equity Value** directly.
>
> Under consistent capital structure and debt-schedule assumptions, both paths reconcile to identical Equity Value.

> [!note] Watch the Overloaded Term: "Discount Rate"
> - **Firm-Level DCF:** Discount rate is **$\text{WACC}$** (paired with $\text{FCFF}$).
> - **Equity-Level DCF / DDM:** Discount rate is **$k_e$** (paired with $\text{FCFE}$ or dividends).
> - **Week 6 Risk-Neutral Binomial Lattice:** Discount rate is **$r_f$** (risk is embedded in risk-neutral probabilities).

Consider a zero-growth firm generating $\text{Rs. } 1{,}000\text{ crore}$ of perpetual $\text{FCFF}$, with $\text{WACC} = 12.7\%$ and $k_e = 14.0\%$. Correctly discounting at $\text{WACC}$ gives $\text{EV} = 1{,}000 / 0.127 = \text{Rs. } 7{,}874\text{ crore}$; erroneously discounting $\text{FCFF}$ at $k_e = 14.0\%$ yields $\text{Rs. } 7{,}143\text{ crore}$, understating value by over $\text{Rs. } 730\text{ crore}$.

> [!warning] Fatal Error: Mismatching Cash Flows and Discount Rates
> - **Discounting $\text{FCFF}$ at $k_e$** understates Enterprise Value (ignoring cheaper tax-advantaged debt).
> - **Discounting $\text{FCFE}$ at $\text{WACC}$** overstates Equity Value (applying a blended rate to riskier residual equity flows).

| Criterion | Choose **$\text{FCFF}$** (Enterprise DCF) | Choose **$\text{FCFE}$** (Equity DCF) |
| :--- | :--- | :--- |
| **Capital Structure Stability** | Leverage is shifting or scheduled for restructuring | Leverage is stable and predictable long-term |
| **Sensitivity to Financing** | Independent of debt/equity mix | Sensitive to borrowing, repayments, and interest |
| **Typical Contexts** | M&A, private equity, leveraged buyouts (LBOs), evolving firms (e.g., NovaTech) | Mature dividend payers with constant debt ratios (e.g., regulated utilities) |
| **Discount Rate & Output** | Discount at $\text{WACC}$ $\to$ $\text{EV}$, subtract Net Debt $\to$ Equity Value | Discount at $k_e$ $\to$ Equity Value directly |

> [!warning] Do Not Be Fooled by a Rising $\text{FCFE}$
> Positive net borrowing adds directly to $\text{FCFE}$. A deteriorating firm can manufacture rising $\text{FCFE}$ via fresh debt while committing to future interest and principal obligations. Always inspect $\text{FCFF}$ first to verify operational cash generation.

## Worked Example: NovaTech FY2025 FCFF and FCFE Reconciliation

From FY2022 to FY2025, NovaTech's $\text{FCFF}$ moved from $\text{Rs. } 326\text{ cr}$ (FY2022) to $\text{Rs. } 430\text{ cr}$ (FY2023), $\text{Rs. } 414\text{ cr}$ (FY2024), and $\text{Rs. } 320\text{ cr}$ in FY2025 (a **$23\%$ drop**), while $\text{FCFE}$ moved from $\text{Rs. } 380\text{ cr}$ (FY2022) and $\text{Rs. } 484\text{ cr}$ (FY2024) to $\text{Rs. } 420\text{ cr}$ in FY2025 (a **$13\%$ drop**).

> [!example] Example: Computing and Reconciling NovaTech's FY2025 $\text{FCFF}$ and $\text{FCFE}$
> For FY2025, NovaTech Ltd. reports the following financial data (all figures in Rs. crore unless stated):
> - Operating profit ($\text{EBIT}$) $= 1{,}280$ (on revenue of $8{,}000$)
> - Effective corporate tax rate ($t$) $= 25\%$
> - Depreciation and amortization ($\text{D\&A}$) $= 320$
> - Capital expenditures ($\text{CapEx}$) $= 460$
> - Increase in net working capital ($\Delta\text{NWC}$) $= 500$
> - Reported Cash Flow from Operations ($\text{CFO}$) $= 630$
> - Gross interest expense $= 200$
> - Net borrowing (new debt issued minus principal repaid) $= 250$
>
> 1. Calculate FY2025 $\text{FCFF}$ using **Route 1** (from $\text{EBIT}$) and verify it using **Route 2** (from $\text{CFO}$).
> 2. Derive FY2025 $\text{FCFE}$ from $\text{FCFF}$ and explain why $\text{FCFE}$ exceeds $\text{FCFF}$ despite the $23\%$ operational cash drop.

**Solution:**
1. **Route 1 (From $\text{EBIT}$):**
   $$
   \text{NOPAT} = \text{EBIT}(1 - t) = 1{,}280 \times (1 - 0.25) = \text{Rs. } 960\text{ crore}
   $$
   $$
   \begin{aligned}
   \text{FCFF}_{\text{Route 1}} &= \text{NOPAT} + \text{D\&A} - \text{CapEx} - \Delta\text{NWC} \\
   &= 960 + 320 - 460 - 500 \\
   &= \text{Rs. } 320\text{ crore}
   \end{aligned}
   $$
   **Route 2 (From $\text{CFO}$):** With $\text{Interest}(1 - t) = 200 \times (1 - 0.25) = \text{Rs. } 150\text{ crore}$:
   $$
   \begin{aligned}
   \text{FCFF}_{\text{Route 2}} &= \text{CFO} + \text{Interest}(1 - t) - \text{CapEx} \\
   &= 630 + 150 - 460 \\
   &= \text{Rs. } 320\text{ crore}
   \end{aligned}
   $$
   Both routes reconcile identically at **$\text{Rs. } 320\text{ crore}$**.

2. **Bridging to $\text{FCFE}$:**
   $$
   \begin{aligned}
   \text{FCFE} &= \text{FCFF} - \text{Interest}(1 - t) + \text{Net Borrowing} \\
   &= 320 - 150 + 250 \\
   &= \text{Rs. } 420\text{ crore}
   \end{aligned}
   $$
   $\text{FCFF}$ fell $23\%$ due to the $\text{Rs. } 500\text{ crore}$ $\Delta\text{NWC}$ surge, whereas $\text{FCFE}$ exceeded $\text{FCFF}$ by $\text{Rs. } 100\text{ crore}$ purely because net borrowing ($\text{Rs. } 250\text{ crore}$) exceeded after-tax interest ($\text{Rs. } 150\text{ crore}$). Because NovaTech's leverage is shifting, $\text{FCFF}$ is the proper primary valuation cash flow. $\blacksquare$

With FY2025 $\text{FCFF}$ verified at $\text{Rs. } 320\text{ crore}$, we next normalize that distorted baseline and build an audited five-year $\text{FCFF}$ forecast (`8.2`).

---

# 8.2 Building and Validating a Five-Year Free Cash Flow Forecast

Extrapolating directly from FY2025's reported $\text{Rs. } 320\text{ crore}$ $\text{FCFF}$ would severely understate NovaTech's earning power; our driver-based forecast projects FY2026 $\text{FCFF}$ at **$\text{Rs. } 833\text{ crore}$** off the same $\text{Rs. } 8{,}000\text{ crore}$ base revenue.

## Normalising the Historical Baseline

**Baseline normalisation** strips temporary balance-sheet distortions from historical cash flow to isolate recurring cash generation. FY2025 $\text{FCFF}$ fell from $\text{Rs. } 414\text{ crore}$ (FY2024) to $\text{Rs. } 320\text{ crore}$ solely due to a one-off $\text{Rs. } 500\text{ crore}$ surge in net working capital. Replacing that abnormal spike with a sales-proportional working-capital increment places **normalised FY2025 $\text{FCFF}$** near **$\text{Rs. } 730\text{ crore}$**, making the step to $\text{Rs. } 833\text{ crore}$ in FY2026 economically consistent.

## The Five Core Operating Drivers and Forecast Pipeline

A DCF partitions time into an **explicit forecast horizon** (5 years: FY2026–FY2030), modeled line by line from operational assumptions, and a **steady-state fade** (`8.4`), captured via Terminal Value. Five operating drivers anchor NovaTech's explicit forecast:

1. **Revenue Growth Rate (with Growth Decay):** From $\text{Rs. } 8{,}000\text{ crore}$ (FY2025, $\approx 11\%$ historical growth), **revenue growth decay** models gradual market saturation: **$11\%$ (FY2026), $11\%$ (FY2027), $10\%$ (FY2028), $9\%$ (FY2029), and $8\%$ (FY2030)**.
2. **Operating Profit ($\text{EBIT}$) Margin (with Margin Normalization):** Held flat at **$16.0\%$ of revenue** ($\text{EBIT}/\text{Revenue} = 1{,}280/8{,}000$), avoiding unrealistic perpetual margin expansion (**margin normalization**). *(Overloaded term **margin**: operating profit per rupee of sales here, vs. valuation "margin of safety" or brokerage "margin" borrowing.)*
3. **Effective Tax Rate ($t$):** Held at **$25.0\%$** (matching FY2025's $270 / 1{,}080 = 25.0\%$), distinct from statutory headline rates when credits/deductions apply.
4. **Fixed Asset Reinvestment ($\text{D\&A}$ and $\text{CapEx}$ as $\%$ of Revenue):** $\text{D\&A} = 4.0\%$ of revenue ($320/8{,}000$) and $\text{CapEx} = 5.5\%$ of revenue (adjusted from FY2025's $5.75\%$ to remove a one-off upgrade). Positive **net CapEx** ($\text{CapEx} - \text{D\&A} = 1.5\%$ of revenue; cumulative $\text{Rs. } 812\text{ crore}$ over five years) expands productive capacity. At maturity, $\text{CapEx}$ converges toward $\text{D\&A}$ (**CapEx-to-D\&A convergence**); a firm cannot sustain $\text{CapEx} < \text{D\&A}$ permanently because negative net investment shrinks the fixed-asset stock monotonically toward zero, eroding revenue capacity.
5. **Working-Capital Intensity ($\text{NWC}$ as $\%$ of Revenue):** Ending $\text{NWC}$ anchored at **$11.25\%$ of revenue** (FY2025's $900/8{,}000$), so $\Delta\text{NWC}_t = \text{NWC}_t - \text{NWC}_{t-1}$.

> [!example] Example: Constructing NovaTech's Five-Year $\text{FCFF}$ Forecast (FY2026–FY2030)
> Using NovaTech's FY2025 base figures ($\text{Revenue} = \text{Rs. } 8{,}000\text{ crore}$, $\text{NWC} = \text{Rs. } 900\text{ crore}$) and the five operating drivers specified above (revenue growth of $11\%, 11\%, 10\%, 9\%, 8\%$ across FY2026–FY2030; $\text{EBIT}$ margin $16.0\%$; tax rate $25.0\%$; $\text{D\&A}$ $4.0\%$ of revenue; $\text{CapEx}$ $5.5\%$ of revenue; $\text{NWC}$ $11.25\%$ of revenue):
> 1. Walk through every line item of the **FY2026** $\text{FCFF}$ calculation step by step.
> 2. Present the complete five-year forecast matrix (including $\text{EBITDA}$) from FY2026 to FY2030 and explain why absolute $\text{FCFF}$ rises steadily even as percentage revenue growth decelerates.

**Solution:**
**1. FY2026 Step-by-Step Calculation:**
- **Revenue:** $\text{Revenue}_{2026} = 8{,}000 \times 1.11 = \text{Rs. } 8{,}880.0\text{ crore}$.
- **$\text{EBIT}$ and $\text{NOPAT}$:**
  $$
  \text{EBIT}_{2026} = 8{,}880.0 \times 0.16 = \text{Rs. } 1{,}420.8\text{ crore} \approx \text{Rs. } 1{,}421\text{ crore}
  $$
  $$
  \text{NOPAT}_{2026} = 1{,}420.8 \times (1 - 0.25) = \text{Rs. } 1{,}065.6\text{ crore} \approx \text{Rs. } 1{,}066\text{ crore}
  $$
- **$\text{D\&A}$ and $\text{CapEx}$:**
  $$
  \text{D\&A}_{2026} = 8{,}880.0 \times 0.04 = \text{Rs. } 355.2\text{ crore}, \qquad \text{CapEx}_{2026} = 8{,}880.0 \times 0.055 = \text{Rs. } 488.4\text{ crore}
  $$
  (Net $\text{CapEx} = \text{Rs. } 133.2\text{ crore}$.)
- **Working Capital Requirement ($\Delta\text{NWC}$):**
  $$
  \text{NWC}_{2026} = 8{,}880.0 \times 0.1125 = \text{Rs. } 999.0\text{ crore}, \qquad \Delta\text{NWC}_{2026} = 999.0 - 900.0 = \text{Rs. } 99.0\text{ crore}
  $$
- **$\text{FCFF}_{2026}$:**
  $$
  \begin{aligned}
  \text{FCFF}_{2026} &= \text{NOPAT} + \text{D\&A} - \text{CapEx} - \Delta\text{NWC} \\
  &= 1{,}065.6 + 355.2 - 488.4 - 99.0 \\
  &= \text{Rs. } 833.4\text{ crore} \approx \text{Rs. } 833\text{ crore}
  \end{aligned}
  $$

**2. Five-Year Forecast Matrix (Rs. crore):**

| Line Item | FY2025 (Actual) | FY2026 | FY2027 | FY2028 | FY2029 | FY2030 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Revenue Growth** | $11.1\%$ | $11.0\%$ | $11.0\%$ | $10.0\%$ | $9.0\%$ | $8.0\%$ |
| **Revenue** | $8{,}000.0$ | $8{,}880.0$ | $9{,}856.8$ | $10{,}842.5$ | $11{,}818.3$ | $12{,}763.8$ |
| **$\text{EBIT}$ ($16.0\%$ margin)** | $1{,}280.0$ | $1{,}420.8$ | $1{,}577.1$ | $1{,}734.8$ | $1{,}890.9$ | $2{,}042.2$ |
| **$\text{NOPAT}$ ($25\%$ tax)** | $960.0$ | $1{,}065.6$ | $1{,}182.8$ | $1{,}301.1$ | $1{,}418.2$ | $1{,}531.7$ |
| **Add: $\text{D\&A}$ ($4.0\%$)** | $320.0$ | $355.2$ | $394.3$ | $433.7$ | $472.7$ | $510.6$ |
| **Less: $\text{CapEx}$ ($5.5\%$)** | $460.0$ | $488.4$ | $542.1$ | $596.3$ | $650.0$ | $702.0$ |
| **Ending $\text{NWC}$ ($11.25\%$)** | $900.0$ | $999.0$ | $1{,}108.9$ | $1{,}219.8$ | $1{,}329.6$ | $1{,}435.9$ |
| **Less: $\Delta\text{NWC}$** | $500.0$ | $99.0$ | $109.9$ | $110.9$ | $109.8$ | $106.4$ |
| **$\text{FCFF}$** | **$320.0$** | **$833.4$** | **$925.1$** | **$1{,}027.6$** | **$1{,}131.1$** | **$1{,}233.8$** |
| *Memo: $\text{EBITDA} = \text{EBIT} + \text{D\&A}$* | *$1{,}600.0$* | *$1{,}776.0$* | *$1{,}971.4$* | *$2{,}168.5$* | *$2{,}363.7$* | *$2{,}552.8$* |

Although percentage growth tapers from $11\%$ to $8\%$, absolute $\text{FCFF}$ rises from $\text{Rs. } 833.4\text{ crore}$ to $\text{Rs. } 1{,}233.8\text{ crore}$ ($\approx \text{Rs. } 1{,}234\text{ crore}$) because $8\%$ growth on a larger $\text{Rs. } 11{,}818\text{ crore}$ revenue base generates more absolute profit than $11\%$ on $\text{Rs. } 8{,}000\text{ crore}$, while slowing growth moderates incremental $\Delta\text{NWC}$ cash absorption (peaking at $\text{Rs. } 110.9\text{ crore}$ in FY2028 and easing to $\text{Rs. } 106.4\text{ crore}$ in FY2030). $\blacksquare$

## Auditing Forecast Realism: ROIC and the Fundamental Growth Rule

To verify internal economic consistency, audit projected growth against **Return on Invested Capital ($\text{ROIC} = \text{NOPAT}/\text{Invested Capital}$)** via the **Fundamental Growth Rule**.

> [!theorem] Reinvestment Rate and the Fundamental Growth Rule
> $$
> \text{Reinvestment Rate} = \frac{(\text{CapEx} - \text{D\&A}) + \Delta\text{NWC}}{\text{NOPAT}}
> $$
> Sustainable operating profit growth $g$ satisfies:
> $$
> g \approx \text{Reinvestment Rate} \times \text{ROIC}
> $$

*(For example, reinvesting $50\%$ of $\text{Rs. } 100\text{ crore}$ $\text{NOPAT}$ at $\text{ROIC} = 20\%$ adds $\text{Rs. } 10\text{ crore}$ of incremental $\text{NOPAT}$, i.e., $10\% = 50\% \times 20\%$ growth.)*

> [!note] Watch the Overloaded Term: "Growth Rate ($g$)"
> - **Explicit-horizon growth rates** ($11\% \to 8\%$ in FY2026–FY2030): Near-term operational expansion supported by reinvestment.
> - **Perpetual terminal growth rate ($g$ in `8.4`):** Steady-state growth in perpetuity, bounded above by long-run nominal GDP growth.

Auditing NovaTech's five-year projection reveals an economic tension: aggregate $\text{ROIC}$ climbs from **$20.0\%$ (FY2025) to $24.9\%$ ($\approx 25\%$, FY2030)** while growth decelerates. Yet the reinvestment rate averages only **$\approx 20\%$** (FY2026: $\frac{133.2 + 99.0}{1{,}065.6} = 21.8\%$; FY2030: $\frac{191.4 + 106.4}{1{,}531.7} = 19.4\%$). Solving for the implied return on *incremental* (new) capital:

- At **$11\%$** growth: $\text{ROIC}_{\text{new}} \approx \frac{11\%}{20\%} = 55\%$ ($>50\%$).
- At **$8\%$** growth: $\text{ROIC}_{\text{new}} \approx \frac{8\%}{20\%} = 40\%$.

Although average $\text{ROIC}$ reaches only $25\%$, the fixed revenue-ratio model implicitly assumes existing legacy assets generate rising output per rupee of capital rather than new $\text{CapEx}$ driving growth.

> [!note] Four Analyst Remedies When a Forecast Fails the Sanity Check
> 1. **Defend the assumption** with concrete competitive evidence—durable **pricing power**, **brand moats**, or **digital operating leverage** (fixed platform costs scaling across higher revenue, distinct from *financial leverage*).
> 2. **Lower revenue growth** to match historical $\text{ROIC}$ and market ceilings.
> 3. **Increase $\text{CapEx}$ intensity** to fund required physical capacity.
> 4. **Model $\text{NWC}$ efficiency gains** explicitly if receivables/inventory turns improve demonstrably.

- **Six-Step Forecasting Pipeline:** (1) Normalize base year; (2) anchor operating drivers in historical reality; (3) apply revenue growth decay; (4) project annual $\text{FCFF}$; (5) audit via $\text{ROIC}$ and Fundamental Growth Rule; (6) stress-test sensitivity to key drivers (e.g., $+1\text{ pp}$ $\text{CapEx}$ intensity directly cuts FY2026 $\text{FCFF}$).
- **Five-Point Pre-Submission Audit Checklist:** (1) Base year normalized? (2) Margins/capital intensity historically grounded? (3) Revenue growth decaying toward GDP pace? (4) Implied $\text{ROIC}$ consistent with Fundamental Growth Rule? (5) Driver sensitivities tested?

To discount this audited five-year $\text{FCFF}$ stream ($\text{Rs. } 833.4\text{ crore} \to \text{Rs. } 1{,}233.8\text{ crore}$) to present value, we next derive NovaTech's market-based hurdle rate, **$\text{WACC}$** (`8.3`).

---

# 8.3 Cost of Capital Estimation and Risk-Adjusted Discounting

Cash flows arriving in different years cannot be added at face value due to inflation and **opportunity cost**—the return forgone by committing capital to NovaTech instead of an equally risky market alternative.

## Opportunity Cost, Risk, and the Time Value of Money

If an equivalent-risk market portfolio compounds at $12.7\%$/year, receiving $\text{Rs. } 1{,}234\text{ crore}$ in Year 5 has a present value of $\text{Rs. } 679\text{ crore}$ today ($679 \times 1.127^5 \approx 1{,}234$). Under the **year-end cash flow timing convention**, each cash flow $\text{CF}_t$ is converted to present value via the period-$t$ discount factor:

$$
\text{Discount Factor}_t = \frac{1}{(1 + r)^t}, \qquad \text{PV}_t = \text{CF}_t \times \frac{1}{(1 + r)^t}
$$

where $r$ combines the **risk-free rate ($R_f$)** and a **risk premium** commensurate with cash-flow uncertainty. *(Recall `Week 7`: accounting return $\text{ROIC}$ measures internal capital productivity, whereas required market return $r$ sets the external denominator hurdle rate.)*

## Estimating Component Costs of Capital

### Cost of Equity ($k_e$) via CAPM

Common shareholders are **residual claimants** who absorb losses first and sit behind suppliers, employees, tax authorities, and lenders, demanding a higher return than debt. The standard estimator for **cost of equity ($k_e$)** is the **Capital Asset Pricing Model (CAPM)**:

> [!abstract] Definition: Cost of Equity ($k_e$) under CAPM
> $$
> k_e = R_f + \beta \times \text{ERP} = R_f + \beta \times (R_m - R_f)
> $$
> where:
> - $R_f$: **risk-free rate**, proxied by long-term sovereign government bond yields (e.g., **10-year Government of India bond yield**);
> - $\text{ERP} = R_m - R_f$: **Equity Risk Premium**, excess expected return of the broad equity market ($R_m$) over $R_f$;
> - $\beta$ (**Beta**): systematic risk multiplier, defined as the OLS regression slope of stock returns $r_i$ against market benchmark returns $r_m$ (e.g., Nifty 50 over 1-, 5-, or 10-year windows):
>   $$
>   \beta_i = \frac{\text{Cov}(r_i, r_m)}{\text{Var}(r_m)}
>   $$

A market-average stock has $\beta = 1.0$; cyclical stocks have $\beta > 1.0$ (e.g., $\beta = 1.4$ implies $\pm 14\%$ expected move on a $\pm 10\%$ Nifty 50 move); defensive stocks have $\beta < 1.0$. CAPM prices only $\beta$ rather than total variance $\text{Var}(r_i)$ because total risk decomposes into:
- **Idiosyncratic (diversifiable) risk:** Firm-specific shocks (factory fires, single-product failures) eliminated in diversified portfolios.
- **Systematic (non-diversifiable) risk:** Economy-wide shocks (recessions, rate cycles, inflation) affecting all equities simultaneously.

Because diversification eliminates idiosyncratic risk costlessly, markets compensate investors solely for systematic risk.

### After-Tax Cost of Debt

Debt holders demand $R_f$ plus a **credit spread** reflecting default probability. From financial statements, **pre-tax cost of debt ($k_d$)** is approximated by:

$$
k_d = \frac{\text{Interest Expense}}{\text{Total Debt}}
$$

Because corporate interest expense is tax-deductible, each rupee of interest reduces taxes by $t$ rupees (**interest tax shield**; e.g., $k_d = 10\%$ at $t = 25\%$ yields $7.5\%$ net cost).

> [!abstract] Definition: After-Tax Cost of Debt
> $$
> k_{d,\text{after-tax}} = k_d (1 - t)
> $$

### Cost of Preferred Stock ($k_p$)

**Preferred stock** is a hybrid security paying a fixed contractual dividend rate ($k_p$) ahead of common shareholders. Because preferred dividends are paid from *after-tax* earnings and are **not** tax-deductible, $k_p$ receives no $(1 - t)$ adjustment.

## Weighted Average Cost of Capital (WACC)

By the Matching Principle (`8.1`), discounting $\text{FCFF}$ requires the **Weighted Average Cost of Capital ($\text{WACC}$)** blending all funding pools by **market-value weights**.

> [!theorem] Weighted Average Cost of Capital ($\text{WACC}$)
> For equity (market value $E$) and debt (market value $D$) with $V = E + D$:
> $$
> \text{WACC} = \left(\frac{E}{V}\right) k_e + \left(\frac{D}{V}\right) k_d (1 - t)
> $$
> With preferred stock (market value $P$, cost $k_p$) so $V = E + D + P$:
> $$
> \text{WACC} = w_e \, k_e + w_d \, k_d (1 - t) + w_p \, k_p
> $$
> where $w_e = E / V$, $w_d = D / V$, and $w_p = P / V$ sum to $1$.

> [!warning] Crucial Pitfall: Market-Value Weights vs. Accounting Book-Value Weights
> $\text{WACC}$ weights must always use **current market values** ($\text{Share Price} \times \text{Shares Outstanding}$), never historical balance-sheet **book equity**. For profitable firms where market equity exceeds book equity, substituting smaller book equity understates $w_e$, overstates cheaper $w_d$, artificially lowers $\text{WACC}$, and **overvalues** the enterprise.

## Worked Examples: WACC Estimation and Explicit-Period Discounting

> [!example] Example: Three-Source $\text{WACC}$ (Equity, Debt, and Preferred Stock)
> A company is financed with $50\%$ equity, $40\%$ debt, and $10\%$ preferred stock (by market value). Its cost of equity is $k_e = 12\%$, its pre-tax interest rate on bank debt is $k_d = 10\%$, its cost of preferred stock is $k_p = 8\%$, and it faces a corporate tax rate of $t = 30\%$. Calculate the firm's $\text{WACC}$.

**Solution:**
After-tax cost of debt: $k_{d,\text{after-tax}} = 10\% \times (1 - 0.30) = 7.0\%$. Preferred stock has no tax shield ($k_p = 8.0\%$). Blending by market weights:

$$
\begin{aligned}
\text{WACC} &= w_e \, k_e + w_d \, k_d(1 - t) + w_p \, k_p \\
&= (0.50 \times 12.0\%) + (0.40 \times 7.0\%) + (0.10 \times 8.0\%) \\
&= 6.0\% + 2.8\% + 0.8\% \\
&= 9.6\% \quad \blacksquare
\end{aligned}
$$

> [!example] Example: NovaTech's $\text{WACC}$ and Present Value of Explicit-Period $\text{FCFF}$
> NovaTech Ltd. has the following end-FY2025 market and financial data:
> - Share price $= \text{Rs. } 160$; Shares outstanding $= 50\text{ crore}$
> - Total debt $= \text{Rs. } 2{,}000\text{ crore}$ (long-term $\text{Rs. } 1{,}600\text{ crore}$ + short-term $\text{Rs. } 400\text{ crore}$)
> - FY2025 interest expense $= \text{Rs. } 200\text{ crore}$; Corporate tax rate $t = 25\%$
> - 10-year Government of India bond yield ($R_f$) $= 7.0\%$; Stock beta ($\beta$) $= 1.4$; Equity Risk Premium ($\text{ERP}$) $= 5.0\%$
> - Projected explicit-period $\text{FCFF}$ (Rs. crore): FY2026 $= 833.4$, FY2027 $= 925.1$, FY2028 $= 1{,}027.6$, FY2029 $= 1{,}131.1$, FY2030 $= 1{,}233.8$ (arriving at year-end).
>
> 1. Calculate NovaTech's cost of equity ($k_e$), after-tax cost of debt, market-value weights, and $\text{WACC}$.
> 2. Discount the five-year explicit $\text{FCFF}$ stream back to the present (end of FY2025) and explain why annual present values *decline* even though nominal cash flows *rise*.
> 3. Explain the directional valuation error if an analyst erroneously used NovaTech's lower book value of equity instead of market value of equity.

**Solution:**
**1. Component Costs, Weights, and $\text{WACC}$:**
- **Cost of Equity ($k_e$):** $k_e = 7.0\% + 1.4 \times 5.0\% = 14.0\%$.
- **After-Tax Cost of Debt:** $k_d = \frac{200}{2{,}000} = 10.0\% \implies k_{d,\text{after-tax}} = 10.0\% \times (1 - 0.25) = 7.5\%$.
- **Market-Value Weights:** $E = 50 \times 160 = \text{Rs. } 8{,}000\text{ crore}$, $D = \text{Rs. } 2{,}000\text{ crore}$, $V = \text{Rs. } 10{,}000\text{ crore}$:
  $$
  w_e = \frac{8{,}000}{10{,}000} = 80.0\%, \qquad w_d = \frac{2{,}000}{10{,}000} = 20.0\%
  $$
- **Blended $\text{WACC}$:**
  $$
  \text{WACC} = (0.80 \times 14.0\%) + (0.20 \times 7.5\%) = 11.2\% + 1.5\% = 12.7\%
  $$
  (Sanity check: $7.5\% < 12.7\% < 14.0\%$.)

**2. Discounting Explicit-Period $\text{FCFF}$ ($\text{DF}_t = 1 / 1.127^t$):**

| Forecast Year | Period ($t$) | Projected $\text{FCFF}$ (Rs. crore) | Discount Factor $\frac{1}{(1.127)^t}$ | Present Value (Rs. crore) |
| :--- | :---: | :---: | :---: | :---: |
| **FY2026** | $1$ | $833.4$ | $0.8873$ | $739.5$ |
| **FY2027** | $2$ | $925.1$ | $0.7873$ | $728.3$ |
| **FY2028** | $3$ | $1{,}027.6$ | $0.6986$ | $717.9$ |
| **FY2029** | $4$ | $1{,}131.1$ | $0.6199$ | $701.2$ |
| **FY2030** | $5$ | $1{,}233.8$ | $0.5500$ | $678.6$ |
| **Total (Explicit 5-Year PV)** | — | — | — | **$3{,}565.5 \approx 3{,}565$** |

Annual present values decline ($\text{Rs. } 739.5 \to \text{Rs. } 678.6\text{ crore}$) while nominal $\text{FCFF}$ rises because the $12.7\%$ compounding discount rate exceeds the $9\%\text{--}11\%$ annual $\text{FCFF}$ growth rate.

**3. Book-Value Weighting Error:** Using lower book equity shrinks $w_e$ and expands $w_d$, artificially lowering $\text{WACC}$ (illustrated in class as dropping from $12.7\%$ to $11.5\%$; at $\text{Rs. } 6{,}000\text{ crore}$ book equity vs. $\text{Rs. } 2{,}000\text{ crore}$ debt, $75\%/25\%$ weights yield $\text{WACC} = 12.38\%$) and inflating Enterprise Value. $\blacksquare$

Because NovaTech's 5-year explicit PV ($\text{Rs. } 3{,}565\text{ crore}$) captures only cash flows through FY2030 while its market cap alone is $\text{Rs. } 8{,}000\text{ crore}$, we next value all post-horizon cash flows via **Terminal Value** (`8.4`).

---

# 8.4 Terminal Value Estimation and Enterprise-to-Equity Valuation

Unlike a finite-maturity bond, a healthy firm is a **going concern** continuing indefinitely beyond year $N = 5$.

## The Terminal Value Paradox and Steady-State Assumptions

**Terminal Value ($\text{TV}_N$)** compresses all post-horizon cash flows (year $N + 1$ through infinity) into a single lump sum at the end of year $N$. In NovaTech's DCF, years 1–5 represent only **$28\%$** of Enterprise Value ($\text{Rs. } 3{,}565\text{ crore}$), while discounted Terminal Value accounts for **$72\%$** ($\text{Rs. } 9{,}254\text{ crore}$ out of $\text{Rs. } 12{,}820\text{ crore}$).

Because line-by-line forecasting beyond five years is intractable, the model assumes NovaTech reaches a mature **steady state** at $t = N$:
- Revenue growth normalizes to a constant perpetual rate $g$;
- Operating profit margins stabilize at competitive equilibrium;
- $\text{CapEx}$ converges toward $\text{D\&A}$ ($\text{CapEx} \approx \text{D\&A}$, replacement-level reinvestment);
- $\text{ROIC}$ stabilizes on a sustainable long-run plateau.

## Perpetuity Foundations: From Dividend Discount Model to Gordon Growth

In a finite-horizon two-year **Dividend Discount Model (DDM)**, $P_0 = \frac{D_1}{1 + k_e} + \frac{D_2 + P_2}{(1 + k_e)^2}$, where $P_2$ creates an infinite regress depending on future dividends. The **perpetuity principle** closes this regress. For a zero-growth **preferred share** paying fixed dividend $D_p$ forever ($g = 0$), $\sum_{k=1}^{\infty} \frac{D_p}{(1 + k_p)^k} = \frac{D_p}{k_p}$ (e.g., $\$5 / 0.08 = \$62.50$).

For growing cash flows $\text{FCFF}_{N+1} = \text{FCFF}_N(1 + g)$ starting one period after year $N$ and compounding at $g$, discounting at $\text{WACC}$ yields a geometric series:

$$
\begin{aligned}
\text{TV}_N &= \sum_{k=1}^{\infty} \frac{\text{FCFF}_{N+1}(1 + g)^{k-1}}{(1 + \text{WACC})^k} \\
&= \frac{\text{FCFF}_{N+1}}{1 + \text{WACC}} \sum_{m=0}^{\infty} \left(\frac{1 + g}{1 + \text{WACC}}\right)^m
\end{aligned}
$$

Convergence requires $|r| < 1$ with $r = \frac{1 + g}{1 + \text{WACC}}$, i.e., **$g < \text{WACC}$**, collapsing the sum to the **Gordon Growth Model** (equivalently $P_0 = \frac{D_0(1+g)}{k_e - g} = \frac{D_1}{k_e - g}$ for dividends):

$$
\text{TV}_N = \frac{\text{FCFF}_{N+1}}{1 + \text{WACC}} \cdot \frac{1}{1 - \frac{1 + g}{1 + \text{WACC}}} = \frac{\text{FCFF}_{N+1}}{\text{WACC} - g}
$$

> [!theorem] Gordon Growth Terminal Value and Present Value Discounting
> For steady-state perpetual growth $g < \text{WACC}$ starting after explicit year $N$, Terminal Value *as of the end of year $N$* is:
> $$
> \text{TV}_N = \frac{\text{FCFF}_{N+1}}{\text{WACC} - g} = \frac{\text{FCFF}_N (1 + g)}{\text{WACC} - g}
> $$
> Discounting $\text{TV}_N$ back $N$ periods to $t = 0$ gives:
> $$
> \text{PV}(\text{TV}) = \frac{\text{TV}_N}{(1 + \text{WACC})^N} = \text{TV}_N \times \text{DF}_N
> $$

As $g \to \text{WACC}^-$, the net discount spread $\text{WACC} - g \to 0$ and $\text{TV}_N$ diverges hyperbolically.

> [!warning] Two Classic Terminal Value Mistakes to Avoid
> 1. **Omitting $(1 + g)$ step-up:** Using $\text{FCFF}_N$ instead of $\text{FCFF}_{N+1}$ understates Terminal Value.
> 2. **Omitting discounting by $\text{DF}_N$:** Adding undiscounted $\text{TV}_N$ (measured at $t = N$) to $t = 0$ present values severely inflates Enterprise Value.

## Setting Long-Run Growth ($g$) and the Exit Multiple Cross-Check

Mathematically, $g < \text{WACC}$; economically, **$g \le g_{\text{nominal GDP}}$** (long-run nominal economic growth), because any firm perpetually exceeding $g_{\text{nominal GDP}}$ would grow unboundedly relative to the economy ($\left(\frac{1+g}{1+g_{\text{GDP}}}\right)^t \to \infty$). Consequently, $g$ reflects long-run inflation plus modest real GDP growth—higher in developing markets (India: $7.5\%\text{--}8.5\%$) than mature developed markets (US: $1\%\text{--}2\%$). For instance, while India's passenger vehicle market (low $10\%\text{--}20\%$ household penetration vs. $80\%\text{--}90\%$ in the US) projects a $9.3\%$ **CAGR** ($\$71.5\text{ billion}$ in 2025 to $\$133\text{ billion}$ in 2032) and automakers post $15\%\text{--}20\%$ explicit-period growth, perpetual $g$ must still remain capped at long-run GDP pace once penetration matures.

To guard against unrealistic $g$, cross-check Gordon Growth with the **Exit Multiple Method**:

> [!abstract] Definition: Exit Multiple Terminal Value and Implied Multiple Cross-Check
> $$
> \text{TV}_{N,\text{Exit}} = \text{EBITDA}_N \times \left(\frac{\text{EV}}{\text{EBITDA}}\right)_{\text{exit}}
> $$
> (also sitting at $t = N$ and discounted by $\text{DF}_N$). Conversely, the **Implied Exit Multiple** of a Gordon Growth valuation is:
> $$
> \text{Implied Exit Multiple} = \frac{\text{TV}_{N,\text{Gordon}}}{\text{EBITDA}_N}
> $$

> [!warning] Conceptual Trade-Off of the Exit Multiple Method
> Relying exclusively on a market exit multiple to set $>70\%$ of $\text{EV}$ imports current market sentiment (euphoria or distress) into an intrinsic DCF. Best practice anchors $\text{TV}_N$ via Gordon Growth and uses the Exit Multiple / Implied Exit Multiple as a market sanity check.

## The Valuation Bridge: Enterprise Value, Equity Value, and Direct FCFE Valuation

Because Enterprise Value belongs to all capital providers, bridging to common **Equity Value** deducts prior non-equity claims (Total Debt, Preferred Stock, and Minority Interest if present) and adds unrestricted Cash (which offsets debt obligations assumed by an acquirer).

> [!theorem] The Enterprise-to-Equity Valuation Bridge
> 1. **Enterprise Value ($\text{EV}$):**
>    $$
>    \text{EV} = \sum_{t=1}^{N} \frac{\text{FCFF}_t}{(1 + \text{WACC})^t} + \frac{\text{TV}_N}{(1 + \text{WACC})^N}
>    $$
> 2. **Equity Value (with $\text{Net Debt} = \text{Total Debt} - \text{Cash}$):**
>    $$
>    \text{Equity Value} = \text{EV} - \text{Total Debt} - \text{Preferred Stock} + \text{Cash} = \text{EV} - \text{Net Debt} - \text{Preferred Stock}
>    $$
> 3. **Intrinsic Value per Share and Upside / Gap (relative to market price $P_{\text{mkt}}$, using diluted shares if options/convertibles exist):**
>    $$
>    \text{Intrinsic Value per Share} = \frac{\text{Equity Value}}{\text{Shares Outstanding}}, \qquad \text{Upside / Gap} = \frac{\text{Intrinsic Value per Share}}{P_{\text{mkt}}} - 1
>    $$

For example, an intrinsic equity value of $\text{Rs. } 1{,}200$ against $P_{\text{mkt}} = \text{Rs. } 1{,}000$ indicates $+20\%$ upside. Under the **direct $\text{FCFE}$ path** (stable leverage), discounting $\text{FCFE}$ at $k_e$ yields Equity Value directly without a Net Debt adjustment:

$$
\text{Equity Value} = \sum_{t=1}^{N} \frac{\text{FCFE}_t}{(1 + k_e)^t} + \frac{\text{FCFE}_N (1 + g) / (k_e - g)}{(1 + k_e)^N}
$$

> [!warning] Market Price vs. Intrinsic Value and the Earnings Quality Trap
> 1. **No Guaranteed Convergence Timeline:** Market prices reflect supply and demand; a stock modeled at $\text{Rs. } 1{,}200$ can trade at $\text{Rs. } 1{,}000$ indefinitely if the market rejects the analyst's growth or margin assumptions.
> 2. **Free Cash Flow vs. Reported $\text{PAT}$:** Accounting profit can be inflated by one-time "other income" (often ahead of **IPOs**) or outright fraud (e.g., **Satyam** in 2007–2008). Grounding valuation in normalized free cash flows mitigates earnings-manipulation risk.

## Worked Example: Completing NovaTech's Valuation and Growth Sensitivity

> [!example] Example: NovaTech Terminal Value, Per-Share Valuation, and Growth Sensitivity
> Continuing from NovaTech's forecast and $\text{WACC} = 12.7\%$:
> - Explicit 5-year $\text{PV}(\text{FCFF}) = \text{Rs. } 3{,}565.5\text{ crore}$ ($\approx \text{Rs. } 3{,}565\text{ crore}$)
> - FY2030 $\text{FCFF} = \text{Rs. } 1{,}233.83\text{ crore}$ ($\approx \text{Rs. } 1{,}234\text{ crore}$); FY2030 $\text{EBITDA} = \text{Rs. } 2{,}552.75\text{ crore}$ ($\approx \text{Rs. } 2{,}553\text{ crore}$)
> - Year-5 discount factor $\text{DF}_5 = 1 / (1.127)^5 = 0.550023$ ($\approx 0.5500$)
> - Total Debt $= \text{Rs. } 2{,}000\text{ crore}$; Cash $= \text{Rs. } 400\text{ crore}$; Shares outstanding $= 50\text{ crore}$; Current market price $= \text{Rs. } 160$
>
> 1. Compute Terminal Value, $\text{PV}(\text{TV})$, Terminal Value's share of $\text{EV}$, Enterprise Value, Equity Value, and Intrinsic Value per Share under the **Gordon Growth Model** assuming $g = 5.0\%$.
> 2. Recompute Terminal Value and Intrinsic Value per Share under the **Exit Multiple Method** using a market multiple of $6.0\times$ FY2030 $\text{EBITDA}$, and calculate the implied $\text{EV}/\text{EBITDA}$ multiple of the Gordon Growth Terminal Value.
> 3. Examine how NovaTech's intrinsic value per share responds as $g$ varies across $3\%, 5\%$, and $10\%$, and interpret the resulting valuation verdict relative to the $\text{Rs. } 160$ market price (and peer $\text{P/E}$ multiple indication of $\text{Rs. } 228$).

**Solution:**
**1. Gordon Growth Valuation ($g = 5.0\%$):**
$$
\text{FCFF}_{2031} = 1{,}233.83 \times 1.05 = \text{Rs. } 1{,}295.52\text{ crore} \approx \text{Rs. } 1{,}296\text{ crore}
$$
$$
\text{TV}_{5,\text{Gordon}} = \frac{1{,}295.52}{0.127 - 0.050} = \frac{1{,}295.52}{0.077} = \text{Rs. } 16{,}824.97\text{ crore} \approx \text{Rs. } 16{,}825\text{ crore}
$$
$$
\text{PV}(\text{TV}_{\text{Gordon}}) = 16{,}824.97 \times 0.550023 = \text{Rs. } 9{,}254.1\text{ crore} \approx \text{Rs. } 9{,}254\text{ crore}
$$
$$
\text{EV} = 3{,}565.5 + 9{,}254.1 = \text{Rs. } 12{,}819.6\text{ crore} \approx \text{Rs. } 12{,}820\text{ crore}
$$
Terminal Value share of $\text{EV}$: $\frac{9{,}254.1}{12{,}819.6} = \mathbf{72.2\%}$ (leaving **$27.8\%$** from the explicit 5-year horizon). With $\text{Net Debt} = 2{,}000 - 400 = \text{Rs. } 1{,}600\text{ crore}$:
$$
\text{Equity Value} = 12{,}819.6 - 1{,}600.0 = \text{Rs. } 11{,}219.6\text{ crore} \approx \text{Rs. } 11{,}220\text{ crore}
$$
$$
\text{Intrinsic Value per Share}_{\text{Gordon}} = \frac{11{,}219.6}{50} = \text{Rs. } 224.39 \approx \text{Rs. } 224
$$
Implied upside vs. $\text{Rs. } 160$: $\frac{224.39}{160} - 1 = \mathbf{+40.2\%}$ ($\approx +40\%$).

**2. Exit Multiple Cross-Check ($6.0\times$ FY2030 $\text{EBITDA}$):**
$$
\text{TV}_{5,\text{Exit}} = 2{,}552.75 \times 6.0 = \text{Rs. } 15{,}316.5\text{ crore} \approx \text{Rs. } 15{,}317\text{ crore}
$$
Discounting by $0.550023$ gives $\text{PV}(\text{TV}_{\text{Exit}}) = \text{Rs. } 8{,}424.4\text{ crore}$ ($\text{Rs. } 8{,}434\text{ crore}$ with intermediate rounding). Adding $\text{Rs. } 3{,}565.5\text{ crore}$ yields $\text{EV} = \text{Rs. } 11{,}989.9\text{ crore}$, $\text{Equity Value} = 11{,}989.9 - 1{,}600.0 = \text{Rs. } 10{,}389.9\text{ crore}$, and:
$$
\text{Intrinsic Value per Share}_{\text{Exit}} = \frac{10{,}389.9}{50} = \text{Rs. } 207.80 \approx \text{Rs. } 208
$$
Implied exit multiple of Gordon Growth $\text{TV}_5$:
$$
\text{Implied EV/EBITDA} = \frac{16{,}825}{2{,}553} = 6.59\times \approx 6.6\times
$$
$6.6\times$ aligns closely with the $6.0\times$ market benchmark, validating $g = 5.0\%$.

**3. Growth Sensitivity ($g$) and Valuation Verdict ($\text{WACC} = 12.7\%$):**

| Perpetual Growth Rate ($g$) | Spread ($\text{WACC} - g$) | $\text{TV}_5$ (Rs. crore) | $\text{PV}(\text{TV})$ (Rs. crore) | $\text{TV}$ Share of $\text{EV}$ | Intrinsic Value / Share (Rs.) |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **$3.0\%$** | $9.7\%$ | $13{,}102$ | $7{,}206$ | $66.9\%$ | **$183.4 \approx 183$** |
| **$4.0\%$** | $8.7\%$ | $14{,}749$ | $8{,}112$ | $69.5\%$ | **$201.6 \approx 202$** |
| **$5.0\%$ (Base)** | $7.7\%$ | $16{,}825$ | $9{,}254$ | $72.2\%$ | **$224.4 \approx 224$** |
| **$6.0\%$** | $6.7\%$ | $19{,}520$ | $10{,}737$ | $75.1\%$ | **$254.0 \approx 254$** |
| **$7.0\%$** | $5.7\%$ | $23{,}161$ | $12{,}739$ | $78.1\%$ | **$294.1 \approx 294$** |
| **$10.0\%$ (Unrealistic)** | $2.7\%$ | $50{,}267$ | $27{,}648$ | $88.6\%$ | **$592.3 \approx 592$** |

Because $\text{TV}_5$ is convex in $g$, each $+1\text{ pp}$ step adds progressively more per share ($+\text{Rs. } 18$, $+\text{Rs. } 23$, $+\text{Rs. } 30$, $+\text{Rs. } 40$), exploding to $\text{Rs. } 592$ at an unrealistic $g = 10\%$.

**Valuation Verdict:** Across Gordon Growth ($\text{Rs. } 224$), Exit Multiple ($\text{Rs. } 208$), and peer $\text{P/E}$ ($\text{Rs. } 228$), estimates sit $30\%\text{--}40\%$ above $\text{Rs. } 160$. However, the Section 8.2 $\text{ROIC}$ audit showed the forecast embeds a $5\text{ pp}$ rise in $\text{ROIC}$ ($20\% \to 25\%$); removing that efficiency gain pulls intrinsic value back toward $\text{Rs. } 160$, isolating the market's core debate over NovaTech's capital efficiency. $\blacksquare$

We now operationalize this entire DCF engine into a dynamic, auditable Excel architecture (`8.5`).

---

# 8.5 Experiential Learning Lab: NovaTech DCF Spreadsheet Architecture

In the Week 8 Experiential Learning Lab (`AFA1_Week8_Lab_Data.xlsx`), the NovaTech DCF is implemented as a dynamic spreadsheet engine centered on three principles: market-weighted $\text{WACC}$, present value of future $\text{FCFF}$, and sensitivity to perpetual growth $g$.

## Workbook Structure, Design Conventions, and Modeling Discipline

The workbook isolates raw data from calculation schedules across three sheets:
- **`ReadMe`:** Case parameters (Rs. crore, FY2025 base, FY2026–FY2030 explicit horizon), sheet roadmap, color legend, and conventions.
- **`NovaTech Data`:** Fixed market inputs ($\text{Rs. } 160$ price, $50\text{ cr}$ shares, $\text{Rs. } 2{,}000\text{ cr}$ debt, $\text{Rs. } 400\text{ cr}$ cash, $\text{Rs. } 200\text{ cr}$ interest, $t = 25\%$, $R_f = 7\%$, $\beta = 1.4$, $\text{ERP} = 5\%$) and Section 8.2's five-year $\text{FCFF}$ and $\text{EBITDA}$ projections (read-only).
- **`Value`:** Active modeling canvas for Parts A, B, C, and the Optional Stretch.

**Modeling Standards:**
1. **Color-Coding Convention:** **Yellow** cells = user formulas; **Blue** cells = pre-built reference formulas (`B7` for $k_e$, `B18` for FY2026 discount factor, `B19` for FY2026 PV); single **Orange** cell (`B4` on `Value`) = sole editable sensitivity input ($g$, initialized at $5.0\%$). No hardcoded formula outputs.
2. **Absolute Cell Referencing:** Anchor scalar parameters (`$B$12` for $\text{WACC}$, `$B$11` for $t$) with `$` before dragging formulas across columns `B`–`F` (FY2026–FY2030).
3. **Financial Conventions:** Year-end cash flows ($\text{DF}_t = 1/(1 + \text{WACC})^t$); market-value $\text{WACC}$ weights; $\text{Equity Value} = \text{EV} - \text{Total Debt} + \text{Cash}$.

## Lab Workflow: Parts A, B, C, and the Exit Multiple Stretch

- **Part A — Discount Rate ($\text{WACC}$):** Links to `NovaTech Data` for $k_e = 14.0\%$ (`B7`), $k_d = 10.0\%$, $k_{d,\text{after-tax}} = 7.5\%$, $w_e = 80.0\%$, $w_d = 1 - w_e = 20.0\%$, and $\text{WACC} = 12.7\%$ (`B12`).
- **Part B — Cash Flows to Value per Share:** Links FY2026–FY2030 $\text{FCFF}$ (`B`–`F`), computes $\text{DF}_t$ and annual PVs summing to explicit 5-year PV (**$\text{Rs. } 3{,}565\text{ crore}$**); computes $\text{FCFF}_{2031} = \text{FCFF}_{2030}(1+g)$, $\text{TV}_5 = \text{FCFF}_{2031}/(\text{WACC}-g)$, $\text{PV}(\text{TV}) = \text{TV}_5 \times \text{DF}_5$, $\text{EV}$ (**$\text{Rs. } 12{,}820\text{ crore}$**), Equity Value, Intrinsic Value per Share (**$\text{Rs. } 224.4$**), gap vs. $\text{Rs. } 160$ (**$+40.2\%$**), and $\text{TV}$ share of $\text{EV}$ (**$72.2\%$**).
- **Part C — One-Way Growth Sensitivity Test:** Sweeps orange cell `B4` across $g \in \{3\%, 4\%, 5\%, 6\%, 7\%\}$ (recording per-share value and $\text{TV}$ share of $\text{EV}$ before resetting `B4` to $5.0\%$). A **one-way sensitivity test** varies one input ceteris paribus—distinct from **scenario analysis** (coherent multi-variable regimes) and **Monte Carlo simulation** (random joint sampling). A $\pm 1\text{ pp}$ shift in $g$ moves value by $\text{Rs. } 18\text{--}\text{Rs. } 40$/share, demonstrating that DCF outputs are ranges anchored in terminal assumptions rather than exact point truths.
- **Optional Stretch — Exit Multiple Check:** Replaces Gordon Growth with $\text{TV}_5 = \text{EBITDA}_{2030} \times 6.0$, discounts by $\text{DF}_5$, adds explicit 5-year PV, subtracts Net Debt, and divides by $50\text{ cr}$ shares to verify **$\text{Rs. } 208$/share**.

> [!summary] Week 8 Synthesis: The Complete DCF Engine
> 1. **Cash Flow Selection & Reconciliation:** Verify $\text{FCFF}$ via Route 1 ($\text{EBIT}$) and Route 2 ($\text{CFO}$), bridge to $\text{FCFE}$, and use $\text{FCFF}$ when leverage shifts.
> 2. **Normalisation & Audit:** Strip one-off baseline spikes, project via five drivers with growth decay, and audit implied $\text{ROIC}$ via $g \approx \text{RR} \times \text{ROIC}$.
> 3. **Matched Discounting:** Pair $\text{FCFF}$ with market-weighted $\text{WACC}$ (or $\text{FCFE}$ with CAPM $k_e$).
> 4. **Terminal Value & Triangulation:** Step $\text{FCFF}_N$ to $N+1$, cap $g \le g_{\text{nominal GDP}}$, discount $\text{TV}_N$ by $\text{DF}_N$, cross-check via implied $\text{EV}/\text{EBITDA}$, and reconcile intrinsic range against market skepticism.

Because $72.2\%$ of NovaTech's Enterprise Value rests on terminal assumptions, **Week 9 (Relative Valuation and Dividend Discount Models)** triangulates this firm-level DCF against equity-level dividend models ($\text{DDM}$ / $\text{FCFE}$) and peer multiples ($\text{P/E}$, $\text{P/B}$, $\text{EV}/\text{EBITDA}$, $\text{EV}/\text{Sales}$); **Week 10** subsequently upgrades standalone percentage-of-revenue driver forecasts into cash flows derived dynamically from an integrated three-statement financial model.

---

# Skeleton Index

## 8.1 Foundations of Valuation and Cash Flow Selection (FCFF vs. FCFE)

### The Valuation Landscape: Three Core Approaches
**Core Valuation Frameworks**
- Contrast intrinsic valuation, relative valuation (multiples), and asset-based (liquidation) valuation in terms of their economic question, mechanics, and primary use cases.
- Distinguish Discounted Cash Flow (DCF) models from Dividend Discount Models (DDM) within intrinsic valuation.
- Explain why DCF serves as the analytical benchmark despite forward-looking uncertainty.

### Financial Statement Foundations and Cash Flow Mechanics
**Interlocking Financial Statements, Overloaded Accounting Terms, and Working Capital**
- Trace the income statement from Revenue down to Earnings After Tax ($\text{EAT}$ / $\text{PAT}$), defining gross profit, $\text{EBITDA}$, $\text{EBIT}$, and $\text{EBT}$.
- Distinguish depreciation, intangible amortization, and loan amortization, and define balance-sheet **goodwill**.
- Outline balance-sheet asset and claim classifications, the three cash flow statement buckets ($\text{CFO}$, $\text{CFI}$, $\text{CFF}$), and the distinct meanings of capital, working capital, and $\text{CapEx}$.
- State how passive treasury investments of idle cash are treated in free cash flow calculations.
- Explain the accrual-accounting mechanism by which $\Delta\text{NWC}$ absorbs or releases cash.
- **Worked Example — Working Capital Movements and Cash Impact:** Suppose a company's accounts receivable rise from $\text{Rs. } 10\text{ crore}$ to $\text{Rs. } 12\text{ crore}$ during the year, while its trade payables to vendors rise from $\text{Rs. } 8\text{ crore}$ to $\text{Rs. } 10\text{ crore}$. Determine the cash flow impact of each movement independently.

### Free Cash Flow to the Firm (FCFF) vs. Free Cash Flow to Equity (FCFE)
**Unlevered vs. Levered Cash Flows, Calculation Routes, and Capital Structure Independence**
- Distinguish unlevered vs. levered cash flows and define **$\text{FCFF}$** and **$\text{FCFE}$**.
- Derive $\text{FCFF}$ via Route 1 (from $\text{EBIT}$) and Route 2 (from $\text{CFO}$, including the IFRS financing-interest variant), explaining each term and why running both routes provides an audit check.
- Derive the bridge converting $\text{FCFF}$ to $\text{FCFE}$, explaining the **interest tax shield**, **net borrowing**, and preferred stock adjustments.
- Explain how capital structure changes affect $\text{FCFF}$ vs. $\text{FCFE}$, and distinguish going-concern $\text{FCFF}$ from liquidation claim priority.

### The Cash Flow–Discount Rate Matching Rule and Metric Selection
**Matching Principle, Overloaded Discount Rates, Pitfalls, and Context Selection**
- State the cash flow–discount rate matching rule for firm-level and equity-level paths, and contrast the meaning of "discount rate" across firm DCF, equity DCF/DDM, and Week 6 risk-neutral lattices.
- Analyze the directional valuation distortion caused by (a) discounting $\text{FCFF}$ at $k_e$ and (b) discounting $\text{FCFE}$ at $\text{WACC}$.
- Compare corporate contexts favoring $\text{FCFF}$ vs. $\text{FCFE}$ (including M&A, private equity, LBOs, and mature utilities).
- Explain how positive net borrowing can mask operational deterioration in $\text{FCFE}$.

### Worked Example: NovaTech FY2025 FCFF and FCFE Reconciliation
- **Worked Example — Computing and Reconciling NovaTech's FY2025 $\text{FCFF}$ and $\text{FCFE}$:** For FY2025, NovaTech Ltd. reports $\text{EBIT} = 1{,}280$ (on revenue of $8{,}000$), $t = 25\%$, $\text{D\&A} = 320$, $\text{CapEx} = 460$, $\Delta\text{NWC} = 500$, $\text{CFO} = 630$, gross interest expense $= 200$, and net borrowing $= 250$ (all in Rs. crore). (1) Calculate FY2025 $\text{FCFF}$ via Route 1 and verify via Route 2. (2) Derive FY2025 $\text{FCFE}$ from $\text{FCFF}$ and explain why $\text{FCFE}$ exceeds $\text{FCFF}$ despite the $23\%$ $\text{FCFF}$ decline from FY2024's $\text{Rs. } 414\text{ crore}$ (and FY2024 $\text{FCFE}$ of $\text{Rs. } 484\text{ crore}$).

## 8.2 Building and Validating a Five-Year Free Cash Flow Forecast

### Normalising the Historical Baseline
**Removing One-Off Distortions**
- Explain why extrapolating directly from an unadjusted historical $\text{FCFF}$ corrupts valuation, and define **baseline normalisation**.

### The Five Core Operating Drivers and Forecast Pipeline
**Explicit Forecast Horizon and Driver-Based Mechanics**
- Distinguish between the **explicit forecast horizon** and the **steady-state fade**.
- List the five operating drivers of a multi-year $\text{FCFF}$ forecast, explaining **revenue growth decay**, **margin normalization** (and the overloaded term *margin*), effective tax rate, and working-capital intensity.
- Analyze how $\text{CapEx}$ vs. $\text{D\&A}$ governs the fixed-asset base and why a mature firm cannot perpetually run $\text{CapEx} < \text{D\&A}$.
- **Worked Example — Constructing NovaTech's Five-Year $\text{FCFF}$ Forecast (FY2026–FY2030):** Using NovaTech's FY2025 base figures ($\text{Revenue} = \text{Rs. } 8{,}000\text{ crore}$, $\text{NWC} = \text{Rs. } 900\text{ crore}$) and the five operating drivers (revenue growth of $11\%, 11\%, 10\%, 9\%, 8\%$ across FY2026–FY2030; $\text{EBIT}$ margin $16.0\%$; tax rate $25.0\%$; $\text{D\&A}$ $4.0\%$ of revenue; $\text{CapEx}$ $5.5\%$ of revenue; $\text{NWC}$ $11.25\%$ of revenue): (1) Walk through every line item of the FY2026 $\text{FCFF}$ calculation. (2) Construct the complete five-year forecast matrix (including $\text{EBITDA}$) from FY2026 to FY2030 and explain why absolute $\text{FCFF}$ evolves as it does despite decelerating percentage revenue growth.

### Auditing Forecast Realism: ROIC and the Fundamental Growth Rule
**Sanity Checks, Overloaded Growth Rates, Paradoxes, and Remedies**
- State the Reinvestment Rate formula and the **Fundamental Growth Rule** linking $g$, reinvestment rate, and $\text{ROIC}$.
- Distinguish explicit near-term operating growth rates from perpetual steady-state growth ($g$).
- Explain how the Fundamental Growth Rule diagnoses hidden economic contradictions between reinvestment rates, projected growth, and implied incremental $\text{ROIC}$.
- State the four remedies when a forecast fails the $\text{ROIC}$ sanity check, distinguishing **digital operating leverage** from financial leverage.
- Outline the six-step forecasting pipeline and the five-point pre-submission audit checklist.

## 8.3 Cost of Capital Estimation and Risk-Adjusted Discounting

### Opportunity Cost, Risk, and the Time Value of Money
**Economic Meaning of the Discount Rate**
- Frame discounting in terms of **opportunity cost** and equivalent-risk alternatives.
- State the year-end period-$t$ discount factor formula and distinguish internal accounting return ($\text{ROIC}$) from external market-required return ($\text{WACC}$, $k_e$).

### Estimating Component Costs of Capital
**CAPM, Systematic vs. Idiosyncratic Risk, Debt, and Preferred Stock**
- State the **CAPM** formula for $k_e$ and define $R_f$, $\text{ERP}$, and $\beta$ (including its OLS statistical definition).
- Distinguish **systematic risk** from **idiosyncratic risk**, and explain which CAPM prices and why.
- State the formulas for pre-tax and after-tax cost of debt, explaining credit spreads and the interest tax shield.
- Contrast **cost of preferred stock ($k_p$)** with cost of debt regarding tax deductibility.

### Weighted Average Cost of Capital (WACC)
**Formula and Market-Value vs. Book-Value Weighting Discipline**
- State the $\text{WACC}$ formula for two-source (equity and debt) and three-source (equity, debt, preferred stock) capital structures.
- Explain why $\text{WACC}$ strictly requires current **market-value weights**, and determine the directional error in $\text{WACC}$ and enterprise value if lower book-value equity is used instead.

### Worked Examples: WACC Estimation and Explicit-Period Discounting
- **Worked Example — Three-Source $\text{WACC}$ (Equity, Debt, and Preferred Stock):** A company is financed with $50\%$ equity, $40\%$ debt, and $10\%$ preferred stock (by market value), with $k_e = 12\%$, $k_d = 10\%$, $k_p = 8\%$, and corporate tax rate $t = 30\%$. Calculate $\text{WACC}$.
- **Worked Example — NovaTech's $\text{WACC}$ and Present Value of Explicit-Period $\text{FCFF}$:** NovaTech Ltd. has end-FY2025 share price $= \text{Rs. } 160$, shares outstanding $= 50\text{ crore}$, total debt $= \text{Rs. } 2{,}000\text{ crore}$ (long-term $\text{Rs. } 1{,}600\text{ crore}$ + short-term $\text{Rs. } 400\text{ crore}$), FY2025 interest expense $= \text{Rs. } 200\text{ crore}$, $t = 25\%$, $R_f = 7.0\%$, $\beta = 1.4$, $\text{ERP} = 5.0\%$, and year-end projected $\text{FCFF}$ (Rs. crore) of $833.4$ (FY2026), $925.1$ (FY2027), $1{,}027.6$ (FY2028), $1{,}131.1$ (FY2029), and $1{,}233.8$ (FY2030). (1) Calculate $k_e$, after-tax $k_d$, market-value weights, and $\text{WACC}$. (2) Discount the five-year explicit $\text{FCFF}$ stream to end-FY2025 and explain why annual PVs evolve as they do relative to nominal cash flows. (3) Analyze the directional valuation error of substituting lower book equity for market equity.

## 8.4 Terminal Value Estimation and Enterprise-to-Equity Valuation

### The Terminal Value Paradox and Steady-State Assumptions
**Post-Horizon Going-Concern Value and Steady State**
- Explain why **Terminal Value** is required for going-concern firms and describe its dominant weight paradox in DCF valuations.
- State the four steady-state operational conditions assumed at the end of the explicit forecast horizon.

### Perpetuity Foundations: From Dividend Discount Model to Gordon Growth
**Geometric Series Derivation, Discounting, and Common Errors**
- Explain how the perpetuity principle resolves the terminal price regress in a finite-horizon DDM, contrasting zero-growth preferred perpetuities with growing perpetuities.
- Derive the **Gordon Growth Terminal Value** formula at year $N$ from a geometric series, state the mathematical convergence condition on $g$ and $\text{WACC}$, and write the present-value discounting step to $t = 0$.
- Identify the two classic mechanical mistakes in Gordon Growth Terminal Value and their directional impact on Enterprise Value.

### Setting Long-Run Growth ($g$) and the Exit Multiple Cross-Check
**Economic Ceiling on $g$ and Market Cross-Checking**
- State the economic upper bound on perpetual $g$ and explain why high near-term industry growth (e.g., emerging-market passenger vehicles) cannot be extrapolated into perpetuity.
- Define **Exit Multiple Terminal Value** and the **Implied Exit Multiple**, and evaluate the conceptual hazard of relying solely on exit multiples inside an intrinsic DCF.

### The Valuation Bridge: Enterprise Value, Equity Value, and Direct FCFE Valuation
**Capital Bridge Mechanics, Direct Equity DCF, and Market Realities**
- Derive the **Enterprise-to-Equity Valuation Bridge** from explicit $\text{FCFF}$ and Terminal Value to Enterprise Value, Equity Value (accounting for debt, preferred stock, minority interest, and cash), Intrinsic Value per Share, and percentage upside/gap.
- State the direct **$\text{FCFE}$** Equity Value formula and explain why no Net Debt bridge adjustment follows.
- Explain why market prices may remain detached from DCF intrinsic value and why normalized free cash flow mitigates accounting manipulation risks compared to headline $\text{PAT}$.

### Worked Example: Completing NovaTech's Valuation and Growth Sensitivity
- **Worked Example — NovaTech Terminal Value, Per-Share Valuation, and Growth Sensitivity:** Continuing from NovaTech's forecast and $\text{WACC} = 12.7\%$, with explicit 5-year $\text{PV}(\text{FCFF}) = \text{Rs. } 3{,}565.5\text{ crore}$, FY2030 $\text{FCFF} = \text{Rs. } 1{,}233.83\text{ crore}$, FY2030 $\text{EBITDA} = \text{Rs. } 2{,}552.75\text{ crore}$, $\text{DF}_5 = 1/(1.127)^5 = 0.550023$, total debt $= \text{Rs. } 2{,}000\text{ crore}$, cash $= \text{Rs. } 400\text{ crore}$, shares outstanding $= 50\text{ crore}$, and current market price $= \text{Rs. } 160$: (1) Compute Terminal Value, $\text{PV}(\text{TV})$, Terminal Value's share of $\text{EV}$, Enterprise Value, Equity Value, and Intrinsic Value per Share under the Gordon Growth Model assuming $g = 5.0\%$. (2) Recompute Terminal Value and Intrinsic Value per Share under the Exit Multiple Method using $6.0\times$ FY2030 $\text{EBITDA}$, and calculate the implied $\text{EV}/\text{EBITDA}$ multiple of the Gordon Growth Terminal Value. (3) Examine how intrinsic value per share varies across $g \in \{3\%, 4\%, 5\%, 6\%, 7\%, 10\%\}$, and interpret the verdict relative to $\text{Rs. } 160$ and peer $\text{P/E}$ ($\text{Rs. } 228$).

## 8.5 Experiential Learning Lab: NovaTech DCF Spreadsheet Architecture

### Workbook Structure, Design Conventions, and Modeling Discipline
**Spreadsheet Architecture and Modeling Standards**
- Describe the three-sheet architecture of `AFA1_Week8_Lab_Data.xlsx` (`ReadMe`, `NovaTech Data`, `Value`).
- State the color-coding convention, `$` absolute cell-referencing standard, year-end timing convention, market-value weighting convention, and Enterprise-to-Equity bridge convention.

### Lab Workflow: Parts A, B, C, and the Exit Multiple Stretch
**End-to-End Lab Methodology, Sensitivity vs. Scenario/Simulation, and Cross-Checking**
- Outline the four stages of the `Value` sheet (Part A, Part B, Part C, Optional Stretch) and summarize the insight from Part C's growth sensitivity sweep.
- Distinguish a one-way sensitivity test from scenario analysis and Monte Carlo simulation, and explain how heavy DCF dependence on terminal assumptions motivates triangulation in Week 9 (`DDM`/`FCFE` and peer multiples) and integrated three-statement modeling in Week 10.
