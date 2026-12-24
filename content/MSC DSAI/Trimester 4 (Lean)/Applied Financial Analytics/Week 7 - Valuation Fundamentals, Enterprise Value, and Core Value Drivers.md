> [!info] Lean Exam Briefing
> **The Big Picture:** Week 7 kicks off corporate valuation by asking four linked questions—*what is a company worth versus its share price, who owns that value, which method and discount rate measure it, and what actually drives cash-flow wealth*—using NovaTech Ltd and VoltEdge Ltd to prepare for Week 8's full DCF model.
> **Read Time:** ~7 min | **Full Deep-Dive:** [Open Original Note](<../../Trimester 4/Applied Financial Analytics/Week 7 - Valuation Fundamentals, Enterprise Value, and Core Value Drivers.md>)

# The Big Picture: What This Week Is Really About

Think about how the course has zoomed out. In Part I (Weeks 1–3), you looked backward at financial statements and checked whether reported profits actually turned into cash. In Part II (Weeks 4–6), you looked at individual capital projects and handed yourself a discount rate from outside. **Week 7 launches Part III: Corporate Valuation & Integrated Modelling**—now you are valuing an *entire living, breathing business* from scratch.

Instead of drowning in isolated formulas, picture Week 7 as a detective story told across four sequential questions about **NovaTech Ltd** (a consumer electronics maker listed on the NSE at $₹160$ per share) and its larger rival **VoltEdge Ltd**:

1. **Price or value? (`7.1`):** NovaTech trades $30\%$ cheaper than peers on earnings. Is it a screaming bargain or a trap in disguise?
2. **Whose value? (`7.2`):** Market cap only buys the shareholders' slice. What does it actually cost to take over the *whole* business when lenders are sitting at the table too?
3. **Which tool and what hurdle rate? (`7.3`):** How do you pick between cash-flow models, dividends, peer multiples, and book value—and where does the discount rate come from when nobody hands it to you?
4. **What really drives value? (`7.4`):** NovaTech's profits marched straight upward, yet its free cash flow plunged $23\%$. Where did the money go, and did spending it create wealth or destroy it?

Finally, the lab (`7.5`) wires all four answers into a disciplined, auditable spreadsheet—setting the launchpad for Week 8's full five-year DCF valuation.

---

# 7.1 Intrinsic Value versus Market Price

Every big corporate finance call—buying a stock in investment management, pricing an **Initial Public Offering (IPO)** so you neither leave money on the table nor flop on subscription, or capping a **Mergers and Acquisitions (M&A)** bid before you destroy shareholder wealth—boils down to comparing what you *pay* against what the business is *worth*.

## Two Parallel Worlds: Observed Price vs. Estimated Value

Financial assets live in two worlds at once. **Market price** is the live ticker clearing price produced second by second via electronic order matching on exchanges like the NSE or BSE. You can observe it to the paisa, and it moves on order-flow imbalances (say, a mutual fund dumping shares to cover redemptions), **market-trading liquidity**, headlines, and mood swings. **Intrinsic value**, by contrast, is the business's underlying economic worth based strictly on the future cash flows it can generate, discounted for time and risk. Because the future is uncertain, intrinsic value is never a single magic number—it is a **valuation range**.

That is why, on a day when Maruti Suzuki traded at $₹11{,}397$, three institutional desks calmly published three different targets: Motilal Oswal at $₹14{,}800$, Axis Research at $₹14{,}620$, and ICICI Direct at $₹16{,}150$. Same company, different forward assumptions.

| Dimension | Market Price (Observed) | Intrinsic Value (Estimated) |
| :--- | :--- | :--- |
| **Nature** | Live exchange quote | Derived from cash-flow models |
| **Precision** | Single number at any instant | Range or confidence band |
| **Stability** | Flickers continuously intraday | Moves slowly with fundamentals |
| **Drivers** | Supply/demand, trading liquidity, sentiment | Cash flows, growth, and risk |
| **Motto** | *"Price is what you pay"* | *"Value is what you get"* |

Why do these two axes drift apart? Three everyday forces: **information delays** (news takes time to verify and model), **sentiment swings** (market panic or euphoria whips multiples around independently of factory output), and **time-horizon mismatches** (funds judged every quarter may dump a healthy stock on temporary noise). When market price sits comfortably *below* your intrinsic estimate, that cushion is your **margin of safety**—protection against your own forecasting errors.

