# 9.1 The Valuation Landscape, Cost of Equity, and Single-Stage DDM

Imagine you have just finished a rigorous five-year discounted cash flow (DCF) model for **NovaTech Ltd**, and your spreadsheet spits out an intrinsic value of $\text{Rs. } 224$ per share. Excited, you pull up the National Stock Exchange (NSE) ticker—only to see NovaTech trading at $\text{Rs. } 160$. A glaring $\text{Rs. } 64$ gap separates your model from the market. What do you do? Do you immediately declare the stock a massive bargain, or do you pause and wonder whether your cash flow projections were overly optimistic?

This exact puzzle is why professional equity analysts never rely on a single valuation model. Every valuation method views the business through a slightly different lens, carrying its own implicit assumptions and blind spots. Instead of trusting a single point estimate, institutional analysts triangulate across multiple frameworks—checking intrinsic cash flow models against direct shareholder payout models and market-based peer multiples—to build a defensible valuation range.

## The Three Pillars of Corporate Valuation

Before diving into formulas, it helps to step back and map out the three fundamental ways analysts value an operating business:

1. **Intrinsic (Cash Flow) Valuation:** You look inward at the company's own expected future cash flows and discount them back to today at a risk-adjusted rate. This pillar splits into two branches:
   - *Discounted Cash Flow (DCF):* Discounts the cash flows the business can *generate*—either Free Cash Flow to the Firm ($FCFF$) for all capital providers or Free Cash Flow to Equity ($FCFE$) for equity holders alone.
   - *Dividend Discount Models (DDM):* Discounts the actual cash flows *distributed* directly to shareholders as dividends.
2. **Relative (Comparable) Valuation:** Rather than forecasting your own cash flows decades into the future, you look outward at how public or private markets currently price comparable competitors per rupee of revenue, operating profit ($\text{EBITDA}$), net earnings, or book value.
3. **Liquidation (Asset-Based) Valuation:** Used primarily when a company approaches bankruptcy or financial distress. Rather than valuing the firm as a going concern, you estimate what its physical assets—plant, buildings, and machinery—could be sold for in the market, pay off liabilities, and determine the net residual proceeds to equity investors.

In equity research reports, analysts rarely use liquidation models for healthy firms and rely most heavily on DCF and relative comparables, supplemented by DDM whenever dividend policy is stable and transparent.

## Discount Rate Foundations: CAPM, Beta, and Cash Flow Matching

Whenever you bring future cash flows back to present value, you face a non-negotiable pairing principle: your discount rate must match the exact set of capital providers who have a claim on that cash flow. If you discount $FCFF$ (cash generated from operations minus capital expenditures, available to debt, preferred, and equity holders), you must use the **Weighted Average Cost of Capital ($\text{WACC}$)**. Once you discount explicit $FCFF$ projections (say, years $1$ through $5$) and the year-$5$ terminal value back to $t = 0$ using $(1 + \text{WACC})^t$, you obtain **Enterprise Value ($\text{EV}$)**. To isolate equity value, you strip out non-equity claims and add back cash:

$$
\text{Equity Value} = \text{EV} - \text{Total Debt} - \text{Preferred Equity} + \text{Cash}
$$

By contrast, when you value cash flows belonging exclusively to equity shareholders—such as $FCFE$ or dividends—you must discount directly at the **Cost of Equity ($k_e$)**.

Why is $k_e$ always higher than the return on government bonds, bank fixed deposits, or corporate debt? Because equity holders sit at the very back of the payment queue. A company first pays its employees, then its vendors, then the government in taxes, and then its debt holders. Only whatever remains belongs to equity shareholders. Being last in line means bearing the greatest risk, which demands the highest risk premium.

> [!abstract] Definition: Capital Asset Pricing Model (CAPM)
> Under the Capital Asset Pricing Model, the required rate of return on a company's equity ($k_e$) equals the risk-free rate ($R_f$) plus a company-specific risk premium scaled by its systematic sensitivity ($\beta$) to the broader equity market:
> $$
> k_e = R_f + \beta \cdot (R_m - R_f) = R_f + \beta \cdot \text{ERP}
> $$
> where $R_m$ is the expected return on the broad equity market benchmark (e.g., Nifty 50 or Sensex), $\text{ERP} = R_m - R_f$ is the **Equity Risk Premium** for investing in equities as an asset class, and $\beta$ measures the individual stock's return sensitivity relative to the market benchmark.

Let us unpack the intuition behind those two pieces of the risk premium. Suppose the risk-free rate (or prevailing policy/repo benchmark) is $R_f = 6\%$, and over the past $10\text{--}15$ years the Nifty 50 has delivered an average annual return of $R_m = 12\%$. That $6\%$ spread ($\text{ERP} = 12\% - 6\%$) compensates you simply for holding equities as an asset class rather than a risk-free instrument. However, you are not buying the entire Nifty 50—you are buying a single company like Maruti Suzuki or Reliance Industries. You therefore scale the market premium by **Beta ($\beta$)**, a company-specific volatility multiplier estimated by comparing historical daily returns of the stock against its relevant market benchmark (such as Nifty 50 for Indian stocks or NASDAQ for Apple) over a $1$- to $5$-year window.

> [!example] Example: Estimating Beta via Daily Benchmark Sensitivity (Reliance vs. Nifty 50)
> An analyst wants to build intuition for the $\beta$ of Reliance Industries relative to the Nifty 50 benchmark using a $10$-day sample of daily percentage return movements:
>
> | Day | Nifty 50 Move | Reliance Move |
> | :---: | :---: | :---: |
> | 1 | $+1.0\%$ | $+1.50\%$ |
> | 2 | $-1.0\%$ | $-2.00\%$ |
> | 3 | $-0.5\%$ | $-1.00\%$ |
> | 4 | $+1.5\%$ | $+2.00\%$ |
> | 5 | $+2.0\%$ | $+3.00\%$ |
> | 6 | $+1.0\%$ | $+1.50\%$ |
> | 7 | $+1.5\%$ | $+2.25\%$ |
> | 8 | $+2.0\%$ | $+3.00\%$ |
> | 9 | $-1.0\%$ | $-1.50\%$ |
> | 10 | $-3.0\%$ | $-5.00\%$ |
>
> Compute the daily sensitivity multiple for each day, find the $10$-day average sensitivity, and interpret what a benchmark sensitivity around $1.5\text{x}\text{--}1.6\text{x}$ implies for the stock's cost of equity.

**Solution:**
To see how aggressively Reliance reacts whenever the broader market moves by $1\%$, we divide Reliance's daily percentage change by the Nifty 50's percentage change on each corresponding day:

| Day | Nifty 50 Move | Reliance Move | Daily Sensitivity Multiple |
| :---: | :---: | :---: | :---: |
| 1 | $+1.0\%$ | $+1.50\%$ | $1.50\text{x}$ |
| 2 | $-1.0\%$ | $-2.00\%$ | $2.00\text{x}$ |
| 3 | $-0.5\%$ | $-1.00\%$ | $2.00\text{x}$ |
| 4 | $+1.5\%$ | $+2.00\%$ | $1.33\text{x}$ |
| 5 | $+2.0\%$ | $+3.00\%$ | $1.50\text{x}$ |
| 6 | $+1.0\%$ | $+1.50\%$ | $1.50\text{x}$ |
| 7 | $+1.5\%$ | $+2.25\%$ | $1.50\text{x}$ |
| 8 | $+2.0\%$ | $+3.00\%$ | $1.50\text{x}$ |
| 9 | $-1.0\%$ | $-1.50\%$ | $1.50\text{x}$ |
| 10 | $-3.0\%$ | $-5.00\%$ | $1.67\text{x}$ |

Taking the simple average across these $10$ observations gives:

$$
\bar{\beta}_{10\text{-day}} = \frac{1.50 + 2.00 + 2.00 + 1.33 + 1.50 + 1.50 + 1.50 + 1.50 + 1.50 + 1.67}{10} = \frac{16.00}{10} = 1.60\text{x}
$$

In practice, analysts perform this comparison across a full $1$- to $5$-year history of daily returns (for example, settling around $\beta \approx 1.5\text{x}$). Intuitively, a $\beta$ of $1.5\text{x}\text{--}1.6\text{x}$ tells us that Reliance amplifies broad market swings by roughly $50\%\text{--}60\%$ in either direction. Plugging $\beta = 1.5$ into CAPM with $R_f = 6\%$ and $\text{ERP} = 6\%$ raises the required return on equity to $k_e = 6\% + 1.5(6\%) = 15\%$, compensating investors for taking on greater volatility than the Nifty 50 itself. $\blacksquare$

## The General Dividend Discount Model

With $k_e$ in hand, let us turn to our first new valuation engine: the **Dividend Discount Model (DDM)**. Ask yourself a simple question: if you buy one share of stock today and hold it for $N$ years, where does the actual cash in your brokerage account come from? There are only two sources—the annual dividends paid while you own the share, and the cash price you receive when you eventually sell it.

Consider NovaTech Ltd, which earns $\text{Rs. } 16.20$ per share. Management distributes $63\%$ of those earnings ($\text{Rs. } 10.20$ per share) as cash dividends and retains the remaining $37\%$ to reinvest in the business. Under project-finance present value logic, the fair value of that share today is simply the discounted sum of every cash inflow you expect to receive over your holding horizon.

> [!abstract] Definition: General Multi-Year Dividend Discount Model (DDM)
> For an investor with a finite holding period of $N$ years and a required return on equity $k_e$, the intrinsic value $P_0$ of an equity share equals the present value of all expected annual dividends $D_1, D_2, \dots, D_N$ plus the present value of the expected terminal sale price $P_N$:
> $$
> P_0 = \sum_{t=1}^{N} \frac{D_t}{(1 + k_e)^t} + \frac{P_N}{(1 + k_e)^N}
> $$

Let us see how this works numerically—and uncover a major practical headache hidden inside the terminal sale price $P_N$.

> [!example] Example: Three-Year Holding Period DDM for ITC Limited
> An investor plans to hold shares of **ITC Limited** for $3$ years and requires a rate of return of $k_e = 12\%$. Expected dividends are $D_1 = \text{Rs. } 15$ in Year $1$, $D_2 = \text{Rs. } 16$ in Year $2$, and $D_3 = \text{Rs. } 17$ in Year $3$, alongside an expected terminal sale price of $P_3 = \text{Rs. } 459$ at the end of Year $3$.
>
> Calculate the intrinsic value of ITC Limited today and determine what proportion of total value comes from the terminal Year-$3$ cash flows.

**Solution:**
We discount each year's expected cash inflow back to today ($t = 0$) at $k_e = 12\%$:

$$
\begin{aligned}
PV_1 &= \frac{D_1}{(1 + 0.12)^1} = \frac{15}{1.12} = \text{Rs. } 13.39 \\
PV_2 &= \frac{D_2}{(1 + 0.12)^2} = \frac{16}{1.2544} = \text{Rs. } 12.76 \\
PV_3 &= \frac{D_3 + P_3}{(1 + 0.12)^3} = \frac{17 + 459}{1.404928} = \frac{476}{1.404928} = \text{Rs. } 338.81
\end{aligned}
$$

Summing the three present values gives ITC's intrinsic value:

$$
P_0 = 13.39 + 12.76 + 338.81 = \text{Rs. } 364.96 \approx \text{Rs. } 365
$$

Look closely at where that value came from: the discounted Year-$3$ payoff ($\text{Rs. } 338.81$, of which $\text{Rs. } 326.71$ is the terminal sale price $P_3$ alone) accounts for roughly $90\%$ of the entire valuation ($326.71 / 364.96 = 89.5\%$, and $92.8\%$ including $D_3$). That immediately reveals the catch with finite-horizon DDMs: nearly all of your answer depends on guessing the future sale price $P_N$. $\blacksquare$

Let us reinforce this exact limitation with a second holding-period example from the review session before resolving it with a perpetuity framework.

> [!example] Example: Two-Year Holding Period DDM vs. Perpetual Gordon Growth Valuation
> Consider a stock currently trading at $\$100$ that just paid an annual dividend of $D_0 = \$5$ (a $5\%$ dividend yield). Your required return on equity is $k_e = 12\%$.
>
> 1. **Finite Holding Period:** Suppose dividends grow at $10\%$ per year for $2$ years and you expect to sell the share at the end of Year $2$ for $P_2 = \$120$. Compute the share's intrinsic value $P_0$.
> 2. **Perpetuity Alternative:** Recognizing that predicting $P_2 = \$120$ reliably in public markets is nearly impossible, suppose instead that long-term industry demand (such as passenger vehicle growth in India) supports a constant perpetual dividend growth rate of $g = 7\%$ forever. Re-value the share using the constant-growth perpetuity model.

**Solution:**
1. **Two-Year Holding Period DDM:**
   First, we project the dividends for Years $1$ and $2$ at $10\%$ growth:
   $$
   \begin{aligned}
   D_1 &= 5.00 \times 1.10 = \$5.50 \\
   D_2 &= 5.50 \times 1.10 = \$6.05
   \end{aligned}
   $$
   Discounting $D_1$ and the combined Year-$2$ cash flow ($D_2 + P_2 = \$6.05 + \$120 = \$126.05$) at $k_e = 12\%$:
   $$
   \begin{aligned}
   P_0 &= \frac{5.50}{1.12} + \frac{6.05 + 120.00}{(1.12)^2} \\
       &= 4.91 + \frac{126.05}{1.2544} = 4.91 + 100.49 = \$105.40
   \end{aligned}
   $$
   Again, over $95\%$ of the value hinges on the assumed Year-$2$ sale price of $\$120$—a number you simply cannot know with certainty in live equity markets (just as you cannot reliably know where Maruti Suzuki, trading at $\text{Rs. } 10{,}000$ today, will trade two years from now).

