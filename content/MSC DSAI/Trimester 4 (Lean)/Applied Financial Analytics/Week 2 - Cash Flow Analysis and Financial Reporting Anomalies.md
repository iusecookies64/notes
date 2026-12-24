> [!info] Lean Exam Briefing
> **The Big Picture:** Accrual profit tells you whether a business model creates value on paper, while physical cash flow tells you whether it can pay its bills and sustain its promises—so Week 2 audits NovaTech Ltd's record ₹810 crore profit against a ₹90 crore bank-cash drain and builds a disciplined detector for financial reporting anomalies and earnings steering.
> **Read Time:** ~7 min | **Full Deep-Dive:** [Open Original Note](<../../Trimester 4/Applied Financial Analytics/Week 2 - Cash Flow Analysis and Financial Reporting Anomalies.md>)

# The Big Picture: What This Week Is Really About

Imagine walking into an exam room with a crisp scorecard from Week 1: **NovaTech Ltd** looks like a dream company in FY2025—Net Margin $10.1\%$, $ROE$ $25.3\%$, Interest Coverage $6.4\times$, and Current Ratio $1.60\times$, with only slightly elevated leverage ($D/E = 0.63$) and slower inventory turnover ($63$ days). Then someone hands you NovaTech's bank statement. Despite reporting a record **₹810 crore Net Profit**, its actual cash balance *dropped* from ₹490 crore to ₹400 crore—a **₹90 crore drain**. That single mystery drives all of Week 2: *"profits are an opinion, cash is a fact."*

The story unfolds like a forensic detective case. First, we separate **accrual profit** from **physical cash** and build the three-bucket Cash Flow Statement (`2.1`). Next, we learn exact classification rules, non-cash footnote traps, and corporate lifecycle sign patterns (`2.2`), then trace *why* NovaTech's profit and operating cash diverged by working backwards through non-cash charges and working capital (`2.3`). Once we have true operating cash flow ($CFO$), we stress-test Week 1's shiny ratios and common-size cash flows (`2.4`), ask how much cash is *genuinely free* for lenders, owners, and dividends (`2.5`), run four divergence tests to expose why working capital soaked up ₹500 crore (`2.6`), screen for deliberate earnings steering (`2.7`), and tie the whole five-year pipeline together in the Excel lab model (`2.8`).

---

# 2.1 Why Profit and Cash Disagree: Cash Flow Statement Architecture

Why can a company be profitable on paper and still go broke? Because accounting runs on two clocks. **Accrual accounting** (the Income Statement) records revenue when *earned* and expenses when *incurred*, answering an **economic question**: *is this business model viable over time?* **Cash basis accounting** (the Cash Flow Statement) records inflows and outflows *only* when physical cash hits or leaves the bank, answering a **survival question**: *can we pay staff, suppliers, and lenders today?*

Revenue recognition and the matching principle create four everyday timing accounts—**Accounts Receivable** (credit sales booked before cash arrives), **Accounts Payable** (production costs in $COGS$ or overheads in $SG\&A$ booked before paying vendors), **Prepaid Expenses** (cash paid upfront for future coverage), and **Deferred Revenue** (cash collected upfront for services not yet delivered). The biggest structural wedge, though, is **depreciation and amortization ($D\&A$)**, which spreads the cost of tangible assets (depreciation) or finite-lived intangibles (amortization) across years after the cash is already spent. In FY2025, NovaTech charged ₹320 crore of non-cash $D\&A$.

Crucially, the Cash Flow Statement introduces **zero new raw data**—it is a mathematical bridge built purely from the Income Statement and changes ($\Delta$) between opening and closing Balance Sheets. It sorts every rupee into three buckets: **Operating ($CFO$)** for core trading, **Investing ($CFI$)** for long-term assets ($CapEx$) and investments, and **Financing ($CFF$)** for capital providers (debt lenders, common shareholders, and preferred shareholders).

$$
\text{Net Change in Cash} = CFO + CFI + CFF
$$

In plain English, this just says the net cash entering or leaving the bank across operations, investments, and financing must equal the exact jump or drop in your balance-sheet cash balance—an accounting checksum, *not* a performance grade.

## Don't Stop at the Bottom Line