> [!warning] Watch Out for Overloaded Terms
> - **Market-trading liquidity vs. Balance-sheet liquidity (Week 1):** Balance-sheet liquidity asks whether a firm can pay near-term bills with cash and current assets. Market-trading liquidity asks how fast you can trade its shares without crashing the price.
> - **Intrinsic value (Week 6 vs. Week 7):** In Week 6 real options, it meant immediate exercise payoff ($\max(V - K, 0)$). From Week 7 onward, it means the fundamental DCF worth of an operating business.
> - **Margin of safety vs. Profit margin:** Profit margin is profit per rupee of sales; margin of safety is the discount below intrinsic value.

## Reading Multiples Without Getting Fooled

From FY2021 to FY2025, NovaTech grew net profit steadily from $₹540\text{ cr}$ to $₹810\text{ cr}$ (a $10.7\%$ CAGR) while posting $ROE$ above $25\%$. At $₹160$ per share across $50\text{ crore}$ shares outstanding, its **Market Capitalisation** is $₹8{,}000\text{ cr}$, **EPS** is $₹16.20$, and its **Price-to-Earnings ($P/E$) ratio** is roughly $9.9\text{x}$—a steep $30\%$ discount to the peer average of $14.1\text{x}$. Apply the peer multiple to NovaTech's earnings and you get a peer-implied price of roughly $₹228$ ($₹68$, or over $42\%$, above the live quote).

Pause right there. **A low $P/E$ is a smoke alarm, not an automatic bargain.** Every cheap stock is either *genuine mispricing* (good cash flows temporarily out of favor) or a *justified risk trap*. Checking Week 1–2 diagnostics reveals NovaTech's $30\%$ discount is **earned**: it carries higher debt than peers (boosting $ROE$ but adding repayment risk), turns inventory over more slowly (cash stuck in unsold stock), and only converted about $₹600\text{ cr}$ of its $₹810\text{ cr}$ paper profit into operating cash flow.

That leads to the **Three-Tiered Valuation Framework** analysts use so they never anchor blindly on one number: **Tier 1** is the observed market price ($₹160$), **Tier 2** is relative peer valuation ($₹228$—useful, but circular if the whole sector is overpriced), and **Tier 3** is independent intrinsic value (DCF) grounded in standalone cash flows.

---

# 7.2 Enterprise Value and Equity Value

Once you finish checking NovaTech's share price, a sharper headache shows up: *Market Capitalisation only buys the shareholders' seat.* Almost every real company is funded by both equity *and* debt, and lenders hold a **prior legal claim**—interest and principal get paid before shareholders see a rupee.

Imagine two firms, both with $₹8{,}000\text{ cr}$ in Market Cap. Firm A has zero debt and zero cash. NovaTech has $₹2{,}000\text{ cr}$ in interest-bearing borrowings and $₹400\text{ cr}$ in cash. If you buy $100\%$ of NovaTech's shares, the debt does not vanish—you inherit it—while the unrestricted cash immediately offsets part of what you owe. That total economic takeover tag for the core operating business (all capital providers combined) is **Enterprise Value ($EV$)**.

## The Forward and Reverse EV Bridge

$$
\text{EV} = \text{Market Cap} + \text{Total Debt} - \text{Cash} = \text{Market Cap} + \text{Net Debt}
$$

In plain English, this just says: *to buy the whole operating machine, pay off the shareholders, take on the lenders' IOUs, and pocket the spare cash sitting in the till.*

Because the bridge is an identity, analysts walk it both ways:
- **Forward Bridge (Market Cap $\to$ EV):** Start with live stock prices to compute operating multiples like $EV/\text{EBITDA}$. For NovaTech, $₹8{,}000\text{ cr} + ₹2{,}000\text{ cr} - ₹400\text{ cr} = ₹9{,}600\text{ cr}$ ($83\%$ equity, $17\%$ net debt). With $\text{EBITDA}$ of $₹1{,}600\text{ cr}$, $EV/\text{EBITDA} = 6.0\text{x}$.
- **Reverse Bridge (EV $\to$ Equity Value $\to$ Share Price):** Start with a firm-level DCF estimate of $EV$ (Week 8), subtract Net Debt, and divide by shares outstanding to get your target share price.

