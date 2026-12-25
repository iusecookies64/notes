> [!info] Beginner-Friendly Lean Notes
> **What This Week Answers:** How do you look at a company's yearly financial report and tell—in simple, fair numbers—whether it is actually healthy, safe, fast, and better than its rivals?
> **Read Time:** ~10 min | **Full Detailed Notes:** [Open Original Note](<../../Trimester 4/Applied Financial Analytics/Week 1 - Financial Ratio Analysis, Trend Analysis, and Peer Benchmarking.md>)
> *(Quick currency key used across these notes: **₹** = Indian Rupees; **1 lakh** = 100,000; **1 crore** = 100 lakh = 10 million.)*

# The Big Picture: What Week 1 Is About

Imagine a friend says, *"Company A made ₹500 crore in profit this year—let's invest!"* Before saying yes, you would naturally ask four common-sense questions:

1. **Was that profit actually impressive for its size?** (Maybe it took ₹10,000 crore of sales to earn ₹500 crore, leaving almost no wiggle room if costs go up.)
2. **Can it pay its everyday bills right now?** (Profit on paper does not pay Friday's salaries if customers haven't paid their invoices yet.)
3. **Is it drowning in loans?** (A company with huge loans looks fine in good years, then collapses in one bad year.)
4. **How fast does money come back into its pocket?** (If goods sit in a warehouse for months, cash gets stuck on shelves.)

That is all Week 1 does. It turns raw, hard-to-compare numbers from a company's **annual report** (the official yearly financial booklet a public company publishes) into simple percentages, multiples, and "days" across those **four checklists**. Then it adds two reality checks: **comparing the company against its own past years** (trends) and **comparing it against similar competitors** (peers).

