> [!info] Lean Exam Briefing
> **The Big Picture:** Week 4 shows how two real-world industries sit on top of Week 3's capital-market instruments—**investment management** (combining assets to grow wealth under risk limits) and **insurance** (pooling uncertain losses so one disaster doesn't wipe someone out)—and explains why AI speeds up both, yet **never** replaces human judgment or institutional accountability.
> **Read Time:** ~7 min | **Full Deep-Dive:** [Open Original Note](<../../Trimester 4/AI ML Applications In Finance/Week 4 - Investment Management and Insurance.md>)

# The Big Picture: What This Week Is Really About

Week 3 taught you the building blocks of finance: stocks, bonds, hybrids, derivatives, and the plumbing that keeps ledgers accurate. Week 4 zooms out and asks: *what giant businesses actually run on top of those instruments?* The answer splits into two mirror-image worlds. **Investment management** takes on *compensated risk*—blending securities into portfolios so wealth compounds over time without wrecking the investor when markets drop. **Insurance** absorbs *catastrophic risk*—collecting small upfront premiums from many people so that when a rare fire, crash, or hospitalization strikes one person, the pool covers the bill.

Once you understand how both industries work on paper, Section 4.3 drops AI and machine learning into the room. Models can optimize huge portfolios, detect subtle fraud patterns, and scan accident photos in seconds—but they also overfit history, hallucinate rules, encode bias, and fail during rare shocks. That sets up the single biggest theme of the week: **AI augments humans; it never offloads legal accountability.** Regulators like SEBI, IRDAI, and the EU AI Act still blame the regulated firm (and demand a human in the loop for high-stakes denials). Finally, Section 4.4 brings the theory down to earth by having you build a dead-simple, hand-computable underwriting scorecard in Python—proving that clean data and explainability come *before* fancy ML.

---

# 4.1 Investment Management: Growing Wealth Without Blowing Up

## Portfolio Construction and Why Correlation Is the Secret Sauce

A **portfolio** is simply an investor's combined holdings across **asset classes**—equities (ownership), bonds/debt (fixed-income loans), cash (safe, liquid money), and hybrids. While retail banking handles everyday deposits and loans, **investment banking and wealth management** divisions (think Citibank, JPMorgan, Wells Fargo, ICICI Bank, Kotak, or HDFC) build portfolios—in India, spanning from several **lakhs** ($10^5$) to tens of **crores** ($10^7$) or more.

The first rule of portfolio construction is simple: **never judge a security alone.** Judge how it behaves *inside the whole portfolio*, calibrated to three investor constraints:
- **Risk tolerance:** How much **volatility** and **drawdown** (peak-to-trough drop, like ₹10 lakh falling 30% to ₹7 lakh) the investor can survive both *financially* (without missing bills) and *emotionally* (without panic-selling at the bottom).
- **Time horizon:** When the cash is needed. Equities bounce wildly over 6–12 months but tend to reward patience over 3–5+ years.
- **Liquidity needs:** How quickly and cheaply holdings convert to cash. Large-cap stocks sell in seconds; real estate or private stakes can take months or steep discounts.

This brings us to **diversification** and **Modern Portfolio Theory (MPT)**. When two assets don't move in perfect lockstep—meaning their **correlation** $\rho \in [-1, 1]$ is less than $1$—one asset's bad day can be cushioned by the other's good day (like pairing an airline hurt by rising oil with an energy producer that loves rising oil). Markowitz's core insight is that blending imperfectly correlated assets lowers total portfolio volatility *without* making any single stock less risky on its own.

