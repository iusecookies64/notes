# 0.1 Master Course Architecture — The Broad Scheme of Financial Risk Analytics

If you zoom out across all thirteen weeks of **Financial Risk Analytics**, the syllabus is not a list of thirteen isolated topics—it is **one continuous, closed-loop decision engine** for a modern bank. Every concept you study answers one of five linked executive questions:

1. **Institutional Arena (Weeks 1–3):** *What credit products do we originate, how do we legally govern and monitor them, how do accounting rules recognize impairment, and what Basel capital and liquidity floors constrain the bank?*
2. **Credit Loss Physics (Weeks 4–5):** *How does a loan translate mathematically into Expected Loss (priced and provisioned) versus Unexpected Loss (capitalized), how do correlations and concentration shape a portfolio, and which theoretical families model default?*
3. **Granular Estimation Engines (Weeks 6–9):** *How do we statistically and algorithmically estimate $PD$, $EAD$, and $LGD$, and deploy them inside the two great banking franchises—Retail Credit Scorecards and Corporate Internal Rating Systems?*
4. **Complex Exposures, Transfer & Tail Risk (Weeks 10–12):** *How do we extend credit analytics to bilateral OTC derivatives ($CVA$) and forward-looking accounting (IFRS 9 $ECL$), actively restructure or transfer risk via securitisation and credit derivatives, and measure whole-portfolio Credit VaR?*
5. **Capital Allocation & Strategic Pricing (Week 13):** *How do we aggregate Credit, Market, Operational, and Business Risk into Enterprise Economic Capital, allocate capital back to business units, price every new loan above the RAROC hurdle rate, and steer origination back in Week 1?*

Running vertically alongside all five layers is a **Cross-Cutting Applied AI/ML & Model Governance Spine**—covering unsupervised clustering and anomaly detection, supervised $PD$/rating models, fast ML surrogates for Monte Carlo engines, population drift diagnostics, and profit-optimal decision thresholds.

## Master End-to-End Course Flowchart (Weeks 1–13)

```mermaid
flowchart TD
    %% Semantic dark-and-light friendly styles
    classDef foundation fill:#1e293b,stroke:#38bdf8,stroke-width:2px,color:#f8fafc
    classDef regulation fill:#2b2113,stroke:#f59e0b,stroke-width:2px,color:#fef3c7
    classDef physics fill:#162c2b,stroke:#2dd4bf,stroke-width:2px,color:#f0fdfa
    classDef engine fill:#1b2838,stroke:#60a5fa,stroke-width:2px,color:#eff6ff
    classDef advanced fill:#271e38,stroke:#c084fc,stroke-width:2px,color:#faf5ff
    classDef strategic fill:#331a22,stroke:#f87171,stroke-width:2px,color:#fef2f2
    classDef mlspine fill:#172536,stroke:#34d399,stroke-width:1.8px,stroke-dasharray:5 3,color:#ecfdf5

    subgraph L1["Layer 1: Banking Operations, Accounting & Regulation (Weeks 1–3)"]
        W1["Week 1: Banking, Products, 5 Cs, Covenants, SMA/NPA & Resolution"]:::foundation
        W2["Week 2: Basel I–III Stack, SA vs IRB, CAR & PCA"]:::regulation
        W3["Week 3: 7 Risk Types, 5 Sources, Impairment, Provisions & Tax Shield"]:::foundation
        W1 -->|"Asset quality & NPA rules"| W3
        W3 -->|"Dual squeeze on CAR"| W2
    end

    subgraph L2["Layer 2: Credit Loss Physics & Model Paradigms (Weeks 4–5)"]
        W4["Week 4: EL vs UL, Vasicek WCDR, Correlation & Concentration"]:::physics
        W5["Week 5: Structural (Merton/KMV), Reduced-Form, Migration & CDS"]:::physics
        W4 <-->|"Single-factor vs multi-period dynamics"| W5
    end

    subgraph L3["Layer 3: Granular Parameter & Segment Engines (Weeks 6–9)"]
        W6["Week 6: PD Estimation — PIT/TTC, Logit, Bayesian & ML"]:::engine
        W7["Week 7: EAD (LEF/CCF) & LGD (Workout, Waterfall, Downturn, MA)"]:::engine
        W8["Week 8: Retail Scorecards — WoE/IV, PDO, Bureaus & Reject Inference"]:::engine
        W9["Week 9: Corporate Ratings — Quantitative/Qualitative, Z-Score & EWS"]:::engine
        W6 -->|"PD engine"| W8
        W6 -->|"PD calibration"| W9
        W7 -->|"Retail QRE/Mortgage EAD & LGD"| W8
        W7 -->|"Seniority, collateral & MA"| W9
    end

    subgraph L4["Layer 4: Complex Exposures, Transfer & Tail Risk (Weeks 10–12)"]
        W10["Week 10: Counterparty Risk (CCR), Netting/CSA, CVA/DVA & IFRS 9 ECL"]:::advanced
        W11["Week 11: Credit Risk Transfer — Loan Sales, CDS/TRS & Securitisation"]:::advanced
        W12["Week 12: Portfolio Credit VaR — CreditMetrics vs CreditRisk+"]:::advanced
    end

    subgraph L5["Layer 5: Enterprise Capital, Pricing & Strategic Steering (Week 13)"]
        W13["Week 13: Risk Pricing, RAROC, Hurdle Rate & Economic Capital Aggregation"]:::strategic
    end

    subgraph ML["Cross-Cutting Spine: Applied AI/ML & Model Governance (Weeks 1–13 Labs)"]
        M1["Unsupervised: K-Means (W1) & Autoencoder Pre-AQR (W3)"]:::mlspine
        M2["Supervised & Drift: Stress Logit (W2), Drift L2 (W4), 5-Model PD (W6), MRM Validation (W7)"]:::mlspine
        M3["Segment & Surrogates: Behaviour Lift (W5), Parceling (W8), OLS vs Trees (W9), CVA/Tranche Surrogates (W10–11)"]:::mlspine
        M4["Decision Optimization: Profit Cut-Offs (W5, W12) & Repricing Acceptance RAROC (W13)"]:::mlspine
    end

    %% Vertical pipeline connections (pure node-to-node for rock-solid Dagre layout)
    W2 -->|"Basel rules & capital floors"| W4
    W3 -->|"NPA & loss asymmetry"| W4
    W4 -->|"PD, EAD, LGD & correlation"| W6
    W4 -->|"Facility exposure & LGD"| W7
    W5 -->|"Model paradigms & calibration"| W6
    W8 -->|"Granular retail books"| W11
    W8 -->|"Retail PD, EAD, LGD"| W12
    W9 -->|"Corporate ratings & transitions"| W12
    W6 -->|"PIT PD curves"| W10
    W7 -->|"LGD & exposure structure"| W10
    W5 -->|"Risk-neutral spreads & CDS"| W10
    W5 -->|"Transition matrices & CDS"| W11
    W10 -->|"Trading-book CVA VaR & ECL"| W13
    W11 -->|"Capital relief & hedging levers"| W13
    W12 -->|"Credit VaR minus EL = Credit EC"| W13

    %% Strategic feedback loop closing the cycle
    W13 ==>|"Closed Feedback Loop: Risk-Based Pricing, Capital Limits & Origination Steering"| W1

    %% Cross-cutting ML spine links
    M1 -.->|"Audit & clustering"| W3
    M2 -.->|"Validation, XAI & drift"| W6
    M3 -.->|"Surrogate acceleration"| W10
    M4 -.->|"Thresholding & repricing"| W13

    style L1 fill:transparent,stroke:#38bdf8,stroke-width:1.5px
    style L2 fill:transparent,stroke:#2dd4bf,stroke-width:1.5px
    style L3 fill:transparent,stroke:#60a5fa,stroke-width:1.5px
    style L4 fill:transparent,stroke:#c084fc,stroke-width:1.5px
    style L5 fill:transparent,stroke:#f87171,stroke-width:1.5px
    style ML fill:transparent,stroke:#34d399,stroke-width:1.5px,stroke-dasharray:4 4
```

> [!note] How to Read the Big Picture
> Notice the **double-arrow closed feedback loop** returning from **Week 13** back to **Week 1**. Risk analytics is never a passive post-mortem exercise: once the portfolio engine calculates Credit VaR (Week 12) and Enterprise Economic Capital (Week 13), the resulting **RAROC hurdle rate** directly dictates which loans get approved, how much credit spread is charged, which exposures are hedged or securitised (Week 11), and how lending limits are set at origination (Week 1).

## Course Navigation Index (Weeks 1–13)

