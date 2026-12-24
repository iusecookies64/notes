> [!info] Lean Exam Briefing
> **The Big Picture:** Because banks run on ~90% borrowed money, Week 2 explains how global **Basel rules** force owners to keep real loss-absorbing capital scaled to asset risk—and how that capital ratio dictates lending limits, loan pricing, downturn survival, and stress-test analytics.
> **Read Time:** ~7 min | **Full Deep-Dive:** [Open Original Note](<../../Trimester 4/Financial Risk Analytics/Week 2 - Regulatory Framework for Credit Risk.md>)

# The Big Picture: What This Week Is Really About

Week 1 looked *inside* a bank at how loans are underwritten, monitored, and classified as NPAs. Week 2 zooms out to the **referee's playbook**: the global **Basel Accords** and India's **RBI rules** that stop banks from blowing up the economy.

Why do banks need special rules at all? Imagine running a shop where 90% of the money is borrowed from customers who can demand it back *tonight*, while your assets are locked up in multi-year loans. That extreme **leverage** (~10% equity, ~90% deposits and wholesale debt) means even a modest wave of bad loans wipes out owners' equity overnight. The story of Week 2 is how regulators spent four decades plugging one loophole after another:

1. **Historical evolution (2.1):** From pre-1988 chaos to **Basel I** (blunt buckets), **Basel II** (risk sensitivity & three pillars), and **Basel III** (capital quality, buffers, leverage, liquidity, systemic risk).
2. **The Basel III Safety Stack (2.2):** Making sure the *numerator* (capital) is truly loss-absorbing and backed by buffers, a leverage cap, and liquidity ratios.
3. **Risk-weight engines (2.3):** Computing the *denominator* (**RWA**) via external ratings (**Standardised Approach**) or internal statistical models (**IRB**).
4. **CAR as a steering wheel (2.4):** Seeing how **CAR/CRAR** caps lending, prices loans via **RAROC**, amplifies recessions (**procyclicality**), and triggers **PCA** intervention.
5. **Applied stress testing (2.5):** Moving from one hand-calculated shock to 3,000 **Monte Carlo** scenarios modeled with **logistic regression**.

---

# 2.1 From Fragmented Rules to Basel III: How We Got Here

## Why Banks Need Capital Regulation

Under the balance-sheet identity $\text{Assets} = \text{Liabilities} + \text{Equity}$, a bank with ₹100 crore in loans funded by ₹90 crore in deposits and ₹10 crore in equity becomes **insolvent** the moment ₹12 crore of loans default—assets drop to ₹88 crore while deposits stay ₹90 crore, leaving equity at $-\text{₹}2$ crore. Because **maturity transformation** pairs long, illiquid loans with on-demand deposits and short-term **wholesale borrowings**, even *rumors* of insolvency trigger a **bank run** across interbank markets.

Traditional reserve rules like India's **CRR** (cash parked at the central bank) and **SLR** (mandatory sovereign bonds) protect *liquidity*, not owner discipline—they don't force shareholders' equity to grow when loans get riskier. Before 1988, flat national rules tied only to raw asset size created two disasters:
- **The Parity Paradox:** A bank holding ₹1,000 crore of safe government bonds needed the exact same capital as one lending ₹1,000 crore unsecured to shaky firms.
- **Regulatory Arbitrage:** Banks pushed risky deals into looser jurisdictions, **off-balance-sheet exposures** (guarantees/derivatives hidden until triggered), or unregulated **shadow banking**, triggering a global race to the bottom.

After a 1974 cross-border German bank collapse froze international interbank liquidity, central banks created the **Basel Committee on Banking Supervision (BCBS)** at the **BIS** in Basel, Switzerland, to set common minimum standards.

## Three Generations of Basel

