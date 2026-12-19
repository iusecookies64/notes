# 7.1 Types of Exposures: Term Loans vs. Revolving Credit

Week 6 developed estimation methods for the **Probability of Default ($\text{PD}$)**—the likelihood that a borrower fails to meet contractual debt obligations over a one-year horizon. Completing the expected credit loss calculation requires determining both the unpaid balance on the date of default and the permanent loss severity incurred after collateral recovery. This module traces credit exposure and recovery across facility contract taxonomy (Section 7.1), dynamic behavioral and contractual drivers (Section 7.2), formal $\text{LGD}$ modeling and the Basel II Maturity Adjustment (Section 7.3), behavioral and regulatory $\text{EAD}$ modeling (Section 7.4), data, model-uncertainty, and regulatory constraints (Section 7.5), and applied simulation and validation labs (Section 7.6).

Together with $\text{PD}$, **Exposure at Default ($\text{EAD}$)** and **Loss Given Default ($\text{LGD}$)** form the Expected Loss ($\text{EL}$) equation:

$$
\text{EL} = \text{PD} \times \text{EAD} \times \text{LGD}
$$

- **$\text{PD} \in [0, 1]$ (Probability of Default):** Estimated probability of default within the risk horizon (conventionally $1$ year).
- **$\text{EAD} \ge 0$ (Exposure at Default):** Total monetary obligation (unpaid principal plus accrued unpaid interest) owed by the borrower at the moment of default.
- **$\text{LGD} \in [0, 1]$ (Loss Given Default):** Dimensionless fraction of $\text{EAD}$ permanently lost after collateral liquidation, partial recoveries, and workout expenses.

