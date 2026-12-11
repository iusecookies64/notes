# 7.1 Types of Exposures: Term Loans vs. Revolving Credit

In Week 6, we spent the entire module answering a single binary classification question: *will this borrower fail to repay?* Using historical financial ratios, logistic regression, machine learning classifiers, and calibration techniques, we produced a **Probability of Default ($\text{PD}$)**—the likelihood that a borrower misses its contractual debt obligations over a given horizon (typically one year). Yet on a real bank balance sheet, knowing *whether* a borrower might default is only one-third of the problem: it tells you nothing about *how much money is actually sitting in the borrower's hands on the day they default*, or *how much of that money the bank will permanently fail to recover*. This week completes the loss equation by following a loan's full life cycle from the legal blueprint of the credit contract (Section 7.1) and the dynamic behavioural forces driving exposure and recovery (Section 7.2), to formal modelling of loss severity and maturity risk (Section 7.3) and pre-default drawdowns (Section 7.4), before confronting real-world data flaws, regulatory rules, and pricing trade-offs (Section 7.5) and testing everything hands-on through simulation and independent model validation (Section 7.6).

Together with $\text{PD}$, **Exposure at Default ($\text{EAD}$)** and **Loss Given Default ($\text{LGD}$)** form the three-pillar formula for **Expected Loss ($\text{EL}$)**—the average monetary loss a bank anticipates losing on a loan over a year and therefore prices directly into its interest rate:

$$
\text{EL} = \text{PD} \times \text{EAD} \times \text{LGD}
$$

Let us read each factor in plain English as if you were running a bank's lending desk:

- **$\text{PD} \in [0, 1]$ (Probability of Default):** The estimated probability that the borrower defaults within the risk horizon (usually $1$ year). If you lend to $100$ identical firms and expect $2$ to fail this year, $\text{PD} = 0.02$ ($2\%$).
- **$\text{EAD} \ge 0$ (Exposure at Default):** Measured in currency units (rupees or dollars), this is the total unpaid balance—borrowed principal plus accrued unpaid interest—the borrower is expected to owe the bank at the exact moment of default. It answers *"how big is the bill when default strikes?"*
- **$\text{LGD} \in [0, 1]$ (Loss Given Default):** A dimensionless fraction (or percentage) measuring the portion of $\text{EAD}$ that the bank permanently loses *after* seizing and selling any pledged security, collecting partial repayments, and paying recovery expenses. It answers *"for every rupee or dollar owed at default, what share is gone forever?"*

Notice the natural sequence tying the last two terms together: **$\text{EAD}$ must be crystallized before $\text{LGD}$ carries economic weight**. Losing $40\%$ of a ₹$1$ exposure means losing $40$ paise—completely trivial—whereas losing the exact same $40\%$ on a ₹$100$ crore corporate exposure wipes out ₹$40$ crore of the bank's financial cushion (its **capital reserves**, the shareholders' money held to absorb severe losses so depositors remain safe). Unlike $\text{PD}$ modelling, which operates primarily on *who* the borrower is (their financial health), estimating $\text{EAD}$ and $\text{LGD}$ depends heavily on *how the credit contract is engineered*—what the borrower is legally allowed to draw, how they behave when running out of cash, what assets back the loan, and how smoothly the broader economy is running. That is why our story starts not with an algorithm, but with the anatomy of bank loan contracts.

## Fund-Based vs. Non-Fund-Based Lending

In everyday speech, people use the word *credit* loosely; in banking, it is an overloaded word that can refer to a loan or borrowing capacity (a *credit facility*), the danger of non-repayment (*credit risk*), or simply a right-hand bookkeeping entry (an accounting *credit*). Here, a **credit facility** is any formal contractual arrangement through which a bank provides funding—or promises to provide funding—to a customer. Before comparing individual loan shapes, commercial bankers split all credit facilities down a foundational balance-sheet line: did cash actually leave the bank's vault on day one, or did the bank only sign a conditional promise to pay someone else?

> [!abstract] Definition: Fund-Based vs. Non-Fund-Based Credit Exposures
> - **Fund-Based Lending:** Credit facilities that involve an immediate or flexible direct outflow of cash from the bank's balance sheet to the borrower (such as short-term loans, long-term loans, cash credits, overdrafts, and revolving credit lines).
> - **Non-Fund-Based Lending:** Off-balance-sheet commitments—such as **letters of credit (LCs)** and **bank guarantees (performance guarantees)**—that involve no upfront cash outlay at inception, generate fee income for the bank, and crystallize into a fund-based exposure only as a **contingent liability** if the customer fails to meet its obligations to a third party.

Think of the real-world mechanism behind a **non-fund-based** facility through a quick intuition check. Suppose an Indian textile importer wants to buy ₹$5$ crore of machinery from a German supplier who does not know or trust the importer. Instead of wiring ₹$5$ crore immediately, the importer's bank issues a **Letter of Credit (LC)** for a small upfront commission (say, $1\%$ per year, earning fee income rather than loan interest). The LC is a written promise from the bank to the German supplier: *"Ship the machinery; if our client fails to pay you when the invoice falls due, we will pay you the ₹$5$ crore directly."* Similarly, a **bank guarantee** (such as a performance guarantee on a highway-construction bid) promises the government that if the contractor walks off the job unfinished, the bank will compensate the government up to the guaranteed cap.

Because no money leaves the bank unless something goes wrong, both instruments sit **off the balance sheet** at origination—not inside the standard "loans disbursed" line item—and represent a **contingent liability**, meaning a payment obligation triggered strictly by a future adverse event. Yet "no cash today" does *not* mean "no default risk." If the importer goes bankrupt right as the ship docks, the German supplier invokes the LC, the bank *must* wire ₹$5$ crore out of its own pocket, and an off-balance-sheet promise instantly morphs into a funded, defaulted loan owed by a bankrupt client. To capture that latent danger inside $\text{EAD}$, banks multiply the promise amount by a **Credit Conversion Factor ($\text{CCF}$)**—a fraction between $0$ and $1$ representing the expected share of an undrawn or off-balance-sheet commitment that will convert into an actual funded loan by the time default occurs. (We will build the full mathematical machinery for $\text{CCF}$ later in this section and formalize regulatory tables in Section 7.4.) Our main focus here, however, is **fund-based lending**, because its day-to-day cash balances directly drive a bank's **risk-weighted assets** (exposures scaled by their level of riskiness to decide how much regulatory capital the bank must lock up).

## Classification of Fund-Based Facilities by Tenure and Flexibility

Even once we narrow our view to fund-based loans, not all cash leaves—or comes back to—the bank in the same way. A factory-building loan looks completely different from a company's daily checking-account overdraft or your personal credit card. Credit risk systems therefore sort every fund-based facility along four structural dimensions: its **maturity horizon** (how long until the contract expires), its **disbursement mechanism** (whether money is handed over all at once or tapped on demand), its **primary repayment source** (where the borrower expects the repayment cash to come from), and its **pre-default exposure behaviour** (how the unpaid balance moves when the borrower runs into financial trouble). Notice also an overloaded piece of jargon right away: here, *short-term* and *long-term* describe the **tenure** (contract length) of a loan, *not* the trading notions of holding a "short" (betting an asset falls) versus "long" (owning an asset) market position.

Sorting funded loans along those four dimensions yields three distinct families:

1. **Short-Term Loans:**
   These facilities carry original maturities of **$1$ year or less** and exist to bridge temporary **working capital** needs—the everyday cash tied up between buying raw materials, holding unsold goods (**inventory**), selling goods on invoice to buyers who have not paid yet (**accounts receivable**), and finally collecting cash. Because the loan funds a single short business cycle, repayment comes straight from converting those **current assets** (assets expected to turn into cash within a year, like inventory and receivables) back into bank deposits. For example, a toy manufacturer might draw a $6\text{-month}$ seasonal line of credit to build inventory ahead of the festive season and pay the entire loan off once retailers settle their invoices. Banks typically secure short-term loans against those prime current assets, occasionally supplemented by extra **collateral securities** (pledged assets the bank can legally seize and sell if the borrower stops paying).
2. **Long-Term Loans (Term Loans):**
   Term loans carry original maturities **exceeding $1$ year**, typically averaging **$3$ to $5$ years** and stretching up to a maximum tenure of around **$10$ years** on standard corporate books. Instead of financing everyday inventory, they fund **non-current fixed assets**—durable investments such as industrial machinery, factory construction, capacity expansion, modernisation, or business diversification that generate cash slowly over many years. Crucially, a term loan is **fully disbursed upfront** as a single lump sum at inception (or released across rigid, predefined milestone instalments, as when a bank pays a builder floor by floor on a housing or infrastructure project loan). The borrower then repays the **principal** (the original borrowed sum) plus **interest** (the fee charged for borrowing) step by step along a fixed **amortising schedule**—think of a monthly EMI or quarterly instalment where every scheduled payment covers the period's interest *and* chips away a slice of the unpaid principal—funded out of the firm's projected ongoing operating cash flows.
3. **Revolving Credit Facilities:**
   Revolving credits—encompassing corporate **cash credit (CC)** accounts (an Indian and Commonwealth commercial banking staple where a firm runs a borrowing account backed by stock and receivables), **secured overdrafts (OD)** (permission to pull a current/checking account balance *below zero* down to an agreed floor, backed by collateral), general working capital lines, and retail **credit cards**—give the borrower continuous flexibility over a horizon of **$1$ year or more**. Instead of handing over a fixed lump sum that strictly shrinks over time, the bank approves a **sanctioned credit limit** (the contractual ceiling). The borrower holds the ongoing right to **draw** cash whenever needed, **repay** part or all of the **current balance** (what is owed right now) as customer payments arrive, and **redraw** again repeatedly without reapplying—paying interest strictly on the amount actually drawn each day. For a quick intuition check, suppose a wholesale distributor has a ₹$50$ lakh cash credit limit: on Monday it draws ₹$30$ lakh to pay a supplier, on Friday customers pay in ₹$20$ lakh dropping the balance to ₹$10$ lakh, and the following Tuesday it redraws ₹$25$ lakh to restock (bringing the balance to ₹$35$ lakh, still under the ₹$50$ lakh ceiling). On corporate books these lines are usually secured against business assets, though certain revolving facilities are structured to convert into fixed term loans later, and some carry **evergreen clauses**—contractual terms that automatically renew the credit line at maturity unless one side formally intervenes.

That automatic-renewal detail looks innocent as a paperwork convenience, yet it hides a classic banking trap:

> [!warning] The Risk of Evergreen Revolving Facilities
> An **evergreen** revolving facility puts the bank at heightened default risk compared to both term loans and standard periodically reviewed credit lines. Because the facility rolls over automatically without a fixed maturity checkpoint forcing active credit re-underwriting, unmonitored structural rollover can obscure slowly deteriorating corporate solvency until distress becomes acute.

Why? With an ordinary $1\text{-year}$ credit line, the borrower must sit across from the credit committee once a year, present freshly audited accounts, and *prove* they still deserve the limit—a built-in stop sign. An evergreen clause removes that mandatory checkpoint, letting a slowly bleeding firm keep borrowing year after year (paying interest on old cash flows with newly drawn funds) until it suddenly collapses. The table below brings all three fund-based facility families side by side for quick comparison:

| Structural Dimension | Short-Term Loans | Long-Term (Term) Loans | Revolving Credits |
| :--- | :--- | :--- | :--- |
| **Maturity Horizon** | $\le 1$ year | $> 1$ year (typically $3\text{--}5$ yrs, up to $\sim 10$ yrs) | Multi-year commitment ($\ge 1$ year; may be evergreen) |
| **Primary Purpose** | Temporary working capital (inventory, receivables) | Fixed assets, expansion, modernisation | Ongoing day-to-day working capital / liquidity |
| **Disbursement Mechanism** | Drawn for seasonal cycle | Fully disbursed upfront (or fixed schedule) | Continuous draw, repay, and redraw up to limit |
| **Primary Repayment Source** | Conversion of current assets to cash | Projected operating cash flows (amortising) | Operational cash inflows |
| **Pre-Default Exposure Path** | Cyclical within annual window | Predictable deterministic decay | Volatile; spikes sharply under financial distress |

## Why Facility Structure Dictates Both EAD and LGD

Now comes the central question that turns facility taxonomy into quantitative risk modelling: *what goes wrong if a data scientist accidentally dumps a revolving credit line into the same pipeline as a term loan?* To see why that misclassification wrecks risk estimates, trace what actually happens inside a struggling company during the months before bankruptcy.

For a **fully disbursed term loan**, the entire sanctioned sum left the bank on day one; there is zero leftover room for the borrower to pull additional cash. Every time the borrower pays a scheduled instalment, unpaid principal drops deterministically down the **amortisation table** (the pre-agreed calendar showing the remaining balance after each payment). If the firm hits a crisis in year three—say a ₹$10$ crore factory loan has already been paid down to ₹$6.2$ crore—the borrower *cannot* walk back into the bank and demand the ₹$3.8$ crore it already repaid. The bank therefore knows its default exposure with near precision: whatever unpaid principal remains, plus **accrued interest** (interest that has accumulated since the borrower's last payment date and remains unpaid when default occurs):

$$
\text{EAD}_{\text{term loan}} \approx \text{Outstanding Principal} + \text{Accrued Interest}
$$

Here, $\text{Outstanding Principal}$ is the unamortised loan balance currently sitting on the bank's accounting books, and $\text{Accrued Interest}$ captures the earned-but-uncollected interest during the missed-payment window leading up to formal default.

For a **revolving credit facility**, the story flips completely—producing a famous credit-risk phenomenon often nicknamed the **"run to default."** At any moment, the borrower's **sanctioned limit** splits into two distinct buckets: the **drawn balance** (cash already borrowed and sitting on the bank's balance sheet) and the **undrawn commitment** (the remaining unused headroom, equal to $\text{Sanctioned Limit} - \text{Drawn Balance}$). During calm, healthy times, a mid-sized exporter with a ₹$20$ crore cash credit limit might comfortably float around a ₹$8$ crore drawn balance, keeping ₹$12$ crore untouched as a rainy-day buffer. Now imagine raw-material prices suddenly double or foreign tariffs freeze export orders. Even a completely honest, well-intentioned business owner will instinctively swipe deep into that remaining ₹$12$ crore—buying emergency inputs, covering late customer invoices, paying worker salaries, and keeping the lights on while desperately hoping the storm passes. And in the worst case—a strategic or fraudulent corporate defaulter, or a retail consumer who just lost their job and loads groceries, rent, and cash advances onto a ₹$3$ lakh credit card—the borrower drains virtually every last rupee of the available limit *right before* declaring default.

Pause and appreciate the agonising dilemma this creates for the bank. In real time, an honest company riding out a temporary $45\text{-day}$ customer delay *and* a dying company spiralling toward insolvency look eerily similar on a bank screen: both start drawing more cash from their revolving line. If the bank slams the brakes and freezes the credit line too early, it strangles a healthy, profitable client's working capital (potentially *causing* the very failure it feared, while ruining its commercial reputation). If the bank hesitates too long, the borrower vacuums up the entire remaining limit precisely as its default probability peaks.

Because of this pre-default drawdown behaviour, estimating $\text{EAD}$ on a revolving line cannot stop at today's drawn balance. Instead, it starts with what is already out the door and adds the expected fraction of the remaining undrawn room that the borrower will pull before collapsing, scaled by the **Credit Conversion Factor ($\text{CCF}$)**:

$$
\text{EAD}_{\text{revolving}} = \text{Drawn Amount} + \left(\text{Undrawn Commitment} \times \text{CCF}\right)
$$

In this formula, $\text{Drawn Amount}$ is the cash currently owed today (already $100\%$ exposed), $\text{Undrawn Commitment} = \text{Sanctioned Limit} - \text{Drawn Amount}$ is the unused credit room still legally open to the borrower, and $\text{CCF} \in [0, 1]$ is the expected proportion of that unused room converted into fresh debt prior to default. (Returning to our exporter with ₹$20$ crore limit and ₹$8$ crore drawn—leaving ₹$12$ crore undrawn—if history suggests similar stressed borrowers pull $50\%$ of their spare room before failing, $\text{CCF} = 0.50$, so expected additional draw is ₹$6$ crore and $\text{EAD}_{\text{revolving}} = \text{₹}8 + \text{₹}6 = \text{₹}14$ crore.) Crucially, empirical default studies show that $\text{CCF}$ is anything but a fixed universal constant: under benign economic conditions, high-quality corporate borrowers tend to exhibit a $\text{CCF}$ near $0.25$, whereas during severe downturns or acute distress, $\text{CCF}$ across vulnerable sectors can surge toward $0.85$.

Even more dangerously, a revolving drawdown does *not* stay neatly quarantined inside $\text{EAD}$—it immediately spills over and worsens **$\text{LGD}$**. Formally, $\text{LGD}$ expresses the bank's permanent net loss as a percentage of the exposure standing at default, after selling collateral, gathering recoveries, and subtracting workout expenses:

$$
\text{LGD} = \frac{\text{EAD} - \text{Net Recovery}}{\text{EAD}} = 1 - \text{Recovery Rate}
$$

Here, the numerator $\text{EAD} - \text{Net Recovery}$ is the unrecovered currency loss, the denominator is the full balance owed on default day, and $\text{Recovery Rate} = \frac{\text{Net Recovery}}{\text{EAD}}$ is the fraction of that owed balance successfully salvaged. To see the spillover in a $2\text{-sentence}$ intuition check, suppose our exporter pledged a warehouse whose net liquidation value is fixed at ₹$8$ crore. If the exporter defaulted while only ₹$8$ crore was drawn, the warehouse would cover the entire debt ($\text{Recovery Rate} = 8/8 = 100\%$, $\text{LGD} = 0\%$); but if a pre-default run doubles $\text{EAD}$ to ₹$16$ crore against that *exact same* ₹$8$ crore warehouse, recovery plunges to $8/16 = 50\%$ and $\text{LGD}$ explodes from $0\%$ to $50\%$!

Compare the two facility types again. On a **term loan**, the loan is usually secured by the fixed asset purchased with the proceeds, and as the borrower amortises principal downward, collateral coverage stays steady or even strengthens. On a **revolving facility**, sudden pre-default drawdowns inflate the denominator ($\text{EAD}$) rapidly against a largely fixed pool of collateral—**diluting collateral coverage** and pushing $\text{LGD}$ upward at the very same instant. Under **Basel III** (the international banking rulebook prescribing how much equity capital banks must hold against risk), this creates a vicious four-step domino chain that rapidly depletes regulatory capital reserves:

1. Corporate financial distress triggers acute liquidity shortages (the firm runs short of ready cash to pay near-term bills).
2. On revolving lines, the borrower rapidly draws down undrawn commitments ("run to default"), spiking $\text{EAD}$ right before insolvency.
3. Expanded $\text{EAD}$ dilutes fixed collateral protection, pushing $\text{LGD}$ upward simultaneously.
4. Surging $\text{PD}$, $\text{EAD}$, and $\text{LGD}$ multiply together into severe **unexpected losses** (losses far above the normal yearly average) that directly erode the bank's regulatory capital reserves.

Before testing these numbers on worked examples, watch out for three pitfalls that routinely trip up newcomers to credit risk:

> [!warning] Three Common Credit Risk Misconceptions
> 1. **Facility commitment does not equal exposure:** The sanctioned credit limit sets an upper bound (ignoring rare over-limit interest or fee accruals), not the expected exposure itself; true $\text{EAD}$ depends on both the current drawn balance and the calibrated $\text{CCF}$ applied to the undrawn portion.
> 2. **Revolving credits are not inherently riskier merely because they are flexible:** Flexibility serves legitimate day-to-day liquidity needs; the elevated risk comes specifically from *behavioural drawdowns during distress* (and unmonitored evergreen rollovers), not from flexibility in isolation.
> 3. **$\text{EAD}$ is not static:** Exposure evolves dynamically over time—stepping smoothly down amortisation schedules for term loans and swinging along liquidity-driven drawdown trajectories for revolving lines.

Let us solidify these structural distinctions with two concrete worked examples.

> [!example] Example: Classifying Credit Facilities by Type
> A manufacturing company approaches a bank for two distinct credit facilities:
> - **Facility A:** A $4\text{-year}$ loan to purchase specialised manufacturing machinery, to be repaid from the firm's projected operating cash flows.
> - **Facility B:** A flexible working capital line that the company can draw and repay repeatedly over the year as its inventory and receivables cycle turns over.
>
> Classify both facilities and explain why accurate classification is essential for risk modelling.

**Solution:**
Let us walk through each request using our four structural criteria: maturity horizon, economic purpose, disbursement mechanism, and primary repayment source.

**Facility A** has an original maturity greater than $1$ year ($4$ years), funds a durable non-current fixed asset (specialised machinery) rather than short-lived stock, and relies on systematic amortising repayments generated by the firm's projected operating cash flows. That places Facility A squarely in the **long-term loan (term loan)** bucket. Because the full principal is handed over upfront (leaving zero undrawn headroom for the borrower to pull later), its $\text{EAD}$ follows a predictable, deterministic downward amortisation schedule, and its collateral (the machinery) covers a steadily shrinking balance.

