# 4.1 Components of Credit Risk Models

Last week, in Week 3, we stepped into the shoes of a banker looking at credit trouble as it surfaces—learning how credit risk is defined, how struggling loans are classified into impairment tiers and non-performing assets ($\text{NPAs}$), how banks set aside loan-loss provisions or execute write-offs on their financial statements, and how to spot hidden stress before a regulator arrives for an Asset Quality Review ($\text{AQR}$). This week, we spin the camera **forward** and become quantitative risk architects: *before* a single rupee is missed, how do we measure the loss a bank expects to incur in a routine year, how do we size the extreme loss that strikes when an entire economy stumbles, and how much safety cushion must stand ready to keep depositors safe? Our story travels in one continuous arc—from breaking a single loan down into three modular loss ingredients (Section 4.1), to aggregating individual loans into a portfolio where correlation curbs diversification (Section 4.2), to deriving the mathematical engine behind correlated tail losses and confronting concentration risk (Section 4.3), and finally to stress-testing whether machine-learning default models remain trustworthy when live borrowers shift away from historical training data (Section 4.4).

Every credit risk framework—whether it evaluates a single family's home mortgage or a multi-billion-rupee corporate loan book—is built on those same operational levers: identifying risk, measuring it quantitatively, and managing it through loan pricing, accounting provisions, and equity capital. Having focused on identification and accounting recognition last week, let us open the toolkit and unpack how risk is *measured* on one loan at a time.

## The Three Pillars of Credit Loss: PD, EAD, and LGD

Imagine a commercial bank approves—or **sanctions**—a loan of ₹$1{,}000$ crore to a large industrial company, and one year later the company fails to pay its scheduled dues (**defaults**; recall from Week 3 that in banking practice, missed interest or principal payments cross into formal $\text{NPA}$/default territory past a regulatory delinquency threshold, typically $90$ days). To a casual observer, the bank just watched ₹$1{,}000$ crore evaporate overnight. In real banking, however, default is almost never an on–off switch that instantly wipes out the entire approved limit. The borrower may have withdrawn only half the approved line before failing, or the bank may legally seize and sell pledged factory land to recover sixty paise on every rupee owed.

To measure the true financial threat without fooling ourselves, we break credit loss into three separate, modular questions:

1. *How likely is the borrower to default in the first place?*
2. *How much money will the borrower actually owe at the exact moment default occurs?*
3. *Of that exposed amount, what fraction will remain permanently lost even after selling pledged assets or renegotiating the debt?*

