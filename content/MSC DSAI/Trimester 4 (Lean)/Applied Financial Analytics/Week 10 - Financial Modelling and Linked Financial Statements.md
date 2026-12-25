> [!info] Beginner-Friendly Lean Notes
> **What This Week Answers:** Why do simple "forecast every line as a % of sales" spreadsheets silently invent fake profits—and how do we build a dynamically linked 3-statement financial model that catches cash crunches and grounds a company's true DCF value?
> **Read Time:** ~10 min | **Full Detailed Notes:** [Open Original Note](<../../Trimester 4/Applied Financial Analytics/Week 10 - Financial Modelling and Linked Financial Statements.md>)
> *(Currency key: **₹** = Indian Rupees; 1 lakh = 100,000; 1 crore = 100 lakh = 10 million.)*

# The Big Picture: Wiring All Three Statements Into One Living Engine

In Weeks 8 and 9, someone handed us NovaTech's 5-year cash flows ready-made—and Week 8's simplified DCF valued NovaTech at **₹224/share** (vs. ₹160 on the stock exchange). There was a hidden bug: Week 8 forecast **$CapEx$** (spending on new factories/machines) as a flat $5.5\%$ of sales, disconnected from how many products NovaTech planned to sell! That quietly invented an unrealistic jump in **$ROIC$** (Return on Invested Capital — after-tax operating profit divided by total factory + working-capital money invested) from $20.0\%$ to $24.9\%$.

Week 10 fixes that by building a **dynamically linked three-statement model** from scratch: design clean architecture (`10.1`) $\to$ forecast sales and costs from real physical drivers (`10.2`) $\to$ wire the Income Statement, Balance Sheet, and Cash Flow Statement into a closed loop (`10.3`) $\to$ run a 3-tier audit and extract true **$FCFF$** (`10.4`) $\to$ practice from a blank sheet (`10.5`) $\to$ implement NovaTech in Excel (`10.6`).

```mermaid
flowchart LR
    A["1. Inputs (SSOT)"] --> B["2. Volume, Price & Costs (IS)"]
    B --> C["3. Fixed Assets & Working Capital Schedules"]
    C --> D["4. Linked IS, BS & CFS (Check = 0)"]
    D --> E["5. 3-Tier Audit -> FCFF & DCF (Rs. 191)"]
```

---

# 10.1 Architecture of an Integrated Financial Model

## Why Unlinked Spreadsheets Fail Silently

If your sales tab, factory-spending tab, and Balance Sheet don't talk to each other, boosting sales creates **phantom value** with zero error messages!
- *Quick Capital Word Check:* **Invested Capital** = total long-term money locked in factories + operating working capital (denominator of $ROIC$); **$CapEx$** = yearly cash spent buying/upgrading machines; **Working Capital** = short-term cash tied up in stock and unpaid customer bills minus unpaid supplier bills. Also remember: **$ROIC$** is the business's *accounting operating return*, while **$WACC$** is the *required market return*—artificially pushing $ROIC$ above $WACC$ invents fake value!
- **NovaTech 10-Year Silent $ROIC$ Drift Example:** Starting at USD 1,000M revenue, USD 200M **$NOPAT$** (Net Operating Profit After Tax = operating profit after tax, ignoring loan interest), USD 1,000M Invested Capital ($ROIC = 20.0\%$), and flat $5.5\%$ $CapEx$: accelerating sales to USD 2,158M lifts $NOPAT$ $+116\%$ (to USD 432M) while Invested Capital grows only $+73.5\%$ (to USD 1,735M)—silently inflating $ROIC$ to **$24.9\%$** (+4.9 pp for free!). Fixing $CapEx$ to $7.5\%$ of sales in a linked model automatically restores $ROIC$ to a realistic **$20.5\%$**.

## The Three-Block Architecture, Corkscrews & Five Layout Rules

Every reliable model separates **three blocks** (which works identically in **Excel** or **Python**—blue input cells $\leftrightarrow$ config dictionaries, formulas $\leftrightarrow$ functions, check rows $\leftrightarrow$ `assert` statements!):
1. **Inputs Block (SSOT — Single Source of Truth):** Every assumption (growth, tax rate, working-capital days) lives in **exactly one cell**.
2. **Calculations Workspace:** Dynamic formulas only—**zero hard-coded numbers** buried inside equations! Stock accounts (Fixed Assets, Debt, Equity, Cash) roll forward via a **corkscrew (roll-forward) schedule**:
   $$
   \text{Closing Balance}_t = \text{Opening Balance}_t + \text{Additions}_t - \text{Deductions}_t \qquad (\text{Opening}_t = \text{Closing}_{t-1})
   $$
