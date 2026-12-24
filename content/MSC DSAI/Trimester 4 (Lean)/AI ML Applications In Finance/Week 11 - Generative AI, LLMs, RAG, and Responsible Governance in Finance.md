> [!info] Lean Exam Briefing
> **The Big Picture:** Week 11 moves from models that *label* financial data to **generative Large Language Models (LLMs)** that *write* prose, summaries, and code—then tackles their core weakness (fluent fabrication) using **RAG**, **prompt engineering**, and regulated **AI governance**, culminating in an end-to-end grounded Q&A pipeline for an Indian NBFC.
> **Read Time:** ~7 min | **Full Deep-Dive:** [Open Original Note](<../../Trimester 4/AI ML Applications In Finance/Week 11 - Generative AI, LLMs, RAG, and Responsible Governance in Finance.md>)

# The Big Picture: What This Week Is Really About

Think of the jump from Week 10 to Week 11 like hiring a new colleague. In Week 10, your NLP tools were sharp analysts with clipboards: give them an earnings transcript or news wire, and they handed back neat labels—sentiment scores, linked entities, or topic tags. In Week 11, you cross into **generative AI**, which is like hiring a fast, articulate writer who can read messy documents and draft summaries, client replies, regulatory filings, and starter code on the fly.

That power immediately runs into a wall inside a bank. LLMs are built to predict *plausible next words*, not to check facts, run exact arithmetic, or obey securities law. A confident, polished falsehood—a **hallucination**—is harmless in casual brainstorming, yet inside a regulated institution it can trigger bad trades, leaked client secrets, or unlawful financial advice.

So the entire week follows one clean, four-step story arc: first, understand *how* transformers and LLMs work and why they inevitably hallucinate and miscalculate (**11.1**); next, tether them to verified institutional documents with **RAG** and constrain their behavior with **prompt engineering** (**11.2**); then, wrap them in real-world risk controls, human oversight, and the **NIST AI RMF** (**11.3**); and finally, test every piece together on a real-style internal Q&A pilot for **Kaveri Finance Limited** (**11.4**).

---

# 11.1 Generative AI, LLMs, and the Transformer Engine

For years, financial ML meant **predictive models**: feed tabular ratios or transaction logs into a credit scorecard, fraud classifier, or volatility forecaster, and get back a fixed number or label. Yet banks actually run on text across all three tiers—the **front office** (client-facing relationship managers, advisors, and analysts), **middle office** (risk, legal, and compliance), and **back office** (operations, settlement, accounting, and customer service).

That gap is why **generative AI** matters so much: given a prompt or multimodal input, it creates *original* content (text, images, audio, code, or synthetic test data). A **Large Language Model (LLM)** is the text-focused slice of that umbrella (like ChatGPT, Claude, or Gemini), trained to predict the next token in a sequence conditioned on everything before it.

| Dimension | Predictive Models | Generative AI / LLMs |
| :--- | :--- | :--- |
| **Input** | Structured tabular features (ratios, logs) | Prompts, documents, code, multimodal inputs |
| **Output** | Fixed label or scalar (e.g., PD, volatility) | Original prose, summaries, JSON, code, media |
| **Objective** | Classification or regression | Next-token prediction (for LLMs) |
| **Finance Tasks** | Credit scoring, fraud detection, forecasting | Summarizing calls, drafting filings, Q&A, coding |

It sounds almost too simple—how does guessing the next word teach a machine to summarize a regulatory circular or write code? Because training billion-parameter models via next-token cross-entropy on trillions of tokens across books, financial text, news, and code forces the network to absorb syntax, domain jargon, and multi-step patterns. Three forces converged to make this work: the **transformer architecture**, **massive GPU compute**, and **enormous curated text corpora**.

In practice, that instantly maps onto everyday finance: relationship managers prepping **portfolio** reviews, **compliance officers** drafting statutory **regulatory filings** for **RBI**, **SEBI**, or **SEC**, equity analysts condensing **earnings call** transcripts, and back-office teams automating routine fee or card queries so humans can focus on sensitive disputes.

