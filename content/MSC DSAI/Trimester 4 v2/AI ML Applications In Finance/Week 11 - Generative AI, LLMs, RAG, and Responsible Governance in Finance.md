Week 10 extracted structured predictive signals—sentiment polarity, linked entities, and latent topics—from unstructured financial prose. Week 11 crosses into **generative** Large Language Models (LLMs) that read, synthesize, and draft natural language directly across front-, middle-, and back-office financial workflows.

Because next-token generation optimizes linguistic plausibility rather than factual or arithmetic truth, deploying LLMs in regulated finance creates severe risks around fabricated figures, data confidentiality, and auditability. This module builds an engineering and governance framework across four stages:
1. **Section 11.1** contrasts generative LLMs with predictive models, outlines the transformer attention architecture and scaling trade-offs, and traces why hallucination and arithmetic imprecision arise structurally.
2. **Section 11.2** grounds LLMs in verifiable institutional sources via **Retrieval-Augmented Generation (RAG)** and controls reasoning and output schemas via **Prompt Engineering**.
3. **Section 11.3** addresses generative-AI-specific risks—hallucination liability, data leakage, and prompt injection—within proportionate human oversight, the **NIST AI RMF**, vendor due diligence, and use-case triage.
4. **Section 11.4** builds, diagnoses, thresholds, and audits an end-to-end grounded Q&A pipeline for an Indian non-banking finance company (`Kaveri Finance Limited`).

# 11.1 Generative AI, Large Language Models, and the Transformer Architecture

Earlier course models (credit scorecards, fraud classifiers, ARIMA–GARCH volatility forecasters, and Week 10 NLP classifiers) map structured or unstructured inputs to fixed scalar predictions or predefined category labels. Financial institutions—organized across the **front office** (client-facing and revenue-generating desks: relationship managers, investment advisors, research analysts), **middle office** (risk management, legal, compliance), and **back office** (operations, settlement, accounting, customer service)—execute text-intensive workflows across all three tiers, motivating **generative** models that produce original prose, summaries, structured JSON, or code directly from natural-language prompts.

## Predictive Models vs. Generative AI

> [!abstract] Definition: Generative AI
> **Generative AI** comprises machine learning models that, given a natural-language prompt or multimodal input, generate new original content (text, images, audio, code, or synthetic test datasets) rather than predicting a fixed label or scalar value.

> [!abstract] Definition: Large Language Model (LLM)
> A **large language model (LLM)** is a text-specialized generative AI model trained on massive corpora to predict the next token in a sequence conditioned on preceding tokens.

*Generative AI* is the modality-spanning umbrella (including non-text generators for client charts or synthetic QA data), whereas *LLMs* specialize in sequential text generation (e.g., ChatGPT, Claude, Gemini).

| Dimension | Predictive Models (e.g., Credit Scorecard, Fraud Classifier) | Generative AI / Large Language Models |
| :--- | :--- | :--- |
| **Primary Input** | Structured tabular features (financial ratios, transaction logs) | Natural-language prompts, unstructured documents, code, or multimodal inputs |
| **Primary Output** | Known class label or scalar value (PD, forecasted volatility) | Original sequential content (prose, summaries, structured JSON, code, images, audio) |
| **Core Objective** | Classification or regression over a fixed target space | Next-token prediction (for LLMs) producing open-ended generation |
| **Typical Financial Tasks** | Credit scoring, fraud detection, volatility forecasting | Document summarization, client communication drafting, regulatory filing drafts, Q&A, code generation |

### How Next-Token Prediction Produces Sophisticated Behavior

Modern LLMs contain billions of parameters trained via next-token cross-entropy over trillions of tokens across books, financial text, codebases, and web corpora, forcing internal representations to encode syntax, domain jargon, and multi-step reasoning patterns. Three drivers enabled this capability:
1. **The Transformer Architecture:** Replaced serial recurrent processing with parallelizable sequence modelling.
2. **Massive Computing Power:** Large-scale GPU clusters made billion-parameter optimization tractable.
3. **Enormous Curated Text Data:** Vast book, news, technical, and code corpora provided sufficient training signal.

### Why Generative AI Matters Immediately for Financial Services

- **Wealth and Relationship Management (Front Office):** A **relationship manager (RM)** advises clients on their **portfolio** (basket of stocks, bonds, mutual funds, cash). LLMs synthesize portfolio activity and market developments ahead of client reviews.
- **Compliance and Regulatory Reporting (Middle Office):** **Compliance officers** enforce rules from regulators (**RBI**, **SEBI**, **SEC**) and draft **regulatory filings** (legally binding statutory disclosures). LLMs accelerate initial drafting and cross-referencing across policy circulars.
- **Investment Research Analysis (Front Office):** Equity and credit analysts evaluate stock valuations and debt repayment capacity; LLMs condense lengthy quarterly **earnings call** transcripts.
- **Customer Service Operations (Back Office):** Automating routine inquiries (fee schedules, card replacement, branch hours) frees human agents for complex or legally sensitive disputes.

## The Transformer Architecture

Modern LLMs build on the **transformer** (*"Attention Is All You Need"*, 2017), designed to overcome the structural bottlenecks of earlier sequential networks.

### Limitations of Earlier Sequential Architectures

Recurrent neural networks (RNNs) process text strictly one token at a time through a fixed-size hidden state, creating two bottlenecks in financial documents:
1. **Slow Training (No Parallelism):** Serial dependence across time steps prevents parallel evaluation across GPU cores.
2. **Weak Long-Range Dependencies:** Fixed-size hidden states degrade early context over long documents—losing a defining clause on page $2$ of a loan contract before reaching a related covenant or exception on page $40$.

### The Attention Mechanism

> [!abstract] Definition: Attention Mechanism
> The **attention mechanism** evaluates each token in a sequence against all other tokens in the context window simultaneously, assigning learned relative importance weights regardless of token separation distance.

> [!example] Example: Disambiguating Financial Context Through Attention
> Consider the sentence: *"The bank raised interest rates because inflation increased."* Explain conceptually how the transformer's attention mechanism resolves the meaning of the word *"bank"* compared to an earlier sequential architecture.

**Solution:**
In isolation, *"bank"* is polysemous (central/commercial financial institution vs. riverbank). When processing *"bank"*, transformer self-attention attends directly across all tokens in the sentence simultaneously and assigns high attention weight to *"interest rates"* (and *"inflation"*), forming a direct pairwise link across intervening words without relying on a fragile sequential hidden state to propagate information forward and backward. This resolves both polysemy and long-range dependencies cleanly. $\blacksquare$

### Parallelization, Hardware Alignment, and Scaling Laws

Because attention computes pairwise token interactions concurrently, transformer training maps directly onto parallel GPU matrix hardware, enabling rapid scaling.

> [!theorem] Empirical Scaling Law (and the Shift Toward Efficient Smaller Models)
> LLM performance historically improved predictably as parameter counts (e.g., $7\text{B} \to 70\text{B}$) and training datasets scaled jointly (**scaling laws**). More recent research increasingly prioritizes smaller, compute-efficient models achieving high capability per parameter.

