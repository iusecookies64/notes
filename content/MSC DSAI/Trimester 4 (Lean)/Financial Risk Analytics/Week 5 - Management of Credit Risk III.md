> [!info] Lean Exam Briefing
> **The Big Picture:** When backward-looking quarterly statements lag reality, credit risk teams combine **market-based signals** (bond/CDS spreads and Merton option pricing), **multi-year rating transition matrices**, and **leakage-free empirical retail scorecards** optimized for real lending profit—not just statistical accuracy.
> **Read Time:** ~7 min | **Full Deep-Dive:** [Open Original Note](<../../Trimester 4/Financial Risk Analytics/Week 5 - Management of Credit Risk III.md>)

# The Big Picture: What This Week Is Really About

Imagine you run credit risk at a major bank. Last week (Week 4), you broke a single loan's expected loss into $PD$, $EAD$, and $LGD$, tackled correlated portfolio tail risk, and checked whether your $PD$ model drifts. That leaves one massive practical headache: **quarterly financial statements arrive way too late.** By the time an auditor signs off on a borrower's deteriorating balance sheet, smart market participants have already smelled smoke and fled.

This week solves that problem in four connected chapters. **Section 5.1** introduces the two market-driven corporate philosophies—asking *why* a firm defaults (structural) versus *when* it defaults (reduced-form)—and shows how to pull real-time warning signals straight out of bond spreads, CDS spreads, and stock prices. Once you realize borrowers don't just sit safely in one bucket until they suddenly explode, **Section 5.2** introduces **credit migration models** (transition matrices) to track upgrades, downgrades, and multi-year rating drift that hit your capital and provisions *before* a single payment is missed.

Then **Section 5.3** opens the hood on the two superstar market engines: **Merton's model**, which treats a company's equity like a call option to compute a live Distance to Default, and **Credit Default Swaps (CDS)**, which let banks buy or sell default protection without dumping the loan. Finally, **Section 5.4** brings everything back to earth for retail borrowers who have *no* traded stocks or bonds—walking through a full machine learning lab on origination scoring, behavioural lift without target leakage, and turning model probabilities into profit-maximizing approval cut-offs.

---

# 5.1 Approaches to Credit Risk Modelling

Credit risk modeling falls into three families: **accounting/empirical scoring** (historical ratios and repayment logs, our focus in 5.4), **structural models**, and **reduced-form models**. Because audited financials arrive slowly, the structural and reduced-form families listen continuously to traded markets. Remember the golden seesaw of corporate bonds: a bond's **price** and **yield** move in opposite directions. When investors get nervous about default, they dump the bond, pushing its price down and its yield up (e.g., a 1-year $\$100$ zero-coupon bond dropping from $\$95$ to $\$80$ jumps from roughly a $5.3\%$ yield to a $25\%$ yield).

## Structural vs. Reduced-Form: *Why* vs. *When*

A **structural model** asks ***why*** a firm defaults. It treats default as an **endogenous** economic event inside the balance sheet ($\text{Assets} = \text{Debt} + \text{Equity}$): default happens when the continuous **market value** of a firm's assets ($V$) slips below its debt obligations ($D$). Because corporate **limited liability** shields shareholders from paying shortfalls out of pocket (if assets are worth ₹$75$ crore against ₹$100$ crore of debt, owners simply hand over the keys), equity behaves just like a **call option** on the firm's assets with strike $D$. Flagship frameworks like **Merton** and **Moody's KMV** capture solvency via **Distance to Default**—how many standard deviations asset value sits above the debt wall. The catch? True asset value $V_0$ and asset volatility $\sigma$ aren't directly observable on any screen, so you have to infer them from equity data under simplified debt assumptions.

