> [!info] Beginner-Friendly Lean Notes
> **What This Week Answers:** When company financial statements arrive months late, how do banks read live stock, bond, and insurance-like market signals—plus multi-year rating tables and borrower behavior—to spot trouble early, protect against default, and pick the most profitable loan approval cut-off?
> **Read Time:** ~10 min | **Full Detailed Notes:** [Open Original Note](<../../Trimester 4/Financial Risk Analytics/Week 5 - Management of Credit Risk III.md>)
> *(Currency key: **₹** = Indian Rupees; 1 lakh = 100,000; 1 crore = 100 lakh = 10 million.)*

# The Big Picture: Moving From Rear-View Accounting to Live Risk Radar

In Week 4, you broke loan loss into **$PD$** (Probability of Default — the chance a borrower fails to repay), **$EAD$** (Exposure at Default — how much is owed when default hits), and **$LGD$** (Loss Given Default — the fraction permanently lost). The big catch? Audited company financial reports only arrive every quarter or year. By the time bad numbers show up on paper, a troubled company can already be collapsing!

**Week 5** solves that lag by giving banks four complementary tools: reading **live market signals** (`5.1`) $\to$ tracking **multi-year rating upgrades and downgrades** (`5.2`) $\to$ pricing default like a stock **option** and transferring credit risk with **Credit Default Swaps** (`5.3`) $\to$ and scoring everyday **retail borrowers** (who have no traded stocks or bonds) using real payment behavior and profit-maximizing approval cut-offs (`5.4`).

---

# 5.1 Approaches to Credit Risk Modelling & Live Market Signals

Credit risk models fall into three big families: **accounting/empirical scorecards** (trained on past financial ratios and repayment records—see Section 5.4), **structural models**, and **reduced-form models**. The last two tap into live financial markets for real-time warnings.

Before comparing them, know how **corporate bonds** (tradable loan certificates issued by companies) work: each bond promises a **face (par) value** (principal repaid at the end), a **maturity** (due date), and periodic interest payments (**coupons**). A bond's **price** and **yield** (annual return if held to maturity) always move in **opposite directions**: if a 1-year USD 100 zero-coupon bond sells for USD 95, its yield is $(100 - 95)/95 \approx 5.3\%$; if worried investors push its price down to USD 80, its yield jumps to $(100 - 80)/80 = 25\%$ to reward buyers for taking higher default risk.

## Structural vs. Reduced-Form Models

- **Structural Models (*Ask WHY a firm defaults*):** Treat default as an **endogenous** (built-in, economic) balance-sheet event. Recall $\text{Assets} = \text{Debt} + \text{Equity}$. Instead of stale accounting **book value**, structural models track the live **market value** of a company's assets ($V$) against its debt ($D$). Because of **limited liability** (shareholders cannot be forced to pay company debts from personal pockets—if assets fall to ₹75 cr against ₹100 cr of debt, owners simply hand the keys to lenders), shareholders keep all upside above $D$ and walk away below $D$. That makes equity behave just like a **call option** (the right, without obligation, to buy assets at preset **strike price** $D$). Flagship models (**Merton** and **Moody's KMV**) measure safety via **Distance to Default** (how many standard deviations asset value sits above debt). *Catch:* Total asset value $V_0$ and asset volatility $\sigma$ cannot be directly observed—they must be reverse-engineered from stock prices!
- **Reduced-Form / Intensity Models (*Ask WHEN a firm defaults*):** Do not try to explain balance-sheet causes at all. They treat default as an **exogenous** (outside, sudden) random surprise arriving at an annual **hazard rate** (default intensity) $\lambda$, fitted straight to live bond or derivative prices (**Jarrow–Turnbull**, **Duffie–Singleton**). Under a constant hazard rate $\lambda$, survival and cumulative default probability over $t$ years are:
  $$
  S(t) = e^{-\lambda t}, \qquad PD(t) = 1 - e^{-\lambda t}
  $$
  *Quick check ($\lambda = 0.02$):* Over 1 year, $S(1) = e^{-0.02} \approx 98.02\%$ so $PD(1) \approx \mathbf{1.98\%}$. Over 5 years, $S(5) = e^{-0.10} \approx 90.48\%$ so $PD(5) \approx \mathbf{9.52\%}$—strictly **less** than $5 \times 2\% = 10\%$ because a company can only default once and must survive earlier years to default later!