| Week | Note Link | Pillar | Core Role in the Broad Scheme | Applied ML / Analytics Lab |
| :--- | :--- | :--- | :--- | :--- |
| **1** | [[Week 1 - Introduction to Banking, Credit Products and Legal Aspects]] | I. Arena | Origination, 4 loan products, 5 Cs, loan agreements, EWS/SMA, IRAC/NPA, restructuring | Bank risk ratios, composite score & K-Means clustering ($k=3$) |
| **2** | [[Week 2 - Regulatory Framework for Credit Risk]] | I. Arena | Basel I–III capital tiers, buffers, leverage/liquidity, SA vs. IRB, CAR & PCA | Logistic regression CAR breach stress test (+ XGBoost RWA density) |
| **3** | [[Week 3 - Management of Credit Risk I]] | I. Arena | 7 risk types, 5 risk sources, impairment stages, provisioning, PCR, write-off tax shield | Unsupervised Autoencoder anomaly detection pre-AQR |
| **4** | [[Week 4 - Management of Credit Risk II]] | II. Physics | $PD/EAD/LGD$, $EL$ vs. $UL$, Vasicek $WCDR$, Gaussian copula, granularity & concentration | 5-model PD robustness under population drift ($L_2$ drift insurance) |
| **5** | [[Week 5 - Management of Credit Risk III]] | II. Physics | Structural (Merton/KMV) vs. Reduced-Form, market signals, transition matrices & CDS | Origination scoring, 6-month behavioural lift & profit-optimal cut-off |
| **6** | [[Week 6 - Credit Risk Modelling - Estimation of PD]] | III. Engines | PIT vs. TTC $PD$, bucketing, Discriminant/Logit/Bayesian vs. SVM/RF/MLP, ROC/Gini | 5-model bureau PD benchmark & decile calibration |
| **7** | [[Week 7 - Credit Risk Modelling - Estimation of EAD and LGD]] | III. Engines | Fund vs. non-fund exposures, $LEF/CCF$, recovery waterfall, downturn & economic $LGD$, $MA$ | CCF regression, discounted $LGD$ & 3-pillar MRM validation (LR vs. RF) |
| **8** | [[Week 8 - Credit Risk Modelling - Retail Credit Scorecards]] | III. Engines | Regulatory retail $\rho$, App vs. Behav scorecards, WoE/IV, PDO scaling, bureaus & overrides | Macro bureau trends & Reject Inference via Parceling |
| **9** | [[Week 9 - Credit Risk Modelling - Corporate Credit Rating Models]] | III. Engines | Internal ratings, quantitative + qualitative pillars, Altman Z, pricing, EWS & migration | 3-model governance lab: OLS vs. RF vs. XGBoost (accuracy vs. explainability) |
| **10** | [[Week 10 - Credit Risk Modelling - Counterparty Credit Risk]] | IV. Enterprise | Bilateral CCR, ISDA netting/CSA, PFE/EE, IFRS 9 3-stage ECL, CVA/WWR/DVA & CVA VaR | CVA surrogate regressors (RF/MLP/XGB) & stress extrapolation failure |
| **11** | [[Week 11 - Credit Risk Modelling - Securitisation of Loan Portfolios]] | IV. Enterprise | Loan sales, credit derivatives, SPV true sale, tranching waterfall, credit enhancement, CDOs | Waterfall simulation & `XGBRegressor` tranche loss surrogate |
| **12** | [[Week 12 - Value at Risk for Credit Risk]] | IV. Enterprise | Credit VaR vs. Market VaR, $\mathbb{P}$ vs. $\mathbb{Q}$, CreditMetrics (MTM) vs. CreditRisk+ (Actuarial) | Imbalanced classifier benchmark & profit-optimal thresholding |
| **13** | [[Week 13 - Risk Pricing, RAROC and Economic Capital Modelling]] | V. Strategy | RAROC/RORAC, risk-based pricing, loss moments, 4 EC aggregation methods & unit allocation | Logistic repricing acceptance & acceptance-weighted $\mathbb{E}[\text{RAROC}]$ |

---

# 0.2 Pillar I — Banking Operations, Credit Lifecycle, Accounting & Basel Regulation (Weeks 1–3)

Before touching a single statistical distribution or machine learning pipeline, a credit risk analyst must understand **what is legally being lent, where risk enters the balance sheet, how distress is recognized in accounting, and what regulatory walls stop a bank from over-leveraging**. Pillar I combines [[Week 1 - Introduction to Banking, Credit Products and Legal Aspects]], [[Week 2 - Regulatory Framework for Credit Risk]], and [[Week 3 - Management of Credit Risk I]] into two tightly linked maps: first a **Classification Map** of products, underwriting, and risk taxonomies, and second a **Lifecycle & Regulatory Flow** tracing distress from a performing loan all the way to Basel III capital impact.

## Chart 2A: Classification of Borrowers, Loan Products, Underwriting & Credit Risk Taxonomies

```mermaid
flowchart LR
    classDef root fill:#0f172a,stroke:#facc15,stroke-width:2.5px,color:#fefce8
    classDef branch fill:#1e293b,stroke:#38bdf8,stroke-width:2px,color:#f8fafc
    classDef leaf fill:#182230,stroke:#94a3b8,stroke-width:1.4px,color:#e2e8f0
    classDef risk fill:#2c1d27,stroke:#f87171,stroke-width:1.6px,color:#fef2f2

    ROOT["Credit Universe (Weeks 1 & 3)"]:::root

    %% Branch 1: Borrowers & Products
    ROOT --> B1["1. Borrowers & Loan Products (W1, W7)"]:::branch
    B1 --> B1_Bor["Borrower Split: Retail (Granular, Score-Driven) vs Corporate (Concentrated, Audited Financials)"]:::leaf
    B1 --> B1_Prod["4 Functional Loan Products"]:::branch
    B1_Prod --> P1["Term Loans — CapEx, 3–10y, Amortizing, Fixed Charge"]:::leaf
    B1_Prod --> P2["Working Capital (CC/OD) — OpEx, < 1y Revolving, Floating Charge"]:::leaf
    B1_Prod --> P3["Mortgages / LAP / Gold — 15–30y, Real Asset Security (Lowest Risk)"]:::leaf
    B1_Prod --> P4["Consumer Loans — 2–5y, Personal Income, Often Unsecured (Highest Risk)"]:::leaf
    B1 --> B1_NFB["Off-Balance Sheet Non-Fund Facilities (W3, W7): Bank Guarantees & Letters of Credit"]:::leaf

    %% Branch 2: Underwriting & Legal Governance
    ROOT --> B2["2. Underwriting & Legal Architecture (W1)"]:::branch
    B2 --> B2_Can["Traditional Canons: 5 Cs (Character, Capacity, Capital, Collateral, Conditions) + CCC, PARTS, CAMPARI"]:::leaf
    B2 --> B2_6S["6-Step Credit Analysis: Credit File → Financials → Qualitative → Due Diligence → Internal Rating → Credit Memo"]:::leaf
    B2 --> B2_Gov["Discretionary Lending Hierarchy: Junior Officer → Senior Mgr → Credit Committee → Board"]:::leaf
    B2 --> B2_Leg["5-Part Loan Agreement: Commercial Terms · Security Package · Conditions Precedent · Reps & Warranties · Covenants & Events of Default"]:::leaf

    %% Branch 3: 7 Types of Credit Risk & Bank Books
    ROOT --> B3["3. Seven Types of Credit Risk & Bank Books (W3)"]:::branch
    B3 --> T1["Default Risk — Missed Principal or Interest"]:::risk
    B3 --> T2["Counterparty Risk — Pre-Settlement OTC Derivatives & FX (W10)"]:::risk
    B3 --> T3["Settlement Risk — Unreciprocated Delivery Leg"]:::risk
    B3 --> T4["Concentration Risk — Single-Name, Sector & Geography (W4)"]:::risk
    B3 --> T5["Credit Spread / Migration Risk — Downgrade Value Erosion (W5, W12)"]:::risk
    B3 --> T6["Country / Sovereign Risk — Political & Transfer/FX Controls"]:::risk
    B3 --> T7["Credit Liquidity Risk — Inability to Sell/Hedge in Thin Markets (W11)"]:::risk
    B3 --> Books["3 Bank Books: Banking Book · Off-Balance Sheet Commitments · Trading Book (Daily MTM)"]:::leaf

    %% Branch 4: 5 Sources of Credit Risk
    ROOT --> B4["4. Five Sources of Credit Risk (W3)"]:::branch
    B4 --> S1["Borrower-Related (Drives PD): Cash Flows, Debt/EBITDA, Governance, Fund Diversion"]:::leaf
    B4 --> S2["Transaction-Related (Drives LGD): Defective Titles, Illiquid Collateral, Term Mismatch, Weak EWS"]:::leaf
    B4 --> S3["Industry / Sector-Level: Cyclical vs Defensive, Policy Shocks, Sector Concentration Ratio"]:::leaf
    B4 --> S4["Macroeconomic / External: Slowdowns, Rate Hikes, FX Shocks, Black Swans"]:::leaf
    B4 --> S5["Off-Balance Sheet / Non-Loan: Crystallization of Guarantees, LCs & Underwriting"]:::leaf
```

## Chart 2B: Credit Lifecycle Deterioration, IRAC Provisioning, Resolution & Basel III Stack

Watch how a deteriorating loan triggers two synchronized cascades: on the **accounting & workout side** (left), overdue days shift income recognition from accrual to cash and escalate provisioning; on the **regulatory capital side** (right), non-deductible provisions shrink Tier 1 capital while higher NPA risk weights inflate $RWA$, creating the **Dual Squeeze on CAR** that can pull a bank into RBI Prompt Corrective Action (PCA).

