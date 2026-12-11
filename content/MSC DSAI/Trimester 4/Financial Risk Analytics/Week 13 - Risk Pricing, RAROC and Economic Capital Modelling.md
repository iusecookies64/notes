# 13.1 Risk Pricing and RAROC

In Week 12, we zoomed out from individual borrowers to entire loan portfolios and asked a survival question: *if defaults cluster during a recession, how severe could losses become in the extreme tail?* Using Credit Value at Risk ($\text{Credit VaR}$), credit rating transitions, **CreditMetrics**, and **CreditRisk+**, we turned earlier-week estimates of probability of default ($PD$), exposure at default ($EAD$), loss given default ($LGD$), and correlation into a full portfolio loss distribution. Yet measuring how badly a bank *could* lose money answers only half of the executive problem—a bank does not stay in business merely to survive downturns, but to generate a fair return for the shareholders who put their money on the line to absorb those shocks. In this final capstone week, we turn our risk engine into a management and decision-making machine: first connecting profit, risk buffers, and daily loan interest rates through **Risk-Adjusted Return on Capital (RAROC)** (Section 13.1); next opening the hood to measure, combine, and divide **economic capital** across an entire bank (Section 13.2); and finally testing what happens in practice when real borrowers can walk away from a proposed rate hike (Section 13.3).

## Concept of Risk-Adjusted Performance

### Why Raw Profit Is Not Enough

To understand why traditional accounting numbers break down inside a bank, picture a year-end performance review comparing two lending divisions. Retail lending—mortgages and personal loans to households—reports $\$10\text{ million}$ in net annual profit on the bank's income statement, while corporate banking—loans to businesses—reports $\$8\text{ million}$. Judging strictly by raw dollar profit, retail lending looks like the star performer, and its managers might naturally expect the larger bonus pool and next year's expansion budget.

What that simple income statement hides, however, is how a bank actually funds its loans and survives bad years. Unlike an ordinary software company funded mostly by its owners, a bank raises the bulk of its cash by borrowing from depositors (who expect $100\%$ of their savings back on demand) and debt investors. The remaining thin slice of funding comes from the bank's shareholders as **equity capital**. *(Notice a classic overloaded word right away: in everyday speech, "capital" means cash or machinery; in banking, capital refers to the loss-absorbing layer of funding—primarily shareholders' equity—sitting on the liabilities-and-equity side of the balance sheet so that when borrowers default, shareholders take the hit first rather than depositors. It is a financial cushion, not a vault full of idle banknotes.)* Because shareholders carry that first-loss danger, capital is both scarce and expensive.

Now return to our two divisions with that balance-sheet reality in mind. What if retail lending had to tie up *four times* as much risk capital as corporate banking to squeeze out its $\$10\text{ million}$ profit? Rewarding raw accounting profit alone triggers a dangerous principal-agent distortion: loan officers and traders quickly discover that the easiest way to grow absolute dollar earnings—and their personal year-end bonuses—is to pile onto massive, volatile, hidden tail risks that book big upfront interest payments while quietly exposing the entire institution to insolvency during the next downturn. Raw profit completely masks **capital intensity** (how much loss-absorbing cushion each dollar of profit consumes) and blinds senior leadership to whether a unit is earning enough to compensate shareholders for the risk taken.

To eliminate this blind spot, financial institutions rely on **Risk-Adjusted Performance Measurement (RAPM)**.

> [!abstract] Definition: Risk-Adjusted Performance Measurement (RAPM)
> Risk-adjusted performance measurement (RAPM) evaluates the profitability of a business unit or transaction by comparing the return it earns against the capital it employs, explicitly adjusting for the risk taken. The most widely used RAPM metric is **Risk-Adjusted Return on Capital (RAROC)**, which divides expected net profit by allocated economic capital.

Before we turn RAPM into a working formula, we need to examine the exact yardstick sitting in its denominator—because "equity" is measured in three different ways inside a modern bank.

### Economic Capital as the Internal Currency for Risk-Taking

If you ask three specialists inside a bank "how much capital stands behind our business?", you will hear three distinct answers. An accountant points to **book equity** (or *accounting equity*): the historical ledger residual equal to total recorded assets minus total liabilities on the balance sheet. A banking supervisor points to **regulatory capital**: the legal minimum safety floor enforced by statutory rules such as the Basel Accords so that bank failures do not trigger a systemic financial crisis. Neither number tells senior management the true, custom-fitted loss buffer needed for a specific loan desk—book equity reflects backward-looking accounting entries rather than forward-looking tail risk, while regulatory capital applies standardized formulas that smooth over a bank's unique portfolio quirks.

To measure profitability against *economic reality*, modern banks compute a third figure: **economic capital** (also called *risk capital*). Economic capital is the institution's own internal statistical estimate of the capital buffer required to absorb **unexpected losses**—severe downturn losses *above and beyond* the routine average defaults already budgeted for—over a one-year horizon at a very high confidence level (for example, $99.9\%$ or $99.97\%$). We will dissect how to calculate and aggregate it thoroughly in Section 13.2; for now, think of economic capital as the **internal currency for risk-taking** inside a bank. Just as a factory cannot build extra cars without paying for steel, a business unit cannot originate risky loans or trade volatile derivatives unless headquarters allocates the matching amount of economic capital to stand behind that exposure.

### The RAROC Formula and the RORAC Nuance

With expected earnings in the numerator and our internal risk-absorbing buffer in the denominator, we can write down the centerpiece metric of risk-adjusted banking performance.

