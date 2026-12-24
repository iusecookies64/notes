> [!info] Lean Exam Briefing
> **The Big Picture:** Financial markets are chronological, noisy, and prone to sudden storms—so forecasting requires stationary returns for the average move (`ARIMA`), dynamic risk models for clustering volatility (`GARCH`), and leak-free chronological testing (`walk-forward` + cost-aware `backtesting`).
> **Read Time:** ~7 min | **Full Deep-Dive:** [Open Original Note](<../../Trimester 4/AI ML Applications In Finance/Week 9 - Time Series Forecasting, Volatility Modelling (GARCH), and Backtesting.md>)

# The Big Picture: What This Week Is Really About

Think back to Weeks 6–8: Buy Now, Pay Later defaults, credit scorecards, and fraud detection. Those were all **cross-sectional** problems—each row was an independent borrower or transaction, so shuffling rows into train and test splits made total sense. Week 9 walks straight out of the credit department and onto the trading floor. In financial markets, observations arrive in **strict time order**, where today's price leans on yesterday's, calm weeks give way to sudden crashes, and peeking even one day into the future wrecks your entire evaluation.

If you try to apply naive tabular habits here—say, fitting a regression directly on raw stock prices or running a random train-test split—your model will look brilliant on paper and blow up in live trading. Raw prices wander endlessly without a fixed mean, volatility swells in bursts rather than staying politely constant, and shuffled splits quietly leak tomorrow's crisis into today's training data.

So Week 9 builds one cohesive, leak-free pipeline in four moves: first, tame wandering prices into stationary returns and forecast the average move (**9.1**); next, model the *size* of market swings and tail risk (**9.2**); then test everything honestly across time and trading costs (**9.3**); and finally, tie all three pieces together inside the Meridian Asset Management market-risk lab (**9.4**).

```mermaid
flowchart LR
    A["Raw Prices (Non-Stationary)"] --> B["Log Returns + ADF/KPSS (9.1)"]
    B --> C["ARIMA Mean Model (9.1)"]
    C --> D["GARCH(1,1) Risk & Fat Tails (9.2)"]
    D --> E["Walk-Forward + Backtest (9.3)"]
    E --> F["CRO Risk Lab & Leakage Audit (9.4)"]
```

---

# 9.1 Time Series Foundations, Stationarity, and ARIMA Forecasting

## Why Markets Refuse to Sit Still

Before touching a model, it helps to picture what a price chart actually represents. Common targets include an **equity price** (one share of a firm), a **stock market index** (a weighted basket tracking many firms—like India's **NIFTY 50** covering $50$ large-cap NSE companies or the US **S&P 500**, where an index level like $24{,}000$ is a scaled tracker rather than a single share's price), and an **exchange rate** (one currency priced per unit of another, e.g., INR per USD). Conceptually, any time series splits into three pieces: **trend** (long-run direction: **bullish** up, **bearish** down, or **sideways** flat), **seasonality** (repeating calendar patterns like holiday volume dips), and **noise** (unpredictable shocks and residuals).

Where do those wild wiggles come from? Real-time order books on exchanges like **NSE** or **NASDAQ**, where buy orders (**bids**) and sell orders (**asks**) collide among **retail investors**, **domestic institutional investors (DIIs)**, **foreign institutional investors (FIIs)**, **promoters**, and **sovereign entities**. When a big buyer wants more shares than sellers offer in a **tranche** (sliced order chunk), **clearing prices** climb; thin buying against panicked selling sends prices plunging. That ease of trading without moving the price against yourself is **liquidity**. Unlike guaranteed **fixed-income products** (bank deposits or endowment policies), equity ownership is a residual claim on uncertain profits—investors open **long** positions (profit when prices rise) or **short** positions (borrow and sell, then **cover** by buying back lower), **liquidating** into cash when fear hits after news shocks.

## Stationarity, Differencing, and Returns

