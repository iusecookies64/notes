> [!info] Beginner-Friendly Lean Notes
> **What This Week Answers:** How do banks mathematically estimate **PD, EAD, and LGD** *before* default happens, combine single loans into portfolios where correlation limits diversification, calculate crisis tail losses (**Vasicek WCDR** & **Concentration Risk**), and test whether ML default models survive real-world **population drift**?
> **Read Time:** ~10 min | **Full Detailed Notes:** [Open Original Note](<../../Trimester 4/Financial Risk Analytics/Week 4 - Management of Credit Risk II.md>)
> *(Currency key: **₹** = Indian Rupees; 1 lakh = 100,000; 1 crore = 100 lakh = 10 million.)*

# The Big Picture: Measuring Credit Risk *Before* Default Strikes

Week 3 handled loans *after* distress appeared. **Week 4 flips forward into quantitative risk modeling**—calculating how much a bank could lose *before* a single payment is missed, both on one loan and across thousands of correlated loans!

We build up in four layers: breaking single-loan risk into **PD, EAD, and LGD** and translating them into **Expected vs. Unexpected Loss** (`4.1`) → combining loans into portfolios where **Expected Loss adds up cleanly, but Unexpected Loss depends on correlation** (`4.2`) → deriving joint recession crashes via **Vasicek's WCDR**, **CDO tranches**, and **Pillar 2 Concentration Risk** (`4.3`) → stress-testing five retail **PD models under population drift** (`4.4`).

---

# 4.1 The Three Building Blocks of Credit Risk: PD, EAD & LGD

If a bank approves a ₹1,000 cr credit line and the borrower defaults, the loss is rarely $0\%$ or $100\%$: the client may have used only part of the limit, and selling collateral recovers some cash. Risk models split loss into three pieces:

## 1. Probability of Default (PD) — A *Borrower* Property

An **obligor** (borrower) may hold several **facilities** (term loan, credit card, working capital), but corporate **insolvency** and cross-default clauses usually knock out all contracts together—so **one borrower = one PD across every loan!**

- **Multi-Year Hazard Rate ($\lambda$) & Cumulative PD:** If a borrower has constant annual default intensity (**hazard rate $\lambda$**), survival probability decays smoothly ($S(t) = e^{-\lambda t}$), giving cumulative default probability by year $t$:
  $$
  Q(t) = 1 - e^{-\lambda t}
  $$
  *(Grows slower than linearly because a firm can only default once! Example: $\lambda = 1.5\% \implies Q(1) = 1.49\%$, $Q(2) = 2.96\%$, $Q(5) = 7.23\%$ — below naive $5 \times 1.49\% = 7.45\%$!)*
- **Method A — Market-Implied PD (Bonds & CDS):** Subtracting a safe government bond's **risk-free rate** from a corporate bond's **yield** gives its **credit spread $s(T)$** in **basis points** ($1\text{ bp} = 0.01\%$). The same spread is quoted on **Credit Default Swaps (CDS)** (default-insurance contracts paying $1 - R$ if the firm defaults, where $R$ = expected recovery rate). Setting annual fee $=$ expected payout yields:
  $$
  \lambda = \frac{s(T)}{1 - R}
  $$
  *(Worked check: $240\text{ bps}$ [$2.40\%$] CDS spread with $R = 40\%$ $\implies \lambda = 0.0240 / 0.60 = \mathbf{4.0\%/yr}$ $\implies Q(1) = 1 - e^{-0.04} = \mathbf{3.92\%}$! Subtle insight: holding $s(T)$ fixed, lowering assumed $R$ actually **lowers** implied $\lambda$—worse loss per crash implies fewer crashes!)*