> [!example] Lab & Case Takeaway: The ₹10 Crore PSU Engineering Trap
> Even if government policy strongly favors PSU engineering stocks, dumping all ₹10 crore across ten companies in that *same* sector fails diversification. They share the same capex, input-cost, and policy risks ($\rho \gg 0$), so one budget reversal sinks everything together. Smart managers cap the theme and spread the rest across uncorrelated sectors, market-cap tiers (large-cap vs. small-cap), and macro sensitivities—geopolitics, inflation, central bank **repo rates** (like the RBI's policy rate), and government policy.

Of course, diversification only kills company-specific (idiosyncratic) shocks—it can't erase economy-wide recessions. Because higher expected return requires bearing more uncertainty (**risk-return tradeoff**), **no single portfolio is universally best.**

## Asset Allocation, Drift, and Disciplined Rebalancing

Once you stop thinking stock-by-stock, the biggest decision jumps to the top level: **asset allocation** (splitting money across equities, bonds, and cash) matters far more to total return and risk than **security selection** (picking Stock A over Stock B inside the equity sleeve). Broad asset classes react differently to inflation and rate cycles; stocks inside the same class mostly ride the same wave.

Managers run asset allocation in two styles—and usually blend both by keeping a strategic anchor with bounded tactical tilts:

| Dimension | Strategic Asset Allocation (SAA) | Tactical Asset Allocation (TAA) |
| :--- | :--- | :--- |
| **Horizon & Style** | Long-term, passive, anchored to investor goals | Short- to medium-term, active, judgment-driven |
| **Core Bet** | Long-term relationships hold; consistent timing is hard | Skilled managers can spot mispricings, regime shifts, or overvalued markets (before a $\ge 10\%$ correction) |
| **Main Risk** | Rides out temporary downturns | Timing mistakes can lag the strategic baseline |

Even if you do nothing, unequal returns push your weights off target. That mechanical shift is **allocation drift** (also called portfolio drift—*not* ML model drift in Section 4.3). Suppose a ₹10 lakh portfolio starts at 60/40 (₹6L equities, ₹4L bonds). Equities jump $+50\%$ to ₹9L while bonds stay at ₹4L. Now you hold ₹13L, and equities quietly ballooned to $9/13 \approx 69.2\%$—riskier than promised. **Rebalancing** sells ₹1.2L of equities and buys bonds to snap back to 60/40 (₹7.8L / ₹5.2L). Robo-advisors automate this counter-emotional habit using either **calendar rules** (quarterly/annually) or **threshold rules** (tolerance bands like 55%–65%).

## Measuring Performance Without Getting Fooled

Raw return numbers—even **CAGR** (the smoothed annual growth rate)—hide risk and context. In the source's comparison example, Portfolio A's 27% CAGR doesn't automatically beat Portfolio B's 26% if A took wild volatility to get there. Likewise, a thematic/sectoral fund earning 19% can't be crowned more skillful than an HDFC Large Cap fund earning 14%—they live in different risk universes and must be judged against matched **benchmarks** (like the **Nifty 50** for large-cap India equities). Gaining $+8\%$ when your benchmark jumps $+22\%$ is actually $-14\%$ underperformance; losing $-4\%$ in an $-18\%$ crash is $+14\%$ downside protection.

To separate skill from luck, compare performance across three risk-adjusted lenses (while noting that market-wide expected volatility is tracked by indices like India VIX and CBOE VIX):

| Metric | What It Measures | Key Distinction |
| :--- | :--- | :--- |
| **Sharpe Ratio** | Return per unit of *total* volatility | Penalizes upside spikes and downside drops equally |
| **Sortino Ratio** | Return per unit of *downside* volatility | Ignores good upside surges; focuses only on harmful losses |
| **Alpha ($\alpha$)** | Excess return vs. risk-adjusted benchmark | Isolates active value added (e.g., 14.5% actual vs. 12% expected gives $\alpha = +2.5\%$). *Not* stats Type I error $\alpha$. |

Even the *way* you average returns can tell two opposite stories when cash moves in and out:

| Method | Cash-Flow Sensitivity | Best Used For |
| :--- | :--- | :--- |
| **Time-Weighted Return (TWR)** | Neutral—ignores deposit/withdrawal timing | Judging a **portfolio manager's skill** fairly |
| **Money-Weighted Return (MWR)** | Weighted by invested capital (IRR) | Measuring the **investor's actual pocketbook outcome** |

If a fund delivers $+20\%$ in Year 1 and $-10\%$ in Year 2, its TWR is $(1.20)(0.90) - 1 = +8\%$. Yet an investor who puts in ₹10,000 in Year 1 and dumps ₹10 lakh right before Year 2 loses roughly ₹1 lakh—a painfully negative MWR. Always check **fund factsheets** to see which one you're reading.

Finally, two quiet forces eat or reshape returns:
- **Fees:** Expense ratios, management fees, and transaction costs turn *gross* return into *net* return. A seemingly tiny 1%–2% annual fee compounds into a massive wealth drag over 20–30 years.
- **Currency effects:** For international investing, your INR return combines the foreign stock's local move *and* the exchange-rate move. A US stock rising $+10\%$ (bought at ₹80 per USD 1) leaves you at $-1\%$ in INR if the rupee strengthens to ₹72, or $+21\%$ if the rupee weakens to ₹88. Because FX isn't stock-picking skill, reports break it out separately.

---

# 4.2 Insurance: Pooling Catastrophic Risk Without Going Broke

## How Insurers Actually Make Money

Swap hats from wealth builder to risk pooler. A commercial bank earns the **interest-rate spread** between loan rates and deposit rates. An **insurer** collects upfront **premiums** from **policyholders** in exchange for promising to pay **claims** if covered bad events happen. It stays **solvent** (able to pay valid claims) when premiums cover claims, operating expenses, and legally required **reserves**—money parked as balance-sheet liabilities for future claims, *not* profit.

Contracts come in three main flavors:
- **Endowment policies:** Hybrid life savings + protection (pays on death *or* at maturity).
- **Term life insurance:** Pure protection for a fixed window—pays a lump sum to the **nominee** on death, zero at maturity—so coverage is large and premiums are cheap.
- **General (non-life) insurance:** Short-term (often annual) policies covering property/fire, motor, and health.

Because policyholders pay upfront for future promises, India's **IRDAI** (the insurance twin of SEBI) polices reserve adequacy, unfair pricing, and improper claim denials.

## Underwriting, Claims, and Two Classic Information Traps

Before issuing a policy, insurers run **underwriting**: deciding whether to cover you, on what terms/exclusions, and at what price. Underwriters protect the *insurer's* balance sheet while staying competitive—checking age, health, lifestyle, and occupation for life insurance, or building quality and location hazards for property. That's why two life applicants get different paths: Applicant A fits standard bounds and is approved immediately, while Applicant B triggers risk flags and must take a medical exam first.

Once a loss hits, claims move through three stages: **1. Filing** (policyholder submits proof), **2. Assessment** (**claims adjusters** check validity and exclusions—*where most disputes erupt*), and **3. Settlement** (payout subject to coverage **limits** and **deductibles** paid out-of-pocket).

Why can't insurers just charge everyone the same flat rate? Because buyers know more about their own risk than insurers do (**asymmetric information**), sparking two famous failures:
- **Adverse selection (*before* the contract):** Flat pricing (say ₹15,000 for everyone) attracts high-risk buyers expecting huge claims and chases away healthy buyers, triggering a death spiral of rising premiums. *Fix:* underwriting, questionnaires, risk-tiered pricing, and exclusions.
- **Moral hazard (*after* the contract):** Once covered—especially with zero deductible—people may drive less carefully or skip maintenance because the insurer eats the bill. *Fix:* deductibles (e.g., you pay the first ₹5,000).

Not all insurance lines behave alike, so **ML models never transfer unmodified across them**:

| Line | Claim Frequency | Claim Severity | Modeling Reality |
| :--- | :--- | :--- | :--- |
| **Life** | Low / rare | High | Extreme class imbalance over long horizons |
| **Property & Casualty (P&C)** | Frequent | Smaller per claim | Auto/home physical damage and third-party liability |
| **Health** | Moderate–frequent | Wildly variable | Mixes cheap outpatient visits with costly hospitalizations |

And what happens when nature breaks the independence assumption—like an earthquake, cyclone, or flood triggering thousands of claims at once? That's **correlated risk**, and it's why **reinsurance** exists. Along the chain *policyholder → primary insurer → reinsurer*, the primary insurer **cedes** excess risk and part of its premiums to global reinsurers for four reasons: higher underwriting capacity, catastrophe protection, solvency resilience, and regulatory capital relief (less idle reserve capital locked up).

## Risk Pooling, Pricing, and the Data Revolution

Insurance works because of the **Law of Large Numbers**: one house fire is unpredictable, but across 100,000 independent homes, average losses become remarkably steady. That produces the week's one essential insurance equation:

$$
\text{Premium} = \text{Expected Claims Cost} + \text{Operating Expense Loading} + \text{Profit and Reserve Margin}
$$

In plain English, your premium covers three buckets: the average expected payout (frequency × severity, e.g., $2\% \times \text{₹}50{,}000 = \text{₹}1{,}000$), an **expense loading** for running underwriting and claims (*loading* here isn't a PCA factor loading), and a **profit/reserve margin** as a shock buffer and return on capital (*margin* here isn't brokerage margin).

Pricing is a tightrope: charge **too much** and low-risk customers walk away (adverse selection); charge **too little** and you go insolvent when claims arrive. Historically, **actuaries** solved this with probability models and pricing tables—so ML isn't replacing actuarial science, just extending the same job to richer data. Today, **Usage-Based Insurance (UBI)** moves past blunt static proxies (like pricing a careful 23-year-old by age group) using **auto telematics** (speed, harsh braking, mileage, time of day) and **health wearables**—which lowers prices for safe drivers, *at the cost of serious privacy concerns* requiring consent and guardrails. Nor can pricing become infinitely granular without breaking pooling solidarity, simplicity, and fairness.

---

# 4.3 AI, ML, and the Accountability Wall

## AI in Investment Management: Fast Tools, Human Anchor

In investing, AI/ML powers three core workflows: **portfolio optimization** (scaling MPT across giant asset universes), **signal generation** (mining prices, trading volumes, and alternative data like news text or spending trends), and **robo-advisory**—giving everyday retail investors automated onboarding, monthly **SIPs**, systematic rebalancing, and **tax-loss harvesting** (selling losers to offset capital gains while staying invested via correlated substitutes).

So why haven't human advisors vanished? Three things break pure automation: **tail events** (pandemics or debt crises absent from historical correlations), **unstructured client context** (messy family goals and panic during crashes), and legally binding **fiduciary duties**. The winning setup is a **hybrid advisory model**: algorithms handle scale and discipline; humans handle trust, complex planning, and crisis calls.

Because markets are **non-stationary** (regimes keep shifting), every model must pass three gates: **backtesting** (historical replay), **out-of-sample testing** (untouched holdout data), and **continuous monitoring** for **model drift** (predictive decay as reality changes—*distinct* from portfolio **allocation drift** in Section 4.1).

> [!warning] Backtesting Trap
> Backtesting alone never proves a strategy works. Tweak parameters on history long enough and you'll **overfit** past noise that blows up live—which is why firms use independent **model risk teams** to stress-test strategies.

## AI in Insurance: Better Separation vs. Black-Box Risk

In underwriting, granular ML boosts **risk discrimination** (statistically separating high- and low-risk applicants—distinct from unlawful bias). The catch? Complex models turn into **black boxes** that lose **decision lineage** (the auditable step-by-step reason a rate jumped). Add Generative AI into the mix, and **hallucination**—inventing fake policy exclusions—becomes a fresh operational danger.

In claims, AI shines in three places: **automated triage** (fast-tracking simple claims, escalating tricky ones), **fraud detection**, and **computer vision** (checking uploaded accident photos against damage narratives to estimate repair costs, accelerated during COVID-19).

> [!example] Case Takeaway: Routine-Looking Vehicle Fraud
> A rear-end collision claim has a normal repair quote, yet the ML model flags it because three weak signals appear *together*: the policy is brand-new, the damage pattern doesn't quite match a rear-end hit, and the repair shop has a history of inflated claims. None of those proves fraud alone—it's the **joint multivariate pattern** that matters. The model's job is **prioritizing review**, never autonomous denial; a human investigator decides.

Faster payouts and cheaper safe-driver premiums are real wins, but two ethical hazards loom large: **encoded historical bias** (proxy variables quietly reproducing old disparities) and **wrongful claim denials** (caused by typos, awkward photos, or outdated rules). Fixing them requires **Responsible AI**: fairness audits, explainability, decision lineage, and human oversight.

## Institutional Accountability and the Human-in-the-Loop Boundary

Here is the regulatory headline that ties the whole week together: **a regulated financial firm is fully accountable for every AI/ML or GenAI outcome it deploys—even if it bought the tool from a third-party vendor.**

- **SEBI (India):** Robo-advisors fall under the **Investment Advisers Regulations, 2013** (registration, disclosures, fiduciary duty); firms with **investment discretion** fall under **Portfolio Manager (PMS)** rules. SEBI consulted on responsible AI/ML in June 2025, with final guidelines signaled as imminent by August 2026.
- **IRDAI (India):** Formed a dedicated AI governance working group in June 2026.
- **EU AI Act:** Risk-tiered legal rules requiring transparency, explainability, and human oversight for high-stakes financial and insurance AI.

Think about the two case studies from the source note. First, if HDFC AMC/Bank licenses an AI tool from TCS and it harms clients, SEBI holds the bank/AMC—not TCS—liable, because the licensee holds the license and fiduciary duty. Smart firms protect themselves upstream with vendor contracts demanding **explainability/decision lineage**, **normal + stress testing**, **cybersecurity/data protection**, and **SLAs, regulatory updates, and indemnity clauses**.

Second, should IRDAI allow a super-accurate ML model to **auto-reject a claim in one second** with zero humans? **No.** Input typos, outdated rules (like new **policy riders**), and opaque rejections cause devastating harm during emergencies. Draw the **Human-in-the-Loop (HITL)** line cleanly:

```mermaid
flowchart LR
    A["Incoming Claim"] --> B["Automated Pre-Validation (IDs, policy #, missing fields)"]
    B -->|"Admin defect"| C["Request Missing Info / Return"]
    B -->|"Valid submission"| D["ML Triage & Fraud Scoring"]
    D -->|"Low-risk, routine"| E["Fast-Track Settlement"]
    D -->|"High-value, ambiguous, or suspected denial"| F["Mandatory HITL Adjuster Review"]
```

Across Modules 3 and 4, the big pattern is unmistakable: **AI brings speed and scale, humans hold judgment and accountability**—setting up Week 5's financial data pipelines and Week 6's supervised ML.

---

# 4.4 Experiential Lab: Your First Transparent Underwriting Scorecard

Before jumping into formal supervised ML (Week 6) or credit scorecards (Week 7), `Week4_ELC_Starter.ipynb` puts you in the chair of an **underwriting analyst** at a multi-line insurer (auto, health, property). Working on one year of raw policies (`insurance_policies.csv` + `data_dictionary.md`), your goal is a **hand-computable, rule-based risk score** that flags high-risk applications for manual review.

Here is the five-step arc—and *why* each step matters:

1. **Inspect and clean data first:** Audit shape, types, and missingness. Drop **duplicate records**, standardize messy **`policy_type` casing** (`"Auto"` / `"AUTO"` / `"auto"`), and filter **implausible `age` values**. Crucially, treat **missing `prior_claims_count`** as a domain decision, *not* a reflex to fill with `0` or delete rows: it can be **informative missingness** (e.g., switchers from another insurer with no verified record). Check its actual claim rate against `0`, `1`, and `2+` prior claims first.
2. **Explore claim rates with counts beside them:** Bin continuous features (`age`, `years_with_insurer` tenure) and compute both `count` and `mean` of `claim_filed`. Always check sample size so a tiny bucket like $2/4 = 50\%$ doesn't fool you into treating noise like a real driver (compare $144/800 = 18\%$).
3. **Assign additive integer points using lift:** For factors showing genuine **claim-rate lift** (subgroup claim rate $\div$ overall baseline, e.g., $25\% / 10\% = 2.5\times$), assign simple integer points (like `+1` or `+3`). Anyone can verify the math on a napkin—instant decision lineage.
4. **Validate ordered tiers (`Low`, `Medium`, `High`):** Check *two* things at once: actual claim rates must climb **monotonically** from Low to High, *and* the share of applications sent to manual review must fit the underwriting team's **real-world capacity**.
5. **Write a crisp 150–250 word recommendation memo:** Cover (i) which rules, weights, and cutoff you picked plus review volume; (ii) tier-by-tier observed claim rates; (iii) what must happen before deployment (temporal out-of-sample test on the next year, auditing **claim severity** alongside binary **frequency**, and checking for bias); and (iv) honest limitations (coarse thresholds, missed interactions, single-year tuning, and strict use as an interim **HITL triage aid**—never auto-rejection).

> [!summary] Lab Takeaway
> Data hygiene comes before modeling, simple additive scorecards buy instant explainability, and even a humble heuristic needs monotonic separation, capacity realism, and temporal validation.

---

# Exam Cheat Sheet: Key Points to Write

## Key Terms & Plain-English Meanings

| Term | Plain-English Meaning |
| :--- | :--- |
| **MPT / Diversification** | Combining assets with imperfect correlation ($\rho < 1$) to lower portfolio volatility without changing standalone risk. |
| **SAA vs. TAA** | Long-term goal-anchored target mix (passive) vs. short-term tilts chasing mispricings/regimes (active). |
| **Allocation Drift vs. Model Drift** | Mechanical weight shift from unequal asset returns (fixed by rebalancing) vs. ML predictive decay as market regimes shift. |
| **Sharpe / Sortino / Alpha ($\alpha$)** | Return per total risk / return per downside risk only / excess return beyond benchmark expectation. |
| **TWR vs. MWR** | Cash-flow-neutral return (judges manager) vs. capital-weighted IRR (judges investor's actual ride). |
| **Adverse Selection vs. Moral Hazard** | *Pre-contract* risk (high-risk buyers flood flat rates) vs. *post-contract* risk (coverage encourages riskier behavior). |
| **Reinsurance** | Insurance for insurers; primary insurer *cedes* excess or correlated catastrophe risk to stay solvent and free reserve capital. |
| **Loading / Margin (Insurance)** | Expense surcharge / solvency & profit buffer (not PCA loadings or brokerage margin). |
| **UBI (Telematics & Wearables)** | Usage-based pricing from real driving/health behavior instead of static age/demographic proxies. |
| **Decision Lineage / Hallucination** | Auditable step-by-step rationale for a model decision / GenAI fabricating fake facts or policy exclusions. |
| **HITL (Human-in-the-Loop)** | Keeping qualified humans as the final decision-makers on high-stakes, ambiguous, or denial decisions. |
| **Informative Missingness** | When missing data (like unverified `prior_claims_count`) carries real risk signal rather than being safe to blindly fill with `0`. |

## If Asked in the Exam

1. **Why is asset allocation/diversification better than chasing the highest-return sector or raw CAGR?**
   Hit: joint portfolio risk via correlation ($\rho < 1$), Markowitz MPT, concentration/policy correlation (₹10 crore PSU example), systematic vs. idiosyncratic risk, risk-adjusted metrics (Sharpe/Sortino/Alpha), aligned benchmarks (Nifty 50 vs. sectoral), TWR vs. MWR, net-of-fee compounding, and FX separation.
2. **How do insurers prevent flat-rate collapse and catastrophic insolvency?**
   Hit: upfront premiums vs. bank spread; reserves & solvency under IRDAI; asymmetric information (adverse selection *before* vs. moral hazard *after*); mitigations (underwriting, exclusions, deductibles, limits); 3-stage claims lifecycle (disputes peak at Assessment); Law of Large Numbers + 3-part premium formula; reinsurance for correlated disasters (4 functions).
3. **Why can't AI completely replace human financial advisors or claims adjusters?**
   Hit: investing limits (tail events, unstructured client context, fiduciary duties → hybrid model + trust); insurance risks (black-box opacity/decision lineage, GenAI hallucination, encoded proxy bias, wrongful denials, input typos, policy-rider staleness); non-stationarity, overfitting, model drift.
4. **Who is legally accountable when a vendor's AI fails, and where does the HITL boundary sit?**
   Hit: Principle of Institutional AI Accountability (licensee stays liable—HDFC AMC/Bank vs. TCS); vendor safeguards (explainability, stress tests, cybersecurity, SLAs/indemnity); SEBI (IA Regs 2013, PMS discretion, AI consultations), IRDAI (June 2026 group), EU AI Act; safe automated pre-validation vs. mandatory HITL for substantive/high-value/ambiguous denials.
5. **How do you design a trustworthy pre-ML underwriting scorecard from messy policy data?**
   Hit: clean duplicates, casing, implausible ages; test missing `prior_claims_count` empirically (informative missingness); bin continuous variables and inspect `count` + `mean`; compute claim-rate lift for additive integer points; verify monotonic tier separation + review capacity; plan temporal out-of-sample, severity, and bias checks before deployment.

## Common Traps to Avoid

- **Mixing up twin terms:** Financial $\alpha$ (excess return) $\neq$ statistical Type I error $\alpha$; **allocation drift** (portfolio weights) $\neq$ **model drift** (ML decay); insurance **loading/margin** $\neq$ PCA loadings / brokerage margin; statistical **risk discrimination** $\neq$ unlawful social bias.
- **Trusting raw backtests or tiny sample buckets:** Both fool you with noise—demand out-of-sample/temporal testing and inspect group `count` alongside claim rate.
- **Auto-imputing missing `prior_claims_count` with `0`:** Blindly treating unknown history as "verified clean" hides real risk.
- **Confusing ML prioritization with autonomous denial:** Models can flag multi-factor fraud or validate missing intake fields, *not* issue unreviewed substantive rejections.
