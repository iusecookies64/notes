> [!info] Beginner-Friendly Lean Notes
> **What This Week Answers:** If a company reports huge profit on paper, how do we check whether real cash actually entered its bank account—and how do we catch warning signs or "dressed-up" profits?
> **Read Time:** ~10 min | **Full Detailed Notes:** [Open Original Note](<../../Trimester 4/Applied Financial Analytics/Week 2 - Cash Flow Analysis and Financial Reporting Anomalies.md>)

# The Big Picture: The Missing Cash Mystery

At the end of Week 1, **NovaTech Ltd** looked great on paper: 10.1% net margin, 25.3% $ROE$, safe $6.4\times$ interest coverage, and a comfortable $1.60\times$ current ratio—only slightly more debt ($D/E = 0.63$) and slower stock (63 days).

Then comes the shock: NovaTech reported a record **₹810 crore Net Profit** for FY2025—**yet its actual bank cash dropped by ₹90 crore** (from ₹490 crore down to ₹400 crore)!

That single puzzle explains all of Week 2: *"Profits are an opinion; cash is a fact."* Step by step, you learn how the **Cash Flow Statement** tracks real money (`2.1`–`2.2`), how to convert paper profit into real operating cash (`2.3`), how to double-check Week 1's ratios using real cash (`2.4`), how much cash is *truly free* for dividends (`2.5`), how to spot mismatches/red flags (`2.6`), how managers sometimes stretch accounting rules to make profits look prettier (`2.7`), and how to build the 5-year audit in Excel (`2.8`).

---

# 2.1 Why Paper Profit and Bank Cash Don't Match

They measure two different things:
- **Accrual Basis (Income Statement):** Counts a sale when you *deliver* the product and matches costs to that same period—whether or not cash moved yet. *Question it answers:* **"Does this business model make sense over time?"**
- **Cash Basis (Cash Flow Statement):** Counts money **only** when physical cash actually enters or leaves the bank. *Question it answers:* **"Can this company actually pay staff, suppliers, and lenders right now?"**

Four everyday timing gaps cause the mismatch:
1. **Accounts Receivable (unpaid customer bills):** Sell ₹10 lakh of goods in January on 30-day credit → January counts ₹10 lakh profit, *zero* cash arrives until February.
2. **Accounts Payable (unpaid supplier bills):** Receive ₹4 lakh of raw materials ($COGS$) or office services ($SG\&A$ — selling, general, and admin costs like commissions, HR, finance) in January → reduces January profit, *zero* cash leaves until you pay the invoice 30–60 days later.
3. **Prepaid Expenses:** Pay ₹12 lakh cash upfront in January for a 12-month insurance policy → ₹12 lakh leaves the bank now, but only ₹1 lakh counts as January's cost (the other ₹11 lakh sits as a short-term asset until used).
4. **Deferred / Unearned Revenue:** Customers pay ₹50 lakh upfront in January for a year-long software plan → cash enters now, but profit is only counted gradually as you deliver the service (until then, it sits as a short-term "we owe them service" liability).

