> [!info] Beginner-Friendly Lean Notes
> **What This Week Answers:** Why do global regulators force banks to hold minimum owner money (**capital**), how did the **Basel I, II, and III** safety rules evolve, how do banks calculate **Risk-Weighted Assets (RWA)** and **Capital Adequacy Ratio (CAR)**, and how does CAR steer lending, loan pricing, and crisis survival?
> **Read Time:** ~10 min | **Full Detailed Notes:** [Open Original Note](<../../Trimester 4/Financial Risk Analytics/Week 2 - Regulatory Framework for Credit Risk.md>)
> *(Currency key: **₹** = Indian Rupees; 1 lakh = 100,000; 1 crore = 100 lakh = 10 million.)*

# The Big Picture: Putting Owners' Own Money Ahead of Depositors

Ordinary companies fund themselves heavily with owners' money. Banks are the extreme opposite: roughly **$90\%$ borrowed money** (customer deposits plus **wholesale borrowings** — big short-term loans from other banks and funds) and only **$\approx 10\%$ shareholders' equity** (owners' money). That tiny cushion makes banks fragile:

Imagine a bank with **₹100 cr** in loans funded by **₹90 cr** in deposits and **₹10 cr** in equity. If just **₹12 cr** of loans fail permanently, assets drop to **₹88 cr** while depositors are still owed **₹90 cr**—equity plunges to **−₹2 cr** (**insolvent!**). Panic triggers a **bank run** (everyone yanking cash out at once) that freezes the whole banking system!

Week 2 explains the global safety net built to stop this: how **Basel I, II, and III** evolved (`2.1`) → **Basel III's 6-layer Stability Stack** (`2.2`) → measuring loan riskiness via **Standardised vs. Internal Ratings-Based (IRB)** models (`2.3`) → how **CAR** caps lending, sets loan interest rates, and handles downturn stress (`2.4`) → predicting CAR breaches with **Monte Carlo logistic regression** (`2.5`).

---

# 2.1 Why Capital Rules Exist & Evolution of Basel I, II, and III

Central banks already require cash reserves—like India's **CRR** (Cash Reserve Ratio — cash parked at RBI) and **SLR** (Statutory Liquidity Ratio — mandatory holdings in safe **sovereign/government bonds**). Those guard *cash withdrawals*, **not** bad-loan losses! **Capital adequacy** forces bank owners to put enough of their own money (**share capital** + **retained profits**) on the line to absorb **Unexpected Losses** and deter reckless lending.

Before 1988, mismatched national rules created **two fatal loopholes**:
1. **The Parity Paradox:** Under flat rules, a bank holding ₹1,000 cr of rock-safe government bonds had to hold the *same* capital as a bank holding ₹1,000 cr of risky unsecured loans (made worse by global loans and **derivatives** — financial contracts whose value swings with interest/exchange rates).
2. **Regulatory Arbitrage:** Exploiting loopholes—shifting risky loans to lax countries, hiding guarantees/derivatives **off-balance-sheet** (obligations not listed as normal assets until triggered), or pushing lending into unregulated **shadow banking** (non-bank lenders outside bank capital rules)—triggering a dangerous race to the bottom.

After a 1974 German bank collapse froze international interbank lending, central banks formed the **BCBS** (*Basel Committee on Banking Supervision*) at the **BIS** (*Bank for International Settlements*) in Basel, Switzerland to set uniform global floors.

## Basel I (1988): The First Risk-Weighted Floor

Basel I invented **Risk-Weighted Assets (RWA)** (scaling every loan by a preset risk weight) and the **8% Cooke Ratio**:
$$
\text{RWA} = \sum_i (\text{Risk Weight}_i \times \text{Exposure}_i), \qquad \frac{\text{Total Capital}}{\text{RWA}} \ge 8\%
$$
Basel I sorted assets into **4 blunt buckets** (relying on **OECD** rich-nation membership): **$0\%$** domestic/OECD govt bonds, **$20\%$** OECD banks, **$50\%$** residential mortgages, and **$100\%$** all corporate loans.
- *Quick Check:* ₹100 cr corp loans ($100\%$) + ₹10 cr govt bonds ($0\%$) + ₹50 cr home loans ($50\%$) $\to \text{RWA} = 100 + 0 + 25 = \mathbf{\text{₹}125\text{ cr}}$ $\to$ Required capital $= 8\% \times 125 = \mathbf{\text{₹}10\text{ cr}}$.
- *Fatal Flaw:* Treating an ultra-safe **AAA** giant identically to a risky **B**-rated startup ($100\%$ weight each!) ignored diversification/concentration and nudged banks to dump safe low-margin loans for high-yield risky loans inside the same bucket!

## Basel II (2004): Risk Sensitivity & The Three Pillars

Basel II aligned capital with actual credit quality through **Three Pillars**:
1. **Pillar 1 — Minimum Capital:** Covered **Credit Risk**, **Market Risk** (price swings in traded securities), and added **Operational Risk** (IT crashes, human error, fraud, lawsuits). Replaced flat corporate weights with **Standardised Approach (SA)** (external ratings) or **IRB** (internal models).
2. **Pillar 2 — Supervisory Review:** Regulators audit bank risk governance and slap on extra capital charges for hidden risks.
3. **Pillar 3 — Market Discipline:** Mandatory public risk disclosures so investors can police banks.

**Why Basel II Failed in the 2007–2009 Global Financial Crisis:** Banks boasting $>8\%$ capital still needed taxpayer **bailouts** due to **4 blind spots**: **(1) Flawed models & ratings** (banks bundled mortgages via **securitisation** into tiered **MBS** [Mortgage-Backed Securities] **tranches** wrongly rated AAA), **(2) Weak capital quality** (debt-like hybrids couldn't absorb live losses), **(3) Extreme leverage** (tiny risk weights hid giant balance sheets), and **(4) Zero liquidity rules** (solvent-looking banks died overnight when wholesale lenders refused to roll over cash!).

## Basel III (2010+): Multi-Layered Micro- & Macroprudential Safety

Basel III kept the Three Pillars and added a **macroprudential** lens (guarding the *whole financial system* against contagion and **procyclicality** — rules accidentally worsening boom-bust cycles) alongside **microprudential** (single-bank) safety:

| Feature | Basel I (1988) | Basel II (2004) | Basel III (2010 & Reforms) |
| :--- | :--- | :--- | :--- |
| **Core Focus** | First global credit floor | Risk-sensitive capital + 3 Pillars | High-quality equity, buffers, leverage, liquidity, systemic risk |
| **Credit Weights** | Fixed ($0\%, 20\%, 50\%, 100\%$) | External ratings (SA) / internal (IRB) | Revised SA, tighter IRB, **output floor** (caps model RWA cuts), reformed securitisation & **CCR** (counterparty credit risk) / **CCPs** (central clearinghouses) |
| **Risks Covered** | Credit (+ market later) | Credit, market, operational | + **CVA** (derivative counterparty downgrade risk), **IRRBB** (banking-book rate risk), liquidity, systemic risk |
| **Capital & Buffers** | $8\%$ Cooke Ratio | $8\%$ (weak equity quality) | **CET1 $\ge 4.5\%$**, **Tier 1 $\ge 6\%$**, Total $\ge 8\%$ + **CCB ($2.5\%$)** + **CCyB ($0\text{–}2.5\%$)** + **PONV** (write-off/convert non-equity capital at Point of Non-Viability, ending bailout moral hazard!) |
| **Backstop & Liquidity** | None | None | **Leverage Ratio ($\ge 3\%$)**, **LCR** (30-day), **NSFR** (1-yr) + intraday liquidity |
| **Systemic Rules** | None | Microprudential only | **G-SIB / D-SIB** ("too-big-to-fail") **HLA** (Higher Loss Absorbency) surcharges, **supervisory colleges**, **Large Exposures** caps |

> [!warning] Three Persistent Limits of Basel Rules
> 1. **Historical Lag:** Risk weights look backward at past crises and lag new financial inventions.
> 2. **Shadow Banking Arbitrage:** Tougher bank rules push risky lending into less-regulated non-banks.
> 3. **Non-Binding Soft Law:** BCBS sets global guidelines, but individual nations decide timing and strictness.

---

# 2.2 Capital Quality, Buffers & the Basel III Stability Stack

> [!note] Never Confuse Cash with Capital!
> - **Cash** sits on the **Assets** side (liquid money owned, governed by CRR, SLR, LCR, NSFR).
> - **Capital** sits on the **Liabilities & Equity** side (owners' & subordinated funding absorbing loan write-offs rupee-for-rupee so depositors stay untouched!).

## Three Tiers of Capital (Loss-Absorption Order)

1. **Common Equity Tier 1 (CET1) — Highest Quality ("Going-Concern"):** Common shares + retained profits minus intangibles (like goodwill). Has **no maturity date** (never has to be paid back) and **optional dividends** (skipping them causes zero default). Absorbs **first losses live** while the bank stays open!
2. **Additional Tier 1 (AT1) — Secondary "Going-Concern":** Qualifying preferred shares or **CoCos** (contingent convertible bonds) that are *perpetual* (no due date), *non-cumulative* (skipped crisis coupons are cancelled forever), and automatically convert to shares or write down if CET1 drops too low. $\text{CET1} + \text{AT1} = \text{Total Tier 1}$.
3. **Tier 2 — "Gone-Concern" Cushion:** **Subordinated debt** (fixed maturity, mandatory interest — skipping interest causes default, so it CANNOT absorb losses while the bank is alive!). It sits behind depositors in the **liquidation queue** to protect depositors if the bank fails or hits **PONV**.

**Why Capital Quality Beats Quantity (Worked Example):** Bank A ($3\%$ CET1 + $5\%$ Tier 2 = $8\%$) and Bank B ($7\%$ CET1 + $1\%$ Tier 2 = $8\%$) both suffer a sudden **$4\%$ RWA loss**. Because Tier 2 cannot absorb live losses:
- **Bank A:** $\text{CET1} = 3\% - 4\% = \mathbf{-1\%}$ $\to$ **Insolvent / fails!**
- **Bank B:** $\text{CET1} = 7\% - 4\% = \mathbf{+3\%}$ $\to$ **Survives and stays open!**

## Nested Floors, the Cliff-Edge Problem & Buffers

Basel III sets **nested** base floors: **$\text{CET1} \ge 4.5\%$**, **$\text{Tier 1} \ge 6.0\%$** (so AT1 can fill at most $1.5\%$), and **$\text{Total Capital} \ge 8.0\%$** (so Tier 2 fills at most $2.0\%$; **RBI sets a stricter $9.0\%$ base CRAR**!). Extra CET1 can substitute upward freely.

Having only a hard floor creates the **cliff-edge problem**: one tiny dip below $4.5\%$ turns a bank legally dead overnight, causing panic. Basel III solves this with **compressible $100\%$-CET1 buffers** stacked on top:
- **Capital Conservation Buffer (CCB = $+2.5\%$ CET1):** Lifts normal CET1 to **$7.0\%$** and Total Capital to **$10.5\%$** (**RBI: $11.5\%$**). Dipping into the CCB doesn't shut the bank—it triggers automatic 4-quartile restrictions on **dividends, share buybacks, and executive bonuses** so retained profits rebuild equity! *(Example: At $5.5\%$ CET1, $1.0\%$ of the $2.5\%$ buffer remains [$40\%$, 2nd quartile] $\to$ bank must retain **$80\%$** of profits, paying out at most $20\%$!)*
- **Countercyclical Capital Buffer (CCyB = $0\%\text{–}2.5\%$ CET1):** Macroprudential shock absorber—raised during frothy credit booms and cut to $0\%$ in recessions so banks keep lending!

## Leverage Backstop & Global Liquidity Standards

To stop clever models from shrinking RWA and stop overnight cash runs, Basel III adds three ratios:
- **Leverage Ratio ($\ge 3\%$):** Completely **ignores risk weights**!
  $$
  \text{Leverage Ratio} = \frac{\text{Tier 1 Capital}}{\text{Total Exposure (On- and Off-Balance Sheet)}} \ge 3\%
  $$
  *(Caps total assets + off-balance-sheet commitments at $\approx 33.3\times$ Tier 1 capital!)*
- **Liquidity Coverage Ratio (LCR $\ge 100\%$ — 30-Day Crisis Survival):**
  $$
  \text{LCR} = \frac{\text{High-Quality Liquid Assets (HQLA)}}{\text{30-Day Stressed Net Cash Outflows}} \ge 100\%
  $$
  *(HQLA = cash & **unencumbered** [unpledged] government bonds to survive 30 days of heavy withdrawals.)*
- **Net Stable Funding Ratio (NSFR $\ge 100\%$ — 1-Year Structural Match):**
  $$
  \text{NSFR} = \frac{\text{Available Stable Funding (ASF)}}{\text{Required Stable Funding (RSF)}} \ge 100\%
  $$
  *(Stops funding long-term loans with flighty short-term money by matching equity/stable retail deposits to illiquid loans.)*

**The 6-Layer Basel III Stability Stack:**

| Layer | Requirement | Core Job |
| :--- | :--- | :--- |
| **1. Base Minimums** | CET1 $\ge 4.5\%$, T1 $\ge 6\%$, Total $\ge 8\%$ *(RBI $9\%$)* | Hard solvency floor prioritizing real equity |
| **2. CCB** | $+2.5\%$ CET1 *(Total $10.5\%$; RBI $11.5\%$)* | Kills cliff-edge failures via payout curbs |
| **3. CCyB** | $0\%\text{–}2.5\%$ CET1 | Builds cushions in booms; releases in recessions |
| **4. Leverage Ratio** | $\text{Tier 1} / \text{Total Exposure} \ge 3\%$ | Model-free cap against RWA gaming |
| **5. Liquidity** | LCR (30-day) & NSFR (1-year) $\ge 100\%$ | Stops sudden cash freezes & funding mismatches |
| **6. Systemic Caps** | G-SIB / D-SIB surcharges & Large Exposures | Stops "too-big-to-fail" & single-client blowups |

---

# 2.3 Measuring Risk-Weighted Assets: Standardised (SA) vs. IRB

Every capital ratio has Capital on top and **RWA** on the bottom. Banks measure credit-risk RWA in two ways:

## 1. The Standardised Approach (SA)

Used by small/mid-sized banks without decades of default data: **(1)** $\text{RWA} = \text{RW} \times \text{Exposure}$, **(2)** $\text{Capital} = \text{Min CAR} \times \text{RWA}$. For rated corporates, weights come from **external credit rating agencies** (India: **CRISIL, ICRA**; Global: **S&P, Moody's, Fitch**), grading borrowers across 8 tiers (`AAA` to `C/D`, with `+`/`-` **notches**; **AAA–BBB = investment grade**, below BBB = **speculative / high-yield**):

| Corporate Rating | SA Weight | Non-Corporate Asset Class | SA Weight & Why |
| :--- | :---: | :--- | :--- |
| **AAA to AA−** | $20\%$ | Cash & **Domestic** Govt Bonds | **$0\%$** *(govt prints local currency; foreign-currency bonds can still default, e.g., Sri Lanka!)* |
| **A+ to A−** | $50\%$ | Residential Mortgages | **$35\%$** *(stable home collateral; lowered from Basel I's $50\%$)* |
| **BBB+ to BB−** | $100\%$ | Retail Personal Loans | **$75\%$** *(diversified small-ticket households)* |
| **Below BB−** | $150\%$ | Commercial Real Estate / Unrated SME | **$100\%$** *(cyclical property / info gaps)* |
| **Unrated Corporate** | $100\%$ | **Credit Card Receivables (RBI)** | **$125\%$** *(unsecured + borrowers max cards before default; raised from $100\%$)* |

*Worked Check (SA vs. Basel I):* ₹100 cr A-rated corporate ($50\%$) + ₹10 cr govt bonds ($0\%$) + ₹50 cr home loans ($35\%$) $\to \text{RWA}_{\text{SA}} = 50 + 0 + 17.5 = \mathbf{\text{₹}67.5\text{ cr}}$ $\to$ RBI $9\%$ capital = **₹6.075 cr** (global $8\%$ = ₹5.4 cr) — saving nearly ₹4 cr vs. Basel I's ₹10 cr and ₹6.725 cr vs. flat unweighted $8\%$ (₹12.8 cr)!

**Credit Risk Mitigation (CRM — Cutting RWA with Collateral/Guarantees):**
- **Simple Approach:** Swap the collateral's lower risk weight onto the covered slice. *(Example: ₹80 cr B+ loan [$150\%$ RW, unmitigated RWA ₹120 cr] backed by ₹70 cr A-rated bonds [$50\%$ RW] $\to \text{RWA} = 0.50(70) + 1.50(10) = 35 + 15 = \mathbf{\text{₹}50\text{ cr}}$!)*
- **Comprehensive Approach:** Applies **volatility haircuts** (safety percentage discounts, e.g., $10\%$ off ₹100 cr bonds $\to$ ₹90 cr offset) to guard against price drops during sale.
- *Strategic Tip (Gold Loans):* Ultra-liquid **overcollateralised** assets (e.g., ₹10L lent against ₹15L pledged gold) or cash act as offsets pushing effective risk weight toward **$0\%$**, letting capital-tight banks earn profits and build CET1 without inflating RWA!

**4 SA Flaws:** **(1) Unrated Borrower Puzzle** (risky weak firms get $150\%$ if rated, so they stay unrated for $100\%$!), **(2) Wide buckets** (A+ and A− get identical $50\%$), **(3) Lagging downgrades**, and **(4) Sparse SME ratings** in developing markets.

## 2. The Internal Ratings-Based (IRB) Approach

Approved sophisticated banks use internal statistical/ML models to estimate **four parameters**:
1. **PD** (*Probability of Default* — 1-year default chance).
2. **LGD** (*Loss Given Default* = $1 - \text{Recovery Rate}$ — % lost if default hits).
3. **EAD** (*Exposure at Default* — balance owed at default; fixed for term loans, tricky for credit cards/ODs).
4. **M** (*Maturity* — remaining life in years).

**Expected Loss vs. IRB Capital:**
- **$\text{EL} = \text{EAD} \times \text{PD} \times \text{LGD}$** is a routine cost built into the loan's **interest rate spread** and provisions — **NOT covered by capital!**
- **Regulatory Capital ($K$)** covers **Unexpected Loss (UL)** — rare crisis tail losses at the **$99.9\%$ confidence level** ($1$-in-$1,000$-year **Worst-Case Default Rate, WCDR**, driven upward by systemic **asset correlation $\rho$**):
$$
K = \text{EAD} \times \text{LGD} \times (\text{WCDR} - \text{PD}) \times \text{MA}, \qquad \text{RWA}_{\text{IRB}} = 12.5 \times K
$$
*(Here $\text{MA}$ adjusts for longer maturities [$=1$ at 1 year], and $12.5 = 1/0.08$ converts capital into RWA units!)*

*Worked IRB Example (₹10 cr loan, PD $1\%$, LGD $70\%$, WCDR $5\%$, MA $=1$):*
- **$\text{EL}$** $= 10 \text{ cr} \times 0.70 \times 0.01 = \mathbf{\text{₹}7\text{ lakh}}$ (covered by loan interest spread & provisions).
- **$K$** $= 10 \text{ cr} \times 0.70 \times (0.05 - 0.01) \times 1 = \mathbf{\text{₹}28\text{ lakh}}$ ($\text{RWA}_{\text{IRB}} = 12.5 \times 0.28 = \text{₹}3.5\text{ cr}$, effective $35\%$ RW!).

**F-IRB vs. A-IRB:** Under **Foundation IRB (F-IRB)**, the bank models **PD only** while regulators prescribe LGD (e.g., $45\%$), EAD, and M. Under **Advanced IRB (A-IRB)**, the bank models **all four**. To stop **moral hazard** (gaming internal models to artificially shrink RWA), Basel III enforces **(1) continuous validation & backtesting**, **(2) the SA-pegged output floor**, and **(3) the $3\%$ Leverage Ratio backstop**.

> [!warning] Three Classic IRB Myths
> 1. *"IRB capital covers Expected Loss."* **False!** Capital covers *Unexpected* Loss $(\text{WCDR} - \text{PD})$; spreads/provisions cover EL.
> 2. *"Higher PD always means higher capital."* **False!** A lower-PD cyclical borrower with high economy correlation $\rho$ can require more capital than a higher-PD independent borrower!
> 3. *"IRB always gives lower capital than SA."* **False!** Risky books can get *higher* RWA, plus output floors and backtesting limit relief.

---

# 2.4 How CAR Governs Lending, Pricing & Crisis Survival

Putting Capital (Section 2.2) over RWA (Section 2.3) gives **CAR** (called **CRAR** in India):
$$
\text{CAR} = \frac{\text{Tier 1} + \text{Tier 2}}{\text{RWA}_{\text{Credit}} + \text{RWA}_{\text{Market}} + \text{RWA}_{\text{Operational}}} \times 100
$$
*(Note: $\text{RWA}_{\text{Credit}}$ includes **off-balance-sheet credit equivalents**—scaling guarantees and **letters of credit** by conversion factors and risk weights!)*
*Quick Check:* ₹600 cr assets (₹200 cr AAA [$20\%$], ₹300 cr SME [$100\%$], ₹100 cr homes [$35\%$]) $\to \text{RWA} = 40 + 300 + 35 = \text{₹}375\text{ cr}$. With ₹34 cr capital (₹30 cr T1 + ₹4 cr T2), $\text{CAR} = 34/375 = \mathbf{9.07\%}$ — just **7 basis points** *(1 bp = $0.01\%$; 100 bps = 1 percentage point)* above RBI's $9\%$ floor and *below* $11.5\%$ CCB!

## Capital as a Lending Ceiling & RAROC Loan Pricing

Deposits grow fast, but equity grows slowly (via retained profits or costly/dilutive **fresh share issues** that split existing owners' voting/earnings share — **shareholder dilution**). Thus capital caps total RWA:
$$
\text{RWA}_{\max} = \frac{\text{Total Capital}}{\text{CAR}_{\min}}
$$
*Capacity Example (₹9 cr spare capital at RBI $9\%$):* A ₹100 cr AAA loan ($20\%$ RW) uses $9\% \times 20 = \mathbf{\text{₹}1.8\text{ cr}}$ capital, whereas a ₹100 cr unrated SME loan ($100\%$ RW) uses **₹9.0 cr**! The same ₹9 cr lets the bank lend **₹500 cr (5 AAA loans)** vs. **only ₹100 cr (1 SME loan)** — a **$5\times$ capacity gap!**

Because shareholders demand a **Target ROE** (e.g., $15\%$), **RAROC** (*Risk-Adjusted Return on Capital*) pricing adds a **capital-cost spread** on top of funding cost, overhead, and EL:
$$
\text{Extra Capital-Cost Margin} = \text{RW} \times \text{CAR}_{\min} \times \text{Target ROE}
$$
At $\text{CAR}_{\min} = 9\%$ and $\text{Target ROE} = 15\%$: **AAA ($20\%$ RW) = $0.27\%$** | **Home ($35\%$ RW) = $0.47\%$** | **Unrated SME ($100\%$ RW) = $1.35\%$**. *(Note: Recorded slides showed $\text{Target ROE} \times \text{RW}/\text{CAR}$, but capital consumed per rupee lent is $\text{RW} \times \text{CAR}_{\min}$, making the multiplicative formula financially exact!)* Central banks also tweak risk weights as a **sectoral lever** (cutting home RW $50\% \to 35\%$ boosts housing; raising credit-card RW $100\% \to 125\%$ cools unsecured debt).

## Full Bank Case Study: Headroom, Downturn Stress & Recovery Levers

Consider a **₹1,000 cr bank** with **₹65 cr capital**, ₹200 cr Cash/G-Secs ($0\%$), ₹200 cr Homes ($35\%$), ₹200 cr AAA Corporates ($20\%$), ₹300 cr Unrated SMEs ($100\%$), and ₹100 cr Other Assets ($100\%$); RBI CCB threshold = **$11.5\%$**:
1. **Baseline:** $\text{RWA}_0 = 0 + 70 + 40 + 300 + 100 = \mathbf{\text{₹}510\text{ cr}}$ $\to \text{CAR}_0 = 65/510 = \mathbf{12.75\%}$. Minimum capital $= 11.5\% \times 510 = \text{₹}58.65\text{ cr}$, leaving **₹6.35 cr capital headroom** (spare cushion).
2. **Adding ₹100 cr New Loans:** Into **AAA ($20\%$)** $\to$ CAR $12.26\%$ ($+\text{₹}4.05\text{ cr}$ headroom); **Homes ($35\%$)** $\to$ CAR $11.93\%$ ($+\text{₹}2.33\text{ cr}$); **Unrated SMEs ($100\%$)** $\to$ CAR **$10.66\%$** (**−₹5.15 cr CCB breach** $\to$ dividend/bonus curbs!).
3. **Recession Stress Test (From Baseline):** $5\%$ of ₹300 cr SMEs (**₹15 cr**) fail and are **written off** (Capital drops $65 \to \text{₹}50\text{ cr}$; RWA drops $15\text{ cr}$), **AND** the ₹200 cr AAA book is **downgraded to A** ($20\% \to 50\%$, adding $+₹60\text{ cr}$ RWA without lending a single new rupee!):
   - $\text{RWA}_{\text{stress}} = 510 - 15 + 60 = \mathbf{\text{₹}555\text{ cr}}$ $\to \text{CAR}_{\text{stress}} = 50/555 = \mathbf{9.01\%}$ (just **1 bp** above RBI's $9\%$ floor!).
4. **4 Recovery Levers (From $50/555 = 9.01\%$):**
   - *Numerator (add capital):* **(i) Retain ₹5 cr earnings** $\to 55/555 = \mathbf{9.91\%}$ (non-dilutive, hard in recessions); **(ii) ₹10 cr Rights Issue** (selling new shares to existing owners) $\to 60/555 = \mathbf{10.81\%}$ (costly/dilutive).
   - *Denominator (cut RWA):* **(iii) Securitise/sell SME loans** (sheds $100\%$-RW risk); **(iv) Cover ₹60 cr SMEs with CGTMSE sovereign guarantees** (swaps $100\% \to 0\%$ RW via CRM!) $\to \text{RWA} = 495 \to 50/495 = \mathbf{10.10\%}$ with **zero new capital!**

**Procyclicality, EWS & RBI PCA:** Step 3 proves **procyclicality**—downturn write-offs shrink capital *while* rating downgrades inflate RWA, forcing banks to slash lending right when the economy needs credit most (countered by **CCyB** & stress tests!). Because CAR falls *before* cash runs out, supervisors track both its **level and speed of drop** as a bank-level early warning signal. Breaching thresholds triggers RBI's **Prompt Corrective Action (PCA)**—automatic escalating curbs starting with **dividend bans**, then **branch freezes**, and finally **hard caps on new lending**!

---

# 2.5 Applied Lab: Predicting CAR Breaches with Logistic Regression

A bank's **treasury & capital-planning desk** tests thousands of joint lending + economy shocks at once. The Week 2 notebook (`capital_stress_scenario_grid.csv`) runs **3,000 Monte Carlo scenarios** across **7 inputs** (starting RWA/Tier 1/CAR, new loan size & SA risk weight, GDP growth, central-bank policy rate) to predict `car_breach_flag = 1` if post-lending $\text{CAR} < 11.5\%$.

- **Exploratory Proof:** Breach rate is **$0\%$** at $0\%$ RW, rising steadily to **$\approx 2.3\%$** at $75\%$ RW and **$\approx 13.8\%$** at $150\%$ RW.
- **Leakage-Free Pipeline:** Stratified $70/30$ train/test split $\to$ `StandardScaler` fit on train only (so crores and percentages share equal scale for comparing standardized log-odds) $\to$ `LogisticRegression` scored by **ROC-AUC**.
- **Sanity-Checking Signs Against Banking Economics:**
  - **Negative ($-$) (lowers breach risk):** `total_car_start_pct`, `tier1_ratio_start_pct` (bigger starting cushion), and **`starting_rwa_cr`** *(surprising but logical: adding ₹50 cr new RWA dilutes a tiny ₹500 cr base by $10\%$, vs. only $1\%$ on a huge ₹5,000 cr base!)*.
  - **Positive ($+$) (raises breach risk):** `new_lending_cr`, `new_lending_risk_weight`, `policy_rate_pct` (tighter rates squeeze borrowers), and **`gdp_growth_pct` (mildly $+$)** *(overheating booms encourage reckless risk-taking — the exact cycle CCyB fights!)*.
- **Companion Lab Extension:** Uses **XGBoost** on multi-bank panel data to predict **RWA Density** ($\text{RWA} / \text{Total Assets}$ — e.g., $510/1{,}000 = 51\%$ for our Section 2.4 bank), measuring average balance-sheet riskiness.

---

# Quick Exam Cheat Sheet

## Plain-English Word List

| Term | Simple Meaning |
| :--- | :--- |
| **Regulatory Arbitrage** | Dodging capital rules by shifting risky loans to lax countries, off-balance-sheet, or **shadow banks**. |
| **RWA & Cooke Ratio** | Loans scaled by risk weight; Basel I required $\text{Total Capital} / \text{RWA} \ge 8\%$. |
| **CET1 / AT1 / Tier 2** | Pure equity (live first-loss) / perpetual contingent capital (live backup) / subordinated debt (only at failure/PONV). |
| **CCB & CCyB** | Permanent $+2.5\%$ CET1 cushion (payout curbs if dipped) & variable $0\text{–}2.5\%$ boom/bust buffer. |
| **PONV** | Point of Non-Viability — forces private AT1/Tier 2 investors to absorb losses before taxpayers. |
| **Leverage Ratio / LCR / NSFR** | Model-free $\ge 3\%$ Tier 1 floor / 30-day cash-crisis shield (HQLA) / 1-yr stable-funding match. |
| **SA vs. F-IRB / A-IRB** | External rating weights vs. internal models (F-IRB: bank models PD only; A-IRB: bank models PD, LGD, EAD, M). |
| **CRM & Haircut** | Using eligible collateral/guarantees (e.g., CGTMSE) to cut RWA; haircut = safety discount for price drops. |
| **WCDR & Output Floor** | $99.9\%$ 1-in-1,000-yr crisis default rate / Basel III floor capping how low internal models can push RWA. |
| **CAR / CRAR & Basis Point** | $\text{Total Capital} / \text{Total RWA}$; $1\text{ bp} = 0.01\%$ ($100\text{ bps} = 1$ percentage point). |
| **RAROC & Procyclicality** | Pricing loans to earn target ROE on capital ($\text{RW} \times \text{CAR}_{\min} \times \text{ROE}$) / rules worsening recessions. |
| **PCA & RWA Density** | RBI's automatic curbs on weak-CAR banks / $\text{RWA} \div \text{Total Assets}$ (average riskiness of a bank). |

## How to Answer Typical Subjective Exam Questions

1. **"Trace the evolution from Basel I to Basel II to Basel III, explaining what crisis failures each accord fixed."** — Start with extreme $90/10$ leverage, Parity Paradox, and Regulatory Arbitrage $\to$ **Basel I** (1988: 4 fixed buckets, $8\%$ Cooke Ratio; flawed flat $100\%$ corporate weight) $\to$ **Basel II** (2004: 3 Pillars, OpRisk, SA/IRB; 2008 crisis exposed flawed MBS ratings, weak hybrid capital, excess leverage, zero liquidity rules) $\to$ **Basel III** (macroprudential shift: strict CET1, CCB/CCyB, PONV, $3\%$ Leverage Ratio, LCR/NSFR, G-SIB/D-SIB surcharges, output floor).
2. **"Why does capital quality matter as much as capital quantity? Explain the Basel III Stability Stack."** — Distinguish **cash (Asset)** from **capital (Equity/Liability)**. Compare going-concern **CET1/AT1** vs. gone-concern **Tier 2** using the **Bank A vs. Bank B ($8\%$ total, $4\%$ loss)** proof. Explain how **CCB** fixes the **cliff-edge problem** via quartile payout limits, **CCyB** fights cycles, **Leverage Ratio** stops model gaming, and **LCR/NSFR** stop funding runs.
3. **"Compare the Standardised Approach (SA) and IRB Approach, including Expected vs. Unexpected Loss."** — Outline SA weights ($0\%$ domestic govt, $20\%$ AAA, $35\%$ homes, $75\%$ retail, $100\%$ unrated/CRE, $125\%$ cards), CRM (Simple vs. Comprehensive haircuts), and SA's 4 flaws (Unrated Borrower Puzzle!). Contrast with **IRB** ($K = \text{EAD} \cdot \text{LGD} \cdot (\text{WCDR} - \text{PD}) \cdot \text{MA}$, $\text{RWA} = 12.5 K$), emphasizing capital covers **UL** (not EL), **F-IRB vs. A-IRB**, and anti-gaming controls (backtesting, output floor, leverage ratio).
4. **"How does CAR constrain lending capacity, drive RAROC pricing, and create procyclicality?"** — Show $\text{RWA}_{\max} = \text{Capital}/\text{CAR}_{\min}$ (₹9 cr spare capital funds 5 AAA loans vs. 1 SME loan!). Derive $\text{Extra Margin} = \text{RW} \times \text{CAR}_{\min} \times \text{Target ROE}$ ($0.27\%$ AAA vs. $1.35\%$ SME). Walk through the **₹1,000 cr bank stress test** (write-offs shrink numerator + AAA$\to$A downgrades swell denominator $\to$ CAR drops $12.75\% \to 9.01\%$) and compare **numerator** (retained profit, rights issue) vs. **denominator** (securitisation, CGTMSE guarantees) recovery levers + **RBI PCA**.
5. **"Explain how logistic regression stress-tests CAR breaches and verify the economic signs of key predictors."** — Describe the 3,000-scenario Monte Carlo grid predicting $\text{CAR} < 11.5\%$ via stratified split + `StandardScaler` (train-only!) + `LogisticRegression` (ROC-AUC). Highlight breach rate jumping $0\% \to 13.8\%$ across $0\% \to 150\%$ RW, and explain the two subtle signs: **`starting_rwa_cr` ($-$)** (larger base suffers smaller proportional dilution) and **`gdp_growth_pct` (mildly $+$)** (boom exuberance fuels risk-taking).