2. **Constant-Growth Perpetuity (Gordon Growth) Valuation:**
   Rather than guessing a future resale price, we treat the equity as an infinite stream of dividends growing at $g = 7\%$ per year. Next year's expected dividend is $D_1 = D_0(1 + g) = 5.00 \times 1.07 = \$5.35$. Dividing by the spread between cost of equity and growth gives:
   $$
   P_0 = \frac{D_0(1 + g)}{k_e - g} = \frac{5.35}{0.12 - 0.07} = \frac{5.35}{0.05} = \$107.00
   $$
   By anchoring the valuation to long-term economic growth drivers (such as low vehicle penetration in India—roughly $10\text{--}20\%$ of households compared to $80\text{--}90\%$ in the US—plus replacement upgrades), we eliminate the need to guess a short-term exit price. $\blacksquare$

## Sustainable Growth Rate and the Gordon Growth Model

How does the perpetual model above actually work mathematically, and where does the growth rate $g$ come from? To understand the perpetuity bridge, recall how a **preferred share** is valued: preferred stock pays a *fixed* dividend $D$ forever with zero growth, so its present value is simply $P_{\text{pref}} = D / k_p$ (for example, a $\$5$ preferred dividend at an $8\%$ required rate is worth $5 / 0.08 = \$62.50$). Common equity differs in one critical respect: common dividends are not fixed—they **grow** over time as the company reinvests retained profits back into the business.

Where does sustainable dividend growth originate? When a company keeps a fraction $b$ of its earnings (the **retention ratio**, where $b = 1 - \text{Payout Ratio}$) and reinvests those rupees into projects earning its **Return on Equity ($\text{ROE}$)**, the equity base—and hence future earnings and dividends—expands organically at the product of those two numbers.

> [!abstract] Definition: Sustainable Growth Rate ($g$)
> The **sustainable dividend growth rate** is the maximum annual rate at which a firm can grow its earnings and dividends organically from retained profits without issuing new equity or altering its capital structure:
> $$
> g = b \times \text{ROE} = (1 - \text{Payout Ratio}) \times \text{ROE}
> $$

Applying this to **NovaTech Ltd**, management retains $b = 37\%$ ($0.370$) of earnings and achieves an $\text{ROE}$ of $25.3\%$. Multiplying the two yields:

$$
g = 0.370 \times 0.253 = 0.09361 \approx 9.4\% \text{ per year}
$$

If we assume dividends grow forever at this constant rate $g$, the infinite geometric series $\sum_{t=1}^{\infty} \frac{D_1 (1 + g)^{t-1}}{(1 + k_e)^t}$ collapses into one of the most famous closed-form expressions in finance.

> [!theorem] The Gordon Growth Model (Single-Stage Constant-Growth DDM)
> If dividends are expected to grow at a constant perpetual rate $g$ strictly less than the cost of equity $k_e$, the intrinsic value of an equity share is:
> $$
> P_0 = \frac{D_1}{k_e - g} = \frac{D_0 (1 + g)}{k_e - g}, \quad \text{subject to } g < k_e
> $$

> [!warning] The Strict Mathematical Convergence Boundary ($g < k_e$)
> The Gordon Growth Model is mathematically valid **only** when $g < k_e$. If $g$ approaches $k_e$, the denominator $(k_e - g)$ approaches zero and $P_0$ explodes toward infinity (an invalid valuation asymptote). If $g > k_e$, the denominator turns negative, yielding a nonsensical negative share price because the infinite sum diverges.

Let us apply the Gordon Growth Model to NovaTech and run two illuminating stress tests: a small drop in growth, and a deliberate shift in management's dividend payout policy.

> [!example] Example: Gordon Growth Valuation, Growth Sensitivity, and Capital Allocation Shift for NovaTech Ltd
> **NovaTech Ltd** currently trades at $\text{Rs. } 160$ per share on the NSE. Its current earnings per share are $EPS_0 = \text{Rs. } 16.20$, its current annual dividend is $D_0 = \text{Rs. } 10.20$ ($63\%$ payout ratio, $37\%$ retention ratio), its $\text{ROE}$ is $25.3\%$, and its cost of equity is $k_e = 14\%$.
>
> 1. **Base Case:** Calculate NovaTech's sustainable growth rate $g$ and intrinsic value $P_0$ under the Gordon Growth Model. Compare this to its market price of $\text{Rs. } 160$.
> 2. **Growth Sensitivity:** Recalculate $P_0$ if NovaTech's perpetual growth rate drops modestly from $9.4\%$ to $8.0\%$.
> 3. **Capital Allocation Shift:** Suppose management increases the dividend payout ratio from $63\%$ to $70\%$ while $\text{ROE}$ stays at $25.3\%$. Compute the new sustainable growth rate and the resulting intrinsic value $P_0$. Explain why paying shareholders *more* cash today lowers the stock's value.

**Solution:**
1. **Base Case Valuation:**
   From NovaTech's retention ratio ($b = 0.370$) and $\text{ROE}$ ($25.3\%$), the sustainable growth rate is $g = 0.370 \times 0.253 = 9.4\%$. Next year's expected dividend is:
   $$
   D_1 = D_0 (1 + g) = 10.20 \times 1.094 = \text{Rs. } 11.16
   $$
   Dividing by the return spread $(k_e - g) = 14\% - 9.4\% = 4.6\%$:
   $$
   P_0 = \frac{11.16}{0.14 - 0.094} = \frac{11.16}{0.046} = \text{Rs. } 242.61 \approx \text{Rs. } 243
   $$
   At $\text{Rs. } 243$ versus a market price of $\text{Rs. } 160$, NovaTech appears substantially undervalued—providing an apparent margin of safety, *provided* perpetual $9.4\%$ growth is actually realistic.

2. **Growth Sensitivity ($g = 8.0\%$):**
   If perpetual growth slips by just $1.4$ percentage points to $8.0\%$, next year's dividend edges down slightly to $D_1 = 10.20 \times 1.08 = \text{Rs. } 11.02$, while the denominator widens from $4.6\%$ to $6.0\%$:
   $$
   P_0 = \frac{11.02}{0.14 - 0.08} = \frac{11.02}{0.06} = \text{Rs. } 183.67 \approx \text{Rs. } 184
   $$
   Notice the extreme leverage in that denominator: a mere $1.4$ percentage point reduction in $g$ wipes $\text{Rs. } 59$ (nearly a quarter of total value!) off the stock.

3. **Capital Allocation Shift (Payout $= 70\%$):**
   Raising the payout ratio to $70\%$ boosts immediate current dividends to $D_0' = 0.70 \times 16.20 = \text{Rs. } 11.34$, but cuts retention to $b' = 1 - 0.70 = 30\%$. Sustainable growth therefore falls to:
   $$
   g' = 0.30 \times 25.3\% = 7.59\% \approx 7.6\%
   $$
   Next year's dividend becomes $D_1' = 11.34 \times 1.076 = \text{Rs. } 12.20$, and the wider denominator ($14\% - 7.6\% = 6.4\%$) pulls intrinsic value down to:
   $$
   P_0' = \frac{12.20}{0.14 - 0.076} = \frac{12.20}{0.064} = \text{Rs. } 190.65 \approx \text{Rs. } 191
   $$
   Why did paying shareholders *more* cash today destroy $\text{Rs. } 52$ of value per share? Because NovaTech earns a stellar $\text{ROE}$ of $25.3\%$, far above investors' required return of $k_e = 14\%$. Every rupee management retains compounds inside the business at $25.3\%$, whereas every rupee paid out is forced to earn only $14\%$ elsewhere. When $\text{ROE} > k_e$, reinvestment creates far more long-term wealth than higher immediate payouts. $\blacksquare$

---

# 9.2 Multi-Stage Dividend Discount Models and the Shift to FCFE

In Section 9.1, the Gordon Growth Model valued NovaTech at $\text{Rs. } 243$ per share by assuming $9.4\%$ growth *forever*. Pause and test that assumption against economic reality: can a consumer electronics manufacturer really grow at $9.4\%$ per year indefinitely inside an economy growing at $5\%$?

## Economic Reality: Why High Growth Cannot Last Forever

No company can outgrow the broader economy forever—if it did, elementary compounding guarantees it would eventually become larger than the entire country's GDP! Real businesses evolve through a corporate life cycle: an initial phase of rapid expansion fueled by high reinvestment, followed by competitive saturation and a transition toward mature, economy-level growth.

Assuming perpetual high growth systematically inflates intrinsic value. To model a real company's life cycle faithfully, we step down from a single-stage perpetuity to a **Two-Stage Dividend Discount Model**.

## The Two-Stage Dividend Discount Model

A two-stage DDM splits a company's future into two economically distinct phases:

- **Stage 1 (Explicit High-Growth Phase, Years $1$ through $N$):** We forecast and discount each annual dividend explicitly while the business grows at its elevated rate $g_1$.
- **Stage 2 (Mature Stable-Growth Phase, Year $N+1$ onward):** Once growth slows to a realistic perpetual rate $g_2$ ($g_2 < k_e$), we capture *all* remaining dividends from Year $N+1$ to infinity as a single **Terminal Price ($P_N$)** using the Gordon Growth Model, and then discount $P_N$ back $N$ years to today.

> [!theorem] The Two-Stage Dividend Discount Model
> For a firm growing at a high rate $g_1$ over an explicit $N$-year horizon before transitioning to a perpetual stable growth rate $g_2 < k_e$, intrinsic equity value is:
> $$
> P_0 = \sum_{t=1}^{N} \frac{D_t}{(1 + k_e)^t} + \frac{P_N}{(1 + k_e)^N}, \qquad \text{where } P_N = \frac{D_{N+1}}{k_e - g_2}
> $$

There is a crucial economic consistency step at the transition into Stage 2 that amateurs frequently miss. When growth slows down from $g_1$ to $g_2$, the company no longer needs to retain as much profit to fund expansion! Rearranging the sustainable growth identity $g_2 = b_{\text{stable}} \times \text{ROE}$ tells us the exact retention ratio needed in maturity:

$$
b_{\text{stable}} = \frac{g_2}{\text{ROE}} \implies \text{Stable Payout Ratio} = 1 - \frac{g_2}{\text{ROE}}
$$

As growth moderates, the payout ratio naturally steps up—releasing extra cash to shareholders in Year $N+1$ and beyond. Let us walk through NovaTech's full two-stage valuation to see every piece click into place.

> [!example] Example: Two-Stage Dividend Discount Model for NovaTech Ltd
> Re-value **NovaTech Ltd** using a realistic two-stage life cycle:
> - Current metrics: $EPS_0 = \text{Rs. } 16.20$, $D_0 = \text{Rs. } 10.20$ ($63\%$ initial payout), $\text{ROE} = 25.3\%$, $k_e = 14\%$.
> - **Stage 1 (Years $1\text{--}5$):** Dividends and earnings grow at $g_1 = 9.4\%$ per year.
> - **Stage 2 (Year $6$ onward):** Growth slows permanently to $g_2 = 5.0\%$ per year, while $\text{ROE}$ remains $25.3\%$ and the payout ratio adjusts accordingly.
>
> Compute:
> 1. The present value of Stage 1 explicit dividends (Years $1\text{--}5$).
> 2. The required stable retention ratio, stable payout ratio, Year-$6$ dividend $D_6$, and terminal price $P_5$.
> 3. The present value of $P_5$, total fair value $P_0$, and the percentage of total value attributable to the terminal price.

**Solution:**
1. **Stage 1 — Explicit High-Growth Dividends (Years $1\text{--}5$):**
   We compound $D_0 = \text{Rs. } 10.20$ forward at $g_1 = 9.4\%$ and discount each payment back to $t = 0$ at $k_e = 14\%$:

   | Year ($t$) | Projected Dividend $D_t = D_0 (1.094)^t$ | Discount Factor $(1.14)^t$ | Present Value $PV(D_t)$ |
   | :---: | :---: | :---: | :---: |
   | 1 | $\text{Rs. } 11.16$ | $1.1400$ | $\text{Rs. } 9.79$ |
   | 2 | $\text{Rs. } 12.21$ | $1.2996$ | $\text{Rs. } 9.39$ |
   | 3 | $\text{Rs. } 13.36$ | $1.4815$ | $\text{Rs. } 9.01$ |
   | 4 | $\text{Rs. } 14.61$ | $1.6890$ | $\text{Rs. } 8.65$ |
   | 5 | $\text{Rs. } 15.98$ | $1.9254$ | $\text{Rs. } 8.30$ |
   | **Total Stage 1 PV** | | | **$\text{Rs. } 45.15$** |

   Summing the five explicit discounted dividends produces $\text{Rs. } 45.15$ per share.

