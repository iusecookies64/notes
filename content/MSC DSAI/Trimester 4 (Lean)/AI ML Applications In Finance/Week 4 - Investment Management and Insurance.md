> [!info] Beginner-Friendly Lean Notes
> **What This Week Answers:** How do professionals combine stocks and bonds into safe wealth-building portfolios (**investment management**), how do **insurers** price and pool unpredictable disasters, and where must humans draw the legal line on AI decisions?
> **Read Time:** ~10 min | **Full Detailed Notes:** [Open Original Note](<../../Trimester 4/AI ML Applications In Finance/Week 4 - Investment Management and Insurance.md>)
> *(Currency key: **₹** = Indian Rupees; 1 lakh = 100,000; 1 crore = 100 lakh = 10 million.)*

# The Big Picture: Two Giant Industries Built on Top of Markets

Week 3 showed how individual stocks and bonds are traded and settled. Week 4 zooms one level up to two massive industries powered by those markets—with opposite goals:
- **Investment Management (`4.1`):** Taking calculated risk on purpose—combining assets into a balanced portfolio to grow wealth safely over time.
- **Insurance (`4.2`):** Pooling unpredictable, potentially devastating bad luck (accidents, fires, illness, early death) across thousands of people so no single household is wiped out.

From there, `4.3` examines how **AI/ML** transforms robo-advisors, underwriting, and claims—and why regulators (**SEBI, IRDAI, EU AI Act**) insist on **Human-in-the-Loop (HITL)** accountability—before `4.4` walks through a **hands-on Python lab** building a crystal-clear underwriting risk scorecard.

---

# 4.1 Investment Management: Building and Grading Portfolios

While **retail banking** handles everyday deposits and personal loans, **investment banking** and **wealth management** divisions build investment **portfolios** (collections of holdings across **asset classes**—groups of assets sharing similar behavior: **equities**, **bonds/debt**, **cash**, and **hybrids**), managing Indian client mandates from lakhs to tens of crores.

## Portfolio Construction, Diversification, and Modern Portfolio Theory

You never judge a stock in isolation—you judge how all holdings move *together* around **three investor-specific factors**:
1. **Risk Tolerance:** How much **volatility** (up-and-down price swing) an investor can take—both *financial capacity* to survive **drawdowns** (peak-to-bottom drops, e.g., ₹10 lakh falling $30\%$ to ₹7 lakh) without missing bills, and *emotional calm* not to panic-sell at the bottom.
2. **Time Horizon:** How long money stays invested. Stocks swing wildly over 6–12 months (bad for near-term cash needs), but company earnings tend to compound over 3–5+ years.
3. **Liquidity Needs:** How fast and cheaply you can turn holdings into cash (listed large stocks = seconds; unlisted firms or real estate = months or heavy discounts).

**Diversification & Modern Portfolio Theory (MPT, Markowitz):** **Correlation ($\rho \in [-1, 1]$)** measures whether two assets move together. Whenever $\rho < 1$ (e.g., pairing an airline hurt by high oil prices with an oil producer helped by high oil prices), combining them lowers *total portfolio risk* without changing any single stock's risk! Managers diversify across **market capitalization** ($\text{share price} \times \text{total shares}$: steady **large-cap** vs. bumpy **small-cap**), sectors, and macro forces (**geopolitics**, **inflation**, RBI **repo rates** [the policy rate at which the central bank lends short-term money to banks], and government policy).

> [!example] Example: The ₹10 Crore PSU Engineering Temptation
> A wealthy client (**HNWI** — High-Net-Worth Individual) hands a wealth team a ₹10 crore **corpus** (capital pool). Government policy strongly favors **PSU** (state-owned) engineering stocks for the next 5 years. Should they put $100\%$ into 10 PSU engineering firms? **No!** Even across 10 companies, all share the same government budget and policy risk (high positive correlation $\rho \gg 0$)—one budget cut crashes the whole portfolio. Keep a capped weight in PSU engineering and spread the rest across unrelated sectors and large-cap tiers!

