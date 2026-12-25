> [!info] Beginner-Friendly Lean Notes
> **What This Week Answers:** When a company has limited money and wants to spend crores on a big multi-year project (like a new factory), how does it figure out whether that project actually makes owners richer—and avoid falling for bad math or wishful thinking?
> **Read Time:** ~10 min | **Full Detailed Notes:** [Open Original Note](<../../Trimester 4/Applied Financial Analytics/Week 4 - Capital Budgeting Decisions.md>)
> *(Currency key: **₹** = Indian Rupees; 1 lakh = 100,000; 1 crore = 100 lakh = 10 million.)*

# The Big Picture: Looking *Forward* Inside the Boardroom

Weeks 1–3 looked **backward**—grading how a company performed in the past. **Week 4 flips to the future!** Now you are sitting inside the boardroom *before* spending big money.

Our running story: **NovaTech Ltd** (with ₹400 cr cash and ₹420 cr last-year asset spending) must pick **one** of two 5-year bets:
- **Project A (Brand-new factory):** Costs ₹1,000 cr upfront (big, slow to pay back, huge later upside).
- **Project B (Upgrading/automating the existing factory):** Costs ₹400 cr net upfront (smaller, faster savings, lower risk).

Week 4 solves this step by step: estimate **clean real-world cash flows** (`4.1`) → adjust for the fact that **money tomorrow is worth less than money today** and pick the right scoreboard (`4.2`) → **stress-test** what happens if guesses go wrong (`4.3`) → add **real-world company rules, Indian tax rules, and Year 3 check-ups** (`4.4`) → build it cleanly in **Excel** (`4.5`).

---

# 4.1 Building Clean Cash Flows (What Counts and What Doesn't)

**Capital budgeting** simply means deciding which big, multi-year investments are worth doing (the same logic used for factories, infrastructure **project finance** [funding standalone mega-projects purely off their own cash], **private equity** [buying/fixing private firms], and **M&A** [buying or merging companies]). Unlike everyday **OpEx** (operating expenses used up fast, like electricity and monthly salaries), **$CapEx$** locks up money for years.

**The 4-Step Loop:** `(1) Pitch ideas` → `(2) Estimate cash & check math` → `(3) Pick best mix inside budget` → `(4) Check results years later (post-audit)` — and feed lessons back into Step 1!