Applied to NovaTech FY2025, core operations generated $+₹630\text{ crore}$ ($CFO$), plant expansion absorbed $-₹460\text{ crore}$ ($CFI$), and net borrowings ($+₹250\text{ crore}$) minus dividends ($-₹510\text{ crore}$) left $-₹260\text{ crore}$ ($CFF$). Those sum to $-₹90\text{ crore}$, taking opening cash (₹490 crore) to closing cash (₹400 crore) to the exact rupee.

Here is the classic trap: **never judge health by Net Change in Cash alone.** Picture a rival that *also* lost ₹90 crore of cash this year—except its $CFO$ was $-₹50\text{ crore}$, its $CapEx$ was near zero, and heavy borrowing plugged the leak. Same $-₹90\text{ crore}$ headline, totally opposite realities. Always read in strict **Three-Step Diagnostic Order**: **(1) $CFO$** (does the core engine fund itself?), **(2) $CFI$** (is the firm investing in its future or selling off furniture?), and **(3) $CFF$** (is it returning surplus cash or borrowing to survive?).

> [!warning] Watch Out for Overloaded Terms
> - **Amortization:** *Non-cash* cost allocation of intangible assets in $D\&A$, vs. *cash* principal repayment on a bank loan.
> - **Capital:** *Working capital* (short-term operating funds), *$CapEx$* (long-term productive assets), or *total capital* (debt + preferred + equity funding).
> - **Cash Flow:** Keep **$CFO$**, **Net Change in Cash**, **$FCFF$**, and **$FCFE$** strictly separate.

---

# 2.2 Classification Rules, Non-Cash Traps, and Lifecycle Signatures

Once you know the three buckets, you have to put each rupee in the right one—because a ₹200 crore outflow means completely different things depending on destination. Paying component suppliers feeds current-period profit ($CFO$); buying a 10-year assembly line expands capacity ($CFI$); repaying a loan or issuing equity alters the capital structure ($CFF$); and selling an old lathe sheds long-term capacity ($CFI$ inflow).

Inside $CFI$, separate **maintenance $CapEx$** (keeping existing capacity alive) from **growth $CapEx$** (expanding future revenue). Also watch **dividends received** on external investments ($CFI$/$CFO$ policy item) versus **dividends paid** to your own shareholders ($CFF$). When a fixed asset is sold mid-life, its backward-looking **book value** (original cost minus accumulated depreciation) rarely equals its **market sale price**—creating a sneaky double-count risk. In the ₹10 crore, 5-year machine example (straight-line depreciation ₹2 crore/year, zero salvage), selling at Year 3 for ₹5 crore against a ₹4 crore book value books a $+₹1\text{ crore}$ accounting gain inside Net Profit. To reflect the true ₹5 crore cash event, $CFI$ shows the full $+₹5\text{ crore}$ sale proceeds while $CFO$ *subtracts* that $+₹1\text{ crore}$ gain.

## Standard Flexibility, Invisible Deals, and Lifecycle Patterns

Before comparing peers, check the footnotes because **IFRS/Ind AS** and **US GAAP** allow discretion on judgment items: US GAAP keeps **interest paid** in $CFO$, while IFRS/Ind AS lets firms put it in $CFO$ or $CFF$ (and interest/dividends received in $CFO$ or $CFI$). This course standardizes one clean rule: **interest paid stays in $CFO$, dividends paid go in $CFF$, and short-term borrowings *always* go in $CFF$.**

Even sneakier are **non-cash investing and financing transactions**—buying equipment via a long-term lease, paying for a plant with shares, or converting ₹100 crore of debt into equity. Zero cash moves on day one, so they vanish from $CFO$, $CFI$, and $CFF$ and live *only* in the **Notes to the Accounts**. Skip the footnotes and you miss major shifts in leverage and capacity.

Zooming out, the simple $(+, -)$ sign pattern across $(CFO, CFI, CFF)$ acts like an instant corporate X-ray:

| Corporate Profile | $CFO$ | $CFI$ | $CFF$ | Strategic Story |
| :--- | :---: | :---: | :---: | :--- |
| **Healthy, Mature** | $+$ | $-$ (moderate) | $-$ | Core engine funds $CapEx$ and pays back lenders/owners *(NovaTech FY2025: $+630, -460, -260$)* |
| **Young Growth** | $-$ or low (improving) | $-$ (deep) | $+$ | Heavy expansion funded by external investors/debt; fine if $CFO$ trends up |
| **Financial Distress** | $-$ | $+$ | $+$ | Core operations burn cash; surviving by selling assets and emergency borrowing |

