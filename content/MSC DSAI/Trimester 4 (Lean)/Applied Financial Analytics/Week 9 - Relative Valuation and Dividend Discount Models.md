> [!info] Lean Exam Briefing
> **The Big Picture:** No single valuation model tells the whole truth—Week 9 teaches you how to triangulate a company's fair value by pairing cash-based Dividend Discount Models with market-based Relative Multiples ($P/E$, $P/B$, $\text{EV/EBITDA}$, $\text{EV/Sales}$), then auditing the gap between "cheap" and "broken."
> **Read Time:** ~7 min | **Full Deep-Dive:** [Open Original Note](<../../Trimester 4/Applied Financial Analytics/Week 9 - Relative Valuation and Dividend Discount Models.md>)

# The Big Picture: What This Week Is Really About

Imagine you just walked out of Week 8 feeling pretty proud of yourself. Your enterprise Discounted Cash Flow (DCF) model says **NovaTech Ltd** is worth **Rs. 224 per share**. You pull up the National Stock Exchange (NSE) and see it trading at **Rs. 160**. Boom—free money, right?

Not so fast. A Rs. 64 gap screams one of two very different things: either the market is overlooking a genuine bargain, or your long-range spreadsheet forecasts are wildly optimistic. Real-world equity analysts never bet the farm on a single model's point estimate. Instead, they **triangulate**—testing the same company through completely different lenses to see where the numbers agree, where they fight, and *why*.

This entire week follows one crisp detective story around NovaTech Ltd (plus a few real-world detours like Reliance, ITC, Maruti Suzuki, OpenAI/Anthropic, and Zepto/Blinkit):

1. First, we value equity directly from the cash shareholders actually pocket (**Dividend Discount Models**, or DDM)—starting simple, then adding realistic corporate aging, then discovering when dividends lie (**Section 9.1–9.2**).
2. When dividend models hit a wall, we flip the telescope outward and compare a company against what the market pays for its peers using **equity multiples** ($P/E$, $P/B$) (**Section 9.3**).
3. When debt starts distorting those equity multiples, we strip out leverage using **Enterprise Value (EV) multiples** ($\text{EV/EBITDA}$, $\text{EV/Sales}$) (**Section 9.4**).
4. Next, we turn casual peer-checking into institutional **Comparable Company Analysis (CCA)**—filtering peers properly, cleaning out one-time accounting noise, and deciding between public stocks and private M&A deals (**Section 9.5**).
5. Finally, we throw every number onto a single **Football Field** chart, weight them into a composite target, and check whether NovaTech is a bargain or a **value trap** (**Section 9.6**), before seeing how it all lives inside a live Excel workbook (**Section 9.7**).

```mermaid
flowchart LR
    A["DCF Anchor (Week 8: Rs. 224)"] --> E["Triangulated Range & Football Field"]
    B["Direct Payout: DDM (Rs. 169)"] --> E
    C["Equity Multiples: P/E & P/B"] --> D["EV Multiples & CCA (Rs. 163-207)"]
    D --> E
    E --> F["Value Bargain vs. Value Trap Audit"]
```

---

# 9.1 The Valuation Landscape, Cost of Equity, and Single-Stage DDM

Think of corporate valuation as a toolbox with three distinct hammers—you pick the tool based on the health of the business:

| Pillar | Core Question It Answers | Best Used For |
| :--- | :--- | :--- |
| **Intrinsic (Cash Flow)** | What are this firm's future cash flows worth today? (*DCF* for potential cash: $FCFF$/$FCFE$; *DDM* for paid dividends) | Healthy companies with forecastable cash flows or stable dividends |
| **Relative (Comparable)** | What is the market currently paying for similar businesses? | Cross-checking DCF, valuing IPOs, or firms with negative cash flows |
| **Liquidation (Asset-Based)** | If we shut the doors and auctioned everything off, what's left after paying creditors? | Distressed or bankrupt firms no longer operating as a **going concern** |

Before touching any formula, lock down three value labels examiners love to test: **market value** (live exchange price, Rs. 160 for NovaTech), **intrinsic value** (model-derived economic worth, Rs. 224 from Week 8), and **book value** (backward-looking accounting net worth on the Balance Sheet).

