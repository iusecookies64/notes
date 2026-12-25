> [!info] Beginner-Friendly Lean Notes
> **What This Week Answers:** How do engineers adapt massive billion-parameter LLMs on ordinary GPUs, ground them in live private company data without hallucinating, and turn them into reliable tool-calling multi-agent systems?
> **Read Time:** ~10 min | **Full Detailed Notes:** [Open Original Note](<../../Trimester 4/Deep Learning/Week 12 - LLM Fine-Tuning, LoRA, RAG, and AI Agents.md>)

# The Big Picture: Breaking the Three Walls of Production LLMs

After pre-training (Week 6) and RLHF alignment (Week 11), an LLM writes fluently—yet shipping it in real companies immediately hits **three brick walls**:
1. **The Memory Wall:** Updating every weight in a billion-parameter model needs hundreds of gigabytes of GPU **VRAM** (video memory).
2. **Frozen Knowledge:** Base weights stop at a past training cutoff, know zero private company files, and **hallucinate** (invent confident-sounding fiction) when asked missing facts.
3. **Passive Text Loop:** A plain chat model cannot run a calculator, query a live SQL database, or call external APIs.

Week 12 tears down all three walls in order: **PEFT, LoRA, QLoRA & the Fine-Tuning Pipeline** (`12.1`–`12.2`) → **RAG & AI Agents** (`12.3`) → **Agentic RAG & Multi-Agent Orchestration** (`12.4`) → **Enterprise Production RAG (13-Layer Stack)** (`12.5`) → **PyTorch LoRA + ReAct Agent Lab** (`12.6`).

---

# 12.1 LLM Fine-Tuning & LoRA (Low-Rank Adaptation)

## Full Parameter Fine-Tuning vs. PEFT

- **Full Parameter Fine-Tuning:** Unfreezes 100% of layers (embeddings, Transformer blocks, and the final **language modeling head** projecting hidden states to vocabulary scores). Every weight needs memory for the weight itself, its gradient, and high-precision Adam optimizer states—scaling to hundreds of GBs of VRAM (impractical above **$7\text{B}$ parameters** without multi-GPU **model parallelism**). It offers the highest theoretical ceiling on huge proprietary datasets, yet risks **catastrophic forgetting** (overwriting general skills) and requires storing a separate massive model copy per task!
- **PEFT (Parameter-Efficient Fine-Tuning):** Freezes **$>99\%$** of pre-trained weights and trains only **$0.1\%\text{--}1\%$** of parameters—fitting on **$16\text{ GB}$ consumer GPUs**, retaining **$>95\%$** of full fine-tuning accuracy, preventing forgetting, and letting one frozen base serve many tiny swappable task add-ons!
  - *Three main PEFT families:* **LoRA** (parallel low-rank matrices), **Adapter Modules** (sequential bottleneck layers like $4096 \to 64 \to 4096$), and **Prompt/Prefix Tuning** (continuous learned virtual tokens).

| Criterion | Full Parameter Fine-Tuning | PEFT / LoRA *(Pragmatic Default!)* |
| :--- | :--- | :--- |
| **Parameters Updated** | $100\%$ of weights & biases | Typically $0.1\%\text{--}1\%$ |
| **Pre-Trained Knowledge** | Vulnerable to **catastrophic forgetting** | Protected (backbone frozen) |
| **Hardware Needed** | Hundreds of GBs VRAM; multi-GPU clusters ($>7\text{B}$) | Consumer/mid-tier GPU (down to $16\text{ GB}$ VRAM) |
| **Multi-Task Serving** | One full giant model copy per task | One frozen base + megabyte-sized swappable deltas |

## Low-Rank Adaptation (LoRA)

**Core intuition:** Fine-tuning updates $\Delta W$ live in a small, low-dimensional subspace—so instead of updating every entry of a giant $N \times M$ weight matrix $W_0$, factor $\Delta W$ into two thin trainable matrices $B \in \mathbb{R}^{N \times r}$ and $A \in \mathbb{R}^{r \times M}$ with tiny inner **matrix rank** $r \ll \min(N, M)$ *(term check: linear-algebraic matrix rank $r$, NOT retrieval reranking or RLHF preference ranking!)*:
$$
W' = W_0 + BA, \qquad h = W_0 x + BAx
$$