**Basel I (1988)** introduced the breakthrough idea of **Risk-Weighted Assets ($\text{RWA}$)**—scaling each asset's face value by a risk weight—and the **Cooke Ratio**, requiring total capital to be at least $8\%$ of $\text{RWA}$. It used four crude fixed buckets anchored on OECD membership: $0\%$ domestic/OECD sovereigns, $20\%$ OECD banks, $50\%$ residential mortgages, and $100\%$ corporate loans. That worked cleanly on paper (e.g., ₹160 crore of mixed loans, bonds, and mortgages shrank to ₹125 crore of $\text{RWA}$, requiring ₹10 crore of capital), *but* treating an $\text{AAA}$ multinational and a risky startup identically at $100\%$ tempted banks to dump low-margin safe loans for high-yield risky ones inside the same bucket—while ignoring diversification and concentration.

**Basel II (2004)** fixed the bluntness with **Three Pillars**: **Pillar 1** (minimum capital expanded to cover **credit, market, and operational risk**, replacing flat corporate weights with **SA** and **IRB**), **Pillar 2** (supervisory review and bank-specific add-ons), and **Pillar 3** (public disclosures for market discipline). Then the **2007–2009 Global Financial Crisis** hit banks boasting $>8\%$ capital ratios and forced taxpayer bailouts, exposing four blind spots: flawed ratings on complex **securitised MBS tranches**, **hybrid debt-like capital** that couldn't absorb losses while a bank stayed open, massive **leverage** atop thin equity, and **zero liquidity rules** (solvency alone couldn't stop overnight wholesale funding freezes).

**Basel III (2010 onwards)** kept the Three Pillars but bolted on a **macroprudential** lens (guarding the whole system against contagion, fire sales, and **procyclicality**—not just one bank at a time). It demanded purer **$\text{CET1}$** equity, added **CCB** and **CCyB** buffers, enforced **Point of Non-Viability (PONV)** write-downs to kill moral hazard, capped model gaming with a **revised output floor** and a **$3\%$ Leverage Ratio**, expanded risk coverage (**CVA**, **CCR/CCPs**, reformed securitisations, fund equity, **IRRBB**), added **$30$-day $\text{LCR}$** and **$1$-year $\text{NSFR}$** liquidity ratios, and introduced **G-SIB/D-SIB surcharges** plus a **Large Exposures** cap.

| Feature | Basel I (1988) | Basel II (2004) | Basel III (2010 & Reforms) |
| :--- | :--- | :--- | :--- |
| **Core Focus** | First global credit floor | Risk sensitivity & 3 pillars | Capital quality, macroprudential buffers, liquidity, systemic risk |
| **Credit Weights** | Fixed ($0\%, 20\%, 50\%, 100\%$) | External ratings (SA) or models (IRB) | Revised SA, constrained IRB, output floor, reformed securitisation/CCR |
| **Risks Covered** | Credit (later market) | Credit, market, operational | + CVA, CCR, IRRBB, liquidity, systemic risk |
| **Capital & Buffers** | $8\%$ Cooke Ratio | $8\%$; weak equity definition | $\text{CET1} \ge 4.5\%$, T1 $\ge 6\%$, Total $\ge 8\%$ + CCB + CCyB + PONV |
| **Backstops & Liquidity** | None | None | Leverage Ratio ($\ge 3\%$), LCR ($30$-day), NSFR ($1$-year) |
| **Systemic Oversight** | None | Microprudential only | G-SIB / D-SIB HLA surcharges & Large Exposures regime |

> [!warning] Three Persistent Limits of Basel
> Risk weights always suffer **historical lag** behind new crises; tougher bank rules push lending into **shadow banking**; and BCBS rules are **non-binding soft law**—each country implements them at its own pace and stringency.

---

# 2.2 The Basel III Stability Stack: Capital Quality, Buffers & Liquidity

First, kill a classic confusion: **cash is NOT capital**. Cash sits on the *Assets* side (liquidity governed by CRR, SLR, LCR, NSFR). **Capital** sits on the *Liabilities & Equity* side—non-deposit funding from owners and subordinated investors that shrinks rupee-for-rupee whenever loans are written off, keeping depositors whole.

## Capital Tiers: Who Takes the Hit First?

Basel III ranks capital into three tiers based on **going-concern** (absorbing losses while the bank stays open) versus **gone-concern** (only upon insolvency/liquidation/PONV):