**The Risk-Return Tradeoff:** Diversification removes company-specific shocks, not economy-wide recessions. Higher expected return requires accepting higher uncertainty—so **no single portfolio is "best" for everyone** (a 25-year-old's 20-year equity plan would be reckless for a retiree!).

## Asset Allocation (SAA vs. TAA) and Rebalancing

**Asset allocation** (choosing the big pie slices: equities vs. bonds vs. cash) explains **far more** of long-term return and risk variation than **security selection** (picking Stock A over Stock B inside the equity slice!).

| Feature | Strategic Asset Allocation (SAA) | Tactical Asset Allocation (TAA) |
| :--- | :--- | :--- |
| **Horizon & Style** | Long-term target mix tied to client goals; disciplined/passive | Short- to medium-term active tilts based on market views |
| **Core Bet** | Long-term asset relationships hold; consistent **market timing** is very hard | Skilled managers can spot temporary **mispricings**, **overvaluation**, or shifting **market regimes** to dodge a **correction** ($\ge 10\%$ drop) |
| **Main Risk** | Rides through temporary downturns | Bad timing underperforms the simple SAA baseline |

*(Most big institutions use a **blended model**: anchored on SAA with small, bounded tactical tilts.)*

**Allocation Drift & Rebalancing:** Even if you don't trade, winners grow bigger—causing **allocation drift** *(mechanical portfolio weight shift—NOT ML model drift!)*. Example: a ₹10 lakh 60/40 equity-bond mix where equities jump $+50\%$ to ₹9 lakh (bonds stay ₹4 lakh) becomes ₹13 lakh at **$69.2\%$ equities**—riskier than planned! **Rebalancing** restores 60/40 by selling ₹1.2 lakh of equities and buying bonds, triggered either **calendar-based** (quarterly/yearly) or **threshold-based** (crossing a **tolerance band** like $55\%\text{–}65\%$). Because rebalancing is rules-based and emotion-free, it fits robo-advisors naturally.

## Grading Performance: Beyond Raw Returns

Never judge skill using raw returns or **CAGR** (Compound Annual Growth Rate — smoothed yearly growth hiding wild interim swings)! *Example:* Portfolio A's $27\%$ CAGR isn't automatically better than Portfolio B's $26\%$ if A took huge drawdown risk; and comparing an HDFC Large Cap fund ($14\%$) against a risky single-sector thematic fund ($19\%$) is apples-to-oranges unless each is graded against its own **benchmark** (a passive reference **market index** like India's **Nifty 50** for large-caps vs. a sector index for thematic funds).

| Metric | What It Measures | Plain-English Distinction |
| :--- | :--- | :--- |
| **Sharpe Ratio** | Return per unit of **total volatility** *(market volatility is tracked by **VIX**)* | Baseline measure; penalizes both upside jumps and downside drops equally |
| **Sortino Ratio** | Return per unit of **downside volatility only** | Punishes *only* harmful losses, leaving nice upside surges unpenalized |
| **Alpha ($\alpha$)** | Extra return above (or below) benchmark expectation for that risk | Measures active manager skill *(NOT statistical Type I error $\alpha$!)* |

**Time-Weighted Return (TWR) vs. Money-Weighted Return (MWR):**
- **TWR:** Ignores when the client added/withdrew money $\to$ **fair way to grade a fund manager's skill**.
- **MWR:** Weights each period by how much money was actually invested $\to$ **shows the investor's true personal profit/loss**.
- *Classic Example:* A fund earns $+20\%$ in Year 1 and $-10\%$ in Year 2 $\to$ $\text{TWR} = (1.20)(0.90) - 1 = \mathbf{+8\%}$. Yet an investor who puts in just ₹10,000 in Year 1 (gains ₹2,000) and dumps ₹10 lakh in right before Year 2 (loses ~₹1 lakh) suffers a painful negative **MWR**! *(Always check which one a **fund factsheet** reports!)*

**Fees & Currency Effects:**
- **Gross vs. Net Return:** **Expense ratios**, **management fees**, and **transaction costs** (brokerage, taxes, bid-ask spreads) compound negatively every year—a $1\%\text{–}2\%$ yearly drag takes a giant bite over 20–30 years, so disclosures must show **net-of-fee** returns.
- **Currency (FX) Example:** Suppose an Indian investor converts ₹80 into USD 1 to buy a US stock that rises $+10\%$ to USD 1.10:
  - If the rupee **strengthens** to ₹72/USD $\to$ $1.10 \times 72 = \text{₹}79.20$ (**$-1\%$ loss in INR!**).
  - If the rupee **weakens** to ₹88/USD $\to$ $1.10 \times 88 = \text{₹}96.80$ (**$+21\%$ gain in INR!**).
  International funds must separate currency moves from stock-picking performance!

---