```mermaid
flowchart TD
    classDef healthy fill:#132a24,stroke:#34d399,stroke-width:2px,color:#ecfdf5
    classDef warn fill:#2e2412,stroke:#facc15,stroke-width:2px,color:#fefce8
    classDef danger fill:#33191e,stroke:#f87171,stroke-width:2px,color:#fef2f2
    classDef action fill:#1e293b,stroke:#38bdf8,stroke-width:1.8px,color:#f8fafc
    classDef basel fill:#251d36,stroke:#c084fc,stroke-width:1.8px,color:#faf5ff
    classDef accent fill:#0f172a,stroke:#f59e0b,stroke-width:2px,color:#fef3c7

    subgraph ACCT["Loan Lifecycle, EWS, IRAC Impairment & Resolution (Weeks 1 & 3)"]
        STD["Standard Asset (0 DPD) — Accrual Basis · General Prov: 0.25%–1.0% · IFRS 9 Stage 1"]:::healthy
        EWS["Early Warning Signals (EWS) & Altman Z-Score (Safe > 2.99 · Grey 1.81–2.99 · Distress < 1.81)"]:::warn
        SMA0["SMA-0 (1–30 DPD or Incipient Stress)"]:::warn
        SMA1["SMA-1 (31–60 DPD)"]:::warn
        SMA2["SMA-2 (61–90 DPD) — Mandatory CRILC & JLF Trigger · IFRS 9 Stage 2 Parallel"]:::warn
        NPA["NPA Trigger (> 90 DPD / Out of Order / Crop Seasons) — Borrower-Wise · Cash Basis & Interest Reversal"]:::danger
        SUB["Substandard (≤ 12m NPA) — Prov: 15% Sec / 20% Infra / 25% Unsec"]:::danger
        DOUBT["Doubtful (> 12m NPA: D1 25%, D2 40%, D3 100% Sec · 100% Unsec) · IFRS 9 Stage 3 Parallel"]:::danger
        LOSS["Loss Asset (Uncollectible) — 100% Prov or Write-Off (Tax Shield = Write-Off × Tax Rate, Legal Claim Intact)"]:::danger
        PCR["PCR ≥ 70% Floor + Floating (Countercyclical) & Accelerated (Anti-Evergreening) Provisions"]:::action

        STD --> EWS --> SMA0 --> SMA1 --> SMA2 --> NPA --> SUB --> DOUBT --> LOSS
        SUB --> PCR
        DOUBT --> PCR
        LOSS --> PCR

        WORKOUT{"Workout NPV Decision (Early Turnaround ~70% vs Delayed Liquidation ~35%)"}:::accent
        RESTR["Restructuring (Temporary Stress): Viability (ROCE > 5y G-Sec+2%, DSCR > 1.25, LLR ≥ 1.4) · JLF (≥ 75% Value & ≥ 60% Count) · CDR, FITL, SDR (> 51% Equity), S4A"]:::action
        RECOV["Recovery / Insolvency (Structural Stress): SARFAESI Enforcement, Liquidation & IBC 2016"]:::action

        SMA2 --> WORKOUT
        NPA --> WORKOUT
        WORKOUT -->|"Viable"| RESTR
        WORKOUT -->|"Non-Viable"| RECOV
    end

    subgraph REG["Basel Evolution, Measurement Approaches & Basel III Stability Stack (Week 2)"]
        B1["Basel I (1988): Coarse Buckets (0/20/50/100%) · Cooke Ratio ≥ 8%"]:::basel
        B2["Basel II (2004): 3 Pillars — P1 Min Capital (Credit/Market/Op) · P2 Supervisory Review · P3 Market Discipline"]:::basel
        MEAS{"Credit RWA Approaches"}:::accent
        SA["Standardised Approach (SA): External Ratings + CRM (Simple Substitution / Comprehensive Haircuts)"]:::action
        FIRB["Foundation IRB (F-IRB): Bank Estimates PD · Regulator Sets LGD (45%), EAD, M"]:::action
        AIRB["Advanced IRB (A-IRB): Bank Estimates PD, LGD, EAD & M · RWA = 12.5 × K"]:::action

        B3["Basel III (2010+) Six-Layer Stability Stack"]:::basel
        TIERS["Capital Quality Tiers: CET1 ≥ 4.5% · Tier 1 (CET1+AT1) ≥ 6.0% · Total Capital ≥ 8.0% (RBI ≥ 9.0%)"]:::basel
        BUFF["100% CET1 Buffers: CCB +2.5% (10.5% Global / 11.5% RBI) · CCyB 0–2.5% · G-SIB/D-SIB HLA"]:::basel
        LEVLIQ["Non-Risk Backstops: Leverage Ratio ≥ 3% · LCR ≥ 100% (30d Stress) · NSFR ≥ 100% (1y Structural)"]:::basel

        CAR["CAR = (Tier 1 + Tier 2) / (RWA_Credit + RWA_Market + RWA_Op) → Lending Ceiling RWA_max = Capital / CAR_min"]:::accent
        PCA["RBI Prompt Corrective Action (PCA): Dividend Curbs → Branch Freeze → Lending Growth Caps"]:::danger

        B1 --> B2 --> MEAS
        MEAS --> SA
        MEAS --> FIRB
        MEAS --> AIRB
        B2 --> B3
        B3 --> TIERS --> BUFF --> CAR
        B3 --> LEVLIQ
        SA --> CAR
        FIRB --> CAR
        AIRB --> CAR
        CAR -->|"Breach / Stress"| PCA
    end

    LOSS -.->|"Dual Squeeze: Non-Deductible Provisions Cut Tier 1 & High NPA Risk Weights Inflate RWA"| CAR

    style ACCT fill:transparent,stroke:#f87171,stroke-width:1.5px
    style REG fill:transparent,stroke:#c084fc,stroke-width:1.5px
```

> [!summary] Pillar I Takeaway
> Accounting rules (IRAC, SMA, provisioning) and prudential regulation (Basel III, CAR, PCA) are tightly coupled. Because **NPA provisions are not tax-deductible** while **qualifying write-offs generate a tax shield**, and because deteriorating assets simultaneously shrink Tier 1 equity and swell $RWA$, early detection at the **SMA-0 to SMA-2 stage** is both a recovery imperative ($\approx 70\%$ vs. $\approx 35\%$) and a capital preservation imperative.

---

# 0.3 Pillar II — Credit Loss Physics, Portfolio Dynamics & Modelling Paradigms (Weeks 4–5)

Once the operational and regulatory guardrails are clear, [[Week 4 - Management of Credit Risk II]] and [[Week 5 - Management of Credit Risk III]] build the **mathematical engine** underneath every quantitative credit model in the second half of the course. Two big ideas organize Pillar II:

1. **The Asymmetry of Credit Loss:** Unlike market returns, lending payoffs are capped on the upside (interest spread) and severely exposed on the downside (principal loss). This forces a sharp split between **Expected Loss ($EL$)**—the predictable average cost covered by pricing and provisions—and **Unexpected Loss ($UL$)**—the fat right tail absorbed by equity capital via correlated portfolio mechanics.
2. **The Five Ways to Model Default:** You can approach default empirically from accounting data, structurally from firm asset values (asking *why* a firm defaults), via reduced-form hazard intensities (asking *when* default arrives), via discrete rating migration chains, or directly from forward-looking market prices and CDS spreads.

## Chart 3: Credit Loss Decomposition, Portfolio Concentration & Modelling Paradigms

