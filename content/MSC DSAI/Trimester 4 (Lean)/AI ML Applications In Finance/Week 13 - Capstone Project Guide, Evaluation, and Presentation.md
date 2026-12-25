> [!info] Beginner-Friendly Lean Notes
> **What This Week Answers:** How do you take a vague real-world finance problem—with no pre-cleaned dataset or preset target—scope one sharp question, audit and model it honestly without leaking future data, and defend your recommendation to executives, risk officers, and technical peers?
> **Read Time:** ~9 min | **Full Detailed Notes:** [Open Original Note](<../../Trimester 4/AI ML Applications In Finance/Week 13 - Capstone Project Guide, Evaluation, and Presentation.md>)
> *(Currency key: **₹** = Indian Rupees; 1 lakh = 100,000; 1 crore = 100 lakh = 10 million.)*

# The Big Picture: Putting All 12 Weeks Together Without Training Wheels

In Weeks 1–12, every lab handed you a clean question and starter files. **Week 13 takes off the training wheels!** Real finance jobs start with messy business symptoms (*"late payments are rising"* or *"our fraud team is buried in alerts"*), not tidy Kaggle CSVs. Your capstone proves you can act like a trustworthy financial AI practitioner across four stages: scope one material question (`13.1`) → source ethical data, run real EDA & justify every choice (`13.2`) → pass an executive/risk review cleanly (`13.3`) → execute the checkpoint-driven **End-to-End Capstone Workbook** (`13.4`).

---

# 13.1 Capstone Requirements, Course Integration & Scoping

