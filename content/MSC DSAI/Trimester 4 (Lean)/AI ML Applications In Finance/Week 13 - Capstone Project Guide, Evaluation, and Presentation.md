> [!info] Lean Exam Briefing
> **The Big Picture:** Week 13 takes off the training wheels—turning an ambiguous financial business problem into a leakage-free, baseline-benchmarked, governance-ready capstone analysis that non-specialists can actually act on.
> **Read Time:** ~7 min | **Full Deep-Dive:** [Open Original Note](<../../Trimester 4/AI ML Applications In Finance/Week 13 - Capstone Project Guide, Evaluation, and Presentation.md>)

# The Big Picture: What This Week Is Really About

For twelve weeks, the course handed you clean pieces of the puzzle one at a time. Weeks 1–4 built the institutional world (digital identity, DPI, capital markets, insurance). Weeks 5–6 hammered home data auditing and honest validation. Weeks 7–11 gave you the modeling toolkit—credit risk, fraud, time series, NLP, and GenAI—and Week 12 wrapped everything in compliance, financial crime, and open-banking governance.

In real banking and fintech, though, nobody hands you a tidy CSV with a pre-labeled target column and a neat lab prompt. Problems walk through the door as messy business symptoms: *"Delinquencies are creeping up,"* or *"Our fraud team is drowning in manual alerts."* Week 13 is the final dress rehearsal where you act like a real financial AI practitioner from start to finish. You have to frame one decision-linked question, source compliant data and hunt down hidden traps, build honest baselines before touching complex models, and defend your limits in front of executives, risk reviewers, and fellow quants.

The story moves in four crisp acts: **scope** one sharp question (13.1), **source, audit, and justify** your data and modeling choices (13.2), **evaluate and present** honestly to a mixed institutional audience (13.3), and execute the whole journey inside the checkpoint-driven **Capstone Workbook** (13.4).

---

# 13.1 Scoping a Real Financial Question (Before Touching Code)

The single biggest mistake newcomers make is rushing straight into Python. The capstone instead mirrors institutional reality: it rewards **depth on one focused problem** over superficial breadth across five flashy algorithms. A complete project stands on four pillars: **problem framing**, **data and methodology**, **actual results**, and a candid **limitation assessment**.

And notice one huge twist about **baselines**. In a generic ML class, a baseline might be a dummy majority-class guesser. In finance, your baseline is the **incumbent production policy**—the rule-based fraud filter, fixed debt-to-income cutoff, or interpretable logistic regression scorecard already running the business.

## How the Whole Course Plugs Together

Every capstone is required to combine two **mandatory foundations** (Modules 5 and 6) with at least one **applied domain module** (Modules 7–12). You also carry forward engineering patterns from Modules 2–3.

| Module(s) | Core Technical Focus | Role in the Capstone |
|---|---|---|
| **Modules 2 & 3** | Pipelines, reconciliation matching logic, governance basics | Reusable matching (e.g., comparing internal bank ledgers vs. card-network settlement files) and structure |
| **Module 5** | Data quality assessment & EDA | **Mandatory:** auditing missingness, duplicates, outliers, and formatting |
| **Module 6** | Honest splits, evaluation rigor, class imbalance | **Mandatory:** leakage-free validation, decision-matched metrics, precision–recall trade-offs |
| **Module 7** | Credit risk, scorecards, explainability | Predicting **default** ($90+$ days past due), scorecards, and approval **cutoff analysis** |
| **Module 8** | Fraud & anomaly detection | Transaction fraud, rolling **velocity features** for card-testing micro-probes (e.g., ₹50 or \$1) |
| **Module 9** | Time-series forecasting & backtesting | Stationarity/differencing and strict chronological **walk-forward validation** |
| **Modules 10 & 11** | Financial NLP & Generative AI | Document classification, sentiment, and responsible GenAI extensions with controls |
| **Module 12** | Financial crime, RegTech & governance | Compliance framing, independent challenge committees, audit trails, and accountability |

*(Quick vocabulary check: financial **default** means contractual failure to repay—usually $90+$ days past due—not a software preset. And institutional **governance** means challenge committees, audit trails, and regulatory accountability over customer-affecting models, not IT login permissions.)*

## Timeline, Collaboration, and Choosing the Right Size