> [!abstract] Definition: Risk-Adjusted Return on Capital (RAROC)
> $$
> \text{RAROC} = \frac{\text{Revenues} - \text{Costs} - \text{Expected Losses}}{\text{Economic Capital}}
> $$
> where:
> - $\text{Revenues} - \text{Costs} - \text{Expected Losses}$ is the **expected net profit** of the business unit or loan. Starting from total income earned (interest and fees, net of the bank's funding cost), we subtract operating and administrative expenses (staff salaries, branch rent, IT systems, underwriting) and subtract average anticipated credit or operational losses (calculated on either a pre-tax or post-tax basis, as long as the exact same convention is applied consistently across all units).
> - $\text{Economic Capital}$ is the internal risk capital allocated to absorb unexpected tail losses beyond the expected loss.

Pause and notice the clean economic logic in both halves of that fraction. Subtracting **expected losses** in the numerator treats routine, statistically predictable defaults just like electricity bills or employee wages—an ordinary cost of lending that the bank sets aside into *loan loss provisions* (an accounting reserve fund replenished out of annual revenue, similar to a fleet operator budgeting each year for expected flat tires) *before* claiming it earned a profit. Dividing what remains by **economic capital** strips away differences in portfolio size and volatility, turning raw dollar earnings into a standardized percentage return per dollar of risk cushion locked up. A division earning a $20\%$ RAROC produces $\$0.20$ of expected net profit for every $\$1.00$ of shareholders' risk capital committed to it. Suddenly, a bank's CEO can compare wildly different businesses—say, a fast-moving credit trading desk and a steady prime residential mortgage book—on a single apples-to-apples scale.

If you look closely at the ratio with a mathematician's eye, you might spot a slight mismatch between the acronym and the algebra.

> [!note] Terminology Subtlety: RAROC vs. RORAC
> Look at where the risk adjustment actually enters the formula above. The numerator is simply *expected* (unadjusted average) net profit, while the *denominator*—economic capital—carries the risk adjustment by stretching wider for riskier exposures. Strictly speaking, dividing an unadjusted expected return by risk-adjusted capital should be called **RORAC (Return on Risk-Adjusted Capital)**. A literal, theoretical RAROC would instead adjust the numerator (the cash-flow return itself) for risk. In banking practice, however, industry convention universally labels the ratio above **RAROC** regardless of which side holds the risk adjustment.

How does a bank decide whether a given RAROC—say $16\%$ versus $5\%$—is actually *good*? It compares RAROC against a **hurdle rate**, the bank's minimum acceptable annual return on capital. Intuitively, the hurdle rate reflects shareholders' **cost of equity**: the expected return investors could earn elsewhere in financial markets by investing in another company of comparable risk. When a unit earns a RAROC *above* the hurdle rate, it beats investors' outside alternative and **creates shareholder value**; when its RAROC sits *below* the hurdle rate, it **destroys shareholder value**—even if its accounting profit is brightly positive—because shareholders would have been richer had that equity been returned to them or invested elsewhere.

Let us revisit our opening two-division story to see how dramatically RAROC—paired with a hurdle rate—can flip an executive decision.

> [!example] Example: Why Raw Profit Comparisons Mislead
> Business Unit A earns $\$10\text{ million}$ in annual net profit while consuming $\$200\text{ million}$ of standalone economic capital. Business Unit B earns $\$8\text{ million}$ in annual net profit while consuming only $\$50\text{ million}$ of standalone economic capital. Suppose the bank's institutional hurdle rate (minimum required return on capital) is $10\%$. Evaluate both units on raw profit versus RAROC and determine which unit deserves expansion capital.

**Solution:**
Judging strictly on raw accounting profit, Unit A looks like the clear winner because $\$10\text{ million}$ beats Unit B's $\$8\text{ million}$ by $\$2\text{ million}$. Once we divide each unit's profit by the economic capital it locks up, however, the ranking flips completely:

$$
\begin{aligned}
\text{RAROC}_A &= \frac{\$10\text{ million}}{\$200\text{ million}} = 5\% \\
\text{RAROC}_B &= \frac{\$8\text{ million}}{\$50\text{ million}} = 16\%
\end{aligned}
$$

For every $\$1.00$ of risk capital tied up, Unit A earns just $\$0.05$, while Unit B earns $\$0.16$—more than three times the capital efficiency despite reporting lower headline profit. Comparing both percentages against the $10\%$ hurdle rate makes the shareholder-value impact concrete. On Unit B's $\$50\text{ million}$ of equity, shareholders require at least $10\% \times \$50\text{ million} = \$5\text{ million}$ per year; earning $\$8\text{ million}$ delivers $\$3\text{ million}$ *above* their requirement ($16\% > 10\%$), genuinely creating shareholder value and justifying expansion capital. On Unit A's $\$200\text{ million}$ of equity, shareholders require $10\% \times \$200\text{ million} = \$20\text{ million}$ per year; earning only $\$10\text{ million}$ leaves them $\$10\text{ million}$ short of their opportunity cost ($5\% < 10\%$). Despite reporting a positive $\$10\text{ million}$ profit, Unit A destroys shareholder value and must be repriced or restructured. $\blacksquare$

### Ex-Ante vs. Ex-Post RAROC and Strategic Governance

Once a bank adopts RAROC, an immediate practical question arises: *when* do we plug numbers into the formula—using predictions *before* making loans, or actual outcomes *after* the year closes? In banking governance, institutions actually calculate **both**, borrowing two standard Latin phrases (*ex-ante* meaning "before the event" and *ex-post* meaning "after the event"), and assigning each version a distinct job:

1. **Ex-Ante RAROC (Forward-Looking):** Computed *before* the fiscal year begins—or right before a loan committee approves a deal—using forecasted revenues, operating costs, expected losses, and allocated economic capital. Because it captures normal long-run expectations, management relies on ex-ante RAROC to price new loans, allocate upcoming capital budgets, and decide which business lines should expand or contract.
2. **Ex-Post RAROC (Backward-Looking):** Computed *after* the year finishes using the actual realized profit delivered during the period (reflecting the defaults and expenses that genuinely occurred). Management uses ex-post RAROC to hold divisions accountable for actual performance and to determine executive bonus pools.

Viewed side by side over several years, these two measures form a powerful diagnostic feedback loop—very much like monitoring predicted versus realized error in a machine-learning pipeline. If a division's ex-post RAROC diverges sharply from its ex-ante forecast, risk managers investigate the root cause: did managers execute poorly (higher expenses or sloppy underwriting), did the bank simply experience an unlucky draw from the tail of the loss distribution, or is the internal risk model miscalibrated and underestimating $PD$, $LGD$, or tail risk?

Confusing the two timeframes, however, leads to classic strategic blunders.

> [!warning] Pitfall: Making Kneejerk Strategic Decisions on Single-Year Ex-Post RAROC
> It is tempting to slash capital for a division immediately after one painful ex-post year—for instance, if a mortgage unit's ex-post RAROC plunges from $15\%$ to $5\%$ because of an unprecedented temporary interest-rate spike, a one-off regional credit loss, or an isolated operational loss. Shrinking or shutting down a franchise based on a single noisy tail draw destroys long-term franchise value (much like discarding a profitable positive-expected-value strategy after one bad coin flip). Strategic decisions to grow, shrink, or exit a business line must rest on **multi-year trend lines and normalized expected long-term (ex-ante) RAROC**, never on a single-year realization.

When senior management honors this distinction, RAROC acts as a disciplined gatekeeper for long-term value creation: divisions whose sustained multi-year RAROC clears the institutional hurdle rate receive fresh growth capital, while divisions exhibiting *structural* underperformance below the hurdle rate face repricing, restructuring, or orderly exit.

## RAROC Calculation and Interpretation

### Engineering the Numerator, Denominator, and Capital Credit

Knowing the high-level RAROC concept is one thing; assembling its exact inputs from real lending cash flows is another. Notice first that even if two divisions manage identically sized portfolios and book identical percentage accounting margins, their RAROCs can differ dramatically. Suppose two commercial lending divisions each run a $\$100\text{ million}$ loan book and earn an identical $15\%$ profit margin ($\$15\text{ million}$ in expected net profit). If Unit A finances high-volatility commercial real estate—office towers whose values swing wildly in downturns—it might need $\$40\text{ million}$ of economic capital, yielding $\text{RAROC}_A = \$15\text{M} / \$40\text{M} = 37.5\%$. If Unit B finances prime equipment leasing—essential machinery backed by strong corporate borrowers—it might need only $\$20\text{ million}$ of economic capital, yielding $\text{RAROC}_B = \$15\text{M} / \$20\text{M} = 75\%$, exactly twice as capital-efficient despite indistinguishable accounting margins.

How, then, do we construct every piece of a lending portfolio's RAROC systematically? Suppose a bank lends money to borrowers at a contractual interest rate (say $6.5\%$). The bank does not get that lendable cash for free: it must pay interest to retail depositors and to institutional lenders in wholesale bond or interbank markets. That blended borrowing rate is the bank's **cost of funds** (say $4.0\%$). *(In a large bank, a central treasury desk typically pools all deposit and market funding and charges each lending division a single internal cost-of-funds benchmark, so a loan desk is rewarded for smart credit pricing rather than lucky access to cheap deposits.)* Because interest rates are often quoted in tiny fractions of a percent, bankers also measure differences in **basis points** ($\text{bps}$), where $1\text{ percentage point} = 100\text{ basis points}$ (so $2.5\% = 250\text{ bps}$ and $0.01\% = 1\text{ bp}$).

Subtracting the cost of funds from the interest rate charged gives the **spread**—the gross lending markup the bank keeps before paying expenses or covering defaults. *(Flag two more overloaded finance terms here: **spread** always means the gap between two rates or prices, so in lending it means borrower rate minus cost of funds, whereas in bond or CDS markets it means yield above a risk-free rate and in trading it means the bid-ask quote gap. Likewise, **margin** here refers to a profit slice such as profit margin or net interest margin—not the collateral cash posted on a derivatives contract as in earlier weeks!)* From the spread, we step cleanly through four building blocks:

1. **Spread (Net Interest Revenue):** The contractual interest rate charged to the borrower minus the bank's cost of funds.
2. **Expected Contribution:** $\text{Spread} - \text{Expected Loss}$, where expected loss ($EL$, recalled from earlier weeks as $PD \times EAD \times LGD$ when expressed in dollars, or $PD \times LGD$ as a percentage of outstanding principal) captures the average annual credit defaults predicted from historical experience.
3. **Expected Profit (Numerator):** $\text{Expected Contribution} - \text{Operating / Administrative Costs}$, deducting all day-to-day overhead required to originate, monitor, and service the loan.
4. **Economic Capital (Denominator):** The unexpected-loss tail cushion, equal to the one-year Value at Risk ($\text{VaR}_\alpha$, the $\alpha$-quantile of the one-year loss distribution from Week 12) minus the expected loss:
   $$
   \text{Economic Capital} = \text{VaR}_\alpha - \text{EL}
   $$

Sometimes banks make one subtle refinement to the numerator called a **capital credit**—adding back the **risk-free return on the economic capital itself**. *(Another overloaded term: here "credit" is accounting shorthand for a positive income addition awarded to a unit's earnings, unrelated to borrower credit risk.)* Why does this addition make economic sense? Suppose a unit must hold $\$4.00$ of shareholders' economic capital to back a $\$100$ loan. The bank does not bury that $\$4.00$ in the backyard; to keep the buffer safe and instantly liquid during a crisis, it parks the $\$4.00$ in virtually default-free government securities (such as Treasury bills) earning the baseline **risk-free interest rate** $r_f$. Crediting $r_f \times \text{EC}$ to the unit's numerator captures the total economic profit produced by both the lending spread *and* the invested capital cushion backing it:

$$
\text{RAROC}_{\text{adjusted}} = \frac{\text{Expected Profit} + r_f \times \text{Economic Capital}}{\text{Economic Capital}} = \text{RAROC}_{\text{base}} + r_f
$$

Notice how cleanly the algebra simplifies: splitting the fraction cancels $\text{Economic Capital}$ in the second term, so crediting a risk-free return on economic capital simply shifts every unit's RAROC upward by the exact constant $r_f$ (without altering the underlying risk profile at all). Notice also a universal hygiene rule: whether an institution computes the numerator on a **pre-tax** or **post-tax** basis—and whether it includes or excludes the $r_f \times \text{EC}$ capital credit—it must apply the **exact same convention consistently across every business unit** (and align its hurdle rate to the same convention) so that cross-unit comparisons stay fair.

Let us run two complete worked examples side by side—one for a **AA-rated bank** and one for a **BBB-rated bank**. *(Quick refresher on external credit ratings: independent rating agencies assign letter grades reflecting an institution's likelihood of defaulting on its own debts. `AA` denotes an ultra-safe, top-tier bank with a minuscule chance of failure, so it measures $\text{VaR}_\alpha$ far out in the tail at $\alpha = 99.97\%$; `BBB` denotes a lower investment-grade bank—still solid, but willing to tolerate a slightly higher failure probability, matching $\alpha = 99.8\%$. We will explore this exact mapping in Section 13.2.)*

> [!example] Example: Full RAROC Calculation for a AA-Rated Bank (Hull)
> A AA-rated bank lends into a region where it estimates average annual credit losses of $1\%$ of outstanding loan principal. The one-year $99.97\%$ VaR on this lending is estimated at $5\%$ of outstanding principal. The spread between the interest charged to borrowers and the bank's cost of funds is $2.5\%$, and administrative costs total $0.7\%$ of the amount loaned.
> 1. Calculate the baseline RAROC per $\$100$ loaned (ignoring diversification benefits).
> 2. Recalculate RAROC if the bank credits the numerator with a risk-free return of $2\%$ on the allocated economic capital.

**Solution:**
Translating every percentage into concrete dollars per $\$100$ of loan principal (the face amount lent to the borrower) keeps the cash-flow story transparent.

1. **Baseline RAROC:**
   First, we isolate the unexpected-loss buffer—our economic capital—by subtracting average expected losses from the extreme one-year $99.97\%$ loss quantile:
   $$
   \text{Economic Capital} = 5\% - 1\% = 4\% \quad (\text{or } \$4.00 \text{ per } \$100 \text{ loaned})
   $$
   Why subtract the $1\%$? Because the bank will pay for that $\$1.00$ of routine defaults out of the annual lending spread right now in the numerator. Next, we start with the $\$2.50$ spread ($250\text{ bps}$), set aside $\$1.00$ for expected credit losses to get the expected contribution, and pay $\$0.70$ in administrative overhead to reach expected profit:
   $$
   \begin{aligned}
   \text{Expected Contribution} &= 2.5\% - 1.0\% = 1.5\% \quad (\$1.50 \text{ per } \$100) \\
   \text{Expected Profit} &= \$1.50 - \$0.70 = \$0.80 \text{ per } \$100
   \end{aligned}
   $$
   Dividing expected profit by allocated economic capital yields the standalone baseline RAROC:
   $$
   \text{RAROC} = \frac{\$0.80}{\$4.00} = 20\%
   $$
   So before accounting for any diversification benefit from mixing this loan book with other divisions in the wider bank, the lending unit expects to generate $\$0.20$ of net profit per $\$1.00$ of risk capital—a $20\%$ return.

2. **RAROC with Risk-Free Return on Economic Capital:**
   Because the $\$4.00$ economic capital buffer is invested in safe government securities earning $r_f = 2\%$, it generates an extra $2\% \times \$4.00 = \$0.08$ in risk-free interest each year. Crediting that $\$0.08$ to the numerator gives:
   $$
   \begin{aligned}
   \text{Adjusted Numerator} &= \$0.80 + \$0.08 = \$0.88 \\
   \text{RAROC}_{\text{adjusted}} &= \frac{\$0.88}{\$4.00} = 22\%
   \end{aligned}
   $$
   Just as our algebraic identity promised, adding the risk-free capital credit lifts RAROC by exactly the risk-free rate ($20\% + 2\% = 22\%$) without changing anything about the riskiness of the loans themselves. $\blacksquare$

Now watch what happens when we compare that safe `AA`-rated bank against a `BBB`-rated bank lending into a riskier segment that pays a fatter spread. Intuition check before you calculate: *does higher expected loss automatically produce a lower RAROC?*

> [!example] Example: RAROC Calculation for a BBB-Rated Bank
> A BBB-rated bank lends into a region with average annual expected losses of $1.5\%$ of outstanding loans. Its one-year $99.8\%$ VaR (matching its BBB solvency target) is $6\%$ of outstanding loans. The spread between the cost of funds and the interest charged is $3.0\%$, and administrative costs are $0.5\%$ of the amount loaned.
> 1. Calculate the baseline RAROC per $\$100$ loaned.
> 2. Calculate the adjusted RAROC assuming a risk-free rate of $2.5\%$ earned on economic capital.

**Solution:**
Again converting every input to dollars per $\$100$ of outstanding loan principal:

1. **Baseline RAROC:**
   We subtract expected loss from the one-year $99.8\%$ VaR to find economic capital, then peel expected loss and administrative costs off the $\$3.00$ spread:
   $$
   \begin{aligned}
   \text{Economic Capital} &= 6.0\% - 1.5\% = 4.5\% \quad (\$4.50 \text{ per } \$100) \\
   \text{Expected Contribution} &= 3.0\% - 1.5\% = 1.5\% \quad (\$1.50 \text{ per } \$100) \\
   \text{Expected Profit} &= \$1.50 - \$0.50 = \$1.00 \text{ per } \$100 \\
   \text{RAROC} &= \frac{\$1.00}{\$4.50} \approx 22.2\%
   \end{aligned}
   $$

2. **Adjusted RAROC with $r_f = 2.5\%$:**
   Investing the $\$4.50$ capital reserve at $2.5\%$ adds $2.5\% \times \$4.50 = \$0.1125$ to the numerator:
   $$
   \begin{aligned}
   \text{Interest on Economic Capital} &= 2.5\% \times \$4.50 = \$0.1125 \\
   \text{Adjusted Numerator} &= \$1.00 + \$0.1125 = \$1.1125 \\
   \text{RAROC}_{\text{adjusted}} &= \frac{\$1.1125}{\$4.50} \approx 24.7\%
   \end{aligned}
   $$
   Again, $22.2\% + 2.5\% = 24.7\%$ matches the shift identity exactly.

Notice the surprising lesson hidden in this comparison: even though this `BBB`-rated portfolio suffers higher expected losses ($1.5\%$ vs. $1.0\%$) and consumes *more* economic capital ($\$4.50$ vs. $\$4.00$) than the `AA` bank's portfolio, its wider credit spread ($3.0\%$ vs. $2.5\%$) and leaner administrative overhead ($0.5\%$ vs. $0.7\%$) lift the numerator proportionally faster than the denominator—producing a slightly *higher* baseline RAROC ($22.2\%$ vs. $20.0\%$). Good risk management does not mean avoiding risk; it means getting paid generously enough per unit of risk you carry. $\blacksquare$

### Advantages Over Traditional Metrics and Common Misconceptions

Before RAROC became the gold standard for internal credit performance evaluation, bankers and investors relied on three classic profitability ratios—each still widely quoted in financial news, yet each structurally flawed for lending decisions. **Return on Equity (ROE)** divides a bank's accounting net income by its backward-looking *book equity*; because book equity does not automatically expand when a desk takes on hidden, lopsided tail risks, two managers can post the same $15\%$ ROE while one holds safe government-backed loans and the other sits on a ticking recession time bomb. **Net Interest Margin (NIM)** divides net interest income (interest earned minus interest paid on funding) by total earning assets (loans and interest-bearing investments); it is basically a raw revenue markup that ignores *both* predictable defaults and the capital cushion underneath. Finally, borrowed from stock-market portfolio theory, the **Sharpe Ratio** divides excess return (return above the risk-free rate) by return standard deviation $\sigma$. That works reasonably well when gains and losses look like a symmetric bell curve, because upside volatility and downside volatility mirror each other. A loan portfolio, however, is starkly *asymmetric*: your upside is strictly capped at collecting the promised interest and principal, whereas your downside drops sharply toward zero if waves of borrowers default. Penalizing upside variance and ignoring elongated downside skew misses the exact hazard banks fear.

Putting all three beside RAROC shows precisely what RAROC fixes:

| Performance Metric | What It Measures | Key Limitation for Credit Risk | How RAROC Improves on It |
| :--- | :--- | :--- | :--- |
| **Return on Equity (ROE)** | Net income divided by accounting book equity | Relies on book equity rather than risk-based capital; ignores asymmetric tail exposure | Replaces book equity with internal economic capital sized to extreme tail risk |
| **Net Interest Margin (NIM)** | Net interest income divided by earning assets | Ignores both expected credit losses and capital consumption entirely | Deducts expected losses and operating costs, then normalizes by economic capital |
| **Sharpe Ratio** | Excess return divided by return standard deviation | Treats upside volatility and downside volatility symmetrically | Focuses explicitly on asymmetric downside tail loss via Value at Risk ($\text{VaR}_\alpha$) |

Even experienced analysts sometimes trip over two persistent myths when interpreting RAROC, both worth dispelling cleanly right now:

> [!warning] Two Common Misconceptions About RAROC
> 1. **"Higher risk automatically lowers RAROC."** Not necessarily. While higher risk stretches the economic capital denominator wider, charging a sufficiently wide credit spread can expand expected profit in the numerator even faster—maintaining or even lifting RAROC (exactly as our `BBB` vs. `AA` comparison demonstrated).
> 2. **"Economic capital is the same as regulatory risk-weighted assets (RWA)."** False. Under Basel supervision, **risk-weighted assets (RWA)** are calculated by multiplying each loan's exposure by a statutory risk-weight percentage dictated by regulators to enforce a uniform legal capital floor. Economic capital, by contrast, is the bank's *internal* statistical risk estimate calibrated to its own portfolio loss distribution and chosen solvency confidence level.

## Linking Pricing with Risk and Capital

### The Foundational Rule of Risk-Based Loan Pricing

So far we have used RAROC to grade a portfolio *given* its interest rate. Now flip the equation around to the front lines of commercial banking, where a relationship manager wants to quote a discounted interest rate to win a prestigious corporate client. On a naive accounting spreadsheet, the discounted deal still looks profitable: say it earns a $2.5\%$ spread ($250\text{ bps}$) above the bank's cost of funds and costs $0.5\%$ ($50\text{ bps}$) to administer, leaving an appealing $2.0\%$ apparent operating margin. Yet if that loan carries predictable annual defaults *and* forces the bank to lock up $\$5$ of economic capital for every $\$100$ lent, that $2.0\%$ headline margin says nothing about whether the bank is charging enough to protect and reward its shareholders.

Risk-based loan pricing solves this problem through one crisp division of labor between the **interest rate** and **equity capital**:

> [!note] Core Principle of Risk-Based Pricing
> **Expected losses are priced into the spread; unexpected losses are capitalized.**
> Because expected loss is the predictable average cost of defaults over time, borrowers must pay for it directly through the interest spread (which funds loan loss provisions). Economic capital is reserved *exclusively* for unpredictable, catastrophic tail deviations beyond expected loss—which is precisely why economic capital is defined as $\text{VaR}_\alpha - \text{EL}$ rather than full $\text{VaR}_\alpha$.

*(Notice what would go wrong if a bank set economic capital equal to the full $\text{VaR}_\alpha$ while also deducting $\text{EL}$ from the spread: it would double-count expected losses, forcing borrowers to fund routine defaults through annual interest and simultaneously locking up expensive shareholder equity to cover those exact same already-funded defaults!)*

Tracing the complete loan pricing engine shows how the contractual rate quoted to a borrower feeds step by step into RAROC:

$$
\begin{aligned}
\text{Spread} &= \text{Interest Rate Charged} - \text{Cost of Funds} \\
\text{Expected Profit} &= \text{Spread} - \text{Expected Loss} - \text{Administrative Costs} \\
\text{RAROC} &= \frac{\text{Expected Profit}}{\text{Economic Capital}} = \frac{\text{Spread} - \text{EL} - \text{Admin Costs}}{\text{VaR}_\alpha - \text{EL}}
\end{aligned}
$$

Equivalently, if you require $\text{RAROC} \ge h$ (where $h$ is the bank's hurdle rate, or cost of equity) and rearrange the last line for the **Interest Rate Charged**, you see the exact four-layer recipe of a risk-based loan rate:

$$
\text{Interest Rate Charged} \ge \underbrace{\text{Cost of Funds}}_{\text{pay depositors \& debt}} + \underbrace{\text{Admin Costs}}_{\text{pay bank overhead}} + \underbrace{\text{EL}}_{\text{fund routine defaults}} + \underbrace{h \times (\text{VaR}_\alpha - \text{EL})}_{\text{capital charge for shareholders}}
$$

Every single basis point charged to a borrower has a specific economic job! To watch a healthy pricing decision run through this engine, suppose a bank quotes a corporate borrower $6.5\%$ annual interest while its own cost of funds is $4.0\%$, earning a $2.5\%$ spread. Deducting a $1.0\%$ expected loss leaves a $1.5\%$ expected contribution, and deducting $0.4\%$ in administrative costs leaves $1.1\%$ in expected net profit. If the portfolio's one-year $99.97\%$ VaR is $5.0\%$, then economic capital is $5.0\% - 1.0\% = 4.0\%$, yielding:

$$
\text{RAROC} = \frac{1.1\%}{4.0\%} = 27.5\%
$$

Compare that to an institutional hurdle rate of $h = 21\%$: the loan clears the threshold comfortably ($27.5\% > 21\%$), generating genuine economic value. *(Cross-checking with our four-layer rate recipe: the minimum break-even rate is $4.0\% + 0.4\% + 1.0\% + 0.21 \times 4.0\% = 6.24\%$. Charging $6.50\%$ builds in an extra $0.26\%$, or $26\text{ bps}$, of pure surplus above shareholders' required return!)* Conversely, any loan whose RAROC falls *below* the hurdle rate—say $19\%$ when shareholders demand $21\%$—*destroys* shareholder value even though its expected accounting profit is strictly positive.

### Testing a Priced Loan Against a Hurdle Rate

What should a lending committee actually *do* when its pricing engine flashes red and flags a proposed deal below the hurdle rate? Rejecting the client outright is not the only lever available. Let us work through the full set of managerial responses in a concrete example.

> [!example] Example: Testing a Priced Loan Against a Hurdle Rate
> A bank quotes a rate to a corporate borrower that generates an expected profit of $\$0.95$ per $\$100$ loaned against $\$5.00$ of required economic capital. The bank's hurdle rate for this business line is $21\%$. Evaluate whether the loan is adequately priced and identify the practical management options available to the bank.

**Solution:**
First, we plug the expected profit and required economic capital straight into the RAROC ratio:

$$
\text{RAROC} = \frac{\text{Expected Profit}}{\text{Economic Capital}} = \frac{\$0.95}{\$5.00} = 19\%
$$

Comparing $19\%$ against the $21\%$ hurdle rate reveals a $2$ percentage-point ($200\text{ bps}$) shortfall ($19\% < 21\%$). Even though the loan is expected to make a positive $\$0.95$ per $\$100$ lent, it falls short of compensating shareholders for risking $\$5.00$ of capital (shareholders require $0.21 \times \$5.00 = \$1.05$ per $\$100$, so the loan leaves $\$0.10$ per $\$100$ on the table).

To repair or respond to this shortfall, management has three practical levers:
1. **Reprice upward (lift the numerator):** Increase the quoted interest spread—or add upfront structuring/commitment fees—to push expected profit per $\$100$ from $\$0.95$ up to at least $0.21 \times \$5.00 = \$1.05$ (an increase of $10\text{ bps}$ in net expected return), clearing the $21\%$ hurdle. *(As we will see in Section 13.3, though, the bank must watch whether raising the rate drives the borrower into a competitor's arms!)*
2. **Mitigate risk (shrink the denominator—and $\text{EL}$):** Restructure the loan contract rather than the price by demanding stronger **collateral** (pledged physical or financial assets the bank can seize and sell if the borrower defaults), third-party **guarantees** (a legal promise by a stronger parent firm or guarantor to repay if the borrower fails), or tighter **covenants** (binding contractual rules—such as capping the borrower's total debt—that let the bank step in early before distress worsens). All three reduce $LGD$ and extreme tail exposure, compressing the $\$5.00$ economic capital denominator (here, trimming economic capital from $\$5.00$ to $\$0.95 / 0.21 \approx \$4.52$ would restore a $21\%$ RAROC at the very same $\$0.95$ profit!).
3. **Decline or justify strategically:** Walk away and preserve capital for better deals—or approve the sub-hurdle loan *only* if documented strategic revenues from the broader client relationship, such as profitable **ancillary cross-sell** business (fee-generating services like cash management, payroll processing, trade finance, or foreign-exchange hedging that consume little extra capital), more than offset the shortfall at the total-relationship level. $\blacksquare$

### Why Capital Allocation Directly Affects Pricing and RAROC

So far, every example has evaluated a loan or division using its **standalone economic capital**—the buffer it would need if it operated as a tiny, completely independent single-product bank. Real universal banks, however, house many business lines under one roof: retail mortgages, corporate lending, derivatives trading, asset management, and more. Because credit downturns, trading losses, and operational mishaps across different divisions do not all hit their worst-case extremes on the exact same day (they are imperfectly correlated), the bank's true **diversified enterprise economic capital** is normally **strictly smaller than the sum of its units' standalone economic capitals**. *(Just like combining two imperfectly correlated random variables in probability gives a smaller standard deviation than adding their individual standard deviations: $\sqrt{\sigma_1^2 + \sigma_2^2 + 2\rho\sigma_1\sigma_2} < \sigma_1 + \sigma_2$ whenever $\rho < 1$.)*

That diversification discount is great news for the bank as a whole—it frees up real capital—but headquarters must still slice that smaller diversified total back up and assign a piece to every division so each division has a denominator for its RAROC. Broadly, banks choose between two allocation philosophies (whose exact math and governance trade-offs we will unpack in Section 13.2):

- **Simple Proportional Allocation:** Shrinks every unit's standalone economic capital by the exact same enterprise-wide discount factor, assigning capital strictly in proportion to standalone risk. It is simple, transparent, and easy to explain, though it treats all units as equally good diversifiers.
- **Incremental (Component) Allocation:** Assigns capital according to each unit's marginal or incremental impact on *total* enterprise economic capital—shrinking the charge for units whose risks behave independently of (or cushion) the rest of the bank, and charging more to units whose bad days strike at the exact same moment the whole bank is already bleeding.

Let us inspect a classic two-unit comparison from Hull to see how sharply the allocation rule alone—without changing a single loan, interest rate, or borrower—reshapes allocated capital, reported RAROC, and competitive pricing power.

> [!example] Example: Comparing Proportional vs. Incremental Capital Allocation (Two Business Units)
> A bank has two business units with standalone economic capitals of $100$ (Unit 1) and $153.7$ (Unit 2). Because their risks are imperfectly correlated, the bank's properly aggregated diversified enterprise economic capital is $203.2$.
> 1. Compute the capital allocated to each unit under simple proportional allocation.
> 2. Contrast these figures with the component (incremental) allocation results of approximately $68.2$ for Unit 1 and $135.3$ for Unit 2, and explain the strategic implication for RAROC and pricing.

**Solution:**
1. **Simple Proportional Allocation:**
   First, we add the standalone economic capitals: $100 + 153.7 = 253.7$. Diversification across the two units saves the bank $253.7 - 203.2 = 50.5$ units of capital, meaning total required capital is only $203.2 / 253.7 \approx 80.09\%$ of the standalone sum. Applying this same uniform discount factor to each division:
   $$
   \begin{aligned}
   \text{Allocated EC}_1^{\text{prop}} &= \frac{100}{253.7} \times 203.2 \approx 80.1 \\
   \text{Allocated EC}_2^{\text{prop}} &= \frac{153.7}{253.7} \times 203.2 \approx 123.1
   \end{aligned}
   $$
   Checking our work, $80.1 + 123.1 = 203.2$, so the entire enterprise capital pool is accounted for.

2. **Comparison with Incremental Allocation and Pricing Impact:**
   Under component (incremental) allocation, Unit 1 is assigned approximately $68.2$ (a drop of $11.9$ compared to $80.1$) while Unit 2 is assigned approximately $135.3$ (a jump of $12.2$ compared to $123.1$; note that $68.2 + 135.3 = 203.5$ differs from $203.2$ by $0.3$ solely due to rounding in the source's component approximation). Why the dramatic swing? Unit 1 is the bank's stronger diversifier—its losses are less tightly aligned with the combined enterprise's worst-case shocks—so incremental allocation rewards it with a bigger slice of the diversification savings. Unit 2 dominates total enterprise risk (both because it is larger and because its tail events drive the combined bank's tail), so incremental allocation places more capital directly on its shoulders.

   Now trace what happens when those numbers drop into the **denominator of RAROC**. Suppose Unit 1 earns $\$12$ in expected profit: its RAROC jumps from $\$12 / 80.1 \approx 15.0\%$ under proportional allocation to $\$12 / 68.2 \approx 17.6\%$ under incremental allocation—without Unit 1 rewriting a single contract! That lower internal capital charge lets Unit 1 quote tighter, more competitive interest rates and win healthy, diversifying business. Meanwhile, Unit 2 sees its reported RAROC *fall* for the exact same revenues and costs, forcing it either to charge wider spreads or to trim concentrated exposures in order to keep clearing the hurdle rate. $\blacksquare$

> [!summary] Key Takeaway: One Connected Framework
> Loan pricing, capital allocation, and RAROC measurement are not three isolated exercises—they are interlocking gears of a single framework. Pricing must cover expected losses and deliver sufficient expected profit to earn a satisfactory RAROC on allocated economic capital; that allocated capital, in turn, depends on how a unit's risk interacts with every other unit in the bank.

Notice the exact black box we left sitting at the center of that example: *where did the standalone numbers $100$ and $153.7$, the diversified total $203.2$, and the incremental splits come from?* Opening that black box is the mission of Section 13.2.

---

# 13.2 Economic Capital Framework

In Section 13.1, we plugged economic capital directly into the denominator of RAROC as if headquarters simply handed us the number on a sticky note. Now we open the hood and walk through the full engineering blueprint: *how does a bank actually define, calibrate, model, aggregate, and allocate economic capital across trading desks, loan books, and back-office operations?*

## Definition and Purpose of Economic Capital

### Economic Capital vs. Regulatory Capital

Picture a bank lending $\$100\text{ million}$ to mid-sized businesses. Based on years of default history, it expects an average annual credit loss of $1\%$ ($\$1\text{ million}$). As we saw in Section 13.1, that predictable baseline drip—**expected loss**—is not really a "risk" in the sense of a surprise; it is a routine cost of doing business, priced directly into borrowers' interest spreads and parked in loan loss provisions. During a severe recession, however, losses do not politely stop at $1\%$; correlated business failures might drive annual losses up to $5\%$ ($\$5\text{ million}$). Once the $\$1\text{ million}$ expected-loss provision is wiped out, the bank faces a sudden $\$4\text{ million}$ **unexpected loss** hole. A bank cannot survive by frantically charging borrowers extra interest *during* a once-in-a-century crash—doing so would either bankrupt healthy borrowers or send them fleeing to rivals. Instead, it must already hold a dedicated equity cushion sized to absorb that $\$4\text{ million}$ tail shock without defaulting on its depositors.

Government supervisors enforce mandatory minimum cushions through international frameworks such as the **Basel Accords** to stop individual bank failures from snowballing into systemic crises. Yet **regulatory capital** relies heavily on standardized, one-size-fits-all statutory formulas that treat very different banks alike—often overlooking a particular bank's unique underwriting quality, geographic or industry concentration, or internal risk appetite. Relying strictly on regulatory minimums creates two blind spots: the bank may *underprice* genuinely concentrated portfolios where statutory charges are too lenient, or hold *inadequate* real-world reserves against exotic tail events. Nor can managers simply use **book (accounting) equity**—total assets minus total liabilities on the historical financial ledger—because accounting entries record past transactions rather than forward-looking statistical loss distributions. Putting the three capital concepts side by side clarifies the distinct question each one answers:

| Capital Lens | Core Question Answered | How It Is Determined | Primary Audience |
| :--- | :--- | :--- | :--- |
| **Book (Accounting) Equity** | What is left over for owners on the historical balance sheet? | Recorded accounting assets minus liabilities | Accountants & financial-statement readers |
| **Regulatory Capital (RC)** | What is the legal minimum safety floor the bank must hold? | Standardized or regulator-approved statutory formulas (e.g., Basel) | Banking supervisors safeguarding system stability |
| **Economic Capital (EC)** | What loss buffer does this bank *actually* need given its own risks? | Internal statistical estimate from the institution's loss distribution | Senior management, risk committees & pricing desks |

Formally, internal **economic capital** translates that third lens into a single quantile-based formula:

> [!abstract] Definition: Economic Capital
> **Economic capital** (sometimes called *risk capital*) is a financial institution's own internal quantitative estimate of the capital it needs to absorb unexpected losses over a specified time horizon (typically one year) at a chosen confidence level $\alpha$:
> $$
> \text{Economic Capital} = \text{VaR}_\alpha - \text{Expected Loss}
> $$
> where $\text{VaR}_\alpha$ is the $\alpha$-percentile (or $\alpha$-quantile) of the one-year loss probability distribution, and $\text{Expected Loss}$ is the distribution's mean.

Think geometrically of a probability density curve plotting total one-year dollar losses from left to right. The mean sits at $\text{Expected Loss}$, already paid for by annual spreads; $\text{VaR}_\alpha$ sits far out in the right tail so that area $\alpha$ lies to its left and only a tiny sliver $1 - \alpha$ spills past it to the right. Economic capital is literally the horizontal distance between the mean and that extreme right-tail wall.

### Confidence Level and Target Credit Rating

That raises an immediate design question: *how does a bank's board pick $\alpha$?* Is $99\%$ safe enough, or $99.9\%$, or $99.97\%$? Rather than pulling a threshold out of thin air, senior management anchors $\alpha$ directly to the bank's **desired external credit rating** from rating agencies. By definition, $\alpha$ is the probability that the bank's one-year losses stay *inside* its combined expected-loss and economic-capital buffer; equivalently, its complement $1 - \alpha$ is the bank's implied one-year probability of default (insolvency). Matching $1 - \alpha$ to historical agency default rates yields concrete targets:

- **AA Target Rating:** Corresponds to a one-year default probability of roughly $0.03\%$ ($3$ in $10{,}000$ years), requiring a confidence level as high as $\alpha = 99.97\%$.
- **BBB Target Rating:** Corresponds to a one-year default probability of roughly $0.2\%$ ($20$ in $10{,}000$ years), requiring a lower confidence level of $\alpha = 99.8\%$.

Because credit and operational loss distributions stretch far out into a **heavy right tail**, moving from $99.8\%$ to $99.97\%$ does *not* nudge required capital upward gently—the relationship between target rating and economic capital is starkly **non-linear**. Squeezing insolvency odds from $20$-in-$10{,}000$ down to $3$-in-$10{,}000$ walks way down a flattening tail curve where tiny probability increments span huge dollar distances.

Selecting a target rating is therefore a high-stakes strategic trade-off at the board level, not a dry quant setting. Targeting **`AA`** creates a fortress balance sheet and lowers the bank's **wholesale borrowing costs** (the interest rates it must pay when issuing bonds or borrowing large sums from pension funds, asset managers, and other banks), because institutional lenders feel virtually certain of repayment—yet it traps vast amounts of expensive shareholder equity in defensive reserves. Targeting **`BBB`** releases huge chunks of that equity to fund profitable loan growth or **share buybacks** (repurchasing the bank's own shares from the stock market to return excess cash to investors)—for example, dropping required reserves from $\$87\text{ million}$ down to $\$54.4\text{ million}$ in the lecture vignette—yet leaves the institution much more exposed to catastrophic tail shocks.

Let us verify just how dramatic that jump can be on the exact same loan book.

> [!example] Example: Economic Capital for Two Target Credit Ratings
> A bank is deciding between targeting a AA credit rating ($\alpha = 99.97\%$) or a BBB credit rating ($\alpha = 99.8\%$) for the exact same underlying loan portfolio. Historical and modelled data for this portfolio show an expected annual loss of $1.2\%$ of loans, a one-year $99.97\%$ VaR of $5.5\%$, and a one-year $99.8\%$ VaR of $3.8\%$. Calculate the economic capital required under each target rating and quantify the relative capital difference.

**Solution:**
We apply $\text{Economic Capital} = \text{VaR}_\alpha - \text{EL}$ using each rating's corresponding one-year quantile:

$$
\begin{aligned}
\text{EC}_{\text{AA}} &= 5.5\% - 1.2\% = 4.3\% \quad (\$4.30 \text{ per } \$100 \text{ loaned}) \\
\text{EC}_{\text{BBB}} &= 3.8\% - 1.2\% = 2.6\% \quad (\$2.60 \text{ per } \$100 \text{ loaned})
\end{aligned}
$$

Stepping the target rating down from `AA` to `BBB` shrinks required economic capital by $4.3\% - 2.6\% = 1.7\text{ percentage points}$ ($170\text{ bps}$). Relative to the `AA` requirement, that is a capital cut of:

$$
\frac{1.7\%}{4.3\%} \approx 39.5\%
$$

Nearly $40\%$ of the required equity cushion vanishes even though not a single borrower, loan contract, or default probability changed! That is why choosing $\alpha$ (the target credit rating) is one of the most consequential executive choices in banking. $\blacksquare$

### Top-Down vs. Bottom-Up Measurement Approaches

Once the board picks a one-year horizon and a target confidence level $\alpha$, how do risk modellers actually build the loss distribution for a sprawling global bank? Broadly, two structural paradigms exist:

1. **Top-Down Approach:** Treats the entire bank as a single giant balance sheet, estimates the aggregate volatility of its total assets directly, and calculates the probability that total asset value drops below total liabilities over the next year. Its classic theoretical anchor is **Merton's structural model** (introduced in our earlier structural credit-risk week), which models a firm's equity as a *call option* on its underlying assets with the face value of debt acting as the strike barrier: if assets finish above liabilities, shareholders repay lenders and pocket the surplus; if assets slip below liabilities, the firm defaults. While conceptually sleek, a top-down model treats the bank as a black box—it cannot tell the CEO how much risk came from the auto-loan unit versus the foreign-exchange desk, so it cannot power unit-level RAROC or loan pricing.
2. **Bottom-Up Approach:** Used overwhelmingly in real-world banking practice. Instead of starting from the rooftop, risk managers build separate one-year loss probability distributions from the ground up for each individual risk category (credit, market, operational, and—where assessed—business risk) and each business unit. They then stitch those standalone distributions together into one enterprise-wide loss distribution using correlation matrices or **copulas** (multivariate statistical functions that link separate marginal distributions together—letting each keep its own unique skewness and tail thickness—while specifying how strongly their extreme losses strike at the same time).

To see the bottom-up workflow in action, imagine a three-division bank whose standalone economic capitals are $\$200\text{ million}$ for corporate lending, $\$150\text{ million}$ for the trading desk, and $\$100\text{ million}$ for retail banking. Simply stacking them on top of each other totals $\$450\text{ million}$. Because corporate recessions, market crashes, and retail losses do not all hit their worst-case extremes simultaneously, combining those three distributions through a copula correlation matrix trims total enterprise economic capital down to $\$380\text{ million}$—freeing $\$70\text{ million}$ in diversification efficiency. Once capital is mapped to each unit, senior management grades performance via RAROC: if corporate lending generates $\$50\text{ million}$ on $\$200\text{ million}$ ($25\%$ RAROC) while retail banking generates $\$35\text{ million}$ on $\$100\text{ million}$ ($35\%$ RAROC), retail banking proves decisively more capital-efficient even though its raw profit is smaller.

### Categorizing Bank Risks: Regulatory vs. Economic Scope

In executing a bottom-up build, banks first draw a sharp boundary around *which* types of risk go into the inventory—because regulators and internal risk committees do not draw that boundary in the exact same place:

- **Credit Risk, Market Risk, and Operational Risk:** All three attract **mandatory regulatory capital** charges under Basel *and* sit at the core of internal economic capital models. **Credit risk** captures losses from borrowers or counterparties failing to meet contractual obligations; **market risk** captures losses from adverse moves in traded prices (interest rates, exchange rates, equities, commodities, or spreads); and **operational risk** captures losses from inadequate or failed internal processes, people, systems, or external events. Crucially, notice a subtle regulatory taxonomy rule: Basel defines **operational risk** to *include* **model risk** (losses stemming from flawed, miscalibrated, or misused quantitative models) and **legal risk** (fines, settlements, lawsuits, and unenforceable contracts), while explicitly *excluding* strategic and reputational risk.
- **Business Risk:** Captures exactly those two excluded hazards—losses arising from poor **strategic decisions** (for instance, misreading a market shift, launching an unprofitable product line, or seeing revenue slump while fixed overhead stays stubbornly high) and **reputational risk** (clients withdrawing deposits or abandoning the bank after a public scandal). Regulators do *not* mandate regulatory capital for business risk, though many sophisticated banks still allocate internal economic capital against it so their solvency picture has no glaring blind spots.

### The Dual Governance Purpose of Economic Capital

Stepping back from the definitions, why do major banks spend tens of millions of dollars maintaining these internal models when Basel already mandates regulatory capital? Because economic capital fulfills two interlocking governance missions:

1. **Disciplining Risk-Taking:** Acting as the bank's internal currency for risk, economic capital enforces hard capital budgets across trading, commercial, and retail divisions. When conditional stress tests reveal that a unit has breached its assigned budget, managers cannot simply shrug and keep writing deals; they must actively shrink exposure, execute portfolio **hedges** (offsetting financial positions, such as derivatives or credit protection, designed to gain value if the underlying portfolio falls), or petition senior committees for formal approval of extra capital.
2. **Benchmarking Performance & Capital Adequacy:** Sitting inside the denominator of RAROC, economic capital translates completely different risk exposures onto a common yardstick, elevating risk management from passive box-ticking regulatory compliance into active strategic capital allocation. Furthermore, comparing internal economic capital against mandatory regulatory capital acts as a vital sanity check: whenever *internal* economic capital rises *above* the regulatory floor, risk committees know the statutory rule is underestimating real danger—prompting them to justify the gap, reprice the underlying exposures, or hold additional capital buffers to protect long-term solvency.

## Loss Distribution Modelling

### Standardizing Distinct Risk Profiles

Now let us descend one level deeper into the bottom-up engine and look at the shapes of the individual risk curves. Inside a single universal bank sit three radically different loss-generating machines: traded bonds and currencies whose market prices jitter smoothly up and down every second; commercial loans that quietly collect regular interest for years until a recession sets off a wave of correlated defaults; and back-office payment pipelines and IT servers that hum along almost loss-free for a decade until one massive fraud or cyberattack erupts. Clearly, slapping a single generic Gaussian bell curve onto all three would be statistically indefensible.

Instead, banks engineer **separate loss distributions** customized to the physics of market, credit, operational, and (when included) business risk. To make sure those separate distributions can later be combined cleanly—never mixing apples with oranges, or daily swings with annual crises—every single model is standardized onto two shared coordinates: a **common one-year time horizon** and a **common confidence level $\alpha$** (all the way up to $99.97\%$ for a `AA`-targeted bank).

### Market Risk Economic Capital

Start with the trading desk, where **market risk** arises from continuous daily price moves across liquid, actively traded securities. Each evening, traders calculate the desk's **P&L** (*profit and loss*)—the day's dollar gain or loss from revaluing every open position at closing market prices. Because positions change quickly and daily observations are abundant, banks usually estimate market risk on a **one-day horizon** first.

How do we stretch a one-day trading distribution out to our standardized one-year horizon? A financial calendar contains roughly $252$ business (trading) days once weekends and market holidays are removed. If daily gains and losses are assumed to be **independent and identically distributed (i.i.d.)**, then adding $252$ independent daily random variables sums their *variances* ($\text{Var}_{\text{1yr}} = 252\,\sigma_{\text{daily}}^2$), so taking the square root scales the standard deviation by the **square root of time**:

$$
\sigma_{\text{1yr}} = \sigma_{\text{daily}} \times \sqrt{252}
$$

Here, $\sigma_{\text{daily}}$ is the standard deviation of the desk's one-day P&L and $\sigma_{\text{1yr}}$ is the implied standard deviation of its annual P&L. Moreover, under the **Central Limit Theorem (CLT)**, summing $252$ i.i.d. daily fluctuations pushes the aggregated annual loss distribution close to a smooth normal bell curve. Empirically, market risk loss distributions really are **symmetrical around zero** (big upward price moves occur roughly as often as big downward moves), though real financial markets exhibit slightly fatter tails than a pure Gaussian because of occasional crashes and volatility jumps; a **Student's $t$-distribution with $11$ degrees of freedom** ($df = 11$) fits empirical market-risk loss data notably well.

Let us practice scaling a trading desk's daily risk up to a one-year market economic capital figure.

> [!example] Example: Scaling Daily Volatility to One-Year Market Risk Economic Capital
> A trading desk's daily P&L exhibits a standard deviation of $\$5\text{ million}$. Assuming daily gains and losses are independent and identically distributed over $252$ business days per year and follow an approximately normal annual distribution, calculate the desk's one-year $99.8\%$ VaR (where the normal quantile is $z_{0.998} = 2.88$).

**Solution:**
First, we convert the one-day volatility into a one-year standard deviation using the square-root-of-time rule:

$$
\sigma_{\text{1yr}} = \$5\text{ million} \times \sqrt{252} \approx \$79.37\text{ million} \quad (\text{or } \approx \$79.35\text{ million using } \sqrt{252} \approx 15.87)
$$

*(Notice a quick intuition check: scaling across $252$ days does **not** multiply risk by $252$—that would happen only if the desk lost money in perfect lockstep every single trading day of the year! Because independent up-days and down-days partially cancel, volatility grows by only $\sqrt{252} \approx 15.87\times$.)*

Next, multiplying the annual standard deviation by the standard normal $99.8\%$ quantile $z_{0.998} = 2.88$ puts us at the one-year $99.8\%$ loss threshold:

$$
\text{VaR}_{99.8\%} = 2.88 \times \sqrt{252} \times \$5\text{ million} \approx \$228.6\text{ million}
$$

*(Checking with the rounded factor gives $2.88 \times \$79.37\text{ million} \approx \$228.6\text{ million}$.)* Because a trading desk's expected mean loss is approximately zero, subtracting $\text{EL} \approx 0$ leaves this entire $\$228.6\text{ million}$ as the desk's one-year market risk economic capital at the $99.8\%$ confidence level. $\blacksquare$

### Credit Risk Economic Capital

Move across the hallway from the trading floor to the bank's *banking book*—the portfolio of commercial and retail loans originated to be held on the balance sheet—and the loss curve morphs completely. Unlike symmetrical daily stock or currency moves, credit portfolios are governed by **default clustering**: in ordinary economic years almost every borrower repays on time, keeping losses tightly huddled near the mean, but when a recession strikes, shared macroeconomic pressures pull dozens or hundreds of borrowers into default together. That asymmetry produces a markedly **right-skewed** loss distribution with a long tail of severe losses.

Recalling Week 12, two flagship industry engines dominate credit risk economic capital modelling:

- **CreditMetrics:** A mark-to-market migration framework that captures credit losses arising from **both credit rating downgrades (credit migration) and outright defaults** across counterparties—recognizing that a loan downgraded from `A` to `BB` loses economic value immediately even before the borrower misses a payment.
- **CreditRisk+:** An actuarial insurance-style framework anchored in the **Poisson distribution** that ignores interim rating downgrades and models losses strictly from **default frequencies only** (analogous to counting how many insured houses catch fire in a year).

Because pairwise and macro-driven default correlation strips away the independence assumption that made closed-form CLT scaling so clean for market risk, banks rarely have a neat textbook formula for the entire credit loss curve. Instead, they lean on **Monte Carlo simulation**—generating tens or hundreds of thousands of synthetic economic years to map the empirical loss distribution directly. For example, simulating $1{,}000$ commercial loans of $\$300{,}000$ exposure each (a $\$300\text{ million}$ loan book) with a $1\%$ annual default probability across $100{,}000$ simulated years explicitly reproduces correlated recessionary default waves, yielding an empirical $99.97\%$ VaR of $\$93\text{ million}$ against a modest expected loss of just $\$3\text{ million}$ (here reflecting full exposure loss per default, $1{,}000 \times \$300{,}000 \times 1\% = \$3\text{ million}$).

Beyond choosing an engine, credit modellers face a fundamental philosophy choice over how sensitively default probabilities react to the business cycle (mirroring the TTC vs. PIT distinction from earlier weeks):

- **Unconditional (Through-the-Cycle) Model:** Feeds in long-run average default probabilities averaged across booms and busts alike. This keeps baseline capital requirements calm and predictable over time (for instance, $\text{EL} = \$3\text{ million}$ and $99.97\%$ tail capital $= \$93\text{ million}$ in the illustration above).
- **Conditional (Point-in-Time) Model:** Dynamically updates expected and unexpected losses to reflect *today's* macroeconomic environment—such as widening market credit spreads and rising unemployment. Under severe economic stress, if default probabilities double from $1\%$ to $2\%$, the entire loss distribution lurches sharply to the right, lifting the $99.97\%$ economic capital requirement from $\$93\text{ million}$ to $\$133\text{ million}$. *(Lecture note: this illustration reports the total $99.97\%$ tail-loss/VaR figures—$\$93\text{ million}$ and $\$133\text{ million}$—directly as tail/economic capital shorthand rather than subtracting expected loss, which would give $\$90\text{ million}$ of excess-over-EL capital in the baseline case.)*

### Operational and Business Risk Economic Capital

Walk one more step into the bank's internal machinery—payment settlement, cybersecurity, branch staff, trading controls, and legal compliance—and the loss shape becomes *even more* extreme. **Operational risk** arises from failed processes, human error, cyberattacks, system outages, internal or external fraud, and legal or compliance breaches. On almost any normal Tuesday, nothing catastrophic happens: maybe a clerk mistypes a wire transfer or an ATM goes offline briefly, costing pennies relative to bank equity. Once in a blue moon, however, a rogue trader blows up billions, a ransomware attack paralyzes payments, or a regulator slaps down a mega-fine.

Under Basel's **Advanced Measurement Approach (AMA)**, banks enjoy substantial flexibility to build internal operational risk models that blend three ingredients: the bank's own internal historical loss database, forward-looking **scenario analysis** (structured "what-if" workshops estimating rare catastrophes the bank has not suffered yet), and **Extreme Value Theory (EVT)**—the branch of probability dedicated specifically to fitting the extreme right tail beyond the bulk of routine data. Because AMA already lets banks tailor the model closely to their internal risk reality, institutions frequently use the **exact same calculation** for both operational economic capital and regulatory capital. Even so, operational risk quantification remains a younger, still-evolving craft that mixes hard statistics with heavy doses of expert judgment.

To feel just how violently a single outlier hijacks an operational loss profile, consider a $10$-year internal loss record: nine peaceful years incur tiny routine losses averaging $\$1\text{ million}$ each, and then year ten gets slammed by one $\$200\text{ million}$ fraud disaster. That solitary year blasts the $10$-year average up from $\$1\text{ million}$ to $(9 \times \$1\text{M} + \$200\text{M}) / 10 = \$20.9\text{ million}$, explodes dispersion (a standard deviation cited around $\$67\text{ million}$ in the lecture illustration), pushes kurtosis to around $12$, and forces an operational capital allocation of $\$150\text{ million}$—a catastrophe that a thin-tailed normal bell curve fit to the nine quiet years would declare virtually impossible (happening less than once in the lifetime of the universe!).

**Business risk** (strategic missteps and reputational damage) is even trickier to pin down with loss frequencies and severities, because major strategy flops or brand crises rarely produce neat repeatable datasets. As a result, internal economic capital estimates for business risk remain largely subjective.

### Characterizing Loss Distributions by Statistical Moments

For an analytically minded reader, the fastest way to contrast these three risk worlds is through their **statistical moments**: the **second moment** (standard deviation, capturing typical day-to-day dispersion around the mean), the **third moment** (skewness, capturing asymmetry—positive skewness signals an elongated right tail of painful losses), and the **fourth moment** (kurtosis, capturing tail heaviness and outlier proneness). *(Quick notation check for Python/statistics users: throughout this table, **kurtosis** means **raw kurtosis**, where a standard normal distribution equals $3$—not Fisher *excess* kurtosis $[\text{kurtosis} - 3]$, where a normal equals $0$.)*

| Risk Type | Distribution Shape & Fit | Standard Deviation (2nd Moment) | Skewness (3rd Moment) | Kurtosis (4th Moment) | Primary Modelling Approach |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Market Risk** | Symmetrical; roughly normal (fits Student's $t$ with $df = 11$) | **High** (continuous daily price swings) | **Close to zero** ($\approx 0$, balanced gains/losses) | **Low** ($\approx 3$) | $1$-day model scaled by $\sqrt{252}$ (CLT) |
| **Credit Risk** | Moderately right-skewed (default clustering) | **Moderate** | **Moderate positive** ($\approx 1.5$) | **Moderate** ($\approx 5$) | CreditMetrics, CreditRisk+, Monte Carlo simulation |
| **Operational Risk** | Steep near zero with an extreme, elongated right tail | **Low** (routine losses tightly near zero) | **High / Extreme positive** ($\approx 3.0$) | **High / Extreme** ($> 12$) | AMA, historical losses + scenario analysis + EVT |

Notice the striking contrast as you scan down the table: as you move from market risk to credit risk to operational risk, *routine day-to-day dispersion* actually falls, yet *skewness and kurtosis skyrocket*! Most of the danger migrates out of everyday wiggle and hides silently inside the extreme right tail. Let us test how that statistical fingerprint looks inside a bank's real historical ledger.

> [!example] Example: Comparing Loss Distribution Shapes Across 10 Years of Internal Data
> A bank reviews ten years of internal loss history across its market, credit, and operational risk books. Describe the empirical pattern expected for each risk type and explain why a single generic normal model fails across all three.

**Solution:**
Scanning a decade of annual P&L and loss records across the three silos reveals three unmistakable visual signatures:
- **Market risk:** Annual gains and losses fluctuate fairly symmetrically around a small positive or negative average—some good years, some bad years of comparable magnitude—reflecting continuous two-sided price movements in liquid traded instruments.
- **Credit risk:** Most years display modest, predictable credit losses clustered near the expected-loss baseline, punctuated by roughly two out of the ten years where losses jump to several times the normal level as an economic slowdown triggers correlated default clustering.
- **Operational risk:** Nine of the ten years sit tightly compressed near zero with minor, routine glitches, while a single anomalous year erupts into a towering, isolated loss spike caused by a major event (such as a massive fraud, cyber breach, or prolonged system outage).

Because credit losses are markedly right-skewed and operational losses are both fiercely right-skewed and extraordinarily heavy-tailed (kurtosis $> 12$ vs. $3$ for a Gaussian), forcing a symmetrical, thin-tailed normal bell curve onto them wildly underestimates extreme high quantiles like $\text{VaR}_{99.97\%}$. The bank would walk straight into a crisis holding dangerously thin economic capital. $\blacksquare$

### Relative Importance and Cross-Risk Interactions

Naturally, not every bank carries those three risks in equal proportions—the dominant risk tracks the business model. **Credit risk** towers over commercial lending, retail lending, and derivatives portfolios; **market risk** takes center stage on trading floors and in certain investment banking activities (like underwriting securities temporarily held on the bank's balance sheet); and **operational risk**—propelled by cyber threats, hefty regulatory fines, legal disputes, and compliance failures—is now widely viewed by industry observers as the single most consequential risk facing modern financial institutions. Operational risk has also always been paramount in **asset management**, where the firm invests *clients'* money rather than its own: if stock markets drop, clients absorb the market loss directly, whereas negligence, fraud, or a mandate breach triggers devastating investor lawsuits against the firm's own capital.

Equally important—and setting up the aggregation puzzle right ahead—is that these risk buckets do **not** sit inside hermetically sealed silos. Treating them as statistically independent overlooks powerful real-world feedback loops that ignite during crises:

- **Credit and Market Risk (Derivatives & Wrong-Way Risk):** Recall from our derivatives counterparty-risk week that a derivative contract swings between positive and negative value as market prices shift. If a counterparty goes bankrupt, the bank loses money *only* when market moves have pushed the contract into positive value to the bank (leaving an unpaid replacement cost). Worse still, **wrong-way risk** strikes when a counterparty's probability of default rises *precisely* as the bank's positive exposure on the contract swells—for example, if a bank buys protection against falling currency or commodity prices from a counterparty whose own solvency collapses during that exact crash.
- **Liquidity and Market Risk:** When panic grips markets, **market illiquidity** sets in—willing buyers disappear. A bank or fund trying to unload large positions in a hurry must slash prices sharply just to find a buyer (a *fire sale*), driving market prices even lower and forcing further margin calls and sales. This vicious downward spiral was famously exposed by the collapse of **Long-Term Capital Management (LTCM)**, a massive, heavily leveraged hedge fund whose losses snowballed catastrophically once market liquidity dried up.
- **Operational and Market Risk:** Unauthorized ("rogue") trading and unmonitored execution errors rarely get caught while the market drifts in the trader's favor—everyone celebrates the mysterious "genius" profits. The control breach stays buried precisely while profitable, only exploding into staggering market losses the moment prices reverse.

## Capital Aggregation and Allocation Across Business Units

### The Enterprise Aggregation Problem and Diversification Benefit

Suppose our modelling teams have delivered polished, standardized one-year standalone loss distributions—and standalone economic capitals $\text{EC}_1, \text{EC}_2, \dots, \text{EC}_n$—for market, credit, operational, and business risk across every division. Now comes the moment of truth: *how do we collapse all of those standalone numbers into one single **enterprise-wide economic capital** figure $\text{EC}_{\text{total}}$?*

The naive temptation is to grab a calculator and add them up: $\text{EC}_1 + \text{EC}_2 + \dots + \text{EC}_n$. Why does that overcharge the bank? Because despite the crisis interactions we just warned about, different risk types and business lines still do **not** move in rigid $100\%$ lockstep—a sharp dip on the bond-trading desk does not automatically coincide with peak mortgage defaults *and* a once-a-decade wire-fraud event on the very same timeline. That imperfect correlation trims the extreme tail of the *combined* enterprise loss distribution relative to stacking every division's worst-case day end to end. The gap between the simple sum of standalone capitals and the true combined enterprise capital—$\sum_i \text{EC}_i - \text{EC}_{\text{total}}$—is the **diversification benefit**.

Assuming risks are non-negatively correlated (the standard baseline across banking divisions, since two units rarely act as exact mirrors of each other at the enterprise level), total economic capital sits pinned between two crisp theoretical guardrails:

- **Upper Bound (Perfect Correlation, $\rho = 1$):** Every division's worst-case shock hits at the exact same instant, yielding zero diversification benefit: $\text{EC}_{\text{total}} = \sum_i \text{EC}_i$.
- **Lower Bound (Complete Independence, $\rho = 0$):** Under quadratic aggregation, standalone risks combine orthogonally like perpendicular vectors via Pythagoras's theorem: $\text{EC}_{\text{total}} = \sqrt{\sum_i \text{EC}_i^2}$. *(Mathematically, negative correlation $\rho < 0$ could pull total capital even lower, though that rarely characterizes broad enterprise risk buckets.)*

Quick intuition check: for two independent units each holding $\$100\text{ million}$ in standalone economic capital, perfect correlation demands $\$100\text{M} + \$100\text{M} = \$200\text{ million}$, whereas independence demands only $\sqrt{100^2 + 100^2} \approx \$141.4\text{ million}$—a $\$58.6\text{ million}$ diversification cushion! In reality, pairwise correlations sit strictly between $0$ and $1$, and institutions choose among four main methods to estimate where $\text{EC}_{\text{total}}$ lands between those two bounds.

### Four Enterprise Capital Aggregation Methods

1. **Simple Summation Approach:**
   Adds every standalone economic capital straight together ($\sum_i \text{EC}_i$), implicitly assuming perfect correlation ($\rho = 1$) across every risk category and division. This is the exact rule the **Basel Committee** mandates for statutory regulatory capital (summing credit, market, and operational capital charges directly with zero cross-risk offset). Its appeal is obvious—complete transparency and effortless auditability—yet its conservatism is brutal: landmark empirical research by **Rosenberg and Schuermann** estimates that simple summation **overstates** true required bank capital by roughly **$40\%$**, pressuring banks to carry huge piles of idle, expensive equity.

2. **Normal Distribution Approach:**
   Moves to the opposite extreme of parametric optimism. It assumes every standalone loss distribution follows a normal bell curve, estimates each risk's standard deviation $\sigma_i$ and the pairwise correlation matrix $\rho_{ij}$ (with $\rho_{ii} = 1$), and computes the aggregate portfolio standard deviation using the standard multivariate variance formula:
   $$
   \sigma_p = \sqrt{\sum_i \sum_j \rho_{ij} \sigma_i \sigma_j}
   $$
   Here, the double sum runs over all pairs of risk types or business units $(i, j)$, where $\sigma_i$ and $\sigma_j$ are their standalone one-year loss standard deviations and $\rho_{ij}$ is their linear correlation coefficient. It then scales $\sigma_p$ by the matching normal quantile to read off unexpected loss (for example, $3.09\,\sigma_p$ for $99.9\%$ VaR excess above expected loss). Although this neatly captures *linear* diversification, pretending every risk is Gaussian erases the positive skewness and towering kurtosis of credit and operational risk! Strikingly, **Rosenberg and Schuermann** find that the normal approach misses by almost the exact same magnitude in the *dangerous* direction—**understating** true required capital by roughly **$40\%$**.

3. **Copula Approach:**
   Gives us the gold-standard statistical solution that avoids both $40\%$ blunders. Each standalone loss distribution $L_i$ is first mapped onto a standardized reference distribution (such as a standard normal) on a **percentile-to-percentile basis**—familiar in data science as applying the *probability integral transform* $u_i = F_i(L_i)$ to convert losses into uniform percentiles in $[0, 1]$, then mapping those percentiles into standard coordinates. Next, a **copula function** imposes a chosen dependence (correlation) structure directly on those transformed variables, and losses are simulated and mapped back to each risk's original scale. Copulas preserve every risk's exact marginal skewness and kurtosis while modelling joint tail dependence rigorously; their sole drawback is heavy computational and calibration complexity across hundreds of sub-portfolios.

4. **The Hybrid Approach:**
   Bridges the gap between the simplicity of the variance formula and the tail honesty of a copula—and is widely favored in day-to-day banking practice. Rather than feeding *standard deviations* ($\sigma_i$) into the quadratic correlation matrix (which strips away tail shape), the hybrid approach plugs the **standalone economic capital figures** ($\text{EC}_i$, already computed from each risk's *true* skewed, fat-tailed distribution at quantile $\alpha$!) straight into the quadratic form.

> [!theorem] Hybrid Aggregation Formula
> $$
> \text{EC}_{\text{total}} = \sqrt{\sum_i \sum_j \rho_{ij} \, \text{EC}_i \, \text{EC}_j}
> $$
> This formula is **exact** when the underlying loss distributions are normal and provides an approximation that **preserves non-normal tail heaviness** when they are skewed or fat-tailed. Research shows the hybrid approach delivers answers remarkably close to full multidimensional copula models while remaining computationally efficient.

Let us verify why this theorem works so gracefully. Here, $\text{EC}_i$ and $\text{EC}_j$ denote the standalone economic capitals of risk types or business units $i$ and $j$ (each already measured at the common confidence level $\alpha$), and $\rho_{ij}$ is the correlation coefficient between them (with $\rho_{ii} = 1$). When losses are jointly normal, $\text{EC}_i = z_\alpha \sigma_i$, so the constant $z_\alpha$ factors straight out of the square root and recovers $z_\alpha \sigma_p$ identically. When losses are credit-skewed or operational-fat-tailed, each $\text{EC}_i$ is *much* larger than $z_\alpha \sigma_i$, so feeding $\text{EC}_i$ directly keeps that fat-tailed stretching inside the sum while still applying a realistic cross-unit diversification discount via $\rho_{ij}$.

Real numbers make the contrast across methods jump off the page. In the lecture's three-unit bank whose standalone economic capitals sum to $\$260\text{ million}$, rigid simple summation locks in the full $\$260\text{ million}$, the overly optimistic normal approach slashes capital down to $\$200\text{ million}$, and the hybrid model settles at a balanced $\$203.2\text{ million}$. Likewise, remember the mysterious $203.2$ diversified total from Hull's two-unit example back in Section 13.1? Taking standalone capitals of $100$ and $153.7$ (summing to $253.7$) and running them through hybrid aggregation yields that exact enterprise economic capital of $203.2$—unlocking a diversification benefit of $50.5$!

### Real-World Case Study: Deutsche Bank's Economic Capital (2013)

Lest all of this feel like an abstract textbook architecture, major global banks have published their exact bottom-up economic capital waterfalls inside their audited annual reports. At year-end **2013**, **Deutsche Bank** reported the following enterprise breakdown:

| Risk Category / Component | Reported Amount ($€$ Millions) | Notes |
| :--- | :---: | :--- |
| **Credit Risk** | $€12{,}013$ | Standalone credit economic capital |
| **Market Risk** | $€12{,}738$ | Standalone market economic capital |
| **Operational Risk** | $€5{,}253$ | Standalone operational economic capital |
| *Subtotal (Before Diversification)* | *$€30{,}004$* | *Simple sum of the three regulatory risk types* |
| **Diversification Benefit** | $-€4{,}515$ | Cross-risk correlation savings across credit, market, and operational risk |
| **Business Risk** | $+€1{,}682$ | Assumed to have **no** diversification benefit |
| **Total Economic Capital** | **$€27{,}171$ ($\approx €27.2\text{ billion}$)** | Compared against actual Core Tier $1$ capital of **$\approx €38.5\text{ billion}$** |

Two engineering details in Deutsche Bank's disclosure are worth highlighting. First, credit, market, and operational risk add up to $€30{,}004\text{ million}$ on a standalone basis, and cross-risk diversification trims $€4{,}515\text{ million}$ (roughly $15\%$ of the subtotal) before reaching $€25{,}489\text{ million}$. Second, **business risk** ($€1{,}682\text{ million}$) is tacked on *outside* the diversification pool with **zero** correlation discount—a prudent choice recognizing that strategic failures or reputational crises tend to hit *right alongside* major financial losses rather than offsetting them, bringing total economic capital to $€27{,}171\text{ million}$ ($\approx €27.2\text{ billion}$).

Finally, how did Deutsche Bank check overall capital adequacy? It placed that internal $€27.2\text{ billion}$ risk need beside its actual **Core Tier $1$ capital** of roughly **$€38.5\text{ billion}$**—Core Tier $1$ being the purest, highest-quality layer of real equity on a bank's balance sheet (primarily common shares and accumulated retained profits) that can immediately absorb losses without any obligation to repay investors. Because actual Core Tier $1$ capital ($€38.5\text{ billion}$) exceeded internal economic capital ($€27.2\text{ billion}$) by roughly $€11.3\text{ billion}$, the disclosure signaled that the bank held a comfortable solvency buffer relative to its own internal risk assessment.

### Allocating Diversified Capital Back to Business Units

Computing $\text{EC}_{\text{total}}$ solves the survival check for the *whole bank*, but it leaves one politically explosive internal question open: *how should headquarters slice $\text{EC}_{\text{total}}$—and the precious diversification savings inside it—back down to individual business units?* Because every division's allocated slice lands straight in the denominator of its RAROC (recall Section 13.1), this mathematical formula directly decides whose performance looks heroic, whose loan desk gets to offer cheaper rates, who receives fresh investment budgets, and how executive bonus pools get split.

Let us formalize the two competing allocation methods we previewed earlier:

1. **Simple Proportional Allocation:**
   Divides $\text{EC}_{\text{total}}$ in exact proportion to each division's standalone economic capital:
   $$
   \text{EC}_i^{\text{prop}} = \frac{\text{EC}_i^{\text{standalone}}}{\sum_k \text{EC}_k^{\text{standalone}}} \times \text{EC}_{\text{total}}
   $$
   Here, $\text{EC}_i^{\text{standalone}}$ is unit $i$'s risk buffer measured in isolation, the denominator $\sum_k \text{EC}_k^{\text{standalone}}$ is the undiversified sum across all $k$ units, and the ratio $\text{EC}_{\text{total}} / \sum_k \text{EC}_k^{\text{standalone}}$ is the uniform diversification discount handed equally to everyone. While crystal-clear and easy to defend in a boardroom, proportional allocation suffers a serious incentive flaw: it credits every unit with the *exact same* percentage diversification discount per dollar of standalone risk. A unit that genuinely zig-zags opposite to the rest of the bank gets under-rewarded, while a unit locked tightly to the bank's biggest concentrated bet gets unfairly subsidized!

2. **Incremental / Component Allocation (Grounded in Euler's Theorem):**
   Fixes that misaligned incentive by charging each division according to its **marginal contribution** to *total* enterprise risk. Practically, headquarters measures each unit's discrete **incremental impact** using a "with-and-without" experiment—calculating enterprise economic capital with the whole bank intact, then recalculating it after removing unit $i$ completely:
   $$
   \Delta \text{EC}_i = \text{EC}_{\text{total}} - \text{EC}_{\text{total} \setminus \{i\}}
   $$
   Here, $\text{EC}_{\text{total} \setminus \{i\}}$ is the diversified economic capital of the remaining portfolio excluding unit $i$. Theoretically, this idea is anchored in **Euler's theorem** for positively homogeneous functions of degree $1$ (risk measures where doubling every unit's position sizes exactly doubles total capital): exact infinitesimal component allocation assigns unit $i$ the amount $w_i \frac{\partial \text{EC}_{\text{total}}}{\partial w_i}$, and Euler's theorem guarantees those partial-derivative slices sum *identically* to $\text{EC}_{\text{total}}$ with zero leftover. When banks swap tiny calculus perturbations for full discrete unit removals ($\Delta \text{EC}_i$), however, the raw drops $\sum_k \Delta \text{EC}_k$ almost always sum to *less* than $\text{EC}_{\text{total}}$—because dropping one unit at a time treats *every* unit as the "marginal last unit" enjoying the maximum diversification cushion of all its siblings! To close that shortfall so $100\%$ of enterprise capital is allocated, banks rescale the discrete impacts proportionally:
   $$
   \text{EC}_i^{\text{inc}} = \frac{\Delta \text{EC}_i}{\sum_k \Delta \text{EC}_k} \times \text{EC}_{\text{total}}
   $$
   A division tightly correlated with the rest of the bank causes a huge drop $\Delta \text{EC}_i$ when removed, so it carries a *heavier* capital charge (lowering its RAROC); a low-correlation diversifying division causes only a tiny drop $\Delta \text{EC}_i$ when removed, so it receives a *lighter* capital charge (lifting its RAROC). Self-interested division heads trying to boost their own RAROC are automatically nudged to diversify the entire bank.

Let us trace every single calculation on a full three-division bank and watch Unit 2's reported RAROC transform before our eyes.

> [!example] Example: Allocating Diversified Capital Across Three Business Units
> A bank consists of three business units with standalone economic capitals of $\$80\text{ million}$ (Unit 1), $\$120\text{ million}$ (Unit 2), and $\$60\text{ million}$ (Unit 3). After accounting for imperfect correlation across divisions, the bank's actual diversified enterprise economic capital is $\$180\text{ million}$.
> 1. Calculate the diversification benefit and the simple proportional capital allocation for each unit.
> 2. Suppose removing each unit individually reduces enterprise economic capital by $\$40\text{ million}$ (Unit 1), $\$90\text{ million}$ (Unit 2), and $\$20\text{ million}$ (Unit 3). Calculate the scaled incremental capital allocation for each unit.
> 3. If Unit 2 generates $\$10\text{ million}$ in annual expected profit, compare its reported RAROC under both allocation methods.

**Solution:**
1. **Diversification Benefit and Simple Proportional Allocation:**
   Adding the three standalone figures yields an undiversified total of $\$80\text{M} + \$120\text{M} + \$60\text{M} = \$260\text{ million}$. Because imperfect correlation brings actual enterprise economic capital down to $\$180\text{ million}$, the bank captures a **diversification benefit** of $\$260\text{M} - \$180\text{M} = \$80\text{ million}$—saving roughly $31\%$ of its standalone total ($80 / 260 \approx 30.8\%$). Equivalently, the uniform diversification ratio is $\$180\text{M} / \$260\text{M} \approx 69.23\%$, meaning every division pays about $69.23$ cents of capital for each dollar of standalone risk:
   $$
   \begin{aligned}
   \text{Unit 1} &= \frac{80}{260} \times \$180\text{M} \approx \$55.4\text{ million} \\
   \text{Unit 2} &= \frac{120}{260} \times \$180\text{M} \approx \$83.1\text{ million} \\
   \text{Unit 3} &= \frac{60}{260} \times \$180\text{M} \approx \$41.5\text{ million}
   \end{aligned}
   $$
   Summing our checks: $\$55.4\text{M} + \$83.1\text{M} + \$41.5\text{M} = \$180.0\text{ million}$, fully allocating the bank's risk buffer.

2. **Scaled Incremental Allocation:**
   Now inspect the "with-and-without" removal drops: $\Delta \text{EC}_1 = \$40\text{M}$, $\Delta \text{EC}_2 = \$90\text{M}$, and $\Delta \text{EC}_3 = \$20\text{M}$. Notice right away that even though Unit 3's standalone risk is half of Unit 2's ($\$60\text{M}$ vs. $\$120\text{M}$), removing Unit 3 saves less than a *quarter* as much enterprise capital ($\$20\text{M}$ vs. $\$90\text{M}$)—telling us Unit 3 is an exceptional diversifier while Unit 2 moves closely with the rest of the bank.

   Summing the raw discrete impacts gives $\$40\text{M} + \$90\text{M} + \$20\text{M} = \$150\text{ million}$, which falls $\$30\text{ million}$ short of the $\$180\text{ million}$ enterprise requirement (just as expected for discrete removals). Rescaling each unit's share upward by $180 / 150 = 1.2$ so the full $\$180\text{ million}$ is assigned:
   $$
   \begin{aligned}
   \text{Unit 1} &= \frac{40}{150} \times \$180\text{M} = \$48.0\text{ million} \\
   \text{Unit 2} &= \frac{90}{150} \times \$180\text{M} = \$108.0\text{ million} \\
   \text{Unit 3} &= \frac{20}{150} \times \$180\text{M} = \$24.0\text{ million}
   \end{aligned}
   $$
   Check the sum: $\$48.0\text{M} + \$108.0\text{M} + \$24.0\text{M} = \$180.0\text{ million}$. Look at the dramatic reshuffling: Unit 2 absorbs $\$24.9\text{ million}$ *more* capital under incremental allocation ($\$108.0\text{M}$ vs. $\$83.1\text{M}$), while the two diversifying divisions—Unit 1 (down $\$7.4\text{M}$) and especially Unit 3 (down $\$17.5\text{M}$)—are rewarded with far lighter charges.

3. **Impact on Unit 2's Reported RAROC:**
   Keeping Unit 2's annual expected profit fixed at $\$10\text{ million}$ and swapping only the denominator:
   $$
   \begin{aligned}
   \text{RAROC}_2^{\text{prop}} &= \frac{\$10\text{M}}{\$83.1\text{M}} \approx 12.0\% \\
   \text{RAROC}_2^{\text{inc}} &= \frac{\$10\text{M}}{\$108.0\text{M}} \approx 9.3\%
   \end{aligned}
   $$
   Without a single operational change inside Unit 2, replacing proportional allocation with incremental allocation slices its reported RAROC by $2.7\text{ percentage points}$ ($270\text{ bps}$). For instance, if the bank's hurdle rate were $10\%$, Unit 2 would flip overnight from looking like a value creator ($12.0\% > 10\%$) to revealing itself as a value destroyer ($9.3\% < 10\%$) once its lack of diversification is priced honestly! $\blacksquare$

### Misconceptions and the Eight-Step Implementation Framework

Before rolling an enterprise capital model out of the quant lab and onto the executive floor, risk managers must guard against four persistent analyst misconceptions:

> [!warning] Four Common Misconceptions in Capital Allocation
> 1. **Total capital is *not* the simple sum of individual risks**—adding standalone buffers straight up ignores cross-risk diversification completely.
> 2. **Allocation is *not* purely a mechanical math exercise**—it is a strategic governance choice balancing transparency and boardroom simplicity (proportional) against sharper enterprise incentive alignment (incremental).
> 3. **High standalone capital does *not* guarantee high allocated capital**—if a division's losses show low correlation with the rest of the bank, incremental allocation will reward that diversification with a dramatically smaller capital charge.
> 4. **Normal aggregation is *not* superior to simple summation**—assuming normality dangerously understates fat-tailed losses (by $\approx 40\%$), which can be even riskier for bank solvency than simple summation's conservatism (overstating them by $\approx 40\%$).

Putting all of Section 13.2 into durable corporate practice requires an end-to-end **eight-step implementation framework**:
1. Measure standalone economic capital for each risk type and business unit (on a harmonized one-year horizon and target confidence level $\alpha$).
2. Select an appropriate aggregation model (such as a copula or hybrid model) that captures both correlation and non-normal tail heaviness.
3. Compute enterprise-wide diversified economic capital.
4. Choose between proportional and incremental allocation based on the institution's governance objectives.
5. Allocate diversified capital back to individual units and compute unit-level RAROC.
6. Link RAROC directly to strategic expansion budgets and executive compensation/bonus pools so incentives actually bite.
7. Audit correlation assumptions continuously as economic and market regimes shift.
8. Stress-test capital allocations under severe market dislocations—because during systemic crises, correlations often spike sharply upward, shrinking diversification benefits right when the bank needs its equity cushion most.

With both the RAROC pricing engine (Section 13.1) and the economic capital framework (Section 13.2) firmly in place, our theory tells us a neat rule: whenever a loan's RAROC falls below the hurdle rate, raise its interest spread! Yet in the live commercial marketplace, there is one stubborn player who has not spoken yet—*the borrower*. Let us jump into the Week 13 applied lab to watch what happens when borrowers push back.

---

# 13.3 Applied Lab: RAROC-Based Decisions with Borrower Repricing Acceptance

In Section 13.1, our RAROC pricing rule delivered a crisp textbook verdict: whenever a loan falls below the hurdle rate, raise its interest spread (option $1$) until expected profit covers shareholders' cost of equity. On a static spreadsheet, that works effortlessly—every extra basis point flows straight to the bottom line. In the real commercial marketplace, however, borrowers are *not* passive price-takers; demand for loans responds to price (**price elasticity**), turning every proposed rate hike into an **accept-reject trade-off**. When a bank attempts **repricing** (increasing the interest rate on an existing loan at renewal or rate-reset), an unhappy borrower can simply **reject** the new quote, **refinance** (pay off the bank using a cheaper loan from a rival lender), or walk away altogether (**attrition**).

Even subtler is the danger of **adverse selection**: if a bank slams every underpriced account with a blanket rate hike, the *safest*, highest-credit-quality borrowers—the ones rival banks are eager to poach with low rates—are the very first to reject and leave, whereas riskier borrowers who cannot qualify elsewhere reluctantly accept the steeper price. A repricing campaign that gleams on paper can therefore *destroy* shareholder value in reality through both lost business and a weaker surviving portfolio. The Week 13 Experiential Learning lab (`Lab_RAROC_RepricingAcceptance.ipynb`) tackles the behavioral accept-reject reality head-on by wiring a **supervised behavioral classification model** directly into a **loan-level RAROC decision engine**.

## Lab Setup, Data, and Loan-Level RAROC Mechanics

The lab works with `loan_level_repricing_decisions.csv`, a behavioral dataset covering **$1{,}500$ loans** across four familiar lending segments: **SME** (small and medium-sized enterprises), **Retail Mortgage** (home loans secured by residential property), **Retail Unsecured** (uncollateralized household borrowing, such as personal loans), and **Corporate Large** (loans to major corporations). Historically, the portfolio experienced an overall repricing acceptance rate of **$71.0\%$**—meaning that nearly three in every ten borrowers ($29.0\%$) declined the bank's proposed rate increase and walked away.

Each loan record bundles two distinct families of columns—one capturing classical credit risk and economics, and the other capturing customer stickiness and outside competition:

- **Credit & Pricing Inputs:** Exposure ($EAD$, the dollar balance at risk if the borrower defaults), one-year probability of default (`pd_1y`), loss given default (`lgd`, the fraction of exposure unrecovered upon default), regulatory risk weight (`risk_weight`, the Basel statutory multiplier scaling raw exposure into risk-weighted exposure—lower for safe collateralized mortgages, higher for riskier unsecured loans), current pricing spread (`pricing_spread_pct`, the percentage markup currently earned above funding cost), and funding cost (`funding_cost_pct`, the bank's borrowing cost in percent).
- **Behavioral & Relationship Features:** Length of the customer's relationship with the bank (`relationship_years`), cross-product depth (`num_products_held`, counting how many distinct products—such as deposits, cards, checking accounts, or insurance—the client holds with the bank), spread gap versus competitors (`competitor_rate_gap_pct`, measuring how much pricier the bank already is relative to rival offers), the proposed rate increase (`proposed_spread_increase_pct`), and the historical binary outcome (`accepted_repricing_flag`, coded $1$ if the borrower accepted the hike and $0$ if they rejected it).

To map every loan onto a consistent bank-wide profitability yardstick, the institution applies three fixed portfolio-level parameters:

- **Capital Multiplier:** $1.06$, applied on top of the standard **$8\%$ Basel minimum capital ratio** (combining to $0.08 \times 1.06 = 0.0848$, or $8.48\%$ of risk-weighted exposure, used here as a tractable loan-level proxy for economic capital).
- **Hurdle Rate (Cost of Equity):** $14.0\%$, representing the minimum annual risk-adjusted return shareholders demand.
- **Operating Cost:** $1.2\%$ of loan exposure, capturing day-to-day underwriting, servicing, IT, and administrative overhead.

Given any candidate percentage spread $s$, the lab evaluates loan-level RAROC through a clean seven-line accounting pipeline:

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

Let us translate each line quickly. First, **Risk-Weighted Exposure ($\text{RWE}$)** converts raw dollar principal into Basel risk-weighted terms, and multiplying by $0.08 \times 1.06$ sets the loan's required capital buffer **$\text{EC}$**. Second, **$\text{EL}$** computes routine annual expected credit loss via the standard credit-risk identity from earlier weeks. Third, **$\text{Revenue}$** bills the borrower the total interest rate ($\text{Funding Cost}\% + s$), while **$\text{Funding Cost}$** pays the bank's depositors and debt lenders—notice that inside **Risk-Adjusted Income ($\text{RAI}$)**, $\text{Revenue} - \text{Funding Cost}$ collapses algebraically to $\text{Exposure} \times (s / 100)$, leaving the pure spread dollars minus operating expenses and expected loss. Finally, dividing $\text{RAI}$ by $\text{EC}$ (and multiplying by $100\%$) expresses the loan's annual percentage return on allocated capital.

As a quick numeric intuition check, picture a hypothetical $\$100{,}000$ SME loan with $\text{Risk Weight} = 1.0$ (so $\text{RWE} = \$100{,}000$ and $\text{EC} = \$8{,}480$), $\text{PD}_{1\text{y}} = 1\%$, $\text{LGD} = 40\%$ ($\text{EL} = \$400$), operating cost of $\$1{,}200$, and a $5.0\%$ funding cost. At a current spread of $s = 2.0\%$ (a $7.0\%$ borrower rate), gross revenue is $\$7{,}000$, funding cost is $\$5{,}000$, and $\text{RAI} = \$7{,}000 - \$5{,}000 - \$1{,}200 - \$400 = \$400$, yielding $\text{RAROC}(2.0\%) = \$400 / \$8{,}480 \approx 4.7\%$—far below the $14.0\%$ hurdle. Hiking the spread by $1.0$ percentage point ($100\text{ bps}$) to $s = 3.0\%$ boosts $\text{RAI}$ to $\$1{,}400$ and lifts $\text{RAROC}(3.0\%)$ to $\$1{,}400 / \$8{,}480 \approx 16.5\%$, clearing the hurdle *provided the borrower actually stays*.

In the lab, running this exact function twice for every single loan produces its **current RAROC** (evaluated at $s = \text{pricing\_spread\_pct}$) and its **repriced RAROC** (evaluated at $s = \text{pricing\_spread\_pct} + \text{proposed\_spread\_increase\_pct}$).

## Predicting Repricing Acceptance with Logistic Regression

Of course, the bank collects that boosted **repriced RAROC** *only if* the borrower agrees to the new rate. To estimate each customer's individual acceptance probability $\hat{p}_{\text{accept}}$, the lab divides the $1{,}500$ loans into a **stratified $70\% / 30\%$ train-test split** (`random_state=131`)—preserving the $71.0\%$ historical acceptance ratio in both partitions—and fits a **logistic regression** model predicting `accepted_repricing_flag` from the four relationship and competitive features. Evaluated on the unseen $30\%$ test set, the classifier achieves a strong **ROC-AUC of $0.7994$**, meaning that when handed one randomly drawn accepter and one randomly drawn defector, the model correctly ranks the accepter as more likely to stay roughly $80\%$ of the time.

Just as reassuring as the ranking accuracy is that every single estimated log-odds coefficient points in the exact direction economic theory predicts:

| Behavioral Feature | Logistic Coefficient | Behavioral Interpretation |
| :--- | :---: | :--- |
| `relationship_years` | $+0.089$ | Longer client tenure increases switching friction and loyalty, modestly raising acceptance probability |
| `num_products_held` | $+0.603$ | Deeper multi-product relationships create strong stickiness, substantially boosting acceptance |
| `competitor_rate_gap_pct` | $-0.798$ | A wider rate gap relative to competitors makes refinancing elsewhere more attractive, sharply reducing acceptance |
| `proposed_spread_increase_pct` | $-0.788$ | Larger proposed rate hikes provoke stronger borrower pushback, sharply lowering acceptance |

Exponentiating those log-odds slopes ($\exp(\beta)$) gives crisp managerial intuition, holding the other features fixed. Each extra year of tenure raises the *odds* of accepting a rate hike by roughly $9\%$ ($e^{0.089} \approx 1.09$). Even more strikingly, each additional product bundled with the bank lifts acceptance odds by *over $80\%$* ($e^{0.603} \approx 1.83$)—moving a lone loan is easy, whereas migrating a loan alongside payroll accounts, credit cards, and cash-management services is a logistical headache. Conversely, pricing power evaporates fast under competition: adding $1$ percentage point to either the competitor rate gap ($e^{-0.798} \approx 0.45$) or the proposed spread hike ($e^{-0.788} \approx 0.45$) cuts acceptance odds by *more than half*. Notice how `competitor_rate_gap_pct` also hints directly at **adverse selection**: prime, low-risk borrowers attract the cheapest rival offers, giving them the widest positive competitor rate gap and making them the most likely to walk out the door when repriced.

## Acceptance-Weighted Expected RAROC and Policy Comparison

With both the accounting payoffs and a calibrated behavioral probability $\hat{p}_{\text{accept}}$ in hand, deciding whether to reprice any individual loan becomes a simple two-branch expected-value problem. When the bank sends a repricing offer to a borrower:
- With probability **$\hat{p}_{\text{accept}}$**, the borrower accepts and stays on the book, earning the bank $\text{RAROC}_{\text{repriced}}$.
- With probability **$1 - \hat{p}_{\text{accept}}$**, the borrower declines and exits, leaving the bank with a post-attrition **runoff** return $\text{RAROC}_{\text{runoff}}$. *(In banking, **runoff** refers to a loan balance winding down and vanishing off the balance sheet as borrowers prepay, refinance elsewhere, or let facilities expire without renewal. As a conservative baseline simplification, the lab sets $\text{RAROC}_{\text{runoff}} = 0.0\%$, assuming a lost loan generates roughly zero ongoing risk-adjusted income.)*

Weighting each branch by its predicted probability defines the loan's realistic expected outcome:

> [!abstract] Definition: Acceptance-Weighted Expected RAROC
> $$
> \mathbb{E}[\text{RAROC}_{\text{reprice}}] = \hat{p}_{\text{accept}} \cdot \text{RAROC}_{\text{repriced}} + (1 - \hat{p}_{\text{accept}}) \cdot \text{RAROC}_{\text{runoff}}
> $$
> where $\hat{p}_{\text{accept}} \in [0, 1]$ is the logistic regression's predicted probability that the borrower accepts the rate hike, $\text{RAROC}_{\text{repriced}}$ is the loan's RAROC at the proposed higher spread, and $\text{RAROC}_{\text{runoff}}$ is the baseline return earned if the borrower rejects the hike and departs.

Armed with this formula, the lab filters down to the **$356$ loans currently earning less than the $14.0\%$ hurdle rate** and puts two competing management policies head to head:

1. **Naive Policy:** Reprice every single below-hurdle loan blindly, pretending $\hat{p}_{\text{accept}} = 100\%$ (zero borrower attrition).
2. **Acceptance-Aware Policy:** Reprice a below-hurdle loan *only if* doing so delivers a strictly positive expected RAROC gain compared to leaving the borrower alone at their current rate:
   $$
   \text{Realistic Policy Gain} = \mathbb{E}[\text{RAROC}_{\text{reprice}}] - \text{RAROC}_{\text{current}} > 0
   $$
   If the inequality fails, keep the loan untouched at its existing spread rather than provoking a value-destroying exit.

Running both policies across the $356$ sub-hurdle loans reveals just how severely a naive spreadsheet exaggerates the payoff from hiking rates:

| Portfolio Metric ($356$ Below-Hurdle Loans) | Value | Strategic Meaning |
| :--- | :---: | :--- |
| **Average Current RAROC** | $-5.6\%$ | Deeply value-destructive on average at current pricing |
| **Average Repriced RAROC (Naive, Ignoring Attrition)** | $+15.7\%$ | Appears on paper to clear the $14.0\%$ hurdle rate |
| **Average Acceptance-Weighted Expected RAROC** | $+10.2\%$ | Drops $5.5$ points once attrition is priced in; still below hurdle |
| **Naive Policy: Loans Repriced** | $356$ ($100.0\%$) | Reprices every sub-hurdle loan indiscriminately |
| **Acceptance-Aware Policy: Loans Repriced** | $350$ ($98.3\%$) | Leaves $6$ loans untouched where repricing destroys expected value |
| **Average Naive RAROC Gain (Ignoring Acceptance Risk)** | $+21.4\text{ pts}$ | Paper gain assuming zero borrower defection |
| **Average Realistic RAROC Gain (All $356$ Loans)** | $+15.8\text{ pts}$ | $5.6\text{ pts}$ lower than naive—quantifying attrition value leakage |
| **Average Realistic Gain ($350$ Selected Loans Only)** | $+16.1\text{ pts}$ | Skipping negative-gain repricings improves realized portfolio gain |

*(Note that $0.1$-point differences when subtracting rounded rows—such as $15.7 - (-5.6) = 21.3$ vs. the reported $+21.4\text{ pts}$, or $15.7 - 10.2 = 5.5$ vs. $21.4 - 15.8 = 5.6\text{ pts}$—come purely from rounding the underlying full-precision portfolio averages to one decimal place.)*

Look at the executive wake-up call packed into those eight rows. A manager staring at the naive policy celebrates prematurely: hiking spreads across all $356$ loans appears to swing their average RAROC from a bleeding $-5.6\%$ all the way to $+15.7\%$ ($+21.4$ percentage points)—apparently sailing past the $14.0\%$ hurdle rate! The moment realistic borrower attrition enters via $\hat{p}_{\text{accept}}$, average expected RAROC tumbles $5.5$ percentage points down to $+10.2\%$—still $3.8$ points *short* of the $14.0\%$ cost of equity. That $5.6$-point gap between the naive gain ($+21.4\text{ pts}$) and the realistic gain across all $356$ loans ($+15.8\text{ pts}$) directly puts a price tag on **attrition value leakage**. Finally, switching to the acceptance-aware policy catches the $6$ accounts where attempting a rate hike actually *lowers* expected RAROC, repricing only the remaining $350$ loans ($98.3\%$) and nudging average realistic gain on repriced accounts up to $+16.1\text{ pts}$.

### Diagnostic Takeaways and Runoff Sensitivity

When each of the $356$ loans is plotted on a diagnostic scatterplot—predicted acceptance probability $\hat{p}_{\text{accept}}$ along the horizontal axis against realistic RAROC gain along the vertical axis, sliced by a horizontal break-even line at $0$—a crucial operational nuance emerges: a bank **cannot** replace the acceptance-aware rule with a single hard-coded probability cutoff (such as *"reprice whenever $\hat{p}_{\text{accept}} > 60\%$"*). Solving the break-even equation $\mathbb{E}[\text{RAROC}_{\text{reprice}}] = \text{RAROC}_{\text{current}}$ for $\hat{p}_{\text{accept}}$ (assuming $\text{RAROC}_{\text{repriced}} > \text{RAROC}_{\text{runoff}}$) shows immediately why:

$$
\hat{p}^* = \frac{\text{RAROC}_{\text{current}} - \text{RAROC}_{\text{runoff}}}{\text{RAROC}_{\text{repriced}} - \text{RAROC}_{\text{runoff}}}
$$

Every loan carries its *own* break-even acceptance threshold $\hat{p}^*$, driven jointly by where it sits today ($\text{RAROC}_{\text{current}}$), how big its repriced uplift is ($\text{RAROC}_{\text{repriced}}$), and what the bank gets if it leaves ($\text{RAROC}_{\text{runoff}}$). This tiny formula also explains a striking feature of our results table: *why did the acceptance-aware policy still reprice $350$ of the $356$ loans?* Because when $\text{RAROC}_{\text{runoff}} = 0.0\%$, any loan that is *currently negative-RAROC* ($\text{RAROC}_{\text{current}} < 0\%$) with a positive repriced outcome improves the bank either way—if the borrower accepts, the bank earns a positive return; if the borrower leaves, the bank drops a money-losing loan and climbs up to $0.0\%$! Only loans currently earning a *positive* yet sub-hurdle RAROC can get hurt by a rejected hike: for instance, if a loan sits at $\text{RAROC}_{\text{current}} = +10\%$ and reprices to $+16\%$ with $0.0\%$ runoff, it requires $\hat{p}^* = 10 / 16 = 62.5\%$ just to break even; at $\hat{p}_{\text{accept}} = 50\%$, sending a rate hike yields only $0.50 \times 16\% + 0.50 \times 0\% = 8\%$, losing $2$ percentage points of expected RAROC. The $6$ skipped accounts live inside precisely that positive-yet-sub-hurdle pocket.

That insight also reveals which single modelling assumption deserves the closest executive scrutiny:

> [!note] Sensitivity to the Runoff Assumption ($\text{RAROC}_{\text{runoff}} < 0$)
> The lab's baseline sets $\text{RAROC}_{\text{runoff}} = 0.0\%$. In commercial banking practice, losing an established multi-product client often inflicts a strictly *negative* economic hit—wiping out lucrative cross-sell fee income, triggering **deposit runoff** (the departing customer drains low-cost checking and savings deposits to move them to the competing bank), and creating reputational spillovers. Making $\text{RAROC}_{\text{runoff}}$ negative shifts $\mathbb{E}[\text{RAROC}_{\text{reprice}}]$ downward across the entire portfolio and pushes every loan's break-even acceptance probability $\hat{p}^*$ upward. As a result, the acceptance-aware policy grows noticeably **more selective**—holding back far more than $6$ marginal accounts from blunt interest-rate hikes and steering relationship managers instead toward retention offers or non-price risk mitigants (such as stronger collateral, guarantees, or tighter covenants).

> [!summary] Course Capstone: Closing the Loop from Week 1 to Week 13
> With this applied lab, our entire $13$-week journey through Financial Risk Analytics snaps cleanly into a single closed loop. Back in **Week 1**, we framed banking around the **single-rupee journey** of a loan and four core lending variables—**product**, **quantum** (how much to lend), **pricing** (what rate to charge), and **tenure** (for how long)—all governed by one overarching mandate: lend safely enough to protect depositors while earning enough to reward shareholders. Every technique we built since then occupies an exact gear inside Week 13's pricing and capital engine:
> - **Credit Measurement, Scoring & Risk Transfer:** Borrower rating scales, retail scorecards, exposure and recovery modelling ($PD$, $EAD$, $LGD$), expected loss ($\text{EL}$), accounting provisions, derivatives counterparty and wrong-way risk, and securitisation populate our **expected-loss charges**, shape contract **product**, **quantum**, and **tenure**, and supply non-price levers to shrink risk.
> - **Portfolio Tail Risk & Capital Adequacy:** Default correlation, credit rating migrations, **Credit VaR**, **CreditMetrics**, and **CreditRisk+**—combined via copula or hybrid aggregation with market, operational, and business risk loss distributions and benchmarked against **Basel regulatory capital**—size **economic capital** ($\text{VaR}_\alpha - \text{EL}$) and slice it back across business units via proportional or Euler-grounded incremental allocation.
> - **Value-Creating Decisions:** Risk-based loan **pricing** turns funding cost, operating overhead, expected loss, and the hurdle-rate capital charge into a concrete interest rate; **RAROC** judges whether that single rupee genuinely *creates* or *destroys* shareholder value above its cost of equity; and acceptance-aware repricing reminds us that the finest risk model still operates in a competitive world of real human borrowers.

---

# Skeleton Index

## 13.1 Risk Pricing and RAROC

### Concept of Risk-Adjusted Performance
**Why Raw Profit Is Not Enough**
- Explain the balance-sheet mechanism of bank **capital** (distinguishing the banking meaning from everyday speech) and contrast the roles of depositors versus equity shareholders when borrowers default.
- Analyze how evaluating business units strictly on raw accounting profit affects managerial incentives, hidden tail risk-taking, and visibility into capital intensity.
- Define **Risk-Adjusted Performance Measurement (RAPM)** and state its core objective.

**Economic Capital as the Internal Currency for Risk-Taking**
- Distinguish between **book (accounting) equity**, **regulatory capital**, and **economic capital**, and explain the role of economic capital as an internal currency for risk-taking inside a bank.

**The RAROC Formula and the RORAC Nuance**
- State the standard **RAROC** formula and explain the economic role of every term in its numerator and denominator, including how **loan loss provisions** treat routine defaults.
- Contrast **RAROC** and **RORAC** conceptually, and identify which naming convention dominates market practice.
- Define **hurdle rate** and **cost of equity**, and explain concretely what it means for a division with positive accounting profit to create versus destroy shareholder value.
- **Worked Example (Why Raw Profit Comparisons Mislead):** Business Unit A earns $\$10\text{ million}$ in annual net profit while consuming $\$200\text{ million}$ of standalone economic capital. Business Unit B earns $\$8\text{ million}$ in annual net profit while consuming only $\$50\text{ million}$ of standalone economic capital. Suppose the bank's institutional hurdle rate (minimum required return on capital) is $10\%$. Evaluate both units on raw profit versus RAROC and determine which unit deserves expansion capital.

**Ex-Ante vs. Ex-Post RAROC and Strategic Governance**
- Compare **ex-ante RAROC** and **ex-post RAROC** in terms of timing, inputs, and managerial uses.
- Explain how tracking ex-ante and ex-post RAROC together forms a diagnostic feedback loop for investigating divergence.
- Evaluate the risks of basing strategic expansion, contraction, or exit decisions on a single year's ex-post RAROC, and outline the disciplined multi-year governance rule using hurdle rates.

### RAROC Calculation and Interpretation
**Engineering the Numerator, Denominator, and Capital Credit**
- Explain how two lending divisions holding identically sized loan portfolios and identical percentage accounting margins can exhibit markedly different capital efficiencies.
- Define **cost of funds**, **basis points**, **spread**, **margin**, and **capital credit**, noting the overloaded meanings of *spread*, *margin*, and *credit* across finance contexts.
- Trace the step-by-step construction of spread, expected contribution, expected profit, and economic capital from interest charged, cost of funds, expected loss, administrative costs, and Value at Risk ($\text{VaR}_\alpha$).
- Explain the economic mechanism and formula for adding a risk-free return on economic capital to the RAROC numerator, determine its algebraic effect on RAROC, and state the cross-unit consistency requirements (including pre-tax versus post-tax conventions).
- **Worked Example (Full RAROC Calculation for a AA-Rated Bank — Hull):** A AA-rated bank lends into a region where it estimates average annual credit losses of $1\%$ of outstanding loan principal. The one-year $99.97\%$ VaR on this lending is estimated at $5\%$ of outstanding principal. The spread between the interest charged to borrowers and the bank's cost of funds is $2.5\%$, and administrative costs total $0.7\%$ of the amount loaned. (1) Calculate the baseline RAROC per $\$100$ loaned (ignoring diversification benefits). (2) Recalculate RAROC if the bank credits the numerator with a risk-free return of $2\%$ on the allocated economic capital.
- **Worked Example (RAROC Calculation for a BBB-Rated Bank):** A BBB-rated bank lends into a region with average annual expected losses of $1.5\%$ of outstanding loans. Its one-year $99.8\%$ VaR (matching its BBB solvency target) is $6\%$ of outstanding loans. The spread between the cost of funds and the interest charged is $3.0\%$, and administrative costs are $0.5\%$ of the amount loaned. (1) Calculate the baseline RAROC per $\$100$ loaned. (2) Calculate the adjusted RAROC assuming a risk-free rate of $2.5\%$ earned on economic capital.

**Advantages Over Traditional Metrics and Common Misconceptions**
- Compare **Return on Equity (ROE)**, **Net Interest Margin (NIM)**, and the **Sharpe Ratio** against **RAROC** in terms of definition, structural limitations for asymmetric credit portfolios, and how RAROC addresses each limitation.
- Critically evaluate the claims that (1) higher risk necessarily produces a lower RAROC, and (2) economic capital is identical to regulatory **risk-weighted assets (RWA)**.

### Linking Pricing with Risk and Capital
**The Foundational Rule of Risk-Based Loan Pricing**
- State the foundational rule governing how expected losses versus unexpected losses are handled in loan pricing and capitalization, and explain the double-counting problem avoided by this division of labor.
- Trace the complete loan pricing engine connecting borrower interest rate charged, cost of funds, expected loss, administrative costs, and economic capital to RAROC, and rearrange the hurdle-rate condition to state the multi-component break-even loan interest rate.

**Testing a Priced Loan Against a Hurdle Rate**
- Explain the mechanisms of **collateral**, third-party **guarantees**, **covenants**, and **ancillary cross-sell** as management responses to a sub-hurdle loan quote.
- **Worked Example (Testing a Priced Loan Against a Hurdle Rate):** A bank quotes a rate to a corporate borrower that generates an expected profit of $\$0.95$ per $\$100$ loaned against $\$5.00$ of required economic capital. The bank's hurdle rate for this business line is $21\%$. Evaluate whether the loan is adequately priced and identify the practical management options available to the bank.

**Why Capital Allocation Directly Affects Pricing and RAROC**
- Contrast **standalone economic capital** with **diversified enterprise economic capital**, explain how they compare in a multi-division bank, and contrast **simple proportional allocation** with **incremental (component) allocation**.
- **Worked Example (Comparing Proportional vs. Incremental Capital Allocation — Two Business Units):** A bank has two business units with standalone economic capitals of $100$ (Unit 1) and $153.7$ (Unit 2). Because their risks are imperfectly correlated, the bank's properly aggregated diversified enterprise economic capital is $203.2$. (1) Compute the capital allocated to each unit under simple proportional allocation. (2) Contrast these figures with the component (incremental) allocation results of approximately $68.2$ for Unit 1 and $135.3$ for Unit 2, and explain the strategic implication for RAROC and pricing.

## 13.2 Economic Capital Framework

### Definition and Purpose of Economic Capital
**Economic Capital vs. Regulatory Capital**
- Define **economic capital** mathematically and geometrically on a loss probability distribution.
- Compare **book (accounting) equity**, **regulatory capital**, and **economic capital** in terms of core question answered, determination method, and primary audience.
- Analyze the risks a bank faces if it relies solely on standardized Basel regulatory minimums rather than an internal economic capital model.

**Confidence Level and Target Credit Rating**
- Explain the link between a bank's target external credit rating (such as AA versus BBB), its implied one-year insolvency probability, and the confidence level $\alpha$ used to compute economic capital.
- Describe the shape of the relationship between target credit rating and required economic capital, and analyze the board-level trade-off involving **wholesale borrowing costs**, capital availability, **share buybacks**, and solvency exposure.
- **Worked Example (Economic Capital for Two Target Credit Ratings):** A bank is deciding between targeting a AA credit rating ($\alpha = 99.97\%$) or a BBB credit rating ($\alpha = 99.8\%$) for the exact same underlying loan portfolio. Historical and modelled data for this portfolio show an expected annual loss of $1.2\%$ of loans, a one-year $99.97\%$ VaR of $5.5\%$, and a one-year $99.8\%$ VaR of $3.8\%$. Calculate the economic capital required under each target rating and quantify the relative capital difference.

**Top-Down vs. Bottom-Up Measurement Approaches**
- Contrast the **top-down approach** (including the mechanism of **Merton's structural model**) and the **bottom-up approach** (including the working role of **copulas**) for estimating enterprise economic capital, evaluating which dominates banking practice and why.

**Categorizing Bank Risks: Regulatory vs. Economic Scope**
- Define and classify **credit risk**, **market risk**, **operational risk**, and **business risk** according to whether they carry mandatory Basel regulatory capital charges versus optional internal economic capital estimates.
- Specify which sub-risks (among **model risk**, **legal risk**, **strategic risk**, and **reputational risk**) regulators include in versus exclude from the definition of operational risk.

**The Dual Governance Purpose of Economic Capital**
- Explain the two core governance purposes of economic capital: disciplining risk-taking (including managerial responses—such as exposure reduction, portfolio **hedges**, or capital approval—after stress-test budget breaches) and benchmarking performance and capital adequacy (including how risk committees respond when internal economic capital exceeds regulatory capital).

### Loss Distribution Modelling
**Standardizing Distinct Risk Profiles**
- Explain why banks construct separate loss distributions for distinct risk types and identify the two shared coordinates standardized prior to enterprise aggregation.

**Market Risk Economic Capital**
- Define trading desk **P&L**, state the scaling equation converting daily market volatility to a one-year horizon, identify the underlying statistical assumption and theorem, and name the empirical parametric distribution (with its shape characteristics) that fits market risk losses well.
- **Worked Example (Scaling Daily Volatility to One-Year Market Risk Economic Capital):** A trading desk's daily P&L exhibits a standard deviation of $\$5\text{ million}$. Assuming daily gains and losses are independent and identically distributed over $252$ business days per year and follow an approximately normal annual distribution, calculate the desk's one-year $99.8\%$ VaR (where the normal quantile is $z_{0.998} = 2.88$).

**Credit Risk Economic Capital**
- Distinguish the **banking book** from the **trading book** and explain why **default clustering** shapes the portfolio credit loss distribution the way it does.
- Compare **CreditMetrics** and **CreditRisk+** in terms of loss events modelled and underlying modelling paradigm.
- Explain why **Monte Carlo simulation** is typically required to generate a banking-book credit loss distribution.
- Contrast **unconditional (through-the-cycle)** and **conditional (point-in-time)** credit risk models and analyze how macroeconomic stress affects conditional capital estimates.

**Operational and Business Risk Economic Capital**
- Describe the three modelling ingredients combined under the **Advanced Measurement Approach (AMA)** for operational risk—historical loss data, **scenario analysis**, and **Extreme Value Theory (EVT)**—and state how operational economic capital typically relates to operational regulatory capital.
- Characterize the empirical loss pattern of operational risk (and the effect of rare outliers on sample moments) and explain why **business risk** estimation remains largely subjective.

**Characterizing Loss Distributions by Statistical Moments**
- Distinguish between **raw kurtosis** and **excess kurtosis**, and compare **market risk**, **credit risk**, and **operational risk** across distribution shape, second moment (standard deviation), third moment (skewness), fourth moment (kurtosis), and primary modelling approach.
- **Worked Example (Comparing Loss Distribution Shapes Across 10 Years of Internal Data):** A bank reviews ten years of internal loss history across its market, credit, and operational risk books. Describe the empirical pattern expected for each risk type and explain why a single generic normal model fails across all three.

**Relative Importance and Cross-Risk Interactions**
- Identify which risk category dominates commercial lending, retail lending, derivatives, trading, investment banking, and **asset management** (explaining the structural reason behind asset management's primary risk exposure).
- Explain three cross-risk interaction mechanisms that challenge naive independence assumptions: (1) credit and market risk in derivatives (including replacement cost and **wrong-way risk**), (2) **market illiquidity** and market risk (including fire-sale spirals and the **LTCM** historical case), and (3) operational and market risk in unauthorized trading or unmonitored errors.

### Capital Aggregation and Allocation Across Business Units
**The Enterprise Aggregation Problem and Diversification Benefit**
- Define the enterprise **diversification benefit** and state the theoretical correlation-based upper bound and quadratic-aggregation independence bound on total enterprise economic capital (noting the conceptual caveat for negative correlations).

**Four Enterprise Capital Aggregation Methods**
- Compare **simple summation** (including its regulatory role under the Basel Committee), the **normal distribution approach**, the **copula approach**, and the **hybrid approach** in terms of mathematical mechanism, directional estimation bias relative to true required capital (citing **Rosenberg and Schuermann**), and practical trade-offs.
- State the **Hybrid Aggregation Formula**, identify every symbol, and analyze its accuracy relative to exact normal aggregation and multidimensional copula models for both normal and skewed/fat-tailed distributions.

**Real-World Case Study: Deutsche Bank's Economic Capital (2013)**
- Explain how Deutsche Bank organized its **2013** disclosed economic capital across credit risk, market risk, operational risk, diversification benefit, and business risk (specifically noting its diversification assumption for business risk).
- Define **Core Tier 1 capital** and describe the capital-adequacy conclusion drawn by comparing Deutsche Bank's actual Core Tier 1 capital against its total internal economic capital.

**Allocating Diversified Capital Back to Business Units**
- State the formulas for **simple proportional allocation** and **scaled incremental (component) allocation** and explain the theoretical foundation linking component allocation to **Euler's theorem** for positively homogeneous functions.
- Analyze how the sum of discrete "with-and-without" incremental impacts compares to total diversified enterprise economic capital, why rescaling is required, and how proportional versus incremental allocation affects managerial incentives, reported RAROC, and competitive pricing.
- **Worked Example (Allocating Diversified Capital Across Three Business Units):** A bank consists of three business units with standalone economic capitals of $\$80\text{ million}$ (Unit 1), $\$120\text{ million}$ (Unit 2), and $\$60\text{ million}$ (Unit 3). After accounting for imperfect correlation across divisions, the bank's actual diversified enterprise economic capital is $\$180\text{ million}$. (1) Calculate the diversification benefit and the simple proportional capital allocation for each unit. (2) Suppose removing each unit individually reduces enterprise economic capital by $\$40\text{ million}$ (Unit 1), $\$90\text{ million}$ (Unit 2), and $\$20\text{ million}$ (Unit 3). Calculate the scaled incremental capital allocation for each unit. (3) If Unit 2 generates $\$10\text{ million}$ in annual expected profit, compare its reported RAROC under both allocation methods.

**Misconceptions and the Eight-Step Implementation Framework**
- Critically evaluate four common analyst claims about enterprise capital aggregation and allocation: (1) total capital equals the simple sum of individual risks, (2) capital allocation is purely a mechanical math exercise, (3) high standalone capital guarantees high allocated capital, and (4) normal aggregation is superior to simple summation.
- Outline the disciplined eight-step framework for implementing an enterprise economic capital allocation program, including why correlation assumptions must be audited and stress-tested.

## 13.3 Applied Lab: RAROC-Based Decisions with Borrower Repricing Acceptance

### Lab Setup, Data, and Loan-Level RAROC Mechanics
- Define **repricing**, **refinancing**, **attrition**, **price elasticity**, and **adverse selection**, and explain why pure static accounting RAROC is insufficient when repricing live loans.
- Identify the lending segments, the two families of features (credit/pricing inputs, including **regulatory risk weights**, versus behavioral/relationship features), and the three fixed institutional parameters used in the Week 13 repricing lab.
- Write out the full step-by-step loan-level accounting pipeline mapping a candidate percentage spread $s$ to **Risk-Weighted Exposure (RWE)**, economic capital proxy, expected loss, revenue, funding cost, operating cost, **Risk-Adjusted Income (RAI)**, and $\text{RAROC}(s)$, explaining how current and repriced RAROC are computed.

### Predicting Repricing Acceptance with Logistic Regression
- Outline the supervised classification workflow used to estimate borrower repricing acceptance probability (splitting strategy, model choice, feature inputs, target flag, and evaluation metric).
- Predict and explain the directional impact (and relative odds-multiplier intuition) of relationship tenure, number of products held, competitor rate gap, and proposed spread increase on repricing acceptance probability, linking the competitor rate gap to **adverse selection**.

### Acceptance-Weighted Expected RAROC and Policy Comparison
**Expected-Value Formulation and Competing Policies**
- Define **runoff** and state the formula for **acceptance-weighted expected RAROC**, identifying every variable.
- Contrast the **naive repricing policy** against the **acceptance-aware repricing policy** on sub-hurdle loans, state the decision inequality defining realistic policy gain, and explain how ignoring acceptance risk gives rise to **attrition value leakage** across the portfolio results.

**Diagnostic Takeaways and Runoff Sensitivity**
- Derive the loan-specific break-even acceptance probability $\hat{p}^*$ from the acceptance-aware decision rule and evaluate whether a single rigid acceptance-probability cutoff can govern repricing decisions across all sub-hurdle loans.
- Analyze how shifting the runoff RAROC assumption affects expected repricing RAROC, each loan's break-even acceptance probability, policy selectivity, and the balance between rate hikes versus retention or non-price risk mitigants (accounting for lost cross-sell income, **deposit runoff**, and reputational spillovers).
- Synthesize how Week 13's framework—**risk-based pricing**, **RAROC**, **economic capital**, and **behavioral repricing acceptance**—closes the loop with **Week 1's four core lending variables** (product, quantum, pricing, tenure), the single-rupee journey, credit risk measurement, portfolio tail modelling, and Basel regulation.
