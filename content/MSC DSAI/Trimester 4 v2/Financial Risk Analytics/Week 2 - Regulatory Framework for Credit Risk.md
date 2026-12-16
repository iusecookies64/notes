# 2.1 Overview and Historical Evolution of the Basel Framework

Week 1 examined internal bank credit operations: maturity transformation of deposits into loans, underwriting via the 5 Cs, early delinquency tracking, NPA classification under IRAC norms, and the distinction between *expected* losses (covered by provisions) and *unexpected* losses (absorbed by regulatory capital). Week 2 shifts from internal credit administration to the **global and domestic regulatory architecture** governing bank solvency and liquidity—tracing the evolution of the **Basel Accords**, the **Basel III Stability Stack**, **Standardised** versus **Internal Ratings-Based (IRB)** risk-weight measurement, **Capital Adequacy Ratio ($\text{CAR}$)** constraints on lending and pricing, and applied **Monte Carlo logistic regression stress testing**.

## Why Banks Need Capital Regulation

Unlike non-financial corporations funded heavily by owners' equity, commercial banks operate under extreme **leverage**: typically $\approx 10\%$ **shareholders' equity** (owner-contributed capital plus retained earnings) and $\approx 90\%$ debt—customer deposits and **wholesale borrowings** (large, typically short-term funding raised from other banks, mutual funds, and institutional investors). This leverage enables financial intermediation at scale, but leaves minimal equity cushion against loan losses.

Under the balance-sheet identity $\text{Assets} = \text{Liabilities} + \text{Equity}$, consider a bank with ₹$100\text{ crore}$ in loans funded by ₹$90\text{ crore}$ in deposits and ₹$10\text{ crore}$ in equity. If ₹$12\text{ crore}$ of loans default permanently, assets fall to ₹$88\text{ crore}$ while deposit liabilities remain ₹$90\text{ crore}$; equity drops to $-\text{₹}2\text{ crore}$, rendering the bank **insolvent**. Because maturity transformation pairs illiquid multi-year loans with on-demand deposits and short-term wholesale funding, even perceived insolvency triggers a **bank run**, wherein depositors and wholesale creditors withdraw simultaneously and transmit contagion across interbank markets.

Traditional reserve rules—such as India's **Cash Reserve Ratio (CRR)** (mandatory cash parked at the central bank) and **Statutory Liquidity Ratio (SLR)** (mandatory holdings in **government / sovereign bonds**, tradable national government debt)—restrict deployable deposit funds to safeguard liquidity, yet do not require owners' equity to scale with asset risk. **Capital adequacy** enforces minimum owner funding—specifically **share capital** (equity raised via share issuance) and **retained profits**—aligning underwriting incentives and placing owner capital ahead of depositors to absorb unexpected losses.

Prior to 1988, fragmented national rules based on unweighted balance-sheet size produced two systemic vulnerabilities:
1. **The Parity Paradox:** Two banks each holding ₹$1{,}000\text{ crore}$ in raw assets required identical capital under unweighted rules, even if Bank A held domestic government bonds while Bank B held **unsecured loans** to weak corporations. Rapid growth in cross-border lending and **derivatives** (contracts whose payoffs and counterparty exposures fluctuate with underlying interest rates, exchange rates, or credit events) magnified this distortion.
2. **Regulatory Arbitrage:**

> [!abstract] Definition: Regulatory Arbitrage
> Regulatory arbitrage occurs when financial institutions exploit differences or loopholes across regulatory regimes—such as migrating risky lending to jurisdictions with weaker capital standards, or shifting exposures off balance sheet into unregulated shadow banking entities—to hold less capital and gain a competitive cost advantage without reducing true economic risk.

Two mechanisms drive this arbitrage: **off-balance-sheet exposures** (binding contingent commitments such as financial guarantees or derivatives obligations excluded from standard balance-sheet assets until triggered) and **shadow banking** (non-bank financial intermediaries conducting credit intermediation without insured deposits or bank capital rules). Loosely regulated jurisdictions undercut conservative peers, triggering a competitive race to the bottom.

In 1974, cross-border bank failures—most notably a German bank collapse—left foreign counterparties with unsettled obligations, freezing international interbank liquidity. In response, central bank governors formed the **Basel Committee on Banking Supervision (BCBS)** at the **Bank for International Settlements (BIS)** in Basel, Switzerland, tasked with establishing uniform international minimum capital standards.

## Basel I (1988 Accord): The First Global Floor

In 1988, the BCBS published **Basel I**, replacing unweighted asset totals with **Risk-Weighted Assets ($\text{RWA}$)** and the **Cooke Ratio**:

> [!abstract] Definition: Risk-Weighted Assets (RWA) and the Cooke Ratio
> Under Basel I, every balance-sheet exposure is scaled by a regulator-prescribed risk weight reflecting its broad risk category:
> $$
> \text{RWA} = \sum_{i} \left(\text{Risk Weight}_i \times \text{Exposure Amount}_i\right)
> $$
> The **Cooke Ratio** requires a bank's total regulatory capital to equal at least $8\%$ of its total risk-weighted assets:
> $$
> \frac{\text{Total Capital}}{\text{RWA}} \ge 8\%
> $$

Each exposure's **face value** (stated principal owed) is multiplied by its category risk weight, converting heterogeneous assets into corporate-loan-equivalent units against which at least $8\%$ capital must be held. Basel I grouped assets into four fixed buckets, relying on **OECD** (Organisation for Economic Co-operation and Development) membership as a proxy for sovereign and bank safety:

| Asset Category (Basel I) | Fixed Risk Weight |
| :--- | :---: |
| Domestic / OECD sovereign government bonds | $0\%$ |
| Claims on stable OECD banks | $20\%$ |
| Residential mortgages | $50\%$ |
| Standard corporate loans | $100\%$ |

> [!example] Example: Computing RWA and Capital Under Basel I
> A bank holds a portfolio consisting of three assets: ₹$100\text{ crore}$ in standard corporate loans, ₹$10\text{ crore}$ in government bonds, and ₹$50\text{ crore}$ in residential mortgages. Using the Basel I fixed risk weights and the $8\%$ Cooke Ratio, calculate the bank's total Risk-Weighted Assets ($\text{RWA}$) and its minimum required capital.

**Solution:**
Applying the Basel I weights ($1.00$ corporate, $0.00$ sovereign, $0.50$ residential mortgage):
$$
\begin{aligned}
\text{RWA} &= (1.00 \times 100) + (0.00 \times 10) + (0.50 \times 50) \\
           &= 100 + 0 + 25 = \text{₹}125\text{ crore}
\end{aligned}
$$
Although nominal assets equal ₹$160\text{ crore}$, risk-weighted assets equal ₹$125\text{ crore}$. Applying the $8\%$ Cooke Ratio gives:
$$
\text{Capital Required} = 8\% \times \text{₹}125\text{ crore} = \text{₹}10\text{ crore}
$$
The bank must hold at least **₹$10\text{ crore}$** in regulatory capital. $\blacksquare$

Basel I's simplicity created severe structural flaws. Every corporate loan received a flat $100\%$ risk weight regardless of credit quality: a ₹$100\text{ crore}$ loan to a $\text{AAA}$-rated multinational required the exact same ₹$8\text{ crore}$ capital as a ₹$100\text{ crore}$ loan to a $\text{B}$-rated startup (on external rating scales from $\text{AAA}$ down to $\text{D}$, detailed in Section 2.3). Furthermore, linear summation ignored **portfolio diversification** and **borrower concentration**. Because equal capital charges yielded higher returns on riskier borrowers, banks shifted away from low-**interest-margin** $\text{AAA}$ loans toward high-yield risky corporates inside the same $100\%$ bucket *(note: here **interest margin** denotes the spread between loan interest earned and deposit funding cost)*—generating within-bucket regulatory arbitrage.

## Basel II (2004): Risk Sensitivity and the Three Pillars

Published in 2004, **Basel II** aligned capital charges with underlying credit quality across a **Three-Pillar Architecture**:

1. **Pillar 1 — Minimum Capital Requirements:** Expanded explicit capital charges beyond **credit risk** and **market risk** (losses from adverse price shifts in traded securities, currencies, or commodities) to incorporate **operational risk** (losses from failed internal processes, human error, IT failures, fraud, or legal events). For credit risk, Basel II replaced flat corporate weights with two risk-sensitive methods (Section 2.3): the **Standardised Approach (SA)** (mapping external ratings to risk weights, e.g., $20\%$ for $\text{AAA}$ corporates) and the **Internal Ratings-Based (IRB) Approach** (using regulator-approved internal statistical models).
2. **Pillar 2 — Supervisory Review:** Empowered national supervisors to audit internal risk governance and capital planning, imposing bank-specific capital add-ons for risks not captured in Pillar 1.
3. **Pillar 3 — Market Discipline:** Mandated standardized public disclosures of risk exposures, capital structure, and modeling assumptions so market participants could price bank risk accurately.

Despite greater risk sensitivity, the **2007–2009 Global Financial Crisis** forced emergency taxpayer **bailouts** across banks reporting $> 8\%$ capital ratios, exposing four critical blind spots in Basel II:
- **Flawed Risk Models and Ratings:** Banks pooled mortgages into tiered tradable instruments via **securitisation**—creating **mortgage-backed securities (MBS)** sliced into risk-ordered **tranches**. Rating agencies assigned $\text{AAA}$ ratings to complex tranches by underestimating correlated nationwide housing declines, artificially depressing risk weights.
- **Poor Capital Quality:** Numerators relied heavily on **hybrid or debt-like instruments** with fixed/expected coupon obligations that could not absorb losses on a **going-concern** basis (while the bank remained open and operating).
- **Excessive Leverage:** Low modelled risk weights enabled massive balance sheets atop thin common-equity cushions.
- **Absence of Liquidity Safeguards:** Basel II regulated long-run **solvency** ($\text{Assets} > \text{Liabilities}$) without enforcing short-term **liquidity**, leaving solvent-looking banks vulnerable to overnight freezes when wholesale funding stopped rolling over.

## Basel III (2010 Onwards): Multi-Layered Micro- and Macroprudential Reforms

Finalized from 2010 onward, **Basel III** reinforced Basel II's Three Pillars while shifting from a purely **microprudential** lens (individual institution soundness) to add a **macroprudential** overlay addressing systemic contagion, fire sales, and **procyclicality** (regulatory capital dynamics amplifying boom-bust credit cycles, analyzed in Section 2.4):

- **Pillar 1 — Capital Quality, Buffers, and Non-Viability:**
  - Raised minimum **Common Equity Tier 1 ($\text{CET1}$)**—pure share capital and retained profits net of **regulatory deductions** (stripping out intangible assets such as goodwill)—to $4.5\%$ of $\text{RWA}$.
  - Added a permanent $2.5\%$ $\text{CET1}$ **Capital Conservation Buffer (CCB)** (effective normal-times $\text{CET1} = 7\%$), restricting **discretionary distributions** (dividends, share buybacks, executive bonuses) when breached.
  - Added a macroprudential **Countercyclical Capital Buffer (CCyB)** ($0\%\text{--}2.5\%$ of $\text{RWA}$ in $\text{CET1}$) activated during credit booms and released in downturns.
  - Mandated **loss absorption at the Point of Non-Viability (PONV)**—requiring all non-common regulatory capital instruments to be permanently written off or converted into common equity at non-viability, curbing **moral hazard** by imposing losses on private investors rather than taxpayers.
