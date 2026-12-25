> [!info] Beginner-Friendly Lean Notes
> **What This Week Answers:** When one formula says a company's share is worth ₹224 but the stock market sells it for ₹160, how do we cross-check that gap using real cash payouts (dividends) and competitor prices—and tell a genuine bargain apart from a hidden trap?
> **Read Time:** ~10 min | **Full Detailed Notes:** [Open Original Note](<../../Trimester 4/Applied Financial Analytics/Week 9 - Relative Valuation and Dividend Discount Models.md>)
> *(Currency key: **₹** = Indian Rupees; 1 lakh = 100,000; 1 crore = 100 lakh = 10 million.)*

# The Big Picture: Never Trust Just One Price Tag

In Week 8, our cash-flow formula (**DCF** — Discounted Cash Flow, adding up all future cash translated into today's rupees) said **NovaTech Ltd** is worth **₹224 per share**. Yet on India's **NSE** (National Stock Exchange), investors are only willing to pay **₹160 per share**—a ₹64 gap!

Who is right—our spreadsheet or the stock market? Professional analysts never bet on one formula alone. Instead, they **triangulate** (cross-check value from several independent angles). Week 9 builds two fresh lenses alongside DCF:
- **Cash Paid Straight to Owners (`9.1–9.2`):** Valuing a share purely from expected **dividends** (cash profits paid out to shareholders) and checking whether those payouts are actually affordable.
- **What Competitors Sell For (`9.3–9.5`):** Comparing NovaTech against similar companies using **valuation multiples** (ratios like price per rupee of profit or sales) across public stocks and private takeover deals.
- **Putting It Together (`9.6–9.7`):** Combining all methods into a target range, checking for hidden traps, and building it in Excel.

---

# 9.1 Three Ways to Value a Business, Cost of Equity & Single-Stage DDM

Every corporate valuation belongs to one of **three pillars**:
1. **Intrinsic Valuation (Cash Flow):** Estimates **intrinsic value** (fundamental worth based on future cash the business will generate, ignoring today's stock-market mood). Splits into **DCF** (discounting *potential* cash: **$FCFF$** [Free Cash Flow to the Firm — cash for all lenders + owners] or **$FCFE$** [Free Cash Flow to Equity — leftover cash strictly for owners after debt payments]) and **DDM** (Dividend Discount Model — discounting only cash *actually paid out* as dividends).
2. **Relative Valuation (Comparables):** Estimates worth by checking the **market value** (live trading price set by buyers and sellers) of similar peer companies relative to their sales, profit, or assets.
3. **Liquidation Valuation (Asset-Based):** Used only when a firm is failing and no longer a **going concern** (a business expected to keep running). Value = auction value of physical assets minus all **liabilities** (debts and unpaid bills).

> [!note] Three Different "Values" — Never Mix Them Up!
> - **Market Value:** Today's live stock-exchange price (NovaTech = ₹160).
> - **Intrinsic Value:** What our cash-flow model estimates the business is truly worth (Week 8 DCF = ₹224).
> - **Book Value:** Old accounting net worth sitting on the Balance Sheet ($\text{Total Assets} - \text{Total Liabilities}$).

## Matching the Cash Flow to the Right Discount Rate (and CAPM)

Golden rule: **match the cash flow to the exact group of investors who own it!**
- **$FCFF$** belongs to *everyone* (lenders + owners) $\to$ discount at **$WACC$** (Weighted Average Cost of Capital — blended return required by lenders and owners) $\to$ gives **Enterprise Value ($EV$)** (total value of the core business). To get **Equity Value** (what common shareholders own), remove lender claims and add back free cash:
  $$
  \text{Equity Value} = \text{EV} - \text{Total Debt} - \text{Preferred Equity} + \text{Cash}
  $$
  *(**Preferred Equity** = special shares paid a fixed dividend ahead of regular owners.)*
- **$FCFE$ or Dividends** belong *only to common shareholders* $\to$ discount directly at the **Cost of Equity ($k_e$)** (minimum yearly return shareholders demand for the stock's risk).

**Why is $k_e$ always higher than bank loan or government bond rates?** Because of the **payment waterfall** (legal payout line): employees, suppliers, taxes, bank interest, and preferred owners all get paid *first*. Regular shareholders are **residual claimants** (last in line—they absorb every profit drop!). We calculate $k_e$ using **CAPM** (Capital Asset Pricing Model):

$$
k_e = R_f + \beta \cdot (R_m - R_f) = R_f + \beta \cdot \text{ERP}
$$

- **$R_f$** (Risk-Free Rate): Safe government bond yield (e.g., $6\%$).
- **$\text{ERP} = R_m - R_f$** (Equity Risk Premium): Extra return investors demand for holding risky stocks (like the Nifty 50 at $R_m = 12\%$) instead of safe bonds ($\text{ERP} = 6\%$).
- **$\beta$** (Beta): How wildly the stock swings compared to the market ($\beta = 1.0$ moves 1-for-1; $\beta < 1.0$ is calmer; $\beta > 1.0$ swings harder).
- *Reliance vs. Nifty 50 Example:* Across a 10-day sample, Reliance moved roughly **$1.60\times$** as much as Nifty 50 each day (long-run $\beta \approx 1.5$). With $R_f = 6\%$ and $\text{ERP} = 6\%$, Reliance's $k_e = 6\% + 1.5(6\%) = \mathbf{15\%}$.

## The General Dividend Discount Model (DDM)

If you hold a stock for $N$ years, you collect yearly dividends ($D_1, \dots, D_N$) plus the resale price ($P_N$) at the end:

$$
P_0 = \sum_{t=1}^{N} \frac{D_t}{(1 + k_e)^t} + \frac{P_N}{(1 + k_e)^N}
$$

Always start at **$D_1$** (next year's dividend), NOT $D_0$ (the dividend just paid—stocks trade **ex-dividend**, meaning the old owner already pocketed $D_0$).
- *The Catch (ITC 3-Year Example):* Holding ITC for 3 years at $k_e = 12\%$ with $D_1 = ₹15, D_2 = ₹16, D_3 = ₹17$ and resale price $P_3 = ₹459$ gives $P_0 = ₹13.39 + ₹12.76 + ₹338.81 = \mathbf{₹365}$. Problem: **$89.5\%$ (~90%) of that value comes purely from guessing $P_3$!** (Same in a 2-year USD 100 stock example with $D_0 = \text{USD } 5$: guessing $P_2 = \text{USD } 120$ gives USD 105.40—95% dependent on the resale guess!)

## Sustainable Growth ($g$) & the Gordon Growth Model

To escape guessing resale prices, imagine holding the stock forever. A **preferred share** paying fixed $D$ forever is simply $P_{\text{pref}} = D / k_p$ (e.g., $\text{USD } 5 / 8\% = \text{USD } 62.50$). Common shares *grow* because companies keep part of their profit and reinvest it at their **$ROE$** (Return on Equity = Net Profit / Shareholders' Equity):

$$
g = b \times \text{ROE} = (1 - \text{Payout Ratio}) \times \text{ROE}
$$

Here **$b$** is the **retention (plowback) ratio** (fraction of net profit kept inside the business). *(Don't mix up equity retention $b$ [share of Net Profit] with Week 7's firm reinvestment rate [share of after-tax operating profit reinvested at $ROIC$]!)*
- *Quick intuition:* Start with ₹100 equity, earn $20\%$ $ROE$ (₹20 profit), pay out $50\%$ (₹10), retain $50\%$ (₹10). Next year equity is ₹110 $\to$ profit is ₹22 $\to$ dividend is ₹11 (**$+10\%$ growth** $= 0.50 \times 20\%$).

If dividends grow at a steady rate $g$ forever (where $g < k_e$), the infinite sum collapses into the **Gordon Growth Model**:

$$
P_0 = \frac{D_1}{k_e - g} = \frac{D_0(1 + g)}{k_e - g}, \qquad \text{which rearranges to } k_e = \underbrace{\frac{D_1}{P_0}}_{\text{Dividend Yield}} + \underbrace{g}_{\text{Capital Gain Yield}}
$$

*(In the USD 100 stock example, switching to perpetual $g = 7\%$—like long-run Indian car demand where only 10–20% of households own cars vs. 80–90% in the US—gives $P_0 = 5.35 / (0.12 - 0.07) = \mathbf{\text{USD } 107}$ with no resale guess!)*

> [!warning] Two Classic Gordon Growth Traps
> 1. **Using $D_0$ instead of $D_1$:** Always step the latest dividend forward by $(1+g)$ first!
> 2. **Breaking $g < k_e$:** If $g$ approaches $k_e$, the denominator shrinks toward zero and price explodes to infinity; if $g > k_e$, the formula spits out a nonsensical negative share price!

**NovaTech Gordon Growth Check** ($EPS_0 = ₹16.20$, $D_0 = ₹10.20$ [63% payout, $b = 37\%$], $ROE = 25.3\%$, $k_e = 14\%$):
1. *Base:* $g = 0.37 \times 25.3\% = \mathbf{9.4\%}$, $D_1 = 10.20 \times 1.094 = ₹11.16 \implies P_0 = 11.16 / (0.14 - 0.094) = \mathbf{₹243}$ (looks cheap vs. ₹160!).
2. *Tiny Growth Drop:* Drop $g$ from $9.4\% \to 8.0\% \implies P_0$ plunges by ₹59 (nearly 25%!) to **₹184**.
3. *Payout Hike Surprise:* Raise payout from $63\% \to 70\%$ ($D_0' = ₹11.34$, $b' = 30\%$) $\implies g'$ drops to $7.6\%$, and **$P_0$ FALLS from ₹243 to ₹191!** Why? Because NovaTech earns **$25.3\%$ inside the business vs. only $14\%$ outside ($ROE > k_e$)**—paying out more cash early actually destroys owner wealth!

---

# 9.2 Multi-Stage DDM & When Dividends Lie (Pivot to FCFE)

Can NovaTech really grow at $9.4\%$ *forever* when the whole economy grows around $5\%$? No—eventually it would swallow the entire economy! Real companies follow a **corporate life cycle**: fast growth early, then slowing down as competition catches up.
- **Two-Stage DDM:** High growth ($g_1$) for $N$ years, then drops to mature growth ($g_2 < k_e$). *(**Three-Stage DDM** and the **H-Model** smooth that transition gradually.)*

$$
P_0 = \sum_{t=1}^{N} \frac{D_t}{(1 + k_e)^t} + \frac{P_N}{(1 + k_e)^N}, \qquad P_N = \frac{D_{N+1}}{k_e - g_2}
$$

**Smart Mature-Stage Rule:** When growth slows from $g_1$ to $g_2$ at the same $ROE$, the company needs to keep *less* profit to fund slower growth:

$$
b_{\text{stable}} = \frac{g_2}{\text{ROE}} \implies \text{Stable Payout Ratio} = 1 - \frac{g_2}{\text{ROE}}
$$

**NovaTech Two-Stage DDM** ($g_1 = 9.4\%$ for Years 1–5; $g_2 = 5.0\%$ from Year 6 onward; $ROE = 25.3\%$, $k_e = 14\%$):
1. **Stage 1 (Years 1–5):** Dividends grow ₹11.16 $\to$ ₹15.98; discounted at $14\%$, total Stage 1 PV = **₹45.15**.
2. **Stage 2 (Year 6+):** $b_{\text{stable}} = 5.0\% / 25.3\% = 19.8\%$ $\to$ Payout jumps to **$80.2\%$**. Year-6 $EPS_6 = ₹26.66 \implies D_6 = ₹21.39 \implies P_5 = 21.39 / (0.14 - 0.05) = \mathbf{₹237.75}$.
3. **Total Value Today:** Discount $P_5$ back 5 years = **₹123.40** + Stage 1 ₹45.15 = **₹169/share** (much closer to the ₹160 market price than ₹243!).

**Terminal Value Dominance & Asymmetric Swings:** In NovaTech's two-stage DDM, **$73\%$** of total value still comes from $P_5$ (and $90\%$ in ITC!). Because $\frac{1}{k_e - g_2}$ curves sharply upward, nudging $g_2$ up inflates value *far more* than nudging it down shrinks it (on ITC, raising $g$ by just $2\text{ pp}$ from $7\% \to 9\%$ rockets value $+70\%$ from ₹364 to ₹618!). Always pair models with a sensitivity table over $(k_e, g_2)$.

## When Dividends Mislead — Auditing Against FCFE

Dividends are a **Board of Directors choice**, not raw cash-making power! Boards keep dividends **sticky** (afraid of upsetting investors with a cut) even when cash dries up. Look at **NovaTech FY2025**: it paid **₹510 cr** in cash dividends, yet generated only **₹420 cr** in actual $FCFE$—covering the **₹90 cr shortfall** out of savings or loans!

DDM breaks down in **three classic situations**:
1. **Share Buybacks (Stock Repurchases):** Returning cash by buying back and cancelling shares instead of paying dividends (cutting 100 shares to 90 lifts remaining profit/share from ₹10 to ₹11.11 with zero dividend!).
2. **Zero-Dividend Growth Firms:** Fast growers reinvesting $100\%$ of profits ($D = 0$) would look worth ₹0 under DDM.
3. **Erratic or Unsustainable Payouts:** Stop-start dividends or paying more than $FCFE$.

| Model | Measures What? | Works Best For | Breaks Down For |
| :--- | :--- | :--- | :--- |
| **DDM** | Cash actually handed out (board policy) | Mature utilities, big banks, steady payers | Zero-dividend tech, buyback-heavy firms, Dividends > $FCFE$ |
| **FCFE (DCF)** | Real leftover cash available to owners | Growing tech, buyback firms, irregular payers | Cash-burning startups (e.g., early Zomato/Flipkart where $FCFE < 0$) |

**3-Step Intrinsic Workflow:** (1) Audit dividends vs. $FCFE$, (2) use multi-stage growth with $b_{\text{stable}} = g_2 / ROE$, (3) stress-test $(k_e, g_2)$. When both dividends are zero and cash flow is negative—or to sanity-check DCF—switch to **Relative Valuation**!

---

# 9.3 Equity Price Multiples: P/E and P/B

You can't tell which stock is cheaper just by looking at the share price! A ₹1,000 cr company split into 1 cr shares trades at ₹1,000; split into 10 cr shares it trades at ₹100. **Valuation multiples** divide market price by a business metric so companies sit on one common scale.
- *Quick Proof:* **Company A** costs ₹160 with $EPS = ₹16.20$ (**P/E = 9.9x**). **Company B** costs ₹85 with $EPS = ₹5.67$ (**P/E = 15.0x**). Even though A's ticket price is nearly double, **A is much cheaper** (₹9.90 per ₹1 of profit vs. ₹15.00!).

*(Don't confuse a **valuation multiple** like $P/E$ with Week 1's DuPont **Equity Multiplier** [Assets / Equity, a debt ratio]!)*

- **Price-to-Earnings ($P/E$):** $\frac{\text{Share Price}}{\text{EPS}} = \frac{\text{Market Cap}}{\text{Net Profit}}$.
  - **Trailing $P/E$** uses actual past 12 months ($LTM/TTM$) profit (factual, backward-looking).
  - **Forward $P/E$** uses next 12 months ($NTM$) forecast profit (forward-looking, forecast risk). Whenever profit is growing ($EPS_1 > EPS_0$), **Forward $P/E <$ Trailing $P/E$**.
- **Price-to-Book ($P/B$):** $\frac{\text{Share Price}}{\text{BVPS}} = \frac{\text{Market Cap}}{\text{Shareholders' Equity}}$, where **$BVPS$** = Book Value Per Share. Measures market price vs. historical accounting net worth.

## The Hidden Math Linking Multiples to Fundamentals

Multiples aren't random—they are just Gordon Growth rearranged!

$$
\text{P/B} = \text{P/E} \times \text{ROE}, \qquad \text{Justified Trailing P/E} = \frac{\text{Payout Ratio}(1 + g)}{k_e - g}, \qquad \text{Justified P/B} = \frac{\text{ROE} - g}{k_e - g}
$$

- Higher growth ($g$) $\to$ higher $P/E$; higher risk ($k_e$) $\to$ lower $P/E$.
- **Golden P/B Rule:** A company deserves $P/B > 1$ **if and only if $ROE > k_e$** (earning more than shareholders require!).
- **NovaTech vs. VoltEdge Paradox:** NovaTech has Trailing $P/E = \mathbf{9.9\times}$, Forward $P/E = \mathbf{9.0\times}$, $BVPS = ₹64$, $P/B = \mathbf{2.50\times}$, and $ROE = 25.3\%$ (Justified $P/E = \mathbf{15.0\times}$ vs. market $9.9\times$!). Rival **VoltEdge** earns a *lower* $ROE$ ($18.0\%$) yet trades at a *higher* $P/B$ (**2.70x** vs. 2.50x)! Why? Because $P/B = P/E \times ROE$: VoltEdge's richer $P/E$ ($15.0\times \times 18\% = 2.70\times$) beats NovaTech's depressed $P/E$ ($9.88\times \times 25.3\% = 2.50\times$).

> [!warning] Four Traps in Equity Multiples (and 4-Step Workflow)
> 1. **One-time accounting noise** (e.g., selling a building or a plant-closure write-off) warps Net Profit.
> 2. **Negative profit ($EPS \le 0$)** makes $P/E$ meaningless.
> 3. **Debt (Leverage) distortion** changes $P/E$ even when operations are identical!
> 4. **Blind Book Value** misses modern **intangibles** (software, brands, talent), making $P/B$ weak for asset-light tech firms.
>
> *4-Step Equity Multiple Check:* Compute trailing & forward $\to$ strip out one-offs $\to$ compute justified $P/E$ $\to$ cross-check $P/B$ against $ROE$.

---

# 9.4 Enterprise Value (EV) Multiples & Neutralizing Debt

**How Debt Tricks $P/E$ (Firm X vs. Firm Y):** Both firms have identical operations ($EBITDA = ₹100\text{ cr}$, $EV = ₹700\text{ cr}$).
- **Firm X (Zero debt):** Market Cap ₹700 cr, Net Profit ₹60 cr $\to$ **$P/E = 11.7\times$**.
- **Firm Y (₹300 cr debt):** Market Cap ₹400 cr, Net Profit ₹37.5 cr (after interest) $\to$ **$P/E = 10.7\times$**.
Firm Y *looks* cheaper on $P/E$ purely because cheap debt shrank Market Cap faster than interest shrank profit! Switch to **$EV/EBITDA$**: both are **$700 / 100 = 7.0\times$**—completely debt-neutral!

**Enterprise Value ($EV$)** = the true net takeover price to buy the whole business (pay for shares, assume debts, pocket the cash in the register):

$$
\text{EV} = \text{Market Cap} + \text{Total Debt} - \text{Cash} = \text{Market Cap} + \text{Net Debt}
$$

> [!note] The Pairing (Consistency) Rule — Never Mix Pools!
> Top and bottom of a multiple MUST belong to the **same group of investors**:
> - **Equity Value (Price / Market Cap)** pairs ONLY with after-interest owner metrics (**Net Profit, EPS, Book Equity**).
> - **Enterprise Value ($EV$)** pairs ONLY with pre-interest business metrics (**EBITDA, EBIT, Sales**).
> - *Violations:* **$EV / \text{Net Profit}$** double-punishes indebted firms (debt lifts top, interest cuts bottom); **$P / \text{EBITDA}$** makes heavily indebted firms look falsely cheap!

**Two Core EV Multiples:**
1. **$EV/EBITDA$** (*EBITDA* = Earnings Before Interest, Taxes, Depreciation, and Amortization): Removes debt (interest), tax-rate quirks, and accounting write-off differences (**depreciation** on machines, **intangible amortization** on patents—NOT *loan amortization*, which is cash loan repayment!).
   - *Main Catch:* EBITDA ignores ongoing **$CapEx$** (cash needed to replace worn-out machines), so it overstates free cash for heavy-factory firms!
2. **$EV/\text{Sales}$:** Lifesaver when $EBITDA \le 0$ (startups or recessions). Connected by:
   $$
   \frac{\text{EV}}{\text{Sales}} = \left(\frac{\text{EV}}{\text{EBITDA}}\right) \times \text{EBITDA Margin}
   $$
   Always compare $EV/\text{Sales}$ alongside profit margins—higher margins justify higher sales multiples!

**NovaTech vs. VoltEdge Operational Check:**
- **NovaTech:** Net Debt ₹1,600 cr $\to$ $EV = ₹9,600\text{ cr}$; $EBITDA = ₹1,600\text{ cr}$ ($20.0\%$ margin) $\to$ **$EV/EBITDA = 6.0\times$**, **$EV/\text{Sales} = 1.20\times$**.
- **VoltEdge:** Net Debt ₹1,462 cr $\to$ $EV = ₹17,062\text{ cr}$; $EBITDA = ₹2,245\text{ cr}$ ($17.3\%$ margin) $\to$ **$EV/EBITDA = 7.6\times$**, **$EV/\text{Sales} = 1.31\times$**.
- *Big Insight:* NovaTech's huge **$34\%$ $P/E$ discount** ($9.9\times$ vs. $15.0\times$) shrinks to **$21\%$ on $EV/EBITDA$** ($6.0\times$ vs. $7.6\times$) once we strip out NovaTech's heavier debt! And $EV/\text{Sales}$ looks almost tied ($1.20\times$ vs. $1.31\times$) only because NovaTech's stronger $20.0\%$ margin hides its cheaper $EV/EBITDA$.

---

# 9.5 Comparable Company Analysis (CCA): Trading vs. Deals

Relative valuation has two branches:
1. **Trading Comps (Public Peers):** Listed rivals on exchanges (NSE/BSE). Reflect **minority stakes** (ordinary shares with no company control).
   - *Illustrative Auto Example (Maruti Suzuki):* Peer trades at $P/\text{Rev} = 5\times$, $P/E = 25\times$, $P/B = 10\times$. Applying these to Maruti gives ₹7,500–₹12,500 cr (average ₹10,000 cr). For a **loss-making, asset-light startup** ($PAT = -₹200\text{ cr}$), $P/E$ turns negative and $P/B$ is tiny—so analysts use **$P/\text{Revenue}$ or $EV/\text{Sales}$**.
2. **Transaction Comps (Precedent Deals):** Past private funding rounds (**VC** Seed / Series A–C, **Private Equity**) or **M&A** takeovers—essential when no pure listed peer exists or when pricing an **IPO** (first public stock sale run by investment/merchant bankers).
   - *Why Transaction Multiples Are Higher:* Buying $100\%$ control gives a **control premium** plus **synergies** (cost cuts or cross-selling gains).
   - *Frontier AI Example (Anthropic via OpenAI):* OpenAI's private rounds implied $20\times$ (Series A), $10\times$ (Series B), and $15\times$ (Series C) sales. Applying $15\times$ to Anthropic's illustrative USD 100B IPO revenue = **USD 1.5 trillion**.
   - *Quick Commerce Hybrid Example (Zepto, ₹2,500 cr sales):* Zomato–Blinkit M&A deal ($10\times$ sales $\to$ **₹25,000 cr**) vs. listed Swiggy ($8\times$ sales $\to$ **₹20,000 cr**). The $2\times$ premium is M&A control/synergies; combined range = **₹20,000–₹25,000 cr**.

## The Institutional 3-Step CCA Protocol (and NovaTech Walkthrough)

1. **Step 1 — Filter Peers Quantitatively (4-Stage Funnel):** Screen on **Business Model** (same industry), **Size** ($0.5\times$–$2.0\times$ target sales), **Growth** (within $\pm 3\%$), and **Financial Risk** (Debt/EBITDA within $\pm 1\times$). Screening 40 listed firms leaves **4 peers** for NovaTech: VoltEdge, Narmada Home, Nilgiri Electricals, and **Godavari Devices**.
2. **Step 2 — Normalize Reported Financials:** Read **footnotes** to strip out one-off events (and align fiscal calendars via **calendarization / LTM alignment**).
   - *The Footnote Catch:* **Godavari Devices** had a one-time **₹180 cr after-tax plant closure charge**, crushing reported profit to ₹500 cr and inflating its raw $P/E$ to **$17.0\times$**! Adding back ₹180 cr gives normalized profit **₹680 cr** and clean **$P/E = 12.50\times$**!
   - *Before vs. After:* Unadjusted 4-peer median $P/E$ was **$14.0\times$** (making NovaTech look $30\%$ cheaper). After fixing Godavari, clean median drops to **$12.75\times$** (true discount tightens to **$22\%$**).
3. **Step 3 — Aggregate via Peer Median (Excluding Target!) & Bridge Back:** Always use the **median** (resists extreme outliers; sometimes cross-checked with the **harmonic mean**, which averages inverse yields like $E/P$) and **exclude NovaTech** so it doesn't contaminate its own benchmark.

| Multiple | 4-Peer Clean Median | Bridge to NovaTech Per Share | Implied Share Price |
| :--- | :---: | :--- | :---: |
| **Normalized $P/E$** | $12.75\times$ | $12.75 \times ₹16.20\text{ EPS}$ | **₹207** |
| **$EV/EBITDA$** | $7.20\times$ | $(7.20 \times 1,600 - 1,600\text{ Net Debt}) / 50\text{ cr}$ | **₹198** |
| **$P/B$** | $2.55\times$ | $2.55 \times ₹64.00\text{ BVPS}$ | **₹163** |
| **$EV/\text{Sales}$** | $1.22\times$ | $(1.219 \times 8,000 - 1,600\text{ Net Debt}) / 50\text{ cr}$ | **₹163** |

Result: CCA band = **₹163 to ₹207** (midpoint ₹185)—meaning NovaTech's ₹160 market price sits just below the bottom of its peers.

> [!warning] Three Limitations of CCA
> 1. **Sector-wide bubbles/panics:** If the whole sector is overpriced, peers make an overpriced stock look "fair"!
> 2. **Imperfect twins:** Even screened peers differ in margins, execution, and balance-sheet risk.
> 3. **Never standalone:** Always cross-check CCA against intrinsic DCF/DDM.

---

# 9.6 Reconciling Methods: Disagreement as Information & Value Traps

Our seven NovaTech benchmarks span **₹160 to ₹224**—and **that disagreement is diagnostic gold**, not a math bug!
- **DCF (₹224):** Top end—values full free cash flow, very sensitive to terminal growth ($4\% \to ₹202$, $5\% \to ₹224$, $6\% \to ₹254$).
- **Two-Stage DDM (₹169):** Payout floor—only counts dividends paid out.
- **Asset/Sales Multiples (₹163) vs. Profit Multiples (₹198–₹207):** $P/B$ and $EV/\text{Sales}$ ignore NovaTech's superior **$25.3\%$ $ROE$** and **$20\%$ EBITDA margin**; $P/E$ and $EV/EBITDA$ reward them!
- **What the Market Is Whispering:** NovaTech's $P/B$ ($2.50\times$) matches peers ($2.55\times$), while its $P/E$ ($9.9\times$ vs. $12.75\times$) and $EV/EBITDA$ ($6.0\times$ vs. $7.2\times$) sit at steep discounts $\implies$ **the market specifically doubts whether NovaTech's profits will last**, not its balance-sheet assets!

**Weighted Composite Target & Football Field Chart:** Assign conviction weights—**40% DCF** (₹89.60) + **20% Normalized $P/E$** (₹41.40) + **20% $EV/EBITDA$** (₹39.60) + **20% Two-Stage DDM** (₹33.80) + **0% $P/B$ & $EV/\text{Sales}$** = **₹204/share** (**$+27.5\%$ implied upside** vs. ₹160!). Plot every method's horizontal range on a **Football Field Chart** (**₹165–₹225**) with a vertical line at ₹160. *(Remember: **profit margin** = profit per rupee of sales; **margin of safety** = buying cushion below intrinsic worth!)*

> [!warning] Value Bargain vs. Value Trap — NovaTech's 3 Watch Items
> Trading below every method means either a **Value Bargain** (market overreacted) OR a **Value Trap** (hidden trouble!). Audit NovaTech's three red flags before buying:
> 1. **Rising Debt:** ₹2,000 cr total debt (₹1,600 cr net debt)—higher leverage & fixed interest bills than peers.
> 2. **Slowing Inventory Turnover:** Unsold stock piling up in warehouses (ties up cash, hints at weak demand or future discounts).
> 3. **Weak FY2025 Cash Flow:** Actual $FCFE$ (₹420 cr) fell ₹90 cr short of dividends paid (₹510 cr).

---

# 9.7 Week 9 Excel Lab (`AFA1_Week9_Lab_Data.xlsx`)

Three clean tabs: **`ReadMe`** (color key: Yellow = student formulas, Blue = worked templates on VoltEdge, Orange `B4` = Godavari one-off switch; EV $\leftrightarrow$ Equity formulas), **`Peer Data`** (read-only FY25 numbers + Godavari's ₹180 cr charge), and **`Value`** (3 parts):
- **Part A (Peer Multiples):** Compute Market Cap, EV, Normalized Net Profit (`Reported NP + $B$4` for Godavari only), all 4 multiples, and 4-peer **`MEDIAN(...)` strictly excluding NovaTech**.
- **Part B (Implied NovaTech Value):** Multiply equity medians directly by EPS/BVPS; for EV multiples, compute `Implied EV`, subtract Debt, add Cash, divide by 50 cr shares, and compute % gap vs. ₹160.
- **Part C (Composite & Footnote Sensitivity):** Weight the 6 methods (`SUM` $\approx ₹204$). **Toggle `B4` from `180` $\to$ `0`:** forgetting Godavari's footnote inflates peer median $P/E$ from **$12.75\times \to 14.00\times$**, falsely inflating NovaTech's implied price from **₹207 $\to$ ₹227**! Reset `B4` to `180`.

*(Bridge to Week 10: Weeks 8 & 9 took 5-year cash flows as pre-made numbers. Week 10 builds a live linked three-statement financial model from scratch!)*

---

# Quick Exam Cheat Sheet

## Plain-English Word List

| Term | Simple Meaning |
| :--- | :--- |
| **Triangulation** | Cross-checking a company's value using multiple methods (DCF, DDM, peer multiples) instead of trusting one. |
| **Cost of Equity ($k_e$) / CAPM** | Return owners demand for being last in line ($R_f + \beta \times \text{ERP}$); $\beta$ measures market swing size. |
| **Gordon Growth Model (DDM)** | Values a stock as perpetual growing dividends: $P_0 = D_1 / (k_e - g)$, requiring $g < k_e$ and next year's $D_1$. |
| **Sustainable Growth ($g$)** | Organic profit/dividend growth from reinvested earnings: $g = b \times \text{ROE}$ ($b$ = retention ratio). |
| **Sticky Dividends / Buybacks** | Boards avoid cutting dividends even when $FCFE$ drops / buying back shares returns cash without dividends. |
| **Trailing vs. Forward $P/E$** | Price divided by past 12-month EPS ($LTM$) vs. next 12-month forecast EPS ($NTM$; lower if growing). |
| **Enterprise Value ($EV$)** | True net takeover cost of core operations: $\text{Market Cap} + \text{Total Debt} - \text{Cash}$. |
| **Pairing Rule** | Match Equity Value with post-interest metrics (Net Profit, EPS, Book) and $EV$ with pre-interest metrics (EBITDA, Sales). |
| **Trading vs. Transaction Comps** | Listed minority stock multiples vs. private VC/M&A deal multiples (higher due to **control premium + synergies**). |
| **Normalization (Footnotes)** | Stripping one-time gains/charges (like Godavari's ₹180 cr closure charge) to see true ongoing profit. |
| **Football Field Chart** | Side-by-side horizontal bars showing every method's valuation range against today's stock price line. |
| **Value Bargain vs. Value Trap** | Genuinely mispriced strong firm vs. cheap-looking firm hiding rising debt, piling inventory, or weak cash flow. |

## How to Answer Typical Subjective Exam Questions

1. **"Explain the Gordon Growth Model, its two classic traps, and why raising NovaTech's dividend payout actually LOWERED its share value."** — Give $P_0 = D_1/(k_e - g)$ with $g = b \times ROE$. State both traps (plugging $D_0$ instead of $D_1$; violating $g < k_e$). Show NovaTech: raising payout $63\% \to 70\%$ cut retention $37\% \to 30\%$, cutting $g$ from $9.4\% \to 7.6\%$ and dropping value ₹243 $\to$ ₹191 because **$ROE$ ($25.3\%$) $>$ $k_e$ ($14\%$)**—money compounds faster inside NovaTech than outside!
2. **"Why do analysts switch from Single-Stage DDM to Two-Stage DDM, and when must they abandon DDM for FCFE?"** — No company can outgrow GDP (~5%) forever; Two-Stage models high growth ($g_1$) then mature growth ($g_2$) with higher mature payout ($b_{\text{stable}} = g_2 / ROE$), pulling NovaTech from ₹243 to ₹169. Abandon DDM for **$FCFE$** when dividends are zero (growth firms), replaced by **buybacks**, or **unsustainably sticky** (NovaTech paid ₹510 cr dividends on only ₹420 cr $FCFE$!).
3. **"How does debt distort $P/E$, and how do $EV/EBITDA$ and the Pairing Rule fix it?"** — Give Firm X (zero debt, $P/E = 11.7\times$) vs. Firm Y (₹300 cr debt, $P/E = 10.7\times$)—identical operations ($7.0\times$ $EV/EBITDA$!). State the **Pairing Rule** (Equity $\leftrightarrow$ Net Profit/EPS/Book; $EV \leftrightarrow$ EBITDA/Sales; never $EV/\text{Net Profit}$ or $P/\text{EBITDA}$). Show NovaTech vs. VoltEdge (34% $P/E$ discount shrinks to 21% on $EV/EBITDA$) and note EBITDA's catch (ignores CapEx).
4. **"Walk through the 3-Step CCA Framework and explain why footnote normalization and the peer median matter."** — (1) 4-stage peer funnel (model, size, growth, leverage), (2) footnote normalization + calendarization, (3) peer **median** excluding target + EV-to-Equity bridge. Cite **Godavari Devices**: adding back its ₹180 cr after-tax closure charge dropped its $P/E$ from $17.0\times \to 12.5\times$ and peer median from $14.0\times \to 12.75\times$ (saving a ₹20/share overstatement: ₹227 $\to$ ₹207!). Mention Transaction Comps carry a control premium + synergies (Zepto: Blinkit $10\times$ vs. Swiggy $8\times$).
5. **"NovaTech's methods span ₹163–₹224 vs. ₹160 market price. Why do they disagree, and how do we judge Bargain vs. Trap?"** — Disagreement is diagnostic: $P/B$ and $EV/\text{Sales}$ (₹163) ignore NovaTech's superior 25.3% ROE and 20% margin; $P/E$ (₹207), $EV/EBITDA$ (₹198), and DCF (₹224) capture them; DDM (₹169) is a payout floor. Weighted composite = **₹204** (+27.5% upside, Football Field ₹165–₹225). Market matching $P/B$ while discounting $P/E$ signals doubt over earnings durability—must audit the **3 watch items** (₹2,000 cr debt, slowing inventory turnover, FY25 $FCFE$ < dividends).
