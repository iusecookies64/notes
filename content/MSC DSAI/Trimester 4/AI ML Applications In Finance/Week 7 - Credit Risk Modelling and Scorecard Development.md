In Week 6, we built our general supervised-learning playbook for financial datasets—learning how to evaluate classifiers under severe class imbalance using AUC-ROC and the Kolmogorov–Smirnov (KS) statistic, and why asymmetric financial error costs change how we choose operating thresholds. This week, we launch our first deep-dive applied vertical by putting that exact toolkit to work on banking's cornerstone problem: **credit risk modelling**. Every time a bank or non-bank lender hands out a home loan, credit card, or motorcycle loan, it is making a high-stakes bet on a future repayment stream—and a single bad bet can wipe out the razor-thin interest profit earned on dozens of good loans.

Rather than treating lending as a black-box binary classification task, the banking industry breaks credit risk into a disciplined, regulator-audited workflow that unfolds across the four sections ahead. In Section 7.1, we unpack the economics of how lenders earn and lose money, why banks decompose loss into three specialized parameters—Probability of Default ($\text{PD}$), Loss Given Default ($\text{LGD}$), and Exposure at Default ($\text{EAD}$)—and how models evolve across a loan's full lifecycle from origination to collections. Section 7.2 introduces banking's signature feature-engineering and screening toolkit, **Weight of Evidence ($\text{WOE}$)** and **Information Value ($\text{IV}$)**, showing how they linearize non-linear risk patterns, turn missing credit files into valuable signals, and catch hidden data leakage. In Section 7.3, we see why **logistic regression** remains the industry champion, how its abstract log-odds convert algebraically into an integer **points-based credit scorecard** via **Points to Double the Odds ($\text{PDO}$)**, and how banks monitor post-launch drift with the **Population Stability Index ($\text{PSI}$)** under evolving RBI AI governance. Finally, Section 7.4 brings every piece together in an end-to-end scorecard build for a two-wheeler lender, *RoadStar Finance*.

# 7.1 Credit Risk Fundamentals and the Credit Risk Lifecycle

## The Core Economics of Credit Risk

At its simplest, banking is a business of **financial intermediation**—acting as the middleman that pools money from savers and investors (who want safe returns on their deposits or bonds) and channels those funds to households and businesses who need capital today. A bank pays savers a fixed or floating rate of interest—its **cost of funds**—and lends that money out to borrowers at a higher interest rate, earning its gross revenue from the **spread** between the two rates. (Notice that **spread** is an overloaded term: in statistics, spread means dispersion like standard deviation, whereas in banking, *interest spread* or *net interest margin* is the percentage-point gap between what a lender earns on loans and what it pays to raise funds.) Every time a lender disburses money on credit, however, it takes on **credit risk**: the risk that a borrower fails to repay principal or interest on time, leaving the bank unable to get its money back.

Why does credit risk carry such severe **asymmetric error costs** compared to ordinary classification tasks? Consider a quick back-of-the-envelope example. Suppose a bank raises deposits at $6\%$ per year, lends $₹1{,}00{,}000$ to retail borrowers at $10\%$ per year (a $4\%$ gross spread), and spends $1\%$ on branch operations, technology, and underwriting—leaving a slim **$3\%$ net margin**, or $₹3{,}000$ of annual profit on a performing $₹1{,}00{,}000$ loan. If just **one** borrower defaults completely and the bank recovers nothing, it loses the entire $₹1{,}00{,}000$ principal—instantly wiping out the full-year profit earned from more than **$33$ perfectly good loans**! Even if the bank recovers half the loan, one default still erases the profits of roughly $16$ to $17$ good customers. This extreme asymmetry between small, capped upside (interest spread) and massive downside (lost principal) is the financial engine behind everything we build this week.

To see how that exposure behaves over the life of a loan, we also need to understand how banks structure repayments. In lending, the original amount borrowed is the **principal**, the scheduled lifetime of the loan is its **tenure**, and the fee charged for borrowing is **interest**. Standard customer loans—such as home loans, auto loans, or personal loans—are priced using **compound interest** rather than simple interest (simple interest is typically reserved for rare special privileges, such as concessional staff loans offered by nationalized banks like SBI to their own employees at reduced rates). Under a standard **amortizing loan**—a loan designed so that scheduled payments gradually pay down the principal balance to zero by maturity—the borrower pays a fixed **Equated Monthly Installment (EMI)** every month.

Even though that monthly EMI rupee figure stays flat across the entire tenure, its internal split between interest and principal shifts dramatically over time. Each month, interest is calculated on the *remaining unpaid principal*; whatever slice of the EMI is left over after paying that month's interest reduces the principal balance. Think about a $20$-year home loan of $₹50{,}00{,}000$ at $8\%$ annual interest: in month $1$, the monthly interest alone is $\frac{0.08}{12} \times ₹50{,}00{,}000 \approx ₹33{,}333$, which swallows roughly four-fifths of the fixed monthly EMI (~$₹41{,}822$), leaving less than $₹8{,}500$ to chip away at principal! Because the outstanding principal declines very slowly during the early years, prepaying a loan in its first two or three years saves substantial future interest, whereas closing a $20$-year loan after year $15$ saves very little (by then, most of the interest has already been paid and each EMI is mostly principal). Crucially for credit risk modelling, this front-loaded amortization profile means that **if a borrower defaults early in the loan's life, almost the entire original principal is still outstanding and exposed to loss**.

Because both the *likelihood* of trouble and the *severity* of loss vary so dramatically across borrowers, collateral types, and points in the repayment schedule, a bank never asks only one crude question—"Will this borrower default?"—nor does it rely on a single binary classifier to decide a loan's fate. (Note also that **default** is an overloaded term: in Python and computer science, a *default* is simply a fallback parameter value like `smooth=0.5`, whereas in banking, *default* is a formal contractual and regulatory failure event—such as missing scheduled debt payments past a strict delinquency threshold like $90$ days overdue.) Instead, credit risk management breaks the problem down into three distinct quantitative questions:
1. How likely is the borrower to default?
2. If default occurs, what percentage of the outstanding balance will the lender actually lose?
3. At the exact moment default happens, how much money will still be outstanding and at risk?

Those three questions define the three universal pillars of quantitative credit risk measurement: **Probability of Default ($\text{PD}$)**, **Loss Given Default ($\text{LGD}$)**, and **Exposure at Default ($\text{EAD}$)**.

## The Three Credit Risk Parameters: PD, LGD, and EAD

### Probability of Default (PD)

The first pillar addresses the likelihood of failure itself. Whenever practitioners speak of credit scoring—and whenever we deploy the supervised classification diagnostics from Week 6 such as AUC-ROC, the KS statistic, and imbalanced-data techniques—they are working primarily on estimating $\text{PD}$.

> [!abstract] Definition: Probability of Default ($\text{PD}$)
> The **Probability of Default ($\text{PD}$)** is the likelihood that a borrower will fail to meet their contractual debt obligations within a specified time horizon (most commonly the next $12$ months for regulatory capital calculations, though scorecards can be calibrated to other horizons). Expressed as a percentage or a probability in $[0, 1]$, $\text{PD}$ is assigned to a specific borrower—or, more precisely, to the risk segment or credit-score band into which that borrower falls.

Notice that subtle practical nuance: because we can only ever observe a single binary outcome ($0$ or $1$) for any individual customer, a $\text{PD}$ model estimates the expected default rate for a homogeneous pool of borrowers sharing the same risk profile—for example, saying a borrower falls into a score band where $2\%$ of historically similar borrowers defaulted within $12$ months. Formulating default over a fixed horizon as a binary classification problem ($1 = \text{default}$, $0 = \text{non-default}$) is why every classification diagnostic and imbalance-handling concept from Week 6 feeds directly into building a strong $\text{PD}$ scorecard.

### Loss Given Default (LGD)

Knowing that a borrower might default still does not tell the bank how painful that default will be. In practice, a default rarely wipes out $100\%$ of the loan balance, because lenders frequently recover a meaningful portion of what is owed by seizing and selling pledged assets—known as **liquidating collateral**—running structured collections campaigns, or pursuing formal legal recovery.

> [!abstract] Definition: Loss Given Default ($\text{LGD}$)
> **Loss Given Default ($\text{LGD}$)** is the percentage (or fraction in $[0, 1]$) of the outstanding exposure that a lender actually ends up losing if a borrower defaults. It is the exact complement of the **Recovery Rate ($\text{RR}$)**—the fraction of the defaulted balance the lender successfully recovers net of collection and legal costs:
> $$
> \text{LGD} = 1 - \text{RR}
> $$

Reading the formula economically is straightforward: as the recovery rate $\text{RR}$ rises toward $1$, $\text{LGD}$ drops toward $0$ (almost no net loss); as $\text{RR}$ falls toward $0$, $\text{LGD}$ climbs toward $1$ (a near-total wipeout). For instance, if a lender recovers $60\%$ of the outstanding balance following a default, then $\text{LGD} = 1 - 0.60 = 0.40$ (or $40\%$). Why isn't recovery $100\%$ even when a loan is backed by an asset? Because seized assets often lose value through depreciation or distress-auction discounts, and the bank must pay repossession fees, legal bills, and recovery-agency commissions that eat into what it collects.