3. **Outputs & Audit Checks:** Summarizes $FCFF$, $NPV$, $ROIC$, and **intrinsic value** (distinct from historical **book value** and live **market value**), plus automated check rows verifying $\text{Assets} - (\text{Liabilities} + \text{Equity}) = 0$.

**Five Structural Layout Rules:**
1. **Single Source of Truth (SSOT):** Never type the same assumption twice.
2. **Zero Hard-Coding Inside Formulas** (and consistent **sign conventions** everywhere).
3. **Standard Colour-Coding:** **Blue** = hard-coded inputs; **Black** = same-sheet formulas; **Dark Teal/Navy** *(or **Green** in Wall Street banking)* = cross-sheet links.
4. **Uniform Column Alignment:** Same year sits in the exact same column on every tab (so formulas drag safely).
5. **Automated Check Rows:** Balance and cash checks at the bottom flag broken links immediately.

**Five-Sheet Left-to-Right Blueprint:** `1. Inputs` $\to$ `2. Revenue & Costs` (gross revenue, variable costs, fixed overhead) $\to$ `3. Supporting Schedules` (Fixed Assets / Net PP&E & Working Capital) $\to$ `4. Linked Financial Statements` (IS, BS, CFS closed loop) $\to$ `5. Valuation Engine & Audit Summary` ($FCFF$ DCF + master checks).

---

# 10.2 Driver-Based Revenue & Cost Forecasting

Saying *"sales will grow $+11\%$"* hides what is actually happening. Splitting sales into **physical unit volume ($+9\%$)** and **Average Selling Price ($\text{ASP}$, $+2\%$)** lets you test three real-world limits: **(1) market demand**, **(2) factory capacity** (do we need new machines?), and **(3) customer price sensitivity (price elasticity)**—and ensures factory materials scale with *units*, not price hikes!

**Indian Scaling Rule:** With Volume in **lakhs** ($10^5$) and $\text{ASP}$ in **₹**, convert to **₹ crore** ($10^7$) by dividing by 100:

$$
\text{Revenue (₹ crore)} = \frac{\text{Unit Volume (lakhs)} \times \text{ASP (₹)}}{100}, \qquad g_{\text{rev}} = g_{\text{vol}} + g_{\text{price}} + g_{\text{vol}} g_{\text{price}} \approx g_{\text{vol}} + g_{\text{price}}
$$

- *Maruti Suzuki Check:* 20 lakh cars at ₹7,00,000 = ₹1,40,000 cr. With $+5\%$ volume (21 lakh) and $+3\%$ $\text{ASP}$ (₹7,21,000) $\to$ Revenue = **₹1,51,410 cr** (**$+8.15\%$** exact vs. $8\%$ approx.); material costs (anchored at $70\%$ of sales) = **₹1,05,987 cr**.

## Variable vs. Fixed Costs & Operating Leverage

- **Variable Costs** (scale with sales): **$COGS$** (raw materials, factory labor) + **Variable $OPEX$** (commissions, shipping). Forecast using **historical % of revenue anchors**. *(Mixed/semi-variable costs like base salary + commission split into fixed + variable parts.)*
- **Fixed Costs ($Fixed\ OPEX$):** Rent, salaried staff, core software—sticky in the short run, but grow each year with wage/rent inflation: $\text{Fixed Cost}_t = \text{Fixed Cost}_{t-1} \times (1 + g_{\text{fixed}})$.
- **$EBITDA$** (operating cash profit before interest, tax, depreciation & amortization) $= \text{Revenue} - \text{COGS} - \text{Variable OPEX} - \text{Fixed OPEX}$.

**Operating Leverage** is how fixed operating costs amplify profit swings *(different from **financial leverage**, where fixed loan interest amplifies net profit swings)*:
- When **revenue grows faster than fixed costs ($g_{\text{rev}} > g_{\text{fixed}}$)** $\to$ fixed costs get spread over bigger sales $\to$ **$EBITDA$ margin expands** (**positive operating leverage**).
- When **revenue slows below fixed-cost inflation ($g_{\text{rev}} < g_{\text{fixed}}$)** $\to$ fixed costs eat a bigger slice $\to$ **$EBITDA$ margin shrinks** (**operating leverage reversal**).