---

# 2.3 Inside $CFO$: Direct vs. Indirect Method and Working Capital Mechanics

Now let's crack open that ₹180 crore gap between NovaTech's ₹810 crore Net Profit and ₹630 crore $CFO$. Only two forces drive the wedge: **non-cash charges** ($D\&A$, stock-based compensation, asset impairments/write-offs, and provisions for bad debts or warranties) and **operating working capital ($\Delta WC$)**.

You can compute $CFO$ via the **Direct Method** (listing raw customer cash receipts and supplier cash payments—great for treasury teams, rare in public filings) or the global standard **Indirect Method**, which starts at Net Profit and bridges backwards so the profit-vs-cash gap is painfully visible:

$$
CFO = \text{Net Profit} + \text{Non-Cash Charges} - \Delta\text{Operating Current Assets} + \Delta\text{Operating Current Liabilities}
$$

In plain English, start with accounting profit, add back expenses that never left the bank (and strip out non-operating gains), then adjust for cash trapped in—or released by—day-to-day receivables, inventory, and payables.

## Two Mechanical Rules (Plus One Golden Exclusion)

From the balance-sheet identity ($\text{Assets} = \text{Liabilities} + \text{Equity}$), pulling out cash gives two unbreakable working-capital rules (where $\Delta = \text{Closing} - \text{Opening}$):

1. **Operating Current Assets** (inventory, receivables, prepaids): When an asset goes **UP**, cash is trapped $\implies$ **SUBTRACT** the change. (Credit sales booked profit before cash arrived; new inventory ate cash before hitting $COGS$.)
2. **Operating Current Liabilities** (payables, accrued expenses, deferred revenue): When a liability goes **UP**, cash is conserved or prepaid $\implies$ **ADD** the change. (Unpaid vendor bills keep cash in your bank; upfront customer deposits bring cash in early.)

> [!warning] Never Put Short-Term Borrowings in Working Capital
> Overdrafts and short-term bank loans sit under Current Liabilities on the balance sheet, so students accidentally treat them like trade payables. They are **lender financing**, not operations—exclude them from $CFO$ and route them to Net Borrowings in $CFF$.

In NovaTech's FY2025 bridge, Net Profit (₹810 crore) $+ D\&A$ (₹320 crore) starts us at ₹1,130 crore. Rising Inventory ($-₹260\text{ crore}$), Trade Receivables ($-₹260\text{ crore}$), and Other Current Assets ($-₹30\text{ crore}$) drain ₹550 crore, while rising Payables ($+₹40\text{ crore}$) and Other Current Liabilities ($+₹10\text{ crore}$) save ₹50 crore—leaving a **₹500 crore working-capital drain** and **$CFO = ₹630\text{ crore}$** (correctly ignoring $+₹90\text{ crore}$ in short-term borrowings).

Note the review-session nuance too: if you walk backwards up the income statement from $PAT$ under the **IFRS financing-interest convention**, you add back *both* $D\&A$ and interest expense before adjusting working capital—yielding ₹310 crore $CFO$ instead of ₹260 crore under our course convention. The total bank cash change stays identical; only the bucket carrying interest shifts.

---

# 2.4 Cash Flow Ratios and Common-Size Analysis: Stress-Testing Accruals

₹630 crore sounds hefty—until you scale it against an ₹8,000 crore company carrying ₹2,000 crore of debt. Replacing the numerator of Week 1's accrual ratios with $CFO$ gives four scale-free tests of **earnings quality** (how reliably profits turn into repeatable operating cash), while a **common-size cash flow statement** divides every line by Revenue to show *paise per rupee of sales*.

