> [!info] Lean Exam Briefing
> **The Big Picture:** Raw accounting numbers tell you almost nothing on their own—Week 1 turns them into a four-family diagnostic toolkit (**Profitability, Liquidity, Solvency/DuPont, Efficiency**) interpreted through **multi-year trends** and **peer benchmarks**, setting up Week 2's cash-flow reality check.
> **Read Time:** ~7 min | **Full Deep-Dive:** [Open Original Note](<../../Trimester 4/Applied Financial Analytics/Week 1 - Financial Ratio Analysis, Trend Analysis, and Peer Benchmarking.md>)

# The Big Picture: What This Week Is Really About

Imagine someone hands you a company's annual report and says, "Great news—they made Rs. $500$ crore in profit this year!" Should you buy the stock? Lend them money? Honestly, you have no idea. Did they need Rs. $2{,}000$ crore or Rs. $10{,}000$ crore of sales to earn it? Is that profit sitting in actual cash, or trapped in unsold stock? Did debt quietly double behind the scenes? And is Rs. $500$ crore impressive compared to their own past and their direct rivals?

That is the entire job of Week 1. You start by translating raw, scale-dependent accounting statements into dimensionless ratios across **four diagnostic lenses**, testing a running case study—**NovaTech Ltd**, a fictional NSE-listed Indian consumer electronics manufacturer—one question at a time. First you ask whether the business actually makes money (**Profitability**). Immediately a headache appears: profits on paper can't pay Friday's payroll, so you check short-term survival (**Liquidity**). Even if this year looks safe, a downturn can crush debt-heavy firms, so you inspect long-term staying power and unmask *how* returns are built (**Solvency and the DuPont Identity**). That spotlights asset speed—how fast cash cycles through warehouses and customers (**Efficiency and the Cash Conversion Cycle**).

Finally, you zoom out because one year in a vacuum still lies. You track direction over time (**Trend Analysis**) and pit NovaTech against direct competitors (**Peer Benchmarking**), then wire the whole workflow into a live spreadsheet (**EL Lab**). Every piece feeds the next—and by the end, you will also spot Week 1's biggest blind spot: everything relies on *accrual accounting*, which is why Week 2 immediately puts those profits on trial against real cash.

---

# Foundations: Statements, Scales, and the Analyst's Game Plan

Before computing a single ratio, you need to know *where* the numbers live. Corporate reporting splits reality across three linked statements, separating **flow variables** (quantities added up over a period, like a $12$-month fiscal year—in India, 1 April to 31 March) from **stock variables** (snapshots frozen on one date):

