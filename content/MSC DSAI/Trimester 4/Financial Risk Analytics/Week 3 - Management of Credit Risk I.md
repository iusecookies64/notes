# 3.1 Understanding Credit Risk

*Core Reference: Padmalatha Suresh & Justin Paul, Chapter 8*

When a bank extends a loan, it enters into a contract built on trust—yet governed strictly by probability. In Week 1 and Week 2, we examined banking products, credit appraisal ratios, and the Basel regulatory architecture around risk-weighted assets ($\text{RWA}$) and capital adequacy. Now we zoom in on the central risk that sits at the heart of commercial banking: **credit risk**. What happens when a borrower fails to keep a promise? How do we measure the expected damage before it strikes, distinguish routine losses from catastrophic shocks, and trace a default back to its true root causes?

Across risk management, the discipline operates in a three-step loop: **identify (mark)** the risk, **quantify (measure)** the risk, and **manage** the risk. Let us build this foundation from first principles.

## Definition, Asymmetry, and Risk Measurement

Before pricing a loan or setting aside capital, we need a precise definition of what credit risk actually is—and what effective credit risk management tries to achieve.

> [!abstract] Definition: Credit Risk
> **Credit risk** is the probability that a borrower or counterparty fails to meet its financial obligations in accordance with agreed contractual terms.

Notice that this definition goes far beyond traditional bank loans. Credit risk is woven throughout a bank's entire balance sheet and off-balance-sheet activities, appearing whenever a bank buys corporate bonds, issues financial guarantees, opens letters of credit, or enters into derivative contracts. Equally important is the *goal* of managing credit risk: the objective is **not** to eliminate risk altogether—doing so would mean shutting down the lending business entirely. Instead, effective credit risk management seeks to **maximize risk-adjusted return** by keeping total credit exposure within strictly defined, acceptable limits.

### Why Lending Is an Asymmetric Risk

Why does credit risk demand such relentless pricing discipline and ongoing monitoring compared to other forms of investing? The answer lies in the stark asymmetry of a lender's payoff structure.

In a best-case scenario, a good loan only ever pays back the original principal plus a fixed contractual stream of interest—nothing more. Even if the corporate borrower builds a wildly successful factory and triples its profits, the bank does not share in that windfall; its upside is strictly capped. In a worst-case scenario, however, a single major default can wipe out most or all of the principal lent.

Contrast this with equity investing. An equity investor's downside is capped at $100\%$ of the initial investment, while the upside is theoretically unlimited. Bank lending flips this payoff completely: it carries **limited upside and severe (effectively unlimited relative to profit margins) downside**. Because a single large default can erase the slim interest margins earned on dozens of healthy loans, banks cannot rely on intuition—they must mathematically separate predictable losses from extreme shocks.

### Expected Loss vs. Unexpected Loss

When a bank underwrites a portfolio of loans, it knows statistically that some borrowers will fail to pay. Rather than treating every loss as a surprise, credit risk analytics splits total credit loss into two fundamentally distinct components: **Expected Loss ($\text{EL}$)** and **Unexpected Loss ($\text{UL}$)**.

> [!abstract] Definition: Expected Loss ($\text{EL}$)
> **Expected Loss ($\text{EL}$)** is the average credit loss that a bank statistically anticipates over a given time horizon. Because it is predictable, it is treated as a standard cost of doing business and priced directly into loan interest rates (and covered by routine provisions).
> $$
> \text{EL} = \text{PD} \times \text{EAD} \times \text{LGD}
> $$

Unpacking this equation reveals the three fundamental drivers of standalone credit loss, each of which can be modeled separately using historical data and AI/ML methods to sharpen forecasts and improve loan pricing:

1. **Probability of Default ($\text{PD}$):** The likelihood that a borrower will default within a specified period (typically one year). $\text{PD}$ is driven primarily by borrower-specific financial health, business viability, and credit history. In retail lending, for instance, credit scores map directly onto $\text{PD}$ bands and drive risk-based interest pricing: a borrower with a CIBIL score of $750$ and above might pay $8.60\%$, a score of $740$–$750$ might pay $8.70\%$ (reflecting a $0.10\%$ risk premium), while a lower band such as $550$–$649$ can attract an extra spread of around $1.65\%$ purely due to higher $\text{PD}$.
2. **Exposure at Default ($\text{EAD}$):** The total monetary amount owed to the bank at the moment default occurs. For a standard amortizing term loan (such as a housing loan), $\text{EAD}$ at any point in time is clearly known from the repayment schedule; for revolving credit lines or guarantees, it depends on how much the borrower draws down prior to default.
3. **Loss Given Default ($\text{LGD}$):** The fraction of $\text{EAD}$ that the bank fails to recover after default through collateral liquidation or legal enforcement. Equivalently,
   $$
   \text{LGD} = 1 - \text{Recovery Rate}
   $$
   Unlike $\text{PD}$, $\text{LGD}$ is heavily shaped by transaction structure—collateral type, valuation accuracy, asset depreciation (vehicles and specialized factory equipment lose value faster than prime real estate), and legal enforceability.

A subtle but crucial consequence follows immediately: **two loans to the exact same borrower can carry drastically different Expected Losses**. Although the borrower's $\text{PD}$ is identical across both facilities, a secured loan backed by prime real estate will have a low $\text{LGD}$, whereas an unsecured personal loan to the same individual will have a very high $\text{LGD}$—requiring a substantially higher interest rate to compensate for the larger $\text{EL}$.

Let us see how $\text{EL}$ flows directly into loan pricing with a concrete example.

> [!example] Example: Expected Loss and Risk-Based Pricing on a Corporate Loan Book
> A bank extends a corporate loan portfolio (or a single corporate factory loan) with a total exposure ($\text{EAD}$) of ₹1,000 crore. Based on historical credit data, the bank estimates a one-year Probability of Default ($\text{PD}$) of $1\%$. If default occurs, the bank expects to recover $50\%$ of the outstanding debt by seizing and liquidating the underlying assets.
>
> 1. Calculate the bank's annual Expected Loss ($\text{EL}$).
> 2. Suppose the bank raises funds through deposits costing $7\%$ and incurs $3\%$ in operating overheads (employees, monitoring, technology), giving a $10\%$ base lending rate before credit risk. How does pricing in $\text{EL}$ adjust the interest rate charged on the loan?

**Solution:**

First, we convert the $50\%$ recovery rate into Loss Given Default:

$$
\text{LGD} = 1 - 0.50 = 0.50 \quad (50\%)
$$

Next, we multiply the three components of Expected Loss:

$$
\begin{aligned}
\text{EL} &= \text{PD} \times \text{EAD} \times \text{LGD} \\
          &= 1\% \times 1{,}000\text{ crore} \times 50\% \\
          &= 10\text{ crore} \times 0.50 \\
          &= 5\text{ crore}
\end{aligned}
$$

Thus, the bank statistically expects to lose ₹5 crore per year on this ₹1,000 crore exposure—equivalent to $0.50\%$ of the loan amount.

To cover this predictable cost of doing business, the bank adds the $0.50\%$ expected loss spread onto its $10\%$ funding-and-overhead base rate, charging **$10.50\%$** on the loan. Across normal performance, this generates ₹105 crore in interest revenue (rather than ₹100 crore), building the ₹5 crore expected loss cushion directly into the loan's interest margin. $\blacksquare$

Of course, real-world banking is rarely average. Actual losses in any given year fluctuate around the statistical mean—sometimes spiking violently during recessions when collateral values collapse and defaults surge together. This brings us to the second loss concept.

> [!abstract] Definition: Unexpected Loss ($\text{UL}$)
> **Unexpected Loss ($\text{UL}$)** is the statistical variation of actual credit losses above the average Expected Loss (the volatile tail of the credit loss distribution). Because extreme shocks cannot be priced directly into interest rates without making loans prohibitively expensive, **$\text{UL}$ is absorbed by the bank's equity capital reserves**.

Think of the probability distribution of credit losses as a skewed curve. The central bulk around the mean (such as our ₹5 crore $\text{EL}$) is predictable and priced into interest rates and routine provisions. The long right tail represents severe downturns—for instance, if a bank expects ₹40 crore in annual losses ($\text{EL}$) but actually suffers ₹120 crore during a shock, the extra ₹80 crore of unexpected loss must be absorbed by equity capital to prevent insolvency. Interest income from loans, after covering costs and expected losses, must also include a risk premium to support profit retention and capital accretion so the bank remains strong enough to absorb future shocks.

This also ties directly back to Week 2's regulatory capital optimization via the Capital Adequacy Ratio ($\text{CAR} = \text{Capital} / \text{RWA}$). Under the Standardized Approach, different exposures carry vastly different risk weights: loans against fixed deposits or heavily margin-protected gold loans carry minimal or near-zero risk weights, housing loans carry intermediate risk weights (such as $25\%$–$75\%$), AAA-rated corporates carry a $20\%$ risk weight, and BBB or unrated corporates carry a $100\%$ risk weight. With the same capital base, a bank can lend five times as much to AAA borrowers as to BBB/unrated borrowers—yet AAA borrowers command lower interest rates because many lenders compete for them, whereas BBB/unrated borrowers pay higher spreads. Managing credit risk therefore hinges on balancing **risk, return, and regulatory capital efficiency**.

## Standalone Risk, Portfolio Risk, and Credit Risk Typology

Evaluating a single borrower in isolation tells only half the story. A bank must simultaneously manage credit risk at the **standalone (single-party) level** and at the **portfolio level**.

**Standalone risk** focuses solely on one borrower's $\text{PD}$, $\text{EAD}$, and $\text{LGD}$. **Portfolio risk**, by contrast, is *not* merely the arithmetic sum of all standalone risks. Instead, it is governed by three systemic portfolio dynamics:

- **Default Correlation:** The tendency of multiple borrowers to default simultaneously. In normal economic times, default correlation is low—when one industry struggles, another prospers, so diversification genuinely shrinks the portfolio's Unexpected Loss. During a severe recession or systemic shock, however, default correlations spike sharply as firms across sectors fail together, causing diversification to break down precisely when the bank needs it most. Portfolio risk models must account for these correlations to ensure capital buffers survive correlated waves of default.
- **Credit Migration (Transition) Risk:** The risk that a borrower's credit quality deteriorates over time even *before* an outright default occurs. For example, if a corporate borrower is downgraded from a BBB rating to a BB rating, the market value of its debt falls, credit spreads widen, and the bank's risk profile worsens immediately.
- **Concentration Risk:** The danger of lending too heavily to a single borrower, corporate group, industry sector, or geographic region. If a bank concentrates $40\%$ of its loan book in the technology sector, an industry-wide crash could wipe out its capital even if every individual borrower looked solid at origination.

### The Seven Types of Credit Risk

Because credit exposure arises across lending, treasury, trade finance, and market-making activities, risk frameworks categorize credit risk into seven distinct types:

| Type of Credit Risk | Core Mechanism / Description |
| :--- | :--- |
| **1. Default Risk** | The classic failure of a borrower to repay scheduled principal or interest on time. |
| **2. Counterparty Risk** | The risk that the other party to a financial contract (such as an interest rate swap, derivative, or FX agreement) fails to honor its obligations before contract expiration. |
| **3. Settlement Risk** | An execution-stage risk where one party pays out its leg of a transaction before confirming that the counterparty has delivered the reciprocal payment. |
| **4. Concentration Risk** | Excessive credit exposure to a single borrower, connected borrower group, industry sector, or geographic region. |
| **5. Credit Spread / Migration Risk** | A borrower's credit rating or perceived creditworthiness deteriorates without immediate default, widening spreads and reducing the exposure's market value. |
| **6. Country / Sovereign Risk** | Risk tied to a borrower's home country—such as political instability, sovereign distress, or currency controls—that prevents otherwise willing borrowers from repaying. |
| **7. Liquidity Risk in Credit** | The inability of a bank to easily sell, offload, or hedge a credit exposure in a thin or inactive secondary market. |

### Where Credit Risk Appears Across a Bank's Books

While loans and advances constitute the largest concentration of credit risk, exposures span both the **banking book** and the **trading book**, as well as **off-balance-sheet** commitments:

- **Banking Book (On-Balance Sheet):** Retail and corporate loans and advances, corporate bonds and equities in the investment portfolio, trade financing instruments (acceptances and bills of exchange), and inter-bank placements/transactions.
- **Off-Balance Sheet Commitments:** Financial guarantees, letters of credit ($\text{LCs}$), underwriting commitments, unused credit lines, and unsettled transactions.
- **Trading Book:** Foreign exchange ($\text{FX}$) contracts, financial futures, interest rate swaps, and options—wherever a contract's mark-to-market ($\text{MTM}$) value turns positive for the bank, a counterparty default creates an immediate credit loss.

### Multi-Level Governance and the Six-Step Credit Decision Framework

Because individual loan officers cannot see portfolio-wide correlations—and individual banks cannot see system-wide exposures across the entire economy—credit risk management requires three coordinated tiers of defense. At the **individual level**, credit managers evaluate repayment capacity, structure covenants, and perfect collateral. At the **portfolio level**, risk teams enforce diversification, monitor concentration limits, and model default correlations. At the **systemic level**, central banks set regulatory exposure norms for industries and borrower groups so that excessive concentration cannot destabilize the entire banking system.

Operationally, every new credit proposal moves through a clean six-step decision framework:

1. Estimate the borrower's **$\text{PD}$**.
2. Determine the **$\text{EAD}$**.
3. Assess **$\text{LGD}$** based on collateral quality and recovery prospects.
4. Compute **$\text{EL}$** to price the risk-adjusted interest rate.
5. Verify that the facility fits within **portfolio concentration limits**.
6. Allocate sufficient **equity capital** to cover **$\text{UL}$**.

## Sources of Credit Risk in Lending

A missed payment or a Non-Performing Loan ($\text{NPL}$) is a late-stage **symptom**, not the root cause. By the time a loan officially defaults, the bank has already suffered economic damage. To protect capital, lenders must shift from reactively tracking arrears to proactively diagnosing the *sources* of credit risk during underwriting and ongoing monitoring.

We can conceptualize total credit risk as a compounding function of five interacting dimensions:

$$
\text{Credit Risk} = f(\text{Borrower},\; \text{Transaction},\; \text{Sector},\; \text{Macroeconomic},\; \text{Off-Balance Sheet})
$$

Think of a borrower's repayment capacity as a **structural dam** holding back default. The dam's integrity reflects both the borrower's ability and willingness to pay. Cracks can appear from multiple directions—internal financial weakness inside the business, poor engineering in how the loan was structured, external pressure from a cyclical industry, or systemic macroeconomic shocks. A single hairline crack may be manageable, but when cracks from multiple directions align, the dam fails catastrophically.

### 1. Borrower-Related Sources
Borrower-level risk is the baseline dimension and primarily drives **$\text{PD}$**. It splits into quantitative financial weaknesses and qualitative business/management risks:
- **Weak Financials:** Poor operating cash flow generation relative to debt-servicing obligations, high existing leverage leaving minimal shock absorption, declining profitability or shrinking operating margins, and weak or eroding net worth.
- **Business and Management Risk:** Poor management capability or weak corporate governance, overdependence on a single customer, supplier, or product line, weak competitive positioning within the industry, and diversion of borrowed funds away from the sanctioned purpose.

### 2. Transaction-Related Sources
Even a financially healthy borrower can default—or inflict heavy losses upon default—if the loan itself is poorly engineered. Crucially, transaction risk lies **entirely within the bank's control** and primarily shapes **$\text{LGD}$** and early detection:
- **Structuring Weaknesses:** Inadequate or legally unenforceable loan documentation (for instance, defective ancestral property title deeds in India that block foreclosure), deficient or illiquid collateral that is hard to value or sell, unrealistic repayment schedules misaligned with the borrower's organic cash flow cycle, and imprudent sanctioning without proper due diligence.
- **Post-Disbursement Monitoring Gaps:** Failing to track how disbursed funds are actually used, delayed recognition of Early Warning Signals ($\text{EWS}$), poor control over collateral condition and market value over time, and weak follow-up on financial covenant compliance.

### 3. Industry and Sector-Level Sources
Sectoral risk affects entire groups of borrowers simultaneously. Cyclical industries—such as real estate, textiles, or single-industry industrial towns—carry higher inherent credit risk than stable, defensive sectors. Unexpected regulatory or policy shifts targeting an industry can also abruptly raise default risk across otherwise sound accounts. Banks track this vulnerability using the **Sector Concentration Ratio**:

$$
\text{Sector Concentration Ratio} = \frac{\text{Credit Exposure to a Specific Sector}}{\text{Total Loan Portfolio}}
$$

### 4. Macroeconomic and External Sources
Systemic shocks sit outside the control of both borrower and bank, transmitting directly into borrower cash flows. Key triggers include broad economic slowdowns, interest rate hikes that inflate debt-servicing costs, exchange rate shocks (currency depreciation hurts borrowers with foreign-currency debt and local-currency revenue, whereas sudden appreciation hurts exporters), trade shocks such as abrupt export tariffs or product rejections (e.g., US tariffs hitting Indian textiles or export rejections in aquaculture/prawn farming), and "black swan" events like pandemics, natural disasters, or geopolitical conflicts. Because such shocks cannot be eliminated directly, banks model adverse scenarios (e.g., a $50\%$ drop in revenue or $50\%$ delay in cash collections) to stress-test portfolio survival.

### 5. Off-Balance Sheet and Non-Loan Sources
Guarantees and letters of credit convert into funded exposures whenever the underlying client fails to perform. Derivative contracts expose the bank to counterparty default whenever mark-to-market value turns positive in the bank's favor, while underwriting commitments can force assets onto the bank's balance sheet if market conditions deteriorate before settlement. Because these exposures do not sit visibly inside the standard loan book, they are easy to overlook yet can be equally destructive.

> [!warning] Collateral Cannot Compensate for Weak Cash Flow
> A dangerous misconception in lending is that strong collateral can make up for weak borrower cash flows. In truth, **operating cash flow is the primary source of repayment**, while collateral is merely a secondary recovery fallback. If a borrower lacks cash flow to service debt, the bank is forced into a slow, costly liquidation process—and during economic downturns, collateral values typically collapse at the exact moment defaults spike, leaving the lender under-secured.

Let us trace how multiple risk dimensions combine in practice to sink a loan.

> [!example] Example: Compounding Risk Sources in a Textile Exporter Default
> A bank sanctions a $\$5\text{ million}$ loan to a mid-sized textile exporter. At underwriting, the borrower operates on thin profit margins of $5\%$ and carries high leverage with a Total Debt-to-EBITDA ratio of $3.5\times$. The loan is structured against cancellable export orders and backed by specialized textile inventory as collateral. Subsequently, a macroeconomic shock triggers a $15\%$ domestic currency appreciation. Explain how the four dimensions of credit risk compound to drive a near-total loss for the bank.

**Solution:**

No single weakness acted alone; instead, four distinct risk dimensions aligned simultaneously:

1. **Borrower-Related Risk:** Thin margins ($5\%$) and elevated leverage ($3.5\times$ Debt/EBITDA) left the firm with virtually no financial cushion to absorb revenue or cost disruptions.
2. **Transaction-Related Risk:** Relying on *cancellable* export orders meant the repayment structure could evaporate overnight, while specialized inventory served as illiquid collateral that could not be readily sold to recover principal (pushing $\text{LGD}$ close to $100\%$).
3. **Sector Risk:** Textile exporting is inherently cyclical and highly sensitive to exchange rate competitiveness.
4. **Macroeconomic Shock:** The $15\%$ currency appreciation made the borrower's exports immediately uncompetitive abroad.

As the macro shock hit, overseas buyers cancelled their orders, the borrower's thin operating cash flows collapsed, and the bank was left attempting to liquidate specialized, illiquid textile inventory—resulting in a near-total credit loss. This demonstrates why evaluating credit through any single lens is insufficient. $\blacksquare$

### Operationalizing Controls: Checklists, Dashboards, and Fraud Safeguards

Prudent banks translate this multi-dimensional framework into systematic **pre-disbursement underwriting checklists** and **post-disbursement automated EWS dashboards** that track borrower health, covenant compliance, sector concentration, and macro indicators in real time.

When defaults stem from malafide intent or borrower fraud—such as a classic gold loan fraud where an external appraiser colludes with a borrower to pledge spurious gold—banks layer institutional safeguards onto their credit workflow. Following any fraud incident, banks conduct an internal root-cause investigation, circulate the *modus operandi* across all branches, and embed structural controls such as requiring **two randomly assigned independent valuers** above specified loan thresholds (accepting slightly longer turnaround times in exchange for fraud protection). For large corporate distress or restructuring, banks similarly mandate **two independent credit rating agency assessments** of business viability. At the industry level, banks share fraud intelligence collectively through the **Indian Banks' Association (IBA)** so that known schemes cannot be replicated across other lenders.

> [!summary] Section 3.1 Key Takeaways
> - Credit risk is the probability of borrower/counterparty default; lending exhibits **limited upside and severe downside**, demanding risk-based pricing and capital buffers.
> - **Expected Loss** ($\text{EL} = \text{PD} \times \text{EAD} \times \text{LGD}$) is priced into interest margins; **Unexpected Loss ($\text{UL}$)** is absorbed by equity capital.
> - Portfolio risk depends critically on **default correlations** (which spike in downturns), **migration risk**, and **concentration risk**, spanning seven risk types across banking, trading, and off-balance-sheet books.
> - NPLs are symptoms; effective underwriting diagnoses **borrower, transaction, sector, macroeconomic, and off-balance-sheet** root causes while treating cash flow—not collateral—as the primary repayment source.

---

# 3.2 Loan Classification and Impairment

Suppose a borrower who has paid every installment faithfully for two years suddenly misses a payment. Should the bank immediately declare the loan bad, or wait in case it was a temporary hiccup? Historically, when banks relied on subjective management judgment, some concealed deteriorating accounts to flatter their reported profits while others acted overly conservatively.

To ensure transparency and comparability across the banking system, regulators—including the **Reserve Bank of India (RBI)** through its **IRAC Norms** (*Prudential Norms for Income Recognition, Asset Classification, and Provisioning*) and international bodies under Basel III and IFRS/Ind AS—replaced discretion with strict, objective, calendar-based rules. Internationally, India's concept of a Non-Performing Asset aligns closely with an **impaired asset** under IFRS, defined as an asset for which objective evidence indicates the bank cannot collect all amounts due under the original contract.

## Standard Assets vs. Non-Performing Assets (NPAs)

Loan classification is far more than a bookkeeping label—it is the **master switch** controlling three vital financial outcomes: (1) **income recognition**, (2) **provisioning requirements**, and (3) **capital adequacy**.

> [!abstract] Definition: Standard Asset
> A **standard asset** is a performing loan that does not disclose any problems and does not carry more than the normal risk attached to the borrower's business. Interest and principal are serviced as agreed, and neither the bank nor an RBI inspection has downgraded it. Even healthy standard assets attract a small general provision to account for inherent, unseen portfolio risk.

When does a healthy standard asset cross the line into impairment?

> [!abstract] Definition: Non-Performing Asset (NPA)
> An asset becomes a **Non-Performing Asset (NPA)** when it ceases to generate income for the bank. Under RBI's objective prudential norms, NPA triggers are tailored to the operating mechanics of each credit product:
> - **Term Loans & Bills Purchased/Discounted:** Interest and/or installment of principal remains overdue for **more than $90$ days**.
> - **Overdraft ($\text{OD}$) / Cash Credit ($\text{CC}$) Accounts:** The revolving account remains **"out of order"** for more than $90$ days (meaning the outstanding balance stays continuously above the sanctioned limit/drawing power, or there are insufficient credits/deposits to cover debited interest).
> - **Agricultural Crop Loans:** Tied to harvest cycles rather than calendar quarters—overdue for **two crop seasons** for short-duration crops, or **one crop season** for long-duration crops.

The $90$-day rule is a global benchmark shared across India, the United States, and the Euro area. Because agricultural borrowers generate cash only after harvest, the crop-season exemption prevents banks from prematurely declaring farmers non-performing during the growing season. Note also that while $90$ days is the regulatory floor, banks may enforce stricter *internal* risk triggers—for instance, flagging credit card delinquencies within $30$ days for heightened risk action.

Let us verify how the $90$-day clock works in practice—and why partial payments cannot game the system.

> [!example] Example: The 90-Day Classification Trigger on a Term Loan
> A bank sanctions a ₹5 crore term loan on January 1 with quarterly interest installments of ₹15 lakh due at the end of each quarter. The borrower misses the first interest payment due on March 31 and makes no subsequent payment through June. Trace the overdue status across April, May, and June, and determine when the loan transitions to an NPA.

**Solution:**

March 31 is the due date (Day $0$ of the overdue count). If the payment remains unpaid:
- By **April 30**, $30$ days have elapsed (still Standard, flagged for monitoring).
- By **May 31**, $61$ days have elapsed (still Standard, heightened monitoring).
- By **June 29**, $90$ days have elapsed since the March 31 due date (the $89$-day monitoring window has concluded, with Day $90$ reached as unpaid).
- Once the payment remains unpaid beyond $90$ days—on **June 30 / effective July 1**—the regulatory boundary is crossed and the entire ₹5 crore term loan automatically flips from a **Standard Asset** to a **Non-Performing Asset (NPA)**. (Similarly, an installment due on January 1 that stays unpaid past $90$ days becomes an NPA by April 1.) $\blacksquare$

What if a struggling borrower makes a partial payment midway through the $90$-day window to buy time?

> [!example] Example: Partial Payments and the Overdue Clock
> A borrower owes a scheduled installment of ₹1,00,000 on a term loan. On Day $75$ of being overdue, the borrower pays ₹50,000 (half of the overdue amount). Does this payment reset the $90$-day overdue clock? What happens if the remaining ₹50,000 is not paid by Day $90$?

**Solution:**

**No—a partial payment does not reset the $90$-day clock.** Under RBI prudential rules, an account is classified as NPA even if interest or principal charged is only partly serviced. Because ₹50,000 remains overdue from the original due date, the clock continues ticking without interruption. If the borrower fails to clear the remaining ₹50,000 by Day $90$, the **entire loan** is automatically classified as an NPA. Only full settlement of *all* overdue installments resets the clock and restores a clean standard status. $\blacksquare$

### Special Mention Accounts (SMAs): The Early Warning Zone

Because crossing Day $90$ triggers immediate profit and capital shocks, banks cannot afford to wait passively until default is finalized. Between a healthy performing loan and an NPA lies the **early warning zone**, formalized by regulators as **Special Mention Accounts (SMAs)**. These accounts exhibit incipient stress—minor repayment delays, emerging operational weaknesses, or documentation gaps—while the underlying business may still be viable. Early flagging enables banks to intervene, tighten monitoring, or restructure terms before the $90$-day cliff is breached.

| SMA Subcategory | Overdue Duration | Supervisory / Risk Purpose |
| :--- | :--- | :--- |
| **SMA-0** | $1$ to $30$ days | First alert of payment delay or incipient stress; triggers borrower outreach and account review. |
| **SMA-1** | $31$ to $60$ days | Persistent delinquency; intensifies monitoring and cash-flow scrutiny. |
| **SMA-2** | $61$ to $90$ days | Final intervention window before automatic NPA classification; prompts restructuring or corrective action. |

### Income Recognition Shift: From Accrual to Cash Basis

The single most immediate accounting consequence of NPA classification is a mandatory pivot in **income recognition**:

- **Standard Assets (Accrual Basis):** Banks record interest income as it accumulates over time, regardless of whether cash has physically arrived.
- **NPAs (Cash Basis):** The instant a loan crosses into NPA status, accrual accounting stops. Interest income may be booked **strictly when actual cash is collected**. Furthermore, any interest previously accrued and credited to income in earlier periods that remains unrealized **must be immediately reversed**. This prevents banks from inflating reported profits with phantom paper income.

In day-to-day banking operations, this does not mean the bank forgives interest during recovery. Once an account turns NPA, it shifts off the main income-accruing ledger into a **shadow (subsidiary/sundry) ledger**. While the bank issues legal notices (such as SARFAESI notices), seizes collateral, and prepares an auction—a process that may take a year and a half or more—the system continues tracking normal interest, compound interest, principal, and recovery expenses (appraisal fees, legal charges, auction costs) inside the shadow account without booking them as revenue. Suppose total accumulated dues in the shadow ledger reach ₹1 crore and the seized house auctions for ₹1.20 crore: the bank transfers ₹1 crore from the auction proceeds through the shadow ledger back into the main ledger to settle principal, costs, and realized cash interest, and refunds the remaining ₹20 lakh surplus to the borrower.

