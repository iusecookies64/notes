> [!info] Lean Exam Briefing
> **The Big Picture:** Week 10 moves beyond static bank loans to credit risk that moves with the market, switches sides, and hits your P&L daily—covering OTC counterparty exposure (**10.1**), forward-looking IFRS 9 loan-loss provisioning (**10.2**), market-priced CVA and market-risk integration (**10.3**), and why ML surrogates silently break under systemic stress (**10.4**).
> **Read Time:** ~7 min | **Full Deep-Dive:** [Open Original Note](<../../Trimester 4/Financial Risk Analytics/Week 10 - Credit Risk Modelling - Counterparty Credit Risk.md>)

# The Big Picture: What This Week Is Really About

Think about how comfortable credit risk felt back in Week 9. You lent a company \$10 million, watched its credit rating, and knew two comforting facts: your exposure was roughly \$10 million from day one, and only the borrower could default on you. Week 10 blows both assumptions up. The moment a bank steps into **over-the-counter (OTC) derivatives**—privately negotiated swaps, forwards, and options with no exchange standing in the middle—credit exposure starts moving with market prices, flips direction depending on who is currently winning the bet, and can swing violently long before anyone actually goes bankrupt.

The entire week follows one clean, connected story arc across four acts. First (**10.1**), you learn how to measure and legally shrink that slippery derivative exposure. Next (**10.2**), you pause and look back at the regular loan book to fix a post-2008 accounting blind spot using **IFRS 9 Expected Credit Loss (ECL)**—moving from backward-looking reserves to forward-looking, scenario-weighted forecasts. Then (**10.3**), you carry that expected-loss mindset right back onto the derivatives trading desk as **Credit Value Adjustment (CVA)**, pricing counterparty default risk directly into daily fair value, hedging it with CDS, and capitalising it under market risk rules. Finally (**10.4**), you watch what happens when a bank tries to speed up CVA stress testing with machine learning surrogates—only to discover a silent, dangerous extrapolation trap when a real crisis arrives.

---

# 10.1 Counterparty Credit Risk Fundamentals & Exposure Measurement

## Why Derivatives Break Traditional Loan Intuition

Suppose a bank signs two uncollateralised 5-year deals with the same client: a \$10 million corporate loan and a \$10 million notional **interest rate swap (IRS)**. On the loan, cash leaves the door on day one, so exposure sits steadily near \$10 million and only the lender can lose. On the swap, the **notional principal** is just a scaling factor—no principal is ever lent—so initial **mark-to-market (MtM) value** $V$ is zero.

As market rates wiggle over five years, the swap changes hats. When $V > 0$ (**in the money**), the swap is an asset; if the counterparty defaults today, the bank must pay $V$ in **replacement cost** to re-open the trade with a healthy dealer. When $V < 0$ (**out of the money**), the swap is a liability; if the counterparty collapses, its court-appointed liquidator (**estate**) still collects every dollar the bank owes, so the bank's credit loss is strictly zero—never negative! Credit risk is now **two-sided (bilateral)** and market-driven:

$$
\text{Derivative Credit Exposure} = \max(V, 0)
$$

In plain English: *you only lose if the contract is currently worth money to you; if you owe them money, bankruptcy does not let you off the hook.* That is why **notional principal is not credit exposure**—it dramatically overstates derivative risk. Depending on payoff shape, a dealer's positions fall into three exposure buckets: **short options** are always a liability once the upfront premium arrives (**zero CCR**); **long options** are always an asset (**one-sided CCR**); and **swaps and FX forwards** cross zero back and forth (**two-sided / bilateral CCR**), demanding continuous bilateral modelling.

## Shrinking Risk: Netting and Collateralisation

Once you deal heavily with one counterparty, a nasty legal trap appears: **cherry-picking**. Imagine holding two swaps with the same firm—one worth +\$10 million to you and another worth −\$10 million. Without a legal shield, a bankruptcy liquidator can demand full payment on the −\$10 million swap you owe while defaulting on the +\$10 million swap owed to you.

Enter the **ISDA Master Agreement** with enforceable **close-out netting**. It legally bundles all covered trades into one **netting set** so winners and losers cancel out *before* flooring at zero:

$$
\text{Exposure}_{\text{netting}} = \max\!\left(\sum_i V_i,\, 0\right) \;\le\; \sum_i \max(V_i, 0) = \text{Exposure}_{\text{no netting}}
$$