2. **Stage 2 — Stable-Phase Payout and Terminal Price ($P_5$):**
   To sustain $g_2 = 5.0\%$ growth at an $\text{ROE}$ of $25.3\%$, NovaTech needs far less retained profit:
   $$
   b_{\text{stable}} = \frac{g_2}{\text{ROE}} = \frac{5.0\%}{25.3\%} = 19.76\% \approx 19.8\%
   $$
   Consequently, NovaTech's dividend payout ratio rises from $63\%$ to $1 - 0.1976 = 80.24\% \approx 80.2\%$ in the stable phase.

   Next, we project earnings to Year $6$:
   $$
   \begin{aligned}
   EPS_5 &= 16.20 \times (1.094)^5 = \text{Rs. } 25.39 \\
   EPS_6 &= EPS_5 \times (1 + g_2) = 25.39 \times 1.05 = \text{Rs. } 26.66
   \end{aligned}
   $$
   Applying the stable $80.2\%$ payout ratio yields the Year-$6$ dividend:
   $$
   D_6 = 26.66 \times 0.8024 \approx \text{Rs. } 21.39
   $$
   Using the Gordon Growth Model at Year $5$ with a return spread of $k_e - g_2 = 14\% - 5\% = 9\%$:
   $$
   P_5 = \frac{D_6}{k_e - g_2} = \frac{21.39}{0.09} \approx \text{Rs. } 237.75
   $$

3. **Present Value of Terminal Price and Total Fair Value:**
   Remember that $P_5 = \text{Rs. } 237.75$ sits five years in the future—we must discount it back to today at $14\%$:
   $$
   PV(P_5) = \frac{237.75}{(1.14)^5} = \frac{237.75}{1.9254} \approx \text{Rs. } 123.40
   $$
   Adding Stage 1 and Stage 2 together gives NovaTech's two-stage DDM fair value:
   $$
   P_0 = 45.15 + 123.40 = \text{Rs. } 168.55 \approx \text{Rs. } 169 \text{ per share}
   $$
   Look at the composition: the discounted terminal price ($\text{Rs. } 123.40$) accounts for $123.40 / 168.55 \approx 73\%$ of the total valuation! Moreover, stepping growth down to a realistic $5\%$ cut our DDM estimate from $\text{Rs. } 243$ down to a conservative floor of $\text{Rs. } 169$—much closer to the $\text{Rs. } 160$ market price. $\blacksquare$

## Terminal Value Dominance and Asymmetric Sensitivity

Notice a recurring theme across both our ITC holding-period example ($90\%$) and NovaTech's two-stage DDM ($73\%$): the **terminal price dominates total valuation**. Because it carries such immense weight, tiny tweaks to the long-term growth rate $g_2$ create dramatic valuation swings.

For example, in our ITC benchmark, nudging the assumed long-term perpetual growth rate by just $2$ percentage points—from $7\%$ to $9\%$—rockets intrinsic value from $\text{Rs. } 364$ all the way to $\text{Rs. } 618$ (a $70\%$ surge!). Why does the formula behave so violently? Look at the Gordon denominator $\frac{1}{k_e - g_2}$. It produces **asymmetric, nonlinear sensitivity**: as $g_2$ creeps closer to $k_e$, the denominator shrinks rapidly toward zero, causing valuation to curve sharply upward.

> [!note] Models Are Sensitivity Engines, Not Objective Truth
> A valuation model is never an oracle of objective truth. It is a highly sensitive output engine whose answer depends entirely on the credibility of your long-term terminal assumptions. That is why every terminal value calculation must be accompanied by rigorous sensitivity testing across plausible ranges of $g_2$ and $k_e$.

## When Dividends Mislead: Auditing Payouts Against FCFE

Even with a clean two-stage DDM, there is a deeper fundamental trap: **dividends are discretionary board decisions, not cash flow facts.** A board of directors can choose to keep raising dividends to please investors even when the underlying business is generating less cash!

Take **NovaTech Ltd** in FY2025 as a textbook warning. NovaTech's total dividends climbed steadily to $\text{Rs. } 510\text{ crore}$ ($\text{Rs. } 10.20 \times 50\text{ crore shares}$), yet its actual **Free Cash Flow to Equity ($FCFE$)** dropped to just $\text{Rs. } 420\text{ crore}$. Paying out $\text{Rs. } 90\text{ crore}$ more than equity cash generation forces the company to drain cash reserves or borrow money just to sustain its dividend—a policy that cannot continue indefinitely and threatens the validity of a pure DDM!

More broadly, dividend discount models break down in three common real-world situations:

1. **Share Buybacks:** Many modern corporations return billions of rupees to shareholders via stock repurchases rather than cash dividends, bypassing dividend metrics entirely.
2. **High-Growth Reinvestors:** Fast-growing technology firms reinvest $100\%$ of earnings back into expansion and pay zero dividends, causing DDM to output a meaningless value of $\text{Rs. } 0$.
3. **Erratic or Unsustainable Payouts:** Companies with volatile dividend histories or payouts exceeding $FCFE$ distort discounted dividend projections.

This gives us a clean diagnostic distinction: **DDM evaluates payout policy, whereas $FCFE$ evaluates fundamental cash generation capacity.** Use the following selection guide when deciding between the two:

| Model | What It Measures | Ideal Company Profile | When It Breaks Down |
| :--- | :--- | :--- | :--- |
| **DDM** | Discretionary cash distributed to equity holders (payout policy) | Mature utilities, large banks, and steady dividend payers whose payouts align closely with cash generation | Zero-dividend growth firms, buyback-heavy firms, erratic or reserve-draining payouts (Dividends $> FCFE$) |
| **FCFE (DCF)** | Underlying cash available to equity holders after CapEx and debt service | High-growth tech firms, buyback-heavy corporations, firms with unsustainable or irregular dividend policies | Early-stage cash-burning firms (e.g., Zomato, Flipkart during heavy customer acquisition) where $FCFE < 0$ |

> [!summary] Three-Step Disciplined Intrinsic Equity Workflow
> 1. **Audit Sustainability:** Always compare historical dividends against $FCFE$ before trusting a DDM.
> 2. **Model Realistic Life Cycles:** Project multi-stage growth transitions rather than perpetual high growth, adjusting payout ratios in maturity via $b_{\text{stable}} = g_2 / \text{ROE}$.
> 3. **Stress-Test Terminal Value:** Calculate terminal value with conservative $g_2$ assumptions and run sensitivity tables on $(k_e, g_2)$.

And what if *both* dividends and free cash flows are negative—as happens with aggressive early-stage startups burning cash to win market share? Discounting negative cash flows yields a useless negative equity value. That is precisely when analysts pivot to **Relative Valuation and Market Multiples**.

---

# 9.3 Equity Price Multiples: P/E and P/B

Walk onto Wall Street or Dalal Street, and you will rarely hear traders quote full ten-year DCF models in everyday conversation. Instead, stocks are discussed in the universal shorthand of **valuation multiples**—such as "trading at $15$ times earnings" or "$2.5$ times book." Multiples allow analysts to benchmark how the broader market currently prices profitability, net assets, or revenue across peer companies without building complex multi-period cash flow forecasts.

## Why Raw Share Prices Obscure Relative Value

A classic beginner mistake is judging whether a stock is "expensive" or "cheap" by looking at its raw rupee share price. Share price by itself means almost nothing because it depends arbitrarily on how many shares a company happens to have issued. To compare two businesses fairly, we must **scale market price by a core fundamental metric** such as earnings per share.

> [!example] Example: Why Raw Share Prices Mislead — Comparing Company A and Company B
> Two firms operate in the same industry:
> - **Company A** trades at a share price of $\text{Rs. } 160$ and generates earnings per share of $EPS = \text{Rs. } 16.20$.
> - **Company B** trades at a share price of $\text{Rs. } 85$ and generates earnings per share of $EPS = \text{Rs. } 5.67$.
>
> Which stock is genuinely cheaper per rupee of profit?

**Solution:**
Looking at raw share prices alone, Company A ($\text{Rs. } 160$) looks nearly twice as expensive as Company B ($\text{Rs. } 85$). Normalizing both prices onto a unified per-rupee-of-profit scale via the Price-to-Earnings ($P/E$) ratio flips that conclusion completely:

$$
\begin{aligned}
\text{P/E}_A &= \frac{160.00}{16.20} = 9.88 \approx 9.9\text{x} \\
\text{P/E}_B &= \frac{85.00}{5.67} = 14.99 \approx 15.0\text{x}
\end{aligned}
$$

Company A costs just $\text{Rs. } 9.90$ for every rupee of annual earnings, whereas Company B costs $\text{Rs. } 15.00$ per rupee of earnings. The higher-priced stock is actually substantially cheaper on a fundamental basis. $\blacksquare$

## Price-to-Earnings (P/E) and Price-to-Book (P/B)

Let us formalize the two workhorse **equity price multiples**—both of which place an equity value measure in the numerator and an equity fundamental in the denominator.

> [!abstract] Definition: Price-to-Earnings (P/E) and Price-to-Book (P/B) Ratios
> 1. **Price-to-Earnings ($\text{P/E}$):**
>    $$
>    \text{P/E} = \frac{\text{Share Price}}{\text{EPS}} = \frac{\text{Market Capitalization}}{\text{Net Profit}}, \qquad \text{where } \text{EPS} = \frac{\text{Net Profit}}{\text{Shares Outstanding}}
>    $$
> 2. **Price-to-Book ($\text{P/B}$):**
>    $$
>    \text{P/B} = \frac{\text{Share Price}}{\text{BVPS}} = \frac{\text{Market Capitalization}}{\text{Shareholders' Equity}}, \qquad \text{where } \text{BVPS} = \frac{\text{Shareholders' Equity}}{\text{Shares Outstanding}}
>    $$

Notice that whether you compute these ratios on a per-share basis or a total company basis, the share count cancels cleanly—giving the exact same multiple.

Timing matters enormously for $P/E$:
- **Trailing $P/E$** uses known, audited historical earnings over the **last $12$ months (LTM)**. It is factual, but backward-looking.
- **Forward $P/E$** uses analyst consensus earnings forecasts for the **upcoming $12$ months (NTM)**. Because equity markets price the future, forward $P/E$ is lower than trailing $P/E$ whenever earnings are expected to grow—though it introduces forecast risk.

## Fundamental Identities: Linking Multiples to ROE, Growth, and Risk

Multiples are not detached from intrinsic valuation—in fact, they are mathematically anchored to the exact same fundamentals ($\text{ROE}$, growth $g$, payout policy, and cost of equity $k_e$) that drive our Gordon Growth Model! Two algebraic identities prove this connection.

