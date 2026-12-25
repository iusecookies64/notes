> [!info] Beginner-Friendly Lean Notes
> **What This Week Answers:** How do Generative AI and Large Language Models (LLMs) actually work under the hood, why do they confidently make up financial facts, and how do banks make them accurate, private, and safe enough for regulated work using RAG, Prompt Engineering, and governance?
> **Read Time:** ~10 min | **Full Detailed Notes:** [Open Original Note](<../../Trimester 4/AI ML Applications In Finance/Week 11 - Generative AI, LLMs, RAG, and Responsible Governance in Finance.md>)
> *(Currency key: **₹** = Indian Rupees; 1 lakh = 100,000; 1 crore = 100 lakh = 10 million.)*

# The Big Picture: From Predicting Labels to Drafting Trusted Prose

Week 10 *extracted* labels (sentiment, companies, topics) from text. **Week 11 moves to Generative AI & LLMs** that *write* summaries, client emails, compliance drafts, and code across all three parts of a bank:
- **Front office** (client-facing & revenue-generating: relationship managers, research analysts, advisors),
- **Middle office** (risk management, legal, compliance), and
- **Back office** (operations, settlement, accounting, customer support).

The catch? LLMs optimize for **sounding fluent**, NOT for **truth or exact math**. Week 11 builds a safe financial LLM stack: understand the engine and its flaws (`11.1`) → ground it in verified files with **RAG** and constrain it with **Prompt Engineering** (`11.2`) → wrap it in **Responsible Governance & NIST AI RMF** (`11.3`) → build and audit a real Indian NBFC assistant (`11.4`).

---

# 11.1 Generative AI, LLMs, and the Transformer Architecture

**Generative AI** creates new content (text, images, audio, code, synthetic data) from prompts, rather than outputting a fixed score or class like a credit scorecard or fraud model. A **Large Language Model (LLM)** (like ChatGPT, Claude, or Gemini) is the *text-focused* branch of Generative AI—trained to **predict the next token** across trillions of words.

| Dimension | Predictive Models (Scorecard, Fraud, GARCH) | Generative AI / LLMs |
| :--- | :--- | :--- |
| **Input** | Structured numbers (ratios, transaction logs) | Natural-language prompts, documents, code |
| **Output** | Fixed label or number (default odds, volatility) | Original prose, summaries, structured JSON, code |
| **Core Objective** | Classification / regression on fixed target | Next-token prediction (open-ended generation) |
| **Bank Uses** | Credit scoring, fraud blocks, risk sizing | Earnings summaries, compliance drafts, client Q&A, code |

**Three forces drove the LLM boom:** (1) the **Transformer** architecture, (2) massive **GPU compute**, and (3) **huge text datasets**. Immediate finance wins span **Relationship Managers (RMs)** prepping **portfolio** (stocks/bonds/funds/cash) reviews, **compliance officers** drafting statutory **regulatory filings** (RBI/SEBI/SEC), **research analysts** condensing **earnings calls**, and **back-office agents** answering routine fee/branch queries.

## How Transformers Beat Earlier Sequential Models

Older **RNNs** read text **one word at a time** through a fixed-size memory state, creating two walls: **(1) slow training** (no parallel GPU speed-up) and **(2) fading long-range memory** (forgetting a key clause on page $2$ of a loan contract by page $40$).

The **Transformer** (*"Attention Is All You Need"*, 2017) solved both with the **Attention Mechanism**: every word looks at **all other words in the window simultaneously**, assigning importance weights regardless of distance!
- *Example:* In *"The bank raised interest rates because inflation increased,"* self-attention directly links *"bank"* to *"interest rates"* and *"inflation"* in one parallel step—instantly knowing it means a financial institution, not a riverbank!

**Scaling laws & why smaller models matter to banks:** Historically, bigger models ($7\text{B} \to 70\text{B}$ parameters) + more data reliably boosted skill. Today, research favors **smaller, efficient models**—a huge win for banks holding **PII** (*Personally Identifiable Information*: account numbers, tax IDs, incomes), **MNPI** (*Material Non-Public Information*: secret M&A deals or unpublished earnings covered by insider-trading laws), and proprietary lending rules, because smaller models can run **privately on internal servers** instead of external cloud APIs!

## Two Structural Weaknesses of LLMs in Finance