In plain English: *netting turns a "portfolio of options" into a single "option on a portfolio," which can never be larger.* In the source's three-swap example (+\$24M, −\$17M, +\$8M), netting slashes immediate exposure from \$32M down to \$15M—roughly a **53% cut**. Standard banks run netting at end of day, while fast-moving desks (like FX) recompute **intraday** every 30–60 minutes to police credit limits.

To shrink whatever net exposure remains, counterparties attach a **Credit Support Annex (CSA)** for **collateralisation** (often called *margining*—pledged security deposits, distinct from profit margin or loan interest margin). Portfolios are repriced daily, and any net exposure above an agreed unsecured **threshold** must be backed by liquid cash or government bonds (posting \$5M of collateral cuts a \$15M net exposure to \$10M unsecured).

## Measuring Today's Loss vs. Tomorrow's Surprise

A snapshot of today's replacement loss—**Current Exposure (CE)** = $\max(V, 0)$—misses how wildly a multi-year trade can swing tomorrow. That forward-looking cushion is **Potential Future Exposure (PFE)**. To bring off-balance-sheet derivatives into capital ratios, the **1988 BIS Accord** created a simple **Add-On Approach** converting each trade into a loan-equivalent **Credit Equivalent Amount (CEA)**:

$$
\text{CEA} = \max(V, 0) + a \times L
$$

In plain English: *take what you'd lose if they defaulted today, then add a regulatory volatility buffer ($a$ times notional $L$) for how bad it could get later.* The add-on factor $a$ climbs with **remaining maturity** and **asset volatility**—lowest for interest rates (0.0%–1.5%), higher for FX/gold (1.0%–7.5%) and equities (6.0%–10.0%), and highest for other commodities (10.0%–15.0%). Notice that even when $V < 0$ (zero CE), CEA stays positive whenever $a > 0$ because future rates could flip the trade positive. Multiplying CEA by the counterparty's risk weight gives **Risk-Weighted Assets (RWA)**, and applying the capital ratio (8% standard Basel, or higher Basel III buffers like 11.5%) gives required capital. In the worked IRS example, a \$100M swap with \$2.0M MtM gets a \$0.5M add-on (CEA = \$2.5M), turning into \$1.25M RWA (\$100,000 capital) for a corporate (50% weight) versus just \$0.5M RWA for an OECD bank (20% weight).

With enforceable netting, regulators also discount the gross add-ons using the **Net Replacement Ratio (NRR)**—net CE divided by gross CE—via the multiplier $(0.4 + 0.6 \times \text{NRR})$. Why keep a 0.4 floor instead of going to zero when NRR = 0? Because today's offsetting positions can break apart tomorrow as correlations shift or short trades expire. So regulatory netting caps add-on relief at **60%**; in the three-trade worked example, CEA drops from \$235M to \$143.32M (~39% reduction).

| Exposure Approach | How It Works | Key Metric / Feature | Main Strength or Blind Spot |
| :--- | :--- | :--- | :--- |
| **Static BIS Add-On** | $\text{CE} + a \times L$ (scaled by NRR if netted) | Fixed matrix by maturity & asset class | Simple, fast; ignores correlations, initial moneyness & CSA rules |
| **Monte Carlo Dynamic PFE** | Simulates joint market paths & revalues netting sets under ISDA/CSA | **EE** (mean positive exposure for CVA) & **Peak Exposure** (often 97.5th percentile for limits) | Captures product dynamics & CSAs; computationally heavy (~45 min) |

Dynamic profiles come from a tug-of-war between **diffusion** (uncertainty expanding roughly like $\sqrt{t}$) and **amortisation** (fewer cash flows left as maturity nears). **Interest rate swaps** show a **hump-shaped** profile—rising early from diffusion, then fading toward zero because no principal is exchanged at the end. **Currency swaps**, however, exchange full notional principals at final maturity, so cumulative FX diffusion dominates amortisation and exposure climbs steadily upward.

To beat Monte Carlo's ~45-minute bottlenecks across thousands of counterparties, desks increasingly plug in **AI/ML**: neural network surrogates predicting profiles in milliseconds (~98% in-domain accuracy—which we will stress-test in **10.4**), gradient boosting for granular PFE, NLP parsing ISDA/CSA legal clauses, anomaly detection and clustering for intraday monitoring, reinforcement learning optimising collateral posting against funding costs, and live dashboards.

