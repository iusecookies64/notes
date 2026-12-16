# 3.1 Understanding Credit Risk

*Core Reference: Padmalatha Suresh & Justin Paul, Chapter 8*

Week 2 established the regulatory capital architecture—how Basel I, II, and III convert exposures into Risk-Weighted Assets ($\text{RWA}$) and the Capital Adequacy Ratio ($\text{CAR}$) and test capital adequacy under stress. This week shifts from regulatory capital to the bank's lending operations and accounting mechanics across the full credit life cycle: pre-disbursement risk pricing and loss decomposition (Section 3.1), objective delinquency and impairment classification (Section 3.2), provisioning, write-offs, and capital-ratio feedback (Section 3.3), and unsupervised detection of disguised credit stress ahead of a regulatory Asset Quality Review (Section 3.4).

Across all risk functions, credit management operates as a continuous three-stage loop: **identify (mark)** the risk, **quantify (measure)** the risk, and **manage** the risk.

## Definition, Asymmetry, and Risk Measurement

> [!abstract] Definition: Credit Risk
> **Credit risk** is the probability that a borrower or **counterparty** (the opposing party in any financial contract) fails to meet its financial obligations in accordance with agreed contractual terms.

Credit risk arises across both the **balance sheet**—a point-in-time accounting statement of **assets** (resources owned, such as cash and disbursed loans), **liabilities** (obligations owed, such as customer deposits), and **equity capital** (residual owners' stake, $\text{Assets} - \text{Liabilities}$)—and **off-balance-sheet commitments** (legally binding contingent obligations disclosed in footnotes until funded). Beyond standard loans, credit risk arises whenever a bank holds **corporate bonds** (tradable corporate debt instruments), issues **financial guarantees** (binding commitments to pay a third party if a client defaults), opens **letters of credit ($\text{LCs}$)** (bank payment undertakings used in trade finance—e.g., an importer's bank guaranteeing payment to an overseas exporter upon delivery of compliant shipping documents), or enters **derivative contracts** (contracts whose payoff depends on an underlying market variable such as an exchange rate or interest rate).

The objective of credit risk management is not zero risk—refusing all risky lending eliminates net interest income—but **maximizing risk-adjusted return** by keeping total credit exposure within acceptable risk limits.

### Why Lending Is an Asymmetric Risk

In a loan contract, **principal** is the initial capital disbursed and **interest** is the contractual return paid for borrowing it. The lender's payoff geometry is strictly asymmetric:

- **Upside cap:** Under full performance, the lender recovers $100\%$ of principal plus contractual interest and zero excess share in the borrower's profits.
- **Downside severity:** Upon default, the lender can lose up to $100\%$ of principal (net of recoveries).

This reverses **equity investing** (holding ownership shares), where downside is capped at $100\%$ of invested capital while upside is unbounded. Because net lending spreads are thin, a single severe loss offsets many performing loans: at a $2\%$ annual net profit margin (₹$2$ lakh profit per ₹$1$ crore lent), one ₹$1$ crore loan defaulting with zero recovery wipes out the annual net profit of $50$ performing ₹$1$ crore loans ($\text{₹}1\text{ crore} / \text{₹}2\text{ lakh} = 50$).

> [!note] Terminology: Overloaded Meaning of "Margin"
> In lending, **profit margin** (or **net interest margin**) denotes net earnings per unit lent, whereas **collateral margin** denotes the safety buffer between pledged asset value and loan size (e.g., lending ₹$75$ against ₹$100$ of gold leaves a $25\%$ collateral margin).

### Expected Loss vs. Unexpected Loss

During **underwriting** (the pre-disbursement credit evaluation and approval process), banks decompose future portfolio credit losses into a predictable mean component, **Expected Loss ($\text{EL}$)**, and a volatile tail component above that mean, **Unexpected Loss ($\text{UL}$)**.

> [!abstract] Definition: Expected Loss ($\text{EL}$)
> **Expected Loss ($\text{EL}$)** is the mean credit loss statistically anticipated over a specified horizon. Because $\text{EL}$ is predictable, it is treated as an operating cost, priced directly into loan interest rates, and covered by routine **provisions** (profit reserves set aside against anticipated losses):
> $$
> \text{EL} = \text{PD} \times \text{EAD} \times \text{LGD}
> $$

Assuming standalone independence across components for baseline pricing, $\text{EL}$ multiplies three distinct risk drivers:

1. **Probability of Default ($\text{PD}$):** The likelihood that a borrower defaults within a given horizon (typically one year), driven by borrower solvency and repayment history. In Indian retail lending, credit bureaus map repayment history into a three-digit **CIBIL score**, which maps to $\text{PD}$ bands and drives **risk-based pricing** via a **risk premium** (or **credit spread**)—for example, quoting $8.60\%$ for scores $\ge 750$, $8.70\%$ ($+0.10\%$ spread) for $740\text{–}750$, and adding roughly $1.65\%$ for weaker bands such as $550\text{–}649$.
2. **Exposure at Default ($\text{EAD}$):** The total monetary balance owed at the moment of default. For a fixed-schedule **amortizing term loan** (where scheduled installments gradually repay both interest and principal), $\text{EAD}$ follows the amortization schedule; for a **revolving credit line** (e.g., credit cards or overdrafts up to a cap) or bank guarantee, $\text{EAD}$ is uncertain because distressed borrowers tend to draw down unused limits prior to default.
3. **Loss Given Default ($\text{LGD}$):** The fraction in $[0, 1]$ of $\text{EAD}$ permanently lost after default, following **collateral liquidation** (seizing and selling pledged assets) and legal recovery:
   $$
   \text{LGD} = 1 - \text{Recovery Rate}
   $$
   Whereas $\text{PD}$ is borrower-specific, $\text{LGD}$ is governed by transaction structure: collateral quality, valuation accuracy, asset depreciation rate (vehicles and specialized machinery depreciate faster than urban real estate), and legal enforceability.

> [!note] Terminology: Overloaded Meaning of "Spread"
> In loan origination, a **credit spread** (or **risk spread**) is the yield premium charged above a base or risk-free rate to compensate for default risk. In secondary bond trading, "credit spreads widen" means investors demand a higher yield premium on an issuer's debt, pushing its market price down.

Because $\text{PD}$ belongs to the borrower and $\text{LGD}$ belongs to the facility, two loans to the exact same borrower can have sharply different Expected Losses: a **secured loan** (backed by pledged real estate, yielding low $\text{LGD}$) carries much lower $\text{EL}$—and therefore a lower interest rate—than an **unsecured loan** (backed only by a promise to pay, yielding high $\text{LGD}$). To quote a loan rate, a bank adds its **deposit funding cost** and **operating overheads** to obtain its break-even **base lending rate**, then adds the percentage $\text{EL}$ spread.

> [!example] Example: Expected Loss and Risk-Based Pricing on a Corporate Loan Book
> A bank extends a corporate loan portfolio (or a single corporate factory loan) with a total exposure ($\text{EAD}$) of ₹$1{,}000$ crore. Based on historical credit data, the bank estimates a one-year Probability of Default ($\text{PD}$) of $1\%$. If default occurs, the bank expects to recover $50\%$ of the outstanding debt by seizing and liquidating the underlying assets.
>
> 1. Calculate the bank's annual Expected Loss ($\text{EL}$).
> 2. Suppose the bank raises funds through deposits costing $7\%$ and incurs $3\%$ in operating overheads (employees, monitoring, technology), giving a $10\%$ base lending rate before credit risk. How does pricing in $\text{EL}$ adjust the interest rate charged on the loan?

**Solution:**
1. From a $50\%$ recovery rate, Loss Given Default is:
   $$
   \text{LGD} = 1 - 0.50 = 0.50 \quad (50\%)
   $$
   Annual Expected Loss is:
   $$
   \begin{aligned}
   \text{EL} &= \text{PD} \times \text{EAD} \times \text{LGD} \\
             &= 0.01 \times \text{₹}1{,}000\text{ crore} \times 0.50 \\
             &= \text{₹}5\text{ crore}
   \end{aligned}
   $$
   As a fraction of exposure, $\text{EL} / \text{EAD} = \text{PD} \times \text{LGD} = 0.01 \times 0.50 = 0.0050$ ($0.50\%$ per year).
2. Adding the $0.50\%$ Expected Loss spread to the $10\%$ base rate ($7\%$ funding $+ 3\%$ overheads) yields a quoted lending rate of **$10.50\%$**. On ₹$1{,}000$ crore, this generates ₹$105$ crore in annual interest revenue: ₹$70$ crore pays depositors, ₹$30$ crore covers overheads, and ₹$5$ crore covers baseline expected credit losses. $\blacksquare$

Actual annual credit losses fluctuate around $\text{EL}$, staying low in expansions and spiking during recessions.

> [!abstract] Definition: Unexpected Loss ($\text{UL}$)
> **Unexpected Loss ($\text{UL}$)** is the statistical variation of realized credit losses above $\text{EL}$ (the upper tail of the loss distribution). Because extreme tail losses cannot be priced directly into loan rates without rendering credit uncompetitive, **$\text{UL}$ is absorbed by the bank's equity capital reserves**.

Unlike a symmetric normal distribution, portfolio credit losses follow a **heavily right-skewed distribution**: most mass clusters at or slightly below $\text{EL}$, while a long, thin right tail captures severe systemic losses. For example, if $\text{EL} =$ ₹$40$ crore and actual losses hit ₹$120$ crore, provisions cover the first ₹$40$ crore and the remaining ₹$80$ crore of unexpected loss erodes **equity capital**, preventing **insolvency** ($\text{Assets} < \text{Liabilities}$). Loan pricing must therefore include a profit margin beyond $\text{EL}$ to support **profit retention** and **capital accretion** (retaining earnings rather than distributing all profits as dividends).

Under Week 2's Standardised Approach ($\text{CAR} = \text{Capital} / \text{RWA}$), risk weights govern capital efficiency: loans backed by the borrower's own fixed deposits or margin-protected gold carry near-zero risk weights; housing loans carry intermediate weights ($25\%$–$75\%$); AAA corporates carry $20\%$; and BBB or unrated corporates carry $100\%$. Because $0.20 \times \text{₹}500\text{ crore} = 1.00 \times \text{₹}100\text{ crore} = \text{₹}100\text{ crore}$ of $\text{RWA}$, a bank can lend five times more to AAA borrowers on the same capital base—though competitive pricing compresses AAA spreads, forcing a continuous trade-off among **risk, return, and regulatory capital efficiency**.

## Standalone Risk, Portfolio Risk, and Credit Risk Typology

Evaluating $\text{PD}$, $\text{EAD}$, and $\text{LGD}$ one borrower at a time addresses **standalone (single-party) risk**. **Portfolio risk** aggregates exposures across the entire book: while $\text{EL}$ adds linearly, $\text{UL}$ depends on cross-borrower dependence and concentration:

- **Default Correlation:** The tendency of borrowers to default together. Low correlation during stable periods allows **diversification** to compress portfolio $\text{UL}$; during recessions, shared macroeconomic shocks spike default correlations and weaken diversification precisely when losses mount.
- **Credit Migration (Transition) Risk:** Deterioration in a borrower's creditworthiness (e.g., a downgrade from BBB to BB) prior to any missed payment. Even though **book value** (the contractual ledger balance before reserves) is unchanged, the **market value** (current tradable resale price) of a corporate bond drops immediately as market credit spreads widen.
- **Concentration Risk:** Excessive exposure to a single borrower, connected corporate group, industry sector, or geographic region, creating vulnerability to localized shocks.

### The Seven Types of Credit Risk

Because credit exposure extends beyond funded loans to treasury, trade finance, and market-making activities, credit risk is categorized into seven types:

| Type of Credit Risk | Core Mechanism / Description |
| :--- | :--- |
| **1. Default Risk** | Failure of a borrower to repay scheduled principal or interest on time. |
| **2. Counterparty Risk** | Risk that the opposing party to a financial contract (e.g., an interest rate swap, derivative, or $\text{FX}$ agreement) defaults prior to contract expiration. |
| **3. Settlement Risk** | Execution-stage risk where one party delivers its payment leg before confirming receipt of the counterparty's reciprocal leg (e.g., across time zones). |
| **4. Concentration Risk** | Excessive exposure to a single borrower, connected group, industry sector, or geographic region. |
| **5. Credit Spread / Migration Risk** | Deterioration in credit rating or perceived creditworthiness without immediate default, widening spreads and reducing market value. |
| **6. Country / Sovereign Risk** | Political instability, sovereign distress, or capital/currency controls in a borrower's jurisdiction that block otherwise willing borrowers from remitting foreign-currency debt payments. |
| **7. Liquidity Risk in Credit** | Inability to sell, offload, or hedge a credit exposure promptly in a thin or inactive **secondary market** (where existing securities trade among investors). |

### Where Credit Risk Appears Across a Bank's Books

Banks track these seven risks across three institutional compartments:

- **Banking Book (On-Balance Sheet):** Assets held primarily to maturity, including household and corporate loans, investment-portfolio bonds and equities, trade-finance instruments such as **acceptances and bills of exchange** (short-term trade IOUs guaranteed or discounted upfront), and **inter-bank placements/transactions** (short-term inter-bank lending).
- **Off-Balance Sheet Commitments:** Contingent exposures not yet funded, including financial guarantees, letters of credit ($\text{LCs}$), **underwriting commitments** (promises to purchase unsold securities from a client's bond or equity issuance), undrawn revolving credit lines, and unsettled trades.
- **Trading Book:** Marketable contracts held for short-term resale, client facilitation, or hedging, including $\text{FX}$ contracts, **financial futures** (exchange-traded forward agreements), **interest rate swaps** (agreements exchanging fixed for floating interest cash flows), and **options** (contracts granting the right, without obligation, to buy or sell an asset at a preset price). Trading positions are revalued daily at **mark-to-market ($\text{MTM}$)** value (current close-out market price). A counterparty default causes an immediate credit loss whenever the bank's derivative $\text{MTM}$ is **positive** (the counterparty owes the bank net value, which must now be replaced at current market prices), whereas negative $\text{MTM}$ creates no asset loss upon counterparty default.

### Multi-Level Governance and the Six-Step Credit Decision Framework

Because local officers cannot observe bank-wide or system-wide exposure accumulation, governance spans **three coordinated tiers**:

1. **Individual Level:** Credit officers assess standalone repayment capacity, draft **covenants** (legally binding contractual guardrails—such as debt-to-earnings caps or asset-sale restrictions—providing early intervention rights before missed payments), and **perfect collateral** (completing legal checks, stamp duties, and lien filings so security claims hold priority in court).
2. **Portfolio Level:** Central risk teams monitor correlations and enforce diversification and concentration caps.
3. **Systemic Level:** Central banks impose regulatory exposure limits across sectors and connected borrower groups.

At origination, individual credit decisions follow a **six-step workflow**: (1) estimate **$\text{PD}$**, (2) determine **$\text{EAD}$**, (3) assess **$\text{LGD}$**, (4) compute **$\text{EL} = \text{PD} \times \text{EAD} \times \text{LGD}$** for risk-based pricing, (5) verify compliance with **portfolio concentration limits**, and (6) allocate **equity capital** for the exposure's contribution to **$\text{UL}$**.

## Sources of Credit Risk in Lending

A **Non-Performing Loan ($\text{NPL}$)** (the international counterpart to India's NPA) is a late-stage symptom rather than a root cause. Total credit risk reflects five compounding, nonlinearly interacting dimensions:

$$
\text{Credit Risk} = f(\text{Borrower},\; \text{Transaction},\; \text{Sector},\; \text{Macroeconomic},\; \text{Off-Balance Sheet})
$$

Creditworthiness rests on two pillars—**ability to pay** (cash-flow generation) and **willingness to pay** (contractual integrity)—and severe losses typically arise when weaknesses across multiple dimensions align simultaneously.

### 1. Borrower-Related Sources

Borrower-level risk is the primary driver of **$\text{PD}$** and splits into quantitative financial weaknesses and qualitative business/management risks:

- **Weak Financials:** Insufficient **operating cash flow** (actual cash generated by core operations) relative to **debt-servicing obligations** (interest plus principal); excessive **leverage** (high debt relative to owners' equity); eroding **operating margins** (operating profit per unit of sales); and thin or declining **net worth** ($\text{Assets} - \text{Liabilities}$).
- **Business and Management Risk:** Weak managerial capability or **corporate governance** (board oversight and internal audit controls); concentration in a single customer, supplier, or narrow product line; weak competitive positioning; and **diversion of funds** (funneling borrowed funds away from the sanctioned purpose into unrelated ventures).

### 2. Transaction-Related Sources

Transaction risk sits **entirely within the bank's control** and primarily governs **$\text{LGD}$** and early detection:

- **Structuring Weaknesses:** Legally defective loan documentation or disputed property titles that obstruct **foreclosure** (legal seizure and forced sale of pledged collateral); illiquid or poorly appraised collateral; repayment schedules mismatched with seasonal borrower cash flows; and weak **due diligence** (independent verification of legal titles, tax filings, and financial records) prior to **sanctioning** (formal approval).
- **Post-Disbursement Monitoring Gaps:** Failure to track fund end-use after **disbursement** (release of funds); delayed response to **Early Warning Signals ($\text{EWS}$)** (e.g., bounced checks, declining account turnover, delayed filings); inadequate collateral monitoring; and lax covenant enforcement.

### 3. Industry and Sector-Level Sources

Sectoral shocks affect entire cohorts simultaneously. **Cyclical industries** (e.g., real estate, textiles) experience sharp revenue swings across business cycles relative to **defensive sectors** (essential goods), and abrupt policy, tax, or environmental regulatory changes can impair entire industries at once. Banks cap industry exposure via the **Sector Concentration Ratio**:

$$
\text{Sector Concentration Ratio} = \frac{\text{Credit Exposure to a Specific Sector}}{\text{Total Loan Portfolio}}
$$

### 4. Macroeconomic and External Sources

Systemic shocks—economic slowdowns, **interest rate hikes** (raising floating-rate debt service), **trade shocks** (tariffs or export rejections), and rare **"black swan" events** (pandemics, disasters, conflicts)—hit borrower cash flows beyond firm control. **Exchange rate shocks** operate asymmetrically across balance sheets:

- **Domestic currency depreciation** (e.g., $\$1$ rising from ₹$80$ to ₹$92$) inflates the local-currency debt burden of domestic-revenue firms holding unhedged foreign-currency debt ($1\text{M}$ jumps from ₹$8.0\text{ cr}$ to ₹$9.2\text{ cr}$).
- **Domestic currency appreciation** (e.g., $\$1$ falling from ₹$85$ to ₹$72$) compresses local-currency revenues of **exporters** ($\$10$ yields ₹$720$ instead of ₹$850$ against fixed local rupee wages) or erodes price competitiveness if dollar prices are raised.

Banks evaluate resilience to macro shocks by stress-testing borrower debt service under adverse scenarios (e.g., a $50\%$ revenue drop or $50\%$ delay in receivables).

### 5. Off-Balance Sheet and Non-Loan Sources

**Non-funded exposures** (guarantees, $\text{LCs}$, underwriting commitments) **crystallize into funded exposures** when clients fail to perform, forcing immediate cash payouts by the bank and converting contingent footnotes into distressed receivables. Positive-$\text{MTM}$ derivatives and underwriting backstops similarly create sudden balance-sheet losses during market stress.

> [!warning] Collateral Cannot Compensate for Weak Cash Flow
> **Operating cash flow is the primary source of repayment**; collateral is strictly a secondary recovery fallback. Relying on collateral in place of cash flow forces slow, costly liquidation, and during recessions collateral prices typically fall precisely when defaults spike.

Two leverage metrics appear in corporate underwriting and Section 3.4's analytics lab: **$\text{EBITDA}$** (*Earnings Before Interest, Taxes, Depreciation, and Amortization*, a proxy for pre-debt, pre-tax operating cash flow) and **Total Debt-to-EBITDA** (measuring how many years of raw operating earnings are required to retire debt principal—e.g., $3.5\times$ implies $3.5$ years assuming zero taxes or capital replacement).

> [!example] Example: Compounding Risk Sources in a Textile Exporter Default
> A bank sanctions a $\$5$ million loan to a mid-sized textile exporter. At underwriting, the borrower operates on thin profit margins of $5\%$ and carries high leverage with a Total Debt-to-EBITDA ratio of $3.5\times$. The loan is structured against cancellable export orders and backed by specialized textile inventory as collateral. Subsequently, a macroeconomic shock triggers a $15\%$ domestic currency appreciation. Explain how the four dimensions of credit risk compound to drive a near-total loss for the bank.

**Solution:**
Four distinct credit risk dimensions align sequentially to produce a near-total loss:

1. **Borrower-Related Risk:** Thin $5\%$ profit margins paired with $3.5\times$ Total Debt-to-EBITDA leave minimal cash-flow buffer against revenue contraction.
2. **Transaction-Related Risk:** Financing *cancellable* export orders permits buyers to walk away without penalty, while taking *specialized* textile inventory as collateral creates severe liquidation illiquidity ($\text{LGD} \to 100\%$).
3. **Sector Risk:** Textile exporting is cyclical, price-competitive, and structurally exposed to currency fluctuations.
4. **Macroeconomic Shock:** A $15\%$ domestic currency appreciation erodes export competitiveness and local-currency proceeds, prompting foreign buyers to cancel orders.

Once orders are canceled, thin margins turn negative, high debt service fails, and specialized inventory yields negligible liquidation recovery—producing a near-total $\$5$ million loss. $\blacksquare$

### Operationalizing Controls: Checklists, Dashboards, and Fraud Safeguards

Banks operationalize multi-source risk controls through standardized **pre-disbursement underwriting checklists** and automated post-disbursement **EWS dashboards** tracking cash flows, covenant compliance, sector ratios, and macro indicators.

To counter **malafide intent** (deliberate borrower fraud, such as appraiser-borrower collusion in gold loans), banks conduct root-cause investigations, circulate the **modus operandi** across branches, and enforce structural dual-control checks: requiring **two randomly assigned independent valuers** above designated collateral thresholds (trading turnaround speed for collusion deterrence), requiring **two independent credit rating agency viability assessments** before large corporate **restructuring** (contractual debt renegotiation), and sharing fraud intelligence across institutions via the **Indian Banks' Association (IBA)**.

> [!summary] Section 3.1 Key Takeaways
> - Credit risk is the probability of borrower or counterparty default; lending exhibits **limited upside and severe downside**, requiring risk-based pricing for **Expected Loss** ($\text{EL} = \text{PD} \times \text{EAD} \times \text{LGD}$) and equity capital for **Unexpected Loss** ($\text{UL}$).
> - Portfolio risk depends on **default correlations** (which rise in downturns), **credit migration/spread risk**, and **concentration risk**, spanning seven risk types across banking, trading, and off-balance-sheet books.
> - NPLs are symptoms of five interacting dimensions (**borrower, transaction, sector, macroeconomic, and off-balance-sheet**), where operating cash flow—never collateral—serves as the primary repayment source.

---

# 3.2 Loan Classification and Impairment

Section 3.1 examined how credit risk is priced and structured before disbursement. Once a borrower misses scheduled payments, accounting rules must classify the loan objectively rather than leaving status judgments to management discretion, which historically invited **window-dressing** (overstating loan health to inflate reported profits). In India, the **Reserve Bank of India's (RBI's) IRAC Norms** (*Prudential Norms for Income Recognition, Asset Classification, and Provisioning*) enforce calendar-based classification rules aligned with global **IFRS** (*International Financial Reporting Standards*) and **Ind AS** (*Indian Accounting Standards*), under which an NPA corresponds to an **impaired asset** (an asset lacking full expected recoverability under contractual terms).

## Standard Assets vs. Non-Performing Assets (NPAs)

Loan classification acts as a **master switch** governing three outcomes: (1) **income recognition**, (2) **provisioning requirements**, and (3) **capital adequacy ($\text{CAR}$)**.

> [!abstract] Definition: Standard Asset
> A **standard asset** is a performing loan disclosing no credit problems beyond normal business risk, with interest and principal serviced on schedule. Even standard assets carry a small **general provision** to reflect latent, unseen portfolio risk.

Because repayment schedules vary by facility, NPA triggers are tailored to product mechanics:

- **Term loans** and **bills purchased or discounted** (short-term trade IOUs bought upfront by the bank at a discount and collected from the buyer at maturity) follow fixed calendar due dates.
- **Overdraft ($\text{OD}$)** and **Cash Credit ($\text{CC}$)** accounts are revolving working-capital facilities governed by a sanctioned cap or **drawing power** (a limit dynamically tied to verified inventory and receivables). On a bank loan ledger, **debiting** interest adds charges to what the borrower owes, while **crediting** deposits reduces the loan balance; if deposited credits fail to cover debited interest, unpaid interest compounds onto the balance and the account is **"out of order."**
- **Agricultural crop loans** follow harvest cycles rather than quarterly calendars.

> [!abstract] Definition: Non-Performing Asset (NPA)
> An asset becomes a **Non-Performing Asset (NPA)** when it ceases to generate income under RBI's product-specific rules:
> - **Term Loans & Bills Purchased/Discounted:** Interest and/or principal installment remains overdue for **more than $90$ days**.
> - **Overdraft ($\text{OD}$) / Cash Credit ($\text{CC}$) Accounts:** The account remains **"out of order"** for **more than $90$ days** (balance continuously exceeds the sanctioned limit/drawing power, or credits are insufficient to cover debited interest).
> - **Agricultural Crop Loans:** Overdue for **two crop seasons** (short-duration crops) or **one crop season** (long-duration crops).

The $90$-day threshold is an international floor (shared across India, the US, and the Euro area); banks may apply stricter internal triggers (e.g., $30$-day collection freezes on credit cards). Missing even a single interest installment reclassifies the **entire** outstanding principal of the loan as an NPA.

> [!example] Example: The 90-Day Classification Trigger on a Term Loan
> A bank sanctions a ₹$5$ crore term loan on January 1 with quarterly interest installments of ₹$15$ lakh due at the end of each quarter. The borrower misses the first interest payment due on March 31 and makes no subsequent payment through June. Trace the overdue status across April, May, and June, and determine when the loan transitions to an NPA.

**Solution:**
Setting March 31 (the due date) as **Day $0$**:

- **April 30:** $30$ days overdue (Standard Asset; early monitoring).
- **May 31:** $30 + 31 = 61$ days overdue (Standard Asset; heightened monitoring).
- **June 29:** $61 + 29 = 90$ days overdue (final day of the $90$-day window).
- **June 30 / effective July 1 ($>90$ days overdue):** The **entire ₹$5$ crore term loan** (not merely the ₹$15$ lakh interest) automatically reclassifies from **Standard Asset** to **Non-Performing Asset (NPA)**. (Similarly, an installment due January 1 remaining unpaid past $90$ days turns NPA by April 1.) $\blacksquare$

> [!example] Example: Partial Payments and the Overdue Clock
> A borrower owes a scheduled installment of ₹$1{,}00{,}000$ on a term loan. On Day $75$ of being overdue, the borrower pays ₹$50{,}000$ (half of the overdue amount). Does this payment reset the $90$-day overdue clock? What happens if the remaining ₹$50{,}000$ is not paid by Day $90$?

**Solution:**
**No—a partial payment never resets the $90$-day overdue clock.** Because ₹$50{,}000$ remains unpaid relative to the original due date, the delinquency counter continues through Day $76$ onward. If the remaining ₹$50{,}000$ is unpaid past Day $90$, the **entire loan** reclassifies as an NPA. Only paying $100\%$ of all overdue interest and principal **cures** the delinquency and resets the clock. $\blacksquare$

### Special Mention Accounts (SMAs): The Early Warning Zone

To enforce early intervention across the $90$-day pre-NPA runway, regulators subdivide Standard Assets showing **incipient stress** into **Special Mention Accounts (SMAs)**:

| SMA Subcategory | Overdue Duration | Supervisory / Risk Purpose |
| :--- | :--- | :--- |
| **SMA-0** | $1$ to $30$ days | Initial delay alert; triggers borrower outreach and account review. |
| **SMA-1** | $31$ to $60$ days | Persistent delinquency; intensifies monitoring and cash-flow scrutiny. |
| **SMA-2** | $61$ to $90$ days | Final pre-NPA intervention window; prompts restructuring or corrective action. |

### Income Recognition Shift: From Accrual to Cash Basis

Upon NPA classification, revenue recognition switches regimes on the **Profit & Loss (P&L) / Income Statement**:

- **Standard Assets (Accrual Basis):** Interest is recorded as revenue as earned over time (even during SMA-0/1/2), creating an "Interest Receivable" balance-sheet asset.
- **NPAs (Cash Basis):** Interest accrual stops immediately; interest income is recognized **strictly when cash is collected**, and all previously accrued **unrealized interest receivable must be reversed** out of current-period income (e.g., on a ₹$1$ crore loan at $12\%$ annual interest—₹$1$ lakh/month—missing January–March payments accrues ₹$3$ lakh during SMA-0/1/2, all of which is reversed on April 1 alongside ₹$0$ new accrual).

To preserve legal claims without distorting reported P&L, the core banking system shifts contractual billing into an off-P&L **shadow (subsidiary/sundry) ledger**. While the bank pursues collateral enforcement—such as issuing demand and possession notices under India's **SARFAESI Act** (*Securitisation and Reconstruction of Financial Assets and Enforcement of Security Interest Act*, enabling secured creditors to seize and auction collateral without waiting for civil-court decrees)—the shadow ledger tracks unpaid principal, normal and **compound interest** (interest on unpaid interest), and legal/auction fees. When a seized asset is sold (e.g., for ₹$1.20$ crore against ₹$1.00$ crore of total shadow-ledger dues), ₹$1.00$ crore settles principal, costs, and cash-recognized interest, and any surplus (₹$20$ lakh) is legally refunded to the borrower.

> [!warning] Three Common Misconceptions About NPAs
> 1. **Government-Guaranteed Loans Are Exempt from NPA Status:** *False.* Guaranteed loans still turn NPA past $90$ days, stop accrual, and reverse unrealized interest; guarantees reduce *provisioning* (Section 3.3), not NPA classification.
> 2. **Banks Can Delay Classification While Renegotiating:** *False.* The $90$-day clock is objective and mandatory regardless of restructuring talks.
> 3. **NPAs Generate Zero Income:** *False.* NPAs recognize interest strictly on a **cash basis** as actual cash payments arrive.

## Stages of Impairment: Substandard, Doubtful, and Loss Assets

Because recovery probabilities decay as defaults age, RBI divides NPAs into three progressive impairment tiers:

> [!abstract] Definition: Substandard Asset
> A **substandard asset** is an asset that has remained an NPA for **$12$ months or less**. It exhibits well-defined credit weaknesses jeopardizing repayment, with net worth or collateral insufficient to assure full recovery (illustrative recovery probability $\sim 70\%$).

> [!abstract] Definition: Doubtful Asset
> A **doubtful asset** has remained in the substandard category for **$12$ months** (beyond $12$ months as an NPA), making full collection or liquidation **highly questionable and improbable**. Doubtful assets are subdivided by *time spent in the doubtful category*:
> - **D1 (Doubtful up to $1$ year):** $>12$ to $24$ months total as NPA (Year $2$).
> - **D2 (Doubtful for $1$ to $3$ years):** $>24$ to $48$ months total as NPA (Years $3$–$4$).
> - **D3 (Doubtful beyond $3$ years):** $>48$ months total as NPA (beyond Year $4$).

> [!abstract] Definition: Loss Asset
> A **loss asset** is an asset where loss has been formally identified by the **bank, internal/external auditors, or an RBI inspection**, even if not yet written off. Continuing it as a **bankable asset** is unwarranted despite any negligible **salvage value**.

Transitions from Standard $\to$ Substandard $\to$ D1 $\to$ D2 $\to$ D3 occur **automatically** via calendar aging unless cured or restructured. By contrast, **Loss Asset** classification requires **formal identification** and can occur immediately upon discovering fraud or severe collateral overvaluation (e.g., collateral valued at ₹$1.5$ crore for a ₹$1$ crore loan found worth only ₹$25$ lakh). **Net book value** equals gross loan face value minus held provisions.

> [!example] Example: Automatic Time-Based Impairment Progression
> A ₹$10$ crore corporate term loan granted to a manufacturing firm stops performing and officially turns NPA on **April 1, 2023**. Assume restructuring attempts fail and the account remains unresolved through April 2027. Trace its exact asset classification at each milestone and state what triggers its transition into the final impairment category.

**Solution:**
Without cure or qualifying restructuring, calendar aging drives classification automatically:

1. **April 1, 2023 – March 31, 2024:** **Substandard** ($\le 12$ months as NPA).
2. **April 1, 2024 – March 31, 2025:** **Doubtful D1** ($\le 1$ year in doubtful; Year $2$ as NPA).
3. **April 1, 2025 – March 31, 2027:** **Doubtful D2** ($1$ to $3$ years in doubtful; Years $3$–$4$ as NPA).
4. **April 1, 2027 onward:** **Doubtful D3** ($>3$ years in doubtful; beyond Year $4$ as NPA).
5. **Transition to Loss Asset:** Requires **formal determination** by the bank's recovery team, internal/external auditors, or RBI inspectors that the loan is uncollectible, reducing net book value to ₹$0$ via $100\%$ provision or write-off. $\blacksquare$

### International Parallels and Global Three-Stage Alignment

International regimes classify troubled loans into five parallel tiers—**Special Mention**, **Substandard**, **Doubtful**, **Loss** (slated for **charge-off**, the international synonym for write-off), and **Partially Charged-Off Loans** (retaining the secured slice while writing off the unsecured slice)—and align under **Basel III / IFRS 9** into a forward-looking **three-stage impairment model**:

| Global Stage (Basel III / IFRS 9) | Credit Risk Condition | Equivalent RBI / Indian Category |
| :--- | :--- | :--- |
| **Stage 1** | Low credit risk (performing as contracted) | Standard Assets |
| **Stage 2** | Significant increase in credit risk | Special Mention Accounts (SMA) / Early Substandard |
| **Stage 3** | Fully credit-impaired assets | Doubtful (D1–D3) and Loss Assets |

Unlike RBI's backward-looking overdue triggers, IFRS 9 Stage 2 flags significant credit deterioration even prior to missed payments.

> [!summary] Section 3.2 Key Takeaways
> - **Standard assets** accrue interest; **NPAs** (overdue $>90$ days for term loans/bills, "out of order" $>90$ days for $\text{OD}/\text{CC}$, or $1$–$2$ crop seasons) switch to **cash-basis** recognition, reverse unrealized interest, and track legal dues on a **shadow ledger**.
> - Partial payments never reset the $90$-day clock; **SMA-0 ($1$–$30$ days), SMA-1 ($31$–$60$ days), and SMA-2 ($61$–$90$ days)** structure pre-NPA intervention.
> - Unresolved NPAs age automatically through **Substandard ($\le 12$ months)** and **Doubtful (D1, D2, D3)**, while **Loss Assets** require formal audit or supervisory identification.

---

# 3.3 Provisioning Norms, Write-Offs, and Financial Statement Impact

NPA classification triggers accounting charges and capital erosion across the bank's financial statements. If a bank reports ₹$500$ crore of **operating profit** (pre-provision, pre-tax core earnings) without deducting anticipated losses on ₹$250$ crore of distressed loans, inflated **net profit** could be paid out to shareholders as **dividends** (cash profit distributions), weakening depositor protection. Regulators prevent this through mandatory **provisioning norms** and rules governing **write-offs**.

## Regulatory Provisioning Norms and Mechanisms

> [!abstract] Definition: Loan Loss Provision
> A **provision** is a mandatory expense charged against current profits to absorb anticipated credit losses while keeping the loan on the balance sheet during ongoing recovery efforts.

Booking a provision involves **no cash outflow**. Under double-entry accounting ($\text{Assets} = \text{Liabilities} + \text{Equity}$), booking a ₹$10$ crore provision simultaneously: (1) deducts ₹$10$ crore as *Provision Expense* on the **Income Statement (P&L)**, reducing net profit and **Retained Earnings** inside **Equity Capital** by ₹$10$ crore; and (2) adds ₹$10$ crore to **Accumulated Provisions** (a *contra-asset* offset beneath Gross Loans) on the Asset side, reducing Net Loans by ₹$10$ crore and locking those earnings inside the bank.

### Escalating RBI Provisioning Schedule

RBI provisioning rises stepwise by impairment stage. Four conventions govern this schedule: (1) Standard-asset provisions (lower for **Agriculture & SMEs**, higher for volatile **Commercial Real Estate (CRE)**) are held separately as **contingent provisions** on the liabilities/provisions side and are **not** deducted from Gross NPA to compute Net NPA; (2) collateral coverage uses **realizable security value** (current net cash liquidation value, not historical cost); (3) **escrow-backed infrastructure loans**—where project cash flows enter a ring-fenced **escrow account** paying debt service before owners withdraw funds—receive a concessional Substandard rate ($20\%$ vs. $25\%$); and (4) **Doubtful assets** split into an **unsecured portion** (provisioned immediately at $100\%$) and a **secured portion** (escalating across D1–D3). For example, a ₹$100$ lakh D1 loan backed by ₹$60$ lakh of realizable machinery requires $100\% \times \text{₹}40\text{ lakh} + 25\% \times \text{₹}60\text{ lakh} =$ ₹$55$ lakh total provision. No NPA-specific provision is required during the $0$–$90$ day SMA window.

| Asset Category | Sub-Category / Condition | Minimum Required Provision Rate | Key Regulatory Notes |
| :--- | :--- | :--- | :--- |
| **Standard Assets** | Agriculture & SMEs | $0.25\%$ | General contingent provision (**not** deducted from Gross NPA to compute Net NPA). |
| **Standard Assets** | General / Other Standard Advances | $0.40\%$ | Updated general norm (historically $0.25\%$); standard sector range $0.25\%$–$1.00\%$. |
| **Standard Assets** | Commercial Real Estate (CRE) | $1.00\%$ | Reflects elevated sector volatility. |
| **Substandard Assets** | Secured Exposures (Base Rate) | $15\%$ of total outstanding | Applies while NPA $\le 12$ months. |
| **Substandard Assets** | Unsecured Exposures | $25\%$ of total outstanding | Base $15\%$ + $10\%$ penalty. Deemed **unsecured** if realizable security value is $\le 10\%$ of exposure. |
| **Substandard Assets** | Infrastructure (Escrow-Backed) | $20\%$ of total outstanding | Concessional rate for escrow-backed infrastructure cash flows. |
| **Doubtful Assets** | Unsecured Portion (All Sub-Stages) | $100\%$ of unsecured portion | Immediate full coverage on portion exceeding realizable security value. |
| **Doubtful Assets** | Secured Portion — **D1** ($\le 1$ yr) | $25\%$ of secured portion | Year $2$ as NPA. |
| **Doubtful Assets** | Secured Portion — **D2** ($1$–$3$ yrs) | $40\%$ of secured portion | Years $3$–$4$ as NPA. |
| **Doubtful Assets** | Secured Portion — **D3** ($>3$ yrs) | $100\%$ of secured portion | Full coverage beyond $3$ years in doubtful. |
| **Loss Assets** | Identified Uncollectible / Fraud | $100\%$ (or complete write-off) | Full loss recognized immediately. |

Across stages, **cumulative provision** is the total required reserve balance, while **incremental provision** is the period-by-period P&L top-up.

> [!example] Example: Sequential Provisioning on a Defaulted Housing Loan
> A bank holds a ₹$1$ crore fully secured housing loan that turns NPA and remains unresolved through D3 while legal possession and auction proceedings drag on. Compute the total cumulative provision and the incremental provision charged to profit at each NPA stage (Substandard, D1, D2, and D3).

**Solution:**
With ₹$1$ crore (₹$100$ lakh) fully covered by realizable property value (zero unsecured portion):

- **Substandard ($\le 12$ months):** Rate $= 15\% \implies$ **Cumulative:** ₹$15$ lakh; **Incremental P&L charge:** ₹$15$ lakh.
- **Doubtful D1 ($\le 1$ yr in doubtful):** Rate $= 25\% \implies$ **Cumulative:** ₹$25$ lakh; **Incremental P&L charge:** $25 - 15 =$ ₹$10$ lakh.
- **Doubtful D2 ($1$–$3$ yrs in doubtful):** Rate $= 40\% \implies$ **Cumulative:** ₹$40$ lakh; **Incremental P&L charge:** $40 - 25 =$ ₹$15$ lakh.
- **Doubtful D3 ($>3$ yrs in doubtful):** Rate $= 100\% \implies$ **Cumulative:** ₹$100$ lakh (₹$1$ crore); **Incremental P&L charge:** $100 - 40 =$ ₹$60$ lakh.

Incremental charges sum to the full loan ($\text{₹}15 + \text{₹}10 + \text{₹}15 + \text{₹}60 = \text{₹}100\text{ lakh}$), spreading recognition across multiple periods ahead of final write-off. $\blacksquare$

### Floating Provisions and Accelerated Provisioning

Beyond scheduled minimums, regulators deploy two discretionary mechanisms:

- **Floating Provisions:** Voluntary countercyclical buffers built during profitable expansions. Banks are prohibited from drawing them down for **earnings smoothing** (artificially boosting mediocre quarterly profits); drawdowns are permitted **only during extraordinary systemic crises** with explicit **Board and regulatory approval**.
- **Accelerated Provisioning:** Punitive step-up provisioning imposed when regulators detect concealed stress, delayed delinquency reporting, or breached restructuring plans—deterring **evergreening** (extending fresh loans or top-up credit right before Day $90$ so the borrower uses the bank's own funds to pay overdue interest and reset the overdue clock).

### Provisioning Coverage Ratio (PCR)

> [!abstract] Definition: Provisioning Coverage Ratio (PCR)
> The **Provisioning Coverage Ratio (PCR)** measures the proportion of **Gross NPAs** (raw defaulted balances before subtracting reserves) covered by specific and floating provisions:
> $$
> \text{PCR} = \frac{\text{Specific Provisions} + \text{Floating Provisions}}{\text{Gross NPAs}} \times 100\%
> $$
> Under RBI norms, banks must maintain a minimum **$\text{PCR} \ge 70\%$**.

General contingent provisions on Standard assets are excluded from the numerator. A $70\%$ floor operates as a **countercyclical buffer**, forcing banks to stockpile reserves in expansions rather than letting provisions remain procyclical.

> [!example] Example: Provisioning Coverage Ratio Calculation (Bank Z)
> Bank Z reports Gross NPAs of ₹$1{,}000$ crore. Against these bad loans, it holds ₹$700$ crore in specific provisions and an additional ₹$50$ crore in floating provisions. Compute Bank Z's PCR and evaluate whether it complies with RBI's regulatory norm.

**Solution:**
Total eligible provisions equal $\text{₹}700 + \text{₹}50 = \text{₹}750\text{ crore}$. Dividing by Gross NPAs:
$$
\text{PCR} = \frac{750}{1{,}000} \times 100\% = 75\%
$$
Because $75\% \ge 70\%$, Bank Z complies with RBI's minimum floor, leaving $25\%$ (₹$250$ crore) of Gross NPAs uncovered by provisions. $\blacksquare$

## Write-Offs, Tax Asymmetry, and Post-Write-Off Recovery

> [!abstract] Definition: Loan Write-Off
> A **write-off** permanently removes an unrecoverable loan from the bank's active loan book and balance sheet, recognizing it outright as an accounting loss.

A **write-off is not a loan waiver**:
- A **loan waiver** legally extinguishes the borrower's debt obligation (often reimbursed by the government), preventing further recovery claims.
- A **loan write-off** is strictly an *accounting derecognition*. The borrower's legal liability remains $100\%$ intact; the bank transfers the claim to an off-balance-sheet **memorandum (recovery) pool**, preserves credit-bureau default flags, and pursues legal recovery.

Journal mechanics depend on prior provisioning:
- **Case A (Already $100\%$-Provisioned Loan):** Writing off a ₹$10$ crore loan with ₹$10$ crore in Accumulated Provisions reduces Gross Loans by ₹$10$ crore and Accumulated Provisions by ₹$10$ crore—leaving Net Loans unchanged at ₹$0$, inflicting **no additional P&L hit**, and mechanically lowering headline Gross NPA by ₹$10$ crore.
- **Case B (Direct Unprovisioned Write-Off):** Writing off an unprovisioned ₹$10$ crore loan reduces Gross Loans by ₹$10$ crore and charges ₹$10$ crore directly to P&L expense.

Subsequent cash collections from written-off accounts are booked under **Other Income (Non-Interest Income)** as *"Recovery from Written-Off Accounts,"* increasing **Profit Before Tax ($\text{PBT}$)** and incurring corporate income tax.

### The Crucial Tax Asymmetry: Provisions vs. Write-Offs

Tax authorities treat provisions as internal future-loss estimates, whereas qualifying write-offs represent crystallized losses:

- **NPA Provisions are NOT tax-deductible:** Corporate tax applies to taxable income before deducting NPA provisions.
- **Loan Write-Offs ARE tax-deductible:** Qualifying write-offs reduce taxable income rupee-for-rupee, creating a cash **tax shield**:
  $$
  \text{Tax Shield} = \text{Write-Off} \times \text{Tax Rate}
  $$

At a $30\%$ corporate tax rate, a ₹$100$ crore provision yields ₹$0$ tax relief (full ₹$100$ crore after-tax loss), whereas a ₹$100$ crore write-off saves ₹$30$ crore in taxes (net after-tax loss of ₹$70$ crore). Two guardrails prevent premature Day-$91$ write-offs solely for tax harvesting: **Income Tax statutory limits** on deductible write-offs and **RBI / statutory auditor scrutiny** requiring documented proof of uncollectibility.

> [!example] Example: Tax Asymmetry of Provisioning vs. Write-Off (Bank Y)
> Bank Y generates a Profit Before Provisions (operating profit) of ₹$500$ crore and faces a corporate tax rate of $30\%$. It must absorb ₹$250$ crore in NPA charges this year. Compare three scenarios:
> - **Baseline (No NPA):** Zero provisions or write-offs.
> - **Option 1 (Full Provision):** Provide the entire ₹$250$ crore for NPAs.
> - **Option 2 (Provision + Write-Off):** Provide ₹$200$ crore and write off ₹$50$ crore.
>
> Compute Profit Before Tax ($\text{PBT}$), Taxable Income, Tax Liability, and Profit After Tax ($\text{PAT}$) under each scenario, and quantify the net capital benefit of Option 2 over Option 1.

**Solution:**
In Option 2, the ₹$50$ crore is a direct write-off alongside ₹$200$ crore of provisions, so both Options 1 and 2 recognize ₹$250$ crore of total P&L credit loss ($\text{PBT} =$ ₹$250$ crore), while Taxable Income adds back non-deductible provisions (parentheses indicate subtractions):

| Metric (₹ crore) | Baseline (No NPA) | Option 1: ₹$250$ cr Provision | Option 2: ₹$200$ cr Provision + ₹$50$ cr Write-Off |
| :--- | :---: | :---: | :---: |
| **Profit Before Provisions** | $500$ | $500$ | $500$ |
| **Less: Provision for NPAs** | $0$ | $(250)$ | $(200)$ |
| **Less: Loan Write-Off** | $0$ | $0$ | $(50)$ |
| **Profit Before Tax ($\text{PBT}$)** | $500$ | $250$ | $250$ |
| **Taxable Income** *(Provisions non-deductible; write-off deductible)* | $500$ | $500$ | $500 - 50 = 450$ |
| **Less: Corporate Tax ($30\%$)** | $(150)$ | $(150)$ | $(135)$ |
| **Profit After Tax ($\text{PAT}$)** | **$350$** | **$100$** | **$115$** |

Using $\text{PAT} = \text{PBT} - \text{Corporate Tax}$:
1. **Tax Inefficiency of Provisions (Option 1):** Although $\text{PBT}$ drops by $50\%$ relative to Baseline, $\text{PAT}$ drops by $(350 - 100)/350 \approx \mathbf{71.4\%}$ (effective tax rate $150/250 = 60\%$) because the full ₹$500$ crore pre-provision profit remains taxable.
2. **Tax Shield Benefit (Option 2):** Deducting the ₹$50$ crore write-off lowers taxable income to ₹$450$ crore, reducing tax liability by $0.30 \times \text{₹}50\text{ crore} =$ **₹$15$ crore** and raising $\text{PAT}$—and retained core equity capital—from ₹$100$ crore to **₹$115$ crore**. $\blacksquare$

## Cascade Impact on Financial Statements, Capital Ratios, and Operations

Rising NPAs propagate through a sequential financial and macroeconomic feedback chain:

$$
\text{Loan Turns NPA} \longrightarrow \text{Accrual Stops (P\&L Hit)} \longrightarrow \text{Tax-Inefficient Provisions} \longrightarrow \text{Tier 1 Shrinks \& RWA Rises} \longrightarrow \text{CAR Drops} \longrightarrow \text{Lending Restricted / Funding Costs Rise}
$$

### 1. Impact on the Profit & Loss Account and Balance Sheet

On the **P&L**, NPA recognition cuts top-line interest income (halting accrual and reversing unrealized interest) and deducts tax-inefficient provisioning expenses. On the **Balance Sheet**, accumulated NPA provisions sit as a contra-asset reducing net loans, while lower $\text{PAT}$ reduces **retained earnings** inside equity capital as **customer deposits remain contractually fixed**.

Consider a simplified ₹$100$ crore balance sheet (ignoring taxes) holding ₹$10.0$ crore cash, ₹$89.5$ crore gross loans, and ₹$0.5$ crore Interest Receivable, funded by ₹$90.0$ crore deposits and ₹$10.0$ crore equity capital. If a ₹$10.0$ crore loan turns NPA requiring a ₹$0.5$ crore unrealized-interest reversal and a ₹$2.0$ crore NPA provision (₹$2.5$ crore total P&L loss):

| Balance Sheet Line (₹ crore) | Before NPA | Change | After NPA |
| :--- | :---: | :---: | :---: |
| **Assets: Cash** | $10.0$ | $0.0$ | $10.0$ |
| **Assets: Interest Receivable** | $0.5$ | $(0.5)$ | $0.0$ |
| **Assets: Gross Loans** | $89.5$ | $0.0$ | $89.5$ |
| **Less: Accumulated NPA Provisions** | $0.0$ | $(2.0)$ | $(2.0)$ |
| **Total Assets** *(Net Loans $= 87.5$ after)* | **$100.0$** | **$(2.5)$** | **$97.5$** |
| **Liabilities: Customer Deposits** | $90.0$ | $0.0$ | $90.0$ |
| **Equity Capital** *(incl. Retained Earnings)* | $10.0$ | $(2.5)$ | $7.5$ |
| **Total Liabilities + Equity** | **$100.0$** | **$(2.5)$** | **$97.5$** |

Because deposits are fixed, a $2.5\%$ asset write-down ($100.0 \to 97.5$) wipes out $25\%$ of equity capital ($10.0 \to 7.5$).

> [!note] Terminology: Gross vs. Net in Loan Accounting
> **Gross** denotes raw principal balances before subtracting specific loss reserves (**Gross Advances**, **Gross NPA**), whereas **net** denotes residual unprovided exposure after deducting NPA provisions (**Net Advances**, **Net NPA**):
> $$
> \text{Net NPA} = \text{Gross NPA} - \text{Provisions Held Against NPAs}
> $$
> $$
> \text{Gross NPA Ratio} = \frac{\text{Gross NPA}}{\text{Gross Advances}}, \qquad \text{Net NPA Ratio} = \frac{\text{Net NPA}}{\text{Net Advances}}
> $$
> where $\text{Net Advances} = \text{Gross Advances} - \text{Provisions Held Against NPAs}$. **Gross NPA** measures total origination/credit breakdown; **Net NPA** measures remaining unprovisioned capital overhang.

### 2. The Dual Squeeze on Capital Adequacy Ratio (CAR)

Recall $\text{CAR} = \text{Regulatory Capital} / \text{RWA}$. Rising NPAs compress $\text{CAR}$ from both sides simultaneously:
- **Shrinking Numerator:** Non-deductible provisions reduce $\text{PAT}$ and retained earnings rupee-for-rupee inside **Tier 1 capital** (mitigated by tax-shielded write-offs).
- **Expanding Denominator:** Defaulted exposures attract higher regulatory risk weights, inflating **$\text{RWA}$** without new lending.

Changes in rates and capital ratios are quoted in **basis points ($\text{bps}$)**, where **$1$ percentage point $= 100\text{ bps}$** ($0.01\% = 1\text{ bp}$), avoiding ambiguity between relative percentage changes and absolute percentage-point shifts.

> [!example] Example: Gross NPA, Net NPA, and Dual-Squeeze Impact on CAR
> **Part A (Asset Quality Ratios):** Bank Y has Gross Advances of ₹$10{,}000$ crore, Gross NPAs of ₹$500$ crore, and NPA provisions held of ₹$300$ crore. Calculate Net NPA, Gross NPA Ratio, and Net NPA Ratio.
>
> **Part B (Capital Adequacy Dual Squeeze):** Suppose a bank starts with Tier 1 Capital of ₹$1{,}000$ crore and Risk-Weighted Assets ($\text{RWA}$) of ₹$10{,}000$ crore. Rising NPAs force a ₹$150$ crore provisioning charge while higher risk weights on defaulted loans push $\text{RWA}$ up to ₹$10{,}500$ crore. Compute the initial and post-shock $\text{CAR}$ and assess the regulatory safety margin relative to the $8\%$ Basel minimum.

**Solution:**
**Part A:** Subtracting ₹$300$ crore of NPA provisions from both Gross NPAs and Gross Advances:
$$
\begin{aligned}
\text{Net NPA} &= 500 - 300 = \text{₹}200\text{ crore} \\
\text{Net Advances} &= 10{,}000 - 300 = \text{₹}9{,}700\text{ crore}
\end{aligned}
$$
Computing the ratios:
$$
\begin{aligned}
\text{Gross NPA Ratio} &= \frac{500}{10{,}000} \times 100\% = 5.00\% \\
\text{Net NPA Ratio} &= \frac{200}{9{,}700} \times 100\% \approx 2.06\%
\end{aligned}
$$
Thus $5.00\%$ of gross loans are impaired, with $60\%$ ($300/500$) already provisioned and $2.06\%$ of net loans remaining unprovided.

**Part B:** Computing initial and post-shock $\text{CAR}$:
$$
\begin{aligned}
\text{CAR}_{\text{initial}} &= \frac{1{,}000}{10{,}000} \times 100\% = 10.00\% \\
\text{CAR}_{\text{post}} &= \frac{1{,}000 - 150}{10{,}500} \times 100\% = \frac{850}{10{,}500} \times 100\% \approx 8.10\%
\end{aligned}
$$
The numerator drop alone reduces $\text{CAR}$ to $8.50\%$ ($-150\text{ bps}$), and the $\text{RWA}$ increase adds $-40\text{ bps}$, yielding a combined **$190\text{ bps}$** drop to $8.10\%$—only $10\text{ bps}$ above the $8.0\%$ global Basel minimum (and below India's $11.5\%$ total capital benchmark including Basel III buffers). $\blacksquare$

### 3. Operational Constraints, PCA, and Second-Order Market Effects

Approaching the $\text{CAR}$ floor forces defensive balance-sheet responses: restricting fresh credit, shifting into low-risk government securities, selling or **securitizing** loans (pooling loans and selling cash-flow claims to outside investors to convert illiquid assets into cash and shed $\text{RWA}$), or issuing discounted **external equity**. Breaching supervisory red lines triggers RBI's **Prompt Corrective Action (PCA)** framework, restricting risky lending, branch expansion, and dividend payouts.

Outside the bank, **second-order market effects** compound the stress: rating downgrades of the bank raise borrowing rates demanded by **wholesale funding** providers (institutional lenders and short-term money markets), compressing **Net Interest Margin ($\text{NIM}$)** (rate earned on assets minus rate paid on funding) and depressing share prices. This creates a **macroeconomic feedback loop**: NPAs erode capital $\to$ constrained credit and costlier funding slow business activity $\to$ weaker growth generates further defaults.

> [!warning] Two Widespread Misconceptions About Provisioning
> 1. **Provisioning Is Merely a Harmless Paper Entry:** *False.* Provisions drain retained earnings and Tier 1 capital rupee-for-rupee, squeezing $\text{CAR}$ and raising real wholesale funding costs.
> 2. **A $100\%$ PCR Means the Bank Is Completely Unharmed:** *False.* While $100\%$ PCR eliminates further surprise hits from existing NPAs ($\text{Net NPA} = 0$), reaching it confirms the bank has already burned equity capital to absorb the full loss.

Sound NPA governance applies a **four-step financial management framework**: (1) track both Gross and Net NPA ratios, (2) forecast P&L accounting for non-deductible provisions, (3) stress-test $\text{CAR}$ across both numerator and denominator, and (4) execute qualifying write-offs on confirmed uncollectible accounts to capture the tax shield and preserve Tier 1 capital.

> [!summary] Section 3.3 Key Takeaways
> - **Provisioning** escalates across Standard ($0.25\%$–$1.00\%$), Substandard ($15\%$ secured / $25\%$ unsecured / $20\%$ escrow infrastructure), Doubtful ($100\%$ unsecured; $25\%/40\%/100\%$ secured across D1–D3), and Loss ($100\%$ or write-off), reinforced by **floating provisions**, **accelerated provisioning**, and a **$70\%$ minimum PCR**.
> - A **write-off** is accounting derecognition—not a **loan waiver**—leaving full legal recovery intact in a memorandum pool; because **write-offs are tax-deductible** while **NPA provisions are not**, write-offs generate a cash **tax shield** preserving $\text{PAT}$ and Tier 1 capital.
> - NPAs compress $\text{CAR}$ via a **dual squeeze** (lower Tier 1 numerator $+$ higher $\text{RWA}$ denominator), risking **PCA** curbs, wholesale funding repricing, thinner **$\text{NIMs}$**, and credit contraction.

---

# 3.4 Applied Credit Risk Analytics: Detecting Hidden Stress Before an Asset Quality Review (AQR)

*Based on the Week 3 Experiential Learning Lab (`WEEK_3_FRA_Lab_AQR_AutoencoderAnomalyDetection.ipynb`)*

Because NPA recognition reverses accrued interest, imposes tax-inefficient provisions, and squeezes $\text{CAR}$, stressed banks face strong incentives toward **forbearance** (repeatedly extending weak repayment schedules) and **evergreening** (issuing fresh top-up credit right before Day $90$ to pay overdue interest). In India, prolonged concealment produced the **twin balance sheet problem**, simultaneously paralyzing over-leveraged corporates from investing and banks from extending fresh credit.

Central banks break this concealment cycle through an **Asset Quality Review (AQR)**—coordinated supervisory inspections auditing borrower cash flows directly, cross-checking classifications of shared borrowers across banks, uncovering disguised evergreening and cosmetic restructurings, verifying collateral independently, and mandating sweeping reclassifications out of `"Standard"` with immediate catch-up provisions. This lab formulates an **unsupervised anomaly-detection workflow** to flag disguised stress inside a bank's `"Standard"` book *prior* to an AQR.

## Business Problem and Dataset Setup

The lab analyzes a simulated portfolio (`corporate_financials_preaqr.csv`) of $N = 500$ corporate borrowers described by **six financial ratios**:

1. **`ebitda_margin`** ($\text{EBITDA} / \text{Sales}$): Operating profitability cushion available to absorb cost or demand shocks.
2. **`debt_to_ebitda`** ($\text{Total Debt} / \text{EBITDA}$): Overall financial leverage (years of raw operating earnings needed to repay debt principal).
3. **`interest_coverage`** ($\text{EBIT} / \text{Interest Expense}$): Debt-servicing capacity; values near or below $1\times$ indicate inability to pay interest from operations (a hallmark of evergreened accounts).
4. **`current_ratio`** ($\text{Current Assets} / \text{Current Liabilities}$): Short-term liquidity coverage against obligations due within $12$ months.
5. **`revenue_growth`**: Percentage sales growth capturing top-line demand momentum (where revenue is the Income Statement's *"top line"* and net profit is the *"bottom line"*).
6. **`promoter_pledge_pct`**: Percentage of **promoter** (founding/controlling shareholder group) equity shares pledged as loan collateral—signaling exhausted standard bank credit, governance strain, and forced-liquidation risk if share prices fall.

Each borrower carries `pre_aqr_classification` (internal pre-review label) and `post_aqr_classification` (supervisory post-review label). The operational task scores **only** borrowers currently labeled `"Standard"` to prioritize forensic audits.

## Unsupervised Anomaly Detection via an Autoencoder

Training a supervised classifier is unsuitable before a bank's initial AQR for two reasons: (1) **ground-truth absence** (`post_aqr_classification` does not exist prior to the inspection), and (2) **internal label bias** (`pre_aqr_classification` is contaminated by the very forbearance/evergreening blind spots under audit). Under the assumption that most `"Standard"` borrowers are genuinely healthy while disguised stressed borrowers form a multivariate minority, unsupervised anomaly detection learns normal financial structure directly without stress labels, reserving `post_aqr_classification` strictly for post-hoc validation.

> [!abstract] Definition: Autoencoder and Reconstruction Error
> An **autoencoder** maps a standardized input vector $\mathbf{x}_i^{\text{scaled}} \in \mathbb{R}^p$ through a lower-dimensional **bottleneck layer** ($h < p$) to a reconstruction $\hat{\mathbf{x}}_i^{\text{scaled}} \in \mathbb{R}^p$. Borrower $i$'s anomaly score is its Mean Squared Error (MSE) **reconstruction error** across the $p$ features:
> $$
> \text{Reconstruction Error}_i = \frac{1}{p} \sum_{j=1}^{p} \left(x_{ij}^{\text{scaled}} - \hat{x}_{ij}^{\text{scaled}}\right)^2
> $$

### Credit-Committee Interpretation

To a credit committee, the autoencoder learns the **normal multivariate financial blueprint** connecting profitability, leverage, interest coverage, liquidity, growth, and promoter pledges across typical `"Standard"` borrowers. Forcing each borrower's $p = 6$ ratios through an $h = 4$-dimensional summary and reconstructing them yields low MSE for firms consistent with normal cross-ratio structure, and high MSE for firms exhibiting structural mismatches (e.g., stable reported sales paired with bloated leverage, weak interest coverage, and elevated promoter pledges).

### Modeling Pipeline and Bottleneck Capacity

The workflow is implemented in `scikit-learn` via four steps:

1. **Subset Selection:** Filter the $500$-firm table to `pre_aqr_classification == "Standard"` (known NPAs already require no hidden-stress detection).
2. **Feature Standardization:** Apply `StandardScaler` across the $p = 6$ ratios to zero mean and unit variance so wide-range variables (`promoter_pledge_pct` $\in [0, 100]$) do not dominate tight-range ratios (`current_ratio` $\approx 0.5\text{–}3.0$) inside MSE.
3. **Bottleneck Autoencoder Training:** Fit `MLPRegressor(hidden_layer_sizes=(4,), activation="tanh", alpha=1e-3, max_iter=3000, random_state=3)` with `X_standard_scaled` as both input and target—compressing $p = 6$ ratios into an $h = 4$ `tanh` hidden layer with $L_2$ regularization `alpha=1e-3`.
4. **In-Sample Portfolio Scoring:** Compute row-wise MSE (`reconstruction_error`) across the same `"Standard"` pool, matching the audit objective of ranking atypical accounts within the current book.

Two design constraints govern deployment:
- **Bottleneck Constraint ($h < p$):** Expanding `hidden_layer_sizes` to `(6,)` removes compression, allowing an approximate **identity mapping** ($\hat{\mathbf{x}} \approx \mathbf{x}$) that reconstructs stressed and healthy firms alike with near-zero error.
- **Two-Sided Triage Only:** Because MSE is unsigned, exceptionally strong outliers (e.g., hyper-growth, zero-debt firms) can also exhibit high reconstruction error. Scores must route accounts to **human forensic credit review**, never trigger automated NPA downgrades.

## Evaluation Metrics and Analytical Insights

Post-hoc validation defines a binary ground-truth indicator for supervisory reclassification:

$$
\text{reclassified\_at\_aqr} = \mathbb{I}(\text{post\_aqr\_classification} \neq \text{"Standard"})
$$

Three diagnostics evaluate `reconstruction_error` against `reclassified_at_aqr`:

- **ROC-AUC (`roc_auc_score`):** Threshold-free ranking accuracy ($0.50$ random, $1.00$ perfect) measuring the probability that a downgraded borrower scores higher than a confirmed `"Standard"` borrower.
- **Top-Decile Reclassification Rate (Lift):** Compares the downgrade rate inside the top $10\%$ highest-error decile ($\ge 90\text{th}$ percentile) against the remaining $90\%$, quantifying audit efficiency under finite forensic capacity.
- **Distributional Separation:** Overlaid normalized histograms of `reconstruction_error` for confirmed `"Standard"` vs. reclassified firms to inspect overlap and right-tail concentration.

### Benchmarking Against a Naive Single-Ratio Baseline

To test whether multivariate complexity outperforms a transparent domain heuristic, the lab compares the autoencoder's ROC-AUC against ranking the exact same `"Standard"` subset solely by **`debt_to_ebitda`**.

> [!note] Complexity vs. Domain Signal in Credit Analytics
> A multivariate autoencoder does not automatically beat a single ratio: when hidden stress is dominated by one primary factor (such as leverage via `debt_to_ebitda`), sorting on that ratio can match or exceed an autoencoder that allocates reconstruction capacity across all six features. Conversely, when disguised distress manifests as moderate, simultaneous distortions across multiple ratios without tripping any single univariate threshold, multivariate anomaly detection adds genuine incremental value alongside single-ratio screens.

> [!summary] Section 3.4 Key Takeaways
> - NPA accounting penalties incentivize **forbearance** and **evergreening** (driving India's **twin balance sheet problem**), prompting central-bank **Asset Quality Reviews (AQRs)** that enforce reclassifications and catch-up provisions.
> - **Unsupervised anomaly detection** avoids missing ground-truth labels and biased internal tags prior to a first AQR.
> - A `scikit-learn` bottleneck autoencoder (`MLPRegressor` with $h = 4 < p = 6$ on `StandardScaler`-normalized `ebitda_margin`, `debt_to_ebitda`, `interest_coverage`, `current_ratio`, `revenue_growth`, and `promoter_pledge_pct`) ranks `"Standard"` accounts by MSE **reconstruction error** for human forensic triage.
> - Post-hoc validation via **ROC-AUC**, **top-decile lift**, and density histograms is benchmarked against a univariate **`debt_to_ebitda`** ranking.

Week 3 traced credit risk from asymmetric pricing and loss decomposition ($\text{EL} = \text{PD} \times \text{EAD} \times \text{LGD}$) through classification, provisioning, write-off tax shields, $\text{CAR}$ compression, and pre-AQR anomaly detection, taking $\text{PD}$, $\text{EAD}$, and $\text{LGD}$ largely as given inputs. **Week 4 (Management of Credit Risk II)** decomposes the statistical estimation of $\text{PD}$, $\text{EAD}$, and $\text{LGD}$, formalizes portfolio aggregation and correlated tail risk (Vasicek $\text{WCDR}$ and concentration risk), and tests $\text{PD}$ model stability under population drift.

---

# Skeleton Index

## 3.1 Understanding Credit Risk

### Definition, Asymmetry, and Risk Measurement

**Core Definition, Instruments, and Objective**
- State the three-stage credit risk management loop and explain the role of each stage.
- Define credit risk and **counterparty**, distinguishing **balance-sheet** items (assets, liabilities, equity capital) from **off-balance-sheet** commitments.
- Explain how corporate bonds, financial guarantees, letters of credit ($\text{LCs}$), and derivative contracts generate credit risk beyond conventional loans.
- State the primary objective of credit risk management and contrast it with zero-risk elimination.

**Asymmetric Payoff Structure of Lending**
- Contrast the payoff profile (principal and interest versus residual ownership claims) of bank lending against equity investing across best-case and worst-case outcomes.
- Explain why payoff asymmetry implies that a single large default can erase profits from many performing loans.
- Distinguish the two meanings of the overloaded term **margin** in lending.

**Expected Loss ($\text{EL}$) vs. Unexpected Loss ($\text{UL}$)**
- Define underwriting and Expected Loss ($\text{EL}$), write its governing formula, and explain how banks absorb $\text{EL}$.
- Define Probability of Default ($\text{PD}$), Exposure at Default ($\text{EAD}$), and Loss Given Default ($\text{LGD}$), and relate $\text{LGD}$ to the recovery rate.
- Explain how retail credit bureau scores (e.g., CIBIL) map to risk-based pricing via risk premia, and distinguish the contexts in which the overloaded term **spread** is used.
- Contrast how $\text{EAD}$ behaves for an amortizing term loan versus a revolving credit line or guarantee.
- Compare the primary drivers of $\text{PD}$ versus $\text{LGD}$, and explain whether two loans to the same borrower (secured vs. unsecured) share the same Expected Loss.
- Explain how deposit funding costs, operating overheads, and Expected Loss combine to set a loan's interest rate.
- **Worked Example — Expected Loss and Risk-Based Pricing on a Corporate Loan Book:** A bank extends a corporate loan portfolio (or a single corporate factory loan) with a total exposure ($\text{EAD}$) of ₹$1{,}000$ crore. Based on historical credit data, the bank estimates a one-year Probability of Default ($\text{PD}$) of $1\%$. If default occurs, the bank expects to recover $50\%$ of the outstanding debt by seizing and liquidating the underlying assets. (1) Calculate the bank's annual Expected Loss ($\text{EL}$). (2) Suppose the bank raises funds through deposits costing $7\%$ and incurs $3\%$ in operating overheads (employees, monitoring, technology), giving a $10\%$ base lending rate before credit risk. How does pricing in $\text{EL}$ adjust the interest rate charged on the loan?
- Define Unexpected Loss ($\text{UL}$), contrast the shape of a portfolio credit loss distribution with a symmetric normal distribution, and explain how equity capital, profit retention, and capital accretion protect against insolvency.
- Recall the Standardised Approach risk-weight spectrum (fixed-deposit/gold-backed loans, housing loans, AAA corporates, BBB/unrated corporates) and analyze the trade-off among risk, return, and regulatory capital efficiency under $\text{CAR}$.

### Standalone Risk, Portfolio Risk, and Credit Risk Typology

**Standalone vs. Portfolio Credit Risk**
- Distinguish standalone credit risk from portfolio credit risk, stating why portfolio Unexpected Loss is not the arithmetic sum of standalone Unexpected Losses.
- Define **default correlation**, contrast its behavior in calm versus recessionary periods, and evaluate its effect on diversification.
- Define **credit migration (transition) risk**, distinguish **book value** from **market value**, and trace how a rating downgrade affects a bond's spread and valuation before any missed payment.
- Define **concentration risk** across its core dimensions.

**The Seven Types of Credit Risk**
- List and define all seven types of credit risk, explaining the mechanisms of interest rate swaps, $\text{FX}$ agreements, execution-stage settlement timing, cross-border currency controls, and secondary-market illiquidity.

**Credit Risk Across a Bank's Books and Multi-Level Governance**
- Contrast credit risk exposure across the **banking book** (including acceptances, bills of exchange, and inter-bank placements), **off-balance-sheet commitments** (including underwriting commitments), and the **trading book** (including $\text{FX}$ contracts, financial futures, swaps, and options).
- Explain **mark-to-market ($\text{MTM}$)** valuation on derivatives and identify the sign of $\text{MTM}$ under which counterparty default causes a direct credit loss.
- Explain why credit governance requires three coordinated tiers (individual, portfolio, systemic), and define **covenants** and **perfecting collateral**.
- State the six-step operational credit decision framework in sequence.

### Sources of Credit Risk in Lending

**Root Causes, Five Dimensions, and Operational Controls**
- Explain why an $\text{NPL}$ is a symptom rather than a root cause, interpret the five-dimensional credit risk function, and distinguish **ability to pay** from **willingness to pay**.
- Detail the five primary sources of credit risk (quantitative vs. qualitative borrower risks, structuring vs. monitoring transaction risks, cyclical vs. defensive sectors, macro shocks, and off-balance-sheet crystallization).
- Map borrower-related versus transaction-related sources to the $\text{EL}$ component each primarily governs, and identify which dimension sits fully within the bank's control.
- Define **operating cash flow**, **leverage**, **diversion of funds**, **due diligence**, **foreclosure**, and **Early Warning Signals ($\text{EWS}$)**.
- Define the **Sector Concentration Ratio** and explain its use in portfolio governance.
- Analyze how **exchange rate depreciation** versus **exchange rate appreciation** affects foreign-currency borrowers versus exporters, and list the other major macro, trade, and "black swan" triggers tested under stress scenarios.
- Explain how **non-funded** off-balance-sheet commitments crystallize into **funded** on-balance-sheet exposures.
- Evaluate the claim that strong collateral compensates for weak operating cash flow, identifying primary vs. secondary repayment sources and downturn collateral dynamics.
- Define **$\text{EBITDA}$** and interpret the **Total Debt-to-EBITDA** ratio.
- **Worked Example — Compounding Risk Sources in a Textile Exporter Default:** A bank sanctions a $\$5$ million loan to a mid-sized textile exporter. At underwriting, the borrower operates on thin profit margins of $5\%$ and carries high leverage with a Total Debt-to-EBITDA ratio of $3.5\times$. The loan is structured against cancellable export orders and backed by specialized textile inventory as collateral. Subsequently, a macroeconomic shock triggers a $15\%$ domestic currency appreciation. Explain how the four dimensions of credit risk compound to drive a near-total loss for the bank.
- Describe operational multi-source controls: pre-disbursement checklists, automated $\text{EWS}$ dashboards, viability assessments for restructuring, and anti-fraud safeguards against **malafide intent** and collusion (including dual valuers and IBA intelligence sharing).

## 3.2 Loan Classification and Impairment

### Standard Assets vs. Non-Performing Assets (NPAs)

**Objective Classification and Regulatory Triggers**
- Explain why regulators replaced subjective loan classification (and **window-dressing**) with objective calendar-based rules, expand RBI's **IRAC Norms**, and state the three outcomes governed by the classification master switch.
- Relate India's NPA definition to an **impaired asset** under **IFRS** / **Ind AS**.
- Define a **Standard Asset** and explain why performing loans carry a general provision.
- Explain the repayment mechanics of term loans, bills purchased/discounted, revolving $\text{OD}/\text{CC}$ accounts (including **drawing power** and **debit vs. credit** on a loan ledger), and agricultural crop loans.
- Define a **Non-Performing Asset (NPA)** and state the exact product-specific triggers for term loans/bills, $\text{OD}/\text{CC}$ accounts ("out of order"), and short- vs. long-duration agricultural crop loans.
- **Worked Example — The 90-Day Classification Trigger on a Term Loan:** A bank sanctions a ₹$5$ crore term loan on January 1 with quarterly interest installments of ₹$15$ lakh due at the end of each quarter. The borrower misses the first interest payment due on March 31 and makes no subsequent payment through June. Trace the overdue status across April, May, and June, and determine when the loan transitions to an NPA.
- **Worked Example — Partial Payments and the Overdue Clock:** A borrower owes a scheduled installment of ₹$1{,}00{,}000$ on a term loan. On Day $75$ of being overdue, the borrower pays ₹$50{,}000$ (half of the overdue amount). Does this payment reset the $90$-day overdue clock? What happens if the remaining ₹$50{,}000$ is not paid by Day $90$?

**Special Mention Accounts (SMAs): The Early Warning Zone**
- Define **Special Mention Accounts (SMAs)**, clarify their parent asset-classification status, state the exact overdue day-range and supervisory purpose of each SMA subcategory, and explain why regulators mandate this early-intervention zone.

**Income Recognition Shift and Common Misconceptions**
- Contrast **accrual-basis** and **cash-basis** income recognition for Standard Assets vs. NPAs, including the reversal of previously accrued unrealized interest.
- Trace the operational **shadow (subsidiary/sundry) ledger** workflow after NPA classification—covering **SARFAESI** recovery actions, tracking of principal, normal/compound interest, and recovery costs, cash recognition upon auction, and disposition of any auction surplus.
- Evaluate and justify whether: (a) government-guaranteed loans are exempt from NPA classification, (b) banks may pause classification during restructuring talks, and (c) NPAs generate zero recognized income.

### Stages of Impairment: Substandard, Doubtful, and Loss Assets

**Progressive Impairment Categories**
- Explain the rationale for subdividing NPAs by default duration.
- Define **Substandard Assets**, **Doubtful Assets** (all sub-stages by time in doubtful and cumulative NPA duration), and **Loss Assets** (including bankable asset and salvage value), specifying all thresholds and criteria.
- Contrast automatic time-based progression across Substandard and Doubtful tiers with formal identification for Loss Assets, including when immediate Loss classification occurs.
- **Worked Example — Automatic Time-Based Impairment Progression:** A ₹$10$ crore corporate term loan granted to a manufacturing firm stops performing and officially turns NPA on April 1, 2023. Assume restructuring attempts fail and the account remains unresolved through April 2027. Trace its exact asset classification at each milestone and state what triggers its transition into the final impairment category.

**International Parallels and Global Three-Stage Alignment**
- Describe the five international impaired-asset categories (defining **charge-off** and **partially charged-off loans**) and map RBI's IRAC categories onto the Basel III / IFRS 9 three-stage model, noting the conceptual difference in Stage 2 triggers.

## 3.3 Provisioning Norms, Write-Offs, and Financial Statement Impact

### Regulatory Provisioning Norms and Mechanisms

**Provisioning Purpose, Double-Entry Mechanics, and Escalating Schedule**
- Define a **loan loss provision**, explain its role relative to operating profit, net profit, and dividends, and trace its double-entry impact across the P&L and both sides of the Balance Sheet (clarifying cash outflow).
- Define **realizable security value**, **escrow-backed infrastructure loans**, and **contingent provisions** (noting their Balance Sheet presentation and treatment in Net NPA calculations).
- State the complete escalating RBI minimum provisioning schedule across Standard, Substandard, Doubtful (unsecured and secured D1–D3), and Loss Assets, plus SMA-window provisioning rules.
- Explain the two-part split logic used to compute provisions on a partially secured **Doubtful** asset.
- Distinguish **cumulative provision** from **incremental provision**.
- **Worked Example — Sequential Provisioning on a Defaulted Housing Loan:** A bank holds a ₹$1$ crore fully secured housing loan that turns NPA and remains unresolved through D3 while legal possession and auction proceedings drag on. Compute the total cumulative provision and the incremental provision charged to profit at each NPA stage (Substandard, D1, D2, and D3).

**Floating Provisions, Accelerated Provisioning, and Evergreening**
- Define and contrast **floating provisions** and **accelerated provisioning**, specifying approval rules, restrictions against **earnings smoothing**, and supervisory triggers.
- Explain the exact cash-flow and accounting mechanism of **evergreening**.

**Provisioning Coverage Ratio (PCR)**
- Define the **Provisioning Coverage Ratio (PCR)**, write its formula (specifying included and excluded provision types), state RBI's regulatory floor, and explain its role as a **countercyclical buffer**.
- **Worked Example — Provisioning Coverage Ratio Calculation (Bank Z):** Bank Z reports Gross NPAs of ₹$1{,}000$ crore. Against these bad loans, it holds ₹$700$ crore in specific provisions and an additional ₹$50$ crore in floating provisions. Compute Bank Z's PCR and evaluate whether it complies with RBI's regulatory norm.

### Write-Offs, Tax Asymmetry, and Post-Write-Off Recovery

**Write-Off vs. Waiver and Balance-Sheet Mechanics**
- Define a **loan write-off** and contrast its legal and accounting effects with a **loan waiver**.
- Trace the Balance Sheet, P&L, and headline Gross NPA impact of writing off (a) an already $100\%$-provisioned loan vs. (b) an unprovisioned loan via direct write-off.
- Trace operational, accounting, and tax treatment when cash is subsequently recovered from an off-balance-sheet memorandum/recovery pool.

**Tax Asymmetry: Provisions vs. Write-Offs**
- Compare the corporate tax treatment of NPA provisions vs. qualifying loan write-offs, state the fiscal rationale, define **tax shield**, and analyze effects on $\text{PAT}$, retained earnings, and core equity capital.
- Identify the two statutory and regulatory guardrails preventing immediate Day-$91$ tax-driven write-offs.
- **Worked Example — Tax Asymmetry of Provisioning vs. Write-Off (Bank Y):** Bank Y generates a Profit Before Provisions (operating profit) of ₹$500$ crore and faces a corporate tax rate of $30\%$. It must absorb ₹$250$ crore in NPA charges this year. Compare three scenarios: Baseline (No NPA: zero provisions or write-offs), Option 1 (Full Provision: provide the entire ₹$250$ crore for NPAs), and Option 2 (Provision + Write-Off: provide ₹$200$ crore and write off ₹$50$ crore). Compute Profit Before Tax ($\text{PBT}$), Taxable Income, Tax Liability, and Profit After Tax ($\text{PAT}$) under each scenario, and quantify the net capital benefit of Option 2 over Option 1.

### Cascade Impact on Financial Statements, Capital Ratios, and Operations

**P&L, Balance Sheet, and Asset-Quality Ratios**
- Trace the complete domino chain triggered when a loan becomes an NPA across income recognition, provisioning, capital, $\text{RWA}$, $\text{CAR}$, credit supply, and funding costs.
- Trace how unrealized interest reversal and an NPA provision flow simultaneously through the P&L and Balance Sheet, analyzing how fixed deposit liabilities amplify equity impact.
- Distinguish **gross** vs. **net** in loan accounting, write the formulas for **Net NPA**, **Net Advances**, **Gross NPA Ratio**, and **Net NPA Ratio**, and state the diagnostic meaning of each ratio.

**The Dual Squeeze on Capital Adequacy Ratio ($\text{CAR}$)**
- Explain how rising NPAs compress **$\text{CAR}$** simultaneously through both numerator and denominator (and how write-offs interact with the numerator).
- Define a **basis point ($\text{bp}$)** and explain why rate and capital changes are measured in basis points.
- **Worked Example — Gross NPA, Net NPA, and Dual-Squeeze Impact on CAR:** Part A (Asset Quality Ratios): Bank Y has Gross Advances of ₹$10{,}000$ crore, Gross NPAs of ₹$500$ crore, and NPA provisions held of ₹$300$ crore. Calculate Net NPA, Gross NPA Ratio, and Net NPA Ratio. Part B (Capital Adequacy Dual Squeeze): Suppose a bank starts with Tier 1 Capital of ₹$1{,}000$ crore and Risk-Weighted Assets ($\text{RWA}$) of ₹$10{,}000$ crore. Rising NPAs force a ₹$150$ crore provisioning charge while higher risk weights on defaulted loans push $\text{RWA}$ up to ₹$10{,}500$ crore. Compute the initial and post-shock $\text{CAR}$ and assess the regulatory safety margin relative to the $8\%$ Basel minimum.

**Operational Constraints, PCA, Feedback Loops, and Governance**
- Describe defensive actions available to a capital-constrained bank—including **securitizing** loan portfolios and raising external equity—and explain restrictions under RBI's **Prompt Corrective Action (PCA)** framework.
- Trace second-order market effects—bank rating downgrades, **wholesale funding** repricing, **Net Interest Margin ($\text{NIM}$)** compression, and share-price drops—and link them into the macroeconomic feedback loop.
- Evaluate and justify whether: (a) provisioning is merely a harmless paper entry, and (b) $100\%$ PCR means a bank is unharmed by its NPAs.
- State the four-step executive financial management framework for steering profitability and capital during an NPA stress cycle.

## 3.4 Applied Credit Risk Analytics: Detecting Hidden Stress Before an Asset Quality Review (AQR)

### Business Problem and Dataset Setup

- Explain the accounting incentives behind **forbearance** and **evergreening**, describe India's **twin balance sheet problem**, and detail what a central-bank **Asset Quality Review (AQR)** inspects, cross-checks, and enforces.
- State the operational objective of the pre-AQR anomaly-detection workflow using `pre_aqr_classification` and `post_aqr_classification`.
- List all six corporate financial ratios used in the pre-AQR lab, defining each ratio and explaining what a **promoter** is and how pledged promoter shares signal liquidity and governance stress.

### Unsupervised Anomaly Detection via an Autoencoder

- Justify why **unsupervised anomaly detection** is preferred over supervised classification ahead of a first AQR (addressing ground-truth availability and internal label bias), and state the portfolio-composition assumption it relies on.
- Define an **autoencoder**, its **bottleneck layer**, and **reconstruction error** (writing the governing MSE equation and defining all indices and symbols).
- Translate autoencoder reconstruction error into plain, non-technical logic for a bank credit committee.
- Outline the four-step `scikit-learn` modeling pipeline on the `"Standard"` book (subset selection, feature scaling, estimator specification/hyperparameters, and in-sample scoring), justifying feature scaling and in-sample scoring.
- Analyze what happens to anomaly detection if the hidden bottleneck dimension matches the input feature dimension.
- Explain why MSE reconstruction error is two-sided and justify routing flagged borrowers to **human forensic credit review** rather than automatic downgrade.

### Evaluation Metrics and Analytical Insights

- Define the post-hoc validation target `reclassified_at_aqr` using an indicator function.
- Describe the three post-hoc diagnostics evaluating `reconstruction_error` against AQR outcomes and their operational relevance to forensic audit teams.
- Identify the naive univariate benchmark used in the lab and compare the conditions under which a single-ratio screen vs. a multivariate autoencoder excels at spotting hidden stress.
