# 6.1 Foundations of Probability of Default (PD) Estimation

In Week 5, we surveyed the credit risk landscape from a high altitude—comparing broad modelling philosophies, tracking how borrowers drift across rating grades in credit migration models, reading default clues out of stock options (Merton's structural model) and credit default swaps (CDS), and designing origination scorecards with behavioural lift and profit-optimal cut-offs. This week, we climb down into the engine room and inspect the single most sensitive number inside every bank's credit loss engine: the **Probability of Default ($PD$)**. Over the course of this note, our story follows a natural quantitative progression: we begin with the banking mechanics, definitions, and discrete bucket estimates of $PD$ (Section 6.1), advance to smooth parametric statistical and Bayesian models (Section 6.2), investigate when non-linear machine learning architectures survive real-world banking regulation and governance (Section 6.3), and finally put all five model families side by side on realistic retail and credit-bureau datasets (Section 6.4).

## Definition and Strategic Role of PD in Credit Risk

Imagine you are a senior risk officer at a commercial bank that has just agreed to lend $\$1{,}000{,}000$ to a corporate borrower—or perhaps you oversee a portfolio of loans to shipping and trucking firms when a sudden maritime port strike stalls dozens of those borrowers overnight. Wait: notice the term **default** before going any further. Unlike in software engineering, where *default* means a preset factory option, in banking and finance a **default** occurs when a borrower legally fails to honor their scheduled debt obligations—most commonly by missing contractual payments of **principal** (the original borrowed sum) or **interest** (the fee charged for borrowing it), formalized in commercial banking once an overdue balance crosses a regulatory trigger such as $90$ days past due. Before the ink dries on a new loan contract, or the instant a systemic shock hits, one central question governs the bank's survival: *how much money should we expect to lose?* Answering that question quantitatively begins with defining the **Probability of Default**.

> [!abstract] Definition: Probability of Default (PD)
> **Probability of Default ($PD$)** is the likelihood that a borrower will fail to meet their debt obligations within a specified time horizon, conventionally expressed as a percentage over a **one-year ($12$-month) period**.

Why do commercial banks around the world standardize around a $12$-month horizon instead of, say, seven months or four years? First, a one-year window lines up directly with annual financial reporting, budgeting, and tax cycles, making it easy to compare projected credit losses against annual revenue and profits. Second, a uniform horizon gives risk managers an apples-to-apples yardstick for comparing vastly different credit products—a $3$-year personal loan, a $10$-year factory loan, and a $25$-year mortgage can all be placed on the exact same one-year risk ladder.

Equally important, $PD$ differs in character from the other ingredients of a credit loss. Those other ingredients are heavily anchored by legal contract features and pledged physical assets, whereas $PD$ directly reflects the borrower's ever-changing financial health, earnings stability, and willingness to pay. As a result, $PD$ is the single most volatile, sensitive, and challenging credit risk parameter to estimate.

To see precisely how $PD$ flows into a bank's balance sheet and everyday decisions, we plug it into the foundational expected credit loss equation (first encountered in our big-picture overview, and now our core anchor for Weeks 6 and 7):

> [!abstract] Definition: Expected Loss (EL)
> **Expected Loss ($EL$)** is the mathematical average credit loss a lender expects to incur over a given time horizon, computed as the product of three risk drivers:
> $$
> EL = PD \times EAD \times LGD
> $$
> where:
> - $PD$ is the **Probability of Default** (the chance that default occurs within the horizon, expressed as a decimal in calculations),
> - $EAD$ is the **Exposure at Default** (the total dollar or rupee amount the borrower still owes at the moment default occurs), and
> - $LGD = 1 - R$ is the **Loss Given Default** (the proportion of the exposure that the lender permanently fails to recover, with $R$ denoting the **recovery rate**—the fraction successfully salvaged through collateral liquidation or bankruptcy proceedings).

Read that equation from left to right and it breaks credit risk into three crisp everyday questions: *how often* will default strike ($PD$), *how much* money is on the line when it strikes ($EAD$), and *how badly* does it hurt after recovery ($LGD$)? The recovery rate $R$ exists because a default rarely wipes out $100\%$ of a loan. If a borrower has pledged **collateral**—a valuable asset such as a house, vehicle, or factory that the lender has the legal right to seize and sell (a process called **liquidation**) upon default—the sale proceeds offset part of the unpaid debt. Even on an unsecured corporate loan with no specific pledged asset, **bankruptcy proceedings** (a court-supervised process that sells or restructures a failing firm and distributes whatever remains among its creditors) typically return some cents on the dollar. Whatever fraction *cannot* be recovered is $LGD = 1 - R$. (In this note we treat $EAD$ and $LGD$ as known so we can master $PD$; in Week 7 we open the hood and model $EAD$ and $LGD$ themselves.)

Notice the mathematical structure of $EL$: as an expectation, it scales **linearly** in each of the three inputs. When $EAD$ and $LGD$ are relatively pinned down by loan documentation and collateral cushions—which is typical in standardized loans—even a single-percentage-point error in $PD$ shifts $EL$ proportionally and ripples straight through three core banking functions:

1. **Risk-Based Pricing and Market Competitiveness:** Think of a bank as a business that rents out money. When setting the interest rate on a loan, it must cover its **cost of funds** (the interest it pays depositors or bond investors to obtain that cash), its **operational expenses** (staff, branches, technology, and underwriting checks), a target profit margin, and the loan's **expected loss** ($EL$) treated as an ordinary, anticipated cost of doing business. As a quick intuition check, if you lend $\$100$ for one year at a $5\%$ funding-plus-operating cost and estimate $EL = \$2$ ($2\%$ of the loan), you must charge *at least* $7\%$ just to break even on average. If your $PD$ model is overly conservative and falsely inflates $EL$ to $\$5$, you quote $10\%$, overprice good borrowers, and watch your safest customers walk across the street to sharper competitors. If your $PD$ model is overly optimistic and quotes $5.5\%$, you underprice risky borrowers, attract an avalanche of weak applicants who find your bargain rate irresistible, pack your loan book with toxic risk, and bleed uncompensated losses.
2. **Expected Credit Loss (ECL) Provisioning:** A bank does not wait for a customer to vanish before acknowledging likely credit losses in its accounts. Instead, it sets aside **loss provisions** (also called allowances or reserves)—an accounting charge deducted from today's profits and parked in a loss buffer on the balance sheet so that normal, average future defaults are already paid for before they happen. Modern accounting frameworks such as **IFRS 9** (the International Financial Reporting Standard governing financial instruments) enforce *forward-looking* **Expected Credit Loss (ECL)** provisioning, meaning banks plug live $PD$ estimates directly into their financial statements every reporting period rather than waiting passively for overdue bills to pile up.
3. **Regulatory Capital Planning:** Whereas loan-loss provisions absorb *expected* (average) losses, what stops a bank from collapsing during a once-in-a-generation recession when actual losses blow far past the average? The answer is **regulatory capital**—the bank's own loss-absorbing funding cushion (primarily shareholders' equity, which does *not* have to be repaid like customer deposits). Under the international **Basel** framework—the global rulebook setting minimum bank safety standards—banks using the **Internal Ratings-Based (IRB)** approaches are allowed to estimate their own $PD$ parameters (rather than relying solely on blunt, regulator-prescribed risk tables) to compute how much capital reserve they must lock up. In return for that flexibility, regulators require IRB banks to validate and backtest their $PD$ models regularly and prove compliance with strict supervisory minimum standards.

Let us make the Expected Loss formula—and its striking linear sensitivity to $PD$—concrete with our first worked example.

> [!example] Example: Single-Loan Expected Loss and PD Sensitivity
> A commercial bank originates a corporate mortgage with an exposure at default ($EAD$) of $\$1{,}000{,}000$. The risk department estimates the borrower's annual probability of default ($PD$) at $2\%$. If the borrower defaults, the bank expects to recover $55\%$ of the outstanding balance.
> 1. Calculate the expected loss ($EL$) on this loan.
> 2. Determine how the expected loss changes if a recession raises $PD$ to $3\%$, or if improved credit conditions lower $PD$ to $1\%$.

**Solution:**
First, we convert the expected recovery rate $R = 55\%$ into the Loss Given Default—the unrecovered share the bank actually loses if the borrower defaults and the mortgaged property must be sold:

$$
LGD = 1 - R = 1 - 0.55 = 0.45 \quad (45\%)
$$

Next, we express $PD = 2\%$ as the decimal $0.02$ and multiply $PD$, $EAD = \$1{,}000{,}000$, and $LGD = 0.45$ in the Expected Loss formula:

$$
\begin{aligned}
EL &= PD \times EAD \times LGD \\
   &= 0.02 \times \$1{,}000{,}000 \times 0.45 \\
   &= \$20{,}000 \times 0.45 \\
   &= \$9{,}000
\end{aligned}
$$

Pause for a second and interpret what $\$9{,}000$ actually means. In reality, you will *never* observe a $\$9{,}000$ loss on this single corporate mortgage! Either the borrower repays in full (producing a $\$0$ loss, with probability $98\%$), or the borrower defaults and leaves the bank nursing a loss near $\$1{,}000{,}000 \times 0.45 = \$450{,}000$ (with probability $2\%$). The $\$9{,}000$ figure is a *statistical expectation*: if the bank originated thousands of identical mortgages, the realized average loss per loan would converge to $\$9{,}000$, which is precisely why pricing and loss provisioning charge $\$9{,}000$ per loan on average.

Now keep $EAD$ and $LGD$ fixed and watch how sharply $EL$ reacts when the macroeconomy shifts $PD$ by just one percentage point up or down:

$$
\begin{aligned}
EL_{\text{recession}} &= 0.03 \times \$1{,}000{,}000 \times 0.45 = \$13{,}500 \\
EL_{\text{improved}}  &= 0.01 \times \$1{,}000{,}000 \times 0.45 = \$4{,}500
\end{aligned}
$$

Going from $2\%$ to $3\%$ (a seemingly tiny one-percentage-point nudge!) jumps the required expected loss reserve by $\$4{,}500$—a full **$50\%$ relative increase**—while improving from $2\%$ to $1\%$ cuts it by $50\%$. That proportionality explains why even small $PD$ estimation biases rapidly translate into millions of dollars of mispriced loans or deficient reserves. $\blacksquare$

Of course, banks do not manage one loan at a time; they oversee **portfolios** containing thousands of exposures sorted into risk tiers (from safest to riskiest). When aggregating up to the executive dashboard, two quantities matter immediately: the **total portfolio expected loss** (simply the sum of tier-level expected losses, thanks to the linearity of mathematical expectation) and the **exposure-weighted average $PD$**, which weights each tier's $PD$ by its fraction of total money lent so that large loan groups dominate small ones appropriately. Notice that the next example quotes exposures in **lakhs**, a standard South Asian numbering unit where $1\text{ lakh} = 100{,}000$ (so $5\text{ lakh} = 500{,}000$).

> [!example] Example: Multi-Tier Portfolio Expected Loss and Risk Concentration
> A bank manages a portfolio of $1{,}000$ small business loans, each with an exposure at default ($EAD$) of $500{,}000$ ($5\text{ lakh}$) and a loss given default ($LGD$) of $50\%$. Based on financial strength, the portfolio is segmented into three risk tiers:
> - **Tier A:** $300$ borrowers with $PD = 0.5\%$
> - **Tier B:** $500$ borrowers with $PD = 2.0\%$
> - **Tier C:** $200$ borrowers with $PD = 5.0\%$
>
> Compute the expected loss for each tier, the total portfolio expected loss, Tier C's share of total expected loss, and the portfolio exposure-weighted average $PD$.

**Solution:**
Every loan shares the same exposure of $500{,}000$ and the same $LGD$ of $50\%$, so each individual borrower who defaults inflicts a loss severity of $EAD \times LGD = 500{,}000 \times 0.50 = 250{,}000$. Multiplying each tier's borrower count ($N_i$) by its tier $PD_i$ gives the expected number of defaults in that tier, and multiplying by $250{,}000$ yields the tier's expected loss:

$$
\begin{aligned}
EL_A &= 300 \times 0.005 \times 250{,}000 = 1.5 \times 250{,}000 = 375{,}000 \\
EL_B &= 500 \times 0.020 \times 250{,}000 = 10.0 \times 250{,}000 = 2{,}500{,}000 \\
EL_C &= 200 \times 0.050 \times 250{,}000 = 10.0 \times 250{,}000 = 2{,}500{,}000
\end{aligned}
$$

By linearity of expectation, we add the three tiers to obtain the total portfolio expected loss:

$$
EL_{\text{total}} = 375{,}000 + 2{,}500{,}000 + 2{,}500{,}000 = 5{,}375{,}000
$$

Now look at how heavily losses concentrate in the tail of the portfolio: Tier C contains only $200 / 1{,}000 = 20\%$ of the borrowers, yet it generates

$$
\frac{EL_C}{EL_{\text{total}}} = \frac{2{,}500{,}000}{5{,}375{,}000} \approx 0.4651 = 46.5\% \quad (\text{nearly } 47\%)
$$

of the entire portfolio's expected loss—matching Tier B ($500$ borrowers!) dollar for dollar, and dwarfing Tier A nearly sevenfold. Finally, because all $1{,}000$ loans have the exact same exposure ($500{,}000$), each tier's share of total exposure equals its share of total borrowers. Weighting accordingly (where the numerator $1.5 + 10.0 + 10.0 = 21.5$ is simply the total expected count of defaults across the portfolio):

$$
\begin{aligned}
\overline{PD}_{\text{portfolio}} &= \frac{300(0.5\%) + 500(2.0\%) + 200(5.0\%)}{1{,}000} \\
&= \frac{1.5 + 10.0 + 10.0}{1{,}000} = \frac{21.5}{1{,}000} = 0.0215 = 2.15\%
\end{aligned}
$$

(Notice a neat sanity check: $0.0215 \times (1{,}000 \times 500{,}000) \times 0.50 = 5{,}375{,}000$, matching $EL_{\text{total}}$ exactly.) Senior management can monitor $2.15\%$ as a crisp portfolio-level headline gauge while focusing active underwriting and monitoring controls tightly on Tier C, where nearly half the expected damage lives. $\blacksquare$

### Point-in-Time (PIT) vs. Through-the-Cycle (TTC) PD

In the single-loan example above, we watched a recession nudge $PD$ from $2\%$ to $3\%$. That immediately raises a deep modelling question: *should a bank's estimated $PD$ reflect today's economic weather, or the long-run multi-year climate?* Rather than forcing one metric to do two conflicting jobs, banks deliberately maintain two distinct $PD$ estimation lenses that differ in how strongly they react to the **business cycle** (the economy's recurring swings between expansions/booms and contractions/recessions).

A **Point-in-Time (PIT) $PD$** conditions on *both* the borrower's individual health and *current* macroeconomic conditions (such as today's unemployment rate and GDP growth). Because recessions hurt revenues and jobs across the board, PIT $PD$ rises sharply during downturns and drops during booms. A **Through-the-Cycle (TTC) $PD$**, by contrast, filters out temporary cyclical ups and downs to ask how likely the borrower is to default *on average across a full economic cycle*. As a quick intuition check, suppose a financially disciplined hotel chain suffers falling bookings during a brief economy-wide recession: its PIT $PD$ jumps because cash flows are tight *this year*, while its TTC $PD$ barely moves because travelers return once the cycle recovers. By contrast, if a DVD-rental chain loses customers permanently to online streaming, its core business model is structurally broken—so *both* its PIT and TTC $PD$ surge.

| Dimension | Point-in-Time (PIT) PD | Through-the-Cycle (TTC) PD |
| :--- | :--- | :--- |
| **Intuitive Analogy** | **Weather forecast** | **Climate average** |
| **Economic Sensitivity** | Incorporates current macroeconomic conditions (unemployment, GDP growth) and current borrower health | Smooths out short-term macroeconomic expansions and recessions |
| **Behavior Over Time** | Highly cyclical and volatile; spikes in downturns and drops in booms | Stable and slow-moving; shifts only when structural changes occur in the borrower's business model |
| **Primary Applications** | Loan pricing, real-time credit approval decisions, and forward-looking provisioning | Regulatory capital computation and long-term capital planning under Basel frameworks |