## Why Transformers Replaced Earlier Networks

Older sequential networks—**Recurrent Neural Networks (RNNs)**—read documents strictly one token at a time through a fixed-size hidden state. That created two fatal bottlenecks for finance: you couldn't train them in parallel on GPUs, and early context faded over long texts. Think of reading a 40-page loan contract: an RNN forgets a key definition on page $2$ before hitting a covenant exception on page $40$.

The **transformer** (*"Attention Is All You Need"*, 2017) fixed both flaws with the **attention mechanism**. Instead of passing a fragile baton word by word, attention lets *every* token look directly at *every other* token in the context window at once and learn importance weights regardless of distance. Take the sentence *"The bank raised interest rates because inflation increased."* Read in isolation, *"bank"* could mean a riverbank; with self-attention, *"bank"* links directly to *"interest rates"* and *"inflation"*, instantly resolving the ambiguity.

Because all pairwise interactions run simultaneously, transformers map beautifully onto parallel GPU hardware. That unlocked **empirical scaling laws**: performance historically climbed predictably as parameter counts (e.g., $7\text{B} \to 70\text{B}$) and training data grew together. Lately, however, research has pivoted toward smaller, compute-efficient models—and banks *love* that shift. Financial firms hold **Personally Identifiable Information (PII)**, **Material Non-Public Information (MNPI)** (unpublished earnings or M&A subject to insider-trading laws), and proprietary underwriting rules. A compact, capable model running **on-premises** keeps all of that off external cloud APIs.

## Two Built-In Weaknesses You Can't Ignore

Even the smartest unguarded LLM shouldn't touch a bank's **balance sheet** (assets like loans, liabilities like deposits/debt, and loss-absorbing equity) on its own, for two structural reasons:

- **Imprecise numerical reasoning:** Transformers predict digit tokens by pattern completion rather than executing deterministic math. Multi-step compounding, balance-sheet reconciliations, and footnote ratios silently break—so production pipelines always hand arithmetic off to deterministic code or calculators.
- **Hallucination:** Fluent, authoritative prose stating fabricated or unverified facts. Notice a quick vocabulary distinction in finance: **liability** can mean a drawback in casual talk, money owed on a balance sheet, or *legal responsibility* for fines and client restitution. Hallucinations happen because of (1) **next-token mechanics** (sampling plausible text with no database check), (2) **knowledge gaps and cutoff dates** (e.g., GPT-4, released March 14, 2023, knows nothing after its cutoff and guesses instead of abstaining), and (3) **context blending** (merging facts across different firms). In real workflows, they look eerily real: dead URLs, invented papers or legal cases, fake software APIs, and **self-contradictions** mid-chat.

Once you see that LLMs are brilliant readers with frozen memories and a habit of guessing, the next engineering step becomes obvious.

---

# 11.2 Grounding and Controlling LLMs: RAG & Prompt Engineering

A standalone LLM can't answer *"What is this client's healthcare exposure?"* (in finance, **exposure** is the money or portfolio share at risk to a sector or borrower—say, ₹$22$ lakh in healthcare out of a ₹$1$ crore portfolio, or $22\%$). It has neither the client's live holdings nor your firm's private analyst view. To make LLMs safe for finance, you pair **Retrieval-Augmented Generation (RAG)**—which supplies *verified evidence*—with **Prompt Engineering**—which enforces *rules, abstention, and output format*.

```mermaid
flowchart LR
  Q["User Query"] --> R["Retrieve Top-k Chunks"]
  KB["Trusted Docs (Indexed & Chunked)"] --> R
  R --> P["Augment Prompt + Guardrails"]
  P --> L["LLM Grounded Generation"]
  L --> A["Cited Answer / JSON / Escalate"]
```

## RAG: Open-Book Exams for LLMs

