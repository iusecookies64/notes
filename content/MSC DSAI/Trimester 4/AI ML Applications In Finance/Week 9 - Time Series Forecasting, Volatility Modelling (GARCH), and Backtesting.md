# 9.1 Time Series Foundations, Stationarity, and ARIMA Forecasting

Over the preceding modules, our financial modelling problems—building a credit scorecard and engineering a fraud detection system—were fundamentally cross-sectional classification tasks. In this module, we pivot to an entirely different prediction paradigm: **time series forecasting**, where our objective is to model how a continuous financial quantity, such as an equity price, an index level, or an exchange rate, evolves chronologically over time.

At first glance, it is tempting to feed raw stock prices directly into an ordinary regression model or a classical forecasting algorithm. Doing so, however, typically produces a model that looks impressively accurate on paper yet fails completely in live markets. The reason comes down to a single foundational property that most raw financial time series do not possess: **stationarity**. Understanding what stationarity is, why financial prices violate it, and how to transform a series responsibly before modelling separates a genuine forecasting system from one that quietly fools its analyst.

## Time Series Components and Market Dynamics

Before fitting any statistical or machine learning model, the honest first step in time series analysis is to recognize what distinct forces generate the series you are looking at. A financial time series is rarely a smooth line; instead, it is a composite of structured movements and unpredictable disturbances.

> [!abstract] Definition: Components of a Time Series
> A time series $\{y_t\}$ can be decomposed conceptually into three underlying components:
> 1. **Trend:** The long-term underlying direction in which a series moves over an extended horizon—upward (bullish), downward (bearish), or flat (sideways).
> 2. **Seasonality:** A systematic pattern that repeats at regular, predictable calendar or operational intervals (such as retail sales rising every December or trading volume dipping during recurring holiday periods).
> 3. **Noise (Residual / Irregular Component):** The unpredictable, essentially random fluctuation that remains after trend and seasonality have been accounted for—including one-off shock events that no systematic model can anticipate.

In equity markets, these components arise directly from real-world market microstructure and human behavior. Stock prices do not move in straight lines because they are continuously renegotiated through the fundamental economic forces of supply and demand. At any moment on an exchange (such as the NSE/Nifty or NASDAQ), a listed company has a finite quantity of shares held across retail investors, domestic institutional investors (DIIs), foreign institutional investors (FIIs), and promoters or sovereign entities. Price moves are driven by the balance of outstanding buy and sell orders, order sizes, and market liquidity. For instance, if a seller holds $5{,}000$ shares of a stock that closed at $2{,}000\text{ INR}$ and splits the sale into an initial tranche of $2{,}000$ shares while buyers demand $10{,}000$ shares, excess demand pushes subsequent clearing prices upward (e.g., to $2{,}010\text{ INR}$ and $2{,}020\text{ INR}$). Conversely, when bad news triggers heavy selling against scarce demand, prices break downward.

Crucially, market order flow is heavily shaped by **information and human emotion**—chiefly fear and greed—propagated through news and social media sentiment. One-time external shocks exemplify the noise component: a sudden geopolitical event (such as a military strike) can cause markets to plunge sharply for a couple of hours as fearful participants liquidate positions, only for prices to rebound once participants reassess safety and cover their positions. Unlike guaranteed fixed-income products—such as bank fixed deposits or traditional endowment insurance policies, where low risk buys a contractually fixed return—equity returns are inherently **probabilistic**, reflecting the fundamental proportionality between risk and expected return.

## Stationarity and Why Raw Financial Prices Resist Forecasting

If we want a mathematical model to extrapolate from historical data into the future, what stability condition must the data satisfy? The answer is **stationarity**.

> [!abstract] Definition: Stationarity
> A time series $\{y_t\}$ is **stationary** (specifically, weakly or covariance stationary) if its core statistical properties remain invariant over time rather than drifting or shifting across periods:
> 1. **Constant Mean:** $\mathbb{E}[y_t] = \mu$ for all $t$ (no predictable long-term upward or downward trend).
> 2. **Constant Variance:** $\operatorname{Var}(y_t) = \sigma^2 < \infty$ for all $t$ (volatility around the mean neither calms dramatically nor explodes across regimes).
> 3. **Time-Invariant Autocorrelation (Autocovariance) Structure:** $\operatorname{Cov}(y_t, y_{t-k})$ depends only on the lag $k$, not on the calendar time $t$.

Why do classical time series models—such as ARIMA—insist on stationarity? Every forecasting model operates under the core assumption that the statistical relationships learned from historical data will continue to hold in the future. Stationarity is what guarantees **stable parameter estimation** and **meaningful sample statistics**. Consider what breaks when you ignore it: in a non-stationary price series with a persistent upward trend, the historical sample mean computed over the past two to five years will systematically underestimate future values. Feeding such a raw series into a classical model yields forecasts and confidence intervals that appear superficially plausible, yet rest on a broken statistical foundation.

Raw financial price levels almost always violate stationarity on two fronts simultaneously:
1. **Drifting Mean:** Stock prices and equity indices drift upward or downward over multi-year horizons due to economic growth, inflation, earnings expansion, or shifting business outlooks.
2. **Changing Variance:** Price fluctuations alternate between prolonged calm periods and sudden turbulent stretches during macroeconomic or market stress events.

For this reason, raw price levels are almost never fed directly into an ARIMA model in professional practice. They must first be transformed into a stationary representation.

## Achieving Stationarity: Differencing, Returns, and Unit-Root Testing

The standard, most widely used transformation for turning a non-stationary price series into a stationary one is **differencing**. Rather than modelling *where* the price level currently sits, differencing shifts our focus to *how much the price changes* from one period to the next.

> [!abstract] Definition: Differencing
> Let $\{y_t\}$ be a time series. The **first-order difference** operator $\Delta$ subtracts the immediately preceding observation from the current observation:
> $$
> \Delta y_t = y_t - y_{t-1}
> $$
> If the first-differenced series remains non-stationary, **second-order differencing** applies the operator a second time:
> $$
> \Delta^2 y_t = \Delta y_t - \Delta y_{t-1} = (y_t - y_{t-1}) - (y_{t-1} - y_{t-2})
> $$

First-order differencing strips away a linear trend and stabilizes the mean for most financial price series. Alongside differencing, practitioners also apply **variance-stabilizing transformations** (such as taking logarithms) and verify stationarity formally rather than relying on visual inspection alone.

> [!example] Example: Differencing a Five-Day Stock Price Series
> Suppose a stock trades at closing prices of $100, 102, 105, 103,$ and $106\text{ INR}$ over five consecutive trading days. Apply first-order differencing to this series and explain how the transformation alters its statistical behavior.

**Solution:**
Let $P_1 = 100$, $P_2 = 102$, $P_3 = 105$, $P_4 = 103$, and $P_5 = 106$. Computing the day-over-day first differences $\Delta P_t = P_t - P_{t-1}$ gives:

$$
\begin{aligned}
\Delta P_2 &= 102 - 100 = +2 \\
\Delta P_3 &= 105 - 102 = +3 \\
\Delta P_4 &= 103 - 105 = -2 \\
\Delta P_5 &= 106 - 103 = +3
\end{aligned}
$$

Notice what changed. The raw series $(100, 102, 105, 103, 106)$ exhibits a clear upward drift from $100$ to $106$. The differenced series $(+2, +3, -2, +3)$, by contrast, oscillates around a relatively stable level without a steady upward trend. Differencing moves the modelling target from the asset's absolute level to its period-over-period change, which is precisely what makes classical stationary models applicable. In real practice, we would follow up by running a formal unit-root test on a sufficiently long differenced series to confirm stationarity statistically. $\blacksquare$

### Log Returns vs. Simple Percentage Returns

When transforming raw financial prices $\{P_t\}$, professional practitioners overwhelmingly prefer **log returns** over simple percentage returns.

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
>   (Often scaled to percentage points as $100 \times \ln(P_t / P_{t-1})$ for numerical stability in software packages.)

Why do log returns serve as the default choice across ARIMA and GARCH workflows? Their decisive mathematical advantage is **time-additivity**. Because logarithms convert ratios into differences, a multi-period log return equals the exact sum of its constituent single-period log returns. For example, over two consecutive days:

$$
\begin{aligned}
r_{t-1 \to t+1} &= \ln\!\left(\frac{P_{t+1}}{P_{t-1}}\right) = \ln\!\left(\frac{P_{t+1}}{P_t} \cdot \frac{P_t}{P_{t-1}}\right) \\
                &= \ln\!\left(\frac{P_{t+1}}{P_t}\right) + \ln\!\left(\frac{P_t}{P_{t-1}}\right) = r_{t+1} + r_t
\end{aligned}
$$

Simple percentage returns do not satisfy clean additivity across time—they compound multiplicatively via $(1 + R_{t-1 \to t+1}) = (1 + R_t)(1 + R_{t+1})$. In the five-day example above, moving from $100 \to 102 \to 105$ yields simple returns of $2.00\%$ and $2.941\%$, which sum to $4.941\%$ rather than the actual two-day simple return of $5.00\%$; log returns sum exactly to $\ln(105/100)$. Furthermore, taking logarithms naturally compresses scale-dependent price variance before differencing removes the trend.

### Formal Stationarity Testing: ADF and KPSS

Visual inspection of a chart is never enough to prove stationarity. Analysts rely on formal hypothesis tests:

1. **Augmented Dickey-Fuller (ADF) Test:** Specifically tests for the presence of a **unit root**, the formal technical signature of non-stationarity. Its null hypothesis ($H_0$) is that the series has a unit root (is non-stationary), while the alternative hypothesis ($H_1$) is stationarity. A very small $p$-value (e.g., $p < 0.05$) allows us to reject $H_0$ and conclude that the series is stationary; a large $p$-value (such as $p \approx 0.169$ on a log-price series) indicates we cannot reject non-stationarity and must difference the series.
2. **KPSS Test:** Serves as a complementary diagnostic check (mentioned alongside ADF in practice) that reverses the null hypothesis—testing stationarity as $H_0$ against a unit-root alternative—providing corroborating evidence when deciding whether differencing has genuinely stabilized the series.

## Building an $\text{ARIMA}(p, d, q)$ Forecast

Once we understand how to verify and achieve stationarity, we can build **ARIMA**, one of the most foundational classical forecasting frameworks in time series analysis. Its acronym—**AutoRegressive Integrated Moving Average**—directly reveals its three interlocking building blocks, governed by three non-negative integer parameters $(p, d, q)$.

> [!abstract] Definition: The Three Components of $\text{ARIMA}(p, d, q)$
> Let $w_t = \Delta^d y_t$ denote the stationary series obtained after differencing the raw series $y_t$ exactly $d$ times. An $\text{ARIMA}(p, d, q)$ model combines:
> 1. **AutoRegressive Component ($\text{AR}(p)$):** Models the current value $w_t$ as a linear function of its own $p$ past values (lags) $w_{t-1}, \dots, w_{t-p}$. It captures direct temporal persistence or positive autocorrelation (where a high value today tends to be followed by a high value tomorrow).
> 2. **Integrated Component ($\text{I}(d)$):** Specifies the differencing order $d$ applied to achieve stationarity ($d = 1$ for first-order differencing; $d = 2$ for second-order differencing). Applying $\text{ARIMA}(p, 0, q)$ directly to stationary log returns is mathematically equivalent to applying $\text{ARIMA}(p, 1, q)$ to log prices.
> 3. **Moving Average Component ($\text{MA}(q)$):** Models the current value $w_t$ as a linear function of the current innovation $\varepsilon_t$ and $q$ past **forecast errors** $\varepsilon_{t-1}, \dots, \varepsilon_{t-q}$.
>
> Putting the three parts together, the general $\text{ARIMA}(p, d, q)$ equation with constant $c$ is:
> $$
> w_t = c + \sum_{i=1}^{p} \phi_i w_{t-i} + \varepsilon_t + \sum_{j=1}^{q} \theta_j \varepsilon_{t-j}
> $$
> where $\phi_1, \dots, \phi_p$ are the autoregressive coefficients, $\theta_1, \dots, \theta_q$ are the moving-average coefficients, and $\varepsilon_t$ is a zero-mean shock (innovation).

Pay close attention to the subtle but vital distinction between the AR and MA terms. The AR term says today's value depends on *yesterday's actual value*; the MA term says today's value depends on *how wrong the model's recent predictions were*. Combining both components enables ARIMA to represent richer real-world temporal dynamics than either pure AR or pure MA could capture alone.

### Choosing $(p, d, q)$ and Diagnosing Residuals in Practice

Selecting appropriate orders $(p, d, q)$ for a real financial series combines formal testing, visual diagnostics, and penalized likelihood comparison:

1. **Determine $d$ via Stationarity Testing:** Apply differencing until formal unit-root testing (the ADF test) confirms stationarity. You cannot sensibly choose $d$ without first verifying stationarity.
2. **Identify Candidate $(p, q)$ via ACF and PACF Plots:** Analysts examine the **Autocorrelation Function (ACF)** and **Partial Autocorrelation Function (PACF)** plots of the stationary series to see how strongly the series correlates with its own lags, providing principled starting candidates for $p$ and $q$.
3. **Compare Candidates Using Information Criteria (AIC):** Rather than relying purely on visual plots, practitioners routinely fit a grid of candidate $(p, d, q)$ specifications and compare their **Akaike Information Criterion (AIC)**. AIC formally balances goodness-of-fit against model complexity, penalizing unnecessary parameters so that we favor parsimonious models that fit well without overfitting noise.
4. **Verify White-Noise Residuals:** After fitting the chosen specification, we inspect the model's residuals to check whether they resemble genuine **white noise**—leaving no systematic autocorrelation uncaptured. Formally, the **Ljung-Box test** evaluates whether autocorrelations up to a given lag (e.g., lag $10$) are jointly zero. Critically, we run the Ljung-Box test on **both raw residuals** (checking whether any conditional mean predictability remains) and **squared residuals** (checking whether time-varying volatility clustering remains unmodelled).

> [!example] Example: Specifying and Validating an $\text{ARIMA}(1, 1, 1)$ Setup
> Suppose you are modelling a stock's daily price series. First-order differencing removes the drift, and the ADF test confirms that the differenced series is stationary. Inspecting the autocorrelation plots reveals meaningful correlation with both the series' own value from one day prior and its forecast error from one day prior. Specify an appropriate starting ARIMA model and describe the diagnostic workflow to finalize the specification.

**Solution:**
We map each diagnostic finding directly to its governing parameter:
1. One round of differencing was needed to achieve stationarity $\implies d = 1$.
2. Meaningful dependence on the value from one day prior $\implies p = 1$.
3. Meaningful dependence on the forecast error from one day prior $\implies q = 1$.

This gives a starting specification of $\text{ARIMA}(1, 1, 1)$, a standard, parsimonious baseline for many financial series. Next, we fit $\text{ARIMA}(1, 1, 1)$ to the training sample and inspect its residuals (visually and via the Ljung-Box test) to verify that no meaningful linear pattern remains left over in the mean residuals. Finally, we compare the AIC of $\text{ARIMA}(1, 1, 1)$ against nearby candidate specifications—such as $\text{ARIMA}(2, 1, 1)$ and $\text{ARIMA}(1, 1, 2)$—and select the specification that achieves the best balance of fit and parsimony without residual autocorrelation. $\blacksquare$

> [!note] What ARIMA Leaves Unmodelled
> ARIMA excels at modelling a series' conditional mean (level and linear temporal dependence). In financial markets, however, directional returns are notoriously close to unpredictable—meaning ARIMA often adds only marginal mean-forecasting skill over naive benchmarks—while **volatility** itself changes dramatically over time in a highly structured way. Even when raw ARIMA residuals look like white noise, their *squares* frequently display strong autocorrelation. Capturing that time-varying volatility is precisely why we turn next to GARCH.

> [!summary] Section 9.1 Summary
> - A time series decomposes into **trend**, **seasonality**, and **noise**; financial prices reflect continuous supply-demand order flow and sentiment-driven shocks.
> - **Stationarity** (constant mean, variance, and autocorrelation structure) is required for classical models to produce valid parameter estimates and forecasts.
> - **Differencing** and **log returns** (valued for time-additivity) transform non-stationary prices into stationary return series, verified formally with the **ADF** (and **KPSS**) tests.
> - $\text{ARIMA}(p, d, q)$ combines lagged values ($\text{AR}(p)$), differencing ($\text{I}(d)$), and lagged forecast errors ($\text{MA}(q)$), selected via ADF testing, ACF/PACF inspection, AIC comparison, and Ljung-Box residual diagnostics.

---

# 9.2 Volatility Clustering and GARCH Modelling

While ARIMA focuses on forecasting the expected *level* or *direction* of a financial series, risk managers and quantitative analysts know that another market property is often far more predictable—and far more consequential for survival: **time-varying volatility**. Look at almost any multi-year stock price chart and you will see extended calm periods punctuated by sudden, turbulent storms that persist before gradually subsiding. That empirical pattern is called **volatility clustering**, and **GARCH** is the classical econometric engine designed specifically to model it.

## Empirical Regularities: Volatility Clustering and Fat Tails

Why is it that predicting whether a stock will go up or down tomorrow is extraordinarily difficult, yet predicting whether tomorrow will be *turbulent* is genuinely feasible?

> [!abstract] Definition: Volatility Clustering
> **Volatility clustering** is the robust empirical regularity in financial markets that large price movements—in either direction (positive or negative)—tend to be followed by further large movements, and calm, small price movements tend to be followed by further calm, small movements.

This phenomenon holds remarkably consistently across equities, currencies, commodities, countries, and historical eras. You can verify volatility clustering directly in raw market data without fitting any model at all: plot the **absolute returns** $|r_t|$ or **squared returns** $r_t^2$ over time rather than the signed returns $r_t$. You will immediately observe alternating clusters where squared or absolute returns stay persistently elevated and stretches where they sit consistently low. Formally, financial return series typically exhibit **little to no autocorrelation in raw returns $r_t$**, yet **strong, statistically significant positive autocorrelation in squared returns $r_t^2$**.

### Why Volatility Clustering Matters for Risk Management

Volatility clustering is not merely an academic curiosity; it directly governs real financial decision-making. Because elevated volatility persists rather than snapping instantly back to its long-run historical average, today's high turbulence is a concrete signal that tomorrow is also likely to be turbulent. Financial institutions rely directly on forward-looking volatility forecasts—not static historical averages—to:
1. **Size risk positions and enforce risk limits** (e.g., scaling down exposure when forecast risk surges).
2. **Set margin and collateral requirements** across trading desks and clearing houses.
3. **Price options and derivatives**, whose valuations depend explicitly on expected future volatility over the life of the contract.