| Analytical Lens | Accrual View (Week 1) | Cash View (Week 2 — NovaTech FY2025) | What the Gap Exposes |
| :--- | :---: | :---: | :--- |
| **Earnings Quality** | Net Profit $= ₹810\text{ crore}$ | **Cash Conversion** ($CFO / \text{Net Profit}$) $= 0.78$ ($78\%$) | $22$ paise per rupee of profit stayed trapped in working capital |
| **Operating Margin** | Net Margin $= 10.1\%$ | **$CFO$ Margin** ($CFO / \text{Revenue}$) $= 7.9\%$ | $2.2$ percentage points of sales locked in accruals/$\Delta WC$ |
| **Short-Term Liquidity** | Current Ratio $= 1.60\times$ | **$CFO$ / Current Liabilities** $= 0.42$ ($42\%$) | Paper assets cover bills, yet annual $CFO$ covers under half |
| **Debt Solvency** | Interest Coverage $= 6.4\times$ | **$CFO$ / Total Debt** $= 0.32$ ($31.5\%$) | Interest is comfortable, but principal payoff takes $3.17$ years of full $CFO$ |

Divide NovaTech's cash statement by ₹8,000 crore revenue and the punchline jumps off the page: per ₹100 of sales, operations generate **₹7.9**, $CapEx$ eats **₹5.8**, leaving only **₹2.1** of surplus cash—yet dividends hand out **₹6.4** (over $3\times$ the surplus!), forcing **₹3.1** of net borrowing and a **₹1.1** cash-reserve draw.

Watch three ratio pitfalls: positive profit never guarantees positive $CFO$ during rapid working-capital builds; one year's conversion ratio means little without a trend ($0.90 \to 0.78$ is far more worrying than a steady $0.78$); and watch for **year-end window dressing**, where holding supplier cheques from March 30 to April 2 temporarily bloats payables and $CFO$ before reversing days later.

---

# 2.5 Free Cash Flow ($FCFF$, $FCFE$) and Dividend Sustainability

Once you see NovaTech paying a ₹510 crore dividend out of ₹630 crore $CFO$, the next question hits immediately: *how much of $CFO$ is actually free to hand out?* None of it—until the business protects its future and pays its creditors. Think of operating cash flowing through **three priority valves**:

```mermaid
flowchart LR
    CFO["Operating Cash Flow (CFO)"] --> V1["Valve 1: Reinvestment (CapEx)"]
    V1 --> FCFF["FCFF (All Capital Providers)"]
    FCFF --> V2["Valve 2: Debt Service (Interest & Principal)"]
    V2 --> FCFE["FCFE (Equity Shareholders)"]
    FCFE --> V3["Valve 3: Dividends & Buybacks"]
```

**Free Cash Flow to the Firm ($FCFF$)** exits Valve 1: cash available to *both* lenders and shareholders after operations, taxes, and reinvestment ($FCInv$ = net $CapEx$, $WCInv$ = net working-capital cash absorbed). Because it sits *before* financing flows, **$FCFF$ is independent of capital structure**—ideal for comparing firms with different debt loads and powering DCF valuations. Under our course convention (interest deducted in $CFO$):

$$
FCFF = CFO + \text{Interest}(1 - t) - FCInv
$$

In plain English, take operating cash, add back the *after-tax* interest lenders already received (because interest is tax-deductible, the government absorbs $\text{Interest} \times t$ via the **interest tax shield**), and subtract fixed-asset reinvestment. As a built-in checksum, starting from Net Profit plus non-cash charges and after-tax interest minus $FCInv$ and $WCInv$ lands on the exact same rupee—for NovaTech FY2025 (effective tax rate $t = 25\%$), both routes give **$FCFF = ₹320\text{ crore}$**.

**Free Cash Flow to Equity ($FCFE$)** exits Valve 2: residual cash left strictly for common owners after $CapEx$, interest, and net debt flows:

$$
FCFE = CFO - FCInv + \text{Net Borrowings}
$$

