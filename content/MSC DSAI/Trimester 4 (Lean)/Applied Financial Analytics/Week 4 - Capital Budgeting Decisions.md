> [!info] Lean Exam Briefing
> **The Big Picture:** Capital budgeting turns noisy multi-year investment ideas into disciplined, cash-based decisions—separating real shareholder wealth creation from accounting illusions, metric traps, and sponsor optimism.
> **Read Time:** ~7 min | **Full Deep-Dive:** [Open Original Note](<../../Trimester 4/Applied Financial Analytics/Week 4 - Capital Budgeting Decisions.md>)

# The Big Picture: What This Week Is Really About

Weeks 1–3 taught you to act like a medical examiner looking backward at a company's financial statements, ratios, and dashboards. **Week 4** flips the lens completely: now you're sitting inside the boardroom *before* the money gets spent, deciding which multi-year bets actually create **shareholder value** when capital is finite. Every single concept hangs on one real-world dilemma: **NovaTech Limited** (an NSE-listed consumer electronics maker with ₹400 cr in cash and ₹420 cr in prior-year CapEx) is deciding whether to commit ₹1,000 cr to build a brand-new factory (**Project A**) or spend ₹400 cr net on an automation retrofit (**Project B**).

Think of the week as a five-act story where solving one problem immediately exposes the next headache. First, you learn how to build **clean incremental cash flows** without getting fooled by paper depreciation, sunk costs, or interest expenses (Section 4.1). Once you have those cash flows, you realize you can't just add them up because a rupee five years from now isn't worth a rupee today—so you bring in discounting, **NPV**, **IRR**, Payback, and **PI**, and watch them *disagree* on which project wins (Section 4.2). Even after picking a winner, you discover that a tiny 2 percentage-point nudge in the hurdle rate flips the whole recommendation, forcing you to stress-test assumptions with **sensitivity, breakeven, and scenario analysis** (Section 4.3). From there, you step back into institutional reality: how **five-gate governance**, Indian tax rules, and **Year 3 post-audits** keep biased humans from wrecking a great model (Section 4.4). Finally, you wire the entire logic into an audit-proof **Excel workbook** without falling for Excel's infamous `NPV()` trap (Section 4.5).

---

# 4.1 Foundations & Incremental Cash Flow Estimation

Before touching a single formula, keep three meanings of "capital" straight. **Capital expenditure (CapEx)** is cash sunk into long-lived physical assets like plants and machines (unlike routine **operating expenses, OpEx**, such as salaries and electricity used up inside a year). **Working capital** is short-term cash trapped in inventory and receivables, and **financial capital** is the debt-and-equity pool funding the firm. **Capital budgeting** is the structured process for choosing among investments whose cash flows stretch past one year—the exact same engine used in project finance, private equity buyouts, and M&A.

Smart firms run it as a closed four-step loop rather than a one-off vote:

```mermaid
flowchart LR
    A["1. Idea Generation"] --> B["2. Project Analysis"]
    B --> C["3. Firm-Wide Budgeting"]
    C --> D["4. Monitoring & Post-Audit"]
    D -->|"Variance feedback"| A
```

Notice how proposals are grouped before modeling: **maintenance investments** preserve existing capacity or satisfy legal mandates (like replacing obsolete gear), while **growth investments** chase new capacity or products and carry much higher demand risk. Just as importantly, **independent projects** don't interfere with each other (accept all winners if cash is unlimited), whereas **mutually exclusive projects** force an either/or choice—like NovaTech picking Project A *or* Project B.

## The Five Rules That Keep Cash Flows Honest