Notice that if a cash-rich company holds more cash than debt, Net Debt turns *negative* and $EV < \text{Market Cap}$. Also keep two real-world caveats in mind: always use live *market* value for equity (never historical book value; book debt is a standard proxy when bonds trade near par), and in more complex capital structures, **preferred stock** and **minority / non-controlling interest** get added to $EV$ alongside debt.

## The Golden Rule: Match Numerator and Denominator

The **Valuation Consistency (Matching) Principle** is one of the highest-yield exam rules in corporate finance. Trace the income-statement waterfall and draw a line right through interest expense:

```mermaid
flowchart LR
    A["Revenue"] --> B["EBITDA / EBIT (Pre-Interest)"]
    B --> C["Pay Interest & Taxes"]
    C --> D["Net Profit / EPS (Post-Interest)"]
    B -. "Pair with EV & FCFF" .-> E["All Capital Providers"]
    D -. "Pair with Equity Value & FCFE" .-> F["Shareholders Only"]
```

Everything *above* the interest line belongs to **all funders** (`EV`, `Revenue`, `EBITDA`, `EBIT`, `FCFF`). Everything *below* belongs strictly to **shareholders** (`Equity Value`, `Price`, `Net Profit`, `EPS`, `Book Equity`, `FCFE`). Mixing them breaks comparisons:

| Ratio | Numerator Claims | Denominator Claims | Valid? | Why It Matters |
| :--- | :--- | :--- | :---: | :--- |
| $EV/\text{EBITDA}$ | All funders | All funders | **Yes** | Capital-structure-neutral operating view |
| $EV/\text{EBIT}$ | All funders | All funders | **Yes** | Capital-structure-neutral after depreciation |
| $P/\text{EPS}$ | Shareholders | Shareholders | **Yes** | Consistent equity earnings multiple |
| $EV/\text{EPS}$ | All funders | Shareholders | **No** | Counts debt on top, ignores lenders below |
| $\text{Equity Value}/\text{EBITDA}$ | Shareholders | All funders | **No** | Makes leveraged firms look falsely cheap |

Picture two identical $₹1{,}000\text{ cr}$ businesses each making $₹100\text{ cr}$ $\text{EBITDA}$ ($EV/\text{EBITDA} = 10\text{x}$). One is debt-free (Equity $= ₹1{,}000\text{ cr}$); the other carries $₹700\text{ cr}$ of debt (Equity $= ₹300\text{ cr}$). The invalid ratio $\text{Equity Value}/\text{EBITDA}$ scores them at $10.0\text{x}$ versus $3.0\text{x}$—making the indebted twin look $70\%$ cheaper for the exact same total price!

## Balance-Sheet Boundaries and M&A Reality

Two accounting details keep your $EV$ clean:
1. **Debt scope:** Include *only* interest-bearing financial borrowings (short-term and long-term). Exclude **trade payables** and other non-interest-bearing operating liabilities—that supplier credit is already netted inside working capital.
2. **Cash scope:** In theory, subtract only surplus non-operating cash, leaving minimum operational cash needed to keep the lights on. When financial statements do not split the two (as in the Week 7 lab), analysts deduct total reported cash and cash equivalents.

In real M&A deals, buyers either pay an $EV$-linked price on a **debt-free, cash-free** basis (seller clears the loans out of proceeds) or pay Equity Value and take over the debt (**direct debt assumption**). Either way, the true cheque equals $EV$—budgeting only NovaTech's $₹8{,}000\text{ cr}$ Market Cap would leave you $₹1{,}600\text{ cr}$ short.

---

# 7.3 Overview of Valuation Approaches and the Discount Rate

On the very same day, NovaTech can show three completely different per-share numbers: **$₹64$ book value**, **$₹160$ market price**, and **$₹228$ peer-implied value**. That $>3\text{x}$ gap is not a math error—it reflects *historical cost* (backward-looking accounting equity), *live exchange price*, and *forward-looking relative expectations*.

## Four Valuation Families (and When to Use Each)