# 4.2 Insurance Fundamentals: Underwriting, Claims, and Pricing

Unlike a bank earning an **interest-rate spread**, an **insurer** collects upfront **premiums** from **policyholders** and promises to pay **claims** if covered bad events happen. To stay **solvent** (able to pay every valid claim), premiums must cover expected claims, expenses, and legally mandated **reserves** (money locked aside strictly for future/unsettled claims—NOT spendable profit!). India's insurance watchdog is **IRDAI** (Insurance Regulatory and Development Authority of India), which enforces reserve safety, fair pricing, and honest claim payouts.

**Three main policy types:**
- **Endowment Policies:** Mix of savings + life cover (pays a lump sum + bonuses at maturity if you live, or death payout earlier).
- **Term Life Insurance:** Pure protection for a fixed term (big payout to **nominee** upon death; ₹0 if you survive $\to$ very affordable).
- **General (Non-Life) Insurance:** Usually annual cover for non-death risks (motor, health, home/property).

## Underwriting, Claims, Asymmetric Information, and Reinsurance

- **Underwriting:** Evaluating an applicant *on behalf of the insurer* to decide whether to insure them, set exclusions, and price the premium. *(Example: Applicant A passes standard checks right away; Applicant B triggers age/health flags and must take a medical exam first to measure mortality risk before pricing or declining.)*
- **3-Stage Claims Lifecycle:** `(1) Filing` (submitting proof/bills) → `(2) Assessment` (**claims adjusters** check validity & exclusions—where most disputes happen!) → `(3) Settlement` (payout capped by policy **limits** after subtracting the **deductible** — the first chunk the policyholder pays out of pocket).

**Two Asymmetric Information Traps (When Customers Know More Than the Insurer):**
1. **Adverse Selection (*Before* buying):** If an insurer charges everyone a flat ₹15,000 health premium with no screening, sicker people rush to buy while healthy people walk away—triggering a death spiral of rising premiums. *Fixes:* Underwriting, medical checks, risk-tiered pricing, pre-existing **exclusions**.
2. **Moral Hazard (*After* buying):** Once covered with zero out-of-pocket cost, someone drives more carelessly or skips maintenance because the insurer pays for crashes. *Fixes:* **Deductibles** (e.g., you pay the first ₹5,000 of any repair) and copays keeping skin in the game.

| Insurance Line | Key Underwriting Clues | Claim Frequency | Claim Severity (Size) |
| :--- | :--- | :--- | :--- |
| **Life Insurance** | Age, health, lifestyle, occupation | Very low (rare event) | Very high lump sum |
| **Property & Casualty (P&C)** *(auto, home)* | Vehicle/property traits, condition, location | Frequent | Usually smaller per claim |
| **Health Insurance** | Current medical profile | Moderate to frequent | Wildly variable (cheap clinic visit to huge hospitalization) |

*(ML note: Because frequency, severity, and time horizons differ sharply, one model NEVER copies-and-pastes cleanly across life, P&C, and health!)*

**Reinsurance (Insurance for Insurers):** Normal **risk pooling** relies on independent bad luck (Law of Large Numbers), which breaks when **correlated risks** (earthquakes, floods, cyclones) trigger thousands of claims at once. Primary insurers therefore **cede** (pass on) excess catastrophic risk + a slice of premiums to global **reinsurers** for 4 benefits: **(1) higher underwriting capacity**, **(2) catastrophe protection**, **(3) global solvency resilience**, and **(4) regulatory capital relief** (freeing locked reserves to write new policies).

## Actuarial Pricing & Usage-Based Insurance (UBI)

A policy's baseline price follows a clean three-part equation:

$$
\text{Premium} = \text{Expected Claims Cost} + \text{Operating Expense Loading} + \text{Profit and Reserve Margin}
$$

- **Expected Claims Cost (Pure Risk Cost):** $\text{Frequency} \times \text{Average Severity}$ (e.g., $2\%$ crash rate $\times$ ₹50,000 repair = ₹1,000).
- **Operating Expense Loading:** Admin/underwriting/IT surcharge *(insurance **loading** $\neq$ PCA factor loading!)*.
- **Profit & Reserve Margin:** Solvency cushion + investor return *(insurance **margin** $\neq$ brokerage margin!)*.