Plan **backward** from the deadline across four phases: (1) scoping, (2) data sourcing & EDA, (3) modeling & evaluation, and (4) writing & presenting. Front-load scoping—if your objective is fuzzy or your data is missing, no amount of hyperparameter tuning at the end will save you. Live sessions and discussion prompts serve the same role as pre-coding design reviews with bank sponsors: surfacing blind spots early.

| Dimension | Individual Capstone | Group Capstone |
|---|---|---|
| **Decision ownership** | Unilateral control over scope and narrative | Shared ownership requiring early consensus |
| **Feasible scope** | Tightly bounded to solo bandwidth | Broader workstreams via task division |
| **Primary risk** | Over-scoping beyond one person's time | Coordination drag and fragmented writing |

## Narrowing an Idea & Respecting Legal Boundaries

A good financial question respects **materiality**—meaning the economic impact (losses avoided, margin saved, analyst hours freed) is big enough to actually change a decision. Four checks define a well-scoped topic: **one clear business question**, a **realistic data path**, **time-bounded feasibility**, and **direct course alignment**.

To turn a vague urge into a testable hypothesis, run it through the **three-stage narrowing funnel**:

```mermaid
flowchart LR
    A["Stage 1: Broad Domain (e.g., Fraud detection)"] --> B["Stage 2: Specific Subtype (e.g., Real-time payment auth logs)"]
    B --> C["Stage 3: Testable Question (Velocity features vs. baseline on card-testing)"]
```

Why does this funnel matter? The worked example nails it: *"fraud"* is not one problem. **Application fraud** (fake loan identities), **insider trading**, **money laundering**, **insurance claims fraud**, and **payment fraud** have completely different data schemas and stakeholders. Narrowing from *"build a fraud model"* to *"Do velocity-based features meaningfully improve card-testing fraud detection over a baseline without them?"* pins down the exact phenomenon, the Module 8 mechanism, and the benchmark.

> [!warning] Three Scoping Traps (and Two Legal Lines You Cannot Cross)
> **Traps:** (1) committing before confirming labeled data exists, (2) chasing breadth over depth, and (3) picking buzzword-heavy architectures for impressiveness over feasibility.
> **Legal boundaries:** Great topic ideas often come from workplace bottlenecks or unresolved course tensions (like eKYC onboarding friction vs. fraud prevention, or **cloud concentration risk**). Still, workplace access never waives confidentiality: you may **never** expose **PII** (Personally Identifiable Information—names, tax IDs, account numbers) or **MNPI** (Material Non-Public Information—confidential market-moving corporate facts). Stick strictly to public, synthetic, or formally authorized anonymized/aggregated data.

---

# 13.2 Data Sourcing, Auditing, and Documenting the "Why"

Once your question is sharp, the story shifts to trust. In finance, even a brilliant model collapses if the data breaks licensing rules, encodes silent bias, or peeks into the future.

## Picking Data Without Importing Hidden Biases

| Sourcing Path | Examples | What You Must Verify & Document |
|---|---|---|
| **Public Datasets** | Kaggle, government portals, academic repos | Data quality, license/redistribution terms, and fit to your question |
| **Synthetic Data** | Generated tables mirroring course labs | Exact generation assumptions, structural patterns, and extrapolation limits |
| **Organizational Data** | Proprietary workplace extracts | Formal coursework authorization plus complete anonymization or aggregation |

Watch for three classic financial data hazards across all paths: **licensing restrictions** (publicly viewable regulatory or exchange tables often ban scraping or redistribution), **survivorship bias** (historical datasets that quietly drop bankrupt firms, delisted stocks, or closed funds inflate backtests), and **selection bias** (lending datasets only show repayment outcomes for *approved* borrowers—never rejected ones).

## Module 5 Quality Audits & EDA That Drives Decisions

Before fitting a single model, audit four data-quality dimensions:

1. **Missing values & informative missingness:** Check whether blanks correlate with the target before imputing. In lending, a missing bureau score often flags a *"thin-file"* first-time borrower—slapping in the median destroys a real risk signal.
2. **Duplicate records:** Catch exact or near-duplicates (like retried payment-gateway settlement messages) that double-count volume or leak the same entity into both train and test sets.
3. **Implausible outliers:** Separate genuine corruption (negative counts, paise-vs.-rupee or cent-vs.-dollar unit mismatches) from real extreme events (corporate treasury wires, market crashes).
4. **Inconsistent formatting:** Standardize mixed data types, dirty category strings, currency symbols inside numeric fields, and UTC vs. local exchange timestamps.

