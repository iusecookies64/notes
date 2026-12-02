# 4.1 Components of Credit Risk Models

Every credit risk model—whether it evaluates a single retail mortgage or a multi-billion-rupee corporate loan book—is built from the same foundational ingredients. Recall that risk management operates through three levers: identifying the risk, measuring it quantitatively, and managing it through pricing, provisions, and capital. Having identified credit risk as the possibility that a borrower fails to honor contractual obligations over a given horizon, our goal now is to unpack the exact mechanics of *measuring* that risk at the loan level before scaling up to an entire portfolio.

## The Three Pillars of Credit Loss: PD, EAD, and LGD

Imagine a bank lends $\text{Rs. } 1{,}000\text{ crore}$ to a major corporate borrower, and one year later the borrower defaults. To a casual observer, the bank just lost $\text{Rs. } 1{,}000\text{ crore}$. Yet in banking practice, default is not a binary switch that instantly vaporizes the entire sanctioned loan. To capture the true financial threat, we must ask three separate, modular questions: *How likely is the borrower to default in the first place? How much money will actually be at stake at the exact moment default occurs? And what fraction of that exposed amount will remain unrecoverable even after liquidating collateral or restructuring?* Answering these three questions decomposes credit loss into three estimable pillars: **Probability of Default ($\text{PD}$)**, **Exposure at Default ($\text{EAD}$)**, and **Loss Given Default ($\text{LGD}$)**.

Separating credit risk into these three components helps us avoid a dangerous analytical trap. A borrower with a high probability of default does not automatically represent a high loss exposure if the loan is heavily collateralized (yielding a very low $\text{LGD}$). Conversely, an otherwise safe, low-$\text{PD}$ borrower can still inflict a massive loss if the exposure is enormous and completely unsecured. Modular decomposition allows risk managers to isolate borrower solvency ($\text{PD}$), credit product structure ($\text{EAD}$), and claim/collateral recoverability ($\text{LGD}$) so they can optimize both pricing and capital reserves.

### Probability of Default (PD)

Why do we treat $\text{PD}$ as a property of the borrower rather than of a specific loan? Because if a corporate borrower goes insolvent, it typically defaults across all of its facilities simultaneously—its overall financial health governs whether it can service debt.

> [!abstract] Definition: Probability of Default (PD)
> The **Probability of Default ($\text{PD}$)** is the likelihood, over a specified time horizon (typically one year), that a borrower fails to meet its debt obligations as agreed. It is an intrinsic characteristic of the borrower, so a single borrower carries the same $\text{PD}$ across all facilities.

While a one-year $\text{PD}$ is the standard benchmark, loans often run for multiple years, and naturally, the longer a loan remains outstanding, the greater the cumulative chance that something goes wrong. To model default continuously across multi-year horizons, we introduce the **hazard rate** (or default intensity) $\lambda$.

> [!abstract] Definition: Hazard Rate and Cumulative Default Probability
> The **hazard rate** $\lambda$ is the instantaneous conditional default rate at a given moment, assuming the borrower has survived without defaulting up to that point. Under a constant hazard rate $\lambda$, the **cumulative probability of default** by time $t$, denoted $Q(t)$, is:
> $$
> Q(t) = 1 - e^{-\lambda t}
> $$

Notice what this exponential form tells us intuitively: as time $t$ increases, $Q(t)$ rises toward $1$, but it does so at a *decelerating* rate, reflecting the exponential decay of the survival probability $S(t) = e^{-\lambda t}$.

How do banks actually estimate $\text{PD}$ and $\lambda$ in practice? There are two main routes: **market-implied** methods and **empirical** methods.

1. **Market-Implied Estimation (Credit Spreads and CDS):**
   When a borrower has publicly traded bonds or Credit Default Swaps (CDS), market prices already embed investors' collective judgment of default risk. The credit spread $s(T)$—the extra yield demanded above the risk-free rate as compensation for default risk—relates directly to the hazard rate $\lambda$ and the expected recovery rate $R$:

   > [!theorem] Market-Implied Hazard Rate
   > Given a credit spread (or CDS spread) $s(T)$ for horizon $T$ and an expected recovery rate $R$, the market-implied hazard rate $\lambda$ is approximately:
   > $$
   > \lambda = \frac{s(T)}{1 - R}
   > $$

   Look closely at the mechanics of this ratio: $s(T)$ is the annual risk compensation per rupee of exposure, while $1 - R$ is the fractional loss suffered if default occurs. Dividing the spread by the loss severity backs out the implied annual default intensity. Notice an instructive comparative static: for a *fixed* observed spread $s(T)$, if the assumed recovery rate $R$ falls, the loss severity $1 - R$ rises, which means the implied hazard rate $\lambda$ must actually *decrease* (and consequently $Q(t)$ decreases), because a smaller frequency of defaults is needed to justify the same market spread when each default is more severe.

> [!example] Example: Computing Cumulative PD and Market-Implied Hazard Rates
> 1. Suppose a corporate borrower has a constant hazard rate of $\lambda = 1.5\%$ per annum. Compute its cumulative probability of default over $1$-year, $2$-year, and $5$-year horizons.
> 2. A $5$-year Credit Default Swap (CDS) on another borrower trades at a credit spread of $240\text{ bps}$ ($2.40\%$), and the estimated recovery rate is $R = 40\%$. Calculate the market-implied annual hazard rate $\lambda$ and the implied $1$-year probability of default.

**Solution:**
1. Substituting $\lambda = 0.015$ into $Q(t) = 1 - e^{-\lambda t}$ for $t = 1, 2, 5$:
   $$
   \begin{aligned}
   Q(1) &= 1 - e^{-0.015 \times 1} = 1 - e^{-0.015} \approx 1.49\% \\
   Q(2) &= 1 - e^{-0.015 \times 2} = 1 - e^{-0.030} \approx 2.96\% \\
   Q(5) &= 1 - e^{-0.015 \times 5} = 1 - e^{-0.075} \approx 7.23\%
   \end{aligned}
   $$
   Notice that the $5$-year cumulative default probability ($7.23\%$) is slightly less than $5 \times 1.49\% = 7.45\%$, illustrating the decelerating growth of $Q(t)$ over longer horizons.

2. Converting $240\text{ bps}$ to decimal form gives $s(T) = 0.0240$. With $R = 0.40$, the loss severity is $1 - R = 0.60$, so the implied hazard rate is:
   $$
   \lambda = \frac{s(T)}{1 - R} = \frac{0.0240}{1 - 0.40} = \frac{0.0240}{0.60} = 0.04 = 4.0\% \text{ per year}
   $$
   Plugging $\lambda = 0.04$ into the survival formula yields the implied $1$-year probability of default:
   $$
   Q(1) = 1 - e^{-0.04 \times 1} \approx 3.92\%
   $$
   Thus, the market's $240\text{ bps}$ CDS spread implies roughly a $3.92\%$ likelihood of default within one year. $\blacksquare$