---

# 10.2 Expected Credit Loss (ECL) Framework Under IFRS 9

## From "Wait Until It Hurts" to Forward-Looking Provisions

While derivatives needed dynamic market models, the **2008 global financial crisis** revealed a glaring accounting flaw on traditional **loan books**. Under the older **IAS 39 incurred-loss model** (and post-facto **NPA** rules booking 15%–25% only after 90 days past due), banks were literally barred from booking a **loan loss provision** (a non-cash P&L expense that builds a balance-sheet reserve) until default was already obvious. The result? Artificially rosy profits during booms followed by brutal provision spikes in recessions.

**IFRS 9** flipped the rule to day-one, forward-looking **Expected Credit Loss (ECL)**: the probability-weighted cash shortfall discounted at the loan's fixed **original effective interest rate ($r_{\text{EIR}}$)**:

$$
\text{ECL} = \sum_{t=1}^{H} \frac{\text{PD}_t \times \text{LGD}_t \times \text{EAD}_t}{(1 + r_{\text{EIR}})^t}
$$

In plain English: *for each future period $t$, multiply the chance of defaulting ($\text{PD}_t$, conditional on surviving so far), how severe the loss is after collateral ($\text{LGD}_t$), and what balance is exposed ($\text{EAD}_t$, including expected drawdowns on undrawn limits), then discount it back using the loan's original interest rate.*

## The Three-Stage Model and the Infamous "Cliff Effect"

Booking full lifetime losses on a brand-new healthy loan would crush day-one earnings before you ever collected multi-year interest. So IFRS 9 sorts loans into three buckets based on credit deterioration since origination:

| IFRS 9 Stage | Credit Status & Trigger | ECL Horizon ($H$) | Interest Revenue Basis |
| :--- | :--- | :--- | :--- |
| **Stage 1** | **Performing:** No Significant Increase in Credit Risk (SICR) | **12-Month ECL** (defaults in next 12 mo.) | Gross carrying amount |
| **Stage 2** | **Underperforming (SICR):** Rating drop, covenant stress, or sector downturn—*even with zero missed payments* | **Lifetime ECL** (full remaining maturity) | Gross carrying amount |
| **Stage 3** | **Credit-Impaired (Defaulted):** ≥90 days past due, restructuring, or NPA (lifetime PD = 100%) | **Lifetime ECL** | **Net carrying amount** (gross minus allowance) |

Notice why Stage 3 switches interest recognition to the **net** balance: booking 10% interest on a ₹100 lakh defaulted loan that already has a ₹60 lakh allowance would invent phantom interest revenue. Only the recoverable ₹40 lakh net balance earns interest.

> [!warning] The Cliff Effect
> Crossing from Stage 1 to Stage 2 upon **SICR** jumps the horizon straight from **12-month** to **Lifetime ECL**—even without a single missed payment. In the source's 3-year \$100 loan example, provisions jump nearly **$3.74\times$** (\$0.0550 to \$0.2056) purely from stage migration. Combine Stage 2 migration with a macro shock (unemployment jumping to 8%, GDP falling to 0.5%) in the corporate loan example, and provisions explode by **445%** (\$0.571 to \$3.11) despite spotless payment history!

Real-world filings confirm this dramatic jump. In **Bajaj Finance Limited's Annual Report**, the **ECL coverage ratio** (allowance ÷ gross loans) leaps from **0.89%** in Stage 1 (~97% of the book) to **~33%** in Stage 2 and **53%** in Stage 3. Making this work operationally brings three big modelling headaches: calibrating scientific **SICR thresholds**, estimating multi-year lifetime $\text{PD}_t/\text{LGD}_t/\text{EAD}_t$ curves across economic cycles, and guessing the **behavioural lifetime** of **perpetual revolving facilities** (like credit cards or working-capital lines with no fixed maturity).

## Forward-Looking Scenarios: IFRS 9.5.5.17

Under **IFRS 9.5.5.17**, every bank's ECL must satisfy three statutory rules simultaneously: (1) use an **unbiased, probability-weighted** average across multiple scenarios (never one "most likely" forecast—because credit loss is convex and asymmetric, **Jensen's inequality** means the average of bad/base/good losses exceeds the loss under the average economy), (2) reflect the time value of money at the **fixed original EIR** (preventing market rate swings from distorting credit reserves on fixed-rate loans), and (3) incorporate **reasonable and supportable** forward-looking macro data aligned with **ICAAP** and enterprise stress testing.