Here is the first classic mistake: using accounting profit instead of cash. Accrual accounting deducts **depreciation** (spreading a tangible asset's cost) and **amortization** (spreading an intangible asset's cost like patents or software—don't confuse this with *loan amortization*, which is cash debt repayment) on paper while ignoring the giant upfront CapEx check and working-capital lockups. If you subtract the ₹2 cr machine purchase on Day 0 *and* subtract ₹40 lakh/year of depreciation later, you've just double-counted the exact same machine.

Five absolute rules fix this distortion:

1. **Cash flows, not accounting profit:** Strip out non-cash charges, but keep the *cash tax savings* those charges create.
2. **Only incremental cash flows ("With minus Without"):** Ignore **allocated overheads** (like reassigning the CEO's salary on paper); count only **truly incremental overheads** (like hiring new plant security).
3. **Include opportunity costs:** If a project grabs an existing firm asset (say, owned land you could otherwise sell for ₹50 cr or lease for ₹4 cr/yr), charge the project for that forgone value.
4. **Include working capital additions and recoveries:** Rising sales tie up cash in **Net Working Capital (NWC)** = Inventory + Receivables − Payables. That's a cash outflow going in and a tax-free cash recovery coming back out at wind-down (ignoring it still destroys **time value of money**, because cash sits locked up across NovaTech's multi-year life, e.g., its 51-day cash conversion cycle).
5. **Exclude financing costs:** Leave interest, debt repayments, and dividends *out* of project cash flows. Investors' required returns are already baked into the discount rate—subtracting interest in the numerator too double-penalizes the project.

Two extra boundary tests trip students up constantly. A **sunk cost** is money already spent or irreversibly locked in, so it shows up identically in both the "with" and "without" worlds and cancels right out—like a ₹20 cr BCG market-entry study for Saudi basmati rice exports once the report lands on your desk. An **externality**, by contrast, is a real spillover onto existing lines: negative **cannibalization** (say, Apple launching iPhone 18 and pulling monthly sales away from iPhone 17) must be *deducted*, while verified positive **synergy** is *added*, even if the impact lands in another division's P&L.

## The Tax Shield & Project Timeline

Even though depreciation ($D$) isn't cash leaving your bank account, tax authorities let you subtract it from pre-tax operating cash profit (**EBITDA**) to lower taxable **EBIT**. That creates a real cash gift called the **depreciation tax shield**:

$$
\text{OCF} = \text{EBITDA}(1 - T) + D \cdot T
$$

In plain English, this just says: *your after-tax operating cash flow equals your operating cash profit after taxes, plus the tax bill you dodged thanks to depreciation ($D \cdot T$).* At a 25% tax rate, ₹40 cr of depreciation cuts your cash tax check by exactly ₹10 cr.

Lay every project along a three-phase timeline:
- **Year 0 (Initial Outlay):** Net CapEx (after subtracting recoverable indirect taxes like India's **18% GST Input Tax Credit (ITC)**) plus initial NWC.
- **Operating Years ($t = 1 \dots n$):** Annual OCF adjusted for externalities like cannibalization and any extra NWC build-ups.
- **Terminal Year ($t = n$):** Add tax-free NWC recovery plus **after-tax salvage value**, $S - T(S - BV_n)$—in plain English, *you pocket the scrap/resale proceeds ($S$), adjusted for tax on your gain (or tax credit on your loss) versus ending book value ($BV_n$).* If the asset is fully depreciated ($BV_n = 0$), that simplifies to $S(1 - T)$.

## Intuition From the Two Worked Cases

In **NovaTech's case** ($T = 25\%$), applying these rules exposes two very different cash profiles. **Project A** (new plant) requires ₹900 cr CapEx + ₹100 cr NWC = −₹1,000 cr outlay (ignoring the ₹20 cr sunk market study and ₹15 cr/yr interest), deducts ₹40 cr/yr cannibalization, gets a ₹45 cr/yr tax shield, and ends with ₹175 cr in terminal recoveries (₹100 cr tax-free NWC + ₹75 cr after-tax salvage). It is big and **back-loaded**, piling up ₹1,660 cr in nominal inflows and peaking in Year 5. **Project B** (automation retrofit) cuts a ₹472 cr invoice down to a −₹400 cr net outlay after stripping out ₹72 cr of recoverable 18% GST ITC; it generates ₹685 cr in **front-loaded** cost-savings inflows peaking in Year 1, with no NWC or salvage.

And **Jayant's IIM Ahmedabad MBA decision** brings the rules home on a personal level: his past ₹2 lakh GMAT coaching is a *sunk cost* (excluded); his true economic outlay is ₹25 lakh tuition *plus* ₹40 lakh in forgone salary (*opportunity cost* = ₹65 lakh); and his Year-1 post-MBA incremental cash flow is ₹50 lakh − ₹25 lakh = ₹25 lakh (*with minus without*), not ₹50 lakh.

---

# 4.2 Quantitative Appraisal Metrics & Metric Conflicts

Project A pays ₹1,660 cr on ₹1,000 cr; Project B pays ₹685 cr on ₹400 cr. You still can't rank them by summing raw nominal rupees, because **time value of money**—driven by forgone opportunity return, cash flow risk, and inflation—means a rupee today beats a rupee tomorrow.

The exchange rate across time is the **discount rate** ($r$), also called the **hurdle rate**, **opportunity cost of capital**, or **WACC** (NovaTech uses $r = 12\%$). Watch out for a classic exam trap: *$r$ is NOT the interest rate on a specific bank loan.* Financing a risky biotech plant requiring 16% with a cheap 8% secured loan doesn't make the plant any safer; $r$ reflects the business risk investors demand on an equivalent-risk alternative. **Compounding** pushes cash forward by multiplying by $(1+r)^t$; **discounting** pulls future cash back to today by dividing by $(1+r)^t$ (multiplying by the **discount factor** $DF_t = (1+r)^{-t}$).

## The Four Appraisal Metrics Side by Side

| Metric | Plain-English Meaning | Decision Rule | Main Strength / Blind Spot |
| :--- | :--- | :--- | :--- |
| **Net Present Value (NPV)** | Present value of all inflows minus upfront outlay | Accept if $\text{NPV} > 0$; pick highest $\text{NPV}$ among mutually exclusive | Gold standard: directly measures surplus wealth created. ($\text{NPV} = 0$ means you earned *exactly* $r\%$, not zero profit.) |
| **Internal Rate of Return (IRR)** | The break-even discount rate that forces $\text{NPV} = 0$ | Accept independent conventional project if $\text{IRR} > r$ | Intuitive % return, but breaks on non-conventional sign flips (multiple IRRs) and assumes reinvestment at the project's own IRR. **MIRR** fixes both by compounding inflows at $r$. |
| **Payback / Discounted Payback** | Years needed to earn back the upfront outlay (raw vs. discounted cash) | Preliminary liquidity/risk screen only (e.g., max 5-year cap) | Easy sanity check (note: cash-recovery liquidity ≠ share trading liquidity), but ignores post-payback flows and penalizes long-term projects; raw Payback also ignores time value of money. |
| **Profitability Index (PI)** | Present value generated per ₹1 invested ($1 + \text{NPV}/\|CF_0\|$) | Accept if $\text{PI} > 1.0$; ranks projects under capital rationing | Great for "bang per scarce rupee," but ignores project scale when capital is unconstrained. |

## Why NPV and IRR Pick Different Winners at NovaTech

In the standalone ₹10 lakh example at $r = 13.5\%$, both metrics agree: NPV is ₹3,19,514 (> 0) and IRR is ~24.3% (> 13.5%), so accept. *Independent* conventional projects always agree on accept/reject.

Trouble starts when **mutually exclusive** projects differ in **scale** or **timing**—just like NovaTech's A vs. B at $r = 12\%$:

| Metric | Project A (New Plant) | Project B (Retrofit) | Winner |
| :--- | :---: | :---: | :---: |
| Initial Outlay | ₹1,000 cr | ₹400 cr | — |
| **NPV (at 12%)** | **₹140.2 cr** | ₹108.3 cr | **Project A** |
| **IRR** | 16.8% | **23.6%** | **Project B** |
| **Payback Period** | 3.6 yrs (Disc.: 4.5 yrs) | **2.5 yrs** | **Project B** |
| **Profitability Index (PI)** | 1.14 | **1.27** | **Project B** |

Project B sweeps IRR, Payback, and PI—yet **Project A wins** because with unconstrained capital it creates roughly **₹32 cr more shareholder wealth**. Two mechanics cause this split:
1. **The Scale Effect ("IRR Illusion"):** IRR is a scale-free percentage; earning 16.8% on ₹1,000 cr beats earning 23.6% on ₹400 cr when you have ₹2,000 cr available.
2. **Reinvestment Assumptions:** Standard IRR implicitly assumes interim cash gets reinvested at the project's own lofty IRR (23.6% for B), inflating front-loaded deals, whereas NPV assumes realistic reinvestment at the cost of capital ($r = 12\%$).

## NPV Profiles, Crossover Rates, and Capital Rationing

Plot each project's NPV against $r$ to get an **NPV Profile**. At $r = 0\%$, the curve hits the vertical axis at raw nominal net cash flow (₹660 cr for A vs. ₹285 cr for B); on the horizontal axis ($\text{NPV} = 0$), it hits **IRR** (16.8% vs. 23.6%). Because Project A is **back-loaded**, rising $r$ crushes its distant Year 5 cash flow harder—giving A a much *steeper* slope than front-loaded B.

The two curves intersect at the **crossover rate ($r^*$)**, where $\text{NPV}_A = \text{NPV}_B$—algebraically just the IRR of the incremental "upgrade" stream $(CF_{A,t} - CF_{B,t})$, representing the extra ₹600 cr needed to step up from B to A. For NovaTech, **$r^* = 13.6\%$**, a razor-thin **1.6 percentage points** above the 12% hurdle rate. Below 13.6%, pick A; nudge $r$ to just 14%, and the upgrade destroys value—**flipping the winner to Project B** (₹86.2 cr vs. ₹77.8 cr).

Finally, what if money *isn't* unlimited? Under **capital rationing**—either *hard* (external markets refuse funding) or *soft* (internal board budget cap)—you maximize **combined NPV** inside the ceiling. Don't blindly take the single biggest NPV or stop at a naive PI sort; because projects are indivisible, test feasible combinations. With a hard ₹1,000 cr ceiling, NovaTech's **Project B (₹400 cr, NPV ₹108 cr) + independent Project C (₹600 cr, NPV ₹50 cr)** deploys the full ₹1,000 cr and delivers **₹158 cr combined NPV**, beating Project A alone (₹140 cr) by ₹18 cr!

> [!note] Three-Branch Decision Rule Summary
> - **Independent, unlimited capital:** Accept every project with $\text{NPV} > 0$.
> - **Mutually exclusive, unlimited capital:** Pick the single highest positive $\text{NPV}$.
> - **Capital rationing:** Maximize combined $\text{NPV}$ using $\text{PI}$ ranking plus feasible-bundle checks for indivisible projects.

---

# 4.3 Risk Assessment: Sensitivity, Breakeven, and Scenarios

A single base-case number like "NPV = ₹140 cr" creates a dangerous **illusion of certainty**. On Project A, a 2 pp rise in $r$ slices ₹62 cr off NPV, and a 10% revenue dip wipes out ₹98 cr. Before releasing a rupee, smart boards run a four-stage deterministic stress test: Base NPV → One-Variable Sensitivity → NPV Breakeven → Multivariable Scenarios.

## One-Variable Sensitivity & Tornado Charts

**Sensitivity analysis** nudges *one input at a time* between pessimistic and optimistic bounds while freezing everything else (*ceteris paribus*), tracked via the **Sensitivity Coefficient** ($\Delta \text{NPV} / \Delta \text{Input}$—for Project A, ₹9.8 cr per 1% shift in revenue) and total **NPV Swing** (Optimistic − Pessimistic). Stack those swings widest-to-narrowest and you get a **Tornado Chart**.

For Project A, the Tornado sends a loud governance message: **annual cannibalization (₹216 cr swing)**, **construction CapEx (₹200 cr)**, and **incremental revenue (₹197 cr)** each move NPV roughly 1.5× more than the **discount rate (₹130 cr)**. Translation: stop obsessing over decimal places in $r$ and spend due diligence locking down fixed-price construction bids and sharper cannibalization studies.

## Financial Breakeven & Margin of Safety

Keep three flavors of breakeven separate: *accounting breakeven* (EBIT = 0, ignores time value), *cash breakeven* (OCF = 0, ignores CapEx recovery), and **financial (NPV) breakeven** ($\text{NPV} = 0$, meaning you recover CapEx *plus* the full 12% required return). The cushion between your base assumption and that $\text{NPV} = 0$ cliff is the **margin of safety** (not to be confused with profit margin). Steeper sensitivity lines mean tighter cushions:
- **Revenue** can fall **14.2%** before NPV hits zero.
- **CapEx** can overrun **+14.0%** (up to ₹1,140 cr).
- **Discount rate ($r$)** can climb **+4.8 pp** (to 16.8%—which is always $\text{IRR}_A$ by definition!).
- **Cannibalization** can jump **+130%** (from ₹40 cr to ₹92 cr/yr).

## Multivariable Scenarios & Three Modeling Traps

One-variable tests miss a brutal real-world truth: bad things happen *together*. When demand slows down, credit tightens and $r$ jumps at the same time. **Scenario analysis** bundles correlated inputs into coherent states (Pessimistic, Base, Optimistic) and measures dispersion via the **Range Span** (Optimistic − Pessimistic).

Across NovaTech's three states—Pessimistic ($r = 14\%$ + weak demand), Base ($r = 12\%$), Optimistic ($r = 10\%$ + strong demand)—**Project A** swings from **−₹16 cr to +₹313 cr** (a huge **₹329 cr Range Span**, actively *destroying value* in a downturn), whereas cost-saving **Project B** stays safely positive from **+₹86 cr to +₹132 cr** (a calm **₹46 cr Range Span**). Which one you choose depends on your **risk appetite** and **balance-sheet resilience**.

> [!warning] Three Classic Risk-Modeling Pitfalls
> 1. **False independence:** Shocking one input at a time hides correlated joint downturns.
> 2. **Averaging scenarios:** Discrete scenarios carry no assigned probabilities—never take a simple average of Pessimistic, Base, and Optimistic NPVs and call it "expected NPV."
> 3. **Optimism bias & agency problems:** Sponsors inflate revenues and lowball costs (often driven by *empire building*—wanting bigger budgets). Use breakeven cushions as hard guardrails.

Remember the clean progression across methods: **sensitivity** moves one deterministic dial; **scenarios** bundle correlated dials into discrete unprobabilized snapshots; **Monte Carlo simulation** (Week 5) draws thousands of random combinations from continuous distributions—revealing, for example, Project A's 35% probability of loss despite its shiny ₹140 cr base case.

---

# 4.4 Governance, Indian Tax Rules, and Post-Audit Discipline

Even a textbook-perfect spreadsheet gets torpedoed by bad governance. Six recurring errors regularly distort Project A's NPV by **₹120–160 cr or more** (shown visually in an *error-distortion waterfall*): (1) including sunk costs, (2) double-counting interest/financing flows, (3) **mixing nominal and real values**, (4) omitting NWC or cannibalization, (5) ranking mutually exclusive projects by IRR, and (6) sponsor optimism bias.

Pause on Error #3 because exams love it: **nominal cash flows** (actual future rupees including inflation) *must* be discounted at a **nominal rate**, and **real cash flows** (constant purchasing power) at a **real rate**. Discounting 6%-inflated nominal flows at a 5% real rate hides inflation from the denominator and wildly exaggerates NPV.

## The Five-Gate Appraisal Checklist & the "Strategic" Fallacy

Before any money leaves the bank, disciplined firms march proposals through five **stage-gate** quality checks:

| Gate | Focus | Core Check |
| :---: | :--- | :--- |
| **Gate 1** | Cash Flows | Incremental after-tax only; include NWC, opportunity costs, externalities; exclude sunk & financing flows. |
| **Gate 2** | Discount Rate | Explicit, risk-justified, and inflation-matched (nominal-to-nominal or real-to-real). |
| **Gate 3** | Technique Hierarchy | NPV primary; IRR/PI secondary (PI guides rationing); Payback strictly a preliminary screen. |
| **Gate 4** | Stress Testing | No single-point estimates; require Tornado, breakeven cushions, and coherent scenarios. |
| **Gate 5** | Follow-Up Protocol | **Freeze** the approved forecast, set explicit triggers, and book a **post-audit date** (usually Year 3). |

And watch out for the **"strategic project" fallacy**: slapping the label *"strategic"* on a negative-NPV project still destroys shareholder capital. If a beachhead investment genuinely creates valuable follow-on opportunities, model and value those options explicitly (that's **Week 6: Real Options Valuation**).

## India-Specific Tax Rules & NovaTech's Year 3 Post-Audit

Appraisals and post-audits in India must verify three statutory levers:
- **WDV Tax Depreciation:** Shareholder books often use straight-line depreciation, but India's Income Tax Act mandates **Written Down Value (WDV)** (declining-balance) across **asset blocks**. That front-loads tax deductions, generating a bigger Year 1 depreciation tax shield (₹120 cr verified in NovaTech's audit) and boosting NPV through time value of money.
- **GST Input Tax Credit (ITC):** Recoverable 18% GST on CapEx stays out of net project outlay (reducing Project B's ₹472 cr invoice to ₹400 cr).
- **State Tax Incentives:** Capital subsidies, **SGST** reimbursements, and industrial tax holidays must be tracked to confirm timely filing and actual cash receipt.

**Post-audits** close the loop by comparing realized numbers against the timestamped **frozen forecast** ($\text{Actual} - \text{Frozen Forecast}$). Treat them as **organizational memory**—a learning engine, not a blame session. On NovaTech Project A, the board granted *conditional approval* (hard ₹1,000 cr CapEx cap to stop scope creep, an early demand-review trigger if revenue lags >10% ahead of the −14.2% breakeven, and a mandatory Year 3 post-audit). When Year 3 arrived, revenue missed by **−₹150 cr (−7.5%)** and after-tax cash flow by **−₹30 cr (−9.5%)**. Root-cause decomposition revealed something vital: manufacturing costs and all India tax benefits hit plan, while **100% of the revenue miss was commercial optimism**—₹80 cr from over-optimistic market share (16% vs. 18%) and ₹70 cr from an unmodeled 8% competitive price cut. The organizational-learning fixes carried straight into Project C: apply a **10 percentage-point haircut** to new-category market-share forecasts and mandate a **competitive pricing stress test** at Gate 4.

---

# 4.5 Excel Lab Methodology & Modeling Traps

The Week 4 experiential lab (`AFA1_Week4_Lab_Data.xlsx`) translates NovaTech's entire case into four linked tabs—separating data, assumptions, math, and executive decisions:
- **`ReadMe`:** Sets scope, timing conventions ($t = 0$ outlay; year-end inflows $t = 1 \dots 5$), single-cell hurdle rate placement (`Decide!B3 = 12%`), and color coding (Yellow = user formulas; Blue = instructor examples; Grey = static labels).
- **`Cash Flows`:** Read-only locked reference schedules for Projects A and B.
- **`Decide` (Parts A–C):** Links discount factors dynamically via **absolute referencing** (`=1/(1+$B$3)^t`), verifies NPV two ways, computes IRR/Payback/NPV Profile ($8\%$–$18\%$), builds the incremental stream $A - B$, and demonstrates how flipping `B3` from 12% to 14% reverses the winner from A to B.
- **`Memo` (Part D):** A crisp five-line committee note to **Meridian Capital** naming the winner and NPVs at 12%, explaining why NPV beats IRR/Payback, citing the 13.6% crossover rate, giving one-sentence time-value intuition, and flagging the single factor that flips the vote.

> [!warning] Classic Excel Trap: `NPV()` vs. `IRR()` Ranges
> Excel's `NPV()` assumes the *first* cash flow sits at **Year 1**, not Year 0—so passing `CF_0:CF_5` silently discounts your Day-0 check!
> - **Correct NPV:** `=NPV(rate, CF_1:CF_5) + CF_0`
> - **Correct IRR:** `=IRR(CF_0:CF_5)` (must include `CF_0` to catch the sign change; use `=XIRR(values, dates)` for irregular dates).
> - **Dynamic Crossover:** Subtract Project B from Project A for $t = 0 \dots 5$, then run `=IRR(diff_0:diff_5)` (= 13.6%).

> [!summary] Five-Step Capital Budgeting Blueprint (and What Comes Next)
> (1) Estimate incremental after-tax cash flows → (2) Discount at a consistent, risk- and inflation-matched hurdle rate → (3) Decide by NPV (or feasible combined NPV under rationing) → (4) Stress-test with Tornado, breakeven, and scenarios → (5) Enforce five-gate governance and post-audits. Two blind spots remain—no continuous probabilities and passive Day-0 management—which set up **Week 5 (Monte Carlo simulation & decision trees)** and **Week 6 (Real Options Valuation)**, before scaling up to whole-company valuation in Weeks 7–8.

---

# Exam Cheat Sheet: Key Points to Write

## Key Terms & Plain-English Meanings

| Term / Acronym | Plain-English Meaning |
| :--- | :--- |
| **CapEx / OpEx / NWC** | Long-lived asset cash outlay / routine annual expense / cash trapped in Inventory + Receivables − Payables. |
| **Sunk Cost** | Past, unrecoverable spending — *always excluded* from incremental cash flows. |
| **Opportunity Cost** | Forgone value of an existing asset diverted to the project — *always included*. |
| **Externality (Cannibalization / Synergy)** | Negative spillover stealing existing sales (*deduct*) or positive spillover lifting them (*add*). |
| **Depreciation Tax Shield ($D \cdot T$)** | Cash tax saved because non-cash depreciation lowers taxable EBIT. |
| **Hurdle Rate / WACC ($r$)** | Risk-adjusted minimum required return on equivalent-risk assets (not a bank loan rate). |
| **NPV / IRR / MIRR / PI** | Surplus wealth in ₹ / break-even rate setting NPV = 0 / IRR fixing reinvestment at $r$ / PV per ₹1 invested. |
| **Crossover Rate ($r^*$)** | Discount rate where two mutually exclusive projects tie on NPV (IRR of $A - B$). |
| **Hard vs. Soft Capital Rationing** | External market funding limit vs. internal board spending cap. |
| **Tornado Chart / Range Span** | Ranked 1-variable NPV swings / gap between Optimistic and Pessimistic multivariable NPVs. |
| **Financial (NPV) Breakeven / Margin of Safety** | Input level forcing NPV = 0 / cushion between base assumption and that threshold. |
| **WDV / GST ITC** | India's declining-balance tax depreciation (front-loaded shield) / recoverable 18% GST on CapEx. |
| **Frozen Forecast / Post-Audit** | Locked Day-0 model compared to actuals (usually Year 3) to build organizational memory. |

## If Asked in the Exam

- **"Which cash flows belong in capital budgeting?"** → State the 5 rules ("with vs. without"), apply $\text{OCF} = \text{EBITDA}(1 - T) + D \cdot T$, include opportunity costs, cannibalization, NWC build/recovery, and after-tax salvage $S - T(S - BV_n)$; explicitly exclude sunk costs, allocated overheads, and financing flows.
- **"Why did NPV and IRR disagree, and which wins?"** → Cite the *scale effect* ("IRR illusion") and *reinvestment rate assumption* (IRR reinvests at IRR; NPV at $r$). Define the *crossover rate* ($r^* = \text{IRR}(A - B)$) and link to front- vs. back-loaded NPV profile slopes. Default to highest NPV unless capital is rationed (then maximize combined NPV across feasible bundles using PI).
- **"Compare sensitivity, breakeven, scenario analysis, and simulation."** → One dial at a time (Tornado ranks due diligence) vs. threshold where NPV = 0 (safety cushion; breakeven $r =$ IRR) vs. coherent correlated bundles (Range Span; never average!) vs. Week 5 continuous probability distributions.
- **"How do governance and Indian tax rules improve project appraisal?"** → Walk through the **Five-Gate Checklist**, debunk the "strategic project" fallacy (quantify follow-on options instead), note WDV asset-block shields, 18% GST ITC, and state incentives, and explain post-audit variance decomposition as learning rather than blame.
- **"What are the main Excel capital budgeting traps?"** → Contrast `=NPV(rate, CF_1:CF_5) + CF_0` vs. `=IRR(CF_0:CF_5)`, mention `XIRR()` for irregular dates, single-cell `$B$3` referencing, and `=IRR(diff_0:diff_5)` for exact crossover rate.

## Common Traps to Avoid

- **Treating the bank loan rate as the hurdle rate ($r$):** Discount rate reflects *project business risk*, not how cheaply you borrowed.
- **Mixing nominal and real:** Always match nominal cash flows with nominal $r$, or real cash flows with real $r$.
- **Double-counting depreciation or interest:** Never deduct depreciation as a cash cost after counting CapEx, and never subtract interest from OCF when financing cost is already inside $r$.
- **Passing `CF_0` inside Excel's `NPV()` or averaging discrete scenario NPVs:** Both silently corrupt your final valuation.
