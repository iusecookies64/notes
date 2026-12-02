# 7.1 Types of Exposures: Term Loans vs. Revolving Credit

In our previous module on Probability of Default ($\text{PD}$), we focused on a binary question: *will the borrower default?* Yet knowing that a borrower might default tells us nothing about how much money is actually on the line when that happens, or how much of that exposure the bank will permanently lose. Together with $\text{PD}$, **Exposure at Default ($\text{EAD}$)** and **Loss Given Default ($\text{LGD}$)** complete the three-pillar architecture of **Expected Loss ($\text{EL}$)**:

$$
\text{EL} = \text{PD} \times \text{EAD} \times \text{LGD}
$$

Here, $\text{EAD}$ answers *"how much does the borrower owe the bank at the moment of default?"*, while $\text{LGD}$ answers *"what fraction of that owed amount will the bank fail to recover?"* Notice the natural sequence between them: $\text{EAD}$ must be crystallized before $\text{LGD}$ carries economic weight. A $40\%$ loss rate on a ₹1 exposure is trivial, whereas the same $40\%$ loss rate on a ₹100 crore exposure threatens capital reserves. Unlike $\text{PD}$ modelling, estimating $\text{EAD}$ and $\text{LGD}$ is structurally demanding because both parameters depend heavily on the contractual design of the credit facility, borrower behaviour under distress, collateral liquidation dynamics, and the broader economic cycle.

## Fund-Based vs. Non-Fund-Based Lending

Before comparing individual loan products, we need to draw a foundational boundary in commercial banking between facilities that disburse cash upfront and those that create contingent promises.

> [!abstract] Definition: Fund-Based vs. Non-Fund-Based Credit Exposures
> - **Fund-Based Lending:** Credit facilities that involve an immediate or flexible direct outflow of cash from the bank's balance sheet to the borrower (such as short-term loans, long-term loans, cash credits, overdrafts, and revolving credit lines).
> - **Non-Fund-Based Lending:** Off-balance-sheet commitments—such as **letters of credit (LCs)** and **bank guarantees (performance guarantees)**—that involve no upfront cash outlay at inception, generate fee income for the bank, and crystallize into a fund-based exposure only as a **contingent liability** if the customer fails to meet its obligations to a third party.

Even though non-fund-based facilities do not immediately move cash off the balance sheet, they still carry genuine default risk. When a counterparty fails to perform, the guarantee is invoked and the bank must pay out, instantly converting a contingent commitment into a funded exposure. Consequently, banks must incorporate non-fund-based items into $\text{EAD}$ estimation—typically through a **Credit Conversion Factor ($\text{CCF}$)**, which we will examine formally in Section 7.4. Our primary focus in this section is **fund-based lending**, whose exposure paths directly shape risk-weighted assets and capital reserves.

## Classification of Fund-Based Facilities by Tenure and Flexibility

Not all funded loans behave the same way once disbursed. Credit risk systems classify fund-based facilities across four structural dimensions—**maturity horizon**, **disbursement mechanism**, **primary repayment source**, and **pre-default exposure behaviour**—yielding three distinct categories:

1. **Short-Term Loans:**
   These facilities carry original maturities of **one year or less** and are engineered to finance temporary working capital build-ups such as inventory accumulation and accounts receivable. Repayment flows directly from the conversion of current assets into cash; a classic example is a seasonal line of credit drawn during peak manufacturing months and completely liquidated as inventory sells off and receivables are collected. They are typically secured against prime current assets (inventories and receivables), sometimes supplemented by collateral securities.
2. **Long-Term Loans (Term Loans):**
   Term loans carry original maturities **exceeding one year**, typically spanning an average tenure of **$3$ to $5$ years** and a maximum tenure of around **$10$ years**. They finance non-current fixed assets—machinery, factory construction, expansion, modernisation, or diversification—rather than day-to-day working capital. Crucially, a term loan is **fully disbursed upfront** at inception (or across predefined milestone instalments, as in a housing or project loan), and principal plus interest are repaid systematically along a fixed or amortising schedule funded by the borrower's projected operating cash flows.
3. **Revolving Credit Facilities:**
   Revolving credits—such as corporate **cash credit accounts**, **secured overdrafts**, working capital lines, and retail **credit cards**—offer the borrower maximum flexibility over a period of one year or more. Rather than receiving a fixed lump sum, the borrower is sanctioned a **credit limit** and holds the ongoing contractual right to draw funds, repay all or part of the outstanding balance as cash inflows arrive, and redraw repeatedly up to that ceiling. While usually secured on corporate books, certain revolving facilities are structured to convert into term loans or include **evergreen clauses** that renew automatically at maturity without requiring fresh bank review.

> [!warning] The Risk of Evergreen Revolving Facilities
> An **evergreen** revolving facility puts the bank at heightened default risk compared to both term loans and standard periodically reviewed credit lines. Because the facility rolls over automatically without a fixed maturity checkpoint forcing active credit re-underwriting, unmonitored structural rollover can obscure slowly deteriorating corporate solvency until distress becomes acute.

| Structural Dimension | Short-Term Loans | Long-Term (Term) Loans | Revolving Credits |
| :--- | :--- | :--- | :--- |
| **Maturity Horizon** | $\le 1$ year | $> 1$ year (typically $3\text{--}5$ yrs, up to $\sim 10$ yrs) | Multi-year commitment ($\ge 1$ year; may be evergreen) |
| **Primary Purpose** | Temporary working capital (inventory, receivables) | Fixed assets, expansion, modernisation | Ongoing day-to-day working capital / liquidity |
| **Disbursement Mechanism** | Drawn for seasonal cycle | Fully disbursed upfront (or fixed schedule) | Continuous draw, repay, and redraw up to limit |
| **Primary Repayment Source** | Conversion of current assets to cash | Projected operating cash flows (amortising) | Operational cash inflows |
| **Pre-Default Exposure Path** | Cyclical within annual window | Predictable deterministic decay | Volatile; spikes sharply under financial distress |

## Why Facility Structure Dictates Both EAD and LGD

Why does misclassifying a revolving line as a term loan cause severe errors in risk models? Think about what happens on the ground when a business runs into trouble.

For a **term loan**, the entire amount is already disbursed at inception, leaving zero undrawn commitment. As the borrower pays scheduled instalments, the bank's exposure decays deterministically along the contractual amortisation table. If distress strikes, the borrower cannot pull additional cash from the facility; the bank knows its exact exposure—remaining unpaid principal plus accrued interest—with near precision:

$$
\text{EAD}_{\text{term loan}} \approx \text{Outstanding Principal} + \text{Accrued Interest}
$$

For a **revolving credit facility**, the story flips completely. The total credit limit is split into a **drawn balance** (already funded) and an **undrawn commitment** (available room). During normal times, a borrower with a ₹20 crore limit might comfortably hover around ₹8 crore drawn. But suppose raw-material prices spike or export tariffs disrupt orders. Even a well-intentioned business owner will instinctively tap the remaining credit line to buy inputs, bridge delayed receivables, pay salaries, and keep operations alive hoping the business recovers. In the worst case—fraudulent or strategic default (or a stressed retail credit card holder)—the borrower rationally exhausts the entire remaining limit before defaulting. From the bank's perspective, distinguishing genuine temporary cash-flow mismatches from genuine distress in real time is notoriously difficult: freezing a healthy borrower's working capital line harms a good client, yet failing to act lets exposure surge right as default probability peaks.

Consequently, $\text{EAD}$ for a revolving line must combine the currently drawn balance with the expected fraction of the undrawn commitment that will be tapped prior to default, scaled by the **Credit Conversion Factor ($\text{CCF}$)**:

$$
\text{EAD}_{\text{revolving}} = \text{Drawn Amount} + \left(\text{Undrawn Commitment} \times \text{CCF}\right)
$$

Empirical default studies confirm that $\text{CCF}$ is anything but a static constant: under benign economic conditions, high-quality corporate borrowers may exhibit a $\text{CCF}$ near $0.25$, whereas during severe downturns or acute distress, $\text{CCF}$ across vulnerable sectors can surge toward $0.85$.

Crucially, this exposure spike does not stop at $\text{EAD}$—it directly spills over into **$\text{LGD}$**. Formally, $\text{LGD}$ represents the net percentage of exposure permanently lost after liquidating collateral and executing recoveries:

$$
\text{LGD} = \frac{\text{EAD} - \text{Net Recovery}}{\text{EAD}} = 1 - \text{Recovery Rate}
$$

In a term loan, the loan is typically secured by the fixed asset purchased with the proceeds, and as principal amortises, collateral coverage remains relatively stable or even improves. In a revolving facility, however, pre-default drawdowns drive $\text{EAD}$ rapidly upward against a largely fixed pool of underlying collateral. Higher exposure **dilutes collateral coverage**, directly inflating $\text{LGD}$. This creates a dangerous causal chain feeding directly into Basel III regulatory capital depletion:

1. Corporate financial distress triggers acute liquidity shortages.
2. On revolving lines, the borrower rapidly draws down undrawn commitments, spiking $\text{EAD}$ right before insolvency.
3. Expanded $\text{EAD}$ dilutes fixed collateral protection, pushing $\text{LGD}$ upward simultaneously.
4. Surging $\text{PD}$, $\text{EAD}$, and $\text{LGD}$ compound into severe unexpected losses that erode regulatory capital reserves.

> [!warning] Three Common Credit Risk Misconceptions
> 1. **Facility commitment does not equal exposure:** The sanctioned credit limit sets an upper bound, but true $\text{EAD}$ depends on both the current drawn balance and the calibrated $\text{CCF}$ applied to the undrawn portion.
> 2. **Revolving credits are not inherently riskier merely because they are flexible:** Their elevated risk stems from *behavioural drawdowns during distress* (and unmonitored evergreen rollovers), not flexibility in isolation.
> 3. **$\text{EAD}$ is not static:** Exposure evolves dynamically over time along amortisation schedules for term loans and liquidity-driven drawdown trajectories for revolving lines.

Let us solidify these structural distinctions with two concrete worked examples.

> [!example] Example: Classifying Credit Facilities by Type
> A manufacturing company approaches a bank for two distinct credit facilities:
> - **Facility A:** A $4\text{-year}$ loan to purchase specialised manufacturing machinery, to be repaid from the firm's projected operating cash flows.
> - **Facility B:** A flexible working capital line that the company can draw and repay repeatedly over the year as its inventory and receivables cycle turns over.
>
> Classify both facilities and explain why accurate classification is essential for risk modelling.

**Solution:**
Let us evaluate each request against our four structural criteria (maturity, purpose, disbursement, and repayment source).

Facility A carries an original maturity exceeding one year ($4$ years), finances a non-current fixed asset (machinery), and is structured for systematic amortising repayment out of projected operating cash flows. This unambiguously classifies Facility A as a **long-term loan (term loan)**. Because it is fully disbursed upfront with no ongoing undrawn room, its $\text{EAD}$ follows a deterministic amortisation path.

