> [!info] Beginner-Friendly Lean Notes
> **What This Week Answers:** Pulling together the entire 13-week finance toolkit on a real Indian giant—**Maruti Suzuki India Limited**—how do we go from raw annual reports to an audited 5-year model, reconcile conflicting DCF and competitor multiples, stress-test risks, and decide whether to Buy, Hold, or Sell at ₹12,632?
> **Read Time:** ~10 min | **Full Detailed Notes:** [Open Original Note](<../../Trimester 4/Applied Financial Analytics/Week 13 - Integrated Valuation Capstone.md>)
> *(Currency key: **₹** = Indian Rupees; 1 lakh = 100,000; 1 crore = 100 lakh = 10 million.)*

# The Big Picture: Great Company $\neq$ Great Stock at Any Price!

Week 13 brings the entire course together on **Maruti Suzuki India Limited** (India's #1 passenger car maker, ~half of India's car exports). In **FY2026** (year ended 31 March 2026), Maruti sold **24.23 lakh cars**, earned **₹1,83,266 cr** in revenue, and made **₹14,445 cr** in net profit. On 18 November 2026, its share closed on the **NSE** (National Stock Exchange) at **₹12,632** (~27x trailing earnings).

One big boardroom question drives the whole capstone: **At ₹12,632 per share, should we Buy, Hold, or Sell Maruti Suzuki?** Following our philosophy of **process and ranges over single point estimates**, we run four stages: read the real historical story (`13.2`) $\to$ build a linked 5-year forecast & $FCFF$ (`13.3`) $\to$ triangulate DCF vs. rival multiples (`13.4`) $\to$ stress-test risks & issue a formal call (`13.5`), then wire it in Excel (`13.6`).

```mermaid
flowchart LR
    S1["1. History & 4 Pillars (36.4% ROIC, Rs. 74,766 cr Cash)"] --> S2["2. Linked 5-Yr Model (FCFF Rs. 7,836 -> 17,649 cr)"]
    S2 --> S3["3. Triangulate (DCF Rs. 9,664 vs Peers Rs. 13.5k-14.8k)"]
    S3 --> S4["4. Stress Tests & MoS -30.7% -> SELL + Triggers"]
```

---

# 13.2 Reading Financial Statements & the Four Pillars

Never judge a company from headline sales alone! Separate **Operational Drivers** (cars sold, prices, factory costs, reinvestment) from **Financial Structures** (giant cash piles, loans, treasury yields).

## Maruti Suzuki's FY2024–FY2026 Four-Pillar Diagnostic

1. **Pillar 1 — Revenue Mechanics (Volume vs. Price/Mix):**
   $$
   \text{Revenue (₹ cr)} = \text{Volume (lakhs)} \times \text{Realisation (₹ lakh/car)} \times 1,000
   $$
   Between FY24 (₹1,40,933 cr) and FY26 (₹1,83,266 cr), revenue grew **$+30.0\%$**—driven almost evenly by **$+13.5\%$ physical Volume** (21.35L $\to$ 24.23L cars; **exports $+22\%$** to 4.48L outpaced **domestic $+12\%$** to 19.75L) and **$+14.5\%$ Price/Mix** (₹6.60L $\to$ ₹7.56L/car as buyers shifted from cheap hatchbacks to pricier SUVs!). *(Always track domestic vs. export volumes separately due to different currencies, margins, and demand cycles.)*