And the **biggest** non-cash gap is **$D\&A$ (Depreciation and Amortization)**: spreading the cost of a big purchase across its useful life on paper (₹10 cr machine over 5 years → ₹10 cr cash left on Day 1, then ₹2 cr/year paper expense—for NovaTech FY2025, ₹320 cr of $D\&A$ lowered profit with zero cash leaving that year!). *(Quick word check: **amortization** in $D\&A$ is a **non-cash** paper spread of things like patents/software; **loan amortization** in banking means actual **cash** repayments of a loan's original amount.)*

## The Three Buckets of Real Cash

Every single line on the Cash Flow Statement comes straight from combining this year's P&L with changes in last year's and this year's Balance Sheets—no new secret data! Cash movements are sorted into **three buckets**:

1. **$CFO$ — Cash Flow from Operating Activities (day-to-day business):** Cash collected from customers minus cash paid to suppliers, staff, office bills, and taxes.
2. **$CFI$ — Cash Flow from Investing Activities (long-term bets & spare cash):** Buying or selling big long-term things like factories/machines (**$CapEx$** = Capital Expenditure), plus parking spare cash in bank deposits or shares.
3. **$CFF$ — Cash Flow from Financing Activities (money from/to backers):** Raising or repaying loans (**debt lenders**), issuing or buying back shares (**common shareholders**), and paying cash **dividends** to common or **preferred shareholders** (special investors who get fixed dividends ahead of regular owners).

*(Quick word checks: **"Capital"** means working capital, $CapEx$, OR total long-term funding depending on context. And **"Cash flow"** means $CFO$, Net Change in Cash, $FCFF$, OR $FCFE$—always specify which one!)*

$$
\text{Net Change in Cash} = CFO + CFI + CFF, \qquad \text{Closing Cash} = \text{Opening Cash} + \text{Net Change in Cash}
$$

**Solving NovaTech's ₹90 cr Mystery (FY2025):**
- **$CFO$:** ₹810 cr profit + ₹320 cr non-cash $D\&A$ − ₹500 cr trapped in working capital (more unsold stock & unpaid customer bills) = **$+₹630\text{ cr}$**.
- **$CFI$:** Buying new machines/assets ($CapEx$) = **$-₹460\text{ cr}$**.
- **$CFF$:** Borrowed net new loans ($+₹250\text{ cr}$) − paid cash dividends ($-₹510\text{ cr}$) = **$-₹260\text{ cr}$**.
- **Total:** $+630 - 460 - 260 = \mathbf{-₹90\text{ cr}}$. Starting cash ₹490 cr − ₹90 cr = **₹400 cr** (matches the Balance Sheet exactly!).

> [!warning] Never Judge a Company by "Net Change in Cash" Alone!
> Suppose **NovaTech** and a **Competitor** *both* lose ₹90 cr of cash this year. Same health? Total opposite!
> - **NovaTech** earned $+₹630\text{ cr}$ from real business ($CFO$), invested $-₹460\text{ cr}$ in growth, and paid ₹510 cr dividends (borrowing ₹250 cr).
> - **Competitor** *lost* $-₹50\text{ cr}$ in core business ($CFO$), barely invested in its future ($CFI \approx 0$), and borrowed heavily just to stay alive!
>
> **3-Step Reading Order:** Check **$CFO$ first** (does the core engine make cash?) → **$CFI$ second** (investing for growth or selling furniture to survive?) → **$CFF$ third** (returning spare cash or borrowing to plug holes?).

---

# 2.2 Sorting Transactions, Hidden Non-Cash Deals & Company Life Stages

Same ₹200 cr leaving the bank means three totally different things depending on *why*: paying raw-material suppliers = **$CFO$**, buying a new assembly line = **$CFI$**, paying back a bank loan = **$CFF$**.

- **Operating ($CFO$):** Day-to-day stuff affecting this year's profit (buying supplies, paying wages, customer collections).
- **Investing ($CFI$):** Long-term machines/buildings (**maintenance $CapEx$** just replaces worn-out gear; **growth $CapEx$** expands capacity) OR parking spare cash in fixed deposits / other companies' shares. *(Note: **dividends received** on outside shares go in $CFI$; **dividends paid** to your own owners go in $CFF$.)*
- **Financing ($CFF$):** Raising/repaying loans, issuing/buying back your own shares, paying dividends.

## Watching One Machine Across All 3 Reports

Buy a ₹10 cr machine in 2026 lasting 5 years with zero scrap value (**salvage value**). Using **straight-line depreciation** (equal write-off every year: $10/5 = ₹2\text{ cr/yr}$):
- Year 1 (2026): $CFI$ shows **$-₹10\text{ cr}$** cash out; P&L shows **$-₹2\text{ cr}$** $D\&A$; Balance Sheet value drops $10 \to ₹8\text{ cr}$; $CFO$ adds back **$+₹2\text{ cr}$** (since no new cash left for $D\&A$).
- Years 2–5: $CFI = 0$, Balance Sheet value steps down $8 \to 6 \to 4 \to 2 \to 0$, and $D\&A$ hits P&L ($-2$) and gets added back in $CFO$ ($+2$).
- **What if you sell it after Year 3 (2028) for ₹5 cr cash?** On paper its leftover **book/carrying value** is $10 - 6 = ₹4\text{ cr}$. Selling for ₹5 cr **market price** creates a **+₹1 cr paper gain** on the P&L. To avoid counting that ₹1 cr twice, $CFI$ puts in the full real cash (**$+₹5\text{ cr}$**) and $CFO$ subtracts the paper gain (**$-₹1\text{ cr}$**). Total real cash effect = $+5\text{ cr}$!

## Rules Flexibility & Invisible Non-Cash Deals

Global rulebooks (**IFRS / Ind AS** used internationally and in India, vs. **US GAAP** in the US) allow a choice on a few items:
- **Interest paid** can sit in $CFO$ (US GAAP) or $CFO/CFF$ (IFRS/Ind AS).
- **Interest/dividends received** can sit in $CFO$ or $CFI$.
- **Course rule used across Week 2 & Excel lab:** Keep **interest paid in $CFO$**, **dividends paid in $CFF$**, and **short-term bank loans strictly in $CFF$** *(never inside working capital!)*. Always check the footnotes before comparing rivals!

**Non-cash deals:** Big moves where **zero cash moves on Day 1**—like renting a factory on a long-term lease, buying equipment by handing over company shares, or **converting a ₹100 cr loan into shares** (cuts debt without paying cash!). Because no cash moved, they **do not appear** in $CFO$, $CFI$, or $CFF$—only in the **Notes to the Accounts** (explanatory footnotes). Skipping footnotes means missing huge changes.

## Reading the $(+, -)$ Pattern Like a Doctor's Chart

| Company Stage | $CFO$ | $CFI$ | $CFF$ | Plain-English Story |
| :--- | :---: | :---: | :---: | :--- |
| **Healthy & Mature** | $+$ | $-$ (moderate) | $-$ | Core business earns enough cash to reinvest in growth *and* pay back lenders/owners. *(NovaTech FY25: $+630, -460, -260$.)* |
| **Young & Growing Fast** | $-$ or tiny | $-$ (big outflow) | $+$ | Building factories fast using outside loans/investor money—fine *if* $CFO$ is trending upward. |
| **In Serious Trouble!** | $-$ | $+$ | $+$ | Core business is bleeding cash; surviving by **selling off assets ($CFI > 0$)** and **emergency borrowing ($CFF > 0$)**. |

---

# 2.3 How Operating Cash Flow ($CFO$) Is Calculated

There are two ways to show $CFO$ (both give the exact same final number):
- **Direct Method:** Literally lists "cash received from customers" minus "cash paid to suppliers/staff/taxes." Rare in public reports.
- **Indirect Method (standard worldwide):** Starts at **Net Profit ($PAT$)** and reverses the two things that separate profit from cash:
  1. **Non-cash items:** Add back paper charges like $D\&A$, **stock-based pay** (paying staff with shares/options instead of cash), **asset write-offs/impairments** (marking broken/obsolete stock down on paper), and **provisions** (setting aside estimated future warranty/bad-debt costs before cash leaves). Subtract paper gains (like selling a machine above book value).
  2. **Working capital changes ($\Delta WC$):** Track cash trapped or freed by short-term operating items (stock, customer bills, supplier bills, etc.).

$$
CFO = \text{Net Profit} + \text{Non-Cash Charges (like } D\&A\text{)} - \Delta\text{Operating Current Assets} + \Delta\text{Operating Current Liabilities}
$$

## Two Easy Working Capital Rules (Zero Memorizing!)

Think of your own wallet:
- **Rule 1 — Short-term operating assets** (Inventory, Customer Bills, Prepaid/Other Current Assets):
  - **Went UP ($\Delta > 0$)** → **SUBTRACT cash.** *(Bought more unsold stock or waited longer for buyers = cash trapped!)*
  - **Went DOWN ($\Delta < 0$)** → **ADD cash.** *(Sold off stock or collected old bills = cash freed!)*
- **Rule 2 — Short-term operating bills** (Supplier Bills/Payables, Accrued Bills, Deferred Revenue):
  - **Went UP ($\Delta > 0$)** → **ADD cash.** *(Held off paying suppliers longer or got paid upfront by customers = cash saved in bank!)*
  - **Went DOWN ($\Delta < 0$)** → **SUBTRACT cash.** *(Paid off bills = cash left bank!)*

> [!warning] Don't Touch Short-Term Bank Loans!
> Even though **short-term borrowings** (overdrafts, working-capital bank loans) sit under Current Liabilities, they are **lender financing**, NOT everyday supplier credit. **Never** put them in $CFO$—always put them in $CFF$.

**NovaTech FY2025 Step-by-Step Bridge:**
Start ₹810 cr profit → $+320$ $D\&A$ (= 1,130) → Inventory up 260 (**$-260$**) → Customer bills up 260 (**$-260$**) → Other current assets up 30 (**$-30$**) → Supplier bills up 40 (**$+40$**) → Other current bills up 10 (**$+10$**) → *(ignore short-term loans $+90$!)* = **$₹630\text{ cr}$**. *(Net working capital soaked up ₹500 cr!)*

*(Also note the "walk backwards up the P&L" shortcut from the review session: start at $PAT = ₹210$, keep taxes deducted because they're paid in cash, add back $D\&A$ $+50$, adjust working capital $-20 - 10 + 30 = 0$. If treating interest as financing [IFRS option], add back interest $+50 \implies CFO = ₹310\text{ cr}$; under the course/EL rule where interest stays in $CFO$, don't add it back $\implies CFO = ₹260\text{ cr}$.)*

---

# 2.4 Cash-Based Reality Check on Week 1's Ratios

Swap Net Profit with **real $CFO$** in Week 1's ratios to measure **earnings quality** (how much of reported profit actually turns into repeatable bank cash):

| Cash Ratio | Formula | NovaTech FY25 | What It Shows (vs. Week 1 Paper Look!) |
| :--- | :--- | :---: | :--- |
| **Cash Conversion Ratio** | $\dfrac{CFO}{\text{Net Profit}}$ | **0.78 (78%)** | Only **78 paise** of every ₹1 profit became real cash; 22 paise got stuck! |
| **$CFO$ Margin** | $\dfrac{CFO}{\text{Revenue}}$ | **7.9%** | Compare with 10.1% Net Margin—**2.2% of sales** got trapped in working capital. |
| **$CFO$ to Current Liabilities** | $\dfrac{CFO}{\text{Current Liabilities}}$ | **0.42 (42%)** | Paper Current Ratio looked comfy ($1.60\times$), yet yearly cash covers **less than half** of short-term bills! |
| **$CFO$ to Total Debt** | $\dfrac{CFO}{\text{Total Debt}}$ | **0.32 (32%)** | Flipping it ($2,000/630 \approx \mathbf{3.17\text{ yrs}}$) shows it'd take >3 years of *all* operating cash just to pay off debt principal. |

**Common-Size Cash Flow (Per ₹100 of Sales):** Divide every cash line by Revenue (₹8,000 cr). Out of every **₹100 sold**, NovaTech earned **+₹7.9** operating cash, spent **−₹5.8** on machines ($CapEx$) → leaving only **+₹2.1 spare!** Yet it handed out **−₹6.4** in dividends (>3$\times$ what was left!), forcing it to borrow **+₹3.1** and still pull **−₹1.1** from its bank balance.

> [!warning] Three Cash Ratio Traps
> 1. Positive profit does **not** guarantee positive $CFO$ (fast working-capital buildup can turn $CFO$ negative).
> 2. A single year's 0.78 ratio means little alone—steady 0.78 might just be the business model, whereas falling $0.90 \to 0.78$ is a warning!
> 3. **Window dressing:** Waiting until 2 April instead of 30 March to pay suppliers temporarily boosts year-end supplier bills and inflates $CFO$ for one photo, then reverses two days later.

---

# 2.5 Free Cash Flow ($FCFF$, $FCFE$) & Can It Afford Its Dividends?

Operating cash ($CFO$) is **not** spare cash to hand out! Think of **three sequential valves**:
1. **Valve 1 — Reinvest first ($CapEx$):** Fix/grow machines and buildings so the business keeps running. What's left after Valve 1 is **$FCFF$**.
2. **Valve 2 — Pay lenders:** Pay interest and loan repayments. What's left after Valve 2 is **$FCFE$**.
3. **Valve 3 — Pay owners:** Dividends or buybacks come *last*.

*(Both $FCFF$ and $FCFE$ are later used in Weeks 7–8 for **Discounted Cash Flow / DCF valuation**—figuring out what a whole company is worth based on its future spare cash.)*

## $FCFF$ — Spare Cash for *Everyone* (Lenders + Owners)

Measured *before* loan flows, so **$FCFF$ does not change based on how much debt a company carries** (great for comparing low-debt and high-debt rivals):

$$
\text{Route 1:}\quad FCFF = CFO + \text{Interest} \times (1 - t) - FCInv
$$
$$
\text{Route 2:}\quad FCFF = \text{Net Profit} + \text{Non-Cash Charges} + \text{Interest} \times (1 - t) - FCInv - WCInv
$$

*(Here $t$ = effective tax rate [Tax / Profit Before Tax], $FCInv$ = fixed asset spending/$CapEx$, and $WCInv$ = cash absorbed by working capital. Why add back **after-tax** interest $\text{Interest}(1 - t)$? Because interest already lowered your tax bill! At 25% tax, ₹200 cr interest saves ₹50 cr tax, so its true net cash drag inside $CFO$ was ₹150 cr—adding back ₹150 cr reverses it cleanly without double-counting the tax saving!)*

## $FCFE$ — Spare Cash Left Just for *Owners*

$$
FCFE = CFO - FCInv + \text{Net Borrowings} \qquad (\text{Net Borrowings} = \text{New Loans} - \text{Loans Repaid})
$$

Unlike $FCFF$, **$FCFE$ changes when you borrow or repay debt**: taking a new loan puts cash in owners' bucket today; paying off a maturing loan reduces it.

## Checking Dividend Safety

Because cutting dividends angers stock-market investors, bosses sometimes borrow cash to keep paying them (**debt-funded dividends**). Check with the **Dividend Cover Ratio**:

$$
\text{Dividend Cover Ratio} = \frac{FCFE}{\text{Dividends Paid}}
$$
- **$\ge 1.0$:** Fully covered by real spare cash.
- **$< 1.0$:** Paying more than it actually generated—draining bank cash or borrowing to cover the gap (unsustainable!).

**NovaTech FY2025 Verdict:**
- After-tax interest: $200 \times (1 - 0.25) = ₹150\text{ cr}$.
- **$FCFF$:** Route 1 = $630 + 150 - 460 = \mathbf{₹320\text{ cr}}$; Route 2 = $810 + 320 + 150 - 460 - 500 = \mathbf{₹320\text{ cr}}$ (exact match!).
- **$FCFE$:** $630 - 460 + 250 = \mathbf{₹420\text{ cr}}$.
- **Dividend Cover:** $420 / 510 = \mathbf{0.82}$! Even *after* borrowing ₹250 cr, spare equity cash only covered **82%** of the ₹510 cr dividend. The missing **₹90 cr** ($510 - 420$) is literally the exact ₹90 cr drop in NovaTech's bank balance!

*(Two handy intuition checks from the review session: (1) Simplified plant example with ₹200 cr ops cash, ₹100 cr plant $CapEx$, ₹50 cr new loan, ₹20 cr interest → $FCFF = 100\text{ cr}$, $FCFE = 100 + 50 - 20 = 130\text{ cr}$. (2) **Healthy $FCFF = +20\text{ cr}$ with negative $FCFE = -30\text{ cr}$** when a ₹50 cr old loan matures → **NOT** a broken business! The business is healthy; it's just paying down debt—called **de-leveraging**. Moderate debt is fine because interest saves tax and lenders demand less return than owners [owners' riskier required return is priced using models like **CAPM**]; debt only threatens **bankruptcy/liquidation** if payments become too big to cover.)*