| Method | Core Inputs | Best For | Biggest Weakness |
| :--- | :--- | :--- | :--- |
| **DCF** | Projected $FCFF$ / $FCFE$ & discount rate | Predictable cash-flow generators | Very sensitive to terminal growth & discount-rate errors |
| **DDM** | Historical & expected dividends | Utilities/financials with steady payouts | Breaks when firms retain earnings or shift payout policy |
| **Relative Multiples** | Live peer ratios ($P/E$, $EV/\text{EBITDA}$, $P/S$) | Sectors with dense listed peers | Imports sector-wide bubbles or panics |
| **Asset-Based** | Balance-sheet book or liquidation value | Holding firms, asset-heavy or distressed exits | Ignores brands, IP, **intangibles**, and **competitive moats** |

Professionals **triangulate** rather than bet on a single lens, following a quick four-step decision tree: can you forecast 5–10 years of cash flows reliably? Make **DCF** primary. Are there good listed peers? Cross-check with **multiples**. Stable dividends? Add **DDM**. Distressed or asset-heavy? Set a floor with **asset-based valuation**. For NovaTech, DCF is the primary engine and peer multiples are the market sanity check. (If a DCF hypothetically lands at $₹200$, then $₹160$ looks undervalued with a $20\%$ margin of safety, while the peer-implied $₹228$ hints the sector itself may be running hot.)

> [!note] Adjusting Peer Multiples in Practice
> Never apply a raw sector average blindly. In the Maruti Suzuki $P/S$ exercise, Tata Motors ($3.0\text{x}$), Hyundai ($5.0\text{x}$), and M&M ($5.0\text{x}$) yield an illustrative $4.0\text{x}$ benchmark—implying $₹60{,}000\text{ cr}$ vs. $₹50{,}000\text{ cr}$ ($+20\%$ upside). Yet if Maruti earns a $20\%$ profit margin against a peer's $10\%$, each rupee of Maruti's sales creates twice the profit and justifies a higher $P/S$ multiple. Analysts match close operational peers, adjust for margin/leverage gaps, and use growth-normalized metrics like the **$PEG$ ratio** ($P/E$ divided by expected annual earnings growth rate).

## The Universal Present-Value Engine

Intrinsic models—DCF, DDM, and even bonds—all run on the exact same **Time Value of Money** engine:

$$
\text{PV} = \sum_{t=1}^{N} \frac{CF_t}{(1 + r)^t}
$$

In plain English, this just says: *a rupee arriving later is worth less than a rupee today, so shrink every future cash flow back to the present using the return investors demand for waiting and taking risk.*

Two crisp takeaways jump out of the worked examples:
- **Compounding compresses distant cash fast:** $₹100$ a year for 5 years adds up to $₹500$ in nominal cash, yet at a $12.7\%$ discount rate its present value today is only about $₹354$. Tiny tweaks to $r$ swing long-term valuations dramatically.
- **Bond prices move opposite to market rates:** For a 3-year, $10\%$ coupon bond ($₹1{,}000$ face value), the *numerator* ($₹100$ coupons + principal) is locked by contract, while the *denominator* uses the *live market yield* $r$. When market rates rise above $10\%$, the bond must sell below $₹1{,}000$ to stay competitive.

## Building the Discount Rate: Risk Ladder, CAPM, and WACC

In Part II someone handed you $r$; now you build it from the ground up: **required return = risk-free rate ($r_f$) + risk premium**.

Central banks—like the RBI through its **repo rate** in India, or the Federal Reserve in the US—anchor $r_f$ (proxied empirically by 10-year sovereign government bond yields), cutting rates in recessions and raising them to fight inflation. On top of $r_f$, the risk premium climbs according to **liquidation seniority** and **credit risk**: government bonds sit at the bottom (near-zero default risk, e.g., $6.0\%$), followed by bank FDs ($6.5\%$), then corporate bonds ($9.0\%$). **Equity sits at the very top** because shareholders are **residual claimants**: if a company goes bankrupt with $₹100\text{ cr}$ of assets against $₹40\text{ cr}$ bank loans and $₹40\text{ cr}$ employee/vendor claims, only $₹20\text{ cr}$ is left for shareholders who put in $₹50\text{ cr}$.

While Cost of Debt ($k_d$) comes straight from loan agreements or bond yields, **Cost of Equity ($r_e$)** is estimated with the **Capital Asset Pricing Model (CAPM)**:

$$
r_e = r_f + \beta \cdot (r_m - r_f)
$$

In plain English, this just says: *start with the safe government bond yield, then add a reward for owning stocks—scaled up or down by how wildly this particular stock swings compared to the overall market.*