In practice, banks run quarterly **AI/ML IFRS 9 pipelines**: XGBoost/gradient-boosted SICR classifiers, **survival analysis / Cox proportional hazard** models for macro-conditioned $\text{PD}_t$ curves, non-linear macro-to-credit scenario ensembles, **NLP early-warning pipelines** scanning filings and *hawkish* central bank statements for cues like covenant waivers, and strict explainability overlays for auditors and risk committees.

---

# 10.3 Credit Value Adjustment (CVA) and Integration with Market Risk

Once you grasp IFRS 9 on the **banking book** (loans held to maturity), **Credit Value Adjustment (CVA)** carries that exact expected-loss logic onto the **trading book** (derivatives marked to market daily). Textbook models price a **clean (default-free) fair value** $f_0$. CVA subtracts the market price of counterparty default risk as a dynamic valuation **haircut** (here a downward price adjustment, distinct from collateral haircuts) for bilaterally cleared, uncollateralised, or partially collateralised OTC deals:

$$
\text{CVA} = \sum_{i=1}^{N} (1 - R)\, q_i\, v_i \qquad \text{and} \qquad f_0^* = f_0 - \text{CVA}
$$

In plain English: *slice time into buckets up to maturity, multiply loss severity ($1 - R$, where $R$ is recovery rate) by the default probability in that bucket ($q_i$) and the present value of expected net exposure ($v_i$), then subtract the total from the clean price.* Because CVA flows straight into daily MtM books, **rising CVA creates an immediate trading P&L loss**, and falling CVA creates a gain.

## Risk-Neutral Default Probabilities & Exposure Inputs

Here is a classic exam distinction: Week 9 ratings and IFRS 9 use *historical (real-world)* PDs, whereas CVA **must use risk-neutral default probabilities ($q_i$)** extracted from traded bond or **CDS** credit spreads $s_i$ (in basis points, where 1 bp = 0.0001). Why? Because investors demand a **credit risk premium** for systemic default clustering. Risk-neutral $q_i$ bake that market risk aversion in so CVA matches real-world CDS hedge costs with no arbitrage. Using the **credit triangle**, the implied constant **hazard rate** is $\lambda_i = s_i / (1 - R)$, driving exponential survival $S(t_i) = e^{-\lambda_i t_i}$. For instance, a 150 bps spread with 40% recovery implies $\lambda = 2.5\%$/yr, a 92.77% chance of surviving 3 years, and a 7.23% cumulative PD.

On the exposure side, $v_i$ comes from Monte Carlo simulation inside the netting set—explicitly adding a **cure period** (the legal/operational lag between a missed margin call and closing out trades while markets keep moving). For a standalone forward, $\max(V_t, 0)$ mirrors a call option payoff and has a clean analytical formula. In the **gold forward example**, a \$5.77/oz CVA trims the clean \$90.48/oz value down to \$84.71/oz—a **6.4% haircut**.

> [!note] Two Myths About CVA
> First, **AAA counterparties do not have negligible CVA**—huge, long-dated uncollateralised exposures still multiply into real dollar charges. Second, **recovery rates are not fixed at 50%**—$R$ varies by jurisdiction, debt seniority, and collateral, moving *both* $(1 - R)$ and the implied hazard rate $\lambda_i = s_i / (1 - R)$.

## Incremental CVA, Greeks, and Basel III CVA VaR

When an existing client asks for a fresh quote, dealers never price standalone CVA—they price **incremental CVA** ($\text{CVA}_{\text{with new}} - \text{CVA}_{\text{existing}}$) inside the same ISDA netting set. In the FX forward example, a trade **positively correlated** with existing exposure swells the netting set, creating positive incremental CVA and a **wider bid-ask spread**. An **offsetting (negatively correlated)** trade cancels existing exposure, yielding **negative incremental CVA** and letting the dealer quote a **tighter, more competitive spread**.

Because CVA moves with both counterparty credit spreads ($q_i$) and underlying markets ($v_i$), a dedicated **CVA desk** manages it like a complex hybrid option using **Greeks**: **CVA Delta ($\Delta_{\text{CVA}}$)** for a +1 bp parallel spread shift, and **CVA Gamma ($\Gamma_{\text{CVA}}$)** for spread convexity. Since widening spreads raise CVA and hurt P&L, the desk is **short credit risk**—so it buys single-name or index **CDS protection** and rebalances continuously.