- **Pillar 1 — Enhanced Risk Coverage:**
  - Revised standardised approaches for **credit risk**, **market risk**, **credit valuation adjustment (CVA) risk** (mark-to-market derivatives losses caused by counterparty credit deterioration prior to default), and **operational risk**.
  - Constrained **internal models** to curb unwarranted cross-bank $\text{RWA}$ dispersion.
  - Strengthened **Counterparty Credit Risk (CCR)** (replacement-cost risk on derivatives/securities financing prior to settlement), incentivizing clearing through **Central Counterparties (CCPs)** (centralized clearinghouses interposing between buyers and sellers and collecting daily margin), introducing a revised standardised CCR method, and increasing charges on inter-financial exposures.
  - Reformed **securitisations** by reducing mechanical reliance on external ratings, simplifying capital formulas, and raising charges on riskier tranches.
  - Introduced explicit capital requirements for **CCP exposures** and **equity investments in funds**.
  - Imposed a **revised output floor** pegged to standardised approaches, bounding model-driven $\text{RWA}$ reductions.
- **Pillar 1 — Containing Leverage:** Added a non-risk-based **Leverage Ratio** ($\ge 3\%$) across on- and off-balance-sheet exposures.
- **Pillar 2 — Risk Management, Supervision, and IRRBB:** Tightened governance, executive compensation, valuation, forward-looking stress testing, **supervisory colleges** (cross-border regulatory coordination groups), and **Interest Rate Risk in the Banking Book (IRRBB)** (margin/value sensitivity of traditional deposit-loan books to interest-rate shifts), adding stricter outlier thresholds and an updated standardised framework.
- **Pillar 3 — Revised Market Discipline:** Standardized prudential disclosure dashboards for cross-bank comparability.
- **Global Liquidity Standards and Supervisory Monitoring:** Introduced the **$30$-day Liquidity Coverage Ratio (LCR)** and **$1$-year Net Stable Funding Ratio (NSFR)**, supported by common supervisory tracking including **intraday liquidity** monitoring.
- **Systemically Important Banks (SIBs) and Large Exposures:** Established methodologies for **Global Systemically Important Banks (G-SIBs)** and **Domestic Systemically Important Banks (D-SIBs)** requiring **Higher Loss Absorbency (HLA)** capital surcharges, alongside a **Large Exposures regime** capping single-counterparty and connected-group concentration.

| Feature | Basel I (1988) | Basel II (2004) | Basel III (2010 & Reforms) |
| :--- | :--- | :--- | :--- |
| **Core Focus** | First global credit capital floor | Risk-sensitive capital & $3$ pillars | Capital quality, macroprudential buffers, leverage, liquidity, systemic risk |
| **Credit Risk Weights** | Crude fixed weights ($0\%, 20\%, 50\%, 100\%$) | External ratings (SA) or internal models (IRB) | Revised SA, constrained IRB, output floor, reformed securitisation/CCR |
| **Risks Covered** | Credit risk (later market risk) | Credit, market, and operational risk | Credit, market, operational, CVA, CCR, IRRBB, liquidity, systemic risk |
| **Capital Quality & Buffers** | $8\%$ total capital (Cooke Ratio) | $8\%$ total capital; weak equity definition | $\text{CET1} \ge 4.5\%$, $\text{Tier 1} \ge 6\%$, Total $\ge 8\%$ + CCB ($2.5\%$) + CCyB ($0\%$–$2.5\%$) + PONV |
| **Non-Risk Backstop & Liquidity** | None | None | Leverage Ratio ($\ge 3\%$), LCR ($30$-day), NSFR ($1$-year) |
| **Systemic Oversight** | None | Microprudential focus | G-SIB / D-SIB surcharges & Large Exposures regime |

> [!warning] Structural Limitations of the Basel Framework
> Three constraints limit regulatory effectiveness:
> 1. **Historical Lag:** Risk weights are calibrated on historical crisis data and can lag financial innovation and regime shifts.
> 2. **Shadow Banking Arbitrage:** Stricter bank capital charges incentivize credit migration into less-regulated non-bank intermediaries.
> 3. **Non-Binding Global Enforcement:** BCBS standards are international soft law requiring domestic enactment; implementation timelines and stringency vary across developed and developing jurisdictions.

> [!summary] Section 2.1 Summary
> Extreme bank leverage and maturity transformation necessitate minimum owner-capital requirements beyond liquidity reserves. Basel I established the $8\%$ Cooke Ratio and $\text{RWA}$ using blunt fixed buckets; Basel II introduced risk-sensitive SA/IRB weights and the Three Pillars before 2008 exposed flawed ratings, weak capital quality, excess leverage, and missing liquidity rules; Basel III added strict $\text{CET1}$ quality rules, CCB/CCyB buffers, PONV write-downs, the $3\%$ leverage backstop, LCR/NSFR liquidity ratios, and SIB/Large Exposure controls.

---

# 2.2 Financial Stability, Capital Quality, and the Basel III Stability Stack

Whereas Section 2.1 traced the historical progression across accords, Section 2.2 specifies the exact **Basel III balance-sheet mechanics**—clarifying what qualifies as loss-absorbing capital in the numerator, how nested capital floors and buffers prevent cliff-edge failures, and how leverage and liquidity ratios constrain balance-sheet structure.

A foundational distinction separates **cash** from **capital**: **cash** sits on the *Assets* side (owned liquidity governed by CRR, SLR, LCR, and NSFR), whereas **capital** sits on the *Liabilities & Equity* side, representing non-deposit, loss-absorbing funding supplied by owners and subordinated investors.

## Capital Quality Tiers and Loss-Absorption Hierarchy

**Financial stability** denotes a bank's capacity to absorb severe credit losses while maintaining credit intermediation through a downturn without failure or public bailouts. Under $\text{Assets} = \text{Liabilities} + \text{Equity}$, writing off ₹$4\text{ crore}$ of uncollectible loans reduces Assets by ₹$4\text{ crore}$; because depositor Liabilities remain fixed, **common equity** must shrink rupee-for-rupee by ₹$4\text{ crore}$. Basel III enforces this real-time absorption through a three-tier hierarchy ranked by permanence and **loss-absorption order**:

> [!abstract] Definition: Basel III Capital Tiers
> 1. **Common Equity Tier 1 ($\text{CET1}$):** Common share capital and retained earnings (net of regulatory deductions). Highest-quality **going-concern** capital absorbing first losses continuously while the bank remains open.
> 2. **Additional Tier 1 ($\text{AT1}$):** Going-concern instruments (qualifying non-cumulative perpetual preferred shares or contingent convertible bonds) absorbing losses after $\text{CET1}$ depletion. $\text{CET1} + \text{AT1} = \text{Total Tier 1 Capital}$.
> 3. **Tier 2 Capital:** Supplementary **gone-concern** capital (qualifying subordinated debt) absorbing losses only upon insolvency, liquidation, or Point of Non-Viability (PONV) to protect depositors and senior creditors.

Each instrument attribute enforces a specific economic safeguard:
- **$\text{CET1}$:** Ordinary shares carry **no maturity date** (shareholders cannot demand principal redemption from the bank) and **optional dividends** (skipping payouts during stress triggers no default).
- **$\text{AT1}$:** Qualifies as going-concern capital via four contractual features: *preferred* (dividend priority over common shares without voting control), *non-cumulative* (skipped crisis coupons/dividends are permanently cancelled rather than accruing as debt), *perpetual* (no fixed redemption date), and *contingent* (contracts such as CoCos automatically convert to common equity or write down principal if $\text{CET1}$ breaches a preset trigger or PONV).
- **Tier 2:** **Subordinated debt** carries fixed maturity and mandatory scheduled interest—missing a coupon on a live bank triggers default, disqualifying it from going-concern absorption. Its *subordinated* status places holders behind depositors and senior creditors in the **liquidation queue** when the bank becomes a **gone concern**.

> [!example] Example: Capital Quality vs. Capital Quantity Under Stress
> Bank A and Bank B each report an identical Total Capital Ratio of $8\%$ of $\text{RWA}$. However, Bank A holds $3\%$ in $\text{CET1}$ and $5\%$ in Tier 2 subordinated debt, whereas Bank B holds $7\%$ in $\text{CET1}$ and $1\%$ in Tier 2 debt. Both banks suffer a sudden loss equal to $4\%$ of their $\text{RWA}$. Determine the outcome for each bank and explain why capital composition is decisive.

**Solution:**
Operating loan losses write down going-concern $\text{CET1}$ first, as Tier 2 subordinated debt cannot absorb losses while the bank remains a going concern:
- **Bank A:**
  $$
  \text{CET1}_{\text{post}} = 3\% - 4\% = -1\%
  $$
  Going-concern equity is exhausted and turns negative, triggering insolvency and regulatory resolution (Tier 2 absorbs the residual $1\%$ loss during liquidation to shield depositors).
- **Bank B:**
  $$
  \text{CET1}_{\text{post}} = 7\% - 4\% = 3\%
  $$
  The $4\%$ loss is fully absorbed within $\text{CET1}$, leaving Bank B solvent and operational as a going concern.

Identical headline $8\%$ ratios mask fatal fragility when $\text{CET1}$ share is inadequate. $\blacksquare$

## Minimum Capital Requirements and the Cliff-Edge Problem

Basel III enforces three **nested** base capital floors (before buffers) as percentages of $\text{RWA}$:
- **Minimum $\text{CET1}$ Ratio:** $\ge 4.5\%$ of $\text{RWA}$
- **Minimum Total Tier 1 Capital Ratio ($\text{CET1} + \text{AT1}$):** $\ge 6.0\%$ of $\text{RWA}$
- **Minimum Total Capital Ratio ($\text{Tier 1} + \text{Tier 2}$):** $\ge 8.0\%$ of $\text{RWA}$

These nested constraints limit lower-tier substitution: within the $8.0\%$ floor, $\text{AT1}$ contributes at most $6.0\% - 4.5\% = 1.5\%$ toward Tier 1, and Tier 2 contributes at most $8.0\% - 6.0\% = 2.0\%$ toward Total Capital, whereas excess $\text{CET1}$ substitutes upward freely. Nationally, the **Reserve Bank of India (RBI)** imposes a stricter base total **Capital to Risk-Weighted Assets Ratio ($\text{CRAR}$)** floor of **$9\%$** (before buffers).

Enforcing only a binary hard floor (e.g., $4.5\%$ $\text{CET1}$) creates the **cliff-edge problem**: small routine losses push a bank operating near the threshold from compliant to legally failing overnight, triggering panic, wholesale runs, and capital hoarding during recessions. Basel III resolves this by stacking compressible $\text{CET1}$ buffers above the hard floor with graduated sanctions.

## Capital Buffers: Graduated Absorption and Macroprudential Control

Both Basel III buffers must consist **$100\%$ of $\text{CET1}$ capital**:

> [!abstract] Definition: Capital Conservation Buffer (CCB)
> The **Capital Conservation Buffer (CCB)** is a permanent cushion equal to $2.5\%$ of $\text{RWA}$ held in $\text{CET1}$ on top of the base minimum. Globally, it lifts the effective normal-times $\text{CET1}$ requirement from $4.5\%$ to $7.0\%$ (and total capital from $8.0\%$ to $10.5\%$; under RBI rules, from $9.0\%$ to $11.5\%$).

Breaching the CCB (dropping below $7.0\%$ $\text{CET1}$) does not revoke the bank's license; instead, across the $2.5\%$ buffer span ($4.5\%\text{--}7.0\%$), four equal quartiles impose progressively stricter automatic restrictions on **dividends**, **share buybacks** (repurchasing equity shares with bank cash), and **executive bonuses**, forcing earnings retention to rebuild $\text{CET1}$. For instance, at $5.5\%$ $\text{CET1}$, remaining buffer is $5.5\% - 4.5\% = 1.0\%$ ($40\%$ of the $2.5\%$ span, placing the bank in the **second quartile**), mandating at least **$80\%$ earnings retention** (maximum $20\%$ payout).

> [!abstract] Definition: Countercyclical Capital Buffer (CCyB)
> The **Countercyclical Capital Buffer (CCyB)** is a variable common-equity buffer set by national regulators between $0\%$ and $2.5\%$ of $\text{RWA}$. Supervisors activate and raise it during periods of excessive, credit-fuelled economic booms to accumulate extra capital reserves, and release it back toward $0\%$ when a recession strikes.

