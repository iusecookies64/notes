> [!info] Lean Exam Briefing
> **The Big Picture:** Week 13 turns the entire Applied Financial Analytics – I course into one real-world pitch—deciding whether Maruti Suzuki India Limited at Rs. 12,632 per share is a **Buy, Hold, or Sell** by linking historical statements, a five-year cash-flow forecast, multi-method valuation, and a Margin of Safety decision rule.
> **Read Time:** ~7 min | **Full Deep-Dive:** [Open Original Note](<../../Trimester 4/Applied Financial Analytics/Week 13 - Integrated Valuation Capstone.md>)

# The Big Picture: What This Week Is Really About

Imagine walking into an investment committee meeting where the portfolio manager drops a single question on the table: *"Maruti Suzuki sells over 24 lakh cars a year, makes over Rs. 14,400 crore in profit, and trades at Rs. 12,632 a share—about 27x trailing earnings. Are we buying, holding, or selling?"* That is the heart of Week 13. Big sales and a famous brand name tell you nothing about whether a stock is cheap or expensive. To defend a real verdict, you have to stop treating ratios, discounting, forecasting, and multiples as separate textbook chapters and run them as **one connected pipeline**.

This capstone stitches together all three parts of the course: **Part I (Weeks 1–3)** teaches you to read statements and separate core operations from balance-sheet clutter; **Part II (Weeks 4–6)** gives you discounting and risk-adjusted hurdle rates; and **Part III (Weeks 7–12)** gives you three-statement modelling, DCF, peer multiples, stress tests, and automated decision rules. Using **Maruti Suzuki's** NSE close on 18 November 2026 as the live case, the week walks through four story beats—plus an Excel lab that automates the whole thing.

First, you decode what the company's past three years *actually* say about quality and margins (`13.2`). Next, you translate management's strategic promises into a balanced five-year forecast that spits out Free Cash Flow to the Firm (`13.3`). Then you value those future cash flows with DCF and cross-check them against rival automakers' multiples (`13.4`). Finally, you shatter the illusion of a single "magic" share price with sensitivity grids, scenarios, and a strict Margin of Safety rule (`13.5`), before wiring the entire engine into a non-circular Excel workbook (`13.6`). Notice the golden rule running through every page: **process over point estimates**—a good model exposes what today's stock price quietly assumes about the future.

---

# 13.1 Capstone Overview: Bringing the Whole Toolkit Together

Before touching a spreadsheet, it helps to see the whole assembly line from raw annual report to boardroom recommendation:

```mermaid
flowchart LR
    A["13.2 Historical Story (FY24-FY26)"] --> B["13.3 5-Yr Forecast & FCFF"]
    B --> C["13.4 DCF vs. Peer Multiples"]
    C --> D["13.5 Stress Tests & MoS Verdict"]
    D --> E["13.6 Live Excel Workbook"]
```

Each stage solves a problem the previous stage leaves open. Reading historicals tells you whether the business is genuinely strong, but not what it is worth. A five-year forecast turns qualitative strategy into future cash flows, but still gives no share price. Valuation gives you numbers—yet DCF and peer multiples disagree wildly. Only stress-testing and a formal **Margin of Safety** rule convert conflicting estimates into an honest, falsifiable **Buy / Hold / Sell** memo.

---

# 13.2 Reading Financial Statements & Building the Story

Headline revenue is a great disguise. Maruti Suzuki's FY2026 sales hit **Rs. 1,83,266 crore** (up $30.0\%$ over two years)—but identical revenue growth can come from real customer demand, higher sticker prices, richer SUV mix, or a merger reshaping the accounting boundary. So before forecasting a single rupee, you separate **operational drivers** (unit volumes, pricing, mix, costs, factory reinvestment) from **financial structures** (cash piles, investments, debt, leverage). Blending the two confuses treasury management with factory excellence.

## The Four Pillars of Statement Analysis

