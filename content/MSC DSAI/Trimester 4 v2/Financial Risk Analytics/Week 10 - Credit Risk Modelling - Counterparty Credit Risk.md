# 10.1 Counterparty Credit Risk Fundamentals & Exposure Measurement

Week 9 established corporate credit rating models under the premise of static, one-directional lending: the bank disburses a known principal at origination and only the borrower can default. In **over-the-counter (OTC) derivatives**—contracts privately negotiated between a **dealer** (an institution quoting prices and making markets) and a client or peer bank whose payoffs depend on future market variables (interest rates, foreign exchange rates, equities, commodities), without an exchange guaranteeing settlement—credit exposure becomes stochastic, market-driven, and bilateral. This week develops the measurement and mitigation of **Counterparty Credit Risk (CCR)** (**10.1**), forward-looking accounting provisioning under **IFRS 9 Expected Credit Loss (ECL)** (**10.2**), market-based counterparty pricing via **Credit Value Adjustment (CVA)** and market risk integration (**10.3**), and **CVA surrogate modelling** under systemic stress (**10.4**).

## Definition and Characteristics vs. Traditional Credit Risk

Contrast a $\$10$ million, $5$-year **uncollateralised** corporate loan (no pledged physical or financial assets) with a $\$10$ million notional, $5$-year uncollateralised **interest rate swap (IRS)**—a private contract exchanging periodic fixed-rate and floating-rate interest payments computed on a shared **notional principal** that is never lent or exchanged itself.

- **Corporate Loan:** Exposure equals approximately the $\$10$ million **principal** disbursed on day one, remains invariant to market rates, and is strictly one-directional (only the lender faces default risk).
- **Interest Rate Swap:** Both payment legs have equal expected value at inception, so initial **mark-to-market (MtM) value** $V$ (current fair replacement price) and initial credit exposure equal zero. As market interest rates move over the swap's life:
  - When **$V > 0$** (**in the money**), the swap is an **asset** on the bank's balance sheet. If the counterparty defaults (e.g., when $V = +\$1.2$ million), the bank incurs a **replacement cost** of $\$1.2$ million to re-establish the position with a solvent dealer.
  - When **$V < 0$** (**out of the money**), the swap is a **liability**. Upon counterparty bankruptcy, the defaulting firm's **estate** (administered by a court-appointed liquidator) collects the full $\$1.2$ million owed by the bank, so the bank's credit loss is strictly $\$0$ (never negative), while the counterparty faces credit exposure to the bank.

Thus, derivative credit loss equals $\max(V, 0)$, and credit risk can switch directions repeatedly as $V$ crosses zero.

> [!abstract] Definition: Counterparty Credit Risk (CCR)
> **Counterparty Credit Risk (CCR)** is the risk that the counterparty to a derivatives transaction defaults prior to the final settlement of the contract's cash flows. Unlike traditional loan credit risk, CCR in OTC derivatives is **bilateral (two-sided)** and **uncertain**, because future credit exposure equals the positive mark-to-market value $\max(V, 0)$, which depends dynamically on underlying market variables.

Two canonical instruments illustrate this behaviour:

1. **Forward Contract:** A binding obligation to buy (**long**) or sell (**short**) an asset at maturity at a preset **strike (delivery) price** $K$. On a $6$-month forward on a stock currently at ₹$1{,}100$ with $K = \text{₹}1{,}200$, finishing at ₹$1{,}600$ yields a ₹$400$ per-share gain to the long (exposure to the short's default), whereas finishing at ₹$800$ yields ₹$400$ to the short (exposure to the long's default). A forward embeds both **intrinsic price risk** (underlying market direction) and **counterparty credit risk** (settlement performance).
2. **Interest Rate Swap:** On a ₹$1{,}000$ crore notional where Party A pays $5\%$ fixed and Party B pays a $6$-month floating benchmark, counterparties net periodic cash flows. If floating settles at $7\%$, Party B owes Party A $(0.07 - 0.05) \times \text{₹}1{,}000\text{ crore} = \text{₹}20$ crore (annualised rate differential); if floating falls to $4\%$, Party A owes Party B ₹$10$ crore annualised, reversing CCR direction.

> [!warning] Common Misconception: Notional Principal Is Not Credit Exposure
> Equating notional principal with credit exposure overstates derivative risk. Because notional principal is a scaling factor rather than lent cash, credit exposure on a $\$100$ million IRS is $\max(V, 0)$, which starts near zero and typically remains a small fraction of notional.

Unlike forwards, an **option** grants the buyer (**long option**) the right without the obligation to transact at strike $K$ in exchange for an upfront **premium** paid to the seller (**short option**). Because the buyer never owes future cash after paying the premium, derivative positions fall into **three structural exposure categories** from the dealer's perspective:

1. **Always a Liability ($V \le 0$, Zero CCR):** e.g., **short option positions** once the upfront premium is collected.
2. **Always an Asset ($V \ge 0$, One-Sided CCR):** e.g., **long option positions** until expiry.
3. **Two-Sided — Asset or Liability (Bilateral CCR):** e.g., **interest rate swaps** and **FX forwards**, starting near $V \approx 0$ and oscillating across zero, requiring continuous bilateral modelling.

> [!example] Example: Why Derivatives Exposure Is Uncertain
> Compare a $\$10$ million, $5$-year uncollateralised corporate loan with a $\$10$ million notional, $5$-year uncollateralised interest rate swap, both executed with the same counterparty. How does the bank's credit exposure behave over time in each case?

**Solution:**
- **Corporate loan:** The bank disburses $\$10$ million of cash principal upfront, maintaining a steady, predictable, one-sided exposure of approximately $\$10$ million throughout all $5$ years regardless of interest-rate movements.
- **Interest rate swap:** No principal is exchanged at inception, so initial exposure is zero. As market interest rates move over $5$ years, exposure equals $\max(V, 0)$: when $V > 0$, replacement cost equals $V$; when $V < 0$, the bank still owes $|V|$ to the counterparty's estate upon default, so bank exposure is $0$ and the counterparty bears credit risk. Derivatives exposure is therefore uncertain, market-driven, and two-sided. $\blacksquare$

## Risk Mitigation: Netting Agreements and Collateralisation

Institutional dealers routinely hold portfolios of dozens or hundreds of derivatives with a single counterparty. Without an overriding legal agreement, if a counterparty defaults while holding two swaps worth $+\$10$ million and $-\$10$ million to the bank, insolvency law permits the liquidator to **cherry-pick**: enforcing full $\$10$ million payment on the $-\$10$ million liability while defaulting on the $+\$10$ million asset.

To eliminate cherry-picking, dealers execute an **ISDA Master Agreement** (*International Swaps and Derivatives Association*) incorporating legally enforceable **close-out netting**. All covered trades are legally consolidated into a single **netting set**; upon default, trades are terminated, valued, and summed before flooring at zero—replacing **gross** summation with **net** settlement.

> [!theorem] Bilateral Exposure Without vs. With Enforceable Netting
> Let $V_i$ denote the current mark-to-market value to the bank of the $i\text{-th}$ outstanding derivative transaction with a given counterparty.
> - **Without Netting (Gross Exposure):**
>   $$
>   \text{Exposure}_{\text{no netting}} = \sum_{i} \max(V_i, 0)
>   $$
> - **With Enforceable Netting (Net Exposure):**
>   $$
>   \text{Exposure}_{\text{netting}} = \max\left(\sum_{i} V_i,\, 0\right)
>   $$
> By convexity/subadditivity of $x \mapsto \max(x, 0)$, $\max(\sum_i V_i, 0) \le \sum_i \max(V_i, 0)$ always holds, with equality only when all $V_i$ share the same sign. Exposure without netting acts like a **portfolio of options**, whereas exposure with netting acts like a single **option on a portfolio**.

> [!example] Example: The Effect of Netting on a Swap Portfolio
> A bank holds three swap transactions outstanding with a single counterparty, with current mark-to-market values to the bank of $+\$24$ million, $-\$17$ million, and $+\$8$ million. Calculate the bank's credit exposure to this counterparty (a) without a netting agreement and (b) with a legally enforceable ISDA netting agreement.

**Solution:**
Let $V_1 = +24$, $V_2 = -17$, and $V_3 = +8$ (in $\text{USD million}$).

**(a) Without netting:**
$$
\text{Exposure}_{\text{no netting}} = \max(24, 0) + \max(-17, 0) + \max(8, 0) = 24 + 0 + 8 = \$32\text{ million}
$$

**(b) With enforceable netting:**
$$
\text{Exposure}_{\text{netting}} = \max(24 - 17 + 8,\, 0) = \max(15, 0) = \$15\text{ million}
$$

Enforceable netting cuts exposure by $\$17$ million ($\approx 53\%$). $\blacksquare$

Operationally, standard batch netting runs at **end of day**, while high-volume desks (e.g., FX) recompute net exposures **intraday** (every $30$–$60$ minutes) to prevent breaches of counterparty **credit limits**. To reduce residual net exposure further, parties append a **Credit Support Annex (CSA)** establishing **collateralisation** (**margining**—note *margin* here denotes pledged security deposits against MtM changes, distinct from profit margin or loan interest margin). Under a CSA, portfolios are repriced daily and any net exposure exceeding an agreed unsecured **threshold** requires posting eligible liquid **collateral** (cash or government bonds); for instance, $\$5$ million of posted collateral lowers a $\$15$ million net exposure to $\$10$ million unsecured.

## Exposure Measurement: Current Exposure and Potential Future Exposure (PFE)

Snapshot valuation measures only immediate default loss, ignoring future MtM expansion over multi-year maturities. Exposure is therefore decomposed into **Current Exposure (CE)** and **Potential Future Exposure (PFE)**.

> [!abstract] Definition: Current Exposure (CE)
> **Current Exposure (CE)** is the immediate replacement loss if the counterparty defaults today:
> $$
> \text{CE} = \max(V, 0)
> $$
> where $V$ is current mark-to-market value.

> [!abstract] Definition: Potential Future Exposure (PFE)
> **Potential Future Exposure (PFE)** is a forward-looking estimate of how much positive mark-to-market exposure could expand prior to maturity due to movements in underlying market prices.

