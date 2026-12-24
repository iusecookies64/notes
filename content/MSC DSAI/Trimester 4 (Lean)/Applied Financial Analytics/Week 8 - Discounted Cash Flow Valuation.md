> [!info] Lean Exam Briefing
> **The Big Picture:** Week 8 builds a complete, five-year Discounted Cash Flow (DCF) valuation engine for **NovaTech Ltd.** (trading at $\text{Rs. } 160$), taking you from raw financial statements all the way to an intrinsic share price, a reality check on growth, and an Excel sensitivity model.
> **Read Time:** ~7 min | **Full Deep-Dive:** [Open Original Note](<../../Trimester 4/Applied Financial Analytics/Week 8 - Discounted Cash Flow Valuation.md>)

# The Big Picture: What This Week Is Really About

Imagine a friend asks you whether **NovaTech Ltd.**, trading at $\text{Rs. } 160$ per share on the NSE, is actually a bargain or overpriced. Checking its stock chart only tells you what the crowd is *currently* paying—not what the business is *worth*. In Week 7, you drew the conceptual line between market price and intrinsic value, separated Enterprise Value from Equity Value, and linked $\text{ROIC}$ and reinvestment to free cash flow. Week 8 turns all of that theory into a working valuation machine.

Think of this week as a five-stage assembly line where each stage solves a problem left behind by the previous one. First (`8.1`), you decide *which* cash flow actually belongs on the conveyor belt—unlevered firm-level cash ($\text{FCFF}$) or levered shareholder cash ($\text{FCFE}$)—and strip out accounting noise. Second (`8.2`), you clean up a distorted base year, project five years of cash flows, and check whether your growth story makes economic sense using $\text{ROIC}$. Third (`8.3`), you build a risk-adjusted discount rate ($\text{WACC}$) using CAPM so future rupees can be translated fairly into today's rupees. Fourth (`8.4`), you solve the "forever problem" with Terminal Value and bridge from total firm value down to a single per-share price. Finally (`8.5`), you wire the whole thing into a live, formula-driven spreadsheet (`AFA1_Week8_Lab_Data.xlsx`) so you can stress-test the assumptions instead of trusting one magic number.

```mermaid
flowchart LR
    A["8.1 Select Cash Flow (FCFF vs. FCFE)"] --> B["8.2 Normalize & Forecast (5-Year FCFF)"]
    B --> C["8.3 Estimate Hurdle Rate (CAPM & WACC)"]
    C --> D["8.4 Add Terminal Value & Bridge to Equity"]
    D --> E["8.5 Lab Model & Sensitivity (Share Price Range)"]
```

---

# 8.1 Picking the Right Cash Flow (FCFF vs. FCFE)

Every cash-generating asset—whether a factory project, a fixed-income bond paying scheduled coupons and principal, or an equity share—is fundamentally worth the present value of the cash it will hand you in the future. Before building the DCF engine, it helps to see where DCF sits among the three ways analysts value companies.

| Approach | Core Question / Mechanics | Primary Use Case |
| :--- | :--- | :--- |
| **Intrinsic (DCF & DDM)** | Discounts expected future free cash flows (DCF) or dividends plus sale price (DDM) at a risk-adjusted rate | Analytical benchmark independent of market mood |
| **Relative (Multiples)** | Applies peer ratios ($\text{EV}/\text{EBITDA}$, $\text{P}/\text{PAT}$) to the target's revenue, $\text{EBITDA}$, or earnings | Quick market pricing checks across comparable firms |
| **Asset-Based (Liquidation)** | Estimates auction value of tangible assets; destroys brand and going-concern value | Bankruptcy or distressed liquidation |

DCF is the gold standard in class because it forces every belief—growth, margins, taxes, reinvestment, risk, and steady-state fade—out into the open where it can be audited.

## Turning Accounting Statements into Actual Cash

Here is the first hurdle: DCF discounts *cash*, not accrual accounting earnings. So you pull free cash flow from three linked statements:
- **Income Statement (flow over a period):** Start at $\text{Revenue}$, subtract direct $\text{COGS}$ to get gross profit, subtract indirect $\text{SG\&A}$ to get $\text{EBITDA}$, subtract $\text{D\&A}$ to get operating profit ($\text{EBIT}$), subtract interest to get $\text{EBT}$, and subtract taxes to land at $\text{EAT}$ (also called Net Income or $\text{PAT}$).
- **Balance Sheet (point-in-time snapshot):** Matches tangible and intangible fixed assets plus current assets (receivables, inventory, cash) against long-term debt, current liabilities (trade payables, accrued expenses, short-term borrowings), and shareholders' equity (share capital plus retained earnings).
- **Cash Flow Statement (cash bridge):** Splits movement into **Cash Flow from Operations ($\text{CFO}$)**, **Investing ($\text{CFI}$)** (productive $\text{CapEx}$ and passive treasury investments), and **Financing ($\text{CFF}$)** (debt issuance/repayment, equity activity, interest, and dividends). Note that parked idle cash—like Maruti Suzuki holding liquid securities for future needs—is *excluded* from free cash flow because it is liquidity management, not operating cash consumption.