- **Method B — Empirical PD (When No Bonds/CDS Trade):**
  - **External Rating Agencies** (Moody's, S&P, Fitch, CRISIL): Publish **rating transition matrices** and historical default tables—showing a **$>6\times$ cliff jump** across the investment-grade border (**Baa** 1-yr default $= 0.174\%$ $\to$ speculative **Ba** $= 1.110\%$!).
  - **Retail Scorecards & Credit Bureaus (CIBIL):** Logistic models + bureau bands set **risk-based pricing** (e.g., $8.40\%$ for $\text{CIBIL} \ge 800$ vs. $9.15\%$ for $<700$).
  - **Altman's Z-Score (Unrated Manufacturers):**
    $$
    Z = 1.2X_1 + 1.4X_2 + 3.3X_3 + 0.6X_4 + 0.999X_5
    $$
    where $X_1 = \text{Working Capital}/\text{Assets}$, $X_2 = \text{Retained Earnings}/\text{Assets}$, $X_3 = \text{EBIT}/\text{Assets}$, $X_4 = \text{Market Value of Equity}/\text{Book Value of Total Liabilities}$, $X_5 = \text{Sales}/\text{Assets}$. **Zones:** $>3.0$ Safe | $1.8\text{–}2.7$ Caution | $<1.8$ Distress. *(Worked check: WC ₹1.7L, Assets ₹6.7L, RE ₹3L, EBIT ₹0.6L, Sales ₹22L, Mkt Equity ₹3.8L, Debt ₹2.4L $\to Z = 5.46 > 3.0 \to$ **Safe Zone**!)*

## 2. Exposure at Default (EAD) — Facility Drawdown

Fixed **amortizing** term loans shrink predictably along their EMI schedule. On **revolving facilities** (credit cards, overdrafts, cash credit), **asymmetric information** lets desperate borrowers max out **undrawn commitments** right before default! Banks scale the unused portion by the **Loan Equivalent Factor (LEF)** (called **Credit Conversion Factor [CCF]** in Basel):
$$
\text{EAD} = \text{Current Drawn} + \bigl(\text{LEF} \times \text{Undrawn Commitment}\bigr), \qquad \text{LEF} = \frac{b\% - a\%}{100\% - a\%}
$$
*(Here $a\%$ = current usage, $b\%$ = typical usage at default.)*
- *Worked Example:* ₹500 cr limit, ₹250 cr currently drawn ($a = 50\%$), historical default usage $b = 90\%$ $\implies \text{LEF} = (90-50)/(100-50) = \mathbf{80\%}$ $\implies \text{EAD} = 250 + 0.80(250) = \mathbf{\text{₹}450\text{ cr}}$ (nearly $2\times$ today's balance!).

## 3. Loss Given Default ($\text{LGD} = 1 - R$) — A *Facility* Property

Unlike PD, **LGD depends on the specific loan's collateral and seniority** (bankruptcy payout order: **Senior Secured** recovers ~$52.2\%$ $\to$ **Senior Unsecured** ~$37.2\%$ $\to$ **Subordinated** ~$31\%$ $\to$ **Junior Subordinated** ~$24.7\%$). In a **syndicated** (multi-bank) airport loan, if SBI holds the first charge while HDFC/ICICI hold junior claims, all three share the same PD—but HDFC/ICICI face much higher LGD!

**Three Ways to Estimate LGD:** **(1) Market LGD** (from defaulted bond trading prices right after default), **(2) Workout LGD** (for non-traded loans: **net** cash collected after legal/auction costs, **discounted** back to default date!), and **(3) Implied Market LGD** (from pre-default bond spreads).
- *Worked Comparison (₹100 cr bond):* Defaulted peers trade at $52\%$ $\to$ **Market LGD = $48\%$**. An internal 2-year workout collects ₹52 cr minus ₹3 cr legal fees = ₹49 cr undiscounted ($51\%$ loss); discounting 2 years of delay pushes **Workout LGD $>51\%$**!

**Procyclicality & Downturn LGD:** In recessions, PD, EAD, and LGD all worsen *together*! *(Even at identical CIBIL $>800$ and ₹5L limits, a secured vehicle term loan shrinks EAD and keeps resale value, whereas an unsecured credit card maxes out EAD with terrible LGD!)* Separating **TTC** (long-run average), **PIT** (today's economy), and **Downturn** views, Basel/Fed capital rules mandate **Downturn LGD (BLGD)** with a hard **$8\%$ loss floor**:
$$
\text{BLGD} = 0.08 + 0.92 \times \text{ELGD}
$$

## Expected Loss, Unexpected Loss & Basel IRB Capital

$$
\text{EL} = \text{PD} \times \text{EAD} \times \text{LGD}
$$
*Worked Proof (₹1,000 cr book, PD $1\%$, Recovery $50\%$):* Budgeted **$\text{EL} = \text{₹}5\text{ cr}$** ($50\text{ bps}$), covered by pricing/provisions. If a Year 3 recession triples defaults to $3\%$, actual loss hits **₹15 cr**—leaving an **unbudgeted ₹10 cr Unexpected Loss (UL)** that eats **Shareholders' Equity** rupee-for-rupee! *(Products engineer EL differently: Indian **gold loans** cap EAD at $60\%\text{–}70\%$ of gold value [$30\%\text{–}40\%$ haircut] for $>95\%$ recovery [tiny LGD]; **home loans** screen income tightly to crush PD! Recall **F-IRB** = bank models PD only; **A-IRB** = bank models PD, EAD, LGD.)*

> [!warning] Three Classic Parameter Myths
> 1. **PD $\neq$ Expected Loss:** High-PD loans with liquid gold/cash collateral ($\text{LGD} \approx 0$) have tiny EL!
> 2. **EAD $\neq$ Current Balance:** Revolving lines need **LEF/CCF** for pre-default limit drawdowns!
> 3. **LGD is NOT constant:** It shifts sharply with seniority, legal delays, workout costs, and recessions!

**Why Credit VaR Differs from Market VaR:** Market trading returns look roughly symmetric (bell-shaped, so Gaussian **variance–covariance VaR** works reasonably well). Credit losses are **heavily right-skewed** (huge peak near zero + fat crash tail), so Gaussian VaR dangerously understates bank failure risk!

**Basel IRB Capital ($99.9\%$ 1-in-1,000-yr Standard):** Capital bridges $(\text{WCDR} - \text{PD})$ using **Vasicek's WCDR** (derived in `4.3`), plus a corporate **Maturity Adjustment (MA)** penalizing longer tenors $M$ for intermediate downgrade losses (where $b = [0.11852 - 0.05478 \ln(\text{PD})]^2$ and $\text{MA} = \frac{1 + (M-2.5)b}{1 - 1.5b}$):
$$
\text{Capital} = \text{EAD} \times \text{LGD} \times (\text{WCDR} - \text{PD}) \times \text{MA}, \qquad \text{RWA}_{\text{IRB}} = 12.5 \times \text{Capital}
$$
*Worked Comparison (₹100 cr A-rated corporate book, PD $0.1\%$, LGD $60\%$, $M = 2.5$ yrs, WCDR $3.4\%$):* $b \approx 0.247 \implies \text{MA} \approx 1.59 \implies \text{Capital} \approx \mathbf{\text{₹}3.14\text{ cr}}$ and **$\text{RWA}_{\text{IRB}} \approx \text{₹}39.3\text{ cr}$** — vs. **₹50 cr** under SA and **₹100 cr** under Basel I! *(Basel III adds **CCB [$2.5\%$]** and **CCyB [$0\text{–}2.5\%$]** to stop risk-sensitive IRB from causing recession credit crunches.)*

---

# 4.2 Portfolio Aggregation, Diversification & Marginal Pricing

Scaling from 1 loan to $N$ loans introduces the #1 law of credit portfolios:

> [!note] The Golden Portfolio Asymmetry
> - **Portfolio Expected Loss is STRICTLY ADDITIVE** (never depends on correlation!): $\text{EL}_p = \sum_{i=1}^N \text{EL}_i$.
> - **Portfolio Unexpected Loss is NOT ADDITIVE** — it depends on pairwise **covariances**:
>   $$
>   \operatorname{Var}\!\left(\sum_{i=1}^{N} L_i\right) = \sum_{i=1}^{N} \operatorname{Var}(L_i) + \sum_{i=1}^{N}\sum_{j \neq i} \operatorname{Cov}(L_i, L_j)
>   $$
>   *(Zero covariance = pure diversification; negative = natural hedge like oil importer + exporter; positive = shared pain like cement maker + limestone supplier!)*

*Worked EL Addition:* Loan A (₹200 cr, $1\%$, $45\%$ $\to$ ₹0.90 cr) + Loan B (₹150 cr, $2\%$, $60\%$ $\to$ ₹1.80 cr) + Loan C (₹100 cr, $0.5\%$, $40\%$ $\to$ ₹0.20 cr) $\to$ Total EAD ₹450 cr, **$\text{EL}_p = \text{₹}2.90\text{ cr}$** ($0.64\%$) no matter how correlated!

## CreditMetrics & Mark-to-Market Migration Risk

Even without default, a rating downgrade widens required market yields and drops a fixed-rate loan's **mark-to-market (MtM)** value below par (upgrades lift it above par). JPMorgan's **CreditMetrics** (1997) revalues loans across all $8$ rating grades using forward spread curves and extracts portfolio UL/VaR via a **Gaussian copula + Monte Carlo** (replacing $8^N$ brute-force enumeration).

*Worked 2-Loan Independent Migration Example:* Two ₹100 cr loans ($\text{LGD} = 60\%$, default value ₹40 cr): Loan A ($5\%$ upgrade ₹104, $90\%$ same ₹100, $5\%$ default ₹40 $\to E[V_A] = 97.20, \sigma_A = 13.15$); Loan B ($3\%$ ₹102, $88\%$ ₹100, $9\%$ ₹40 $\to E[V_B] = 94.66, \sigma_B = 17.19$). Across the 9 independent joint states:
- Combined expected value $= 97.20 + 94.66 = \mathbf{\text{₹}191.86\text{ cr}}$.
- Combined UL $= \sqrt{172.96 + 295.604} = \mathbf{\text{₹}21.65\text{ cr}}$ — saving **₹8.69 cr** vs. naively summing $\sigma_A + \sigma_B = \text{₹}30.34\text{ cr}$! *(Adding positive correlation leaves expected value unchanged, but piles probability onto `(Default, Default)` above $0.45\%$, pushing $\sigma_p$ back toward ₹30.34 cr!)*

## Granularity, Systematic Risk & Marginal Risk Contribution (MRC)

- **Granularity Effect:** Splitting ₹1 billion ($\text{PD} = 1\%, \text{LGD} = 40\%, \text{EL} = \text{₹}4\text{M}$) into **1,000 independent ₹1M loans** vs. **10 independent ₹100M loans** keeps EL identical, but cuts portfolio loss SD by $1/\sqrt{N}$ — from **₹12.6M** ($1.26\%$) down to **₹1.26M** ($0.13\%$)!
- **Idiosyncratic vs. Systematic Risk:** With equal variances $\sigma^2$ and average pairwise covariance $\bar{c} > 0$:
  $$
  \operatorname{Var}(\bar{L}) = \frac{\sigma^2}{N} + \left(1 - \frac{1}{N}\right)\bar{c} \xrightarrow{N \to \infty} \bar{c} > 0
  $$
  Diversification kills **idiosyncratic** (borrower-specific) risk $\sigma^2/N$, **NEVER systematic** (economy-wide) risk $\bar{c}$! In an infinitely granular single-factor book, $99.9\%$ tail loss becomes additive—justifying Basel RWA summation!
- **Marginal Risk Contribution (MRC — Fair Portfolio Pricing):** Instead of pricing a new loan's standalone volatility, charge for its incremental effect on *total portfolio UL* (cleanly summing $\sum \text{MRC}_i = \text{SD}_{\text{port}}$):
  $$
  \text{MRC}_i = \frac{\operatorname{Cov}(\text{Loss}_i, \text{Loss}_{\text{port}})}{\operatorname{SD}(\text{Loss}_{\text{port}})} = \rho_{i,\text{port}} \times \operatorname{SD}(\text{Loss}_i)
  $$
  *Worked Pricing Example (₹10M loan, PD $2\%$, LGD $45\%$ $\to \text{EL} = \text{₹}90\text{k}$; $200\text{ bps}$ spread = ₹200k income):* Standalone pricing thinks capital cost is ₹900 (fake profit ₹109.1k). Using MRC: at low correlation ($\rho = 0.15$) capital cost is ₹13.5k $\to$ net profit **₹96.5k**; inside an already crowded sector ($\rho = 0.50$) capital cost jumps $3.33\times$ to ₹45k $\to$ net profit drops to **₹65k**!

> [!warning] Three Diversification Myths (All FALSE!)
> 1. *"Diversification lowers Expected Loss."* **False!** EL is linear—diversification cuts **only UL**!
> 2. *"100 separate borrowers = diversified."* **False!** 100 developers in one city all fail in the same local crash!
> 3. *"Diversification protects you in recessions."* **False!** Correlations spike right when crashes hit! *(Basel mandates concentration limits across **5 dimensions**: obligor, sector, geography, facility/product, and counterparty.)*

---

# 4.3 Joint Crashes (Vasicek, CDOs) & Pillar 2 Concentration Risk

## Single-Factor Default Model & Vasicek's WCDR

In a **Merton** structural view, a firm defaults if its asset value drops below its debt—modeled as standardized asset return $X_i < N^{-1}(\text{PD}_i)$. The **Single-Factor Gaussian Copula** splits $X_i$ into a shared economy shock $Z \sim \mathcal{N}(0,1)$ and a firm-specific shock $\varepsilon_i \sim \mathcal{N}(0,1)$ (with pairwise **asset correlation $\rho$**, proxied empirically by stock-return correlation):
$$
X_i = \sqrt{\rho}\, Z + \sqrt{1 - \rho}\, \varepsilon_i
$$
Plugging a severe recession shock $Z = -N^{-1}(X)$ into a huge homogeneous portfolio gives **Vasicek's Worst-Case Default Rate (WCDR)** at confidence level $X$:
$$
\text{WCDR}(T, X) = N\!\left(\frac{N^{-1}(\text{PD}) + \sqrt{\rho}\, N^{-1}(X)}{\sqrt{1 - \rho}}\right)
$$
*(At $\rho = 0$, $\text{WCDR} = \text{PD}$; as $\rho$ rises, WCDR explodes—for $\text{PD} = 1\%$ at $99.9\%$ confidence, WCDR rockets from $1.0\%$ [$\rho=0$] to $14.6\%$ [$\rho=0.2$] to $54.2\%$ [$\rho=0.6$] to $83.6\%$ [$\rho=0.8$]!)*

- *Worked Example (₹10 cr book, PD $1\%$, LGD $60\%$, $\rho = 0.2$, $99.5\%$ confidence):* $N^{-1}(0.01) = -2.326$, $N^{-1}(0.995) = 2.576$ $\implies \text{WCDR} = N(-1.313) \approx \mathbf{9.5\%}$ $\implies \text{Credit VaR}_{99.5\%} = 10 \times 0.60 \times (0.095 - 0.01) = \mathbf{\text{₹}0.51\text{ cr}}$ ($8.5\times$ its ₹6L EL!).

**Basel Asset Correlation Rules (Why Safe Blue-Chips Have *Higher* $\rho$!):**
- **Corporates:** $\rho \approx 0.12\bigl(1 + e^{-50\cdot\text{PD}}\bigr)$ — ranges from **$0.24$** for ultra-safe blue-chips (they rarely fail alone; they mainly fail in big systemic recessions!) down to **$0.12$** for risky firms (mostly idiosyncratic failures).
- **Retail (no MA):** Fixed **$\rho = 0.15$** for residential mortgages (housing/job cycles) and **$\rho = 0.04$** for revolving credit cards (mostly independent household shocks).
- *Worked Retail Mortgage Example (₹50 cr, PD $0.5\%$, LGD $20\%$, $\rho = 0.15$):* $99.9\%$ $\text{WCDR} = N(-1.496) \approx 6.74\%$ $\implies \text{RWA}_{\text{IRB}} = 12.5 \times 50 \times 0.20 \times (0.0674 - 0.005) \approx \mathbf{\text{₹}7.8\text{ cr}}$ — cutting RWA nearly **$70\%$** vs. Basel I's ₹25 cr!

**CDO Tranches & The Surprising Correlation Twist:** **Collateralized Debt Obligations (CDOs)** pool hundreds of loans into priority slices (**tranches**): losses hit the **equity (first-loss) tranche** (e.g., $0\%\text{–}3\%$) first, then **mezzanine**, and **senior tranches** ($15\%\text{–}30\%$) last. Higher correlation $\rho$ widens outcomes (more extreme crashes *AND* more zero-default booms!):
- **Higher $\rho$ HELPS the Equity tranche** (its loss is already capped at $3\%$, so bigger crashes barely hurt it while extra boom states boost payouts!).
- **Higher $\rho$ HURTS the Senior tranche** (it gains nothing from booms but now gets smashed by correlated crashes!).

## Concentration Risk, HHI & Basel Pillar 2 Add-Ons

**Concentration risk** is historically the #1 cause of bank failures, splitting into **Name concentration** (one giant borrower/group) and **Sector/Factor concentration** (e.g., 50 unrelated buyers in one apartment complex). Because Basel Pillar 1 IRB assumes **ASRF** (*Asymptotic Single Risk Factor* — infinite tiny loans + 1 global factor), lumpy or sector-clustered books understate UL and require **Pillar 2 ICAAP** (*Internal Capital Adequacy Assessment Process*) **capital add-ons**!

- **Measuring Name Concentration — Herfindahl–Hirschman Index (HHI):**
  $$
  \text{HHI} = \sum_{i=1}^{N} \left(\frac{\text{EAD}_i}{\text{Total EAD}}\right)^2 \in \left[\frac{1}{N},\ 1\right], \qquad N_{\text{eff}} = \frac{1}{\text{HHI}}
  $$
  *(Worked Comparison — ₹1,000 cr book, PD $3\%$, LGD $45\%$, EL ₹13.5 cr: **Portfolio A** [100 $\times$ ₹10 cr] has $\text{HHI} = 0.01$ and 1 default loses ₹4.5 cr; **Portfolio B** [10 $\times$ ₹100 cr] has **$\text{HHI} = 0.10$** [$10\times$ worse!] and 1 default loses ₹45 cr [>3× annual EL!] $\to$ far heavier UL!)*
- **Sector Concentration & Multi-Factor Models (`CreditPortfolioView`):** HHI is **completely blind to sector clustering** (100 separate real-estate borrowers still show $\text{HHI} = 0.01$!). Multi-factor models link sector PDs to GDP, unemployment, interest rates, and FX. *Proof (Customers X & Y):* Even if X and Y are **conditionally independent** inside each economic state, because both PDs climb together from Growth $\to$ Normal $\to$ Recession, seeing X default warns a recession hit and lifts Y's default odds—creating **strictly positive unconditional correlation**!
- **Real-World Stress Test (₹8,000 cr Commercial Real Estate Book):** Normal baseline ($\text{PD} = 2.5\%, \rho = 15\%$) gives $\text{UL} = \text{₹}560\text{ cr}$. Shocking to a property crash ($\text{PD} = 6\%, \rho = 35\%$) rockets UL to **₹2,120 cr** $\to$ **₹1,560 cr stressed shortfall** added as a **Pillar 2 ICAAP add-on** (or triggers stricter CRE caps)!

---

# 4.4 Applied Lab: Testing PD Model Stability Under Population Drift

Retail/SME PD models trained on past cohorts face **population drift** when inflation, downturns, or changed **underwriting standards** shift new applicants. The Week 4 lab runs a strict **out-of-time** test comparing a historical development cohort against a stressed later cohort across **8 features** (`age`, `monthly_income`, `existing_loans`, `credit_utilization`, `delinquencies_24m`, `employment_years`, `loan_amount`, `dti_ratio` [monthly debt $\div$ gross income]) where **`credit_utilization`, `dti_ratio`, and `delinquencies_24m`** drift sharply upward.

- **Leakage-Free Protocol:** Fit `StandardScaler` + **5 diverse models** *only* on the development sample, freeze them, and measure **rank-order decay**: $\Delta\text{AUC} = \text{AUC}_{\text{dev}} - \text{AUC}_{\text{cur}}$ (comparing **Standard Logistic `C=10`**, **Strong-$L_2$ Regularized Logistic `C=0.05`**, **Random Forest**, **XGBoost**, and **MLP Neural Net**).
- **Three Key Deployment Lessons:**
  1. **Peak Training Fit $\neq$ Deployment Safety:** Trees (`RandomForest`, `XGBoost`) and MLPs often win in-sample, but **extrapolate poorly** when `dti_ratio` or `credit_utilization` push past training limits (tree leaves flatten into constant plateaus outside training splits $\to$ bigger $\Delta\text{AUC}$ than smooth linear log-odds!).
  2. **Strong $L_2$ Regularization (`C=0.05`) = Drift Insurance:** Shrinking weights prevents memorizing historical noise and protects out-of-time stability!
  3. **Live Monitoring Without Waiting for Defaults:** Track score-distribution shifts via **PSI** (*Population Stability Index* across score deciles) and single-feature shifts via **CSI** (*Characteristic Stability Index* on `dti_ratio` or `credit_utilization`).

---

# Quick Exam Cheat Sheet

## Plain-English Word List

| Term | Simple Meaning |
| :--- | :--- |
| **Hazard Rate ($\lambda$) & CDS** | Instant yearly default intensity ($Q(t)=1-e^{-\lambda t}$) / credit default swap insurance giving $\lambda = s(T)/(1-R)$. |
| **LEF / CCF** | Fraction of an unused revolving credit limit expected to be drawn right before default ($\frac{b\%-a\%}{100\%-a\%}$). |
| **Market vs. Workout LGD** | Inferred from defaulted bond prices vs. discounted net cash collected after legal/workout expenses. |
| **Downturn LGD (BLGD)** | Stressed recession LGD mandated by regulators: $0.08 + 0.92\times\text{ELGD}$ (hard $8\%$ floor). |
| **CreditMetrics & Migration** | Models loan mark-to-market value gains/losses from rating upgrades/downgrades via Gaussian copula + Monte Carlo. |
| **Granularity & Systematic Risk** | Splitting into $N$ small loans cuts firm-specific SD by $1/\sqrt{N}$, but economy-wide risk $\bar{c}$ never disappears. |
| **MRC** | Marginal Risk Contribution ($\rho_{i,\text{port}}\cdot\text{SD}_i$) — fair portfolio capital cost of adding loan $i$. |
| **Vasicek WCDR** | $99.9\%$ crisis default rate from the single-factor model $X_i = \sqrt{\rho}\,Z + \sqrt{1-\rho}\,\varepsilon_i$. |
| **CDO Tranches** | Equity (first-loss), mezzanine, senior slices — higher $\rho$ **helps** equity and **hurts** senior! |
| **ASRF, HHI & Pillar 2 ICAAP** | Pillar 1 infinite-loan 1-factor rule / Name-concentration score $\sum w_i^2$ / extra capital add-ons for concentration. |
| **Population Drift, PSI & CSI** | Borrower shift over time / live score-shift monitor (PSI) & single-feature shift monitor (CSI). |

## How to Answer Typical Subjective Exam Questions

1. **"Explain PD, EAD, and LGD—clarifying which are borrower- vs. facility-specific—and how they build EL and IRB Capital."** — Show **PD** is obligor-specific (market-implied $\lambda = s/(1-R)$, ratings, CIBIL, Altman Z-Score), **EAD** captures revolving drawdowns via **LEF/CCF** (₹500 cr limit, $50\%\to 90\%$ usage $\to \text{EAD} = \text{₹}450\text{ cr}$), and **LGD** is facility-specific (seniority ladder, Market vs. discounted net Workout LGD, **Downturn BLGD** $0.08 + 0.92\text{ELGD}$). Contrast **EL** (pricing/provisions) vs. **UL** (right-skewed tail in equity; why Gaussian Market VaR fails; Basel IRB capital + corporate MA).
2. **"Why is Portfolio Expected Loss additive while Unexpected Loss is not? Explain Granularity and MRC pricing."** — Write $\text{EL}_p = \sum \text{EL}_i$ vs. portfolio variance with pairwise covariances (cite the 2-loan migration ₹8.69 cr diversification saving). Show **Granularity** ($1/\sqrt{N}$ kills idiosyncratic risk $\sigma^2/N$ but leaves systematic floor $\bar{c}$). Use the **₹10M loan MRC example** ($\rho=0.15 \to \text{₹}96.5\text{k}$ profit vs. $\rho=0.50 \to \text{₹}65\text{k}$) and debunk the 3 diversification myths.
3. **"Derive the intuition of Vasicek's WCDR, explain Basel's corporate vs. retail correlations, and show how correlation affects CDO tranches."** — Walk from Merton default ($X_i < N^{-1}(\text{PD})$) and $X_i = \sqrt{\rho}\,Z + \sqrt{1-\rho}\,\varepsilon_i$ to Vasicek's WCDR (₹10 cr 99.5% VaR = ₹0.51 cr). Explain why blue-chip corporates have *higher* $\rho$ ($0.24$ vs. $0.12$) than risky firms, while retail cards have $\rho = 0.04$ vs. mortgages $0.15$. Explain the **CDO correlation twist** (higher $\rho$ helps Equity via capped loss + boom upside, hurts Senior via crash tails).
4. **"Why does Basel Pillar 1 IRB miss concentration risk, and how do banks measure Name vs. Sector concentration?"** — Explain **ASRF** assumptions (infinite granularity + single global factor) failing on lumpy or sector-heavy books $\to$ **Pillar 2 ICAAP add-ons**. Compute **HHI** (100 $\times$ ₹10 cr [$\text{HHI}=0.01$] vs. 10 $\times$ ₹100 cr [$\text{HHI}=0.10$]), note HHI is blind to **sector clustering**, explain macro-induced correlation (Customer X & Y / `CreditPortfolioView`), and cite the **₹8,000 cr CRE stress test** (+₹1,560 cr Pillar 2 shortfall).
5. **"Why can a complex tree/neural PD model underperform regularized logistic regression under population drift, and how do banks monitor drift live?"** — Explain **out-of-time** testing (`dti_ratio`, `credit_utilization`, `delinquencies_24m` spiking) with train-only scaling and $\Delta\text{AUC}$. Show trees output flat plateaus past training bounds while **strong-$L_2$ logistic regression (`C=0.05`)** extrapolates smoothly. Close with label-free live monitoring via **PSI** (score deciles) and **CSI** (individual features).