Why do banking regulators strongly prefer TTC $PD$ over PIT $PD$ when computing mandatory regulatory capital reserves? Trace the feedback loop—often called *procyclicality*—if capital rules were wired directly to volatile PIT estimates. The moment a recession hits, PIT $PD$s jump across every bank simultaneously. Regulatory capital requirements would instantly spike, forcing banks to hoard equity right when raising new equity in panicking stock markets is almost impossible. The only fast way left to satisfy capital ratios would be to slash new lending and recall credit lines—starving otherwise healthy firms of cash, triggering even more defaults, pushing PIT $PD$s higher still, and turning a mild downturn into a severe credit crunch. Maintaining *both* lenses solves the dilemma: PIT $PD$ lets banks price and provision honestly for today's risk (for instance, in loan approval and forward-looking IFRS 9 reserves), while TTC $PD$ keeps Basel capital buffers stable enough to cushion the wider economy during storms.

### Retail vs. Corporate PD, Data Sources, and Dynamic Monitoring

Even though $PD$ shares one formal definition across the entire bank, estimating and using it feels completely different depending on *who* sits on the other side of the loan contract—an individual consumer (**retail exposure**) or a business enterprise (**corporate exposure**)—and whether you are zooming in on a single **borrower-level** decision or summarizing at the **portfolio level**.

