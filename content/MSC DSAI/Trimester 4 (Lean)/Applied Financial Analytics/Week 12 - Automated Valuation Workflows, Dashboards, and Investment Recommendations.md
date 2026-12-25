> [!info] Beginner-Friendly Lean Notes
> **What This Week Answers:** When an investment team must value dozens of companies every quarter without making silent spreadsheet mistakes, how do we build one reusable valuation engine, catch hidden math bugs, design a one-screen dashboard, and turn numbers into disciplined Buy, Hold, or Sell calls?
> **Read Time:** ~10 min | **Full Detailed Notes:** [Open Original Note](<../../Trimester 4/Applied Financial Analytics/Week 12 - Automated Valuation Workflows, Dashboards, and Investment Recommendations.md>)
> *(Currency key: **₹** = Indian Rupees; 1 lakh = 100,000; 1 crore = 100 lakh = 10 million.)*

# The Big Picture: From One-Off Spreadsheets to a Decision Machine

Up to Week 11, we valued one company (**NovaTech Ltd**). On a real equity research desk, however, analysts track a whole **coverage universe** (dozens of listed companies) that all report fresh results during quarterly **earnings season**! Building custom spreadsheets by hand fails fast.

Week 12 turns our valuation toolkit into an institutional decision system—running **NovaTech** and rival **VoltEdge Ltd** through the exact same machine: build a **reusable 3-zone engine** (`12.1`) $\to$ run **formula tests and reality checks** (`12.2`) $\to$ compress everything onto a **one-screen executive dashboard** (`12.3`) $\to$ enforce **objective Buy/Hold/Sell rules** and a one-page memo (`12.4`) $\to$ build it in Excel (`12.5`).

```mermaid
flowchart LR
    Z1["Zone 1: Company Inputs (Editable)"] --> Z2["Zone 2: Locked 7-Step DCF Engine"]
    Z2 --> T["4 Formula Tests + 4 Input Audits"]
    T --> Z3["Zone 3: 5-Panel Dashboard"]
    Z3 --> R["MoS Rules + 4 Filters -> 1-Page Call"]
```

---

# 12.1 Automating the Valuation Workflow: 3 Zones & 7 Steps

**Why Manual Ad-Hoc Spreadsheets Collapse at Scale (3 Failure Modes):**
1. **Linear Time Bottleneck:** 20 hours per new firm; updating 30 firms during earnings season at 10 hours each = **300 hours** of rushed copy-pasting!
2. **Formula Corruption & Silent Drift:** **Hardcoded magic numbers** (like typing `0.25` tax inside a formula instead of pointing to an input cell) break easily during edits.
3. **Broken Comparability:** When two analysts use different layouts and hidden guesses, nobody can reconcile why one got ₹191 and the other got ₹198.

## The Three-Zone Modular Architecture

Fix all three by locking universal finance math away from firm-specific numbers (**Single Source of Truth**):
- **Zone 1 — Input Block (Editable):** Raw company data (sales, margins, CapEx, beta) with units and citations. The *only* zone edited for new firms or quarterly updates!
- **Zone 2 — Valuation Engine (Locked):** Universal forecast, $WACC$, and DCF formulas—**zero hardcoded constants!** Guarantees **automated valuation flow** and **engine neutrality** (same rules for every company).
- **Zone 3 — Outputs (Read-Only):** Enterprise Value ($EV$), Equity Value, intrinsic share price ($V_0$), and preliminary signal. **Never manually type over Zone 3!** If an output looks weird, fix Zone 2 formulas or Zone 1 inputs upstream.

## The Seven-Step Automated DCF Pipeline