That explains why **Basel III** built **CVA VaR** right into **trading-book market risk capital**. During 2008, most derivative credit losses came not from outright defaults, but from brutal **MtM CVA P&L swings** as credit spreads exploded. CVA VaR is a **10-day, 99% Value at Risk** capturing potential CVA losses driven *specifically by credit spread movements* via $\Delta_{\text{CVA}}$ and $\Gamma_{\text{CVA}}$ (excluding the underlying rate/FX moves driving $v_i$). With $\Delta_{\text{CVA}} = \$200{,}000/\text{bp}$ and a 100 bp shock, first-order CVA VaR hits \$20 million.

## Wrong-Way Risk (WWR) and Debit Value Adjustment (DVA)

Multiplying $q_i \times v_i$ quietly assumes exposure and default are independent. **Wrong-Way Risk (WWR)** happens when that breaks down—exposure and default probability move *together* (classic example: buying CDS protection from a dealer whose own solvency melts down right when credit spreads blow out). Because crisis correlations are hard to estimate, Basel scales independent CVA by an **alpha ($\alpha$) multiplier**: **$\alpha = 1.4$** by default (40% uplift), or an internally estimated $\alpha$ subject to a strict **$\alpha = 1.2$ floor** with regulatory approval (turning a \$2.0M baseline CVA into \$2.8M vs. \$2.4M—a \$400k capital saving).

Finally, fairness works both ways. **Debit Value Adjustment (DVA)** is the mirror image of CVA—the counterparty's expected loss from the **dealer's own default**, computed on negative exposures ($V_t < 0$) using the dealer's own spreads. Because it represents liabilities the dealer wouldn't pay in bankruptcy, DVA is **added back** to book value ($f_{\text{no default}} - \text{CVA} + \text{DVA}$). Cue the famous counterintuitive twist: **when a dealer's own credit worsens, DVA rises and reported book value goes up**—preserving bilateral symmetry (Party A's CVA equals Party B's DVA).

Putting it all together, modern desks replace hours-long batch runs with a unified **intraday CVA pipeline** powered by ML/DL surrogates, peer-based **proxy hazard rates** (for firms without liquid CDS), **Adjoint Algorithmic Differentiation (AAD)** for fast vector sensitivities, clustering to catch hidden WWR, generative scenarios, and anomaly checks:

```mermaid
flowchart LR
    A["Client Quote Request"] --> B["ML Surrogate Incremental CVA (ms)"]
    B --> C["Bid-Ask Quote & Trade Execution"]
    C --> D["Update Netting Exposure & CVA Delta"]
    D --> E["Dynamic CDS Hedge Execution"]
    E --> F["CVA VaR Update & MC Governance Check"]
```

---

# 10.4 Experiential Learning Lab: CVA Surrogate Modelling Under Systemic Stress

All those millisecond ML surrogates sound wonderful—until a real crisis hits. The Week 10 lab (`Lab_CVA_SurrogateModelling.ipynb`) tests what happens when you train supervised models to mimic a slow Monte Carlo **CVA/XVA** engine (*XVA* covers the whole family of valuation adjustments like CVA and DVA) and deploy them across **40,000 unlabelled systemic stress scenarios**.

## Calm Calibration & The Surrogate Showdown

The training dataset (`cva_model_calibration_set.csv`) holds **5,000 labelled rows** spanning 10 features across four categories—portfolio/counterparty (notional, trade count, maturity, rating rank), mitigants (netting %, collateral %), market/macro (spread index, equity vol, base rate), and a regime indicator (`systemic_stress_flag`). Notice two crucial quirks: the target `monte_carlo_engine_cva` is **heavily right-skewed** (median 1,540 vs. mean 3,340, max 107,268), and **`systemic_stress_flag` equals 0.0 in every single training row**.

Three models compete on a 75/25 split (with `StandardScaler` required before the neural network because features span ten orders of magnitude):