> [!warning] Three Common Misconceptions About NPAs
> 1. **Government-Guaranteed Loans Are Exempt from NPA Status:** *False.* Even if a loan carries a sovereign or state guarantee, it still turns NPA after $90$ days overdue and must switch to cash-basis income recognition with unrealized interest reversed. The guarantee reduces provisioning requirements, **not** NPA classification.
> 2. **Banks Can Delay Classification While Renegotiating:** *False.* The $90$-day trigger is strictly objective, automatic, and mandatory; management has zero discretion to hold back classification out of optimism or ongoing talks.
> 3. **NPAs Generate Zero Income:** *False.* NPAs can still generate recognized income—just strictly on a **cash basis** as and when actual payments are collected.

## Stages of Impairment: Substandard, Doubtful, and Loss Assets

Once a loan crosses into the NPA pile, is a loan overdue by $91$ days economically identical to a loan that has not seen a single rupee in three years? Obviously not. Treating all NPAs as a uniform bucket hides massive differences in recovery odds and distorts financial reporting.

As time passes without repayment, **time itself becomes the strongest statistical signal of decay**: the longer an account stays non-performing, the lower the probability of full recovery. Accordingly, RBI requires banks to further dissect NPAs into **three progressive stages of impairment**—each driving progressively steeper provisioning charges so that banks recognize losses gradually rather than carrying dead loans near face value until an abrupt collapse.

> [!abstract] Definition: Substandard Asset
> A **substandard asset** is an asset that has remained an NPA for a period of **$12$ months or less**. It exhibits well-defined credit weaknesses that jeopardize repayment, and the borrower's net worth or collateral value is insufficient to fully assure recovery. There is a distinct possibility of loss if weaknesses go uncorrected, though the business may still be viable and recovery remains plausible (illustrative recovery probability around $70\%$).

> [!abstract] Definition: Doubtful Asset
> A **doubtful asset** is an asset that has remained in the substandard category for a period of **$12$ months** (i.e., beyond $12$ months as an NPA). It carries all the weaknesses of a substandard asset with an added qualitative shift: based on currently known facts, full collection or liquidation is **highly questionable and improbable**. Because recovery probability continues decaying over time, doubtful assets are subdivided into three age-based sub-stages:
> - **D1 (Doubtful up to $1$ year)**
> - **D2 (Doubtful for $1$ to $3$ years)**
> - **D3 (Doubtful beyond $3$ years)**

> [!abstract] Definition: Loss Asset
> A **loss asset** is an asset where loss has been formally identified by the **bank itself, internal or external auditors, or an RBI inspection**, even if the amount has not yet been fully written off. It is considered uncollectible and of such little value that continuing to carry it as a bankable asset is unwarranted, even though some negligible salvage or recovery value may theoretically remain.

Notice a crucial procedural distinction: moving from Standard to Substandard, and from Substandard through D1, D2, and D3, happens **automatically with the passage of time** (unless upgraded via full recovery or qualifying restructuring)—banks cannot freeze the clock. By contrast, classification as a **Loss Asset** is *not* merely automatic; it requires formal identification by the bank, auditors, or RBI inspectors, and can even occur immediately without waiting years if fraud or severely botched collateral valuations prove the exposure unrecoverable (e.g., collateral valued at ₹1.5 crore for a ₹1 crore loan turns out to be worth only ₹25 lakh).

Let us trace a corporate loan through the complete impairment lifecycle.

> [!example] Example: Automatic Time-Based Impairment Progression
> A ₹10 crore corporate term loan granted to a manufacturing firm stops performing and officially turns NPA on **April 1, 2023**. Assume restructuring attempts fail and the account remains unresolved through April 2027. Trace its exact asset classification at each milestone and state what triggers its transition into the final impairment category.

**Solution:**

The loan progresses mechanically across impairment tiers as time elapses:

1. **April 1, 2023 – March 31, 2024 (Substandard):** Having remained an NPA for $12$ months or less, the ₹10 crore loan is classified as **Substandard**. The bank actively explores restructuring to revive the account.
2. **April 1, 2024 – March 31, 2025 (Doubtful — D1):** Having stayed in the substandard category for $12$ full months, the loan automatically escalates to **Doubtful (D1: up to $1$ year)**.
3. **April 1, 2025 – March 31, 2027 (Doubtful — D2):** Remaining unresolved beyond one year in the doubtful category, it automatically moves into **Doubtful (D2: $1$ to $3$ years)**.
4. **April 1, 2027 onward (Doubtful — D3):** Having remained an NPA for four full years (three full years as doubtful), the account enters **Doubtful (D3: beyond $3$ years)**.
5. **Transition to Loss Asset:** If the bank's recovery team, auditors, or RBI inspectors formally determine that the remaining collateral is unrecoverable and the loan is uncollectible, it is reclassified as a **Loss Asset**, writing down its net book value to zero (via $100\%$ provisioning or full write-off). $\blacksquare$

### International Parallels and Global Three-Stage Alignment

India's staged impairment taxonomy mirrors global prudential standards closely. Many international jurisdictions classify troubled credit into five parallel buckets: **Special Mention** (inherently weak, not yet threatening liquidation), **Substandard** (well-defined weaknesses jeopardizing debt), **Doubtful** (full recovery highly questionable), **Loss** (identified losses to be charged off), and **Partially Charged-Off Loans** (where collateral covers only part of the exposure, so the secured slice is retained and the unsecured slice is written off).

Likewise, under global Basel III / IFRS 9 accounting frameworks, banks apply a **three-stage impairment model** that maps cleanly onto Indian categories:

| Global Stage (Basel III / IFRS 9) | Credit Risk Condition | Equivalent RBI / Indian Category |
| :--- | :--- | :--- |
| **Stage 1** | Low credit risk (performing as contracted) | Standard Assets |
| **Stage 2** | Significant increase in credit risk | Special Mention Accounts (SMA) / Early Substandard |
| **Stage 3** | Fully credit-impaired assets | Doubtful (D1–D3) and Loss Assets |

> [!summary] Section 3.2 Key Takeaways
> - **Standard assets** perform on schedule and recognize interest on an **accrual basis**; **NPAs** (generally $>90$ days overdue, OD/CC out of order $>90$ days, or $1$–$2$ crop seasons for agriculture) switch immediately to **cash-basis** recognition with reversal of previously accrued unrealized interest.
> - Partial payments **never** reset the $90$-day clock; **SMA-0 ($1$–$30$d), SMA-1 ($31$–$60$d), and SMA-2 ($61$–$90$d)** provide the structured early-intervention window.
> - Unresolved NPAs escalate automatically over time from **Substandard ($\le 12$ months)** to **Doubtful (D1: $\le 1$ yr, D2: $1$–$3$ yrs, D3: $>3$ yrs)**, while **Loss Assets** are formally identified by the bank, auditors, or RBI.

---

# 3.3 Provisioning Norms, Write-Offs, and Financial Statement Impact

Suppose a bank reports ₹500 crore in operating profit, yet ₹250 crore of its loans are visibly distressed and unlikely to be repaid in full. If the bank reported the entire ₹500 crore as net profit and distributed dividends, its balance sheet would present a dangerous illusion—and depositors could be left unprotected when those loans eventually collapse. To prevent financial distortion and smooth out balance-sheet shocks, regulators enforce strict **provisioning norms** and govern how banks execute **write-offs**.

## Regulatory Provisioning Norms and Mechanisms

> [!abstract] Definition: Loan Loss Provision
> A **provision** is a mandatory charge set aside out of current profits to absorb expected credit losses on loans. Unlike a write-off, provisioning keeps the loan on the bank's balance sheet while recovery efforts continue, ensuring financial statements reflect economic reality rather than inflated paper profits.

Under RBI's IRAC framework, provisioning operates like a **rising staircase**: as an asset deteriorates across classification stages, the bank must progressively set aside larger slices of profit. This sequential buildup shields the bank from taking an abrupt $100\%$ hit in a single quarter.

### Escalating RBI Provisioning Schedule

| Asset Category | Sub-Category / Condition | Minimum Required Provision Rate | Key Regulatory Notes |
| :--- | :--- | :--- | :--- |
| **Standard Assets** | Agriculture & SMEs | $0.25\%$ | General provision for inherent portfolio risk; held as a separate contingent provision (**not** deducted from Gross NPA to compute Net NPA). |
| **Standard Assets** | General / Other Standard Advances | $0.40\%$ | Updated general norm (historically $0.25\%$); range across standard sectors is $0.25\%$–$1.00\%$. |
| **Standard Assets** | Commercial Real Estate (CRE) | $1.00\%$ | Higher buffer reflecting elevated market volatility. |
| **Substandard Assets** | Secured Exposures (Base Rate) | $15\%$ of total outstanding | Applies while NPA $\le 12$ months. |
| **Substandard Assets** | Unsecured Exposures | $25\%$ of total outstanding | Base $15\%$ + additional $10\%$ penalty. An exposure is deemed **unsecured** if realizable security value is $\le 10\%$ of outstanding exposure. |
| **Substandard Assets** | Infrastructure (Escrow-Backed) | $20\%$ of total outstanding | Concessional rate for infrastructure loans with escrow-backed cash flows (instead of $25\%$). |
| **Doubtful Assets** | Unsecured Portion (All Sub-Stages) | $100\%$ of unsecured portion | Applies immediately to any portion not covered by realizable security value. |
| **Doubtful Assets** | Secured Portion — **D1** ($\le 1$ yr) | $25\%$ of secured portion | Recovery odds decline as time in doubtful increases. |
| **Doubtful Assets** | Secured Portion — **D2** ($1$–$3$ yrs) | $40\%$ of secured portion | Steeper step-up encourages active resolution. |
| **Doubtful Assets** | Secured Portion — **D3** ($>3$ yrs) | $100\%$ of secured portion | Full coverage mandated after 3 years in doubtful. |
| **Loss Assets** | Identified Uncollectible / Fraud | $100\%$ (or complete write-off) | No partial provisioning permitted; full loss recognized immediately. |