> [!warning] Watch Four Overloaded Accounting Terms
> - **Depreciation vs. Amortization vs. Loan Amortization:** Depreciation spreads the historical cost of *tangible* assets; intangible amortization spreads *finite-lived intangibles* (patents, licenses)—both are non-cash. **Loan amortization** is scheduled debt principal repayment—a real cash outflow.
> - **Goodwill:** Purely the accounting premium paid in an acquisition above identifiable net assets (e.g., paying $\text{Rs. } 500\text{ crore}$ for $\text{Rs. } 350\text{ crore}$ of net assets creates $\text{Rs. } 150\text{ crore}$ of goodwill).
> - **Capital vs. Working Capital vs. CapEx:** *Capital* means long-term funding (debt, preferred, equity). **Operating Net Working Capital ($\text{NWC}$)** is short-term cash tied up in receivables and inventory minus trade payables (excluding cash and short-term debt). **$\text{CapEx}$** is cash spent on long-lived productive assets.

Because accrual accounting records sales when invoiced and costs when incurred, **changes in working capital ($\Delta\text{NWC}$)** push and pull real cash. In the quick working-capital example, when accounts receivable rise by $\text{Rs. } 2\text{ crore}$ (from $10$ to $12$), uncollected sales act as a $\text{Rs. } 2\text{ crore}$ cash *outflow*; when trade payables rise by $\text{Rs. } 2\text{ crore}$ (from $8$ to $10$), unpaid vendor bills act as a $\text{Rs. } 2\text{ crore}$ cash *inflow*. So $\Delta\text{NWC} > 0$ absorbs cash and gets subtracted from free cash flow, while $\Delta\text{NWC} < 0$ releases cash.

## Unlevered (FCFF) vs. Levered (FCFE)

Once you know what cash looks like, you face a crucial fork in the road: are you measuring cash for *all* investors (before debt), or just common shareholders (after debt)?

