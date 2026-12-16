Weeks 6–8 addressed cross-sectional tabular classification (Buy Now, Pay Later default prediction, credit scorecards, and real-time fraud detection), where rows represent independent borrowers or transactions. Week 9 shifts to **chronological financial markets**, where observations form a serially dependent sequence of prices, returns, and volatility regimes. Under temporal dependence, standard cross-sectional practices—regressing directly on raw target levels or using random train-test splits—introduce non-stationarity errors and future data leakage.

This module constructs a leak-free forecasting and risk-modelling pipeline across four stages:
1. **Section 9.1** examines market microstructure, stationarity, differencing, log vs. simple returns, unit-root tests, and linear conditional-mean forecasting via **ARIMA**.
2. **Section 9.2** models time-varying risk—volatility clustering, fat tails, and **$\text{GARCH}(1, 1)$**—and compares classical econometrics against machine learning.
3. **Section 9.3** replaces random splits with chronological **walk-forward validation** and **backtesting** net of transaction costs and estimation uncertainty.
4. **Section 9.4** integrates all components in an end-to-end market-risk lab evaluating $95\%$ interval honesty across a structural break, volatility-targeted backtesting, and temporal leakage audits.

# 9.1 Time Series Foundations, Stationarity, and ARIMA Forecasting

Time series forecasting models how a continuous financial quantity evolves across regularly spaced intervals (such as daily market closes). Typical targets include an **equity price** (the market price of one share of ownership in a publicly listed firm), a **stock market index** (a weighted composite benchmark tracking the aggregate value of a basket of companies—such as India's **NIFTY 50** covering $50$ large-cap firms on the National Stock Exchange, or the US **S&P 500**—where an index level such as $24{,}000$ is a scaled aggregate tracker rather than the currency price of a single share), and an **exchange rate** (the price of one currency quoted per unit of another, e.g., INR per USD).

Fitting regression or classical forecasting models directly to raw price levels yields spuriously high in-sample accuracy that fails out-of-sample because raw financial prices violate **stationarity**.

## Time Series Components and Market Dynamics

Financial price trajectories combine systematic structure with stochastic market disturbances.

> [!abstract] Definition: Components of a Time Series
> A time series $\{y_t\}$ decomposes conceptually into three components:
> 1. **Trend:** The long-term underlying direction over an extended horizon—upward (**bullish**, rising asset valuations), downward (**bearish**, falling valuations), or flat (**sideways**, bounded oscillation).
> 2. **Seasonality:** Systematic patterns repeating at regular calendar or operational intervals (e.g., year-end retail revenue spikes or recurring holiday volume dips).
> 3. **Noise (Residual / Irregular Component):** Unpredictable stochastic fluctuations remaining after trend and seasonality are removed, including one-off exogenous shocks.

In equity markets, these components emerge from exchange microstructure and participant order flow. On exchanges such as India's **NSE** or the US **NASDAQ**, a **listed company** (a firm whose shares trade publicly) has a finite share pool held across **retail investors** (individuals investing personal capital), **domestic institutional investors (DIIs)** (local mutual funds, insurers, and pension funds), **foreign institutional investors (FIIs)** (overseas funds allocating global capital), **promoters** (founding owners or controlling corporate groups), and **sovereign entities** (government-owned investment arms).

Price changes occur through the exchange's order book—the live queue of buy orders (**bids**) and sell orders (**asks**)—governed by order imbalance and **liquidity** (*how rapidly and cheaply a large asset quantity can be bought or sold without adverse price impact*). For example, if a seller holds $5{,}000$ shares last traded at $2{,}000\text{ INR}$ and submits an initial **tranche** (a smaller sliced order chunk) of $2{,}000$ shares while buyers demand $10{,}000$ shares, excess demand drives **clearing prices** (actual matched execution prices) upward to $2{,}010\text{ INR}$ and $2{,}020\text{ INR}$; heavy selling against thin buying interest drives prices sharply downward.

Order flow is further amplified by news shocks and participant sentiment (fear and greed). A sudden geopolitical shock (e.g., a military strike) can trigger rapid intraday sell-offs as participants **liquidate positions** (sell holdings into cash to cut risk), followed by rebounds when participants step back in or **cover positions** (buy back shares to close out short bets). Here a **position** is an open financial exposure: a **long position** owns the asset and profits from price increases, whereas a **short position** borrows and sells shares to repurchase them lower later. Unlike guaranteed **fixed-income products** (bank fixed deposits or traditional endowment insurance policies paying contractually fixed amounts), equity ownership is a residual claim on uncertain corporate profits, so equity returns are inherently **probabilistic** and scale with risk.

Because prices continuously incorporate new supply-demand imbalances and news shocks, their statistical distribution drifts over time—raising the question of whether historical parameters remain valid in the future.

## Stationarity and Why Raw Financial Prices Resist Forecasting

Classical time series models assume that statistical relationships estimated from historical data persist into future periods. Formally, this invariance requirement is **stationarity**.

> [!abstract] Definition: Weak (Covariance) Stationarity
> A time series $\{y_t\}$ is **stationary** if its first two moments are time-invariant:
> 1. **Constant Mean:** $\mathbb{E}[y_t] = \mu$ for all $t$ (no deterministic or stochastic long-term trend).
> 2. **Constant Variance:** $\operatorname{Var}(y_t) = \sigma^2 < \infty$ for all $t$.
> 3. **Time-Invariant Autocovariance Structure:** $\operatorname{Cov}(y_t, y_{t-k})$ depends solely on the lag $k$, not on calendar time $t$.

Without stationarity, parameter estimates and forecast intervals rest on invalid assumptions: for a series with an upward trend, the historical sample mean systematically underestimates future values.

Economically, raw financial prices approximate a **random walk** ($P_t = P_{t-1} + \text{drift} + \varepsilon_t$). Under **Efficient Market intuition**, if $P_{t-1}$ already incorporates all publicly available information, tomorrow's price change is driven primarily by fresh, unforecastable news $\varepsilon_t$ rather than reversion toward past price levels. Because each shock accumulates permanently into the price level, raw prices violate stationarity in two ways:
1. **Drifting Mean:** Equity prices and indices drift over multi-year horizons due to economic growth, inflation, and earnings expansion. *(In financial time series, **drift** denotes the average directional slope of a price process—distinct from ML **concept drift** or **data drift**, where feature distributions or target relationships shift in production.)*
2. **Changing Variance:** Price fluctuations alternate between prolonged calm periods and high-turbulence stress regimes.

Consequently, raw price levels must be transformed into stationary series before classical modelling.

## Achieving Stationarity: Differencing, Returns, and Unit-Root Testing

The primary transformation for removing stochastic trends and stabilizing the mean is **differencing**, which shifts the target from absolute price levels to period-over-period changes.

> [!abstract] Definition: Differencing
> Let $\{y_t\}$ be a time series. The **first-order difference** operator $\Delta$ is:
> $$
> \Delta y_t = y_t - y_{t-1}
> $$
> If $\Delta y_t$ remains non-stationary, **second-order differencing** applies $\Delta$ again:
> $$
> \Delta^2 y_t = \Delta y_t - \Delta y_{t-1} = (y_t - y_{t-1}) - (y_{t-1} - y_{t-2})
> $$

First-order differencing eliminates linear trends and stabilizes the mean of most price series. In practice, analysts pair differencing with **variance-stabilizing transformations** (logarithms, since a $10\text{ INR}$ move has vastly different relative magnitude on a $100\text{ INR}$ stock versus a $10{,}000\text{ INR}$ stock) and verify stationarity with formal unit-root tests.

> [!example] Example: Differencing a Five-Day Stock Price Series
> A stock trades at closing prices of $100, 102, 105, 103,$ and $106\text{ INR}$ over five consecutive trading days. Apply first-order differencing to this series and explain how the transformation alters its statistical behavior.

**Solution:**
Let $P_1 = 100$, $P_2 = 102$, $P_3 = 105$, $P_4 = 103$, and $P_5 = 106$. Computing $\Delta P_t = P_t - P_{t-1}$ yields:

$$
\begin{aligned}
\Delta P_2 &= 102 - 100 = +2 \\
\Delta P_3 &= 105 - 102 = +3 \\
\Delta P_4 &= 103 - 105 = -2 \\
\Delta P_5 &= 106 - 103 = +3
\end{aligned}
$$

The raw series $(100, 102, 105, 103, 106)$ exhibits a clear upward drift from $100$ to $106$. The differenced series $(+2, +3, -2, +3)$ oscillates around a stable level without a steady trend, shifting the modelling target from absolute price level to period-over-period change. On a longer sample, a formal unit-root test would confirm stationarity statistically. $\blacksquare$

### Log Returns vs. Simple Percentage Returns

Raw currency differences $\Delta P_t$ remain scale-dependent across assets and price regimes. Finance therefore normalizes price changes into dimensionless **returns** measuring proportional profit or loss per unit of capital.

> [!abstract] Definition: Simple Return vs. Log Return
> For consecutive asset prices $P_{t-1}$ and $P_t$:
> - The **simple percentage return** is:
>   $$
>   R_t = \frac{P_t - P_{t-1}}{P_{t-1}} = \frac{P_t}{P_{t-1}} - 1
>   $$
> - The **log return** (continuously compounded return) is the first difference of log prices:
>   $$
>   r_t = \ln\!\left(\frac{P_t}{P_{t-1}}\right) = \ln(P_t) - \ln(P_{t-1})
>   $$
>   *(Often scaled to percent log returns $100 \times \ln(P_t / P_{t-1})$ so that daily variance lies near $O(1)$ rather than $O(10^{-5})$, preventing numerical optimizer ill-conditioning in libraries such as `arch`.)*

Choosing between log returns and simple returns depends on **temporal aggregation** versus **cross-asset portfolio aggregation**:

- **Log returns are time-additive:** Multi-period log returns equal the exact sum of single-period log returns:
  $$
  \begin{aligned}
  r_{t-1 \to t+1} &= \ln\!\left(\frac{P_{t+1}}{P_{t-1}}\right) = \ln\!\left(\frac{P_{t+1}}{P_t} \cdot \frac{P_t}{P_{t-1}}\right) \\
                  &= \ln\!\left(\frac{P_{t+1}}{P_t}\right) + \ln\!\left(\frac{P_t}{P_{t-1}}\right) = r_{t+1} + r_t
  \end{aligned}
  $$
  Simple returns compound multiplicatively via $1 + R_{t-1 \to t+1} = (1 + R_t)(1 + R_{t+1})$. In the five-day example ($100 \to 102 \to 105$), simple returns are $2.00\%$ and $2.941\%$ (summing to $4.941\%$, whereas the true two-day simple return is $5.00\%$), while log returns sum exactly to $\ln(105/100) \approx 4.879\%$. Log returns are also symmetric: a $+50\%$ simple gain followed by a $-50\%$ simple drop leaves $100\text{ INR}$ at $75\text{ INR}$ ($-25\%$), whereas log returns of $+0.50$ and $-0.50$ sum to $0$.
- **Simple returns are portfolio-additive across assets:** For portfolio weights $w_A = 0.6$ ($R_{A,t} = +10\%$) and $w_B = 0.4$ ($R_{B,t} = -5\%$), the single-period portfolio return is exact linear combination $R_{p,t} = w_A R_{A,t} + w_B R_{B,t} = 0.6(10\%) + 0.4(-5\%) = +4\%$. Log returns are not linear across portfolio weights. For small daily moves ($|R_t| \lesssim 1\%$), $r_t \approx R_t$; thus log returns are standard for temporal ARIMA/GARCH modelling while simple returns govern portfolio P&L accounting.

### Formal Stationarity Testing: ADF and KPSS

To formalize stationarity beyond visual inspection, analysts test for a **unit root**. In the first-order autoregression $y_t = \phi y_{t-1} + \varepsilon_t$, $|\phi| < 1$ implies geometric shock decay and stationarity around a finite mean, whereas $\phi = 1$ (a root equal to unity in the lag polynomial) implies permanent shock accumulation, unbounded variance growth, and a non-stationary random walk.

1. **Augmented Dickey-Fuller (ADF) Test:** Tests $H_0$: the series has a unit root (non-stationary) against $H_1$: the series is stationary. A small $p$-value (e.g., $p < 0.05$) rejects $H_0$ in favor of stationarity; a large $p$-value (e.g., $p \approx 0.169$ on log prices) fails to reject non-stationarity, requiring differencing.
2. **KPSS Test:** Reverses the hypotheses, testing $H_0$: the series is stationary against $H_1$: unit-root non-stationarity. Running ADF and KPSS jointly provides corroborating evidence when a single test has low statistical power on borderline series.

Once stationarity is verified, linear temporal dependence in the conditional mean can be modelled with **ARIMA**.

## Building an $\text{ARIMA}(p, d, q)$ Forecast

**ARIMA** (**AutoRegressive Integrated Moving Average**) combines three components parameterized by non-negative integers $(p, d, q)$.

> [!abstract] Definition: The Three Components of $\text{ARIMA}(p, d, q)$
> Let $w_t = \Delta^d y_t$ denote the stationary series obtained after $d$ rounds of differencing. An $\text{ARIMA}(p, d, q)$ model combines:
> 1. **AutoRegressive ($\text{AR}(p)$):** Regresses $w_t$ linearly on its own $p$ lagged values $w_{t-1}, \dots, w_{t-p}$.
> 2. **Integrated ($\text{I}(d)$):** Specifies the differencing order $d$ required for stationarity ($d = 1$ for first differences; $d = 2$ for second differences). Fitting $\text{ARIMA}(p, 0, q)$ to stationary log returns is mathematically equivalent to fitting $\text{ARIMA}(p, 1, q)$ to log prices.
> 3. **Moving Average ($\text{MA}(q)$):** Expresses $w_t$ as a linear combination of the current innovation $\varepsilon_t$ and $q$ lagged **forecast errors** $\varepsilon_{t-1}, \dots, \varepsilon_{t-q}$.
>
> The governing $\text{ARIMA}(p, d, q)$ equation with intercept $c$ is:
> $$
> w_t = c + \sum_{i=1}^{p} \phi_i w_{t-i} + \varepsilon_t + \sum_{j=1}^{q} \theta_j \varepsilon_{t-j}
> $$
> where $\phi_1, \dots, \phi_p$ are AR coefficients, $\theta_1, \dots, \theta_q$ are MA coefficients, and $\varepsilon_t$ is a zero-mean **innovation** (the unforecastable surprise arriving at time $t$ relative to information through $t-1$).

In return series, $c$ absorbs average daily drift; $\phi_1 > 0$ captures short-term **momentum** (positive autocorrelation across consecutive returns), whereas $\phi_1 < 0$ captures short-term **mean reversion** (partial reversal of prior moves). Crucially, AR terms model dependence on *past realized values* $w_{t-i}$, whereas MA terms model dependence on *past forecast errors* $\varepsilon_{t-j}$, enabling parsimonious representation of both gradual decay and finite-memory shock adjustments.

### Choosing $(p, d, q)$ and Diagnosing Residuals in Practice

Model specification follows a four-step diagnostic sequence:
1. **Determine $d$ via Stationarity Testing:** Difference until ADF (and KPSS) confirm stationarity.
2. **Identify Candidate $(p, q)$ via ACF and PACF:** Inspect the **Autocorrelation Function (ACF)** ($\operatorname{Corr}(w_t, w_{t-k})$) and **Partial Autocorrelation Function (PACF)** (correlation between $w_t$ and $w_{t-k}$ controlling for lags $1, \dots, k-1$) to bound candidate orders $p$ and $q$.
3. **Compare Candidates via AIC:** Fit a grid of candidate $(p, d, q)$ models and select via **Akaike Information Criterion (AIC)**, which penalizes parameter count to balance goodness-of-fit against overfitting.
4. **Verify White-Noise Residuals:** Apply the **Ljung-Box test** (e.g., at lag $10$) to test whether residual autocorrelations are jointly zero. Diagnostics must be run on **both raw residuals** (verifying no uncaptured linear mean predictability) and **squared residuals** (detecting remaining time-varying volatility clustering).

> [!example] Example: Specifying and Validating an $\text{ARIMA}(1, 1, 1)$ Setup
> Suppose you are modelling a stock's daily price series. First-order differencing removes the drift, and the ADF test confirms that the differenced series is stationary. Inspecting the autocorrelation plots reveals meaningful correlation with both the series' own value from one day prior and its forecast error from one day prior. Specify an appropriate starting ARIMA model and describe the diagnostic workflow to finalize the specification.

**Solution:**
Mapping each diagnostic directly to $(p, d, q)$:
1. One round of differencing achieves stationarity $\implies d = 1$.
2. Significant dependence on the lagged value at lag $1$ $\implies p = 1$.
3. Significant dependence on the lagged forecast error at lag $1$ $\implies q = 1$.

This specifies $\text{ARIMA}(1, 1, 1)$ as the starting baseline. Next, fit $\text{ARIMA}(1, 1, 1)$ on the training sample and run Ljung-Box tests on the raw residuals (and squared residuals) to check for remaining autocorrelation. Finally, compare AIC against neighboring specifications such as $\text{ARIMA}(2, 1, 1)$ and $\text{ARIMA}(1, 1, 2)$ and select the specification achieving the lowest AIC with clean raw-residual diagnostics. $\blacksquare$

> [!note] What ARIMA Leaves Unmodelled
> ARIMA models the conditional mean. Because financial return direction is close to unpredictable, ARIMA typically provides modest mean-forecasting gains over naive baselines, while **squared residuals** continue to fail white-noise tests due to strong autocorrelation in conditional variance. Modelling that time-varying variance is the subject of Section 9.2.

> [!summary] Section 9.1 Summary
> - Financial prices decompose into trend, seasonality, and noise driven by order-book supply/demand, liquidity, and news shocks.
> - Classical models require weak stationarity (constant mean, constant variance, time-invariant autocovariance), which raw random-walk prices violate via drifting means and shifting variance.
> - Differencing and log returns (time-additive, vs. simple returns which are portfolio-additive) yield stationary series verified via ADF and KPSS tests.
> - $\text{ARIMA}(p, d, q)$ models conditional means via $\text{AR}(p)$, $\text{I}(d)$, and $\text{MA}(q)$, specified using ADF, ACF/PACF, AIC, and Ljung-Box tests on raw and squared residuals.

---

# 9.2 Volatility Clustering and GARCH Modelling

While Section 9.1 showed that predicting the *sign* of tomorrow's return via ARIMA yields weak signal, Ljung-Box diagnostics on squared residuals reveal substantial predictability in return *magnitude*. In quantitative finance, **volatility** is the standard mathematical measure of market risk—defined as the standard deviation $\sigma$ of returns over a specified horizon. Assuming roughly $252$ trading days per year and uncorrelated daily log returns, variances add across days ($\sigma_{\text{annual}}^2 \approx 252\,\sigma_{\text{daily}}^2$), giving the square-root-of-time annualization rule:

$$
\sigma_{\text{annual}} = \sigma_{\text{daily}} \times \sqrt{252}
$$

Thus, $1.0\%$ daily volatility corresponds to $1.0\% \times \sqrt{252} \approx 15.9\%$ annualized volatility. Across multi-year histories, volatility is non-constant: markets cycle through persistent **market regimes** (extended low-volatility expansions versus crisis sell-offs) and occasionally undergo abrupt **structural breaks** (shifts in the underlying data-generating parameters).

## Empirical Regularities: Volatility Clustering and Fat Tails

Financial return series across asset classes and eras exhibit two universal stylized facts that invalidate constant-variance Gaussian models.

> [!abstract] Definition: Volatility Clustering
> **Volatility clustering** is the empirical regularity that large return magnitudes—positive or negative—tend to be followed by further large return magnitudes, and small moves tend to be followed by small moves.

Plotting $|r_t|$ or $r_t^2$ reveals alternating high- and low-turbulence regimes: raw returns $r_t$ exhibit near-zero autocorrelation, whereas squared returns $r_t^2$ exhibit strong, statistically significant positive autocorrelation.

### Why Volatility Clustering Matters for Risk Management

Because elevated turbulence persists rather than reverting instantaneously, forward-looking conditional volatility directly governs three institutional risk functions:
1. **Position Sizing and Value-at-Risk (VaR):** Desks scale exposure inversely with forecast risk (e.g., halving equity exposure when forecast volatility doubles) and compute **Value-at-Risk (VaR)**, the loss threshold not expected to be exceeded at a chosen confidence level over a horizon (e.g., a $1$-day $95\%$ VaR of $2\%$ implies losses exceed $2\%$ on only $5\%$ of days).
2. **Margin and Collateral Requirements:** In trading risk, **margin** (distinct from corporate profit margin or SVM classification margin) is the cash or liquid **collateral** pledged to a broker or **clearing house** (the central counterparty guaranteeing trade settlement). Higher forecast volatility prompts clearing houses to raise margin requirements to cover potential overnight losses.
3. **Derivatives and Option Pricing:** **Derivatives** are contracts whose payoffs depend on an underlying asset; an **option** grants the right (without obligation) to buy or sell at a preset strike price before expiration. Higher expected volatility increases the probability of large favorable payoffs while downside is capped at the option premium, raising option prices.

A constant-volatility model systematically underestimates risk during stress regimes—precisely when solvency is threatened—and overestimates risk during calm regimes, tying up excess capital.

### Fat Tails and Heavy-Tailed Shock Distributions

> [!abstract] Definition: Fat Tails (Leptokurtosis)
> A return distribution has **fat tails** when extreme moves occur substantially more frequently than under a Gaussian distribution, yielding **kurtosis $> 3$** (equivalently, **excess kurtosis $> 0$**).

Under a Gaussian distribution, a $5\sigma$ daily move occurs roughly once in $1.7\text{ million}$ trading days, whereas real equity markets experience $5\sigma\text{–}10\sigma$ crashes multiple times per decade (e.g., 1987, 2008, March 2020). Production GARCH models therefore replace Gaussian innovations with a **Student's $t$-distribution** parameterized by degrees of freedom $\nu$ (lower $\nu$ yields heavier tails; $\nu \to \infty$ recovers the Gaussian limit).

## The $\text{GARCH}(1, 1)$ Architecture and Parameter Interpretation

**GARCH** (**Generalized AutoRegressive Conditional Heteroskedasticity**) models time-varying conditional variance as a linear recurrence on past squared shocks and past conditional variances.

> [!abstract] Definition: The $\text{GARCH}(1, 1)$ Model
> Let $\varepsilon_t = r_t - \mu_t$ denote the return innovation at time $t$, with conditional variance $\sigma_t^2 = \operatorname{Var}(\varepsilon_t \mid \mathcal{F}_{t-1})$ given the information set $\mathcal{F}_{t-1}$ available through $t-1$. The $\text{GARCH}(1, 1)$ equation is:
> $$
> \sigma_t^2 = \omega + \alpha \varepsilon_{t-1}^2 + \beta \sigma_{t-1}^2
> $$
> subject to $\omega > 0$, $\alpha \ge 0$, $\beta \ge 0$, and the covariance-stationarity condition $\alpha + \beta < 1$. The standardized shock $z_t = \varepsilon_t / \sigma_t$ is assumed i.i.d. with mean $0$ and unit variance (e.g., standard normal or standardized Student-$t$ with $\nu > 2$).

*(Symbol disambiguation: in CAPM, $\alpha$ denotes excess risk-adjusted return and $\beta$ denotes market sensitivity; in hypothesis testing, $\alpha$ is the Type I error level. In $\text{GARCH}(1, 1)$, $\alpha$ and $\beta$ are strictly non-negative conditional-variance update weights.)*

A large surprise $\varepsilon_{t-1}^2$ immediately elevates $\sigma_t^2$ via $\alpha \varepsilon_{t-1}^2$, and that elevated variance decays gradually through $\beta \sigma_{t-1}^2$, reproducing persistent volatility clusters.

### Reading GARCH Coefficients, Persistence, and Half-Life

Each estimated parameter carries a precise structural role:
1. **Baseline Variance Anchor ($\omega > 0$):** Prevents $\sigma_t^2$ from collapsing to zero and, with $1 - \alpha - \beta$, determines long-run equilibrium variance.
2. **Shock Reaction ($\alpha \ge 0$):** Sensitivity of today's variance to yesterday's squared surprise $\varepsilon_{t-1}^2$ (typically $\alpha \approx 0.05\text{–}0.12$ in equities).
3. **Volatility Persistence ($\beta \ge 0$):** Carryover weight on yesterday's conditional variance $\sigma_{t-1}^2$ (typically $\beta \approx 0.85\text{–}0.92 \gg \alpha$ in equities, indicating slow decay over weeks).
4. **Total Persistence and Stationarity ($\alpha + \beta < 1$):** Governs variance mean-reversion speed (typically $0.95\text{–}0.99$ in equities). At $\alpha + \beta = 1$ (IGARCH) or $\alpha + \beta > 1$, shocks never dissipate and no finite unconditional variance exists.
5. **Half-Life of a Volatility Shock ($h_{1/2}$):** Because expected excess variance decays geometrically by $(\alpha + \beta)^k$ after $k$ periods, setting $(\alpha + \beta)^{h_{1/2}} = 0.5$ gives:
   $$
   h_{1/2} = \frac{\ln(0.5)}{\ln(\alpha + \beta)}
   $$
   As $\alpha + \beta \to 1^-$, $\ln(\alpha + \beta) \to 0^-$ and $h_{1/2}$ grows rapidly.
6. **Long-Run (Unconditional) Daily Volatility ($\sigma_{\text{LR}}$):** Taking unconditional expectations in $\sigma_t^2 = \omega + \alpha \varepsilon_{t-1}^2 + \beta \sigma_{t-1}^2$ using $\mathbb{E}[\varepsilon_{t-1}^2] = \sigma_{\text{LR}}^2$ under $\alpha + \beta < 1$ gives $\sigma_{\text{LR}}^2 = \frac{\omega}{1 - (\alpha + \beta)}$, so:
   $$
   \sigma_{\text{LR}} = \sqrt{\frac{\omega}{1 - (\alpha + \beta)}}
   $$

### ARIMA and GARCH Working Together

In a joint **ARIMA–GARCH** specification, ARIMA models the conditional mean $\hat{\mu}_t$ while GARCH models the conditional standard deviation $\hat{\sigma}_t$ around $\hat{\mu}_t$:

| Dimension | ARIMA ($p, d, q$) | GARCH ($1, 1$) |
| :--- | :--- | :--- |
| **Target Quantity** | Conditional mean (level or expected return $\mu_t$) | Conditional variance / volatility ($\sigma_t^2$ or $\sigma_t$) |
| **Core Inputs** | Lagged values (AR), differencing (I), lagged errors (MA) | Lagged squared innovations ($\varepsilon_{t-1}^2$) and lagged conditional variance ($\sigma_{t-1}^2$) |
| **Empirical Signal Exploited** | Autocorrelation in raw series / returns | Positive autocorrelation in squared or absolute returns (volatility clustering) |
| **Directional Information** | Predicts sign and expected magnitude of next move | Magnitude only (risk-sizing tool, **not** a buy/sell directional signal) |
| **Typical Financial Role** | Mean forecasting, macro/deposit trend forecasting | Risk limits, VaR/prediction intervals, margining, volatility targeting, option pricing |

## Fitting, Interpreting, and Navigating Pitfalls in GARCH

Empirical estimation follows three steps:
1. **Compute Returns:** Transform raw prices into daily (or target-frequency) log returns to satisfy mean stationarity.
2. **Specify and Estimate via MLE:** Fit $\text{GARCH}(1, 1)$, compare Gaussian versus Student-$t$ innovations via AIC, and estimate $(\omega, \alpha, \beta, \nu)$ by **Maximum Likelihood Estimation (MLE)** (e.g., via Python's `arch` library).
3. **Interpret Output Units and Scope:** $\hat{\sigma}_t$ is in the same units as returns (e.g., daily percent) and forecasts return *magnitude*, never price *direction*.

> [!example] Example: Interpreting a Fitted Student-$t$ $\text{GARCH}(1, 1)$ Model
> You fit a $\text{GARCH}(1, 1)$ model with Student-$t$ innovations to daily percent log returns of an equity index and obtain MLE parameter estimates $\alpha \approx 0.089$, $\beta \approx 0.872$, and degrees of freedom $\nu \approx 5.17$. Compute the model's volatility persistence and the half-life of a volatility shock, and interpret what these estimates reveal about the market.

**Solution:**
Total persistence is:

$$
\text{Persistence} = \alpha + \beta = 0.089 + 0.872 = 0.961 < 1
$$

Thus the conditional variance process is covariance-stationary and mean-reverting, though highly persistent. The shock half-life in trading days is:

$$
h_{1/2} = \frac{\ln(0.5)}{\ln(0.961)} \approx \frac{-0.6931}{-0.0398} \approx 17.4 \text{ trading days}
$$

Interpretation:
- **Gradual Decay ($\beta \gg \alpha$):** Nearly $9\%$ of yesterday's squared surprise feeds immediately into today's variance ($\alpha = 0.089$), while $\beta = 0.872$ dominates persistence, requiring $\approx 17.4$ trading days ($> 3$ trading weeks) for half of a volatility shock to decay.
- **Heavy Tails ($\nu \approx 5.17$):** Low degrees of freedom relative to the Gaussian limit ($\nu \to \infty$) confirms substantial excess kurtosis and elevated crash probability. $\blacksquare$

> [!warning] Three Practical Pitfalls When Working with GARCH
> 1. **Structural Breaks:** GARCH assumes time-invariant $(\omega, \alpha, \beta)$; regime shifts (regulatory overhauls, systemic crises such as COVID-19) can invalidate pre-break parameter estimates.
> 2. **Sensitivity to Outliers:** Squaring $\varepsilon_{t-1}$ amplifies corrupted exchange price prints or data anomalies into inflated volatility forecasts, making upstream data cleaning mandatory.
> 3. **In-Sample vs. Out-of-Sample:** Historical MLE fit does not guarantee out-of-sample calibration across unseen regimes.

## Classical Time Series Models vs. Machine Learning in Finance

Empirical benchmarks demonstrate that model choice depends on dimensionality, signal-to-noise ratio, and governance constraints:
- **Univariate Volatility (Hansen & Lunde):** Across $330$ competing volatility models, more complex specifications rarely outperformed plain $\text{GARCH}(1, 1)$ consistently out-of-sample on univariate asset returns, where extra flexibility overfits noise.
- **Cross-Sectional Asset Pricing (Gu, Kelly, & Xiu):** Across panels of thousands of stocks with dozens to hundreds of firm characteristics over multi-decade histories, ML methods (gradient-boosted trees, neural networks) outperformed linear models by capturing high-dimensional **nonlinear interactions**.

| Criterion | Classical Models (ARIMA, GARCH) Preferred | Machine Learning Models (GBDT, Neural Nets) Preferred |
| :--- | :--- | :--- |
| **Sample Size & History** | Small-to-moderate univariate samples | Large datasets (long history, large cross-section, or high frequency) |
| **Predictor Dimensionality** | Univariate or very few predictors | Many predictors (dozens to hundreds of features) |
| **Functional Form** | Weak signal-to-noise ratio; approximately linear or structured variance dynamics | Genuine nonlinear effects and complex feature interactions |
| **Data Frequency** | Low-to-moderate frequency (daily, monthly, quarterly) | High-frequency environments (e.g., intraday / **high-frequency trading (HFT)** order books at millisecond granularity) or rich multi-feature panels |
| **Forecast Horizon & Risk Governance** | Short horizons; high **explainability** required by risk committees and regulators | Teams can sustain rigorous regularization, tuning, and continuous monitoring |

### Production Governance: Replacing a Classical Model with ML

Transitioning a production financial model takes months to multiple quarters with **subject matter experts (SMEs)** (portfolio managers and risk officers) and internal **risk committees** (governance bodies accountable to regulators). Replacing an incumbent classical baseline requires verifying six criteria:
1. **Explainability:** Key drivers can be explained clearly to risk committees and regulators.
2. **Significance of Gain:** Statistical and economic improvements justify added complexity.
3. **Stability Across Regimes and Horizons:** Outperformance holds across multiple periods and market conditions rather than a single window.
4. **Data Leakage Audit:** All features and validation splits are strictly causal and walk-forward.
5. **Business Impact:** Forecast gains translate into improved **P&L** (**Profit and Loss**—realized currency bottom line) or tighter risk control *net* of transaction costs.
6. **Operational Maintainability:** The team can support regularization, retraining, drift monitoring, and periodic **model-risk maintenance** (independent regulatory re-validation).

> [!example] Example: Selecting Classical vs. ML Across Four Financial Use Cases
> For each scenario, determine whether a **classical time series model** or a **machine learning model** is the more appropriate primary choice and justify your reasoning:
> 1. Forecasting next month's Nifty 50 equity index volatility for a risk limit using $5$ years of daily returns.
> 2. Predicting next month's returns for $3{,}000$ listed stocks using $100+$ company characteristics measured over $20$ years.
> 3. Forecasting tomorrow's volatility for a highly liquid stock (such as SBI) from $10$ years of $5$-minute intraday price data.
> 4. Forecasting a small bank's quarterly deposit growth from $15$ years of quarterly data.

**Solution:**
1. **Nifty 50 volatility ($5$ years daily) $\to$ Classical ($\text{GARCH}$):** Univariate volatility problem with $\approx 1{,}250$ daily observations serving a regulated risk limit where explainability is mandatory; $\text{GARCH}(1, 1)$ is hard to beat.
2. **Next-month returns across $3{,}000$ stocks ($100+$ features, $20$ years) $\to$ Machine Learning:** High-dimensional cross-sectional panel ($3{,}000 \times 240$ stock-months $\times 100+$ features) with nonlinear factor interactions suited to GBDTs or neural networks.
3. **Intraday stock volatility ($10$ years of $5$-minute data) $\to$ Classical Volatility Framework ($\text{GARCH}$ / high-frequency volatility model):** Univariate conditional volatility of one asset dominated by volatility clustering; classical volatility models remain the primary baseline unless auxiliary microstructure predictors justify ML maintenance overhead.
4. **Quarterly deposit growth ($15$ years quarterly) $\to$ Classical (ARIMA / seasonal model):** Only $60$ observations; complex ML would severely overfit, whereas parsimonious classical models remain statistically stable and interpretable. $\blacksquare$

> [!summary] Section 9.2 Summary
> - Financial returns exhibit volatility clustering (autocorrelation in $r_t^2$, weak autocorrelation in $r_t$) and fat tails (excess kurtosis $> 0$, modelled with Student-$t$ shocks); daily volatility annualizes via $\sqrt{252}$.
> - $\text{GARCH}(1, 1)$ specifies $\sigma_t^2 = \omega + \alpha \varepsilon_{t-1}^2 + \beta \sigma_{t-1}^2$ ($\alpha$ = shock reaction, $\beta$ = persistence, $\alpha+\beta < 1$ = stationarity), with half-life $h_{1/2} = \ln(0.5)/\ln(\alpha+\beta)$ and equilibrium volatility $\sigma_{\text{LR}} = \sqrt{\omega/(1-\alpha-\beta)}$.
> - Paired in ARIMA–GARCH, GARCH sizes risk (VaR, limits, margining, options) rather than predicting return direction.
> - Classical models excel on small/univariate/explainable tasks; ML adds value on large high-dimensional nonlinear panels when governance overhead is justified.

---

# 9.3 Walk-Forward Validation and Forecast-Driven Backtesting

Having specified ARIMA–GARCH or ML models, validating predictive skill on sequential data requires abandoning standard i.i.d. evaluation splits.

## Why Random Train-Test Splitting Fails for Time Series

Random train-test splitting assumes observations are mutually independent. Because consecutive market observations share trends, autocorrelation, and volatility regimes, shuffling a daily series can place March and July in `train` and April in `test`, allowing the model to condition on future regimes realized after April.

> [!warning] Look-Ahead Bias (Temporal Data Leakage)
> Random splitting of time series—or constructing features using future observations (such as centered rolling windows averaging both before and after day $t$)—introduces **look-ahead bias**, inflating measured performance with future information unavailable at decision time.

This extends the anti-leakage discipline of Modules 6 (resampling inside splits) and 7 (target/feature leakage) into the temporal domain: strictly separating information available at decision time from hindsight.

## Walk-Forward Validation: Mechanics and Design Trade-Offs

> [!abstract] Definition: Walk-Forward Validation
> **Walk-forward validation** preserves strict chronological causality:
> 1. Fit the model on an initial historical window $[1, T_0]$.
> 2. Generate out-of-sample forecasts for the immediately following unseen horizon ($T_0 + 1$, or block $[T_0 + 1, T_0 + k]$).
> 3. Advance the window by step $k$, append realized outcomes to the historical record, refit, and forecast the next unseen block.
> 4. Aggregate evaluation metrics strictly over these out-of-sample forecasts.

> [!example] Example: Five-Year Daily Walk-Forward Validation Setup
> You hold $5$ years of daily equity price data and want to evaluate a model's one-day-ahead forecasting accuracy honestly. Outline a daily walk-forward validation protocol and explain why its computational cost is justified.

**Solution:**
Initialize training on Year $1$ (days $1\text{–}365$) to produce a strictly causal forecast for day $366$. Once day $366$ realizes, retrain on days $1\text{–}366$ to forecast day $367$, repeating day-by-day across the remaining four years. Aggregating errors across these out-of-sample steps yields an honest estimate of live accuracy; although retraining hundreds of times is computationally expensive, it prevents deploying a leaked model that fails on unseen markets. $\blacksquare$

### Choosing Initial Window Size and Re-Estimation Cadence

Two design choices govern walk-forward protocols:
1. **Initial Window Size ($T_0$):** Larger $T_0$ stabilizes initial parameter estimates but leaves fewer out-of-sample steps when history is short.
2. **Step Size (Refit Cadence):** Daily refitting ($k = 1$) maximizes granularity at high compute cost, whereas block refitting (e.g., refitting parameters every $k = 20$ trading days while recursively updating daily forecasts inside each block) reduces compute and should **match the intended live production retraining schedule**.

## Backtesting Forecast-Driven Financial Decisions

Statistical forecast accuracy (e.g., lower RMSE or QLIKE) does not automatically translate into profitable or safe portfolio outcomes once position sizing, turnover, and execution frictions are applied.

> [!abstract] Definition: Backtesting
> **Backtesting** extends walk-forward validation by simulating the actual trading, allocation, or risk-control decisions driven by out-of-sample forecasts and measuring realized financial performance and risk net of execution frictions.

### Risk-Adjusted Backtest Metrics

Evaluating strategies by cumulative return alone ignores **leverage** (borrowing or using derivatives to hold market exposure exceeding own capital, e.g., $2.0\times$ doubles both gains and losses) and tail losses. Standard risk-adjusted metrics include:

1. **Sharpe Ratio ($\text{SR}$):** Measures average **excess return** (return above the **risk-free rate**, such as short-term government Treasury bills; approximated as zero in short-horizon daily comparisons) per unit of return volatility. For daily strategy returns $\{r_t^{\text{strat}}\}$ with sample mean $\bar{r}^{\text{strat}}$ and daily standard deviation $\sigma_{r^{\text{strat}}}$, assuming $252$ trading days per year:
   $$
   \text{SR} = \frac{\bar{r}^{\text{strat}}}{\sigma_{r^{\text{strat}}}} \times \sqrt{252}
   $$
   *(Because annualizing the mean scales by $252$ and annualizing standard deviation scales by $\sqrt{252}$, the ratio scales by $252/\sqrt{252} = \sqrt{252}$.)*
2. **Statistical Uncertainty of the Sharpe Ratio:** Over $T_{\text{years}}$ years, the approximate standard error of $\widehat{\text{SR}}$ is:
   $$
   \text{SE}(\widehat{\text{SR}}) \approx \sqrt{\frac{1 + 0.5\,\widehat{\text{SR}}^2}{T_{\text{years}}}}
   $$
   Halving the standard error requires $4\times$ the sample duration. Over $T_{\text{years}} = 2$ years with $\widehat{\text{SR}} = 0.5$, $\text{SE} \approx \sqrt{1.125 / 2} \approx 0.75$ (approximate $95\%$ CI $[-1.0, +2.0]$), showing that short backtests rarely prove statistically significant skill.
3. **Maximum Drawdown (MDD):** A **drawdown** (distinct from drawing down a loan facility) is the percentage drop from a cumulative equity peak to a subsequent trough prior to recovery (e.g., $100 \to 120 \to 96\text{ INR}$ represents a $(120 - 96)/120 = 20\%$ drawdown). **MDD** is the worst peak-to-trough percentage loss over the backtest.
4. **Average Daily Turnover:** Given daily portfolio weights $w_t$ ($w_t = 1.0$ fully invested, $w_t = 0.6$ for $60\%$ invested / $40\%$ cash, $w_t = 1.5$ for $1.5\times$ leveraged):
   $$
   \text{Turnover} = \frac{1}{T}\sum_{t=1}^{T} |w_t - w_{t-1}|
   $$
   Turnover measures daily traded portfolio fraction and directly scales transaction-cost drag.

## Common Backtesting Pitfalls and Disciplined Skepticism

Key trading-friction definitions:
- **Basis points ($\text{bps}$):** $1\text{ bp} = 0.01\% = 0.0001$ (so $10\text{ bps} = 0.10\% = 0.001$; distinct from linear-algebra basis vectors).
- **Bid-ask spread and brokerage commissions:** The **bid-ask spread** is the gap between highest buyer bid and lowest seller ask paid when crossing the order book; **brokerage commissions** are per-trade broker/exchange fees.
- **Slippage and market impact:** **Slippage** is the adverse gap between theoretical order-generation price and realized fill price; **market impact** is additional adverse price movement caused by a large order consuming order-book liquidity.

> [!warning] Three Classic Backtesting Pitfalls
> 1. **Ignoring Transaction Costs:** Omitting spreads, commissions, slippage, and market impact makes high-turnover strategies appear falsely profitable before deducting realistic costs (e.g., $10\text{ bps}$ per unit weight change).
> 2. **Survivorship Bias:** Backtesting only on currently surviving securities or index constituents (e.g., current NIFTY 50 members) while omitting failed or delisted firms inflates simulated returns.
> 3. **Overfitting to the Backtest Period (Data Snooping):** Evaluating many parameterizations or rules on one historical dataset and selecting the winner fits noise (temporal multiple-testing bias).

### Treating Strong Backtests with Appropriate Caution

Strong backtests serve as provisional evidence, not proof of live profitability. Pre-deployment discipline requires:
1. Testing across **multiple periods, volatility regimes, and markets**;
2. Investigating implausibly smooth equity curves for leakage or missing frictions; and
3. Running live **paper trading** (real-time data, model, and order generation with simulated capital) or a small **limited pilot** to verify fill prices, latency, and cost assumptions.

> [!summary] Section 9.3 Summary
> - Random splitting induces look-ahead bias on serially dependent market data; walk-forward validation enforces strict chronological causality at a refit cadence matching production.
> - Backtesting evaluates forecast-driven decisions via Sharpe ratio (with standard error), maximum drawdown, and turnover net of spreads, commissions, slippage, and market impact.
> - Guarding against missing costs, survivorship bias, and data snooping—and validating via multi-regime tests and paper trading—is mandatory prior to live capital deployment.

---

# 9.4 Experiential Learning: Forecasting an Index — Returns, Volatility, and Interval Honesty

The Week 9 Experiential Learning Lab (`Week9_ELC_Starter.ipynb`) operationalizes Sections 9.1–9.3 from the perspective of a market-risk quant at **Meridian Asset Management**, managing an **equity index fund** (a fund tracking a broad index rather than selecting individual stocks).

## Lab Scenario, Data Schema, and Operational Constraints

The **Chief Risk Officer (CRO)** (senior executive overseeing firm-wide risk limits and shock resilience) requires two deliverables for the fund's **benchmark** index (the reference market index against which performance and risk are measured):
1. Daily expected returns and $95\%$ return prediction intervals tested for **interval honesty** (**empirical coverage** matching nominal $95\%$ across both calm and crisis regimes), plus data-driven structural-break detection.
2. A cost-aware backtest of **volatility targeting** (dynamically scaling equity exposure inversely with forecast volatility to stabilize daily portfolio risk), evaluated alongside classical-vs.-ML comparisons and leakage audits.

The dataset (`index_prices.csv`) contains $1{,}500$ daily synthetic closing levels engineered with trend, fat tails, volatility clustering, a weak predictable return signal, and an embedded stress regime. *(Because the data are synthetic, findings validate methodology rather than transferring to live markets.)*

| Parameter / Resource | Specification in Lab |
| :--- | :--- |
| **Input File & Fields** | `index_prices.csv`: `date` (`DatetimeIndex`), `close` ($1{,}500$ daily index closing levels) |
| **Return Definition** | Daily percent log returns: $r_t = 100 \times \ln(\text{close}_t / \text{close}_{t-1})$, dropping initial `NaN` |
| **Chronological Split** | **Training:** returns up to `2024-11-01` (`START = len(train)`); **Test:** strictly dates after `2024-11-01` |
| **Forecast Horizon & Cadence** | $1$ trading day ahead; models refit every $20$ trading days (`refit_every=20`) unless testing cadence sensitivity |
| **Volatility Targeting Rules** | Target daily volatility $= 0.8\%$ ($\approx 12.7\%$ annualized); leverage cap $= 2.0\times$; transaction cost $= 10\text{ bps}$ ($0.10\%$) per unit weight change |
| **Core Evaluation Metrics** | **RMSE** and **directional hit rate** (mean); **QLIKE** (variance, lower is better) and **empirical coverage** (intervals); **Sharpe ratio** (with SE), **max drawdown**, and **turnover** (backtest) |
| **Software Stack** | Python 3.10+, `pandas`, `numpy`, `scipy`, `statsmodels`, `arch`, `scikit-learn`, `matplotlib` |

## Provided Walk-Forward Infrastructure and Evaluation Functions

Four starter utilities enforce strict causal boundaries and risk-appropriate loss functions:

1. **`walk_forward_arima(ret, start, order=(1, 0, 0), refit_every=20)`:**
   Iterates over test blocks $[b_0, b_1)$ of length `refit_every`. Each block fits `ARIMA(ret.iloc[:b0].values, order=order, trend="c")` strictly prior to $b_0$, appends `ret.iloc[b0:b1].values` with `refit=False`, and extracts one-step-ahead forecasts via `get_prediction(start=b0, end=b1 - 1, dynamic=False).predicted_mean`. Parameters remain frozen within each block while conditioning only on realized past returns.
2. **`walk_forward_garch(ret, start, refit_every=20, dist="t")`:**
   For each block $[b_0, b_1)$, constructs `arch_model(ret.iloc[:b1], mean="Constant", vol="GARCH", p=1, q=1, dist=dist)`, fits strictly through $b_0$ via `model.fit(last_obs=b0, disp="off")`, computes recursive out-of-sample conditional volatility via `model.fix(fit.params).conditional_volatility[b0:b1]`, and records fitted $\nu$ (`fit.params.get("nu", np.nan)`).
3. **`z_standardized_t(level, nu)`:**
   Returns the two-sided quantile multiplier for confidence `level` (e.g., $0.95$) under `arch`'s unit-variance standardized Student-$t$ distribution ($\nu > 2$):
   $$
   z_{\text{level}, \nu} = t^{-1}\!\left(0.5 + \frac{\text{level}}{2};\, \nu\right) \sqrt{\frac{\nu - 2}{\nu}}
   $$
   Here $t^{-1}(0.5 + \text{level}/2;\, \nu)$ is the upper-tail Student-$t$ quantile ($0.975$ for $\text{level} = 0.95$), and $\sqrt{(\nu - 2)/\nu}$ rescales a raw Student-$t$ variable (whose variance is $\nu/(\nu - 2)$) to unit variance so it matches $\hat{\sigma}_t$. As $\nu \to \infty$, $z_{0.95, \nu} \to 1.96$.
4. **`qlike(var_forecast, realised_return)`:**
   Evaluates variance forecasts $v_t = \hat{\sigma}_t^2$ against realized squared returns $y_t^2$ over $N$ test days:
   $$
   \text{QLIKE} = \frac{1}{N}\sum_{t=1}^{N}\left(\ln v_t + \frac{y_t^2}{v_t}\right)
   $$
   Lower QLIKE is better. Because over-forecasting ($v_t > y_t^2$) grows logarithmically via $\ln v_t$ whereas under-forecasting during a crash ($v_t \ll y_t^2$) explodes via $y_t^2/v_t$, QLIKE penalizes risk underestimation far more severely than conservative overestimation.

## End-to-End 9-Step Analytical Workflow

### Step 1 — Load the Series and Diagnose Its Structure

Compute $r_t = 100 \times \ln(\text{close}_t / \text{close}_{t-1})$, split at `2024-11-01` (`START = len(train)`), and run three training diagnostics:
- **Stationarity (`adfuller`):** Log prices (first $1{,}000$ observations) yield $p \approx 0.169$ (non-stationary), while training returns yield $p \approx 0$ (stationary).
- **Tail Thickness & Clustering:** `scipy.stats.kurtosis` yields excess kurtosis $\approx 4.56$ (strong fat tails vs. Gaussian $0$), and `acf` shows lag-$1$ squared-return autocorrelation $\approx 0.15$ (volatility clustering).
- **Visual Check:** Plot a three-panel chart of index level, daily percent returns, and $20$-day rolling volatility.

### Step 2 — ARIMA Mean Model vs. Naive Benchmarks

Since log returns are stationary, $\text{ARIMA}(p, 0, q)$ (`trend="c"`) on returns is equivalent to $\text{ARIMA}(p, 1, q)$ on log prices:
1. Grid-search AIC over $p, q \in \{0, 1, 2\}$ on training returns.
2. Run `acorr_ljungbox` at lag $10$ on both **raw residuals** (mean autocorrelation) and **squared residuals** (remaining ARCH/clustering effects).
3. Evaluate `walk_forward_arima(ret, START, ORDER, refit_every=20)` against two causal naive baselines (**expanding mean** and **zero**) on **RMSE** and **directional hit rate** (fraction of days with correctly predicted return sign).

*Takeaway:* Even when raw residuals pass Ljung-Box, squared residuals remain strongly autocorrelated, and mean-forecast gains over naive benchmarks are marginal.

### Step 3 — Fitting and Interpreting $\text{GARCH}(1, 1)$

Fit `arch_model(train, mean="Constant", vol="GARCH", p=1, q=1, dist=...)` with `dist="normal"` vs. `dist="t"`. Student-$t$ achieves substantially lower AIC due to excess kurtosis, yielding checkpoints $\alpha \approx 0.089$, $\beta \approx 0.872$, $\nu \approx 5.17$, persistence $\alpha + \beta \approx 0.961$, half-life $h_{1/2} \approx 17.4$ trading days, and equilibrium daily volatility $\sigma_{\text{LR}} = \sqrt{\omega/(1 - \alpha - \beta)}$.

### Step 4 — Walk-Forward 95% Prediction Intervals: How Honest Is "95%"?

Using `vol_g, nu_g = walk_forward_garch(ret, START, refit_every=20, dist="t")`, compare two $95\%$ intervals around $\hat{\mu}_t$:
- **Constant-Volatility Benchmark:** $\hat{\mu}_t \pm 1.96\,\hat{\sigma}_{\text{expanding}, t}$ (strictly causal expanding standard deviation prior to $t$).
- **ARIMA–GARCH (Student-$t$):** $\hat{\mu}_t \pm z_{0.95, \nu_t}\,\hat{\sigma}_{\text{GARCH}, t}$ via `z_standardized_t(0.95, nu_g)`.

Evaluate `coverage(y, lower, upper)`, average interval width, and `qlike(vol**2, y)`. Overall ARIMA–GARCH coverage reaches $\approx 95.4\%$. Similar full-sample average coverage hides constant-volatility miscalibration: overly wide bands in calm markets offset severe under-coverage during storms, which QLIKE and regime splits expose.

### Step 5 — Detecting a Structural Break, Regime Analysis, and Refit Frequency

Detect the stress regime causally as the first test date where the **$5$-day rolling return standard deviation exceeds $1.75\times$ the training standard deviation**, partitioning the test window into four regimes:
1. **Calm (pre-break):** test dates prior to detection;
2. **Acute Stress (Days 1–20):** first $20$ trading days from detection;
3. **Transition / Elevated Stress (Days 21–60):** days $21\text{–}60$ post-detection;
4. **Post-Stress (After Day 60):** remaining test dates.

Tabulate regime-level coverage, width, and QLIKE; plot $20$-day rolling coverage; and compare `refit_every` $\in \{5, 20, 60\}$ during acute stress (days $1\text{–}20$). GARCH experiences brief initial coverage lag at onset (since $\sigma_t^2$ updates *after* shocks arrive) before adapting rapidly via $\alpha \varepsilon_{t-1}^2$, while varying `refit_every` isolates the role of recursive variance updating versus parameter re-estimation.

### Step 6 — Communicating Forecast Confidence

1. **Fan Chart:** Plot the final $80$ test days with nested $50\%$, $80\%$, and $95\%$ ARIMA–GARCH intervals overlaid with realized returns.
2. **Live Next-Day Forecast:** Refit ARIMA and GARCH on the full return history to forecast the next day's mean, volatility, and $95\%$ interval.
3. **Executive Note to CRO:** Draft a $3\text{–}4$ sentence plain-language summary stating tomorrow's range, clarifying that $95\%$ implies $\approx 1$ in $20$ exceedance days in normal regimes without bounding worst-case tail losses, and noting temporary breakdown risk during abrupt structural breaks.

### Step 7 — Backtesting a Volatility-Targeted Position with Costs

Using strictly **ex-ante** volatility forecasts $\hat{\sigma}_t$ (*known prior to market open*, vs. *ex-post* hindsight), set daily weights:

$$
w_t = \operatorname{clip}\!\left(\frac{0.8}{\hat{\sigma}_t},\, 0,\, 2.0\right)
$$

Targeting $0.8\%$ daily volatility scales exposure to $1.0$ when $\hat{\sigma}_t = 0.8\%$, halves exposure to $0.5$ when $\hat{\sigma}_t = 1.6\%$, caps leverage at $2.0\times$, and prohibits shorting ($w_t \ge 0$). Net daily percent strategy returns deduct $10\text{ bps}$ ($0.10\%$) per unit turnover:

$$
r_t^{\text{strat}} = w_t r_t - |w_t - w_{t-1}| \times 0.10
$$

Compare **Buy and Hold** ($w_t = 1$), **GARCH-Targeted**, and **Constant-Volatility-Targeted** gross and net of costs across annualized return, annualized volatility, annualized Sharpe ratio, maximum drawdown, average daily turnover, and $\text{SE}(\widehat{\text{SR}}) \approx \sqrt{(1 + 0.5\,\widehat{\text{SR}}^2) / T_{\text{years}}}$. Volatility targeting stabilizes realized risk and mitigates drawdowns, though turnover costs compress net gains and a $\approx 2$-year test window yields wide Sharpe confidence intervals.

### Step 8 (Stretch) — Classical GARCH vs. Machine Learning and Two Ways to Leak

1. **Leak-Free Walk-Forward ML Baseline:** Build strictly causal features via `.shift(1)` before `.rolling()`—five lagged absolute returns $|r_{t-1}|, \dots, |r_{t-5}|$ and rolling averages of past $|r|$ over $5$, $20$, and $60$ days. Train `HistGradientBoostingRegressor(max_depth=3, learning_rate=0.05, max_iter=150)` walk-forward (`refit_every=20`) predicting $r_t^2$, flooring predicted variance at $0.05$ to guard QLIKE against near-zero denominators.
2. **Leak 1 — Random 5-Fold CV:** Score the same days using `KFold(5, shuffle=True)`, leaking future volatility regimes into past predictions.
3. **Leak 2 — Centered Rolling Feature:** Replace the causal $5$-day rolling mean with `rolling(5, center=True)`, peeking at $r_t, r_{t+1}, r_{t+2}$.

On clean walk-forward splits, GARCH remains highly competitive and often outperforms GBDTs during unfamiliar stress shocks because tree leaves cannot extrapolate beyond training-set maxima, whereas GARCH's linear recurrence scales linearly with $\varepsilon_{t-1}^2$. Both leaks artificially deflate QLIKE, illustrating why auditing `.shift(1)` alignment and split chronology is essential.

### Step 9 — Executive Recommendation and Critical Reflection

Write a $150\text{–}250$ word jargon-free CRO memo covering: (1) weak daily mean-forecast skill vs. naive baselines; (2) overall vs. acute-stress $95\%$ interval reliability; (3) structural-break regime findings and adaptation lag; (4) net-of-cost volatility-targeting results and Sharpe uncertainty; and (5) at least two limitations (short sample with one crisis, breakdown under unprecedented shocks, synthetic single-index scope). Conclude with two self-audit reflections on the hardest modelling decision and mandatory pre-production checks (multi-regime testing, real execution slippage, stress scenarios, risk-committee sign-off) prior to enforcing live risk limits.

> [!summary] Section 9.4 Summary
> - The Meridian Asset Management lab operationalizes Week 9 on $1{,}500$ daily observations under strict chronological splits (`2024-11-01`, $20$-day refitting).
> - Student-$t$ $\text{GARCH}(1, 1)$ outperforms constant volatility and Gaussian GARCH on QLIKE and regime-level interval honesty, even when aggregate coverage appears similar.
> - Volatility targeting must be evaluated net of $10\text{ bps}$ turnover costs and Sharpe standard error; walk-forward vs. leaked GBDT comparisons underscore both classical GARCH extrapolation strength and temporal leakage hazards.

Week 9 operated strictly on numerical price and volatility series. Because market prices react rapidly to corporate disclosures, news wires, and policy statements before shocks materialize in quarterly numbers, **Week 10** transitions to **Natural Language Processing (NLP) in Finance**.

---

# Skeleton Index

## 9.1 Time Series Foundations, Stationarity, and ARIMA Forecasting

### Time Series Components and Market Dynamics
- Contrast cross-sectional classification data with chronological financial time series, and distinguish among equity prices, stock market indices, and exchange rates.
- Define the three conceptual components of a time series (including bullish, bearish, and sideways trends) and give a financial example of each.
- Explain how equity prices move in terms of supply, demand, order-book bids/asks, clearing prices, tranches, liquidity, market participant groups (retail, DIIs, FIIs, promoters, sovereign entities), news/sentiment, and human emotion.
- Define long and short positions, liquidating, and covering, and contrast the return structure of guaranteed fixed-income/endowment products with equity market investments.

### Stationarity and Why Raw Financial Prices Resist Forecasting
- State the three formal statistical conditions required for a time series to be stationary.
- Explain why classical forecasting models require stationarity and what goes wrong when applying them to a trending non-stationary price series.
- Explain the random-walk and Efficient Market intuition behind raw financial price behavior, distinguish financial price drift from ML concept drift, and identify the two primary reasons why raw financial price levels violate stationarity.

### Achieving Stationarity: Differencing, Returns, and Unit-Root Testing
- Define first-order and second-order differencing and explain how differencing transforms the modelling objective.
- **Worked Example (Differencing a Five-Day Stock Price Series):** A stock trades at closing prices of $100, 102, 105, 103,$ and $106\text{ INR}$ over five consecutive trading days. Apply first-order differencing to this series and explain how the transformation alters its statistical behavior.
- Define simple percentage returns and log returns, explain why percent scaling is used in software estimation, and contrast their aggregation properties across consecutive time periods versus across assets in a portfolio.
- Explain the statistical meaning of a unit root, and contrast the null and alternative hypotheses of the Augmented Dickey-Fuller (ADF) test and the KPSS test.

### Building an $\text{ARIMA}(p, d, q)$ Forecast
- Define the AutoRegressive (AR), Integrated (I), and Moving Average (MA) components of $\text{ARIMA}(p, d, q)$, write the general model equation, and interpret each parameter and term (including innovations, momentum vs. mean reversion).
- Distinguish carefully between what the AR component models and what the MA component models.
- Explain how an ARIMA model on stationary log returns relates to an ARIMA model on log prices.
- Outline the practical workflow for selecting $(p, d, q)$ using stationarity tests, ACF/PACF plots, AIC, and Ljung-Box diagnostics on both raw and squared residuals.
- **Worked Example (Specifying and Validating an $\text{ARIMA}(1, 1, 1)$ Setup):** Suppose you are modelling a stock's daily price series. First-order differencing removes the drift, and the ADF test confirms stationarity. Autocorrelation plots show meaningful correlation with both the series' value from one day prior and its forecast error from one day prior. Specify an appropriate starting ARIMA model and describe the diagnostic workflow to finalize the specification.
- Explain what key empirical property of financial markets ARIMA fails to capture on its own.

## 9.2 Volatility Clustering and GARCH Modelling

### Empirical Regularities: Volatility Clustering and Fat Tails
- Define volatility in quantitative finance, derive the rule for converting daily volatility to annualized volatility, and distinguish between market regimes and structural breaks.
- Define volatility clustering and describe how to detect it visually and statistically in a return series.
- Contrast the predictability of raw financial returns with the predictability of financial volatility.
- Explain how forward-looking volatility forecasts govern position sizing and Value-at-Risk (VaR), clearing-house margin and collateral requirements, and options/derivatives pricing, and analyze the failure mode of constant-volatility models across calm and stress regimes.
- Define fat tails (excess kurtosis), explain why Gaussian assumptions mischaracterize rare market crashes, and explain how practitioners modify GARCH innovation distributions to account for extreme moves.

### The $\text{GARCH}(1, 1)$ Architecture and Parameter Interpretation
- Expand the acronym GARCH and write the formal conditional variance equation for $\text{GARCH}(1, 1)$, including the information set, standardized shocks, parameter constraints, and stationarity condition.
- Explain the economic meaning of $\omega$, $\alpha$, and $\beta$ in $\text{GARCH}(1, 1)$, contrast GARCH's $\alpha$ and $\beta$ against their meanings in CAPM and hypothesis testing, and compare their typical relative magnitudes in equity markets.
- Derive or state the formulas for total persistence, volatility shock half-life, and long-run unconditional daily volatility in a $\text{GARCH}(1, 1)$ model, and analyze what happens as persistence approaches or violates the stationarity boundary.
- Explain how ARIMA and GARCH work together in a combined ARIMA–GARCH framework.
- Compare ARIMA and GARCH across target quantity, inputs, empirical signal exploited, directional information, and practical financial role.

### Fitting, Interpreting, and Navigating Pitfalls in GARCH
- Outline the three-step practical workflow for fitting and interpreting a GARCH model on financial data.
- Clarify the distinction between a volatility forecast and a directional buy-or-sell trading signal.
- **Worked Example (Interpreting a Fitted Student-$t$ $\text{GARCH}(1, 1)$ Model):** Suppose you fit a $\text{GARCH}(1, 1)$ model with Student-$t$ innovations to daily percent log returns of an equity index and obtain MLE parameter estimates $\alpha \approx 0.089$, $\beta \approx 0.872$, and degrees of freedom $\nu \approx 5.17$. Compute the model's volatility persistence and the half-life of a volatility shock, and interpret what these estimates reveal about the market.
- Identify and explain three major practical pitfalls when deploying GARCH models in real markets.

### Classical Time Series Models vs. Machine Learning in Finance
- Summarize the key takeaways from the Hansen & Lunde volatility comparison study and the Gu, Kelly, & Xiu empirical asset pricing study regarding classical models versus machine learning.
- Compare the conditions under which classical time series models outperform machine learning versus when machine learning adds value in finance.
- List the governance, business-impact (P&L), and technical checks required before replacing a classical ARIMA/GARCH model in production with a machine learning model that shows a small validation margin.
- **Worked Example (Selecting Classical vs. ML Across Four Financial Use Cases):** Determine whether a classical time series model or a machine learning model is the more appropriate primary choice, and justify your reasoning, for each case:
  1. Forecasting next month's Nifty 50 equity index volatility for a risk limit using $5$ years of daily returns.
  2. Predicting next month's returns for $3{,}000$ listed stocks using $100+$ company characteristics measured over $20$ years.
  3. Forecasting tomorrow's volatility for a highly liquid stock (such as SBI) from $10$ years of $5$-minute intraday price data.
  4. Forecasting a small bank's quarterly deposit growth from $15$ years of quarterly data.

## 9.3 Walk-Forward Validation and Forecast-Driven Backtesting

### Why Random Train-Test Splitting Fails for Time Series
- Explain why the independence assumption of random train-test splitting fails on time series data.
- Define look-ahead bias (temporal data leakage) and trace how a random split across months of a year or a centered rolling feature creates it.
- Connect Module 9's temporal anti-leakage discipline to the leakage warnings from Modules 6 and 7.

### Walk-Forward Validation: Mechanics and Design Trade-Offs
- Describe the step-by-step mechanics of walk-forward validation and explain why it mirrors live production.
- **Worked Example (Five-Year Daily Walk-Forward Validation Setup):** Suppose you hold $5$ years of daily equity price data and want to evaluate a model's one-day-ahead forecasting accuracy honestly. Outline a daily walk-forward validation protocol and explain why its computational cost is justified.
- Analyze the trade-offs involved in choosing the initial training window size and the walk-forward step size (retraining cadence).

### Backtesting Forecast-Driven Financial Decisions
- Explain what backtesting adds on top of pure walk-forward forecast validation.
- Define leverage, risk-free rate, excess return, the annualized Sharpe ratio (including its daily-to-annualized scaling), its approximate standard error as a function of sample duration, maximum drawdown, and average daily turnover.
- Explain why evaluating strategies solely by total cumulative return is insufficient.

### Common Backtesting Pitfalls and Disciplined Skepticism
- Define basis points ($\text{bps}$), bid-ask spread, brokerage commissions, slippage, and market impact.
- Define and analyze the impact of three major backtesting pitfalls: ignoring transaction costs, survivorship bias, and overfitting to the backtest period (data snooping).
- Explain why a strong backtest result must be treated as provisional and describe the validation safeguards—including out-of-regime testing, paper trading, and limited pilots—practitioners apply before committing significant real capital.

## 9.4 Experiential Learning: Forecasting an Index — Returns, Volatility, and Interval Honesty

### Lab Scenario, Data Schema, and Operational Constraints
- Describe the Meridian Asset Management risk-modelling scenario (including the roles of the CRO, benchmark index, volatility targeting, and interval honesty / empirical coverage), the schema of `index_prices.csv`, the chronological train-test split, and the operational constraints and evaluation metrics.

### Provided Walk-Forward Infrastructure and Evaluation Functions
- Explain how `walk_forward_arima` and `walk_forward_garch` prevent future data leakage while using periodic block parameter re-estimation.
- Derive the formula for the two-sided standardized Student-$t$ quantile multiplier (`z_standardized_t`) and explain why the variance-standardization factor is necessary.
- State the formula for QLIKE variance loss and analyze why its mathematical asymmetry is especially appropriate for financial risk management.

### End-to-End 9-Step Analytical Workflow
- **Lab Task (Step 1 — Series Structure & Diagnostics):** Load `index_prices.csv`, compute daily percent log returns, split chronologically at `2024-11-01`, and test stationarity (ADF on log prices vs. returns), tail thickness (excess kurtosis), and volatility clustering (ACF of raw vs. squared returns), alongside a three-panel visual check. Assess whether prices and returns are stationary and evaluate whether a constant-volatility Gaussian model is appropriate for the return series.
- **Lab Task (Step 2 — ARIMA Mean Model vs. Naive Benchmarks):** On training returns, run an AIC grid search over $\text{ARIMA}(p, 0, q)$ for $p, q \in \{0, 1, 2\}$, choose an order, run Ljung-Box tests (lag $10$) on raw and squared residuals, and compare walk-forward ARIMA forecasts (`refit_every=20`) against expanding-mean and zero benchmarks on RMSE and directional hit rate. Evaluate whether ARIMA provides useful mean-forecasting skill.
- **Lab Task (Step 3 — $\text{GARCH}(1, 1)$ Volatility Modelling):** Fit Gaussian and Student-$t$ $\text{GARCH}(1, 1)$ models to training returns, compare AIC, and for the better model report $\alpha$, $\beta$, persistence, shock half-life, and long-run daily volatility. Interpret what these parameters imply about volatility dynamics after a large market move.
- **Lab Task (Step 4 — Walk-Forward 95% Prediction Intervals):** Construct walk-forward $95\%$ intervals around the ARIMA mean forecast using both expanding constant volatility and Student-$t$ GARCH volatility. Compare overall empirical coverage, average interval width, and QLIKE, and evaluate whether similar overall coverage implies equal model quality.
- **Lab Task (Step 5 — Structural Break Detection, Regime Evaluation, and Refit Frequency):** Detect a structural break in the test period using the first date where the $5$-day rolling return standard deviation exceeds $1.75\times$ the training standard deviation. Partition the test period into calm, acute stress (days $1$–$20$), transition (days $21$–$60$), and post-stress regimes; compare coverage, width, and QLIKE across regimes, plot $20$-day rolling coverage, and evaluate how varying `refit_every` $\in \{5, 20, 60\}$ affects performance in the first $20$ crisis days.
- **Lab Task (Step 6 — Communicating Forecast Confidence):** Produce an $80$-day fan chart showing nested $50\%$, $80\%$, and $95\%$ ARIMA–GARCH ranges with realized returns, refit on all data to forecast the next trading day's return, volatility, and $95\%$ range, and draft a $3$–$4$ sentence plain-language message for the CRO stating what "95%" does and does not promise and when it fails.
- **Lab Task (Step 7 — Volatility-Targeted Backtest with Costs):** Backtest ex-ante daily position weights clipped to $[0, 2]$ targeting $0.8\%$ daily volatility with $10\text{ bps}$ per-unit turnover cost. Compare Buy-and-Hold, GARCH-Targeted, and Constant-Volatility-Targeted strategies with and without costs across annualized return, annualized volatility, Sharpe ratio, maximum drawdown, and average daily turnover, and evaluate statistical confidence using the Sharpe ratio standard error.
- **Lab Task (Step 8 Stretch — Classical GARCH vs. ML & Leakage Audit):** Build strictly causal lagged and rolling absolute-return features to train walk-forward `HistGradientBoostingRegressor` predicting squared returns (floored at $0.05$) and compare regime-level QLIKE against GARCH. Then inject Leak 1 (random $5$-fold CV with shuffling) and Leak 2 (centered $5$-day rolling window), evaluate the impact of each leak on measured ML performance, and explain how to detect such leaks in practice.
- **Lab Task (Step 9 — Executive Recommendation & Reflection):** Write a $150$–$250$ word jargon-free recommendation to the CRO synthesizing mean skill, overall vs. stress interval reliability, structural-break findings, backtest evidence and statistical limits, and at least two honest limitations; then reflect on the hardest modelling decision and its settling evidence, and specify the pre-deployment checks required before setting live risk limits.