A strong capstone picks **one real financial problem**, applies at least one substantial course AI/ML method, and delivers **four integrated pillars**:
1. **Problem Framing:** One clear, decision-linked business question.
2. **Data & Methodology:** Ethical sourcing, quality audit, domain features, and leak-free modeling.
3. **Actual Results:** Honest metrics benchmarked against a **real operational baseline** (the bank's current rule, DTI cutoff, or simple logistic scorecard—**NOT** a dummy majority-class guess!).
4. **Limitation Assessment:** Candid statement of where the model fails and must not be trusted.

**Rule of thumb: Depth on ONE focused problem beats shallow breadth across five fancy models!** Every capstone MUST combine **Modules 5 & 6** (mandatory data quality + leak-free evaluation) with $\ge 1$ **applied module (Modules 7–12)**:
- *Modules 2–3:* Pipelines & **reconciliation matching logic** (matching two independent records, e.g., bank ledger vs. card-network file, to fix mismatches).
- *Module 7:* Credit **default** ($90+$ days overdue—distinct from software default!), scorecards & **cutoff analysis** (approval thresholds balancing interest income vs. loan losses).
- *Module 8:* Fraud & **card-testing velocity features** (spotting bursts of tiny ₹$50$ / USD $1$ stolen-card test charges).
- *Module 9:* Chronological **walk-forward backtesting** & stationarity.
- *Modules 10–12:* Financial NLP, GenAI guardrails, and **RegTech / model risk governance** (independent challenge committees & audit trails—not just IT logins!).

**Timeline & Format:** Plan backward from the deadline across 4 phases (*Scoping → Data & EDA → Modeling & Evaluation → Write-up & Presentation*). **Front-load scoping!** Use live sessions and discussion prompts like real pre-coding design reviews. *Individual capstones* give full control (tight scope needed); *group capstones* handle larger workstreams (watch coordination & fragmented writing).

## Narrowing a Big Idea into a Material, Answerable Question

In finance, a finding is **material** only if its economic impact (losses avoided, margin saved, staff hours freed) is big enough to change a real decision. A well-scoped topic has **(1) one clear question**, **(2) verified data access**, **(3) weeks-not-months feasibility**, and **(4) direct course alignment**.

Use the **Three-Stage Narrowing Funnel**:
1. **Stage 1 — Broad Domain:** e.g., *Fraud detection* (too vague—lumps together incompatible **application fraud**, **insider trading**, **money laundering**, **insurance claims fraud**, and **payment fraud**!).
2. **Stage 2 — Specific Subtype:** *Transaction fraud on real-time payment authorization logs*.
3. **Stage 3 — Concrete, Testable Question:** *"Can velocity-based features meaningfully improve detection of card-testing fraud specifically, compared to a baseline model without them?"*

> [!warning] Three Classic Scoping Traps (and Data Ethics!)
> 1. **Picking a topic before checking data exists.**
> 2. **Chasing breadth over depth** (cramming 4 models shallowly).
> 3. **Picking buzzwords over feasibility** (fancy architecture that stalls on bad data).
>
> **Strict Data Ethics:** Even if inspired by your workplace (or course tensions like **eKYC friction** vs. fraud, or **cloud concentration risk**), **NEVER** use unauthorized **PII** (customer names/IDs/accounts) or **MNPI** (secret market-moving corporate figures). Use only public, synthetic, or formally approved anonymized data!

---

# 13.2 Data Sourcing, EDA & Documenting the "Why"

| Sourcing Path | Examples | Mandatory Checks |
| :--- | :--- | :--- |
| **Public Datasets** | Kaggle, government portals, academic repos | Verify license/terms, quality & fit *before* committing |
| **Synthetic Data** | Programmatically generated (like course labs) | Document generation rules, assumptions & limits openly |
| **Organizational Data** | Approved workplace extracts | Written authorization + full anonymization/aggregation |

**Audit 3 classic financial data hazards:** **(1) Licensing/redistribution rules** (publicly viewable $\neq$ free to scrape/share), **(2) Survivorship bias** (missing bankrupt/delisted firms inflates backtests), and **(3) Selection bias** (loan tables only record repayment for *approved* borrowers, never rejected ones!).

## Module 5 Data Quality Audit & Purposeful EDA

Before touching any model, check four things:
1. **Missing values & Informative Missingness:** Never blindly fill medians! A missing credit-bureau score often marks a "thin-file" first-time borrower—a real risk signal you destroy if you overwrite it without a missingness flag!
2. **Duplicates:** Retried payment-gateway settlement rows inflate counts or leak across train/test.
3. **Implausible outliers:** Separate data bugs (negative counts, paise-vs.-rupee glitches) from true extremes (huge corporate wires, market crashes).
4. **Inconsistent formatting:** Currency symbols in number columns, messy text categories, UTC vs. local exchange timestamps.

**Good EDA** logs every issue fixed, uses **purposeful question-driven charts** (not random decorative heatmaps), notes narrow **market regimes** (e.g., low-rate boom vs. high-inflation hike cycle), and **visibly drives modeling choices** (imbalance → PR metrics; non-stationarity → differencing; informative missingness → flags). **Time-box EDA** so you don't polish charts forever!

## Modeling Documentation: Explain "Why," Not Just "What"

Follow a strict sequence: restate question → domain-justified features → **leak-free operation order** (scale, impute, and resample strictly *after* splitting to stop **look-ahead bias**) → benchmark against transparent baselines.

Banks' **Model Risk Management (MRM)** teams care about **why**:
- **Why this model?** E.g., Logistic regression fits small samples and consumer-lending **adverse action** rules (banks must legally tell rejected applicants *specific* understandable reasons like high utilization or recent missed payments!).
- **Why this metric?** Match the decision: **AUC-ROC** or **KS statistic** (maximum vertical gap between cumulative score curves of "bads" and "goods") for ranking, **average precision** for rare fraud/AML under high false-alarm costs, **walk-forward RMSE** for time series.
- **Honest reporting & code reuse:** Briefly report failed runs (no cherry-picking!). Reusing course lab code is great *if* you adapt and justify every piece.

> [!warning] The #1 Most Commonly Missed Capstone Step: Business / P&L Translation!
> Stopping at *"AUC = 0.84"* gives executives nothing to act on! Always translate scores into **financial materiality** on the P&L:
> - **Credit:** Moving a score cutoff cuts expected credit loss from $2.40\%$ to $2.15\%$ = **$25\text{ bps}$** ($1\text{ bp} = 0.01\%$) of net lending **margin** saved *(profit spread—different from SVM margin!)* vs. lost interest on good customers.
> - **Fraud:** Balancing fraud losses prevented vs. **false-decline revenue preserved** (not annoying good cardholders!) and **analyst review hours saved**.

---

# 13.3 Evaluation Rubric, Mixed-Audience Presentation & Practitioner Discipline

Grading mirrors a real **MRM** or **Credit Committee** review across **four criteria**: **(1) Problem Framing & Business Relevance**, **(2) Technical Execution** (leak-free splits, realistic baselines, matched metrics), **(3) Critical Thinking & Honest Limitations**, and **(4) Communication Clarity**. *(Notice: algorithmic complexity is NOT graded—an airtight logistic regression with clean P&L logic beats an unexplained deep net!)*

> [!warning] Two Pitfalls That Sink Good Projects
> 1. **Overclaiming Production Readiness:** Pretending historical accuracy guarantees live safety ignores **assumption risk** (future regimes changing) and creates unguarded monetary **exposure** (actual rupees at risk). Committees trust **failure-mode honesty**—clearly naming where the model must NOT be used!
> 2. **Retroactive EDA:** Skipping upfront data checks and bolting on disconnected charts afterward.

**4-Question Pre-Submission Self-Check:** (1) Do results connect back to the opening business question? (2) Is *why* documented for every choice? (3) Are ugly limitations stated plainly? (4) Can a stranger follow the whole report alone?

## Presenting to Three Audiences at Once

Real financial reviews put three groups in one room:
- **Business Leaders** (Credit Committee, Underwriting Leads, Portfolio Managers, Ops Heads): care about P&L, friction, staffing.
- **Risk & Compliance** (CRO, Compliance, MRM, Auditors, Regulators): care about legality, explainability, subgroup fairness, audit trails, tail risk.
- **Technical Peers** (Data Scientists / Quants): probe leakage, baselines, uncertainty, reproducibility.

**Solution:** Split deliverables into a decision-first **Executive Summary** + reproducible **Technical Appendix**. Follow three presentation rules: **(1) Lead with the business question & headline answer first**, **(2) Use clean visuals over giant number tables**, and **(3) Pass the One-Sentence Simplicity Test** (explain your core mechanism in one plain sentence!).

**Handling tough limitation questions:** Remember **"validation"** means two things—an ML holdout split vs. a bank's independent **model validation** stress-testing stability across different **market cycles** (booms + recessions). Model answer when asked *"Is it ready for live production?"*:
> *"This model performs well specifically on the historical period I tested, but I would want to validate it further across an additional, different market cycle before fully trusting it in live production use."*

**Four Enduring Pillars of Financial AI Discipline:** (1) **Problem first, model second**; (2) **Problem-matched evaluation**; (3) **Point-in-time honesty**; (4) **Transparent communication**—plus staying current with central-bank circulars (like **RBI** rules on digital lending, AI governance, and operational risk).

---

# 13.4 End-to-End Capstone Workbook (`Week13_Capstone_Workbook.ipynb`)

An $11$-hour guided scaffold targeting the 3-stakeholder mixed audience (using only Python/`pandas`/`numpy`/`scikit-learn`/`matplotlib`; **never copy** `Week13_Worked_Example.ipynb`!). Choose one of **3 Tracks**: **Track A (Public Dataset)**, **Track B (Extend a Week 5–12 Lab with a NEW question & NEW method)**, or **Track C (Own Synthetic Data with $\ge 1$ deliberately planted flaw** like informative missingness or temporal shift).

## Five Built-In Diagnostic Helpers (`RANDOM_STATE = 42`)

1. **`quality_report(df)`:** Prints rows, columns, exact duplicates, and per-column `dtype`, `missing_%`, `distinct` count, and sample value.
2. **`leakage_scan(df, target, threshold=0.75)`:** Skips ID columns ($\ge 95\%$ unique) and computes **symmetric single-column ROC-AUC** to catch both positive and *inverse* post-outcome leaks (e.g., `days_before_writeoff` with $a_c = 0.08 \to 0.92$!):
   $$
   \text{AUC}_{\text{sym}}(c) = \max\bigl(a_c,\; 1 - a_c\bigr) \in [0.5, 1.0]
   $$
   Flags $\ge 0.75$ for point-in-time domain review (strong real signal vs. hindsight leak!).
3. **`bootstrap_ci(metric_fn, y, scores, n=1000)`:** Computes a $95\%$ non-parametric **percentile bootstrap confidence interval** $[Q_{2.5}, Q_{97.5}]$ (skipping single-class rare-event resamples). *Key takeaway:* If a complex model's CI overlaps the simple baseline's CI (e.g., $[0.74, 0.84]$ vs. $[0.75, 0.83]$), extra complexity isn't justified!
4. **`calibration_table(y, p, bins=5)`:** Splits scores into $5$ quintiles comparing `mean_predicted` vs. `observed_rate`—essential whenever raw probabilities set loan prices or reserves!
5. **`capacity_report(y, scores, share=0.10)`:** Evaluates top-$n$ operational queues (`acted_on`, `found`, `precision`, `recall`, and **`lift`** $= \text{precision} / \text{base rate}$). *(Example: $10{,}000$ transactions, $1\%$ fraud base rate [$100$ frauds], $10\%$ capacity [$1{,}000$ reviews] catching $70$ frauds $\implies 7\%$ precision, $70\%$ recall, **$7.0\times$ lift** over random!)*

## Eight-Section Workflow & Five Final Pre-Flight Gates

| Section | Time | Core Work & Risk Controls | Checkpoint Question |
| :--- | :---: | :--- | :--- |
| **0. Scope** | 1h | 1-page plan: stakeholder, exact question, success metric, constraints, $\ge 2$ out-of-scope items | Can someone else tell what a *failed* project looks like? |
| **1. Source Log** | 1h | 6-field Data Source Log (source, license, date, size/period, target definition, limits) | Do you have the legal right to use/share this data? |
| **2. Understand Data** | 2h | `quality_report`, informative missingness, **temporal drift**, `leakage_scan`, $\ge 3$ question-titled charts | Log *every* removed/changed column and why. |
| **3. Plan & Build** | 2.5h | Deployment-matched split (random, time-based, or **group-based** keeping one entity on one side), $\ge 2$ baselines, 4-column decision table | If the fancy model isn't clearly better, what will you recommend? |
| **4. Evaluate Honestly** | 1.5h | **Single untouched test-set run**, `capacity_report`, `bootstrap_ci`, `calibration_table`, **subgroup error analysis** | State result + uncertainty in **one sentence** for a business head! |
| **5. Risks & Governance** | 1h | 7-item **Model Card** (intended/non-intended use, limits, CI performance, weak subgroups, explainability, **post-launch monitoring & review triggers**, governance) | Which *single* limitation worries you most, and what would reduce it? |
| **6. Mixed Presentation** | 1h | $\le 200$-word executive summary + **5-slide outline** (title + 1 point per slide) | Bridges business, risk, and technical readers |
| **7. Career Plan** *(ungraded)* | 1h | Rate $8$ course skills ($1\text{–}5$ + evidence), pick $2$ of $7$ finance pathways (credit/MRM, fraud/AML, quant, data/ML eng, NLP/GenAI, RegTech, product), write **90-day plan** | Personal career roadmap |

**Five Final Pre-Submission Gates:** (1) Clean top-to-bottom reproducibility, (2) **Single-touch test set** evaluated strictly *once*, (3) Full feature audit trail, (4) Headline metric paired with `bootstrap_ci` and baselines, and (5) Zero unsubstantiated claims!

---

# Quick Exam Cheat Sheet

## Plain-English Word List

| Term | Simple Meaning |
| :--- | :--- |
| **Operational Baseline** | The bank's actual current policy (rule, DTI cutoff, logistic scorecard)—NOT a dummy majority-class guess. |
| **Financial Materiality** | Economic impact (loss avoided, bps of margin saved) large enough to change a real business decision. |
| **Three-Stage Narrowing Funnel** | Refining a topic from Broad Domain $\to$ Specific Subtype $\to$ Concrete, Testable Question. |
| **Informative Missingness** | When a missing value itself carries signal (e.g., missing bureau score = "thin-file" new borrower). |
| **Adverse Action Rules** | Consumer-lending laws requiring specific, clear denial reasons for rejected loan applicants. |
| **KS Statistic** | Max vertical gap between cumulative score curves of "bads" and "goods" (measures cutoff separation). |
| **Assumption Risk / Exposure** | Risk that future market regimes break historical assumptions / actual monetary amount at risk of loss. |
| **Model Validation (Banking)** | Independent cross-cycle stress testing separate from developers (not just a notebook holdout split!). |
| **Symmetric Leakage AUC** | $\max(a_c, 1 - a_c)$ inside `leakage_scan`—catches both positive and inverse post-outcome leaks. |
| **Bootstrap CI / Calibration** | Non-parametric uncertainty bounds $[Q_{2.5}, Q_{97.5}]$ / checking predicted odds vs. observed event rates across quintiles. |
| **Lift (`capacity_report`)** | Queue precision divided by portfolio base rate (how many times better than random sampling). |
| **Group-Based Split / Subgroup Audit** | Keeping all rows of one customer on one split side / checking error disparities across demographic or product segments. |
| **Model Card & Review Triggers** | Structured governance sheet with quantitative tripwires (drift, hit rate) forcing re-validation or shutdown. |

## How to Answer Typical Subjective Exam Questions

1. **"How do you scope a strong financial AI capstone, and what traps ruin scoping?"** — Apply the **4 criteria** (single clear decision, verified data, feasible timeline, course alignment), **materiality**, and the **3-Stage Narrowing Funnel** (e.g., *Fraud $\to$ Payment authorization logs $\to$ Velocity features for card-testing vs. baseline*). Avoid the **3 traps**: committing before verifying data, breadth over depth, and buzzwords over feasibility—and strictly protect **PII/MNPI**.
2. **"Why is EDA mandatory before modeling, and what is the #1 missed step in financial ML projects?"** — Module 5 EDA catches **informative missingness** (thin-file borrowers), duplicates, outliers, formatting/timestamp mismatches, and narrow **market regimes**, directly shaping pipeline design (time-boxed!). The **#1 missed step** is **business / P&L translation**—converting AUC/RMSE into concrete cutoffs, **bps of net lending margin saved**, false-decline revenue preserved, or analyst hours freed.
3. **"Explain the five diagnostic helpers in the Capstone Workbook and why each prevents bad decisions."** — (1) `quality_report` catches missingness/types/duplicates; (2) `leakage_scan` uses symmetric $\max(a_c, 1-a_c)$ to flag post-outcome hindsight leaks; (3) `bootstrap_ci` tests whether complex-model lift is statistically real or overlaps the simple baseline; (4) `calibration_table` checks probability honesty for pricing/reserves; (5) `capacity_report` measures operational `precision`, `recall`, and `lift` inside fixed staff queues.
4. **"How should you present financial AI findings to a mixed audience and answer 'Is this production-ready?'"** — Separate a decision-first **Executive Summary** (for business leaders & risk/compliance) from a reproducible **Technical Appendix** (for technical peers). Lead with the business question/answer, use clean visuals, and pass the **One-Sentence Simplicity Test**. Never overclaim readiness—defend tested-period performance while specifying independent **model validation** across a different **market cycle** before live deployment.
5. **"What governance controls and pre-submission gates distinguish a trustworthy financial AI system?"** — Document **why** over **what** (MRM & **adverse-action** explainability), run **group/time splits**, touch the test set **exactly once**, complete a **7-item Model Card** (intended/non-intended use, subgroup errors, post-launch **monitoring & review triggers**), and enforce the **4 Pillars of Practitioner Discipline** (problem first, problem-matched evaluation, point-in-time honesty, transparent communication).