- **Income Statement (P&L — Flow):** Tracks revenues, expenses, and profits over the year using **accrual accounting**—revenue counts when goods are delivered and expenses are matched to the period they generate revenue, *not* when cash changes hands. Ship Rs. $10$ lakh of electronics in March on $60$-day credit, and March books the sale even though cash arrives in May.
- **Balance Sheet (Stock):** Shows what the firm owns (**Assets**), what it legally owes (**Liabilities**), and what is left for owners (**Shareholders' Equity**, a residual claim because lenders, suppliers, and tax authorities get paid first).
  $$
  \text{Assets} = \text{Liabilities} + \text{Shareholders' Equity}
  $$
  In plain English, everything the company controls is financed either by someone else's money (liabilities) or the owners' leftover stake (equity).
- **Cash Flow Statement (Flow):** Strips out accrual timing adjustments to track actual cash moving in and out—Week 2's main arena.

> [!warning] Two Vocabulary Traps That Trip Students Up
> - **Book value vs. Market value:** Balance-sheet equity is backward-looking *book value* (contributed capital plus retained profits). *Market value* ($\text{Share Price} \times \text{Shares Outstanding}$) reflects forward-looking investor expectations. Week 1 uses **book values**.
> - **"Capital" wears three hats:** Depending on context, it can mean *equity book capital* (shareholders' equity alone), *total invested capital* (long-term debt + equity), or *working capital* (short-term cash circulating in inventory, receivables, and payables). Always check which layer a formula references.

Every analyst follows the same four-step sequence—and notice how ratios only make sense once wrapped in **time** (trends) and **competition** (peers), *after* cleaning out **one-off extraordinary items** (like a land sale or lawsuit) and **financial restatements** (official revisions to prior statements):

```mermaid
flowchart LR
    A["1. Compute (4 Ratio Families)"] --> B["2. Trend (3-5 Yr History)"]
    B --> C["3. Benchmark (Peers & Median)"]
    C --> D["4. Synthesise (Drivers & Verdict)"]
```

Those four ratio families each tackle a distinct survival question: **Profitability** (margins and returns), **Liquidity** (paying bills due within $12$ months), **Solvency** (surviving multi-year debt loads), and **Efficiency** (turning assets into cash quickly). Let's walk through them in order.

---

# Profitability: Are Sales and Capital Actually Turning into Profit?

Absolute profit misleads because it ignores scale. In the Week 1 warm-up, Company A and Company B both report Rs. $500$ crore of net profit—looks like a tie, until you see Company A needed Rs. $2{,}000$ crore of sales ($25\%$ **net margin**) while Company B burned through Rs. $10{,}000$ crore of sales ($5\%$ net margin). Company A keeps $25$ paise on every rupee of sales; Company B keeps only $5$ paise, leaving zero cushion if input costs spike.

Still, sales margins alone miss **capital intensity**—steel mills and airlines need massive factories to earn a rupee of sales, while software firms don't. Complete profitability analysis therefore uses three lenses:

| Lens | Divided By | What It Asks | Key Blind Spot |
| :--- | :--- | :--- | :--- |
| **Margin Ratios** | Total Revenue | How much profit survives per rupee of sales? | Ignores assets needed to earn those sales |
| **Return on Assets ($ROA$)** | Total Assets | How productive is the entire asset base, ignoring who funded it? | Hides operational drivers unless unpacked |
| **Return on Equity ($ROE$)** | Shareholders' Equity | What return do owners earn on their book stake? | Distorted/amplified by debt leverage |

## The Income Statement Margin Waterfall

To see what each margin isolates, trace Rs. $100$ of sales down the P&L as each cost layer takes a bite:

1. **Subtract $COGS$ (direct materials, factory costs, labour) → Gross Profit:** At Rs. $65$ of $COGS$, Rs. $35$ remains ($35\%$ **Gross Margin**), isolating production efficiency and **pricing power**.
2. **Subtract $\text{Cash OPEX}$ (staff salaries, marketing, admin) → $EBITDA$:** Another Rs. $15$ leaves Rs. $20$ ($20\%$ **$EBITDA$ Margin**). Because it excludes non-cash depreciation and amortisation, $EBITDA$ makes peers with different asset ages easier to compare.
3. **Subtract $D\&A$ (non-cash wear-and-tear) → $EBIT$ (Operating Profit):** Accounting spreads tangible asset costs (**depreciation**, e.g., machinery) and finite-lived intangible costs (**amortisation**, e.g., patents) over useful life—even though cash left the building on purchase day. Subtracting Rs. $4$ leaves Rs. $16$ ($16\%$ **Operating Margin**), pure core performance before financing and taxes.
4. **Subtract Interest & Taxes → Net Profit:** Paying Rs. $6$ to lenders and the government leaves Rs. $10$ ($10\%$ **Net Margin**), the owners' residual earnings.

Note the handy cross-check: $\text{EBITDA} = \text{Gross Profit} - \text{Cash OPEX} = \text{EBIT} + D\&A$.

## The $ROE$ vs. $ROA$ Gap (and NovaTech's Snapshot)

Whenever a company funds part of its assets with liabilities, $\text{Total Assets} > \text{Shareholders' Equity}$, which mechanically pushes $ROE$ above $ROA$. On FY2025 numbers, **NovaTech Ltd** posts a $35.0\%$ gross margin, $20.0\%$ $EBITDA$ margin, $16.0\%$ operating margin, and $10.1\%$ net margin on Rs. $8{,}000$ crore of revenue (Rs. $810$ crore net profit). Its $ROA$ is $12.7\%$, yet its $ROE$ is **exact double** at $25.3\%$—simply because Rs. $6{,}400$ crore of assets are backed by only Rs. $3{,}200$ crore of equity, meaning liabilities fund the other half.

> [!warning] Three Profitability Guardrails
> Never compare margins across *different* industries; watch out for short-term cost cuts (slashing marketing, maintenance, or **R&D**) that juice today's margins by starving tomorrow; and never celebrate high $ROE$ without checking how much debt amplified it.

---

# Liquidity: Can the Firm Survive the Next 12 Months?

Once you confirm a firm is profitable, a nastier headache shows up: **profitability is not cash**. Under accrual accounting, a company can celebrate record annual profits while freezing on payroll because customers haven't paid their $90$-day invoices yet. A firm can limp through years of accounting losses with enough cash reserves, but it dies immediately if it misses short-term bills.

Here, **liquidity** means *balance-sheet liquidity*—paying obligations due within **$12$ months**—not *market (trading) liquidity* (how fast a stock trades without moving its price). Accountants slice the balance sheet at that $12$-month mark. **Current Assets** are ranked from fastest to slowest cash conversion: cash and **marketable securities** first, then **trade receivables** (typically $30$–$90$ days), prepayments/other current assets, and finally **inventory**—slowest because it stands **two steps from cash** (you still have to sell it *and* collect the invoice). **Current Liabilities** are bills due inside $12$ months (trade payables, short-term debt, accrued salaries). The cash circulating through this daily loop is **working capital**.

## The Liquidity Strictness Ladder

Every liquidity multiple divides by **Total Current Liabilities**, progressively kicking less-liquid assets out of the numerator to stress-test survival:

| Metric | Numerator | What It Tests |
| :--- | :--- | :--- |
| **Current Ratio** | All Current Assets | Baseline $12$-month cushion ($1.0\times$ is breakeven) |
| **Quick (Acid-Test) Ratio** | Current Assets minus Inventory | Paying bills without needing to sell any more inventory |
| **Cash Ratio** | Cash & Marketable Securities only | Crisis test if sales and collections freeze tomorrow |
| **Net Working Capital ($NWC$)** | Current Assets minus Current Liabilities | Absolute rupee cushion (not a ratio) |

Watch what happens when we run **NovaTech Ltd** up the ladder. Its headline Current Ratio looks comfy at $1.60\times$ ($NWC =$ Rs. $900$ crore). Strip out inventory ($37.5\%$ of current assets!), and the Quick Ratio drops sharply to **$1.00\times$**. Strip out receivables too, and the Cash Ratio hits **$0.27\times$**—only $27$ paise of immediate cash per rupee owed. A sharp drop between rungs exposes hidden dependency: if consumer demand slows, NovaTech's cushion evaporates fast.

Context matters here too. Fast-cash grocery stores or restaurants safely run Current Ratios *below* $1.0\times$ (around $0.85\times$) because customers pay upfront while suppliers wait $30$–$60$ days; heavy manufacturers typically need $\ge 1.5\times$. Conversely, an *excessively high* Current Ratio can be a red flag—idle cash, rotting inventory, or dead receivables not yet written off.

> [!note] Three-Step Liquidity Check & Window Dressing
> Always (1) compute all three ratios together, (2) verify asset quality (check the **receivables ageing schedule** for overdue buckets and audit inventory for obsolescence), and (3) watch for **window dressing**—paying off short-term debt right before year-end to cosmetically pump up the ratio. Paying off Rs. $50$ crore shrinks current assets/liabilities from $200/100$ ($2.0\times$) to $150/50$ ($3.0\times$) overnight while leaving $NWC$ completely unchanged at Rs. $100$ crore.

---

# Solvency and the DuPont Identity: Surviving Downturns and Unmasking ROE

Liquidity gets you through the next year; **solvency** asks whether your **capital structure** (debt-vs-equity mix) can survive a multi-year storm. Debt is a double-edged sword because interest and principal are *fixed* promises that refuse to shrink when sales drop. In the downturn stress test, Company A and Company B both earn a strong-year $EBIT$ of Rs. $1{,}280$ crore, but Company A pays Rs. $200$ crore in interest while debt-heavy Company B pays Rs. $900$ crore. When a recession chops $EBIT$ by $40\%$ (to Rs. $768$ crore), Company A still covers interest **$3.84\times$** and stays healthy—while Company B crashes below $1.0\times$ (to **$0.85\times$**), heading straight for **default** or **debt restructuring**.

| Dimension | Liquidity | Solvency |
| :--- | :--- | :--- |
| **Horizon** | Short-term ($< 12$ months) | Long-term (multi-year cycles) |
| **Focus** | Working capital (cash, receivables, inventory, payables) | Capital structure & fixed debt service |
| **Statements Used** | Balance sheet current items | Full balance sheet + income statement earnings flow |
| **Failure Prevented** | Cash crunch / operational paralysis | Structural insolvency / debt default |

Solvency pairs **static balance-sheet leverage** (using **Total Debt** = long-term + short-term *interest-bearing* borrowings, excluding trade payables) with **dynamic income-statement coverage**: Debt-to-Equity ($D/E = \text{Total Debt}/\text{Equity}$), Debt-to-Assets ($D/A$), **Financial Leverage / Equity Multiplier** ($\text{Total Assets}/\text{Equity}$), and **Interest Coverage Ratio** ($ICR = \text{EBIT}/\text{Interest}$; $>4\times$ comfortable, $<4\times$ watchful, $<1\times$ distress), plus a **stressed $ICR$** assuming a $40\%$ $EBIT$ drop. On NovaTech, $D/E = 0.63$, $D/A = 31.25\%$, and the Equity Multiplier is $2.0\times$ (remember Rs. $1{,}200$ crore of NovaTech's liabilities are non-debt operating items like payables). Its $ICR$ looks safe at $6.4\times$, but slips to **$3.8\times$** under the $40\%$ stress test—still solvent, now in the watchful zone.

*(Quick vocabulary check: don't confuse **financial leverage**—fixed debt costs amplifying $ROE$—with **operating leverage**, fixed operating costs amplifying $EBIT$. And don't confuse the **Equity Multiplier** with market valuation multiples like $P/E$ or $EV/EBITDA$.)*

## The DuPont Identity: Is That $ROE$ Earned or Borrowed?

Earlier we noticed NovaTech's $ROE$ ($25.3\%$) doubled its $ROA$ ($12.7\%$). The **Three-Factor DuPont Identity** turns that insight into an X-ray:

$$
\text{ROE} = \underbrace{\frac{\text{Net Profit}}{\text{Revenue}}}_{\text{Net Profit Margin}} \times \underbrace{\frac{\text{Revenue}}{\text{Total Assets}}}_{\text{Asset Turnover}} \times \underbrace{\frac{\text{Total Assets}}{\text{Shareholders' Equity}}}_{\text{Financial Leverage}}
$$

In plain English, owner returns equal **how much profit you keep per sale** $\times$ **how fast your assets generate sales** $\times$ **how heavily you borrow to amplify it** (and notice the first two terms equal $ROA$). For NovaTech, $10.1\% \times 1.25\times \times 2.0\times = 25.3\%$.

Why does this matter on an exam? Because two firms can boast great $ROE$s of wildly different quality. In the Week 1 showdown, Company B posts a *higher* headline $ROE$ ($24.0\%$) than Company A ($20.0\%$)—yet DuPont exposes the trick: Company B has weaker margins ($8\%$ vs. $10\%$) and slower turnover ($0.75\times$ vs. $1.0\times$), generating a soggy $6.0\%$ $ROA$ that it juices with **$4.0\times$ leverage**. Company A's $20.0\%$ $ROE$ is operationally superior and far safer.

> [!warning] Three Solvency Myths & Off-Balance-Sheet Debt
> 1. **"Zero debt is optimal."** Wrong—moderate debt lowers overall cost of capital because lenders charge less than equity owners and **interest is tax-deductible** (at a $25\%$ tax rate, Rs. $100$ of interest saves Rs. $25$ in tax, costing Rs. $75$ net).
> 2. **"$ICR > 4\times$ is always safe."** Not in cyclical sectors (autos, steel, airlines), where boom-time $6\times$ can crumble below $1\times$ in recessions. Judge *normalised* earnings.
> 3. **"Equal $ROE$ = equal quality."** Always run DuPont first.
>
> Also check the **notes to accounts** for **off-balance-sheet commitments** like long-term leases and corporate guarantees—even under **IFRS 16** (which capitalises most leases), uncapitalised obligations lurk in footnotes. One retailer in the notes looks calm at $D/E = 0.50$ until capitalised store leases push adjusted $D/E$ to **$0.90$**. Credit rating agencies (CRISIL, ICRA, S&P, Moody's) and treasurers roll all of this into a **Ten-Step Solvency Framework**: cycle stability, baseline leverage, normalised $ICR$, $40\%$ stress test, footnote adjustments, DuPont, peer benchmarking, industry trends, optimal debt, and quarterly monitoring.

---

# Efficiency and the Cash Conversion Cycle: Speed Equals Free Cash

Zoom in on DuPont's middle gear: **Asset Turnover**—how fast operations turn stock into cash. Imagine Retailer Alpha and Retailer Beta both making Rs. $8{,}000$ crore in sales, except Alpha keeps Rs. $900$ crore of inventory on its shelves while Beta manages with Rs. $450$ crore. That Rs. $450$ crore gap is *real cash* permanently trapped in Alpha's warehouse—cash Beta frees up for debt repayment, growth, dividends, or buybacks.

Every efficiency ratio divides an **annual P&L flow** by a **balance-sheet stock** (yielding turns per year, $\times$), and flipping it into a $365$-day year ($\text{Days} = 365 / \text{Turnover}$) converts speed into calendar days. Crucially, the numerator must match the balance sheet's **valuation basis**:

| Pillar | Flow Numerator (Why?) | Balance-Sheet Stock | Time Metric |
| :--- | :--- | :--- | :--- |
| **Inventory** | $COGS$ (inventory sits at *cost*, not selling price) | Inventory | $DIO$ (days in storage) |
| **Receivables** | Revenue (invoices are billed at *selling price*) | Trade Receivables | $DSO$ (days to collect) |
| **Payables** | $COGS$ (cost-basis proxy for purchases) | Trade Payables | $DPO$ (days to pay suppliers) |
| **Total Assets** | Revenue (DuPont's middle factor) | Total Assets | Asset Turnover ($\times$) |

Glue those three working-capital clocks together and you get the **Cash Conversion Cycle ($CCC$)**:

$$
\text{CCC} = \text{DIO} + \text{DSO} - \text{DPO}
$$

In plain English, $CCC$ counts the net days your cash stays **out of pocket**—sitting in stock ($DIO$) plus waiting on customer cheques ($DSO$), minus the free breathing room suppliers grant you ($DPO$). For **NovaTech FY2025**, $63 + 37 - 49 = \mathbf{51\text{ days}}$: components land on Day $0$, suppliers get paid Day $49$, goods sell Day $63$, and customer cash arrives Day $100$. Businesses where customers pay instantly while vendors wait $30$–$60$ days (like cash retail or food-delivery outlets on Swiggy/Zomato) even achieve a **negative $CCC$**, running on supplier credit.

> [!warning] Efficiency Trade-Offs & Two Classic Traps
> Pushing $CCC$ lower isn't free: slashing $DIO$ risks **stock-outs**, squeezing $DSO$ drives credit-dependent buyers away, and aggressively stretching $DPO$ destroys **commercial supplier goodwill** (distinct from accounting *Goodwill*), forfeits early-payment discounts, and screams cash distress. Also watch two traps: (1) **year-end seasonality**—prefer average balances ($\frac{\text{Beg} + \text{End}}{2}$) when available—and (2) **rising $DSO$ alongside rising sales**, which hints at loose credit fueling low-quality revenue and future bad debts.

---

# Multi-Period Trend Analysis: Snapshots Lie, Trajectories Talk

Now zoom out in **time**. NovaTech's $10.1\%$ net margin means completely different things if it marched $6\% \to 8\% \to 10.1\%$ versus tumbling $15\% \to 12.5\% \to 10.1\%$. **Trend (horizontal) analysis** reads across years to measure direction and speed—*after* three cleaning rules: enforce **consistent definitions** (restate prior years if policies change), inspect **$3$–$5$ years** (to filter noise), and strip **one-off items** (asset sales, restructuring charges, litigation).

| Tool | What It Measures | Best Used For |
| :--- | :--- | :--- |
| **$YoY$ Growth** | Raw year-to-year % change | Seeing annual bumps and volatility |
| **$CAGR$** | Smoothed compound annual growth rate | Comparing multi-year pace without annual noise |
| **Common-Size Statements** | Each P&L line as % of same-year revenue (vertical) | Spotting cost-structure shifts independent of scale |
| **Index Numbers** | Anchors base year $= 100$ for every series | Exposing **divergences** (widening wedges between lines) |

Two headline formulas are worth keeping handy:

$$
\text{CAGR} = \left(\frac{X_{\text{end}}}{X_{\text{start}}}\right)^{\frac{1}{n}} - 1, \qquad \text{Index}_t = \frac{X_t}{X_{t_0}} \times 100
$$

In plain English, $CAGR$ finds the steady annual interest rate that turns your starting figure into your ending figure over $n$ compounding gaps (just like a $10\%$ fixed deposit turns Rs. $10{,}000$ into Rs. $12{,}100$ over $2$ years, or Rs. $100 \to 500$ crore over $5$ years gives $37.97\%$). Index numbers reset dissimilar lines—like Revenue and Interest Expense—to a shared $100$ starting line so any race gap jumps off the page.

Look at how clean **common sizing** and **indexing** are in action:
- **Common Sizing (Maruti Suzuki vs. Kia):** Maruti earns triple Kia's revenue (Rs. $1{,}50{,}000$ vs. $50{,}000$ crore), yet putting both on a Rs. $100$ sales basis reveals Kia keeps **$15\%$** net margin versus Maruti's **$10\%$**.
- **NovaTech Divergence (FY2023–FY2025):** Revenue grew smoothly at $10.8\%$ and $11.1\%$ ($CAGR = 10.9\%$), pushing its index from $100 \to 123$. Meanwhile, **Interest Expense** compounded at **$19.5\%$**, shooting its index from $100 \to 143$! Operating margin stayed flat at $16.0\%$, yet net margin slipped $\sim 30$ bps ($10.4\% \to 10.1\%$). That $20$-point index wedge proves core operations are fine—the squeeze is **purely financing drag**.

The Week 1 checklist ties this together: pull $3$–$5$ audited years, scrub one-offs/restatements, pair $YoY$ with $CAGR$, build common-size and index views, diagnose divergences, and document assumptions. Watch four traps: **base effects** (Rs. $1 \to 2$ cr looks like $+100\%$), **inflation illusion** ($11\%$ nominal sales growth under $6\%$ inflation is only $\approx 4.7\%$ real volume growth), **unadjusted one-offs**, and the **extrapolation trap** (assuming past compounders never slow down).

---

# Peer Benchmarking and Strategic Synthesis: Winning Inside Your Arena

Even if a firm beats its own past, maybe a rising industry tide lifted *everyone*. **Peer benchmarking** asks whether you are actually winning inside your sector—remembering that a $10\%$ net margin is awesome in food retail, ordinary in FMCG, and weak in IT services.

Analysts anchor against a **three-point reference frame**: **named close peers**, the **industry median** (always median, *never* the mean, because one distressed outlier posting $-40\%$ drags the average off a cliff), and the **best-in-class operator**. And to prevent cherry-picking weak rivals, you lock your peer set *before* calculating ratios using the **four-stage sequential funnel**: (1) **industry & product overlap** (exclude conglomerates when judging a pure-play firm), (2) **comparable size**, (3) **similar business model** (e.g., SaaS vs. hourly consulting), and (4) **comparable geography & market**.

## NovaTech vs. VoltEdge & the Industry Median (FY2025)

| Metric | NovaTech Ltd | VoltEdge Ltd | Industry Median |
| :--- | :---: | :---: | :---: |
| Net Margin | **$10.1\%$** | $8.0\%$ | $9.0\%$ |
| $ROE$ | **$25.3\%$** | $18.0\%$ | $20.0\%$ |
| Revenue Growth ($YoY$) | **$11.1\%$** | $7.0\%$ | $8.5\%$ |
| Current Ratio | $1.60\times$ | $1.30\times$ | $1.50\times$ |
| Debt-to-Equity ($D/E$) | **$0.63$** | $0.40$ | $0.50$ |
| Inventory Days | **$63\text{ days}$** | $45\text{ days}$ | $55\text{ days}$ |

Plotted on a **radar chart**, NovaTech's strategic trade-off snaps into focus: it wins on margins, $ROE$, and growth, *but* buys that lead with higher leverage (**refinancing risk**) and sluggish inventory—$18$ days slower than VoltEdge (**markdown risk** if demand cools).

The **Indian Auto Sector walkthrough** reinforces why you *must* link P&L, financing, and balance sheet together. Despite Hyundai Motor India's smaller revenue (Rs. $\sim 70{,}000$ cr vs. Maruti's $\sim 1{,}83{,}000$ cr and M&M's $1{,}98{,}000$ cr), common sizing shows M&M crushing peers at the operating line ($14.9\%$ $EBIT$ margin thanks to lower material costs, $\approx 61\%$ vs. Maruti's $72\%$). Then M&M's **$4.8\%$ interest burden** (vs. $0.1\%$ for nearly debt-free Maruti and Hyundai) wipes out most of that lead! And linking to assets flips the podium completely: M&M's heavy asset base drops $ROA$ to **$5.9\%$**, trailing Maruti ($9.7\%$) and Hyundai (leader on both $ROA$ and $ROE$).

> [!note] Benchmarking Blind Spots & the Eight-Step Discipline
> Don't treat the industry median as a *target*—it's just a baseline for investigating both positive and negative gaps. Watch out for **accounting policy differences** (straight-line vs. accelerated depreciation, revenue recognition timing) and **survivorship bias** (dead firms vanish from peer lists, inflating medians). Formally, the **Eight-Step Benchmarking Framework** runs: build peer set → gather matching periods → verify accounting comparability → compute full ratios → flag best-in-class → build comparison matrix/radar chart → form testable hypotheses → deliver a strategic verdict.

---

# The EL Lab and the Bridge to Week 2

The Week 1 Experiential Learning Lab (*"Same industry, two different machines: NovaTech Ltd vs. VoltEdge Ltd"*) puts the entire week into a live, formula-linked Excel workbook—zero hardcoded intermediates—enforcing four conventions: **Total Debt** = interest-bearing borrowings only; **closing FY2025 balances** for turnovers; a **$365$-day year**; and a **$40\%$ $EBIT$ downturn** stress test.

| Sheet Name | Role in the Model | Key Integrity / Diagnostic Rule |
| :--- | :--- | :--- |
| `Your Workings` | Computes **$26$ metrics** per firm ($6$ Profitability, $4$ Liquidity, $5$ Solvency, $8$ Efficiency, $2$ Growth + $1$ **DuPont Check**) | DuPont Check must reconcile identically to $ROE$ |
| `Common Size` | Vertical FY2024–FY2025 P&L (% of revenue) | Revenue fixed at $100\%$; exposes cost differences |
| `Index Numbers` | Horizontal FY2023–FY2025 trends (FY2023 $= 100$) | The *wedge* between lines is the diagnostic insight |
| `Benchmark` | Firm value minus Industry Median across $6$ core metrics | Every gap needs a **one-line, testable hypothesis** |

> [!summary] Why Week 2 Comes Next
> Every profit-based metric in Week 1—margins, $ROA$, $ROE$, and $ICR$—sits on **accrual accounting**, leaving one huge forensic gap: *"Profits are an opinion; cash is a fact."* Week 2 tests whether NovaTech's $10.1\%$ net margin and $25.3\%$ $ROE$ actually turn into physical cash, and audits whether those $63$ inventory days hide working-capital traps or reporting anomalies.

---

# Exam Cheat Sheet: Key Points to Write

## Key Terms & Plain-English Meanings

| Term / Acronym | Plain-English Meaning |
| :--- | :--- |
| **Accrual Basis** | Books revenue when earned and expenses when matched, regardless of cash timing. |
| **Flow vs. Stock** | Flow spans a period (P&L, Cash Flow); stock freezes a single date (Balance Sheet). |
| **EBITDA / EBIT** | Core profit before interest, taxes, and $D\&A$ ($EBITDA$) or after non-cash $D\&A$ ($EBIT$). |
| **NWC** | Current assets minus current liabilities—short-term buffer in rupees. |
| **Quick (Acid-Test) Ratio** | Current assets minus inventory, divided by current liabilities. |
| **Equity Multiplier** | $\text{Total Assets}/\text{Equity}$—how heavily assets are leveraged onto owner equity. |
| **ICR (Stressed)** | $EBIT$ divided by interest expense; stressed cuts $EBIT$ by $40\%$. |
| **DuPont Identity** | Splits $ROE$ into Net Margin $\times$ Asset Turnover $\times$ Financial Leverage. |
| **DIO / DSO / DPO / CCC** | Days in inventory, collecting receivables, paying suppliers; $CCC = DIO + DSO - DPO$. |
| **CAGR** | Smoothed annual compound growth rate across multiple periods. |
| **Common-Size / Index** | Vertical (% of revenue) vs. horizontal (base year $= 100$) normalisation. |
| **Window Dressing** | Temporary year-end debt paydown to artificially inflate liquidity ratios. |
| **IFRS 16 / Off-Balance-Sheet** | Lease-capitalisation rule; footnotes still reveal guarantees & hidden obligations. |
| **Survivorship Bias** | Excluding bankrupt firms from peer sets, artificially raising industry medians. |

## If Asked in the Exam

1. **"Why is high $ROE$ not automatically good news?"** — Run the **Three-Factor DuPont Identity** to separate *operational* $ROE$ (margins + asset turnover = $ROA$) from *leverage-manufactured* $ROE$ (Equity Multiplier). Contrast Company A ($20\%$ $ROE$, $10\%$ $ROA$, $2\times$ leverage) vs. Company B ($24\%$ $ROE$, $6\%$ $ROA$, $4\times$ leverage), and pair with $D/E$, $ICR$, and the $40\%$ stress test.
2. **"How do you diagnose liquidity beyond the Current Ratio?"** — Walk down the **strictness ladder** (Current → Quick → Cash) to expose inventory or receivable dependency (e.g., NovaTech's $1.60\times \to 1.00\times \to 0.27\times$), check sector norms (retail $<1\times$ vs. manufacturing $\ge 1.5\times$), inspect **receivables ageing**, and test for **window dressing**.
3. **"Why use $COGS$ for Inventory/Payables turnover but Revenue for Receivables?"** — **Valuation-basis matching**: inventory sits on the balance sheet at historical *cost* ($COGS$), payables proxy purchases at *cost* ($COGS$), and receivables are invoiced at *selling price* (Revenue). Then tie all three into $CCC = DIO + DSO - DPO$ and explain negative $CCC$.
4. **"Diagnose a firm whose net margin is slipping despite stable operating margins."** — Use **index-number divergence** (base $= 100$) and $CAGR$ comparison (NovaTech: Revenue index $123$, Interest index $143$, flat $16\%$ $EBIT$ margin → $\sim 30$ bps net margin drag is *financing*, not operations). Mention checking inflation illusion, base effects, and one-offs.
5. **"Design a defensible peer benchmark."** — Lock peers *first* using the **four-stage funnel** (product overlap, size, business model, geography); use the **three-point frame** with the **median** (outlier-robust); verify **accounting comparability** (straight-line vs. accelerated depreciation, revenue recognition); plot radar trade-offs; and pair every gap with a **testable hypothesis**.

## Common Traps to Avoid

- **Mixing cost and selling price in turnovers:** Using Revenue instead of $COGS$ for Inventory Turnover exaggerates speed by baking in the markup.
- **Treating "zero debt" or "industry median" as automatic targets:** Moderate debt lowers cost of capital via tax-deductible interest; the median is just a reference baseline, not excellence.
- **Ignoring footnotes and accrual limits:** Face-of-balance-sheet debt misses guarantees and lease commitments (e.g., $D/E$ jumping $0.50 \to 0.90$), and every Week 1 profit ratio still waits for Week 2's cash-flow audit.
- **Using mean instead of median or single-year snapshots:** One distressed peer wrecks a mean, and a single fiscal year hides whether margins are climbing, falling, or distorted by one-offs.
