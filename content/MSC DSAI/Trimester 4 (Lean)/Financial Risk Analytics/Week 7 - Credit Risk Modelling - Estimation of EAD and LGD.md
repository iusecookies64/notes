> [!info] Lean Exam Briefing
> **The Big Picture:** Week 6 told you *how likely* a borrower is to default ($\text{PD}$); Week 7 tells you *how much money is actually sitting on the table* when they do ($\text{EAD}$) and *how much of it never comes back* ($\text{LGD}$)—plus how regulations, messy data, and model validation keep banks from fooling themselves.
> **Read Time:** ~7 min | **Full Deep-Dive:** [Open Original Note](<../../Trimester 4/Financial Risk Analytics/Week 7 - Credit Risk Modelling - Estimation of EAD and LGD.md>)

# The Big Picture: What This Week Is Really About

Imagine lending a friend money. Knowing they might bail on you next year ($\text{PD}$) is only one-third of the story. To know how much you actually stand to lose, you also need to ask two street-smart questions: *How much will they owe me on the day they bail?* ($\text{EAD}$), and *After selling whatever collateral they gave me and paying lawyers, how much of that balance is gone for good?* ($\text{LGD}$). Put those three numbers together and you get the classic Expected Loss equation:

$$
\text{EL} = \text{PD} \times \text{EAD} \times \text{LGD}
$$

In plain English, expected loss is simply the probability of default multiplied by the dollar balance exposed at default multiplied by the fraction permanently lost. Notice why contract design matters so much here: while $\text{PD}$ mostly reflects the borrower's financial health, $\text{EAD}$ and $\text{LGD}$ are shaped by *how the loan contract is built*—drawdown rights, covenants, collateral, seniority, and how smoothly the bank can chase recoveries. A $40\%$ $\text{LGD}$ sounds scary, but it barely scratches a bank on a tiny balance; on a ₹$100$ crore exposure, it wipes out ₹$40$ crore of bank capital reserves.

This week unfolds like a detective story in six acts. First, you see why loan *shape* (a fixed term loan vs. a flexible revolving line) completely changes exposure and loss behavior (**7.1**). Next, you unpack the economic and behavioral forces pushing $\text{EAD}$ and $\text{LGD}$ around in good times and recessions (**7.2**). Then you zoom in on modelling $\text{LGD}$—seniority waterfalls, downturn severity, and Basel's Maturity Adjustment for long-term loans (**7.3**)—followed by modelling $\text{EAD}$ through behavioral drawdown ratios, regulatory conversion tables, and staged project loans (**7.4**). Once the models are built, reality hits: missing data, model disagreement, regulation, and business trade-offs (**7.5**). Finally, two hands-on labs test how these estimators behave on simulated portfolios and under population drift (**7.6**).

```mermaid
flowchart LR
    A["7.1 Facility Shape (Term vs. Revolving)"] --> B["7.2 Economic & Behavioural Drivers"]
    B --> C["7.3 LGD & Maturity Adjustment"]
    B --> D["7.4 EAD: LEF, CCF & Staged Loans"]
    C --> E["7.5 Data, Uncertainty & Basel Rules"]
    D --> E
    E --> F["7.6 Simulation & MRM Validation Labs"]
```

---

# 7.1 Term Loans vs. Revolving Credit: Why Contract Shape Sets the Stage

Before modelling anything, credit risk teams draw a crisp boundary around the bank's balance sheet. **Fund-based lending** puts real cash out the door (term loans, short-term loans, cash credits, overdrafts, credit cards). **Non-fund-based lending**—like **letters of credit (LCs)** and **bank/performance guarantees**—sends no cash upfront; it earns fees as an off-balance-sheet **contingent liability** and only turns into a funded loan if the client fails a third party. To bring off-balance-sheet promises into $\text{EAD}$ and **risk-weighted assets ($\text{RWA}$)**, banks multiply them by a **Credit Conversion Factor ($\text{CCF}$)** between $0$ and $1$.

Inside fund-based lending (where "short-term" and "long-term" mean loan *tenure*, not trading positions), three facility types behave very differently:

| Dimension | Short-Term Loans | Long-Term (Term) Loans | Revolving Credit |
| :--- | :--- | :--- | :--- |
| **Maturity** | $\le 1$ year | $> 1$ year (typically $3\text{--}5$ yrs, up to $\sim 10$ yrs) | Multi-year ($\ge 1$ yr; may be *evergreen*) |
| **Purpose** | Temporary working capital (inventory, receivables) | Fixed assets (machinery, plants, expansion) | Ongoing working capital / daily liquidity |
| **Disbursement** | Seasonal cycle | Lump sum upfront (or milestone schedule) | Draw, repay, and redraw up to a sanctioned limit |
| **Pre-Default $\text{EAD}$** | Cyclical within the year | Deterministic decay via amortization | Volatile; spikes sharply under distress |