Because recovery depends heavily on what backs the loan, $\text{LGD}$ varies enormously between **secured** and **unsecured** lending:
- In **secured lending** (such as a home mortgage backed by real estate or a vehicle loan backed by a car or scooter), the lender holds a legal claim on physical **collateral** that can be repossessed and sold upon default, keeping $\text{LGD}$ substantially lower.
- In **unsecured lending** (such as personal loans or credit cards backed only by the borrower's promise to pay), there is no physical asset to seize, so recovery relies entirely on collections outreach or litigation, pushing $\text{LGD}$ much higher.

Consequently, estimating $\text{LGD}$ accurately is just as vital as estimating $\text{PD}$: a secured loan with a relatively high $\text{PD}$ of $6\%$ but a low $\text{LGD}$ of $15\%$ carries less expected loss per rupee than an unsecured personal loan with a lower $\text{PD}$ of $3\%$ paired with an $\text{LGD}$ of $80\%$.

### Exposure at Default (EAD)

The third pillar pins down the actual rupee (or dollar) amount sitting on the table at the moment default strikes. Here again we encounter an overloaded word: in everyday English, *exposure* refers to publicity or weather, whereas in banking, **exposure** means the total monetary balance currently owed by a borrower—and therefore at risk of loss—if they default right now.

> [!abstract] Definition: Exposure at Default ($\text{EAD}$)
> **Exposure at Default ($\text{EAD}$)** is the total monetary amount outstanding—and therefore at risk of loss—at the specific moment a borrower defaults.

How difficult it is to estimate $\text{EAD}$ depends strongly on the mechanics of the credit product:
- **Amortizing Term Loans:** For a standard term loan with a fixed repayment schedule (such as a two-wheeler loan, car loan, or home mortgage), $\text{EAD}$ is relatively straightforward to project because the scheduled remaining principal balance at any future month is largely known in advance from the amortization table.
- **Revolving Credit Facilities:** For open-ended products like credit cards or business lines of credit—where the customer can repeatedly borrow, repay, and borrow again up to a pre-approved limit—$\text{EAD}$ is far harder to estimate. Suppose a cardholder has a $₹2{,}00{,}000$ credit limit and currently carries only a $₹40{,}000$ balance. If they lose their job and enter financial distress, they may aggressively spend the remaining $₹1{,}60{,}000$ of their unused limit on groceries, bills, or cash advances before finally defaulting—pushing actual $\text{EAD}$ close to $₹2{,}00{,}000$, five times today's balance! Because distressed borrowers dynamically draw down unused credit lines before defaulting, estimating how much of the undrawn limit converts into debt (a quantity banks model via specialized utilization or credit-conversion frameworks) makes revolving $\text{EAD}$ its own dedicated modelling discipline, separate from $\text{PD}$ and $\text{LGD}$.

## The Expected Loss Equation and Modular Modelling

Once $\text{PD}$, $\text{LGD}$, and $\text{EAD}$ have been estimated separately, they multiply together into the single foundational equation of modern quantitative credit risk management.

> [!theorem] The Expected Loss Equation
> For an individual credit facility, the **Expected Loss ($\text{EL}$)**—the average monetary loss the lender anticipates over the specified horizon—is given by the product of the three risk parameters:
> $$
> \text{EL} = \text{PD} \times \text{LGD} \times \text{EAD}
> $$
> Across a portfolio (or **loan book**) of $N$ loans, total portfolio expected loss is obtained by summing the individual expected losses:
> $$
> \text{EL}_{\text{portfolio}} = \sum_{i=1}^{N} \text{PD}_i \times \text{LGD}_i \times \text{EAD}_i
> $$

Check the units to build instant intuition: $\text{PD}$ is a dimensionless probability (chance that default happens), $\text{LGD}$ is a dimensionless fraction (proportion of the balance lost *given* default happens), and $\text{EAD}$ is a rupee amount (balance at risk when default happens). Multiplying all three yields the probability-weighted average rupee loss on that loan—and notice that raising any one of the three factors increases $\text{EL}$ proportionally, whereas driving any single factor to zero drives $\text{EL}$ to zero. (Note another overloaded term here: a bank's **loan book** is not a physical binder; it is simply the bank's active portfolio of loans recorded on its accounting balance sheet.)

Why does this deceptively simple equation sit at the center of global banking? First, summed across thousands or millions of loans, $\text{EL}_{\text{portfolio}}$ governs how much money a bank must set aside in advance as **provisions** (or **loan-loss reserves**) to absorb the *average* losses expected in normal business, and feeds directly into international **Basel** regulatory capital frameworks—the global banking rules that require lenders to hold rigorous, consistent buffers not just for *expected* losses (covered by pricing and reserves) but also extra equity **regulatory capital** to survive *unexpected* surges in defaults during recessions. Second, at the individual customer level, $\text{EL}$ drives **loan structuring and risk-based pricing**: deciding how much credit to **sanction** (formally approve), what tenure to offer, and what interest rate to charge. That is why two applicants walking into the same bank for the exact same product can be offered noticeably different interest rates depending on their credit scores, repayment histories, and existing relationship with the lender—the riskier borrower's higher expected loss has to be priced into a wider interest spread.

A natural data-science question arises right away: if $\text{EL}$ is the monetary quantity the bank ultimately cares about, why not skip all three components and train a single end-to-end regression model (say, a gradient boosted tree) to predict final rupee loss directly? Banks almost universally reject that monolithic shortcut because each of the three parameters is governed by fundamentally different economic drivers and data:
- **$\text{PD}$** is driven by the *borrower's* creditworthiness, income stability, debt burden, and past repayment discipline.
- **$\text{LGD}$** is driven by *asset and recovery mechanics*—collateral type and depreciation, whether the loan is secured or unsecured, and the effectiveness of collections and legal recovery processes.
- **$\text{EAD}$** is driven by *product mechanics*—deterministic amortization schedules for term loans versus borrower credit-line utilization behaviour for revolving facilities.

Modelling $\text{PD}$, $\text{LGD}$, and $\text{EAD}$ as three separate, modular models and combining them via $\text{EL} = \text{PD} \times \text{LGD} \times \text{EAD}$ yields predictions that are far more accurate (because each model learns from the exact features and sample relevant to its mechanism—for instance, $\text{LGD}$ is trained only on defaulted loans!) and vastly more transparent, auditable, and actionable for regulators and risk committees than a single black-box loss predictor. Let us trace two quick numerical examples to see the Expected Loss equation in action.

> [!example] Example: Single-Loan Expected Loss Calculation
> A bank holds a partially secured loan with a current outstanding exposure of $₹10{,}00{,}000$ ($10\text{ lakh}$ rupees). Based on the borrower's risk profile, the bank estimates a $12$-month $\text{PD}$ of $3\%$. Based on historical recovery experience on similar collateral, the bank expects to recover $60\%$ of the exposure if default occurs. Compute the loan's $\text{LGD}$ and Expected Loss ($\text{EL}$).

**Solution:**
First, we convert the expected recovery rate $\text{RR} = 0.60$ into $\text{LGD}$, which tells us what fraction of the exposure remains unrecovered after liquidation and collections:
$$
\text{LGD} = 1 - \text{RR} = 1 - 0.60 = 0.40 \quad (40\%)
$$
Next, we substitute $\text{PD} = 0.03$, $\text{LGD} = 0.40$, and $\text{EAD} = ₹10{,}00{,}000$ into the Expected Loss equation:
$$
\begin{aligned}
\text{EL} &= \text{PD} \times \text{LGD} \times \text{EAD} \\
          &= 0.03 \times 0.40 \times ₹10{,}00{,}000 \\
          &= ₹12{,}000
\end{aligned}
$$
Economically, the bank will not literally lose $₹12{,}000$ on this one customer—with $97\%$ probability it loses $₹0$, and with $3\%$ probability it defaults and loses $₹4{,}00{,}000$ ($40\%$ of $₹10\text{ lakh}$). Averaged across a large pool of identical loans, however, the bank expects to lose $₹12{,}000$ per loan over the next $12$ months, and summing this figure across every loan in the portfolio establishes the reserve baseline required under frameworks like Basel. $\blacksquare$

> [!example] Example: Expected Loss on a Partially Amortized Term Loan
> Suppose a bank sanctions a $₹10{,}00{,}000$ term loan to a borrower with an estimated $\text{PD}$ of $4\%$ and an estimated $\text{LGD}$ of $45\%$. After paying EMIs regularly for roughly $1.5$ years, the borrower begins to default when the remaining outstanding principal is $₹8{,}00{,}000$. Compute the Expected Loss based on this exposure at default.

**Solution:**
Here, the original sanctioned amount was $₹10{,}00{,}000$, but because the borrower paid EMIs for $1.5$ years prior to default, amortization reduced the unpaid principal still sitting at risk when default hits to $\text{EAD} = ₹8{,}00{,}000$. Combining $\text{PD} = 0.04$, $\text{LGD} = 0.45$, and $\text{EAD} = ₹8{,}00{,}000$ yields:
$$
\begin{aligned}
\text{EL} &= \text{PD} \times \text{LGD} \times \text{EAD} \\
          &= 0.04 \times 0.45 \times ₹8{,}00{,}000 \\
          &= ₹14{,}400
\end{aligned}
$$
Notice why distinguishing original sanctioned loan size from $\text{EAD}$ matters in real portfolios: using the original $₹10\text{ lakh}$ figure would have overstated expected loss at $₹18{,}000$, because partial amortization had already retired $₹2\text{ lakh}$ of principal before trouble began. $\blacksquare$

## The Credit Risk Lifecycle

Knowing the three risk parameters raises the next operational question: *when* does a bank estimate them, and *what data* is actually available at that moment? Building an origination $\text{PD}$ scorecard answers one very specific decision at day zero: *should this loan be approved right now, at application?* Yet a bank's relationship with a borrower—and its duty to manage credit risk—spans years. Across the full **credit risk lifecycle**, a loan moves through three distinct stages:
1. **Origination** (evaluating a brand-new application before releasing funds—a process called **underwriting**, where the lender verifies identity via **KYC / Know Your Customer** checks, pulls external **credit bureau** reports from agencies like CIBIL or Experian that track every borrower's past loans across all banks, and decides whether to approve and at what terms).
2. **Ongoing Monitoring** (tracking active loans after **disbursement**—once the cash has been released—to watch for early trouble or to **cross-sell** additional products like credit limit increases to reliable customers).
3. **Collections & Recovery** (managing **delinquent** or overdue accounts after missed payments occur, escalating up to **Non-Performing Asset (NPA)** status, formal legal recovery, or a **write-off**—removing an uncollectible bad loan from active performing assets as a realized accounting loss).

Because the information available changes dramatically from one stage to the next, each stage demands its own specialized family of models:

| Lifecycle Stage | Point in Time | Data Available | Primary Model Type | Key Risk Parameter | Core Business Decisions |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **1. Origination** | At loan application (pre-disbursement) | Credit bureau history, application form & income/KYC documents, internal relationship history (for existing customers) | **Application Scorecard** | $\text{PD}$ | Approve, decline, route to manual underwriting, set interest rate / loan terms |
| **2. Ongoing Monitoring** | Active loan post-disbursement | Application data **plus** observed account repayment patterns, credit-line utilization, on-time vs. missed payments | **Behavioural Scorecard** | $\text{PD}$ (updated) | Portfolio monitoring, credit limit increases / cross-sell, early financial distress detection |
| **3. Collections & Recovery** | Post-default (delinquent / NPA accounts) | Full historical repayment, delinquency progression, collateral & recovery outcomes | **Collections & Recovery Models** | $\text{LGD}$ | Prioritize recovery outreach vs. write-off or legal action; refine future $\text{LGD}$ estimates |

### Stage 1: Origination and Application Scorecards

The lifecycle starts at **origination**, the moment an applicant requests credit. At this stage, the lender operates with relatively limited information: it has external **credit bureau** reports (centralized repositories such as CIBIL or Experian where banks and NBFCs share each consumer's historical loan balances, credit limits, enquiries, and repayment track record), the personal and financial details collected on the application form (in Indian retail lending, banks routinely verify items such as the last $3$ months of salary slips, $3$ years of income tax returns, employment offer letters, and salary-account bank statements alongside KYC identity documents), and—if the applicant already holds a savings account or previous loan with the bank—whatever internal banking relationship history sits on file. Crucially, the loan has not yet been disbursed, so *zero* repayment behaviour exists on this specific account.

An **application scorecard** estimates $\text{PD}$ using *strictly* this application-time information. Because every single incoming loan request requires a fast, consistent underwriting decision, application scorecards are among the most widely deployed models in consumer and commercial banking—and they are the exact focus of Week 7.

### Stage 2: Ongoing Monitoring and Behavioural Scorecards

Once the loan is disbursed and several months of payment history begin accumulating, the bank transitions to a **behavioural scorecard**. Unlike an application scorecard, a behavioural scorecard combines static application attributes with actual observed behaviour on the active account: monthly repayment discipline, credit-line utilization levels (how much of an available credit limit the borrower is carrying), and whether EMIs have been consistently paid on time or occasionally slipped by a few days.

Because real observed repayment behaviour is a far stronger signal of true financial health than static application-day snapshots, behavioural scorecards are systematically more predictive than application scorecards for existing accounts. Lenders use them for ongoing portfolio surveillance, deciding whether to extend credit limit increases or cross-sell new products to low-risk customers, and flagging early signs of genuine financial distress well before formal default occurs.

### Stage 3: Collections, Recovery, and Delinquency Buckets

When a borrower fails to keep up with repayments, the lifecycle enters its final stage: **collections and recovery**. Here the question pivots away from predicting *whether* default will happen—since payment failure is already underway—to deciding how to maximize recovery of the outstanding exposure, connecting directly back to $\text{LGD}$.

In real-world retail banking, overdue accounts do not jump instantly from "healthy" to "defaulted." Instead, delinquency progresses through structured **Days Past Due (DPD)** buckets—counting how many calendar days have elapsed since an unpaid EMI's due date—with escalating operational, financial, and credit-bureau consequences:
1. **$0\text{–}30$ DPD:** If an EMI is not realized on its exact due date (for example, insufficient funds in the borrower's bank account on the $7$th of the month, even if the borrower deposits cash the very next day), the missed payment is still logged as a behavioural signal. Internal bank staff initially call the borrower to collect the EMI along with late charges.
2. **$30\text{–}60$ DPD:** If the payment remains unpaid past $30$ days, banks commonly assign the account to third-party recovery agencies. These agencies earn a commission on the recovered EMI—relatively modest if collected quickly, but scaling sharply upward as delinquency deepens (for instance, on a $₹33{,}000$ EMI, commission might be around $₹3{,}000$ early on, rising toward $₹10{,}000$ in the $30\text{–}60$ day bucket). Notice how these rising recovery commissions directly reduce net recovery and push $\text{LGD}$ higher!
3. **$60\text{–}90$ DPD:** Recovery agencies intensify outreach for even higher commission tiers, while the bank levies contractual penalty charges to offset its growing risk. Throughout these buckets, every lender reports exact repayment status to credit bureaus (such as CIBIL and Experian), leaving a lasting negative imprint on the borrower's credit file that raises their borrowing costs across the entire financial system.
4. **$90+$ DPD (Non-Performing Asset):** If the borrower still fails to pay after $90$ days overdue, the account is formally classified under banking regulations as a **Non-Performing Asset (NPA)**—meaning the loan has stopped generating expected contractual cash flows. Reaching $90+$ DPD is the universal retail banking definition of **default** (and the exact definition used to construct the `default_12m` target in the Week 7 lab).

Collections models help lenders triage defaulted accounts—predicting which borrowers are likely to cure or pay with targeted outreach versus which accounts should be **written off** (recognized as accounting losses) or escalated to formal legal proceedings and collateral repossession. Equally important, the actual net recoveries observed in this stage close the credit risk lifecycle loop: they feed back as the historical ground truth used to recalibrate and sharpen $\text{LGD}$ estimates for future underwriting.

### Why Models Change Across the Lifecycle

> [!note] Data Availability Drives Organizational Structure
> The progression from application scorecards to behavioural scorecards to collections models is dictated entirely by what data exists at each moment: application-only data $\to$ application plus observed repayment behaviour $\to$ realized default and recovery outcomes. Banks frequently mirror this progression directly in their organizational charts, maintaining separate specialized modelling teams for origination, portfolio management, and collections. Mastering the application scorecard is the ideal entry point because behavioural and collections models rely on the exact same core toolkit—Weight of Evidence, Information Value, and logistic regression—simply applied to richer data later in the lifecycle.

With our business scope pinned firmly to building an origination $\text{PD}$ application scorecard, we now face our first technical modelling hurdle: raw applicant attributes—rupee incomes spanning orders of magnitude, skewed debt ratios, categorical job types, and missing bureau files—rarely relate linearly to default risk. Section 7.2 introduces the domain-specific feature engineering and screening machinery that credit risk modellers use to turn those messy raw attributes into clean, linear, regulator-ready risk signals.

---

# 7.2 Feature Engineering and Variable Selection: WOE and IV

## Weight of Evidence (WOE)

With our scope fixed on building an application scorecard to estimate $\text{PD}$, the very first technical step is preparing the predictor variables. Suppose you try feeding a raw continuous variable like annual income—ranging from a few lakhs to well over a crore—straight into a logistic regression model. A raw linear model treats every incremental rupee as equally impactful, forcing the change in **log-odds** between someone earning $₹5\text{ lakh}$ and $₹6\text{ lakh}$ to equal the change between someone earning $₹95\text{ lakh}$ and $₹1\text{ crore}$. (Pause on **odds** versus **probability**: while ML practitioners typically think in probabilities $p \in [0, 1]$, credit risk routinely thinks in **good-to-bad odds**, defined as $\text{Odds} = p_{\text{good}} / p_{\text{bad}} = p_{\text{good}} / (1 - p_{\text{good}})$. A $90\%$ probability of repayment corresponds to $9:1$ odds—nine good borrowers for every one defaulter—while a $95\%$ probability doubles the odds to $19:1$. The natural logarithm $\ln(\text{Odds})$ is the **log-odds** or **logit**.) In real lending, linear scaling on raw income breaks down completely: an extra lakh per year dramatically cushions a lower-income household against missed EMIs, whereas it barely budges the default risk of an ultra-high-income borrower.

Credit risk modellers solve this problem—and simultaneously unify numeric, categorical, and missing features onto one clean risk scale—using a domain-specific transformation called **Weight of Evidence ($\text{WOE}$)**.

> [!abstract] Definition: Weight of Evidence ($\text{WOE}$)
> For any categorical variable or binned continuous variable partitioned into bins $j = 1, 2, \dots, k$, let $G_j$ and $B_j$ denote the number of **good** borrowers (non-defaulters) and **bad** borrowers (defaulters) in bin $j$, and let $G = \sum_{j=1}^k G_j$ and $B = \sum_{j=1}^k B_j$ be the total good and bad borrowers in the training dataset. Defining the distribution shares
> $$
> \%\text{Good}_j = \frac{G_j}{G}, \qquad \%\text{Bad}_j = \frac{B_j}{B},
> $$
> the **Weight of Evidence** of bin $j$ is the natural logarithm of the ratio of the good share to the bad share in that bin:
> $$
> \text{WOE}_j = \ln\left(\frac{\%\text{Good}_j}{\%\text{Bad}_j}\right)
> $$

Look closely at what each piece of this formula actually measures, because it is easy to misread on first glance. Notice that $\%\text{Good}_j = G_j / G$ is **not** the repayment rate inside bin $j$ (which would be $G_j / (G_j + B_j)$); rather, it is the share of *all* good borrowers in the portfolio who land in bin $j$, and $\%\text{Bad}_j = B_j / B$ is the share of *all* bad borrowers who land in bin $j$. Rearranging the fraction reveals why $\text{WOE}$ is mathematically tailor-made for logistic regression:
$$
\frac{\%\text{Good}_j}{\%\text{Bad}_j} = \frac{G_j / G}{B_j / B} = \frac{G_j / B_j}{G / B} = \frac{\text{Bin } j \text{ Good-to-Bad Odds}}{\text{Portfolio Baseline Good-to-Bad Odds}}
$$
Taking the natural logarithm means $\text{WOE}_j$ is literally the **log-odds lift** of bin $j$ relative to the overall portfolio average! That makes the sign and magnitude of $\text{WOE}_j$ immediately interpretable:
- **$\text{WOE}_j > 0$ (Lower Risk):** Bin $j$ captures a larger share of all good borrowers than of all bad borrowers ($\%\text{Good}_j > \%\text{Bad}_j$), so its good-to-bad odds beat the portfolio average. Borrowers here are safer than average.
- **$\text{WOE}_j < 0$ (Higher Risk):** Bin $j$ captures a disproportionately larger share of bad borrowers ($\%\text{Good}_j < \%\text{Bad}_j$), so its good-to-bad odds trail the portfolio average. Borrowers here are riskier than average.
- **$\text{WOE}_j \approx 0$ (Uninformative):** The good-to-bad mix in bin $j$ mirrors the overall population ($\%\text{Good}_j \approx \%\text{Bad}_j$), so landing in this bin provides almost no risk differentiation.

> [!warning] Watch the Good/Bad Sign Convention in WOE
> **Good/Bad sign conventions** are an infamous source of silent bugs across credit-risk textbooks and codebases. Some references define $\text{WOE}_j = \ln(\%\text{Bad}_j / \%\text{Good}_j)$ instead, putting *bad* in the numerator—which flips the sign of every single $\text{WOE}$ value (making positive $\text{WOE}$ mean *higher* risk). Throughout this course and the Week 7 lab, we consistently place **Good in the numerator** ($\ln(\%\text{Good}_j / \%\text{Bad}_j)$), so **higher $\text{WOE}$ always means safer borrowers and higher credit scores**. Always check which convention a textbook or Python library uses before interpreting signs!

> [!note] Practical Smoothing for Empty Bins
> In finite training samples, a particular bin might occasionally contain zero good or zero bad loans, which would cause division by zero or $\ln(0)$ inside the $\text{WOE}$ formula. In practice (and in the Week 7 lab), modellers apply a small additive smoothing constant—such as adding $0.5$ to both the good count and the bad count of each bin—before computing $\%\text{Good}_j$ and $\%\text{Bad}_j$.

### Why Credit Scoring Relies Heavily on WOE

Outside credit risk, you rarely see $\text{WOE}$ used as extensively as it is inside banks. That dominance comes from four mutually reinforcing advantages that match credit scoring's unique regulatory and operational environment:
1. **Common, Unit-Free Risk Scale:** Whether a feature begins life as rupees of income, years of age, a debt-to-income percentage, or a categorical employment type, $\text{WOE}$ maps every single variable onto the exact same dimensionless log-odds-ratio scale.
2. **Capturing Non-Linearities Upfront:** Because continuous variables are binned before computing $\text{WOE}$, complex non-linear relationships with default (such as diminishing risk sensitivity at high incomes or a sharp risk cliff at very low credit scores) are absorbed directly into the bin $\text{WOE}$ values, allowing a simple linear logistic regression to fit them cleanly.
3. **Monotonicity and Interpretability:** By grouping bins so that $\text{WOE}$ rises or falls monotonically across ordered brackets (coarse classing), each variable's relationship to default becomes transparent, intuitive, and easy to defend before risk committees, auditors, and regulators.
4. **Seamless Conversion to a Points-Based Scorecard:** Because $\text{WOE}$ already sits on a log-odds scale, multiplying each bin's $\text{WOE}$ by its logistic regression coefficient translates mechanically into additive scorecard points.

### Handling Missing Data Naturally via WOE

A major practical strength of $\text{WOE}$ transformation is how cleanly it handles missing values. In general machine learning pipelines, practitioners routinely impute missing numbers using the column mean or median—a dangerous habit in credit risk because artificial imputation can badly distort a variable's true relationship with default. With $\text{WOE}$, you do not invent substitute numbers at all: you simply assign all missing observations to their own dedicated **Missing bin** and calculate its $\text{WOE}$ directly from the observed distribution of good and bad borrowers among the missing cases.

This matters enormously in lending because *missingness itself is often a powerful economic signal*. A missing income field may identify informal or self-employed applicants without formal payslips, and a missing credit bureau score specifically identifies **thin-file** (or **new-to-credit**) applicants—people such as young first-time earners or cash-economy participants who have never previously taken a formal bank loan or credit card and therefore have no bureau file on record. A thin-file applicant is *not* necessarily a bad borrower, nor do they behave identically to an average seasoned borrower with a median bureau score! Keeping missing values in their own dedicated bin lets the scorecard measure and price the true empirical default risk of thin-file applicants directly, instead of papering over it with a synthetic median.

### Fine Classing vs. Coarse Classing

In applied scorecard development, turning a continuous variable into $\text{WOE}$ bins is carried out in two deliberate stages:
- **Fine Classing:** First, each continuous variable is split into many granular buckets—for example, $6$ quantile-based bins computed strictly on the training set—so you can inspect the raw empirical risk shape and screen candidate variables using Information Value.
- **Coarse Classing:** Fine bins are often noisy, exhibiting small random wiggles or slight reversals in $\text{WOE}$ between adjacent brackets due to finite sample sizes. In coarse classing, the modeller merges neighbouring fine bins until two conditions hold: (1) $\text{WOE}$ is **monotonic** (consistently increasing or consistently decreasing) across the ordered non-missing bins, and (2) every resulting bin holds a meaningful share of the loan portfolio for statistical stability. Missing values are kept isolated in their own separate bin rather than forced into the monotonic numeric sequence.

Let us compute $\text{WOE}$ by hand on a quick demographic example to lock in the mechanics.

> [!example] Example: Calculating WOE for Applicant Age
> Suppose a lender bins applicant age into four ranges: $18\text{–}25$, $26\text{–}35$, $36\text{–}50$, and $51+$. In the historical training data:
> - The $18\text{–}25$ bin contains $10\%$ of all good borrowers and $18\%$ of all bad borrowers.
> - The $51+$ bin contains $15\%$ of all good borrowers and $8\%$ of all bad borrowers.
>
> Compute the $\text{WOE}$ for both bins and interpret what the signs indicate about default risk.

**Solution:**
For the $18\text{–}25$ age bin, we substitute $\%\text{Good} = 0.10$ and $\%\text{Bad} = 0.18$ into $\text{WOE} = \ln(\%\text{Good}/\%\text{Bad})$:
$$
\text{WOE}_{18\text{–}25} = \ln\left(\frac{0.10}{0.18}\right) = \ln(0.5556) \approx -0.588
$$
Because the $\text{WOE}$ is negative, the $18\text{–}25$ age bracket carries meaningfully higher default risk than the overall population (its share of bad loans is nearly double its share of good loans).

For the $51+$ age bin, we substitute $\%\text{Good} = 0.15$ and $\%\text{Bad} = 0.08$:
$$
\text{WOE}_{51+} = \ln\left(\frac{0.15}{0.08}\right) = \ln(1.875) \approx +0.629
$$
Because the $\text{WOE}$ is positive, the $51+$ age bracket carries meaningfully lower default risk than the overall population (its share of good loans is nearly twice its share of bad loans). $\blacksquare$

Once $\text{WOE}$ has been calculated for every bin of every candidate variable strictly on the **training data only**, the modeller replaces every raw feature value in the dataset with its corresponding bin $\text{WOE}$ value (for example, replacing a raw applicant age of $29$ with the $\text{WOE}$ of its age bin, say $-0.45$). When scoring unseen validation or production applicants later, the exact same training-derived bin edges and training-derived $\text{WOE}$ lookup map are applied—never recomputing edges or $\text{WOE}$ on test data—with any rare unseen categorical bin defaulted to $\text{WOE} = 0$ (neutral portfolio-average risk).

## Information Value (IV) and Variable Selection

Transforming $20$ or $50$ candidate variables into $\text{WOE}$ does not mean all of them belong in our scorecard. Including weak or noisy features degrades real-world generalization, inflates maintenance overhead, and bloats the scorecard without adding meaningful signal. We need a single, quantitative measure of how strongly each $\text{WOE}$-transformed variable separates good borrowers from bad borrowers overall. That measure is **Information Value ($\text{IV}$)**.

> [!abstract] Definition: Information Value ($\text{IV}$)
> For a binned variable with bins $j = 1, 2, \dots, k$, the **Information Value ($\text{IV}$)** is the sum across all bins of the difference between the good share and the bad share multiplied by that bin's $\text{WOE}$:
> $$
> \text{IV} = \sum_{j=1}^{k} \left(\%\text{Good}_j - \%\text{Bad}_j\right) \times \text{WOE}_j = \sum_{j=1}^{k} \left(\%\text{Good}_j - \%\text{Bad}_j\right) \ln\left(\frac{\%\text{Good}_j}{\%\text{Bad}_j}\right)
> $$

Unpack both factors inside each bin's contribution to see why $\text{IV}$ works so cleanly:
- The factor $\text{WOE}_j = \ln(\%\text{Good}_j / \%\text{Bad}_j)$ measures the *intensity* of risk separation in bin $j$.
- The weighting factor $(\%\text{Good}_j - \%\text{Bad}_j)$ measures the *size* of the gap in population shares—preventing a tiny edge bin with extreme $\text{WOE}$ but almost no borrowers from dominating the variable's overall score!
- Notice also an elegant sign property: whenever $\%\text{Good}_j > \%\text{Bad}_j$, both $(\%\text{Good}_j - \%\text{Bad}_j)$ and $\text{WOE}_j$ are positive, so their product is positive; whenever $\%\text{Good}_j < \%\text{Bad}_j$, both terms are negative, so their product is *still* positive! (DSAI readers may recognize this symmetric expression as a distributional divergence measuring how far apart the good-borrower and bad-borrower feature distributions sit.)

Thus every single bin contributes a non-negative amount to $\text{IV}$. As the good and bad distributions pull further apart across sizeable bins, $\text{IV}$ grows larger; if every bin has roughly the same good-to-bad mix regardless of how you slice the variable, $\%\text{Good}_j \approx \%\text{Bad}_j$ everywhere and $\text{IV} \approx 0$.

Over decades of building production scorecards, credit risk practitioners have converged on standard empirical benchmarks for interpreting $\text{IV}$:

| Information Value ($\text{IV}$) Range | Predictive Power Classification | Typical Modelling Action |
| :--- | :--- | :--- |
| $\text{IV} < 0.02$ | Useless / Not predictive | Drop from consideration |
| $0.02 \le \text{IV} < 0.10$ | Weak predictive power | Usually dropped unless strong business justification exists |
| $0.10 \le \text{IV} < 0.30$ | Medium predictive power | Strong candidate for inclusion in the scorecard |
| $0.30 \le \text{IV} \le 0.50$ | Strong predictive power | Prime candidate for inclusion in the scorecard |
| $\text{IV} > 0.50$ | Suspiciously high (Warning Sign) | **Investigate immediately for data leakage** before trusting |

These cut-offs are not derived from a universal mathematical theorem; rather, they reflect accumulated industry experience across thousands of real-world credit portfolios.

### Data Leakage and Suspiciously High IV

> [!warning] Why $\text{IV} > 0.50$ Is a Red Flag, Not a Victory
> Beginners often celebrate when a variable posts an $\text{IV}$ above $0.50$, assuming they have discovered a miracle predictor. In reality, because real human repayment behaviour is noisy and uncertain at origination, an unusually high $\text{IV}$ very frequently signals **data leakage**: the feature is sneaking in information that would *not* have been available at the actual moment of the origination decision, or it is directly derived from the default outcome itself—essentially handing the model the answer in disguise. A classic database-join failure is accidentally pulling a post-disbursement field like "whether the account was ever referred to collections" or "current DPD status" into an application scorecard meant to score borrowers *before* the loan is even disbursed. Whenever you encounter $\text{IV} > 0.50$, pause immediately and audit the variable's exact **data lineage** (where the column originates in the bank's systems) and **point-in-time availability** (whether its value was truly known prior to loan approval).

Now let us walk through a complete hand calculation of both $\text{WOE}$ and $\text{IV}$ across all bins of a coarse-classed feature.

> [!example] Example: Hand-Calculated WOE and IV for Monthly Income
> A lender's historical portfolio contains $1{,}000$ good borrowers and $100$ bad borrowers. Applicant monthly income is partitioned into three coarse bins with the following counts:
> - **Under $₹25{,}000$:** $200$ good borrowers, $40$ bad borrowers
> - **$₹25{,}000\text{–}₹50{,}000$:** $400$ good borrowers, $35$ bad borrowers
> - **Above $₹50{,}000$:** $400$ good borrowers, $25$ bad borrowers
>
> Compute $\%\text{Good}$, $\%\text{Bad}$, $\text{WOE}$, and the $\text{IV}$ contribution for each bin, calculate the total $\text{IV}$ of the income variable, and evaluate both its monotonicity and its predictive tier.

**Solution:**
First, we compute the distribution shares by dividing each bin's good count by total goods $G = 1{,}000$ and each bin's bad count by total bads $B = 100$:

1. **Under $₹25{,}000$:**
   $$
   \begin{aligned}
   \%\text{Good}_1 &= \frac{200}{1{,}000} = 0.20, \qquad \%\text{Bad}_1 = \frac{40}{100} = 0.40 \\
   \text{WOE}_1 &= \ln\left(\frac{0.20}{0.40}\right) = \ln(0.50) \approx -0.693 \\
   \text{IV}_1 &= (0.20 - 0.40) \times (-0.69315) = (-0.20)(-0.69315) \approx 0.139
   \end{aligned}
   $$

2. **$₹25{,}000\text{–}₹50{,}000$:**
   $$
   \begin{aligned}
   \%\text{Good}_2 &= \frac{400}{1{,}000} = 0.40, \qquad \%\text{Bad}_2 = \frac{35}{100} = 0.35 \\
   \text{WOE}_2 &= \ln\left(\frac{0.40}{0.35}\right) = \ln(1.1429) \approx +0.134 \\
   \text{IV}_2 &= (0.40 - 0.35) \times 0.13353 = (0.05)(0.13353) \approx 0.007
   \end{aligned}
   $$

3. **Above $₹50{,}000$:**
   $$
   \begin{aligned}
   \%\text{Good}_3 &= \frac{400}{1{,}000} = 0.40, \qquad \%\text{Bad}_3 = \frac{25}{100} = 0.25 \\
   \text{WOE}_3 &= \ln\left(\frac{0.40}{0.25}\right) = \ln(1.60) \approx +0.470 \\
   \text{IV}_3 &= (0.40 - 0.25) \times 0.47000 = (0.15)(0.47000) \approx 0.071
   \end{aligned}
   $$

Summarizing all three bins in a standard $\text{WOE}/\text{IV}$ table:

| Income Bin | Good ($G_j$) | Bad ($B_j$) | $\%\text{Good}_j$ | $\%\text{Bad}_j$ | $\text{WOE}_j$ | $\text{IV}_j$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| Under $₹25{,}000$ | $200$ | $40$ | $20\%$ | $40\%$ | $-0.693$ | $0.1386$ |
| $₹25{,}000\text{–}₹50{,}000$ | $400$ | $35$ | $40\%$ | $35\%$ | $+0.134$ | $0.0067$ |
| Above $₹50{,}000$ | $400$ | $25$ | $40\%$ | $25\%$ | $+0.470$ | $0.0705$ |
| **Total** | **$1{,}000$** | **$100$** | **$100\%$** | **$100\%$** | — | **$0.2158 \approx 0.216$** |

Summing the bin contributions gives a total $\text{IV} \approx 0.216$, placing monthly income squarely in the **medium predictive power** band ($0.10\text{–}0.30$)—a healthy candidate for the scorecard. Equally important, $\text{WOE}$ rises strictly monotonically as income rises ($-0.693 \to +0.134 \to +0.470$), confirming the intuitive economic pattern that default risk declines steadily as income grows: the lowest bracket is the riskiest, the middle bracket is slightly safer than average, and the highest bracket is the safest. Notice also that the lowest bracket contributes the largest single share of $\text{IV}$ ($0.1386$) because it concentrates $40\%$ of all defaults inside just $20\%$ of good borrowers. This clean monotonic pattern lets lenders explain transparently to auditors why lower-income applications face stricter scrutiny. $\blacksquare$

> [!note] Why High-Income Borrowers Still Default (Underwriting Nuance)
> Look closely at the worked example above: even in the safest bracket (above $₹50{,}000$), there are still $25$ defaulters. Why? Because gross income alone never tells the whole financial story—**existing liabilities and credit utilization** matter just as much. (Note that **liability** is an overloaded term: in everyday speech it means a drawback or legal blame, whereas in personal finance and accounting, a *liability* is any binding financial obligation you owe to others, such as active EMIs on home loans, personal loans, or unpaid credit card balances.) Lenders therefore evaluate an applicant's **income-to-liability ratio** (or **EMI burden**), verifying that total monthly debt obligations leave ample **disposable income** for everyday living expenses—for instance, capping total EMIs around $30\%$ of a $₹1{,}00{,}000$ monthly salary so $₹70{,}000$ remains for household livelihood. Similarly, credit bureaus like CIBIL and Experian aggregate obligations across *all* banks and credit cards to track **credit card utilization** (outstanding card balance divided by sanctioned credit limit): keeping utilization below $20\text{–}30\%$ bolsters a credit score, whereas consistently carrying $₹8\text{ lakh}$ on a $₹10\text{ lakh}$ credit limit signals severe cash-flow strain even for a high earner. This is why a real scorecard combines income with multiple complementary risk dimensions rather than relying on any single predictor.

### Practical Variable Selection and Limitations of IV

In a typical scorecard build, a risk team starts with several dozen candidate variables, transforms each with $\text{WOE}$, computes every variable's $\text{IV}$, and narrows the pool down to roughly **$8$ to $15$ final predictors**—favouring variables in the medium-to-strong $\text{IV}$ range.

However, relying on a purely mechanical $\text{IV}$ threshold is never sufficient on its own, because **$\text{IV}$ has an inherent univariate limitation**: it evaluates each variable in total isolation from every other variable. Two features can each post strong individual $\text{IV}$ scores yet measure almost the exact same underlying financial driver (for example, loan amount and monthly EMI, or two closely correlated bureau metrics). Feeding both into logistic regression adds redundancy and coefficient instability without contributing meaningful incremental predictive power. Consequently, disciplined variable selection pairs training $\text{IV}$ ranking with four additional checks:
1. **Correlation Screening:** Checking pairwise correlations across the $\text{WOE}$-transformed candidates so redundant, highly correlated variables are pruned before modelling.
2. **Out-of-Sample $\text{IV}$ Stability:** Recomputing each variable's $\text{IV}$ on the held-out test set (using the exact same training bin edges) to verify that its predictive power holds up rather than collapsing into sample noise.
3. **Monotonicity:** Confirming that non-missing ordered bins follow a logically monotonic $\text{WOE}$ trend that aligns with credit intuition.
4. **Business Plausibility and Non-Discrimination:** Asking whether a genuine economic mechanism links the variable to default and verifying that it does not act as an improper proxy for protected or discriminatory characteristics (for instance, scrutinizing geographic variables like `region` even if they technically clear $\text{IV} = 0.02$).

Once we have narrowed our candidate pool down to a compact set of $8$ to $15$ monotonic, stable, non-redundant $\text{WOE}$-transformed predictors, the next question is how to combine them into a production decision model—and how to turn abstract log-odds into the familiar three-digit integer credit score that loan officers, declined customers, and banking regulators can audit in seconds. Section 7.3 takes us through that transformation and the governance framework that keeps a live scorecard safe.

---

# 7.3 Logistic Regression, Points-Based Scorecards, and Model Governance

## Logistic Regression for Credit Scoring

If you look across the machine learning landscape from Week 6, far more complex algorithms—gradient boosted trees, random forests, deep neural networks—frequently achieve higher raw predictive accuracy than linear models. Yet walk into almost any bank's credit risk department anywhere in the world, and you will still find **logistic regression** sitting at the core of their production application scorecards.

Why does logistic regression retain this dominance in banking? Three reinforcing factors work together:
1. **Inherent Interpretability:** Every variable's exact contribution to a credit decision can be read directly off its coefficient and explained transparently to a risk committee, an internal auditor, a banking regulator, or a declined customer.
2. **Decades of Regulatory Precedent:** Banking regulators and external credit rating agencies know logistic regression scorecards intimately, dramatically smoothing model validation and governance approval compared to justifying newer, opaque algorithms.
3. **Exceptional Synergy with $\text{WOE}$ Inputs:** Because the $\text{WOE}$ transformation from Section 7.2 has already absorbed non-linearities and put every variable on a common log-odds scale, logistic regression's linear structure is far less of a limitation here than it would be on raw, untransformed data.

### Mathematical Formulation and Sign Conventions

Logistic regression models the **log-odds** (or **logit**) of a binary outcome as a linear combination of the $\text{WOE}$-transformed, $\text{IV}$-selected variables $w_1, w_2, \dots, w_n$. Here, data scientists entering credit risk must watch one subtle convention closely: in generic classification (and in our raw CSV column `default_12m`), we usually set $y = 1$ for the rare event (*default* / *bad*). In scorecard building, however, banks often flip the target to $1 - y$ (*non-default* / *good*) so that higher model outputs mean *safer* borrowers and higher credit scores. Because both conventions appear across textbooks and codebases, it is essential to keep their exact mirror-image relationship crystal clear:

> [!abstract] Definition: Logistic Regression on WOE-Transformed Features
> Let $w_i = \text{WOE}_{i, j(i)}$ be the $\text{WOE}$ value of the bin into which an applicant falls for variable $i \in \{1, \dots, n\}$.
> - **Good-Outcome (Scorecard) Convention:** Modelling the probability of being a *good* borrower $p_{\text{good}} = P(\text{Good} \mid \mathbf{w})$ so that higher log-odds correspond directly to lower risk and higher credit scores:
> $$
> \ln\left(\frac{p_{\text{good}}}{1 - p_{\text{good}}}\right) = \ln\left(\text{Odds}_{\text{good:bad}}\right) = \alpha + \sum_{i=1}^{n} \beta_i w_i
> $$
> Here $\alpha$ is the intercept (capturing baseline log-odds when all $w_i = 0$) and $\beta_i$ is the multivariate weight on variable $i$. Since higher $\text{WOE}$ means lower default risk ($\text{WOE} = \ln(\%\text{Good}/\%\text{Bad})$), every well-behaved predictor under this convention should carry a **positive coefficient** ($\beta_i > 0$).
> - **Default-Outcome Convention:** Modelling the probability of *default* $p_{\text{bad}} = P(\text{Default} \mid \mathbf{w})$:
> $$
> \ln\left(\frac{p_{\text{bad}}}{1 - p_{\text{bad}}}\right) = \alpha' + \sum_{i=1}^{n} \beta'_i w_i
> $$
> Because $\ln(p_{\text{bad}}/p_{\text{good}}) = -\ln(p_{\text{good}}/p_{\text{bad}})$, the two parameterizations are exact mirror images ($\alpha' = -\alpha$ and $\beta'_i = -\beta_i$), so higher $\text{WOE}$ reduces the log-odds of default ($\beta'_i < 0$).

Notice how cleanly $\text{WOE}$ makes coefficients comparable across wildly different features. If you fed raw income in rupees alongside one-hot-encoded employment categories into logistic regression, their coefficients would sit on completely incompatible scales (tiny numbers per rupee vs. large numbers per category dummy). Once both variables are $\text{WOE}$-transformed, every $\beta_i$ sits on the exact same dimensionless scale, and its magnitude $|\beta_i|$ directly reflects how strongly variable $i$ shifts the overall log-odds once its internal bin risk pattern has already been encoded by $\text{WOE}$ (in effect, adjusting each univariate $\text{WOE}$ signal for joint overlap with the other $n-1$ predictors).

### Multicollinearity and VIF Diagnostics

> [!warning] Multicollinearity and Sign Reversals
> Even when a logistic regression model produces accurate overall predictions, **multicollinearity**—two or more strongly correlated predictors entering the model together—can cause individual coefficients to become unstable or even flip to counterintuitive signs (e.g., yielding a negative $\beta_i$ under the good-outcome convention where a safer, higher-$\text{WOE}$ bin paradoxically *penalizes* an applicant!). A sign flip destroys both scorecard interpretability and regulatory defensibility—try explaining to a regulator or declined customer why earning a safer risk profile lowered their score. That is why credit risk teams pair pre-modelling correlation checks with the **Variance Inflation Factor ($\text{VIF}$)** diagnostic on the final model variables before production sign-off.

### Model Validation and Performance Metrics

Following the disciplined train-test validation principles established in Week 6, the fitted logistic regression model must be evaluated on a genuinely held-out test set that was never touched during binning, $\text{WOE}$ calculation, or model fitting. Credit risk practitioners rely primarily on three rank-ordering metrics:
- **AUC-ROC:** Measures the probability that a randomly chosen good borrower receives a higher credit score than a randomly chosen bad borrower ($0.50$ = random coin flip, $1.00$ = perfect separation).
- **Gini Coefficient:** A linear rescaling of AUC widely quoted across banking risk reports:
  $$
  \text{Gini} = 2 \times \text{AUC} - 1
  $$
  *(Flag an overloaded term here! In decision trees like CART, "Gini impurity" measures node mixing; in economics, "Gini" measures income inequality. In banking credit risk, the **Gini coefficient** simply rescales AUC from $[0.5, 1]$ onto $[0, 1]$—so $\text{Gini} = 0$ means random guessing and $\text{Gini} = 1$ means perfect discrimination. For example, an AUC of $0.75$ equals a Gini of $0.50$.)*
- **Kolmogorov–Smirnov ($\text{KS}$) Statistic:** Measures the maximum vertical separation between the cumulative distribution curves of good borrowers and bad borrowers across the score range (reported in banking on a $0\text{–}100$ scale, computed as $100 \times \max(\text{TPR} - \text{FPR})$). A well-built retail application scorecard typically achieves a **$\text{KS}$ statistic between $30$ and $50$**, though realistic targets vary by product segment and market maturity. Comparing training and test AUC, Gini, and KS side by side verifies that the scorecard generalizes cleanly without overfitting.

## Converting Logistic Regression into a Points-Based Scorecard

While a quantitative risk modeller is perfectly comfortable reading log-odds like $+2.45$ or $-0.38$, a branch loan officer or consumer expects a familiar three-digit credit score—say, somewhere between $300$ and $900$—where a higher integer clearly signifies lower credit risk. The final technical step of scorecard construction is an exact, lossless linear transformation that translates abstract logistic regression coefficients and $\text{WOE}$ values into concrete integer points.

### Points to Double the Odds (PDO)

The entire scaling system rests on one intuitive design parameter chosen by the risk team: **Points to Double the Odds ($\text{PDO}$)**.

> [!abstract] Definition: Points to Double the Odds ($\text{PDO}$)
> **Points to Double the Odds ($\text{PDO}$)** is a designer-chosen constant (commonly $20$ or $40$ points) specifying the exact number of additional credit-score points required for the odds of being a good borrower ($\text{Odds} = p_{\text{good}} / p_{\text{bad}}$) to double.

Why is $\text{PDO}$ such an elegant convention? Because it gives the credit score **proportional risk invariance**: moving up by a fixed number of points *always* represents the exact same multiplicative improvement in good-to-bad odds, regardless of where on the score ladder you start. With $\text{PDO} = 40$, moving from $500$ to $540$ doubles the good-to-bad odds (for instance, from $5:1$ to $10:1$), and moving from $700$ to $740$ doubles the good-to-bad odds by the exact same factor (say, from $20:1$ to $40:1$). Notice that choosing a larger $\text{PDO}$ stretches scores across a wider visual spread without altering the underlying rank-ordering or probabilities of a single borrower.

### Scaling Formula: Factor, Offset, and Bin Points

We map log-odds linearly onto the desired score scale using two scaling constants—**Factor** and **Offset**. (Watch out for two more overloaded terms: unlike latent *factors* in linear algebra/finance or memory *offsets* in systems programming, here **Factor** is simply the slope converting natural log-odds units into score points, and **Offset** is simply the intercept shift anchoring a chosen **Base Score**—like $600$ or $700$—to a chosen **Base Odds**—like $10:1$ or $20:1$ good-to-bad odds!)

> [!theorem] Scorecard Scaling and Points Allocation Equations
> Given a chosen $\text{PDO}$ and a desired reference anchor $(\text{Base Score}, \text{Base Odds})$, the credit score is defined as:
> $$
> \text{Score} = \text{Offset} + \text{Factor} \times \ln(\text{Odds})
> $$
> where:
> $$
> \text{Factor} = \frac{\text{PDO}}{\ln 2}, \qquad \text{Offset} = \text{Base Score} - \text{Factor} \times \ln(\text{Base Odds})
> $$
> Substituting the good-outcome logistic regression log-odds $\ln(\text{Odds}) = \alpha + \sum_{i=1}^{n} \beta_i \text{WOE}_{ij}$ distributes the intercept $\alpha$ and the $\text{Offset}$ evenly across all $n$ variables, giving the exact point value assigned to variable $i$ in bin $j$:
> $$
> \text{Points}_{ij} = \left(\beta_i \cdot \text{WOE}_{ij} + \frac{\alpha}{n}\right) \times \text{Factor} + \frac{\text{Offset}}{n}
> $$

Unpack what each term in $\text{Points}_{ij}$ contributes economically:
- Because $\beta_i > 0$ (under the good-outcome convention) and $\text{Factor} > 0$, moving into a safer bin with a higher $\text{WOE}_{ij}$ linearly **increases** the applicant's points on variable $i$, weighted by that variable's multivariate strength $\beta_i$.
- Dividing $\alpha$ and $\text{Offset}$ evenly by the number of variables $n$ bakes the scorecard's baseline anchor right into each variable's bin points, so the loan officer or scoring engine never has to remember a separate intercept constant at decision time.

Let us verify two essential algebraic properties of these formulas right away. First, why does $\text{Factor} = \text{PDO}/\ln 2$ guarantee that doubling the odds adds *exactly* $\text{PDO}$ points? Check the difference between $\text{Score}(2 \cdot \text{Odds})$ and $\text{Score}(\text{Odds})$:
$$
\begin{aligned}
\text{Score}(2 \cdot \text{Odds}) - \text{Score}(\text{Odds}) &= \left[\text{Offset} + \text{Factor} \cdot \ln(2 \cdot \text{Odds})\right] - \left[\text{Offset} + \text{Factor} \cdot \ln(\text{Odds})\right] \\
&= \text{Factor} \cdot \ln 2 \\
&= \frac{\text{PDO}}{\ln 2} \cdot \ln 2 = \text{PDO}
\end{aligned}
$$
Second, verify that summing $\text{Points}_{ij}$ across all $n$ variables reproduces the exact scaled model score:
$$
\begin{aligned}
\sum_{i=1}^{n} \text{Points}_{ij} &= \sum_{i=1}^{n} \left[\left(\beta_i \cdot \text{WOE}_{ij} + \frac{\alpha}{n}\right) \times \text{Factor} + \frac{\text{Offset}}{n}\right] \\
&= \text{Offset} + \text{Factor} \times \left(\alpha + \sum_{i=1}^{n} \beta_i \cdot \text{WOE}_{ij}\right) \\
&= \text{Offset} + \text{Factor} \times \ln(\text{Odds})
\end{aligned}
$$
Every single mathematical detail holds with exact equality—meaning you can sanity-check any scorecard implementation by confirming that the sum of table points matches $\text{Offset} + \text{Factor} \times \ln(\text{Odds})$ for every test applicant! (Equivalently, some banks keep a single standalone base/reference score constant for the intercept and offset, adding only $\text{Factor} \cdot \beta_i \cdot \text{WOE}_{ij}$ per variable; both conventions produce the exact same total score.)

Let us calculate $\text{Factor}$ and $\text{Offset}$ numerically for two realistic industry specifications—including the exact scaling we will use in the Section 7.4 lab.

> [!example] Example: Computing Factor, Offset, and Odds Progression
> Consider two standard scorecard scaling specifications:
> 1. **Specification A:** A reference score of $600$ corresponds to good-to-bad odds of $10:1$, with $\text{PDO} = 20$.
> 2. **Specification B (RoadStar Lab):** A reference score of $700$ corresponds to good-to-bad odds of $20:1$, with $\text{PDO} = 40$.
>
> Compute $\text{Factor}$ and $\text{Offset}$ for both specifications, and verify the score corresponding to doubled odds under Specification A.

**Solution:**
For **Specification A** ($\text{Base Score} = 600$, $\text{Base Odds} = 10$, $\text{PDO} = 20$):
$$
\begin{aligned}
\text{Factor}_A &= \frac{20}{\ln 2} \approx \frac{20}{0.69315} \approx 28.854 \\
\text{Offset}_A &= 600 - 28.854 \times \ln(10) \approx 600 - 28.854 \times 2.30259 \approx 533.56
\end{aligned}
$$
Checking doubled odds of $20:1$ ($20$ good borrowers per $1$ bad borrower) under Specification A:
$$
\text{Score}(20) = 533.56 + 28.854 \times \ln(20) \approx 533.56 + 28.854 \times 2.99573 = 620.00
$$
Exactly $20$ points higher than $600$, matching $\text{PDO} = 20$.

For **Specification B** ($\text{Base Score} = 700$, $\text{Base Odds} = 20$, $\text{PDO} = 40$):
$$
\begin{aligned}
\text{Factor}_B &= \frac{40}{\ln 2} \approx 57.708 \\
\text{Offset}_B &= 700 - 57.708 \times \ln(20) \approx 700 - 57.708 \times 2.99573 \approx 527.12
\end{aligned}
$$
Under Specification B, adding $40$ points to reach $740$ doubles good-to-bad odds to $40:1$ (corresponding to roughly a $2.4\%$ default probability), while dropping $40$ points to $660$ halves the odds to $10:1$ (roughly a $9.1\%$ default probability). $\blacksquare$

### The Scorecard Points Table, Cut-Offs, and Reason Codes

The finished deliverable of this entire statistical pipeline is a **points table** (or **scorecard table**): a clean, human-readable lookup grid listing every selected variable, every bin of that variable, and its exact point value. Scoring a new loan applicant requires zero matrix algebra at decision time—the underwriting engine or branch officer simply looks up which bin the applicant falls into for each variable and sums the corresponding points (plus the standalone base constant, if held separately). All the statistical machinery of $\text{WOE}$, $\text{IV}$, and logistic regression happens upfront during development, leaving behind a blazingly fast, fully transparent lookup table for production use.

Connecting that single numeric score to a concrete lending action requires setting a **score cut-off**:
- Applicants scoring **at or above the cut-off** are approved—often paired with **risk-based pricing tiers**, where borrowers in higher-risk approved score bands are charged higher interest rates to cover their elevated expected loss.
- Applicants scoring **below the cut-off** are declined—or, if they sit in a borderline "grey zone" right around the threshold, routed to human **manual underwriting**, where an experienced credit officer reviews bank statements, collateral value, or employment proofs before making a final call.

Choosing the exact cut-off brings back the **precision–recall trade-off** from Week 6 in direct rupee terms: raising the cut-off lowers the default rate among approved loans (protecting against credit losses) but shrinks approval volume and sacrifices interest spread revenue; lowering the cut-off grows lending volume at the cost of absorbing more defaults. Accordingly, while scorecard analytics like KS and score-band bad rates inform the trade-off, the final cut-off is always a collaborative **business policy decision** made jointly by risk, credit policy, and commercial stakeholders—never by a data scientist or optimization script in isolation.

Equally important, the additive points table makes generating **adverse-action reason codes**—the standardized, plain-language explanations a lender must provide explaining *why* a customer's credit application was declined—completely effortless. For any declined applicant, you simply compare the points they earned on each variable against the **maximum points available** on that variable across all its bins; the variables with the largest point shortfalls are immediately identified as the top concrete reasons for decline.

## Ongoing Monitoring, Population Stability, and Regulatory Governance

Deploying an application scorecard on day one is never the finish line. Applicant demographics, dealership or digital marketing channels, competitor offers, and broader macroeconomic conditions (like inflation or job-market slowdowns) continuously shift over time. A scorecard calibrated on last year's applicants can quietly lose calibration if the incoming population profile drifts away from the development sample.

### Population Stability Index (PSI)

Credit risk teams track post-launch distribution drift systematically using the **Population Stability Index ($\text{PSI}$)**.

> [!abstract] Definition: Population Stability Index ($\text{PSI}$)
> Partition the development (training) sample's scores into $B$ bins (typically $B = 10$ deciles) and apply those exact same fixed score edges to a recent cohort of incoming applicants. Let $\%\text{Training}_b$ and $\%\text{Recent}_b$ denote the share of training and recent applicants falling into score bin $b$ (replacing any empty cell with a tiny floor such as $0.0001$ to avoid $\ln 0$). The **Population Stability Index** is:
> $$
> \text{PSI} = \sum_{b=1}^{B} \left(\%\text{Recent}_b - \%\text{Training}_b\right) \times \ln\left(\frac{\%\text{Recent}_b}{\%\text{Training}_b}\right)
> $$

Notice the mathematical symmetry with Information Value from Section 7.2: $\text{PSI}$ has the *exact* same non-negative functional form as $\text{IV}$! The only difference is *what two distributions are being compared*: $\text{IV}$ compares *good borrowers vs. bad borrowers* within a single dataset to measure predictive power, whereas $\text{PSI}$ compares *recent applicants vs. training applicants* across fixed score bands to measure population shift over time. As the recent score distribution diverges further from the training baseline, $\text{PSI}$ climbs upward; if incoming applicants look identical to the training population, $\%\text{Recent}_b \approx \%\text{Training}_b$ everywhere and $\text{PSI} \approx 0$. Standard industry rules of thumb for interpreting $\text{PSI}$ are:

| $\text{PSI}$ Range | Interpretation | Recommended Governance Action |
| :--- | :--- | :--- |
| $\text{PSI} < 0.10$ | Stable population | No immediate intervention; continue routine monitoring |
| $0.10 \le \text{PSI} \le 0.25$ | Moderate shift | Investigate underlying drivers (e.g., channel mix, thin-file share, macro changes) |
| $\text{PSI} > 0.25$ | Major population shift | Strong signal that the scorecard may require recalibration or a full rebuild on recent data |

> [!warning] PSI Measures Distribution Shift, Not Proven Failure
> A high $\text{PSI}$ tells you that the *mix of incoming applicants* has shifted relative to the development sample—it does **not** by itself prove that the scorecard's rank-ordering has broken down, because the recent cohort has not yet been on the books long enough to generate realized $12$-month default outcomes! The proper response to an elevated $\text{PSI}$ is root-cause investigation (for instance, checking whether a new marketing campaign caused a surge in thin-file applicants or pulled the average score downward), paired with close early-delinquency and **vintage** monitoring as the recent cohort matures. *(Note another overloaded term: in winemaking, a **vintage** is a harvest year; in banking, a **vintage** is a cohort of loans originated in the same month or quarter tracked forward over time to watch how delinquency rates evolve as the loans age.)*

### Evolving Regulatory Landscape (RBI) and the Challenger-Model Trade-Off

Transparency in credit modelling is not merely a tidy engineering preference; it is an accelerating regulatory mandate. In India, over a rapid two-year span, the **Reserve Bank of India (RBI)** expanded its oversight from traditional credit risk models to *every* model used across financial institutions, explicitly encompassing AI and machine learning:
- **August 2024:** RBI drafted rules focused on managing model risk in credit.
- **August 2025:** RBI introduced its **FREE-AI framework**, stipulating that AI deployed in credit decisions must be **explainable**, **auditable**, and **fair** (non-discriminatory).
- **June 2026:** RBI drafted comprehensive guidance on model risk governance covering *all* models, including AI and ML systems.

Against this regulatory backdrop, every credit risk leader eventually confronts a classic **champion–challenger** dilemma (in banking, the currently deployed, validated production scorecard is the **champion**, while any newer experimental model benchmarked alongside it is a **challenger**): *What happens when a senior data scientist builds a gradient boosting challenger model that beats your champion logistic regression scorecard by several AUC points, while regulators require you to explain every decline?*

It is worth acknowledging honestly what a bank potentially gives up by sticking exclusively to logistic regression: complex non-linear feature interactions that a boosted tree might capture could enable the bank to approve genuine, creditworthy applicants who were wrongly declined by the simpler scorecard—leaving real interest revenue and financial inclusion on the table. Yet you should **never** switch blindly to a higher-AUC black-box challenger. Before approving any migration away from a points-based scorecard, a Head of Data Science must verify five essential checkpoints:
1. **Audit for Leakage or Overfitting:** Remembering the $\text{IV} > 0.50$ warning principle, verify that the challenger's superior metrics are genuine out-of-sample gains rather than subtle data leakage or overfitting to training noise.
2. **Decision-Level Explainability and Reason Codes:** Ensure the challenger can produce clear, reliable, applicant-specific explanations for every decline (for instance, using **SHAP** values mapped cleanly to concrete adverse-action reasons such as high debt-to-income ratio, recent delinquencies, or excessive credit utilization).
3. **Quantified Incremental Business Value:** Measure whether the AUC gain translates into meaningful real-world lift in approval volume or expected loss reduction—rather than a tiny statistical edge that cannot justify higher operational, validation, and audit risk.
4. **Fairness and Non-Discrimination Testing:** Explicitly test the model to confirm it does not introduce unfair **disparate impact**—systematically denying credit at higher rates to protected demographic groups, even without directly including a protected attribute—weighing both default losses and the real human cost of wrongly declining creditworthy customers.
5. **Vendor Transparency (if procured externally):** If the advanced model comes from a third-party fintech vendor rather than an in-house team, demand full transparency into its features, logic, auditability, and fairness testing before putting it into production.

This regulatory and operational reality explains why logistic regression points-based scorecards continue to win in production: every point is natively auditable, explainable to both customers and regulators, and straightforward to monitor and recalibrate over the model's entire operational lifetime.

With the entire theoretical blueprint in hand—credit economics, $\text{WOE}/\text{IV}$ engineering, monotonic coarse classing, logistic regression, $\text{PDO}$ points scaling, adverse-action reason codes, $\text{PSI}$ drift monitoring, and challenger governance—we are ready to put every single piece to work on a realistic retail portfolio. Section 7.4 walks step-by-step through building and validating a complete two-wheeler loan application scorecard for *RoadStar Finance*.

---

# 7.4 Experiential Learning: Building and Validating a Credit Scorecard for Two-Wheeler Loans

## Business Scenario, Objectives, and Constraints

In the Week 7 Experiential Learning lab (`Week7_ELC_Starter.ipynb`), you step into the role of a credit risk analyst at **RoadStar Finance**, a fictional **non-bank lender** (in India, a Non-Banking Financial Company or NBFC) that finances scooters, motorcycles, and premium two-wheelers. Unlike a traditional commercial bank funded by low-cost customer savings accounts, a non-bank lender typically raises wholesale funds from banks or bond markets at a higher cost of funds and competes on fast, dealership-floor approvals—meaning its interest spread is tight and disciplined underwriting is vital for survival. Currently, RoadStar approves loans through manual underwriting, which is slow and inconsistent across branches, and roughly **$8.4\%$** of its **booked loans** (approved and disbursed accounts sitting on its loan book—about $1$ in $12$) go bad within $12$ months.

Two-wheeler loans also carry distinctive **secured retail lending economics**. Although the motorcycle or scooter serves as legal collateral, a vehicle is a **rapidly depreciating asset**—unlike real estate, it loses substantial resale value the moment it rolls out of the showroom, and locating and repossessing a mobile bike adds real recovery costs. As a result, RoadStar cannot count on collateral recovery alone to rescue sloppy approvals; it must screen repayment capacity and willingness carefully at origination.

RoadStar's **Credit Committee** (the senior leadership panel spanning credit risk, finance, policy, and business heads that formally approves lending policy and risk cut-offs) has tasked you with building, validating, and recommending an origination **points-based application scorecard** under four strict operational constraints:
1. **Honest Validation Split:** Fixed $70\%$ training / $30\%$ test stratified split using `random_state=42`. **All binning, $\text{WOE}$, and $\text{IV}$ calculations must be computed strictly on the training set**; the test set is reserved purely for unbiased validation.
2. **Scorecard Scaling Standard:** Base score of **$700$ points at $20:1$ good-to-bad odds**, with **$\text{PDO} = 40$ points** to double the odds.
3. **Portfolio Risk Target:** The recommended cut-off must keep the **approved portfolio bad rate at or below $5\%$**.
4. **Explainability:** The scorecard must be transparently explainable to a declined applicant, an auditor, and the Credit Committee.

Note that all data in this lab is synthetic—designed to mirror real-world retail credit structures for guided practice ahead of the independent take-home assignment, so specific numerical conclusions are not meant for any real lender.

## Dataset Schema and Environment

The lab uses two CSV datasets and a lightweight Python stack (`scikit-learn>=1.2`, `pandas>=2.0`, `numpy>=1.24`, `matplotlib>=3.7`, `jupyter`; `imbalanced-learn` is not required):
- **`two_wheeler_loans.csv` ($8{,}500$ historical loans):** Development dataset of historically booked loans with known $12$-month default outcomes (`default_12m`).
- **`recent_applications.csv` ($2{,}000$ recent applicants):** Unlabelled recent cohort (`loan_id` starting at `TW20001`, identical feature columns without `default_12m`), used exclusively in Step 9 for post-launch $\text{PSI}$ monitoring.

Before looking at the raw schema table, it helps to connect each column name to its real-world underwriting meaning in two-wheeler finance:
- **Down Payment & Collateral Cushion (`down_payment_pct`, `loan_amount`, `vehicle_segment`):** Putting a larger percentage of the vehicle price down upfront lowers the **Loan-to-Value ($\text{LTV} = 100\% - \text{down\_payment\_pct}$)** ratio, giving the borrower personal financial "skin in the game" and protecting RoadStar against immediate vehicle depreciation.
- **Bureau Footprint & Credit Hunger (`bureau_score`, `enquiries_6m`):** Beyond the $300\text{–}900$ credit bureau score (missing for thin-file, first-time borrowers), `enquiries_6m` counts how many times lenders pulled the applicant's credit report in the past $6$ months—a burst of recent applications often signals acute liquidity stress or "credit hunger."
- **Repayment Capacity & Stability (`monthly_income`, `existing_emi_burden_pct`, `employment_type`, `months_at_address`, `age`, `tenure_months`):** `existing_emi_burden_pct` captures debt already owed before adding the new bike EMI; `employment_type` distinguishes predictable monthly payslips (`Salaried`) from variable business cash flows (`Self-Employed`) and volatile earnings (`Daily Wage / Other`); and `months_at_address` captures residential stability (lower risk of a borrower relocating and becoming unreachable for collections).

| Column | Type | Description & Modelling Notes |
| :--- | :--- | :--- |
| `loan_id` | string | Unique identifier (`TW00001`, ...); excluded from modelling |
| `age` | integer | Applicant's age in years ($21\text{–}65$) |
| `employment_type` | string | `Salaried`, `Self-Employed`, or `Daily Wage / Other` |
| `monthly_income` | float | Self-reported monthly income in rupees |
| `vehicle_segment` | string | `Scooter`, `Motorcycle`, or `Premium` |
| `loan_amount` | float | Amount financed in rupees (vehicle price less down payment) |
| `down_payment_pct` | float | Down payment as a percentage of vehicle price ($5\text{–}45$) |
| `tenure_months` | integer | Discrete loan term: $12, 18, 24, 36$, or $48$ months |
| `bureau_score` | float | Credit bureau score ($300\text{–}900$); **missing for $\approx 12.7\%$ of applicants** ("thin-file" borrowers with no credit history) |
| `enquiries_6m` | integer | Number of credit enquiries in the last $6$ months ($0\text{–}8$) |
| `existing_emi_burden_pct` | float | Existing monthly loan repayments as a percentage of income ($0\text{–}75$) |
| `months_at_address` | integer | Months lived at current address ($1\text{–}240$) |
| `region` | string | `North`, `South`, `East`, `West`, or `Central` |
| `default_12m` | integer ($0/1$) | **Target:** $1 = \text{bad}$ (loan became $90+$ days overdue within $12$ months); $0 = \text{good}$ |

Three intentional design features are embedded in the dataset: (1) a realistic imbalanced default rate of $\approx 8.4\%$, (2) **informative missingness** in `bureau_score` (~$12.7\%$ thin-file applicants, very common in entry-level Indian two-wheeler lending where a scooter is often a buyer's first formal loan) that must not be blindly imputed with the mean or median, and (3) weak, unstable, or business-questionable candidate variables that must be thoughtfully screened out.

## Starter Helper Utilities and Pipeline Architecture

The starter notebook supplies four foundational utilities to keep binning, monotonicity checks, and evaluation consistent across training, testing, and post-launch monitoring:
- `ks_stat(y_true, scores)`: Computes the $\text{KS}$ statistic on a $0\text{–}100$ scale via `roc_curve` as $100 \times \max(\text{TPR} - \text{FPR})$, where `y_true = 1` represents the class that higher scores are meant to rank high (i.e., `1 - y_bad` for good-outcome scores).
- `bin_series(s, edges=None)`: Maps numeric series into ordered interval labels using `pd.cut(..., include_lowest=True)` when `edges` is provided, or treats the column as categorical when `edges=None`. Crucially, all missing values (`NaN`) are preserved in their own explicit bin labelled `'Z) Missing'`.
- `fine_edges(s, q=6)`: Computes unique quantile-based fine-classing boundaries bounded by $[-\infty, +\infty]$ (to be called strictly on training data so test quantiles never leak into binning).
- `is_monotonic(woe_values)`: Returns `True` if non-missing bin $\text{WOE}$ values are consistently non-decreasing or consistently non-increasing (`np.all(np.diff(v) >= 0) or np.all(np.diff(v) <= 0)`).

## Step-by-Step Lab Workflow, Checkpoints, and Core Tasks

The lab walks through the complete industry scorecard lifecycle across **7 core steps**, **3 stretch steps (Steps 8–10)**, and an **executive recommendation (Step 11)**:

1. **Step 1 — Data Loading, Target Inspection, and Stratified Split:** Load `two_wheeler_loans.csv`, inspect shapes, bad-loan rate, and missing-value counts (identifying `bureau_score` missingness and reasoning why mean/median imputation is unsafe for thin-file applicants). Exclude `loan_id` and `default_12m` to define `FEATURES`, run a stratified $70/30$ split (`random_state=42`), and compute the training-set totals `GOOD` and `BAD`.
2. **Step 2 — Implementing `woe_iv_table` and Checkpoint Verification:** Implement `woe_iv_table(bins, y_bad, good_total, bad_total, smooth=0.5)` using `pd.crosstab(bins, y_bad)`. Add `smooth=0.5` to each bin's good and bad counts to avoid zero-division errors, compute $\%\text{Good}$, $\%\text{Bad}$, $\text{WOE} = \ln(\%\text{Good}/\%\text{Bad})$, and each bin's $\text{IV}$ contribution $(\%\text{Good} - \%\text{Bad}) \times \text{WOE}$, returning the summary table and total $\text{IV}$.
   - **Verification Checkpoint:** Binning `X_train["enquiries_6m"]` with edges `[-INF, 0, 1, 2, INF]` (representing $0$, $1$, $2$, and $3+$ enquiries) must match: **$\text{WOE}(0\text{ enquiries}) = 0.508$**, **$\text{WOE}(3+\text{ enquiries}) = -0.56$**, and **total $\text{IV} = 0.127$**.
3. **Step 3 — Fine Classing and $\text{IV}$ Screening:** Loop over all candidate features on `X_train`, using `fine_edges(X_train[col], 6)` for continuous features and `edges=None` for categorical/discrete features (`employment_type`, `vehicle_segment`, `region`, `tenure_months`). Rank all variables from highest to lowest $\text{IV}$, classifying them into strong, medium, weak, or useless tiers, checking whether any feature crosses the suspicious $0.50$ leakage threshold, and flagging features that deserve extra caution even if they clear $0.02$ (such as `region`, which may lack a clean credit mechanism or risk acting as a geographic/demographic proxy).
4. **Step 4 — Coarse Classing:** Merge noisy fine bins into clean coarse brackets in the `COARSE` dictionary—starting from the provided worked example `bureau_score: [-INF, 618, 692, 763, INF]` and extending to `existing_emi_burden_pct`, `enquiries_6m`, `down_payment_pct`, `age`, and `months_at_address` (while keeping `employment_type`, `tenure_months`, and `region` as their native categories). Verify `is_monotonic(...)` across the non-missing bins of every numeric candidate, and inspect the `'Z) Missing'` bin of `bureau_score` to see how thin-file applicants compare against scored brackets and why median imputation would misprice their true risk.
5. **Step 5 — Multi-Criteria Variable Selection and `apply_woe`:** Implement `apply_woe(Xdf, vars_)` to map every variable's bins onto their training-set $\text{WOE}$ values (assigning $0$ to any unseen category). Evaluate every candidate on four joint criteria beyond raw training $\text{IV}$:
   - **Out-of-sample $\text{IV}$ stability:** Recompute each variable's $\text{IV}$ on `X_test` using the fixed training bin edges and compare train vs. test side by side.
   - **Monotonicity** of non-missing $\text{WOE}$.
   - **Pairwise correlation** among the selected $\text{WOE}$-transformed predictors (checking the maximum absolute correlation to prevent multicollinearity).
   - **Business plausibility and fairness** (justifying every dropped variable rather than blindly trusting an $\text{IV}$ cut-off).
6. **Step 6 — Fitting and Validating the Logistic Regression Scorecard:** Fit an effectively unregularized `LogisticRegression(C=1e6, max_iter=2000)` on `W_train` with the **good** target `1 - y_train` so that higher linear scores correspond to lower default risk. Verify that all learned coefficients $\beta_i$ are **positive** (matching the positive-is-safer $\text{WOE}$ convention without multicollinearity-induced sign flips), and compare **AUC**, **Gini ($2\times\text{AUC}-1$)**, and **KS** (`ks_stat(1 - y, scores)`) side by side on training and test sets to confirm generalization and benchmark KS against the typical $30\text{–}50$ application scorecard range.
7. **Step 7 — Points Conversion, Score Bands, and Cut-Off Selection:** Compute `Factor = 40 / np.log(2)` and `Offset = 700 - Factor * np.log(20)` for the $700 = 20:1$, $\text{PDO} = 40$ specification, then build the points table using:
   $$
   \text{Points}_{ij} = \left(\beta_i \cdot \text{WOE}_{ij} + \frac{\alpha}{n}\right) \times \text{Factor} + \frac{\text{Offset}}{n}
   $$
   Write a `score()` function summing each applicant's bin points and assert that it equals $\text{Offset} + \text{Factor} \times \ln(\text{Odds})$ for every test applicant. Split test applicants into five score bands to verify that observed bad rates fall steadily as scores rise. Finally, search candidate cut-offs on the test set to identify the **lowest cut-off achieving a $\le 5\%$ bad rate among approved applicants**, reporting its approval rate, assessing statistical uncertainty given the limited number of bad loans in the $30\%$ test split, and outlining policy treatment for thin-file (no bureau score) applicants.
8. **Step 8 (Stretch) — Adverse-Action Reason Codes:** Implement `reasons(row, k=2)` by comparing the points an applicant earned on each variable against the highest points available in that variable's bins and returning the $k$ variables with the largest point deficits. Apply it to three declined test applicants and reflect on how to communicate transparently (and fairly) when an applicant loses points due to having no bureau score rather than a poor credit history.
9. **Step 9 (Stretch) — Post-Launch Population Stability Monitoring:** Score the $2{,}000$ applicants in `recent_applications.csv` using the fixed training-derived scorecard. Bin training scores into $10$ deciles, apply the same score boundaries to recent scores, and compute **$\text{PSI}$** (with a $0.0001$ floor for empty cells). Diagnose *why* any shift occurred by comparing the thin-file share (`bureau_score` missing rate) and the mean score between development and recent cohorts, recognizing that an elevated $\text{PSI}$ triggers investigation and close vintage monitoring rather than proving immediate model failure.
10. **Step 10 (Stretch) — Accuracy vs. Interpretability Challenger Benchmark:** Train `HistGradientBoostingClassifier` on raw features (with categorical columns one-hot encoded via `pd.get_dummies`) under two settings—default hyperparameters and a shallow regularized version (`max_depth=2, learning_rate=0.05, max_iter=120, min_samples_leaf=60`)—and compare their test AUC and KS against the logistic regression scorecard. Evaluate whether any accuracy difference justifies replacing an interpretable points scorecard and specify what governance checks (explainability, fairness, leakage audit, business value) would be needed first.
11. **Step 11 — Credit Committee Recommendation & Reflection:** Draft a concise, jargon-free $150\text{–}250$ word memo to RoadStar's Credit Committee summarizing out-of-sample performance, the recommended cut-off (approval rate and bad rate), the thin-file policy, and at least two honest limitations—such as finite test-set bad-count variance, potential population drift, or the classic **selection bias / reject inference** problem (because `two_wheeler_loans.csv` contains only loans RoadStar historically *approved* under manual underwriting, we never observe whether historically *declined* applicants would have repaid or defaulted when scoring the full incoming "through-the-door" applicant population)—followed by personal reflection on the hardest modelling judgment and pre-deployment checks.

> [!summary] End-to-End Scorecard Engineering Takeaways
> The RoadStar Finance lab ties every Week 7 concept into a single reproducible production workflow: **strict train-only binning** prevents data leakage; **dedicated missing-value bins** preserve informative thin-file signals; **coarse classing + multi-criteria variable selection** ensures monotonic, stable, non-collinear, business-plausible inputs; **positive-coefficient logistic regression** on good outcomes translates identically via **PDO scaling** into an additive lookup table with native **adverse-action reason codes**; and **PSI monitoring plus challenger benchmarking** grounds the deployed scorecard in ongoing regulatory governance.

With credit risk behind us—a world where mostly honest borrowers face financial strain over months and lenders optimize transparent, auditable approval scorecards—we pivot sharply in **Week 8 ("Fraud Detection Systems and Real-Time Scoring")** to a very different financial threat: adaptive, deliberate adversaries actively trying to steal funds who must be detected and blocked in milliseconds.

---

# Skeleton Index

## 7.1 Credit Risk Fundamentals and the Credit Risk Lifecycle

### The Core Economics of Credit Risk
- Explain how banks earn revenue through **financial intermediation**, **cost of funds**, and **interest spread**, and define **credit risk** and **default** in banking (contrasting *spread* and *default* with their statistical/CS meanings).
- Illustrate why retail lending faces severe **asymmetric error costs** between interest profit on performing loans and principal loss on defaulted loans.
- Compare how **compound interest** vs. **simple interest** operates in bank lending, define **principal**, **tenure**, and **amortizing loan**, and explain how the composition of a fixed **EMI** shifts between interest and principal over a loan's tenure.
- Analyze the effect of early-tenure amortization dynamics on interest savings from prepayment and on exposure if default occurs early.
- State the three distinct quantitative questions a bank asks when evaluating a loan rather than relying on a single binary classification model.

### The Three Credit Risk Parameters: PD, LGD, and EAD
- Define **Probability of Default ($\text{PD}$)**, state its typical regulatory horizon and units, clarify borrower-level vs. score-band estimation, and explain how it connects to Week 6 classification techniques.
- Define **Loss Given Default ($\text{LGD}$)** and state its exact relationship to the **Recovery Rate ($\text{RR}$)**, including why collateral depreciation and recovery costs affect net recovery.
- Compare $\text{LGD}$ across **secured** vs. **unsecured** lending products and explain why a higher-$\text{PD}$ loan can sometimes carry less expected financial loss than a lower-$\text{PD}$ loan.
- Define **Exposure at Default ($\text{EAD}$)** (clarifying the banking meaning of *exposure*) and contrast the complexity of estimating $\text{EAD}$ for **amortizing term loans** versus **revolving credit facilities**.

### The Expected Loss Equation and Modular Modelling
- State the **Expected Loss ($\text{EL}$)** equation for a single loan and for a **loan book** (portfolio) of loans, verify its units, and explain its role in **provisions/reserves**, **Basel** regulatory capital (expected vs. unexpected loss), **sanctioning**, and **risk-based pricing**.
- Justify why banks build separate modular models for $\text{PD}$, $\text{LGD}$, and $\text{EAD}$ rather than training one monolithic model to predict total monetary loss directly.
- **Worked Example — Single-Loan Expected Loss Calculation:** A bank holds a partially secured loan with a current outstanding exposure of $₹10{,}00{,}000$. Based on the borrower's risk profile, the bank estimates a $12$-month $\text{PD}$ of $3\%$. Based on historical recovery experience on similar collateral, the bank expects to recover $60\%$ of the exposure if default occurs. Compute the loan's $\text{LGD}$ and Expected Loss ($\text{EL}$).
- **Worked Example — Expected Loss on a Partially Amortized Term Loan:** Suppose a bank sanctions a $₹10{,}00{,}000$ term loan to a borrower with an estimated $\text{PD}$ of $4\%$ and an estimated $\text{LGD}$ of $45\%$. After paying EMIs regularly for roughly $1.5$ years, the borrower begins to default when the remaining outstanding principal is $₹8{,}00{,}000$. Compute the Expected Loss based on this exposure at default.

### The Credit Risk Lifecycle
- Compare the three stages of the credit risk lifecycle (**Origination**, **Ongoing Monitoring**, and **Collections & Recovery**) in terms of timing, available data, model type, primary risk parameter, and core business decisions (defining **underwriting**, **KYC**, **credit bureau**, **disbursement**, **cross-sell**, **delinquency**, **NPA**, and **write-off**).
- Define an **application scorecard** and list the typical data sources available at origination.
- Define a **behavioural scorecard** and compare its predictive accuracy with an application scorecard for existing accounts.
- Trace the real-world retail delinquency progression across **Days Past Due (DPD)** buckets, including bank outreach, third-party recovery agency commissions, credit bureau reporting, and **Non-Performing Asset (NPA)** classification.
- Explain how collections and recovery outcomes close the feedback loop for future lending models, and explain why banking organizations often structure separate modelling teams by lifecycle stage.

## 7.2 Feature Engineering and Variable Selection: WOE and IV

### Weight of Evidence (WOE)
- Distinguish **good-to-bad odds** and **log-odds** from probability, and motivate why feeding raw continuous financial variables directly into logistic regression can misrepresent credit risk.
- Define **Weight of Evidence ($\text{WOE}$)** mathematically, show how it relates a bin's odds to the overall portfolio baseline odds, interpret positive, negative, and near-zero $\text{WOE}$ values, and explain the importance of tracking the **Good/Bad sign convention**.
- Explain the purpose of **additive smoothing** when computing bin $\text{WOE}$ in finite samples.
- Enumerate the four key reasons $\text{WOE}$ transformation is heavily used in credit scoring compared to other machine learning domains.
- Explain how $\text{WOE}$ handles missing values, define **thin-file** (new-to-credit) applicants, and contrast a dedicated Missing bin with mean or median imputation when missingness is informative.
- Distinguish between **fine classing** and **coarse classing**, stating the criteria that guide merging bins and how missing values are treated during monotonicity checks.
- **Worked Example — Calculating WOE for Applicant Age:** Suppose a lender bins applicant age into four ranges: $18\text{–}25$, $26\text{–}35$, $36\text{–}50$, and $51+$. In the historical training data, the $18\text{–}25$ bin contains $10\%$ of all good borrowers and $18\%$ of all bad borrowers, while the $51+$ bin contains $15\%$ of all good borrowers and $8\%$ of all bad borrowers. Compute the $\text{WOE}$ for both bins and interpret what the signs indicate about default risk.
- Describe the workflow for replacing raw features with $\text{WOE}$ values across training and unseen production datasets without leaking test information.

### Information Value (IV) and Variable Selection
- Define **Information Value ($\text{IV}$)** mathematically from bin good/bad distributions and $\text{WOE}$, unpack the role of each factor inside the sum, and explain why every bin's contribution is non-negative.
- State the standard empirical industry tiers for interpreting $\text{IV}$ from useless through suspiciously high, and note their origin.
- Explain why a suspiciously high $\text{IV}$ should trigger caution rather than confidence, define **data leakage**, **data lineage**, and **point-in-time availability** in this context, and give a concrete credit-scoring example.
- **Worked Example — Hand-Calculated WOE and IV for Monthly Income:** A lender's historical portfolio contains $1{,}000$ good borrowers and $100$ bad borrowers. Applicant monthly income is partitioned into three coarse bins: Under $₹25{,}000$ ($200$ good, $40$ bad), $₹25{,}000\text{–}₹50{,}000$ ($400$ good, $35$ bad), and Above $₹50{,}000$ ($400$ good, $25$ bad). Compute $\%\text{Good}$, $\%\text{Bad}$, $\text{WOE}$, and the $\text{IV}$ contribution for each bin, calculate the total $\text{IV}$ of the income variable, and evaluate both its monotonicity and its predictive tier.
- Explain why defaults still occur among high-income borrowers and discuss how lenders use **liabilities**, **income-to-liability ratios (EMI burden)**, **disposable income**, **credit card utilization**, and credit bureau data to capture hidden debt burdens.
- State the core univariate limitation of $\text{IV}$ and list the four additional criteria practitioners combine with $\text{IV}$ when narrowing a candidate pool to the final scorecard variables.

## 7.3 Logistic Regression, Points-Based Scorecards, and Model Governance

### Logistic Regression for Credit Scoring
- Explain the three primary reasons **logistic regression** remains the dominant algorithm for credit scorecards despite more complex machine learning alternatives.
- Write the logistic regression log-odds equation on $\text{WOE}$-transformed inputs under both the **good-outcome** and **default-outcome** conventions, and analyze the expected coefficient signs under each convention.
- Explain how $\text{WOE}$ transformation makes logistic regression coefficients comparable across variables with completely different original units and scales.
- Analyze the effect of **multicollinearity** on logistic regression coefficients in a credit scorecard, and name the standard statistical diagnostic used alongside correlation checks before production sign-off.
- State the key validation metrics used to evaluate a credit scorecard on held-out test data (**AUC-ROC**, **Gini coefficient**—distinguishing banking's Gini from decision-tree Gini impurity and economic inequality—and **KS statistic**) and state the typical industry benchmark range for application scorecard KS.

### Converting Logistic Regression into a Points-Based Scorecard
- Define **Points to Double the Odds ($\text{PDO}$)** and explain the **proportional risk invariance** property it gives a credit scorecard.
- State the linear score scaling equation in terms of **Offset**, **Factor**, and log-odds (clarifying the roles of *Factor*, *Offset*, *Base Score*, and *Base Odds*), derive the expressions for **Factor** and **Offset** from $\text{PDO}$ and a reference anchor, and prove that adding $\text{PDO}$ points doubles the good-to-bad odds.
- State the per-bin points allocation formula distributing the intercept and offset across $n$ variables, interpret the effect of changing $\text{WOE}_{ij}$ or $\text{PDO}$, and verify algebraically that summing all bin points recovers the exact model score.
- **Worked Example — Computing Factor, Offset, and Odds Progression:** Consider two scorecard scaling specifications: (1) Specification A: a reference score of $600$ corresponds to good-to-bad odds of $10:1$ with $\text{PDO} = 20$; (2) Specification B: a reference score of $700$ corresponds to good-to-bad odds of $20:1$ with $\text{PDO} = 40$. Compute $\text{Factor}$ and $\text{Offset}$ for both specifications, and verify the score corresponding to doubled odds under Specification A.
- Describe how a **scorecard points table** is used at origination alongside **risk-based pricing** and **manual underwriting**, analyze the business trade-off in choosing a **score cut-off**, and explain who should participate in setting it.
- Explain how a points-based scorecard generates **adverse-action reason codes** for declined applicants.

### Ongoing Monitoring, Population Stability, and Regulatory Governance
- Define the **Population Stability Index ($\text{PSI}$)** mathematically, describe how score bins and empty cells are handled, compare its mathematical structure to $\text{IV}$, state the standard empirical interpretation bands, define **vintage** monitoring, and clarify what an elevated $\text{PSI}$ does and does not prove.
- Summarize the evolution of the **Reserve Bank of India's (RBI)** model risk and AI governance expectations for credit models across its recent regulatory milestones and core **FREE-AI** principles.
- Define **champion–challenger** testing and **disparate impact**, and evaluate the challenger-model trade-off when a gradient boosting model outperforms a production logistic regression scorecard on AUC: identify what a bank risks losing by staying with logistic regression and list the five mandatory governance checkpoints required before considering a switch.

## 7.4 Experiential Learning: Building and Validating a Credit Scorecard for Two-Wheeler Loans

### Business Scenario, Objectives, and Constraints
- Summarize the *RoadStar Finance* **non-bank lender (NBFC)** business problem, two-wheeler secured lending economics (depreciating collateral, **LTV / down payment**, **credit enquiries**, **EMI burden**, residential stability), **Credit Committee** mandate, baseline portfolio performance, target bad-rate constraint, train/test splitting constraint, scaling specification, and explainability requirement.
- Identify the two datasets used in the lab, their sizes, their target definition, the starter helper utilities, and the intentional modelling challenges embedded in the data (including thin-file missingness and historical **selection bias / reject inference**).

### Lab Tasks & Analytical Prompts (Complete Statements)
- **Step 1 (Data Loading & Split):** Load `two_wheeler_loans.csv`, inspect the shape, bad-loan share, and columns with missing values, perform a stratified $70/30$ train-test split (`random_state=42`), and compute the training-set `GOOD` and `BAD` counts. Answer: *Which column has missing values, what does a missing value mean here, and would filling it with the average be safe?*
- **Step 2 (WOE/IV Implementation & Checkpoint):** Implement `woe_iv_table(bins, y_bad, good_total, bad_total, smooth=0.5)` returning bin counts, bad rate, $\text{WOE}$, bin $\text{IV}$ contributions, and total $\text{IV}$ (using additive smoothing of $0.5$). Verify the implementation on `X_train["enquiries_6m"]` binned into $0 \mid 1 \mid 2 \mid 3+$ using edges `[-INF, 0, 1, 2, INF]`.
- **Step 3 (Fine Classing & IV Screening):** Compute the training-set $\text{IV}$ of every candidate variable using $6$-quantile fine classing for numeric features and native categories for `employment_type`, `vehicle_segment`, `region`, and `tenure_months`. Rank variables by $\text{IV}$, flag suspiciously high or weak variables, and determine which variables are strong, medium, weak, or useless—and whether any variable clearing the weak threshold still warrants caution.
- **Step 4 (Coarse Classing):** Merge fine bins into coarse monotonic bins for numeric candidates (`bureau_score` given as `[-INF, 618, 692, 763, INF]`, plus `existing_emi_burden_pct`, `enquiries_6m`, `down_payment_pct`, `age`, and `months_at_address`), keeping missing values in `'Z) Missing'` and verifying monotonicity across non-missing bins. Answer: *What does the Missing bin of `bureau_score` reveal about applicants with no bureau score, and what would go wrong if those values were imputed with the median?*
- **Step 5 (Variable Selection & `apply_woe`):** Implement `apply_woe(Xdf, vars_)` mapping each variable's bins to training-set $\text{WOE}$ (defaulting unseen bins to $0$). Evaluate candidates using training $\text{IV}$, test-set $\text{IV}$ stability, monotonic $\text{WOE}$, maximum pairwise $\text{WOE}$ correlation, and business plausibility. Justify every kept and dropped variable, and evaluate whether a mechanical $\text{IV}$ threshold suffices.
- **Step 6 (Logistic Regression & Validation):** Fit `LogisticRegression(C=1e6, max_iter=2000)` on training $\text{WOE}$ features targeting the good outcome (`1 - y_train`). Inspect coefficient signs and compare training vs. test AUC, Gini, and KS. Evaluate whether the coefficient signs match expectations, whether the model generalizes cleanly, and whether the achieved KS is adequate for an application scorecard.
- **Step 7 (Points Conversion & Cut-Off Policy):** Convert the fitted model into a points table scaled to $700$ points at $20:1$ good-to-bad odds with $\text{PDO} = 40$, and verify that additive applicant scores match the model's scaled log-odds score on every test applicant. Split test applicants into five score bands to inspect bad-rate monotonicity, and find the lowest cut-off achieving an approved bad rate of at most $5\%$ along with its approval rate. Discuss cut-off confidence given test bad-loan volume and propose treatment for thin-file applicants.
- **Step 8 (Stretch — Reason Codes):** Implement `reasons(row, k=2)` comparing earned points against maximum available points per variable to return the top two decline reasons, and apply it to three declined test applicants. Explain why a points scorecard simplifies reason codes and what care is needed when communicating declines to thin-file applicants.
- **Step 9 (Stretch — PSI Monitoring):** Score `recent_applications.csv`, partition training scores into $10$ deciles, compute $\text{PSI}$ (using a $0.0001$ floor for empty cells), and compare the thin-file share and mean score between training and recent applicants. Interpret the $\text{PSI}$ result, evaluate whether it proves scorecard failure, and recommend next steps.
- **Step 10 (Stretch — Challenger Model Comparison):** Fit `HistGradientBoostingClassifier` on raw one-hot-encoded features using both default parameters and a shallow regularized configuration (`max_depth=2, learning_rate=0.05, max_iter=120, min_samples_leaf=60`), comparing test AUC and KS against the scorecard. Evaluate whether replacing the scorecard is sensible and state what must be verified first.
- **Step 11 (Credit Committee Recommendation & Reflection):** Write a $150\text{–}250$ word jargon-free memo to RoadStar's Credit Committee covering unseen performance, the recommended cut-off (approval and bad rates), thin-file treatment, and at least two honest limitations; reflect on the hardest modelling decision and pre-production checks.