Unlike the permanent microprudential CCB, the CCyB acts macroprudentially against the credit cycle—raising capital costs during exuberant credit booms and unlocking capital during recessions to sustain credit supply.

## Non-Risk-Based Leverage Ratio and Global Liquidity Standards

To close the remaining loopholes—denominator $\text{RWA}$ compression and short-term funding runs—Basel III pairs capital tiers with one leverage backstop and two liquidity ratios:

> [!abstract] Definition: Basel III Leverage Ratio
> The **Leverage Ratio** is a simple, non-modelled backstop that ignores risk weights entirely and compares Tier 1 capital against total on- and off-balance-sheet exposure:
> $$
> \text{Leverage Ratio} = \frac{\text{Tier 1 Capital}}{\text{Total Exposure (On- and Off-Balance Sheet)}} \ge 3\%
> $$

Including unweighted on-balance-sheet assets plus off-balance-sheet derivatives, guarantees, and credit lines implies a maximum total exposure-to-Tier 1 multiple of $\frac{1}{0.03} \approx 33.3\times$, immune to statistical $\text{RWA}$ minimization.

Complementing solvency, two liquidity ratios address short- and long-horizon funding risk:

1. **Liquidity Coverage Ratio ($\text{LCR}$) — $30$-Day Stress Horizon:** Requires sufficient **High-Quality Liquid Assets ($\text{HQLA}$)**—cash and **unencumbered** sovereign bonds (free of existing collateral pledges and immediately convertible to cash)—to cover stressed **$30$-day net cash outflows**:
   $$
   \text{LCR} = \frac{\text{Stock of HQLA}}{\text{Total Net Cash Outflows over } 30\text{-Day Stress Period}} \ge 100\%
   $$
   where net outflows equal stressed wholesale/retail withdrawals and credit-line drawdowns minus supervisor-capped contractual inflows.
2. **Net Stable Funding Ratio ($\text{NSFR}$) — $1$-Year Structural Horizon:** Prevents chronic maturity mismatch by matching weighted **Available Stable Funding ($\text{ASF}$)** (equity, long-term debt, stable retail deposits) to weighted **Required Stable Funding ($\text{RSF}$)** (high weights on illiquid long-term loans, low weights on cash/sovereign bonds):
   $$
   \text{NSFR} = \frac{\text{Available Amount of Stable Funding (ASF)}}{\text{Required Amount of Stable Funding (RSF)}} \ge 100\%
   $$

Together, these measures form the six-layer **Basel III Stability Stack**:

| Layer of the Basel III Stability Stack | Metric / Requirement | Primary Purpose |
| :--- | :--- | :--- |
| **1. Base Minimum Capital** | $\text{CET1} \ge 4.5\%$, $\text{Tier 1} \ge 6\%$, Total $\ge 8\%$ (RBI: $9\%$) | Non-negotiable solvency floor with loss-absorbing equity priority |
| **2. Capital Conservation Buffer (CCB)** | $+2.5\%$ $\text{CET1}$ (effective $\text{CET1} = 7\%$; Total $= 10.5\%$, RBI $= 11.5\%$) | Eliminates cliff-edge failure via graduated payout restrictions |
| **3. Countercyclical Buffer (CCyB)** | $0\%$–$2.5\%$ $\text{CET1}$ (macroprudential) | Builds capital in credit booms; released in downturns to sustain lending |
| **4. Leverage Ratio Backstop** | $\text{Tier 1} / \text{Total Exposure} \ge 3\%$ | Model-free safeguard against $\text{RWA}$ gaming and excess balance-sheet size |
| **5. Liquidity Standards** | $\text{LCR}$ ($30$-day stress) & $\text{NSFR}$ ($1$-year structural) | Prevents sudden funding-freeze collapses and maturity mismatches |
| **6. Systemic Surcharges & Limits** | G-SIB / D-SIB HLA surcharges & Large Exposures regime | Contains "too-big-to-fail" contagion and concentrated counterparty risk |

> [!summary] Section 2.2 Summary
> Basel III anchors financial stability through a strict loss-absorption hierarchy ($\text{CET1}$, $\text{AT1}$, Tier 2), nested minimum floors ($4.5\% / 6.0\% / 8.0\%$ global; $9\%$ RBI), $100\%$-$\text{CET1}$ CCB and CCyB buffers eliminating cliff-edge effects and procyclical crunches, an unweighted $3\%$ Leverage Ratio backstop, and $\text{LCR}$ ($30$-day) / $\text{NSFR}$ ($1$-year) liquidity mandates.

---

# 2.3 Credit Risk Measurement Approaches: Standardised Approach (SA) vs. IRB

Having established the capital *numerator* and buffers in Section 2.2, every capital ratio depends on the *denominator*: **Risk-Weighted Assets ($\text{RWA}$)**. Under Basel II and Basel III, banks compute credit-risk $\text{RWA}$ using either the **Standardised Approach (SA)** or, with supervisory approval, the **Internal Ratings-Based (IRB) Approach**.

## The Standardised Approach (SA)

Used broadly by small and mid-sized banks lacking multi-decade internal default histories, the **Standardised Approach (SA)** computes capital in two deterministic steps using regulator-prescribed risk weights:
1. Compute $\text{RWA}$ per exposure:
   $$
   \text{RWA} = \text{Risk Weight} \times \text{Exposure Amount}
   $$
2. Multiply portfolio $\text{RWA}$ by the statutory minimum ratio ($8\%$ globally, $9\%$ RBI base floor):
   $$
   \text{Required Capital} = \text{Minimum CAR} \times \text{RWA}
   $$

For rated corporates—including **Small and Medium-sized Enterprises (SMEs)**—risk weights map from independent **external credit rating agencies** (domestic Indian agencies **CRISIL** and **ICRA**; global agencies **Fitch**, **S&P**, and **Moody's**). Agencies grade default probability across **eight broad letter tiers** from **$\text{AAA}$** (lowest risk) to **$\text{C}$/$\text{D}$** (imminent/actual default), refined by $+$ and $-$ **notches** (Moody's uses $\text{Aaa}$ to $\text{C}$). Tiers **$\text{AAA}$ through $\text{BBB}$** constitute **investment grade**; tiers below $\text{BBB}$ (**$\text{BB}, \text{B}, \text{C}, \text{D}$**) constitute **speculative / non-investment grade** ("high-yield").

| External Credit Rating (Corporate) | Typical SA Risk Weight |
| :--- | :---: |
| $\text{AAA}$ to $\text{AA}-$ | $20\%$ |
| $\text{A}+$ to $\text{A}-$ | $50\%$ |
| $\text{BBB}+$ to $\text{BB}-$ | $100\%$ |
| Below $\text{BB}-$ (and weak ratings below $\text{B}-$) | $150\%$ |
| Unrated corporate / SME | $100\%$ |

Unrated non-corporate asset classes receive fixed weights calibrated to empirical loss severity, diversification, and policy priorities:

| Asset Class (Standardised Approach) | Typical SA Risk Weight | Rationale / Policy Note |
| :--- | :---: | :--- |
| Cash on hand | $0\%$ | Liquid asset already held; zero default risk |
| Domestic sovereign government bonds | $0\%$ | Domestic government can print local currency to honour domestic debt (note: *foreign* investors in sovereign bonds still face default risk, e.g., Sri Lanka's foreign-debt default) |
| Residential mortgage loans | $35\%$ | Stable residential collateral (reduced from $50\%$ under Basel I to support housing credit) |
| Retail loans to individuals | $75\%$ | Diversified small-ticket personal portfolios |
| Commercial real estate loans | $100\%$ | Higher historical loss volatility than residential property |
| Unrated SME loans | $100\%$ | Information gap in informal/semi-formal sector |
| Credit card receivables (RBI example) | $125\%$ | Unsecured high-risk retail credit; raised from $100\%$ to cool rapid unsecured growth |

Note the policy mechanics behind these weights: sovereign $0\%$ applies strictly to local-currency debt backed by monetary sovereignty (whereas foreign-currency debt faces reserve depletion risk, as in Sri Lanka); retail loans earn $75\%$ due to **small-ticket** diversification across independent households; **commercial real estate** remains at $100\%$ due to cyclical rent and valuation volatility; and **credit card receivables** (unpaid cardholder balances owed to the bank) carry $125\%$ under RBI rules due to zero collateral and pre-default credit-line drawdown behavior.

> [!example] Example: Multi-Asset Portfolio Under the Standardised Approach vs. Basel I
> A bank holds three assets: ₹$100\text{ crore}$ in loans to an $\text{A}$-rated corporate borrower, ₹$10\text{ crore}$ in $\text{AAA}$-rated domestic government bonds, and ₹$50\text{ crore}$ in residential mortgages.
> 1. Calculate the bank's total $\text{RWA}$ under the Standardised Approach and its required capital under RBI's $9\%$ minimum ratio.
> 2. Compare this with Basel I fixed risk weights (and with an unweighted flat $8\%$ charge on total nominal assets).

**Solution:**
1. Applying SA weights ($50\%$ for $\text{A}$-rated corporate, $0\%$ for domestic sovereign, $35\%$ for residential mortgages):
   $$
   \begin{aligned}
   \text{RWA}_{\text{SA}} &= (0.50 \times 100) + (0.00 \times 10) + (0.35 \times 50) \\
                          &= 50 + 0 + 17.5 = \text{₹}67.5\text{ crore}
   \end{aligned}
   $$
   Under RBI's $9\%$ minimum floor:
   $$
   \text{Capital Required}_{\text{RBI}} = 9\% \times \text{₹}67.5\text{ crore} = \text{₹}6.075\text{ crore}
   $$
   *(Under the global $8\%$ Basel floor, required capital is $8\% \times 67.5 = \text{₹}5.4\text{ crore}$.)*
2. Under **Basel I** (Section 2.1), the identical ₹$160\text{ crore}$ **nominal asset** portfolio yielded $\text{RWA}_{\text{Basel I}} = \text{₹}125\text{ crore}$ and required $8\% \times 125 = \text{₹}10\text{ crore}$—nearly ₹$4\text{ crore}$ more despite RBI's stricter $9\%$ ratio. Against an unweighted flat $8\%$ charge on ₹$160\text{ crore}$ ($0.08 \times 160 = \text{₹}12.8\text{ crore}$), SA saves $12.8 - 6.075 = \text{₹}6.725\text{ crore}$ in capital by rewarding high-grade lending and lower-risk asset classes. $\blacksquare$

## Credit Risk Mitigation (CRM) and Collateral Offsets

When exposures are secured by eligible financial **collateral** or third-party **guarantees**, Basel **Credit Risk Mitigation (CRM)** rules lower effective $\text{RWA}$ via two methods:
- **Simple Approach:** Substitutes the *collateral's risk weight* for the *borrower's risk weight* on the covered exposure slice; any uncovered portion retains the borrower's original weight.
- **Comprehensive Approach:** Adjusts both exposure and collateral market value using **volatility haircuts**—percentage safety discounts applied to collateral (and upward buffers on volatile exposures) to guard against adverse price swings during liquidation (e.g., ₹$100\text{ crore}$ of bonds with a $10\%$ haircut provides ₹$90\text{ crore}$ of effective offset).

> [!example] Example: Collateral-Mitigated RWA Under the Simple Approach
> A bank has an ₹$80\text{ crore}$ loan exposure to a $\text{B}+$-rated corporate borrower carrying a $150\%$ risk weight. The loan is secured by ₹$70\text{ crore}$ of $\text{A}$-rated corporate bonds, which carry a $50\%$ risk weight. Compute the loan's unmitigated $\text{RWA}$ and its collateral-mitigated $\text{RWA}$ under the Simple Approach.

**Solution:**
Without collateral recognition:
$$
\text{RWA}_{\text{unmitigated}} = 1.50 \times 80 = \text{₹}120\text{ crore}
$$
Under the **Simple Approach**, partitioning the ₹$80\text{ crore}$ loan into the ₹$70\text{ crore}$ secured slice ($50\%$ bond weight) and the ₹$10\text{ crore}$ uncovered slice ($150\%$ borrower weight):
$$
\begin{aligned}
\text{RWA}_{\text{mitigated}} &= (0.50 \times 70) + (1.50 \times 10) \\
                              &= 35 + 15 = \text{₹}50\text{ crore}
\end{aligned}
$$
Collateral mitigation eliminates ₹$70\text{ crore}$ of $\text{RWA}$ (reducing $\text{RWA}$ from ₹$120\text{ crore}$ to ₹$50\text{ crore}$). $\blacksquare$

> [!note] Gold Loans and Collateral Offsets (Deductibles)
> Highly liquid eligible collateral and reserves—cash, foreign-exchange holdings, and qualifying **gold-backed loans** (e.g., ₹$10\text{ lakh}$ lent against ₹$15\text{ lakh}$ of pledged gold, ensuring strong **overcollateralisation**)—can act as **deductibles / offsets**, reducing incremental risk weight toward $0\%$. Capital-constrained banks can expand gold-loan books to earn net interest income and organically accumulate $\text{CET1}$ via retained profits without inflating $\text{RWA}$.

## Strengths and Limitations of the Standardised Approach

While SA provides low implementation cost, auditability, and cross-bank comparability, relying on external ratings creates four structural limitations:
1. **The Unrated Borrower Puzzle:** Unrated corporates receive a $100\%$ risk weight whereas weak rated corporates (below $\text{BB}-$) receive $150\%$, incentivizing risky firms to remain unrated.
2. **Rating Band Heterogeneity:** Wide buckets assign identical weights across materially different credit qualities (e.g., $\text{A}+$ vs. $\text{A}-$ both take $50\%$).
3. **Lagging Indicators:** Rating agencies prioritize rating stability, causing downgrades and SA capital charges to lag real-time cash-flow decay.
4. **Incomplete Rating Coverage:** In developing markets, most SMEs lack external ratings, collapsing diverse portfolios back into a flat $100\%$ bucket.

## The Internal Ratings-Based (IRB) Approach

Because SA assigns identical $100\%$ weights to unrated portfolios whether a bank achieves $0.5\%$ or $5\%$ annual defaults, Basel II introduced the **Internal Ratings-Based (IRB) Approach**, allowing approved banks to estimate borrower-level parameters via statistical and **AI/ML** models for regulatory capital calculation.

> [!abstract] Definition: The Four IRB Credit Risk Parameters
> 1. **Probability of Default ($PD$):** Likelihood ($PD \in [0, 1]$) that a borrower defaults within a **one-year** horizon.
> 2. **Loss Given Default ($LGD$):** Proportion of exposure permanently lost given default, net of recoveries ($LGD = 1 - \text{Recovery Rate} \in [0, 1]$).
> 3. **Exposure at Default ($EAD$):** Total currency balance owed at default (fixed principal for term loans; harder to model for revolving OD/CC/credit card lines due to pre-default drawdowns).
> 4. **Maturity ($M$):** Remaining effective life of the facility in years, capturing multi-year credit-migration and macro uncertainty.

Multiplying the first three parameters defines **Expected Loss ($EL$)**:
$$
EL = EAD \times PD \times LGD
$$
As established in Week 1, **IRB capital does not cover Expected Loss**: $EL$ is a routine operating cost priced into the loan's **interest rate spread** *(the percentage markup over the bank's base funding rate covering operating costs, $EL$, and target return)* and covered by accounting provisions. Regulatory capital absorbs **Unexpected Loss ($UL$)**—extreme recessionary tail losses above $EL$.