> [!note] Why Smaller, Efficient Models Matter to Financial Institutions
> Banks hold sensitive **Personally Identifiable Information (PII)** (account numbers, tax IDs, income records), **Material Non-Public Information (MNPI)** (unannounced M&A or unpublished earnings subject to insider-trading laws), and proprietary underwriting rules. Smaller capable models deployable on internal on-premises infrastructure avoid transmitting sensitive data to external cloud APIs, strengthening **privacy**, **confidentiality**, and **regulatory compliance**.

## Core Technical Limitations of Transformers and LLMs

Deploying an unguarded LLM near customer decisions or a bank's **balance sheet** (the accounting statement of **assets** owned such as loans, **liabilities** owed such as deposits/debt, and loss-absorbing **equity**) risks capital and solvency due to two architectural limitations:

1. **Imprecise Numerical Reasoning:** Transformers predict digit tokens via pattern completion rather than executing deterministic arithmetic, causing errors in multi-step compounding, balance-sheet reconciliation, or footnote ratio derivations. Production financial pipelines therefore offload arithmetic to deterministic code or calculators.
2. **Hallucination:** Next-token probability optimization produces fluent falsehoods.

> [!abstract] Definition: Hallucination
> **Hallucination** occurs when a language model generates false, unverified, or fabricated information stated in fluent, authoritative prose.