Facility B permits repeated drawing, repayment, and redrawing across a working capital cycle tied to fluctuating inventories and accounts receivable. This unambiguously classifies Facility B as a **revolving credit facility**. Because it carries both a drawn balance and an undrawn commitment that a distressed borrower can tap rapidly before insolvency, its $\text{EAD}$ requires behavioural or conversion-factor modelling rather than simple balance tracking. $\blacksquare$

> [!example] Example: Divergent EAD Behaviour and CCF Sensitivity Across Facility Types
> A bank extends two $\$5\text{ million}$ credit facilities to two different corporate borrowers entering financial distress:
> - **Borrower A** holds a fully disbursed term loan whose principal has amortised down to an outstanding balance of $\$4.2\text{ million}$.
> - **Borrower B** holds a $\$5\text{ million}$ revolving credit line with $\$2\text{ million}$ currently drawn and $\$3\text{ million}$ undrawn.
>
> 1. Compute $\text{EAD}$ for both borrowers assuming a calibrated $\text{CCF}$ of $0.65$ for Borrower B.
> 2. Evaluate the sensitivity of Borrower B's $\text{EAD}$ if accelerating distress drives $\text{CCF}$ up to $0.85$, versus if strict covenant monitoring suppresses $\text{CCF}$ down to $0.20$.

**Solution:**
Let us compare how the contractual structure dictates exposure under stress.

For **Borrower A (Term Loan)**, the full $\$5\text{ million}$ was disbursed at inception and no undrawn commitment exists. Absent early prepayment or missed accrued interest adjustments, exposure remains locked to the current amortised balance:

$$
\text{EAD}_A = \$4.20\text{ million}
$$

For **Borrower B (Revolving Credit)**, we combine the funded balance ($\$2\text{ million}$) with the expected drawdown from the $\$3\text{ million}$ undrawn line. At the baseline $\text{CCF} = 0.65$:

$$
\begin{aligned}
\text{EAD}_B &= \$2.0\text{M} + (\$3.0\text{M} \times 0.65) \\
&= \$2.0\text{M} + \$1.95\text{M} = \$3.95\text{ million}
\end{aligned}
$$

Now watch how sensitively Borrower B's risk profile reacts to changes in drawdown behaviour:

- **Accelerating distress ($\text{CCF} = 0.85$):**
  $$
  \text{EAD}_B = \$2.0\text{M} + (\$3.0\text{M} \times 0.85) = \$2.0\text{M} + \$2.55\text{M} = \$4.55\text{ million}
  $$
- **Strict covenant monitoring ($\text{CCF} = 0.20$):**
  $$
  \text{EAD}_B = \$2.0\text{M} + (\$3.0\text{M} \times 0.20) = \$2.0\text{M} + \$0.60\text{M} = \$2.60\text{ million}
  $$

Notice the striking reversal: even though Borrower B currently owes less than half of Borrower A's drawn balance ($\$2\text{ million}$ vs. $\$4.2\text{ million}$), an unchecked distress drawdown ($\text{CCF} = 0.85$) pushes Borrower B's true $\text{EAD}$ to $\$4.55\text{ million}$—*exceeding* Borrower A's term loan exposure! Conversely, proactive covenant controls slash that latent exposure down to $\$2.60\text{ million}$. This nearly $\$2\text{ million}$ swing on a single facility explains why accurate $\text{CCF}$ calibration is indispensable for capital adequacy. $\blacksquare$

## Applied AI and Machine Learning for Exposure Classification and Monitoring

Modern banking platforms treat credit facilities as dynamic operational structures rather than static ledger lines, deploying integrated AI/ML pipelines to automate classification and intervene early:

- **Natural Language Processing (NLP) for Document Parsing:** Using named entity recognition and semantic parsing, NLP engines scan unstructured credit agreements, term sheets, and legal documents to extract committed limits, facility tenures, evergreen renewal clauses, and collateral descriptions—automatically routing each exposure into the proper $\text{EAD}$ and $\text{LGD}$ modelling pipeline.
- **Transactional Anomaly Detection:** By establishing baseline monthly drawdown distributions for every borrower, anomaly detection algorithms spot abnormal utilisation surges (for instance, a revolving client's monthly draw jumping from $\$50{,}000$ to $\$200{,}000$) or flag term loans whose payment patterns start resembling distressed revolving behaviour, alerting credit officers months before formal default.
- **Dynamic Facility-Level $\text{CCF}$ Models:** Replacing static historical averages, supervised ML models ingest high-frequency features—drawdown velocity, covenant compliance headroom, deposit balance decay, and macro stress indicators—to update facility-specific $\text{CCF}$ and $\text{EAD}$ estimates in real time.
- **Proactive Mitigation Workflows:** When an early-warning anomaly fires, the system recalculates $\text{EAD}$ and capital charges automatically and prompts credit teams to restructure covenants, freeze undrawn lines, or demand additional collateral before insolvency materialises.

---

# 7.2 Key Drivers of EAD and LGD

In simplified loan-pricing models, it is tempting to estimate $\text{EAD}$ and $\text{LGD}$ once at origination and treat them as fixed constants. Why does that static view create such a dangerous illusion of certainty? Imagine a logistics firm with an $\$8\text{ million}$ balance on a $\$20\text{ million}$ credit line secured by a fleet of vehicles. When an economic downturn strikes, two things happen *at the exact same time*: the firm aggressively draws its remaining line to stay afloat (pushing actual exposure from $\$8\text{ million}$ toward $\$15\text{ million}$), while the resale value of its pledged fleet drops and workout timelines stretch (pushing recovery down from $65\%$ to $50\%$, and $\text{LGD}$ up from $35\%$ to $50\%$). When $\text{PD}$, $\text{EAD}$, and $\text{LGD}$ spike together, a static model predicting $\$3\text{ million}$ in expected loss can easily suffer $\$8\text{ million}$ in realised losses. To model credit risk rigorously, we must unpack the economic drivers moving $\text{EAD}$ and $\text{LGD}$ dynamically.

## Drivers of Exposure at Default (EAD)

### 1. Outstandings and Undrawn Commitments

A credit facility's total limit is partitioned into two components: **outstandings** (the funded balance already drawn, representing direct balance-sheet exposure) and **undrawn commitments** (promised credit room the borrower can access at will, representing contingent exposure). Because a firm facing liquidity distress has an acute incentive to tap available funds before the bank can react—a classic **moral hazard** dynamic—the likelihood of drawing additional cash approaches certainty as default nears.

### 2. The Loan Equivalency Factor (LEF)

Because the borrower holds the *right*, but not the *obligation*, to draw on its undrawn commitment, the fraction drawn before default must be treated as a **random (stochastic) variable**. Risk analysts capture this expected proportion through the **Loan Equivalency Factor ($\text{LEF}$)**.

> [!abstract] Definition: Loan Equivalency Factor (LEF) and Dynamic EAD
> The **Loan Equivalency Factor ($\text{LEF} \in [0, 1]$)** is the expected fraction of a facility's currently undrawn commitment that a borrower will draw down prior to default, modelled as a function of facility type, borrower creditworthiness just before default, and proximity to distress:
> $$
> \text{EAD} \approx \text{Outstandings} + \left(\text{LEF} \times \text{Undrawn Commitment}\right)
> $$

Empirically, $\text{LEF}$ varies widely across credit segments rather than sitting at a single rule of thumb. Investment-grade corporates with strong liquidity discipline often display low $\text{LEF}$ values around $10\%$; mid-market firms typically sit near $40\%$; and distressed high-yield borrowers or retail credit cards frequently exceed $80\%$.

### 3. Covenants, Embedded Options, and Information Asymmetry

Loan covenants act as **embedded options** for either the borrower or the lender—for example, a covenant permitting the bank to demand extra collateral or freeze undrawn commitments upon early signs of deterioration. However, a fundamental **information asymmetry** complicates enforcement: *the borrower almost always knows about its own impending distress before the bank does*. Even when a bank holds a contractual right to cancel an undrawn line, operational delays in receiving financial statements or executing line closures often allow the borrower to draw down the remaining commitment first. Conversely, if a bank monitors covenants tightly and exercises early-close rights promptly, it can effectively push $\text{LEF}$ toward zero before default occurs.

> [!example] Example: Applying the EAD Formula and Testing LEF Sensitivity
> A corporate client holds a $\$20\text{ million}$ revolving credit facility with a current outstanding balance of $\$8\text{ million}$. Based on the borrower's rating class and facility type, the bank's risk model assigns a Loan Equivalency Factor of $\text{LEF} = 0.40$.
> 1. Calculate the borrower's estimated $\text{EAD}$.
> 2. Determine the impact on $\text{EAD}$ if a credit downgrade increases the estimated $\text{LEF}$ to $0.60$.
> 3. Compare $\text{EAD}$ across $\text{LEF} \in \{0.20, 0.40, 0.60, 0.80\}$ to illustrate parameter sensitivity.

**Solution:**
First, we isolate the undrawn commitment by subtracting outstandings from the total facility limit:

$$
\text{Undrawn Commitment} = \$20\text{M} - \$8\text{M} = \$12\text{ million}
$$

1. **Baseline Estimate ($\text{LEF} = 0.40$):**
   $$
   \begin{aligned}
   \text{Expected Additional Drawdown} &= 0.40 \times \$12\text{M} = \$4.8\text{ million} \\
   \text{EAD} &= \$8.0\text{M} + \$4.8\text{M} = \$12.8\text{ million}
   \end{aligned}
   $$
   Notice that planned default exposure is $\$12.8\text{ million}$—$60\%$ higher than the current $\$8\text{ million}$ ledger balance.

2. **Post-Downgrade Estimate ($\text{LEF} = 0.60$):**
   $$
   \begin{aligned}
   \text{Expected Additional Drawdown} &= 0.60 \times \$12\text{M} = \$7.2\text{ million} \\
   \text{EAD} &= \$8.0\text{M} + \$7.2\text{M} = \$15.2\text{ million}
   \end{aligned}
   $$
   A $20$ percentage-point rise in $\text{LEF}$ adds $\$2.4\text{ million}$ directly to the bank's default exposure.

3. **Linear Sensitivity Across $\text{LEF}$:**
   Holding outstandings and the $\$12\text{ million}$ undrawn room constant, $\text{EAD}$ rises strictly linearly with $\text{LEF}$ (by $\$1.2\text{ million}$ for every $0.10$ increment in $\text{LEF}$):
   - At $\text{LEF} = 0.20$: $\text{EAD} = \$8.0\text{M} + 0.20(\$12\text{M}) = \$10.4\text{ million}$.
   - At $\text{LEF} = 0.40$: $\text{EAD} = \$12.8\text{ million}$.
   - At $\text{LEF} = 0.60$: $\text{EAD} = \$15.2\text{ million}$.
   - At $\text{LEF} = 0.80$: $\text{EAD} = \$8.0\text{M} + 0.80(\$12\text{M}) = \$17.6\text{ million}$.

   For facilities with large undrawn commitments, $\text{LEF}$ is therefore the single most sensitive parameter governing balance-sheet risk during credit events. $\blacksquare$

## Drivers of Loss Given Default (LGD)

Once exposure is established, $\text{LGD}$ measures the proportion of that exposure permanently lost after all recovery efforts conclude:

$$
\text{LGD} \approx 1 - \text{Recovery Rate}
$$

Rather than a static haircut, $\text{LGD}$ is properly understood as the **expected economic severity of loss**, governed by three interacting forces:

1. **Collateral Quality and Liquidity:**
   High-quality, liquid collateral (such as cash or prime real estate) anchors recovery, whereas specialised equipment or perishable inventory depreciates sharply in forced liquidation. Crucially, collateral values are **cyclical**: during a general economic downturn, property, inventory, and receivables lose market value right when defaults cluster, causing recovery rates and default rates to move in opposite directions.
2. **Seniority of the Claim:**
   A bank's legal priority in the borrower's capital structure determines who gets paid first out of the bankruptcy liquidation pool. (In statutory insolvencies, certain dues such as employee wages and government taxes may even precede general creditors.) First-lien **senior secured** loans backed by real estate can recover up to $\sim 80\%$ ($\text{LGD} \approx 20\%$), whereas **junior unsecured** claims sitting behind senior creditors may recover as little as $10\text{--}20\%$ ($\text{LGD} \approx 80\text{--}90\%$). Thus, two loans of identical size to the exact same borrower can carry drastically different $\text{LGD}$ values purely due to collateral and seniority.
3. **Direct and Indirect Costs of Recovery (Workout Frictions):**
   Recovery is neither free nor instantaneous. Banks incur **direct workout costs**—legal fees (especially prolonged corporate litigation), collection agency fees, auction expenses, and administrative overhead—and **financial (indirect) opportunity costs**, namely forgone interest income and time-value erosion over bankruptcy workouts that routinely span $2$ to $5$ years. As commercial bankers emphasize in practice, *certain cash recovered today is far more valuable than a slightly larger, uncertain recovery promised years later*, because immediate cash can be redeployed into earning assets while delayed collateral continues to deteriorate. Legal frameworks (such as insolvency and bankruptcy codes) directly affect both workout duration and legal costs.

> [!example] Example: Recovery Waterfall, Economic Downturn, and Seniority Disparity in LGD
> Evaluate the following three credit loss scenarios:
> 1. **Recovery Waterfall:** A $\$10\text{ million}$ exposure defaults. Liquidating pledged collateral yields $\$6.5\text{ million}$ in gross proceeds, while legal fees, auction expenses, and administrative workout overhead consume $\$0.5\text{ million}$. Compute net recovery, net loss, and effective $\text{LGD}$.
> 2. **Normal vs. Downturn Cycle:** A $\$10\text{ million}$ secured loan has an expected net recovery rate of $65\%$ in normal economic conditions. During a severe macroeconomic downturn, collateral illiquidity and court delays drop expected recovery by $15$ percentage points to $50\%$. Compare $\text{LGD}$ and expected loss across both regimes.
> 3. **Seniority Disparity Under Stress:** Under downturn conditions, compare a $\$5\text{ million}$ senior secured loan (expected recovery $70\%$) against an identical $\$5\text{ million}$ junior unsecured loan (expected recovery $10\%$).

**Solution:**
1. **Recovery Waterfall:**
   Subtracting direct workout expenses from gross liquidation proceeds gives the net economic recovery:
   $$
   \begin{aligned}
   \text{Net Recovery} &= \$6.5\text{M} - \$0.5\text{M} = \$6.0\text{ million} \\
   \text{Net Recovery Rate} &= \frac{\$6.0\text{M}}{\$10.0\text{M}} = 60\% \\
   \text{LGD} &= 1 - 0.60 = 0.40 \text{ (or } 40\% \text{)}, \quad \text{Net Loss} = \$4.0\text{ million}
   \end{aligned}
   $$
   Ignoring the $\$0.5\text{ million}$ workout cost would have understated $\text{LGD}$ at $35\%$ instead of the true $40\%$.

2. **Normal vs. Downturn Cycle:**
   - **Normal conditions ($65\%$ recovery):**
     $$
     \text{LGD}_{\text{normal}} = 1 - 0.65 = 35\%, \quad \text{Loss} = \$10\text{M} \times 0.35 = \$3.5\text{ million}
     $$
   - **Downturn conditions ($50\%$ recovery):**
     $$
     \text{LGD}_{\text{downturn}} = 1 - 0.50 = 50\%, \quad \text{Loss} = \$10\text{M} \times 0.50 = \$5.0\text{ million}
     $$
   Without any change in loan principal or $\text{PD}$, economic stress alone expands loss severity by $\$1.5\text{ million}$—a $\frac{1.5}{3.5} \approx 43\%$ jump in expected loss!

3. **Seniority Disparity Under Stress:**
   - **Senior secured ($\$5\text{M}$, $70\%$ recovery):** $\text{LGD} = 1 - 0.70 = 30\% \implies \text{Loss} = \$5\text{M} \times 0.30 = \$1.5\text{ million}$.
   - **Junior unsecured ($\$5\text{M}$, $10\%$ recovery):** $\text{LGD} = 1 - 0.10 = 90\% \implies \text{Loss} = \$5\text{M} \times 0.90 = \$4.5\text{ million}$.

   Holding loan size and economic conditions identical, junior priority suffers a **three-fold loss disparity** ($\$4.5\text{ million}$ vs. $\$1.5\text{ million}$). $\blacksquare$

## Practical Four-Step Dynamic Framework and AI/ML Applications

To move from static origination assumptions to resilient portfolio management, modern banks combine quantitative drivers with ML automation in a four-step loop:

1. **Dynamic $\text{LEF}$ Prediction:** Gradient boosting and classification models ingest dozens of borrower and facility features (such as debt-to-EBITDA ratios, credit rating trends, utilisation history, and macro indicators) to generate tailored, real-time $\text{LEF}$ estimates.
2. **Segmented Recovery & Cost Modelling:** Regression and gradient boosting models predict facility-level recovery rates from collateral type, valuation history, seniority, and macroeconomic conditions, while **text mining of historical workout case files** quantifies real financial and legal recovery costs.
3. **Automated Covenant Tracking:** NLP tools scan thousands of loan agreements at scale to extract financial covenants and early-close rights—scoring the legal strength of the bank's recovery charge across syndicated lenders and alerting officers immediately when quarterly metrics breach thresholds so undrawn lines can be frozen.
4. **Macroeconomic Stress Linkage:** Both $\text{EAD}$ and $\text{LGD}$ are explicitly linked to macroeconomic stress drivers so loan pricing spreads and capital buffers reflect tail-risk dynamics rather than benign-period averages.

---

# 7.3 LGD Modelling: Recovery Rates, Collateral, and Maturity Adjustments

Having established the core drivers of loss severity, let us dive deeper into the empirical regularities and regulatory mechanics of $\text{LGD}$ modelling—specifically how recovery rates behave across the corporate capital stack, how they co-move with the credit cycle, and why loan tenure requires an explicit **Basel II Maturity Adjustment** in capital calculations.

## Empirical Recovery Rates by Seniority and the Corporate Waterfall

How is recovery measured in practice? For a **traded corporate bond**, the recovery rate is conventionally benchmarked as the **market price at which the bond trades approximately $30$ days after default**, expressed as a percentage of face value. For bank loans, recovery is tracked through actual discounted workout cash flows net of recovery expenses (economic/workout $\text{LGD}$).

When a corporation becomes insolvent, its liquidated asset pool is distributed strictly down the **capital structure waterfall**—senior secured creditors collect first, followed by senior unsecured, subordinated, and junior subordinated claimants until the asset pool is exhausted. Historical empirical data on US corporate bond defaults reveals a sharp, nearly monotonic decline in recovery as a claim moves further down the capital stack:

| Bond Class (Seniority Tier) | Average Historical Recovery Rate | Implied Average $\text{LGD}$ ($1 - \text{RR}$) |
| :--- | :---: | :---: |
| **Senior Secured** | $52.2\%$ | $47.8\%$ |
| **Senior Unsecured** | $37.2\%$ | $62.8\%$ |
| **Senior Subordinated** | $31.0\%$ | $69.0\%$ |
| **Subordinated** | $31.4\%$ | $68.6\%$ |
| **Junior Subordinated** | $24.7\%$ | $75.3\%$ |

Notice the risk-return trade-off embedded in this table: because junior and subordinated bondholders face far higher loss severity upon default, they demand higher contractual interest rates (credit spreads) upfront compared to senior secured lenders.

> [!example] Example: Recovery Rate and LGD Across Debt Seniority Classes
> A bank holds three bonds issued by the same defaulted corporate borrower—a senior secured bond, a senior unsecured bond, and a subordinated bond—each with a face value of $\$10\text{ million}$ ($\$30\text{ million}$ total nominal exposure). Using historical US corporate bond average recovery rates, calculate the expected recovery, expected dollar loss, and $\text{LGD}$ for each tranche.

**Solution:**
Applying the empirical average recovery rate for each seniority tier to its $\$10\text{ million}$ face value:

- **Senior Secured Bond ($52.2\%$ recovery):**
  $$
  \text{Expected Recovery} = \$10\text{M} \times 0.522 = \$5.22\text{M}, \quad \text{LGD} = 1 - 0.522 = 47.8\%, \quad \text{Loss} = \$4.78\text{M}
  $$
- **Senior Unsecured Bond ($37.2\%$ recovery):**
  $$
  \text{Expected Recovery} = \$10\text{M} \times 0.372 = \$3.72\text{M}, \quad \text{LGD} = 1 - 0.372 = 62.8\%, \quad \text{Loss} = \$6.28\text{M}
  $$
- **Subordinated Bond ($31.4\%$ recovery):**
  $$
  \text{Expected Recovery} = \$10\text{M} \times 0.314 = \$3.14\text{M}, \quad \text{LGD} = 1 - 0.314 = 68.6\%, \quad \text{Loss} = \$6.86\text{M}
  $$

Across the $\$30\text{ million}$ combined exposure to the *exact same borrower and default event*, total expected recovery is only $\$12.08\text{ million}$ (leaving $\$17.92\text{ million}$ lost), with tranche-level $\text{LGD}$ ranging from $47.8\%$ to $68.6\%$ solely due to seniority in the liquidation waterfall. $\blacksquare$

## Cyclicality of Recovery Rates and Downturn LGD

One of the most important empirical findings in credit risk is that **recovery rates and default rates are significantly negatively correlated**. Why? During economic booms, cash is abundant, businesses want to expand and acquire distressed assets, and collateral sells quickly at strong prices—keeping recovery rates high and $\text{LGD}$ low. During recessions, however, credit freezes, buyers disappear, distressed inventory floods the market, and asset values collapse precisely when corporate defaults surge.

Empirical non-investment-grade bond data quantifies this "double whammy" vividly:
- In **benign economic expansions**, when the annual default rate hovers around **$1\%$**, recovery rates average roughly **$55\%$** ($\text{LGD} \approx 45\%$).
- In **severe economic recessions**, when the default rate jumps to around **$10\%$**, recovery rates plunge to roughly **$30\%$** ($\text{LGD} \approx 70\%$).

Bankers often fall into a pro-cyclical trap: becoming overly optimistic during booms (calibrating low $\text{LGD}$ from good-year averages) and overly pessimistic during busts. Because capital cushions are needed most in recessions—when defaults and loss severities peak together—regulators mandate **Downturn LGD** assumptions. In practice, banks maintain both a normal (through-the-cycle) recovery estimate and a stressed downturn recovery estimate anchored to the worst historical recovery experience for each asset class, ensuring capital reserves do not collapse during systemic crises.

> [!warning] Four Dangerous LGD Modelling Myths
> 1. **$\text{LGD}$ is not a constant:** It spikes during recessions due to negative correlation with default rates.
> 2. **Senior secured loans do not have $0\%$ $\text{LGD}$:** Liquidation haircuts, asset depreciation, and legal workout costs still generate average historical losses near $48\%$ on senior secured corporate bonds.
> 3. **Unsecured lending does not automatically imply $100\%$ $\text{LGD}$:** Bankruptcy estate recoveries on unsecured corporate debt historically average $20\text{--}40\%$.
> 4. **Maturity adjustments are not negligible:** As we will prove next, longer loan tenures can raise required capital by more than $50\%$ even when $\text{PD}$ and $\text{LGD}$ remain completely unchanged.

## The Basel II Maturity Adjustment (MA)

So far we have looked at one-year default losses. Now ask yourself a simple question: *holding $\text{PD}$, $\text{EAD}$, and $\text{LGD}$ completely identical, is a $5\text{-year}$ loan riskier than a $1\text{-year}$ loan?*

Absolutely! Over a longer maturity horizon, the bank faces **tenor (maturity) risk** from two sources: there is more time for an outright default to occur, and—crucially within a one-year valuation horizon—there is significant **credit migration risk**. Even if a borrower does not default this year, a downgrade from AAA to BBB slashes the mark-to-market value of a long-dated loan far more severely than a loan maturing in a few months, and drives future risk weights sharply upward.

Under the Basel II **Internal Ratings-Based (IRB)** framework, Risk-Weighted Assets ($\text{RWA}$) explicitly multiply unexpected credit loss by a **Maturity Adjustment ($\text{MA}$)** factor:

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

Let us unpack two crucial mathematical properties of this formula—both are exam favourites:

1. **Exact Baseline at $M = 1$ Year:**
   Plug $M = 1$ into the $\text{MA}$ formula:
   $$
   \text{MA}(M = 1) = \frac{1 + (1 - 2.5)b}{1 - 1.5b} = \frac{1 - 1.5b}{1 - 1.5b} = 1.0
   $$
   For a one-year exposure, $\text{MA} = 1.0$ and has no scaling effect. As $M$ increases beyond $1$ year, $\text{MA}$ rises linearly with $M$ (scaling required capital directly upward).
2. **Inverse Relationship Between $\text{PD}$ and $\text{MA}$ (The "10th Floor vs. 5th Floor" Analogy):**
   Look closely at $b = [0.11852 - 0.05478 \ln(\text{PD})]^2$. Because $\text{PD} \in (0, 1)$, $\ln(\text{PD})$ is negative, so $-0.05478 \ln(\text{PD})$ is *positive*. Therefore, a **lower $\text{PD}$ produces a larger $b$**, which in turn produces a **larger $\text{MA}$** for any given maturity $M > 1$! Why does a safer AAA borrower receive a *larger* maturity multiplier than a riskier BBB borrower? Think of credit quality as floors of a building where the ground floor is default: an AAA borrower stands on the $10\text{th}$ floor, while a BBB borrower stands on the $5\text{th}$ floor. Over a multi-year horizon, the AAA borrower has far more room to fall (suffer severe credit rating migration and mark-to-market loss) than a borrower already close to default. Hence, longer maturity creates proportionally greater migration risk for high-grade (low-$\text{PD}$) exposures.

> [!example] Example: Applying the Basel II Maturity Adjustment
> A bank holds a $\$100\text{ million}$ portfolio of loans to A-rated corporate borrowers with an estimated $\text{PD} = 0.1\%$ ($0.001$), an $\text{LGD} = 60\%$, and an average maturity of $M = 2.5\text{ years}$. Compute the maturity-sensitivity parameter $b$ and the Maturity Adjustment factor $\text{MA}$, and interpret the capital impact relative to a $1\text{-year}$ portfolio.

**Solution:**
We first compute $\ln(\text{PD})$ and substitute it into the $b$ formula:

$$
\begin{aligned}
\ln(0.001) &= -6.9078 \\
0.11852 - 0.05478 \times (-6.9078) &= 0.11852 + 0.37841 = 0.49693 \\
b &= (0.49693)^2 \approx 0.247
\end{aligned}
$$

Next, we substitute $M = 2.5$ and $b = 0.247$ into the $\text{MA}$ formula. Because $M = 2.5$, the numerator term $(M - 2.5) \times b$ vanishes cleanly:

$$
\begin{aligned}
\text{MA} &= \frac{1 + (2.5 - 2.5) \times 0.247}{1 - 1.5 \times 0.247} \\
&= \frac{1}{1 - 0.3705} = \frac{1}{0.6295} \approx 1.5886 \approx 1.59
\end{aligned}
$$

Since an otherwise identical $1\text{-year}$ exposure has $\text{MA} = 1.0$, extending the average maturity to $2.5$ years produces an approximately **$59\%$ uplift in required regulatory capital**, purely due to multi-year credit migration risk—even with zero change in $\text{PD}$, $\text{EAD}$, or $\text{LGD}$. $\blacksquare$

## Seven-Step Strategic Framework and AI/ML in Modern LGD Modelling

To replace static portfolio averages with accurate, cycle-aware estimates, financial institutions implement a structured seven-step $\text{LGD}$ workflow augmented by machine learning:

1. **Assign Baseline Recovery by Seniority:** Anchor initial recovery expectations using empirical seniority tables.
2. **Adjust for Collateral Quality and LTV:** Incorporate collateral liquidity, asset type, and current Loan-to-Value ($\text{LTV}$) ratios.
3. **Calibrate Downturn Stress:** Train models across full economic cycles to produce regulatory downturn $\text{LGD}$ estimates that rise appropriately under macro stress.
4. **Apply Basel Maturity Adjustments:** Compute $\text{MA}$ for all multi-year exposures using modelled $\text{PD}$ inputs.
5. **Incorporate Workout Costs and Duration:** Use **survival analysis** and ML workout-time models to predict time-to-recovery, directly feeding into the financial-cost and discounting components of economic $\text{LGD}$.
6. **Deploy Automated Collateral Monitoring:** Leverage automated valuation models (AVMs)—including online market-price forecasting for real estate or vehicles, and satellite or property-imagery analytics—to refresh collateral valuations and $\text{LTV}$s continuously between formal appraisals.
7. **Build Facility-Level ML Models with Stress Validation:** Deploy regression trees and gradient boosting models predicting facility-level recoveries across high-dimensional inputs, backed by rigorous stress testing.

---

# 7.4 EAD Modelling: Behavioural Models and Credit Conversion Factors

How do banks translate the intuition that *"distressed borrowers draw down revolving credit lines before default"* into hard numbers for pricing and regulatory capital? There are two parallel approaches—one grounded in the bank's own observed customer behaviour, and the other prescribed by banking supervisors for uniformity.

## Behavioural Modelling via the Loan Equivalency Factor (LEF)

Consider a commercial borrower with a ₹100 crore credit limit who has drawn ₹30 crore today, leaving ₹70 crore undrawn. Assuming exposure remains ₹30 crore implicitly assumes the borrower will never touch that remaining ₹70 crore—a deeply flawed assumption because firms rarely default overnight; they slide into distress gradually, tapping undrawn lines to pay suppliers and payroll during their downward spiral.

Because undrawn commitments represent genuine financial optionality exercised stochastically by the borrower, behavioural $\text{EAD}$ models estimate the **Loan Equivalency Factor ($\text{LEF}$)** directly from historical cohorts of defaulted borrowers.

> [!abstract] Definition: Empirical Formula for the Loan Equivalency Factor (LEF)
> Given a borrower's utilisation at an observation date prior to default ($a\%$) and its realised utilisation at the time of default ($b\%$), the **Loan Equivalency Factor ($\text{LEF}$)** measures the ratio of *incremental room used* to *remaining room originally available*:
> $$
> \text{LEF} = \frac{b\% - a\%}{100\% - a\%}
> $$

Let us inspect the intuition behind this ratio. The numerator $(b\% - a\%)$ captures how much additional percentage of the credit limit the borrower drew between observation and default, while the denominator $(100\% - a\%)$ measures the unutilised credit cushion available at observation. A borrower starting at low utilisation ($a\%$) who spikes to near-full utilisation ($b\%$) at default exhibits a very high $\text{LEF}$—capturing aggressive drawdown-before-distress behaviour. By segmenting historical defaults by facility type and pre-default credit rating, banks calibrate continuous, borrower-specific $\text{LEF}$ models.

> [!example] Example: Computing the Behavioural Loan Equivalency Factor
> A bank analyses historical records of borrowers who eventually defaulted on revolving credit facilities. For one borrower, utilisation at the periodic observation point was $a\% = 30\%$ of the credit limit, and utilisation at the time of default had climbed to $b\% = 90\%$. Calculate and interpret the borrower's $\text{LEF}$.

**Solution:**
Substituting $a\% = 30\%$ and $b\% = 90\%$ into the empirical $\text{LEF}$ formula:

$$
\begin{aligned}
\text{LEF} &= \frac{90\% - 30\%}{100\% - 30\%} \\
&= \frac{60\%}{70\%} \approx 0.857 \text{ (or } 85.7\% \text{)}
\end{aligned}
$$

This means the borrower consumed $85.7\%$ of its remaining available credit cushion between the observation date and formal default—a far cry from a naive assumption that exposure would remain at $30\%$. $\blacksquare$

## Regulatory Approach: Credit Conversion Factors (CCF)

Building granular behavioural $\text{LEF}$ models demands deep, clean historical default data that not every bank possesses. For standardised regulatory reporting and cross-bank comparability, supervisors establish a parallel concept: the **Credit Conversion Factor ($\text{CCF}$)**.

> [!abstract] Definition: Regulatory Credit Conversion Factor (CCF)
> A **Credit Conversion Factor ($\text{CCF}$)** is a supervisor-prescribed percentage assigned by facility type that converts off-balance-sheet items and undrawn credit commitments into an on-balance-sheet **credit equivalent** exposure:
> $$
> \text{Credit Equivalent (Undrawn)} = \text{CCF} \times \text{Undrawn Commitment}
> $$
> Total regulatory $\text{EAD}$ combines the funded balance with this credit equivalent, and Risk-Weighted Assets ($\text{RWA}$) are then calculated by multiplying total $\text{EAD}$ by the counterparty's assigned risk weight:
> $$
> \text{EAD} = \text{Drawn Balance} + \left(\text{CCF} \times \text{Undrawn Commitment}\right), \qquad \text{RWA} = \text{EAD} \times \text{Risk Weight}
> $$

Notice the practical trade-off between the two approaches:

| Feature | Behavioural Model ($\text{LEF}$) | Regulatory Table ($\text{CCF}$) |
| :--- | :--- | :--- |
| **Data Basis** | Bank's own historical utilisation & drawdown patterns near default | Fixed standardised percentages prescribed by regulators by facility type |
| **Granularity** | Varies continuously with borrower rating, credit quality, and facility behaviour | Uniform across all borrowers holding the same facility type |
| **Regulatory Scope** | Permitted under **Advanced IRB** (subject to supervisory approval and conservatism checks) | Mandatory under the **Standardised Approach** (and supervisory benchmark/floor under IRB) |
| **Key Trade-off** | Higher precision and risk sensitivity, but heavy data and validation requirements | Simple, comparable, and easy to audit, but ignores individual borrower dynamics |

> [!example] Example: Applying a Regulatory CCF to a Cash Credit Facility
> A bank extends a cash credit facility of ₹250 lakhs to a corporate client, of which ₹150 lakhs is currently drawn (which is also the average utilisation). Under applicable Basel regulations, the undrawn portion carries a regulatory $\text{CCF}$ of $20\%$. Calculate the credit equivalent of the undrawn commitment and the total credit equivalent exposure ($\text{EAD}$) to be risk-weighted.
> *(Note: The exact same mechanics apply to any cash credit limit—for instance, a ₹100 lakh facility with ₹60 lakhs drawn leaves ₹40 lakhs undrawn, yielding a $20\% \times \text{₹}40\text{ lakhs} = \text{₹}8\text{ lakhs}$ credit equivalent and ₹68 lakhs total exposure.)*

**Solution:**
Step 1: Determine the undrawn commitment:

$$
\text{Undrawn Commitment} = \text{₹}250\text{ lakhs} - \text{₹}150\text{ lakhs} = \text{₹}100\text{ lakhs}
$$

Step 2: Convert the undrawn portion to its on-balance-sheet credit equivalent using the $20\%$ regulatory $\text{CCF}$:

$$
\text{Credit Equivalent (Undrawn)} = 20\% \times \text{₹}100\text{ lakhs} = \text{₹}20\text{ lakhs}
$$

Step 3: Sum the fully drawn portion and the undrawn credit equivalent to obtain total $\text{EAD}$:

$$
\text{Total Credit Equivalent Exposure (EAD)} = \text{₹}150\text{ lakhs} + \text{₹}20\text{ lakhs} = \text{₹}170\text{ lakhs}
$$

This ₹170 lakhs total exposure is then multiplied by the borrower's rating-based risk weight to obtain $\text{RWA}$. $\blacksquare$

## Respecting Contractual Structure: Staged Disbursements

A subtle but costly mistake in $\text{EAD}$ modelling is blindly applying a $\text{CCF}$ to the *entire* unutilised portion of a sanctioned loan without checking whether the borrower actually has the unilateral legal right to draw it. Project finance term loans are routinely released in **contractual stages**, where each subsequent tranche requires fresh milestone verification and explicit bank approval before activation. Future locked stages are contingent options controlled by the bank, not active undrawn commitments—so they must **not** be risk-weighted.

> [!example] Example: CCF Application on Staged Project Loan Disbursements
> A bank sanctions a long-term project loan of ₹700 crores structured into three disbursement stages, each requiring explicit bank approval before activation. Currently, only Stage 1 is active with a limit of ₹150 crores, of which the borrower has drawn ₹50 crores. Stages 2 and 3 (totalling ₹550 crores) have not yet fallen due for disbursement. Assuming a $20\%$ $\text{CCF}$ applies to active undrawn commitments, calculate the correct $\text{EAD}$ and contrast it with the erroneous result obtained by applying $\text{CCF}$ to the full unutilised sanction.

**Solution:**
Because Stages 2 and 3 require explicit future bank approval and are not yet legally available for drawdown by the borrower, the bank controls those future outflows and does **not** risk-weight the ₹550 crores in Stages 2 and 3.

1. **Correct $\text{EAD}$ (Restricted to Active Stage 1):**
   $$
   \begin{aligned}
   \text{Active Undrawn Commitment (Stage 1)} &= \text{₹}150\text{ Cr} - \text{₹}50\text{ Cr} = \text{₹}100\text{ crores} \\
   \text{Credit Equivalent (Undrawn)} &= 20\% \times \text{₹}100\text{ Cr} = \text{₹}20\text{ crores} \\
   \text{Correct EAD} &= \text{₹}50\text{ Cr} + \text{₹}20\text{ Cr} = \text{₹}70\text{ crores}
   \end{aligned}
   $$
2. **Erroneous $\text{EAD}$ (Naive Full-Sanction Approach):**
   Mistakenly applying the $20\%$ $\text{CCF}$ to the entire ₹650 crores unutilised sanction ($\text{₹}700\text{ Cr} - \text{₹}50\text{ Cr}$) would yield a credit equivalent of $20\% \times \text{₹}650\text{ Cr} = \text{₹}130\text{ crores}$ and an inflated $\text{EAD}$ of $\text{₹}50\text{ Cr} + \text{₹}130\text{ Cr} = \text{₹}180\text{ crores}$—more than **double** the true exposure!

Respecting contractual disbursement gates prevents massive misallocation of regulatory capital. $\blacksquare$

## Machine Learning and NLP in Modern EAD Estimation

Modern risk engineering elevates $\text{EAD}$ modelling well beyond static tables:
- **Time-Series and Sequence Models:** Trained on multi-year account-level utilisation histories, ML models detect subtle month-on-month drawdown spikes that mirror the historical "drawdown before distress" signature, dynamically predicting facility-specific $\text{LEF}$s far more precisely than uniform CCF buckets.
- **NLP Contract Validation:** NLP parsers automatically inspect complex project-finance agreements to extract staged-disbursement clauses, ensuring conversion factors are applied strictly to contractually active tranches.
- **Explainability for Supervisory Approval:** Model validation teams pair ML $\text{EAD}$ models with explainability tools to prove to regulators that internal estimates remain conservative, logically grounded, and defensible relative to standardised $\text{CCF}$ benchmarks.

---

# 7.5 Issues: Data Quality, Model Uncertainty, and Regulatory Constraints

On paper, the expected loss equation looks effortlessly simple. If a loan has $\text{PD} = 2\%$, $\text{EAD} = \$100{,}000$, and $\text{LGD} = 40\%$, its baseline annual expected loss is simply $0.02 \times \$100{,}000 \times 0.40 = \$800$. In the real world, however, every single factor on the right-hand side is an uncertain estimate drawn from imperfect data, separated by a **temporal disconnect**: models are calibrated at loan origination using past credit cycles, yet losses materialise years later under unforeseen macroeconomic shocks.

Consider a stark real-world illustration: a bank calibrates its corporate $\text{LGD}$ model using five pristine, calm years of data from $2015$ to $2019$, arriving at a comfortable $30\%$ expected loss severity. When an unexpected macroeconomic shock hits in $2020$, defaults surge and collateral markets freeze, driving actual realised $\text{LGD}$ up to $55\%$—exposing a $25$ percentage-point prediction gap! Worse still, treating $\text{PD}$, $\text{EAD}$, and $\text{LGD}$ as statistically independent fails during crises because all three deteriorate simultaneously. Let us examine the four structural bottlenecks that constrain every credit risk modeller.

## 1. Data Quality Challenges and Proxy Bias

No statistical or deep learning model can rescue corrupted inputs. Each expected-loss parameter faces distinct data hazards:
- **$\text{PD}$ Data Sparsity:** Historical default estimation requires consistent legal/internal definitions of default and sufficient default observations—an acute challenge for **low-default portfolios** (such as sovereigns or top-tier large corporates) and severe **class imbalance** (defaults are rare relative to performing loans).
- **$\text{EAD}$ Tracking Gaps:** Capturing clean historical snapshots of outstandings, undrawn limits, limit revisions, and pre-default drawdown trajectories consistently across legacy banking systems is operationally difficult.
- **$\text{LGD}$ Workout Records:** Collateral revaluations and multi-year recovery cash flows are frequently logged manually across fragmented workout units, leading to missing, stale, or inconsistent records.

When analysts patch missing records with seemingly reasonable industry averages, **non-random missingness** can introduce massive systematic bias.

> [!example] Example: The Cost of Poor Data Quality and Proxy Substitution Bias
> A bank audits a portfolio of $500$ defaulted secured commercial loans to calibrate its $\text{LGD}$ model:
> - **$350$ loans ($70\%$)** have clean, complete collateral and recovery records, yielding a true average $\text{LGD}$ of $35\%$.
> - **$150$ loans ($30\%$)** have missing or inconsistent collateral records. Rather than remediating them manually, the bank substitutes a standard commercial real estate industry-average proxy of $30\%$ $\text{LGD}$.
>
> A subsequent forensic audit discovers that the missing-data segment is non-random—it consists mostly of smaller, single-purpose commercial properties in distressed secondary markets whose true liquidation $\text{LGD}$ is $50\%$. Quantify the bias introduced by proxy substitution.

**Solution:**
First, compute the portfolio average $\text{LGD}$ estimated by the flawed proxy-substituted model:

$$
\begin{aligned}
\text{Modelled Portfolio LGD} &= (0.70 \times 35\%) + (0.30 \times 30\%) \\
&= 24.5\% + 9.0\% = 33.5\%
\end{aligned}
$$

Next, compute the true portfolio average $\text{LGD}$ using the audited $50\%$ severity for the distressed missing-data segment:

$$
\begin{aligned}
\text{True Portfolio LGD} &= (0.70 \times 35\%) + (0.30 \times 50\%) \\
&= 24.5\% + 15.0\% = 39.5\%
\end{aligned}
$$

By replacing non-random missing records with a benign industry proxy, the bank **understated portfolio $\text{LGD}$ by $6.0$ full percentage points** ($39.5\%$ vs. $33.5\%$, or roughly $39\%$ vs. $33.5\%$), systematically under-provisioning expected loss and regulatory capital. This establishes a golden rule of credit risk engineering: **data quality is the binding constraint**—investing in data infrastructure, historical recovery audits, and automated extraction yields far higher risk reduction than deploying complex neural networks on biased inputs. $\blacksquare$

## 2. Model Uncertainty and Methodology Divergence

Even with spotless data, reasonable textbook-consistent models can produce sharply conflicting risk estimates.
- **$\text{PD}$ Model Uncertainty:** Two paradigms dominate $\text{PD}$ estimation: **empirical models** (discriminant analysis, logit/probit regressions, or historical credit-rating default tables producing stable, backward-looking **Through-the-Cycle, TTC** estimates) versus **market-based models** (inferring dynamic, forward-looking **Point-in-Time, PIT** probabilities from traded bond spreads, CDS spreads, or equity volatility). Moreover, mapping internal credit ratings to numerical probabilities—**calibration**—is itself a modelling choice laden with judgment.
- **$\text{EAD}$ and $\text{LGD}$ Uncertainty:** $\text{LEF}$ estimates carry wide estimation error for less common facility structures, while $\text{LGD}$ models calibrated primarily during calm years severely understate downturn severity due to the negative correlation between default and recovery rates.
- **Information Asymmetry and Operational Risk:** Because borrowers sense their own distress first and past drawdown behaviour may not repeat cleanly, pure statistical models must be complemented by **frontline branch and market intelligence** (monitoring sector-wide distress, demanding updated balance sheets and stock statements, and acting swiftly on covenant triggers).

> [!example] Example: Divergence Between Empirical (TTC) and Market-Based (PIT) PD Models
> A bank estimates $\text{PD}$ for a BB-rated corporate borrower, XYZ Inc., during a sudden credit market crisis:
> - Its **empirical rating-based model** assigns the historical through-the-cycle default rate for BB borrowers: $1.5\%$.
> - Simultaneously, market turmoil causes XYZ's $5\text{-year}$ bond credit spread to widen from $300\text{ bps}$ to $500\text{ bps}$, causing the bank's **market-based model** to imply a point-in-time $\text{PD}$ of $8.0\%$.
>
> Explain why the two models diverge by $6.5$ percentage points and how modern institutions resolve this model uncertainty.

**Solution:**
The $6.5$ percentage-point gap exposes the core structural trade-off between TTC and PIT approaches:

1. **Why the Empirical Model Lags:** Credit agency ratings adjust slowly; during rapid market stress, a backward-looking rating average remains anchored at $1.5\%$ until a formal downgrade occurs, potentially under-reacting to genuine deterioration.
2. **Why the Market-Based Model Overshoots:** A traded bond spread does not measure pure default probability alone—it also embeds a **liquidity risk premium** and general market volatility compensation. During liquidity squeezes, bond spreads blow out even if the issuer's fundamental default probability has barely moved, causing a naive market-based model to drastically overstate true $\text{PD}$ at $8.0\%$.
3. **Resolution via Multi-Modal Ensembles:** Rather than making a brittle binary choice, modern risk architectures deploy **ensemble frameworks** that combine both signals dynamically—placing higher weight on market-based signals for early-warning sensitivity during normal regimes, and shifting weight toward empirical TTC baselines during acute liquidity crises to produce a balanced estimate (e.g., $\sim 3.0\%$ in this scenario). $\blacksquare$

## 3. Regulatory Constraints Under Basel IRB and Business Trade-Offs

Even when a bank builds sophisticated internal models, banking regulators set strict legal boundaries on how those models may be used for capital adequacy under the Basel framework (and parallel Expected Credit Loss / ECL provisioning regimes):

| Parameter / Governance Requirement | Standardised Approach | Foundation IRB (F-IRB) | Advanced IRB (A-IRB) |
| :--- | :--- | :--- | :--- |
| **$\text{PD}$ (Probability of Default)** | External ratings / supervisory risk weights | **Bank internal estimate** (subject to regulatory floor) | **Bank internal estimate** (subject to regulatory floor) |
| **$\text{LGD}$ (Loss Given Default)** | Implicit in risk weights | **Supervisory fixed values** | **Bank internal estimate** (must reflect downturn LGD) |
| **$\text{EAD}$ / $\text{CCF}$** | **Supervisory $\text{CCF}$ table** | **Supervisory fixed values** | **Bank internal estimate** (behavioural / dynamic) |
| **Effective Maturity ($M$)** | Not separately modelled | **Supervisory fixed value** | **Bank internal estimate** |
| **Governance & Compliance Cost** | Low (rule-based) | Moderate (PD validation required) | High (mandatory supervisory approval, strict floors, continuous validation & backtesting) |

### Balancing Risk, Capital, and Competitive Pricing (RAROC Perspective)

In practice, how does a bank decide how deeply to invest in complex behavioural $\text{EAD}$ or recovery $\text{LGD}$ modelling for a given product? As emphasized in practical credit risk management, every modelling choice serves three linked business objectives—closely tied to **Risk-Adjusted Return on Capital (RAROC)**:

1. **Quantifying True Risk:** Understanding not just default likelihood ($\text{PD}$), but full post-default exposure, collateral recovery, and maturity migration risk.
2. **Sizing Protection (Capital Buffer):** Determining the regulatory or economic capital cushion needed to survive unexpected losses.
3. **Optimal Pricing Under Competition:** Deciding what interest rate to charge the borrower to earn adequate return on that capital. Because banks operate in competitive markets rather than monopolies, competition often caps the interest rate a bank can charge—forcing the bank to adjust either the risk it accepts or the capital it allocates.

Consequently, modelling depth scales with economic materiality and regulatory regime. For a fully secured **gold loan** with $60\text{--}70\%$ $\text{LTV}$, appreciating collateral, and near-zero regulatory risk weights, heavy behavioural modelling adds little value beyond competitive pricing. For large **corporate loans** or **housing loans** under Advanced IRB, however, precision in $\text{EAD}$, $\text{LGD}$, and $\text{MA}$ directly governs both regulatory compliance and profitability.

## 4. Explainable AI (XAI) and Continuous Model Governance

While machine learning models dramatically improve predictive accuracy for $\text{PD}$, $\text{EAD}$, and $\text{LGD}$, they introduce an inherent **accuracy vs. interpretability trade-off**. Under Advanced IRB, banks cannot deploy opaque "black boxes"—they must prove to supervisors that estimates are prudent, stable, and logically grounded. Modern model risk governance combines four automated pillars:

- **Pre-Model Data Quality Screening:** Automated anomaly detection flags stale, missing, or inconsistent collateral and facility records *before* they reach training pipelines.
- **Ensemble Uncertainty Quantification:** Combining statistical and ML model families reveals prediction dispersion and quantifies model uncertainty rather than hiding behind a single point estimate.
- **Explainable AI (Feature Attribution):** Methods such as **SHAP (SHapley Additive exPlanations)** decompose complex ML outputs into transparent, auditable feature contributions—proving to regulators that $\text{LGD}$ or $\text{EAD}$ predictions are driven by sound economic drivers (like seniority, collateral rank, and utilisation velocity) rather than spurious correlations.
- **Automated Backtesting and Drift Alerts:** Continuous monitoring pipelines compare predicted default rates and loss severities against realised outcomes. For instance, if a macroeconomic shift causes realised defaults to **breach upper control confidence bands for two consecutive quarters**, the pipeline fires an immediate **model drift alert**, triggering proactive recalibration well ahead of formal annual regulatory review cycles.

---

# 7.6 Applied Modelling Labs: EAD/LGD Simulation and Two-Model Validation

To bridge theory with hands-on quantitative risk practice, this module pairs two applied computational workflows: (1) a **live simulation** estimating empirical $\text{CCF}$ and comparing undiscounted versus time-value-adjusted **economic $\text{LGD}$**, and (2) an **experiential validation lab** benchmarking two competing $\text{PD}$ model families under population drift.

## Part 1: Simulating CCF Regression and Economic LGD

In the EAD/LGD simulation (`Live_EAD_LGD_Simulation1.ipynb`), we analyse two synthetic banking datasets: `revolving_facilities_ead.csv` ($1{,}200$ revolving credit facilities containing credit limits, pre-default drawn balances, pre-default utilisation ratios, drawn balances at default, and default indicators) and `defaulted_accounts_recovery_cashflows.csv` ($400$ defaulted accounts containing $\text{EAD}$, collateral value, total recoveries, workout costs, and months to final recovery).

### 1. Empirical CCF Estimation and Linear Regression

First, remember a critical methodological rule: **realised $\text{CCF}$ is computed strictly on facilities that actually defaulted** (`defaulted_flag == 1`), because non-defaulted accounts have no observed drawn-at-default balance. For each defaulted facility, pre-default undrawn room is $\text{Undrawn} = \text{Credit Limit} - \text{Drawn}_{\text{pre}}$, and realised $\text{CCF}$ is computed and clipped to $[0, 1]$:

$$
\text{CCF}_i = \operatorname{clip}\!\left(\frac{\text{Drawn}_{\text{default}, i} - \text{Drawn}_{\text{pre-default}, i}}{\text{Credit Limit}_i - \text{Drawn}_{\text{pre-default}, i}},\; 0,\; 1\right)
$$

Next, we test the common intuition that *"CCF rises with pre-default utilisation"* by splitting the defaulted cohort ($75\%$ train / $25\%$ test) and fitting a simple ordinary least squares linear regression predicting $\text{CCF}$ from `utilization_pre_default`.

**Simulation Findings and Analytical Interpretation:**
- Out of $1{,}200$ revolving facilities, **$130$ facilities defaulted**, with an empirical average $\text{CCF} = 0.141$ ($14.1\%$).
- The fitted linear regression yielded a positive slope of **$0.096$** and intercept of **$0.090$**—directionally confirming that higher pre-default utilisation is weakly associated with higher drawdown conversion—yet achieved a test-set **$R^2 = -0.102$**.
- **Why is test $R^2$ negative?** A negative out-of-sample $R^2$ proves that a straight line on pre-default utilisation alone predicts worse than simply guessing the test-set mean! While pre-default utilisation captures one facet of credit usage, borrower drawdown before default is noisy and heavily driven by omitted behavioural and structural signals: month-on-month drawdown velocity, credit rating migrations, sector stress, deposit-balance erosion, covenant restrictions, and facility tenure. Capturing $\text{CCF}$ accurately therefore requires richer multi-feature behavioural data and more flexible nonlinear or machine learning architectures.

### 2. Undiscounted vs. Economic (Discounted) LGD

Second, we evaluate how much accounting for the **time value of delayed recoveries** shifts portfolio $\text{LGD}$ across the $400$ defaulted accounts.

- **Undiscounted LGD** deducts direct workout costs from total cash recovered, ignoring how many months the bank waited to collect:
  $$
  \text{LGD}_{\text{undiscounted}, i} = \operatorname{clip}\!\left(1 - \frac{\text{Recovered}_{\text{total}, i} - \text{Workout Cost}_i}{\text{EAD}_i},\; 0,\; 1\right)
  $$
- **Economic (Discounted) LGD** discounts recovered cash flows back to the date of default using an annual discount rate $r$ (set to $r = 9\%$ in the simulation) and a single-payment timing proxy $t_i = \text{months\_to\_final\_recovery}_i$:
  $$
  \begin{aligned}
  \text{Recovered}_{\text{discounted}, i} &= \frac{\text{Recovered}_{\text{total}, i}}{(1 + r)^{t_i / 12}} \\
  \text{LGD}_{\text{economic}, i} &= \operatorname{clip}\!\left(1 - \frac{\text{Recovered}_{\text{discounted}, i} - \text{Workout Cost}_i}{\text{EAD}_i},\; 0,\; 1\right)
  \end{aligned}
  $$

**Simulation Findings and Analytical Interpretation:**
- Across the $400$ defaulted accounts, **average undiscounted $\text{LGD}$ was $0.768$ ($76.8\%$)**, whereas **average economic (discounted) $\text{LGD}$ rose to $0.794$ ($79.4\%$)**—an immediate **$2.6$ percentage-point upward shift** purely from discounting delayed recoveries at $9\%$.
- Mathematically, because $(1 + r)^{t_i/12} > 1$ for any positive recovery time $t_i > 0$ and $r > 0$, discounted recovery is strictly smaller than nominal recovery, ensuring $\text{LGD}_{\text{economic}} \ge \text{LGD}_{\text{undiscounted}}$.
- **Where is the gap widest?** Accounts with *slow, protracted workouts* (large $t_i$, such as contested corporate insolvencies) suffer exponentially steeper present-value erosion than fast-resolving liquidations. This demonstrates concretely why regulators require **economic (discounted) $\text{LGD}$** rather than naive undiscounted accounting recovery.

## Part 2: Comparative Model Validation — Logistic Regression vs. Random Forest

In the experiential learning lab (`Lab_ModelValidation_TwoModelComparison.ipynb`), we step into the shoes of a **Model Risk Management (MRM)** team deciding whether to certify a simple, interpretable **Logistic Regression** (`max_iter=1000`) or a more complex **Random Forest** (`n_estimators=300`, `max_depth=6`) trained on the same development population (`model_validation_dev_sample.csv`) and stress-evaluated on a later, **drifted current population** (`model_validation_current_sample.csv`). Both models score loans using eight features: `age`, `monthly_income`, `existing_loans`, `credit_utilization`, `delinquencies_24m`, `employment_years`, `loan_amount`, and `dti_ratio`.

A regulatory-grade validation battery evaluates both candidates simultaneously across **three independent pillars**:

### Pillar 1: Population Stability Index (PSI) — Input Drift Detection

Before blaming a model for performance decay, MRM checks whether the incoming borrower population still resembles the development sample on which the model was trained. For each feature, we partition the development distribution into $B = 10$ quantile bins (with outer boundaries extended to $-\infty$ and $+\infty$), compute the development bin proportions $p_{\text{dev}, j}$ and current bin proportions $p_{\text{cur}, j}$ (floored at $10^{-4}$ to prevent undefined logarithms), and calculate the **Population Stability Index ($\text{PSI}$)**:

> [!abstract] Definition: Population Stability Index (PSI)
> $$
> \text{PSI} = \sum_{j=1}^{B} \left(p_{\text{cur}, j} - p_{\text{dev}, j}\right) \ln\!\left(\frac{p_{\text{cur}, j}}{p_{\text{dev}, j}}\right)
> $$
> Standard banking governance thresholds classify input drift into three zones:
> - **$\text{PSI} < 0.10$ — STABLE:** Negligible distribution shift; population matches development baseline.
> - **$0.10 \le \text{PSI} < 0.25$ — WATCH:** Moderate shift requiring closer monitoring and root-cause investigation.
> - **$\text{PSI} \ge 0.25$ — SIGNIFICANT SHIFT:** Major distributional drift; model assumptions may no longer hold, warranting recalibration or redevelopment.

### Pillar 2: Discrimination Stability (ROC-AUC Decay)

Next, we measure each model's rank-ordering power—its ability to separate defaulters from non-defaulters—using the **Area Under the ROC Curve ($\text{AUC}$)** on both the development sample ($\text{AUC}_{\text{dev}}$) and the drifted current sample ($\text{AUC}_{\text{cur}}$):

$$
\Delta\text{AUC} = \text{AUC}_{\text{dev}} - \text{AUC}_{\text{cur}}
$$

Comparing $\Delta\text{AUC}$ across Logistic Regression and Random Forest diagnoses **generalisation vs. overfitting under drift**. A complex tree ensemble can achieve a higher in-sample $\text{AUC}_{\text{dev}}$ by learning sharp interactions among development features, yet suffer a steeper $\Delta\text{AUC}$ drop on the current sample if the exact features carrying high tree split importance are the ones flagged by $\text{PSI}$ as shifting.

### Pillar 3: Calibration Back-Testing (Exact Binomial Test)

Strong discrimination ($\text{AUC}$) alone is not enough for capital and Expected Loss calculations—a model can rank borrowers perfectly while still systematically under-predicting or over-predicting the *level* of default probability! To test calibration on the current sample of size $n$, we compute the portfolio's average predicted default probability $\bar{p} = \frac{1}{n}\sum_{i=1}^{n} \widehat{\text{PD}}_i$, count the total realised defaults $k = \sum_{i=1}^{n} y_i$, and execute a two-sided **exact binomial test** (`scipy.stats.binomtest(k, n, p=avg_pd)`):

$$
H_0: p_{\text{true}} = \bar{p} \quad \text{vs.} \quad H_1: p_{\text{true}} \neq \bar{p}
$$

- **$p\text{-value} > 0.05$:** The realised default count on the current sample is broadly consistent with the model's average predicted $\text{PD}$ (passes portfolio-level calibration back-test).
- **Very small $p\text{-value}$ ($\le 0.05$):** Strong statistical evidence of systematic **under-prediction** (dangerous under-provisioning of EL and capital) or **over-prediction** (uncompetitive loan pricing).

### Model Certification Trade-Offs and Production Sign-Off Gaps

Running this three-pillar battery side by side highlights two critical governance lessons for Model Risk Management:

1. **Calibration vs. Discrimination in Certification:** Suppose one model passes the binomial back-test while the other fails with a tiny $p$-value, even if the failing model still has a slightly higher $\text{AUC}$. For regulatory capital and $\text{EL}$ estimation, **miscalibration is often more dangerous than modest rank-order loss**: systematically under-predicting $\text{PD}$ directly understates expected losses and capital buffers, whereas a slightly lower-$\text{AUC}$ model that remains well-calibrated and stable under drift is far more defensible for interim recertification (while the higher-$\text{AUC}$ model may require recalibration rather than outright rejection).
2. **What Else MRM Needs Before Production Sign-Off:** Even a complete three-part battery (feature $\text{PSI}$, portfolio $\text{AUC}$, and portfolio-level binomial back-test) is necessary but not sufficient for full production certification. Before signing off, a bank's validation function typically also checks:
   - **Score-level $\text{PSI}$** (drift in predicted $\text{PD}$ outputs, not just raw inputs).
   - **Granular calibration** across individual rating grades or risk deciles (e.g., calibration plots, Hosmer-Lemeshow test, Brier score), since portfolio-level over- and under-predictions can cancel out in aggregate.
   - **Correlated defaults and macroeconomic stress testing** (the exact binomial test assumes independent defaults, which breaks down during systemic recessions).
   - **Explainability, fairness, and governance controls** (SHAP/coefficient sign checks confirming economic intuition, downturn/floor compliance, documentation, and automated ongoing drift-alert thresholds).

> [!summary] Week 7 Core Takeaways
> - **Facility Structure Drives Risk:** Term loans amortise predictably with stable collateral coverage, whereas revolving facilities carry volatile pre-default drawdown risk ($\text{LEF}$ / $\text{CCF}$) that simultaneously inflates $\text{EAD}$ and dilutes collateral coverage to elevate $\text{LGD}$.
> - **LGD Is Dynamic Economic Severity:** $\text{LGD} = 1 - \text{Recovery Rate}$ depends on claim seniority, collateral liquidity, workout costs, time-value discounting (**economic vs. undiscounted $\text{LGD}$**), and macroeconomic cycles (strong negative correlation between recovery and default rates requiring **Downturn LGD**).
> - **Maturity Multiplies Capital:** Longer-dated exposures face multi-year credit migration risk captured by the Basel II Maturity Adjustment $\text{MA}$, which equals $1.0$ at $M = 1$ year and scales required capital upward—most sharply for low-$\text{PD}$ borrowers.
> - **Data Quality & Governance Are Binding Constraints:** Non-random missing data and benign-period calibration severely bias $\text{EAD}$/$\text{LGD}$ models; robust deployment pairs clean data infrastructure with regulatory-compliant validation ($\text{PSI}$, $\text{AUC}$ stability, binomial back-testing) and explainable AI monitoring.

---

# Skeleton Index

## 7.1 Types of Exposures: Term Loans vs. Revolving Credit

**Expected Loss Decomposition & Role of EAD and LGD**
- State the Expected Loss equation and explain the distinct economic question answered by each component.
- Explain why $\text{EAD}$ must be established prior to interpreting $\text{LGD}$ in portfolio risk management.

**Fund-Based vs. Non-Fund-Based Lending**
- Define fund-based lending and non-fund-based lending, giving standard banking examples of each.
- Explain how non-fund-based exposures generate contingent liabilities and how they enter $\text{EAD}$ estimation.

**Classification of Fund-Based Facilities**
- List the four structural dimensions used by credit risk systems to classify fund-based facilities.
- Compare short-term loans, long-term (term) loans, and revolving credit facilities across maturity horizon, purpose, disbursement mechanism, repayment source, and pre-default exposure behaviour.
- Define an evergreen revolving facility and explain its distinct risk implications for a bank relative to standard facilities.

**Why Facility Structure Dictates EAD and LGD**
- Contrast how $\text{EAD}$ is modelled for a fully disbursed term loan versus a revolving credit facility.
- Explain the behavioural and operational reasons why revolving borrowers' exposures change as they approach distress, and why real-time intervention is challenging for banks.
- Trace the complete causal chain linking corporate liquidity distress on revolving facilities to $\text{EAD}$, collateral coverage, $\text{LGD}$, and regulatory capital reserves.
- Critique three common misconceptions regarding credit limits vs. exposure, revolving facility risk, and static $\text{EAD}$.

**Worked Examples**
- **Example (Classifying Credit Facilities by Type):** A manufacturing company approaches a bank for two facilities: (a) a $4\text{-year}$ loan to purchase specialised manufacturing machinery, to be repaid from projected operating cash flows, and (b) a flexible working capital line that the company can draw and repay repeatedly over the year as its inventory and receivables cycle turns over. Classify both facilities and explain why accurate classification matters for risk modelling.
- **Example (Divergent EAD Behaviour and CCF Sensitivity Across Facility Types):** A bank extends two $\$5\text{ million}$ credit facilities to two corporate borrowers entering financial distress. Borrower A holds a fully disbursed term loan amortised down to $\$4.2\text{ million}$. Borrower B holds a $\$5\text{ million}$ revolving credit line currently drawn at $\$2\text{ million}$ with $\$3\text{ million}$ undrawn. (1) Compute $\text{EAD}$ for both borrowers assuming a calibrated $\text{CCF}$ of $0.65$ for Borrower B. (2) Evaluate the sensitivity of Borrower B's $\text{EAD}$ if accelerating distress drives $\text{CCF}$ to $0.85$, versus if strict covenant monitoring suppresses $\text{CCF}$ to $0.20$.

**Applied AI and Machine Learning for Exposure Monitoring**
- Explain how NLP, transactional anomaly detection, dynamic $\text{CCF}$ models, and automated mitigation workflows are integrated to monitor exposures.

## 7.2 Key Drivers of EAD and LGD

**Limitations of Static Risk Modelling**
- Analyze why treating $\text{EAD}$ and $\text{LGD}$ as fixed origination constants breaks down during macroeconomic stress.

**Drivers of EAD**
- Distinguish between outstandings and undrawn commitments, explaining the moral hazard dynamic associated with undrawn credit lines.
- Define the Loan Equivalency Factor ($\text{LEF}$) and state the dynamic $\text{EAD}$ equation.
- Describe how $\text{LEF}$ varies across borrower credit quality and facility types.
- Explain how loan covenants act as embedded options and how information asymmetry affects a bank's ability to control pre-default drawdowns.

**Worked Example**
- **Example (Applying the EAD Formula and Testing LEF Sensitivity):** A corporate client holds a $\$20\text{ million}$ revolving credit facility with a current outstanding balance of $\$8\text{ million}$, and the bank's risk model assigns $\text{LEF} = 0.40$. (1) Calculate the estimated $\text{EAD}$. (2) Determine the change in $\text{EAD}$ if a credit downgrade raises $\text{LEF}$ to $0.60$. (3) Evaluate $\text{EAD}$ across $\text{LEF} \in \{0.20, 0.40, 0.60, 0.80\}$ to characterize parameter sensitivity.

**Drivers of LGD**
- Define $\text{LGD}$ as expected economic loss severity and state its relationship to the recovery rate.
- Analyze the three primary drivers of $\text{LGD}$: collateral quality/liquidity, claim seniority, and direct plus indirect costs of recovery.
- Explain why commercial bankers value immediate certain recovery over delayed, potentially larger recovery, and how legal frameworks affect workout friction.

**Worked Example**
- **Example (Recovery Waterfall, Economic Downturn, and Seniority Disparity in LGD):** (1) A $\$10\text{ million}$ exposure defaults; liquidating pledged collateral yields $\$6.5\text{ million}$ in gross proceeds, while legal, auction, and administrative workout expenses consume $\$0.5\text{ million}$. Compute net recovery, net loss, and effective $\text{LGD}$. (2) A $\$10\text{ million}$ secured loan has an expected net recovery rate of $65\%$ in normal economic conditions; during a severe downturn, expected recovery drops to $50\%$. Compare $\text{LGD}$ and expected loss across both regimes. (3) Under downturn conditions, compare loss severity on a $\$5\text{ million}$ senior secured loan ($70\%$ recovery) versus an identical $\$5\text{ million}$ junior unsecured loan ($10\%$ recovery).

**Practical Four-Step Framework and AI/ML Applications**
- Outline the four-step dynamic framework for managing $\text{EAD}$ and $\text{LGD}$ and specify the roles of gradient boosting, NLP covenant extraction, and workout text mining.

## 7.3 LGD Modelling: Recovery Rates, Collateral, and Maturity Adjustments

**Empirical Recovery Rates by Seniority**
- State how recovery rates are benchmarked for traded corporate bonds post-default.
- Describe how historical US corporate bond recovery rates vary across capital-structure seniority tiers and explain the corresponding risk-return pricing trade-off.

**Worked Example**
- **Example (Recovery Rate and LGD Across Debt Seniority Classes):** A bank holds three bonds issued by the same defaulted corporate borrower—a senior secured bond, a senior unsecured bond, and a subordinated bond—each with a face value of $\$10\text{ million}$. Using historical US corporate bond average recovery rates by seniority class, compute the expected recovery, expected dollar loss, and $\text{LGD}$ for each tranche.

**Cyclicality of Recovery Rates and Downturn LGD**
- Analyze the empirical relationship between default rates and recovery rates across economic expansions versus recessions.
- Explain why long-run average recovery assumptions are inadequate for capital planning and define the concept of Downturn $\text{LGD}$.
- Critique four common myths in $\text{LGD}$ modelling (constant $\text{LGD}$, secured loan losses, unsecured loan recoveries, and maturity impacts).

**The Basel II Maturity Adjustment (MA)**
- Explain why longer-dated exposures carry higher one-year credit risk even without immediate default (tenor risk and credit migration risk).
- State the Basel II IRB Risk-Weighted Assets ($\text{RWA}$) equation, the Maturity Adjustment ($\text{MA}$) formula, and the sensitivity parameter $b$ formula.
- Verify the value of $\text{MA}$ when effective maturity equals one year, and analyze how $\text{MA}$ responds to changes in maturity $M$ and probability of default $\text{PD}$ (providing economic intuition for the direction of sensitivity to $\text{PD}$).

**Worked Example**
- **Example (Applying the Basel II Maturity Adjustment):** A bank holds a $\$100\text{ million}$ portfolio of loans to A-rated corporate borrowers with $\text{PD} = 0.1\%$, $\text{LGD} = 60\%$, and an average maturity of $M = 2.5\text{ years}$. Calculate the maturity-sensitivity parameter $b$ and the Maturity Adjustment factor $\text{MA}$, and interpret the capital impact relative to an equivalent $1\text{-year}$ portfolio.

**Seven-Step Strategic LGD Framework and AI/ML**
- Outline the seven-step framework for implementing robust $\text{LGD}$ modelling, including the roles of survival analysis, automated collateral valuation models, and facility-level ML models.

## 7.4 EAD Modelling: Behavioural Models and Credit Conversion Factors

**Behavioural Modelling via LEF**
- Derive and interpret the empirical formula for the Loan Equivalency Factor ($\text{LEF}$) in terms of pre-default utilisation and utilisation at default.
- Explain why $\text{LEF}$ models are classified as behavioural models.

**Worked Example**
- **Example (Computing the Behavioural Loan Equivalency Factor):** In a historical default study of revolving credit facilities, a borrower's utilisation at observation was $30\%$ of its limit and climbed to $90\%$ of its limit at the time of default. Calculate and interpret the borrower's $\text{LEF}$.

**Regulatory Approach: Credit Conversion Factors (CCF)**
- Define the regulatory Credit Conversion Factor ($\text{CCF}$), state how it converts undrawn commitments into credit equivalents and $\text{RWA}$, and compare behavioural $\text{LEF}$ models against regulatory $\text{CCF}$ tables across data requirements, granularity, and Basel scope.

**Worked Example**
- **Example (Applying a Regulatory CCF to a Cash Credit Facility):** A bank extends a cash credit facility of ₹250 lakhs to a corporate borrower, of which ₹150 lakhs is currently drawn. Given a regulatory $\text{CCF}$ of $20\%$ for the undrawn portion, compute the credit equivalent of the undrawn commitment and the total credit equivalent exposure ($\text{EAD}$).

**Contractual Structure: Staged Disbursements**
- Explain how staged-disbursement project loans constrain the application of conversion factors.

**Worked Example**
- **Example (CCF Application on Staged Project Loan Disbursements):** A bank sanctions a long-term project loan of ₹700 crores to be disbursed in three stages, each requiring explicit bank approval prior to activation. Stage 1 has an active limit of ₹150 crores with ₹50 crores drawn, while Stages 2 and 3 (totalling ₹550 crores) have not yet fallen due. Assuming a $20\%$ $\text{CCF}$ applies to active undrawn commitments, calculate the correct $\text{EAD}$ and contrast it with the error of applying $\text{CCF}$ to the full unutilised sanction.

**ML and NLP in Modern EAD Modelling**
- Describe how time-series/sequence ML models, NLP contract parsers, and explainability tools are applied in modern $\text{EAD}$ modelling.

## 7.5 Issues: Data Quality, Model Uncertainty, and Regulatory Constraints

**Estimation Challenges and Temporal Disconnect**
- Explain why $\text{PD}$, $\text{EAD}$, and $\text{LGD}$ are difficult to estimate accurately in practice, highlighting the temporal disconnect between calibration and loss realisation and the danger of assuming parameter independence across the cycle.

**Data Quality Challenges and Proxy Bias**
- Identify the primary data quality bottlenecks affecting $\text{PD}$, $\text{EAD}$, and $\text{LGD}$ models (including low-default portfolios and class imbalance).
- Explain why statistical complexity cannot compensate for biased or missing data.

**Worked Example**
- **Example (The Cost of Poor Data Quality and Proxy Substitution Bias):** A bank reviews $500$ defaulted secured commercial loans to calibrate its $\text{LGD}$ model. Of these, $350$ loans ($70\%$) have clean records with a true average $\text{LGD}$ of $35\%$, while $150$ loans ($30\%$) lack collateral valuations and are imputed using an industry-average proxy of $30\%$ $\text{LGD}$. A forensic audit reveals that the missing-data segment consists predominantly of single-purpose commercial properties in distressed secondary markets with a true $\text{LGD}$ of $50\%$. Calculate the modelled portfolio $\text{LGD}$, the true portfolio $\text{LGD}$, and the resulting estimation bias.

**Model Uncertainty and Methodology Divergence**
- Compare empirical (through-the-cycle) versus market-based (point-in-time) $\text{PD}$ estimation approaches and explain the role of rating calibration.
- Explain why frontline market intelligence and sector-level monitoring remain necessary alongside quantitative models.

**Worked Example**
- **Example (Divergence Between Empirical and Market-Based PD Models):** For a BB-rated corporate borrower (XYZ Inc.) during a market crisis, an empirical rating-based model assigns a historical through-the-cycle $\text{PD}$ of $1.5\%$. Simultaneously, XYZ's $5\text{-year}$ bond spread widens from $300\text{ bps}$ to $500\text{ bps}$, causing a market-based model to imply a point-in-time $\text{PD}$ of $8.0\%$. Explain the drivers behind this divergence and describe how modern ensemble frameworks reconcile the two estimates.

**Regulatory Constraints and Business Trade-Offs**
- Compare the Standardised Approach, Foundation IRB, and Advanced IRB with respect to who supplies $\text{PD}$, $\text{LGD}$, $\text{EAD}$, and maturity $M$, along with regulatory floors and compliance obligations.
- Analyze how banks balance true risk measurement, capital buffers, and competitive loan pricing (RAROC perspective) when deciding the depth of risk modelling across different loan products.

**Explainable AI and Model Governance**
- Describe the four automated pillars of modern ML credit risk governance (pre-model anomaly screening, ensemble uncertainty quantification, feature attribution/explainability, and continuous backtesting with drift alerts).

## 7.6 Applied Modelling Labs: EAD/LGD Simulation and Two-Model Validation

**Part 1: Simulating CCF Regression and Economic LGD**
- State the empirical formula for realised facility-level $\text{CCF}$ and explain why it must be estimated strictly on the defaulted sub-cohort.
- Interpret the methodological implications of observing low or negative out-of-sample $R^2$ when regressing $\text{CCF}$ solely on pre-default utilisation, and identify additional predictive features needed to improve fit.
- State the formulas for undiscounted $\text{LGD}$ and economic (discounted) $\text{LGD}$ accounting for workout costs and time to recovery.
- Analyze how discounting delayed recoveries affects average $\text{LGD}$ relative to undiscounted $\text{LGD}$, and explain which accounts exhibit the largest gap between the two measures.

**Part 2: Comparative Model Validation Pipeline (Logistic Regression vs. Random Forest)**
- Define the Population Stability Index ($\text{PSI}$), state its formula, and describe the governance decision zones used to classify feature drift.
- Explain how comparing development versus current-sample ROC-AUC diagnoses generalisation and overfitting across competing model families under input drift.
- State the setup and hypothesis test for portfolio-level $\text{PD}$ calibration back-testing using an exact binomial test, and interpret passing versus failing outcomes.
- Evaluate the Model Risk Management trade-off between discrimination and calibration when deciding which of two candidate models to recertify, and identify additional validation checks required prior to full production sign-off.