- **Common Equity Tier 1 ($\text{CET1}$):** Common shares plus retained profits (net of deductions like goodwill). No maturity date, optional dividends—absorbs **first losses** in real time.
- **Additional Tier 1 ($\text{AT1}$):** Going-concern backup (e.g., CoCos or preferred shares) that must be *preferred, non-cumulative* (skipped crisis coupons are cancelled forever), *perpetual* (no redemption date), and *contingent* (writes down or converts to equity at a trigger/PONV). $\text{CET1} + \text{AT1} = \text{Tier 1}$.
- **Tier 2:** Supplementary **gone-concern** subordinated debt. Fixed maturity and mandatory coupons mean missing a payment on a live bank causes default—so it only shields depositors in the liquidation queue *after* failure.

*Key takeaway from the Bank A vs. Bank B example:* Two banks can both boast an **$8\%$ Total Capital Ratio**, yet when a $4\%$-of-$\text{RWA}$ loss hits, Bank A ($3\%$ $\text{CET1}$, $5\%$ Tier 2) plunges to $-1\%$ $\text{CET1}$ and fails, while Bank B ($7\%$ $\text{CET1}$, $1\%$ Tier 2) survives at $3\%$ $\text{CET1}$. **Composition beats headline quantity.**

## Nested Floors, Buffers & the Cliff-Edge Fix

Basel III sets nested minimums: **$\text{CET1} \ge 4.5\%$**, **Tier 1 $\ge 6.0\%$**, and **Total Capital $\ge 8.0\%$** of $\text{RWA}$ (so lower tiers are capped—at most $1.5\%$ $\text{AT1}$ and $2.0\%$ Tier 2 inside the $8\%$ floor—while excess $\text{CET1}$ substitutes upward freely). In India, the **RBI** sets a stricter base **CRAR** floor of **$9\%$**.

Why not stop at a single hard floor? Because of the **cliff-edge problem**: a tiny loss knocks a borderline bank from "compliant" to "failing" overnight, sparking panic and credit freezes. Basel III stacks two **$100\%$-$\text{CET1}$ buffers** on top:
- **Capital Conservation Buffer (CCB — permanent $2.5\%$):** Lifts normal-times $\text{CET1}$ to **$7.0\%$** (total **$10.5\%$** globally; **$11.5\%$** under RBI). Dipping inside doesn't close the bank—four quartiles progressively restrict **dividends, share buybacks, and bonuses** so earnings rebuild equity (e.g., $5.5\%$ $\text{CET1}$ leaves $40\%$ of the buffer span, forcing **$80\%$ earnings retention**).
- **Countercyclical Capital Buffer (CCyB — variable $0\%$–$2.5\%$):** Macroprudential lever raised by regulators during runaway credit booms and released back toward $0\%$ in recessions to keep credit flowing.

## Leverage Backstop & Liquidity Ratios

To close the remaining gaps—model-driven $\text{RWA}$ shrinking and short-term funding runs—Basel III wraps capital in three model-free safeguards:
- **Leverage Ratio ($\ge 3\%$):** Ignores risk weights completely: $\text{Tier 1} / \text{Total Exposure (on- and off-BS)} \ge 3\%$. In plain English, total exposure can never exceed roughly **$33.3\times$** Tier 1 capital, no matter how rosy a model looks.
- **LCR ($30$-day stress, $\ge 100\%$):** High-Quality Liquid Assets (**HQLA**—unencumbered cash and sovereign bonds) must cover 30 days of stressed net cash outflows.
- **NSFR ($1$-year structural, $\ge 100\%$):** Available Stable Funding (**ASF**) must match Required Stable Funding (**RSF**) to cure chronic maturity mismatch.

