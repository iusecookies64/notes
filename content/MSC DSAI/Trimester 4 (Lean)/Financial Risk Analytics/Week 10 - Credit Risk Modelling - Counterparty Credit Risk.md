> [!info] Beginner-Friendly Lean Notes
> **What This Week Answers:** When banks trade private financial contracts (derivatives) whose values swing daily—or set aside early safety reserves for loans under modern accounting rules—how do they measure, price, hedge, and stress-test the risk that the other party fails to pay?
> **Read Time:** ~9–10 min | **Full Detailed Notes:** [Open Original Note](<../../Trimester 4/Financial Risk Analytics/Week 10 - Credit Risk Modelling - Counterparty Credit Risk.md>)
> *(Currency key: **₹** = Indian Rupees; 1 lakh = 100,000; 1 crore = 100 lakh = 10 million; **USD** = US Dollars.)*

# The Big Picture: From One-Way Loans to Two-Way Moving Targets

In Week 9, a corporate loan was **one-way and steady**: the bank hands over USD 10M on Day 1, and only the borrower can fail to pay. **Week 10 shifts to two major upgrades in modern banking:**

1. **Derivatives (Sections 10.1, 10.3, 10.4):** In private **OTC** (**over-the-counter** — negotiated directly between two parties rather than on a public exchange) **derivatives** (contracts whose payoff depends on future interest rates, currencies, stocks, or gold), *no cash principal is lent on Day 1*. Instead, the contract's market value swings above and below zero—meaning **credit risk is uncertain and two-sided** (either party can end up owing the other!).
2. **Forward-Looking Loan Reserves (Section 10.2):** After the 2008 financial crisis, accountants replaced slow backward-looking loan-loss rules with **IFRS 9 ECL** (setting aside reserves on Day 1 based on future economic forecasts).

```mermaid
flowchart LR
    A["10.1 CCR Exposure (Netting, CSA, CEA & PFE)"] --> B["10.2 IFRS 9 ECL (3 Stages & Cliff Effect)"]
    B --> C["10.3 CVA Pricing, Hedging, WWR & DVA"]
    C --> D["10.4 CVA ML Surrogates (Extrapolation Trap!)"]
```

---

# 10.1 Counterparty Credit Risk (CCR) & Measuring Exposure

## Why Derivative Risk Is Totally Different from Loan Risk

Compare a **USD 10M corporate loan** with a **USD 10M notional interest rate swap (IRS)** (a private deal swapping fixed vs. floating interest payments calculated on a reference size—the **notional principal**—that is *never actually lent or handed over*):

- **Loan:** Exposure stays near USD 10M for all 5 years; only the bank faces default risk.
- **Swap:** Starts at **mark-to-market (MtM) value $V = 0$** (current replacement value). As interest rates move:
  - If **$V > 0$** (**in the money** — an asset to the bank, say $+ \text{USD }1.2\text{M}$): if the counterparty goes bankrupt, the bank loses **USD 1.2M** in **replacement cost** to re-book the deal with someone else.
  - If **$V < 0$** (**out of the money** — a liability, say $-\text{USD }1.2\text{M}$): the bank does *not* get a windfall! The bankrupt firm's court **liquidator (estate)** still collects the full USD 1.2M owed by the bank, so the bank's credit loss is strictly **$0$**, while the counterparty faces credit risk to the bank!

So derivative credit exposure is always **$\max(V, 0)$**, and **CCR** (**Counterparty Credit Risk**) is the bilateral, market-driven risk that the other party defaults before final settlement.

> [!warning] Never Confuse Notional Principal with Credit Exposure!
> On a USD 100M interest rate swap, USD 100M is just a scaling number—not lent cash! Actual credit exposure is $\max(V, 0)$, usually a small fraction of notional.