**Two ways to group projects:**
- *Purpose:* **Maintenance** (replacing old/obsolete machines or obeying laws) vs. **Growth** (bigger capacity, new products — riskier!).
- *Relationship:* **Independent** (you can do both if you have money) vs. **Mutually exclusive** (picking one blocks the other—like NovaTech's Project A vs. Project B!).

## Five Golden Rules of Counting Project Cash

Never use **accounting profit**! Paper profit subtracts **depreciation** (spreading a machine's cost on paper) and ignores upfront cash checks and working-capital lockups. If you already subtracted a ₹2 cr machine check on Day 1 *and* subtracted ₹40 lakh/yr depreciation, you would double-count the same machine!

1. **Count real after-tax cash, NOT paper profit.** *(Keep depreciation only because it lowers your tax bill!)*
2. **Only count what CHANGES ("With vs. Without"):** Include only *new* extra cash caused by the project. Ignore **allocated overheads** (existing head-office bills like CEO salary just shuffled onto the project on paper), but include *truly new* costs (like ₹3 cr/yr for new factory security).
3. **Count Opportunity Costs (what else you gave up):** If the project uses empty company-owned land you could otherwise sell for ₹50 cr or rent out for ₹4 cr/yr, charge that lost value to the project! *(Real-life MBA example: Jayant leaves a ₹20L/yr job for a 2-yr ₹25L MBA. Real cost = ₹25L tuition + **₹40L lost salary** = **₹65L**! And extra Year 1 gain = ₹50L new salary − ₹25L old-track salary = **₹25L**, not ₹50L!)*
4. **Count Working Capital (cash temporarily tied up) & its return:** New sales require extra stock and unpaid customer bills minus unpaid supplier bills (**$NWC$**). That's cash **out** at the start, and **tax-free cash back** at the end when inventory sells and customers pay! *(Ignoring it still ruins math because locking cash for 5 years loses time value!)*
5. **EXCLUDE financing costs (loan interest, loan repayments, dividends):** Why? Because the cost of borrowing/owner returns is **already** baked into the discount rate in Section 4.2! Subtracting 10% interest *here* AND discounting at 10% *there* double-punishes the project.

> [!warning] Three Classic "Include or Exclude?" Terms
> - **Sunk Cost → ALWAYS EXCLUDE:** Money already spent and gone forever regardless of your choice (e.g., NovaTech's ₹20 cr past market survey, Jayant's ₹2L old GMAT coaching, a ₹20 cr consulting study already delivered). Algebraically it cancels out in `(With − S) − (Without − S)`.
> - **Cannibalization (Negative Externality) → SUBTRACT:** If launching a new product steals sales from your *own* existing products (like iPhone 18 hurting iPhone 17 sales, or NovaTech's plant stealing ₹40 cr/yr from older lines), deduct that lost **contribution** (sales minus variable making cost)—even if it hurts a different department!
> - **Synergy (Positive Externality) → ADD:** Real extra sales the new project brings to your existing lines.

## After-Tax Cash Flow & the Depreciation Tax Shield

Even though **depreciation ($D$)** doesn't spend cash, tax rules let you subtract it before calculating tax—**saving real cash taxes**! That saving ($D \times T$) is the **depreciation tax shield**.
- *Simple proof:* Operating cash profit ($EBITDA$) = ₹100 cr, tax rate $T = 25\%$. Without depreciation, tax = ₹25 cr (keep ₹75 cr). With ₹40 cr depreciation, taxable profit drops to ₹60 cr → tax = ₹15 cr (keep **₹85 cr**—an extra **₹10 cr** = $40 \times 25\%$!).

$$
\text{Operating Cash Flow (OCF)} = EBITDA(1 - T) + D \cdot T
$$
*(Same answer as `(EBITDA − D)(1 − T) + D`!)*

## Three Timeline Stages (and NovaTech's Numbers)

1. **Year 0 (Start):** Net asset cost **after subtracting recoverable taxes** (like India's 18% **GST Input Tax Credit / ITC** — GST paid on buying machines that gets refunded/offset against GST you collect from customers!) + initial $NWC$ lockup.
2. **Years 1–5 (Operating):** Annual $OCF$ minus any cannibalization or extra $NWC$.
3. **Final Year (End Recoveries):** Tax-free $NWC$ coming back + **After-Tax Salvage Value** (selling worn-out gear for scrap price $S$ minus tax on any profit vs. leftover paper **book value** $BV_n$):
   $$
   \text{After-Tax Salvage} = S - T(S - BV_n)
   $$
   *(If $BV_n = 0$, simply $S(1 - T)$! If sold below book value, the tax loss actually gives you a small tax refund.)*

**Resulting Cash Flows (Tax rate 25%, straight-line depreciation):**
- **Project A (New Plant):** ₹900 cr plant + ₹100 cr $NWC$ = **−₹1,000 cr** Year 0 *(skip ₹20 cr sunk survey & ₹15 cr interest!)*; $D = 900/5 = ₹180\text{ cr/yr}$ (tax shield ₹45 cr/yr); sales at 20% $EBITDA$ margin minus ₹40 cr cannibalization; Year 5 adds ₹100 cr $NWC$ back + ₹75 cr after-tax salvage (`100×0.75`).
  → **`[-1000, +210, +270, +315, +330, +535]`** (total inflows ₹1,660 cr — **back-loaded**, big payoff at the end!).
- **Project B (Automation Upgrade):** ₹472 cr bill **− ₹72 cr GST ITC** = **−₹400 cr** Year 0; $D = ₹80\text{ cr/yr}$ (tax shield ₹20 cr/yr); zero $NWC$, zero salvage.
  → **`[-400, +170, +155, +140, +125, +95]`** (total inflows ₹685 cr — **front-loaded**, fast early savings!).

---

# 4.2 Why Tomorrow's Rupee Is Worth Less — and Four Ways to Score Projects

You can't just add ₹1,660 cr raw inflows because of the **Time Value of Money** (₹100 today is worth *more* than ₹100 five years from now) for three reasons: **(1) lost chance to invest it today**, **(2) risk/uncertainty**, and **(3) inflation** (prices rising over time).

The conversion rate is the **discount rate ($r$)**—also called the **hurdle rate**, **opportunity cost of capital**, or **$WACC$** (Weighted Average Cost of Capital = average return demanded by a firm's lenders + owners combined).
> [!warning] Hurdle Rate $\neq$ Your Bank Loan Rate!
> Don't use the cheap interest rate of a single bank loan! If a risky biotech project requires **16%** return to justify its risk, borrowing money at **8%** does **not** make it an 8% hurdle—it still has to clear **16%**. *(NovaTech uses $r = \mathbf{12\%}$.)*

Moving money **forward** multiplies by $(1+r)^t$ (**compounding**); pulling future money **back to today** divides by $(1+r)^t$ (**discounting**):
$$
\text{Present Value (PV)} = \frac{CF_t}{(1 + r)^t}
$$
*(At 12%, ₹1 in Year 1 is worth **₹0.89** today; ₹1 in Year 5 is worth only **₹0.57** today!)*

## Four Scoring Methods (Plain-English Comparison)

| Method | Plain-English Idea | Decision Rule | Main Catch / Best Use |
| :--- | :--- | :--- | :--- |
| **NPV** *(Net Present Value)* — **KING!** | Sum all cash flows *translated into today's rupees* minus upfront cost. Shows **exact extra wealth created**! | Standalone: **> 0** accept. Pick one: **highest NPV** wins! | `NPV = 0` doesn't mean zero profit—it means earning **exactly** the required 12%! |
| **IRR** *(Internal Rate of Return)* | The project's implied yearly % return (the discount rate that forces `NPV = 0`). | Standalone: **IRR > hurdle rate** (only for normal `[-, +, +, +]` cash flows). | Breaks with weird `[-, +, -, +]` signs (**multiple IRRs!**) & assumes interim cash earns the project's own high IRR! *(**MIRR** fixes this by reinvesting at $r$.)* |
| **Payback** *(and Discounted Payback)* | How many years to earn your upfront money back (`k + leftover / next year CF`). | Quick safety screen only (e.g., max 5 yrs). | **3 fatal flaws:** ignores all cash *after* payback, raw version ignores time value, and unfairly punishes big long-term projects! |
| **PI** *(Profitability Index)* | Today's-rupee benefits divided by upfront cost (`1 + NPV / |CF0|`). Wealth per ₹1 spent! | Accept if **> 1.0**. | Best helper when **budget is capped**! |

*(Standalone classroom check: ₹10 lakh outlay at 13.5% hurdle with flows ₹2.5L, 3L, 5L, 6.5L, 2.5L → **NPV = ₹3,19,514 > 0**, **IRR ≈ 24.3% > 13.5%** → Accept!)*

## NovaTech Showdown at 12%: Why the Metrics *Disagree*!

| Metric | Project A (New Plant, ₹1,000 cr) | Project B (Upgrade, ₹400 cr) | Winner |
| :--- | :---: | :---: | :---: |
| **NPV (at 12%)** | **₹140.2 cr** | ₹108.3 cr | **Project A** *(+₹32 cr richer!)* |
| **IRR** | 16.8% | **23.6%** | Project B |
| **Payback** | 3.6 yrs *(discounted: 4.5 yrs)* | **2.5 yrs** | Project B |
| **PI** | 1.14 | **1.27** | Project B |

**If money is available (say ₹2,000 cr), pick Project A!** Why did IRR, Payback, and PI disagree with NPV?
1. **Scale Effect ("IRR Illusion"):** IRR ignores size! Earning **16.8% on ₹1,000 cr** makes owners **₹32 cr richer** than earning **23.6% on ₹400 cr**.
2. **Reinvestment Assumption:** IRR pretends Project B's early cash gets reinvested at **23.6%**, while NPV realistically uses **12%**.

## The NPV Profile & Crossover Rate ($r^*$)

Plot each project's NPV across different discount rates $r$:
- At $r = 0\%$ (left start), NPV = raw cash total (A: ₹660 cr, B: ₹285 cr).
- Where the curve hits zero = **IRR** (A: 16.8%, B: 23.6%).
- **Slope:** Because Project A pays off late (**back-loaded**), higher $r$ crushes it *faster* (**steeper curve**) than front-loaded B!
- **Crossover Rate ($r^*$):** Where the two lines cross (**tie!**). Algebraically, just take the **IRR of `(A − B)` cash flows** (`[-600, 40, 115, 175, 205, 440]` — literally asking *"Is paying an extra ₹600 cr to upgrade from B to A worth it?"*). For NovaTech, **$r^* = \mathbf{13.6\%}$**!
  - Below 13.6% (like 12%): **Project A wins.**
  - Above 13.6% (even **14%**!): **Project B wins** (₹86.2 cr vs. ₹77.8 cr)!

## When Money *Is* Capped (Capital Rationing)

- **Hard rationing:** Banks/investors refuse to lend more. **Soft rationing:** The company's own board sets a spending cap.
- Rule: **Maximize TOTAL combined NPV inside the cap!** Don't blindly take the single biggest NPV, and check whole-project bundles since you can't build *half* a factory!
- *NovaTech ₹1,000 cr budget cap example:* Project A alone (₹1,000 cr) gives **₹140 cr NPV**. **Project B** (₹400 cr, NPV ₹108 cr, PI 1.27) **+ Project C** (₹600 cr, NPV ₹50 cr, PI 1.08) = ₹1,000 cr spent, **₹158 cr combined NPV**! **B + C wins by ₹18 cr!**

---

# 4.3 Stress-Testing Your Guesses (Sensitivity, Breakeven, Scenarios)

A single base-case answer (**"Project A makes ₹140 cr!"**) hides huge risk—remember just bumping $r$ by 2% flipped the winner! Week 4 uses three "what-if" safety checks:

## 1. One-at-a-Time Sensitivity & Tornado Chart

Wiggle **one** assumption at a time (keeping everything else normal) to see which guess shakes NPV the most. *(For Project A, a −10% drop in sales drops NPV by ₹98 cr → **sensitivity coefficient** = ₹9.8 cr per 1% sales move!)* Sort swings widest-to-narrowest to draw a **Tornado Chart**:

| Rank | Assumption Wiggled | Bad Case NPV | Good Case NPV | Total Swing |
| :---: | :--- | :---: | :---: | :---: |
| **1 (Biggest!)** | **Cannibalization** (lost old sales) | ₹32 cr | ₹248 cr | **₹216 cr** |
| **2** | **Construction Cost** ($\pm 10\%$) | ₹40 cr | ₹240 cr | **₹200 cr** |
| **3** | **Project Sales** ($\pm 10\%$) | ₹42 cr | ₹239 cr | **₹197 cr** |
| **4 (Smallest)** | **Discount Rate** (14% vs. 10%) | ₹78 cr | ₹208 cr | **₹130 cr** |

*Board takeaway:* Don't waste weeks arguing over 12% vs. 12.5% discount rate—lock down **fixed construction bids**, **real demand**, and **cannibalization risk**!

## 2. Breakeven Point & Margin of Safety ("How Wrong Can We Be?")

*(Word checks: **Financial/NPV breakeven** = where **`NPV = 0`**, recovering cost + full 12% return — stricter than accounting breakeven [profit = 0] or cash breakeven [OCF = 0]! And **margin of safety** here means the **cushion before hitting zero**, NOT profit margin!)*

Project A's cushions before turning negative:
- **Sales** can drop **−14.2%**
- **Construction cost** can overrun **+14.0%** (up to ₹1,140 cr)
- **Discount rate** can rise **+4.8 pp** (hits 16.8% = `IRR_A`!)
- **Cannibalization** can rise **+130%** (up to ₹92 cr/yr)

*(Tight ~14% cushions on sales & cost = watch them like a hawk!)*

## 3. Scenarios (When Bad Things Hit *Together*!)

In real recessions, slow demand AND expensive loans hit **at the same time**! Scenario analysis shifts *multiple* inputs together:

| Scenario | World Outside | Project A NPV | Project B NPV |
| :--- | :--- | :---: | :---: |
| **Pessimistic (Bad)** | Slow sales + tight loans ($r = 14\%$) | **−₹16 cr** *(loses value!)* | **+₹86 cr** *(still safe!)* |
| **Base (Normal)** | Normal growth ($r = 12\%$) | +₹140 cr | +₹108 cr |
| **Optimistic (Great)** | Booming sales + cheap loans ($r = 10\%$) | +₹313 cr | +₹132 cr |
| **Range Span** *(Best − Worst)* | *How wild is the swing?* | **₹329 cr** *(bumpy!)* | **₹46 cr** *(rock steady!)* |

Choosing A vs. B depends on how much downturn pain the company can afford (**risk appetite** & **balance-sheet strength**).

> [!warning] Three Risk-Testing Traps (and Bridge to Week 5)
> 1. Wiggling one variable alone understates real-world **combined** crashes.
> 2. **Never average Pessimistic + Base + Optimistic NPVs!** Scenarios have *no* assigned probabilities.
> 3. **Optimism bias / Agency problem:** Managers pitching pet projects exaggerate sales (e.g., **empire building** — wanting a bigger division/budget rather than higher owner wealth!).
>
> *Coming in Week 5:* Static scenarios don't tell you the *odds* (like *"35% chance Project A loses money!"*)—that's where **Monte Carlo simulation** (running thousands of random trials) comes in!

---

# 4.4 Company Rules, Indian Taxes & Year 3 Check-Ups

## Six Common Mistakes That Wreck Decisions
1. Counting **sunk costs** (past ₹20 cr survey).
2. Double-counting **interest** (subtracting it in cash flows when it's already in $r$).
3. **Mixing inflation-included ("nominal") and inflation-stripped ("real") numbers!** Match nominal cash flows with a nominal rate, OR real with real! *(Discounting 6%-inflated cash flows at a 5% real rate wildly exaggerates NPV!)*
4. Forgetting **working capital** or **cannibalization**.
5. Picking mutually exclusive projects using **IRR** instead of **NPV**.
6. **Optimism bias** from enthusiastic sponsors. *(These bugs easily swing Project A's NPV by ₹120–160 cr!)*

## The Five-Gate Approval Checklist (and "Strategic Project" Myth)

Before releasing cash, proposals pass **5 quality checks**:
1. **Gate 1 — Cash Flows:** Incremental after-tax, $NWC$ in & out, opportunity costs & cannibalization in, sunk costs & interest out.
2. **Gate 2 — Discount Rate:** Risk-fair and inflation-matched.
3. **Gate 3 — Metric Rule:** **NPV is boss** (PI helps under budget cap; Payback only screens).
4. **Gate 4 — Stress Tests:** Tornado + breakeven cushions + scenarios (no single-number guesses!).
5. **Gate 5 — Follow-Up:** **Freeze** the approved forecast, book a **Year 3 post-audit**, assign owners & warning triggers.

> [!warning] The "Strategic Project" Fallacy
> Never approve a **negative-NPV** project just by slapping the label *"it's strategic!"* on it. If it truly opens up valuable future follow-on bets, **model and price those future options directly** *(Week 6: Real Options)*.

## Indian Tax Rules + NovaTech's Year 3 Post-Audit

Three India-specific checks in appraisals/audits:
1. **WDV (Written Down Value) tax depreciation:** Unlike equal straight-line write-offs on shareholder reports, India's Income Tax Act gives **declining-balance % depreciation** on groups of similar assets (**asset blocks**). That means **bigger tax savings earlier** (e.g., **₹120 cr** Year 1 tax shield!)—boosting NPV because earlier cash is worth more!
2. **GST Input Tax Credit (ITC):** Exclude refundable 18% GST from net outlay (e.g., Project B ₹472 − ₹72 = ₹400 cr).
3. **State tax perks:** Capital subsidies, **SGST** (State GST) refunds, and **tax holidays** (temporary tax breaks)—verify cash actually arrived!

**NovaTech Conditional Approval & Year 3 Post-Audit:**
- *Approval conditions:* Lock ₹1,000 cr hard spending cap (no **scope creep** = sneaky extra add-ons!), trigger board review if sales miss by >10% (before hitting the −14.2% cliff!), and freeze forecast for Year 3 check-up.
- *Year 3 Actuals vs. Frozen Plan:* Sales **₹1,850 cr vs. ₹2,000 cr** (**−₹150 cr / −7.5%**); Cash flow **₹285 cr vs. ₹315 cr** (**−₹30 cr / −9.5%**). *Why?* Costs and all Indian tax perks (₹120 cr WDV shield, 18% GST ITC, state incentives) hit target—**100% of the miss was commercial**: ₹80 cr from over-promising market share (16% vs. 18%) and ₹70 cr from an unplanned 8% price cut!
- *Purpose:* **Post-audit = learning ("organizational memory"), NOT punishing people!** Next time (Project C): shave **10 pp** ("haircut") off early market-share guesses and force a competitor price-cut stress test!

---

# 4.5 The Week 4 Excel Lab (& Classic `NPV()` Trap!)

`AFA1_Week4_Lab_Data.xlsx` uses 4 clean tabs: **`ReadMe`** (rules, `Decide!B3` = 12% single input cell), **`Cash Flows`** (locked Project A & B schedules), **`Decide`** (dynamic discount factors `=1/(1+$B$3)^t` using `$B$3` lock, NPV/IRR/Payback, 8%–18% NPV table, flip from A to B when `B3` moves $12\% \to 14\%$!), and **`Memo`** (5-line recommendation for **Meridian Capital** investment committee: pick + NPVs, why NPV beats IRR/Payback, crossover rate 13.6%, 1-line time-value explanation, final vote + what reverses it).

> [!warning] The Famous Excel `NPV()` Trap — Memorize This for Exams!
> Excel's `NPV()` wrongly assumes its **first number arrives in Year 1**, NOT Year 0!
> - **RIGHT:** `=NPV(rate, CF_1:CF_5) + CF_0` *(add Year 0 **outside**!)*
> - **WRONG:** `=NPV(rate, CF_0:CF_5)` *(quietly shrinks Day-0 cost!)*
> - **IRR:** `=IRR(CF_0:CF_5)` *(DO include Year 0!)* — use `=XIRR(values, dates)` for uneven dates!
> - **Crossover rate:** Subtract `A − B` for Years 0–5, then `=IRR(diff_0:diff_5)` (= **13.6%**)!

**5-Step Week 4 Master Blueprint:** `1. Clean after-tax cash flows` → `2. Discount at matched hurdle rate` → `3. Pick by NPV (PI under cap)` → `4. Stress-test` → `5. Gate checks + Year 3 post-audit`. *(Two remaining blind spots lead into **Week 5** [Monte Carlo odds & decision trees] and **Week 6** [pricing management's flexibility to expand/pause/quit = Real Options].)*

---

# Quick Exam Cheat Sheet

## Plain-English Word List

| Term | Simple Meaning |
| :--- | :--- |
| **Capital Budgeting** | Deciding which big multi-year projects (factories, upgrades, M&A) deserve limited money. |
| **With vs. Without (Incremental)** | Only count *new* extra cash caused by the project; ignore already-existing shared bills. |
| **Sunk Cost / Opportunity Cost** | Past unrecoverable money (**exclude!**) / value of next-best use of existing assets (**include!**). |
| **Cannibalization / Synergy** | Stealing sales from your own older product (**subtract**) vs. boosting other sales (**add**). |
| **Depreciation Tax Shield** | Real cash tax saved because paper depreciation lowers taxable profit ($D \times T$). |
| **GST ITC / WDV** | Refundable GST on equipment (cut from cost) / Indian declining-balance tax depreciation (faster early shield!). |
| **Hurdle Rate ($WACC$)** | Minimum yearly return required for a project's *risk* (NOT just one bank loan's interest!). |
| **NPV / IRR / MIRR** | Today's-rupee extra wealth created (**best!**) / implied % return / fixed-reinvestment IRR. |
| **Crossover Rate ($r^*$)** | Discount rate where two projects tie (`IRR` of `A − B`). Below it, back-loaded A wins! |
| **Capital Rationing (Hard/Soft)** | Limited budget (lender limit vs. board limit) → maximize **total combined NPV**. |
| **Tornado Chart / Breakeven** | Ranking which assumption swings NPV most / point where `NPV = 0` (cushion = margin of safety). |
| **Nominal vs. Real** | Includes inflation vs. today's buying power — **never mix them!** |
| **Agency Problem / Empire Building** | Bosses chasing bigger budgets/ego instead of owner wealth (drives optimism bias). |
| **Post-Audit / Scope Creep** | Checking Year 3 actuals vs. frozen plan to learn / sneaky unapproved cost add-ons. |

## How to Answer Typical Subjective Exam Questions

1. **"Which costs go IN and which stay OUT when evaluating a project?"** — **IN:** incremental cash flows, $NWC$ build + recovery, opportunity costs, cannibalization (minus) / synergy (plus), after-tax salvage, depreciation **tax shield**. **OUT:** sunk costs (already spent), existing allocated overheads, and **financing costs** (interest/dividends—already inside $r$, else double-counted!).
2. **"Why is NPV better than IRR and Payback when comparing Project A vs. Project B?"** — Give NovaTech (A: ₹1,000 cr, NPV ₹140.2 cr, IRR 16.8%; B: ₹400 cr, NPV ₹108.3 cr, IRR 23.6%). Explain **scale effect** (16.8% on ₹1,000 cr > 23.6% on ₹400 cr), **reinvestment assumption** (IRR assumes 23.6%, NPV assumes realistic 12%), **multiple IRRs** on non-normal signs, and Payback's 3 flaws (ignores post-payback cash, time value, long-term projects). Mention the **13.6% crossover rate**!
3. **"If capital is capped at ₹1,000 cr, why might you reject the highest-NPV project?"** — Under capital rationing, maximize **combined NPV** using PI + whole-project combinations: B (₹400 cr, NPV 108) + C (₹600 cr, NPV 50) = **₹158 cr** beats A alone (₹140 cr) by ₹18 cr!
4. **"Why isn't a positive base-case NPV enough? Compare sensitivity, breakeven, and scenarios."** — Sensitivity wiggles **one input** (Tornado Chart shows where to dig deeper: cannibalization, CapEx, demand > discount rate). Breakeven finds the exact **zero-NPV cliff** (tight ~14% cushions on A). Scenarios move **several linked inputs together** (A swings ₹329 cr and drops to −₹16 cr in a downturn; B stays +₹86 cr!). Never average scenarios!
5. **"Explain the 5-Gate Checklist, 'Strategic Project' trap, and why post-audits matter."** — Walk through Gates 1–5 (cash → rate → NPV → stress test → freeze + Year 3 audit). Reject hiding negative NPV behind "strategic"—price follow-on options instead! Show NovaTech's Year 3 audit (−7.5% sales miss was 100% share/price optimism, not costs or taxes) → **learning tool** to add haircuts & price stress tests, not a blame game.