To quantify $UL$, Basel models the portfolio's right-skewed annual default distribution at the **$99.9\%$ confidence level**, defining the **Worst-Case Default Rate ($WCDR$)** ($1$-in-$1{,}000$-year tail quantile). The spread $(WCDR - PD)$ increases with **asset correlation ($\rho$)**—systemic co-movement with the macroeconomy—because high $\rho$ causes joint defaults in recessions, whereas **idiosyncratic** (firm-specific) default risk averages out across large portfolios ($\rho = 0 \implies WCDR \approx PD$).

> [!theorem] Basel IRB Capital and RWA Formulas
> Under the IRB framework, regulatory capital ($K$) isolates the unexpected-loss gap between the $99.9\%$ Worst-Case Default Rate and the expected Probability of Default, scaled by $EAD$, $LGD$, and a Maturity Adjustment ($MA$):
> $$
> K = EAD \times LGD \times (WCDR - PD) \times MA
> $$
> Because the global Basel minimum total capital ratio is $8\%$, converting the IRB capital requirement into Risk-Weighted Assets ($\text{RWA}$) multiplies $K$ by $\frac{1}{0.08} = 12.5$:
> $$
> \text{RWA}_{\text{IRB}} = 12.5 \times EAD \times LGD \times (WCDR - PD) \times MA
> $$

Note that $MA$ scales capital upward with $M$ and $PD$ ($MA = 1$ at the one-year baseline), and the $12.5 = 1/0.08$ factor converts $K$ into $\text{RWA}$-equivalent units compatible with SA, market, and operational risk charges.

> [!example] Example: Expected Loss vs. IRB Unexpected-Loss Capital
> A bank extends a ₹$10\text{ crore}$ loan to a manufacturing company ($EAD = \text{₹}10\text{ crore}$). Its validated internal models estimate a one-year $PD = 1\%$ and $LGD = 70\%$. Under a severe $99.9\%$ downturn scenario, the model predicts a Worst-Case Default Rate of $WCDR = 5\%$ (assume a baseline maturity adjustment $MA = 1$). Calculate:
> 1. The loan's **Expected Loss ($EL$)** and explain how the bank covers it.
> 2. The **IRB Unexpected-Loss Capital Requirement** needed against this exposure.

**Solution:**
1. Expected Loss ($1\text{ crore} = 100\text{ lakh}$):
   $$
   \begin{aligned}
   EL &= EAD \times LGD \times PD \\
      &= 10\text{ crore} \times 0.70 \times 0.01 = \text{₹}0.07\text{ crore} = \text{₹}7\text{ lakh}
   \end{aligned}
   $$
   $EL$ (₹$7\text{ lakh}$, or $0.70\%$ annually) is built into the loan's interest rate spread and routine loan-loss provisions rather than equity capital.
2. Unexpected-Loss Capital ($K$):
   $$
   \begin{aligned}
   K &= EAD \times LGD \times (WCDR - PD) \times MA \\
     &= 10\text{ crore} \times 0.70 \times (0.05 - 0.01) \times 1 \\
     &= 10\text{ crore} \times 0.70 \times 0.04 = \text{₹}0.28\text{ crore} = \text{₹}28\text{ lakh}
   \end{aligned}
   $$
   The bank must hold **₹$28\text{ lakh}$** in regulatory capital (corresponding to $\text{RWA}_{\text{IRB}} = 12.5 \times 0.28 = \text{₹}3.5\text{ crore}$, an effective $35\%$ risk weight). $\blacksquare$

## Foundation IRB (F-IRB) vs. Advanced IRB (A-IRB) and Model Governance

Because estimating loss severity and line drawdowns during downturns requires deep historical workout records, Basel partitions IRB into two tiers:

| Risk Parameter | Foundation IRB (F-IRB) | Advanced IRB (A-IRB) |
| :--- | :--- | :--- |
| **Probability of Default ($PD$)** | Bank internal estimate | Bank internal estimate |
| **Loss Given Default ($LGD$)** | Regulator-prescribed (e.g., standard $45\%$) | Bank internal estimate |
| **Exposure at Default ($EAD$)** | Regulator-prescribed | Bank internal estimate |
| **Maturity ($M$)** | Regulator-prescribed | Bank internal estimate |

Under **F-IRB**, banks estimate only $PD$ (e.g., $0.5\%$ on mortgages) alongside supervisory $LGD$ (e.g., $45\%$), $EAD$, and $M$; **A-IRB** permits internal estimation of all four parameters for approved banks with rich historical data and independent validation.

To counter **moral hazard** (incentives to understate internal parameters to lower $\text{RWA}$) and observed cross-bank $\text{RWA}$ dispersion on identical portfolios, Basel III imposes three safeguards:
1. **Continuous Validation and Backtesting Loop:** Comparing predicted $PD$ against realized default frequencies; persistent underestimation triggers capital add-ons or revocation of IRB approval.
2. **Basel III Output Floor and Model Constraints:** Restricts internal models on low-default/hard-to-model portfolios and caps total $\text{RWA}$ relief via a hard floor pegged to SA.
3. **Unweighted $3\%$ Leverage Ratio Backstop:** Enforces a model-free Tier 1 capital floor regardless of internal risk weights.

> [!warning] Three Common Misconceptions About IRB
> 1. *"IRB capital covers expected losses."* **False.** $EL = EAD \times PD \times LGD$ is covered by spreads and provisions; capital covers unexpected tail risk $(WCDR - PD)$.
> 2. *"A higher $PD$ always requires more capital."* **False.** Capital scales with $(WCDR - PD)$, governed heavily by systemic **asset correlation ($\rho$)**; a lower-$PD$ cyclical borrower can require more capital than a higher-$PD$ idiosyncratic borrower.
> 3. *"IRB guarantees lower capital."* **False.** IRB entails heavy data, validation, output-floor, and leverage-backstop constraints, and high-risk portfolios can yield higher $\text{RWA}$ than SA.

---

# 2.4 Capital Adequacy Ratio (CAR), RWA, and Bank Lending Decisions

Combining the capital tiers of Section 2.2 with the $\text{RWA}$ engines of Section 2.3 yields the **Capital Adequacy Ratio ($\text{CAR}$)**—called **$\text{CRAR}$** in India—which operates not merely as a compliance metric, but as a binding constraint on lending capacity, loan pricing, sectoral allocation, and crisis management.

## Capital Adequacy Ratio (CAR / CRAR) Mechanics

Comparing unweighted equity ratios can mask severe risk differences: two banks each holding ₹$30\text{ crore}$ capital on ₹$600\text{ crore}$ raw assets ($5\%$ unweighted equity, $20\text{:}1$ asset-to-capital) face drastically different default exposures if Bank A holds sovereign bonds and $\text{AAA}$ loans while Bank B funds unrated startups. Risk weighting resolves this distortion:

> [!abstract] Definition: Capital Adequacy Ratio (CAR / CRAR)
> The Capital Adequacy Ratio measures a bank's loss-absorbing regulatory capital as a percentage of its total Risk-Weighted Assets:
> $$
> \text{CAR} = \frac{\text{Total Capital}}{\text{Total Risk-Weighted Assets}} \times 100 = \frac{\text{Tier 1 Capital} + \text{Tier 2 Capital}}{\text{RWA}_{\text{Credit}} + \text{RWA}_{\text{Market}} + \text{RWA}_{\text{Operational}}} \times 100
> $$

Here:
- **Numerator:** Going-concern **Tier 1** ($\text{CET1} + \text{AT1}$) plus gone-concern **Tier 2**.
- **Denominator:** Total Pillar 1 $\text{RWA}$ across credit, market, and operational risks. Notably, $\text{RWA}_{\text{Credit}}$ includes both on-balance-sheet assets and **credit equivalent amounts for off-balance-sheet items**—such as **financial guarantees** and **letters of credit** (bank payment undertakings in trade finance)—computed by scaling notional value by a regulatory credit conversion factor and applying the counterparty's risk weight.

Recall global floors ($\text{CET1} \ge 4.5\%$, $\text{Tier 1} \ge 6\%$, $\text{Total} \ge 8\%$) and RBI floors ($9\%$ base $\text{CRAR}$, $11.5\%$ with $2.5\%$ CCB).