**NovaTech FY2026–FY2030 Operating Trajectory** (FY25: 40L units, ₹20,000 ASP, ₹8,000 cr sales, ₹800 cr Fixed OPEX, 20.0% EBITDA margin; COGS 65%, Var OPEX 5%, Fixed OPEX $+8\%$/yr, ASP $+2\%$/yr; volume fades $9\% \to 8\% \to 7\% \to 5\% \to 3\%$):
- **FY2026:** 43.6L units $\times$ ₹20,400 / 100 = **₹8,894.4 cr** ($+11.2\%$); Variable costs (70%) = ₹6,226 cr; Fixed OPEX ($+8\%$) = ₹864 cr $\to$ **$EBITDA$ = ₹1,804 cr** (**20.3%** margin, $+30\text{ bps}$ where $100\text{ bps} = 1\text{ pp}$).
- **The Arc:** From FY26–FY28, sales grow $11.2\%, 10.2\%, 9.1\%$ ($> 8\%$ fixed inflation) $\to$ margin climbs to **$20.6\%$**. In FY29–FY30, sales slow to $7.1\%$ and $5.1\%$ ($< 8\%$) $\to$ margin reverses back to **$20.2\%$** (FY30 sales ₹12,032 cr, EBITDA ₹2,434 cr).

> [!warning] Four Operational Forecasting Pitfalls (& 6-Step Workflow)
> 1. Extrapolating high growth forever past **addressable market** limits.
> 2. Hiking prices + growing volume rapidly while ignoring **price elasticity**.
> 3. Freezing fixed costs flat forever (ignoring wage/rent inflation).
> 4. Blindly copying old cost ratios after product-mix changes.
>
> *6-Step Workflow:* Historical anchors $\to$ realistic volume fade $\to$ competitive pricing $\to$ scale variable costs $\to$ inflate fixed costs $\to$ stress-test!

---

# 10.3 Dynamically Linking All Three Financial Statements

Why isn't ₹954 cr of **Net Profit** ($PAT$) enough to know if NovaTech can pay ₹525 cr in dividends *and* build new plants? Because the **Income Statement** uses **accrual accounting** (records credit sales before cash arrives, and subtracts non-cash **depreciation**—distinct from **intangible amortization** of patents and **loan amortization**, which is cash loan repayment), whereas the **Cash Flow Statement (CFS)** tracks real cash leaving the bank! A profitable company can still hit a **liquidity** crunch (running out of cash—distinct from *market-trading liquidity*, how easily a stock trades).

## The Five Cross-Statement Linkages

The CFS splits cash into **$CFO$** (operations), **$CFI$** (investing, mainly $-CapEx$), and **$CFF$** (financing: net borrowing minus dividends). Five links lock all three statements together:
1. **IS $\to$ CFS:** Start $CFO$ with Net Profit and **add back non-cash Depreciation**.
2. **IS & CFS $\to$ BS (Equity Corkscrew):** $\text{Closing Equity}_t = \text{Opening Equity}_t + \text{Net Profit}_t - \text{Dividends}_t$.
3. **Working Capital $\to$ BS & CFS:** Rising inventory & receivables tie up cash; rising supplier bills (**Accounts Payable**) save cash $\to$ subtract $\Delta NWC$ in $CFO$.
4. **Fixed Assets $\to$ BS & CFS:** $CapEx$ updates Net PP&E on BS and enters $CFI$ as $-CapEx$.
5. **CFS $\to$ BS (Closing Cash):** $\text{Closing Cash}_t = \text{Opening Cash}_t + CFO_t + CFI_t + CFF_t$ links straight to Balance Sheet Cash—making $\text{Assets} = \text{Liabilities} + \text{Equity}$ balance automatically!

## Three Smart Supporting Schedules (No Circular Loops!)