| Stability Stack Layer | Requirement | Core Purpose |
| :--- | :--- | :--- |
| **1. Base Minimum Capital** | $\text{CET1} \ge 4.5\%$, T1 $\ge 6\%$, Total $\ge 8\%$ (RBI: $9\%$) | Hard solvency floor prioritizing pure equity |
| **2. CCB** | $+2.5\%$ $\text{CET1}$ (Total $10.5\%$; RBI $11.5\%$) | Eliminates cliff-edge via graduated payout curbs |
| **3. CCyB** | $0\%$–$2.5\%$ $\text{CET1}$ (variable) | Builds buffer in booms; releases in downturns |
| **4. Leverage Ratio** | $\text{Tier 1} / \text{Total Exposure} \ge 3\%$ | Model-free cap on balance-sheet size / $\text{RWA}$ gaming |
| **5. Liquidity (LCR / NSFR)** | $\text{LCR} \ge 100\%$ ($30$-day), $\text{NSFR} \ge 100\%$ ($1$-yr) | Stops sudden runs and structural maturity mismatch |
| **6. Systemic & Concentration** | G-SIB / D-SIB HLA + Large Exposures | Contains "too-big-to-fail" & single-name contagion |

---

# 2.3 Measuring Risk Weights: Standardised vs. Internal Models (IRB)

Section 2.2 fixed the *numerator*; now we build the *denominator*: **$\text{RWA}$**. Under Basel II/III, banks choose between two engines.

## The Standardised Approach (SA)