In plain English, take operating cash left after $CapEx$ and adjust for cash raised from (or repaid to) lenders. Unlike $FCFF$, **$FCFE$ depends directly on financing policy**—borrowing temporarily lifts it (as in the review session's plant-expansion check, where ₹50 crore of new debt pushed simplified $FCFE$ to ₹130 crore above ₹100 crore $FCFF$).

Now test NovaTech's dividend with the **Cash Dividend Cover Ratio** ($FCFE / \text{Dividends Paid}$). With $FCFE = 630 - 460 + 250 = ₹420\text{ crore}$ and dividends of ₹510 crore, cover is just **$0.82$** (below the $1.0$ sustainability floor). Even *after* borrowing ₹250 crore net, NovaTech fell **₹90 crore short**—explaining the exact ₹90 crore drop in bank cash! Repeating debt-funded payouts escalates leverage and cannot last.

> [!note] Exam Favorite: Healthy $FCFF$ + Negative $FCFE$
> In the review-session debt-maturity example, a firm earns $+₹20\text{ crore}$ $FCFF$ while paying off a maturing ₹50 crore loan, producing $FCFE = -₹30\text{ crore}$. That is **neither** an operational failure (positive $FCFF$ proves the engine works) **nor** automatically a capital-structure flaw—it is healthy **de-leveraging**. Moderate debt is cheaper than equity (priced via CAPM) thanks to tax-deductible interest and senior claims; debt only threatens solvency when excessive leverage blocks servicing and risks **bankruptcy** and forced **liquidation**.

---

# 2.6 Divergence Tests: Turning Mismatches Into Sharp Questions

We now know *that* working capital drained ₹500 crore from NovaTech—now we ask *why*. Under steady business policies, linked lines march in lockstep: sales up $10\%$ means receivables up roughly $10\%$; $COGS$ up $10\%$ means inventory up roughly $10\%$. A **financial statement anomaly** is a structural break in that co-movement.

Keep the golden **Question Principle** front and center: **an isolated anomaly is a question, never a verdict.** One weird quarter could simply be pre-launch stocking or a big new distributor. What turns curiosity into a high-priority investigation is **convergence**—multiple independent tests lighting up at the same time.

Four tests convert percentage gaps into clear day-count drifts (using a 365-day year):

| Divergence Test | Core Logic / Formula | FY2025 NovaTech Result | Verdict |
| :--- | :--- | :--- | :---: |
| **1. Receivables vs. Revenue ($DSO$)** | $\frac{\text{Receivables}}{\text{Revenue}} \times 365$ | Sales $+11.1\%$ vs. Receivables $+48.1\%$; $DSO$: $27 \to 37$ days ($+10$ days) | **FLAG** |
| **2. Inventory vs. $COGS$ (Inv. Days)** | $\frac{\text{Inventory}}{COGS} \times 365$ *(cost basis!)* | $COGS$ $+11.1\%$ vs. Inventory $+40.6\%$; Inv. Days: $50 \to 63$ days ($+13$ days) | **FLAG** |
| **3. Cash Conversion** | $CFO / \text{Net Profit} < 1.0$ | $0.78$ (₹180 crore positive **accruals** uncollected) | **FLAG** |
| **4. Multi-Year Persistence** | $\ge 3$-year trend separates noise from drift | $DSO$: $25 \to 27 \to 37$; Inv. Days: $48 \to 50 \to 63$ (FY23–25) | **FLAG** |

All four tests converge simultaneously: NovaTech is booking sales and piling up inventory far faster than cash is coming home. Notice why Inventory Days divides by **$COGS$** (not Revenue)—inventory sits on the balance sheet at cost, not selling price.

---

# 2.7 Earnings Management and Red-Flag Diagnostics

When every divergence test flashes at once, analysts ask an uncomfortable follow-up: is this innocent operational friction, or active **earnings steering**? Real businesses wobble organically; beating **earnings guidance** by one exact paisa for eight straight quarters smells engineered.

Because accrual accounting relies on judgment calls, four real-world pressures tempt managers to nudge numbers upward: **market expectations** (missing guidance causes **valuation multiple contraction**, slashing **market capitalization**), **executive bonuses** tied to profit rather than cash, **debt covenants** (breaching ratios triggers **technical default** even if no payment is missed), and **fundraising windows** before issuing equity or debt. Those pressures sit on a three-zone spectrum: **permitted choices** (disclosed transparently), **aggressive accounting** (pushing estimates to legal limits—our main target), and **outright fraud** (illegal fabrication).

Analysts catch aggressive accounting with a **Two-Track mental model**: the **top track** (Reported Net Income) is malleable, while the **bottom track** ($CFO$) is grounded in bank cash. Persistent upward steering widens the gap between them via three classic tricks:

| Classic Technique | How Profit Gets Inflated | Distinct Cash / Balance-Sheet Footprint |
| :--- | :--- | :--- |
| **Premature Revenue / Channel Stuffing** | Booking sales early or pushing stock onto distributors with loose credit/return rights | Receivables outpace revenue; $DSO$ stretches; cash conversion drops |
| **Capitalizing Operating Expenses** | Calling routine outlays (e.g., maintenance) 5-year fixed assets (shifts outflow from $CFO$ to $CFI$) | $CapEx > 1.5 \times D\&A$ with no credible physical expansion story |
| **Cookie-Jar Provisioning** | Over-accruing reserves in fat years and reversing them into profit during lean years | Footnote provision balances swing inversely with core performance |

*(Don't confuse **capitalizing an expense** with **market capitalization** [equity value] or **capitalization structure** [debt-equity mix].)*

## The Five-Point Checklist and NovaTech's Final Verdict

Walking sequentially through **5 checks**—(1) 3–5 year Cash Conversion ($\ge 0.85$ benchmark), (2) Receivables vs. Revenue & $DSO$, (3) $CapEx / D\&A$ ($> 1.5\times$ check), (4) Footnote Provision swings, and (5) Recurring "one-off" exceptional items—gives NovaTech a nuanced scorecard: **WATCH** on Cash Conversion ($0.78$), **FLAG** on Receivables ($+48.1\%$ vs. $+11.1\%$), **PASS** on $CapEx / D\&A$ ($1.44\times$, matching disclosed factory expansion), **NOTES REVIEW** on provisions (must read footnotes!), and **PASS** on one-off items. Verdict: **receivable-led growth**, *not* fraud—demanding targeted questions on credit terms and footnote reserves.

Putting Weeks 1 and 2 together creates the **Upgraded Five-Step Financial Analysis Method**: **(1) Compute** ratios $\to$ **(2) Trend** over years $\to$ **(3) Benchmark** peers $\to$ **(4) Synthesise** an accrual verdict $\to$ **(5) Verify in Cash**. Step 5 stopped us from giving NovaTech a blind green light. Remember: don't treat one-off dips as proof of manipulation, never skip the Notes, and never assume only struggling companies steer earnings—star performers near guidance or covenants feel intense pressure too.

---

# 2.8 The EL Lab Blueprint: Auditing FY2021–FY2025 in Excel

The Week 2 Experiential Learning Lab (`AFA1_Week2_Lab_Data.xlsx`) operationalizes this entire cash audit on one vertically stacked `Financials` sheet across `FY2021`–`FY2025`: **Table 1** (Income Statement), **Table 2** (Balance Sheet), **Table 3 / Part A** (Cash Flow Statement for `FY2022`–`FY2025`, ending in an automated **Check Row** verifying $\text{Computed Closing Cash} = \text{Balance Sheet Cash}$), and **Table 4 / Part B** (dynamic $CFO$ ratios and FCF grid). `FY2022` acts as the blue worked template; later years run on live cell formulas.

Because real balance sheets often omit standalone $CapEx$ or dividend lines, the lab derives three items mechanically (assuming no disposals, share issues, or buybacks):
- **$CapEx_t$:** $(\text{NFA}_t - \text{NFA}_{t-1}) + D\&A_t$ (entered negative in $CFI$).
- **Dividends Paid$_t$:** $\text{Equity}_{t-1} + \text{Net Profit}_t - \text{Equity}_t$ (from the retained-earnings roll-forward; entered negative in $CFF$).
- **Net Borrowings$_t$:** $\Delta\text{Long-Term Borrowings} + \Delta\text{Short-Term Borrowings}$.

Running the FY2022 baseline shows *how sharply* NovaTech drifted over four years: in FY2022, it boasted a Cash Conversion Ratio of **$1.32$**, $CFO$ Margin of **$13.7\%$**, Current-Liability coverage of **$66.6\%$**, and Debt coverage of **$54.6\%$** ($CFO = ₹792\text{ crore}$ vs. ₹600 crore profit, tying closing cash cleanly to ₹420 crore). By FY2025, those four ratios slid to **$0.78$, $7.9\%$, $42.0\%$, and $31.5\%$**—a textbook multi-year cash-conversion deterioration ready for Week 3's automated dashboards.

---

# Exam Cheat Sheet: Key Points to Write

## Key Terms & Plain-English Meanings

| Term / Acronym | Plain-English Meaning |
| :--- | :--- |
| **Accrual vs. Cash Basis** | Accrual books value when *earned/incurred* (viability); Cash books physical bank movement (survival). |
| **$CFO$ / $CFI$ / $CFF$** | Core operating cash / long-term asset & investment cash / debt & equity funding cash. |
| **Earnings Quality** | How solidly reported profits convert into repeatable operating cash (measured via $CFO / \text{Net Profit}$). |
| **$FCFF$ / $FCFE$** | Cash free for *all* capital providers (capital-structure neutral) vs. *equity holders* after debt flows. |
| **Interest Tax Shield** | Tax saved because interest is deductible ($\text{Interest} \times t$), so $FCFF$ adds back $\text{Interest}(1 - t)$. |
| **Cash Dividend Cover** | $FCFE / \text{Dividends Paid}$; below $1.0$ signals reserve- or debt-funded payouts. |
| **De-leveraging** | Retiring debt principal; can temporarily turn $FCFE$ negative even with healthy positive $FCFF$. |
| **Non-Cash Transaction** | Major asset/capital shift with zero day-one cash (leases, debt-to-equity swaps); hidden in footnotes. |
| **Channel Stuffing** | Pushing excess goods onto distributors with loose credit/returns to book premature revenue. |
| **Cookie-Jar Provisioning** | Over-reserving in strong years and reversing excess reserves in weak years to smooth profit. |
| **Technical Default** | Breaching a loan **debt covenant** ratio even without missing a scheduled payment. |

## If Asked in the Exam

1. **"How can a profitable company run out of cash?"** Explain accrual vs. cash timing (receivables, inventory, payables, prepaids, deferred revenue) plus non-cash charges ($D\&A$); walk through NovaTech FY2025 (₹810 crore profit, $+₹320\text{ crore}$ $D\&A$, $-₹500\text{ crore}$ $\Delta WC \to ₹630\text{ crore}$ $CFO$, $-₹460\text{ crore}$ $CapEx$, $-₹510\text{ crore}$ dividends, $+₹250\text{ crore}$ debt $\to -₹90\text{ crore}$ cash).
2. **"Evaluate a firm's cash flow statement / compare two firms with the same cash change."** Apply the **Three-Step Diagnostic Framework** ($CFO \to CFI \to CFF$) and the **lifecycle sign table** (Mature $+,-,-$; Growth $-,-,+$; Distress $-,+,+$).
3. **"Is the firm's dividend sustainable, or why is $FCFE$ negative while $FCFF$ is positive?"** Use the **Three-Valve Model**; contrast $FCFF$ (debt-neutral, includes $\text{Interest}(1 - t)$) with $FCFE$ (includes Net Borrowings). Test $FCFE / \text{Dividends} \ge 1.0$; explain **de-leveraging** when debt maturity drives $FCFE < 0$.
4. **"Detect financial reporting anomalies and screen for earnings management."** State the **Question Principle + Convergence**; run the **4 Divergence Tests** ($DSO$, Inventory Days over $COGS$, Cash Conversion, 3-year trend), then apply the **Two-Track Model**, **3 Classic Techniques**, and **5-Point Checklist** (mentioning the $\ge 0.85$ conversion and $> 1.5\times$ $CapEx/D\&A$ triggers).
5. **"Explain how Week 2 upgrades Week 1's analysis."** Quote the **Upgraded Five-Step Method** (Compute $\to$ Trend $\to$ Benchmark $\to$ Synthesise $\to$ **Verify in Cash**) and cite NovaTech's shift from "strong accrual scorecard" to "receivable-led growth with unsustainable ₹510 crore dividend."

## Common Traps to Avoid

- **Putting short-term borrowings in working capital:** Bank overdrafts and ST loans go in **$CFF$**, *never* $CFO$.
- **Forgetting the gain removal on asset disposals:** Put full sale proceeds in $CFI$ and subtract the accounting gain from $CFO$ to avoid double-counting.
- **Dividing Inventory Days by Revenue instead of $COGS$:** Inventory is carried at cost, not selling price.
- **Ignoring footnotes & treating one anomaly as fraud:** Non-cash leases, debt swaps, and provision roll-forwards live only in the **Notes to the Accounts**—and a single ratio dip is a *question*, not a verdict.