> [!example] Example: Calculating Portfolio RWA and CAR Against RBI Minimums
> A bank holds a ₹$600\text{ crore}$ asset portfolio composed of:
> - ₹$200\text{ crore}$ in loans to $\text{AAA}$-rated corporates ($20\%$ risk weight),
> - ₹$300\text{ crore}$ in loans to unrated small businesses ($100\%$ risk weight), and
> - ₹$100\text{ crore}$ in residential mortgages ($35\%$ risk weight).
>
> The bank holds ₹$30\text{ crore}$ in Tier 1 capital and ₹$4\text{ crore}$ in Tier 2 capital. Compute its total $\text{RWA}$ and $\text{CAR}$, and evaluate its compliance against RBI's $9\%$ minimum floor.

**Solution:**
Computing total $\text{RWA}$ and total capital:
$$
\begin{aligned}
\text{RWA} &= (0.20 \times 200) + (1.00 \times 300) + (0.35 \times 100) \\
           &= 40 + 300 + 35 = \text{₹}375\text{ crore}
\end{aligned}
$$
$$
\text{Total Capital} = 30 + 4 = \text{₹}34\text{ crore}
$$
Computing $\text{CAR}$:
$$
\text{CAR} = \frac{34}{375} \times 100 = 9.07\%
$$
The bank satisfies RBI's $9\%$ base statutory floor by a thin margin of $0.07\%$, or **$7\text{ basis points}$** *(where $1\text{ basis point} = 1\text{ bp} = 0.01\%$, so $100\text{ bps} = 1\text{ percentage point}$)*, while sitting below the $11.5\%$ CCB-inclusive threshold. Minor write-offs or downgrades would breach the $9\%$ floor immediately. $\blacksquare$

## Capital as a Scarce Resource and Lending Capacity Ceiling

Deposits expand far more rapidly than regulatory capital, which grows only through **retained profits** or **fresh equity issuances** (which incur transaction costs, market-timing risk, and **shareholder dilution**—splitting earnings and voting rights over more shares). Because each ₹$1$ of $\text{RWA}$ consumes ₹$0.09$ of capital under RBI's $9\%$ floor (₹$0.08$ globally), capital imposes a hard capacity ceiling:

$$
\text{CAR} = \frac{\text{Total Capital}}{\text{RWA}} \ge \text{CAR}_{\min} \implies \text{RWA}_{\max} = \frac{\text{Total Capital}}{\text{CAR}_{\min}}
$$

For example, ₹$1{,}000\text{ crore}$ of capital under $\text{CAR}_{\min} = 0.09$ caps total $\text{RWA}$ at $\frac{1{,}000}{0.09} \approx \text{₹}11{,}111\text{ crore}$. Because the cap binds $\text{RWA}$ rather than raw loan volume, risk weights dictate lending capacity.

> [!example] Example: Capital Consumption — AAA Corporate Loan vs. Unrated SME Loan
> An Indian bank has exactly ₹$9\text{ crore}$ of spare capital above RBI's $9\%$ minimum requirement. It is evaluating two competing ₹$100\text{ crore}$ loan requests:
> - **Loan A:** ₹$100\text{ crore}$ to an $\text{AAA}$-rated corporate ($20\%$ risk weight).
> - **Loan B:** ₹$100\text{ crore}$ to an unrated small business ($100\%$ risk weight).
>
> Compute the $\text{RWA}$ added and regulatory capital consumed by each loan, and determine how many loans of each type the bank can approve with its ₹$9\text{ crore}$ of spare capital.

**Solution:**
Computing $\Delta\text{RWA} = \text{RW} \times \text{Loan Size}$ and required capital ($9\% \times \Delta\text{RWA}$):
- **Loan A ($\text{AAA}$ corporate, $20\%$ RW):**
  $$
  \begin{aligned}
  \Delta\text{RWA}_A &= 0.20 \times 100 = \text{₹}20\text{ crore} \\
  \text{Capital Consumed}_A &= 0.09 \times 20 = \text{₹}1.8\text{ crore}
  \end{aligned}
  $$
- **Loan B (unrated SME, $100\%$ RW):**
  $$
  \begin{aligned}
  \Delta\text{RWA}_B &= 1.00 \times 100 = \text{₹}100\text{ crore} \\
  \text{Capital Consumed}_B &= 0.09 \times 100 = \text{₹}9.0\text{ crore}
  \end{aligned}
  $$

With ₹$9\text{ crore}$ of spare capital, the bank can fund $\frac{9}{1.8} = 5$ **Loan A** facilities (**₹$500\text{ crore}$** total credit) versus **only $1$** **Loan B** facility (**₹$100\text{ crore}$**)—a $5\times$ capacity differential. $\blacksquare$

## Loan Pricing, RAROC, and Portfolio Steering

Differential capital consumption directly drives loan pricing. Because equity holders demand a **Target Return on Equity ($\text{Target ROE}$)** (e.g., $15\%$ annually on capital allocated), **Risk-Adjusted Return on Capital ($\text{RAROC}$)** pricing adds a capital-cost spread proportional to capital locked up per rupee lent ($\text{RW} \times \text{CAR}_{\min}$):

$$
\text{Extra Margin (Capital Cost Spread)} = \text{RW} \times \text{CAR}_{\min} \times \text{Target ROE}
$$

At $\text{CAR}_{\min} = 9\%$ ($0.09$) and $\text{Target ROE} = 15\%$ ($0.15$):
- **$\text{AAA}$ corporate ($20\%$ RW):** $0.20 \times 0.09 \times 0.15 = 0.27\%$ ($27\text{ bps}$) — matching ₹$1.8\text{ crore} \times 15\% = \text{₹}0.27\text{ crore}$ annual equity return on ₹$100\text{ crore}$.
- **Home loan ($35\%$ RW):** $0.35 \times 0.09 \times 0.15 = 0.4725\% \approx 0.47\%$.
- **Unrated SME ($100\%$ RW):** $1.00 \times 0.09 \times 0.15 = 1.35\%$.

This capital-cost spread sits alongside deposit cost of funds, operating overhead, and the expected-loss spread ($PD \times LGD$) inside total loan pricing, explaining why secured mortgages ($35\%$ RW) price structurally lower than unsecured retail or SME credit ($100\%$–$125\%$ RW).

> [!warning] Formula Note: Recorded Lecture Slides vs. Rigorous Derivation
> Recorded Lesson 3 Video 2 stated the margin formula as $\text{Target ROE} \times \frac{\text{RW}}{\text{CAR}}$ (quoting $5.8\%$ at $35\%$ RW vs. $16.7\%$ at $100\%$ RW for $15\%$ ROE). Economically, capital consumed per rupee lent scales multiplicatively with $\text{CAR}_{\min}$ ($\text{RW} \times \text{CAR}_{\min}$), not inversely—making $\text{RW} \times \text{CAR}_{\min} \times \text{Target ROE}$ ($0.27\%, 0.47\%, 1.35\%$) the financially exact specification.

At the macro level, regulatory risk weights serve as a **sectoral policy lever**: lowering housing weights ($50\% \to 35\%$) expands mortgage credit supply, while raising credit card weights ($100\% \to 125\%$) raises required spreads to cool unsecured consumer debt. Banks similarly use eligible collateral and government guarantees to lower effective risk weights on moderate-risk borrowers.

## Balance Sheet Case Study: Capital Headroom, Stress Testing, and Recovery Levers

Three operational definitions govern balance-sheet capital dynamics:
- **Capital headroom:** Spare capital above the required regulatory threshold ($\text{Actual Capital} - \text{Threshold} \times \text{RWA}$).
- **Write-off:** Removing an uncollectible asset from the Assets side and deducting the full loss directly from Tier 1 capital.
- **Credit downgrade:** External rating cut (e.g., $\text{AAA} \to \text{A}$) on a performing loan, immediately raising its $\text{RWA}$ denominator without any missed payment.

> [!example] Example: Full Bank Balance Sheet — Headroom, Lending Choices, Stress Test, and Recovery
> Consider a commercial bank with a ₹$1{,}000\text{ crore}$ balance sheet funded by ₹$65\text{ crore}$ in regulatory capital (own funds, $6.5\%$ of assets) and ₹$935\text{ crore}$ in deposits and borrowings. Its assets are deployed as follows:
> - Cash & Government Securities (mandatory $20\%$ liquidity): ₹$200\text{ crore}$ ($0\%$ RW)
> - Home Loans: ₹$200\text{ crore}$ ($35\%$ RW)
> - $\text{AAA}$ Corporate Loans: ₹$200\text{ crore}$ ($20\%$ RW)
> - Unrated SME Loans: ₹$300\text{ crore}$ ($100\%$ RW)
> - Other Assets (fixed assets, etc.): ₹$100\text{ crore}$ ($100\%$ RW)
>
> RBI mandates a total capital threshold of $11.5\%$ ($9\%$ base $\text{CRAR} + 2.5\%$ CCB).
> 1. Compute baseline $\text{RWA}$, baseline $\text{CAR}$, and available **capital headroom** above $11.5\%$.
> 2. Evaluate the impact on $\text{RWA}$, $\text{CAR}$, remaining headroom, and required extra pricing margin (at $9\%$ base $\text{CAR}$ and $15\%$ target $\text{ROE}$) of extending a new ₹$100\text{ crore}$ loan portfolio into: (a) $\text{AAA}$ corporates ($20\%$ RW), (b) Home loans ($35\%$ RW), or (c) Unrated SMEs ($100\%$ RW).
> 3. **Stress Test:** From the baseline balance sheet, suppose a downturn causes $5\%$ of the ₹$300\text{ crore}$ SME book to go bad and be written off completely against Tier 1 capital, while the entire ₹$200\text{ crore}$ $\text{AAA}$ corporate book is downgraded to $\text{A}$ ($50\%$ RW). Compute the post-stress capital, $\text{RWA}$, and $\text{CAR}$.
> 4. **Recovery Levers:** Starting from the stressed position in (3), evaluate the standalone impact on $\text{CAR}$ of: (i) retaining ₹$5\text{ crore}$ in earnings instead of paying dividends, (ii) raising ₹$10\text{ crore}$ in fresh equity via a rights issue, (iii) pooling and securitising SME loans, and (iv) backing ₹$60\text{ crore}$ of SME loans with sovereign/CGTMSE guarantees.

**Solution:**
Total baseline assets $= 200 + 200 + 200 + 300 + 100 = \text{₹}1{,}000\text{ crore}$.

**1. Baseline $\text{RWA}$, $\text{CAR}$, and Headroom:**
$$
\begin{aligned}
\text{RWA}_0 &= (0.00 \times 200) + (0.35 \times 200) + (0.20 \times 200) + (1.00 \times 300) + (1.00 \times 100) \\
             &= 0 + 70 + 40 + 300 + 100 = \text{₹}510\text{ crore}
\end{aligned}
$$
$$
\text{CAR}_0 = \frac{65}{510} \times 100 = 12.75\%
$$
Minimum capital at $11.5\%$ $= 0.115 \times 510 = \text{₹}58.65\text{ crore}$, yielding baseline headroom:
$$
\text{Headroom}_0 = 65 - 58.65 = \text{₹}6.35\text{ crore}
$$

**2. Impact of ₹$100\text{ Crore}$ New Deposit-Funded Lending Options ($\text{Capital} = \text{₹}65\text{ cr}$ fixed):**

| New ₹$100\text{ cr}$ Portfolio | RW | $\Delta \text{RWA}$ | New $\text{RWA}$ | New $\text{CAR}$ | Remaining Headroom vs. $11.5\%$ | Extra Margin ($9\% \times \text{RW} \times 15\%$) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| (a) $\text{AAA}$ Corporates | $20\%$ | ₹$20\text{ cr}$ | ₹$530\text{ cr}$ | $\frac{65}{530} = 12.26\%$ | $65 - 0.115(530) = +\text{₹}4.05\text{ cr}$ | $0.27\%$ |
| (b) Home Loans | $35\%$ | ₹$35\text{ cr}$ | ₹$545\text{ cr}$ | $\frac{65}{545} = 11.93\%$ | $65 - 0.115(545) = +\text{₹}2.33\text{ cr}$ | $0.47\%$ |
| (c) Unrated SMEs | $100\%$ | ₹$100\text{ cr}$ | ₹$610\text{ cr}$ | $\frac{65}{610} = 10.66\%$ | $65 - 0.115(610) = -\text{₹}5.15\text{ cr}$ (Shortfall) | $1.35\%$ |

