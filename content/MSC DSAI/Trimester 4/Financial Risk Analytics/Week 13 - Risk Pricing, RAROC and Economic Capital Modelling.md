# 13.1 Risk Pricing and RAROC

Across the preceding weeks, we built a complete toolkit for understanding how a bank originates loans, quantifies credit risk via $PD$, $EAD$, and $LGD$, scores retail and corporate borrowers, transfers risk through securitisation, and models portfolio losses via Credit VaR, CreditMetrics, and CreditRisk+. Once a bank has onboarded all of these exposures onto its balance sheet, however, a far more fundamental executive question arises: *is the bank actually staying profitable while taking these risks, and which business lines genuinely create value rather than merely inflating volume?*

Answering that question requires shifting our perspective from raw accounting margins to **Risk-Adjusted Performance Measurement (RAPM)**, anchored by **Risk-Adjusted Return on Capital (RAROC)**, **risk-based loan pricing**, and **economic capital**. Together, these tools translate the abstract language of tail loss distributions into daily lending prices, business-unit accountability, and long-term capital allocation.

## Concept of Risk-Adjusted Performance

### Why Raw Profit Is Not Enough

Suppose you are reviewing year-end results for two divisions of a bank. Retail lending posts $\$10\text{ million}$ in net annual profit, while corporate banking posts $\$8\text{ million}$. Looking strictly at the income statement, retail lending looks like the clear winner. Yet a traditional accounting profit figure hides a critical balance-sheet reality: *how much risk capital did each unit have to tie up in order to generate those dollars?*

If retail lending consumed four times as much risk capital as corporate banking to hit its target, rewarding raw profit alone creates a perverse incentive. Managers quickly learn that they can scale absolute dollar earnings—and their year-end bonuses—simply by loading the balance sheet with massive capital allocations and excessive risk exposure. Raw profit masks **capital intensity** and obscures the underlying solvency threat to the institution.

To fix this distortion, financial institutions adopt **Risk-Adjusted Performance Measurement (RAPM)**.

> [!abstract] Definition: Risk-Adjusted Performance Measurement (RAPM)
> Risk-adjusted performance measurement (RAPM) evaluates the profitability of a business unit or transaction by comparing the return it earns against the capital it employs, explicitly adjusting for the risk taken. The most widely used RAPM metric is **Risk-Adjusted Return on Capital (RAROC)**, which divides expected net profit by allocated economic capital.

### Economic Capital as the Internal Currency for Risk-Taking

Before we write down the RAROC ratio, we need to understand what sits in its denominator. Rather than measuring a unit's return against book equity, total revenue, or loan book face value, modern banks measure profitability relative to **economic capital** (also called risk capital).

Unlike accounting equity or statutory Basel minimums, economic capital is an institution's own internal statistical estimate of the capital buffer required to absorb **unexpected losses** over a one-year horizon at a high confidence level (for example, $99.9\%$ or $99.97\%$). Think of economic capital as the **internal currency for risk-taking** inside a bank: a business unit is allowed to originate risky loans or trade volatile derivatives only when it has been allocated the matching amount of economic capital to back that exposure.

### The RAROC Formula and the RORAC Nuance

With both expected earnings and the internal risk buffer in hand, we can define the standard RAROC ratio.

> [!abstract] Definition: Risk-Adjusted Return on Capital (RAROC)
> $$
> \text{RAROC} = \frac{\text{Revenues} - \text{Costs} - \text{Expected Losses}}{\text{Economic Capital}}
> $$
> where:
> - **Revenues $-$ Costs $-$ Expected Losses** is the expected net profit of the business unit or loan after deducting operating/administrative expenses and average anticipated credit or operational losses (calculated on either a pre-tax or post-tax basis, applied consistently across units).
> - **Economic Capital** is the internal risk capital allocated to absorb unexpected tail losses beyond the expected loss.

Let us unpack what this ratio actually tells us. Deducting expected losses in the numerator ensures that predictable, routine defaults are treated as a normal cost of doing business before we evaluate how much net return remains to compensate shareholders. Dividing that net expected profit by economic capital converts raw dollar margins into a clean, standardized percentage return per dollar of risk capital consumed. A unit earning a $20\%$ RAROC generates $\$0.20$ of expected net profit for every $\$1.00$ of risk capital reserved, enabling an apples-to-apples comparison across wildly different operations—from a volatile credit trading desk to a prime retail mortgage book.

> [!note] Terminology Subtlety: RAROC vs. RORAC
> Look closely at where the risk adjustment happens in the formula above. The numerator is simply expected profit, while the *denominator*—economic capital—carries the risk adjustment. Strictly speaking, dividing an unadjusted expected return by risk-adjusted capital is more accurately described as **RORAC (Return on Risk-Adjusted Capital)**. A literal, theoretical RAROC would instead adjust the numerator (the return itself) for risk. In practice, however, market convention universally uses the name **RAROC** for this ratio regardless of which side carries the risk adjustment.

Let us see how dramatically RAROC can flip a management decision compared to raw accounting profit.

> [!example] Example: Why Raw Profit Comparisons Mislead
> Business Unit A earns $\$10\text{ million}$ in annual net profit while consuming $\$200\text{ million}$ of standalone economic capital. Business Unit B earns $\$8\text{ million}$ in annual net profit while consuming only $\$50\text{ million}$ of standalone economic capital. Suppose the bank's institutional hurdle rate (minimum required return on capital) is $10\%$. Evaluate both units on raw profit versus RAROC and determine which unit deserves expansion capital.

**Solution:**
Evaluating on raw profit alone makes Unit A look stronger, since $\$10\text{ million}$ exceeds Unit B's $\$8\text{ million}$. However, once we normalize each unit's profit by the risk capital it consumes, the picture reverses completely:

$$
\begin{aligned}
\text{RAROC}_A &= \frac{\$10\text{ million}}{\$200\text{ million}} = 5\% \\
\text{RAROC}_B &= \frac{\$8\text{ million}}{\$50\text{ million}} = 16\%
\end{aligned}
$$

For every dollar of risk capital set aside, Unit A earns just $\$0.05$, whereas Unit B earns $\$0.16$—more than three times the risk-adjusted return of Unit A despite lower absolute profit. Comparing against the $10\%$ hurdle rate, Unit B comfortably creates shareholder value ($16\% > 10\%$) and merits expansion capital, while Unit A falls well short ($5\% < 10\%$) and requires repricing or restructuring. $\blacksquare$

### Ex-Ante vs. Ex-Post RAROC and Strategic Governance

In real-world banking governance, RAROC is deployed in two distinct operational timeframes, and confusing the two can lead to costly mistakes.

1. **Ex-Ante RAROC (Forward-Looking):** Calculated *before* the start of the year (or prior to approving a transaction) using forecasted revenues, costs, expected losses, and allocated economic capital. Management uses ex-ante RAROC to price loans, allocate future capital budgets, and decide which business units should be expanded or contracted.
2. **Ex-Post RAROC (Backward-Looking):** Calculated *after* year-end using the actual historical profit realized during the period. Management uses ex-post RAROC to evaluate actual delivered performance and to determine executive bonus pools.

Tracking both measures over time creates a powerful diagnostic feedback loop: a wide gap between ex-ante forecasts and ex-post outcomes prompts risk managers to investigate whether the divergence reflects poor operational execution, an unusual realized loss shock, or a flawed internal risk model.

> [!warning] Pitfall: Making Kneejerk Strategic Decisions on Single-Year Ex-Post RAROC
> It is tempting to slash capital for a division immediately after a weak ex-post year—for instance, if a mortgage unit's ex-post RAROC drops from $15\%$ to $5\%$ because of an unprecedented temporary interest-rate spike, a one-off regional credit loss, or an isolated operational loss. Cutting capital based on a single anomalous year destroys long-term franchise value. Key strategic decisions to grow, shrink, or exit a business line must rest on **multi-year trend lines and normalized expected long-term (ex-ante) RAROC**, not one-time realizations.

When applied with discipline, RAROC acts as a quantitative gatekeeper for long-term value creation: units whose sustained multi-year RAROC consistently exceeds the institutional hurdle rate earn capital expansion, whereas units suffering from *structural* underperformance below the hurdle rate face repricing, restructuring, or exit.

## RAROC Calculation and Interpretation

### Engineering the Numerator, Denominator, and Capital Credit

Even when two divisions have identical percentage profit margins on identical loan portfolios, their true capital efficiency can differ sharply. Consider two commercial lending divisions, each managing a $\$100\text{ million}$ portfolio and earning a $15\%$ profit margin ($\$15\text{ million}$). If Unit A lends into high-volatility commercial real estate requiring $\$40\text{ million}$ of economic capital, its RAROC is $\$15\text{M} / \$40\text{M} = 37.5\%$. If Unit B operates in prime equipment leasing requiring only $\$20\text{ million}$ of economic capital, its RAROC is $\$15\text{M} / \$20\text{M} = 75\%$—twice as capital-efficient despite identical accounting margins.

To construct the full RAROC calculation systematically for a lending portfolio, we engineer each component step by step:

1. **Spread (Net Interest Revenue):** The interest rate charged to the borrower minus the bank's cost of funds.
2. **Expected Contribution:** $\text{Spread} - \text{Expected Loss}$, where expected loss ($EL$) represents average annual credit defaults predicted from historical experience.
3. **Expected Profit (Numerator):** $\text{Expected Contribution} - \text{Operating / Administrative Costs}$.
4. **Economic Capital (Denominator):** The difference between the one-year Value at Risk at the bank's chosen confidence level $\alpha$ and the expected loss:
   $$
   \text{Economic Capital} = \text{VaR}_\alpha - \text{EL}
   $$

Sometimes institutions refine the numerator by adding a **risk-free return on the economic capital itself**. Why? Because allocated economic capital does not sit idle as uninvested cash; it is held in safe, liquid reserves (such as government securities) that earn a baseline risk-free interest rate $r_f$. Crediting $r_f \times \text{EC}$ to the numerator reflects the full economic benefit of holding that capital buffer:

$$
\text{RAROC}_{\text{adjusted}} = \frac{\text{Expected Profit} + r_f \times \text{Economic Capital}}{\text{Economic Capital}} = \text{RAROC}_{\text{base}} + r_f
$$

Notice that whether a bank calculates the numerator on a **pre-tax** or **post-tax** basis—and whether it includes or excludes the risk-free return on capital—the convention must be applied **consistently across all business units** so that cross-unit rankings remain valid.

Let us walk through two complete worked examples—one for a AA-rated bank and one for a BBB-rated bank—to see how all these pieces fit together.

> [!example] Example: Full RAROC Calculation for a AA-Rated Bank (Hull)
> A AA-rated bank lends into a region where it estimates average annual credit losses of $1\%$ of outstanding loan principal. The one-year $99.97\%$ VaR on this lending is estimated at $5\%$ of outstanding principal. The spread between the interest charged to borrowers and the bank's cost of funds is $2.5\%$, and administrative costs total $0.7\%$ of the amount loaned.
> 1. Calculate the baseline RAROC per $\$100$ loaned (ignoring diversification benefits).
> 2. Recalculate RAROC if the bank credits the numerator with a risk-free return of $2\%$ on the allocated economic capital.

**Solution:**
Let us express every quantity per $\$100$ of loan principal to keep the cash flows concrete.

1. **Baseline RAROC:**
   First, we isolate the unexpected loss buffer—our economic capital—by subtracting expected loss from the $99.97\%$ VaR:
   $$
   \text{Economic Capital} = 5\% - 1\% = 4\% \quad (\text{or } \$4.00 \text{ per } \$100 \text{ loaned})
   $$
   Next, we compute the expected contribution after covering average defaults, and then deduct administrative expenses to find expected profit:
   $$
   \begin{aligned}
   \text{Expected Contribution} &= 2.5\% - 1.0\% = 1.5\% \quad (\$1.50 \text{ per } \$100) \\
   \text{Expected Profit} &= \$1.50 - \$0.70 = \$0.80 \text{ per } \$100
   \end{aligned}
   $$
   Dividing expected profit by economic capital gives the standalone baseline RAROC:
   $$
   \text{RAROC} = \frac{\$0.80}{\$4.00} = 20\%
   $$
   Thus, the lending unit is expected to earn a $20\%$ risk-adjusted return on the capital it consumes (before crediting any portfolio diversification benefit from the wider bank).

2. **RAROC with Risk-Free Return on Economic Capital:**
   At a risk-free rate of $r_f = 2\%$, the $\$4.00$ of allocated economic capital earns $2\% \times \$4.00 = \$0.08$ in baseline interest. Adding this to the numerator gives:
   $$
   \begin{aligned}
   \text{Adjusted Numerator} &= \$0.80 + \$0.08 = \$0.88 \\
   \text{RAROC}_{\text{adjusted}} &= \frac{\$0.88}{\$4.00} = 22\%
   \end{aligned}
   $$
   Notice that adding the risk-free credit lifts RAROC by exactly the risk-free rate ($20\% + 2\% = 22\%$) without changing the underlying risk profile. $\blacksquare$

Now let us compare this against a BBB-rated bank lending into a riskier segment with a higher spread.

> [!example] Example: RAROC Calculation for a BBB-Rated Bank
> A BBB-rated bank lends into a region with average annual expected losses of $1.5\%$ of outstanding loans. Its one-year $99.8\%$ VaR (matching its BBB solvency target) is $6\%$ of outstanding loans. The spread between the cost of funds and the interest charged is $3.0\%$, and administrative costs are $0.5\%$ of the amount loaned.
> 1. Calculate the baseline RAROC per $\$100$ loaned.
> 2. Calculate the adjusted RAROC assuming a risk-free rate of $2.5\%$ earned on economic capital.

**Solution:**
Working per $\$100$ of outstanding principal:

1. **Baseline RAROC:**
   $$
   \begin{aligned}
   \text{Economic Capital} &= 6.0\% - 1.5\% = 4.5\% \quad (\$4.50 \text{ per } \$100) \\
   \text{Expected Contribution} &= 3.0\% - 1.5\% = 1.5\% \quad (\$1.50 \text{ per } \$100) \\
   \text{Expected Profit} &= \$1.50 - \$0.50 = \$1.00 \text{ per } \$100 \\
   \text{RAROC} &= \frac{\$1.00}{\$4.50} \approx 22.2\%
   \end{aligned}
   $$

2. **Adjusted RAROC with $r_f = 2.5\%$:**
   $$
   \begin{aligned}
   \text{Interest on Economic Capital} &= 2.5\% \times \$4.50 = \$0.1125 \\
   \text{Adjusted Numerator} &= \$1.00 + \$0.1125 = \$1.1125 \\
   \text{RAROC}_{\text{adjusted}} &= \frac{\$1.1125}{\$4.50} \approx 24.7\%
   \end{aligned}
   $$

Notice something insightful here: even though this BBB-rated portfolio carries higher expected loss ($1.5\%$ vs. $1.0\%$) and requires more economic capital ($\$4.50$ vs. $\$4.00$) than the AA example, its higher credit spread ($3.0\%$) and slightly lower administrative cost ($0.5\%$) produce a slightly *higher* baseline RAROC ($22.2\%$ vs. $20.0\%$). $\blacksquare$

### Advantages Over Traditional Metrics and Common Misconceptions

Why has RAROC displaced older banking ratios as the gold standard for internal credit performance evaluation? Comparing RAROC against three familiar alternatives makes its edge immediately clear:

| Performance Metric | What It Measures | Key Limitation for Credit Risk | How RAROC Improves on It |
| :--- | :--- | :--- | :--- |
| **Return on Equity (ROE)** | Net income divided by accounting book equity | Relies on book equity rather than risk-based capital; ignores asymmetric tail exposure | Replaces book equity with internal economic capital sized to extreme tail risk |
| **Net Interest Margin (NIM)** | Net interest income divided by earning assets | Ignores both expected credit losses and capital consumption entirely | Deducts expected losses and operating costs, then normalizes by economic capital |
| **Sharpe Ratio** | Excess return divided by return standard deviation | Treats upside volatility and downside volatility symmetrically | Focuses explicitly on asymmetric downside tail loss via Value at Risk ($\text{VaR}_\alpha$) |

> [!warning] Two Common Misconceptions About RAROC
> 1. **"Higher risk automatically lowers RAROC."** Not necessarily. While higher risk expands the economic capital denominator, charging a wider credit spread can more than compensate in the numerator—maintaining or even increasing RAROC (as our BBB vs. AA comparison just illustrated).
> 2. **"Economic capital is the same as regulatory risk-weighted assets (RWA)."** False. Regulatory capital follows rigid statutory formulas mandated by supervisors (such as Basel), whereas economic capital is an internal risk estimate calibrated to the institution's own loss distribution and target confidence level.

## Linking Pricing with Risk and Capital

### The Foundational Rule of Risk-Based Loan Pricing

When a commercial relationship manager tries to win a flagship client by discounting the interest spread on a large loan, the deal can still look tempting on a naive accounting basis. Suppose a loan carries a $2.5\%$ spread above the cost of funds and $0.5\%$ in operating expenses, leaving an apparent $2.0\%$ operating margin. If that loan requires holding $\$5$ of economic capital per $\$100$ lent and carries predictable annual defaults, that apparent $2.0\%$ margin tells us nothing about whether the bank is being paid enough to justify risking its shareholders' capital.

To bridge pricing and capital, risk-based pricing rests on one foundational division of labor:

> [!note] Core Principle of Risk-Based Pricing
> **Expected losses are priced into the spread; unexpected losses are capitalized.**
> Because expected loss is the predictable average cost of defaults over time, borrowers must pay for it directly through the interest spread (which funds loan loss provisions). Economic capital is reserved *exclusively* for unpredictable, catastrophic tail deviations beyond expected loss—which is precisely why economic capital is defined as $\text{VaR}_\alpha - \text{EL}$ rather than full $\text{VaR}_\alpha$.

Tracing the complete loan pricing engine shows how pricing flows directly into RAROC:

$$
\begin{aligned}
\text{Spread} &= \text{Interest Rate Charged} - \text{Cost of Funds} \\
\text{Expected Profit} &= \text{Spread} - \text{Expected Loss} - \text{Administrative Costs} \\
\text{RAROC} &= \frac{\text{Expected Profit}}{\text{Economic Capital}} = \frac{\text{Spread} - \text{EL} - \text{Admin Costs}}{\text{VaR}_\alpha - \text{EL}}
\end{aligned}
$$

To illustrate a healthy pricing decision, suppose a borrower pays $6.5\%$ interest while the bank's cost of funds is $4.0\%$, giving a $2.5\%$ spread. Deducting a $1.0\%$ expected loss leaves $1.5\%$, and deducting $0.4\%$ in administrative costs leaves $1.1\%$ in expected net profit. If the portfolio's one-year $99.97\%$ VaR is $5.0\%$, then economic capital is $5.0\% - 1.0\% = 4.0\%$, yielding:

$$
\text{RAROC} = \frac{1.1\%}{4.0\%} = 27.5\%
$$

Against an institutional hurdle rate of $21\%$, this loan clears the threshold comfortably ($27.5\% > 21\%$) and creates genuine economic value. Conversely, any loan whose RAROC falls below the hurdle rate *destroys* shareholder value even if its accounting profit is positive.

### Testing a Priced Loan Against a Hurdle Rate

What should a bank do when its risk-based pricing engine flags a proposed loan as falling below the hurdle rate? Let us work through the standard decision analysis.

> [!example] Example: Testing a Priced Loan Against a Hurdle Rate
> A bank quotes a rate to a corporate borrower that generates an expected profit of $\$0.95$ per $\$100$ loaned against $\$5.00$ of required economic capital. The bank's hurdle rate for this business line is $21\%$. Evaluate whether the loan is adequately priced and identify the practical management options available to the bank.

**Solution:**
First, we compute the loan's RAROC:

$$
\text{RAROC} = \frac{\text{Expected Profit}}{\text{Economic Capital}} = \frac{\$0.95}{\$5.00} = 19\%
$$

Comparing this against the $21\%$ hurdle rate shows a $2$ percentage-point shortfall ($19\% < 21\%$). As currently structured, the loan does not adequately compensate shareholders for the $\$5.00$ of capital it ties up.

To resolve the shortfall, management has three practical options:
1. **Reprice upward:** Increase the quoted interest spread (or fees) to raise expected profit in the numerator until RAROC clears $21\%$ (which here would require expected profit of at least $0.21 \times \$5.00 = \$1.05$ per $\$100$).
2. **Mitigate risk:** Obtain stronger collateral, guarantees, or tighter covenants to lower LGD and tail exposure, shrinking the economic capital denominator.
3. **Decline or justify strategically:** Reject the origination—or accept the sub-hurdle return *only* if documented strategic factors, such as profitable ancillary cross-sell business from the same client relationship, offset the shortfall at the relationship level. $\blacksquare$

### Why Capital Allocation Directly Affects Pricing and RAROC

So far, we have evaluated loans and units using standalone economic capital. In a multi-division bank, however, the total enterprise economic capital is normally **less than the sum of the standalone economic capitals** of its business units because credit, market, and operational risks across units are not perfectly correlated.

That diversification benefit has to be shared back to the business units. Broadly, a bank can allocate its diversified total capital in two ways:
- **Simple Proportional Allocation:** Assigns each unit a share of the diversified enterprise capital strictly proportional to its standalone economic capital.
- **Incremental (Component) Allocation:** Assigns capital based on each unit's marginal/incremental effect on total enterprise economic capital, crediting units whose risks diversify the rest of the bank.

Let us look at a concrete comparison from Hull to see how sharply the choice of allocation method changes allocated capital—and therefore pricing and RAROC.

> [!example] Example: Comparing Proportional vs. Incremental Capital Allocation (Two Business Units)
> A bank has two business units with standalone economic capitals of $100$ (Unit 1) and $153.7$ (Unit 2). Because their risks are imperfectly correlated, the bank's properly aggregated diversified enterprise economic capital is $203.2$.
> 1. Compute the capital allocated to each unit under simple proportional allocation.
> 2. Contrast these figures with the component (incremental) allocation results of approximately $68.2$ for Unit 1 and $135.3$ for Unit 2, and explain the strategic implication for RAROC and pricing.

**Solution:**
1. **Simple Proportional Allocation:**
   The sum of standalone economic capitals is $100 + 153.7 = 253.7$. Scaling each unit down by the enterprise diversification ratio ($203.2 / 253.7 \approx 80.09\%$):
   $$
   \begin{aligned}
   \text{Allocated EC}_1^{\text{prop}} &= \frac{100}{253.7} \times 203.2 \approx 80.1 \\
   \text{Allocated EC}_2^{\text{prop}} &= \frac{153.7}{253.7} \times 203.2 \approx 123.1
   \end{aligned}
   $$
   Note that $80.1 + 123.1 = 203.2$.

2. **Comparison with Incremental Allocation and Pricing Impact:**
   Under the incremental approach, Unit 1 receives approximately $68.2$ (down by $11.9$ from $80.1$) while Unit 2 receives approximately $135.3$ (up by $12.2$ from $123.1$). The incremental method directly credits Unit 1 for the diversification benefit it brings to the whole bank, while charging Unit 2 more because its risk is more closely aligned with total enterprise risk.

   Because allocated economic capital sits in the **denominator of RAROC**, Unit 1 will report a substantially *higher* RAROC under incremental allocation for the exact same revenues and costs—allowing it to price more competitively and expand in low-correlation markets. Meanwhile, Unit 2 will report a *lower* RAROC and may need to charge wider spreads to clear its hurdle rate. $\blacksquare$

> [!summary] Key Takeaway: One Connected Framework
> Loan pricing, capital allocation, and RAROC measurement are not three isolated exercises—they are interlocking gears of a single framework. Pricing must cover expected losses and deliver sufficient expected profit to earn a satisfactory RAROC on allocated economic capital; that allocated capital, in turn, depends on how a unit's risk interacts with every other unit in the bank.

---

# 13.2 Economic Capital Framework

In Lesson 1, we treated economic capital largely as a given input into the RAROC denominator. Now we open the hood and ask: *how does a bank actually define, model, aggregate, and allocate economic capital across an entire financial institution?*

## Definition and Purpose of Economic Capital

### Economic Capital vs. Regulatory Capital

Imagine a bank extending $\$100\text{ million}$ in commercial loans where historical data predicts an average annual loss of $1\%$ ($\$1\text{ million}$). That predictable decay—**expected loss**—is simply a cost of doing business already priced into loan spreads and covered by provisions. During a severe macroeconomic downturn, however, losses do not stop at $1\%$; they might surge to $5\%$ ($\$5\text{ million}$). Once the $\$1\text{ million}$ expected loss buffer is wiped out, the bank faces a $\$4\text{ million}$ **unexpected loss** shortfall. Because a bank cannot dynamically charge borrowers for once-in-a-century crises without pricing itself out of the market, it must hold a dedicated equity buffer to stay solvent.

Regulators mandate minimum capital buffers through frameworks like Basel to safeguard the broader financial system. Yet regulatory capital relies on standardized, one-size-fits-all formulas that treat disparate banks uniformly—failing to capture a specific institution's unique asset quality, geographic concentration, or strategic risk appetite. Relying solely on regulatory minimums risks mispricing specialized portfolios or holding inadequate reserves against complex tail events. To overcome these limitations, banks build internal **economic capital** frameworks.

> [!abstract] Definition: Economic Capital
> **Economic capital** (sometimes called *risk capital*) is a financial institution's own internal quantitative estimate of the capital it needs to absorb unexpected losses over a specified time horizon (typically one year) at a chosen confidence level $\alpha$:
> $$
> \text{Economic Capital} = \text{VaR}_\alpha - \text{Expected Loss}
> $$
> where $\text{VaR}_\alpha$ is the $\alpha$-percentile of the one-year loss probability distribution.

### Confidence Level and Target Credit Rating

How does senior management choose the confidence level $\alpha$? Rather than picking an arbitrary number, $\alpha$ is tied directly to the bank's **desired external credit rating**. The confidence level $\alpha$ is the probability that the bank's capital need over one year will *not* exceed its economic capital; equivalently, $1 - \alpha$ is the bank's implied one-year probability of default (insolvency).

- **AA Target Rating:** Corresponds to a one-year default probability of roughly $0.03\%$ (3 in 10,000 years), requiring a confidence level as high as **$\alpha = 99.97\%$**.
- **BBB Target Rating:** Corresponds to a one-year default probability of roughly $0.2\%$ (20 in 10,000 years), requiring a lower confidence level of **$\alpha = 99.8\%$**.

Because credit and operational loss distributions are heavily right-skewed, the relationship between credit rating and capital is starkly **non-linear**. Moving from $99.8\%$ to $99.97\%$ pushes deep into the far right tail, causing required economic capital to jump dramatically. Choosing a target rating is therefore a strategic board-level trade-off: targeting AA creates a resilient balance sheet and lowers wholesale borrowing costs, but ties up vast equity; targeting BBB frees capital for loan growth or share buybacks (for example, dropping reserves from $\$87\text{ million}$ to $\$54.4\text{ million}$ in the lecture vignette), but leaves the bank far more exposed to catastrophic tail shocks.