Because derivatives initiate at $V = 0$ and sit **off the balance sheet**, the **1988 BIS Accord** introduced the standardised **Add-On Approach** converting derivatives into a loan-equivalent **Credit Equivalent Amount (CEA)** via a regulatory add-on factor $a$ (increasing with **remaining maturity** and **underlying asset volatility**) applied to notional principal $L$:

| Remaining Maturity | Interest Rate | FX and Gold | Equity | Other Commodities |
| :--- | :---: | :---: | :---: | :---: |
| **Under $1$ year** | $0.0\%$ | $1.0\%$ | $6.0\%$ | $10.0\%$ |
| **$1$ to $5$ years** | $0.5\%$ | $5.0\%$ | $8.0\%$ | $12.0\%$ |
| **Over $5$ years** | $1.5\%$ | $7.5\%$ | $10.0\%$ | $15.0\%$ |

> [!theorem] Credit Equivalent Amount (CEA) and Risk-Weighted Assets
> For a single derivative with mark-to-market value $V$, notional principal $L$, and regulatory add-on factor $a$:
> $$
> \text{CEA} = \max(V, 0) + a \times L
> $$
> Scaling by the counterparty's risk weight yields **Risk-Weighted Assets (RWA)** and **Required Capital** (at the standard $8\%$ Basel ratio, or higher jurisdictional buffers such as $11.5\%$ under Basel III):
> $$
> \text{RWA} = \text{CEA} \times \text{Risk Weight}, \qquad \text{Required Capital} = \text{RWA} \times \text{Capital Ratio}
> $$

Even when $V < 0$ ($\text{CE} = 0$), $\text{CEA} > 0$ whenever $a > 0$ because future price swings can move $V$ positive.

> [!example] Example: Current Exposure, Credit Equivalent Amount, and Capital Charge
> A bank has entered into a $\$100$ million notional interest rate swap with a remaining maturity of $4$ years. The current mark-to-market value of the swap to the bank is $\$2.0$ million.
> 1. Compute the Current Exposure, PFE add-on amount, and Credit Equivalent Amount.
> 2. Calculate Risk-Weighted Assets if the counterparty is (a) a corporation with a risk weight of $0.5$ (and compute the required capital under an $8\%$ capital ratio), and (b) an OECD bank with a risk weight of $0.2$.

**Solution:**
1. **CE, PFE add-on, and CEA:**
   With $V = \$2.0$ million, $\text{CE} = \max(2.0, 0) = \$2.0$ million. From the matrix for an Interest Rate derivative of $1$–$5$ years remaining maturity, $a = 0.5\% = 0.005$, so $\text{Add-on} = 0.005 \times \$100\text{ million} = \$0.5$ million, giving:
   $$
   \text{CEA} = \$2.0\text{ million} + \$0.5\text{ million} = \$2.5\text{ million}
   $$
2. **RWA and required capital** (an *OECD bank* is a regulated bank domiciled in an OECD member nation):
   - **(a) Corporate ($\text{RW} = 0.5$):** $\text{RWA} = \$2.5\text{ million} \times 0.5 = \$1.25\text{ million}$; required capital $= 0.08 \times \$1.25\text{ million} = \$100{,}000$.
   - **(b) OECD bank ($\text{RW} = 0.2$):** $\text{RWA} = \$2.5\text{ million} \times 0.2 = \$0.5\text{ million}$.
   *(By comparison, corporate bonds carry standard weights of $20\%$ for AAA, $30\%$ for AA, and $50\%$ for A.)* $\blacksquare$

### Recognising Netting in Regulatory Exposure: The Net Replacement Ratio (NRR)

To recognise portfolio netting on future add-ons conservatively—since current offsets can decay as correlations shift or short-dated trades expire—regulators scale gross add-ons using the **Net Replacement Ratio (NRR)** $\in [0, 1]$.

> [!theorem] Netting Adjustment to the Credit Equivalent Amount
> Let $A_{\text{gross}} = \sum_i a_i L_i$ be the sum of gross add-ons across trades $i$ in a netting set. Define:
> $$
> \text{NRR} = \frac{\text{Current Exposure with Netting}}{\text{Current Exposure without Netting}} = \frac{\max\left(\sum_i V_i,\, 0\right)}{\sum_i \max(V_i, 0)}
> $$
> Then regulatory net CEA is:
> $$
> \text{CEA}_{\text{net}} = \max\left(\sum_i V_i,\, 0\right) + (0.4 + 0.6 \times \text{NRR}) \times A_{\text{gross}}
> $$

At $\text{NRR} = 1$, $100\%$ of $A_{\text{gross}}$ applies; at $\text{NRR} = 0$, the multiplier drops to $0.4$, capping add-on relief at $60\%$ with a conservative $40\%$ floor.

> [!example] Example: How Netting Shrinks the Credit Equivalent Amount
> A bank holds a portfolio of three derivatives with one corporate counterparty as summarised below (all monetary values in millions of dollars):
>
> | Transaction | Principal ($L_i$) | Current Value ($V_i$) | Add-On ($a_i L_i$) |
> | :--- | :---: | :---: | :---: |
> | $3$-year interest rate swap | $1{,}000$ | $-60$ | $5$ |
> | $6$-year FX forward | $1{,}000$ | $+70$ | $75$ |
> | $9$-month equity option | $500$ | $+55$ | $30$ |
>
> Compare the Credit Equivalent Amount without netting and with an enforceable netting agreement.

**Solution:**
*(Note that add-ons match the BIS matrix: $0.5\% \times 1{,}000 = 5$, $7.5\% \times 1{,}000 = 75$, $6.0\% \times 500 = 30$.)* Computing gross CE, net CE, and $A_{\text{gross}}$ (in $\text{USD million}$):

$$
\begin{aligned}
\text{CE}_{\text{no netting}} &= \max(-60, 0) + \max(70, 0) + \max(55, 0) = 125 \\
\text{CE}_{\text{netting}} &= \max(-60 + 70 + 55,\, 0) = 65 \\
A_{\text{gross}} &= 5 + 75 + 30 = 110
\end{aligned}
$$

- **Without netting:** $\text{CEA}_{\text{no netting}} = 125 + 110 = \$235\text{ million}$.
- **With enforceable netting:**
  $$
  \begin{aligned}
  \text{NRR} &= \frac{65}{125} = 0.52 \\
  \text{Adjusted Add-On} &= (0.4 + 0.6 \times 0.52) \times 110 = 0.712 \times 110 = 78.32 \\
  \text{CEA}_{\text{net}} &= 65 + 78.32 = \$143.32\text{ million}
  \end{aligned}
  $$

Netting reduces total CEA by $\$91.68$ million ($\approx 39\%$). $\blacksquare$

### Dynamic PFE: Monte Carlo Simulation, Peak Exposure, and Product Profiles

Because static add-on buckets ignore cross-factor correlations, initial moneyness, and CSA collateral rules, dealers run **Monte Carlo simulations** over joint stochastic paths of interest rates, FX, equities, and commodities across future dates $t$, revaluing each netting set under ISDA and CSA rules to obtain the exposure distribution at each $t$:

- **Expected Exposure (EE):** Cross-sectional mean of positive net exposure at date $t$ (used directly in CVA pricing, Section 10.3).
- **Peak Exposure (Dynamic PFE):** Upper tail quantile (commonly the **$97.5\text{th}$ percentile**) at date $t$ for credit-limit monitoring.

Exposure profiles reflect a trade-off between **diffusion** (uncertainty expanding roughly as $\sqrt{t}$) and **amortisation** (fewer remaining cash flows as maturity approaches):

- **Interest Rate Swaps (Hump-Shaped Profile):** Rise early via diffusion, peak mid-life, and decay toward zero as coupon resets conclude without notional principal exchange.
- **Currency Swaps (Steadily Growing Profile):** Exchange both multi-currency interest and full **notional principals** at final maturity, so cumulative FX diffusion dominates amortisation and exposure climbs toward maturity.

## AI and Machine Learning in Counterparty Exposure Management

Evaluating multi-factor Monte Carlo exposure across thousands of counterparties creates severe latency bottlenecks. Desks deploy:

- **Neural Network Surrogates:** Trained on Monte Carlo outputs to predict exposure profiles in **milliseconds rather than $\sim 45$ minutes** at $\sim 98\%$ in-domain accuracy (examined critically in Section 10.4).
- **Gradient Boosting for Granular PFE:** Tree ensembles replacing coarse regulatory add-on buckets.
- **NLP for Legal Agreements:** Automated parsing of ISDA Master Agreements and CSAs for netting enforceability, thresholds, and triggers.
- **Anomaly Detection & Clustering:** Intraday exposure spike alerts and counterparty clustering for margin policy design.
- **Reinforcement Learning (RL) & Live Dashboards:** Optimising daily collateral posting under **funding costs** (the cost of tying up cash or liquid securities) alongside real-time exposure dashboards.

> [!summary] Key Takeaways: CCR Fundamentals and Exposure Measurement
> - Derivative CCR is **bilateral and market-driven** ($\max(V, 0)$ rather than notional principal), spanning zero-CCR (short options), one-sided (long options), and two-sided (swaps, FX forwards) contracts.
> - **ISDA close-out netting** eliminates cherry-picking ($\max(\sum V_i, 0) \le \sum \max(V_i, 0)$) and **CSA margining** further reduces residual net exposure above thresholds.
> - Regulatory **$\text{CEA} = \max(V, 0) + aL$** converts derivatives to RWA, incorporating netting via $\text{NRR}$ with weight $(0.4 + 0.6 \times \text{NRR})$.
> - Monte Carlo **EE** and **Peak Exposure** ($97.5\text{th}$ percentile) yield **hump-shaped** profiles for IRS and **monotonically rising** profiles for currency swaps.

---

# 10.2 Expected Credit Loss (ECL) Framework Under IFRS 9

While Section 10.1 addressed forward-looking exposure on off-balance-sheet derivatives, the **2008 global financial crisis** exposed an acute backward-looking flaw in accounting rules for traditional **loan books** (mortgages, credit cards, corporate term loans), prompting the adoption of **IFRS 9 Expected Credit Loss (ECL)**.

## From Incurred Loss (IAS 39) to Expected Credit Loss (IFRS 9)