1. **Revenue Mechanics (Volume vs. Price/Mix):** Revenue is simply physical vehicles sold multiplied by average revenue per vehicle (converting lakhs $\times$ Rs. lakh to Rs. crore by multiplying by $1{,}000$). Separating them matters because volume backed by real factory capacity is usually more durable than price hikes. Domestic and export sales also need separate lanes because they run on different pricing, currency, and demand cycles.
2. **Profitability Trends & Reporting Scope:** Growth only creates value if sales survive to become **EBITDA** (pre-tax operating profit before non-cash depreciation and amortisation) and **EBIT** (after subtracting D&A). Keep three look-alike terms straight: *depreciation* spreads out physical plant costs, *intangible amortisation* spreads out software or patents (both non-cash), while *loan amortisation* is actual cash principal repayment. Just as critical: check footnotes for **standalone vs. consolidated** scope shifts and **restatements**. Maruti's FY2025–FY2026 standalone statements were restated for the December 2025 merger of **Suzuki Motor Gujarat (SMG)**, pulling SMG's plants and D&A inside Maruti—while FY2024 stays pre-merger standalone.
3. **Capital Health (ROIC, Economic Profit & Cash Drag):** To judge factory productivity cleanly without debt or treasury cash muddying the water, compare after-tax operating profit (**NOPAT**) to operating **Invested Capital (IC)**:

   $$
   \text{ROIC} = \frac{\text{NOPAT}}{\text{IC}}, \qquad \text{Economic Profit Spread} = \text{ROIC} - \text{WACC}
   $$

   In plain English, **ROIC** asks how many rupees of operating profit the factories earn for every rupee tied up in them (fixed assets plus net working capital, or equivalently debt + equity minus cash & investments). Comparing it against **WACC** reveals whether the firm enjoys a **durable competitive moat**. Don't mix up the three "capitals": *IC* is the total operating-asset stock, *NWC* is short-term operating liquidity stock, and *CapEx* is the annual cash outflow buying fixed assets. And watch for **cash drag**: parking massive reserves in low-yielding treasury investments keeps insolvency risk tiny, yet drags headline **ROE** far below core **ROIC**.
4. **Enterprise Value vs. Market Cap:** A share bundles two things—the car-making factories and the net cash sitting in the bank. To compare companies fairly across different cash and debt levels, isolate core operations with **Enterprise Value (EV)**:

   $$
   \text{EV} = \text{Market Cap} + \text{Debt} - \text{Cash \& Non-Operating Investments}
   $$

   In plain English, buying the entire business means paying its stock-market price, taking on its debt, and pocketing its surplus cash. Also keep three "values" distinct: *Book Value* (backward-looking accounting equity), *Market Value* (live share price), and *Intrinsic Value* (present value of future cash flows).

## What Maruti's FY2024–FY2026 Numbers Actually Reveal

Running the four pillars on Maruti turns raw tables into a razor-sharp narrative:

- **Balanced growth, export spark:** Over two years, revenue rose $30.0\%$—split almost evenly between **volume ($+13.5\%$)** and **price/mix ($+14.5\%$)** as average realisation climbed from Rs. 6.60 lakh to Rs. 7.56 lakh per car (SUV mix!). Exports jumped $+22\%$ (to $4.48$ lakh units), nearly double domestic growth ($+12\%$ to $19.75$ lakh units).
- **Margins squeezed underneath:** On the restated post-SMG basis (FY2025 $\to$ FY2026), sales jumped $19.9\%$, yet EBITDA rose just $6.5\%$ and net profit barely moved ($+1.0\%$). EBITDA margin compressed by **$150$ bps** (from $13.2\%$ to $11.7\%$) due to raw-material inflation, while post-merger D&A jumped to Rs. 6,740 crore (vs. Rs. 3,022 crore pre-merger in FY2024).
- **Elite moat masked by a giant cash pile:** FY2026 core **ROIC hits $36.4\%$**—over $26$ percentage points above an initial $8\%$–$10\%$ hurdle rate. Yet debt is a tiny Rs. 102 crore while **Cash & Investments sit at Rs. 74,766 crore ($71\%$ of equity!)**, dragging headline **ROE down to $13.7\%$**.
- **Cash distorts multiples:** Because Maruti is so cash-rich, **Market Cap/EBITDA ($18.4\text{x}$)** mixes an equity numerator with an operating denominator and overstates the true operating multiple (**EV/EBITDA = $15.0\text{x}$**) by **$3.4\text{x}$**.