> [!example] Example: Economic Capital for Two Target Credit Ratings
> A bank is deciding between targeting a AA credit rating ($\alpha = 99.97\%$) or a BBB credit rating ($\alpha = 99.8\%$) for the exact same underlying loan portfolio. Historical and modelled data for this portfolio show an expected annual loss of $1.2\%$ of loans, a one-year $99.97\%$ VaR of $5.5\%$, and a one-year $99.8\%$ VaR of $3.8\%$. Calculate the economic capital required under each target rating and quantify the relative capital difference.

**Solution:**
Applying $\text{Economic Capital} = \text{VaR}_\alpha - \text{EL}$ to both solvency targets:

$$
\begin{aligned}
\text{EC}_{\text{AA}} &= 5.5\% - 1.2\% = 4.3\% \quad (\$4.30 \text{ per } \$100 \text{ loaned}) \\
\text{EC}_{\text{BBB}} &= 3.8\% - 1.2\% = 2.6\% \quad (\$2.60 \text{ per } \$100 \text{ loaned})
\end{aligned}
$$

Lowering the target rating from AA to BBB reduces required economic capital by $4.3\% - 2.6\% = 1.7\text{ percentage points}$—a relative capital reduction of $1.7 / 4.3 \approx 39.5\%$ (roughly $40\%$) even though the underlying loans and asset risk did not change at all. This demonstrates concretely why selecting a target credit rating is a major strategic capital decision, not merely a technical modelling detail. $\blacksquare$

### Top-Down vs. Bottom-Up Measurement Approaches

Financial institutions estimate enterprise economic capital using two broad structural paradigms:

1. **Top-Down Approach:** Evaluates the institution as a whole by estimating the volatility of its total assets and calculating the probability that asset value will fall below liabilities within the one-year horizon. **Merton's structural model**, which values a firm's equity as a call option on its underlying assets, provides the classic theoretical foundation. While theoretically elegant, top-down models lack the granularity needed to assign capital to individual desks or loan products.
2. **Bottom-Up Approach:** Used overwhelmingly in banking practice. Risk managers first build separate one-year loss probability distributions for each risk category (credit, market, operational, and—where assessed—business risk) and each business unit, and then aggregate those distributions into a single enterprise-wide loss distribution using correlation matrices or copulas.

Consider a simple bottom-up illustration across three divisions: corporate lending holds $\$200\text{ million}$ in standalone economic capital, the trading desk holds $\$150\text{ million}$, and retail banking holds $\$100\text{ million}$. Summing them directly yields $\$450\text{ million}$. Because credit shocks, market swings, and operational failures rarely peak simultaneously, aggregating them via a copula correlation matrix lowers enterprise economic capital to $\$380\text{ million}$—unlocking $\$70\text{ million}$ in diversification efficiency. Once capital is allocated back, senior management evaluates profitability via RAROC: if corporate lending earns $\$50\text{ million}$ on $\$200\text{ million}$ ($25\%$ RAROC) while retail banking earns $\$35\text{ million}$ on $\$100\text{ million}$ ($35\%$ RAROC), retail banking proves more capital-efficient.

### Categorizing Bank Risks: Regulatory vs. Economic Scope

In building a bottom-up framework, banks carefully distinguish which risk categories attract mandatory regulatory capital versus internal economic capital:

- **Credit Risk, Market Risk, and Operational Risk:** All three carry mandatory **regulatory capital** charges under Basel, as well as internal economic capital estimates. Note that regulators define **operational risk** to include **model risk** and **legal risk**, while *excluding* strategic and reputational risk.
- **Business Risk:** Encompasses losses arising from **strategic decisions** and **reputational risk**. Regulators do *not* require regulatory capital for business risk, although many banks assess internal economic capital for it anyway.

### The Dual Governance Purpose of Economic Capital

Putting it all together, economic capital serves two tightly linked governance purposes:
1. **Disciplining Risk-Taking:** Acting as the bank's risk currency, it sets hard capital budgets for trading, commercial, and retail divisions. When conditional stress tests indicate a unit has breached its budget, managers must actively reduce exposure, execute portfolio hedges, or seek formal approval for additional capital.
2. **Benchmarking Performance & Capital Adequacy:** As the denominator of RAROC, it gives senior management a unified yardstick to compare vastly different risks across the firm, transforming risk management from passive regulatory compliance into active capital allocation. Moreover, whenever internal economic capital exceeds regulatory capital, risk committees must justify the gap, reprice exposures, or hold extra capital buffers to ensure long-term solvency.

## Loss Distribution Modelling

### Standardizing Distinct Risk Profiles

A single bank simultaneously manages traded bonds whose prices fluctuate smoothly every day, commercial loans that pay steady interest until a recession triggers waves of correlated defaults, and back-office operations that run quietly for years until a massive fraud or system outage strikes. Clearly, no single generic bell curve can describe all three. Instead, banks model **separate loss distributions** for market, credit, operational, and (if included) business risk, but standardize every distribution onto a **common one-year time horizon** and a **common confidence level** (up to $99.97\%$) so they can be aggregated meaningfully.

### Market Risk Economic Capital

Market risk arises from continuous daily price fluctuations in liquid traded instruments. Banks typically estimate market risk first on a **one-day horizon**. If daily gains and losses are treated as independent and identically distributed (i.i.d.), the **Central Limit Theorem** implies that aggregating $252$ business days produces an approximately normal one-year loss distribution whose annual standard deviation scales with the square root of time:

$$
\sigma_{\text{1yr}} = \sigma_{\text{daily}} \times \sqrt{252}
$$

Empirically, market risk loss distributions are symmetrical around zero, though slightly heavier-tailed than a pure Gaussian bell curve; a **Student's $t$-distribution with $11$ degrees of freedom** provides a strong empirical fit.

> [!example] Example: Scaling Daily Volatility to One-Year Market Risk Economic Capital
> A trading desk's daily P&L exhibits a standard deviation of $\$5\text{ million}$. Assuming daily gains and losses are independent and identically distributed over $252$ business days per year and follow an approximately normal annual distribution, calculate the desk's one-year $99.8\%$ VaR (where the normal quantile is $z_{0.998} = 2.88$).

**Solution:**
First, we scale the daily standard deviation up to a one-year horizon using the square-root-of-time rule:

$$
\sigma_{\text{1yr}} = \$5\text{ million} \times \sqrt{252} \approx \$79.37\text{ million} \quad (\text{or } \approx \$79.35\text{ million using } \sqrt{252} \approx 15.87)
$$

Multiplying the annual standard deviation by the $99.8\%$ normal $z$-score of $2.88$ gives the one-year market VaR:

$$
\text{VaR}_{99.8\%} = 2.88 \times \sqrt{252} \times \$5\text{ million} \approx \$228.6\text{ million}
$$

Because expected mean trading loss is approximately zero, this $\$228.6\text{ million}$ represents the desk's one-year market risk economic capital at the $99.8\%$ confidence level. $\blacksquare$

### Credit Risk Economic Capital

Unlike daily trading swings, credit portfolios exhibit **default clustering** during economic downturns: most loans perform normally, but a minority produce severe correlated losses, generating a markedly **right-skewed** loss distribution. Two flagship industry approaches dominate banking-book credit risk economic capital:

- **CreditMetrics:** Models credit losses arising from **both rating downgrades (credit migration) and defaults** across counterparties.
- **CreditRisk+:** Borrows from actuarial science (using the **Poisson distribution**) to model losses strictly from **default frequencies only**.

Because default correlation prevents simple closed-form formulas from capturing the entire loss curve, banks typically rely on **Monte Carlo simulation** to construct the empirical credit loss distribution. For instance, simulating $1{,}000$ commercial loans of $\$300{,}000$ exposure each at a $1\%$ default probability across $100{,}000$ simulated years explicitly captures correlated default waves and produces an empirical $99.97\%$ VaR of $\$93\text{ million}$ against an expected loss of $\$3\text{ million}$.

Banks must also choose how their credit model treats the economic cycle:
- **Unconditional (Through-the-Cycle) Model:** Uses long-run average default probabilities across the entire economic cycle, producing stable baseline capital requirements (e.g., $\text{EL} = \$3\text{ million}$ and tail capital $= \$93\text{ million}$).
- **Conditional (Point-in-Time) Model:** Adjusts expected and unexpected losses dynamically to reflect *current* macroeconomic conditions (such as credit spreads and unemployment). Under severe economic stress, if default rates double to $2\%$, the entire loss distribution shifts rightward—raising $99.97\%$ economic capital from $\$93\text{ million}$ to $\$133\text{ million}$.

### Operational and Business Risk Economic Capital

**Operational risk** stems from process failures, human error, cyber attacks, system outages, fraud, and legal/compliance breaches. Because banks have considerable flexibility under the **Advanced Measurement Approach (AMA)**—combining internal historical loss data, scenario analysis, and **Extreme Value Theory (EVT)** to capture catastrophic low-probability outliers—operational risk economic capital and regulatory capital are often calculated identically. Even so, operational risk methods are still evolving, blending statistical modelling with subjective expert judgment.