| Dimension | Structural Models | Reduced-Form Models |
| :--- | :--- | :--- |
| **Core Question** | *Why* does a company default? | *When* will it default? |
| **Trigger** | Internal: market asset value $V < \text{debt } D$ | External random shock at hazard rate $\lambda$ |
| **Key Inputs** | Asset value $V_0$, volatility $\sigma$, debt $D$, maturity $T$, risk-free rate $r$ | Live bond spreads, CDS spreads, recovery rate $R$ |
| **Flagship Models** | Merton, Moody's KMV | Jarrow–Turnbull, Duffie–Singleton |
| **Strength vs. Limit** | Explains economic cause; hard to observe $(V_0, \sigma)$ & match live prices | Fits live market prices tightly; no balance-sheet story |
| **Main Use** | Long-term risk, stress testing, regulatory capital | Pricing and **hedging** (offsetting risk) on trading desks |

> [!warning] Two Classic Traps Here
> 1. **Structural models are NOT automatically better at pricing:** Because $(V_0, \sigma)$ must be guessed from simplified balance sheets, reduced-form models usually match live bond/CDS prices much more accurately.
> 2. **Multi-year $PD$ is NOT $\lambda \times t$:** Because borrowers drop out once they default, $PD(t) = 1 - e^{-\lambda t}$ curves upward at a slowing pace rather than growing in a straight line.

## Live Market Signals vs. Lagging Credit Ratings

Consumer bureau scores (like **CIBIL** in India) refresh automatically every 15–30 days, whereas corporate ratings—like **CRISIL's Corporate Credit Rating (CCR)** scale ($\text{AAA}$ down to $\text{C}$, with $+/-$ **notches**, outlooks, and $\text{D}$ for default)—require slow human committee reviews. Even though ratings draw the vital line between **investment grade** ($\text{AAA}$ to $\text{BBB-}$) and **speculative / junk grade** ($\text{BB}$ to $\text{C}$) and set **Basel** bank risk weights ($20\%$ for $\text{AAA}$, $50\%$ for $\text{AA}$, $100\%$ for $\text{BBB}$, $150\%$ below $\text{BBB}$), formal downgrades often arrive *after* trouble begins.

Banks therefore watch **three live market-based signals**:
1. **Corporate Bond Spreads:** $\text{Credit Spread} = \text{Corporate Bond Yield} - \text{Risk-Free Government Bond Yield}$, quoted in **basis points (bps)** ($100\text{ bps} = 1\%$; $1\text{ bp} = 0.01\%$) so nobody confuses a 1% relative jump with a 1 percentage-point jump. *(Watch the word **spread**: credit spread = extra bond yield; bid–ask spread = dealer buy–sell gap; CDS spread = annual protection fee!)*
2. **CDS Spreads:** Annual protection fee on a Credit Default Swap (Section 5.3)—a **purer** credit signal than bonds because it avoids bond-market trading illiquidity.
3. **Equity (Stock) Signals:** Because shareholders sit at the bottom of the **seniority** (repayment priority) ladder as **residual claimants** (first to lose everything!) and stocks trade actively, falling share prices and jumping **implied volatility** (fear baked into option prices) often flash red *first*.

To convert a live credit spread into an approximate annual default probability (assuming a break-even balance where extra yield equals expected loss $\text{Implied } PD \times (1 - R)$):
$$
\text{Implied } PD \approx \frac{\text{Spread}}{1 - R}
$$
where $R$ is the expected **recovery rate** (typically **$40\%$** for **senior unsecured** bonds—meaning priority over junior debt, but no specific physical asset pledged), so $LGD = 1 - R = 60\%$.
- *Quick example:* A $200\text{ bps}$ ($0.02$) spread at $R = 40\%$ gives $\text{Implied } PD \approx 0.02 / 0.60 = \mathbf{3.33\%}$ per year. *(Notice: assuming a higher $R$ shrinks the denominator $1 - R$ and **raises** Implied $PD$ for the same spread!)*
- *Case study — **Kaveri Steels**:* CRISIL reaffirms **BBB- (Stable)** (historical 1-year BBB default rate = $0.17\%$ globally; $0.43\%$ in CRISIL's study). Yet over one quarter, its bond spread doubles from $150$ to **$300\text{ bps}$** ($0.03$) and its stock plunges **$-35\%$**! At $R = 40\%$, $\lambda \approx 0.03 / 0.60 = \mathbf{5\%}$, giving $PD(1) = 1 - e^{-0.05} \approx \mathbf{4.88\%}$ and $PD(5) = 1 - e^{-0.25} \approx \mathbf{22.1\%}$—nearly **$29\times$** the global agency benchmark ($11.35\times$ CRISIL's)!

