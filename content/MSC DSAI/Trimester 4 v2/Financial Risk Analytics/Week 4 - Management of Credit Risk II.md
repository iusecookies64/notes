# 4.1 Components of Credit Risk Models

Week 3 examined credit risk recognition, classification, provisioning, and accounting after payment distress surfaces. This week turns forward-looking to quantitative risk measurement before defaults occur: decomposing single-loan loss into modular drivers (Section 4.1), aggregating individual exposures into portfolios where correlation limits diversification (Section 4.2), deriving correlated tail losses and concentration charges (Section 4.3), and evaluating empirical default-model stability under population drift (Section 4.4).

## The Three Pillars of Credit Loss: PD, EAD, and LGD

When a bank **sanctions** (formally approves) a credit facility of ₹$1{,}000$ crore and the borrower later defaults (e.g., crossing the $90$-day regulatory delinquency threshold from Week 3), realized loss is rarely a binary $0\%$ or $100\%$ of the sanctioned cap. The borrower may have drawn only part of the limit, and collateral liquidation may recover a substantial fraction of the balance. Credit risk modeling therefore decomposes loss into three distinct pillars—**Probability of Default ($\text{PD}$)**, **Exposure at Default ($\text{EAD}$)**, and **Loss Given Default ($\text{LGD}$)**—separating **borrower solvency** ($\text{PD}$), **facility drawdown structure** ($\text{EAD}$), and **claim and collateral recoverability** ($\text{LGD}$).

### Probability of Default (PD)

In banking terminology, a borrower legally bound to repay debt is an **obligor**, and each individual credit contract (e.g., term loan, working-capital line, vehicle loan) is a **facility**. Because corporate **insolvency** (inability to pay obligations as due) and contractual cross-default clauses typically trigger simultaneous default across all contracts of the same borrower, **$\text{PD}$ is a property of the borrower rather than of an individual facility**.

> [!abstract] Definition: Probability of Default (PD)
> The **Probability of Default ($\text{PD}$)** is the likelihood over a specified horizon (typically one year) that an obligor fails to meet its contractual debt obligations. As an intrinsic borrower characteristic, a single obligor carries the same $\text{PD}$ across all facilities.

For multi-year horizons $t \ge 0$, continuous-time credit modeling tracks the borrower's **hazard rate** (or **default intensity**) $\lambda \ge 0$ ($\text{year}^{-1}$)—the instantaneous annualized conditional default rate over $[t, t + dt]$ given survival to $t$. Under constant $\lambda$, survival probability $S(t)$ satisfies $dS(t)/dt = -\lambda S(t)$ with $S(0) = 1$, giving $S(t) = e^{-\lambda t}$.

> [!abstract] Definition: Hazard Rate and Cumulative Default Probability
> Under a constant hazard rate $\lambda$, survival probability to horizon $t$ is $S(t) = e^{-\lambda t}$ and the **cumulative probability of default** by time $t$, denoted $Q(t)$, is:
> $$
> Q(t) = 1 - e^{-\lambda t}
> $$

As $t$ grows, $Q(t)$ approaches $1$ at a decelerating rate because a borrower can default only once and the surviving cohort shrinks exponentially along $S(t) = e^{-\lambda t}$. Banks obtain $\text{PD}$ and $\lambda$ via two broad methods: **market-implied estimation** (for issuers with traded debt) and **empirical estimation** (for unlisted firms and retail borrowers).

