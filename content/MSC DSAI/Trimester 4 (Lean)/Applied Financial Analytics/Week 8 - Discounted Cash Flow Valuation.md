> [!info] Beginner-Friendly Lean Notes
> **What This Week Answers:** How do we assemble a full, step-by-step **Discounted Cash Flow (DCF)** valuation for an entire company—from picking the right cash flow and building WACC, to valuing life after Year 5 and landing on a fair share price?
> **Read Time:** ~10 min | **Full Detailed Notes:** [Open Original Note](<../../Trimester 4/Applied Financial Analytics/Week 8 - Discounted Cash Flow Valuation.md>)
> *(Currency key: **₹** = Indian Rupees; 1 lakh = 100,000; 1 crore = 100 lakh = 10 million.)*

# The Big Picture: Building a Full DCF Engine for NovaTech Ltd

Week 7 gave us the raw ingredients; **Week 8 puts them together into a live 5-year DCF valuation** of **NovaTech Ltd** (currently trading at **₹160/share**) to decide whether the market is underpricing it—or spotting a hidden catch!

```mermaid
flowchart LR
    A["8.1 Pick & Verify Cash Flow<br/>(FCFF vs. FCFE)"] --> B["8.2 Normalize & Forecast<br/>(5-Yr FCFF + ROIC Audit)"]
    B --> C["8.3 Build Discount Rate<br/>(CAPM + Debt = WACC 12.7%)"]
    C --> D["8.4 Add Terminal Value<br/>(Gordon Growth + Exit Check)"]
    D --> E["Reverse EV Bridge<br/>(EV - Net Debt / Shares = ₹224)"]
```

Every cash-producing asset—a factory, a **bond** (paying scheduled interest **coupons** + returning **principal** at maturity), or a stock—is worth the present value of its future cash flows. Among the three valuation families—**Intrinsic** (DCF and **DDM** [Dividend Discount Model]), **Relative** (peer multiples like `EV/EBITDA` or `P/PAT`), and **Asset-Based / Liquidation** (auctioning assets in bankruptcy like **Kingfisher Airlines**)—**DCF** is our core anchor because every single assumption sits out in the open to be audited.

---

# 8.1 Financial Statements & Picking Cash Flows (FCFF vs. FCFE)

## Quick Refresher: From Accounting Reports to Real Cash
- **Income Statement:** `Revenue` $-$ **COGS** (direct making cost) $=$ **Gross Profit** $-$ **SG&A** (indirect admin/selling costs) $=$ **EBITDA** $-$ **D&A** (Depreciation & Amortization) $=$ **EBIT** (operating profit) $-$ `Interest` $=$ **EBT** $-$ `Tax` $=$ **EAT / PAT / Net Income**.
  - *Watch overloaded words:* **Depreciation** (non-cash spread of *physical* machine cost) and **intangible amortization** (non-cash spread of patents/licenses) spend zero cash today—unlike **loan amortization** (actual cash repayment of debt principal!). And balance-sheet **goodwill** is purely the extra price paid above net asset value when buying another firm (e.g., paying ₹500 cr for ₹350 cr of assets records ₹150 cr goodwill).