In **retail lending**—everyday consumer products such as housing loans (mortgages) and unsecured personal loans—banks issue tens or hundreds of thousands of highly standardized contracts following nearly identical rules across geographies. Most retail installment loans are **term loans**, meaning the bank pays out a single fixed lump sum upfront and the borrower repays it along a preset schedule of monthly installments; consequently, the remaining balance ($EAD$) is accurately known at every point in time. Likewise, $LGD$ can be estimated stably from rich historical records of collateral resale values. For instance, on a housing loan, banks routinely impose an $80\%\text{–}90\%$ **loan-to-value (LTV) cap**, limiting the loan size to $80\%\text{–}90\%$ of the property's appraised value. As a quick intuition check, if a home costs ₹$100$ lakh and the LTV cap is $80\%$, the bank lends at most ₹$80$ lakh while the buyer contributes ₹$20$ lakh upfront—building an immediate $20\%$ **equity cushion** that absorbs the first ₹$20$ lakh of any drop in property prices before the bank suffers a loss on repossession. Because $EAD$ and $LGD$ are relatively well controlled by product design, predicting and controlling $PD$ is the single most decisive risk lever in retail banking. To do so, retail $PD$ models draw on **credit bureau scores**—standardized numerical scores compiled by licensed registries such as **CIBIL** in India (which gather every consumer's loans, credit cards, and repayment history across *all* reporting banks)—alongside personal income, debt ratios, demographic attributes, and behavioral repayment patterns, feeding them straight into **statistical scorecards** (recall Week 5's origination scoring models) that output default probabilities.

In **corporate lending**, every major loan is bespoke and demands individual analyst scrutiny. Not only is the firm's $PD$ unique, but its $EAD$ and $LGD$ are heavily idiosyncratic too—shaped by negotiated credit lines, complex collateral claims, and seniority hierarchies—and all three move together with industry business cycles, seasonal revenue swings, and sector-specific regulatory shocks. Corporate $PD$ estimation therefore relies on a richer trio of inputs: **financial statements** (summarized via profitability metrics, **cash flow ratios** measuring actual cash generated to service debt rather than paper accounting profit, and **leverage**—watch out for this overloaded term! In linear regression, *leverage* refers to an outlier observation in feature space that tugs the fitted line, whereas in corporate finance, **leverage** measures how heavily a firm is funded by borrowed debt relative to shareholders' equity or assets, amplifying default danger whenever revenues dip), **market data** (such as traded bond and equity prices), and **external credit ratings** published by independent rating agencies such as **Moody's**, **Standard & Poor's (S&P)**, and **CRISIL** (India's flagship credit rating agency). Those agencies assign qualitative alphabetical grades (from safest $\text{AAA}$ down through $\text{BBB}$ and speculative grades). To bring those letters into $EL = PD \times EAD \times LGD$, banks build a **rating-to-$PD$ mapping** using empirical historical default frequencies—for example, mapping a $\text{BBB}$ rating to an illustrative annual $PD$ of $0.5\%$, or pulling Moody's global historical $\text{BBB}$ default rate of $0.17\%$ versus CRISIL's India-specific $\text{BBB}$ default rate of $3.30\%$ (the sharp gap arises because Moody's rates firms on a *global* comparability scale while CRISIL's domestic ratings are calibrated relative to credit quality *within India*).

What happens when a single corporate borrower simultaneously has a traded bond, a traded stock, *and* an external rating? Before inspecting the side-by-side comparison below, let us unpack three quick bond-market concepts embedded in the **reduced-form (hazard-rate)** calculation. Every corporate bond carries a **yield** (the annualized percentage return investors demand to hold it). Subtracting the **risk-free rate** (the yield on a virtually default-free government bond of the same maturity) leaves the **yield spread** (or credit spread) $s$—another overloaded term, since *spread* here means the extra compensation gap above the safe rate, *not* statistical variance or range! Because spreads can be tiny, fixed-income markets quote them in **basis points ($\text{bps}$)**, where $1\% = 100\text{ bps}$ (so a $3\%$ spread equals $300\text{ bps}$). Now connect that spread to survival analysis: if a firm defaults like a Poisson arrival event at a constant instantaneous annualized intensity $\lambda$—called its **hazard rate**—then the probability that it *survives* without defaulting for the entire next $T$ years is $S(T) = e^{-\lambda T}$, and its **cumulative default probability** (the probability of defaulting *at some point* within $T$ years, as opposed to purely within $1$ year) is $PD(T) = 1 - e^{-\lambda T}$. Under no-arbitrage pricing, the extra annual spread $s$ earned by bondholders roughly balances the instantaneous arrival rate of default $\lambda$ times the fractional loss suffered when default occurs, $LGD = 1 - R$: that gives $s \approx \lambda(1 - R)$, or $\lambda = \frac{s}{1 - R}$.

> [!note] Connecting Market-Implied, Structural, and Rating-Implied PD Estimates
> Different credit risk frameworks can produce markedly different $PD$ estimates for the exact same corporate borrower—a tension illustrated in the **Kaveri Steels** comparison bridging reduced-form, structural, and rating-based approaches:
> - **Reduced-Form (Hazard Rate) Model (*when* default occurs):** Approximates the instantaneous hazard rate as $\lambda = \frac{s}{1 - R}$, where $s$ is the corporate bond yield spread over the risk-free rate and $1 - R$ is the loss rate ($LGD$), yielding survival probability $S(T) = e^{-\lambda T}$ and cumulative default probability $PD(T) = 1 - e^{-\lambda T}$ over horizon $T$. For a corporate bond yielding $8\%$ against a $5\%$ risk-free rate—a spread of $s = 8\% - 5\% = 3\%$ ($300\text{ bps}$)—and a recovery rate of $R = 40\%$ ($LGD = 60\%$), we get $\lambda = \frac{0.03}{0.60} = 5\%$ per year. Plugging $\lambda = 0.05$ into the cumulative formula gives a $1$-year $PD = 1 - e^{-0.05} \approx 4.88\%$ and a $5$-year cumulative $PD = 1 - e^{-0.25} \approx 22.12\%$.
> - **Structural (Merton) Model (*why* default occurs):** Drawing directly on Week 5's option-pricing framework, equity is modelled as a call option on the firm's total assets with the face value of debt acting as the strike price (so default happens if asset value drops below debt at maturity), yielding an option-implied $PD$ of $6.66\%$.
> - **Credit Rating Benchmarks:** Historical agency default rates for the $\text{BBB}$ grade sit at $0.17\%$ (Moody's) and $3.30\%$ (CRISIL).
>
> Notice that market-implied hazard rates typically exceed real-world historical default rates because corporate bond spreads compensate investors for broader risk premia—such as aversion to losses clustering during bad recessions and lower bond resale liquidity—beyond pure actuarial expected default. (Notice also why $5$-year cumulative $PD$ of $22.12\%$ is slightly *less* than $5 \times 4.88\% = 24.40\%$: a firm can only default once, so Year $2$'s default chance only applies to the firms that survived Year $1$.) Relying blindly on an overly optimistic $0.17\%$ rate when market signals point closer to $4.88\%$ leaves a lender severely under-prepared for losses.

One more operational reality rounds out the role of $PD$: $PD$, $EAD$, and $LGD$ are **never static** over the life of a loan. At the moment of **loan sanction** (formal internal approval authorizing the bank to issue the loan), risk officers treat them as snapshot inputs to fix the initial interest rate and borrowing cap. The day after disbursement, however, borrower risk evolves continuously. Consider a **corporate cash-credit facility**—a revolving working-capital line common in Indian commercial banking where, unlike a one-shot term loan, a company runs its everyday business through the account, drawing cash up to a sanctioned limit to pay suppliers and depositing daily sales receipts to pay it back down. Rather than waiting passively until a missed obligation trips the **formal $90$-day default trigger**, banks actively track **early warning signals**:
- **Special Mention Account (SMA) classifications:** Regulatory pre-default watch categories (used by Indian banks) that flag accounts showing early delinquency stress—between $1$ and $90$ days overdue—so credit officers can intervene *before* the loan turns formally defaulted.
- **Cheque bounces:** Dishonored cheques due to insufficient funds, signaling an immediate short-term cash crunch with suppliers or other creditors.
- **Declining account turnover:** Falling total cash inflows passing through the cash-credit account, which warns either that the borrower's sales are shrinking or that it is diverting revenue away to a rival bank.

Paired with periodic (quarterly or annual) reassessments of the firm's financial statements, these triggers allow the bank to act early—**repricing** the facility (charging a higher interest rate for the elevated risk) or **tightening credit limits** (capping further drawdowns) whenever $EL$ climbs.

### Common Misconceptions, Estimation Challenges, and Model Validation

Even after distinguishing PIT from TTC and retail from corporate data, analysts routinely stumble over one foundational misconception: conflating **Probability of Default** with the **Realized Default Rate**. In statistical terms, a **realized default rate** is an *ex-post* ("after the event") historical fact—it records the exact fraction of borrowers who actually defaulted last year. $PD$, on the other hand, is an *ex-ante* ("before the event") forward-looking forecast issued before outcomes unfold. Just as a fair coin with a true $50\%$ probability of heads can easily land heads $7$ times in $10$ tosses, even a *perfectly calibrated* $PD$ model will deviate from the realized default rate in any single year due to random sampling noise or an unpredicted macroeconomic shock (like our opening port strike).

Beyond separating forecasts from hindsight, risk modellers battle three persistent practical hurdles:
- **Low-Default Portfolios (LDPs):** In segments such as **sovereign lending** (loans to national governments) or lending to elite, blue-chip multinational corporations, actual defaults are vanishingly rare. Years can pass with zero observed defaults in the bank's database, leaving standard data-hungry statistical models unable to estimate reliable probabilities. (We will tackle this head-on with Bayesian updating in Section 6.2.)
- **Economic Cycle Distortion:** If you train a $PD$ model exclusively on historical data collected during a buoyant economic boom—when jobs are plentiful and few firms fail—the model will learn artificially sunny default rates and systematically underestimate risk the moment a recession strikes. Banks counter this fair-weather bias by applying conservative upward adjustments.
- **Accuracy vs. Regulatory Interpretability:** Adding algorithmic complexity often uncovers subtle risk patterns and sharpens predictions, yet turning the model into an opaque "black box" can block audit trails and jeopardize regulatory approval—the exact tension that governs Section 6.3.

Because errors in $PD$ propagate straight into pricing, provisions, and solvency buffers, regulators do not accept any $PD$ model on faith. Banks are required to conduct **annual model validation and backtesting** on out-of-sample holdout data—replaying the model's historical *ex-ante* forecasts against the *ex-post* default rates that actually materialized over the following $12$ months. If a single bad year shows a spike, that may be macroeconomic noise; if a model *consistently* predicts a $1\%$ default rate while $3\%$ of borrowers actually default year after year, it is systematically underestimating risk. In that case, supervisors can revoke approval for the model and force the bank to hold substantially higher regulatory capital reserves until the flaw is repaired.

## Risk Segmentation and Bucketing

Now that we know *what* $PD$ represents and *why* it matters, how does a bank actually produce a defensible $PD$ estimate for each applicant in its portfolio? Let us start from the simplest possible benchmark—and immediately watch it fail.

Suppose you run a retail lending portfolio of $10{,}000$ diverse customers. At one end sit affluent, disciplined **prime** (top-creditworthiness) borrowers earning $\$300{,}000$ a year with spotless $800$ credit scores whose true $PD$ is roughly $1\%$. At the other end sit financially stretched **subprime** (higher-risk) borrowers earning $\$20{,}000$ with past missed payments and $500$ credit scores whose true $PD$ is roughly $25\%$. Suppose, to save time, you skip risk modelling altogether and price *every single loan* using the portfolio's single pooled average $PD$ of $5\%$.

That shortcut detonates a classic, two-sided **adverse selection failure**—an economic breakdown that arises whenever a lender charges one flat average price across customers of very different risk levels:
- **Overpricing Prime Borrowers:** Charging an interest rate built for a $5\%$ $PD$ to a customer whose true $PD$ is only $1\%$ forces your safest customer to subsidize your riskiest ones. Knowing their credit is spotless, those prime, profitable borrowers decline your offer and borrow from competitors who offer fair risk-based rates.
- **Underpricing High-Risk Borrowers:** Offering that exact same $5\%$-$PD$ interest rate to a borrower whose true $PD$ is $25\%$ hands them an irresistible, deeply underpriced bargain. High-risk borrowers eagerly accept and flood your loan book, triggering wave after wave of uncompensated defaults that push the portfolio's *actual* default rate well above $5\%$ and erode bank capital.

To escape this one-size-fits-all death spiral, lenders partition a heterogeneous borrower population into tidy, internally similar risk groups through **risk segmentation** and **risk bucketing**. People often toss those two phrases around interchangeably, so let us separate their exact roles inside a bank's risk architecture:

> [!abstract] Definition: Risk Segmentation vs. Risk Bucketing
> - **Risk Segmentation** is the *analytical process* of discovering which borrower characteristics (such as income, credit score, industry sector, or leverage) are statistically meaningful predictors of default risk—analogous to deciding *how* to sort a messy pile of files.
> - **Risk Bucketing** is the *operational translation* of those segments into discrete, labeled risk grades or pools (for example, grades running from Prime down to High Risk), where every bucket represents a homogeneous level of default risk—analogous to the physical *folders* into which the sorted files are placed.

### Segmentation Variables, Statistical Methods, and Empirical Bucket PD

How do risk teams decide *where* to draw the borders between folders in feature space (say, carving up a scatter plot of annual income versus credit score) so the cutoffs are objective and auditable rather than plucked out of thin air? First, they assemble domain-relevant **segmentation variables**: for corporate borrowers, that typically means **industry sector, geography, and leverage**; for retail borrowers, **income, CIBIL/credit score, credit history, and repayment behavior**; and across both segments, structural deal features including **loan size**, **tenure** (the contractual duration of the loan from disbursement to final scheduled payment, such as $3$ years versus $20$ years), and **collateral type**.

Next, they divide borrowers using three complementary techniques: **decision trees** (which recursively split the portfolio on the features and thresholds that separate defaulters from non-defaulters most sharply), **cluster analysis** (unsupervised algorithms such as $k$-means clustering, which group borrowers with similar feature profiles together and surface natural homogeneous cohorts and strong differentiating attributes *even before default labels are overlaid*), and **documented expert judgment** (capturing structural domain insights written down clearly for auditors).

Once the buckets are built, we estimate a concrete, reusable $PD$ for each bucket by tracking an **initial cohort**—the exact set of active, non-defaulted borrowers sitting inside that bucket on Day $1$ of the observation window—forward for one fixed period (usually $12$ months) and counting what fraction default. (Freezing the starting cohort matters so that brand-new borrowers added mid-year do not artificially inflate the denominator before they have had a full year to reveal default risk.)

> [!abstract] Definition: Empirical Bucket-Level PD
> Over a fixed observation period (typically one year), the empirical probability of default for a risk bucket is the ratio of observed defaults from that cohort to the initial cohort size in that bucket:
> $$
> PD_{\text{bucket}} = \frac{\text{Defaults}_{\text{bucket}}}{\text{Total Borrowers}_{\text{bucket}}}
> $$
> where $\text{Defaults}_{\text{bucket}}$ is the count of borrowers from the starting cohort who default during the observation window and $\text{Total Borrowers}_{\text{bucket}}$ is the total number of borrowers initially placed in that bucket at the start of the window.

Operationally, the elegance of this simple fraction lies in its **inheritance mechanism**: the moment a brand-new loan applicant walks through the door, the bank evaluates their attributes, drops their file into the matching risk folder, and immediately assigns them that bucket's empirical $PD$ for objective pricing and ECL provisioning. Just keep a close eye on the hidden stationarity assumption underneath that inheritance: past default counts predict future defaults reliably *only so long as the bucket remains internally homogeneous and the surrounding macroeconomic climate has not shifted dramatically*.

> [!example] Example: Empirical Bucket-Level PD Calculation
> A retail loan risk bucket contained $4{,}000$ borrowers at the start of the year. Over the course of the year, $80$ of these borrowers defaulted.
> 1. Calculate the empirical bucket-level $PD$.
> 2. Explain how this estimate is used for a new borrower assigned to the same bucket, and how further segmentation (for example, by salary or CIBIL score) refines risk pricing.

**Solution:**
1. Plugging the observed default count ($80$) and initial cohort size ($4{,}000$) straight into the empirical bucket-level $PD$ formula gives:
   $$
   PD_{\text{bucket}} = \frac{\text{Defaults}_{\text{bucket}}}{\text{Total Borrowers}_{\text{bucket}}} = \frac{80}{4{,}000} = 0.02 = 2\%
   $$

2. By the inheritance mechanism, every new applicant whose risk profile lands inside this bucket initially receives a baseline $PD$ of $2\%$ for interest-rate pricing and loss provisioning. That assignment stays in effect until either the borrower migrates, the bucket boundaries are redesigned, or fresh annual performance data triggers recalibration.

   Wait—notice the caveat hidden inside that $4{,}000$-borrower pool. If those $4{,}000$ people span vastly different salaries or credit histories, then $2\%$ is merely a blended average. Slicing the bucket further along ordered salary tiers or CIBIL score bands (for instance, $<600$, $600\text{–}700$, $700\text{–}800$, and $>800$) might reveal that the lowest-income sub-tier defaults at $4\%$ while the highest-income sub-tier defaults at just $0.25\%$. Breaking them apart replaces one crude pooled price with targeted rates that keep safe borrowers competitive while charging risky tiers fairly for their expected loss. $\blacksquare$

### Homogeneity Testing and Multi-Dimensional Corporate Bucketing

That second step above points directly to the golden statistical requirement of bucketing: **within-bucket homogeneity**. Every borrower placed inside the same risk grade must share broadly similar default behavior (while borrowers in *different* grades should exhibit genuinely distinct default rates). If a single bucket quietly lumps together two very different subpopulations—meaning it is **heterogeneous**—adverse selection and mispricing creep straight back in through the side door.

In corporate lending, achieving homogeneity almost always demands combining *multiple* dimensions at once—such as pairing industry sector with a firm's **leverage ratio** (specifically **debt-to-assets**, i.e., total debt divided by total company assets, showing what fraction of the business is funded with borrowed money). Consider how a multi-dimensional matrix behaves in practice, and how homogeneity testing diagnoses a flawed broad grade (such as a catch-all "junior corporate borrower" bucket covering smaller or less established firms).

> [!example] Example: Multi-Dimensional Corporate Segmentation and Homogeneity Refinement
> 1. A corporate lender segments borrowers along two dimensions—industry sector and leverage ratio (debt-to-assets)—over a three-year observation period and observes three distinct profiles: low-leverage finance firms ($PD = 0.6\%$), medium-leverage manufacturing firms ($PD = 3\%$), and high-leverage retail firms ($PD = 15\%$). Why does this matrix outperform single-variable segmentation?
> 2. Separately, a lender maintains a broad "junior corporate borrower" bucket with an average observed default rate of $8\%$. Deeper analysis reveals that technology firms inside the bucket default at $12\%$, while manufacturing firms default at $5\%$. What problem does this reveal, and how should the lender fix it?

**Solution:**
1. Pairing industry sector with leverage in a two-dimensional risk matrix captures the *interaction* between a company's debt burden and the stability of its cash flows—something neither variable sees alone. The exact same debt-to-assets ratio can be easily manageable in a steady, diversified industry yet fatal in a thin-margin, highly cyclical retail sector. Crossing the two dimensions separates corporate risk sharply across a $25$-fold span, from $0.6\%$ for low-leverage finance firms to $3\%$ for medium-leverage manufacturing firms and $15\%$ for high-leverage retail firms.

2. Inside that single "junior corporate borrower" bucket, the $8\%$ average masks a wide gap between technology firms ($12\%$ default rate) and manufacturing firms ($5\%$ default rate). That divergence diagnoses a failure of **within-bucket homogeneity**—the bucket is **statistically heterogeneous**. Leaving both sectors pooled at $8\%$ overprices manufacturing firms (pushing them toward rival banks) and underprices technology firms (inviting under-compensated losses). The clean remedy is to split the broad bucket into two refined, homogeneous sub-buckets: junior technology firms assigned $PD = 12\%$ and junior manufacturing firms assigned $PD = 5\%$, restoring fair pricing and accurate provisioning. $\blacksquare$

### Implementation Workflow, Design Trade-Offs, and Pitfalls

Building and operating a risk bucketing architecture that can pass an internal audit or Basel regulatory inspection is never a one-off spreadsheet exercise. Banks follow a disciplined **seven-step implementation workflow**:

1. **Define bucket criteria** using statistically predictive, domain-sensible borrower and deal characteristics.
2. **Establish a starting observation cohort** of active, non-defaulted borrowers for each bucket.
3. **Track the cohort** over the chosen observation window (typically one year) and count realized default events.
4. **Calculate empirical $PD$** for each bucket using defaults divided by initial cohort size.
5. **Validate within-bucket homogeneity** to confirm that borrowers grouped together truly exhibit comparable default risk (and split any heterogeneous pools).
6. **Apply the bucket $PD$** to newly originated matching applicants via the inheritance mechanism for pricing and provisioning.
7. **Continuously monitor and recalibrate** bucket $PD$ estimates as borrower profiles and macroeconomic conditions evolve.

*(In day-to-day governance checklists, risk teams often condense this workflow into a six-step blueprint: define variables, validate homogeneity, ensure data sufficiency, document rules, monitor performance, and recalibrate continuously.)*

Whenever you design those buckets in practice, two classic engineering trade-offs immediately tug in opposite directions:
- **Granularity vs. Statistical Precision:** Think of this as the credit-risk cousin of the bias–variance trade-off. If you build too *few* buckets—say, just two giant folders labeled "Prime" and "Subprime"—each bucket holds thousands of loans so its sample default rate barely wobbles (low variance), yet it crams wildly different borrowers into the same box and reintroduces mispricing (high bias / heterogeneity). If you build too *many* buckets—say, $50$ razor-thin grades—your dataset shatters into tiny pockets where a single borrower's unexpected default causes estimated $PD$ to leap erratically (high sampling variance, violating data sufficiency). Industry practice typically lands on an optimal middle ground of **$8$ to $12$ risk buckets**, balancing sharp risk separation against trustworthy statistical sample sizes.
- **Empirical Data vs. Expert Judgment:** Purely empirical bucketing is objective, repeatable, and easy to audit, yet completely backward-looking—it is blind to brand-new regulatory changes, technological disruptions, or emerging industry risks absent from historical data. Pure expert judgment reacts fast to new threats, yet is subjective, varies from one credit officer to another, and collapses under audit scrutiny. The industry gold standard is therefore a **hybrid approach**: anchor each bucket's baseline $PD$ strictly in empirical historical data, and layer on a structured, transparently documented expert review to adjust cautiously for forward-looking structural shifts.

As you wrap up risk bucketing, keep a sharp lookout for three deceptive mental traps that trip up beginners and seasoned lenders alike:

> [!warning] Three Classic Misconceptions in Risk Bucketing
> 1. **Treating Bucket $PD$ as Permanent:** A bucket's empirical $PD$ is a snapshot of a specific economic regime, not a law of physics. A prime mortgage bucket enjoying a $0.5\%$ $PD$ during a booming economy can easily triple to $1.5\%$ during a severe recession as unemployment rises and home values fall. Skipping annual recalibration guarantees severe downturn underpricing.
> 2. **Single-Variable Bucketing:** Sorting borrowers along one lone axis—such as annual income—is dangerously naive. A high-income executive buried in unpaid bills with a terrible repayment history can be far riskier than a modest-income teacher who has never missed a due date. Sound buckets always demand multivariable profiles.
> 3. **Confusing Group Expectation with Individual Certainty:** Assigning a borrower to a $10\%$ $PD$ bucket does *not* mean that person will "default on $10\%$ of their loan." Default is binary—each individual either pays or defaults (how much is lost *given* default is $LGD$, not $PD$!). The $10\%$ is a portfolio-level statistical expectation across the group used to manage aggregate expected loss.

Discrete bucketing gives a bank an intuitive, immediately usable risk ladder—yet notice its structural ceiling. What happens when we want to incorporate *eight*, *twelve*, or *twenty* continuous borrower features simultaneously? Crossing even four variables split into five tiers each creates $5^4 = 625$ folders, shattering our sample into mostly empty cells, and borrowers sitting one rupee on opposite sides of a bucket cutoff suffer an artificial cliff-jump in quoted interest rate. To assign a smooth, individualized $PD$ conditioned simultaneously on many continuous predictors, we step next from discrete folders to parametric statistical models.

---

# 6.2 Statistical Approaches to PD Estimation

## Discriminant Analysis vs. Probabilistic Modelling

At the end of Section 6.1, discrete risk bucketing gave us a transparent ladder of empirical $PD$s, yet it hit a scaling wall: as soon as a bank tries to combine eight or twelve continuous borrower variables simultaneously, splitting every variable into manual folders explodes into hundreds of sparse, noisy cells—and applicants sitting just one unit apart across a bucket boundary suffer jarring cliff-jumps in their assigned interest rate. How do we move from chunky manual buckets to smooth, multivariate statistical models that estimate a tailored $PD$ for every individual applicant?

Historically, statistical credit risk modelling evolved along two major tracks:

- **Discriminant Analysis (e.g., Altman Z-Score):** Pioneer corporate bankruptcy models—most famously Edward Altman's **Z-Score**—take a weighted linear sum of a company's key accounting ratios to produce a single composite health score, then compare that score against fixed classification cutoffs. For example, a score above roughly $1.86\text{–}2.0$ (the threshold cited in lecture) flags a financially sound company unlikely to default, while a score below signals severe default distress. Discriminant models separate healthy firms from failing ones cleanly, yet from a modern risk-engine perspective they have a crucial shortcoming: they output an **ordinal score** ("Firm A looks stronger than Firm B"), *not* a direct probability between $0$ and $1$. You cannot plug a Z-score of $2.4$ straight into $EL = PD \times EAD \times LGD$ without building an extra calibration step to translate scores into default rates.
- **Probabilistic Models (Logit and Probit):** Rather than stopping at a raw separation score, probabilistic models fit a cumulative probability distribution directly to binary realized default outcomes—coding $Y = 1$ if the borrower defaulted during the observation window and $Y = 0$ if the borrower repaid (so $Y \in \{0, 1\}$). The output is a calibrated conditional probability of default given the borrower's feature vector, ready to enter pricing, IFRS 9 provisioning, and Basel capital formulas. Both **logit** and **probit** squeeze a linear scoring equation strictly inside $(0, 1)$: **logit** (logistic regression) applies the logistic cumulative distribution function, producing exceptionally intuitive log-odds ratios, whereas **probit** applies the standard normal cumulative distribution function $\Phi(\cdot)$, yielding a nearly identical S-shaped curve with slightly thinner extreme tails (closely echoing the latent Gaussian asset-value barrier behind Week 5's Merton model).

If you only wanted a quick model for a $0/1$ target, you might pause and ask: *why not just fit standard Ordinary Least Squares (OLS) linear regression directly to the default flag $Y$?* Because an OLS regression line is straight and completely unbounded in both directions. At the realistic edges of any bank's loan book, that straight line breaks catastrophically: for exceptionally safe, high-income borrowers it can spit out impossible *negative* default probabilities such as $-20\%$ (which would imply in $EL = PD \times EAD \times LGD$ that a loan somehow generates extra profit from defaulting!), while for deeply distressed borrowers it can output probabilities above $100\%$ such as $120\%$. No auditor, pricing engine, or accounting ledger can consume a $-20\%$ or $120\%$ probability. What banking needs is a function that remains tidy, linear, and additive in its internal risk score while bending smoothly to stay strictly inside the open interval $(0, 1)$. That brings us straight to **Logistic Regression**.

## Logistic Regression for PD Estimation

As a data science practitioner, you already recognize logistic regression as a classic introductory binary classifier. Inside banking, however, it is far more than a toy baseline—it is the foundational production workhorse of retail and corporate credit scoring and the universal regulatory benchmark against which every more exotic machine learning challenger must prove itself. Its enduring appeal rests on its clean, auditable **two-stage transformation**.

First, instead of modelling the raw default probability $p \in (0, 1)$ directly, logistic regression works with the **odds of default**, defined as $\frac{p}{1 - p}$—the ratio of the probability that a borrower defaults to the probability that they survive without defaulting. As a quick intuition check, if a risky segment has $p = 0.20$ ($20\%$), its odds of default are $\frac{0.20}{0.80} = 0.25$ (or "$1$ defaulter for every $4$ good borrowers"). Odds run from $0$ to $+\infty$; taking the natural logarithm yields the **log-odds** (called the **logit**), which stretches smoothly across the entire real line $(-\infty, +\infty)$ and can safely be set equal to a standard weighted linear sum of borrower features. Second, inverting the logit folds that unbounded risk score right back into a valid probability inside $(0, 1)$ via the **logistic (sigmoid) function**.

> [!abstract] Definition: Logistic Regression PD Model
> Logistic regression models the **log-odds of default** (the **logit**) as a linear combination of borrower characteristics $x_1, x_2, \dots, x_k$, and then maps that unbounded score into a probability $p \in (0, 1)$ via the **logistic (sigmoid) function**:
> $$
> \text{logit}(p) = \ln\left(\frac{p}{1 - p}\right) = \beta_0 + \beta_1 x_1 + \beta_2 x_2 + \dots + \beta_k x_k
> $$
> $$
> p = \frac{1}{1 + e^{-\text{logit}(p)}} = \frac{1}{1 + e^{-(\beta_0 + \beta_1 x_1 + \dots + \beta_k x_k)}}
> $$
> where $p = P(Y = 1 \mid x_1, \dots, x_k)$ is the predicted one-year probability of default, $x_1, \dots, x_k$ are the $k$ observed borrower or deal predictors, $\beta_0$ is the baseline **intercept** (the log-odds when all predictors equal zero), each **coefficient** $\beta_j$ measures the change in the log-odds of default for a one-unit increase in predictor $x_j$ (holding all other predictors constant), and $e \approx 2.71828$ is Euler's number.

Geometrically, plotting the predicted probability $p$ on the vertical axis against the raw logit score on the horizontal axis (running from $-\infty$ to $+\infty$) traces a smooth, symmetrical **S-curve** that flattens asymptotically toward $0$ on the far left and toward $1$ on the far right. Three crisp numerical landmarks anchor your sense of scale along this curve:
- When $\text{logit}(p) = 0$, the odds equal $e^0 = 1$ ("$50/50$"), so the predicted default probability is exactly $p = 0.50$ ($50\%$).
- When $\text{logit}(p) = +3$, $p = \frac{1}{1 + e^{-3}} \approx 0.95$ ($95\%$).
- When $\text{logit}(p) = -3$, $p = \frac{1}{1 + e^{3}} \approx 0.05$ ($5\%$).

Keep a quick banking perspective in mind here: unlike balanced textbook ML datasets where predictions swarm around $50\%$, healthy commercial loan books typically have single-digit annual default rates (often between $0.5\%$ and $5\%$), so the vast majority of real borrowers sit far down along the lower-left bend of the S-curve, at $\text{logit}(p) \le -3$.

### Interpreting Coefficients, Estimation via MLE, and Non-Linear Probability Response

What are the actual predictors $x_1, \dots, x_k$ entering a bank's logistic scorecard? For corporate borrowers, they are drawn primarily from financial statements—such as **leverage** (debt burden relative to assets or equity) and **profitability**. For retail borrowers, they combine demographic indicators with paycheck and credit-behavior ratios:
- **Debt-to-income (DTI) ratio:** A borrower's total recurring monthly debt obligations divided by monthly income, capturing how little breathing room remains in their budget for unexpected shocks.
- **Credit utilization:** The fraction of a borrower's available revolving credit limit (such as on credit cards) currently spent and unpaid; steadily hovering near the card limit signals tight liquidity.
- **Delinquency count:** The number of past missed or late loan/card payments recorded on file—historically one of the sharpest early indicators of future default.
- **Income and employment tenure:** The borrower's earnings level and how many years they have continuously held stable employment, reflecting repayment capacity and paycheck durability.

In a regulated lending environment, the magic of logistic regression is that *every single coefficient sign tells an immediate, legally auditable economic story*:
- **Positive coefficient ($\beta_j > 0$):** A one-unit rise in $x_j$ adds to the log-odds (equivalently multiplying the odds of default by $e^{\beta_j} > 1$) and pushes predicted $PD$ *upward*—exactly what a risk committee expects for higher debt-to-income ratios or more prior delinquencies.
- **Negative coefficient ($\beta_j < 0$):** A one-unit rise in $x_j$ lowers the log-odds (multiplying the odds by $e^{\beta_j} < 1$) and pulls predicted $PD$ *downward*—exactly what a risk committee expects for longer employment tenure or higher stable income.

To fit $\beta_0, \beta_1, \dots, \beta_k$ from historical loan cohorts, logistic regression replaces OLS's sum-of-squared-errors objective with **Maximum Likelihood Estimation (MLE)**. Given thousands of historical borrower profiles paired with their observed binary outcomes ($0$ or $1$), MLE searches numerically for the exact coefficient vector that maximizes the probability (likelihood) of having witnessed that actual historical pattern of defaults and non-defaults. As an especially welcome accounting side effect, unregularized MLE with an intercept $\beta_0$ guarantees that the *average* predicted $PD$ across the training portfolio equals the training portfolio's *actual* overall default rate.

Notice one subtle mathematical feature that often surprises newcomers: even though the *logit* responds linearly to every change in $x_j$, passing it through the curved sigmoid function makes the final predicted **$PD$ non-linear** with respect to the underlying borrower attributes. Adding $20$ percentage points of debt-to-income ratio does *not* add a fixed number of percentage points to default risk—it depends entirely on where along the S-curve the borrower starts! Let us see that mechanism directly with concrete numbers.

> [!example] Example: Computing PD with Logistic Regression and Non-Linear Sensitivity
> A retail bank estimates a single-variable logistic regression PD model with intercept $\beta_0 = -3$ and coefficient $\beta_1 = 0.04$ on the borrower's debt-to-income ratio $x$ (expressed in percentage points).
> 1. Calculate the predicted $PD$ for an applicant with a debt-to-income ratio of $x = 50$.
> 2. Compare this applicant with **Borrower A** ($x = 30$), **Borrower B** ($x = 70$), and an applicant with $x = 25$. What does the comparison reveal about how logistic regression responds to changes in risk factors?

**Solution:**
1. Notice first that $\beta_1 = 0.04 > 0$ makes crisp economic sense: higher debt relative to income increases default risk (each extra DTI percentage point raises the log-odds of default by $0.04$). For the applicant with $x = 50$ (meaning half their income goes toward servicing debt), we first compute the linear logit score and then feed it into the sigmoid function:
   $$
   \begin{aligned}
   \text{logit}(p) &= \beta_0 + \beta_1 x = -3 + 0.04(50) = -3 + 2 = -1 \\
   p &= \frac{1}{1 + e^{-(-1)}} = \frac{1}{1 + e^{1}} \approx \frac{1}{1 + 2.718} = \frac{1}{3.718} \approx 0.269 \quad (26.9\%)
   \end{aligned}
   $$
   So this applicant carries an estimated one-year probability of default of roughly $26.9\%$.

2. Now let us run the same two-stage pipeline across the three comparison applicants to map out the slope of the S-curve:
   - **Borrower A ($x = 30$):**
     $$
     \text{logit}(p_A) = -3 + 0.04(30) = -1.8 \implies p_A = \frac{1}{1 + e^{1.8}} \approx \frac{1}{1 + 6.050} \approx 0.142 \quad (14.2\%)
     $$
   - **Borrower B ($x = 70$):**
     $$
     \text{logit}(p_B) = -3 + 0.04(70) = -0.2 \implies p_B = \frac{1}{1 + e^{0.2}} \approx \frac{1}{1 + 1.221} \approx 0.450 \quad (45.0\%)
     $$
   - **Low-DTI Applicant ($x = 25$):**
     $$
     \text{logit}(p_{25}) = -3 + 0.04(25) = -2.0 \implies p_{25} = \frac{1}{1 + e^{2}} \approx \frac{1}{1 + 7.389} \approx 0.119 \quad (\approx 12\%)
     $$

Compare the jumps in predicted $PD$ across two *identical* $20$-point increases in debt-to-income ratio. Moving from Borrower A ($x = 30$) to our first applicant ($x = 50$) adds $+0.80$ to the logit and raises $PD$ by **$+12.7$ percentage points** ($14.2\% \to 26.9\%$). Making the *exact same* $20$-point climb from $x = 50$ to Borrower B ($x = 70$) also adds $+0.80$ to the logit, yet pushes $PD$ up by **$+18.1$ percentage points** ($26.9\% \to 45.0\%$)! That reflects a core geometric property of logistic regression (whose derivative is $p(1 - p)\beta_j$): predicted probability is **most sensitive right in the steep middle of the S-curve ($p \approx 50\%$)**—precisely where borrowers teeter between survival and failure—and flattens out gracefully near the $0\%$ and $100\%$ tails. $\blacksquare$

### Production Deployment, Strengths, and Limitations

Inside a modern bank's **automated loan origination system**—the real-time software engine that processes online, mobile, and branch credit applications—logistic regression executes in fractions of a millisecond. The instant an applicant submits their financial details, the engine pulls bureau data, computes $p$, and checks it against a preset **credit policy threshold** (for example, $8\%$, chosen using the profit-optimal cut-off logic introduced in Week 5). If $p < 8\%$, the loan is auto-approved and priced according to its risk tier; if $p \ge 8\%$, it is automatically declined or routed to **manual underwriting**, where a human credit officer inspects nuanced documents like tax filings or written explanations for a one-off missed bill. Once deployed, risk teams monitor out-of-sample *discriminatory power*—how reliably the model ranks borrowers who later default above borrowers who repay—using the **ROC curve (AUC)** and its rescaled banking counterpart, the **Gini coefficient** (both formalized mathematically in Section 6.3).

Why does logistic regression still command such deep loyalty across global banks? It is computationally lightweight, mathematically mature and well understood, effortlessly transparent to federal auditors and non-technical executives, and simple to audit so that unfair or discriminatory biases can be spotted and stripped out. Its primary weakness is purely structural: the logit equation forces a **linear, additive, and monotonic relationship** between every predictor and the log-odds of default. "Additive" means the effect of high DTI cannot flip or amplify depending on a borrower's age or savings unless the modeller manually engineers interaction terms; "monotonic" means a feature can only *always* raise risk or *always* lower risk. When true borrower risk bends around curved thresholds and multi-variable interactions, plain logistic regression underfits and lags behind more flexible machine learning architectures.

## Bayesian Approaches to PD Estimation

Before jumping straight to complex machine learning, stop and confront an opposite—and painfully common—real-world headache: *what if your problem is not that your dataset is too complex, but that you barely have any default data at all?*

Consider the **cold-start dilemma**. Suppose a bank pioneers a brand-new commercial loan program for electric short-haul trucking fleets, or launches a novel **fintech** (financial-technology-driven) microloan segment serving gig-economy workers—markets where historical internal default history is literally empty. Or recall the **low-default portfolios (LDPs)** introduced in Section 6.1, such as sovereign lending to national governments or specialized large corporate project finance, where credit quality is so high that years pass with zero or one recorded default.

Standard logistic regression—and every other **frequentist** statistical method—treats $PD$ as a single, fixed, unknown physical constant that can *only* be estimated from long-run observed historical frequencies. In everyday banking practice, a frequentist $PD$ model typically needs **at least $50$ observed defaults** to yield statistically stable estimates. (Think about what that requires on a safe corporate portfolio with a $0.5\%$ annual default rate: you need to observe $10{,}000$ loan-years just to collect $50$ defaults!) Feed only zero, one, or two defaults into a frequentist engine, and MLE either hits a degenerate boundary estimate of $0\%$—recklessly suggesting the loans are risk-free—or collapses into wildly wide, unusable asymptotic confidence intervals.

Could the bank simply ditch statistics and fall back on **unstructured expert judgment**, letting a veteran chief credit officer announce, *"In my gut, let's assume a $5\%$ default rate"*? No—an informal hunch is opaque, varies depending on who sits in the meeting, offers no disciplined rule for updating itself when real repayment history begins arriving, and crumbles under regulatory inspection.

**Bayesian inference** escapes both traps by shifting the entire estimation problem into **belief space**. Instead of treating $PD$ as a single unknown point, Bayesian modelling represents our *knowledge and uncertainty* about $PD$ as a full probability distribution, and then provides an exact mathematical engine to fuse structured expert judgment with incoming empirical evidence.

### Prior, Likelihood, Posterior, and Continuous Updating

Every Bayesian credit risk model connects three moving parts:

1. **Prior Distribution:** Formalizes existing institutional knowledge, comparable-product benchmarks, or structured expert judgment *before* any new portfolio data is observed. Crucially, the width (spread) of the prior encodes our humility: a narrow bell centered at $5\%$ expresses tight confidence from close historical analogs, whereas a wide, flat curve says *"our best starting guess is $5\%$, but substantially lower or higher rates remain very plausible."*
2. **Likelihood ("Voice of the Data"):** Measures how probable the newly observed borrower evidence—such as an early missed installment or a spotless year of repayments—would be under competing hypotheses (e.g., if the borrower is truly going to default versus if they are not). The gap between those two conditional probabilities governs how strongly the new observation pulls our belief.
3. **Posterior Distribution:** Blends the prior and the likelihood to deliver our *updated* belief about $PD$ after accounting for the evidence. As genuine, informative performance records accumulate, the posterior distribution migrates toward the empirical data and grows taller and narrower—reflecting shrinking uncertainty and rising statistical confidence.

In live banking operations, the crowning virtue of this framework is its **continuous learning cycle**: the instant next month's or next year's repayment records arrive, **today's posterior seamlessly becomes tomorrow's prior**. Rather than hoarding stale rules for years until a massive from-scratch rebuild, a Bayesian risk tracker adapts smoothly to shifting borrower behavior and evolving macroeconomic regimes—one payment cycle at a time.

When updating a borrower's (or segment's) default probability upon witnessing a concrete behavioral event $B$, the exact algebraic bridge from prior to posterior is **Bayes' Theorem**:

> [!theorem] Bayes' Theorem for Credit Risk PD Updating
> Given an event of interest $A$ (borrower default) and observed evidence $B$ (such as a late payment), the posterior probability of default is given by **Bayes' Theorem**:
> $$
> P(A \mid B) = \frac{P(B \mid A) \cdot P(A)}{P(B)}
> $$
> Written explicitly in credit risk terms:
> $$
> P(\text{Default} \mid \text{Evidence}) = \frac{P(\text{Evidence} \mid \text{Default}) \cdot P(\text{Default})}{P(\text{Evidence})}
> $$
> where the normalizing denominator—the overall unconditional probability of observing the evidence across the entire portfolio—is computed via the **Law of Total Probability**:
> $$
> P(\text{Evidence}) = P(\text{Evidence} \mid \text{Default}) P(\text{Default}) + P(\text{Evidence} \mid \text{No Default}) P(\text{No Default})
> $$

Unpack every piece of that fraction in plain English. The **numerator** $P(\text{Evidence} \mid \text{Default}) \cdot P(\text{Default})$ is the joint share of the entire portfolio who *both* show the warning sign *and* end up defaulting (the "true alarms"). The **denominator** $P(\text{Evidence})$ adds those true alarms to $P(\text{Evidence} \mid \text{No Default}) \cdot P(\text{No Default})$—the innocent good borrowers who tripped the warning sign merely by accident (the "false alarms"). Dividing true alarms by *all* alarms gives the exact revised probability that a flagged borrower will actually default.

Let us watch how forcefully a single diagnostic early warning signal updates a cold-start prior, checking the algebra with a crystal-clear $1{,}000$-borrower headcount.

> [!example] Example: Bayesian PD Update After Observing a Late Payment
> For a newly launched borrower segment, a bank establishes a prior probability of default of $P(\text{Default}) = 5\%$ (so $P(\text{No Default}) = 95\%$). Based on industry behavioral benchmarks, $70\%$ of borrowers who eventually default make an early late payment, so $P(\text{Late} \mid \text{Default}) = 70\%$, whereas only $10\%$ of non-defaulting borrowers pay late due to temporary cash-flow timing, so $P(\text{Late} \mid \text{No Default}) = 10\%$.
>
> Calculate the updated (posterior) probability of default for a borrower who makes a late payment, $P(\text{Default} \mid \text{Late})$.

**Solution:**
First, let us find the overall fraction of the portfolio expected to make a late payment (combining both future defaulters and healthy borrowers who simply slip up on timing) via the Law of Total Probability:

$$
\begin{aligned}
P(\text{Late}) &= P(\text{Late} \mid \text{Default}) P(\text{Default}) + P(\text{Late} \mid \text{No Default}) P(\text{No Default}) \\
               &= (0.70 \times 0.05) + (0.10 \times 0.95) \\
               &= 0.035 + 0.095 = 0.13 \quad (13\%)
\end{aligned}
$$

So $13\%$ of the entire book pays late: $3.5\%$ of the book are eventual defaulters paying late (true alarms), and $9.5\%$ are non-defaulters paying late (false alarms). Now plug the true-alarm probability ($0.035$) and total-alarm probability ($0.13$) into Bayes' Theorem:

$$
P(\text{Default} \mid \text{Late}) = \frac{0.035}{0.13} \approx 0.2692 \quad (26.9\%)
$$

To verify this intuitively without touching a formula, imagine a cohort of $1{,}000$ borrowers on Day $1$. With a $5\%$ prior, $50$ eventually default (of whom $70\%$, or $35$, pay late and $15$ pay on time until collapse), while $950$ do not default (of whom $10\%$, or $95$, happen to pay late and $855$ pay strictly on time). Gather every borrower who just paid late into one room: there are $35 + 95 = 130$ people inside, and exactly $35$ of them are heading for default—giving $\frac{35}{130} \approx 26.9\%$.

Look at the two simultaneous risk-management insights hidden in that result. First, one strongly diagnostic late payment ($7$ times more common among defaulters than non-defaulters) causes the borrower's estimated $PD$ to leap **more than fivefold**, from $5\%$ to $26.9\%$, justifying immediate early-warning outreach. Second, notice why the answer is $26.9\%$ and *not* $70\%$! Because non-defaulters vastly outnumber defaulters ($950$ vs. $50$—the low base rate), accidental late payers still make up the majority of late accounts. Bayes' Theorem automatically prevents officers from committing base-rate neglect and overreacting as if $70\%$ of late borrowers were doomed. $\blacksquare$

Now zoom out from a single borrower's late payment to an entire new **microlending** product (a portfolio of very small loans designed for micro-entrepreneurs or thin-file consumers) maturing across its first three operating years. Notice how sequential updating glides a bank smoothly from expert-guided launch to data-dominated maturity.

> [!example] Example: Sequential Multi-Year Bayesian Updating for a New Microlending Product
> A bank launches a new microlending product with an initial expert prior $PD$ of $3.0\%$. Over the first three years of operation, the bank records the following empirical outcomes and performs annual Bayesian updates:
> - **Year $1$:** $0$ defaults out of $100$ loans $\longrightarrow$ posterior $PD$ updates to $2.5\%$.
> - **Year $2$:** $1$ default out of $200$ loans $\longrightarrow$ posterior $PD$ updates to $2.8\%$.
> - **Year $3$:** $2$ additional defaults out of $500$ loans $\longrightarrow$ posterior $PD$ updates to $3.2\%$.
>
> Explain the qualitative behavior of the $PD$ estimate and its uncertainty over this three-year horizon.

**Solution:**
In **Year $1$**, observing zero defaults among the very first $100$ loans is encouraging news, so the model gently nudges the estimated $PD$ downward from the initial $3.0\%$ prior to $2.5\%$. Pause to appreciate how crucial the prior is here: a naive frequentist calculation ($0 / 100 = 0\%$) would recklessly declare this brand-new microloan risk-free and wipe out provisions and risk spreads on the basis of just $100$ loans! The Bayesian prior shields the bank against that small-sample mirage.

As the portfolio scales up in **Year $2$** ($1$ default in $200$ loans) and **Year $3$** ($2$ additional defaults in $500$ loans), each year's ending posterior automatically becomes the next year's starting prior. Incorporating the newly materialized defaults pulls the estimate back upward—first to $2.8\%$, and then to $3.2\%$. Stepping back across the entire three-year trajectory, two forces unfold side by side:
1. **Gradual handoff from judgment to evidence:** With only $100$ loans, the expert prior anchors the estimate heavily; as hundreds of live loan outcomes accumulate, the empirical voice of the data progressively dominates the initial expert belief.
2. **Steady collapse of uncertainty:** Each annual update injects fresh information, causing the **uncertainty bands (credible intervals) around the posterior $PD$ to narrow progressively**. By Year $3$, management holds a noticeably sharper, empirically validated estimate—having navigated the Year $1$ cold-start phase smoothly without ever guessing blindly or suffering a breakdown. $\blacksquare$

### Frequentist vs. Bayesian Paradigms and Governance

Putting both statistical philosophies side by side clarifies when a credit risk team reaches for each tool. Note two common banking use cases appearing in the final row below: **SME portfolios** refer to loans granted to **Small and Medium-sized Enterprises** (businesses larger than individual retail consumers yet smaller and far more numerous than giant listed corporations), while **stress testing** is the practice of subjecting a bank's portfolio to severe hypothetical downturn scenarios (such as sharp recessions or interest-rate spikes) to check whether loss reserves and capital buffers hold up under extreme pressure.

| Feature | Frequentist Approach (e.g., Standard Logistic Regression) | Bayesian Approach |
| :--- | :--- | :--- |
| **View of $PD$** | Fixed, unknown physical constant estimated from long-run frequencies | Probability distribution representing degree of belief and uncertainty |
| **Data Reliance** | Relies solely on observed historical data (typically needs $\ge 50$ defaults) | Blends prior beliefs/expert judgment with observed empirical data |
| **Output Format** | Point estimate (with asymptotic confidence intervals) | Full posterior probability distribution quantifying uncertainty |
| **Updating Mechanism** | Batch re-estimation on accumulated historical stock | Continuous sequential updating (posterior $\to$ next prior) |
| **Best Use Cases** | Mature, data-rich retail and SME portfolios | New products (cold start), low-default portfolios (sovereign/specialized), stress testing |

Skeptics sometimes dismiss Bayesian credit models as "unscientific" or dangerously subjective because posterior estimates can be sensitive to the analyst's choice of prior—and on a practical level, full Bayesian estimation can also be more computationally intensive and harder to walk through with non-technical board members than a clean table of logistic regression weights. Under disciplined governance, however, the *exact opposite* is true: every sparse-data credit decision relies on human assumptions somewhere; Bayesian modelling drags those hidden assumptions out of closed-door heuristics and turns them into explicit, auditable, mathematically testable distributions. To win regulatory approval, risk teams running Bayesian $PD$ models must satisfy four core governance disciplines: clearly **document the source of their priors** (such as comparable industry benchmarks or expert committees), **justify all likelihood assumptions**, conduct **prior sensitivity analyses** (demonstrating how much alternative, reasonable priors shift the final estimated $PD$ and resulting credit or capital decision), and continuously **backtest posterior estimates** against realized defaults over time.

Together, logistic regression and Bayesian inference cover two essential statistical bases—high-volume linear scoring and sparse-data belief updating. Yet one big question from Section 6.2 remains wide open: *when a bank DOES possess thousands or millions of historical loan records, and borrower default risk twists through rich non-linear interactions that a straight log-odds hyperplane simply cannot bend around, what happens when we unleash modern machine learning?* That is our exact topic in Section 6.3.

---

# 6.3 Machine Learning Approaches, Model Comparison, and Governance

## Why Machine Learning for PD Estimation?

In Section 6.2, we saw why logistic regression has ruled credit scoring for decades: it is fast, calibrated, and transparently auditable. Yet it buys that simplicity with a rigid geometric assumption—it slices the borrower feature space with a single flat, linear hyperplane, forcing every predictor to act additively and monotonically on the log-odds of default. Real-world credit risk rarely behaves that neatly. Think of how predictors interact in real households: a high debt-to-income ratio can signal imminent default for a $24$-year-old borrower in a volatile, entry-level job, yet pose remarkably little risk for a $60$-year-old borrower holding substantial liquid retirement assets ready to cushion any income dip.

When true default risk hides inside nested clusters, curved contours, and intricate multi-variable interactions, forcing a straight line across feature space produces **systematic underfitting**. Inside a commercial bank, underfitting is not merely a mediocre validation score—it inflicts an immediate **double-sided financial penalty** straight onto the bank's profit-and-loss statement:
- **Wrongly rejecting safe borrowers** who land on the wrong side of the flat line sacrifices steady, low-risk interest revenue (and sends loyal customers straight to rival lenders).
- **Wrongly approving hidden pockets of risky borrowers** triggers unexpected default losses—and notice how painfully *asymmetric* lending payoffs are: approving a good $\$100{,}000$ loan might net a bank only a few thousand dollars of profit after funding costs, whereas approving one defaulting $\$100{,}000$ loan with $45\%$ $LGD$ wipes out $\$45{,}000$ of principal overnight.

**Machine learning (ML)** architectures close this predictive gap by relaxing linearity and letting the decision boundary warp organically around the true non-linear geometry of borrower behavior.

## Core Machine Learning Architectures for PD

When evaluating whether non-linear complexity earns its keep beyond traditional statistical scorecards, credit risk practitioners commonly examine three core ML model families (alongside boosted-tree ensembles such as **gradient-boosted decision trees**, which likewise excel at capturing subtle tabular non-linearities at the cost of black-box opacity). Since the mechanics of these learners are familiar from general ML, focus closely on *how each one carves up borrower risk space* and *what helps or hurts it inside a regulated bank*.

### Support Vector Machines (SVM)

Rather than accepting *just any* boundary that separates past defaulters from non-defaulters, a **Support Vector Machine (SVM)** solves for the unique separating hyperplane that **maximizes the margin**—the widest empty safety corridor separating the decision boundary from the closest borderline observations of each class, known as the **support vectors**. *(Watch out for an overloaded term here: in SVMs, **margin** refers strictly to this geometric buffer width between classes. In banking and finance, **margin** means something totally different—either the interest-rate profit markup a bank charges above its funding cost, or the borrower's cash/equity cushion posted alongside a loan or derivative contract!)* Widening that geometric corridor strengthens out-of-sample generalization on newly arriving loan applications. When defaulters and non-defaulters cannot be split by a flat plane, SVMs deploy **kernel functions**—most commonly the **radial basis function (RBF)**—to lift features implicitly into higher dimensions and carve out a smooth, globally optimized curved boundary. From a banking-output perspective, remember that a raw SVM produces signed *distances* from a hyperplane rather than probabilities in $(0, 1)$, so plugging an SVM into $EL = PD \times EAD \times LGD$ requires an extra probability-calibration wrapper (which carries a noticeable runtime cost, as we will confirm in Section 6.4).

- **Strengths:** Highly effective in high-dimensional datasets packed with many borrower attributes (where unregularized logistic regression can struggle); strong generalization via margin maximization.
- **Limitations:** Computationally intensive and slow to train on very large bank loan portfolios; mathematically unintuitive and difficult to explain to credit officers, business executives, or regulators.

### Random Forests

Rather than optimizing a single smooth global contour, a **Random Forest** grows an ensemble (a "committee") of many independent decision trees. Each tree is fitted on a random bootstrapped subset of historical borrowers and considers only a random subset of predictors at every split—preventing one dominant variable (such as past delinquencies) from making every tree look identical, and forcing different trees to specialize in distinct pockets of credit risk. Geometrically, a Random Forest partitions the borrower space into **sharp, step-like, axis-aligned rectangles** built from concrete threshold rules (for example, *"credit utilization $> 75\%$ AND employment tenure $< 2$ years"*). When a new loan applicant arrives, every tree scores their profile independently and contributes a class vote (`Default` or `No Default`) or leaf probability; the forest combines them via **majority vote** (for discrete classification) or the **average predicted probability** across all trees. *(In real banking workflows, keep in mind that while an auto-approve gate outputs a yes/no decision, risk-based pricing, IFRS 9 provisioning, and Basel IRB all need a continuous, calibrated $PD$—so production credit models pull the averaged probabilities rather than stopping at a hard majority label.)*

- **Strengths:** Captures complex non-linear thresholds and multi-variable interactions effortlessly; averaging across many diverse trees cancels out individual tree variance, making it robust to noisy or missing borrower records and well suited even to moderate-sized datasets.
- **Limitations:** Considerably harder to interpret directly than a single decision tree or a logistic regression scorecard; demands a higher computational and maintenance footprint than lightweight linear models.

### Neural Networks

**Neural Networks**—including **Multi-Layer Perceptrons (MLPs)** and deeper architectures—stack layers of connected computational units loosely inspired by biological processing. Normalized borrower inputs enter the **input layer**, flow through one or more **hidden layers** where interconnected **neurons** blend and bend signals into progressively richer, abstract risk representations, and exit at the **output layer** as a predicted default probability. Geometrically, neural networks sculpt **highly fluid, continuous non-linear boundaries**.

> [!abstract] Definition: Single Neural Network Neuron and Random Forest Aggregation
> 1. **Single Neuron Computation:** Given borrower inputs $x_1, \dots, x_n$, learned weights $w_1, \dots, w_n$, and a bias term $b$, a single neuron computes a weighted linear combination $z$ and transforms it through a non-linear activation function such as the sigmoid:
>    $$
>    z = \sum_{i=1}^{n} w_i x_i + b, \qquad \hat{p} = \sigma(z) = \frac{1}{1 + e^{-z}}
>    $$
> 2. **Random Forest Ensemble Vote:** Across $M$ independent decision trees $T_1, \dots, T_M$, the ensemble prediction aggregates individual tree outcomes via majority vote (mode) for classification—or averaging for predicted $PD$:
>    $$
>    \hat{y}_{\text{RF}} = \operatorname{mode}\{T_1(x), T_2(x), \dots, T_M(x)\}
>    $$

In the first equation, $n$ counts the borrower attributes entering the neuron, each $w_i$ controls the direction and strength of attribute $x_i$'s signal, the **bias** $b$ plays the same baseline-shifting role as the intercept $\beta_0$ in logistic regression, $z$ is the pre-activation score, and $\sigma(z)$ squashes $z$ into a predicted probability $\hat{p} \in (0, 1)$. In the second equation, $T_m(x)$ denotes the predicted label issued by the $m$-th tree (for $m = 1, \dots, M$) on applicant feature vector $x$, and $\operatorname{mode}\{\cdot\}$ picks the most frequent class across the $M$-tree committee to form $\hat{y}_{\text{RF}}$.

- **Strengths:** Capable of achieving peak predictive accuracy on massive, intricate, high-frequency, or **alternative datasets**—for example, mobile transaction logs (digital wallet payments, transfer timing, and utility top-ups) that capture cash-flow habits far beyond monthly bank statements.
- **Limitations:** The classic "black box" with severe interpretability obstacles; hungry for huge labeled datasets to avoid overfitting; demands careful hyperparameter tuning and heavy computational infrastructure.

Let us run a quick concrete calculation on the core atomic unit of each of these two architectures—a single sigmoid neuron and a five-tree forest vote.

> [!example] Example: Single Neural Network Neuron Output and Random Forest Majority Vote
> 1. **Neural Network Neuron:** An applicant has normalized income $x_1 = 0.6$ and debt-to-income ratio $x_2 = 0.3$. A single neuron uses weights $w_1 = 0.8$ and $w_2 = 0.5$, a bias $b = -0.2$, and a sigmoid activation function. Compute the neuron's predicted probability of default.
> 2. **Random Forest Vote:** A five-tree Random Forest evaluates an applicant, and the individual trees predict: `Default`, `No Default`, `Default`, `Default`, `No Default`. Determine the ensemble's final classification.

**Solution:**
1. For the single neuron, we multiply each normalized borrower input by its weight, add the bias $b$ to obtain the pre-activation score $z$, and pass $z$ through the sigmoid function:
   $$
   \begin{aligned}
   z &= w_1 x_1 + w_2 x_2 + b \\
     &= (0.8 \times 0.6) + (0.5 \times 0.3) - 0.2 \\
     &= 0.48 + 0.15 - 0.2 = 0.43
   \end{aligned}
   $$
   Applying the sigmoid activation yields:
   $$
   \hat{p} = \frac{1}{1 + e^{-0.43}} \approx \frac{1}{1 + 0.6505} \approx 0.606 \quad (60.6\%)
   $$
   This single neuron outputs a predicted default probability of $60.6\%$. Notice two great takeaways here: first, a lone sigmoid neuron is *mathematically identical* to logistic regression—neural networks earn their curved, non-linear flexibility only by stacking many such neurons across hidden layers. Second, observe that $w_1 = 0.8 > 0$ on normalized income is purely an illustrative toy weight: in a standalone logistic scorecard, a bank validator would immediately flag a positive weight on income, whereas inside a deep hidden layer individual neuron weights can freely carry either sign because subsequent layers recombine and invert them (which is precisely *why* neural networks are so difficult to explain to a loan applicant!).

2. For the five-tree Random Forest, we tally the individual tree votes: $3$ trees predict `Default` and $2$ trees predict `No Default`. Taking the majority vote ($\operatorname{mode}$), the ensemble outputs **`Default`** (matching a $3/5 = 60\%$ vote share). $\blacksquare$

## Evaluating Discriminatory Power: ROC Curve, AUC, and the Gini Coefficient

Now that we can train logistic regressions, Bayesian models, SVMs, Random Forests, and Neural Networks on the very same loan book, how does a risk committee compare them objectively instead of trusting whichever chart looks flashiest? First, **every single model must be tested on out-of-sample holdout data**—historical loans deliberately locked away during training. Evaluating on training data rewards memorization (overfitting), which would flatter a deep tree or neural network right before it blows up on live future applicants.

Second, credit validation carefully separates two distinct dimensions of $PD$ model quality:
- **Discriminatory power** asks a *ranking* question: across the portfolio, does the model systematically assign *higher* predicted $PD$s to borrowers who end up defaulting than to borrowers who end up repaying?
- **Calibration** asks a *magnitude* question: when the model assigns a pool of borrowers an average predicted $PD$ of $4\%$, do roughly $4\%$ of them actually default? (We inspect calibration directly using decile plots in Section 6.4. Notice the difference: cutting every borrower's predicted $PD$ in half keeps rank order—and ROC/AUC—completely unchanged, yet destroys calibration and cuts your loan-loss provisions in half!)

To quantify **discriminatory power** across *every* conceivable approval/rejection cutoff simultaneously, banks plot the **Receiver Operating Characteristic (ROC) curve**. Translated into everyday credit-risk language:
- The vertical axis displays the **True Positive Rate (TPR)**—among all borrowers who *actually defaulted*, what fraction did the model flag as high-risk (i.e., **defaults successfully caught**)?
- The horizontal axis displays the **False Positive Rate (FPR)**—among all borrowers who *actually repaid faithfully*, what fraction did the model falsely flag as high-risk (i.e., **good, profitable customers mistakenly turned away**)?

The **Area Under the ROC Curve (AUC)** compresses that entire curve into a single summary statistic ranging from $0.5$ (the diagonal line, equivalent to flipping a fair coin with zero skill) to $1.0$ (flawless separation where every actual defaulter receives a higher predicted $PD$ than every non-defaulter). Intuitively, AUC equals the probability that if you grab one actual defaulter and one actual non-defaulter at random, the model assigns the defaulter a higher $PD$.

Inside credit risk committees, however, you will hear analysts refer even more often to the **Gini coefficient**. *(Another overloaded term! In macroeconomics, the Gini index measures income or wealth inequality across a country; credit scoring adapts the exact same Lorenz-curve area geometry to measure how unequally defaults are concentrated in the model's riskiest tail.)* Simply rescaling AUC linearly maps the useful range $[0.5, 1.0]$ onto the clean, zero-anchored scale $[0, 1]$:

> [!abstract] Definition: Gini Coefficient from AUC
> The **Gini coefficient** quantifies a $PD$ model's discriminatory separation between defaulters and non-defaulters directly from the ROC AUC:
> $$
> \text{Gini} = 2 \times \text{AUC} - 1
> $$
> where $\text{AUC} \in [0.5, 1.0]$ is the Area Under the ROC Curve (for a model performing at least as well as random guessing). A Gini of $0$ ($\text{AUC} = 0.5$) represents zero discriminatory power (no better than flipping a coin), whereas a Gini approaching $1$ ($\text{AUC} \to 1$) indicates near-perfect separation. In credit scoring practice, a Gini around $0.50$ indicates reasonable-to-good separation, whereas a Gini below $0.50$ generally signals scope for model improvement.

Watch how a risk director uses the Gini coefficient in a realistic baseline-versus-challenger review—and notice that the math is only *half* the decision.

> [!example] Example: Benchmarking Baseline vs. Challenger PD Models Using Gini
> A bank evaluates a baseline logistic regression PD model on a holdout dataset and records an $\text{AUC}$ of $0.75$. A more complex machine learning challenger model tested on the same holdout sample achieves an $\text{AUC}$ of $0.80$.
> 1. Calculate the Gini coefficient for both models.
> 2. Interpret the gain and explain the strategic trade-off management must weigh before switching models.

**Solution:**
1. Plugging each holdout $\text{AUC}$ directly into $\text{Gini} = 2 \times \text{AUC} - 1$:
   $$
   \begin{aligned}
   \text{Gini}_{\text{baseline}}   &= 2(0.75) - 1 = 1.50 - 1 = 0.50 \\
   \text{Gini}_{\text{challenger}} &= 2(0.80) - 1 = 1.60 - 1 = 0.60
   \end{aligned}
   $$

2. Notice how rescaling doubles the raw AUC gap ($+0.05\text{ AUC} \to +0.10\text{ Gini}$). The simple logistic regression baseline already posts a Gini of $0.50$, hitting the industry benchmark for reasonable-to-good separation. The complex ML challenger adds $10$ Gini points ($+0.10$) to reach $0.60$—a genuinely meaningful, yet still modest, lift in ranking power. In a Kaggle competition, $+0.05$ AUC wins the trophy immediately; in a commercial bank, it merely starts the executive debate. Management must weigh whether the incremental profit earned from better separating good borrowers from bad ones outweighs the challenger's higher computing and maintenance bills, loss of intuitive transparency, and vastly heavier regulatory documentation and validation burden. $\blacksquare$

## Model Comparison, Strategic Trade-Offs, Hybrid Architectures, and Governance

That executive debate reflects a fundamental law of quantitative banking: **no single $PD$ model family dominates every lending setting.** Selecting the right tool means balancing five competing axes at once: **predictive accuracy**, **interpretability**, **data volume and quality**, **computational cost** (including **latency**—the millisecond delay acceptable when scoring a live online loan application), and **regulatory acceptance**. The table below brings all five model families from Sections 6.2 and 6.3 onto one comparative sheet (where **SHAP** denotes a post-hoc explainability overlay—unpacked in the very next subsection—that credits each individual applicant's predicted score across specific input variables).

| Model Family | Pattern Complexity | Data Requirements | Interpretability | Computational Cost | Typical Role in Credit Risk |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Logistic Regression** | Linear in log-odds; additive/monotonic | Moderate; performs well on clean, structured data | **High** (transparent coefficients) | **Low** (lightweight) | Production baseline, regulatory capital (Basel IRB), audited underwriting |
| **Bayesian PD Models** | Flexible probabilistic belief updating | **Low / Sparse** (excels with limited defaults) | **High** (explicit priors & uncertainty) | Low to Moderate | Cold-start products, low-default portfolios (sovereign/specialized), stress testing |
| **Support Vector Machine (SVM)** | Smooth curved non-linear boundaries (via kernels) | Moderate to High; handles high dimensions | **Low** (unintuitive margin/kernel) | **High** (slow on large datasets) | High-dimensional classification benchmarks; pedagogical/challenger comparisons |
| **Random Forest** | Step-like non-linear partitions & interactions | Moderate to Large; robust to noisy/missing data | **Moderate-Low** (improved with feature importance / SHAP) | Moderate to High | Industry favorite ML compromise when paired with explainability overlays |
| **Neural Networks** | Fluid, deep non-linear representations | **Very High** (large datasets required) | **Very Low** (black box) | **Very High** (tuning, hardware, latency) | Alternative/high-frequency data (e.g., emerging-market fintech scoring) |

*(Across every single row of that table, remember one iron rule: **data quality matters just as much as data volume.** Corrupted balances, misrecorded default dates, or unrepresentative boom-only samples will poison a deep neural network just as thoroughly as a plain logistic scorecard.)*

### Why Regulatory Explainability and Fairness Are Non-Negotiable

Students coming from pure computer vision or NLP often wonder: *if a neural network beats logistic regression by $10$ Gini points on holdout data, why on earth would a regulator hesitate to let the bank use it?* Put yourself in the boardroom for a concrete scenario. Suppose an automated ML engine suddenly rejects a $\$4{,}000{,}000$ emergency **credit line** (a flexible standby borrowing facility a company taps to handle urgent short-term cash needs) for a loyal, decade-long corporate client whose audited cash-flow ratios comfortably clear the bank's logistic scorecard. The client's **CFO** (Chief Financial Officer—the company's senior finance leader) immediately calls the bank president demanding to know *why*. Answering *"our hidden-layer weights didn't like your vector embedding"* breaks both client trust and the law.

Two strict institutional imperatives make explainability non-negotiable in credit underwriting:

1. **Auditability and Adverse-Action Transparency:** Major regulatory regimes—including **Basel III** (the post-2008 global accord tightening bank capital and risk-governance standards) and **GDPR** (the European Union's General Data Protection Regulation, granting individuals rights to meaningful explanations of automated decisions that significantly affect them)—enforce **adverse-action transparency**. Whenever a bank takes an *adverse action* (denying a loan, shrinking a credit limit, or quoting a harsher rate), lenders and external auditors must be able to articulate the exact, concrete drivers that triggered that decision for that specific person or company.
2. **Preventing Algorithmic Bias and Unfair Exclusion:** Machine learning models are pure pattern-matchers with zero built-in moral compass. If a bank's historical lending archives embed past **racial, religious, gender, or regional biases** correlated with historical default outcomes, an unconstrained ML algorithm will eagerly seize on those correlations as "high-signal predictors" and systematically automate the exclusion of **protected groups** at massive scale. Regulators therefore strictly forbid **protected/discriminatory variables** (and scrutinize indirect proxies for them), requiring clear attribution showing precisely which legitimate credit features drove every decision.

To bridge the gap between ML's predictive lift and legal transparency mandates, risk teams layer **post-hoc explainability overlays** on top of complex models: **variable importance scores** (ranking which predictors move predictions most across the whole portfolio), **SHAP (SHapley Additive exPlanations)** (drawing on cooperative game theory to split each *individual* applicant's predicted risk into exact additive positive and negative contributions from every feature—say, showing *high credit utilization* pushed risk up while *long employment tenure* pulled it down), and **LIME** (fitting a tiny, interpretable linear approximation locally around a single applicant to summarize why *that* decision flipped).

Watch how two real-world lenders navigate the exact same accuracy–explainability trade-off differently because their regulatory worlds differ:
- A **large European bank** operating under the dual scrutiny of **Basel III** and **GDPR** must legally justify every loan rejection; it therefore opts for a **Random Forest paired with feature importance and SHAP values**, harvesting non-linear interaction gains while preserving auditable adverse-action reasons.
- An **emerging-market fintech** evaluating **unbanked borrowers** (citizens with no formal bank account or bureau credit history) using enormous, complex streams of alternative mobile transaction data under lighter regulatory constraints deploys a **deep neural network**, prioritizing maximum predictive power to safely extend credit and expand **financial inclusion**.

### Structured Selection, Purpose Alignment, and Hybrid Architectures

Rather than picking an algorithm based on fashion or personal preference, mature credit risk teams walk through a disciplined **three-step decision framework**:

1. *Do genuine non-linear interactions actually exist in the portfolio?* Test first; if relationships in log-odds space are close to linear and additive, stay with **Logistic Regression**—extra complexity only adds variance and governance cost.
2. *How large and clean is the historical dataset?* When defaults are severely sparse (cold start or LDPs), reach for **Bayesian** methods. On moderate-sized or noisier non-linear datasets, **Random Forests** generalize far more reliably than data-hungry deep neural networks.
3. *How strict are the governing regulatory explainability mandates?* Under stringent supervisory regimes, unassisted black-box neural networks are off the table, steering the team toward **Logistic Regression** or a **Random Forest reinforced with explainability overlays**.

Just as importantly, *the very same bank* often chooses *different* $PD$ model families for different **business purposes**:
- **Risk-Based Pricing:** Sharper borrower-level precision turns straight into higher interest margins and fewer mispriced defaults, making complex ML models easier to justify economically (within consumer-fairness laws).
- **Provisioning (IFRS 9 / ECL):** Accounting profits swing directly whenever loss provisions jump or plunge, so **longitudinal stability** across quarterly reporting cycles matters enormously.
- **Regulatory Capital (Basel IRB):** Because understating $PD$ lets a bank hold less loss-absorbing equity (magnifying systemic failure risk), supervisors strictly enforce **conservative, well-documented, highly interpretable models** that cannot hide aggressive assumptions inside opaque parameters.

Best-in-class institutions therefore rarely treat "traditional statistics vs. machine learning" as an all-or-nothing war. Instead, they weave both worlds together through three proven institutional patterns:
- **Champion–Challenger Frameworks:** Keep the proven, regulator-approved scorecard running live as the production *champion* while deploying new ML architectures silently in parallel as *challengers*—scoring real incoming applicants behind the scenes to benchmark performance and stress-test blind spots with zero live customer risk.
- **Ensemble Blending:** Combine complementary signals from multiple distinct model families so no single family's quirks dominate.
- **Hybrid Architectures:** Put complex ML algorithms to work *upstream* as discovery engines—uncovering hidden non-linear interactions and engineering richer transformed risk features—and then feed those human-vetted features *downstream* into a clean, transparent **logistic regression** scorecard. The bank harvests stronger discriminatory power while keeping the final underwriting model straightforward to govern and explain.

### Model Governance and Lifecycle Monitoring

Putting a validated $PD$ model into production is never the finish line—it is Day $1$ of its supervised lifecycle. Economies refuse to stand still: recessions, inflation spikes, and interest rate shocks constantly reshape the financial environment (for example, a $30\%$ debt-to-income ratio that feels effortlessly affordable during a low-rate boom can trigger mass delinquencies once borrowing rates and living costs surge). In ML terminology, credit books suffer persistent **concept drift**: the underlying statistical relationship connecting borrower features to default probabilities shifts over time, causing a model trained during an economic expansion to silently degrade when a downturn arrives.

To contain the financial danger of broken or outdated models, global banks organize oversight under formal **model risk governance frameworks**—most famously **SR 11-7** (the U.S. Federal Reserve's Supervisory Letter $11\text{-}7$ on Model Risk Management, treated internationally as the gold-standard benchmark for banking model oversight). Regardless of whether a $PD$ engine is a five-variable logistic scorecard or a deep neural network, frameworks like SR 11-7 mandate three continuous safeguards:
- **Independent model validation** (performed by a dedicated second-line validation team organizationally separated from the modellers who built it) alongside rigorous **conceptual soundness reviews** (verifying that theory, variable logic, and assumptions make banking sense),
- **Ongoing longitudinal performance tracking** and **out-of-sample benchmarking** (watching both discrimination and calibration across time as fresh repayment cohorts mature), and
- **Predefined retraining and recalibration triggers**—objective red-line thresholds that automatically force analysts to refit or recalibrate the model whenever drift emerges, keeping credit limits, IFRS 9 provisions, and Basel capital buffers trustworthy through every turn of the economic cycle.

We now hold the complete conceptual toolkit for $PD$ estimation—from bucketing and logit/Bayesian inference through ML, ROC/Gini, explainability, and governance. Yet clean formulas on paper always hide messy surprises once real tabular borrower records hit Python. In Section 6.4, we step into two hands-on applied workflows to inspect real feature diagnostics, uncover localized miscalibration with decile curves, and pit all five $PD$ model families head-to-head on extended credit-bureau data.

---

# 6.4 Applied Lab & Practical Workflows: PD Calibration and Five-Model Comparison

## Live Class Workflow: Logistic Regression, Feature Diagnostics, and Decile Calibration

Stepping from clean boardroom equations into Python code quickly exposes messy practical realities that textbook derivations hide. In the Week 6 live modelling walkthrough, we analyze a retail credit portfolio of **$8{,}000$ loan applicants** predicting the binary outcome `default_flag` ($1$ if the borrower defaulted, $0$ otherwise). The portfolio has an overall default rate of $17\%$ and a `default_flag` standard deviation of $0.37$ (matching the Bernoulli standard deviation $\sqrt{0.17 \times 0.83} \approx 0.376$; simulated teaching datasets often use higher default prevalence than prime mortgage books so models have abundant default events to illustrate diagnostic patterns).

Each applicant is described by **eight borrower and loan features** representing standard retail origination inputs: `age` (ranging from $21\text{–}70$ years), `monthly_income` ($30{,}000\text{–}287{,}000$), `existing_loans` ($1\text{–}7$ currently active loans already being serviced), `credit_utilization` ($20\%\text{–}97\%$, the share of available revolving credit limits such as credit cards currently drawn down), `delinquencies_24m` ($0\text{–}5$ past late or missed payment incidents over the last $24$ months), `employment_years` (up to $35$ years of continuous job tenure), `loan_amount` (up to $431{,}000$ in requested principal), and `dti_ratio` (up to $31\%$, total recurring monthly debt obligations divided by monthly income).

Working through this portfolio end to end uncovers three practical credit-modelling lessons that separate a classroom script from an audit-ready bank scorecard:

1. **Inspect Feature Dispersion Before Fitting:** Your very first command on any credit dataset should produce summary statistics (`describe()`) checking whether each candidate predictor actually exhibits meaningful **dispersion** (spread across borrowers—here used in its statistical sense of variation). A variable crammed tightly into a narrow cluster—such as `existing_loans`, where the vast majority of applicants sit at $1$ or $2$ loans—cannot easily distinguish future defaulters from healthy payers on its own, carrying less standalone discriminatory power than broadly dispersed features such as `dti_ratio` and `employment_years`.
2. **Audit Coefficient Signs Against Domain Logic:** Fitting a multivariate logistic regression returns reassuring, economically sensible **positive signs** ($\beta_j > 0$, raising $PD$) on risk-elevating variables—`credit_utilization`, `delinquencies_24m`, and `existing_loans`—and reassuring **negative signs** ($\beta_j < 0$, lowering $PD$) on stabilizing variables—`employment_years`, `age`, and `monthly_income`. Crucially, however, `dti_ratio` flipped to a **counterintuitive negative sign** in the full fit (implying at face value that carrying *more* debt relative to income somehow makes a borrower *safer*!), while `loan_amount` hovered nearly at zero. *(In multivariate credit tables, sign reversals commonly arise from overlap and correlation among related ratios—here `dti_ratio` interacts tightly with `loan_amount`, `monthly_income`, and `credit_utilization`. In an automated bank validation review, an unexplained sign reversal is an immediate stop sign: it violates SR 11-7 conceptual soundness and would generate nonsensical adverse-action notices.)* When `dti_ratio` or `employment_years` were iteratively dropped, the remaining coefficients and calibration profiles shifted noticeably even though overall out-of-sample AUROC barely budged near $0.69$ (corresponding to $\text{Gini} \approx 2(0.69) - 1 = 0.38$, below the $0.50$ credit-scoring benchmark—a clear signal that the model needs stronger explanatory variables). The lesson is unambiguous: never dump every column blindly into a fitting routine; **domain expertise and economic logic** must steer feature selection alongside statistical metrics.
3. **Evaluate Calibration via Decile Analysis (Not Just Global AUC):** Recall the vital distinction drawn in Section 6.3: global metrics such as AUC and Gini measure **discriminatory power** (how cleanly a model *ranks* defaulters above non-defaulters), not **calibration** (whether its predicted percentages actually match observed default frequencies). A model can rank borrowers in the exact right order yet systematically quote $PD$s twice as high as reality—leaving every loan overpriced and every IFRS 9 loss provision distorted. To inspect **calibration** visually across the entire risk spectrum, rank-order all scored borrowers from lowest to highest predicted $PD$, divide them into **$10$ equal-sized risk buckets (deciles)**—from the safest $10\%$ of applicants in Decile $1$ to the riskiest $10\%$ in Decile $10$—and plot each decile's **average predicted $PD$** side by side against its **actual realized default rate**:
   - A sound scorecard displays **monotonically rising realized default rates** from Decile $1$ to Decile $10$, with default incidence heavily concentrated in Decile $10$.
   - Because predicted $PD$ flows from a smooth parametric sigmoid equation, the predicted curve ascends smoothly, whereas the realized default rate curve climbs in a jagged, step-like trajectory reflecting finite-sample empirical noise within each decile.
   - Overlaying the two curves exposes **localized miscalibration** immediately—for instance, spotting that the logistic regression systematically *over-predicts* $PD$ across the cleanest four deciles (Deciles $1\text{–}4$) reveals that the bank is silently overpricing its safest prime borrowers (inviting the adverse selection spiral from Section 6.1) and tells modellers precisely where recalibration or richer predictor data is required.

## Experiential Learning Lab: Side-by-Side Comparison of Five PD Model Families

Seeing those eight basic origination fields stall near $\text{Gini} \approx 0.38$ prompts the exact two moves a real retail bank's analytics team makes next: first, enrich the feature table with deeper **credit bureau history**, and second, benchmark all five $PD$ model families head-to-head on identical data. The Week 6 Experiential Learning lab (`Lab_PDModelComparison_FiveModels.ipynb`) executes that comparison on `pd_model_bureau_extended.csv`—a simulated population of **$9{,}000$ applicants** spanning **$12$ predictors**.

To the $8$ baseline variables from the live class walkthrough, this extended dataset adds **four high-signal credit bureau features** (building on Week 5's insight that external credit-history and behavioural signals dramatically lift discriminatory power):
- `bureau_enquiries_6m`: The number of hard credit checks triggered over the past $6$ months as the applicant applied for loans or credit cards across *all* lenders. A sudden spike in recent enquiries flags "credit hunger"—a borrower urgently seeking fresh borrowing to patch a cash-flow shortfall.
- `max_dpd_12m`: The **maximum Days Past Due (DPD)** recorded on any of the applicant's credit accounts during the last $12$ months, capturing the *deepest single payment delay* in recent memory (remember from Section 6.1 that crossing $90$ DPD triggers formal default, so touching $30$ or $60$ DPD signals a serious brush with distress).
- `credit_vintage_years`: The age, in years, of the applicant's oldest recorded credit line at the bureau. *(Note another overloaded banking term: **credit vintage** does not refer to antiques or wine, but to the elapsed seasoning/length of a credit track record—or, at a portfolio level, the calendar cohort in which a batch of loans was originated. Longer vintage provides richer evidence of disciplined repayment through shifting conditions.)*
- `num_active_trade_lines`: The count of currently open credit accounts—**trade lines** is standard credit-bureau terminology for active credit facilities such as credit cards, mortgages, auto loans, or personal loans. Too few trade lines create a sparse history, while juggling too many active lines can overstretch a borrower's monthly cash flow.

### Experimental Pipeline and Preprocessing Discipline

To ensure a fair, apples-to-apples leaderboard—without **data leakage**, which in banking validation is dangerous because an artificially rosy holdout AUC tricks credit committees into relaxing approval standards or under-funding reserves—every single model runs through the exact same preprocessing pipeline:

- **Stratified Train–Test Split:** The $9{,}000$-applicant dataset is split $70\%$ training / $30\%$ holdout (`test_size=0.3`, `stratify=y`, `random_state=66`). Stratifying on the binary default label `y` guarantees the *exact same* default prevalence in both training and holdout sets, avoiding noisy fluctuations in minority-class default counts that would distort both ROC curves and calibration diagnostics.
- **Leakage-Free Feature Scaling:** `StandardScaler` (rescaling each predictor to zero mean and unit standard deviation) is fit *strictly* on `X_train` and then reused—without refitting—to transform `X_test`. Standardizing prevents huge-magnitude raw columns (like `loan_amount` running into the hundreds of thousands) from overpowering fractional ratios (like `dti_ratio` below $0.31$), which is mandatory for margin-based classifiers (SVM), gradient-based optimizers (MLP neural networks), and L2-regularized regressions—all without leaking any test-set distribution statistics backward into model training.

### The Five Compared Model Configurations

Notice one subtle scikit-learn convention before reading the first two rows of the configuration table: in `LogisticRegression`, the hyperparameter `C` controls the *inverse* of L2 regularization strength (so shrinking `C` from `10.0` down to `0.05` increases the quadratic penalty on large coefficients $200$-fold). From a Bayesian Maximum A Posteriori (MAP) perspective, attaching a strong L2 penalty is mathematically equivalent to placing a tight, zero-centered **Gaussian prior** on the regression coefficients—pulling noisy weights back toward zero and delivering a fast, conservative, Bayesian-style stand-in without heavy sampling machinery.

| Model Family | Implementation & Key Hyperparameters | Methodological Role in the Comparison |
| :--- | :--- | :--- |
| **1. Logistic Regression** | `LogisticRegression(max_iter=1000, C=10.0)` | Weakly regularized frequentist linear-log-odds baseline |
| **2. Bayesian-Style Logistic** | `LogisticRegression(max_iter=1000, C=0.05)` | Lightweight stand-in for a full Bayesian $PD$ model: strong L2 regularization acts mathematically as an approximate zero-centered Gaussian prior shrinking coefficients toward conservative values |
| **3. SVM (RBF Kernel)** | `SVC(probability=True, kernel="rbf", C=1.0, gamma="scale")` | Non-linear maximum-margin classifier using a radial basis function kernel with probability calibration |
| **4. Random Forest** | `RandomForestClassifier(n_estimators=300, max_depth=6, random_state=66)` | Bagged ensemble of $300$ depth-capped trees capturing non-linear interactions while curbing overfitting |
| **5. Neural Network (MLP)** | `MLPClassifier(hidden_layer_sizes=(32, 16), alpha=1e-4, max_iter=1500, random_state=66)` | Two-hidden-layer feedforward network ($32 \to 16$ neurons) with light L2 weight decay learning layered non-linear representations |

### Evaluation Diagnostics and Analytical Insights

After fitting, each model generates continuous out-of-sample default probability forecasts via `predict_proba(X_test_s)[:, 1]` (extracting the predicted probability of the default class $Y = 1$), which are inspected through three complementary diagnostic lenses:

1. **Quantitative Leaderboard (AUC & Gini):** Models are ranked objectively on holdout data using `roc_auc_score` alongside the rescaled $\text{Gini} = 2 \times \text{AUC} - 1$.
2. **Overlayed ROC Curves:** Plotting all five ROC curves on a single canvas against the dashed random-guessing diagonal ($y = x$) reveals *where* gains occur—showing whether one architecture strictly dominates across every cutoff threshold or pulls ahead only in a specific false-positive regime (in selective prime lending, risk officers scrutinize the far-left, low-FPR slice closely because turning away large chunks of good customers destroys revenue).
3. **Predicted PD Score Distribution Histograms:** For each model family, normalized density histograms overlay the distribution of predicted $PD$s for actual **Non-Defaulters** (`actual == 0`) directly against actual **Defaulters** (`actual == 1`). Visually, a crisp credit model pulls the Non-Default hump tight against low probabilities on the left while pushing the Default hump far out toward higher probabilities on the right, minimizing the ambiguous overlap zone in the middle.

> [!summary] Key Analytical Takeaways from the Five-Model Lab
> 1. **Visual Separation Mirrors AUC:** The cleaner the separation (and smaller the overlap area) between the Non-Default and Default predicted-score density histograms, the higher the model's holdout ROC AUC and Gini coefficient—giving non-technical risk committees an intuitive visual confirmation of discriminatory power.
> 2. **Computational Cost vs. Production Value (The SVM Trade-Off):** The RBF-kernel SVM (configured with `probability=True`, which forces expensive internal cross-validation passes to calibrate raw hyperplane distances into probabilities on top of heavy kernel optimization) is noticeably the slowest model to train. Unless it yields a substantial out-of-sample AUC leap over faster, more transparent alternatives, its primary role in large-scale credit scoring stays pedagogical and benchmarking rather than real-time production deployment.
> 3. **Regularization as a Conservative Bayesian Prior:** Contrasting the strongly regularized "Bayesian-style" logistic model (`C=0.05`) against weakly regularized logistic regression (`C=10.0`) showcases the bias–variance trade-off in live credit action: heavy L2 shrinkage gives up a tiny sliver of training-set fit in exchange for a simpler, more conservative coefficient vector—frequently maintaining nearly identical (or even slightly stronger) out-of-sample AUC at virtually zero accuracy penalty.

Stepping back across Week 6, we have completed a full journey around the very first pillar of $EL = PD \times EAD \times LGD$: anchoring $PD$ in banking mechanics (PIT vs. TTC, retail vs. corporate, hazard rates, ratings, and early warning triggers), constructing homogeneous empirical buckets, building smooth logistic and sparse-data Bayesian estimators, weighing non-linear ML challengers against AUC/Gini, explainability laws, and SR 11-7 governance, and validating real workflows via coefficient sign audits, decile calibration, and controlled five-model benchmarking. Yet predicting *how likely* a borrower is to default solves only one-third of the expected loss equation. In **Week 7 (*Credit Risk Modelling – Estimation of EAD and LGD*)**, we turn our lens onto the remaining two multipliers—contrasting predictable term loans against flexible revolving credit lines (where distressed borrowers tend to draw down unused limits right before defaulting, calling for behavioural models and Credit Conversion Factors to estimate $EAD$), modelling the collateral and macroeconomic drivers of **Loss Given Default ($LGD$)**, confronting real data and regulatory challenges, and running applied validation labs to finish assembling the entire expected-loss engine.

---

# Skeleton Index

## 6.1 Foundations of Probability of Default (PD) Estimation

### Definition and Strategic Role of PD in Credit Risk

**Core Definition & Expected Loss**
- Define **default** in commercial banking (distinguishing principal, interest, and its overloaded meaning in computing), define **Probability of Default ($PD$)**, and state the conventional standardization horizon along with the institutional reasons for adopting it.
- Compare the volatility and estimation difficulty of $PD$ relative to $EAD$ and $LGD$, explaining what drives each component.
- State the **Expected Loss ($EL$)** formula, define each component (including how $LGD$ relates to the recovery rate $R$, collateral liquidation, and bankruptcy proceedings), and analyze how $EL$ scales with shifts in $PD$.
- Explain the mechanisms linking $PD$ to three core banking functions: risk-based loan pricing (incorporating cost of funds and operational expenses), forward-looking **Expected Credit Loss (ECL)** provisioning under **IFRS 9** (distinguishing loan-loss provisions from accounting profit), and regulatory capital planning under the **Basel** **Internal Ratings-Based (IRB)** approach (distinguishing capital cushions from provisions).
- Contrast the business and portfolio consequences of systematically overestimating versus underestimating $PD$.
- **Worked Example (Single-Loan Expected Loss and PD Sensitivity):** A commercial bank originates a corporate mortgage with an exposure at default ($EAD$) of $\$1{,}000{,}000$. The risk department estimates the borrower's annual probability of default ($PD$) at $2\%$. If the borrower defaults, the bank expects to recover $55\%$ of the outstanding balance. (1) Calculate the expected loss ($EL$) on this loan and interpret what it means for a single loan versus a large portfolio. (2) Determine how the expected loss changes if a recession raises $PD$ to $3\%$, or if improved credit conditions lower $PD$ to $1\%$.
- Define the exposure-weighted average $PD$ of a portfolio and explain how portfolio-level $EL$ is aggregated across risk tiers.
- **Worked Example (Multi-Tier Portfolio Expected Loss and Risk Concentration):** A bank manages a portfolio of $1{,}000$ small business loans, each with an exposure at default ($EAD$) of $500{,}000$ ($5\text{ lakh}$) and a loss given default ($LGD$) of $50\%$. Based on financial strength, the portfolio is segmented into three risk tiers: **Tier A** ($300$ borrowers with $PD = 0.5\%$), **Tier B** ($500$ borrowers with $PD = 2.0\%$), and **Tier C** ($200$ borrowers with $PD = 5.0\%$). Compute the expected loss for each tier, the total portfolio expected loss, Tier C's share of total expected loss, and the portfolio exposure-weighted average $PD$.

**Point-in-Time (PIT) vs. Through-the-Cycle (TTC) PD**
- Contrast **Point-in-Time (PIT) $PD$** and **Through-the-Cycle (TTC) $PD$** across economic sensitivity, behavior across the business cycle, intuitive analogy, response to cyclical downturns versus structural decline, and primary banking applications.
- Trace the macroeconomic feedback mechanism (**procyclicality**) that explains regulators' preference between PIT and TTC $PD$ for setting mandatory capital buffers.

**Retail vs. Corporate PD, Data Sources, and Dynamic Monitoring**
- Compare **retail exposures** and **corporate exposures** across workflow standardization, $EAD$ and $LGD$ predictability (explaining **term loans** and how a **loan-to-value [LTV] cap** creates an equity cushion), data sources (including **credit bureau scores** such as CIBIL, financial statements, market data, and external ratings), and the operational centrality of $PD$ modelling.
- Define **leverage** in corporate finance (contrasting it with its overloaded meaning in linear regression) and explain why corporate analysts inspect **cash flow ratios** separately from accounting profit.
- Explain how qualitative external credit ratings from agencies such as Moody's, S&P, and CRISIL are mapped to quantitative $PD$ estimates, and account for why global-scale ratings and domestic national-scale ratings yield different historical default rates for the same letter grade.
- Define **bond yield**, **risk-free rate**, **yield/credit spread** (contrasting *spread* with statistical dispersion), **basis points ($\text{bps}$)**, **hazard rate**, **survival probability**, and **cumulative default probability**, and write the reduced-form approximations linking spread, recovery rate, hazard rate, survival probability, and multi-year cumulative $PD$.
- Contrast the reduced-form (hazard-rate), structural (Merton), and rating-implied corporate $PD$ approaches illustrated by the **Kaveri Steels** comparison, compare market-implied $PD$s against real-world historical rating default rates, and explain the economic drivers behind any divergence.
- Explain why $PD$, $EAD$, and $LGD$ are dynamic rather than static after **loan sanction**, distinguish a **corporate cash-credit facility** from a fixed term loan, identify the early warning signals monitored prior to the formal past-due default trigger (including **Special Mention Account [SMA]** classifications, cheque bounces, and declining account turnover), and describe how banks respond operationally (repricing and limit tightening).

**Common Misconceptions, Estimation Challenges, and Model Validation**
- Distinguish between **Probability of Default ($PD$)** (*ex-ante*) and the **realized default rate** (*ex-post*).
- Analyze the core practical challenges in $PD$ estimation: **low-default portfolios (LDPs)** (such as sovereign and top-tier corporate lending), **economic cycle distortion** (and the role of conservative adjustments), and the trade-off between model accuracy and regulatory interpretability.
- Explain the purpose, methodology, and potential regulatory consequences of annual $PD$ model validation and **backtesting** on holdout samples.

### Risk Segmentation and Bucketing

**Motivation & Core Definitions**
- Explain the two-sided **adverse selection** failure that arises when a lender prices a mixed portfolio of **prime** and **subprime** borrowers using a single pooled average $PD$.
- Distinguish between **risk segmentation** and **risk bucketing**.
- Identify common segmentation variables for retail and corporate portfolios (including loan **tenure**) and describe the statistical and qualitative methods used to construct bucket boundaries (decision trees, unsupervised cluster analysis prior to overlaying default labels, and documented expert judgment).

**Empirical Bucket-Level PD & Homogeneity**
- Define an **initial cohort** (explaining why it is frozen at window start), state the formula for **empirical bucket-level $PD$**, explain the **inheritance mechanism** for scoring new applicants, and state the key assumptions required for it to hold.
- **Worked Example (Empirical Bucket-Level PD Calculation):** A retail loan risk bucket contained $4{,}000$ borrowers at the start of the year. Over the course of the year, $80$ of these borrowers defaulted. (1) Calculate the empirical bucket-level $PD$. (2) Explain how this estimate is used for a new borrower assigned to the same bucket, and how further segmentation (for example, by salary or CIBIL score) refines risk pricing.
- Define **within-bucket homogeneity** and explain the pricing distortion caused by statistical heterogeneity inside a risk grade, including the role of combining industry sector with leverage (**debt-to-assets ratio**).
- **Worked Example (Multi-Dimensional Corporate Segmentation and Homogeneity Refinement):** (1) A corporate lender segments borrowers along two dimensions—industry sector and leverage ratio (debt-to-assets)—over a three-year observation period and observes three distinct profiles: low-leverage finance firms ($PD = 0.6\%$), medium-leverage manufacturing firms ($PD = 3\%$), and high-leverage retail firms ($PD = 15\%$). Why does this matrix outperform single-variable segmentation? (2) Separately, a lender maintains a broad "junior corporate borrower" bucket with an average observed default rate of $8\%$. Deeper analysis reveals that technology firms inside the bucket default at $12\%$, while manufacturing firms default at $5\%$. What problem does this reveal, and how should the lender fix it?

**Implementation Workflow, Design Trade-Offs, and Pitfalls**
- Outline the end-to-end operational workflow (and condensed governance blueprint) for building, validating, deploying, and maintaining a risk bucketing system.
- Analyze the trade-off between **bucket granularity** and **statistical precision** (connecting it to the bias–variance trade-off), state the consequences of having too few versus too many buckets, and recall the typical industry range for bucket count.
- Compare purely empirical bucketing, purely expert-judgment bucketing, and the **hybrid approach**.
- Identify and refute the classic misconceptions surrounding risk bucketing and bucket-level $PD$.

## 6.2 Statistical Approaches to PD Estimation

### Discriminant Analysis vs. Probabilistic Modelling

**Foundations of Statistical Credit Models**
- Contrast **discriminant analysis** models (such as the **Altman Z-Score**, noting the nature of its output and classification cutoff) with **probabilistic models** (**logit** and **probit**, contrasting the cumulative distribution functions they apply) in terms of usability within the Expected Loss framework.
- Evaluate the structural suitability of **Ordinary Least Squares (OLS)** linear regression for modelling binary default outcomes.

### Logistic Regression for PD Estimation

**Mathematical Formulation & Estimation**
- Define **odds of default** and **log-odds (logit)**, and write the two-stage mathematical formulation of the **logistic regression $PD$ model** (both the linear logit equation and the logistic/sigmoid mapping), defining every variable and parameter.
- Sketch the geometry of the logistic **S-curve**, evaluate its key logit landmarks, note where typical low-default banking portfolios lie along the curve, and analyze how marginal sensitivity of predicted $PD$ varies across probability regions.
- Define typical retail predictors used in logistic scorecards (**debt-to-income [DTI] ratio**, **credit utilization**, **delinquency count**, income, and **employment tenure**), and explain how to interpret the sign and magnitude of the intercept and predictor coefficients (in terms of both log-odds and odds).
- Explain how **Maximum Likelihood Estimation (MLE)** estimates logistic regression coefficients from historical binary default cohorts, and state the aggregate portfolio-average prediction property of unregularized MLE with an intercept.
- **Worked Example (Computing PD with Logistic Regression and Non-Linear Sensitivity):** A retail bank estimates a single-variable logistic regression PD model with intercept $\beta_0 = -3$ and coefficient $\beta_1 = 0.04$ on the borrower's debt-to-income ratio $x$ (expressed in percentage points). (1) Calculate the predicted $PD$ for an applicant with a debt-to-income ratio of $x = 50$. (2) Compare this applicant with **Borrower A** ($x = 30$), **Borrower B** ($x = 70$), and an applicant with $x = 25$. What does the comparison reveal about how logistic regression responds to changes in risk factors?

**Production Deployment, Strengths, and Limitations**
- Explain how logistic regression operates inside an **automated loan origination system** using a **credit policy threshold** and routing to **manual underwriting**, and identify the standard metrics used to monitor out-of-sample discriminatory power.
- Evaluate the primary strengths and structural assumptions (linearity, additivity, and monotonicity in log-odds) of logistic regression as a credit scoring benchmark.

### Bayesian Approaches to PD Estimation

**Motivation, Ingredients, and Updating Mechanics**
- Explain the **cold-start dilemma** (e.g., new product launches or **fintech** segments) and the **low-default portfolio** challenge, recalling the typical minimum default volume needed for frequentist stability, and evaluate why both frequentist models and unstructured expert judgment break down under sparse data.
- Define **belief space** and the three core components of Bayesian inference (**prior distribution**, **likelihood**, and **posterior distribution**), explaining how the continuous sequential updating cycle incorporates fresh repayment records and how uncertainty evolves with incoming evidence.
- State **Bayes' Theorem** and the **Law of Total Probability** in credit risk notation, interpreting the numerator and both terms of the denominator conceptually (true alarms versus false alarms).
- **Worked Example (Bayesian PD Update After Observing a Late Payment):** For a newly launched borrower segment, a bank establishes a prior probability of default of $P(\text{Default}) = 5\%$ (so $P(\text{No Default}) = 95\%$). Based on industry behavioral benchmarks, $70\%$ of borrowers who eventually default make an early late payment, so $P(\text{Late} \mid \text{Default}) = 70\%$, whereas only $10\%$ of non-defaulting borrowers pay late due to temporary cash-flow timing, so $P(\text{Late} \mid \text{No Default}) = 10\%$. Calculate the updated (posterior) probability of default for a borrower who makes a late payment, $P(\text{Default} \mid \text{Late})$, verify the result intuitively using a cohort of $1{,}000$ borrowers, and explain the role of base-rate neglect.
- **Worked Example (Sequential Multi-Year Bayesian Updating for a New Microlending Product):** A bank launches a new microlending product with an initial expert prior $PD$ of $3.0\%$. Over the first three years of operation, the bank records the following empirical outcomes and performs annual Bayesian updates: **Year $1$** ($0$ defaults out of $100$ loans $\longrightarrow$ posterior $PD$ updates to $2.5\%$), **Year $2$** ($1$ default out of $200$ loans $\longrightarrow$ posterior $PD$ updates to $2.8\%$), and **Year $3$** ($2$ additional defaults out of $500$ loans $\longrightarrow$ posterior $PD$ updates to $3.2\%$). Explain the qualitative behavior of the $PD$ estimate and its uncertainty over this three-year horizon.

**Frequentist vs. Bayesian Paradigms and Governance**
- Contrast the **frequentist** and **Bayesian** paradigms across interpretation of $PD$, data reliance, output format, updating mechanism, and best-fit credit risk use cases (defining **SME portfolios** and **stress testing**).
- Respond to common criticisms regarding subjectivity, computation, and explainability of Bayesian $PD$ models, and enumerate the core governance practices required for regulatory acceptance.

## 6.3 Machine Learning Approaches, Model Comparison, and Governance

### Why Machine Learning for PD Estimation?

**Non-Linearity and Underfitting**
- Explain how multi-variable borrower interactions and curved boundaries lead linear log-odds models into **systematic underfitting**, and analyze the resulting asymmetric, double-sided financial penalty on a bank's profit-and-loss statement.

### Core Machine Learning Architectures for PD

**Support Vector Machines, Random Forests, and Neural Networks**
- Explain how **Support Vector Machines (SVMs)** separate defaulters via maximum-margin hyperplanes, **support vectors**, and **kernel functions** (such as **RBF**); distinguish the SVM meaning of **margin** from its overloaded meanings in banking; note the extra calibration requirement for producing $PD$s; and evaluate SVM strengths and limitations.
- Explain how **Random Forests** build and aggregate an ensemble of decision trees, describe the geometry of their partitions in feature space, distinguish majority-vote classification from averaged tree probabilities in a banking context, and evaluate Random Forest strengths and limitations.
- Explain the layered architecture and boundary geometry of **Neural Networks** (including **MLPs** and their use of alternative datasets such as mobile transaction logs), write the defining equations for a single sigmoid neuron and for Random Forest majority-vote aggregation (defining every symbol), and evaluate Neural Network strengths and limitations.
- **Worked Example (Single Neural Network Neuron Output and Random Forest Majority Vote):** (1) **Neural Network Neuron:** An applicant has normalized income $x_1 = 0.6$ and debt-to-income ratio $x_2 = 0.3$. A single neuron uses weights $w_1 = 0.8$ and $w_2 = 0.5$, a bias $b = -0.2$, and a sigmoid activation function. Compute the neuron's predicted probability of default. (2) **Random Forest Vote:** A five-tree Random Forest evaluates an applicant, and the individual trees predict: `Default`, `No Default`, `Default`, `Default`, `No Default`. Determine the ensemble's final classification.

### Evaluating Discriminatory Power: ROC Curve, AUC, and the Gini Coefficient

**Out-of-Sample Discrimination Metrics**
- Explain why $PD$ model comparison must be performed on **out-of-sample holdout data**, and distinguish clearly between **discriminatory power** and **calibration** in credit risk modelling.
- Define the **Receiver Operating Characteristic (ROC) curve** (translating **True Positive Rate [TPR]** and **False Positive Rate [FPR]** into credit-risk outcomes) and state the range and probabilistic interpretation of **Area Under the ROC Curve (AUC)**.
- Distinguish the credit-scoring **Gini coefficient** from its overloaded macroeconomic meaning, state the formula converting **AUC** to **Gini**, interpret the endpoints of the scale, and state the practical credit-scoring benchmark separating adequate separation from models needing improvement.
- **Worked Example (Benchmarking Baseline vs. Challenger PD Models Using Gini):** A bank evaluates a baseline logistic regression PD model on a holdout dataset and records an $\text{AUC}$ of $0.75$. A more complex machine learning challenger model tested on the same holdout sample achieves an $\text{AUC}$ of $0.80$. (1) Calculate the Gini coefficient for both models. (2) Interpret the gain and explain the strategic trade-off management must weigh before switching models.

### Model Comparison, Strategic Trade-Offs, Hybrid Architectures, and Governance

**Comparative Trade-Offs & Regulatory Explainability**
- Compare Logistic Regression, Bayesian $PD$ models, SVMs, Random Forests, and Neural Networks across pattern complexity, data requirements, interpretability, computational cost (including scoring **latency**), and typical credit risk role, and comment on the importance of data quality relative to data volume.
- Explain the two core institutional imperatives requiring explainability in automated credit underwriting (illustrated by denying a corporate emergency **credit line**): auditability and **adverse-action transparency** under regimes such as **Basel III** and **GDPR**, and preventing **algorithmic bias** and unfair exclusion of protected groups.
- Differentiate the major post-hoc explainability overlays (**variable importance scores**, **SHAP**, and **LIME**), and contrast how regulatory environment shapes architecture choice for a large regulated European bank versus an emerging-market fintech scoring **unbanked borrowers** for **financial inclusion**.

**Structured Selection, Purpose Alignment, and Hybrid Architectures**
- Outline the structured sequential decision framework for selecting a $PD$ model family based on interaction structure, data characteristics, and regulatory constraints.
- Align model-family priorities with specific banking business purposes: **risk-based pricing**, **provisioning (IFRS 9 / ECL)**, and **regulatory capital (Basel IRB)**.
- Contrast three institutional patterns for combining statistical and ML models: **champion–challenger frameworks**, **ensemble blending**, and **hybrid architectures**.

**Model Governance and Lifecycle Monitoring**
- Define **concept drift** in credit portfolios, explain how macroeconomic shocks induce it, identify the purpose of formal model risk governance frameworks such as **SR 11-7**, and list the ongoing lifecycle safeguards they require.

## 6.4 Applied Lab & Practical Workflows: PD Calibration and Five-Model Comparison

### Live Class Workflow: Logistic Regression, Feature Diagnostics, and Decile Calibration

**Diagnostics & Calibration**
- Identify the typical retail origination variables used in the live logistic regression workflow and explain why inspecting feature dispersion (`describe()`) is a critical first step prior to model fitting.
- Explain how to audit multivariate logistic regression coefficient signs against domain logic, discuss why counterintuitive sign reversals can arise statistically, evaluate their validation implications, and explain why domain expertise must guide iterative feature selection alongside global metrics.
- Describe **decile calibration analysis** (how borrowers are sorted, grouped, and plotted), contrast the shapes of the parametric predicted $PD$ curve and the empirical realized default rate curve, and explain what localized diagnostic flaws decile plots reveal that global AUC/Gini and portfolio-wide averages miss.

### Experiential Learning Lab: Side-by-Side Comparison of Five PD Model Families

**Five-Model Experimental Setup & Insights**
- Define the four additional **credit bureau** features introduced in the extended five-model comparison lab (`bureau_enquiries_6m`, `max_dpd_12m`, `credit_vintage_years` including the banking meaning of **vintage**, and `num_active_trade_lines` including **trade line**) and explain the credit-risk signal captured by each.
- Describe the leakage-free preprocessing pipeline used to compare the five $PD$ model families—explaining the role of a **stratified train–test split** and fitting `StandardScaler` strictly on the training split—and explain why data leakage is hazardous in credit validation.
- Summarize the methodological role of each of the five compared model families (weakly regularized logistic regression, strongly L2-regularized Bayesian-style logistic regression, RBF-kernel SVM with probability calibration, depth-capped Random Forest, and multi-layer perceptron [MLP]).
- Describe how **overlayed ROC curves** (including focusing on low false-positive regimes) and **predicted $PD$ score distribution histograms** (for non-defaulters versus defaulters) complement a quantitative AUC/Gini leaderboard.
- Evaluate the three core analytical takeaways from the five-model comparison: the link between histogram overlap and AUC/Gini, the computational runtime trade-off of probability-calibrated kernel SVMs (and why enabling probability outputs slows training), and the Bayesian MAP interpretation and bias–variance trade-off of strong versus weak L2 regularization in logistic regression.