Here $(r_m - r_f)$ is the **Equity Risk Premium ($ERP$)** (e.g., Nifty 50 historical return minus the 10-year G-sec yield), and **beta ($\beta$)** is the stock's systematic market sensitivity (empirically the regression slope of stock returns against market returns: $\beta = 1$ moves with the market, $\beta > 1$ amplifies swings). Using Maruti Suzuki with $r_f = 6\%$, $r_m = 12\%$, and illustrative $\beta = 1.5$ gives $r_e = 6\% + 1.5(6\%) = 15\%$.

By Section 7.2's Consistency Principle, discounting firm-wide $FCFF$ requires the **Weighted Average Cost of Capital ($r_{\text{WACC}}$)**—a market-value blend of $r_e$ and **after-tax Cost of Debt** $k_d(1 - t)$, reflecting the **interest tax shield** (at a $25\%$ tax rate, paying $₹100$ of deductible interest saves $₹25$ in taxes, costing only $₹75$ net). Week 7 hands you $r_{\text{WACC}}$ as given ($12.7\%$ for NovaTech, $11.5\%$ for lower-leverage VoltEdge); Week 8 derives it step by step. Remember never to confuse **required market return** ($r_e$, $k_d$, $r_{\text{WACC}}$—what investors *demand*) with **accounting operating return** ($ROIC$, $ROE$—what the business *earns*).

---

# 7.4 Core Value Drivers: Growth, ROIC, Reinvestment, and Free Cash Flow

Now comes the mystery that makes Week 7 click. Between FY2022 and FY2025, NovaTech's after-tax operating profit (**NOPAT**) climbed every single year: $₹696 \to ₹780 \to ₹864 \to ₹960\text{ cr}$. Yet over that same stretch, its **Free Cash Flow to the Firm ($FCFF$)** went from $₹326\text{ cr}$ up to $₹430\text{ cr}$ and then *plunged $23\%$* to $₹320\text{ cr}$ in FY2025.

How can a business hit record profits and leak cash? Because **profit doesn't vanish—it gets reinvested**: $\text{NOPAT} = \text{Reinvestment} + \text{FCFF}$. In FY2025, $₹640\text{ cr}$ of NovaTech's $₹960\text{ cr}$ operating profit went back into the business, leaving just $₹320\text{ cr}$ free. To judge whether keeping that $₹640\text{ cr}$ was brilliant or reckless, you need three tools: `NOPAT`, `Invested Capital`, and `ROIC`.

## Measuring Pure Operating Efficiency: NOPAT, Invested Capital, and ROIC