Economic loss depends on $\text{EAD}$ before $\text{LGD}$ scales it: a $40\%$ $\text{LGD}$ is negligible on a trivial balance yet erodes ₹$40$ crore of bank **capital reserves** (shareholders' equity buffers absorbing unexpected losses to protect depositors) on a ₹$100$ crore exposure. Whereas $\text{PD}$ depends primarily on borrower creditworthiness, $\text{EAD}$ and $\text{LGD}$ are governed heavily by **contract design**—drawdown rights, covenant controls, collateral protection, and macroeconomic liquidity.

## Fund-Based vs. Non-Fund-Based Lending

In banking, the term *credit* is overloaded across borrowing capacity (a *credit facility*), counterparty default danger (*credit risk*), and double-entry bookkeeping entries. Here, a **credit facility** is any contractual arrangement under which a bank provides or commits funding. Credit facilities split along a foundational balance-sheet boundary:

> [!abstract] Definition: Fund-Based vs. Non-Fund-Based Credit Exposures
> - **Fund-Based Lending:** Credit facilities involving an immediate or flexible direct cash outflow from the bank's balance sheet to the borrower (short-term loans, term loans, cash credits, overdrafts, and revolving credit lines).
> - **Non-Fund-Based Lending:** Off-balance-sheet commitments—such as **letters of credit (LCs)** and **bank guarantees (performance guarantees)**—involving no upfront cash disbursement at origination, generating fee income, and converting into a fund-based exposure only as a **contingent liability** if the client defaults on an obligation to a third party.

In an LC or performance guarantee, no cash leaves the bank at inception; the contract sits **off the balance sheet** as a **contingent liability** (a payment obligation triggered by a counterparty's failure). If the client becomes insolvent when a supplier invoice falls due or defaults on a guaranteed contract, the bank must pay the third party directly, converting the off-balance-sheet promise into a funded defaulted exposure. To incorporate this latent exposure into $\text{EAD}$ and **risk-weighted assets ($\text{RWA}$)** (risk-scaled exposures determining mandatory regulatory capital), banks multiply the commitment by a **Credit Conversion Factor ($\text{CCF}$)** $\in [0, 1]$ representing the expected fraction converting into funded debt upon default. The remainder of this module focuses primarily on fund-based facilities, whose live balances drive $\text{RWA}$ directly.

## Classification of Fund-Based Facilities by Tenure and Flexibility

Credit risk systems classify fund-based facilities along four structural dimensions: **maturity horizon**, **disbursement mechanism**, **primary repayment source**, and **pre-default exposure behavior**. *(Here, short-term and long-term refer to loan **tenure**—contract duration—rather than financial-market short or long trading positions.)*

1. **Short-Term Loans:** Original maturities of **$\le 1$ year**, financing temporary **working capital** across the cash-conversion cycle of **inventory** and **accounts receivable**. Repayment derives from converting **current assets** (assets convertible to cash within one year) into cash, typically secured against those current assets or supplementary **collateral securities**.
2. **Long-Term Loans (Term Loans):** Original maturities **$> 1$ year** (typically **$3$ to $5$ years**, up to $\sim 10$ years in corporate books), financing **non-current fixed assets** (machinery, plants, capacity expansion). Disbursed upfront as a lump sum (or along predefined milestone tranches), principal and interest are repaid via a fixed **amortizing schedule** (periodic installments reducing principal deterministically) out of projected operating cash flows.
3. **Revolving Credit Facilities:** Multi-year commitments ($\ge 1$ year) including corporate **cash credit (CC)** accounts (Indian/Commonwealth working-capital accounts backed by inventory and receivables), **secured overdrafts (OD)** (collateralized permission to draw a current account negative up to a floor), working capital lines, and retail **credit cards**. Up to a **sanctioned credit limit**, the borrower repeatedly draws, repays, and redraws cash, paying interest strictly on the **current balance** drawn each day. Some revolving lines carry **evergreen clauses** providing automatic renewal at maturity unless terminated by notice.

> [!warning] The Risk of Evergreen Revolving Facilities
> An **evergreen** revolving facility exposes the bank to higher default risk than term loans and periodically reviewed credit lines because automatic rollover bypasses mandatory annual re-underwriting checkpoints, obscuring gradual solvency deterioration until distress becomes severe.

| Structural Dimension | Short-Term Loans | Long-Term (Term) Loans | Revolving Credits |
| :--- | :--- | :--- | :--- |
| **Maturity Horizon** | $\le 1$ year | $> 1$ year (typically $3\text{--}5$ yrs, up to $\sim 10$ yrs) | Multi-year commitment ($\ge 1$ year; may be evergreen) |
| **Primary Purpose** | Temporary working capital (inventory, receivables) | Fixed assets, expansion, modernization | Ongoing day-to-day working capital / liquidity |
| **Disbursement Mechanism** | Drawn for seasonal cycle | Fully disbursed upfront (or fixed schedule) | Continuous draw, repay, and redraw up to limit |
| **Primary Repayment Source** | Conversion of current assets to cash | Projected operating cash flows (amortizing) | Operational cash inflows |
| **Pre-Default Exposure Path** | Cyclical within annual window | Predictable deterministic decay | Volatile; spikes sharply under financial distress |

## Why Facility Structure Dictates Both EAD and LGD

Misclassifying a revolving line as a term loan distorts risk estimates because pre-default exposure trajectories diverge fundamentally.

For a **fully disbursed term loan**, zero undrawn headroom remains after origination; scheduled repayments reduce principal deterministically down the **amortization table**. Default exposure equals remaining principal plus **accrued interest** (interest earned since the last payment date and unpaid at default):

$$
\text{EAD}_{\text{term loan}} \approx \text{Outstanding Principal} + \text{Accrued Interest}
$$

For a **revolving credit facility**, the **sanctioned limit** partitions into the **drawn balance** (funded debt) and the **undrawn commitment** ($\text{Sanctioned Limit} - \text{Drawn Balance}$). Under financial distress, borrowers exhibit a **"run to default"**: both liquidity-strained firms bridging delayed receivables and strategic defaulters (or distressed credit cardholders) draw aggressively on remaining undrawn headroom as external credit access vanishes. This creates a real-time bank dilemma: freezing a working-capital line prematurely can push a solvent client facing temporary liquidity delays into default, whereas delaying allows the borrower to exhaust the limit just prior to insolvency.

Consequently, revolving $\text{EAD}$ adds the current balance to the expected pre-default drawdown scaled by the **Credit Conversion Factor ($\text{CCF}$)**:

$$
\text{EAD}_{\text{revolving}} = \text{Drawn Amount} + \left(\text{Undrawn Commitment} \times \text{CCF}\right)
$$

where $\text{CCF} \in [0, 1]$ is the expected fraction of undrawn room converted to funded debt before default. Empirically, $\text{CCF}$ varies strongly with credit conditions—averaging near $0.25$ for high-quality corporates in benign periods and surging toward $0.85$ during severe downturns or distress.

Pre-default drawdowns also spill directly into **$\text{LGD}$**:

$$
\text{LGD} = \frac{\text{EAD} - \text{Net Recovery}}{\text{EAD}} = 1 - \text{Recovery Rate}
$$

where $\text{Recovery Rate} = \frac{\text{Net Recovery}}{\text{EAD}}$. On a term loan, amortization shrinks $\text{EAD}$ relative to fixed collateral, stabilizing or improving coverage. On a revolving line backed by fixed collateral (e.g., an ₹$8$ crore warehouse securing a ₹$20$ crore facility), doubling $\text{EAD}$ from ₹$8$ crore to ₹$16$ crore immediately halves recovery ($8/16 = 50\%$) and drives $\text{LGD}$ from $0\%$ to $50\%$. Under **Basel III**, this produces a compounding four-stage capital drain:
1. Corporate distress triggers acute liquidity shortages.
2. Pre-default drawdowns on revolving lines spike $\text{EAD}$ ("run to default").
3. Larger $\text{EAD}$ dilutes fixed collateral coverage, elevating $\text{LGD}$ simultaneously.
4. Elevated $\text{PD}$, $\text{EAD}$, and $\text{LGD}$ multiply into severe **unexpected losses** that erode regulatory capital buffers.

> [!warning] Three Common Credit Risk Misconceptions
> 1. **Facility commitment does not equal exposure:** The sanctioned limit acts as an approximate ceiling (barring over-limit interest/fees); expected $\text{EAD}$ depends on both drawn balance and $\text{CCF}$-weighted undrawn commitments.
> 2. **Revolving credits are not inherently riskier merely due to flexibility:** Elevated exposure risk stems specifically from behavioral drawdowns under distress and unmonitored evergreen rollovers, not flexibility itself.
> 3. **$\text{EAD}$ is not static:** Exposure evolves dynamically along amortization schedules for term loans and liquidity-driven drawdown trajectories for revolving lines.

> [!example] Example: Classifying Credit Facilities by Type
> A manufacturing company approaches a bank for two distinct credit facilities:
> - **Facility A:** A $4\text{-year}$ loan to purchase specialized manufacturing machinery, to be repaid from the firm's projected operating cash flows.
> - **Facility B:** A flexible working capital line that the company can draw and repay repeatedly over the year as its inventory and receivables cycle turns over.
>
> Classify both facilities and explain why accurate classification is essential for risk modeling.

**Solution:**
- **Facility A** carries an original maturity $> 1$ year ($4$ years), finances a non-current fixed asset (machinery), and amortizes out of operating cash flows; it is a **long-term (term) loan**. Fully disbursed upfront with zero undrawn capacity, its $\text{EAD}$ decays deterministically down the amortization schedule while collateral coverage remains stable or strengthens.
- **Facility B** permits continuous draw, repayment, and redrawal across the working-capital cycle; it is a **revolving credit facility**. Its exposure separates into drawn balance and undrawn commitment, requiring behavioral or $\text{CCF}$-based $\text{EAD}$ modeling and collateral-dilution adjustments to $\text{LGD}$. Misclassifying Facility B as a term loan understates both $\text{EAD}$ and $\text{LGD}$ during distress. $\blacksquare$

> [!example] Example: Divergent EAD Behaviour and CCF Sensitivity Across Facility Types
> A bank extends two $\$5\text{ million}$ credit facilities to two different corporate borrowers entering financial distress:
> - **Borrower A** holds a fully disbursed term loan whose principal has amortized down to an outstanding balance of $\$4.2\text{ million}$.
> - **Borrower B** holds a $\$5\text{ million}$ revolving credit line with $\$2\text{ million}$ currently drawn and $\$3\text{ million}$ undrawn.
>
> 1. Compute $\text{EAD}$ for both borrowers assuming a calibrated $\text{CCF}$ of $0.65$ for Borrower B.
> 2. Evaluate the sensitivity of Borrower B's $\text{EAD}$ if accelerating distress drives $\text{CCF}$ up to $0.85$, versus if strict covenant monitoring suppresses $\text{CCF}$ down to $0.20$.

**Solution:**
1. **Baseline $\text{EAD}$ Comparison:**
   - **Borrower A (Term Loan):** With zero undrawn commitment (and ignoring unstated accrued interest), exposure equals the amortized balance:
     $$
     \text{EAD}_A = \$4.20\text{ million}
     $$
   - **Borrower B (Revolving Credit, $\text{CCF} = 0.65$):**
     $$
     \begin{aligned}
     \text{EAD}_B &= \$2.0\text{M} + (\$3.0\text{M} \times 0.65) \\
     &= \$2.0\text{M} + \$1.95\text{M} = \$3.95\text{ million}
     \end{aligned}
     $$
     Borrower B's expected default exposure nearly doubles its $\$2.0\text{M}$ ledger balance.
2. **$\text{CCF}$ Sensitivity on Borrower B:**
   - **Accelerating distress ($\text{CCF} = 0.85$):**
     $$
     \text{EAD}_B = \$2.0\text{M} + (\$3.0\text{M} \times 0.85) = \$2.0\text{M} + \$2.55\text{M} = \$4.55\text{ million}
     $$
   - **Strict covenant monitoring ($\text{CCF} = 0.20$):**
     $$
     \text{EAD}_B = \$2.0\text{M} + (\$3.0\text{M} \times 0.20) = \$2.0\text{M} + \$0.60\text{M} = \$2.60\text{ million}
     $$
   Under unchecked distress ($\text{CCF} = 0.85$), Borrower B's $\text{EAD}$ surpasses Borrower A's term loan ($\$4.55\text{M} > \$4.20\text{M}$) despite carrying under half the current drawn balance. Tight monitoring lowers $\text{EAD}_B$ by $\$1.95\text{M}$, demonstrating the capital sensitivity of $\text{CCF}$ calibration. $\blacksquare$

## Applied AI and Machine Learning for Exposure Classification and Monitoring

Managing thousands of bespoke corporate credit contracts and daily transaction flows requires automated pipelines:
- **NLP Document Parsing:** Named entity recognition and semantic parsing extract sanctioned limits, tenures, evergreen clauses, and collateral terms from credit agreements and **term sheets** (pre-contractual summary outlines), routing facilities into the correct term or revolving pipeline.
- **Transactional Anomaly Detection:** Learns baseline monthly drawdown distributions to flag utilization surges (e.g., jumping from $\$50{,}000$ to $\$200{,}000$) or term loans exhibiting revolving-like stress behavior prior to default.
- **Dynamic Facility-Level $\text{CCF}$ Models:** Supervised ML models ingest **drawdown velocity**, **covenant compliance headroom**, deposit erosion, and macro indicators to update $\text{CCF}$ and $\text{EAD}$ continuously.
- **Proactive Mitigation Workflows:** Anomaly triggers automatically recompute $\text{EAD}$ and the resulting **capital charge** (required equity allocation) and alert officers to freeze lines, tighten covenants, or demand additional collateral before insolvency.

Having established that facility structure makes $\text{EAD}$ and $\text{LGD}$ state-dependent variables, Section 7.2 examines the exact economic, legal, and behavioral drivers moving both parameters.

---

# 7.2 Key Drivers of EAD and LGD

Locking $\text{EAD}$ and $\text{LGD}$ at **origination** (contract signing) constants fails systematically during recessions because $\text{PD}$, $\text{EAD}$, and $\text{LGD}$ are positively co-moving under stress. Consider a $\$20\text{ million}$ revolving facility secured by a truck fleet with $\$8\text{ million}$ drawn in benign conditions ($65\%$ normal recovery, $\text{LGD} = 35\%$, implying conditional default loss $\$8\text{M} \times 0.35 = \$2.8\text{M}$). In a severe freight downturn, $\text{PD}$ rises, the borrower draws down toward $\$15\text{ million}$ to fund operations, and industry-wide fleet liquidations drop recovery to $50\%$ ($\text{LGD} = 50\%$), lifting realized conditional loss to $\$15\text{M} \times 0.50 = \$7.5\text{M}$—more than $2.6$ times the static estimate. Realistic risk engines must therefore model the explicit behavioral, contractual, and macroeconomic drivers of $\text{EAD}$ and $\text{LGD}$.

## Drivers of Exposure at Default (EAD)

### 1. Outstandings and Undrawn Commitments

A flexible facility's sanctioned limit splits into **outstandings** (drawn cash constituting direct **on-balance-sheet exposure**) and **undrawn commitments** (unused credit headroom representing off-balance-sheet **contingent exposure**).

Undrawn commitments drive volatility via **moral hazard** (the incentive to take riskier or self-serving actions when another party bears the downside loss). Solvent firms avoid unnecessary interest on idle lines; distressed firms facing insolvency face asymmetric payoffs—emergency cash may enable survival while the bank absorbs incremental losses upon failure—and lose access to alternative lenders, driving pre-default utilization toward the ceiling.

### 2. The Loan Equivalency Factor (LEF)

In finance, an **option** grants the contractual right without obligation to execute an action when advantageous. An undrawn credit line gives the borrower a drawdown option whose realized exercise proportion is a **stochastic variable**, modeled via the **Loan Equivalency Factor ($\text{LEF}$)** (also denoted **$\text{LEQ}$**).

> [!abstract] Definition: Loan Equivalency Factor (LEF) and Dynamic EAD
> The **Loan Equivalency Factor ($\text{LEF} \in [0, 1]$)** is the expected fraction of currently undrawn commitments drawn down prior to default, modeled as a function of facility type, pre-default credit quality, and proximity to distress:
> $$
> \text{EAD} \approx \text{Outstandings} + \left(\text{LEF} \times \text{Undrawn Commitment}\right)
> $$

As a working convention (formalized in Section 7.4), **$\text{LEF}$** denotes an internal *behavioral* parameter calibrated from historical borrower drawdown data, whereas **$\text{CCF}$** denotes the broader (and Basel regulatory) conversion factor encompassing supervisory tables and off-balance-sheet instruments. Empirically, $\text{LEF}$ spans almost $[0, 1]$ across credit tiers:
- **Investment-grade corporates** (rated $\text{BBB-}$ and above, with diversified capital-market access): $\text{LEF} \approx 10\%$.
- **Mid-market firms** (more reliant on bank credit lines): $\text{LEF} \approx 40\%$.
- **Distressed high-yield borrowers** (below investment grade, "speculative-grade") and **retail credit card holders**: $\text{LEF} > 80\%$.

### 3. Covenants, Embedded Options, and Information Asymmetry

Banks counter borrower drawdown options using **loan covenants**—legally binding clauses requiring periodic disclosures or collateral maintenance (affirmative), restricting asset sales or additional debt (negative), or enforcing financial-ratio thresholds (e.g., debt-to-operating-profit limits). Covenant breaches grant the lender a counter-**embedded option** (contractual rights bundled inside the loan) to reprice, require collateral, or freeze undrawn limits.

In practice, **information asymmetry** (one party holding private information unavailable to the other) skews this option race toward the borrower: borrowers observe cash-flow deterioration weeks or months before quarterly financial statements reach the bank and clear legal freeze reviews. During this reporting and execution lag, borrowers exercise their drawdown option first. Conversely, tight covenants paired with real-time cash-flow monitoring enable rapid early cancellation, driving effective $\text{LEF}$ toward $0$.

> [!example] Example: Applying the EAD Formula and Testing LEF Sensitivity
> A corporate client holds a $\$20\text{ million}$ revolving credit facility with a current outstanding balance of $\$8\text{ million}$. Based on the borrower's rating class and facility type, the bank's risk model assigns a Loan Equivalency Factor of $\text{LEF} = 0.40$.
> 1. Calculate the borrower's estimated $\text{EAD}$.
> 2. Determine the impact on $\text{EAD}$ if a credit downgrade increases the estimated $\text{LEF}$ to $0.60$.
> 3. Compare $\text{EAD}$ across $\text{LEF} \in \{0.20, 0.40, 0.60, 0.80\}$ to illustrate parameter sensitivity.

**Solution:**
First isolate the undrawn commitment:
$$
\text{Undrawn Commitment} = \$20\text{M} - \$8\text{M} = \$12\text{ million}
$$
1. **Baseline ($\text{LEF} = 0.40$):**
   $$
   \begin{aligned}
   \text{Expected Additional Drawdown} &= 0.40 \times \$12\text{M} = \$4.8\text{ million} \\
   \text{EAD} &= \$8.0\text{M} + \$4.8\text{M} = \$12.8\text{ million}
   \end{aligned}
   $$
   Projected $\text{EAD}$ exceeds the current $\$8.0\text{M}$ balance by $60\%$.
2. **Post-Downgrade ($\text{LEF} = 0.60$):**
   $$
   \begin{aligned}
   \text{Expected Additional Drawdown} &= 0.60 \times \$12\text{M} = \$7.2\text{ million} \\
   \text{EAD} &= \$8.0\text{M} + \$7.2\text{M} = \$15.2\text{ million}
   \end{aligned}
   $$
   A $20$-percentage-point increase in $\text{LEF}$ adds $\$2.4\text{M}$ to $\text{EAD}$ with zero change in current ledger balance.
3. **Sensitivity Across $\text{LEF}$:** Since $\text{EAD} = \$8.0\text{M} + (\$12.0\text{M}) \cdot \text{LEF}$ is linear in $\text{LEF}$ with slope equal to the $\$12\text{M}$ undrawn commitment, each $+0.10$ increment in $\text{LEF}$ increases $\text{EAD}$ by $\$1.2\text{M}$:
   - $\text{LEF} = 0.20 \implies \text{EAD} = \$10.4\text{ million}$.
   - $\text{LEF} = 0.40 \implies \text{EAD} = \$12.8\text{ million}$.
   - $\text{LEF} = 0.60 \implies \text{EAD} = \$15.2\text{ million}$.
   - $\text{LEF} = 0.80 \implies \text{EAD} = \$17.6\text{ million}$. $\blacksquare$

## Drivers of Loss Given Default (LGD)

Following default, the bank executes a **workout** (debt restructuring, collections, or court-supervised liquidation) yielding economic severity:

$$
\text{LGD} \approx 1 - \text{Recovery Rate}
$$

Three interacting forces govern net recovery:

1. **Collateral Quality, Haircuts, and Liquidity:** **Liquidity** denotes how rapidly an asset converts to cash without steep price concessions. Liquid collateral (cash, government securities, prime real estate) retains value; illiquid specialized equipment or unfinished plants suffer steep forced-sale discounts termed **collateral haircuts** (the percentage reduction from normal market price to forced-liquidation proceeds—distinct from a debt-restructuring *haircut* where creditors forgive principal). Collateral values are strongly cyclical, collapsing during recessions precisely when defaults peak.
2. **Seniority of the Claim:** Within a firm's **capital structure** (equity absorbing first losses, subordinated debt in the middle, secured loans at the top), **seniority** determines payout priority during insolvency. A legally registered **lien** ties specific collateral to a lender: **first-lien senior secured** creditors collect first from pledged asset proceeds (recovering up to $\sim 80\%$, $\text{LGD} \approx 20\%$), whereas **junior unsecured** creditors collect only residual estate value after senior claims—and statutory **super-priority** dues such as unpaid wages and taxes—are satisfied in full (recovering $\sim 10\text{--}20\%$, $\text{LGD} \approx 80\text{--}90\%$). Identical-size loans to the same borrower can therefore exhibit drastically different $\text{LGD}$s.
3. **Direct and Indirect Costs of Recovery (Workout Frictions):** Banks distinguish **gross recovery** (raw liquidation proceeds) from **net recovery** (proceeds net of workout expenses):
   - **Direct workout costs:** Legal fees, third-party collection commissions, asset security/maintenance, auction fees, and internal administration.
   - **Indirect (financial) opportunity costs:** Corporate workouts frequently take **$2$ to $5$ years**, freezing capital in non-earning defaulted assets (forgoing lending returns) and eroding present value through the **time value of money** (formalized via discounting in Section 7.6). Because national **insolvency and bankruptcy codes** govern seizure speed and litigation duration, legal-system efficiency directly impacts $\text{LGD}$. Consequently, certain immediate recovery dominates slightly larger delayed, uncertain recovery.

> [!example] Example: Recovery Waterfall, Economic Downturn, and Seniority Disparity in LGD
> Evaluate the following three credit loss scenarios:
> 1. **Recovery Waterfall:** A $\$10\text{ million}$ exposure defaults. Liquidating pledged collateral yields $\$6.5\text{ million}$ in gross proceeds, while legal fees, auction expenses, and administrative workout overhead consume $\$0.5\text{ million}$. Compute net recovery, net loss, and effective $\text{LGD}$.
> 2. **Normal vs. Downturn Cycle:** A $\$10\text{ million}$ secured loan has an expected net recovery rate of $65\%$ in normal economic conditions. During a severe macroeconomic downturn, collateral illiquidity and court delays drop expected recovery by $15$ percentage points to $50\%$. Compare $\text{LGD}$ and expected loss across both regimes.
> 3. **Seniority Disparity Under Stress:** Under downturn conditions, compare a $\$5\text{ million}$ senior secured loan (expected recovery $70\%$) against an identical $\$5\text{ million}$ junior unsecured loan (expected recovery $10\%$).

**Solution:**
1. **Recovery Waterfall:** Deducting direct workout costs from gross proceeds:
   $$
   \begin{aligned}
   \text{Net Recovery} &= \$6.5\text{M} - \$0.5\text{M} = \$6.0\text{ million} \\
   \text{Net Recovery Rate} &= \frac{\$6.0\text{M}}{\$10.0\text{M}} = 60\% \\
   \text{LGD} &= 1 - 0.60 = 0.40 \text{ (}40\%\text{)}, \qquad \text{Net Loss} = \$10.0\text{M} - \$6.0\text{M} = \$4.0\text{ million}
   \end{aligned}
   $$
   Using gross proceeds ($\$6.5\text{M}$) would erroneously yield $\text{LGD} = 35\%$, understating severity by $5$ percentage points ($\$0.5\text{M}$).
2. **Normal vs. Downturn Cycle:** Holding $\text{EAD} = \$10\text{M}$ fixed:
   - **Normal ($65\%$ recovery):** $\text{LGD}_{\text{normal}} = 35\%$, $\text{Loss} = \$10\text{M} \times 0.35 = \$3.5\text{ million}$.
   - **Downturn ($50\%$ recovery):** $\text{LGD}_{\text{downturn}} = 50\%$, $\text{Loss} = \$10\text{M} \times 0.50 = \$5.0\text{ million}$.
   A $15$-percentage-point recovery drop increases dollar loss by $\frac{1.5}{3.5} \approx 43\%$.
3. **Seniority Disparity Under Stress:** For identical $\$5\text{M}$ exposures under downturn stress:
   - **Senior secured ($70\%$ recovery):** $\text{LGD} = 30\% \implies \text{Loss} = \$5\text{M} \times 0.30 = \$1.5\text{ million}$.
   - **Junior unsecured ($10\%$ recovery):** $\text{LGD} = 90\% \implies \text{Loss} = \$5\text{M} \times 0.90 = \$4.5\text{ million}$.
   Claim seniority alone creates a three-fold loss disparity. $\blacksquare$

## Practical Four-Step Dynamic Framework and AI/ML Applications

Modern risk platforms operationalize $\text{EAD}$ and $\text{LGD}$ drivers through a continuous four-step ML loop:
1. **Dynamic $\text{LEF}$ Prediction:** Gradient boosting and classification models predict facility-specific $\text{LEF}$ from leverage metrics like **debt-to-EBITDA** (total debt divided by *Earnings Before Interest, Taxes, Depreciation, and Amortization*, measuring years of core operating cash flow required to pay off debt), rating trends, utilization history, and macro indicators.
2. **Segmented Recovery & Cost Modelling:** Regression and tree ensembles predict recoveries by collateral type, valuation trajectory, seniority, and macro regime, while **text mining of workout case files** extracts direct and indirect workout costs from legal and auction logs.
3. **Automated Covenant Tracking:** NLP engines extract covenant thresholds and early-close rights from contracts—scoring the legal strength of the bank's **charge** (registered security claim over collateral, distinct from a fee or capital charge) on loans split across **syndicated lenders** (a consortium of banks co-lending to one large borrower)—and alert officers on covenant breaches before drawdown lags materialize.
4. **Macroeconomic Stress Linkage:** Wires $\text{EAD}$ and $\text{LGD}$ to macro stress factors (GDP, unemployment, property indices) so **loan pricing spreads** (interest margin above funding cost) and equity capital reflect **tail-risk dynamics** (extreme, correlated crisis losses) rather than benign averages.

Section 7.3 translates these severity mechanisms—seniority waterfalls, downturn cyclicality, and contract horizon—into empirical corporate recovery benchmarks, Downturn $\text{LGD}$, and the Basel II Maturity Adjustment.

---

# 7.3 LGD Modelling: Recovery Rates, Collateral, and Maturity Adjustments

## Empirical Recovery Rates by Seniority and the Corporate Waterfall

Recovery measurement splits into two empirical definitions based on market tradability:

- **Market $\text{LGD}$ (Traded Corporate Bonds):** A **corporate bond** is a tradable debt certificate carrying a contractual **face value** (**par** or nominal value repaid at maturity) distinct from its live **market value**. Post-default recovery is measured by the bond's trading price **$\sim 30$ days after default** as a percentage of face value (waiting $\sim 30$ days avoids immediate forced-selling price distortions by regulated funds barred from holding defaulted debt, allowing distressed-debt investors to price expected discounted recoveries). For example, a $\$1{,}000$ face-value bond trading at $\$380$ thirty days post-default implies a $38\%$ market recovery rate and $62\%$ market $\text{LGD}$.
- **Workout (Economic) $\text{LGD}$ (Bank Loans):** Because bilateral bank loans lack secondary market quotes, recovery is measured by aggregating actual multi-year cash recoveries, subtracting direct workout costs, and discounting all net cash flows back to default date as a fraction of $\text{EAD}$ (implemented in Section 7.6). *(Fixed-income desks also occasionally extract a pre-default **implied market $\text{LGD}$** from risky bond yields alongside $\text{PD}$ estimates.)*

In corporate insolvency, liquidation proceeds flow sequentially down the **capital structure waterfall**: senior tiers must be satisfied to $100\%$ of principal claims before any residual funds reach junior tiers (with shareholders sitting below debt and absorbing total equity wipeout first). **Senior secured** creditors stand first, followed by **senior unsecured** claims, and then **subordinated** tiers (**senior subordinated**, **subordinated**, **junior subordinated**) that contractually rank beneath senior debt.

Historical US corporate bond defaults display a nearly monotonic decline in recovery down this waterfall:

| Bond Class (Seniority Tier) | Average Historical Recovery Rate | Implied Average $\text{LGD}$ ($1 - \text{RR}$) |
| :--- | :---: | :---: |
| **Senior Secured** | $52.2\%$ | $47.8\%$ |
| **Senior Unsecured** | $37.2\%$ | $62.8\%$ |
| **Senior Subordinated** | $31.0\%$ | $69.0\%$ |
| **Subordinated** | $31.4\%$ | $68.6\%$ |
| **Junior Subordinated** | $24.7\%$ | $75.3\%$ |

*(The minor $0.4\text{ percentage-point}$ inversion between Senior Subordinated [$31.0\%$] and Subordinated [$31.4\%$] reflects finite-sample noise across issuer industries and capital structures.)* Lower-priority tranches require wider contractual **credit spreads** (the excess annual yield above a default-free government bond of matching maturity—distinct from a dealer's **bid–ask spread**) to compensate investors for elevated loss severity.

> [!note] Beyond Tier Averages: Why Individual Loan LGDs Are Often Bimodal
> Tier averages conceal strong distributional skewness: facility-level workout $\text{LGD}$ in bank portfolios is typically **bimodal** (U-shaped), clustering near **$0\%$** (heavily collateralized facilities and **cures**—borrowers crossing the technical $90$-day default threshold who subsequently repay arrears and return to performing status, governed by the **cure rate**) and near **$100\%$** (uncollateralized exposures with exhausted estate assets).

*(Note: In corporate debt structures, **tranche** denotes a distinct seniority slice of issued bonds; Section 7.4 introduces a second usage denoting a milestone-gated loan disbursement stage.)*

> [!example] Example: Recovery Rate and LGD Across Debt Seniority Classes
> A bank holds three bonds issued by the same defaulted corporate borrower—a senior secured bond, a senior unsecured bond, and a subordinated bond—each with a face value of $\$10\text{ million}$ ($\$30\text{ million}$ total nominal exposure). Using historical US corporate bond average recovery rates, calculate the expected recovery, expected dollar loss, and $\text{LGD}$ for each tranche.

**Solution:**
Scoring each $\$10\text{M}$ tranche separately by its seniority tier:
- **Senior Secured ($52.2\%$ recovery):**
  $$
  \begin{aligned}
  \text{Expected Recovery} &= \$10\text{M} \times 0.522 = \$5.22\text{M} \\
  \text{LGD} &= 1 - 0.522 = 47.8\%, \qquad \text{Loss} = \$10\text{M} - \$5.22\text{M} = \$4.78\text{M}
  \end{aligned}
  $$
- **Senior Unsecured ($37.2\%$ recovery):**
  $$
  \begin{aligned}
  \text{Expected Recovery} &= \$10\text{M} \times 0.372 = \$3.72\text{M} \\
  \text{LGD} &= 1 - 0.372 = 62.8\%, \qquad \text{Loss} = \$10\text{M} - \$3.72\text{M} = \$6.28\text{M}
  \end{aligned}
  $$
- **Subordinated ($31.4\%$ recovery):**
  $$
  \begin{aligned}
  \text{Expected Recovery} &= \$10\text{M} \times 0.314 = \$3.14\text{M} \\
  \text{LGD} &= 1 - 0.314 = 68.6\%, \qquad \text{Loss} = \$10\text{M} - \$3.14\text{M} = \$6.86\text{M}
  \end{aligned}
  $$
Total expected recovery across the $\$30\text{M}$ portfolio is $\$12.08\text{M}$, leaving a total expected loss of $\$17.92\text{M}$ (blended $\text{LGD} \approx 59.7\%$). Seniority alone shifts tranche $\text{LGD}$ by $20.8$ percentage points ($47.8\%$ to $68.6\%$) on the same issuer default. $\blacksquare$

## Cyclicality of Recovery Rates and Downturn LGD

Empirically, **recovery rates and default rates are strongly negatively correlated**. During expansions, liquid buyers bid competitively for distressed assets, sustaining high recoveries; during recessions, industry-wide distress freezes credit and floods auctions with identical assets, widening collateral haircuts right as defaults surge.

For **non-investment-grade (high-yield) bonds** (rated below $\text{BBB-}$), this negative co-movement produces a severe crisis amplification:
- **Benign expansions:** Annual default rate $\approx 1\%$, average recovery $\approx 55\%$ ($\text{LGD} \approx 45\%$). On ₹$100$ crore, expected loss $= 1\% \times 100 \times 45\% = \text{₹}0.45$ crore.
- **Severe recessions:** Annual default rate $\approx 10\%$, average recovery $\approx 30\%$ ($\text{LGD} \approx 70\%$). Expected loss jumps to $10\% \times 100 \times 70\% = \text{₹}7.00$ crore—a **$15.56$-fold increase**, over $55\%$ higher than assuming constant boom-period $\text{LGD}$.

Calibrating $\text{LGD}$ solely on recent expansions creates a **pro-cyclical trap**: banks under-provision in booms, suffer capital depletion when recessions hit, and restrict credit precisely when the economy contracts. Consequently, while banks track normal **Through-the-Cycle (TTC)** $\text{LGD}$ for baseline budgeting, Basel regulations mandate **Downturn $\text{LGD}$**—anchored to peak-recession historical recovery lows for each asset class—for regulatory capital computation.

> [!warning] Four Dangerous LGD Modelling Myths
> 1. **$\text{LGD}$ is not a constant:** Recovery rates vary inversely with default rates, driving sharp $\text{LGD}$ spikes in recessions.
> 2. **Senior secured loans do not have $0\%$ $\text{LGD}$:** Liquidation haircuts, depreciation, and prolonged workout costs leave historical average losses near $48\%$ on senior secured corporate bonds.
> 3. **Unsecured lending does not automatically imply $100\%$ $\text{LGD}$:** Unencumbered bankruptcy estate liquidations historically yield **$20\text{--}40\%$** average recoveries on unsecured corporate debt.
> 4. **Maturity adjustments are not negligible:** Extending loan tenure can lift regulatory capital by **$> 50\%$** even with $\text{PD}$ and $\text{LGD}$ unchanged.

## The Basel II Maturity Adjustment (MA)

Consider two corporate loans with identical one-year $\text{PD}$, $\text{EAD}$, and $\text{LGD}$, maturing in $1$ year versus $5$ years. Longer maturity introduces **tenor risk** through two channels: (1) more years in which distress can strike, and (2) **credit migration risk**—the risk that within a one-year capital horizon, the borrower does not default but suffers a rating downgrade (e.g., $\text{AAA} \to \text{BBB}$). Upon downgrade, market **credit spreads** widen; under **mark-to-market** valuation (repricing the loan at present value using current market spreads), a $5$-year loan locked at an old $\text{AAA}$ coupon suffers a far steeper immediate value drop than a $1$-year loan that matures and reprices rapidly.

Under **Basel II Internal Ratings-Based (IRB)** rules, Risk-Weighted Assets ($\text{RWA}$) explicitly incorporate a **Maturity Adjustment ($\text{MA}$)** multiplier:

> [!theorem] Basel II IRB Risk-Weighted Assets and Maturity Adjustment Formula
> Under the IRB approach, Risk-Weighted Assets ($\text{RWA}$) are:
> $$
> \text{RWA} = 12.5 \times \text{EAD} \times \text{LGD} \times (\text{WCDR} - \text{PD}) \times \text{MA}
> $$
> where $\text{WCDR}$ is the Worst-Case Default Rate, and the **Maturity Adjustment ($\text{MA}$)** for effective maturity $M$ (years) and decimal one-year $\text{PD}$ is:
> $$
> \text{MA} = \frac{1 + (M - 2.5) \times b}{1 - 1.5 \times b}
> $$
> with smoothed maturity-sensitivity slope $b$ (calibrated from KMV-style structural migration modeling):
> $$
> b = \left[0.11852 - 0.05478 \times \ln(\text{PD})\right]^2
> $$

- **$12.5 = 1 / 0.08$:** Rescales dollar unexpected loss capital ($\text{EAD} \times \text{LGD} \times (\text{WCDR} - \text{PD}) \times \text{MA}$) onto the $\text{RWA}$ base so an $8\%$ capital ratio recovers required capital.
- **$\text{WCDR} - \text{PD}$:** Isolates the *unexpected* crisis default spike above expected $\text{PD}$ (covered by pricing/provisions).
- **$M$:** Effective maturity in years ($2.5$ serves as the reference centering point).
- **$b$:** Dimensionless slope calibrated from **KMV-style** structural distance-to-default migration models (Kealhofer, McQuown, Vasicek), using decimal $\text{PD}$ in $\ln(\text{PD})$.

Two algebraic properties characterize $\text{MA}$:
1. **Baseline at $M = 1$ and Linearity in $M$:** Substituting $M = 1$ yields $\text{MA}(1) = \frac{1 - 1.5b}{1 - 1.5b} = 1.0$. Splitting the numerator as $(1 - 1.5b) + (M - 1)b$ gives:
   $$
   \text{MA} = 1 + \frac{(M - 1)b}{1 - 1.5b}
   $$
   Holding $\text{PD}$ fixed, $\text{MA}$ increases **linearly** in $M$ above $1$ year (for standard $\text{PD}$ where $1 - 1.5b > 0$).
2. **Inverse Relationship with $\text{PD}$:** For $\text{PD} \in (0, 1)$, $\ln(\text{PD}) < 0$, so $-0.05478 \ln(\text{PD}) > 0$. As $\text{PD} \to 0$ (higher credit quality), $b$ increases strictly, simultaneously enlarging $(M - 1)b$ and shrinking $1 - 1.5b$, thus raising $\text{MA}$ for any $M > 1$. Economically, a top-rated $\text{AAA}$ firm has far greater room for multi-notch rating deterioration and mark-to-market spread widening over multi-year horizons than a lower-rated $\text{BBB}$ firm already near speculative grades. *(Note: $\text{MA}$ is a relative percentage uplift; total dollar $\text{RWA}$ remains much lower for $\text{AAA}$ loans because $(\text{WCDR} - \text{PD})$ is far smaller.)*

> [!example] Example: Applying the Basel II Maturity Adjustment
> A bank holds a $\$100\text{ million}$ portfolio of loans to A-rated corporate borrowers with an estimated $\text{PD} = 0.1\%$ ($0.001$), an $\text{LGD} = 60\%$, and an average maturity of $M = 2.5\text{ years}$. Compute the maturity-sensitivity parameter $b$ and the Maturity Adjustment factor $\text{MA}$, and interpret the capital impact relative to a $1\text{-year}$ portfolio.

**Solution:**
Convert $\text{PD} = 0.1\% = 0.001$.
1. **Maturity-sensitivity parameter $b$:**
   $$
   \begin{aligned}
   \ln(0.001) &= -6.9078 \\
   0.11852 - 0.05478 \times (-6.9078) &= 0.11852 + 0.37841 = 0.49693 \\
   b &= (0.49693)^2 \approx 0.247
   \end{aligned}
   $$
2. **Maturity Adjustment factor $\text{MA}$ at $M = 2.5$:**
   $$
   \begin{aligned}
   \text{MA} &= \frac{1 + (2.5 - 2.5) \times 0.247}{1 - 1.5 \times 0.247} \\
   &= \frac{1}{1 - 0.3705} = \frac{1}{0.6295} \approx 1.5886 \approx 1.59
   \end{aligned}
   $$
3. **Capital impact:** Relative to a $1$-year portfolio ($\text{MA} = 1.0$), extending average maturity to $2.5$ years increases required regulatory capital on these A-rated loans by approximately **$59\%$** solely due to multi-year credit migration risk. $\blacksquare$

## Seven-Step Strategic Framework and AI/ML in Modern LGD Modelling

1. **Assign Baseline Recovery by Seniority:** Anchor initial expectations to empirical capital-structure waterfall tiers.
2. **Adjust for Collateral Quality and LTV:** Incorporate asset liquidity, haircuts, and **Loan-to-Value ($\text{LTV}$) ratio** ($\text{LTV} = \frac{\text{Loan Amount}}{\text{Current Collateral Market Value}}$; e.g., $80\%$ LTV provides a $20\%$ *collateral margin* buffer).
3. **Calibrate Downturn Stress:** Estimate full-cycle recovery dynamics to produce regulatory **Downturn $\text{LGD}$**.
4. **Apply Basel Maturity Adjustments:** Scale multi-year corporate exposures via $\text{MA}$.
5. **Incorporate Workout Costs and Duration:** Model time-to-resolution using **survival analysis** because recent defaults remain **right-censored** (incomplete workouts still in court); dropping open workouts biases recovery duration downward by excluding the slowest disputes.
6. **Deploy Automated Collateral Monitoring:** Use **Automated Valuation Models (AVMs)** drawing on live market transactions and imagery to continuously refresh collateral values and $\text{LTV}$s.
7. **Build Facility-Level ML Models with Stress Validation:** Train tree/gradient-boosting recovery models validated under macroeconomic stress scenarios.

Section 7.4 now formalizes the corresponding behavioral and regulatory estimation frameworks for **$\text{EAD}$**.

---

# 7.4 EAD Modelling: Behavioural Models and Credit Conversion Factors

## Behavioural Modelling via the Loan Equivalency Factor (LEF)

On a revolving facility with a ₹$100$ crore limit and ₹$30$ crore drawn, current **utilisation** ($\frac{\text{Drawn Balance}}{\text{Sanctioned Limit}} \times 100\%$) is $30\%$, leaving ₹$70$ crore undrawn. Because distressed firms draw down spare limits as insolvency approaches, **behavioral $\text{EAD}$ models** estimate the **Loan Equivalency Factor ($\text{LEF}$)** retrospectively from **historical cohorts of defaulted borrowers**, comparing utilization $a\%$ at a pre-default observation date (e.g., $12$ months prior) against realized utilization $b\%$ at default:

> [!abstract] Definition: Empirical Formula for the Loan Equivalency Factor (LEF)
> Given pre-default observation utilization $a\%$ and default-date utilization $b\%$, the **Loan Equivalency Factor ($\text{LEF}$)** measures the fraction of remaining undrawn room consumed prior to default:
> $$
> \text{LEF} = \frac{b\% - a\%}{100\% - a\%}
> $$

Under a constant sanctioned limit, this ratio equals the currency-balance ratio:

$$
\text{LEF} = \frac{\text{Drawn}_{\text{default}} - \text{Drawn}_{\text{observation}}}{\text{Sanctioned Limit} - \text{Drawn}_{\text{observation}}}
$$

*(Numerical edge case: when $a\%$ approaches $100\%$, the denominator approaches zero, amplifying sensitivity to minor accrued-interest fluctuations; implementations typically segment or clip extreme ratios.)* Grouping defaulters by facility type and pre-default rating yields calibrated behavioral $\text{LEF}$s applied to currently performing facilities.

> [!example] Example: Computing the Behavioural Loan Equivalency Factor
> A bank analyzes historical records of borrowers who eventually defaulted on revolving credit facilities. For one borrower, utilization at the periodic observation point was $a\% = 30\%$ of the credit limit, and utilization at the time of default had climbed to $b\% = 90\%$. Calculate and interpret the borrower's $\text{LEF}$.

**Solution:**
At observation, $100\% - 30\% = 70\%$ of the limit remained undrawn; by default, the borrower consumed an extra $90\% - 30\% = 60\%$ of the total limit:
$$
\begin{aligned}
\text{LEF} &= \frac{90\% - 30\%}{100\% - 30\%} \\
&= \frac{60\%}{70\%} \approx 0.857 \text{ (or } 85.7\%\text{)}
\end{aligned}
$$
On a ₹$100$ crore limit, moving from ₹$30$ crore to ₹$90$ crore means the borrower drew ₹$60$ crore of the ₹$70$ crore unused cushion ($85.7\%$); freezing $\text{EAD}$ at the $30\%$ snapshot would miss two-thirds of actual default exposure. $\blacksquare$

## Regulatory Approach: Credit Conversion Factors (CCF)

Because internal behavioral $\text{LEF}$ estimation requires extensive historical default-and-utilization archives unavailable to smaller or newer banks—and regulators require cross-bank comparability—Basel pairs internal modeling with standardized **Credit Conversion Factors ($\text{CCF}$)**.

> [!abstract] Definition: Regulatory Credit Conversion Factor (CCF)
> A **Credit Conversion Factor ($\text{CCF}$)** is a regulator-prescribed percentage by facility type converting off-balance-sheet items and undrawn commitments into an on-balance-sheet **credit equivalent** exposure:
> $$
> \text{Credit Equivalent (Undrawn)} = \text{CCF} \times \text{Undrawn Commitment}
> $$
> Total regulatory $\text{EAD}$ and Risk-Weighted Assets ($\text{RWA}$) are:
> $$
> \text{EAD} = \text{Drawn Balance} + \left(\text{CCF} \times \text{Undrawn Commitment}\right), \qquad \text{RWA} = \text{EAD} \times \text{Risk Weight}
> $$

Here, **Risk Weight** is a counterparty risk-class percentage (e.g., $100\%$ for unrated corporates).

| Feature | Behavioural Model ($\text{LEF}$) | Regulatory Table ($\text{CCF}$) |
| :--- | :--- | :--- |
| **Data Basis** | Bank's historical pre-default utilization and drawdown records | Fixed standardized percentages set by regulators by facility type |
| **Granularity** | Varies with borrower rating, credit quality, and facility behavior | Uniform across all borrowers within a facility class |
| **Regulatory Scope** | Permitted under **Advanced IRB** (subject to approval and floors) | Mandatory under **Standardised Approach** (and supervisory benchmark/floor under IRB) |
| **Key Trade-off** | Higher precision and risk sensitivity; heavy data/validation cost | Simple, comparable, auditable; ignores borrower-specific dynamics |

*(Terminology note: empirical ratios computed on internal default cohorts are also commonly termed "realized $\text{CCF}$" in practice, as in Section 7.6.)*

> [!example] Example: Applying a Regulatory CCF to a Cash Credit Facility
> A bank extends a cash credit facility of ₹$250$ lakhs to a corporate client, of which ₹$150$ lakhs is currently drawn (which is also the average utilization). Under applicable Basel regulations, the undrawn portion carries a regulatory $\text{CCF}$ of $20\%$. Calculate the credit equivalent of the undrawn commitment and the total credit equivalent exposure ($\text{EAD}$) to be risk-weighted.
> *(Note: The exact same mechanics apply to any cash credit limit—for instance, a ₹$100$ lakh facility with ₹$60$ lakhs drawn leaves ₹$40$ lakhs undrawn, yielding a $20\% \times \text{₹}40\text{ lakhs} = \text{₹}8\text{ lakhs}$ credit equivalent and ₹$68$ lakhs total exposure.)*

**Solution:**
1. **Undrawn commitment:**
   $$
   \text{Undrawn Commitment} = \text{₹}250\text{ lakhs} - \text{₹}150\text{ lakhs} = \text{₹}100\text{ lakhs}
   $$
2. **Credit equivalent of undrawn portion ($20\%$ $\text{CCF}$):**
   $$
   \text{Credit Equivalent (Undrawn)} = 20\% \times \text{₹}100\text{ lakhs} = \text{₹}20\text{ lakhs}
   $$
3. **Total credit equivalent exposure ($\text{EAD}$):**
   $$
   \text{Total EAD} = \text{₹}150\text{ lakhs} + \text{₹}20\text{ lakhs} = \text{₹}170\text{ lakhs}
   $$
This ₹$170$ lakhs $\text{EAD}$ is multiplied by the borrower's risk weight to compute $\text{RWA}$ (at $100\%$ risk weight and $8\%$ capital, required capital is $0.08 \times \text{₹}170 = \text{₹}13.6$ lakhs). $\blacksquare$

## Respecting Contractual Structure: Staged Disbursements

Automated $\text{EAD}$ pipelines fail expensively if they apply $\text{CCF}$ to the total headline sanction without verifying unilateral borrower drawdown rights. In **project finance term loans** (e.g., infrastructure or plant construction), banks partition the sanction into milestone-gated disbursement stages—the second banking usage of **tranche** (sequential disbursement installments rather than bond seniority slices). Future stages remain legally locked until milestone verification and explicit **bank approval**.

Because the **bank holds the embedded option** over locked stages, the borrower cannot draw unactivated tranches under distress; therefore, $\text{CCF}$ applies **strictly to the active stage's undrawn headroom**, with locked stages assigned $0\%$ conversion.

> [!example] Example: CCF Application on Staged Project Loan Disbursements
> A bank sanctions a long-term project loan of ₹$700$ crores structured into three disbursement stages, each requiring explicit bank approval before activation. Currently, only Stage 1 is active with a limit of ₹$150$ crores, of which the borrower has drawn ₹$50$ crores. Stages 2 and 3 (totalling ₹$550$ crores) have not yet fallen due for disbursement. Assuming a $20\%$ $\text{CCF}$ applies to active undrawn commitments, calculate the correct $\text{EAD}$ and contrast it with the erroneous result obtained by applying $\text{CCF}$ to the full unutilized sanction.

**Solution:**
1. **Correct $\text{EAD}$ (Restricted to Active Stage 1; Stages 2–3 excluded at $0\%$ conversion):**
   $$
   \begin{aligned}
   \text{Active Undrawn Commitment (Stage 1)} &= \text{₹}150\text{ Cr} - \text{₹}50\text{ Cr} = \text{₹}100\text{ crores} \\
   \text{Credit Equivalent (Undrawn)} &= 20\% \times \text{₹}100\text{ Cr} = \text{₹}20\text{ crores} \\
   \text{Correct EAD} &= \text{₹}50\text{ Cr} + \text{₹}20\text{ Cr} = \text{₹}70\text{ crores}
   \end{aligned}
   $$
2. **Erroneous $\text{EAD}$ (Naive Full-Sanction Approach):**
   Treating all ₹$700\text{ Cr} - \text{₹}50\text{ Cr} = \text{₹}650\text{ Cr}$ as active undrawn commitment yields credit equivalent $20\% \times \text{₹}650\text{ Cr} = \text{₹}130\text{ Cr}$ and:
   $$
   \text{Erroneous EAD} = \text{₹}50\text{ Cr} + \text{₹}130\text{ Cr} = \text{₹}180\text{ crores}
   $$
   Ignoring disbursement gates overstates $\text{EAD}$ by ₹$110$ crores ($> 2.5\times$ true exposure), inflating capital charges unnecessarily. $\blacksquare$

## Machine Learning and NLP in Modern EAD Estimation

Modern $\text{EAD}$ infrastructure augments static tables via:
- **Time-Series and Sequence Models:** Capture month-on-month utilization velocity and pre-distress trajectories to forecast dynamic facility-level $\text{LEF}$.
- **NLP Contract Validation:** Parses bespoke PDF project-finance agreements to distinguish active versus bank-gated tranches, preventing erroneous $\text{CCF}$ leakage.
- **Explainability for Supervisory Approval:** Pairs ML $\text{EAD}$ engines with feature attribution tools to demonstrate conservatism and economic logic relative to standardized $\text{CCF}$ benchmarks under Advanced IRB.

With the mathematical architecture for $\text{PD}$, $\text{LGD}$, $\text{MA}$, and $\text{EAD}$ established, Section 7.5 examines why real-world deployment remains constrained by data flaws, model uncertainty, regulatory floors, and governance requirements.

---

# 7.5 Issues: Data Quality, Model Uncertainty, and Regulatory Constraints

Although $\text{EL} = \text{PD} \times \text{EAD} \times \text{LGD}$ appears elementary, all three parameters are noisy estimates subject to a **temporal disconnect**: models are calibrated on *past* economic cycles while losses realize years later under unforeseen macro shocks (e.g., a model calibrated on 2015–2019 predicting $30\%$ $\text{LGD}$ experiencing $55\%$ realized $\text{LGD}$ during a 2020 shock—a $25$-percentage-point gap). Moreover, multiplying standalone parameter averages implicitly assumes statistical independence ($\mathbb{E}[XYZ] = \mathbb{E}[X]\mathbb{E}[Y]\mathbb{E}[Z]$), which breaks down during systemic crises when $\text{PD}$, $\text{EAD}$, and $\text{LGD}$ surge simultaneously.

## 1. Data Quality Challenges and Proxy Bias

Data quality—rather than algorithm complexity—is the binding constraint across all three loss pillars:
- **$\text{PD}$ Data Sparsity:** Requires standardized default definitions (typically $\ge 90$ DPD or unlikely-to-pay) and sufficient default events; undermined by **low-default portfolios** (sovereigns, blue-chip corporates) and **class imbalance** ($1\text{--}3\%$ annual default rates).
- **$\text{EAD}$ Tracking Gaps:** Requires time-stamped logs of drawn balances, undrawn commitments, and mid-year **limit revisions** (distinguishing borrower drawdowns from bank-initiated limit cuts) across fragmented legacy IT systems.
- **$\text{LGD}$ Workout Records and Incomplete Workouts:** Manual regional logging of appraisals, auction proceeds, and legal expenses generates stale or missing collateral records, compounded by **data censoring (incomplete workouts)**: excluding open $2\text{--}5$ year insolvency cases removes the slowest, highest-severity defaults and biases $\text{LGD}$ downward unless handled via survival analysis.

Imputing missing collateral values with benign industry-average **proxies** introduces severe systematic bias because banking missingness is **Missing Not at Random (MNAR)**: prime assets carry clean records, whereas distressed, specialized, or disputed collateral accounts for missing files. Understating $\text{LGD}$ directly induces **under-provisioning** (setting aside insufficient accounting loss reserves out of profit).

> [!example] Example: The Cost of Poor Data Quality and Proxy Substitution Bias
> A bank audits a portfolio of $500$ defaulted secured commercial loans to calibrate its $\text{LGD}$ model:
> - **$350$ loans ($70\%$)** have clean, complete collateral and recovery records, yielding a true average $\text{LGD}$ of $35\%$.
> - **$150$ loans ($30\%$)** have missing or inconsistent collateral records. Rather than remediating them manually, the bank substitutes a standard commercial real estate industry-average proxy of $30\%$ $\text{LGD}$.
>
> A subsequent forensic audit discovers that the missing-data segment is non-random—it consists mostly of smaller, single-purpose commercial properties in distressed secondary markets whose true liquidation $\text{LGD}$ is $50\%$. Quantify the bias introduced by proxy substitution.

**Solution:**
1. **Modelled portfolio $\text{LGD}$ (with proxy substitution):**
   $$
   \text{Modelled Portfolio LGD} = (0.70 \times 35\%) + (0.30 \times 30\%) = 24.5\% + 9.0\% = 33.5\%
   $$
2. **True portfolio $\text{LGD}$ (post-audit):**
   $$
   \text{True Portfolio LGD} = (0.70 \times 35\%) + (0.30 \times 50\%) = 24.5\% + 15.0\% = 39.5\%
   $$
3. **Bias quantification:** Proxy substitution understates portfolio $\text{LGD}$ by **$6.0$ percentage points** ($33.5\%$ vs. $39.5\%$), inducing a $\frac{6.0}{39.5} \approx 15.2\%$ relative shortfall in expected-loss provisions and IRB capital across the portfolio. $\blacksquare$

## 2. Model Uncertainty and Methodology Divergence

Even on clean data, valid modeling methodologies produce divergent parameter estimates (**model uncertainty**):
- **$\text{PD}$ Model Uncertainty (TTC vs. PIT):** **Empirical models** (discriminant analysis, logit/probit, historical rating tables) generate stable backward-looking **Through-the-Cycle (TTC)** estimates, whereas **market-based models** infer fast-moving **Point-in-Time (PIT)** probabilities from **bond credit spreads**, **Credit Default Swap (CDS) spreads** (annual insurance-like premiums paid for default protection on a reference entity), and equity volatility. Calibration choices introduce further divergence across identical rank-orderings.
- **$\text{EAD}$ and $\text{LGD}$ Uncertainty:** Behavioral $\text{LEF}$ models suffer high estimation variance on niche facilities, while expansion-calibrated $\text{LGD}$ models understate downturn severity.
- **Information Asymmetry and Operational Risk:** Statistical models must be supplemented by **frontline branch and market intelligence**—monitoring sector shocks, updated **balance sheets**, **stock statements** (periodic certified inventories and receivables submitted by cash-credit borrowers to verify working-capital collateral), and rapid covenant enforcement.

*(In fixed-income markets, spreads are quoted in **basis points [$\text{bps}$]**, where $1\% = 100\text{ bps}$ and $1\text{ bp} = 0.01\%$, eliminating ambiguity between relative percentage changes and absolute percentage-point shifts.)*

> [!example] Example: Divergence Between Empirical (TTC) and Market-Based (PIT) PD Models
> A bank estimates $\text{PD}$ for a BB-rated corporate borrower, XYZ Inc., during a sudden credit market crisis:
> - Its **empirical rating-based model** assigns the historical through-the-cycle default rate for BB borrowers: $1.5\%$.
> - Simultaneously, market turmoil causes XYZ's $5\text{-year}$ bond credit spread to widen from $300\text{ bps}$ to $500\text{ bps}$, causing the bank's **market-based model** to imply a point-in-time $\text{PD}$ of $8.0\%$.
>
> Explain why the two models diverge by $6.5$ percentage points and how modern institutions resolve this model uncertainty.

**Solution:**
1. **Why Empirical (TTC) Lags:** Credit ratings smooth cyclical noise and update slowly after audited financials deteriorate; anchoring strictly to the $1.5\%$ BB historical average risks under-reacting during acute stress.
2. **Why Market-Based (PIT) Overshoots:** Bond spreads ($300 \to 500\text{ bps}$) embed not only actuarial default probability, but also **liquidity risk premia** (compensation for costly secondary trading during panics) and general risk-aversion premia; naive spread inversion overstates fundamental $\text{PD}$ at $8.0\%$.
3. **Resolution:** Institutions deploy **multi-modal ensemble frameworks** with regime-aware weighting—leaning on market spreads for early sensitivity in liquid regimes while shifting weight toward TTC fundamentals during market-wide liquidity freezes to form a balanced consensus (e.g., $\sim 3.0\%$). $\blacksquare$

## 3. Regulatory Constraints Under Basel IRB and Business Trade-Offs

Banking models are governed by both **Basel capital adequacy rules** (equity buffers for unexpected losses) and **Expected Credit Loss ($\text{ECL}$) accounting standards** such as **IFRS 9** (upfront profit deductions for expected losses). Supervisors enforce **regulatory floors** (minimum parameter bounds preventing optimistic capital minimization) and mandatory **backtesting**:

| Parameter / Governance Requirement | Standardised Approach | Foundation IRB (F-IRB) | Advanced IRB (A-IRB) |
| :--- | :--- | :--- | :--- |
| **$\text{PD}$ (Probability of Default)** | External ratings / supervisory risk weights | **Bank internal estimate** (subject to regulatory floor) | **Bank internal estimate** (subject to regulatory floor) |
| **$\text{LGD}$ (Loss Given Default)** | Implicit in risk weights | **Supervisory fixed values** | **Bank internal estimate** (must reflect downturn LGD) |
| **$\text{EAD}$ / $\text{CCF}$** | **Supervisory $\text{CCF}$ table** | **Supervisory fixed values** | **Bank internal estimate** (behavioral / dynamic) |
| **Effective Maturity ($M$)** | Not separately modeled | **Supervisory fixed value** | **Bank internal estimate** |
| **Governance & Compliance Cost** | Low (rule-based) | Moderate (PD validation required) | High (mandatory supervisory approval, strict floors, continuous validation & backtesting) |

### Balancing Risk, Capital, and Competitive Pricing (RAROC Perspective)

Because Advanced IRB systems carry high engineering and compliance costs, modeling depth is governed by **Risk-Adjusted Return on Capital ($\text{RAROC}$)**:

$$
\text{RAROC} = \frac{\text{Revenue} - \text{Funding Cost} - \text{Operating Cost} - \text{EL}}{\text{Economic Capital}}
$$

Value creation requires $\text{RAROC}$ to exceed the bank's **hurdle rate** (shareholders' target return on equity). Under competitive rate caps (borrowers reject above-market quotes), hitting $\text{RAROC}$ targets requires balancing three levers: **quantifying true risk** ($\text{PD}, \text{EAD}, \text{LGD}, \text{MA}$), **sizing capital protection**, and **optimizing capital allocation** via risk-mitigating structure (collateral, covenants) and precision modeling.

Modeling investment therefore scales with **economic materiality**: a vault-secured **gold loan** capped at **$60\text{--}70\%$ $\text{LTV}$** (liquid, zero repossession friction, near-zero risk weight) gains negligible value from complex $\text{EAD}/\text{LGD}$ ML models, whereas multi-hundred-crore **corporate loans** and long-dated **housing loans** under Advanced IRB see substantial capital savings from even small accuracy gains.

## 4. Explainable AI (XAI) and Continuous Model Governance

Under Advanced IRB, accuracy alone cannot justify opaque black-box ML models; supervisors require economic causality and cycle stability. Modern model risk governance addresses this **accuracy vs. interpretability trade-off** via four automated pillars:
- **Pre-Model Data Quality Screening:** Intercepts missing collateral, stale appraisals, unit errors, and unlogged limit changes prior to training or scoring.
- **Ensemble Uncertainty Quantification:** Benchmarks diverse model families side by side to expose model-divergence uncertainty.
- **Explainable AI (Feature Attribution):** Uses post-hoc attributions such as **SHAP (SHapley Additive exPlanations)** to verify that predicted $\text{EAD}$ and $\text{LGD}$ respond monotonically to causal economic drivers (seniority, collateral rank, utilization velocity).
- **Automated Backtesting and Drift Alerts:** Continuously tests forecasts against realized quarterly outcomes—firing an automated **model drift alert** requiring recalibration if, for example, realized defaults breach upper control confidence bounds for two consecutive quarters.

Section 7.6 implements these principles computationally through $\text{CCF}$ regression, discounted economic $\text{LGD}$, and independent two-model validation under population drift.

---

# 7.6 Applied Modelling Labs: EAD/LGD Simulation and Two-Model Validation

## Part 1: Simulating CCF Regression and Economic LGD

`Live_EAD_LGD_Simulation1.ipynb` operates on two synthetic tables:
- `revolving_facilities_ead.csv`: **$1{,}200$ revolving credit facilities** (sanctioned limit, pre-default drawn balance, pre-default utilization, default drawn balance, `defaulted_flag`).
- `defaulted_accounts_recovery_cashflows.csv`: **$400$ defaulted accounts** ($\text{EAD}$, collateral value, nominal cash recoveries, direct workout costs, `months_to_final_recovery`).

### 1. Empirical CCF Estimation and Linear Regression

Realized $\text{CCF}$ is computed **strictly on defaulted facilities** (`defaulted_flag == 1`), as non-defaulted accounts lack an observed default-day drawdown balance. For each defaulted facility $i$:

$$
\text{CCF}_i = \operatorname{clip}\!\left(\frac{\text{Drawn}_{\text{default}, i} - \text{Drawn}_{\text{pre-default}, i}}{\text{Credit Limit}_i - \text{Drawn}_{\text{pre-default}, i}},\; 0,\; 1\right)
$$

Clipping onto $[0, 1]$ handles raw banking anomalies such as pre-default paydowns (negative ratios) and accrued penalties or bank limit cuts pushing $\text{Drawn}_{\text{default}, i}$ above $\text{Credit Limit}_i$ (ratios $> 1$). Splitting the defaulted cohort **$75\%$ train / $25\%$ test** and fitting univariate OLS predicting $\text{CCF}$ from `utilization_pre_default` yields:
- **Sample attrition & mean:** **$130$ of $1{,}200$ facilities defaulted** ($\approx 10.8\%$), with empirical mean **$\text{CCF} = 0.141$ ($14.1\%$)**.
- **Univariate OLS fit:** Positive slope **$0.096$** and intercept **$0.090$**, but out-of-sample **test $R^2 = -0.102$** ($10.2\%$ worse squared error than predicting the constant test mean).
- **Diagnostic takeaway:** A static pre-default utilization level omits trajectory and structural drivers—drawdown velocity, rating migrations, sector stress, deposit erosion, covenant constraints, and tenure—confirming that effective $\text{CCF}$ modeling requires richer multi-feature dynamic models.

### 2. Undiscounted vs. Economic (Discounted) LGD

Using the $400$ defaulted accounts, the lab contrasts nominal recovery against time-value-adjusted recovery at annual **discount rate $r = 9\%$** using a **single-payment timing proxy** $t_i = \text{months\_to\_final\_recovery}_i$ (production systems discount each individual inflow and outflow separately from its exact transaction date):

- **Undiscounted (Nominal) $\text{LGD}$:**
  $$
  \text{LGD}_{\text{undiscounted}, i} = \operatorname{clip}\!\left(1 - \frac{\text{Recovered}_{\text{total}, i} - \text{Workout Cost}_i}{\text{EAD}_i},\; 0,\; 1\right)
  $$
- **Economic (Discounted) $\text{LGD}$:**
  $$
  \begin{aligned}
  \text{Recovered}_{\text{discounted}, i} &= \frac{\text{Recovered}_{\text{total}, i}}{(1 + r)^{t_i / 12}} \\
  \text{LGD}_{\text{economic}, i} &= \operatorname{clip}\!\left(1 - \frac{\text{Recovered}_{\text{discounted}, i} - \text{Workout Cost}_i}{\text{EAD}_i},\; 0,\; 1\right)
  \end{aligned}
  $$

**Simulation Findings:**
- **Portfolio-wide discounting impact:** Across all $400$ accounts, **mean undiscounted $\text{LGD} = 0.768$ ($76.8\%$)** versus **mean economic $\text{LGD} = 0.794$ ($79.4\%$)**—a **$+2.6\text{ percentage-point}$ increase** driven solely by discounting delayed recoveries at $r = 9\%$.
- **Guaranteed monotonicity:** For $t_i > 0$ and $r > 0$, $(1 + r)^{t_i/12} > 1$, guaranteeing $\text{LGD}_{\text{economic}, i} \ge \text{LGD}_{\text{undiscounted}, i}$ (with equality only at zero recovery or active $[0, 1]$ clipping bounds).
- **Widest divergence:** Protracted workouts (large $t_i$) experience exponential present-value erosion, producing the largest spread between economic and undiscounted $\text{LGD}$ and explaining why Basel requires **economic (discounted) $\text{LGD}$**.

## Part 2: Comparative Model Validation — Logistic Regression vs. Random Forest

In `Lab_ModelValidation_TwoModelComparison.ipynb`, **Model Risk Management (MRM)**—the independent second-line validation team organizationally separated from model developers—benchmarks two $\text{PD}$ classifiers trained on `model_validation_dev_sample.csv` and evaluated on a drifted `model_validation_current_sample.csv`:
- **Candidate 1 — Logistic Regression** (`max_iter=1000`): Smooth linear-in-log-odds baseline.
- **Candidate 2 — Random Forest** (`n_estimators=300`, `max_depth=6`): Depth-capped tree ensemble.

Both use eight retail features: `age`, `monthly_income`, `existing_loans`, `credit_utilization` (drawn share of revolving limit), `delinquencies_24m` (late/missed payment count over $24$ months), `employment_years`, `loan_amount`, and `dti_ratio` (**Debt-to-Income ratio**: monthly debt service divided by monthly income).

### Pillar 1: Population Stability Index (PSI) — Input Drift Detection

To detect **covariate (input) drift** per feature, the development distribution is partitioned into **$B = 10$ quantile bins** (deciles, with outermost bounds extended to $-\infty$ and $+\infty$). Proportions $p_{\text{dev}, j}$ and $p_{\text{cur}, j}$ in each development bin are floored at **$10^{-4}$** to avoid division by zero or $\ln(0)$:

> [!abstract] Definition: Population Stability Index (PSI)
> $$
> \text{PSI} = \sum_{j=1}^{B} \left(p_{\text{cur}, j} - p_{\text{dev}, j}\right) \ln\!\left(\frac{p_{\text{cur}, j}}{p_{\text{dev}, j}}\right)
> $$
> Standard banking drift governance thresholds:
> - **$\text{PSI} < 0.10$ — STABLE:** Negligible distributional shift.
> - **$0.10 \le \text{PSI} < 0.25$ — WATCH:** Moderate shift requiring monitoring and root-cause analysis.
> - **$\text{PSI} \ge 0.25$ — SIGNIFICANT SHIFT:** Major shift warranting recalibration or redevelopment.

Algebraically, $\text{PSI} = D_{\text{KL}}(p_{\text{cur}} \parallel p_{\text{dev}}) + D_{\text{KL}}(p_{\text{dev}} \parallel p_{\text{cur}})$—the **symmetric Kullback–Leibler (Jeffreys) divergence**. Since $(p_{\text{cur}, j} - p_{\text{dev}, j})$ and $\ln(p_{\text{cur}, j} / p_{\text{dev}, j})$ always share the same sign, every summand is nonnegative ($\text{PSI} \ge 0$, equal to $0$ iff distributions match identically).

### Pillar 2: Discrimination Stability (ROC-AUC Decay)

MRM measures rank-order decay between development and current samples:

$$
\Delta\text{AUC} = \text{AUC}_{\text{dev}} - \text{AUC}_{\text{cur}}
$$

Contrasting $\Delta\text{AUC}$ across Logistic Regression and Random Forest diagnoses generalization under drift: although the Random Forest frequently achieves higher $\text{AUC}_{\text{dev}}$ by fitting complex splits, it can suffer steeper $\Delta\text{AUC}$ decay when its top-importance split features experience `WATCH` or `SIGNIFICANT SHIFT` drift under Pillar 1.

### Pillar 3: Calibration Back-Testing (Exact Binomial Test)

Because rank-order metrics ($\text{AUC}$) are invariant to monotonic probability rescaling (e.g., halving or doubling every $\widehat{\text{PD}}_i$), MRM tests portfolio-level probability accuracy across $n$ current accounts using mean predicted probability $\bar{p} = \frac{1}{n}\sum_{i=1}^{n} \widehat{\text{PD}}_i$ and observed default count $k = \sum_{i=1}^{n} y_i$ via a two-sided **exact binomial test** (`scipy.stats.binomtest(k, n, p=avg_pd)`):

$$
H_0: p_{\text{true}} = \bar{p} \quad \text{vs.} \quad H_1: p_{\text{true}} \neq \bar{p}
$$

- **$p\text{-value} > 0.05$:** Insufficient evidence to reject $H_0$; the model **passes** portfolio-level calibration back-testing.
- **$p\text{-value} \le 0.05$:** Systematic miscalibration—either **under-prediction** ($k / n > \bar{p}$, causing $\text{EL}$ under-provisioning and inadequate capital) or **over-prediction** ($k / n < \bar{p}$, causing uncompetitive overpricing).

### Model Certification Trade-Offs and Production Sign-Off Gaps

1. **Calibration vs. Discrimination in Certification:** In capital and provisioning models, systematic miscalibration is typically more hazardous than a slight loss in rank-ordering. If one candidate passes the binomial back-test while a slightly higher-$\text{AUC}$ rival fails calibration, MRM favors the well-calibrated, drift-stable model for **interim recertification** (while noting that high-$\text{AUC}$ models with level bias can potentially be rescued via post-hoc **recalibration**).
2. **Additional Requirements for Full Production Sign-Off:** Beyond feature $\text{PSI}$, portfolio $\text{AUC}$, and portfolio-level binomial testing, MRM requires four further checks:
   - **Score-level $\text{PSI}$:** Detects distributional drift in predicted $\widehat{\text{PD}}$ outputs caused by compounding multi-feature shifts.
   - **Granular bucket-level calibration:** Evaluates calibration across risk deciles or rating grades (via reliability diagrams, **Hosmer–Lemeshow test**, or **Brier score**), preventing offsetting under- and over-predictions across tails from masking miscalibration in a portfolio average.
   - **Correlated defaults and macroeconomic stress testing:** Relaxes the binomial test's i.i.d. default assumption, accounting for macro-induced default correlation where true variance exceeds $n\bar{p}(1 - \bar{p})$.
   - **Explainability, fairness, and governance controls:** Audits SHAP attributions/coefficient signs for economic soundness, verifies fair-lending compliance, enforces regulatory floors, completes documentation, and configures live drift alerts.

> [!summary] Week 7 Core Takeaways
> - **Facility Structure Drives Risk:** Term loans amortize deterministically with stable collateral coverage, whereas revolving facilities carry pre-default drawdown risk ($\text{LEF}$ / $\text{CCF}$) that simultaneously elevates $\text{EAD}$ and dilutes collateral coverage to raise $\text{LGD}$.
> - **LGD Is Dynamic Economic Severity:** $\text{LGD} = 1 - \text{Recovery Rate}$ depends on claim seniority, collateral liquidity, workout costs, time-value discounting (**economic vs. undiscounted $\text{LGD}$**), and negative default–recovery correlation (**Downturn $\text{LGD}$**).
> - **Maturity Multiplies Capital:** Longer-dated corporate exposures incur credit migration risk captured by Basel II $\text{MA}$, which equals $1.0$ at $M = 1$ year and scales required capital upward—most steeply in relative terms for low-$\text{PD}$ exposures.
> - **Data Quality & Governance Are Binding Constraints:** MNAR missingness and benign-period calibration severely bias $\text{EAD}/\text{LGD}$ models; production readiness requires clean data pipelines alongside regulatory validation ($\text{PSI}$, $\text{AUC}$ stability, binomial back-testing) and XAI monitoring.

Whereas Weeks 6 and 7 analyzed $\text{PD}$, $\text{EAD}$, and $\text{LGD}$ primarily through bespoke corporate facilities, collateral workouts, and revolving lines, **Week 8** shifts to high-volume standardized **retail credit portfolios**—examining Basel retail asset correlations, $\text{WoE}/\text{IV}$ and $\text{PDO}$ credit scorecards, credit bureaus and policy overrides, and sample-selection bias via **reject inference**.

---

# Skeleton Index

## 7.1 Types of Exposures: Term Loans vs. Revolving Credit

**[Expected Loss Decomposition & Role of EAD and LGD]**
- State the Expected Loss ($\text{EL}$) equation, specify the domain/units and distinct economic role of each parameter, and explain how $\text{EAD}$ and $\text{LGD}$ extend Week 6's $\text{PD}$ framework.
- Explain why $\text{EAD}$ must be established before $\text{LGD}$ carries economic weight for a bank's capital reserves, and contrast the broad drivers of $\text{PD}$ against those of $\text{EAD}$ and $\text{LGD}$.

### Fund-Based vs. Non-Fund-Based Lending

**[Credit Facilities and Balance-Sheet Boundary]**
- Disambiguate the common banking usages of the term *credit* and define fund-based lending versus non-fund-based lending with standard examples of each.
- Trace the mechanism by which a letter of credit (LC) or bank guarantee (performance guarantee) generates fee income as an off-balance-sheet contingent liability and converts into a fund-based exposure upon counterparty failure.
- Explain the conceptual role of a Credit Conversion Factor ($\text{CCF}$) in bringing non-fund-based commitments into $\text{EAD}$ and risk-weighted assets ($\text{RWA}$).

### Classification of Fund-Based Facilities by Tenure and Flexibility

**[Structural Taxonomy of Funded Loans]**
- List the four structural dimensions used by credit risk systems to classify fund-based facilities, and distinguish the lending sense of *short-term* vs. *long-term* from the market-trading sense.
- Compare short-term loans, long-term (term) loans, and revolving credit facilities across maturity horizon, primary purpose (working capital and current assets vs. non-current fixed assets), disbursement mechanism (including amortizing schedules vs. sanctioned credit limits), primary repayment source, and pre-default exposure path.
- Explain the operational mechanics of cash credit (CC) accounts, secured overdrafts (OD), and retail credit cards.
- Define an evergreen revolving facility and explain its distinct risk profile relative to term loans and periodically reviewed credit lines.

### Why Facility Structure Dictates Both EAD and LGD

**[Term Loan vs. Revolving Pre-Default Exposure and LGD Spillover]**
- Contrast the $\text{EAD}$ formulation for a fully disbursed term loan (including accrued interest) against that for a revolving credit facility partitioned into sanctioned limit, drawn balance, and undrawn commitment.
- Explain the "run to default" mechanism for distressed revolving borrowers (contrasting liquidity-strained firms with strategic defaulters or stressed cardholders) and articulate the bank's real-time dilemma when considering freezing a working capital line.
- Describe how empirical $\text{CCF}$ behaves across benign economic periods versus severe downturns or acute distress.
- Define $\text{LGD}$ in terms of $\text{EAD}$, net recovery, and the recovery rate, and trace the complete causal chain linking liquidity distress on revolving facilities to $\text{EAD}$, collateral coverage dilution, $\text{LGD}$, unexpected losses, and Basel III regulatory capital reserves.
- Critique three common credit risk misconceptions regarding facility commitments vs. exposure, inherent risk of revolving flexibility, and static $\text{EAD}$.

**[Worked Examples]**
- **Example (Classifying Credit Facilities by Type):** A manufacturing company approaches a bank for two distinct credit facilities: (a) Facility A — a $4\text{-year}$ loan to purchase specialized manufacturing machinery, to be repaid from the firm's projected operating cash flows; and (b) Facility B — a flexible working capital line that the company can draw and repay repeatedly over the year as its inventory and receivables cycle turns over. Classify both facilities and explain why accurate classification is essential for risk modeling.
- **Example (Divergent EAD Behaviour and CCF Sensitivity Across Facility Types):** A bank extends two $\$5\text{ million}$ credit facilities to two different corporate borrowers entering financial distress: Borrower A holds a fully disbursed term loan whose principal has amortized down to an outstanding balance of $\$4.2\text{ million}$, while Borrower B holds a $\$5\text{ million}$ revolving credit line with $\$2\text{ million}$ currently drawn and $\$3\text{ million}$ undrawn. (1) Compute $\text{EAD}$ for both borrowers assuming a calibrated $\text{CCF}$ of $0.65$ for Borrower B. (2) Evaluate the sensitivity of Borrower B's $\text{EAD}$ if accelerating distress drives $\text{CCF}$ up to $0.85$, versus if strict covenant monitoring suppresses $\text{CCF}$ down to $0.20$.

### Applied AI and Machine Learning for Exposure Classification and Monitoring

**[Automated Exposure Pipelines]**
- Explain how NLP document parsing (on credit agreements and term sheets), transactional anomaly detection, dynamic facility-level $\text{CCF}$ models (including drawdown velocity and covenant headroom features), and proactive mitigation workflows (including capital charge recalculation) work together to classify and monitor exposures.

## 7.2 Key Drivers of EAD and LGD

**[Breakdown of Static Origination Assumptions]**
- Analyze why locking $\text{EAD}$ and $\text{LGD}$ at origination constants breaks down during an economic downturn.

### Drivers of Exposure at Default (EAD)

**[Outstandings and Undrawn Commitments]**
- Distinguish between outstandings (on-balance-sheet exposure) and undrawn commitments (contingent exposure), and explain the mechanism of moral hazard driving pre-default drawdowns.

**[The Loan Equivalency Factor (LEF)]**
- Explain why an undrawn credit line constitutes a financial option for the borrower and why its drawdown proportion must be treated as a stochastic variable.
- Define the Loan Equivalency Factor ($\text{LEF}$, also denoted $\text{LEQ}$), state its domain and the dynamic $\text{EAD}$ formula, and clarify its working terminological distinction from regulatory $\text{CCF}$.
- Compare typical empirical $\text{LEF}$ behavior across investment-grade corporates, mid-market firms, distressed high-yield borrowers, and retail credit cards (defining investment-grade vs. high-yield).

**[Covenants, Embedded Options, and Information Asymmetry]**
- Define loan covenants (affirmative, negative, and financial-ratio) and explain how covenants and drawdown rights act as competing embedded options for lender and borrower.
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
- Outline the four-step dynamic framework integrating ML for $\text{EAD}$ and $\text{LGD}$ management (dynamic $\text{LEF}$ prediction, segmented recovery and cost modeling with workout text mining, automated covenant tracking, and macroeconomic stress linkage).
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
- Critique four dangerous $\text{LGD}$ modeling myths (constant $\text{LGD}$, lossless senior secured loans, total-loss unsecured loans, and negligible maturity adjustments).

### The Basel II Maturity Adjustment (MA)

**[Tenor Risk and Credit Migration Risk]**
- Explain why a longer-dated loan carries greater risk than an otherwise identical shorter-dated loan—even over a one-year measurement horizon—distinguishing outright default horizon risk from credit migration risk and tracing the mark-to-market pricing mechanism of a rating downgrade.

**[Basel II IRB RWA and Maturity Adjustment Equations]**
- State the Basel II Internal Ratings-Based (IRB) Risk-Weighted Assets ($\text{RWA}$) equation, the Maturity Adjustment ($\text{MA}$) formula, and the smoothed maturity-sensitivity parameter $b$ formula (identifying its empirical KMV-style migration modeling origin).
- Interpret every factor and scaling constant in the $\text{RWA}$ and $\text{MA}$ formulas (including the capital-to-$\text{RWA}$ conversion constant, $\text{WCDR}$, the unexpected loss term, effective maturity $M$, and the input convention for $\text{PD}$ inside $\ln(\text{PD})$).
- Evaluate $\text{MA}$ at the unit (baseline) one-year effective maturity $M$, rewrite $\text{MA}$ to reveal its dependence on $M$ and $b$, and analyze how $\text{MA}$ responds to changes in both $M$ and $\text{PD}$.
- Provide the economic intuition behind the inverse sensitivity of $\text{MA}$ to $\text{PD}$, and distinguish the behavior of the relative multiplier $\text{MA}$ from total dollar $\text{RWA}$ across high-grade versus lower-grade borrowers.

**[Worked Example]**
- **Example (Applying the Basel II Maturity Adjustment):** A bank holds a $\$100\text{ million}$ portfolio of loans to A-rated corporate borrowers with an estimated $\text{PD} = 0.1\%$ ($0.001$), an $\text{LGD} = 60\%$, and an average maturity of $M = 2.5\text{ years}$. Compute the maturity-sensitivity parameter $b$ and the Maturity Adjustment factor $\text{MA}$, and interpret the capital impact relative to a $1\text{-year}$ portfolio.

### Seven-Step Strategic Framework and AI/ML in Modern LGD Modelling

**[End-to-End LGD Workflow]**
- Outline the seven-step strategic framework for modern $\text{LGD}$ modeling.
- Define the Loan-to-Value ($\text{LTV}$) ratio (and the related notion of *collateral margin*), explain why survival analysis is essential for modeling workout duration under data censoring (incomplete / right-censored workouts), and describe the role of Automated Valuation Models (AVMs) and facility-level tree/boosting models.

## 7.4 EAD Modelling: Behavioural Models and Credit Conversion Factors

### Behavioural Modelling via the Loan Equivalency Factor (LEF)

**[Empirical Cohort-Based LEF Estimation]**
- Define facility utilization, explain why behavioral $\text{LEF}$ models are estimated retrospectively from historical cohorts of defaulted borrowers comparing an earlier observation point against default day, and state why freezing $\text{EAD}$ at current utilization fails.
- State and interpret the empirical formula for $\text{LEF}$ in terms of observation-date utilization $a\%$ and default-date utilization $b\%$, show its equivalence to the currency-balance drawdown ratio under a constant sanctioned limit, and identify the numerical instability hazard when $a\%$ lies very close to full utilization.

**[Worked Example]**
- **Example (Computing the Behavioural Loan Equivalency Factor):** A bank analyzes historical records of borrowers who eventually defaulted on revolving credit facilities. For one borrower, utilization at the periodic observation point was $a\% = 30\%$ of the credit limit, and utilization at the time of default had climbed to $b\% = 90\%$. Calculate and interpret the borrower's $\text{LEF}$.

### Regulatory Approach: Credit Conversion Factors (CCF)

**[Standardised Conversion into Credit Equivalent and RWA]**
- Define the regulatory Credit Conversion Factor ($\text{CCF}$) and state the equations converting undrawn commitments into an on-balance-sheet credit equivalent, total regulatory $\text{EAD}$, and $\text{RWA}$ (explaining what credit equivalent and risk weight represent).
- Compare behavioral $\text{LEF}$ models against regulatory $\text{CCF}$ tables across data basis, granularity, Basel regulatory scope (Standardised Approach vs. Advanced IRB), and key practical trade-offs.

**[Worked Example]**
- **Example (Applying a Regulatory CCF to a Cash Credit Facility):** A bank extends a cash credit facility of ₹$250$ lakhs to a corporate client, of which ₹$150$ lakhs is currently drawn (which is also the average utilization). Under applicable Basel regulations, the undrawn portion carries a regulatory $\text{CCF}$ of $20\%$. Calculate the credit equivalent of the undrawn commitment and the total credit equivalent exposure ($\text{EAD}$) to be risk-weighted.

### Respecting Contractual Structure: Staged Disbursements

**[Active vs. Bank-Gated Project Loan Tranches]**
- Explain the second banking meaning of the overloaded term *tranche* in staged-disbursement project finance term loans, identify which party holds the embedded option over locked future stages, and state why conversion factors must be restricted to contractually active disbursement stages.

**[Worked Example]**
- **Example (CCF Application on Staged Project Loan Disbursements):** A bank sanctions a long-term project loan of ₹$700$ crores structured into three disbursement stages, each requiring explicit bank approval before activation. Currently, only Stage 1 is active with a limit of ₹$150$ crores, of which the borrower has drawn ₹$50$ crores. Stages 2 and 3 (totalling ₹$550$ crores) have not yet fallen due for disbursement. Assuming a $20\%$ $\text{CCF}$ applies to active undrawn commitments, calculate the correct $\text{EAD}$ and contrast it with the erroneous result obtained by applying $\text{CCF}$ to the full unutilized sanction.

### Machine Learning and NLP in Modern EAD Estimation

**[Sequence Models, Contract Parsing, and Auditability]**
- Explain how time-series/sequence ML models, NLP contract validation on staged-disbursement clauses, and explainability tools strengthen modern $\text{EAD}$ estimation and support supervisory approval.

## 7.5 Issues: Data Quality, Model Uncertainty, and Regulatory Constraints

**[Temporal Disconnect and Breakdown of Parameter Independence]**
- Explain why $\text{PD}$, $\text{EAD}$, and $\text{LGD}$ remain uncertain despite the simplicity of the $\text{EL}$ equation, detailing both the temporal disconnect between historical calibration and future shock realization and the statistical flaw in treating $\text{PD}$, $\text{EAD}$, and $\text{LGD}$ as independent across macroeconomic cycles.

### 1. Data Quality Challenges and Proxy Bias

**[Parameter-Specific Data Hazards and Non-Random Missingness]**
- Identify the distinct data quality hazards afflicting $\text{PD}$ (consistent default definitions, low-default portfolios, class imbalance), $\text{EAD}$ (historical tracking gaps and mid-year limit revisions across legacy IT systems), and $\text{LGD}$ (manual workout logging across fragmented units and data censoring from incomplete workouts).
- Explain how non-random missingness turns naive industry-average proxy imputation into systematic bias, define accounting *provisioning*, and justify why data quality—rather than algorithmic complexity—is the binding constraint in credit risk modeling.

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
- Analyze the three interlocked business objectives every credit-modeling choice serves (quantifying true risk, sizing the capital buffer, and optimal pricing under competitive rate caps).
- Contrast how economic materiality and regulatory regime dictate vastly different modeling depths for fully secured gold loans versus large corporate or housing loans under Advanced IRB.

### 4. Explainable AI (XAI) and Continuous Model Governance

**[Four Automated Governance Pillars]**
- Explain the accuracy versus interpretability trade-off facing machine learning models under Advanced IRB.
- Describe the four automated pillars of modern model risk governance: pre-model data quality screening, ensemble uncertainty quantification, explainable AI feature attribution (e.g., SHAP), and automated backtesting with model drift alerts.

## 7.6 Applied Modelling Labs: EAD/LGD Simulation and Two-Model Validation

### Part 1: Simulating CCF Regression and Economic LGD

**[Empirical CCF Estimation and Linear Regression]**
- State the cohort-selection rule determining which revolving facilities are used to compute realized $\text{CCF}$, and explain why non-defaulted accounts are excluded.
- State the clipped empirical formula for facility-level realized $\text{CCF}_i$, explaining each variable and why raw conversion ratios can fall outside the unit interval before clipping.
- Interpret the out-of-sample $R^2$ diagnostic observed when fitting univariate OLS regression of realized $\text{CCF}$ on `utilization_pre_default` alone, and list the key omitted behavioral and structural drivers required to model drawdown risk effectively.

**[Undiscounted vs. Economic (Discounted) LGD]**
- Explain the economic rationale for discounting delayed workout recoveries back to the date of default using an annual discount rate $r$.
- State the simulation formulas for undiscounted (nominal) $\text{LGD}_i$, discounted recovery using the single-payment timing proxy $t_i$, and economic (discounted) $\text{LGD}_i$, noting how this single-payment approximation differs from multi-cash-flow production workouts.
- Analyze how discounting delayed recoveries changes facility-level and portfolio-average $\text{LGD}$ relative to undiscounted $\text{LGD}$ (stating the mathematical condition for the inequality and when equality can hold), and identify which types of defaulted accounts experience the widest divergence between the two measures.

### Part 2: Comparative Model Validation — Logistic Regression vs. Random Forest

**[Validation Setup and MRM Role]**
- Explain the organizational role of Model Risk Management (MRM) as an independent validation function, and compare the structural characteristics of the two candidate $\text{PD}$ model families evaluated on the development versus drifted current samples (Logistic Regression vs. Random Forest), including defining `credit_utilization`, `delinquencies_24m`, and `dti_ratio`.

**[Pillar 1: Population Stability Index (PSI) — Input Drift Detection]**
- Describe the quantile-binning and proportion-flooring preprocessing steps used to compute feature-level $\text{PSI}$ between development and current samples (including how outer boundaries handle extreme out-of-range values).
- State the formula for $\text{PSI}$, identify its information-theoretic equivalence, establish its sign/range properties, and recall the three standard banking governance drift zones and their decision thresholds.

**[Pillar 2: Discrimination Stability (ROC-AUC Decay)]**
- Define $\Delta\text{AUC}$ comparing development and current samples, and explain how contrasting $\Delta\text{AUC}$ across Logistic Regression and Random Forest diagnoses generalization versus overfitting under feature drift flagged by $\text{PSI}$.

**[Pillar 3: Calibration Back-Testing (Exact Binomial Test)]**
- Explain why strong $\text{AUC}$ discrimination does not guarantee accurate Expected Loss or capital estimates.
- Specify the portfolio-level average predicted probability $\bar{p}$, observed default count $k$, and two-sided exact binomial hypothesis test used for calibration back-testing, and interpret the practical banking consequences of passing versus failing (under-prediction vs. over-prediction).

**[Model Certification Trade-Offs and Production Sign-Off Gaps]**
- Evaluate the MRM certification trade-off when one candidate model remains better calibrated under drift while a competing model retains marginally higher $\text{AUC}$ (distinguishing interim recertification from recalibration vs. outright rejection).
- Identify four additional validation checks beyond feature-level $\text{PSI}$, portfolio $\text{AUC}$, and the portfolio-level binomial test required prior to full production sign-off (score-level $\text{PSI}$, granular bucket-level calibration metrics and why portfolio averages can mislead, correlated defaults/macro stress testing addressing the binomial test's independence assumption, and explainability/fairness/governance controls).