2. **Pillar 2 — Profitability & Merger Restatements:**
   - **EBITDA Margin** ($\text{EBITDA}/\text{Revenue}$) jumped from $11.7\%$ (FY24) to $13.2\%$ (FY25), then **compressed 150 bps back to $11.7\%$** in FY26 (sales jumped $19.9\%$, yet EBITDA rose just $6.5\%$ and net profit $1.0\%$ due to raw-material inflation and rising $D\&A$).
   - **Crucial Scope Footnote:** FY25 & FY26 **standalone** statements (parent company only, vs. **consolidated** including subsidiaries) were **restated** to include the December 2025 merger of **Suzuki Motor Gujarat (SMG)**—more than doubling $D\&A$ from ₹3,022 cr (pre-merger FY24) to ₹5,607 cr / ₹6,740 cr! Never blindly compare pre-merger FY24 to restated FY25–26. *(Quick reminder: physical **depreciation** & **intangible amortisation** are non-cash; **loan amortisation** is cash debt repayment!)*
3. **Pillar 3 — Capital Health ($ROIC$ Moat vs. Cash Drag on $ROE$):**
   *(Keep 3 "capitals" separate: **Invested Capital** = total operating asset stock; **NWC** = short-term stock; **CapEx** = annual fixed-asset cash outflow!)*
   - FY26 $EBIT = 21,524 - 6,740 = ₹14,784\text{ cr} \implies \text{NOPAT} = 14,784(0.75) = \mathbf{₹11,088\text{ cr}}$.
   - **Invested Capital ($IC$)** reconciles both ways:
     $$
     \text{IC} = \text{Fixed Assets (incl. CWIP)}\ 44,350 + \text{NWC}\ (-13,904) = \mathbf{₹30,446\text{ cr}} = \text{Debt}\ 102 + \text{Equity}\ 1,05,110 - \text{Cash}\ 74,766
     $$
     *(**CWIP** = Capital Work-in-Progress, factories under construction.)*
   - **Core $ROIC = 11,088 / 30,446 = \mathbf{36.4\%}$**—an enormous $>26\text{ pp}$ **economic profit spread** over an $8\%$–$10\%$ hurdle rate (huge **competitive moat**!).
   - **Cash Drag on $ROE$:** Maruti sits on **₹74,766 cr in Cash & Investments** (**$71\%$ of Shareholders' Equity!**) and tiny ₹102 cr debt. That low-yielding cash (~6%) drags headline **$ROE$ down to just $13.7\%$** ($14,445 / 1,05,110$).
4. **Pillar 4 — Enterprise Value ($EV$) vs. Market Cap:**
   - $\text{EV} = \text{Market Cap}\ 3,97,153 + \text{Debt}\ 102 - \text{Cash}\ 74,766 = \mathbf{₹3,22,489\text{ cr}}$.
   - True operating multiple **$EV/EBITDA = \mathbf{15.0\times}$** vs. distorted $\text{Market Cap}/EBITDA = 18.4\times$ (ignoring cash overstates the multiple by $3.4\times$!).

**Testing Management Guidance:** Maruti guided FY27 mid-teens volume growth backed by **greenfield** (brand-new site, vs. *brownfield* upgrade) factories at **Kharkhoda & Hansalpur** (+5.0 lakh cars/yr combined) and $35\%$ export growth—weighed against raw-material inflation and heavy CapEx/EV tooling. Map this into Base / Downside / Upside scenarios to test what ₹12,632 implicitly assumes! *(Avoid 5 statement traps: confusing sales growth with profit quality, ignoring surplus cash in EV, skipping merger restatement footnotes, trusting guidance blindly, or growing sales without matching CapEx.)*

---

# 13.3 Integrated 5-Year Forecast (FY27–FY31) & Free Cash Flow

**Narrative-to-Numbers Discipline** forces every strategic story into explicit linked drivers so double-entry math catches wishful thinking:
- **Revenue:** Volume grows $15\% \to 8\% \to 7\% \to 6\% \to 6\%$; price/mix grows $+3\%$/yr $\implies$ FY27 Sales = **₹2,17,079 cr** $\to$ FY31 **₹3,17,238 cr** (~10% CAGR).
- **Greenfield Operating Leverage Ramp-Up:** New plants turn on fixed overheads immediately while car output ramps slowly $\implies$ **EBITDA margin dips to $10.0\%$ (FY27)**, recovers to **$11.0\%$ (FY28)**, and stabilizes at **$12.0\%$ (FY29–FY31)**. Matching **$CapEx$** runs heavy at **$6.0\%$** (FY27–28), tapers to $5.5\%$ (FY29), and settles at **$5.0\%$** (FY30–31), with $D\&A = 3.7\%$. Fixed Assets roll forward via $\text{FA}_{t-1} + \text{CapEx}_t - \text{D\&A}_t$.
- **The Negative Working Capital Superpower:** Because Maruti collects dealer advances early and pays suppliers later, **$NWC = -7.59\%$ of revenue** (−₹13,904 cr in FY26). As sales grow, negative $NWC$ becomes *more* negative (FY27: −₹16,476 cr $\implies \Delta NWC = \mathbf{-₹2,572\text{ cr}}$). Subtracting negative $\Delta NWC$ in $FCFF$ **adds $+₹2,572\text{ cr}$ of interest-free supplier cash!** *(Stress test: if supplier credit tightens from 60 to 30 days, pushing NWC toward $-4\%$, $\Delta NWC$ flips positive into a sudden cash drain!)*

## Two Crucial Rules for Treasury Income & the FY27 Check

1. **Opening-Cash Basis (No Circularity!):** Calculate **Treasury Income** ($6.0\%$) on *opening* Cash & Investments ($\text{Cash}_{t-1} \times 6\% = ₹4,486\text{ cr}$ in FY27) to prevent endless Excel loops.
2. **Exclude Treasury Income from $FCFF$:** Opening cash (₹74,766 cr) is added straight into the $EV$-to-Equity bridge in `13.4`—including its interest inside $FCFF$ would **double-count the cash**!

**FY2027 Worked Snapshot (Base Case):**
- Sales ₹2,17,079 cr $\to$ EBITDA ₹21,708 cr $\to$ D&A ₹8,032 cr $\to$ EBIT ₹13,676 cr $\to$ **NOPAT ₹10,257 cr**.
- Add Treasury ₹4,486 − Interest ₹240 $\to PBT$ ₹17,922 $\to$ **Net Profit ₹13,441 cr**; Dividends (30%) = ₹4,032 cr.
- **$FCFF_{2027} = 10,257 + 8,032 - 13,025\ (\text{CapEx}) - (-2,572)\ (\Delta\text{NWC}) = \mathbf{₹7,836\text{ cr}}$** *(lower than Net Profit because it excludes treasury income and pays heavy greenfield CapEx!)*.
- **Cash & Investments** acts as the balancing plug: $\text{Opening}\ 74,766 + \text{CFO}\ 24,046 - \text{CapEx}\ 13,025 - \text{Div}\ 4,032 = \mathbf{₹81,754\text{ cr}}$. **Zero Balance Check $= 0.00$!**

**Non-Linear $FCFF$ Scaling (Phase Transition):** While 5-year revenue grows ~10% CAGR, **$FCFF$ more than doubles** (~22% CAGR: **`₹7,836 → ₹9,519 → ₹13,648 → ₹16,165 → ₹17,649 cr`**) as Maruti shifts from the **Intensive Growth Phase** (FY27–28: heavy CapEx, 10–11% margins) to the **Mature Harvest Phase** (FY29–31: 12% margins, 5% CapEx)!

> [!warning] Balanced Math $\neq$ Sensible Strategy (& 4 Forecasting Errors)
> Even with `Balance Check = 0`, by FY31 Cash piles up to **₹1,30,152 cr** and core $ROIC$ hits **$47.7\%$**—demanding a real capital-allocation plan (higher dividends, **share buybacks**, or projects beating $WACC$). **Avoid 4 errors:** assuming $FCFF$ grows linearly with sales, flipping the sign on negative $NWC$, copying last year's margin flat during plant ramp-ups, or growing volume without $CapEx$.

---

# 13.4 Multi-Method Valuation: DCF vs. Comparable Multiples

## Step 1: Cost of Capital ($WACC$) & 5-Year Base DCF

- **CAPM & $WACC$:** $r_f = 7.0\%$, $\beta = 0.8$ (calmer than market), $\text{ERP} = 5.0\% \implies k_e = 7.0\% + 0.8(5.0\%) = \mathbf{11.0\%}$. Because Market Equity is $99.97\%$ (₹3,97,153 cr) and Debt is tiny $0.03\%$ (₹102 cr), the after-tax debt term vanishes $\implies \mathbf{WACC = 11.0\%}$.
- **Explicit 5-Year PV ($11\%$):** Discounting `₹7,836 → ₹17,649 cr` = **₹45,886 cr**.
- **Terminal Value ($g = 5.0\%$):** $TV_{2031} = \frac{17,649 \times 1.05}{0.11 - 0.05} = \mathbf{₹3,08,849\text{ cr}}$ *(implied exit multiple $\approx 8.1\times$ FY31 EBITDA—conservative vs. today's $15\times$–$19.5\times$!)*. Discounted 5 years ($\times 0.59345$) $\implies \text{PV}(TV) = \mathbf{₹1,83,287\text{ cr}}$.
- **Enterprise Value & Cash Bridge:**
  $$
  \text{EV} = 45,886 + 1,83,287 = \mathbf{₹2,29,173\text{ cr}} \implies \text{Equity} = 2,29,173 + 74,766 - 102 = \mathbf{₹3,03,837\text{ cr}}
  $$
  Dividing by $31.44\text{ cr}$ shares = **₹9,664 per share** *(net cash alone contributes **₹2,375/share**, ~25% of DCF value!)*.
- **All 4 DCF Guardrails PASS:** (1) $g\ (5\%) < WACC\ (11\%)$, (2) $FCFF_5 = ₹17,649\text{ cr} > 0$, (3) $PV(TV)/EV = \mathbf{80.0\%} \in [50\%, 85\%]$, (4) terminal $12\%$ margin matches history ($11.7\%$–$13.2\%$).

## Step 2: Relative Valuation (Matched FY26 Standalone Peers)

Benchmark strictly on a **matched FY26 standalone basis** (avoiding consolidated Mahindra & Mahindra, which mixes in tractors, IT, and finance!):
- **Hyundai Motor India:** $P/E = 32.0\times$, $EV/EBITDA = 19.5\times$.
- **Mahindra & Mahindra:** $P/E = 26.6\times$, $EV/EBITDA = 16.7\times$.
- **Peer Averages:** **$P/E = 29.3\times$**, **$EV/EBITDA = 18.1\times$**.
  - **Via Peer $P/E$:** $29.3 \times ₹459.46\text{ EPS} = \mathbf{₹13,462\text{/share}}$ (+39% above DCF).
  - **Via Peer $EV/EBITDA$:** $(18.1 \times 21,524 + 74,766 - 102) / 31.44 = \mathbf{₹14,766\text{/share}}$ (+53% above DCF; forgetting the net-cash bridge drops it by ₹2,375 to ₹12,391!).

> [!warning] Never Blindly Average Conflicting Methods! (& 4 Triangulation Pitfalls)
> Averaging DCF (₹9,664), $P/E$ (₹13,462), and $EV/EBITDA$ (₹14,766) gives **₹12,631**—eerily matching the ₹12,632 market price while completely hiding a **52% clash** between standalone cash-flow fundamentals and hot auto-sector sentiment! Also avoid: **(2)** forgetting the EV-to-Equity net-cash bridge, **(3)** mixing standalone vs. consolidated peers, and **(4)** treating 2 peers as statistical law.

---

# 13.5 Stress Tests, Football Field & Final SELL Recommendation

Quoting ₹9,664 alone commits **false precision**. Run the 4-stage risk pipeline:

1. **One-Way Sensitivity (Tornado Chart — Operational Levers Beat Macro!):**
   - **#1 $CapEx$ %:** $\pm 1\text{ pp}$ shifts value by **$\pm ₹1,355$/share** (₹8,309–₹11,019 = **₹2,710 swing!**).
   - **#2 EBITDA Margin:** $\pm 1\text{ pp}$ shifts value by **$\pm ₹1,016$/share** (₹8,648–₹10,680 = **₹2,032 swing**).
   - **#3–4 Volume Growth & $WACC$:** $WACC$ swing ₹1,286; $-2\text{ pp}$ volume cuts **−₹767** (to ₹8,897).
   - **#5 $g$:** ₹1,034 swing | **#6 Revenue/car:** smallest swing.
2. **Two-Way Macro Matrix ($5 \times 5$: $WACC\ 10\%\text{–}12\% \times g\ 4\%\text{–}6\%$):**
   - Tightening ($11.5\%, 4.5\%$) = **₹8,676** | Base = **₹9,664** | Accommodative ($10.5\%, 5.5\%$) = **₹11,045** | Extreme Optimistic ($10\%, 6\%$) = **₹13,114**.
   - **Shocking Finding:** **24 of 25 macroeconomic cells sit strictly BELOW ₹12,632!**
3. **Correlated Operational Scenarios (Bear / Base / Bull):**
   - **Bear** (vol $10\% \to 4\%$, margin $9.5\% \to 10.5\%$): **₹7,366**
   - **Base** (vol $15\% \to 6\%$, margin $10\% \to 12\%$): **₹9,664**
   - **Bull** (vol $17\% \to 7\%$, margin $10.5\% \to 13\%$): **₹11,348** — *still **₹1,284 BELOW** ₹12,632!*
4. **Football Field vs. Market Price (₹12,632):**

| Methodology | Low (₹) | Mid/Base (₹) | High (₹) | Where Does ₹12,632 Sit? |
| :--- | :---: | :---: | :---: | :--- |
| **DCF Operational Scenarios** | 7,366 | 9,664 | 11,348 | **Above entire band** (+₹1,284 over Bull!) |
| **DCF Macro Sensitivity ($WACC/g$)** | 8,676 | 9,664 | 11,045 | **Above entire band** (+₹1,587 over Accomm.) |
| **Peer $P/E$ ($26.6\times$–$32.0\times$)** | 12,222 | 13,462 | 14,703 | Inside band (lower end) |
| **Peer $EV/EBITDA$ ($16.7\times$–$19.5\times$)** | 13,808 | 14,766 | 15,725 | Below entire band |

*Diagnosis:* Maruti's ₹12,632 price is propped up purely by stretched Indian auto-sector multiples—if the sector undergoes **sector-wide de-rating** (multiples cool off across all auto stocks), peer comps offer zero protection!

## Final Recommendation Brief: SELL Maruti Suzuki

Apply the formal **Margin of Safety** rule (**Buy $\ge +15\%$**, **Hold $(-10\%, +15\%)$**, **Sell $\le -10\%$**):

$$
\text{MoS} = \frac{9,664 - 12,632}{9,664} = \frac{-2,968}{9,664} = \mathbf{-30.7\%} \le -10\% \implies \mathbf{SELL!}
$$

- **The Core Lesson (Bargain vs. Trap vs. Overpriced Quality):** Maruti is **not** a weak firm—it is a world-class franchise ($36.4\%$ $ROIC$, ₹74,766 cr cash fortress) trading as an **overpriced stock**! Never confuse *"great company"* with *"Buy at any price!"*
- **Explicit Revision Triggers (Catalysts):**
  - **Upgrade Sell $\to$ Hold ($\text{MoS} = -10\%$):** Price falls to **$9,664 \times 1.10 = \mathbf{₹10,630}$** OR full-year **EBITDA margin stays $>13.0\%$**.
  - **Upgrade to Buy ($\text{MoS} = +15\%$):** Price falls to **$9,664 \times 0.85 = \mathbf{₹8,214}$**.
- **Three Quantified Named Risks (from Base ₹9,664):** $+1\text{ pp}$ $CapEx \to \mathbf{₹8,309}$ (−₹1,355); $-1\text{ pp}$ EBITDA margin $\to \mathbf{₹8,648}$ (−₹1,016); $-2\text{ pp}$ volume growth $\to \mathbf{₹8,897}$ (−₹767).
- *(Avoid 4 call pitfalls: buying quality at any price, ignoring peer comps, leaving risks unquantified in ₹, or treating calls as permanent verdicts!)*

---

# 13.6 Capstone Excel Lab (`AFA1_Week13_Lab_Data.xlsx`)

Three tabs: **`ReadMe`** (data provenance: FY26 restated for SMG merger, 31.44 cr shares, 18 Nov 2026 NSE close), **`Maruti Data`** (SSOT inputs + Bear/Base/Bull drivers + standalone peers), and **`Model`** (Parts A–D; 4-colour key: Grey = inputs, Blue = FY27 templates, Yellow = student formulas, **Orange `Model!B4`** = master scenario switch `1` Bear / `2` Base / `3` Bull).
- **Dynamic Scenario Switch (`CHOOSE`):** `=CHOOSE($B$4, 'Maruti Data'!C21, 'Maruti Data'!C22, 'Maruti Data'!C23)` flips volume growth & EBITDA margins across FY27–FY31 simultaneously!
- **Key Formula Safeguards:** Disaggregated revenue `=C8*C9*1000`; non-circular treasury income on *opening* cash `='Maruti Data'!$B$34*B27`; negative $NWC$ releasing cash when $\Delta NWC < 0$; Cash as balancing plug; **Zero Balance Check (Row 31) = `0`** across all 5 years and all 3 scenarios; explicit PV via `SUMPRODUCT`; symmetric $EV$-to-Equity cash bridge (`+ Cash - Debt / 31.44`) on both DCF and Peer $EV/EBITDA$; peer `AVERAGE`.
- **Part D Audit Protocol:** Cycle `B4` across `1, 2, 3`, verify Row 31 $= 0$ and $PV(TV)/EV \in [50\%, 85\%]$ in every scenario, record Bear (₹7,366), Base (₹9,664), Bull (₹11,348) + peer comps, **reset `B4` to `2` (Base)**, and issue the **SELL** memo with triggers & quantified risks.

---

# Quick Exam Cheat Sheet

## Plain-English Word List

| Term | Simple Meaning |
| :--- | :--- |
| **Operational Drivers vs. Financial Structures** | Factory & sales economics (volume, margins, $ROIC$) vs. cash piles, debt, and treasury yields. |
| **Standalone vs. Consolidated / Restatement** | Parent-company-only accounts vs. parent + subsidiaries / revising prior years after a merger (like SMG). |
| **Cash Drag on $ROE$** | Huge low-yielding cash (₹74,766 cr, 71% of equity) pulling headline $ROE$ (13.7%) far below core $ROIC$ (36.4%). |
| **Greenfield vs. Brownfield** | Building a brand-new factory on new land (Kharkhoda/Hansalpur) vs. upgrading an existing plant. |
| **Negative $NWC$ Cash Release** | Collecting dealer advances faster than paying suppliers ($-7.59\%$ sales) so growth injects interest-free cash! |
| **Phase Transition (Non-Linear $FCFF$)** | $FCFF$ growing faster than sales (22% vs. 10% CAGR) as heavy ramp-up CapEx tapers and margins recover. |
| **Non-Circular Treasury Rule** | Calculate 6% treasury interest on **opening cash** (no Excel loop) and **exclude it from $FCFF$** (no double-counting!). |
| **Sector-Wide De-Rating Risk** | Danger when a stock looks "fair" only against stretched peer multiples—if the whole sector cools, multiples won't save you. |
| **Overpriced Quality Franchise** | A stellar business (36.4% $ROIC$, net-cash fortress) that is still a **SELL** because market price beats intrinsic value by >30%. |
| **Revision Triggers (Catalysts)** | Exact prices (₹10,630 Hold; ₹8,214 Buy) or operating milestones (>13% EBITDA margin) that upgrade the call. |

## How to Answer Typical Subjective Exam Questions

1. **"How can Maruti Suzuki have a phenomenal 36.4% $ROIC$ yet a modest 13.7% $ROE$, and why does $\text{Market Cap}/EBITDA$ distort its valuation?"** — Core operations generate ₹11,088 cr $NOPAT$ on just ₹30,446 cr Invested Capital (boosted by negative $NWC$ of −₹13,904 cr) = **36.4% $ROIC$**. Holding **₹74,766 cr cash** ($71\%$ of equity) at ~6% yields causes **cash drag**, dragging $ROE$ to $13.7\%$. Subtracting cash gives $EV = ₹3,22,489\text{ cr}$ and true **$EV/EBITDA = 15.0\times$** (ignoring cash inflates it to $18.4\times$!).
2. **"Explain how negative working capital, greenfield operating leverage, and treasury income work in Maruti's 5-year linked model."** — Negative $NWC$ (−7.59% sales) becomes more negative as sales grow ($\Delta NWC = -₹2,572\text{ cr}$ in FY27), *adding* cash to $FCFF$ (unless supplier credit tightens!). Greenfield ramp-up dips EBITDA margin to 10% before recovering to 12% while CapEx tapers $6\% \to 5\%$, driving non-linear $FCFF$ growth (₹7,836 $\to$ ₹17,649 cr). Compute 6% treasury income on **opening cash** (avoids circularity) and **exclude from $FCFF$** (opening cash is added in the $EV$-to-Equity bridge!).
3. **"Maruti's DCF says ₹9,664, Peer $P/E$ says ₹13,462, and Peer $EV/EBITDA$ says ₹14,766 vs. ₹12,632 market price. Why not average them?"** — Averaging gives ₹12,631—masking a 52% clash between standalone cash flows and hot auto-sector multiples (Hyundai $32\times$, M&M $26.6\times$, matched standalone!). Relative multiples import **sector-wide de-rating risk** and fail to flag overvaluation when the whole sector is expensive; DCF anchors on standalone cash returns ($11\%$ $WACC$, passes all 4 guardrails, including ₹2,375/share net cash).
4. **"Walk through Maruti's Tornado Chart, 2-Way Macro Grid, and Bear/Base/Bull Scenarios to defend the SELL call."** — Operational levers ($CapEx$ $\pm ₹1,355$ and EBITDA margin $\pm ₹1,016$) beat macro $WACC$/$g$. On the $5\times 5$ macro grid, **24/25 cells sit below ₹12,632**; even the **Bull scenario (₹11,348)** sits ₹1,284 below market! With $\text{MoS} = (9,664 - 12,632)/9,664 = \mathbf{-30.7\%} \le -10\%$, the rule dictates **SELL**—great company, overpriced stock!
5. **"State Maruti's exact revision triggers and rupee-quantified downside risks."** — Price triggers from $P = V_{\text{base}}(1 - \text{MoS})$: upgrade Sell $\to$ Hold at **₹10,630** ($\text{MoS} = -10\%$) or if full-year **EBITDA margin $>13.0\%$**; upgrade to Buy at **₹8,214** ($\text{MoS} = +15\%$). Named risks vs. ₹9,664 base: $+1\text{ pp}$ CapEx $\to$ **₹8,309** (−₹1,355); $-1\text{ pp}$ margin $\to$ **₹8,648** (−₹1,016); $-2\text{ pp}$ volume $\to$ **₹8,897** (−₹767).