> [!theorem] Fundamental Equity Multiple Identities
> 1. **The $\text{P/B}\text{--}\text{P/E}\text{--}\text{ROE}$ Identity:**
>    Because $\text{ROE} = \frac{\text{Net Profit}}{\text{Shareholders' Equity}} = \frac{\text{EPS}}{\text{BVPS}}$, multiplying $\text{P/E}$ by $\text{ROE}$ cancels $\text{EPS}$ algebraically:
>    $$
>    \text{P/B} = \frac{P}{\text{BVPS}} = \frac{P}{\text{EPS}} \times \frac{\text{EPS}}{\text{BVPS}} = \text{P/E} \times \text{ROE}
>    $$
> 2. **Justified Trailing $\text{P/E}$ (from the Gordon Growth Model):**
>    Dividing both sides of the constant-growth model $P_0 = \frac{D_0 (1 + g)}{k_e - g}$ by current earnings $E_0$ links the fair $P/E$ directly to payout, growth, and risk:
>    $$
>    \text{Justified Trailing P/E} = \frac{P_0}{E_0} = \frac{\text{Payout Ratio} \times (1 + g)}{k_e - g}
>    $$

Unpack that second equation—it answers the timeless investor question, *"What actually drives a company's P/E multiple?"*
- **Higher expected growth ($g$)** increases the numerator and shrinks the denominator, driving a **higher $P/E$**.
- **Higher perceived risk** raises the cost of equity ($k_e$), widening the denominator and driving a **lower $P/E$**.

Let us test both identities on **NovaTech Ltd** and compare it with its largest peer, **VoltEdge Ltd**.

> [!example] Example: Trailing vs. Forward P/E, Book Value Identity, and Justified P/E for NovaTech Ltd
> For FY2025, **NovaTech Ltd** has a share price of $\text{Rs. } 160$, $50\text{ crore}$ shares outstanding, Net Profit of $\text{Rs. } 810\text{ crore}$ ($EPS_0 = \text{Rs. } 16.20$), Shareholders' Equity of $\text{Rs. } 3{,}200\text{ crore}$, payout ratio $63\%$ ($10.20 / 16.20 = 62.96\%$), sustainable growth $g = 9.4\%$ (giving expected forward $EPS_1 = \text{Rs. } 17.72$), and $k_e = 14\%$. Its largest peer, **VoltEdge Ltd**, has an $\text{ROE}$ of $18.0\%$, a $P/E$ of $15.0\text{x}$, and a $P/B$ of $2.70\text{x}$.
>
> 1. Compute NovaTech's trailing $P/E$, forward $P/E$, book value per share ($\text{BVPS}$), and $P/B$ ratio.
> 2. Verify the $\text{P/B} = \text{P/E} \times \text{ROE}$ identity for NovaTech.
> 3. Calculate NovaTech's justified trailing $P/E$ and compare it to its actual market $P/E$ and unadjusted peer average ($14.1\text{x}$).
> 4. Explain the paradox of why VoltEdge commands a *higher* $P/B$ than NovaTech despite generating a *lower* $\text{ROE}$.

**Solution:**
1. **Trailing $P/E$, Forward $P/E$, $\text{BVPS}$, and $P/B$:**
   $$
   \begin{aligned}
   \text{Trailing P/E} &= \frac{160.00}{16.20} = 9.88 \approx 9.9\text{x} \\
   \text{Forward P/E} &= \frac{160.00}{17.72} = 9.03 \approx 9.0\text{x} \\
   \text{BVPS} &= \frac{3{,}200\text{ crore}}{50\text{ crore}} = \text{Rs. } 64.00 \\
   \text{P/B} &= \frac{160.00}{64.00} = 2.50\text{x}
   \end{aligned}
   $$
   As expected for a growing business, forward $P/E$ ($9.0\text{x}$) sits below trailing $P/E$ ($9.9\text{x}$).

2. **Verifying the $\text{P/B} = \text{P/E} \times \text{ROE}$ Identity:**
   NovaTech's exact $\text{ROE}$ is $810 / 3{,}200 = 25.3125\%$ ($\approx 25.3\%$). Multiplying by trailing $P/E$:
   $$
   \text{P/E} \times \text{ROE} = 9.8765 \times 0.253125 = 2.50\text{x} = \text{P/B}
   $$
   The identity holds to the exact decimal.

3. **Justified Trailing $P/E$:**
   Using NovaTech's payout ratio ($0.6296$), sustainable growth ($g = 9.4\%$), and cost of equity ($k_e = 14\%$):
   $$
   \text{Justified Trailing P/E} = \frac{0.6296 \times (1 + 0.094)}{0.14 - 0.094} = \frac{0.6888}{0.046} = 14.97 \approx 15.0\text{x}
   $$
   NovaTech's fundamentals justify a $15.0\text{x}$ multiple—closely aligned with the raw tech peer average of $14.1\text{x}$—yet the market prices it at just $9.9\text{x}$, signaling a steep relative discount that warrants deeper investigation.

4. **The NovaTech vs. VoltEdge $P/B$ Paradox:**
   Normally, a company with a much higher $\text{ROE}$ ($25.3\%$ for NovaTech vs. $18.0\%$ for VoltEdge) should trade at a higher $P/B$. Yet VoltEdge trades at $2.70\text{x}$ book compared to NovaTech's $2.50\text{x}$. The identity $\text{P/B} = \text{P/E} \times \text{ROE}$ reveals why immediately:
   $$
   \begin{aligned}
   \text{VoltEdge P/B} &= 15.0\text{x} \times 18.0\% = 2.70\text{x} \\
   \text{NovaTech P/B} &= 9.88\text{x} \times 25.3\% = 2.50\text{x}
   \end{aligned}
   $$
   VoltEdge's far richer $P/E$ multiple ($15.0\text{x}$ vs. $9.9\text{x}$) more than offsets its lower profitability, lifting its $P/B$ above NovaTech's. $\blacksquare$

## Limitations of Equity Multiples and Systematic Evaluation Workflow

Equity multiples are fast and intuitive, but applying them blindly can lure you straight into a **value trap** (a stock that looks cheap on raw multiples for very real structural reasons). Watch out for four recurring pitfalls:

> [!warning] Four Traps in Equity Price Multiples
> 1. **One-Time Accounting Distortions:** Non-recurring gains or charges artificially inflate or depress reported net profit, skewing raw $P/E$.
> 2. **Negative Earnings:** When a company loses money ($\text{EPS} \le 0$), $P/E$ becomes mathematically meaningless.
> 3. **Capital Structure (Leverage) Distortion:** Borrowing debt alters interest expense, net profit, and $P/E$ without changing a single thing about the company's underlying operating assets.
> 4. **Historical Book Value Blindness:** Accounting book value reflects historical cost and routinely omits modern economic engines such as proprietary algorithms, brand equity, and human talent.

To evaluate equity multiples with institutional discipline, follow a four-step workflow:
1. Compute both trailing and forward multiples.
2. Adjust reported earnings for non-recurring distortions.
3. Estimate the justified $P/E$ from growth, payout, and risk drivers.
4. Cross-check $P/B$ against $\text{ROE}$ to separate genuine bargains from value traps.

---

# 9.4 Enterprise Value (EV) Multiples and Capital Structure Neutrality

One of the sharpest pitfalls we just uncovered is that debt financing distorts the $P/E$ ratio. Imagine two factories sitting side by side, producing identical gadgets and earning identical operating profits—yet one is funded $100\%$ with equity and the other carries heavy bank debt. Should a simple financing choice make one factory look "cheaper" than the other? Let us check the numbers.

## How Financial Leverage Distorts P/E

> [!example] Example: How Financial Leverage Distorts P/E — Firm X vs. Firm Y
> **Firm X** and **Firm Y** are operationally identical businesses: both generate $\text{EBITDA} = \text{Rs. } 100\text{ crore}$ and have an identical total Enterprise Value of $\text{EV} = \text{Rs. } 700\text{ crore}$. Their only difference is capital structure:
> - **Firm X (Unlevered):** Carries $\text{Rs. } 0$ debt, so equity holders own the full $\text{Rs. } 700\text{ crore}$ market cap, and Net Profit is $\text{Rs. } 60\text{ crore}$.
> - **Firm Y (Levered):** Carries $\text{Rs. } 300\text{ crore}$ in debt, leaving equity holders with $\text{Rs. } 400\text{ crore}$ in market cap; after paying interest to lenders, Net Profit falls to $\text{Rs. } 37.5\text{ crore}$.
>
> Compute both $P/E$ and $\text{EV/EBITDA}$ for each firm. Does Firm Y's lower $P/E$ mean it is operationally cheaper?

**Solution:**
First, let us compute the equity multiple ($P/E = \text{Market Cap} / \text{Net Profit}$) for each firm:

$$
\begin{aligned}
\text{P/E}_X &= \frac{700}{60} = 11.67 \approx 11.7\text{x} \\
\text{P/E}_Y &= \frac{400}{37.5} = 10.67 \approx 10.7\text{x}
\end{aligned}
$$

On $P/E$ alone, Firm Y looks a full multiple cheaper than Firm X ($10.7\text{x}$ vs. $11.7\text{x}$). Now switch to the enterprise multiple ($\text{EV/EBITDA}$):

$$
\begin{aligned}
(\text{EV/EBITDA})_X &= \frac{700}{100} = 7.0\text{x} \\
(\text{EV/EBITDA})_Y &= \frac{700}{100} = 7.0\text{x}
\end{aligned}
$$

Both businesses trade at the exact same $7.0\text{x}$ operating multiple! Firm Y is **not** cheaper at all—its lower $P/E$ was purely an illusion created by debt leverage. Enterprise metrics look straight past capital structure to reveal true operating value. $\blacksquare$

## Enterprise Value and the Pairing Rule

What exactly is **Enterprise Value ($\text{EV}$)**? Think of it as the *total economic takeover price* of a business. If you wanted to buy an entire company outright, you would have to purchase $100\%$ of its equity shares (Market Capitalization) and assume all of its debt obligations—but once you own the company, you get to keep whatever liquid cash sits in its bank accounts, which effectively reduces your net purchase price.

> [!abstract] Definition: Enterprise Value (EV)
> **Enterprise Value** represents the total economic value of a firm's core operating assets attributable to all capital providers (equity and debt holders combined):
> $$
> \text{EV} = \text{Market Capitalization} + \text{Total Debt} - \text{Cash} = \text{Market Capitalization} + \text{Net Debt}
> $$
> *(When preferred equity is present, it is added alongside Total Debt; conversely, recovering Equity Value from $\text{EV}$ requires subtracting Debt and Preferred Equity and adding back Cash.)*

Because $\text{EV}$ belongs to *all* capital providers rather than equity holders alone, every valuation multiple must obey a strict consistency law known as **the Pairing Rule**.

> [!theorem] The Pairing (Consistency) Rule for Valuation Multiples
> The numerator and denominator of any valuation multiple must represent claims belonging to the **exact same group of capital providers**:
> - **Equity Value (Share Price or Market Cap)** belongs strictly to shareholders $\implies$ pair only with post-interest, post-tax equity metrics ($\text{Net Income}$, $\text{EPS}$, $\text{Book Value of Equity}$).
> - **Enterprise Value ($\text{EV}$)** belongs to all capital providers $\implies$ pair only with pre-interest operating metrics ($\text{EBITDA}$, $\text{EBIT}$, $\text{Sales/Revenue}$)—**never** Net Income!

## Core EV Multiples: EV/EBITDA and EV/Sales

Respecting the Pairing Rule gives us two essential enterprise multiples:

1. **$\text{EV/EBITDA}$:** Measures how many rupees of total firm value you pay per rupee of operating cash profit ($\text{EBITDA}$). Because $\text{EBITDA}$ sits *before* interest, taxes, depreciation, and amortization, $\text{EV/EBITDA}$ neutralizes not only capital structure differences across peers, but also tax rate and depreciation accounting variations.
   > [!warning] Chief Limitation of EBITDA
   > $\text{EBITDA}$ ignores **capital expenditures ($\text{CapEx}$)** required to maintain and replace physical plants and machinery. For capital-intensive manufacturers with heavy ongoing equipment replacement costs, $\text{EBITDA}$ overstates true cash generation.
2. **$\text{EV/Sales}$ ($\text{EV/Revenue}$):** Measures total firm value per rupee of top-line revenue. Because revenue is almost never negative, $\text{EV/Sales}$ is the indispensable fallback for **early-stage firms with negative $\text{EBITDA}$** or mature businesses undergoing **temporary margin disruptions**.
   - However, revenue alone ignores profitability! Notice the algebraic bridge between the two EV multiples:
     $$
     \frac{\text{EV}}{\text{Sales}} = \frac{\text{EV}}{\text{EBITDA}} \times \frac{\text{EBITDA}}{\text{Sales}} = \left(\frac{\text{EV}}{\text{EBITDA}}\right) \times \text{EBITDA Margin}
     $$
   - Consequently, **never compare $\text{EV/Sales}$ in isolation—always pair revenue multiples with peer margin comparisons.**

Let us apply both EV multiples to compare **NovaTech Ltd** against **VoltEdge Ltd** for FY2025.

> [!example] Example: Operational Benchmarking with EV/EBITDA and EV/Sales — NovaTech Ltd vs. VoltEdge Ltd
> Using FY2025 consumer electronics data (all monetary figures in $\text{Rs. crore}$):
>
> | Metric | NovaTech Ltd | VoltEdge Ltd |
> | :--- | :---: | :---: |
> | Market Capitalization | $8{,}000$ | $15{,}600$ |
> | Total Debt | $2{,}000$ | $2{,}312$ |
> | Cash | $400$ | $850$ |
> | Revenue (Sales) | $8{,}000$ | $13{,}000$ |
> | EBITDA | $1{,}600$ | $2{,}245$ |
> | Trailing $P/E$ | $9.9\text{x}$ | $15.0\text{x}$ |
>
> 1. Calculate Net Debt, Enterprise Value ($\text{EV}$), $\text{EBITDA Margin}$, $\text{EV/EBITDA}$, and $\text{EV/Sales}$ for both companies.
> 2. Compare NovaTech's discount to VoltEdge on $P/E$ versus $\text{EV/EBITDA}$, and explain why the gap shrinks.
> 3. Explain why the $\text{EV/Sales}$ gap is narrower still despite NovaTech's lower $\text{EV/EBITDA}$.

**Solution:**
1. **Enterprise Value and Multiples Computation:**
   - **NovaTech Ltd:**
     $$
     \begin{aligned}
     \text{Net Debt} &= 2{,}000 - 400 = \text{Rs. } 1{,}600\text{ cr} \\
     \text{EV} &= 8{,}000 + 1{,}600 = \text{Rs. } 9{,}600\text{ cr} \\
     \text{EBITDA Margin} &= \frac{1{,}600}{8{,}000} = 20.0\% \\
     \text{EV/EBITDA} &= \frac{9{,}600}{1{,}600} = 6.0\text{x} \\
     \text{EV/Sales} &= \frac{9{,}600}{8{,}000} = 1.20\text{x}
     \end{aligned}
     $$
   - **VoltEdge Ltd:**
     $$
     \begin{aligned}
     \text{Net Debt} &= 2{,}312 - 850 = \text{Rs. } 1{,}462\text{ cr} \\
     \text{EV} &= 15{,}600 + 1{,}462 = \text{Rs. } 17{,}062\text{ cr} \\
     \text{EBITDA Margin} &= \frac{2{,}245}{13{,}000} = 17.27\% \approx 17.3\% \\
     \text{EV/EBITDA} &= \frac{17{,}062}{2{,}245} = 7.60\text{x} \\
     \text{EV/Sales} &= \frac{17{,}062}{13{,}000} = 1.31\text{x} \approx 1.3\text{x}
     \end{aligned}
     $$

2. **Comparing $P/E$ vs. $\text{EV/EBITDA}$ Discounts:**
   On $P/E$, NovaTech ($9.9\text{x}$) sits $34\%$ below VoltEdge ($15.0\text{x}$), since $(9.9 - 15.0)/15.0 = -34.0\%$. On $\text{EV/EBITDA}$, however, NovaTech ($6.0\text{x}$) sits $21\%$ below VoltEdge ($7.6\text{x}$), since $(6.0 - 7.6)/7.6 = -21.1\%$. Why did $P/E$ exaggerate the discount by $13$ percentage points? Because NovaTech carries substantially higher financial leverage relative to its size ($\text{Net Debt/Market Cap} = 20\%$ vs. VoltEdge's $9.4\%$), which artificially depresses its equity multiple.

3. **Decomposing the Narrower $\text{EV/Sales}$ Gap:**
   On $\text{EV/Sales}$, NovaTech ($1.2\text{x}$) trades almost on par with VoltEdge ($1.3\text{x}$). The identity $\text{EV/Sales} = (\text{EV/EBITDA}) \times \text{EBITDA Margin}$ explains why:
   $$
   \begin{aligned}
   \text{NovaTech: } 6.0\text{x} \times 20.0\% &= 1.20\text{x} \\
   \text{VoltEdge: } 7.6\text{x} \times 17.3\% &= 1.31\text{x}
   \end{aligned}
   $$
   NovaTech achieves a stronger operating margin ($20.0\%$ vs. $17.3\%$), which lifts its revenue multiple closer to VoltEdge's and partially masks the steeper $21\%$ operating discount visible in $\text{EV/EBITDA}$. $\blacksquare$

---

# 9.5 Comparable Company Analysis (CCA): Trading vs. Transaction Multiples

Now that we know how to compute and interpret individual multiples, how do investment bankers and equity analysts actually assemble a full **Comparable Company Analysis (CCA)** to estimate a target company's fair value per share?

## Two Branches of Relative Valuation: Trading vs. Transaction Comparables

Depending on whether comparable businesses trade on public stock exchanges, relative valuation divides into two distinct market branches:

1. **Trading Comparables:** You benchmark your target company against **publicly listed competitors** trading on exchanges like the NSE or BSE, using their live market capitalizations and financial metrics (revenue, $\text{EBITDA}$, net profit, or book value).
2. **Transaction Comparables (Precedent Transactions):** What if there are no pure-play listed peers—for example, when valuing a private frontier AI lab or a quick-commerce startup ahead of an IPO? You turn to **private market transactions**—historical Venture Capital (Seed, Series A/B/C/D) funding rounds, Private Equity investments, or Mergers & Acquisitions (M&A) deals involving similar unlisted companies—to extract the valuation multiples paid by real buyers.

Let us walk through two crisp examples from the review session illustrating both branches in action.

> [!example] Example: Trading Comparables Valuation — Illustrative Auto Peer Group (Maruti Suzuki)
> Suppose you are valuing **Maruti Suzuki** using listed Indian automotive peers (such as Tata Motors, Hyundai, and Mahindra & Mahindra). Suppose an illustrative peer benchmark (represented by Tata Motors / industry peer averages) shows Revenue of $\text{Rs. } 1{,}000\text{ cr}$, Profit After Tax (PAT) of $\text{Rs. } 200\text{ cr}$, Book Value of $\text{Rs. } 500\text{ cr}$, and Market Cap of $\text{Rs. } 5{,}000\text{ cr}$.
>
> Maruti Suzuki's illustrative financials are: Revenue $= \text{Rs. } 2{,}000\text{ cr}$, PAT $= \text{Rs. } 300\text{ cr}$, and Book Value $= \text{Rs. } 1{,}250\text{ cr}$.
>
> 1. Compute the benchmark peer multiples ($P/\text{Revenue}$, $P/E$, and $P/B$).
> 2. Apply each multiple to Maruti Suzuki to establish its implied equity valuation range and simple average valuation.
> 3. Explain why $P/E$ and $P/B$ would fail if you were instead valuing an early-stage loss-making startup (e.g., PAT $= -\text{Rs. } 200\text{ cr}$).

**Solution:**
1. **Peer Benchmark Multiples:**
   $$
   \begin{aligned}
   P/\text{Revenue} &= \frac{5{,}000}{1{,}000} = 5.0\text{x} \\
   P/E &= \frac{5{,}000}{200} = 25.0\text{x} \\
   P/B &= \frac{5{,}000}{500} = 10.0\text{x}
   \end{aligned}
   $$

2. **Implied Equity Valuation for Maruti Suzuki:**
   Multiplying each peer multiple by Maruti Suzuki's corresponding metric yields three estimates:
   $$
   \begin{aligned}
   \text{Via } P/\text{Revenue}: &\quad 2{,}000 \times 5.0 = \text{Rs. } 10{,}000\text{ cr} \\
   \text{Via } P/E: &\quad 300 \times 25.0 = \text{Rs. } 7{,}500\text{ cr} \quad (\text{Minimum}) \\
   \text{Via } P/B: &\quad 1{,}250 \times 10.0 = \text{Rs. } 12{,}500\text{ cr} \quad (\text{Maximum})
   \end{aligned}
   $$
   This creates a valuation range spanning $\text{Rs. } 7{,}500\text{ cr}$ to $\text{Rs. } 12{,}500\text{ cr}$, with a simple average of:
   $$
   \text{Average Value} = \frac{10{,}000 + 7{,}500 + 12{,}500}{3} = \text{Rs. } 10{,}000\text{ cr}
   $$

3. **Why $P/E$ and $P/B$ Fail for Startups:**
   If a startup reports a net loss ($\text{PAT} = -\text{Rs. } 200\text{ cr}$), multiplying by a $25\text{x}$ $P/E$ outputs an absurd negative valuation of $-\text{Rs. } 5{,}000\text{ cr}$. Similarly, because early-stage tech startups are asset-light rather than factory-heavy, book value carries little economic relevance. Analysts therefore default to **revenue multiples** ($P/\text{Revenue}$ or $\text{EV/Sales}$). $\blacksquare$

Now let us see how merchant bankers use **transaction comparables**—and even blend transaction and trading comparables—when pricing private high-growth companies.

> [!example] Example: Transaction Comparables and Hybrid Triangulation — Frontier AI and Quick Commerce
> 1. **Private Funding Rounds (Anthropic via OpenAI):** Suppose investment bankers are preparing an IPO for **Anthropic** (illustrative IPO revenue $= \$100\text{B}$). No pure-play frontier AI model builder is publicly listed (Alphabet/Google operates many other business lines). Bankers examine **OpenAI's** illustrative private funding history:
>    - Seed: $\$0$ revenue (free product)
>    - Series A: $\$500\text{M}$ revenue at $\$10\text{B}$ valuation
>    - Series B: $\$5\text{B}$ revenue at $\$50\text{B}$ valuation
>    - Series C: $\$10\text{B}$ revenue at $\$150\text{B}$ valuation
>
>    Compute OpenAI's implied $P/\text{Revenue}$ multiple across Series A–C and apply the latest Series C multiple to value Anthropic.
>
> 2. **Hybrid Triangulation (Zepto via Blinkit M&A and Listed Swiggy):** Suppose merchant bankers are valuing **Zepto** (illustrative revenue $= \text{Rs. } 2{,}500\text{ cr}$) ahead of an IPO using two benchmarks:
>    - *Transaction Comparable:* Zomato's historical acquisition of Blinkit (illustrative $\text{Rs. } 1{,}000\text{ cr}$ revenue acquired at $\text{Rs. } 10{,}000\text{ cr}$).
>    - *Trading Comparable:* Publicly listed Swiggy (illustrative $\text{Rs. } 5{,}000\text{ cr}$ revenue at $\text{Rs. } 40{,}000\text{ cr}$ market cap).
>
>    Compute Zepto's implied valuation under each approach and state the combined valuation range.

**Solution:**
1. **Anthropic via OpenAI Precedent Funding Multiples:**
   We extract the revenue multiple at each private funding milestone:
   $$
   \begin{aligned}
   \text{Series A}: &\quad \frac{\$10\text{B}}{\$0.5\text{B}} = 20\text{x} \\
   \text{Series B}: &\quad \frac{\$50\text{B}}{\$5\text{B}} = 10\text{x} \\
   \text{Series C}: &\quad \frac{\$150\text{B}}{\$10\text{B}} = 15\text{x}
   \end{aligned}
   $$
   Applying OpenAI's latest Series C multiple of $15\text{x}$ to Anthropic's illustrative $\$100\text{B}$ revenue yields an implied IPO valuation of $\$100\text{B} \times 15 = \$1.5\text{ trillion}$.

2. **Zepto Triangulation (Transaction + Trading Comps):**
   - *Transaction Multiple (Zomato–Blinkit):* $\frac{10{,}000}{1{,}000} = 10\text{x}$ revenue $\implies$ Zepto implied value $= 2{,}500 \times 10 = \text{Rs. } 25{,}000\text{ cr}$.
   - *Trading Multiple (Listed Swiggy):* $\frac{40{,}000}{5{,}000} = 8\text{x}$ revenue $\implies$ Zepto implied value $= 2{,}500 \times 8 = \text{Rs. } 20{,}000\text{ cr}$.

   Synthesizing both private M&A precedent and public market sentiment yields a defensible valuation range for Zepto of **$\text{Rs. } 20{,}000\text{ cr}$ to $\text{Rs. } 25{,}000\text{ cr}$**. $\blacksquare$

## The Institutional Three-Step CCA Framework

Back in public equity markets, why can we not just grab five companies from the same sector, average their raw $P/E$ ratios, and call it a day? Imagine two consumer electronics firms: Company A trades at $17\text{x}$ $P/E$ and Company B trades at $12\text{x}$. Naively, Company A looks expensive. Yet what if Company A suffered a one-time factory closure charge that temporarily slashed its reported profit? Without cleaning the data, raw multiples distort market reality.

Institutional comparable company valuation prevents systematic bias by enforcing a **disciplined three-step framework**:

> [!theorem] The Institutional Three-Step CCA Framework
> 1. **Filter Peers Quantitatively (Four-Stage Funnel):** Never pick peers arbitrarily. Screen the broad universe using four strict criteria:
>    - *Business Model:* Same core operating industry and revenue model (e.g., consumer electronics).
>    - *Size:* Comparable revenue scale (e.g., $0.5\text{x}$ to $2.0\text{x}$ the target's revenue).
>    - *Growth Rate:* Similar expansion profile (e.g., within $\pm 3\%$ of the target).
>    - *Financial Risk:* Comparable leverage profile (e.g., $\text{Debt/EBITDA}$ within $\pm 1\text{x}$ of the target).
> 2. **Normalize Reported Financials:** Read financial statement footnotes to detect and remove **non-recurring (one-off) charges or gains** (adding back after-tax one-off charges; subtracting after-tax one-off gains) so every multiple reflects ongoing earning power.
> 3. **Aggregate via Peer Median and Bridge to Equity Value:** Compute the **peer median** (excluding the target company itself!) rather than the mean, because the median is far more robust against remaining outliers. Apply equity multiples directly to per-share metrics, and bridge enterprise multiples from implied $\text{EV}$ back to equity value by subtracting Net Debt ($\text{EV} - \text{Debt} + \text{Cash}$) before dividing by share count.

## Full CCA Walkthrough: Valuing NovaTech Against Its Peer Set

Let us execute all three steps on **NovaTech Ltd**. Applying the four-stage quantitative funnel to a universe of $40$ companies narrows the list down to four true consumer electronics peers: **VoltEdge Ltd**, **Narmada Home Electronics**, **Nilgiri Electricals**, and **Godavari Devices** (all having revenues between $0.5\text{x}$ and $2.0\text{x}$ of NovaTech's $\text{Rs. } 8{,}000\text{ cr}$, i.e., $\text{Rs. } 4{,}000\text{--}16{,}000\text{ cr}$).

> [!example] Example: Full Comparable Company Analysis (CCA) for NovaTech Ltd
> Below are the FY2025 financials for NovaTech Ltd and its four screened peers (all monetary figures in $\text{Rs. crore}$ except share price in $\text{Rs.}$ and shares in $\text{crore}$):
>
> | Company | Price ($\text{Rs.}$) | Shares ($\text{cr}$) | Revenue | EBITDA | Reported Net Profit | Shareholders' Equity | Debt | Cash | After-Tax One-Off Charge |
> | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
> | VoltEdge Ltd | $195$ | $80$ | $13{,}000$ | $2{,}245$ | $1{,}040$ | $5{,}780$ | $2{,}312$ | $850$ | $0$ |
> | Narmada Home Electronics | $190$ | $26$ | $4{,}000$ | $700$ | $380$ | $1{,}900$ | $580$ | $200$ | $0$ |
> | Nilgiri Electricals | $150$ | $38$ | $6{,}040$ | $1{,}000$ | $500$ | $2{,}600$ | $1{,}400$ | $300$ | $0$ |
> | Godavari Devices | $170$ | $50$ | $9{,}000$ | $1{,}500$ | $500$ | $3{,}400$ | $1{,}600$ | $500$ | $180$ |
> | **NovaTech Ltd (Target)** | **$160$** | **$50$** | **$8{,}000$** | **$1{,}600$** | **$810$** | **$3{,}200$** | **$2{,}000$** | **$400$** | **$0$** |
>
> *Footnote:* Godavari Devices recorded a non-recurring plant closure charge of $\text{Rs. } 180\text{ crore}$ (after tax) in FY2025.
>
> 1. Compute Market Cap, Enterprise Value, and all four valuation multiples ($P/E$, $P/B$, $\text{EV/EBITDA}$, $\text{EV/Sales}$) for each peer—showing both Godavari's unadjusted and normalized $P/E$.
> 2. Compare the peer group mean and median $P/E$ before and after normalizing Godavari, and determine how NovaTech's implied $P/E$ discount changes.
> 3. Using the cleaned peer medians (excluding NovaTech), calculate NovaTech's implied share price under all four multiples and synthesize the CCA valuation range.

**Solution:**
1. **Computing Peer Multiples and Normalizing Godavari Devices:**
   First, inspect Godavari Devices. Its Market Cap is $170 \times 50 = \text{Rs. } 8{,}500\text{ cr}$. On reported net profit of $\text{Rs. } 500\text{ cr}$, its raw $P/E$ spikes to $8{,}500 / 500 = 17.0\text{x}$—making it look artificially expensive. Adding back the non-recurring after-tax plant closure charge restores ongoing earning power:
   $$
   \begin{aligned}
   \text{Normalized Net Profit}_{\text{Godavari}} &= 500 + 180 = \text{Rs. } 680\text{ cr} \\
   \text{Clean P/E}_{\text{Godavari}} &= \frac{8{,}500}{680} = 12.50\text{x}
   \end{aligned}
   $$
   Removing that single distortion compresses Godavari's $P/E$ from $17.0\text{x}$ down to $12.5\text{x}$, bringing it right in line with the rest of the peer group.

   Computing Market Cap ($\text{Price} \times \text{Shares}$), Enterprise Value ($\text{Market Cap} + \text{Debt} - \text{Cash}$), and all four multiples across the table yields:

   | Company | Market Cap | EV | Normalized Net Profit | P/E (Clean) | P/B | EV/EBITDA | EV/Sales |
   | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
   | VoltEdge Ltd | $15{,}600$ | $17{,}062$ | $1{,}040$ | $15.00\text{x}$ | $2.70\text{x}$ | $7.60\text{x}$ | $1.31\text{x}$ |
   | Narmada Home Elec. | $4{,}940$ | $5{,}320$ | $380$ | $13.00\text{x}$ | $2.60\text{x}$ | $7.60\text{x}$ | $1.33\text{x}$ |
   | Nilgiri Electricals | $5{,}700$ | $6{,}800$ | $500$ | $11.40\text{x}$ | $2.19\text{x}$ | $6.80\text{x}$ | $1.13\text{x}$ |
   | Godavari Devices | $8{,}500$ | $9{,}600$ | $680$ | $12.50\text{x}$ | $2.50\text{x}$ | $6.40\text{x}$ | $1.07\text{x}$ |
   | **Peer Median (4 Peers)** | | | | **$12.75\text{x}$** | **$2.55\text{x}$** | **$7.20\text{x}$** | **$1.22\text{x}$** |
   | *NovaTech Ltd (Target)* | *$8{,}000$* | *$9{,}600$* | *$810$* | *$9.88\text{x}$* | *$2.50\text{x}$* | *$6.00\text{x}$* | *$1.20\text{x}$* |

   *(Exact median checks across the four peers: sorted clean $P/E = \{11.40, 12.50, 13.00, 15.00\} \implies (12.50+13.00)/2 = 12.75\text{x}$; sorted $P/B = \{2.19, 2.50, 2.60, 2.70\} \implies (2.50+2.60)/2 = 2.55\text{x}$; sorted $\text{EV/EBITDA} = \{6.40, 6.80, 7.60, 7.60\} \implies (6.80+7.60)/2 = 7.20\text{x}$; sorted $\text{EV/Sales} = \{1.067, 1.126, 1.312, 1.330\} \implies (1.126+1.312)/2 = 1.219\text{x} \approx 1.22\text{x}$.)*

2. **Impact of Normalization on Peer Mean, Median, and NovaTech's Discount:**
   - *Before Normalization* (Godavari at $17.0\text{x}$; sorted $\{11.4, 13.0, 15.0, 17.0\}$): Peer Mean $= 14.1\text{x}$, Peer Median $= 14.0\text{x}$. Against the unadjusted median of $14.0\text{x}$, NovaTech's $9.9\text{x}$ $P/E$ looks like a steep $30\%$ discount ($(9.88 - 14.0)/14.0 = -29.5\%$).
   - *After Normalization* (Godavari at $12.5\text{x}$; sorted $\{11.4, 12.5, 13.0, 15.0\}$): Peer Mean drops to $13.0\text{x}$, and Peer Median shifts to $12.75\text{x}$. Because the median resists VoltEdge's high-end $15.0\text{x}$ outlier better than the mean, we adopt the clean median of $12.75\text{x}$. NovaTech's true relative $P/E$ discount shrinks from $30\%$ to **$22\%$** ($(9.88 - 12.75)/12.75 = -22.5\%$).

3. **Implied Per-Share Valuations for NovaTech:**
   - **Equity Multiples** apply directly to NovaTech's per-share figures ($EPS = \text{Rs. } 16.20$, $\text{BVPS} = \text{Rs. } 64.00$):
     $$
     \begin{aligned}
     \text{Implied Price (Normalized P/E)} &= 12.75 \times 16.20 = \text{Rs. } 206.55 \approx \text{Rs. } 207 \\
     \text{Implied Price (P/B)} &= 2.55 \times 64.00 = \text{Rs. } 163.20 \approx \text{Rs. } 163
     \end{aligned}
     $$
   - **Enterprise Multiples** first produce Implied $\text{EV}$, which we must bridge back to Equity Value by subtracting NovaTech's Net Debt ($\text{Debt } 2{,}000 - \text{Cash } 400 = \text{Rs. } 1{,}600\text{ cr}$) and dividing by $50\text{ crore}$ shares:
     - *Via $\text{EV/EBITDA}$:*
       $$
       \begin{aligned}
       \text{Implied EV} &= 7.20 \times 1{,}600 = \text{Rs. } 11{,}520\text{ cr} \\
       \text{Implied Equity Value} &= 11{,}520 - 1{,}600 = \text{Rs. } 9{,}920\text{ cr} \\
       \text{Implied Share Price} &= \frac{9{,}920}{50} = \text{Rs. } 198.40 \approx \text{Rs. } 198
       \end{aligned}
       $$
     - *Via $\text{EV/Sales}$:*
       $$
       \begin{aligned}
       \text{Implied EV} &= 1.2191 \times 8{,}000 = \text{Rs. } 9{,}753.0\text{ cr} \\
       \text{Implied Equity Value} &= 9{,}753.0 - 1{,}600 = \text{Rs. } 8{,}153.0\text{ cr} \\
       \text{Implied Share Price} &= \frac{8{,}153.0}{50} = \text{Rs. } 163.06 \approx \text{Rs. } 163
       \end{aligned}
       $$

   Synthesizing all four peer multiples establishes a **comparable company valuation envelope of $\text{Rs. } 163$ to $\text{Rs. } 207$ per share** (centered around $\text{Rs. } 185$). Against this range, NovaTech's current market price of $\text{Rs. } 160$ sits right below the low end of peer-implied fair value. $\blacksquare$

## Limitations and Analytical Guardrails of CCA

Even after clean filtering and normalization, keep three critical caveats firmly in mind whenever you rely on comparable company analysis:

> [!warning] Three Limitations of Comparable Company Analysis
> 1. **Sector-Wide Mispricing:** Peer multiples mirror current market sentiment. If the entire consumer electronics sector is caught in a speculative bubble—or a panic sell-off—relative valuation faithfully replicates that market-wide error.
> 2. **Imperfect Comparability:** No two businesses are exact clones. Residual differences in growth trajectories, margins, and risk profiles always require qualitative analyst judgment.
> 3. **Never Substitute for Intrinsic Triangulation:** Always normalize non-recurring items, use the **median** rather than the mean, and cross-check CCA outputs against intrinsic DCF and DDM valuations.

---

# 9.6 Reconciling Valuation Methods and Investment Synthesis

We began this week trying to resolve a $\text{Rs. } 64$ gap between our Week 8 DCF ($\text{Rs. } 224$) and NovaTech's NSE market price ($\text{Rs. } 160$). Now we have built out the full valuation toolkit—and instead of one clean number, we are staring at **seven distinct valuation figures** for the exact same share:

| Valuation Benchmark / Method | Implied Share Price ($\text{Rs.}$) | Primary Valuation Lens |
| :--- | :---: | :--- |
| Current Market Price (NSE) | $160$ | Live market sentiment and risk pricing |
| Peer Median $\text{EV/Sales}$ | $163$ | Top-line revenue scale (ignores margins) |
| Peer Median $P/B$ | $163$ | Accounting net assets (ignores superior $\text{ROE}$) |
| Two-Stage DDM | $169$ | Discretionary cash dividends paid out |
| Peer Median $\text{EV/EBITDA}$ | $198$ | Leverage-neutral operating cash profit |
| Peer Median Normalized $P/E$ | $207$ | Ongoing bottom-line earnings power |
| DCF ($5\%$ long-run growth) | $224$ | Full intrinsic free cash flow generation |

Does this $\text{Rs. } 64$ spread mean one model is "right" and the other six are "wrong"? Not at all! In professional equity research, **valuation disagreement is not an error—it is informative diagnostic insight.**

## Why Valuation Models Diverge: Disagreement as Information

Each method answers a subtly different financial question, and tracing *why* they separate tells you more about NovaTech than any single number ever could:

1. **Why DCF reaches the top ($\text{Rs. } 224$):** DCF captures the full multi-year cash-generating capacity of the business, making it heavily sensitive to long-run terminal growth assumptions. Watch how a tiny $2$ percentage point shift in terminal growth moves NovaTech's DCF by $\text{Rs. } 52$:
   - At $4\%$ terminal growth $\implies \text{Rs. } 202$
   - At $5\%$ terminal growth $\implies \text{Rs. } 224$
   - At $6\%$ terminal growth $\implies \text{Rs. } 254$
2. **Why the Two-Stage DDM anchors low ($\text{Rs. } 169$):** NovaTech retains a large share of earnings to fund expansion rather than paying out all cash flow. Because DDM values *only* cash distributed as dividends, it ignores retained earnings unless and until they materialize as higher future dividends—creating a conservative payout floor.
3. **Why $P/B$ and $\text{EV/Sales}$ sit at $\text{Rs. } 163$ while $P/E$ and $\text{EV/EBITDA}$ reach $\text{Rs. } 198\text{--}207$:** Applying peer medians indiscriminately to book value or revenue penalizes NovaTech because those asset/sales multiples ignore operational quality. Yet NovaTech boasts superior profitability—an $\text{ROE}$ of $25.3\%$ and an $\text{EBITDA}$ margin of $20.0\%$. Profit-based multiples ($P/E$ at $\text{Rs. } 207$ and $\text{EV/EBITDA}$ at $\text{Rs. } 198$) reward that superior operating efficiency, whereas asset and revenue multiples completely overlook it.
4. **What the market is actually discounting:** Notice that NovaTech's actual $P/B$ ($2.50\text{x}$) sits virtually on top of the peer median ($2.55\text{x}$), while its actual $P/E$ ($9.9\text{x}$ vs. $12.75\text{x}$) and $\text{EV/EBITDA}$ ($6.0\text{x}$ vs. $7.2\text{x}$) trade at steep discounts. This divergence reveals something razor-sharp: **the market is heavily discounting NovaTech's operational earnings, not its balance sheet equity.**

## Weighted Composite Valuation and the Football Field Range

To synthesize these distinct perspectives into an actionable investment target, analysts assign **explicit percentage weights** based on how well each methodology fits the target company's financial profile—giving the highest weight to the most reliable cash flow models while keeping peer multiples and dividends in the mix for market grounding, and assigning $0\%$ weight to asset/sales multiples that ignore NovaTech's profitability advantage.

> [!example] Example: Reconciling Valuation Methods via a Weighted Composite Waterfall for NovaTech Ltd
> An equity analyst reconciles **NovaTech Ltd's** valuation estimates using the following conviction-based weighting scheme reflecting reliable operational cash flow forecasts alongside market peer reality:
> - DCF ($5\%$ long-run growth, $\text{Rs. } 224$): **$40\%$ weight**
> - Normalized $P/E$ ($\text{Rs. } 207$): **$20\%$ weight**
> - $\text{EV/EBITDA}$ ($\text{Rs. } 198$): **$20\%$ weight**
> - Two-Stage DDM ($\text{Rs. } 169$): **$20\%$ weight**
> - $P/B$ ($\text{Rs. } 163$) and $\text{EV/Sales}$ ($\text{Rs. } 163$): **$0\%$ weight**
>
> Compute each method's rupee contribution in a stacked waterfall, find the weighted composite target price, construct the defensible football-field valuation range, and calculate the implied upside from NovaTech's current NSE price of $\text{Rs. } 160$.

**Solution:**
Multiplying each valuation output by its assigned weight produces the stacked contribution waterfall:

| Valuation Method | Implied Value ($\text{Rs.}$) | Weight | Contribution ($\text{Rs.}$) |
| :--- | :---: | :---: | :---: |
| DCF ($5\%$ long-run growth) | $224$ | $40\%$ | $89.60$ |
| Normalized $P/E$ (Peer Median) | $207$ | $20\%$ | $41.40$ |
| $\text{EV/EBITDA}$ (Peer Median) | $198$ | $20\%$ | $39.60$ |
| Two-Stage DDM | $169$ | $20\%$ | $33.80$ |
| $P/B$ (Peer Median) | $163$ | $0\%$ | $0.00$ |
| $\text{EV/Sales}$ (Peer Median) | $163$ | $0\%$ | $0.00$ |
| **Weighted Composite Target** | | **$100\%$** | **$\text{Rs. } 204.40 \approx \text{Rs. } 204$** |

Rather than presenting $\text{Rs. } 204$ as an infallible point estimate, we display all methods side by side on a **football field valuation chart**, defining a defensible intrinsic range spanning **$\text{Rs. } 165$ to $\text{Rs. } 225$ per share**, centered at our weighted target of **$\text{Rs. } 204$**.

Comparing this range against the live market price of $\text{Rs. } 160$ reveals that **every single valuation methodology values NovaTech at or above its current share price**, offering an implied upside of:

$$
\text{Implied Upside} = \frac{204 - 160}{160} = +27.5\% \quad (\approx 27\% \text{ upside gap})
$$

With $\text{Rs. } 160$ sitting just beneath the absolute lower boundary of fair value, NovaTech appears to offer a compelling **margin of safety**—pending a skeptical risk audit. $\blacksquare$

## Value Bargain vs. Value Trap: Auditing Balance Sheet Watch Items

Whenever a stock trades below *every* valuation model you build, never pop the champagne prematurely! A price below the entire intrinsic range always points to one of two competing hypotheses:

1. **The Bargain Hypothesis:** The market is overly pessimistic, handing patient investors a substantial margin of safety.
2. **The Structural Discount Hypothesis:** The market perceives balance sheet or operational risks that our forward assumptions missed.

> [!warning] NovaTech's Three Critical Watch Items
> Before recommending NovaTech as an undervalued buy, an analyst must audit three red flags visible in its FY2025 numbers:
> 1. **Rising Debt Levels:** NovaTech carries $\text{Rs. } 2{,}000\text{ crore}$ in gross debt ($\text{Rs. } 1{,}600\text{ crore}$ net debt), elevating financial leverage relative to peers.
> 2. **Slowing Inventory Turnover:** Deteriorating working capital efficiency ties up cash in unsold stock.
> 3. **Weak FY2025 Cash Flow:** $FCFE$ fell to $\text{Rs. } 420\text{ crore}$—falling short of the $\text{Rs. } 510\text{ crore}$ paid out in dividends.
>
> If these three balance sheet and working capital metrics deteriorate further, our cash flow projections will prove too optimistic and the entire $\text{Rs. } 165\text{--}225$ valuation range will shift downward.

---

# 9.7 Experiential Learning Lab: Relative Valuation Workbook Methodology

In this week's hands-on Excel lab (`AFA1_Week9_Lab_Data.xlsx`), you put relative valuation and multi-method reconciliation directly into practice on **NovaTech Ltd** against its four fictional consumer electronics peers for FY2025. The lab reinforces three core analytical takeaways: (1) different multiples yield different valuations, (2) a single one-off item in one peer's earnings shifts the entire peer benchmark, and (3) market multiples and intrinsic cash flow models act as mutual sanity checks.

## Lab Architecture, Conventions, and Formula Patterns

The workbook is organized into three structured sheets with clear modeling conventions:

- **`ReadMe`:** Defines the case ($\text{Rs. } 160$ market price, all figures in $\text{Rs. crore}$ unless stated), sheet roles, color legend (**Yellow** cells for student formulas, **Blue** cells for worked examples on VoltEdge and the $P/E$ row, **Orange** input cell `B4` on `Value` for sensitivity toggling), and core accounting formulas:
  $$
  \begin{aligned}
  \text{EV} &= \text{Market Cap} + \text{Debt} - \text{Cash} \\
  \text{Implied Equity Value} &= \text{Implied EV} - \text{Debt} + \text{Cash}
  \end{aligned}
  $$
- **`Peer Data`:** Read-only FY2025 financial database for VoltEdge Ltd, Narmada Home Electronics, Nilgiri Electricals, Godavari Devices (noting its $\text{Rs. } 180\text{ cr}$ after-tax plant closure charge), and NovaTech Ltd.
- **`Value`:** The dynamic three-part valuation engine where **peer medians must be computed across the four peers only (excluding NovaTech)** to avoid contaminating the benchmark with the target's own price.

## Three-Part Implementation Workflow and Sensitivity Check

The `Value` sheet builds from raw peer inputs to a reconciled investment conclusion across three sequential stages:

| Lab Part | Core Objective | Key Excel Formula Pattern (Modeled on Worked Blue Cells) |
| :--- | :--- | :--- |
| **Part A: Peer Multiples** | Compute Market Cap, $\text{EV}$, Normalized Net Profit, $P/E$, $P/B$, $\text{EV/EBITDA}$, and $\text{EV/Sales}$ for all $4$ peers and NovaTech, plus the $4$-peer `MEDIAN(...)` row | `Market Cap = Price * Shares`; `EV = Market Cap + Debt - Cash`; for Godavari only, `Net Profit Used = Reported NP + $B$4`; `P/E = Market Cap / Net Profit Used`; `P/B = Market Cap / Equity`; `EV/EBITDA = EV / EBITDA`; `EV/Sales = EV / Revenue` |
| **Part B: Implied Value of NovaTech** | Translate each peer median multiple into NovaTech's implied $\text{EV}$, Equity Value, Value per Share, and percentage gap vs. $\text{Rs. } 160$ | Equity multiples ($P/E$, $P/B$): `Value/Share = Peer Median * Per-Share Metric`, `Implied Equity = Value/Share * Shares`; Enterprise multiples ($\text{EV/EBITDA}$, $\text{EV/Sales}$): `Implied EV = Peer Median * Metric`, `Implied Equity = Implied EV - Debt + Cash`, `Value/Share = Implied Equity / Shares`; `Gap = Value/Share / 160 - 1` |
| **Part C: Multi-Method Comparison & One-Off Toggle** | Combine Week 8 DCF ($\text{Rs. } 224$, $40\%$), Two-Stage DDM ($\text{Rs. } 169$, $20\%$), Normalized $P/E$ ($20\%$), $\text{EV/EBITDA}$ ($20\%$), $P/B$ ($0\%$), and $\text{EV/Sales}$ ($0\%$) via weighted sum, `MIN`, and `MAX` | `Contribution = Value/Share * Weight`; `Weighted Value = SUM(Contributions)` ($\approx \text{Rs. } 204$); **Normalization Sensitivity Test:** toggle orange cell `B4` from `180` to `0` to observe Godavari's unadjusted profit push the peer median $P/E$ up from **$12.75\text{x}$ to $14.00\text{x}$**, inflating NovaTech's implied $P/E$ share price from **$\text{Rs. } 206.55$ ($\approx \text{Rs. } 207$) to $\text{Rs. } 226.80$ ($\approx \text{Rs. } 227$)**—a $\text{Rs. } 20+$ artificial overvaluation caused solely by ignoring one peer's footnote! Always reset `B4` back to `180` afterward. |

> [!summary] Week 9 Synthesis
> Equity valuation achieves analytical rigor through triangulation: **DDM** anchors value in cash actually distributed to shareholders (subject to an $FCFE$ sustainability check), **DCF** captures long-term intrinsic cash generation (highly sensitive to terminal growth), and **Comparable Multiples** ($P/E$, $P/B$, $\text{EV/EBITDA}$, $\text{EV/Sales}$) anchor value in normalized, leverage-adjusted market peer benchmarks. Reconciling all three into a weighted composite target and football-field range—backed by an audit of debt, working capital, and cash flow risks—transforms disconnected numbers into a defensible investment verdict.

---

# Skeleton Index

## 9.1 The Valuation Landscape, Cost of Equity, and Single-Stage DDM

### The Three Pillars of Corporate Valuation
**Core Valuation Methodologies**
- Explain why professional equity analysts triangulate across multiple valuation methods rather than relying on a single point estimate.
- Compare the three fundamental pillars of corporate valuation—intrinsic cash flow valuation (DCF and DDM), relative/comparable valuation, and liquidation/asset-based valuation—and identify the circumstances where each applies.

### Discount Rate Foundations: CAPM, Beta, and Cash Flow Matching
**Pairing Cash Flows with Discount Rates and CAPM**
- State the discount rate pairing rule for $FCFF$, $FCFE$, and dividends, and write the bridge converting Enterprise Value to Equity Value.
- Explain economically why equity shareholders demand a higher risk premium than employees, vendors, debt holders, or bank depositors.
- Define the Capital Asset Pricing Model (CAPM), identify each of its components, and explain the distinction between the market-wide Equity Risk Premium ($\text{ERP}$) and company-specific Beta ($\beta$).

**Worked Example: Estimating Beta via Daily Benchmark Sensitivity (Reliance vs. Nifty 50)**
- An analyst examines a $10$-day sample of daily percentage return movements for Reliance Industries relative to the Nifty 50 benchmark: Day 1 (Nifty $+1.0\%$, Reliance $+1.50\%$); Day 2 (Nifty $-1.0\%$, Reliance $-2.00\%$); Day 3 (Nifty $-0.5\%$, Reliance $-1.00\%$); Day 4 (Nifty $+1.5\%$, Reliance $+2.00\%$); Day 5 (Nifty $+2.0\%$, Reliance $+3.00\%$); Day 6 (Nifty $+1.0\%$, Reliance $+1.50\%$); Day 7 (Nifty $+1.5\%$, Reliance $+2.25\%$); Day 8 (Nifty $+2.0\%$, Reliance $+3.00\%$); Day 9 (Nifty $-1.0\%$, Reliance $-1.50\%$); Day 10 (Nifty $-3.0\%$, Reliance $-5.00\%$). Compute the daily sensitivity multiple for each day, find the $10$-day average sensitivity, and interpret what this implies for the stock's cost of equity under CAPM.

### The General Dividend Discount Model
**Finite-Horizon DDM**
- Identify the two sources of cash flow received by an equity shareholder over a finite holding period and state the general multi-year Dividend Discount Model formula.

**Worked Example: Three-Year Holding Period DDM for ITC Limited**
- An investor plans to hold shares of ITC Limited for $3$ years with a required return of $k_e = 12\%$. Expected dividends are $D_1 = \text{Rs. } 15$, $D_2 = \text{Rs. } 16$, and $D_3 = \text{Rs. } 17$, with an expected terminal sale price of $P_3 = \text{Rs. } 459$ at the end of Year $3$. Calculate ITC Limited's intrinsic value today and evaluate what proportion of total value comes from the terminal Year-$3$ cash flows.

**Worked Example: Two-Year Holding Period DDM vs. Perpetual Gordon Growth Valuation**
- A stock currently trades at $\$100$ and just paid an annual dividend of $D_0 = \$5$, with a required return on equity of $k_e = 12\%$. (1) Suppose dividends grow at $10\%$ per year for $2$ years and the investor expects to sell the share at the end of Year $2$ for $P_2 = \$120$; compute the share's intrinsic value $P_0$. (2) Alternatively, suppose long-term industry demand supports a constant perpetual dividend growth rate of $g = 7\%$ forever; re-value the share using the constant-growth perpetuity model and explain the practical motivation for switching away from a finite exit price.

### Sustainable Growth Rate and the Gordon Growth Model
**Sustainable Growth and Constant-Growth Perpetuity**
- Compare the valuation of preferred shares against common equity shares and explain what additional component differentiates them.
- Define the sustainable dividend growth rate ($g$) in terms of retention ratio ($b$) and Return on Equity ($\text{ROE}$).
- State the Gordon Growth Model formula, state its strict mathematical convergence condition, and explain what occurs mathematically when that condition is violated.

**Worked Example: Gordon Growth Valuation, Growth Sensitivity, and Capital Allocation Shift for NovaTech Ltd**
- NovaTech Ltd currently trades at $\text{Rs. } 160$ per share on the NSE, with $EPS_0 = \text{Rs. } 16.20$, $D_0 = \text{Rs. } 10.20$ ($63\%$ payout ratio, $37\%$ retention ratio), $\text{ROE} = 25.3\%$, and $k_e = 14\%$. (1) Calculate NovaTech's sustainable growth rate $g$ and intrinsic value $P_0$ under the Gordon Growth Model and compare to market price. (2) Recalculate $P_0$ if perpetual growth drops from $9.4\%$ to $8.0\%$. (3) Recalculate $g$ and $P_0$ if management raises the payout ratio from $63\%$ to $70\%$ while $\text{ROE}$ remains $25.3\%$, and analyze the economic effect of this capital allocation shift on intrinsic value.

## 9.2 Multi-Stage Dividend Discount Models and the Shift to FCFE

### Economic Reality: Why High Growth Cannot Last Forever
**Corporate Life Cycles**
- Explain the economic flaw of applying a single-stage high perpetual growth rate to a growing company.

### The Two-Stage Dividend Discount Model
**Two-Stage Structure and Maturity Payout Adjustment**
- State the two-stage Dividend Discount Model formula and describe the role of Stage 1 and Stage 2 cash flows.
- Derive how a company's required retention ratio and dividend payout ratio must adjust when transitioning from high growth ($g_1$) to stable perpetual growth ($g_2$) at a given $\text{ROE}$.

**Worked Example: Two-Stage Dividend Discount Model for NovaTech Ltd**
- Value NovaTech Ltd using a two-stage DDM given $EPS_0 = \text{Rs. } 16.20$, $D_0 = \text{Rs. } 10.20$ ($63\%$ initial payout), $\text{ROE} = 25.3\%$, and $k_e = 14\%$. In Stage 1 (Years $1\text{--}5$), earnings and dividends grow at $g_1 = 9.4\%$ per year. In Stage 2 (Year $6$ onward), growth slows permanently to $g_2 = 5.0\%$ while $\text{ROE}$ stays $25.3\%$ and the payout ratio adjusts consistently. Compute: (1) the present value of Stage 1 dividends; (2) the stable retention ratio, stable payout ratio, Year-$6$ dividend $D_6$, and terminal price $P_5$; and (3) the present value of $P_5$, total fair value $P_0$, and the percentage of total value attributable to the terminal price.

### Terminal Value Dominance and Asymmetric Sensitivity
**Sensitivity of the Terminal Denominator**
- Analyze why small changes in the terminal growth rate produce large, asymmetric valuation swings in multi-stage DDMs, and explain the role of sensitivity testing.

### When Dividends Mislead: Auditing Payouts Against FCFE
**DDM Failure Modes and Model Selection**
- Explain why dividends represent discretionary board policy rather than cash flow facts, and describe the sustainability risk when total dividends exceed $FCFE$.
- Identify the three primary corporate scenarios in which dividend discount models fail or mislead.
- Compare DDM against $FCFE$ in terms of what each evaluates and the company profiles for which each is suited, and explain when an analyst must transition from both intrinsic models to relative valuation.
- Outline the three-step disciplined equity valuation workflow for intrinsic modeling.

## 9.3 Equity Price Multiples: P/E and P/B

### Why Raw Share Prices Obscure Relative Value
**Normalizing Price by Fundamentals**
- Explain why comparing stocks on raw share price alone distorts relative valuation and summarize the practical trade-off between DCF models and market multiples.

**Worked Example: Why Raw Share Prices Mislead — Comparing Company A and Company B**
- Company A trades at $\text{Rs. } 160$ per share with $EPS = \text{Rs. } 16.20$, while Company B trades at $\text{Rs. } 85$ per share with $EPS = \text{Rs. } 5.67$. Determine which stock is cheaper per rupee of profit using an appropriate valuation multiple.

### Price-to-Earnings (P/E) and Price-to-Book (P/B)
**Definitions and Earnings Timing**
- Define the Price-to-Earnings ($P/E$) and Price-to-Book ($P/B$) ratios on both a per-share and total-company basis.
- Distinguish trailing $P/E$ from forward $P/E$ and explain how expected earnings growth affects the relationship between the two.

### Fundamental Identities: Linking Multiples to ROE, Growth, and Risk
**P/B–P/E–ROE Identity and Justified P/E**
- Derive the algebraic identity linking $P/B$, $P/E$, and $\text{ROE}$.
- Derive the justified trailing $P/E$ formula from the Gordon Growth Model and analyze how changes in growth ($g$) and perceived risk ($k_e$) affect a firm's $P/E$ multiple.

**Worked Example: Trailing vs. Forward P/E, Book Value Identity, and Justified P/E for NovaTech Ltd**
- For FY2025, NovaTech Ltd has a share price of $\text{Rs. } 160$, $50\text{ crore}$ shares, Net Profit of $\text{Rs. } 810\text{ crore}$ ($EPS_0 = \text{Rs. } 16.20$), Shareholders' Equity of $\text{Rs. } 3{,}200\text{ crore}$, payout ratio $62.96\%$, sustainable growth $g = 9.4\%$ (expected forward $EPS_1 = \text{Rs. } 17.72$), and $k_e = 14\%$. Its largest peer, VoltEdge Ltd, has $\text{ROE} = 18.0\%$, $P/E = 15.0\text{x}$, and $P/B = 2.70\text{x}$. (1) Compute NovaTech's trailing $P/E$, forward $P/E$, $\text{BVPS}$, and $P/B$. (2) Verify the $\text{P/B}\text{--}\text{P/E}\text{--}\text{ROE}$ identity for NovaTech. (3) Compute NovaTech's justified trailing $P/E$ and compare it to its market $P/E$ and unadjusted peer average ($14.1\text{x}$). (4) Resolve the apparent paradox of VoltEdge's higher $P/B$ despite its lower $\text{ROE}$.

### Limitations of Equity Multiples and Systematic Evaluation Workflow
**Pitfalls and Workflow**
- Identify the four major analytical traps when using $P/E$ and $P/B$ multiples.
- State the systematic four-step workflow for evaluating equity multiples and avoiding value traps.

## 9.4 Enterprise Value (EV) Multiples and Capital Structure Neutrality

### How Financial Leverage Distorts P/E
**Worked Example: How Financial Leverage Distorts P/E — Firm X vs. Firm Y**
- Firm X and Firm Y both generate $\text{EBITDA} = \text{Rs. } 100\text{ crore}$ and hold an Enterprise Value of $\text{Rs. } 700\text{ crore}$. Firm X has zero debt, equity market cap of $\text{Rs. } 700\text{ crore}$, and Net Profit of $\text{Rs. } 60\text{ crore}$. Firm Y carries $\text{Rs. } 300\text{ crore}$ in debt, equity market cap of $\text{Rs. } 400\text{ crore}$, and Net Profit of $\text{Rs. } 37.5\text{ crore}$. Compute $P/E$ and $\text{EV/EBITDA}$ for both firms and evaluate whether Firm Y is operationally cheaper than Firm X.

### Enterprise Value and the Pairing Rule
**EV Formula and Claim Consistency**
- Define Enterprise Value ($\text{EV}$) economically and mathematically, explaining why debt is added and cash is subtracted.
- State the Pairing (Consistency) Rule for valuation multiples and explain why pairing $\text{EV}$ with Net Income violates it.

### Core EV Multiples: EV/EBITDA and EV/Sales
**Operational Multiples, Trade-Offs, and Margin Coupling**
- Define $\text{EV/EBITDA}$ and $\text{EV/Sales}$, explain what accounting and financing distortions $\text{EV/EBITDA}$ removes, and state $\text{EBITDA}$'s chief limitation.
- Explain when $\text{EV/Sales}$ should be used instead of $\text{EV/EBITDA}$, derive the algebraic relationship connecting $\text{EV/Sales}$ to $\text{EV/EBITDA}$ and $\text{EBITDA Margin}$, and explain why revenue multiples must always be paired with margin comparisons.

**Worked Example: Operational Benchmarking with EV/EBITDA and EV/Sales — NovaTech Ltd vs. VoltEdge Ltd**
- Given FY2025 data (in $\text{Rs. crore}$): NovaTech has Market Cap $8{,}000$, Debt $2{,}000$, Cash $400$, Revenue $8{,}000$, EBITDA $1{,}600$, and trailing $P/E$ of $9.9\text{x}$. VoltEdge has Market Cap $15{,}600$, Debt $2{,}312$, Cash $850$, Revenue $13{,}000$, EBITDA $2{,}245$, and trailing $P/E$ of $15.0\text{x}$. (1) Compute Net Debt, $\text{EV}$, $\text{EBITDA Margin}$, $\text{EV/EBITDA}$, and $\text{EV/Sales}$ for both companies. (2) Compare NovaTech's relative discount to VoltEdge on $P/E$ versus $\text{EV/EBITDA}$ and explain the difference. (3) Explain why the $\text{EV/Sales}$ gap differs from the $\text{EV/EBITDA}$ gap.

## 9.5 Comparable Company Analysis (CCA): Trading vs. Transaction Multiples

### Two Branches of Relative Valuation: Trading vs. Transaction Comparables
**Public Market vs. Private Deal Benchmarks**
- Compare trading comparables and transaction comparables in terms of data sources, market context, and when each is most appropriate.

**Worked Example: Trading Comparables Valuation — Illustrative Auto Peer Group (Maruti Suzuki)**
- An illustrative listed automotive peer benchmark has Revenue of $\text{Rs. } 1{,}000\text{ cr}$, PAT of $\text{Rs. } 200\text{ cr}$, Book Value of $\text{Rs. } 500\text{ cr}$, and Market Cap of $\text{Rs. } 5{,}000\text{ cr}$. Target company Maruti Suzuki has illustrative Revenue of $\text{Rs. } 2{,}000\text{ cr}$, PAT of $\text{Rs. } 300\text{ cr}$, and Book Value of $\text{Rs. } 1{,}250\text{ cr}$. (1) Compute the peer $P/\text{Revenue}$, $P/E$, and $P/B$ multiples. (2) Apply them to Maruti Suzuki to find its implied valuation range and simple average. (3) Analyze why $P/E$ and $P/B$ break down for a loss-making, asset-light startup (e.g., $\text{PAT} = -\text{Rs. } 200\text{ cr}$).

**Worked Example: Transaction Comparables and Hybrid Triangulation — Frontier AI and Quick Commerce**
- (1) To value Anthropic (illustrative IPO revenue $\$100\text{B}$) with no pure-play listed peers, bankers examine OpenAI's illustrative private funding rounds: Series A ($\$500\text{M}$ revenue, $\$10\text{B}$ valuation), Series B ($\$5\text{B}$ revenue, $\$50\text{B}$ valuation), and Series C ($\$10\text{B}$ revenue, $\$150\text{B}$ valuation). Compute OpenAI's implied $P/\text{Revenue}$ multiples and apply the Series C multiple to value Anthropic. (2) To value Zepto (illustrative revenue $\text{Rs. } 2{,}500\text{ cr}$), bankers use a transaction comparable (Zomato acquiring Blinkit at $\text{Rs. } 10{,}000\text{ cr}$ on $\text{Rs. } 1{,}000\text{ cr}$ revenue) and a trading comparable (listed Swiggy at $\text{Rs. } 40{,}000\text{ cr}$ market cap on $\text{Rs. } 5{,}000\text{ cr}$ revenue). Compute Zepto's implied valuation under each benchmark and state the resulting valuation range.

### The Institutional Three-Step CCA Framework
**Peer Screening, Normalization, and Aggregation**
- State the three steps of institutional Comparable Company Analysis.
- Specify the four quantitative screening criteria used to filter a broad universe of companies into a defensible peer group.
- Explain how non-recurring items distort multiples, how to normalize earnings for after-tax one-off charges or gains, and why analysts prefer the peer median over the peer mean (excluding the target company).

### Full CCA Walkthrough: Valuing NovaTech Against Its Peer Set
**Worked Example: Full Comparable Company Analysis (CCA) for NovaTech Ltd**
- Given FY2025 data (monetary figures in $\text{Rs. crore}$, price in $\text{Rs.}$, shares in $\text{crore}$): VoltEdge (Price $195$, Shares $80$, Rev $13{,}000$, EBITDA $2{,}245$, Reported NP $1{,}040$, Equity $5{,}780$, Debt $2{,}312$, Cash $850$, One-off $0$); Narmada Home Electronics (Price $190$, Shares $26$, Rev $4{,}000$, EBITDA $700$, Reported NP $380$, Equity $1{,}900$, Debt $580$, Cash $200$, One-off $0$); Nilgiri Electricals (Price $150$, Shares $38$, Rev $6{,}040$, EBITDA $1{,}000$, Reported NP $500$, Equity $2{,}600$, Debt $1{,}400$, Cash $300$, One-off $0$); Godavari Devices (Price $170$, Shares $50$, Rev $9{,}000$, EBITDA $1{,}500$, Reported NP $500$, Equity $3{,}400$, Debt $1{,}600$, Cash $500$, after-tax non-recurring plant closure charge $180$); Target NovaTech Ltd (Price $160$, Shares $50$, Rev $8{,}000$, EBITDA $1{,}600$, Reported NP $810$, Equity $3{,}200$, Debt $2{,}000$, Cash $400$, One-off $0$). (1) Compute Market Cap, $\text{EV}$, and all four multiples ($P/E$, $P/B$, $\text{EV/EBITDA}$, $\text{EV/Sales}$) for every peer, including unadjusted vs. normalized $P/E$ for Godavari. (2) Compare peer mean and median $P/E$ before and after normalizing Godavari and calculate the resulting shift in NovaTech's implied $P/E$ discount. (3) Compute NovaTech's implied per-share value under all four clean peer medians (showing the $\text{EV}$-to-Equity bridge where required) and state the resulting CCA valuation range.

### Limitations and Analytical Guardrails of CCA
**CCA Limitations**
- Identify the three critical limitations of Comparable Company Analysis and explain how analysts guard against them.

## 9.6 Reconciling Valuation Methods and Investment Synthesis

### Why Valuation Models Diverge: Disagreement as Information
**Diagnostic Drivers of Divergence**
- Explain why DCF, Two-Stage DDM, profit-based multiples ($P/E$, $\text{EV/EBITDA}$), and asset/revenue multiples ($P/B$, $\text{EV/Sales}$) systematically produce different valuations for the same stock.
- Explain what it signals diagnostically when a company's $P/B$ aligns with peers while its $P/E$ and $\text{EV/EBITDA}$ sit far below peer medians.

### Weighted Composite Valuation and the Football Field Range
**Worked Example: Reconciling Valuation Methods via a Weighted Composite Waterfall for NovaTech Ltd**
- An analyst reconciles NovaTech Ltd's six valuation outputs using conviction-based weights: DCF at $5\%$ long-run growth ($\text{Rs. } 224$, weight $40\%$); Normalized $P/E$ ($\text{Rs. } 207$, weight $20\%$); $\text{EV/EBITDA}$ ($\text{Rs. } 198$, weight $20\%$); Two-Stage DDM ($\text{Rs. } 169$, weight $20\%$); $P/B$ ($\text{Rs. } 163$, weight $0\%$); and $\text{EV/Sales}$ ($\text{Rs. } 163$, weight $0\%$). Compute each method's contribution, calculate the weighted composite target price, construct a defensible football-field valuation range, and determine the implied upside or downside relative to NovaTech's current NSE price of $\text{Rs. } 160$.

### Value Bargain vs. Value Trap: Auditing Balance Sheet Watch Items
**Skeptical Risk Audit**
- State the two competing hypotheses whenever a stock's market price sits below the entire intrinsic valuation range.
- Identify the three balance sheet and cash flow watch items that must be audited before acting on NovaTech's apparent valuation discount, and analyze how deterioration in those items affects the valuation range.

## 9.7 Experiential Learning Lab: Relative Valuation Workbook Methodology

### Lab Architecture, Conventions, and Formula Patterns
**Spreadsheet Design and Conventions**
- State the three core analytical lessons illustrated by the Week 9 relative valuation Excel lab.
- State the formula conventions for Enterprise Value, the $\text{EV}$-to-Equity bridge, and peer median construction (specifically regarding inclusion/exclusion of the target company).

### Three-Part Implementation Workflow and Sensitivity Check
**Model Construction and Footnote Sensitivity**
- Outline the formula workflow across Parts A, B, and C of the relative valuation workbook.
- Analyze the quantitative effect on the peer median $P/E$ and implied target share price when a peer's non-recurring after-tax charge is omitted from earnings normalization.