*(In (b), $0.115 \times 545 = 62.675$, leaving $65 - 62.675 = 2.325 \approx +\text{₹}2.33\text{ cr}$.)* Deploying into unrated SMEs breaches the $11.5\%$ CCB threshold by ₹$5.15\text{ crore}$, triggering payout restrictions.

**3. Stress Test (Write-Offs + Downgrades from Baseline):**
- **SME Write-Off ($5\%$ of ₹$300\text{ cr}$):** Loss $= 0.05 \times 300 = \text{₹}15\text{ crore}$. Capital drops by ₹$15\text{ crore}$ (numerator) and written-off $100\%$-RW loans drop out of $\text{RWA}$ by $1.00 \times 15 = \text{₹}15\text{ crore}$ (denominator).
- **Corporate Downgrade ($\text{AAA} \to \text{A}$ on ₹$200\text{ cr}$):** Risk weight shifts from $20\%$ to $50\%$, raising corporate $\text{RWA}$ from ₹$40\text{ crore}$ to ₹$100\text{ crore}$ ($\Delta\text{RWA} = +\text{₹}60\text{ crore}$).
$$
\begin{aligned}
\text{Capital}_{\text{stress}} &= 65 - 15 = \text{₹}50\text{ crore} \\
\text{RWA}_{\text{stress}} &= 510 - 15 + 60 = \text{₹}555\text{ crore} \\
\text{CAR}_{\text{stress}} &= \frac{50}{555} \times 100 = 9.01\%
\end{aligned}
$$
$\text{CAR}$ drops $3.74\text{ percentage points}$, breaching the $11.5\%$ CCB and leaving only $1\text{ bp}$ above RBI's $9\%$ hard minimum.

**4. Recovery Levers (From Capital $= \text{₹}50\text{ cr}$, $\text{RWA} = \text{₹}555\text{ cr}$, $\text{CAR} = 9.01\%$):**
- **(i) Retain Earnings (Numerator):** Retaining ₹$5\text{ crore}$ lifts capital to ₹$55\text{ crore}$: $\text{CAR} = \frac{55}{555} \times 100 = 9.91\%$ (non-dilutive, constrained by downturn profitability).
- **(ii) Rights Issue (Numerator):** A **rights issue** (pro-rata share offering to existing stockholders) raising ₹$10\text{ crore}$ lifts capital to ₹$60\text{ crore}$: $\text{CAR} = \frac{60}{555} \times 100 = 10.81\%$ (costly and dilutive for non-participating owners in stressed markets).
- **(iii) Securitisation / Asset Sales (Denominator):** Pooling and selling $100\%$-RW SME loans removes credit risk and shrinks $\text{RWA}$ without issuing equity.
- **(iv) Sovereign / CGTMSE Guarantees (Denominator):** Covering ₹$60\text{ crore}$ of SME loans via **CGTMSE** (*Credit Guarantee Fund Trust for Micro and Small Enterprises*, a sovereign-backed default guarantee scheme) substitutes a $0\%$ risk weight via CRM, cutting $\text{RWA}$ to $555 - 60 = \text{₹}495\text{ crore}$ and raising $\text{CAR}$ to $\frac{50}{495} \times 100 = 10.10\%$ with zero new capital. $\blacksquare$

## Procyclicality, Early Warning Signals, and Prompt Corrective Action (PCA)

Step 3 of the case study demonstrates **procyclicality** mechanically: during recessions, simultaneous numerator write-offs ($65 \to 50$) and denominator rating downgrades ($510 \to 555$) compress $\text{CAR}$ sharply, forcing banks to cut lending and deepen economic contraction.

> [!abstract] Definition: Procyclicality in Bank Capital Regulation
> **Procyclicality** is the tendency of risk-sensitive capital rules to amplify economic cycles. During an economic downturn, borrower defaults erode bank capital while credit downgrades inflate $\text{RWA}$ on the *existing* loan book without any new lending. The resulting drop in $\text{CAR}$ forces banks to tighten underwriting and contract credit precisely when businesses and households need funding most, deepening the recession. Conversely, during booms, low default rates and rosy ratings encourage overly aggressive lending.

Basel III counters this amplification via the **Countercyclical Capital Buffer (CCyB)** and forward-looking **stress testing**.