Once you bump into that observability headache, a **reduced-form (intensity) model** offers a pragmatic shortcut: stop asking *why* the firm broke, and only model ***when*** default strikes. Flagship models like **Jarrow–Turnbull** and **Duffie–Singleton** treat default as an **exogenous**, surprise random arrival driven by a **hazard rate** (default intensity) $\lambda$, calibrated straight to live bond or CDS spreads. Under a constant annual hazard rate $\lambda$:

$$
S(t) = e^{-\lambda t}, \qquad PD(t) = 1 - e^{-\lambda t}
$$

In plain English, this just says survival shrinks exponentially like radioactive decay over time, and cumulative default probability rises concavely toward $1$ because a borrower can only default once—you have to survive Year 1 to still be around to default in Year 2. (That's why at $\lambda = 2\%$, the 1-year $PD$ is $1.98\%$ and the 5-year $PD$ is $9.52\%$—*less* than $5 \times 2\% = 10\%$.)

| Dimension | Structural Models | Reduced-Form Models |
| :--- | :--- | :--- |
| **Core Question** | *Why* does a firm default? | *When* will a firm default? |
| **Default Mechanism** | Endogenous ($V < D$) | Exogenous random arrival ($\lambda$) |
| **Key Inputs** | Inferred $V_0, \sigma$; debt $D$, maturity $T$, risk-free rate $r$ | Live bond/CDS spreads, recovery rate $R$ |
| **Flagship Models** | Merton, Moody's KMV | Jarrow–Turnbull, Duffie–Singleton |
| **Big Strength** | Causal balance-sheet intuition; links equity to solvency | Tight fit to live market spreads; easy to calibrate |
| **Big Limitation** | Unobservable $V_0, \sigma$; simplified capital structure | Explains zero economic cause behind default |
| **Best Used For** | Long-term risk, regulatory capital, stress testing | Trading desks, pricing & hedging credit derivatives |

## Market-Based Signals: Beating Rating Agency Lag

Retail credit bureau scores (like **CIBIL**) refresh every $15\text{–}30\text{ days}$, but corporate ratings (like **CRISIL's CCR scale**, from $\text{AAA}$ down to $\text{D}$ with $+/-$ **notches** and outlooks) rely on deliberate human committees. That creates dangerous lag, especially because crossing the line from **investment grade** ($\text{AAA}$ to $\text{BBB-}$) to **speculative grade** ($\text{BB}$ to $\text{C}$) triggers big jumps in Basel risk weights (e.g., $20\%$ for $\text{AAA}$, $50\%$ for $\text{AA}$, $100\%$ for $\text{BBB}$, $150\%$ below $\text{BBB}$).

Markets vote continuously with real money across three primary signals:
1. **Corporate Bond Spreads:** Corporate bond yield minus matching-maturity risk-free government yield, quoted in **basis points** ($100\text{ bps} = 1\%$). Useful, but "noisy" because bond illiquidity also pushes spreads wider.
2. **CDS Spreads:** Annual protection fee rate (in bps/year of notional) on a reference entity. No upfront bond funding needed, so it's a cleaner default-risk signal.
3. **Equity Signals:** Because shareholders sit at the bottom of the **seniority** ladder as **residual claimants** who eat the first loss—and stocks trade far more liquidly than bonds—tanking stock prices and spiking **implied volatility** often sound the alarm first.

You can turn an observed annual credit spread and expected recovery rate $R$ (conventionally $40\%$ for **senior unsecured** corporate bonds, meaning $LGD = 1 - R = 60\%$) into a quick market-implied $PD$ using the break-even "credit triangle" approximation:

$$
\text{Implied } PD \approx \frac{\text{Spread}}{1 - R}
$$

In plain English, this just says the extra annual yield investors demand has to roughly cover their expected annual default loss ($\text{Implied } PD \times LGD$). A $200\text{ bps}$ ($0.02$) spread with $40\%$ recovery implies roughly $0.02 / 0.60 \approx 3.33\%$ annual default risk. Notice the sneaky denominator effect: holding spread fixed, assuming a *higher* recovery rate shrinks $1 - R$ and pushes implied $PD$ *up*.

> [!note] Case Takeaway: Kaveri Steels (Market vs. Agency Divergence)
> CRISIL reaffirmed Kaveri Steels at $\text{BBB-}$ (Stable), where historical 1-year default rates sit at $0.17\%$ (and $0.43\%$ in CRISIL's transition study). Meanwhile, its bond spread doubled from $150$ to $300\text{ bps}$ and its stock plunged $35\%$. Plugging $0.03 / 0.60$ gives $\lambda \approx 5\%$—a $4.88\%$ market-implied 1-year $PD$ (**$\sim 28.7\times$** the $0.17\%$ historical rate and **$\sim 11.4\times$** CRISIL's $0.43\%$ rate) and a $22.1\%$ 5-year $PD$. That's the textbook early-warning gap.

Why are market-implied $PD$s *always* higher than historical default rates? Because spread-implied $PD$s live in the **risk-neutral ($\mathbb{Q}$)** world, while historical frequencies live in the **physical ($\mathbb{P}$)** world. The formula dumps the *entire* spread into expected default loss, ignoring the extra return investors demand for **systematic risk aversion** (defaults cluster in recessions), **liquidity risk**, and **volatility/downside fear**.

To avoid crying wolf, analysts **triangulate** across markets: if bond spreads widen, CDS spreads jump, stocks sink, *and* equity volatility spikes together, escalate to the **watchlist** and hedge. If *only* bond spreads jump while CDS and stocks shrug, suspect temporary illiquidity (like forced fund redemptions). One hard boundary applies: market signals only exist for **publicly traded** issuers.

---

# 5.2 Credit Migration Models

The constant-hazard world of Section 5.1 has a blind spot: it treats a borrower as either "alive" or "dead." Over a multi-year loan, borrowers upgrade, downgrade, and slide through intermediate ratings—and a downgrade hurts your bank *today*, even if the borrower hasn't missed a rupee yet. **Credit migration models** map those full journeys using a **rating transition matrix** $P$.

## Anatomy of a Rating Transition Matrix

Built from historical borrower **cohorts** (tracking where each starting rating ends up after one year), every entry $p_{ij}$ is the conditional probability of moving from row $i$ to column $j$. Ordered from $\text{AAA}$ down to Default ($\text{D}$), empirical matrices share four signature traits:

1. **Row-Stochastic:** Every row sums to $1$ (columns do *not*—you have to land somewhere, but multiple grades can migrate into the same bucket).
2. **Diagonal Dominance:** Most borrowers stay put—e.g., CRISIL $\text{AA}$ retains roughly $96.5\%$, upgrades $2.28\%$ to $\text{AAA}$, and defaults only $0.02\%$. Stability cracks sharply below **investment grade ($\text{BBB}$)**.
3. **Downside Asymmetry:** Entries below/right of the diagonal (downgrades) are fatter and stretch across more notches than entries above/left (upgrades).
4. **Absorbing Default State:** The bottom row is $[0, 0, \dots, 0, 1]$ ($p_{DD} = 1$). Even if a bankrupt firm later restructures, the original contract failed, so $\text{D}$ acts as a one-way trapdoor.

To project **$n$ years ahead** without manually tracing thousands of paths, just multiply the matrix by itself: $P^{(n)} = P^n$ (the Chapman–Kolmogorov property). In our 3-state worked example (A, B, D), a borrower starting in A can default in Year 2 via three paths: staying A then defaulting ($1.8\%$), downgrading A → B then defaulting ($0.8\%$), or defaulting immediately ($2.0\%$). That sums to **$4.6\%$**—notice how the indirect downgrade step silently adds $0.8\%$ of hidden risk! Likewise, multiplying your current portfolio vector by $P$ projects next year's headcount cleanly (turning $1{,}000$ A, $500$ B, and $100$ D borrowers into $925$ A, $505$ B, and $170$ D—meaning $70$ new defaults out of $1{,}500$ *performing* accounts, or $\approx 4.7\%$).

> [!warning] Where the Markov Shortcut Breaks Down
> Raising $P$ to the $n$-th power assumes a **homogeneous Markov chain**:
> - **Stationarity:** Today's transition rates stay frozen across booms and recessions (in reality, downgrades and defaults spike together in downturns).
> - **Memorylessness:** Only your *current* rating matters—ignoring **rating momentum**, where recently downgraded firms are much more likely to keep falling than stable peers in the same grade.

## Why Migration Hurts Your Bank *Before* Default

You don't need a single missed payment for a wave of downgrades to bruise earnings and capital. Three channels fire immediately: **Basel RWAs** jump as loans slip into heavier risk-weight buckets; **IFRS 9 / Expected Credit Loss (ECL)** shifts deteriorating loans to **lifetime expected loss** reserves that slash current P&L profit; and **loan pricing** must bake in future downgrade risk upfront.

Across rating buckets, **Portfolio Expected Loss** is simply additive (correlation doesn't change the average, unlike Unexpected Loss):

$$
EL_{\text{portfolio}} = \sum_{i} EAD_i \times PD_i \times LGD_i
$$

In plain English, this just says add up `Exposure × Default Probability × Loss Severity` across every bucket. In the worked example ($LGD = 45\%$), shifting just $50$ units from Bucket A ($1\%$ $PD$) to Bucket B ($3\%$ $PD$) bumps total $EL$ immediately from $13.50$ to $13.95$ ($+0.45$); downgrading all $500$ units of Bucket A jumps $EL$ by $+33.3\%$ to $18.00$.

Over multiple periods, absorbing defaults plus downside asymmetry trigger **expected rating drift**—the gradual erosion of portfolio quality (in the source projection starting at $[500, 300, 200, 0]$, top-tier Bucket A melts from $500 \to 445 \to 398$ while defaults pile up $0 \to 60 \to 112.5$). Worse, recessions spark **correlated migration** magnified by sector or geographic **concentration risk**, which banks counter through **diversification**, **periodic recalibration**, and **stressed transition matrices** ($P_{\text{stress}}$—dialing up downgrades/defaults while trimming retention so rows still sum to $1$). Everything ties into a four-step dynamic risk loop: **Assess** current mix and $EL$ → **Forecast** drift → **Stress-test** with $P_{\text{stress}}$ → **Act** via repricing, provisions, and capital buffers.

---

# 5.3 Option Pricing and Credit Derivatives

Agency transition matrices are great for portfolio planning, but they still move in slow motion. This section unleashes the two real-time market engines that power modern corporate credit: **Merton's (1974) structural option model** (built on Black–Scholes, 1973) and **Credit Default Swaps (CDS)**.

## Merton's Model: Your Firm Is an Option

Picture a firm funded solely by equity and a single zero-coupon bond of face value $D$ due at maturity $T$. Remember the option basics: a **long European call** pays $\max(S_T - K, 0)$ (unlimited upside, floor at zero), while a **short European put** pays $-\max(K - S_T, 0)$ (zero upside, unlimited downside below $K$). *(Watch the jargon trap: in stocks, **long** means owning the share; in options, **long** means the buyer with a right and **short** means the writer with an obligation.)*

Now look at the firm's balance sheet on maturity day $T$:
- **Equity ($E_T$) = Long Call** on assets $V_T$ with strike $D$: pay off the debt and keep the surplus if $V_T > D$; walk away with $\$0$ if $V_T \le D$.
- **Risky Debt ($B_T$) = Risk-Free Bond ($D$) + Short Put** on assets with strike $D$: bondholders get at most $D$ when things go well, and absorb the entire shortfall $D - V_T$ if assets fall short.

That gives a stunning economic insight: **a corporate credit spread is literally the fair price (premium) of the short put option bondholders sell to limited-liability shareholders.**

Assuming log-normal asset value evolution (so assets stay positive and returns compound), Merton's model turns five inputs—current assets $V_0$, asset volatility $\sigma$, debt face value $D$, horizon $T$, and continuously compounded risk-free rate $r$—into **Distance to Default ($d_2$)** and risk-neutral **$PD$**:

$$
d_2 = \frac{\ln(V_0 / D) + \left(r - \frac{1}{2}\sigma^2\right)T}{\sigma\sqrt{T}}, \qquad PD = N(-d_2)
$$

In plain English, $d_2$ counts **how many standard deviations of buffer** sit between expected terminal assets and the debt wall (with $-\frac{1}{2}\sigma^2$ adjusting for volatility drag), and $N(-d_2)$ reads off the standard normal left-tail probability of crossing below $D$. Because it uses the risk-free rate $r$ instead of actual growth $\mu$, this is a **risk-neutral $PD$**—and commercial versions like **Moody's KMV** invert Black–Scholes from observable equity value $E_0$ and equity volatility $\sigma_E$ to uncover the hidden $(V_0, \sigma)$.

### Stress-Test Intuition: Volatility & Leverage Shocks

In the baseline example ($V_0 = 100$, $D = 80$, $T = 1$, $\sigma = 25\%$, $r = 5\%$), a $25\%$ raw asset cushion sounds cozy—yet $\sigma = 25\%$ squeezes $d_2$ down to $\approx 0.97$, giving a hefty **$16.6\%$ implied $PD$**. Two shocks expose the classic **shareholder–bondholder conflict**:
- **Double volatility ($\sigma: 25\% \to 50\%$):** $d_2$ plunges to $\approx 0.30$ and $PD$ **more than doubles to $38.4\%$**. Risky bets enrich shareholders' call option while hammering bondholders' short put.
- **Debt-funded share buyback ($D: 80 \to 90$, $V_0$ unchanged):** Halving the equity cushion ($20 \to 10$) halves $d_2$ to $\approx 0.50$ and **nearly doubles $PD$ to $31.0\%$**.

Merton shines for causal intuition and live equity tracking, though real-world balance sheets have messy multi-maturity debt ladders, coupons, and covenants—not one neat zero-coupon bond.

## Credit Default Swaps (CDS): Credit Protection Without Selling

What if a bank loves its client relationship, doesn't want to dump the corporate bond, *but* desperately wants to offload the default risk? Enter the **Credit Default Swap (CDS)**—a **bilateral**, **synthetic** (derivative) contract between a **protection buyer** and a **protection seller** tied to a **reference entity** (which isn't even part of the deal and gets zero funding from it).

No principal changes hands on Day 1. Instead, the **notional amount** scales cash flows:
- **No credit event:** Buyer pays the annualized **CDS spread** $\times$ notional periodically (e.g., quarterly) until maturity.
- **Credit event occurs:** Premiums stop immediately, the contract ends, and the seller pays the **contingent payout** $(1 - R) \times \text{Notional}$.

Standard **ISDA** contracts define three main credit events: **Bankruptcy**, **Failure to Pay** (missed payment past any contractual **grace period**), and **Restructuring** (distressed principal **haircut**, rate cut, or maturity extension). Ignoring discounting and survival curvature, break-even pricing equates annual premium to expected annual loss:

$$
s \approx (1 - R) \times \lambda
$$

In plain English, the fair annual CDS fee is simply expected annual default loss per dollar insured. On a $\$10\text{M}$ bond with $\lambda = 3\%$ and $R = 40\%$ ($LGD = 60\%$), fair spread is $180\text{ bps}$ ($\$180{,}000$/year or $\$45{,}000$/quarter), and a credit event pays out $\$6\text{M}$—making a dealer quote of $220\text{ bps}$ look $40\text{ bps}$ pricey.

Because bond spreads and CDS spreads price the same default risk, **arbitrageurs** trade the small gap between them—the **CDS–bond basis**—to pull them toward parity. Markets use CDS for three jobs: **hedging** debt quietly, **speculating** (buying protection at $100\text{ bps}$ and unwinding by selling at $300\text{ bps}$ locks in $+200\text{ bps} = \$200{,}000$/year on $\$10\text{M}$), and **live distress monitoring**.

> [!warning] Why a CDS Is *Not* Traditional Insurance (and the 2008 Lesson)
> 1. **No insurable interest required:** Anyone can buy a **naked CDS** on debt they don't own purely to bet on collapse.
> 2. **No statutory insurance reserves:** Bilateral CDS sellers historically didn't hold mandatory reserves, creating lethal **counterparty risk**—if the seller explodes during a crisis, your hedge vanishes. During the **2008 Global Financial Crisis**, **AIG** sold huge volumes of CDS on **mortgage-backed securities** without adequate reserves; correlated housing defaults triggered catastrophic payout calls.

---

# 5.4 Applied Credit Analytics Lab: Retail Scoring & Profit-Optimal Cut-Offs

Everyday retail borrowers don't have traded stocks, corporate bonds, or CDS. So banks rely on **empirical scoring** across the three-stage retail loan lifecycle: **origination** (screening applicants), **disbursal** (handing over cash), and **servicing** (tracking monthly payments and **days past due, DPD**—where $\text{DPD} > 0$ is **delinquency** and $\text{DPD} \ge 90$ is retail **default**). The lab uses $6{,}000$ applicants ($24.2\%$ **bad rate**) across $8$ numeric + $4$ categorical origination features, linked to $72{,}000$ monthly servicing rows ($12$ months $\times 6{,}000$ accounts).

## Part I: Origination Scoring — Simple Beats Fancy

To avoid **preprocessing leakage**, the lab uses a **stratified $70/30$ train–test split** ($4{,}200$ train / $1{,}800$ test) and wraps `StandardScaler` + `OneHotEncoder` inside a `scikit-learn` `Pipeline` + `ColumnTransformer` fitted *strictly* on the training fold. Then it compares test **ROC-AUC** (how well the model ranks a random defaulter riskier than a random non-defaulter):

| Model Family | Test ROC-AUC | Takeaway |
| :--- | :---: | :--- |
| **Logistic Regression** | **$0.6470$** | Winner! Regularized linear model thrives on noisy, monotonic tabular data |
| **XGBoost (Tuned via CV)** | $0.6330$ | Improved from $0.6186$ baseline, still trails Logistic Regression |
| **Random Forest** | $0.6286$ | Decent nonlinear ensemble, slightly overfits limited rows |
| **Neural Network (MLP)** | $0.5486$ | Too data-hungry for $4{,}200$ noisy origination rows |

Evaluating **permutation feature importance** on the *pre-encoded* columns (so multi-category variables stay intact as one concept rather than getting shredded across dummy columns) reveals a clear story: **liquidity buffers dominate**. `checking_account_status` ($0.0514$) and `savings_account_status` ($0.0322$) lead the pack, followed by `monthly_income_inr` ($0.0204$) and `previous_defaults_count` ($0.0188$), while variables like `employment_years`, `housing_status`, and `installment_to_income_ratio` barely move the needle.

## Part II: Behavioural Lift — Respect the Clock!

Once a loan is live, you watch how the borrower *actually behaves*. Watch out for the deadliest rookie bug in credit analytics: **circular target leakage**. If you compute `max_dpd` across all 12 months to build both a feature *and* the target `max_dpd >= 90`, you'll get a fake $\sim 1.00$ offline AUC that blows up in production where the future hasn't happened yet.

```mermaid
flowchart LR
    A["Months 1-6 Observation Window: max_dpd_obs, months_delinquent_obs, last_dpd_obs"] --> B["As-Of Cutoff (End of Month 6)"] --> C["Months 7-12 Performance Window: ever_90dpd_next6m (13.1% bad rate)"]
```

Enforcing this clean non-overlapping temporal wall (holding XGBoost, split, and target identical) reveals massive predictive lift:
- **Application features only:** $0.6777$ test ROC-AUC
- **Application + 6-month behavioural features:** **$0.8566$** test ROC-AUC
- **Behavioural lift:** **$+0.1789$ ROC-AUC**!

That huge $\sim 18$-point jump explains real-world banking strategy: hand out conservative **starter limits** at origination, then unlock **limit increases, renewals, and early collections** once 6 months of clean or shaky repayment data roll in.

## Part III: Profit-Optimal Cut-Offs — Stop Using $0.50$!

ROC-AUC is threshold-free—it tells you ranking quality, not *who gets the loan*. Lending payoffs are brutally **asymmetric**: in the lab, a good loan earns a small **$+6\%$ net interest margin** ($G = 0.06$, interest earned minus funding/operating costs—*not* trading collateral margin), while a bad loan loses **$-55\%$** ($L = 0.55$). One single default wipes out the profits of roughly **$9.17$ good loans**. Setting expected approval profit to zero gives the theoretical break-even default probability:

$$
p^* = \frac{G}{G + L}
$$

In plain English, only approve a loan when its default probability stays below the slice of total payoff swing accounted for by your good-loan gain. Here, $p^* = 0.06 / (0.06 + 0.55) \approx \mathbf{9.84\%}$—nowhere near the naive $0.50$ classifier default!

Sweeping thresholds $t \in [0.02, 0.60]$ on test-set behavioural XGBoost probabilities peaks empirically at **$t^* = 0.08$** (**$64.8\%$ approval rate**, **$45.56$ units total profit**). It differs slightly from $9.84\%$ because of the $0.02$ grid step, finite test noise, and raw probability **miscalibration** (which Week 6 fixes!). Note two final exam takeaways: if loss severity doubles ($-55\% \to -110\%$), break-even $p^*$ drops sharply to $0.06 / 1.16 \approx \mathbf{5.17\%}$ and approvals shrink; and swapping a clean linear scorecard for a black-box ensemble raises **model governance** and **adverse-action explainability** hurdles (legally explaining *why* an applicant was rejected).

---

# Exam Cheat Sheet: Key Points to Write

## Key Terms & Plain-English Meanings

| Term / Acronym | Plain-English Meaning |
| :--- | :--- |
| **Endogenous vs. Exogenous Default** | Endogenous = caused inside the balance sheet ($V < D$, structural); Exogenous = surprise random arrival ($\lambda$, reduced-form). |
| **Hazard Rate ($\lambda$)** | Instantaneous annual default intensity in reduced-form models; drives $S(t) = e^{-\lambda t}$. |
| **Basis Point (bp)** | $0.01\%$ ($100\text{ bps} = 1\%$), removing ambiguity when quoting yields and spreads. |
| **Risk-Neutral ($\mathbb{Q}$) vs. Physical ($\mathbb{P}$) $PD$** | $\mathbb{Q}$ is extracted from market prices (includes risk, liquidity & volatility premia, so $\mathbb{Q} > \mathbb{P}$); $\mathbb{P}$ is historical default frequency. |
| **Row-Stochastic / Absorbing State** | Every row of transition matrix $P$ sums to $1$; Default row $[0, \dots, 0, 1]$ acts as a one-way trapdoor. |
| **Rating Momentum** | Empirical tendency for recently downgraded firms to suffer further downgrades—violates Markov memorylessness. |
| **Distance to Default ($d_2$)** | Number of standard deviations expected terminal log asset value sits above the debt barrier $D$ in Merton's model. |
| **CDS / Naked CDS / CDS–Bond Basis** | Synthetic default-protection contract / buying CDS without owning the debt / small spread gap between CDS and corporate bonds. |
| **DPD (Days Past Due)** | Days a loan payment is overdue ($\text{DPD} > 0$ = delinquency; $\text{DPD} \ge 90$ = retail default). |
| **Circular Target Leakage** | Accidentally using future-window outcomes to construct input features, causing fake $\sim 1.00$ offline AUC. |
| **Adverse-Action Explainability** | Legal/regulatory obligation to give rejected retail borrowers specific, transparent reasons for denial. |

## If Asked in the Exam

- **Compare structural vs. reduced-form models (or Merton vs. market spreads):** Contrast *why* (endogenous $V < D$, causal, unobservable $V_0/\sigma$, capital & stress testing) vs. *when* (exogenous $\lambda$, fits live spreads tightly, pricing & hedging). Mention **Moody's KMV** inverting equity data and **Jarrow–Turnbull / Duffie–Singleton** calibrating to spreads.
- **Explain why market-implied $PD$ beats ratings on timing—yet exceeds historical default rates:** Cite committee lag vs. continuous trading (CRISIL vs. Kaveri Steels: $4.88\%$ implied vs. $0.17\%$ historical). Distinguish $\mathbb{Q}$ vs. $\mathbb{P}$ via systematic risk aversion, bond illiquidity, and volatility fear—and mention multi-signal triangulation to filter liquidity noise.
- **Analyze a credit migration matrix & multi-year portfolio impact:** Hit the 4 matrix properties, $P^n$ path automation (indirect downgrade paths!), Markov breakdowns (macro stationarity & rating momentum), and the 3 *pre-default* impacts (**Basel RWA**, **IFRS 9 lifetime ECL**, **loan pricing**), plus $P_{\text{stress}}$ and the 4-step loop (Assess → Forecast → Stress-test → Act).
- **Apply Merton intuition or CDS mechanics/risks:** Map equity = long call, risky debt = risk-free bond + short put (credit spread = short put premium). Explain volatility and buyback/leverage shocks (shareholder–bondholder conflict). For CDS, state **ISDA's 3 credit events** (Bankruptcy, Failure to Pay, Restructuring), $s \approx (1 - R)\lambda$, and why CDS $\neq$ insurance (**no insurable interest / naked CDS** + **no statutory reserves → 2008 AIG counterparty risk**).
- **Design a retail credit scoring pipeline & approval threshold:** Hit stratified split + training-only `Pipeline`, why simple **Logistic Regression** beat MLP/trees on noisy origination data, **pre-encoded permutation importance**, the **non-overlapping Months 1–6 / 7–12 window** ($+0.1789$ AUC lift), and asymmetric profit break-even **$p^* = G/(G+L)$** (plus miscalibration gap and adverse-action explainability).

## Common Traps to Avoid

- **Trap 1 — Scaling cumulative $PD$ linearly as $\lambda \cdot t$:** Wrong! Because surviving cohorts shrink, $PD(t) = 1 - e^{-\lambda t}$ grows concavely ($\lambda = 2\%$ over $5$ years is $9.52\%$, *not* $10\%$).
- **Trap 2 — Assuming structural models are more accurate at fitting live spreads:** Usually *false*—unobservable $(V_0, \sigma)$ and simplified debt make reduced-form models much tighter for live pricing.
- **Trap 3 — Using "spread" or "long/short" or "margin" carelessly:** Credit spread $\neq$ bid–ask spread $\neq$ CDS spread; option long/short refers to buyer/writer; lending **net interest margin** $\neq$ trading collateral margin.
- **Trap 4 — Using a $0.50$ probability cutoff or overlapping 12-month DPD features:** Asymmetric payoffs ($+6\%$ vs. $-55\%$) push optimal cutoffs near $0.08\text{–}0.10$, and mixing Months 7–12 into predictors creates fake circular target leakage.