> [!note] Why Market-Implied $PD$ ($\mathbb{Q}$) Always Exceeds Historical $PD$ ($\mathbb{P}$) — & How to Triangulate
> Market-implied (**risk-neutral**, $\mathbb{Q}$) $PD$s are systematically higher than real-world (**physical**, $\mathbb{P}$) default frequencies because spreads also pay investors for **(1) recession risk aversion** (defaults cluster when everyone is hurting), **(2) illiquidity** (corporate bonds are harder to sell fast than government bonds), and **(3) fear of sudden price drops**.
> - **Triangulate across markets:** If bond spreads widen ($+70\text{ bps}$), CDS spreads jump, stocks drop ($-12\%$), and volatility spikes *together* $\to$ **real credit stress** (put on **watchlist**, review balance sheet, cut/hedge exposure). If *only* bond spreads jump while CDS and stocks stay calm $\to$ probably just temporary bond illiquidity (e.g., forced mutual-fund selling).
> - **Hard limit:** Market signals only exist for **publicly traded** companies—not private SMEs or everyday retail borrowers!

---

# 5.2 Credit Migration Models (Tracking Upgrades & Downgrades Over Time)

A constant hazard rate treats a borrower as either "fine" or "dead." Over a multi-year loan (like a 3-year A-rated loan), credit quality drifts up or down along the way—and a downgrade hurts a bank **immediately**, long before any missed payment!

## Rating Transition Matrices & Multi-Year Powers

A **rating transition matrix ($P$)** is a square table where entry $p_{ij}$ gives the chance that a borrower starting the year in rating $i$ (row) finishes the year in rating $j$ (column). Banks build it by tracking historical **cohorts** (fixed groups starting on the same date—e.g., 500 A-rated loans ending as 450 A, 40 B, 10 D gives row $[0.90, 0.08, 0.02]$).

**Four golden properties of $P$ (ordered AAA down to D):**
1. **Row-stochastic:** Every **row** adds up to $100\%$ ($1.0$). *(Columns do NOT add to 1!)*
2. **Diagonal dominance (stability):** Most borrowers stay in their starting grade (e.g., CRISIL AA retains $\sim 96.5\%$). Stability drops sharply below **investment grade (BBB)**.
3. **Downside asymmetry:** Entries above/left of the diagonal are **upgrades**; below/right are **downgrades**; the rightmost column is 1-year $PD$. Real-world downgrades happen more often and jump more notches than upgrades.
4. **Default ($\text{D}$) is absorbing:** Bottom row is $[0, \dots, 0, 1]$ ($p_{DD} = 1$). Even though some firms later **restructure** in bankruptcy court, the original loan contract already failed—making cumulative default probability never shrink.

To forecast **$n$ years ahead** without tracing thousands of paths by hand (5 years across 8 ratings = $8^5 = 32{,}768$ paths!), simply multiply the matrix by itself $n$ times:
$$
P^{(2)} = P \times P = P^2, \qquad P^{(n)} = P^n
$$
- **Worked example (2-year $PD$ from A):** Suppose $P$ has Row A $= [0.90, 0.08, 0.02]$, Row B $= [0.05, 0.85, 0.10]$, Row D $= [0, 0, 1]$. Dot Row A with Column D to sum all three paths to Default:
  - $\text{A} \to \text{A} \to \text{D}$: $0.90 \times 0.02 = 0.018$
  - $\text{A} \to \text{B} \to \text{D}$: $0.08 \times 0.10 = 0.008$ *(the hidden downgrade danger!)*
  - $\text{A} \to \text{D} \to \text{D}$: $0.02 \times 1.00 = 0.020$
  - Total $P^2(\text{A} \to \text{D}) = 0.018 + 0.008 + 0.020 = \mathbf{4.6\%}$!