Here is the first big headache: classical forecasting models assume the rules of the past still hold in the future. Formally, they need **weak (covariance) stationarity**:
1. **Constant mean** (no long-term upward or downward trend).
2. **Constant variance** (swings don't explode or shrink over time).
3. **Time-invariant autocovariance** (how closely today relates to $k$ days ago depends only on lag $k$, not on the calendar date).

Raw stock prices fail this test miserably. Under **Efficient Market intuition**, tomorrow's price looks like a **random walk**: yesterday's price already bakes in public news, so today's change is mostly a fresh, unforecastable surprise. Because shocks pile up permanently, raw prices suffer from both a **drifting mean** *(note: financial **drift** is the directional slope of prices—not ML **concept drift** or **data drift**)* and **changing variance** across calm and turbulent eras.

How do you fix a wandering price series? Stop predicting the *level* and start predicting the *change*. **First-order differencing** ($\Delta y_t = y_t - y_{t-1}$) subtracts yesterday from today; in the five-day worked example ($100, 102, 105, 103, 106\text{ INR}$), the trending prices turn into $(+2, +3, -2, +3)$, hovering around a steady center. Even better, finance normalizes currency moves into dimensionless **returns** so a $10\text{ INR}$ move on a $100\text{ INR}$ stock isn't treated the same as on a $10{,}000\text{ INR}$ stock:

| Return Type | Core Formula | Key Property | Where It Shines |
| :--- | :--- | :--- | :--- |
| **Simple Return** ($R_t$) | $(P_t - P_{t-1}) / P_{t-1}$ | **Portfolio-additive** across assets (weighted sum works exactly) | Multi-asset P&L accounting (e.g., $0.6 \times 10\% + 0.4 \times (-5\%) = +4\%$) |
| **Log Return** ($r_t$) | $\ln(P_t / P_{t-1})$ | **Time-additive** across days & symmetric ($+0.50$ then $-0.50$ returns to $0$) | Temporal ARIMA/GARCH modelling (for small daily moves $\lesssim 1\%$, $r_t \approx R_t$) |

> [!note] Why Multiply Log Returns by $100$?
> Practitioners often model **percent log returns** ($100 \times \ln(P_t/P_{t-1})$) so daily variance sits near $O(1)$ instead of $O(10^{-5})$, preventing numerical headaches inside optimizers like Python's `arch` package.

Don't eyeball stationarity—test for a **unit root** (whether past shocks decay or linger forever):
- **ADF (Augmented Dickey-Fuller):** $H_0$ = *non-stationary* (unit root exists). A small $p$-value ($< 0.05$) lets you cheer—the series is stationary. A large $p$-value (like $0.169$ on log prices) says keep differencing.
- **KPSS:** flips the script—$H_0$ = *stationary*. Running both together catches borderline series where one test alone lacks power.

## $\text{ARIMA}(p, d, q)$: Forecasting the Mean

Once your series is stationary, **ARIMA** (**AutoRegressive Integrated Moving Average**) models the **conditional mean** using three integer dials:
- **$\text{AR}(p)$** looks at $p$ past realized values—positive $\phi_1$ signals short-term **momentum**, negative $\phi_1$ signals **mean reversion**.
- **$\text{I}(d)$** counts how many rounds of differencing made the series stationary (so fitting $\text{ARIMA}(p, 0, q)$ to stationary log returns is the exact same as fitting $\text{ARIMA}(p, 1, q)$ to log prices).
- **$\text{MA}(q)$** looks at $q$ past *forecast errors* (unforecastable surprises, or innovations), not past realized values.

In practice, building ARIMA follows a clean four-step loop: pick $d$ using ADF/KPSS, inspect **ACF** and **PACF** plots to shortlist candidate $(p, q)$ orders, compare candidates with **AIC** (rewarding fit while penalizing bloat), and run the **Ljung-Box test** on residuals to confirm nothing predictable is left behind. In the $\text{ARIMA}(1, 1, 1)$ worked example, one difference achieves stationarity ($d=1$), lag-1 correlation in both the series and its error suggests $p=1, q=1$, and you still compare neighboring models via AIC before locking it in.

> [!warning] The Twist That Drives the Rest of Week 9
> Always run Ljung-Box on **both raw residuals and squared residuals**. For financial returns, raw residuals often look clean (meaning ARIMA squeezed out almost all directional signal over naive baselines), yet **squared residuals fail loudly**—shouting that the *size* of tomorrow's move is still very predictable! That sets the stage for GARCH.

---

# 9.2 Volatility Clustering and GARCH Modelling

## Stylized Facts: Calm Seas, Storms, and Fat Tails

Once you realize predicting the *direction* of tomorrow's return is a coin flip wrapped in noise, a much smarter question pops up: can you predict how *violent* tomorrow will be? In finance, risk is measured as **volatility**—the standard deviation $\sigma$ of returns. Under roughly $252$ trading days per year, daily volatility scales up via $\sigma_{\text{annual}} = \sigma_{\text{daily}} \times \sqrt{252}$ (so $1.0\%$ daily volatility is about $15.9\%$ annualized).

Two universal quirks of real markets break boring constant-variance bell curves:
1. **Volatility Clustering:** Big moves (up *or* down) breed more big moves; calm days breed more calm days. Raw returns show near-zero autocorrelation, while squared returns $r_t^2$ show strong positive autocorrelation across shifting **market regimes** and abrupt **structural breaks**.
2. **Fat Tails (Leptokurtosis):** Extreme crashes happen *way* more often than a Gaussian bell curve allows (**kurtosis $> 3$**, or **excess kurtosis $> 0$**). Under a normal distribution, a $5\sigma$ daily crash happens once in $1.7\text{ million}$ trading days—yet real markets weathered $5\sigma\text{–}10\sigma$ shocks in 1987, 2008, and March 2020. That is why production models swap normal shocks for a **Student's $t$-distribution** with degrees of freedom $\nu$ (smaller $\nu$ means fatter tails; $\nu \to \infty$ returns to Gaussian).

Predicting volatility accurately isn't academic trivia—it powers three core desk functions: **position sizing & Value-at-Risk (VaR)** (halve your bet when volatility doubles; VaR marks the loss threshold exceeded only, say, $5\%$ of days), **margin and collateral** (clearing houses demand extra cash buffer when volatility spikes—distinct from corporate profit margin or SVM margin), and **derivatives/options pricing** (higher volatility boosts option values because upside grows while downside is capped at the premium). A constant-volatility model blows up exactly when you need it most: underestimating storm risk while locking up excess cash during calm skies.

## $\text{GARCH}(1, 1)$: Modelling Tomorrow's Turbulence

**GARCH** (**Generalized AutoRegressive Conditional Heteroskedasticity**) turns volatility clustering into a beautifully compact feedback loop. Using the latest surprise $\varepsilon_{t-1}$ and yesterday's variance forecast $\sigma_{t-1}^2$:

$$
\sigma_t^2 = \omega + \alpha \varepsilon_{t-1}^2 + \beta \sigma_{t-1}^2
$$

In plain English, this just says: **today's variance equals a small safety floor ($\omega$), plus a slice ($\alpha$) of yesterday's squared shock, plus most ($\beta$) of yesterday's variance.** *(Watch the notation trap: unlike CAPM or hypothesis testing, here $\alpha$ and $\beta$ are strictly non-negative variance-update weights, with $\omega > 0$.)*

Each knob tells a crisp economic story:
- **$\alpha$ (shock reaction):** Typically $0.05\text{–}0.12$ in equities—controls how sharply risk jumps right after a surprise.
- **$\beta$ (persistence):** Typically $0.85\text{–}0.92 \gg \alpha$—carries elevated stress forward for weeks.
- **$\alpha + \beta < 1$ (stationarity):** Typically $0.95\text{–}0.99$; keeps variance mean-reverting toward a finite long-run equilibrium $\sigma_{\text{LR}} = \sqrt{\omega / (1 - \alpha - \beta)}$. If $\alpha + \beta = 1$ (**IGARCH**) or higher, shocks never fade.
- **Half-life ($h_{1/2}$):** Tells you how many trading days it takes for half of a volatility spike to wash away. In the worked Student-$t$ $\text{GARCH}(1, 1)$ example ($\alpha \approx 0.089$, $\beta \approx 0.872$, $\nu \approx 5.17$), persistence hits $0.961$—meaning half a shock takes **$17.4$ trading days** (over three weeks!) to decay, while low $\nu$ confirms heavy crash risk.

## Pairing ARIMA–GARCH and Navigating Pitfalls

In practice, you fit returns via **Maximum Likelihood Estimation (MLE)** (comparing Gaussian vs. Student-$t$ by AIC), and pair ARIMA and GARCH as specialists rather than rivals:

| Dimension | $\text{ARIMA}(p, d, q)$ | $\text{GARCH}(1, 1)$ |
| :--- | :--- | :--- |
| **Predicts** | Conditional **mean** ($\mu_t$) | Conditional **variance/volatility** ($\sigma_t^2, \sigma_t$) |
| **Signal Used** | Autocorrelation in raw returns | Autocorrelation in squared/absolute returns |
| **Direction?** | Yes (sign + expected size) | **Magnitude only**—never a buy/sell signal |
| **Finance Role** | Expected return / macro trends | Risk limits, VaR, margin, vol targeting, options |

Three real-world pitfalls can bite GARCH: **structural breaks** (crisis regimes can make pre-break parameters stale), **outlier sensitivity** (squaring a bad exchange print blows up $\sigma_t^2$, so clean your data first), and mistaking an **in-sample MLE fit** for honest out-of-sample calibration.

## Classical Models vs. Machine Learning

Should you throw GBDTs or neural nets at everything? Empirical benchmarks say *it depends on the shape of the problem*. **Hansen & Lunde** tested $330$ volatility models and found complex specs rarely beat plain $\text{GARCH}(1, 1)$ on univariate asset returns—extra flexibility just fits noise. By contrast, **Gu, Kelly, & Xiu** showed ML shines across huge cross-sectional panels (thousands of stocks, $100+$ firm characteristics, multi-decade histories) rich in nonlinear interactions.

| Best Fit | Conditions | Worked Case-Study Examples |
| :--- | :--- | :--- |
| **Classical (ARIMA / GARCH)** | Small-to-moderate univariate samples, weak signal-to-noise, low/medium frequency, regulated explainability | **Nifty 50** daily vol ($5$ yrs $\approx 1{,}250$ obs); **SBI** $5$-min univariate vol ($10$ yrs); small bank **quarterly deposit growth** ($15$ yrs $= 60$ obs) |
| **Machine Learning (GBDT / NN)** | Large cross-sections, dozens-to-hundreds of features, nonlinear interactions, sustained MLOps capacity | Next-month returns for **$3{,}000$ stocks** with **$100+$ features** over $20$ years |

Even when ML squeaks ahead, replacing a live classical model takes months with **SMEs** and **risk committees** because you must verify six things: **explainability**, **statistical/economic significance of the gain**, **stability across regimes**, a **strict leakage audit**, **net-of-cost P&L / risk impact**, and **operational maintainability** (regulatory **model-risk maintenance**).

---

# 9.3 Walk-Forward Validation and Forecast-Driven Backtesting

## No Peeking: Look-Ahead Bias and Walk-Forward Validation

Once you build a nice ARIMA–GARCH or ML model, you face the classic time-series trap: **random train-test splitting**. If you shuffle a year of daily returns, March and July land in `train` while April sits in `test`, letting the model absorb future volatility regimes before predicting April. That is **look-ahead bias (temporal data leakage)**—and building centered rolling averages does the exact same thing. It extends the anti-leakage mindset of Weeks 6–7 straight into time.

The cure is **walk-forward validation**: train strictly on historical data $[1, T_0]$, forecast the next unseen day or block, roll forward to fold realized outcomes into history, refit, and repeat—aggregating errors *only* over unseen out-of-sample steps. In the $5$-year daily example, you start by training on Year $1$ to predict Day $366$, then Days $1\text{–}366$ for Day $367$, and so on. It is compute-heavy, yet it mirrors live production honestly. Two knobs shape the trade-off:
- **Initial window size ($T_0$):** Larger gives steadier parameter estimates, smaller leaves more out-of-sample test steps.
- **Refit cadence ($k$):** Daily refitting ($k=1$) is granular but slow; block refitting (e.g., every $k=20$ trading days while recursively updating daily forecasts inside each block) saves compute and should **match your real production retraining schedule**.

## Backtesting: When Forecasts Meet Real Money

Great RMSE or variance accuracy still doesn't guarantee a safe or profitable strategy. **Backtesting** wraps your walk-forward forecasts inside simulated trading, allocation, or risk-control decisions—and grades them net of real-world friction. Never judge by total cumulative return alone, because cranking up **leverage** (e.g., $2.0\times$ borrowed exposure) doubles both wins and crashes. Use four risk-adjusted metrics instead:

1. **Sharpe Ratio ($\text{SR}$):**
   $$
   \text{SR} = \frac{\bar{r}^{\text{strat}}}{\sigma_{r^{\text{strat}}}} \times \sqrt{252}
   $$
   In plain English, this measures **annualized excess return** (return above the **risk-free rate**, approximated as $0$ in short-horizon daily comparisons) **per unit of annualized volatility**.
2. **Sharpe Uncertainty ($\text{SE}(\widehat{\text{SR}})$):** Short backtests lie! Over $T_{\text{years}} = 2$ years with $\widehat{\text{SR}} = 0.5$, the standard error is $\approx 0.75$ (a rough $95\%$ confidence interval of $[-1.0, +2.0]$). Cutting that uncertainty in half requires **$4\times$ as many years** of data.
3. **Maximum Drawdown (MDD):** The worst peak-to-trough percentage drop before recovery *(distinct from drawing down a loan)*—e.g., $100 \to 120 \to 96\text{ INR}$ is a $20\%$ drawdown.
4. **Average Daily Turnover:** The average fraction of portfolio weight traded each day ($\frac{1}{T}\sum |w_t - w_{t-1}|$), which directly drives your fee bill.

## Execution Frictions, Pitfalls, and Healthy Skepticism

Every trade pays real friction measured in **basis points** ($1\text{ bp} = 0.01\%$, so $10\text{ bps} = 0.10\%$): the **bid-ask spread** (crossing the order book), **brokerage commissions**, **slippage** (worse fill price than theoretical), and **market impact** (your own order pushing the price away). Three classic pitfalls ruin backtests:

> [!warning] Three Backtest Killers
> 1. **Ignoring Transaction Costs:** High-turnover strategies look magical until $10\text{ bps}$ per trade eats the profits alive.
> 2. **Survivorship Bias:** Testing only on *today's* NIFTY 50 members erases delisted or failed firms and inflates returns.
> 3. **Overfitting / Data Snooping:** Trying dozens of rules on one historical sample and crowning the winner fits pure noise.

Treat even a gorgeous backtest as *provisional evidence*, never proof. Before risking real capital, test across **multiple regimes and markets**, scrutinize suspiciously smooth equity curves for hidden leakage, and run live **paper trading** or a small **limited pilot** to check actual fills, latency, and costs.

---

# 9.4 Experiential Learning: Meridian Asset Management Lab

## The Setup and Leak-Free Utilities

Section 9.4 puts every piece to work as a market-risk quant at **Meridian Asset Management**, reporting to the **Chief Risk Officer (CRO)** on a passive **equity index fund**. The lab uses `index_prices.csv`—$1{,}500$ daily *synthetic* closing levels engineered with trend, fat tails, volatility clustering, a weak mean signal, and an embedded crisis (so findings prove *methodology*, not live-market alpha). Returns are daily percent log returns split strictly at `2024-11-01`, forecasted $1$ day ahead with `refit_every=20`.

Four starter utilities enforce honesty:
- **`walk_forward_arima` & `walk_forward_garch`:** Fit parameters strictly before each $20$-day block $[b_0, b_1)$, freeze them during the block, and produce strictly causal recursive one-step-ahead forecasts inside it.
- **`z_standardized_t`:** Computes the two-sided Student-$t$ multiplier, rescaling by $\sqrt{(\nu - 2)/\nu}$ so the distribution has unit variance matching $\hat{\sigma}_t$ (approaching $1.96$ as $\nu \to \infty$).
- **`qlike` (Quasi-Likelihood Variance Loss):**
  $$
  \text{QLIKE} = \frac{1}{N}\sum_{t=1}^{N}\left(\ln v_t + \frac{y_t^2}{v_t}\right)
  $$
  In plain English, lower is better—and because crashes blow up the $y_t^2 / v_t$ ratio while cautious over-estimates grow only logarithmically ($\ln v_t$), **QLIKE punishes *underestimating* risk far harder than overestimating it**.

## The Nine-Step Story: What the Data Actually Showed

Follow the lab's arc as each step answers the CRO's question and raises the next:

- **Steps 1–2 (Diagnose & Mean Model):** `adfuller` confirms raw log prices fail stationarity ($p \approx 0.169$ on the first $1{,}000$ observations), while returns pass cleanly ($p \approx 0$). Excess kurtosis hits $\approx 4.56$ and lag-$1$ squared-return autocorrelation hits $\approx 0.15$—screaming fat tails and clustering. An AIC-selected $\text{ARIMA}(p, 0, q)$ grid search leaves raw residuals looking respectable on lag-$10$ Ljung-Box, yet **squared residuals stay strongly autocorrelated**, and mean forecasts barely beat expanding-mean or zero baselines on RMSE and directional hit rate.
- **Steps 3–4 ($\text{GARCH}(1, 1)$ & "95%" Interval Honesty):** Student-$t$ GARCH beats Gaussian GARCH decisively on AIC ($\alpha \approx 0.089, \beta \approx 0.872, \nu \approx 5.17$; persistence $0.961$; half-life $17.4$ days). Comparing walk-forward $95\%$ intervals against an expanding constant-volatility band shows overall coverage near **$\approx 95.4\%$**—but aggregate coverage is a mirage! Constant volatility buys its average by being *too wide* in calm markets and *dangerously narrow* in storms, which **QLIKE** immediately exposes.
- **Steps 5–6 (Structural Break & CRO Communication):** To detect a crisis causally without hindsight, the lab flags the first test date where **$5$-day rolling return std exceeds $1.75\times$ training std**, splitting the test set into **Calm**, **Acute Stress (Days 1–20)**, **Transition (Days 21–60)**, and **Post-Stress (After Day 60)**. Because $\sigma_t^2$ updates *after* shocks arrive, GARCH lags briefly right at crisis onset before adapting rapidly through $\alpha \varepsilon_{t-1}^2$. Varying `refit_every` $\in \{5, 20, 60\}$ separates recursive variance updating from parameter re-estimation. Step 6 translates the math into an $80$-day **fan chart** ($50\%, 80\%, 95\%$ bands), a next-day live forecast, and a crisp CRO note explaining that $95\%$ still expects $\approx 1$ in $20$ breaches in normal times and can break during sudden shocks.
- **Step 7 (Volatility-Targeted Backtest):** Using strictly **ex-ante** volatility forecasts known before the open, the strategy sets daily weight $w_t = \operatorname{clip}(0.8 / \hat{\sigma}_t, 0, 2.0)$ (targeting $0.8\%$ daily / $\approx 12.7\%$ annualized vol, capped at $2.0\times$, no shorting) and deducts **$10\text{ bps}$ per unit turnover**. Volatility targeting stabilizes realized risk and cushions drawdowns compared to Buy-and-Hold, though turnover costs trim net returns and the $\approx 2$-year test window yields wide Sharpe confidence intervals.
- **Step 8 Stretch (ML vs. GARCH & Two Ways to Leak):** A causal `HistGradientBoostingRegressor` (`max_depth=3, learning_rate=0.05, max_iter=150`, variance floored at $0.05$) trained walk-forward on $5$ lagged $|r|$ values plus $5/20/60$-day `.shift(1)` rolling averages runs head-to-head against GARCH. During unfamiliar stress spikes, **GARCH often holds its own or wins**, because decision-tree leaves *cannot extrapolate* beyond training maxima, whereas GARCH scales smoothly with $\varepsilon_{t-1}^2$. Injecting **Leak 1** (`KFold(5, shuffle=True)`) or **Leak 2** (`rolling(5, center=True)`) both artificially slash QLIKE—proving why auditors always check split chronology and `.shift(1)` alignment.
- **Step 9 (Recommendation & Bridge Ahead):** Wrap up with a $150\text{–}250$ word jargon-free CRO memo balancing weak mean skill, regime-level interval reliability, cost-adjusted vol-targeting gains with wide Sharpe SE, and honest limits (short sample, single crisis, synthetic single-index data)—plus pre-production checks before live limits. And because prices move on news wires and disclosures long before quarterly numbers drop, **Week 10** pivots to **NLP in Finance**.

---

# Exam Cheat Sheet: Key Points to Write

## Key Terms & Plain-English Meanings

| Term | Plain-English Meaning |
| :--- | :--- |
| **Weak Stationarity** | Constant mean, constant variance, and autocovariance depending only on lag $k$—required by classical models. |
| **Unit Root / ADF vs. KPSS** | Permanent shock accumulation; ADF tests $H_0$: non-stationary, KPSS tests $H_0$: stationary. |
| **Log vs. Simple Returns** | Log returns add across *time* (used in ARIMA/GARCH); simple returns add across *portfolio assets* (used in P&L). |
| **Volatility Clustering** | Large moves follow large moves; low autocorrelation in $r_t$, high positive autocorrelation in $r_t^2$. |
| **Fat Tails / Excess Kurtosis** | Extreme crashes occur far more often than Gaussian predicts; modelled using Student's $t$ ($\nu$). |
| **$\text{GARCH}(1, 1)$ Persistence** | $\alpha + \beta < 1$; closer to $1$ means longer volatility half-life $h_{1/2}$ after shocks. |
| **Look-Ahead Bias** | Temporal leakage from random splits or centered rolling features peeking at future data. |
| **Walk-Forward Validation** | Strictly chronological train-forecast-roll-refit loop matching production retraining cadence. |
| **Sharpe Ratio & SE** | Annualized excess return per unit vol ($\times \sqrt{252}$); short samples yield huge standard errors. |
| **Maximum Drawdown (MDD)** | Worst peak-to-trough percentage drop before recovery. |
| **QLIKE** | Asymmetric variance loss punishing risk *underestimation* during crashes far more than overestimation. |
| **Volatility Targeting** | Scaling exposure inversely with ex-ante forecast volatility, capped and evaluated net of turnover costs. |
| **Ex-Ante vs. Ex-Post** | Known *before* the market moves vs. known only *afterward* with hindsight. |

## If Asked in the Exam

1. **"Why can't we run standard regression / random splits on raw stock prices?"** → Hit weak stationarity (mean/variance/autocovariance), random walk & Efficient Market intuition, drifting mean vs. changing variance, differencing/log returns + ADF & KPSS, and look-ahead bias (temporal leakage).
2. **"How do ARIMA and GARCH differ, and why use them together?"** → Conditional mean ($\mu_t$) vs. conditional variance ($\sigma_t^2$); Ljung-Box on *raw* vs. *squared* residuals; GARCH is for risk/magnitude (VaR, margin, options, vol targeting), *not* directional buy/sell signals; cite $\alpha$ (shock reaction), $\beta$ (persistence), $\alpha+\beta < 1$, half-life, and Student-$t$ fat tails.
3. **"Classical econometrics vs. ML in finance—when do you pick each?"** → Cite **Hansen & Lunde** ($330$ models vs. $\text{GARCH}(1,1)$ on univariate vol) vs. **Gu, Kelly, & Xiu** (high-dimensional cross-sectional panels); contrast sample size, dimensionality, nonlinearity, explainability, and tree extrapolation limits; list the 6 governance checks (SMEs, risk committees, significance, stability, leakage audit, net P&L, model-risk maintenance).
4. **"How do you honestly validate and backtest a financial strategy?"** → Walk-forward validation ($T_0$ window + production-matched refit cadence); Sharpe + `SE(SR)` (4× time to halve error), MDD, turnover; execution frictions (bps, bid-ask spread, commissions, slippage, market impact); pitfalls (missing costs, survivorship bias, data snooping); safeguards (multi-regime tests, paper trading, limited pilot).
5. **"Why isn't overall 95% interval coverage enough to trust a risk model?"** → Calm/crisis cancellation hiding constant-vol miscalibration; regime-level evaluation across structural breaks (`5-day std > 1.75× train std`); QLIKE's crash-sensitive asymmetry; brief onset adaptation lag in GARCH; plain-language CRO honesty about tail losses and breach frequency.

## Common Traps to Avoid

- **Confusing $\alpha, \beta$, drift, margin, drawdown, or bps across courses:** In GARCH, $\alpha$ and $\beta$ are variance-update weights (not CAPM alpha/beta or Type I error); financial *drift* is price slope (not ML concept drift); trading *margin* is collateral (not profit margin or SVM margin); *drawdown* is peak-to-trough loss (not drawing a loan); *bps* are $0.01\%$ (not basis vectors).
- **Treating GARCH as a buy/sell indicator:** High forecast volatility says a big swing is likely—it never tells you whether the market goes *up* or *down*.
- **Forgetting `.shift(1)` or evaluating gross of costs:** A single unshifted rolling window or missing `10 bps` cost assumption can turn a losing strategy into a fake winner.
- **Trusting a high Sharpe ratio from a short backtest:** Over $2$ years, sampling noise easily dwarfs a $0.5$ Sharpe estimate—always quote uncertainty alongside the headline number.
