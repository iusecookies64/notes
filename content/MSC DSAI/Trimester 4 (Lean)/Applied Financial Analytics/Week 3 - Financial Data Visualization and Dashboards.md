> [!info] Beginner-Friendly Lean Notes
> **What This Week Answers:** How do you pull trustworthy numbers from official company reports, clean them properly, and turn them into clear, honest one-screen charts (**dashboards**) that help decision-makers spot problems fast?
> **Read Time:** ~10 min | **Full Detailed Notes:** [Open Original Note](<../../Trimester 4/Applied Financial Analytics/Week 3 - Financial Data Visualization and Dashboards.md>)
> *(Note: In Week 3's teaching dataset, NovaTech's FY2025 operating cash flow is ₹670 cr with opening cash ₹380 cr and closing cash ₹400 cr—slightly different from Week 2's ₹630 cr version, though the same story holds! Currency key: **₹** = Indian Rupees; 1 crore = 100 lakh = 10 million.)*

# The Big Picture: From Messy 250-Page PDFs to Honest One-Screen Decisions

Week 3 wraps up **Part I** (understanding a company's past health). Imagine a bank's lending team hands you NovaTech Ltd's 250-page Annual Report and asks: *"Should we lend them money?"* If the numbers stay buried in giant spreadsheets, crucial warning signs get missed—like loan interest growing almost twice as fast as sales, dividends funded by new debt, falling profits on earbuds, and rising reliance on one big buyer.

Week 3 builds a clean **data-to-dashboard pipeline** in three stages:
1. **Lock down the foundation (`3.1`–`3.3`):** Know how the 3 statements connect (and **standalone vs. consolidated** group reports), pull numbers from **official filings** instead of shortcut websites, and clean/log every rule.
2. **Build 4 focused one-screen dashboards (`3.4`–`3.7`):** Earnings → Cash Flow & Quality → Peer Comparison → Future "What-If" Scenarios.
3. **Run it in Python (`3.8`):** Catch duplicate invoices and hidden product-level traps that summary statements completely erase!

```mermaid
flowchart LR
    A["3.1 How the 3<br/>Reports Connect"] --> B["3.2 Official Reports<br/>& Footnotes"]
    B --> C["3.3 Clean Data<br/>& Rule Log"]
    C --> D["3.4–3.7 Four<br/>Clear Dashboards"]
    D --> E["3.8 Python Audit<br/>& Loan Memo"]
```

---

# 3.1 How the Three Reports Fit Together (and Group Accounts)

Quick recap of the three reports under **India's April 1–March 31 financial year** (`FY2026` = 1 Apr 2025 to 31 Mar 2026):
- **Income Statement (P&L — yearly "video"):** Sales earned minus costs matched to those sales (accrual profit).
- **Balance Sheet (one-date "photo"):** Stuff owned (Assets) = money owed (Liabilities) + owners' leftover slice (**Shareholders' Equity / book value**).
- **Cash Flow Statement (yearly "video"):** Real cash moving through **Operations ($CFO$)**, **Investing ($CFI$)**, and **Financing ($CFF$)**.

*(Quick word check: **Book value** = old accounting equity on the Balance Sheet; **Market value** = live stock-market price $\times$ shares; **Intrinsic value** = estimated true value of future cash flows. Week 3 Balance Sheets always use **book value**.)*

## Matching Costs Fairly (Why Unsold Goods Stay on the Balance Sheet)

Under the **going-concern assumption** (assuming the company stays open rather than shutting down tomorrow), the **matching principle** puts direct making costs (**$COGS$** — raw materials, factory labor) on the P&L **only for units actually sold**. Unsold goods sit on the Balance Sheet as **Inventory** (said to be **capitalized** = stored as an asset for now, not expensed yet!).
- *Example:* In Year 1, buy materials for 10 lakh units, sell 5 lakh → only 5 lakh hits Year 1 $COGS$; 5 lakh waits in Inventory! In Year 2, buy 7 lakh more (12 lakh available), sell 10 lakh → 10 lakh hits Year 2 $COGS$; 2 lakh left in Inventory. Expensing purchases right away would make Year 1 look falsely terrible and Year 2 falsely amazing!
- Meanwhile, indirect office costs (**$SG\&A$** — head-office staff, ads, rent) are counted in the year they happen regardless of units sold (e.g., 10 corporate staff $\times$ ₹1 lakh/mo $\times$ 12 mo = **₹1.2 crore** Year 1 $SG\&A$).

*(Personal-life Balance Sheet example: Bank ₹1L + shares ₹10L + fixed deposit ₹5L = ₹16L owned; minus ₹6L education loan = **₹10L net worth**! And each year's unspent salary savings—say ₹5L out of ₹20L—adds to net worth, just like kept company profit adds to **Retained Earnings** inside Equity.)*

> [!warning] Classic Cash Flow Sorting Trap: Interest & Dividends *Received*
> - **Interest *paid*** & **dividends *paid*** (to the company's *own* lenders/owners) belong in **$CFF$** *(note: Week 3 treats interest paid as a $CFF$ flow conceptually, alongside lease repayments)*.
> - **Interest *received*** (from bank fixed deposits) & **dividends *received*** (from shares bought in other firms) belong in **$CFI$** (investing spare cash)—**never** $CFF$!
> - Quick cash check example: start ₹50 cr + $CFO$ ₹100 cr − plant $CFI$ ₹40 cr + loan $CFF$ ₹25 cr = **₹135 cr closing cash**.

## Standalone vs. Consolidated Reports (Big Company Groups)

Large companies often own stakes in smaller companies. So Indian listed firms publish **two** sets of reports:
- **Standalone:** Only the **parent** company alone (ignores subsidiaries—can make a giant group look tiny!).
- **Consolidated (mandatory default!):** Combines the parent + controlled companies as **one economic family**, stripping out **inter-company sales** (internal sales between group members so you don't double-count! E.g., parent sells ₹100 cr parts to its own subsidiary, subsidiary sells final product externally for ₹150 cr → true sales = **₹150 cr**, NOT ₹250 cr).

| Relationship | Typical Ownership | How It Enters Group Report (under **Ind AS / IFRS** rules) |
| :--- | :---: | :--- |
| **Subsidiary** (full control) | **> 50%** (e.g., 51% or 100%) | **Add 100%** of its sales, costs, assets, debts line-by-line! *(Even at 51% ownership—the outside 49% owners' share is tracked separately.)* |
| **Joint Venture / JV** (shared control) | **50%** (contractual co-control) | Class walkthrough adds **parent's share (e.g., 50%)** of sales; real audited Ind AS reports commonly show one single *"share of profit"* line. |
| **Associate** (influence, not control) | **> 20% and < 50%** | **₹0 added to top-line sales!** Only your % slice of its **net profit** appears on one line (*equity method*). |
| **Passive Investment** | **< 20%** (e.g., 5%) | **No combining at all**—just record investment value and any dividends received. |

*Maruti Suzuki walkthrough example:* Parent ₹10,000 cr + 100% subsidiary ₹5,000 cr + 51% subsidiary **full** ₹7,500 cr + 50% JV **half** (₹1,000 cr of ₹2,000 cr) + 30% associate (₹0 sales) + 5% Tata Motors (₹0 sales) = **₹23,500 cr consolidated revenue**. And a 49%-owned associate making ₹1,000 cr profit adds **₹490 cr** to *Share of Profit*—not to sales!

## Linking All Three Reports (Balance Check = 0)

In a properly built model, **Assets − (Liabilities + Equity) = ₹0** every single year thanks to three plugs:
1. **Net Profit ($PAT$)** goes into top of indirect $CFO$, AND leftover profit adds to **Retained Earnings** ($\text{Old RE} + \text{PAT} - \text{Dividends}$).
2. **Buying machines ($CapEx$)** reduces cash in $CFI$ and raises fixed assets on Balance Sheet; later, yearly **$D\&A$** lowers profit on P&L, lowers net asset value on Balance Sheet, and gets added back in $CFO$.
3. **Loans/shares ($CFF$)** update debt/share capital on Balance Sheet, and **Closing Cash** from Cash Flow becomes Balance Sheet Cash.

*(Startup tie-out walkthrough: Year 0 starts with ₹10L owner cash → Balance check ₹0. Year 1 earns ₹2,50,000 sales, 55% $COGS$, ₹75,000 $SG\&A$, 30% tax → **₹26,250 $PAT$**; buys ₹12.5L furniture + computers, takes ₹10L loan → Closing cash **₹7,76,250**; Total Assets = L&E = **₹20,26,250**, check = ₹0! Year 2+ straight-line $D\&A$ = 5% of ₹5L + 10% of ₹7.5L = **₹1,00,000/yr** hitting all 3 statements together.)*

---

# 3.2 Where to Get Reliable Numbers (Official Filings)

Getting trustworthy numbers takes **40%–60%** of an analyst's project time. In India, public-company rules are run by **SEBI** (stock-market regulator) and **MCA** (government company registry) under **Ind AS** (Indian accounting standards, aligned with global **IFRS**), posted on **NSE / BSE** stock exchanges. *(In the US, the equivalents are **SEC Form 10-K** yearly and **10-Q** quarterly under **US GAAP**.)*

| Layer | Examples | Good For | Catch / Risk |
| :--- | :--- | :--- | :--- |
| **1. Annual Report** *(Best!)* | Audited yearly PDF on company's Investor Relations page | Highest trust, full **audited** reports & footnotes | Only once a year; 250+ pages long |
| **2. Stock Exchange Filings** | NSE / BSE announcements | Fast, official quarterly updates | Quarterly numbers are **unaudited** (only lightly reviewed, less detail) |
| **3. Stock Screener Websites** | Online financial aggregators | Fast filtering of 50 stocks down to 5 | **Secondary sources** that quietly rename/merge lines! *(Trap: a site shows ₹1,500 cr "debt" by subtracting ₹500 cr cash [**net debt**] instead of true ₹2,000 cr loans [**gross debt**]!)* |

> [!theorem] Golden Sourcing Rule
> **Filter stocks on screener websites, but check and build conclusions strictly from official Annual Reports / NSE–BSE filings.**
>
> *SEBI India deadlines:* Unaudited **quarterly results** within **45 days** of quarter-end; full-year results within **60 days** of 31 March. Always read prior-year columns from the **newest** PDF to catch **restatements** (revised past numbers).

## Four Parts of an Annual Report (and Why Footnotes Are Gold)

1. **Director's Report:** Board summary, governance, dividend proposal.
2. **MD&A (Management Discussion & Analysis):** Management's story on industry trends, risks, and plans.
3. **Independent Auditor's Report** *(trust checkpoint!)*: Check whether outside chartered accountants gave an **unqualified (clean) opinion** (= *"looks trustworthy, no issues"*) vs. a **qualified opinion** (= *"warning: there's a problem or missing evidence"*). *(Weirdly, "unqualified" is the GOOD one!)*
4. **Financial Statements + Notes to Accounts (footnotes):** Front summary tables leave out huge details! **Footnotes** tell you: (a) accounting policies (how they depreciate/count sales), (b) loan breakdowns (bank loans vs. bonds vs. short-term credit lines), and (c) hidden/off-balance-sheet risks—**Ind AS 116 lease commitments** (long-term rentals acting like debt), **contingent liabilities** (possible future bills like a ₹400 cr tax fight or lawsuit not yet booked), and **related-party transactions** (deals with promoters/family/group firms that could be unfairly priced!).

*(Real-world Maruti Suzuki FY2026 walkthrough: divide reported **₹ million** by **10** to get **₹ crore**! Spot key lines like **OCI** [Other Comprehensive Income — non-core value swings like currency/investment changes bypassing operating profit], **Basic vs. Diluted EPS** [profit per share using current shares vs. including potential extra shares like employee options], and **CWIP** [Capital Work-in-Progress — factories/assets still under construction, not depreciated yet].)*

---

# 3.3 Cleaning Messy Data & Keeping a Rule Log

Even official audited PDFs aren't Excel-ready! Worse, **two analysts using the exact same audited Balance Sheet can get different answers** if they don't state their definitions:
- **Gross Debt-to-Equity** $= \dfrac{\text{Total Debt}}{\text{Equity}}$ → NovaTech: $2,000 / 3,200 = \mathbf{0.63}$ *(stricter: cash may be busy paying salaries, so count all debt!)*.
- **Net Debt-to-Equity** $= \dfrac{\text{Total Debt} - \text{Cash}}{\text{Equity}}$ → NovaTech: $(2,000 - 400) / 3,200 = \mathbf{0.50}$ *(asks: what if we used all cash to pay debt?)*.
Both are mathematically right—leaving out the label makes them look like a contradiction!

**5 Common Messes & the 5-Step Cleanup:**
1. **Broken layout** (merged cells, multi-row headers) → make clean 1-row-per-item tables.
2. **Mixed +/- signs** (some costs negative, some positive) → pick ONE sign rule (e.g., all costs negative).
3. **Mixed units** (mixing ₹ lakh, ₹ million, ₹ crore — e.g., entering 30,000 **lakh** instead of **300 crore** turned NovaTech's Current Ratio into an absurd $21.4\times$ instead of $1.60\times$!) → convert everything to one unit and write it in the header.
4. **Old unrevised past years** → pull both current and prior year from the *latest* report.
5. **Split totals** (e.g., long-term + short-term debt listed separately with no total row) → combine explicitly and **log every formula choice**.

*(Two extra comparing tricks: **LTM / TTM** [Last/Trailing Twelve Months] aligns firms with different year-ends or mid-year updates using `Latest Full Year + New YTD − Prior YTD`; **Common-size** divides P&L by Sales and Balance Sheet by Assets.)*

**3 Model-Governance Rules + Definitions Log:**
1. **Separation:** Keep raw copied data locked on a separate sheet from calculations and final charts (so anyone can trace back to the PDF — an **audit trail**).
2. **Standardization:** Same signs, units, and dates everywhere (**365-day year**, **consolidated** basis, **closing vs. average balances** logged explicitly).
3. **Transparency:** Write a **Definitions Log** (gross vs. net debt, closing vs. average, 365 days, consolidated, and **reported profit** as the baseline—only flagging genuine one-offs separately, since **adjusted / Non-GAAP profit** can be abused if bosses keep excluding routine costs!).
- **Reproducibility Test:** Delete all calculated formulas and rebuild purely from the raw sheet + Definitions Log—you must get the exact same decimals!

---

# 3.4 Designing Clear Dashboards & the Earnings Dashboard

*(Quick word check: **"CFO"** means Chief Financial Officer in job titles, and **Cash Flow from Operations** in financial reports!)*

A **financial dashboard** is a **single screen built to answer ONE clear question** using a clear hierarchy: 3–4 big headline numbers (**KPIs** = Key Performance Indicators) across the top, backed by 2–3 charts below.

**The 5 Dashboard Rules:**
1. **One question per screen** (don't jam earnings, cash flow, and rivals onto one cluttered page).
2. **5 to 7 visuals maximum** (keeps human memory from overloading).
3. **Finding-based titles:** Say the takeaway (*"Revenue growing ~11% a year"*), NOT a boring label (*"Revenue FY23–25"*).
4. **At least 3 years for trends:** 1 year is a photo, 2 years is just a straight line between two dots—you need 3+ to see a real trend!
5. **Pick the right chart for the job:** Over time → line/column charts (or tiny inline **sparklines**); step-by-step breakdowns (profit-to-cash or margin drop) → **waterfall chart** (bars stepping up/down from start to finish); headline stats → number cards; comparing peers → **small multiples** (identical mini-charts side by side).

## NovaTech's Earnings Dashboard (FY2023–FY2025)

- **Top Row (4 KPI Cards):** Sales ₹8,000 cr (+11.1% $YoY$, 10.9% 2-yr $CAGR$) | Operating Margin **16.0%** (flat 3 yrs) | Net Margin **10.1%** (slipped from 10.4% → 10.3% → 10.1%, i.e., **−0.3 pp** [percentage points]) | $ROE$ **25.3%** vs. $ROA$ **12.7%** (gap = **12.6 pp**, doubled by $2.0\times$ Equity Multiplier leverage!).
- **Bottom Row:** 3-year sales column chart + margin staircase waterfall ($35\% \to 20\% \to 16\% \to 10.1\%$) + **indexed** Sales vs. Interest chart (FY23 = 100 → Sales **123**, Interest **143**!).
- **Takeaway:** Core business is steady, but **fast-growing loan interest is quietly squeezing final profit**.

> [!warning] Three Classic Chart Tricks to Never Use
> 1. **Dual-axis distortion (use Base-100 Indexing instead!):** Putting ₹8,000 cr Sales on the left axis and ₹200 cr Interest on the right axis lets you stretch either scale to hide or fake trends. Resetting both to **100 in Year 1** instantly proves interest grew **+43%** vs. sales **+23%**!
> 2. **Cut-off bar axes (The Zero-Baseline Rule):** Bar/column charts **must ALWAYS start at 0**! Starting NovaTech's sales axis at ₹7,000 cr turns a modest +11.1% jump (7,200 → 8,000) into a fake **5$\times$ taller bar** (height 200 vs. 1,000)!
> 3. **Two-year trend illusion:** ₹100 cr → ₹150 cr looks like "+50% rocket growth" even if Year 3 crashes to ₹80 cr!

---

# 3.5 The Cash Flow Dashboard (Checking Earnings Quality)

Earnings Dashboard asks *"Is it performing?"* **Cash Flow Dashboard** asks *"Did that profit actually arrive in cash?"* (Remember: Week 3's dataset uses NovaTech $CFO = ₹670\text{ cr}$, $CapEx = ₹420\text{ cr}$, Net Borrowings $= +₹280\text{ cr}$, Opening Cash $= ₹380\text{ cr}$, Closing Cash $= ₹400\text{ cr}$.)

**Four-Panel Layout & NovaTech Numbers:**
1. **Profit vs. $CFO$ (Cash Conversion of Profit):** $CFO / \text{Net Profit} = 670 / 810 = \mathbf{82.7\%\ (\approx 0.83)}$ — healthy! *(Visual bridge waterfall: ₹810 profit + ₹320 $D\&A$ − ₹250 inventory − ₹230 customer bills + ₹20 supplier bills = ₹670 $CFO$; ₹460 cr absorbed by working capital.)*
2. **Three Cash Flows side by side:** $CFO = +670$, $CFI = -420$, $CFF = +280 - 510 = -230$ → Net change **+₹20 cr** ($380 + 20 = ₹400\text{ cr}$).
3. **Free Cash Flow ($FCF = CFO - CapEx$):** $670 - 420 = \mathbf{₹250\text{ cr}}$ leftover cash. **RED FLAG:** NovaTech paid **₹510 cr** in dividends—more than double $FCF$!—plugging the **₹260 cr hole** with **₹280 cr of new debt**.
4. **Cash Conversion Quality ($CFO / EBITDA$):** $670 / 1,600 = \mathbf{41.9\%}$ (strips out $D\&A$ to show how much cash operating profit survived taxes & working capital).

*(3 traps to remember: (1) high profit $\neq$ lots of cash; (2) cash conversion below 80% isn't automatically evil for fast-growing firms—worry when it **keeps falling in a mature firm**; (3) negative $FCF$ **IS** a warning sign even with positive profit, because dividends/bills must rely on new debt or selling shares!)*

---

# 3.6 Peer Comparison Dashboard (Beating Rivals?)

An 18-number raw peer table forces readers to do exhausting mental subtraction. Replace it with **6 paired mini bar charts ("small multiples")**, keeping **one fixed color & spot** across every chart: NovaTech (**dark blue, left**), VoltEdge (**slate blue, middle**), Industry Median (**light gray, right** — always **median**, never mean, so one crashing rival doesn't wreck the benchmark!).

**Pick the visual by shape:** Few peers + several metrics → **paired bar panels**; few peers + tiny space → **bullet chart** (compact bar + target tick); many peers + 1 metric → **ranked bar chart**. Every panel needs: metric + unit title, **zero baseline**, fixed bar order, and **direct gap printed on the chart**.

## Metric Direction ("Polarity") & Double Cueing

Not every metric is "higher = better"!
- **Positive polarity (higher = better):** Net Margin, $ROE$, Sales Growth, Current Ratio.
- **Negative polarity (lower = better/safer):** Debt-to-Equity, Inventory Days.

Compute $\text{Gap} = \text{Company} - \text{Median}$. **Double Cueing Rule** on negative-polarity charts: (1) write *"Lower is safer/better"* right on the chart, AND (2) recolor the company's bar from blue to **warning rust/coral red** when it's worse than the median!

| Metric | NovaTech | Median | Better Direction | Gap | Visual Flag |
| :--- | :---: | :---: | :--- | :---: | :--- |
| Net Margin / $ROE$ / Growth / Current | 10.1% / 25.3% / 11.1% / 1.60$\times$ | 9.0% / 20.0% / 8.5% / 1.50$\times$ | Higher ($+$) | +1.1 / +5.3 / +2.6 pp / +0.10$\times$ | Blue (Strengths!) |
| **Debt-to-Equity** | **0.63** | 0.50 | **Lower ($-$)** | **+0.13** | **Red/Rust + "Lower is safer"** |
| **Inventory Days** | **63 days** | 55 days | **Lower ($-$)** | **+8 days** | **Red/Rust + "Lower is better"** |

*(4 peer traps: never mix different units like %, $\times$, and days on one shared axis; median is just a reference, not a goal; charts show **where** gaps are, not **why** [you still need DuPont!]; make sure peers are truly comparable. **8-Step Checklist:** polarity → chart type → lock colors/order → double cueing → print gaps → verdict → follow-up root-cause check → disclose peer limits.)*

---

# 3.7 Future Scenarios Dashboard ("What If Next Year Is Worse?")

Saying *"Next year's sales will be exactly ₹8,880 crore"* sounds smart—and is almost guaranteed to be wrong (**false precision**). Replace single guesses with **bounded "what-if" ranges** built on two ideas:
1. Draw a clear vertical line between **History (actual audited past, solid line)** and **Assumptions (future guesses, dashed lines)**.
2. **4 Pillars:** **Driver** (the knob we turn, e.g., sales growth $g$) → **Anchor** (past history justifying the middle guess: ~10.9% $CAGR \implies$ **11% Base**) → **Scenarios** (**Pessimistic/Bear**, **Base**, **Optimistic/Bull** — plain "what-if" stories, *not* exact probabilities!) → **Range** *(the spread itself is the finding!)*.

**NovaTech FY2026 Fan Chart & Loan Stress Test** (FY25 sales ₹8,000 cr, flat 16.0% operating margin, fixed ₹200 cr interest):

| Scenario | Growth Guess ($g$) | Projected Sales | Operating Profit ($EBIT$ @ 16%) | Interest Coverage ($\div 200$) |
| :--- | :---: | :---: | :---: | :---: |
| **Pessimistic (Bear)** | +5% | ₹8,400 cr | ₹1,344 cr | **6.7$\times$** *(still safe!)* |
| **Base** | +11% | ₹8,880 cr | ₹1,421 cr | **7.1$\times$** |
| **Optimistic (Bull)** | +15% | ₹9,200 cr | ₹1,472 cr | **7.4$\times$** |

- **Spreads:** Sales range **₹800 cr**; $EBIT$ range **₹128 cr**. Even if growth gets cut in half to 5%, NovaTech still covers interest **6.7$\times$**!

> [!warning] Three Forecasting Traps (and Operating vs. Financial Leverage)
> 1. Don't treat the Base Case as a promised prediction.
> 2. Don't treat Bear/Base/Bull as probabilities adding up to 100%—reality can land *outside* the range!
> 3. **Constant margin fails in huge crashes/booms** because of **operating leverage** (fixed *running* costs above $EBIT$, like plant rent and permanent staff—if sales crash 30% or jump 40%, profit swings *way* more than sales!). *(Compare with **financial leverage**, where fixed loan interest sits below $EBIT$.)*

**5-Step Week 3 Master Plan:** `1. Compute` (cleaned + Definitions Log) → `2. Trend` (3+ yrs) → `3. Benchmark` (fair peers + polarity flags) → `4. Synthesize` (verdict + scenario stress tests) → `5. Visualize` (clean 1-screen dashboards).

---

# 3.8 Python EL Lab: Finding Hidden Clues in Invoice Data

Acting for **Arka Capital Advisors**, you prepare dashboards and a 150–200 word **Credit Committee Memo** (a short loan-approval report—recommending whether to lend and what safety rules, or **lending covenants**, like debt limits or dividend caps tied to $FCF$, to require).

The Excel file has **4 tabs** *(watch the units!)*:
- `SalesCube` (~8,993 individual sales invoices, **₹ lakh** — exported from an **ERP** billing system, which tracks **SKUs** [individual product models] and **AMCs** [yearly maintenance contracts]).
- `Monthly_PL` (39 months: 3 full fiscal yrs + Q1 FY2026, **₹ lakh**).
- `BalanceSheets` (FY24–FY25, **₹ crore**).
- `CashFlow_FY2025` (**₹ crore**).

*(Unit fix: divide lakh by **100** to get crore! Date fix: Apr–Dec of year $y$ belongs to Indian fiscal year `FY(y+1)`; Jan–Mar belongs to `FY(y)`. And `FY2026` only has **3 months [Q1]**—never plot it next to 12-month years!)*

**What Python Caught That Summary Reports Completely Hid:**
1. **8 Duplicate Invoices (`drop_duplicates()`):** A billing-system glitch double-posted 8 rows, faking **~₹1,962 lakh (~₹19.62 cr)** extra sales! Removing them made monthly sums match `Monthly_PL` **to the exact rupee** (diff = 0).
2. **Revenue Quality Dashboard (2$\times$2):** (a) Recurring **Oct–Nov festive spikes**; (b) product mix; (c) **falling gross margins on wearables (earbuds & smartwatches)** hidden underneath a flat 35% company-wide margin!; (d) **customer concentration risk**—one retail chain (**BrightBuy Retail**) grew from **12% → 18%** of total sales!
3. **Clean Matplotlib Dashboards + Automated Checks (`assert`):** Remove top/right chart borders (`strip()`), consistent KPI cards (`card()`), fixed colors (dark blue = company, green = good/inflows, red = warning/outflows/bear case).
4. **Partial-Year Comparison Trap (Stretch Exercise):** Putting Q1 FY2026 (**₹1,918.08 cr**) next to full-year FY2025 (**₹8,000 cr**) fakes a crazy **−76.0% sales crash**! Comparing **Q1 FY2026 vs. Q1 FY2025 (₹1,728.00 cr)** reveals the truth: **+11.0% growth**, right on trend!

**All 5 Red Flags in the Loan Memo:** (1) Interest outpacing sales (143 vs. 123); (2) debt-funded dividends (₹510 cr vs. ₹250 cr $FCF$); (3) ₹460 cr working-capital build, higher debt (0.63 vs. 0.50), slower stock (63 vs. 55 days); (4) **earbuds/smartwatches margin drop** *(invoice-only clue!)*; (5) **BrightBuy Retail 12% → 18%** *(invoice-only clue!)*.

*(Next up: **Part II — Week 4** flips from looking backward at past reports to looking forward—how a company decides which BIG new projects deserve its money.)*

---

# Quick Exam Cheat Sheet

## Plain-English Word List

| Term | Simple Meaning |
| :--- | :--- |
| **Going concern / Matching** | Assuming the business stays open / counting product cost only when that unit actually sells. |
| **Standalone vs. Consolidated** | Parent alone vs. entire corporate family combined (with internal sales removed — default!). |
| **Subsidiary / JV / Associate** | >50% owned (add 100% sales) / 50% shared control / 20%–50% owned (profit share line only, ₹0 sales). |
| **SEBI / Ind AS / Audit opinion** | India's market regulator / accounting rules / **"unqualified"** = clean pass; **"qualified"** = warning! |
| **Contingent liability / Related party** | Possible future bill (like lawsuit) in footnotes / deals with promoters or family firms. |
| **OCI / Diluted EPS / CWIP** | Non-core value swings / profit per share incl. future options / buildings still under construction. |
| **Gross vs. Net Debt** | Total loans owed vs. loans *minus* cash sitting in the bank. |
| **LTM / TTM** | Last 12 months (`Latest FY + New YTD − Prior YTD`), handy for mid-year or mismatched dates. |
| **KPI / Sparkline / Waterfall / Small multiples** | Key headline number / mini inline trend line / step-up-down bridge chart / identical mini peer charts. |
| **Polarity & Double Cueing** | Whether higher or lower is better; flag worse-than-median risk bars with **red color + text cue**. |
| **Operating vs. Financial Leverage** | Fixed running costs (rent, staff) magnifying $EBIT$ vs. fixed loan interest magnifying Net Profit. |
| **ERP / SKU / AMC / Covenant** | Company billing system / single product model / yearly service contract / loan safety rule. |

## How to Answer Typical Subjective Exam Questions

1. **"Why use Consolidated instead of Standalone statements—and how do ownership % rules work?"** — Standalone hides subsidiaries and lets internal group sales distort reality; Consolidated treats the group as one company (removing inter-company sales). Explain >50% (100% line-by-line), 50% JV, 20%–50% associate (equity-method profit line only, zero sales), <20% passive.
2. **"Why shouldn't analysts rely only on stock-screener websites?"** — They are secondary tools that merge/rename lines (e.g., quietly showing Net Debt instead of Gross Debt). Rule: **screen on platforms, verify in official audited Annual Reports & footnotes** (check audit opinion, Ind AS 116 leases, lawsuits, related-party deals).
3. **"Name 5 rules of a good financial dashboard and 3 chart tricks to avoid."** — One question/screen, 5–7 visuals max, finding-based titles, 3+ year trends, right chart type. Avoid **truncated bar axes** (always start at 0!), **dual axes** (index both to 100 instead!), and **2-year trend illusions**.
4. **"How do you compare peers clearly on a dashboard?"** — Use the **median** (outlier-safe), fixed colors/positions, paired mini-panels (one unit per panel), print exact `Company − Median` gaps, and apply **double cueing** (red bar + text note) on "lower is better" risk metrics like $D/E$ and Inventory Days.
5. **"Why can summary statements miss important business risks?"** — Give the Week 3 Python lab proof: duplicate ERP invoices (₹19.62 cr fake sales), falling margins on specific products (earbuds/smartwatches masked by flat 35% company margin), single-buyer dependence (BrightBuy 12% → 18%), and the **partial-year trap** (comparing 3-month Q1 FY26 to 12-month FY25 fakes a −76% crash when true growth is +11%).