---

# 2.6 Spotting Red Flags: Divergence Tests

Normally, linked lines move together: if sales grow 10%, unpaid customer bills should grow roughly ~10%; if making costs ($COGS$) grow 10%, warehouse stock should grow ~10%. A **financial statement anomaly** is when two linked lines suddenly drift apart!

> [!note] Golden Rule: An Anomaly Is a Question, Not Proof of Crime!
> One weird line alone could be totally innocent (e.g., stocking up before a big product launch). **Convergence**—several tests flashing red *at the same time*—is what screams "ask tough questions right now."

**NovaTech's 4 Divergence Tests (FY2023–FY2025):**
1. **Customer Bills ($DSO$) vs. Sales:** Sales grew **+11.1%**, yet unpaid customer bills jumped **+48.1%** ($540 \to 800\text{ cr}$)! Wait time ($DSO$) stretched $27 \to \mathbf{37\text{ days}}$ (+10 days). **FLAG!** *(Slower collections, easier credit, or counting sales too early?)*
2. **Inventory vs. $COGS$:** Making costs ($COGS$) grew **+11.1%**, yet unsold stock jumped **+40.6%** ($640 \to 900\text{ cr}$)! Holding time stretched $50 \to \mathbf{63\text{ days}}$ (+13 days). **FLAG!** *(Slowing demand or old stock piling up?)*
3. **Cash Conversion Ratio:** $CFO / \text{Net Profit} = 630/810 = \mathbf{0.78} < 1.0$ (₹180 cr of "accruals" = profit not backed by cash). **FLAG!**
4. **Multi-Year Trend:** Across 3 years, $DSO$ crept **$25 \to 27 \to 37$** days and Inventory crept **$48 \to 50 \to 63$** days. Not a one-year fluke—it's accelerating. **FLAG!**