1. **Turnover-Driven Fixed Assets & $CapEx$:** Tie factory assets to **Fixed Asset Turnover ($FAT = \text{Revenue} / \text{Net Fixed Assets}$)** and opening-asset depreciation rate $d$:
   $$
   \text{Closing FA}_t = \frac{\text{Revenue}_t}{\text{FAT}}, \qquad \text{Dep}_t = \text{Opening FA}_t \times d, \qquad \text{CapEx}_t = \underbrace{(\text{Closing FA}_t - \text{Opening FA}_t)}_{\text{Growth CapEx}} + \underbrace{\text{Dep}_t}_{\text{Maintenance CapEx}}
   $$
2. **Operating-Days Working Capital:** Scale stock (**$DIO$** — Days Inventory Outstanding) and supplier bills (**$DPO$** — Days Payable Outstanding) off **$COGS$**, and unpaid customer bills (**$DSO$** — Days Sales Outstanding) off **Revenue**:
   $$
   \text{Inventory} = \frac{\text{COGS} \times \text{DIO}}{365}, \quad \text{Receivables} = \frac{\text{Revenue} \times \text{DSO}}{365}, \quad \text{Payables} = \frac{\text{COGS} \times \text{DPO}}{365}
   $$
   $\text{NWC} = (\text{Inv} + \text{AR} + \text{Other CA}) - (\text{AP} + \text{Other CL})$, and $\Delta\text{NWC}_t = \text{NWC}_t - \text{NWC}_{t-1}$.
3. **Opening-Debt Interest (Breaking Circularity):** Computing interest on *closing* debt creates an endless spreadsheet loop (`Closing Debt` $\to$ `Interest` $\to$ `Net Profit` $\to$ `Cash` $\to$ `Closing Debt`!) that triggers errors. **Always compute interest on OPENING debt:** $\text{Interest}_t = \text{Opening Debt}_t \times r_d$.

**NovaTech Linked FY2026 Walkthrough** ($FAT = 2.0\times$, $d = 8.3\%$, $DIO = 63$, $DSO = 37$, $DPO = 49$, debt ₹2,000 cr at $10\%$, tax $25\%$, payout $55\%$):
- **Fixed Assets & $CapEx$:** Closing FA $= 8,894.4 / 2.0 = ₹4,447.2\text{ cr}$; Dep $= 4,000 \times 8.3\% = ₹332\text{ cr}$; **Linked $CapEx$ $= (4,447.2 - 4,000) + 332 = \mathbf{₹779.2\text{ cr}}$** (*60% higher* than Week 8's naive ₹488 cr!).
- **Working Capital:** $NWC$ rises from ₹900 cr to ₹1,012.2 cr $\implies$ **$\Delta NWC = +₹112.2\text{ cr}$** (cash outflow!).
- **IS & CFS:** $EBIT = ₹1,472.3\text{ cr} \to$ Interest ₹200 $\to PBT = ₹1,272.3 \to$ **Net Profit = ₹954.2 cr**. Then $CFO = 954.2 + 332 - 112.2 = ₹1,174.1\text{ cr}$; $CFI = -₹779.2\text{ cr}$; Dividends ($55\%$) $= -₹524.8\text{ cr} \implies$ **Cash drops by ₹130 cr** (from ₹400 to **₹270 cr**)! Balance Check = **0.00**.
- **Cash Crunch Warning:** Raising payout to $65\%$ drops FY26 cash to ₹175 cr; keeping $11\%$ growth at $55\%$ payout runs cash negative by FY28, forcing extra borrowing (debt $\to$ ₹2,050 cr)!

> [!warning] Four Classic Linking Mistakes (& Dishonest Plug vs. Legitimate Revolver)
> 1. Forgetting to **add back Depreciation** in $CFO$ (double-counts CapEx).
> 2. Putting **Dividends on the Income Statement** (they belong in $CFF$ and Equity roll-forward!).
> 3. Computing **interest on closing debt** (causes circular reference loops).
> 4. **Dishonest Balance-Sheet "Plug"** (`Cash = L&E - Other Assets`) hides bugs! *(Contrast with a legitimate automated **revolver / cash sweep**, which transparently borrows/repays debt via the Debt Schedule and $CFF$ if cash falls below a minimum buffer.)*

---

# 10.4 Three-Tier Integrity Audit, FCFF Extraction & Revised DCF

A balanced sheet (`Check = 0`) only proves the math adds up—not that the company has cash or realistic profits! Pass **all three audit tiers** before valuing:
1. **Tier 1 — Balance Sheet Check (Mechanical):** $\text{Total Assets} - (\text{Liabilities} + \text{Equity}) = 0$ every year.
2. **Tier 2 — Cash Tie-Out & Liquidity Check:** $\text{Cash}_{\text{CFS}} - \text{Cash}_{\text{BS}} = 0$, AND cash never turns negative!
   - *NovaTech Dividend Stress Test:* Keeping NovaTech's old **$63\%$ payout** passes Tier 1, yet drives cash **negative in FY2028 (−₹70 cr) and FY2029 (−₹63 cr)**! Trimming payout to **$55\%$** keeps cash safely positive (lowest point ₹189 cr in FY28, recovering to ₹535 cr by FY30).
3. **Tier 3 — Ratio Sanity Check (Economic):** Check $ROIC$, EBIT margin, and $FAT$ against history. Linking $CapEx$ to $FAT = 2.0\times$ keeps NovaTech's $ROIC$ steady at **$20.2\%$–$20.8\%$** (matching FY23–FY25's $20\%$–$21\%$) instead of Week 8's fake $24.9\%$ spike!