| Surrogate Model | Test $R^2$ | Test MAE | Test RMSE | Key Takeaway |
| :--- | :---: | :---: | :---: | :--- |
| **Random Forest** (400 trees) | **0.945** | 592.7 | **1,473.1** | Best overall fit and tail-sensitive accuracy in calm markets |
| **Neural Network (MLP)** `(64, 32)` | 0.907 | 556.3 | 1,914.5 | Solid runner-up; needs `StandardScaler` to converge |
| **XGBoost** (700 trees) | 0.890 | **461.1** | 2,082.3 | Tightest typical error (MAE) yet worst extreme-tail misses (RMSE/$R^2$) |

Why can XGBoost win **MAE** while finishing last on **RMSE and $R^2$**? Because on a heavily right-skewed target, squared-error metrics punish rare, huge tail misses far more severely than $L_1$ absolute error.

## The Silent Catastrophe: Extrapolation Failure Under Stress

On the calm test set, Random Forest hugs the 45° line beautifully. Then we point it at the **40,000 systemic stress scenarios** (`cva_stress_test_scenarios.csv`). The predicted mean CVA creeps up from 3,352 to just **4,107 (+22.5%)**, with $p_{95} = 14{,}300$ and $p_{99} = 31{,}779$. Wait—shouldn't doubling credit spreads *and* spiking volatility blow CVA far higher than 22.5%?

A simple feature-range audit exposes the hidden **model risk**:

| Stress Risk Factor | Training Range (`X_train`) | Stress Grid Range | Outside Training Range |
| :--- | :---: | :---: | :---: |
| `credit_spread_index_bps` | 50.0 – 156.0 | 64.3 – 285.0 | **81.3%** |
| `equity_vol_index_pct` | 8.0 – 31.5 | 8.0 – 74.5 | **71.0%** |

> [!warning] Why Tree Ensembles Fail Silently in Crises
> Axis-aligned decision trees (Random Forest and XGBoost) output **piecewise-constant leaf averages**. Whenever an input blows past the outermost training split (like spreads hitting 285 bps when training stopped at 156 bps), the prediction simply **flattens at the boundary leaf**—throwing zero software errors while **systematically underestimating extreme tail CVA**.

That is the real governance lesson of the lab. Analytical formulas (like the gold forward) check whether your Monte Carlo engine implemented its math correctly *in-domain*, but **in-domain $R^2$ cannot detect out-of-distribution (OOD) extrapolation failure**. Production remediation demands two layers: (1) enrich training sets with historical and synthetic crisis regimes so stressed inputs become *interpolations*, and (2) wire runtime **OOD detectors** that route out-of-hull scenarios straight back to the exact Monte Carlo engine—backed by model risk committee audits of domain boundaries, tail subsamples, and drift monitoring.

With Week 10 covering how banks price, hedge, and provision credit risk kept *on* the balance sheet, **Week 11 (Securitisation of Loan Portfolios)** flips the page to transferring credit risk *off* the balance sheet altogether.

---

# Exam Cheat Sheet: Key Points to Write

## Key Terms & Plain-English Meanings

| Term / Acronym | Plain-English Meaning |
| :--- | :--- |
| **CCR (Counterparty Credit Risk)** | Bilateral, market-driven risk that a derivative counterparty defaults before settlement; loss is $\max(V, 0)$. |
| **Cherry-Picking** | Without netting, a bankrupt estate enforces swaps you owe while defaulting on swaps owed to you. |
| **ISDA Master & CSA** | ISDA enforces **close-out netting** (single net sum); CSA adds daily **collateral/margin** above a threshold. |
| **CE, PFE & CEA** | CE = today's $\max(V, 0)$; PFE = future upside risk; CEA = $\text{CE} + a \times L$ (loan-equivalent for RWA). |
| **NRR (Net Replacement Ratio)** | Net CE ÷ gross CE; scales gross add-ons via $(0.4 + 0.6 \times \text{NRR})$ (60% max relief, 40% floor). |
| **EE & Peak Exposure** | Monte Carlo mean positive exposure (feeds CVA) vs. upper tail quantile (97.5th pct., feeds limits). |
| **ECL & SICR (IFRS 9)** | Forward-looking discounted expected loan loss; SICR shifts Stage 1 (12-mo.) → Stage 2 (lifetime) with no missed payment. |
| **Cliff Effect** | Sudden jump in provisions on Stage 1 → Stage 2 migration (e.g., ~$3.74\times$ or +445% under shock). |
| **CVA & DVA** | CVA = haircut for counterparty default ($f_0 - \text{CVA}$); DVA = mirror add-back for dealer's own default ($+\text{DVA}$). |
| **Risk-Neutral PD ($q_i$)** | Market-implied default probability from credit spreads ($\lambda = s/(1-R)$); embeds credit risk premium. |
| **Cure Period** | Lag between missed CSA margin call and trade close-out while market prices keep moving uncollateralised. |
| **Incremental CVA** | Change in *netting-set* CVA from adding a new trade; drives wider vs. tighter bid-ask quotes. |
| **CVA VaR** | Basel III 10-day, 99% VaR on *credit spread* MtM swings using $\Delta_{\text{CVA}}$ and $\Gamma_{\text{CVA}}$. |
| **Wrong-Way Risk (WWR)** | Positive link between exposure and default probability; Basel $\alpha$ multiplier = 1.4 default, 1.2 internal floor. |
| **Extrapolation Failure (XVA)** | Tree surrogates flatten at boundary leaves on unseen crisis inputs, silently understating tail CVA. |