All 4 flash together → NovaTech is booking sales and piling up stock way faster than cash is arriving.

---

# 2.7 Earnings Management: When Profits Get "Dressed Up"

Real business bounces around naturally. When a company beats its **earnings guidance** (bosses' public profit forecast) by *exactly 1 paisa* every single quarter, someone is probably nudging the numbers.

**Why bosses are tempted to nudge profit:** (1) Missing forecasts scares stock investors and shrinks **valuation multiples** (e.g., stock price dropping from $25\times$ profit to $18\times$, wiping out **market cap** = share price $\times$ shares); (2) bonuses tied to paper profit, not cash; (3) **debt covenants** (safety limits in loan contracts, like $\text{Debt}/EBITDA < 3.5\times$—breaking one is a **technical default**, letting banks raise rates or demand cash back); (4) looking pretty right before raising new loans or selling new shares.

**The 3-Zone Spectrum:**
1. **Normal permitted choices** (disclosed openly in footnotes).
2. **Aggressive accounting** *(analysts' main watch zone!)* — legally stretching guesses to always look flattering.
3. **Outright fraud** — illegal fake sales or hiding debt.

**The Two-Track Mental Model:** Imagine two railway tracks—the **top track** is bendable *Reported Net Profit*; the **bottom track** is hard-to-fake *Real Cash ($CFO$)*. Over time, aggressive accounting forces those two tracks farther and farther apart.

## Three Classic Tricks (and How Cash Catches Them)

| Trick | Plain-English Mechanism | Red Flag It Leaves Behind |
| :--- | :--- | :--- |
| **1. Counting Sales Too Early** *(incl. **channel stuffing**)* | Shoving extra goods onto distributors on loose 120-day credit or easy returns just to count sales before year-end. | **Customer bills grow way faster than sales** ($DSO$ shoots up; cash conversion falls). |
| **2. Hiding Everyday Costs as Assets** *(**capitalizing** expenses)* | Pretending a ₹100 cr repair bill is a 5-year "asset" instead of an expense today (inflates profit by ₹80 cr and hides cash outflow in $CFI$ instead of $CFO$!). | **$CapEx$ shoots above $1.5 \times D\&A$** with no real new factory being built. |
| **3. Cookie-Jar Reserves** *(over-estimating provisions)* | Stuffing extra fake warranty/bad-debt costs into a booming year (₹60 cr vs. real ₹25 cr), then pulling that "saved cookie" back out to boost profit in a bad year. | Provision reserves in the footnotes bounce **opposite** to real business performance. |

*(Word check: **"capitalizing"** here means recording an expense as a long-term asset on the Balance Sheet—don't confuse with **market capitalization** [total stock value] or **capital structure** [debt/equity mix].)*

## The 5-Point Checklist (Tested on NovaTech FY2025)

1. **Cash Conversion Trend ($\ge 0.85$ benchmark):** NovaTech = $0.78$ → **WATCH**.
2. **Receivables vs. Sales & $DSO$:** $+48.1\%$ vs. $+11.1\%$, $DSO$ +10 days → **FLAG**.
3. **$CapEx / D\&A$ ($>1.5\times$ test):** $460 / 320 = 1.44\times$, matching a real disclosed factory expansion → **PASS**.
4. **Provision Movements in Footnotes:** Need to open the Notes to Accounts → **NOTES REVIEW**.
5. **Repeated "One-Off" Charges:** None spotted → **PASS**.

**Verdict:** No sign of outright fraud, just **receivable-led growth** needing a close look at customer credit terms, when sales are counted, and footnotes. *(Remember 3 traps: one dip isn't proof of cheating; never skip the footnotes; even healthy, successful companies face pressure to steer profits!)*

## Upgrading Week 1's Method (Now 5 Steps!)

`1. Compute` → `2. Trend` → `3. Benchmark` → `4. Paper Verdict` → **`5. Verify in Real Cash!`** (Step 5 cooled down Week 1's glowing verdict on NovaTech by catching cash conversion slipping to 0.78 and an unsustainable dividend.)

---

# 2.8 The Week 2 Excel Lab (5-Year Audit of NovaTech)

`AFA1_Week2_Lab_Data.xlsx` stacks four linked tables across FY2021–FY2025 (`Income Statement`, `Balance Sheet`, indirect `Cash Flow Statement` with a **Check Row** forcing Computed Cash = Balance Sheet Cash, and `Cash Ratios & FCF`). Same course rules apply (closing balances, 365 days, 25% tax, interest in $CFO$, dividends & short-term loans in $CFF$), deriving three lines directly from Balance Sheet changes:
- **$CapEx_t = (\text{Net Fixed Assets}_t - \text{Net Fixed Assets}_{t-1}) + D\&A_t$** *(assuming no asset sales)*.
- **Dividends Paid$_t = \text{Equity}_{t-1} + \text{Net Profit}_t - \text{Equity}_t$** *(from **retained earnings** = cumulative kept profits, assuming no new share issues/buybacks)*.
- **Net Borrowings$_t =$ change in Long-Term + change in Short-Term Borrowings.**

**FY2022 Baseline vs. FY2025 (showing the 4-year slide!):**
In FY2022, NovaTech had Net Profit ₹600 cr, $D\&A$ ₹232 cr, **$CFO = ₹792\text{ cr}$**, $CapEx$ ₹562 cr, Net Borrowings $+150$ cr, Dividends $-360$ cr → Cash grew $+₹20\text{ cr}$ ($400 \to 420$). Compare:
- Cash Conversion: **1.32** (FY22) → **0.78** (FY25)
- $CFO$ Margin: **13.7%** → **7.9%**
- $CFO$/Current Liabilities: **66.6%** → **42.0%**
- $CFO$/Total Debt: **54.6%** → **31.5%**

*(Next up: Week 3 puts Weeks 1–2 into clean visual dashboards built from real official company filings.)*

---

# Quick Exam Cheat Sheet

## Plain-English Word List

| Term | Simple Meaning |
| :--- | :--- |
| **$CFO$ / $CFI$ / $CFF$** | Real cash from daily business / buying-selling long-term assets & deposits / loans, shares & dividends. |
| **Prepaid / Deferred Revenue** | Cash paid early for future costs (asset) / cash collected early before delivering service (liability). |
| **Maintenance vs. Growth $CapEx$** | Fixing/replacing old gear vs. expanding to grow bigger. |
| **Carrying (Book) Value** | Original cost minus all past paper depreciation. |
| **Non-cash transaction** | Big deal (like debt turned into shares or leasing a building) with zero Day-1 cash—hidden in footnotes! |
| **Earnings quality** | How reliably reported paper profit turns into repeatable bank cash. |
| **Working capital ($\Delta WC$)** | Cash soaked up (asset up / bill down) or freed (asset down / bill up) by daily operations. |
| **$FCFF$ / $FCFE$** | Spare cash after $CapEx$ for *everyone* (debt-independent) / leftover for *owners* after loan flows. |
| **Interest tax shield** | Tax saved because loan interest lowers taxable profit ($\text{Interest} \times t$). |
| **De-leveraging** | Deliberately paying down debt principal (can make $FCFE$ negative even when $FCFF$ is healthy!). |
| **Anomaly / Convergence** | Linked lines moving out of sync / multiple red flags flashing at once. |
| **Channel stuffing / Cookie-jar** | Dumping extra stock on loose credit to fake sales / hiding extra reserves in good years to use in bad years. |
| **Debt covenant / Technical default** | Loan contract safety limit / breaking that limit (even if payments are on time). |

## How to Answer Typical Subjective Exam Questions

1. **"How can a profitable company lose cash—and is a negative net cash change always bad?"** — Explain accrual vs. cash timing (unpaid customer bills, growing stock, $D\&A$) and the three buckets ($CFO, CFI, CFF$). Show NovaTech (profit ₹810 cr, cash **−₹90 cr** because of ₹500 cr WC build, ₹460 cr $CapEx$, ₹510 cr dividends) vs. a weak rival also at −₹90 cr ($CFO = -50$, barely investing, borrowing to survive). Always check $CFO \to CFI \to CFF$ in order!
2. **"Explain the lifecycle sign patterns $(CFO, CFI, CFF)$."** — Mature healthy: $(+, -, -)$; young fast-growing: $(-\text{/low}, -, +)$; serious distress: $(-, +, +)$ (bleeding cash from operations, selling assets and taking emergency loans to survive).
3. **"Why is $FCFE$ different from $FCFF$, and how can $FCFF > 0$ while $FCFE < 0$?"** — Use the 3-valve priority model ($CapEx \to$ lenders $\to$ owners). $FCFF$ ignores debt structure; $FCFE$ includes new loans and repayments. A healthy firm ($FCFF = +20$) paying off a maturing ₹50 cr loan shows $FCFE = -30$—that's de-leveraging, not operational failure.
4. **"How do you check whether a dividend is sustainable?"** — Divide $FCFE$ by Dividends Paid (**Dividend Cover Ratio**). Below $1.0$ means paying out more than real spare equity cash—NovaTech's $420 / 510 = 0.82$ forced borrowing and a ₹90 cr cash drain.
5. **"How do analysts spot possible earnings manipulation?"** — Use the **Two-Track model** (bendable profit vs. hard-to-fake $CFO$), explain the 3 classic tricks (early sales/channel stuffing, capitalizing everyday expenses, cookie-jar reserves), and run the **5-point checklist** ($CFO/\text{NP} \ge 0.85$, receivables vs. sales, $CapEx/D\&A > 1.5\times$, footnote provisions, repeated "one-offs"). Stress that one flag is a *question*, not proof of fraud!
