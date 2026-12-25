> [!info] Beginner-Friendly Lean Notes
> **What This Week Answers:** Why do ordinary machine-learning shortcuts break on stock prices, how do we forecast daily market **risk (volatility)** even when tomorrow's direction is hard to guess, and how do we test trading rules honestly without peeking into the future?
> **Read Time:** ~10 min | **Full Detailed Notes:** [Open Original Note](<../../Trimester 4/AI ML Applications In Finance/Week 9 - Time Series Forecasting, Volatility Modelling (GARCH), and Backtesting.md>)

# The Big Picture: From Independent Borrowers to Unfolding Markets

In Weeks 6–8, every row in your dataset was a separate person or transaction (borrower A's loan didn't depend on borrower B's). **Week 9 enters live financial markets**, where rows are **chronological** (ordered by time)—today's stock price and market panic directly follow yesterday's. Because time flows one way, two normal data-science habits break immediately: predicting raw price levels directly, and randomly shuffling rows into train/test splits.

```mermaid
flowchart LR
    A["9.1 Raw Prices -> Stationary Returns & ARIMA (Mean)"] --> B["9.2 Volatility Clustering & GARCH (Risk)"]
    B --> C["9.3 Walk-Forward Validation & Backtesting (Costs)"]
    C --> D["9.4 Meridian Risk Lab (95% Bands & Leakage Audit)"]
```

---

# 9.1 Time Series Foundations, Stationarity, and ARIMA

A **time series** tracks a number over regular intervals (like daily closing prices): an **equity price** (price of one share of a publicly listed company), a **stock market index** (a weighted scoreboard tracking a basket of companies, like India's **NIFTY 50** or the US **S&P 500**—an index level like $24{,}000$ is a scaled tracker, not the price of one share), or an **exchange rate** (price of one currency in another, e.g., INR per USD).

Every market series mixes three pieces:
1. **Trend:** Long-term direction—**bullish** (rising), **bearish** (falling), or **sideways** (flat).
2. **Seasonality:** Repeating calendar patterns (e.g., year-end festive sales spikes).
3. **Noise:** Unpredictable random shocks and surprise news.

**How prices actually move:** On exchanges like **NSE** or **NASDAQ**, shares are traded among **retail investors** (everyday individuals), **DIIs** (Domestic Institutional Investors—local mutual funds, insurers, pension funds), **FIIs** (Foreign Institutional Investors—overseas funds), **promoters** (founding/controlling owners), and **sovereign entities** (government funds). Buy orders (**bids**) and sell orders (**asks**) line up in an **order book**. If a seller slices a $5{,}000$-share order into a $2{,}000$-share **tranche** (smaller order chunk) while buyers want $10{,}000$ shares, excess demand pushes the **clearing price** (actual matched execution price) up from $2{,}000$ to $2{,}010\text{–}2{,}020\text{ INR}$. How cheaply and quickly a large order can trade without moving the price is called **liquidity** (high liquidity = smooth trades). Sudden news triggers panic selling (**liquidating positions**—selling into cash) or rebounds (**covering positions**—buying back shares to close a **short position**, which is a bet that prices will fall by selling borrowed shares, opposite to a **long position** where you own the share hoping it rises). Unlike guaranteed **fixed-income** products (bank fixed deposits or traditional endowment policies), stocks are uncertain and probabilistic.

## Why Raw Prices Break Forecasting (Stationarity)

Classical models assume the statistical rules of the past still hold tomorrow—called **weak stationarity**, which needs three things to stay constant over time: **(1) constant mean** (no upward/downward drift), **(2) constant variance** (steady wiggle size), and **(3) time-invariant autocovariance** (how strongly today links to $k$ days ago depends only on the gap $k$, not the calendar date).

Raw stock prices **violate stationarity** because they behave like a **random walk** ($P_t = P_{t-1} + \text{drift} + \varepsilon_t$). Under **Efficient Market intuition**, today's price already reflects all public news, so tomorrow's move is mostly unpredictable fresh news ($\varepsilon_t$). Thus raw prices have a **drifting mean** (note: price *drift* = average slope, different from ML *concept drift* where model accuracy decays in production) and **changing variance** (calm months vs. sudden crashes).

## Fixing Stationarity: Differencing, Returns & Unit-Root Tests

To remove trend, we apply **differencing**—looking at *changes* instead of raw levels:
- **First-order difference:** $\Delta y_t = y_t - y_{t-1}$. *(Example: closing prices $100, 102, 105, 103, 106\text{ INR}$ trend upward, whereas their differences $+2, +3, -2, +3$ bounce around a steady level!)*
- **Second-order difference:** $\Delta^2 y_t = \Delta y_t - \Delta y_{t-1}$ (if one round isn't enough).

Because a $10\text{ INR}$ move means something huge on a $100\text{ INR}$ stock and tiny on a $10{,}000\text{ INR}$ stock, finance converts price changes into **returns**:
- **Simple percentage return:** $R_t = \frac{P_t - P_{t-1}}{P_{t-1}}$ — **portfolio-additive across assets** (if $60\%$ is in Stock A at $+10\%$ and $40\%$ in Stock B at $-5\%$, portfolio return is exactly $0.6(10\%) + 0.4(-5\%) = +4\%$).
- **Log return:** $r_t = \ln(P_t / P_{t-1}) = \ln(P_t) - \ln(P_{t-1})$ — **time-additive across days** (two-day log return = exact sum $r_1 + r_2$) and symmetric ($+0.50$ and $-0.50$ cancel to $0$, whereas $+50\%$ then $-50\%$ turns $100$ into $75\text{ INR}$!). *(In code, analysts multiply by $100$ for percent log returns so daily variance sits near $1$ instead of $0.00001$, preventing optimizer errors.)*

**Formal checks for a "unit root"** (the math signature of a non-stationary random walk where $\phi = 1$ in $y_t = \phi y_{t-1} + \varepsilon_t$, so shocks never fade):
- **ADF test (Augmented Dickey-Fuller):** $H_0$ = non-stationary (has a unit root). **Small $p < 0.05$ confirms stationarity!**
- **KPSS test:** Flips the null—$H_0$ = stationary. Running both together catches borderline series.

## Forecasting Average Direction with $\text{ARIMA}(p, d, q)$

**ARIMA** (*AutoRegressive Integrated Moving Average*) forecasts the **conditional mean** (expected next value) of a series $w_t = \Delta^d y_t$ using three integer knobs:
1. **$\text{AR}(p)$ (AutoRegressive):** Uses the past $p$ **actual values** ($w_{t-1}, \dots, w_{t-p}$). In returns, $\phi_1 > 0$ = short-term **momentum** (trends continue); $\phi_1 < 0$ = **mean reversion** (moves bounce back).
2. **$\text{I}(d)$ (Integrated):** Number of differencing rounds to make it stationary. *(Fitting $\text{ARIMA}(p,0,q)$ on stationary log returns is mathematically identical to $\text{ARIMA}(p,1,q)$ on log prices!)*
3. **$\text{MA}(q)$ (Moving Average):** Uses the past $q$ **forecast errors / innovations** ($\varepsilon_{t-1}, \dots, \varepsilon_{t-q}$—yesterday's unforecastable surprise).

$$
w_t = c + \sum_{i=1}^{p} \phi_i w_{t-i} + \varepsilon_t + \sum_{j=1}^{q} \theta_j \varepsilon_{t-j}
$$

**4-step practical recipe:** (1) Pick $d$ using **ADF/KPSS**; (2) spot candidate $(p,q)$ using **ACF** (correlation with lag $k$) and **PACF** (direct correlation at lag $k$ controlling for intermediate lags); (3) compare candidates using **AIC** (Akaike Information Criterion—balances fit vs. extra parameters); (4) run the **Ljung-Box test** on **both raw residuals** (any leftover mean pattern?) and **squared residuals** (any leftover volatility clustering?).
*(Example: If $1$ differencing step passes ADF, and ACF/PACF show correlation at lag $1$ for both past values and past errors → start with **$\text{ARIMA}(1,1,1)$**, check Ljung-Box, and compare AIC against $(2,1,1)$ and $(1,1,2)$.)*

> [!note] What ARIMA Misses
> Because daily market direction is nearly unpredictable, ARIMA gives only tiny mean gains over naive guesses—and **squared residuals still fail Ljung-Box** because market risk changes over time! That brings us to **GARCH**.

---

# 9.2 Volatility Clustering, GARCH(1,1), and Classical vs. ML

In finance, **volatility** ($\sigma$) is the standard deviation of returns—the main yardstick of market risk. With roughly $252$ trading days per year, daily volatility converts to yearly volatility via the **square-root-of-time rule**:

$$
\sigma_{\text{annual}} = \sigma_{\text{daily}} \times \sqrt{252}
$$

*(So $1.0\%$ daily volatility $\approx 15.9\%$ annual volatility!)* Over years, markets cycle through calm vs. crisis **market regimes** and occasionally suffer abrupt **structural breaks** (sudden shifts in market behavior, like COVID-19).

## Two Real-World Facts That Break Constant-Risk Bell Curves

1. **Volatility Clustering:** Big moves (up OR down) tend to be followed by more big moves; calm days follow calm days. Raw returns $r_t$ barely correlate with yesterday, but **squared returns $r_t^2$** correlate strongly!
2. **Fat Tails (Leptokurtosis):** Extreme crashes happen *far* more often than a normal bell curve predicts (**kurtosis $> 3$**, or **excess kurtosis $> 0$**). A normal curve says a $5\sigma$ crash happens once in $1.7$ million trading days, yet real markets saw $5\sigma\text{–}10\sigma$ crashes in 1987, 2008, and March 2020. Therefore, real GARCH models swap Gaussian shocks for a heavy-tailed **Student's $t$-distribution** (lower degrees of freedom $\nu$ = fatter tails; $\nu \to \infty$ = normal curve).

**Why clustering matters for risk teams:**
- **Position sizing & VaR** (*Value-at-Risk* — the loss limit not expected to be crossed at a given confidence level, e.g., $1$-day $95\%$ VaR of $2\%$ means losses beat $2\%$ on only $5\%$ of days): desks cut position size in half when forecast volatility doubles.
- **Margin & collateral:** Brokers and **clearing houses** (central intermediaries guaranteeing trade settlement) demand higher cash/liquid **margin** (security deposit—different from profit margin!) when volatility rises.
- **Derivatives & options:** **Options** (contracts giving the right, not obligation, to buy/sell at a preset price) become more expensive when volatility rises because big upside payoffs get likelier while downside is capped.
*(A constant-volatility model underestimates risk right when a crash hits and wastes capital during calm markets.)*

## How $\text{GARCH}(1, 1)$ Works

**GARCH** (*Generalized AutoRegressive Conditional Heteroskedasticity*) updates today's expected variance $\sigma_t^2$ using yesterday's squared surprise $\varepsilon_{t-1}^2$ and yesterday's variance $\sigma_{t-1}^2$:

$$
\sigma_t^2 = \omega + \alpha \varepsilon_{t-1}^2 + \beta \sigma_{t-1}^2
$$

with $\omega > 0$, $\alpha \ge 0$, $\beta \ge 0$, and **stationarity condition $\alpha + \beta < 1$** (standardized shock $z_t = \varepsilon_t / \sigma_t$ has mean $0$, variance $1$). *(Note: here $\alpha$ and $\beta$ are variance weights—NOT CAPM excess return/market sensitivity or hypothesis-test error!)*

- **$\omega$ (Baseline anchor):** Keeps variance positive and anchors long-run risk.
- **$\alpha$ (Shock reaction):** How fast today's risk jumps after yesterday's surprise (typically $0.05\text{–}0.12$ in stocks).
- **$\beta$ (Persistence):** How slowly yesterday's risk lingers (typically $0.85\text{–}0.92 \gg \alpha$).
- **Total persistence ($\alpha + \beta < 1$):** If $\alpha + \beta \ge 1$, shocks never fade! Otherwise, two handy formulas give shock **half-life** (days for half a spike to fade) and **long-run daily volatility**:

$$
h_{1/2} = \frac{\ln(0.5)}{\ln(\alpha + \beta)}, \qquad \sigma_{\text{LR}} = \sqrt{\frac{\omega}{1 - (\alpha + \beta)}}
$$

*(Worked example: Fitting Student-$t$ $\text{GARCH}(1,1)$ via **MLE** [Maximum Likelihood Estimation] gives $\alpha = 0.089, \beta = 0.872, \nu = 5.17$. Persistence $= 0.089 + 0.872 = 0.961 < 1$; half-life $h_{1/2} = \ln(0.5)/\ln(0.961) \approx \mathbf{17.4\text{ trading days}}$ [$>3$ weeks!]; low $\nu = 5.17$ confirms fat crash tails.)*

| Dimension | ARIMA ($p, d, q$) | GARCH ($1, 1$) |
| :--- | :--- | :--- |
| **Forecasts** | Conditional **mean** (direction / level) | Conditional **variance / volatility** (risk size) |
| **Signal Used** | Autocorrelation in raw returns | Autocorrelation in squared returns (clustering) |
| **Trading Role** | Expected return / macro trend | Risk sizing, VaR, margining, options (**NOT** buy/sell direction!) |

> [!warning] Three GARCH Pitfalls
> 1. **Structural breaks:** Assumes fixed $(\omega, \alpha, \beta)$—sudden crises or rule overhauls can break pre-crisis parameters.
> 2. **Outliers:** Squaring a corrupted exchange price glitch explodes $\sigma_t^2$—clean data first!
> 3. **In-sample fit $\neq$ out-of-sample safety:** Good historical MLE fit can still fail in a brand-new regime.

## Classical Models vs. Machine Learning in Finance

Two landmark studies draw a clear boundary:
- **Hansen & Lunde:** Tested $330$ complex volatility models on single-asset returns—almost none beat plain **$\text{GARCH}(1,1)$** out-of-sample (extra complexity just overfits noise).
- **Gu, Kelly, & Xiu:** Across thousands of stocks with $100+$ company features over decades, **ML** (gradient-boosted trees, neural nets) beat linear models by capturing **nonlinear feature interactions**.

| Choose **Classical (ARIMA / GARCH)** When... | Choose **Machine Learning (GBDT / Neural Nets)** When... |
| :--- | :--- |
| Small-to-moderate **single-series** history (daily/quarterly) | Massive panels (thousands of stocks) or millisecond **HFT** (high-frequency trading) order books |
| Few predictors, weak signal-to-noise | Dozens/hundreds of features with nonlinear interactions |
| Regulators & **risk committees** demand high **explainability** | Team can sustain heavy tuning, drift checks, and re-validation |

*(Quick 4-case exam guide: **Nifty 50 5-yr daily vol** → GARCH; **3,000 stocks $\times$ 100+ features over 20 yrs** → ML; **SBI 5-min intraday vol** → Classical GARCH/HF volatility baseline; **Small bank 15-yr quarterly deposits** [only 60 rows!] → Classical ARIMA.)*

Before replacing a working classical model with ML in production, **SMEs** (subject matter experts) and **risk committees** verify **6 gates**: **(1) Explainability**, **(2) Significant statistical/economic gain**, **(3) Stability across regimes**, **(4) Strict leakage audit**, **(5) Real net P&L** (*Profit and Loss*) or risk gain after costs, and **(6) Operational maintainability** (periodic **model-risk maintenance**).

---

# 9.3 Walk-Forward Validation and Backtesting

Shuffling a time series into random train/test splits (putting March and July in `train` and April in `test`) lets the model peek at July's market regime to predict April—causing **look-ahead bias (temporal data leakage)**. Centered rolling averages (using $t+1, t+2$) do the same.

**Walk-forward validation** enforces strict time order:
1. Train on past window $[1, T_0]$ (e.g., Year 1 = days $1\text{–}365$).
2. Forecast the immediately following unseen block ($T_0+1$ or block $[T_0+1, T_0+k]$).
3. Slide forward by step $k$, add realized outcomes, refit, and repeat across all remaining years.
*(Trade-offs: larger initial window $T_0$ stabilizes estimates but leaves fewer test steps; refit cadence $k$—e.g., every $20$ days instead of daily—saves compute and should **match your live production retraining schedule**.)*

## Backtesting: From Forecasts to Real Money

**Backtesting** simulates actual trades/risk rules driven by walk-forward forecasts and measures real profit and risk *after* trading costs. Never judge by raw total return alone—it hides **leverage** (borrowing to double exposure, which doubles both gains and crashes!). Use four standard metrics:

1. **Annualized Sharpe Ratio ($\text{SR}$):** Average **excess return** (above the **risk-free rate**, like government Treasury bills; often $\approx 0$ in short daily tests) per unit of volatility:
   $$
   \text{SR} = \frac{\bar{r}^{\text{strat}}}{\sigma_{r^{\text{strat}}}} \times \sqrt{252}
   $$
2. **Sharpe Standard Error (Uncertainty):** Over $T_{\text{years}}$ years:
   $$
   \text{SE}(\widehat{\text{SR}}) \approx \sqrt{\frac{1 + 0.5\,\widehat{\text{SR}}^2}{T_{\text{years}}}}
   $$
   *(Halving uncertainty needs $4\times$ more years! Over $2$ years, $\widehat{\text{SR}} = 0.5$ has $\text{SE} \approx 0.75$ → $95\%$ CI $[-1.0, +2.0]$: short backtests rarely prove real skill!)*
3. **Maximum Drawdown (MDD):** Worst percentage drop from a peak to a later trough before recovering (e.g., $100 \to 120 \to 96\text{ INR}$ is a $20\%$ drawdown).
4. **Average Daily Turnover:** $\frac{1}{T}\sum_{t=1}^{T}|w_t - w_{t-1}|$ — fraction of portfolio traded daily (drives costs!).

**Real trading frictions** (measured in **basis points [bps]**, where $1\text{ bp} = 0.01\%$ and $10\text{ bps} = 0.10\%$): **bid-ask spread** (gap between buyer and seller prices), **brokerage commissions** (broker/exchange fees), **slippage** (worse fill price than expected), and **market impact** (your own large order pushing the price against you).

> [!warning] Three Classic Backtesting Traps (and Safeguards)
> 1. **Ignoring transaction costs:** High-turnover strategies look profitable on paper and lose money after $10\text{ bps}$ per trade.
> 2. **Survivorship bias:** Testing only today's surviving index members (e.g., current NIFTY 50) while ignoring failed/delisted companies inflates returns.
> 3. **Overfitting / Data snooping:** Testing hundreds of tweaks on one history memorizes noise.
>
> **Safeguards:** Treat great backtests skeptically—test across **multiple regimes/markets**, audit too-smooth curves for leaks, and run live **paper trading** (real-time signals with fake money) or a tiny pilot first!

---

# 9.4 Meridian Asset Management Lab: Interval Honesty & Leakage Audit

In `Week9_ELC_Starter.ipynb`, you serve the **CRO** (*Chief Risk Officer*) of **Meridian Asset Management** on an **equity index fund** ($1{,}500$ synthetic daily closing prices in `index_prices.csv`; chronological split at `2024-11-01`; $1$-day-ahead forecasts refit every $20$ days).

- **Step 1–3 (Structure, ARIMA, GARCH):** Log prices fail ADF ($p \approx 0.169$); daily percent log returns pass ($p \approx 0$), showing **fat tails** (excess kurtosis $\approx 4.56$) and **clustering** (lag-1 $r_t^2$ ACF $\approx 0.15$). Walk-forward ARIMA barely beats naive zero/expanding-mean baselines, and squared residuals still fail Ljung-Box. Student-$t$ $\text{GARCH}(1,1)$ beats Gaussian on AIC ($\alpha \approx 0.089, \beta \approx 0.872, \nu \approx 5.17$, half-life $\approx 17.4$ days).
- **Step 4–6 ($95\%$ Interval Honesty, Structural Break & CRO Note):** We compare constant expanding volatility ($\hat{\mu}_t \pm 1.96\hat{\sigma}$) against Student-$t$ GARCH ($\hat{\mu}_t \pm z_{0.95,\nu_t}\hat{\sigma}_{\text{GARCH}}$, where `z_standardized_t` rescales Student-$t$ by $\sqrt{(\nu-2)/\nu}$ to unit variance). Variance accuracy is judged by **QLIKE** (lower is better):
  $$
  \text{QLIKE} = \frac{1}{N}\sum_{t=1}^{N}\left(\ln v_t + \frac{y_t^2}{v_t}\right)
  $$
  *Why QLIKE?* Under-predicting risk in a crash makes $y_t^2/v_t$ explode, punishing underestimation far harder than conservative overestimation! Overall coverage can look similar ($\approx 95.4\%$ for GARCH), yet constant volatility hides disaster: it is **too wide in calm times** and **breaks badly in stress**. Detecting a **structural break** causally ($5$-day rolling std $> 1.75\times$ train std) splits the test window into 4 regimes (Calm, Acute Stress Days 1–20, Transition 21–60, Post-Stress). GARCH lags briefly at crash onset (updates *after* shocks hit) before adapting fast via $\alpha \varepsilon_{t-1}^2$. Communicate to the CRO via an $80$-day **fan chart** ($50\%/80\%/95\%$ bands) and clarify that "$95\%$" still means $\approx 1$ in $20$ breach days with no worst-case cap.
- **Step 7 (Volatility-Targeted Backtest):** Using strictly **ex-ante** (known before market open) $\hat{\sigma}_t$, target $0.8\%$ daily vol capped at $2.0\times$ leverage and no shorting: $w_t = \operatorname{clip}(0.8/\hat{\sigma}_t, 0, 2.0)$, with net return $r_t^{\text{strat}} = w_t r_t - |w_t - w_{t-1}|\times 0.10$ ($10\text{ bps}$ cost). Volatility targeting stabilizes risk and shrinks drawdowns, though turnover costs nibble gains and a $2$-year window leaves a wide Sharpe CI.
- **Step 8 (Stretch — ML vs. GARCH & Two Leaks):** A leak-free walk-forward `HistGradientBoostingRegressor` using `.shift(1)` past $|r|$ features (predicting $r_t^2$, floored at $0.05$) struggles to beat GARCH in unfamiliar crashes because **decision trees cannot extrapolate beyond training-set maxima**, whereas GARCH scales linearly with $\varepsilon_{t-1}^2$! Injecting **Leak 1** (random 5-fold CV) or **Leak 2** (`rolling(5, center=True)`) artificially makes QLIKE look amazing—proving why `.shift(1)` and chronology audits are mandatory.

---

# Quick Exam Cheat Sheet

## Plain-English Word List

| Term | Simple Meaning |
| :--- | :--- |
| **Stationarity** | Constant mean, variance, and lag structure over time—violated by trending raw stock prices. |
| **Differencing / Log Return** | Measuring period-to-period change; log returns ($\ln(P_t/P_{t-1})$) add across days, simple returns add across portfolio assets. |
| **ADF / KPSS Tests** | Unit-root stationarity checks (ADF: $p<0.05$ = stationary; KPSS reverses the null). |
| **ARIMA($p,d,q$)** | Forecasts average direction using past values (AR), differencing (I), and past errors (MA). |
| **Volatility Clustering / Fat Tails** | Big moves cluster together ($r_t^2$ autocorrelated); extreme crashes occur far more often than a normal bell curve predicts (use Student-$t$). |
| **$\text{GARCH}(1,1)$** | $\sigma_t^2 = \omega + \alpha\varepsilon_{t-1}^2 + \beta\sigma_{t-1}^2$: forecasts **risk size** (not direction!); needs $\alpha+\beta<1$. |
| **Half-Life ($h_{1/2}$)** | Trading days for half of a volatility spike to decay: $\ln(0.5)/\ln(\alpha+\beta)$. |
| **VaR / Margin / Clearing House** | Worst normal loss threshold / pledged cash safety deposit / central settlement guarantor. |
| **Look-Ahead Bias / Walk-Forward** | Peeking at future data via random splits or centered windows / strict past-to-future rolling retraining. |
| **Sharpe Ratio / MDD / Turnover** | Return per unit of risk ($\times\sqrt{252}$) / worst peak-to-trough drop / daily traded fraction driving costs. |
| **Basis Points (bps) / Slippage** | $1\text{ bp} = 0.01\%$ ($10\text{ bps} = 0.10\%$) / gap between expected trade price and actual fill price. |
| **Survivorship Bias / Data Snooping** | Testing only surviving stocks (ignoring failed ones) / tuning on one history until memorizing noise. |
| **QLIKE** | Asymmetric variance loss ($\ln v_t + y_t^2/v_t$) that heavily punishes underestimating crash risk. |
| **Volatility Targeting / Ex-Ante** | Scaling exposure inversely with forecast risk ($w_t = \text{clip}(0.8/\hat{\sigma}_t, 0, 2.0)$) using only info known *before* trading. |

## How to Answer Typical Subjective Exam Questions

1. **"Why can't we fit ARIMA directly to raw stock prices, and how do we fix it?"** — Raw prices follow a random walk with drifting mean and changing variance (non-stationary). Transform via first-order differencing or **log returns** (time-additive; simple returns are portfolio-additive), confirm with **ADF** ($p < 0.05$) and **KPSS**, pick $(p,q)$ via ACF/PACF + AIC, and check **Ljung-Box** on *both* raw and squared residuals.
2. **"Explain GARCH(1,1) parameters and how ARIMA and GARCH work together."** — ARIMA predicts conditional **mean** (weak signal in markets), while GARCH predicts conditional **variance/volatility** ($\sigma_t^2 = \omega + \alpha\varepsilon_{t-1}^2 + \beta\sigma_{t-1}^2$) to size risk (VaR, margin, volatility targeting—never buy/sell direction!). Cite $\alpha$ (shock reaction), $\beta$ (persistence $\gg\alpha$), $\alpha+\beta<1$ (stationarity), half-life $h_{1/2}$, and Student-$t$ ($\nu$) for fat tails.
3. **"When should a financial firm choose classical ARIMA/GARCH over ML?"** — Cite **Hansen & Lunde** (plain GARCH beats 330 rivals on single-series volatility) vs. **Gu, Kelly, & Xiu** (ML wins on 3,000 stocks $\times$ 100+ features with nonlinear interactions). Classical wins on small/univariate data, explainability, and crisis extrapolation (trees can't extrapolate past training maxima!). List the 6 production governance checks before switching.
4. **"Why does random splitting fail on time series, and what traps ruin backtests?"** — Random splits and centered rolling windows cause **look-ahead bias** (future regimes leak into past). Use chronological **walk-forward validation** matching production refit cadence. Evaluate net of costs (**spreads, commissions, slippage, market impact**) using **Sharpe ratio (+ SE!)**, **MDD**, and **turnover**, guarding against **missing costs**, **survivorship bias**, and **data snooping**, plus **paper trading**.
5. **"Why can two 95% interval models have similar overall coverage yet very different quality?"** — Constant volatility averages out being **too wide in calm regimes** (wasting capital) and **dangerously too narrow during structural breaks/crashes**. Regime-split coverage and asymmetric **QLIKE** expose this failure, showing why adaptive Student-$t$ GARCH is far more honest (even with a brief onset lag).