**Actuaries** built **pricing (rating) tables** using loss probability for decades—ML extends actuarial science onto richer live data rather than replacing it! Pricing faces a tightrope under **IRDAI**: price too high $\to$ lose safe customers (adverse selection); price too low $\to$ insolvency! Also, micro-pricing too finely breaks pooling solidarity and triggers fairness scrutiny.

**Usage-Based Insurance (UBI):** Instead of blunt **static demographic proxies** (charging a careful 23-year-old high auto rates just for being young), **auto telematics** (speed, harsh braking, mileage, night driving) and **health wearables** price actual behavior—creating major **privacy trade-offs** requiring strict consent.

---

# 4.3 AI, ML, and Regulatory Governance Across Both Industries

## AI in Investment Management

- **3 Core Uses:** (1) **Portfolio Optimization** (scaling MPT across huge asset sets); (2) **Signal Generation** (finding patterns in prices, **trading volumes**, and **alternative data** like news/web traffic/spending); (3) **Robo-Advisory** (giving small retail investors low-minimum automated **SIPs** [Systematic Investment Plans], automatic rebalancing, and **tax-loss harvesting** — selling losing positions to cut capital-gains taxes while buying a close substitute to stay invested).
- **Why Humans Stay Essential (Hybrid Advisory Model):** Algorithms fail on **(1) tail events** (pandemics/crises breaking past correlations), **(2) unstructured human life & panic**, and **(3) fiduciary duties** (legal duty to put clients first) + human trust!
- **Validation in Non-Stationary Markets:** Markets constantly change regimes, so strategies must pass **(1) Backtesting** (historical replay) $\to$ **(2) Out-of-Sample Testing** (untouched holdout period) $\to$ **(3) Continuous Model-Drift Monitoring** *(predictive decay—distinct from portfolio allocation drift!)*.

> [!warning] The Backtesting Overfitting Trap
> Backtesting alone proves *nothing*—tweaking rules repeatedly until past charts look amazing just **overfits historical noise** and crashes live! Independent **model risk teams** must stress-test and challenge every strategy.

## AI in Insurance & Ethical Risks

- **Underwriting:** Better **risk discrimination** (statistically separating high- vs. low-risk applicants—distinct from illegal bias), *but* clashes with **explainability**: complex **black-box** models break **decision lineage** (proving step-by-step why a rate jumped), and GenAI adds **hallucination** risk (inventing fake exclusions!).
- **Claims:** (1) **Automated Triage** (fast-tracking simple claims, routing tricky ones to adjusters); (2) **Fraud Detection**; (3) **Computer Vision** inspecting accident photos for repair estimates (boomed during COVID-19).
  - *Multi-Factor Vehicle Fraud Example:* A routine-looking rear-end claim gets flagged because *three clues appear together*: (1) brand-new policy, (2) damage shape doesn't match a rear-end hit, (3) repair garage has a shady history of inflated bills. None proves fraud alone, but ML spots the **joint multivariate pattern**—and sends it to a **human investigator**, NEVER denying it automatically!
- **Ethical Traps:** **Encoded historical bias** (learning unfair disparities through correlated proxy columns) and **wrongful claim denials** (brittle models rejecting valid emergency claims over typos or bad photo angles) $\to$ demands **Responsible AI** (fairness audits, explainability, decision lineage, human oversight).

## Institutional Accountability & Human-in-the-Loop (HITL) Rules

> [!note] Principle of Institutional AI Accountability
> A regulated financial firm is **100% legally accountable** for every AI decision or failure—**even when it bought the AI tool from a third-party vendor!**
> - **SEBI (India):** Robo-advisors fall under **Investment Advisers Regulations, 2013** (fiduciary duty & disclosures); platforms trading without per-trade client approval (**investment discretion**) fall under **PMS** rules; SEBI began responsible AI consultations (June 2025) with final rules imminent (Aug 2026).
> - **IRDAI (India):** Formed a dedicated insurance AI governance working group (June 2026).
> - **EU AI Act:** Risk-tiered transparency, explainability, and mandatory human oversight for high-stakes finance/insurance AI.