- **Free Cash Flow to the Firm ($\text{FCFF}$)** is **unlevered**—cash available to *all* capital providers (debt holders, preferred stockholders, common shareholders) after operating taxes, $\text{CapEx}$, and $\Delta\text{NWC}$. It completely ignores how the firm is financed. (For a healthy going concern, you pool everyone's cash together; strict claim priority—taxes, employees, secured/unsecured lenders, preferred, equity—only matters in liquidation cases like Kingfisher Airlines.)
- **Free Cash Flow to Equity ($\text{FCFE}$)** is **levered**—the leftover cash belonging strictly to common shareholders after reinvestment, after-tax interest (and any preferred dividends), and **net borrowing** (new debt issued minus principal repaid).

To catch arithmetic slips, analysts compute $\text{FCFF}$ through **two independent routes** and check that they match:

$$
\text{FCFF} = \text{EBIT}(1 - t) + \text{D\&A} - \text{CapEx} - \Delta\text{NWC}
$$

In plain English, **Route 1** starts with after-tax operating profit ($\text{NOPAT}$), adds back non-cash $\text{D\&A}$, and subtracts the cash reinvested into fixed assets ($\text{CapEx}$) and working capital ($\Delta\text{NWC}$). **Route 2** starts from reported $\text{CFO}$ instead: it adds back after-tax interest $\text{Interest}(1 - t)$ (skipped if interest sits inside financing cash flows under IFRS) and subtracts $\text{CapEx}$. From there, converting firm cash to equity cash is one simple bridge:

$$
\text{FCFE} = \text{FCFF} - \text{Interest}(1 - t) + \text{Net Borrowing}
$$

In plain English, start with total operating cash, pay the *net-of-tax* interest bill (since interest is tax-deductible, creating an **interest tax shield**—at $t = 25\%$, $\text{Rs. } 200\text{ crore}$ of interest saves $\text{Rs. } 50\text{ crore}$ in taxes, leaving $\text{Rs. } 150\text{ crore}$ real cost), and add any fresh cash borrowed net of repayments.

## The Matching Rule: Never Mix Your Pairs

The single most sacred rule in DCF is matching the cash flow to the discount rate that reflects its exact risk and claimholders:

| Dimension | Firm-Level Path ($\text{FCFF}$) | Equity-Level Path ($\text{FCFE}$) |
| :--- | :--- | :--- |
| **Matched Discount Rate** | $\text{WACC}$ $\to$ gives **Enterprise Value** (then subtract Net Debt & preferred) | $k_e$ $\to$ gives **Equity Value** directly |
| **Capital Structure** | Shifts or restructuring planned | Stable, predictable debt ratio long-term |
| **Best Used For** | M&A, private equity, LBOs, evolving firms (like NovaTech) | Mature, steady-leverage payers (like regulated utilities) |

*(Watch the overloaded phrase "discount rate": it means $\text{WACC}$ for firm DCF, $k_e$ for equity DCF/DDM, and $r_f$ inside Week 6's risk-neutral binomial lattice.)* Mismatching pairs wrecks valuations: discounting a zero-growth $\text{Rs. } 1{,}000\text{ crore}$ $\text{FCFF}$ at $k_e = 14.0\%$ instead of $\text{WACC} = 12.7\%$ chops value from $\text{Rs. } 7{,}874\text{ crore}$ down to $\text{Rs. } 7{,}143\text{ crore}$ (over $\text{Rs. } 730\text{ crore}$ understated). Going the other way—discounting riskier $\text{FCFE}$ at the cheaper blended $\text{WACC}$—*overstates* Equity Value.

**NovaTech FY2025 Reconciliation Takeaway:** Both Route 1 (from $\text{EBIT} = \text{Rs. } 1{,}280\text{ cr}$) and Route 2 (from $\text{CFO} = \text{Rs. } 630\text{ cr}$) reconcile cleanly at $\text{FCFF} = \text{Rs. } 320\text{ crore}$—a painful $23\%$ drop from FY2024's $\text{Rs. } 414\text{ crore}$, driven by a huge $\text{Rs. } 500\text{ crore}$ working-capital surge. Yet **$\text{FCFE}$ came in at $\text{Rs. } 420\text{ crore}$** ($\text{Rs. } 100\text{ crore}$ *higher* than $\text{FCFF}$, down only $13\%$ from FY2024) purely because net borrowing ($\text{Rs. } 250\text{ crore}$) outpaced after-tax interest ($\text{Rs. } 150\text{ crore}$). That is why analysts always inspect $\text{FCFF}$ first: fresh debt can make $\text{FCFE}$ look healthy even while operations stumble.

---

# 8.2 Building and Sanity-Checking the Five-Year Forecast

Once you see why FY2025's $\text{FCFF}$ dropped to $\text{Rs. } 320\text{ crore}$, a new headache shows up: if you blindly extrapolate from that bruised base year, you massively undervalue NovaTech. That is why forecasting begins with **baseline normalisation**—stripping out temporary one-off spikes (like the abnormal $\text{Rs. } 500\text{ crore}$ $\Delta\text{NWC}$ jump) to reveal recurring cash power. Replace that spike with a normal sales-linked working-capital step, and normalized FY2025 $\text{FCFF}$ snaps up near **$\text{Rs. } 730\text{ crore}$**—making the jump to FY2026's $\text{Rs. } 833\text{ crore}$ look natural rather than magical.

## The Five Operating Drivers (Explicit Horizon: FY2026–FY2030)

A DCF splits time into two chapters: an **explicit forecast horizon** (five years modeled line by line) and a **steady-state fade** (`8.4`). NovaTech's five-year story runs on five simple driver assumptions anchored off FY2025 revenue of $\text{Rs. } 8{,}000\text{ crore}$:

| Operating Driver | NovaTech Assumption | Key Intuition / Exam Point |
| :--- | :--- | :--- |
| **1. Revenue Growth** | $11\%, 11\%, 10\%, 9\%, 8\%$ | **Growth decay** reflects natural market saturation |
| **2. $\text{EBIT}$ Margin** | Flat at $16.0\%$ of sales | **Margin normalization** avoids fantasy perpetual expansion |
| **3. Effective Tax Rate ($t$)** | Held at $25.0\%$ | Effective rate can differ from headline statutory rate |
| **4. $\text{D\&A}$ and $\text{CapEx}$** | $\text{D\&A} = 4.0\%$; $\text{CapEx} = 5.5\%$ | Positive net $\text{CapEx}$ ($1.5\%$ of sales, $\text{Rs. } 812\text{ cr}$ total) builds capacity |
| **5. $\text{NWC}$ Intensity** | $11.25\%$ of ending revenue | Anchors annual $\Delta\text{NWC}_t = \text{NWC}_t - \text{NWC}_{t-1}$ |

*(Quick overloaded-term check: **margin** here means operating profit per rupee of sales, not valuation "margin of safety" or brokerage margin borrowing.)* Notice the long-run physics of driver 4: at maturity, $\text{CapEx}$ must converge toward $\text{D\&A}$ (**CapEx-to-D\&A convergence**). A firm cannot run $\text{CapEx} < \text{D\&A}$ forever—negative net investment would shrink its fixed assets toward zero and choke off sales.

**NovaTech Five-Year Forecast Takeaway:** Running those five drivers lifts $\text{FCFF}$ from **$\text{Rs. } 833.4\text{ crore}$ in FY2026** straight up to **$\text{Rs. } 1{,}233.8\text{ crore}$ in FY2030** (with FY2030 $\text{EBITDA}$ reaching $\text{Rs. } 2{,}552.8\text{ crore}$). Why does cash flow keep climbing even as growth slows from $11\%$ to $8\%$? Because $8\%$ growth on a much bigger $\text{Rs. } 11{,}818\text{ crore}$ revenue base throws off far more absolute profit than $11\%$ on $\text{Rs. } 8{,}000\text{ crore}$, while slowing growth eases how much extra cash gets trapped in $\Delta\text{NWC}$ each year.

## The ROIC Reality Check: Can the Firm Actually Earn That Growth?

Here is where great analysts separate themselves from spreadsheet button-pushers. You cannot just type "11% growth" into Excel without checking whether the firm is reinvesting enough money to buy it. That link is the **Fundamental Growth Rule**:

$$
g \approx \text{Reinvestment Rate} \times \text{ROIC}, \qquad \text{Reinvestment Rate} = \frac{(\text{CapEx} - \text{D\&A}) + \Delta\text{NWC}}{\text{NOPAT}}
$$

In plain English, sustainable operating-profit growth equals the share of after-tax operating profit you plow back into net fixed assets and working capital, multiplied by the return you earn on that capital ($\text{ROIC}$). Reinvest $50\%$ of profits at a $20\%$ $\text{ROIC}$, and you earn $10\%$ growth. *(Don't confuse these near-term explicit growth rates with the perpetual terminal $g$ in `8.4`, which is capped by long-run nominal GDP growth.)*

Now watch what happens when we audit NovaTech's own forecast:
- Aggregate $\text{ROIC}$ rises from **$20.0\%$ (FY2025) to $\approx 25\%$ (FY2030)** even as growth tapers.
- Yet NovaTech's **reinvestment rate averages only $\approx 20\%$** ($21.8\%$ in FY2026, $19.4\%$ in FY2030).
- Divide growth by reinvestment rate, and the spreadsheet is secretly assuming *new* capital earns **$55\%$ incremental $\text{ROIC}$** at $11\%$ growth and **$40\%$** at $8\%$ growth—far above its $20\%\text{--}25\%$ average!

> [!note] Four Remedies When a Forecast Fails the ROIC Audit
> 1. **Defend it** with real competitive evidence—pricing power, brand moats, or **digital operating leverage** (fixed tech platforms scaling cleanly, distinct from *financial leverage*).
> 2. **Lower revenue growth** to fit realistic $\text{ROIC}$ and market limits.
> 3. **Raise $\text{CapEx}$ intensity** to fund the physical assets needed for growth.
> 4. **Model $\text{NWC}$ efficiency gains** explicitly if receivables or inventory truly turn faster.

That wraps up the six-step forecasting pipeline (normalize → ground drivers → apply growth decay → project $\text{FCFF}$ → audit via $\text{ROIC}$ → stress-test driver sensitivities) and gives you a five-point pre-submission audit checklist before touching the discount rate.

---

# 8.3 Estimating the Cost of Capital (CAPM and WACC)

A rupee arriving in FY2030 is worth much less than a rupee in your hand today—not just because of inflation, but because of **opportunity cost**: the return you give up by locking cash in NovaTech instead of an equally risky market alternative. Under the **year-end timing convention**, each future cash flow $\text{CF}_t$ is shrunk by a discount factor $1/(1+r)^t$, where $r$ combines the risk-free rate and a risk premium. *(Remember Week 7's distinction: $\text{ROIC}$ is the firm's internal accounting return on capital; $r$ is the external market hurdle rate investors demand.)*

Because we chose unlevered $\text{FCFF}$, the matching discount rate must blend every investor group's required return:

1. **Cost of Equity ($k_e$) via CAPM:** Common shareholders are **residual claimants**—paid last and absorbing losses first—so they demand the highest return. CAPM prices *only* **systematic (non-diversifiable) risk** (economy-wide shocks like recessions or rate cycles), ignoring **idiosyncratic risk** (firm-specific mishaps that diversified portfolios eliminate for free):

$$
k_e = R_f + \beta \times \text{ERP} = R_f + \beta \times (R_m - R_f)
$$

In plain English, shareholders start with the **risk-free rate ($R_f$)** (proxied by a 10-year Government of India bond yield) and add the market's **Equity Risk Premium ($\text{ERP}$)** scaled by **$\beta$**—the OLS regression slope measuring how strongly the stock swings with the market benchmark (e.g., Nifty 50). Defensive stocks have $\beta < 1$; cyclical stocks have $\beta > 1$ (so $\beta = 1.4$ amplifies a $\pm 10\%$ market swing into $\pm 14\%$).

2. **After-Tax Cost of Debt ($k_{d,\text{after-tax}}$):** Lenders charge $R_f$ plus a credit spread, approximated from statements as $k_d = \text{Interest Expense}/\text{Total Debt}$. Because interest is tax-deductible, the true net cost drops by the tax shield to $k_d(1 - t)$.
3. **Cost of Preferred Stock ($k_p$):** Preferred shares are hybrids paying a fixed dividend ahead of common equity—and crucially, those dividends are *not* tax-deductible, so $k_p$ gets **no** $(1 - t)$ discount.

Now blend all three pools into the **Weighted Average Cost of Capital ($\text{WACC}$)**:

$$
\text{WACC} = w_e \, k_e + w_d \, k_d (1 - t) + w_p \, k_p
$$

In plain English, $\text{WACC}$ is the average required return across every rupee of funding, weighted by each source's share of total **market** value ($V = E + D + P$, dropping the $w_p$ term when there is no preferred stock).

> [!warning] Never Use Book-Value Weights in WACC
> Always compute weights from **current market values** ($\text{Share Price} \times \text{Shares}$), never historical balance-sheet book equity. For profitable firms where market equity exceeds book equity, using smaller book equity understates expensive equity weight ($w_e$), overstates cheaper debt weight ($w_d$), artificially depresses $\text{WACC}$, and **overvalues** the business.

**Worked Examples Takeaway:**
- **Three-Source WACC Example:** A firm funded $50\%$ equity ($k_e = 12\%$), $40\%$ debt ($k_d = 10\%$, $t = 30\% \to 7\%$ after-tax), and $10\%$ preferred ($k_p = 8\%$, no tax shield) lands at **$\text{WACC} = 9.6\%$**.
- **NovaTech's WACC & Explicit PV:** With $R_f = 7.0\%$, $\beta = 1.4$, and $\text{ERP} = 5.0\%$, $k_e = 14.0\%$. Debt interest of $\text{Rs. } 200\text{ cr}$ on $\text{Rs. } 2{,}000\text{ cr}$ debt gives $k_d = 10.0\%$, or $7.5\%$ after the $25\%$ tax shield. At market value, equity is $50\text{ cr} \times \text{Rs. } 160 = \text{Rs. } 8{,}000\text{ cr}$ ($80\%$) and debt is $\text{Rs. } 2{,}000\text{ cr}$ ($20\%$), giving **$\text{WACC} = 12.7\%$** (neatly sandwiched between $7.5\%$ and $14.0\%$). Using lower book equity would drag $\text{WACC}$ down (illustrated in class as dropping to $11.5\%$, or $12.38\%$ at $\text{Rs. } 6{,}000\text{ cr}$ book equity) and inflate firm value. Discounting FY2026–FY2030 $\text{FCFF}$ at $12.7\%$ gives an **explicit 5-year PV of $\text{Rs. } 3{,}565\text{ crore}$**—and notice a neat quirk: annual PVs *fall* from $\text{Rs. } 739.5\text{ cr}$ to $\text{Rs. } 678.6\text{ cr}$ even as nominal cash flows rise, because the $12.7\%$ compounding discount rate outpaces the $9\%\text{--}11\%$ cash-flow growth rate.

---

# 8.4 Terminal Value and the Bridge to Share Price

Hold on—look at the gap we just hit: NovaTech's five-year explicit PV is only **$\text{Rs. } 3{,}565\text{ crore}$**, yet its stock market cap *alone* is $\text{Rs. } 8{,}000\text{ crore}$! That is the **Terminal Value paradox**: unlike a bond that expires, a healthy company is a going concern living far beyond year 5. In NovaTech's DCF, those first five years represent only **$28\%$** of Enterprise Value—the remaining **$72\%$** sits in **Terminal Value ($\text{TV}_N$)**, compressing year 6 through infinity into a single lump sum at the end of year $N$.

Because nobody can model line items to infinity, Terminal Value assumes the firm reaches a **steady state** at year $N$: growth settles to a constant perpetual rate $g$, margins stabilize at equilibrium, $\text{CapEx}$ converges toward $\text{D\&A}$, and $\text{ROIC}$ plateaus sustainably.

## Two Ways to Estimate Terminal Value

Remember the Dividend Discount Model (DDM) infinite regress—today's price depends on future dividends plus a future sale price, which depends on *further* dividends? Perpetuities close that loop. A zero-growth preferred share paying $D_p$ forever is simply $D_p / k_p$ (e.g., $\$5 / 0.08 = \$62.50$). When cash flows grow forever at rate $g$ starting one year *after* year $N$, the geometric series collapses (provided $g < \text{WACC}$) to the **Gordon Growth Model**:

$$
\text{TV}_N = \frac{\text{FCFF}_{N+1}}{\text{WACC} - g} = \frac{\text{FCFF}_N(1 + g)}{\text{WACC} - g}, \qquad \text{PV}(\text{TV}) = \frac{\text{TV}_N}{(1 + \text{WACC})^N}
$$

In plain English, take the *next* year's cash flow (year $N+1$), divide by the net spread between your hurdle rate and perpetual growth, and then discount that lump sum all the way back $N$ years to today.

| Terminal Value Method | How It Works | Key Strength vs. Risk |
| :--- | :--- | :--- |
| **Gordon Growth (Perpetuity)** | $\text{FCFF}_N(1+g) / (\text{WACC} - g)$ | Purely intrinsic anchor; explodes hyperbolically as $g \to \text{WACC}$ |
| **Exit Multiple** | $\text{EBITDA}_N \times (\text{EV}/\text{EBITDA})_{\text{exit}}$ | Easy market sanity check; imports current market euphoria/distress into an intrinsic DCF |

**How high can $g$ be?** Economically, **$g \le g_{\text{nominal GDP}}$**. Any firm growing faster than the whole economy forever would eventually become larger than the economy itself. Developing markets carry higher long-run nominal GDP ceilings (India: $7.5\%\text{--}8.5\%$) than mature ones (US: $1\%\text{--}2\%$). Even booming sectors—like India's passenger vehicle market ($10\%\text{--}20\%$ household penetration vs. $80\%\text{--}90\%$ in the US, projected $9.3\%$ CAGR from $\$71.5\text{B}$ in 2025 to $\$133\text{B}$ in 2032)—must eventually cool to GDP pace in perpetuity. Best practice anchors Terminal Value with Gordon Growth and checks its **Implied Exit Multiple** ($\text{TV}_{N,\text{Gordon}} / \text{EBITDA}_N$) against market peers.

> [!warning] Two Classic Terminal Value Mistakes
> 1. **Forgetting the $(1 + g)$ step-up:** Dividing $\text{FCFF}_N$ instead of $\text{FCFF}_{N+1}$ understates Terminal Value.
> 2. **Forgetting to discount $\text{TV}_N$:** Adding $\text{TV}_N$ (measured at year $N$) directly to $t = 0$ present values massively inflates Enterprise Value.

## Bridging Enterprise Value to a Per-Share Price

Add the discounted explicit cash flows to the discounted Terminal Value and you get **Enterprise Value ($\text{EV}$)**—the pie belonging to *all* capital providers. To isolate what belongs solely to common shareholders, subtract prior claims and add unrestricted cash (which offsets debt an acquirer takes on):

$$
\text{Equity Value} = \text{EV} - \text{Net Debt} - \text{Preferred Stock} \qquad (\text{Net Debt} = \text{Total Debt} - \text{Cash})
$$

In plain English, take total firm value, pay off lenders (net of cash sitting in the bank) and preferred holders (plus minority interest if present), and divide the remainder by shares outstanding (using diluted shares if options or convertibles exist) to get **Intrinsic Value per Share**. *(If you used the direct $\text{FCFE}$ path instead, discounting $\text{FCFE}$ at $k_e$ gives Equity Value directly—no Net Debt subtraction needed.)*

Keep two real-world cautions in mind before celebrating a "$+20\%$ upside" (like $\text{Rs. } 1{,}200$ intrinsic value vs. $\text{Rs. } 1{,}000$ price): first, markets have **no guaranteed convergence timeline**—if investors reject your growth assumptions, a stock can stay cheap indefinitely; second, grounding valuation in normalized free cash flows protects you against **earnings quality traps**, where reported $\text{PAT}$ is padded with one-off "other income" (common ahead of IPOs) or outright fraud (like Satyam in 2007–2008).

**NovaTech Final Valuation & Sensitivity Takeaway:** At $g = 5.0\%$, $\text{FCFF}_{2031} = \text{Rs. } 1{,}296\text{ cr}$ generates $\text{TV}_5 = \text{Rs. } 16{,}825\text{ cr}$, whose present value ($\text{Rs. } 9{,}254\text{ cr}$) is **$72.2\%$ of $\text{EV}$** ($\text{Rs. } 12{,}820\text{ cr}$). Subtracting Net Debt ($\text{Rs. } 2{,}000 - \text{Rs. } 400 = \text{Rs. } 1{,}600\text{ cr}$) and dividing by $50\text{ cr}$ shares lands at **$\text{Rs. } 224$/share** ($+40.2\%$ above $\text{Rs. } 160$).

| Valuation Method / $g$ Check | Terminal Value Share | Intrinsic Value / Share | Verdict vs. $\text{Rs. } 160$ Market Price |
| :--- | :---: | :---: | :--- |
| **Gordon Growth ($g = 3.0\%$)** | $66.9\%$ | $\text{Rs. } 183$ | Still above market |
| **Gordon Growth ($g = 5.0\%$, Base)** | $72.2\%$ | $\text{Rs. } 224$ | $+40.2\%$ upside; implied $6.6\times$ $\text{EV}/\text{EBITDA}$ |
| **Exit Multiple ($6.0\times$ FY2030 $\text{EBITDA}$)** | — | $\text{Rs. } 208$ | Closely confirms $g = 5.0\%$ base |
| **Peer $\text{P/E}$ Indication** | — | $\text{Rs. } 228$ | Consistent $30\%\text{--}40\%$ gap |
| **Gordon Growth ($g = 7.0\%$ / $10.0\%$)** | $78.1\%$ / $88.6\%$ | $\text{Rs. } 294$ / $\text{Rs. } 592$ | Convex blow-up; $10\%$ is unrealistic |

Look how cleanly the whole story ties together: three methods cluster at $\text{Rs. } 208\text{--}\text{Rs. } 228$, well above $\text{Rs. } 160$. Yet remember the `8.2` $\text{ROIC}$ audit—the forecast quietly assumed $\text{ROIC}$ jumps from $20\%$ to $25\%$. Strip out that efficiency gain, and intrinsic value slides back toward $\text{Rs. } 160$. That gap isn't a glitch; it pinpoints the *exact* bet the market is debating.

---

# 8.5 Inside the Spreadsheet Lab (NovaTech DCF Architecture)

The Experiential Learning Lab (`AFA1_Week8_Lab_Data.xlsx`) translates NovaTech's valuation into a live, auditable model across three clean sheets: **`ReadMe`** (parameters, roadmap, legend), **`NovaTech Data`** (read-only market inputs and five-year projections), and **`Value`** (active calculation canvas). Strict modeling discipline keeps errors out: **yellow** cells hold user formulas, **blue** cells hold pre-built references, and a single **orange** input cell (`B4`) controls perpetual growth $g$ ($5.0\%$ base). Dollar-anchored absolute references (`$B$12` for $\text{WACC}$, `$B$11` for $t$) let formulas drag cleanly across FY2026–FY2030 with zero hardcoded outputs.

The **`Value`** sheet runs in four stages:
- **Part A ($\text{WACC}$):** Links `NovaTech Data` to calculate $k_e = 14.0\%$, after-tax $k_d = 7.5\%$, market weights ($80\%/20\%$), and $\text{WACC} = 12.7\%$.
- **Part B (Cash Flows to Share Price):** Discounts FY2026–FY2030 $\text{FCFF}$ to $\text{Rs. } 3{,}565\text{ cr}$, computes $\text{TV}_5$ and $\text{PV}(\text{TV})$, bridges $\text{EV}$ ($\text{Rs. } 12{,}820\text{ cr}$) to **$\text{Rs. } 224.4$/share** ($+40.2\%$ gap), and flags TV's $72.2\%$ share.
- **Part C (Growth Sensitivity Sweep):** Varies orange cell `B4` across $g \in \{3\%, 4\%, 5\%, 6\%, 7\%\}$, showing each $\pm 1\text{ pp}$ shift swings value by **$\text{Rs. } 18\text{--}\text{Rs. } 40$/share**—proving DCF gives a *range*, not a razor-sharp point truth.
- **Optional Stretch (Exit Multiple):** Swaps Gordon Growth for $6.0\times$ FY2030 $\text{EBITDA}$ to verify **$\text{Rs. } 208$/share**.

| Risk-Testing Tool | What It Varies | Key Distinction |
| :--- | :--- | :--- |
| **One-Way Sensitivity Test** | One input at a time (e.g., $g$ in `B4`), holding others fixed | Isolates single-driver impact |
| **Scenario Analysis** | Bundles coherent multi-variable regimes | Models realistic joint stories |
| **Monte Carlo Simulation** | Randomly samples inputs jointly | Generates full probability distributions |

> [!summary] Where Week 8 Leads Next
> Because **$72.2\%$** of NovaTech's value rests on terminal assumptions, **Week 9** triangulates this firm-level DCF against equity-level dividend/$\text{FCFE}$ models and peer multiples ($\text{P/E}$, $\text{P/B}$, $\text{EV}/\text{EBITDA}$, $\text{EV}/\text{Sales}$), and **Week 10** upgrades standalone percentage-of-sales forecasts into a fully integrated three-statement model.

---

# Exam Cheat Sheet: Key Points to Write

## Key Terms & Plain-English Meanings

| Term / Acronym | Plain-English Meaning |
| :--- | :--- |
| **$\text{FCFF}$ / $\text{FCFE}$** | Unlevered cash flow for *all* capital providers ($\text{FCFF}$) vs. levered residual cash flow for common shareholders after net borrowing ($\text{FCFE}$) |
| **$\text{NOPAT}$** | $\text{EBIT}(1 - t)$: operating profit left after unlevered corporate taxes |
| **$\Delta\text{NWC}$** | Change in operating working capital (receivables + inventory − trade payables); positive $\Delta\text{NWC}$ *consumes* cash |
| **Interest Tax Shield** | Tax saved because interest expense is deductible; reduces debt cost from $k_d$ to $k_d(1 - t)$ |
| **Baseline Normalisation** | Stripping one-off balance-sheet distortions (like FY2025's $\text{Rs. } 500\text{ cr}$ $\Delta\text{NWC}$ spike) before forecasting |
| **CapEx-to-D\&A Convergence** | Maturity rule where $\text{CapEx}$ approaches $\text{D\&A}$ so the fixed-asset base stops expanding (or shrinking) perpetually |
| **$\text{ROIC}$ & Reinvestment Rate** | $\text{NOPAT}/\text{Invested Capital}$ and $[(\text{CapEx} - \text{D\&A}) + \Delta\text{NWC}]/\text{NOPAT}$; linked via $g \approx \text{RR} \times \text{ROIC}$ |
| **CAPM / $\beta$ / $\text{ERP}$** | $k_e = R_f + \beta(R_m - R_f)$; prices only systematic (non-diversifiable) market risk |
| **$\text{WACC}$** | Market-value-weighted blend of $k_e$, after-tax $k_d$, and $k_p$ (preferred gets *no* tax shield) |
| **Terminal Value ($\text{TV}_N$)** | Lump sum at year $N$ capturing post-horizon steady-state cash flows via Gordon Growth or Exit Multiple |
| **Net Debt** | Total Debt minus unrestricted Cash; subtracted from $\text{EV}$ (along with preferred/minority interest) to reach Equity Value |
| **Goodwill** | Acquisition premium paid above the fair value of identifiable net assets on the Balance Sheet |

## If Asked in the Exam

1. **Compare $\text{FCFF}$ vs. $\text{FCFE}$ (and Matching):** Define unlevered vs. levered, show both $\text{FCFF}$ routes (from $\text{EBIT}$ and $\text{CFO}$) plus the $\text{FCFF}$–$\text{FCFE}$ bridge, state the matching rule ($\text{FCFF} \leftrightarrow \text{WACC}$, $\text{FCFE} \leftrightarrow k_e$), explain why rising debt can inflate $\text{FCFE}$ while operations weaken (NovaTech FY2025), and name when each is preferred (M&A/LBO/shifting leverage vs. stable-leverage utilities).
2. **Explain How to Build & Audit a 5-Year Forecast:** Start with baseline normalization, list the five operating drivers (growth decay, margin normalization, effective tax, $\text{D\&A}$/$\text{CapEx}$, $\text{NWC}$ intensity), apply the Fundamental Growth Rule ($g \approx \text{RR} \times \text{ROIC}$) to spot impossible implied incremental returns (NovaTech's $40\%\text{--}55\%$), and list the four remedies (defend with moats/digital operating leverage, cut growth, raise $\text{CapEx}$, improve $\text{NWC}$).
3. **Justify WACC Inputs & Market-Value Weighting:** Walk through CAPM (why only systematic $\beta$ is priced, not idiosyncratic risk), interest tax shield on debt, *no* tax shield on preferred stock, and why using lower book-value equity instead of market equity depresses $\text{WACC}$ and overstates $\text{EV}$.
4. **Analyze Terminal Value & Valuation Judgment:** Explain the Terminal Value paradox ($72.2\%$ of NovaTech's $\text{EV}$), state steady-state assumptions, contrast Gordon Growth (economic cap $g \le g_{\text{nominal GDP}}$; convexity as $g \to \text{WACC}$) with Exit Multiple (market-sentiment contamination), show the $\text{EV}$-to-Equity bridge, and explain why market price may ignore intrinsic value.
5. **Distinguish Sensitivity, Scenario, and Monte Carlo (Lab):** Reference `AFA1_Week8_Lab_Data.xlsx` (`ReadMe`, `NovaTech Data`, `Value`), color-coding/absolute references, why Part C sweeps orange cell `B4` across $g \in \{3\%\text{--}7\%\}$ ($\text{Rs. } 18\text{--}40$/share per $1\text{ pp}$), and how one-way sensitivity differs from multi-variable scenarios and random Monte Carlo sampling.

## Common Traps to Avoid

- **Mismatching cash flows and discount rates:** Discounting $\text{FCFF}$ at $k_e$ *understates* $\text{EV}$; discounting $\text{FCFE}$ at $\text{WACC}$ *overstates* Equity Value.
- **Getting fooled by $\text{FCFE}$ or accounting $\text{PAT}$:** Fresh net borrowing masks falling $\text{FCFF}$, and one-off "other income" (or fraud like Satyam) inflates $\text{PAT}$.
- **Using book-value weights or taxing preferred dividends:** Book equity lowers $\text{WACC}$ and inflates $\text{EV}$; preferred dividends get *zero* $(1-t)$ tax shield.
- **Botching Terminal Value mechanics:** Never omit the $(1+g)$ step-up ($\text{FCFF}_{N+1}$), never forget to discount $\text{TV}_N$ back $N$ periods by $\text{DF}_N$, and never set perpetual $g$ above long-run nominal GDP growth.