A risk model that assumes constant, unchanging volatility commits the worst possible failure mode in risk management: it **systematically underestimates risk precisely during volatile stress periods**, when getting the risk estimate right matters most of all, while simultaneously overestimating risk (and producing needlessly wide bands) during calm periods.

### Fat Tails and Heavy-Tailed Shock Distributions

Closely linked to volatility clustering is a second universal stylized fact of financial returns: **fat tails** (positive excess kurtosis).

> [!abstract] Definition: Fat Tails (Leptokurtosis)
> A return distribution exhibits **fat tails** when extreme positive or negative market moves occur substantially more frequently than predicted by a standard normal (Gaussian) distribution, resulting in positive **excess kurtosis** (kurtosis above the normal benchmark of $3$, or excess kurtosis $> 0$).

A model that assumes returns follow a plain normal distribution systematically underestimates the probability of severe tail events. Consequently, in serious risk management practice, GARCH models are routinely paired with a heavier-tailed innovation distribution—most commonly a **Student's $t$-distribution** parameterized by degrees of freedom $\nu$ (lower $\nu$ implies fatter tails). That single distributional refinement materially improves how honestly a volatility model captures extreme market behavior.

## The $\text{GARCH}(1, 1)$ Architecture and Parameter Interpretation

**GARCH** stands for **Generalized AutoRegressive Conditional Heteroskedasticity**. Let us unpack that mouthful word by word: *heteroskedasticity* means variance is not constant; *conditional* means today's variance depends on past information; *autoregressive* means it depends on its own past values; and *generalized* indicates that it incorporates both past squared shocks and past conditional variances.

Where ARIMA forecasts *where* the series is expected to go (conditional mean), GARCH forecasts *how wide* the swings are likely to be (conditional variance/volatility), regardless of whether the price moves up or down.

> [!abstract] Definition: The $\text{GARCH}(1, 1)$ Model
> Let $\varepsilon_t = r_t - \mu_t$ denote the return innovation (surprise or forecast error) at time $t$, with conditional variance $\sigma_t^2 = \operatorname{Var}(\varepsilon_t \mid \mathcal{F}_{t-1})$. The $\text{GARCH}(1, 1)$ specification models today's conditional variance as a linear combination of a baseline constant, yesterday's squared surprise, and yesterday's conditional variance:
> $$
> \sigma_t^2 = \omega + \alpha \varepsilon_{t-1}^2 + \beta \sigma_{t-1}^2
> $$
> with $\omega > 0$, $\alpha \ge 0$, $\beta \ge 0$, and the covariance-stationarity condition $\alpha + \beta < 1$. The standardized shock is $z_t = \varepsilon_t / \sigma_t$, where $z_t$ is assumed i.i.d. with mean $0$ and unit variance (e.g., standard normal or standardized Student-$t$ with $\nu > 2$ degrees of freedom).

Notice how cleanly this single equation generates volatility clustering: a large market surprise yesterday (large $\varepsilon_{t-1}^2$, whether up or down) enters through $\alpha \varepsilon_{t-1}^2$ and pushes up today's conditional variance $\sigma_t^2$. That elevated $\sigma_t^2$ then feeds forward into tomorrow's variance through $\beta \sigma_t^2$, and so on, naturally creating persistent waves of heightened volatility that decay gradually back toward equilibrium.

### Reading GARCH Coefficients, Persistence, and Half-Life

Once a $\text{GARCH}(1, 1)$ model is estimated, its parameters carry immediate economic interpretations:

1. **Shock Reaction ($\alpha$):** Measures how sharply today's volatility reacts to fresh news or market surprises ($\varepsilon_{t-1}^2$). A larger $\alpha$ means volatility spikes more aggressively immediately after an unexpected move.
2. **Volatility Persistence ($\beta$):** Measures how strongly yesterday's conditional variance $\sigma_{t-1}^2$ carries forward into today, independent of any new shock. A larger $\beta$ means volatility decays slowly back toward its long-run average. In real equity markets, $\beta$ is typically much larger than $\alpha$, confirming that volatility shocks fade gradually rather than vanishing overnight.
3. **Total Persistence ($\alpha + \beta$):** Governs the overall speed of mean reversion in variance. When $\alpha + \beta$ is close to $1$ (e.g., $0.95$–$0.99$), volatility regimes are highly persistent; covariance stationarity requires $\alpha + \beta < 1$.
4. **Half-Life of a Volatility Shock ($h_{1/2}$):** The number of periods (e.g., trading days) required for half of a volatility shock to dissipate:
   $$
   h_{1/2} = \frac{\ln(0.5)}{\ln(\alpha + \beta)}
   $$
5. **Long-Run (Unconditional) Daily Volatility ($\sigma_{\text{LR}}$):** The equilibrium daily volatility to which multi-step forecasts eventually revert when $\alpha + \beta < 1$:
   $$
   \sigma_{\text{LR}} = \sqrt{\frac{\omega}{1 - (\alpha + \beta)}}
   $$

### ARIMA and GARCH Working Together

In professional quantitative finance, ARIMA and GARCH are rarely treated as mutually exclusive rivals; they are paired together into a unified **ARIMA–GARCH** model. ARIMA forecasts the conditional expected return $\hat{\mu}_t$, while GARCH simultaneously forecasts the conditional standard deviation $\hat{\sigma}_t$ surrounding that expectation. Together, they answer two complementary questions: *where do we expect the series to go?* (ARIMA) and *how uncertain is that forecast right now?* (GARCH). Two days with the exact same ARIMA expected return deserve completely different position sizes and risk limits if one carries a narrow GARCH uncertainty band and the other carries a wide, crisis-regime band.

| Dimension | ARIMA ($p, d, q$) | GARCH ($1, 1$) |
| :--- | :--- | :--- |
| **Target Quantity** | Conditional mean (level or expected return $\mu_t$) | Conditional variance / volatility ($\sigma_t^2$ or $\sigma_t$) |
| **Core Inputs** | Past values (AR), differencing (I), past forecast errors (MA) | Past squared forecast errors ($\varepsilon_{t-1}^2$) and past conditional variance ($\sigma_{t-1}^2$) |
| **Empirical Signal Exploited** | Autocorrelation in raw series / returns | Positive autocorrelation in squared or absolute returns (volatility clustering) |
| **Directional Information** | Predicts sign and expected magnitude of next move | Magnitude only (risk-sizing tool, **not** a buy/sell directional signal) |
| **Typical Financial Role** | Mean forecasting, macro/deposit trend forecasting | Risk limits, VaR/prediction intervals, margining, volatility targeting, option pricing |

## Fitting, Interpreting, and Navigating Pitfalls in GARCH

Bridging GARCH theory to messy real-world financial data follows a disciplined three-step practical workflow:

1. **Step 1 — Prepare Returns, Not Raw Prices:** Always compute daily (or target-frequency) log returns from raw price levels before fitting GARCH. Returns are much closer to mean-stationary than raw prices, satisfying the underlying assumptions required by GARCH mathematics.
2. **Step 2 — Specify and Estimate the Model:** Start with $\text{GARCH}(1, 1)$, which is remarkably effective across most financial return series. Choose an innovation distribution—comparing Gaussian (`normal`) against heavy-tailed (`Student-t`) via AIC—and estimate $(\omega, \alpha, \beta, \nu)$ via **Maximum Likelihood Estimation (MLE)** using standard statistical software (such as Python's `arch` library).
3. **Step 3 — Interpret Outputs Correctly:** The model outputs a conditional variance $\hat{\sigma}_t^2$ or conditional standard deviation $\hat{\sigma}_t$ (in the same units as returns). A rising forecast signals increasing expected market turbulence; a falling forecast signals gradual calming. Remember the most common beginner misconception: **GARCH forecasts how big future moves are likely to be, never whether the market will go up or down.**

> [!example] Example: Interpreting a Fitted Student-$t$ $\text{GARCH}(1, 1)$ Model
> Suppose you fit a $\text{GARCH}(1, 1)$ model with Student-$t$ innovations to daily percent log returns of an equity index and obtain MLE parameter estimates $\alpha \approx 0.089$, $\beta \approx 0.872$, and degrees of freedom $\nu \approx 5.17$. Compute the model's volatility persistence and the half-life of a volatility shock, and interpret what these estimates reveal about the market.

**Solution:**
First, we compute total persistence:

$$
\text{Persistence} = \alpha + \beta = 0.089 + 0.872 = 0.961
$$

Because $0.961 < 1$, the conditional variance process is stationary and mean-reverting, though highly persistent. Next, we compute the shock half-life in trading days:

$$
h_{1/2} = \frac{\ln(0.5)}{\ln(0.961)} \approx \frac{-0.6931}{-0.0398} \approx 17.4 \text{ trading days}
$$

Economically, these four numbers tell a clear story:
- **Gradual Decay ($\beta \gg \alpha$):** With $\beta = 0.872$ far exceeding $\alpha = 0.089$, fresh shocks do cause an immediate jump in forecast variance (nearly $9\%$ weight on yesterday's squared surprise), but volatility is overwhelmingly driven by persistence—taking roughly $17.4$ trading days (over three trading weeks) for half of a sudden volatility spike to fade away.
- **Heavy Tails ($\nu \approx 5.17$):** The low degrees-of-freedom estimate confirms substantial excess kurtosis compared to a Gaussian distribution (which corresponds to $\nu \to \infty$), warning that extreme tail shocks remain far more likely than a normal bell curve would imply. $\blacksquare$

> [!warning] Three Practical Pitfalls When Working with GARCH
> 1. **Structural Breaks:** GARCH assumes the underlying volatility-generating dynamics ($\omega, \alpha, \beta$) remain stable over time. A genuine structural regime shift—such as a major regulatory overhaul or a once-in-a-century systemic shock like the COVID-19 market dislocation—can invalidate parameters fitted purely on pre-break data. Selecting appropriate historical horizons and incorporating domain-expert input are critical in production.
> 2. **Sensitivity to Outliers:** Because GARCH squares past forecast errors ($\varepsilon_{t-1}^2$), corrupted price ticks or uncleaned anomalies disproportionately blow up volatility forecasts. Rigorous data-quality hygiene (from Module 5) is non-negotiable.
> 3. **Assuming In-Sample Fit Equals Out-of-Sample Skill:** Just like ARIMA, a GARCH model fitted on historical data must be rigorously validated out-of-sample against realized returns and stress regimes before trusting its risk bands.

## Classical Time Series Models vs. Machine Learning in Finance

A central practical question in modern finance is **when a simple classical statistical model (like ARIMA or GARCH) beats machine learning (such as gradient boosting or deep neural networks), and when ML genuinely adds value**. Neither family is universally superior; the right choice is dictated by data structure, signal-to-noise ratio, governance requirements, and operational capacity.

Empirical financial research underscores this nuance:
- **Univariate Volatility Forecasting (Hansen & Lunde):** In a landmark study comparing $330$ volatility specifications against plain $\text{GARCH}(1, 1)$, it proved extraordinarily difficult for more complex models to consistently outperform simple $\text{GARCH}(1, 1)$ on standard financial return series.
- **Cross-Sectional Asset Pricing (Gu, Kelly, & Xiu):** Conversely, in empirical asset pricing across thousands of stocks using rich panels of predictors and long histories, machine learning models delivered meaningful gains precisely because they captured high-dimensional **nonlinear interactions** that linear classical models could not represent.

| Criterion | Classical Models (ARIMA, GARCH) Preferred | Machine Learning Models (GBDT, Neural Nets) Preferred |
| :--- | :--- | :--- |
| **Sample Size & History** | Small-to-moderate univariate samples | Large datasets (long history, large cross-section, or high frequency) |
| **Predictor Dimensionality** | Univariate or very few predictors | Many predictors (dozens to hundreds of features) |
| **Functional Form** | Weak signal-to-noise ratio; approximately linear or structured variance dynamics | Genuine nonlinear effects and complex feature interactions |
| **Data Frequency** | Low-to-moderate frequency (daily, monthly, quarterly) | High-frequency environments (e.g., intraday/HFT order books) or rich multi-feature panels |
| **Forecast Horizon & Risk Governance** | Short horizons; high **explainability** required by risk committees and regulators | Teams can afford rigorous regularization, hyperparameter tuning, and continuous monitoring |

### Production Governance: Replacing a Classical Model with ML

Suppose a gradient-boosting model beats your production ARIMA or GARCH baseline by a small margin on validation data, yet is harder to explain and requires heavier operational monitoring. In an investment bank or asset manager, moving a model from inception to production typically takes months to multiple quarters and involves close collaboration with line-of-business subject matter experts (SMEs). Before replacing a trusted classical baseline, a disciplined quant checks six criteria:
1. **Explainability:** Can you clearly explain the model's key drivers to a risk committee or regulator?
2. **Significance of Performance Gain:** Is the margin statistically and economically large enough to justify added complexity?
3. **Stability Across Regimes and Horizons:** Does the improvement hold consistently across multiple time periods, horizons, and market samples, or only on one favorable window?
4. **Data Leakage Audit:** Has every feature and split been verified to be strictly causal and walk-forward?
5. **Business Impact:** Does the forecast improvement translate into materially better trading P&L or risk control after costs?
6. **Operational Cost and Maintainability:** Can the team sustain ongoing regularization, retraining, drift monitoring, and model-risk maintenance?

> [!example] Example: Selecting Classical vs. ML Across Four Financial Use Cases
> For each of the following four real-world financial forecasting scenarios, determine whether a **classical time series model** or a **machine learning model** is the more appropriate primary choice and justify your reasoning:
> 1. Forecasting next month's Nifty 50 equity index volatility for a risk limit using $5$ years of daily returns.
> 2. Predicting next month's returns for $3{,}000$ listed stocks using $100+$ company characteristics measured over $20$ years.
> 3. Forecasting tomorrow's volatility for a highly liquid stock (such as SBI) from $10$ years of $5$-minute intraday price data.
> 4. Forecasting a small bank's quarterly deposit growth from $15$ years of quarterly data.

**Solution:**
1. **Next-month Nifty 50 volatility ($5$ years of daily returns) $\to$ Classical ($\text{GARCH}$):** This is a univariate volatility problem with moderate sample size ($\approx 1{,}250$ daily observations) destined for a formal risk limit where explainability to risk governance is paramount. Plain $\text{GARCH}$ is well-suited and notoriously hard to beat here.
2. **Next-month returns across $3{,}000$ stocks ($100+$ characteristics, $20$ years) $\to$ Machine Learning:** This is a massive, high-dimensional cross-sectional panel ($3{,}000$ equities $\times$ $240$ months $\times$ $100+$ features) characterized by rich nonlinear interactions among firm fundamentals and market signals—exactly the setting where ML models (e.g., boosted trees or neural nets) add substantial value over classical linear models.
3. **Tomorrow's volatility for a liquid stock ($10$ years of $5$-minute data) $\to$ Classical Volatility Framework ($\text{GARCH}$ / high-frequency volatility model):** Even with rich intraday history, the core target is univariate conditional volatility of a single liquid asset where volatility clustering dominates; GARCH-family volatility models remain the primary workhorse (while ML would only be layered on if numerous auxiliary microstructure predictors and nonlinearities justify the extra monitoring overhead).
4. **Small bank's quarterly deposit growth ($15$ years of quarterly data) $\to$ Classical (ARIMA / seasonal classical model):** Fifteen years of quarterly data yield only $60$ observations—far too small a sample for complex machine learning models, which would severely overfit. A parsimonious classical time series model is both statistically safer and fully interpretable. $\blacksquare$

> [!summary] Section 9.2 Summary
> - Financial returns exhibit **volatility clustering** (strong autocorrelation in $r_t^2$ despite weak autocorrelation in $r_t$) and **fat tails** (excess kurtosis, better modelled via Student-$t$ shocks than Gaussian shocks).
> - $\text{GARCH}(1, 1)$ models conditional variance via $\sigma_t^2 = \omega + \alpha \varepsilon_{t-1}^2 + \beta \sigma_{t-1}^2$, where $\alpha$ captures shock sensitivity, $\beta$ captures persistence ($\beta \gg \alpha$ in equities), $\alpha + \beta < 1$ ensures stationarity, and $h_{1/2} = \ln(0.5)/\ln(\alpha+\beta)$ measures shock decay.
> - Paired together, **ARIMA–GARCH** forecasts both expected return and time-varying uncertainty; GARCH is a risk-sizing tool, not a directional buy/sell signal.
> - Classical models excel on small/univariate samples, weak signals, and high-explainability risk settings, whereas ML shines on high-dimensional, high-frequency, nonlinear problems when teams can support tuning and monitoring.

---

# 9.3 Walk-Forward Validation and Forecast-Driven Backtesting

Building an ARIMA or GARCH model is only half the work. The harder—and far more important—question in financial data science is: **how do you honestly know whether a time series forecast is actually any good?** In Modules 6 through 8, we evaluated credit and fraud classifiers using random train-test splits and shuffled cross-validation. For time series data, that standard workflow breaks down completely.

## Why Random Train-Test Splitting Fails for Time Series

Random train-test splitting relies on the statistical assumption that individual rows of data are independent of one another. Time series data violate this assumption by definition: each day's price, return, and volatility regime are sequentially linked to the observations immediately before and after it.

Suppose you randomly shuffle a year of daily equity data into training and test sets. Your model might easily be trained on data from **March and July**, and then evaluated on held-out observations from **April**. Because July occurs chronologically *after* April, the model has effectively seen the future relative to the test point—learning the macro trend, level, and volatility regime that unfolded across spring and summer before being asked to "predict" April.

> [!warning] Look-Ahead Bias (Temporal Data Leakage)
> Splitting a time series randomly—or engineering features that peek at current or future observations (such as centered rolling windows)—introduces **look-ahead bias**. Information that would not have existed at decision time leaks into training or feature generation, artificially inflating measured accuracy in a way that collapses immediately in live deployment.

Notice how directly this connects to the recurring anti-leakage theme across the entire course:
- **Module 6** warned against resampling (e.g., SMOTE) before the train-test split.
- **Module 7** warned against target and feature leakage in credit scorecards.
- **Module 9** enforces the exact same discipline in temporal form: **rigorously separate what the model could genuinely have known at decision time from what you, the analyst, know today with hindsight.**

## Walk-Forward Validation: Mechanics and Design Trade-Offs

To evaluate a time series model honestly, we must preserve strict chronological order at every single step using **walk-forward validation**.

> [!abstract] Definition: Walk-Forward Validation
> **Walk-forward validation** is a chronological out-of-sample evaluation procedure that mirrors live production:
> 1. Select an initial historical training window $[1, T_0]$ and fit the model using *only* data inside that window.
> 2. Generate forecasts for the immediately following unseen period (e.g., $T_0 + 1$, or a block $[T_0 + 1, T_0 + k]$).
> 3. Advance the window forward by step size $k$, incorporate the newly realized observations into the historical record, re-estimate the model, and forecast the next unseen period.
> 4. Repeat step-by-step across the entire remaining dataset, aggregating forecast errors exclusively over genuinely out-of-sample predictions.

Because every single forecast is produced using strictly past data, walk-forward validation eliminates temporal leakage and answers the only question that matters in production: *how would this model have performed if it had been running live across this historical span?*

> [!example] Example: Five-Year Daily Walk-Forward Validation Setup
> Suppose you hold $5$ years of daily equity price data and want to evaluate a model's one-day-ahead forecasting accuracy honestly. Outline a daily walk-forward validation protocol and explain why its computational cost is justified.

**Solution:**
We initialize training on Year $1$ (days $1$ through $365$) and produce a strictly out-of-sample forecast for **day $366$**. Next, once day $366$'s actual outcome is observed, we roll forward: we retrain the model using days $1$ through $366$ and produce a one-day-ahead forecast for **day $367$**. Continuing one day at a time through the entire remaining four years yields hundreds of individual, leak-free one-day-ahead forecasts. Averaging the forecast error across all these steps gives an honest estimate of live production performance. Although retraining the model hundreds of times is far more computationally expensive than a single random split, the cost prevents deploying a falsely impressive model that would cause real financial losses once exposed to truly unseen future markets. $\blacksquare$

### Choosing Initial Window Size and Re-Estimation Cadence

Implementing walk-forward validation requires two practical design decisions:
1. **Initial Training Window Size:** A larger initial window provides more historical observations for stable parameter estimation, but leaves fewer walk-forward steps available for out-of-sample testing when total history is limited.
2. **Step Size (Refit Frequency):** Moving forward one day at a time produces the most granular evaluation at the highest computational cost, whereas block re-estimation (e.g., refitting parameters every $20$ trading days—roughly monthly—while still updating recursive forecasts daily with newly realized returns) reduces computation dramatically. As a best practice, **match the validation step size to the model's intended live production retraining schedule** so the backtest faithfully replicates real deployment conditions.

## Backtesting Forecast-Driven Financial Decisions

Walk-forward validation tells us whether a forecast is statistically accurate (for instance, achieving lower RMSE or lower variance loss). Yet in finance, **a statistically accurate forecast can still generate poor real-world financial outcomes** if the decision rule built on top of it trades too aggressively, ignores execution frictions, or takes excessive tail risk. That is where **backtesting** extends pure forecast validation.

> [!abstract] Definition: Backtesting
> **Backtesting** extends walk-forward validation by simulating the actual trading, portfolio-allocation, or risk-management decisions driven by out-of-sample forecasts over historical data, and measuring the resulting **realized financial performance and risk exposure**—including realistic execution frictions.

For example, rather than asking solely how accurate tomorrow's GARCH volatility forecast was, a backtest asks: *if we had dynamically scaled our equity fund's position size every day over the past two years using that walk-forward volatility forecast, what would our net portfolio return, realized volatility, maximum drawdown, and transaction-cost drag have been?*

### Risk-Adjusted Backtest Metrics

Evaluating a strategy by raw total return alone is misleading, because high returns achieved through wild leverage and terrifying drawdowns are fundamentally inferior to smooth compounding. Careful backtests therefore report risk-adjusted metrics alongside total return:

1. **Sharpe Ratio ($\text{SR}$):** Measures average excess return generated per unit of total return volatility. For a daily return series $\{r_t^{\text{strat}}\}$ (with excess return over the risk-free rate, or raw return when zero risk-free rate is assumed in short-horizon comparisons), the annualized Sharpe ratio (assuming $252$ trading days per year) is:
   $$
   \text{SR} = \frac{\bar{r}^{\text{strat}}}{\sigma_{r^{\text{strat}}}} \times \sqrt{252}
   $$
   Two strategies with identical cumulative returns can have dramatically different Sharpe ratios if one climbed smoothly while the other endured massive swings.
2. **Statistical Uncertainty of the Sharpe Ratio:** Over short test windows (such as two years), estimated Sharpe ratios are surprisingly noisy. The approximate standard error of an annualized Sharpe ratio estimated over $T_{\text{years}}$ years is:
   $$
   \text{SE}(\widehat{\text{SR}}) \approx \sqrt{\frac{1 + 0.5\,\widehat{\text{SR}}^2}{T_{\text{years}}}}
   $$
   Over $T_{\text{years}} = 2$ years, even a Sharpe ratio of $0.5$ carries a standard error of roughly $\sqrt{1.125 / 2} \approx 0.75$—meaning modest Sharpe differences over short backtests rarely represent statistically conclusive proof of skill!
3. **Maximum Drawdown (MDD):** The largest cumulative peak-to-trough percentage decline experienced by the portfolio during the backtest period. MDD directly captures the worst realized pain an investor or risk committee would have had to endure.
4. **Average Daily Turnover:** The average daily absolute change in position weight, $\frac{1}{T}\sum_t |w_t - w_{t-1}|$, which determines how heavily transaction costs erode gross returns.

## Common Backtesting Pitfalls and Disciplined Skepticism

Even when walk-forward chronology is respected, three pervasive pitfalls quietly sabotage financial backtests:

> [!warning] Three Classic Backtesting Pitfalls
> 1. **Ignoring Transaction Costs:** Assuming frictionless, cost-free trading omits bid-ask spreads, brokerage commissions, and market impact. Strategies that rebalance frequently can look impressively profitable gross of costs yet lose money once realistic per-trade costs (e.g., $10\text{ bps}$ per unit of position change) are deducted.
> 2. **Survivorship Bias:** Testing a strategy only on companies or funds that still exist today—quietly excluding firms that went bankrupt, failed, or were delisted during the historical test period—artificially inflates simulated historical returns.
> 3. **Overfitting to the Backtest Period:** Testing dozens or hundreds of model variants, feature sets, and threshold rules against the *same* historical dataset and selecting whichever performed best almost guarantees fitting historical noise by chance rather than uncovering a durable market mechanism.

### Treating Strong Backtests with Appropriate Caution

Because of these pitfalls—combined with the limited statistical power of short historical samples—a strong backtest result must be treated as **an encouraging, provisional starting signal, never definitive proof of live profitability**. Disciplined practitioners follow three safeguards before committing significant capital:
1. Test candidate strategies across **multiple distinct time periods, volatility regimes, and markets**.
2. Maintain healthy skepticism toward results that appear implausibly smooth or lucrative (often a symptom of hidden leakage or missing costs).
3. Run the live pipeline in a closely monitored **paper-trading** or small-scale **limited pilot phase** to confirm that realized fills, latency, costs, and forecast behavior match the simulation before scaling up.

> [!summary] Section 9.3 Summary
> - **Random train-test splitting fails** for time series because temporal dependence causes future observations to leak into training (**look-ahead bias**).
> - **Walk-forward validation** preserves strict chronology—training only on past data, forecasting unseen future periods, and rolling forward at a cadence matching live production.
> - **Backtesting** simulates actual forecast-driven trading or risk decisions and evaluates **risk-adjusted outcomes** (Sharpe ratio with standard error, maximum drawdown, turnover) net of realistic **transaction costs**.
> - Avoiding **missing transaction costs**, **survivorship bias**, and **backtest overfitting**—and validating via out-of-regime tests and paper trading—is essential before deploying real capital.

---

# 9.4 Experiential Learning: Forecasting an Index — Returns, Volatility, and Interval Honesty

The Week 9 Experiential Learning Lab (`Week9_ELC_Starter.ipynb`) brings every concept from Sections 9.1–9.3 together in a realistic market-risk case study. You step into the role of a **market-risk quant at Meridian Asset Management**, which manages an equity index fund.

## Lab Scenario, Data Schema, and Operational Constraints

The Chief Risk Officer (CRO) asks you for two deliverables:
1. A daily benchmark index forecast—both an expected return and, above all, a **daily return range** she can quote as *"we are 95% sure tomorrow's move will fall between $X$ and $Y$."*
2. An honest assessment of whether scaling the fund's exposure dynamically using forecast volatility (**volatility targeting**) would have improved performance, accounting for realistic trading costs and statistical uncertainty.

The CRO is rightly skeptical: *"Every model looks great on the data it was built on."* Your mandate is to enforce strict walk-forward hygiene, test whether nominal $95\%$ intervals remain honest across both calm and turbulent stress regimes, detect a structural break purely from data, compare classical GARCH against machine learning (including two deliberate leakage demonstrations), and deliver plain-language executive guidance.

### Dataset Schema and Constraints

The dataset (`index_prices.csv`) contains $1{,}500$ daily closing levels (nearly six trading years) of a synthetic equity index engineered specifically for the course to exhibit trend, fat tails, volatility clustering, a small predictable return component, and an embedded market stress event. *(Because the data are synthetic, empirical conclusions serve pedagogical analysis and do not transfer to any real market.)*

| Parameter / Resource | Specification in Lab |
| :--- | :--- |
| **Input File & Fields** | `index_prices.csv`: `date` (parsed as DatetimeIndex), `close` (daily index closing level; $1{,}500$ rows) |
| **Return Definition** | Daily percent log returns: $r_t = 100 \times \ln(\text{close}_t / \text{close}_{t-1})$, dropping the initial `NaN` |
| **Chronological Split** | **Training:** returns up to `2024-11-01` (`START = len(train)`); **Test:** strictly all dates after `2024-11-01` |
| **Forecast Horizon & Cadence** | $1$ trading day ahead; models re-estimated every $20$ trading days (`refit_every=20`) unless testing alternative cadences |
| **Volatility Targeting Rules** | Target daily volatility $= 0.8\%$; leverage cap $= 2.0\times$; transaction cost $= 10\text{ bps}$ ($0.10\%$) per unit of position weight change |
| **Core Evaluation Metrics** | **RMSE** and directional hit rate (mean); **QLIKE** (variance, lower is better) and **empirical coverage** (intervals); **Sharpe ratio** (with SE), **max drawdown**, and **turnover** (backtest) |
| **Software Stack** | Python 3.10+, `pandas`, `numpy`, `scipy`, `statsmodels`, `arch`, `scikit-learn`, `matplotlib` |

## Provided Walk-Forward Infrastructure and Evaluation Functions

To keep the focus on modelling judgment rather than boilerplate mechanics, the starter notebook provides four reusable helper functions. Understanding their exact internal logic is essential because each encodes a strict anti-leakage or statistical guarantee:

1. **`walk_forward_arima(ret, start, order=(1, 0, 0), refit_every=20)`:**
   Iterates over the test set in chronological blocks $[b_0, b_1)$ of length `refit_every`. For each block, it fits `ARIMA(ret.iloc[:b0].values, order=order, trend="c")` strictly on returns *prior* to $b_0$. It then calls `fit.append(ret.iloc[b0:b1].values, refit=False)` and extracts one-step-ahead predictions via `get_prediction(start=b0, end=b1 - 1, dynamic=False).predicted_mean`. Within each block, parameters remain frozen at their pre-block estimates while each day's forecast conditions only on returns realized up to the previous day—guaranteeing zero future leakage.
2. **`walk_forward_garch(ret, start, refit_every=20, dist="t")`:**
   For each block $[b_0, b_1)$, constructs `arch_model(ret.iloc[:b1], mean="Constant", vol="GARCH", p=1, q=1, dist=dist)` and fits parameters strictly up to $b_0$ via `model.fit(last_obs=b0, disp="off")`. It then computes out-of-sample recursive conditional volatility across $[b_0, b_1)$ using `model.fix(fit.params).conditional_volatility[b0:b1]` and records the block's fitted Student-$t$ degrees of freedom $\nu$ (`fit.params.get("nu", np.nan)`).
3. **`z_standardized_t(level, nu)`:**
   Returns the exact two-sided quantile multiplier for a prediction interval of nominal confidence `level` (e.g., $0.95$) when innovations follow `arch`'s **unit-variance standardized Student-$t$ distribution** with $\nu > 2$ degrees of freedom:
   $$
   z_{\text{level}, \nu} = t^{-1}\!\left(0.5 + \frac{\text{level}}{2};\, \nu\right) \sqrt{\frac{\nu - 2}{\nu}}
   $$
   Why the scaling factor $\sqrt{(\nu - 2)/\nu}$? A raw Student-$t$ random variable with $\nu$ degrees of freedom has variance $\frac{\nu}{\nu - 2} > 1$. Because GARCH already scales shocks by conditional standard deviation $\hat{\sigma}_t$, the standardized shock $z_t$ must have unit variance, requiring division by $\sqrt{\nu/(\nu - 2)}$—equivalently, multiplication by $\sqrt{(\nu - 2)/\nu}$.
4. **`qlike(var_forecast, realised_return)`:**
   Computes the average **Quasi-Likelihood (QLIKE)** loss for conditional variance forecasts $v_t = \hat{\sigma}_t^2$ evaluated against realized squared returns $y_t^2$:
   $$
   \text{QLIKE} = \frac{1}{N}\sum_{t=1}^{N}\left(\ln v_t + \frac{y_t^2}{v_t}\right)
   $$
   Lower QLIKE is better. Notice the asymmetric structure of the ratio $y_t^2 / v_t$: if a model severely **under-forecasts** variance during a crisis ($v_t \ll y_t^2$), the term $y_t^2 / v_t$ explodes, punishing under-estimation of risk much more heavily than mild over-estimation—making QLIKE ideal for risk management.

## End-to-End 9-Step Analytical Workflow

The lab unfolds across nine structured investigation steps (plus a reflection), systematically building from raw diagnostics to an executive CRO brief.

### Step 1 — Load the Series and Diagnose Its Structure

We load `index_prices.csv`, compute daily percent log returns $r_t = 100 \times \ln(\text{close}_t / \text{close}_{t-1})$, and split chronologically at `2024-11-01` into `train` and `test` (`START = len(train)`). We then run three foundational diagnostics on the training data:
- **Stationarity (ADF Test):** Run `adfuller` on log prices and on training returns. *Checkpoint:* the ADF $p$-value for log prices (first $1{,}000$ prices) is approximately $0.169$ (failing to reject a unit root $\implies$ non-stationary), while the ADF $p$-value for training returns is approximately $0$ (rejecting a unit root $\implies$ stationary).
- **Tail Thickness & Clustering:** Compute excess kurtosis via `scipy.stats.kurtosis` (*checkpoint:* $\approx 4.56$, strongly fat-tailed relative to the Gaussian benchmark of $0$) and inspect the `acf` of raw returns vs. squared returns (*checkpoint:* lag-1 autocorrelation of squared returns $\approx 0.15$, directly revealing volatility clustering).
- **Visual Check:** Produce a three-panel chart showing the index level, daily percent returns, and a $20$-day rolling volatility series.

*Key takeaway:* Raw index prices are non-stationary while log returns are stationary; high excess kurtosis and positive autocorrelation in squared returns prove that any constant-volatility Gaussian model will be inadequate.

### Step 2 — ARIMA Mean Model vs. Naive Benchmarks

Because log returns are already stationary, modelling them with $\text{ARIMA}(p, 0, q)$ (with `trend="c"`) is equivalent to fitting $\text{ARIMA}(p, 1, q)$ on log prices. On the training returns:
1. Run an AIC grid search over $p, q \in \{0, 1, 2\}$ and select the optimal order `(p, 0, q)`.
2. Diagnose the fitted training residuals with `acorr_ljungbox` at lag $10$ on **both raw residuals** (testing whether linear mean autocorrelation has been removed) and **squared residuals** (testing whether ARCH / volatility clustering effects remain).
3. Generate out-of-sample one-day-ahead mean forecasts via `mu_arima = walk_forward_arima(ret, START, ORDER, refit_every=20)` and benchmark their **RMSE** and **directional hit rate** against two strictly causal naive baselines: the **expanding mean return so far** and a constant **zero** forecast.

*Key takeaway:* Even when ARIMA extracts a modest in-sample signal and leaves white-noise raw residuals, squared residuals remain strongly autocorrelated (failing Ljung-Box), and any out-of-sample mean-prediction edge over naive benchmarks is typically small—underscoring that directional return forecasting is hard and volatility modelling is where the major risk-management value lies.

### Step 3 — Fitting and Interpreting $\text{GARCH}(1, 1)$

On training returns, we fit two competing $\text{GARCH}(1, 1)$ specifications via `arch_model(train, mean="Constant", vol="GARCH", p=1, q=1, dist=...)`: one with `dist="normal"` and one with `dist="t"`. Comparing their AIC confirms that the heavy-tailed Student-$t$ specification fits substantially better because of the excess kurtosis discovered in Step 1.

From the better Student-$t$ model, we extract and report:
- $\alpha \approx 0.089$, $\beta \approx 0.872$, $\nu \approx 5.17$ (*checkpoint*),
- **Persistence:** $\alpha + \beta \approx 0.961$,
- **Shock Half-Life:** $\ln(0.5) / \ln(\alpha + \beta) \approx 17.4$ trading days,
- **Long-Run Daily Volatility:** $\sqrt{\omega / (1 - \alpha - \beta)}$.

### Step 4 — Walk-Forward 95% Prediction Intervals: How Honest Is "95%"?

Using `vol_g, nu_g = walk_forward_garch(ret, START, refit_every=20, dist="t")`, we build two competing $95\%$ prediction intervals centered on the walk-forward ARIMA mean forecast $\hat{\mu}_t$:
- **Constant-Volatility Benchmark:** $\hat{\mu}_t \pm 1.96 \times \hat{\sigma}_{\text{expanding}, t}$, where $\hat{\sigma}_{\text{expanding}, t}$ is the strictly causal expanding standard deviation of all returns observed prior to day $t$.
- **ARIMA–GARCH (Student-$t$):** $\hat{\mu}_t \pm z_{0.95, \nu_t} \times \hat{\sigma}_{\text{GARCH}, t}$, using `z_standardized_t(0.95, nu_g)`.

We write a `coverage(y, lower, upper)` function measuring the fraction of realized test returns falling inside $[\text{lower}_t, \text{upper}_t]$, alongside average interval width and variance **QLIKE** (`qlike(vol**2, y)`). *Checkpoint:* overall empirical coverage of the ARIMA–GARCH $95\%$ intervals is approximately $95.4\%$.

*Key takeaway:* Similar aggregate coverage across the full test set does **not** mean constant volatility and GARCH are equally good! Constant-volatility intervals achieve acceptable *average* coverage by being overly wide (wasting risk capital) during calm stretches and dangerously too narrow during turbulent storms—an error immediately exposed by QLIKE and regime-level evaluation.

### Step 5 — Detecting a Structural Break, Regime Analysis, and Refit Frequency

During the test window, an unusual volatility stress regime occurs. We detect it causally from data alone by finding the first test date on which the **$5$-day rolling standard deviation of returns** exceeds **$1.75\times$ the training standard deviation**. Using this detection date, we partition the test period into four chronological regimes:
1. **Calm (pre-break):** test dates prior to the detection date.
2. **Acute Stress (Days 1–20):** the first $20$ trading days starting from the detection date.
3. **Transition / Elevated Stress (Days 21–60):** days $21$ through $60$ following detection.
4. **Post-Stress (After Day 60):** all remaining test dates.

For each regime, we tabulate coverage, average interval width, and QLIKE for both Constant Volatility and ARIMA–GARCH, and plot the $20$-day rolling coverage of the ARIMA–GARCH intervals. Finally, we test re-estimation frequency by re-running `walk_forward_garch` with `refit_every` $\in \{5, 20, 60\}$ and comparing coverage and QLIKE specifically during the acute first $20$ crisis days.

*Key takeaway:* Even an adaptive GARCH model experiences temporary coverage drops at the exact onset of an abrupt structural break—because $\sigma_t^2$ updates *after* seeing large shocks—but it reacts far faster than an expanding constant-volatility benchmark. Moreover, comparing `refit_every` $= 5, 20, 60$ reveals how much crisis responsiveness comes from GARCH's recursive variance updating ($\alpha \varepsilon_{t-1}^2$) versus frequent re-estimation of $(\omega, \alpha, \beta)$ itself.

### Step 6 — Communicating Forecast Confidence

Translating technical models into executive risk communication involves three concrete outputs:
1. **Fan Chart:** Plot the final $80$ test days with nested $50\%$, $80\%$, and $95\%$ ARIMA–GARCH prediction bands around the expected return, overlaid with actual realized return dots so non-technical stakeholders immediately see how bands breathe wider during turbulence and tighten in calm periods.
2. **Live Next-Day Forecast:** Refit ARIMA and GARCH on the *entire* available return history to forecast the next trading day's expected return, conditional volatility, and $95\%$ return range.
3. **Executive Message to the CRO:** Draft a concise $3$–$4$ sentence note in plain language stating tomorrow's range, explaining what "95%" actually promises (roughly $1$ in $20$ days will fall outside even when markets behave normally, and it does *not* bound the worst-case loss on an outlier day), and explicitly warning that the range can fail temporarily during sudden structural breaks or unprecedented shocks.

### Step 7 — Backtesting a Volatility-Targeted Position with Costs

Next, we simulate a realistic forecast-driven risk-sizing strategy over the test period. On each day $t$, using strictly that day's ex-ante volatility forecast $\hat{\sigma}_t$ (made before day $t$ opens), the fund sets its daily exposure weight to:

$$
w_t = \operatorname{clip}\!\left(\frac{0.8}{\hat{\sigma}_t},\, 0,\, 2.0\right)
$$

where $0.8\%$ is the target daily volatility and $2.0\times$ is the maximum leverage cap. Daily net strategy return (in percent) deducts transaction costs of $10\text{ bps}$ ($0.10\%$) per unit of weight change:

$$
r_t^{\text{strat}} = w_t r_t - |w_t - w_{t-1}| \times 0.10
$$

We compare three strategies—both **gross (zero cost)** and **net (10 bps cost)**:
1. **Buy and Hold:** constant weight $w_t = 1$ (zero ongoing turnover).
2. **GARCH-Targeted:** $w_t$ driven by walk-forward GARCH volatility forecasts.
3. **Constant-Volatility-Targeted:** $w_t$ driven by the expanding historical volatility benchmark.

For each, we report annualized return, annualized volatility, annualized Sharpe ratio ($\frac{\bar{r}}{\sigma}\sqrt{252}$), maximum drawdown, and average daily turnover, and compute the approximate Sharpe ratio standard error $\sqrt{(1 + 0.5\,\widehat{\text{SR}}^2) / T_{\text{years}}}$.

*Key takeaway:* Volatility targeting stabilizes realized risk and typically reduces drawdowns during stress regimes, but frequent weight adjustments incur real turnover costs that narrow gross advantages—and with only $\approx 2$ years of test data containing a single crisis, the Sharpe ratio standard error is large, cautioning against overclaiming statistical superiority.

### Step 8 (Stretch) — Classical GARCH vs. Machine Learning and Two Ways to Leak

This stretch experiment directly tests the classical-versus-ML trade-off from Section 9.2 and demonstrates empirically how subtle leakage destroys evaluation honesty:

1. **Leak-Free Walk-Forward ML Baseline:** Construct strictly causal volatility features using `.shift(1)` prior to `.rolling()`: the lagged absolute returns of the previous $5$ days ($|r_{t-1}|, \dots, |r_{t-5}|$) plus rolling averages of past absolute returns over $5$, $20$, and $60$ days. Train `HistGradientBoostingRegressor(max_depth=3, learning_rate=0.05, max_iter=150)` walk-forward (retrained every $20$ days on past data only) to predict squared returns $r_t^2$, flooring predicted variance at $0.05$ to prevent non-positive or near-zero denominators in QLIKE. Compare its QLIKE against GARCH across regimes.
2. **Leak 1 — Random 5-Fold Cross-Validation:** Score the exact same days using `KFold(5, shuffle=True)`, allowing trees trained on days chronologically *after* a test day to predict that test day's volatility.
3. **Leak 2 — Centered Rolling Feature:** Replace the causal $5$-day rolling feature with `rolling(5, center=True)`, silently peeking at the current day's return and the next two future days' returns.

*Key takeaway:* On a clean walk-forward basis, parsimonious classical GARCH is highly competitive with—and often beats—gradient boosting on univariate volatility, especially during unfamiliar crisis regimes where tree ensembles struggle to extrapolate beyond historical training maxima. Both Leak 1 and Leak 2 dramatically and artificially flatter ML's QLIKE score, illustrating why inspecting feature alignment (`.shift(1)` vs. `center=True`), verifying strict chronological splits, and distrusting sudden implausible drops in out-of-sample loss are essential audit habits.

### Step 9 — Executive Recommendation and Critical Reflection

The lab culminates in a $150$–$250$ word memo to the CRO synthesizing all five pillars without technical jargon:
1. How little predictive skill the daily return mean forecast possesses relative to naive benchmarks.
2. How reliable the $95\%$ volatility ranges are overall versus during acute market stress.
3. What the data-driven structural-break analysis revealed about regime shifts and lag in adaptation.
4. What the two-year volatility-targeting backtest actually demonstrates net of costs—and what it *cannot* prove given Sharpe ratio estimation uncertainty.
5. At least two honest limitations (e.g., short sample containing only one crisis, reliance on historical dynamics breaking under unprecedented shocks, or synthetic/single-index scope).

Finally, two reflection questions prompt critical self-audit: identifying the hardest modelling decision and the evidence that settled it, and specifying what additional real-world checks (multi-regime testing, real execution slippage, stress scenarios, governance sign-off) are mandatory before using forecast ranges to enforce live risk limits.

> [!summary] Section 9.4 Summary
> - The Meridian Asset Management lab operationalizes the entire Week 9 toolkit on $1{,}500$ daily index observations under strict walk-forward rules (`2024-11-01` split, $20$-day block refitting).
> - Standardized Student-$t$ $\text{GARCH}(1, 1)$ outperforms constant volatility and Gaussian GARCH on QLIKE and regime-level interval honesty, even when aggregate coverage looks deceptively similar.
> - Volatility targeting must be judged net of realistic turnover costs ($10\text{ bps}$) and alongside Sharpe ratio estimation uncertainty over limited test histories.
> - Comparing leak-free walk-forward gradient boosting against random K-fold CV and centered rolling windows concretely demonstrates both the enduring strength of classical GARCH and how easily temporal leakage corrupts ML evaluations.

---

# Skeleton Index

## 9.1 Time Series Foundations, Stationarity, and ARIMA Forecasting

### Time Series Components and Market Dynamics
- Define the three conceptual components of a time series and give a financial example of each.
- Explain how equity prices move in terms of supply, demand, order-book flow, liquidity, news/sentiment, and human emotion.
- Contrast the return structure of guaranteed fixed-income/endowment products with equity market investments.

### Stationarity and Why Raw Financial Prices Resist Forecasting
- State the three formal statistical conditions required for a time series to be stationary.
- Explain why classical forecasting models require stationarity and what goes wrong when applying them to a trending non-stationary price series.
- Identify the two primary reasons why raw financial price levels are typically non-stationary.

### Achieving Stationarity: Differencing, Returns, and Unit-Root Testing
- Define first-order and second-order differencing and explain how differencing transforms the modelling objective.
- **Worked Example (Differencing a Five-Day Stock Price Series):** A stock trades at closing prices of $100, 102, 105, 103,$ and $106\text{ INR}$ over five consecutive trading days. Apply first-order differencing to this series and explain how the transformation alters its statistical behavior.
- Define simple percentage returns and log returns, and derive the key mathematical property that makes log returns the standard choice in financial time series analysis.
- Contrast the Augmented Dickey-Fuller (ADF) test and the KPSS test for formally evaluating stationarity.

### Building an $\text{ARIMA}(p, d, q)$ Forecast
- Define the AutoRegressive (AR), Integrated (I), and Moving Average (MA) components of $\text{ARIMA}(p, d, q)$ and write the general model equation.
- Distinguish carefully between what the AR component models and what the MA component models.
- Explain how an ARIMA model on stationary log returns relates to an ARIMA model on log prices.
- Outline the practical workflow for selecting $(p, d, q)$ using stationarity tests, ACF/PACF plots, AIC, and Ljung-Box diagnostics on both raw and squared residuals.
- **Worked Example (Specifying and Validating an $\text{ARIMA}(1, 1, 1)$ Setup):** Suppose you are modelling a stock's daily price series. First-order differencing removes the drift, and the ADF test confirms stationarity. Autocorrelation plots show meaningful correlation with both the series' value from one day prior and its forecast error from one day prior. Specify an appropriate starting ARIMA model and describe the diagnostic workflow to finalize the specification.
- Explain what key empirical property of financial markets ARIMA fails to capture on its own.

## 9.2 Volatility Clustering and GARCH Modelling

### Empirical Regularities: Volatility Clustering and Fat Tails
- Define volatility clustering and describe how to detect it visually and statistically in a return series.
- Contrast the predictability of raw financial returns with the predictability of financial volatility.
- Explain why volatility clustering matters directly for risk sizing, margin setting, and derivatives pricing, and analyze the failure mode of constant-volatility models during market stress.
- Define fat tails (excess kurtosis) and explain how practitioners modify GARCH distributional assumptions to account for extreme market moves.

### The $\text{GARCH}(1, 1)$ Architecture and Parameter Interpretation
- Expand the acronym GARCH and write the formal conditional variance equation for $\text{GARCH}(1, 1)$, including its parameter constraints and stationarity condition.
- Explain the economic meaning of the parameters $\alpha$ and $\beta$, and compare their typical relative magnitudes in equity markets.
- Derive or state the formulas for total persistence, volatility shock half-life, and long-run unconditional daily volatility in a $\text{GARCH}(1, 1)$ model.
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
- List the governance and technical checks required before replacing a classical ARIMA/GARCH model in production with a machine learning model that shows a small validation margin.
- **Worked Example (Selecting Classical vs. ML Across Four Financial Use Cases):** Determine whether a classical time series model or a machine learning model is the more appropriate primary choice, and justify your reasoning, for each case:
  1. Forecasting next month's Nifty 50 equity index volatility for a risk limit using $5$ years of daily returns.
  2. Predicting next month's returns for $3{,}000$ listed stocks using $100+$ company characteristics measured over $20$ years.
  3. Forecasting tomorrow's volatility for a highly liquid stock (such as SBI) from $10$ years of $5$-minute intraday price data.
  4. Forecasting a small bank's quarterly deposit growth from $15$ years of quarterly data.

## 9.3 Walk-Forward Validation and Forecast-Driven Backtesting

### Why Random Train-Test Splitting Fails for Time Series
- Explain why the independence assumption of random train-test splitting fails on time series data.
- Define look-ahead bias (temporal data leakage) and trace how a random split across months of a year creates it.
- Connect Module 9's temporal anti-leakage discipline to the leakage warnings from Modules 6 and 7.

### Walk-Forward Validation: Mechanics and Design Trade-Offs
- Describe the step-by-step mechanics of walk-forward validation and explain why it mirrors live production.
- **Worked Example (Five-Year Daily Walk-Forward Validation Setup):** Suppose you hold $5$ years of daily equity price data and want to evaluate a model's one-day-ahead forecasting accuracy honestly. Outline a daily walk-forward validation protocol and explain why its computational cost is justified.
- Analyze the trade-offs involved in choosing the initial training window size and the walk-forward step size (retraining cadence).

### Backtesting Forecast-Driven Financial Decisions
- Explain what backtesting adds on top of pure walk-forward forecast validation.
- Define the Sharpe ratio (including its daily-to-annualized form), its approximate standard error as a function of sample duration, maximum drawdown, and average daily turnover.
- Explain why evaluating strategies solely by total cumulative return is insufficient.

### Common Backtesting Pitfalls and Disciplined Skepticism
- Define and analyze the impact of three major backtesting pitfalls: ignoring transaction costs, survivorship bias, and overfitting to the backtest period.
- Explain why a strong backtest result must be treated as provisional and describe the validation safeguards practitioners apply before committing significant real capital.

## 9.4 Experiential Learning: Forecasting an Index — Returns, Volatility, and Interval Honesty

### Lab Scenario, Data Schema, and Operational Constraints
- Describe the Meridian Asset Management risk-modelling scenario, the schema of `index_prices.csv`, the chronological train-test split, and the operational constraints for volatility targeting and evaluation.

### Provided Walk-Forward Infrastructure and Evaluation Functions
- Explain how `walk_forward_arima` and `walk_forward_garch` prevent future data leakage while using periodic block parameter re-estimation.
- Derive the formula for the two-sided standardized Student-$t$ quantile multiplier (`z_standardized_t`) and explain why the variance-standardization factor is necessary.
- State the formula for QLIKE variance loss and analyze why its mathematical form is especially appropriate for financial risk management.

### End-to-End 9-Step Analytical Workflow
- **Lab Task (Step 1 — Series Structure & Diagnostics):** Load `index_prices.csv`, compute daily percent log returns, split chronologically at `2024-11-01`, and test stationarity (ADF on log prices vs. returns), tail thickness (excess kurtosis), and volatility clustering (ACF of raw vs. squared returns). Determine whether prices and returns are stationary and identify which return properties show constant volatility will be inadequate.
- **Lab Task (Step 2 — ARIMA Mean Model vs. Naive Benchmarks):** On training returns, run an AIC grid search over $\text{ARIMA}(p, 0, q)$ for $p, q \in \{0, 1, 2\}$, choose an order, run Ljung-Box tests (lag $10$) on raw and squared residuals, and compare walk-forward ARIMA forecasts (`refit_every=20`) against expanding-mean and zero benchmarks on RMSE and directional hit rate. Evaluate whether ARIMA provides useful mean-forecasting skill.
- **Lab Task (Step 3 — GARCH(1, 1) Volatility Modelling):** Fit Gaussian and Student-$t$ $\text{GARCH}(1, 1)$ models to training returns, compare AIC, and for the better model report $\alpha$, $\beta$, persistence, shock half-life, and long-run daily volatility. Interpret what these parameters imply about volatility dynamics after a large market move.
- **Lab Task (Step 4 — Walk-Forward 95% Prediction Intervals):** Construct walk-forward $95\%$ intervals around the ARIMA mean forecast using both expanding constant volatility and Student-$t$ GARCH volatility. Compare overall empirical coverage, average interval width, and QLIKE, and evaluate whether similar overall coverage implies equal model quality.
- **Lab Task (Step 5 — Structural Break Detection, Regime Evaluation, and Refit Frequency):** Detect a structural break in the test period using the first date where the $5$-day rolling return standard deviation exceeds $1.75\times$ the training standard deviation. Partition the test period into calm, acute stress (days $1$–$20$), transition (days $21$–$60$), and post-stress regimes; compare coverage, width, and QLIKE across regimes, plot $20$-day rolling coverage, and evaluate how varying `refit_every` $\in \{5, 20, 60\}$ affects performance in the first $20$ crisis days.
- **Lab Task (Step 6 — Communicating Forecast Confidence):** Produce an $80$-day fan chart showing nested $50\%$, $80\%$, and $95\%$ ARIMA–GARCH ranges with realized returns, refit on all data to forecast the next trading day's return, volatility, and $95\%$ range, and draft a $3$–$4$ sentence plain-language message for the CRO stating what "95%" does and does not promise and when it fails.
- **Lab Task (Step 7 — Volatility-Targeted Backtest with Costs):** Backtest daily position weights clipped to $[0, 2]$ targeting $0.8\%$ daily volatility with $10\text{ bps}$ per-unit turnover cost. Compare Buy-and-Hold, GARCH-Targeted, and Constant-Volatility-Targeted strategies with and without costs across annualized return, annualized volatility, Sharpe ratio, maximum drawdown, and average daily turnover, and evaluate statistical confidence using the Sharpe ratio standard error.
- **Lab Task (Step 8 Stretch — Classical GARCH vs. ML & Leakage Audit):** Build strictly causal lagged and rolling absolute-return features to train walk-forward `HistGradientBoostingRegressor` predicting squared returns (floored at $0.05$) and compare regime-level QLIKE against GARCH. Then inject Leak 1 (random $5$-fold CV with shuffling) and Leak 2 (centered $5$-day rolling window), quantify how much each leak flatters ML performance, and explain how to detect such leaks in practice.
- **Lab Task (Step 9 — Executive Recommendation & Reflection):** Write a $150$–$250$ word jargon-free recommendation to the CRO synthesizing mean skill, overall vs. stress interval reliability, structural-break findings, backtest evidence and statistical limits, and at least two honest limitations; then specify the pre-deployment checks required before setting live risk limits.