**RAG** turns a closed-book memory test into an open-book exam. You slice trusted documents (credit policies, compliance manuals, filings, portfolio records) into searchable **chunks** and index them. At query time, the system pulls the top-$k$ relevant chunks, injects them into the prompt with grounding instructions, and asks the LLM to answer *only* from what it was just handed.

Finance needs RAG for three big reasons: **proprietary knowledge** (keeping live client records and internal lending policies out of public model weights), **currency** (pulling fresh filings and holdings past static training cutoffs), and **auditability** (attaching verbatim citations so regulators can inspect the exact source—extending Module 6 **interpretability** to generative AI). In the wealth-management example, a standalone LLM either refuses or invents a fake healthcare exposure percentage; a RAG assistant fetches live client holdings *plus* the firm's latest healthcare note and produces a tailored, verifiable answer.

> [!warning] The Chunking Granularity Trade-Off
> Just like sentence- vs. document-level sentiment (Module 10), chunk size matters enormously in finance—where a **footnote** or policy **exception clause** can flip the headline rule right above it.
> - **Too large:** Preserves narrative context, but dilutes retrieval scores with irrelevant text and distracts the LLM.
> - **Too small:** Matches tight phrases, but slices off vital qualifiers (fiscal year, footnote, entity name, exception).
> Optimal chunk size and overlap always need empirical testing on real domain queries.

## Prompt Engineering: Guardrails Without Touching Weights

**Prompt engineering** doesn't retrain the model; it systematically designs instructions, context, constraints, and examples so outputs stay accurate, consistent, and machine-readable. Four techniques do the heavy lifting:

1. **Specificity, criteria, and context:** Tell the model *what* to evaluate (e.g., an applicant's **debt-to-income (DTI) ratio**—monthly debt divided by gross monthly income, such as ₹$40{,}000/$₹$1{,}00{,}000 = 40\%$—alongside policy rules for a **human underwriter**). Watch out for the classic trap: **long does not mean specific**—rambling prompts without clear boundaries still drift.
2. **Structured output formatting:** Require numbered bullets or strict JSON keys so downstream software can parse replies reliably.
3. **Few-shot prompting:** Drop in $2\text{–}3$ labeled input-output examples to teach firm-specific taxonomies (like dispute categories).
4. **Uncertainty allowance and temperature control:** Explicitly permit *"I don't know / not specified in the text"* when evidence is missing, and **lower sampling temperature** for deterministic, audit-friendly **reproducibility**.

Look at how fast specificity transforms output: asking *"Summarise these documents"* across four quarterly earnings PDFs produces a muddy blend. Rewriting it to ask for *exactly five bullets comparing quarter-wise earnings growth, sales growth, and strong vs. weak areas*—or three bullets focused strictly on changes to **forward guidance** (management's official projection of future revenue or margins, which often moves stocks more than past results)—gives an analyst something actually usable.

The **Meridian Bank complaint assistant** clinic shows RAG and prompting working together in production. A naive prompt (*"Read this complaint and tell the customer what to do"*) is a legal disaster waiting to happen. The re-engineered version restricts replies strictly to retrieved policy excerpts, caps length at $120$ words, orders the flow (*acknowledge → state policy → next step*), **bans unauthorized refund promises and financial advice** (protecting licensed **suitability** rules), triggers `escalate: true` when policy doesn't cover the issue, and returns strict JSON (`reply`, `policy_section_used`, `escalate`) for ticketing software. Just like predictive models, prompts must be **iteratively validated** against realistic and adversarial test suites—never signed off after one or two lucky runs.

---

# 11.3 Responsible Governance, Risks, and Financial Use Cases

Now imagine your RAG assistant is live. Traditional **Model Risk Management (MRM)** still applies—independent validation, documentation, ongoing monitoring, bias checks, and watching for **model drift** (stale patterns or outdated policies as rates and rules change). But generative AI introduces three new headaches on top:

1. **Hallucination as legal exposure:** An unguarded chatbot advising a **retail customer** to buy a **mutual fund** breaches licensing, **fiduciary duty**, and **suitability** laws (e.g., SEBI Investment Advisers Regulations)—an immediate **regulatory breach**.
2. **Data leakage:** Unlike dramatic external hacks, leakage happens routinely through everyday staff pasting **PII**, **MNPI**, credentials, or proprietary **underwriting thresholds** into public chatbots—plus internal **RAG permission leaks** (surfacing HR or M&A files to unauthorized roles) and **over-privileged AI agents**.
3. **Prompt injection and jailbreaks:** Adversarial text hidden in user inputs or external documents/emails that hijacks system rules—for instance, an invisible instruction inside an incoming email tricking an inbox-summarizing assistant into following a malicious link or forwarding confidential messages.

Fighting leakage and misuse takes layered defenses: **enterprise/paid API tiers** (contractually excluding prompts from vendor training, with encryption and logging), **endpoint/browser DLP** (blocking unredacted PII before it leaves), **strict least-privilege RBAC inheritance** (so RAG only surfaces documents the *user* is cleared to read), and clear **acceptable-use policies with staff training**.

## The Four Governance Pillars

- **Proportionate human-in-the-loop oversight:** Scale review to the stakes. Automate low-stakes info queries, but keep meaningful human sign-off on advice, credit, complaints, and legal/compliance decisions. Remember: *"the model suggested it"* is never a defense before regulators or courts.
- **Forensic documentation & versioning:** Log four things to reconstruct any output during an audit—(1) model identity and version, (2) knowledge sources and document versions, (3) prompt template version history, and (4) full input, retrieval, and output logs.
- **Third-party vendor risk:** Mirror cloud governance (Module 2): verify prompt retention, zero-training guarantees, **data residency** (keeping financial data inside national borders, e.g., RBI localization mandates), encryption, and shared-responsibility boundaries.
- **The NIST AI Risk Management Framework (AI RMF):** Organize controls across four functions:

| NIST Function | Core Purpose | Finance GenAI Example |
| :--- | :--- | :--- |
| **Govern** | Policies, roles, accountability | Acceptable-use policies, tool tiers, vendor due diligence |
| **Map** | Inventory uses & failure modes | Classify stakes; map hallucination, leakage, wrong-year risks |
| **Measure** | Benchmark & monitor metrics | $\text{Hit}@k$, reciprocal rank, refusal & hallucination rates |
| **Manage** | Mitigate & remediate risks | Confidence thresholds, RBAC, DLP, HITL gates, audit logs |

Note that even **RAG does not eliminate risk**—it just moves the failure surface. In a **loan-policy RAG assistant**, stale policy versions or weak retrieval can still cause unauthorized approval promises, and sneaky queries can try to probe internal thresholds. Safeguards: active-version filtering, confidence-threshold abstention, human review before binding commitments, and corpus segregation (indexing only customer-approved docs).

## Triaging Use Cases: Not Every Task Deserves Automation

Real-world deployments cluster around three patterns: **document summarization** (earnings calls and **equity research reports**, reviewed by humans before shaping an **investment or lending thesis**), **customer-facing virtual assistants** (routine FAQs with escalation for complaints/advice), and **internal code assistance** (drafts reviewed and tested by engineers). Meridian Bank's five-task triage shows proportionate governance in action:

| Use Case | Audience | Risk if Wrong | Oversight & Guardrails |
| :--- | :--- | :--- | :--- |
| Branch timings reply | Customer | Minor inconvenience | Automate via RAG + logging |
| Earnings-call summary | Analyst | Flawed investment view | RAG + structured prompt + **analyst verification** |
| *"Buy ICICI Bluechip Fund?"* | Customer | **Regulatory breach** | **Forbid**; escalate to licensed human advisor |
| Data pipeline code draft | Engineer | Buggy data job | Human code review + automated tests |
| Loan approve/decline | Customer | Fair-lending / legal breach | **Never** delegate to LLM; use validated scorecards + human underwriting |

Before green-lighting *any* proposal, run the **three-question appropriateness check**: (1) does it actually need language generation instead of a simpler predictive model or rule? (2) can it be grounded reliably via RAG? (3) can proportionate human oversight sit inside the workflow? Pair that with disciplined team habits: never paste unredacted data into unapproved tools, version every prompt and log, verify against citations, disclose scope limits, and own the outcome instead of blaming the AI.

---

# 11.4 Experiential Lab: "Ask the Annual Report" at Kaveri Finance

To make all of this concrete without API randomness, the Week 11 lab (`Week11_ELC_Starter.ipynb`) builds, breaks, fixes, thresholds, and audits a zero-API grounded Q&A assistant for **Kaveri Finance Limited**, a mid-sized Indian **NBFC** (an RBI-regulated lender that makes loans without taking demand deposits, funded by wholesale debt, bonds, and bank lines).

The **Head of Compliance** wants an internal staff pilot grounded in **annual reports** and policies, using Indian fiscal years (**April 1–March 31**, so `FY25` = `FY2024-25`, `year = 2025`; undated standing policies get `year = 0` so year filters never drop them). The dataset contains three CSVs: `documents.csv` ($25$ sections from FY24/FY25 reports, credit policy, and AI Use Policy), `questions.csv` ($32$ questions, including $6$ unanswerable, split strictly into `dev` for Steps 1–5 tuning and held-out `test` for final reporting), and `glossary.csv` (mapping informal staff phrasing to formal terms).

Along the way, you see classic Indian NBFC health terms: **advances** (loans extended), **NPAs** (loans overdue beyond $90$ days under RBI rules), **Gross NPA** (defaulted loans as a share of total gross advances, typically around $3\%\text{–}4\%$ before deducting **provisions** or loss reserves), and **CRAR** (Capital Adequacy Ratio—regulatory capital over risk-weighted assets, with RBI's minimum typically $15\%$, and "high teens" meaning $\approx 16\%\text{–}19\%$).

## Why Deterministic Stand-Ins?

Instead of a real LLM, the lab isolates retrieval and thresholding using two deterministic stand-ins:
- **`stub_llm` (eager grounded):** Picks the highest-overlap sentence from supplied chunks (or two sentences from two chunks on comparison queries like `compare`/`change`/`between`). Because it *always* extracts from any non-empty chunk list, weak retrieval guarantees wrong answers.
- **`stub_llm_no_context` (ungrounded prior):** Uses regex rules to spit out fluent industry averages (e.g., *"Gross NPAs are typically 3%–4%"*). It sounds impressively smart—and is dangerously wrong for Kaveri-specific numbers.

## The Seven-Step Engineering & Audit Arc

1. **Chunking & baseline TF-IDF (`dev`):** Build sliding sentence windows (`size=2, overlap=0` baseline, where $\text{step} = \text{size} - \text{overlap}$) and score with `TfidfRetriever` (`ngram_range=(1, 2)`) using cosine similarity:
   $$
   \mathrm{sim}(\mathbf{q}, \mathbf{d}_i) = \frac{\mathbf{q} \cdot \mathbf{d}_i}{\|\mathbf{q}\|_2 \|\mathbf{d}_i\|_2}
   $$
   In plain English, this measures how closely a query vector and a document chunk point in the same direction (from $0$ to $1$), ignoring raw length. Evaluate with **$\text{Hit}@k$** ($1$ iff *all* gold facts appear across the top-$k$ chunks) and **Mean Reciprocal Rank ($\mathrm{MRR}$)**, averaging $\mathrm{RR} = 1/r$ where $r$ is the rank of the first chunk containing any gold fact. Notice why **$\text{Hit}@3$** is fairer than **$\text{Hit}@1$** when showing $k=3$ chunks to an LLM: two-year comparison queries *structurally* score $\text{Hit}@1 = 0$ because the facts live in two separate chunks.
2. **Error diagnosis before fixing:** Inspecting baseline `hit@1 == False` failures on `dev` reveals two classic culprits: **wrong-year confusion** (nearly identical FY24/FY25 wording, plus token `FY25` failing to match header `FY2024-25`) and **vocabulary mismatch** (staff typing *"bad loans"* or *"capital buffer"* instead of *"Gross NPA"* or *"CRAR"*).
3. **Systematic ablation (`dev` → locked `test`):** Test each fix separately and combined: indexing **title headers** and explicit **`fy_label`**, adding a **year filter** (always keeping `year == 0` policies), **glossary query expansion**, and swapping TF-IDF for **BM25** ($k_1 = 1.5$ for term-frequency saturation so boilerplate repetition doesn't drown out short numeric disclosures, $b = 0.75$ to penalize bloated chunks, and smooth IDF boosting rare statutory terms like `crar`). Only lock your configuration on `dev` *before* touching `test`—any `dev`–`test` drop exposes how brittle hand-written glossaries are on unseen paraphrases.
4. **End-to-end three-way comparison:** Wrap the search function in `build_prompt`, `answer(..., k=3, threshold=0.0)`, and `grade`, comparing **(a) Final RAG**, **(b) Naive RAG**, and **(c) `stub_llm_no_context`**. This exposes why fluent ungrounded priors threaten compliance and where a real LLM would beat `stub_llm`'s rigid two-sentence comparison heuristic.
5. **Abstention via score thresholding:** Sweep retrieval cutoffs ($0.05$ to $0.35$, step $0.05$) on `dev`, trading off *false abstentions* (refusing an answerable query) against *true abstentions* (refusing an unanswerable one). Because hallucinating on an unanswerable question carries higher regulatory cost than politely declining, you pick the threshold asymmetrically on `dev`—then check `test` for unanswerables that still sneak through. That exposes a core limitation: **lexical score thresholds break** when an out-of-scope query (like an `FY26` forecast) shares heavy domain words (*"NPA"*, *"branches"*). Real fixes require **Natural Language Inference (NLI)** entailment checks, explicit out-of-range year guards, or human escalation.
6. **AI Use Policy audit & NIST mapping:** Check the final thresholded pipeline against Kaveri's three *Staff Assistant* rules—**(1) approved corpus only**, **(2) document-and-section citation on every non-refused answer**, and **(3) refuse when evidence is missing**—and map risks (unanswerable bypass, wrong-year retrieval, vocabulary drift, indirect prompt injection, missing logs/escalation) to **Govern, Map, Measure, Manage**.
7. **Executive memo & stretch reflection:** Write a $150\text{–}250$ word jargon-free memo to the Head of Compliance covering reliability, abstention sufficiency, pre-pilot NIST controls, and honest limitations (tiny sample of $32$ questions / ~$13$ answerable `dev` queries, synthetic author bias, and `stub_llm`'s inability to test real synthesis or prompt injection). Swapping in a real LLM via `call_model(prompt)` preserves the pipeline architecture, but immediately introduces non-determinism, pre-training leakage, and **indirect prompt injection**—meaning scaling from ~$13$ `dev` queries to $13{,}000$ staff queries demands active red-teaming, drift monitoring, RBAC verification, and citation-faithfulness audits, not just paper checklists.

*(Where this leads next: Week 12 zooms out from one firm's assistant to the broader regulatory ecosystem—**RegTech**, **AML/KYC**, **open banking**, and **Bank 4.0**.)*

---

# Exam Cheat Sheet: Key Points to Write

## Key Terms & Plain-English Meanings

| Term / Acronym | Plain-English Meaning |
| :--- | :--- |
| **LLM** | Text-focused generative AI predicting the next token from massive corpora |
| **Attention Mechanism** | Connects every token to all others simultaneously, fixing RNN bottlenecks |
| **Hallucination** | Fluent, confident, fabricated output (cutoff gaps, next-token sampling, context blending) |
| **PII / MNPI** | Personally Identifiable Information / Material Non-Public Information (insider-trading sensitive) |
| **RAG** | Retrieves trusted chunks at query time and injects them into the prompt for grounded, cited answers |
| **Forward Guidance** | Management's official outlook on future revenue, margins, or growth |
| **DTI Ratio** | Monthly recurring debt ÷ gross monthly income (key underwriting check) |
| **Prompt Injection / Jailbreak** | Direct or hidden instructions overriding system rules to hijack behavior or leak data |
| **MRM / Model Drift** | Model Risk Management / staleness as economic regimes, policies, or regulations shift |
| **Data Residency** | Legal rules requiring financial data to stay stored/processed inside national borders (e.g., RBI) |
| **NBFC / Gross NPA / CRAR** | Non-deposit-taking lender / loans > $90$ days overdue ÷ gross advances / capital ÷ risk-weighted assets |
| **$\text{Hit}@k$ / MRR / BM25** | All gold facts in top-$k$ / avg $1/\text{first-hit rank}$ / lexical scorer with TF saturation & length normalization |
| **NLI** | Natural Language Inference check verifying whether retrieved text logically entails an answer |

## If Asked in the Exam

1. **Why can't banks deploy a standalone LLM for regulated tasks?**
   Hit next-token prediction vs. factual truth, imprecise arithmetic, the three hallucination causes (sampling, cutoff dates like GPT-4's March 2023, context blending), plus privacy/MNPI/PII leakage and licensing/suitability breaches. Contrast with deterministic code for math and on-premises smaller models for sensitive data.
2. **How do RAG and Prompt Engineering work together to make a safe assistant?**
   RAG supplies grounded, current, auditable evidence (cite the 4 steps + chunking trade-off with footnotes/exceptions). Prompt engineering shapes behavior without changing weights (specificity, JSON/schema, few-shot, abstention + low temperature for reproducibility). Use the **Meridian Bank complaint assistant** as your concrete example.
3. **How should a bank govern GenAI risks and triage use cases?**
   Name the 3 GenAI-specific risks (hallucination liability, routine/RBAC/agent data leakage, direct & indirect prompt injection). Pair layered safeguards (enterprise tiers, DLP, RBAC least privilege, training) with the **4 NIST AI RMF functions** (`Govern`, `Map`, `Measure`, `Manage`), 4 forensic audit logs, vendor data-residency checks, **proportionate HITL oversight**, and the **3-question appropriateness test**.
4. **Why do RAG systems still fail—and how did the Kaveri lab diagnose and audit them?**
   Walk through the diagnostic loop: wrong-year confusion (`FY25` vs. `FY2024-25`) and vocabulary mismatch (*"bad loans"* vs. *Gross NPA*), ablation fixes (headers + `fy_label`, year filter keeping `year == 0`, glossary, BM25 vs. TF-IDF), strict `dev`/`test` hygiene, asymmetric score thresholding, and **why lexical thresholds fail on domain-heavy out-of-scope queries** (calling for NLI, year guards, and human escalation).
5. **Contrast predictive models vs. LLMs across front, middle, and back office.**
   Use the comparison table (inputs, outputs, objective, tasks) and anchor examples: portfolio reviews & earnings summaries (front), regulatory filings & compliance (middle), routine customer service (back). Emphasize that loans and investment advice stay with validated scorecards and licensed humans.

## Common Traps to Avoid

- **Assuming "long prompt = good prompt":** Effectiveness comes from explicit criteria, constraints, grounding, and schemas—not word count.
- **Treating RAG as a magic silver bullet:** Stale versions, bad chunking (cutting off footnotes/exceptions), high-overlap unanswerables, permission leaks, and indirect prompt injection can *all* still break a RAG system.
- **Confusing $\text{Hit}@1$ failure with total retrieval failure on comparisons:** Two-year comparison questions require facts from two distinct chunks, so $\text{Hit}@1$ is structurally $0$—report $\text{Hit}@3$ alongside $\text{Hit}@1$ and $\mathrm{MRR}$.
- **Tuning thresholds or glossaries on `test`:** Always lock chunking, retrieval, glossary, and abstention thresholds on `dev` first, and treat `dev`–`test` drops as real generalization warnings.