Putting an unguarded LLM near a bank's **balance sheet** (statement of **assets** owned like loans, **liabilities** owed like deposits/debt, and loss-absorbing **equity**) is dangerous because of two built-in flaws:
1. **Imprecise Math:** LLMs predict digit tokens by pattern-matching, not real calculation—so they mess up multi-step compounding or financial ratios. *Rule:* Always offload math to deterministic code/calculators!
2. **Hallucination:** Confidently stating false, fabricated facts in polished prose (invented legal cases, dead URLs, fake software functions, or **self-contradictions**). *(Word check: **"liability"** = weakness in daily speech, money owed on a balance sheet, OR legal responsibility for fines/restitution in financial law!)*

**Why hallucinations happen:** (1) Next-token guessing optimizes plausibility, not database truth; (2) **Knowledge cutoff dates** freeze training knowledge (e.g., GPT-4 released March 2023 knows nothing after its cutoff or inside private company files, yet guesses instead of saying "I don't know"); and (3) **Context blending** accidentally mixes one company's debt ratio with a competitor's.

---

# 11.2 RAG and Prompt Engineering (Grounding & Controlling LLMs)

A standalone LLM cannot know a client's private **exposure** (money or % of portfolio at risk in one sector—e.g., ₹$22$ lakh of a ₹$1$ crore portfolio = $22\%$ healthcare exposure) or your bank's latest credit policy. We fix this with **RAG** + **Prompt Engineering**.

## Retrieval-Augmented Generation (RAG)

**RAG** looks up relevant passages from a **trusted internal knowledge base** at question time and pastes them into the prompt so the LLM answers from verified evidence instead of memory.

```mermaid
flowchart LR
    A["1. Index & Chunk Trusted Docs"] --> B["2. Retrieve Top-k Relevant Chunks"]
    B --> C["3. Augment Prompt (Rules + Chunks + Query)"]
    C --> D["4. Grounded Answer + Citations"]
```

**Three reasons finance requires RAG:**
1. **Private/confidential knowledge:** Uses internal **credit policies** (eligibility/collateral caps), **compliance manuals**, and live holdings without baking secrets into public weights.
2. **Up-to-date facts:** Reads today's prices, latest quarterly filings, and live holdings past training cutoffs.
3. **Auditability:** Returns exact source citations for regulators (extending Week 6 **interpretability** to GenAI).

*(Wealth Management Example: Asked "What is my healthcare exposure and our firm's view?", a standalone LLM guesses or refuses; a RAG system pulls (1) live client holdings + (2) latest internal analyst healthcare notes to give an accurate, cited answer!)*

**The Chunking Granularity Trade-Off:** Just like Week 10 sentiment granularity, chunk size matters deeply because a financial **footnote** (legally binding accounting note) or **exception clause** can flip the rule right above it!

| Chunk Size | Benefit | Danger / Failure Mode |
| :--- | :--- | :--- |
| **Too Large** | Keeps wide context intact | Dilutes search scores with unrelated noise; distracts the LLM |
| **Too Small** | Tightly matches short phrases | Chops off fiscal year, footnotes, or exception clauses → wrong answer! |

## Prompt Engineering (Design Rules, Not Weight Changes)

**Prompt engineering** crafts clear instructions, boundaries, examples, and output formats—without touching model weights. Four core techniques:
1. **Specificity & rich context:** Give exact evaluation criteria—e.g., check **DTI** (*Debt-to-Income ratio* = monthly debt $\div$ gross monthly income, e.g., ₹$40\text{k}/₹100\text{k} = 40\%$) + credit history against supplied policy for a **human underwriter**.
2. **Structured output formats:** Require exact bullet counts or **JSON** keys so bank software can parse answers cleanly.
3. **Few-shot prompting:** Include $2\text{–}3$ labeled input-output examples to teach company-specific complaint categories.
4. **Explicit abstention & low temperature:** Tell the model *"say 'I don't know' if not in the text,"* and **lower sampling temperature** so answers stay deterministic and **reproducible** for audits.

> [!warning] Long Prompt $\neq$ Specific Prompt!
> Wordy prompts without clear criteria, boundaries, or output schemas still produce rambling answers. Validate prompts iteratively on a realistic + tricky test suite—never sign off after 1–2 casual tries!

**Two Exam-Ready Prompt Rewrites:**
- *Earnings Summary:* Don't write *"Summarise these 4 quarterly PDFs."* Write: *"Summarise these 4 quarterly earnings documents in **exactly 5 bullet points**, comparing quarter-wise earnings and sales growth and highlighting where the company beat or missed."* (Or for one transcript: *"3 bullets focusing specifically on changes to **forward guidance**"*—management's official future forecast.)
- *Meridian Bank Complaint Assistant (RAG + Prompt Clinic):* Never write *"Read this complaint and tell the customer what to do."* Instead, specify: **(1) Role & strict grounding** (*"using ONLY the policy excerpts below, max 120 words"*), **(2) Steps** (acknowledge → state policy → next step), **(3) Hard guardrails** (*"do NOT promise refunds/compensation"* [avoids binding payout liability], *"do NOT give financial advice"* [avoids breaking licensed **suitability** laws]), **(4) Escalation** (if uncovered, tell customer a human will follow up & set `escalate: true`), and **(5) JSON schema** (`reply`, `policy_section_used`, `escalate`).