Good EDA is **not** a wall of pretty heatmaps. It delivers a **decision log** of every defect found and fixed, **purposeful charts** answering specific questions, and candid **data limitations**—including whether your sample only spans one **market regime** (for instance, a low-rate credit boom rather than a high-inflation downturn). Crucially, every EDA finding must drive a modeling choice: severe **class imbalance** ($<1\%$ fraud or prime defaults) pushes you to precision–recall metrics; **non-stationarity** justifies differencing (Module 9); informative missingness argues for missingness flags. And **time-box EDA** so you actually leave time to model.

## Documenting "Why" Over "What"—and Translating to P&L

Structure your modeling story in order: restate the question and algorithm fit $\to$ justify engineered domain features $\to$ enforce **strict operation ordering** (all scaling, imputation, and resampling happen strictly *after* splitting to prevent **look-ahead bias**) $\to$ benchmark against transparent baselines.

Your code already shows *what* ran. Your narrative must justify **why**—the exact standard a bank's **Model Risk Management (MRM)** team and external auditors enforce:

- **Model selection rationale:** Under consumer-lending **adverse action** rules, banks must give declined applicants clear, intelligible denial reasons (like high utilization or recent delinquency). That regulatory reality often favors a transparent scorecard over an opaque black box.
- **Metric selection rationale:** Match the metric to the decision. Use **AUC-ROC** or the **Kolmogorov–Smirnov (KS) statistic** (maximum vertical gap between cumulative score curves of "bads" and "goods") for ranking/cutoff discrimination; **average precision** for rare events with steep false-alarm costs; **walk-forward RMSE** for chronological forecasting.
- **Honest results & reused code:** Summarize unsuccessful experiments instead of cherry-picking your best run. Reusing earlier lab code (like Module 3 reconciliation or Module 7 scorecards) is welcome as *thoughtful adaptation*—understand, tailor, and justify it.

> [!warning] The Most Commonly Missed Step: Translating Metrics into Money
> Stopping at *"AUC = 0.82"* leaves decision-makers stranded. Connect statistical lift directly to **P&L materiality**: in credit, shifting a cutoff trades **expected credit loss avoided** against interest foregone from good borrowers, tracked in **basis points** ($1\text{ bp} = 0.01\% = 0.0001$, so cutting credit losses from $2.40\%$ to $2.15\%$ saves $25\text{ bps}$) of net lending **margin** *(here, profitability spread or trading collateral—not an SVM boundary margin)*. In fraud, tune thresholds across prevented fraud losses, **false-decline revenue preserved**, and **analyst review hours saved**.

---

# 13.3 Evaluation, Mixed-Audience Storytelling, and Discipline

Even flawless technical work dies in committee if reviewers spot overclaiming, tacked-on charts, or jargon-heavy slides. Capstone grading mirrors the pre-deployment checklist of an **MRM team** or **Credit Committee**—and notice that *algorithmic complexity is not on the rubric*.

| Rubric Dimension | What Reviewers Actually Check | Strong Signal |
|---|---|---|
| **1. Problem Framing & Relevance** | Is the question clear, motivated, and answerable? | Tight decision scope, verified data fit, clean method alignment |
| **2. Technical Execution** | Are techniques, splits, and imbalance handled right? | Leakage-free order, realistic baselines, domain features, matched metrics |
| **3. Critical Thinking & Limitations** | Do you honestly engage with where the model breaks? | Explicit data gaps, generalization limits, failed runs, next steps |
| **4. Communication & Clarity** | Can a stranger read it and understand the decision? | Clean structure, purposeful visuals, transparent logs, P&L translation |

## Two Pitfalls & the Four-Question Self-Check

Two failure modes reliably sink otherwise solid projects. First is **overclaiming results**: promising live production readiness ignores **assumption risk** (assuming tomorrow's regime looks like yesterday's training window) and creates unhedged financial **exposure** *(the actual dollar or rupee amount at risk of loss—not publicity)*. Committees respect **failure-mode honesty**: saying clearly where your model should *not* be trusted (such as unseen new-to-credit segments or macro shocks). Second is **insufficient or retroactive EDA**—silent defects left inside the pipeline, disguised with decorative post-hoc charts.