A **loan loss provision** (**impairment allowance**) is a non-cash expense deducted from the **Profit & Loss (P&L) statement** to build a balance-sheet reserve against anticipated defaults (e.g., recording a ₹$2$ crore provision on ₹$100$ crore of loans reduces reported net carrying value to ₹$98$ crore and prevents overstating distributable profits).

Under the prior **IAS 39 incurred loss model** (and post-facto **Non-Performing Asset [NPA]** rules requiring $15\%$–$25\%$ provisions only after loans fall $90$ days past due), banks were prohibited from booking provisions until an objective impairment event occurred—causing provisions to remain artificially low during booms and surge abruptly during recessions. **IFRS 9** replaced this with day-one, forward-looking **Expected Credit Loss (ECL)** provisioning.

> [!abstract] Definition: Expected Credit Loss (ECL)
> Under IFRS 9, **Expected Credit Loss (ECL)** is the probability-weighted average of credit losses, weighted by default probabilities. A **credit loss** is the cash shortfall—contractual cash flows due minus cash flows expected to be received—discounted to the reporting date at the loan's **original effective interest rate (EIR)**.

The **original effective interest rate ($r_{\text{EIR}}$)** is the loan's origination internal rate of return discounting contractual cash flows to initial net disbursement. Operationalising ECL via $\text{PD}_t$, $\text{LGD}_t$, and $\text{EAD}_t$ over evaluation horizon $H$ ($12$ months or remaining lifetime) yields:

$$
\text{ECL} = \sum_{t=1}^{H} \frac{\text{PD}_t \times \text{LGD}_t \times \text{EAD}_t}{(1 + r_{\text{EIR}})^t}
$$

where $\text{PD}_t$ is marginal default probability during period $t$ (conditional on surviving $1, \dots, t-1$), $\text{LGD}_t$ is loss severity after collateral recovery, and $\text{EAD}_t$ includes both **drawn** balances and expected drawdowns on **undrawn** credit limits.

## The Three-Stage Impairment Model and the Cliff Effect

Booking full lifetime losses on healthy loans at origination would distort profitability by recognising multi-year credit costs before earning multi-year interest income. IFRS 9 therefore routes loans dynamically across three impairment stages based on credit deterioration since origination, distinguishing **gross carrying amount** (contractual balance before allowance) from **net carrying amount** (gross balance minus allowance), and tracking **loan covenants** (contractual financial guardrails) and **restructuring** (distressed term modifications):

| IFRS 9 Stage | Asset Status & Classification Trigger | ECL Horizon ($H$) | Probability of Default Basis | Interest Revenue Recognition |
| :--- | :--- | :--- | :--- | :--- |
| **Stage 1** | **Performing:** No Significant Increase in Credit Risk (SICR) since origination. | **$12$-Month ECL** | $12$-month PD (defaults occurring in next $12$ months) | Gross carrying amount |
| **Stage 2** | **Underperforming (SICR):** Significant Increase in Credit Risk since origination (e.g., rating drop, covenant stress, sector downturn), even with **zero missed payments**. | **Lifetime ECL** | Lifetime PD over full remaining maturity | Gross carrying amount |
| **Stage 3** | **Credit-Impaired (Defaulted):** Objective evidence of impairment (e.g., $\ge 90$ days past due, restructuring, NPA). | **Lifetime ECL** | Lifetime PD reaches $100\%$ | **Net carrying amount** (gross exposure minus loss allowance) |

In Stage 1, $12$-month ECL reflects lifetime cash shortfalls arising from default events occurring within the next $12$ months. In Stage 3, interest is recognised only on the net carrying amount (e.g., $10\%$ on a ₹$40$ lakh net balance rather than ₹$100$ lakh gross when allowance is ₹$60$ lakh) to prevent phantom interest revenue.

> [!warning] The Cliff Effect in Loan Loss Provisioning
> Migrating from Stage 1 to Stage 2 upon **Significant Increase in Credit Risk (SICR)** abruptly expands the horizon from **$12$-month ECL** to **Lifetime ECL**, causing required provisions to multiply even with zero missed payments. This discontinuity—the **cliff effect**—drives substantial P&L volatility in downturns.

> [!example] Example: 12-Month vs. Lifetime ECL and the Cliff Effect
> A bank holds a $3$-year loan of $\$100$ paying $10\%$ annual interest (original effective interest rate $r_{\text{EIR}} = 10\%$), with an end-of-year balance outstanding ($\text{EAD}$) of $\$110$ and a constant $\text{LGD}$ of $50\%$. The annual marginal PDs are $0.10\%$ in Year 1, $0.15\%$ in Year 2, and $0.20\%$ in Year 3 (giving cumulative PDs of $0.10\%$, $0.25\%$, and $0.45\%$). Compute both the **$12$-month ECL** (Stage 1) and the **Lifetime ECL** (Stage 2 / Stage 3) and quantify the cliff effect.