```mermaid
flowchart TD
    classDef hub fill:#0f172a,stroke:#facc15,stroke-width:2.5px,color:#fefce8
    classDef left fill:#162c2b,stroke:#2dd4bf,stroke-width:1.8px,color:#f0fdfa
    classDef right fill:#1b2838,stroke:#60a5fa,stroke-width:1.8px,color:#eff6ff
    classDef leaf fill:#1e293b,stroke:#94a3b8,stroke-width:1.4px,color:#e2e8f0
    classDef warn fill:#331a22,stroke:#f87171,stroke-width:1.6px,color:#fef2f2

    CORE["Credit Loss Physics: Asymmetric Right-Skewed Loss Distribution (Week 4)"]:::hub

    EL["Expected Loss: EL = PD × EAD × LGD — Strictly Additive → Priced in Spreads & Provisioned"]:::left
    UL["Unexpected Loss (UL): Non-Additive Tail Risk → Absorbed by Equity Capital"]:::warn

    CORE --> EL
    CORE --> UL

    subgraph PORT["Portfolio Aggregation, Correlation & Concentration Mechanics (Week 4)"]
        GRAN["Granularity Effect: Var(L_bar) = σ^2/N + (1 - 1/N)c_bar → Diversifies Idiosyncratic Risk, Leaves Systematic Floor c_bar"]:::left
        COP["Single-Factor Gaussian Copula: X_i = sqrt(ρ)Z + sqrt(1-ρ)ε_i (Default if X_i < N^-1(PD))"]:::left
        VAS["Vasicek WCDR (99.9%) & Basel IRB: RWA = 12.5 × EAD × LGD × (WCDR - PD) × MA"]:::left
        RHO["Regulatory Asset Correlations: Corp ρ ∈ [0.12, 0.24] + MA · Mortgage ρ = 0.15 · QRE ρ = 0.04"]:::leaf
        MRC["Euler Marginal Risk Contribution: MRC_i = ρ_(i,port) × SD(L_i) → Risk-Based Pricing"]:::left
        ASRF["ASRF Violations → Basel Pillar 2 ICAAP Capital Add-Ons"]:::warn
        NAME["Name Concentration (Granularity Risk): Measured by HHI = Σ(EAD_i/Total)^2 & N_eff = 1/HHI"]:::leaf
        SECT["Sector Concentration: HHI Blind to Sector Clustering → Multi-Factor Models (CreditPortfolioView) & Limits"]:::leaf
        CDO_LINK["Correlation in Structured Credit (CDOs): Higher ρ Helps Equity Tranche, Hurts Senior Tranche (W11)"]:::leaf

        GRAN --> COP --> VAS --> RHO
        COP --> MRC
        VAS --> ASRF
        ASRF --> NAME
        ASRF --> SECT
        COP --> CDO_LINK
    end

    subgraph MOD["Five Families of Credit Risk Models & Market Signals (Week 5)"]
        MOD_HUB["Default Modelling Paradigms (Week 5)"]:::right
        M_EMP["1. Empirical / Accounting Models: Financial Ratios, Altman Z-Score, Retail Scorecards (W6, W8, W9)"]:::right
        M_STR["2. Structural Models ('Why' Default Happens: V_T < D)"]:::right
        M_MERT["Merton Model: Equity = Long Call, Debt = Risk-Free + Short Put · Distance to Default d2, PD = N(-d2)"]:::leaf
        M_KMV["Moody's KMV: Inverts Unobservable (V_0, σ) from Equity (E_0, σ_E) → Empirical EDF"]:::leaf

        M_RED["3. Reduced-Form / Intensity Models ('When' Default Arrives: Exogenous Hazard λ)"]:::right
        M_JT["Jarrow–Turnbull & Duffie–Singleton: Survival S(t) = exp(-λt), PD(t) = 1 - exp(-λt)"]:::leaf

        M_MIG["4. Credit Migration Models: Row-Stochastic Transition Matrix P, Absorbing Default, Markov P^n (Caveat: Momentum)"]:::right

        M_MKT["5. Market-Based Signals & Credit Derivatives"]:::right
        SIG["3 Market Signals: Corporate Bond Spreads · CDS Spreads · Equity Prices & Volatility"]:::leaf
        QPD["Implied Risk-Neutral PD: PD_Q ≈ Spread / (1 - R) > Historical Physical PD_P (Risk & Liquidity Premia)"]:::leaf
        CDS["Credit Default Swaps (CDS): 3 ISDA Events (Bankruptcy, Failure to Pay, Restructuring) · Payout (1-R)N · CDS–Bond Basis · Counterparty Risk"]:::leaf

        MOD_HUB --> M_EMP
        MOD_HUB --> M_STR
        MOD_HUB --> M_RED
        MOD_HUB --> M_MIG
        MOD_HUB --> M_MKT
        M_STR --> M_MERT
        M_STR --> M_KMV
        M_RED --> M_JT
        M_MKT --> SIG --> QPD
        M_MKT --> CDS
    end

    UL --> GRAN
    CORE --> MOD_HUB

    style PORT fill:transparent,stroke:#2dd4bf,stroke-width:1.5px
    style MOD fill:transparent,stroke:#60a5fa,stroke-width:1.5px
```

> [!warning] Critical Conceptual Boundary: $\mathbb{P}$ vs. $\mathbb{Q}$ Probabilities
> A central insight first introduced in Week 5—and later indispensable for CVA (Week 10) and CreditMetrics (Week 12)—is why **market-implied risk-neutral default probabilities ($\mathbb{Q}$)** systematically exceed **historical physical default probabilities ($\mathbb{P}$)**. Market spreads price not only expected default frequency, but also systematic risk aversion, illiquidity, and volatility. Mixing up $\mathbb{P}$ and $\mathbb{Q}$ leads to mispriced derivatives or distorted regulatory capital.

---

# 0.4 Pillar III — Parameter Estimation ($PD, EAD, LGD$) & Segment Engines (Weeks 6–9)

Pillar III is the **statistical and operational workbench** of the course. First, [[Week 6 - Credit Risk Modelling - Estimation of PD]] and [[Week 7 - Credit Risk Modelling - Estimation of EAD and LGD]] unpack how banks estimate each of the three IRB loss parameters under real-world data constraints and regulatory rules. Then, [[Week 8 - Credit Risk Modelling - Retail Credit Scorecards]] and [[Week 9 - Credit Risk Modelling - Corporate Credit Rating Models]] show how those exact parameters diverge into two completely different institutional architectures depending on whether the borrower is a **granular retail consumer** or a **lumpy corporate entity**.

## Chart 4A: Classification of the Three IRB Parameter Engines ($PD$, $EAD$, and $LGD$)

```mermaid
flowchart LR
    classDef hub fill:#0f172a,stroke:#facc15,stroke-width:2.5px,color:#fefce8
    classDef pd fill:#1b2838,stroke:#38bdf8,stroke-width:2px,color:#eff6ff
    classDef ead fill:#162c2b,stroke:#2dd4bf,stroke-width:2px,color:#f0fdfa
    classDef lgd fill:#271e38,stroke:#c084fc,stroke-width:2px,color:#faf5ff
    classDef leaf fill:#1e293b,stroke:#94a3b8,stroke-width:1.3px,color:#e2e8f0
    classDef gov fill:#2b2113,stroke:#f59e0b,stroke-width:1.8px,color:#fef3c7

    IRB["IRB Parameter Estimation Suite: EL = PD × EAD × LGD (Weeks 6–7)"]:::hub

    %% PD Branch
    IRB --> PD_ROOT["1. Probability of Default — PD (Obligor-Level, W6)"]:::pd
    PD_ROOT --> PD_HOR["Horizon Philosophy: PIT (Pricing, Approvals, IFRS 9) vs TTC (Basel Capital, Anti-Procyclical)"]:::leaf
    PD_ROOT --> PD_SEG["Segmentation & Bucketing: Trees / K-Means / Expert → 8–12 Homogeneous Buckets & Cohort PD"]:::leaf
    PD_ROOT --> PD_STAT["Statistical Models: Discriminant Analysis (Ordinal) · Logistic (MLE) & Probit · Bayesian (Prior → Posterior for Cold-Start & LDPs)"]:::leaf
    PD_ROOT --> PD_ML["ML Architectures: RBF-SVM · Random Forests · Neural Networks (MLPs) + SHAP / LIME & Champion–Challenger"]:::leaf
    PD_ROOT --> PD_VAL["Evaluation & MRM (W6–W7): Discrimination (ROC, AUC, Gini) · Calibration (Deciles, Exact Binomial) · Drift (PSI, CSI)"]:::leaf

    %% EAD Branch
    IRB --> EAD_ROOT["2. Exposure at Default — EAD (Facility-Level, W7)"]:::ead
    EAD_ROOT --> EAD_FAC["Facility Structure Fork"]:::ead
    EAD_FAC --> EAD_TERM["Term Loans: Deterministic Amortizing Principal + Accrued Interest"]:::leaf
    EAD_FAC --> EAD_REV["Revolving (CC, OD, Cards): Stochastic 'Run to Default' & Moral Hazard (Countered by Covenants)"]:::leaf
    EAD_FAC --> EAD_NFB["Non-Fund-Based (LCs, Guarantees): Contingent Liabilities Converted via CCF"]:::leaf
    EAD_FAC --> EAD_STG["Staged Project Finance: 0% Conversion on Locked Future Tranches; Active Stage Headroom Only"]:::leaf
    EAD_ROOT --> EAD_EST["Estimators: EAD = Drawn + Factor × Undrawn — Behavioral LEF/LEQ (IG ~10%, Mid ~40%, Cards > 80%) vs Regulatory CCF"]:::leaf

    %% LGD Branch
    IRB --> LGD_ROOT["3. Loss Given Default — LGD (Facility-Level, W7)"]:::lgd
    LGD_ROOT --> LGD_DEF["3 Definitions: Market LGD (~30d Bond Price) · Workout / Economic LGD (Discounted Net Cash Flows, Bimodal U-Shape & Cure Rate) · Implied Market LGD"]:::leaf
    LGD_ROOT --> LGD_DRV["Core Drivers: Seniority Waterfall (Sr Secured 52.2% RR → Jr Sub 24.7% RR) · Collateral Haircuts & LTV · Direct & Indirect Costs · Right-Censored Workouts"]:::leaf
    LGD_ROOT --> LGD_CYC["Cyclicality & Horizon: Pro-Cyclical Trap → Mandatory Downturn LGD (BLGD Floor) + Basel Maturity Adjustment MA(M, PD)"]:::leaf

    %% Governance
    IRB --> GOV["Cross-Parameter Governance (W6–W7): SA vs F-IRB vs A-IRB · MNAR Proxy Bias · SR 11-7 & Explainable AI"]:::gov
```

## Chart 4B: Comparative Architecture — Retail Credit Scorecards vs. Corporate Rating Models