- **Cash Flow Statement:** **CFO** (operations), **CFI** (investing: productive **CapEx** plus passive treasury investments), and **CFF** (financing: loans, equity, dividends). *(Exclude idle treasury cash parked in fixed deposits/securities—like Maruti Suzuki's liquid reserves—from free cash flow!)*
- **Working Capital ($\Delta\text{NWC}$) Cash Rule:** Operating **NWC** $=$ `(Receivables + Inventory)` $-$ `(Trade Payables + Accrued Expenses)` (no cash, no short-term debt!). *Quick example:* If customer receivables jump **+₹2 cr**, customers owe more cash $\implies$ **−₹2 cr cash outflow**; if supplier payables jump **+₹2 cr**, we delayed paying vendors $\implies$ **+₹2 cr cash inflow**. So rising NWC ($\Delta\text{NWC} > 0$) **consumes cash**!

## Unlevered (FCFF) vs. Levered (FCFE) — and the Two-Route Audit Check
- **FCFF (Free Cash Flow to the Firm — *Unlevered*):** Operating cash available to **ALL capital providers** (lenders, **preferred stockholders** [hybrid fixed-dividend shares], and common owners) *before* debt payments. Completely independent of debt/equity mix!
- **FCFE (Free Cash Flow to Equity — *Levered*):** Leftover cash for **common shareholders ONLY** *after* after-tax interest and **net borrowing** ($\text{New Debt} - \text{Debt Repaid}$).

$$
\begin{aligned}
\text{FCFF (Route 1, from EBIT)} &= \text{EBIT}(1 - t) + \text{D\&A} - \text{CapEx} - \Delta\text{NWC} \\
\text{FCFF (Route 2, from CFO)} &= \text{CFO} + \text{Interest}(1 - t) - \text{CapEx} \qquad \text{(if interest is in CFO; under IFRS CFF: } \text{CFO} - \text{CapEx}\text{)} \\
\text{FCFE (Bridge from FCFF)} &= \text{FCFF} - \text{Interest}(1 - t) + \text{Net Borrowing}
\end{aligned}
$$
*(Remember the **interest tax shield**: because interest is tax-deductible, ₹200 cr interest at $25\%$ tax saves ₹50 cr tax, costing only **₹150 cr** net! Running Route 1 AND Route 2 acts as an instant math check.)*

**NovaTech FY2025 Reconciliation** *(EBIT ₹1,280 cr, $t=25\%$, D&A ₹320 cr, CapEx ₹460 cr, $\Delta\text{NWC}$ ₹500 cr, CFO ₹630 cr, Interest ₹200 cr, Net Borrowing ₹250 cr)*:
- **Route 1:** $\text{NOPAT } 960 + 320 - 460 - 500 = \mathbf{₹320\text{ cr}}$.
- **Route 2:** $\text{CFO } 630 + 200(0.75) - 460 = 630 + 150 - 460 = \mathbf{₹320\text{ cr}}$ *(exact match!)*.
- **FCFE:** $320 - 150 + 250 = \mathbf{₹420\text{ cr}}$.

> [!warning] Two Critical Cash-Flow Traps!
> 1. **Don't Be Fooled by a Bigger FCFE!** NovaTech's FCFF *fell $23\%$* (₹414 cr $\to$ ₹320 cr) due to the ₹500 cr NWC spike, yet FCFE hit **₹420 cr** strictly because NovaTech borrowed ₹250 cr of fresh debt! Always check **FCFF** first to see true operating health!
> 2. **The Cash Flow–Discount Rate Matching Rule:**
>    - Discount **FCFF** at **WACC** $\to$ **EV** $\to$ minus Net Debt $\to$ Equity Value *(best for changing debt, M&A, PE/LBOs, NovaTech)*.
>    - Discount **FCFE** at **Cost of Equity ($k_e$)** $\to$ **Equity Value directly** *(best for mature stable-debt utilities)*.
>    - *Fatal mismatch proof:* ₹1,000 cr perpetual FCFF at $12.7\%$ WACC = **₹7,874 cr**. Wrongly using $k_e = 14\%$ gives **₹7,143 cr**—undervaluing the firm by **>₹730 cr**! Conversely, using WACC on FCFE *overvalues* equity! *(Note: in a healthy going concern, FCFF pools all funders together; liquidation priority only governs bankruptcy.)*

---

# 8.2 Normalizing the Baseline & Building a 5-Year FCFF Forecast

## Step 1: Normalize the Distorted Base Year
FY2025's ₹320 cr FCFF was artificially crushed by a one-time ₹500 cr NWC spike. **Baseline normalisation** strips out that anomaly, placing recurring FY2025 FCFF near **₹730 cr**—so projecting **₹833 cr** for FY2026 makes clean economic sense!

## Step 2: Project Five Years (Explicit Horizon) Using Five Core Drivers
From FY2025 base (`Revenue ₹8,000 cr`, `NWC ₹900 cr`), NovaTech models five realistic drivers:
1. **Revenue Growth Decay** *(growth slows as markets mature)*: **$11\%, 11\%, 10\%, 9\%, 8\%$** (FY2026–FY2030).
2. **EBIT Margin Normalization:** Flat **$16.0\%$** of sales (no wishful endless margin expansion!).
3. **Effective Tax Rate ($t$):** Flat **$25.0\%$** (actual cash tax paid, matching FY2025's $270/1{,}080$).
4. **Fixed Asset Reinvestment:** $\text{D\&A} = 4.0\%$ of sales; $\text{CapEx} = 5.5\%$ (positive Net CapEx $= 1.5\%$ of sales, ₹812 cr total, expands capacity). *Rule:* At maturity, **CapEx converges toward D&A**—you can never run $\text{CapEx} < \text{D\&A}$ forever or your factories shrink to zero!
5. **Working Capital Intensity:** Ending $\text{NWC} = 11.25\%$ of revenue ($\Delta\text{NWC}_t = \text{NWC}_t - \text{NWC}_{t-1}$).

**FY2026 Step-by-Step:** Revenue $8{,}000 \times 1.11 = ₹8{,}880\text{ cr}$ $\to$ EBIT $16\% = ₹1{,}420.8\text{ cr}$ $\to$ NOPAT $(1-0.25) = ₹1{,}065.6\text{ cr}$ $+$ D&A ($355.2$) $-$ CapEx ($488.4$) $-$ $\Delta\text{NWC}$ ($999.0 - 900.0 = 99.0$) $= \mathbf{₹833.4\text{ cr}}$!

| Line Item (₹ crore) | FY2025 (Actual) | FY2026 | FY2027 | FY2028 | FY2029 | FY2030 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Revenue** *(growth $11\% \to 8\%$)* | 8,000.0 | 8,880.0 | 9,856.8 | 10,842.5 | 11,818.3 | 12,763.8 |
| **NOPAT** *(16% EBIT, 25% tax)* | 960.0 | 1,065.6 | 1,182.8 | 1,301.1 | 1,418.2 | 1,531.7 |
| **+ D&A (4%) − CapEx (5.5%) − $\Delta$NWC** | −640.0 | −232.2 | −257.7 | −273.5 | −287.1 | −297.9 |
| **Projected FCFF** | **320.0** | **833.4** | **925.1** | **1,027.6** | **1,131.1** | **1,233.8** |
| *Memo: EBITDA ($\text{EBIT} + \text{D\&A}$)* | *1,600.0* | *1,776.0* | *1,971.4* | *2,168.5* | *2,363.7* | *2,552.8* |

*(Why does rupee FCFF keep rising even as % growth slows? $8\%$ on ₹11,818 cr adds more rupees than $11\%$ on ₹8,000 cr, and slower growth reduces the $\Delta\text{NWC}$ cash drain!)*

## Step 3: Audit Forecast Realism via ROIC & the Fundamental Growth Rule
Recall **$g \approx \text{Reinvestment Rate} \times \text{ROIC}$**! Checking NovaTech's forecast uncovers a sneaky red flag:
- Reinvestment rate averages only **~20%** (`21.8%` in FY26 $\to$ `19.4%` in FY30), pushing aggregate ROIC from **$20.0\% \to 24.9\%$ (~25%)**.
- To grow $8\%\text{–}11\%$ while reinvesting only $20\%$, *new* capital would have to earn **$40\%\text{–}55\%$ incremental ROIC** ($11\%/20\% = 55\%$)! That means the simple ratio model quietly assumes old factories squeeze out more output without heavy new spending.
- **Four Analyst Remedies:** (1) Defend with hard evidence (pricing power, brand moats, or **digital operating leverage** — fixed software/platform costs scaling over rising sales, unlike debt leverage); (2) Cut growth; (3) Raise CapEx intensity; or (4) Prove real NWC efficiency gains. *(Pre-submission 5-point audit: base normalized? drivers grounded? growth decaying? ROIC realistic? sensitivities checked?)*

---

# 8.3 Building the Discount Rate (CAPM & WACC)

Discounting enforces **opportunity cost** (what an equally risky market portfolio would earn). Under the **year-end cash flow convention**, $\text{DF}_t = \frac{1}{(1+\text{WACC})^t}$.

## The Three Funding Costs
1. **Cost of Equity ($k_e$) via CAPM:** $k_e = R_f + \beta \times \text{ERP}$, where $R_f$ is the 10-yr Govt of India bond ($7.0\%$), $\text{ERP} = R_m - R_f$ ($5.0\%$), and $\beta = \frac{\text{Cov}(r_i, r_m)}{\text{Var}(r_m)}$ ($1.4$).
   - *Why CAPM only prices $\beta$:* Total risk splits into **idiosyncratic (company-specific) risk** (e.g., factory fire — wiped out for free by diversifying!) and **systematic (economy-wide) risk** (recessions, inflation — unavoidable!). Markets only pay you for systematic risk!
2. **After-Tax Cost of Debt:** $k_d = \frac{\text{Interest}}{\text{Total Debt}} \implies k_{d,\text{after-tax}} = k_d(1 - t)$ (thanks to the **interest tax shield**).
3. **Cost of Preferred Stock ($k_p$):** Fixed dividend paid from *after-tax* profits $\implies$ **NO $(1-t)$ tax shield!**

## Weighted Average Cost of Capital (WACC)
$$
\text{WACC} = w_e k_e + w_d k_d(1 - t) + w_p k_p \qquad \text{(using MARKET-VALUE weights!)}
$$
- *Quick 3-source check:* $50\%$ equity ($12\%$), $40\%$ debt ($10\%$, $30\%$ tax $\implies 7\%$), $10\%$ preferred ($8\%$) $\implies 6.0\% + 2.8\% + 0.8\% = \mathbf{9.6\%}$.
- **NovaTech's WACC:**
  - $k_e = 7.0\% + 1.4(5.0\%) = \mathbf{14.0\%}$; $k_d = 200/2{,}000 = 10.0\% \implies k_d(1-t) = 10\%(0.75) = \mathbf{7.5\%}$.
  - Market values: $E = 50\text{ cr} \times ₹160 = ₹8{,}000\text{ cr}$ ($w_e = \mathbf{80\%}$), $D = ₹2{,}000\text{ cr}$ ($w_d = \mathbf{20\%}$).
  - $\text{WACC} = 0.80(14.0\%) + 0.20(7.5\%) = 11.2\% + 1.5\% = \mathbf{12.7\%}$ *(sanity check: sits between $7.5\%$ and $14.0\%$!)*.

> [!warning] Crucial Pitfall: Never Use Accounting Book Equity Weights in WACC!
> For profitable companies, balance-sheet **book equity** is much smaller than **market equity**. Plugging in smaller book equity shrinks $w_e$, inflates cheaper $w_d$, artificially lowers WACC (e.g., $12.7\% \to 11.5\%$ or $12.38\%$), and **overvalues** the business!

**Discounting NovaTech's 5-Year Explicit FCFF at $12.7\%$:**
- PVs (FY2026–FY2030): `739.5 + 728.3 + 717.9 + 701.2 + 678.6` = **₹3,565.5 cr** ($\approx ₹3{,}565\text{ cr}$).
- *(Notice annual PVs shrink from ₹739.5 to ₹678.6 cr even though nominal cash flows rise—because $12.7\%$ discounting outpaces $9\text{–}11\%$ annual FCFF growth!)*

---

# 8.4 Terminal Value, Valuation Bridge & NovaTech's Final Verdict

A healthy company is a **going concern** that keeps earning past Year 5. **Terminal Value ($\text{TV}_N$)** bundles all cash flows from Year $N+1$ to infinity into one Year-$N$ lump sum—assuming the firm reaches a mature **steady state** at Year 5 (constant perpetual growth $g$, stable margins, $\text{CapEx} \approx \text{D\&A}$, steady ROIC). **The Terminal Value Paradox:** In NovaTech's DCF, Years 1–5 are only **$27.8\%$** of EV (₹3,565 cr), while Terminal Value drives **$72.2\%$** (₹9,254 cr)!

## Two Ways to Calculate Terminal Value
1. **Gordon Growth Model (Anchor — derived from a growing perpetuity):** Just as a zero-growth preferred share paying USD 5/yr at $8\%$ is worth $D_p/k_p = \text{USD } 62.50$, growing cash flows sum to:
   $$
   \text{TV}_N = \frac{\text{FCFF}_N(1 + g)}{\text{WACC} - g}, \qquad \text{PV}(\text{TV}) = \frac{\text{TV}_N}{(1 + \text{WACC})^N}
   $$
   - *Strict limits on perpetual $g$:* Mathematically **$g < \text{WACC}$** (else denominator explodes!). Economically **$g \le g_{\text{nominal GDP}}$** (no firm can outgrow the economy forever—higher in India $7.5\text{–}8.5\%$ than US $1\text{–}2\%$; even India's booming passenger-car market at $9.3\%$ CAGR must slow to GDP pace once mature!).
2. **Exit Multiple Method (Market Cross-Check):**
   $$
   \text{TV}_{N,\text{Exit}} = \text{EBITDA}_N \times \left(\frac{\text{EV}}{\text{EBITDA}}\right)_{\text{exit}}, \qquad \text{Implied Exit Multiple} = \frac{\text{TV}_{N,\text{Gordon}}}{\text{EBITDA}_N}
   $$
   *(Don't rely ONLY on an exit multiple to set $>70\%$ of EV—that drags market bubbles/panics inside an intrinsic DCF! Use Gordon as anchor and implied exit multiple as a sanity check.)*

> [!warning] Two Classic Terminal Value Blunders!
> 1. **Forgetting the $(1+g)$ step-up:** Using $\text{FCFF}_N$ instead of $\text{FCFF}_{N+1}$ undervalues Terminal Value.
> 2. **Forgetting to discount $\text{TV}_N$ by $\text{DF}_N$:** Adding Year-5 rupees straight onto Year-0 rupees massively inflates Enterprise Value!

## Completing NovaTech's Valuation & Enterprise-to-Equity Bridge
With $\text{WACC} = 12.7\%$, $\text{DF}_5 = 0.5500$, FY30 FCFF $= ₹1{,}233.8\text{ cr}$, FY30 EBITDA $= ₹2{,}552.8\text{ cr}$, Net Debt $= ₹1{,}600\text{ cr}$ ($2{,}000 - 400$), and $50\text{ cr}$ shares *(use diluted shares if stock options/convertibles exist!)*:

- **Method 1 — Gordon Growth ($g = 5.0\%$):**
  - $\text{FCFF}_{2031} = 1{,}233.83 \times 1.05 = ₹1{,}295.5\text{ cr} \implies \text{TV}_5 = \frac{1{,}295.5}{0.127 - 0.05} = \mathbf{₹16{,}825\text{ cr}}$.
  - $\text{PV}(\text{TV}) = 16{,}825 \times 0.5500 = \mathbf{₹9{,}254\text{ cr}}$ (**$72.2\%$** of EV!).
  - $\text{EV} = 3{,}565.5 + 9{,}254.1 = \mathbf{₹12{,}820\text{ cr}} \implies \text{Equity Value} = 12{,}820 - 1{,}600 = \mathbf{₹11{,}220\text{ cr}}$.
  - **Intrinsic Value / Share** $= 11{,}220 / 50 = \mathbf{₹224.4 \approx ₹224}$ (**$+40.2\%$ upside** vs. ₹160!).
- **Method 2 — Exit Multiple Cross-Check ($6.0\times$ FY30 EBITDA):**
  - $\text{TV}_5 = 2{,}552.8 \times 6.0 = ₹15{,}317\text{ cr} \implies \text{PV(TV)} = ₹8{,}424\text{ cr} \implies \text{EV} = ₹11{,}990\text{ cr} \implies \text{Equity} = ₹10{,}390\text{ cr} \implies \mathbf{₹208\text{/share}}$.
  - *Cross-check:* Gordon's implied exit multiple $= 16{,}825 / 2{,}553 = \mathbf{6.6\times}$—right next to $6.0\times$, confirming $g = 5\%$ is reasonable! *(Note: on the **direct FCFE path**, discounting FCFE & TV at $k_e$ gives Equity Value directly—zero Net Debt subtraction needed!)*

**Explosive Sensitivity to Perpetual Growth $g$ ($\text{WACC} = 12.7\%$):**

| Perpetual $g$ | Spread ($\text{WACC} - g$) | TV Share of EV | Intrinsic Value / Share |
| :---: | :---: | :---: | :---: |
| **$3.0\%$** | $9.7\%$ | $66.9\%$ | **₹183** |
| **$4.0\%$** | $8.7\%$ | $69.5\%$ | **₹202** |
| **$5.0\%$ (Base)** | $7.7\%$ | $72.2\%$ | **₹224** |
| **$6.0\%$** | $6.7\%$ | $75.1\%$ | **₹254** |
| **$7.0\%$** | $5.7\%$ | $78.1\%$ | **₹294** |
| **$10.0\%$ *(Unrealistic!)*** | $2.7\%$ | $88.6\%$ | **₹592** *(explodes!)* |

**Final Verdict & Market Reality Checks:** All three checks—Gordon (**₹224**), Exit Multiple (**₹208**), and Peer P/E (**₹228**)—sit $30\text{–}40\%$ above ₹160. **However**, remember our ROIC audit (`8.2`): that forecast quietly assumed ROIC jumps $20\% \to 25\%$! Strip out that optimistic jump and fair value drops right back toward **₹160**—revealing the exact debate the stock market is pricing! *(Also remember: markets have **no guaranteed timeline** to reach your DCF target, and using normalized FCF instead of headline PAT protects you from IPO "other income" tricks and frauds like **Satyam** in 2007–08!)*

---

# 8.5 Week 8 Excel Lab (`AFA1_Week8_Lab_Data.xlsx`)

Three clean tabs: `ReadMe` (rules), `NovaTech Data` (read-only FY25 base & 5-yr FCFF/EBITDA), and `Value` (active sheet).
- **Color Standards:** **Yellow** = user formulas; **Blue** = pre-built reference cells (`B7` for $k_e$, `B18`/`B19` for FY26 DF & PV); single **Orange** cell (`B4`) = editable sensitivity input ($g = 5.0\%$); use `$B$12` absolute locks when dragging across FY2026–FY2030.
- **4 Lab Stages:** **Part A** builds WACC (`12.7%`); **Part B** discounts explicit FCFF (`₹3,565 cr`), adds Gordon TV (`₹9,254 cr`, `72.2%`), and bridges to `₹224.4/share` (`+40.2%`); **Part C** sweeps orange cell `B4` across $g \in \{3\%\text{–}7\%\}$ (a **one-way sensitivity test**—changing 1 input at a time, vs. multi-input scenarios or random Monte Carlo—showing ±1 pp in $g$ swings price by ₹18–₹40/share!); **Optional Stretch** swaps in `6.0x` FY30 EBITDA to confirm `₹208/share`. *(Next: **Week 9** triangulates via DDM/FCFE & peer multiples; **Week 10** builds a full 3-statement model!)*

---

# Quick Exam Cheat Sheet

## Plain-English Word List

| Term | Simple Meaning |
| :--- | :--- |
| **FCFF (Unlevered)** | Free cash flow for **all funders** before debt service: $\text{EBIT}(1-t) + \text{D\&A} - \text{CapEx} - \Delta\text{NWC}$. |
| **FCFE (Levered)** | Residual cash flow for **common shareholders only**: $\text{FCFF} - \text{Interest}(1-t) + \text{Net Borrowing}$. |
| **Cash Flow–Rate Matching Rule** | Pair **FCFF** with **WACC** ($\to$ EV), and **FCFE** with **$k_e$** ($\to$ Equity Value)—never cross-match! |
| **Baseline Normalisation** | Stripping one-off balance-sheet spikes (like NovaTech's ₹500 cr $\Delta$NWC) before forecasting. |
| **Revenue Growth Decay / CapEx Convergence** | Slowing growth toward maturity / CapEx approaching D&A so fixed assets don't shrink to zero. |
| **Systematic vs. Idiosyncratic Risk** | Market-wide risk (priced by CAPM $\beta$) vs. firm-specific risk (diversified away for free). |
| **WACC (Market-Weighted)** | $w_e k_e + w_d k_d(1-t) + w_p k_p$ using **market** weights (preferred stock has NO tax shield!). |
| **Terminal Value ($\text{TV}_N$)** | Year-$N$ lump sum of all steady-state cash flows from Year $N+1$ to infinity (~72% of EV!). |
| **Gordon Growth Model** | $\text{TV}_N = \frac{\text{FCFF}_N(1+g)}{\text{WACC}-g}$ (requires $g < \text{WACC}$ and $g \le g_{\text{nominal GDP}}$; must discount by $\text{DF}_N$!). |
| **Exit Multiple & Implied Multiple** | $\text{EBITDA}_N \times (\text{EV/EBITDA})_{\text{exit}}$ / checking $\text{TV}_{\text{Gordon}} / \text{EBITDA}_N$ as a market sanity check. |
| **Goodwill / Digital Operating Leverage** | Acquisition price paid above net identifiable assets / fixed platform costs scaling across rising sales. |
| **One-Way Sensitivity Test** | Varying one lever (like $g$ across 3–7%) to map a valuation range rather than pretending one point is exact. |

## How to Answer Typical Subjective Exam Questions

1. **"Contrast FCFF vs. FCFE, explain the two FCFF routes, and show why rising FCFE can mislead."** — Define unlevered FCFF (all funders) vs. levered FCFE (equity only). Show Route 1 ($\text{NOPAT}+\text{D\&A}-\text{CapEx}-\Delta\text{NWC}$) and Route 2 ($\text{CFO}+\text{Interest}(1-t)-\text{CapEx}$) both equal ₹320 cr for NovaTech FY25. Show $\text{FCFE} = 320 - 150 + 250 = ₹420\text{ cr}$: fresh net borrowing made FCFE look healthy even though core FCFF dropped $23\%$!
2. **"What happens if you mismatch cash flows and discount rates, or use book equity weights in WACC?"** — Discounting FCFF at $k_e$ ignores cheaper tax-shielded debt and **undervalues** EV (₹1,000 cr perpetuity drops >₹730 cr from ₹7,874 to ₹7,143 cr!). Discounting FCFE at WACC **overvalues** equity. Using smaller **book equity** in WACC shrinks $w_e$, inflates cheaper $w_d$, lowers WACC artificially, and **overvalues** the company!
3. **"Walk through building NovaTech's 5-year FCFF forecast and explain what the ROIC audit uncovered."** — First normalize FY25 (₹320 cr $\to$ ~₹730 cr recurring). Apply 5 drivers (growth decay $11\%\to 8\%$, $16\%$ EBIT margin, $25\%$ tax, $4\%$ D&A, $5.5\%$ CapEx, $11.25\%$ NWC) $\implies$ FCFF ₹833.4 $\to$ ₹1,233.8 cr. Audit via $g \approx \text{RR} \times \text{ROIC}$: ~20% RR driving $8\text{–}11\%$ growth implies **40–55% incremental ROIC** and pushes aggregate ROIC $20\% \to 25\%$—must defend with moats or revise!
4. **"Explain the Terminal Value Paradox, the Gordon Growth formula, its economic cap, and two classic TV errors."** — TV drives **72.2%** (₹9,254 cr) of NovaTech's ₹12,820 cr EV. Derive $\text{TV}_N = \frac{\text{FCFF}_N(1+g)}{\text{WACC}-g}$ (at $g=5\%$: ₹16,825 cr $\to$ PV ₹9,254 cr $\to$ ₹224/sh; validated by $6.6\times$ implied EBITDA vs. $6.0\times$ exit multiple giving ₹208/sh). Cap $g \le g_{\text{nominal GDP}}$ (at $10\%$, value explodes to ₹592!). Classic errors: forgetting $(1+g)$ step-up and forgetting to discount $\text{TV}_N$ by $\text{DF}_N$.
5. **"How do you compute WACC (including preferred stock), and how do you reconcile NovaTech's ₹224 DCF with its ₹160 market price?"** — Compute $k_e$ via CAPM (only systematic $\beta$ priced: $7\% + 1.4\times 5\% = 14\%$), after-tax $k_d$ ($10\%(0.75)=7.5\%$), and $k_p$ with NO tax shield, blended by market weights ($80/20 \implies 12.7\%$). Bridge EV ₹12,820 − Net Debt ₹1,600 $\div 50\text{ cr} = ₹224$/sh (+40%). Reconcile: if the market doubts the ROIC jump from $20\% \to 25\%$, stripping it pulls fair value right back toward ₹160!