- **Massive Parameter Savings:** Full $\Delta W$ has $N \times M$ params; LoRA has only **$r(N + M)$**! On a $4096 \times 4096$ attention matrix ($\approx 16.8\text{M}$ params), $r = 8$ needs just $8(8192) = 65{,}536$ params (**$256\times$ fewer**, $>99.6\%$ saved!). On $175\text{B}$ GPT-3, LoRA cuts trainable params **$\sim 10{,}000\times$** (to $\sim 37\text{M}$) and training VRAM **$\sim 3\times$**.
- **Where It Attaches:** Attached **in parallel** alongside frozen self-attention **Query ($Q$)** and **Value ($V$)** projections (optionally MLP)—never increases network depth!
- **Asymmetric Initialization (Classic Exam Question!):** Set **$B = \mathbf{0}$** and **$A =$ random Gaussian**.
  - *Why?* Both random injects garbage noise at step $0$; both zero kills all gradients ($\nabla_B \propto (Ax)^\top$, $\nabla_A \propto B^\top$). Setting $B = \mathbf{0}$ starts at exact $W' = W_0$ on step $0$, while random $A$ gives $B$ non-zero gradients right away!
- **Zero Extra Inference Latency:** After training, merge offline into one matrix $W' = W_0 + BA$ $\to$ **$0\text{ ms}$ extra latency**! *(Contrast with **classic sequential adapters**, which sit between Transformer layers, deepen the compute graph, and add permanent latency to every request!)*

---

# 12.2 QLoRA, Prompt/Prefix Tuning & the 3-Stage Fine-Tuning Pipeline