Notice the split logic for **Doubtful Assets**: the bank first separates the loan into its **unsecured portion** (not backed by realizable collateral value), which immediately attracts a $100\%$ provision, and its **secured portion**, which steps up from $25\%$ (D1) to $40\%$ (D2) to $100\%$ (D3). Also note that during the $0$–$90$ day SMA window, no NPA-specific provision is mandated because the account can still cure back to standard status.

Let us see how sequential provisioning smooths the profit hit across years on a real loan.

> [!example] Example: Sequential Provisioning on a Defaulted Housing Loan
> A bank holds a ₹1 crore fully secured housing loan that turns NPA and remains unresolved through D3 while legal possession and auction proceedings drag on. Compute the total cumulative provision and the incremental provision charged to profit at each NPA stage (Substandard, D1, D2, and D3).

**Solution:**

Because the loan is fully secured, provisioning escalates smoothly along the secured staircase:

- **Substandard (Day $91$ to $12$ months):** Required rate is $15\%$. Cumulative provision is ₹15 lakh; incremental charge is ₹15 lakh.
- **Doubtful D1 (Year $1$ in doubtful):** Required rate is $25\%$. Cumulative provision is ₹25 lakh; incremental charge is ₹10 lakh ($25 - 15$).
- **Doubtful D2 (Years $1$–$3$ in doubtful):** Required rate is $40\%$. Cumulative provision is ₹40 lakh; incremental charge is ₹15 lakh ($40 - 25$).
- **Doubtful D3 (Beyond $3$ years in doubtful):** Required rate is $100\%$. Cumulative provision is ₹100 lakh (₹1 crore); incremental charge is ₹60 lakh ($100 - 40$).

By the end of D3, the entire ₹1 crore exposure has been absorbed out of profits in stages, allowing the bank to cleanly write off the asset and adjust the existing provision without destabilizing its balance sheet in a single period. $\blacksquare$

### Floating Provisions and Accelerated Provisioning

Beyond standard stage-based provisions, regulators use two specialized tools to reinforce prudence and honesty:

- **Floating Provisions:** Extra, discretionary provisions voluntarily built up by a bank during good economic times. They cannot be used casually to smooth quarterly earnings; they may be drawn down **only in genuinely extraordinary circumstances** (such as a market-wide meltdown or major systemic credit shock) with explicit **Board and regulatory approval**.
- **Accelerated Provisioning:** A punitive, higher-than-normal provisioning requirement imposed by regulators when a bank conceals an account's true stress, delays reporting delinquencies, or backtracks on an agreed restructuring plan. It acts as a sharp financial deterrent against "evergreening" or hiding bad loans.

### Provisioning Coverage Ratio (PCR)

How do regulators and analysts gauge at a glance how well cushioned a bank is against its existing bad-loan pile? They examine the **Provisioning Coverage Ratio (PCR)**.

> [!abstract] Definition: Provisioning Coverage Ratio (PCR)
> The **Provisioning Coverage Ratio (PCR)** measures the proportion of a bank's Gross NPAs already covered by specific and floating provisions:
> $$
> \text{PCR} = \frac{\text{Specific Provisions} + \text{Floating Provisions}}{\text{Gross NPAs}} \times 100\%
> $$
> In India, the RBI mandates that banks maintain a **PCR of not less than $70\%$**.

Strategically, PCR acts as a **countercyclical buffer**: it compels banks to accumulate strong provisioning cushions during economic booms (when profits are high and defaults are low) so they enter inevitable downturns already insulated against severe credit losses.

> [!example] Example: Provisioning Coverage Ratio Calculation (Bank Z)
> Bank Z reports Gross NPAs of ₹1,000 crore. Against these bad loans, it holds ₹700 crore in specific provisions and an additional ₹50 crore in floating provisions. Compute Bank Z's PCR and evaluate whether it complies with RBI's regulatory norm.

**Solution:**

First, sum specific and floating provisions:

$$
\text{Total Provisions} = 700 + 50 = 750\text{ crore}
$$

Next, divide by Gross NPAs:

$$
\text{PCR} = \frac{750}{1{,}000} \times 100\% = 75\%
$$

Because $75\% \ge 70\%$, Bank Z comfortably exceeds the RBI's minimum $70\%$ PCR floor, leaving only $25\%$ (₹250 crore) of its Gross NPAs unprotected by provisions. $\blacksquare$

## Write-Offs, Tax Asymmetry, and Post-Write-Off Recovery

When a loan has deteriorated beyond realistic recovery, a bank faces a pivotal accounting choice: continue holding a $100\%$ provision on the balance sheet, or execute a **write-off**?

> [!abstract] Definition: Loan Write-Off
> A **write-off** permanently removes an unrecoverable loan from the bank's active loan book and balance sheet, recognizing it outright as an accounting loss.

A widespread public misconception—often echoed in news headlines—is that writing off a loan means the bank has "forgiven" the debt and let the borrower walk away. **This is completely false.** Writing off a loan is purely an accounting derecognition from the active balance sheet; the borrower's legal obligation does *not* vanish. Banks move written-off accounts into a separate memorandum/recovery pool and continue pursuing full legal recovery.

What happens if the bank later succeeds in recovering money from a written-off account? Those proceeds flow directly into the bank's **Other Income (Non-Interest Income)** under the line item *"Recovery from Written-Off Accounts"* (for example, major lenders like SBI routinely book thousands of crores—such as ₹1,500 crore in a reporting period—under this head). Because that recovery boosts Profit Before Tax, **the bank must pay corporate tax on recovered funds**—you cannot claim a tax deduction on write-off today and escape tax when cash comes back tomorrow.

### The Crucial Tax Asymmetry: Provisions vs. Write-Offs

Even though the underlying economic loss is identical whether a bank provisions a bad loan or writes it off (the money is uncollected either way), Indian tax law treats the two mechanisms very differently:

- **NPA Provisions are NOT tax-deductible:** Taxable income is computed *before* deducting the NPA provision.
- **Loan Write-Offs ARE tax-deductible:** A write-off reduces taxable income rupee-for-rupee, generating an immediate **tax shield** equal to $\text{Write-Off} \times \text{Tax Rate}$.

For every ₹100 crore of bad debt at a $30\%$ corporate tax rate, holding a ₹100 crore provision imposes a full ₹100 crore after-tax hit on the bank. Writing off that ₹100 crore, however, generates a ₹30 crore tax shield, lowering the net after-tax cost to just ₹70 crore—preserving ₹30 crore of retained earnings and core equity capital!

Naturally, you might wonder: why don't banks write off every NPA on Day $91$ to harvest tax savings? Two strict guardrails prevent abuse: (1) **Income Tax regulations** cap and govern what write-offs qualify as deductible, and (2) **RBI and auditors** closely scrutinize write-offs—banks must formally establish that recoverability is genuinely impaired before writing an asset off.

Let us verify this tax asymmetry numerically using Bank Y.

> [!example] Example: Tax Asymmetry of Provisioning vs. Write-Off (Bank Y)
> Bank Y generates a Profit Before Provisions (operating profit) of ₹500 crore and faces a corporate tax rate of $30\%$. It must absorb ₹250 crore in NPA charges this year. Compare three scenarios:
> - **Baseline (No NPA):** Zero provisions or write-offs.
> - **Option 1 (Full Provision):** Provide the entire ₹250 crore for NPAs.
> - **Option 2 (Provision + Write-Off):** Provide ₹200 crore and write off ₹50 crore.
>
> Compute Profit Before Tax ($\text{PBT}$), Taxable Income, Tax Liability, and Profit After Tax ($\text{PAT}$) under each scenario, and quantify the net capital benefit of Option 2 over Option 1.

**Solution:**

Let us evaluate each scenario step by step:

| Metric (₹ crore) | Baseline (No NPA) | Option 1: ₹250 cr Provision | Option 2: ₹200 cr Provision + ₹50 cr Write-Off |
| :--- | :---: | :---: | :---: |
| **Profit Before Provisions** | $500$ | $500$ | $500$ |
| **Less: Provision for NPAs** | $0$ | $(250)$ | $(200)$ |
| **Less: Loan Write-Off** | $0$ | $0$ | $(50)$ |
| **Profit Before Tax ($\text{PBT}$)** | $500$ | $250$ | $250$ |
| **Taxable Income** *(Provisions non-deductible; write-off deductible)* | $500$ | $500$ | $500 - 50 = 450$ |
| **Less: Corporate Tax ($30\%$)** | $(150)$ | $(150)$ | $(135)$ |
| **Profit After Tax ($\text{PAT}$)** | **$350$** | **$100$** | **$115$** |

Two powerful insights jump straight off the table:

1. **Brutal Tax Inefficiency of Provisions:** Compared to the ₹350 crore healthy baseline, Option 1 slashes PAT down to ₹100 crore—a staggering **$71.4\%$ collapse in net profit** ($250 / 350 \approx 71.4\%$), because the bank must still pay ₹150 crore in tax on the full ₹500 crore pre-provision profit.
2. **Capital Preservation via Write-Off:** Although Option 1 and Option 2 record the exact same ₹250 crore total loss and identical ₹250 crore PBT, Option 2 saves **₹15 crore in taxes** ($30\% \times 50\text{ crore}$). That leaves Bank Y with **₹15 crore more Profit After Tax**, which flows directly into retained earnings and strengthens its core capital base without changing the underlying economic loss. $\blacksquare$

## Cascade Impact on Financial Statements, Capital Ratios, and Operations

