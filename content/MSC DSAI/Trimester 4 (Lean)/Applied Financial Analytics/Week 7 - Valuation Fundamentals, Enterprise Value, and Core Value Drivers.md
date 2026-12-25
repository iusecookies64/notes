> [!info] Beginner-Friendly Lean Notes
> **What This Week Answers:** When we zoom out from one factory to an *entire company*, what is the difference between a stock's price and its real worth, how do we include debt and cash properly, and what actually makes a business create (or destroy) wealth?
> **Read Time:** ~10 min | **Full Detailed Notes:** [Open Original Note](<../../Trimester 4/Applied Financial Analytics/Week 7 - Valuation Fundamentals, Enterprise Value, and Core Value Drivers.md>)
> *(Currency key: **₹** = Indian Rupees; 1 lakh = 100,000; 1 crore = 100 lakh = 10 million.)*

# The Big Picture: Scaling Up from One Project to an Entire Company

In **Part I (Weeks 1–3)** we read past financial reports; in **Part II (Weeks 4–6)** we judged single factories using a given hurdle rate. **Week 7 kicks off Part III: Corporate Valuation (Weeks 7–13)**—valuing a whole operating business!

Our running puzzle: **NovaTech Ltd** (listed on India's **NSE** — National Stock Exchange, alongside the **BSE** — Bombay Stock Exchange) trades at **₹160 per share**, even though its profits grew $10.7\%$ a year and peer ratios imply **₹228 per share**! We compare NovaTech against its larger rival **VoltEdge Ltd** by answering four simple questions in order:
1. **Price or Value?** (`7.1`) — Why exchange prices and fundamental worth drift apart.
2. **Whose Value?** (`7.2`) — Bridging shareholders' stake (**Equity Value**) to whole-company value (**Enterprise Value**).
3. **Which Tool & Hurdle Rate?** (`7.3`) — Four valuation methods and how markets set the discount rate (**CAPM** & **WACC**).
4. **What Drives Value?** (`7.4`) — Why growing profits can still shrink cash (**ROIC**, reinvestment, and **FCFF**).

---

# 7.1 Intrinsic Value vs. Market Price

Valuation drives three big real-world decisions: **Investment Management** (deciding to buy, hold, or sell shares), **IPOs** (Initial Public Offerings — a company's first public share sale on an exchange; pricing too low leaves cash on the table, pricing too high scares away buyers), and **M&A** (Mergers & Acquisitions — setting the top price before a buyout destroys buyer wealth).

## Two Parallel Worlds: Observed Price vs. Estimated Value
On the same day **Maruti Suzuki** traded on the NSE at **₹11,397**, three top research teams gave three different targets: Motilal Oswal (**₹14,800**), Axis (**₹14,620**), and ICICI Direct (**₹16,150**). Why? Because every stock lives on **two parallel tracks**:

| Feature | Market Price *(Observed)* | Intrinsic Value *(Estimated)* |
| :--- | :--- | :--- |
| **What it is** | Live clearing price on an exchange via electronic **order matching** (buyer bids meeting seller asks). | True economic worth based strictly on **future cash flows** discounted for time and risk. |
| **Precision** | One exact number right now. | A **valuation range** (depends on future guesses). |
| **Stability** | Flickers every second. | Moves slowly as business fundamentals change. |
| **Main Drivers** | Supply/demand, **order-flow imbalances** (e.g., big mutual fund redemptions), **market-trading liquidity**, sentiment. | Long-term cash generation, growth, and business risk. |
| **Famous Rule** | *"Price is what you pay"* | *"Value is what you get"* |

> [!warning] Watch Three Overloaded Terms!
> - **Market-Trading Liquidity vs. Balance-Sheet Liquidity:** In Week 1, *balance-sheet liquidity* meant having cash to pay near-term bills (Current/Quick Ratio). In stock markets, **market-trading liquidity** means how fast and cheaply you can buy/sell shares without moving the price!
> - **Intrinsic Value (Week 6 vs. Week 7):** In Week 6 options, *intrinsic value* meant immediate exercise payoff ($\max(V-K, 0)$). From Week 7 onward, **intrinsic value** means the fundamental **DCF** (Discounted Cash Flow) worth of an entire company!
> - **Margin of Safety vs. Profit Margin:** Buying a ₹200-worth stock at ₹160 gives a **₹40 ($20\%$) margin of safety** (cushion against forecast errors)—totally different from *profit margin* ($\text{Profit}/\text{Revenue}$)!

**Three reasons Price and Value drift apart:** (1) **Information delays** (news takes time to analyze), (2) **Sentiment swings** (market fear/greed), and (3) **Time-horizon mismatches** (fund managers judged every quarter dump stocks on short-term noise even when 10-year cash flows stay strong).

## Core Equity Ratios — and NovaTech's "Cheap" P/E Puzzle
NovaTech grew annual net profit from ₹540 cr (FY2021) to **₹810 cr** (FY2025) — a **$10.7\%$ CAGR** (Compound Annual Growth Rate) with **ROE** (Return on Equity) above $25\%$. Given share price $P = ₹160$, **shares outstanding** ($N_{\text{shares}}$ — total ownership slices) $= 50\text{ cr}$, and peer average **P/E** (Price-to-Earnings — rupees paid per ₹1 of annual profit) $= 14.1\text{x}$:
- **Market Capitalisation** ($P \times N_{\text{shares}}$) $= 160 \times 50 = \mathbf{₹8{,}000\text{ cr}}$ *(market value of 100% of shares)*.
- **EPS** (Earnings Per Share $= \text{Net Profit}/N_{\text{shares}}$) $= 810 / 50 = \mathbf{₹16.20}$.
- **NovaTech P/E** ($P / \text{EPS}$ or $\text{Market Cap}/\text{Net Profit}$) $= 160 / 16.20 \approx \mathbf{9.9\text{x}}$ ($9.88\text{x}$).
- **Relative P/E Gap** ($\frac{\text{P/E}_{\text{co}}}{\text{P/E}_{\text{peer}}} - 1$) $= 9.9/14.1 - 1 \approx \mathbf{-30\%}$ discount!
- **Peer-Implied Share Price** ($\text{P/E}_{\text{peer}} \times \text{EPS}$) $= 14.1 \times 16.20 \approx \mathbf{₹228}$ (+₹68 or +42.5% above ₹160!).

> [!warning] A Low P/E Is a Clue to Investigate — NOT an Automatic Bargain!
> Cheap stocks fall into two buckets: **(1) Genuine Mispricing** (healthy cash flows temporarily ignored) OR **(2) Justified Risk Trap**. Cross-checking NovaTech's statements reveals its $30\%$ discount is **earned**:
> - **Higher Debt Leverage:** Amplifies ROE in good times, but raises fixed repayment danger.
> - **Slow Inventory Turnover:** Cash stuck in unsold stock.
> - **Weak Cash Conversion:** Only ~₹600 cr operating cash flow vs. ₹810 cr paper profit—nearly a quarter of reported profit never became cash!

*Institutional solution — **The Three-Tiered Valuation Framework**:* Compare **Tier 1 Market Price** (₹160) against **Tier 2 Relative Multiples** (₹228 — risky alone because the *whole peer sector* could be overpriced!) and anchor both against **Tier 3 Independent Intrinsic DCF**.

---

# 7.2 Enterprise Value (EV) vs. Equity Value

Market Cap only prices the *shareholders'* slice—ignoring lenders! Suppose **Firm A** and **NovaTech** both have **₹8,000 cr** Market Cap. Firm A has zero debt and zero cash; NovaTech has **₹2,000 cr** debt and **₹400 cr** cash. Because lenders hold a **prior legal claim** (they get paid before owners), buying 100% of NovaTech's shares means you also inherit its ₹2,000 cr debt—while gaining its ₹400 cr cash to pay part of that debt down immediately! True whole-business takeover cost = $8{,}000 + 2{,}000 - 400 = \mathbf{₹9{,}600\text{ cr}}$!

## The Forward and Reverse Enterprise Value Bridges
Define **Net Debt** $= \text{Total Interest-Bearing Debt} - \text{Cash \& Equivalents}$:
- **Forward Bridge** *(Market Cap $\to$ Whole Business, for operating multiples):*
  $$
  \text{Enterprise Value (EV)} = \text{Market Cap} + \text{Total Debt} - \text{Cash} = \text{Market Cap} + \text{Net Debt}
  $$
  *(If a firm has **preferred stock** [hybrid shares with fixed dividends ahead of common equity] or **minority/non-controlling interest** [outside stakes in subsidiaries], add them alongside debt! If Cash > Debt, Net Debt is negative and $\text{EV} < \text{Market Cap}$.)*
- **Reverse Bridge** *(DCF-estimated EV $\to$ Intrinsic Share Price, used in Week 8):*
  $$
  \text{Equity Value} = \text{EV} - \text{Net Debt}, \qquad \text{Implied Share Price} = \frac{\text{Equity Value}}{N_{\text{shares}}}
  $$

**NovaTech FY2025 Bridge:** Market Cap ₹8,000 cr + Debt ₹2,000 cr (₹1,600 cr long-term + ₹400 cr short-term) − Cash ₹400 cr (**Net Debt = ₹1,600 cr**) $\implies \mathbf{\text{EV} = ₹9{,}600\text{ cr}}$ ($83\%$ Equity, $17\%$ Net Debt). Dividing by FY2025 **EBITDA** (operating cash profit before interest/tax/depreciation) of ₹1,600 cr gives **$\text{EV/EBITDA} = 6.0\text{x}$**. *(Reverse check: $9{,}600 - 1{,}600 = ₹8{,}000\text{ cr} \div 50\text{ cr} = ₹160$!)*

## The Golden Consistency (Matching) Principle
Look at the income waterfall: `Revenue` $\to$ `EBITDA / EBIT` *(before interest — belongs to **ALL funders**)* $\xrightarrow{\text{pay interest \& tax}}$ `Net Profit / EPS` *(after interest — belongs to **SHAREHOLDERS ONLY**)*.
- **All Funders (Pre-Interest):** Match **EV** strictly with `Revenue`, `EBITDA`, `EBIT`, or **FCFF** (Free Cash Flow to the Firm).
- **Shareholders Only (Post-Interest):** Match **Equity Value / Share Price** strictly with `Net Profit`, `EPS`, `Book Equity`, or **FCFE** (Free Cash Flow to Equity).

> [!warning] Never Mix Funders! (And Two M&A Accounting Rules)
> - **Invalid Ratios (`EV/EPS`, `Equity Value/EBITDA`):** Suppose two identical ₹1,000 cr firms earn ₹100 cr EBITDA (true EV/EBITDA = $10\text{x}$). Firm X has ₹0 debt (Equity ₹1,000 cr); Firm Y has ₹700 cr debt (Equity ₹300 cr). Invalid `Equity/EBITDA` scores X at $10\text{x}$ and Y at $3\text{x}$—falsely making debt-heavy Y look $70\%$ cheaper!
> - **What Counts as Debt & Cash:** Include *interest-bearing loans/bonds* ONLY—**exclude trade payables** (interest-free supplier credit already inside working capital). Theoretically deduct only *surplus non-operating cash* (in standard lab statements, deduct reported total cash).
> - **M&A Reality:** Whether a takeover is **debt-free, cash-free** (seller clears debt from price) or **direct debt assumption** (buyer pays Equity Value and takes over loans), total cost = **EV**! Budgeting only Market Cap (₹8,000 cr) leaves a ₹1,600 cr shortfall!

---

# 7.3 Four Valuation Methods & How Markets Set the Discount Rate

On the exact same day, NovaTech has a **Book Value** (backward accounting equity $\text{Assets}-\text{Liabilities}$) of **₹64/share** (`₹3,200 cr / 50 cr`), a **Market Price** of **₹160/share**, and a **Peer P/E Value** of **₹228/share**. Always **triangulate** across at least two methods!

| Valuation Method | Core Idea & Best Fit | Main Catch / Blind Spot |
| :--- | :--- | :--- |
| **1. DCF** *(Discounted Cash Flow)* | Discounts projected **FCFF** or **FCFE** back to today. Best for predictable cash generators (primary tool for NovaTech!). | Very sensitive to long-run growth and discount rate guesses. |
| **2. DDM** *(Dividend Discount Model)* | Discounts future **dividends** (cash payouts to owners). Best for steady-dividend utilities/banks. | Breaks when profitable firms keep cash to reinvest instead of paying dividends! |
| **3. Relative Multiples ("Comps")** | Multiplies target metrics by peer ratios (`P/E`, `EV/EBITDA`, **P/S** [Price-to-Revenue]). Best cross-check with dense listed peers. | Copies sector-wide bubbles or panics! |
| **4. Asset-Based** | **Going-concern** book value OR distressed **liquidation value** (auctioning assets minus debts). Best for holding firms/bankruptcy floors. | Blind to **intangible assets** (brands, patents) & **competitive moats** (durable profit edges). |

*(NovaTech triangulation: Book ₹64 ignores earning power; if an independent DCF yields **₹200**, then ₹160 market price looks undervalued [20% margin of safety], while ₹228 peers look slightly pricey! **3 Valuation Traps:** (1) Thinking Book Value = Fair Value; (2) Thinking agreeing models = truth during a sector bubble; (3) Ignoring multiples—they carry live market sentiment and liquidity signals!)*

**The Universal Present-Value Engine:** DCF, DDM, and **bonds** all use $\text{PV} = \sum_{t=1}^{N} \frac{CF_t}{(1+r)^t}$:
- *5-year flat ₹100 cash flow at $r = 12.7\%$:* ₹500 nominal cash shrinks to **₹354.31** today (`88.7 + 78.7 + 69.9 + 62.0 + 55.0`).
- *3-year ₹1,000 bond paying 10% coupon:* $V_{\text{bond}} = \frac{100}{1+r} + \frac{100}{(1+r)^2} + \frac{1{,}100}{(1+r)^3}$. The top uses the fixed **10% coupon**; the bottom uses the live **market interest rate ($r$)**—so bond prices move **opposite** to market interest rates!

**Relative Valuation in Practice (Maruti Suzuki):** Peer Price-to-Revenue multiples: Tata Motors (`30k/10k = 3x`), Hyundai (`15k/3k = 5x`), M&M (`25k/5k = 5x`). Applying a $4\text{x}$ benchmark to Maruti's ₹15,000 cr sales gives **₹60,000 cr** vs. ₹50,000 cr Market Cap = **+20% upside**. *(Always adjust multiples for margins—a $20\%$ margin firm deserves a higher P/S than a $10\%$ margin rival—and growth via the **PEG ratio** $= \frac{\text{P/E}}{\text{Expected Growth \%}}$!)*

## Building the Discount Rate: Risk Ladder, CAPM & WACC
Every required return splits into **$r = r_f + \text{Risk Premium}$**:
- **Risk-Free Rate ($r_f$):** Guided by central banks (India's **RBI repo rate** — rate at which RBI lends to banks; cut in recessions like 2008, hiked during inflation like Venezuela) and proxied by 10-year sovereign government bonds (~$6\%$).
- **Risk-Premium Ladder (Liquidation Seniority):** If a bankrupt firm with ₹100 cr assets owes ₹40 cr bank loans and ₹40 cr staff/vendors, shareholders (**residual claimants** paid dead last) get only ₹20 cr out of ₹50 cr invested! That is why required returns climb: **Govt Bonds ($6.0\%$)** $\to$ **Bank FDs ($6.5\%$)** $\to$ **Corporate Bonds** (e.g., Shriram/Bajaj Finance, **$9.0\%$**, carrying **credit/default risk**) $\to$ **Equity** (highest!).
- **Cost of Equity ($r_e$) via CAPM (Capital Asset Pricing Model):**
  $$
  r_e = r_f + \beta \cdot (r_m - r_f)
  $$
  where $(r_m - r_f)$ is the **ERP** (Equity Risk Premium — extra return of the broad market like India's **Nifty 50** over $r_f$) and **$\beta$ (Beta)** $= \frac{\text{Cov}(R_i, R_m)}{\text{Var}(R_m)}$ measures how wildly the stock moves with the market ($\beta=1$ matches market; $\beta>1$ swings harder). *Maruti Suzuki check:* $r_f = 6\%$, Nifty $r_m = 12\%$ ($\text{ERP} = 6\%$), $\beta = 1.5 \implies r_e = 6\% + 1.5(6\%) = \mathbf{15\%}$!
- **WACC ($r_{\text{WACC}}$):** Blends $r_e$ and **after-tax Cost of Debt** $k_d(1-t)$ (**interest tax shield**: at $25\%$ tax, ₹100 of tax-deductible interest costs only ₹75 net!) by market weights. Given here: **NovaTech $12.7\%$**, **VoltEdge $11.5\%$** (lower debt!). *(Derived fully in Week 8. Remember: **required market return** $r$ is the external hurdle rate; **ROIC/ROE** is internal realized profit!)*

---

# 7.4 Core Value Drivers: Growth, ROIC, Reinvestment & FCFF

## The Profit–Cash Paradox
Between FY2022 and FY2025, NovaTech's after-tax operating profit (**NOPAT**) climbed steadily from ₹696 cr to **₹960 cr** (+11.1%), yet its **FCFF** *plunged $23\%$* to **₹320 cr**! Where did the missing **₹640 cr** go? Into **reinvestment**:
$$
\text{NOPAT} = \text{Reinvestment} + \text{FCFF}
$$

## NOPAT, Invested Capital, ROIC & The Fundamental Growth Equation
*(Watch overloaded "Capital": **Book Equity** [accounting net worth] vs. **NWC** [short-term operating cash tied in inventory/receivables minus payables] vs. **CapEx** [long-lived asset spending] vs. **Invested Capital** [total long-term money working inside core operations].)*

1. **NOPAT** (Net Operating Profit After Tax — unlevered operating profit for all funders): $\text{NOPAT} = \text{EBIT}(1 - t)$.
2. **Invested Capital (Dual-View Identity — both sides MUST match!):**
   - **Funding View:** $\text{Shareholders' Equity} + \text{Total Debt} - \text{Cash}$ *(parallel to EV, using book equity!)*.
   - **Operating View:** $\text{Net Fixed Assets} + \text{NWC} - \text{Other Non-Current Liabilities}$ *(where NWC excludes cash & short-term debt!)*.
3. **ROIC (Return on Invested Capital):** $\text{ROIC} = \frac{\text{NOPAT}}{\text{Invested Capital}}$. *(Beats ROE because management can artificially boost ROE by borrowing cheap debt to buy back shares; ROIC measures pure operating efficiency!)*
4. **Reinvestment, FCFF & Fundamental Growth:**
   $$
   \text{Reinvestment} = (\text{CapEx} - \text{D\&A}) + \Delta\text{NWC}, \qquad \text{FCFF} = \text{NOPAT} - \text{Reinvestment}
   $$
   $$
   \text{Reinvestment Rate (RR)} = \frac{\text{Reinvestment}}{\text{NOPAT}}, \qquad \mathbf{g = \text{RR} \times \text{ROIC}} \implies \text{FCFF} = \text{NOPAT}\!\left(1 - \frac{g}{\text{ROIC}}\right)
   $$
   *Key insight:* Growing faster ($g\uparrow$) eats more cash today—but a **higher ROIC** lets you hit the same growth while reinvesting a *smaller* slice ($g/\text{ROIC}$), leaving way more free cash flow!

## The Value Creation Test: Growth Can *Destroy* Wealth!
$$
\text{Economic Spread} = \text{ROIC} - r_{\text{WACC}}, \qquad \text{Value Created} = (\text{ROIC} - r_{\text{WACC}}) \times \text{Invested Capital}
$$
- **$\text{ROIC} > r_{\text{WACC}}$:** Positive spread $\implies$ **grow & reinvest aggressively** (corporate version of positive NPV!).
- **$\text{ROIC} = r_{\text{WACC}}$:** Zero spread $\implies$ growing adds zero wealth.
- **$\text{ROIC} < r_{\text{WACC}}$:** **Value-destroying growth!** *Example:* A firm with ₹3,000 cr Invested Capital earning $11\%$ ROIC against $12\%$ WACC has a **$-1\%$ spread**, destroying **−₹30 cr/yr**—and aggressively reinvesting another ₹400 cr destroys an extra **−₹4 cr/yr**! Fix ROIC or return cash to investors!

## Showdown: NovaTech vs. VoltEdge (FY2025) — Two Paths to Value

| Value Driver (FY2025, ₹ cr) | NovaTech *(Aggressive Growth)* | VoltEdge *(Mature Cash Generator)* | Winner |
| :--- | :---: | :---: | :---: |
| **NOPAT** ($\text{EBIT} \times 0.75$) | ₹960.0 cr | ₹1,196.3 cr | VoltEdge |
| **Invested Capital** *(both views!)* | ₹4,800 cr *(3,200+2,000−400 = 4,000+900−100)* | ₹7,242 cr *(5,780+2,312−850 = 7,082+460−300)* | — |
| **ROIC** | **$20.0\%$** | $16.5\%$ | **NovaTech** |
| **WACC ($r_{\text{WACC}}$)** | $12.7\%$ | **$11.5\%$** | VoltEdge |
| **Economic Spread ($\text{ROIC} - \text{WACC}$)** | **$+7.3\%$** | $+5.0\%$ | **NovaTech** |
| **Value Created (₹)** | ₹350.4 cr | **₹363.4 cr** | **VoltEdge** |
| **Reinvestment (Rate)** | ₹640 cr ($66.7\%$: ₹140 Net CapEx + **₹500 $\Delta$NWC**) | ₹505 cr ($42.2\%$: **₹330 Net CapEx** + ₹175 $\Delta$NWC) | — |
| **FCFF** | ₹320.0 cr | **₹691.3 cr** | **VoltEdge** |
| **Implied Growth ($g = \text{RR}\times\text{ROIC}$)** | **$13.3\%$** *(actual FY25: $11.1\%$)* | $7.0\%$ | **NovaTech** |

*Critical Quality Audit:* Both firms create similar total wealth (₹350 vs. ₹363 cr), **but** look closely at NovaTech's ₹640 cr reinvestment: **78.1% (₹500 cr)** went into low-quality working-capital bloat (+₹260 cr inventory, +₹260 cr unpaid customer bills), while only ₹140 cr (21.9%) bought productive fixed machines! VoltEdge put ₹330 cr into real capacity and generated over **2× the free cash flow**! *(To audit any firm, run the **10-step value-driver check**: NOPAT $\to$ Funding IC $\to$ Operating IC check $\to$ ROIC $\to$ Net CapEx & $\Delta$NWC $\to$ RR & FCFF $\to$ implied vs. actual $g$ $\to$ reinvestment quality audit $\to$ spread $\to$ rupee value created vs. peers!)*

---

# 7.5 Week 7 Excel Lab (`AFA1_Week7_Lab_Data.xlsx`)

The workbook uses 6 clean tabs: 3 input tabs (`NovaTech History`, `Peer Data FY2025`, `Market Data`) and 3 calculation tabs (`Part A Market View`, `Part B Value Drivers`, `Part C Peer Comparison`).
- **Modeling Rules:** **Blue** font = hardcoded input; **Green** = cross-sheet link; **Black** = same-sheet formula; `Balance check` ($\text{Assets} - \text{Liabilities \& Equity}$) must strictly equal **0**; $t = 25\%$; Invested Capital uses same-year **closing balances**; Reinvestment starts FY2022 (needs prior-year NWC).
- **5-Year Trend Takeaway:** Across FY2022–FY2024, NovaTech's steady ROIC ($20.7\text{–}21.0\%$) and disciplined Net CapEx (₹295–375 cr) made implied growth ($11.0\%, 9.4\%, 10.8\%$) accurately predict next-year NOPAT growth ($12.1\%, 10.8\%, 11.1\%$). In FY2025, the sudden ₹500 cr $\Delta\text{NWC}$ spike cut ROIC to $20.0\%$ and FCFF to ₹320 cr—making FY2025's $13.3\%$ implied growth questionable for FY2026! *(Week 8 normalizes this spike to build NovaTech's full 5-year DCF!)*

---

# Quick Exam Cheat Sheet

## Plain-English Word List

| Term | Simple Meaning |
| :--- | :--- |
| **Market Price vs. Intrinsic Value** | Live exchange ticker price (single point) vs. estimated DCF cash-flow worth (valuation range). |
| **Market-Trading Liquidity** | How fast/cheaply shares trade without moving price (different from balance-sheet liquidity!). |
| **Margin of Safety** | Buying well below intrinsic value to cushion forecast error (different from profit margin!). |
| **Market Cap / EPS / P/E** | Share price × shares / Net profit ÷ shares / Rupees paid per ₹1 of annual profit. |
| **Enterprise Value (EV)** | Total takeover cost of a business for *all* funders: $\text{Market Cap} + \text{Total Debt} - \text{Cash}$. |
| **Net Debt** | Total interest-bearing debt minus cash (excludes trade payables!). |
| **Consistency (Matching) Principle** | Match **EV** with pre-interest metrics (`EBITDA, EBIT, FCFF`) and **Equity** with post-interest (`EPS, FCFE`). |
| **CAPM ($r_e$) & Beta ($\beta$)** | Cost of equity $= r_f + \beta(r_m - r_f)$; $\beta$ measures stock sensitivity to broad market swings. |
| **Residual Claimant / Interest Tax Shield** | Shareholders get paid last in bankruptcy (highest risk) / tax saved because loan interest is tax-deductible. |
| **NOPAT / Invested Capital** | Unlevered after-tax operating profit $\text{EBIT}(1-t)$ / total long-term money deployed ($\text{Equity} + \text{Net Debt}$). |
| **ROIC / Economic Spread** | Operating efficiency $\text{NOPAT}/\text{IC}$ (beats ROE!) / $\text{ROIC} - r_{\text{WACC}}$ (must be $>0$ for growth to add value!). |
| **Fundamental Growth Equation** | $g = \text{Reinvestment Rate} \times \text{ROIC}$; links growth, reinvestment, and free cash flow. |
| **PEG Ratio** | $\text{P/E} \div \text{Expected Growth \%}$ — adjusts P/E multiples for different growth rates. |

## How to Answer Typical Subjective Exam Questions

1. **"Why do market price and intrinsic value diverge, and why isn't a low P/E automatically a bargain?"** — Contrast observed price (order matching, sentiment, trading liquidity) vs. estimated intrinsic range (future cash flows), citing 3 divergence causes (info delays, sentiment, quarterly time horizons). Show NovaTech ($9.9\text{x}$ vs. $14.1\text{x}$ peers = $-30\%$ discount) is an **earned** discount due to higher debt, slow inventory turnover, and weak cash conversion (₹600 cr cash vs. ₹810 cr profit).
2. **"Explain the Forward and Reverse EV Bridges and why `Equity Value/EBITDA` is an invalid multiple."** — Forward: $\text{EV} = \text{Market Cap} + \text{Debt} - \text{Cash}$ (NovaTech: $8{,}000 + 2{,}000 - 400 = ₹9{,}600\text{ cr}$; EV/EBITDA $6.0\text{x}$). Reverse: $\text{Equity} = \text{EV} - \text{Net Debt}$ (for DCF). State the Consistency Principle: EBITDA belongs to *all* funders, Equity only to shareholders—show the 2-firm example where `Equity/EBITDA` falsely scores a ₹700 cr-debt firm at $3\text{x}$ vs. an identical debt-free firm at $10\text{x}$!
3. **"Compare the 4 valuation methods and explain how CAPM and liquidation seniority set discount rates."** — Summarize DCF (primary for NovaTech), DDM (utilities), Multiples (peer cross-check; adjust for margins/PEG), and Asset-Based (liquidation floor; misses intangibles/moats). Explain $r = r_f + \text{Risk Premium}$, the seniority ladder (Govt 6% $\to$ FD 6.5% $\to$ Corp Bond 9% $\to$ Equity residual claimant), and CAPM ($r_e = r_f + \beta \cdot \text{ERP}$; Maruti $6\% + 1.5\times 6\% = 15\%$).
4. **"Explain the Profit–Cash Paradox using NovaTech vs. VoltEdge and the Fundamental Growth Equation."** — Show $\text{NOPAT} = \text{Reinvestment} + \text{FCFF}$ and $g = \text{RR} \times \text{ROIC}$. NovaTech grew NOPAT to ₹960 cr (ROIC $20\%$, spread $+7.3\%$), yet FCFF fell $23\%$ to ₹320 cr because ₹640 cr was reinvested—**78% in low-quality NWC bloat**! VoltEdge ($16.5\%$ ROIC, $42.2\%$ RR in productive Net CapEx) generated ₹691 cr FCFF and ₹363 cr total value created.
5. **"Can rapid revenue and profit growth ever destroy shareholder value? Prove it."** — Yes! Growth creates value ONLY when **$\text{ROIC} > r_{\text{WACC}}$** (positive economic spread). Cite the example: ₹3,000 cr Invested Capital at $11\%$ ROIC vs. $12\%$ WACC destroys **−₹30 cr/yr**, and aggressively reinvesting another ₹400 cr destroys an extra **−₹4 cr/yr** despite higher accounting profit! Fix ROIC first or return cash.