- **Zone 1 (Changes per firm):** **(1) Load** standard historicals $\to$ **(2) Extract Drivers** (growth, EBIT margin, D&A, CapEx, NWC, tax $\tau$, capital weights, $\beta$).
- **Zone 2 (Written once, locked):**
  - **(3) Explicit Forecast:** Project revenue and $EBIT$ over $t = 1, \dots, T$.
  - **(4) $FCFF$:** $\text{NOPAT}_t = \text{EBIT}_t(1-\tau)$, then $\text{FCFF}_t = \text{NOPAT}_t + \text{D\&A}_t - \text{CapEx}_t - \Delta\text{NWC}_t$ *(positive $\Delta NWC$ ties up cash, reducing $FCFF$)*.
  - **(5) $WACC$:** $k_e = R_f + \beta \cdot \text{ERP}$ (CAPM), blended with after-tax debt cost (including the **interest tax shield** $1-\tau$):
    $$
    \text{WACC} = w_E \cdot k_e + w_D \cdot k_d(1 - \tau)
    $$
  - **(6) Discounting & Equity Bridge:** $\text{TV}_T = \frac{\text{FCFF}_T(1+g)}{\text{WACC}-g}$, $\text{EV} = \text{PV}(\text{FCFF}_{1..T}) + \text{PV}(\text{TV}_T)$, and $\text{Equity Value} = \text{EV} - \text{Net Debt}$.
- **Zone 3 (Read-only):** **(7) Report** $V_0 = \text{Equity Value} / \text{Shares}$, compare vs. live price $P_0$, compute Margin of Safety, and output a preliminary call.

## One-to-Many Scaling: Running VoltEdge on NovaTech's Locked Engine

Plug **VoltEdge Ltd** (FY25 sales ₹13,000 cr, $+7\%$ Yr1, 13% EBIT margin, tax 25%, D&A 696, CapEx 1,057, $\Delta NWC$ 32; $\beta = 1.10, R_f = 7\%, ERP = 5\%, w_D = 13\%, k_d = 9\%$; Net Debt ₹1,462 cr, 80 cr shares, market price ₹195) into the *same* engine:
- Yr1: Sales ₹13,910 cr $\to$ EBIT ₹1,808.3 cr $\to$ NOPAT ₹1,356 cr $\to$ **$FCFF_1 = 1,356 + 696 - 1,057 - 32 = ₹963\text{ cr}$**.
- Cost of Capital: $k_e = 7\% + 1.10(5\%) = 12.5\% \implies WACC = 0.87(12.5\%) + 0.13(9\%)(0.75) = \mathbf{11.75\%}$.
- Valuation: $EV = 3,587 + 10,956 = ₹14,543\text{ cr} \implies \text{Equity} = 14,543 - 1,462 = ₹13,081\text{ cr} / 80\text{ cr} = \mathbf{₹164\text{/share}}$ vs. $P_0 = ₹195$ $\implies$ **Preliminary SELL!**

| Metric | NovaTech Ltd | VoltEdge Ltd |
| :--- | :---: | :---: |
| Base Sales / Forecast EBIT Margin | ₹8,000 cr / ~16.3% | ₹13,000 cr / 13.0% |
| Equity $\beta$ / $WACC$ | 1.40 / 12.70% | 1.10 / 11.75% |
| **Intrinsic Value ($V_0$) vs. Price ($P_0$)** | **₹191 vs. ₹160** | **₹164 vs. ₹195** |
| **Implied Upside/Downside** $(V_0 - P_0)/P_0$ | $+19.4\%$ | $-15.9\%$ |
| **Margin of Safety** $(V_0 - P_0)/V_0$ | **$+16.2\%$ (Buy)** | **$-18.9\%$ (Sell)** |

> [!note] Upside/Downside vs. Margin of Safety (Check the Denominator!)
> - **Implied Upside/Downside** divides by **Market Price ($P_0$)**: $(V_0 - P_0)/P_0$ — shows the % stock-price move to reach fair value.
> - **Margin of Safety ($\text{MoS}$)** divides by **Intrinsic Value ($V_0$)**: $(V_0 - P_0)/V_0$ — shows how much your valuation estimate can be wrong before you overpay!