A rising wave of NPAs never stays neatly contained inside one accounting line item—it triggers a rapid, interconnected **systemic chain reaction** across the P&L statement, balance sheet, regulatory capital ratios, and real-world lending operations:

$$
\text{Loan Turns NPA} \longrightarrow \text{Accrual Stops (P\&L Hit)} \longrightarrow \text{Tax-Inefficient Provisions} \longrightarrow \text{Tier 1 Shrinks \& RWA Rises} \longrightarrow \text{CAR Drops} \longrightarrow \text{Lending Restricted / Funding Costs Rise}
$$

### 1. Impact on the Profit & Loss Account and Balance Sheet

On the **P&L statement**, NPA classification strikes twice: top-line interest income drops immediately (as accrual stops and previously accrued unrealized interest is reversed), while non-deductible provisioning expenses directly erode net profit—capable of turning a healthy operating quarter into a tiny profit or outright loss.

On the **Balance Sheet**, accumulated NPA provisions appear as a deduction against gross loans and advances on the asset side, shrinking the net book value of the loan portfolio. On the liabilities and equity side, lower PAT reduces retained earnings, directly shrinking the bank's equity capital base. (Remember that general provisions on *standard* assets sit separately as contingent provisions and are not netted against gross advances.)

To separate the raw scale of credit trouble from the bank's remaining unprotected exposure, regulators and investors track two companion metrics:

$$
\text{Net NPA} = \text{Gross NPA} - \text{Provisions Held Against NPAs}
$$

$$
\text{Gross NPA Ratio} = \frac{\text{Gross NPA}}{\text{Gross Advances}}, \qquad \text{Net NPA Ratio} = \frac{\text{Net NPA}}{\text{Net Advances}}
$$

**Gross NPA** reveals the total raw size of defaulted loans before provisions; **Net NPA** reveals the true residual exposure that could still eat into capital if recoveries fail.

### 2. The Dual Squeeze on Capital Adequacy Ratio (CAR)

Why does a bank's Capital Adequacy Ratio fall so sharply when NPAs climb—even if the bank stops making any new loans? Look at the ratio itself:

$$
\text{CAR} = \frac{\text{Regulatory Capital (e.g., Tier 1 Capital)}}{\text{Risk-Weighted Assets (RWA)}}
$$

When loans turn non-performing, $\text{CAR}$ is squeezed from **both sides simultaneously**:
- **Shrinking Numerator:** Every rupee of provisioning expense reduces PAT and retained earnings rupee-for-rupee, directly eroding **Tier 1 capital** (the bank's core loss-absorbing buffer).
- **Expanding Denominator:** Defaulted loans represent far higher risk of loss, so regulatory frameworks assign higher effective risk weights to bad loans, inflating **$\text{RWA}$**.

Let us quantify both asset-quality ratios and this dual-squeeze effect on $\text{CAR}$.

> [!example] Example: Gross NPA, Net NPA, and Dual-Squeeze Impact on CAR
> **Part A (Asset Quality Ratios):** Bank Y has Gross Advances of ₹10,000 crore, Gross NPAs of ₹500 crore, and NPA provisions held of ₹300 crore. Calculate Net NPA, Gross NPA Ratio, and Net NPA Ratio.
>
> **Part B (Capital Adequacy Dual Squeeze):** Suppose a bank starts with Tier 1 Capital of ₹1,000 crore and Risk-Weighted Assets ($\text{RWA}$) of ₹10,000 crore. Rising NPAs force a ₹150 crore provisioning charge while higher risk weights on defaulted loans push $\text{RWA}$ up to ₹10,500 crore. Compute the initial and post-shock $\text{CAR}$ and assess the regulatory safety margin relative to the $8\%$ Basel minimum.

**Solution:**

**Part A:** Subtract provisions held from Gross NPAs and Gross Advances to obtain Net NPA and Net Advances:

$$
\begin{aligned}
\text{Net NPA} &= 500 - 300 = 200\text{ crore} \\
\text{Net Advances} &= 10{,}000 - 300 = 9{,}700\text{ crore}
\end{aligned}
$$

Now compute the two asset-quality ratios:

$$
\begin{aligned}
\text{Gross NPA Ratio} &= \frac{500}{10{,}000} \times 100\% = 5.00\% \\
\text{Net NPA Ratio} &= \frac{200}{9{,}700} \times 100\% \approx 2.06\%
\end{aligned}
$$

Thus, while $5\%$ of Bank Y's gross book is non-performing, provisions already cover $60\%$ of the trouble, leaving $2.06\%$ of net advances unprotected.

**Part B:** Compute the initial $\text{CAR}$:

$$
\text{CAR}_{\text{initial}} = \frac{1{,}000}{10{,}000} \times 100\% = 10.00\%
$$

After the ₹150 crore provisioning charge erodes Tier 1 capital to $1{,}000 - 150 = 850\text{ crore}$ and $\text{RWA}$ expands to $10{,}500\text{ crore}$, the post-shock $\text{CAR}$ drops to:

$$
\text{CAR}_{\text{post}} = \frac{850}{10{,}500} \times 100\% \approx 8.10\%
$$

In a single shock, the bank's $\text{CAR}$ plunges by $190$ basis points—leaving almost no buffer above the $8.0\%$ Basel minimum (and well below India's stricter $11.5\%$ total capital benchmark including buffers). $\blacksquare$

### 3. Operational Constraints, PCA, and Second-Order Market Effects

Once $\text{CAR}$ approaches regulatory floors, the damage spills directly into the real economy. Unable to support fresh risk-weighted assets, management must freeze credit growth—turning away even healthy small businesses—shift toward lower-risk/lower-yield exposures, sell/securitize loan portfolios to free liquidity, or raise expensive external equity capital.

If asset quality and capital deteriorate too far, regulators intervene through formal frameworks such as the RBI's **Prompt Corrective Action (PCA)**, which legally restricts fresh lending, branch expansion, and dividend payouts. Meanwhile, **second-order market effects** compound the damage: credit rating agencies downgrade the bank itself, raising the cost of attracting deposits and wholesale funding, compressing Net Interest Margins ($\text{NIMs}$), and dragging down listed share prices. This creates a **vicious negative feedback loop**: rising NPAs erode capital $\to$ lower capital restricts lending and raises funding costs $\to$ weakened credit supply slows economic activity in served sectors, potentially triggering even more defaults.

> [!warning] Two Widespread Misconceptions About Provisioning
> 1. **Provisioning Is Merely a Harmless Paper Entry:** *False.* Provisioning is a direct, rupee-for-rupee drain on retained earnings and Tier 1 capital. It depresses $\text{CAR}$, triggers credit rating downgrades, increases real cash funding costs, and curtails lending growth.
> 2. **A $100\%$ PCR Means the Bank Is Completely Unharmed:** *False.* While a $100\%$ PCR drives Net NPAs to zero and insulates depositors from immediate insolvency, achieving it means the bank has already **consumed its own equity capital** to absorb the loss—leaving its capital base weakened, fragile, and constrained against future growth or shocks.

To navigate these tightly coupled forces, bank executives apply a **four-step financial management framework**: (1) monitor both Gross and Net NPA ratios to separate raw stress from unprotected exposure, (2) model P&L hits explicitly incorporating provisioning tax inefficiency, (3) evaluate $\text{CAR}$ from both the capital numerator and $\text{RWA}$ denominator sides, and (4) strategically write off confirmed unrecoverable loans to capture the tax shield and preserve precious core capital.

> [!summary] Section 3.3 Key Takeaways
> - **Provisioning** escalates stepwise from Standard ($0.25\%$–$1\%$) to Substandard ($15\%$ secured / $25\%$ unsecured / $20\%$ escrow infrastructure), Doubtful ($100\%$ unsecured; $25\% / 40\% / 100\%$ secured across D1–D3), and Loss ($100\%$ or write-off), reinforced by **floating provisions**, **accelerated provisioning**, and RBI's **$70\%$ minimum PCR**.
> - **Write-offs** remove dead loans from the active book without surrendering legal recovery rights (later recoveries are taxed under Other Income). Because write-offs are **tax-deductible** while NPA provisions are **not**, write-offs generate a tax shield that preserves PAT and Tier 1 capital.
> - Rising NPAs compress $\text{CAR}$ via a **dual squeeze** (lower Tier 1 capital + higher $\text{RWA}$), risking **PCA** restrictions, rating downgrades, higher funding costs, and a self-reinforcing negative feedback loop.

---

# 3.4 Applied Credit Risk Analytics: Detecting Hidden Stress Before an Asset Quality Review (AQR)

*Based on the Week 3 Experiential Learning Lab (`WEEK_3_FRA_Lab_AQR_AutoencoderAnomalyDetection.ipynb`)*

In Sections 3.2 and 3.3, we saw why banks have strong short-term incentives to delay recognizing bad loans: the moment an account moves out of `"Standard"`, accrual stops, tax-inefficient provisions hit profits, and $\text{CAR}$ drops. Historically, this dynamic fed into India's **twin balance sheet problem** and prompted supervisory **Asset Quality Reviews (AQRs)**, where regulators audited bank books and forced widespread reclassifications of stressed corporate accounts that banks had continued reporting as `"Standard"`.

Can data science help a risk team detect **hidden stress inside its own `"Standard"` loan book** *before* a regulatory AQR arrives? This lab translates that real-world supervisory challenge into an **unsupervised anomaly-detection workflow**.

## Business Problem and Dataset Setup

The lab uses a simulated portfolio (`corporate_financials_preaqr.csv`) of $500$ corporate borrowers designed to replicate the real-world gap between internal bank classifications prior to an AQR and supervisory classifications afterward. Each firm is described by **six core financial ratios** capturing profitability, leverage, debt-servicing capacity, short-term liquidity, growth trajectory, and governance/promoter stress:

1. `ebitda_margin` — operating profitability cushion
2. `debt_to_ebitda` — overall financial leverage
3. `interest_coverage` — ability of operating earnings to service interest obligations
4. `current_ratio` — short-term liquidity coverage
5. `revenue_growth` — top-line business momentum
6. `promoter_pledge_pct` — percentage of promoter shares pledged (a key corporate governance and liquidity stress signal)

Alongside these six features, the dataset contains `pre_aqr_classification` (what the bank called the account *before* the review) and `post_aqr_classification` (what the full AQR determined *afterward*). Our operational objective is to look *only* at the accounts the bank currently labels `"Standard"` and flag the ones most likely to be hiding concealed credit stress.

## Unsupervised Anomaly Detection via an Autoencoder

A natural first instinct might be to train a supervised binary classifier directly on `post_aqr_classification`. Why is an **unsupervised approach** often preferable in practice? Consider a bank preparing for its **first** AQR: it does not yet possess reliable post-review ground-truth labels, and its historical internal classifications are precisely the biased labels under scrutiny. An unsupervised model requires **zero stress labels during training**, learning solely from the structure of the current `"Standard"` book, while still allowing post-hoc validation once AQR results materialize.

> [!abstract] Definition: Autoencoder and Reconstruction Error
> An **autoencoder** is a neural network trained to map its standardized input vector $\mathbf{x} \in \mathbb{R}^p$ through a narrower hidden **bottleneck layer** ($h < p$) back to itself ($\hat{\mathbf{x}} \approx \mathbf{x}$). By restricting bottleneck capacity, the network is forced to learn the dominant multivariate patterns of typical `"Standard"` firms. A firm's **reconstruction error**—measured as the Mean Squared Error (MSE) across its $p$ standardized ratios—serves as its anomaly score:
> $$
> \text{Reconstruction Error}_i = \frac{1}{p} \sum_{j=1}^{p} \left(x_{ij}^{\text{scaled}} - \hat{x}_{ij}^{\text{scaled}}\right)^2
> $$

### Plain-Language Intuition for a Credit Committee

How would you explain "reconstruction error" to senior bankers on a credit committee with no machine-learning background? Think of the autoencoder as studying hundreds of healthy `"Standard"` corporate borrowers to learn the **normal financial blueprint** of how profitability, leverage, interest coverage, liquidity, growth, and promoter pledges fit together. When we ask the model to summarize a borrower through a tight bottleneck and rebuild its six ratios from that summary, genuinely healthy firms fit the blueprint cleanly and come back with a tiny error. Firms harboring hidden stress—whose ratios violate the normal relationships of a healthy borrower—cannot be rebuilt accurately, producing a **high reconstruction error** that flags them for deep forensic credit review.

### Modeling Pipeline and Bottleneck Capacity

The lab implements this cleanly in `scikit-learn` without needing a heavy deep-learning framework:

1. **Subset Selection:** Filter the portfolio to firms with `pre_aqr_classification == "Standard"`.
2. **Feature Standardization:** Fit a `StandardScaler` on the $p = 6$ ratio features so all ratios contribute on a comparable zero-mean, unit-variance scale (preventing large-scale ratios from dominating MSE).
3. **Bottleneck Autoencoder Training:** Fit `MLPRegressor(hidden_layer_sizes=(4,), activation="tanh", alpha=1e-3, max_iter=3000, random_state=3)` using the scaled feature matrix `X_standard_scaled` as **both input and target** (the core autoencoder trick, compressing $6$ dimensions through a $4$-unit bottleneck).
4. **Scoring the Standard Book:** Predict reconstructed vectors for every `"Standard"` firm and compute per-firm row-wise MSE as `reconstruction_error`. (Scoring the same pool used for training is intentional here: we want the score to measure *"how typical is this firm relative to the Standard book overall?"*)

Notice the critical role of **bottleneck capacity**: if we expand `hidden_layer_sizes` from `(4,)` to `(6,)`—matching the $6$ input features—the autoencoder gains enough capacity to approximate an identity function, reconstructing even unusual/stressed firms with low error and degrading its anomaly-detection power.

## Evaluation Metrics and Analytical Insights

Once AQR outcomes arrive, we construct the binary validation target $\text{reclassified\_at\_aqr} = \mathbb{I}(\text{post\_aqr\_classification} \neq \text{"Standard"})$ and assess whether high-reconstruction-error `"Standard"` firms were indeed disproportionately downgraded at AQR using three diagnostics:

- **ROC-AUC (`roc_auc_score`):** Evaluates overall ranking discrimination of `reconstruction_error` in separating reclassified firms from truly healthy firms.
- **Top-Decile Reclassification Rate (Lift):** Computes the $90\text{th}$-percentile cutoff of `reconstruction_error` and compares the reclassification rate among the **top $10\%$ highest-error firms** against the **remaining $90\%$**—directly answering how effectively a credit audit team can concentrate limited review bandwidth on the riskiest decile.
- **Distributional Separation:** Overlaid normalized histograms comparing reconstruction error densities for firms that stayed `"Standard"` versus firms reclassified at AQR.

### Benchmarking Against a Naive Single-Ratio Baseline

A disciplined risk modeler never celebrates a sophisticated algorithm without benchmarking it against a simple, transparent baseline. The lab compares the autoencoder's ROC-AUC directly against ranking `"Standard"` firms by a single hand-built stress ratio: **`debt_to_ebitda`**.

> [!note] Complexity vs. Domain Signal in Credit Analytics
> A more complex multivariate model does **not** automatically outperform a simple single ratio. If hidden stress in a specific dataset—or a specific credit cycle—is driven overwhelmingly by one dominant factor (such as leverage via `debt_to_ebitda`), ranking by that single ratio can equal or beat an unsupervised autoencoder because the autoencoder spreads reconstruction capacity across all six features equally. In complex real-world corporate portfolios, however, hidden distress frequently emerges as a **multivariate combination of moderately off-kilter ratios** (e.g., gently slipping margins paired with rising promoter pledges and tightening interest coverage) that no single univariate cutoff catches on its own—making multivariate anomaly detection a powerful complement to traditional ratio screens.

> [!summary] Section 3.4 Key Takeaways
> - Banks routinely under-recognize corporate stress before an **Asset Quality Review (AQR)**; unsupervised anomaly detection identifies atypical accounts inside the `"Standard"` book without requiring prior ground-truth stress labels.
> - A bottleneck **autoencoder** (`MLPRegressor` mapping $6$ standardized financial ratios to themselves through a $4$-unit hidden layer) uses **MSE reconstruction error** to score how strongly a borrower deviates from the typical `"Standard"` financial blueprint.
> - Performance is validated post-hoc via **ROC-AUC** and **top-decile lift** and benchmarked against a naive **`debt_to_ebitda`** ranking—highlighting that model sophistication must always be tested against domain-driven baselines and bottleneck capacity carefully constrained.

---

# Skeleton Index

## 3.1 Understanding Credit Risk

### Definition, Asymmetry, and Risk Measurement

**Core Definition and Risk Management Objective**
- Define credit risk and identify the financial instruments beyond traditional loans to which it applies.
- State the overarching objective of effective credit risk management and contrast it with total risk avoidance.
- State the three-stage risk management cycle (identify, quantify, manage).

**Asymmetric Payoff Structure of Lending**
- Explain why bank lending exhibits an asymmetric payoff structure and contrast its upside and downside profile directly with equity investing.
- Explain why this payoff asymmetry necessitates disciplined risk-based pricing and continuous monitoring.

**Expected Loss (EL) vs. Unexpected Loss (UL)**
- Define Expected Loss ($\text{EL}$), write its governing formula in terms of its three core components, and explain how banks recover it economically.
- Define Probability of Default ($\text{PD}$), Exposure at Default ($\text{EAD}$), and Loss Given Default ($\text{LGD}$), and relate $\text{LGD}$ to the recovery rate.
- Explain how borrower credit scores (e.g., CIBIL bands) translate into risk premia in retail loan pricing.
- Explain why two loans extended to the exact same borrower can exhibit significantly different Expected Losses.
- **Worked Example — Expected Loss and Risk-Based Pricing on a Corporate Loan Book:** A bank extends a corporate loan portfolio with a total exposure ($\text{EAD}$) of ₹1,000 crore, an estimated one-year Probability of Default ($\text{PD}$) of $1\%$, and an expected recovery rate of $50\%$ upon default. (1) Calculate the bank's annual Expected Loss ($\text{EL}$). (2) If the bank's deposit funding cost is $7\%$ and operating overheads are $3\%$, determine the interest rate required to price in Expected Loss.
- Define Unexpected Loss ($\text{UL}$), distinguish it from Expected Loss on a credit loss distribution curve, and explain how banks cover $\text{UL}$ rather than pricing it into interest rates.
- Analyze the risk-return and capital-efficiency trade-off between lending to highly rated corporate borrowers versus lower-rated or unrated borrowers under the Standardized Approach.

### Standalone Risk, Portfolio Risk, and Credit Risk Typology

**Standalone vs. Portfolio Credit Risk**
- Distinguish standalone (single-party) credit risk from portfolio credit risk.
- Define default correlation, explain how it behaves during normal economic conditions versus severe downturns, and analyze its effect on portfolio diversification.
- Define credit migration (transition) risk and concentration risk, illustrating each with a concrete scenario.

**The Seven Types of Credit Risk**
- List and define all seven primary types of credit risk (default, counterparty, settlement, concentration, credit spread/migration, country/sovereign, and liquidity risk in credit).