**Market-Implied Estimation (Credit Spreads and CDS).** Large corporations and national governments (**sovereigns**) issue **bonds**—tradable debt contracts promising periodic interest payments (**coupons**) and repayment of **par (face) value** (**principal**) at maturity. A bond's annualized return if held to maturity at its current price is its **yield**. Subtracting the yield on a matching-maturity default-free government bond (the **risk-free rate**) from a corporate bond's yield gives the **credit spread** $s(T)$ for maturity $T$, quoted in **basis points ($\text{bps}$)**, where $1\text{ bp} = 0.01\% = 0.0001$ ($100\text{ bps} = 1\%$). For example, a $5$-year corporate bond yielding $9.40\%$ over a $7.00\%$ government bond carries a $240\text{ bps}$ ($2.40\%$) credit spread. *(Overloaded term: **credit spread** denotes extra yield over a risk-free rate; **interest spread** denotes loan yield minus deposit funding cost; **bid–ask spread** denotes a dealer's buying-vs-selling price gap.)*

Credit spreads are also directly quoted via **Credit Default Swaps ($\text{CDS}$)**—bilateral default-protection contracts tied to a **reference entity**. The **protection buyer** pays an annualized fee $s(T)$ on a **notional** principal amount; if default occurs prior to maturity $T$, the **protection seller** pays the unrecovered fraction $(1 - R)$ of notional, where $R \in [0, 1]$ is the expected **recovery rate**. Equating the annual premium $s(T)$ to the expected annual default payout $\lambda(1 - R)$ yields the market-implied hazard rate.

> [!theorem] Market-Implied Hazard Rate
> Given a credit spread (or $\text{CDS}$ spread) $s(T)$ for horizon $T$ and an expected recovery rate $R$, the market-implied hazard rate $\lambda$ is approximately:
> $$
> \lambda = \frac{s(T)}{1 - R}
> $$

Holding $s(T)$ fixed, lowering the assumed recovery rate $R$ enlarges loss severity $(1 - R)$, which *reduces* the implied hazard rate $\lambda$ (and $Q(t)$): if investors demand the same annual fee despite harsher loss severity per default, the market implies defaults occur less frequently.

> [!example] Example: Computing Cumulative PD and Market-Implied Hazard Rates
> 1. Suppose a corporate borrower has a constant hazard rate of $\lambda = 1.5\%$ per annum. Compute its cumulative probability of default over $1$-year, $2$-year, and $5$-year horizons.
> 2. A $5$-year Credit Default Swap ($\text{CDS}$) on another borrower trades at a credit spread of $240\text{ bps}$ ($2.40\%$), and the estimated recovery rate is $R = 40\%$. Calculate the market-implied annual hazard rate $\lambda$ and the implied $1$-year probability of default.

**Solution:**
1. Using $Q(t) = 1 - e^{-\lambda t}$ with $\lambda = 0.015$:
   $$
   \begin{aligned}
   Q(1) &= 1 - e^{-0.015 \times 1} = 1 - e^{-0.015} \approx 1.49\% \\
   Q(2) &= 1 - e^{-0.015 \times 2} = 1 - e^{-0.030} \approx 2.96\% \\
   Q(5) &= 1 - e^{-0.015 \times 5} = 1 - e^{-0.075} \approx 7.23\%
   \end{aligned}
   $$
   Note that $Q(5) = 7.23\%$ is strictly below naive linear scaling ($5 \times 1.49\% = 7.45\%$) due to survival conditioning.

2. Converting $240\text{ bps} = 0.0240$ with loss severity $1 - R = 1 - 0.40 = 0.60$:
   $$
   \lambda = \frac{s(T)}{1 - R} = \frac{0.0240}{0.60} = 0.04 = 4.0\% \text{ per year}
   $$
   Substituting $\lambda = 0.04$ into $Q(1)$:
   $$
   Q(1) = 1 - e^{-0.04 \times 1} \approx 3.92\%
   $$
   The $240\text{ bps}$ $\text{CDS}$ spread implies a $4.0\%$ annual hazard rate and a $3.92\%$ $1$-year $\text{PD}$. $\blacksquare$

**Empirical Estimation (Historical Tables, Transition Matrices, Scorecards, and Altman's Z-Score).** Borrowers without traded bonds or $\text{CDS}$ rely on historical default data. For rated corporates, **credit rating agencies** (Moody's, S&P, Fitch; $\text{CRISIL}$ in India) classify issuers into **investment-grade** (**Aaa** to **Baa** on Moody's scale) and **speculative-grade** (**Ba** to **Caa–C**), construct discrete-time Markov **rating transition matrices**, and publish historical cumulative default rates:

| Rating | $1\text{ yr}$ | $2\text{ yr}$ | $3\text{ yr}$ | $5\text{ yr}$ | $7\text{ yr}$ |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Aaa** | $0.000\%$ | $0.013\%$ | $0.013\%$ | $0.104\%$ | $0.241\%$ |
| **A** | $0.062\%$ | $0.199\%$ | $0.434\%$ | $0.958\%$ | $1.615\%$ |
| **Baa** | $0.174\%$ | $0.504\%$ | $0.906\%$ | $1.862\%$ | $2.872\%$ |
| **Ba** | $1.110\%$ | $3.071\%$ | $5.371\%$ | $10.065\%$ | $13.911\%$ |
| **B** | $3.904\%$ | $9.274\%$ | $14.723\%$ | $23.869\%$ | $31.774\%$ |
| **Caa–C** | $15.894\%$ | $27.003\%$ | $35.800\%$ | $48.828\%$ | $56.878\%$ |

*Table: Historical cumulative default rates by rating grade (Moody's, $1970\text{–}2013$).*

Default risk accelerates sharply across the investment-grade boundary (**Baa** $\to$ **Ba** jumps $1$-year default rates over sixfold, from $0.174\%$ to $1.110\%$).

For **retail portfolios** (mortgages, auto loans, credit cards), banks use statistical **scorecards** (e.g., logistic regression over income, tenure, property value, location, and **EMI**—Equated Monthly Installment—history) alongside **credit bureaus** ($\text{CICs}$ such as $\text{CIBIL}$ in India) to map score bands to empirical $\text{PD}$s and **risk-based pricing** (e.g., quoting $8.40\%$ for $\text{CIBIL} \ge 800$ vs. $9.15\%$—a $75\text{ bps}$ credit risk premium—for scores $< 700$).

For unrated corporates, **Altman's Z-Score** ($1968$) applies linear discriminant weights to five accounting and market ratios scaled by **Total Assets** (total economic resources owned): **Working Capital** (current assets minus current liabilities, measuring short-term liquidity), **Retained Earnings** (cumulative reinvested profits), **$\text{EBIT}$** (*Earnings Before Interest and Taxes*, core operating profit), **Market Value of Equity** (share price $\times$ shares outstanding) relative to **Book Value of Total Liabilities** (contractual ledger debt—contrasting *market value* vs. *book value*), and **Sales** (annual revenue).

> [!abstract] Definition: Altman's Z-Score
> For a manufacturing firm, **Altman's Z-Score** is:
> $$
> Z = 1.2 X_1 + 1.4 X_2 + 3.3 X_3 + 0.6 X_4 + 0.999 X_5
> $$
> where $X_1 = \dfrac{\text{Working Capital}}{\text{Total Assets}}$, $X_2 = \dfrac{\text{Retained Earnings}}{\text{Total Assets}}$, $X_3 = \dfrac{\text{EBIT}}{\text{Total Assets}}$, $X_4 = \dfrac{\text{Market Value of Equity}}{\text{Book Value of Total Liabilities}}$, and $X_5 = \dfrac{\text{Sales}}{\text{Total Assets}}$.
>
> **Risk Classification Zones:**
> - $Z > 3.0$: Low default risk (safe zone)
> - $1.8 \le Z \le 2.7$: Elevated risk (grey / caution zone)
> - $Z < 1.8$: High default risk (distress zone)

*(Values in $2.7 < Z \le 3.0$ represent an intermediate borderline band between the caution and safe zones.)*

> [!example] Example: Evaluating Corporate Solvency via Altman's Z-Score
> A manufacturing firm reports the following financial figures (in Rs.): working capital $= 170{,}000$, total assets $= 670{,}000$, retained earnings $= 300{,}000$, operating profit ($\text{EBIT}$) $= 60{,}000$, sales $= 2{,}200{,}000$, market value of equity $= 380{,}000$, and total liabilities $= 240{,}000$. Calculate the firm's Altman Z-Score and classify its default risk.

**Solution:**
Computing the five ratios:
$$
\begin{aligned}
X_1 &= \frac{170{,}000}{670{,}000} \approx 0.254, \qquad X_2 = \frac{300{,}000}{670{,}000} \approx 0.448, \qquad X_3 = \frac{60{,}000}{670{,}000} \approx 0.0896 \\
X_4 &= \frac{380{,}000}{240{,}000} \approx 1.583, \qquad X_5 = \frac{2{,}200{,}000}{670{,}000} \approx 3.284
\end{aligned}
$$
Applying the Altman weights:
$$
\begin{aligned}
Z &= 1.2(0.254) + 1.4(0.448) + 3.3(0.0896) + 0.6(1.583) + 0.999(3.284) \\
  &= 0.3048 + 0.6272 + 0.2957 + 0.9498 + 3.2807 \approx 5.46
\end{aligned}
$$
Since $Z = 5.46 > 3.0$, the firm lies in the **safe zone** (low default risk). $\blacksquare$

### Exposure at Default (EAD)

For a structured **term loan**, scheduled principal **amortization** makes future $\text{EAD}$ deterministic along the $\text{EMI}$ schedule. By contrast, for **revolving credit facilities**—**credit cards**, **overdrafts**, and corporate **cash credit accounts** (working-capital lines secured by inventory and receivables)—**asymmetric information** allows distressed borrowers to draw down remaining **undrawn commitments** ($\text{Sanctioned Limit} - \text{Current Drawn Exposure}$) ahead of formal delinquency triggers (such as a quarter of insufficient deposit *credits* relative to withdrawal *debits* on a loan account—distinct from *credit* meaning lending). Estimating $\text{EAD}$ therefore requires a **Loan Equivalent Factor ($\text{LEF}$)**, termed **Credit Conversion Factor ($\text{CCF}$)** in Basel standards.

> [!abstract] Definition: Exposure at Default (EAD) and Loan Equivalent Factor (LEF)
> **Exposure at Default ($\text{EAD}$)** is the expected balance owed at default:
> $$
> \text{EAD} = \text{Current Drawn Exposure} + \bigl(\text{LEF} \times \text{Undrawn Commitment}\bigr)
> $$
> where the **Loan Equivalent Factor ($\text{LEF}$ / $\text{CCF}$)** is the fraction of the undrawn limit expected to be drawn before default. For current utilization $a\%$ and historical utilization at default $b\%$:
> $$
> \text{LEF} = \frac{b\% - a\%}{100\% - a\%}
> $$

At the endpoints, $b = a \implies \text{LEF} = 0$ (zero extra drawdown) and $b = 100 \implies \text{LEF} = 1$ (full limit drawdown). Writing $L$ for the sanctioned limit gives $\text{EAD} = L\cdot\frac{a}{100} + \frac{b-a}{100-a}\cdot L\cdot\frac{100-a}{100} = L\cdot\frac{b}{100}$.

> [!example] Example: Computing EAD for a Revolving Credit Facility
> A corporate client has a revolving credit limit of ₹$500$ crore, of which ₹$250$ crore is currently drawn ($50\%$ utilization). Historical bank data for this segment shows that borrowers typically utilize $90\%$ of their sanctioned limit by the time they default. Compute the Loan Equivalent Factor ($\text{LEF}$) and the Exposure at Default ($\text{EAD}$).

**Solution:**
With $a\% = 50\%$, $b\% = 90\%$, current drawn exposure $= \text{₹}250\text{ crore}$, and undrawn commitment $= 500 - 250 = \text{₹}250\text{ crore}$:
$$
\text{LEF} = \frac{90\% - 50\%}{100\% - 50\%} = \frac{40\%}{50\%} = 80\%
$$
$$
\text{EAD} = 250 + (0.80 \times 250) = 250 + 200 = \text{₹}450\text{ crore}
$$
True exposure at default (₹$450$ crore) is nearly double the current drawn balance (₹$250$ crore). $\blacksquare$

### Loss Given Default (LGD)

Unlike $\text{PD}$ (an obligor property), **$\text{LGD}$ is a property of the specific facility**, governed by pledged **collateral** (assets securing the loan) and legal **seniority** (bankruptcy payout priority). **Secured** lenders hold a direct legal **charge** (lien) on specific assets; **unsecured** lenders hold only a general claim; and **subordinated (junior)** creditors are paid only after **senior** claims are settled in full. For example, in a **syndicated infrastructure loan** (jointly financed by multiple banks), if $\text{SBI}$ holds the first charge on airport land while $\text{HDFC}$ and $\text{ICICI}$ hold junior claims, all three face identical obligor $\text{PD}$ but $\text{HDFC}$ and $\text{ICICI}$ face substantially higher $\text{LGD}$.

> [!abstract] Definition: Loss Given Default (LGD)
> **Loss Given Default ($\text{LGD}$)** is the fraction of $\text{EAD}$ permanently lost after default, net of recoveries and workout expenses:
> $$
> \text{LGD} = 1 - \text{Recovery Rate} = 1 - R
> $$

Empirical corporate bond recoveries decline monotonically down the seniority hierarchy:

| Bond Seniority Class | Average Recovery Rate ($R$) | Implied Average $\text{LGD}$ ($1 - R$) |
| :--- | :---: | :---: |
| **Senior secured** | $52.2\%$ | $47.8\%$ |
| **Senior unsecured** | $37.2\%$ | $62.8\%$ |
| **Senior subordinated** | $31.0\%$ | $69.0\%$ |
| **Subordinated** | $31.4\%$ | $68.6\%$ |
| **Junior subordinated** | $24.7\%$ | $75.3\%$ |

*(The $0.4\%$ inversion between senior subordinated at $31.0\%$ and subordinated at $31.4\%$ reflects finite-sample empirical noise.)*

$\text{LGD}$ is estimated through three methods:
1. **Market LGD:** Inferred from **secondary-market** trading prices of defaulted bonds shortly after default ($\text{LGD} = 1 - \text{Price as fraction of par}$).
2. **Workout LGD:** Used for non-traded bank loans; tracks cash flows collected across the entire legal **workout** (restructuring/liquidation), uses **net** recoveries (**gross** collections minus legal, administrative, and auction costs), and **discounts** delayed cash flows back to the default date (e.g., ₹$49$ crore collected after $2$ years at a $10\%$ discount rate has present value $49/(1.10)^2 \approx \text{₹}40.5\text{ crore}$).
3. **Implied Market LGD:** Backed out from pre-default bond prices or credit spreads via structural/reduced-form pricing models.

> [!example] Example: Comparing Market LGD and Workout LGD
> A bank holds a senior secured bond with a face value of ₹$100$ crore issued by a firm that has just defaulted. Shortly after default, comparable defaulted bonds trade in the market at $52\%$ of par. Alternatively, under an internal workout process lasting two years, the bank collects gross recoveries of ₹$52$ crore but spends ₹$3$ crore in legal and recovery expenses. Compare the $\text{LGD}$ implications under the Market LGD and Workout LGD approaches.

**Solution:**
- **Market LGD:** Secondary trading at $52\%$ of par implies $\text{LGD}_{\text{market}} = 1 - 0.52 = \mathbf{48\%}$ (already embedding market expectations of workout costs and delays).
- **Workout LGD:** Subtracting ₹$3$ crore of workout expenses from ₹$52$ crore gross recovery yields ₹$49$ crore net recovery ($51\%$ undiscounted loss). Discounting those cash flows over the two-year resolution period back to the default date reduces present-value recovery below ₹$49$ crore, yielding **$\text{LGD}_{\text{workout}} > 51\%$**. $\blacksquare$

#### Procyclicality and Downturn LGD

During recessions, $\text{PD}$, $\text{EAD}$, and $\text{LGD}$ deteriorate simultaneously—a business-cycle amplification called **procyclicality**. Rising unemployment spikes $\text{PD}$, borrowers exhaust revolving limits (lifting $\text{EAD}$), and simultaneous collateral auctions depress liquidation prices (spiking $\text{LGD}$). Contrasting two borrowers with identical $\text{CIBIL} > 800$ and ₹$5$ lakh limits: a **secured vehicle term loan** amortizes $\text{EAD}$ downward and retains vehicle resale value, whereas an **unsecured revolving credit card** experiences full limit drawdown and high unsecured workout $\text{LGD}$.

Risk parameters are therefore distinguished across three horizons: **Through-the-Cycle ($\text{TTC}$)** (long-run multi-cycle averages), **Point-in-Time ($\text{PIT}$)** (current macro state), and **Downturn** (stressed recession conditions). Regulatory capital mandates stressed **Downturn LGD ($\text{BLGD}$)** rather than average **Expected LGD ($\text{ELGD}$)**:

> [!theorem] Downturn LGD Formula (Basel / Federal Reserve)
> The stressed **Downturn LGD ($\text{BLGD}$)** is computed from expected through-the-cycle $\text{LGD}$ ($\text{ELGD}$) as:
> $$
> \text{BLGD} = 0.08 + 0.92 \times \text{ELGD}
> $$

This places a $92\%$ weight on $\text{ELGD}$ and an $8\%$ weight on $100\%$ loss, enforcing a hard **$8\%$ loss floor** even when $\text{ELGD} = 0$.

### Putting It Together: Expected Loss and Common Pitfalls

> [!abstract] Definition: Expected Loss (EL)
> The **Expected Loss ($\text{EL}$)** of a credit exposure over a given horizon is:
> $$
> \text{EL} = \text{PD} \times \text{EAD} \times \text{LGD}
> $$

Under the **Basel Committee on Banking Supervision**'s **Internal Ratings-Based ($\text{IRB}$)** framework (introduced under Basel II alongside the external-rating Standardized Approach), validated banks supply internal parameter estimates in two tiers:
- **Foundation IRB ($\text{F-IRB}$):** Bank estimates **$\text{PD}$**; regulator prescribes **$\text{EAD}$** and **$\text{LGD}$**.
- **Advanced IRB ($\text{A-IRB}$):** Bank models **$\text{PD}$**, **$\text{EAD}$**, and **$\text{LGD}$** internally.

Product structures target distinct levers of $\text{EL}$: an Indian **gold loan** caps $\text{EAD}$ at $60\%$–$70\%$ of gold value (leaving a $30\%$–$40\%$ **collateral haircut** to cover **accrued interest** and gold price volatility) and achieves $>95\%$ auction recovery ($\text{LGD} < 5\%$), whereas a **housing loan** minimizes **$\text{PD}$** via strict income underwriting because residential foreclosure is slow.

> [!example] Example: Baseline Portfolio Expected Loss
> A bank holds a corporate loan portfolio with a total Exposure at Default of ₹$1{,}000$ crore. The average one-year probability of default across these borrowers is $1\%$, and the average recovery rate upon default is $50\%$. Calculate the portfolio's Expected Loss.

**Solution:**
With $\text{LGD} = 1 - 0.50 = 0.50$:
$$
\text{EL} = \text{PD} \times \text{EAD} \times \text{LGD} = 0.01 \times 1{,}000 \times 0.50 = \text{₹}5\text{ crore}
$$
This represents $0.5\%$ ($50\text{ bps}$) per year of expected credit cost. $\blacksquare$

> [!warning] Three Common Misconceptions About PD, EAD, and LGD
> 1. **$\text{PD}$ is not Expected Loss:** High-$\text{PD}$ loans can yield minimal $\text{EL}$ when secured by liquid collateral ($\text{LGD} \approx 0$).
> 2. **$\text{EAD}$ is not simply current balance:** Revolving facilities require $\text{LEF}$ ($\text{CCF}$) adjustments for pre-default drawdowns.
> 3. **$\text{LGD}$ is not constant:** It varies sharply across seniority, collateral liquidity, workout expenses, resolution delay, and macro cycles.

## Expected Loss vs. Unexpected Loss and Regulatory Capital

### Two Tiers of Credit Risk Management

**Expected Loss ($\text{EL}$)** is absorbed via **loan pricing** (credit spreads) and routine **loan-loss provisions** (such as Stage 1–3 reserves under Ind $\text{AS}$ / $\text{IFRS}$). **Unexpected Loss ($\text{UL}$)**—losses spiking above $\text{EL}$ during downturns—is absorbed by **shareholder equity capital**.

Consider the ₹$1{,}000$ crore portfolio above (baseline $\text{PD} = 1\%$, $\text{LGD} = 50\%$, budgeted $\text{EL} =$ ₹$5$ crore). If a Year $3$ recession triples the realized default rate to $3\%$ (at $50\%$ $\text{LGD}$), realized loss jumps to:

$$
\text{Actual Loss} = 0.03 \times 1{,}000 \times 0.50 = \text{₹}15\text{ crore}
$$

Pricing and provisions cover ₹$5$ crore, leaving an **unbudgeted deficit of ₹$10$ crore**. Under $\text{Assets (Loans)} = \text{Liabilities (Deposits + Borrowings)} + \text{Equity}$, because depositor liabilities remain fixed, writing down ₹$10$ crore of impaired loans reduces **Shareholders' Equity** rupee-for-rupee by ₹$10$ crore; if unexpected losses exhaust equity, the bank becomes insolvent.

> [!abstract] Definition: Expected Loss vs. Unexpected Loss
> - **Expected Loss ($\text{EL}$):** The deterministic mean (first moment) of the credit loss distribution, covered by **loan pricing** and **provisions**.
> - **Unexpected Loss ($\text{UL}$):** Dispersion and extreme tail deviation above $\text{EL}$, absorbed by **shareholder equity capital**.

### Why Credit Loss Distributions Differ from Market Risk

In **market risk**, **Value at Risk ($\text{VaR}$)**—the loss quantile not exceeded at a given confidence level—is often estimated via the Gaussian **variance–covariance method** because trading returns are roughly symmetric. Credit losses are radically **asymmetric** (upside capped at contractual interest; downside up to $100\%$ of principal), generating a tall spike near zero/small losses and a long, heavy right tail during systemic recessions. Gaussian $\text{VaR}$ therefore severely understates credit insolvency risk.

| Dimension | Market Risk | Credit Risk |
| :--- | :--- | :--- |
| **Loss Shape** | Gains and losses roughly symmetric | Mostly zero or small losses; occasional severe losses |
| **Distribution** | Approximately normal (bell-shaped) | Positively skewed with a tall peak near zero and a fat right tail |
| **$\text{VaR}$ Modeling** | Variance–covariance $\text{VaR}$ works reasonably well | Requires explicit modeling of the skewed loss distribution |

### Basel IRB Capital, Vasicek WCDR, and Maturity Adjustment

**Basel IRB** enforces a **$99.9\%$ one-year confidence level** ($1$-in-$1{,}000$-year survival standard). The $99.9\text{th}$-percentile portfolio default rate is the **Worst-Case Default Rate ($\text{WCDR}$)**, obtained via **Vasicek's formula** (derived in Section 4.3), which shifts the standard normal default threshold $N^{-1}(\text{PD})$ by a $99.9\text{th}$-percentile systemic shock $N^{-1}(0.999) \approx 3.090$ weighted by **asset correlation $\rho \in [0, 1]$**. Equity capital bridges only the unexpected gap $\text{WCDR} - \text{PD}$ (since $\text{EL}$ is already provisioned/priced), while the extreme $0.1\%$ ultra-tail remains residual risk.

For corporate exposures, Basel adds a **Maturity Adjustment ($\text{MA}$)** because longer effective maturities $M$ suffer larger mark-to-market losses from intermediate rating downgrades, with slope $b$ steeper for low-$\text{PD}$ firms (more rating rungs to fall; $M = 1 \implies \text{MA} = 1$). Multiplying capital by $12.5 = 1/0.08$ converts capital into **Risk-Weighted Assets ($\text{RWA}$)** compatible with the $8\%$ minimum capital ratio.

> [!theorem] Basel IRB Regulatory Capital and Risk-Weighted Assets (RWA)
> For an exposure with $\text{EAD}$, $\text{LGD}$, one-year $\text{PD}$, and $99.9\%$ Worst-Case Default Rate $\text{WCDR}$, baseline regulatory capital is:
> $$
> \text{Capital} = \text{EAD} \times \text{LGD} \times (\text{WCDR} - \text{PD})
> $$
> where $\text{WCDR}$ is given by the **Vasicek formula**:
> $$
> \text{WCDR} = N\!\left(\frac{N^{-1}(\text{PD}) + \sqrt{\rho}\, N^{-1}(0.999)}{\sqrt{1 - \rho}}\right)
> $$
> For corporate exposures with effective maturity $M$ (years), **Risk-Weighted Assets ($\text{RWA}$)** incorporate the **Maturity Adjustment ($\text{MA}$)**:
> $$
> \text{RWA} = 12.5 \times \text{EAD} \times \text{LGD} \times (\text{WCDR} - \text{PD}) \times \text{MA}
> $$
> where:
> $$
> \text{MA} = \frac{1 + (M - 2.5)b}{1 - 1.5b}, \qquad b = \bigl[0.11852 - 0.05478 \ln(\text{PD})\bigr]^2
> $$

> [!example] Example: Basel IRB Capital & RWA vs. Older Basel Frameworks
> A bank holds a ₹$100$ crore portfolio of loans to A-rated corporate borrowers with $\text{PD} = 0.1\%$ ($0.001$), $\text{LGD} = 60\%$, and average effective maturity $M = 2.5$ years. Under the Basel corporate correlation formula, the $99.9\%$ $\text{WCDR}$ for $\text{PD} = 0.1\%$ is $3.4\%$. Calculate the maturity factor $b$, the Maturity Adjustment $\text{MA}$, the required capital, and the Risk-Weighted Assets ($\text{RWA}$), and compare the $\text{RWA}$ with Basel I and the Basel II Standardized Approach.

**Solution:**
With $\ln(0.001) \approx -6.9078$:
$$
\begin{aligned}
b &= \bigl[0.11852 - 0.05478(-6.9078)\bigr]^2 = (0.49693)^2 \approx 0.247
\end{aligned}
$$
At $M = 2.5$, $(M - 2.5)b = 0$:
$$
\text{MA} = \frac{1}{1 - 1.5(0.247)} = \frac{1}{0.6295} \approx 1.59
$$
Computing Capital and $\text{RWA}$ (retaining unrounded precision gives $\text{MA} \approx 1.5883$, $\text{Capital} \approx \text{₹}3.145\text{ crore}$, $\text{RWA} \approx \text{₹}39.31\text{ crore}$):
$$
\begin{aligned}
\text{Capital} &= 100 \times 0.60 \times (0.034 - 0.001) \times 1.5886 \approx \text{₹}3.14\text{ crore} \\
\text{RWA}     &= 12.5 \times 100 \times 0.60 \times (0.034 - 0.001) \times 1.59 \approx \text{₹}39.3\text{ crore}
\end{aligned}
$$
Comparing frameworks on the same ₹$100$ crore A-rated book:
- **Basel I:** Flat $100\%$ corporate weight $\implies \text{RWA} =$ **₹$100$ crore** (₹$8.00$ crore capital).
- **Basel II Standardized Approach:** $50\%$ weight for A-rated $\implies \text{RWA} =$ **₹$50$ crore** (₹$4.00$ crore capital).
- **Basel II/III IRB:** Risk-sensitive $\text{RWA} =$ **₹$39.3$ crore** (₹$3.14$ crore capital), eliminating Basel I's incentive to drop safe borrowers in favor of high-yield risky borrowers. $\blacksquare$

> [!note] Counteracting Procyclicality Under Basel III
> Because risk-sensitive $\text{IRB}$ capital rises in downturns as $\text{PD}$s spike, **Basel III** adds two buffers (as percentages of $\text{RWA}$) to prevent recessionary credit crunches:
> 1. **Capital Conservation Buffer ($2.5\%$):** Permanent equity cushion above minimum requirements; dipping into it triggers automatic restrictions on dividends and bonuses to retain earnings.
> 2. **Countercyclical Capital Buffer (up to $2.5\%$):** Time-varying buffer activated during rapid credit booms and released to $0\%$ in recessions to absorb systemic losses.

---

# 4.2 Expected Loss and Portfolio Risk Basics

Section 4.1 modeled single exposures. Scaling up to multi-borrower bank portfolios introduces a fundamental asymmetry between loss moments: **Expected Loss is strictly additive, whereas Unexpected Loss depends on cross-borrower covariance and cannot be summed linearly.**

## Portfolio Aggregation of Risk

### Why Expected Loss Is Additive but Unexpected Loss Is Not

> [!theorem] Additivity of Portfolio Expected Loss vs. Non-Additivity of Unexpected Loss
> For $N$ credit exposures, **Portfolio Expected Loss** is strictly additive regardless of dependence:
> $$
> \text{EL}_{\text{portfolio}} = \sum_{i=1}^{N} \text{EL}_i = \sum_{i=1}^{N} \text{PD}_i \times \text{EAD}_i \times \text{LGD}_i
> $$
> In contrast, **Portfolio Unexpected Loss** (governed by variance/standard deviation or tail quantiles) is **not** additive ($\text{UL}_{\text{portfolio}} \neq \sum_{i=1}^N \text{UL}_i$):
> $$
> \operatorname{Var}(L_A + L_B) = \operatorname{Var}(L_A) + \operatorname{Var}(L_B) + 2\operatorname{Cov}(L_A, L_B)
> $$
> $$
> \operatorname{Var}\!\left(\sum_{i=1}^{N} L_i\right) = \sum_{i=1}^{N} \operatorname{Var}(L_i) + \sum_{i=1}^{N}\sum_{j \neq i} \operatorname{Cov}(L_i, L_j)
> $$

In an $N$-loan portfolio, there are $N$ variance terms versus $N(N-1)$ pairwise covariance terms. For two loans with standalone volatilities $\sigma_A, \sigma_B$:
- **Zero covariance ($\operatorname{Cov} = 0$):** $\text{SD}(L_A + L_B) = \sqrt{\sigma_A^2 + \sigma_B^2} < \sigma_A + \sigma_B$ (pure diversification).
- **Negative covariance ($\operatorname{Cov} < 0$):** Natural hedge (e.g., an oil importer vs. a petroleum exporter), reducing $\text{SD}$ below $\sqrt{\sigma_A^2 + \sigma_B^2}$.
- **Positive covariance ($\operatorname{Cov} > 0$):** Shared sector stress (e.g., a cement producer and its limestone supplier), pushing $\text{SD}$ toward the worst-case sum $\sigma_A + \sigma_B$.

> [!example] Example: Aggregating Portfolio Expected Loss
> A bank holds three corporate loans with the following one-year credit parameters:
> - **Loan A:** $\text{EAD} =$ ₹$200$ crore, $\text{PD} = 1.0\%$, $\text{LGD} = 45\%$
> - **Loan B:** $\text{EAD} =$ ₹$150$ crore, $\text{PD} = 2.0\%$, $\text{LGD} = 60\%$
> - **Loan C:** $\text{EAD} =$ ₹$100$ crore, $\text{PD} = 0.5\%$, $\text{LGD} = 40\%$
>
> Compute the total portfolio exposure and the portfolio Expected Loss.

**Solution:**
Computing standalone Expected Losses:
$$
\begin{aligned}
\text{EL}_A &= 0.010 \times 200 \times 0.45 = \text{₹}0.90\text{ crore} \\
\text{EL}_B &= 0.020 \times 150 \times 0.60 = \text{₹}1.80\text{ crore} \\
\text{EL}_C &= 0.005 \times 100 \times 0.40 = \text{₹}0.20\text{ crore}
\end{aligned}
$$
Summing across the portfolio:
$$
\begin{aligned}
\text{Total EAD} &= 200 + 150 + 100 = \text{₹}450\text{ crore} \\
\text{EL}_{\text{portfolio}} &= 0.90 + 1.80 + 0.20 = \text{₹}2.90\text{ crore}
\end{aligned}
$$
Linearity of expectation makes ₹$2.90$ crore ($0.64\%$ of total $\text{EAD}$) exact regardless of borrower correlation. $\blacksquare$

### Joint Probabilities and the CreditMetrics Framework

Computing portfolio $\text{UL}$ requires the **joint distribution** of borrower outcomes rather than standalone (**marginal**) distributions alone. *(Overloaded terms: **marginal** in probability means a single variable's univariate distribution; in **Marginal Risk Contribution** below, it means incremental derivative impact; **margin** separately denotes trading collateral or profit spread.)*

Moreover, credit portfolios lose or gain **mark-to-market ($\text{MtM}$)** value prior to default via **credit migration**: if an **A**-rated $5$-year loan paying a fixed $8\%$ coupon is downgraded to **Baa** where buyers demand $9.5\%$, discounting remaining $8\%$ coupons at $9.5\%$ pushes market value below par; an upgrade to **Aa** lowers required yield and lifts $\text{MtM}$ value above par.

With $8$ rating grades across $N$ loans, joint states grow exponentially as $8^N$. JPMorgan's **CreditMetrics** ($1997$) computes portfolio migration risk in six steps: (1) specify each loan's **tenor** (remaining maturity), rating, principal, and coupon; (2) select a horizon (typically $1$ year) and transition matrix; (3) revalue each loan at every non-default grade using **forward credit spread curves** and at default as $\text{EAD} \times (1 - \text{LGD})$; (4) obtain joint transition probabilities across states; (5) aggregate revalued portfolio values per joint state; and (6) extract portfolio mean, $\text{SD}$ ($\text{UL}$), and Credit $\text{VaR}$. For large $N$, explicit $8^N$ enumeration is replaced by a **Gaussian copula** (preserving marginal transitions while imposing correlated normal latent returns) and **Monte Carlo simulation**.

> [!example] Example: Two-Loan Credit Migration and Joint Distribution Under Independence
> Consider two loans, Loan A and Loan B, each with a face value of ₹$100$ crore and $\text{LGD} = 60\%$ (so default value is ₹$40$ crore). Over a one-year horizon, each loan can transition into three states:
> - **Loan A:** Upgrade ($5\%$, value ₹$104$ crore), Same rating ($90\%$, value ₹$100$ crore), Default ($5\%$, value ₹$40$ crore).
> - **Loan B:** Upgrade ($3\%$, value ₹$102$ crore), Same rating ($88\%$, value ₹$100$ crore), Default ($9\%$, value ₹$40$ crore).
>
> Assuming the two borrowers are **statistically independent**:
> 1. Compute each loan's standalone expected value and standalone standard deviation.
> 2. Construct the $9$-state joint probability distribution of combined portfolio values.
> 3. Compute the portfolio expected value and portfolio standard deviation ($\text{UL}$), and demonstrate the diversification benefit compared to naively summing the individual standard deviations.

**Solution:**
1. **Standalone moments:**
   $$
   \begin{aligned}
   E[V_A] &= 0.05(104) + 0.90(100) + 0.05(40) = \text{₹}97.20\text{ crore} \\
   \operatorname{Var}(V_A) &= 0.05(104 - 97.20)^2 + 0.90(100 - 97.20)^2 + 0.05(40 - 97.20)^2 = 2.312 + 7.056 + 163.592 = 172.96 \\
   \sigma_A &= \sqrt{172.96} \approx \text{₹}13.15\text{ crore}
   \end{aligned}
   $$
   $$
   \begin{aligned}
   E[V_B] &= 0.03(102) + 0.88(100) + 0.09(40) = \text{₹}94.66\text{ crore} \\
   \operatorname{Var}(V_B) &= 0.03(102 - 94.66)^2 + 0.88(100 - 94.66)^2 + 0.09(40 - 94.66)^2 = 1.616 + 25.094 + 268.894 = 295.604 \\
   \sigma_B &= \sqrt{295.604} \approx \text{₹}17.19\text{ crore}
   \end{aligned}
   $$
2. **Joint $9$-state distribution under independence ($P(A,B) = P(A)P(B)$):**

   | Joint State (A, B) | Joint Probability | Combined Portfolio Value (₹ crore) |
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
   $$
   E[V_A + V_B] = 97.20 + 94.66 = \text{₹}191.86\text{ crore}
   $$
   Since $\operatorname{Cov}(V_A, V_B) = 0$:
   $$
   \sigma_{\text{portfolio}} = \sqrt{172.96 + 295.604} = \sqrt{468.564} \approx \text{₹}21.65\text{ crore}
   $$
   Compared with the naive sum $\sigma_A + \sigma_B = 13.15 + 17.19 = \text{₹}30.34\text{ crore}$, independence reduces $\text{UL}$ by $30.34 - 21.65 =$ **₹$8.69$ crore**. $\blacksquare$

Introducing **positive correlation** leaves marginal probabilities and $E[V_A + V_B]$ unchanged, but shifts probability mass away from off-diagonal offsetting cells (`(Upgrade, Default)`, `(Default, Upgrade)`) onto the main diagonal—raising joint-default mass `(Default, Default)` above $0.45\%$, fattening the lower tail, and pulling $\sigma_{\text{portfolio}}$ upward toward $\sigma_A + \sigma_B$.

## Diversification Benefits and Marginal Risk Pricing

### The Granularity Effect

**Granularity** measures how finely a fixed total exposure is divided across obligors. Comparing two ₹$1$ billion portfolios with $\text{PD} = 1\%$ and $\text{LGD} = 40\%$: **Bank A** ($1{,}000$ independent ₹$1$ million loans) and **Bank B** ($10$ independent ₹$100$ million loans) have identical $\text{EL} = 0.01 \times 1{,}000 \times 0.40 =$ ₹$4$ million, yet one default impairs $0.1\%$ (₹$0.4$M loss) at Bank A versus $10\%$ (₹$40$M loss) at Bank B.

> [!theorem] The Granularity Effect
> For $N$ equal-sized i.i.d. exposures, the variance and standard deviation ($\text{UL}$) of the portfolio percentage loss rate $\bar{L} = \frac{1}{N}\sum_{i=1}^N l_i$ scale as:
> $$
> \operatorname{Var}(\text{Portfolio Loss Rate}) \approx \frac{\operatorname{Var}(\text{Single-Loan Loss Rate})}{N}, \qquad \operatorname{SD}(\text{Portfolio Loss Rate}) \approx \frac{\operatorname{SD}(\text{Single-Loan Loss Rate})}{\sqrt{N}}
> $$

With single-loan $\text{SD} = 0.40\sqrt{0.01 \times 0.99} \approx 3.98\%$, Bank A ($N = 1{,}000$) has $\text{SD} \approx 3.98\% / \sqrt{1{,}000} \approx 0.13\%$ (₹$1.26$ million), whereas Bank B ($N = 10$) has $\text{SD} \approx 3.98\% / \sqrt{10} \approx 1.2\%\text{–}1.26\%$ (₹$12.6$ million). Under realistic low positive pairwise correlation, portfolio $\text{SD}$ declines quickly at first but stalls above pure $1/\sqrt{N}$ decay ($9.5\% \to 1.3\%$ rather than $0.95\%$ at $N=100$):

| Number of Loans ($N$) | Portfolio Loss $\text{SD}$ as $\%$ of Total $\text{EAD}$ |
| :---: | :---: |
| $1$ | $9.5\%$ |
| $5$ | $4.6\%$ |
| $20$ | $2.4\%$ |
| $100$ | $1.3\%$ |

*Table: Illustrative decay of portfolio standard deviation with increasing loan count (low pairwise correlation, similar loan sizes).*

### Idiosyncratic vs. Systematic Risk

If equal-sized loans each have variance $\sigma^2$ and positive average pairwise covariance $\bar{c} > 0$, then as $N \to \infty$:

$$
\operatorname{Var}(\bar{L}) = \frac{N\sigma^2 + N(N - 1)\bar{c}}{N^2} = \frac{\sigma^2}{N} + \left(1 - \frac{1}{N}\right)\bar{c} \xrightarrow{N \to \infty} \bar{c} > 0
$$

This separates credit risk into two components:
1. **Idiosyncratic (firm-specific) risk** ($\sigma^2/N$): Borrower-specific shocks (fraud, operational failure), eliminated asymptotically as $N \to \infty$.
2. **Systematic (macroeconomic) risk** ($\bar{c}$): Common sensitivity to recessions, interest-rate hikes, or currency shocks, establishing the irreducible floor of diversification.

In the asymptotic limit of an **infinitely granular portfolio** driven by a single systematic factor, idiosyncratic variance vanishes and total $99.9\%$ portfolio tail loss becomes additive across exposures—justifying additive Basel $\text{RWA}$ summation:

$$
\text{Portfolio } 99.9\% \text{ Loss} \approx \sum_{i=1}^{N} \text{EAD}_i \times \text{LGD}_i \times \text{WCDR}_i
$$

### Marginal Risk Contribution and Risk-Based Pricing

To price a new loan accurately above **cost of funds** (interest paid on deposits/borrowings), operating expenses, and $\text{EL}$, a **credit committee** must charge for the loan's incremental impact on *total portfolio* $\text{UL}$ rather than its standalone volatility. Differentiating $\operatorname{SD}(\text{Loss}_{\text{port}})$ with respect to exposure $i$ yields **Marginal Risk Contribution ($\text{MRC}_i$)**.

> [!abstract] Definition: Marginal Risk Contribution (MRC)
> The **Marginal Risk Contribution ($\text{MRC}_i$)** measures the incremental change in portfolio standard deviation ($\text{UL}$) attributable to loan $i$:
> $$
> \text{MRC}_i \approx \frac{\operatorname{Cov}(\text{Loss}_i, \text{Loss}_{\text{port}})}{\operatorname{SD}(\text{Loss}_{\text{port}})} = \rho_{i,\text{port}} \times \operatorname{SD}(\text{Loss}_i)
> $$

Under this Euler allocation, $\sum_{i=1}^N \text{MRC}_i = \operatorname{SD}(\text{Loss}_{\text{port}})$ exactly without double-counting, and two loans with identical $\text{PD}$, $\text{EAD}$, and $\text{LGD}$ require sharply different capital spreads depending on their correlation $\rho_{i,\text{port}}$ with the existing portfolio.

> [!example] Example: Risk-Based Loan Pricing Using Marginal Risk Contribution
> A well-diversified bank manages a ₹$5$ billion loan portfolio with a $99.9\%$ $\text{VaR}$ of ₹$50$ million. A new ₹$10$ million corporate loan opportunity arrives with $\text{PD} = 2\%$, $\text{LGD} = 45\%$, and a credit spread of $200\text{ bps}$ (generating ₹$200{,}000$ in annual spread income).
> - Evaluated purely on a standalone basis (ignoring portfolio correlation), the implied capital cost appears negligible at ₹$900$.
> - Evaluated via Marginal Risk Contribution at a low portfolio correlation of $\rho = 0.15$, the true marginal portfolio risk (capital) cost is ₹$13{,}500$.
> - If the exact same loan instead belongs to a heavily exposed sector with correlation $\rho = 0.50$, the marginal risk cost scales proportionally to ₹$45{,}000$.
>
> Compute the loan's Expected Loss and compare its net risk-adjusted profit under the low-correlation ($\rho = 0.15$) and high-correlation ($\rho = 0.50$) scenarios.

**Solution:**
Expected Loss on the ₹$10$ million loan is:
$$
\text{EL} = 10{,}000{,}000 \times 0.02 \times 0.45 = \text{₹}90{,}000
$$
Deducting $\text{EL}$ and the $\text{MRC}$-based marginal capital cost (which scales linearly with $\rho$, $0.50/0.15 = 3.33\times$) from ₹$200{,}000$ spread income:
- **Low-correlation ($\rho = 0.15$):** $\text{Net Risk-Adjusted Profit} = 200{,}000 - 90{,}000 - 13{,}500 = \text{₹}96{,}500$.
- **High-correlation ($\rho = 0.50$):** $\text{Net Risk-Adjusted Profit} = 200{,}000 - 90{,}000 - 45{,}000 = \text{₹}65{,}000$.

Standalone pricing (₹$900$ capital cost $\implies$ ₹$109{,}100$ net profit) severely underprices the concentrated $\rho = 0.50$ loan relative to its true ₹$65{,}000$ risk-adjusted return. $\blacksquare$

> [!warning] Three Critical Misconceptions About Diversification
> 1. **Diversification does NOT reduce Expected Loss:** $\text{EL}$ is linear and invariant to correlation; diversification reduces only $\text{UL}$.
> 2. **A large borrower count does NOT guarantee diversification:** Lending to $100$ developers in one city concentrates exposure to a single regional shock.
> 3. **Diversification fails during severe recessions:** Systemic shocks spike default correlations precisely when buffers are needed.

Accordingly, the **Basel Committee** mandates tracking concentration caps across **five dimensions**: (1) **individual obligor**, (2) **industry/sector**, (3) **geographic region**, (4) **facility/product type**, and (5) **counterparty exposure** (generalizing obligor to derivatives, guarantees, and interbank exposures).

---

# 4.3 Advanced Portfolio Risk Concepts

Section 4.2 established that pairwise covariance and systematic risk limit diversification. This section derives Vasicek's $\text{WCDR}$ formula from a structural default model, examines Basel's corporate vs. retail correlation schedules and $\text{CDO}$ tranching, and quantifies **concentration risk** when asymptotic single-factor assumptions break down.

## Correlation and Default Dependency

### Why Independence Breaks Down in Downturns

Under independence, two borrowers each with $\text{PD} = 1\%$ have a joint default probability of $0.01 \times 0.01 = 0.01\%$ ($1$-in-$10{,}000$ years). Empirically, recessions produce clustered corporate defaults across peers; capital models built on independence underestimate joint insolvency risk.

### Structural Default Intuition and the Single-Factor Model

In a Merton-style structural framework ($\text{Assets} = \text{Debt} + \text{Equity}$), limited-liability shareholders repay debt $D$ at horizon $T$ when asset value $V_T > D$ and default when $V_T < D$. Standardizing firm $i$'s asset return to a latent variable $X_i \sim \mathcal{N}(0, 1)$, firm $i$ defaults iff:

$$
X_i < N^{-1}(\text{PD}_i)
$$

Since $P\bigl(X_i < N^{-1}(\text{PD}_i)\bigr) = \text{PD}_i$, the cutoff $N^{-1}(\text{PD}_i)$ matches firm $i$'s unconditional $\text{PD}_i$ (e.g., $\text{PD}_i = 1\% \implies -2.326$). Because total firm asset values are not continuously traded, **equity return correlation** serves as the observable empirical proxy for latent **asset return correlation**.

> [!abstract] Definition: Single-Factor Asset Return Model
> In the **Single-Factor Gaussian Copula Model**, the normalized asset return $X_i$ of borrower $i$ is:
> $$
> X_i = \sqrt{\rho}\, Z + \sqrt{1 - \rho}\, \varepsilon_i
> $$
> where $Z \sim \mathcal{N}(0, 1)$ is the **common systematic factor**, $\varepsilon_i \sim \mathcal{N}(0, 1)$ is the **idiosyncratic factor** (independent of $Z$ and across all $i$), and $\rho \in [0, 1]$ is the pairwise **asset correlation**.

Direct calculation confirms $\operatorname{Var}(X_i) = \rho\operatorname{Var}(Z) + (1 - \rho)\operatorname{Var}(\varepsilon_i) = 1$ (so $X_i \sim \mathcal{N}(0, 1)$) and $\operatorname{Corr}(X_i, X_j) = \rho\operatorname{Var}(Z) = \rho$ for $i \neq j$. At $\rho = 0$, defaults are independent; at $\rho = 1$, $X_i = Z$ moves identically across all firms; corporate asset correlations typically sit in $[0.12, 0.40]$. Visually, increasing $\rho$ elongates the bivariate $(X_A, X_B)$ density along the positive diagonal, concentrating joint mass in the lower-left simultaneous-default quadrant when $Z \ll 0$.

### Vasicek's Worst-Case Default Rate (WCDR)

Consider an infinitely large, homogeneous portfolio with identical unconditional $\text{PD}$ and pairwise correlation $\rho$. Conditioning on a realized macro state $Z = z$ renders $\varepsilon_i$ independent across firms, yielding the conditional default probability:

$$
p(Z) = P\bigl(X_i < N^{-1}(\text{PD}) \mid Z\bigr) = P\!\left(\varepsilon_i < \frac{N^{-1}(\text{PD}) - \sqrt{\rho}\, Z}{\sqrt{1 - \rho}}\right) = N\!\left(\frac{N^{-1}(\text{PD}) - \sqrt{\rho}\, Z}{\sqrt{1 - \rho}}\right)
$$

By the Law of Large Numbers, the realized portfolio default fraction equals $p(Z)$ almost surely. Since $p(Z)$ decreases monotonically in $Z$, the $X\text{th}$ percentile upper bound of the default rate (where $X \in (0, 1)$ is the scalar confidence level, distinct from $X_i$) corresponds to the $(1 - X)\text{th}$ percentile recession shock $Z = N^{-1}(1 - X) = -N^{-1}(X)$. Substituting $Z = -N^{-1}(X)$ gives Vasicek's formula.

> [!theorem] Vasicek's Worst-Case Default Rate (WCDR) Formula
> In a large homogeneous portfolio with horizon-$T$ default probability $\text{PD}$ and asset correlation $\rho$, the **Worst-Case Default Rate ($\text{WCDR}$)** at confidence level $X$ is:
> $$
> \text{WCDR}(T, X) = N\!\left(\frac{N^{-1}(\text{PD}) + \sqrt{\rho}\, N^{-1}(X)}{\sqrt{1 - \rho}}\right)
> $$

At $\rho = 0$, $\text{WCDR} = \text{PD}$; as $\rho \to 1^-$ (with $X > 1 - \text{PD}$), $\text{WCDR} \to 100\%$.

> [!example] Example: Computing Vasicek WCDR and 99.5% Credit VaR
> A bank holds a ₹$10$ crore portfolio of small, homogeneous corporate loans with a one-year $\text{PD} = 1\%$, recovery rate $R = 40\%$ ($\text{LGD} = 60\%$), and pairwise asset correlation $\rho = 0.2$. Calculate the Worst-Case Default Rate and the unexpected-loss Credit $\text{VaR}$ at a $99.5\%$ confidence level (a $1$-in-$200$-year stress event).

**Solution:**
Using $N^{-1}(0.01) = -2.326$ and $N^{-1}(0.995) = 2.576$ with $\rho = 0.2$:
$$
\begin{aligned}
\text{WCDR} &= N\!\left(\frac{-2.326 + \sqrt{0.2} \times 2.576}{\sqrt{0.8}}\right) = N\!\left(\frac{-2.326 + 1.152}{0.8944}\right) = N(-1.313) \approx 9.5\%
\end{aligned}
$$
Subtracting $\text{PD} = 1\%$ (already covered by $\text{EL} =$ ₹$6$ lakh):
$$
\text{Credit VaR}_{99.5\%} = \text{EAD} \times \text{LGD} \times (\text{WCDR} - \text{PD}) = 10 \times 0.60 \times (0.095 - 0.01) = \text{₹}0.51\text{ crore}
$$
Required unexpected-loss equity capital is ₹$51$ lakh ($8.5\times$ Expected Loss). $\blacksquare$

The sensitivity table below shows how sharply $99.9\%$ $\text{WCDR}$ amplifies with $\rho$:

| Asset Correlation ($\rho$) | $\text{PD} = 0.1\%$ | $\text{PD} = 0.5\%$ | $\text{PD} = 1.0\%$ | $\text{PD} = 1.5\%$ | $\text{PD} = 2.0\%$ |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **$0.0$** | $0.1\%$ | $0.5\%$ | $1.0\%$ | $1.5\%$ | $2.0\%$ |
| **$0.2$** | $2.8\%$ | $9.1\%$ | $14.6\%$ | $18.9\%$ | $22.6\%$ |
| **$0.4$** | $7.1\%$ | $21.1\%$ | $31.6\%$ | $39.0\%$ | $44.9\%$ |
| **$0.6$** | $13.5\%$ | $38.7\%$ | $54.2\%$ | $63.8\%$ | $70.5\%$ |
| **$0.8$** | $23.3\%$ | $66.3\%$ | $83.6\%$ | $90.8\%$ | $94.4\%$ |

*Table: Sensitivity of $99.9\%$ Worst-Case Default Rate ($\text{WCDR}$) to $\text{PD}$ and asset correlation $\rho$.*

### Regulatory Asset Correlation: Corporate vs. Retail

Because $\rho$ is noisy to estimate empirically yet heavily amplifies $\text{WCDR}$, Basel prescribes standardized $\rho$ rules even under $\text{A-IRB}$.

> [!theorem] Basel Corporate Asset Correlation Formula
> For corporate, sovereign, and bank exposures, Basel specifies asset correlation $\rho$ as a decreasing function of $\text{PD}$:
> $$
> \rho \approx 0.12 \times \bigl(1 + e^{-50 \cdot \text{PD}}\bigr)
> $$

*(Exact form: $0.12\frac{1 - e^{-50\cdot\text{PD}}}{1 - e^{-50}} + 0.24\left(1 - \frac{1 - e^{-50\cdot\text{PD}}}{1 - e^{-50}}\right)$, interpolating between $0.24$ and $0.12$.)* Low-$\text{PD}$ blue-chip firms carry higher correlation ($\rho \to 0.24$) because they rarely fail from idiosyncratic shocks and default primarily during systemic downturns; high-$\text{PD}$ speculative firms fail frequently from idiosyncratic causes ($\rho \to 0.12$).

Retail portfolios omit $\text{MA}$ and use fixed correlations: **residential mortgages** carry $\rho = 0.15$ (sensitive to regional housing/unemployment cycles), while **qualifying revolving retail** (credit cards/overdrafts) carry $\rho = 0.04$ (largely idiosyncratic household shocks):

| Exposure Type | Asset Correlation ($\rho$) | $\text{WCDR}$ ($\text{PD} = 0.5\%$) | $\text{WCDR}$ ($\text{PD} = 1.0\%$) |
| :--- | :---: | :---: | :---: |
| **Corporate (Basel $\text{IRB}$)** | $\approx 0.12 \times (1 + e^{-50 \cdot \text{PD}})$ | $9.8\%$ | $14.0\%$ |
| **Retail residential mortgage** | $0.15$ (fixed) | $6.3\%$ | $9.1\%$ |
| **Qualifying revolving retail** | $0.04$ (fixed) | $2.1\%$ | $3.0\%$ |

*Table: Basel IRB correlation formulas and illustrative $99.9\%$ $\text{WCDR}$ values across corporate and retail asset classes (Source: Hull, Tables $15.6$ and $15.7$; Basel corporate $\text{WCDR}$ at other $\text{PD}$s: $0.1\% \to 3.4\%$, $2.0\% \to 19.0\%$). Note: retail $\text{WCDR}$ entries reflect the source summary table; direct substitution of fixed $\rho$ and $N^{-1}(0.999) = 3.090$ into Vasicek's formula yields $\approx 6.7\%$ ($\text{PD} = 0.5\%$) and $\approx 10.3\%$ ($\text{PD} = 1.0\%$) for $\rho = 0.15$, and $\approx 2.3\%$ and $\approx 4.1\%$ for $\rho = 0.04$.*

> [!example] Example: Retail Residential Mortgage RWA Under Basel IRB vs. Basel I
> A bank holds a ₹$50$ crore portfolio of retail residential mortgages with $\text{PD} = 0.5\%$, $\text{LGD} = 20\%$, and the fixed Basel retail mortgage correlation $\rho = 0.15$. Compute the $99.9\%$ Worst-Case Default Rate and the resulting Basel $\text{IRB}$ Risk-Weighted Assets ($\text{RWA}$, with no maturity adjustment for retail), and compare with Basel I's flat $50\%$ residential mortgage risk weight.

**Solution:**
With $N^{-1}(0.005) = -2.576$, $N^{-1}(0.999) = 3.090$, and $\rho = 0.15$:
$$
\text{WCDR} = N\!\left(\frac{-2.576 + \sqrt{0.15} \times 3.090}{\sqrt{1 - 0.15}}\right) = N\!\left(\frac{-2.576 + 1.197}{0.9220}\right) = N(-1.496) \approx 6.74\%
$$
Omitting $\text{MA}$ for retail:
$$
\text{RWA}_{\text{IRB}} = 12.5 \times 50 \times 0.20 \times (0.0674 - 0.005) = 125 \times 0.0624 \approx \text{₹}7.8\text{ crore}
$$
(minimum equity capital $0.08 \times 7.8 \approx$ ₹$0.624$ crore). Under **Basel I**'s flat $50\%$ risk weight, $\text{RWA}_{\text{Basel I}} = 0.50 \times 50 = \text{₹}25\text{ crore}$, so $\text{IRB}$ cuts $\text{RWA}$ by nearly $70\%$. $\blacksquare$

### Migration Correlation and Structured Credit (CDOs)

CreditMetrics extends Vasicek's binary threshold to multi-state ratings by partitioning the standard normal axis at the inverse CDF of **cumulative** row transition probabilities (e.g., $1\%$ Default, $4\%$ Downgrade, $90\%$ Same, $5\%$ Upgrade $\implies$ cutoffs at $N^{-1}(0.01) = -2.33$, $N^{-1}(0.05) = -1.64$, $N^{-1}(0.95) = +1.64$), then drawing correlated normal asset returns (calibrated to equity return correlations) to capture joint upgrades, downgrades, and defaults.

In structured credit, **Collateralized Debt Obligations ($\text{CDOs}$)** pool hundreds of debt exposures and issue prioritized **tranches** *(overloaded term: in project finance, a scheduled disbursement installment; in structured credit, a seniority slice of a pooled portfolio)*. Losses hit from the bottom up via **subordination**: the **equity (first-loss) tranche** (e.g., $0\%$–$3\%$ losses) absorbs initial defaults for the highest yield, followed by **mezzanine** tranches, while **senior tranches** (e.g., $15\%$–$30\%$ attachment) absorb losses only after lower layers wipe out.

Increasing default correlation $\rho$ while holding $\text{PD}$, $\text{LGD}$, and pool $\text{EL}$ fixed widens the loss distribution—raising the probability of **both** extreme systemic crashes and near-zero-default booms:
- **Equity tranche:** Downside is capped once pool losses exceed $3\%$, so fatter crash tails hurt minimally while more zero-default boom states increase expected payouts—**higher $\rho$ increases equity tranche value**.
- **Senior tranche:** Gains nothing from zero-default booms (already fully paid at low losses) but suffers severe principal impairment in systemic crash tails—**higher $\rho$ reduces senior tranche value**.

## Concentration Risk

### Defining Concentration Risk: Name vs. Sector Concentration

> [!abstract] Definition: Credit Concentration Risk
> Per the **Basel Committee**, **credit concentration risk** is any exposure to a single counterparty or group of connected counterparties large enough relative to capital or total risk to threaten bank solvency—historically the single leading cause of major bank credit failures.

Concentration risk splits into:
1. **Name (Single-Obligor) Concentration:** Outsized exposure to one borrower or legally/economically connected group (e.g., parent–subsidiary conglomerates).
2. **Sector (or Factor) Concentration:** Exposure across nominally separate borrowers sharing a common risk factor—such as one industry, regional property market (e.g., $50$ unrelated borrowers buying apartments inside the same residential complex), or interest-rate/commodity driver.

### Granularity Risk and Basel Pillar 2

Under Basel's three-pillar framework (**Pillar 1:** formulaic minimum capital; **Pillar 2:** Supervisory Review Process; **Pillar 3:** Market Discipline), Pillar 1 $\text{IRB}$ relies on the **Asymptotic Single Risk Factor ($\text{ASRF}$)** model: assuming $N \to \infty$ (zero idiosyncratic risk) and a single global factor $Z$. Finite lumpy books violate **Asymptotic** (**granularity risk** / name concentration); clustered exposures violate **Single Risk Factor** (**sector/factor concentration**). Consequently, Pillar 1 $\text{IRB}$ understates $\text{UL}$ in concentrated books, requiring banks to quantify concentrations under Pillar 2's **Internal Capital Adequacy Assessment Process ($\text{ICAAP}$)** and hold **Pillar 2 capital add-ons**.

### Quantifying Name Concentration: Herfindahl–Hirschman Index (HHI)

> [!abstract] Definition: Herfindahl–Hirschman Index (HHI)
> For $N$ obligors with exposures $\text{EAD}_1, \dots, \text{EAD}_N$ and weights $w_i = \text{EAD}_i / \text{Total EAD}$ ($\sum w_i = 1$), the **Herfindahl–Hirschman Index ($\text{HHI}$)** is:
> $$
> \text{HHI} = \sum_{i=1}^{N} \left(\frac{\text{EAD}_i}{\text{Total EAD}}\right)^2
> $$

Bounds satisfy $\text{HHI} \in [1/N, 1]$ ($1/N \to 0$ under equal-sized granularity, $1$ under single-name monopoly; percentage-scale antitrust conventions multiply by $10{,}000$), and $N_{\text{eff}} = 1/\text{HHI}$ gives the effective number of equal-sized borrowers. Rising $\text{HHI}$ signals breakdown of the Pillar 1 $\text{ASRF}$ granularity assumption.

> [!example] Example: Name Concentration, HHI, and Identical Expected Loss
> Compare two corporate credit portfolios that both have a total lending exposure of ₹$1{,}000$ crore, average $\text{PD} = 3\%$, and average $\text{LGD} = 45\%$:
> - **Portfolio A:** $100$ equal loans of ₹$10$ crore each.
> - **Portfolio B:** $10$ equal loans of ₹$100$ crore each.
>
> Compute the Expected Loss, single-default impact, and $\text{HHI}$ for both portfolios, and explain how their Unexpected Loss profiles differ.

**Solution:**
- **Expected Loss:** Identical for both: $\text{EL}_A = \text{EL}_B = 1{,}000 \times 0.03 \times 0.45 = \text{₹}13.5\text{ crore}$.
- **Single-default impact:** One default hits ₹$10$ crore ($1\%$ of book; ₹$4.5$ crore net loss) in Portfolio A vs. ₹$100$ crore ($10\%$ of book; ₹$45$ crore net loss, $>3\times$ annual $\text{EL}$) in Portfolio B.
- **$\text{HHI}$:**
  $$
  \text{HHI}_A = 100 \times (0.01)^2 = 0.01, \qquad \text{HHI}_B = 10 \times (0.10)^2 = 0.10
  $$
Portfolio B's $10\times$ higher $\text{HHI}$ yields a far wider, heavier-tailed loss distribution and substantially higher $99.9\%$ $\text{UL}$ despite identical $\text{EL}$. $\blacksquare$

### Sector Concentration and Multi-Factor Models

$\text{HHI}$ detects name lumpiness but is **completely blind to sector concentration** (e.g., $100$ distinct borrowers yielding $\text{HHI} = 0.01$, all in metropolitan real estate). **Multi-factor models** such as **CreditPortfolioView** model industry/country $\text{PD}$s and transition matrices as econometric functions of observable macro drivers—**$\text{GDP}$ growth**, **unemployment rates**, **interest rates**, and **exchange rates**—capturing joint sector vulnerability. Even when two firms are conditionally independent given the macro state, shared dependence on the economy generates strictly positive unconditional default correlation.

> [!example] Example: How Shared Macroeconomic Exposure Generates Positive Default Correlation
> Consider two borrowers—Customer X (medium risk) and Customer Y (high risk)—whose defaults are **conditionally independent** given the state of the economy, but whose default probabilities vary across macroeconomic regimes as follows:
> - **Growth state:** $\text{PD}_X = 2.5\%$, $\text{PD}_Y = 0.75\%$
> - **Normal state:** $\text{PD}_X = 3.0\%$, $\text{PD}_Y = 3.5\%$
> - **Recession state:** $\text{PD}_X = 4.5\%$, $\text{PD}_Y = 5.0\%$
>
> Explain why their *unconditional* default correlation is strictly positive despite conditional independence.

**Solution:**
Given a known regime $S$, defaults $D_X, D_Y \in \{0, 1\}$ are independent ($\operatorname{Cov}(D_X, D_Y \mid S) = 0$). Unconditionally, $S$ is unobserved and both $\text{PD}_X(S)$ and $\text{PD}_Y(S)$ increase monotonically from Growth to Recession. Observing $D_X = 1$ shifts posterior belief toward Recession, updating $\text{PD}_Y$ upward. By the Law of Total Covariance:
$$
\operatorname{Cov}(D_X, D_Y) = \underbrace{E\bigl[\operatorname{Cov}(D_X, D_Y \mid S)\bigr]}_{=\,0} + \underbrace{\operatorname{Cov}\bigl(\text{PD}_X(S),\, \text{PD}_Y(S)\bigr)}_{>\,0} > 0
$$
Comonotonic macro sensitivity induces strictly positive unconditional default correlation. $\blacksquare$

### Managing Concentration Risk in Practice

Banks control concentration using three complementary levers: (1) **concentration limits** (hard exposure caps as a percentage of equity capital per obligor/group, sector, and geography), (2) **$\text{MRC}$ analysis**, and (3) **stress testing** (jointly shocking sector $\text{PD}$ and $\rho$ to calibrate Pillar 2 $\text{ICAAP}$ add-ons)—crucial in cyclical sectors like **Commercial Real Estate ($\text{CRE}$)**.

> [!example] Example: Commercial Real Estate (CRE) Sector Stress Test
> A bank holds a ₹$8{,}000$ crore commercial real estate ($\text{CRE}$) portfolio. Under normal baseline conditions, the sector's average $\text{PD} = 2.5\%$, asset correlation $\rho = 15\%$, and portfolio Unexpected Loss is ₹$560$ crore. To evaluate sector concentration risk, the bank runs a severe property-crash stress test that shocks $\text{CRE}$ $\text{PD}$ upward to $6\%$ and raises sector correlation $\rho$ from $15\%$ to $35\%$, causing Unexpected Loss to jump to ₹$2{,}120$ crore. Quantify the stressed capital shortfall and explain how it feeds into capital planning.

**Solution:**
The simultaneous shock ($\text{PD}: 2.5\% \to 6\%$, $\rho: 15\% \to 35\%$) generates a stressed capital shortfall of:
$$
\Delta \text{UL} = 2{,}120 - 560 = \text{₹}1{,}560\text{ crore}
$$
This ₹$1{,}560$ crore incremental requirement enters the bank's **$\text{ICAAP}$** to size a **Pillar $2$ concentration capital add-on** above Pillar 1 minimums or prompt stricter $\text{CRE}$ exposure caps. $\blacksquare$

## Master Reference Formula Summary

> [!summary] Week 4 Master Formula Sheet
> | Concept | Formula |
> | :--- | :--- |
> | **Hazard Rate / Cumulative $\text{PD}$** | $Q(t) = 1 - e^{-\lambda t}$ |
> | **Market-Implied Hazard Rate** | $\lambda = \dfrac{s(T)}{1 - R}$ |
> | **Exposure at Default ($\text{EAD}$)** | $\text{EAD} = \text{Current Drawn} + \text{LEF} \times \text{Undrawn Commitment}$, $\quad \text{LEF} = \dfrac{b\% - a\%}{100\% - a\%}$ |
> | **Loss Given Default ($\text{LGD}$)** | $\text{LGD} = 1 - R$ |
> | **Downturn $\text{LGD}$ ($\text{BLGD}$)** | $\text{BLGD} = 0.08 + 0.92 \times \text{ELGD}$ |
> | **Altman's Z-Score** | $Z = 1.2 X_1 + 1.4 X_2 + 3.3 X_3 + 0.6 X_4 + 0.999 X_5$ |
> | **Expected Loss ($\text{EL}$)** | $\text{EL} = \text{PD} \times \text{EAD} \times \text{LGD}$ (additive across portfolios: $\text{EL}_p = \sum_i \text{EL}_i$) |
> | **Regulatory Capital (Baseline)** | $\text{Capital} = \text{EAD} \times \text{LGD} \times (\text{WCDR} - \text{PD})$ |
> | **Basel $\text{IRB}$ $\text{RWA}$ (Corporate)** | $\text{RWA} = 12.5 \times \text{EAD} \times \text{LGD} \times (\text{WCDR} - \text{PD}) \times \text{MA}$, $\quad \text{MA} = \dfrac{1 + (M - 2.5)b}{1 - 1.5b}$, $\quad b = [0.11852 - 0.05478 \ln(\text{PD})]^2$ |
> | **Single-Factor Asset Return** | $X_i = \sqrt{\rho}\, Z + \sqrt{1 - \rho}\, \varepsilon_i$ |
> | **Vasicek $\text{WCDR}$** | $\text{WCDR}(T, X) = N\!\left(\dfrac{N^{-1}(\text{PD}) + \sqrt{\rho}\, N^{-1}(X)}{\sqrt{1 - \rho}}\right)$ |
> | **Basel Corporate Correlation** | $\rho \approx 0.12 \times \bigl(1 + e^{-50 \cdot \text{PD}}\bigr)$ |
> | **Granularity Variance Scaling** | $\operatorname{Var}(\text{Portfolio Loss Rate}) \approx \dfrac{\operatorname{Var}(\text{Single-Loan Loss Rate})}{N}$ (i.i.d., equal size) |
> | **Marginal Risk Contribution** | $\text{MRC}_i \approx \dfrac{\operatorname{Cov}(\text{Loss}_i, \text{Loss}_{\text{port}})}{\operatorname{SD}(\text{Loss}_{\text{port}})}$ |
> | **Herfindahl–Hirschman Index** | $\text{HHI} = \sum_{i=1}^{N} \left(\dfrac{\text{EAD}_i}{\text{Total EAD}}\right)^2$ |

---

# 4.4 Applied Lab: PD Model Robustness Under Population Drift

Portfolio capital equations take $\text{PD}$ as given, yet for retail and $\text{SME}$ books $\text{PD}$ is estimated empirically from historical cohorts. In production, macro shifts, inflation, and changes in **underwriting standards** (approval cutoffs on income, credit scores, and debt limits) cause **population drift** (covariate/dataset shift). The Week 4 lab tests **out-of-time** robustness (evaluating on a chronologically later cohort) to determine whether peak development-sample accuracy translates to deployment safety.

## Experimental Motivation and Drift Setup

The experiment compares two datasets sharing **eight features** (`age`, `monthly_income`, `existing_loans`, `credit_utilization`, `delinquencies_24m`, `employment_years`, `loan_amount`, `dti_ratio`) predicting binary `default_flag`:

- **Development Sample (`scorecard_development_sample.csv`):** Historical training cohort.
- **Drifted Current Sample (`scorecard_current_sample_drifted.csv`):** Later cohort with upward stress shifts in three warning variables:
  - **`credit_utilization`:** Drawn balance relative to revolving credit limit.
  - **`dti_ratio` (Debt-to-Income Ratio):** Total monthly debt obligations ($\text{EMIs}$ + minimum card dues) divided by gross monthly income.
  - **`delinquencies_24m`:** Count of late/missed payments over the past $24$ months.

Prior to modeling, drift is verified empirically by comparing mean default rates (`default_flag.mean()`) and overlaying normalized histograms of `credit_utilization` and `dti_ratio` across samples.

## Model Comparison Methodology

To prevent **data leakage**, the lab enforces a strict three-part protocol:

1. **Development-Only Fitting:** `StandardScaler` and all classifiers are fit exclusively on `scorecard_development_sample.csv` and applied frozen to `scorecard_current_sample_drifted.csv`.
2. **Five Diverse Model Families:**
   - **Standard Logistic Regression:** `LogisticRegression(C=10.0)` (weak $L_2$ penalty; in scikit-learn, $C$ is inverse regularization strength).
   - **Bayesian-Style Regularized Logistic Regression:** `LogisticRegression(C=0.05)` (strong $L_2$ penalty, equivalent to MAP estimation under a tight zero-mean Gaussian prior).
   - **Random Forest:** `RandomForestClassifier(n_estimators=300, max_depth=6)`.
   - **XGBoost:** `XGBClassifier(n_estimators=300, max_depth=4, learning_rate=0.05)`.
   - **Neural Network ($\text{MLP}$):** `MLPClassifier(hidden_layer_sizes=(32, 16), alpha=1e-4)`.
3. **Robustness Evaluation via $\text{AUC}$ Degradation:** Separating *calibration* (probability accuracy) from *discrimination* (rank-ordering), models are evaluated via **$\text{ROC-AUC}$** degradation:
   $$
   \Delta \text{AUC} = \text{AUC}_{\text{dev}} - \text{AUC}_{\text{cur}}
   $$
   Larger $\Delta \text{AUC}$ indicates greater rank-order decay under drift.

## Key Modeling Insights and Deployment Trade-Offs

1. **Development-Sample Accuracy vs. Out-of-Time Robustness:** High-capacity nonlinear models (`XGBClassifier`, `RandomForestClassifier`, `MLPClassifier`) often achieve higher $\text{AUC}_{\text{dev}}$ by memorizing complex local splits, but extrapolate poorly when `credit_utilization` and `dti_ratio` move beyond training bounds (tree ensembles output piecewise-constant plateaus outside terminal training splits), resulting in larger $\Delta \text{AUC}$ than smooth linear log-odds models.
2. **Regularization as Drift Insurance:** Strong $L_2$ regularization (`C=0.05`) trades slight in-sample fit for shrunk weights, preventing overfitting to historical noise and preserving out-of-time rank stability under stress.
3. **Post-Deployment Monitoring Without Future Labels:** Production teams detect live drift post-launch via the **Population Stability Index ($\text{PSI}$)**—comparing binned score shares (e.g., deciles) between development and live populations via a symmetric divergence metric—and diagnose feature-level shifts via the **Characteristic Stability Index ($\text{CSI}$)** on individual inputs such as `dti_ratio` or `credit_utilization`. Credit governance favors models combining competitive discrimination, strong regularization, interpretability, and verified stability under drift.

Week 4 decomposed single-loan credit loss ($\text{PD}$, $\text{EAD}$, $\text{LGD}$), derived portfolio aggregation, Vasicek $\text{WCDR}$, $\text{CDO}$ tranching, and Pillar 2 concentration risk ($\text{HHI}$, multi-factor macro dependence), and benchmarked $\text{PD}$ model drift. **Week 5 (Management of Credit Risk III)** develops the dynamic $\text{PD}$ and credit-transfer modeling frameworks—comparing structural vs. reduced-form philosophies, Markov rating migration, Merton option-theoretic default and $\text{CDS}$ pricing, and retail origination/behavioural scoring with profit-optimal approval cut-offs.

---

# Skeleton Index

## 4.1 Components of Credit Risk Models

### The Three Pillars of Credit Loss: PD, EAD, and LGD

**Probability of Default (PD)**
- Explain why decomposing credit loss into $\text{PD}$, $\text{EAD}$, and $\text{LGD}$ prevents analytical errors relative to treating sanctioned limits as binary losses.
- Define obligor, facility, insolvency, and Probability of Default ($\text{PD}$), and explain why $\text{PD}$ is treated as an obligor property rather than a facility property.
- Define the hazard rate $\lambda$ and survival probability $S(t)$, derive cumulative probability of default $Q(t)$ under constant $\lambda$, and describe its curvature as $t$ grows.
- Define bond coupons, par/face value, principal, yield, risk-free rate, basis points ($\text{bps}$), and credit spread $s(T)$, and contrast the overloaded meanings of *spread* in finance.
- Define a Credit Default Swap ($\text{CDS}$), identify its parties and cash flows, and state its purpose.
- State the market-implied hazard rate formula linking $\lambda$, $s(T)$, and $R$, explain its break-even intuition, and analyze how $\lambda$ and $Q(t)$ respond when $R$ changes at fixed $s(T)$.
- **Worked Example:** (1) Suppose a corporate borrower has a constant hazard rate of $\lambda = 1.5\%$ per annum. Compute its cumulative probability of default over $1$-year, $2$-year, and $5$-year horizons. (2) A $5$-year Credit Default Swap ($\text{CDS}$) on another borrower trades at a credit spread of $240\text{ bps}$ ($2.40\%$), and the estimated recovery rate is $R = 40\%$. Calculate the market-implied annual hazard rate $\lambda$ and the implied $1$-year probability of default.
- Contrast market-implied vs. empirical $\text{PD}$ estimation, explaining credit rating agencies (investment-grade vs. speculative-grade), transition matrices, historical cumulative default tables, retail scorecards, credit bureaus ($\text{CIC}$/$\text{CIBIL}$), $\text{EMI}$, and risk-based pricing.
- State Altman's Z-Score equation, define $X_1$–$X_5$ and their balance-sheet/market components (distinguishing *book value* from *market value*), and state the risk classification zones.
- **Worked Example:** A manufacturing firm reports the following financial figures (in Rs.): working capital $= 170{,}000$, total assets $= 670{,}000$, retained earnings $= 300{,}000$, operating profit ($\text{EBIT}$) $= 60{,}000$, sales $= 2{,}200{,}000$, market value of equity $= 380{,}000$, and total liabilities $= 240{,}000$. Calculate the firm's Altman Z-Score and classify its default risk.

**Exposure at Default (EAD)**
- Define $\text{EAD}$ and amortization, contrast $\text{EAD}$ estimation for term loans vs. revolving facilities (cards, overdrafts, cash credit), and explain how asymmetric information drives pre-default drawdowns.
- Distinguish account-statement *credit/debit* from *credit* as lending, and relate undrawn commitments to sanctioned limits and drawn balances.
- Define $\text{LEF}$ ($\text{CCF}$), state the $\text{EAD}$ formula, derive/verify $\text{LEF}$ in terms of current utilization $a\%$ and default utilization $b\%$, and check boundary cases.
- **Worked Example:** A corporate client has a revolving credit limit of ₹$500$ crore, of which ₹$250$ crore is currently drawn ($50\%$ utilization). Historical bank data for this segment shows that borrowers typically utilize $90\%$ of their sanctioned limit by the time they default. Compute the Loan Equivalent Factor ($\text{LEF}$) and the Exposure at Default ($\text{EAD}$).

**Loss Given Default (LGD)**
- Define $\text{LGD}$, collateral, charge/lien, syndicated lending, and debt seniority (secured vs. unsecured, senior vs. subordinated), explaining why $\text{LGD}$ is facility-specific and how seniority ranks empirical recoveries.
- Compare Market $\text{LGD}$, Workout $\text{LGD}$ (gross vs. net recoveries, workout expenses, discounting), and Implied Market $\text{LGD}$.
- **Worked Example:** A bank holds a senior secured bond with a face value of ₹$100$ crore issued by a firm that has just defaulted. Shortly after default, comparable defaulted bonds trade in the market at $52\%$ of par. Alternatively, under an internal workout process lasting two years, the bank collects gross recoveries of ₹$52$ crore but spends ₹$3$ crore in legal and recovery expenses. Compare the $\text{LGD}$ implications under the Market LGD and Workout LGD approaches.

**Procyclicality and Downturn LGD**
- Define procyclicality, explain how $\text{PD}$, $\text{EAD}$, and $\text{LGD}$ co-move in downturns, and contrast a secured vehicle term loan vs. an unsecured credit card with identical starting $\text{PD}$ and limits.
- Distinguish Through-the-Cycle ($\text{TTC}$), Point-in-Time ($\text{PIT}$), and Downturn parameter perspectives.
- State the Basel / Federal Reserve Downturn $\text{LGD}$ ($\text{BLGD}$) formula in terms of $\text{ELGD}$ and interpret its weighting and floor.

**Putting It Together: Expected Loss and Common Pitfalls**
- State the $\text{EL}$ formula and its probabilistic interpretation.
- Describe the Basel Committee and contrast Standardized, Foundation $\text{IRB}$ ($\text{F-IRB}$), and Advanced $\text{IRB}$ ($\text{A-IRB}$) frameworks.
- Explain how gold loans (collateral haircuts, accrued interest) vs. housing loans engineer safety across $\text{PD}$, $\text{EAD}$, and $\text{LGD}$.
- **Worked Example:** A bank holds a corporate loan portfolio with a total Exposure at Default of ₹$1{,}000$ crore. The average one-year probability of default across these borrowers is $1\%$, and the average recovery rate upon default is $50\%$. Calculate the portfolio's Expected Loss.
- Identify and refute the three misconceptions regarding $\text{PD}$, $\text{EAD}$, and $\text{LGD}$.

### Expected Loss vs. Unexpected Loss and Regulatory Capital

**Two Tiers of Credit Risk Management**
- Distinguish $\text{EL}$ from $\text{UL}$ statistically and operationally (pricing, Ind $\text{AS}$/$\text{IFRS}$ staged provisions vs. shareholder equity capital).
- Explain the balance-sheet mechanism by which equity capital absorbs unexpected losses and protects depositors.
- **Worked Illustration:** A bank holds a ₹$1{,}000$ crore loan portfolio with baseline $\text{PD} = 1\%$ and $\text{LGD} = 50\%$. During a recession in Year $3$, the realized default rate spikes to $3\%$ while $\text{LGD}$ remains $50\%$. Calculate the budgeted expected loss, actual realized loss, and unbudgeted unexpected loss deficit, and state how the bank absorbs each portion.

**Why Credit Loss Distributions Differ from Market Risk**
- Define $\text{VaR}$ and Gaussian variance–covariance $\text{VaR}$, and compare market risk vs. credit risk across payoff symmetry, loss shape, and $\text{VaR}$ methodology.

**Basel IRB Capital, Vasicek WCDR, and Maturity Adjustment**
- Define Credit $\text{VaR}$ and $\text{WCDR}$, state the Basel $\text{IRB}$ horizon and confidence level, and explain why capital covers $\text{WCDR} - \text{PD}$ while ultra-tail risk remains residual.
- State the Basel $\text{IRB}$ capital formula, Vasicek $\text{WCDR}$ formula, $\text{RWA}$ equation (with conversion multiplier), and corporate Maturity Adjustment ($\text{MA}$ and $b$) equations.
- Explain the economic rationale for $\text{MA}$, its anchor maturity, and how $b$ varies with $\text{PD}$.
- **Worked Example:** A bank holds a ₹$100$ crore portfolio of loans to A-rated corporate borrowers with $\text{PD} = 0.1\%$ ($0.001$), $\text{LGD} = 60\%$, and average effective maturity $M = 2.5$ years. Under the Basel corporate correlation formula, the $99.9\%$ $\text{WCDR}$ for $\text{PD} = 0.1\%$ is $3.4\%$. Calculate the maturity factor $b$, the Maturity Adjustment $\text{MA}$, the required capital, and the Risk-Weighted Assets ($\text{RWA}$), and compare the $\text{RWA}$ with Basel I and the Basel II Standardized Approach.
- Explain $\text{IRB}$ capital procyclicality and describe the purpose, sizing, and release/restriction mechanics of Basel III's Capital Conservation Buffer and Countercyclical Capital Buffer.

## 4.2 Expected Loss and Portfolio Risk Basics

### Portfolio Aggregation of Risk

**Why Expected Loss Is Additive but Unexpected Loss Is Not**
- Explain mathematically why portfolio $\text{EL}$ is additive while portfolio $\text{UL}$ is not.
- State the variance formulas for two-loan and $N$-loan portfolios, compare variance vs. covariance term counts, and analyze zero, negative, and positive covariance effects.
- **Worked Example:** A bank holds three corporate loans with the following one-year credit parameters: Loan A ($\text{EAD} =$ ₹$200$ crore, $\text{PD} = 1.0\%$, $\text{LGD} = 45\%$), Loan B ($\text{EAD} =$ ₹$150$ crore, $\text{PD} = 2.0\%$, $\text{LGD} = 60\%$), and Loan C ($\text{EAD} =$ ₹$100$ crore, $\text{PD} = 0.5\%$, $\text{LGD} = 40\%$). Compute the total portfolio exposure and the portfolio Expected Loss.

**Joint Probabilities and the CreditMetrics Framework**
- Contrast the overloaded meanings of *marginal* and *margin* across probability, calculus/economics, trading, and bank P&L.
- Explain how credit migration alters a loan's $\text{MtM}$ value prior to default via fixed coupons, tenor, and forward credit spread curves.
- Outline the six steps of CreditMetrics, explain the $8^N$ state-space scaling problem, and state the roles of Gaussian copulas and Monte Carlo simulation.
- **Worked Example:** Consider two loans, Loan A and Loan B, each with a face value of ₹$100$ crore and $\text{LGD} = 60\%$ (so default value is ₹$40$ crore). Over a one-year horizon, Loan A can transition into Upgrade ($5\%$, value ₹$104$ crore), Same rating ($90\%$, value ₹$100$ crore), or Default ($5\%$, value ₹$40$ crore); Loan B can transition into Upgrade ($3\%$, value ₹$102$ crore), Same rating ($88\%$, value ₹$100$ crore), or Default ($9\%$, value ₹$40$ crore). Assuming the two borrowers are statistically independent: (1) compute each loan's standalone expected value and standalone standard deviation, (2) construct the $9$-state joint probability distribution of combined portfolio values, and (3) compute the portfolio expected value and portfolio standard deviation ($\text{UL}$), demonstrating the diversification benefit compared to naively summing the individual standard deviations.
- Analyze how positive correlation shifts joint probability mass across a transition grid, portfolio mean, loss distribution shape, and $\text{UL}$.

### Diversification Benefits and Marginal Risk Pricing

**The Granularity Effect**
- Define granularity and compare $\text{EL}$, single-default impact, and percentage-loss volatility for Bank A ($1{,}000 \times \text{₹}1\text{M}$) vs. Bank B ($10 \times \text{₹}100\text{M}$) with ₹$1\text{B}$ total, $\text{PD} = 1\%$, and $\text{LGD} = 40\%$.
- State how portfolio loss variance and standard deviation scale with $N$ for i.i.d. loans and contrast with realistic low-correlation portfolios.

**Idiosyncratic vs. Systematic Risk**
- Distinguish idiosyncratic from systematic risk, and prove via asymptotic portfolio variance as $N \to \infty$ why diversification has an irreducible floor.
- State the asymptotic additive $99.9\%$ tail-loss approximation and the assumptions required for it to hold.

**Marginal Risk Contribution and Risk-Based Pricing**
- Define cost of funds, credit committee pricing, and $\text{MRC}_i$ (covariance and correlation forms), state Euler additivity of $\text{MRC}_i$, and explain why pricing relies on $\text{MRC}$ over standalone volatility.
- **Worked Example:** A well-diversified bank manages a ₹$5$ billion loan portfolio with a $99.9\%$ $\text{VaR}$ of ₹$50$ million. A new ₹$10$ million corporate loan opportunity arrives with $\text{PD} = 2\%$, $\text{LGD} = 45\%$, and a credit spread of $200\text{ bps}$ (generating ₹$200{,}000$ in annual spread income). Evaluated purely on a standalone basis (ignoring portfolio correlation), the implied capital cost appears negligible at ₹$900$; evaluated via Marginal Risk Contribution at a low portfolio correlation of $\rho = 0.15$, the true marginal portfolio risk (capital) cost is ₹$13{,}500$; if the exact same loan instead belongs to a heavily exposed sector with correlation $\rho = 0.50$, the marginal risk cost scales proportionally to ₹$45{,}000$. Compute the loan's Expected Loss and compare its net risk-adjusted profit under the low-correlation ($\rho = 0.15$) and high-correlation ($\rho = 0.50$) scenarios.
- Identify and refute the three misconceptions regarding diversification.
- List the five Basel concentration dimensions and distinguish *counterparty* from *obligor*.

## 4.3 Advanced Portfolio Risk Concepts

### Correlation and Default Dependency

**Why Independence Breaks Down in Downturns**
- Contrast independent joint default probabilities for low-$\text{PD}$ peers against empirical recession clustering.

**Structural Default Intuition and the Single-Factor Model**
- Explain Merton-style structural default via balance sheets and limited liability, state the normalized default threshold $X_i < N^{-1}(\text{PD}_i)$, and explain why equity return correlation proxies latent asset correlation.
- Write the Single-Factor Asset Return Model, verify unit variance and pairwise correlation $\rho$, and interpret $\rho$ boundary cases and bivariate scatter geometry.

**Vasicek's Worst-Case Default Rate (WCDR)**
- Derive Vasicek's $\text{WCDR}(T, X)$ formula via conditional independence and the Law of Large Numbers (distinguishing confidence level $X$ from $X_i$), and analyze boundary sensitivity to $\rho$.
- **Worked Example:** A bank holds a ₹$10$ crore portfolio of small, homogeneous corporate loans with a one-year $\text{PD} = 1\%$, recovery rate $R = 40\%$ ($\text{LGD} = 60\%$), and pairwise asset correlation $\rho = 0.2$. Using $N^{-1}(0.01) = -2.326$ and $N^{-1}(0.995) = 2.576$, calculate the Worst-Case Default Rate and the unexpected-loss Credit $\text{VaR}$ at a $99.5\%$ confidence level (a $1$-in-$200$-year stress event).

**Regulatory Asset Correlation: Corporate vs. Retail**
- Explain why Basel prescribes $\rho$ even under $\text{A-IRB}$, state the Basel corporate correlation formula, analyze its behavior with $\text{PD}$, and explain the economic rationale.
- Compare Basel $\text{IRB}$ correlations and $\text{MA}$ treatment across corporates, retail residential mortgages, and qualifying revolving retail exposures.
- **Worked Example:** A bank holds a ₹$50$ crore portfolio of retail residential mortgages with $\text{PD} = 0.5\%$, $\text{LGD} = 20\%$, and the fixed Basel retail mortgage correlation $\rho = 0.15$. Compute the $99.9\%$ Worst-Case Default Rate and the resulting Basel $\text{IRB}$ Risk-Weighted Assets ($\text{RWA}$, with no maturity adjustment for retail), and compare with Basel I's flat $50\%$ residential mortgage risk weight.

**Migration Correlation and Structured Credit (CDOs)**
- Explain how CreditMetrics generalizes single-threshold Gaussian copulas to multi-state rating migrations.
- Explain a $\text{CDO}$, tranching (noting the overloaded project-finance meaning), subordination, and the bottom-up waterfall (equity/first-loss, mezzanine, senior).
- Analyze how rising default correlation $\rho$ (at fixed $\text{EL}$) affects the loss distribution and the values of equity vs. senior $\text{CDO}$ tranches.

### Concentration Risk

**Defining Concentration Risk: Name vs. Sector Concentration**
- State the Basel definition of concentration risk and distinguish name concentration from sector/factor concentration.

**Granularity Risk and Basel Pillar 2**
- Summarize Basel Pillars 1–3, unpack the $\text{ASRF}$ assumptions, map violations to granularity risk and sector concentration, and explain how Pillar 2 $\text{ICAAP}$ add-ons close Pillar 1 understatements.

**Quantifying Name Concentration: Herfindahl–Hirschman Index (HHI)**
- Define $\text{HHI}$, state its formula, bounds ($N_{\text{eff}} = 1/\text{HHI}$, decimal vs. percentage scaling), and diagnostic meaning for $\text{ASRF}$ validity.
- **Worked Example:** Compare two corporate credit portfolios that both have a total lending exposure of ₹$1{,}000$ crore, average $\text{PD} = 3\%$, and average $\text{LGD} = 45\%$: Portfolio A holds $100$ equal loans of ₹$10$ crore each, while Portfolio B holds $10$ equal loans of ₹$100$ crore each. Compute the Expected Loss, single-default impact, and $\text{HHI}$ for both portfolios, and explain how their Unexpected Loss profiles differ.

**Sector Concentration and Multi-Factor Models**
- Explain $\text{HHI}$'s blind spot to sector concentration and explain how multi-factor econometric models (e.g., CreditPortfolioView) incorporate macroeconomic drivers.
- **Worked Example:** Consider two borrowers—Customer X (medium risk) and Customer Y (high risk)—whose defaults are conditionally independent given the state of the economy, but whose default probabilities vary across macroeconomic regimes as follows: Growth state ($\text{PD}_X = 2.5\%$, $\text{PD}_Y = 0.75\%$), Normal state ($\text{PD}_X = 3.0\%$, $\text{PD}_Y = 3.5\%$), and Recession state ($\text{PD}_X = 4.5\%$, $\text{PD}_Y = 5.0\%$). Explain why their unconditional default correlation is non-zero and determine its sign.

**Managing Concentration Risk in Practice**
- Describe the three governance tools for controlling concentration risk: limits, $\text{MRC}$ analysis, and stress testing.
- **Worked Example:** A bank holds a ₹$8{,}000$ crore commercial real estate ($\text{CRE}$) portfolio. Under normal baseline conditions, the sector's average $\text{PD} = 2.5\%$, asset correlation $\rho = 15\%$, and portfolio Unexpected Loss is ₹$560$ crore. To evaluate sector concentration risk, the bank runs a severe property-crash stress test that shocks $\text{CRE}$ $\text{PD}$ upward to $6\%$ and raises sector correlation $\rho$ from $15\%$ to $35\%$, causing Unexpected Loss to jump to ₹$2{,}120$ crore. Quantify the stressed capital shortfall and explain how it feeds into capital planning.

## 4.4 Applied Lab: PD Model Robustness Under Population Drift

### Experimental Motivation and Drift Setup
- Define population drift (covariate shift), out-of-time evaluation, and underwriting standards, and explain why drift threatens retail $\text{PD}$ models.
- Describe the two-sample design (`scorecard_development_sample.csv` vs. `scorecard_current_sample_drifted.csv`), list the target and eight features, explain the three drifted predictors (`credit_utilization`, `dti_ratio`, `delinquencies_24m`), and state how drift is verified prior to modeling.

### Model Comparison Methodology
- Explain the development-only anti-leakage fitting protocol (including `StandardScaler`).
- List the five benchmarked model families (including the Bayesian MAP interpretation of strong $L_2$ regularization in `LogisticRegression`), distinguish *calibration* from *discrimination*, and define $\Delta\text{AUC}$.

### Key Modeling Insights and Deployment Trade-Offs
- Analyze development-sample $\text{AUC}$ vs. out-of-time robustness under drift across nonlinear ensembles/MLPs (including piecewise-constant tree extrapolation) vs. regularized linear scorecards.
- Explain how strong $L_2$ regularization serves as drift insurance via the bias–variance trade-off.
- Explain post-deployment monitoring without future labels using $\text{PSI}$ and $\text{CSI}$, and state the governance criteria for production $\text{PD}$ model selection.