```mermaid
flowchart TD
    classDef retail fill:#1b2838,stroke:#38bdf8,stroke-width:2px,color:#eff6ff
    classDef corp fill:#271e38,stroke:#c084fc,stroke-width:2px,color:#faf5ff
    classDef step fill:#1e293b,stroke:#94a3b8,stroke-width:1.4px,color:#e2e8f0
    classDef gate fill:#2b2113,stroke:#f59e0b,stroke-width:1.8px,color:#fef3c7

    subgraph RET["Retail Credit Scorecard Engine (Week 8 — High Volume, Granular, Automated)"]
        R_REG["Basel Regulatory Retail (4 Criteria: Standardised, Homogeneous, Granular, Low Size) — Merged IRB & MA = 1"]:::retail
        R_SUB["3 Retail Sub-Categories: Mortgages (ρ=0.15, LGD 15–30%) · QRE/Cards (ρ=0.04, LGD 40–80%) · Other Retail (ρ = 0.03+0.13e^-35PD)"]:::step
        R_BUR["Credit Bureaus (CIBIL, Experian, Equifax, High Mark; Reciprocity Principle) → Two-Filter / 4-Step Pipeline"]:::retail
        R_FILT["Filter 1: Numeric Bureau Score (300–900, Speed Gate) → Filter 2: CIR Ledger & Enquiries (Capacity Gate) → Verification → Policy Overrides (Low/High-Side)"]:::step
        R_PIPE["Scorecard Engineering Pipeline: Fine/Coarse Classing → WoE & IV Screening → 3-Stage Selection (Corr, IV, RFE) → Logistic Regression (+ Reject Inference via Parceling)"]:::retail
        R_SCALE["Scorecard Scaling (PDO, Factor, Offset): Log-Odds → Points → 3 Decision Bands (Auto-Approve · Grey Review · Auto-Decline)"]:::gate
        R_LIFE["Lifecycle Blending: Month 0 Application Scorecard (+ Account Aggregator) → Month 12 Behavioural Scorecard (Obs vs Perf Window) → Collections"]:::step
        R_GOV["Monitoring: AUC, Gini, KS Statistic & PSI (≥ 0.25 Triggers Recalibration or Redevelopment)"]:::step

        R_REG --> R_SUB --> R_BUR --> R_FILT --> R_PIPE --> R_SCALE --> R_LIFE --> R_GOV
    end

    subgraph CORP["Corporate Internal Rating Engine (Week 9 — High Touch, Lumpy, Analyst + Model)"]
        C_SYS["Internal Rating Scale: 8-Tier Standardised Scale (AAA to D, +/- Notches, BBB/BB Boundary) — TTC Stability vs PIT Responsiveness"]:::corp
        C_P1["Pillar 1 — Quantitative Financial Analysis: Restated Cash Flows (Illiquidity vs Insolvency) · 4 Ratio Dimensions (Liquidity, Leverage/DSCR, Profitability, Efficiency) · Altman Z-Score · Project NPV/IRR"]:::step
        C_P2["Pillar 2 — Qualitative Assessment (4 Equal Sub-Pillars): Management Quality · Corporate Governance · Industry Dynamics · Risk Modifiers (Collateral, Covenants, Structure)"]:::step
        C_CAL["Calibration & Multi-Period Curves: Ordinal Grade → Cardinal PD · Convex IG vs Concave HY Trajectories · Conditional Hazard Rates h(n)"]:::corp
        C_USE["4 Strategic Applications"]:::gate
        C_PRC["Risk-Based Pricing: Price Leadership Model (4 Layers) & Expected Rate of Return (Stops Cross-Subsidisation)"]:::step
        C_EWS["Ongoing EWS Surveillance: Endogenous, Exogenous & Behavioural Signals → Out-of-Cycle Review"]:::step
        C_MIG["Rating Migration Impact: Simultaneous IFRS 9 Stage 1 → 2 Provision Spike & Higher Basel IRB RWA"]:::step
        C_EC["Economic Capital Allocation: EC(α) = Loss_α - EL & Model Selection Triad (Stability → Power → Interpretability)"]:::step

        C_SYS --> C_P1
        C_SYS --> C_P2
        C_P1 --> C_CAL
        C_P2 --> C_CAL
        C_CAL --> C_USE
        C_USE --> C_PRC
        C_USE --> C_EWS
        C_USE --> C_MIG
        C_USE --> C_EC
    end

    style RET fill:transparent,stroke:#38bdf8,stroke-width:1.5px
    style CORP fill:transparent,stroke:#c084fc,stroke-width:1.5px
```

> [!note] Why Retail and Corporate Modeling Split So Cleanly
> Notice how **borrower granularity dictates every design choice**. Retail portfolios hold millions of small, standardized exposures, so Basel merges F-IRB/A-IRB, drops Maturity Adjustment ($MA=1$), and relies on automated WoE/IV logistic scorecards, credit bureaus, and reject inference. Corporate portfolios hold large, idiosyncratic obligors where financial statements only tell half the story, demanding a **50/50 Quantitative–Qualitative two-pillar rating system**, analyst due diligence, risk modifiers, and explicit maturity adjustments.

---

# 0.5 Pillar IV — Complex Exposures, Active Risk Transfer & Portfolio Tail Risk (Weeks 10–12)

Up through Week 9, our focus has largely been on traditional **buy-and-hold loans** evaluated one borrower or facility at a time. Pillar IV breaks open three major enterprise frontiers:

1. **[[Week 10 - Credit Risk Modelling - Counterparty Credit Risk]]:** What happens when credit exposure is **bilateral and stochastic** (OTC derivatives), and when accounting shifts from backward-looking incurred loss to **forward-looking IFRS 9 ECL**?
2. **[[Week 11 - Credit Risk Modelling - Securitisation of Loan Portfolios]]:** Instead of passively holding credit risk on the balance sheet, how does a bank **actively sell, hedge, or tranche** loan pools into capital markets?
3. **[[Week 12 - Value at Risk for Credit Risk]]:** How do we aggregate thousands of correlated migrations or defaults into a single **whole-portfolio Credit VaR** distribution?

## Chart 5A: Counterparty Credit Risk (CCR), CVA & IFRS 9 Expected Credit Loss (Week 10)

```mermaid
flowchart TD
    classDef ccr fill:#271e38,stroke:#c084fc,stroke-width:2px,color:#faf5ff
    classDef ifrs fill:#162c2b,stroke:#2dd4bf,stroke-width:2px,color:#f0fdfa
    classDef leaf fill:#1e293b,stroke:#94a3b8,stroke-width:1.4px,color:#e2e8f0
    classDef alert fill:#331a22,stroke:#f87171,stroke-width:1.8px,color:#fef2f2

    subgraph CCR["Counterparty Credit Risk (CCR) & CVA Pricing Engine (Week 10)"]
        C_DEF["Bilateral, Stochastic OTC Exposure: Replacement Cost max(V, 0) — 3 Types: Liability-Only · Asset-Only · Two-Sided"]:::ccr
        C_PROF["Product Exposure Profiles: Interest Rate Swaps (Hump-Shaped) vs Currency Swaps (Monotonically Rising Notional)"]:::leaf
        C_MIT["2 Core Mitigants: ISDA Close-Out Netting (Stops Cherry-Picking; NRR Formula) & CSA Collateralisation (Daily Margin + Cure Period)"]:::ccr
        C_MET["Exposure Metrics: Current Exposure (CE), BIS Add-On PFE, Monte Carlo Expected Exposure (EE) & Peak Exposure (97.5%)"]:::leaf
        C_CVA["CVA Valuation: CVA = Σ(1 - R) × q_i × v_i (Risk-Neutral q_i from Spreads + Discounted EE v_i) → f0* = f0 - CVA"]:::ccr
        C_EXT["Extensions: Incremental CVA (Netting-Set Marginal Pricing) · Wrong-Way Risk (WWR: α = 1.4 Default / 1.2 Floor) · DVA (f0 - CVA + DVA)"]:::leaf
        C_MKT["Bridge to Market Risk: CVA Greeks (Δ_CVA, Γ_CVA) Hedged via CDS → Basel III CVA VaR (10-Day, 99% Trading Capital)"]:::alert

        C_DEF --> C_PROF --> C_MIT --> C_MET --> C_CVA --> C_EXT --> C_MKT
    end

    subgraph ECL["IFRS 9 Expected Credit Loss (ECL) Accounting Engine (Week 10)"]
        E_SHIFT["Paradigm Shift: Backward-Looking IAS 39 Incurred Loss → Day-One Forward-Looking Discounted ECL (Original EIR, Multi-Scenario Macro)"]:::ifrs
        E_S1["Stage 1 (Performing — No SICR): 12-Month ECL · 12-Month PD · Interest on Gross Carrying Amount"]:::leaf
        E_S2["Stage 2 (Underperforming — SICR Trigger): Lifetime ECL · Lifetime PD · Gross Interest — Causes Provision Cliff Effect"]:::alert
        E_S3["Stage 3 (Credit-Impaired / ≥ 90 DPD / NPA): Lifetime ECL · 100% PD · Interest on Net Carrying Amount"]:::alert
        E_STAT["IFRS 9.5.5.17 Three Statutory Rules: Unbiased Probability-Weighted Macro Scenarios (Jensen's Inequality) · Time Value (Fixed EIR) · Forward-Looking ICAAP Alignment"]:::leaf

        E_SHIFT --> E_S1
        E_S1 -->|"SICR Deterioration (Even Before Missed Payment)"| E_S2
        E_S2 -->|"Objective Default / NPA"| E_S3
        E_S1 --> E_STAT
        E_S2 --> E_STAT
        E_S3 --> E_STAT
    end

    style CCR fill:transparent,stroke:#c084fc,stroke-width:1.5px
    style ECL fill:transparent,stroke:#2dd4bf,stroke-width:1.5px
```