Before submitting, ask yourself four quick questions: (1) Does the business question line up cleanly with final outputs and policy recommendations? (2) Did I document *why* every major choice was made? (3) Are inconvenient caveats stated plainly? (4) Could an unfamiliar reviewer follow the whole chain standalone?

## Talking to Three Rooms at Once

Financial reviews put three distinct audiences in the same room:
- **Business Leaders** (Credit Committee chairs, Underwriting Leads, Portfolio Managers, Operations Heads) care about P&L impact, customer friction, and operational feasibility.
- **Risk & Compliance Reviewers** (CROs, Compliance Heads, independent MRM, internal auditors, regulatory examiners) care about legal defensibility, explainability, subgroup fairness, audit trails, and tail risk.
- **Technical Peers** probe split integrity, leakage, baseline fairness, statistical uncertainty, and reproducibility.

Solve this by splitting your deliverable in two: a decision-first **executive summary** (question, headline result with uncertainty, recommendation, explicit non-claims) backed by a reproducible **technical appendix**. During the presentation itself: **lead with the question and key finding first**, **favor visuals over dense numeric tables**, and pass the **one-sentence simplicity test**—if you cannot explain your core mechanism in one jargon-free sentence, you don't own it yet.

When risk reviewers push back on assumptions, don't get defensive and don't collapse into vague hedging. Remember also that **validation** is an overloaded word: in ML notebooks it means a holdout split; in regulated banking, **model validation** is an independent review (separate from model builders) checking conceptual soundness, data lineage, stress sensitivity, and stability across distinct **market cycles**. So if asked whether your model is ready for live deployment, the worked example gives the golden template: *"It performs well specifically on the historical period I tested, but I would want to validate it further across an additional, different market cycle before fully trusting it in live production."*

> [!summary] Four Pillars of Enduring Practitioner Discipline
> 1. **Problem First, Model Second** — anchor in a real financial decision before picking algorithms.
> 2. **Problem-Matched Evaluation** — align splits, baselines, and metrics to real constraints.
> 3. **Point-in-Time Honesty** — separate what was knowable *at decision time* from hindsight knowledge.
> 4. **Transparent Communication** — pair evidence-bounded findings with explicit limits, while keeping up with evolving supervisory guidance (such as circulars and annual reports from the **Reserve Bank of India (RBI)** and global regulators).

---

# 13.4 Inside the Capstone Workbook (Your 11-Hour Playbook)

Section 13.4 turns all of that theory into `Week13_Capstone_Workbook.ipynb`—a free, standard-stack (`pandas`, `numpy`, `scikit-learn`, `matplotlib`, `RANDOM_STATE = 42`) scaffold with an ~11-hour budget and a companion reference (`Week13_Worked_Example.ipynb`, whose topic you may *not* copy; any voluntary paid tool must be disclosed with a free alternative).

First, pick one of three **tracks**:
- **Track A (Public Dataset):** Real external sourcing, schema checks, and license/bias auditing.
- **Track B (Extend an Earlier Lab):** Reuse a Week 5–12 dataset to answer a **new** question with a **different** method.
- **Track C (Own Synthetic Data):** Generate data with documented assumptions and at least one deliberately planted flaw (e.g., informative missingness, severe imbalance, or temporal shift).

## Five Reusable Diagnostic Helpers (What They Do & Why They Matter)

Rather than writing boilerplate from scratch, the workbook gives you five guardrails enforcing Modules 5, 6, and 13:

| Helper Function | What It Checks | Why It Matters in an Exam / Real Bank |
|---|---|---|
| `quality_report(df)` | Row/column counts, exact duplicates, per-column `dtype`, `missing_%`, `distinct`, sample row | Instantly flags text-typed numbers, IDs, constants, and missingness patterns |
| `leakage_scan(df, target, threshold=0.75)` | Drops near-unique IDs ($\ge 95\%$ unique), encodes categories/medians, ranks single-column symmetric ROC-AUC | Catches *both* positive and inverse post-outcome leaks (e.g., `days_before_writeoff` at $0.08$ folds to $0.92$) |
| `bootstrap_ci(metric_fn, y, scores, n=1000)` | $95\%$ percentile bootstrap CI (with a single-class guard for rare-event resamples) | Stops you from upgrading to a complex model when CIs overlap with a simple baseline |
| `calibration_table(y, p, bins=5)` | Quintile comparison of mean predicted probability $\bar{p}_b$ vs. observed event rate $\bar{y}_b$ | Crucial when decisions need true probabilities (loan pricing, reserves, insurance), not just rankings |
| `capacity_report(y, scores, share=0.10)` | Top-$n$ queue metrics: `acted_on`, `found`, `precision`, `recall`, and `lift` | Mirrors real staffing limits—e.g., reviewing only the top $10\%$ of daily transactions |