## Matching Cash Flows to Discount Rates (and Finding $k_e$)

The golden rule of discounting is **strict matching**: match the cash flow to the exact group of people who own it.
- Discount **$FCFF$** (cash available to *everyone*—lenders plus shareholders) at **$\text{WACC}$** to get **Enterprise Value ($\text{EV}$)**. To get back to common shareholders' Equity Value, subtract Total Debt and Preferred Equity, and add back unrestricted Cash.
- Discount **dividends or $FCFE$** (cash belonging *only* to common shareholders) directly at the **Cost of Equity ($k_e$)**—skipping $\text{EV}$ altogether.

Why is $k_e$ always higher than bond yields or debt interest? Picture the corporate **payment waterfall**: salaries, suppliers, taxes, bank interest, and preferred dividends all get paid *first*. Common shareholders are **residual claimants** who stand at the very bottom, absorbing every shock. To take that risk, they price their required return using **CAPM**:

$$
k_e = R_f + \beta \cdot (R_m - R_f) = R_f + \beta \cdot \text{ERP}
$$

In plain English, this just says: *start with the safe government bond yield ($R_f$), and add a risk paycheck equal to the stock's market-swing sensitivity ($\beta$) times the extra return investors demand for owning stocks over safe bonds ($\text{ERP}$).* A $\beta = 1.0$ moves 1:1 with the market; above $1.0$ amplifies swings. In the source's **Reliance vs. Nifty 50** 10-day snapshot, Reliance's average daily sensitivity came out to about $1.6\text{x}$ ($\approx 1.5\text{x}$ over longer windows), which with $R_f = 6\%$ and $\text{ERP} = 6\%$ pushes its required return $k_e$ up to $15\%$.

## From Finite-Horizon DDM to the Gordon Growth Model

If you buy a stock for $N$ years, you get two things: yearly cash dividends ($D_1, \dots, D_N$, starting at $t=1$ because an ex-dividend stock excludes the just-paid $D_0$) and whatever price $P_N$ you sell it for at the end.

Here's the catch revealed by the **ITC Limited** 3-year example (and a 2-year holding-period stock example): nearly **90%–95%** of that valuation comes from guessing the future resale price $P_N$! That's circular—you're trying to estimate today's price by guessing tomorrow's price.

The clever escape hatch? Replace $P_N$ with the dividends from Year $N+1$ onward, stretching to infinity. Unlike preferred stock (fixed dividend forever, valued as $D / k_p$), common dividends grow because companies hold back a slice of profit—the **retention (plowback) ratio ($b = 1 - \text{Payout Ratio}$)**—and reinvest it at their **Return on Equity ($\text{ROE}$)**. That gives the **sustainable growth rate**:

$$
g = b \times \text{ROE}
$$

In plain English, this just says: *a company's earnings and dividends can only grow organically at the fraction of profits it keeps multiplied by how profitably it reinvests them.* (Don't confuse equity-level retention $b \times \text{ROE}$ with Week 7's firm-level reinvestment rate $\times \text{ROIC}$.)

Plug constant growth $g$ into an infinite dividend sum and you get the iconic **Gordon Growth Model** (valid *only* when $g < k_e$):

$$
P_0 = \frac{D_1}{k_e - g} = \frac{D_0(1 + g)}{k_e - g}, \qquad \text{or rearranged: } k_e = \frac{D_1}{P_0} + g
$$

In plain English, this just says: *a stock is worth next year's dividend stretched across the gap between the return investors demand and how fast dividends grow.* Rearranged, your total expected return is simply **dividend yield** plus **capital gain yield**.

> [!warning] The NovaTech Wake-Up Call (Why Single-Stage Breaks)
> Plugging NovaTech's numbers ($b = 37\%$, $\text{ROE} = 25.3\% \implies g = 9.4\%$, $k_e = 14\%$) into Gordon Growth spits out **Rs. 243/share**. But watch how twitchy it is: shaving $g$ by just $1.4$ percentage points (to $8.0\%$) wipes out **Rs. 59/share** (nearly 25% of value!). And if management raises the dividend payout from $63\%$ to $70\%$—paying investors *more* cash today—fair value actually **drops Rs. 52** to Rs. 191, because keeping cash inside a firm earning $25.3\%$ $\text{ROE}$ beats handing it back to shareholders who can only earn $14\%$ ($k_e$). Worse yet, *no* company can outgrow the economy forever at $9.4\%$—which forces us into multi-stage models.