**Solution:**
Beginning-of-period survival probabilities are $B_1 = 1.0000$, $B_2 = 1 - 0.0010 = 0.9990$, and $B_3 = 1 - 0.0025 = 0.9975$ *(using the course table's additive cumulative PDs, which agree with compounded values to four decimal places at small PDs)*. Following the lecture-table discounting convention (Year 1 undiscounted figure used directly for $12$-month ECL; Years 2 and 3 discounted by $1/1.10^2 \approx 0.8264$ [$83\%$] and $1/1.10^3 \approx 0.7513$ [$75\%$]):

| Component | Year 1 | Year 2 | Year 3 | Total / ECL |
| :--- | :---: | :---: | :---: | :---: |
| Marginal PD ($A$) | $0.10\%$ | $0.15\%$ | $0.20\%$ | — |
| Cumulative PD | $0.10\%$ | $0.25\%$ | $0.45\%$ | — |
| LGD ($C$) | $50\%$ | $50\%$ | $50\%$ | — |
| Discount Factor ($D$, at $10\%$ EIR) | $91\%$ | $83\%$ ($0.826$) | $75\%$ ($0.751$) | — |
| Balance Outstanding, End of Year ($E$) | $\$110$ | $\$110$ | $\$110$ | — |
| Period Credit Loss ($A \times B \times C \times E$) | $\$0.0550$ | $\$0.0824$ | $\$0.1097$ | $\$0.2471$ |
| **PV of Period Credit Loss** | **$\$0.0550$** | **$\$0.0681$** | **$\$0.0824$** | **$\$0.2056$** |

(Checking unrounded values: Year 2 gives $0.0015 \times 0.9990 \times 0.50 \times 110 / 1.10^2 \approx \$0.068114$; Year 3 gives $0.0020 \times 0.9975 \times 0.50 \times 110 / 1.10^3 \approx \$0.082438$.) Comparing Stage 1 ($12$-month ECL $= \$0.0550$) against Stage 2/3 (Lifetime ECL $= \$0.2056$):

$$
\frac{\$0.2056}{\$0.0550} \approx 3.74\times
$$

Stage migration nearly quadruples the required allowance without changing underlying PD curves or missing a payment. $\blacksquare$

> [!example] Example: Identifying Stage Migration Under SICR
> A bank originates a $5$-year term loan to a manufacturing company. At origination, the borrower holds an investment-grade rating and the loan is placed in Stage 1. Eighteen months later, the manufacturing sector enters a sustained downturn and the borrower's internal credit score falls sharply, although every scheduled payment has been made on time. How should the bank classify and provision for this loan?

**Solution:**
At origination, the loan sits in **Stage 1** ($12$-month ECL). At Month $18$, despite zero overdue payments, the sharp drop in internal credit score amid a sustained sector downturn constitutes **Significant Increase in Credit Risk (SICR)** relative to origination. The bank must reclassify the loan to **Stage 2** and provision using **Lifetime ECL** over the remaining $3.5$ years, while continuing to recognise interest revenue on the gross carrying amount. $\blacksquare$

### Real-World Illustration & Modelling Challenges

Disclosures from **Bajaj Finance Limited's Annual Report** demonstrate the empirical cliff effect via the **ECL coverage ratio** ($\text{Impairment Allowance} / \text{Gross Loan Balance}$):

- **Stage 1:** $\approx \text{₹}3{,}02{,}000$ crore gross loans, $\approx \text{₹}2{,}700$ crore allowance $\implies \mathbf{0.89\%}$ coverage ($\approx 97\%$ of the book).
- **Stage 2:** ₹$5{,}083$ crore gross loans, ₹$1{,}677$ crore allowance $\implies \mathbf{\approx 33\%}$ coverage.
- **Stage 3:** ₹$3{,}677$ crore gross loans, ₹$1{,}957$ crore allowance $\implies \mathbf{53\%}$ coverage.

Operationalising IFRS 9 creates three core modelling challenges: (1) **calibrating scientific SICR thresholds** (balancing false negatives against premature cliff-effect spikes), (2) **estimating multi-year lifetime $\text{PD}_t$, $\text{LGD}_t$, and $\text{EAD}_t$ term structures** across cycles, and (3) determining the **behavioural lifetime** of **perpetual revolving credit facilities** (credit cards and working-capital lines lacking fixed contractual maturity).

## Forward-Looking Information and Macroeconomic Scenarios

> [!theorem] The Three Statutory Requirements of IFRS 9.5.5.17
> An entity's ECL measurement must simultaneously reflect:
> 1. **An unbiased and probability-weighted amount** evaluated across multiple possible outcomes (prohibiting reliance on a single "most likely" forecast).
> 2. **The time value of money**, discounted at the loan's fixed **original effective interest rate**.
> 3. **Reasonable and supportable information** available without undue cost or effort regarding past events, current conditions, and macroeconomic forecasts.

Evaluating multiple weighted scenarios (e.g., **Base**, **Upside**, **Downside**) is mathematically required because credit loss is a convex, asymmetric function of macroeconomic stress (by Jensen's inequality, $\mathbb{E}[\text{ECL}(M)] > \text{ECL}(\mathbb{E}[M])$—e.g., losses of ₹$0.5$, ₹$1.0$, and ₹$4.5$ crore at $25\%/50\%/25\%$ weights average to ₹$1.75$ crore rather than the ₹$1.0$ crore modal outcome). Keeping $r_{\text{EIR}}$ fixed prevents market interest-rate shifts from distorting credit allowances on fixed-rate loans. Macroeconomic downturns simultaneously raise forward-looking $\text{PD}$, $\text{LGD}$, and $\text{EAD}$ and align directly with enterprise **Internal Capital Adequacy Assessment Process (ICAAP)** and regulatory stress testing under risk-committee sign-off.

> [!example] Example: Applying IFRS 9.5.5.17 to a Retail Mortgage Portfolio
> A bank is estimating ECL for its retail mortgage portfolio and must demonstrate full compliance with IFRS 9.5.5.17. How should it structure the calculation?

**Solution:**
1. **Unbiased and probability-weighted:** Construct multiple distinct macroeconomic scenarios (e.g., Base $50\%$, Upside $20\%$, Downside $30\%$), compute scenario-specific PD, LGD, and ECL outputs separately, and take the probability-weighted average to capture nonlinear tail losses.
2. **Time value of money:** Discount projected annual shortfalls under each scenario back to the reporting date using each mortgage's fixed **original effective interest rate**.
3. **Reasonable and supportable forward-looking data:** Anchor macro trajectories to verifiable external sources (central bank GDP, rate, and unemployment projections) available without undue cost or effort. $\blacksquare$

> [!example] Example: Forward-Looking Sector Downgrade Triggering Stage Migration
> Return to the $3$-year, $\$100$ loan paying $10\%$ annual interest from our earlier ECL example (where origination Stage 1 $12$-month ECL was $\$0.0550$ and discounted Lifetime ECL across three years was $\$0.2056$). Twelve months after origination, the borrower has missed zero payments, but updated macroeconomic forecasts reveal a weakening outlook for the borrower's industry. How does the provision change?

**Solution:**
Even with zero missed payments, the deteriorated forward-looking sector outlook triggers **SICR** relative to origination, reclassifying the loan from Stage 1 to **Stage 2** and increasing the required provision from **$\$0.0550$ to $\$0.2056$**. $\blacksquare$

> [!example] Example: Quantifying a Macroeconomic Shock on a Corporate Loan
> Consider a $3$-year corporate loan with principal ($\text{EAD}$) of $\$100$ and an original effective interest rate of $5\%$.
> - **At origination (Stage 1):** The economic outlook is stable, with Year 1 $\text{PD} = 1.5\%$ and $\text{LGD} = 40\%$.
> - **After $12$ months:** Every payment has arrived on schedule, but macroeconomic forecasts deteriorate sharply—sector unemployment surges to $8\%$ and GDP growth drops to $0.5\%$—triggering Stage 2 migration over the remaining two years (Years 2 and 3). Under the updated forward-looking forecasts, Year 2 has $\text{PD} = 4\%$ and $\text{LGD} = 50\%$, while Year 3 has $\text{PD} = 3\%$ and $\text{LGD} = 50\%$.
>
> Compute the initial Stage 1 ECL and the revised Stage 2 Lifetime ECL (discounting at the fixed $5\%$ EIR, using $t = 2$ and $t = 3$ discount exponents as in the lecture derivation), and determine the percentage increase in required provisions.

**Solution:**
1. **Origination (Stage 1, $12$-month ECL):**
   $$
   \text{Loss}_1 = 0.015 \times 0.40 \times \$100 = \$0.60 \implies \text{ECL}_{\text{Stage 1}} = \frac{\$0.60}{1.05} \approx \$0.571
   $$
2. **Month 12 Reclassification (Stage 2, Lifetime ECL over Years 2 and 3):**
   $$
   \begin{aligned}
   \text{Loss}_2 &= 0.04 \times 0.50 \times \$100 = \$2.00, & \text{PV}(\text{Loss}_2) &= \frac{\$2.00}{(1.05)^2} \approx \$1.81 \\
   \text{Loss}_3 &= 0.03 \times 0.50 \times \$100 = \$1.50, & \text{PV}(\text{Loss}_3) &= \frac{\$1.50}{(1.05)^3} \approx \$1.30
   \end{aligned}
   $$
   *(Following the lecture derivation using $t = 2, 3$; discounting relative to Month 12 using exponents $1, 2$ would yield an even larger jump.)* Summing gives $\text{ECL}_{\text{Stage 2}} = \$1.81 + \$1.30 = \$3.11$.
3. **Provision Expansion:**
   $$
   \frac{3.11 - 0.571}{0.571} \times 100\% \approx 445\%
   $$
   Combined Stage 2 migration and stressed PD/LGD forecasts produce a **$445\%$ surge** in required provisions despite spotless payment history. $\blacksquare$

## AI and Machine Learning in IFRS 9 ECL Pipelines

Banks operationalise quarterly IFRS 9 workflows across large loan books using: (1) **XGBoost/gradient-boosted SICR classifiers** outputting calibrated migration scores in $[0, 1]$; (2) **survival analysis and Cox proportional hazard models** generating macro-conditioned $\text{PD}_t$ term structures; (3) **non-linear macro-to-credit scenario ensembles**; (4) **NLP early-warning pipelines** scanning filings, board minutes, and **hawkish** central bank policy statements (signalling interest-rate hikes) for qualitative triggers like **covenant waivers**; and (5) **explainability and governance overlays** maintaining auditability for risk committees and external auditors.

> [!summary] Key Takeaways: IFRS 9 ECL Framework
> - IFRS 9 replaced IAS 39's incurred-loss model with day-one discounted $\text{ECL} = \sum_{t=1}^{H} \frac{\text{PD}_t \times \text{LGD}_t \times \text{EAD}_t}{(1 + r_{\text{EIR}})^t}$.
> - Loans migrate across **Stage 1** ($12$-month ECL, gross interest), **Stage 2** (SICR without missed payments, Lifetime ECL, gross interest), and **Stage 3** (defaulted, Lifetime ECL, **net** interest), generating the **cliff effect**.
> - **IFRS 9.5.5.17** requires unbiased probability-weighted multi-scenario estimates, discounting at the fixed **original EIR**, and supportable forward-looking macro data aligned with ICAAP.

---

# 10.3 Credit Value Adjustment (CVA) and Integration with Market Risk

On the **trading book** (derivatives and securities actively traded and marked to market daily, distinct from the **banking book** of held-to-maturity loans), textbook models compute a **clean (default-free) fair value** $f_0$. **Credit Value Adjustment (CVA)** bridges IFRS 9's expected-loss logic onto derivatives by deducting the market price of counterparty default risk directly from $f_0$ as a dynamic valuation **haircut** (here a downward price adjustment, distinct from a collateral valuation haircut).

## Concept, Formulation, and Inputs of CVA

> [!abstract] Definition: Credit Value Adjustment (CVA)
> **Credit Value Adjustment (CVA)** is a derivatives dealer's estimate of the present value of expected loss from a counterparty's future default, computed separately for each counterparty holding **bilaterally cleared** (settled directly rather than via a central clearing house), uncollateralised, or partially collateralised OTC derivatives.

Because CVA adjusts mark-to-market book value daily, **an increase in CVA reduces trading P&L and a decrease raises P&L** (e.g., if CVA on a $\$10$ million clean portfolio jumps from $\$0.4$ million to $\$0.7$ million, the dealer records an immediate $\$0.3$ million trading loss). Partitioning the longest maturity $T$ of the netting set into $N$ buckets $[t_{i-1}, t_i]$ with default assumed at each midpoint yields the valuation formula:

> [!theorem] Discrete-Time CVA Valuation Formula
> Across discrete intervals $i = 1, 2, \dots, N$ spanning $[0, T]$:
> $$
> \text{CVA} = \sum_{i=1}^{N} (1 - R)\, q_i\, v_i
> $$
> where $R$ is the anticipated **recovery rate** (so $1 - R$ is loss severity), $q_i$ is the **risk-neutral probability** of counterparty default during $[t_{i-1}, t_i]$, and $v_i$ is the **present value of expected net exposure** at the midpoint of interval $i$.

### Why Risk-Neutral Default Probabilities ($q_i$)?

Unlike Week 9 ratings or IFRS 9 historical PDs, CVA requires **risk-neutral default probabilities $q_i$** implied by market credit spreads rather than real-world default frequencies. Because real investors demand a **credit risk premium** above historical loss rates for systemic default clustering, no-arbitrage pricing embeds that risk aversion into risk-neutral probabilities so discounted expected payoffs match market CDS and bond prices—ensuring consistency between CVA, $f_0$, and market hedge costs.

Using a counterparty's traded **credit spread** $s_i$ (in **basis points**, $1\text{ bp} = 0.0001$, from corporate bond yields or **CDS** insurance premiums; note *spread* here is a credit spread, distinct from a dealer's bid-ask spread), the no-arbitrage **credit triangle** relates spread to **hazard rate** $\lambda_i$:

$$
\lambda_i = \frac{s_i}{1 - R}
$$

Under exponential survival $S(t_i) = e^{-\lambda_i t_i}$ (with $S(0) = 1$), the interval default probability is:

$$
q_i = S(t_{i-1}) - S(t_i) = e^{-\lambda_{i-1} t_{i-1}} - e^{-\lambda_i t_i}
$$

> [!example] Example: Deriving the Hazard Rate and Survival Probability from a Credit Spread
> A counterparty's $3$-year credit spread is quoted at $150\text{ basis points}$ ($1.5\%$), and the assumed recovery rate is $R = 40\%$. Calculate (a) the implied constant hazard rate $\lambda$, (b) the probability that the counterparty survives to Year 3, and (c) the cumulative probability of default by Year 3.

**Solution:**
With $s = 0.015$ and $1 - R = 0.60$:

- **(a) Hazard rate:** $\lambda = \dfrac{0.015}{1 - 0.40} = 0.025$ ($2.5\%$ per year).
- **(b) Survival to Year 3:** $S(3) = e^{-0.025 \times 3} = e^{-0.075} \approx 0.9277$ ($92.77\%$).
- **(c) Cumulative PD by Year 3:** $\text{PD}(0, 3) = 1 - S(3) = 1 - 0.9277 = 0.0723$ ($7.23\%$). $\blacksquare$

### Estimating Discounted Expected Exposure ($v_i$)

For multi-trade netting sets, $v_i$ comes from Monte Carlo simulation (Section 10.1), explicitly incorporating CSA collateral rules and a **cure period**—the operational/legal lag between missed margin and portfolio close-out during which market prices continue moving without fresh collateral. For a standalone forward contract, $\max(V_t, 0)$ matches a **call option** payoff and admits an analytical option-pricing solution for $v_i$.

> [!example] Example: Calculating CVA on a Gold Forward Contract
> A bank enters into a $2$-year forward contract to buy $1\text{ million}$ ounces of gold from a mining company at a delivery price of $\$1{,}500$ per ounce. The current $2$-year forward price of gold is $\$1{,}600$ per ounce. The risk-neutral probability of the mining company defaulting is $q_1 = 2\%$ during Year 1 and $q_2 = 3\%$ during Year 2 (with defaults assumed to occur at the midpoint of each year). The risk-free interest rate is $5\%$ per annum (continuous compounding), the anticipated recovery rate is $R = 30\%$, and gold forward-price volatility is $20\%$.
>
> Using the option-pricing formula for a forward contract's exposure, the present values of expected exposure per ounce at the midpoints of Year 1 and Year 2 work out to $v_1 = \$132.38$ and $v_2 = \$186.65$. Calculate the contract's CVA, its clean no-default value, and its CVA-adjusted fair value.

**Solution:**
1. **CVA per ounce** ($1 - R = 0.70$, $q_1 = 0.02$, $q_2 = 0.03$, $v_1 = 132.38$, $v_2 = 186.65$):
   $$
   \begin{aligned}
   \text{CVA} &= (1 - 0.30)(0.02 \times 132.38 + 0.03 \times 186.65) \\
   &= 0.70 \times (2.6476 + 5.5995) = 0.70 \times 8.2471 \approx \$5.77 \text{ per ounce}
   \end{aligned}
   $$
   *(Across $1\text{ million}$ ounces, total CVA $= \$5.77$ million.)*
2. **Clean (No-Default) Value $f_0$:**
   $$
   f_0 = (1{,}600 - 1{,}500)\, e^{-0.05 \times 2} = 100 \times 0.9048 = \$90.48 \text{ per ounce}
   $$
3. **CVA-Adjusted Fair Value $f_0^*$:**
   $$
   f_0^* = f_0 - \text{CVA} = \$90.48 - \$5.77 = \$84.71 \text{ per ounce}
   $$
   Counterparty default risk applies a $6.4\%$ valuation haircut to the forward. $\blacksquare$

### Dynamic Revaluation and Common Pitfalls

CVA is revalued daily: if a counterparty's $5$-year spread widens from $50\text{ bps}$ to $120\text{ bps}$, higher $\lambda_i$ and $q_i$ immediately raise CVA (e.g., $\$5$ million $\to \$8$ million), booking an instant $\$3$ million P&L loss.

> [!warning] Common CVA Misconceptions
> 1. **"CVA is negligible for AAA-rated counterparties."** False: $\text{CVA} = \sum (1 - R) q_i v_i$ scales with exposure $v_i$; large, long-dated uncollateralised exposures to AAA entities still generate material CVA.
> 2. **"Recovery rates are always fixed at $50\%$."** False: $R$ varies substantially by legal jurisdiction, **debt seniority**, and collateral—and affects both $(1 - R)$ directly and $\lambda_i = s_i / (1 - R)$.

## Impact on Derivative Pricing and Incremental CVA

> [!theorem] CVA-Adjusted Derivative Valuation
> Including counterparty default risk reduces clean fair value $f_0$ by CVA:
> $$
> f_0^* = f_0 - \text{CVA}
> $$

Dealers quote prices across a **bid-ask spread** (buying at the lower *bid*, selling at the higher *ask*). When a client with an existing ISDA netting set requests a new trade, the dealer prices **incremental CVA** ($\text{CVA}_{\text{with new trade}} - \text{CVA}_{\text{existing}}$) rather than standalone CVA:

- **Positively Correlated Trade:** Amplifies net portfolio exposure, generating high positive incremental CVA and a **wider bid-ask spread**.
- **Negatively Correlated (Offsetting) Trade:** Nets against existing positions, lowering net exposure and yielding **negative incremental CVA**—allowing a **tighter, more competitive bid-ask spread**.

> [!example] Example: Incremental CVA on a New Foreign Currency Forward
> A dealer already holds an outstanding $5$-year foreign currency forward in which a corporate counterparty is **buying** the currency. The counterparty now approaches the dealer to execute a new $3$-year forward on the same currency. Explain how incremental CVA and the dealer's pricing quote differ if the client wants to (a) buy the currency again versus (b) sell the currency.

**Solution:**
The dealer holds the opposite leg (short the foreign currency on the $5$-year trade). Both trades sit in the same ISDA netting set:

- **(a) Client buys again (positive correlation):** Both dealer shorts move in the same direction, expanding net exposure and raising portfolio CVA (e.g., $\$200{,}000 \to \$500{,}000$, $+\$300{,}000$ incremental CVA), so the dealer quotes a **wider bid-ask spread**.
- **(b) Client sells (negative correlation):** The dealer's new long offsets its existing short under netting, shrinking net exposure and reducing portfolio CVA (e.g., $\$500{,}000 \to \$200{,}000$), so the dealer quotes a **narrower, more competitive bid-ask spread**. $\blacksquare$

## CVA Greeks, Hedging, and the Link to Market Risk (CVA VaR)

CVA behaves like a complex hybrid derivative exposed simultaneously to: (1) counterparty **credit spreads** $s_i$ (shifting $q_i$), and (2) **underlying market variables** (shifting $v_i$). Dedicated **CVA desks** manage spread sensitivity using option-style **Greeks**:

- **CVA Delta ($\Delta_{\text{CVA}}$):** First partial derivative of CVA with respect to a $+1\text{ bp}$ parallel shift in the counterparty's credit spread curve.
- **CVA Gamma ($\Gamma_{\text{CVA}}$):** Second partial derivative (convexity) measuring how $\Delta_{\text{CVA}}$ changes under larger spread moves.

Because wider credit spreads increase CVA and reduce P&L, a CVA desk is effectively **short credit risk**. Desks hedge dynamically by **buying CDS protection** (single-name CDS or proxy credit index CDS) and rebalancing continuously as $\Delta_{\text{CVA}}$ varies with $\Gamma_{\text{CVA}}$ and underlying market movements.

### The Bridge to Market Risk Capital: Basel III CVA VaR

During the **2008 global financial crisis**, most derivatives credit losses stemmed from **mark-to-market CVA P&L swings** as spreads widened rather than actual defaults. **Basel III's advanced approach** therefore introduced **CVA VaR** inside **trading-book market risk capital**: a **$10$-day, $99\%$ Value at Risk** charge measuring potential mark-to-market CVA losses caused specifically by **credit spread movements** via $\Delta_{\text{CVA}}$ and $\Gamma_{\text{CVA}}$ (excluding underlying market-rate/FX volatility driving $v_i$). For instance, with $\Delta_{\text{CVA}} = \$200{,}000/\text{bp}$ and a $10$-day, $99\%$ spread shock of $100\text{ bps}$, first-order $\text{CVA VaR} = \$200{,}000 \times 100 = \$20\text{ million}$.

## Wrong-Way Risk and Debit Value Adjustment (DVA)

### Wrong-Way Risk (WWR) and the Basel Alpha ($\alpha$) Multiplier

Factoring $\mathbb{E}[\text{Loss}_i] \propto q_i v_i$ implicitly assumes $\operatorname{Cov}(\text{Exposure}_i, \text{Default}_i) = 0$. When $\operatorname{Cov} > 0$, independent CVA systematically underestimates true expected loss.

> [!abstract] Definition: Wrong-Way Risk (WWR)
> **Wrong-Way Risk (WWR)** arises when there is **positive dependence** between a dealer's exposure to a counterparty and that counterparty's default probability—exposure is largest precisely when default is most likely (e.g., buying CDS protection from a dealer whose solvency deteriorates simultaneously when credit spreads widen).

Because joint default-exposure crisis correlations are difficult to calibrate, Basel scales independent CVA by a multiplicative **alpha ($\alpha$) multiplier**:

$$
\text{CVA}_{\text{WWR}} = \alpha \times \text{CVA}_{\text{independent}}
$$

- **Without an approved internal WWR model:** Fixed regulatory default **$\alpha = 1.4$** ($40\%$ uplift).
- **With a regulator-approved internal WWR model:** Internally estimated $\alpha$ subject to a **strict regulatory floor of $\alpha = 1.2$**.

> [!example] Example: Applying the Basel Wrong-Way Risk Alpha Multiplier
> A dealer's standard model—assuming independence between exposure and default probability—produces a baseline CVA of $\$2.0$ million for a counterparty.
> 1. What wrong-way-risk-adjusted CVA must the dealer report if it has no approved internal wrong-way risk model?
> 2. How much CVA charge does it save if it obtains regulatory approval for an internal model estimating $\alpha$ at the regulatory floor of $1.2$?

**Solution:**
1. **No approved internal model ($\alpha = 1.4$):** $\text{CVA}_{\text{WWR}} = 1.4 \times \$2.0\text{ million} = \$2.8\text{ million}$.
2. **Approved internal model at floor ($\alpha = 1.2$):** $\text{CVA}_{\text{WWR}} = 1.2 \times \$2.0\text{ million} = \$2.4\text{ million}$.

Internal model approval reduces the WWR-adjusted CVA charge by $\$2.8\text{ million} - \$2.4\text{ million} = \$400{,}000$. $\blacksquare$

### Debit Value Adjustment (DVA)

> [!abstract] Definition: Debit Value Adjustment (DVA)
> **Debit Value Adjustment (DVA)** is the bilateral counterpart to CVA: the counterparty's expected loss from the **dealer's own default**, computed symmetrically using the dealer's own credit spreads and negative portfolio exposures ($V_t < 0$). Because it represents an expected reduction in the dealer's liability payouts, DVA is **added back** to book value:
> $$
> \text{Book Value of Derivatives Portfolio} = f_{\text{no default}} - \text{CVA} + \text{DVA}
> $$

Adding DVA implies that widening of the dealer's *own* credit spread raises DVA and increases reported book value (since Party A's CVA equals Party B's DVA, ensuring bilateral price symmetry).

## AI, Machine Learning, and the Unified Intraday CVA Pipeline

Full Monte Carlo computation of CVA, $\Delta_{\text{CVA}}$, $\Gamma_{\text{CVA}}$, incremental CVA, and CVA VaR takes hours. Intraday trading pipelines combine: (1) **ML/DL surrogates** predicting CVA and Greeks in milliseconds; (2) **peer-based proxy hazard rate** models for counterparties lacking liquid CDS; (3) **Adjoint Algorithmic Differentiation (AAD)** (reverse-mode automatic differentiation) for rapid vector sensitivity computation; (4) **clustering** to detect hidden WWR; and (5) **generative scenario engines**, anomaly detection, and periodic exact-Monte-Carlo benchmarking. End-to-end, a client quote request triggers millisecond surrogate incremental CVA $\to$ bid-ask quote $\to$ execution exposure update $\to$ $\Delta_{\text{CVA}}$ and CDS hedge execution $\to$ CVA VaR update $\to$ governance validation.

> [!summary] Key Takeaways: CVA and Market Risk Integration
> - $\text{CVA} = \sum_{i=1}^N (1 - R)\, q_i\, v_i$ and $f_0^* = f_0 - \text{CVA}$, using **risk-neutral** $q_i$ implied from credit spreads ($\lambda_i = s_i / (1 - R)$) and Monte Carlo discounted expected net exposure $v_i$ incorporating CSAs and the **cure period**.
> - **Incremental CVA** inside ISDA netting sets widens spreads on positively correlated trades and tightens spreads on offsetting trades.
> - Desks dynamically hedge **$\Delta_{\text{CVA}}$** and **$\Gamma_{\text{CVA}}$** with CDS, capitalised under Basel III **$10$-day, $99\%$ CVA VaR**; **WWR** ($\alpha = 1.4$ default, $1.2$ internal floor) and **DVA** ($f_{\text{no default}} - \text{CVA} + \text{DVA}$) complete bilateral valuation.

---

# 10.4 Experiential Learning Lab: CVA Surrogate Modelling Under Systemic Stress

## Business Motivation and Experimental Setup

During regulatory **stress testing** across tens of thousands of crisis scenarios, running a full Monte Carlo **CVA/XVA engine** (**XVA** denotes the family of derivative valuation adjustments including CVA and DVA) is computationally prohibitive. The Week 10 Experiential Learning Lab (`Lab_CVA_SurrogateModelling.ipynb`) evaluates training supervised surrogates $\hat{f}(\mathbf{x}) \approx f(\mathbf{x})$ under normal markets and exposes the resulting **model risk** under systemic stress across two datasets:

1. **Calibration Set (`cva_model_calibration_set.csv`):** $5{,}000$ labelled observations with `monte_carlo_engine_cva` (mean $= 3{,}340.21$, SD $= 6{,}198.45$, median $= 1{,}540.10$, range $[15.80,\, 107{,}268.10]$—strongly right-skewed). Crucially, `systemic_stress_flag == 0.0` for all $5{,}000$ rows.
2. **Stress-Test Grid (`cva_stress_test_scenarios.csv`):** $40{,}000$ unlabelled systemic stress scenarios.

| Feature Category | Feature Name | Calibration Mean | Calibration Range $[\min, \max]$ |
| :--- | :--- | :---: | :---: |
| **Portfolio / Counterparty** | `net_notional` | $1.65 \times 10^7$ | $[2.19 \times 10^5,\, 4.50 \times 10^8]$ |
| **Portfolio / Counterparty** | `num_trades_in_netting_set` | $20.08$ | $[1,\, 39]$ |
| **Portfolio / Counterparty** | `effective_maturity_years` | $3.27$ | $[0.25,\, 10.00]$ |
| **Portfolio / Counterparty** | `counterparty_rating_rank` | $3.03$ | $[0,\, 6]$ |
| **Mitigants** | `netting_benefit_pct` | $0.40$ | $[0.05,\, 0.90]$ |
| **Mitigants** | `collateral_coverage_pct` | $0.50$ | $[0.01,\, 0.99]$ |
| **Market / Macro** | `credit_spread_index_bps` | $99.74$ | $[50.00,\, 156.00]$ |
| **Market / Macro** | `equity_vol_index_pct` | $17.96$ | $[8.00,\, 31.50]$ |
| **Market / Macro** | `base_rate_pct` | $6.50$ | $[2.35,\, 10.41]$ |
| **Regime Indicator** | `systemic_stress_flag` | $0.00$ | $[0.0,\, 0.0]$ |

## Part I: Training and Comparing ML/DL Surrogate Regressors

Using a $75\% / 25\%$ train-test split (`random_state=100`), three regressors are fitted to `monte_carlo_engine_cva`:

- **Random Forest Regressor:** $400$ trees, `max_depth=10`.
- **XGBoost Regressor:** $700$ trees, `max_depth=6`, `learning_rate=0.04`, `subsample=0.9`, `colsample_bytree=0.9`.
- **Neural Network (MLP) Pipeline:** `StandardScaler` (required for features spanning ten orders of magnitude) + `MLPRegressor` with layers `(64, 32)`, `alpha=1e-4`, early stopping (`n_iter_no_change=30`, `max_iter=3000`).

| Surrogate Model | Test $R^2$ | Test MAE | Test RMSE |
| :--- | :---: | :---: | :---: |
| **Random Forest** | **$0.945$** | $592.7$ | **$1{,}473.1$** |
| **Neural Network (MLP)** | $0.907$ | $556.3$ | $1{,}914.5$ |
| **XGBoost** | $0.890$ | **$461.1$** | $2{,}082.3$ |

Random Forest achieves the highest $R^2$ ($0.945$) and lowest RMSE ($1{,}473.1$), while XGBoost attains the lowest MAE ($461.1$) yet worst RMSE ($2{,}082.3$) and $R^2$ ($0.890$) because squared-error metrics penalise extreme right-tail misses far more heavily than $L_1$ error. A predicted-versus-actual scatter plot confirms tight alignment along the $45^\circ$ line within the calm calibration domain.

## Part II: Scaling Up to Systemic Stress Testing

Scoring the $40{,}000$ stress scenarios with the trained Random Forest produces:
- **Base Case (Calibration Test Set) Predicted CVA:** Mean $= 3{,}352$.
- **Systemic Stress Grid Predicted CVA:** Mean $= 4{,}107$, $p_{95} = 14{,}300$, $p_{99} = 31{,}779$.

The stressed mean rises by only **$22.5\%$** ($\frac{4{,}107 - 3{,}352}{3{,}352}$), which is implausibly small given that doubling spreads roughly doubles $\lambda_i$ while higher volatility simultaneously expands $v_i$.

## Part III: Model Risk Analysis — The Extrapolation Failure Mode

Auditing stress-grid feature support against `X_train` reveals the cause:

| Stress-Sensitive Risk Factor | Training Range (`X_train`) | Stress Grid Range | Share of Stress Scenarios Outside Training Range |
| :--- | :---: | :---: | :---: |
| `credit_spread_index_bps` | $[50.0,\, 156.0]$ | $[64.3,\, 285.0]$ | **$81.3\%$** |
| `equity_vol_index_pct` | $[8.0,\, 31.5]$ | $[8.0,\, 74.5]$ | **$71.0\%$** |

> [!warning] Structural Failure Mode: Tree-Based Surrogates Cannot Extrapolate
> **$81.3\%$** of stress scenarios exceed the training `credit_spread_index_bps` ceiling ($156\text{ bps}$, reaching $285\text{ bps}$), **$71.0\%$** exceed `equity_vol_index_pct` ($31.5\%$, reaching $74.5\%$), and `systemic_stress_flag` was identically $0$ in training. Because axis-aligned decision trees assign piecewise-constant leaf averages, any input beyond the outermost training split collapses onto the boundary leaf and **flattens out**, systematically **underestimating extreme tail CVA** without raising any software error.

Production remediation and model risk governance require:
1. **Out-of-Domain Detection & Fallback Routing:** Enrich training data with historical and synthetic crisis regimes so stressed inputs become interpolations, paired with runtime out-of-domain detectors routing out-of-hull scenarios back to the exact Monte Carlo engine.
2. **Model Risk Committee Validation:** Document training-domain boundaries, benchmark surrogates against exact Monte Carlo subsamples inside the stressed tail, monitor feature drift, and maintain fallback protocols.
3. **Extrapolation Risk vs. In-Domain Sanity Checks:** Analytical benchmarks (e.g., the gold forward formula) verify Monte Carlo implementation within assumed dynamics, whereas out-of-distribution extrapolation failure is undetectable from in-domain $R^2$ without explicit support audits.

> [!summary] Key Takeaways: CVA Surrogate Modelling Lab
> - Within the calm calibration set ($5{,}000$ obs), Random Forest ($R^2 = 0.945$, RMSE $= 1{,}473.1$), MLP ($R^2 = 0.907$), and XGBoost ($R^2 = 0.890$, MAE $= 461.1$) closely replicate Monte Carlo CVA.
> - Across the $40{,}000$-scenario stress grid, $81.3\%$ of spreads and $71.0\%$ of volatilities exceed training bounds; tree ensembles flatten at boundary leaves and severely understate stressed tail CVA, requiring crisis training enrichment and exact-engine fallback routing.

While Week 10 priced and provisioned credit exposures retained on the bank's balance sheet, **Week 11 (Securitisation of Loan Portfolios)** examines how banks transfer credit risk off the balance sheet entirely via loan sales, credit derivatives, and tranched securitisation.

---

# Skeleton Index

## 10.1 Counterparty Credit Risk Fundamentals & Exposure Measurement

### Definition and Characteristics vs. Traditional Credit Risk

**Core Concepts, Mechanisms & Derivative Categories**
- Define an over-the-counter (OTC) derivative, distinguish it from an exchange-traded contract, and explain the role of a dealer.
- Define Counterparty Credit Risk (CCR) and contrast the exposure mechanics of an uncollateralised corporate loan with those of an uncollateralised interest rate swap (IRS).
- Explain the concepts of notional principal, mark-to-market (MtM) value, asset versus liability status, in-the-money versus out-of-the-money states, and replacement cost.
- Explain why a derivative with negative mark-to-market value generates zero credit loss (rather than a gain) upon counterparty default, referring to the role of the defaulting party's estate and liquidator.
- Define a forward contract, clarify the directional meanings of long and short positions, distinguish the two layers of risk inside a forward contract, and illustrate how credit risk switches sides in an interest rate swap as floating rates move.
- Evaluate the practice of treating a derivative's notional principal as its credit exposure.
- Explain how an option's payoff structure and upfront premium differ from those of a forward contract, then classify derivatives into the three structural exposure categories from the dealer's perspective and identify which category requires continuous bilateral modelling.
- **Example: Why Derivatives Exposure Is Uncertain:** Compare a $\$10$ million, $5$-year uncollateralised corporate loan with a $\$10$ million notional, $5$-year uncollateralised interest rate swap, both executed with the same counterparty. How does the bank's credit exposure behave over time in each case?

### Risk Mitigation: Netting Agreements and Collateralisation

**ISDA Close-Out Netting & Collateral (CSA)**
- Explain the mechanism of bankruptcy "cherry-picking" in a multi-trade derivatives portfolio without a netting agreement.
- Explain how an ISDA Master Agreement and enforceable close-out netting eliminate cherry-picking, and distinguish between gross and net exposure.
- State the mathematical expressions for bilateral counterparty exposure without netting and with enforceable netting, compare their relative magnitudes, and interpret both formulas in terms of options.
- **Example: The Effect of Netting on a Swap Portfolio:** A bank holds three swap transactions outstanding with a single counterparty, with current mark-to-market values to the bank of $+\$24$ million, $-\$17$ million, and $+\$8$ million. Calculate the bank's credit exposure to this counterparty (a) without a netting agreement and (b) with a legally enforceable ISDA netting agreement.
- Compare end-of-day batch netting with progressive intraday exposure monitoring, referencing high-volume desks and counterparty credit limits.
- Explain the mechanism of a Credit Support Annex (CSA)—including collateral eligibility, posting thresholds, and daily repricing/margining—and clarify the different meanings of the overloaded term *margin* in finance.

### Exposure Measurement: Current Exposure and Potential Future Exposure (PFE)

**CE, PFE & Credit Equivalent Amount**
- Define Current Exposure (CE) and Potential Future Exposure (PFE), and determine whether a derivative with negative current mark-to-market value can still carry positive regulatory exposure and capital requirements.
- Explain why derivatives were historically classified as off-balance-sheet items and describe the purpose of the Add-On Approach introduced under the 1988 BIS Accord.
- State the single-contract Credit Equivalent Amount (CEA) formula, recall the two risk drivers governing the regulatory add-on matrix, and reproduce the add-on factor table across remaining maturity buckets and asset classes (Interest Rate, FX and Gold, Equity, Other Commodities).
- Explain the role of loss-absorbing regulatory capital and trace how CEA converts into Risk-Weighted Assets (RWA) and a required capital charge across counterparty types and Basel capital ratios.
- **Example: Current Exposure, Credit Equivalent Amount, and Capital Charge:** A bank has entered into a $\$100$ million notional interest rate swap with a remaining maturity of $4$ years. The current mark-to-market value of the swap to the bank is $\$2.0$ million. (1) Compute the Current Exposure, PFE add-on amount, and Credit Equivalent Amount. (2) Calculate Risk-Weighted Assets if the counterparty is (a) a corporation with a risk weight of $0.5$ (and compute the required capital under an $8\%$ capital ratio), and (b) an OECD bank with a risk weight of $0.2$.

**Recognising Netting in Regulatory Exposure: The Net Replacement Ratio (NRR)**
- Define the Net Replacement Ratio (NRR), state the regulatory formula for the net Credit Equivalent Amount under enforceable netting, and interpret the economic rationale behind the boundary cases of the add-on weighting factor.
- **Example: How Netting Shrinks the Credit Equivalent Amount:** A bank holds a portfolio of three derivatives with one corporate counterparty (all monetary values in millions of dollars): a $3$-year interest rate swap (principal $1{,}000$, current value $-60$, add-on $5$), a $6$-year FX forward (principal $1{,}000$, current value $+70$, add-on $75$), and a $9$-month equity option (principal $500$, current value $+55$, add-on $30$). Compare the Credit Equivalent Amount without netting and with an enforceable netting agreement.

**Dynamic PFE: Monte Carlo Simulation, Peak Exposure, and Product Profiles**
- Contrast the limitations of the static regulatory add-on matrix with dynamic Monte Carlo exposure simulation, and define Expected Exposure (EE) and Peak Exposure (Dynamic PFE), noting the typical tail percentile used for Peak Exposure.
- Explain the mechanics of a currency swap relative to an interest rate swap, define the diffusion and amortisation effects, and contrast the resulting expected exposure time profiles of both instruments.

### AI and Machine Learning in Counterparty Exposure Management

**Practical ML Applications**
- Explain the computational and operational bottlenecks of counterparty exposure management and describe how neural network surrogates, gradient boosting, NLP, anomaly detection, clustering, reinforcement learning (accounting for collateral funding costs), and live dashboards address them.

## 10.2 Expected Credit Loss (ECL) Framework Under IFRS 9

### From Incurred Loss (IAS 39) to Expected Credit Loss (IFRS 9)

**Accounting Regime Shift & Core Formula**
- Explain the accounting mechanism of a loan loss provision (impairment allowance) and trace its effect on a bank's Profit & Loss statement and balance sheet.
- Contrast the incurred loss model of IAS 39 (and traditional post-facto Non-Performing Asset provisioning regimes) with the forward-looking Expected Credit Loss (ECL) model of IFRS 9, citing the lessons of the 2008 global financial crisis.
- Define Expected Credit Loss (ECL), credit loss (cash shortfall), and the original effective interest rate (EIR) under IFRS 9.
- State the multi-period discounted ECL formula and define every component—$\text{PD}_t$, $\text{LGD}_t$, $\text{EAD}_t$ (addressing both drawn and undrawn credit lines), $r_{\text{EIR}}$, and the horizon $H$.

### The Three-Stage Impairment Model and the Cliff Effect

**Loan Staging & the Cliff Effect**
- Explain the distinction between gross carrying amount and net carrying amount, and define loan covenants and restructuring in the context of credit monitoring.
- Distinguish Stage 1, Stage 2, and Stage 3 assets under IFRS 9 across asset status and classification triggers (including Significant Increase in Credit Risk [SICR] and past-due status), ECL evaluation horizon, PD basis, and interest revenue recognition.
- Justify the rationale behind changing the interest-revenue recognition basis when a loan enters Stage 3.
- Explain the mechanism and P&L impact of the "cliff effect" during stage migration.
- **Example: 12-Month vs. Lifetime ECL and the Cliff Effect:** A bank holds a $3$-year loan of $\$100$ paying $10\%$ annual interest (original effective interest rate $r_{\text{EIR}} = 10\%$), with an end-of-year balance outstanding ($\text{EAD}$) of $\$110$ and a constant $\text{LGD}$ of $50\%$. The annual marginal PDs are $0.10\%$ in Year 1, $0.15\%$ in Year 2, and $0.20\%$ in Year 3 (giving cumulative PDs of $0.10\%$, $0.25\%$, and $0.45\%$). Compute both the $12$-month ECL (Stage 1) and the Lifetime ECL (Stage 2 / Stage 3) and quantify the cliff effect (following the lecture-table discounting convention where the Year 1 undiscounted figure serves directly as the $12$-month ECL benchmark and Years 2 and 3 are discounted at $10\%$ EIR).
- **Example: Identifying Stage Migration Under SICR:** A bank originates a $5$-year term loan to a manufacturing company. At origination, the borrower holds an investment-grade rating and the loan is placed in Stage 1. Eighteen months later, the manufacturing sector enters a sustained downturn and the borrower's internal credit score falls sharply, although every scheduled payment has been made on time. How should the bank classify and provision for this loan?

**Real-World Illustration & Modelling Challenges**
- Define the ECL coverage ratio and summarise the staging distribution and coverage progression observed in the Bajaj Finance Limited Annual Report case study.
- Explain the three core quantitative modelling challenges in IFRS 9 implementation: calibrating scientific SICR thresholds, estimating multi-year lifetime parameter curves, and modelling perpetual revolving credit facilities.

### Forward-Looking Information and Macroeconomic Scenarios

**IFRS 9.5.5.17 & Enterprise Risk Integration**
- State and explain the three concurrent statutory requirements of Section 5.5.17 of IFRS 9 for measuring Expected Credit Losses.
- Explain IFRS 9's stance on relying on a single "most likely" macroeconomic point forecast (including the mathematical role of nonlinear loss convexity) and its rule regarding keeping the original effective interest rate fixed versus updating it to current market rates.
- Trace how changing macroeconomic conditions simultaneously propagate through forward-looking $\text{PD}$, $\text{LGD}$, $\text{EAD}$, and stage classification.
- Define ICAAP (Internal Capital Adequacy Assessment Process) and describe how IFRS 9 scenario analysis integrates with ICAAP, enterprise stress testing, and risk-committee governance.
- **Example: Applying IFRS 9.5.5.17 to a Retail Mortgage Portfolio:** A bank is estimating ECL for its retail mortgage portfolio and must demonstrate full compliance with IFRS 9.5.5.17. How should it structure the calculation?
- **Example: Forward-Looking Sector Downgrade Triggering Stage Migration:** Return to the $3$-year, $\$100$ loan paying $10\%$ annual interest from the earlier ECL example (where origination Stage 1 $12$-month ECL was $\$0.0550$ and discounted Lifetime ECL across three years was $\$0.2056$). Twelve months after origination, the borrower has missed zero payments, but updated macroeconomic forecasts reveal a weakening outlook for the borrower's industry. How does the provision change?
- **Example: Quantifying a Macroeconomic Shock on a Corporate Loan:** Consider a $3$-year corporate loan with principal ($\text{EAD}$) of $\$100$ and an original effective interest rate of $5\%$. At origination (Stage 1), the economic outlook is stable, with Year 1 $\text{PD} = 1.5\%$ and $\text{LGD} = 40\%$. After $12$ months, every payment has arrived on schedule, but macroeconomic forecasts deteriorate sharply—sector unemployment surges to $8\%$ and GDP growth drops to $0.5\%$—triggering Stage 2 migration over the remaining two years (Years 2 and 3), with updated forecasts of Year 2 $\text{PD} = 4\%$, $\text{LGD} = 50\%$, and Year 3 $\text{PD} = 3\%$, $\text{LGD} = 50\%$. Compute the initial Stage 1 ECL and the revised Stage 2 Lifetime ECL (discounting at the fixed $5\%$ EIR using $t = 2$ and $t = 3$ discount exponents as in the lecture derivation), and determine the percentage increase in required provisions.

### AI and Machine Learning in IFRS 9 ECL Pipelines

**ML, Survival Analysis, NLP & Governance**
- Describe how gradient boosting classifiers, survival analysis / Cox proportional hazard models, macroeconomic time-series models and scenario ensembles, NLP early-warning pipelines (including detecting qualitative cues such as covenant waivers and hawkish central bank policy statements), and explainability / governance layers operationalise IFRS 9 ECL estimation.

## 10.3 Credit Value Adjustment (CVA) and Integration with Market Risk

### Concept, Formulation, and Inputs of CVA

**Discrete-Time CVA Formulation**
- Distinguish the banking book from the trading book, define clean (default-free) fair value, and clarify the overloaded financial term *haircut*.
- Define Credit Value Adjustment (CVA), note the scope of contracts to which it applies (including what *bilaterally cleared* means), and explain how daily movements in CVA affect a derivatives dealer's reported P&L.
- State the discrete-time CVA valuation formula, define each input ($R$, $q_i$, and $v_i$) along with the role of the netting set, and compare its mathematical structure to the IFRS 9 ECL formula.

**Why Risk-Neutral Default Probabilities ($q_i$)?**
- Distinguish risk-neutral default probabilities from real-world historical default rates (explaining the roles of the credit risk premium and no-arbitrage pricing), and justify which probability measure CVA requires.
- Define basis points, a traded credit spread $s_i$, and the protection-buyer/protection-seller mechanism of a Credit Default Swap (CDS); distinguish the overloaded term *spread* across credit spreads and bid-ask spreads.
- Derive the implied hazard rate $\lambda_i$, cumulative survival probability $S(t_i)$, and interval default probability $q_i$ from a counterparty's credit spread $s_i$ and assumed recovery rate $R$.
- **Example: Deriving the Hazard Rate and Survival Probability from a Credit Spread:** A counterparty's $3$-year credit spread is quoted at $150\text{ basis points}$ ($1.5\%$), and the assumed recovery rate is $R = 40\%$. Calculate (a) the implied constant hazard rate $\lambda$, (b) the probability that the counterparty survives to Year 3, and (c) the cumulative probability of default by Year 3.

**Estimating Discounted Expected Exposure ($v_i$)**
- Describe how discounted expected net exposure $v_i$ is computed using Monte Carlo simulation, explain why CSA collateral agreements require modelling an explicit **cure period**, and state why a standalone forward contract's exposure can be valued using an option-pricing formula.
- **Example: Calculating CVA on a Gold Forward Contract:** A bank enters into a $2$-year forward contract to buy $1\text{ million}$ ounces of gold from a mining company at a delivery price of $\$1{,}500$ per ounce. The current $2$-year forward price of gold is $\$1{,}600$ per ounce. The risk-neutral probability of the mining company defaulting is $q_1 = 2\%$ during Year 1 and $q_2 = 3\%$ during Year 2 (with defaults assumed to occur at the midpoint of each year). The risk-free interest rate is $5\%$ per annum (continuous compounding), the anticipated recovery rate is $R = 30\%$, and gold forward-price volatility is $20\%$. Given option-pricing present values of expected exposure per ounce at the midpoints of Year 1 and Year 2 of $v_1 = \$132.38$ and $v_2 = \$186.65$, calculate the contract's CVA, its clean no-default value, and its CVA-adjusted fair value.

**Dynamic Revaluation and Common Pitfalls**
- Analyse how daily fluctuations in counterparty credit spreads flow through hazard rates and CVA into daily trading-desk P&L.
- Evaluate the validity of two common assumptions regarding CVA: (1) that top-rated counterparties carry negligible CVA, and (2) that recovery rates can be set to a single fixed constant across all contracts (referencing jurisdiction, debt seniority, and collateral structure).

### Impact on Derivative Pricing and Incremental CVA

**Valuation & Portfolio Correlation Effects**
- State the CVA-adjusted derivative valuation relationship connecting clean fair value, CVA, and credit-adjusted value.
- Define a dealer's bid-ask spread and **incremental CVA**, and compare the effect of adding a positively correlated new trade versus a negatively correlated (offsetting) new trade to an existing ISDA netting set on total CVA and dealer quotes.
- **Example: Incremental CVA on a New Foreign Currency Forward:** A dealer already holds an outstanding $5$-year foreign currency forward in which a corporate counterparty is buying the currency. The counterparty now approaches the dealer to execute a new $3$-year forward on the same currency. Explain how incremental CVA and the dealer's pricing quote differ if the client wants to (a) buy the currency again versus (b) sell the currency.

### CVA Greeks, Hedging, and the Link to Market Risk (CVA VaR)

**CVA Greeks & Dynamic CDS Hedging**
- Identify the two distinct sources of market risk driving CVA dynamics and explain why CVA behaves like a complex derivative.
- Explain the role of option-style Greeks, define CVA Delta ($\Delta_{\text{CVA}}$) and CVA Gamma ($\Gamma_{\text{CVA}}$), clarify what it means for a CVA desk to be "short credit risk," and explain how desks dynamically hedge spread-driven CVA volatility using single-name or index CDS protection.

**The Bridge to Market Risk Capital: Basel III CVA VaR**
- Explain the historical motivation from the 2008 global financial crisis behind Basel III's advanced CVA VaR charge, define Value at Risk (VaR), specify CVA VaR's risk horizon, confidence level, included versus excluded risk drivers, and describe how $\Delta_{\text{CVA}}$ and $\Gamma_{\text{CVA}}$ feed into the capital requirement.

### Wrong-Way Risk and Debit Value Adjustment (DVA)

**Wrong-Way Risk (WWR) and the Basel Alpha ($\alpha$) Multiplier**
- Define Wrong-Way Risk (WWR), state the statistical assumption violated in the baseline discrete-time CVA formula, evaluate the resulting direction of bias when dependence is ignored, and provide a classic derivatives illustration involving credit protection.
- State how the Basel alpha ($\alpha$) multiplier adjusts independent-model CVA for wrong-way risk, and recall the regulatory multiplier values for banks without versus with a regulator-approved internal WWR model.
- **Example: Applying the Basel Wrong-Way Risk Alpha Multiplier:** A dealer's standard model—assuming independence between exposure and default probability—produces a baseline CVA of $\$2.0$ million for a counterparty. (1) What wrong-way-risk-adjusted CVA must the dealer report if it has no approved internal wrong-way risk model? (2) How much CVA charge does it save if it obtains regulatory approval for an internal model estimating $\alpha$ at the regulatory floor of $1.2$?

**Debit Value Adjustment (DVA)**
- Define Debit Value Adjustment (DVA), state the bilateral book-value equation combining clean fair value, CVA, and DVA, and analyse the counterintuitive accounting impact on a dealer's derivative book value when its own credit spread shifts.

### AI, Machine Learning, and the Unified Intraday CVA Pipeline

**Intraday Architecture**
- Describe the roles of ML/DL surrogates, peer-based proxy hazard rate estimation for thinly traded counterparties, Adjoint Algorithmic Differentiation (AAD), clustering for hidden WWR detection, generative scenario engines, anomaly detection, and Monte Carlo governance validation in a modern CVA desk.
- Trace the end-to-end unified intraday CVA workflow from initial client quote request through trade execution, dynamic hedging, capital updating, and ongoing model validation.

## 10.4 Experiential Learning Lab: CVA Surrogate Modelling Under Systemic Stress

### Business Motivation and Experimental Setup

**Surrogate Motivation, XVA & Datasets**
- Define model risk and XVA, and explain the computational bottleneck that motivates training supervised ML/DL surrogate regressors for systemic CVA stress testing.
- Describe the respective roles, target availability, distributional skewness of `monte_carlo_engine_cva`, and regime-flag properties of `cva_model_calibration_set.csv` and `cva_stress_test_scenarios.csv`, and classify the ten input features into their four structural categories (portfolio/counterparty, mitigants, market/macro, and regime indicator).

### Part I: Training and Comparing ML/DL Surrogate Regressors

**Model Comparison & Metric Trade-offs**
- Compare the three surrogate architectures trained in the lab (Random Forest, XGBoost, and the `MLPRegressor` pipeline)—including why feature scaling is required for the neural network—and compare their relative rankings across held-out test $R^2$, MAE, and RMSE.
- Explain why one surrogate regressor can record the best MAE while simultaneously recording the worst RMSE and $R^2$ when predicting a heavily right-skewed CVA target, and describe the role of the predicted-versus-actual diagnostic scatter plot.

### Part II: Scaling Up to Systemic Stress Testing

**Stressed CVA Distribution**
- Describe how the winning in-domain surrogate is deployed on the unpriced systemic stress grid to produce a stressed CVA capital distribution (including the tail summary percentiles inspected), and explain what empirical warning sign calls the face-value credibility of the stressed mean shift into question.

### Part III: Model Risk Analysis — The Extrapolation Failure Mode

**Out-of-Distribution Audit & Governance**
- Describe the feature-range overlap audit comparing `X_train` against the systemic stress grid across `credit_spread_index_bps`, `equity_vol_index_pct`, and `systemic_stress_flag`.
- Explain from the underlying geometry of axis-aligned decision trees how tree-based surrogates (Random Forest and XGBoost) behave when inputs cross their outermost training boundaries, and determine the direction of the resulting bias in stressed tail CVA.
- Propose and justify production remediation strategies (combining training-set design and runtime inference safeguards) and list the key artifacts a model risk committee requires prior to approving a CVA surrogate for regulatory capital.
- Contrast validating a Monte Carlo PFE engine against a closed-form analytical benchmark with guarding an empirical ML surrogate against out-of-distribution extrapolation failure.