The one tiny formula worth remembering from `leakage_scan` is the symmetric fold:

$$
\text{AUC}_{\text{sym}}(c) = \max(a_c,\, 1 - a_c)
$$

In plain English, this treats a feature that predicts the *opposite* of the target just as suspiciously as one that predicts it directly—because an inverse post-outcome field leaks just as much hindsight as a positive one. Any column clearing $0.75$ isn't automatically guilty; domain point-in-time auditing decides whether it's a legitimate star signal or a hindsight leak.

And in `capacity_report`, **lift** is simply $\text{lift} = \bar{y}_T / \bar{y}$—in plain English, how many times richer in true cases your top-ranked review queue is compared to picking randomly. If $10{,}000$ daily transactions have a $1\%$ fraud rate ($100$ frauds) and your team can only inspect the top $10\%$ ($1{,}000$ cases), catching $70$ frauds delivers $7.0\%$ precision, $70\%$ recall, and a $7.0\times$ lift.

## The Eight-Section Workflow & Its Mandatory Checkpoints

Notice the four institutional risk controls woven across these steps: **temporal drift** checks, **group-based splits** (keeping all rows of a customer/entity on one side to stop memorization), **subgroup error analysis** (fair-lending and reputational checks), and a **Model Card** with **post-launch monitoring and review triggers** (tripwires that force re-validation or shutdown).

| Section | Time | Core Deliverable | Mandatory Checkpoint Question |
|---|---|---|---|
| **0: Scope** | ~1 hr | 1-page scope (stakeholder, question, metric vs. alternative, constraints, $\ge 2$ out-of-scope items, plan) | Could someone tell, from your statement alone, what a *failed* project looks like? |
| **1: Source Data** | ~1 hr | 6-field **Data Source Log** (source, license, date, size/period, target definition, limits) | Do you have the right to use and share/describe this data? |
| **2: Understand Data** | ~2 hrs | `quality_report`, informative missingness, drift, `leakage_scan`, $\ge 3$ question-titled charts | Write down every column you removed or changed, and why. |
| **3: Plan & Build** | ~2.5 hrs | Deployment-matched split, $\ge 2$ baselines, training-only CV, 4-column decision table | If your stronger model isn't clearly better than the simple one, what will you recommend? |
| **4: Evaluate** | ~1.5 hrs | **Single untouched test run**, `capacity_report`, `bootstrap_ci`, `calibration_table`, subgroup errors | State your result in one sentence a business head understands, *with uncertainty*. |
| **5: Risks & Gov.** | ~1 hr | 7-item **Model Card** (intended/non-intended use, limits, uncertainty, weak segments, explainability, monitoring triggers, governance) | Which single limitation worries you most, and what would reduce it? |
| **6: Present** | ~1 hr | $\le 200$-word executive summary + **5-slide** outline (title + one core point per slide) | *(Bridges business, risk, and technical audiences)* |
| **7: Skills Forward** | ~1 hr *(ungraded)* | Rate $8$ skill areas ($1$–$5$) with evidence, pick $2$ of $7$ finance pathways, build a **90-day plan** | *(Personal career roadmap)* |

*(The 7 unranked pathways span credit-risk/model validation, fraud/financial crime, quant/markets, data & ML engineering, text/GenAI, compliance/RegTech, and AI-evaluating product/strategy roles.)*

Finally, before turning anything in, clear the **five pre-flight gates**: (1) clean top-to-bottom **reproducibility**, (2) **single-touch test integrity** (test set opened *exactly once* after locking choices), (3) full **feature audit trail**, (4) headline performance paired with **`bootstrap_ci`** and **baselines**, and (5) **evidence-bounded claims**.

---