Examples of revolving facilities include corporate **cash credit (CC)** accounts, **secured overdrafts (OD)**, working capital lines, and retail **credit cards**. Watch out for **evergreen clauses**, which auto-renew a line at maturity without mandatory annual re-underwriting—they quietly let deteriorating borrowers roll past checkpoints until trouble is severe.

## The "Run to Default" and Collateral Dilution

Here is why misclassifying a revolver as a term loan breaks a risk model. On a **fully disbursed term loan**, zero undrawn room remains, so $\text{EAD}$ simply glides down the amortization schedule (remaining principal plus accrued unpaid interest). On a **revolving line**, however, the sanctioned limit splits into **drawn balance** and **undrawn commitment**:

$$
\text{EAD}_{\text{revolving}} = \text{Drawn Amount} + \left(\text{Undrawn Commitment} \times \text{CCF}\right)
$$

In plain English, expected default exposure equals what the borrower owes today *plus* the share of their unused limit they are likely to grab before defaulting. When trouble strikes, both cash-starved firms and strategic defaulters execute a **"run to default,"** pulling down remaining headroom as other lenders vanish. Empirically, $\text{CCF}$ hovers near $0.25$ for strong corporates in calm times but jumps toward $0.85$ during downturns. That creates a nasty bank dilemma: freeze the line too early and you might push a solvent client into default; freeze too late and they drain it right before collapse.

Worse still, pre-default drawdowns spill straight into **$\text{LGD}$**:

$$
\text{LGD} = \frac{\text{EAD} - \text{Net Recovery}}{\text{EAD}} = 1 - \text{Recovery Rate}
$$

In plain English, $\text{LGD}$ is the slice of $\text{EAD}$ not recovered after costs. If an ₹$8$ crore warehouse secures a ₹$20$ crore line, doubling $\text{EAD}$ from ₹$8$ crore to ₹$16$ crore cuts recovery from $100\%$ to $50\%$—lifting $\text{LGD}$ from $0\%$ to $50\%$. Under **Basel III**, this becomes a four-stage compounding drain: corporate distress causes liquidity shortages, drawdowns spike $\text{EAD}$, fixed collateral gets diluted (raising $\text{LGD}$), and higher $\text{PD}$, $\text{EAD}$, and $\text{LGD}$ multiply into unexpected losses that chew through capital buffers.

> [!summary] Worked Example Takeaways (7.1)
> - **Facility Classification:** A $4$-year machinery loan is a term loan (stable/improving collateral coverage); a repeatable working-capital line is revolving ($\text{CCF}$ modeling required).
> - **CCF Sensitivity:** Comparing a $\$5\text{M}$ term loan amortized to $\$4.2\text{M}$ against a $\$5\text{M}$ revolver with $\$2\text{M}$ drawn and $\$3\text{M}$ undrawn shows the revolver's $\text{EAD}$ swings from $\$2.60\text{M}$ ($\text{CCF}=0.20$) to $\$3.95\text{M}$ ($\text{CCF}=0.65$) to $\$4.55\text{M}$ ($\text{CCF}=0.85$)—*overtaking* the term loan under unchecked distress.

Modern banks automate this with **NLP document parsing** (extracting limits, tenures, and evergreen clauses from term sheets), **transactional anomaly detection** (spotting sudden utilization spikes), **dynamic facility-level $\text{CCF}$ models**, and automated capital-charge/officer-alert workflows.

---

# 7.2 What Actually Moves EAD and LGD?

Once you accept that $\text{EAD}$ and $\text{LGD}$ move around, the next headache is obvious: locking them at *origination* constants fails catastrophically in recessions because $\text{PD}$, $\text{EAD}$, and $\text{LGD}$ all surge *together*. Picture a $\$20\text{M}$ revolver backed by a truck fleet. In good times ($\$8\text{M}$ drawn, $65\%$ recovery, $35\%$ $\text{LGD}$), conditional loss is $\$2.8\text{M}$. In a freight slump, the borrower draws to $\$15\text{M}$ while auctioned trucks fetch only $50\%$ ($50\%$ $\text{LGD}$), pushing conditional loss to $\$7.5\text{M}$—more than $2.6\times$ the static estimate.

## What Drives EAD?

Three connected forces move exposure before default:

- **Undrawn Commitments & Moral Hazard:** Solvent borrowers hate paying interest on idle cash, but distressed firms facing insolvency face asymmetric payoffs—emergency cash might save them while the bank absorbs extra downside—so they max out unused lines.
- **The Loan Equivalency Factor ($\text{LEF}$, or $\text{LEQ}$):** An undrawn line is a **borrower drawdown option**. Its expected exercise fraction is $\text{LEF} \in [0, 1]$, plugged into $\text{EAD} \approx \text{Outstandings} + (\text{LEF} \times \text{Undrawn Commitment})$. In this course's working convention, **$\text{LEF}$** is an *internal behavioral* estimate, while **$\text{CCF}$** is the broader/regulatory conversion factor. Empirically, $\text{LEF}$ climbs dramatically down the credit ladder: roughly $10\%$ for **investment-grade corporates** ($\text{BBB-}$ and above), $\sim 40\%$ for **mid-market firms**, and over $80\%$ for **distressed high-yield borrowers** and **retail credit cards**.
- **Covenants vs. Information Asymmetry:** Banks fight back using **loan covenants**—affirmative (report/maintain collateral), negative (don't sell assets or add debt), and financial-ratio limits—which act as the lender's counter-**embedded option** to reprice, demand collateral, or freeze lines. Trouble is, **information asymmetry** gives borrowers a head start: they see cash crunches weeks before quarterly financials arrive and legal teams execute a freeze. Tight covenants plus real-time monitoring pull effective $\text{LEF}$ toward $0$.

*(Takeaway from the 7.2 $\text{LEF}$ example: on a $\$20\text{M}$ line with $\$8\text{M}$ drawn, $\text{EAD}$ moves linearly with $\text{LEF}$—every $+0.10$ bump adds $\$1.2\text{M}$ of exposure with zero change in the ledger balance.)*

## What Drives LGD?

After default, the bank runs a **workout** (restructuring, collections, or court liquidation). Net recovery depends on three forces:

1. **Collateral Quality, Liquidity, and Haircuts:** Liquid assets (cash, government bonds, prime real estate) sell fast near fair value. Specialized machinery or unfinished plants take steep forced-sale discounts called **collateral haircuts** (distinct from debt-restructuring *haircuts* where creditors forgive principal)—and collateral values fall right when defaults peak.
2. **Seniority of the Claim:** Inside the capital structure, a registered **lien** puts **first-lien senior secured** lenders ahead of others (often recovering up to $\sim 80\%$, $\text{LGD} \approx 20\%$). **Junior unsecured** lenders wait behind senior claims and statutory **super-priority** dues (wages, taxes), often recovering just $\sim 10\text{--}20\%$ ($\text{LGD} \approx 80\text{--}90\%$). Same borrower, same loan size, wildly different losses.
3. **Direct and Indirect Workout Costs:** **Gross recovery** is raw sale proceeds; **net recovery** subtracts *direct* expenses (legal fees, auctions, security, administration) and *indirect* opportunity costs. Corporate workouts often drag on **$2$ to $5$ years**, trapping capital and eroding present value—so slow bankruptcy courts inflate $\text{LGD}$, and a smaller certain cash recovery today often beats a larger delayed one.

> [!summary] Worked Example Takeaways (7.2)
> - **Gross vs. Net:** Subtracting $\$0.5\text{M}$ workout costs from $\$6.5\text{M}$ gross proceeds on a $\$10\text{M}$ loan lifts $\text{LGD}$ from $35\%$ (wrong) to $40\%$ (true).
> - **Cycle & Seniority:** A $15$-percentage-point downturn recovery drop ($65\% \to 50\%$) raises dollar loss by $\sim 43\%$, while seniority alone creates a $3\times$ loss gap on identical $\$5\text{M}$ stress exposures ($70\%$ senior secured recovery vs. $10\%$ junior unsecured).

Modern platforms tie these drivers together in a **four-step dynamic ML loop**: (1) predict facility-level $\text{LEF}$ from leverage (e.g., **debt-to-EBITDA**), ratings, and utilization; (2) run segmented recovery models plus **workout text mining** for legal/auction costs; (3) automate covenant tracking (scoring **charge** strength across **syndicated lenders**); and (4) link everything to macro stress so **loan pricing spreads** reflect **tail-risk dynamics**.

---

# 7.3 LGD Modelling: Waterfalls, Downturns, and Maturity Adjustments

To actually put numbers on $\text{LGD}$, banks measure recovery in two different ways depending on whether the debt trades on a market. For **traded corporate bonds**, **Market $\text{LGD}$** uses the bond's price **$\sim 30$ days after default** as a percentage of face (par) value—waiting $\sim 30$ days lets distressed-debt investors step in after forced selling by regulated funds cools off. *(Bond desks also sometimes infer a pre-default **implied market $\text{LGD}$** from yields.)* For **non-traded bank loans**, **Workout (Economic) $\text{LGD}$** sums actual multi-year cash recoveries, deducts direct workout costs, and discounts everything back to default date.

## The Capital Structure Waterfall and Empirical Distribution

In bankruptcy, cash flows down the **capital structure waterfall**: senior tiers must be paid $100\%$ before junior tiers get a cent (shareholders get wiped out first). Historical US corporate bond defaults show recovery dropping steadily down the ladder:

| Bond Seniority Tier | Avg. Recovery Rate | Implied Avg. $\text{LGD}$ |
| :--- | :---: | :---: |
| **Senior Secured** | $52.2\%$ | $47.8\%$ |
| **Senior Unsecured** | $37.2\%$ | $62.8\%$ |
| **Senior Subordinated** | $31.0\%$ | $69.0\%$ |
| **Subordinated** | $31.4\%$ | $68.6\%$ |
| **Junior Subordinated** | $24.7\%$ | $75.3\%$ |

*(The tiny $0.4\text{ pp}$ blip between Senior Subordinated and Subordinated is finite-sample noise.)* Lower tiers compensate investors with wider **credit spreads** (excess yield over a matching government bond—not to be confused with dealer bid–ask spreads). Also notice a classic banking quirk: averages hide a **bimodal (U-shaped) workout $\text{LGD}$ distribution** clustering near **$0\%$** (strong collateral and **cures**—borrowers hitting the $90$-day default mark who later catch up) and near **$100\%$** (uncollateralized wiped-out estates).

*(In the 7.3 waterfall example, holding $\$10\text{M}$ each in senior secured, senior unsecured, and subordinated bonds of the same defaulted issuer yields a blended $\text{LGD}$ of $\sim 59.7\%$—yet seniority alone creates a $20.8\text{ pp}$ gap between the secured and subordinated tranches.)*

## Cyclicality, Downturn LGD, and Basel's Maturity Adjustment

Empirically, **default rates and recovery rates move strongly in opposite directions**: recessions flood auctions with distressed assets just when buyers disappear. On **non-investment-grade (high-yield)** bonds worth ₹$100$ crore, moving from a benign year ($1\%$ default, $45\%$ $\text{LGD}$ $\to$ ₹$0.45$ Cr loss) to a severe recession ($10\%$ default, $70\%$ $\text{LGD}$ $\to$ ₹$7.00$ Cr loss) multiplies expected loss **$15.56$-fold**. Calibrating on recent booms creates a **pro-cyclical trap**, so while banks track **Through-the-Cycle (TTC)** $\text{LGD}$ internally, Basel mandates **Downturn $\text{LGD}$** anchored to peak-recession recovery lows.

> [!warning] Four LGD Myths to Never Write in an Exam
> 1. $\text{LGD}$ is **not** constant across the business cycle.
> 2. Senior secured loans do **not** have $0\%$ $\text{LGD}$ (haircuts and workout costs leave $\sim 48\%$ average bond loss).
> 3. Unsecured debt does **not** automatically mean $100\%$ $\text{LGD}$ (historical corporate averages recover **$20\text{--}40\%$**).
> 4. Maturity adjustments are **not** negligible—longer tenors can lift regulatory capital by **$> 50\%$**.

Why does maturity lift capital even when $1$-year $\text{PD}$, $\text{EAD}$, and $\text{LGD}$ are identical? Two reasons: longer exposure to distress, and **credit migration risk**. If a $5$-year $\text{AAA}$ loan gets downgraded to $\text{BBB}$ next year, **mark-to-market** repricing at wider credit spreads hurts far more than on a $1$-year loan about to mature. Under **Basel II IRB**, Risk-Weighted Assets embed a **Maturity Adjustment ($\text{MA}$)** multiplier:

$$
\text{RWA} = 12.5 \times \text{EAD} \times \text{LGD} \times (\text{WCDR} - \text{PD}) \times \text{MA}
$$

$$
\text{MA} = \frac{1 + (M - 2.5) \times b}{1 - 1.5 \times b}, \qquad b = \left[0.11852 - 0.05478 \times \ln(\text{PD})\right]^2
$$

In plain English, $12.5$ ($= 1/0.08$) converts unexpected-loss capital ($\text{WCDR} - \text{PD}$ captures crisis default surge above expected $\text{PD}$) onto an $8\%$ $\text{RWA}$ base, and $\text{MA}$ scales it upward for effective maturity $M$ using a KMV-calibrated slope $b$ (with decimal $\text{PD}$). Two exam-favorite properties fall right out:
- **At $M = 1$ year, $\text{MA} = 1.0$**, and above $1$ year it grows **linearly** in $M$.
- **Inverse $\text{PD}$ sensitivity:** Better-rated (lower-$\text{PD}$) borrowers get a *larger* relative $\text{MA}$ uplift because an $\text{AAA}$ firm has far more room to fall than a $\text{BBB}$ firm. *(Their total dollar $\text{RWA}$ is still far smaller because $\text{WCDR} - \text{PD}$ is tiny.)*

In the 7.3 worked example, an A-rated corporate loan ($\text{PD} = 0.001$) at $M = 2.5$ years yields $b \approx 0.247$ and $\text{MA} \approx 1.59$—**$59\%$ more capital** purely from multi-year migration risk!

Modern banks stitch this into a **seven-step $\text{LGD}$ workflow**: assign seniority baseline $\to$ adjust for collateral liquidity and **Loan-to-Value ($\text{LTV}$)** (the buffer is the *collateral margin*) $\to$ calibrate Downturn $\text{LGD}$ $\to$ apply $\text{MA}$ $\to$ model workout costs and duration with **survival analysis** (since open cases are **right-censored**—dropping them biases duration downward!) $\to$ monitor collateral with **Automated Valuation Models (AVMs)** $\to$ deploy facility-level tree/boosting models under stress.

---

# 7.4 EAD Modelling: Behavioural LEF, Regulatory CCF, and Staged Loans

With $\text{LGD}$ in hand, the bank still needs a disciplined way to forecast $\text{EAD}$ on revolving and off-balance-sheet facilities. You can do it in two ways: learn borrower behavior from your own default history (**behavioural $\text{LEF}$**), or plug into a regulator's lookup table (**regulatory $\text{CCF}$**).

## Behavioural LEF vs. Regulatory CCF

In the behavioural approach, analysts look backward at **historical cohorts of defaulted borrowers**, comparing utilization at an earlier observation date ($a\%$) against utilization at default ($b\%$):

$$
\text{LEF} = \frac{b\% - a\%}{100\% - a\%}
$$

In plain English, $\text{LEF}$ asks: *"Of the unused credit cushion they still had ($100\% - a\%$), what fraction did they burn through before defaulting ($b\% - a\%$)?*" For a fixed limit, this equals the dollar-drawdown ratio. *(Watch the edge case: when $a\%$ is near $100\%$, the denominator shrinks toward zero and minor accrued interest blows up the ratio, so systems segment or clip extremes.)* In the 7.4 example, jumping from $30\%$ to $90\%$ utilization gives $\text{LEF} = 60/70 \approx 85.7\%$.

Smaller banks lack deep default archives, and supervisors want comparability across institutions—so Basel also defines standardized **Credit Conversion Factors ($\text{CCF}$)** converting undrawn limits into an on-balance-sheet **credit equivalent** ($\text{EAD} = \text{Drawn} + \text{CCF} \times \text{Undrawn}$, then $\text{RWA} = \text{EAD} \times \text{Risk Weight}$).

| Feature | Behavioural Model ($\text{LEF}$) | Regulatory Table ($\text{CCF}$) |
| :--- | :--- | :--- |
| **Data Basis** | Bank's historical pre-default utilization records | Fixed supervisory percentages by facility type |
| **Granularity** | Borrower rating, quality, and facility behavior | Uniform within each facility class |
| **Basel Scope** | **Advanced IRB** (needs approval & floors) | **Standardised Approach** (and IRB benchmark/floor) |
| **Trade-off** | Higher precision; heavy data & validation cost | Simple & auditable; ignores borrower behavior |

*(In the 7.4 cash-credit example, ₹$250$L limit with ₹$150$L drawn at $20\%$ $\text{CCF}$ gives ₹$20$L undrawn credit equivalent and ₹$170$L total $\text{EAD}$.)*

## Don't Blindly Multiply by CCF: Staged Disbursements

Automated $\text{EAD}$ pipelines make a classic expensive mistake on **project finance term loans**. Here the overloaded word **tranche** means a *milestone-gated disbursement stage* (not a bond seniority slice). Future stages stay locked until milestones pass and the **bank approves**—meaning the *bank* holds the embedded option, not the borrower. So $\text{CCF}$ applies **only to the active stage's undrawn headroom**; locked stages get **$0\%$ conversion**.

> [!example] Staged Project Loan Takeaway (7.4)
> On a ₹$700$ Cr project loan where only Stage 1 (₹$150$ Cr limit, ₹$50$ Cr drawn) is active and Stages 2–3 (₹$550$ Cr) are bank-gated, a $20\%$ $\text{CCF}$ gives **₹$70$ Cr** true $\text{EAD}$—versus **₹$180$ Cr** if you naively apply $\text{CCF}$ to the full sanction (an overstatement of **₹$110$ Cr**, $> 2.5\times$!).

Modern $\text{EAD}$ stacks layer **time-series/sequence models** (tracking drawdown velocity), **NLP contract validation** (spotting bank-gated tranches inside PDFs), and **explainability tools** to satisfy supervisors under Advanced IRB.

---

# 7.5 Real-World Friction: Data Quality, Model Uncertainty, and Regulation

On paper, $\text{EL} = \text{PD} \times \text{EAD} \times \text{LGD}$ looks effortless. In real banks, all three inputs are noisy and suffer a **temporal disconnect**—models are trained on *past* cycles (e.g., 2015–2019 predicting $30\%$ $\text{LGD}$) while losses land in unforeseen shocks (e.g., 2020 realizing $55\%$ $\text{LGD}$). Worse, multiplying separate averages assumes independence ($\mathbb{E}[XYZ] = \mathbb{E}[X]\mathbb{E}[Y]\mathbb{E}[Z]$), which collapses in systemic crises when all three spike simultaneously.

## 1. Data Quality and MNAR Proxy Bias

Data quality—not fancy algorithms—is the binding constraint:
- **$\text{PD}$:** Needs consistent default definitions ($\ge 90$ DPD or unlikely-to-pay); hurt by **low-default portfolios** and **$1\text{--}3\%$ class imbalance**.
- **$\text{EAD}$:** Needs time-stamped draws and mid-year **limit revisions** (separating borrower draws from bank cuts) across legacy IT silos.
- **$\text{LGD}$:** Hurt by manual regional workout logs and **right-censoring** (open $2\text{--}5$ year court cases).

Never patch missing collateral with benign industry averages! Banking missingness is **Missing Not at Random (MNAR)**: clean files belong to prime assets, while missing files hide distressed, disputed, specialized collateral. In the 7.5 audit example ($500$ loans: $350$ clean at $35\%$ $\text{LGD}$, $150$ missing imputed with a $30\%$ proxy whose *true* $\text{LGD}$ was $50\%$), proxy substitution reported $33.5\%$ instead of $39.5\%$—a **$6.0\text{ pp}$ understatement** ($\sim 15.2\%$ shortfall in provisions and capital).

## 2. Model Uncertainty: TTC vs. PIT

Even clean data yields different answers across valid model families. **Empirical rating/regression models** produce smooth, backward-looking **Through-the-Cycle (TTC)** $\text{PD}$s; **market-based models** extract jumpy **Point-in-Time (PIT)** $\text{PD}$s from **bond credit spreads**, **CDS spreads**, and equity volatility *(spreads are quoted in **basis points**: $1\% = 100\text{ bps}$)*. In the 7.5 XYZ Inc. crisis example, empirical BB $\text{PD}$ sat at $1.5\%$ while a $300 \to 500\text{ bps}$ bond-spread jump implied $8.0\%$ PIT $\text{PD}$. Why the $6.5\text{ pp}$ gap? Ratings *lag* deterioration, while bond spreads *overshoot* because they mix default risk with **liquidity and risk-aversion premia**. Banks reconcile this with **regime-aware ensembles** (consensus $\sim 3.0\%$), backed up by **frontline branch intelligence**—updated balance sheets, **stock statements** (certified inventory/receivables on cash credits), and swift covenant enforcement.

## 3. Basel Tiers, RAROC, and XAI Governance

Two parallel rulebooks govern these models: **Basel capital adequacy** (equity cushions for *unexpected* losses) and **Expected Credit Loss ($\text{ECL}$) accounting** like **IFRS 9** (upfront profit **provisioning** for *expected* losses). Both enforce **regulatory floors** and **backtesting**.

| Parameter / Cost | Standardised | Foundation IRB (F-IRB) | Advanced IRB (A-IRB) |
| :--- | :--- | :--- | :--- |
| **$\text{PD}$** | External ratings / fixed weights | Internal (floored) | Internal (floored) |
| **$\text{LGD}$** | Implicit in risk weights | Supervisory fixed | Internal (**Downturn $\text{LGD}$**) |
| **$\text{EAD}$ / $\text{CCF}$** | Supervisory table | Supervisory fixed | Internal (behavioral) |
| **Maturity ($M$)** | Not separately modeled | Supervisory fixed | Internal |
| **Governance Cost** | Low | Moderate | High (approval, floors, backtesting) |

Because A-IRB is expensive, banks guide modelling depth with **$\text{RAROC}$** (Risk-Adjusted Return on Capital: revenue minus funding, operating costs, and $\text{EL}$, all divided by **economic capital**) against shareholders' **hurdle rate**. A vault-secured **gold loan** ($60\text{--}70\%$ $\text{LTV}$) barely justifies complex ML; multi-hundred-crore corporate or long-dated housing loans under A-IRB do.

Finally, black-box accuracy won't clear regulators. Modern governance balances **accuracy vs. interpretability** through **four automated pillars**: (1) **pre-model data quality screening**, (2) **ensemble uncertainty quantification**, (3) **Explainable AI** (e.g., **SHAP** checking monotonic causal sense), and (4) **automated backtesting and model drift alerts** (e.g., flagging two consecutive quarters above upper control bounds).

---

# 7.6 Applied Labs: Simulation and Two-Model Validation

Two Python labs tie everything together—first building $\text{CCF}$ and economic $\text{LGD}$ estimators, then stress-testing two $\text{PD}$ models under population drift.

## Lab 1: CCF Regression and Economic (Discounted) LGD

Working on `revolving_facilities_ead.csv` ($1{,}200$ revolving lines, **$130$ defaults** or $\sim 10.8\%$), the lab computes realized $\text{CCF}$ **strictly on defaulted accounts** (non-defaulters have no default-day balance) and **clips it to $[0, 1]$** to absorb paydowns (negative ratios) and penalties or bank limit cuts (ratios $> 1$). Mean realized $\text{CCF}$ was **$0.141$ ($14.1\%$)**, yet fitting univariate OLS against `utilization_pre_default` produced a dismal out-of-sample **test $R^2 = -0.102$**—worse than predicting the constant mean! Lesson: a static snapshot misses drawdown velocity, rating migrations, covenant pressure, and macro stress.

Next, on `defaulted_accounts_recovery_cashflows.csv` ($400$ defaults), the lab compares **undiscounted (nominal) $\text{LGD}$** against **economic (discounted) $\text{LGD}$** using annual discount rate $r = 9\%$ and a single-payment timing proxy $t_i = \text{months\_to\_final\_recovery}_i$ (real systems discount every individual cash flow on its exact date). Mean **undiscounted $\text{LGD}$ was $76.8\%$** versus **economic $\text{LGD}$ of $79.4\%$**—a **$+2.6\text{ pp}$ jump** strictly from time-value discounting. For $t_i > 0$ and $r > 0$, economic $\text{LGD}$ is mathematically guaranteed $\ge$ undiscounted $\text{LGD}$, with the widest gap on slow, drawn-out workouts.

## Lab 2: Independent MRM Validation (Logistic Regression vs. Random Forest)

An independent **Model Risk Management (MRM)** team benchmarks a smooth **Logistic Regression** (`max_iter=1000`) against a depth-capped **Random Forest** (`n_estimators=300`, `max_depth=6`) on eight retail features (including `credit_utilization`, `delinquencies_24m`, and `dti_ratio`), moving from a development sample to a drifted current sample using **three pillars**:

| Validation Pillar | What It Measures | Key Rule / Threshold |
| :--- | :--- | :--- |
| **1. Input Drift ($\text{PSI}$)** | Feature shift across $10$ dev quantile bins (floored at $10^{-4}$); symmetric KL/Jeffreys divergence ($\ge 0$) | $< 0.10$ **STABLE**; $0.10\text{--}0.25$ **WATCH**; $\ge 0.25$ **SIGNIFICANT SHIFT** |
| **2. Discrimination ($\Delta\text{AUC}$)** | Rank-order decay: $\text{AUC}_{\text{dev}} - \text{AUC}_{\text{cur}}$ | Exposes overfitting when drift hits top Random Forest splits |
| **3. Calibration (Exact Binomial Test)** | Portfolio accuracy: $H_0: p_{\text{true}} = \bar{p}$ vs. observed defaults $k$ of $n$ | $p > 0.05$ passes; $p \le 0.05$ flags systematic under- or over-prediction |

Why test calibration separately? Because **$\text{AUC}$ only measures ranking**—halving every predicted $\text{PD}$ leaves $\text{AUC}$ untouched while wrecking capital! So under drift, MRM often grants **interim recertification** to a well-calibrated, stable model over a slightly higher-$\text{AUC}$ rival that fails calibration (which may still be rescued by post-hoc **recalibration**).

Before *full* production sign-off, MRM adds **four more checks**: **score-level $\text{PSI}$** (catching compounding multi-feature shifts), **granular bucket-level calibration** (reliability diagrams, **Hosmer–Lemeshow**, **Brier score**—so tail errors can't cancel out in a portfolio average), **correlated defaults / macro stress testing** (the binomial test assumes i.i.d. defaults), and **explainability, fairness, and governance controls** (SHAP signs, floors, documentation, live alerts).

*(Up next in Week 8: shifting from bespoke corporate facilities to standardized high-volume **retail credit**—scorecards, $\text{WoE}/\text{IV}$, $\text{PDO}$, bureaus, and reject inference.)*

---

# Exam Cheat Sheet: Key Points to Write

## Key Terms & Plain-English Meanings

| Term / Acronym | Plain-English Meaning |
| :--- | :--- |
| **$\text{EL} = \text{PD} \times \text{EAD} \times \text{LGD}$** | Expected dollar loss = default probability × exposed balance at default × permanent loss share. |
| **Fund-Based vs. Non-Fund-Based** | Direct cash lending on balance sheet vs. off-balance-sheet contingent guarantees (LCs, bank guarantees). |
| **$\text{CCF}$ vs. $\text{LEF}$ ($\text{LEQ}$)** | Fraction of undrawn headroom converted to debt at default. Working convention: $\text{LEF}$ = internal behavioral; $\text{CCF}$ = regulatory/broader. |
| **Evergreen Clause** | Auto-renewal feature on revolving lines that skips annual re-underwriting reviews. |
| **Market vs. Workout (Economic) $\text{LGD}$** | Bond price $\sim 30$ days post-default vs. discounted multi-year net cash recoveries on non-traded bank loans. |
| **Downturn $\text{LGD}$** | Peak-recession $\text{LGD}$ mandated by Basel to avoid boom-time under-capitalization (pro-cyclicality). |
| **Maturity Adjustment ($\text{MA}$)** | Basel II IRB multiplier capturing multi-year credit migration / mark-to-market risk ($\text{MA}=1$ at $M=1$). |
| **MNAR Proxy Bias** | Systematic understatement caused by replacing missing distressed collateral files with benign averages. |
| **TTC vs. PIT** | Smooth, backward-looking Through-the-Cycle ratings vs. fast-moving Point-in-Time market signals (bond/CDS spreads). |
| **$\text{RAROC}$ & Hurdle Rate** | Risk-adjusted return on economic capital compared against shareholders' target ROE. |
| **$\text{PSI}$** | Symmetric KL divergence measuring feature/score drift ($<0.10$ stable, $0.10\text{--}0.25$ watch, $\ge 0.25$ shift). |
| **Exact Binomial Back-Test** | Checks whether realized default count matches portfolio-average predicted $\text{PD}$ ($p > 0.05$ passes). |

## If Asked in the Exam

1. **"Compare Term Loans and Revolving Credit for $\text{EAD}$ and $\text{LGD}$."**
   Hit amortization decay vs. "run to default," undrawn commitments × $\text{CCF}$/$\text{LEF}$, evergreen risk, the bank's freeze-too-early vs. freeze-too-late dilemma, and **collateral dilution** spilling into $\text{LGD}$ under Basel III.
2. **"Explain the key drivers of $\text{LGD}$ and why Basel mandates Downturn $\text{LGD}$."**
   Cover collateral quality/liquidity/forced-sale haircuts, seniority waterfall & liens (plus super-priority claims), direct vs. indirect workout costs (2–5 yr duration, discounting), bimodal distribution (cures near $0\%$, wiped-out unsecured near $100\%$), and negative default–recovery correlation causing the pro-cyclical trap.
3. **"Explain the Basel II Maturity Adjustment ($\text{MA}$) and its properties."**
   Contrast horizon risk vs. **credit migration / mark-to-market spread widening**. Quote $\text{MA}$ formula, explain $12.5$ ($=1/0.08$) and $\text{WCDR} - \text{PD}$, and state both key properties: $\text{MA}(1)=1.0$ (linear in $M$), and higher *relative* $\text{MA}$ for lower-$\text{PD}$ borrowers (while total dollar $\text{RWA}$ stays smaller).
4. **"Compare Behavioural $\text{LEF}$ vs. Regulatory $\text{CCF}$—and handle Staged Disbursements."**
   Give the formula $\text{LEF} = (b\% - a\%)/(100\% - a\%)$ + edge case ($a\% \to 100\%$), draw the Standardised vs. A-IRB trade-off table, and stress that **bank-gated project-finance tranches** get **$0\%$ $\text{CCF}$**.
5. **"Discuss data quality, model uncertainty, and MRM validation for credit risk models."**
   Hit temporal disconnect + breakdown of independence, MNAR proxy bias + right-censoring (survival analysis), TTC vs. PIT divergence (regime-aware ensembles), Basel tiers + IFRS 9 + $\text{RAROC}$ + 4 XAI pillars (SHAP, drift alerts), and Lab 2's 3 pillars ($\text{PSI}$, $\Delta\text{AUC}$, exact binomial) plus the 4 extra sign-off checks.

## Common Traps to Avoid

- **Equating sanctioned limit with $\text{EAD}$—or applying $\text{CCF}$ to locked project tranches:** Only *active* undrawn headroom under the borrower's control gets converted.
- **Treating senior secured $\text{LGD} = 0\%$ or unsecured $\text{LGD} = 100\%$:** Haircuts and workout costs keep secured losses substantial ($\sim 48\%$ on bonds), while estate liquidations still recover $20\text{--}40\%$ on unsecured debt.
- **Mixing up *gross* vs. *net* recovery (or undiscounted vs. economic $\text{LGD}$):** Always deduct direct workout costs *and* discount delayed cash flows; dropping open workouts (right-censoring) biases $\text{LGD}$ downward.
- **Confusing $\text{AUC}$ with calibration:** High $\text{AUC}$ only means good ranking; systematic probability bias still breaks $\text{EL}$ and capital, which is why exact binomial (and bucket-level) back-testing is mandatory.