---

# 9.2 Multi-Stage Dividend Discount Models and the Shift to FCFE

Saying NovaTech will grow at $9.4\%$ forever implies it would eventually swallow the entire global economy. Real businesses follow a **corporate life cycle**: fast expansion early, competitive pressure later, and eventually mature growth near nominal GDP ($\sim 5\%$).

To capture that, analysts split the timeline into phases: a **Two-Stage DDM** (high growth $g_1$ for $N$ years, then a sudden drop to perpetual $g_2 < k_e$), a **Three-Stage DDM** (adds a linear fade stage in between), or an **H-Model** (closed-form approximation of a smooth linear decay).

## The Two-Stage DDM and the Maturity Payout Shift

In Stage 1, you explicitly discount each year's dividend at $k_e$. Once the company matures into Stage 2, you slap a Gordon Growth terminal value $P_N = \frac{D_{N+1}}{k_e - g_2}$ on the end and discount it back to today.

Here's the subtle economic piece students often miss: when growth *slows* from $g_1$ to $g_2$ while $\text{ROE}$ stays healthy, the firm no longer needs to hoard as much cash to fund growth! From $g_2 = b_{\text{stable}} \times \text{ROE}$, the mature retention ratio drops to $b_{\text{stable}} = g_2 / \text{ROE}$, releasing a bigger share of profits as dividends.

When we run **NovaTech** through this realistic two-stage lens (Years 1–5 at $9.4\%$, then Year 6+ at $5.0\%$ with $\text{ROE} = 25.3\%$):
- Stable retention falls from $37\%$ to **$19.8\%$**, boosting the stable payout to **$80.2\%$**.
- The fair value collapses from single-stage **Rs. 243** down to a conservative **Rs. 169 per share**—suddenly much closer to the Rs. 160 market price!
- Still, **73%** of that Rs. 169 comes solely from the discounted terminal price $P_5$.

Because the denominator $(k_e - g_2)$ creates a steep curve, terminal-value sensitivity is **asymmetric and nonlinear**: nudging $g_2$ *up* inflates value far more than nudging it *down* reduces it (on the ITC benchmark, lifting perpetual growth from $7\% \to 9\%$ skyrockets value by **70%**, from Rs. 364 to Rs. 618). Always treat valuation models as **sensitivity engines**, never point oracles.

## When Dividends Lie: Auditing Against FCFE

Once you nail multi-stage DDM, a nastier problem appears: **dividends are a boardroom decision, not a cash-flow fact.** Boards hate cutting dividends because markets read cuts as panic, so dividends stay **"sticky"** even when cash dries up. Look at NovaTech in FY2025: total cash dividends climbed to **Rs. 510 crore**, while actual **$FCFE$** was only **Rs. 420 crore**—a **Rs. 90 crore deficit** plugged by cash reserves or debt!

DDM breaks down in three classic situations: (1) **share buybacks** (returning cash by retiring shares instead of paying dividends, boosting EPS quietly), (2) **zero-dividend growth reinvestors** (gives an absurd $P_0 = 0$), and (3) **erratic or reserve-draining payouts** ($\text{Dividends} > FCFE$).

| Model | What It Actually Measures | Best Fit | When It Fails |
| :--- | :--- | :--- | :--- |
| **DDM** | Discretionary cash paid out as dividends | Mature utilities, large banks, steady dividend payers | Zero-dividend growth firms, heavy buybacks, or $\text{Dividends} > FCFE$ |
| **FCFE (DCF)** | Actual cash available to equity after CapEx & debt | Tech firms, buyback-heavy or irregular-dividend firms | Early-stage cash burners (e.g., early Zomato/Flipkart) where $FCFE < 0$ |

So when dividends are zero *and* free cash flows are negative—or when you simply want a market sanity check—you pivot outward to **Relative Valuation**.

---