**Facility B** lets the manufacturer draw, repay, and redraw cash repeatedly throughout the year as raw materials turn into inventory, sales turn into accounts receivable, and receivables turn back into cash. Even though its usage fluctuates with the annual cycle, that continuous borrow-repay-redraw optionality unambiguously classifies Facility B as a **revolving credit facility**. Unlike Facility A, it splits into a currently drawn balance and an undrawn commitment; if the manufacturer runs into trouble, it can rapidly pull the unused portion right before defaulting. Modelling Facility B therefore demands behavioural or $\text{CCF}\text{-based}$ $\text{EAD}$ estimation (and accounting for potential collateral dilution in $\text{LGD}$) rather than simply reading today's balance off the ledger. Misclassifying it as a term loan would severely understate the bank's true loss exposure during distress. $\blacksquare$

> [!example] Example: Divergent EAD Behaviour and CCF Sensitivity Across Facility Types
> A bank extends two $\$5\text{ million}$ credit facilities to two different corporate borrowers entering financial distress:
> - **Borrower A** holds a fully disbursed term loan whose principal has amortised down to an outstanding balance of $\$4.2\text{ million}$.
> - **Borrower B** holds a $\$5\text{ million}$ revolving credit line with $\$2\text{ million}$ currently drawn and $\$3\text{ million}$ undrawn.
>
> 1. Compute $\text{EAD}$ for both borrowers assuming a calibrated $\text{CCF}$ of $0.65$ for Borrower B.
> 2. Evaluate the sensitivity of Borrower B's $\text{EAD}$ if accelerating distress drives $\text{CCF}$ up to $0.85$, versus if strict covenant monitoring suppresses $\text{CCF}$ down to $0.20$.

**Solution:**
At a superficial glance at the bank's accounting balance sheet today, Borrower A looks more than twice as risky in exposure terms ($\$4.2$ million owed versus only $\$2.0$ million for Borrower B). Let us see whether that impression survives proper $\text{EAD}$ modelling.

**1. Baseline $\text{EAD}$ Comparison:**
For **Borrower A (Term Loan)**, the entire $\$5$ million left the bank on day one, and Borrower A has already paid off $\$0.8$ million. Because there is no undrawn commitment left to tap—and ignoring early prepayments or additional missed accrued interest not specified here—exposure stays anchored right at the current amortised principal balance:

$$
\text{EAD}_A = \$4.20\text{ million}
$$

For **Borrower B (Revolving Credit)**, we add the already-drawn balance ($\$2.0$ million, $100\%$ exposed today) to the expected pre-default drawdown out of the $\$3.0$ million undrawn cushion using the baseline $\text{CCF} = 0.65$:

$$
\begin{aligned}
\text{EAD}_B &= \$2.0\text{M} + (\$3.0\text{M} \times 0.65) \\
&= \$2.0\text{M} + \$1.95\text{M} = \$3.95\text{ million}
\end{aligned}
$$

Already, Borrower B's expected default exposure has nearly doubled relative to its current drawn balance, climbing from $\$2.0$ million to $\$3.95$ million—almost matching Borrower A.

**2. Sensitivity of Borrower B's $\text{EAD}$ to $\text{CCF}$:**
Now keep the sanctioned limit ($\$5$ million) and current balance ($\$2$ million) untouched, and vary only how aggressively Borrower B drains the $\$3$ million undrawn portion before default:

- **Accelerating distress ($\text{CCF} = 0.85$):** If the bank fails to intervene as liquidity dries up and Borrower B uses $85\%$ of its remaining headroom,
  $$
  \text{EAD}_B = \$2.0\text{M} + (\$3.0\text{M} \times 0.85) = \$2.0\text{M} + \$2.55\text{M} = \$4.55\text{ million}
  $$
- **Strict covenant monitoring ($\text{CCF} = 0.20$):** Conversely, if the bank tracks early-warning contract rules closely and freezes most of the line so only $20\%$ of the unused room escapes before default,
  $$
  \text{EAD}_B = \$2.0\text{M} + (\$3.0\text{M} \times 0.20) = \$2.0\text{M} + \$0.60\text{M} = \$2.60\text{ million}
  $$

Look at the dramatic reversal: despite owing less than half of Borrower A's ledger balance today ($\$2.0$ million vs. $\$4.2$ million), an unchecked distress drawdown ($\text{CCF} = 0.85$) lifts Borrower B's $\text{EAD}$ to $\$4.55$ million—*surpassing* Borrower A's term loan exposure. On the other hand, tight monitoring pulls Borrower B all the way down to $\$2.60$ million. That $\$1.95$ million swing (nearly $\$2$ million on a single $\$5$ million facility!) shows why getting both facility classification and $\text{CCF}$ calibration right is indispensable for bank capital adequacy. $\blacksquare$

## Applied AI and Machine Learning for Exposure Classification and Monitoring

In a major commercial bank juggling tens of thousands of bespoke corporate loan agreements—many running hundreds of PDF pages—and millions of daily account transactions, relying on manual spreadsheet tagging and once-a-year reviews leaves the bank permanently one step behind a distressed borrower's "run to default." Modern risk platforms therefore treat credit facilities as live, evolving operational structures managed by integrated AI and machine learning pipelines:

- **Natural Language Processing (NLP) for Document Parsing:** Using named entity recognition and semantic parsing, NLP engines scan unstructured credit agreements, term sheets (the summary deal outlines signed before full legal contracts), and legal filings to extract sanctioned limits, tenures, evergreen renewal clauses, and collateral descriptions automatically—routing each facility into the right term-loan or revolving $\text{EAD}$ and $\text{LGD}$ modelling pipeline without human transcription errors.
- **Transactional Anomaly Detection:** By learning each borrower's normal baseline monthly drawdown distribution, anomaly detection algorithms spot unusual utilisation surges—for instance, a revolving client's monthly draw abruptly jumping from $\$50{,}000$ to $\$200{,}000$—or flag term loans whose irregular payment behaviour starts mimicking distressed revolving accounts, alerting credit officers months before a missed payment triggers formal default.
- **Dynamic Facility-Level $\text{CCF}$ Models:** Moving past blunt historical bucket averages, supervised ML models ingest high-frequency signals—how fast the client is drawing down (**drawdown velocity**), how close they sit to breaching loan contract limits (**covenant compliance headroom**), whether their everyday cash deposit balance is shrinking, and macroeconomic stress indicators—to refresh facility-specific $\text{CCF}$ and $\text{EAD}$ estimates continuously.
- **Proactive Mitigation Workflows:** When an early-warning anomaly trips, the workflow automatically recalculates $\text{EAD}$ and the resulting **capital charge** (the extra equity capital the bank must set aside against that loan) and notifies credit officers to tighten contract terms, freeze undrawn lines, or request extra collateral *before* insolvency materialises.

We have just seen *that* facility structure turns $\text{EAD}$ and $\text{LGD}$ into moving targets—Borrower B's exposure alone swung by nearly $\$2$ million as $\text{CCF}$ shifted from $0.20$ to $0.85$. Naturally, the next question is: *what exact economic, legal, and behavioural forces push $\text{EAD}$ and $\text{LGD}$ from calm-weather numbers to crisis-level numbers?* Let us zoom inside those drivers in Section 7.2.

---

# 7.2 Key Drivers of EAD and LGD

In simplified loan-pricing spreadsheets, it is tempting to compute $\text{EAD}$ and $\text{LGD}$ once on the day the loan is signed (**at origination**) and freeze them as permanent constants for the rest of the loan's life. Why does that static view create such a dangerous illusion of safety? Picture a logistics company holding a $\$20$ million revolving credit line secured by its fleet of delivery trucks, with $\$8$ million drawn during a healthy economy. When a sharp recession strikes, the three pillars of credit loss do *not* politely take turns moving one at a time—they deteriorate *together*. As freight demand dries up, the firm's probability of default jumps; simultaneously, the firm aggressively pulls its remaining credit line to pay fuel and driver wages, driving actual exposure from $\$8$ million toward $\$15$ million (nearly doubling $\text{EAD}$); and at the exact same moment, rival trucking companies are also going bust and dumping trucks onto the used market while court recovery timelines stretch, slashing the resale recovery on the pledged fleet from $65\%$ to $50\%$ (pushing $\text{LGD}$ up from $35\%$ to $50\%$). Notice the multiplicative punch right there: conditional on default, a static calculation sees only $\$8\text{M} \times 35\% = \$2.8$ million (roughly $\$3$ million) at risk, whereas the distressed reality delivers $\$15\text{M} \times 50\% = \$7.5$ million (close to $\$8$ million). Across an entire portfolio where $\text{PD}$, $\text{EAD}$, and $\text{LGD}$ all surge in lockstep, a static model predicting $\$3$ million in expected loss can easily suffer $\$8$ million in realised losses. To replace brittle origination snapshots with realistic models, we need to dissect the exact behavioural, contractual, and economic drivers moving $\text{EAD}$ and $\text{LGD}$ over time.

## Drivers of Exposure at Default (EAD)

Three tightly linked forces determine how close a borrower's actual balance at default climbs toward its sanctioned credit ceiling.

### 1. Outstandings and Undrawn Commitments

Every flexible credit facility's **sanctioned limit** is partitioned at any observation date into two economically distinct parts: **outstandings** (the funded cash balance already withdrawn, representing direct **on-balance-sheet exposure** that the bank is already financing) and **undrawn commitments** (the remaining promised credit room the borrower is legally free to access on demand, representing **contingent exposure** sitting off the balance sheet until tapped).

Why is the undrawn slice so volatile? Because it triggers a classic economic incentive distortion called **moral hazard**—the tendency of one party to take riskier or more self-serving actions once another party bears the financial downside. When a firm is healthy, drawing spare credit means paying unnecessary interest, so management leaves the line idle. The moment insolvency looms, the calculation flips: management faces severe upside if emergency cash buys enough time to survive, while the *bank* absorbs most of the downside loss if the rescue fails. Because the firm also knows no *other* lender will offer fresh loans to a sinking business, its existing undrawn commitment becomes the cheapest—and last—lifeline on earth. Consequently, the probability of drawing extra cash races toward certainty as default approaches.

### 2. The Loan Equivalency Factor (LEF)

In finance, an **option** is a contractual *right*, without an *obligation*, to take an action whenever it benefits the holder. An undrawn revolving credit line hands the borrower a built-in drawdown option: it may pull ₹$0$ or pull the entire remaining ceiling. Because the bank cannot know in advance which path the borrower will choose, the fraction of the undrawn commitment drawn prior to default must be modelled as a **random (stochastic) variable**. When estimating that expected fraction directly from borrower behaviour, risk analysts call it the **Loan Equivalency Factor ($\text{LEF}$)** (often written equivalently as **$\text{LEQ}$**, for *Loan Equivalency*, in industry practice).

> [!abstract] Definition: Loan Equivalency Factor (LEF) and Dynamic EAD
> The **Loan Equivalency Factor ($\text{LEF} \in [0, 1]$)** is the expected fraction of a facility's currently undrawn commitment that a borrower will draw down prior to default, modelled as a function of facility type, borrower creditworthiness just before default, and proximity to distress:
> $$
> \text{EAD} \approx \text{Outstandings} + \left(\text{LEF} \times \text{Undrawn Commitment}\right)
> $$

Unpacking the equation term by term: $\text{Outstandings}$ is the currency balance already drawn right now; $\text{Undrawn Commitment} = \text{Sanctioned Limit} - \text{Outstandings}$ is the spare capacity still available; multiplying by $\text{LEF}$ converts that uncertain future credit room into its "loan-equivalent" cash amount expected to be drawn before bankruptcy; and summing the two gives projected $\text{EAD}$. If you notice that this formula looks structurally identical to the $\text{CCF}$ formula from Section 7.1, your eyes are not deceiving you! Both multiply the undrawn balance to turn it into expected additional debt; as a working convention (which we will formalize side by side in Section 7.4), **$\text{LEF}$** typically denotes a dynamic, *behavioural* estimate calibrated from a bank's own borrower drawdown histories, whereas **$\text{CCF}$** is the broader—and official Basel regulatory—term covering standardised supervisory lookup tables as well as off-balance-sheet items like letters of credit.

Empirically, $\text{LEF}$ spans almost the full $[0, 1]$ interval depending on *who* is borrowing:

- **Investment-grade corporates** (large, financially strong companies carrying top external credit ratings—roughly $\text{BBB-}$ and above—indicating very low default risk and disciplined treasury access to multiple funding markets) typically exhibit low $\text{LEF}$ values around **$10\%$**.
- **Mid-market firms** (medium-sized businesses more dependent on bank lines for liquidity) sit near the middle, around **$40\%$**.
- **Distressed high-yield borrowers** (lower-rated, riskier companies below investment grade, often called "speculative-grade" because investors demand high interest yields to lend to them) and **retail credit card holders** routinely exceed **$80\%$**, because once distress hits, cardholders and cash-starved firms max out every available rupee or dollar of limit.

### 3. Covenants, Embedded Options, and Information Asymmetry

If a bank knows struggling borrowers try to raid their undrawn credit lines, why does it not simply shut the tap off? In theory, banks protect themselves using **loan covenants**—binding legal clauses written into the loan contract that require the borrower to do certain things (such as submitting quarterly financial statements or insuring pledged machinery), forbid risky actions (such as taking on secret extra debt or selling off core factories), or maintain hard financial health ratios (for instance, keeping debt below $3$ times annual operating profit). If a borrower breaks a covenant, the lender gains the contractual right to demand extra collateral, hike the interest rate, or freeze the undrawn commitment immediately.

Seen analytically, covenants create **embedded options** built directly inside the loan contract—meaning drawdown and cancellation rights bundled into a loan rather than traded separately on an exchange. The borrower holds the option to draw cash; through covenants, the bank holds the counter-option to cancel the undrawn line early upon detecting trouble.

In practice, however, those two embedded options do not race on a level playing field because of **information asymmetry**—a structural imbalance where one party to a contract possesses critical private information that the other side lacks. Put bluntly, *the borrower almost always discovers its own impending crisis weeks or months before the bank does*. Imagine a factory losing its biggest customer on April 5. The bank will not see the damage until the company compiles, audits, and submits its quarterly financial statements in late July—and even after spotting a covenant breach, the bank's credit committee may take days or weeks of legal review to issue a line-freeze notice. In that operational lag window, the borrower exercises its drawdown option first, sweeping out cash before the bank can exercise its cancellation option. Conversely, when a bank builds tight covenants, monitors real-time account cash flows, and executes early-close rights swiftly, it cuts off the escape window and effectively drives $\text{LEF}$ close to **$0$** before formal default occurs.

Let us plug realistic numbers into the dynamic $\text{EAD}$ formula to see how strongly even a modest shift in $\text{LEF}$ moves the bank's exposure.

> [!example] Example: Applying the EAD Formula and Testing LEF Sensitivity
> A corporate client holds a $\$20\text{ million}$ revolving credit facility with a current outstanding balance of $\$8\text{ million}$. Based on the borrower's rating class and facility type, the bank's risk model assigns a Loan Equivalency Factor of $\text{LEF} = 0.40$.
> 1. Calculate the borrower's estimated $\text{EAD}$.
> 2. Determine the impact on $\text{EAD}$ if a credit downgrade increases the estimated $\text{LEF}$ to $0.60$.
> 3. Compare $\text{EAD}$ across $\text{LEF} \in \{0.20, 0.40, 0.60, 0.80\}$ to illustrate parameter sensitivity.

**Solution:**
Before applying any conversion factor, we always carve out the **undrawn commitment**—the spare borrowing capacity sitting between the current balance and the sanctioned limit (since the $\$8$ million already drawn is guaranteed to be exposed at $100\%$):

$$
\text{Undrawn Commitment} = \$20\text{M} - \$8\text{M} = \$12\text{ million}
$$

1. **Baseline Estimate ($\text{LEF} = 0.40$):**
   An $\text{LEF}$ of $0.40$ expects this borrower to pull $40\%$ of its remaining $\$12$ million cushion prior to defaulting:
   $$
   \begin{aligned}
   \text{Expected Additional Drawdown} &= 0.40 \times \$12\text{M} = \$4.8\text{ million} \\
   \text{EAD} &= \$8.0\text{M} + \$4.8\text{M} = \$12.8\text{ million}
   \end{aligned}
   $$
   Pause and compare that to the naive balance-sheet balance: the planned default exposure of $\$12.8$ million is already **$60\%$ higher** than today's $\$8$ million ledger balance ($\frac{4.8}{8.0} = 0.60$).

2. **Post-Downgrade Estimate ($\text{LEF} = 0.60$):**
   Now suppose the client's credit rating is downgraded. Even if the borrower has *not yet withdrawn a single extra dollar today*, its worsening credit quality signals higher future drawdown hunger, raising $\text{LEF}$ to $0.60$:
   $$
   \begin{aligned}
   \text{Expected Additional Drawdown} &= 0.60 \times \$12\text{M} = \$7.2\text{ million} \\
   \text{EAD} &= \$8.0\text{M} + \$7.2\text{M} = \$15.2\text{ million}
   \end{aligned}
   $$
   That $20\text{ percentage-point}$ increase in $\text{LEF}$ adds $\$2.4$ million straight onto the bank's projected default exposure ($\text{EAD}$ jumps from $\$12.8$ million to $\$15.2$ million).

3. **Linear Sensitivity Across $\text{LEF}$:**
   Notice the geometry of $\text{EAD} = \$8.0\text{M} + (\$12.0\text{M})\cdot\text{LEF}$: holding outstandings ($\$8$ million) and the undrawn commitment ($\$12$ million) fixed, $\text{EAD}$ is a straight line in $\text{LEF}$ with slope equal to the undrawn commitment ($\$12$ million). Every $+0.10$ uptick in $\text{LEF}$ therefore pushes $\text{EAD}$ up by exactly $0.10 \times \$12\text{M} = \$1.2$ million:
   - At $\text{LEF} = 0.20$: $\text{EAD} = \$8.0\text{M} + 0.20(\$12\text{M}) = \$10.4\text{ million}$.
   - At $\text{LEF} = 0.40$: $\text{EAD} = \$12.8\text{ million}$.
   - At $\text{LEF} = 0.60$: $\text{EAD} = \$15.2\text{ million}$.
   - At $\text{LEF} = 0.80$: $\text{EAD} = \$8.0\text{M} + 0.80(\$12\text{M}) = \$17.6\text{ million}$.

   When a facility carries a large undrawn commitment relative to its drawn balance, $\text{LEF}$ acts as a giant leverage knob—often serving as the single most sensitive parameter determining how hard a credit event hits the bank's balance sheet. $\blacksquare$

## Drivers of Loss Given Default (LGD)

Once default occurs and the exposure bill ($\text{EAD}$) freezes, attention shifts from the loan-origination desk to the bank's recovery team. The post-default process—whether negotiating a debt restructuring, collecting partial payments, or dragging the borrower through insolvency court to auction off pledged assets—is known in banking as a **workout**. At the end of that workout, **$\text{LGD}$** captures the proportion of $\text{EAD}$ permanently wiped out:

$$
\text{LGD} \approx 1 - \text{Recovery Rate}
$$

Here, $\text{Recovery Rate}$ is the ratio of net recovered economic value to $\text{EAD}$. Rather than a single arbitrary percentage shaved off a loan, $\text{LGD}$ represents the **expected economic severity of loss**, governed by three interacting forces:

1. **Collateral Quality, Haircuts, and Liquidity:**
   When a lender holds **collateral** (specific borrower assets pledged as legal security against non-repayment), recovery starts with what those assets actually fetch when sold under pressure. **Liquidity** here measures how fast an asset can be turned into cash *without* slashing its asking price. Cash deposits, government bonds, or prime city real estate are highly liquid and preserve most of their value. By contrast, custom-built industrial lathes, half-finished factories, or perishable agricultural stock are deeply illiquid and sell at steep forced-sale discounts called **collateral haircuts**. *(Note an overloaded term: in collateral management, a **haircut** is the percentage subtracted from an asset's normal market price to estimate its fire-sale value—for instance, if a machine valued at ₹$1$ crore fetches only ₹$60$ lakh at a bankruptcy auction, that is a $40\%$ collateral haircut. Later in finance, you may also hear "taking a haircut" in debt restructuring, meaning a lender agrees to forgive a fraction of the owed loan balance itself.)* Crucially, collateral values are **strongly cyclical**: during a broad economic downturn, real estate, factory equipment, inventories, and unpaid receivables all drop in market value *precisely when* borrower defaults spike, pushing recovery rates down just as default rates surge.
2. **Seniority of the Claim:**
   A company funds itself through a layered stack of financing called its **capital structure**—equity shares at the very bottom (absorbing losses first), various tiers of debt in the middle, and secured bank loans near the top. **Seniority** defines the bank's legal spot in the payout queue when a bankrupt company's assets are liquidated. A **lien** (or legally registered security claim) ties a specific asset to a specific lender: a **first-lien senior secured** lender stands at the very front of the queue for the sale proceeds of that asset, whereas a **junior unsecured** lender has no specific pledged asset and must wait behind every senior creditor to collect whatever crumbs remain. *(In real statutory bankruptcies, national laws also carve out "super-priority" dues—such as unpaid employee wages, provident funds, and government taxes—that get paid even before general creditors.)* Think of a quick intuition check: suppose a failed company owes ₹$8$ crore to Bank Senior (first-lien secured) and ₹$8$ crore to Bank Junior (unsecured), and liquidating the entire company raises ₹$10$ crore. Rather than splitting the ₹$10$ crore $50\text{--}50$, the law pays Bank Senior *in full* first (₹$8$ crore recovered, $0\%$ loss), leaving only ₹$2$ crore for Bank Junior ($25\%$ recovered, $75\%$ loss)! In real banking portfolios, first-lien senior secured loans backed by real estate can recover up to **$\sim 80\%$** ($\text{LGD} \approx 20\%$), whereas junior unsecured claims standing at the back of the line may recover as little as **$10\text{--}20\%$** ($\text{LGD} \approx 80\text{--}90\%$). Two loans of identical rupee size, originated on the same day to the *exact same borrower*, can therefore carry wildly different $\text{LGD}$s purely because of collateral and seniority.
3. **Direct and Indirect Costs of Recovery (Workout Frictions):**
   Collecting money from a defaulted borrower is neither free nor instant, which is why bankers draw a sharp line between two overloaded adjectives: **gross** versus **net**. **Gross recovery** is the raw sticker price earned at the collateral auction *before* paying anyone to run the recovery; **net recovery** is what actually stays in the bank's vault *after* deducting all workout costs. Those frictions arrive in two forms:
   - **Direct workout costs:** Actual out-of-pocket bills paid during recovery—lawyers' fees (which balloon rapidly during contested corporate litigation), third-party collection agency commissions, security and maintenance for seized warehouses, auction expenses, and internal recovery-department administrative overhead.
   - **Indirect (financial) opportunity costs:** Even when cash eventually arrives, corporate bankruptcy workouts routinely drag on for **$2$ to $5$ years**. Throughout those years, the bank's funds stay frozen in a non-earning defaulted asset—forgoing the interest income it could have earned by relending that money to a healthy client, while the **time value of money** erodes the economic worth of a distant payout (receiving ₹$100$ crore three years from now is worth far less today than ₹$100$ crore in hand right now, because today's ₹$100$ crore can be invested immediately). We will calculate this discounting effect explicitly in Section 7.6.

   That explains a classic maxim repeated by seasoned commercial bankers: *certain cash recovered today is far more valuable than a slightly larger, uncertain recovery promised years later*. Today's ₹$60$ lakh goes straight back to work generating interest tomorrow; a promised ₹$65$ lakh arriving four years later loses present value every month, burns ongoing legal bills, and risks collapsing altogether if seized machinery rusts or real estate cools. Because national **insolvency and bankruptcy codes** dictate how fast creditors can seize collateral and settle court disputes, the strength of a country's legal system directly governs both workout duration and legal expense—and therefore $\text{LGD}$.

Let us watch all three $\text{LGD}$ drivers—workout costs, macroeconomic downturns, and seniority—at work in a three-part worked example.

> [!example] Example: Recovery Waterfall, Economic Downturn, and Seniority Disparity in LGD
> Evaluate the following three credit loss scenarios:
> 1. **Recovery Waterfall:** A $\$10\text{ million}$ exposure defaults. Liquidating pledged collateral yields $\$6.5\text{ million}$ in gross proceeds, while legal fees, auction expenses, and administrative workout overhead consume $\$0.5\text{ million}$. Compute net recovery, net loss, and effective $\text{LGD}$.
> 2. **Normal vs. Downturn Cycle:** A $\$10\text{ million}$ secured loan has an expected net recovery rate of $65\%$ in normal economic conditions. During a severe macroeconomic downturn, collateral illiquidity and court delays drop expected recovery by $15$ percentage points to $50\%$. Compare $\text{LGD}$ and expected loss across both regimes.
> 3. **Seniority Disparity Under Stress:** Under downturn conditions, compare a $\$5\text{ million}$ senior secured loan (expected recovery $70\%$) against an identical $\$5\text{ million}$ junior unsecured loan (expected recovery $10\%$).

**Solution:**
Let us quantify each driver individually while holding the others steady.

1. **Recovery Waterfall (Gross vs. Net Recovery):**
   Notice first that we must deduct the $\$0.5$ million in direct workout expenses from the $\$6.5$ million in *gross* auction proceeds before dividing by $\text{EAD} = \$10.0$ million (here treating the timing as already aligned to focus on direct expenses):
   $$
   \begin{aligned}
   \text{Net Recovery} &= \$6.5\text{M} - \$0.5\text{M} = \$6.0\text{ million} \\
   \text{Net Recovery Rate} &= \frac{\$6.0\text{M}}{\$10.0\text{M}} = 60\% \\
   \text{LGD} &= 1 - 0.60 = 0.40 \text{ (or } 40\% \text{)}, \qquad \text{Net Loss} = \$10.0\text{M} - \$6.0\text{M} = \$4.0\text{ million}
   \end{aligned}
   $$
   If a sloppy analyst plugged raw *gross* proceeds ($\$6.5$ million) straight into the formula and ignored the $\$0.5$ million in workout bills, they would calculate $\text{LGD} = 1 - 0.65 = 35\%$—understating true economic loss severity by a full $5$ percentage points ($\$0.5$ million).

2. **Normal vs. Downturn Cycle:**
   Now keep $\text{EAD} = \$10$ million fixed and flip only the state of the broader economy:
   - **Normal conditions ($65\%$ recovery):**
     $$
     \text{LGD}_{\text{normal}} = 1 - 0.65 = 35\%, \qquad \text{Loss} = \$10\text{M} \times 0.35 = \$3.5\text{ million}
     $$
   - **Downturn conditions ($50\%$ recovery):**
     $$
     \text{LGD}_{\text{downturn}} = 1 - 0.50 = 50\%, \qquad \text{Loss} = \$10\text{M} \times 0.50 = \$5.0\text{ million}
     $$
   Watch the relative magnification: a $15\text{ percentage-point}$ dip in recovery might sound modest at first blush, yet without any change in loan principal or default probability, it widens the dollar loss from $\$3.5$ million to $\$5.0$ million—an extra $\$1.5$ million, which is a $\frac{1.5}{3.5} \approx 43\%$ *jump* in loss severity!

3. **Seniority Disparity Under Stress:**
   Finally, compare two loans of the exact same $\$5$ million exposure inside the same recessionary regime, differing only in collateral protection and payout priority:
   - **Senior secured ($\$5\text{M}$, $70\%$ recovery):** $\text{LGD} = 1 - 0.70 = 30\% \implies \text{Loss} = \$5\text{M} \times 0.30 = \$1.5\text{ million}$.
   - **Junior unsecured ($\$5\text{M}$, $10\%$ recovery):** $\text{LGD} = 1 - 0.10 = 90\% \implies \text{Loss} = \$5\text{M} \times 0.90 = \$4.5\text{ million}$.

   Identical exposure size and identical macroeconomic storm, yet sitting at the back of the liquidation queue without collateral produces a **three-fold loss disparity** ($\$4.5$ million lost versus $\$1.5$ million). $\blacksquare$

## Practical Four-Step Dynamic Framework and AI/ML Applications

Understanding the drivers of $\text{EAD}$ and $\text{LGD}$ on paper is only useful if a bank updates them continuously instead of locking them in a filing cabinet at origination. Modern financial institutions translate those economic mechanisms into a repeating four-step ML-powered risk loop:

1. **Dynamic $\text{LEF}$ Prediction:** Gradient boosting and classification models ingest dozens of borrower- and facility-level variables—such as leverage ratios like **debt-to-EBITDA** (total debt divided by *Earnings Before Interest, Taxes, Depreciation, and Amortisation*, measuring roughly how many years of core operating cash profit it would take the firm to repay all its debt), recent credit rating trends, rolling utilisation history, and macroeconomic indicators—to output tailored, continuously refreshed $\text{LEF}$ forecasts.
2. **Segmented Recovery & Cost Modelling:** Dedicated regression and gradient boosting models predict facility-level recovery rates separately across segments based on collateral type, valuation history, seniority tier, and the economic cycle. Simultaneously, **text mining of historical workout case files** (court orders, legal invoices, auction notes) uncovers true direct and indirect recovery expenses that rarely live in tidy database columns.
3. **Automated Covenant Tracking:** NLP tools scan thousands of complex loan contracts at scale to pull out financial covenant thresholds and early-close cancellation rights. On large corporate loans split across **syndicated lenders** (a consortium of several banks pooling funds together to lend to one giant borrower), NLP also scores the legal strength of the bank's **charge**—an overloaded legal term here meaning a *registered security interest/claim over the borrower's collateral* (not a fee or a capital charge)—and alerts credit officers the moment quarterly numbers breach a trigger so undrawn lines can be frozen before information asymmetry costs the bank millions.
4. **Macroeconomic Stress Linkage:** Finally, both $\text{EAD}$ and $\text{LGD}$ are wired explicitly to macroeconomic stress variables (such as GDP drops, unemployment, or property-price indices) so that **loan pricing spreads** (the extra interest margin charged above the bank's funding cost to cover credit risk) and equity capital buffers account for **tail-risk dynamics**—the rare, extreme, simultaneous shocks lurking in the far end of the loss distribution—rather than relying naively on sleepy, benign-period averages.

Notice how sharply Part 2 and Part 3 of our worked example pointed toward two big quantitative challenges on the loss-severity side: ranking claims down the corporate liquidation queue and surviving downturn spikes in $\text{LGD}$. Even after we account for both, one sneaky dimension still sits unmodelled: *time*. Does a $5\text{-year}$ loan require the same capital cushion as an otherwise identical $1\text{-year}$ loan? In Section 7.3, we move straight from qualitative drivers into formal **$\text{LGD}$ modelling**, empirical corporate recovery tables, Downturn $\text{LGD}$, and the **Basel II Maturity Adjustment**.

---

# 7.3 LGD Modelling: Recovery Rates, Collateral, and Maturity Adjustments

Section 7.2 revealed the three engines powering loss severity—collateral haircuts, claim seniority, and workout frictions—and showed how severely a recession can amplify them. Turning those economic intuitions into actual numbers a bank can plug into capital formulas requires three empirical and mathematical building blocks: first, observing how real-world recoveries cascade down the corporate payout queue; second, insulating recovery models against the recessionary collapse known as **Downturn $\text{LGD}$**; and third, accounting for the hidden extra risk of longer loan tenures through the **Basel II Maturity Adjustment**.

## Empirical Recovery Rates by Seniority and the Corporate Waterfall

Before looking at historical recovery data, we should ask a practical measurement question: *how do analysts actually observe a recovery rate in the wild?* The answer splits in two depending on whether the defaulted debt trades on an open financial market:

- **Market $\text{LGD}$ (for traded corporate bonds):** A **corporate bond** is essentially a large, standardised loan sliced into tradable IOU certificates that investors buy and sell like stocks. Each bond carries a printed **face value** (also called **par value** or nominal value—the principal the company promises to repay at maturity, say $\$1{,}000$), which is distinct from its live **market value** (the price buyers are actually willing to pay for that bond today). When a company defaults on a traded bond, analysts do not have to wait $4$ years for the bankruptcy judge's final gavel. Conventionally, the bond's recovery rate is benchmarked as the **market price at which the bond trades approximately $30$ days after default**, expressed as a percentage of face value. Why wait about $30$ days instead of checking day $1$? Immediately after default, many regulated funds (such as pension funds barred from holding defaulted debt) are forced to dump the bond simultaneously, temporarily crashing its price; waiting roughly a month lets specialist distressed-debt investors study the failed firm's balance sheet and converge on a rational price reflecting expected future recoveries *already discounted back to the present*. For a quick intuition check, if a defaulted corporate bond with a face value of $\$1{,}000$ trades at $\$380$ thirty days post-default, its **market recovery rate** is $\frac{\$380}{\$1{,}000} = 38\%$, giving a **market $\text{LGD}$** of $1 - 0.38 = 62\%$.
- **Workout (Economic) $\text{LGD}$ (for bank loans):** Unlike corporate bonds, standard bilateral bank loans rarely change hands on public exchanges, so there is no $30\text{-day}$ ticker price to read off a screen. Instead, banks track every actual rupee or dollar recovered over the multi-year workout—collateral auction proceeds, partial cash settlements, guarantor payouts—subtract all direct recovery expenses, and discount those delayed net cash flows back to the date of default as a fraction of $\text{EAD}$. We will implement this exact **workout (economic) $\text{LGD}$** formula in Section 7.6. (As a brief aside, on bond- and credit-derivative pricing desks, quants also sometimes infer an **implied market $\text{LGD}$** *before* default by backing recovery assumptions out of risky bond yields alongside a $\text{PD}$ estimate; however, regulatory and credit-portfolio $\text{LGD}$ modelling relies primarily on market $\text{LGD}$ for traded debt and workout $\text{LGD}$ for bank loans.)

When a corporation goes bankrupt and its assets are sold off, cash does *not* get divided proportionally across all lenders. Instead, insolvency law funnels the liquidation pool straight down the **capital structure waterfall**—imagine stacked champagne glasses where the top tier must fill to $100\%$ of its claim before a single drop spills into the tier underneath. (Company shareholders sit below the very bottom glass and lose $100\%$ of their equity before any debt holder absorbs a lawful loss.) At the top stand **senior secured** creditors (first in line, backed by dedicated collateral). Next come **senior unsecured** creditors (high-ranking general claims, but with no specific pledged asset). Below them sit **subordinated** bondholders—from the Latin for *"ranked beneath"*, meaning these investors contractually agreed upfront to step aside and collect only after senior lenders are paid in full—further layered into **senior subordinated**, **subordinated**, and **junior subordinated** classes.

Historical empirical data across US corporate bond defaults exhibits a stark, nearly monotonic drop in recovery rate as you step down each rung of that waterfall:

| Bond Class (Seniority Tier) | Average Historical Recovery Rate | Implied Average $\text{LGD}$ ($1 - \text{RR}$) |
| :--- | :---: | :---: |
| **Senior Secured** | $52.2\%$ | $47.8\%$ |
| **Senior Unsecured** | $37.2\%$ | $62.8\%$ |
| **Senior Subordinated** | $31.0\%$ | $69.0\%$ |
| **Subordinated** | $31.4\%$ | $68.6\%$ |
| **Junior Subordinated** | $24.7\%$ | $75.3\%$ |

(If your data-scientist eye immediately flagged why Subordinated averages $31.4\%$—a hair above Senior Subordinated at $31.0\%$—that tiny $0.4\text{ percentage-point}$ inversion simply reflects historical sample noise across different defaulted firms, industries, and balance-sheet compositions, which is why the pattern is described as *nearly* monotonic.)

Notice the clean economic **risk–return trade-off** woven into that table: why would any rational investor ever buy a junior subordinated bond knowing they stand to lose roughly $75.3\%$ upon default instead of $47.8\%$? Compensation! Lower-ranking bondholders demand higher contractual interest rates upfront—specifically, wider **credit spreads**. (Another overloaded term: a **credit spread** is the extra annual yield a risky borrower pays *above* a nearly risk-free government bond of the same maturity to reward investors for default and loss-severity risk, distinct from a market-maker's **bid–ask spread**, the gap between a buy quote and a sell quote.)

> [!note] Beyond Tier Averages: Why Individual Loan LGDs Are Often Bimodal
> The table above reports *average* recoveries within each seniority class, which is a clean starting anchor—but keep a vital distributional intuition in mind when examining raw bank workout records. Unlike human height or measurement noise, facility-level $\text{LGD}$ rarely follows a tidy bell curve centered on $50\%$. In real loan portfolios, empirical $\text{LGD}$ often looks **bimodal** (U-shaped), with one sharp cluster near **$0\%$**—driven by heavily collateralised loans and **cures** (borrowers who cross the technical default line, such as missing payments for $90$ days, yet subsequently recover financially, clear their overdue dues, and return to normal performing status with near-zero economic loss, governed by the portfolio's **cure rate**)—and a second cluster near **$100\%$**, representing unrecovered unsecured busts where estate assets run dry before reaching the bank. The tier averages sit *between* those two extremes.

In the worked example below, you will also encounter the word **tranche** (French for *"slice"*), a classic overloaded finance term. Here, in the context of corporate debt classes, each **tranche** simply refers to a distinct seniority slice of the borrower's issued bonds. (Later, in Section 7.4, we will meet the second usage of *tranche*: a milestone-gated cash disbursement slice of a project loan.)

> [!example] Example: Recovery Rate and LGD Across Debt Seniority Classes
> A bank holds three bonds issued by the same defaulted corporate borrower—a senior secured bond, a senior unsecured bond, and a subordinated bond—each with a face value of $\$10\text{ million}$ ($\$30\text{ million}$ total nominal exposure). Using historical US corporate bond average recovery rates, calculate the expected recovery, expected dollar loss, and $\text{LGD}$ for each tranche.

**Solution:**
Even though all three bonds defaulted on the exact same day and were issued by the exact same company, we must score each tranche separately using its own seniority tier from the empirical US corporate bond recovery table above, multiplying by its $\$10\text{ million}$ face value (our nominal exposure before default):

- **Senior Secured Bond ($52.2\%$ historical average recovery):**
  $$
  \begin{aligned}
  \text{Expected Recovery} &= \$10\text{M} \times 0.522 = \$5.22\text{M} \\
  \text{LGD} &= 1 - 0.522 = 47.8\%, \qquad \text{Loss} = \$10\text{M} - \$5.22\text{M} = \$4.78\text{M}
  \end{aligned}
  $$
- **Senior Unsecured Bond ($37.2\%$ historical average recovery):**
  $$
  \begin{aligned}
  \text{Expected Recovery} &= \$10\text{M} \times 0.372 = \$3.72\text{M} \\
  \text{LGD} &= 1 - 0.372 = 62.8\%, \qquad \text{Loss} = \$10\text{M} - \$3.72\text{M} = \$6.28\text{M}
  \end{aligned}
  $$
- **Subordinated Bond ($31.4\%$ historical average recovery):**
  $$
  \begin{aligned}
  \text{Expected Recovery} &= \$10\text{M} \times 0.314 = \$3.14\text{M} \\
  \text{LGD} &= 1 - 0.314 = 68.6\%, \qquad \text{Loss} = \$10\text{M} - \$3.14\text{M} = \$6.86\text{M}
  \end{aligned}
  $$

Summing across all three tranches of the $\$30\text{ million}$ combined exposure, the bank expects to recover only $\$5.22\text{M} + \$3.72\text{M} + \$3.14\text{M} = \$12.08\text{ million}$, absorbing a total expected loss of $\$4.78\text{M} + \$6.28\text{M} + \$6.86\text{M} = \$17.92\text{ million}$ (an overall portfolio $\text{LGD}$ of $\frac{17.92}{30.00} \approx 59.7\%$). Notice the striking gap within a single issuer's failure: tranche-level $\text{LGD}$ leaps more than $20$ percentage points—from $47.8\%$ to $68.6\%$, adding over $\$2\text{ million}$ in extra loss per $\$10\text{ million}$ lent—solely due to position in the liquidation waterfall. $\blacksquare$

## Cyclicality of Recovery Rates and Downturn LGD

Those US bond table figures are long-run historical averages blended across booms and busts alike. Now ask a question that determines whether a bank survives a global financial crisis: *do recovery rates stay put near their historical average when a severe recession arrives?*

Emphatically no. One of the most firmly established empirical laws in credit risk is that **recovery rates and default rates are significantly negatively correlated**. The supply-and-demand mechanism behind that inverse co-movement is painfully simple. During **economic booms**, corporate cash piles are fat, optimistic competitors eagerly bid to buy a rare bankrupt firm's factories or real estate, and seized collateral clears quickly near appraised value—keeping recovery rates high and $\text{LGD}$ low. During **economic recessions**, the entire industry freezes at the exact same time: credit dries up, healthy buyers vanish, dozens of failed firms flood the auction market with identical warehouses, airplanes, or machinery, and forced-sale collateral haircuts widen dramatically right as defaults pile up.

Empirical data on **non-investment-grade bonds** (also called high-yield bonds—debt issued by riskier, lower-rated corporations below $\text{BBB-}$) captures this recessionary **"double whammy"** vividly:

- In **benign economic expansions**, when the annual default rate hovers around **$1\%$**, recovery rates average roughly **$55\%$** ($\text{LGD} \approx 45\%$).
- In **severe economic recessions**, when the annual default rate jumps to around **$10\%$**, recovery rates plunge to roughly **$30\%$** ($\text{LGD} \approx 70\%$).

Run a quick mental check on a ₹$100$ crore portfolio of such bonds to appreciate how violently those two moves multiply. In a calm expansion, annual expected loss is roughly $1\% \times \text{₹}100\text{ crore} \times 45\% = \text{₹}0.45$ crore. In a severe recession, the default rate rises $10\text{-fold}$ *and* $\text{LGD}$ swells from $45\%$ to $70\%$, blasting expected loss to $10\% \times \text{₹}100\text{ crore} \times 70\% = \text{₹}7.00$ crore—a **$15.6\text{-fold}$ explosion** ($\frac{7.00}{0.45} \approx 15.56$), more than $55\%$ worse than you would have predicted if you had let $\text{PD}$ jump while freezing $\text{LGD}$ at its boom-time $45\%$!

Without guardrails, human psychology pushes bankers straight into a **pro-cyclical trap** (meaning bank behaviour amplifies the economy's booms and busts rather than cushioning them): during prosperous years, analysts estimate low $\text{LGD}$s from benign recent defaults, under-price loans, and hold razor-thin capital reserves; when the bust lands, realised losses blow through those thin buffers, forcing panic capital cuts that choke off lending and deepen the recession. To break that cycle, banking regulators mandate **Downturn $\text{LGD}$** for capital calculations. Rather than relying solely on a normal, long-run **Through-the-Cycle (TTC)** recovery estimate (averaged smoothly across expansions and contractions, mirroring the stable TTC philosophy from Week 6), banks maintain *both* a normal TTC estimate (useful for baseline average budgeting) and a stressed **Downturn $\text{LGD}$** anchored to the worst historical recovery conditions observed for each asset class (for instance, peak-recession property-crash or industry-bust periods), ensuring capital cushions stay thick precisely when systemic crises hit.

Before leaving pure loss severity, pause to dismantle four stubborn myths that trip up both junior analysts and seasoned executives:

> [!warning] Four Dangerous LGD Modelling Myths
> 1. **$\text{LGD}$ is not a constant:** Because recovery rates move negatively with default rates, $\text{LGD}$ spikes markedly during recessions whenever defaults cluster.
> 2. **Senior secured loans do not have $0\%$ $\text{LGD}$:** Having collateral reduces loss, it does not erase it—liquidation **haircuts** (steep fire-sale discounts), asset depreciation, and prolonged legal workout costs still leave average historical losses near $48\%$ on senior secured corporate bonds.
> 3. **Unsecured lending does not automatically imply $100\%$ $\text{LGD}$:** Even without specific pledged collateral, bankruptcy estates still liquidate remaining unencumbered business assets, generating historical recoveries averaging **$20\text{--}40\%$** on unsecured corporate debt.
> 4. **Maturity adjustments are not negligible:** As we will prove quantitatively next, lengthening a loan's tenure can push required regulatory capital up by **more than $50\%$** even when $\text{PD}$ and $\text{LGD}$ do not budge by a single basis point.

## The Basel II Maturity Adjustment (MA)

That fourth myth hands us a natural bridge. So far, we have examined defaults and recoveries over a single one-year window. Now pause and ask yourself a straightforward question: *suppose two corporate loans have the exact same one-year $\text{PD}$, the exact same $\text{EAD}$, and the exact same $\text{LGD}$—except Loan 1 matures in **$1$ year** and Loan 2 matures in **$5$ years**. Which loan exposes the bank to more risk?*

Loan 2, by a wide margin! Extending a loan's lifetime introduces **tenor (maturity) risk** through two distinct channels. First, looking across the entire contract life, there are simply more calendar years during which an unexpected recession, technological disruption, or management blunder can push the firm into outright default. Second—and critically, *even when a regulator measures capital strictly over a one-year horizon*—a long-dated loan faces vastly greater **credit migration risk** (the risk that a borrower does not actually default this year, yet gets downgraded from one credit rating grade to a weaker one, say from top-tier $\text{AAA}$ down to mid-tier $\text{BBB}$).

Why does a downgrade hurt a $5\text{-year}$ loan so much worse than a $1\text{-year}$ loan? Trace the **mark-to-market** mechanism—revaluing the loan at the present value price another investor would pay to buy it *today*. When our borrower drops from $\text{AAA}$ to $\text{BBB}$, the market suddenly demands a much higher interest rate (wider credit spread) on every future year of lending to that company. Suppose our contract already locked in last year's skinny $\text{AAA}$ interest rate. If the loan matures in a few months, barely any damage occurs: the borrower soon hands back our full principal and we immediately relend it at today's higher market rates. If the loan is locked in for $4$ or $5$ more years, however, we are trapped earning a below-market rate year after year on a much riskier borrower—so the loan's **mark-to-market** market value plunges *immediately today*, and the bank's required future regulatory risk weights jump upward as well.

Under the **Basel II Internal Ratings-Based (IRB)** framework—the regulatory tier allowing approved banks to feed their own internally modelled risk inputs into a standardised supervisory formula for capital—regulators turn unexpected credit loss into **Risk-Weighted Assets ($\text{RWA}$)** (the risk-scaled exposure base against which the bank holds equity capital) and explicitly multiply by a **Maturity Adjustment ($\text{MA}$)** factor to capture that credit migration risk:

> [!theorem] Basel II IRB Risk-Weighted Assets and Maturity Adjustment Formula
> Under the IRB approach, Risk-Weighted Assets ($\text{RWA}$) are given by:
> $$
> \text{RWA} = 12.5 \times \text{EAD} \times \text{LGD} \times (\text{WCDR} - \text{PD}) \times \text{MA}
> $$
> where $\text{WCDR}$ is the Worst-Case Default Rate, and the **Maturity Adjustment ($\text{MA}$)** for an exposure with effective maturity $M$ (in years) and one-year default probability $\text{PD}$ is:
> $$
> \text{MA} = \frac{1 + (M - 2.5) \times b}{1 - 1.5 \times b}
> $$
> with the smoothed maturity-sensitivity parameter $b$ (empirically calibrated by the Basel Committee, drawing on KMV-style credit migration modelling) defined as:
> $$
> b = \left[0.11852 - 0.05478 \times \ln(\text{PD})\right]^2
> $$

Let us translate every single constant and variable in those three equations into plain English so nothing feels pulled out of a hat:

- **$12.5$ (Capital-to-RWA multiplier):** Under Basel standards, banks must hold minimum total regulatory capital equal to **$8\%$** ($0.08$) of $\text{RWA}$. Because $\frac{1}{0.08} = 12.5$, multiplying the bank's dollar unexpected loss by $12.5$ simply rescales the required capital dollar figure into its equivalent $\text{RWA}$ footprint (so taking $8\%$ of $\text{RWA}$ recovers exact required capital: $\text{EAD} \times \text{LGD} \times (\text{WCDR} - \text{PD}) \times \text{MA}$).
- **$\text{EAD} \times \text{LGD}$:** The expected currency loss *conditional* on default occurring.
- **$\text{WCDR}$ (Worst-Case Default Rate):** A severe tail-scenario one-year default rate reflecting an extreme systemic recession, far higher than the normal average $\text{PD}$.
- **$(\text{WCDR} - \text{PD})$ (Unexpected Loss rate):** Subtracting normal average $\text{PD}$—which the bank should already cover through interest income and routine loss reserves—isolates the *surprise* jump in defaults during a crisis that shareholders' equity capital is built to survive.
- **$M$ (Effective maturity, in years):** The contractual (or cash-flow-weighted average) remaining life of the exposure until principal is repaid; the number $2.5$ inside $(M - 2.5)$ serves as a convenient benchmark reference maturity ($2.5$ years) where the numerator collapses cleanly to $1$.
- **$b$ (Smoothed maturity-sensitivity parameter):** A positive, dimensionless slope factor determining how steeply capital rises for each extra year of maturity. The Basel Committee calibrated the empirical constants $0.11852$ and $0.05478$ using **KMV-style** credit migration modelling (an industry-standard structural framework, originally built by Kealhofer, McQuown, and Vasicek, that tracks how close a firm's total asset value hovers above its debt barrier to estimate downgrade and default probabilities). Notice $\ln(\text{PD})$ is the natural logarithm (base $e$) of $\text{PD}$ expressed as a *decimal* (for example, $0.001$, **never** $0.1$!).

Two mathematical properties of $\text{MA}$ reveal its exact economic mechanics—and both are perennial exam favourites:

1. **Exact Baseline at $M = 1$ Year:**
   Plug $M = 1$ directly into the $\text{MA}$ fraction:
   $$
   \text{MA}(M = 1) = \frac{1 + (1 - 2.5)b}{1 - 1.5b} = \frac{1 - 1.5b}{1 - 1.5b} = 1.0
   $$
   At an effective maturity of exactly $1$ year, the maturity multiplier equals $1.0$—contributing zero extra scaling beyond the base one-year credit loss model. Even better, splitting the numerator as $(1 - 1.5b) + (M - 1)b$ lets us rewrite $\text{MA}$ identically as:
   $$
   \text{MA} = 1 + \frac{(M - 1)b}{1 - 1.5b}
   $$
   Look how transparent that algebra is! Holding $\text{PD}$ (and hence $b$) fixed, $\text{MA}$ increases **strictly linearly** with maturity $M$ above $1$ year (for realistic $\text{PD}$ values where $1 - 1.5b > 0$), adding a steady extra fraction of capital for every additional year the bank stays locked into the loan.

2. **Inverse Relationship Between $\text{PD}$ and $\text{MA}$ (The "$10\text{th}$ Floor vs. $5\text{th}$ Floor" Analogy):**
   Now freeze maturity at any $M > 1$ and watch what happens when $\text{PD}$ gets *smaller* (meaning the borrower gets *safer*). Because $\text{PD} \in (0, 1)$, its natural logarithm $\ln(\text{PD})$ is **negative**. Multiplying by $-0.05478$ makes $-0.05478 \times \ln(\text{PD})$ **positive**—and the closer $\text{PD}$ shrinks toward $0$, the *more negative* $\ln(\text{PD})$ becomes, pushing $b$ strictly **upward**! Looking at our rewritten expression $1 + \frac{(M - 1)b}{1 - 1.5b}$, a larger $b$ simultaneously enlarges the numerator $(M - 1)b$ and shrinks the denominator $(1 - 1.5b)$, driving **$\text{MA}$ strictly higher** for *every* $M > 1$!

   At first glance, that can feel backwards: *why on earth does a rock-solid $\text{AAA}$ borrower get hit with a **larger** maturity multiplier than a shakier $\text{BBB}$ borrower?* Imagine the credit-rating ladder as the floors of a tall office building where the ground floor ($0$) is bankruptcy. An $\text{AAA}$ borrower stands on the **$10\text{th}$ floor**, while a $\text{BBB}$ borrower already stands on the **$5\text{th}$ floor**. Over a $1\text{-year}$ sprint, an $\text{AAA}$ firm almost never hits the ground—its base $\text{PD}$ is tiny. Over a multi-year marathon, however, the $\text{AAA}$ firm can basically move in only *one* direction—downward—and it has far more floors it can plunge through (suffering dramatic credit-rating downgrades and sharp mark-to-market price drops) than a $\text{BBB}$ firm already partway down the shaft. Consequently, longer maturity creates proportionally greater *relative* migration risk for high-grade (low-$\text{PD}$) loans. (Quick sanity check: this does **not** mean an $\text{AAA}$ loan holds more *total* dollars of capital than a $\text{BBB}$ loan! Because the $\text{AAA}$ borrower's base unexpected loss $(\text{WCDR} - \text{PD})$ is dramatically smaller, its total $\text{RWA}$ stays far lower; $\text{MA}$ is purely the *percentage uplift* applied for extending maturity past $1$ year.)

Let us compute $b$ and $\text{MA}$ step by step on a concrete portfolio.

> [!example] Example: Applying the Basel II Maturity Adjustment
> A bank holds a $\$100\text{ million}$ portfolio of loans to A-rated corporate borrowers with an estimated $\text{PD} = 0.1\%$ ($0.001$), an $\text{LGD} = 60\%$, and an average maturity of $M = 2.5\text{ years}$. Compute the maturity-sensitivity parameter $b$ and the Maturity Adjustment factor $\text{MA}$, and interpret the capital impact relative to a $1\text{-year}$ portfolio.

**Solution:**
First, make sure $\text{PD}$ is converted from percentage form to decimal form: $\text{PD} = 0.1\% = 0.001$. (Note that the portfolio size of $\$100\text{ million}$ and $\text{LGD} = 60\%$ would enter the full $\text{RWA}$ equation once $\text{WCDR}$ is supplied, whereas $\text{MA}$ depends solely on $\text{PD}$ and $M$.)

**Step 1 — Compute the maturity-sensitivity parameter $b$:**
Evaluate the natural logarithm $\ln(0.001)$ and substitute carefully—paying close attention to the double negative!

$$
\begin{aligned}
\ln(0.001) &= -6.9078 \\
0.11852 - 0.05478 \times (-6.9078) &= 0.11852 + 0.37841 = 0.49693 \\
b &= (0.49693)^2 \approx 0.247
\end{aligned}
$$

**Step 2 — Compute the Maturity Adjustment factor $\text{MA}$:**
Now substitute $M = 2.5\text{ years}$ and $b = 0.247$ into the $\text{MA}$ formula. Because this portfolio happens to sit right at the Basel $2.5\text{-year}$ reference maturity, the numerator term $(M - 2.5) \times b$ drops cleanly to $0$:

$$
\begin{aligned}
\text{MA} &= \frac{1 + (2.5 - 2.5) \times 0.247}{1 - 1.5 \times 0.247} \\
&= \frac{1}{1 - 0.3705} = \frac{1}{0.6295} \approx 1.5886 \approx 1.59
\end{aligned}
$$

**Step 3 — Interpret the capital impact:**
Remember that an otherwise identical $1\text{-year}$ portfolio ($M = 1$) carries $\text{MA} = 1.0$. Because $\text{MA}$ multiplies $\text{RWA}$ (and hence required regulatory capital) directly, extending average maturity from $1$ year to just $2.5$ years on high-grade A-rated loans produces an approximately **$59\%$ uplift in required regulatory capital**—purely from multi-year credit migration risk, without any change whatsoever in $\text{PD}$, $\text{EAD}$, or $\text{LGD}$! That verifies Myth 4 right before our eyes. $\blacksquare$

## Seven-Step Strategic Framework and AI/ML in Modern LGD Modelling

Pulling together seniority, collateral, downturn economics, maturity risk, and recovery timing, modern banks replace crude portfolio-wide $\text{LGD}$ guesses with a structured seven-step workflow supercharged by machine learning:

1. **Assign Baseline Recovery by Seniority:** Anchor every facility's starting recovery expectation using empirical seniority tiers along the corporate capital-structure waterfall.
2. **Adjust for Collateral Quality and LTV:** Refine that anchor for collateral asset type, forced-sale liquidity/haircuts, and the current **Loan-to-Value ($\text{LTV}$) ratio**—defined as $\text{LTV} = \frac{\text{Loan Amount}}{\text{Current Market Value of Collateral}}$. For a quick intuition check, a ₹$80$ lakh mortgage on a ₹$1$ crore apartment has an $\text{LTV}$ of $80\%$, giving the bank a $20\%$ price-drop buffer (sometimes called the *collateral margin*, distinct from a company's profit margin) before a property decline bites into principal; higher $\text{LTV}$ means thinner protection and higher $\text{LGD}$.
3. **Calibrate Downturn Stress:** Estimate recovery relationships across *full* economic cycles (including painful recessions) to generate regulatory **Downturn $\text{LGD}$** values that step upward realistically under macroeconomic stress.
4. **Apply Basel Maturity Adjustments:** Feed internally modelled one-year $\text{PD}$s and effective maturities $M$ into the Basel $\text{MA}$ formula for all multi-year exposures so capital reflects credit migration risk.
5. **Incorporate Workout Costs and Duration:** Deploy **survival analysis** (a family of statistical time-to-event models) and ML workout-time models to predict how many months a default will take to resolve—feeding straight into the direct expense and discounting layers of economic $\text{LGD}$. Why *survival analysis* specifically instead of plain linear regression? Because of **data censoring (incomplete workouts)**: in any live bank database, loans that defaulted recently are still sitting open in insolvency court, so we know they have taken *"at least $18$ months so far"* without yet knowing their final recovery date or final payout (in statistics, **right-censoring**). Dropping unfinished workouts would throw away the slowest, nastiest court fights and bias recovery duration artificially low; survival analysis extracts valid information from both closed *and* still-open workouts.
6. **Deploy Automated Collateral Monitoring:** Replace stale, once-every-few-years physical inspections with **Automated Valuation Models (AVMs)**—statistical and ML tools drawing on live online transaction prices for real estate or used vehicles, supplemented by satellite or property-imagery analytics—to keep collateral valuations and $\text{LTV}$s fresh continuously between formal appraisals.
7. **Build Facility-Level ML Models with Stress Validation:** Combine those structured and dynamic signals inside regression trees and gradient boosting models predicting granular, facility-level recoveries across high-dimensional inputs, backed by disciplined macroeconomic stress testing.

With the loss-severity and maturity side of the credit-loss equation now formalized from end to end, it is time to apply that exact same modelling rigor back to the *other* moving target: **$\text{EAD}$**. How do banks actually turn historical utilisation logs into a concrete behavioural $\text{LEF}$—and when do they swap internal behaviour for a supervisor's $\text{CCF}$ table? Let us examine formal $\text{EAD}$ modelling in Section 7.4.

---

# 7.4 EAD Modelling: Behavioural Models and Credit Conversion Factors

We know conceptually from Sections 7.1 and 7.2 that distressed borrowers race to drain revolving credit lines right before defaulting. The practical modelling question now is: *how do banks turn that qualitative observation into a defensible number for loan pricing and regulatory capital?* In practice, banking runs on two parallel frameworks—one empirical and customer-specific, estimating a **Loan Equivalency Factor ($\text{LEF}$)** from the bank's own historical defaulters, and the other rule-based and uniform, applying a supervisor-prescribed **Credit Conversion Factor ($\text{CCF}$)** from a regulatory lookup table.

## Behavioural Modelling via the Loan Equivalency Factor (LEF)

Consider a commercial borrower sanctioned a ₹$100$ crore revolving credit limit who has drawn ₹$30$ crore today, leaving ₹$70$ crore sitting undrawn. Here, the borrower's **utilisation**—the percentage of its sanctioned ceiling currently drawn, $\frac{\text{Drawn Balance}}{\text{Sanctioned Limit}} \times 100\%$—is $30\%$. Forecasting $\text{EAD}$ as simply ₹$30$ crore carries a fatal hidden assumption: that the borrower will never touch a single rupee of its remaining ₹$70$ crore before going bankrupt. Real corporations almost never fail overnight out of a clear blue sky. Instead, they slide downward across quarters—missing sales targets, delaying vendor bills, and quietly tapping that undrawn ₹$70$ crore line to pay suppliers, rent, and payroll along the way.

Because undrawn commitments grant genuine drawdown optionality exercised unpredictably (**stochastically**) by the borrower, **behavioural $\text{EAD}$ models** estimate the **Loan Equivalency Factor ($\text{LEF}$)** retrospectively from **cohorts of past defaulted borrowers**. How does a bank set up that measurement? You pull every revolving account that actually defaulted in your historical archive, rewind the clock to an earlier **observation date** prior to default (for instance, a periodic annual review snapshot taken $12$ months before default), record its starting utilisation $a\%$, and compare it with its realised utilisation $b\%$ standing on the day formal default occurred.

> [!abstract] Definition: Empirical Formula for the Loan Equivalency Factor (LEF)
> Given a borrower's utilisation at an observation date prior to default ($a\%$) and its realised utilisation at the time of default ($b\%$), the **Loan Equivalency Factor ($\text{LEF}$)** measures the ratio of *incremental room used* to *remaining room originally available*:
> $$
> \text{LEF} = \frac{b\% - a\%}{100\% - a\%}
> $$

Let us read both halves of that fraction in plain English. The **numerator** $(b\% - a\%)$ tracks how many *extra* percentage points of the sanctioned limit the borrower drained between the earlier snapshot and default day. The **denominator** $(100\% - a\%)$ measures how much *unutilised credit cushion* remained sitting on the table at the observation date. If the sanctioned limit stayed constant over the window, multiplying numerator and denominator by the sanctioned limit confirms that this formula is algebraically identical to working directly in rupees or dollars:

$$
\text{LEF} = \frac{\text{Drawn}_{\text{default}} - \text{Drawn}_{\text{observation}}}{\text{Sanctioned Limit} - \text{Drawn}_{\text{observation}}}
$$

In other words, $\text{LEF}$ answers: *"Of all the spare money the borrower could still legally grab on the observation date, what fraction did they actually grab before defaulting?"* A borrower sitting casually at low utilisation ($a\%$) who sprints to nearly maxed-out utilisation ($b\%$) by default day generates a very high $\text{LEF}$—quantifying the aggressive "run to default" footprint. (Notice also a quick numerical subtlety worth remembering when you work with real data in Section 7.6: if a borrower was already $99\%$ drawn at observation, the denominator $100\% - 99\% = 1\%$ becomes tiny, so even tiny accrued-interest bounces can swing the raw ratio dramatically; analysts handle these edge cases carefully and often segment or cap them.) By grouping historical defaulters by facility type (cash credit, overdraft, credit card) and pre-default credit rating, banks calibrate continuous, borrower-specific behavioural $\text{LEF}$ models that forecast incremental drawdowns for today's *still-performing* clients.

Let us compute an empirical $\text{LEF}$ directly on a defaulted borrower's timeline.

> [!example] Example: Computing the Behavioural Loan Equivalency Factor
> A bank analyses historical records of borrowers who eventually defaulted on revolving credit facilities. For one borrower, utilisation at the periodic observation point was $a\% = 30\%$ of the credit limit, and utilisation at the time of default had climbed to $b\% = 90\%$. Calculate and interpret the borrower's $\text{LEF}$.

**Solution:**
Here $a\% = 30\%$ tells us the borrower had used $30\%$ of its ceiling—and therefore had $100\% - 30\% = 70\%$ of the ceiling left untouched—at the periodic review date. By default day, utilisation reached $b\% = 90\%$, representing an additional draw equal to $90\% - 30\% = 60\%$ of the total credit limit. Plugging both values into the empirical $\text{LEF}$ formula:

$$
\begin{aligned}
\text{LEF} &= \frac{90\% - 30\%}{100\% - 30\%} \\
&= \frac{60\%}{70\%} \approx 0.857 \text{ (or } 85.7\% \text{)}
\end{aligned}
$$

To picture this in concrete money, apply those percentages to the ₹$100$ crore credit limit from our opening story: moving from ₹$30$ crore drawn to ₹$90$ crore drawn means the struggling company pulled an extra ₹$60$ crore out of the ₹$70$ crore spare cushion that had been sitting idle—consuming **$85.7\%$** of its remaining available room between observation and formal default. Treating exposure as frozen at its earlier $30\%$ balance (₹$30$ crore) would have missed two-thirds of the actual ₹$90$ crore bill waiting on default day. $\blacksquare$

## Regulatory Approach: Credit Conversion Factors (CCF)

Behavioural $\text{LEF}$ models sound ideal in principle, yet they come with a steep admission price: deep, spotless, multi-year historical archives of defaulted accounts and pre-default utilisation snapshots. Smaller or newer banks simply do not have enough past defaults—especially in corporate lending—to fit statistically trustworthy $\text{LEF}$ curves, and banking supervisors also want a uniform yardstick to compare capital adequacy across different banks apples-to-apples.

That is why Basel regulations pair internal modelling with a standardised alternative using a **Credit Conversion Factor ($\text{CCF}$)**. Under the Basel rulebook (which we will map out across all three tiers in Section 7.5), banks using the simpler, rule-based **Standardised Approach** multiply commitments by fixed percentages published directly by regulators, whereas large, sophisticated banks granted supervisory permission under the **Advanced Internal Ratings-Based (Advanced IRB)** approach may deploy their own internal behavioural $\text{LEF}$ models—subject to strict audits and minimum floors.

> [!abstract] Definition: Regulatory Credit Conversion Factor (CCF)
> A **Credit Conversion Factor ($\text{CCF}$)** is a supervisor-prescribed percentage assigned by facility type that converts off-balance-sheet items and undrawn credit commitments into an on-balance-sheet **credit equivalent** exposure:
> $$
> \text{Credit Equivalent (Undrawn)} = \text{CCF} \times \text{Undrawn Commitment}
> $$
> Total regulatory $\text{EAD}$ combines the funded balance with this credit equivalent, and Risk-Weighted Assets ($\text{RWA}$) are then calculated by multiplying total $\text{EAD}$ by the counterparty's assigned risk weight:
> $$
> \text{EAD} = \text{Drawn Balance} + \left(\text{CCF} \times \text{Undrawn Commitment}\right), \qquad \text{RWA} = \text{EAD} \times \text{Risk Weight}
> $$

Think of the **credit equivalent** as an accounting translator: it answers *"a regular funded cash loan of how many rupees carries the exact same default-exposure weight as this undrawn promise (or letter of credit)?"* Once translated into an equivalent balance-sheet amount and added to the already-funded $\text{Drawn Balance}$ (which enters at $100\%$), we obtain total $\text{EAD}$. Multiplying $\text{EAD}$ by the borrower's regulatory **Risk Weight**—a percentage set by the counterparty's risk class (for instance, $100\%$ for a typical unrated corporate borrower, versus lower percentages for top-rated sovereigns or highly collateralised exposures)—produces **$\text{RWA}$**, the exposure figure against which the bank must hold minimum equity capital (say, $8\%$ of $\text{RWA}$).

Putting both approaches side by side makes the classic **precision versus simplicity** trade-off unmistakable:

| Feature | Behavioural Model ($\text{LEF}$) | Regulatory Table ($\text{CCF}$) |
| :--- | :--- | :--- |
| **Data Basis** | Bank's own historical utilisation & drawdown patterns near default | Fixed standardised percentages prescribed by regulators by facility type |
| **Granularity** | Varies continuously with borrower rating, credit quality, and facility behaviour | Uniform across all borrowers holding the same facility type |
| **Regulatory Scope** | Permitted under **Advanced IRB** (subject to supervisory approval and conservatism checks) | Mandatory under the **Standardised Approach** (and supervisory benchmark/floor under IRB) |
| **Key Trade-off** | Higher precision and risk sensitivity, but heavy data and validation requirements | Simple, comparable, and easy to audit, but ignores individual borrower dynamics |

*(Terminology note: in industry and in Section 7.6's lab, once you enter internal modelling, practitioners also frequently refer to the empirically estimated ratio $\frac{\text{Drawn}_{\text{default}} - \text{Drawn}_{\text{pre}}}{\text{Limit} - \text{Drawn}_{\text{pre}}}$ as "realised $\text{CCF}$." Context always tells you whether a number is an internally estimated behavioural conversion factor [$\text{LEF}$ / empirical $\text{CCF}$] or a fixed regulatory lookup value [supervisory $\text{CCF}$].)*

Let us walk through a standard commercial banking cash-credit calculation using a regulatory $\text{CCF}$.

> [!example] Example: Applying a Regulatory CCF to a Cash Credit Facility
> A bank extends a cash credit facility of ₹$250$ lakhs to a corporate client, of which ₹$150$ lakhs is currently drawn (which is also the average utilisation). Under applicable Basel regulations, the undrawn portion carries a regulatory $\text{CCF}$ of $20\%$. Calculate the credit equivalent of the undrawn commitment and the total credit equivalent exposure ($\text{EAD}$) to be risk-weighted.
> *(Note: The exact same mechanics apply to any cash credit limit—for instance, a ₹$100$ lakh facility with ₹$60$ lakhs drawn leaves ₹$40$ lakhs undrawn, yielding a $20\% \times \text{₹}40\text{ lakhs} = \text{₹}8\text{ lakhs}$ credit equivalent and ₹$68$ lakhs total exposure.)*

**Solution:**
Remember that the cash already withdrawn (₹$150$ lakhs) is already sitting on the bank's balance sheet, so it does *not* get scaled down by the $20\%$ $\text{CCF}$—only the *unutilised* off-balance-sheet cushion is converted.

**Step 1 — Determine the undrawn commitment:**
Subtract the drawn balance from the total sanctioned cash credit limit:

$$
\text{Undrawn Commitment} = \text{₹}250\text{ lakhs} - \text{₹}150\text{ lakhs} = \text{₹}100\text{ lakhs}
$$

**Step 2 — Convert the undrawn portion to its on-balance-sheet credit equivalent:**
Apply the prescribed $20\%$ regulatory $\text{CCF}$ strictly to that ₹$100$ lakhs of unused room:

$$
\text{Credit Equivalent (Undrawn)} = 20\% \times \text{₹}100\text{ lakhs} = \text{₹}20\text{ lakhs}
$$

**Step 3 — Compute total credit equivalent exposure ($\text{EAD}$):**
Add the fully drawn balance and the undrawn credit equivalent together:

$$
\text{Total Credit Equivalent Exposure (EAD)} = \text{₹}150\text{ lakhs} + \text{₹}20\text{ lakhs} = \text{₹}170\text{ lakhs}
$$

This ₹$170$ lakhs total $\text{EAD}$—not ₹$150$ lakhs (which would ignore the spare limit) and not ₹$250$ lakhs (which would pretend the client is guaranteed to drain every last rupee)—is then multiplied by the corporate client's rating-based risk weight to compute $\text{RWA}$. (For instance, if this borrower carried a $100\%$ risk weight, $\text{RWA}$ would be ₹$170$ lakhs; at an $8\%$ capital requirement, the bank would set aside $8\% \times \text{₹}170 = \text{₹}13.6$ lakhs of equity capital.) $\blacksquare$

## Respecting Contractual Structure: Staged Disbursements

Seeing how easy the $\text{CCF}$ formula looks, beginners often make a subtle—yet extraordinarily expensive—automated-pipeline error: pulling the headline `sanctioned_limit` column from the bank's database, subtracting `drawn_balance`, and blindly multiplying the entire leftover gap by $\text{CCF}$ without checking **whether the borrower actually holds the unilateral legal right to withdraw that money**.

Consider **project finance term loans**—multi-hundred-crore loans financing highways, power plants, ports, or large factories over several years. A bank almost never dumps ₹$700$ crores into a builder's checking account on day one while the site is still empty dirt. Instead, it splits the sanctioned loan into **contractual stages** (here you meet the second common banking meaning of the overloaded word **tranche**: not a seniority slice of bonds as in Section 7.3, but a *sequential disbursement instalment* tied to construction milestones—for example, Stage 1 for land acquisition and foundations, Stage 2 for heavy equipment after engineers inspect the completed foundation, and Stage 3 for commissioning). Crucially, each subsequent stage stays **legally locked** until the borrower passes milestone verification and receives *fresh, explicit approval* from the bank to activate it.

Think back to our embedded-options lens from Section 7.2: who owns the option on a locked future stage? **The bank, not the borrower!** If the developer slides into financial trouble during Stage 1, it has *zero* contractual ability to sprint to the bank and pull Stage 2 or Stage 3 cash. Those future locked stages are therefore *not* active undrawn commitments and must **not** be multiplied by a $\text{CCF}$ or risk-weighted. Only the undrawn headroom inside the *currently activated* stage carries drawdown exposure.

Watch how massive the capital-inflation penalty is if an analyst forgets to check those disbursement gates.

> [!example] Example: CCF Application on Staged Project Loan Disbursements
> A bank sanctions a long-term project loan of ₹$700$ crores structured into three disbursement stages, each requiring explicit bank approval before activation. Currently, only Stage 1 is active with a limit of ₹$150$ crores, of which the borrower has drawn ₹$50$ crores. Stages 2 and 3 (totalling ₹$550$ crores) have not yet fallen due for disbursement. Assuming a $20\%$ $\text{CCF}$ applies to active undrawn commitments, calculate the correct $\text{EAD}$ and contrast it with the erroneous result obtained by applying $\text{CCF}$ to the full unutilised sanction.

**Solution:**
First inspect who legally controls each rupee of the ₹$700$ crores headline sanction:
- **₹$50$ crores:** Already drawn and sitting on the bank's balance sheet ($100\%$ exposed).
- **₹$100$ crores** ($\text{₹}150\text{ Cr} - \text{₹}50\text{ Cr}$): Inside the *currently active* Stage 1 limit, meaning the borrower can tap it—so the $20\%$ $\text{CCF}$ applies here.
- **₹$550$ crores** (Stages 2 and 3): Not yet due and locked behind explicit future bank approval. Because the bank retains full authority to withhold these funds if the project falters, they carry **$0\%$ conversion** and are **excluded** from risk-weighting today.

1. **Correct $\text{EAD}$ (Restricted to Active Stage 1):**
   $$
   \begin{aligned}
   \text{Active Undrawn Commitment (Stage 1)} &= \text{₹}150\text{ Cr} - \text{₹}50\text{ Cr} = \text{₹}100\text{ crores} \\
   \text{Credit Equivalent (Undrawn)} &= 20\% \times \text{₹}100\text{ Cr} = \text{₹}20\text{ crores} \\
   \text{Correct EAD} &= \text{₹}50\text{ Cr} + \text{₹}20\text{ Cr} = \text{₹}70\text{ crores}
   \end{aligned}
   $$
2. **Erroneous $\text{EAD}$ (Naive Full-Sanction Approach):**
   If a pipeline ignored the stage gates and subtracted ₹$50$ crores from the full ₹$700$ crores sanction, it would treat ₹$650$ crores as an active undrawn commitment—producing a spurious credit equivalent of $20\% \times \text{₹}650\text{ Cr} = \text{₹}130\text{ crores}$ and an inflated $\text{EAD}$ of:
   $$
   \text{Erroneous EAD} = \text{₹}50\text{ Cr} + \text{₹}130\text{ Cr} = \text{₹}180\text{ crores}
   $$

That single oversight overstates $\text{EAD}$ by ₹$110$ crores—from ₹$70$ crores to ₹$180$ crores, **more than double** (in fact over $2.5$ times) the true exposure! Since regulatory capital scales directly with $\text{EAD}$, failing to respect contractual disbursement gates would force the bank to lock up more than twice as much expensive equity capital as necessary, making its infrastructure lending completely uncompetitive. $\blacksquare$

## Machine Learning and NLP in Modern EAD Estimation

Modern risk-engineering teams push $\text{EAD}$ estimation far beyond static one-size-fits-all regulatory lookup tables—while guarding directly against contractual mistakes like the staged-disbursement trap above:

- **Time-Series and Sequence Models:** Trained on multi-year, account-level utilisation histories, sequence and time-series ML models pick up subtle month-on-month drawdown acceleration patterns that echo the historical "drawdown before distress" signature, dynamically forecasting facility-specific $\text{LEF}$s with far sharper precision than coarse, uniform $\text{CCF}$ buckets.
- **NLP Contract Validation:** Because staged-disbursement conditions and explicit bank-approval gates are buried deep inside bespoke PDF legal agreements rather than standardised accounting tables, NLP parsers inspect complex project-finance contracts automatically to flag active versus locked tranches—preventing conversion factors from leaking onto unactivated limits.
- **Explainability for Supervisory Approval:** Under Advanced IRB, higher out-of-sample accuracy alone will not win a regulator's blessing to replace the conservative standardised $\text{CCF}$ table. Model validation teams pair ML $\text{EAD}$ engines with explainability tools to verify and demonstrate to supervisors that internal conversion factors remain prudent, economically logical, and fully defensible relative to standardised $\text{CCF}$ benchmarks.

At this point, we have completed the full mathematical blueprint of Expected Loss: $\text{PD}$ from Week 6, $\text{LGD}$ and the Maturity Adjustment from Section 7.3, and $\text{EAD}$ ($\text{LEF}$ / $\text{CCF}$) from Section 7.4. On a whiteboard, multiplying those three neat symbols together looks effortless. Why, then, do multibillion-dollar banks stocked with PhDs *still* get blindsided when a real credit crisis erupts? Section 7.5 leaves the clean whiteboard behind to examine the four harsh real-world frictions: flawed data, competing models, regulatory/pricing constraints, and AI governance.

---

# 7.5 Issues: Data Quality, Model Uncertainty, and Regulatory Constraints

On paper, the expected loss equation looks disarmingly easy. If a corporate loan has $\text{PD} = 2\%$, $\text{EAD} = \$100{,}000$, and $\text{LGD} = 40\%$, its baseline annual expected loss is one quick multiplication: $0.02 \times \$100{,}000 \times 0.40 = \$800$. In real banking, however, *none* of those three numbers is a known physical constant carved in stone. Every single factor on the right-hand side is a noisy statistical estimate extracted from messy historical records—and haunted by a **temporal disconnect**: banks calibrate their models today (at loan origination) using data from *past* economic cycles, yet actual losses land years in the future under completely unforeseen macroeconomic shocks.

Picture how painfully that disconnect bites in practice. Imagine a bank fitting its corporate $\text{LGD}$ model on five calm, prosperous years of history from 2015 to 2019, obtaining a reassuring $30\%$ expected loss severity. Then an abrupt macroeconomic shock hits in 2020: business revenues halt, defaults spike simultaneously, and distressed collateral markets freeze, catapulting actual realised $\text{LGD}$ to $55\%$—opening a yawning **$25\text{ percentage-point}$ prediction gap** overnight! Worse still, plugging separate standalone averages into $\text{EL} = \text{PD} \times \text{EAD} \times \text{LGD}$ quietly assumes that $\text{PD}$, $\text{EAD}$, and $\text{LGD}$ behave as **statistically independent** random variables (since, in probability theory, the expectation of a product equals the product of expectations $\mathbb{E}[XYZ] = \mathbb{E}[X]\mathbb{E}[Y]\mathbb{E}[Z]$ only when co-movement vanishes). During systemic crises, all three swing upward *together*, so the true expected loss exceeds the product of calm-period averages. Let us unpack the four structural bottlenecks that constrain every credit risk modeller in the field.

## 1. Data Quality Challenges and Proxy Bias

Ask any veteran risk head what breaks bank models most often, and they will rarely blame the choice of machine learning algorithm—they will point straight to the database. No regression or deep neural network can rescue corrupted inputs, and each pillar of expected loss suffers from its own distinct data hazard:

- **$\text{PD}$ Data Sparsity:** Estimating default probabilities reliably demands a consistent internal and legal definition of default (typically $90$ or more days past due on a scheduled payment, or clear evidence the borrower is unlikely to pay) *and* enough historical default events to learn from. Two statistical headaches strike immediately: **low-default portfolios** (ultra-safe segments like sovereign governments or elite blue-chip corporations, where a bank may observe zero or one default over an entire decade) and severe **class imbalance** (even in ordinary portfolios, defaults make up a tiny sliver—often $1\text{--}3\%$—compared with the sea of performing loans).
- **$\text{EAD}$ Tracking Gaps:** To estimate empirical $\text{LEF}$ or $\text{CCF}$ accurately, you need clean, time-stamped historical snapshots of drawn balances, undrawn commitments, mid-year **limit revisions** (did the borrower's utilisation jump to $90\%$ because they drew more cash, or because the bank quietly slashed their credit limit in half?), and pre-default drawdown paths. Extracting all of that consistently across decades-old, stitched-together legacy banking IT systems is notoriously hard.
- **$\text{LGD}$ Workout Records and Incomplete Workouts:** Unlike automated daily ledger balances, collateral revaluations, legal bills, auction receipts, and multi-year recovery cash flows are frequently typed in manually across fragmented regional workout offices—leaving behind stale appraisals, missing valuations, or mismatched account IDs. On top of clerical gaps sits **data censoring (incomplete workouts)**: because serious corporate recoveries stretch across $2$ to $5$ years, any cohort of recent defaults contains *open, unfinished* cases still stuck inside insolvency courts. Simply throwing those incomplete workouts out of the training set selectively removes the slowest, most contested, highest-loss defaults—artificially depressing modelled $\text{LGD}$ unless proper adjustments (such as the survival-analysis methods highlighted in Section 7.3) are applied.

Faced with missing collateral values, a hurried analyst is often tempted to patch the blank rows using a tidy, published industry average (a **proxy**). In statistical terms, that only stays harmless if data are missing purely at random. In banking, missingness is almost always **non-random** (*Missing Not at Random*): prime, clean office towers come with neat digital appraisals on file, whereas awkward, troubled, deteriorating properties in struggling towns are the exact files that go stale, disputed, or incomplete in branch cabinets. Substituting a rosy industry average creates severe systematic downward bias—and leaves the bank **under-provisioning** (in bank accounting, **provisioning** means proactively setting aside an expense reserve out of current profits to absorb expected credit losses on loans).

> [!example] Example: The Cost of Poor Data Quality and Proxy Substitution Bias
> A bank audits a portfolio of $500$ defaulted secured commercial loans to calibrate its $\text{LGD}$ model:
> - **$350$ loans ($70\%$)** have clean, complete collateral and recovery records, yielding a true average $\text{LGD}$ of $35\%$.
> - **$150$ loans ($30\%$)** have missing or inconsistent collateral records. Rather than remediating them manually, the bank substitutes a standard commercial real estate industry-average proxy of $30\%$ $\text{LGD}$.
>
> A subsequent forensic audit discovers that the missing-data segment is non-random—it consists mostly of smaller, single-purpose commercial properties in distressed secondary markets whose true liquidation $\text{LGD}$ is $50\%$. Quantify the bias introduced by proxy substitution.

**Solution:**
Let us compute the weighted-average portfolio $\text{LGD}$ twice—first using the convenient shortcut proxy, and then using the true audited severity of those hard-to-resell, single-purpose properties (assets like specialised cold-storage plants or custom-built venues located outside major cities, which attract very few buyers at auction and suffer steep liquidation haircuts).

**Step 1 — Modelled portfolio $\text{LGD}$ (with proxy substitution):**
Weight the clean $70\%$ segment by its observed $35\%$ $\text{LGD}$ and the missing $30\%$ segment by the substituted $30\%$ industry average:

$$
\begin{aligned}
\text{Modelled Portfolio LGD} &= (0.70 \times 35\%) + (0.30 \times 30\%) \\
&= 24.5\% + 9.0\% = 33.5\%
\end{aligned}
$$

**Step 2 — True portfolio $\text{LGD}$ (after forensic audit):**
Replace the flawed $30\%$ proxy with the true $50\%$ liquidation $\text{LGD}$ discovered for the missing $150$ loans:

$$
\begin{aligned}
\text{True Portfolio LGD} &= (0.70 \times 35\%) + (0.30 \times 50\%) \\
&= 24.5\% + 15.0\% = 39.5\%
\end{aligned}
$$

**Step 3 — Quantify the estimation bias:**
Subtracting the modelled figure from the true figure ($39.5\% - 33.5\% = 6.0\%$) shows that patching non-random missing files with a benign industry proxy **understated portfolio $\text{LGD}$ by $6.0$ full percentage points** ($39.5\%$ vs. $33.5\%$, or roughly $39\%$ vs. $33.5\%$). Because Expected Loss and IRB Risk-Weighted Assets scale directly with $\text{LGD}$, that single imputation shortcut systematically under-provisions loss reserves and shrinks regulatory capital by $\frac{6.0}{39.5} \approx 15.2\%$ across the entire portfolio! This proves a golden rule of credit risk engineering: **data quality is the binding constraint**—spending budget on clean data infrastructure, historical recovery audits, and automated document extraction reduces model risk far more than throwing complex neural networks at biased inputs. $\blacksquare$

## 2. Model Uncertainty and Methodology Divergence

Suppose a bank spends millions cleaning up every single row of its historical database. Even with spotless data, two completely valid, textbook-standard models built by two competent quants can hand management wildly conflicting answers for the exact same borrower on the exact same afternoon. This structural ambiguity is called **model uncertainty**:

- **$\text{PD}$ Model Uncertainty (TTC vs. PIT):** Recall from Week 6 that two competing philosophies dominate $\text{PD}$ estimation. **Empirical models**—such as discriminant analysis, logistic or probit regressions, and historical credit-rating default tables—rely on audited financial statements and past defaults to produce stable, smooth, backward-looking **Through-the-Cycle (TTC)** estimates averaged across booms and busts. By contrast, **market-based models** extract fast-moving, forward-looking **Point-in-Time (PIT)** probabilities reflecting *today's* live market mood from traded financial prices: **bond credit spreads** (the yield gap above safe government debt), **Credit Default Swap (CDS) spreads** (a **CDS** is essentially an insurance-like derivative contract where a buyer pays an annual fee—the CDS spread—to a seller in return for a payout if a named company defaults on its debt; a jumping fee signals rising market fear of default), or the firm's share-price volatility. On top of picking a paradigm, **calibration** (Week 6's step mapping internal rating buckets or classifier scores into exact numerical probabilities) requires its own modelling judgments—so two analysts can rank borrowers identically yet disagree on their absolute $\text{PD}$ levels.
- **$\text{EAD}$ and $\text{LGD}$ Uncertainty:** Behavioural $\text{LEF}$ models suffer wide statistical estimation error on specialised or uncommon facility types with few past defaults, while $\text{LGD}$ models trained predominantly on expansion years severely understate downturn loss severity because of the negative correlation between default and recovery rates established in Section 7.3.
- **Information Asymmetry and Operational Risk:** Because borrowers always detect their own internal distress before outside analysts do—and human drawdown behaviour during an unprecedented crisis may break from past historical templates—no quantitative model should operate on autopilot. Banks pair statistical outputs with **frontline branch and market intelligence**: tracking sector-wide supply or demand shocks, demanding freshly updated **balance sheets** (financial snapshots showing the firm's assets versus its debts) and **stock statements** (periodic—often monthly—certified lists of current inventory and accounts receivable that cash-credit borrowers must submit to prove their pledged working-capital collateral physically still exists), and acting rapidly when covenant thresholds trip.

The worked example below illustrates just how dramatically a backward-looking empirical model and a twitchy market-based model can pull apart during a panic. Notice the unit **$\text{bps}$ (basis points)** in the prompt: in bond and banking markets, **$1\text{ percentage point} = 100\text{ bps}$** (so $1\text{ bp} = 0.01\%$). Thus $300\text{ bps} = 3.00\%$ and $500\text{ bps} = 5.00\%$—using basis points eliminates the classic verbal ambiguity between saying *"a rate rose by $2\%$ of itself"* versus *"a rate rose by $2$ full percentage points."*

> [!example] Example: Divergence Between Empirical (TTC) and Market-Based (PIT) PD Models
> A bank estimates $\text{PD}$ for a BB-rated corporate borrower, XYZ Inc., during a sudden credit market crisis:
> - Its **empirical rating-based model** assigns the historical through-the-cycle default rate for BB borrowers: $1.5\%$.
> - Simultaneously, market turmoil causes XYZ's $5\text{-year}$ bond credit spread to widen from $300\text{ bps}$ to $500\text{ bps}$, causing the bank's **market-based model** to imply a point-in-time $\text{PD}$ of $8.0\%$.
>
> Explain why the two models diverge by $6.5$ percentage points and how modern institutions resolve this model uncertainty.

**Solution:**
At first sight, claiming that the *very same company* faces both a $1.5\%$ chance of default and an $8.0\%$ chance of default—a **$6.5\text{ percentage-point}$ chasm**—looks like a coding bug. In fact, it is the classic economic tension between Through-the-Cycle (TTC) inertia and Point-in-Time (PIT) market noise:

1. **Why the Empirical (TTC) Model Lags:** External and internal credit-rating committees deliberately adopt a "rate-through-the-cycle" philosophy so ratings do not whip-saw back and forth on every headline. Ratings therefore revise slowly after audited earnings deteriorate. During a sudden unfolding crisis, anchoring strictly to the historical BB-grade average freezes XYZ's estimate at $1.5\%$ until a formal downgrade finally arrives—risking dangerous **under-reaction** if XYZ's actual business health really is worsening.
2. **Why the Market-Based (PIT) Model Overshoots:** Converting a bond credit spread's jump from $300\text{ bps}$ ($3.00\%$) to $500\text{ bps}$ ($5.00\%$) straight into a default probability forgets that credit spreads compensate investors for *more than pure default risk*. A traded bond spread also bundles in a **liquidity risk premium** (the extra yield buyers demand because finding someone to take a corporate bond off your hands mid-panic is costly and slow) plus general compensation for heightened market-wide volatility and investor risk aversion. During a sudden liquidity squeeze, spreads blow out across the board even if XYZ's underlying factory profits and true solvency have barely changed—causing a naive market-based inversion to drastically **overstate** fundamental $\text{PD}$ at $8.0\%$.
3. **Resolution via Multi-Modal Ensembles:** Choosing blindly between $1.5\%$ (too sleepy) and $8.0\%$ (too panicked) leaves the bank either severely under-capitalised or slamming the door on a viable client. Instead, modern risk architectures deploy **multi-modal ensemble frameworks** that blend both signals dynamically using regime-aware weights—leaning more heavily on forward-looking market spreads for early-warning sensitivity during normal liquid markets, while shifting weight back toward stable empirical TTC baselines during acute market-wide liquidity freezes to arrive at a balanced consensus estimate (for example, **$\sim 3.0\%$** in this scenario). $\blacksquare$

## 3. Regulatory Constraints Under Basel IRB and Business Trade-Offs

Even after a bank scrubs its data and reconciles competing models, it cannot simply plug whatever Python script it likes into its official solvency calculation. Banking operates under two parallel, strictly policed quantitative rulebooks: the **Basel capital adequacy framework** (which sets how much shareholders' equity *capital* a bank must hold to survive extreme *unexpected* losses) and modern **Expected Credit Loss ($\text{ECL}$) accounting provisioning regimes** (such as **IFRS 9**, which dictate how much loss-reserve *expense* a bank must deduct upfront from profits to cover *expected* credit losses).

Under the Basel framework, banks progress through three increasingly sophisticated regulatory tiers—and supervisors gatekeep every step with **regulatory floors** (hard minimum bounds acting like safety rails that prevent a bank from using optimistically tiny internal estimates solely to shrink its capital bill) and **backtesting** (rigorously comparing past model forecasts against actual realised defaults and recoveries):

| Parameter / Governance Requirement | Standardised Approach | Foundation IRB (F-IRB) | Advanced IRB (A-IRB) |
| :--- | :--- | :--- | :--- |
| **$\text{PD}$ (Probability of Default)** | External ratings / supervisory risk weights | **Bank internal estimate** (subject to regulatory floor) | **Bank internal estimate** (subject to regulatory floor) |
| **$\text{LGD}$ (Loss Given Default)** | Implicit in risk weights | **Supervisory fixed values** | **Bank internal estimate** (must reflect downturn LGD) |
| **$\text{EAD}$ / $\text{CCF}$** | **Supervisory $\text{CCF}$ table** | **Supervisory fixed values** | **Bank internal estimate** (behavioural / dynamic) |
| **Effective Maturity ($M$)** | Not separately modelled | **Supervisory fixed value** | **Bank internal estimate** |
| **Governance & Compliance Cost** | Low (rule-based) | Moderate (PD validation required) | High (mandatory supervisory approval, strict floors, continuous validation & backtesting) |

Notice the stepping-stone design of that table: under the **Standardised Approach**, the regulator supplies virtually everything (external ratings, fixed risk weights, and the $\text{CCF}$ table from Section 7.4). Moving up to **Foundation IRB (F-IRB)** unlocks internal $\text{PD}$ modelling (Week 6), while regulators still freeze $\text{LGD}$, $\text{EAD}/\text{CCF}$, and maturity $M$ at supervisory values. Only **Advanced IRB (A-IRB)** hands the keys for *all four* parameters—internal $\text{PD}$, internal **Downturn $\text{LGD}$**, internal behavioural $\text{EAD}/\text{CCF}$, and effective maturity $M$—to the bank itself, and in exchange imposes heavy supervisory approval audits, floors, and continuous validation costs.

### Balancing Risk, Capital, and Competitive Pricing (RAROC Perspective)

Because building and maintaining Advanced IRB systems costs tens of millions of dollars in data engineering, talent, and compliance overhead, a very pragmatic business question arises: *for any given loan product, how much modelling sophistication is actually worth building?*

In commercial banking, that decision revolves around **Risk-Adjusted Return on Capital ($\text{RAROC}$)**—a profitability yardstick measuring the loan's **risk-adjusted net profit** (interest and fee revenue earned, *minus* the bank's cost of borrowing/depositor funding, operating overhead, and annual expected loss $\text{EL}$) divided by the **economic capital** (the bank's internal estimate of the equity cushion required to survive severe unexpected losses on that loan). A loan destroys shareholder value unless its $\text{RAROC}$ beats the bank's target minimum return, known as its **hurdle rate** (driven by shareholders' cost of equity). For a quick intuition check, if a corporate loan nets ₹$1.8$ crore in profit after funding costs, operating costs, and expected loss, and ties up ₹$10$ crore of capital against unexpected loss, its $\text{RAROC}$ is $\frac{1.8}{10} = 18\%$—attractive if the bank's hurdle rate is $15\%$, but value-destroying if rising $\text{EAD}$ or $\text{LGD}$ forces the capital cushion up to ₹$15$ crore (dropping $\text{RAROC}$ to $12\%$).

Through this $\text{RAROC}$ lens, every credit-modelling choice balances three interlocked business objectives:

1. **Quantifying True Risk:** Capturing the full loss profile—not only default probability ($\text{PD}$), but post-default exposure growth ($\text{EAD}$), net collateral recovery ($\text{LGD}$), and multi-year maturity migration risk ($\text{MA}$).
2. **Sizing Protection (Capital Buffer):** Determining the exact regulatory or economic capital cushion needed so unexpected losses never wipe out depositors or breach supervisory minimums.
3. **Optimal Pricing Under Competition:** Picking the contractual interest rate that yields an adequate $\text{RAROC}$ on that allocated capital. Crucially, banks compete fiercely rather than operating as monopolies: competition effectively *caps* the interest rate a borrower will accept (quote too high, and the client takes its loan to a rival bank across the street). Whenever the market caps the price, the bank can hit its $\text{RAROC}$ target only by tuning the other two levers—controlling the **risk** it accepts (better collateral, tighter covenants) or optimising the **capital** it allocates through sharper, less blunt risk modelling.

Therefore, modelling depth always scales with **economic materiality** and the bank's regulatory tier. Compare two real-world lending books: on a fully secured **gold loan** capped at **$60\text{--}70\%$ $\text{LTV}$**, the collateral is globally liquid, often appreciating, stored right inside the bank's own vault (zero legal repossession battles!), auctionable in days, and carries near-zero regulatory risk weights—pouring huge budgets into exotic behavioural $\text{EAD}$ or deep-learning recovery models adds almost nothing beyond setting competitive interest rates. On massive **corporate loans** or long-dated **housing loans** managed under Advanced IRB, by contrast, even a $2\text{ percentage-point}$ sharpening in $\text{EAD}$, $\text{LGD}$, or $\text{MA}$ swings hundreds of crores in regulatory capital and determines both compliance and commercial profitability.

## 4. Explainable AI (XAI) and Continuous Model Governance

Throughout Sections 7.1 to 7.4, we saw how gradient boosting, sequence models, and NLP boost predictive accuracy on $\text{PD}$, $\text{EAD}$, and $\text{LGD}$. Yet inside a regulated bank, higher accuracy collides head-on with a strict legal requirement—the classic **accuracy vs. interpretability trade-off**. Under Advanced IRB, a bank cannot walk into a central bank inspection and shrug, *"Our $500\text{-tree}$ ensemble flagged $38\%$ $\text{LGD}$, trust the test error."* Supervisors reject opaque "black boxes": risk teams must *prove* that predictions are conservative, stable across cycles, and grounded in causal financial economics.

To capture the accuracy gains of machine learning without losing auditability or control, modern model risk governance relies on four automated pillars:

- **Pre-Model Data Quality Screening:** Automated anomaly-detection pipelines intercept missing collateral records, stale property valuations, unit errors, and unrecorded limit changes *before* dirty data can poison model training or live scoring (preventing the exact proxy-bias disaster from our commercial real estate example above).
- **Ensemble Uncertainty Quantification:** Running complementary statistical and ML model families side by side exposes how widely their forecasts disagree—measuring **model uncertainty** explicitly (just like our XYZ Inc. TTC-versus-PIT example above) instead of lulling executives with a single falsely precise point estimate.
- **Explainable AI (Feature Attribution):** Post-hoc attribution frameworks such as **SHAP (SHapley Additive exPlanations)**—borrowed from cooperative game theory to divide each individual prediction fairly across its input features—decompose complex ML outputs into transparent, auditable driver bars. This lets validation teams prove to regulators that higher predicted $\text{LGD}$ or $\text{EAD}$ stems from genuine economic drivers (weaker seniority, lower collateral rank, faster utilisation velocity) rather than noisy quirks or spurious correlations.
- **Automated Backtesting and Drift Alerts:** Once a model enters production, continuous monitoring tracks predicted default rates and loss severities against actual realised outcomes quarter after quarter. For example, if an emerging macroeconomic shift causes realised portfolio defaults to **breach upper control confidence bands for two consecutive quarters**, the dashboard fires an automatic **model drift alert**—triggering proactive investigation and recalibration long before the next formal annual regulatory review cycle.

We have now walked through the complete theory *and* institutional realities of $\text{PD}$, $\text{EAD}$, and $\text{LGD}$. In the final section of Week 7, let us step behind the keyboard and watch these concepts come alive numerically—first simulating empirical $\text{CCF}$ regression and discounted economic $\text{LGD}$, and then acting as an independent Model Risk Management team refereeing Logistic Regression against Random Forest when a borrower population drifts.

---

# 7.6 Applied Modelling Labs: EAD/LGD Simulation and Two-Model Validation

Everything up to this point has examined exposure, recovery, maturity, and governance from the architect's desk. To turn theory into working quantitative muscle, this final section walks through two hands-on computational labs: (1) a **live simulation** that estimates empirical $\text{CCF}$ via regression and measures the dollar-eroding gap between undiscounted and time-value-adjusted **economic $\text{LGD}$**, and (2) an **experiential validation lab** where you step inside a bank's independent audit team to referee two competing $\text{PD}$ model families once the incoming borrower population drifts.

## Part 1: Simulating CCF Regression and Economic LGD

In the EAD/LGD simulation (`Live_EAD_LGD_Simulation1.ipynb`), we work with two synthetic banking datasets mirroring the core tables of a bank's credit-risk warehouse:

- `revolving_facilities_ead.csv`: **$1{,}200$ revolving credit facilities**, recording each account's sanctioned credit limit, pre-default drawn balance, pre-default utilisation ratio, drawn balance at default, and a binary default indicator (`defaulted_flag`).
- `defaulted_accounts_recovery_cashflows.csv`: **$400$ defaulted accounts**, recording each loan's $\text{EAD}$, pledged collateral value, total nominal cash recoveries, direct workout costs, and `months_to_final_recovery`.

### 1. Empirical CCF Estimation and Linear Regression

Before writing a single line of regression code, we enforce a fundamental sampling rule: **realised $\text{CCF}$ is computed strictly on facilities that actually defaulted** (`defaulted_flag == 1`). Why? Because non-defaulted accounts have never experienced a default event—there *is* no observed drawn-at-default balance against which to measure a pre-default "run to default." (Notice immediately how fiercely this echoes Section 7.5's data-sparsity warning: even in a portfolio of $1{,}200$ active credit lines, we only get to train and test our $\text{EAD}$ model on the small slice that defaulted!)

For each defaulted facility $i$, we first compute the spare pre-default headroom $\text{Undrawn}_i = \text{Credit Limit}_i - \text{Drawn}_{\text{pre-default}, i}$, and then calculate the realised facility-level $\text{CCF}_i$ (which is algebraically the exact rupee/dollar version of the empirical $\text{LEF}$ ratio from Section 7.4), clipping the result to the unit interval $[0, 1]$:

$$
\text{CCF}_i = \operatorname{clip}\!\left(\frac{\text{Drawn}_{\text{default}, i} - \text{Drawn}_{\text{pre-default}, i}}{\text{Credit Limit}_i - \text{Drawn}_{\text{pre-default}, i}},\; 0,\; 1\right)
$$

Let us check every piece of this expression. The index $i$ labels each individual defaulted credit line. The **numerator** $\text{Drawn}_{\text{default}, i} - \text{Drawn}_{\text{pre-default}, i}$ is the extra cash drawn between the pre-default snapshot and default day, while the **denominator** $\text{Credit Limit}_i - \text{Drawn}_{\text{pre-default}, i}$ is the undrawn cushion originally available at the snapshot. Why wrap the ratio inside $\operatorname{clip}(\cdot,\; 0,\; 1)$? Because raw banking data produces boundary quirks: a borrower who partially paid down their balance right before failing creates a slightly *negative* ratio, whereas unpaid accrued interest, late penalties, or a bank-initiated limit cut can push $\text{Drawn}_{\text{default}, i}$ above $\text{Credit Limit}_i$ and yield a ratio *greater than $1$* (especially when the denominator is small). Clipping maps values below $0$ to $0$ and values above $1$ to $1$ so this baseline regression stays within standard conversion-factor bounds.

Next, we test the tempting single-feature hypothesis that *"$\text{CCF}$ rises smoothly with pre-default utilisation"* by splitting the defaulted sub-cohort into **$75\%$ training / $25\%$ test** sets and fitting a simple ordinary least squares (OLS) linear regression predicting $\text{CCF}$ solely from `utilization_pre_default`.

**Simulation Findings and Analytical Interpretation:**
- **Sample attrition & baseline mean:** Out of $1{,}200$ revolving facilities, exactly **$130$ facilities defaulted** ($\approx 10.8\%$), yielding an empirical average **$\text{CCF} = 0.141$ ($14.1\%$)** across defaulters.
- **Univariate OLS fit:** The fitted straight line produced a positive slope of **$0.096$** and an intercept of **$0.090$**—directionally consistent with the intuition that accounts carrying higher pre-default utilisation tend to convert slightly more of their remaining limit—yet achieved an out-of-sample **test-set $R^2 = -0.102$**.
- **Why is test $R^2$ negative?** Recall that out-of-sample $R^2 = 1 - \frac{\sum (y_i - \hat{y}_i)^2}{\sum (y_i - \bar{y}_{\text{test}})^2}$ compares a model's squared prediction errors against the dirt-simple benchmark of predicting the constant test-set average $\bar{y}_{\text{test}}$ for every single account. An $R^2 = -0.102$ proves that fitting a straight line on `utilization_pre_default` alone actually predicts **$10.2\%$ worse** in squared-error terms than ignoring the feature completely and guessing the mean! Intuitively, a *single static snapshot* of utilisation tells you almost nothing about *trajectory*: a healthy firm always hovering peacefully around $60\%$ utilisation behaves very differently from a distressed firm that bolted from $15\%$ to $60\%$ over the past sixty days. Borrower drawdown before default is noisy and governed by omitted behavioural and structural drivers—month-on-month drawdown velocity, credit rating migrations, sector stress, deposit-balance erosion, covenant restrictions, and facility tenure. Modelling $\text{CCF}$ usefully therefore demands richer multi-feature behavioural datasets and more flexible nonlinear or machine learning architectures.

### 2. Undiscounted vs. Economic (Discounted) LGD

In the second half of the simulation, we switch to the $400$ defaulted accounts in `defaulted_accounts_recovery_cashflows.csv` to put an exact number on the **indirect opportunity cost (time value of money)** introduced back in Section 7.2.

Why must delayed recoveries be **discounted** back to the date of default? Run a crisp $1\text{-step}$ intuition check: suppose a bank's annual **discount rate** (reflecting its cost of funding and required return on capital frozen inside a stalled workout) is $r = 9\%$, and a bankruptcy court finally hands the bank ₹$100$ lakhs exactly $3$ years ($36$ months) *after* default. Ask: how much cash in hand *on default day* would have grown to ₹$100$ lakhs at $9\%$ compounded annually? Only $\frac{\text{₹}100}{(1.09)^3} = \frac{\text{₹}100}{1.2950} \approx \text{₹}77.2$ lakhs! Simply waiting $3$ years silently evaporated roughly ₹$22.8$ lakhs of real economic value—even before paying a single lawyer.

To measure that gap across all $400$ accounts, the lab compares two definitions side by side:

- **Undiscounted (Nominal) $\text{LGD}$** subtracts direct out-of-pocket workout costs from total raw cash collected, acting naively as if cash arriving $4$ years later is just as valuable as cash arriving on default day:
  $$
  \text{LGD}_{\text{undiscounted}, i} = \operatorname{clip}\!\left(1 - \frac{\text{Recovered}_{\text{total}, i} - \text{Workout Cost}_i}{\text{EAD}_i},\; 0,\; 1\right)
  $$
- **Economic (Discounted) $\text{LGD}$** pulls total recovered cash back to its **present value on the date of default** using the annual discount rate $r$ (set to **$r = 9\%$** in the simulation) and a **single-payment timing proxy** $t_i = \text{months\_to\_final\_recovery}_i$ (dividing $t_i$ by $12$ converts months into fractional years):
  $$
  \begin{aligned}
  \text{Recovered}_{\text{discounted}, i} &= \frac{\text{Recovered}_{\text{total}, i}}{(1 + r)^{t_i / 12}} \\
  \text{LGD}_{\text{economic}, i} &= \operatorname{clip}\!\left(1 - \frac{\text{Recovered}_{\text{discounted}, i} - \text{Workout Cost}_i}{\text{EAD}_i},\; 0,\; 1\right)
  \end{aligned}
  $$

Here, for each defaulted loan $i$, $\text{EAD}_i$ is the balance owed on default day, $\text{Recovered}_{\text{total}, i}$ is the sum of gross nominal cash recovered, $\text{Workout Cost}_i$ is the direct legal/collection/administrative expense, $r$ is the annual discount rate, and $t_i / 12$ is the elapsed workout duration in years. (As a practical implementation detail, in full bank production systems where recovery instalments and legal bills trickle in across dozens of separate dates, *each* individual cash inflow and outflow is discounted from its exact transaction date back to default day; this simulation intentionally simplifies inflows via the single final-recovery timing proxy $t_i$ and deducts $\text{Workout Cost}_i$ undiscounted.)

**Simulation Findings and Analytical Interpretation:**
- **Portfolio-wide discounting impact:** Across the $400$ defaulted accounts, **average undiscounted $\text{LGD}$ was $0.768$ ($76.8\%$)**, whereas **average economic (discounted) $\text{LGD}$ climbed to $0.794$ ($79.4\%$)**—an immediate **$2.6\text{ percentage-point}$ upward shift** generated *solely* by discounting delayed recoveries at $r = 9\%$.
- **Guaranteed monotonicity:** Mathematically, whenever recovery takes positive time ($t_i > 0$) and the discount rate is positive ($r > 0$), the compounding denominator satisfies $(1 + r)^{t_i / 12} > 1$. Therefore $\text{Recovered}_{\text{discounted}, i} \le \text{Recovered}_{\text{total}, i}$ (strictly smaller whenever any positive cash is collected), which guarantees $\text{LGD}_{\text{economic}, i} \ge \text{LGD}_{\text{undiscounted}, i}$ on *every single account* (with equality only if recovery is zero or clipping binds at $0$ or $1$).
- **Where is the gap widest?** Because $(1 + r)^{t_i / 12}$ compounds exponentially in $t_i$, **slow, protracted workouts** (accounts with large $t_i$, such as bitterly litigated corporate insolvencies) endure dramatically steeper present-value erosion—and show the widest spread between economic and undiscounted $\text{LGD}$—compared with quick liquidations. This nails down computationally why Basel regulators demand **economic (discounted) $\text{LGD}$** rather than naive undiscounted accounting recovery.

## Part 2: Comparative Model Validation — Logistic Regression vs. Random Forest

Part 1 looked inside $\text{EAD}$ and $\text{LGD}$ estimation. Now connect back to **Section 7.5's governance pillar** and **Week 6's $\text{PD}$ model comparison** by stepping into the chair of **Model Risk Management (MRM)**—the independent "second line of defence" audit team inside a bank (kept organisationally separate from the quants who build models so there is zero conflict of interest). MRM's mandate is to challenge, stress-test, and either certify or reject a model before real lending dollars and regulatory capital depend on it.

In the experiential learning lab (`Lab_ModelValidation_TwoModelComparison.ipynb`), MRM evaluates two competing $\text{PD}$ models trained on the exact same historical development snapshot (`model_validation_dev_sample.csv`) and then unleashed on a newer, **drifted current population** (`model_validation_current_sample.csv`) whose borrower profile has shifted over time:

- **Candidate 1 — Logistic Regression** (`max_iter=1000`): A classic linear-in-log-odds model—smooth, transparent, and easy to audit coefficient by coefficient.
- **Candidate 2 — Random Forest** (`n_estimators=300`, `max_depth=6`): A nonlinear ensemble of $300$ bounded-depth decision trees—capable of picking up sharp feature interactions, yet trickier to interpret and potentially more sensitive to shifts in key splitting regions.

Both classifiers predict borrower default using the same eight retail/consumer loan features: `age`, `monthly_income`, `existing_loans`, `credit_utilization` (the fraction of revolving credit limit currently drawn), `delinquencies_24m` (the count of late or missed debt payments over the last $24$ months), `employment_years`, `loan_amount`, and `dti_ratio` (**Debt-to-Income ratio**—total monthly debt payments divided by monthly income, measuring how tightly a household's paycheck is squeezed by existing repayments).

A regulatory-grade validation review grades both candidates across **three independent pillars**: *has the input data changed?*, *does the model still rank risky borrowers above safe ones?*, and *are its predicted probability levels still accurate?*

### Pillar 1: Population Stability Index (PSI) — Input Drift Detection

Before immediately blaming a model for slipping accuracy, MRM checks a simpler diagnostic question: *are the borrowers walking through our doors today drawn from the same statistical distribution as the borrowers the model learned from during training?*

To measure **covariate (input) drift** feature by feature, we chop the development distribution into **$B = 10$ quantile bins** (deciles, extending the outermost left and right cutoffs to $-\infty$ and $+\infty$ so unusually low or high incoming observations always land inside a valid bucket). Next, for each bin $j \in \{1, \dots, B\}$, we compute the share of development observations $p_{\text{dev}, j}$ (each near $0.10$) and the share of current-sample observations $p_{\text{cur}, j}$ falling inside those *exact same* development bin boundaries—flooring both proportions at **$10^{-4}$** so an empty bucket never triggers division by zero or $\ln(0)$—and compute the **Population Stability Index ($\text{PSI}$)**:

> [!abstract] Definition: Population Stability Index (PSI)
> $$
> \text{PSI} = \sum_{j=1}^{B} \left(p_{\text{cur}, j} - p_{\text{dev}, j}\right) \ln\!\left(\frac{p_{\text{cur}, j}}{p_{\text{dev}, j}}\right)
> $$
> Standard banking governance thresholds classify input drift into three zones:
> - **$\text{PSI} < 0.10$ — STABLE:** Negligible distribution shift; population matches development baseline.
> - **$0.10 \le \text{PSI} < 0.25$ — WATCH:** Moderate shift requiring closer monitoring and root-cause investigation.
> - **$\text{PSI} \ge 0.25$ — SIGNIFICANT SHIFT:** Major distributional drift; model assumptions may no longer hold, warranting recalibration or redevelopment.

If you recognize that formula from information theory, spot on! Expanding the parentheses gives $\sum_{j=1}^{B} p_{\text{cur}, j} \ln\!\left(\frac{p_{\text{cur}, j}}{p_{\text{dev}, j}}\right) + \sum_{j=1}^{B} p_{\text{dev}, j} \ln\!\left(\frac{p_{\text{dev}, j}}{p_{\text{cur}, j}}\right)$: **$\text{PSI}$ is literally the symmetric Kullback–Leibler divergence** (also known as Jeffreys divergence) between the current and development histograms! Because both terms share the same sign inside every single bin (whenever $p_{\text{cur}, j} > p_{\text{dev}, j}$, both the difference and the log-ratio are positive; whenever $p_{\text{cur}, j} < p_{\text{dev}, j}$, both are negative so their product is still positive), every summand is non-negative—guaranteeing $\text{PSI} \ge 0$, with $\text{PSI} = 0$ if and only if the current distribution mirrors the development baseline identically.

### Pillar 2: Discrimination Stability (ROC-AUC Decay)

Once Pillar 1 flags *which* borrower attributes have drifted, Pillar 2 tests whether each model kept its **discrimination (rank-ordering) power**—recall from Week 6 that the **Area Under the ROC Curve ($\text{AUC}$)** equals the probability that a randomly selected defaulter receives a higher predicted $\text{PD}$ than a randomly selected non-defaulter. We evaluate $\text{AUC}$ on both the development sample ($\text{AUC}_{\text{dev}}$) and the drifted current sample ($\text{AUC}_{\text{cur}}$) and measure the drop:

$$
\Delta\text{AUC} = \text{AUC}_{\text{dev}} - \text{AUC}_{\text{cur}}
$$

Here, $\Delta\text{AUC} \approx 0$ signals rock-solid rank-order stability, while a large positive $\Delta\text{AUC}$ flags painful performance decay. Setting Logistic Regression's $\Delta\text{AUC}$ beside Random Forest's $\Delta\text{AUC}$ exposes **generalisation versus overfitting under drift**. In development, the $300\text{-tree}$ Random Forest often wins a higher $\text{AUC}_{\text{dev}}$ by carving intricate, nonlinear splits around training-period feature interactions. Yet when the economy shifts, if the exact variables holding high split importance inside those trees are the very features flagged by Pillar 1's $\text{PSI}$ as shifting (`WATCH` or `SIGNIFICANT SHIFT`), the Random Forest can suffer a steeper $\Delta\text{AUC}$ tumble than the smoother, lower-variance Logistic Regression.

### Pillar 3: Calibration Back-Testing (Exact Binomial Test)

Even a flawless $\text{AUC}$ cannot save a bank's balance sheet by itself. Remember from Week 6 the crucial distinction between *discrimination* and **calibration**: suppose a model accidentally doubles *every* borrower's true $\text{PD}$ (turning $2\%$ into $4\%$, and $5\%$ into $10\%$). Because every borrower stays in the exact same sorted order, **$\text{AUC}$ does not drop by even $0.001$**—yet the bank's calculated Expected Loss $\text{EL} = \text{PD} \times \text{EAD} \times \text{LGD}$ silently doubles! Conversely, halving every $\text{PD}$ leaves $\text{AUC}$ spotless while cutting loss provisions dangerously in half.

To check whether the *level* of predicted default probabilities still lines up with reality on the current portfolio of $n$ borrowers, we compute the portfolio's average predicted default probability $\bar{p} = \frac{1}{n}\sum_{i=1}^{n} \widehat{\text{PD}}_i$ (where $\widehat{\text{PD}}_i$ is the model's predicted probability for borrower $i$), tally the actual realised default count $k = \sum_{i=1}^{n} y_i$ (where $y_i = 1$ if borrower $i$ defaulted and $0$ otherwise), and run a two-sided **exact binomial test** (`scipy.stats.binomtest(k, n, p=avg_pd)`):

$$
H_0: p_{\text{true}} = \bar{p} \quad \text{vs.} \quad H_1: p_{\text{true}} \neq \bar{p}
$$

Under the null hypothesis $H_0$, realised defaults behave like $n$ independent biased coin flips each landing "default" with probability $\bar{p}$ (so we expect roughly $n\bar{p}$ defaults). The resulting **$p\text{-value}$** quantifies how surprising an observed count as extreme as $k$ would be if the model truly were well-calibrated:

- **$p\text{-value} > 0.05$:** Realised defaults on the current sample sit reasonably close to the model's expected count $n\bar{p}$—there is insufficient evidence to reject $H_0$, so the model **passes** the portfolio-level calibration back-test.
- **Very small $p\text{-value}$ ($\le 0.05$):** Strong statistical evidence of systematic miscalibration—either **under-prediction** ($k / n > \bar{p}$, meaning real defaults beat forecasts, causing dangerous under-provisioning of $\text{EL}$ and insufficient regulatory capital) or **over-prediction** ($k / n < \bar{p}$, inflating quoted interest rates and driving good customers to competing banks).

### Model Certification Trade-Offs and Production Sign-Off Gaps

Placing Pillars 1, 2, and 3 into a single MRM scorecard yields two nuanced, real-world governance lessons that separate textbook ML benchmarking from institutional banking validation:

1. **Calibration vs. Discrimination in Certification:** Imagine our validation readout shows one candidate model *passing* the exact binomial back-test while the rival *fails* with a tiny $p\text{-value}$—even though the failing model still clings to a slightly higher current $\text{AUC}$. On a Kaggle leaderboard, the higher $\text{AUC}$ wins automatically. Inside a bank setting regulatory capital and $\text{EL}$ provisions, **miscalibration is often far more dangerous than a modest edge lost in rank-ordering**: systematically under-predicting $\text{PD}$ directly short-changes loss reserves and capital buffers. Consequently, MRM finds a slightly lower-$\text{AUC}$ model that remains well-calibrated and stable under drift far more defensible for **interim recertification**. (Equally smart: MRM does *not* necessarily throw the higher-$\text{AUC}$ model in the bin—because strong discrimination with biased level can often be rescued through **recalibration**, shifting its output probability scale back in line with observed default rates.)
2. **What Else MRM Needs Before Production Sign-Off:** Completing this three-pillar battery (feature-level $\text{PSI}$, portfolio $\text{AUC}$ decay, and a portfolio-level binomial back-test) is *necessary*, yet *not sufficient*, to unlock full production sign-off. Before granting unrestricted approval, a bank's validation function typically demands four additional checks:
   - **Score-level $\text{PSI}$:** Checking drift in the distribution of *predicted $\widehat{\text{PD}}$ outputs* themselves—not solely in raw input columns—since subtle simultaneous shifts across several weakly drifting features can compound into major score drift.
   - **Granular calibration across buckets:** Inspecting calibration inside individual rating grades or risk deciles (using calibration plots / reliability diagrams, the **Hosmer–Lemeshow test**, or the **Brier score**), because a portfolio-level average $\bar{p}$ can pass deceptively if severe *under-prediction* on risky borrowers cancels out severe *over-prediction* on safe borrowers!
   - **Correlated defaults and macroeconomic stress testing:** The exact binomial test assumes all $n$ defaults are *statistically independent* coin flips. In reality, borrowers share the same economy, interest rates, and unemployment shocks; when defaults become positively correlated in a recession, true variance exceeds binomial variance $n\bar{p}(1 - \bar{p})$, so stress testing under correlated macro scenarios is essential.
   - **Explainability, fairness, and governance controls:** Auditing SHAP attributions or logistic-regression coefficient signs to confirm sensible economics (for example, checking that higher `delinquencies_24m` never *reduces* predicted $\text{PD}$), verifying fairness and non-discrimination compliance, enforcing regulatory downturn/floor checks, completing full technical documentation, and wiring automated ongoing drift-alert thresholds in production.

> [!summary] Week 7 Core Takeaways
> - **Facility Structure Drives Risk:** Term loans amortise predictably with stable collateral coverage, whereas revolving facilities carry volatile pre-default drawdown risk ($\text{LEF}$ / $\text{CCF}$) that simultaneously inflates $\text{EAD}$ and dilutes collateral coverage to elevate $\text{LGD}$.
> - **LGD Is Dynamic Economic Severity:** $\text{LGD} = 1 - \text{Recovery Rate}$ depends on claim seniority, collateral liquidity, workout costs, time-value discounting (**economic vs. undiscounted $\text{LGD}$**), and macroeconomic cycles (strong negative correlation between recovery and default rates requiring **Downturn $\text{LGD}$**).
> - **Maturity Multiplies Capital:** Longer-dated exposures face multi-year credit migration risk captured by the Basel II Maturity Adjustment $\text{MA}$, which equals $1.0$ at $M = 1$ year and scales required capital upward—most sharply for low-$\text{PD}$ borrowers.
> - **Data Quality & Governance Are Binding Constraints:** Non-random missing data and benign-period calibration severely bias $\text{EAD}$/$\text{LGD}$ models; robust deployment pairs clean data infrastructure with regulatory-compliant validation ($\text{PSI}$, $\text{AUC}$ stability, binomial back-testing) and explainable AI monitoring.

With Week 6 ($\text{PD}$) and Week 7 ($\text{EAD}$, $\text{LGD}$, maturity adjustment, and validation) combined, you now command every piece of the bank's Expected Loss and IRB capital engine—largely told through the lens of individual corporate contracts, collateral workouts, and revolving lines. Notice, however, the consumer features that quietly previewed themselves in our Part 2 validation lab (`age`, `monthly_income`, `credit_utilization`, `delinquencies_24m`, `dti_ratio`): in **Week 8 (Retail Credit Scorecards)**, we shift scale completely from bespoke corporate deals to *millions* of high-volume, standardised retail loans (credit cards, personal loans, auto loans, mortgages), learning how Basel treats retail portfolios, how banks convert applicant data and **credit bureau reports** into transparent, point-based scorecards with policy overrides, and how analysts overcome the subtle selection bias of never observing default outcomes on rejected applicants (**reject inference**).

---

# Skeleton Index

## 7.1 Types of Exposures: Term Loans vs. Revolving Credit

**[Expected Loss Decomposition & Role of EAD and LGD]**
- State the Expected Loss ($\text{EL}$) equation, specify the domain/units and distinct economic question answered by each parameter, and explain how $\text{EAD}$ and $\text{LGD}$ extend Week 6's $\text{PD}$ framework.
- Explain why $\text{EAD}$ must be established before $\text{LGD}$ carries economic weight for a bank's capital reserves, and contrast the broad drivers of $\text{PD}$ against those of $\text{EAD}$ and $\text{LGD}$.

### Fund-Based vs. Non-Fund-Based Lending

**[Credit Facilities and Balance-Sheet Boundary]**
- Disambiguate the common banking usages of the term *credit* and define fund-based lending versus non-fund-based lending with standard examples of each.
- Trace the mechanism by which a letter of credit (LC) or bank guarantee (performance guarantee) generates fee income as an off-balance-sheet contingent liability and crystallizes into a fund-based exposure upon counterparty failure.
- Explain the conceptual role of a Credit Conversion Factor ($\text{CCF}$) in bringing non-fund-based commitments into $\text{EAD}$ and risk-weighted assets.

### Classification of Fund-Based Facilities by Tenure and Flexibility

**[Structural Taxonomy of Funded Loans]**
- List the four structural dimensions used by credit risk systems to classify fund-based facilities, and distinguish the lending sense of *short-term* vs. *long-term* from the market-trading sense.
- Compare short-term loans, long-term (term) loans, and revolving credit facilities across maturity horizon, primary purpose (working capital and current assets vs. non-current fixed assets), disbursement mechanism (including amortising schedules vs. sanctioned credit limits), primary repayment source, and pre-default exposure path.
- Explain the operational mechanics of cash credit (CC) accounts, secured overdrafts (OD), and retail credit cards.
- Define an evergreen revolving facility and explain its distinct risk profile relative to term loans and periodically reviewed credit lines.

### Why Facility Structure Dictates Both EAD and LGD

**[Term Loan vs. Revolving Pre-Default Exposure and LGD Spillover]**
- Contrast the $\text{EAD}$ formulation for a fully disbursed term loan (including accrued interest) against that for a revolving credit facility partitioned into sanctioned limit, drawn balance, and undrawn commitment.
- Explain the "run to default" mechanism for distressed revolving borrowers (contrasting liquidity-strapped honest firms with strategic defaulters or stressed cardholders) and articulate the bank's real-time dilemma when considering freezing a working capital line.
- Describe how empirical $\text{CCF}$ behaves across benign economic periods versus severe downturns or acute distress.
- Define $\text{LGD}$ in terms of $\text{EAD}$, net recovery, and the recovery rate, and trace the complete causal chain linking liquidity distress on revolving facilities to $\text{EAD}$, collateral coverage dilution, $\text{LGD}$, unexpected losses, and Basel III regulatory capital reserves.
- Critique three common credit risk misconceptions regarding facility commitments vs. exposure, inherent risk of revolving flexibility, and static $\text{EAD}$.

**[Worked Examples]**
- **Example (Classifying Credit Facilities by Type):** A manufacturing company approaches a bank for two distinct credit facilities: (a) Facility A — a $4\text{-year}$ loan to purchase specialised manufacturing machinery, to be repaid from the firm's projected operating cash flows; and (b) Facility B — a flexible working capital line that the company can draw and repay repeatedly over the year as its inventory and receivables cycle turns over. Classify both facilities and explain why accurate classification is essential for risk modelling.
- **Example (Divergent EAD Behaviour and CCF Sensitivity Across Facility Types):** A bank extends two $\$5\text{ million}$ credit facilities to two different corporate borrowers entering financial distress: Borrower A holds a fully disbursed term loan whose principal has amortised down to an outstanding balance of $\$4.2\text{ million}$, while Borrower B holds a $\$5\text{ million}$ revolving credit line with $\$2\text{ million}$ currently drawn and $\$3\text{ million}$ undrawn. (1) Compute $\text{EAD}$ for both borrowers assuming a calibrated $\text{CCF}$ of $0.65$ for Borrower B. (2) Evaluate the sensitivity of Borrower B's $\text{EAD}$ if accelerating distress drives $\text{CCF}$ up to $0.85$, versus if strict covenant monitoring suppresses $\text{CCF}$ down to $0.20$.

### Applied AI and Machine Learning for Exposure Classification and Monitoring

**[Automated Exposure Pipelines]**
- Explain how NLP document parsing (on credit agreements and term sheets), transactional anomaly detection, dynamic facility-level $\text{CCF}$ models (including drawdown velocity and covenant headroom features), and proactive mitigation workflows work together to classify and monitor exposures.

## 7.2 Key Drivers of EAD and LGD

**[Breakdown of Static Origination Assumptions]**
- Analyze why locking $\text{EAD}$ and $\text{LGD}$ at origination constants breaks down during an economic downturn.

### Drivers of Exposure at Default (EAD)

**[Outstandings and Undrawn Commitments]**
- Distinguish between outstandings (on-balance-sheet exposure) and undrawn commitments (contingent exposure), and explain the mechanism of moral hazard driving pre-default drawdowns.

**[The Loan Equivalency Factor (LEF)]**
- Explain why an undrawn credit line constitutes a financial option for the borrower and why its drawdown proportion must be treated as a stochastic variable.
- Define the Loan Equivalency Factor ($\text{LEF}$, also denoted $\text{LEQ}$), state its domain and the dynamic $\text{EAD}$ formula, and clarify its working terminological distinction from regulatory $\text{CCF}$.
- Compare typical empirical $\text{LEF}$ behaviour across investment-grade corporates, mid-market firms, distressed high-yield borrowers, and retail credit cards (defining investment-grade vs. high-yield).

**[Covenants, Embedded Options, and Information Asymmetry]**
- Define loan covenants with representative examples and explain how covenants and drawdown rights act as competing embedded options for lender and borrower.
- Explain how information asymmetry and operational reporting/execution lags affect a bank's ability to constrain $\text{LEF}$ prior to default.

**[Worked Example]**
- **Example (Applying the EAD Formula and Testing LEF Sensitivity):** A corporate client holds a $\$20\text{ million}$ revolving credit facility with a current outstanding balance of $\$8\text{ million}$. Based on the borrower's rating class and facility type, the bank's risk model assigns a Loan Equivalency Factor of $\text{LEF} = 0.40$. (1) Calculate the borrower's estimated $\text{EAD}$. (2) Determine the impact on $\text{EAD}$ if a credit downgrade increases the estimated $\text{LEF}$ to $0.60$. (3) Compare $\text{EAD}$ across $\text{LEF} \in \{0.20, 0.40, 0.60, 0.80\}$ to illustrate parameter sensitivity.

### Drivers of Loss Given Default (LGD)

**[Core Economic Forces Governing Loss Severity]**
- Define a post-default workout, formulate $\text{LGD}$ as expected economic severity of loss relative to the recovery rate, and analyze the three primary drivers of $\text{LGD}$:
  - Collateral quality, liquidity, cyclicality, and collateral haircuts (distinguishing the forced-sale collateral haircut from a debt-restructuring haircut).
  - Seniority of the claim within a firm's capital structure, liens, statutory super-priority claims, and why identical-size loans to the same borrower can carry sharply different $\text{LGD}$s.
  - Direct out-of-pocket workout costs versus indirect (financial) opportunity costs (forgone interest and time value of money), distinguishing *gross* versus *net* recovery.
- Explain the commercial banking principle comparing certain immediate recovery against slightly larger, delayed, uncertain recovery, and discuss how national insolvency and bankruptcy codes influence workout frictions.

**[Worked Example]**
- **Example (Recovery Waterfall, Economic Downturn, and Seniority Disparity in LGD):** Evaluate the following three credit loss scenarios: (1) **Recovery Waterfall:** A $\$10\text{ million}$ exposure defaults; liquidating pledged collateral yields $\$6.5\text{ million}$ in gross proceeds, while legal fees, auction expenses, and administrative workout overhead consume $\$0.5\text{ million}$. Compute net recovery, net loss, and effective $\text{LGD}$. (2) **Normal vs. Downturn Cycle:** A $\$10\text{ million}$ secured loan has an expected net recovery rate of $65\%$ in normal economic conditions; during a severe macroeconomic downturn, collateral illiquidity and court delays drop expected recovery by $15$ percentage points to $50\%$. Compare $\text{LGD}$ and expected loss across both regimes. (3) **Seniority Disparity Under Stress:** Under downturn conditions, compare a $\$5\text{ million}$ senior secured loan (expected recovery $70\%$) against an identical $\$5\text{ million}$ junior unsecured loan (expected recovery $10\%$).

### Practical Four-Step Dynamic Framework and AI/ML Applications

**[Dynamic EAD/LGD Management Loop]**
- Outline the four-step dynamic framework integrating ML for $\text{EAD}$ and $\text{LGD}$ management (dynamic $\text{LEF}$ prediction, segmented recovery and cost modelling with workout text mining, automated covenant tracking, and macroeconomic stress linkage).
- Define debt-to-EBITDA, syndicated lenders, the legal-security meaning of a *charge*, loan pricing spreads, and tail-risk dynamics as used inside this framework.

## 7.3 LGD Modelling: Recovery Rates, Collateral, and Maturity Adjustments

### Empirical Recovery Rates by Seniority and the Corporate Waterfall

**[Measuring Recovery Rates: Market vs. Workout vs. Implied Market LGD]**
- Distinguish a corporate bond's face (par/nominal) value from its live market value.
- Contrast how recovery rates are measured under market $\text{LGD}$ for traded corporate bonds (including the rationale for using a delayed post-default trading window rather than default day itself) versus workout (economic) $\text{LGD}$ for non-traded bank loans, and briefly state what pre-default implied market $\text{LGD}$ denotes.

**[Capital Structure Waterfall, Spreads, and Empirical Distribution]**
- Explain the mechanism of the corporate capital structure waterfall (including the position of shareholders and the meaning of subordinated debt) and rank the five historical US corporate bond seniority tiers from highest to lowest typical recovery rate.
- Discuss whether historical recovery rates across all five seniority tiers are strictly monotonic and explain the risk–return trade-off linking claim seniority to credit spreads (distinguishing credit spreads from bid–ask spreads).
- Describe the typical empirical distributional shape of facility-level workout $\text{LGD}$s in bank portfolios and explain the role of borrower cures (and cure rates) in generating it.
- Disambiguate the meaning of the term *tranche* in corporate debt seniority structures.

**[Worked Example]**
- **Example (Recovery Rate and LGD Across Debt Seniority Classes):** A bank holds three bonds issued by the same defaulted corporate borrower—a senior secured bond, a senior unsecured bond, and a subordinated bond—each with a face value of $\$10\text{ million}$ ($\$30\text{ million}$ total nominal exposure). Using historical US corporate bond average recovery rates, calculate the expected recovery, expected dollar loss, and $\text{LGD}$ for each tranche.

### Cyclicality of Recovery Rates and Downturn LGD

**[Default–Recovery Co-Movement and Pro-Cyclicality]**
- Analyze the empirical relationship between default rates and recovery rates across benign economic expansions versus severe recessions on non-investment-grade bonds, explaining the underlying collateral supply-and-demand mechanism.
- Explain the pro-cyclical trap in credit-loss calibration, contrast Through-the-Cycle (TTC) normal recovery estimates against regulatory Downturn $\text{LGD}$, and justify why regulators mandate the latter for capital cushions.
- Critique four dangerous $\text{LGD}$ modelling myths (constant $\text{LGD}$, lossless senior secured loans, total-loss unsecured loans, and negligible maturity adjustments).

### The Basel II Maturity Adjustment (MA)

**[Tenor Risk and Credit Migration Risk]**
- Explain why a longer-dated loan carries greater risk than an otherwise identical shorter-dated loan—even over a one-year measurement horizon—distinguishing outright default horizon risk from credit migration risk and tracing the mark-to-market pricing mechanism of a rating downgrade.

**[Basel II IRB RWA and Maturity Adjustment Equations]**
- State the Basel II Internal Ratings-Based (IRB) Risk-Weighted Assets ($\text{RWA}$) equation, the Maturity Adjustment ($\text{MA}$) formula, and the smoothed maturity-sensitivity parameter $b$ formula (identifying its empirical KMV-style migration modelling origin).
- Interpret every factor and scaling constant in the $\text{RWA}$ and $\text{MA}$ formulas (including the capital-to-$\text{RWA}$ conversion constant, $\text{WCDR}$, the unexpected loss term, effective maturity $M$, and the input convention for $\text{PD}$ inside $\ln(\text{PD})$).
- Evaluate $\text{MA}$ at the unit (baseline) one-year effective maturity $M$, rewrite $\text{MA}$ to reveal its dependence on $M$ and $b$, and analyze how $\text{MA}$ responds to changes in both $M$ and $\text{PD}$.
- Provide the economic intuition behind the sensitivity of $\text{MA}$ to $\text{PD}$ (the multi-storey building floor analogy), and distinguish the behaviour of the relative multiplier $\text{MA}$ from total dollar $\text{RWA}$ across high-grade versus lower-grade borrowers.

**[Worked Example]**
- **Example (Applying the Basel II Maturity Adjustment):** A bank holds a $\$100\text{ million}$ portfolio of loans to A-rated corporate borrowers with an estimated $\text{PD} = 0.1\%$ ($0.001$), an $\text{LGD} = 60\%$, and an average maturity of $M = 2.5\text{ years}$. Compute the maturity-sensitivity parameter $b$ and the Maturity Adjustment factor $\text{MA}$, and interpret the capital impact relative to a $1\text{-year}$ portfolio.

### Seven-Step Strategic Framework and AI/ML in Modern LGD Modelling

**[End-to-End LGD Workflow]**
- Outline the seven-step strategic framework for modern $\text{LGD}$ modelling.
- Define the Loan-to-Value ($\text{LTV}$) ratio (and the related notion of *collateral margin*), explain why survival analysis is essential for modelling workout duration under data censoring (incomplete / right-censored workouts), and describe the role of Automated Valuation Models (AVMs) and facility-level tree/boosting models.

## 7.4 EAD Modelling: Behavioural Models and Credit Conversion Factors

### Behavioural Modelling via the Loan Equivalency Factor (LEF)

**[Empirical Cohort-Based LEF Estimation]**
- Define facility utilisation, explain why behavioural $\text{LEF}$ models are estimated retrospectively from historical cohorts of defaulted borrowers comparing an earlier observation point against default day, and state why freezing $\text{EAD}$ at current utilisation fails.
- State and interpret the empirical formula for $\text{LEF}$ in terms of observation-date utilisation $a\%$ and default-date utilisation $b\%$, show its equivalence to the currency-balance drawdown ratio under a constant sanctioned limit, and identify the numerical instability hazard when $a\%$ lies very close to full utilisation.

**[Worked Example]**
- **Example (Computing the Behavioural Loan Equivalency Factor):** A bank analyses historical records of borrowers who eventually defaulted on revolving credit facilities. For one borrower, utilisation at the periodic observation point was $a\% = 30\%$ of the credit limit, and utilisation at the time of default had climbed to $b\% = 90\%$. Calculate and interpret the borrower's $\text{LEF}$.

### Regulatory Approach: Credit Conversion Factors (CCF)

**[Standardised Conversion into Credit Equivalent and RWA]**
- Define the regulatory Credit Conversion Factor ($\text{CCF}$) and state the equations converting undrawn commitments into an on-balance-sheet credit equivalent, total regulatory $\text{EAD}$, and $\text{RWA}$ (explaining what credit equivalent and risk weight represent).
- Compare behavioural $\text{LEF}$ models against regulatory $\text{CCF}$ tables across data basis, granularity, Basel regulatory scope (Standardised Approach vs. Advanced IRB), and key practical trade-offs.

**[Worked Example]**
- **Example (Applying a Regulatory CCF to a Cash Credit Facility):** A bank extends a cash credit facility of ₹$250$ lakhs to a corporate client, of which ₹$150$ lakhs is currently drawn (which is also the average utilisation). Under applicable Basel regulations, the undrawn portion carries a regulatory $\text{CCF}$ of $20\%$. Calculate the credit equivalent of the undrawn commitment and the total credit equivalent exposure ($\text{EAD}$) to be risk-weighted.

### Respecting Contractual Structure: Staged Disbursements

**[Active vs. Bank-Gated Project Loan Tranches]**
- Explain the second banking meaning of the overloaded term *tranche* in staged-disbursement project finance term loans, identify which party holds the embedded option over locked future stages, and state why conversion factors must be restricted to contractually active disbursement stages.

**[Worked Example]**
- **Example (CCF Application on Staged Project Loan Disbursements):** A bank sanctions a long-term project loan of ₹$700$ crores structured into three disbursement stages, each requiring explicit bank approval before activation. Currently, only Stage 1 is active with a limit of ₹$150$ crores, of which the borrower has drawn ₹$50$ crores. Stages 2 and 3 (totalling ₹$550$ crores) have not yet fallen due for disbursement. Assuming a $20\%$ $\text{CCF}$ applies to active undrawn commitments, calculate the correct $\text{EAD}$ and contrast it with the erroneous result obtained by applying $\text{CCF}$ to the full unutilised sanction.

### Machine Learning and NLP in Modern EAD Estimation

**[Sequence Models, Contract Parsing, and Auditability]**
- Explain how time-series/sequence ML models, NLP contract validation on staged-disbursement clauses, and explainability tools strengthen modern $\text{EAD}$ estimation and support supervisory approval.

## 7.5 Issues: Data Quality, Model Uncertainty, and Regulatory Constraints

**[Temporal Disconnect and Breakdown of Parameter Independence]**
- Explain why $\text{PD}$, $\text{EAD}$, and $\text{LGD}$ remain uncertain despite the simplicity of the $\text{EL}$ equation, detailing both the temporal disconnect between historical calibration and future shock realisation and the statistical flaw in treating $\text{PD}$, $\text{EAD}$, and $\text{LGD}$ as independent across macroeconomic cycles.

### 1. Data Quality Challenges and Proxy Bias

**[Parameter-Specific Data Hazards and Non-Random Missingness]**
- Identify the distinct data quality hazards afflicting $\text{PD}$ (consistent default definitions, low-default portfolios, class imbalance), $\text{EAD}$ (historical tracking gaps and mid-year limit revisions across legacy IT systems), and $\text{LGD}$ (manual workout logging across fragmented units and data censoring from incomplete workouts).
- Explain how non-random missingness turns naive industry-average proxy imputation into systematic bias, define accounting *provisioning*, and justify why data quality—rather than algorithmic complexity—is the binding constraint in credit risk modelling.

**[Worked Example]**
- **Example (The Cost of Poor Data Quality and Proxy Substitution Bias):** A bank audits a portfolio of $500$ defaulted secured commercial loans to calibrate its $\text{LGD}$ model: $350$ loans ($70\%$) have clean, complete collateral and recovery records yielding a true average $\text{LGD}$ of $35\%$, while $150$ loans ($30\%$) have missing or inconsistent collateral records to which the bank substitutes a standard commercial real estate industry-average proxy of $30\%$ $\text{LGD}$. A subsequent forensic audit discovers that the missing-data segment is non-random—consisting mostly of smaller, single-purpose commercial properties in distressed secondary markets whose true liquidation $\text{LGD}$ is $50\%$. Quantify the bias introduced by proxy substitution.

### 2. Model Uncertainty and Methodology Divergence

**[Empirical TTC vs. Market-Based PIT Paradigms and Intelligence]**
- Compare empirical rating/regression-based (Through-the-Cycle, TTC) $\text{PD}$ models against market-based (Point-in-Time, PIT) $\text{PD}$ models (explaining bond spreads, Credit Default Swap [CDS] spreads, equity volatility, and the role of rating calibration).
- Summarize the main sources of model uncertainty specific to $\text{EAD}$ and $\text{LGD}$.
- Explain why quantitative models must be complemented by frontline branch and market intelligence—including updated balance sheets, stock statements (define their purpose in cash-credit lending), and rapid covenant enforcement.
- Define a basis point ($\text{bp}$) and explain why fixed-income markets express credit spreads in basis points.

**[Worked Example]**
- **Example (Divergence Between Empirical (TTC) and Market-Based (PIT) PD Models):** A bank estimates $\text{PD}$ for a BB-rated corporate borrower, XYZ Inc., during a sudden credit market crisis. Its empirical rating-based model assigns the historical through-the-cycle default rate for BB borrowers of $1.5\%$. Simultaneously, market turmoil causes XYZ's $5\text{-year}$ bond credit spread to widen from $300\text{ bps}$ to $500\text{ bps}$, causing the bank's market-based model to imply a point-in-time $\text{PD}$ of $8.0\%$. Explain why the two models diverge by $6.5$ percentage points and how modern institutions resolve this model uncertainty.

### 3. Regulatory Constraints Under Basel IRB and Business Trade-Offs

**[Basel Capital Tiers vs. ECL Provisioning]**
- Distinguish Basel capital adequacy regulations from Expected Credit Loss ($\text{ECL}$) accounting provisioning regimes (such as IFRS 9), and define regulatory floors and backtesting.
- Compare the Standardised Approach, Foundation IRB (F-IRB), and Advanced IRB (A-IRB) regarding who supplies $\text{PD}$, $\text{LGD}$, $\text{EAD}/\text{CCF}$, and effective maturity $M$, alongside governance and compliance requirements.

**[Balancing Risk, Capital, and Competitive Pricing (RAROC Perspective)]**
- Explain the concept of Risk-Adjusted Return on Capital ($\text{RAROC}$), economic capital, and the hurdle rate.
- Analyze the three interlocked business objectives every credit-modelling choice serves (quantifying true risk, sizing the capital buffer, and optimal pricing under competitive rate caps).
- Contrast how economic materiality and regulatory regime dictate vastly different modelling depths for fully secured gold loans versus large corporate or housing loans under Advanced IRB.

### 4. Explainable AI (XAI) and Continuous Model Governance

**[Four Automated Governance Pillars]**
- Explain the accuracy versus interpretability trade-off facing machine learning models under Advanced IRB.
- Describe the four automated pillars of modern model risk governance: pre-model data quality screening, ensemble uncertainty quantification, explainable AI feature attribution (e.g., SHAP), and automated backtesting with model drift alerts.

## 7.6 Applied Modelling Labs: EAD/LGD Simulation and Two-Model Validation

### Part 1: Simulating CCF Regression and Economic LGD

**[Empirical CCF Estimation and Linear Regression]**
- State the cohort-selection rule determining which revolving facilities are used to compute realised $\text{CCF}$, and explain why non-defaulted accounts are excluded.
- State the clipped empirical formula for facility-level realised $\text{CCF}_i$, explaining each variable and why raw conversion ratios can fall outside the unit interval before clipping.
- Interpret the out-of-sample $R^2$ diagnostic observed when fitting univariate OLS regression of realised $\text{CCF}$ on `utilization_pre_default` alone, and list the key omitted behavioural and structural drivers required to model drawdown risk effectively.

**[Undiscounted vs. Economic (Discounted) LGD]**
- Explain the economic rationale for discounting delayed workout recoveries back to the date of default using an annual discount rate $r$.
- State the simulation formulas for undiscounted (nominal) $\text{LGD}_i$, discounted recovery using the single-payment timing proxy $t_i$, and economic (discounted) $\text{LGD}_i$, noting how this single-payment approximation differs from multi-cash-flow production workouts.
- Analyze how discounting delayed recoveries changes facility-level and portfolio-average $\text{LGD}$ relative to undiscounted $\text{LGD}$ (stating the mathematical condition for the inequality and when equality can hold), and identify which types of defaulted accounts experience the widest divergence between the two measures.

### Part 2: Comparative Model Validation — Logistic Regression vs. Random Forest

**[Validation Setup and MRM Role]**
- Explain the organisational role of Model Risk Management (MRM) as an independent validation function, and compare the structural characteristics of the two candidate $\text{PD}$ model families evaluated on the development versus drifted current samples (Logistic Regression vs. Random Forest), including defining `credit_utilization`, `delinquencies_24m`, and `dti_ratio`.

**[Pillar 1: Population Stability Index (PSI) — Input Drift Detection]**
- Describe the quantile-binning and proportion-flooring preprocessing steps used to compute feature-level $\text{PSI}$ between development and current samples (including how outer boundaries handle extreme out-of-range values).
- State the formula for $\text{PSI}$, identify its information-theoretic equivalence, establish its sign/range properties, and recall the three standard banking governance drift zones and their decision thresholds.

**[Pillar 2: Discrimination Stability (ROC-AUC Decay)]**
- Define $\Delta\text{AUC}$ comparing development and current samples, and explain how contrasting $\Delta\text{AUC}$ across Logistic Regression and Random Forest diagnoses generalisation versus overfitting under feature drift flagged by $\text{PSI}$.

**[Pillar 3: Calibration Back-Testing (Exact Binomial Test)]**
- Explain why strong $\text{AUC}$ discrimination does not guarantee accurate Expected Loss or capital estimates.
- Specify the portfolio-level average predicted probability $\bar{p}$, observed default count $k$, and two-sided exact binomial hypothesis test used for calibration back-testing, and interpret the practical banking consequences of passing versus failing (under-prediction vs. over-prediction).

**[Model Certification Trade-Offs and Production Sign-Off Gaps]**
- Evaluate the MRM certification trade-off when one candidate model remains better calibrated under drift while a competing model retains marginally higher $\text{AUC}$ (distinguishing interim recertification from recalibration vs. outright rejection).
- Identify four additional validation checks beyond feature-level $\text{PSI}$, portfolio $\text{AUC}$, and the portfolio-level binomial test required prior to full production sign-off (score-level $\text{PSI}$, granular bucket-level calibration metrics and why portfolio averages can mislead, correlated defaults/macro stress testing addressing the binomial test's independence assumption, and explainability/fairness/governance controls).