*(Term disambiguation: **liability** denotes a drawback in everyday speech, money owed on a balance sheet, and legal responsibility for regulatory fines or client restitution in financial law.)* Hallucinations stem from three mechanisms:
- **Next-Token Prediction Mechanics:** Sampling statistically plausible continuations without verifying against a ground-truth database.
- **Knowledge Gaps and Cutoff Dates:** Training freezes knowledge at a cutoff date (e.g., GPT-4, released March 14, 2023, lacks subsequent filings, market events, or circulars); on missing or proprietary topics, models extrapolate plausible guesses instead of abstaining.
- **Context Blending (Context Binding):** Merging facts across distinct training entities (e.g., attributing one firm's debt ratio or guidance to a peer).

> [!warning] How Hallucinations Manifest in Real Workflows
> Hallucinations appear polished and plausible—including properly formatted dead URLs, invented academic papers or legal cases, nonexistent software APIs/functions, and **self-contradictions** within a single conversation.

Eliminating static-cutoff blindness and ungrounded fabrication requires pairing LLMs with **Retrieval-Augmented Generation (RAG)** and **Prompt Engineering**.

---

# 11.2 Retrieval-Augmented Generation (RAG) and Prompt Engineering

Standalone LLMs cannot answer questions about confidential internal policies or live portfolio **exposure** (in finance, the currency amount or portfolio fraction at risk to a sector, asset, or borrower—e.g., ₹$22$ lakh in healthcare stocks out of a ₹$1$ crore portfolio equals $22\%$ healthcare exposure). **RAG** grounds the model in verifiable external evidence at query time, while **Prompt Engineering** constrains reasoning, abstention, and output formatting.

## Retrieval-Augmented Generation (RAG)

> [!abstract] Definition: Retrieval-Augmented Generation (RAG)
> **Retrieval-Augmented Generation (RAG)** retrieves relevant passages from an external trusted knowledge base at query time and injects them into the LLM prompt so answers are grounded in supplied evidence rather than static pre-training weights.

### How a RAG System Works Step by Step

1. **Knowledge Base Preparation (Indexing & Chunking):** Segment trusted sources (policies, filings, analyst notes, portfolio data) into searchable **chunks** and index them.
2. **Query-Time Retrieval:** Search the index to retrieve the top-$k$ chunks relevant to the user's query.
3. **Prompt Augmentation:** Insert retrieved chunks into the prompt alongside grounding instructions and the user query.
4. **Grounded Generation:** The LLM synthesizes an answer anchored strictly in the supplied passages.

### Why RAG Is Essential for Financial Services

- **Proprietary and Confidential Knowledge:** Brings internal **credit policies** (borrower eligibility, collateral, lending caps), **compliance manuals**, and live client data to inference without exposing secrets in public model weights.
- **Currency and Timeliness:** Incorporates live market prices, recent **quarterly filings**, **annual reports**, and current holdings beyond fixed training cutoffs.
- **Auditability and Verifiability:** Preserves verbatim passage citations for regulatory inspection, extending Module 6 **interpretability** to generative outputs.

> [!example] Example: RAG in Wealth Management — Client Portfolio Sector Exposure
> A wealth management firm wants an assistant to help relationship managers answer: *"What is my portfolio's current exposure to the healthcare sector, and what is our firm's latest view on it?"* Compare a standalone general-purpose LLM against a RAG-enabled system.

**Solution:**
- **Without RAG:** The standalone LLM lacks access to the client's confidential live holdings and internal analyst research ("house view"), causing either refusal or fabricated exposure percentages and generic commentary.
- **With RAG:** At query time, the system retrieves (1) the client's current portfolio holdings from internal account records and (2) recent internal analyst notes on healthcare, injecting both into the prompt so the LLM generates an accurate, client-specific, source-grounded response. $\blacksquare$

### The Chunking Granularity Trade-Off and Retrieval Quality

Because retrieval operates over chunks rather than whole hundred-page documents, chunk sizing imposes a trade-off analogous to sentence- vs. document-level sentiment granularity (Module 10). In financial filings, a **footnote** (legally binding accounting disclosure detailing debt covenants, off-balance-sheet items, or assumptions) or policy **exception clause** can invert a headline rule immediately above it.

| Chunk Size Choice | Benefit | Risk / Failure Mode |
| :--- | :--- | :--- |
| **Too Large** | Preserves broad surrounding narrative | Dilutes retrieval relevance scores with unrelated text and distracts the LLM |
| **Too Small** | Matches narrow phrases tightly | Strips vital qualifiers (fiscal year, footnote, exception clause, entity subject), causing misinterpretation |

Optimal chunk size and overlap must be validated empirically on representative domain queries.

## Prompt Engineering

> [!abstract] Definition: Prompt Engineering
> **Prompt engineering** is the systematic design and iterative refinement of instructions, context, constraints, and examples provided to an LLM to produce accurate, consistent, and schema-compliant outputs.

Prompt engineering does not alter model weights; it eliminates task ambiguity and constrains generation toward operational criteria.

### Core Prompt Engineering Techniques

1. **Specificity, Explicit Criteria, and Rich Context:** Specify exact evaluation dimensions (e.g., instructing an underwriting assistant to evaluate an applicant's **debt-to-income (DTI) ratio**—recurring monthly debt divided by gross monthly income, e.g., ₹$40{,}000/$₹$1{,}00{,}000 = 40\%$—alongside credit history and supplied lending policy for a **human underwriter**).
2. **Structured Output Formatting:** Enforce deterministic schemas (numbered bullets, JSON with fixed keys) for downstream software parsing.
3. **Few-Shot Prompting:** Include $2\text{–}3$ labeled input-output examples inline to enforce firm-specific taxonomies (e.g., complaint dispute categories under regulatory turnaround rules).
4. **Explicit Uncertainty Allowance and Temperature Control:** Instruct the model to abstain (*"respond 'I don't know' or 'not specified in the text'"*) when evidence is absent, and **lower sampling temperature** to make outputs deterministic and satisfy regulatory **reproducibility** across audits.

> [!warning] Common Prompting Pitfall: Long Does Not Mean Specific
> Verbose prompts lacking explicit criteria, boundaries, or output schemas still yield unfocused outputs; effectiveness depends on precision and constraints, not length.

> [!example] Example: Specificity and Criteria in Quarterly Earnings Summarisation
> An equity analyst uploads four quarterly earnings PDFs and initially writes: *"Summarise these documents."* Diagnose why this prompt falls short and rewrite it (alongside an analogous targeted prompt for a single earnings-call transcript).

**Solution:**
*"Summarise these documents"* invites an unfocused blend across all four PDFs without tracking sequential trends. Rewrite with explicit length and analytical criteria: *"Summarise these four quarterly earnings documents in exactly five bullet points. Compare earnings growth and sales growth quarter-wise, and highlight the specific areas where the company performed well and where it underperformed in each quarter."* Analogously, for a single transcript: *"Summarise this earnings call transcript in exactly three bullet points, focusing specifically on any changes to forward guidance."* (In capital markets, **forward guidance** is management's official projection of future revenue, margins, or growth, which frequently moves share prices more than realized quarterly results.) $\blacksquare$

### Combining RAG and Prompt Engineering in Production

**RAG** supplies verified ground truth (holdings, policy clauses, market notes), while **prompt engineering** enforces interpretation rules, compliance disclaimers, length limits, escalation triggers, and output schemas.

> [!example] Example: Prompt Clinic — Engineering a Safe Customer Complaint Assistant for Meridian Bank
> **Meridian Bank** is building an assistant to draft customer complaint replies. A junior engineer writes: *"Read this complaint and tell the customer what to do."* Diagnose what is missing and re-engineer it into a safe, policy-grounded, machine-readable prompt.

**Solution:**
**Diagnosis:** The draft lacks (1) role and task scope, (2) grounded policy context, (3) behavioral guardrails against unauthorized refunds, regulated advice, or hallucination plus an escalation path, and (4) a structured output schema.

**Re-engineered Prompt:**
> *"You are a complaint assistant for Meridian Bank. Using only the policy excerpts below, draft a reply of at most 120 words to the complaint below. First, acknowledge the issue; then state what the policy says; then give the next step. Do not promise refunds or compensation. Do not give financial advice. Do not use facts that are not in the complaint or the policy. If the policy does not cover the issue, state that a team member will follow up and set `escalate` to `true`. Return valid JSON with the fields: `reply`, `policy_section_used`, and `escalate`."*

Each constraint prevents specific institutional failures: strict grounding prevents fabrication; prohibiting refund promises avoids creating legally binding bank payout obligations; prohibiting financial advice avoids violating licensed **suitability** rules (matching products to risk appetite, horizon, and goals); unknown cases trigger explicit escalation; and JSON output integrates with ticketing systems. $\blacksquare$

### Iterative Prompt Validation

Like predictive models validated on held-out test sets, production prompts require iterative validation against a representative suite of realistic and adversarial queries rather than ad hoc sign-off on one or two examples.

---

# 11.3 Responsible AI Governance and Generative AI Use Cases in Finance

Every pillar of **Model Risk Management (MRM)**—independent validation, documentation, and ongoing monitoring—applies to generative AI alongside traditional risks such as bias and **model drift** (stale historical patterns or outdated policy corpora due to changing rates, inflation, or regulations). Generative AI additionally introduces three distinct risk classes.

## Generative AI–Specific Risks

1. **Hallucination:** Confident fabrication in customer communications, research, or credit workflows. Letting an unsupervised chatbot advise a **retail customer** (an individual saver protected strictly by securities law) on investing in a **mutual fund** (pooled managed investment vehicle) violates licensing, **fiduciary duty** (legal obligation to act in the client's best interest), and **suitability** regulations (e.g., SEBI Investment Advisers Regulations), causing a direct **regulatory breach**.
2. **Data Leakage:** Occurs routinely through daily staff usage—pasting **PII**, **MNPI**, credentials, or proprietary **underwriting thresholds** (exact loan approval or fraud cutoffs) into public chatbots—as well as internal **RAG permission leaks** (surfacing HR, M&A, or executive files to unauthorized roles) and **over-privileged AI agents** with broad access to drives or email.
3. **Prompt Injection and Jailbreaks:** Adversarial hijacking of model behavior.

> [!abstract] Definition: Prompt Injection (and Jailbreaking)
> **Prompt injection** embeds adversarial instructions—either directly in user input or indirectly inside external documents, web pages, or emails read by an AI system—to override system rules (**jailbreak**), trigger unauthorized actions, or exfiltrate confidential data.

For example, an assistant summarizing an Outlook inbox can be hijacked by hidden instructions inside an incoming email to follow malicious links or forward confidential client messages externally.

### Technical and Organizational Safeguards Against Leakage and Misuse

- **Enterprise and Paid API Tiers:** Contractually exclude prompts and uploads from vendor model training by default, with encryption and audit logging.
- **Browser and Endpoint Data Loss Prevention (DLP):** Inspect outgoing text at endpoints to block unredacted PII, credentials, or restricted policy text from leaving the perimeter.
- **Strict Least-Privilege Access (RBAC Inheritance):** Internal RAG indexes and agents must inherit the requesting user's exact role-based permissions.
- **Acceptable Use Policies and Periodic Training:** Define approved tools and prohibit entering unredacted confidential records into unapproved systems.

## Core Pillars of Responsible Generative AI Governance

### Proportionate Human-in-the-Loop Oversight

> [!theorem] Principle of Proportionate Human Oversight
> Human oversight in generative AI must scale with output stakes: routine low-stakes informational queries may be automated, whereas outputs affecting regulated investment advice, credit decisions, customer complaints, or legal/compliance obligations require meaningful human review and sign-off.

Legal accountability cannot be outsourced to software; *"the model suggested it"* is never a valid defense before courts, ombudsmen, or central bank examiners.

### Documentation, Versioning, and Auditability

Open-ended generation requires forensic traceability across four records:
1. **Model Identity and Version**;
2. **Connected Knowledge Sources** and document versions;
3. **Prompt Templates and Version History** (*what changed and why*); and
4. **Input, Retrieval, and Output Logs** capturing user queries, retrieved passages, and responses.

### The NIST AI Risk Management Framework (AI RMF)

Financial institutions structure controls using the four functions of the **NIST AI Risk Management Framework** (retrieval metrics $\text{Hit}@k$ and reciprocal rank under **Measure** are formalized in Section 11.4):

| NIST AI RMF Function | Core Purpose | Concrete Application to Generative AI in Finance |
| :--- | :--- | :--- |
| **Govern** | Establish policies, roles, and accountability | Approve acceptable-use policies, permitted tool tiers, human accountability rules, and vendor due diligence |
| **Map** | Catalog AI uses, context, and failure modes | Inventory GenAI use cases, classify stakes, and map risks (hallucination, leakage, prompt injection, wrong-year retrieval) |
| **Measure** | Benchmark and monitor system performance and risk | Track retrieval metrics ($\text{Hit}@k$, reciprocal rank), grounded accuracy, unanswerable refusal rates, hallucination rates, and prompt-injection resilience |
| **Manage** | Mitigate and remediate identified risks | Enforce confidence thresholds, RBAC least privilege, DLP, HITL escalation gates, and versioned audit logging |

### Third-Party Vendor Risk

Calling third-party LLM APIs mirrors cloud vendor governance (Module 2), requiring due diligence on: (1) prompt/document storage and retention; (2) exclusion from future training; (3) **data residency** (legal mandates—such as RBI localization rules—requiring financial data to remain stored and processed within national/regional borders), encryption, and confidentiality; and (4) the shared-responsibility boundary via periodic reviews.

> [!example] Example: Residual Risk and Safeguards in a Loan-Policy RAG Assistant
> A bank deploys a customer-facing assistant using RAG over internal loan-policy documents to answer eligibility and term questions. Name one concrete failure that can *still* occur despite RAG, and propose a concrete safeguard.

**Solution:**
RAG shifts the failure surface to retrieval quality and action boundaries:
- **Failure Mode 1 (Retrieval/Grounding Failure or Out-of-Scope Query):** Weak retrieval, stale policy versions, or out-of-scope questions can cause the LLM to cite an outdated term or hallucinate an unauthorized loan approval promise (creating binding legal exposure). **Safeguard:** Enforce a retrieval-confidence threshold with explicit abstention/escalation, filter retrieval strictly to active policy versions, and require human review before any binding commitment.
- **Failure Mode 2 (Prompt Injection or Permission Leak):** Adversarial queries attempting to extract internal underwriting thresholds from the knowledge base. **Safeguard:** Enforce role-based corpus segregation (indexing only customer-approved policy documents), prompt guardrails, and full audit logging. $\blacksquare$

## Real-World Generative AI Use Cases in Financial Services

1. **Document Summarisation:** Condensing earnings calls, filings, or **equity research reports** (analyst valuation reports) using RAG + structured prompts (metrics, guidance changes, unusual commentary) under mandatory human review before informing an **investment or lending thesis** (the analytical case justifying capital allocation or credit).
2. **Customer-Facing Virtual Assistants:** Grounding routine account, fee, and branch-hour inquiries in RAG and compliance-framed prompts; escalating complaints and investment-advice requests to humans.
3. **Internal Software Engineering and Code Assistance:** Drafting starter data pipelines and debugging under standard human code review and automated testing before production release.

> [!example] Example: Triaging Five Generative AI Use Cases at Meridian Bank
> Meridian Bank evaluates five candidate tasks: (1) answering *"What are your branch timings?"*; (2) generating an earnings-call summary for an investment analyst; (3) answering *"Should I invest in ICICI Bluechip Fund?"*; (4) drafting a routine data pipeline job for an internal engineer; and (5) telling a customer whether their loan application should be approved or declined. For each task, identify who sees the output, what goes wrong if the model errs, and the required oversight and guardrails.

**Solution:**

| # | Use Case | Audience | Consequence of Error | Required Oversight & Guardrails |
| :--- | :--- | :--- | :--- | :--- |
| 1 | **Branch timings reply** | Customer | Minor inconvenience | Low stakes: automate via RAG on verified directory with logging |
| 2 | **Earnings-call summary** | Investment analyst | Flawed investment view / capital misallocation | Medium-high stakes: RAG over official transcript + structured prompt + mandatory **analyst verification** against citations |
| 3 | **Fund investment advice** | Customer | **Regulatory breach** (unlicensed advice violating suitability/fiduciary laws) | Unacceptable for automation: forbid financial advice; **escalate to a licensed human advisor** |
| 4 | **Routine data pipeline draft** | Internal engineer | Software bug / broken data job | Safe drafting aid: **human code review and automated testing** prior to release |
| 5 | **Loan approval/decline decision** | Customer | Unfair outcome and **legal/regulatory exposure** (fair-lending, explainability, adverse-action rules) | High stakes: **never** delegate final credit decisions to an LLM; retain validated credit scorecards and **human underwriting/compliance authority** |

Governance must scale directly with audience and regulatory consequence rather than relying on blanket bans or unguarded automation. $\blacksquare$

## Evaluating Use-Case Appropriateness and Operational Habits

Before approving any generative AI proposal, apply a **three-question appropriateness framework**:
1. **Does the task genuinely require language generation** rather than a simpler, transparent predictive model or deterministic rule?
2. **Can outputs be grounded reliably in verifiable sources via RAG?**
3. **Can proportionate, meaningful human oversight be embedded in the workflow?**

### Operational Governance Habits: Good vs. Bad Practice

| Good Practice (Do) | Bad Practice (Avoid) |
| :--- | :--- |
| Never enter confidential or customer data unless the deployment is explicitly approved with verified guardrails | Pasting unredacted PII, credentials, or internal data into public chatbots |
| Version and archive prompts, model versions, retrieved sources, and outputs for audit reconstruction | Modifying production prompts ad hoc without version control or logs |
| Verify outputs directly against cited source passages prior to action | Trusting fluent generated prose uncritically |
| Disclose known unreliability and scope limits clearly to end users | Presenting an assistant as infallible |
| Defend every workflow component: prompt, grounding source, and human review gate | Excusing a regulated error by claiming *"the AI suggested it"* |

> [!summary] Balanced Adoption in Regulated Finance
> Responsible financial deployment combines RAG grounding, iterative prompt validation, audit traceability, vendor rigor, and proportionate human oversight—principles that extend in **Week 12** to **RegTech**, **AML** (Anti-Money Laundering), **KYC** (Know Your Customer), **open banking**, and **Bank 4.0**.

---

# 11.4 Experiential Learning: Ask the Annual Report — A Grounded Q&A Assistant

The Week 11 lab (`Week11_ELC_Starter.ipynb`) constructs, diagnoses, thresholds, and audits a zero-API grounded Q&A pipeline for **Kaveri Finance Limited**, a mid-sized Indian **non-banking finance company (NBFC)** (an RBI-regulated lender extending loans and credit without accepting demand/checking deposits or participating directly in central payment clearing, funded via wholesale debt, bonds, and bank lines).

## Lab Scenario, Objectives, and Dataset Schema

Branch staff repeatedly query Kaveri's **annual reports** (statutory publications combining audited balance sheet, income statement, cash flow statement, footnotes, and governance disclosures) and internal policies. The **Head of Compliance** requires an internal pilot grounded strictly in approved documents that abstains when evidence is absent, evaluating:
1. **Retrieval Reliability:** Disambiguating identical KPI prose across consecutive years and bridging informal staff phrasing to formal terminology.
2. **Value of Grounding:** Quantifying accuracy gains over ungrounded memory.
3. **Abstention and Governance:** Setting refusal thresholds, evaluating compliance against Kaveri's AI Use Policy, and mapping pre-pilot controls to the **NIST AI RMF**.

In Indian corporate accounting, a **fiscal year (FY)** spans **April 1 to March 31**, so `FY25` (`FY2024-25`) ends March 31, 2025 (`year = 2025`) and `FY24` ends in `2024`; undated standing policies carry `year = 0` so year filters never drop them.

| File | Scope / Contents | Key Columns & Structural Details |
| :--- | :--- | :--- |
| `documents.csv` | $25$ sections from FY24 & FY25 annual reports, credit policy, and AI Use Policy | `doc_id`, `doc_title`, `fy_label` (`FY24`, `FY25`), `year` ($2024$, $2025$, or $0$ for undated policies), `section`, `text` |
| `questions.csv` | $32$ questions (including $6$ unanswerable), split into `dev` (tuning in Steps 1–5) and `test` (held-out reporting) | Question text, question type (direct lookup, paraphrase/vocabulary mismatch, cross-year comparison, unanswerable), `gold_facts` (`\|`-separated), `split` |
| `glossary.csv` | Staff-to-report terminology mapping | `phrase` and `also_search` formal expansion terms |

## Provided Utilities and Deterministic Stand-In Models

Key Indian NBFC health metrics appearing in the corpus:
- **Advances, NPA, and Gross NPA:** **Advances** are loans extended to borrowers. Loans overdue beyond the statutory delinquency cutoff ($90$ days under RBI rules) become **Non-Performing Assets (NPAs)**. **Gross NPA** is defaulted loans as a percentage of total gross advances (e.g., $3\%\text{–}4\%$) prior to deducting **provisions** (loss reserves set aside from profits).
- **Capital Adequacy Ratio (CRAR):** Loss-absorbing regulatory capital divided by **risk-weighted assets** (loans/investments weighted by default risk); RBI mandates a minimum NBFC CRAR (typically $15\%$, with *"high teens"* indicating $\approx 16\%\text{–}19\%$).

Two deterministic stand-in generators isolate retrieval and thresholding behavior without LLM stochasticity:
1. **`stub_llm(question, chunks)` (Eager Grounded Stand-In):** Reads only supplied chunks (`"I cannot find this in the provided documents."` if empty), scores sentences by overlapping `content_words`, and returns the top sentence—or **two sentences from two distinct chunks** for comparison queries (`between`, `change`, `compare`, `move`/`moved`). Because it eagerly extracts from any non-empty chunk list, weak retrievals or missing thresholds produce wrong answers.
2. **`stub_llm_no_context(question)` (Ungrounded Pre-Training Stand-In):** Matches regex patterns (`_PRIORS`) to emit fluent industry averages (e.g., *"Gross NPAs at comparable lenders are typically around 3% to 4% of advances."*) or generic disclaimers—fluent but never accurate on Kaveri-specific facts.

Provided retrieval and text helpers:
- `split_sentences(text)`: Regex split via `(?<=[.!?])\s+`.
- `facts_in(texts, facts)`: Case-insensitive check returning `True` iff every phrase in `facts` appears in at least one element of `texts`.
- `content_words(text)`: Lowercase `[a-z0-9\u20b9%.]+` tokens of length $> 1$, excluding stopwords and `company`, `kaveri`, `finance`, `between`, `change`, `fy24`, `fy25`, `fy26`, `year`.
- `years_in(question)`: Maps `FY\s?(\d{2})` to four-digit years (`'FY25'` $\to \{2025\}$).
- `rank_desc(scores)`: Deterministic descending sort rounding scores to $8$ decimals and breaking ties by earlier index via `np.lexsort((np.arange(len(scores)), -np.round(scores, 8)))`.
- `BM25(texts, k1=1.5, b=0.75)`: Over $N$ chunks with document frequency $n_w$ and average length $\mathrm{avgdl}$:
  $$
  \mathrm{IDF}(w) = \ln\!\left(1 + \frac{N - n_w + 0.5}{n_w + 0.5}\right)
  $$
  $$
  \mathrm{BM25}(q, d_i) = \sum_{w \in q,\, \mathrm{tf}(w, d_i) > 0} \mathrm{IDF}(w) \cdot \frac{\mathrm{tf}(w, d_i) \cdot (k_1 + 1)}{\mathrm{tf}(w, d_i) + k_1 \left(1 - b + b \cdot \frac{|d_i|}{\mathrm{avgdl}}\right)}
  $$
  Here $+0.5$ smooths frequencies and $\ln(1 + \cdots) \ge 0$ down-weights common boilerplate while amplifying rare statutory terms (e.g., `crar`); $k_1 = 1.5$ enforces term-frequency saturation (preventing repetition from overriding concise numeric disclosures) and $b = 0.75$ penalizes bloated passages with $|d_i| > \mathrm{avgdl}$.

## Step-by-Step Pipeline Architecture and Tasks

Strict split hygiene restricts all Steps 1–5 design choices to `dev`; `test` is evaluated only after locking the pipeline.

### Step 1: Data Loading, Sentence Chunking, and Baseline TF-IDF Retrieval

1. **`make_chunks(docs, size, overlap)`:** Builds sliding sentence windows with $\text{step} = \text{size} - \text{overlap}$ (`size=2, overlap=0` baseline), preserving `chunk_id`, `doc_id`, `doc_title`, `fy_label`, `year`, `section`, `text`. Larger overlap preserves boundary qualifiers across chunks at the cost of a larger index.
   ```python
   def make_chunks(docs, size=2, overlap=0):
       rows, cid = [], 0
       step = size - overlap
       for _, doc in docs.iterrows():
           sents = split_sentences(doc["text"])
           for start in range(0, len(sents), step):
               window = sents[start : start + size]
               if not window:
                   continue
               rows.append({
                   "chunk_id": cid, "doc_id": doc["doc_id"],
                   "doc_title": doc["doc_title"], "fy_label": doc["fy_label"],
                   "year": doc["year"], "section": doc["section"],
                   "text": " ".join(window),
               })
               cid += 1
               if start + size >= len(sents):
                   break
       return pd.DataFrame(rows)
   ```
2. **`TfidfRetriever`:** Uses `TfidfVectorizer(stop_words="english", ngram_range=(1, 2))` and scores via cosine similarity:
   $$
   \mathrm{sim}(\mathbf{q}, \mathbf{d}_i) = \frac{\mathbf{q} \cdot \mathbf{d}_i}{\|\mathbf{q}\|_2 \|\mathbf{d}_i\|_2} \in [0, 1]
   $$
3. **`eval_retrieval(search_fn, questions, ks=(1, 3))`:**
   - **$\text{Hit}@k$:** $1$ iff **all** `gold_facts` appear across the top-$k$ chunks (note $\text{Hit}@1 = 0$ structurally for two-year comparison queries spanning two chunks, making $\text{Hit}@3$ more representative for a $k=3$ LLM context window).
   - **Reciprocal Rank ($\mathrm{RR}$):** $\mathrm{RR} = 1/r$ where $r \ge 1$ is the first rank containing *any* gold fact ($0$ if none), averaged to **$\mathrm{MRR}$**.

*Question 1:* Inspect overall and per-type baseline metrics on `dev` and assess $\text{Hit}@1$ vs. $\text{Hit}@3$.

### Step 2: Error Diagnosis Before Engineering Fixes

Inspecting all `dev` questions with `hit@1 == False` isolates two root causes:
1. **Wrong-Year Confusion:** Nearly identical FY24/FY25 statutory phrasing confuses lexical scorers, and `FY25` fails to lexically match header token `FY2024-25`.
2. **Vocabulary Mismatch:** Staff queries use informal terms (*"bad loans"*, *"capital buffer"*) absent from formal text (*"Gross NPA"*, *"CRAR"*).

*Question 2:* Document both failure modes with `dev` examples and explain the `FY25` vs. `FY2024-25` token mismatch.

### Step 3: Systematic Ablation on `dev` and Held-Out Reporting on `test`

Implement `expand_query(question)` (appending `glossary.csv` `also_search` terms) and `make_search(index_texts, retriever, use_year_filter, use_glossary)`:

| Configuration Option | Mechanism Tested |
| :--- | :--- |
| **Baseline** | Raw chunk `text` with `TfidfRetriever` |
| **Title header** | Index `"{doc_title} - {section}. {text}"` (passing only `text` to the LLM) |
| **Title + year label** | Prepend `fy_label` (`FY24`/`FY25`) so `FY25` matches explicitly |
| **Year filter** | Restrict to `years_in(question)` plus undated policies (`year == 0`) |
| **Glossary expansion** | Append formal terms via `expand_query(question)` |
| **BM25** | Replace `TfidfRetriever` with `BM25` |
| **Combinations** | Combine orthogonal fixes (e.g., headers + year filter + glossary) |

```python
def make_search(index_texts, retriever_cls, use_year_filter=False, use_glossary=False):
    ret = retriever_cls(index_texts)
    chunk_years = chunks["year"].values

    def search(question):
        q = expand_query(question) if use_glossary else question
        sc = np.array(ret.scores(q), dtype=float)
        if use_year_filter:
            yrs = years_in(question)
            if yrs:
                mask = np.isin(chunk_years, list(yrs) + [0])
                sc = np.where(mask, sc, -1.0)
        order = rank_desc(sc)
        return order, sc[order], q

    return search
```

> [!warning] Strict Evaluation Hygiene (`dev` vs. `test`)
> Finalize all architectural choices on `dev` before evaluating baseline vs. final pipeline on `test`. Performance drops from `dev` to `test` expose generalization limits of static hand-authored glossaries on unseen paraphrases.

*Question 3:* Justify the chosen configuration, compare BM25 vs. TF-IDF, check `dev`–`test` agreement, and analyze remaining `test` failures.

### Step 4: End-to-End Grounded Answering and Three-Way Comparison

Implement:
1. `build_prompt(question, retrieved)`: Grounded instructions, numbered `doc_title / section` chunks, and user query.
2. `answer(question, search, k=3, threshold=0.0)`: Abstains (`"I cannot find this in the provided documents."`, `[]`) if top score `< threshold`; otherwise feeds expanded query and top-$k$ chunks to `stub_llm`, returning answer, `"{doc_title} – {section}"` citations, and top score.
3. `grade(result, question_row)`: Answerable is correct iff non-abstained and all `gold_facts` appear; unanswerable is correct iff abstained.

Compare **(a) Final RAG**, **(b) Naive RAG**, and **(c) `stub_llm_no_context`** on `dev` and `test` (*Question 4*), highlighting why fluent ungrounded priors endanger compliance, which question type remains hardest, and how a real LLM improves multi-passage numerical synthesis over `stub_llm`'s two-sentence concatenation heuristic.

### Step 5: Handling Unanswerable Questions via Score Thresholding

Sweep retrieval thresholds on `dev` (e.g., $0.05$ to $0.35$ in steps of $0.05$) tracking overall accuracy, false abstentions (answerable refused), and true abstentions (unanswerable refused). Because hallucinating on an unanswerable query carries greater regulatory risk than politely declining an answerable one, select the threshold strictly on `dev` using this asymmetric cost rationale, then audit `test` unanswerables that still bypass it (*Question 5*).

> [!warning] Fundamental Limit of Lexical Score Thresholds
> Out-of-scope queries sharing heavy domain vocabulary (e.g., asking about `FY26` forecasts while citing *"NPA"*, *"interest rate"*, or *"branches"*) achieve high lexical similarity without an answer existing in the text. Catching them requires **NLI (Natural Language Inference)** entailment checks (verifying whether retrieved premises logically entail an answer), explicit out-of-range year guards, or mandatory human escalation.

### Step 6: Corporate AI Use Policy Audit and NIST AI RMF Mapping

Audit the final thresholded pipeline against Kaveri's *Staff Assistant* AI Use Policy rules and map at least four concrete risks (unanswerable bypass, stale/wrong-year retrieval, vocabulary drift, indirect prompt injection, missing escalation/logging) to **Govern**, **Map**, **Measure**, or **Manage** (*Question 6*):

| Kaveri AI Use Policy Rule | Quantitative Audit Metric |
| :--- | :--- |
| **Rule 1:** Answers only from approved policy documents | Share of cited sources inside the approved corpus ($100\%$ by construction) |
| **Rule 2:** Every answer must cite the document and section | Share of **non-refused** answers carrying $\ge 1$ `doc_title – section` citation |
| **Rule 3:** If documents lack the answer, the assistant must say so | Share of unanswerable `test` questions correctly refused |

### Step 7: Executive Recommendation Memo to the Head of Compliance

Draft a $150\text{–}250$ word jargon-free memo covering: (1) empirical retrieval and end-to-end accuracy plus weakest question types; (2) abstention behavior and whether score thresholding suffices; (3) required pre-pilot NIST controls; and (4) at least two limitations (tiny sample of $32$ questions / ~$13$ answerable `dev` questions, synthetic author bias, `stub_llm` inability to test real synthesis or prompt injection).

### Optional Stretch Step and Reflection

Replacing `stub_llm` with `call_model(prompt)` inside `answer_real` (API keys stored in environment variables) preserves the surrounding RAG pipeline while introducing non-determinism, potential pre-training leakage, and **indirect prompt injection** from retrieved text. Open reflections address: (1) the hardest design decision and its evidence; (2) scaling from ~$13$ `dev` queries to $13{,}000$ staff queries (query drift, latency, glossary upkeep, new fiscal years, adversarial inputs); and (3) distinguishing paper controls from **actively tested** controls (red-teaming prompt injection, fresh unanswerable refusal tests, RBAC verification, citation faithfulness audits).

Having engineered and audited a single institution's grounded assistant, **Week 12** widens to the institutional and regulatory ecosystem: **RegTech, Open Banking, and Embedded Finance** (AML/KYC automation, APIs, and Bank 4.0).

---

# Skeleton Index

## 11.1 Generative AI, Large Language Models, and the Transformer Architecture

### Predictive Models vs. Generative AI
**[Foundational Distinction & Terminology]**
- Define generative AI and distinguish it from predictive machine learning models in terms of inputs, outputs, core objectives, and financial applications.
- Define a large language model (LLM) and clarify the terminological relationship between generative AI and LLMs.
- Compare predictive models versus generative AI / LLMs across input modality, output structure, learning objective, and representative financial tasks.
- Distinguish the operational roles of a financial institution's front office, middle office, and back office, and explain why language-intensive workflows span all three tiers.

**[How Next-Token Prediction Produces Sophisticated Behavior]**
- Explain how a seemingly simple next-token prediction objective produces sophisticated capabilities such as summarization, question answering, coding, and extended dialogue.
- Identify the three mutually reinforcing factors responsible for the rapid recent progress in LLM capabilities.
- Explain why generative AI maps directly onto everyday workflows in financial services, giving concrete examples across wealth/relationship management, compliance and regulatory filings, investment research and earnings calls, and customer service operations.

### The Transformer Architecture
**[Limitations of Earlier Sequential Architectures]**
- State the two fundamental practical limitations of earlier sequential text architectures such as recurrent neural networks (RNNs) and illustrate their impact on long financial documents.

**[The Attention Mechanism]**
- Define the attention mechanism in the transformer architecture and explain how it resolves the long-range dependency problem.
- **Example: Disambiguating Financial Context Through Attention.** Consider the sentence: *"The bank raised interest rates because inflation increased."* Explain conceptually how the transformer's attention mechanism resolves the meaning of the word *"bank"* compared to an earlier sequential architecture.

**[Parallelization, Hardware Alignment, and Scaling Laws]**
- Explain why the attention mechanism enables efficient parallel training and how this aligns with modern computing hardware.
- State the concept of empirical scaling laws for LLMs, describe the more recent research shift regarding model size, and analyze why smaller, on-premises models matter specifically to financial institutions handling PII, MNPI, and proprietary rules.

### Core Technical Limitations of Transformers and LLMs
- Define a bank's balance sheet (assets, liabilities, and equity) and explain why transformers struggle with precise numerical reasoning despite appearing capable on casual tasks.
- Define hallucination in the context of large language models and distinguish its consequences in ML research versus regulated financial liability and compliance.
- Identify and explain the three underlying mechanisms that cause LLMs to hallucinate.
- Give concrete examples of how hallucinations manifest in research, legal, coding, and multi-turn conversational workflows.

## 11.2 Retrieval-Augmented Generation (RAG) and Prompt Engineering

### Retrieval-Augmented Generation (RAG)
**[How a RAG System Works Step by Step]**
- Define Retrieval-Augmented Generation (RAG), contrast the financial meaning of *exposure* with its everyday meaning, and state the core knowledge limitations of standalone LLMs that RAG addresses.
- Trace step by step how a RAG system processes a user query from knowledge-base preparation through grounded generation.

**[Why RAG Is Essential for Financial Services]**
- Explain the three major reasons RAG is essential for financial services deployments—covering proprietary credit policies and compliance manuals, live currency of filings and holdings, and regulatory auditability connected to interpretability.
- **Example: RAG in Wealth Management — Client Portfolio Sector Exposure.** A wealth management firm wants an assistant to help relationship managers answer client questions such as: *"What is my portfolio's current exposure to the healthcare sector, and what is our firm's latest view on it?"* Compare what happens when using a standalone general-purpose LLM versus a RAG-enabled system.

**[The Chunking Granularity Trade-Off and Retrieval Quality]**
- Analyze the chunk-size granularity trade-off in RAG systems—comparing the benefits and failure modes of oversized versus undersized chunks (including the role of financial footnotes and policy exception clauses)—and draw its conceptual parallel to sentiment analysis granularity.

### Prompt Engineering
**[Core Prompt Engineering Techniques]**
- Define prompt engineering and clarify what it actually changes in a language model's behavior.
- Describe the four core practical prompt engineering techniques—specificity and context (including the roles of a human underwriter and the debt-to-income ratio), structured output formatting, few-shot prompting, and explicit uncertainty allowance paired with temperature control for financial reproducibility.
- Identify the common pitfall regarding prompt length versus prompt specificity.
- Distinguish the capital-markets meaning of *forward guidance* from everyday usage.
- **Example: Specificity and Criteria in Quarterly Earnings Summarisation.** An equity analyst uploads four quarterly earnings PDFs for a company and initially writes: *"Summarise these documents."* Diagnose why this prompt falls short of the analyst's actual goal, and formulate a rewritten prompt targeting quarter-wise performance comparison (as well as an analogous targeted prompt for a single earnings-call transcript).

**[Combining RAG and Prompt Engineering in Production]**
- Explain how RAG and prompt engineering complement each other inside a complete financial application.
- **Example: Prompt Clinic — Engineering a Safe Customer Complaint Assistant for Meridian Bank.** Consider a fictional institution, Meridian Bank, building a generative assistant to draft replies to customer complaints. A junior engineer initially writes: *"Read this complaint and tell the customer what to do."* Diagnose what is missing from this draft prompt, and re-engineer it into a safe, policy-grounded, machine-readable prompt suitable for a bank.

**[Iterative Prompt Validation]**
- Explain why prompt engineering requires iterative validation and compare this discipline to predictive model validation.

## 11.3 Responsible AI Governance and Generative AI Use Cases in Finance

### Generative AI–Specific Risks
- Define Model Risk Management (MRM) and model drift in banking, and identify and compare the three major risks introduced or amplified by generative AI beyond traditional predictive model risks: hallucination, data leakage, and prompt injection / jailbreaks.
- Explain why an unsupervised assistant advising a retail customer on mutual fund investments constitutes a regulatory breach, referencing fiduciary duty and suitability obligations.
- Explain how AI data leakage differs from traditional external cyberattacks, including everyday usage leakage (PII, MNPI, credentials, underwriting thresholds), RAG permission leakage, and over-privileged AI agents.
- Define prompt injection (and jailbreaking) and trace how an indirect attack could compromise an email-summarizing AI assistant.

**[Technical and Organizational Safeguards Against Leakage and Misuse]**
- Describe four layered technical and organizational safeguards used to prevent data leakage and agent misuse in financial institutions.

### Core Pillars of Responsible Generative AI Governance
**[Proportionate Human-in-the-Loop Oversight]**
- State the Principle of Proportionate Human Oversight and explain how oversight and legal accountability should scale across routine versus high-stakes financial outputs.

**[Documentation, Versioning, and Auditability]**
- List the four categories of documentation and logging required to make a generative AI deployment forensically auditable for financial regulators.

**[The NIST AI Risk Management Framework (AI RMF)]**
- Describe the four core functions of the NIST AI Risk Management Framework and map concrete financial generative AI practices to each function.

**[Third-Party Vendor Risk]**
- Identify the key due-diligence dimensions of third-party LLM vendor risk—including data residency—and explain how this parallels cloud infrastructure governance.
- **Example: Residual Risk and Safeguards in a Loan-Policy RAG Assistant.** A bank deploys a customer-facing assistant that uses RAG over approved internal loan-policy documents to answer customer questions about loan eligibility and terms. Name one concrete thing that can still go wrong despite using RAG, and propose a concrete safeguard.

### Real-World Generative AI Use Cases in Financial Services
- Describe three major deployed generative AI use cases in financial services—document summarization (including equity research reports and investment/lending theses), customer-facing virtual assistants, and internal code assistance—specifying the roles of RAG, prompt engineering, and human oversight in each.
- **Example: Triaging Five Generative AI Use Cases at Meridian Bank.** Meridian Bank evaluates five candidate tasks for its generative assistant: (1) answering a customer asking *"What are your branch timings?"*; (2) generating an earnings-call summary for an investment analyst; (3) answering a customer asking *"Should I invest in ICICI Bluechip Fund?"*; (4) drafting a routine data pipeline job for an internal software engineer; and (5) telling a customer whether their loan application should be approved or declined. For each task, identify who sees the output, what goes wrong if the model errs, and the appropriate level of human oversight and guardrails.

### Evaluating Use-Case Appropriateness and Operational Habits
- State the three-question framework for evaluating whether a proposed generative AI application is appropriate for its intended financial use case.

**[Operational Governance Habits: Good vs. Bad Practice]**
- Contrast operational good habits against bad habits for teams deploying generative AI in a regulated institution.

## 11.4 Experiential Learning: Ask the Annual Report — A Grounded Q&A Assistant

### Lab Scenario, Objectives, and Dataset Schema
- Define a non-banking finance company (NBFC), explain the structure of an annual report and Indian fiscal-year notation, and state the business scenario at Kaveri Finance Limited along with the three practical questions posed by the Head of Compliance.
- Describe the schema and role of the three lab datasets (`documents.csv`, `questions.csv`, and `glossary.csv`), including how undated policy documents and train/dev/test splits are structured.

### Provided Utilities and Deterministic Stand-In Models
- Define the NBFC financial health metrics encountered in the lab—advances, Non-Performing Assets (NPAs), Gross NPA, provisions, and Capital Adequacy Ratio (CRAR)—and explain how everyday staff terms map onto them.
- Compare the behavior and experimental purpose of `stub_llm` versus `stub_llm_no_context`.
- Explain the roles of the provided text and ranking helpers (`split_sentences`, `facts_in`, `content_words`, `years_in`, `rank_desc`).
- State the mathematical formulation of the BM25 inverse document frequency and chunk relevance score used in the lab, define each parameter and term, and analyze how term-frequency saturation and document-length normalization affect ranking on financial filings.

### Step-by-Step Pipeline Architecture and Tasks
**[Step 1: Data Loading, Sentence Chunking, and Baseline TF-IDF Retrieval]**
- Define the chunking step size, cosine similarity scoring in `TfidfRetriever`, and the two retrieval evaluation metrics ($\text{Hit}@k$ and reciprocal rank / MRR), explaining the trade-offs of chunk overlap and what each metric evaluates.
- **Lab Task (Step 1 / Question 1):** Load `documents.csv`, `questions.csv`, and `glossary.csv`; implement `make_chunks(docs, size, overlap)`, `TfidfRetriever`, and `eval_retrieval(search_fn, questions, ks=(1, 3))`; evaluate the baseline (`size=2, overlap=0`) on `dev` overall and by question type. Identify which question types succeed and fail, and evaluate whether $\text{Hit}@1$ or $\text{Hit}@3$ is the more honest metric for an assistant showing only a few passages to a model.

**[Step 2: Error Diagnosis Before Engineering Fixes]**
- **Lab Task (Step 2 / Question 2):** Inspect every `dev` question where baseline `hit@1` is `False`, reporting its type and the top-ranked chunk's document and section. Identify the two primary failure causes with one example question each, and explain why a document header reading `Annual Report FY2024-25` does not help a question mentioning `FY25`.

**[Step 3: Systematic Ablation on `dev` and Held-Out Reporting on `test`]**
- **Lab Task (Step 3 / Question 3):** Implement `expand_query(question)` and `make_search(index_texts, retriever, use_year_filter, use_glossary)` and compare baseline, title header, title + year label, year filter (preserving undated policy documents), glossary expansion, BM25, and combinations on `dev`. Select a final configuration using `dev` only, then report it alongside the baseline on `test`. Analyze whether BM25 outperformed TF-IDF, whether `dev` and `test` agree, and what remaining `test` failures indicate about hand-written glossary generalization.

**[Step 4: End-to-End Grounded Answering and Three-Way Comparison]**
- **Lab Task (Step 4 / Question 4):** Implement `build_prompt(question, retrieved)`, `answer(question, search, k=3, threshold=0.0)`, and `grade(result, question_row)`. Evaluate (a) the final pipeline, (b) a naive baseline pipeline, and (c) `stub_llm_no_context` on `dev` and `test`. Compare all three systems, explain why fluent ungrounded errors are dangerous in compliance settings, identify the hardest question type, and analyze what a real LLM would add over the stand-in's two-sentence comparison rule.

**[Step 5: Handling Unanswerable Questions via Score Thresholding]**
- **Lab Task (Step 5 / Question 5):** Sweep retrieval-score thresholds on `dev`, tabulating overall accuracy, wrongly refused answerable questions, and correctly refused unanswerable questions. Choose a threshold strictly on `dev` by weighing the relative cost of the two error types, then evaluate on `test` and inspect any unanswerable questions that still receive an answer. Analyze why lexical retrieval scores may fail to separate unanswerable queries from answerable ones, evaluate whether a score threshold alone suffices, and propose an additional safeguard.

**[Step 6: Corporate AI Use Policy Audit and NIST AI RMF Mapping]**
- **Lab Task (Step 6 / Question 6):** Audit the final thresholded pipeline against all three rules in the *Staff Assistant* section of Kaveri's AI Use Policy (approved-corpus sourcing, mandatory document-and-section citation on non-refused answers, and abstention on unanswerable `test` queries), and build a risk-to-control mapping table across at least four risks aligned to the NIST AI RMF functions. Assess policy compliance and specify what to report to the Head of Compliance before pilot approval.

**[Step 7: Executive Recommendation Memo to the Head of Compliance]**
- **Lab Task (Step 7):** Draft a concise, jargon-free recommendation memo to the Head of Compliance summarizing quantitative reliability and weak question types, abstention behavior and sufficiency of the safeguard, required pre-pilot controls from the NIST mapping, and at least two honest limitations of the evaluation.

**[Optional Stretch Step and Reflection]**
- **Lab Task (Stretch Step & Reflection):** Analyze what changes when replacing `stub_llm` with a real LLM via `call_model(prompt)` while keeping `answer_real` intact—specifically expected behavioral shifts, methods for verifying ongoing groundedness, and indirect prompt-injection risks from retrieved passages. Evaluate what additional checks are required before scaling a pipeline tuned on a small `dev` set to thousands of real staff queries, and identify which governance controls must be actively tested rather than merely documented.