Used widely by small and mid-sized banks without decades of default data, SA multiplies each exposure by a **regulator-prescribed risk weight** (then multiplies total $\text{RWA}$ by the statutory minimum ratio—$8\%$ globally, $9\%$ RBI). For rated corporates, weights map from **external credit rating agencies** (India: **CRISIL, ICRA**; global: **Fitch, S&P, Moody's**) across eight tiers from $\text{AAA}$ (safest) to $\text{C/D}$ (default), where **$\text{AAA}$–$\text{BBB}$** is *investment grade* and **$\text{BB}$–$\text{D}$** is *speculative / high-yield*:

| Exposure / Corporate Rating | Typical SA Weight | Why It's Weighted That Way |
| :--- | :---: | :--- |
| **Cash / domestic sovereign bonds** | $0\%$ | No default risk in local currency (foreign holders still face default risk, e.g., Sri Lanka) |
| **$\text{AAA}$ to $\text{AA}-$ corporates** | $20\%$ | Highest credit quality |
| **Residential mortgages** | $35\%$ | Stable home collateral (cut from Basel I's $50\%$) |
| **$\text{A}+$ to $\text{A}-$ corporates** | $50\%$ | Strong investment grade |
| **Individual retail loans** | $75\%$ | Diversified small-ticket households |
| **$\text{BBB}+$ to $\text{BB}-$ / unrated corp. & SME / CRE** | $100\%$ | Moderate risk, opaque SMEs, or cyclical commercial property |
| **Credit card receivables (RBI)** | $125\%$ | Unsecured, pre-default drawdowns; raised to cool rapid growth |
| **Below $\text{BB}-$ corporates** | $150\%$ | Speculative, elevated default risk |

*Portfolio takeaway:* Shifting a ₹160 crore mix of $\text{A}$-rated corporates, domestic government bonds, and mortgages from Basel I to SA cuts $\text{RWA}$ from ₹125 crore to **₹67.5 crore**—lowering required capital from ₹10 crore to **₹6.075 crore** even under RBI's stricter $9\%$ floor (vs. ₹12.8 crore unweighted).

Eligible **collateral and guarantees** lower $\text{RWA}$ further via **Credit Risk Mitigation (CRM)**: the **Simple Approach** swaps the collateral's lower risk weight onto the secured slice (e.g., ₹70 crore of $\text{A}$-rated bonds backing an ₹80 crore $\text{B}+$ loan cuts $\text{RWA}$ from ₹120 crore to ₹50 crore), while the **Comprehensive Approach** applies **volatility haircuts** to guard against price swings. Overcollateralised **gold loans**, cash, and FX reserves act as near-$0\%$-RW offsets, letting capital-tight banks earn interest and rebuild $\text{CET1}$ without inflating $\text{RWA}$.

**Why SA still frustrates regulators:** (1) the **Unrated Borrower Puzzle** (unrated gets $100\%$ while weak rated below $\text{BB}-$ gets $150\%$, encouraging risky firms to stay unrated), (2) wide **rating-band heterogeneity** ($\text{A}+$ equals $\text{A}-$ at $50\%$), (3) **lagging** downgrade signals, and (4) **incomplete coverage** (most developing-market SMEs lack ratings).

## The Internal Ratings-Based (IRB) Approach

If two lenders both carry unrated corporates at $100\%$ SA weight, a disciplined $0.5\%$-default bank is punished just like a reckless $5\%$-default bank. **IRB** lets approved banks estimate borrower-level risk using four parameters: **$PD$** (1-year default probability), **$LGD$** ($1 - \text{Recovery Rate}$), **$EAD$** (balance owed at default—tricky for revolving cards/overdrafts), and **$M$** (remaining maturity).

Here is the crucial mental distinction from Week 1: **IRB capital does NOT cover Expected Loss.**

$$
EL = EAD \times PD \times LGD
$$

In plain English, $EL$ is the *routine cost of doing business*—priced into the **interest rate spread** and absorbed by accounting provisions. Regulatory capital exists strictly for **Unexpected Loss ($UL$)**: extreme 1-in-1,000-year recessionary tail losses ($99.9\%$ confidence), captured by the **Worst-Case Default Rate ($WCDR$)**. The gap $(WCDR - PD)$ expands with **asset correlation ($\rho$)**—how tightly borrowers default *together* in a downturn (firm-specific idiosyncratic risk averages out).

$$
K = EAD \times LGD \times (WCDR - PD) \times MA, \qquad \text{RWA}_{\text{IRB}} = 12.5 \times K
$$

In plain English, **$K$** is the unexpected-loss slice per rupee of exposure adjusted for loan life ($MA$), and multiplying by $12.5$ ($= 1/0.08$) converts $K$ into $\text{RWA}$ units compatible with SA. On the ₹10 crore manufacturing loan example ($PD=1\%$, $LGD=70\%$, $WCDR=5\%$, $MA=1$), $EL$ is a routine **₹7 lakh** (spread/provisions), while IRB capital $K$ is **₹28 lakh** (equivalent to ₹3.5 crore $\text{RWA}$, or a $35\%$ effective risk weight).

| Feature | Standardised Approach (SA) | Foundation IRB (F-IRB) | Advanced IRB (A-IRB) |
| :--- | :--- | :--- | :--- |
| **Who estimates $PD$?** | External rating / fixed table | Bank internal model | Bank internal model |
| **Who estimates $LGD, EAD, M$?** | Embedded in fixed weights | Regulator-prescribed (e.g., $45\%$ $LGD$) | Bank internal models |
| **Cost & Comparability** | Low cost, highly comparable | Moderate data/validation burden | Heavy data, governance & audit burden |

Because banks face **moral hazard** to understate model parameters and lower $\text{RWA}$, Basel III wraps IRB in three safeguards: (1) a **continuous validation and backtesting loop** (under-prediction triggers add-ons or license loss), (2) the **Basel III output floor** pegged to SA plus model restrictions, and (3) the unweighted **$3\%$ Leverage Ratio**.

---

# 2.4 CAR in Action: Lending Limits, Pricing, Stress & Procyclicality

Put Section 2.2's numerator over Section 2.3's denominator and you get the **Capital Adequacy Ratio ($\text{CAR}$)**—called **$\text{CRAR}$** in India—covering credit (including credit-equivalent off-balance-sheet guarantees and letters of credit), market, and operational $\text{RWA}$:

$$
\text{CAR} = \frac{\text{Tier 1} + \text{Tier 2}}{\text{RWA}_{\text{Credit}} + \text{RWA}_{\text{Market}} + \text{RWA}_{\text{Operational}}} \times 100
$$

In plain English, it measures how many rupees of loss-absorbing owner/subordinated funding sit behind every ₹100 of risk-weighted exposure. Tiny cushions are quoted in **basis points** ($1\text{ bp} = 0.01\%$): a bank at $9.07\%$ sits just **$7\text{ bps}$** above RBI's $9\%$ floor—one small hit from trouble.

## Lending Ceiling & RAROC Pricing

Deposits grow fast; capital grows slowly (only via retained profits or costly, dilutive share issues). That turns capital into a hard **lending capacity ceiling**: $\text{RWA}_{\max} = \text{Total Capital} / \text{CAR}_{\min}$. On ₹9 crore of spare capital under RBI's $9\%$ floor, a bank can fund **five** ₹100 crore $\text{AAA}$ loans ($20\%$ RW, ₹1.8 crore capital each = ₹500 crore credit) versus **just one** ₹100 crore unrated SME loan ($100\%$ RW, ₹9 crore capital)—a **$5\times$ volume gap**.

To compensate shareholders for locking up that scarce capital at their **Target ROE**, **RAROC loan pricing** adds a capital-cost spread on top of funding cost, overhead, and expected-loss spread:

$$
\text{Extra Margin} = \text{RW} \times \text{CAR}_{\min} \times \text{Target ROE}
$$

In plain English, higher risk weights tie up more equity per rupee lent, forcing higher loan rates. At $9\%$ $\text{CAR}_{\min}$ and $15\%$ target ROE, that adds **$0.27\%$** for $\text{AAA}$ corporates, **$0.47\%$** for home loans, and **$1.35\%$** for unrated SMEs—explaining both pricing gaps and why central banks tweak risk weights (e.g., mortgages $50\% \to 35\%$, credit cards $100\% \to 125\%$) as a **sectoral policy lever**.

> [!warning] Exam Formula Trap (Lecture Slides vs. Exact Economics)
> Recorded Lesson 3 Video 2 wrote the extra margin as $\text{Target ROE} \times \text{RW}/\text{CAR}$ (giving $5.8\%$ vs. $16.7\%$). Capital consumed per rupee lent scales *multiplicatively* with $\text{CAR}_{\min}$, not inversely—so $\text{RW} \times \text{CAR}_{\min} \times \text{Target ROE}$ is the economically correct formula.

## Balance-Sheet Case Study & The Procyclicality Loop

Take Section 2.4's ₹1,000 crore bank (₹65 crore capital, ₹510 crore $\text{RWA}$, baseline $\text{CAR} = 12.75\%$, leaving **₹6.35 crore of headroom** above RBI's $11.5\%$ CCB-inclusive threshold). Lending ₹100 crore more into $\text{AAA}$ corporates or home loans keeps it compliant ($12.26\%$ and $11.93\%$), *but* lending ₹100 crore to unrated SMEs drops $\text{CAR}$ to **$10.66\%$**—a **₹5.15 crore shortfall** triggering payout restrictions.

Now hit the baseline bank with a downturn: a $5\%$ SME **write-off** (₹15 crore) *and* a corporate **downgrade** ($\text{AAA} \to \text{A}$ on ₹200 crore, adding ₹60 crore $\text{RWA}$). Capital shrinks $65 \to 50$ while $\text{RWA}$ swells $510 \to 555$, slamming $\text{CAR}$ down to **$9.01\%$**—barely $1\text{ bp}$ above RBI's hard minimum. Notice how the bank can recover via **numerator levers** (retain ₹5 crore earnings $\to 9.91\%$; dilutive ₹10 crore **rights issue** $\to 10.81\%$) or **denominator levers** (**securitise/sell** $100\%$-RW SME loans; cover ₹60 crore of SME loans with sovereign/**CGTMSE** guarantees at $0\%$ RW $\to 10.10\%$ with zero fresh capital).

That double whammy reveals **procyclicality**—risk-sensitive capital rules mechanically amplify recessions:

```mermaid
flowchart LR
    A["Economic Downturn"] --> B["Loan Write-Offs (Numerator Falls)"]
    A --> C["Credit Downgrades (Denominator Rises)"]
    B --> D["Sharp CAR Drop"]
    C --> D
    D --> E["Banks Tighten Lending"]
    E --> F["Credit Crunch Deepens Recession"]
```

Basel III fights this loop with the **CCyB** and forward-looking **stress testing**. Supervisors also watch $\text{CAR}$'s *level and speed of decline* as a bank-level **early warning signal** (it flashes before cash runs dry). In India, breaching progressive thresholds triggers RBI's **Prompt Corrective Action (PCA)**—escalating automatically from **dividend curbs** to **branch-expansion freezes** to strict **lending-growth caps**.

---

# 2.5 Applied Stress Testing: Predicting CAR Breaches

Instead of testing one hand-calculated shock at a time, treasury desks simulate thousands of scenarios. The Week 2 notebook (`w2_Live_LendingRWA_CapitalAdequacy1.ipynb`) analyzes `capital_stress_scenario_grid.csv`: **$3{,}000$ Monte Carlo scenarios** across $7$ predictors grouped into starting balance-sheet state (`starting_rwa_cr`, `tier1_ratio_start_pct`, `total_car_start_pct`), proposed new lending (`new_lending_cr`, `new_lending_risk_weight`), and macro backdrop (`gdp_growth_pct`, `policy_rate_pct`). The binary target **`car_breach_flag`** equals $1$ whenever post-lending $\text{CAR} < 11.5\%$ (RBI's $9\%$ base + $2.5\%$ CCB).

Exploratory checks confirm the theory: breach rates are **$0\%$** at $0\%$ RW, rising monotonically to **$\approx 2.3\%$** at $75\%$ RW and **$\approx 13.8\%$** at $150\%$ RW.

The pipeline keeps it strictly **leakage-free**: a **$70\%/30\%$ stratified split** (preserving the rare-event breach rate), **`StandardScaler`** fit *only* on training data so log-odds coefficients compare per $1$-SD shock, and **`LogisticRegression(max_iter=1000)`** evaluated via **ROC / ROC-AUC**. Good model governance means checking whether every coefficient sign makes banking sense:

| Predictor | Sign on Breach Risk | Why It Makes Sense |
| :--- | :---: | :--- |
| `total_car_start_pct` / `tier1_ratio_start_pct` | **Negative ($-$)** | Bigger starting cushion makes breaching $11.5\%$ far harder |
| `new_lending_cr` / `new_lending_risk_weight` | **Positive ($+$)** | Bigger loans and heavier risk weights inflate $\text{RWA}$ faster |
| `policy_rate_pct` | **Positive ($+$)** | Tighter monetary rates raise funding/debt-service stress |
| `starting_rwa_cr` | **Negative ($-$)** | *Subtle:* for a fixed loan size, a larger base suffers less proportional dilution |
| `gdp_growth_pct` | **Mildly Positive ($+$)** | *Subtle:* rapid booms fuel aggressive lending & procyclical build-up |

> [!note] Companion Lab Extension & Bridge to Week 3
> The companion lab extends this linear classifier to a multi-bank, multi-year **XGBoost** regression predicting **$\text{RWA}$ density** ($\text{RWA} / \text{Total Assets}$—e.g., $510/1{,}000 = 51\%$ for Section 2.4's bank). Next week (**Week 3**) returns to the loan book: formal classification, impairment accounting, provisioning, write-offs, and **Asset Quality Reviews (AQR)**.

---

# Exam Cheat Sheet: Key Points to Write

## Key Terms & Plain-English Meanings

| Term / Acronym | Plain-English Meaning |
| :--- | :--- |
| **$\text{RWA}$** | Risk-Weighted Assets: exposure face values scaled by risk weights to standardize solvency |
| **Regulatory Arbitrage** | Gaming rule gaps (off-BS items, shadow banking, weaker jurisdictions) to cut capital without cutting risk |
| **$\text{CET1}$ / $\text{AT1}$ / Tier 2** | Pure going-concern equity / contingent going-concern backup / gone-concern subordinated debt |
| **PONV** | Point of Non-Viability trigger forcing non-common instruments to write down or convert to equity |
| **CCB / CCyB** | Permanent $2.5\%$ $\text{CET1}$ buffer (payout curbs) / variable $0\%$–$2.5\%$ boom-bust buffer |
| **LCR / NSFR** | $30$-day liquid-asset survival ratio ($\text{HQLA}$) / $1$-year stable-funding match ($\text{ASF}/\text{RSF}$) |
| **SA vs. F-IRB / A-IRB** | External ratings & fixed weights vs. bank-estimated $PD$ (F-IRB) or all 4 parameters (A-IRB) |
| **CRM & Haircut** | Reducing $\text{RWA}$ via eligible collateral/guarantees; safety discount for market-price swings |
| **$EL$ vs. $UL$ / $WCDR$** | Expected loss ($EAD \times PD \times LGD$, spread/provisions) vs. $99.9\%$ tail loss ($WCDR - PD$, capital) |
| **$\text{CAR}$ / $\text{CRAR}$** | Total regulatory capital $\div$ total $\text{RWA}$ (credit + market + operational); RBI floor $9\%$ ($11.5\%$ w/ CCB) |
| **RAROC / Basis Point** | Pricing loans for equity return on locked capital; $1\text{ bp} = 0.01\%$ |
| **Procyclicality / PCA** | Rules amplifying boom-bust cycles / RBI's automatic escalating curbs on weak banks |

## If Asked in the Exam

1. **Trace the evolution from Basel I $\to$ II $\to$ III:** Start with bank leverage & Parity Paradox/arbitrage; contrast Basel I's blunt buckets ($0, 20, 50, 100\%$) and $8\%$ Cooke Ratio, Basel II's Three Pillars and the 4 GFC blind spots (MBS ratings, weak hybrids, leverage, missing liquidity), and Basel III's macroprudential stack ($\text{CET1}$, CCB/CCyB, PONV, $3\%$ leverage, LCR/NSFR, G-SIB/D-SIB, output floor).
2. **Explain why capital quality matters as much as quantity:** Distinguish cash (Assets) vs. capital (Equity/Liabilities), going-concern vs. gone-concern, and contrast two banks at $8\%$ CAR with opposite $\text{CET1}$/Tier 2 mixes hitting a $4\%$ loss. Mention nested floors and the CCB's cliff-edge fix.
3. **Compare SA vs. IRB (and F-IRB vs. A-IRB):** Highlight SA's simplicity vs. 4 limits (unrated puzzle, wide bands, lag, SME gaps); list IRB's 4 parameters ($PD, LGD, EAD, M$), $EL$ vs. $UL$ / asset correlation $\rho$, and Basel III's 3 anti-gaming safeguards (backtesting, output floor, leverage ratio).
4. **Analyze how CAR shapes lending, pricing, and recessions:** Show $\text{RWA}_{\max} = \text{Capital}/\text{CAR}_{\min}$ (the $5\times$ AAA vs. SME capacity gap), quote $\text{Extra Margin} = \text{RW} \times \text{CAR}_{\min} \times \text{Target ROE}$, distinguish numerator vs. denominator recovery levers (earnings, rights issue, securitisation, CGTMSE), and trace the procyclicality loop + CCyB + PCA.
5. **Interpret the Week 2 Monte Carlo stress-test model:** Note 3,000 scenarios, `car_breach_flag` ($<11.5\%$), stratified 70/30 split + train-only `StandardScaler` + ROC-AUC, and explain the two counterintuitive signs (`starting_rwa_cr` $-$ dilution; `gdp_growth_pct` mildly $+$ boom exuberance).

## Common Traps to Avoid

- **"IRB capital covers Expected Loss."** False—$EL$ is priced into spreads and provisions; capital covers *unexpected* tail risk $(WCDR - PD)$.
- **"Higher $PD$ always requires more capital."** False—capital scales with $(WCDR - PD)$, heavily driven by systemic **asset correlation ($\rho$)**.
- **"IRB always lowers required capital."** False—data/validation costs, the output floor, the $3\%$ leverage ratio, and high-risk portfolios can push IRB capital *up* relative to SA.
- **"Inverting $\text{CAR}_{\min}$ in the loan pricing formula."** Never write $\text{Target ROE} \times \text{RW}/\text{CAR}_{\min}$; capital locked per rupee lent scales *multiplicatively* as $\text{RW} \times \text{CAR}_{\min} \times \text{Target ROE}$.