## Chart 5B: Active Credit Risk Transfer, Securitisation Waterfall & Credit VaR (Weeks 11–12)

```mermaid
flowchart TD
    classDef crt fill:#1b2838,stroke:#38bdf8,stroke-width:2px,color:#eff6ff
    classDef sec fill:#271e38,stroke:#c084fc,stroke-width:2px,color:#faf5ff
    classDef var fill:#331a22,stroke:#f87171,stroke-width:2px,color:#fef2f2
    classDef leaf fill:#1e293b,stroke:#94a3b8,stroke-width:1.4px,color:#e2e8f0
    classDef hub fill:#0f172a,stroke:#facc15,stroke-width:2px,color:#fefce8

    subgraph W11["Active Credit Portfolio Management & Securitisation (Week 11)"]
        MAT["Strategic 2×2 Matrix (Relationship Value × Concentration Risk): Hold · Diversify (HHI) · Hedge (CDS/TRS) · Sell / Securitise"]:::hub

        MAT --> SALES["1. Outright Loan Sales: Syndication (Pre-Funding) · Novation (Legal + Consent) · Participation (Cash Flows Only, NBFC Co-Lending)"]:::crt
        MAT --> DERIV["2. Synthetic Credit Derivatives (Keep Legal Ownership & Relationship): CDS · Total Return Swaps (TRS) · Loan Portfolio Swaps · Hybrid CLNs & Synthetic CDOs"]:::crt
        MAT --> SECP["3. Securitisation Pipeline"]:::sec

        SECP --> POOL["Asset Pooling: Homogeneous Retail (LLN → ABS / MBS) vs Heterogeneous Corporate/CRE (Balance-Sheet vs Arbitrage CDO / CLO)"]:::leaf
        POOL --> SPV["True Sale to Bankruptcy-Remote, Non-Recourse SPV (Originator/Servicer → SPV → Capital Markets)"]:::leaf
        SPV --> TRANCHE["Tranching & Waterfall — Cash Flows Top-Down (Servicing → Senior → Mezzanine → Equity) · Losses Bottom-Up (OC → Equity → Reserve/LoC → Mezzanine → Senior)"]:::sec
        TRANCHE --> GUARD["Conservation of Total Pool Risk & Guardrails: Retaining First-Loss Denies Capital Relief · Crisis Correlation Spikes (ρ → 1) Breach AAA Cushions"]:::leaf
    end

    subgraph W12["Portfolio Credit Value at Risk — Credit VaR Engines (Week 12)"]
        CVAR["Credit VaR vs Market VaR: 1-Year Illiquid Skewed Clustered Defaults vs 1-Day Liquid Symmetric Moves · Economic Capital = Credit VaR_α - EL"]:::hub
        TWOSTEP["Two-Step Probability Rule: Step 1 Real-World (P) Scenarios → Step 2 Risk-Neutral (Q) Horizon Valuation · Transition Matrix Powers P^n & P^(1/k)"]:::leaf

        CVAR --> TWOSTEP
        TWOSTEP --> CM["CreditMetrics (JPMorgan, 1997 — Mark-to-Market / Migration Mode)"]:::var
        TWOSTEP --> CRP["CreditRisk+ (CSFP, 1997 — Actuarial / Default Mode)"]:::var

        CM --> CM_DET["Full Transition Matrix + Spread Term Structures + Equity-Return Gaussian Copula + Monte Carlo → Downgrade Hump + Heavy Tail (Wholesale, Bonds, OTC)"]:::leaf
        CRP --> CRP_DET["Binary Default Only + Binomial → Poisson → Gamma–Poisson Mixture (NegBin) → Endogenous Correlation via Var(Q) = σ_q^2 + Millisecond Analytic Polynomials (Granular Retail)"]:::leaf

        CM_DET --> HYB["Hybrid Enterprise Architecture: CreditMetrics for Strategic Capital & Migration + CreditRisk+ for Intraday Limits & Origination"]:::hub
        CRP_DET --> HYB
    end

    style W11 fill:transparent,stroke:#38bdf8,stroke-width:1.5px
    style W12 fill:transparent,stroke:#f87171,stroke-width:1.5px
```

> [!note] How CreditMetrics and CreditRisk+ Fit Together
> Rather than treating **CreditMetrics** and **CreditRisk+** as mutually exclusive rivals, modern banks deploy them as a **hybrid enterprise architecture**: CreditMetrics (migration-sensitive, copula-driven Monte Carlo) governs wholesale corporate loans, traded bonds, and OTC derivatives where downgrade spreads immediately move mark-to-market value, while CreditRisk+ (actuarial default-mode, millisecond analytic Gamma–Poisson generating functions) drives operational intraday limit checks across massive granular retail books.

---

# 0.6 Pillar V — Risk Pricing, RAROC & Enterprise Economic Capital (Week 13)

Everything built across Weeks 1–12 finally converges in [[Week 13 - Risk Pricing, RAROC and Economic Capital Modelling]]. Here, credit risk stops living in a silo and joins **Market Risk**, **Operational Risk**, and **Business Risk** on a single standardized 1-year balance sheet. The output is **Economic Capital**—the bank's internal currency for risk-taking—and **RAROC**, the performance ruler that closes the strategic loop back to loan pricing, capital budgeting, and origination policy.

## Chart 6: Enterprise Economic Capital Aggregation, Allocation & RAROC Pricing Loop

```mermaid
flowchart TD
    classDef risk fill:#1e293b,stroke:#38bdf8,stroke-width:1.8px,color:#f8fafc
    classDef bus fill:#2b2113,stroke:#f59e0b,stroke-width:1.8px,color:#fef3c7
    classDef agg fill:#271e38,stroke:#c084fc,stroke-width:2px,color:#faf5ff
    classDef alloc fill:#162c2b,stroke:#2dd4bf,stroke-width:2px,color:#f0fdfa
    classDef raroc fill:#331a22,stroke:#f87171,stroke-width:2px,color:#fef2f2
    classDef hub fill:#0f172a,stroke:#facc15,stroke-width:2.5px,color:#fefce8

    TARGET["Target Credit Rating Sets Confidence α (AA → 99.97% · BBB → 99.8%) · Top-Down (Merton) vs Bottom-Up (Dominant)"]:::hub

    subgraph STREAMS["1. Standardised 1-Year Standalone Loss Distributions (Common α)"]
        R_MKT["Market Risk (Reg + EC): High SD, Skew ≈ 0, Kurt ≈ 3 · Student-t / √252 Scaling"]:::risk
        R_CRD["Credit Risk (Reg + EC): Mod SD, Skew ≈ 1.5, Kurt ≈ 5 · CreditMetrics / CreditRisk+ (W12)"]:::risk
        R_OP["Operational Risk (Reg + EC): Low SD, Skew ≈ 3.0, Kurt > 12 · AMA + Extreme Value Theory (Incl. Model & Legal)"]:::risk
        R_BUS["Business Risk (EC Only — No Basel Charge): Strategic + Reputational · Added with Zero Diversification"]:::bus
    end

    TARGET --> R_MKT
    TARGET --> R_CRD
    TARGET --> R_OP
    TARGET --> R_BUS

    subgraph AGG["2. Four Enterprise Aggregation Methods & Diversification"]
        AGG_HUB["Cross-Risk Enterprise Aggregation Engine"]:::hub
        A1["Simple Summation (ρ = 1, Basel): Overstates EC by ~40%"]:::agg
        A2["Normal / Var-Cov Approach: Understates EC by ~40%"]:::agg
        A3["Copula Simulation: Exact Marginals & Tail Dependence, Heavy Compute"]:::agg
        A4["Hybrid Method: EC_total = sqrt(ΣΣ ρ_ij × EC_i × EC_j) — Fat Marginals + Fast Diversification"]:::agg
        DB["Deutsche Bank (2013) Benchmark: Credit €12.0B + Market €12.7B + Op €5.3B - 15% Div (€4.5B) + Bus €1.7B = €27.2B EC vs €38.5B Core T1"]:::alloc

        AGG_HUB --> A1
        AGG_HUB --> A2
        AGG_HUB --> A3
        AGG_HUB --> A4
        A4 --> DB
    end

    R_MKT --> AGG_HUB
    R_CRD --> AGG_HUB
    R_OP --> AGG_HUB
    R_BUS -->|"No Diversification Benefit"| DB

    subgraph ALLOC["3. Capital Allocation Back to Business Units"]
        AL_HUB["Diversified Capital Allocation Hub"]:::hub
        AL1["Simple Proportional Allocation: Standalone Share × Diversified EC_total"]:::alloc
        AL2["Incremental / Component Allocation (Euler's Theorem): Marginal With-and-Without Removal ΔEC_i Rescaled"]:::alloc

        AL_HUB --> AL1
        AL_HUB --> AL2
    end

    DB --> AL_HUB

    subgraph PRICE["4. RAROC Performance & Risk-Based Pricing Decision Loop"]
        RAR["RAROC (Formally RORAC) = (Revenues - Costs - EL [+ r_f × EC]) / EC — Ex-Ante Pricing vs Ex-Post Accountability"]:::raroc
        RULE["Risk-Based Pricing Rule: Rate ≥ Cost of Funds + Admin Costs + EL + h × (VaR_α - EL)"]:::raroc
        TEST{"Hurdle Rate Test: RAROC ≥ Cost of Equity (h)?"}:::hub
        PASS["Approve, Originate & Scale Capital Budget (Loops Back to Week 1)"]:::alloc
        FAIL["Intervene: Acceptance-Aware Repricing (E[RAROC] > Current) · Require Collateral · Hedge via CDS · Securitise (Week 11)"]:::raroc

        RAR --> RULE --> TEST
        TEST -->|"Yes"| PASS
        TEST -->|"No"| FAIL
    end

    AL1 --> RAR
    AL2 --> RAR
    FAIL -.->|"Portfolio Reshaping"| R_CRD

    style STREAMS fill:transparent,stroke:#38bdf8,stroke-width:1.5px
    style AGG fill:transparent,stroke:#c084fc,stroke-width:1.5px
    style ALLOC fill:transparent,stroke:#2dd4bf,stroke-width:1.5px
    style PRICE fill:transparent,stroke:#f87171,stroke-width:1.5px
```