**Two Landmark Accountability Examples (High Exam Probability!):**
1. **HDFC AMC / Bank Licensing an AI Tool from TCS:** Why does SEBI blame HDFC, not TCS? Because the licensed **AMC** (Asset Management Company) holds the fiduciary duty and chose to deploy it! To protect itself, HDFC must enforce 4 vendor contract clauses: **(i) explainability & decision lineage**, **(ii) normal + stress testing**, **(iii) cybersecurity/data protection**, and **(iv) strict SLAs, regulatory-update support, and financial indemnity**.
2. **Autonomous 1-Second Insurance Claim Rejection:** Should IRDAI allow zero-human instant claim denials even from an accurate model? **NO!** Typos/missing context cause tragic false denials, models lag new legal rulings or **policy riders** (like critical-illness add-ons), and families deserve clear explanations. **Clear HITL Boundary:**
   - *Safe to automate:* Deterministic administrative **pre-validation** (invalid policy number, blank required fields, ID mismatch).
   - *Mandatory HITL:* Substantive coverage or fraud denials—especially high-value emergencies (e.g., a ₹4–5 lakh neurological/critical-illness claim) or ambiguous edge cases.

---

# 4.4 Hands-On Lab: Transparent Underwriting Risk Classifier

In `Week4_ELC_Starter.ipynb`, acting as an **Underwriting Analyst** at a multi-line insurer (auto, health, property), you build a hand-computable, rule-based **triage scorecard** from one year of historical policies (`insurance_policies.csv` + `data_dictionary.md`) before Module 6 supervised ML and Module 7 **credit scorecards**.

**Five-Step Workflow & Classic Analytical Traps:**
1. **Load & Clean (`shape`, `dtypes`, `describe`, `isna`):** Drop exact duplicate rows; normalize messy `policy_type` casing (`"Auto"`, `"AUTO"`, `"auto"` $\to$ `.str.strip().str.lower()`); remove impossible `age` outliers (e.g., keep `18 <= age <= 100`).
   > [!warning] Never Blindly Impute Missing `prior_claims_count` With `0`!
   > Missingness here can be **informative missingness**—e.g., new switchers from rival insurers with unverified history whose real claim rate is *higher* than verified zero-claim customers! Always compare the empirical claim rate of missing rows against `0`, `1`, `2+` prior claims before deciding whether to treat `"Missing/Unknown"` as its own risk bucket!
2. **Exploratory Claim-Rate Analysis:** Bin continuous features (`age_band`, `tenure_band` from `years_with_insurer`) and compute BOTH `count` and `mean` of `claim_filed` (claim frequency) so you don't get fooled by tiny-sample flukes (e.g., $2/4 = 50\%$ vs. $144/800 = 18\%$).
3. **Points-Based Score Using Claim-Rate Lift:** For features showing real **claim-rate lift** ($\text{subgroup rate} / \text{portfolio baseline rate}$, e.g., $25\% / 10\% = 2.5\times$), assign clean additive integer points (e.g., `prior_claims >= 2` $\to +3$, `== 1` or calibrated `missing` $\to +1$) so any human underwriter can add and explain the score on paper!
4. **Validate Ordered Tiers (`Low` / `Medium` / `High`):** Check TWO things at once: (1) **actual claim rates rise smoothly** (`Low < Medium < High` = monotonic separation), AND (2) the **share of applications flagged** actually fits your underwriting team's manual-review capacity!
5. **Underwriting Team Memo (150–250 words):** Specify selected rules/weights and review-volume share, report tier claim rates, list **pre-deployment checks** (**temporal/out-of-sample validation** on a *new* policy year, auditing **claim severity** [rupee payout size] not just binary frequency, and demographic bias checks), and state honest limits (no non-linear interactions, single-year tuning, strictly a **HITL triage aid**, never auto-rejection!).

---

# Quick Exam Cheat Sheet

## Plain-English Word List