- **NOPAT** $= \text{EBIT} \times (1 - t)$ isolates operating profit after tax, *independent of debt*, belonging to all capital providers.
- **Invested Capital** is the total long-term funding actively deployed in operations. By the accounting identity, it reconciles two identical ways: the **Funding View** ($\text{Book Equity} + \text{Total Debt} - \text{Cash}$, echoing $EV$'s structure with book equity instead of market cap) and the **Operating View** ($\text{Net Fixed Assets} + \text{NWC} - \text{Other Non-Current Liabilities}$). Here **Net Working Capital ($NWC$)** excludes cash and short-term debt so nothing gets double-counted.
- **ROIC** $= \text{NOPAT} / \text{Invested Capital}$ measures after-tax operating profit per rupee of capital deployed. Unlike $ROE$—which management can juice by borrowing cash to buy back shares and shrink equity—$ROIC$ puts both debt and equity in the denominator, exposing pure operating muscle.

> [!warning] Four Meanings of "Capital"
> In exams, never blur these four terms: **equity book capital** (shareholders' equity), **working capital / $NWC$** (short-term operating cash tied up in inventory and receivables minus payables), **$\text{CapEx}$** (annual spending on long-lived fixed assets), and **Invested Capital** (total long-term operating funding from equity and net debt).

## Reinvestment and the Fundamental Growth Engine

Businesses reinvest through two channels: **Net $\text{CapEx}$** ($\text{CapEx} - \text{D\&A}$, i.e., new capacity above routine wear-and-tear) and **$\Delta\text{NWC}$** (extra cash locked in inventory and uncollected receivables). Dividing total reinvestment by `NOPAT` gives the **Reinvestment Rate ($RR$)**, which links directly to sustainable operating profit growth $g$:

$$
g = \text{RR} \times \text{ROIC}
\qquad \text{and} \qquad
\text{FCFF} = \text{NOPAT}\left(1 - \frac{g}{\text{ROIC}}\right)
$$

In plain English, this just says: *growth is not free—the faster you grow, the more cash you must plow back in, though a higher $ROIC$ lets you buy that same growth for far fewer rupees.*

Applying this to **NovaTech FY2025** solves the profit–cash paradox instantly: `NOPAT` is $₹960\text{ cr}$ and Invested Capital is $₹4{,}800\text{ cr}$ under *both* views, giving a strong $ROIC$ of $20.0\%$. Total reinvestment hit $₹640\text{ cr}$ ($66.7\%$ $RR$), leaving $₹320\text{ cr}$ $FCFF$ and implying $g = 13.3\%$ (close to actual $11.1\%$ NOPAT growth). **Here is the red flag the audit uncovers:** of that $₹640\text{ cr}$, **$₹500\text{ cr}$ ($78.1\%$) was soaked up by $\Delta\text{NWC}$** ($+₹260\text{ cr}$ inventory, $+₹260\text{ cr}$ receivables), while only **$₹140\text{ cr}$ ($21.9\%$) built productive Net $\text{CapEx}$**. That is low-quality working-capital bloat, not factory expansion.

## The Value Creation Test: Growth Is Only Good Above $r_{\text{WACC}}$

The most important takeaway in Week 7 is brutally simple: **growth creates value only when $\text{ROIC} > r_{\text{WACC}}$.**

$$
\text{Value Created} = (\text{ROIC} - r_{\text{WACC}}) \times \text{Invested Capital}
$$

In plain English, this just says: *take the extra percent the business earns above what funders demand—the Economic Spread—and multiply it by every rupee tied up in the company.*

- **Positive spread ($\text{ROIC} > r_{\text{WACC}}$):** Value-creating growth—equivalent to positive-$NPV$ investing. Reinvest aggressively.
- **Zero spread ($\text{ROIC} = r_{\text{WACC}}$):** Value-neutral—getting bigger creates zero net wealth.
- **Negative spread ($\text{ROIC} < r_{\text{WACC}}$):** **Value-destroying growth.** Growing faster just burns money faster (e.g., an $11\%$ $ROIC$ firm facing a $12\%$ $r_{\text{WACC}}$ destroys $₹30\text{ cr/yr}$ on a $₹3{,}000\text{ cr}$ base and $₹4\text{ cr/yr}$ more on a $₹400\text{ cr}$ expansion).

## Two Winning Paths: NovaTech vs. VoltEdge (FY2025)

Comparing both peers shows there is more than one way to create roughly $₹350\text{–}363\text{ cr}$ of economic value:

| Metric (FY2025) | NovaTech | VoltEdge | Takeaway |
| :--- | :---: | :---: | :--- |
| **NOPAT** | $₹960\text{ cr}$ | $₹1{,}196\text{ cr}$ | Larger operating scale at VoltEdge |
| **ROIC vs. $r_{\text{WACC}}$** | $20.0\%$ vs. $12.7\%$ | $16.5\%$ vs. $11.5\%$ | NovaTech earns wider spread ($+7.3\%$ vs. $+5.0\%$) |
| **Rupee Value Created** | $₹350.4\text{ cr}$ | $₹363.4\text{ cr}$ | VoltEdge edges ahead on larger capital base |
| **Reinvestment Rate** | $66.7\%$ | $42.2\%$ | NovaTech keeps far more profit |
| **Implied Growth ($g$)** | $13.3\%$ | $7.0\%$ | Aggressive growth vs. steady maturity |
| **FCFF** | $₹320\text{ cr}$ | $₹691\text{ cr}$ | VoltEdge produces $>2\text{x}$ more free cash |

NovaTech runs an **aggressive-growth** strategy (higher $ROIC$ and spread, tempered by its FY2025 working-capital spike), while VoltEdge runs a **mature cash-generator** strategy (lower leverage and $r_{\text{WACC}}$, heavier productive Net $\text{CapEx}$ of $₹330\text{ cr}$, and more than double the free cash flow).

*(For exam write-ups, this whole analysis compresses into a clean **10-step workflow**: compute NOPAT $\to$ Invested Capital (Funding) $\to$ verify (Operating) $\to$ $ROIC$ $\to$ split reinvestment into Net CapEx & $\Delta\text{NWC}$ $\to$ compute $RR$ & $FCFF$ $\to$ cross-check implied vs. actual $g$ $\to$ audit reinvestment quality $\to$ test Economic Spread vs. $r_{\text{WACC}}$ $\to$ compute rupee value created and compare peers.)*

---

# 7.5 Experiential Learning Lab: Putting It All Together

The Week 7 Excel lab (`AFA1_Week7_Lab_Data.xlsx`) shows how institutional models stay trustworthy by separating raw inputs from calculation sheets across **six tabs**: three input tabs (`NovaTech History`, `Peer Data FY2025`, `Market Data`) and three analysis tabs (`Part A Market View`, `Part B Value Drivers`, `Part C Peer Comparison`).

Every cell follows strict visual coding—**blue** for hardcoded inputs, **green** for cross-sheet links, **black** for same-sheet formulas, blue-shaded rows as worked pattern examples—backed by a mandatory balance-sheet check (`Total Assets − Total Equity & Liabilities = 0`) in every single year. Six standardized rules keep things apple-to-apple: a flat $25\%$ tax rate, Total Debt restricted to short- and long-term borrowings, closing-balance Invested Capital matched to the same year's NOPAT, $NWC$ excluding cash and short-term debt, reinvestment starting in FY2022 (since FY2021 $\Delta\text{NWC}$ would need FY2020 data), and given $r_{\text{WACC}}$ ($12.7\%$ / $11.5\%$).

**What the lab proved:**
- **Dual-view reconciliation passed cleanly:** Funding View and Operating View matched to the rupee for both NovaTech ($₹4{,}800\text{ cr}$) and VoltEdge ($₹7{,}242\text{ cr}$).
- **Growth formula works in real life—until quality slips:** From FY2022 to FY2024, NovaTech's year-$t$ implied growth tracked next year's actual NOPAT growth tightly ($11.0\% \to 12.1\%$, $9.4\% \to 10.8\%$, $10.8\% \to 11.1\%$) on disciplined Net $\text{CapEx}$ ($₹295\text{–}375\text{ cr}$) and steady $ROIC$ ($20.7\%\text{–}21.0\%$). In FY2025, Net $\text{CapEx}$ shrank to $₹140\text{ cr}$ while $\Delta\text{NWC}$ exploded to $+₹500\text{ cr}$, dragging $ROIC$ to $20.0\%$ and $FCFF$ to $₹320\text{ cr}$—raising real doubt about whether the $13.3\%$ implied growth will hold in FY2026.

> [!summary] Handoff to Week 8 DCF
> Week 7 leaves you with all four pillars ready to plug in: an *earned* $30\%$ peer discount ($₹160$ vs. $₹228$), a clean $EV$ bridge ($₹9{,}600\text{ cr}$, $6.0\text{x}$ $EV/\text{EBITDA}$), DCF chosen as the primary method discounted at $r_{\text{WACC}}$, and a full value-driver audit flagging FY2025's NWC anomaly—which **Week 8** normalizes into an explicit 5-year DCF, CAPM-derived $WACC$, Terminal Value, and target share price.

---

# Exam Cheat Sheet: Key Points to Write

## Key Terms & Plain-English Meanings

| Term / Acronym | Plain-English Meaning |
| :--- | :--- |
| **Market Price vs. Intrinsic Value** | Live exchange quote (single number, noisy) vs. discounted future cash-flow worth (estimated range). |
| **Margin of Safety** | Discount between estimated intrinsic value and live market price; buffers forecast error. |
| **Enterprise Value ($EV$)** | Total takeover value of the operating business for *all* funders: $\text{Market Cap} + \text{Total Debt} - \text{Cash}$. |
| **Net Debt** | Total interest-bearing debt minus cash; can be negative for cash-rich firms ($EV < \text{Market Cap}$). |
| **Consistency Principle** | Pair `EV` with pre-interest metrics (`EBITDA`, `EBIT`, `FCFF`); pair Equity Value with post-interest (`EPS`, `Net Profit`, `FCFE`). |
| **Triangulation** | Cross-checking at least two valuation methods (e.g., DCF + peer multiples) rather than trusting one. |
| **$PEG$ Ratio** | $P/E$ divided by expected annual earnings growth rate; adjusts valuation multiples for growth differences. |
| **CAPM & Beta ($\beta$)** | Prices Cost of Equity ($r_e$) from $r_f$, the Equity Risk Premium, and market sensitivity $\beta$ (OLS slope). |
| **$r_{\text{WACC}}$ & Tax Shield** | Market-value blend of $r_e$ and after-tax debt cost $k_d(1-t)$; interest deductibility lowers effective debt cost. |
| **NOPAT** | Unlevered after-tax operating profit ($\text{EBIT}(1-t)$) available to all capital providers. |
| **Invested Capital** | Total long-term operating funding: Book Equity + Net Debt (Funding) = Net Fixed Assets + $NWC$ − Other NC Liabilities (Operating). |
| **ROIC** | $\text{NOPAT} / \text{Invested Capital}$; pure operating efficiency immune to leverage games (unlike $ROE$). |
| **Economic Spread** | $\text{ROIC} - r_{\text{WACC}}$; positive creates wealth, zero is neutral, negative destroys value. |

## If Asked in the Exam

- **"Why is a low $P/E$ stock not automatically undervalued?"** — Distinguish *genuine mispricing* from a *justified risk trap*. Illustrate with NovaTech ($9.9\text{x}$ vs. $14.1\text{x}$ peers): high profit growth and $ROE > 25\%$ mask high leverage, slow inventory turnover, and weak cash conversion ($₹600\text{ cr}$ OCF vs. $₹810\text{ cr}$ profit). Mention the Three-Tiered Framework and why peer multiples risk circularity.
- **"Explain the EV Bridge and the Consistency Principle."** — Walk through Forward (Market Cap $\to$ EV for multiples) and Reverse (DCF EV $\to$ target share price) bridges, explain adding debt (prior claim) and subtracting cash (offsets debt), exclude trade payables, and show why $\text{Equity Value}/\text{EBITDA}$ makes leveraged firms look falsely cheap.
- **"Compare the four valuation methods and explain how to pick one."** — Contrast DCF, DDM, Relative Multiples, and Asset-Based valuation using inputs, best use case, and failure mode (terminal sensitivity, payout shifts, sector bubbles, ignored intangibles/moats). Outline the 4-step selection tree and note why triangulation beats single-model reliance.
- **"How is the discount rate built from capital markets?"** — Decompose $r = r_f + \text{Risk Premium}$, explain central bank repo rate anchoring $r_f$ (10-year G-sec proxy), rank securities by liquidation seniority (govt bonds → FDs → corporate bonds → residual-claimant equity), derive $r_e$ via CAPM, and link $r_{\text{WACC}}$ + interest tax shield to firm-wide $FCFF$.
- **"Solve the Profit–Cash Paradox using Value Drivers."** — Cite $\text{NOPAT} = \text{Reinvestment} + \text{FCFF}$, define $ROIC$, explain $g = RR \times ROIC$ and $\text{FCFF} = \text{NOPAT}(1 - g/ROIC)$, audit Net $\text{CapEx}$ vs. $\Delta\text{NWC}$ quality (NovaTech's $78\%$ working-capital spike), and apply the Value Creation Test comparing $\text{ROIC}$ against $r_{\text{WACC}}$ (plus NovaTech vs. VoltEdge contrast).

## Common Traps to Avoid

- **Equating Market Cap with takeover cost or Book Value with fair value:** Ignoring Net Debt leaves acquisition shortfalls (e.g., $₹1{,}600\text{ cr}$ on NovaTech), and historical book equity ignores intangibles and future cash generation.
- **Including trade payables in Debt or cash/ST debt in $NWC$:** Trade payables are interest-free operating credit already netted in $NWC$; putting cash or short-term debt into $NWC$ double-counts Net Debt.
- **Confusing overloaded terms:** Keep *market-trading vs. balance-sheet liquidity*, *Week 6 vs. Week 7 intrinsic value*, *margin of safety vs. profit margin*, and *required market return ($r_{\text{WACC}}$) vs. accounting return ($ROIC$, $ROE$)* cleanly separated.
- **Assuming model agreement proves accuracy (or that all growth is good):** In a sector bubble, DCF optimism and inflated peer multiples can agree on the wrong price—and rapid growth with $\text{ROIC} < r_{\text{WACC}}$ actively destroys wealth.