At the institutional level, $\text{CAR}$ serves as a **bank-level early warning signal** (complementing Week 1's borrower-level EWS), deteriorating via write-offs and risk-weight migration prior to cash liquidity exhaustion. Supervisors track both the *level* and *velocity* of $\text{CAR}$ decline (e.g., a rapid drop from $15\%$ to $13.5\%$ in one quarter triggers sharper scrutiny than a gradual drift from $14\%$ to $13.5\%$). Because $\text{CAR}$ is audited and system-tracked, breaches automatically activate India's **Prompt Corrective Action (PCA)** regime:

> [!abstract] Definition: RBI Prompt Corrective Action (PCA) Framework
> **Prompt Corrective Action (PCA)** is an enforceable regulatory intervention regime that imposes automatic, escalating operational restrictions on weak banks as their $\text{CAR}$ (and related health metrics) breaches progressive risk thresholds—starting with curbs on **dividend payouts**, escalating to freezes on **branch expansion**, and culminating in strict caps on **lending growth** to preserve capital and protect depositors.

> [!summary] Section 2.4 Summary
> $\text{CAR}$ governs lending capacity ($\text{RWA}_{\max} = \text{Total Capital}/\text{CAR}_{\min}$), $\text{RAROC}$ loan pricing ($\text{RW} \times \text{CAR}_{\min} \times \text{Target ROE}$), and sectoral capital allocation. Banks manage capital cushions through numerator levers (retained earnings, rights issues) and denominator levers (low-RW assets, collateral/CGTMSE guarantees, securitisation), while CCyB, stress testing, and RBI's PCA curb procyclical credit contractions and enforce timely supervisory intervention.

---

# 2.5 Applied Capital Stress Testing: Predicting CAR Breaches with Logistic Regression

Whereas Section 2.4 evaluated a single deterministic balance-sheet shock by hand, a bank's **treasury and capital-planning desk** (managing balance-sheet liquidity, interest-rate risk, and regulatory capital) uses **Monte Carlo simulation** and supervised classification to quantify capital-breach probabilities across thousands of joint lending and macroeconomic states. The Week 2 notebook (`w2_Live_LendingRWA_CapitalAdequacy1.ipynb`) implements this workflow using binary logistic regression.

## Scenario Simulation Setup and Exploratory Findings

The dataset `capital_stress_scenario_grid.csv` contains $3{,}000$ simulated Monte Carlo scenarios across $7$ predictors grouped into three categories:
- **Starting Balance-Sheet State:** `starting_rwa_cr` (initial $\text{RWA}$ in crores), `tier1_ratio_start_pct` (initial Tier 1 ratio in $\%$), and `total_car_start_pct` (initial $\text{CAR}$ in $\%$).
- **Proposed New-Lending Decision:** `new_lending_cr` (proposed loan volume in crores) and `new_lending_risk_weight` (SA buckets: $0\%$ sovereigns, $20\%$ $\text{AAA}$ corporates, $35\%$ mortgages, $75\%$ retail, $100\%$ unrated SMEs, $150\%$ sub-investment-grade corporates).
- **Macroeconomic Backdrop:** `gdp_growth_pct` (annual Gross Domestic Product growth rate) and `policy_rate_pct` (central-bank benchmark short-term rate, such as RBI's repo rate, setting system-wide funding costs).

The binary target `car_breach_flag` equals $1$ if post-lending $\text{CAR} < 11.5\%$ (RBI's $9\%$ base $+ 2.5\%$ CCB) and $0$ otherwise. Grouping `car_breach_flag` by `new_lending_risk_weight` confirms Section 2.4's analytical mechanics:
- At **$0\%$ risk weight**, the breach rate is **$0\%$** ($\Delta\text{RWA} = 0$).
- Across heavier risk weights, breach probability rises monotonically—reaching **$\approx 2.3\%$** at $75\%$ RW and **$\approx 13.8\%$** at $150\%$ RW—defining clear treasury risk-appetite limits when starting $\text{CAR}$ sits near $11.5\%$.

## Logistic Regression Pipeline and Economic Interpretation

The modeling pipeline executes three leakage-free steps:
1. **Stratified Split:** $70\%/30\%$ train-test partition (`stratify=y`) preserving the rare-event breach rate.
2. **Feature Standardisation:** `StandardScaler` fit solely on training data and applied to both partitions. Standardizing predictors across disparate units (crores vs. percentages) enables direct comparison of **standardised log-odds coefficients** per $1$-standard-deviation shock.
3. **Estimation & Evaluation:** `LogisticRegression(max_iter=1000)` evaluated out-of-sample via the **ROC curve** and **ROC-AUC**.

Model governance requires verifying that estimated coefficient signs match banking economics:

| Feature | Expected Sign on Breach Probability | Economic Reasoning |
| :--- | :---: | :--- |
| `total_car_start_pct` / `tier1_ratio_start_pct` | **Negative ($-$)** | Strongest protective buffer: a bank starting at $20\%$ $\text{CAR}$ is far less likely to breach $11.5\%$ under stress than one starting at $13\%$. |
| `new_lending_cr` | **Positive ($+$)** | Larger new loan volumes add more $\text{RWA}$ to the denominator, diluting $\text{CAR}$ and raising breach likelihood. |
| `new_lending_risk_weight` | **Positive ($+$)** | Higher risk weights amplify the $\text{RWA}$ added per rupee of new lending, accelerating capital consumption. |
| `starting_rwa_cr` | **Negative ($-$)** | For a fixed rupee size of new lending, a larger starting $\text{RWA}$ base experiences smaller *proportional* $\text{CAR}$ dilution (a more stabilised denominator). |
| `policy_rate_pct` | **Positive ($+$)** | Higher policy rates signal tighter monetary conditions, inflationary stress, and slower growth, increasing default and breach risk. |
| `gdp_growth_pct` | **Mildly Positive ($+$)** | Rapid economic booms can foster bank exuberance and aggressive risk-taking, mildly elevating exposure to capital strain. |

Two signs warrant explicit structural clarification:
- **`starting_rwa_cr` ($-$):** Holding starting $\text{CAR}$ fixed, adding ₹$50\text{ crore}$ of $\text{RWA}$ expands a ₹$500\text{ crore}$ $\text{RWA}$ base by $10\%$ (materially diluting $\text{CAR}$) versus only $1\%$ on a ₹$5{,}000\text{ crore}$ base.
- **`gdp_growth_pct` (mildly $+$):** Overheating growth cycles induce aggressive risk-taking and leverage build-up (the procyclicality targeted by CCyB), whereas higher **`policy_rate_pct` ($+$)** reflects monetary tightening that increases debt-service pressure and default risk.

> [!note] From Linear Breach Classification to Nonlinear RWA Density Modelling
> Extending this live-class classifier, the companion lab models a **multi-bank, multi-year panel dataset** using **XGBoost** regression to predict **$\text{RWA}$ density** ($\text{RWA} / \text{Total Assets}$)—the asset-weighted average risk weight of a bank's balance sheet (e.g., $\frac{510}{1{,}000} = 51\%$ for Section 2.4's baseline bank). Low density reflects sovereign/$\text{AAA}$ concentration; high density signals heavy SME or unsecured retail exposure.

Having established the Basel capital framework and stress-testing analytics, **Week 3** returns to loan-book mechanics—examining formal **loan classification, impairment accounting, provisioning, write-offs, and financial-statement impacts** prior to supervisory **Asset Quality Reviews (AQR)**.

---

# Skeleton Index

## 2.1 Overview and Historical Evolution of the Basel Framework

### Why Banks Need Capital Regulation
**[Bank Leverage, Insolvency, and Reserve Rules]**
- Contrast a commercial bank's funding mix (shareholders' equity versus customer deposits and wholesale borrowings) with that of an ordinary non-financial firm, and use the fundamental balance-sheet identity to trace how extreme leverage can turn loan losses into insolvency and a bank run.
- Explain the mechanics of **wholesale borrowings** and **maturity transformation** in transmitting panic across the banking system.
- Contrast traditional reserve requirements (such as **CRR** and **SLR**, including what sovereign/government bonds are) with **capital adequacy** (share capital and retained profits) in terms of whose money is placed at risk and how underwriting discipline is enforced.

**[Pre-Basel Blind Spots and Origins of the BCBS]**
- Explain the **Parity Paradox** by comparing two banks with identical raw balance-sheet sizes holding different asset mixes (such as domestic sovereign bonds versus unsecured corporate loans), and describe how cross-border lending and **derivatives** deepened this blind spot.
- Define **regulatory arbitrage**, unpack the mechanisms of **off-balance-sheet exposures** and **shadow banking**, and explain how regulatory gaps triggered an international "race to the bottom" prior to the Basel Accords.
- Outline the cross-border bank-failure episode that prompted the creation of the **Basel Committee on Banking Supervision (BCBS)**, describe how interbank liquidity freezes propagate internationally, and identify the host institution (**BIS**), location, and founding mission of the BCBS.

### Basel I (1988 Accord): The First Global Floor
**[RWA, the Cooke Ratio, and Fixed Weight Buckets]**
- Define **Risk-Weighted Assets ($\text{RWA}$)** and the **Cooke Ratio**, state their formulas and minimum capital percentage, and explain how $\text{RWA}$ converts heterogeneous face values into a common risk yardstick.
- State the fixed asset categories (including the role of **OECD** classification) and corresponding prescribed risk weights introduced under Basel I.
- **Worked Example — Computing RWA and Capital Under Basel I:** A bank holds a portfolio consisting of three assets: ₹$100\text{ crore}$ in standard corporate loans, ₹$10\text{ crore}$ in government bonds, and ₹$50\text{ crore}$ in residential mortgages. Using the Basel I fixed risk weights and the $8\%$ Cooke Ratio, calculate the bank's total Risk-Weighted Assets ($\text{RWA}$) and its minimum required capital.

**[Structural Weaknesses of Basel I]**
- Identify the core structural flaws of Basel I (flat corporate weighting, portfolio diversification, and borrower concentration) and explain the perverse lending incentive they created—clarifying the meaning of **interest margin** in lending relative to other finance meanings of *margin*.

### Basel II (2004): Risk Sensitivity and the Three Pillars
**[The Three-Pillar Architecture]**
- State and explain each of the **Three Pillars** introduced under Basel II (Pillar 1, Pillar 2, and Pillar 3), distinguishing **credit risk**, **market risk**, and **operational risk**.
- Distinguish the two risk-sensitive credit risk approaches introduced under Basel II (SA and IRB) and explain how Basel II altered capital treatment across corporate credit grades compared with Basel I.

**[Crisis-Exposed Blind Spots]**
- Explain the major blind spots in Basel II exposed by the Global Financial Crisis, including the mechanics of **mortgage-backed securities (MBS)** / **securitisation** (and tranches), **hybrid or debt-like capital instruments** versus **going-concern** loss absorption, excessive leverage, public **bailouts**, and the distinction between **solvency** and **liquidity**.

### Basel III (2010 Onwards): Multi-Layered Micro- and Macroprudential Reforms
**[Micro- vs. Macroprudential Shift and Reform Package]**
- Distinguish between **microprudential** and **macroprudential** banking regulation, and give a working definition of **procyclicality**.
- Outline the Basel III reforms under **Pillar 1** covering: (a) **$\text{CET1}$** (including **regulatory deductions**), **CCB** (including restrictions on **discretionary distributions**), **CCyB**, and loss absorption at the **Point of Non-Viability (PONV)** (and its effect on **moral hazard**); (b) enhanced risk coverage—revised standardised approaches, internal model constraints, **CVA risk**, **Counterparty Credit Risk (CCR)**, **Central Counterparties (CCPs)**, securitisation reforms, exposures to CCPs and equity investments in funds, and the **revised output floor**; and (c) the non-risk-based **Leverage Ratio**.
- Outline the Basel III enhancements under **Pillar 2** (including **supervisory colleges** and **IRRBB**), **Pillar 3** (including the standardised prudential dashboard), **Global Liquidity Standards** (including underlying liquidity principles and **intraday liquidity** monitoring), **G-SIBs / D-SIBs** (with **HLA** surcharges), and the **Large Exposures regime**.

**[Cross-Accord Synthesis and Persistent Limitations]**
- Compare **Basel I**, **Basel II**, and **Basel III** across core focus, credit risk weights, risks covered, capital quality and buffers, leverage and liquidity backstops, and systemic oversight.
- Evaluate the persistent structural limitations of the Basel framework: historical lag, shadow banking arbitrage, and non-binding international enforcement.

## 2.2 Financial Stability, Capital Quality, and the Basel III Stability Stack

### Capital Quality Tiers and Loss-Absorption Hierarchy
**[Capital vs. Cash and Going- vs. Gone-Concern Tiers]**
- Clarify the balance-sheet distinction between **cash** (reserves) and **regulatory capital**, and define what **financial stability** means for a bank during an economic downturn.
- Use the balance-sheet identity to explain the mechanism by which loan write-offs are absorbed in real time without altering depositors' claims.
- Define **Common Equity Tier 1 ($\text{CET1}$)**, **Additional Tier 1 ($\text{AT1}$)**, and **Tier 2** capital, specify their exact loss-absorption hierarchy, and contrast **going-concern** versus **gone-concern** loss absorption.
- Explain the specific functional role of each qualifying feature of **$\text{AT1}$** instruments (*preferred shares*, *non-cumulative*, *perpetual*, and *contingent*) and contrast them with **Tier 2 subordinated debt** (including fixed maturity, mandatory interest, and liquidation priority).
- **Worked Example — Capital Quality vs. Capital Quantity Under Stress:** Bank A and Bank B each report an identical Total Capital Ratio of $8\%$ of $\text{RWA}$. However, Bank A holds $3\%$ in $\text{CET1}$ and $5\%$ in Tier 2 subordinated debt, whereas Bank B holds $7\%$ in $\text{CET1}$ and $1\%$ in Tier 2 debt. Both banks suffer a sudden loss equal to $4\%$ of their $\text{RWA}$. Determine the outcome for each bank and explain why capital composition is decisive.

### Minimum Capital Requirements and the Cliff-Edge Problem
**[Nested Base Floors and RBI's Standard]**
- State the Basel III global minimum capital ratios (before buffers) for **$\text{CET1}$**, **Total Tier 1**, and **Total Capital**, explain how these nested ratios cap reliance on lower tiers while permitting upward substitution by higher-quality capital, and compare the global Total Capital floor with the RBI's domestic **$\text{CRAR}$** floor.
- Explain the **cliff-edge problem** created by relying solely on a single bare minimum statutory capital floor.

### Capital Buffers: Graduated Absorption and Macroprudential Control
**[CCB and CCyB Mechanics]**
- Define the **Capital Conservation Buffer (CCB)**, state its size, eligible capital tier, and resulting effective normal-times global and RBI thresholds, and explain the quartile-based earnings-retention mechanism affecting dividends, **share buybacks**, and executive bonuses when a bank dips into the CCB.
- Define the **Countercyclical Capital Buffer (CCyB)**, state its range, eligible capital tier, and dynamic activation/release mechanism, and contrast its macroprudential role with the permanent role of the CCB.

### Non-Risk-Based Leverage Ratio and Global Liquidity Standards
**[Leverage Backstop and Liquidity Ratios]**
- Define the **Basel III Leverage Ratio**, state its formula, numerator, denominator (including off-balance-sheet items), global minimum floor, and implied exposure-to-capital cap, and explain why it deliberately excludes risk weights.
- Define the **Liquidity Coverage Ratio ($\text{LCR}$)**, state its formula, minimum threshold, and stress horizon, and unpack **High-Quality Liquid Assets ($\text{HQLA}$)** (including what *unencumbered* means) and **total net cash outflows**.
- Define the **Net Stable Funding Ratio ($\text{NSFR}$)**, state its formula, minimum threshold, and structural horizon, and explain how **$\text{ASF}$** and **$\text{RSF}$** address long-term maturity mismatches across the balance sheet.
- Synthesise all layers of the **Basel III Stability Stack**, stating each layer's metric, requirement, and primary complementary purpose.

## 2.3 Credit Risk Measurement Approaches: Standardised Approach (SA) vs. IRB

### The Standardised Approach (SA)
**[SA Workflow and External Credit Ratings]**
- Identify which types of banks typically use the **Standardised Approach (SA)** and state its two-step calculation for $\text{RWA}$ and required capital under both global Basel and RBI base floors.
- Explain how **external credit rating agencies** assess borrowers, name key domestic (Indian) and global agencies, outline the broad letter-grade structure (including rating notches), and distinguish **investment-grade** from **speculative / non-investment-grade** tiers.

**[Corporate and Non-Corporate SA Risk Weights]**
- State the typical Standardised Approach risk weights across corporate external credit rating bands (including unrated corporates and **SMEs**) and across major non-corporate asset classes (cash on hand, domestic sovereign government bonds, residential mortgage loans, retail loans to individuals, commercial real estate loans, unrated SME loans, and credit card receivables).
- Explain the economic rationale behind each non-corporate risk weight—including the difference in sovereign default risk for domestic-currency versus foreign-currency/foreign bondholders, small-ticket retail diversification, commercial versus residential real estate volatility, and the mechanics of **credit card receivables**.
- **Worked Example — Multi-Asset Portfolio Under the Standardised Approach vs. Basel I:** A bank holds three assets: ₹$100\text{ crore}$ in loans to an $\text{A}$-rated corporate borrower, ₹$10\text{ crore}$ in $\text{AAA}$-rated domestic government bonds, and ₹$50\text{ crore}$ in residential mortgages.
  1. Calculate the bank's total $\text{RWA}$ under the Standardised Approach and its required capital under RBI's $9\%$ minimum ratio.
  2. Compare this with Basel I fixed risk weights (and with an unweighted flat $8\%$ charge on total nominal assets).

### Credit Risk Mitigation (CRM) and Collateral Offsets
**[Simple vs. Comprehensive Approach]**
- Contrast the **Simple Approach** and the **Comprehensive Approach** to **Credit Risk Mitigation (CRM)** using eligible collateral, and explain the mechanism and purpose of **volatility haircuts** in finance.
- **Worked Example — Collateral-Mitigated RWA Under the Simple Approach:** A bank has an ₹$80\text{ crore}$ loan exposure to a $\text{B}+$-rated corporate borrower carrying a $150\%$ risk weight. The loan is secured by ₹$70\text{ crore}$ of $\text{A}$-rated corporate bonds, which carry a $50\%$ risk weight. Compute the loan's unmitigated $\text{RWA}$ and its collateral-mitigated $\text{RWA}$ under the Simple Approach.
- Explain the liquidity rationale and regulatory treatment of ultra-liquid collateral and reserves (such as cash, foreign-exchange cash holdings, and **gold-backed loans**, including overcollateralisation offsets/deductibles), and analyze how capital-constrained banks use them strategically.

### Strengths and Limitations of the Standardised Approach
**[Trade-Offs and Structural Gaps]**
- Evaluate the practical advantages of the Standardised Approach alongside its structural limitations: the **Unrated Borrower Puzzle**, **rating band heterogeneity**, **lagging indicators**, and **incomplete rating coverage**.

### The Internal Ratings-Based (IRB) Approach
**[Motivation, Core Risk Parameters, and Expected vs. Unexpected Loss]**
- Explain the economic motivation for introducing the **IRB Approach** by contrasting a conservative, low-default lender against an aggressive, high-default lender facing unrated corporate borrowers under the Standardised Approach.
- Define the four IRB credit risk parameters—**Probability of Default ($PD$)**, **Loss Given Default ($LGD$)** (and its relation to recovery rate), **Exposure at Default ($EAD$)** (contrasting fixed term loans with revolving facilities), and **Maturity ($M$)**.
- State the formula for **Expected Loss ($EL$)**, clarify the meaning of **interest rate spread**, and justify why IRB regulatory capital targets **Unexpected Loss ($UL$)** rather than Expected Loss.

**[WCDR, Asset Correlation, and IRB Capital / RWA Formulas]**
- Define the **Worst-Case Default Rate ($WCDR$)** in distributional terms, state its regulatory confidence level, and analyze how **asset correlation ($\rho$)** versus **idiosyncratic risk** governs the gap between $WCDR$ and baseline $PD$.
- State the **Basel IRB Capital Requirement ($K$)** formula (unpacking every variable including the **Maturity Adjustment ($MA$)**) and derive the scaling constant used to convert $K$ into **$\text{RWA}_{\text{IRB}}$**.
- **Worked Example — Expected Loss vs. IRB Unexpected-Loss Capital:** A bank extends a ₹$10\text{ crore}$ loan to a manufacturing company ($EAD = \text{₹}10\text{ crore}$). Its validated internal models estimate a one-year $PD = 1\%$ and $LGD = 70\%$. Under a severe $99.9\%$ downturn scenario, the model predicts a Worst-Case Default Rate of $WCDR = 5\%$ (assume a baseline maturity adjustment $MA = 1$). Calculate:
  1. The loan's **Expected Loss ($EL$)** and explain how the bank covers it.
  2. The **IRB Unexpected-Loss Capital Requirement** needed against this exposure.

### Foundation IRB (F-IRB) vs. Advanced IRB (A-IRB) and Model Governance
**[F-IRB vs. A-IRB and Anti-Gaming Safeguards]**
- Compare **Foundation IRB (F-IRB)** and **Advanced IRB (A-IRB)** by specifying which risk parameters are bank-estimated versus regulator-prescribed in each tier.
- Explain the **moral hazard** and cross-bank $\text{RWA}$ variability concerns created by internal modelling discretion, and detail the three regulatory safeguards deployed to constrain them (including the **continuous validation and backtesting loop**, the **Basel III output floor**, and the **Leverage Ratio backstop**).
- Refute the three common misconceptions about IRB concerning: (a) coverage of expected losses, (b) monotonicity of required capital with respect to $PD$, and (c) unrestricted ability to reduce capital.
- Compare the **Standardised Approach** versus the **IRB Approach** across simplicity, cost, comparability, risk sensitivity, data requirements, and governance burden.

## 2.4 Capital Adequacy Ratio (CAR), RWA, and Bank Lending Decisions

### Capital Adequacy Ratio (CAR / CRAR) Mechanics
**[Formula, Off-Balance-Sheet Items, and Compliance Check]**
- Illustrate why $\text{RWA}$ is a more informative yardstick of solvency than raw total assets or an unweighted asset-to-capital ratio.
- State the expanded formula for **$\text{CAR}$ / $\text{CRAR}$** and explain every component of its numerator and denominator—including how **off-balance-sheet items** (such as **financial guarantees** and **letters of credit**) are translated into **credit equivalent amounts**, plus non-credit Pillar 1 risk charges.
- Define a **basis point ($\text{bp}$)** and explain why banks quote narrow capital cushions and rate changes in basis points rather than raw percentages.
- **Worked Example — Calculating Portfolio RWA and CAR Against RBI Minimums:** A bank holds a ₹$600\text{ crore}$ asset portfolio composed of:
  - ₹$200\text{ crore}$ in loans to $\text{AAA}$-rated corporates ($20\%$ risk weight),
  - ₹$300\text{ crore}$ in loans to unrated small businesses ($100\%$ risk weight), and
  - ₹$100\text{ crore}$ in residential mortgages ($35\%$ risk weight).

  The bank holds ₹$30\text{ crore}$ in Tier 1 capital and ₹$4\text{ crore}$ in Tier 2 capital. Compute its total $\text{RWA}$ and $\text{CAR}$, and evaluate its compliance against RBI's $9\%$ minimum floor.

### Capital as a Scarce Resource and Lending Capacity Ceiling
**[Why Capital Is Scarce and Maximum Lending Capacity]**
- Explain why regulatory capital grows far more slowly than deposits—referencing retained profits, **fresh equity issuances**, and **shareholder dilution**—and why it acts as a binding growth constraint.
- Rearrange the minimum $\text{CAR}$ constraint to derive the formula for a bank's maximum supportable risk-weighted assets (**$\text{RWA}_{\max}$**).
- **Worked Example — Capital Consumption — AAA Corporate Loan vs. Unrated SME Loan:** An Indian bank has exactly ₹$9\text{ crore}$ of spare capital above RBI's $9\%$ minimum requirement. It is evaluating two competing ₹$100\text{ crore}$ loan requests:
  - **Loan A:** ₹$100\text{ crore}$ to an $\text{AAA}$-rated corporate ($20\%$ risk weight).
  - **Loan B:** ₹$100\text{ crore}$ to an unrated small business ($100\%$ risk weight).

  Compute the $\text{RWA}$ added and regulatory capital consumed by each loan, and determine how many loans of each type the bank can approve with its ₹$9\text{ crore}$ of spare capital.

### Loan Pricing, RAROC, and Portfolio Steering
**[RAROC Pricing and Capital-Cost Spread]**
- Explain the concept of **Risk-Adjusted Return on Capital ($\text{RAROC}$)** pricing in connection with shareholders' **Target Return on Equity ($\text{ROE}$)**, and derive the financially rigorous formula for a loan's **extra capital-cost margin** (identifying how it fits alongside funding cost, operating cost, and expected-loss spread inside a loan's full interest rate).
- Compare the financially rigorous extra-margin formula against the alternative variant cited in the recorded lecture slides and justify the correct economic scaling with respect to $\text{CAR}_{\min}$.
- Analyze how regulatory risk weights steer bank lending across asset classes and explain how central banks adjust risk weights (such as on residential mortgages and credit cards) as a sectoral macroeconomic policy lever.

### Balance Sheet Case Study: Capital Headroom, Stress Testing, and Recovery Levers
**[Balance-Sheet Terms and End-to-End Case Study]**
- Define **capital headroom**, **write-off**, **credit downgrade**, **rights issue**, and sovereign-backed SME guarantee schemes (such as **CGTMSE**), explaining how each affects the numerator and/or denominator of $\text{CAR}$.
- **Worked Example — Full Bank Balance Sheet — Headroom, Lending Choices, Stress Test, and Recovery:** Consider a commercial bank with a ₹$1{,}000\text{ crore}$ balance sheet funded by ₹$65\text{ crore}$ in regulatory capital (own funds, $6.5\%$ of assets) and ₹$935\text{ crore}$ in deposits and borrowings. Its assets are deployed as follows:
  - Cash & Government Securities (mandatory $20\%$ liquidity): ₹$200\text{ crore}$ ($0\%$ RW)
  - Home Loans: ₹$200\text{ crore}$ ($35\%$ RW)
  - $\text{AAA}$ Corporate Loans: ₹$200\text{ crore}$ ($20\%$ RW)
  - Unrated SME Loans: ₹$300\text{ crore}$ ($100\%$ RW)
  - Other Assets (fixed assets, etc.): ₹$100\text{ crore}$ ($100\%$ RW)

  RBI mandates a total capital threshold of $11.5\%$ ($9\%$ base $\text{CRAR} + 2.5\%$ CCB).
  1. Compute baseline $\text{RWA}$, baseline $\text{CAR}$, and available **capital headroom** above $11.5\%$.
  2. Evaluate the impact on $\text{RWA}$, $\text{CAR}$, remaining headroom, and required extra pricing margin (at $9\%$ base $\text{CAR}$ and $15\%$ target $\text{ROE}$) of extending a new ₹$100\text{ crore}$ loan portfolio into: (a) $\text{AAA}$ corporates ($20\%$ RW), (b) Home loans ($35\%$ RW), or (c) Unrated SMEs ($100\%$ RW).
  3. **Stress Test:** From the baseline balance sheet, suppose a downturn causes $5\%$ of the ₹$300\text{ crore}$ SME book to go bad and be written off completely against Tier 1 capital, while the entire ₹$200\text{ crore}$ $\text{AAA}$ corporate book is downgraded to $\text{A}$ ($50\%$ RW). Compute the post-stress capital, $\text{RWA}$, and $\text{CAR}$.
  4. **Recovery Levers:** Starting from the stressed position in (3), evaluate the standalone impact on $\text{CAR}$ of: (i) retaining ₹$5\text{ crore}$ in earnings instead of paying dividends, (ii) raising ₹$10\text{ crore}$ in fresh equity via a rights issue, (iii) pooling and securitising SME loans, and (iv) backing ₹$60\text{ crore}$ of SME loans with sovereign/CGTMSE guarantees.

### Procyclicality, Early Warning Signals, and Prompt Corrective Action (PCA)
**[Feedback Loops and Supervisory Intervention]**
- Define **procyclicality** in bank capital regulation, trace the simultaneous numerator-and-denominator mechanism through which a downturn depresses $\text{CAR}$ and deepens a recession, and explain which Basel III tools counteract this cycle.
- Contrast bank-level monitoring of $\text{CAR}$ with borrower-level early warning signals, explaining why $\text{CAR}$ deteriorates ahead of a physical cash crisis and why supervisors scrutinise its *rate of decline* alongside its *level*.
- Define India's **Prompt Corrective Action (PCA)** framework and outline the escalating operational restrictions imposed as a bank crosses successive risk thresholds.

## 2.5 Applied Capital Stress Testing: Predicting CAR Breaches with Logistic Regression

### Scenario Simulation Setup and Exploratory Findings
**[Monte Carlo Grid and Breach-Rate Patterns]**
- Describe the role of a bank's **treasury and capital-planning desk** and specify the structure, sample size, three feature groups (including the economic meaning of `gdp_growth_pct` and `policy_rate_pct`), and binary target definition (`car_breach_flag`) of `capital_stress_scenario_grid.csv`.
- Analyze how the empirical $\text{CAR}$ breach rate varies across the `new_lending_risk_weight` buckets and explain how a treasury risk committee translates this pattern into lending risk appetite.

### Logistic Regression Pipeline and Economic Interpretation
**[Classification Workflow and Coefficient Signs]**
- Outline the supervised binary logistic regression pipeline used in `w2_Live_LendingRWA_CapitalAdequacy1.ipynb` (splitting strategy and ratio, leakage-free standardisation, model estimator, and evaluation metric) and explain why feature standardisation is essential before comparing log-odds coefficients across balance-sheet and macroeconomic inputs.
- Determine and justify the expected sign of the standardised logistic regression coefficient on $\text{CAR}$ breach probability for each predictor: `total_car_start_pct` / `tier1_ratio_start_pct`, `new_lending_cr`, `new_lending_risk_weight`, `starting_rwa_cr`, `policy_rate_pct`, and `gdp_growth_pct`.
- Define **$\text{RWA}$ density**, interpret what it reveals about a bank's overall balance sheet, and contrast the live-class logistic regression breach classifier with the companion lab's nonlinear regression model (**XGBoost**) trained on a multi-bank, multi-year panel dataset.