| Term | Simple Meaning |
| :--- | :--- |
| **Asset Allocation vs. Security Selection** | Choosing broad pie slices (stocks/bonds/cash — drives most outcomes!) vs. picking individual stocks inside a slice. |
| **Diversification / Correlation ($\rho$) / MPT** | Combining assets with $\rho < 1$ to cut total portfolio volatility without lowering each asset's standalone risk. |
| **SAA vs. TAA / Rebalancing** | Long-term goal-anchored mix vs. short-term market-view tilts / restoring weights after **allocation drift** (calendar or band). |
| **Sharpe / Sortino / Alpha ($\alpha$)** | Return per total volatility / return per *downside* volatility only / extra return above risk-adjusted benchmark. |
| **TWR vs. MWR** | Grades **manager skill** (ignores deposit timing) vs. measures **investor's real wealth outcome** (includes cash-flow timing). |
| **Gross vs. Net Return / FX Effect** | Before vs. after fees/expenses/trading costs / INR return combines local stock return AND exchange-rate move. |
| **Underwriting / Reserves / Solvency** | Screening & pricing applicant risk / locked funds for future claims (not profit) / ability to pay all valid claims. |
| **Adverse Selection vs. Moral Hazard** | *Pre-contract* sicker buyers flocking to flat rates vs. *post-contract* careless behavior after getting insured. |
| **Deductible / Claim Frequency & Severity** | Initial out-of-pocket loss paid by policyholder / how *often* claims happen vs. how *expensive* each claim is. |
| **Reinsurance / Correlated Risk** | Insurer buying backup cover from global reinsurers to survive disasters (floods/quakes) hitting thousands at once. |
| **UBI / Telematics** | Usage-Based Insurance pricing actual driving/health behavior via sensors & wearables (raises privacy trade-offs). |
| **Backtesting / Overfitting / Model Drift** | Historical replay / memorizing past noise that fails live / live accuracy fading as market regimes shift. |
| **HITL / Decision Lineage / Hallucination** | Human-in-the-Loop sign-off / auditable step-by-step reason for an AI decision / GenAI inventing false rules. |
| **Informative Missingness / Claim-Rate Lift** | Missing values carrying real risk signal (never blindly impute 0!) / subgroup claim rate divided by portfolio baseline. |

## How to Answer Typical Subjective Exam Questions

1. **"Explain diversification (MPT), SAA vs. TAA, and why rebalancing matters."** — Define correlation ($\rho < 1$) lowering total portfolio risk (cite the ₹10 crore HNWI PSU-engineering concentration trap). Explain why top-level **asset allocation** beats security selection, contrast **SAA** (long-term disciplined) vs. **TAA** (active market-timing risk, blended tilts), and walk through **allocation drift** (60/40 drifting to 69.2/30.8) fixed by calendar or tolerance-band **rebalancing**.
2. **"Why are raw returns and CAGR misleading? Compare Sharpe, Sortino, Alpha, TWR vs. MWR, fees, and currency effects."** — Use the 27% vs. 26% CAGR and Large Cap (14%) vs. Thematic (19%) examples to insist on risk adjustment and matched benchmarks (**Nifty 50**). Contrast Sharpe (total volatility) vs. Sortino (downside only) vs. Alpha (skill above benchmark). Show the $+20\% / -10\%$ (+8% TWR vs. negative MWR) investor timing trap, compounding fee drag (net vs. gross), and the US stock $+10\%$ INR FX swing ($-1\%$ vs. $+21\%$).
3. **"Compare adverse selection vs. moral hazard, explain insurance pricing & reinsurance, and evaluate UBI telematics."** — Contrast *pre-contract* adverse selection (flat ₹15K rate spiral $\to$ fixed by underwriting & exclusions) vs. *post-contract* moral hazard (carelessness $\to$ fixed by deductibles). Write $\text{Premium} = \text{Expected Claims Cost} + \text{Expense Loading} + \text{Profit/Reserve Margin}$ and show how **reinsurance** solves correlated catastrophes and gives regulatory capital relief under **IRDAI**. Weigh UBI's fairer behavioral pricing against continuous-tracking **privacy risks**.
4. **"Explain Institutional AI Accountability and draw the exact Human-in-the-Loop (HITL) boundary in finance and insurance."** — State the principle: regulated firms remain 100% liable even for vendor AI (cite **SEBI** IA/PMS rules, **IRDAI** 2026 group, **EU AI Act**). Walk through **HDFC AMC vs. TCS** (4 vendor clauses: lineage, stress testing, cybersecurity, SLAs/indemnity) and the **1-Second Claim Rejection** case (automate only deterministic administrative pre-validation; enforce mandatory HITL for substantive/high-value ₹4–5L denials due to typos, updated riders, and explainability; cite the 3-clue vehicle fraud example).
5. **"In the Week 4 underwriting lab, why must you check missingness empirically, and how do you validate a points-based triage score?"** — Explain **informative missingness** in `prior_claims_count` (compare missing-row claim rate against `0, 1, 2+` instead of blindly imputing `0`), clean duplicates/casing/ages, inspect `count` alongside `mean` (avoid small-sample noise), and assign additive points via **claim-rate lift**. Validate tiers (`Low < Medium < High`) for **monotonic separation** AND **manual-review capacity**, and demand next-year **temporal validation**, **claim severity** checks, and bias audits before deployment.