Once you know the history, you sanity-check **management guidance**. Maruti points to mid-teens FY2027 volume growth, **greenfield expansion** (brand-new plants, vs. *brownfield* upgrades) at **Kharkhoda and Hansalpur** ($5.0$ lakh units/year combined), and $35\%$ export growth—but those promises collide with raw-material inflation and heavy EV/capacity CapEx. Rather than accepting guidance at face value, you frame Base ($11.7\%$–$12.0\%$ steady margin), Downside ($10.5\%$), and Upside ($13.0\%$) cases to test what the live stock price already expects.

> [!warning] Don't Fall for Statement-Reading Traps
> Never equate topline growth with profit quality, forget to subtract surplus cash in EV multiples, compare pre-merger FY2024 directly to restated FY2025–FY2026, swallow management guidance uncritically, or project higher unit sales without funding the CapEx to build them.

---

# 13.3 Building the Integrated 5-Year Forecast & FCFF

Stories are wonderfully forgiving; double-entry accounting is ruthless. **Narrative-to-numbers discipline** forces every strategic claim—new plants, SUV mix, cost inflation, dealer credit—into explicit drivers inside a linked three-statement model (Income Statement, Balance Sheet, Cash Flow Statement) spanning FY2027–FY2031.

## Turning Story Claims into Realistic Drivers

Instead of copying last year's margin flat, the Base Case models real factory physics:

- **Ramp-up squeeze (Operating Leverage):** Opening new greenfield plants turns on fixed overheads (maintenance, utilities, engineering staff) immediately while output ramps slowly. That **operating leverage** (fixed production costs amplifying profit swings—unlike *financial leverage*, which comes from debt interest) temporarily depresses margins before scale kicks in. Maruti's EBITDA margin therefore dips to **$10.0\%$ in FY2027**, climbs to **$11.0\%$ in FY2028**, and settles at **$12.0\%$ in FY2029–FY2031**.
- **CapEx matches ambition:** To build capacity and EV tooling, CapEx starts at **$6.0\%$ of revenue** (FY2027–FY2028), tapers to **$5.5\%$** (FY2029), and eases to **$5.0\%$** (FY2030–FY2031), while D&A runs at $3.7\%$. Fixed assets roll forward mechanically: Opening + CapEx $-$ D&A.
- **Negative Net Working Capital superpower:** Most factories burn cash on inventory and receivables as they grow. Maruti flips the script: fast dealer advances plus extended supplier credit create **structurally negative NWC ($-7.59\%$ of revenue; Rs. $-13{,}904$ crore in FY2026)**. As sales grow, negative NWC gets *more* negative ($\Delta\text{NWC} < 0$), which actually **releases interest-free cash** funded by suppliers.

## Linking the Three Statements & Isolating FCFF

To close the Balance Sheet cleanly with zero circular headaches, **Cash & Investments** serves as the **balancing plug** (absorbing net cash inflows after CapEx and dividends), and the **Zero Balance Check** (`Fixed Assets + NWC + Cash − Debt − Equity = 0`) must hold identically in every forecast year. From there, you derive unlevered **Free Cash Flow to the Firm (FCFF)**:

$$
\text{FCFF}_t = \text{NOPAT}_t + \text{D\&A}_t - \text{CapEx}_t - \Delta\text{NWC}_t
$$

In plain English, FCFF is the cash left over for *all* capital providers (debt and equity) from core factory operations after adding back non-cash write-downs, paying for new plants, and funding (or harvesting) working capital.

> [!note] Two Golden Rules for Treasury Income
> 1. **Compute it on *opening* cash** (`yield × Cash_{t-1}`), not closing cash. That breaks the circular loop where closing cash affects interest, which affects profit, which changes closing cash.
> 2. **Keep it out of FCFF.** Treasury interest enters Net Profit (for the Balance Sheet and dividends), never unlevered NOPAT/FCFF—because you add the entire cash balance separately when bridging EV to Equity Value in Section `13.4`. Including it in FCFF would double-count the same cash.

## Non-Linear Scaling: Two Phases & Strategic Sanity Checks