# Exam Cheat Sheet: Key Points to Write

## Key Terms & Plain-English Meanings

| Term | Plain-English Meaning |
|---|---|
| **Financial baseline** | The incumbent production decision policy (rules, fixed cutoff, or logistic scorecard)—not a dummy predictor |
| **Materiality** | Economic impact large enough (losses avoided, margin saved, hours freed) to alter an institutional decision |
| **Default** | Contractual failure to repay principal or interest (conventionally $90+$ days past due) |
| **Velocity features** | Rolling short-window transaction count/spend features catching rapid card-testing bursts |
| **Reconciliation matching** | Comparing two independent financial records (e.g., internal ledger vs. settlement file) to resolve gaps |
| **PII / MNPI** | Regulated personal data (names, IDs, accounts) / confidential market-moving corporate info |
| **Survivorship / Selection bias** | Dropping bankrupt or delisted entities / observing outcomes only for approved applicants |
| **Informative missingness** | Missing values correlated with the target (e.g., missing bureau score = thin-file borrower) |
| **Market regime / cycle** | Distinct macro environment (e.g., low-rate boom vs. high-inflation downturn) where relationships shift |
| **Look-ahead bias** | Future or test-set statistics bleeding into training (e.g., scaling/imputing before splitting) |
| **Adverse action rules** | Consumer-lending rules requiring clear, specific denial reasons for declined applicants |
| **KS statistic** | Max vertical gap between cumulative score distributions of "bads" and "goods" (cutoff discrimination) |
| **Basis point (bp)** | $0.01\%$ ($0.0001$); $25\text{ bps}$ = $0.25\%$ improvement in credit loss or net lending margin |
| **MRM / Model validation** | Independent bank team & review checking soundness, data lineage, stress sensitivity, and cross-cycle stability |
| **Assumption risk / Exposure** | Risk that future regimes differ from training data / actual monetary amount at risk of loss |
| **Model Card & review triggers** | Governance dossier documenting limits plus quantitative tripwires mandating re-validation or shutdown |

## If Asked in the Exam

1. **How do you scope an ambiguous financial AI problem?** Apply the four pillars, check materiality, and run the **three-stage narrowing funnel** (broad domain $\to$ specific subtype $\to$ testable question with baseline and mechanism). Verify data access and PII/MNPI compliance *before* coding.
2. **What makes financial data auditing and modeling documentation different from generic ML?** Cite Module 5 checks (especially informative missingness and unit mismatches), survivorship/selection bias, strict post-split operation ordering (no look-ahead bias), adverse action explainability, and translating AUC/RMSE into **P&L materiality** (basis points of margin, false-decline revenue, analyst hours).
3. **How do you evaluate and justify whether a complex model beats a baseline?** Use a single-touch, deployment-matched split (time- or group-based when needed), compare against an operational baseline, attach **`bootstrap_ci`** (overlapping CIs = no justification for extra complexity), check **`calibration_table`** for probability-driven tasks, run **`capacity_report`** under staffing limits, and audit subgroup errors.
4. **How do you present findings and handle tough risk-committee questions?** Split into a $\le 200$-word decision-first **executive summary** and a reproducible **technical appendix**, use visuals over dense tables, pass the **one-sentence simplicity test**, and frame production readiness honestly—distinguishing ML holdout splits from independent cross-cycle bank **model validation**.
5. **What governance controls belong in a production-minded capstone?** Complete a 7-item **Model Card** covering intended/non-intended use, uncertainty, weaker segments, explainability, **post-launch monitoring & review triggers**, and regulatory alignment (e.g., RBI circulars, Modules 7/11/12).

## Common Traps to Avoid

- **Treating algorithmic complexity as a goal:** Complexity isn't on the rubric; an airtight logistic regression with clean validation and P&L linkage beats an unexamined black box.
- **Forgetting to convert metrics to money:** Reporting AUC/RMSE without an operational cutoff, basis-point impact, or review-queue trade-off is the most commonly missed capstone step.
- **Touching the test set repeatedly or pre-split preprocessing:** Tuning on test results or imputing/scaling before splitting destroys validity through look-ahead bias.
- **Overclaiming live production readiness (or skipping upfront EDA):** Ignoring assumption risk, market-cycle shifts, or tacking on post-hoc charts immediately fails MRM-style review.