**Credit Risk Across a Bank's Books and Multi-Level Governance**
- Identify where credit risk arises across the banking book, off-balance-sheet commitments, and the trading book.
- Explain why credit risk requires coordinated management across individual, portfolio, and systemic (central bank) levels.
- Outline the six-step credit decision framework from $\text{PD}$ estimation to $\text{UL}$ capital allocation.

### Sources of Credit Risk in Lending

**Root Causes vs. Symptoms and Risk Dimensions**
- Explain why an NPL is a symptom rather than a root cause, and explain the "structural dam" analogy for compounding credit risk sources.
- Categorize and detail the five primary sources of credit risk: borrower-related (financial and business/management), transaction-related (structuring and post-disbursement monitoring), industry/sector-level, macroeconomic/external, and off-balance-sheet sources.
- Map borrower-related versus transaction-related risk factors to the specific $\text{EL}$ components ($\text{PD}$ vs. $\text{LGD}$) they primarily influence.
- Define the Sector Concentration Ratio and explain its purpose.
- Critique the misconception that strong collateral can compensate for weak operating cash flow.
- **Worked Example — Compounding Risk Sources in a Textile Exporter Default:** A bank sanctions a $\$5\text{ million}$ loan to a mid-sized textile exporter with $5\%$ profit margins and $3.5\times$ Total Debt-to-EBITDA, structured against cancellable export orders and specialized textile inventory collateral. A macroeconomic shock triggers a $15\%$ domestic currency appreciation. Trace how borrower, transaction, sector, and macroeconomic risks interact to produce a near-total loss.
- Describe how banks operationalize multi-source risk controls through underwriting checklists, real-time EWS dashboards, and institutional fraud-prevention mechanisms (including independent dual valuations, independent rating assessments, and industry-wide sharing via the IBA).

## 3.2 Loan Classification and Impairment

### Standard Assets vs. Non-Performing Assets (NPAs)

**Objective Classification and Regulatory Alignment**
- Explain why regulators replaced subjective loan classification with objective rules, state the full expansion of RBI's IRAC norms, and identify the three financial outcomes controlled by loan classification.
- Explain how India's NPA framework aligns with the international accounting concept of an impaired asset under IFRS/Ind AS.
- Define a Standard Asset and explain why it still attracts a general provision.
- Define a Non-Performing Asset (NPA) and state the exact product-specific classification triggers for term loans/bills discounted, overdraft/cash credit accounts, and short- versus long-duration agricultural crop loans.
- **Worked Example — Classification Trigger on a Term Loan:** A bank sanctions a ₹5 crore term loan on January 1 with quarterly interest installments of ₹15 lakh due at the end of each quarter. The borrower misses the payment due March 31 and makes no payment through June. Trace the overdue status across April, May, and June, and determine when the loan transitions to an NPA.
- **Worked Example — Partial Payments and the Overdue Clock:** A borrower owes a scheduled installment of ₹1,00,000 on a term loan and pays ₹50,000 on Day $75$ of being overdue. Determine whether this resets the overdue clock and what occurs if the remaining balance stays unpaid at the regulatory cutoff.

**Special Mention Accounts (SMAs)**
- Define Special Mention Accounts (SMAs), explain their purpose in proactive credit management, and state the overdue day-ranges for each SMA subcategory.

**Income Recognition Shift and Common Misconceptions**
- Compare income recognition rules for Standard Assets versus NPAs, including the accounting treatment of previously accrued but unrealized interest.
- Trace the operational shadow/subsidiary ledger workflow for an NPA through collateral seizure, auction, and adjustment of surplus proceeds.
- Evaluate and refute three common misconceptions regarding NPAs (government-guaranteed advances, bank discretion during renegotiation, and whether NPAs can generate any income).

### Stages of Impairment: Substandard, Doubtful, and Loss Assets

**Progressive NPA Classification**
- Explain why NPAs are subdivided further based on duration of default and recovery likelihood.
- Define Substandard Assets, Doubtful Assets (including all age-based sub-stages), and Loss Assets, specifying the exact duration thresholds and qualitative criteria for each.
- Contrast the automatic time-based progression across Substandard and Doubtful tiers with the formal identification mechanism required for Loss Assets (including fraud or misvalued collateral cases).
- **Worked Example — Automatic Time-Based Impairment Progression:** A ₹10 crore corporate term loan turns NPA on April 1, 2023 and remains unresolved through April 2027. Trace its exact asset classification at each annual milestone and explain what triggers reclassification into the final impairment category.

**International Parallels**
- Compare RBI's impairment categories with international impaired-asset classifications (including partially charged-off loans) and map them onto the global three-stage impairment model under Basel III / IFRS 9.

## 3.3 Provisioning Norms, Write-Offs, and Financial Statement Impact

### Regulatory Provisioning Norms and Mechanisms

**Provisioning Purpose and Escalating Schedule**
- Define a loan loss provision, distinguish it from a write-off, and explain how sequential provisioning shields a bank's balance sheet.
- State the RBI provisioning norms across Standard Assets (by sector), Substandard Assets (secured, unsecured, and escrow-backed infrastructure—including the security-value threshold defining an unsecured exposure), Doubtful Assets (unsecured portion and each secured age sub-stage), and Loss Assets.
- Explain how standard asset provisions are treated when computing Net NPAs and where they sit on the balance sheet.
- **Worked Example — Sequential Provisioning on a Defaulted Housing Loan:** A ₹1 crore fully secured housing loan turns NPA and remains unresolved through the Substandard, D1, D2, and D3 stages. Compute both cumulative and incremental provisions required at each stage.
- Define and contrast floating provisions and accelerated provisioning, specifying the governance conditions or triggers for each.
- Define the Provisioning Coverage Ratio (PCR), state its regulatory minimum in India, and explain its role as a countercyclical buffer.
- **Worked Example — Provisioning Coverage Ratio Calculation (Bank Z):** Bank Z reports Gross NPAs of ₹1,000 crore, specific provisions of ₹700 crore, and floating provisions of ₹50 crore. Compute Bank Z's PCR and evaluate regulatory compliance.

### Write-Offs, Tax Asymmetry, and Post-Write-Off Recovery

**Mechanics, Recovery Rights, and Tax Rules**
- Define a loan write-off and evaluate whether writing off a loan extinguishes the borrower's legal repayment obligation.
- Explain the accounting and tax treatment of funds subsequently recovered from written-off accounts.
- Explain the tax and regulatory guardrails that prevent banks from arbitrarily writing off loans immediately upon default.
- Compare the corporate tax treatment of NPA provisions versus loan write-offs and analyze its effect on Profit After Tax, retained earnings, and core capital.
- **Worked Example — Tax Asymmetry of Provisioning vs. Write-Off (Bank Y):** Bank Y has Profit Before Provisions of ₹500 crore, a $30\%$ corporate tax rate, and ₹250 crore in NPA charges. Compare a no-NPA baseline against Option 1 (₹250 crore full provision) and Option 2 (₹200 crore provision plus ₹50 crore write-off) by computing PBT, taxable income, tax liability, PAT, and net capital preservation.

### Cascade Impact on Financial Statements, Capital Ratios, and Operations

**Financial Statement and Capital Ratio Transmission**
- Trace the end-to-end chain reaction of a rising NPA across the P&L account, balance sheet, regulatory capital ratios, lending capacity, and market funding costs.
- Define Gross NPA, Net NPA, Gross NPA Ratio, and Net NPA Ratio, explaining what each reveals about asset quality.
- Explain how rising NPAs affect the Capital Adequacy Ratio ($\text{CAR}$) simultaneously through both its numerator and denominator.
- **Worked Example — Gross NPA, Net NPA, and Dual-Squeeze Impact on CAR:** (Part A) Bank Y holds ₹10,000 crore in Gross Advances, ₹500 crore in Gross NPAs, and ₹300 crore in NPA provisions; compute Net NPA, Gross NPA Ratio, and Net NPA Ratio. (Part B) A bank starts with ₹1,000 crore in Tier 1 Capital and ₹10,000 crore in RWA; rising NPAs trigger a ₹150 crore provisioning charge and push RWA to ₹10,500 crore. Compute the initial and post-shock CAR and assess the regulatory safety margin.
- Explain how weakening CAR leads to credit contraction, RBI's Prompt Corrective Action (PCA) restrictions, credit rating downgrades, higher funding costs, and a negative macroeconomic feedback loop.
- Evaluate and refute two common misconceptions regarding provisioning (that it is merely a paper entry, and that full provision coverage leaves a bank completely unharmed).
- State the four-step executive decision framework for managing NPA impacts on profitability and capital.

## 3.4 Applied Credit Risk Analytics: Detecting Hidden Stress Before an Asset Quality Review (AQR)

### Business Problem and Dataset Setup
- Explain the supervisory context of an Asset Quality Review (AQR), its link to the twin balance sheet problem, and why banks tend to under-recognize corporate stress pre-AQR.
- Identify the six corporate financial ratios used in the AQR anomaly-detection lab and explain the credit-risk dimension each ratio captures.

### Unsupervised Anomaly Detection via an Autoencoder
- Justify why an unsupervised anomaly-detection approach can be preferable to supervised classification for a bank preparing for its first AQR.
- Define an autoencoder and reconstruction error, describe the preprocessing and architecture choices used on the `"Standard"` book, and explain reconstruction error in plain language for a non-technical credit committee.
- Analyze the effect of increasing the autoencoder's bottleneck capacity to match the input dimension on its ability to flag anomalous firms.

### Evaluation Metrics and Analytical Insights
- Describe how the unsupervised anomaly score is validated post-hoc against AQR reclassifications using ROC-AUC, top-decile reclassification lift, and distributional plots.
- Analyze the comparison between the multivariate autoencoder and a single-ratio `debt_to_ebitda` baseline, explaining the conditions under which a simple univariate ratio can outperform or underperform a multivariate anomaly detector.