- **Portfolio projection example:** Start with $\mathbf{v}_0 = [1{,}000\text{ A},\; 500\text{ B},\; 100\text{ D}]$ ($1{,}500$ **performing** loans). Multiplying $\mathbf{v}_1 = \mathbf{v}_0 P$ gives $[925\text{ A},\; 505\text{ B},\; 170\text{ D}]$ (total still $1{,}600$). New defaults $= 20\text{ (from A)} + 50\text{ (from B)} = 70$ out of $1{,}500$ performing loans $\to \mathbf{4.7\%}$ performing default rate.

> [!warning] Where Simple $P^n$ Breaks Down in the Real World
> Matrix powers assume a **homogeneous Markov chain**, which makes two fragile assumptions:
> 1. **Stationarity:** Assumes $P$ never changes—ignoring that downgrades and defaults spike in recessions and fall in booms.
> 2. **Memorylessness:** Assumes only *today's* rating matters—ignoring **rating momentum** (a company just downgraded to BBB is much riskier than a company that has been solidly BBB for years!).

## Why Downgrades Hurt Immediately & Portfolio Expected Loss

Even before a single missed payment, downgrades hit a bank in three ways: **(1) Basel RWAs jump** (e.g., risk weight jumps $100\% \to 150\%$ below BBB, demanding extra equity capital), **(2) IFRS 9 / ECL provisions spike** (accounting rules force immediate **lifetime expected loss** reserves out of today's profit), and **(3) Loan pricing / market value drops** (a locked-in old interest rate looks too low for the newly riskier borrower).

Across rating buckets, **Portfolio Expected Loss** simply adds up (correlation does *not* change average $EL$, only extreme tail losses!):
$$
EL_{\text{portfolio}} = \sum_i EAD_i \times PD_i \times LGD_i
$$
- **Worked example ($LGD = 45\%$):** Bucket A ($500$, $PD = 1\% \to EL = 2.25$), Bucket B ($300$, $PD = 3\% \to EL = 4.05$), Bucket C ($200$, $PD = 8\% \to EL = 7.20$) $\to$ Baseline **$EL = 13.50$**.
  - If just $50$ units downgrade $\text{A} \to \text{B}$: $EL$ rises immediately by $50 \times (3\% - 1\%) \times 45\% = \mathbf{+0.45}$ to **$13.95$**.
  - If *all* $500$ units of A drop to B's $3\%$ $PD$: $EL_A$ triples ($2.25 \to 6.75$), lifting portfolio $EL$ by **$+33.3\%$** to **$18.00$**!

Over several years, downside asymmetry plus absorbing Default causes **expected rating drift** (gradual portfolio quality decay—e.g., an A/B/C/D book starting at $[500, 300, 200, 0]$ drifts to $[445, 280, 175, 60]$ in Year 1 [with 40 runoff] and $[398, 275.5, 174, 112.5]$ in Year 2). In recessions, sector or regional **concentration risk** sparks **correlated migration** (everyone downgrading together), which **diversification** helps soften. Banks defend against this with **stressed transition matrices ($P_{\text{stress}}$)**, **periodic recalibration**, and a **4-step dynamic loop**: `(1) Assess baseline EL` $\to$ `(2) Forecast drift` $\to$ `(3) Stress-test with P_stress` $\to$ `(4) Act early (reprice, reserve, add capital)`.

---

# 5.3 Option Pricing (Merton Model) & Credit Default Swaps (CDS)

## The Merton Structural Model (1974): Firm Value as an Option

A **derivative** is a contract whose value comes from another asset's price. A **European option** gives a right that can be used *only* at expiration $T$ at a preset **strike price** $K$, bought for an upfront **premium**. *(In options, **long** = the buyer holding a right; **short** = the seller taking on an obligation!)*
- **Long Call** (right to buy at $K$): pays $\max(S_T - K, 0)$.
- **Long Put** (right to sell at $K$): pays $\max(K - S_T, 0)$. **Short Put** (obligation to buy at $K$): pays $-\max(K - S_T, 0)$.

Imagine a company funded by **equity** plus one **zero-coupon loan** of face value $D$ due at time $T$, with ending asset value $V_T$:
- **Shareholders (Equity $E_T$)** hold a **Long Call** on company assets at strike $D$: $E_T = \max(V_T - D, 0)$. If $V_T > D$, they repay $D$ and keep the rest; if $V_T \le D$, limited liability caps their payout at $0$.
- **Lenders (Risky Debt $B_T$)** receive $\min(V_T, D) = D - \max(D - V_T, 0)$—literally a **safe bond ($D$) + a Short Put**! The extra **credit spread** lenders charge is simply the fair price of that short put they sold to shareholders.

| Ending Assets ($V_T$) | Outcome ($D = \text{USD }80$) | Equity $E_T$ *(Long Call)* | Safe Debt | Short Put | Risky Debt $B_T$ | Check: $E_T + B_T$ |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| USD 50 | Default ($V_T \le D$) | USD 0 | USD 80 | −USD 30 | **USD 50** | USD 50 |
| USD 80 | At Barrier | USD 0 | USD 80 | USD 0 | **USD 80** | USD 80 |
| USD 100 | Safe ($V_T > D$) | **USD 20** | USD 80 | USD 0 | **USD 80** | USD 100 |
| USD 120 | Safe ($V_T > D$) | **USD 40** | USD 80 | USD 0 | **USD 80** | USD 120 |

Using 5 inputs—current asset value $V_0$, annual asset volatility $\sigma$, debt $D$, maturity $T$, and risk-free rate $r$—and modeling $V_T$ as **log-normal** (always positive, with $-\frac{1}{2}\sigma^2$ volatility drag), Merton derives **Distance to Default ($d_2$)** and risk-neutral **$PD$**:
$$
d_1 = \frac{\ln(V_0 / D) + \left(r + \frac{1}{2}\sigma^2\right)T}{\sigma\sqrt{T}}, \qquad d_2 = d_1 - \sigma\sqrt{T}, \qquad PD = N(-d_2) = 1 - N(d_2)
$$
Here $N(\cdot)$ is the standard normal bell-curve cumulative probability, and **$d_2$** counts how many standard deviations assets sit above the debt cliff. Since $(V_0, \sigma)$ are hidden, **Moody's KMV** solves two option equations simultaneously from observable stock value $E_0$ and stock volatility $\sigma_E$.

**Worked Example & Stress Tests** ($V_0 = 100, D = 80, \sigma = 25\%, r = 5\%, T = 1$):
1. **Baseline:** $\ln(100/80) = 0.2231$; $d_1 = (0.2231 + 0.08125)/0.25 = \mathbf{1.2174}$; $d_2 = 1.2174 - 0.25 = \mathbf{0.9674} \implies PD = N(-0.9674) \approx \mathbf{16.6\%}$. *(Even with a 25% raw asset cushion, 25% volatility leaves less than 1 standard deviation of safety!)*
2. **Volatility Shock ($\sigma$ doubles $25\% \to 50\%$):** $d_1 = 0.7962$, $d_2 = \mathbf{0.2962} \implies PD \approx \mathbf{38.4\%}$ (more than doubles!). *Key insight:* Riskier projects boost shareholders' call option while crushing bondholders' short put!
3. **Leverage Shock (debt-funded share buyback raises $D: 80 \to 90$, $V_0$ stays $100$):** $d_1 = 0.7466$, $d_2 = \mathbf{0.4966} \implies PD \approx \mathbf{31.0\%}$ (halving the equity cushion nearly doubles $PD$!). *(Same pattern in Kaveri Steels: falling $V_0$ + rising $\sigma$ shrink $DD$ and spike $PD$ fast.)*

*Limits of Merton:* Assumes one simple zero-coupon loan maturing at $T$ (ignoring multi-year debt schedules, periodic coupons, and early defaults) and relies on unobservable $(V_0, \sigma)$.

## Credit Default Swaps (CDS): Transferring Default Risk

What if a bank wants to remove default risk on a corporate loan *without* selling the loan and upsetting an important client? It uses a **Credit Default Swap (CDS)**—a **bilateral** (private two-party), **synthetic** (derivative) contract between a **protection buyer** and a **protection seller** tied to a **reference entity** (the company/government being tracked—who is *not* part of the contract and gets zero money from it!).

- **If no default happens:** No principal changes hands upfront; the buyer simply pays a periodic fee (usually quarterly) equal to $\text{CDS Spread} \times \text{Notional Amount}$ (the reference size).
- **If a Credit Event happens:** Fees stop immediately, the contract ends, and the seller pays a lump-sum **contingent payout**:
  $$
  \text{CDS Payout} = (1 - R) \times \text{Notional}
  $$
  Standard **ISDA** (International Swaps and Derivatives Association) rules recognize three **credit events**: **(1) Bankruptcy**, **(2) Failure to Pay** (missed payment past any **grace period**), and **(3) Restructuring** (forced debt **haircut** [principal cut], rate cut, or maturity extension).

Ignoring discounting, the fair break-even annual CDS spread $s$ balances fees against expected payout:
$$
s \approx (1 - R) \times \lambda
$$
- **Worked example:** Hedging a USD 10M bond with $\lambda = 3\%$, $R = 40\%$ ($LGD = 60\%$):
  - Fair spread $s \approx 0.60 \times 0.03 = 0.018 = \mathbf{180\text{ bps/yr}}$. *(If a **market-maker** quotes $220\text{ bps}$, protection is $40\text{ bps}$ overpriced!)*
  - Buyer pays $\mathbf{\text{USD }180{,}000\text{/yr}}$ (**USD 45,000/quarter**); upon default, seller pays $0.60 \times 10\text{M} = \mathbf{\text{USD }6\text{M}}$.

**Market link, uses & 2008 warning:** Because bond spreads and CDS spreads price the same default risk, they stay close; small technical gaps form the **CDS–bond basis**, which **arbitrageurs** (traders profiting from price gaps) close. Traders use CDS for **(1) hedging**, **(2) speculating** (buying USD 10M protection at $100\text{ bps}$ and **unwinding** by selling matching protection at $300\text{ bps}$ locks in $+200\text{ bps} = \text{USD }200\text{k/yr}$!), and **(3) live distress monitoring**.

> [!warning] Why a CDS Is NOT Regular Insurance (and the 2008 AIG Lesson)
> 1. **No Insurable Interest Needed:** Unlike fire insurance (you can't insure a stranger's house!), anyone can buy a **naked CDS** without owning the bond—pure speculation!
> 2. **No Mandatory Statutory Reserves:** Unregulated sellers can pile up massive bets without holding safety cash, creating **counterparty risk** (the seller going broke right when you need your payout!). In the **2008 Global Financial Crisis**, **AIG** sold huge volumes of CDS on **mortgage-backed securities** (pooled home loans) without enough reserves; nationwide housing defaults triggered massive payout calls and nearly collapsed the financial system.

---

# 5.4 Applied Retail Credit Lab: Origination, Behaviour & Profit Cut-Offs

Everyday retail borrowers don't have traded stocks, bonds, or CDS—so banks predict default statistically across the 3-stage retail lifecycle: **origination** (screening) $\to$ **disbursal** (sending cash) $\to$ **servicing** (collecting monthly payments). The Week 5 lab analyzes $6{,}000$ retail applicants ($24.2\%$ **bad rate**; 8 numeric + 4 categorical features) plus $72{,}000$ monthly repayment rows tracking **DPD** (Days Past Due: $\text{DPD} > 0$ = **delinquency**, $\text{DPD} \ge 90$ = default).

```mermaid
flowchart LR
    A["1. Origination Model (Months 0)\nAUC: Logistic 0.647 > XGB 0.633"] --> B["2. Split Time Windows\nObs: M1-6 | Perf: M7-12"]
    B --> C["3. Add Behaviour\nAUC jumps 0.678 -> 0.857 (+0.179!)"]
    C --> D["4. Profit Cut-off Sweep\n+6% win vs -55% loss -> t* = 0.08"]
```

## Part I: Origination Classification (Clean Pipelines Win!)
- **Leakage-free setup:** Stratified $70/30$ split ($4{,}200$ train / $1{,}800$ test). Put `StandardScaler` (numeric) and `OneHotEncoder(handle_unknown="ignore")` (categorical) inside a `ColumnTransformer` + `Pipeline` fitted **only on training data** to stop **preprocessing leakage**.
- **Test ROC-AUC leaderboard:** **Logistic Regression (`0.6470`)** beat **Random Forest (`0.6286`)**, baseline **XGBoost (`0.6186`)**, tuned **XGBoost (`0.6330` via `RandomizedSearchCV`)**, and **Neural Network / MLP (`0.5486`)**! *Lesson:* On moderate noisy tabular data with smooth monotonic patterns, simple linear models often beat complex ML.
- **Pre-encoded permutation importance:** Shuffling original columns (before one-hot splitting!) reveals **liquidity/deposit signals** (`checking_account_status` `0.0514`, `savings_account_status` `0.0322`) lead, followed by `monthly_income_inr` (`0.0204`) and `previous_defaults_count` (`0.0188`), while `loan_amount_inr`, `employment_years`, `housing_status`, and `installment_to_income_ratio` barely matter.

## Part II: Behavioural Scoring & Avoiding Circular Target Leakage

> [!warning] Never Mix Future Months Into Features!
> Computing `max(DPD)` across *all 12 months* to create the label `max_dpd >= 90` AND feeding that same `max_dpd` as an input creates **circular target leakage**—giving a fake ~`1.00` AUC offline that fails completely in real life!

Instead, freeze an "as-of" cutoff at Month 6:
- **Observation Window (Months 1–6):** Past features (`max_dpd_obs`, `months_delinquent_obs`, `last_dpd_obs`).
- **Performance Window (Months 7–12):** Future target `ever_90dpd_next6m` ($13.1\%$ forward bad rate).
- **Massive Lift:** Holding XGBoost and the split fixed, adding 6 months of payment behavior lifts test ROC-AUC from **$0.6777 \to \mathbf{0.8566}$** (**$+0.1789$ lift!**)—explaining why banks start new borrowers with small starter limits and expand limits only after seeing clean repayments!

## Part III: Profit-Optimal Approval Thresholds (Not 0.50!)

ROC-AUC only ranks borrowers—it doesn't pick a cut-off! Lending has **asymmetric payoffs**: a good loan earns a small **net interest margin** (interest earned minus funding/operating costs, e.g., **$+6\%$**), while a default causes a huge principal loss (e.g., **$-55\%$**). Setting expected profit to zero for marginal default probability $p$:
$$
(1 - p)(0.06) + p(-0.55) = 0 \implies p^* = \frac{G}{G + L} = \frac{0.06}{0.06 + 0.55} = \frac{0.06}{0.61} \approx \mathbf{9.84\%}
$$
One default erases the profit of **$0.55 / 0.06 \approx 9.17$** good loans! Sweeping 30 thresholds $t \in [0.02, 0.60]$ on the test set peaks at **$t^* = \mathbf{0.08}$** (**$64.8\%$ approval rate**, **$45.56$ total profit**)—far below a naive $0.50$ cutoff! *(Small gap between $0.08$ and $0.0984$ comes from the $0.02$ grid step, sample noise, and raw probability miscalibration.)* If loss severity doubled ($-55\% \to -110\%$), $p^*$ would drop to $0.06/1.16 \approx 5.17\%$ and shrink approvals. Finally, banks must weigh ML accuracy against **adverse-action explainability** (legal duty to give rejected applicants clear reasons).

---

# Quick Exam Cheat Sheet

## Plain-English Word List

| Term | Simple Meaning |
| :--- | :--- |
| **Structural vs. Reduced-Form** | Balance-sheet *why* ($V < D$, Merton/KMV) vs. sudden random *when* (hazard rate $\lambda$, Jarrow–Turnbull). |
| **Hazard Rate ($\lambda$)** | Instantaneous yearly default speed; gives $S(t) = e^{-\lambda t}$ and non-linear $PD(t) = 1 - e^{-\lambda t}$. |
| **Credit Spread / Basis Point (bp)** | Extra yield over a safe government bond; $100\text{ bps} = 1\%$. Implied $PD \approx \text{Spread}/(1 - R)$. |
| **Risk-Neutral ($\mathbb{Q}$) vs. Physical ($\mathbb{P}$)** | Market-implied $PD$ (includes fear & illiquidity premia) vs. real-world historical default frequency. |
| **Transition Matrix ($P$) & $P^n$** | Yearly table of upgrade/downgrade/default odds; multiply $n$ times for $n$-year odds (row sums = 1, D absorbing). |
| **Rating Momentum / Drift** | Recently downgraded firms stay riskier (breaks Markov memorylessness) / gradual portfolio quality erosion. |
| **Merton Distance to Default ($d_2$)** | How many standard deviations company assets sit above debt ($PD = N(-d_2)$); equity = call, risky debt = safe debt + short put. |
| **CDS / Notional / Credit Event** | Synthetic default-protection contract; pays $(1-R)\times\text{Notional}$ on ISDA Bankruptcy, Failure to Pay, or Restructuring. |
| **Naked CDS / Counterparty Risk** | Buying protection without owning the debt / risk that the protection seller itself goes broke (AIG 2008). |
| **Observation vs. Performance Window** | Past months for input features (M1–6) strictly separated from future months for default label (M7–12) to block target leakage. |
| **Break-Even Cut-off ($p^*$)** | Maximum default risk worth approving: $p^* = G / (G + L)$ (e.g., $0.06 / 0.61 = 9.84\%$, far below $50\%$). |

## How to Answer Typical Subjective Exam Questions

1. **"Compare Structural and Reduced-Form models, and explain why market-implied $PD$ exceeds historical $PD$."** — Contrast *why* ($V < D$, limited liability call option, Merton/KMV, unobservable $V_0, \sigma$) vs. *when* (exogenous $\lambda$, $PD(t) = 1 - e^{-\lambda t}$, fits live spreads tightly). Show $\text{Implied } PD \approx \text{Spread}/(1-R)$ (cite **Kaveri Steels**: BBB- Stable yet 300 bps spread $\to 4.88\%$ 1-yr $PD$, ~29x agency rate) and list the 3 extra premia in $\mathbb{Q}$ spreads: recession risk aversion, illiquidity, and jump/volatility fear. Mention multi-market triangulation!
2. **"Explain Rating Transition Matrices, their four properties, why downgrades hurt before default, and where $P^n$ fails."** — Give the 4 properties (row-stochastic, diagonal dominance weakening below BBB, downside asymmetry, absorbing D). Show how $P^2$ sums direct + indirect downgrade paths ($\text{A}\to\text{B}\to\text{D}$ lifts 2-yr $PD$ to $4.6\%$). Note 3 immediate downgrade hits (Basel RWA jump, IFRS 9 lifetime provisions, pricing/valuation drop) + additive $EL = \sum EAD_i PD_i LGD_i$. Flag the two broken Markov assumptions: economic cycles (non-stationarity) and **rating momentum** (non-memorylessness), fixed via $P_{\text{stress}}$ and recalibration.
3. **"Explain the Merton option view of a firm and how higher volatility or debt affects shareholders vs. bondholders."** — Equity = Long Call $\max(V_T - D, 0)$; Risky Debt = Risk-Free Debt + Short Put $\min(V_T, D)$, so credit spread = short-put price. Give $d_2$ and $PD = N(-d_2)$ and the baseline ($16.6\%$) vs. volatility shock ($\sigma: 25\% \to 50\% \implies PD = 38.4\%$) and debt-funded buyback ($D: 80 \to 90 \implies PD = 31.0\%$). Highlight the incentive conflict: riskier bets help shareholders' call upside while hurting bondholders' short put!
4. **"How does a CDS work, how is it priced, and why isn't it traditional insurance?"** — Explain buyer, seller, uninvolved reference entity, periodic fee vs. $(1-R)\times\text{Notional}$ payout on ISDA events (Bankruptcy, Failure to Pay, Restructuring), and $s \approx (1-R)\lambda$ (USD 10M example: $180\text{ bps}$, USD 45k/qtr, USD 6M payout). Contrast with insurance: no insurable interest (**naked CDS**) and no mandatory statutory reserves (**counterparty risk**—cite **AIG 2008** on mortgage-backed securities).
5. **"In retail credit analytics, why do behavioural features beat origination data, and why is a $0.50$ approval cut-off wrong?"** — Show the strict Observation (M1–6) vs. Performance (M7–12) split preventing circular target leakage and generating **$+0.1789$ ROC-AUC lift** ($0.6777 \to 0.8566$), while Logistic Regression (`0.6470`) beat complex ML on small noisy origination data. Derive $p^* = G/(G+L) = 0.06/0.61 = 9.84\%$ (empirical $t^* = 0.08$): one $-55\%$ default wipes out ~9.2 good loans earning $+6\%$, so symmetric $0.50$ cut-offs destroy profit!