---

# 0.7 Cross-Cutting Thread — Applied AI/ML, Surrogate Modelling & Governance Across All 13 Weeks

What makes this course distinctly **Data Science & AI for Financial Risk** is that every single week pairs financial theory with a realistic modeling pitfall—showing not just where ML adds massive lift (behavioural signals, unsupervised pre-AQR auditing, fast Monte Carlo surrogates), but also **where naive ML dangerously fails** (boundary clamping under stress extrapolation, $t=0.5$ threshold collapse on imbalanced credit losses, and tree instability under population drift).

## Chart 7: Taxonomy of All 13 Applied ML Labs & Key Governance Lessons

```mermaid
flowchart LR
    classDef root fill:#0f172a,stroke:#34d399,stroke-width:2.5px,color:#ecfdf5
    classDef fam fill:#172536,stroke:#38bdf8,stroke-width:2px,color:#e0f2fe
    classDef lab fill:#1e293b,stroke:#94a3b8,stroke-width:1.4px,color:#f1f5f9
    classDef lesson fill:#331a22,stroke:#f87171,stroke-width:1.6px,color:#fef2f2

    ML_ROOT["Applied AI/ML & Analytics Labs Across Weeks 1–13"]:::root

    %% Family 1: Unsupervised
    ML_ROOT --> F1["1. Unsupervised Profiling & Anomaly Detection"]:::fam
    F1 --> L1["W1: Bank Peer Segmentation — 8 Ratios, Composite Score & K-Means (k=3)"]:::lab
    F1 --> L3["W3: Pre-AQR Hidden Stress — MLP Autoencoder (h=4 Bottleneck) vs Debt/EBITDA Baseline"]:::lab
    L3 --> G1["Guardrail: Two-Sided Reconstruction Error Routes to Human Forensic Audit, Never Auto-Downgrade"]:::lesson

    %% Family 2: Supervised Credit & Stress
    ML_ROOT --> F2["2. Supervised Risk Modelling & Feature Craft"]:::fam
    F2 --> L2["W2: Capital Stress Testing — Logistic Regression CAR Breach (< 11.5%) + XGBoost RWA Density"]:::lab
    F2 --> L5A["W5 (Pt I–II): Origination (LR/RF/XGB/MLP) + 6m Behavioural Lift (+0.1789 AUC; Obs vs Perf Window)"]:::lab
    F2 --> L6["W6: 5-Model Bureau PD Benchmark (LR, MAP-LR, RBF-SVM, RF, MLP) + Decile Calibration"]:::lab
    F2 --> L7A["W7 (Pt 1): Revolving CCF OLS Regression & Discounted Economic vs Undiscounted LGD (+2.6 pp)"]:::lab
    F2 --> L8["W8: Retail Reject Inference via Parceling — Bridging KGB Approved Sample vs TTD Rejects"]:::lab
    F2 --> L9["W9: Corporate Rating Governance Lab — OLS Beats RF & XGBoost on MAE/Spearman at n=560"]:::lab
    L9 --> G2["Guardrail: Model Selection Triad (Stability → Power → Interpretability); Use Ensembles as Challengers with SHAP"]:::lesson

    %% Family 3: Fast Surrogates
    ML_ROOT --> F3["3. Fast ML/DL Surrogates for Monte Carlo Engines"]:::fam
    F3 --> L10["W10: CVA Stress Surrogates (RF, MLP, XGBoost) Trained on Calm Regime, Scored on 40k Stress Scenarios"]:::lab
    F3 --> L11["W11: Securitisation Waterfall Surrogate (XGBRegressor) for Zero-Inflated Senior & Mezzanine Losses"]:::lab
    L10 --> G3["Guardrail: Tree Boundary-Leaf Clamping Fails Under Out-of-Domain Stress → Crisis Enrichment + MC Fallback"]:::lesson
    L11 --> G3

    %% Family 4: Validation, Drift & Decision Optimization
    ML_ROOT --> F4["4. Drift Validation & Profit-Optimal Decisions"]:::fam
    F4 --> L4["W4: PD Robustness Under Drift (5 Models) — Smooth L2-Regularized Logit Acts as Drift Insurance"]:::lab
    F4 --> L7B["W7 (Pt 2): 3-Pillar MRM Validation (LR vs RF) — PSI (< 0.10 / 0.25), ΔAUC Decay & Exact Binomial Back-Test"]:::lab
    F4 --> L12["W5 & W12: Imbalanced Profit-Optimal Cut-Off — Payoff Asymmetry (+6% vs -55%) → p* = 9.84% (t=0.5 Fails)"]:::lab
    F4 --> L13["W13: Repricing Acceptance Logit (AUC 0.7994) → Acceptance-Weighted E[RAROC] Stops 5.6 pp Attrition Leakage"]:::lab
    L12 --> G4["Guardrail: Never Deploy Classifier at Default t = 0.5; Align Decision Thresholds Directly with Economic Profit & Runoff"]:::lesson
    L13 --> G4
```

---

# 0.8 Master Cross-Course Synthesis Reference

To tie the entire course together for rapid revision or exam synthesis, two compact reference lenses cut straight across all thirteen weeks: the **Six Core Dualities** that explain almost every conceptual contrast in the syllabus, and the **End-to-End Master Formula Chain** tracing one dollar of credit exposure from origination to RAROC.

## The Six Core Dualities Spanning Weeks 1–13

| Duality | Left Pole | Right Pole | Where It Appears |
| :--- | :--- | :--- | :--- |
| **$EL$ vs. $UL$** | **Expected Loss ($EL$):** Mean, additive across loans; covered by loan spreads & provisions | **Unexpected Loss ($UL$):** Right-tail volatility, non-additive (correlation-driven); absorbed by equity capital | Weeks 2, 3, 4, 12, 13 |
| **$PIT$ vs. $TTC$** | **Point-in-Time ($PIT$):** Macro-sensitive, cyclical; ideal for pricing, approvals & IFRS 9 ECL | **Through-the-Cycle ($TTC$):** Cycle-smoothed, stable; mandated for Basel IRB capital & institutional ratings | Weeks 6, 7, 9, 10, 13 |
| **$\mathbb{P}$ vs. $\mathbb{Q}$** | **Real-World / Physical ($\mathbb{P}$):** Empirical default frequencies; used for Credit VaR scenario simulation & Basel | **Risk-Neutral ($\mathbb{Q}$):** Implied from bond/CDS spreads ($\mathbb{Q} > \mathbb{P}$); used for CVA & horizon MTM valuation | Weeks 5, 10, 12 |
| **$RC$ vs. $EC$** | **Regulatory Capital ($RC$):** Statutory Basel III floor (standardized rules, $\rho=1$ sum, excludes Business Risk) | **Economic Capital ($EC$):** Internal solvency cushion ($\text{VaR}_\alpha - EL$, diversified, includes Business Risk) | Weeks 2, 4, 12, 13 |
| **Retail vs. Corporate** | **Retail:** Granular, standardized, bureau/WoE scorecards, merged IRB, $MA=1$, CreditRisk+ friendly | **Corporate:** Concentrated, audited cash flows + qualitative pillar, $MA$ applied, CreditMetrics friendly | Weeks 1, 4, 6, 8, 9, 12 |
| **MTM vs. Default-Mode** | **CreditMetrics (MTM):** Recognizes downgrade value erosion immediately via spread curves & Gaussian copula | **CreditRisk+ (Default-Mode):** Binary default cliff via Gamma–Poisson mixture & analytic generating functions | Weeks 5, 12 |

## End-to-End Master Formula Chain

Follow the progression below from bottom-up loan parameters all the way to enterprise RAROC pricing:

1. **Loan-Level Expected Loss & Exposure (Weeks 4, 6, 7):**
   $$
   EL = PD \times EAD \times LGD, \qquad EAD = \text{Drawn} + \text{CCF} \times \text{Undrawn}, \qquad LGD = 1 - \text{Recovery Rate}
   $$
