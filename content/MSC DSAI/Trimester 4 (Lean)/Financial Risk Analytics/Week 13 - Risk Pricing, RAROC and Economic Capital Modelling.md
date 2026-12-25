> [!info] Beginner-Friendly Lean Notes
> **What This Week Answers:** Once a bank knows how much risk capital its loans and desks need, how does it measure which business units truly make owners richer (**RAROC**), combine totally different risks across the whole bank (**Economic Capital**), and price loans smartly when raising interest rates can drive good customers away?
> **Read Time:** ~9–10 min | **Full Detailed Notes:** [Open Original Note](<../../Trimester 4/Financial Risk Analytics/Week 13 - Risk Pricing, RAROC and Economic Capital Modelling.md>)

# The Big Picture: Turning Risk Measurement into Profitable Bank Decisions

Week 12 showed how to measure worst-case portfolio losses (**Credit VaR**). **Week 13 is the grand finale—turning risk math into boardroom decisions!** Surviving downturns is only half of banking; the other half is charging fair interest rates and putting scarce **equity capital** (owners' loss-absorbing safety cushion—*not* idle cash!) into the divisions that actually create shareholder wealth.

```mermaid
flowchart LR
    A["13.1 RAROC & 4-Layer Loan Pricing"] --> B["13.2 Economic Capital (3 Risk Shapes, Aggregation & Allocation)"]
    B --> C["13.3 Lab: Acceptance-Aware Repricing (Price Elasticity & Attrition)"]
```

---

# 13.1 Risk-Based Pricing & RAROC

## Why Raw Profit Misleads — And How RAROC Fixes It

Rewarding managers purely on **raw accounting profit** encourages reckless lending! Suppose **Unit A** makes **USD 10M profit** using **USD 200M of risk capital**, while **Unit B** makes **USD 8M profit** using only **USD 50M of risk capital**, and shareholders demand a **$10\%$ hurdle rate** (**cost of equity** — minimum return required by owners):
- Raw profit crowns Unit A (`USD 10M > USD 8M`).
- **RAPM** (**Risk-Adjusted Performance Measurement**) via **RAROC** (**Risk-Adjusted Return on Capital**) divides expected net profit by **Economic Capital (EC)**:

$$
\text{RAROC} = \frac{\text{Revenues} - \text{Costs} - \text{Expected Losses (EL)}}{\text{Economic Capital (EC)}}, \qquad \text{where } \text{EC} = \text{VaR}_\alpha - \text{EL}
$$

- **Unit A RAROC:** $10 / 200 = \mathbf{5\%} < 10\%$ hurdle $\implies$ **destroys USD 10M of shareholder value** (needs USD 20M profit to justify USD 200M capital)!
- **Unit B RAROC:** $8 / 50 = \mathbf{16\%} > 10\%$ hurdle $\implies$ **creates USD 3M of excess value** and deserves expansion capital!

*(Terminology quirk: Because the denominator carries the risk adjustment, this is strictly **RORAC** [Return on Risk-Adjusted Capital]—but the entire banking industry calls it **RAROC**!)*

**Ex-Ante vs. Ex-Post RAROC:** Use **Ex-Ante (forward-looking)** RAROC before making loans for pricing and budgeting; use **Ex-Post (backward-looking)** RAROC afterward for accountability and checking model drift.
> [!warning] Never Exit a Business Over One Bad Ex-Post Year!
> One unlucky recession or rate shock can temporarily drop ex-post RAROC from $15\%$ to $5\%$. Strategic exit/expansion decisions must follow **multi-year trends and normalized ex-ante RAROC**, not single-year noise!

## Building RAROC Step-by-Step (With Capital Credit)

Four clean accounting steps (remember: **cost of funds** = rate paid on deposits/debt; **spread** = loan rate minus cost of funds; **$100\text{ bps} = 1\%$**):
1. $\text{Spread} = \text{Loan Rate} - \text{Cost of Funds}$
2. $\text{Expected Contribution} = \text{Spread} - \text{EL}$
3. $\text{Expected Profit} = \text{Expected Contribution} - \text{Operating / Admin Costs}$
4. $\text{RAROC} = \text{Expected Profit} \div (\text{VaR}_\alpha - \text{EL})$

**Adding the Capital Credit ($r_f$):** Since equity capital is parked in safe government bonds (Treasury bills) earning the risk-free rate $r_f$, banks often credit $r_f \times \text{EC}$ to the numerator—which simply shifts every unit's RAROC up by $+r_f$ ($\text{RAROC}_{\text{adj}} = \text{RAROC}_{\text{base}} + r_f$). *(Just apply pre-tax/post-tax and $r_f$ rules identically across all units!)*

- **Worked Comparison (AA Bank vs. BBB Bank per USD 100 lent):**
  - **AA-Rated Bank** ($\alpha = 99.97\%$ VaR $= 5\%$, $\text{EL} = 1\%$, spread $= 2.5\%$, admin $= 0.7\%$, $r_f = 2\%$): $\text{EC} = 5 - 1 = \text{USD }4.00$; Profit $= 2.5 - 1.0 - 0.7 = \text{USD }0.80 \implies \text{Base RAROC} = 0.80/4.00 = \mathbf{20\%}$; with $2\%$ capital credit $= \mathbf{22\%}$!
  - **BBB-Rated Bank** ($\alpha = 99.8\%$ VaR $= 6\%$, $\text{EL} = 1.5\%$, spread $= 3.0\%$, admin $= 0.5\%$, $r_f = 2.5\%$): $\text{EC} = 6 - 1.5 = \text{USD }4.50$; Profit $= 3.0 - 1.5 - 0.5 = \text{USD }1.00 \implies \text{Base RAROC} = 1.00/4.50 = \mathbf{22.2\%}$; with $2.5\%$ credit $= \mathbf{24.7\%}$! *(Proves **Myth #1 is FALSE**: higher risk does NOT automatically mean lower RAROC—a wider spread + lower costs beat the safer bank! Also **Myth #2 is FALSE**: EC $\neq$ Basel **RWA** [statutory floor]!)*

**Why RAROC Beats Traditional Ratios:**
- **ROE** (Net Income $\div$ Book Equity) uses backward-looking accounting equity, ignoring tail risk.
- **NIM** (Net Interest Margin) ignores expected defaults AND capital used.
- **Sharpe Ratio** (Excess Return $\div$ Std. Dev.) treats upside and downside volatility symmetrically, missing credit's fat downside tail!

## The Golden Rule of Loan Pricing & Fixing a Sub-Hurdle Loan

> [!note] Foundational Rule of Risk-Based Pricing
> **Price Expected Losses ($\text{EL}$) into the interest spread; capitalize Unexpected Losses ($\text{VaR}_\alpha - \text{EL}$) with Economic Capital!**

Setting $\text{RAROC} \ge h$ (hurdle rate) gives the **4-layer break-even loan interest rate**:

$$
\text{Loan Rate} \ge \text{Cost of Funds} + \text{Admin Costs} + \text{EL} + h \times (\text{VaR}_\alpha - \text{EL})
$$

*(Quick check: $4.0\%$ funds $+ 0.4\%$ admin $+ 1.0\%$ EL $+ 21\% \times 4.0\%$ EC $= \mathbf{6.24\%}$ floor; charging $6.5\%$ yields $27.5\%$ RAROC $> 21\%$!)*

- **What if a quoted loan fails the hurdle?** *(Example: Profit USD 0.95 / EC USD 5.00 = **$19\%$ RAROC** vs. **$21\%$ hurdle** [needs USD 1.05 profit]):*
  1. **Reprice up** (higher spread or upfront fees — watch out for losing the client!).
  2. **Cut risk / EC** via **collateral** (pledged assets), **guarantees**, or tighter **covenants** (shrinking EC from USD 5.00 to USD 4.52 restores $21\%$ RAROC!).
  3. **Decline**, *unless* low-capital **ancillary cross-sell** fees (cash management, payroll, FX hedging) make the whole relationship profitable!

---

# 13.2 Economic Capital Framework: Shapes, Aggregation & Allocation

## Three Equity Lenses, Target Ratings & Risk Scope

- **Book Equity** (historical accounting $\text{Assets} - \text{Liabilities}$) vs. **Regulatory Capital** (Basel statutory minimum) vs. **Economic Capital** (internal statistical tail buffer $\text{VaR}_\alpha - \text{EL}$, serving two governance roles: **disciplining risk-taking via capital budgets** + **benchmarking performance/adequacy**).
- **Target Rating Sets $\alpha$:** Targeting **AA** ($\approx 0.03\%$ yearly failure odds $\implies \alpha = \mathbf{99.97\%}$) lowers **wholesale borrowing costs** (cheaper bank debt) but locks up huge equity. Targeting **BBB** ($0.2\%$ odds $\implies \alpha = \mathbf{99.8\%}$) frees huge capital for lending or **share buybacks** (e.g., $\text{EL}=1.2\%$, $99.97\%$ VaR $= 5.5\% \implies \text{EC}_{\text{AA}} = \mathbf{4.3\%}$ vs. $99.8\%$ VaR $= 3.8\% \implies \text{EC}_{\text{BBB}} = \mathbf{2.6\%}$ — a **$39.5\%$ capital cut** on the exact same loan book!).
- **Top-Down vs. Bottom-Up:** **Top-Down** (like **Merton's structural model** treating bank equity as a call option on total assets) can't split capital by division for RAROC. **Bottom-Up** (dominant in practice) models each risk/unit separately and combines them via correlations or **copulas** (statistical joiners preserving fat tails).
- **Risk Scope:** **Credit, Market, and Operational Risk** carry *both* mandatory Basel regulatory capital and internal EC. *(Important Basel nuance: Operational Risk **includes model risk and legal risk**, but **excludes strategic & reputational risk**!)* **Business Risk** (strategic missteps & reputational runs) sits in **internal Economic Capital only**!

## Modeling Three Very Different Loss Shapes (Standardized to 1 Year & Same $\alpha$)

Before combining risks, standardize every risk to **1 year** and the **same $\alpha$**. Notice how **standard deviation** (2nd moment), **skewness** (3rd moment), and **raw kurtosis** (4th moment — Normal $= 3$) shift dramatically across risk types:

| Risk Type | Distribution Shape | Std. Dev. | Skewness | Raw Kurtosis | Primary Modelling Method |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **Market Risk** | Symmetric; fits **Student's $t$ ($df=11$)** | **High** | **$\approx 0$** | **Low ($\approx 3$)** | Daily P&L scaled by **$\sqrt{252}$** (i.i.d. + **CLT**)! *Ex:* USD 5M daily $\sigma \implies \sigma_{1\text{yr}} = 5\sqrt{252} = \text{USD }79.37\text{M}$; at $z_{0.998}=2.88$, **$\text{VaR}_{99.8\%} = \text{USD }228.6\text{M}$**! |
| **Credit Risk** | Right-skewed (**default clustering**) | Moderate | **$\approx 1.5$** | **$\approx 5$** | **CreditMetrics / CreditRisk+ / Monte Carlo**. *Unconditional (TTC)* stays steady (e.g., USD 93M), whereas *Conditional (PIT)* jumps under recession stress (PD $1\%\to 2\%$: USD 93M $\to$ USD 133M!). |
| **Operational Risk** | Steep near $0$ + **extreme outlier tail** | **Low** | **$\approx 3.0$** | **Extreme ($> 12$)** | Basel **AMA** (internal loss data + **scenario analysis** + **EVT** [Extreme Value Theory]). *Ex:* 9 quiet USD 1M yrs + 1 USD 200M fraud yr $\implies$ mean USD 20.9M, kurtosis $\approx 12$, EC USD 150M! *(Business risk stays subjective.)* |

*Who faces which risk most?* Credit dominates lending/derivatives; Market dominates trading; **Operational risk** is increasingly viewed as #1 bank-wide and dominates **asset management** (clients eat market drops, while fraud/lawsuits hit the firm's own capital!). Watch **cross-risk crisis chains**: Credit $\times$ Market (**wrong-way risk**), Liquidity $\times$ Market (fire-sale spirals like **LTCM**), and Operational $\times$ Market (hidden rogue trading blowing up when markets turn).

## Aggregating Enterprise Capital (4 Methods + Deutsche Bank Case)

Because risks don't crash in perfect lockstep, diversified enterprise capital sits below the simple sum (saving the **diversification benefit** $= \sum \text{EC}_i - \text{EC}_{\text{total}}$; bounded between $\sqrt{\sum \text{EC}_i^2}$ at $\rho=0$ and $\sum \text{EC}_i$ at $\rho=1$):

1. **Simple Summation ($\rho = 1$):** Mandated by **Basel** for regulatory capital; **Rosenberg & Schuermann** show it **overstates** true capital by **$\approx 40\%$**!
2. **Normal Distribution Approach ($\sigma_p = \sqrt{\sum\sum\rho_{ij}\sigma_i\sigma_j}$ scaled by $z_\alpha$):** Erases fat tails; **Rosenberg & Schuermann** show it **understates** true capital by **$\approx 40\%$** (dangerous!).
3. **Full Copula Approach:** Maps each marginal onto percentiles and simulates joint fat tails — most accurate, hardest/slowest to calibrate.
4. **Hybrid Approach (Best Practical Compromise!):** Plugs each unit's *true fat-tailed* standalone $\text{EC}_i$ straight into the quadratic correlation formula:
   $$
   \text{EC}_{\text{total}} = \sqrt{\sum_i \sum_j \rho_{ij}\, \text{EC}_i\, \text{EC}_j}
   $$
   Exact under normality, keeps fat-tail heaviness, and runs fast!

- **Real-World Case — Deutsche Bank (2013):** Credit (€12,013M) + Market (€12,738M) + Operational (€5,253M) = €30,004M subtotal **$-$ €4,515M diversification benefit ($\approx 15\%$ savings)** **+ €1,682M Business Risk (ZERO diversification offset — scandals hit during crises!)** = **€27.2 billion Total EC** vs. **€38.5 billion actual Core Tier 1 equity** $\implies$ healthy **€11.3 billion surplus**!

## Allocating Diversified Capital Back to Business Units

How do you divide that smaller diversified total back to divisions for unit RAROC?
1. **Simple Proportional:** $\text{EC}_i^{\text{prop}} = \frac{\text{EC}_i^{\text{standalone}}}{\sum \text{EC}_k^{\text{standalone}}} \times \text{EC}_{\text{total}}$. Easy, *but* gives risk-concentrating units the same discount as diversifying units!
2. **Incremental / Component Allocation (Grounded in Euler's Theorem):** Measures each unit's "with-vs.-without" removal impact $\Delta \text{EC}_i = \text{EC}_{\text{total}} - \text{EC}_{\text{total}\setminus\{i\}}$, then scales proportionally ($\text{EC}_i^{\text{inc}} = \frac{\Delta\text{EC}_i}{\sum \Delta\text{EC}_k} \times \text{EC}_{\text{total}}$) since raw removal impacts sum to less than $\text{EC}_{\text{total}}$. **Rewards diversifiers with lower EC and higher RAROC!**

- *3-Unit Allocation Example:* Standalones USD 80M, 120M, 60M (sum USD 260M); Diversified total **USD 180M** (USD 80M / $30.8\%$ savings). Removal impacts: 40M, 90M, 20M (sum 150M $\to$ scale $\times 1.2$):
  - **Proportional:** Unit 1 = **55.4M**, Unit 2 = **83.1M**, Unit 3 = **41.5M**.
  - **Scaled Incremental:** Unit 1 = **48.0M**, Unit 2 = **108.0M** ($+24.9\text{M}$!), Unit 3 = **24.0M** ($-17.5\text{M}$ diversifier reward!).
  - **Huge RAROC Flip:** If Unit 2 earns USD 10M profit, its RAROC drops from **$12.0\%$** (beats $10\%$ hurdle!) under proportional to **$9.3\%$** (fails $10\%$ hurdle!) under incremental! *(Same effect in the 2-unit 100 / 153.7 $\to$ 203.2 example: Unit 1 drops $80.1 \to 68.2$ while Unit 2 climbs $123.1 \to 135.3$!)*

*(Follow the **8-step implementation loop**: measure standalone 1-yr ECs $\to$ pick copula/hybrid $\to$ compute diversified EC $\to$ pick proportional/incremental $\to$ compute unit RAROCs $\to$ link to pay/budgets $\to$ audit correlations $\to$ stress-test when crisis correlations spike!)*

---

# 13.3 Applied Lab: RAROC Repricing & Borrower Acceptance Behavior

Raising rates on sub-hurdle loans sounds easy on paper—until **price elasticity** hits! Borrowers can **refinance** with rivals (**attrition**), causing **adverse selection** (safe clients leave for cheaper banks; risky clients stuck with no options accept the hike!).

## Lab Setup ($1{,}500$ Loans) & Logistic Acceptance Model

Across 1,500 loans (SME, Retail Mortgage, Retail Unsecured, Corporate Large; $71.0\%$ historical acceptance), loan-level RAROC uses **$\text{EC} = \text{Exposure} \times \text{Risk Weight} \times 0.08 \times 1.06$**, **$14.0\%$ hurdle**, **$1.2\%$ operating cost**, and $\text{RAI} = \text{Spread Income} - \text{OpCost} - \text{EL}$.

A **Logistic Regression** (70/30 stratified split, **test ROC-AUC = $0.7994$**) predicts acceptance probability $\hat{p}_{\text{accept}}$ from 4 behavioral features:
- **Sticky (+) drivers:** `relationship_years` ($+0.089$, $+9\%$ odds/yr) and `num_products_held` (**$+0.603$**, $>+80\%$ odds per extra product!).
- **Exit (−) drivers:** `competitor_rate_gap_pct` (**$-0.798$**) and `proposed_spread_increase_pct` (**$-0.788$**) — each $+1\text{ pp}$ jump slashes acceptance odds by **more than half**, fueling adverse selection!

## Acceptance-Weighted Expected RAROC & Policy Showdown

If a borrower declines and exits, the loan enters **runoff** (winds off the balance sheet, baseline $\text{RAROC}_{\text{runoff}} = 0\%$):

$$
\mathbb{E}[\text{RAROC}_{\text{reprice}}] = \hat{p}_{\text{accept}} \cdot \text{RAROC}_{\text{repriced}} + (1 - \hat{p}_{\text{accept}}) \cdot \text{RAROC}_{\text{runoff}}
$$

**Acceptance-Aware Rule:** Reprice *only* if $\mathbb{E}[\text{RAROC}_{\text{reprice}}] > \text{RAROC}_{\text{current}}$ (equivalently, $\hat{p}_{\text{accept}} > \hat{p}^* = \frac{\text{RAROC}_{\text{current}} - \text{RAROC}_{\text{runoff}}}{\text{RAROC}_{\text{repriced}} - \text{RAROC}_{\text{runoff}}}$ — **a loan-specific cutoff, NOT one fixed rule like $60\%$!**).

| Metric Across **$356$ Sub-Hurdle Loans** ($\text{RAROC} < 14\%$) | Value | Business Takeaway |
| :--- | :---: | :--- |
| **Average Current RAROC** | **$-5.6\%$** | Deeply value-destroying right now. |
| **Naive Repriced RAROC** *(assumes $100\%$ accept)* | **$+15.7\%$** | Looks like it clears the $14\%$ hurdle on paper! |
| **Acceptance-Weighted Expected RAROC** | **$+10.2\%$** | Drops $5.5\text{ pts}$—**still below $14\%$ hurdle!** |
| **Naive Gain vs. Realistic Gain (all $356$)** | $+21.4\text{ pts}$ vs. **$+15.8\text{ pts}$** | **$5.6\text{ pts}$ of attrition value leakage!** |
| **Acceptance-Aware Selection** | **$350$ repriced ($6$ skipped)** | Skipping $6$ positive-but-sub-hurdle loans lifts gain on repriced accounts to **$+16.1\text{ pts}$**! |

> [!note] What If Losing a Client Hurts *Below* Zero ($\text{RAROC}_{\text{runoff}} < 0$)?
> Losing a multi-product client forfeits cross-sell fees and triggers **deposit runoff** (losing cheap checking/savings deposits)! Setting $\text{RAROC}_{\text{runoff}} < 0$ raises every loan's required $\hat{p}^*$, making the bank far **more selective**—favouring retention pricing or collateral/covenants over aggressive hikes! *(This closes the full **Week 1 $\to$ Week 13** loop across the 4 lending levers: **product, quantum, pricing, tenure**!)*

---

# Quick Exam Cheat Sheet

## Plain-English Word List

| Term | Simple Meaning |
| :--- | :--- |
| **RAPM / RAROC / Hurdle Rate** | Risk-adjusted performance / $(\text{Rev} - \text{Costs} - \text{EL}) \div \text{EC}$ / shareholders' minimum required return (**cost of equity**). |
| **Ex-Ante vs. Ex-Post RAROC** | Forward-looking (pricing & budgeting) vs. backward-looking (accountability & model checks—never exit on 1 bad year!). |
| **Capital Credit ($r_f$)** | Risk-free Treasury return credited on equity capital ($\text{RAROC}_{\text{adj}} = \text{RAROC}_{\text{base}} + r_f$). |
| **Book Equity / Regulatory Capital / EC** | Historical accounting residual / Basel legal floor / internal statistical tail buffer ($\text{VaR}_\alpha - \text{EL}$). |
| **Top-Down vs. Bottom-Up EC** | Whole-bank balance sheet (Merton; no unit RAROC) vs. unit-by-unit risk models joined via correlations/copulas (standard!). |
| **AMA / EVT / Business Risk** | Operational risk model (history + scenarios + Extreme Value Theory) / strategic & reputational risk (in EC only, NOT Basel!). |
| **Hybrid Aggregation** | $\text{EC}_{\text{total}} = \sqrt{\sum\sum\rho_{ij}\text{EC}_i\text{EC}_j}$ — keeps fat tails + diversification without slow full copulas. |
| **Proportional vs. Incremental (Euler)** | Equal diversification discount for all vs. allocating by each unit's marginal removal impact (rewards diversifiers!). |
| **Core Tier 1 Capital** | Highest-quality bank equity + retained earnings (Deutsche Bank 2013: €38.5B vs. €27.2B EC = €11.3B surplus). |
| **Price Elasticity / Attrition / Runoff** | Borrowers refinancing elsewhere after rate hikes (drives **adverse selection** & **deposit runoff**). |
| **Acceptance-Weighted Expected RAROC** | $\hat{p}_{\text{accept}}\cdot\text{RAROC}_{\text{repriced}} + (1-\hat{p}_{\text{accept}})\cdot\text{RAROC}_{\text{runoff}}$ — prevents attrition value leakage! |

## How to Answer Typical Subjective Exam Questions

1. **"Why is RAROC superior to raw profit, ROE, NIM, and the Sharpe Ratio? Show the 4-layer pricing rule."** — Show Unit A (USD 10M / USD 200M = $5\%$, destroys value) vs. Unit B (USD 8M / USD 50M = $16\%$, creates value at $10\%$ hurdle). Contrast ROE (book equity), NIM (ignores EL & capital), and Sharpe (symmetric volatility). State the golden rule (**price EL into spread; capitalize UL via EC**) and write $\text{Loan Rate} \ge \text{Cost of Funds} + \text{Admin} + \text{EL} + h(\text{VaR}_\alpha - \text{EL})$. Mention the 3 fixes for a sub-hurdle loan (reprice, collateral/covenants, decline/cross-sell).
2. **"Compare Market, Credit, and Operational risk loss distributions—why does one generic Normal model fail across all three?"** — Standardize all to **1 year** & same **$\alpha$** (e.g., $99.97\%$ AA vs. $99.8\%$ BBB). Contrast Market (symmetric, $\sqrt{252}$ CLT scaling, Student-$t$ $df=11$, kurtosis $\approx 3$), Credit (right-skewed default clustering, kurtosis $\approx 5$, CreditMetrics/CreditRisk+), and Operational (steep near $0$, extreme outlier tail, kurtosis $>12$, AMA + EVT). A Normal model massively understates Credit & Operational $99.97\%$ tails! Mention cross-risk spirals (WWR, LTCM illiquidity, rogue trading).
3. **"Compare the four enterprise capital aggregation methods and explain Deutsche Bank's 2013 economic capital structure."** — Compare **Simple Summation** (Basel standard, **overstates $\approx 40\%$** per Rosenberg & Schuermann), **Normal** (**understates $\approx 40\%$**—solvency danger!), **Full Copula** (exact tails, heavy compute), and **Hybrid** ($\sqrt{\sum\sum\rho_{ij}\text{EC}_i\text{EC}_j}$—keeps fat tails + fast!). Cite **Deutsche Bank 2013**: Credit + Market + Op = €30.0B minus €4.5B ($15\%$) diversification **plus €1.7B Business Risk (zero diversification!)** = €27.2B EC vs. €38.5B Core Tier 1 equity.
4. **"Contrast Simple Proportional vs. Incremental (Euler-grounded) capital allocation—how does the choice change RAROC and pricing?"** — Write both formulas (noting raw removal impacts $\Delta \text{EC}_i$ sum below $\text{EC}_{\text{total}}$ and require rescaling). Use the **3-unit example** (USD 80/120/60M $\to$ USD 180M diversified): proportional gives Unit 2 USD 83.1M (**$12.0\%$ RAROC**, passes $10\%$ hurdle), whereas incremental charges high-correlation Unit 2 USD 108.0M (**$9.3\%$ RAROC**, fails hurdle!) while cutting diversifying Unit 3 from 41.5M to 24.0M—aligning division incentives with enterprise diversification!
5. **"Why does naive RAROC repricing fail in live markets? Summarize the Week 13 Repricing Acceptance Lab."** — Explain **price elasticity**, **attrition**, and **adverse selection** (logistic model AUC $= 0.7994$: `num_products_held` $+0.603$ increases stickiness, while `competitor_rate_gap` $-0.798$ & `spread_increase` $-0.788$ cut acceptance odds by $>50\%$). Show the **356 sub-hurdle loans**: naive repricing promises $+15.7\%$ RAROC ($+21.4\text{ pts}$), but acceptance-weighted RAROC drops to $+10.2\%$ (**$5.6\text{ pts}$ attrition leakage**); skipping 6 value-destroying hikes via loan-specific $\hat{p}^*$ raises gain on repriced accounts to $+16.1\text{ pts}$—and negative runoff ($\text{RAROC}_{\text{runoff}} < 0$ from lost deposits/cross-sell) makes selectivity even stricter!