## If Asked in the Exam

1. **"Contrast traditional loan credit risk with derivative CCR, and explain how banks mitigate CCR."** Hit one-directional fixed principal vs. bilateral stochastic $\max(V, 0)$, mention zero/one-sided/two-sided categories (short options / long options / swaps & forwards), bankruptcy cherry-picking, ISDA close-out netting ("option on a portfolio"), CSA collateral thresholds, and NRR's 40% add-on floor.
2. **"Compare IAS 39 with IFRS 9 and explain the three-stage model, cliff effect, and scenario weighting."** Contrast incurred loss / 90-day NPA vs. day-one discounted ECL at *fixed original EIR*; build the Stage 1/2/3 table (gross vs. net interest in Stage 3); explain SICR triggers without missed payments driving the cliff effect (cite Bajaj Finance coverage jump or 3.74×/445% examples); anchor **IFRS 9.5.5.17** and Jensen's inequality against single point forecasts.
3. **"Define CVA, justify risk-neutral PDs, and connect CVA to market risk."** Give $\text{CVA} = \sum (1-R) q_i v_i$ and $f_0^* = f_0 - \text{CVA}$; distinguish historical vs. risk-neutral $q_i$ (credit risk premium, no-arbitrage CDS hedging); explain incremental CVA on correlated vs. offsetting trades; define $\Delta_{\text{CVA}}, \Gamma_{\text{CVA}}$, dynamic CDS hedging, and Basel III 10-day, 99% CVA VaR (spread risk only, born from 2008 MtM losses).
4. **"Explain Wrong-Way Risk (WWR) and Debit Value Adjustment (DVA)."** Show how WWR breaks $\operatorname{Cov}(\text{Exposure}, \text{Default}) = 0$, give the CDS-dealer example, quote $\alpha = 1.4$ (no model) vs. $\alpha = 1.2$ (floor), and explain $f_0 - \text{CVA} + \text{DVA}$ including the counterintuitive gain when the dealer's own spreads widen.
5. **"Evaluate ML surrogates for CVA stress testing and diagnose their key risk."** Contrast RF (best $R^2$/RMSE) vs. XGBoost (best MAE, worst RMSE due to right-skewed tail errors) vs. MLP (`StandardScaler`); cite the stress audit (81.3% spreads, 71.0% vols out-of-range, `systemic_stress_flag` always 0); explain piecewise-constant leaf flattening and propose crisis training enrichment + runtime OOD fallback to exact Monte Carlo.

## Common Traps to Avoid

- **Equating notional principal with credit exposure:** Credit exposure is $\max(V, 0)$ (usually a small fraction of notional); negative MtM gives **zero** credit loss, never a windfall gain.
- **Using historical PDs for CVA (or updating EIR in IFRS 9):** CVA requires **risk-neutral** spread-implied $q_i$ to match hedge costs; IFRS 9 keeps the **original EIR** fixed to isolate credit risk from rate movements.
- **Assuming AAA counterparties have zero CVA or fixed 50% recovery:** Huge long-dated uncollateralised exposures still generate material CVA, and $R$ shifts both $(1-R)$ and $\lambda_i = s_i/(1-R)$.
- **Trusting high in-domain $R^2$ in a stress test:** A tree surrogate scoring $R^2 = 0.945$ in calm markets still silently underestimates crisis CVA when inputs pass its training ceiling—always run an OOD support audit!