**Three Structural Derivative Exposure Types (from the dealer's side):**
1. **Always a Liability ($V \le 0$, Zero CCR):** **Short options** (you sold an option, already collected the upfront **premium**, and the buyer owes you nothing more).
2. **Always an Asset ($V \ge 0$, One-Sided CCR):** **Long options** (you bought the right—not obligation—to trade at strike $K$; only the seller can default).
3. **Two-Sided (Bilateral CCR):** **Forwards** (binding deal to buy [**long**] or sell [**short**] at preset price $K$, e.g., a stock forward at ₹1,200 where finishing at ₹1,600 exposes the buyer to the seller, while ₹800 flips exposure to the seller!) and **Interest Rate Swaps** (e.g., on ₹1,000 cr notional, $5\%$ fixed vs. floating: at $7\%$ floating Party B owes ₹20 cr/yr; at $4\%$ floating Party A owes ₹10 cr/yr).

## Shrinking Risk: ISDA Netting & CSA Collateral

Without a master contract, if a defaulting client has two swaps with you worth $+\text{USD }10\text{M}$ and $-\text{USD }10\text{M}$, a bankruptcy liquidator can **cherry-pick**—forcing you to pay the USD 10M you owe while defaulting on the USD 10M they owe you!

1. **ISDA Master Agreement (Close-Out Netting):** Bundles all trades with one client into one **netting set**—on default, wins and losses are added *first* before flooring at zero:
   $$
   \text{Without Netting (Gross)} = \sum_i \max(V_i, 0) \quad \ge \quad \text{With Netting (Net)} = \max\!\left(\sum_i V_i,\; 0\right)
   $$
   *(Think of it as a portfolio of options vs. one cheaper option on the whole portfolio!)*
   - *3-Swap Example:* Values $+\text{USD }24\text{M}$, $-\text{USD }17\text{M}$, $+\text{USD }8\text{M}$. **No netting:** $24 + 0 + 8 = \mathbf{\text{USD }32\text{M}}$. **With netting:** $\max(24 - 17 + 8, 0) = \mathbf{\text{USD }15\text{M}}$ (a **$53\%$** cut!). Fast desks (like FX) recompute net exposure every 30–60 min (**intraday**) so clients don't breach **credit limits**.
2. **CSA (Credit Support Annex — Collateral / Margining):** Reprices the netting set daily; whenever net exposure rises above an agreed **threshold**, the losing side posts cash or government bonds (**collateral** / **margin** — *note: here "margin" means security deposit, NOT profit margin!*). Posting USD 5M collateral cuts that USD 15M net exposure down to USD 10M.

## Measuring Current + Future Exposure: CE, PFE & BIS Add-Ons

Even if $V < 0$ today ($\text{Current Exposure, } \text{CE} = \max(V, 0) = 0$), future price moves can push $V$ positive! So regulators add **PFE** (**Potential Future Exposure** — how high positive MtM could climb later). Under the **1988 BIS Add-On Approach**, off-balance-sheet derivatives convert to a loan-like **CEA** (**Credit Equivalent Amount**):

$$
\text{CEA} = \max(V, 0) + a \times L, \qquad \text{RWA} = \text{CEA} \times \text{Risk Weight}, \qquad \text{Capital} = \text{RWA} \times \text{Capital Ratio}
$$

where $L$ is notional and add-on factor $a$ rises with **remaining maturity** and **asset volatility**:

| Remaining Maturity | Interest Rate | FX & Gold | Equity | Other Commodities |
| :--- | :---: | :---: | :---: | :---: |
| **Under 1 year** | $0.0\%$ | $1.0\%$ | $6.0\%$ | $10.0\%$ |
| **1 to 5 years** | $0.5\%$ | $5.0\%$ | $8.0\%$ | $12.0\%$ |
| **Over 5 years** | $1.5\%$ | $7.5\%$ | $10.0\%$ | $15.0\%$ |

- *Single-Swap Example:* USD 100M notional, 4-yr IRS ($a = 0.5\%$), $V = +\text{USD }2.0\text{M}$. $\text{CE} = 2.0\text{M}$, Add-on $= 0.005 \times 100\text{M} = 0.5\text{M} \implies \mathbf{\text{CEA} = \text{USD }2.5\text{M}}$. Against a corporate ($\text{RW} = 0.5$): $\text{RWA} = 1.25\text{M}$, required capital at $8\%$ Basel $= \mathbf{\text{USD }100{,}000}$. Against an **OECD bank** ($\text{RW} = 0.2$): $\text{RWA} = \text{USD }0.5\text{M}$.

**Regulatory Netting via NRR (Net Replacement Ratio):** Because today's offsets might vanish later, regulators conservatively scale gross add-ons $A_{\text{gross}} = \sum a_i L_i$ using $\text{NRR} = \text{Net CE} / \text{Gross CE}$ (giving at most $60\%$ add-on relief, keeping a $40\%$ floor):

$$
\text{CEA}_{\text{net}} = \max\!\left(\sum_i V_i,\, 0\right) + (0.4 + 0.6 \times \text{NRR}) \times A_{\text{gross}}
$$

- *3-Trade Netting Example:* 3-yr IRS ($V=-60, \text{add-on}=5$), 6-yr FX forward ($V=+70, \text{add-on}=75$), 9-mo equity option ($V=+55, \text{add-on}=30$). Gross CE $= 125$, Net CE $= 65$, $A_{\text{gross}} = 110$. **No netting:** $125 + 110 = \mathbf{\text{USD }235\text{M}}$. **With netting:** $\text{NRR} = 65/125 = 0.52 \implies \text{CEA}_{\text{net}} = 65 + (0.4 + 0.6\times 0.52)(110) = 65 + 78.32 = \mathbf{\text{USD }143.32\text{M}}$ ($39\%$ reduction!).

**Dynamic Monte Carlo PFE & Product Shapes:** Real dealers simulate thousands of joint rate/FX/equity paths to get **EE** (**Expected Exposure** — average positive exposure, used for CVA) and **Peak Exposure** (typically **$97.5\text{th}$ percentile**, used for credit limits). Two opposing forces shape exposure over time—**diffusion** (uncertainty grows like $\sqrt{t}$) vs. **amortisation** (fewer payments left):
- **Interest Rate Swaps = Hump-shaped:** Rises early (diffusion), peaks mid-life, falls to zero at maturity (no principal exchanged).
- **Currency Swaps = Keeps climbing:** Exchanges full foreign-currency principals at final maturity, so FX uncertainty dominates right to the end!
*(AI/ML helps via millisecond neural surrogates, gradient-boosted PFE, NLP parsing of ISDA/CSA clauses, and RL optimising collateral funding costs.)*

---

# 10.2 Expected Credit Loss (ECL) Under IFRS 9

## From "Too Little, Too Late" (IAS 39) to Day-One Forward-Looking Reserves

A **loan loss provision** (impairment allowance) is an expense deducted from profit (**P&L**) to build a reserve against bad loans (e.g., ₹2 cr reserve on ₹100 cr loans shows net value ₹98 cr). Under old **IAS 39** (and post-facto **NPA** [Non-Performing Asset] rules waiting for 90 days past due), banks couldn't book losses until default *already happened*—causing huge sudden losses in 2008! **IFRS 9** switched to **ECL** (**Expected Credit Loss** — probability-weighted expected cash shortfalls discounted at the loan's **original effective interest rate $r_{\text{EIR}}$**, kept fixed so market rate swings don't distort credit reserves):

$$
\text{ECL} = \sum_{t=1}^{H} \frac{\text{PD}_t \times \text{LGD}_t \times \text{EAD}_t}{(1 + r_{\text{EIR}})^t}
$$

## The Three-Stage Model & The Cliff Effect

| IFRS 9 Stage | When Does a Loan Go Here? | ECL Horizon ($H$) | Interest Revenue Booked On |
| :--- | :--- | :--- | :--- |
| **Stage 1** *(Performing)* | Healthy; no big risk jump since Day 1. | **12-Month ECL** | **Gross** balance (full loan) |
| **Stage 2** *(Underperforming)* | **SICR** (*Significant Increase in Credit Risk* — rating drop, sector slump, covenant stress) **even with ZERO missed payments!** | **Lifetime ECL** | **Gross** balance |
| **Stage 3** *(Credit-Impaired)* | Defaulted ($\ge 90$ days past due, distressed restructuring, NPA). | **Lifetime ECL** ($\text{PD}=100\%$) | **Net** balance (gross minus allowance — stops fake interest!) |

> [!warning] The Cliff Effect — Huge Profit Shock Without a Single Missed Payment!
> Moving a loan from Stage 1 to Stage 2 upon **SICR** abruptly switches reserves from **12-month ECL** to **Lifetime ECL**, multiplying required provisions overnight!
> - *Worked Example (3-yr USD 100 loan, $10\%$ EIR, $\text{EAD}=\text{USD }110$, $\text{LGD}=50\%$, marginal PDs $0.10\%, 0.15\%, 0.20\%$):* Stage 1 (12-mo ECL) $= \mathbf{\text{USD }0.0550}$. Stage 2/3 (Lifetime ECL, discounting Yrs 2–3 at $10\%$ EIR) $= 0.0550 + 0.0681 + 0.0824 = \mathbf{\text{USD }0.2056}$ — a **$3.74\times$ jump** with zero missed payments!
> - *Macro Shock Example (3-yr USD 100 loan, $5\%$ EIR):* Origination Stage 1 ($\text{PD}=1.5\%, \text{LGD}=40\%$) $\implies \text{ECL} = 0.60/1.05 = \mathbf{\text{USD }0.571}$. At Month 12, payments are spotless, *but* unemployment jumps to $8\%$ & GDP falls to $0.5\%$ $\to$ Stage 2 with Yr 2 $\text{PD}=4\%$, Yr 3 $\text{PD}=3\%$, $\text{LGD}=50\%$: $\text{ECL} = 2.00/1.05^2 + 1.50/1.05^3 = 1.81 + 1.30 = \mathbf{\text{USD }3.11}$ — a **$445\%$ provision surge**!
> - *Real-World Proof (**Bajaj Finance Annual Report**):* ECL coverage jumps from **$0.89\%$** in Stage 1 (₹3.02L cr, ~97% of book) $\to$ **$\approx 33\%$** in Stage 2 $\to$ **$53\%$** in Stage 3!

**Three Hard Modelling Challenges:** (1) Setting scientific SICR triggers, (2) building multi-year lifetime $\text{PD}_t/\text{LGD}_t/\text{EAD}_t$ curves, and (3) estimating the **behavioural lifetime** of **perpetual revolving credit** (like credit cards that have no fixed end date).

## IFRS 9.5.5.17: Why You Must Use Multiple Economic Scenarios

IFRS 9.5.5.17 mandates three rules simultaneously: **(1) unbiased, probability-weighted multiple scenarios** (e.g., Base 50% / Upside 20% / Downside 30%), **(2) time value of money at fixed original EIR**, and **(3) reasonable forward-looking macro data** (aligned with **ICAAP** — Internal Capital Adequacy Assessment Process).

*Why can't you just use one "most likely" forecast?* Because credit losses are **asymmetric/convex**—bad recessions spike losses far more than booms reduce them! *(Example: Losses of ₹0.5 cr [25%], ₹1.0 cr [50%], and ₹4.5 cr [25%] average **₹1.75 cr**, NOT the "most likely" ₹1.0 cr!)* *(Modern banks automate this using XGBoost SICR classifiers, Cox survival models, and NLP scanning news/central-bank **hawkish** [rate-hiking] signals.)*

---

# 10.3 Credit Value Adjustment (CVA), Hedging, Wrong-Way Risk & DVA

On the **trading book** (marketable derivatives repriced daily, unlike the held-to-maturity **banking book**), textbook models compute a **clean (default-free) price $f_0$**. **CVA** (**Credit Value Adjustment**) subtracts the market price of counterparty default risk from $f_0$ as a dynamic valuation **haircut** (price deduction):

$$
f_0^* = f_0 - \text{CVA}, \qquad \text{CVA} = \sum_{i=1}^{N} (1 - R)\, q_i\, v_i
$$

- **$R$** = expected recovery rate ($1 - R$ = loss severity).
- **$q_i$** = **risk-neutral default probability** in time bucket $i$ — backed out from market **credit spreads** $s_i$ (e.g., corporate bonds or **CDS** [Credit Default Swap — default insurance] quotes in **basis points**, $1\text{ bp}=0.01\%$) using the **credit triangle** $\lambda_i = \frac{s_i}{1 - R}$ and survival $S(t_i) = e^{-\lambda_i t_i}$, so $q_i = S(t_{i-1}) - S(t_i)$. *Why risk-neutral instead of historical PDs?* Because market prices include a **credit risk premium** for crisis clustering, keeping CVA consistent with real hedge costs!
- **$v_i$** = present value of expected net exposure at bucket midpoint (from Monte Carlo with CSA rules and a **cure period** — the legal lag between a missed margin call and closing out the trades!).
- **P&L Impact:** Whenever a client's credit spread widens, $\lambda_i$ and $q_i$ rise $\implies$ **CVA goes UP $\implies$ immediate trading P&L LOSS!**

**Worked CVA Examples:**
1. *Hazard Rate from Spread:* 3-yr spread $s = 150\text{ bps}$ ($1.5\%$), $R = 40\%$. $\lambda = 0.015 / 0.60 = \mathbf{2.5\%/\text{yr}}$; 3-yr survival $S(3) = e^{-0.025 \times 3} = \mathbf{92.77\%}$; cumulative 3-yr PD $= \mathbf{7.23\%}$.
2. *Gold Forward CVA:* 2-yr forward to buy 1M oz gold at USD 1,500/oz (current 2-yr forward price USD 1,600/oz), $r = 5\%$, $R = 30\%$, $q_1 = 2\%$, $q_2 = 3\%$, option-formula discounted exposures $v_1 = 132.38$, $v_2 = 186.65$.
   - $\text{CVA} = 0.70(0.02 \times 132.38 + 0.03 \times 186.65) = \mathbf{\text{USD }5.77/\text{oz}}$ (USD 5.77M total).
   - Clean value $f_0 = (1600 - 1500)e^{-0.05\times 2} = \mathbf{\text{USD }90.48/\text{oz}}$.
   - Credit-adjusted value $f_0^* = 90.48 - 5.77 = \mathbf{\text{USD }84.71/\text{oz}}$ ($6.4\%$ haircut!).

> [!warning] Two Classic CVA Myths
> 1. *"AAA counterparties have zero CVA."* **False!** Huge, long-dated uncollateralised exposures ($v_i$) still create big CVA even at tiny $q_i$.
> 2. *"Recovery rate is always $50\%$."* **False!** $R$ varies by country law, debt seniority, and collateral—and shifts *both* $(1-R)$ and $\lambda_i = s_i/(1-R)$.

## Incremental CVA, CVA Greeks, Basel III CVA VaR, WWR & DVA

- **Incremental CVA (Portfolio Pricing):** Inside an existing ISDA netting set, a **positively correlated new trade** (e.g., client buys the same foreign currency *again*) increases total exposure $\to$ positive incremental CVA $\to$ **wider bid-ask spread** (higher quote). An **offsetting (negatively correlated) trade** (client *sells* the currency) nets down existing exposure $\to$ negative incremental CVA $\to$ **tighter, cheaper quote**!
- **CVA Greeks & Basel III CVA VaR:** CVA behaves like a complex option driven by credit spreads ($q_i$) and market prices ($v_i$). Because wider spreads hurt P&L, CVA desks are **short credit risk** and hedge dynamically by **buying CDS protection**, tracking **CVA Delta ($\Delta_{\text{CVA}}$)** (sensitivity to a $+1\text{ bp}$ spread move) and **CVA Gamma ($\Gamma_{\text{CVA}}$)** (curvature). Because most 2008 derivative losses came from **CVA spread swings** rather than actual defaults, **Basel III** added **CVA VaR** inside market-risk capital: a **10-day, $99\%$ Value at Risk** charge specifically for **credit-spread-driven** CVA moves *(e.g., $\Delta_{\text{CVA}} = \text{USD }200\text{k/bp} \times 100\text{ bp shock} = \text{USD }20\text{M}$ CVA VaR)*.
- **Wrong-Way Risk (WWR) & Basel $\alpha$:** Baseline CVA assumes exposure and default are independent. **WWR** hits when exposure is *biggest right when default is most likely* (e.g., buying CDS crash insurance from a weak dealer who fails during a credit crash!), causing independent CVA to **underestimate** loss. Basel multiplies independent CVA by **$\alpha$**: **$\alpha = 1.4$** ($+40\%$ penalty) without an approved internal model, or internal $\alpha$ with a **strict floor of $1.2$**. *(Example: Baseline USD 2.0M CVA $\to$ **USD 2.8M** at $\alpha=1.4$, or **USD 2.4M** at $\alpha=1.2$, saving USD 400k!)*
- **DVA (Debit Value Adjustment):** The mirror image of CVA—expected loss to the counterparty if the **dealer itself defaults** (on negative exposures $V < 0$). Bilateral book value is:
  $$
  \text{Book Value} = f_{\text{no default}} - \text{CVA} + \text{DVA}
  $$
  *(Weird accounting twist: if the dealer's OWN credit worsens, DVA rises and boosts book value—keeping both sides' prices symmetric!)* *(Intraday CVA desks combine ML surrogates, peer-proxy spreads, and **AAD** [Adjoint Algorithmic Differentiation] to price, quote, and hedge in milliseconds.)*

---

# 10.4 Applied Lab: CVA ML Surrogates & The Extrapolation Trap

Full Monte Carlo **CVA/XVA** (**XVA** = family of valuation adjustments like CVA/DVA) takes hours across 40,000 crisis stress scenarios. In the Week 10 Lab, three ML **surrogates** (fast models trained to imitate the slow Monte Carlo engine) were trained on **5,000 calm calibration rows** (right-skewed CVA mean $= 3{,}340$, range $[15.8,\, 107{,}268]$, with **`systemic_stress_flag = 0` everywhere!**) across 10 features (portfolio, netting/collateral mitigants, market/macro, stress flag):

| Surrogate Model (75/25 Split) | Test $R^2$ | Test MAE | Test RMSE | Key Takeaway |
| :--- | :---: | :---: | :---: | :--- |
| **Random Forest** | **$0.945$ (Best)** | $592.7$ | **$1{,}473.1$ (Best)** | Best overall fit on calm data. |
| **Neural Net (MLP + Scaler)** | $0.907$ | $556.3$ | $1{,}914.5$ | Needs feature scaling across 10 orders of magnitude! |
| **XGBoost** | $0.890$ | **$461.1$ (Best)** | $2{,}082.3$ (Worst) | Great on typical rows (MAE), but misses huge right-tail outliers (RMSE/$R^2$)! |

**The Shocking Stress-Test Failure:** Running the winning Random Forest on **40,000 systemic stress scenarios** raised mean CVA by only **$+22.5\%$** ($3{,}352 \to 4{,}107$; $p_{95}=14{,}300$, $p_{99}=31{,}779$)—way too tiny when credit spreads and volatility more than double!

> [!warning] Why Tree Surrogates Silently Fail in Crises (Extrapolation Failure!)
> Auditing the stress scenarios against training data revealed:
> - **`credit_spread_index_bps`:** **$81.3\%$** of stress rows exceeded the training max ($156\text{ bps}$, shooting up to $285\text{ bps}$)!
> - **`equity_vol_index_pct`:** **$71.0\%$** exceeded the training max ($31.5\%$, shooting up to $74.5\%$)!
> - **`systemic_stress_flag`:** Was identically $0$ in training!
>
> Because decision trees output flat averages at their outermost leaves, **trees cannot extrapolate**—they silently flatten out and **severely underestimate crisis CVA** without throwing any software error!
>
> **How to fix it in production:** (1) Include real/synthetic **crisis scenarios in training** so stress becomes *interpolation*, (2) add runtime **out-of-domain detectors** that automatically fall back to the exact Monte Carlo engine, and (3) require Model Risk Committee tail-subsample audits (in-domain $R^2 = 0.945$ hides out-of-distribution failure!).

---

# Quick Exam Cheat Sheet

## Plain-English Word List

| Term | Simple Meaning |
| :--- | :--- |
| **OTC Derivative / CCR** | Private bilateral contract whose payoff tracks rates/FX/gold / bilateral, uncertain risk the other party defaults ($\max(V,0)$). |
| **Notional Principal vs. MtM ($V$)** | Scaling reference size (not lent cash!) vs. current replacement market value ($V>0$ asset, $V<0$ liability). |
| **Cherry-Picking / ISDA Netting** | Bankrupt estate collecting what you owe while defaulting on what it owes / legally offsetting all trades first ($\max(\sum V_i, 0)$). |
| **CSA (Collateral / Margining)** | Agreement requiring daily cash/bond security deposits whenever net exposure crosses a threshold. |
| **CE / PFE / CEA / NRR** | Immediate loss ($\max(V,0)$) / future upside exposure / loan-equivalent exposure ($\text{CE}+aL$) / Net Replacement Ratio scaling add-ons. |
| **IFRS 9 ECL / SICR / Cliff Effect** | Day-1 forward-looking loss reserve / big credit jump *without* missed payments / sudden Stage $1\to 2$ jump from 12-mo to Lifetime ECL! |
| **Original EIR ($r_{\text{EIR}}$)** | Loan's origination internal interest rate—kept **fixed** when discounting ECL. |
| **CVA / Risk-Neutral $q_i$ / Cure Period** | Market price of counterparty default risk ($\sum(1-R)q_i v_i$) / spread-implied PD ($\lambda=s/(1-R)$) / lag before closing out a defaulted client. |
| **Incremental CVA** | Change in netting-set CVA from adding a new trade (wider quote if correlated, tighter quote if offsetting!). |
| **CVA Greeks / CVA VaR** | $\Delta_{\text{CVA}}, \Gamma_{\text{CVA}}$ (spread sensitivities hedged via CDS) / Basel III 10-day $99\%$ capital charge for spread-driven CVA swings. |
| **Wrong-Way Risk (WWR) / DVA** | Exposure spikes *right when* counterparty is likely to fail (Basel $\alpha=1.4$, floor $1.2$) / value adjustment for the *dealer's own* default ($f_0-\text{CVA}+\text{DVA}$). |
| **XVA / Surrogate Extrapolation Failure** | Family of derivative valuation adjustments / tree ML models flattening out and understating CVA when crisis inputs exceed training bounds. |

## How to Answer Typical Subjective Exam Questions

1. **"How does Counterparty Credit Risk in derivatives differ from traditional loan risk, and how do ISDA netting and CSAs reduce it?"** — Contrast a steady, one-way USD 10M loan against a bilateral USD 10M swap starting at $V=0$ with exposure $\max(V,0)$ (liquidator still collects if $V<0$; notional $\neq$ exposure). Mention the 3 derivative types (short options, long options, two-sided swaps/forwards), show **cherry-picking** vs. **ISDA close-out netting** ($\max(\sum V_i,0) \le \sum\max(V_i,0)$, cutting the $+24/-17/+8$ portfolio from USD 32M to USD 15M), add **CSA daily margining**, and explain **CEA** ($+\text{NRR}$ netting weight $0.4+0.6\text{NRR}$) plus **hump-shaped IRS vs. rising currency-swap** PFE profiles.
2. **"Explain the IFRS 9 three-stage ECL model, the cliff effect, and why IFRS 9.5.5.17 bans single-scenario forecasts."** — Contrast backward-looking IAS 39 with day-one discounted $\text{ECL} = \sum \text{PD}_t \text{LGD}_t \text{EAD}_t / (1+r_{\text{EIR}})^t$. Compare **Stage 1** (12-mo ECL, gross interest), **Stage 2** (SICR with *zero* missed payments, Lifetime ECL, gross interest), and **Stage 3** (defaulted, Lifetime ECL, **net** interest). Quantify the **cliff effect** ($3.74\times$ jump from USD 0.055 to USD 0.2056; Bajaj Finance $0.89\% \to 33\% \to 53\%$) and explain **IFRS 9.5.5.17** (convexity means averaging Base/Upside/Downside beats one modal forecast; fixed original EIR).
3. **"Define CVA, explain why it uses risk-neutral default probabilities, and show how incremental CVA affects dealer pricing."** — Write $\text{CVA} = \sum(1-R)q_i v_i$ and $f_0^* = f_0 - \text{CVA}$. Explain risk-neutral $q_i$ from spreads ($\lambda_i = s_i/(1-R)$) captures market risk premiums for hedge consistency (cite the Gold Forward USD 5.77/oz example and the **cure period**). Show **incremental CVA** on an FX forward: same-direction correlated trade widens the bid-ask quote; offsetting trade nets exposure down and earns a tighter quote.
4. **"Explain CVA Greeks, Basel III CVA VaR, Wrong-Way Risk (WWR), and DVA."** — Show how spread widening lifts CVA and hurts P&L (desk is short credit risk $\to$ hedges $\Delta_{\text{CVA}}, \Gamma_{\text{CVA}}$ via CDS). Explain why 2008 mark-to-market spread losses led to **Basel III 10-day $99\%$ CVA VaR** (spread moves only). Define **WWR** (positive exposure-default dependence, e.g., buying CDS from a weak dealer; Basel $\alpha=1.4$ default, $1.2$ floor) and **DVA** ($f_0 - \text{CVA} + \text{DVA}$, including the counterintuitive own-spread widening effect).
5. **"Why did a Random Forest CVA surrogate with $R^2 = 0.945$ fail dangerously during systemic stress testing, and how should a bank fix it?"** — Explain the Week 10 Lab: trained on 5,000 calm rows (`systemic_stress_flag=0`), RF beat MLP and XGBoost on $R^2$/RMSE (XGBoost won MAE but failed tail RMSE). Yet on 40,000 stress rows, **$81.3\%$** of spreads and **$71.0\%$** of volatilities exceeded training maxes—tree leaves **flattened out**, raising CVA by an implausible $+22.5\%$! Fix via crisis-enriched training data, runtime **out-of-domain Monte Carlo fallback**, and Model Risk Committee tail audits.