PEFT methods fall into three structural families: **Additive** (sequential bottleneck adapters), **Reparameterization** (LoRA — merges back to $W'$), and **Selective** (unfreeze only biases or top layers).

## Prompt/Prefix Tuning vs. QLoRA

- **Prompt Tuning & Prefix Tuning:** Keep all model weights frozen and optimize continuous **virtual tokens** (**soft prompts** in $\mathbb{R}^d$) instead of human-typed discrete words. **Prompt Tuning** prepends them at the **input layer only** (smallest footprint); **Prefix Tuning** injects learned attention keys/values at **every Transformer layer**. *Catch:* both are significantly less expressive than LoRA on complex tasks—best for ultra-lightweight, tight-VRAM jobs.
- **QLoRA (Quantized LoRA):** Even with LoRA, simply loading a $70\text{B}$ model in 16-bit costs $140\text{ GB}$ VRAM (and full fine-tuning at ~12 bytes/param costs **$\sim 840\text{ GB}$**!). **QLoRA** decouples storage precision from math precision:
  1. **Frozen Base in $4$-Bit NormalFloat (`NF4`):** Since neural weights cluster around zero like a bell curve, `NF4` places its $16$ levels ($2^4$) along normal quantiles—packing high precision near zero! Blocks dequantize on the fly to 16-bit during matrix math and return to 4-bit storage.
  2. **Trainable LoRA Adapters in $16$-Bit:** Keeps tiny $A, B$ in 16-bit so small gradient steps don't round to zero.
  3. **Payoff on $70\text{B}$ scale:** Slashes VRAM from **$\sim 840\text{ GB} \to \sim 46\text{ GB}$** ($>10\times$ cut, fitting single-GPU / high-end consumer setups like RTX 4090)!

| Strategy | When to Pick It |
| :--- | :--- |
| **LoRA** | **Default choice** — near full quality, low compute, **$0\text{ ms}$** latency after merging. |
| **QLoRA** | **Hardware-capped huge models ($70\text{B}+$)** — fits single GPU via $4$-bit `NF4` base + $16$-bit adapters. |
| **Prompt / Prefix Tuning** | **Ultra-lightweight tasks** with tight memory and simple complexity. |
| **Full Fine-Tuning** | **Max precision ceiling** when you own huge clean data + multi-GPU clusters. |

## End-to-End 3-Stage Fine-Tuning Pipeline

1. **Stage 1 — Dataset Prep (Quality Beats Volume!):** Format clean, deduplicated `(instruction, context, output)` triples as **JSONL** (one JSON object per line for line-by-line streaming and worker sharding). Pipeline: `Raw Data` $\to$ `Tokenization` $\to$ `Instruction Formatting` (consistent **prompt template**) $\to$ `Padded Batches`.
   > [!warning] Train–Inference Formatting Mismatch
   > Changing your prompt template between training and deployment (e.g., skipping a system prompt during training but adding one live) wrecks output quality even when loss converged! (We see this exact bug happen in Lab `12.6`!)
2. **Stage 2 — Supervised Fine-Tuning (SFT):** Minimizes next-token cross-entropy to steer the model's style, domain, or output schema.
3. **Stage 3 — Evaluation:** Never trust training loss alone! Combine a **held-out validation set**, **train vs. val loss curves** (train dropping while val rises = **overfitting** $\to$ stop early!), and **qualitative human review**.

---

# 12.3 RAG (Retrieval-Augmented Generation) & AI Agents

*(Watch the 4 meanings of **memory** in this week: GPU **VRAM**, neural **parametric memory** in weights, external **non-parametric** document stores, and multi-turn **agent state**!)*

> [!note] Fine-Tuning vs. RAG (Golden Rule!)
> **Fine-tuning changes how the model *behaves*** (tone, JSON schema, domain reasoning). **RAG changes what the model *knows*** (live, private, source-grounded facts with verifiable citations—zero retraining!). Production apps often combine both.

## How RAG Works: Offline Indexing + Online Querying

1. **Offline Indexing Pipeline (4 stages, run once + on doc updates):**
   - **Ingest:** Load PDFs, CSVs, SQL, or Notion via LangChain loaders into `Document` objects + metadata.
   - **Split (Chunking):** `RecursiveCharacterTextSplitter` (baseline `chunk_size=1000`, `chunk_overlap=200`) splits along natural breaks (`\n\n`, `\n`, spaces). The **$200$-char overlap** prevents slicing a key clause in half across chunk boundaries!
   - **Embed:** Map each chunk into a dense semantic vector (`text-embedding-ada-002` or Sentence Transformers).
   - **Store:** Index vectors + chunks + metadata in a **vector database** (**Pinecone**, **Chroma**, **FAISS**, **Weaviate**).
2. **Online Query-Time Pipeline (3 stages, millisecond latency):**
   - **Retrieve:** Embed the user's question and fetch the **top-$k$** nearest chunks (e.g., `k=4`—too small misses facts, too big adds clutter).
   - **Augment:** Stuff the top-$k$ chunks + question into a grounded prompt.
   - **Generate:** Use **`temperature=0`** (deterministic greedy decoding, zero sampling randomness) and `return_source_documents=True` (in LangChain `RetrievalQA`) for auditable citations!

## AI Agents: Giving LLMs Hands and a Control Loop

Standard RAG is a passive one-shot lookup. An **LLM-powered AI Agent** wraps an LLM inside an autonomous software control loop *(distinct from Week 11 RL agents trained via reward weight updates!)*:
- **PEAS Framework** (prevents scope creep): **P**erformance measure (e.g., accurate policy-compliant refunds), **E**nvironment (support portal + order DB), **A**ctuators (refund APIs, code execution, replies), **S**ensors (user prompts, DB query outputs).
- **Four capabilities upgrading rigid `if-then` reflex bots:** **Goal Decomposition**, **Planning**, **Tool Use**, and **Self-Correction** (removing any one turns it back into a rigid script!).
- **The Core Loop — Observe $\to$ Reason $\to$ Act $\to$ Refine:** Example: *"What should I wear in Tokyo today?"* $\to$ Observes query $\to$ Reasons weather isn't in weights $\to$ Acts by calling `get_weather('Tokyo')` $\to$ Refines on `"Sunny, 22°C"` $\to$ grounded outfit reply!
- **Enterprise Java Engineering — Google ADK (Agent Development Kit):** Built for Java-heavy banking/**ERP** (*Enterprise Resource Planning*) stacks, offering Java-native workflows, sequential/parallel/loop multi-agent patterns, built-in memory + **guardrails** (runtime safety limits), and **MCP** tool discovery.

---

# 12.4 Agentic RAG & Multi-Agent Orchestration (MAS)

## Agentic RAG: Smart Dynamic Retrieval

Static single-shot RAG blindly queries one vector store every time. **Agentic RAG** puts an LLM decision layer in charge across a **5-stage closed loop**:
1. **Query Input** $\to$ 2. **Router & Planner** (splits complex **multi-hop** queries where Step 2 depends on Step 1) $\to$ 3. **Multi-Source Tools** (**vector DB** for unstructured manuals/SLAs, **SQL** for exact revenue/refund tables, **live web search** for current news) $\to$ 4. **`Evaluator` (Self-Correction Gate)** $\to$ 5. **Synthesizer** (cited final answer).

*Concrete multi-hop example:* *"Did Q3 refunds exceed our updated 2025 enterprise SLA?"* The Router queries SQL (Q3 rate) + Vector DB (SLA text). If vector search returns an outdated 2023 SLA, the **Evaluator** catches the date mismatch and loops back (**iterative return path**) to re-query for 2025 before synthesizing!

> [!note] Intelligence Lives in the Workflow
> Assign cost-appropriate specialist models to **planner**, **evaluator**, and **generator** roles. Reserve **Agentic RAG** for multi-hop, multi-source queries needing high precision; stick to **static RAG** for fast, single-source lookups!

## Multi-Agent Systems (MAS) & Four Orchestration Patterns

Guided by four agency principles (**intentionality, forethought, self-reactiveness, self-reflectiveness**), a **MAS** splits work across specialized agents—fixing **three single-agent bottlenecks**:
1. **Context Pollution** (stuffed prompts ruin attention) $\to$ **isolated context windows**.
2. **Expertise Mismatch** (one generalist fails at everything) $\to$ **specialist roles** (e.g., Orchestrator + Coder + Researcher + Reviewer + Aggregation).
3. **Sequential Latency** (linear bottlenecks) $\to$ **parallel execution**.

| Orchestration Pattern | Shape | How It Works | Best Use & Trade-Off |
| :--- | :---: | :--- | :--- |
| **Prompt Chaining** | Line | Fixed linear sequence with **quality gates** | Predictable & easy to debug — **always start here!** |
| **Routing** | Switch | Front classifier sends input to 1 specialist | Clean specialization (e.g., billing vs. tech support) |
| **Parallelization** | Fan | Runs multiple agents concurrently & merges | Cuts wall-clock time (e.g., Legal + Financial contract audit) |
| **Orchestrator–Workers** | Hub | Central LLM plans & delegates dynamically | Max flexibility for open-ended tasks, **highest complexity** |

> [!warning] Escalate Deliberately & Know Your Protocols!
> Start with **Prompt Chaining** before escalating to Orchestrator–Workers. At enterprise scale, the **control plane** relies on three pillars:
> - **State Management & Checkpointing** (**LangGraph** / LangChain): saves state after each node for crash recovery & human approval.
> - **MCP (Model Context Protocol):** Open standard for **`Agent <-> Tools`**.
> - **A2A (Agent-to-Agent Protocol):** Open standard for **`Agent <-> Agent`** peer handoffs.
> *(Memory hook: **MCP = Agent-to-Tools; A2A = Agent-to-Agent!**)*

---

# 12.5 Enterprise Production RAG: The 13-Layer Stack

Generic chatbots fail in enterprises via **missing domain context**, **legal/operational hallucination liability**, and **context-window cost limits**. Production indexing requires overlapping chunks, vector stores like Pinecone/Weaviate/**`pgvector`** (PostgreSQL vector extension), the **exact same embedding model** offline and online (else incompatible spaces!), and **cosine similarity** scoring:
$$
\cos(\theta) = \frac{u \cdot v}{\|u\|\|v\|}
$$
*(Dividing by lengths $\|u\|\|v\|$ removes magnitude bias so passage length doesn't skew ranking!)*

**Three Critical Defensive Layers of the 13-Layer Production RAG Stack:**
1. **Data Governance (Retrieval-Time RBAC!):** Enforce **RBAC** (Role-Based Access Control) **at retrieval time, NEVER display time!** Filtering *after* generation lets restricted chunks (e.g., executive payroll) enter the prompt where they can leak via paraphrasing.
2. **Retrieval Quality (Fixing Exact-Match Blind Spots):** Dense embeddings miss exact SKUs or error codes (`ERR-4092`). Stack three upgrades: **Hybrid Search** (dense semantic + sparse keyword), **Metadata Filtering** (date/version/dept), and **Cross-Encoder Reranking** (feeds top `(query, chunk)` pairs jointly for precision re-scoring).
3. **Security & Compliance:** Automated **PII** (Personally Identifiable Information) redaction, **prompt injection defenses**, and **immutable audit logs**.

*Living-System Ops:* Sustain quality with continuous monitoring, **HITL** (Human-in-the-Loop) review, automated **RAGAS** (*RAG Assessment*) faithfulness/relevance suites, and regression tests!

---

# 12.6 PyTorch Lab Snapshot: LoRA + ReAct Tool-Calling Agent

The Week 12 lab (`Module_12_EL_.ipynb`) fine-tunes `SmolLM2-135M-Instruct` ($135\text{M}$ params) with Hugging Face `peft` and wraps it in a **ReAct** (*Reason + Act*) loop:
- **LoRA & Training Setup:** `LoraConfig(r=8, lora_alpha=16, target_modules=["q_proj", "v_proj"], lora_dropout=0.05, bias="none", task_type="CAUSAL_LM")` ($\alpha/r = 2$ scaling, $<1\%$ trainable params). Formats samples in **ChatML** (`<|im_start|>...`), aliases `pad_token = eos_token`, pads dynamically via `DataCollatorForSeq2Seq(pad_to_multiple_of=8)` with **`-100` label masking** (ignored by cross-entropy), passes only `p.requires_grad` to `AdamW` (`lr=3e-4`), and includes GPU hooks (`allow_tf32`, `sdpa`, mixed-precision `autocast` + `GradScaler`).
- **Safe Tools & ReAct Loop (`run_agent`):** `TOOL_REGISTRY` holds `get_weather` and `calculator` (sanitizes input with regex whitelist `[^0-9+\-*/().]` before `eval()` to block arbitrary code execution!). Greedy decoding (`do_sample=False`), regex parses `ACTION: tool_name(param='value')`, executes tool, and appends `OBSERVATION:` for up to `max_steps=3`.

> [!warning] Diagnostic Lesson from the Executed Lab Output!
> Loss fell steadily (`3.3036 -> 3.2601 -> 3.2133`), proving LoRA gradients worked—**YET** on `"What is 45 multiplied by 12?"` the model hallucinated `12 = 2 × 12` instead of calling `calculator`! **Two root causes:**
> 1. **Too few updates:** 2 samples with `batch_size=2` for 3 epochs = only **$3$ total gradient steps**!
> 2. **Train–Inference Formatting Mismatch:** Training skipped `SYSTEM_PROMPT`, while `run_agent` prepended it!

---

# Quick Exam Cheat Sheet

## Plain-English Word List

| Term | Simple Meaning |
| :--- | :--- |
| **PEFT & LoRA** | Freeze $>99\%$ of base weights; learn thin parallel $BA$ updates ($r \ll N, M$) on $Q, V$ with **$0\text{ ms}$ merged latency**. |
| **Asymmetric Init ($B=0$, $A \sim \mathcal{N}$)** | Starts step $0$ at exact $W_0$ while ensuring non-zero backward gradients immediately. |
| **QLoRA & `NF4`** | Stores frozen base in $4$-bit bell-curve quantiles (`NF4`) + trains $16$-bit adapters (cuts $70\text{B}$ VRAM $840\text{ GB} \to 46\text{ GB}$). |
| **Prompt vs. Prefix Tuning** | Learned continuous virtual tokens at **input layer only** vs. **every Transformer layer** (lighter, less expressive than LoRA). |
| **RAG (Offline + Online)** | Ingest/Chunk(overlap)/Embed/Store offline; Retrieve top-$k$ (cosine sim) + Augment + Generate (`temp=0`) online. |
| **PEAS & ReAct Loop** | Performance, Environment, Actuators, Sensors / continuous **Observe $\to$ Reason $\to$ Act $\to$ Refine** tool loop. |
| **Agentic RAG** | 5-stage loop (Router $\to$ Vector/SQL/Web $\to$ **Evaluator self-correction gate** $\to$ Synthesizer) for multi-hop queries. |
| **MAS Patterns** | Prompt Chaining (Line — start here!) $\to$ Routing (Switch) $\to$ Parallelization (Fan) $\to$ Orchestrator–Workers (Hub). |
| **MCP vs. A2A** | Open protocols: **MCP** connects `Agent <-> Tools`; **A2A** connects `Agent <-> Agent`. |
| **Retrieval-Time RBAC / Hybrid / Rerank** | Block unauthorized docs *before* prompt entry; mix dense+keyword search; re-score pairs with a **cross-encoder**. |

## How to Answer Typical Subjective Exam Questions

1. **"Explain how LoRA works, its parameter math, asymmetric initialization, and how QLoRA extends it."** — Write $W' = W_0 + BA$ on $Q, V$; show $4096\times4096$ ($16.8\text{M}$) drops to $8(8192)=65{,}536$ ($256\times$ cut) and offline merging gives **$0\text{ ms}$** latency (unlike sequential adapters). Explain why $B=0$ + Gaussian $A$ beats both-random and both-zero. Show **QLoRA** ($4$-bit `NF4` frozen base + $16$-bit adapters) drops $70\text{B}$ VRAM from $\sim 840\text{ GB} \to \sim 46\text{ GB}$.
2. **"When should you use Fine-Tuning vs. RAG, and how does the end-to-end RAG pipeline work?"** — State the golden rule: fine-tuning changes **behavior**, RAG changes **knowledge** (live, private, citable). Walk through offline indexing (Ingest $\to$ recursive overlapping chunks to avoid slicing clauses $\to$ Embed $\to$ Vector DB) and online querying (same embedding model $\to$ top-$k$ cosine similarity $\to$ `temperature=0` grounded generation with source documents).
3. **"Compare static RAG, Agentic RAG, and Multi-Agent Systems (MAS)."** — Static RAG blindly searches once. **Agentic RAG** adds a 5-stage Router + multi-store tools (Vector/SQL/Web) + **Evaluator self-correction loop** (2023 vs. 2025 SLA example). **MAS** solves single-agent context pollution, expertise mismatch, and sequential latency using Prompt Chaining (start simple!), Routing, Parallelization, or Orchestrator–Workers, governed by checkpointing, **MCP** (tools), and **A2A** (agents).
4. **"What separates a prototype RAG chatbot from an enterprise 13-layer production RAG system?"** — Detail the 3 critical pillars: **Data Governance** (**retrieval-time RBAC** so payroll/secrets never reach the prompt), **Retrieval Quality** (**hybrid search** for exact SKUs/error codes + **metadata filtering** + **cross-encoder reranking**), and **Security/Ops** (PII redaction, prompt injection defense, immutable audit logs, HITL, **RAGAS**).
5. **"Diagnose what happened in the Week 12 LoRA + ReAct lab when querying `45 * 12`."** — Summarize setup (`SmolLM2-135M`, LoRA $r=8, \alpha=16$ on `q_proj`/`v_proj`, `-100` label masking, sanitized regex `calculator`). Explain that despite falling loss (`3.30 -> 3.21`), the model hallucinated arithmetic due to **(1) only 3 gradient steps** and **(2) train–inference formatting mismatch** (omitting `SYSTEM_PROMPT` in training).