2. **Empirical Estimation (Historical Default Tables, Rating Matrices, Scorecards, and Altman's Z-Score):**
   When market spreads are unavailable—as is true for retail borrowers, SMEs, and most private corporates—banks rely on historical default data. Rating agencies such as Moody's, S&P, Fitch, and CRISIL compile rating transition matrices (tracking the annual percentage of borrowers in each rating grade who remain in their grade, migrate up or down, or default) and publish historical cumulative default rate tables.

   | Rating | 1 yr | 2 yr | 3 yr | 5 yr | 7 yr |
   | :--- | :---: | :---: | :---: | :---: | :---: |
   | **Aaa** | $0.000\%$ | $0.013\%$ | $0.013\%$ | $0.104\%$ | $0.241\%$ |
   | **A** | $0.062\%$ | $0.199\%$ | $0.434\%$ | $0.958\%$ | $1.615\%$ |
   | **Baa** | $0.174\%$ | $0.504\%$ | $0.906\%$ | $1.862\%$ | $2.872\%$ |
   | **Ba** | $1.110\%$ | $3.071\%$ | $5.371\%$ | $10.065\%$ | $13.911\%$ |
   | **B** | $3.904\%$ | $9.274\%$ | $14.723\%$ | $23.869\%$ | $31.774\%$ |
   | **Caa–C** | $15.894\%$ | $27.003\%$ | $35.800\%$ | $48.828\%$ | $56.878\%$ |

   *Table: Historical cumulative default rates by rating grade (Moody's, 1970–2013).*

   For retail portfolios (like housing or auto loans), banks combine borrower attributes—such as income slab, loan tenure, property value, location, and EMI payment history—into statistical scorecards (for example, logistic regression models) or map external credit bureau scores (such as CIBIL/CIC scores) directly to historical default bands. Banks then translate these $\text{PD}$ differences directly into loan pricing: for instance, on a retail auto or housing loan, a prime borrower with a CIBIL score of $800$ and above might be offered an interest rate of $8.40\%$, whereas a riskier borrower with a score below $700$ might be charged $9.15\%$—an extra $75\text{ bps}$ credit risk premium to recover the higher expected defaults.

   For corporate borrowers lacking traded spreads, a classic accounting-based discriminant model is **Altman's Z-Score** (1968), which blends five financial ratios capturing liquidity, cumulative profitability, operating efficiency, leverage, and asset turnover.

   > [!abstract] Definition: Altman's Z-Score
   > For a manufacturing firm, **Altman's Z-Score** is computed as a weighted linear combination of five accounting and market ratios:
   > $$
   > Z = 1.2 X_1 + 1.4 X_2 + 3.3 X_3 + 0.6 X_4 + 0.999 X_5
   > $$
   > where:
   > - $X_1 = \dfrac{\text{Working Capital}}{\text{Total Assets}}$
   > - $X_2 = \dfrac{\text{Retained Earnings}}{\text{Total Assets}}$
   > - $X_3 = \dfrac{\text{EBIT}}{\text{Total Assets}}$
   > - $X_4 = \dfrac{\text{Market Value of Equity}}{\text{Book Value of Total Liabilities}}$
   > - $X_5 = \dfrac{\text{Sales}}{\text{Total Assets}}$
   >
   > **Risk Classification Zones:**
   > - $Z > 3.0$: Low default risk (safe zone)
   > - $1.8 \le Z \le 2.7$: Elevated risk (grey / caution zone)
   > - $Z < 1.8$: High default risk (distress zone)

> [!example] Example: Evaluating Corporate Solvency via Altman's Z-Score
> A manufacturing firm reports the following financial figures (in Rs.): working capital $= 170{,}000$, total assets $= 670{,}000$, retained earnings $= 300{,}000$, operating profit ($\text{EBIT}$) $= 60{,}000$, sales $= 2{,}200{,}000$, market value of equity $= 380{,}000$, and total liabilities $= 240{,}000$. Calculate the firm's Altman Z-Score and classify its default risk.

**Solution:**
We first compute each of the five underlying financial ratios:
$$
\begin{aligned}
X_1 &= \frac{170{,}000}{670{,}000} \approx 0.254 \\
X_2 &= \frac{300{,}000}{670{,}000} \approx 0.448 \\
X_3 &= \frac{60{,}000}{670{,}000} \approx 0.0896 \\
X_4 &= \frac{380{,}000}{240{,}000} \approx 1.583 \\
X_5 &= \frac{2{,}200{,}000}{670{,}000} \approx 3.284
\end{aligned}
$$
Now we multiply each ratio by its discriminant weight and sum the terms:
$$
\begin{aligned}
Z &= 1.2(0.254) + 1.4(0.448) + 3.3(0.0896) + 0.6(1.583) + 0.999(3.284) \\
  &= 0.3048 + 0.6272 + 0.2957 + 0.9498 + 3.2807 \\
  &\approx 5.46
\end{aligned}
$$
Because $Z = 5.46$ sits comfortably above the $3.0$ threshold, the firm falls squarely in the **safe zone**, indicating low default risk. $\blacksquare$

### Exposure at Default (EAD)

Now suppose we move from *whether* a borrower will default to *how much* they will owe the bank when default actually happens. For a structured **term loan**—such as a housing loan, vehicle loan, or project loan with a fixed disbursement and EMI repayment schedule—estimating exposure is relatively straightforward. Once disbursed, the principal amortizes predictably over time, so at any point the bank knows the remaining balance due.

The real modeling challenge arises with **revolving credit facilities** such as corporate cash credit accounts, overdrafts, and retail credit cards, which often make up the majority of a commercial bank's book. Why? Because borrowers know they are sliding into financial distress well before the bank detects it (for example, before a quarter passes without sufficient credits to cover debits, or before an adverse inventory stock statement triggers a technical NPA classification). Trying desperately to stay afloat, distressed borrowers aggressively draw down every available rupee of their undrawn credit limit right before defaulting. Treating today's current drawn balance as $\text{EAD}$ is therefore a dangerous underestimation.

> [!abstract] Definition: Exposure at Default (EAD) and Loan Equivalent Factor (LEF)
> **Exposure at Default ($\text{EAD}$)** is the total amount a bank expects to be owed at the moment a borrower defaults. For facilities with undrawn commitments, it combines current utilization with anticipated pre-default drawdowns:
> $$
> \text{EAD} = \text{Current Drawn Exposure} + \bigl(\text{LEF} \times \text{Undrawn Commitment}\bigr)
> $$
> where the **Loan Equivalent Factor ($\text{LEF}$)** is the proportion of the currently undrawn credit limit expected to be drawn down before default occurs. Empirically, for a borrower segment with current utilization $a\%$ and historical utilization at default $b\%$:
> $$
> \text{LEF} = \frac{b\% - a\%}{100\% - a\%}
> $$

In practice, banks estimate $\text{LEF}$ segment-by-segment and product-by-product by examining historical records of defaulted revolving accounts and observing how much additional limit those borrowers drew down in the months preceding default.

> [!example] Example: Computing EAD for a Revolving Credit Facility
> A corporate client has a revolving credit limit of $\text{Rs. } 500\text{ crore}$, of which $\text{Rs. } 250\text{ crore}$ is currently drawn ($50\%$ utilization). Historical bank data for this segment shows that borrowers typically utilize $90\%$ of their sanctioned limit by the time they default. Compute the Loan Equivalent Factor ($\text{LEF}$) and the Exposure at Default ($\text{EAD}$).

**Solution:**
Here the current utilization is $a\% = 50\%$, the expected utilization at default is $b\% = 90\%$, and the undrawn commitment is $\text{Rs. } 500 - 250 = \text{Rs. } 250\text{ crore}$. First, we calculate the $\text{LEF}$:
$$
\text{LEF} = \frac{90\% - 50\%}{100\% - 50\%} = \frac{40\%}{50\%} = 80\%
$$
This means we expect the distressed client to draw down $80\%$ of its remaining unused line before defaulting. Substituting into the $\text{EAD}$ formula:
$$
\text{EAD} = 250 + (0.80 \times 250) = 250 + 200 = \text{Rs. } 450\text{ crore}
$$
Even though the client currently owes only $\text{Rs. } 250\text{ crore}$, the bank's true exposure at risk upon default is $\text{Rs. } 450\text{ crore}$. $\blacksquare$

### Loss Given Default (LGD)

Once default occurs on an exposure of size $\text{EAD}$, how much money is truly lost forever? Unlike $\text{PD}$, which belongs to the borrower, **Loss Given Default ($\text{LGD}$)** is primarily a property of the *specific claim*—shaped by the quality and marketability of collateral as well as the legal **seniority** of the debt. Consider a large syndicated infrastructure loan (say, for an airport) where SBI holds the first charge on the underlying land, while HDFC and ICICI hold junior claims on subsequent proceeds. If the project fails, recoveries satisfy SBI's senior claim first; junior lenders recover only whatever remains.

> [!abstract] Definition: Loss Given Default (LGD)
> **Loss Given Default ($\text{LGD}$)** is the proportion of $\text{EAD}$ that a lender actually loses following default, net of all recoveries and workout costs:
> $$
> \text{LGD} = 1 - \text{Recovery Rate} = 1 - R
> $$

Historical corporate bond data vividly demonstrates how strongly claim seniority drives recovery rates:

| Bond Seniority Class | Average Recovery Rate ($R$) | Implied Average $\text{LGD}$ ($1 - R$) |
| :--- | :---: | :---: |
| **Senior secured** | $52.2\%$ | $47.8\%$ |
| **Senior unsecured** | $37.2\%$ | $62.8\%$ |
| **Senior subordinated** | $31.0\%$ | $69.0\%$ |
| **Subordinated** | $31.4\%$ | $68.6\%$ |
| **Junior subordinated** | $24.7\%$ | $75.3\%$ |

Banks measure $\text{LGD}$ through three established approaches:
1. **Market LGD:** Observed directly from the secondary-market trading prices of defaulted bonds shortly after default (e.g., if a defaulted bond trades at $52\%$ of face value, market $\text{LGD} = 48\%$).
2. **Workout LGD:** Estimated from actual post-default cash flows collected over the entire resolution/liquidation period, explicitly subtracting administrative, legal, advertising, and auction expenses and discounting cash flows back to the default date. This is essential for non-traded bank loans.
3. **Implied Market LGD:** Backed out indirectly from risky bond prices or credit spreads using a theoretical pricing model.

> [!example] Example: Comparing Market LGD and Workout LGD
> A bank holds a senior secured bond with a face value of $\text{Rs. } 100\text{ crore}$ issued by a firm that has just defaulted. Shortly after default, comparable defaulted bonds trade in the market at $52\%$ of par. Alternatively, under an internal workout process lasting two years, the bank collects gross recoveries of $\text{Rs. } 52\text{ crore}$ but spends $\text{Rs. } 3\text{ crore}$ in legal and recovery expenses. Compare the $\text{LGD}$ implications under the Market LGD and Workout LGD approaches.

**Solution:**
Under the **Market LGD** approach, the secondary market price directly signals a recovery rate of $R = 52\%$, yielding:
$$
\text{LGD}_{\text{market}} = 1 - 0.52 = 48\%
$$
Under the **Workout LGD** approach, we cannot stop at the $\text{Rs. } 52\text{ crore}$ gross recovery. Deducting the $\text{Rs. } 3\text{ crore}$ in workout expenses reduces net cash recovery to $\text{Rs. } 49\text{ crore}$, immediately raising the undiscounted loss severity to $51\%$. Moreover, because those cash flows arrive over a two-year workout period rather than instantaneously at default, discounting them back to the default date reduces their present value even further—pushing the true Workout $\text{LGD}$ above $51\%$. Thus, Workout $\text{LGD}$ captures real operational frictions and time-value delays that raw gross recoveries overlook. $\blacksquare$

#### Procyclicality and Downturn LGD

Up to this point, we have treated $\text{PD}$, $\text{EAD}$, and $\text{LGD}$ as though they move independently. Pause and ask: *does that hold during a recession?* Absolutely not. In a severe macroeconomic downturn, all three parameters deteriorate together—a phenomenon called **procyclicality**. As unemployment rises and corporate revenues contract, $\text{PD}$ spikes. Distressed borrowers max out their credit cards and cash credit lines, pushing $\text{EAD}$ upward. Simultaneously, banks seize and liquidate collateral (houses, vehicles, factories) into a depressed market flooded with supply and starved of buyers; collateral values crash, recovery rates collapse, and $\text{LGD}$ surges.

To see how dramatically product structure interacts with downturns, imagine two borrowers who both hold pristine CIBIL scores above $800$ (identical $\text{PD}$) and identical $\text{Rs. } 5\text{ lakh}$ limits—one via a secured vehicle term loan and the other via an unsecured revolving credit card. If a sudden economic shock causes both to lose their jobs and default, the bank can repossess and resell the vehicle to recover much of its fixed term-loan balance. Meanwhile, the credit card holder will likely drain the entire $\text{Rs. } 5\text{ lakh}$ limit for emergency living expenses before defaulting, leaving the bank with maximum $\text{EAD}$ and an unsecured claim requiring costly legal collection (very high $\text{LGD}$).

Because through-the-cycle average loss severities understate true losses during recessions, regulators (under the Basel 2006 framework and US Federal Reserve guidelines) mandate a **Downturn LGD** adjustment for capital calculations.

> [!theorem] Downturn LGD Formula (Basel / Federal Reserve)
> The stressed **Downturn LGD ($\text{BLGD}$)** is calculated from the expected through-the-cycle LGD ($\text{ELGD}$) as:
> $$
> \text{BLGD} = 0.08 + 0.92 \times \text{ELGD}
> $$

Notice the built-in conservatism: even if a bank expects $100\%$ recovery over the cycle ($\text{ELGD} = 0$), the formula enforces an $8\%$ downturn loss floor ($\text{BLGD} = 0.08$), forcing banks to maintain buffers against correlated collateral stress.

### Putting It Together: Expected Loss and Common Pitfalls

Multiplying our three modular building blocks yields the fundamental equation of single-exposure credit risk:

> [!abstract] Definition: Expected Loss (EL)
> The **Expected Loss ($\text{EL}$)** of a credit exposure over a given horizon is the product of its Probability of Default, Exposure at Default, and Loss Given Default:
> $$
> \text{EL} = \text{PD} \times \text{EAD} \times \text{LGD}
> $$

Under the **Basel Internal Ratings-Based (IRB)** framework, banks estimate these inputs internally rather than relying solely on external ratings:
- **Foundation IRB (F-IRB):** Banks estimate $\text{PD}$ internally, while regulators supply standardized values for $\text{EAD}$ and $\text{LGD}$.
- **Advanced IRB (A-IRB):** Banks estimate all three parameters—$\text{PD}$, $\text{EAD}$, and $\text{LGD}$—using their own validated internal models.

Strategically, banks can operate these three levers independently depending on the product. In a **gold loan**, the bank tightly controls $\text{EAD}$ by capping lending at $60\%\text{–}70\%$ of the gold's market value (leaving headroom for accrued interest) and holds liquid collateral that achieves over $95\%$ recovery ($\text{LGD} < 5\%$), making the loan relatively insensitive to borrower $\text{PD}$. In a **housing loan**, by contrast, the bank disburses large amounts and relies heavily on steady borrower income to avoid foreclosure, making $\text{PD}$ assessment paramount.

> [!example] Example: Baseline Portfolio Expected Loss
> A bank holds a corporate loan portfolio with a total Exposure at Default of $\text{Rs. } 1{,}000\text{ crore}$. The average one-year probability of default across these borrowers is $1\%$, and the average recovery rate upon default is $50\%$. Calculate the portfolio's Expected Loss.

**Solution:**
With a recovery rate of $R = 50\%$, the Loss Given Default is $\text{LGD} = 1 - 0.50 = 50\%$. Multiplying the three components gives:
$$
\text{EL} = \text{PD} \times \text{EAD} \times \text{LGD} = 0.01 \times 1{,}000 \times 0.50 = \text{Rs. } 5\text{ crore}
$$
This $\text{Rs. } 5\text{ crore}$ represents $0.5\%$ of total principal—the average annual credit loss the bank expects as a routine cost of lending. $\blacksquare$

> [!warning] Three Common Misconceptions About PD, EAD, and LGD
> 1. **$\text{PD}$ is not Expected Loss:** A high-$\text{PD}$ borrower can still produce a very low $\text{EL}$ if backed by high-quality collateral (low $\text{LGD}$).
> 2. **$\text{EAD}$ is not simply the current balance:** For revolving credit lines, $\text{EAD}$ must incorporate expected pre-default drawdowns via the $\text{LEF}$.
> 3. **$\text{LGD}$ is not a fixed universal constant:** It varies dramatically across debt seniority classes, collateral types, workout costs, and economic cycles.

## Expected Loss vs. Unexpected Loss and Regulatory Capital

If our bank in the example above computes an Expected Loss of $\text{Rs. } 5\text{ crore}$, should it set aside $\text{Rs. } 5\text{ crore}$ in shareholder equity capital and call it a day? **No—confusing Expected Loss with capital is one of the most critical mistakes in credit risk management.**

### Two Tiers of Credit Risk Management

Think of **Expected Loss ($\text{EL}$)** like your average daily commute time: you already know it takes 40 minutes on average, so you budget for it routinely every morning. In banking, $\text{EL}$ is a predictable, long-run average cost of doing business. Banks recover $\text{EL}$ upfront by embedding a credit risk premium into the interest rates charged to borrowers and by holding routine **loan-loss provisions** (such as Stage 1, Stage 2, and Stage 3 provisioning under Ind AS / IFRS accounting standards).

**Unexpected Loss ($\text{UL}$)** is the extra buffer you build in because some mornings traffic grinds to a halt and your commute takes twice as long. Suppose that in Year 3 of our $\text{Rs. } 1{,}000\text{ crore}$ loan book, a severe recession hits and the portfolio's actual default rate jumps from $1\%$ to $3\%$ (while $\text{LGD}$ remains $50\%$). Actual losses surge to $0.03 \times 1{,}000 \times 0.50 = \text{Rs. } 15\text{ crore}$. Since pricing and provisions only budgeted for $\text{Rs. } 5\text{ crore}$, the bank faces an unbudgeted deficit of $\text{Rs. } 10\text{ crore}$. If the bank does not hold a dedicated **equity capital buffer** funded by shareholders to absorb this unexpected shock, it will become insolvent and fail to repay its depositors.

> [!abstract] Definition: Expected Loss vs. Unexpected Loss
> - **Expected Loss ($\text{EL}$):** The deterministic mean (first moment) of the credit loss distribution. It is an anticipated annual cost covered by **loan pricing** (interest rate spreads) and **provisions**.
> - **Unexpected Loss ($\text{UL}$):** The volatility or dispersion (standard deviation / tail deviation above the mean) of actual losses around $\text{EL}$. It represents severe, unpredictable loss spikes absorbed by **shareholder equity capital**.

### Why Credit Loss Distributions Differ from Market Risk

Why can't we simply multiply the standard deviation of credit losses by a standard normal $z$-score (like $1.65$ or $2.33$) the way we often do in market risk? Because the underlying payoff shapes are fundamentally different. In equity or market risk, a stock is roughly as likely to rise as to fall, producing an approximately symmetric, bell-shaped distribution where variance–covariance Value at Risk ($\text{VaR}$) works reasonably well.

Credit risk is radically **asymmetric**. Most of the time, borrowers make their EMI and coupon payments on schedule, so credit losses are zero or very small—creating a tall probability peak near zero. Yet once in a while, a systemic downturn triggers a wave of defaults, stretching out a long, heavy right tail of catastrophic losses. Because of this positive skewness, standard deviation alone cannot capture the true danger lurking in the extreme tail; we need an explicit non-normal tail model.

| Dimension | Market Risk | Credit Risk |
| :--- | :--- | :--- |
| **Loss Shape** | Gains and losses roughly symmetric | Mostly zero or small losses; occasional severe losses |
| **Distribution** | Approximately normal (bell-shaped) | Positively skewed with a tall peak near zero and a fat right tail |
| **VaR Modeling** | Variance–covariance $\text{VaR}$ works reasonably well | Requires explicit modeling of the skewed loss distribution |

### Basel IRB Capital, Vasicek WCDR, and Maturity Adjustment

How much equity capital must a bank hold against that heavy right tail? Regulators set a stringent survival target—under the Basel IRB framework, a **$99.9\%$ confidence level** over a one-year horizon, corresponding to a severe stress event occurring only **once in $1{,}000$ years**. The total loss at this $99.9\text{th}$ percentile is the portfolio's **Credit Value at Risk ($\text{Credit VaR}$)**, driven by the **Worst-Case Default Rate ($\text{WCDR}$)**.

Crucially, equity capital does *not* need to cover the entire $99.9\%$ worst-case loss from zero, because the bank has already priced and provisioned for the expected loss ($\text{PD} \times \text{EAD} \times \text{LGD}$). Capital only needs to bridge the **gap** between the $99.9\%$ worst-case loss and the expected loss. Losses beyond the $99.9\%$ quantile (the remaining $0.1\%$ tail) are accepted as residual business risk.

> [!theorem] Basel IRB Regulatory Capital and Risk-Weighted Assets (RWA)
> For an exposure with $\text{EAD}$, $\text{LGD}$, one-year $\text{PD}$, and $99.9\%$ Worst-Case Default Rate $\text{WCDR}$, the baseline regulatory capital requirement (for unexpected loss) is:
> $$
> \text{Capital} = \text{EAD} \times \text{LGD} \times (\text{WCDR} - \text{PD})
> $$
> where $\text{WCDR}$ is computed via the **Vasicek formula** (derived in Section 4.3) using the standard normal CDF $N(\cdot)$, its inverse $N^{-1}(\cdot)$, and asset correlation $\rho$:
> $$
> \text{WCDR} = N\!\left(\frac{N^{-1}(\text{PD}) + \sqrt{\rho}\, N^{-1}(0.999)}{\sqrt{1 - \rho}}\right)
> $$
> For corporate exposures with effective maturity $M$ (in years), Basel applies a **Maturity Adjustment ($\text{MA}$)**—since longer-dated loans face greater risk of credit deterioration—and multiplies capital by $12.5$ (the reciprocal of the $8\%$ minimum capital ratio) to obtain **Risk-Weighted Assets ($\text{RWA}$)**:
> $$
> \text{RWA} = 12.5 \times \text{EAD} \times \text{LGD} \times (\text{WCDR} - \text{PD}) \times \text{MA}
> $$
> where:
> $$
> \text{MA} = \frac{1 + (M - 2.5)b}{1 - 1.5b}, \qquad b = \bigl[0.11852 - 0.05478 \ln(\text{PD})\bigr]^2
> $$

Let's walk through a concrete Basel IRB calculation and compare how much more capital-efficient this risk-sensitive framework is relative to older regimes.

> [!example] Example: Basel IRB Capital & RWA vs. Older Basel Frameworks
> A bank holds a $\text{Rs. } 100\text{ crore}$ portfolio of loans to A-rated corporate borrowers with $\text{PD} = 0.1\%$ ($0.001$), $\text{LGD} = 60\%$, and average effective maturity $M = 2.5\text{ years}$. Under the Basel corporate correlation formula, the $99.9\%$ $\text{WCDR}$ for $\text{PD} = 0.1\%$ is $3.4\%$. Calculate the maturity factor $b$, the Maturity Adjustment $\text{MA}$, the required capital, and the Risk-Weighted Assets ($\text{RWA}$), and compare the $\text{RWA}$ with Basel I and the Basel II Standardized Approach.

**Solution:**
First, we compute the maturity slope factor $b$ using $\text{PD} = 0.001$ (note $\ln(0.001) \approx -6.9078$):
$$
\begin{aligned}
b &= \bigl[0.11852 - 0.05478 \ln(0.001)\bigr]^2 \\
  &= \bigl[0.11852 - 0.05478(-6.9078)\bigr]^2 \\
  &= (0.11852 + 0.37841)^2 = (0.49693)^2 \approx 0.247
\end{aligned}
$$
Since $M = 2.5$, the numerator of $\text{MA}$ simplifies to $1 + (2.5 - 2.5)b = 1$, giving:
$$
\text{MA} = \frac{1}{1 - 1.5 \times 0.247} = \frac{1}{1 - 0.3705} = \frac{1}{0.6295} \approx 1.59
$$
Next, we compute the regulatory capital charge and convert it to $\text{RWA}$ (multiplying by $12.5$):
$$
\begin{aligned}
\text{Capital} &= \text{EAD} \times \text{LGD} \times (\text{WCDR} - \text{PD}) \times \text{MA} \\
               &= 100 \times 0.60 \times (0.034 - 0.001) \times 1.5886 \approx \text{Rs. } 3.14\text{ crore} \\
\text{RWA}     &= 12.5 \times 100 \times 0.60 \times (0.034 - 0.001) \times 1.59 \approx \text{Rs. } 39.3\text{ crore}
\end{aligned}
$$
Comparing across regulatory generations for this exact same $\text{Rs. } 100\text{ crore}$ A-rated corporate book reveals the power of risk sensitivity:
- **Basel I:** Imposes a flat $100\%$ corporate risk weight regardless of credit quality, requiring $\text{RWA} = \text{Rs. } 100\text{ crore}$.
- **Basel II Standardized Approach:** Assigns a $50\%$ risk weight to A-rated corporates, reducing $\text{RWA}$ to $\text{Rs. } 50\text{ crore}$.
- **Basel II/III IRB Approach:** Explicitly accounts for the very low $0.1\%$ $\text{PD}$, lowering $\text{RWA}$ further to $\text{Rs. } 39.3\text{ crore}$ (roughly $\text{Rs. } 3.14\text{ crore}$ of capital at $8\%$).

As risk measurement grows more precise, high-quality portfolios require less excess capital cushion, enabling banks to price risk accurately and deploy capital more efficiently. $\blacksquare$

> [!note] Counteracting Procyclicality Under Basel III
> Because risk-sensitive IRB capital rises automatically during recessions (as $\text{PD}$s and correlations spike), banks could be forced to cut lending precisely when the economy needs credit most. To prevent capital depletion during downturns, **Basel III** introduced two dynamic capital buffers on top of minimum regulatory requirements:
> 1. **Capital Conservation Buffer ($2.5\%$):** A permanent cushion above minimum capital to absorb stress losses.
> 2. **Countercyclical Capital Buffer (up to $2.5\%$):** Built up during periods of strong economic expansion and credit growth, and released during downturns to absorb systemic shocks and stabilize lending.

---

# 4.2 Expected Loss and Portfolio Risk Basics

Moving from a single loan to a bank's full portfolio introduces the single most important principle in portfolio credit risk: **you cannot simply add up individual loan risks to find total portfolio risk.** While Expected Loss behaves linearly, Unexpected Loss is governed by how borrowers interact with one another.

## Portfolio Aggregation of Risk

Suppose a credit analyst evaluates three new corporate loans in a spreadsheet by summing their individual Expected Losses—and then tries to do the exact same simple summation for their individual Unexpected Losses. The first calculation is mathematically exact; the second is dramatically wrong. Why?

### Why Expected Loss Is Additive but Unexpected Loss Is Not

Statistically, Expected Loss is the **mean** (first moment) of a loss random variable. Because expectation is a linear mathematical operator, the expected value of a sum of random variables is *always* equal to the sum of their individual expected values:

> [!theorem] Additivity of Portfolio Expected Loss vs. Non-Additivity of Unexpected Loss
> For a portfolio of $N$ credit exposures, **Portfolio Expected Loss** is strictly additive regardless of whether borrower defaults are positively correlated, independent, or negatively correlated:
> $$
> \text{EL}_{\text{portfolio}} = \sum_{i=1}^{N} \text{EL}_i = \sum_{i=1}^{N} \text{PD}_i \times \text{EAD}_i \times \text{LGD}_i
> $$
> In contrast, **Portfolio Unexpected Loss** (governed by standard deviation and variance) is **not** additive:
> $$
> \text{UL}_{\text{portfolio}} \neq \sum_{i=1}^{N} \text{UL}_i
> $$
> For two loans $A$ and $B$ with random losses $L_A$ and $L_B$, the portfolio loss variance explicitly includes their covariance:
> $$
> \operatorname{Var}(L_A + L_B) = \operatorname{Var}(L_A) + \operatorname{Var}(L_B) + 2\operatorname{Cov}(L_A, L_B)
> $$

Look at that covariance term $2\operatorname{Cov}(L_A, L_B)$: it explains the entire geometry of portfolio risk!
- If $\operatorname{Cov}(L_A, L_B) = 0$, the loans are independent, so $\text{SD}(L_A + L_B) = \sqrt{\sigma_A^2 + \sigma_B^2} < \sigma_A + \sigma_B$ (diversification reduces portfolio volatility).
- If $\operatorname{Cov}(L_A, L_B) < 0$, the two loans move inversely (for example, an oil-importing road contractor paired with a petroleum exporter), actively offsetting each other's risk.
- If $\operatorname{Cov}(L_A, L_B) > 0$ (for example, a cement manufacturer and its lime supplier moving in tandem with construction demand), joint stress amplifies portfolio volatility back toward the naive sum $\sigma_A + \sigma_B$.

> [!example] Example: Aggregating Portfolio Expected Loss
> A bank holds three corporate loans with the following one-year credit parameters:
> - **Loan A:** $\text{EAD} = \text{Rs. } 200\text{ crore}$, $\text{PD} = 1.0\%$, $\text{LGD} = 45\%$
> - **Loan B:** $\text{EAD} = \text{Rs. } 150\text{ crore}$, $\text{PD} = 2.0\%$, $\text{LGD} = 60\%$
> - **Loan C:** $\text{EAD} = \text{Rs. } 100\text{ crore}$, $\text{PD} = 0.5\%$, $\text{LGD} = 40\%$
>
> Compute the total portfolio exposure and the portfolio Expected Loss.

**Solution:**
We compute each loan's individual Expected Loss using $\text{EL}_i = \text{PD}_i \times \text{EAD}_i \times \text{LGD}_i$:
$$
\begin{aligned}
\text{EL}_A &= 0.010 \times 200 \times 0.45 = \text{Rs. } 0.90\text{ crore} \\
\text{EL}_B &= 0.020 \times 150 \times 0.60 = \text{Rs. } 1.80\text{ crore} \\
\text{EL}_C &= 0.005 \times 100 \times 0.40 = \text{Rs. } 0.20\text{ crore}
\end{aligned}
$$
Summing exposures and expected losses across all three loans:
$$
\begin{aligned}
\text{Total EAD} &= 200 + 150 + 100 = \text{Rs. } 450\text{ crore} \\
\text{EL}_{\text{portfolio}} &= 0.90 + 1.80 + 0.20 = \text{Rs. } 2.90\text{ crore}
\end{aligned}
$$
Because expectation is linear, $\text{Rs. } 2.90\text{ crore}$ is exact regardless of any correlation among Loans A, B, and C. $\blacksquare$

### Joint Probabilities and the CreditMetrics Framework

To calculate true portfolio Unexpected Loss, we must look beyond marginal default probabilities and build the **joint probability distribution** of all combined borrower outcomes. Furthermore, real-world credit portfolios do not only lose value upon outright default; a borrower's credit rating can also be downgraded (widening its credit spread and lowering the loan's mark-to-market value) or upgraded (raising its value).

Even for just two loans, if each can transition among $8$ credit rating grades, there are $8 \times 8 = 64$ combined joint states. For a portfolio of $N$ loans, explicit enumeration explodes exponentially ($8^N$ states). This challenge gave rise to the classic **CreditMetrics** framework (developed by JPMorgan in 1997):

1. **Describe each loan:** Specify tenor, current credit rating, principal amount, and coupon/interest rate.
2. **Adopt a rating transition matrix and horizon:** Choose a common risk horizon (typically one year) and historical transition probabilities across rating grades.
3. **Revalue each loan across all year-end ratings:** Discount promised cash flows using the forward credit spread curve associated with each possible year-end rating (and use recovery value in the default state).
4. **Compute joint transition probabilities:** Under independence, each joint state's probability is the product of individual transition probabilities; under correlation, joint probabilities incorporate borrower dependence.
5. **Aggregate portfolio values per joint state:** Sum the revalued loan amounts inside every joint state to construct the discrete portfolio value distribution.
6. **Extract portfolio risk moments:** Compute the portfolio's mean (expected value) and standard deviation ($\text{UL}$)—or tail quantiles—across the resulting distribution.

For realistic large portfolios where direct state enumeration is impossible, CreditMetrics models correlated outcomes using a **Gaussian copula** combined with **Monte Carlo simulation**.

> [!example] Example: Two-Loan Credit Migration and Joint Distribution Under Independence
> Consider two loans, Loan A and Loan B, each with a face value of $\text{Rs. } 100\text{ crore}$ and $\text{LGD} = 60\%$ (so default value is $\text{Rs. } 40\text{ crore}$). Over a one-year horizon, each loan can transition into three states:
> - **Loan A:** Upgrade ($5\%$, value $\text{Rs. } 104\text{ crore}$), Same rating ($90\%$, value $\text{Rs. } 100\text{ crore}$), Default ($5\%$, value $\text{Rs. } 40\text{ crore}$).
> - **Loan B:** Upgrade ($3\%$, value $\text{Rs. } 102\text{ crore}$), Same rating ($88\%$, value $\text{Rs. } 100\text{ crore}$), Default ($9\%$, value $\text{Rs. } 40\text{ crore}$).
>
> Assuming the two borrowers are **statistically independent**:
> 1. Compute each loan's standalone expected value and standalone standard deviation.
> 2. Construct the $9$-state joint probability distribution of combined portfolio values.
> 3. Compute the portfolio expected value and portfolio standard deviation ($\text{UL}$), and demonstrate the diversification benefit compared to naively summing the individual standard deviations.

**Solution:**
1. **Standalone moments:**
   For Loan A:
   $$
   \begin{aligned}
   E[V_A] &= 0.05(104) + 0.90(100) + 0.05(40) = 5.20 + 90.00 + 2.00 = \text{Rs. } 97.20\text{ crore} \\
   \operatorname{Var}(V_A) &= 0.05(104 - 97.20)^2 + 0.90(100 - 97.20)^2 + 0.05(40 - 97.20)^2 \\
                           &= 2.312 + 7.056 + 163.592 = 172.96 \\
   \sigma_A &= \sqrt{172.96} \approx \text{Rs. } 13.15\text{ crore}
   \end{aligned}
   $$
   For Loan B:
   $$
   \begin{aligned}
   E[V_B] &= 0.03(102) + 0.88(100) + 0.09(40) = 3.06 + 88.00 + 3.60 = \text{Rs. } 94.66\text{ crore} \\
   \operatorname{Var}(V_B) &= 0.03(102 - 94.66)^2 + 0.88(100 - 94.66)^2 + 0.09(40 - 94.66)^2 \\
                           &= 1.616 + 25.094 + 268.894 = 295.604 \\
   \sigma_B &= \sqrt{295.604} \approx \text{Rs. } 17.19\text{ crore}
   \end{aligned}
   $$

2. **Joint $9$-state distribution under independence:**
   Since the borrowers are independent, each joint probability is simply $P(A\text{ state}) \times P(B\text{ state})$, and the combined value is $V_A + V_B$:

   | Joint State (A, B) | Joint Probability | Combined Portfolio Value (Rs. crore) |
   | :--- | :---: | :---: |
   | (Upgrade, Upgrade) | $0.05 \times 0.03 = 0.15\%$ | $104 + 102 = 206$ |
   | (Upgrade, Same) | $0.05 \times 0.88 = 4.40\%$ | $104 + 100 = 204$ |
   | (Upgrade, Default) | $0.05 \times 0.09 = 0.45\%$ | $104 + 40 = 144$ |
   | (Same, Upgrade) | $0.90 \times 0.03 = 2.70\%$ | $100 + 102 = 202$ |
   | (Same, Same) | $0.90 \times 0.88 = 79.20\%$ | $100 + 100 = 200$ |
   | (Same, Default) | $0.90 \times 0.09 = 8.10\%$ | $100 + 40 = 140$ |
   | (Default, Upgrade) | $0.05 \times 0.03 = 0.15\%$ | $40 + 102 = 142$ |
   | (Default, Same) | $0.05 \times 0.88 = 4.40\%$ | $40 + 100 = 140$ |
   | (Default, Default) | $0.05 \times 0.09 = 0.45\%$ | $40 + 40 = 80$ |
   | **Total** | **$100.00\%$** | — |

3. **Portfolio moments and diversification benefit:**
   Summing the probability-weighted values across all nine states (or using linearity of expectation directly) yields:
   $$
   E[V_A + V_B] = E[V_A] + E[V_B] = 97.20 + 94.66 = \text{Rs. } 191.86\text{ crore}
   $$
   Under independence, $\operatorname{Cov}(V_A, V_B) = 0$, so variances add directly:
   $$
   \sigma_{\text{portfolio}} = \sqrt{\operatorname{Var}(V_A) + \operatorname{Var}(V_B)} = \sqrt{172.96 + 295.604} = \sqrt{468.564} \approx \text{Rs. } 21.65\text{ crore}
   $$
   Had we naively added the standalone standard deviations, we would have obtained $\sigma_A + \sigma_B = 13.15 + 17.19 = \text{Rs. } 30.34\text{ crore}$. The difference ($\text{Rs. } 30.34 - 21.65 = \text{Rs. } 8.69\text{ crore}$) is our direct mathematical proof of the **diversification benefit under independence**. $\blacksquare$

What happens if we drop the independence assumption and introduce **positive correlation** between Loan A and Loan B? Probability mass migrates *away* from the off-diagonal offsetting states (such as one upgrading while the other defaults) and concentrates *along the diagonal* (especially the joint default state, pushing simultaneous default well above $0.45\%$). Visually, the portfolio loss distribution flattens and widens, pushing mass into the extreme tail and pulling portfolio $\text{UL}$ back up toward the naive sum $\sigma_A + \sigma_B$.

## Diversification Benefits and Marginal Risk Pricing

Now let's scale our intuition from two loans to hundreds or thousands of loans. When a bank splits a large lending budget across many independent borrowers instead of concentrating it in a handful of big names, what actually changes—and what stays stubbornly unchanged?

### The Granularity Effect

Imagine two banks, Bank A and Bank B, each lending a total of $\text{Rs. } 1\text{ billion}$ ($\text{Rs. } 1{,}000\text{ million}$) to borrowers who all share $\text{PD} = 1\%$ and $\text{LGD} = 40\%$:
- **Bank A** spreads its $\text{Rs. } 1\text{ billion}$ across $1{,}000$ independent small borrowers at $\text{Rs. } 1\text{ million}$ each.
- **Bank B** concentrates its $\text{Rs. } 1\text{ billion}$ in just $10$ large borrowers at $\text{Rs. } 100\text{ million}$ each.

First, compute Expected Loss for both banks: $\text{EL} = 0.01 \times 1{,}000 \times 0.40 = \text{Rs. } 4\text{ million}$. Their Expected Losses are **identical**! Yet intuition screams that Bank A is vastly safer: if one borrower defaults at Bank B, a tenth of the entire book is impaired, whereas even if $10$ borrowers default at Bank A, only $1\%$ of the book is hit.

Mathematically, that intuition is captured by the **granularity effect** acting on *Unexpected Loss*.

> [!theorem] The Granularity Effect
> For a portfolio of $N$ equal-sized exposures with independent, identically distributed (i.i.d.) fractional losses, the variance of the portfolio's percentage loss declines in proportion to $1/N$, and its standard deviation ($\text{UL}$) declines in proportion to $1/\sqrt{N}$:
> $$
> \operatorname{Var}(\text{Portfolio Loss Rate}) \approx \frac{\operatorname{Var}(\text{Single-Loan Loss Rate})}{N}, \qquad \operatorname{SD}(\text{Portfolio Loss Rate}) \approx \frac{\operatorname{SD}(\text{Single-Loan Loss Rate})}{\sqrt{N}}
> $$

For Bank A ($N = 1{,}000$), the fractional loss standard deviation shrinks to roughly $0.13\%$ of total exposure—a tall, narrow, highly predictable loss curve. For Bank B ($N = 10$), the standard deviation is roughly $1.2\%\text{–}1.26\%$ of total exposure—nearly ten times wider! Even in realistic books with low pairwise correlation across similar-sized loans, early diversification drives down portfolio volatility rapidly:

| Number of Loans ($N$) | Portfolio Loss $\text{SD}$ as $\%$ of Total $\text{EAD}$ |
| :---: | :---: |
| $1$ | $9.5\%$ |
| $5$ | $4.6\%$ |
| $20$ | $2.4\%$ |
| $100$ | $1.3\%$ |

*Table: Illustrative decay of portfolio standard deviation with increasing loan count (low pairwise correlation, similar loan sizes).*

### Idiosyncratic vs. Systematic Risk

If adding more independent loans keeps shrinking portfolio volatility, can a bank diversify its Unexpected Loss all the way down to zero by lending to a million borrowers? **No.** Total credit risk always consists of two distinct parts:
1. **Idiosyncratic (firm-specific) risk:** Risks unique to an individual borrower (poor management, factory fire, loss of a key customer). As $N \to \infty$, independent idiosyncratic surprises cancel out and vanish.
2. **Systematic (macroeconomic) risk:** Shared exposure to economy-wide forces (recessions, interest rate hikes, currency shocks). No matter how many thousands of loans a bank holds, a severe macroeconomic downturn lifts default rates across the entire book simultaneously.

This irreducible systematic floor represents the absolute limit of diversification—and it is the exact mathematical foundation of the Vasicek and Basel IRB formulas! In the theoretical limit of an infinitely granular, well-diversified portfolio (where all idiosyncratic risk has been eliminated), the portfolio's $99.9\%$ worst-case loss simplifies cleanly into an additive sum of stressed systematic losses:
$$
\text{Portfolio } 99.9\% \text{ Loss} \approx \sum_{i=1}^{N} \text{EAD}_i \times \text{LGD}_i \times \text{WCDR}_i
$$
Remember the crucial caveat: this elegant simplification holds *only* when no single borrower is large enough to dominate the portfolio.

### Marginal Risk Contribution and Risk-Based Pricing

Now put yourself in the seat of a credit committee deciding how to price a brand-new corporate loan. Should you set the interest rate purely from the loan's cost of funds and its standalone risk ($\text{PD} \times \text{LGD}$)? **No!** What matters to the bank's solvency is how much *additional* Unexpected Loss (and therefore additional equity capital) this loan adds to the *existing* portfolio.

> [!abstract] Definition: Marginal Risk Contribution (MRC)
> The **Marginal Risk Contribution ($\text{MRC}_i$)** measures how much total portfolio risk (Unexpected Loss) changes when loan $i$ is added to or removed from the existing portfolio:
> $$
> \text{MRC}_i \approx \frac{\operatorname{Cov}(\text{Loss}_i, \text{Loss}_{\text{port}})}{\operatorname{SD}(\text{Loss}_{\text{port}})}
> $$

Because $\text{MRC}_i$ depends directly on the covariance between the new loan and the existing book, two loans with identical standalone $\text{PD}$, $\text{EAD}$, and $\text{LGD}$ can require wildly different capital charges—and therefore different minimum interest spreads—depending on whether they diversify the existing portfolio or pile onto an already correlated sector.

> [!example] Example: Risk-Based Loan Pricing Using Marginal Risk Contribution
> A well-diversified bank manages a $\text{Rs. } 5\text{ billion}$ loan portfolio with a $99.9\%$ $\text{VaR}$ of $\text{Rs. } 50\text{ million}$. A new $\text{Rs. } 10\text{ million}$ corporate loan opportunity arrives with $\text{PD} = 2\%$, $\text{LGD} = 45\%$, and a credit spread of $200\text{ bps}$ (generating $\text{Rs. } 200{,}000$ in annual spread income).
> - Evaluated purely on a standalone basis (ignoring portfolio correlation), the implied capital cost appears negligible at $\text{Rs. } 900$.
> - Evaluated via Marginal Risk Contribution at a low portfolio correlation of $\rho = 0.15$, the true marginal portfolio risk (capital) cost is $\text{Rs. } 13{,}500$.
> - If the exact same loan instead belongs to a heavily exposed sector with correlation $\rho = 0.50$, the marginal risk cost scales proportionally to $\text{Rs. } 45{,}000$.
>
> Compute the loan's Expected Loss and compare its net risk-adjusted profit under the low-correlation ($\rho = 0.15$) and high-correlation ($\rho = 0.50$) scenarios.

**Solution:**
First, we compute the loan's annual Expected Loss:
$$
\text{EL} = \text{EAD} \times \text{PD} \times \text{LGD} = 10{,}000{,}000 \times 0.02 \times 0.45 = \text{Rs. } 90{,}000
$$
Subtracting Expected Loss from the $\text{Rs. } 200{,}000$ annual spread income leaves $\text{Rs. } 110{,}000$ before capital charges. Now we deduct the marginal portfolio risk cost in each correlation regime:
- **Low-correlation borrower ($\rho = 0.15$):**
  $$
  \text{Net Risk-Adjusted Profit} = 200{,}000 - 90{,}000 - 13{,}500 = \text{Rs. } 96{,}500
  $$
- **High-correlation sector borrower ($\rho = 0.50$):**
  Because the correlation increases by a factor of $0.50 / 0.15 = 3.33\times$, the marginal risk cost jumps from $\text{Rs. } 13{,}500$ to $\text{Rs. } 45{,}000$:
  $$
  \text{Net Risk-Adjusted Profit} = 200{,}000 - 90{,}000 - 45{,}000 = \text{Rs. } 65{,}000
  $$
Notice how misleading standalone risk pricing ($\text{Rs. } 900$ cost) would have been! Using $\text{MRC}$ reveals that adding a highly correlated exposure severely erodes risk-adjusted profitability—alerting the credit committee to either charge a higher spread to cover the marginal capital cost or decline the loan. $\blacksquare$

> [!warning] Three Critical Misconceptions About Diversification
> 1. **Diversification does NOT reduce Expected Loss:** $\text{EL}$ is a linear average and remains completely unchanged by portfolio structure; diversification only reduces *Unexpected Loss*.
> 2. **A large borrower count does NOT guarantee diversification:** Lending to $100$ real estate developers in the same city can be far riskier than lending to $20$ unrelated businesses across distinct industries.
> 3. **Diversification fails during severe recessions:** In systemic crises, macroeconomic factors dominate and default correlations spike, causing fair-weather diversification benefits to evaporate right when they are needed most.

To keep diversification real rather than illusory, the **Basel Committee** expects banks to actively measure and cap exposure concentrations across **five dimensions**:
1. Individual borrower (single obligor) level (e.g., capping any single borrower at $5\%$ of the portfolio).
2. Industry or economic sector (e.g., capping any single industry at $20\%$).
3. Geographic region.
4. Facility / product type.
5. Counterparty exposure.

---

# 4.3 Advanced Portfolio Risk Concepts

We have seen repeatedly that correlation is the hidden amplifier of portfolio credit risk. Now it is time to formalize *why* defaults cluster during downturns, derive the Vasicek engine behind Basel's capital rules, and confront what happens when diversification breaks down through concentration risk.

## Correlation and Default Dependency

### Why Independence Breaks Down in Downturns

Consider two investment-grade corporate borrowers, Borrower A and Borrower B, each with a one-year $\text{PD}$ of $1\%$. If their defaults were statistically independent, the probability that both fail in the same year would be just $0.01 \times 0.01 = 0.0001 = 0.01\%$—a rare 1-in-$10{,}000$-year event. Yet empirical banking history tells a very different story: during economic recessions, firms in the same country or industry default together far more often than independence would ever predict. If a bank sizes its capital reserves assuming independent defaults, a single recession will wipe out its buffers.

### Structural Default Intuition and the Single-Factor Model

Why do defaults cluster? To model default dependency quantitatively, we turn to the **structural (Merton-style) view of default**: a firm defaults at the horizon date if the market value of its assets falls below a critical threshold (broadly, the face value of its debt obligations). If we normalize firm $i$'s asset return to a standard normal random variable $X_i \sim \mathcal{N}(0, 1)$, then the default condition simply becomes:
$$
\text{Firm } i \text{ defaults} \iff X_i < N^{-1}(\text{PD}_i)
$$
Because $N\bigl(N^{-1}(\text{PD}_i)\bigr) = \text{PD}_i$, this threshold guarantees that each firm has its exact unconditional probability of default $\text{PD}_i$.

Now, why do two firms cross their default thresholds *together*? Because firms do not operate in a vacuum—their asset values respond to a shared macroeconomic environment. (In practice, because firm asset values are not directly observable, risk managers use **equity return correlation** as a practical proxy for asset return correlation.) The **Single-Factor Gaussian Copula Model** decomposes each firm's normalized asset return into a common economy-wide factor and a firm-specific shock.

> [!abstract] Definition: Single-Factor Asset Return Model
> In the single-factor structural model, the normalized asset return $X_i$ of borrower $i$ is given by:
> $$
> X_i = \sqrt{\rho}\, Z + \sqrt{1 - \rho}\, \varepsilon_i
> $$
> where:
> - $Z \sim \mathcal{N}(0, 1)$ is the **common systematic factor** (representing the overall state of the economy, shared across all borrowers),
> - $\varepsilon_i \sim \mathcal{N}(0, 1)$ is the **firm-specific idiosyncratic factor** (independent of $Z$ and independent across firms), and
> - $\rho \in [0, 1]$ is the **asset correlation** between any pair of firms ($\operatorname{Corr}(X_i, X_j) = \rho$ for $i \neq j$).

Think of $\rho$ as a dial controlling systematic linkage:
- At $\rho = 0$, $X_i = \varepsilon_i$: the economy has zero influence, firms are completely independent, and defaults occur randomly.
- At $\rho = 1$, $X_i = Z$: all firms move in perfect lockstep with the economy.
- In practice, corporate asset correlations typically range between $0.12$ and $0.40$. On a scatter plot of two firms' asset returns, increasing $\rho$ squeezes a diffuse cloud of points into a tight diagonal band—making it visually obvious why a severe negative economic shock $Z$ drags many firms below their default thresholds simultaneously.

### Vasicek's Worst-Case Default Rate (WCDR)

Suppose we hold a large, homogeneous portfolio where all idiosyncratic noise $\varepsilon_i$ diversifies away. Conditional on a specific realization of the economic factor $Z$, the default probability of firm $i$ is:
$$
P\bigl(X_i < N^{-1}(\text{PD}) \mid Z\bigr) = P\!\left(\varepsilon_i < \frac{N^{-1}(\text{PD}) - \sqrt{\rho}\, Z}{\sqrt{1 - \rho}}\right) = N\!\left(\frac{N^{-1}(\text{PD}) - \sqrt{\rho}\, Z}{\sqrt{1 - \rho}}\right)
$$
To find the worst-case default rate at confidence level $X$ (say, $X = 99.9\%$), we ask: *what is the worst economic realization $Z$ that occurs with probability $1 - X$?* By symmetry of the standard normal distribution, that adverse left-tail economic shock is $Z = -N^{-1}(X)$. Substituting $Z = -N^{-1}(X)$ flips the minus sign to a plus sign and gives **Vasicek's formula**!

> [!theorem] Vasicek's Worst-Case Default Rate (WCDR) Formula
> In a large homogeneous portfolio with one-year default probability $\text{PD}$ and pairwise asset correlation $\rho$, the **Worst-Case Default Rate ($\text{WCDR}$)** at confidence level $X$ over horizon $T$ is:
> $$
> \text{WCDR}(T, X) = N\!\left(\frac{N^{-1}(\text{PD}) + \sqrt{\rho}\, N^{-1}(X)}{\sqrt{1 - \rho}}\right)
> $$

Check the boundary behavior immediately: when $\rho = 0$, the formula collapses to $\text{WCDR} = N\bigl(N^{-1}(\text{PD})\bigr) = \text{PD}$—there is no systematic clustering, so the worst-case default rate equals the average default rate. As $\rho$ increases, however, $\text{WCDR}$ rises sharply and nonlinearly!

> [!example] Example: Computing Vasicek WCDR and 99.5% Credit VaR
> A bank holds a $\text{Rs. } 10\text{ crore}$ portfolio of small, homogeneous corporate loans with a one-year $\text{PD} = 1\%$, recovery rate $R = 40\%$ ($\text{LGD} = 60\%$), and pairwise asset correlation $\rho = 0.2$. Calculate the Worst-Case Default Rate and the unexpected-loss Credit VaR at a $99.5\%$ confidence level (a $1$-in-$200$-year stress event).

**Solution:**
From standard normal tables, we find the two inverse normal quantiles:
$$
N^{-1}(0.01) = -2.326, \qquad N^{-1}(0.995) = 2.576
$$
Substituting these values along with $\rho = 0.2$ (so $1 - \rho = 0.8$) into Vasicek's formula:
$$
\begin{aligned}
\text{WCDR} &= N\!\left(\frac{-2.326 + \sqrt{0.2} \times 2.576}{\sqrt{0.8}}\right) \\
            &= N\!\left(\frac{-2.326 + 0.4472 \times 2.576}{0.8944}\right) \\
            &= N\!\left(\frac{-2.326 + 1.152}{0.8944}\right) = N(-1.313) \approx 9.5\%
\end{aligned}
$$
Notice that a modest asset correlation of $\rho = 0.2$ amplifies the $1\%$ expected default rate nearly tenfold to a $9.5\%$ worst-case default rate! Finally, the $99.5\%$ unexpected-loss Credit VaR (required capital buffer) is:
$$
\text{Credit VaR}_{99.5\%} = \text{EAD} \times \text{LGD} \times (\text{WCDR} - \text{PD}) = 10 \times 0.60 \times (0.095 - 0.01) = \text{Rs. } 0.51\text{ crore}
$$
Thus, the bank must hold $\text{Rs. } 51\text{ lakh}$ in equity capital to survive a $1$-in-$200$-year credit shock on this portfolio. $\blacksquare$

To appreciate how explosively correlation drives tail risk, examine the sensitivity of $99.9\%$ $\text{WCDR}$ across values of $\rho$ and $\text{PD}$:

| Asset Correlation ($\rho$) | $\text{PD} = 0.1\%$ | $\text{PD} = 0.5\%$ | $\text{PD} = 1.0\%$ | $\text{PD} = 1.5\%$ | $\text{PD} = 2.0\%$ |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **$0.0$** | $0.1\%$ | $0.5\%$ | $1.0\%$ | $1.5\%$ | $2.0\%$ |
| **$0.2$** | $2.8\%$ | $9.1\%$ | $14.6\%$ | $18.9\%$ | $22.6\%$ |
| **$0.4$** | $7.1\%$ | $21.1\%$ | $31.6\%$ | $39.0\%$ | $44.9\%$ |
| **$0.6$** | $13.5\%$ | $38.7\%$ | $54.2\%$ | $63.8\%$ | $70.5\%$ |
| **$0.8$** | $23.3\%$ | $66.3\%$ | $83.6\%$ | $90.8\%$ | $94.4\%$ |

*Table: Sensitivity of $99.9\%$ Worst-Case Default Rate ($\text{WCDR}$) to $\text{PD}$ and asset correlation $\rho$.*

Look down the $\text{PD} = 1.0\%$ column: at $\rho = 0$, $\text{WCDR} = 1.0\%$; at $\rho = 0.2$, it jumps to $14.6\%$; at $\rho = 0.4$, it surges to $31.6\%$; and at $\rho = 0.6$, more than half the portfolio ($54.2\%$) defaults in a $99.9\%$ tail event! Small misestimations in correlation translate into massive capital errors.

### Regulatory Asset Correlation: Corporate vs. Retail

Because asset correlation $\rho$ is notoriously hard to estimate empirically—yet hugely influential for capital—the Basel IRB framework prescribes standardized correlation formulas by asset class.

> [!theorem] Basel Corporate Asset Correlation Formula
> For corporate, sovereign, and bank exposures, Basel specifies asset correlation $\rho$ as a decreasing function of $\text{PD}$:
> $$
> \rho \approx 0.12 \times \bigl(1 + e^{-50 \cdot \text{PD}}\bigr)
> $$

Pause and appreciate how **counterintuitive** this formula looks at first glance: as a firm becomes *riskier* (higher $\text{PD}$), its prescribed correlation $\rho$ actually *falls* (from $0.24$ near $\text{PD} \to 0$ down toward $0.12$ at high $\text{PD}$)! Why would regulators model safer borrowers as *more* correlated than junk-rated borrowers?

The economic rationale is deeply insightful: **high-quality, low-$\text{PD}$ investment-grade firms rarely fail on their own**—they typically survive ordinary setbacks and only default during severe systemic macroeconomic crises, which makes their defaults highly synchronized with the macro factor $Z$ (high $\rho$). Conversely, **high-risk, speculative-grade firms frequently default due to idiosyncratic problems**—mismanagement, fraud, failed products, or losing a major customer—regardless of whether the broader economy is booming or contracting (lower $\rho$).

For retail exposures, Basel assigns fixed correlation parameters because consumer defaults are less tightly synchronized with aggregate corporate cycles (and retail formulas omit the corporate maturity adjustment $\text{MA}$):

| Exposure Type | Asset Correlation ($\rho$) | $\text{WCDR}$ ($\text{PD} = 0.5\%$) | $\text{WCDR}$ ($\text{PD} = 1.0\%$) |
| :--- | :---: | :---: | :---: |
| **Corporate (Basel IRB)** | $\approx 0.12 \times (1 + e^{-50 \cdot \text{PD}})$ | $9.8\%$ | $14.0\%$ |
| **Retail residential mortgage** | $0.15$ (fixed) | $6.3\%$ | $9.1\%$ |
| **Qualifying revolving retail** | $0.04$ (fixed) | $2.1\%$ | $3.0\%$ |

*Table: Basel IRB correlation formulas and illustrative $99.9\%$ WCDR values across corporate and retail asset classes (Source: Hull, Tables 15.6 and 15.7; for Basel corporate WCDR at other PDs: $\text{PD} = 0.1\% \to 3.4\%$, $\text{PD} = 2.0\% \to 19.0\%$).*

> [!example] Example: Retail Residential Mortgage RWA Under Basel IRB vs. Basel I
> A bank holds a $\text{Rs. } 50\text{ crore}$ portfolio of retail residential mortgages with $\text{PD} = 0.5\%$, $\text{LGD} = 20\%$, and the fixed Basel retail mortgage correlation $\rho = 0.15$. Compute the $99.9\%$ Worst-Case Default Rate and the resulting Basel IRB Risk-Weighted Assets ($\text{RWA}$, with no maturity adjustment for retail), and compare with Basel I's flat $50\%$ residential mortgage risk weight.

**Solution:**
Using $N^{-1}(0.005) = -2.576$ and $N^{-1}(0.999) = 3.090$ with $\rho = 0.15$:
$$
\begin{aligned}
\text{WCDR} &= N\!\left(\frac{-2.576 + \sqrt{0.15} \times 3.090}{\sqrt{1 - 0.15}}\right) \\
            &= N\!\left(\frac{-2.576 + 1.197}{0.9220}\right) = N(-1.496) \approx 6.7\%
\end{aligned}
$$
Applying the Basel retail $\text{RWA}$ formula ($\text{RWA} = 12.5 \times \text{EAD} \times \text{LGD} \times (\text{WCDR} - \text{PD})$):
$$
\text{RWA}_{\text{IRB}} = 12.5 \times 50 \times 0.20 \times (0.0674 - 0.005) = 125 \times 0.0624 \approx \text{Rs. } 7.8\text{ crore}
$$
Under the older, non-granular **Basel I** framework, residential mortgages carried a flat $50\%$ risk weight regardless of low $\text{PD}$ or collateral protection, requiring $\text{RWA}_{\text{Basel I}} = 0.50 \times 50 = \text{Rs. } 25\text{ crore}$. Moving to a correlation-aware, risk-sensitive IRB framework slashes $\text{RWA}$ from $\text{Rs. } 25\text{ crore}$ to $\text{Rs. } 7.8\text{ crore}$, rewarding the bank for low-risk, well-collateralized retail lending. $\blacksquare$

### Migration Correlation and Structured Credit (CDOs)

While Vasicek's model is binary (default versus survival), **CreditMetrics** extends correlation modeling across the entire rating spectrum. Instead of a single default cutoff $N^{-1}(\text{PD})$, each rating band is assigned upper and lower standard normal thresholds derived from the inverse normal of the cumulative transition probabilities in the rating transition matrix. Drawing correlated standard normal asset returns $(x_A, x_B)$—with correlation set equal to the firms' equity return correlation—and checking which rating band each draw lands in captures *joint downgrades* as well as joint defaults.

Finally, correlation profoundly reshapes the entire portfolio loss distribution, which directly governs the pricing of structured credit products like **Collateralized Debt Obligations (CDOs)**:
- When default correlation $\rho$ is **low**, portfolio losses cluster tightly near Expected Loss; the junior **equity (first-loss) tranche** almost certainly absorbs routine losses, while the **senior tranches** remain virtually risk-free.
- As default correlation $\rho$ **rises**, the loss distribution develops a much **fatter right tail**—simultaneously increasing the probability of *very few/zero defaults* (good macro states) and the probability of *massive systemic default waves* (crisis states), while leaving $\text{PD}$, $\text{LGD}$, and $\text{EL}$ unchanged.
- Consequently, **higher default correlation raises the value of the equity tranche** (greater chance of escaping with zero defaults) and **lowers the value of senior tranches** (higher risk that systemic defaults wipe out lower subordination layers and hit senior investors).

## Concentration Risk

Diversification is our primary shield against idiosyncratic credit losses—so what happens when diversification is incomplete? We are left exposed to **concentration risk**, which the Basel Committee has identified as the **single most important historical cause of major bank credit failures**.

### Defining Concentration Risk: Name vs. Sector Concentration

> [!abstract] Definition: Credit Concentration Risk
> According to the **Basel Committee**, **credit concentration risk** is any exposure to a single counterparty or group of connected counterparties that is large enough, relative to a bank's capital or overall risk level, that resulting losses could threaten the institution's solvency.

Regulators divide concentration risk into two broad categories:
1. **Name (Single-Obligor) Concentration:** Lending too much money to a single borrower or a group of legally/economically connected borrowers. Name concentration is relatively straightforward to spot directly on a bank's balance sheet.
2. **Sector (or Factor) Concentration:** Spreading exposures across many distinct legal names that nonetheless share a common underlying risk driver—such as a single industry, geographic locality, income group, or macroeconomic factor (like interest rate sensitivity). For instance, if a bank grants housing loans to $50$ different apartment buyers inside the *exact same* residential complex, a single regulatory clearance failure, earthquake, or cyclone impairs all $50$ collateralized properties simultaneously. Because exposures appear split across many borrowers, sector/factor concentration is much subtler and is revealed only through correlation and factor analysis.

### Granularity Risk and Basel Pillar 2

Why do standard Pillar 1 regulatory capital models miss concentration risk? Recall the key mathematical premise behind Vasicek's formula and the Basel Pillar 1 IRB approach: the **Asymptotic Single Risk Factor (ASRF)** assumption of an *infinitely granular* portfolio made up of infinitely many tiny loans, driven by just one macroeconomic factor. Under that idealized assumption, all idiosyncratic risk vanishes completely.

Real bank loan books are never infinitely granular; a handful of giant corporate borrowers can easily dominate portfolio losses. The gap between the idealized infinite-granularity assumption and finite, lumpy real-world books is called **granularity risk** (or name concentration risk). Because Pillar 1 IRB formulas systematically *understate* true Unexpected Loss in concentrated books, regulators rely on **Basel Pillar 2 (Supervisory Review Process)**. Through its **Internal Capital Adequacy Assessment Process (ICAAP)**, each bank must explicitly measure its name and sector concentrations; if material concentration exists, supervisors require a **Pillar 2 capital add-on** on top of the Pillar 1 minimum charge.

### Quantifying Name Concentration: Herfindahl–Hirschman Index (HHI)

To manage name concentration, banks first quantify exposure lumpiness using the **Herfindahl–Hirschman Index ($\text{HHI}$)**.

> [!abstract] Definition: Herfindahl–Hirschman Index (HHI)
> For a portfolio of $N$ obligors with exposures $\text{EAD}_1, \dots, \text{EAD}_N$, the **Herfindahl–Hirschman Index ($\text{HHI}$)** is the sum of squared exposure weights:
> $$
> \text{HHI} = \sum_{i=1}^{N} \left(\frac{\text{EAD}_i}{\text{Total EAD}}\right)^2
> $$

Look at how cleanly $\text{HHI}$ behaves:
- For $N$ equal-sized borrowers, every weight is $1/N$, so $\text{HHI} = N \times (1/N)^2 = 1/N$ (approaching $0$ as the book becomes highly granular).
- If one single borrower dominates the entire portfolio, $\text{HHI} \to 1$.
- A rising $\text{HHI}$ warns risk managers that the Basel Pillar 1 infinite-granularity assumption is increasingly violated.

> [!example] Example: Name Concentration, HHI, and Identical Expected Loss
> Compare two corporate credit portfolios that both have a total lending exposure of $\text{Rs. } 1{,}000\text{ crore}$, average $\text{PD} = 3\%$, and average $\text{LGD} = 45\%$:
> - **Portfolio A:** $100$ equal loans of $\text{Rs. } 10\text{ crore}$ each.
> - **Portfolio B:** $10$ equal loans of $\text{Rs. } 100\text{ crore}$ each.
>
> Compute the Expected Loss, single-default impact, and $\text{HHI}$ for both portfolios, and explain how their Unexpected Loss profiles differ.

**Solution:**
First, calculate the Expected Loss for both portfolios:
$$
\text{EL}_A = \text{EL}_B = 1{,}000 \times 0.03 \times 0.45 = \text{Rs. } 13.5\text{ crore}
$$
Despite having *identical* Expected Losses, their risk structures diverge sharply:
- **Single-default impact:** One default removes $\text{Rs. } 10\text{ crore}$ ($1\%$ of the book) in Portfolio A, versus $\text{Rs. } 100\text{ crore}$ ($10\%$ of the entire book) in Portfolio B.
- **Herfindahl–Hirschman Index ($\text{HHI}$):**
  $$
  \begin{aligned}
  \text{HHI}_A &= 100 \times \left(\frac{10}{1{,}000}\right)^2 = 100 \times (0.01)^2 = 0.01 \\
  \text{HHI}_B &= 10 \times \left(\frac{100}{1{,}000}\right)^2 = 10 \times (0.10)^2 = 0.10
  \end{aligned}
  $$
Portfolio B's $\text{HHI}$ is ten times larger than Portfolio A's. Consequently, while Portfolio A's loss distribution is narrow and tightly peaked around $\text{Rs. } 13.5\text{ crore}$ (low $\text{UL}$), Portfolio B exhibits a wide, heavy-tailed distribution whose $99.9\%$ Unexpected Loss—and capital need—is several times higher. Identical $\text{EL}$ can conceal radically different tail risk! $\blacksquare$

### Sector Concentration and Multi-Factor Models

Although $\text{HHI}$ excels at flagging single-name lumpiness, it has a major blind spot: **$\text{HHI}$ is completely blind to sector concentration.** A bank holding $100$ small loans to $100$ different commercial real estate developers in the same region achieves an impressive $\text{HHI} = 0.01$, yet remains catastrophically exposed to a regional property crash.

To uncover hidden sector and macroeconomic concentrations, banks move beyond single-factor Vasicek models to **multi-factor models** such as **CreditPortfolioView**. Rather than forcing all correlations through one constant $\rho$, multi-factor models condition borrower default probabilities directly on observable macroeconomic variables—including **GDP growth, unemployment rates, interest rates, and exchange rates**—revealing how distinct sectors respond jointly to economic shocks.

> [!example] Example: How Shared Macroeconomic Exposure Generates Positive Default Correlation
> Consider two borrowers—Customer X (medium risk) and Customer Y (high risk)—whose defaults are **conditionally independent** given the state of the economy, but whose default probabilities vary across macroeconomic regimes as follows:
> - **Growth state:** $\text{PD}_X = 2.5\%$, $\text{PD}_Y = 0.75\%$
> - **Normal state:** $\text{PD}_X = 3.0\%$, $\text{PD}_Y = 3.5\%$
> - **Recession state:** $\text{PD}_X = 4.5\%$, $\text{PD}_Y = 5.0\%$
>
> Explain why their *unconditional* default correlation is strictly positive despite conditional independence.

**Solution:**
Even though knowing Customer X defaulted tells us nothing extra about Customer Y *once the economic regime is fixed*, we do not know in advance which macroeconomic regime will occur. Because both $\text{PD}_X$ and $\text{PD}_Y$ rise simultaneously when the economy shifts from growth to normal to recession ($2.5\% \to 3.0\% \to 4.5\%$ for X, and $0.75\% \to 3.5\% \to 5.0\%$ for Y), high-default realizations for X coincide systematically with high-default realizations for Y. Observing a default by X updates our belief that the economy is more likely in a recession, which raises the likelihood that Y defaults as well. Therefore, their unconditional default correlation is strictly positive—demonstrating how shared macroeconomic factor exposure generates sector/factor concentration even across seemingly separate borrowers. $\blacksquare$

### Managing Concentration Risk in Practice

In day-to-day credit risk governance, banks defend against concentration risk through three complementary tools:
1. **Concentration Limits:** Hard policy caps expressed as a percentage of bank capital per individual obligor (or connected group), per industry sector, and per country/region.
2. **Marginal Risk Contribution (MRC) Analysis:** Continuously flagging exposures that add disproportionate portfolio $\text{UL}$ relative to their $\text{EAD}$.
3. **Stress Testing:** Simulating severe, targeted macroeconomic shocks—pushing a vulnerable sector's $\text{PD}$ and correlation upward simultaneously—to quantify potential capital shortfalls and calibrate Pillar 2 concentration buffers inside ICAAP.

> [!example] Example: Commercial Real Estate (CRE) Sector Stress Test
> A bank holds a $\text{Rs. } 8{,}000\text{ crore}$ commercial real estate (CRE) portfolio. Under normal baseline conditions, the sector's average $\text{PD} = 2.5\%$, asset correlation $\rho = 15\%$, and portfolio Unexpected Loss is $\text{Rs. } 560\text{ crore}$. To evaluate sector concentration risk, the bank runs a severe property-crash stress test that shocks CRE $\text{PD}$ upward to $6\%$ and raises sector correlation $\rho$ from $15\%$ to $35\%$, causing Unexpected Loss to jump to $\text{Rs. } 2{,}120\text{ crore}$. Quantify the stressed capital shortfall and explain how it feeds into capital planning.

**Solution:**
Under the property crash scenario, Unexpected Loss surges from the baseline $\text{Rs. } 560\text{ crore}$ to $\text{Rs. } 2{,}120\text{ crore}$, creating an incremental unexpected-loss shock (capital shortfall) of:
$$
\Delta \text{UL} = 2{,}120 - 560 = \text{Rs. } 1{,}560\text{ crore}
$$
This massive $\text{Rs. } 1{,}560\text{ crore}$ surge illustrates how rapidly equity capital can be depleted when sector defaults spike and correlate during a downturn. In capital planning, the bank feeds this stress-test result directly into its **ICAAP**, adding a **Pillar 2 concentration capital add-on** above its baseline Pillar 1 charge so it remains solvent through severe sector-specific crises. $\blacksquare$

## Master Reference Formula Summary

> [!summary] Week 4 Master Formula Sheet
> | Concept | Formula |
> | :--- | :--- |
> | **Hazard Rate / Cumulative PD** | $Q(t) = 1 - e^{-\lambda t}$ |
> | **Market-Implied Hazard Rate** | $\lambda = \dfrac{s(T)}{1 - R}$ |
> | **Exposure at Default ($\text{EAD}$)** | $\text{EAD} = \text{Current Drawn} + \text{LEF} \times \text{Undrawn Commitment}$, $\quad \text{LEF} = \dfrac{b\% - a\%}{100\% - a\%}$ |
> | **Loss Given Default ($\text{LGD}$)** | $\text{LGD} = 1 - R$ |
> | **Downturn LGD ($\text{BLGD}$)** | $\text{BLGD} = 0.08 + 0.92 \times \text{ELGD}$ |
> | **Altman's Z-Score** | $Z = 1.2 X_1 + 1.4 X_2 + 3.3 X_3 + 0.6 X_4 + 0.999 X_5$ |
> | **Expected Loss ($\text{EL}$)** | $\text{EL} = \text{PD} \times \text{EAD} \times \text{LGD}$ (additive across portfolios: $\text{EL}_p = \sum_i \text{EL}_i$) |
> | **Regulatory Capital (Baseline)** | $\text{Capital} = \text{EAD} \times \text{LGD} \times (\text{WCDR} - \text{PD})$ |
> | **Basel IRB RWA (Corporate)** | $\text{RWA} = 12.5 \times \text{EAD} \times \text{LGD} \times (\text{WCDR} - \text{PD}) \times \text{MA}$, $\quad \text{MA} = \dfrac{1 + (M - 2.5)b}{1 - 1.5b}$, $\quad b = [0.11852 - 0.05478 \ln(\text{PD})]^2$ |
> | **Single-Factor Asset Return** | $X_i = \sqrt{\rho}\, Z + \sqrt{1 - \rho}\, \varepsilon_i$ |
> | **Vasicek WCDR** | $\text{WCDR}(T, X) = N\!\left(\dfrac{N^{-1}(\text{PD}) + \sqrt{\rho}\, N^{-1}(X)}{\sqrt{1 - \rho}}\right)$ |
> | **Basel Corporate Correlation** | $\rho \approx 0.12 \times \bigl(1 + e^{-50 \cdot \text{PD}}\bigr)$ |
> | **Granularity Variance Scaling** | $\operatorname{Var}(\text{Portfolio Loss Rate}) \approx \dfrac{\operatorname{Var}(\text{Single-Loan Loss Rate})}{N}$ (i.i.d., equal size) |
> | **Marginal Risk Contribution** | $\text{MRC}_i \approx \dfrac{\operatorname{Cov}(\text{Loss}_i, \text{Loss}_{\text{port}})}{\operatorname{SD}(\text{Loss}_{\text{port}})}$ |
> | **Herfindahl–Hirschman Index** | $\text{HHI} = \sum_{i=1}^{N} \left(\dfrac{\text{EAD}_i}{\text{Total EAD}}\right)^2$ |

---

# 4.4 Applied Lab: PD Model Robustness Under Population Drift

Everything in our credit risk formulas—$\text{EL}$, $\text{WCDR}$, and Basel IRB capital—rests on accurate estimates of $\text{PD}$. Yet in live banking operations, a scorecard or machine learning model trained on historical borrowers faces a harsh real-world adversary: **population drift**. Months or years after deployment, economic conditions shift, borrower demographics change, and underwriting standards evolve, causing the live applicant pool to look systematically different from the development sample. The Week 4 Experiential Learning Lab (*Model Robustness Under Population Drift*) turns this practical modeling challenge into a controlled experiment asking a vital question: **is the model with the highest accuracy on the development sample necessarily the safest one to deploy?**

## Experimental Motivation and Drift Setup

The lab compares PD models across two distinct populations:
- **Development Sample (`scorecard_development_sample.csv`):** The historical population on which a bank develops and validates its $\text{PD}$ models.
- **Drifted Current Sample (`scorecard_current_sample_drifted.csv`):** A separate, later post-deployment population where **credit utilization (`credit_utilization`)** and **debt-to-income ratio (`dti_ratio`)** have drifted upward and **delinquencies (`delinquencies_24m`)** have risen—creating a deliberately more stressed population than the one the models were trained on.

Every model predicts the binary target `default_flag` using eight borrower and loan features: `age`, `monthly_income`, `existing_loans`, `credit_utilization`, `delinquencies_24m`, `employment_years`, `loan_amount`, and `dti_ratio`. Before fitting any models, the lab verifies that population drift is genuine by comparing overall default rates (`default_flag.mean()`) across the two samples and overlaying normalized histograms of key drifted predictors (`credit_utilization` and `dti_ratio`) to visually confirm the upward distributional shift.

## Model Comparison Methodology

To mirror genuine banking deployment—where the future drifted population does not exist when the model is built—the experiment enforces strict anti-leakage discipline:
1. **Development-Only Fitting:** Feature standardization (`StandardScaler`) and all model parameters are fit *exclusively* on `scorecard_development_sample.csv`, then applied untouched to `scorecard_current_sample_drifted.csv`.
2. **Five Diverse Model Families:** The lab trains five classifiers spanning a spectrum from strongly constrained linear models to flexible, high-capacity nonlinear ensembles and neural networks:
   - **Standard Logistic Regression:** `LogisticRegression(C=10.0)` (weak $L_2$ regularization).
   - **Bayesian-Style Strongly Regularized Logistic Regression:** `LogisticRegression(C=0.05)` (strong $L_2$ prior shrinking coefficients toward zero for simplicity).
   - **Random Forest:** `RandomForestClassifier(n_estimators=300, max_depth=6)`.
   - **XGBoost:** `XGBClassifier(n_estimators=300, max_depth=4, learning_rate=0.05)`.
   - **Neural Network (MLP):** `MLPClassifier(hidden_layer_sizes=(32, 16), alpha=1e-4)`.
3. **Robustness Evaluation via AUC Degradation:** Each model's discriminatory power is measured via **ROC-AUC** on both the development sample ($\text{AUC}_{\text{dev}}$) and the drifted current sample ($\text{AUC}_{\text{cur}}$), and models are ranked by their **AUC drop**:
   $$
   \Delta \text{AUC} = \text{AUC}_{\text{dev}} - \text{AUC}_{\text{cur}}
   $$
   Comparing side-by-side bar plots of $\text{AUC}_{\text{dev}}$ versus $\text{AUC}_{\text{cur}}$ directly exposes which model families hold steady under drift and which suffer sharp performance decay.

## Key Modeling Insights and Deployment Trade-Offs

Three core lessons emerge from evaluating credit risk models through a *robustness* lens rather than pure development-sample accuracy:

1. **Development-Sample Accuracy vs. Out-of-Time Robustness:** High-capacity nonlinear models (such as boosted trees, random forests, or neural networks) often achieve the highest $\text{AUC}_{\text{dev}}$ by capturing intricate local interactions in the training data. However, when feature distributions shift into new regions (higher utilization and DTI), those tightly fit boundaries can extrapolate poorly, producing a larger $\Delta \text{AUC}$ than simpler linear models. Selecting a credit model solely on peak development-sample AUC therefore exposes the bank to severe post-deployment risk.
2. **Regularization as Drift Insurance:** The strongly regularized "Bayesian-style" logistic regression (`C=0.05`) intentionally trades away some in-sample development fit in exchange for smoother, more conservative parameter weights. Under population drift, that bias–variance trade-off often pays off by curbing overfitting to historical quirks and preserving stable rank-ordering on stressed borrowers.
3. **Operating Without Future Knowledge (Post-Deployment Monitoring):** In production, a risk team never possesses `scorecard_current_sample_drifted.csv` ahead of time—drift is only detected *after* deployment through continuous monitoring frameworks (such as **Population Stability Index, PSI**, covered in later validation modules). Because future macroeconomic and applicant-pool shifts are inevitable, prudent credit risk governance favors models that combine strong baseline discrimination with regularization, interpretability, and verified stability under stressed or shifted distributions.

---

# Skeleton Index

## 4.1 Components of Credit Risk Models

### The Three Pillars of Credit Loss: PD, EAD, and LGD

**Probability of Default (PD)**
- Define Probability of Default ($\text{PD}$) and explain why it is a property of the borrower rather than of an individual loan facility.
- Define the hazard rate $\lambda$ and derive/state the formula relating cumulative default probability $Q(t)$ to $\lambda$ and horizon $t$; describe how $Q(t)$ behaves as $t$ increases.
- State the formula linking the market-implied hazard rate $\lambda$ to a credit/CDS spread $s(T)$ and recovery rate $R$, and analyze how $\lambda$ and $Q(t)$ respond if $R$ falls for a fixed spread $s(T)$.
- **Worked Example:** (1) A corporate borrower has a constant hazard rate of $\lambda = 1.5\%$ per annum. Compute its cumulative probability of default over $1$-year, $2$-year, and $5$-year horizons. (2) A $5$-year Credit Default Swap (CDS) on another borrower trades at a credit spread of $240\text{ bps}$, and the estimated recovery rate is $R = 40\%$. Calculate the market-implied annual hazard rate $\lambda$ and the implied $1$-year probability of default.
- Contrast market-implied versus empirical approaches to estimating $\text{PD}$ (including rating transition matrices, historical cumulative default tables, retail credit bureau scores/scorecards, and risk-based loan pricing).
- State Altman's Z-Score equation, define each of its five financial ratios $X_1$ through $X_5$, and state its classification risk zones.
- **Worked Example:** A manufacturing firm reports working capital $= \text{Rs. } 170{,}000$, total assets $= \text{Rs. } 670{,}000$, retained earnings $= \text{Rs. } 300{,}000$, operating profit ($\text{EBIT}$) $= \text{Rs. } 60{,}000$, sales $= \text{Rs. } 2{,}200{,}000$, market value of equity $= \text{Rs. } 380{,}000$, and total liabilities $= \text{Rs. } 240{,}000$. Calculate the firm's Altman Z-Score and classify its default risk.

**Exposure at Default (EAD)**
- Define Exposure at Default ($\text{EAD}$) and contrast the difficulty of estimating $\text{EAD}$ for structured term loans versus revolving credit facilities.
- Define the Loan Equivalent Factor ($\text{LEF}$), state the formula for $\text{EAD}$ with undrawn commitments, and state the empirical formula for $\text{LEF}$ in terms of current utilization $a\%$ and default-point utilization $b\%$.
- **Worked Example:** A corporate client has a revolving credit limit of $\text{Rs. } 500\text{ crore}$, of which $\text{Rs. } 250\text{ crore}$ is currently drawn ($50\%$ utilization). Historical bank data for this segment shows that borrowers typically utilize $90\%$ of their sanctioned limit by the time they default. Compute the Loan Equivalent Factor ($\text{LEF}$) and the Exposure at Default ($\text{EAD}$).

**Loss Given Default (LGD)**
- Define Loss Given Default ($\text{LGD}$), explain why it is a property of the specific claim rather than the borrower, and describe how debt seniority affects historical recovery rates.
- Compare the three approaches to measuring $\text{LGD}$: Market LGD, Workout LGD, and Implied Market LGD.
- **Worked Example:** A bank holds a senior secured bond with a face value of $\text{Rs. } 100\text{ crore}$ issued by a defaulted firm. Comparable defaulted bonds trade at $52\%$ of par shortly after default. Under a two-year internal workout, the bank recovers $\text{Rs. } 52\text{ crore}$ gross while incurring $\text{Rs. } 3\text{ crore}$ in legal and recovery costs. Compare the $\text{LGD}$ implications under the Market LGD and Workout LGD approaches.
- Explain procyclicality among $\text{PD}$, $\text{EAD}$, and $\text{LGD}$ during an economic downturn, and illustrate how two borrowers with identical $\text{PD}$ (e.g., vehicle term loan vs. unsecured credit card) can experience vastly different losses in a recession.
- State the Basel / Federal Reserve Downturn LGD ($\text{BLGD}$) formula in terms of through-the-cycle $\text{ELGD}$ and explain its built-in floor effect.

**Putting It Together: Expected Loss and Common Pitfalls**
- State the Expected Loss ($\text{EL}$) formula, distinguish Foundation IRB from Advanced IRB under Basel, and explain how banks operate $\text{PD}$, $\text{EAD}$, and $\text{LGD}$ as strategic levers across different products (such as gold loans vs. housing loans).
- **Worked Example:** A bank holds a corporate loan portfolio with a total Exposure at Default of $\text{Rs. } 1{,}000\text{ crore}$, an average one-year $\text{PD}$ of $1\%$, and an average recovery rate of $50\%$. Calculate the portfolio's Expected Loss.
- Identify and debunk three common misconceptions regarding $\text{PD}$, $\text{EAD}$, and $\text{LGD}$.

### Expected Loss vs. Unexpected Loss and Regulatory Capital

**Two Tiers of Credit Risk Management**
- Distinguish Expected Loss ($\text{EL}$) from Unexpected Loss ($\text{UL}$) conceptually, statistically, and in terms of how banks fund/absorb each tier.
- **Worked Example:** A bank holds a $\text{Rs. } 1{,}000\text{ crore}$ loan portfolio with baseline $\text{PD} = 1\%$ and $\text{LGD} = 50\%$. During a recession in Year $3$, the realized default rate spikes to $3\%$. Calculate the budgeted expected loss, actual realized loss, and unbudgeted unexpected loss deficit, and state how the bank absorbs each portion.

**Why Credit Loss Distributions Differ from Market Risk**
- Compare market risk and credit risk across loss shape, probability distribution, and appropriate $\text{VaR}$ methodology.

**Basel IRB Capital, Vasicek WCDR, and Maturity Adjustment**
- State the Basel IRB regulatory capital formula, the Vasicek $\text{WCDR}$ formula, the Risk-Weighted Assets ($\text{RWA}$) equation, and the corporate Maturity Adjustment ($\text{MA}$ and $b$) equations.
- Explain why equity capital covers only the gap between worst-case loss and expected loss rather than total worst-case loss, and identify the confidence level used under Basel IRB.
- **Worked Example:** A bank holds a $\text{Rs. } 100\text{ crore}$ portfolio of loans to A-rated corporate borrowers with $\text{PD} = 0.1\%$, $\text{LGD} = 60\%$, and average effective maturity $M = 2.5\text{ years}$. Given a $99.9\%$ $\text{WCDR}$ of $3.4\%$, calculate the maturity factor $b$, the Maturity Adjustment $\text{MA}$, the required capital, and the Risk-Weighted Assets ($\text{RWA}$), and compare the $\text{RWA}$ with Basel I and the Basel II Standardized Approach.
- Explain the purpose and mechanics of Basel III's Capital Conservation Buffer and Countercyclical Capital Buffer in addressing procyclicality.

## 4.2 Expected Loss and Portfolio Risk Basics

### Portfolio Aggregation of Risk

**Why Expected Loss Is Additive but Unexpected Loss Is Not**
- Explain mathematically why portfolio $\text{EL}$ is always strictly additive while portfolio $\text{UL}$ is not.
- State the variance formula for the sum of two loans $L_A + L_B$ and analyze the effect of zero, negative, and positive covariance on total portfolio risk.
- **Worked Example:** A bank holds three corporate loans: Loan A ($\text{EAD} = \text{Rs. } 200\text{ crore}$, $\text{PD} = 1.0\%$, $\text{LGD} = 45\%$), Loan B ($\text{EAD} = \text{Rs. } 150\text{ crore}$, $\text{PD} = 2.0\%$, $\text{LGD} = 60\%$), and Loan C ($\text{EAD} = \text{Rs. } 100\text{ crore}$, $\text{PD} = 0.5\%$, $\text{LGD} = 40\%$). Compute the total portfolio exposure and portfolio Expected Loss.

**Joint Probabilities and the CreditMetrics Framework**
- Outline the six steps of the CreditMetrics framework and explain why large correlated portfolios require a Gaussian copula and Monte Carlo simulation rather than explicit state enumeration.
- **Worked Example:** Loan A and Loan B each have a face value of $\text{Rs. } 100\text{ crore}$ and $\text{LGD} = 60\%$ (default value $\text{Rs. } 40\text{ crore}$). Over one year, Loan A has a $5\%$ chance of upgrade (value $\text{Rs. } 104\text{ crore}$), $90\%$ chance of same rating ($\text{Rs. } 100\text{ crore}$), and $5\%$ chance of default ($\text{Rs. } 40\text{ crore}$); Loan B has a $3\%$ chance of upgrade ($\text{Rs. } 102\text{ crore}$), $88\%$ chance of same rating ($\text{Rs. } 100\text{ crore}$), and $9\%$ chance of default ($\text{Rs. } 40\text{ crore}$). Assuming independence, compute standalone expected values and standard deviations, construct the $9$-state joint distribution, compute portfolio expected value and standard deviation, and quantify the diversification benefit.
- Explain how introducing positive correlation shifts probability mass inside a joint transition matrix and alters the shape and $\text{UL}$ of the portfolio loss distribution.

### Diversification Benefits and Marginal Risk Pricing

**The Granularity Effect**
- Explain the granularity effect using the comparison of Bank A ($1{,}000$ independent loans of $\text{Rs. } 1\text{ million}$) vs. Bank B ($10$ loans of $\text{Rs. } 100\text{ million}$), both with $\text{PD} = 1\%$ and $\text{LGD} = 40\%$.
- State how portfolio loss variance and standard deviation scale with the number of equal-sized independent loans $N$.

**Idiosyncratic vs. Systematic Risk**
- Distinguish idiosyncratic risk from systematic risk, explain how each behaves as $N \to \infty$, and state the asymptotic large-portfolio $99.9\%$ loss approximation along with its key validity condition.

**Marginal Risk Contribution and Risk-Based Pricing**
- Define Marginal Risk Contribution ($\text{MRC}_i$), state its formula, and explain why risk-based pricing should use $\text{MRC}$ rather than standalone $\text{PD} \times \text{LGD}$.
- **Worked Example:** A well-diversified bank has a $\text{Rs. } 5\text{ billion}$ portfolio ($99.9\%$ $\text{VaR} = \text{Rs. } 50\text{ million}$) and evaluates a new $\text{Rs. } 10\text{ million}$ loan with $\text{PD} = 2\%$, $\text{LGD} = 45\%$, and a $200\text{ bps}$ spread ($\text{Rs. } 200{,}000$ annual income). Standalone capital cost looks like $\text{Rs. } 900$, whereas marginal portfolio risk cost is $\text{Rs. } 13{,}500$ at correlation $\rho = 0.15$ and $\text{Rs. } 45{,}000$ at correlation $\rho = 0.50$. Compute the loan's Expected Loss and compare net risk-adjusted profit across the two correlation regimes.
- Identify and debunk three misconceptions about credit portfolio diversification.
- List the five portfolio dimensions along which the Basel Committee requires banks to measure and cap concentration risk.

## 4.3 Advanced Portfolio Risk Concepts

### Correlation and Default Dependency

**Why Independence Breaks Down in Downturns**
- Analyze via two $1\%$-$\text{PD}$ investment-grade borrowers how the independent joint default probability compares to empirical downturn default behavior.

**Structural Default Intuition and the Single-Factor Model**
- State and explain the Merton-style structural default condition for a normalized asset return, and identify what market observable is commonly used as a practical proxy for asset return correlation.
- Write the single-factor asset return model, define every symbol, and analyze the boundary cases of asset correlation $\rho$.

**Vasicek's Worst-Case Default Rate (WCDR)**
- Derive/state Vasicek's $\text{WCDR}(T, X)$ formula from the single-factor model and analyze its sensitivity to $\rho$ (including the limiting case $\rho = 0$).
- **Worked Example:** A bank holds a $\text{Rs. } 10\text{ crore}$ homogeneous corporate loan portfolio with one-year $\text{PD} = 1\%$, recovery rate $R = 40\%$, and asset correlation $\rho = 0.2$. Using $N^{-1}(0.01) = -2.326$ and $N^{-1}(0.995) = 2.576$, compute the $99.5\%$ Worst-Case Default Rate and the $99.5\%$ unexpected-loss Credit VaR.

**Regulatory Asset Correlation: Corporate vs. Retail**
- State the Basel IRB corporate asset correlation formula, analyze how $\rho$ varies with $\text{PD}$, and explain the economic rationale behind this relationship.
- Compare Basel IRB asset correlation structures across corporate, retail residential mortgage, and qualifying revolving retail exposures.
- **Worked Example:** A bank holds a $\text{Rs. } 50\text{ crore}$ retail residential mortgage portfolio with $\text{PD} = 0.5\%$, $\text{LGD} = 20\%$, and fixed regulatory correlation $\rho = 0.15$. Compute the $99.9\%$ $\text{WCDR}$ and Basel IRB $\text{RWA}$ (no maturity adjustment), and compare with Basel I's flat $50\%$ residential mortgage risk weight.

**Migration Correlation and Structured Credit (CDOs)**
- Explain how CreditMetrics extends correlation modeling beyond binary default to full rating migrations.
- Analyze how rising default correlation alters the portfolio loss distribution and affects the values of equity (first-loss) versus senior CDO tranches.

### Concentration Risk

**Defining Concentration Risk: Name vs. Sector Concentration**
- State the Basel Committee definition of credit concentration risk and distinguish name (single-obligor) concentration from sector (factor) concentration.

**Granularity Risk and Basel Pillar 2**
- Define granularity risk, analyze how Basel Pillar 1 IRB formulas treat unexpected loss in concentrated portfolios, and explain how Pillar 2 and ICAAP address this gap.

**Quantifying Name Concentration: Herfindahl–Hirschman Index (HHI)**
- Define the Herfindahl–Hirschman Index ($\text{HHI}$), state its formula and bounds, and explain what a rising $\text{HHI}$ signals regarding Basel IRB assumptions.
- **Worked Example:** Compare Portfolio A ($100$ loans $\times$ $\text{Rs. } 10\text{ crore}$) and Portfolio B ($10$ loans $\times$ $\text{Rs. } 100\text{ crore}$), both totaling $\text{Rs. } 1{,}000\text{ crore}$ with average $\text{PD} = 3\%$ and $\text{LGD} = 45\%$. Compute Expected Loss, single-default impact, and $\text{HHI}$ for both portfolios, and compare their Unexpected Loss profiles.

**Sector Concentration and Multi-Factor Models**
- Explain the blind spot of $\text{HHI}$ with respect to sector concentration and explain how multi-factor models (such as CreditPortfolioView) address it.
- **Worked Example:** Customer X and Customer Y are conditionally independent given the macroeconomic state, with default probabilities of $(2.5\%, 0.75\%)$ in Growth, $(3.0\%, 3.5\%)$ in Normal, and $(4.5\%, 5.0\%)$ in Recession. Explain why their unconditional default correlation is non-zero and determine its sign.

**Managing Concentration Risk in Practice**
- Describe the three practical tools banks use to manage concentration risk: concentration limits, marginal risk contribution analysis, and stress testing.
- **Worked Example:** A bank's $\text{Rs. } 8{,}000\text{ crore}$ commercial real estate (CRE) portfolio has a baseline $\text{PD} = 2.5\%$, $\rho = 15\%$, and $\text{UL} = \text{Rs. } 560\text{ crore}$. Under a severe property-crash stress test ($\text{PD} \to 6\%$, $\rho \to 35\%$), $\text{UL}$ rises to $\text{Rs. } 2{,}120\text{ crore}$. Quantify the stressed capital shortfall and explain how it is integrated into capital planning.

## 4.4 Applied Lab: PD Model Robustness Under Population Drift

### Experimental Motivation and Drift Setup
- Describe the two-sample design (`scorecard_development_sample.csv` vs. `scorecard_current_sample_drifted.csv`), list the predictors modeled, and explain how population drift is verified prior to modeling.

### Model Comparison Methodology
- Explain the anti-leakage training protocol, list the five model families benchmarked in the lab, and define the AUC degradation metric used to rank robustness under drift.

### Key Modeling Insights and Deployment Trade-Offs
- Analyze the trade-off between development-sample AUC and out-of-time robustness under population drift, including the role of strong $L_2$ ("Bayesian-style") regularization.
- Discuss how banks should decide between peak-AUC and more robust models when future drift cannot be observed in advance and is only detected post-deployment via monitoring (such as PSI).