2. **Basel IRB Regulatory Capital & Risk-Weighted Assets (Weeks 2, 4, 7, 8):**
   $$
   WCDR = N\!\left(\frac{N^{-1}(PD) + \sqrt{\rho}\, N^{-1}(0.999)}{\sqrt{1-\rho}}\right), \qquad RWA = 12.5 \times EAD \times LGD \times (WCDR - PD) \times MA
   $$
3. **Structural Default, Market-Implied Hazard & CVA / IFRS 9 (Weeks 5, 10):**
   $$
   PD_{\text{Merton}} = N(-d_2), \qquad \lambda \approx \frac{s}{1-R}, \qquad \text{CVA} = \sum_{i=1}^N (1-R)\, q_i\, v_i, \qquad \text{ECL} = \sum_{t=1}^H \frac{PD_t \cdot LGD_t \cdot EAD_t}{(1 + r_{\text{EIR}})^t}
   $$
4. **Portfolio Concentration, Credit VaR & Hybrid Enterprise Economic Capital (Weeks 4, 12, 13):**
   $$
   \text{HHI} = \sum_{i=1}^N w_i^2, \qquad \text{EC}_{\text{credit}} = \text{Credit VaR}_\alpha - EL, \qquad \text{EC}_{\text{total}} = \sqrt{\sum_i \sum_j \rho_{ij}\, \text{EC}_i\, \text{EC}_j}
   $$
5. **Risk-Adjusted Performance & Risk-Based Pricing Closure (Weeks 2, 9, 13):**
   $$
   \text{RAROC} = \frac{\text{Revenues} - \text{Costs} - EL}{\text{EC}} \ge h \implies \text{Rate Charged} \ge \text{Cost of Funds} + \text{Admin} + EL + h \times (\text{VaR}_\alpha - EL)
   $$

---

# Skeleton Index

## 0.1 Master Course Architecture — The Broad Scheme of Financial Risk Analytics
- Trace the five interlocking architectural layers of the 13-week Financial Risk Analytics syllabus and explain how Week 13 closes the strategic feedback loop back to Week 1.
- Identify which weekly modules belong to Banking & Regulation, Loss Physics & Paradigms, Granular Parameter & Segment Engines, Enterprise Transfer & Tail Risk, and Capital & Pricing Strategy.

## 0.2 Pillar I — Banking Operations, Credit Lifecycle, Accounting & Basel Regulation (Weeks 1–3)
- Classify Retail vs. Corporate borrowers and map the four core functional loan products across purpose, tenure, collateral, and risk profile.
- State the 5 Cs of Credit (and its three practical variants), the six-step credit analysis process, the discretionary lending limits hierarchy, and the five legal parts of a loan agreement.
- List the seven types of credit risk, the three bank books where credit risk resides, and the five sources of credit risk.
- Trace a deteriorating loan from Standard Asset through SMA-0/1/2, the NPA trigger, Substandard, Doubtful (D1–D3), and Loss status, including income recognition shifts, provisioning norms, PCR, and write-off tax asymmetry.
- Map RBI asset-classification stages onto the three-stage global IFRS 9 impairment framework.
- State the three mandatory restructuring viability benchmarks and outline the multi-lender resolution architecture (JLF double threshold, CDR, FITL, SDR, S4A, IBC 2016).
- Summarize the evolution from Basel I to Basel II (Three Pillars; SA vs. F-IRB vs. A-IRB; CRM) and the six-layer Basel III stability stack (capital tiers, buffers, leverage, liquidity), and explain the Dual Squeeze on CAR and PCA triggers.

## 0.3 Pillar II — Credit Loss Physics, Portfolio Dynamics & Modelling Paradigms (Weeks 4–5)
- Contrast Expected Loss ($EL$) and Unexpected Loss ($UL$) in terms of additivity, distribution geometry, and defense mechanisms.
- Explain how granularity reduces idiosyncratic risk while leaving an irreducible systematic floor, and derive the Basel IRB Vasicek $WCDR$ and $RWA$ framework across Corporate vs. Retail asset correlations.
- Distinguish Name Concentration ($HHI$, $N_{\text{eff}}$) from Sector Concentration (multi-factor models) and explain why ASRF violations trigger Basel Pillar 2 ICAAP add-ons.
- Classify and compare the five credit modelling paradigms: Empirical/Accounting, Structural (Merton, Moody's KMV), Reduced-Form (Jarrow–Turnbull, Duffie–Singleton), Credit Migration (Markov transition matrices), and Market-Based Signals / CDS.
- Compare market-implied risk-neutral ($\mathbb{Q}$) and historical physical ($\mathbb{P}$) default probabilities and explain what drives the relationship between them.

## 0.4 Pillar III — Parameter Estimation ($PD, EAD, LGD$) & Segment Engines (Weeks 6–9)
- Compare $PIT$ vs. $TTC$ $PD$, risk bucketing, statistical $PD$ estimators (Discriminant Analysis, Logistic/Probit, Bayesian), and ML $PD$ architectures (SVM, Random Forests, Neural Networks), together with discrimination, calibration, and drift metrics.
- Classify facility structures driving $EAD$ (Term Loans, Revolving CC/OD/Cards, Non-Fund-Based LCs/Guarantees, Staged Disbursements) and contrast internal $LEF/LEQ$ against regulatory $CCF$.
- Compare Market, Workout (Economic), and Implied Market $LGD$, and explain the seniority recovery waterfall, bimodal workout distributions, cyclical Downturn $LGD$, and the Basel Maturity Adjustment ($MA$).
- Contrast the Retail Credit Scorecard architecture (Regulatory Retail criteria, 3 Basel sub-categories, Credit Bureau two-filter pipeline, WoE/IV feature selection, PDO/Factor/Offset scaling, lifecycle blending, policy overrides) against the Corporate Internal Rating architecture (quantitative + qualitative two-pillar structure, Altman Z-Score, convex vs. concave trajectories, pricing, EWS, and migration impacts).

## 0.5 Pillar IV — Complex Exposures, Active Risk Transfer & Portfolio Tail Risk (Weeks 10–12)
- Distinguish bilateral stochastic Counterparty Credit Risk (CCR) from traditional lending risk, compare IRS vs. Currency Swap exposure profiles, and explain ISDA close-out netting ($NRR$) and CSA collateralisation.
- Formulate $CVA$, Incremental $CVA$, Wrong-Way Risk ($\alpha$ multiplier), $DVA$, $CVA$ Greeks/CDS hedging, and Basel III $CVA$ VaR.
- Contrast IAS 39 Incurred Loss against the IFRS 9 three-stage $ECL$ framework, including the Stage 1 $\to$ Stage 2 cliff effect and the three IFRS 9.5.5.17 statutory requirements.
- Apply the $2 \times 2$ Strategic Credit Portfolio Management Matrix (Hold, Diversify, Hedge, Sell/Securitise) and classify Credit Risk Transfer instruments across Loan Sales (Syndication, Novation, Participation), Synthetic Derivatives (CDS, TRS, Loan Portfolio Swaps), and Securitisation (ABS/MBS vs. Balance-Sheet and Arbitrage CDOs).
- Trace the Securitisation True-Sale SPV pipeline, top-down cash flow waterfall vs. bottom-up loss absorption order across internal and external credit enhancements, and explain risk conservation and crisis correlation breakdown.
- Compare CreditMetrics (MTM / Migration mode, Gaussian copula, Monte Carlo) against CreditRisk+ (Actuarial / Default mode, Gamma–Poisson mixture, endogenous correlation) and describe their hybrid enterprise deployment.

## 0.6 Pillar V — Risk Pricing, RAROC & Enterprise Economic Capital (Week 13)
- Define Economic Capital relative to Book Equity and Regulatory Capital, compare Top-Down vs. Bottom-Up approaches, and contrast statistical loss distribution moments across Market, Credit, Operational, and Business Risk.
- Compare the four enterprise capital aggregation methods (Simple Summation, Normal, Copula, Hybrid) and the two allocation methods (Proportional vs. Incremental/Euler), citing the Deutsche Bank (2013) diversification structure.
- Formulate RAROC (and RORAC), distinguish ex-ante vs. ex-post governance, and derive the Risk-Based Loan Pricing inequality relative to the shareholder hurdle rate.

## 0.7 Cross-Cutting Thread — Applied AI/ML, Surrogate Modelling & Governance Across All 13 Weeks
- Classify all 13 applied course labs into four paradigms (Unsupervised Profiling/Anomaly Detection, Supervised Risk Modelling, Fast Monte Carlo Surrogates, and Drift Validation / Economic Decision Optimization).
- State the four core ML governance guardrails demonstrated across the applied labs and identify which weekly labs illustrate each failure mode.

## 0.8 Master Cross-Course Synthesis Reference
- Contrast all six cross-course dualities ($EL$/$UL$, $PIT$/$TTC$, $\mathbb{P}$/$\mathbb{Q}$, $RC$/$EC$, Retail/Corporate, MTM/Default-Mode) and reconstruct the end-to-end formula chain linking loan-level $EL$ to enterprise RAROC pricing.