**Implementation & Pitfalls:** In **Excel**, put inputs in yellow blocks and lock white formulas using mixed references (`$B13`) or `INDEX/MATCH`/`XLOOKUP`/`CHOOSE`. In **Python**, write one pure function `value_company(company_inputs)` tracked in Git. **Avoid 5 automation mistakes:** hardcoding constants, scrambling input row order across firms, reusing another firm's $WACC$/shares (`$B$20` instead of `$B20`), typing over outputs, or mixing ₹ crores and ₹ lakhs! *(4-step build: Standardise inputs $\to$ Lock engine $\to$ Audit on benchmark $\to$ Scale by appending input blocks.)*

---

# 12.2 Testing & Validating Valuation Models

A shared Zone 2 engine has a scary catch: **one silent math bug corrupts EVERY company you cover at once!**
- **Three Plausible Engines (NovaTech):** All three run with zero software errors, yet output **Engine A = ₹191** (right), **Engine B = ₹224** (added $+\Delta NWC$ instead of subtracting it $\to +₹33$/share bug!), and **Engine C = ₹223** (forgot to subtract ₹1,600 cr Net Debt / 50 cr shares $\to +₹32$/share bug!).

## Model Testing vs. Model Validation

*(Unlike Machine Learning, where "validation" means backtesting on historical splits, future corporate cash flows haven't happened yet—so finance splits checks into two disciplines!)*

| Discipline | Checks What? | Core Question | Nature / Method |
| :--- | :--- | :--- | :--- |
| **Model Testing** | Zone 2 formulas & math | *"Does the math work accurately?"* | Objective, automated (`IF` checks / unit tests) |
| **Model Validation** | Zone 1 economic inputs | *"Are the assumptions realistic?"* | Qualitative, benchmarked vs. history, peers & moats |

Both are mandatory! Passing 100% of math tests with fantasy inputs still produces garbage.

## Four Core Formula Tests (Verified on NovaTech)

1. **Known Answer Test:** Run an already-audited reference company; confirm engine matches within tolerance (NovaTech: ₹190.6 vs. ₹191, $|0.4| < 0.5$ — **PASS**).
2. **Guard Test:** Enforce mathematical boundaries—strictly **$g < WACC$** ($5.0\% < 12.7\%$ — **PASS**).
3. **Direction Test (Monotonicity):** Raising $WACC$ by $+1\text{ pp}$ must lower $V_0$ (₹191 $\to$ ₹163); raising $g$ by $+1\text{ pp}$ must raise $V_0$ (₹191 $\to$ ₹207) — **PASS**.
4. **Reasonableness Check:** Terminal Value share **$PV(TV)/EV$ should sit between $50\%$ and $85\%$** (NovaTech = $75\%$ — **PASS**) and final explicit cash flow $FCFF_T > 0$! *(Below 50% implies near-liquidation; above 85% makes value hypersensitive to $g$ & $WACC$.)*

> [!warning] Gordon Growth Guard Rule & Why `IFERROR(..., 0)` Is Dangerous!
> Holding NovaTech's $WACC = 12.7\%$, look what happens if someone mistypes $g$:
> - $g = 5.0\%$ (spread $+7.7\%$) $\to$ **₹191** (healthy).
> - $g = 12.6\%$ (spread $+0.1\%$) $\to$ **₹13,816** (silent absurdity!).
> - $g = 12.7\%$ (spread $0\%$) $\to$ **`#DIV/0!` crash**.
> - $g = 13.0\%$ (spread $-0.3\%$) $\to$ **negative share price** (impossible for **limited-liability** shares, floored at ₹0!).
>
> **Mandatory Guard Rule:** Code `if g >= WACC -> halt & show alert`. **NEVER hide errors with `=IFERROR(formula, 0)`**—if `#DIV/0!` hits, it silently replaces Terminal Value with ₹0, wiping out 75% of Enterprise Value without warning!

## Cross-Company Testing & Input Validation (VoltEdge Catch!)

When unseen **VoltEdge** runs on NovaTech's verified engine, its Known Answer Test reads *"No reference available"* (inheriting mechanical trust from NovaTech) while passing Guard, Direction, Reasonableness ($75\%$), and Cash Positivity. **BUT Zone 1 Input Validation flags a red alert:** VoltEdge's 5-year historical EBIT margin was flat at **$12.3\%$** (peers average **$12.5\%$**), yet our forecast immediately jumps it to **$13.0\%$** (+70 bps, where $1\text{ bp} = 0.01\text{ pp}$) with zero operational proof! Analysts must either prove the improvement or trim the input back.

**Four-Category Input Validation Audit:** (1) Revenue growth vs. history/industry, (2) Operating margins vs. history/peers, (3) **Economic Moats** ($ROIC > WACC$ requires a durable edge like brand, switching costs, or scale), (4) Risk/$WACC$ realism. **Two-Stage Workflow:** Stage 1 Automated Formula Tests $\to$ Stage 2 Qualitative Input Audit $\to$ Deploy, plus **Regression Testing** (rerun all tests after *any* formula edit!). *(Avoid 4 testing pitfalls: testing only 1 firm [misses zero-debt/negative-profit edge cases], confusing passed tests with accurate forecasts, deleting failing checks, or skipping regression tests.)*

---

# 12.3 Executive Valuation Dashboards

Live prices alone (₹160 vs. ₹195) tell you nothing without comparing **market price ($P_0$)** to **intrinsic value ($V_0$)**. Unlike Week 3's **Performance Dashboard** (backward-looking audited history for managers, fixed facts, *"How did we perform?"*), a **Valuation Dashboard** is **forward-looking** for investors, shows **explicit sensitivity ranges**, and answers *"What is it worth, and should we Buy, Hold, or Sell?"*

## The Five-Panel Single-Screen Blueprint

Lock the exact same five panels on one screen for every company:
1. **Top-Left (Value vs. Price):** $V_0$, $P_0$, and Margin of Safety KPI cards.
2. **Top-Right (Sensitivity Range Bar):** Horizontal bar flexing $WACC \pm 0.5\%$ and $g \mp 0.5\%$ (conservative low to optimistic high), with $P_0$ marked on top!
3. **Middle-Left (Material Drivers):** Only the 3–4 big levers (sales growth, EBIT margin, $FCFF$ path)—spots fake **"hockey-stick optimism"** (flat history followed by a sudden magic forecast spike!).
4. **Middle-Right (Model Credibility):** Pass/fail indicators for all 4 diagnostic tests.
5. **Bottom Anchor Bar (The Call):** Clear **Buy, Hold, or Sell** decision!

**NovaTech vs. VoltEdge Side-by-Side (Why Multiples & Lower $WACC$ Can Trick You):**
- **NovaTech:** $V_0 = ₹191$, $P_0 = ₹160$, MoS $+16.2\%$, Range **₹167–₹222** ($P_0$ sits **strictly below** entire range!), $P/E = 9.9\times$, $WACC = 12.70\%$, 4/4 PASS $\implies$ **High-Conviction BUY**.
- **VoltEdge:** $V_0 = ₹164$, $P_0 = ₹195$, MoS $-18.9\%$, Range **₹142–₹192** ($P_0$ sits **strictly above** entire range!), $P/E = 15.0\times$, $WACC = 11.75\%$, 4/4 PASS $\implies$ **High-Conviction SELL**.
- *Big Takeaway:* VoltEdge is bigger, calmer (lower beta & $WACC$), and sports a richer $15\times$ $P/E$—yet it is a **poor investment** at ₹195! **A strong business $\neq$ a good investment if the price is too high.**

> [!note] Five Golden Dashboard Rules (& 5 Mistakes to Fix)
> 1. **Lead with key answers** ($V_0$ vs. $P_0$ on top).
> 2. **Always show sensitivity ranges** (never a lonely single point!).
> 3. **Show only 3–4 material drivers** (never 50 rows of clutter!).
> 4. **Keep identical layouts across all companies** (and round to whole ₹ / 1 decimal %—showing `₹190.6142` is **false precision**!).
> 5. **Use colour strictly for signals** (Green = Pass/Buy, Red = Fail/Sell)—and **if ANY diagnostic test fails, flag it in red and WITHHOLD the call!**
>
> *5-Step Committee Flowchart:* Compare $V_0$ vs. $P_0$ $\to$ Check MoS policy $\to$ Check $P_0$ vs. range $\to$ Verify 4/4 tests PASS (halt if any fail!) $\to$ Verify driver realism $\to$ Issue call.

---

# 12.4 Evidence-Based Investment Recommendations

Never trade on a tiny $\pm 5\%$ gap—forecasts carry estimation noise! Keep three "margin" terms separate: **Profit Margin** (profit/sales), **Operational Breakeven Margin of Safety** (Week 4 sales cushion above zero profit), and **Valuation Margin of Safety ($\text{MoS}$)**:

$$
\text{Margin of Safety (MoS)} = \frac{V_0 - P_0}{V_0}
$$

*(Infosys Check: $V_0 = ₹1,800$, $P_0 = ₹1,500 \implies \text{MoS} = 300 / 1,800 = \mathbf{16.7\%}$ — your estimate can be overstated by up to 16.7% before you overpay!)*

**Pre-Committed Institutional Rating Policy** *(LOCKED before seeing outputs to prevent confirmation bias!)*:
- **BUY (Blue):** $\text{MoS} \ge +15\%$ *(NovaTech: $+16.2\% \to$ Buy)*
- **HOLD (Amber):** $-10\% \le \text{MoS} < +15\%$ *(buffer absorbing small model noise)*
- **SELL (Red):** $\text{MoS} < -10\%$ *(VoltEdge: $-18.9\% \to$ Sell)*
*(Why asymmetric $+15\%$ vs. $-10\%$? Protects capital—demand a bigger safety cushion before buying, exit quicker when overpriced!)*

**Conviction via Range Positioning:**
- **Firm Call (High Conviction):** $P_0$ sits completely *outside* the sensitivity range (NovaTech ₹160 < [₹167, ₹222] = **Firm Buy**; VoltEdge ₹195 > [₹142, ₹192] = **Firm Sell**).
- **Fragile Call (Weak Hold):** $P_0$ sits *inside* the range (Security X: $V_0 = ₹200$, $P_0 = ₹190$, MoS $+5\%$, sits inside [₹180, ₹220] $\to$ **Weak Hold**).

**Four Qualitative Judgement Filters (NovaTech Audit):**
1. **Market Info Check:** NovaTech dropped 15% recently, but news review shows zero business crisis (temporary mispricing).
2. **Peer Driver Alignment:** $ROIC = 20.0\%$ credibly beats 15.0% peer median.
3. **Severe Bear Stress Test:** Recession margin hit drops floor to **₹138** (explicit thesis-break floor).
4. **Sceptic Defence Test:** Strong **economic spread** ($ROIC - WACC = 20.0\% - 12.7\% = \mathbf{+7.3\%}$) proves real value creation!

## The Five-Block One-Page Institutional Memo (Falsifiable!)

Keep every pitch on **one page** across **5 standard blocks**—separating **operational drivers** (why it's worth ₹191) from **catalysts** (events that make the market wake up), and using **gross margin** ($(\text{Sales} - \text{COGS})/\text{Sales}$) as a clean price-war barometer:
1. **Headline:** **BUY NovaTech Ltd** | $V_0$: **₹191** | $P_0$: **₹160** | MoS: **16%**.
2. **Core Thesis (3 quantified pillars):** $ROIC\ 20\%$ vs. $WACC\ 12.7\%$ ($+7.3\%$ spread); $P/E\ 9.9\times$ vs. $14.1\times$ peers; $FCFF$ nearly doubles (₹545 $\to$ ₹1,114 cr).
3. **Valuation & Ranges:** 5-yr DCF = ₹191, sensitivity range **₹167–₹222** ($P_0$ entirely below range).
4. **Quantified Risks (Rupees, not vague prose!):** Price war cutting gross margin $38\% \to 32\%$ cuts value to **₹155** (−19%, below market price!).
5. **Rating Change Trigger (Falsifiable Exit Rule):** Gross margin **$<34\%$ for 2 consecutive quarters** cuts $V_0$ to **₹170** (MoS drops to $5.9\% < 15\%$) $\implies$ **automatic downgrade to Hold!**

*(4 Memo Pitfalls: calling Buy/Sell without MoS/range, shifting cutoffs after seeing outputs, writing vague unquantified risks, or burying the rating on page 3!)*

---

# 12.5 Week 12 Excel Lab (`AFA1_Week12_Lab_Data.xlsx`)

Three tabs: **`ReadMe`**, **`Company Inputs`** (NovaTech rows 5–23 and VoltEdge rows 29–47 in identical order—**exact +24-row offset**!), and **`Engine`** (colour key: Yellow = student formulas, Blue = worked templates, Grey = read-only, **Orange `Engine!B4`** = live Buy threshold at `15%`, `B5` = Sell at `-10%`):
- **Part A (NovaTech Engine + 4 Tests):** Uses **mixed references (`$B13`)**—locking column `B` while letting row `13` move! Explicit PV uses `SUMPRODUCT`; 4 automated `IF` tests verify Known Answer (`< 0.5` or `"No known answer"`), Guard ($g < WACC$), Reasonableness ($50\%$–$85\%$), and Cash Positivity ($FCFF_{2030} > 0$).
- **Part B (Zero-Edit Cloning onto VoltEdge):** Copy rows `9:29` and paste **24 rows down** at row `33`—`$B13` automatically shifts to `$B37`, valuing VoltEdge with **zero formula edits!**
- **Part C (Consolidated Dashboard & Policy Test):** Compares both firms across 8 rows (shocked Low/High via `NPV`, MoS, nested `IF` rating locked to `$B$4` & `$B$5`, range position, `COUNTIF` failed tests). **Policy Experiment:** Raising Orange `B4` from **`15%` $\to$ `20%`** flips NovaTech ($\text{MoS} = +16.2\%$) from **Buy $\to$ Hold**, while VoltEdge ($-18.9\%$) stays **Sell**—proving why thresholds must be locked *before* running the model!

---

# Quick Exam Cheat Sheet

## Plain-English Word List

| Term | Simple Meaning |
| :--- | :--- |
| **Coverage Universe / Earnings Season** | Roster of companies an analyst tracks / quarterly reporting rush where manual models break. |
| **3-Zone Pipeline** | Zone 1 Inputs (editable, SSOT) $\to$ Zone 2 Engine (locked formulas, zero magic numbers) $\to$ Zone 3 Outputs (read-only). |
| **Model Testing vs. Validation** | Checking Zone 2 math/formulas (automated, objective) vs. auditing Zone 1 economic realism (history, peers, moats). |
| **Known Answer / Guard / Direction / Reasonableness** | The 4 formula tests: match reference, $g < WACC$, correct +/- response, $PV(TV)/EV \in [50\%, 85\%]$ & $FCFF_T > 0$. |
| **Regression Testing** | Rerunning the full automated test suite after *every* formula edit to ensure no new bugs crept in. |
| **Hockey-Stick Optimism / False Precision** | Flat past followed by sudden magic forecast jump / showing meaningless decimals like `₹190.6142`. |
| **Margin of Safety ($\text{MoS}$)** | $(V_0 - P_0)/V_0$ — cushion showing how much $V_0$ can be overstated before overpaying (different from upside $/P_0$!). |
| **Firm Call vs. Fragile Call** | Market price $P_0$ sits completely outside the sensitivity range (high conviction) vs. inside the range (weak Hold). |
| **Driver vs. Catalyst** | What creates intrinsic value ($ROIC > WACC$, $FCFF$) vs. the upcoming event that makes the stock price catch up. |
| **Falsifiable Trigger** | Pre-stated observable condition (e.g., gross margin $< 34\%$ for 2 quarters) forcing an automatic downgrade. |

## How to Answer Typical Subjective Exam Questions

1. **"Explain the 3-Zone Automated Valuation Architecture and why silent bugs are deadlier than software crashes."** — Separate Zone 1 (SSOT inputs), Zone 2 (locked universal 7-step DCF formulas), and Zone 3 (read-only outputs). Unlike crashes (`#DIV/0!`), silent bugs—like adding $+\Delta NWC$ (₹224) or omitting Net Debt (₹223) on NovaTech vs. true ₹191—look plausible and instantly corrupt *every* covered company sharing Zone 2!
2. **"Contrast Model Testing vs. Model Validation, and illustrate with NovaTech's 4 formula tests and VoltEdge's margin flag."** — Testing checks Zone 2 math (NovaTech passes Known Answer ₹190.6 vs. ₹191, Guard $5\% < 12.7\%$, Direction, Reasonableness $75\% \in [50\%, 85\%]$). Validation checks Zone 1 realism: VoltEdge passes all math tests, yet its $13.0\%$ EBIT margin forecast is flagged because 5-yr history is flat at $12.3\%$ (peers $12.5\%$). Also warn against `IFERROR(..., 0)` masking `#DIV/0!`!
3. **"Compare Performance Dashboards vs. Valuation Dashboards and outline the 5-Panel Blueprint."** — Performance (Week 3) tracks past audited history for managers; Valuation (Week 12) tracks forward $FCFF$, sensitivity ranges, and Buy/Hold/Sell for investors. Panels: (1) $V_0, P_0$, MoS; (2) $\pm 0.5\%$ sensitivity range bar with $P_0$; (3) 3–4 material drivers; (4) 4 diagnostic pass/fails (withhold call if any fail!); (5) final call. Cite NovaTech (Buy: ₹160 < [₹167, ₹222]) vs. VoltEdge (Sell: ₹195 > [₹142, ₹192] despite lower $WACC$!).
4. **"Explain Valuation Margin of Safety, why institutional Buy/Sell thresholds are asymmetric and pre-committed, and Firm vs. Fragile conviction."** — $\text{MoS} = (V_0 - P_0)/V_0$ (Infosys: $(1800-1500)/1800 = 16.7\%$). Pre-committed rules (**Buy $\ge +15\%$**, **Hold $[-10\%, +15\%)$**, **Sell $< -10\%$**) stop confirmation bias (raising Buy cutoff to 20% flips NovaTech to Hold!); asymmetry protects capital. $P_0$ outside the sensitivity band = Firm Call; inside = Weak Hold (Security X at ₹190 inside [₹180, ₹220]).
5. **"Outline the 4 Qualitative Filters and 5-Block One-Page Recommendation Memo using NovaTech."** — 4 Filters: News/market check, peer $ROIC$ alignment (20% vs. 15%), Bear floor (₹138), Sceptic Defence ($ROIC - WACC = +7.3\%$). 5 Blocks: (1) Headline (BUY ₹191 vs. ₹160, 16% MoS), (2) 3 quantified thesis pillars, (3) DCF & ₹167–₹222 range, (4) Quantified risk (price war gross margin $38\% \to 32\% \implies ₹155$), (5) Falsifiable trigger (gross margin $< 34\%$ for 2 quarters $\implies ₹170 \to$ Hold).