# 9.3 Equity Price Multiples: P/E and P/B

A raw share price tells you *nothing* about cheapness because a company can slice its pie into as many shares as it likes. In the source's quick check, **Company A** at Rs. 160 (EPS Rs. 16.20) trades at **$9.9\text{x}$** earnings, while **Company B** at Rs. 85 (EPS Rs. 5.67) trades at **$15.0\text{x}$**—so the "more expensive" stock is actually much cheaper per rupee of profit!

Valuation multiples normalize market price against a financial fundamental (*don't* confuse them with Week 1's DuPont Equity Multiplier, which is purely an internal Balance Sheet leverage ratio). The two classic equity multiples are:
- **Price-to-Earnings ($P/E$):** $\text{Price} / \text{EPS}$ (or $\text{Market Cap} / \text{Net Profit}$)—how many rupees you pay per rupee of annual profit. **Trailing $P/E$** uses actual last 12 months ($LTM$/$TTM$); **Forward $P/E$** uses forecasted next 12 months ($NTM$). Whenever earnings are expected to grow, forward $P/E$ is *strictly lower* than trailing $P/E$.
- **Price-to-Book ($P/B$):** $\text{Price} / \text{BVPS}$ (or $\text{Market Cap} / \text{Shareholders' Equity}$)—comparing live market value against historical accounting net worth.

## Multiples Aren't Random—They're Disguised DCF Formulas

Multiples tie straight back to $\text{ROE}$, growth $g$, and risk $k_e$ through two elegant bridges:

$$
\text{P/B} = \text{P/E} \times \text{ROE} \qquad \text{and} \qquad \text{Justified Trailing P/E} = \frac{\text{Payout Ratio} \times (1 + g)}{k_e - g}
$$

In plain English, these say: *a firm's price-to-book is simply its earnings multiple boosted by how profitably it uses equity, and a higher-growth, lower-risk firm mathematically deserves a higher $P/E$.* Similarly, justified $P/B$ simplifies to $(\text{ROE} - g)/(k_e - g)$, meaning a firm deserves to trade above book value ($P/B > 1$) **if and only if $\text{ROE} > k_e$** (it creates value above its cost of equity).

On **NovaTech**, trailing $P/E$ is **$9.9\text{x}$** (forward $9.0\text{x}$) and $P/B$ is **$2.50\text{x}$**—yet its fundamentals justify a trailing $P/E$ of **$15.0\text{x}$**! And check out the neat **VoltEdge paradox**: VoltEdge earns a *lower* $\text{ROE}$ ($18.0\%$) than NovaTech ($25.3\%$), yet trades at a *higher* $P/B$ ($2.70\text{x}$ vs. $2.50\text{x}$). Why? Because $\text{P/B} = \text{P/E} \times \text{ROE}$, and VoltEdge's much higher $P/E$ ($15.0\text{x}$ vs. $9.9\text{x}$) outweighs its weaker $\text{ROE}$.

> [!warning] Four Classic Traps of Equity Multiples
> 1. **One-time accounting distortions** (non-recurring gains/charges skew Net Profit and $P/E$).
> 2. **Negative earnings** ($\text{EPS} \le 0$ makes $P/E$ meaningless).
> 3. **Leverage distortion** (debt changes interest, Net Profit, and Market Cap—tweaking $P/E$ without touching operations!).
> 4. **Historical book-value blindness** ($P/B$ ignores intangibles like software, brands, and talent).

Trap #3 is huge—and it's the exact reason analysts built Enterprise Value multiples.

---

# 9.4 Enterprise Value (EV) Multiples and Capital Structure Neutrality

How can borrowing debt make a business *look* cheaper on $P/E$ even when nothing about its factories or profits changes? Look at the source's **Firm X vs. Firm Y** test: both generate Rs. 100 cr of $\text{EBITDA}$ and share an identical **Rs. 700 cr Enterprise Value**.
- **Firm X** (zero debt, Rs. 700 cr Market Cap, Rs. 60 cr Net Profit) trades at **$11.7\text{x}$ $P/E$**.
- **Firm Y** (Rs. 300 cr debt, Rs. 400 cr Market Cap, Rs. 37.5 cr Net Profit after interest) trades at **$10.7\text{x}$ $P/E$**.

Firm Y looks cheaper strictly because debt shrank Market Cap proportionally *more* than after-tax interest shrank Net Profit. On **$\text{EV/EBITDA}$**, both trade at an identical **$7.0\text{x}$**!

## Enterprise Value and the Pairing Rule

**Enterprise Value ($\text{EV}$)** is the true takeover price of a company's core operating business—what you'd pay to buy all the equity, take over the debt, and pocket the cash left in the register:

$$
\text{EV} = \text{Market Capitalization} + \text{Total Debt} - \text{Cash} = \text{Market Capitalization} + \text{Net Debt}
$$

*(Add preferred equity if present; to bridge backward from $\text{EV}$ to Equity Value, flip the signs.)*

Because $\text{EV}$ belongs to *all* investors (debt + equity) while Market Cap belongs *only* to shareholders, every multiple must obey **the Pairing Rule**:
- **Equity Value (Price / Market Cap)** pairs *only* with post-interest, post-tax equity metrics ($\text{Net Income}$, $\text{EPS}$, $\text{BVPS}$).
- **Enterprise Value ($\text{EV}$)** pairs *only* with pre-interest operating metrics ($\text{EBITDA}$, $\text{EBIT}$, $\text{Sales}$).

Mixing them creates nonsense: $\text{EV}/\text{Net Profit}$ double-penalizes debt, while $P/\text{EBITDA}$ makes heavily indebted firms look falsely cheap.

## EV/EBITDA vs. EV/Sales

- **$\text{EV/EBITDA}$** strips out interest (neutralizing debt), taxes (neutralizing tax differences), and non-cash depreciation/amortization (neutralizing accounting schedules—note that *intangible amortization* is not loan principal repayment). **Its big catch:** $\text{EBITDA}$ ignores ongoing **$\text{CapEx}$** needed to replace worn-out equipment, so it overstates cash flow for capital-heavy businesses.
- **$\text{EV/Sales}$** is your lifeline when $\text{EBITDA} \le 0$ (early-stage growth firms or downturns). It equals $(\text{EV/EBITDA}) \times \text{EBITDA Margin}$, so *never* compare revenue multiples without checking profit margins!

Look how cleanly this explains **NovaTech vs. VoltEdge**: on $P/E$, NovaTech looks **34% cheaper** ($9.9\text{x}$ vs. $15.0\text{x}$). Switch to leverage-neutral $\text{EV/EBITDA}$, and that discount shrinks to **21%** ($6.0\text{x}$ vs. $7.6\text{x}$) because NovaTech carries higher relative leverage (Net Debt/Market Cap of $20\%$ vs. $9.4\%$). Switch to $\text{EV/Sales}$ ($1.20\text{x}$ vs. $1.31\text{x}$), and the gap shrinks even further—NovaTech's higher operating margin ($20.0\%$ vs. $17.3\%$) lifts its revenue multiple closer to VoltEdge's.

---

# 9.5 Comparable Company Analysis (CCA): Trading vs. Transaction Multiples

Comparing against just one rival leaves you exposed to that rival's quirks. **Comparable Company Analysis (CCA)** scales relative valuation up to a disciplined peer set—using two distinct market branches:

| Branch | Data Source | Ownership Stake | When Used & Key Nuance |
| :--- | :--- | :--- | :--- |
| **Trading Comps** | Publicly listed peers (e.g., NSE/BSE) | **Minority**, non-controlling shares | Liquid everyday benchmarking (e.g., illustrative Maruti Suzuki auto peers gave Rs. 7,500–12,500 cr) |
| **Transaction Comps** *(Precedent Transactions)* | Past VC rounds (Seed–Series D), PE deals, or M&A takeovers | **Controlling** stake (in M&A) | IPO pricing or industries lacking pure-play listed peers (e.g., OpenAI Series C $15\text{x}$ applied to Anthropic = $\$1.5\text{T}$) |

Notice why M&A transaction multiples consistently sit *above* public trading multiples: buying 100% control lets you run the company and capture **synergies**, justifying a **control premium**. You can see this directly in the source's **Zepto** hybrid triangulation: the Zomato–Blinkit M&A deal implies **$10\text{x}$ revenue** (Rs. 25,000 cr), while publicly listed Swiggy trades at **$8\text{x}$ revenue** (Rs. 20,000 cr)—a $2\text{x}$ control/synergy spread giving a combined Rs. 20,000–25,000 cr range. And for loss-making or asset-light startups (like early AI or quick-commerce firms), $P/E$ turns negative and $P/B$ misses intangibles, so bankers default to revenue multiples (note Seed rounds with $\$0$ revenue have no defined multiple).

## The Institutional Three-Step CCA Protocol (and NovaTech Walkthrough)

To avoid cherry-picking peers or swallowing dirty data, institutional CCA follows three strict steps:

1. **Filter peers via a four-stage funnel:** match **business model**, **size** ($0.5\text{x}\text{--}2.0\text{x}$ target revenue), **growth rate** (within $\pm 3\%$), and **financial risk** ($\text{Debt/EBITDA}$ within $\pm 1\text{x}$). For NovaTech, screening 40 firms narrowed the field to **four peers**: VoltEdge, Narmada Home Electronics, Nilgiri Electricals, and Godavari Devices.
2. **Normalize reported financials:** read footnotes to strip out **one-off gains or charges** (after tax) and align fiscal year-ends (**calendarization / LTM alignment**). Here's why footnotes matter: Godavari Devices had a one-off **Rs. 180 cr after-tax plant closure charge**. Left unadjusted, Godavari's $P/E$ looks like a sky-high $17.0\text{x}$; add back the Rs. 180 cr and it drops to a clean **$12.5\text{x}$**! That single fix pulled the peer median $P/E$ down from $14.0\text{x}$ to **$12.75\text{x}$**, tightening NovaTech's apparent discount from **30% to 22%**.
3. **Aggregate via peer median (excluding the target!) and bridge to equity:** always exclude NovaTech from its own benchmark, and prefer the outlier-resistant **median** over the arithmetic mean (sometimes cross-checked with the **harmonic mean**). Apply equity multiples directly to per-share metrics; for EV multiples, bridge back via $\text{Implied Equity} = \text{Implied EV} - \text{Debt} + \text{Cash}$.

Applying those four cleaned peer medians gives NovaTech a CCA envelope of **Rs. 163 to Rs. 207 per share** (midpoint Rs. 185): Normalized $P/E$ (**Rs. 207**), $\text{EV/EBITDA}$ (**Rs. 198**), $P/B$ (**Rs. 163**), and $\text{EV/Sales}$ (**Rs. 163**). Keep in mind CCA's three guardrails: it inherits **sector-wide bubbles or panics**, peers are never **100% identical**, and it should **never replace** intrinsic DCF/DDM triangulation.

---

# 9.6 Reconciling Valuation Methods and Investment Synthesis

Step back and line up *all seven* numbers for NovaTech side by side. They span Rs. 160 to Rs. 224—and that spread isn't a mistake, it's **diagnostic information**:

| Valuation Lens | Implied Price (Rs.) | Weight | Why It Lands Here |
| :--- | :---: | :---: | :--- |
| **DCF (5% terminal growth)** | 224 | 40% | Captures full free cash flow capacity (4% $\to$ 202; 6% $\to$ 254) |
| **Normalized $P/E$ (Peer Median)** | 207 | 20% | Credits NovaTech's ongoing bottom-line earnings power |
| **$\text{EV/EBITDA}$ (Peer Median)** | 198 | 20% | Leverage-neutral operating profit benchmark |
| **Two-Stage DDM** | 169 | 20% | Conservative payout floor—only values distributed dividends |
| **$P/B$ (Peer Median)** | 163 | 0% | Ignores NovaTech's superior $25.3\%$ $\text{ROE}$ |
| **$\text{EV/Sales}$ (Peer Median)** | 163 | 0% | Ignores NovaTech's superior $20.0\%$ $\text{EBITDA}$ margin |
| **Live NSE Market Price** | 160 | — | Market's current verdict on risk and sustainability |

Notice the killer clue hiding in plain sight: NovaTech's live $P/B$ ($2.50\text{x}$) sits right next to the peer median ($2.55\text{x}$), while its $P/E$ ($9.9\text{x}$ vs. $12.75\text{x}$) and $\text{EV/EBITDA}$ ($6.0\text{x}$ vs. $7.2\text{x}$) trade at steep discounts. Translation: **the market isn't doubting NovaTech's Balance Sheet—it's doubting whether its profits will last.**

Weighting the four most economically informative lenses ($40\%$ DCF, $20\%$ each to Normalized $P/E$, $\text{EV/EBITDA}$, and Two-Stage DDM; $0\%$ to asset/revenue multiples) yields a **weighted composite target of Rs. 204 per share** ($\approx +27.5\%$ upside from Rs. 160), sitting inside a defensible **Football Field Valuation Range of Rs. 165–225**. *(Terminology check: **profit margin** is an Income Statement ratio; **margin of safety** is the valuation cushion between Rs. 160 and Rs. 204.)*

## Value Bargain vs. Value Trap: The Skeptical Audit

When a stock trades below *every* valuation method on your Football Field, you face a fork in the road: is it an overlooked **Value Bargain**, or a **Value Trap** where low multiples hide real trouble? Before pulling the trigger on NovaTech, the analyst flags **three Balance Sheet and cash-flow watch items**:

> [!warning] NovaTech's Three Critical Watch Items
> 1. **Rising debt:** Rs. 2,000 cr gross debt (Rs. 1,600 cr net) raises leverage and fixed interest burden above peers.
> 2. **Slowing inventory turnover:** Stock piling up in warehouses ties up cash and hints at soft demand or future markdowns.
> 3. **Weak FY2025 cash conversion:** Actual $FCFE$ of Rs. 420 cr fell **Rs. 90 cr short** of the Rs. 510 cr paid out as dividends.

If those three red flags worsen, optimistic cash-flow forecasts break—pulling the whole Rs. 165–225 range down with them.

---

# 9.7 Experiential Learning Lab: Relative Valuation Workbook Methodology

The Week 9 Excel lab (`AFA1_Week9_Lab_Data.xlsx`) turns NovaTech's entire CCA and synthesis into a live, three-tab model—reinforcing that different multiples measure different claims, a single footnote shifts the entire benchmark, and relative + intrinsic models sanity-check each other.

- **Workbook design:** `ReadMe` explains parameters and color coding (**Yellow** = student formulas, **Blue** = worked templates, **Orange `B4`** = Godavari's one-off adjustment toggle); `Peer Data` holds read-only FY2025 statements; `Value` runs the dynamic calculations.
- **Part A (Peer Multiples):** Builds Market Cap, $\text{EV}$, Normalized Net Profit (linking Godavari via `$B$4`), all four multiples, and the **4-peer `MEDIAN(...)`** row—strictly *excluding NovaTech* so it never contaminates its own benchmark.
- **Part B (Implied Value):** Multiplies peer median equity multiples straight onto NovaTech's per-share stats; for $\text{EV}$ multiples, computes implied $\text{EV}$, bridges back ($\text{EV} - \text{Debt} + \text{Cash}$), and divides by shares to measure the gap vs. Rs. 160.
- **Part C (Synthesis & Footnote Toggle):** Combines DCF, DDM, and CCA multiples via weighted sum (`Rs. 204`), `MIN`, and `MAX`. **The big aha moment:** flip cell `B4` from `180` to `0` (forgetting Godavari's plant closure charge) and the peer median $P/E$ jumps from **$12.75\text{x}$ to $14.00\text{x}$**, inflating NovaTech's implied share price by Rs. 20—from **Rs. 207 to Rs. 227**!

*(And looking ahead: both Week 8's DCF and Week 9's DDM treated 5-year forecasts as pre-supplied inputs—Week 10 builds the linked three-statement financial model that generates them from scratch.)*

---

# Exam Cheat Sheet: Key Points to Write

## Key Terms & Plain-English Meanings

| Term / Acronym | Plain-English Meaning |
| :--- | :--- |
| **CAPM / $k_e$ / $\beta$ / $\text{ERP}$** | Pricing shareholders' required return: safe rate + stock's market-swing multiplier ($\beta$) × equity risk premium ($\text{ERP}$). |
| **Sustainable Growth ($g = b \times \text{ROE}$)** | Max organic dividend/earnings growth from retained profits alone (no new equity or debt). |
| **Gordon Growth Model** | Single-stage perpetual DDM ($D_1/(k_e - g)$); valid only when $g < k_e$. |
| **Two-Stage DDM & $b_{\text{stable}}$** | High-growth phase + mature GDP-like perpetuity where retention shrinks to $g_2/\text{ROE}$ and payout rises. |
| **Trailing ($LTM$) vs. Forward ($NTM$) $P/E$** | Past 12 months' actual earnings vs. next 12 months' forecast; growing firms have lower forward $P/E$. |
| **Enterprise Value ($\text{EV}$)** | True takeover price of core operations: $\text{Market Cap} + \text{Total Debt} - \text{Cash}$ (+ preferred equity). |
| **Pairing Rule** | Match equity value with post-interest metrics ($EPS$, Net Profit, Book Equity) and $\text{EV}$ with pre-interest metrics ($\text{EBITDA}$, $\text{Sales}$). |
| **Trading vs. Transaction Comps** | Public minority share prices vs. private VC/PE/M&A deals (which include control premiums and synergies). |
| **Normalization & Calendarization** | Stripping after-tax one-off charges/gains from footnotes and aligning peer fiscal year-ends to one 12-month window. |
| **Football Field & Value Trap** | Side-by-side chart of every method's valuation range vs. market price; a "value trap" looks cheap only because fundamentals are decaying. |

## If Asked in the Exam

- **Compare DDM vs. $FCFE$ vs. Relative Valuation:** Contrast payout policy (DDM, fails on buybacks / zero dividends / sticky dividends $> FCFE$) vs. potential equity cash (FCFE, fails when cash burn is negative) vs. market benchmarking (CCA, works when cash flows are negative or for IPOs, but inherits sector bubbles).
- **Explain why raising dividends can lower stock value:** Show the Gordon Growth mechanism—when $\text{ROE} > k_e$, retaining cash compounds higher inside the firm than shareholders can earn outside, so a higher payout shrinks $g$ and lowers $P_0$ (NovaTech: $63\% \to 70\%$ payout drops value from Rs. 243 to Rs. 191).
- **Justify using $\text{EV/EBITDA}$ over $P/E$:** Walk through the **Firm X vs. Firm Y** leverage distortion intuition, state the **Pairing Rule**, note why $\text{EBITDA}$ strips financing/tax/non-cash differences, and always mention its weakness (ignores $\text{CapEx}$).
- **Outline the institutional CCA process:** Cite the 4-stage peer funnel (business model, size, growth, leverage), footnote normalization & LTM alignment, excluding the target from the **peer median**, and bridging $\text{EV}$ back to Equity Value. Mention control premiums/synergies when contrasting M&A deals vs. public peers.
- **Reconcile diverging valuation outputs:** Frame disagreement as diagnostic information (DCF ceiling vs. DDM payout floor vs. profit vs. asset multiples), explain conviction-based weighting + Football Field visualization, and finish with the **Value Bargain vs. Value Trap** watch-item audit (debt, inventory turnover, $FCFE$ vs. dividends).

## Common Traps to Avoid

- **Using $D_0$ instead of $D_1$ (or letting $g \ge k_e$) in Gordon Growth:** Always grow the just-paid dividend forward one year, and confirm $g < k_e$ so the denominator stays positive and finite.
- **Violating the Pairing Rule:** Never divide $\text{EV}$ by Net Profit or Market Cap by $\text{EBITDA}$—that mixes mismatched claims.
- **Forgetting to normalize footnotes or exclude the target:** Leaving Godavari's Rs. 180 cr one-off charge in (or putting NovaTech inside the `MEDIAN` range) corrupts the entire peer benchmark.
- **Confusing look-alike terms:** Profit margin (Income Statement ratio) $\neq$ margin of safety (valuation cushion); valuation multiple $\neq$ DuPont Equity Multiplier; intangible amortization $\neq$ loan principal amortization; raw share price $\neq$ cheapness.