Consider a concrete 10-year operational loss record: nine quiet years experience modest routine losses averaging $\$1\text{ million}$, while year ten suffers a single $\$200\text{ million}$ fraud disaster. That one isolated outlier drives the empirical mean up to $\$20.9\text{ million}$, creates extreme dispersion (standard deviation cited around $\$67\text{ million}$ in the lecture illustration) and kurtosis around $12$, demanding an operational capital allocation of $\$150\text{ million}$—something a normal bell curve would catastrophically underpredict.

**Business risk** (strategic and reputational risk) is even harder to quantify statistically than operational risk, so internal estimates remain largely subjective.

### Characterizing Loss Distributions by Statistical Moments

We can summarize the fundamental geometric differences across risk types using three higher-order statistical moments: the **second moment** (standard deviation, measuring dispersion), the **third moment** (skewness, measuring asymmetry), and the **fourth moment** (kurtosis, measuring tail heaviness—where a standard normal distribution has a kurtosis of $3$).

| Risk Type | Distribution Shape & Fit | Standard Deviation (2nd Moment) | Skewness (3rd Moment) | Kurtosis (4th Moment) | Primary Modelling Approach |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Market Risk** | Symmetrical; roughly normal (fits Student's $t$ with $df = 11$) | **High** (continuous daily price swings) | **Close to zero** ($\approx 0$, balanced gains/losses) | **Low** ($\approx 3$) | 1-day model scaled by $\sqrt{252}$ (CLT) |
| **Credit Risk** | Moderately right-skewed (default clustering) | **Moderate** | **Moderate positive** ($\approx 1.5$) | **Moderate** ($\approx 5$) | CreditMetrics, CreditRisk+, Monte Carlo simulation |
| **Operational Risk** | Steep near zero with an extreme, elongated right tail | **Low** (routine losses tightly near zero) | **High / Extreme positive** ($\approx 3.0$) | **High / Extreme** ($> 12$) | AMA, historical losses + scenario analysis + EVT |

> [!example] Example: Comparing Loss Distribution Shapes Across 10 Years of Internal Data
> A bank reviews ten years of internal loss history across its market, credit, and operational risk books. Describe the empirical pattern expected for each risk type and explain why a single generic normal model fails across all three.

**Solution:**
- **Market risk:** Annual gains and losses cluster fairly symmetrically around a small positive or negative mean, reflecting continuous two-sided price movements in traded assets.
- **Credit risk:** Most years show modest losses close to the expected baseline, while roughly two out of the ten years display losses several times higher than typical levels due to correlated default clustering during economic downturns.
- **Operational risk:** Nine of the ten years exhibit very small, routine operational losses, while one single year experiences a massive, isolated loss from a major event (such as a major fraud, cyber breach, or system outage).

Because credit risk is right-skewed and operational risk is both extremely skewed and heavy-tailed, fitting a symmetrical normal bell curve to them severely underestimates tail percentiles—causing the bank to hold dangerously inadequate economic capital. $\blacksquare$

### Relative Importance and Cross-Risk Interactions

Which risk type dominates depends heavily on the business line: **credit risk** matters most in commercial lending, retail lending, and derivatives; **market risk** dominates trading and certain investment banking activities; and **operational risk**—especially cyber, legal, and compliance risk—is now widely regarded by observers as the single most important risk facing financial institutions (and has always been paramount in asset management, where negligence can trigger massive investor lawsuits).

Crucially, these risk categories do **not** live in isolated silos, which invalidates naive assumptions of statistical independence when we move to enterprise aggregation:
- **Credit and Market Risk (Derivatives & Wrong-Way Risk):** In a derivatives book, a counterparty default causes a credit loss *only* if market movements have pushed the contract's value positive to the bank. Worse still, **wrong-way risk** arises when the probability of counterparty default rises *precisely* as the contract's exposure to the bank grows.
- **Liquidity and Market Risk:** Market illiquidity amplifies trading losses during sell-offs—vividly demonstrated by the collapse of **Long-Term Capital Management (LTCM)**.
- **Operational and Market Risk:** Unauthorized trading or unmonitored execution errors frequently go undetected precisely while they happen to be profitable, only to explode into massive market losses when markets turn.

## Capital Aggregation and Allocation Across Business Units

### The Enterprise Aggregation Problem and Diversification Benefit

Once a bank has constructed standalone one-year loss distributions for market, credit, operational, and business risk across all its divisions, it must combine them into a single **enterprise-wide economic capital** figure.

Why can we not simply add the standalone capitals together? Because business-unit risks do not move in lockstep—a severe downturn in capital markets does not necessarily coincide with peak defaults in retail lending or a major operational failure on the exact same day. This imperfect correlation narrows the enterprise loss distribution relative to the sum of its parts, creating a **diversification benefit**.

Mathematically, enterprise economic capital sits between two theoretical extremes:
- **Upper Bound (Perfect Correlation, $\rho = 1$):** Total capital equals the simple sum $\sum_i \text{EC}_i$.
- **Lower Bound (Complete Independence, $\rho = 0$):** Under quadratic aggregation, total capital equals $\sqrt{\sum_i \text{EC}_i^2}$.

To estimate the true diversified capital between these bounds, institutions choose among four main aggregation methodologies.

### Four Enterprise Capital Aggregation Methods

1. **Simple Summation Approach:**
   Adds up standalone economic capitals assuming perfect correlation ($\rho = 1$) across all risks and units. This is what the **Basel Committee** mandates for regulatory capital (summing credit, market, and operational capital directly). While transparent and easy to audit, it is excessively conservative: empirical research by **Rosenberg and Schuermann** estimates that simple summation **overstates** true required capital by about **$40\%$**, forcing banks to hold excessive non-earning equity.

2. **Normal Distribution Approach:**
   Assumes every individual loss distribution is normal, combines their standard deviations using pairwise correlations $\rho_{ij}$ to obtain a portfolio standard deviation:
   $$
   \sigma_p = \sqrt{\sum_i \sum_j \rho_{ij} \sigma_i \sigma_j}
   $$
   and reads off unexpected loss using the normal quantile (for example, $3.09 \, \sigma_p$ for $99.9\%$ VaR excess over expected loss). Although it captures linear diversification, assuming normality completely ignores the positive skewness and heavy tails of credit and operational losses. Consequently, **Rosenberg and Schuermann** estimate that the normal approach **understates** true required capital by about **$40\%$**.

3. **Copula Approach:**
   Maps each individual loss distribution onto a standard distribution on a **percentile-to-percentile basis**, then defines a correlation structure (a copula function) among those standard distributions. Copulas preserve each risk's exact marginal skewness and kurtosis while modelling joint tail dependence rigorously, though they are computationally demanding.

4. **The Hybrid Approach:**
   A widely used practical alternative that inserts standalone economic capital figures $\text{EC}_i$ directly into a quadratic cross-correlation structure, operating directly on tail percentiles ($\text{EC}_i$) rather than standard deviations ($\sigma_i$).

> [!theorem] Hybrid Aggregation Formula
> $$
> \text{EC}_{\text{total}} = \sqrt{\sum_i \sum_j \rho_{ij} \, \text{EC}_i \, \text{EC}_j}
> $$
> This formula is **exact** when the underlying loss distributions are normal and provides an approximation that **preserves non-normal tail heaviness** when they are skewed or fat-tailed. Research shows the hybrid approach delivers answers remarkably close to full multidimensional copula models while remaining computationally efficient.

To appreciate the practical impact of model selection, consider the lecture's three-unit bank with standalone capitals summing to $\$260\text{ million}$: simple summation demands a rigid $\$260\text{ million}$, the normal approach aggressively undercuts capital to $\$200\text{ million}$, and the hybrid model lands at a balanced $\$203.2\text{ million}$. Similarly, in Hull's two-unit textbook example (standalone capitals $100$ and $153.7$, summing to $253.7$), hybrid aggregation reduces enterprise economic capital to $203.2$—unlocking a diversification benefit of $50.5$.

### Real-World Case Study: Deutsche Bank's Economic Capital (2013)

Economic capital aggregation is not just academic theory; global banks have disclosed these calculations in their annual financial statements. At year-end **2013**, **Deutsche Bank** reported the following economic capital breakdown:

| Risk Category / Component | Reported Amount (€ Millions) | Notes |
| :--- | :---: | :--- |
| **Credit Risk** | $€12{,}013$ | Standalone credit economic capital |
| **Market Risk** | $€12{,}738$ | Standalone market economic capital |
| **Operational Risk** | $€5{,}253$ | Standalone operational economic capital |
| *Subtotal (Before Diversification)* | *$€30{,}004$* | *Simple sum of the three regulatory risk types* |
| **Diversification Benefit** | $-€4{,}515$ | Cross-risk correlation savings across credit, market, and operational risk |
| **Business Risk** | $+€1{,}682$ | Assumed to have **no** diversification benefit |
| **Total Economic Capital** | **$€27{,}171$ ($\approx €27.2\text{ billion}$)** | Compared against actual Core Tier 1 capital of **$\approx €38.5\text{ billion}$** |

Because Deutsche Bank's actual Core Tier 1 capital ($€38.5\text{ billion}$) substantially exceeded its internal total economic capital ($€27.2\text{ billion}$), the disclosure signaled that the bank was well capitalized relative to its own internal risk assessment.

### Allocating Diversified Capital Back to Business Units

Once enterprise-wide diversified economic capital ($\text{EC}_{\text{total}}$) is computed, the bank faces a high-stakes governance dilemma: *how should it allocate $\text{EC}_{\text{total}}$—and the diversification savings—back to individual business units?* Because allocated capital forms the denominator of each unit's RAROC, the allocation rule directly drives performance rankings, executive bonuses, and capital budgets.

1. **Simple Proportional Allocation:**
   Distributes $\text{EC}_{\text{total}}$ in exact proportion to each unit's standalone economic capital:
   $$
   \text{EC}_i^{\text{prop}} = \frac{\text{EC}_i^{\text{standalone}}}{\sum_k \text{EC}_k^{\text{standalone}}} \times \text{EC}_{\text{total}}
   $$
   While intuitive and easy to explain, proportional allocation treats every unit as contributing equally to diversification per dollar of standalone risk—failing to reward units that actively diversify the enterprise and unfairly subsidizing highly correlated units.

2. **Incremental / Component Allocation (Grounded in Euler's Theorem):**
   Measures each unit's **marginal risk contribution** by calculating total enterprise economic capital with and without unit $i$:
   $$
   \Delta \text{EC}_i = \text{EC}_{\text{total}} - \text{EC}_{\text{total} \setminus \{i\}}
   $$
   Grounded in **Euler's theorem** for homogeneous risk measures, component allocation assigns capital according to true marginal impact. Because discrete removal impacts ($\Delta \text{EC}_i$) typically sum to less than $\text{EC}_{\text{total}}$, banks scale them proportionally so that allocations add up exactly to $\text{EC}_{\text{total}}$:
   $$
   \text{EC}_i^{\text{inc}} = \frac{\Delta \text{EC}_i}{\sum_k \Delta \text{EC}_k} \times \text{EC}_{\text{total}}
   $$
   A unit whose risks are tightly correlated with the rest of the bank has a large $\Delta \text{EC}_i$ and receives *more* capital (lowering its RAROC), whereas a unit that diversifies the firm receives *less* capital (boosting its RAROC). This aligns unit-level incentives directly with enterprise-wide risk reduction.

Let us walk through a full three-unit worked example to see how dramatically this choice shifts both capital and RAROC.

> [!example] Example: Allocating Diversified Capital Across Three Business Units
> A bank consists of three business units with standalone economic capitals of $\$80\text{ million}$ (Unit 1), $\$120\text{ million}$ (Unit 2), and $\$60\text{ million}$ (Unit 3). After accounting for imperfect correlation across divisions, the bank's actual diversified enterprise economic capital is $\$180\text{ million}$.
> 1. Calculate the diversification benefit and the simple proportional capital allocation for each unit.
> 2. Suppose removing each unit individually reduces enterprise economic capital by $\$40\text{ million}$ (Unit 1), $\$90\text{ million}$ (Unit 2), and $\$20\text{ million}$ (Unit 3). Calculate the scaled incremental capital allocation for each unit.
> 3. If Unit 2 generates $\$10\text{ million}$ in annual expected profit, compare its reported RAROC under both allocation methods.

**Solution:**
1. **Diversification Benefit and Simple Proportional Allocation:**
   The sum of standalone economic capitals is $\$80\text{M} + \$120\text{M} + \$60\text{M} = \$260\text{ million}$. Because diversified enterprise capital is $\$180\text{ million}$, the bank unlocks a diversification benefit of $\$260\text{M} - \$180\text{M} = \$80\text{ million}$ (roughly $31\%$ of standalone capital). The diversification ratio is $\$180\text{M} / \$260\text{M} \approx 69.23\%$.

   Multiplying each unit's standalone capital by $180/260$:
   $$
   \begin{aligned}
   \text{Unit 1} &= \frac{80}{260} \times \$180\text{M} \approx \$55.4\text{ million} \\
   \text{Unit 2} &= \frac{120}{260} \times \$180\text{M} \approx \$83.1\text{ million} \\
   \text{Unit 3} &= \frac{60}{260} \times \$180\text{M} \approx \$41.5\text{ million}
   \end{aligned}
   $$
   These sum to $\$55.4\text{M} + \$83.1\text{M} + \$41.5\text{M} = \$180.0\text{ million}$.

2. **Scaled Incremental Allocation:**
   The raw incremental impacts sum to $\$40\text{M} + \$90\text{M} + \$20\text{M} = \$150\text{ million}$ (less than $\$180\text{ million}$, as is typical for discrete incremental removals). Scaling each unit's share to allocate the full $\$180\text{ million}$:
   $$
   \begin{aligned}
   \text{Unit 1} &= \frac{40}{150} \times \$180\text{M} = \$48.0\text{ million} \\
   \text{Unit 2} &= \frac{90}{150} \times \$180\text{M} = \$108.0\text{ million} \\
   \text{Unit 3} &= \frac{20}{150} \times \$180\text{M} = \$24.0\text{ million}
   \end{aligned}
   $$
   Notice the sharp redistribution: Unit 2 receives $\$24.9\text{ million}$ *more* capital under incremental allocation ($\$108.0\text{M}$ vs. $\$83.1\text{M}$) because its high correlation with the rest of the bank means it contributes little diversification, whereas Units 1 and 3 are rewarded with lower capital charges.

3. **Impact on Unit 2's Reported RAROC:**
   With $\$10\text{ million}$ of expected profit, Unit 2's RAROC shifts substantially:
   $$
   \begin{aligned}
   \text{RAROC}_2^{\text{prop}} &= \frac{\$10\text{M}}{\$83.1\text{M}} \approx 12.0\% \\
   \text{RAROC}_2^{\text{inc}} &= \frac{\$10\text{M}}{\$108.0\text{M}} \approx 9.3\%
   \end{aligned}
   $$
   For the exact same profit, changing the allocation rule cuts Unit 2's reported RAROC by $2.7\text{ percentage points}$, directly altering performance rankings and strategic capital decisions. $\blacksquare$

### Misconceptions and the Eight-Step Implementation Framework

Before putting capital allocation into practice, risk managers should guard against four common analyst misconceptions:

> [!warning] Four Common Misconceptions in Capital Allocation
> 1. **Total capital is *not* the simple sum of individual risks**—doing so ignores cross-risk diversification completely.
> 2. **Allocation is *not* purely a mechanical math exercise**—it is a strategic governance choice balancing transparency and simplicity against incentive alignment.
> 3. **High standalone capital does *not* guarantee high allocated capital**—if a unit's risks have low correlation with the rest of the bank, incremental allocation will assign it a much smaller capital charge.
> 4. **Normal aggregation is *not* superior to simple summation**—normal methods dangerously understate fat-tailed losses (by $\approx 40\%$), just as summation overstates them (by $\approx 40\%$).

To operationalize economic capital allocation sustainably across an enterprise, institutions follow a disciplined **eight-step framework**:
1. Measure standalone economic capital for each risk type and business unit.
2. Select an appropriate aggregation model (such as a copula or hybrid model).
3. Compute enterprise-wide diversified economic capital.
4. Choose between proportional and incremental allocation based on governance objectives.
5. Allocate capital back to units and derive unit-level RAROC.
6. Link RAROC directly to strategic expansion budgets and compensation/bonus pools.
7. Audit correlation assumptions continuously as market regimes shift.
8. Stress-test capital allocations under severe market dislocations (when correlations can spike).

---

# 13.3 Applied Lab: RAROC-Based Decisions with Borrower Repricing Acceptance

Pure accounting RAROC tells a bank when a loan falls below the hurdle rate and prescribes raising its spread. In the real world, however, borrowers are not passive price-takers: if a bank hikes a loan's interest rate, the borrower may **reject** the repricing, refinance with a competitor, or decline to renew. A repricing policy that looks impressive on a spreadsheet can actually *destroy* value if it triggers mass attrition. The Week 13 Experiential Learning lab (`Lab_RAROC_RepricingAcceptance.ipynb`) bridges this gap by combining a **supervised behavioral classification model** with a **loan-level RAROC decision engine**.

## Lab Setup, Data, and Loan-Level RAROC Mechanics

The lab analyzes `loan_level_repricing_decisions.csv`, a behavioral dataset of **$1{,}500$ loans** across multiple lending segments (including SME, Retail Mortgage, Retail Unsecured, and Corporate Large) with a historical repricing acceptance rate of **$71.0\%$**. Each loan record contains two groups of attributes:

- **Credit & Pricing Inputs:** Exposure ($EAD$), one-year probability of default (`pd_1y`), loss given default (`lgd`), regulatory risk weight (`risk_weight`), current pricing spread (`pricing_spread_pct`), and funding cost (`funding_cost_pct`).
- **Behavioral & Relationship Features:** Length of customer relationship (`relationship_years`), cross-product depth (`num_products_held`), spread gap versus competitors (`competitor_rate_gap_pct`), the proposed rate increase (`proposed_spread_increase_pct`), and the historical binary outcome (`accepted_repricing_flag`).

The bank applies three fixed institutional parameters across the portfolio:
- **Capital Multiplier:** $1.06$ (applied to the $8\%$ Basel minimum)
- **Hurdle Rate (Cost of Equity):** $14.0\%$
- **Operating Cost:** $1.2\%$ of loan exposure

For any given spread $s$ (in percent), loan-level RAROC is computed through the following accounting pipeline:

$$
\begin{aligned}
\text{RWE} &= \text{Exposure} \times \text{Risk Weight} \\
\text{EC} &= \text{RWE} \times 0.08 \times 1.06 \\
\text{EL} &= \text{Exposure} \times \text{PD}_{1\text{y}} \times \text{LGD} \\
\text{Revenue} &= \text{Exposure} \times \frac{\text{Funding Cost}\% + s}{100}, \qquad \text{Funding Cost} = \text{Exposure} \times \frac{\text{Funding Cost}\%}{100} \\
\text{Operating Cost} &= \text{Exposure} \times 0.012 \\
\text{Risk-Adjusted Income (RAI)} &= \text{Revenue} - \text{Funding Cost} - \text{Operating Cost} - \text{EL} \\
\text{RAROC}(s) &= \frac{\text{RAI}}{\text{EC}} \times 100\%
\end{aligned}
$$

Evaluating this function twice for every loan gives its **current RAROC** (at `pricing_spread_pct`) and its **repriced RAROC** (at `pricing_spread_pct + proposed_spread_increase_pct`).

## Predicting Repricing Acceptance with Logistic Regression

To forecast how borrowers will respond to a proposed spread increase, the lab splits the $1{,}500$ loans into a stratified $70\% / 30\%$ train-test split (`random_state=131`) and fits a logistic regression model predicting `accepted_repricing_flag` from the four relationship and competitive features. On the held-out test set, the classifier achieves a strong **ROC-AUC of $0.7994$**.

The estimated log-odds coefficients align cleanly with economic intuition:

| Behavioral Feature | Logistic Coefficient | Behavioral Interpretation |
| :--- | :---: | :--- |
| `relationship_years` | $+0.089$ | Longer client tenure increases switching friction and loyalty, modestly raising acceptance probability |
| `num_products_held` | $+0.603$ | Deeper multi-product relationships create strong stickiness, substantially boosting acceptance |
| `competitor_rate_gap_pct` | $-0.798$ | A wider rate gap relative to competitors makes refinancing elsewhere more attractive, sharply reducing acceptance |
| `proposed_spread_increase_pct` | $-0.788$ | Larger proposed rate hikes provoke stronger borrower pushback, sharply lowering acceptance |

## Acceptance-Weighted Expected RAROC and Policy Comparison

If a bank offers a repricing to a borrower whose predicted acceptance probability is $\hat{p}_{\text{accept}}$, two outcomes are possible: with probability $\hat{p}_{\text{accept}}$, the borrower stays and the bank earns $\text{RAROC}_{\text{repriced}}$; with probability $1 - \hat{p}_{\text{accept}}$, the borrower leaves and the bank earns a post-attrition runoff return $\text{RAROC}_{\text{runoff}}$ (set conservatively to $0.0\%$ as a baseline simplification, assuming a lost relationship produces roughly zero risk-adjusted income going forward).

> [!abstract] Definition: Acceptance-Weighted Expected RAROC
> $$
> \mathbb{E}[\text{RAROC}_{\text{reprice}}] = \hat{p}_{\text{accept}} \cdot \text{RAROC}_{\text{repriced}} + (1 - \hat{p}_{\text{accept}}) \cdot \text{RAROC}_{\text{runoff}}
> $$

We then compare two competing repricing policies across the **$356$ loans currently below the $14.0\%$ hurdle rate**:

1. **Naive Policy:** Reprice every single below-hurdle loan blindly, assuming $100\%$ acceptance.
2. **Acceptance-Aware Policy:** Reprice a loan *only if* its realistic expected gain is strictly positive:
   $$
   \text{Realistic Policy Gain} = \mathbb{E}[\text{RAROC}_{\text{reprice}}] - \text{RAROC}_{\text{current}} > 0
   $$
   Otherwise, leave the loan at its current pricing.

The empirical results on the $356$ below-hurdle loans expose how badly ignoring behavioral attrition overstates repricing value:

| Portfolio Metric (356 Below-Hurdle Loans) | Value | Strategic Meaning |
| :--- | :---: | :--- |
| **Average Current RAROC** | $-5.6\%$ | Deeply value-destructive on average at current pricing |
| **Average Repriced RAROC (Naive, Ignoring Attrition)** | $+15.7\%$ | Appears on paper to clear the $14.0\%$ hurdle rate |
| **Average Acceptance-Weighted Expected RAROC** | $+10.2\%$ | Drops $5.5$ points once attrition is priced in; still below hurdle |
| **Naive Policy: Loans Repriced** | $356$ ($100.0\%$) | Reprices every sub-hurdle loan indiscriminately |
| **Acceptance-Aware Policy: Loans Repriced** | $350$ ($98.3\%$) | Leaves $6$ loans untouched where repricing destroys expected value |
| **Average Naive RAROC Gain (Ignoring Acceptance Risk)** | $+21.4\text{ pts}$ | Paper gain assuming zero borrower defection |
| **Average Realistic RAROC Gain (All 356 Loans)** | $+15.8\text{ pts}$ | $5.6\text{ pts}$ lower than naive—quantifying attrition value leakage |
| **Average Realistic Gain (350 Selected Loans Only)** | $+16.1\text{ pts}$ | Skipping negative-gain repricings improves realized portfolio gain |

### Diagnostic Takeaways and Runoff Sensitivity

Plotting each loan's realistic RAROC gain against its predicted acceptance probability $\hat{p}_{\text{accept}}$ (with a break-even line at $0$) demonstrates an important operational lesson: deciding whether to reprice is *not* governed by a single rigid acceptance-probability cutoff alone, because a loan's break-even threshold depends jointly on $\hat{p}_{\text{accept}}$, its current RAROC, and the size of the repriced uplift.

> [!note] Sensitivity to the Runoff Assumption ($\text{RAROC}_{\text{runoff}} < 0$)
> The lab's baseline sets $\text{RAROC}_{\text{runoff}} = 0.0\%$. In commercial practice, losing an established multi-product client often produces a *negative* economic impact—lost cross-sell fee income, deposit runoff, and reputational spillovers. Introducing a negative $\text{RAROC}_{\text{runoff}}$ lowers $\mathbb{E}[\text{RAROC}_{\text{reprice}}]$ across the board, making the acceptance-aware policy noticeably **more selective** and shifting even more marginal accounts away from blunt price hikes toward relationship retention or non-price risk mitigants (such as collateral or covenants).

---

# Skeleton Index

## 13.1 Risk Pricing and RAROC

### Concept of Risk-Adjusted Performance
**Why Raw Profit Is Not Enough**
- Explain why evaluating business units on raw accounting profit creates distorted managerial incentives and masks capital intensity.
- Define Risk-Adjusted Performance Measurement (RAPM) and state its core objective.

**Economic Capital as the Internal Currency for Risk-Taking**
- Explain the role of economic capital as an internal currency for risk-taking and contrast it with accounting equity or loan book face value.

**The RAROC Formula and the RORAC Nuance**
- State the standard RAROC formula and explain the economic role of each component in the numerator and denominator.
- Distinguish between RAROC and RORAC conceptually, and explain which convention dominates market practice.
- **Worked Example (Why Raw Profit Comparisons Mislead):** Business Unit A earns $\$10\text{ million}$ in annual net profit using $\$200\text{ million}$ of standalone economic capital. Business Unit B earns $\$8\text{ million}$ in annual net profit using $\$50\text{ million}$ of standalone economic capital. Given an institutional hurdle rate of $10\%$, evaluate both units on raw profit versus RAROC and determine which unit merits expansion capital.

**Ex-Ante vs. Ex-Post RAROC and Strategic Governance**
- Compare ex-ante RAROC and ex-post RAROC in terms of timing, inputs, and managerial uses.
- Explain how comparing ex-ante and ex-post RAROC creates a diagnostic feedback loop.
- Explain the pitfall of basing strategic expansion or contraction decisions on a single year's ex-post RAROC, and state the disciplined decision framework using hurdle rates.

### RAROC Calculation and Interpretation
**Engineering the Numerator, Denominator, and Capital Credit**
- Explain how two lending divisions with identical profit margins on equal loan portfolios can exhibit sharply different capital efficiencies.
- Derive the step-by-step calculation of expected profit and economic capital from credit spread, expected loss, administrative costs, and VaR.
- Explain the rationale and formula for adding a risk-free return on economic capital to the RAROC numerator, and state the consistency requirement for pre-tax versus post-tax calculations.
- **Worked Example (AA-Rated Regional Lending — Hull):** A AA-rated bank lends into a region with average annual losses of $1\%$ of outstanding principal, a one-year $99.97\%$ VaR of $5\%$ of principal, a spread over cost of funds of $2.5\%$, and administrative costs of $0.7\%$ of principal. (1) Calculate the baseline RAROC per $\$100$ loaned (ignoring diversification). (2) Recalculate RAROC assuming a $2\%$ risk-free return earned on economic capital.
- **Worked Example (BBB-Rated Regional Lending):** A BBB-rated bank lends into a region with average annual losses of $1.5\%$ of outstanding loans, a one-year $99.8\%$ VaR of $6\%$, a spread of $3.0\%$, and administrative costs of $0.5\%$. (1) Calculate the baseline RAROC per $\$100$ loaned. (2) Calculate the adjusted RAROC assuming a $2.5\%$ risk-free rate earned on economic capital.

**Advantages Over Traditional Metrics and Common Misconceptions**
- Compare RAROC against Return on Equity (ROE), Net Interest Margin (NIM), and the Sharpe Ratio as credit performance metrics.
- Evaluate the misconceptions that higher risk automatically lowers RAROC and that economic capital equals regulatory risk-weighted assets.

### Linking Pricing with Risk and Capital
**The Foundational Rule of Risk-Based Loan Pricing**
- State the foundational rule governing how expected losses versus unexpected losses are covered in loan pricing and capital management.
- Trace how interest rate charged, cost of funds, expected loss, administrative costs, and economic capital connect to determine whether a loan clears the institutional hurdle rate.

**Testing a Priced Loan Against a Hurdle Rate**
- **Worked Example (Hurdle Rate Evaluation):** A bank quotes a rate producing an expected profit of $\$0.95$ per $\$100$ loaned against $\$5.00$ of required economic capital, with a business-line hurdle rate of $21\%$. Evaluate whether the loan is adequately priced and identify the three practical options available to management.

**Why Capital Allocation Directly Affects Pricing and RAROC**
- Explain why enterprise economic capital is typically lower than the sum of standalone business-unit capitals, and contrast simple proportional allocation with incremental (component) allocation.
- **Worked Example (Two-Unit Capital Allocation — Hull):** Two business units have standalone economic capitals of $100$ (Unit 1) and $153.7$ (Unit 2), while the bank's diversified enterprise total is $203.2$. Compute the simple proportional allocation for each unit, compare it against the component (incremental) allocations of approximately $68.2$ and $135.3$, and explain how the choice of method alters unit-level RAROC and loan pricing.

## 13.2 Economic Capital Framework

### Definition and Purpose of Economic Capital
**Economic Capital vs. Regulatory Capital**
- Define economic capital mathematically and conceptually, and contrast its purpose and design against Basel regulatory capital.
- Explain why relying solely on regulatory minimums exposes a bank to mispricing or tail-risk shortfalls, and state what actions risk committees take when internal economic capital exceeds regulatory capital.

**Confidence Level and Target Credit Rating**
- Explain the relationship between an institution's target external credit rating, its implied one-year default probability, and the confidence level $\alpha$ chosen for economic capital.
- Analyze the strategic trade-off involved in choosing a higher versus lower target credit rating.
- **Worked Example (Economic Capital for Two Target Ratings):** A bank evaluates targeting either a AA rating ($\alpha = 99.97\%$) or a BBB rating ($\alpha = 99.8\%$) for a loan portfolio with expected loss of $1.2\%$, one-year $99.97\%$ VaR of $5.5\%$, and one-year $99.8\%$ VaR of $3.8\%$. Calculate the required economic capital under each target and quantify the relative capital difference.

**Top-Down vs. Bottom-Up Measurement Approaches**
- Compare the top-down approach (including its theoretical foundation) and the bottom-up approach to estimating enterprise economic capital, noting which dominates in practice and why.

**Categorizing Bank Risks: Regulatory vs. Economic Scope**
- Classify credit, market, operational, and business risk according to whether they carry mandatory regulatory capital charges, and identify which sub-risks regulators include in versus exclude from operational risk.

**The Dual Governance Purpose of Economic Capital**
- Explain how economic capital disciplines risk-taking across business units (including managerial responses to stress-test budget breaches) and enables enterprise-wide profitability comparison.

### Loss Distribution Modelling
**Standardizing Distinct Risk Profiles**
- Explain why banks model separate loss distributions by risk type and how they standardize time horizon and confidence level prior to aggregation.

**Market Risk Economic Capital**
- Explain how daily market risk metrics are scaled to a one-year horizon, state the statistical assumption and theorem involved, and describe the empirical distribution shape that fits market losses well.
- **Worked Example (One-Year Market Risk VaR):** A trading desk has a daily P&L standard deviation of $\$5\text{ million}$. Assuming i.i.d. daily returns over $252$ business days and an approximately normal annual distribution with $z_{0.998} = 2.88$, calculate the desk's one-year $99.8\%$ VaR.

**Credit Risk Economic Capital**
- Compare CreditMetrics and CreditRisk+ in terms of loss events modelled and underlying modelling paradigm.
- Explain why Monte Carlo simulation is generally required to build portfolio credit loss distributions.
- Distinguish between unconditional (through-the-cycle) and conditional (point-in-time) credit risk models and analyze how economic stress affects conditional capital estimates.

**Operational and Business Risk Economic Capital**
- Describe how banks estimate operational risk economic capital under the Advanced Measurement Approach (AMA) and how it relates to regulatory capital.
- Explain the loss pattern of operational risk and why business risk estimation remains largely subjective.

**Characterizing Loss Distributions by Statistical Moments**
- Compare market risk, credit risk, and operational risk across the second (standard deviation), third (skewness), and fourth (kurtosis) statistical moments.
- **Worked Example (Comparing 10-Year Internal Loss Histories):** A bank analyzes ten years of internal loss data across its market, credit, and operational risk books. Describe the empirical pattern expected for each risk category and explain why a single generic normal distribution model fails across all three.

**Relative Importance and Cross-Risk Interactions**
- Identify which risk types dominate commercial/retail lending, trading, investment banking, and asset management.
- Explain how risk types interact—specifically credit and market risk (including wrong-way risk), liquidity and market risk (with the historical case example), and operational and market risk.

### Capital Aggregation and Allocation Across Business Units
**The Enterprise Aggregation Problem and Diversification Benefit**
- Define the enterprise diversification benefit and state the theoretical upper and lower bounds for aggregated economic capital under extreme correlation assumptions.

**Four Enterprise Capital Aggregation Methods**
- Compare simple summation, normal distribution aggregation, copula aggregation, and the hybrid approach in terms of mathematical mechanism, directional bias relative to true capital, and practical trade-offs.
- State the hybrid aggregation formula and evaluate how accurately it compares to copula models for both normal and non-normal distributions.

**Real-World Case Study: Deutsche Bank's Economic Capital (2013)**
- Explain how Deutsche Bank structured its disclosed economic capital across credit, market, operational, diversification, and business risk components, and how its total economic capital compared against Core Tier 1 capital.

**Allocating Diversified Capital Back to Business Units**
- Contrast simple proportional allocation with incremental/component allocation (grounded in Euler's theorem), including how discrete incremental impacts behave relative to total diversified capital and how each method affects unit-level incentives and RAROC.
- **Worked Example (Three-Unit Capital Allocation and RAROC Impact):** Three business units have standalone economic capitals of $\$80\text{ million}$ (Unit 1), $\$120\text{ million}$ (Unit 2), and $\$60\text{ million}$ (Unit 3), while the bank's diversified enterprise economic capital is $\$180\text{ million}$. Removing each unit individually lowers enterprise capital by $\$40\text{ million}$ (Unit 1), $\$90\text{ million}$ (Unit 2), and $\$20\text{ million}$ (Unit 3). (1) Calculate the diversification benefit and simple proportional allocations. (2) Calculate the scaled incremental allocations. (3) If Unit 2 earns $\$10\text{ million}$ in expected profit, compare its RAROC under both methods.

**Misconceptions and the Eight-Step Implementation Framework**
- Evaluate the four common analyst misconceptions regarding enterprise capital aggregation and allocation.
- Outline the eight-step framework for implementing an enterprise capital allocation program.

## 13.3 Applied Lab: RAROC-Based Decisions with Borrower Repricing Acceptance

### Lab Setup, Data, and Loan-Level RAROC Mechanics
- Explain why pure accounting RAROC is insufficient for loan repricing decisions when borrower behavioral attrition is present.
- Describe the structure of the repricing dataset (credit/pricing inputs vs. behavioral/relationship features) and write the step-by-step equations computing loan-level economic capital, expected loss, risk-adjusted income, and RAROC at a given spread.

### Predicting Repricing Acceptance with Logistic Regression
- Outline the supervised classification workflow used to predict borrower repricing acceptance (train-test split, model choice, and evaluation metric).
- Analyze the directional effect and economic intuition of relationship tenure, number of products held, competitor rate gap, and proposed spread increase on repricing acceptance probability.

### Acceptance-Weighted Expected RAROC and Policy Comparison
- Define acceptance-weighted expected RAROC in terms of predicted acceptance probability, repriced RAROC, and runoff RAROC.
- Contrast the naive repricing policy against the acceptance-aware repricing policy and evaluate how ignoring acceptance risk distorts projected portfolio RAROC gains.
- Evaluate whether a single acceptance-probability cutoff suffices as a standalone repricing rule, and analyze how changing the runoff assumption from zero to a negative value alters repricing selectivity.