In FY2027 alone, Base Case sales hit **Rs. 2,17,079 crore** and Net Profit hits Rs. 13,441 crore, yet **FCFF is only Rs. 7,836 crore**—because it excludes Rs. 4,486 crore of treasury income and pays for Rs. 13,025 crore of greenfield CapEx (well above Rs. 8,032 crore of D&A). Even better, look across all five years: while volume growth slows ($15\% \to 6\%$) and revenue grows at roughly **$10\%$ CAGR**, **FCFF more than doubles (Rs. 7,836 crore $\to$ Rs. 17,649 crore, $\sim 22\%$ CAGR)**. That jump happens because Maruti crosses from an **Intensive Growth Phase** (FY2027–FY2028: heavy CapEx, ramp-up margin dip) into a **Mature Harvest Phase** (FY2029–FY2031: $12\%$ margins, tapering CapEx).

One huge caution: **a zero balance check proves your math balances, not that your strategy makes sense.** By FY2031, idle cash swells to **Rs. 1,30,152 crore** and core ROIC climbs to **$47.7\%$**—begging for explicit capital-allocation choices (higher dividends, buybacks, or value-accretive projects beating WACC). And if supplier credit tightens (pushing NWC from $-7.59\%$ toward $-4.0\%$ of revenue), supplier-funded cash inflows abruptly flip into a cash-draining **working capital drag**.

---

# 13.4 Multi-Method Valuation: DCF vs. Comparable Multiples

Now the plot thickens. Running Maruti through three classic valuation tools against the live market price of **Rs. 12,632** yields a jaw-dropping **Rs. 5,102 spread ($>50\%$ gap)**: **DCF** says **Rs. 9,664**, **Peer P/E** says **Rs. 13,462**, and **Peer EV/EBITDA** says **Rs. 14,766**. Why do they disagree so wildly? Because they answer fundamentally different questions:

| Valuation Approach | Paradigm | Core Question It Answers | Key Dependency |
| :--- | :--- | :--- | :--- |
| **DCF (FCFF)** | Absolute / Intrinsic | What is the firm worth purely from its own future cash flows? | Internal FCFF, WACC, terminal growth $g$ (peer prices ignored) |
| **Peer P/E** | Relative (Equity-level) | What are investors paying per rupee of earnings across peers? | Assumes peers are fairly priced on average |
| **Peer EV/EBITDA** | Relative (Firm-level) | What are core operations worth per rupee of EBITDA, ignoring debt/cash mix? | Sector mood + explicit cash/debt bridge back to equity |
| **Market Price** | Live Consensus | What is the market willing to pay today? | Expectations, liquidity, sector momentum |

## Estimating the Hurdle Rate: CAPM & WACC

To discount future FCFFs, you blend the required return on equity ($k_e$, from CAPM: $r_f + \beta \times \text{ERP}$) and after-tax cost of debt by *market-value* weights:

$$
\text{WACC} = \left(\frac{E}{V}\right)k_e + \left(\frac{D}{V}\right)k_d(1 - T)
$$

In plain English, WACC is the minimum blended return every rupee of investor capital expects each year—and only debt gets the $(1-T)$ discount because interest is tax-deductible (**interest tax shield**), whereas dividends are not. Plugging in Maruti's inputs ($r_f = 7.0\%$, $\text{ERP} = 5.0\%$, and $\beta = 0.8$—showing lower systematic swing than the broad market thanks to resilient car demand) yields **$k_e = 11.0\%$**. Because equity is **$99.97\%$** of total capital ($D/V \approx 0.03\%$), debt barely registers and **WACC = $11.0\%$**.

## Intrinsic Value: 5-Year DCF & Four Guardrails

After discounting the five explicit FCFFs (FY2027–FY2031) at $11.0\%$ (**PV = Rs. 45,886 crore**), you capture everything after Year 5 with a **Gordon Growth Terminal Value** anchored to conservative long-run growth ($g = 5.0\%$, *not* the $22\%$ explicit-period CAGR):

$$
\text{TV}_5 = \frac{\text{FCFF}_5 \times (1 + g)}{\text{WACC} - g}
$$