Everything is demonstrated on one running example: **NovaTech Ltd**, a fictional Indian electronics company whose shares trade on the stock market (**NSE-listed**, meaning listed on India's National Stock Exchange, so it must publish checked yearly reports).

---

# 1.1 The Three Basic Financial Reports (and the Analyst's Game Plan)

Before doing any math, you need to know where a company's numbers live. Every public company publishes three reports for its **fiscal year** (its 12-month accounting year; in India, 1 April to 31 March, so "FY2025" means the year ending 31 March 2025):

- **Income Statement (Profit & Loss, or P&L):** Think of this like a **video** covering a whole year. It adds up sales earned, subtracts costs, and shows profit over those 12 months. Important catch: it uses **accrual accounting** (recording a sale the day you deliver the product, even if the customer pays cash 60 days later, and matching costs to the same period).
- **Balance Sheet:** Think of this like a **photo** frozen on one single date (like 31 March 2025). It lists everything the company owns (**assets**, like cash, machines, buildings, unsold stock, and unpaid customer bills), everything it owes to outsiders (**liabilities**, like bank loans and unpaid supplier bills), and what is left for the owners (**shareholders' equity**, also called **net worth** or **book value**—basically owners' leftover slice after outsiders get paid first). These always stay balanced:
  $$
  \text{What the company owns (Assets)} = \text{What it owes outsiders (Liabilities)} + \text{Owners' leftover slice (Equity)}
  $$
- **Cash Flow Statement:** Another **video** covering the whole year, but it ignores "promises to pay later" and only counts **real cash** moving in and out of the bank account. *(Week 2 focuses entirely on this.)*

In finance, a "video" number measured over a period is called a **flow**, and a "photo" number on one date is called a **stock**.

> [!warning] Two Everyday Words With Double Meanings
> - **Book value vs. Market value:** **Book value** is the old-record number sitting on the Balance Sheet (money owners put in plus profits kept inside the company). **Market value** is what buyers on the stock market actually value the company at today (share price $\times$ total shares). Week 1 uses **book value**.
> - **"Capital" can mean three things:** Sometimes it means just owners' money (**equity**), sometimes long-term loans plus owners' money (**total invested capital**), and sometimes short-term money cycling through day-to-day operations (**working capital**). Always check which one a question means.

## The Four-Step Analyst Plan

A single number from a single year (like "10.1% profit margin") tells you almost nothing by itself—is that getting better or worse? Good or bad for that industry? So analysts follow four steps in order:

```mermaid
flowchart LR
    A["1. Calculate<br/>(4 simple checklists)"] --> B["2. Check History<br/>(3 to 5 years)"]
    B --> C["3. Compare Rivals<br/>(Similar companies)"]
    C --> D["4. Decide the Story<br/>(Why & so what?)"]
```

Before comparing years, always strip out **one-off items** (weird one-time events like selling a piece of land or losing a lawsuit) and check for **restatements** (official corrections a company makes to earlier years' numbers).

---

# 1.2 Profitability: Is the Business Actually Making Good Money?

Raw rupee profit is misleading because it ignores how big the company is. Suppose **Company A** and **Company B** both earn ₹500 crore in profit. Tie? Not really: Company A only needed ₹2,000 crore of sales to earn it (**25% net margin**, meaning it kept 25 paise out of every ₹1 sold), while Company B needed ₹10,000 crore of sales (**5% net margin**, keeping just 5 paise per ₹1). Company A is far safer if costs jump or rivals cut prices.

Still, profit compared to *sales* misses one big thing: **capital intensity** (how much heavy stuff—factories, planes, machines—you need just to make ₹1 of sales; steel and airlines need a lot, software firms need very little). That is why analysts check profitability from three angles:

| Check | What You Divide Profit By | Plain-English Question | Blind Spot |
| :--- | :--- | :--- | :--- |
| **Profit Margins** | Total Sales (Revenue) | Out of every ₹1 of sales, how many paise are left as profit? | Ignores how many factories/assets were needed |
| **Return on Assets ($ROA$)** | Total Assets (everything owned) | How much profit does each ₹1 of stuff generate, ignoring who paid for it? | Doesn't show *why* (good margin or fast sales?) |
| **Return on Equity ($ROE$)** | Owners' Equity (leftover owner stake) | How much profit do owners earn on every ₹1 of their own book money? | Gets boosted artificially when the company borrows lots of money |

## Stepping Down the Profit Ladder (From ₹100 of Sales)

To understand the four famous profit margins, picture ₹100 of sales stepping down four stairs as different bills get paid:

1. **Take out direct making costs ($COGS$ — Cost of Goods Sold, meaning raw materials, factory power/rent, and factory workers) → Gross Profit:** If making the goods cost ₹65, you have **₹35 left** (**35% Gross Margin**). This shows how cheaply you make your product and your **pricing power** (ability to charge decent prices without losing buyers).
2. **Take out everyday office/running cash bills ($\text{Cash OPEX}$ — head-office staff, ads, admin) → $EBITDA$:** Take out ₹15 and **₹20 is left** (**20% $EBITDA$ Margin**). *$EBITDA$ stands for Earnings Before Interest, Taxes, Depreciation, and Amortization—basically day-to-day cash operating profit before loans, taxes, and paper wear-and-tear.* Skipping paper wear-and-tear makes it easier to compare companies whose machines are different ages.
3. **Take out paper wear-and-tear ($D\&A$ — Depreciation and Amortization) → $EBIT$ (Operating Profit):** When a company buys a ₹10 crore machine lasting 5 years, cash leaves on Day 1—but accounting spreads the cost on paper at ₹2 crore/year (**depreciation** for physical things like machines/buildings; **amortization** for non-physical things with a fixed life like software licenses or patents). It is a **non-cash expense** (no new cash leaves that year). Subtracting ₹4 leaves **₹16** (**16% Operating Margin**)—pure core business profit before loan interest and taxes.
4. **Take out loan interest and government taxes → Net Profit:** Paying ₹6 to lenders and tax collectors leaves **₹10** (**10% Net Margin**)—the final leftover profit belonging to shareholders (often called the **bottom line**, while sales is the **top line**).

*(Handy shortcut: $EBITDA = \text{Gross Profit} - \text{Cash OPEX}$, OR $EBIT + D\&A$.)*

## Why $ROE$ Is Bigger Than $ROA$ (NovaTech Example)

In FY2025, **NovaTech Ltd** made ₹8,000 crore in sales and ₹810 crore in final net profit (after paying ₹5,200 crore direct making costs, ₹1,200 crore running bills, ₹320 crore $D\&A$, ₹200 crore loan interest, and ₹270 crore tax). Its margins are:

- **Gross Margin:** $2,800 / 8,000 = 35.0\%$
- **$EBITDA$ Margin:** $1,600 / 8,000 = 20.0\%$
- **Operating ($EBIT$) Margin:** $1,280 / 8,000 = 16.0\%$
- **Net Margin:** $810 / 8,000 = 10.1\%$

Now look at the two return ratios (NovaTech owns ₹6,400 crore of assets, funded by ₹3,200 crore of owners' equity and ₹3,200 crore of liabilities/money owed):

$$
\text{ROA} = \frac{810}{6{,}400} = 12.7\%, \qquad \text{ROE} = \frac{810}{3{,}200} = 25.3\%
$$

Notice that **$ROE$ (25.3%) is exactly double $ROA$ (12.7%)**. That isn't magic—the business didn't suddenly work twice as hard! Because owners only put up **half** the money (and borrowed/owed the other half), the same ₹810 crore profit looks twice as big compared to owners' stake. *(Same exact effect in the simple classroom example: ₹10 crore profit on ₹100 crore of assets funded by ₹50 crore equity, ₹25 crore bank loan, and ₹25 crore other bills gives $ROA = 10\%$ and $ROE = 20\%$.)*

> [!warning] Three Mistakes to Avoid With Profit Numbers
> 1. **Never compare different industries:** A grocery chain and a software company have totally different cost setups.
> 2. **Watch out for fake short-term savings:** Cutting marketing, repairs, or **R&D** (research and development for future products) makes today's profit look great, while hurting tomorrow's business.
> 3. **Never celebrate high $ROE$ blindly:** Always check whether it came from a great business or just from taking on heavy debt.

---

# 1.3 Liquidity: Can It Pay Bills Due in the Next 12 Months?

A company can earn record profits on paper and still go broke *tomorrow*. How? Suppose it sells ₹20 crore of electronics to buyers who get 90 days to pay. The Income Statement cheers "₹20 crore sale!"—but the bank account is still empty when worker salaries are due Friday.

- **Profitability** asks: *Does the business make more than it spends over a year?* (A company can survive a couple of loss years if it has cash saved up.)
- **Liquidity** asks: *Does it have enough cash (or things that turn into cash fast) to pay bills due in the next **12 months**?* (Miss those bills once, and the business freezes.)

*(Careful with the word **liquidity**: here it means **balance-sheet liquidity**, i.e., paying short-term bills. Later in finance, **market/trading liquidity** means how easily you can buy or sell a company's shares without moving the stock price.)*

## Short-Term Stuff on the Balance Sheet

Accountants split the Balance Sheet at the **12-month line**:
- **Current Assets** (expected to become cash within 12 months, listed fastest to slowest):
  1. **Cash** and **marketable securities** (ultra-safe short-term deposits/bills you can cash out in days).
  2. **Trade receivables** (unpaid customer bills—usually collected in 30–90 days).
  3. **Other current assets** (things like prepaid rent/insurance or tax refunds coming soon).
  4. **Inventory** (raw parts, half-made items, finished goods sitting in warehouses—the *slowest* because it is **two steps away from cash**: first you must sell it, and then wait for the customer to pay!).
- **Current Liabilities** (bills due within 12 months): **trade payables** (unpaid supplier bills), short-term bank loans, unpaid salaries, etc.

The short-term money moving around in this daily loop (cash → raw materials → goods → customer bills → back to cash) is called **working capital**. *(Example: raise ₹20 lakh, spend ₹5 lakh on a long-term machine, and the remaining ₹15 lakh runs day-to-day working capital.)*

## Three Increasingly Strict Tests (and One Rupee Buffer)

All three ratios compare short-term assets to **Current Liabilities** (bills due within 12 months). Each step down throws out the harder-to-sell items:

| Test | Formula | Plain-English Meaning |
| :--- | :--- | :--- |
| **Current Ratio** | $\dfrac{\text{All Current Assets}}{\text{Current Liabilities}}$ | Optimistic check: assumes even unsold goods turn into cash in time ($1.0\times$ = barely breaks even). |
| **Quick Ratio** *(Acid-Test)* | $\dfrac{\text{Current Assets} - \text{Inventory}}{\text{Current Liabilities}}$ | Tougher check: can bills be paid *without* selling any more warehouse stock? |
| **Cash Ratio** | $\dfrac{\text{Cash + Marketable Securities}}{\text{Current Liabilities}}$ | Emergency check: if sales and customer payments stop today, how much is in the bank right now? |
| **Net Working Capital ($NWC$)** | $\text{Current Assets} - \text{Current Liabilities}$ | The leftover cushion counted in **rupees** (not a ratio). |

**Watch NovaTech FY2025 drop down the ladder** (Cash ₹400 + Customer bills ₹800 + Other ₹300 + Inventory ₹900 = ₹2,400 cr Current Assets; ₹1,500 cr Current Liabilities):
- Current Ratio: $2,400 / 1,500 = \mathbf{1.60\times}$ (looks comfortable! And $NWC = ₹900\text{ cr}$).
- Quick Ratio: $(2,400 - 900) / 1,500 = \mathbf{1.00\times}$ (drops sharply because inventory is **37.5%** of short-term assets!).
- Cash Ratio: $400 / 1,500 = \mathbf{0.27\times}$ (only 27 paise of real cash per ₹1 owed right now).

The lesson: a big gap between Current and Quick tells you the firm depends heavily on selling its stock; a big gap between Quick and Cash tells you it depends heavily on customers paying on time.

## Context Matters (and Watching for Tricks)

- **Fast-cash businesses** (grocery stores, restaurants) can safely sit *below* $1.0\times$ (like $0.85\times$), because shoppers pay immediately while suppliers wait 30–60 days.
- **Heavy manufacturers** need lots of stock and parts, so they usually want $\ge 1.5\times$.
- **Too high is bad too:** A huge Current Ratio can mean lazy idle cash, rotting unsold goods, or dead customer bills that should have been **written off** (removed as losses).

**The 3-Step Liquidity Check:** (1) Check all three ratios together; (2) check quality of items—especially the **receivables ageing schedule** (a footnote table showing how many customer bills are 0–30, 31–60, or 90+ days overdue) and old/unsellable stock; (3) watch for **window dressing** (a cosmetic year-end trick: paying off a ₹50 crore short-term loan on 30 March shrinks Current Assets/Liabilities from $200/100 = 2.0\times$ to $150/50 = 3.0\times$ overnight, while actual $NWC$ stays stuck at ₹100 crore!).

---

# 1.4 Solvency & the DuPont Identity: Surviving Tough Years and Unmasking $ROE$

Liquidity asks *"Will it survive the next 12 months?"* **Solvency** asks *"Can it survive a multi-year slowdown without drowning in loans?"*

| Difference | Liquidity | Solvency |
| :--- | :--- | :--- |
| **Time window** | Short-term (under 12 months) | Long-term (many years, good & bad times) |
| **Core worry** | Running out of cash for everyday bills | Having too much fixed debt to survive a downturn |
| **Reports checked** | Short-term parts of Balance Sheet | Full Balance Sheet + yearly profit from P&L |
| **Disaster avoided** | Cash crunch / stopped operations | **Default** (failing to pay loans) / bankruptcy |

## Why Debt Is a Double-Edged Sword

Loan interest and **principal** (the original borrowed amount) are fixed promises—they do **not** shrink when sales drop. Suppose **Company A** and **Company B** both earn ₹1,280 crore of operating profit ($EBIT$) in a normal year. Company A pays ₹200 crore/year in interest; debt-heavy Company B pays ₹900 crore/year. Now a recession cuts operating profit by **40%** (down to ₹768 crore) for both:
- Company A covers interest $768 / 200 = \mathbf{3.84\times}$ — bruised, but safe.
- Company B covers interest $768 / 900 = \mathbf{0.85\times}$ — it can't even pay the *interest*, risking **default** (legally breaking the loan promise) or **debt restructuring** (begging lenders to redo the loan terms).

## Key Solvency Ratios

Here **Total Debt** means only **interest-bearing borrowings** (bank loans and **corporate bonds**—loans raised from investors via tradeable written promises to pay back with interest), *not* everyday unpaid supplier bills.

- **Debt-to-Equity ($D/E$) = $\dfrac{\text{Total Debt}}{\text{Owners' Equity}}$:** How many paise/rupees of loans for every ₹1 of owners' money. *(NovaTech: $2,000 / 3,200 = \mathbf{0.63}$.)*
- **Debt-to-Assets ($D/A$) = $\dfrac{\text{Total Debt}}{\text{Total Assets}}$:** What fraction of the company's stuff is funded by loans. *(NovaTech: $2,000 / 6,400 = \mathbf{31.25\%}$.)*
- **Financial Leverage (Equity Multiplier) = $\dfrac{\text{Total Assets}}{\text{Owners' Equity}}$:** How many ₹ of assets sit on top of each ₹1 of owners' money. *(NovaTech: $6,400 / 3,200 = \mathbf{2.0\times}$ — note the gap between ₹3,200 cr total liabilities and ₹2,000 cr debt is ₹1,200 cr of non-loan bills like suppliers.)*
- **Interest Coverage Ratio ($ICR$) = $\dfrac{\text{Operating Profit (EBIT)}}{\text{Interest Expense}}$:** How many times yearly operating profit can pay the interest bill. Rough guide: **$>4\times$ safe, $<4\times$ keep an eye on it, $<1\times$ danger.** *(NovaTech: $1,280 / 200 = \mathbf{6.4\times}$ normally.)*
- **Stress-Tested $ICR$:** Cut $EBIT$ by 40% (multiply by $0.60$) while keeping interest fixed. *(NovaTech: $768 / 200 = \mathbf{3.8\times}$ — still survives, now in the "watch closely" zone.)*

*(Quick word check: **financial leverage** is magnifying profits/losses with fixed loan interest; **operating leverage**, seen in Week 3, is doing the same with fixed running costs like rent. And the **Equity Multiplier** is a Balance Sheet ratio—don't mix it up with stock-market valuation **multiples** like P/E.)*

## The DuPont Identity: Finding Out *How* a Company Made Its $ROE$

Remember NovaTech's $ROE$ ($25.3\%$) was double its $ROA$ ($12.7\%$)? The **Three-Factor DuPont Identity** simply splits $ROE$ into three plain-English levers (the middle words cancel out algebraically!):

$$
\text{ROE} = \underbrace{\frac{\text{Net Profit}}{\text{Sales}}}_{\substack{\text{Profit kept per sale}\\\text{(Net Margin)}}} \times \underbrace{\frac{\text{Sales}}{\text{Total Assets}}}_{\substack{\text{How fast assets make sales}\\\text{(Asset Turnover)}}} \times \underbrace{\frac{\text{Total Assets}}{\text{Owners' Equity}}}_{\substack{\text{Boost from borrowing}\\\text{(Financial Leverage)}}}
$$

Notice the first two levers together equal **$ROA$**, so $ROE = ROA \times \text{Financial Leverage}$.
For NovaTech: $10.125\% \times 1.25\times \times 2.0\times = \mathbf{25.3\%}$.

**Why teachers love asking this:** Suppose **Company A** makes 10% net margin, $1.0\times$ asset turnover, and $2.0\times$ leverage → **$ROE = 20\%$**. Rival **Company B** makes only 8% margin and $0.75\times$ turnover, but cranks leverage up to $4.0\times$ → **$ROE = 24\%$**. Company B's headline $ROE$ looks higher, yet its actual business ($ROA = 6\%$) is *much weaker* than Company A's ($ROA = 10\%$). It just borrowed heavily to dress up $ROE$. Company A has higher-quality, safer profits.

> [!warning] Three Solvency Myths & Hidden Debt
> 1. **"Best debt is zero debt."** Not quite. Moderate borrowing lowers a company's **cost of capital** (overall return demanded by all lenders and owners) because lenders charge less than owners and **loan interest saves tax** (at a 25% tax rate, ₹100 of interest lowers your tax bill by ₹25, so it only costs ₹75 net).
> 2. **"$ICR > 4\times$ means always safe."** In **cyclical industries** (boom-and-bust sectors like steel, cars, airlines), $6\times$ in a boom can sink under $1\times$ in a slump. Check average/normal-year profits.
> 3. **"Same $ROE$ means same quality."** Always split it with DuPont first.
>
> **Check hidden obligations too!** Read the **notes to accounts** (fine-print explanations at the back of the report) for long-term **leases** (multi-year store/building rents) and **corporate guarantees** (promising to pay someone else's loan if they fail). Even though modern rules (**IFRS 16**) put most long-term leases onto the Balance Sheet, extra commitments still hide in footnotes—one retailer looked calm at $D/E = 0.50$, until adding its store leases pushed true $D/E$ to **0.90**!

Credit rating agencies (like CRISIL, ICRA, S&P, Moody's) follow a **10-step solvency check**: stability over cycles → basic debt ratios → normal-year $ICR$ → 40% downturn stress test → hidden footnote obligations → DuPont split → compare peers → industry outlook → ideal debt level → check again every quarter.

---

# 1.5 Efficiency & the Cash Conversion Cycle: Speed Frees Up Cash

Look at DuPont's middle lever: **Asset Turnover** (how well a company's assets generate sales). Suppose **Retailer Alpha** and **Retailer Beta** both sell ₹8,000 crore a year, except Alpha keeps ₹900 crore of goods sitting on shelves while Beta only needs ₹450 crore. That **₹450 crore difference** is real cash permanently stuck inside Alpha's warehouse—cash Beta frees up to pay loans, expand, pay **dividends** (cash payouts to owners), or do **share buybacks** (buying back its own shares).

Every **efficiency (activity) ratio** divides a **yearly P&L flow** by a **Balance Sheet stock** to get *times per year* ($\times$), then divides `365` by that rate to turn it into **calendar days**:

| What We Measure | Formula (Keep Units Matched!) | Days Version |
| :--- | :--- | :--- |
| **Inventory** (warehouse stock) | $\text{COGS} / \text{Inventory}$ *(use COGS because stock is recorded at **cost**, not selling price!)* | **$DIO$** (Days Inventory Outstanding) — days stock sits before selling |
| **Receivables** (unpaid customer bills) | $\text{Revenue} / \text{Trade Receivables}$ *(use Revenue because invoices are at **selling price**)* | **$DSO$** (Days Sales Outstanding) — days to collect cash from buyers |
| **Payables** (unpaid supplier bills) | $\text{COGS} / \text{Trade Payables}$ *(cost-basis stand-in for purchases)* | **$DPO$** (Days Payable Outstanding) — days you take to pay suppliers |
| **Total Assets** | $\text{Revenue} / \text{Total Assets}$ | Asset Turnover ($\times$/year) — DuPont's middle gear |

*(Why does matching cost vs. selling price matter? Buy 1 item for ₹65, sell it for ₹100. True turnover is $65/65 = 1\times$. Using selling price wrongly gives $100/65 = 1.54\times$! Also, never compare Asset Turnover between asset-light IT firms like TCS/Infosys and heavy manufacturers like Maruti.)*

## The Cash Conversion Cycle ($CCC$)

Put those three clocks together to count how many days your own cash is stuck out of pocket:

$$
\text{CCC} = \text{DIO (days in stock)} + \text{DSO (days waiting for buyers)} - \text{DPO (free days suppliers let you wait)}
$$

For **NovaTech FY2025**:
- Inventory: $5,200 / 900 = 5.8\times \implies DIO = \mathbf{63\text{ days}}$
- Receivables: $8,000 / 800 = 10.0\times \implies DSO = \mathbf{37\text{ days}}$
- Payables: $5,200 / 700 = 7.4\times \implies DPO = \mathbf{49\text{ days}}$
- Asset Turnover: $8,000 / 6,400 = \mathbf{1.25\times}$
- **$CCC = 63 + 37 - 49 = \mathbf{51\text{ days}}$.**

Picture the timeline: parts arrive Day 0 → NovaTech pays suppliers Day 49 → goods sell Day 63 → customer pays Day 100. So NovaTech's cash is out of pocket from Day 49 to Day 100 (**51 days**). Businesses where shoppers pay immediately while suppliers wait 30–60 days (grocery chains, food-delivery outlets on Swiggy/Zomato) even have a **negative $CCC$**—meaning they run on free supplier money!

> [!warning] Don't Push Speed Too Far (and Two Traps)
> - **Trade-offs:** Cutting $DIO$ too low causes **stock-outs** (running out of items and losing sales); tightening $DSO$ too harshly scares credit buyers to rivals; stretching $DPO$ too far ruins trust with suppliers (commercial goodwill—*different* from the accounting balance-sheet item "Goodwill"), loses early-payment discounts, and screams "we're short on cash!"
> - **Two traps:** (1) **Seasonality**—a single year-end snapshot can be weird, so use the **average** of start-of-year and end-of-year balances whenever you have both; (2) **rising $DSO$ while sales grow**—a warning sign the firm may be handing out sloppy credit to push fake-looking growth, risking future **bad debts** (unpaid bills that must be written off).

---

# 1.6 Looking Across Years (Trend Analysis)

One year's snapshot lies! A 10.1% net margin could mean a star climbing $6\% \to 8\% \to 10.1\%$, *or* a shrinking business falling $15\% \to 12.5\% \to 10.1\%$. **Trend (horizontal) analysis** reads left-to-right across years to see direction and speed.

**3 rules before you calculate:** (1) Keep definitions consistent (update older years if accounting rules changed); (2) look at **3 to 5 years** minimum (don't confuse a blip with a trend); (3) remove **one-off items** (asset sales, one-time plant closures/**restructuring**, lawsuits).

## Four Simple Trend Tools

| Tool | Plain-English Meaning | Formula / Idea |
| :--- | :--- | :--- |
| **$YoY$ Growth** *(Year-on-Year)* | Raw % jump from last year to this year (keeps ups & downs visible). | $\dfrac{\text{This Year} - \text{Last Year}}{\text{Last Year}}$ |
| **$CAGR$** *(Compound Annual Growth Rate)* | The single steady yearly growth rate that gets you from start to finish over $n$ yearly gaps (smooths out bumps). | $\left(\dfrac{\text{End}}{\text{Start}}\right)^{1/n} - 1$ |
| **Common-Size Statement** *(Vertical)* | Turn every P&L line into "% of that year's sales" (Revenue = 100%). Lets you compare giants vs. small firms fairly! | $\dfrac{\text{Line Item}}{\text{Revenue}} \times 100\%$ |
| **Index Numbers** | Reset **every** line to start at **100** in the starting year, so you instantly spot two lines drifting apart. | $\dfrac{\text{Year } t}{\text{Start Year}} \times 100$ |

**Quick intuition:**
- **$CAGR$:** Put ₹10,000 in a 10% yearly bank deposit for 2 years → Year 1 ₹11,000 → Year 2 ₹12,100 (interest earns interest). Running $CAGR$ gives $(12,100 / 10,000)^{1/2} - 1 = 10\%$. Similarly, sales going ₹100 cr → ₹500 cr in 5 years = **37.97% $CAGR$**.
- **Common Sizing:** Maruti sells ₹1,50,000 cr (₹15,000 cr profit) vs. Kia's ₹50,000 cr (₹7,500 cr profit). On a ₹100 sales scale, Kia keeps **₹15** (15%) while Maruti keeps **₹10** (10%).
- **Index Numbers (NovaTech FY2023–FY2025):** Sales rose $6,500 \to 7,200 \to 8,000$ ($YoY$: +10.8%, +11.1%; 2-yr $CAGR$: **10.9%**), so Sales Index went **$100 \to 123$**. Meanwhile, **Interest Expense** jumped $140 \to 160 \to 200$ ($CAGR$: **19.5%**!), shooting its index **$100 \to 143$**! Operating margin stayed flat at 16.0%, yet Net Margin slipped from 10.4% → 10.1% (a drop of ~30 **basis points / bps**; remember **100 bps = 1 percentage point**, so 30 bps = 0.30 pp). That **20-point gap** between 143 and 123 proves the core business is steady—rising loan interest alone squeezed the bottom line!

> [!warning] Four Trend Traps (and the 6-Step Checklist)
> 1. **Base effect:** Growing from ₹1 cr to ₹2 cr looks like "+100%", simply because the start was tiny.
> 2. **Inflation illusion:** **Nominal** growth counts price rises too. If prices rise 6% (**inflation**) and sales grow 11%, real volume growth is only $\frac{1.11}{1.06} - 1 \approx \mathbf{4.7\%}$.
> 3. **Unremoved one-offs:** A one-time asset sale fakes a growth spurt.
> 4. **Extrapolation trap:** Assuming past winners keep growing at the same fast rate forever.
>
> **6-Step Checklist:** Get 3–5 audited years → clean one-offs/restatements → pair $YoY$ + $CAGR$ → run common-size + index numbers → explain gaps (operations vs. loans) → write down assumptions.

---

# 1.7 Comparing With Rivals (Peer Benchmarking)

Maybe a company only improved because the whole industry boomed (**industry tailwind**)! And remember, a 10% net margin is amazing in food retail, normal in **FMCG** (everyday packaged goods like soap/snacks), and weak in IT services. **Peer benchmarking** checks how you stack up against direct rivals.

Use a **three-point reference**: **(1) named close rivals**, **(2) the industry median** *(always **median**—the middle value—never the average/**mean**, because one struggling rival losing $-40\%$ drags the average down wildly while the median stays steady)*, and **(3) the best-in-class leader**.

**Pick your peer group BEFORE looking at ratios** (so you don't cheat by picking weak rivals), using the **Four-Stage Peer Funnel**:
1. **Same industry & products** (skip messy multi-business conglomerates if comparing a focused single-line firm).
2. **Similar size** (don't compare a $10B giant to a $50M startup).
3. **Similar business model** (e.g., subscription software vs. hourly consulting).
4. **Same country/market** (similar rules, currency, and customer demand).

## NovaTech vs. VoltEdge & Industry Median (FY2025)

| Metric | NovaTech | VoltEdge (Rival) | Industry Median | What Stands Out |
| :--- | :---: | :---: | :---: | :--- |
| Net Margin | **10.1%** | 8.0% | 9.0% | Beats peers |
| $ROE$ | **25.3%** | 18.0% | 20.0% | Beats peers |
| Sales Growth ($YoY$) | **11.1%** | 7.0% | 8.5% | Beats peers |
| Current Ratio | 1.60$\times$ | 1.30$\times$ | 1.50$\times$ | Slightly stronger |
| Debt-to-Equity ($D/E$) | **0.63** | 0.40 | 0.50 | **Riskier (more debt)** |
| Inventory Days | **63 days** | 45 days | 55 days | **Slower (stock sitting 18 days longer than VoltEdge)** |

Drawn on a **radar chart** (a spider-web chart comparing all 6 axes at once), the trade-off jumps right out: **NovaTech earns and grows more, but carries more debt** (**refinancing risk**—harder/costlier to renew loans if rates rise) **and holds slower stock** (risk of **markdowns**—forced discounts to clear old stock if buyers slow down).

**Real-World Indian Car-Maker Example (Maruti vs. M&M vs. Hyundai):**
Maruti sells ~₹1,83,000 cr, M&M sells ₹1,98,000 cr, and Hyundai sells ~₹70,000 cr. Putting all three on a ₹100 sales basis shows M&M buys cheaper materials (~₹61 vs. Maruti's ₹72 per ₹100 sales) and wins strongly on operating profit (**14.9% $EBIT$ margin**). *Then loans change the story:* M&M's interest eats **4.8%** of sales vs. **0.1%** for nearly debt-free Maruti and Hyundai—wiping out almost the whole lead! And adding Balance Sheet size flips the winner again: M&M's $ROA$ is **5.9%**, trailing Maruti (**9.7%**) and Hyundai (highest $ROA$ and $ROE$). *Takeaway: always look at margins, loans, AND assets together.*

> [!note] Traps & the 8-Step Benchmarking Checklist
> - Don't treat the **industry median** as a "goal"—it's just average; investigate *both* positive and negative gaps.
> - Check **accounting differences** (e.g., **straight-line depreciation** = equal yearly write-off vs. **accelerated depreciation** = bigger write-offs early on, making early profits look smaller).
> - Watch for **survivorship bias** (bankrupt companies disappear from peer lists, making the surviving median look unrealistically strong).
>
> **8 Steps:** Pick peers with the 4-stage funnel → matching time periods → check accounting rules match → calculate full ratios → note best-in-class → build comparison table/radar chart → write testable guesses ("why is there a gap?") → give final verdict.

---

# 1.8 The Week 1 Excel Lab (and Bridge to Week 2)

The Excel lab (*"NovaTech Ltd vs. VoltEdge Ltd"*) wires everything into live formulas (no hardcoded middle answers) using four fixed rules: **Total Debt** = interest-bearing loans only; **year-end FY2025 balances** for turnovers; **365-day year**; and a **40% $EBIT$ drop** stress test.

- **`Your Workings`:** Calculates **26 metrics** (6 Profitability, 4 Liquidity, 5 Solvency, 8 Efficiency, 2 Growth + 1 **DuPont Check** that must exactly match $ROE$).
- **`Common Size`:** Vertical FY2024–FY2025 P&L (% of sales).
- **`Index Numbers`:** Horizontal FY2023–FY2025 trends (FY2023 = 100); the *gap between lines* is the finding.
- **`Benchmark`:** Company minus Industry Median across 6 core metrics, each paired with a **one-line testable guess** for why the gap exists.

**Why Week 2 comes next:** Every profit ratio in Week 1 sits on **accrual accounting** (paper sales/profits). As the classic finance saying goes, *"Profits are an opinion; cash is a fact."* Week 2 checks whether NovaTech's profits actually show up in real bank cash.

---

# Quick Exam Cheat Sheet

## Plain-English Word List

| Term | Simple Meaning |
| :--- | :--- |
| **Accrual accounting** | Counting a sale when delivered (not when cash arrives) and matching costs to the same period. |
| **Flow vs. Stock** | Flow = video over a year (P&L, Cash Flow); Stock = photo on one date (Balance Sheet). |
| **Book vs. Market value** | Old accounting record on Balance Sheet vs. today's live stock-market price. |
| **Gross Profit / $EBITDA$ / $EBIT$ / Net Profit** | Profit after making costs → minus office cash bills → minus paper wear-and-tear → minus loan interest & tax. |
| **Depreciation / Amortization** | Spreading a big purchase's cost over its life *on paper* (machines / patents-software); no new cash leaves. |
| **Current vs. Non-Current** | Under 12 months vs. over 12 months. |
| **$NWC$ (Net Working Capital)** | Current assets minus current liabilities (short-term rupee cushion). |
| **Quick (Acid-Test) Ratio** | Current ratio *without* inventory (tests if bills get paid without selling stock). |
| **Financial Leverage / Equity Multiplier** | Using borrowed money to stretch assets onto owners' money ($\text{Assets}/\text{Equity}$). |
| **$ICR$ (Interest Coverage Ratio)** | How many times operating profit pays loan interest (stressed = cut $EBIT$ by 40%). |
| **DuPont Identity** | Splits $ROE$ = Net Margin $\times$ Asset Turnover $\times$ Financial Leverage. |
| **$DIO$ / $DSO$ / $DPO$ / $CCC$** | Days stock sits / days to collect from buyers / days to pay suppliers; $CCC = DIO + DSO - DPO$. |
| **$YoY$ / $CAGR$** | Raw 1-year % jump vs. smoothed steady yearly growth rate over multiple years. |
| **Common-Size / Index** | % of sales (compare sizes fairly) vs. start year = 100 (spot lines drifting apart). |
| **Window dressing** | Temporary year-end trick (like briefly paying a loan) to make ratios look nicer. |
| **Survivorship bias** | Only counting surviving firms makes industry medians look better than reality. |

## How to Answer Typical Subjective Exam Questions

1. **"Why isn't high $ROE$ always good?"** — Explain the **DuPont Identity** (splits $ROE$ into profit kept per sale $\times$ asset speed $\times$ borrowing boost). Show how a weak business can fake high $ROE$ using heavy debt (Company B: 24% $ROE$ on 6% $ROA$ and $4\times$ leverage vs. Company A: 20% $ROE$ on 10% $ROA$ and $2\times$ leverage). Always check $D/E$, $ICR$, and the 40% downturn stress test too.
2. **"Why isn't the Current Ratio enough to judge short-term safety?"** — Walk down the three checks (Current $1.60\times \to$ Quick $1.00\times \to$ Cash $0.27\times$ for NovaTech) to spot reliance on unsold stock or unpaid customer bills. Mention business type (grocery $<1\times$ vs. factory $\ge 1.5\times$), overdue bill lists (ageing schedule), and year-end window dressing.
3. **"Why use $COGS$ for stock/suppliers but Sales for customer bills?"** — Match the price basis! Unsold stock and supplier bills are recorded at *cost* ($COGS$), while customer bills are sent out at *selling price* (Revenue). Then tie them into $CCC = DIO + DSO - DPO$ and explain why negative $CCC$ (like grocery chains) is a superpower.
4. **"Operating margin is steady, so why is net margin shrinking?"** — Show the **index-number trick** (NovaTech base = 100: Sales hit 123, Interest hit 143 while operating margin stayed 16%). That widening gap proves loan costs—not day-to-day operations—caused the ~30 bps squeeze. Mention ruling out inflation illusion, base effects, and one-offs.
5. **"How do you compare a company to rivals fairly?"** — Pick peers *before* running numbers using the **4-stage funnel** (same products, size, business model, country); compare against the **median** (not mean, which outliers wreck); check accounting policies match; plot gaps on a radar chart/matrix; write testable guesses for each gap.
