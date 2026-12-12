In Week 10, classical and neural Natural Language Processing showed us how to extract structured analytical signals—sentiment polarity, named entities, and latent themes—from unstructured financial text. Now we cross a fundamental paradigm boundary. Instead of training models that merely score, tag, or classify existing records, we turn to **generative** Large Language Models (LLMs) that read, synthesize, and draft natural language directly. Because so much of modern banking, wealth advisory, investment research, and compliance runs on prose—annual reports, earnings transcripts, credit policies, and client letters—the promise of generative AI is immediate and transformative.

Yet the exact mechanics that make LLMs so fluent also collide head-on with the non-negotiable realities of regulated finance: zero tolerance for fabricated numbers, strict confidentiality over client and corporate secrets, and legal obligations to audit every decision. To navigate this tension, we build a complete engineering and governance arc across four parts. In **Section 11.1**, we unpack what separates generative LLMs from predictive models, review how the transformer architecture enables their scale, and trace why hallucination and arithmetic imprecision are structurally baked into next-token prediction. In **Section 11.2**, we ground LLMs in verifiable institutional data through **Retrieval-Augmented Generation (RAG)** and shape their reasoning and output schemas through **Prompt Engineering**. In **Section 11.3**, we confront generative-AI-specific threats—hallucination liability, internal data leakage, and prompt injection—and embed them into proportionate human oversight, the NIST AI Risk Management Framework, vendor due diligence, and real-world use-case triage. Finally, in **Section 11.4**, we put every piece together in an end-to-end grounded Q&A lab for an Indian non-banking finance company, diagnosing real financial retrieval failures, calibrating abstention thresholds, and auditing compliance against an actual corporate AI policy.

# 11.1 Generative AI, Large Language Models, and the Transformer Architecture

Up to this point in the course, every model we have built—credit scorecards estimating a borrower's probability of default (the likelihood of missing contractual loan repayments), fraud classifiers flagging suspicious payments, and volatility forecasters predicting how wildly asset prices will swing tomorrow—has shared one defining trait. Each takes structured inputs and outputs a single predetermined quantity: either a continuous scalar number or a discrete label chosen from a fixed set of categories. Even the NLP pipelines of Week 10 collapsed messy text down into fixed sentiment labels, entity tags, or topic weights. In Module 11, we step into a fundamentally different paradigm: models that **generate genuinely new content**—paragraphs of text, executive summaries, client replies, images, audio, and working code—directly from natural-language instructions.

Why does this shift matter so deeply for financial services? Because a financial institution is, at its core, a language-intensive enterprise organized across three operational tiers: the **front office** (client-facing and revenue-generating desks such as relationship managers, investment advisors, and research analysts), the **middle office** (risk management, legal, and compliance teams who police what the front office does), and the **back office** (operations, settlement, accounting, and customer-service teams who process transactions and inquiries). Across every tier, work runs on prose: relationship managers synthesize client portfolios before meetings, compliance officers draft legally binding regulatory filings, research analysts digest lengthy earnings calls, and customer-service teams field thousands of routine inquiries. To harness generative models safely inside such a heavily policed environment, we must first understand what a large language model actually is, how the transformer architecture underneath it works, why it scaled so rapidly, and—just as critically—where its fundamental technical limitations originate.

## Predictive Models vs. Generative AI

Although predictive models and generative models rest on the same underlying machine learning foundations developed across this course, they solve fundamentally different kinds of problems. Imagine comparing a credit scorecard against an earnings-call summarizer. The credit scorecard ingests tabular borrower attributes (income, existing debt, repayment track record) and outputs a single scalar probability of default. The generative model ingests a natural-language instruction (a **prompt**) alongside a $25$-page earnings-call transcript and synthesizes several original paragraphs of prose that did not exist in that exact wording anywhere before the model produced them.

> [!abstract] Definition: Generative AI
> **Generative AI** is the broad category of machine learning models that, given an input—typically a prompt written in natural language—generate genuinely new, original content, including text, images, audio, or source code, rather than predicting a fixed category or scalar value from structured data.

It is worth being precise with terminology right away, because industry practitioners often blur two closely related terms:

> [!abstract] Definition: Large Language Model (LLM)
> A **large language model (LLM)** is a generative AI model specialized for text that is trained on an extraordinarily large corpus of text to predict the next **token** in a sequence given all preceding tokens.

In other words, *generative AI* is the umbrella category spanning all modalities (text, images, audio, code, visual charts, and even synthetic tabular data used to test banking software without exposing real customer records), whereas an *LLM* is specifically a text-focused generative AI model. Throughout financial services today, most production deployments concentrate on LLMs—such as general-purpose models like ChatGPT, Claude, and Gemini, each of which practitioners often favor for different workflows (for instance, developers frequently preferring Claude for coding tasks, and analysts turning to ChatGPT or Gemini for research and synthesis). Still, remembering the broader generative AI umbrella matters because specialized financial workflows also leverage non-text generative models, such as generating visual charts for client reports or synthetic test datasets for software quality assurance.

| Dimension | Predictive Models (e.g., Credit Scorecard, Fraud Classifier) | Generative AI / Large Language Models |
|---|---|---|
| **Primary Input** | Structured tabular features (e.g., financial ratios, transaction history) | Natural-language prompts, unstructured documents, code, or multimodal inputs |
| **Primary Output** | A known category (default/no default, fraud/legitimate) or a single number (probability of default, forecasted volatility) | Genuinely new, original content (paragraphs of text, summaries, structured JSON, code, images, audio) |
| **Core Objective** | Classification or regression over a fixed target space | Next-token prediction (for LLMs) producing open-ended sequential generation |
| **Typical Financial Tasks** | Credit scoring, fraud detection, market volatility forecasting | Document summarization, client communication drafting, regulatory filing first drafts, customer Q&A, code generation |

### How Next-Token Prediction Produces Sophisticated Behavior

At first glance, training a model simply to predict the next token—building directly on the concept of subword tokenization introduced in Module 10—sounds almost deceptively simple. How can predicting one piece of a word at a time produce a system capable of answering nuanced financial questions, summarizing hundred-page filings, drafting clean Python pipelines, and holding extended multi-turn conversations?

The answer lies in the word **large**. Modern LLMs routinely contain **many billions of internal parameters** trained across **trillions of words of text**. At that scale, minimizing next-token cross-entropy across books, financial articles, code repositories, and the broader internet forces the model's internal representations to encode grammar, domain jargon, logical chains, and cross-document patterns.

Three mutually reinforcing drivers converged over recent years to unlock this sudden leap in capability:

1. **The Transformer Architecture:** Provided a far more effective and scalable mechanism for processing and learning from text sequences than earlier recurrent neural architectures.
2. **Massive Computing Power:** Enormous increases in available compute—particularly GPUs—made training billion-parameter models practically feasible, whereas the same training runs would have been completely impossible a decade earlier.
3. **Enormous Curated Text Data:** Vast collections of text drawn from books, news and technical articles, open-source code repositories, and the wider internet supplied the raw training signal needed to saturate models of this size.

### Why Generative AI Matters Immediately for Financial Services

Because financial institutions operate as language-intensive enterprises, LLMs map naturally onto daily workflows across front, middle, and back offices—each with distinct business roles and stakes:

- **Wealth Management and Relationship Management (Front Office):** In wealth management, a **relationship manager (RM)** is the dedicated advisor responsible for high-net-worth or corporate clients—monitoring each client's **portfolio** (their basket of stocks, bonds, mutual funds, and cash), explaining market moves, and preparing for periodic review meetings. An LLM can summarize a client's recent portfolio activity and relevant market developments ahead of a client call, cutting hours of manual note-gathering down to minutes.
- **Compliance and Regulatory Reporting (Middle Office):** **Compliance officers** act as a financial institution's internal legal-and-regulatory watchdogs, ensuring operations follow rules issued by authorities such as the Reserve Bank of India (RBI), the Securities and Exchange Board of India (SEBI), or the U.S. SEC. A large share of their job involves drafting **regulatory filings**—mandatory, legally binding formal reports submitted to supervisors—and synthesizing policy obligations across sprawling circulars. LLMs can draft an initial pass or cross-reference policy requirements across disparate documents.
- **Investment Research Analysis (Front Office):** Every quarter, publicly listed companies announce their financial results and host an **earnings call**—a live conference call where the CEO and CFO present performance and take tough questions from institutional analysts. Equity and credit analysts (who evaluate a company's stock or debt repayment capacity, respectively) traditionally read dozens of lengthy verbatim transcripts each season; LLMs accelerate that synthesis dramatically.
- **Customer Service Operations (Back Office):** Retail banks field huge daily volumes of routine account and product inquiries (fee schedules, card replacement steps, branch hours). Automating routine answers frees human agents to focus their judgment on complex, emotionally sensitive, or legally risky disputes.

Having seen *why* financial workflows are eager to adopt LLMs, we now open the hood just far enough to see *how* the transformer architecture powers this leap—and why its design directly explains both its hardware efficiency and its most dangerous financial failure modes.

## The Transformer Architecture

Virtually every modern LLM rests on the **transformer**, introduced in the landmark 2017 paper *"Attention Is All You Need."* You already know the mechanics of neural sequence modeling from your data science background; here our focus is on the architectural pivot that broke the scaling bottleneck and shaped the exact operational behavior we see in financial deployments.

### Limitations of Earlier Sequential Architectures

Before transformers, neural text processing relied primarily on sequential models such as **recurrent neural networks (RNNs)**. An RNN reads a document strictly one token at a time, updating a fixed-size hidden state summarizing everything seen so far. In financial text processing, that sequential bottleneck created two severe practical handicaps:

1. **Slow Training (No Parallelism):** Because token $t$ cannot be processed until token $t - 1$ finishes, the model cannot process all tokens in a passage simultaneously. That serial dependency starved modern parallel hardware during training.
2. **Weak Long-Range Dependencies:** As the model marches through a long document, its compressed internal summary gradually loses sharp details from earlier passages. In a hundred-page annual report or loan agreement, a crucial defining clause on page $2$ often faded away long before the model reached a related exception or covenant on page $40$.

### The Attention Mechanism

The transformer was explicitly engineered to resolve both bottlenecks simultaneously through a single core innovation: the **attention mechanism**.

> [!abstract] Definition: Attention Mechanism
> The **attention mechanism** is the core component of the transformer architecture that, when processing any given token in a sequence, explicitly considers every other token in that same sequence and learns relative importance weights—how much *attention* to pay to each other token—in order to interpret the current token in context, regardless of how far apart those tokens sit.

Instead of funneling all prior meaning through a single bottlenecked hidden state step by step, attention creates direct pairwise links between every token in the context window—a capability especially vital in finance, where everyday English words constantly take on specialized meanings depending on surrounding context.

> [!example] Example: Disambiguating Financial Context Through Attention
> Consider the sentence: *"The bank raised interest rates because inflation increased."* Explain conceptually how the transformer's attention mechanism resolves the meaning of the word *"bank"* compared to an earlier sequential architecture.

**Solution:**
In isolation, the word *"bank"* is ambiguous—it could refer to a financial institution (specifically a central bank setting monetary policy) or to a riverbank. When a transformer processes the token *"bank"*, its attention mechanism simultaneously inspects every other token in the sentence and learns to assign high relative importance (attention weight) to *"interest rates"* (and *"inflation"*), even though those words appear later in the sentence. Rather than linking *"bank"* to unrelated concepts or waiting for a fragile sequential hidden state to propagate information across intervening tokens, attention forms a direct connection between *"bank"* and *"interest rates"* regardless of their separation distance. This directly solves the long-range dependency problem that earlier sequential architectures struggled to handle. $\blacksquare$

### Parallelization, Hardware Alignment, and Scaling Laws

The second triumph of attention is computational. Because every token in a sequence can be evaluated in relation to every other token **simultaneously** rather than strictly one after another, transformer training parallelizes naturally across modern **GPUs**—hardware purpose-built to execute massive batches of matrix operations concurrently. That match between architecture and physical hardware is a primary reason transformers scaled smoothly to models with tens of billions of parameters trained on trillions of tokens.

> [!theorem] Empirical Scaling Law (and the Shift Toward Efficient Smaller Models)
> For years, LLM development followed a consistent empirical pattern known as a **scaling law**: increasing model size (parameter count—e.g., from $7$ billion to $70$ billion parameters) alongside larger training datasets reliably improved performance. More recently, research has increasingly focused on making **smaller models** far more capable and efficient for their size rather than solely chasing ever-larger parameter counts.

> [!note] Why Smaller, Efficient Models Matter to Financial Institutions
> Pure scale is not always a bank's top priority. Financial institutions hold extraordinarily sensitive records: customer **Personally Identifiable Information (PII)** (account numbers, tax IDs, income histories), **Material Non-Public Information (MNPI)** (confidential corporate facts such as an unannounced merger or unpublished earnings that could move market prices and trigger insider-trading laws if leaked), and proprietary underwriting rules. A smaller, highly capable model that can be deployed directly on a financial institution's **own infrastructure**—rather than transmitting sensitive client or corporate data out to a third-party cloud provider—delivers major advantages for **data privacy**, **confidentiality**, and **regulatory compliance**.

Even when deployed privately on a bank's own servers, however, a transformer remains bounded by how it was trained. Before letting any LLM touch real client decisions or financial statements, we need to examine two structural limitations baked into the architecture itself.

## Core Technical Limitations of Transformers and LLMs

Before deploying an LLM anywhere near a customer or a bank's **balance sheet**—the core accounting statement summarizing everything the institution owns (its *assets*, such as loans made to borrowers), everything it owes (its *liabilities*, such as customer deposits and debt), and its loss-absorbing owners' cushion (its *equity*)—we must be completely candid about what these models still struggle to do. Letting an unreliable model influence decisions tied to the balance sheet puts the bank's actual capital and solvency on the line. Two technical limitations are directly rooted in how transformers operate:

1. **Imprecise Numerical Reasoning:** Transformers are fundamentally **pattern-completion systems**, not calculators. Even though they often appear impressively adept at arithmetic and financial ratios in casual use, they predict digits as tokens rather than executing deterministic arithmetic logic. As a result, they can still falter on precise, exact numerical reasoning—especially across long, multi-step financial calculations (such as computing compounded interest, reconciling balance-sheet totals, or deriving debt ratios across multiple footnotes). That is why production financial systems offload arithmetic to deterministic code or calculators rather than asking a raw LLM to do the math.
2. **Hallucination:** Because LLMs optimize for plausible next-token continuation rather than verified truth, they can generate fluent, authoritative-sounding, yet completely fabricated statements.

> [!abstract] Definition: Hallucination
> **Hallucination** is the phenomenon in which a language model generates false, misleading, or completely fabricated information and presents it with fluent, confident phrasing as though it were established fact.

Notice an important domain distinction here: in machine learning research, a *hallucination* is treated as a statistical error metric; in regulated finance, a hallucination—such as inventing a non-existent loan covenant, misquoting a financial statement figure, or fabricating a regulatory citation—can immediately trigger legal **liability** (notice how *liability* itself is an overloaded term: in everyday speech it means a drawback, on a balance sheet it means money owed, and in financial law it means legal responsibility to pay regulatory fines or compensate harmed clients) or a direct **regulatory breach**.

Understanding *why* hallucinations arise clarifies why we cannot simply "trust a bigger model" to eliminate them. Three distinct mechanisms drive hallucination in practice:

- **Next-Token Prediction Mechanics:** An LLM chooses tokens that are statistically probable given the preceding context, not facts checked against a database of ground truth. If a plausible-sounding continuation fits the statistical pattern (for example, predicting financial phrases or URL formats that *look* real), the model will happily emit it.
- **Knowledge Gaps and Cutoff Dates:** When asked about an obscure subject, missing internal data, or events that occurred after its training cutoff—for example, GPT-4 was released by OpenAI on March 14, 2023 and trained only on data available up to that point, leaving it blind to subsequent news, research, regulatory circulars, or market shifts—the model tends to fill in the blanks with plausible-sounding guesses rather than admitting ignorance.
- **Context Blending (Context Binding):** Models can accidentally merge facts from different sources encountered during training into hybrid, invented details that never actually existed together—for example, attributing one company's debt ratio or fiscal-year guidance to a peer firm in the same sector.

> [!warning] How Hallucinations Manifest in Real Workflows
> Hallucinations do not look like garbled gibberish—they look polished and believable. In financial, legal, and technical settings, LLMs have been observed fabricating properly formatted URLs that lead nowhere, inventing non-existent academic papers or legal cases, recommending nonexistent software libraries, APIs, or functions when writing code, and even **self-contradicting** within the same conversation thread (stating one fact early on and reversing it later).

These inherent limitations—fixed training knowledge, total blindness to proprietary company records, weak exact calculation, and fluent hallucination—make a standalone LLM unusable for most high-stakes financial workflows. To turn a raw language generator into a trustworthy financial assistant, we must pair it with two engineering pillars covered next: **Retrieval-Augmented Generation (RAG)** and **Prompt Engineering**.

---

# 11.2 Retrieval-Augmented Generation (RAG) and Prompt Engineering

Suppose you ask a general-purpose LLM—even a powerful frontier model—a straightforward operational question: *"What is our bank's current internal policy on approving this specific category of transaction?"* or *"What is Client X's current exposure to the technology sector?"* (Notice how **exposure** is a classic overloaded term: in everyday English it means visibility or being uncovered, whereas in finance **exposure** measures the exact rupee or dollar amount—or percentage weight—of a portfolio or loan book that stands to gain or lose if a specific sector, asset, or borrower moves; for example, if ₹$22$ lakh of a client's ₹$1$ crore portfolio sits in pharmaceutical and hospital stocks, the client has a $22\%$ healthcare sector exposure.) The standalone LLM has never seen your bank's confidential internal rulebooks, has zero visibility into live client holdings, and possesses knowledge frozen at the end of its training run (such as GPT-4's 2023 training horizon). Left to its own memory, it will either answer with generic industry boilerplate that contradicts your actual policy, decline to answer, or—worst of all—confidently fabricate an answer.

In financial services, answers must be anchored in specific, current, verifiable facts: your institution's current policy manual, a client's live portfolio holdings, or today's market data. **Retrieval-Augmented Generation (RAG)** solves the knowledge-grounding problem, while **Prompt Engineering** controls how the model reasons over that grounded knowledge and formats its output for human reviewers or banking software.

## Retrieval-Augmented Generation (RAG)

> [!abstract] Definition: Retrieval-Augmented Generation (RAG)
> **Retrieval-Augmented Generation (RAG)** is an architectural technique that retrieves specific, relevant passages from an external, trusted knowledge base at query time and injects those passages directly into the prompt sent to the language model, so that the model generates an answer grounded in retrieved evidence rather than relying solely on its static pre-training memory.

### How a RAG System Works Step by Step

Rather than retraining or fine-tuning an LLM every time a credit rule changes or a market price moves, a RAG pipeline decouples **knowledge storage** from **language generation** in four clean steps:

1. **Knowledge Base Preparation (Indexing & Chunking):** Trusted internal sources—policy documents, annual reports, analyst research notes, or structured portfolio records—are broken into smaller, searchable segments called **chunks** and stored in a searchable index.
2. **Query-Time Retrieval:** When a user submits a question, the system first searches the trusted knowledge base to locate the specific chunks most relevant to that question.
3. **Prompt Augmentation:** The retrieved passages are inserted directly into the prompt alongside the user's original question (often accompanied by instructions to answer strictly from the supplied text).
4. **Grounded Generation:** The LLM receives the augmented prompt and generates an answer **grounded** directly in the retrieved evidence—meaning every factual claim is anchored in supplied source text rather than pulled blindly from generic or outdated training weights.

### Why RAG Is Essential for Financial Services

RAG simultaneously solves three acute institutional challenges that would otherwise block LLM adoption in regulated financial institutions:

- **Proprietary and Confidential Knowledge:** Banks operate under strict confidentiality; public model providers like OpenAI or Google never had access to internal **credit policies** (the bank's proprietary rulebooks specifying borrower eligibility, collateral rules, and lending caps), **compliance manuals** (step-by-step regulatory operating procedures), or individual client accounts during pre-training. RAG brings proprietary knowledge to the model at inference time without baking secrets into public weights.
- **Currency and Timeliness:** Financial markets and portfolios change by the minute. RAG lets an assistant incorporate today's market prices, recent **quarterly filings** (mandatory financial disclosures published every three months) and **annual reports**, and live client holdings well beyond the model's fixed training cutoff date.
- **Auditability and Verifiability:** During a regulatory examination, supervisors do not accept "the AI thought so"—they require verbatim provenance showing *which exact document and clause* justified a statement. Because every RAG answer can be traced directly back to the exact retrieved passages and cited source documents, reviewers and regulators can inspect *why* the assistant said what it said. This connects directly to the **interpretability** theme established in Module 6—transforming an opaque black-box response into an inspectable, verifiable output.

> [!example] Example: RAG in Wealth Management — Client Portfolio Sector Exposure
> A wealth management firm wants an assistant to help relationship managers answer client questions such as: *"What is my portfolio's current exposure to the healthcare sector, and what is our firm's latest view on it?"* Compare what happens when using a standalone general-purpose LLM versus a RAG-enabled system.

**Solution:**
- **Without RAG (Standalone LLM):** The model has no access to the client's confidential, real-time portfolio holdings (the exact stocks, bonds, and funds sitting in their account today) or the firm's internal analyst research (the firm's proprietary "house view" on healthcare valuations and earnings prospects). It will either refuse to answer or, more dangerously, fabricate plausible-sounding exposure percentages and generic market commentary that contradict the client's actual account.
- **With RAG:** At the exact moment the question is asked, the system performs two targeted retrievals: (1) it pulls the client's actual current holdings data from internal portfolio systems, and (2) it retrieves recent research notes authored by the firm's own sector analysts covering healthcare. Both retrieved sources are inserted into the prompt, allowing the LLM to synthesize a specific, accurate, and source-grounded answer tailored to that client. $\blacksquare$

### The Chunking Granularity Trade-Off and Retrieval Quality

One subtle but crucial engineering reality in RAG is that systems do **not** search entire hundred-page documents as single monolithic blocks. Instead, documents are split into smaller **chunks**, and retrieval selects individual chunks based on relevance. Because downstream generation can only be as accurate as the context handed to it—a direct extension of *"garbage in, garbage out"*—chunking and retrieval quality set a hard ceiling on final answer quality.

Choosing chunk size introduces a classic granularity trade-off, directly analogous to the sentence-versus-document granularity trade-off encountered in Module 10 sentiment analysis. In financial documents, this trade-off carries extra bite because meaning routinely hinges on nearby qualifiers: a **footnote** in a financial statement (another overloaded term—not a casual academic side remark, but a legally binding accounting disclosure detailing debt covenants, off-balance-sheet obligations, or accounting assumptions) or an **exception clause** in a credit policy can completely invert a headline rule printed two lines above it.

| Chunk Size Choice | Benefit | Risk / Failure Mode |
|---|---|---|
| **Too Large** | Preserves broad surrounding narrative | Buries the specific relevant fact inside mountains of irrelevant surrounding text, diluting retrieval scores and distracting the LLM |
| **Too Small** | Pinpoints narrow phrases tightly | Strips away essential surrounding context (e.g., which fiscal year, financial footnote, exception clause, or subject a sentence refers to), leading to misinterpretation |

Because optimal chunk granularity depends tightly on document structure and question types, chunk size is a deliberate design decision that must be empirically tested on realistic queries rather than left at an arbitrary default.

Retrieving the exact right passages, however, only solves half the battle. Once those passages land in the model's context window, we still have to govern *how* the LLM interprets them, what boundaries it must never cross, and what format it returns—which brings us directly to **Prompt Engineering**.

## Prompt Engineering

Even with perfect retrieval, the *way* you instruct the model dramatically changes the usefulness and safety of what comes back. The exact same underlying LLM can produce a vague, rambling paragraph in response to a sloppy prompt and a crisp, compliant, machine-readable response to a carefully crafted prompt asking for the exact same underlying task.

> [!abstract] Definition: Prompt Engineering
> **Prompt engineering** is the deliberate practice of crafting, structuring, and iteratively refining the instructions, context, constraints, and examples supplied to a language model in order to elicit more accurate, consistent, reliable, and actionable outputs.

Notice what prompt engineering is *not*: it does not magically make the underlying model smarter between two prompts. Rather, it removes ambiguity and supplies enough concrete direction so the model channels its existing capabilities precisely toward your business objective.

### Core Prompt Engineering Techniques

Four practical techniques form the backbone of production prompt engineering in finance:

1. **Specificity, Explicit Criteria, and Rich Context:** The simplest and highest-leverage technique is stating *exactly* what dimensions matter and supplying relevant context inline. Instead of asking *"Is this a good loan?"*—which forces the model to guess what "good" means—a strong prompt specifies: *"Given this applicant's debt-to-income ratio, their credit history, and our current lending policy below, identify any specific factors that would concern a human underwriter reviewing this application."* Here, two concrete banking roles and metrics anchor the evaluation: a **human underwriter** is the credit specialist responsible for assessing whether a borrower can safely repay a loan and setting its terms, and the **debt-to-income (DTI) ratio** measures total recurring monthly debt repayments divided by gross monthly income (for example, ₹$40{,}000$ in monthly loan installments on ₹$1{,}00{,}000$ of gross monthly salary equals a $40\%$ DTI—signaling how little cash cushion remains if income drops).
2. **Structured Output Formatting:** When an LLM's output feeds into downstream automated systems rather than being read casually by a human, free-flowing prose breaks parsers. Explicitly requesting a predictable schema—such as a numbered list, an exact bullet count, or **JSON** with named fields—makes outputs compact, consistent, and directly consumable by software pipelines.
3. **Few-Shot Prompting:** Providing two or three concrete, worked examples of inputs paired with ideal outputs directly inside the prompt dramatically improves consistency, especially for firm-specific taxonomies. For instance, banks must log and resolve customer complaints under strict regulatory turnaround rules using standardized internal dispute categories (fee disputes, unauthorized card charges, loan servicing delays); showing two or three correctly labeled complaints inside the prompt reliably outperforms merely describing the category definitions in the abstract.
4. **Explicit Uncertainty Allowance and Temperature Control:** To actively curb hallucination, prompts should explicitly instruct the model to admit when evidence is missing (e.g., *"Do not hallucinate; if the information is not specified in the provided text, respond 'I don't know' or 'not specified in the text' rather than guessing"*). Complementing prompt wording at the API level, **lowering the temperature parameter** makes softmax token sampling more deterministic and less "creative," tightening factual adherence—critical in finance because regulatory auditability demands **reproducibility** (two customers or auditors asking the exact same policy question should not receive contradictory stochastic answers).

> [!warning] Common Prompting Pitfall: Long Does Not Mean Specific
> A frequent mistake when writing prompts is drafting a very long, wordy paragraph while still failing to state concrete criteria, boundaries, or output formats. A prompt's effectiveness comes from **precision and explicit constraints**, not sheer length.

> [!example] Example: Specificity and Criteria in Quarterly Earnings Summarisation
> An equity analyst uploads four quarterly earnings PDFs for a company and initially writes: *"Summarise these documents."* Why does this prompt fall short of the analyst's actual goal, and how should it be rewritten?

**Solution:**
The vague prompt *"Summarise these documents"* invites the model to generate a generic, unfocused blend of all four reports without surfacing quarter-by-quarter trends or comparative strengths and weaknesses. If the analyst specifically wants to track performance across the year, the prompt should specify both exact length and analytical criteria—for example: *"Summarise these four quarterly earnings documents in exactly five bullet points. Compare earnings growth and sales growth quarter-wise, and highlight the specific areas where the company performed well and where it underperformed in each quarter."* Similarly, for a single earnings call transcript, asking the model to *"summarise this earnings call transcript in exactly three bullet points, focusing specifically on any changes to forward guidance"* directs the exact same model to produce a targeted, actionable brief. (Notice another overloaded financial term here: in everyday English, *guidance* simply means advice, whereas in capital markets **forward guidance** refers to company management's official, forward-looking projection of upcoming revenue, profit margins, or growth—and even subtle upward or downward shifts in forward guidance frequently move a stock's price more sharply than the backward-looking quarterly numbers just reported.) $\blacksquare$

### Combining RAG and Prompt Engineering in Production

In real financial systems, RAG and prompt engineering operate as tightly coupled partners:

- **RAG** supplies the *ground truth*—retrieving real client portfolio holdings, policy clauses, or market notes.
- **Prompt engineering** governs *how* that retrieved evidence is interpreted, constrained, and formatted—enforcing mandatory compliance phrasing, disclaimers, word caps, escalation flags, and house formatting expected by relationship managers or downstream APIs.

> [!example] Example: Prompt Clinic — Engineering a Safe Customer Complaint Assistant for Meridian Bank
> Consider a fictional institution, **Meridian Bank**, building a generative assistant to draft replies to customer complaints. A junior engineer initially writes the following draft prompt:
>
> *"Read this complaint and tell the customer what to do."*
>
> Diagnose what is missing from this draft prompt, and re-engineer it into a safe, policy-grounded, machine-readable prompt suitable for a bank.

**Solution:**
**Diagnosis of the Weak Prompt:** The junior engineer's prompt lacks four critical elements: (1) a clear role and task scope, (2) grounded context (the bank's actual policy excerpts), (3) explicit behavioral guardrails (prohibitions against unauthorized refunds, financial advice, or invented facts, plus an escalation rule when policy is silent), and (4) a structured output format for downstream workflow systems.

**Re-engineered Production Prompt:**
> *"You are a complaint assistant for Meridian Bank. Using only the policy excerpts below, draft a reply of at most 120 words to the complaint below. First, acknowledge the issue; then state what the policy says; then give the next step. Do not promise refunds or compensation. Do not give financial advice. Do not use facts that are not in the complaint or the policy. If the policy does not cover the issue, state that a team member will follow up and set `escalate` to `true`. Return valid JSON with the fields: `reply`, `policy_section_used`, and `escalate`."*

Notice how every clause serves a concrete risk-management or operational function: grounding is enforced strictly on supplied policy excerpts; output length and narrative order are bounded; promising unauthorized refunds or compensation is forbidden because an agent's written promise can create a legally binding payout obligation for the bank; giving personalized financial advice is forbidden because regulated investment advice requires a licensed advisor performing a formal **suitability** check (verifying that a product matches the customer's risk appetite, time horizon, and financial goals); unknown cases trigger an explicit escalation flag rather than a hallucinated guess; and the JSON schema makes the response directly usable by Meridian Bank's ticketing system. $\blacksquare$

### Iterative Prompt Validation

Prompt engineering is almost never a one-shot exercise. Just as a credit scorecard is rigorously validated on held-out test data before deployment, a production prompt must be tested iteratively against a **representative suite of realistic inputs**—observing failure modes, tightening wording, adjusting constraints, and re-testing across multiple cycles—rather than signing off after one or two flattering examples during informal prototyping.

Yet even a thoughtfully engineered prompt paired with a clean RAG pipeline does not automatically make a generative assistant safe for production banking. To deploy responsibly at scale, we must confront the novel security, privacy, and regulatory governance challenges unique to generative AI—which is the focus of Section 11.3.

---

# 11.3 Responsible AI Governance and Generative AI Use Cases in Finance

Every pillar of **Model Risk Management (MRM)**—the independent institutional discipline inside banks responsible for validating, documenting, and policing models before and after deployment—still applies with full force to generative AI: interpretability from Module 6, credit-scorecard documentation from Module 7, fraud monitoring and human-in-the-loop oversight from Module 8, and cloud vendor due diligence from Module 2. Yet generative AI introduces qualitatively new risk vectors that legacy banking governance frameworks were never originally designed to handle. Deploying these tools responsibly means recognizing both the genuine business value they deliver and the concrete safeguards required to keep them compliant, confidential, and secure.

## Generative AI–Specific Risks

Beyond traditional predictive-model risks like algorithmic bias, lack of interpretability, and **model drift** (where shifting interest-rate regimes, inflation, regulations, or borrower behavior render historical statistical patterns or indexed corporate policies stale), financial institutions deploying LLMs must defend against three distinct risk classes:

1. **Hallucination:** As analyzed in Section 11.1, fluent, confident fabrication is acutely dangerous when outputs inform customer communications, investment views, or credit decisions. For instance, consider an unsupervised bank chatbot that confidently tells a **retail customer** (an everyday individual saver, whom regulators protect far more strictly than sophisticated institutional investors) how much money to put into a specific **mutual fund** (a pooled investment vehicle collecting money from many investors to buy a professionally managed basket of stocks or bonds). Under securities regulations—such as SEBI's Investment Advisers Regulations in India or global equivalents—personalized investment advice may be given only by licensed professionals bound by **fiduciary duty** (a legal obligation to act strictly in the client's best interest) and formal **suitability** checks. Letting an unguided chatbot dispense investment advice exposes the institution to both severe client harm and a direct **regulatory breach**.
2. **Data Leakage:** Unlike classic cyberattacks that breach databases from the outside, AI data leakage frequently happens during **routine everyday employee usage**. If staff paste confidential client **PII**, **MNPI** (breaching strict legal information barriers meant to prevent insider trading), server credentials, or proprietary trade secrets (such as internal loan **underwriting thresholds**—the exact numerical cutoffs a lender uses to approve loans or flag fraud, which bad actors could exploit if exposed) into a public chatbot—or upload restricted files to an unapproved tool—sensitive data can be exposed or absorbed into third-party training pipelines. Even inside an internal RAG system, **permission leaks** occur if the retrieval layer indexes confidential HR, executive, M&A, or finance documents and surfaces them to an unauthorized user because role-based access controls were not enforced. Similarly, **over-privileged AI agents** granted broad access to corporate email, cloud drives, or internal tools can accidentally expose restricted files.
3. **Prompt Injection and Jailbreaks:** A novel adversarial security threat that did not meaningfully exist for traditional tabular predictive models.

> [!abstract] Definition: Prompt Injection (and Jailbreaking)
> **Prompt injection** is a security attack in which a malicious actor crafts input—either directly in a user prompt or indirectly hidden inside an external document, web page, or email read by an AI system—designed to trick the language model into ignoring its original system instructions and safety rules (a **jailbreak**), potentially causing it to perform unauthorized actions or exfiltrate confidential data to an external server.

Consider an AI assistant connected to an employee's Outlook inbox to summarize incoming emails. An attacker can embed hidden malicious instructions or links inside an ordinary-looking email; if the assistant lacks strict isolation and permission boundaries, reading that email could hijack the model into following the attacker's instructions, opening malicious links, or forwarding confidential client conversation data outside the bank's network.

### Technical and Organizational Safeguards Against Leakage and Misuse

Preventing data leakage and agent misuse requires layered defense-in-depth controls spanning legal contracts, network security, access architecture, and human training:

- **Enterprise and Paid API Tiers:** Institutions should strictly mandate approved enterprise agreements or paid API tiers (for example, enterprise-licensed Copilot or contracted LLM APIs) that contractually **exclude prompts and uploads from future model training by default** and provide stronger encryption and audit logging.
- **Browser and Endpoint Data Loss Prevention (DLP):** Deploying DLP controls—automated security filters that inspect outgoing text before it leaves an employee's browser or workstation—automatically blocks unredacted confidential information (such as account numbers, tax identifiers, or restricted policy text) from crossing the bank's network perimeter.
- **Strict Least-Privilege Access (RBAC Inheritance):** Internal AI search tools and agents must strictly inherit the **exact role-based permissions** (via employee ID or scoped service IDs) of the requesting user. If a junior branch analyst lacks permission to view HR, M&A, or executive files, the analyst's AI assistant must have zero access to them either.
- **Acceptable Use Policies and Periodic Training:** Clear written rules backed by regular employee training must specify exactly which AI tools are approved for work and explicitly prohibit entering unredacted customer data, credentials, or trade secrets into unapproved systems.

Technical perimeter defenses stop leaks and hijackings, but they do not answer an equally vital governance question: once an approved generative system is running inside the bank, who remains legally accountable for its outputs, how do we prove what happened during an audit, and how do we vet external model vendors?

## Core Pillars of Responsible Generative AI Governance

### Proportionate Human-in-the-Loop Oversight

Requiring a human to manually inspect every single output an LLM generates is operationally impractical at banking scale—yet removing humans from high-stakes decisions is legally and ethically unacceptable. The governing design principle is **proportionate human oversight**, extending the human-in-the-loop (HITL) framework first introduced for fraud detection in Module 8.

> [!theorem] Principle of Proportionate Human Oversight
> Human oversight in generative AI systems must scale directly with the **stakes and potential consequences** of the output. Low-stakes, routine informational responses may reasonably be automated, whereas any output touching regulated investment advice, credit/lending decisions, customer complaints, or legal and compliance obligations must require meaningful human review and final sign-off before execution or delivery.

In regulated industries like banking and insurance, legal accountability cannot be outsourced to software: an institution can **never** defend a harmful or non-compliant decision before a court, banking ombudsman, or central bank examiner by saying *"the model suggested it."* AI outputs may inform human analysis, audit preparation, or document review, but ultimate compliance authority and sign-off must remain firmly with humans.

### Documentation, Versioning, and Auditability

Because generative AI produces open-ended outputs across a vastly larger space than a binary classifier, rigorous auditability is arguably even more essential than for traditional scorecards (Module 7). If a customer disputes a fee quote six months later, compliance must be able to forensically reconstruct the exact exchange. Regulators reasonably expect institutions to maintain end-to-end traceability covering:

- **Model Identity and Version:** Exactly which underlying LLM and specific version generated each output.
- **Connected Knowledge Sources:** A complete registry of data sources and document versions connected through RAG.
- **Prompt Templates and Version History:** Archived production prompt templates showing *what changed and why* over time.
- **Input, Retrieval, and Output Logs:** Persistent logs capturing the user prompt, the exact retrieved source passages, and the generated response so any incident can be forensically reconstructed and root-caused after the fact.

### The NIST AI Risk Management Framework (AI RMF)

To organize these controls systematically rather than ad hoc, financial institutions increasingly align their internal generative AI governance programs with the **NIST AI Risk Management Framework**, a widely referenced voluntary framework published by the U.S. National Institute of Standards and Technology. Even outside the United States, risk committees and regulators (alongside RBI, SEBI, and global responsible-AI principles) value NIST's structured vocabulary because its four core functions map cleanly onto financial generative AI deployments (note that the retrieval metrics $\text{Hit}@k$ and reciprocal rank listed under **Measure** will be formally defined and implemented in Section 11.4):

| NIST AI RMF Function | Core Purpose | Concrete Application to Generative AI in Finance |
|---|---|---|
| **Govern** | Establish clear organizational policies, roles, and accountability | Approve acceptable-use policies, define permitted tools/tiers, assign human accountability for high-stakes outputs, conduct vendor due diligence |
| **Map** | Identify where and how AI is used, its context, and what could go wrong | Catalog every GenAI use case, classify stakes (routine vs. regulated advice/credit), identify risks (hallucination, leakage, prompt injection, wrong-year retrieval) |
| **Measure** | Test, benchmark, and monitor system performance and risk continuously | Evaluate retrieval metrics ($\text{Hit}@k$, reciprocal rank), grounded accuracy, refusal rates on unanswerable queries, hallucination rates, and prompt-injection resilience on held-out test suites |
| **Manage** | Actively respond to, mitigate, and remediate identified risks | Enforce retrieval confidence thresholds, RBAC least-privilege controls, browser/endpoint DLP, mandatory human-in-the-loop escalation gates, and versioned audit logging |

### Third-Party Vendor Risk

Most financial institutions do not train frontier LLMs from scratch; instead, they call third-party models via external APIs. This introduces **vendor risk**, directly paralleling the cloud vendor due diligence and shared-responsibility discipline from Module 2. Before onboarding an LLM provider, an institution must verify:

1. How submitted prompts and documents are handled, stored, and retained.
2. Whether customer or institutional inputs are ever used to train the vendor's future models.
3. What contractual and technical guarantees govern **data residency** (the legal requirement in many jurisdictions—such as RBI's data-localization mandates in India or European cross-border transfer rules—that sensitive financial records remain physically stored and processed on servers within national or regional borders), encryption, and confidentiality.
4. Where the boundary sits between the vendor's security responsibilities and the financial institution's own governance duties—backed by periodic vendor risk reviews.

> [!example] Example: Residual Risk and Safeguards in a Loan-Policy RAG Assistant
> A bank deploys a customer-facing assistant that uses RAG over approved internal loan-policy documents to answer customer questions about loan eligibility and terms. Name one concrete thing that can *still* go wrong despite using RAG, and propose a concrete safeguard.

**Solution:**
Adding RAG substantially reduces blind fabrication, **but it does not eliminate risk**—it shifts the failure surface to *what the retriever hands the model* and *what the system allows the model to do*. Several concrete failures can still occur:

- **Failure Mode 1 (Retrieval or Grounding Failure / Out-of-Scope Query):** A customer asks a question not covered by the loan policy (or triggers a weak/outdated chunk retrieval), and the LLM still hallucinates an unauthorized loan approval promise (creating a potential binding commitment) or applies the wrong year's policy terms. **Safeguard:** Enforce a retrieval relevance threshold paired with explicit abstention/escalation rules (*"if policy does not cover this, escalate to a human agent"*), version-filter retrieved documents to active policies only, and require human review before any binding commitment or eligibility decision.
- **Failure Mode 2 (Prompt Injection or Data Leakage):** A customer crafts a malicious prompt attempting to override policy constraints or extract restricted internal underwriting thresholds stored in the knowledge base. **Safeguard:** Apply strict role-based document segregation (indexing only customer-safe approved policy excerpts in the customer-facing RAG store), enforce prompt guardrails, and log all inputs, retrieved passages, and outputs for audit. $\blacksquare$

With these governance pillars established, let us step into real financial institutions and see how leading teams translate them into live production workflows—and how they triage which tasks belong to LLMs and which must never be handed to them.

## Real-World Generative AI Use Cases in Financial Services

Leading financial institutions combine RAG, prompt engineering, and proportionate human oversight across three flagship production use cases:

1. **Document Summarisation:** Condensing lengthy earnings calls, regulatory filings, or **equity research reports** (in-depth valuation reports written by investment analysts analyzing a company's business model, financials, and target stock price) for analysts and relationship managers who lack time to read every filing end-to-end. These workflows combine **RAG** (to retrieve the exact relevant filings) with **engineered prompts** specifying structured layouts (for example: key financial metrics first, changes to forward guidance second, and noteworthy or unusual management commentary third). Because hallucinated figures could skew an **investment or lending thesis** (the structured financial case justifying whether to buy a security or extend a corporate loan), outputs remain **human-reviewed** before driving capital decisions.
2. **Customer-Facing Virtual Assistants:** Handling high-volume routine queries regarding account balances, transaction history, branch hours, or standard product information. **RAG** grounds answers in the specific customer's live account data and approved product guides; **prompt engineering** enforces required compliance phrasing, disclaimers, and brand tone. Applying proportionate oversight, routine factual inquiries resolve automatically, while complaints or queries bordering on personalized financial advice escalate immediately to a human agent.
3. **Internal Software Engineering and Code Assistance:** Accelerating internal technology and data-engineering teams by drafting initial versions of routine data pipelines (moving and transforming data across systems), diagnosing bugs, or translating business specifications into starter code. Exactly the same governance discipline applies internally: AI-generated code is **never** deployed blindly; it undergoes standard human code review and automated testing before reaching production.

> [!example] Example: Triaging Five Generative AI Use Cases at Meridian Bank
> Meridian Bank evaluates five candidate tasks for its generative assistant. For each task, identify (a) who sees the output, (b) what goes wrong if the model errs, and (c) the appropriate level of human oversight and guardrails.
>
> 1. Answering a customer asking *"What are your branch timings?"*
> 2. Generating an earnings-call summary for an investment analyst.
> 3. Answering a customer asking *"Should I invest in ICICI Bluechip Fund?"*
> 4. Drafting a routine data pipeline job for an internal software engineer.
> 5. Telling a customer whether their loan application should be approved or declined.

**Solution:**
We triage each use case by mapping audience, failure consequence, and required governance:

| # | Use Case | Who Sees the Output? | Consequence if Model Errs | Required Oversight & Guardrails |
|---|---|---|---|---|
| 1 | **Branch timings reply** | Customer | Minor customer inconvenience | Low stakes: safe to automate when grounded via RAG on verified branch directory, with logging |
| 2 | **Earnings-call summary** | Investment analyst (prior to decision) | Misleads an investment view / flawed capital allocation | Medium-high stakes: RAG over official transcript + structured prompt + mandatory **analyst verification** against source citations before investment action |
| 3 | **Fund investment advice** (*"Should I invest in ICICI Bluechip Fund?"*) | Customer | Direct **regulatory breach** (unlicensed advice violating suitability/fiduciary rules) and potential regulatory fines | Unacceptable for automated advice: strict guardrail forbidding financial advice; immediate **escalation to a licensed human advisor** |
| 4 | **Routine data pipeline code draft** | Internal engineer (prior to release) | Software bug / broken data transformation | Internal productivity win: safe as a drafting aid because **human code review and testing** catch defects before production release |
| 5 | **Loan approval or decline decision** | Customer | Unfair customer outcome and severe **legal / regulatory exposure** (violating fair-lending, explainability, and adverse-action requirements) | High stakes: **never** delegate final credit decisions to an LLM; keep regulated predictive/policy models (like validated credit scorecards) and **human underwriting / compliance authority** in control |

This triage demonstrates why a single blanket rule (*"ban all GenAI"* or *"automate everything"*) fails—and why you never ask a raw LLM to replace a regulated credit scorecard or licensed advisor: governance must be calibrated precisely to audience and consequence. $\blacksquare$

Before green-lighting any new proposal inside a bank, teams need a fast, repeatable gatekeeping test—plus disciplined daily habits—to keep enthusiasm grounded in risk reality.

## Evaluating Use-Case Appropriateness and Operational Habits

Whenever someone proposes a new generative AI project in a financial institution, we can evaluate its suitability using a crisp **three-question appropriateness framework**:

1. **Does the task genuinely benefit from language generation?** Or would a simpler, cheaper, more transparent traditional predictive model or deterministic rule-based system solve it just as well—or better?
2. **Can outputs be reliably grounded in trustworthy, verifiable information via RAG?** Rather than forcing the model to guess from generic, static pre-training weights.
3. **Can proportionate, meaningful human oversight be built directly into the workflow?** Scaled sensibly to match the actual financial, customer, and regulatory stakes.

A proposal that honestly satisfies all three criteria is a strong candidate for deployment. A proposal that fails even one deserves serious scrutiny—or redesign—before moving forward.

### Operational Governance Habits: Good vs. Bad Practice

Translating governance into day-to-day team behavior comes down to disciplined operational habits:

| Good Practice (Do) | Bad Practice (Avoid) |
|---|---|
| Never paste confidential, personal, or customer data into a prompt unless the deployment is explicitly approved with verified guardrails | Entering unredacted client records, credentials, or internal data into public chatbots |
| Version and archive prompts, model versions, retrieved sources, and outputs so you can always demonstrate *what changed and why* during an audit | Modifying production prompts ad hoc with no version control or audit logs |
| Verify model outputs directly against cited source passages before acting on them | Blindly trusting fluent, confident-sounding generated text |
| Document and plainly communicate known areas of model unreliability to end users | Presenting an assistant as infallible without disclosing limitations |
| Be prepared to defend every workflow element: what you asked, what grounded it, and what a human still reviews | Attempting to justify a regulated decision by claiming *"the AI model suggested it"* |

> [!summary] Balanced Adoption in Regulated Finance
> The strongest financial institutions deploying generative AI today are neither uncritical early adopters rushing every task into production nor overly timid holdouts forfeiting measurable efficiency out of fear. Instead, they embed governance discipline—grounding, validation, auditability, vendor rigor, and proportionate human oversight—directly into how every application is evaluated and shipped. (Looking ahead to Module 12, this same lens of technology meeting regulation extends into **RegTech**—regulatory technology automating compliance—AI in **AML** (Anti-Money Laundering) and **KYC** (Know Your Customer) monitoring, **open banking**, and **Bank 4.0**.)

Theory and governance frameworks come alive only when you build a real pipeline and watch where financial text breaks it. In Section 11.4, we put every principle from Sections 11.1–11.3 to work inside a hands-on grounded Q&A lab for a regulated lender.

---

# 11.4 Experiential Learning: Ask the Annual Report — A Grounded Q&A Assistant

In the Week 11 Experiential Learning Lab (`Week11_ELC_Starter.ipynb`), we step directly into the shoes of a technology analyst at **Kaveri Finance Limited**, a mid-sized **non-banking finance company (NBFC)**, to build, diagnose, evaluate, and govern an end-to-end grounded Q&A pipeline from scratch—requiring zero external API keys or paid cloud services. In India's financial system (regulated by the RBI), an **NBFC** is a licensed lending institution that provides loans, credit facilities, or asset financing much like a commercial bank, *except* that it cannot accept regular demand/checking deposits (standard savings or current accounts with checkbooks) or sit directly inside the central payment-clearing system; instead, it funds its loan book primarily through wholesale borrowings, corporate bonds, and bank credit lines.

## Lab Scenario, Objectives, and Dataset Schema

Branch staff at Kaveri Finance repeatedly ask the same operational questions about the company's **annual reports** (the comprehensive yearly statutory publications combining audited financial statements—balance sheet, income statement, cash flow statement, and footnotes—alongside management commentary and governance disclosures) and internal policies, wasting time searching through lengthy PDFs. The **Head of Compliance** has agreed to a small internal pilot for a grounded staff assistant that must answer **strictly from approved documents** and explicitly abstain whenever the documents do not contain the answer. She poses three practical decision questions that structure the entire lab:

1. **Retrieval Reliability:** Can retrieval reliably find the right passage when two consecutive annual reports describe the same financial metrics in nearly identical wording, and staff do not always phrase queries using the exact terminology in the reports?
2. **Value of Grounding:** Does grounding genuinely improve answer accuracy compared to an ungrounded model answering from memory, and by how much?
3. **Abstention and Deployment Readiness:** What should the assistant do when the documents lack the answer, does a score threshold suffice to enforce Kaveri's own AI Use Policy, and what additional governance controls are required before approving the pilot?

### Core Learning Outcomes

By completing Steps 1–7 (and the optional Stretch Step), you demonstrate four applied competencies:

1. **Build and evaluate** a financial document retrieval pipeline (chunking, indexing, ranking) using $\text{Hit}@k$ and reciprocal rank.
2. **Diagnose** real financial retrieval failure modes—specifically wrong-year confusion and vocabulary mismatch—and compare fixes cleanly on a `dev` split before touching a held-out `test` split.
3. **Evaluate** a grounded answer pipeline against both a naive RAG baseline and an ungrounded model, including correct abstention on unanswerable queries.
4. **Recommend** concrete regulated-deployment guardrails mapped to the **NIST AI Risk Management Framework** and audited against corporate policy rules.

### Dataset Files and Schema

Before inspecting the CSV schema, note one crucial piece of Indian corporate calendar convention embedded right in the columns: in India, a **fiscal year (FY)** runs from **April 1 to March 31**. Consequently, `FY25` (also written formally as `FY2024-25`) covers April 1, 2024 through March 31, 2025, ending in calendar year `2025`, and `FY24` ends in `2024`. Undated standing rulebooks—specifically Kaveri's internal credit policy and AI Use Policy—apply continuously across years and therefore carry `year = 0` so that date-based filtering does not accidentally strip them out.

The lab workspace relies on three structured CSV datasets:

| File | Scope / Contents | Key Columns & Structural Details |
|---|---|---|
| `documents.csv` | $25$ sections drawn from two annual reports (FY24 and FY25), a credit policy, and Kaveri's internal AI Use Policy | `doc_id`, `doc_title`, `fy_label` (e.g., `FY24`, `FY25`), `year` (calendar year, e.g., $2024$, $2025$; undated policy documents carry `year = 0`), `section`, `text` |
| `questions.csv` | $32$ evaluation questions (including $6$ unanswerable questions), split into `dev` (used strictly for design/tuning in Steps 1–5) and `test` (held out strictly for final reporting) | Question text, question type (e.g., direct lookup, paraphrase/vocabulary mismatch, cross-year comparison, unanswerable), `gold_facts` (pipe-separated `|` short answer phrases), `split` (`dev` or `test`) |
| `glossary.csv` | Domain synonym mapping bridging everyday staff wording to formal report terminology | `phrase` (staff query expression) and `also_search` (formal report terms to append during query expansion) |

With the corpus and evaluation splits clearly structured, let us examine the starter notebook's deterministic stand-in models and retrieval utilities—designed so we can measure retrieval and grounding improvements with total experimental repeatability.

## Provided Utilities and Deterministic Stand-In Models

To isolate the impact of *your* retrieval, chunking, query expansion, filtering, and thresholding engineering—without introducing stochastic LLM sampling noise or paid API costs—the starter notebook provides a clean set of helper utilities and two deterministic stand-in language models.

### Deterministic Stand-In Language Models

Before inspecting the ungrounded stand-in's sample outputs, let us unpack the two core Indian banking/NBFC health indicators that appear right inside its responses (and throughout Steps 2–5):

- **Gross NPA (Non-Performing Asset) and Advances:** In Indian lending accounting, **advances** is the formal term for loans extended to borrowers (the lender's loan book). When a borrower fails to pay scheduled interest or principal beyond the statutory delinquency cutoff (typically $90$ days under RBI norms), that loan is classified as a **Non-Performing Asset (NPA)**—what branch staff casually call *"bad loans."* **Gross NPA** (expressed as a percentage of total gross advances, e.g., $3\%$ to $4\%$) measures the share of the entire loan book currently in default *before* deducting **provisions** (accounting loss reserves set aside from profits to cushion expected defaults). A rising Gross NPA signals deteriorating asset quality.
- **Capital Adequacy Ratio / CRAR (Capital to Risk-Weighted Assets Ratio):** Colloquially called a *"capital buffer"*, **CRAR** measures how much loss-absorbing regulatory capital (shareholders' equity and eligible subordinated debt) a lender holds relative to its **risk-weighted assets** (loans and investments weighted by default risk—safe government securities carry near-zero risk weight, whereas unsecured commercial loans carry high risk weight). RBI prudential rules require NBFCs to maintain a statutory minimum CRAR (typically $15\%$) so they remain solvent during downturns; quoting *"high teens"* means roughly $16\%\text{–}19\%$.

With those metrics clear, compare the two deterministic stand-in models provided by the notebook:

1. **`stub_llm(question, chunks)` (Eager Grounded Stand-In):** Reads **only** the retrieved chunks handed to it and *always* produces an answer from them (unless `chunks` is empty, in which case it returns `"I cannot find this in the provided documents."`). It scores every sentence across the supplied chunks by counting overlapping non-stopword `content_words` with the query (breaking ties by earlier chunk rank) and returns the best sentence—or **two sentences from two distinct chunks** whenever the question matches comparison cues (`between`, `change`, `compare`, `move`/`moved`). Because it is "eager," it will happily extract an irrelevant sentence if given poor retrieval results—exposing retrieval and thresholding weaknesses ruthlessly.
2. **`stub_llm_no_context(question)` (Ungrounded Pre-Training Stand-In):** Simulates a standalone LLM answering purely from generic pre-training priors without retrieval. Using regex topic matching (`_PRIORS`), it outputs fluent, plausible, industry-average platitudes (e.g., *"Gross NPAs at comparable lenders are typically around 3% to 4% of advances."* or *"Capital adequacy ratios at comparable lenders are typically in the high teens."*), falling back to a generic policy disclaimer otherwise. It sounds authoritative and well-written yet is **never** accurate on Kaveri-specific numbers—illustrating the exact compliance danger of ungrounded fluency.

### Provided Retrieval and Text Helpers

- **`split_sentences(text)`:** Regex sentence splitter on `.`, `!`, or `?` followed by whitespace (`(?<=[.!?])\s+`).
- **`facts_in(texts, facts)`:** Case-insensitive check returning `True` if and only if **every** short phrase in `facts` appears in at least one text in `texts`.
- **`content_words(text)`:** Extracts lowercase alphanumeric/rupee/percentage tokens (`[a-z0-9\u20b9%.]+`) of length $> 1$, excluding standard stopwords plus domain-generic tokens (`company`, `kaveri`, `finance`, `between`, `change`, `fy24`, `fy25`, `fy26`, `year`).
- **`years_in(question)`:** Extracts fiscal years matching `FY\s?(\d{2})` and maps them to four-digit calendar years (e.g., `'FY25'` $\to \{2025\}$), matching `documents.csv` where policy documents carry `year = 0`.
- **`rank_desc(scores)`:** Deterministic descending ranker rounding scores to $8$ decimal places and breaking ties by chunk position (earlier index first) via `np.lexsort((np.arange(len(scores)), -np.round(scores, 8)))`, ensuring reproducibility across library versions.
- **`BM25(texts, k1=1.5, b=0.75)`:** Standard Okapi BM25 lexical ranker tokenized with `[a-z0-9\u20b9%.]+`. For a corpus of $N$ indexed chunks, let $n_w$ be the document frequency of token $w$ (the number of chunks containing $w$) and let $\mathrm{avgdl}$ be the average token length across all chunks. The provided implementation computes the **inverse document frequency (IDF)** of token $w$ and the **chunk relevance score** of chunk $d_i$ for query $q$ as:

$$
\mathrm{IDF}(w) = \ln\!\left(1 + \frac{N - n_w + 0.5}{n_w + 0.5}\right)
$$

$$
\mathrm{BM25}(q, d_i) = \sum_{w \in q,\, \mathrm{tf}(w, d_i) > 0} \mathrm{IDF}(w) \cdot \frac{\mathrm{tf}(w, d_i) \cdot (k_1 + 1)}{\mathrm{tf}(w, d_i) + k_1 \left(1 - b + b \cdot \frac{|d_i|}{\mathrm{avgdl}}\right)}
$$

Let us unpack what each piece measures economically and practically on financial filings:
- In $\mathrm{IDF}(w)$, the $+0.5$ smoothing prevents division by zero and the outer $\ln(1 + \cdots)$ guarantees non-negative weights. As $n_w$ drops (a rare, high-signal statutory term like `crar` or a specific rupee figure), $\mathrm{IDF}(w)$ rises sharply; as $n_w$ approaches $N$ (corporate boilerplate appearing in nearly every annual-report section), $\mathrm{IDF}(w)$ shrinks toward zero.
- In $\mathrm{BM25}(q, d_i)$, $\mathrm{tf}(w, d_i)$ is the raw count of token $w$ in chunk $d_i$, $|d_i|$ is the token length of chunk $d_i$, $k_1 = 1.5$ controls **term-frequency saturation**, and $b = 0.75$ controls **document-length normalization**. As $\mathrm{tf}(w, d_i)$ rises, the term score increases with diminishing returns (saturating toward $k_1 + 1$) so a verbose narrative repeating `"NPA"` ten times cannot unfairly outrank a crisp financial-summary sentence citing the exact Gross NPA once. Meanwhile, whenever $|d_i|/\mathrm{avgdl} > 1$ (an unusually long chunk), the denominator grows proportionally to $b$, penalizing bloated passages that match query terms purely because they contain more words.

Now let us walk through all seven core steps of the pipeline—seeing how disciplined error analysis, ablations, thresholding, and policy audits transform a brittle baseline into an auditable financial prototype.

## Step-by-Step Pipeline Architecture and Tasks

The lab unfolds across seven tightly structured core steps plus an optional real-LLM integration stretch step, strictly enforcing train/dev/test discipline (every tuning choice in Steps 1–5 uses `dev` only; `test` is reserved purely for unbiased reporting).

### Step 1: Data Loading, Sentence Chunking, and Baseline TF-IDF Retrieval

First, you load `documents.csv`, `questions.csv`, and `glossary.csv`, split `questions.csv` into `dev` and `test`, and inspect counts by question type and split. Next, you implement three foundational components:

1. **`make_chunks(docs, size, overlap)`:** Splits each document section via `split_sentences` into overlapping or contiguous windows of `size` sentences advancing by step length:
   $$
   \text{step} = \text{size} - \text{overlap}
   $$
   preserving metadata columns (`chunk_id`, `doc_id`, `doc_title`, `fy_label`, `year`, `section`, `text`). When `overlap = 0` (the baseline `size=2, overlap=0`), windows are contiguous and compact, though a multi-sentence financial fact risks being sliced across two neighboring chunks; increasing `overlap` shrinks $\text{step}$ so sliding windows share boundary sentences, preserving nearby fiscal-year or footnote qualifiers at the expense of a slightly larger index.
2. **`TfidfRetriever`:** Wraps `TfidfVectorizer(stop_words="english", ngram_range=(1, 2))` fit on the indexed chunk strings and exposes `.scores(query)` returning the **cosine similarity** between the query TF-IDF vector $\mathbf{q}$ and each chunk TF-IDF vector $\mathbf{d}_i$:
   $$
   \mathrm{sim}(\mathbf{q}, \mathbf{d}_i) = \frac{\mathbf{q} \cdot \mathbf{d}_i}{\|\mathbf{q}\|_2 \|\mathbf{d}_i\|_2}
   $$
   Here the numerator $\mathbf{q} \cdot \mathbf{d}_i$ sums the products of TF-IDF weights for shared unigrams and bigrams, while dividing by the Euclidean $L_2$ norms $\|\mathbf{q}\|_2 \|\mathbf{d}_i\|_2$ removes raw chunk-length distortion—mapping scores onto $[0, 1]$ where $1$ means identical directional term composition and $0$ means zero lexical overlap.
3. **`eval_retrieval(search_fn, questions, ks=(1, 3))`:** Evaluates answerable questions using two standard information-retrieval metrics:
   - **$\text{Hit}@k$:** Equals $1$ if **all** pipe-separated `gold_facts` for a question appear across the top-$k$ retrieved chunks (checked via `facts_in`), and $0$ otherwise; averaged across answerable questions for $k \in \{1, 3\}$. Notice that requiring *all* facts makes $\text{Hit}@1$ structurally impossible for any cross-year comparison whose two numbers sit in separate FY24 and FY25 reports!
   - **Reciprocal Rank ($\mathrm{RR}$):** For each answerable question, let $r \ge 1$ be the $1$-indexed rank of the first retrieved chunk containing *any* gold fact; then:
     $$
     \mathrm{RR} = \frac{1}{r}
     $$
     (or $0$ if no chunk matches), averaged across questions to obtain **Mean Reciprocal Rank ($\mathrm{MRR}$)**. Economically, $\mathrm{RR}$ rewards putting the right evidence immediately at the top of the context window ($1.0$ at rank $1$, $0.5$ at rank $2$, $0.333$ at rank $3$), declining sharply as relevant evidence slips down the ranking.

```python
# Core pattern for Step 1 chunking & TF-IDF retriever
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

- **Analytical Focus (Question 1):** Inspect overall and per-type baseline performance on `dev`, identifying which question types succeed versus fail, and evaluating whether $\text{Hit}@1$ or $\text{Hit}@3$ is the more honest measure for an assistant that feeds only a handful of passages into an LLM (notably, $\text{Hit}@3$ reflects whether the LLM receives all necessary facts within its $k=3$ context window—essential for two-chunk comparison questions—whereas $\text{Hit}@1$ tests precision at rank 1).

### Step 2: Error Diagnosis Before Engineering Fixes

Before trying random tweaks, you inspect every `dev` question where baseline `hit@1` is `False`, printing the question, its type, and the top-ranked chunk's document and section. This structured error analysis surfaces **two root causes** unique to financial corpora that explain nearly every baseline failure:

1. **Wrong-Year Confusion:** Because two consecutive annual reports describe identical financial KPIs in nearly identical statutory prose, lexical overlap alone cannot reliably distinguish FY24 from FY25 chunks. Even when a document header reads `Annual Report FY2024-25`, a staff question containing the shorthand token `FY25` does **not** lexically match `FY2024-25` under exact token/n-gram matching—even though both refer to the exact same Indian fiscal year!
2. **Vocabulary Mismatch:** Branch staff ask questions in everyday conversational language (e.g., *"bad loans"* or *"capital buffer"*) whereas formal annual reports use statutory regulatory terminology (e.g., *"Gross NPA"*, *"CRAR"*), causing lexical TF-IDF similarity to miss the target chunk completely.

- **Analytical Focus (Question 2):** Document both failure mechanisms with concrete example questions from `dev`, and explain why `Annual Report FY2024-25` fails to lexically match `FY25`.

### Step 3: Systematic Ablation on `dev` and Held-Out Reporting on `test`

Guided directly by the Step 2 diagnosis, you implement `expand_query(question)` (appending `glossary.csv`'s `also_search` terms whenever a `phrase` matches the query) and `make_search(index_texts, retriever, use_year_filter, use_glossary)` returning `(ranked_positions, sorted_scores, effective_query)`. You then run a structured ablation comparison on `dev` across retrieval metrics ($\text{Hit}@1$, $\text{Hit}@3$, $\mathrm{RR}$):

| Configuration Option | Mechanism Tested |
|---|---|
| **Baseline** | Raw chunk `text` indexed with `TfidfRetriever` |
| **Title header** | Index `"{doc_title} - {section}. {text}"` (while still feeding only raw `text` to the LLM) |
| **Title + year label** | Also inject chunk `fy_label` (`FY24` / `FY25`) into the indexed string so `FY25` matches explicitly |
| **Year filter** | When `years_in(question)` is non-empty, mask/discard chunks from non-matching years while **retaining undated policy documents (`year == 0`)** |
| **Glossary expansion** | Run `expand_query(question)` to append formal financial synonyms from `glossary.csv` |
| **BM25** | Swap `TfidfRetriever` for the provided `BM25` ranker |
| **Combinations** | Combine the strongest orthogonal components (e.g., headers + year filter + glossary) |

```python
# Core pattern for Step 3 query expansion & filtered search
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
> Every configuration choice—including whether BM25 beats TF-IDF and which combination wins—must be finalized using **`dev` only**. Only after locking the final pipeline do you evaluate both the baseline and final configuration on `test`. Any drop between `dev` and `test` reveals generalization limits—especially where a hand-written glossary fails to cover unseen paraphrases in `test`.

- **Analytical Focus (Question 3):** Justify the chosen final configuration, compare BM25 against TF-IDF on this compact financial corpus, check `dev`-versus-`test` agreement, and analyze what remaining `test` failures teach us about the generalization ceiling of hand-crafted glossaries.

### Step 4: End-to-End Grounded Answering and Three-Way Comparison

Retrieval alone is only half of a RAG system. In Step 4, you connect the retriever to the generator by writing three functions:

1. **`build_prompt(question, retrieved)`:** Constructs a production-style grounded prompt containing (a) strict instructions to answer *only* from the supplied context and cite sources, (b) numbered passages labeled with `doc_title / section`, and (c) the user's question (implemented properly even though `stub_llm` ignores the prompt string, ready for a real LLM).
2. **`answer(question, search, k=3, threshold=0.0)`:** Runs `search(question)`. If the top retrieval score is strictly below `threshold`, immediately abstains with `"I cannot find this in the provided documents."` and empty sources (`[]`). Otherwise, takes the top $k$ chunks, builds the grounded prompt, passes the **expanded query** and top-$k$ chunks to `stub_llm`, and returns the answer text, cited sources (`"{doc_title} – {section}"`), and top score.
3. **`grade(result, question_row)`:** Grades end-to-end correctness strictly:
   - **Answerable question:** Correct if and only if the system did **not** abstain AND **all** `gold_facts` appear in the returned answer.
   - **Unanswerable question:** Correct if and only if the system **abstained**.

You evaluate three systems on both `dev` and `test` (overall and broken down by question type):
- **(a) Final RAG Pipeline** (tuned retrieval + filters/glossary),
- **(b) Naive RAG Pipeline** (baseline TF-IDF retrieval, no year filter, no glossary), and
- **(c) No-Context Stand-In (`stub_llm_no_context`)** (fluent, generic priors with zero grounding).

- **Analytical Focus (Question 4):** Contrast the three systems, explain why `stub_llm_no_context` is acutely hazardous in compliance settings despite sounding fluent, identify which question type remains hardest (such as multi-chunk cross-year comparisons or unseen paraphrases), and discuss what a real LLM would add over `stub_llm`'s rigid "pick two sentences for a comparison" heuristic (namely, synthesizing, subtracting, or comparing numbers across two retrieved passages rather than merely concatenating sentences).

### Step 5: Handling Unanswerable Questions via Score Thresholding

Six questions in the dataset cannot be answered from Kaveri's documents, yet the eager `stub_llm` will fabricate an answer from whatever low-relevance chunks it receives unless blocked upstream. Your primary guardrail is the **retrieval-score threshold**:

1. Sweep candidate thresholds on `dev` (e.g., $0.05$ to $0.35$ in increments of $0.05$) and tabulate overall accuracy, answerable questions wrongly refused (false abstentions), and unanswerable questions correctly refused (true abstentions).
2. Select a threshold strictly on `dev` with an explicit risk-trade-off rationale: in a regulated NBFC assistant, **answering an unanswerable question (hallucinating/misinforming staff) is far worse than politely refusing an answerable one** (which merely prompts the employee to look up the document or ask compliance).
3. Evaluate the chosen threshold on `test`, explicitly inspecting any unanswerable questions that still slip past the threshold along with their top retrieval scores.

> [!warning] Fundamental Limit of Lexical Score Thresholds
> Why can *no* lexical retrieval-score threshold catch every unanswerable question cleanly? Because an out-of-scope question often shares heavy **domain vocabulary** with legitimate internal documents (for instance, asking about an unsupported financial product or an unrecorded future forecast like `FY26` while mentioning real Kaveri metrics like *"NPA"*, *"interest rate"*, or *"branches"*). High lexical overlap produces a high similarity score even though the actual answer does not exist in the text. Catching these requires an additional safeguard—such as an LLM or **NLI (Natural Language Inference)** entailment check (a classifier verifying whether the retrieved premise passages logically *entail* an answer to the question rather than merely sharing keywords), explicit out-of-range year checks, or mandatory human escalation.

- **Analytical Focus (Question 5):** Defend the chosen threshold, examine unanswerable queries that bypassed it and why they scored highly, explain why score thresholds alone are fundamentally insufficient, and recommend an additional safeguard.

### Step 6: Corporate AI Use Policy Audit and NIST AI RMF Mapping

Because Kaveri's own **AI Use Policy** (specifically its *Staff Assistant* section) is included right inside `documents.csv`, you audit your final thresholded pipeline quantitatively against all three mandatory corporate rules:

| Kaveri AI Use Policy Rule | Quantitative Audit Metric |
|---|---|
| **Rule 1:** Answers only from approved policy documents | Share of answers whose cited sources belong exclusively to the approved corpus ($100\%$ by construction in closed-corpus RAG) |
| **Rule 2:** Every answer must cite the document and section | Share of **non-refused** answers that carry at least one `doc_title – section` citation |
| **Rule 3:** If the documents do not contain the answer, the assistant must say so | Share of unanswerable questions correctly refused (evaluated on the `test` unanswerable subset) |

You then complete a governance mapping DataFrame (`Risk`, `NIST function`, `Control I would add`) covering at least four concrete risks—such as unanswerable-query slip-through, stale/wrong-year document retrieval, vocabulary drift on unseen staff queries, prompt injection via indexed documents, or lack of human escalation/audit logging—mapping each to **Govern**, **Map**, **Measure**, or **Manage**.

- **Analytical Focus (Question 6):** Determine whether the assistant satisfies all three rules of Kaveri's AI Use Policy; if any rule falls short (typically Rule 3 when high-overlap unanswerables breach the threshold), quantify the gap and specify what the Head of Compliance must be told before approving a pilot.

### Step 7: Executive Recommendation Memo to the Head of Compliance

You synthesize all quantitative evidence and governance analysis into a crisp $150\text{–}250$ word recommendation memo written in plain, jargon-free executive language for the Head of Compliance, covering four mandatory pillars:

1. Empirical retrieval and end-to-end accuracy numbers, explicitly calling out the weakest question types.
2. How the assistant handles missing information and an honest verdict on whether the score threshold alone is sufficient.
3. Concrete pre-pilot controls required (drawn from the NIST AI RMF mapping).
4. At least **two honest limitations** of the evaluation itself—for example, tiny sample size ($32$ total questions, with only ~$13$ answerable `dev` questions used for tuning), author bias (synthetic/curated questions rather than organic branch-staff logs), and stand-in model limitations (`stub_llm` cannot test real LLM fluency, synthesis, hallucination beyond retrieved sentences, or prompt-injection susceptibility).

### Optional Stretch Step and Reflection

The optional stretch step demonstrates that swapping in a real LLM leaves the surrounding RAG architecture (`answer_real`) completely unchanged—only replacing `stub_llm` with a `call_model(prompt)` API or local-model client (keeping API keys safely in environment variables, never hardcoded in notebooks). It prompts three critical production considerations:

1. What behavioral changes to expect versus `stub_llm` (greater fluency and multi-sentence synthesis, paired with non-determinism and risk of leaking pre-training memory).
2. How to verify the real model *stays grounded* (using `grade` alongside faithfulness/citation audits against the retrieved chunks).
3. **Indirect prompt injection risk:** Because retrieved chunks are injected straight into the prompt, a compromised or unvetted document containing embedded instructions could hijack a real LLM—whereas the deterministic `stub_llm` never executes instructions.

Finally, three open-ended reflection prompts push beyond notebook metrics toward real-world engineering judgment:
1. Identifying the hardest design decision in the lab and the exact evidence that settled it.
2. Identifying what must be validated before scaling a pipeline tuned on ~$13$ development questions to $13{,}000$ real staff queries (query distribution drift, latency, glossary maintenance, new fiscal-year onboarding, adversarial inputs).
3. Distinguishing governance controls that exist merely on paper from controls that must be **actively tested** (red-teaming prompt injection, testing refusal rates on fresh out-of-scope queries, verifying RBAC enforcement, and auditing citation accuracy).

Having engineered and audited a single institution's grounded generative assistant from the inside out, we are ready to zoom out in **Week 12 ("RegTech, Open Banking, and Embedded Finance")** from individual AI/ML model families to the institutional and regulatory ecosystem as a whole—exploring how technology automates compliance across Anti-Money Laundering (AML) and Know Your Customer (KYC) monitoring while Open Banking APIs and Embedded Finance fundamentally restructure how banking services are built and delivered.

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
**[Numerical Reasoning & Hallucination]**
- Define a bank's balance sheet (assets, liabilities, and equity) and explain why transformers struggle with precise numerical reasoning despite appearing capable on casual tasks.
- Define hallucination in the context of large language models and distinguish its consequences in ML research versus regulated financial liability and compliance.
- Identify and explain the three underlying mechanisms that cause LLMs to hallucinate.
- Give concrete examples of how hallucinations manifest in research, legal, coding, and multi-turn conversational workflows.

## 11.2 Retrieval-Augmented Generation (RAG) and Prompt Engineering

### Retrieval-Augmented Generation (RAG)
**[Definition & Step-by-Step Workflow]**
- Define Retrieval-Augmented Generation (RAG), contrast the financial meaning of *exposure* with its everyday meaning, and state the core knowledge limitations of standalone LLMs that RAG addresses.
- Trace step by step how a RAG system processes a user query from knowledge-base preparation through grounded generation.

**[Financial Services Value & Worked Application]**
- Explain the three major reasons RAG is essential for financial services deployments—covering proprietary credit policies and compliance manuals, live currency of filings and holdings, and regulatory auditability connected to interpretability.
- **Example: RAG in Wealth Management — Client Portfolio Sector Exposure.** A wealth management firm wants an assistant to help relationship managers answer client questions such as: *"What is my portfolio's current exposure to the healthcare sector, and what is our firm's latest view on it?"* Compare what happens when using a standalone general-purpose LLM versus a RAG-enabled system.

**[Chunking Granularity Trade-Off]**
- Analyze the chunk-size granularity trade-off in RAG systems—comparing the benefits and failure modes of oversized versus undersized chunks (including the role of financial footnotes and policy exception clauses)—and draw its conceptual parallel to sentiment analysis granularity.

### Prompt Engineering
**[Core Techniques & Pitfalls]**
- Define prompt engineering and clarify what it actually changes in a language model's behavior.
- Describe the four core practical prompt engineering techniques—specificity and context (including the roles of a human underwriter and the debt-to-income ratio), structured output formatting, few-shot prompting, and explicit uncertainty allowance paired with temperature control for financial reproducibility.
- Identify the common pitfall regarding prompt length versus prompt specificity.
- Distinguish the capital-markets meaning of *forward guidance* from everyday usage.
- **Example: Specificity and Criteria in Quarterly Earnings Summarisation.** An equity analyst uploads four quarterly earnings PDFs for a company and initially writes: *"Summarise these documents."* Diagnose why this prompt falls short of the analyst's actual goal, and formulate a rewritten prompt targeting quarter-wise performance comparison (as well as an analogous targeted prompt for a single earnings-call transcript).

**[Combining RAG with Prompt Engineering & Iterative Validation]**
- Explain how RAG and prompt engineering complement each other inside a complete financial application.
- **Example: Prompt Clinic — Engineering a Safe Customer Complaint Assistant for Meridian Bank.** Consider a fictional institution, Meridian Bank, building a generative assistant to draft replies to customer complaints. A junior engineer initially writes: *"Read this complaint and tell the customer what to do."* Diagnose what is missing from this draft prompt, and re-engineer it into a safe, policy-grounded, machine-readable prompt suitable for a bank.
- Explain why prompt engineering requires iterative validation and compare this discipline to predictive model validation.

## 11.3 Responsible AI Governance and Generative AI Use Cases in Finance

### Generative AI–Specific Risks
**[Novel Risk Vectors]**
- Define Model Risk Management (MRM) and model drift in banking, and identify and compare the three major risks introduced or amplified by generative AI beyond traditional predictive model risks: hallucination, data leakage, and prompt injection / jailbreaks.
- Explain why an unsupervised assistant advising a retail customer on mutual fund investments constitutes a regulatory breach, referencing fiduciary duty and suitability obligations.
- Explain how AI data leakage differs from traditional external cyberattacks, including everyday usage leakage (PII, MNPI, credentials, underwriting thresholds), RAG permission leakage, and over-privileged AI agents.
- Define prompt injection (and jailbreaking) and trace how an indirect attack could compromise an email-summarizing AI assistant.

**[Technical and Organizational Safeguards]**
- Describe four layered technical and organizational safeguards used to prevent data leakage and agent misuse in financial institutions.

### Core Pillars of Responsible Generative AI Governance
**[Proportionate Human Oversight & Auditability]**
- State the Principle of Proportionate Human Oversight and explain how oversight and legal accountability should scale across routine versus high-stakes financial outputs.
- List the four categories of documentation and logging required to make a generative AI deployment forensically auditable for financial regulators.

**[NIST AI Risk Management Framework & Vendor Risk]**
- Describe the four core functions of the NIST AI Risk Management Framework and map concrete financial generative AI practices to each function.
- Identify the key due-diligence dimensions of third-party LLM vendor risk—including data residency—and explain how this parallels cloud infrastructure governance.
- **Example: Residual Risk and Safeguards in a Loan-Policy RAG Assistant.** A bank deploys a customer-facing assistant that uses RAG over approved internal loan-policy documents to answer customer questions about loan eligibility and terms. Name one concrete thing that can still go wrong despite using RAG, and propose a concrete safeguard.

### Real-World Generative AI Use Cases in Financial Services
**[Flagship Applications & Triage]**
- Describe three major deployed generative AI use cases in financial services—document summarization (including equity research reports and investment/lending theses), customer-facing virtual assistants, and internal code assistance—specifying the roles of RAG, prompt engineering, and human oversight in each.
- **Example: Triaging Five Generative AI Use Cases at Meridian Bank.** Meridian Bank evaluates five candidate tasks for its generative assistant: (1) answering a customer asking *"What are your branch timings?"*; (2) generating an earnings-call summary for an investment analyst; (3) answering a customer asking *"Should I invest in ICICI Bluechip Fund?"*; (4) drafting a routine data pipeline job for an internal software engineer; and (5) telling a customer whether their loan application should be approved or declined. For each task, identify who sees the output, what goes wrong if the model errs, and the appropriate level of human oversight and guardrails.

### Evaluating Use-Case Appropriateness and Operational Habits
**[Evaluation Framework & Daily Discipline]**
- State the three-question framework for evaluating whether a proposed generative AI application is appropriate for its intended financial use case.
- Contrast operational good habits against bad habits for teams deploying generative AI in a regulated institution.

## 11.4 Experiential Learning: Ask the Annual Report — A Grounded Q&A Assistant

### Lab Scenario, Objectives, and Dataset Schema
**[Business Context & Data Design]**
- Define a non-banking finance company (NBFC), explain the structure of an annual report and Indian fiscal-year notation, and state the business scenario at Kaveri Finance Limited along with the three practical questions posed by the Head of Compliance.
- Describe the schema and role of the three lab datasets (`documents.csv`, `questions.csv`, and `glossary.csv`), including how undated policy documents and train/dev/test splits are structured.

### Provided Utilities and Deterministic Stand-In Models
**[Stand-In Generators & Lexical Helpers]**
- Define the NBFC financial health metrics encountered in the lab—advances, Non-Performing Assets (NPAs), Gross NPA, provisions, and Capital Adequacy Ratio (CRAR)—and explain how everyday staff terms map onto them.
- Compare the behavior and experimental purpose of `stub_llm` versus `stub_llm_no_context`.
- Explain the roles of the provided text and ranking helpers (`split_sentences`, `facts_in`, `content_words`, `years_in`, `rank_desc`).
- State the mathematical formulation of the BM25 inverse document frequency and chunk relevance score used in the lab, define each parameter and term, and analyze how term-frequency saturation and document-length normalization affect ranking on financial filings.

### Step-by-Step Pipeline Architecture and Tasks
**[Step 1 — Chunking, TF-IDF Retrieval, and Evaluation]**
- Define the chunking step size, cosine similarity scoring in `TfidfRetriever`, and the two retrieval evaluation metrics ($\text{Hit}@k$ and reciprocal rank / MRR), explaining the trade-offs of chunk overlap and what each metric evaluates.
- **Lab Task (Step 1 / Question 1):** Load `documents.csv`, `questions.csv`, and `glossary.csv`; implement `make_chunks(docs, size, overlap)`, `TfidfRetriever`, and `eval_retrieval(search_fn, questions, ks=(1, 3))`; evaluate the baseline (`size=2, overlap=0`) on `dev` overall and by question type. Identify which question types succeed and fail, and evaluate whether $\text{Hit}@1$ or $\text{Hit}@3$ is the more honest metric for an assistant showing only a few passages to a model.

**[Step 2 — Error Diagnosis]**
- **Lab Task (Step 2 / Question 2):** Inspect every `dev` question where baseline `hit@1` is `False`, reporting its type and the top-ranked chunk's document and section. Identify the two primary failure causes with one example question each, and explain why a document header reading `Annual Report FY2024-25` does not help a question mentioning `FY25`.

**[Step 3 — Ablation Study & Held-Out Reporting]**
- **Lab Task (Step 3 / Question 3):** Implement `expand_query(question)` and `make_search(index_texts, retriever, use_year_filter, use_glossary)` and compare baseline, title header, title + year label, year filter (preserving undated policy documents), glossary expansion, BM25, and combinations on `dev`. Select a final configuration using `dev` only, then report it alongside the baseline on `test`. Analyze whether BM25 outperformed TF-IDF, whether `dev` and `test` agree, and what remaining `test` failures indicate about hand-written glossary generalization.

**[Step 4 — End-to-End Grounded Answering]**
- **Lab Task (Step 4 / Question 4):** Implement `build_prompt(question, retrieved)`, `answer(question, search, k=3, threshold=0.0)`, and `grade(result, question_row)`. Evaluate (a) the final pipeline, (b) a naive baseline pipeline, and (c) `stub_llm_no_context` on `dev` and `test`. Compare all three systems, explain why fluent ungrounded errors are dangerous in compliance settings, identify the hardest question type, and analyze what a real LLM would add over the stand-in's two-sentence comparison rule.

**[Step 5 — Abstention Thresholding for Unanswerable Questions]**
- **Lab Task (Step 5 / Question 5):** Sweep retrieval-score thresholds on `dev`, tabulating overall accuracy, wrongly refused answerable questions, and correctly refused unanswerable questions. Choose a threshold strictly on `dev` by weighing the relative cost of the two error types, then evaluate on `test` and inspect any unanswerable questions that still receive an answer. Analyze why lexical retrieval scores may fail to separate unanswerable queries from answerable ones, evaluate whether a score threshold alone suffices, and propose an additional safeguard.

**[Step 6 — Corporate Policy Audit & NIST AI RMF Mapping]**
- **Lab Task (Step 6 / Question 6):** Audit the final thresholded pipeline against all three rules in the *Staff Assistant* section of Kaveri's AI Use Policy (approved-corpus sourcing, mandatory document-and-section citation on non-refused answers, and abstention on unanswerable `test` queries), and build a risk-to-control mapping table across at least four risks aligned to the NIST AI RMF functions. Assess policy compliance and specify what to report to the Head of Compliance before pilot approval.

**[Step 7 — Executive Recommendation Memo]**
- **Lab Task (Step 7):** Draft a concise, jargon-free recommendation memo to the Head of Compliance summarizing quantitative reliability and weak question types, abstention behavior and sufficiency of the safeguard, required pre-pilot controls from the NIST mapping, and at least two honest limitations of the evaluation.

**[Optional Stretch Step & Reflection]**
- **Lab Task (Stretch Step & Reflection):** Analyze what changes when replacing `stub_llm` with a real LLM via `call_model(prompt)` while keeping `answer_real` intact—specifically expected behavioral shifts, methods for verifying ongoing groundedness, and indirect prompt-injection risks from retrieved passages. Evaluate what additional checks are required before scaling a pipeline tuned on a small `dev` set to thousands of real staff queries, and identify which governance controls must be actively tested rather than merely documented.