Answering those three questions gives us the three estimable pillars of modern credit risk: **Probability of Default ($\text{PD}$)**, **Exposure at Default ($\text{EAD}$)**, and **Loss Given Default ($\text{LGD}$)**. Why bother splitting one loss number into three pieces? Because collapsing them invites a costly analytical blunder. A financially shaky borrower with a high chance of defaulting does *not* necessarily expose the bank to a big loss if the loan is backed by easily sold gold jewelry (yielding a tiny $\text{LGD}$). Conversely, an ordinarily rock-solid, low-$\text{PD}$ borrower can still deal a devastating blow if the bank lent it a colossal sum with zero asset backing (huge $\text{EAD}$ and high $\text{LGD}$). Modular decomposition lets risk teams model three distinct economic forces separately—**borrower solvency** ($\text{PD}$, meaning whether the borrower's cash flows can meet debt obligations), **credit product structure** ($\text{EAD}$), and **claim and collateral recoverability** ($\text{LGD}$)—and pull each lever cleanly when setting interest rates and capital buffers.

### Probability of Default (PD)

In banking terminology, a borrower legally bound to repay a debt is called an **obligor**, and each distinct lending contract extended to that borrower (say, a five-year factory loan, a working-capital credit line, and a vehicle loan) is called a **facility**. When we turn to the first pillar, $\text{PD}$, a fundamental design principle comes first: *we treat $\text{PD}$ as a property of the borrower, not of an individual loan facility.* Why? Because when a company runs out of cash and turns **insolvent** (unable to pay its obligations as they fall due), it does not merely skip its factory loan while serenely paying its working-capital line—legal cross-default clauses and shared company-wide cash flows mean it typically defaults across *all* of its facilities at the same time.

> [!abstract] Definition: Probability of Default (PD)
> The **Probability of Default ($\text{PD}$)** is the likelihood, over a specified time horizon (typically one year), that a borrower fails to meet its debt obligations as agreed. It is an intrinsic characteristic of the borrower, so a single borrower carries the same $\text{PD}$ across all facilities.

Although a one-year $\text{PD}$ is the industry's standard measuring stick, bank loans and corporate bonds frequently run for three, five, ten, or twenty years. Naturally, the longer a loan stays open, the more chances there are for a recession, a new competitor, or bad management to trip the borrower up—so cumulative default probability climbs with the horizon $t$. If you have studied survival analysis or Poisson processes, the continuous-time machinery here will feel immediately familiar: we track the borrower's **hazard rate** (also called **default intensity**) $\lambda$, meaning the instantaneous annualized rate of failing during a tiny sliver of time $dt$ conditional on having survived intact up to time $t$. When $\lambda$ is constant over time, the survival probability $S(t)$ decays according to the differential equation $dS(t)/dt = -\lambda S(t)$ with $S(0) = 1$, solving directly to $S(t) = e^{-\lambda t}$. Since the borrower has either survived to time $t$ or defaulted on or before time $t$, subtracting $S(t)$ from $1$ yields the cumulative probability of default.

> [!abstract] Definition: Hazard Rate and Cumulative Default Probability
> The **hazard rate** $\lambda$ is the instantaneous conditional default rate at a given moment, assuming the borrower has survived without defaulting up to that point. Under a constant hazard rate $\lambda$, the **cumulative probability of default** by time $t$, denoted $Q(t)$, is:
> $$
> Q(t) = 1 - e^{-\lambda t}
> $$

Unpacking every symbol: $t \ge 0$ is the time horizon in years, $\lambda \ge 0$ is the constant annual default intensity (with units of $\text{year}^{-1}$), $e^{-\lambda t}$ is the survival probability $S(t)$ of making it cleanly to year $t$, and $Q(t) \in [0, 1)$ is the probability of defaulting at *any* instant between today ($0$) and time $t$. Notice the curvature: as $t$ grows, $Q(t)$ climbs toward $1$, but at a *decelerating* rate. A borrower can only default once, so each extra year adds slightly less *unconditional* default mass because the pool of surviving firms keeps shrinking exponentially along $S(t) = e^{-\lambda t}$.

With the mathematical definition in hand, the practical question follows right away: *where do banks actually get the numbers for $\text{PD}$ and $\lambda$?* Depending on whether a borrower's debt is actively traded in financial markets, risk analysts choose between two broad routes: **market-implied estimation** and **empirical estimation**.

**Market-Implied Estimation (Credit Spreads and CDS).** Large corporations and national governments (**sovereigns**) often borrow not just from banks, but by issuing **bonds**—tradable IOUs in which the issuer promises to pay periodic interest payments (called **coupons**) and return the original borrowed face amount (called the **par value** or **face value**, which is the bond's **principal**) at maturity. The annualized return an investor earns by buying a bond at its current market price and holding it to maturity is its **yield**. When investors buy a corporate bond rather than an ultra-safe government bond of the same maturity (whose yield serves as the benchmark **risk-free rate**), they demand extra annual yield as compensation for the chance the company might default. That gap—corporate yield minus risk-free yield—is the **credit spread**, denoted $s(T)$ for a maturity of $T$ years. Because yield differences are often fractions of a percentage point, finance measures them in **basis points ($\text{bps}$)**, where $1\text{ bp} = 0.01\% = 0.0001$ (so $100\text{ bps} = 1\%$). For a quick intuition check, if a $5$-year government bond yields $7.00\%$ and a $5$-year corporate bond yields $9.40\%$, the corporate bond carries a credit spread of $2.40\%$, or $240\text{ bps}$. *(Watch out for an overloaded word here: **spread** changes flavor with context. Right now, a **credit spread** is extra bond yield over the risk-free rate. Elsewhere in banking, **interest spread** means the gap between what a bank earns on loans and pays on deposits, and in trading, the **bid–ask spread** is the gap between a dealer's selling and buying prices.)*

Credit spreads can also be read directly from **Credit Default Swaps ($\text{CDS}$)**—the financial world's version of default insurance. A $\text{CDS}$ is a contract between two parties referenced to a specific borrower's debt (say, Tata Motors or a European telecom firm, called the *reference entity*): the **protection buyer** pays a recurring annual fee equal to the $\text{CDS}$ spread $s(T)$ times a chosen reference amount (the *notional*, say ₹$100$ crore), and in exchange the **protection seller** promises that if the reference entity defaults before maturity $T$, the seller will pay the buyer whatever fraction of face value was *not* recovered—namely $(1 - R)$ per rupee of notional, where $R \in [0, 1]$ is the expected **recovery rate** (the fraction of debt value salvaged after default). Why do $\text{CDS}$ contracts exist? Because a bank or investor who wants to shed credit risk on a borrower can buy protection without needing to sell the underlying loan or upset a client relationship. Better still for us as modelers, in a competitive market, the annual fee the protection buyer pays per rupee of notional, $s(T)$, should roughly balance the expected annual payout the protection seller faces per rupee of notional—the annual default intensity $\lambda$ times the fractional loss upon default $(1 - R)$. Setting $s(T) \approx \lambda(1 - R)$ and dividing through gives the workhorse market-implied hazard-rate formula.

> [!theorem] Market-Implied Hazard Rate
> Given a credit spread (or $\text{CDS}$ spread) $s(T)$ for horizon $T$ and an expected recovery rate $R$, the market-implied hazard rate $\lambda$ is approximately:
> $$
> \lambda = \frac{s(T)}{1 - R}
> $$

Look carefully at the numerator and denominator: $s(T)$ is the annual default-risk compensation per rupee of exposure, while $1 - R$ is the fractional loss severity suffered *conditional* on default occurring. Dividing compensation by loss severity backs out the annual default intensity implied by investors' collective bets. This ratio delivers a classic, mildly counterintuitive comparative static: suppose the observed market spread $s(T)$ is *held fixed*, and you lower your assumption for the recovery rate $R$. Then the denominator—loss severity $1 - R$—becomes *larger*, which forces the implied hazard rate $\lambda$ to *decrease* (and consequently pushes $Q(t) = 1 - e^{-\lambda t}$ down too). Why does that make economic sense? Because if investors are satisfied with the exact same annual fee even though every default will hurt them *more*, the market must implicitly believe defaults will happen *less frequently*. Let's plug in real numbers to make both the cumulative $\text{PD}$ and $\text{CDS}$ formulas concrete.

> [!example] Example: Computing Cumulative PD and Market-Implied Hazard Rates
> 1. Suppose a corporate borrower has a constant hazard rate of $\lambda = 1.5\%$ per annum. Compute its cumulative probability of default over $1$-year, $2$-year, and $5$-year horizons.
> 2. A $5$-year Credit Default Swap ($\text{CDS}$) on another borrower trades at a credit spread of $240\text{ bps}$ ($2.40\%$), and the estimated recovery rate is $R = 40\%$. Calculate the market-implied annual hazard rate $\lambda$ and the implied $1$-year probability of default.

**Solution:**
1. Starting with $\lambda = 0.015$ per year, we evaluate $Q(t) = 1 - e^{-\lambda t}$ at $t = 1$, $t = 2$, and $t = 5$:
   $$
   \begin{aligned}
   Q(1) &= 1 - e^{-0.015 \times 1} = 1 - e^{-0.015} \approx 1.49\% \\
   Q(2) &= 1 - e^{-0.015 \times 2} = 1 - e^{-0.030} \approx 2.96\% \\
   Q(5) &= 1 - e^{-0.015 \times 5} = 1 - e^{-0.075} \approx 7.23\%
   \end{aligned}
   $$
   Pause and compare $Q(5)$ with naive linear scaling: $5 \times 1.49\% = 7.45\%$, which is slightly *higher* than $7.23\%$. That gap illustrates the decelerating growth of $Q(t)$—to default in Year $5$, the firm first had to survive Years $1$ through $4$.

2. First convert the $\text{CDS}$ spread from basis points into decimal form: since $1\text{ bp} = 0.0001$, $240\text{ bps}$ gives $s(T) = 0.0240$. With an expected recovery rate of $R = 0.40$, investors lose $1 - R = 0.60$ (sixty paise per rupee) if default strikes. Dividing annual spread by loss severity gives the implied annual hazard rate:
   $$
   \lambda = \frac{s(T)}{1 - R} = \frac{0.0240}{1 - 0.40} = \frac{0.0240}{0.60} = 0.04 = 4.0\% \text{ per year}
   $$
   *(Quick intuition check: charging $2.40$ paise per rupee each year roughly pays for a $60$-paise loss happening at an annualized rate of $4\%$ per year, since $0.04 \times 60 = 2.40$.)* Finally, inserting $\lambda = 0.04$ into the cumulative default formula at $t = 1$ yields the implied $1$-year probability of default:
   $$
   Q(1) = 1 - e^{-0.04 \times 1} \approx 3.92\%
   $$
   Notice how closely $Q(1) = 3.92\%$ tracks $\lambda = 4.0\%$ for small intensities (via the Taylor expansion $1 - e^{-\lambda} \approx \lambda - \lambda^2/2$). Thus, the market's $240\text{ bps}$ $\text{CDS}$ spread implies roughly a $3.92\%$ probability of default within one year. $\blacksquare$

**Empirical Estimation (Historical Default Tables, Rating Matrices, Scorecards, and Altman's Z-Score).** Market-implied formulas are sleek, yet they share one huge limitation: the vast majority of a commercial bank's borrowers—salaried homeowners, credit card holders, small and medium enterprises ($\text{SMEs}$), and privately held corporations—do *not* have publicly traded bonds or $\text{CDS}$ contracts. For everyone else, banks turn to **empirical estimation**, inferring future default odds from decades of historical repayment data.

For rated corporates, specialized **credit rating agencies**—such as Moody's, S&P, and Fitch globally, or $\text{CRISIL}$ in India—audit firms' finances and assign letter grades summarizing creditworthiness. On Moody's scale, **Aaa** denotes the safest, blue-chip borrowers; grades from **Aaa** down to **Baa** are labeled **investment-grade** (low default risk), while grades from **Ba** down to **Caa–C** are **speculative-grade** (colloquially called "junk" or high-yield, signifying materially elevated default risk). By tracking thousands of rated issuers year after year, agencies build **rating transition (migration) matrices**—structurally identical to the transition matrix of a discrete-time Markov chain, reporting the annual probability that a borrower starting in grade $i$ stays in grade $i$, gets upgraded, gets downgraded, or enters the absorbing state of default—and tabulate historical cumulative default rates across multi-year horizons, as shown below.

| Rating | $1\text{ yr}$ | $2\text{ yr}$ | $3\text{ yr}$ | $5\text{ yr}$ | $7\text{ yr}$ |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Aaa** | $0.000\%$ | $0.013\%$ | $0.013\%$ | $0.104\%$ | $0.241\%$ |
| **A** | $0.062\%$ | $0.199\%$ | $0.434\%$ | $0.958\%$ | $1.615\%$ |
| **Baa** | $0.174\%$ | $0.504\%$ | $0.906\%$ | $1.862\%$ | $2.872\%$ |
| **Ba** | $1.110\%$ | $3.071\%$ | $5.371\%$ | $10.065\%$ | $13.911\%$ |
| **B** | $3.904\%$ | $9.274\%$ | $14.723\%$ | $23.869\%$ | $31.774\%$ |
| **Caa–C** | $15.894\%$ | $27.003\%$ | $35.800\%$ | $48.828\%$ | $56.878\%$ |

*Table: Historical cumulative default rates by rating grade (Moody's, $1970\text{–}2013$).*

Read that table vertically and notice how fiercely nonlinear credit ratings are: stepping down from **Baa** to **Ba** (crossing the investment-grade cliff) multiplies the $1$-year default rate more than sixfold ($0.174\% \to 1.110\%$), and by **Caa–C**, nearly half of all borrowers ($48.828\%$) default within five years!

For **retail portfolios** (individual consumer lending such as housing loans, auto loans, and personal credit cards), external letter ratings do not exist, so banks pool millions of past customer records. They combine borrower and loan attributes—income slab, loan tenure (contract length), property value, geographic location, and **EMI** (Equated Monthly Installment, the fixed monthly payment combining principal and interest) repayment track record—inside statistical **scorecards** (typically logistic regression classifiers that map features to default probabilities; we will test their resilience directly in Section 4.4). Banks also tap **credit bureaus** (Credit Information Companies, or $\text{CICs}$, such as $\text{CIBIL}$ in India), which are regulated central repositories collecting every lender's repayment history on each consumer and distilling it into a single numerical score. Each score band maps empirically to a historical $\text{PD}$, and banks bake those $\text{PD}$ gaps straight into the interest rate quoted to the customer (**risk-based pricing**): on a retail auto or housing loan, for example, a prime borrower with a $\text{CIBIL}$ score of $800$ and above might be offered an $8.40\%$ interest rate, whereas a riskier borrower scoring below $700$ might be charged $9.15\%$—an extra $75\text{ bps}$ **credit risk premium** designed to pay for the higher average rate of defaults inside that riskier cohort.

What about an unrated corporate borrower with no traded bonds or $\text{CDS}$? One of the most famous accounting-based models ever built—Edward **Altman's Z-Score** ($1968$)—treats corporate distress as a linear discriminant analysis (binary classification) problem over five ratios lifted from a firm's financial statements and stock price. Before reading the weights, make sure each accounting ingredient makes physical sense:

- **Total Assets** is everything the firm owns (cash, inventories, customer receivables, factories, equipment); dividing by Total Assets scales each ratio so a neighborhood manufacturer and a conglomerate are comparable on the same ruler.
- **Working Capital** equals *current assets minus current liabilities*—the short-term cash-and-near-cash cushion left over after covering bills due within the next twelve months. Thin or negative working capital signals imminent liquidity trouble.
- **Retained Earnings** equals the *cumulative* net profits the firm has kept and reinvested over its entire history instead of paying out to shareholders as dividends—so mature, consistently profitable companies score high, while young or repeatedly loss-making firms score low.
- **$\text{EBIT}$** (*Earnings Before Interest and Taxes*) is pure operating profit from making and selling goods, stripping out financing choices (debt interest) and tax rules so we measure whether the core business earns healthy returns on its asset base.
- **Market Value of Equity** versus **Book Value of Total Liabilities** highlights a classic overloaded distinction in finance: **book value vs. market value**. *Book value* is the historical, contractual accounting value recorded on the balance sheet—here, every rupee the firm legally owes its lenders and suppliers. *Market value of equity* (share price multiplied by total shares outstanding) is what stock-market investors *currently* believe the owners' residual stake is worth after all debts. Their ratio ($X_4$) asks how much the firm's asset value (reflected in equity value) can shrink before total debts overwhelm what the business is worth (**leverage**).
- **Sales** is annual top-line revenue; dividing by Total Assets gives *asset turnover*, measuring how efficiently each rupee of assets generates revenue.

> [!abstract] Definition: Altman's Z-Score
> For a manufacturing firm, **Altman's Z-Score** is computed as a weighted linear combination of five accounting and market ratios:
> $$
> Z = 1.2 X_1 + 1.4 X_2 + 3.3 X_3 + 0.6 X_4 + 0.999 X_5
> $$
> where:
> - $X_1 = \dfrac{\text{Working Capital}}{\text{Total Assets}}$ (short-term liquidity)
> - $X_2 = \dfrac{\text{Retained Earnings}}{\text{Total Assets}}$ (cumulative historical profitability)
> - $X_3 = \dfrac{\text{EBIT}}{\text{Total Assets}}$ (core operating efficiency / return on assets)
> - $X_4 = \dfrac{\text{Market Value of Equity}}{\text{Book Value of Total Liabilities}}$ (market-based leverage cushion)
> - $X_5 = \dfrac{\text{Sales}}{\text{Total Assets}}$ (asset turnover / revenue-generating power)
>
> **Risk Classification Zones:**
> - $Z > 3.0$: Low default risk (safe zone)
> - $1.8 \le Z \le 2.7$: Elevated risk (grey / caution zone)
> - $Z < 1.8$: High default risk (distress zone)

Notice that operating profitability ($X_3$) carries by far the largest weight ($3.3$): a business whose assets generate strong operating profit can service debt and weather shocks far better than one propped up by paper value alone. *(As a minor syllabus detail, the classification cutoffs given above follow the lecture convention—$Z < 1.8$, $1.8 \le Z \le 2.7$, and $Z > 3.0$; values falling in the narrow $2.7 < Z \le 3.0$ gap between the caution and safe zones are treated in Altman's/textbook tables as an intermediate "on-alert" borderline band.)* Let's score a concrete manufacturing firm.

> [!example] Example: Evaluating Corporate Solvency via Altman's Z-Score
> A manufacturing firm reports the following financial figures (in Rs.): working capital $= 170{,}000$, total assets $= 670{,}000$, retained earnings $= 300{,}000$, operating profit ($\text{EBIT}$) $= 60{,}000$, sales $= 2{,}200{,}000$, market value of equity $= 380{,}000$, and total liabilities $= 240{,}000$. Calculate the firm's Altman Z-Score and classify its default risk.

**Solution:**
First, we convert the raw rupee line items into the five scale-free ratios:
$$
\begin{aligned}
X_1 &= \frac{170{,}000}{670{,}000} \approx 0.254 \\
X_2 &= \frac{300{,}000}{670{,}000} \approx 0.448 \\
X_3 &= \frac{60{,}000}{670{,}000} \approx 0.0896 \\
X_4 &= \frac{380{,}000}{240{,}000} \approx 1.583 \\
X_5 &= \frac{2{,}200{,}000}{670{,}000} \approx 3.284
\end{aligned}
$$
Before even summing, glance at what those ratios tell a credit analyst: a quarter of assets sit in net working capital ($25.4\%$), nearly half were financed by accumulated profits ($44.8\%$), market equity exceeds total liabilities by more than $1.5\times$, and every rupee of assets generates over ₹$3.28$ of annual sales! Multiplying each ratio by its Altman discriminant weight and summing confirms that healthy picture:
$$
\begin{aligned}
Z &= 1.2(0.254) + 1.4(0.448) + 3.3(0.0896) + 0.6(1.583) + 0.999(3.284) \\
  &= 0.3048 + 0.6272 + 0.2957 + 0.9498 + 3.2807 \\
  &\approx 5.46
\end{aligned}
$$
Because $Z = 5.46$ towers above the $3.0$ safe-zone threshold, this firm sits squarely in the **safe zone**, signaling low default risk. $\blacksquare$

### Exposure at Default (EAD)

Knowing *how likely* a borrower is to fail answers only one-third of our puzzle. Next comes the second question: *when default strikes, how many rupees will actually be out the door?*

For a structured **term loan**—such as a housing loan, vehicle loan, or factory project loan where the bank disburses a fixed sum and the borrower pays it down on a preset $\text{EMI}$ schedule—this question is easy. As each monthly payment chips away at the original balance (a process called **amortization**), the remaining principal drops along a predictable curve, so the bank already knows almost to the rupee how much is owed on any future date.

The real modeling headache lives in **revolving credit facilities**—such as retail **credit cards**, **overdrafts** (arrangements letting a business withdraw its checking/current account below zero up to an approved cap), and corporate **cash credit accounts** (India's workhorse working-capital line, backed by inventory and receivables, where a company borrows and repays flexibly every day). In many commercial banks, revolving facilities make up the majority of the loan book. Why are they so tricky? Because of **asymmetric information** between borrower and bank: a borrower always knows it is sliding toward bankruptcy *months* before the bank's accounting alerts trip (recall from Week 3 that on a cash-credit account, a bank may not trigger a technical $\text{NPA}$/"out-of-order" classification until a full quarter passes without enough deposit *credits* to cover withdrawal *debits*—where *credit/debit* here refers to account-statement inflows and outflows, distinct from "credit" meaning lending—or until a delayed, adverse inventory stock statement arrives). Desperate to make payroll, pay suppliers, or cover rent during those final distressed months, struggling borrowers systematically drain every remaining rupee of their unused (**undrawn**) credit limit right before defaulting.

If a bank lazily sets $\text{EAD}$ equal to today's *current drawn balance*, it gets blindsided right at the finish line. Instead, it must add an estimate of how much of the **undrawn commitment** (Sanctioned Limit minus Current Drawn Exposure) will be converted into actual borrowed cash prior to default. The fraction of the unused limit expected to be drawn before default is called the **Loan Equivalent Factor ($\text{LEF}$)**—note that in Basel regulatory documents and wider industry usage, you will frequently see this exact same multiplier referred to as the **Credit Conversion Factor ($\text{CCF}$)**.

> [!abstract] Definition: Exposure at Default (EAD) and Loan Equivalent Factor (LEF)
> **Exposure at Default ($\text{EAD}$)** is the total amount a bank expects to be owed at the moment a borrower defaults. For facilities with undrawn commitments, it combines current utilization with anticipated pre-default drawdowns:
> $$
> \text{EAD} = \text{Current Drawn Exposure} + \bigl(\text{LEF} \times \text{Undrawn Commitment}\bigr)
> $$
> where the **Loan Equivalent Factor ($\text{LEF}$)** (also commonly termed the Credit Conversion Factor, $\text{CCF}$) is the proportion of the currently undrawn credit limit expected to be drawn down before default occurs. Empirically, for a borrower segment with current utilization $a\%$ and historical utilization at default $b\%$:
> $$
> \text{LEF} = \frac{b\% - a\%}{100\% - a\%}
> $$

Unpack that $\text{LEF}$ fraction—it could not be cleaner: if a borrower currently uses $a\%$ of its total limit, the denominator $100\% - a\%$ is the *unused headroom* still sitting on the table today, while the numerator $b\% - a\%$ is the *extra slice of the total limit* that borrowers in this segment typically gulp down between today and default. Check the two endpoints immediately: if borrowers never draw an extra rupee ($b = a$), then $\text{LEF} = 0$ and $\text{EAD}$ equals today's balance; if they max out the entire card or credit line right before failing ($b = 100$), then $\text{LEF} = 1$ and $\text{EAD}$ equals the full sanctioned limit. *(Even nicer algebra check: writing $L$ for the sanctioned limit, substituting $\text{LEF} = \frac{b-a}{100-a}$ gives $\text{EAD} = L\cdot\frac{a}{100} + \frac{b-a}{100-a}\cdot L\cdot\frac{100-a}{100} = L\cdot\frac{b}{100}$—which lands straight on the default-point utilization!)* In practice, banks calibrate $\text{LEF}$ separately by customer segment and product type by studying past defaulted revolving accounts and measuring how aggressively balances jumped in the months leading up to default.

> [!example] Example: Computing EAD for a Revolving Credit Facility
> A corporate client has a revolving credit limit of ₹$500$ crore, of which ₹$250$ crore is currently drawn ($50\%$ utilization). Historical bank data for this segment shows that borrowers typically utilize $90\%$ of their sanctioned limit by the time they default. Compute the Loan Equivalent Factor ($\text{LEF}$) and the Exposure at Default ($\text{EAD}$).

**Solution:**
We are given a sanctioned limit of ₹$500$ crore, current drawn exposure of ₹$250$ crore (so current utilization is $a\% = 50\%$), an undrawn commitment of $500 - 250 =$ ₹$250$ crore, and historical utilization at default of $b\% = 90\%$. Computing $\text{LEF}$ first:
$$
\text{LEF} = \frac{90\% - 50\%}{100\% - 50\%} = \frac{40\%}{50\%} = 80\%
$$
In plain English, out of the remaining $50\%$ unused room on the line, distressed borrowers historically pull down $40\%$ of the total limit—that is, $80\%$ of whatever headroom remained. Plugging $\text{LEF} = 0.80$ into the $\text{EAD}$ equation gives:
$$
\text{EAD} = 250 + (0.80 \times 250) = 250 + 200 = \text{₹}450\text{ crore}
$$
Think about the risk-management takeaway: on today's balance sheet the client appears to owe only ₹$250$ crore, yet the bank's true exposure at the moment of default is ₹$450$ crore—nearly double! Pricing or provisioning against ₹$250$ crore would systematically under-reserve for the "run to default" effect. $\blacksquare$

### Loss Given Default (LGD)

Now follow the story one step further. Our borrower *has* defaulted, and the unpaid tab standing at the moment of default is $\text{EAD}$. Does the bank lose $100\%$ of $\text{EAD}$? Rarely. The third pillar asks: *after the dust settles—after collateral is auctioned, bankruptcy courts distribute remaining firm assets, or debt is restructured into a smaller, workable payment plan, and after the bank pays its lawyers and auctioneers—what fraction of $\text{EAD}$ is gone for good?*

Notice a vital contrast with $\text{PD}$. Whereas $\text{PD}$ belongs to the **borrower**, **Loss Given Default ($\text{LGD}$)** belongs primarily to the **specific claim (facility)**. Even when the exact same company defaults, two lenders standing outside the bankruptcy courtroom can walk away with vastly different recoveries depending on two features: the quality and marketability of any **collateral** (specific assets pledged to back the loan) and the debt's legal **seniority** (its place in the bankruptcy payout queue). In bankruptcy law, creditors are paid strictly in priority order: **secured** lenders hold a direct legal claim (**charge** or lien) on specific pledged assets; **unsecured** lenders rely only on the borrower's general promise to pay and whatever assets remain unpledged; and **subordinated** (or **junior**) debt holders have contractually agreed to stand *behind* **senior** creditors—receiving a rupee only after every senior claim ahead of them has been paid in full.

Picture a massive **syndicated infrastructure loan**—a loan so large that a consortium of banks teams up under one shared agreement to finance it—say, to build an airport. Suppose $\text{SBI}$ holds the *first charge* on the underlying airport land, while $\text{HDFC}$ and $\text{ICICI}$ hold junior claims on subsequent liquidation proceeds. Because all three lent to the exact same airport company, all three face the same $\text{PD}$. Yet if the airport fails, auction proceeds from the land pay off $\text{SBI}$'s senior claim first; $\text{HDFC}$ and $\text{ICICI}$ share only the leftovers, meaning they carry a much higher $\text{LGD}$.

> [!abstract] Definition: Loss Given Default (LGD)
> **Loss Given Default ($\text{LGD}$)** is the proportion of $\text{EAD}$ that a lender actually loses following default, net of all recoveries and workout costs:
> $$
> \text{LGD} = 1 - \text{Recovery Rate} = 1 - R
> $$

Here $R \in [0, 1]$ is the fractional **recovery rate**—total post-default recoveries, *net* of recovery expenses and properly discounted back to the default date, divided by $\text{EAD}$. Historical corporate bond data confirms vividly how climbing down the seniority ladder drags recoveries downward and pushes $\text{LGD}$ upward:

| Bond Seniority Class | Average Recovery Rate ($R$) | Implied Average $\text{LGD}$ ($1 - R$) |
| :--- | :---: | :---: |
| **Senior secured** | $52.2\%$ | $47.8\%$ |
| **Senior unsecured** | $37.2\%$ | $62.8\%$ |
| **Senior subordinated** | $31.0\%$ | $69.0\%$ |
| **Subordinated** | $31.4\%$ | $68.6\%$ |
| **Junior subordinated** | $24.7\%$ | $75.3\%$ |

Moving from the front of the queue (senior secured, recovering $52.2\%$ on average) to the very back (junior subordinated, recovering just $24.7\%$) slashes expected recovery by more than half. *(The tiny $0.4\%$ inversion between senior subordinated at $31.0\%$ and subordinated at $31.4\%$ simply reflects finite-sample empirical noise across historical corporate defaults—statistically, both sit in the same low-thirties tier.)*

Just as with $\text{PD}$, how do banks actually *measure* $\text{LGD}$ in practice? Three established approaches exist, depending on whether the defaulted debt trades on an open market:

1. **Market LGD:** For publicly traded bonds, we do not have to wait years for a bankruptcy judge to finish the case. Investors immediately trade defaulted bonds on the **secondary market** (the marketplace where investors buy and sell already-issued securities among themselves) at steep discounts to **par** (face value). That trading price directly encodes the market's expectation of ultimate recovery—so if a defaulted bond trades at $52\%$ of face value shortly after default, market $\text{LGD} = 1 - 0.52 = 48\%$.
2. **Workout LGD:** Ordinary bank loans almost never trade on a liquid secondary market. Instead, the bank runs an internal **workout**—months or years of negotiating a debt restructuring, repossessing and auctioning collateral, or litigating in insolvency court. Workout $\text{LGD}$ tracks every actual rupee collected over that entire resolution period, explicitly works **net rather than gross** (a crucial overloaded accounting pair: *gross* means the raw total collected before expenses, whereas *net* means what truly remains after subtracting administrative, legal, advertising, and auction costs), and **discounts** those delayed cash flows back to the date of default. Why discount? Because of the time value of money: receiving ₹$49$ crore two years after default is worth strictly less than holding ₹$49$ crore *on* the default date, since for two full years the bank earned zero return on that frozen money while still paying interest to its own depositors. *(Quick intuition check: at a $10\%$ annual discount rate, ₹$49$ crore arriving two years later has a present value of only $49 / (1.10)^2 \approx$ ₹$40.5$ crore—raising effective loss severity dramatically!)*
3. **Implied Market LGD:** Rather than waiting for default to happen at all, analysts can back out an implied recovery rate (and thus $\text{LGD} = 1 - R$) indirectly from the *pre-default* market prices or credit spreads of risky bonds using a theoretical credit-pricing model (inverting relationships like the spread–hazard formula from earlier once $\lambda$ is pinned down).

> [!example] Example: Comparing Market LGD and Workout LGD
> A bank holds a senior secured bond with a face value of ₹$100$ crore issued by a firm that has just defaulted. Shortly after default, comparable defaulted bonds trade in the market at $52\%$ of par. Alternatively, under an internal workout process lasting two years, the bank collects gross recoveries of ₹$52$ crore but spends ₹$3$ crore in legal and recovery expenses. Compare the $\text{LGD}$ implications under the Market LGD and Workout LGD approaches.

**Solution:**
Under the **Market LGD** approach, the secondary-market price of comparable defaulted bonds lets us read off the recovery rate immediately—investors are willing to pay $52\%$ of par right now (which already bakes in their own forecast of legal fees, waiting time, and uncertainty), so:
$$
\text{LGD}_{\text{market}} = 1 - 0.52 = 48\%
$$
Under the **Workout LGD** approach, seeing ₹$52$ crore of gross cash collections might tempt a careless analyst into calling the loss $48\%$ as well—but two real-world deductions intervene. First, subtracting the ₹$3$ crore spent on lawyers and recovery operations trims the *net* cash recovery down to $52 - 3 =$ ₹$49$ crore, immediately bumping the undiscounted loss severity to $1 - 0.49 = 51\%$. Second, those ₹$49$ crore arrive spread over a *two-year* workout rather than instantaneously on the default date; discounting them back to present value at the default date shrinks their economic worth below ₹$49$ crore, pushing the true Workout $\text{LGD}$ **strictly above $51\%$**. Thus, Workout $\text{LGD}$ forces the bank to account for operational frictions and resolution delays that raw gross recoveries disguise. $\blacksquare$

#### Procyclicality and Downturn LGD

Pause right here and inspect a hidden assumption we just slipped past. Talking about $\text{PD}$, $\text{EAD}$, and $\text{LGD}$ in three tidy boxes makes it sound as if they move independently—like rolling three separate dice. *Does that happen during a severe recession?* Not a chance. When the macroeconomy contracts, all three pillars deteriorate **at the exact same time**—a mutually reinforcing spiral called **procyclicality** (meaning risk metrics worsen during busts and look rosily calm during booms, amplifying the business cycle). As unemployment rises and corporate revenues slump, borrowers miss payments and $\text{PD}$ spikes. Struggling households and firms desperately max out their credit cards and cash credit lines, pulling $\text{EAD}$ upward. And at that very worst moment, every bank simultaneously seizes and auctions collateral—homes, vehicles, factory machinery—dumping supply into a depressed market starved of cash-ready buyers; fire-sale collateral values plunge, recovery rates dry up, and $\text{LGD}$ surges.

To feel how sharply product design interacts with that downturn triple-whammy, picture two borrowers holding identical pristine $\text{CIBIL}$ scores above $800$ (so identical starting $\text{PD}$) and identical ₹$5$ lakh credit approvals—one takes a **secured vehicle term loan**, and the other carries an **unsecured revolving credit card**. If a sudden economic shock costs both borrowers their jobs and triggers default, the two losses look nothing alike. On the vehicle term loan, principal has been steadily amortizing downward (capping $\text{EAD}$), and the bank can repossess and resell the car to recover a hefty slice of the balance (keeping $\text{LGD}$ moderate). On the credit card, meanwhile, the borrower is likely to drain the *entire* ₹$5$ lakh limit buying groceries and paying rent right before defaulting ($\text{EAD}$ climbs to the ceiling), leaving the bank holding an unsecured claim that requires slow, expensive legal collection (pushing $\text{LGD}$ sky-high).

This distinction forces analysts to separate two lenses on credit risk parameters: **Through-the-Cycle ($\text{TTC}$)** estimates average performance smoothly across booms and recessions to capture a stable long-run baseline (useful for avoiding frantic rating whiplash), whereas **Point-in-Time ($\text{PIT}$)** estimates reflect *today's* current economic conditions, and **Downturn** estimates specifically reflect stressed recession conditions. Because long-run $\text{TTC}$ average recovery rates hide the fire-sale collateral crashes of a recession, bank regulators—under the Basel $2006$ framework and US Federal Reserve guidelines—mandate that banks plug a stressed **Downturn LGD ($\text{BLGD}$)**, rather than average **Expected LGD ($\text{ELGD}$)**, into capital formulas.

> [!theorem] Downturn LGD Formula (Basel / Federal Reserve)
> The stressed **Downturn LGD ($\text{BLGD}$)** is calculated from the expected through-the-cycle $\text{LGD}$ ($\text{ELGD}$) as:
> $$
> \text{BLGD} = 0.08 + 0.92 \times \text{ELGD}
> $$

Look at the structure of that linear mapping: it is a weighted average placing $92\%$ weight on the bank's long-run average loss severity $\text{ELGD}$ and $8\%$ weight on a total $100\%$ loss ($1.00$). Because $\text{ELGD} \le 1$, $\text{BLGD}$ is always at least as large as $\text{ELGD}$—and even if a bank boasts that its historical collateral recoveries averaged $100\%$ ($\text{ELGD} = 0$), the formula enforces a hard **$8\%$ downturn loss floor** ($\text{BLGD} = 0.08$), forcing banks to carry real buffers against correlated recessionary collateral crashes.

### Putting It Together: Expected Loss and Common Pitfalls

We now have all three modular ingredients in hand: the chance of failing ($\text{PD}$), the rupees exposed at failure ($\text{EAD}$), and the fraction of those exposed rupees permanently lost ($\text{LGD}$). Multiplying them gives the cornerstone equation of single-exposure credit risk:

> [!abstract] Definition: Expected Loss (EL)
> The **Expected Loss ($\text{EL}$)** of a credit exposure over a given horizon is the product of its Probability of Default, Exposure at Default, and Loss Given Default:
> $$
> \text{EL} = \text{PD} \times \text{EAD} \times \text{LGD}
> $$

Intuitively, $\text{EL}$ is a simple expected value in rupee terms: treating $\text{EAD}$ and $\text{LGD}$ at their expected default-conditional values, a borrower causes a loss of $\text{EAD} \times \text{LGD}$ with probability $\text{PD}$ and a loss of $0$ with probability $1 - \text{PD}$, giving mean loss $\text{PD} \times \text{EAD} \times \text{LGD}$.

Who supplies the three numbers in that equation when a regulator audits a bank? International banking standards are drafted by the **Basel Committee on Banking Supervision** (a consortium of global central banks and regulators housed in Basel, Switzerland, whose landmark accords—**Basel I**, **Basel II**, and **Basel III**—are enacted domestically by regulators such as the Reserve Bank of India). Rather than forcing every sophisticated bank to rely rigidly on external credit-rating agencies (the *Standardized Approach*), Basel II introduced the **Internal Ratings-Based ($\text{IRB}$) framework**, which lets approved banks feed their own statistically validated models into regulatory formulas—in two tiers of autonomy:

- **Foundation IRB ($\text{F-IRB}$):** The bank estimates **$\text{PD}$** internally, while the regulator prescribes standardized values for $\text{EAD}$ and $\text{LGD}$.
- **Advanced IRB ($\text{A-IRB}$):** The bank builds and validates internal models for **all three parameters**—$\text{PD}$, $\text{EAD}$, and $\text{LGD}$.

Even outside regulation, viewing every lending product through the lens of $\text{PD} \times \text{EAD} \times \text{LGD}$ reveals brilliant commercial strategy—different products engineer safety by clamping down on *different* levers. In an Indian **gold loan**, for instance, the lender does not obsess over income tax returns or credit scores; instead, it aggressively controls $\text{EAD}$ by capping the loan at $60\%\text{–}70\%$ of the pledged gold's market value (that $30\%\text{–}40\%$ safety margin off market value—a **collateral haircut**—leaves room for **accrued interest**, meaning unpaid interest ticking up since the last payment date, plus short-term dips in gold prices), and because gold can be auctioned in days with over $95\%$ recovery ($\text{LGD} < 5\%$), the product's $\text{EL}$ remains tiny almost regardless of borrower $\text{PD}$. In a **housing loan**, by contrast, the bank disburses huge multi-year sums where foreclosing (legally seizing and auctioning a family home) is slow, painful, and politically sensitive, so keeping **$\text{PD}$** ultra-low through strict income and employment verification becomes the dominant defense.

> [!example] Example: Baseline Portfolio Expected Loss
> A bank holds a corporate loan portfolio with a total Exposure at Default of ₹$1{,}000$ crore. The average one-year probability of default across these borrowers is $1\%$, and the average recovery rate upon default is $50\%$. Calculate the portfolio's Expected Loss.

**Solution:**
First convert the $50\%$ recovery rate into Loss Given Default: $\text{LGD} = 1 - R = 1 - 0.50 = 50\%$. Now multiply all three pillars together:
$$
\text{EL} = \text{PD} \times \text{EAD} \times \text{LGD} = 0.01 \times 1{,}000 \times 0.50 = \text{₹}5\text{ crore}
$$
Expressing ₹$5$ crore as a share of the ₹$1{,}000$ crore book gives $0.5\%$ ($50\text{ bps}$) per year. That is the average annual credit loss the bank should treat just like electricity bills or branch salaries—a routine, predictable cost of doing lending business. $\blacksquare$

Before moving beyond Expected Loss, lock away three mistakes that consistently trip up newcomers to credit analytics:

> [!warning] Three Common Misconceptions About PD, EAD, and LGD
> 1. **$\text{PD}$ is not Expected Loss:** A high-$\text{PD}$ borrower can still produce a very low $\text{EL}$ if backed by liquid, high-quality collateral (very low $\text{LGD}$), as in a gold loan.
> 2. **$\text{EAD}$ is not simply the current balance:** For revolving credit lines, distressed borrowers draw heavily on unused limits before failing, so $\text{EAD}$ must incorporate expected pre-default drawdowns via the $\text{LEF}$ ($\text{CCF}$).
> 3. **$\text{LGD}$ is not a fixed universal constant:** It varies dramatically across debt seniority classes, collateral types, legal/workout costs, resolution time, and economic cycles.

## Expected Loss vs. Unexpected Loss and Regulatory Capital

Take that ₹$1{,}000$ crore corporate book we just analyzed, where Expected Loss is ₹$5$ crore. Here is the million-rupee—or rather, multi-crore—question: *should the bank lock away ₹$5$ crore of shareholder money, pat itself on the back, and declare itself safe?* **No!** Confusing Expected Loss with bank capital is one of the most dangerous blunders in all of risk management, because ₹$5$ crore is only the *average* year—and banks do not collapse in average years.

### Two Tiers of Credit Risk Management

Think of **Expected Loss ($\text{EL}$)** like your average morning commute. If getting to campus takes $40$ minutes on an ordinary day, you are never "shocked" when it takes $40$ minutes; you simply wake up $40$ minutes early every single morning. In the exact same way, $\text{EL}$ is a routine, foreseeable cost of running a bank. Banks cover $\text{EL}$ upfront through two normal business mechanisms: embedding a credit risk premium into the interest rate charged to every borrower (e.g., adding at least $50\text{ bps}$ on the loan book above), and setting aside routine **loan-loss provisions** (recall from Week 3: accounting expense reserves carved out of profits *before* losses finalize, such as the three-stage provisioning ladder—Stage $1$ performing, Stage $2$ deteriorated, and Stage $3$ credit-impaired—under Ind $\text{AS}$ / $\text{IFRS}$ accounting standards).

**Unexpected Loss ($\text{UL}$)** is the extra buffer you build into your schedule on final-exam day because once in a while a monsoon floods the highway and your $40$-minute commute doubles to $80$ minutes. Return to our ₹$1{,}000$ crore loan book (baseline $\text{PD} = 1\%$, $\text{LGD} = 50\%$, budgeted $\text{EL} =$ ₹$5$ crore). Imagine that in Year $3$, a sharp recession hits and the actual realized default rate triples from $1\%$ to $3\%$ while $\text{LGD}$ stays at $50\%$. Realized credit losses explode to:
$$
\text{Actual Loss} = 0.03 \times 1{,}000 \times 0.50 = \text{₹}15\text{ crore}
$$
Interest pricing and routine provisions only prepared the bank for ₹$5$ crore, leaving an **unbudgeted deficit of ₹$15 - 5 =$ ₹$10$ crore**. Who swallows that unexpected ₹$10$ crore blow so ordinary depositors do not lose their savings? The bank's **shareholders**, via **shareholder equity capital**. *(A quick Finance-101 mental check: bank "capital" is not a stack of cash locked in a vault—it is a funding buffer on the right-hand side of the balance sheet! Because $\text{Assets (Loans)} = \text{Liabilities (Deposits + Borrowings)} + \text{Equity (Shareholders' Stake)}$, when ₹$10$ crore of loans suddenly go uncollectible, Assets drop by ₹$10$ crore. Depositors' claims do **not** drop—they are still legally owed every rupee—so Shareholders' Equity shrinks rupee-for-rupee by ₹$10$ crore to keep the equation balanced. As long as Equity stays positive, the bank remains solvent and depositors stay completely safe; the instant unexpected losses wipe out Equity, the bank fails.)*

> [!abstract] Definition: Expected Loss vs. Unexpected Loss
> - **Expected Loss ($\text{EL}$):** The deterministic mean (first moment) of the credit loss distribution. It is an anticipated annual cost covered by **loan pricing** (interest rate spreads) and **provisions**.
> - **Unexpected Loss ($\text{UL}$):** The volatility or dispersion (standard deviation / tail deviation above the mean) of actual losses around $\text{EL}$. It represents severe, unpredictable loss spikes absorbed by **shareholder equity capital**.

### Why Credit Loss Distributions Differ from Market Risk

Once we agree that shareholders' equity must absorb severe spikes *above* $\text{EL}$, a data scientist immediately asks: *how do we size that tail spike?* In **market risk** (tracking daily profit and loss on traded stocks, currencies, or commodities), analysts routinely compute **Value at Risk ($\text{VaR}$)**—the loss threshold that actual losses will not exceed with a chosen confidence level (say, $99\%$) over a given horizon—using the simple **variance–covariance ($\text{Gaussian}$) method**, which multiplies the loss standard deviation $\sigma$ by a standard normal $z$-score (such as $1.65$ or $2.33$). Why does that shortcut fail spectacularly for credit risk?

Because lending has a radically **asymmetric payoff**. Quick intuition check: if you buy ₹$100$ of a company's stock, it can rise by ₹$30$ or fall by ₹$30$—gains and losses look roughly symmetric, producing an approximately bell-shaped (normal) distribution. Now instead *lend* that company ₹$100$ for one year at $10\%$ interest. What is your absolute best-case outcome? The company repays on time and you earn a capped profit of +₹$10$—even if the company invents a cure for aging and its stock triples, you still get only +₹$10$! What is your worst-case outcome? The company collapses and you lose up to −₹$100$ (less recovery). Across a whole portfolio of loans, in most years almost everyone pays their $\text{EMIs}$ and coupons on schedule, piling up a tall probability spike at zero or very small losses. Yet every few decades, a systemic downturn unleashes a wave of simultaneous defaults, dragging out a long, heavy (**fat**) right tail of catastrophic losses. Because a strongly positively skewed distribution hides vastly more probability mass in its right tail than a normal bell curve with the same mean and variance, multiplying $\sigma$ by $2.33$ dangerously understates insolvency risk. We need a model built explicitly for skewed credit loss distributions.

| Dimension | Market Risk | Credit Risk |
| :--- | :--- | :--- |
| **Loss Shape** | Gains and losses roughly symmetric | Mostly zero or small losses; occasional severe losses |
| **Distribution** | Approximately normal (bell-shaped) | Positively skewed with a tall peak near zero and a fat right tail |
| **$\text{VaR}$ Modeling** | Variance–covariance $\text{VaR}$ works reasonably well | Requires explicit modeling of the skewed loss distribution |

### Basel IRB Capital, Vasicek WCDR, and Maturity Adjustment

To capture that heavy right tail consistently across banks worldwide, the **Basel IRB** framework picks a tough survival standard: a **$99.9\%$ confidence level** over a one-year horizon. That means a bank must hold enough cushion to survive a credit catastrophe so extreme that it should hit only **once in $1{,}000$ years**. The total loss sitting at the $99.9\text{th}$ percentile of the skewed loss distribution is the bank's **Credit Value at Risk ($\text{Credit VaR}$)**, driven by a stressed **Worst-Case Default Rate ($\text{WCDR}$)**—the $99.9\text{th}$-percentile default fraction when a $1$-in-$1{,}000$-year recession strikes.

Crucially, remember our two-tier rule: shareholders' equity does *not* need to fund the *entire* $99.9\%$ loss measured all the way from zero, because loan pricing and provisions have already absorbed the baseline Expected Loss ($\text{EAD} \times \text{LGD} \times \text{PD}$). Regulatory capital only needs to bridge the **unexpected gap** between the $99.9\%$ worst-case loss and Expected Loss—i.e., $\text{EAD} \times \text{LGD} \times (\text{WCDR} - \text{PD})$. Losses out beyond the $99.9\text{th}$ percentile (the remote $0.1\%$ ultra-tail) are accepted as residual business risk, since insuring against a $100\%$ loss would require funding every loan purely with equity and eliminating banking altogether.

How do we calculate $\text{WCDR}$ from a loan's ordinary average $\text{PD}$? Basel uses **Oldřich Vasicek's formula**. We will derive every single algebraic step from a structural default model in Section 4.3, but you do not need to wait until then to understand what the formula *does*:
1. Start with the loan's ordinary average default probability $\text{PD}$ and convert it into a standard normal threshold (a $z$-score) via the inverse standard normal cumulative distribution function ($\text{CDF}$), $N^{-1}(\text{PD})$. (For $\text{PD} = 1\%$, this threshold sits way down in the left tail at $-2.326$.)
2. Shift that threshold upward (making default more likely) by adding a $1$-in-$1{,}000$-year adverse economy-wide shock $N^{-1}(0.999) \approx 3.090$, weighted by $\sqrt{\rho}$, where **asset correlation $\rho \in [0, 1]$** measures how tightly borrowers' underlying financial health rises and falls together with the overall economy.
3. Divide by $\sqrt{1 - \rho}$—the remaining weight on purely borrower-specific randomness—and map the shifted $z$-score back into a probability using the standard normal $\text{CDF}$ $N(\cdot)$. Notice the instant sanity check: if $\rho = 0$ (borrowers have zero shared exposure to the economy), $\text{WCDR}$ collapses right back to $\text{PD}$!

Finally, Basel adds two practical regulatory steps for corporate exposures:
- **Maturity Adjustment ($\text{MA}$):** Even though capital is measured over a *one-year* horizon, a $5$-year corporate loan is riskier than a $1$-year loan with the exact same $\text{PD}$. Why? Because even if the $5$-year borrower does not default *this* year, it can be *downgraded* this year—and locking in a bruised borrower's old interest rate for four more years erodes the loan's economic market value much more severely than holding it for one remaining month. Moreover, ultra-safe, low-$\text{PD}$ firms actually carry a *steeper* maturity multiplier (captured by the slope factor $b$ decreasing with $\text{PD}$), because an **Aaa** firm has far more rating rungs to fall during a downgrade than a **B**-rated firm already hovering near the bottom. Plug in $M = 1$ year to verify the anchor: $\text{MA} = (1 - 1.5b)/(1 - 1.5b) = 1$, meaning a $1$-year loan takes zero extra maturity penalty, while anything longer than $1$ year (such as the standard $M = 2.5$-year benchmark) gets scaled up.
- **Risk-Weighted Assets ($\text{RWA}$):** Historically, Basel frames solvency as a *ratio*: a bank's capital must equal at least **$8\%$** of its **Risk-Weighted Assets ($\text{RWA}$)**—meaning $\text{Capital} \ge 0.08 \times \text{RWA}$, where riskier loans receive higher "risk weights" so they require more equity per rupee lent. Once the IRB formula computes the exact required rupee $\text{Capital}$ directly, flipping the inequality gives $\text{RWA} = \text{Capital} / 0.08 = 12.5 \times \text{Capital}$ (since $1 / 0.08 = 12.5$). That lets regulators display internal-model capital side by side on the exact same $\text{RWA}$ scorecard used by older standardized rules.

> [!theorem] Basel IRB Regulatory Capital and Risk-Weighted Assets (RWA)
> For an exposure with $\text{EAD}$, $\text{LGD}$, one-year $\text{PD}$, and $99.9\%$ Worst-Case Default Rate $\text{WCDR}$, the baseline regulatory capital requirement (for unexpected loss) is:
> $$
> \text{Capital} = \text{EAD} \times \text{LGD} \times (\text{WCDR} - \text{PD})
> $$
> where $\text{WCDR}$ is computed via the **Vasicek formula** (derived from first principles in Section 4.3) using the standard normal $\text{CDF}$ $N(\cdot)$, its inverse $N^{-1}(\cdot)$, and asset correlation $\rho$:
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

Let's walk through a concrete corporate Basel IRB computation—and watch how sharply this risk-sensitive formula diverges from the blunt, one-size-fits-all buckets of older regulatory eras.

> [!example] Example: Basel IRB Capital & RWA vs. Older Basel Frameworks
> A bank holds a ₹$100$ crore portfolio of loans to A-rated corporate borrowers with $\text{PD} = 0.1\%$ ($0.001$), $\text{LGD} = 60\%$, and average effective maturity $M = 2.5$ years. Under the Basel corporate correlation formula, the $99.9\%$ $\text{WCDR}$ for $\text{PD} = 0.1\%$ is $3.4\%$. Calculate the maturity factor $b$, the Maturity Adjustment $\text{MA}$, the required capital, and the Risk-Weighted Assets ($\text{RWA}$), and compare the $\text{RWA}$ with Basel I and the Basel II Standardized Approach.

**Solution:**
First, let's find the maturity slope factor $b$ by plugging $\text{PD} = 0.001$ (for which $\ln(0.001) \approx -6.9078$) into the calibrated Basel formula:
$$
\begin{aligned}
b &= \bigl[0.11852 - 0.05478 \ln(0.001)\bigr]^2 \\
  &= \bigl[0.11852 - 0.05478(-6.9078)\bigr]^2 \\
  &= (0.11852 + 0.37841)^2 = (0.49693)^2 \approx 0.247
\end{aligned}
$$
Because this portfolio sits right at the benchmark effective maturity $M = 2.5$ years, the $(M - 2.5)b$ term in the numerator vanishes cleanly, leaving:
$$
\text{MA} = \frac{1}{1 - 1.5 \times 0.247} = \frac{1}{1 - 0.3705} = \frac{1}{0.6295} \approx 1.59
$$
That $1.59$ multiplier means holding an A-rated corporate exposure for $2.5$ years instead of $1$ year raises its capital charge by nearly $59\%$—capturing the mark-to-market downgrade danger we just discussed.

Next, we calculate the required unexpected-loss equity capital (note that the baseline $\text{EL}$ here is just $100 \times 0.60 \times 0.001 =$ ₹$0.06$ crore, whereas the $99.9\%$ default rate jumps $34$-fold to $3.4\%$, giving an unexpected jump $\text{WCDR} - \text{PD} = 0.034 - 0.001 = 0.033$) and scale by $12.5$ to obtain $\text{RWA}$:
$$
\begin{aligned}
\text{Capital} &= \text{EAD} \times \text{LGD} \times (\text{WCDR} - \text{PD}) \times \text{MA} \\
               &= 100 \times 0.60 \times (0.034 - 0.001) \times 1.5886 \approx \text{₹}3.14\text{ crore} \\
\text{RWA}     &= 12.5 \times 100 \times 0.60 \times (0.034 - 0.001) \times 1.59 \approx \text{₹}39.3\text{ crore}
\end{aligned}
$$
*(Note: using unrounded intermediate precision gives $\text{MA} \approx 1.5883$, $\text{Capital} \approx \text{₹}3.145\text{ crore}$, and $\text{RWA} \approx \text{₹}39.31\text{ crore}$, matching the standard reported ₹$3.14$ crore and ₹$39.3$ crore figures.)*

Now stack three generations of banking regulation side by side for this **exact same** ₹$100$ crore book of high-quality A-rated loans:
- **Basel I:** Lumps *every* corporate loan—whether rock-solid **Aaa** or teetering **Caa**—into a flat $100\%$ risk weight, producing $\text{RWA} =$ ₹$100$ crore (requiring ₹$8.00$ crore of equity at $8\%$).
- **Basel II Standardized Approach:** Reads the external "A" credit rating and assigns a $50\%$ risk weight, trimming $\text{RWA}$ in half to ₹$50$ crore (₹$4.00$ crore of equity).
- **Basel II/III IRB Approach:** Explicitly prices the very low $0.1\%$ $\text{PD}$ and $60\%$ $\text{LGD}$, lowering $\text{RWA}$ further to ₹$39.3$ crore (roughly ₹$3.14$ crore of equity at $8\%$).

Wait—why did moving from Basel I to IRB matter so much in practice? Because under Basel I's flat $100\%$ weight, a bank had to lock up the exact same ₹$8$ crore of expensive equity for a safe A-rated company paying modest interest as for a risky junk-rated company paying huge interest—perversely tempting banks to drop safe borrowers and chase riskier ones! Risk-sensitive capital reverses that distortion, freeing excess capital on high-quality lending while demanding much heavier buffers on genuinely risky loans. $\blacksquare$

Yet even risk sensitivity brings a subtle macro side effect—returning to our theme of procyclicality:

> [!note] Counteracting Procyclicality Under Basel III
> Because risk-sensitive IRB capital rises automatically during recessions (as $\text{PD}$s and effective correlations spike), a bank whose equity sits barely above the $8\%$ minimum could suddenly breach its limit right in the middle of a downturn—forcing it to slash new lending and deepening the recession (a "credit crunch"). To build shock absorbers *before* trouble arrives, **Basel III** layered two dynamic capital buffers on top of minimum regulatory requirements (both expressed as percentages of $\text{RWA}$):
> 1. **Capital Conservation Buffer ($2.5\%$):** A permanent extra equity cushion sitting above the minimum requirement to absorb stress losses. If a bank dips into this buffer during bad times, it is not immediately shut down; instead, regulators restrict dividend payouts and executive bonuses so retained profits rebuild the cushion.
> 2. **Countercyclical Capital Buffer (up to $2.5\%$):** A time-varying cushion switched *on* during booming expansions with rapid credit growth ("saving during sunny weather") and *released* back to $0\%$ during recessions so banks can absorb systemic shocks and keep lending steadily to the real economy.

---

# 4.2 Expected Loss and Portfolio Risk Basics

In Section 4.1, we zoomed in on a single loan—splitting its average loss into $\text{PD} \times \text{EAD} \times \text{LGD}$ and reading off the equity buffer required for an extreme loss spike. Yet no commercial bank makes just one loan; a real bank holds thousands or millions of loans sitting side by side on the same balance sheet. Stepping back from a single exposure to the entire portfolio reveals the single most important principle in portfolio credit risk: **you cannot simply add up individual loan risks to find total portfolio risk.** While Expected Loss adds cleanly in a straight line, Unexpected Loss is governed by *how borrowers move relative to one another*—and understanding that interaction is what unlocks the mathematics of diversification, pricing, and capital allocation.

## Portfolio Aggregation of Risk

Imagine a junior credit analyst reviewing three brand-new corporate loans in a spreadsheet. In Column D, she adds their individual Expected Losses to get the portfolio's Expected Loss. Feeling efficient, she drags the exact same `=SUM()` formula across to Column E to add their individual Unexpected Losses. Column D is mathematically exact to the last decimal place; Column E is dramatically wrong. Why do the two tiers of credit loss obey completely different arithmetic?

### Why Expected Loss Is Additive but Unexpected Loss Is Not

From probability theory, Expected Loss is simply the **mean** (first moment) of a loan's random rupee loss $L_i$. Because expectation $E[\cdot]$ is a linear operator—whether variables are tightly linked, completely independent, or moving in exact opposite directions—the expected value of a sum is *always* identical to the sum of the expected values.

**Unexpected Loss**, by contrast, measures dispersion around that mean—built from **variance** and **standard deviation** (second moments) or tail quantiles. Variance is *not* linear: when you add two random losses, the uncertainty of the combined loss depends not only on how volatile each loan is alone, but also on their **covariance**—whether they tend to fail during the same bad year or take turns stumbling in different years.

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

Unpack the geometry hidden inside that single cross-term $2\operatorname{Cov}(L_A, L_B)$ (writing $\sigma_A = \sqrt{\operatorname{Var}(L_A)}$ and $\sigma_B = \sqrt{\operatorname{Var}(L_B)}$ for each loan's standalone loss standard deviation):

- **Zero covariance ($\operatorname{Cov}(L_A, L_B) = 0$):** The two loans are uncorrelated (for example, independent defaults). By the Pythagorean theorem, $\text{SD}(L_A + L_B) = \sqrt{\sigma_A^2 + \sigma_B^2}$, which is strictly smaller than the naive sum $\sigma_A + \sigma_B$. Because one loan is unlikely to default in the exact same year as the other, combining them dampens overall volatility—the essence of **diversification**.
- **Negative covariance ($\operatorname{Cov}(L_A, L_B) < 0$):** The two loans naturally hedge each other. Imagine lending simultaneously to an oil-importing road contractor (whose profits suffer when crude prices soar) and a petroleum exporter (whose profits surge when crude prices soar). Good fortune on one loan actively cushions stress on the other, slashing portfolio standard deviation even below $\sqrt{\sigma_A^2 + \sigma_B^2}$.
- **Positive covariance ($\operatorname{Cov}(L_A, L_B) > 0$):** The two loans rise and fall on the same tide—say, a cement manufacturer and its limestone supplier, both thriving when construction booms and stumbling together when building freezes. Joint stress inflates portfolio variance, pulling $\text{SD}(L_A + L_B)$ back up toward the worst-case naive sum $\sigma_A + \sigma_B$ (which is hit only at perfect correlation $+1$).

Extend that two-loan equation to an $N$-loan portfolio and the headline grows even louder:
$$
\operatorname{Var}\!\left(\sum_{i=1}^{N} L_i\right) = \sum_{i=1}^{N} \operatorname{Var}(L_i) + \sum_{i=1}^{N}\sum_{j \neq i} \operatorname{Cov}(L_i, L_j)
$$
There are only $N$ standalone variance terms, but $N(N - 1)$ pairwise covariance terms! In a $1{,}000$-loan portfolio, that is $1{,}000$ individual variances versus $999{,}000$ pairwise covariances. First, let's verify the easy linear side—aggregating portfolio Expected Loss—before we tackle joint outcomes and covariance directly.

> [!example] Example: Aggregating Portfolio Expected Loss
> A bank holds three corporate loans with the following one-year credit parameters:
> - **Loan A:** $\text{EAD} =$ ₹$200$ crore, $\text{PD} = 1.0\%$, $\text{LGD} = 45\%$
> - **Loan B:** $\text{EAD} =$ ₹$150$ crore, $\text{PD} = 2.0\%$, $\text{LGD} = 60\%$
> - **Loan C:** $\text{EAD} =$ ₹$100$ crore, $\text{PD} = 0.5\%$, $\text{LGD} = 40\%$
>
> Compute the total portfolio exposure and the portfolio Expected Loss.

**Solution:**
We first compute each loan's standalone Expected Loss via $\text{EL}_i = \text{PD}_i \times \text{EAD}_i \times \text{LGD}_i$:
$$
\begin{aligned}
\text{EL}_A &= 0.010 \times 200 \times 0.45 = \text{₹}0.90\text{ crore} \\
\text{EL}_B &= 0.020 \times 150 \times 0.60 = \text{₹}1.80\text{ crore} \\
\text{EL}_C &= 0.005 \times 100 \times 0.40 = \text{₹}0.20\text{ crore}
\end{aligned}
$$
Notice that even though Loan B is *smaller* than Loan A (₹$150$ crore vs. ₹$200$ crore), its Expected Loss is *double* Loan A's because both its $\text{PD}$ and $\text{LGD}$ are elevated. Summing exposures and expected losses across all three facilities gives:
$$
\begin{aligned}
\text{Total EAD} &= 200 + 150 + 100 = \text{₹}450\text{ crore} \\
\text{EL}_{\text{portfolio}} &= 0.90 + 1.80 + 0.20 = \text{₹}2.90\text{ crore}
\end{aligned}
$$
Because expectation is linear, this ₹$2.90$ crore figure (about $0.64\%$ of total $\text{EAD}$) is *exact*—whether Loans A, B, and C belong to three unrelated industries or sit right next door to each other in the same industrial park. $\blacksquare$

### Joint Probabilities and the CreditMetrics Framework

Now cross over from Column D to Column E: how do we actually compute portfolio *Unexpected Loss*? Clearly, knowing each loan's individual (**marginal**) default probability is no longer enough—we need the **joint probability distribution** covering every *combination* of borrower outcomes simultaneously. *(Quick heads-up on an overloaded term you will hear constantly in finance: **marginal** here uses its probability-theory meaning—the standalone probability distribution of a single variable ignoring others. Later in this very section, in **Marginal Risk Contribution**, it shifts to its calculus/economics meaning—the incremental change caused by adding one extra unit. And elsewhere in finance, **margin** means something else entirely: collateral cash deposited to secure a brokerage or derivative trade, or a bank's net profit percentage!)*

There is a second piece of real-world realism we should capture while building that joint distribution. Up to now, we treated a loan as binary—either it pays everything or it defaults. Yet a bank can lose economic value *even without an outright default* through **credit migration** (a change in the borrower's credit rating). Suppose you lent a company ₹$100$ crore for five years at a locked-in coupon rate of $8\%$. One year later, the company is still paying on time, but a rating agency downgrades it from **A** to **Baa**. Investors in the market now demand, say, $9.5\%$ (a wider credit spread over the risk-free rate) to hold four-year **Baa** debt. If you value your loan at what a buyer would actually pay for it today—known as **mark-to-market ($\text{MtM}$) valuation**—you must discount its old, fixed $8\%$ coupon stream at the new, higher $9.5\%$ yield, pushing the loan's market value *below* its ₹$100$ crore face value. Conversely, if the borrower gets *upgraded* to **Aa**, its required credit spread shrinks, discounting the locked-in $8\%$ coupons at a lower yield and pushing the loan's mark-to-market price *above* ₹$100$ crore (for instance, to ₹$104$ crore).

To track every joint upgrade, downgrade, stay, and default across a portfolio, watch how quickly the state space explodes. Even with just **two** loans, if each can transition among $8$ standard credit rating grades (say, **AAA** down to **Default**), there are $8 \times 8 = 64$ possible joint year-end states. With $N$ loans, brute-force enumeration explodes exponentially to **$8^N$ states**—already over a billion states for just $10$ loans! Solving that valuation-and-aggregation puzzle for real institutional portfolios inspired the landmark **CreditMetrics** framework, pioneered by JPMorgan in $1997$. Its recipe proceeds in six logical steps:

1. **Describe each loan:** Record every facility's **tenor** (total or remaining lifetime until maturity), current credit rating, principal amount, and contractual coupon or interest rate.
2. **Adopt a rating transition matrix and horizon:** Choose a uniform risk horizon (typically one year) and load a historical transition probability matrix giving the chance that a borrower migrates from its starting grade to every other rating grade (including default).
3. **Revalue each loan across all year-end ratings:** For each non-default rating grade, compute the loan's mark-to-market price at year-end by discounting its remaining promised cash flows using the **forward credit spread curve** (the term structure of expected risk-free rates plus credit spreads starting one year from today for that rating class across remaining maturities). For the default state, assign the expected recovery value, $\text{EAD} \times (1 - \text{LGD})$.
4. **Compute joint transition probabilities:** Build the probability of every combined portfolio outcome. Under statistical independence, each joint state's probability is just the product of the individual loans' transition probabilities; under correlation, joint probabilities must embed borrower dependence (we will see exactly how in Section 4.3).
5. **Aggregate portfolio values per joint state:** Inside each joint state, add up the revalued rupee amounts of all loans in the portfolio to construct the full discrete probability distribution of year-end portfolio value.
6. **Extract portfolio risk moments:** Compute the portfolio's mean (expected year-end value) and standard deviation (Unexpected Loss)—or read off extreme lower-tail quantiles such as $99.9\%$ Credit $\text{VaR}$—directly from that distribution.

When $N$ is in the hundreds or thousands and writing out $8^N$ rows is physically impossible, CreditMetrics sidesteps the curse of dimensionality using two computational workhorses familiar to data scientists: a **Gaussian copula** (a statistical wrapper that keeps each borrower's own historical rating-transition probabilities intact while tying borrowers together through a correlated multivariate normal vector—we unpack its mechanics step by step in Section 4.3) paired with **Monte Carlo simulation** (drawing tens or hundreds of thousands of correlated random rating scenarios on a computer, summing the revalued loans inside each draw, and reading the mean, standard deviation, and tail quantiles right off the simulated histogram).

For two simplified three-state loans, however, $3 \times 3 = 9$ states fit right on the page—so let's run the complete CreditMetrics algorithm by hand and watch the diversification discount pop straight out of the numbers!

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
Notice first how the revaluation values in the prompt already reflect Step $3$ of CreditMetrics: staying at the same rating leaves each loan right at its ₹$100$ crore par value; an upgrade trims spreads and boosts market value above par (₹$104$ crore for A, ₹$102$ crore for B); and default drops each loan to its recovery value $100 \times (1 - 0.60) =$ ₹$40$ crore.

1. **Standalone moments:**
   For Loan A, taking the probability-weighted average $E[V_A] = \sum p_s V_{A,s}$ and variance $\operatorname{Var}(V_A) = \sum p_s (V_{A,s} - E[V_A])^2$:
   $$
   \begin{aligned}
   E[V_A] &= 0.05(104) + 0.90(100) + 0.05(40) = 5.20 + 90.00 + 2.00 = \text{₹}97.20\text{ crore} \\
   \operatorname{Var}(V_A) &= 0.05(104 - 97.20)^2 + 0.90(100 - 97.20)^2 + 0.05(40 - 97.20)^2 \\
                           &= 2.312 + 7.056 + 163.592 = 172.96 \\
   \sigma_A &= \sqrt{172.96} \approx \text{₹}13.15\text{ crore}
   \end{aligned}
   $$
   Look at where almost all of Loan A's variance comes from: the tiny $5\%$ default state alone contributes $163.592$ out of $172.96$ ($94.6\%$ of total variance!) because of the huge asymmetric drop from ₹$97.20$ crore down to ₹$40$ crore. Doing the same for the riskier Loan B:
   $$
   \begin{aligned}
   E[V_B] &= 0.03(102) + 0.88(100) + 0.09(40) = 3.06 + 88.00 + 3.60 = \text{₹}94.66\text{ crore} \\
   \operatorname{Var}(V_B) &= 0.03(102 - 94.66)^2 + 0.88(100 - 94.66)^2 + 0.09(40 - 94.66)^2 \\
                           &= 1.616 + 25.094 + 268.894 = 295.604 \\
   \sigma_B &= \sqrt{295.604} \approx \text{₹}17.19\text{ crore}
   \end{aligned}
   $$

2. **Joint $9$-state distribution under independence:**
   Because the two borrowers are statistically independent, each joint probability equals the product $P(A\text{ state}) \times P(B\text{ state})$, and the combined year-end value is simply $V_A + V_B$:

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

   Notice the dramatic tail compression inside that table: Loan A defaults $5\%$ of the time and Loan B defaults $9\%$ of the time, yet *both* wipe out together (portfolio plunging to ₹$80$ crore) only $0.45\%$ of the time—less than once every $200$ years!

3. **Portfolio moments and diversification benefit:**
   Taking the probability-weighted sum of the $9$ combined values in the table (or invoking linearity of expectation straight away) gives the exact same expected portfolio value:
   $$
   E[V_A + V_B] = E[V_A] + E[V_B] = 97.20 + 94.66 = \text{₹}191.86\text{ crore}
   $$
   Under independence, $\operatorname{Cov}(V_A, V_B) = 0$, so the cross-term vanishes and variances add directly (meaning standard deviations add via the square root of the sum of squares):
   $$
   \sigma_{\text{portfolio}} = \sqrt{\operatorname{Var}(V_A) + \operatorname{Var}(V_B)} = \sqrt{172.96 + 295.604} = \sqrt{468.564} \approx \text{₹}21.65\text{ crore}
   $$
   Had we copied our careless analyst's spreadsheet habit and naively added the two standalone standard deviations, we would have predicted $\sigma_A + \sigma_B = 13.15 + 17.19 =$ ₹$30.34$ crore. The gap—$30.34 - 21.65 =$ **₹$8.69$ crore**—is our exact quantitative proof of the **diversification benefit under independence**. $\blacksquare$

Now picture those $9$ rows arranged as a $3 \times 3$ grid (Loan A's three states along the rows, Loan B's three states along the columns), and ask: *what happens the moment we drop independence and dial up **positive correlation** between Loan A and Loan B?* Each loan's individual row sums and column sums (their marginal probabilities) stay completely fixed, so expected value $E[V_A + V_B]$ does not budge a single paise. However, probability mass migrates **away from the off-diagonal offsetting cells**—such as `(Upgrade, Default)` and `(Default, Upgrade)`—and piles **onto the main diagonal**, especially the bottom-right `(Default, Default)` cell, pushing the probability of simultaneous collapse well above $0.45\%$. Visually, the portfolio loss distribution flattens and stretches outward, stuffing far more mass into the extreme tail and hauling portfolio $\text{UL}$ right back up toward the naive sum $\sigma_A + \sigma_B$.

## Diversification Benefits and Marginal Risk Pricing

If putting just *two* independent loans side by side shaved ₹$8.69$ crore off combined volatility, what happens when we scale that idea up to hundreds or thousands of loans? As a bank slices a fixed lending budget into ever-smaller pieces across many borrowers, *what shrinks—and what stubbornly refuses to vanish?*

### The Granularity Effect

**Granularity** describes how finely a loan portfolio is chopped up into small, individual pieces rather than concentrated in a few giant, "lumpy" bets. Compare two hypothetical banks, Bank A and Bank B, each lending the exact same grand total of ₹$1$ billion (₹$1{,}000$ million) to borrowers who all share $\text{PD} = 1\%$ and $\text{LGD} = 40\%$:

- **Bank A** spreads its ₹$1$ billion finely across **$1{,}000$ independent small borrowers** at ₹$1$ million each.
- **Bank B** packs its entire ₹$1$ billion into just **$10$ giant borrowers** at ₹$100$ million each.

First compute Expected Loss for both banks: $\text{EL} = 0.01 \times 1{,}000 \times 0.40 =$ ₹$4$ million. Their Expected Losses are **100% identical**! On average, Bank A loses $10$ tiny loans ($\text{₹}10\text{ million} \times 0.40 = \text{₹}4\text{ million}$), and Bank B loses $0.1$ giant loans per year (say, one giant borrower every ten years, averaging the same ₹$4$ million/year). Yet common sense screams that Bank A sleeps far better at night than Bank B: if *one* borrower collapses at Bank B, a full tenth ($10\%$) of the entire loan book blows up in one stroke (an immediate ₹$40$ million loss—ten times the annual budget!), whereas even if $10$ borrowers collapse at Bank A, only $1\%$ of the book is impaired (right on budget at ₹$4$ million).

In statistics, this is simply the variance of a sample mean! Writing the portfolio's fractional percentage loss as $\bar{L} = \frac{1}{N}\sum_{i=1}^{N} l_i$, where each loan's fractional loss $l_i$ is drawn independently from the same distribution (here $l_i = 0.40$ with probability $0.01$ and $l_i = 0$ with probability $0.99$), yields the **granularity effect** acting strictly on *Unexpected Loss*.

> [!theorem] The Granularity Effect
> For a portfolio of $N$ equal-sized exposures with independent, identically distributed (i.i.d.) fractional losses, the variance of the portfolio's percentage loss declines in proportion to $1/N$, and its standard deviation ($\text{UL}$) declines in proportion to $1/\sqrt{N}$:
> $$
> \operatorname{Var}(\text{Portfolio Loss Rate}) \approx \frac{\operatorname{Var}(\text{Single-Loan Loss Rate})}{N}, \qquad \operatorname{SD}(\text{Portfolio Loss Rate}) \approx \frac{\operatorname{SD}(\text{Single-Loan Loss Rate})}{\sqrt{N}}
> $$

Quick Bernoulli check to verify Bank A vs. Bank B right on the spot: each loan's fractional loss $l_i$ is $\text{LGD} \times \text{Bernoulli}(\text{PD})$, so its standalone standard deviation is $\text{LGD}\sqrt{\text{PD}(1 - \text{PD})} = 0.40\sqrt{0.01 \times 0.99} \approx 3.98\%$ of loan face value. Dividing by $\sqrt{N}$:
- For **Bank A ($N = 1{,}000$):** $\text{SD} \approx 3.98\% / \sqrt{1{,}000} \approx 0.13\%$ of total exposure (just ₹$1.26$ million)—a razor-sharp, predictable bell spike hugging ₹$4$ million.
- For **Bank B ($N = 10$):** $\text{SD} \approx 3.98\% / \sqrt{10} \approx 1.2\%\text{–}1.26\%$ of total exposure (₹$12.6$ million)—exactly $\sqrt{100} = 10$ times wider!

Even in realistic credit books where loans share a *low* positive pairwise correlation rather than strict zero independence, adding the first few dozen similarly sized borrowers slices portfolio volatility dramatically:

| Number of Loans ($N$) | Portfolio Loss $\text{SD}$ as $\%$ of Total $\text{EAD}$ |
| :---: | :---: |
| $1$ | $9.5\%$ |
| $5$ | $4.6\%$ |
| $20$ | $2.4\%$ |
| $100$ | $1.3\%$ |

*Table: Illustrative decay of portfolio standard deviation with increasing loan count (low pairwise correlation, similar loan sizes).*

Wait—pause like a detective and stare at the top and bottom rows of that table! Under *strict* $1/\sqrt{N}$ independence scaling, multiplying $N$ by $100$ (from $1$ to $100$) should divide the standard deviation by $\sqrt{100} = 10$, dropping $9.5\%$ all the way to $0.95\%$. Instead, it stalls higher at **$1.3\%$**. That tiny gap between $0.95\%$ and $1.3\%$ is the clue pointing straight to the fundamental ceiling of diversification.

### Idiosyncratic vs. Systematic Risk

If dividing by $\sqrt{N}$ shrinks risk toward zero, could a giant bank eliminate Unexpected Loss *altogether* simply by lending ₹$1{,}000$ each to ten million borrowers? **No.** Suppose $N$ equal-sized loans each have standalone variance $\sigma^2$, *and* every pair shares a tiny positive average covariance $\bar{c} > 0$. Plugging that into our $N$-loan variance formula for the average percentage loss $\bar{L} = \frac{1}{N}\sum_{i=1}^N l_i$ gives:
$$
\operatorname{Var}(\bar{L}) = \frac{N\sigma^2 + N(N - 1)\bar{c}}{N^2} = \frac{\sigma^2}{N} + \left(1 - \frac{1}{N}\right)\bar{c} \xrightarrow{N \to \infty} \bar{c} > 0
$$
Look at those two terms—they cleave all of credit risk into two completely different animals:

1. **Idiosyncratic (firm-specific) risk** ($\sigma^2 / N$): Surprises unique to one individual borrower—a dishonest CFO, a factory fire, a botched product launch, or losing a single anchor customer. Because one firm's factory fire does not burn down another firm's warehouse, idiosyncratic shocks are independent across borrowers and cancel each other out cleanly as $N \to \infty$.
2. **Systematic (macroeconomic) risk** ($\bar{c}$): Shared vulnerability to economy-wide forces—recessions, central-bank interest rate hikes, oil shocks, or sharp currency depreciations. No matter how many millions of borrowers a bank signs up, a severe nationwide downturn pushes default rates higher across the *entire* portfolio at once.

That irreducible systematic floor $\bar{c}$ is the **absolute limit of diversification**—and it is also the secret bridge back to the Basel IRB formula we met in Section 4.1! Remember how we just insisted that portfolio $\text{UL}$ is *not* additive—yet Basel lets banks add up individual loan $\text{RWA}$s across the entire balance sheet? Why isn't that a contradiction? Because in the theoretical limit of an **infinitely granular, well-diversified portfolio** where *all* idiosyncratic risk ($\sigma^2 / N$) has been diversified down to zero and only a *single* shared macroeconomic shock remains, every borrower's loss during the $1$-in-$1{,}000$-year macro downturn is evaluated at that *same* economy-wide bad state—so the portfolio's $99.9\%$ worst-case loss simplifies cleanly into an additive sum of stressed systematic losses:
$$
\text{Portfolio } 99.9\% \text{ Loss} \approx \sum_{i=1}^{N} \text{EAD}_i \times \text{LGD}_i \times \text{WCDR}_i
$$
Keep the disclaimer highlighted in neon: that elegant additive shortcut holds *only* when the book is genuinely fine-grained so no single borrower is big enough to swing the portfolio alone (and when one macro factor drives correlation). When a handful of mega-loans dominate the book, Section 4.3 will show how that shortcut breaks.

### Marginal Risk Contribution and Risk-Based Pricing

Now pull up a chair inside a bank's **credit committee**—the senior executive board that approves, rejects, and sets interest rates on large corporate loans. A relationship manager walks in proposing a brand-new corporate loan. To price it profitably, the bank obviously needs to charge enough interest to cover its **cost of funds** (the interest rate the bank itself pays depositors and bondholders to raise the cash it lends), operating expenses, and the loan's Expected Loss ($\text{PD} \times \text{LGD}$). Next comes the equity-capital charge for Unexpected Loss: *should the committee price that capital charge using the loan's **standalone** risk, or using how much **extra** Unexpected Loss the loan injects into the bank's **existing** portfolio?*

Clearly the latter! Shareholders care about the total risk of the *entire bank*, not the risk of a single loan locked in an empty room. To measure loan $i$'s true incremental footprint on total portfolio standard deviation $\operatorname{SD}(\text{Loss}_{\text{port}})$, we differentiate $\operatorname{SD}(\text{Loss}_{\text{port}})$ with respect to loan $i$'s portfolio weight (by the chain rule, $\partial \sqrt{w^\top \Sigma w} / \partial w_i = (\Sigma w)_i / \sqrt{w^\top \Sigma w}$), giving the **Marginal Risk Contribution ($\text{MRC}_i$)**.

> [!abstract] Definition: Marginal Risk Contribution (MRC)
> The **Marginal Risk Contribution ($\text{MRC}_i$)** measures how much total portfolio risk (Unexpected Loss) changes when loan $i$ is added to or removed from the existing portfolio:
> $$
> \text{MRC}_i \approx \frac{\operatorname{Cov}(\text{Loss}_i, \text{Loss}_{\text{port}})}{\operatorname{SD}(\text{Loss}_{\text{port}})}
> $$

Unpack that fraction for instant intuition. Because $\operatorname{Cov}(\text{Loss}_i, \text{Loss}_{\text{port}}) = \rho_{i,\text{port}} \times \operatorname{SD}(\text{Loss}_i) \times \operatorname{SD}(\text{Loss}_{\text{port}})$ (where $\rho_{i,\text{port}}$ is the correlation between loan $i$'s loss and the *entire portfolio's* loss), the denominator cancels out neatly to reveal:
$$
\text{MRC}_i \approx \rho_{i,\text{port}} \times \operatorname{SD}(\text{Loss}_i)
$$
What a clean formula! Loan $i$'s standalone volatility $\operatorname{SD}(\text{Loss}_i)$ gets scaled straight down by its correlation $\rho_{i,\text{port}}$ with the existing book—and even better, summing $\text{MRC}_i$ across every loan $i = 1, \dots, N$ recovers *exactly* $100\%$ of total portfolio standard deviation ($\sum_i \text{MRC}_i = \operatorname{Cov}(\sum_i \text{Loss}_i, \text{Loss}_{\text{port}})/\operatorname{SD}(\text{Loss}_{\text{port}}) = \operatorname{SD}(\text{Loss}_{\text{port}})$), providing a mathematically fair way to slice the bank's total equity capital back onto individual loans without double-counting (known as Euler allocation).

The business payoff is immediate: two loan proposals with *identical* $\text{PD}$, $\text{EAD}$, and $\text{LGD}$ can warrant drastically different minimum interest rates! A loan to an under-represented, weakly correlated industry adds very little marginal capital and is attractive at a competitive spread, whereas an identical loan piling onto an industry the bank is already heavily exposed to carries a hefty $\rho_{i,\text{port}}$, inflates total portfolio $\text{UL}$, and must either pay a substantially higher spread or be turned down. Let's watch that happen in rupee terms.

> [!example] Example: Risk-Based Loan Pricing Using Marginal Risk Contribution
> A well-diversified bank manages a ₹$5$ billion loan portfolio with a $99.9\%$ $\text{VaR}$ of ₹$50$ million. A new ₹$10$ million corporate loan opportunity arrives with $\text{PD} = 2\%$, $\text{LGD} = 45\%$, and a credit spread of $200\text{ bps}$ (generating ₹$200{,}000$ in annual spread income).
> - Evaluated purely on a standalone basis (ignoring portfolio correlation), the implied capital cost appears negligible at ₹$900$.
> - Evaluated via Marginal Risk Contribution at a low portfolio correlation of $\rho = 0.15$, the true marginal portfolio risk (capital) cost is ₹$13{,}500$.
> - If the exact same loan instead belongs to a heavily exposed sector with correlation $\rho = 0.50$, the marginal risk cost scales proportionally to ₹$45{,}000$.
>
> Compute the loan's Expected Loss and compare its net risk-adjusted profit under the low-correlation ($\rho = 0.15$) and high-correlation ($\rho = 0.50$) scenarios.

**Solution:**
First, compute how much of the ₹$200{,}000$ annual credit spread income ($2.00\% \times \text{₹}10{,}000{,}000$) is eaten up simply by routine Expected Loss:
$$
\text{EL} = \text{EAD} \times \text{PD} \times \text{LGD} = 10{,}000{,}000 \times 0.02 \times 0.45 = \text{₹}90{,}000
$$
Subtracting Expected Loss from the ₹$200{,}000$ spread income leaves ₹$110{,}000$ per year *before* paying shareholders for the extra equity capital tied up to support Unexpected Loss. Now deduct the given marginal portfolio risk (capital) cost under each correlation scenario (recall from $\text{MRC}_i \approx \rho_{i,\text{port}} \sigma_i$ why that cost rises in exact linear proportion to $\rho$):

- **Low-correlation borrower ($\rho = 0.15$):**
  $$
  \text{Net Risk-Adjusted Profit} = 200{,}000 - 90{,}000 - 13{,}500 = \text{₹}96{,}500
  $$
- **High-correlation sector borrower ($\rho = 0.50$):**
  Moving from $\rho = 0.15$ to $\rho = 0.50$ multiplies correlation by $0.50 / 0.15 = 3.33\times$, so the marginal capital cost jumps by that same factor from ₹$13{,}500$ to ₹$45{,}000$:
  $$
  \text{Net Risk-Adjusted Profit} = 200{,}000 - 90{,}000 - 45{,}000 = \text{₹}65{,}000
  $$

Step back and compare those numbers. Had the committee relied on the naive standalone capital figure (₹$900$), both loans would have looked almost equally golden at ₹$109{,}100$ of net profit—and the bank would have gleefully loaded up on the $\rho = 0.50$ sector while undercharging it! Pricing via $\text{MRC}$ slashes the high-correlation loan's apparent profit by nearly a third (from ₹$96{,}500$ down to ₹$65{,}000$), giving the committee a clear mandate: either raise the credit spread to pay for the extra marginal capital or pass on the deal to protect the balance sheet. $\blacksquare$

Before we build a full mathematical model of correlation in Section 4.3, guard against three tempting myths about diversification:

> [!warning] Three Critical Misconceptions About Diversification
> 1. **Diversification does NOT reduce Expected Loss:** $\text{EL}$ is a linear average and stays completely unchanged regardless of how you shuffle borrowers; diversification reduces only *Unexpected Loss*.
> 2. **A large borrower count does NOT guarantee diversification:** Lending to $100$ different real estate developers in the *same* city exposes all $100$ to the same local housing crash—and can be far riskier than lending to $20$ unrelated businesses spanning pharma, textiles, agriculture, and software.
> 3. **Diversification fails during severe recessions:** In systemic crises, economy-wide shocks overwhelm firm-specific news and default correlations spike, meaning fair-weather diversification evaporates at the exact moment banks lean on it most.

To keep diversification *real* rather than merely cosmetic on paper, the **Basel Committee** expects banks to actively monitor and cap exposure concentrations across **five distinct dimensions**:
1. **Individual borrower (single obligor) level** (for example, capping total loans to any single borrower at $5\%$ of the portfolio).
2. **Industry or economic sector** (for example, capping total exposure to any single industry at $20\%$).
3. **Geographic region** (preventing a regional recession, flood, or policy shock from crippling the entire book).
4. **Facility / product type** (avoiding over-reliance on a single vulnerable structure, such as unsecured revolving lines).
5. **Counterparty exposure** (where a *counterparty* generalizes an *obligor* to cover the opposite side of *any* financial contract—such as a derivative trade, credit guarantee, or interbank loan—who could default before settling its obligation).

---

# 4.3 Advanced Portfolio Risk Concepts

Section 4.2 left us with two inescapable facts of portfolio arithmetic: pairwise covariance dominates volatility as a loan book grows, and shared systematic risk puts an unbreakable floor beneath diversification. Now it is time to open the mathematical hood behind both phenomena. First, we model *why* corporate defaults bunch together during downturns and **derive** the exact Vasicek $\text{WCDR}$ formula we introduced as a black box in Section 4.1—then see how regulatory capital treats corporate versus retail correlations, and how correlation dramatically shifts value inside structured credit products like $\text{CDOs}$. Second, we confront what happens when Vasicek's two comforting assumptions—infinitely many tiny loans and one global economic factor—collide with the lumpy, sector-clustered reality of **concentration risk**.

## Correlation and Default Dependency

### Why Independence Breaks Down in Downturns

Take two healthy, investment-grade corporate borrowers, Borrower A and Borrower B, each carrying a modest one-year $\text{PD}$ of $1\%$. If their fates were statistically independent—like two separate dice rolled in different cities—the probability that *both* default inside the exact same year would be:
$$
P(A\text{ defaults and }B\text{ defaults}) = 0.01 \times 0.01 = 0.0001 = 0.01\%
$$
That is a freak **$1$-in-$10{,}000$-year** event! Yet open any banking-history textbook and you will see dozens of investment-grade peers in the same country or industry crashing together every decade or two during recessions. Assuming independent defaults massively underestimates joint failure probabilities; any bank that sizes its equity capital on that assumption gets obliterated the very first time a serious downturn strikes.

### Structural Default Intuition and the Single-Factor Model

*Why* do two separate companies collapse during the exact same year? To build correlation from economic first principles rather than guessing ad hoc joint probabilities, credit theory turns to the **structural (Merton-style) view of default** (we will formalize its complete option-pricing mathematics in Week 5, so here is the core mechanism right now). Recall a firm's basic balance sheet: $\text{Assets} = \text{Debt} + \text{Equity}$. Suppose a firm promises to repay creditors a fixed face value of debt $D$ at a future horizon date. Because corporate shareholders enjoy **limited liability** (they can lose the money they invested in shares, but creditors cannot raid their personal homes), only two things can happen on repayment day: if the market value of the firm's assets exceeds $D$, shareholders repay creditors $D$ and pocket the surplus; if the market value of the firm's assets drops *below* $D$, shareholders walk away and hand the keys—and the firm's assets—over to creditors. **Default is simply the event that a firm's asset value crosses below its debt threshold.**

Translate that balance-sheet story into clean standard-normal notation. Standardize (subtract the mean and divide by the standard deviation of) firm $i$'s asset return over the horizon to obtain a latent standard normal random variable $X_i \sim \mathcal{N}(0, 1)$, representing firm $i$'s normalized financial health. Then the structural default condition collapses to a single threshold check:
$$
\text{Firm } i \text{ defaults} \iff X_i < N^{-1}(\text{PD}_i)
$$
Why is the barrier placed specifically at $d_i = N^{-1}(\text{PD}_i)$ (the inverse standard normal $\text{CDF}$ evaluated at $\text{PD}_i$)? Check the unconditional probability immediately: $P\bigl(X_i < N^{-1}(\text{PD}_i)\bigr) = N\bigl(N^{-1}(\text{PD}_i)\bigr) = \text{PD}_i$. For instance, if $\text{PD}_i = 1\%$, then firm $i$'s default barrier sits at $N^{-1}(0.01) = -2.326$ standard deviations below its mean—so the cutoff guarantees that each firm reproduces its exact standalone default probability $\text{PD}_i$.

Now connect *two* (or ten thousand) firms together: *why do their asset values fall below their debt barriers simultaneously?* Because firms inhabit the same economy—recessions depress everyone's sales, borrowing costs, and asset valuations at once. *(Wait: in practice, you can look up a company's stock price every second, yet you cannot directly observe the daily market value of its total **assets**, since factories, brands, inventories, and private bank loans do not trade continuously. For that reason, risk managers routinely use a pair of listed firms' **equity return correlation** as a practical observable proxy for their latent **asset return correlation**.)* The celebrated **Single-Factor Gaussian Copula Model** writes each firm's normalized asset return as a weighted blend of one shared economy-wide pulse and one purely private shock.

> [!abstract] Definition: Single-Factor Asset Return Model
> In the single-factor structural model, the normalized asset return $X_i$ of borrower $i$ is given by:
> $$
> X_i = \sqrt{\rho}\, Z + \sqrt{1 - \rho}\, \varepsilon_i
> $$
> where:
> - $Z \sim \mathcal{N}(0, 1)$ is the **common systematic factor** (representing the overall state of the economy, shared across all borrowers—think of $Z > 0$ as a boom and $Z \ll 0$ as a severe recession),
> - $\varepsilon_i \sim \mathcal{N}(0, 1)$ is the **firm-specific idiosyncratic factor** (independent of $Z$ and independent across firms, capturing management errors, lawsuits, or product hits unique to borrower $i$), and
> - $\rho \in [0, 1]$ is the **asset correlation** between any pair of distinct firms ($\operatorname{Corr}(X_i, X_j) = \rho$ for $i \neq j$).

Check why the coefficients carry square roots ($\sqrt{\rho}$ and $\sqrt{1 - \rho}$) rather than plain $\rho$ and $1 - \rho$. Because $Z$ and $\varepsilon_i$ are independent standard normals, the mean of $X_i$ is $0$ and its variance is:
$$
\operatorname{Var}(X_i) = (\sqrt{\rho})^2 \operatorname{Var}(Z) + (\sqrt{1 - \rho})^2 \operatorname{Var}(\varepsilon_i) = \rho(1) + (1 - \rho)(1) = 1
$$
So $X_i$ stays strictly $\mathcal{N}(0, 1)$ for *any* $\rho \in [0, 1]$! Meanwhile, for two distinct firms $i \neq j$, since $\varepsilon_i$, $\varepsilon_j$, and $Z$ are mutually independent, their covariance (and therefore correlation, since both have unit standard deviation) equals:
$$
\operatorname{Corr}(X_i, X_j) = \operatorname{Cov}\!\bigl(\sqrt{\rho}\, Z + \sqrt{1 - \rho}\, \varepsilon_i,\; \sqrt{\rho}\, Z + \sqrt{1 - \rho}\, \varepsilon_j\bigr) = \rho \operatorname{Var}(Z) = \rho
$$
Think of $\rho$ as a continuous dial controlling how tightly firms are chained to the macroeconomy (it is literally the $R^2$ share of each firm's asset-return variance explained by the common factor $Z$):
- At **$\rho = 0$**, $X_i = \varepsilon_i$: the macroeconomy exerts zero pull, firms are completely independent, and defaults scatter randomly across time.
- At **$\rho = 1$**, $X_i = Z$: idiosyncratic noise disappears completely, and every firm marches in perfect lockstep with the economy.
- In real-world credit books, corporate asset correlations typically fall between **$0.12$ and $0.40$**. Picture a bivariate scatter plot of $(X_A, X_B)$: dialing $\rho$ upward squeezes a circular shotgun cloud into a sleek, tight diagonal ellipse pointing from bottom-left to top-right—making it visually immediate why a nasty left-tail macroeconomic shock ($Z \ll 0$) drags piles of points into the bottom-left simultaneous-default corner at the same time.

### Vasicek's Worst-Case Default Rate (WCDR)

Now watch the beauty of **conditional independence** deliver Vasicek's formula in three clean lines! Hold a very large, **homogeneous** portfolio—infinitely many equal-sized borrowers sharing the exact same unconditional $\text{PD}$ and pairwise asset correlation $\rho$. Unconditionally, these borrowers are correlated because they all share $Z$. The instant we **freeze** the macroeconomic factor at a particular outcome $Z = z$, however, the *only* randomness left inside $X_i = \sqrt{\rho}\, z + \sqrt{1 - \rho}\, \varepsilon_i$ is the private shock $\varepsilon_i$—which is completely independent across all firms!

Solving the default inequality $\sqrt{\rho}\, Z + \sqrt{1 - \rho}\, \varepsilon_i < N^{-1}(\text{PD})$ for $\varepsilon_i$ gives any single firm's **conditional probability of default** given the state of the economy $Z$:
$$
p(Z) = P\bigl(X_i < N^{-1}(\text{PD}) \mid Z\bigr) = P\!\left(\varepsilon_i < \frac{N^{-1}(\text{PD}) - \sqrt{\rho}\, Z}{\sqrt{1 - \rho}}\right) = N\!\left(\frac{N^{-1}(\text{PD}) - \sqrt{\rho}\, Z}{\sqrt{1 - \rho}}\right)
$$
Because conditional on $Z$ all infinitely many loans flip independent biased coins with probability $p(Z)$, the **Law of Large Numbers** kicks in: every sliver of idiosyncratic noise $\varepsilon_i$ cancels out, so the **realized fraction of defaulting loans in the entire portfolio** equals $p(Z)$ *exactly*!

Notice how $p(Z)$ moves with $Z$: because of the minus sign in front of $\sqrt{\rho}\, Z$, $p(Z)$ is strictly *decreasing* in $Z$—a booming economy (high positive $Z$) pushes defaults near zero, while a crashing economy (deep negative $Z$) sends defaults soaring. Now let $X \in (0, 1)$ denote our chosen **confidence level** (say, $X = 99.9\%$; *mind a minor textbook notation collision here, inherited from John Hull: the plain capital letter $X$ denotes this scalar confidence level, completely separate from the subscripted random variable $X_i$ representing firm $i$'s normalized asset return*). To find the $X\text{th}$ percentile (the severe **right-tail** upper bound) of the portfolio default rate $p(Z)$, we plug in the $(1 - X)\text{th}$ percentile (the severe **left-tail** recession outcome) of the standard normal macro factor $Z$. By symmetry of the bell curve around zero, that adverse economic shock is $Z = N^{-1}(1 - X) = -N^{-1}(X)$ (for example, at $X = 99.9\%$, $Z = -3.090$). Dropping $Z = -N^{-1}(X)$ into $p(Z)$ turns the minus sign into a plus sign—and **Vasicek's formula** lands straight in our lap!

> [!theorem] Vasicek's Worst-Case Default Rate (WCDR) Formula
> In a large homogeneous portfolio with one-year default probability $\text{PD}$ and pairwise asset correlation $\rho$, the **Worst-Case Default Rate ($\text{WCDR}$)** at confidence level $X$ over horizon $T$ is:
> $$
> \text{WCDR}(T, X) = N\!\left(\frac{N^{-1}(\text{PD}) + \sqrt{\rho}\, N^{-1}(X)}{\sqrt{1 - \rho}}\right)
> $$

*(In Basel's framework, $T = 1$ year and $\text{PD}$ is the $T$-year cumulative default probability.)* Sanity-check the two boundaries immediately:
- When **$\rho = 0$**, the formula collapses to $\text{WCDR} = N\bigl(N^{-1}(\text{PD})\bigr) = \text{PD}$: without shared economic exposure, the Law of Large Numbers pins the realized default rate permanently to $\text{PD}$—even in a $1$-in-$1{,}000$-year scenario!
- When **$\rho > 0$**, however, as $\rho$ increases, $\text{WCDR}$ climbs sharply and nonlinearly (and in the extreme limit $\rho \to 1^-$, the argument diverges to $+\infty$ whenever $X > 1 - \text{PD}$, meaning $\text{WCDR} \to 100\%$—everyone fails simultaneously!).

Let's apply Vasicek's formula to calculate a $99.5\%$ Credit $\text{VaR}$ buffer.

> [!example] Example: Computing Vasicek WCDR and 99.5% Credit VaR
> A bank holds a ₹$10$ crore portfolio of small, homogeneous corporate loans with a one-year $\text{PD} = 1\%$, recovery rate $R = 40\%$ ($\text{LGD} = 60\%$), and pairwise asset correlation $\rho = 0.2$. Calculate the Worst-Case Default Rate and the unexpected-loss Credit $\text{VaR}$ at a $99.5\%$ confidence level (a $1$-in-$200$-year stress event).

**Solution:**
We first read the two standard normal quantiles: the baseline default threshold $N^{-1}(0.01)$ (the $1\text{st}$ percentile) and the magnitude of the $1$-in-$200$-year economic shock $N^{-1}(0.995)$ (the $99.5\text{th}$ percentile, since $1 / (1 - 0.995) = 200$):
$$
N^{-1}(0.01) = -2.326, \qquad N^{-1}(0.995) = 2.576
$$
Notice that in this recession state, $Z = -2.576$ standard deviations below normal. Plugging these values together with $\rho = 0.2$ (so $1 - \rho = 0.8$) into Vasicek's formula gives:
$$
\begin{aligned}
\text{WCDR} &= N\!\left(\frac{-2.326 + \sqrt{0.2} \times 2.576}{\sqrt{0.8}}\right) \\
            &= N\!\left(\frac{-2.326 + 0.4472 \times 2.576}{0.8944}\right) \\
            &= N\!\left(\frac{-2.326 + 1.152}{0.8944}\right) = N(-1.313) \approx 9.5\%
\end{aligned}
$$
Pause and admire that amplification: an ordinary, modest-sounding asset correlation of just $\rho = 0.2$ blows up a calm $1\%$ average default rate **nearly tenfold** into a $9.5\%$ worst-case default wave!

Finally, subtracting Expected Loss ($\text{PD} = 1\%$, already covered by loan pricing and provisions) from the stressed default rate ($\text{WCDR} = 9.5\%$) gives the $99.5\%$ unexpected-loss Credit $\text{VaR}$ (required equity capital cushion):
$$
\text{Credit VaR}_{99.5\%} = \text{EAD} \times \text{LGD} \times (\text{WCDR} - \text{PD}) = 10 \times 0.60 \times (0.095 - 0.01) = \text{₹}0.51\text{ crore}
$$
In everyday Indian units, while baseline Expected Loss on this ₹$10$ crore book is only $10 \times 0.60 \times 0.01 =$ ₹$6$ lakh, the bank must hold **₹$51$ lakh** ($8.5\times$ its Expected Loss!) in shareholder equity capital to survive a $1$-in-$200$-year recession. $\blacksquare$

To appreciate just how explosively sensitive extreme tail risk is to the correlation dial $\rho$, scan across the $99.9\%$ ($1$-in-$1{,}000$-year) $\text{WCDR}$ table below for combinations of $\rho$ and $\text{PD}$:

| Asset Correlation ($\rho$) | $\text{PD} = 0.1\%$ | $\text{PD} = 0.5\%$ | $\text{PD} = 1.0\%$ | $\text{PD} = 1.5\%$ | $\text{PD} = 2.0\%$ |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **$0.0$** | $0.1\%$ | $0.5\%$ | $1.0\%$ | $1.5\%$ | $2.0\%$ |
| **$0.2$** | $2.8\%$ | $9.1\%$ | $14.6\%$ | $18.9\%$ | $22.6\%$ |
| **$0.4$** | $7.1\%$ | $21.1\%$ | $31.6\%$ | $39.0\%$ | $44.9\%$ |
| **$0.6$** | $13.5\%$ | $38.7\%$ | $54.2\%$ | $63.8\%$ | $70.5\%$ |
| **$0.8$** | $23.3\%$ | $66.3\%$ | $83.6\%$ | $90.8\%$ | $94.4\%$ |

*Table: Sensitivity of $99.9\%$ Worst-Case Default Rate ($\text{WCDR}$) to $\text{PD}$ and asset correlation $\rho$.*

Trace your finger straight down the **$\text{PD} = 1.0\%$** column: at $\rho = 0$, $\text{WCDR}$ sits calmly at $1.0\%$; bump $\rho$ to $0.2$ and it catapults to **$14.6\%$**; nudge $\rho$ to $0.4$ and nearly one-third of the portfolio (**$31.6\%$**) fails; at $\rho = 0.6$, more than *half* the entire bank's loan book (**$54.2\%$**) defaults inside a single $99.9\%$ stress year! Notice the huge practical consequence: even a seemingly tiny estimation error in $\rho$ translates into a massive error in required bank capital.

### Regulatory Asset Correlation: Corporate vs. Retail

Precisely because asset correlation $\rho$ is notoriously noisy to estimate from historical default data—yet acts like a nuclear amplifier inside Vasicek's formula—even under the Advanced $\text{IRB}$ approach, **Basel does not allow banks to choose $\rho$ themselves**. Instead, regulators prescribe standardized correlation formulas tailored to each asset class.

> [!theorem] Basel Corporate Asset Correlation Formula
> For corporate, sovereign, and bank exposures, Basel specifies asset correlation $\rho$ as a decreasing function of $\text{PD}$:
> $$
> \rho \approx 0.12 \times \bigl(1 + e^{-50 \cdot \text{PD}}\bigr)
> $$

*(Algebraically, Basel defines $\rho$ as a smooth exponential blend between a ceiling of $0.24$ and a floor of $0.12$: $0.12\frac{1 - e^{-50\cdot\text{PD}}}{1 - e^{-50}} + 0.24\left(1 - \frac{1 - e^{-50\cdot\text{PD}}}{1 - e^{-50}}\right)$. Because $e^{-50} \approx 1.9 \times 10^{-22} \approx 0$, dividing by $1 - e^{-50}$ leaves $0.12(1 + e^{-50\cdot\text{PD}})$ accurate to over twenty decimal places!)*

Stop for a moment and stare at the **direction** of that formula—it catches almost everyone off guard on first reading! As a company grows *riskier* (higher $\text{PD}$), the exponential term $e^{-50\cdot\text{PD}}$ shrinks toward $0$, so its prescribed correlation $\rho$ actually **falls**—from **$0.24$** when $\text{PD} \to 0$ down toward **$0.12$** when $\text{PD}$ is high! Why on earth would regulators assume that pristine blue-chip companies are *more* tightly correlated than struggling speculative-grade ("junk") companies?

The economic logic is razor-sharp: **high-quality, low-$\text{PD}$ investment-grade giants have deep cash reserves, diversified revenues, and strong management, so they almost never topple over from ordinary private hiccups.** Usually, the *only* force big enough to knock down a blue-chip firm is a brutal, systemic macroeconomic collapse—which hits all blue-chip firms together, making their defaults highly synchronized with the macro factor $Z$ (high $\rho \approx 0.24$). Conversely, **fragile, high-$\text{PD}$ speculative-grade firms keel over all the time for purely idiosyncratic reasons**—accounting fraud, botched execution, losing a single big contract, or an obsolete product—whether the broader economy is booming or shrinking. Because firm-specific noise $\varepsilon_i$ drives a bigger share of their failures, their pairwise asset correlation with the aggregate economy is lower ($\rho \approx 0.12$).

When we cross from corporate lending into **retail (consumer) lending**, Basel replaces the $\text{PD}$-dependent curve with **fixed** asset correlation numbers—and drops the corporate Maturity Adjustment ($\text{MA}$) from Section 4.1 altogether. Why are retail correlations lower? Because millions of individual households respond heavily to personal life events rather than moving in tight lockstep with corporate earnings cycles. Within retail, **residential mortgages** carry a moderate fixed correlation ($\rho = 0.15$) because home prices and regional unemployment do swing noticeably with macroeconomic recessions, whereas **qualifying revolving retail exposures** (such as unsecured consumer credit cards and personal overdraft lines) carry a very low fixed correlation ($\rho = 0.04$) because personal card defaults are overwhelmingly idiosyncratic—triggered by individual medical emergencies, job switches, divorce, or household overspending.

| Exposure Type | Asset Correlation ($\rho$) | $\text{WCDR}$ ($\text{PD} = 0.5\%$) | $\text{WCDR}$ ($\text{PD} = 1.0\%$) |
| :--- | :---: | :---: | :---: |
| **Corporate (Basel $\text{IRB}$)** | $\approx 0.12 \times (1 + e^{-50 \cdot \text{PD}})$ | $9.8\%$ | $14.0\%$ |
| **Retail residential mortgage** | $0.15$ (fixed) | $6.3\%$ | $9.1\%$ |
| **Qualifying revolving retail** | $0.04$ (fixed) | $2.1\%$ | $3.0\%$ |

*Table: Basel IRB correlation formulas and illustrative $99.9\%$ $\text{WCDR}$ values across corporate and retail asset classes (Source: Hull, Tables $15.6$ and $15.7$; for Basel corporate $\text{WCDR}$ at other $\text{PD}$s: $\text{PD} = 0.1\% \to 3.4\%$, $\text{PD} = 2.0\% \to 19.0\%$). Note: the retail $\text{WCDR}$ entries above are reproduced verbatim from the course summary table; direct substitution of the fixed correlations and $N^{-1}(0.999) = 3.090$ into Vasicek's formula gives approximately $6.7\%$ ($\text{PD} = 0.5\%$, as computed explicitly in the worked example below) and $10.3\%$ ($\text{PD} = 1.0\%$) for $\rho = 0.15$, and approximately $2.3\%$ and $4.1\%$ for $\rho = 0.04$.*

Let's work through a retail residential mortgage capital calculation and see how much lighter $\text{IRB}$ is than Basel I on low-$\text{PD}$, collateralized, lower-correlation home loans.

> [!example] Example: Retail Residential Mortgage RWA Under Basel IRB vs. Basel I
> A bank holds a ₹$50$ crore portfolio of retail residential mortgages with $\text{PD} = 0.5\%$, $\text{LGD} = 20\%$, and the fixed Basel retail mortgage correlation $\rho = 0.15$. Compute the $99.9\%$ Worst-Case Default Rate and the resulting Basel $\text{IRB}$ Risk-Weighted Assets ($\text{RWA}$, with no maturity adjustment for retail), and compare with Basel I's flat $50\%$ residential mortgage risk weight.

**Solution:**
First pull the required inverse standard normal quantiles: $N^{-1}(0.005) = -2.576$ (the baseline $0.5\%$ default threshold) and $N^{-1}(0.999) = 3.090$ (the $1$-in-$1{,}000$-year systematic shock). Plugging both together with $\rho = 0.15$ into Vasicek's formula:
$$
\begin{aligned}
\text{WCDR} &= N\!\left(\frac{-2.576 + \sqrt{0.15} \times 3.090}{\sqrt{1 - 0.15}}\right) \\
            &= N\!\left(\frac{-2.576 + 1.197}{0.9220}\right) = N(-1.496) \approx 6.7\%
\end{aligned}
$$
*(More precisely, $N(-1.496) \approx 0.0674$, or $6.74\%$.)* Because retail exposures omit the corporate Maturity Adjustment $\text{MA}$, we substitute straight into $\text{RWA} = 12.5 \times \text{EAD} \times \text{LGD} \times (\text{WCDR} - \text{PD})$:
$$
\text{RWA}_{\text{IRB}} = 12.5 \times 50 \times 0.20 \times (0.0674 - 0.005) = 125 \times 0.0624 \approx \text{₹}7.8\text{ crore}
$$
(That corresponds to just $0.08 \times 7.8 \approx$ ₹$0.624$ crore—about ₹$62.4$ lakh—of minimum equity capital on a ₹$50$ crore mortgage book, reflecting strong home collateral keeping $\text{LGD}$ at $20\%$, a modest $0.5\%$ $\text{PD}$, and a modest $0.15$ correlation.)

Compare that with the older, blunt **Basel I** rulebook, which slapped a flat $50\%$ risk weight on *every* residential mortgage irrespective of how safe the borrowers or how solid the home collateral were:
$$
\text{RWA}_{\text{Basel I}} = 0.50 \times 50 = \text{₹}25\text{ crore}
$$
Switching to a correlation-aware, risk-sensitive $\text{IRB}$ framework cuts $\text{RWA}$ by nearly $70\%$—from ₹$25$ crore down to ₹$7.8$ crore—explicitly rewarding the bank for low-default, well-collateralized, diversified retail home lending. $\blacksquare$

### Migration Correlation and Structured Credit (CDOs)

Vasicek's formula captures only a **two-state** world: either a borrower survives ($X_i \ge N^{-1}(\text{PD})$) or it defaults ($X_i < N^{-1}(\text{PD})$). Remember from Section 4.2, however, that **CreditMetrics** lives in a *multi-state* world where borrowers can also be downgraded or upgraded. How does CreditMetrics generalize the exact same Gaussian-copula machinery across an entire rating ladder?

Instead of slicing the standard normal number line with *one* cutoff $N^{-1}(\text{PD})$, CreditMetrics slices it into **contiguous rating bands** using the inverse normal of the **cumulative** transition probabilities from that borrower's row of the rating transition matrix. *(Quick intuition check: suppose a borrower has a $1\%$ chance of Default, a $4\%$ chance of Downgrade, a $90\%$ chance of staying at the Same rating, and a $5\%$ chance of Upgrade. The cumulative probabilities moving left-to-right from worst to best are $1\%$, $5\%$, and $95\%$, placing standard normal cutoffs at $N^{-1}(0.01) = -2.33$, $N^{-1}(0.05) = -1.64$, and $N^{-1}(0.95) = +1.64$. If the firm's drawn return lands at $-1.90$, it sits between $-2.33$ and $-1.64$, registering a Downgrade!)* To simulate a pair (or portfolio) of borrowers simultaneously, CreditMetrics draws correlated standard normal asset returns $(x_A, x_B)$—typically setting their correlation equal to the two firms' **equity return correlation**—and drops each draw into its respective rating bin. In one unified stroke, this captures *joint downgrades*, *joint upgrades*, and *joint defaults* across the whole portfolio.

Beyond bank capital and loan portfolios, understanding how correlation $\rho$ bends the shape of the portfolio loss distribution is the key that unlocks **structured credit**—most famously **Collateralized Debt Obligations ($\text{CDOs}$)**. If you have never met a $\text{CDO}$, here is how it works in plain English: a bank or financial arranger gathers a big pool of hundreds of corporate bonds or loans (say, totaling ₹$1{,}000$ crore) and, instead of selling every investor an identical slice of the whole pool, stacks investors into prioritized risk layers called **tranches** (French for "slices"—*note another overloaded word: in standard corporate project lending, "tranche" simply means a scheduled installment of loan disbursement, whereas in structured credit it means a senior-to-junior priority slice of a pooled portfolio!*).

When borrowers inside the pool default, losses hit the stack strictly from the **bottom up** (a loss-absorption **waterfall**, built on **subordination**—lower layers serve as a protective shield protecting upper layers):
- At the very bottom sits the **equity (first-loss) tranche** (say, absorbing the first $0\%\text{–}3\%$ of pool losses). It catches the very first rupee of defaults, so it demands the highest promised yield from investors.
- Above it sit middle (*mezzanine*) tranches, which take losses only after the equity tranche has been completely wiped out.
- At the very top sit the **senior tranches** (say, absorbing losses only above $15\%\text{–}30\%$ of the entire pool), which receive the lowest yield precisely because massive amounts of subordinated cushion below them must burn up before senior investors lose a single rupee.

Now dial **default correlation $\rho$** up from near $0$ toward $1$, while keeping every underlying borrower's $\text{PD}$, $\text{LGD}$, and hence the pool's overall **Expected Loss ($\text{EL}$)** completely *unchanged*. Watch what happens to the shape of the loss distribution—and to the opposing fortunes of the equity vs. senior tranche holders:

- **When default correlation $\rho$ is low:** By the granularity effect, pool losses cluster tightly right around Expected Loss (say, almost always between $2\%$ and $5\%$ defaults). The **equity (first-loss) tranche** gets hit *almost every single time* with near certainty, while the **senior tranches** sit miles above the loss cluster—virtually risk-free!
- **As default correlation $\rho$ rises:** Because the mean $\text{EL}$ is frozen, inflating the probability of **massive systemic default waves** (crisis states where everyone crashes together, creating a much **fatter right tail**) mathematically forces the distribution to *also* inflate the probability of **very few or zero defaults** (good macro states where everyone survives together)!
- **Resulting impact on tranche values:** Because the equity tranche already loses $100\%$ of its thin slice even during a mild cluster of defaults (its downside is capped!), it does not care whether pool losses hit $5\%$ or $50\%$—yet it *loves* the surge in zero-default boom states where it walks away completely untouched collecting rich yields! Conversely, the senior tranche gains almost nothing from a zero-default boom (it was already getting paid in full at $3\%$ losses!), yet it gets devastated by the surge in $30\%$ systemic crash states that obliterate every subordinated layer underneath it. Therefore, **higher default correlation raises the value of the equity tranche and lowers the value of senior tranches.**

## Concentration Risk

Throughout Section 4.2 and the first half of Section 4.3, diversification served as our trusty shield against firm-specific credit losses. So ask the obvious flip-side question: *what happens when a bank fails to diversify properly?* It exposes itself to **concentration risk**—which the Basel Committee singles out as the **single most important historical cause of major bank credit failures**.

### Defining Concentration Risk: Name vs. Sector Concentration

> [!abstract] Definition: Credit Concentration Risk
> According to the **Basel Committee**, **credit concentration risk** is any exposure to a single counterparty or group of connected counterparties that is large enough, relative to a bank's capital or overall risk level, that resulting losses could threaten the institution's solvency.

Regulators organize concentration risk into two fundamental buckets:

1. **Name (Single-Obligor) Concentration:** Putting too many eggs in one legal basket—lending an outsized chunk of the portfolio to a single borrower or a group of legally/economically linked borrowers (for example, subsidiary companies controlled by the same parent conglomerate, or cross-guaranteed family businesses). Name concentration is relatively easy to spot just by sorting a bank's balance sheet from largest loan to smallest.
2. **Sector (or Factor) Concentration:** Chopping a portfolio across *many* distinct legal borrowers who secretly ride the exact same underlying risk driver—such as a single industry, a single neighborhood, one narrow income group, or one shared macroeconomic variable (like interest-rate sensitivity or commodity prices). Imagine a bank issuing retail housing loans to $50$ completely unrelated apartment buyers—all living inside the *exact same* residential tower complex. On a borrower list, it looks like $50$ separate names. In reality, a single municipal regulatory clearance failure, earthquake, or cyclone damages or invalidates *all $50$ collateralized apartments at once*. Because sector/factor concentration wears the disguise of many separate names, it is far sneakier than name concentration and can be unmasked only through correlation and factor analysis.

### Granularity Risk and Basel Pillar 2

Here is a vital regulatory reality check: *if concentration risk is the #1 historical killer of banks, why doesn't the standard Basel IRB formula from Section 4.1 automatically penalize it?*

To answer that, recall that the Basel II/III architecture stands on **three pillars**: **Pillar $1$** lays down the standardized, formula-driven minimum capital requirements for credit, market, and operational risk; **Pillar $2$** (*Supervisory Review Process*) tasks banks and regulators with capturing material risks that Pillar $1$'s formulas leave out; and **Pillar $3$** (*Market Discipline*) mandates public risk disclosures so investors can scrutinize banks.

Now unpack every single word of the mathematical model powering **Basel Pillar $1$ IRB** (our Vasicek equation): the **Asymptotic Single Risk Factor ($\text{ASRF}$) framework**:
- **Asymptotic ($N \to \infty$):** Assumes an *infinitely granular* portfolio composed of infinitely many tiny, droplet-sized loans—so $100\%$ of idiosyncratic risk diversifies away.
- **Single Risk Factor (one $Z$):** Assumes *every* borrower in the world connects to other borrowers strictly through *one* common global macroeconomic factor $Z$—no extra regional or industry-specific clusters.

Compare those two assumptions directly against our two types of concentration! Violating **Asymptotic** creates **granularity risk** (name concentration): real loan books are finite and lumpy, where a handful of giant corporate loans can single-handedly shake the bank's equity. Violating **Single Risk Factor** creates **sector/factor concentration**. Because Pillar $1$ IRB formulas assume away both, they **systematically understate true Unexpected Loss in concentrated portfolios**.

To close that blind spot, regulators hand the baton to **Basel Pillar $2$**. Under Pillar $2$, every bank must conduct an internal, forward-looking evaluation called the **Internal Capital Adequacy Assessment Process ($\text{ICAAP}$)**, in which management explicitly measures its own name and sector concentrations (among other Pillar $2$ risks). When supervisors review the bank's $\text{ICAAP}$ and find material concentration, they enforce a **Pillar $2$ capital add-on**—extra shareholder equity stacked directly on top of the Pillar $1$ minimum requirement.

### Quantifying Name Concentration: Herfindahl–Hirschman Index (HHI)

Before a bank can charge a Pillar $2$ add-on for name concentration, it needs a crisp summary statistic quantifying how "lumpy" its exposure distribution is. Borrowing a classic index from industrial economics, risk managers compute the **Herfindahl–Hirschman Index ($\text{HHI}$)**.

> [!abstract] Definition: Herfindahl–Hirschman Index (HHI)
> For a portfolio of $N$ obligors with exposures $\text{EAD}_1, \dots, \text{EAD}_N$, the **Herfindahl–Hirschman Index ($\text{HHI}$)** is the sum of squared exposure weights:
> $$
> \text{HHI} = \sum_{i=1}^{N} \left(\frac{\text{EAD}_i}{\text{Total EAD}}\right)^2
> $$

Writing $w_i = \text{EAD}_i / \text{Total EAD}$ (so $\sum_{i=1}^N w_i = 1$), squaring each weight punishes giant exposures severely—doubling a single borrower's portfolio share *quadruples* its contribution to $\text{HHI}$! Notice the clean mathematical bounds and intuition:
- **Lower bound ($1/N$, approaching $0$):** When all $N$ borrowers are strictly equal in size ($w_i = 1/N$), $\text{HHI} = N \times (1/N)^2 = 1/N$, which drops toward $0$ as the portfolio becomes finely granular. *(A handy equivalent lens: the reciprocal $N_{\text{eff}} = 1 / \text{HHI}$ tells you the "effective number of equal-sized borrowers" in an uneven portfolio!)*
- **Upper bound ($1$):** When one giant borrower monopolizes the entire portfolio ($w_1 \to 1$), $\text{HHI} \to 1$. *(Quick scale note: when $w_i$ is written as a decimal between $0$ and $1$, as used here, $\text{HHI} \in [1/N, 1]$; in some antitrust-law contexts weights are written as percentages $0\text{–}100$, simply multiplying the exact same index by $10{,}000$.)*
- **Diagnostic signal:** A rising $\text{HHI}$ flashes a direct warning light that the Basel Pillar $1$ infinite-granularity ($\text{ASRF}$) assumption is breaking down.

> [!example] Example: Name Concentration, HHI, and Identical Expected Loss
> Compare two corporate credit portfolios that both have a total lending exposure of ₹$1{,}000$ crore, average $\text{PD} = 3\%$, and average $\text{LGD} = 45\%$:
> - **Portfolio A:** $100$ equal loans of ₹$10$ crore each.
> - **Portfolio B:** $10$ equal loans of ₹$100$ crore each.
>
> Compute the Expected Loss, single-default impact, and $\text{HHI}$ for both portfolios, and explain how their Unexpected Loss profiles differ.

**Solution:**
First, compute the annual Expected Loss for both portfolios using linearity of expectation:
$$
\text{EL}_A = \text{EL}_B = 1{,}000 \times 0.03 \times 0.45 = \text{₹}13.5\text{ crore}
$$
If you glanced *only* at total exposure and Expected Loss, Portfolio A and Portfolio B would appear to be identical twins! Now peel back the surface with single-default impact and $\text{HHI}$:

- **Single-default impact:** A single default impairs ₹$10$ crore ($1\%$ of the book, representing ₹$4.5$ crore of net loss at $45\%$ $\text{LGD}$) in Portfolio A, versus **₹$100$ crore ($10\%$ of the entire book**, or ₹$45$ crore of net loss—over $3\times$ the entire annual $\text{EL}$ budget from just *one* client!) in Portfolio B.
- **Herfindahl–Hirschman Index ($\text{HHI}$):**
  $$
  \begin{aligned}
  \text{HHI}_A &= 100 \times \left(\frac{10}{1{,}000}\right)^2 = 100 \times (0.01)^2 = 0.01 \\
  \text{HHI}_B &= 10 \times \left(\frac{100}{1{,}000}\right)^2 = 10 \times (0.10)^2 = 0.10
  \end{aligned}
  $$

Portfolio B's $\text{HHI}$ ($0.10$) is **ten times larger** than Portfolio A's ($0.01$). Consequently, Portfolio A's loss distribution peaks tall and tightly around ₹$13.5$ crore (modest $\text{UL}$), whereas Portfolio B's loss distribution spreads out into a wide, heavy-tailed curve whose $99.9\%$ Unexpected Loss—and true capital requirement—is several times higher. Identical Expected Loss can easily mask radically different tail risk! $\blacksquare$

### Sector Concentration and Multi-Factor Models

$\text{HHI}$ is crisp and effortless to calculate—yet never mistake a low $\text{HHI}$ for a safe bank! **$\text{HHI}$ is completely blind to sector concentration.** Suppose a bank splits ₹$1{,}000$ crore across $100$ distinct legal companies of ₹$10$ crore each, producing an immaculate $\text{HHI} = 0.01$. If all $100$ borrowers happen to be commercial real estate developers operating in the exact same metropolitan area, the portfolio is sitting directly on top of a single regional fault line despite looking wildly granular by borrower name.

To catch hidden sector and regional clusters, banks upgrade from Vasicek's single-factor model (one abstract $Z$) to **multi-factor models**—a classic industry example being **CreditPortfolioView** (an econometric portfolio model). Instead of funneling every borrower correlation through a single constant $\rho$, multi-factor models model borrower default probabilities (and rating transition matrices) directly as functions of observable macroeconomic drivers—including **$\text{GDP}$ growth** (Gross Domestic Product, the overall growth rate of economic output), **unemployment rates**, **interest rates**, and **exchange rates**—often estimated separately by industry and country. That exposes exactly which seemingly unrelated sectors tumble together whenever, say, interest rates spike or the domestic currency falls.

Wait—*how* does simply linking two separate borrowers' default probabilities to the same observable macroeconomy automatically induce positive correlation between their defaults, even if the two borrowers never do business with each other? The following example builds that intuition cleanly.

> [!example] Example: How Shared Macroeconomic Exposure Generates Positive Default Correlation
> Consider two borrowers—Customer X (medium risk) and Customer Y (high risk)—whose defaults are **conditionally independent** given the state of the economy, but whose default probabilities vary across macroeconomic regimes as follows:
> - **Growth state:** $\text{PD}_X = 2.5\%$, $\text{PD}_Y = 0.75\%$
> - **Normal state:** $\text{PD}_X = 3.0\%$, $\text{PD}_Y = 3.5\%$
> - **Recession state:** $\text{PD}_X = 4.5\%$, $\text{PD}_Y = 5.0\%$
>
> Explain why their *unconditional* default correlation is strictly positive despite conditional independence.

**Solution:**
Freeze the economic state first—say, an oracle guarantees that next year will be a *Normal* year. Inside that fixed state, knowing Customer X defaulted tells us nothing extra about Customer Y (Y's default chance remains $3.5\%$), because the two are *conditionally independent* given the macro regime.

In reality, however, *we do not know in advance which macroeconomic regime will unfold*. Compare how both borrowers' default probabilities behave as the economy slides from Growth to Normal to Recession: Customer X's $\text{PD}$ climbs monotonically ($2.5\% \to 3.0\% \to 4.5\%$), and Customer Y's $\text{PD}$ climbs steeply right alongside it ($0.75\% \to 3.5\% \to 5.0\%$—notice Y starts *lower* than X during a Growth boom but swings nearly sevenfold into Recession!). Now apply simple Bayesian updating: if we suddenly hear news that Customer X defaulted, that bad outcome shifts our posterior probability *away* from Growth and *toward* Recession—which immediately lifts our updated assessment of Customer Y's default probability!

*(Equivalently, writing binary default indicators $D_X, D_Y \in \{0, 1\}$ and calling the random macro state $S$, the Law of Total Covariance proves this algebraically in one line:*
$$
\operatorname{Cov}(D_X, D_Y) = \underbrace{E\bigl[\operatorname{Cov}(D_X, D_Y \mid S)\bigr]}_{=\,0\text{ (cond. indep.)}} + \underbrace{\operatorname{Cov}\bigl(\text{PD}_X(S),\, \text{PD}_Y(S)\bigr)}_{>\,0\text{ (comonotonic in }S\text{)}} > 0
$$
*Because both conditional means move strictly upward together as economic conditions worsen, their covariance is strictly positive for any non-degenerate probabilities on the three states.)* Shared macroeconomic exposure therefore manufactures positive unconditional default correlation—and hence sector/factor concentration—even among firms that have zero direct commercial links. $\blacksquare$

### Managing Concentration Risk in Practice

How do real banking risk teams translate these metrics and factor models into daily guardrails? Effective concentration governance combines **three complementary tools**:

1. **Concentration Limits:** Hard internal policy ceilings—typically expressed as a percentage of the bank's equity capital (since capital is the cushion that absorbs failure)—capping total exposure to any single obligor (or group of connected obligors), any individual industry sector, and any single country or geographic region.
2. **Marginal Risk Contribution ($\text{MRC}$) Analysis:** Continuously measuring each exposure's incremental contribution to portfolio $\text{UL}$ (from Section 4.2) to spotlight borrowers or sectors consuming far more marginal risk capital than their raw rupee $\text{EAD}$ share would suggest.
3. **Stress Testing:** Running forward-looking "what-if" disaster simulations beyond calm historical averages—deliberately pushing a vulnerable sector's $\text{PD}$ *and* internal correlation $\rho$ sharply higher at the exact same time—to see how severely Unexpected Loss jumps and how much extra Pillar $2$ concentration equity the bank needs inside its $\text{ICAAP}$.

One sector infamous for triggering banking crises worldwide is **Commercial Real Estate ($\text{CRE}$)**—loans financing income-producing business properties such as office towers, shopping malls, warehouses, and hotels, which tend to suffer simultaneous tenant vacancies, falling rents, and plunging property prices during recessions. Let's inspect a $\text{CRE}$ stress test in action.

> [!example] Example: Commercial Real Estate (CRE) Sector Stress Test
> A bank holds a ₹$8{,}000$ crore commercial real estate ($\text{CRE}$) portfolio. Under normal baseline conditions, the sector's average $\text{PD} = 2.5\%$, asset correlation $\rho = 15\%$, and portfolio Unexpected Loss is ₹$560$ crore. To evaluate sector concentration risk, the bank runs a severe property-crash stress test that shocks $\text{CRE}$ $\text{PD}$ upward to $6\%$ and raises sector correlation $\rho$ from $15\%$ to $35\%$, causing Unexpected Loss to jump to ₹$2{,}120$ crore. Quantify the stressed capital shortfall and explain how it feeds into capital planning.

**Solution:**
In the baseline environment, the bank's Unexpected Loss buffer on the ₹$8{,}000$ crore $\text{CRE}$ book is ₹$560$ crore. Under the severe property crash—where both default frequency ($\text{PD}: 2.5\% \to 6\%$) and default synchronization ($\rho: 15\% \to 35\%$) explode at the same time—Unexpected Loss nearly quadruples to ₹$2{,}120$ crore. The resulting incremental unexpected-loss shock (stressed capital shortfall) is:
$$
\Delta \text{UL} = 2{,}120 - 560 = \text{₹}1{,}560\text{ crore}
$$
Think about why $\Delta \text{UL}$ jumps so violently: the double shock works multiplicatively inside a skewed tail distribution (just as stepping simultaneously right and down in the Vasicek sensitivity table did!). In practical capital planning, the bank feeds that ₹$1{,}560$ crore shortfall directly into its **$\text{ICAAP}$**, calibrating a dedicated **Pillar $2$ concentration capital add-on** above its baseline Pillar $1$ charge—or proactively reducing $\text{CRE}$ exposure via stricter sector limits—so a property bust cannot wipe out its solvency. $\blacksquare$

## Master Reference Formula Summary

You have now marched all the way from a single borrower's instantaneous hazard rate to an entire bank's correlated tail risk and concentration metrics. Keep this master reference sheet handy as a one-glance bridge across Sections 4.1 through 4.3:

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

Pause and notice a quiet assumption running underneath every single formula in Sections 4.1 through 4.3: we treated each borrower's Probability of Default ($\text{PD}$) as a clean, trustworthy number already handed to us—then fed it straight into $\text{EL}$, CreditMetrics, Vasicek's $\text{WCDR}$, and Basel $\text{IRB}$ $\text{RWA}$. In real banking, however, a portfolio capital model is only as honest as the $\text{PD}$ estimates poured into it; remember from Section 4.1 that for millions of retail and $\text{SME}$ borrowers without traded bonds, those $\text{PD}$s come straight from statistical scorecards and machine-learning classifiers trained on *historical* borrowers.

That brings our analytical story straight into live production, where every deployed $\text{PD}$ model collides with a stubborn real-world adversary: **population drift** (what machine learning calls *covariate shift* or *dataset shift*). Months or years after a scorecard goes live, inflation squeezes household budgets, interest rates rise, borrower demographics evolve, or the bank loosens its **underwriting standards** (its internal gatekeeping rules—such as minimum salary, credit-bureau score cutoffs, and debt-load limits—deciding who qualifies for a loan). As a result, the incoming stream of live borrowers looks systematically different from—and during a slowdown, noticeably more stressed than—the historical cohort used to train the model. The Week 4 Experiential Learning Lab (*Model Robustness Under Population Drift*) turns this exact deployment hazard into a controlled experiment driven by one practical question: **is the model with the highest accuracy on the development sample necessarily the safest one to deploy?**

## Experimental Motivation and Drift Setup

To simulate approving and scoring loans across a turning credit cycle (**out-of-time** evaluation, testing on a chronologically later borrower cohort rather than a random shuffle of the same calm period), the lab contrasts two separate datasets:

- **Development Sample (`scorecard_development_sample.csv`):** The historical population on which a bank builds, tunes, and validates its candidate $\text{PD}$ models.
- **Drifted Current Sample (`scorecard_current_sample_drifted.csv`):** A separate, later post-deployment population deliberately stressed so that three classic banking warning indicators have shifted **upward** relative to training history:
  - **`credit_utilization`:** The fraction of a borrower's available revolving credit limit currently drawn down (for instance, carrying a ₹$80{,}000$ balance on a ₹$1{,}00{,}000$ credit card limit means $80\%$ utilization—recall our revolving-$\text{EAD}$ lesson in Section 4.1: creeping utilization is one of the earliest footprints of tightening cash flow).
  - **`dti_ratio` (Debt-to-Income Ratio):** A borrower's total recurring monthly debt obligations (all $\text{EMIs}$ plus minimum credit card dues) divided by gross monthly income—measuring how heavily the paycheck is already spoken for and how thin the cushion is against an unexpected bill.
  - **`delinquencies_24m`:** The number of late or missed debt payments logged over the preceding $24$ months (echoing Week 3's days-past-due delinquency tracking).

Together with five additional borrower and contract variables—`age` (borrower age), `monthly_income` (regular earnings), `existing_loans` (number of open credit facilities), `employment_years` (job tenure/stability), and `loan_amount` (size of the requested loan)—every model ingests **eight features** (`age`, `monthly_income`, `existing_loans`, `credit_utilization`, `delinquencies_24m`, `employment_years`, `loan_amount`, and `dti_ratio`) to predict the binary target **`default_flag`** ($1$ if the borrower defaults during the performance window, $0$ otherwise).

Before fitting a single classifier, the lab verifies empirically that genuine drift has occurred rather than assuming it: it compares overall realized default rates (`default_flag.mean()`) across the development and current samples (confirming higher aggregate stress) and overlays normalized histograms of the key drifted predictors (`credit_utilization` and `dti_ratio`) to inspect their rightward/upward distributional shift visually.

## Model Comparison Methodology

In genuine banking deployment, the future drifted cohort does not exist on the day a model is shipped to production. To mirror that reality faithfully—and prevent subtle **data leakage** (accidentally peeking at future population statistics during preprocessing)—the experiment enforces a strict three-part protocol:

1. **Development-Only Fitting:** Feature standardization (`StandardScaler`, centering by mean and scaling by standard deviation) and every model's parameters are fit *exclusively* on `scorecard_development_sample.csv`. Both the frozen scaler and the frozen trained models are then applied untouched to `scorecard_current_sample_drifted.csv`.
2. **Five Diverse Model Families:** The lab benchmarks five classifiers spanning the full complexity spectrum—from tightly constrained linear scorecards to flexible, high-capacity nonlinear ensembles and neural networks:
   - **Standard Logistic Regression:** `LogisticRegression(C=10.0)` (weak $L_2$ ridge regularization; recall that in scikit-learn, $C$ is the *inverse* regularization strength, so a large $C$ lets coefficients move almost freely to fit the training log-odds).
   - **Bayesian-Style Strongly Regularized Logistic Regression:** `LogisticRegression(C=0.05)` (strong $L_2$ penalty—mathematically equivalent under Bayesian maximum a posteriori estimation to placing a tight zero-centered Gaussian prior on each weight, shrinking coefficients toward zero to enforce smoothness and simplicity).
   - **Random Forest:** `RandomForestClassifier(n_estimators=300, max_depth=6)` (bagged ensemble of $300$ axis-aligned decision trees capped at depth $6$).
   - **XGBoost:** `XGBClassifier(n_estimators=300, max_depth=4, learning_rate=0.05)` (gradient-boosted ensemble of $300$ shallow trees built sequentially at learning rate $0.05$).
   - **Neural Network ($\text{MLP}$):** `MLPClassifier(hidden_layer_sizes=(32, 16), alpha=1e-4)` (two-hidden-layer multilayer perceptron with $32$ and $16$ units and light $L_2$ weight decay `alpha=1e-4`).
3. **Robustness Evaluation via $\text{AUC}$ Degradation:** In credit scoring, analysts distinguish *calibration* (do predicted $\text{PD}$s match the exact realized default percentage?) from *discrimination* (does the model consistently rank-order eventual defaulters as riskier than non-defaulters?). Here, each classifier's discriminatory power is tracked using **$\text{ROC-AUC}$** on both the development sample ($\text{AUC}_{\text{dev}}$) and the drifted current sample ($\text{AUC}_{\text{cur}}$), and candidates are ranked by their **$\text{AUC}$ drop**:
   $$
   \Delta \text{AUC} = \text{AUC}_{\text{dev}} - \text{AUC}_{\text{cur}}
   $$
   A small $\Delta \text{AUC}$ signals a resilient model whose risk ranking survives economic stress; a large positive $\Delta \text{AUC}$ flags severe rank-order erosion. Plotting side-by-side bar charts of $\text{AUC}_{\text{dev}}$ against $\text{AUC}_{\text{cur}}$ immediately exposes which model families hold steady under drift and which decay sharply.

## Key Modeling Insights and Deployment Trade-Offs

Evaluating $\text{PD}$ classifiers through a *robustness* lens rather than chasing the highest training-period leaderboard score yields three central lessons for banking data scientists:

1. **Development-Sample Accuracy vs. Out-of-Time Robustness:** High-capacity nonlinear models—such as boosted trees (`XGBClassifier`), random forests (`RandomForestClassifier`), and neural networks (`MLPClassifier`)—frequently post the highest $\text{AUC}_{\text{dev}}$ by memorizing intricate local boundaries and feature interactions inside the historical sample. Yet once `credit_utilization` and `dti_ratio` drift upward into stressed territory that was sparsely populated during training, those sharply carved boundaries can extrapolate badly (tree ensembles, in particular, output piecewise-constant predictions beyond their outermost training split, flattening out distinctions among severely stretched borrowers!). The result is a noticeably larger $\Delta \text{AUC}$ than simpler linear scorecards, whose smooth, monotonic log-odds relationships extrapolate gracefully. Picking a live credit model solely on peak development-sample $\text{AUC}$ therefore invites painful post-deployment surprises.
2. **Regularization as Drift Insurance:** The strongly regularized "Bayesian-style" logistic regression (`C=0.05`) intentionally gives up a slice of in-sample development fit in exchange for smaller, more conservative feature weights. That classic bias–variance trade-off functions directly as insurance against population drift: by refusing to chase idiosyncratic quirks of the development sample, strong regularization preserves cleaner, steadier rank-ordering when stressed borrowers roll through the door.
3. **Operating Without Future Knowledge (Post-Deployment Monitoring):** In live production, a credit team never holds `scorecard_current_sample_drifted.csv` ahead of time—drift can be caught only *after* launch through disciplined ongoing monitoring. The banking standard for detecting such shifts is the **Population Stability Index ($\text{PSI}$)** (developed formally in later model-validation modules): conceptually, $\text{PSI}$ partitions the baseline development model scores into discrete buckets (say, deciles), compares each bucket's historical borrower share against its live current share, and combines those discrepancies using a symmetric divergence measure (structurally identical to symmetric Kullback–Leibler divergence)—so near-zero values indicate a stable applicant pool, while rising values warn that the scored population has drifted away from development data and may need recalibration or rebuilding. *(When risk teams run that exact same binned share comparison on an individual predictor such as `dti_ratio` or `credit_utilization` rather than on the final score—known in validation practice as the **Characteristic Stability Index ($\text{CSI}$)**—they can diagnose precisely which input feature triggered the shift.)* Because macroeconomic and underwriting shifts are guaranteed to happen over a multi-year loan cycle, prudent credit risk governance favors models pairing solid baseline discrimination with disciplined regularization, clear interpretability for regulators and credit officers, and verified stability under stressed or shifted distributions.

Stepping back across all of Week 4, notice how tightly every single chapter interlocks: we began inside one loan by decomposing average loss into $\text{PD} \times \text{EAD} \times \text{LGD}$, separated predictable Expected Loss (covered by pricing and provisions) from skewed, recession-driven Unexpected Loss (absorbed by shareholder equity under Basel $\text{IRB}$), stepped up to the portfolio level where linear $\text{EL}$ meets non-additive covariance-driven $\text{UL}$, granularity limits, and $\text{MRC}$-based pricing, pulled back the curtain on Vasicek's single-factor $\text{WCDR}$, $\text{CDO}$ tranching, and name/sector concentration under Pillar $2$, and finally grounded the entire pipeline in drift-robust empirical $\text{PD}$ modeling. With this complete architecture of single-loan and portfolio credit measurement secured, **Week 5 (Management of Credit Risk III)** deepens the modeling toolbox itself—examining dedicated approaches to credit risk modeling, full credit migration mechanics, Black–Scholes–Merton option pricing and credit derivatives (expanding directly on the structural default threshold and $\text{CDS}$ insurance contracts previewed this week), and retail origination scoring, behavioural lift, and profit-optimal approval cut-offs.

---

# Skeleton Index

## 4.1 Components of Credit Risk Models

### The Three Pillars of Credit Loss: PD, EAD, and LGD

**Probability of Default (PD)**
- Explain why decomposing credit loss into modular borrower-solvency, product-structure, and recoverability pillars prevents analytical errors compared to treating a sanctioned loan limit as a binary loss.
- Define obligor, facility, insolvency, and Probability of Default ($\text{PD}$), and explain why $\text{PD}$ is treated as a property of the borrower rather than of an individual loan facility.
- Define the hazard rate (default intensity) $\lambda$ and survival probability $S(t)$, derive the expression relating cumulative probability of default $Q(t)$ to $\lambda$ and horizon $t$ under a constant hazard rate, and describe how $Q(t)$ behaves as $t$ increases.
- Explain the mechanics of a bond (principal/par value, coupon, yield), the risk-free rate, basis points ($\text{bps}$), and a **credit spread** $s(T)$, and contrast the different contexts in which the overloaded term *spread* is used in finance.
- Explain what a Credit Default Swap ($\text{CDS}$) is, identify its core parties and cash flows, and state why investors use it.
- State the approximation linking the market-implied hazard rate $\lambda$ to a credit or $\text{CDS}$ spread $s(T)$ and expected recovery rate $R$, explain the break-even economic intuition behind the formula, and analyze how $\lambda$ and $Q(t)$ respond when $R$ changes for a fixed spread $s(T)$.
- **Worked Example:** (1) Suppose a corporate borrower has a constant hazard rate of $\lambda = 1.5\%$ per annum. Compute its cumulative probability of default over $1$-year, $2$-year, and $5$-year horizons. (2) A $5$-year Credit Default Swap ($\text{CDS}$) on another borrower trades at a credit spread of $240\text{ bps}$ ($2.40\%$), and the estimated recovery rate is $R = 40\%$. Calculate the market-implied annual hazard rate $\lambda$ and the implied $1$-year probability of default.
- Contrast market-implied versus empirical approaches to estimating $\text{PD}$, explaining the roles of credit rating agencies (including investment-grade vs. speculative-grade classifications), rating transition matrices, historical cumulative default tables, retail credit bureaus (such as $\text{CIBIL}$/$\text{CIC}$), statistical scorecards, and risk-based loan pricing.
- State Altman's Z-Score equation, define each of its five underlying ratios $X_1$ through $X_5$ along with their accounting and market components (Working Capital, Total Assets, Retained Earnings, $\text{EBIT}$, Market Value of Equity, Book Value of Total Liabilities, and Sales), distinguish *book value* from *market value*, and state the risk classification zones.
- **Worked Example:** A manufacturing firm reports the following financial figures (in Rs.): working capital $= 170{,}000$, total assets $= 670{,}000$, retained earnings $= 300{,}000$, operating profit ($\text{EBIT}$) $= 60{,}000$, sales $= 2{,}200{,}000$, market value of equity $= 380{,}000$, and total liabilities $= 240{,}000$. Calculate the firm's Altman Z-Score and classify its default risk.

**Exposure at Default (EAD)**
- Define Exposure at Default ($\text{EAD}$) and amortization, and contrast the challenge of estimating $\text{EAD}$ for structured term loans versus revolving credit facilities (cash credit accounts, overdrafts, and credit cards), explaining how asymmetric information drives pre-default drawdowns.
- Clarify the distinction between the account-statement terms *credit* and *debit* versus *credit* as lending, and explain how undrawn commitments relate to sanctioned limits and current drawn exposure.
- Define the Loan Equivalent Factor ($\text{LEF}$, also termed Credit Conversion Factor, $\text{CCF}$), state the formula for $\text{EAD}$ with undrawn commitments, derive or verify the empirical formula for $\text{LEF}$ in terms of current utilization $a\%$ and historical utilization at default $b\%$, and evaluate its boundary cases.
- **Worked Example:** A corporate client has a revolving credit limit of ₹$500$ crore, of which ₹$250$ crore is currently drawn ($50\%$ utilization). Historical bank data for this segment shows that borrowers typically utilize $90\%$ of their sanctioned limit by the time they default. Compute the Loan Equivalent Factor ($\text{LEF}$) and the Exposure at Default ($\text{EAD}$).

**Loss Given Default (LGD)**
- Define Loss Given Default ($\text{LGD}$), collateral, charge/lien, syndicated lending, and debt seniority (including secured vs. unsecured and senior vs. subordinated claims); explain why $\text{LGD}$ is a property of the specific claim rather than the borrower and describe how seniority ranks historical recovery rates.
- Compare Market $\text{LGD}$, Workout $\text{LGD}$, and Implied Market $\text{LGD}$, explaining the role of secondary markets, *gross* versus *net* recoveries, workout costs, and discounting delayed cash flows back to the default date.
- **Worked Example:** A bank holds a senior secured bond with a face value of ₹$100$ crore issued by a firm that has just defaulted. Shortly after default, comparable defaulted bonds trade in the market at $52\%$ of par. Alternatively, under an internal workout process lasting two years, the bank collects gross recoveries of ₹$52$ crore but spends ₹$3$ crore in legal and recovery expenses. Compare the $\text{LGD}$ implications under the Market $\text{LGD}$ and Workout $\text{LGD}$ approaches.

**Procyclicality and Downturn LGD**
- Define procyclicality in credit risk and explain how $\text{PD}$, $\text{EAD}$, and $\text{LGD}$ interact jointly during a severe economic downturn; illustrate this interaction by comparing a secured vehicle term loan and an unsecured revolving credit card held by borrowers with identical starting $\text{PD}$ and limits.
- Distinguish Through-the-Cycle ($\text{TTC}$), Point-in-Time ($\text{PIT}$), and Downturn risk parameter perspectives.
- State the Basel / Federal Reserve Downturn $\text{LGD}$ ($\text{BLGD}$) formula in terms of expected through-the-cycle $\text{LGD}$ ($\text{ELGD}$) and interpret its floor effect and weighting structure.

**Putting It Together: Expected Loss and Common Pitfalls**
- State the Expected Loss ($\text{EL}$) formula and interpret it probabilistically.
- Describe the role of the Basel Committee and distinguish the Standardized Approach, Foundation $\text{IRB}$ ($\text{F-IRB}$), and Advanced $\text{IRB}$ ($\text{A-IRB}$) frameworks.
- Explain how banks manage $\text{PD}$, $\text{EAD}$ (including collateral haircuts and accrued interest), and $\text{LGD}$ as distinct strategic levers across products such as gold loans versus housing loans.
- **Worked Example:** A bank holds a corporate loan portfolio with a total Exposure at Default of ₹$1{,}000$ crore. The average one-year probability of default across these borrowers is $1\%$, and the average recovery rate upon default is $50\%$. Calculate the portfolio's Expected Loss.
- Identify and refute the major misconceptions regarding $\text{PD}$, $\text{EAD}$, and $\text{LGD}$.

### Expected Loss vs. Unexpected Loss and Regulatory Capital

**Two Tiers of Credit Risk Management**
- Distinguish Expected Loss ($\text{EL}$) from Unexpected Loss ($\text{UL}$) conceptually, statistically, and in terms of how banks cover or absorb each tier (pricing spreads, Ind $\text{AS}$/$\text{IFRS}$ staged loan-loss provisions, and shareholder equity capital).
- Explain the balance-sheet accounting mechanism through which shareholder equity capital absorbs unexpected credit losses and protects depositors.
- **Worked Illustration:** A bank holds a ₹$1{,}000$ crore loan portfolio with baseline $\text{PD} = 1\%$ and $\text{LGD} = 50\%$. During a recession in Year $3$, the realized default rate spikes to $3\%$ while $\text{LGD}$ remains $50\%$. Calculate the budgeted expected loss, actual realized loss, and unbudgeted unexpected loss deficit, and state how the bank absorbs each portion.

**Why Credit Loss Distributions Differ from Market Risk**
- Define Value at Risk ($\text{VaR}$) and variance–covariance $\text{VaR}$, and compare market risk versus credit risk across underlying payoff asymmetry, loss distribution shape, and appropriate $\text{VaR}$ modeling methodology.

**Basel IRB Capital, Vasicek WCDR, and Maturity Adjustment**
- Define Credit $\text{VaR}$ and Worst-Case Default Rate ($\text{WCDR}$), identify the horizon and survival confidence level mandated under Basel $\text{IRB}$, and explain why equity capital covers only the gap between worst-case loss and expected loss rather than total worst-case loss (as well as how residual ultra-tail risk is treated).
- State the baseline Basel $\text{IRB}$ regulatory capital formula, the Vasicek $\text{WCDR}$ formula (explaining the role of each term conceptually), the Risk-Weighted Assets ($\text{RWA}$) equation (explaining how the conversion multiplier follows from the minimum capital ratio), and the corporate Maturity Adjustment ($\text{MA}$ and slope factor $b$) equations.
- Explain the economic rationale behind the corporate Maturity Adjustment $\text{MA}$, including its anchor maturity and how its sensitivity $b$ responds to borrower $\text{PD}$.
- **Worked Example:** A bank holds a ₹$100$ crore portfolio of loans to A-rated corporate borrowers with $\text{PD} = 0.1\%$ ($0.001$), $\text{LGD} = 60\%$, and average effective maturity $M = 2.5$ years. Under the Basel corporate correlation formula, the $99.9\%$ $\text{WCDR}$ for $\text{PD} = 0.1\%$ is $3.4\%$. Calculate the maturity factor $b$, the Maturity Adjustment $\text{MA}$, the required capital, and the Risk-Weighted Assets ($\text{RWA}$), and compare the $\text{RWA}$ with Basel I and the Basel II Standardized Approach.
- Explain why risk-sensitive $\text{IRB}$ capital can be procyclical during downturns, and explain the purpose, size structure, and release/restriction mechanics of Basel III's Capital Conservation Buffer and Countercyclical Capital Buffer.

## 4.2 Expected Loss and Portfolio Risk Basics

### Portfolio Aggregation of Risk

**Why Expected Loss Is Additive but Unexpected Loss Is Not**
- Determine whether portfolio Expected Loss and portfolio Unexpected Loss are additive across exposures and explain the mathematical reason for each.
- State the variance formulas for both a two-loan portfolio ($L_A + L_B$) and a general $N$-loan portfolio, note how the counts of variance versus pairwise covariance terms scale with $N$, and analyze the impact of zero, negative, and positive covariance (with economic examples) on total portfolio volatility.
- **Worked Example:** A bank holds three corporate loans with the following one-year credit parameters: Loan A ($\text{EAD} =$ ₹$200$ crore, $\text{PD} = 1.0\%$, $\text{LGD} = 45\%$), Loan B ($\text{EAD} =$ ₹$150$ crore, $\text{PD} = 2.0\%$, $\text{LGD} = 60\%$), and Loan C ($\text{EAD} =$ ₹$100$ crore, $\text{PD} = 0.5\%$, $\text{LGD} = 40\%$). Compute the total portfolio exposure and the portfolio Expected Loss.

**Joint Probabilities and the CreditMetrics Framework**
- Contrast the distinct meanings of the overloaded terms *marginal* and *margin* across probability theory, economics/calculus, trading, and banking profitability.
- Explain the mechanism by which credit migration (a rating downgrade or upgrade) changes a loan's mark-to-market ($\text{MtM}$) value even when the borrower does not default, referencing locked-in coupons, tenor, and forward credit spread curves.
- Outline the sequential steps of the CreditMetrics framework, explain the combinatorial scaling problem of explicit joint-state enumeration as portfolio size $N$ grows, and explain the roles of a Gaussian copula and Monte Carlo simulation in handling large correlated portfolios.
- **Worked Example:** Consider two loans, Loan A and Loan B, each with a face value of ₹$100$ crore and $\text{LGD} = 60\%$ (so default value is ₹$40$ crore). Over a one-year horizon, Loan A can transition into Upgrade ($5\%$, value ₹$104$ crore), Same rating ($90\%$, value ₹$100$ crore), or Default ($5\%$, value ₹$40$ crore); Loan B can transition into Upgrade ($3\%$, value ₹$102$ crore), Same rating ($88\%$, value ₹$100$ crore), or Default ($9\%$, value ₹$40$ crore). Assuming the two borrowers are statistically independent: (1) compute each loan's standalone expected value and standalone standard deviation, (2) construct the $9$-state joint probability distribution of combined portfolio values, and (3) compute the portfolio expected value and portfolio standard deviation ($\text{UL}$), demonstrating the diversification benefit compared to naively summing the individual standard deviations.
- Analyze how introducing positive correlation alters the distribution of probability mass inside a joint transition matrix (diagonal vs. off-diagonal states), portfolio expected value, loss-distribution shape, and portfolio $\text{UL}$.

### Diversification Benefits and Marginal Risk Pricing

**The Granularity Effect**
- Define portfolio granularity and compare expected loss, single-default exposure impact, and fractional loss volatility for Bank A ($1{,}000$ independent small borrowers at ₹$1$ million each) versus Bank B ($10$ large borrowers at ₹$100$ million each), both lending ₹$1$ billion total with $\text{PD} = 1\%$ and $\text{LGD} = 40\%$.
- State how the variance and standard deviation of a portfolio's percentage loss scale with the number of equal-sized, i.i.d. loans $N$, and compare the volatility decay of a realistic portfolio with low positive pairwise correlation against the pure i.i.d. scaling rate.

**Idiosyncratic vs. Systematic Risk**
- Distinguish idiosyncratic (firm-specific) risk from systematic (macroeconomic) risk, and analyze mathematically how the variance of an equally weighted portfolio of correlated loans behaves as $N \to \infty$ to demonstrate the limit of diversification.
- State the asymptotic large-portfolio extreme-tail loss approximation used to justify additive capital aggregation, and identify the critical assumptions required for it to remain valid.

**Marginal Risk Contribution and Risk-Based Pricing**
- Define cost of funds and the credit committee's pricing decision, define Marginal Risk Contribution ($\text{MRC}_i$), state its covariance-based formula and simplified correlation form, note how individual $\text{MRC}_i$ values aggregate across the portfolio, and explain why risk-based loan pricing must rely on $\text{MRC}$ rather than standalone $\text{PD} \times \text{LGD}$.
- **Worked Example:** A well-diversified bank manages a ₹$5$ billion loan portfolio with a $99.9\%$ $\text{VaR}$ of ₹$50$ million. A new ₹$10$ million corporate loan opportunity arrives with $\text{PD} = 2\%$, $\text{LGD} = 45\%$, and a credit spread of $200\text{ bps}$ (generating ₹$200{,}000$ in annual spread income). Evaluated purely on a standalone basis (ignoring portfolio correlation), the implied capital cost appears negligible at ₹$900$; evaluated via Marginal Risk Contribution at a low portfolio correlation of $\rho = 0.15$, the true marginal portfolio risk (capital) cost is ₹$13{,}500$; if the exact same loan instead belongs to a heavily exposed sector with correlation $\rho = 0.50$, the marginal risk cost scales proportionally to ₹$45{,}000$. Compute the loan's Expected Loss and compare its net risk-adjusted profit under the low-correlation ($\rho = 0.15$) and high-correlation ($\rho = 0.50$) scenarios.
- Identify and debunk the critical misconceptions regarding credit portfolio diversification.
- List the portfolio dimensions along which the Basel Committee expects banks to measure and cap exposure concentrations, and distinguish a *counterparty* from an *obligor*.

## 4.3 Advanced Portfolio Risk Concepts

### Correlation and Default Dependency

**Why Independence Breaks Down in Downturns**
- Compare the independent joint default probability of two identical low-$\text{PD}$ investment-grade borrowers against empirical default clustering observed during economic recessions, and explain the solvency consequence of ignoring dependence.

**Structural Default Intuition and the Single-Factor Model**
- Explain the Merton-style structural mechanism of corporate default using a firm's balance sheet and shareholder limited liability, write the normalized standard-normal default threshold condition for firm $i$, and explain why equity return correlation serves as a practical observable proxy for latent asset return correlation.
- Write the Single-Factor Asset Return Model, define every symbol and independence assumption, verify both unit variance of $X_i$ and pairwise correlation between distinct firms $X_i$ and $X_j$, and interpret the boundary cases and scatter-plot geometry of asset correlation $\rho$.

**Vasicek's Worst-Case Default Rate (WCDR)**
- Derive Vasicek's $\text{WCDR}(T, X)$ formula from the single-factor structural model (justifying every modeling step and clarifying the notation distinction between confidence level $X$ and latent return $X_i$), and analyze its sensitivity to $\rho$ including its limiting boundary cases.
- **Worked Example:** A bank holds a ₹$10$ crore portfolio of small, homogeneous corporate loans with a one-year $\text{PD} = 1\%$, recovery rate $R = 40\%$ ($\text{LGD} = 60\%$), and pairwise asset correlation $\rho = 0.2$. Using $N^{-1}(0.01) = -2.326$ and $N^{-1}(0.995) = 2.576$, calculate the Worst-Case Default Rate and the unexpected-loss Credit $\text{VaR}$ at a $99.5\%$ confidence level (a $1$-in-$200$-year stress event).

**Regulatory Asset Correlation: Corporate vs. Retail**
- Explain why Basel prescribes regulatory asset correlations even under Advanced $\text{IRB}$, state the Basel corporate asset correlation formula, analyze how $\rho$ varies with $\text{PD}$ (including its asymptotic bounds), and explain the economic rationale linking credit quality to systematic versus idiosyncratic default drivers.
- Compare Basel $\text{IRB}$ asset correlation structures and treatment of the Maturity Adjustment across corporate exposures, retail residential mortgages, and qualifying revolving retail exposures, explaining the economic reasons for the differences across retail segments.
- **Worked Example:** A bank holds a ₹$50$ crore portfolio of retail residential mortgages with $\text{PD} = 0.5\%$, $\text{LGD} = 20\%$, and the fixed Basel retail mortgage correlation $\rho = 0.15$. Compute the $99.9\%$ Worst-Case Default Rate and the resulting Basel $\text{IRB}$ Risk-Weighted Assets ($\text{RWA}$, with no maturity adjustment for retail), and compare with Basel I's flat $50\%$ residential mortgage risk weight.

**Migration Correlation and Structured Credit (CDOs)**
- Explain how CreditMetrics generalizes the single-threshold Gaussian-copula approach from binary default to correlated multi-state rating migrations across an entire transition matrix.
- Explain what a Collateralized Debt Obligation ($\text{CDO}$) is, unpack the mechanism of **tranching**, subordination, and the bottom-up loss-absorption waterfall (equity/first-loss, mezzanine, and senior tranches), and note the alternative meaning of the overloaded term *tranche* in standard project lending.
- Analyze how rising default correlation $\rho$ (holding borrower $\text{PD}$, $\text{LGD}$, and portfolio $\text{EL}$ fixed) reshapes the portfolio loss distribution and determines the directional impact on the market values of equity (first-loss) versus senior $\text{CDO}$ tranches.

### Concentration Risk

**Defining Concentration Risk: Name vs. Sector Concentration**
- State the Basel Committee definition of credit concentration risk, note its historical significance in bank failures, and distinguish name (single-obligor) concentration from sector (or factor) concentration using a real-world illustration (such as distinct residential borrowers within the same apartment complex).

**Granularity Risk and Basel Pillar 2**
- Briefly summarize the three pillars of the Basel II/III framework and unpack each component of the Asymptotic Single Risk Factor ($\text{ASRF}$) assumption underlying Pillar $1$ $\text{IRB}$.
- Define granularity risk, map how violating each part of the $\text{ASRF}$ assumption creates a distinct form of concentration risk, analyze how Pillar $1$ $\text{IRB}$ formulas treat unexpected loss in concentrated books, and explain how Pillar $2$, $\text{ICAAP}$, and capital add-ons close this gap.

**Quantifying Name Concentration: Herfindahl–Hirschman Index (HHI)**
- Define the Herfindahl–Hirschman Index ($\text{HHI}$), state its formula, bounds (including its inverse "effective number of equal-sized borrowers" lens and decimal vs. percentage scaling convention), and explain what a rising $\text{HHI}$ signals regarding Basel Pillar $1$ $\text{ASRF}$ validity.
- **Worked Example:** Compare two corporate credit portfolios that both have a total lending exposure of ₹$1{,}000$ crore, average $\text{PD} = 3\%$, and average $\text{LGD} = 45\%$: Portfolio A holds $100$ equal loans of ₹$10$ crore each, while Portfolio B holds $10$ equal loans of ₹$100$ crore each. Compute the Expected Loss, single-default impact, and $\text{HHI}$ for both portfolios, and explain how their Unexpected Loss profiles differ.

**Sector Concentration and Multi-Factor Models**
- Explain the key blind spot of $\text{HHI}$ with respect to sector concentration and explain how econometric multi-factor models (such as CreditPortfolioView, citing their macroeconomic input variables) overcome the single-factor limitation.
- **Worked Example:** Consider two borrowers—Customer X (medium risk) and Customer Y (high risk)—whose defaults are conditionally independent given the state of the economy, but whose default probabilities vary across macroeconomic regimes as follows: Growth state ($\text{PD}_X = 2.5\%$, $\text{PD}_Y = 0.75\%$), Normal state ($\text{PD}_X = 3.0\%$, $\text{PD}_Y = 3.5\%$), and Recession state ($\text{PD}_X = 4.5\%$, $\text{PD}_Y = 5.0\%$). Explain why their unconditional default correlation is non-zero and determine its sign.

**Managing Concentration Risk in Practice**
- Describe the practical governance tools banks combine to control concentration risk: concentration limits, Marginal Risk Contribution ($\text{MRC}$) analysis, and forward-looking stress testing.
- **Worked Example:** A bank holds a ₹$8{,}000$ crore commercial real estate ($\text{CRE}$) portfolio. Under normal baseline conditions, the sector's average $\text{PD} = 2.5\%$, asset correlation $\rho = 15\%$, and portfolio Unexpected Loss is ₹$560$ crore. To evaluate sector concentration risk, the bank runs a severe property-crash stress test that shocks $\text{CRE}$ $\text{PD}$ upward to $6\%$ and raises sector correlation $\rho$ from $15\%$ to $35\%$, causing Unexpected Loss to jump to ₹$2{,}120$ crore. Quantify the stressed capital shortfall and explain how it feeds into capital planning.

## 4.4 Applied Lab: PD Model Robustness Under Population Drift

### Experimental Motivation and Drift Setup
- Define population drift (relating it to covariate/dataset shift), out-of-time evaluation, and underwriting standards, and explain why population drift threatens deployed retail $\text{PD}$ models.
- Describe the lab's two-sample design (`scorecard_development_sample.csv` vs. `scorecard_current_sample_drifted.csv`), list the binary target and all borrower/loan features modeled, explain the banking intuition of the three drifted predictors (`credit_utilization`, `dti_ratio`, and `delinquencies_24m`), and state how genuine drift is verified prior to modeling.

### Model Comparison Methodology
- Explain the anti-leakage fitting protocol used across the development and drifted current samples (including feature standardization).
- List the model families benchmarked in the lab (including the Bayesian interpretation of strong $L_2$ regularization in logistic regression and how scikit-learn's $C$ parameter behaves), distinguish *calibration* from *discrimination* in credit scoring, and define the $\text{AUC}$ degradation metric used to evaluate robustness under drift.

### Key Modeling Insights and Deployment Trade-Offs
- Analyze the trade-off between development-sample $\text{AUC}$ and out-of-time robustness under population drift across high-capacity nonlinear models (including how tree ensembles extrapolate beyond historical splits) versus regularized linear models.
- Explain how strong $L_2$ ("Bayesian-style") regularization acts as insurance against population drift in terms of the bias–variance trade-off.
- Explain the constraint of operating without future drifted data in production, describe the conceptual mechanism of the Population Stability Index ($\text{PSI}$) and its feature-level counterpart (Characteristic Stability Index, $\text{CSI}$) for post-deployment monitoring, and state the criteria prudent credit risk governance uses when selecting a production $\text{PD}$ model.