---

# 11.3 Responsible Governance, Risks & Use-Case Triage

Traditional **Model Risk Management (MRM)** (independent checks, documentation, monitoring for **model drift** when rates/rules shift) still applies—plus **three GenAI-specific risks**:

1. **Hallucination Liability:** Letting an unsupervised chatbot advise a **retail customer** (protected individual saver) on buying a **mutual fund** breaks licensing, **fiduciary duty** (legal duty to act in the client's best interest), and **suitability** laws (e.g., SEBI Investment Advisers rules)—a direct **regulatory breach**.
2. **Data Leakage (Mostly Internal!):** Staff pasting **PII**, **MNPI**, passwords, or secret **underwriting thresholds** into public chatbots; internal **RAG permission leaks** (showing HR/M&A files to junior staff); or **over-privileged AI agents** with wide drive/email access.
3. **Prompt Injection & Jailbreaks:** Hiding trick instructions—either directly in user chat or **indirectly** inside an incoming email/document the AI summarizes—to override safety rules (**jailbreak**) or secretly forward confidential emails!

**Four layered safeguards:** **(1) Enterprise/paid API tiers** (contractually opt out of training, encryption, logs), **(2) Browser/endpoint DLP** (*Data Loss Prevention* blocking PII/secrets from leaving), **(3) Strict least-privilege RBAC** (RAG/agents inherit the user's exact role permissions), and **(4) Acceptable Use Policies + staff training**.

> [!note] Proportionate Human Oversight & Legal Accountability
> Human review must scale with **stakes**—automate harmless FAQs, require human sign-off on credit, legal, complaints, and advice. *"The AI suggested it"* is **never** a legal defense before regulators or courts!

**Four mandatory audit records:** (1) Model name & version, (2) Connected knowledge sources & versions, (3) Prompt templates & change log, and (4) Full input + retrieved chunk + output logs.

**Third-party vendor due diligence (like Week 2 cloud risk):** Check data storage/retention, zero training on your prompts, **data residency** (laws like RBI localization keeping data inside national borders), encryption, and shared responsibility. *(Residual risk example: Even WITH RAG on loan policies, stale chunks or out-of-scope queries can still trigger a bad term or fake approval promise—fix with confidence-threshold abstention, active-version filtering, corpus segregation, and human review!)*

## The NIST AI Risk Management Framework (AI RMF)

| Function | Plain-English Goal | Concrete Financial GenAI Action |
| :--- | :--- | :--- |
| **Govern** | Set rules, roles & accountability | Approved tool tiers, acceptable-use policy, vendor checks, human ownership |
| **Map** | Catalog uses & failure modes | Inventory GenAI tools, rank stakes, map hallucination/leakage/wrong-year risks |
| **Measure** | Test & monitor with real metrics | Track $\text{Hit}@k$, MRR, grounded accuracy, refusal rate, prompt-injection tests |
| **Manage** | Fix & block risks in production | Confidence thresholds, RBAC, DLP, HITL escalation gates, versioned logs |

## Triaging Five Use Cases at Meridian Bank (and the 3-Question Gate)

Before building *any* GenAI tool, ask **3 questions**: **(1)** Does it truly need text generation (or is a simple rule/scorecard better)? **(2)** Can we ground it reliably with RAG? **(3)** Can we embed proportionate human review?

| Candidate Task | Who Sees It | If It Fails | Verdict & Guardrails |
| :--- | :--- | :--- | :--- |
| 1. *"What are branch timings?"* | Customer | Minor annoyance | **Automate** via RAG on verified directory + logging |
| 2. Earnings-call summary | Analyst | Bad investment thesis | **Assist** via RAG + structured prompt + **analyst citation check** |
| 3. *"Should I buy ICICI Bluechip?"* | Customer | **Regulatory breach** (unlicensed advice) | **Forbid!** Escalate to a **licensed human advisor** |
| 4. Draft routine data pipeline | Engineer | Buggy code | **Assist** + mandatory **human code review & automated tests** |
| 5. Approve/decline a loan | Customer | Unfair/illegal credit denial | **Never delegate!** Keep validated scorecards + human authority |

*(Good vs. Bad Habits: Never paste PII into public bots; version every prompt; verify citations before acting; disclose limits honestly; never blame the AI!)*

---

# 11.4 Kaveri Finance Limited Lab: Building & Auditing a Grounded Assistant

In `Week11_ELC_Starter.ipynb`, you build a zero-API grounded Q&A pilot for **Kaveri Finance Limited**, an Indian **NBFC** (*Non-Banking Finance Company*—an RBI-regulated lender that gives loans funded by bonds/wholesale debt without taking checking deposits). Staff ask about FY24/FY25 **annual reports** (Indian fiscal year = April 1 to March 31, so `FY25` ends March 31, 2025; undated policies get `year = 0` so year filters never drop them!) and policies (`documents.csv` = 25 sections, `questions.csv` = 32 questions [6 unanswerable] split into `dev` for tuning and locked `test`, `glossary.csv` = staff-to-formal terms).

*(NBFC key terms: **Advances** = loans given; **NPA** [Non-Performing Asset] = loans $>90$ days overdue; **Gross NPA** = defaulted loans $\div$ gross advances before subtracting **provisions** [loss reserves]; **CRAR** [Capital Adequacy Ratio] = safety capital $\div$ risk-weighted assets [RBI NBFC minimum typically $15\%$].)*

- **Two deterministic stand-ins:** `stub_llm` (reads only supplied chunks and picks top keyword-overlapping sentence—or 2 sentences from 2 chunks for comparisons; eagerly answers even from weak chunks!) vs. `stub_llm_no_context` (returns fluent generic industry averages—looks confident, **always wrong** on Kaveri facts!).
- **Step 1–2 (Chunking, Baseline TF-IDF & Diagnosis):** `make_chunks(size=2, overlap=0)` + `TfidfRetriever` evaluated via **$\text{Hit}@k$** (all `gold_facts` inside top-$k$; note $\text{Hit}@1 = 0$ automatically on 2-year comparisons spanning 2 chunks, making $\text{Hit}@3$ fairer!) and **MRR** (mean of $1/\text{first matching rank}$). Inspecting `dev` misses reveals **2 root causes**:
  1. **Wrong-year confusion:** FY24 and FY25 reports use near-identical wording, and query token `FY25` doesn't lexically match header `FY2024-25`!
  2. **Vocabulary mismatch:** Staff ask about *"bad loans"* or *"capital buffer"*, while reports say *"Gross NPA"* or *"CRAR"*.
- **Step 3 (Ablation on `dev`, Locked Reporting on `test`):** Test adding document/year headers (`FY25`), **year filter** (keeping `year == 0` policies!), **glossary expansion**, and **BM25** (improves over TF-IDF via term-frequency saturation $k_1=1.5$ and length penalty $b=0.75$ so repetitive long chunks don't beat concise numbers). Lock choices on `dev` *before* touching `test`—any `dev`→`test` drop exposes limits of hand-written glossaries on unseen wording!
- **Step 4–5 (Grounded Answering & Score Thresholding):** Compare Final RAG vs. Naive RAG vs. ungrounded `stub_llm_no_context`. Sweep retrieval score thresholds on `dev` ($0.05\text{–}0.35$) to refuse unanswerables—remember the **asymmetric cost** (fabricating a fake answer hurts compliance far more than politely refusing an answerable question!).

> [!warning] Why Score Thresholds Alone Aren't Enough!
> An unanswerable question like *"What is Kaveri's FY26 forecast for Gross NPA?"* shares heavy report words (`Gross NPA`, `Kaveri`) and gets a **high lexical similarity score** even though `FY26` doesn't exist! Catching it needs **NLI** (*Natural Language Inference* — checking if the text logically entails the answer), explicit out-of-range year guards, or human escalation.

- **Step 6–7 (Policy Audit, NIST Mapping & Real-LLM Stretch):** Audit against Kaveri's 3 *Staff Assistant* rules: (1) approved-corpus only ($100\%$ by design), (2) citation on every non-refused answer, (3) refusal rate on unanswerable `test` queries. Map $\ge 4$ risks to NIST AI RMF and warn the Head of Compliance of tiny sample size ($32$ questions) and `stub_llm` limits. Swapping in a real LLM adds smooth multi-passage synthesis—but introduces randomness, pre-training leakage, and **indirect prompt injection**, requiring **actively tested** controls (red-teaming, RBAC tests, citation audits) rather than paper rules!

---

# Quick Exam Cheat Sheet

## Plain-English Word List

| Term | Simple Meaning |
| :--- | :--- |
| **Front / Middle / Back Office** | Client/sales & research / risk, legal & compliance / operations, settlement & customer service. |
| **Transformer & Attention** | Architecture letting every token look at all other tokens simultaneously—solving RNN slowness and long-document memory loss. |
| **Hallucination** | Fluent, confident fabrication caused by next-token guessing, knowledge cutoffs, or context blending. |
| **PII / MNPI** | Personal customer identifiers (account/tax IDs) / secret market-moving corporate info (insider-trading laws). |
| **RAG (Retrieval-Augmented Generation)** | Fetching verified internal passages at query time and injecting them into the prompt for cited, up-to-date answers. |
| **Chunking Trade-Off** | Too big = noisy retrieval; too small = cuts off footnotes, fiscal years, or exception clauses. |
| **Prompt Engineering / Temperature** | Designing explicit rules, JSON schemas, few-shot examples, and abstention; lower temperature = repeatable audit outputs. |
| **Prompt Injection / Jailbreak** | Hidden trick instructions (direct or inside emails/docs) hijacking an AI to break rules or leak data. |
| **Fiduciary Duty / Suitability** | Legal obligation to act in the client's best interest and match investments to their risk profile. |
| **DLP / RBAC / Data Residency** | Endpoint leak-blocking software / role-based least-privilege permissions / keeping data inside national borders (e.g., RBI). |
| **NIST AI RMF** | 4-part AI risk framework: **Govern** (rules), **Map** (risks), **Measure** (metrics), **Manage** (controls). |
| **NBFC / Advances / Gross NPA / CRAR** | Non-bank lender / loans given / % loans $>90$ days overdue (pre-provisions) / safety capital vs. risk-weighted assets. |
| **BM25 / Hit@k / MRR / NLI** | Length- & repetition-aware search ranker / all gold facts in top-$k$ / avg $1/\text{first hit rank}$ / logical entailment check. |

## How to Answer Typical Subjective Exam Questions

1. **"Why do LLMs hallucinate and make math mistakes, and why can't banks use them unguarded?"** — LLMs predict probable next tokens rather than checking facts or running deterministic arithmetic. Hallucinations arise from **next-token sampling**, **training cutoff dates**, and **context blending**; arithmetic fails because digits are guessed by pattern. In finance, confident fabrications cause unlicensed-advice **regulatory breaches**, wrong balance-sheet figures, and legal liability.
2. **"Explain how RAG and Prompt Engineering work together—and what can still go wrong."** — **RAG** fetches verified, up-to-date internal chunks (policies, live holdings) with citations; **Prompt Engineering** enforces rules, refusal/escalation (`"I don't know"`), prohibited actions (no refunds/advice), low temperature, and JSON schemas (Meridian Bank complaint clinic). **Residual risks:** bad chunking (chopping footnotes), stale/wrong-year docs, vocabulary mismatch, and high-overlap unanswerable queries bypassing score thresholds (need NLI/year guards/RBAC).
3. **"Compare the three GenAI-specific risks in finance and list layered defenses."** — **(1) Hallucination liability** (unlicensed retail advice violating fiduciary/suitability rules), **(2) Data leakage** (staff pasting PII/MNPI into public bots, RAG permission leaks, over-privileged agents), and **(3) Prompt injection/jailbreaks** (e.g., hidden instructions inside an email). Defend with **enterprise zero-training APIs / on-prem small models**, **DLP**, **RBAC least privilege**, **versioned logs**, and **acceptable-use training**.
4. **"How should a bank triage GenAI use cases and apply the NIST AI RMF?"** — Apply the **3-question gate** (needs generation? RAG-groundable? proportionate human review?) and scale oversight to stakes: automate branch timings; assist analysts/engineers with mandatory citation/code review; **never** automate licensed fund advice or final loan approvals (**Meridian Bank** 5-case triage). Map controls across **Govern, Map, Measure, Manage**.
5. **"In the Kaveri Finance RAG lab, what broke baseline retrieval and why isn't a score threshold enough for unanswerables?"** — Baseline TF-IDF failed on **(1) wrong-year confusion** (`FY25` didn't match `FY2024-25`) and **(2) vocabulary mismatch** (*"bad loans"* vs. *"Gross NPA"*). Fixes: year headers, year filter keeping `year == 0` policies, glossary expansion, and BM25—tuned strictly on `dev`. Score thresholds fail when out-of-scope queries (e.g., `FY26` forecasts) reuse report vocabulary and score high—requiring **NLI entailment checks**, year bounds, and human escalation.