## Extracting $FCFF$ and NovaTech's Grounded ₹191 Verdict

Because **$WACC$** already includes debt interest and the **interest tax shield** (tax saved because interest lowers taxable profit), start **$FCFF$** from $EBIT$ so you never double-count financing:

$$
\text{NOPAT}_t = \text{EBIT}_t(1 - \tau), \qquad \text{FCFF}_t = \text{NOPAT}_t + \text{Depreciation}_t - \text{CapEx}_t - \Delta\text{NWC}_t
$$

**NovaTech FY2026 $FCFF$:** $NOPAT = 1,472.32 \times 0.75 = ₹1,104.24\text{ cr} + 332.00 - 779.20 - 112.19 = \mathbf{₹545\text{ cr}}$ (**₹288 cr lower** than Week 8's ₹833 cr purely because of realistic linked $CapEx$!). Five-year $FCFF$: **`[545, 673, 796, 962, 1,114]`**.

Using identical Week 8 discount settings ($WACC = 12.7\%$, $g = 5.0\%$, Net Debt ₹1,600 cr, 50 cr shares):
- $\text{EV} = \text{PV}(\text{Explicit FCFF } ₹2,798\text{ cr}) + \text{PV}(\text{TV } ₹8,352\text{ cr}) = \mathbf{₹11,150\text{ cr}}$.
- $\text{Equity Value} = 11,150 - 1,600 = ₹9,550\text{ cr} \implies \text{Value per Share} = 9,550 / 50 = \mathbf{₹191\text{ per share}}$!

| Benchmark | Value/Share | Gap vs. Market | Story |
| :--- | :---: | :---: | :--- |
| **Market Price (NSE)** | ₹160 | — | Live investor consensus |
| **Week 8 Unlinked DCF** | ₹224 | $+40\%$ | Overstated by flat $CapEx$ & fake $24.9\%$ $ROIC$ |
| **Week 10 Linked DCF** | **₹191** | **$+19\%$** | Grounded intrinsic value (halves the gap!) |

**Four Valuation Discipline Rules:** (1) Audit all 3 tiers before DCF; (2) isolate operational fixes *ceteris paribus* (keep $WACC$ & $g$ fixed); (3) a lower DCF after adding realistic $CapEx$ means better rigor, not a worse business; (4) **Dividend Policy Invariance:** changing dividend payout moves *cash & equity*, **never unlevered $FCFF$ or $EV$**!

---

# 10.5 Live Practice: Building a Model From a Blank Sheet

**Quick Valuation Recap:** Intrinsic ($FCFF$ at $WACC$, $FCFE$/DDM at $k_e$, preferred $D/r_p$, Gordon Growth) vs. Relative (Trading & Transaction Comps—e.g., Peer Equity ₹5,000 + Debt ₹2,500 = $EV$ ₹7,500 on ₹250 EBITDA = **$30\times$** $\implies$ target with ₹333.33 cr EBITDA has $EV = ₹10,000\text{ cr}$).

**Two Practical CFS Rules (starting from $PAT$):**
1. **Two-Question $CFO$ Test:** Ask *(a) Is it non-cash?* and *(b) Is it non-operating?* COGS, **SG&A** (non-factory overhead), and taxes = cash & operating (no change); **Depreciation** = non-cash (add back!); **Interest** = financing (add back in $CFO$, put in $CFF$).
2. **Working Capital Sign Rule:** Rising current *assets* (AR, Inventory) = **cash OUT (`−`)**; rising current *liabilities* (AP) = **cash IN (`+`)**.

**Scratch-Built Private Business Case (FY2025–FY2030):** Founded with ₹10L equity, zero debt, 0% dividends; FY25 sales ₹10L ($+10\%$/yr), COGS 55%, SG&A ₹2.5L ($+8\%$/yr), FY25 $CapEx$ ₹7.5L (Building + Furniture, ₹50k/yr straight-line depreciation), tax 30%, $DIO \approx 66$ days, $DSO = 30$, $DPO = 60$.
- *Operating Leverage:* Sales grow $10\% > 8\%$ SG&A $\to$ EBITDA margin expands **$20.0\% \to 22.2\%$** (FY30 $PAT = ₹2.15\text{L}$).
- *Live Debugging Catches:* Missing FY25 WC changes in $CFO$ broke Cash; forgetting to deduct ₹50k/yr depreciation from Balance Sheet PP&E caused a ₹50k/yr imbalance!
- *CAPM & Equity Bridge:* Using India 10-yr G-Sec $R_f = 7.19\%$, $\beta = 1.25$, **Damodaran** India $\text{ERP} = 7.08\%$ $\to$ $k_e = WACC = \mathbf{16.04\%}$ (zero debt $\implies FCFF = CFO - CapEx$). Equity Value $= EV\ (₹11,90,703) + \text{Cash}\ (₹3,13,219) = \mathbf{₹15,03,922}$.

> [!note] Deterministic Accounting Core vs. Machine Learning (ML)
> Never ask a black-box ML model to predict Income Statements and Balance Sheets separately—it will violate $\text{Assets} = \text{Liabilities} + \text{Equity}$! Use ML **upstream** to forecast uncertain **Inputs** (demand, churn, price sensitivity), then feed those into the deterministic 3-statement engine! *(Preview of **Week 11**: Sensitivity, Scenarios, and Monte Carlo sit right on top of this engine.)*

---

# 10.6 Week 10 Excel Lab (`AFA1_Week10_Lab_Data.xlsx`)

Three tabs: **`ReadMe`**, **`NovaTech Data`** (FY23–FY25 actuals + assumptions), and **`Model`** (Parts A: IS, B: BS, C: CFS, D: $FCFF$). Colour key: Grey = FY25 actuals, Blue = FY26 worked formulas, Yellow = FY27–FY30 student formulas, **Orange `B4`** = live Dividend Payout switch (default $55\%$).

**Negative-Deduction Sign Convention & Rounding:** All outflows/expenses (COGS, OPEX, Depreciation, Interest, Tax, $\Delta NWC$ outflows, $CapEx$, Dividends) are stored as **negative numbers**, so subtotals are clean `=SUM(...)` additions!
- Inventory & Payables negate negative COGS (`C11`): `=-C11*'NovaTech Data'!B35/365`.
- $CFO$ adds back negative Depreciation (`C16`) via `=-C16`; linked $CapEx$ = `=-(C26-B26-C16)`.
- Equity roll-forward adds negative Dividends (`C48`, anchored to `$B$4`) directly: `=B36+C21+C48`.
- Balance Check wraps `=ROUND(C31-C37, 6)` so tiny computer floating-point dust ($10^{-12}$) doesn't cause false alarms.

**Three Core Lab Takeaways:** (1) Reinvestment ($CapEx$ via $FAT$, $NWC$ via days) follows growth automatically; (2) linking CFS Closing Cash to BS Cash proves all links work when Check $= 0$; (3) toggling `B4` from **$55\% \to 63\%$** pushes Closing Cash negative in **FY2028 (−₹70 cr)** while leaving **FY2030 $FCFF$ (₹1,114 cr) 100% unchanged**!

---

# Quick Exam Cheat Sheet

## Plain-English Word List

| Term | Simple Meaning |
| :--- | :--- |
| **Silent $ROIC$ Drift** | Unlinked models growing sales without enough $CapEx$, quietly inflating $ROIC$ and overstating DCF value. |
| **Single Source of Truth (SSOT)** | Putting each assumption in exactly one input cell so changing it updates the entire model cleanly. |
| **Corkscrew (Roll-Forward)** | Stock account formula: $\text{Closing} = \text{Opening} + \text{Additions} - \text{Deductions}$. |
| **Operating vs. Financial Leverage** | Fixed operating costs amplifying $EBITDA$ swings vs. fixed loan interest amplifying Net Profit swings. |
| **Fixed Asset Turnover ($FAT$)** | Revenue per ₹1 of net fixed assets ($\text{Revenue} / \text{Net FA}$); anchors growth + maintenance $CapEx$. |
| **$DIO / DSO / DPO$** | Days inventory sits in warehouse (off COGS) / days to collect from customers (off Sales) / days to pay suppliers (off COGS). |
| **Circular Reference** | Endless formula loop (e.g., calculating interest on *closing* debt); fixed by using **opening debt**. |
| **Dishonest Plug vs. Revolver** | Forcing `Cash = L&E - Other Assets` (hides bugs!) vs. automated transparent borrowing via Debt Schedule & $CFF$. |
| **3-Tier Integrity Audit** | (1) Balance Check $= 0$, (2) Cash Tie-Out $= 0$ & Cash $> 0$, (3) $ROIC$/Margin/$FAT$ sanity check vs. history. |
| **Dividend Policy Invariance** | Changing dividend payout changes Cash & Equity, but **never** changes unlevered $FCFF$ or Enterprise Value. |

## How to Answer Typical Subjective Exam Questions

1. **"Why did NovaTech's DCF drop from ₹224 (Week 8) to ₹191 (Week 10), and why is that a good thing?"** — Week 8 held $CapEx$ flat at $5.5\%$ of sales (₹488 cr), silently letting $ROIC$ drift from $20.0\% \to 24.9\%$. Week 10 tied $CapEx$ to Fixed Asset Turnover ($FAT = 2.0\times$), raising FY26 $CapEx$ to ₹779 cr and cutting FY26 $FCFF$ by ₹288 cr (₹833 $\to$ ₹545 cr). Keeping $WACC$ (12.7%) & $g$ (5%) identical grounded DCF at **₹191**—proving higher modeling rigor, not a worse company!
2. **"Why is driver-based forecasting better than '% of revenue', and how does operating leverage play out for NovaTech?"** — Splitting sales into physical volume $\times$ ASP lets you test demand, factory capacity, and price elasticity while scaling materials with units. For NovaTech, Fixed OPEX inflates at $8\%$/yr: in FY26–FY28 sales grow $9.1\%$–$11.2\%$ ($> 8\%$) so **positive operating leverage** lifts EBITDA margin $20.0\% \to 20.6\%$; in FY29–FY30 sales slow to $5.1\%$–$7.1\%$ ($< 8\%$) causing **reversal** back to $20.2\%$.
3. **"Trace the 5 cross-statement linkages and explain how to prevent circular references."** — (1) Net Profit + Depreciation $\to CFO$; (2) Equity $= \text{Open} + \text{NP} - \text{Div}$; (3) $\Delta NWC \to$ BS & $CFO$; (4) $CapEx \to$ Net PP&E & $CFI$; (5) CFS Closing Cash $\to$ BS Cash. Prevent circular loops (`Closing Debt` $\to$ `Interest` $\to$ `NP` $\to$ `Cash` $\to$ `Closing Debt`) by computing interest strictly on **opening debt**—and never use a hard-coded Cash plug!
4. **"Explain the 3-Tier Model Integrity Audit and what NovaTech's dividend stress test revealed."** — Tier 1 checks mechanical balance ($\text{Assets} = \text{L\&E}$); Tier 2 checks cash tie-out AND positive cash levels; Tier 3 checks economic ratios ($ROIC$, margin, $FAT$) vs. history. NovaTech's old $63\%$ payout balanced mechanically (Tier 1 PASS) yet drove cash negative (**−₹70 cr** in FY28, Tier 2 FAIL)—trimming to $55\%$ kept cash positive while leaving $FCFF$ (₹1,114 cr in FY30) untouched (**dividend invariance**).
5. **"Where does Machine Learning fit in financial modeling vs. a deterministic 3-statement model?"** — Independent ML predictions of financial statements break exact accounting conservation laws ($\text{Assets} = \text{Liabilities} + \text{Equity}$). ML belongs **upstream** forecasting uncertain **Sheet 1 inputs** (demand, pricing, churn), which then flow through the deterministic, audited 3-statement accounting engine.