In plain English, this treats Year 5's cash flow as a steady stream growing $5\%$ forever, discounted by the gap between required return and growth. That produces $\text{TV}_{2031} \approx \text{Rs. } 3{,}08{,}849\text{ crore}$ (an implied exit multiple of just **$8.1\text{x}$** FY2031 EBITDA—far cooler than today's $15\text{x}$–$19.5\text{x}$ market multiples) and **PV(TV) = Rs. 1,83,287 crore**. Adding explicit PV + PV(TV) gives **EV = Rs. 2,29,173 crore**. Bridge to equity by adding Rs. 74,766 crore of cash and subtracting Rs. 102 crore of debt (**Rs. 3,03,837 crore**), then divide by $31.44$ crore shares to get **Rs. 9,664 per share**—where net cash alone supplies **Rs. 2,375/share ($\sim 25\%$)**.

Crucially, the model passes all **four mandatory DCF validation guardrails**: (1) $g < \text{WACC}$ ($5.0\% < 11.0\%$), (2) positive $\text{FCFF}_5$ (Rs. 17,649 crore), (3) $\text{PV(TV)/EV}$ inside $[50\%, 85\%]$ (it's **$80.0\%$**), and (4) realistic terminal EBITDA margin ($12.0\%$, matching FY2024–FY2026 history). That proves the gap vs. Rs. 12,632 is real economics, not a broken formula.

## Relative Value: Comparable Peers & Why Averaging Is a Trap

Benchmarking strictly on a matched **FY2026 standalone basis** gives two peers: **Hyundai Motor India** (P/E $32.0\text{x}$, EV/EBITDA $19.5\text{x}$) and **Mahindra & Mahindra** (P/E $26.6\text{x}$, EV/EBITDA $16.7\text{x}$), averaging **$29.3\text{x}$ P/E** and **$18.1\text{x}$ EV/EBITDA**:

- **Peer P/E** lands straight on equity value per share: $29.3 \times \text{Rs. } 459.46 = \mathbf{Rs.\ 13{,}462}$.
- **Peer EV/EBITDA** lands on EV first, so you *must* add net cash before dividing by shares—giving **Rs. 14,766** (forgetting the cash bridge gives Rs. 12,391 and erases Rs. 2,375/share!).

> [!warning] Never Blindly Average Conflicting Models
> Averaging DCF (Rs. 9,664), P/E (Rs. 13,462), and EV/EBITDA (Rs. 14,766) produces **Rs. 12,631**—almost identical to the live share price! That looks neat, yet completely hides a $52.8\%$ war between standalone cash flows and stretched sector sentiment. Also never mix standalone Maruti against consolidated Mahindra (which bundles tractors, IT, and financial services), and remember a two-peer group is directional context—not statistical law.

---

# 13.5 Sensitivity, Scenarios & the Final Investment Call

Quoting "Rs. 9,664" without error bars commits **false precision**. Section `13.5` replaces a single fragile number with honest boundaries—using **sensitivity analysis** (moving one or two inputs *ceteris paribus*) and **scenario modelling** (bundling correlated operational drivers into coherent business stories).

## Ranking Levers: Tornado Chart & Macro Matrix

When you shock one lever at a time around the Base Case (Rs. 9,664) and sort the widest bars to the top (**Tornado Chart**), *operational discipline* swamps macro parameters (note: **pp** means percentage points, e.g., $6.0\% \to 7.0\%$ CapEx is $+1\text{ pp}$):

| Rank | Input Driver | Key Swing Around Base (Rs. 9,664) | Research Priority |
| :--- | :--- | :--- | :--- |
| **1** | **CapEx (% of rev)** | $\pm 1\text{ pp}$ = **$\pm$Rs. 1,355/share** (Rs. 2,710 total swing) | **Highest:** Watch plant & EV CapEx discipline |
| **2** | **EBITDA Margin** | $\pm 1\text{ pp}$ = **$\pm$Rs. 1,016/share** (Rs. 2,032 total swing) | **Highest:** Watch input inflation & pricing power |
| **3–4** | **Volume Growth / WACC** | WACC: Rs. 1,286 range; $-2\text{ pp}$ volume: $-$Rs. 767 | **Moderate:** Track ramp-up & interest rates |
| **5–6** | **Terminal $g$ / Realisation** | $g$: Rs. 1,034 range; Rev/car: smallest swing | **Lower:** Long-run anchor / secondary detail |

Crossing **WACC ($10\%$–$12\%$)** and **$g$ ($4\%$–$6\%$)** in a **$5 \times 5$ macro matrix** moves value from **Rs. 8,676** (tightening: $11.5\%, 4.5\%$) to **Rs. 11,045** (accommodative: $10.5\%, 5.5\%$), peaking at Rs. 13,114 in the extreme optimistic corner ($10.0\%, 6.0\%$). Stunning takeaway: **24 out of 25 macro combinations sit strictly below Rs. 12,632.**

## Bear, Base & Bull Scenarios — and the Football Field

Because weak demand squeezes both volumes and margins together, bundling correlated FY2027–FY2031 paths produces three clean stories (holding CapEx, WACC $= 11.0\%$, and $g = 5.0\%$ fixed):

| Scenario | Volume Path (FY27–FY31) | EBITDA Margin Path | FY31 FCFF (Rs. cr) | DCF Value / Share |
| :--- | :--- | :--- | ---: | ---: |
| **Bear** | $10\%, 5\%, 5\%, 4\%, 4\%$ | $9.5\% \to 10.5\%$ | $11{,}996$ | **Rs. 7,366** |
| **Base** | $15\%, 8\%, 7\%, 6\%, 6\%$ | $10.0\% \to 12.0\%$ | $17{,}649$ | **Rs. 9,664** |
| **Bull** | $17\%, 10\%, 8\%, 8\%, 7\%$ | $10.5\% \to 13.0\%$ | $21{,}766$ | **Rs. 11,348** |

Line up every intrinsic and relative band on a single **Football-Field Chart** against **Rs. 12,632**:
- **DCF Scenarios (Rs. 7,366–11,348)** and **DCF Macro (Rs. 8,676–11,045):** Market sits **above *both* entire bands** (even Bull falls Rs. 1,284 short!).
- **Peer P/E (Rs. 12,222–14,703):** Market sits inside, near the lower end.
- **Peer EV/EBITDA (Rs. 13,808–15,725):** Market sits *below* the entire band.

Translation: investors are anchoring Maruti to stretched Indian auto multiples—so if the whole sector undergoes a **de-rating**, relative multiples offer zero cushion.

## The Verdict: Margin of Safety, Triggers & Named Risks

Don't confuse *profit margin* (Income Statement efficiency) with **Margin of Safety (MoS)**—the valuation cushion between intrinsic value and market price:

$$
\text{MoS} = \frac{V_{\text{base}} - P_{\text{market}}}{V_{\text{base}}}
$$

In plain English, positive MoS means you're buying at a discount; negative MoS means you're overpaying. Under the formal rating rule (**BUY** $\ge +15\%$, **HOLD** between $-10\%$ and $+15\%$, **SELL** $\le -10\%$), Maruti comes out to **$(9{,}664 - 12{,}632)/9{,}664 = -30.7\%$**.

Notice the nuance behind a *value bargain*, a *value trap* (cheap for a broken reason), and what Maruti actually is: **an exceptional operating franchise ($36.4\%$ ROIC, net-cash fortress) trading as an overpriced stock.**

> [!summary] Final Capstone Recommendation Brief (18 Nov 2026)
> - **Rating:** **SELL** (MoS $= -30.7\%$ vs. Base DCF **Rs. 9,664** and market **Rs. 12,632**).
> - **Revision Triggers:** Upgrade to **Hold** if price drops to **Rs. 10,630** (MoS $= -10\%$) *or* full-year EBITDA margin stays **$> 13.0\%$**; upgrade to **Buy** at **Rs. 8,214** (MoS $= +15\%$).
> - **Named Downside Risks (vs. Base):** $+1\text{ pp}$ CapEx $\to$ **Rs. 8,309** ($-$Rs. 1,355); $-1\text{ pp}$ EBITDA margin $\to$ **Rs. 8,648** ($-$Rs. 1,016); $-2\text{ pp}$ volume growth $\to$ **Rs. 8,897** ($-$Rs. 767).

---

# 13.6 The Excel Capstone Lab: Turning Theory into a Live Workbook

The Experiential Learning workbook (`AFA1_Week13_Lab_Data.xlsx`) packs all four stages into a clean, auditable three-tab architecture:

- **`ReadMe`:** Case brief, data provenance (post-SMG restated standalone FY2026, $31.44$ crore shares, 18 Nov 2026 NSE closes), and conventions.
- **`Maruti Data`:** Read-only single source of truth holding historicals, 31 March 2026 balance sheet, scenario driver rows, constants, and peer multiples.
- **`Model`:** The four-part live engine (**Part A:** Forecast & Income Statement; **Part B:** Balance Sheet, Cash Flow & FCFF; **Part C:** WACC, DCF & Peer Multiples; **Part D:** Scenario Recording & Verdict).

A strict **four-colour rule** keeps everyone sane: **Grey** = constants/links to `Maruti Data`, **Blue** = worked FY2027 templates to drag across FY2028–FY2031, **Yellow** = pure dynamic formula targets (zero hardcoding), and **Orange (`Model!B4`)** = the master scenario switch (`1` Bear, `2` Base, `3` Bull).

Mechanically, the lab shines through five clean habits: `CHOOSE` switches all downstream statements off anchored `$B$4` in one click; revenue scales `Volume × Realisation × 1000` into Rs. crore; treasury income reads *opening* cash to stay non-circular; `SUMPRODUCT` discounts the five FCFFs cleanly before applying the **symmetric EV-to-Equity cash bridge** to both DCF and EV/EBITDA; and **Part D's audit protocol** cycles `B4` through `1`, `2`, and `3`, confirming **Row 31 Zero Balance Check $= 0$** and **PV(TV)/EV inside $[50\%, 85\%]$** under every scenario before resetting `B4` back to `2` (Base). That closes the full 13-week arc—from raw annual report to a live, boardroom-ready verdict.

---

# Exam Cheat Sheet: Key Points to Write

## Key Terms & Plain-English Meanings

| Term / Acronym | Plain-English Meaning |
| :--- | :--- |
| **Operational vs. Financial Drivers** | Factory economics (volume, mix, costs, CapEx) vs. treasury/capital choices (cash reserves, debt). |
| **NOPAT & Invested Capital (IC)** | Unlevered after-tax operating profit vs. net operating assets (Fixed Assets + NWC = Debt + Equity $-$ Cash). |
| **ROIC vs. WACC Spread** | Return earned per rupee in operations minus required investor hurdle rate; persistent positive spread signals a moat. |
| **Cash Drag on ROE** | Massive low-yielding cash dilutes headline ROE far below strong operating ROIC (Maruti: $13.7\%$ vs. $36.4\%$). |
| **Enterprise Value (EV)** | Market value of *core operating assets* (Market Cap + Debt $-$ Cash & Non-Operating Investments). |
| **Greenfield vs. Brownfield** | Building brand-new plants on new sites (Kharkhoda, Hansalpur) vs. upgrading existing facilities. |
| **Operating vs. Financial Leverage** | Profit swing from fixed plant overheads (ramp-up!) vs. profit swing from fixed debt interest. |
| **Negative NWC** | Collecting dealer advances fast and paying suppliers slowly; growth releases cash ($\Delta\text{NWC} < 0$). |
| **FCFF** | Unlevered cash flow from core operations left after reinvestment (excludes treasury income!). |
| **Balance Sheet Plug** | Cash & Investments line that absorbs annual cash inflows/outflows so Zero Balance Check $= 0$. |
| **Interest Tax Shield** | Debt cost gets multiplied by $(1 - T)$ in WACC because interest is tax-deductible; equity dividends are not. |
| **Gordon Growth TV** | Perpetuity estimate capturing all cash flows after the explicit 5-year forecast ($g < \text{WACC}$). |
| **Valuation Triangulation** | Comparing absolute DCF vs. relative peer multiples to diagnose divergence—never naively averaging them. |
| **False Precision** | Quoting a single point estimate (Rs. 9,664) without sensitivity/scenario bounds. |
| **Tornado Chart & pp** | Ranked one-way sensitivity chart; **pp** = percentage points (e.g., $6\% \to 7\%$ is $+1\text{ pp}$). |
| **Football-Field Chart** | Unified horizontal scale comparing DCF scenarios, macro sensitivity, P/E, and EV/EBITDA bands vs. market price. |
| **Margin of Safety (MoS)** | Percentage discount of market price below Base DCF intrinsic value; drives Buy ($\ge +15\%$) / Hold / Sell ($\le -10\%$). |
| **Value Bargain vs. Value Trap** | Cheap stock backed by strong ROIC/cash flows vs. cheap stock suffering structural business decay. |
| **Sector-Wide De-rating** | Multiple compression across an entire industry, wiping out relative-multiple "safety". |

## If Asked in the Exam

1. **"How do you separate business quality from stock attractiveness (e.g., Maruti Suzuki)?"**
   - Cite Part I diagnostics first (FY2024–FY2026 growth $+30\%$, $36.4\%$ ROIC, $26\text{ pp}+$ moat spread, near-zero debt, Rs. 74,766 crore cash drag explaining $13.7\%$ ROE), then contrast against intrinsic value (Rs. 9,664 DCF vs. Rs. 12,632 market, MoS $= -30.7\%$ $\to$ **SELL**). Conclude with the *overpriced quality franchise* thesis.
2. **"Why does FCFF grow much faster than revenue in a 5-year forecast, and how do you avoid circularity?"**
   - Explain the **phase transition** (Intensive Growth FY27–28 $\to$ Mature Harvest FY29–31: operating leverage restores margins $10\% \to 12\%$, CapEx tapers $6\% \to 5\%$, negative NWC releases cash), yielding $\sim 22\%$ FCFF CAGR vs. $\sim 10\%$ revenue CAGR. Explain computing treasury income on *opening* cash (breaks circularity) and excluding it from FCFF (avoids double-counting cash added in the EV-to-Equity bridge).
3. **"Reconcile why DCF, P/E, and EV/EBITDA disagree by over $50\%$—what should an analyst do?"**
   - Contrast absolute (cash flows, WACC, $g$) vs. relative (sector sentiment, matched standalone peers: Hyundai & Mahindra) paradigms. Mention the **four DCF guardrails** (all pass; PV(TV)/EV $= 80.0\%$, implied $8.1\text{x}$ exit multiple), warn against blindly averaging into Rs. 12,631, and explain reading the Football-Field Chart for **sector-wide de-rating risk**.
4. **"Design a defensible risk assessment and rating rule around a DCF output."**
   - Lay out the 4-stage pipeline: (1) Tornado ranking (CapEx $\pm$Rs. 1,355 and margin $\pm$Rs. 1,016 dominate), (2) $5 \times 5$ WACC-vs.-$g$ matrix (24/25 cells below Rs. 12,632; note it freezes operating flows), (3) correlated Bear/Base/Bull scenarios (Rs. 7,366–Rs. 11,348), and (4) MoS thresholds plus explicit **price triggers** (Hold Rs. 10,630, Buy Rs. 8,214), **fundamental catalyst** ($>13\%$ EBITDA margin), and rupee-quantified risks.
5. **"How do you engineer a dynamic, auditable Excel valuation workbook?"**
   - Outline the 3-tab separation (`ReadMe`, `Maruti Data`, `Model`), 4-colour convention, `CHOOSE` linked to anchored `$B$4`, opening-cash treasury income, `SUMPRODUCT` discounting, symmetric cash bridge, Zero Balance Check $= 0$, and Part D's Bear/Base/Bull audit cycle before resetting `B4` to `2`.

## Common Traps to Avoid

- **Forgetting the cash bridge (or double-counting cash):** Leaving net cash out of EV/EBITDA undervalues Maruti by Rs. 2,375/share; putting treasury income inside FCFF *and* adding cash in the EV bridge double-counts it.
- **Getting the negative NWC sign backwards:** When $\text{NWC} < 0$, rising revenue makes $\text{NWC}$ *more* negative ($\Delta\text{NWC} < 0$), so subtracting $\Delta\text{NWC}$ **adds** cash to FCFF.
- **Comparing mismatched reporting scopes:** Pre-merger FY2024 vs. post-SMG restated FY2025–FY2026 corrupts D&A/margin trends; standalone Maruti vs. consolidated Mahindra corrupts peer multiples.
- **Confusing a balanced spreadsheet with a good call:** Zero balance check $= 0$ doesn't catch unrealistic cash hoarding (Rs. 1,30,152 crore by FY2031), unverified guidance, or a *"great company = Buy at any price"* fallacy.
