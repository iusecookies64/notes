> [!info] Lean Exam Briefing
> **The Big Picture:** Week 12 tackles the three barriers between a pre-trained LLM and a real production system—the GPU memory wall, stale/private knowledge, and a passive text-only loop—by moving outward from lightweight weight adaptation (LoRA/QLoRA) to live knowledge grounding (RAG) and autonomous tool-using workflows (Agents & MAS).
> **Read Time:** ~7 min | **Full Deep-Dive:** [Open Original Note](<../../Trimester 4/Deep Learning/Week 12 - LLM Fine-Tuning, LoRA, RAG, and AI Agents.md>)

# The Big Picture: What This Week Is Really About

Imagine you just finished pre-training and RLHF-aligning a brilliant LLM. You hand it to an engineering team to put into production, and within an hour they hit **three hard walls**:

1. **The Memory Wall:** Updating billions of weights with full fine-tuning demands hundreds of gigabytes of GPU video memory (**VRAM**) for weights, gradients, and optimizer states.
2. **Static Parametric Knowledge:** The model's brain freezes at its training cut-off date, knows nothing about private company data, and confidently hallucinates missing facts.
3. **The Passive Text Loop:** By itself, the model can only read text and spit out text—it cannot run exact arithmetic, query a live database, or call an API.

Week 12 is a clean, three-act rescue mission for those exact three problems. First (**12.1–12.2**), we stay *inside* the weights and beat the memory wall using **Parameter-Efficient Fine-Tuning (PEFT)**—specifically **LoRA**, **Prompt/Prefix Tuning**, and **QLoRA**—wired into a disciplined fine-tuning pipeline. Next (**12.3–12.4**), we step *outside* the weights: **RAG** plugs the model into live, verified documents, and **AI Agents** wrap it in a tool-calling control loop that scales into **Agentic RAG** and **Multi-Agent Systems (MAS)**. Finally (**12.5–12.6**), we harden RAG for governed enterprise deployment and tie everything together in a PyTorch LoRA + tool-calling agent lab—complete with a classic real-world failure mode that makes the theory click.

---

# 12.1 LLM Fine-Tuning and LoRA

A pre-trained LLM speaks fluently, but it does not naturally follow narrow domain rules or strict output schemas. To specialize it, you either update *every* parameter in the network or freeze the backbone and steer it with a tiny set of new parameters.

## Full Fine-Tuning vs. PEFT

In **full parameter fine-tuning**, every layer is unfrozen (`requires_grad = True`) and updated via backpropagation, including the final **language modeling head** that maps hidden states to vocabulary logits. That gives the highest theoretical accuracy ceiling when you have massive clean datasets and a cluster—but every trainable weight carries its own gradient and optimizer states (like Adam's $32$-bit moments and master weights), so training eats vastly more VRAM than inference. Above roughly **$7\text{B}$ parameters**, full fine-tuning becomes infeasible without multi-GPU clusters and **model parallelism**. Worse, shifting all pre-trained weights on a narrow dataset triggers **catastrophic forgetting**, overwriting general reasoning skills.

**PEFT** flips the philosophy: treat the pre-trained LLM as a locked foundation of general language ability and train only a tiny steering subspace—typically **$0.1\%$ to $1\%$** of parameters. That drops memory requirements down to consumer GPUs (as low as **$16\text{ GB}$ VRAM**) while routinely keeping **$>95\%$** of full fine-tuning accuracy.

| Criterion | Full Parameter Fine-Tuning | PEFT / LoRA |
| :--- | :--- | :--- |
| **Parameters Updated** | $100\%$ of weights and biases | $0.1\%$ to $1\%$ (compact modules) |
| **Pre-Trained Knowledge** | Vulnerable to catastrophic forgetting | Preserved in frozen backbone |
| **Hardware & Cost** | Hundreds of GBs VRAM; cluster-scale above $7\text{B}$ | Consumer/mid-tier GPUs (down to $16\text{ GB}$) |
| **Multi-Task Serving** | One full model copy per task | One shared base model + tiny swappable deltas |
| **Best Fit** | Max precision, huge proprietary data, clusters | Pragmatic default: rapid adaptation, limited GPUs |

Three PEFT families dominate: **LoRA** (parallel low-rank matrices beside frozen weights), **Classic Adapter Modules** (sequential bottleneck layers—e.g., $4096 \to 64 \to 4096$—placed *between* Transformer blocks), and **Prompt/Prefix Tuning** (learned continuous virtual tokens).

## How LoRA Actually Works

LoRA rests on a single beautiful empirical observation: **fine-tuning weight updates $\Delta W$ live in a low-dimensional intrinsic subspace.** You do not need to tweak every coordinate of an $N \times M$ weight matrix to steer an already-smart model. Instead, **Low-Rank Adaptation (LoRA)** freezes $W_0$ and learns two skinny matrices $B \in \mathbb{R}^{N \times r}$ and $A \in \mathbb{R}^{r \times M}$ (with rank $r \ll \min(N, M)$) running as a parallel bypass branch:

$$
W' = W_0 + BA
$$

In plain English, this says the adapted weight is just the untouched original matrix plus a lightweight low-rank correction formed by shrinking the input down to a tiny bottleneck of size $r$ (via $A$) and expanding it back out (via $B$). Because the update uses $r(N + M)$ parameters instead of $N \times M$, a $4096 \times 4096$ attention matrix ($\approx 16.8\text{M}$ weights) drops to **$65{,}536$ parameters** at $r = 8$—a **$256\times$ cut** ($>99.6\%$ fewer). Across typical ranks $r \in [4, 16]$, per-layer reductions routinely hit **$100\times$ to $1000\times$**.

Standard LoRA attaches these parallel bypasses onto the Transformer self-attention **Query ($Q$)** and **Value ($V$)** projections (steering what attends to what and what content gets passed along), optionally adding MLP layers for extra capacity. That brings two huge engineering perks:

- **Asymmetric Initialization Keeps Step Zero Safe:** You cannot initialize both $A$ and $B$ randomly (that injects noise into the pre-trained model at step $0$), and you cannot initialize both to zero (gradients vanish identically and training never starts). LoRA sets **$B = \mathbf{0}$** and **$A$ to random Gaussian noise**. At step $0$, $\Delta W = \mathbf{0}$ so you start from the exact pre-trained baseline, while non-zero $A$ immediately unlocks gradient flow into $B$—and then $A$.
- **Zero Extra Inference Latency via Merging:** On the $175\text{B}$-parameter GPT-3 benchmark, LoRA slashes trainable parameters by **$\sim 10{,}000\times$** (down to $\sim 37\text{M}$) and training VRAM by **$\sim 3\times$**. Better yet, once training finishes, you bake $BA$ directly into $W_0$ offline to form one merged matrix $W'$. Unlike classic sequential adapters (`Layer -> Adapter -> Layer`), which deepen the compute graph and add runtime delay to every forward pass, merged LoRA adds **$0\text{ ms}$ of inference latency**.

> [!note] Vocabulary Watchout: "Rank" and "Adapter"
> In LoRA, **rank** $r$ means linear-algebraic matrix bottleneck size—nothing to do with retrieval **reranking** (12.5) or RLHF preference ranking (Week 11). Likewise, **adapter** originally meant a sequential bottleneck layer, though modern practitioners casually call a saved LoRA $(A, B)$ delta a "LoRA adapter."

---

# 12.2 Advanced PEFT (QLoRA) and the Fine-Tuning Pipeline

LoRA eliminates gradients and optimizer states for frozen weights—so problem solved, right? Not quite. At **$70\text{B}$ parameters**, full fine-tuning takes roughly **$840\text{ GB}$ VRAM** ($\sim 12\text{ bytes}$/parameter). Even with LoRA, *merely loading* the frozen $16$-bit base weights ($2\text{ bytes}$/parameter) eats **$140\text{ GB}$** before a single training batch arrives!

## The PEFT Taxonomy and Virtual Tokens

Stepping back, PEFT splits into three structural families: **Additive** (insert new sequential bottleneck layers), **Reparameterization** (factorize weight updates during training and merge back, like LoRA), and **Selective** (add zero new parameters; unfreeze only a small slice like biases or top layers).

One ultra-lightweight idea skips modifying weight matrices altogether by optimizing **soft prompts**—continuous, learnable **virtual tokens** in vector space (unlike human-written discrete text prompts):

- **Prompt Tuning** prepends virtual tokens *only* at the **input layer** (smallest possible footprint).
- **Prefix Tuning** injects virtual prefix vectors into attention keys and values at **every Transformer layer** (tighter layer-by-layer control).

> [!warning] Expressiveness Trade-Off
> Prompt and prefix tuning are ultra-lightweight, but significantly less expressive than LoRA or adapters on complex tasks. Save them for simple tasks under extreme memory budgets.

## QLoRA: Shrinking the Frozen Backbone

To run LoRA on a $70\text{B}+$ model using a single GPU, **QLoRA** decouples *storage precision* from *compute precision*:

1. **Frozen Base in $4$-bit `NF4` (NormalFloat):** A $4$-bit format gives only $16$ discrete levels. Because pre-trained weights cluster near zero in a normal distribution, uniform spacing wastes bins in the empty tails. **`NF4`** places its $16$ levels along equal-probability quantiles of a standard normal distribution, giving crisp resolution near zero. Each frozen block is dequantized on the fly to $16$-bit for exact math, then discarded back to $4$-bit storage.
2. **Trainable Adapters in $16$-bit:** Because $A$ and $B$ make up $<0.1\%$ of parameters, keeping them in $16$-bit prevents tiny gradient updates from rounding away to zero while costing almost zero memory.

The payoff at **$70\text{B}$ scale** is dramatic: static weights plunge from $\sim 140\text{ GB}$ to $\sim 35\text{ GB}$ ($0.5\text{ bytes}$/parameter), bringing *total* training VRAM down from $\sim 840\text{ GB}$ (full fine-tuning) to **$\sim 46\text{ GB}$**—over a **$10\times$ reduction** that fits on a single high-end GPU setup (such as an RTX 4090).

| Strategy | Structural Family | Best-Fit Scenario |
| :--- | :--- | :--- |
| **LoRA** | Reparameterization | Default choice: near full FT quality, $0\text{ ms}$ merged latency |
| **QLoRA** | Reparameterization + Quantization | Hardware-constrained large models ($70\text{B}+$ on one GPU) |
| **Prompt / Prefix Tuning** | Continuous virtual tokens | Simple tasks under extreme memory limits |
| **Full Fine-Tuning** | Full parameter update | Max accuracy ceiling on large datasets with GPU clusters |

## The Three-Stage Fine-Tuning Pipeline

Having LoRA or QLoRA means nothing without clean data and disciplined checks. The practical pipeline runs in three stages:

1. **Dataset Preparation:** Clean, diverse data beats noisy volume every time. Format records as **`(instruction, context, output)`** triples serialized in **JSONL** (one independent JSON object per line, ideal for streaming and sharding at scale). From raw data, tokenize into subword IDs, wrap in a **prompt template** with consistent role/boundary markers, and pack into fixed-shape **training batches**.
2. **Training Loop (SFT):** Unlike unsupervised pre-training or RLHF reward optimization, **Supervised Fine-Tuning (SFT)** minimizes next-token **cross-entropy loss** over curated examples to steer the model's output distribution toward your target style, domain, or schema.
3. **Evaluation:** Never trust training loss alone. Combine a **held-out validation set**, **quantitative metrics & loss curves** (training loss falling while validation loss plateaus or rises screams **overfitting**), and **qualitative human review** for tone, coherence, and edge cases.

> [!warning] The Silent Killer: Train–Inference Formatting Mismatch
> Changing the prompt template between training and deployment—such as leaving out a system prompt during training and adding one at inference—can tank performance even when loss converged nicely. Keep template formatting identical across both (and watch it bite us in Section 12.6!).

---

# 12.3 RAG and AI Agents

Now our memory wall is cracked—but remember the module's four distinct meanings of **memory**: GPU VRAM, **parametric memory** (knowledge baked into weights), **non-parametric external stores** (document databases), and **conversational/agent state**. Fine-tuning only edits parametric memory. It still leaves the model blind to private or brand-new facts, prone to fluent **hallucination**, and trapped in a passive text-only loop. **RAG** fixes what the model *knows*; **AI Agents** fix what the model can *do*.

## Retrieval-Augmented Generation (RAG)

Causal LMs predict statistically plausible next tokens—they do not look up a fact table. **RAG** keeps LLM weights untouched and anchors generation via **grounding**: dynamically pulling verified external passages at query time and pasting them into the prompt so the model can cite real sources.

> [!summary] The Golden Rule: Fine-Tuning vs. RAG
> **Fine-tuning changes how the model *behaves*** (tone, format, domain reasoning). **RAG changes what the model *knows*** (live, private, auditable facts). Production systems routinely combine both.

To avoid scanning every document on every question, RAG splits into two pipelines:

- **Offline Indexing (run once & on updates):** (1) **Ingest** PDFs, web pages, Notion, SQL, or CSVs into `Document` objects with metadata; (2) **Split** long text into overlapping chunks (e.g., LangChain's `RecursiveCharacterTextSplitter` with `chunk_size=1000`, `chunk_overlap=200` so a policy clause straddling character $950$–$1050$ stays intact in Chunk 2); (3) **Embed** each chunk into a dense semantic vector (e.g., `text-embedding-ada-002` or Sentence Transformers); and (4) **Store** in a vector database (**Pinecone**, **Chroma**, **FAISS**, or **Weaviate**).
- **Online Querying (millisecond runtime):** Embed the user query, **retrieve** the **top-$k$** closest chunks (baseline `k=4`: too small misses facts, too large adds distractors), **augment** the prompt with those chunks, and **generate** using **`temperature=0`** for deterministic greedy decoding.

In the worked LangChain example (querying a company refund policy from Chroma), `ChatOpenAI(model_name="gpt-4", temperature=0)` pairs with `vectorstore.as_retriever(search_kwargs={"k": 4})` inside `RetrievalQA.from_chain_type(..., return_source_documents=True)`. Returning `source_documents` alongside the answer is what delivers verifiable citations. Overall, RAG buys **zero retraining overhead**, **lower hallucination with citations**, **full modularity**, and **real-time updates** by re-indexing.

## AI Agents: Turning a Chatbot Into a Doer

Standard RAG is still a one-shot pass: fetch once, answer once. It cannot run a calculation, check a live API, or recover from a bad search. Wrapping the LLM in an autonomous control loop creates an **LLM-powered AI agent**—importantly *not* a Week 11 RL policy $\pi_\theta(a \mid s)$ trained via rewards in an MDP, but a runtime software loop driven by a frozen LLM reasoning over tool outputs.

Before coding any agent, classical AI defines its boundary with **PEAS** to prevent scope creep: **Performance Measure ($P$)** (what counts as success—e.g., accurate, policy-compliant refund), **Environment ($E$)** (support portal & order DB), **Actuators ($A$)** (refund API calls & replies), and **Sensors ($S$)** (user messages & DB query outputs).

Unlike brittle `if–then` **rule-based reflex agents**, an LLM agent relies on four interdependent superpowers (remove any one and it collapses back into a static script): **Goal Decomposition**, **Planning**, **Tool Use**, and **Self-Correction**. At runtime it loops continuously through **Observe $\to$ Reason $\to$ Act $\to$ Refine**: read the query/state, decide which tool is needed (e.g., `get_weather(location='Tokyo')`), execute it, inspect the observation (`"Sunny, 22°C"`), retry if something failed, and only then emit a grounded reply.

In enterprise stacks—banking, microservices, and **ERP** systems running on Java rather than Python notebooks—**Google's Agent Development Kit (ADK)** brings those exact primitives natively to Java: structured **sequential, parallel, and loop** topologies, built-in **memory and policy guardrails**, and **MCP** integration for dynamic tool discovery.

---

# 12.4 Agentic RAG and Multi-Agent Orchestration

Once you combine RAG with an agent loop, you get **Agentic RAG**—and once one agent tries to juggle too many jobs, you graduate to **Multi-Agent Systems (MAS)**.

## Agentic RAG: Smart Retrieval With a Self-Correction Gate

Static single-shot RAG *blindly* hits the vector database once on every query—even when no lookup is needed, or when the first chunks miss the point. **Agentic RAG** puts an LLM decision layer in charge: deciding *whether* to retrieve, *where* to look, *whether* the evidence is good enough, and *when* to rewrite and retry.

```mermaid
flowchart LR
    Q["Query Input"] --> R["Router & Planner"]
    R --> T["Tool Execution (Vector DB / SQL / Web)"]
    T --> E{"Evaluator Gate"}
    E -- "Stale / Incomplete" --> R
    E -- "Sufficient Evidence" --> S["Synthesizer (Cited Answer)"]
```

Picture a **multi-hop question**: *"Did our Q3 refund rate exceed the threshold in the updated 2025 enterprise SLA?"* The **Router & Planner** splits the task, sending the exact Q3 rate to a **SQL database** and the SLA text to a **vector database** (while current events could go to **live web search**). If the vector store mistakenly returns an outdated 2023 SLA, the **Evaluator** catches the mismatch and fires the **iterative return path** back to rewrite the query for 2025. Only once evidence passes inspection does the **Synthesizer** write the cited comparison.

> [!note] Intelligence Lives in the Workflow
> Agentic RAG wins through its control-flow graph—not by using one giant model everywhere. Assign cost-appropriate models to distinct roles (**planner**, **evaluator**, **generator**). Still, iterative loops add latency, so keep **static single-shot RAG** for fast, simple single-source lookups and save **Agentic RAG** for high-stakes multi-hop queries.

## Multi-Agent Systems (MAS) and Four Orchestration Patterns

Autonomous agency aims for four principles: **intentionality**, **forethought**, **self-reactiveness**, and **self-reflectiveness**. Stuffing all of that into a *single* agent breaks down in three predictable ways:

1. **Context Pollution:** Cramming unrelated prompts, tool schemas, and traces into one window degrades attention $\to$ *remedy: isolated contexts per agent.*
2. **Expertise Mismatch:** One generalist playing coder, researcher, and auditor does all three worse $\to$ *remedy: role specialization.*
3. **Sequential Latency:** One linear thread stalls on slow steps $\to$ *remedy: parallelization.*

A **Multi-Agent System (MAS)** solves this by splitting work across specialized agents, each with its own prompt, toolset, and clean context window—for example, a software-engineering team of **Orchestrator**, **Coder**, **Researcher**, **Reviewer**, and an **Aggregation Step**. You trade higher coordination complexity (handoffs, retries, schemas) for modularity, signal clarity, and concurrency.

| Pattern | Shape | How It Works | When to Use |
| :--- | :---: | :--- | :--- |
| **Prompt Chaining** | Line | Fixed sequence separated by quality gates (e.g., draft $\to$ JSON check $\to$ polish) | **Always start here:** predictable, easy to debug |
| **Routing** | Switch | Classifier dispatches input to one best-fit specialist (billing vs. tech) | Clean specialization; only one agent runs |
| **Parallelization** | Fan | Runs specialists concurrently (Legal + Financial review) and merges | Multi-angle analysis, lower wall-clock latency |
| **Orchestrator–Workers** | Hub | Central LLM dynamically plans, delegates, and synthesizes at runtime | Open-ended tasks; highest cost & complexity |

> [!warning] Escalate Deliberately
> Always start with the simplest pattern (**prompt chaining**) and escalate toward **orchestrator–workers** only when needed. Every extra agent multiplies failure modes, latency, and debugging pain.

At enterprise scale, orchestration becomes the **enterprise control plane**, resting on three pillars: **State Management & Checkpointing** (saving graph state per node in **LangGraph** / **LangChain** for human approval, crash recovery, and auditing), **Model Context Protocol (MCP)** (`Agent <-> MCP <-> Tools`—swappable tool servers without touching agent code), and **Agent-to-Agent Protocol (A2A)** (`Agent <-> A2A <-> Agent`—direct peer discovery and handoffs across teams or frameworks). Easy exam mnemonic: **MCP connects an agent to tools; A2A connects an agent to other agents.**

---

# 12.5 Production RAG: Domain-Specific Chatbots in the Real World

Prototyping a RAG chatbot takes an afternoon; making it safe for finance, healthcare, or law is a completely different sport. Generic off-the-shelf chatbots fail in enterprises because they have **no domain context**, suffer the **hallucination gap** (confident liability-inducing fabrications), and hit **cost/context-window caps** if you try to stuff huge company libraries into every prompt.

## Indexing & Query Discipline

Production RAG uses the same offline/online split—adding relational-friendly vector stores like **`pgvector`** alongside Pinecone and Weaviate—with two non-negotiable rules:

1. **Chunking errors are permanent:** Sever context across a chunk boundary at index time and no clever prompt downstream can recover it.
2. **Match embedding models strictly:** Always embed online queries with the *exact same* model used offline, or you are comparing vectors from incompatible spaces.

Retrieval ranks query vector $u$ against chunk vectors $v$ using **cosine similarity**:

$$
\cos(\theta) = \frac{u \cdot v}{\|u\|\|v\|}
$$

In plain English, normalizing the dot product by both vector lengths measures pure *directional alignment* in semantic space—so a long passage does not beat a sharper short passage just because of length.

## Beyond the Prototype: The 13-Layer Stack & Living Operations

Enterprise RAG wraps the core loop in **13 defensive layers**. Three carry the heaviest exam weight:

1. **Data Governance (Retrieval-Time RBAC):** Enforce **Role-Based Access Control (RBAC)** *inside the retrieval query*, never at display time. If restricted payroll chunks enter the LLM's context window first, prompt manipulation or paraphrasing can still leak them.
2. **Retrieval Quality:** Dense vectors catch paraphrases but whiff on exact IDs like `ERR-4092`, SKUs, or statute numbers. Stack three upgrades: **Hybrid Search** (dense semantic + sparse keyword), **Metadata Filtering** (date, department, version—no stale policies), and **Cross-Encoder Reranking** (jointly feeding top `(query, chunk)` pairs through a cross-encoder for cross-text attention scoring, unlike fast separate bi-encoder retrieval).
3. **Security & Compliance:** Automate **PII redaction** before indexing/external calls, deploy **prompt injection defenses** against hostile instructions hidden in queries or documents, and keep **immutable audit logs** linking every answer to exact source chunks.

Finally, treat RAG as a **living production system**, not a static prompt: documents drift and models change, so pair continuous monitoring with **human-in-the-loop (HITL)** review, automated **RAGAS** evaluation suites (faithfulness and relevance), and regression tests across updates.

---

# 12.6 Lab Walkthrough: PyTorch LoRA + Tool-Calling Agent

The Week 12 lab (`Module_12_EL_.ipynb`) brings both halves of the week together in native PyTorch and Hugging Face `peft` on a tiny **`HuggingFaceTB/SmolLM2-135M-Instruct`** ($135\text{M}$ parameters), executed on a SageMaker CPU kernel with GPU-ready hooks (`allow_tf32=True`, fused `sdpa` attention, and mixed-precision `autocast` with `GradScaler` when running `float16`).

## What the Pipeline Built

1. **Data Prep & Tokenization:** Aliased `pad_token` to `eos_token`, wrapped $2$ tool-calling training pairs (`45 * 12` $\to$ `ACTION: calculator(expr='45 * 12')`, Tokyo weather $\to$ `ACTION: get_weather(location='Tokyo')`) in **ChatML** tags, cloned `input_ids` into `labels` (causal LMs auto-shift by one token internally), and used dynamic `DataCollatorForSeq2Seq` with `pad_to_multiple_of=8` and **`-100` label masking** so padding tokens are ignored in cross-entropy loss.
2. **LoRA Attachment & Training:** Attached LoRA ($r=8$, `lora_alpha=16` giving scaling $\frac{\alpha}{r}=2$, `lora_dropout=0.05`, `bias="none"`) onto `q_proj` and `v_proj` ($<1\%$ trainable). Filtered `AdamW` ($\eta = 3 \times 10^{-4}$) strictly over `requires_grad` parameters and trained for $3$ epochs (`batch_size=2`). Loss fell monotonically: **`3.3036` $\to$ `3.2601` $\to$ `3.2133`**, confirming live gradient flow into the adapters.
3. **Tool Registry & ReAct Loop:** Registered a simulated `get_weather` lookup and a regex-whitelisted `calculator` (stripping non-math characters before `eval()` to prevent arbitrary code execution) inside `TOOL_REGISTRY`, paired with an explicit `SYSTEM_PROMPT`. Then `run_agent` ran greedy decoding (`do_sample=False`, `max_new_tokens=64`, `max_steps=3`), sliced off the prompt tokens, regex-parsed `ACTION: tool_name(param='value')`, injected results back as `OBSERVATION:` turns, and halted on unrecognized tools or final answers.

## The Best Lesson in the Whole Lab: Why It Failed!

When tested on `"What is the result of 45 multiplied by 12?"`, the model completely skipped `ACTION:` and hallucinated garbage multiplication tables (`12 = 2 × 12`, `12 = 4 × 12`). That failure is pure exam gold—it illustrates **two textbook causes** plus why agents need deterministic tools:

> [!warning] Diagnostic Autopsy of the Lab Failure
> 1. **Under-training:** $2$ samples at `batch_size=2` for $3$ epochs is only **$3$ total gradient steps**—far too few to override pre-trained chat habits.
> 2. **Train–Inference Formatting Mismatch:** `prepare_data` *omitted* `SYSTEM_PROMPT`, while `run_agent` *prepended* `<|im_start|>system\n{SYSTEM_PROMPT}<|im_end|>`. Section 12.2 warned us, and the lab proved it live!

---

# Exam Cheat Sheet: Key Points to Write

## Key Terms & Plain-English Meanings

| Term | Plain-English Meaning |
| :--- | :--- |
| **Catastrophic Forgetting** | Full fine-tuning overwrites general pre-trained reasoning when pushed too hard on narrow data |
| **PEFT** | Freeze $>99\%$ of weights; train only $0.1\%$–$1\%$ to keep $>95\%$ quality at low VRAM |
| **LoRA** | Parallel low-rank bypass $W' = W_0 + BA$ ($B=0$, $A$ Gaussian); merges offline for $0\text{ ms}$ latency |
| **QLoRA / `NF4`** | $4$-bit NormalFloat (quantile-spaced) frozen base + $16$-bit adapters; $70\text{B}$ drops $\sim 840\text{ GB} \to \sim 46\text{ GB}$ |
| **Prompt vs. Prefix Tuning** | Learned continuous virtual tokens: input layer only (Prompt) vs. every layer's K/V (Prefix) |
| **SFT & JSONL** | Next-token cross-entropy fine-tuning on `(instruction, context, output)` triples, one JSON per line |
| **RAG** | Ground a frozen LLM by retrieving top-$k$ chunks from external vector stores at query time |
| **Chunk Overlap** | Repeating edge text (e.g., $200$ chars in $1000$-char chunks) so boundary clauses aren't sliced in half |
| **PEAS** | Agent scoping checklist: **P**erformance, **E**nvironment, **A**ctuators, **S**ensors |
| **Agentic RAG** | RAG with an autonomous router, multi-store tools (Vector/SQL/Web), and an evaluator self-correction loop |
| **MAS** | Team of isolated specialist agents fixing context pollution, expertise mismatch, and sequential latency |
| **MCP vs. A2A** | **MCP** connects an agent to **tools**; **A2A** connects an agent to **other agents** |
| **Retrieval-Time RBAC** | Enforce permissions *inside* the retrieval query so unauthorized chunks never enter the prompt |
| **Hybrid Search / Reranking** | Dense + keyword search (catches exact IDs like `ERR-4092`); cross-encoder jointly re-scores top pairs |
| **RAGAS & HITL** | Automated RAG quality suite (faithfulness/relevance) paired with human-in-the-loop review |

## If Asked in the Exam

1. **"Compare Full Fine-Tuning, LoRA, QLoRA, and Prompt/Prefix Tuning."** Contrast parameter % updated, VRAM at $70\text{B}$ ($\sim 840\text{ GB}$ vs. $\sim 140\text{ GB}$ static 16-bit vs. $\sim 46\text{ GB}$ QLoRA), catastrophic forgetting, multi-task serving, and `0 ms` merged latency vs. sequential adapters. Mention $B=0$ / Gaussian $A$ init and `NF4` quantile spacing.
2. **"Fine-tuning vs. RAG—when do you pick which?"** Anchor on behavior vs. knowledge (format/reasoning vs. live/private/citable facts). Walk through RAG's offline (Ingest $\to$ Split with overlap $\to$ Embed $\to$ Store) and online (top-$k$, matched embedding model, cosine similarity, `temperature=0`, `return_source_documents=True`) stages.
3. **"Design an Agentic RAG or Multi-Agent system for an enterprise workflow."** Define boundaries with **PEAS**, sketch **Observe–Reason–Act–Refine** or the 5-stage Agentic RAG loop (highlighting the Evaluator return path for multi-hop queries across SQL + Vector + Web). Pick the *simplest* orchestration pattern (**Prompt Chaining** before **Routing**, **Parallelization**, or **Orchestrator–Workers**), and mention checkpointing (**LangGraph**), **MCP**, **A2A**, or **Google ADK** for Java.
4. **"How do you harden a prototype RAG chatbot for regulated production?"** Hit generic chatbot failures, permanent chunking mistakes, matched embeddings, and the 3 key layers of the 13-layer stack: **retrieval-time RBAC**, **hybrid search + metadata filtering + cross-encoder reranking**, and **PII redaction + prompt injection defenses + immutable audit logs**, plus **RAGAS**, **HITL**, and regression tests.
5. **"Explain the PyTorch LoRA + ReAct lab setup and diagnose its failure."** Name `SmolLM2-135M-Instruct`, `q_proj`/`v_proj`, $\alpha/r = 2$, `-100` label masking, `AdamW` over `requires_grad` only, regex-sanitized `calculator`, `ACTION:`/`OBSERVATION:` loop, and pinpoint both failure causes: only $3$ gradient steps and omitting `SYSTEM_PROMPT` during training.

## Common Traps to Avoid

- **Confusing the three "ranks" or four "memories":** LoRA **rank** $r$ is matrix bottleneck size, *not* retrieval **reranking** or RLHF ranking. Clarify which **memory** you mean: VRAM, parametric weights, external document store, or agent state.
- **Putting RBAC at display time:** Checking permissions *after* generation leaks secrets through the LLM's context window. Always enforce RBAC **at retrieval time**.
- **Forgetting train–inference template parity (or embedding parity):** Mismatched prompt templates ruin fine-tuning (seen in Lab 12.6), and mismatched embedding models break RAG vector comparison.
- **Over-engineering agents too early:** Do not jump straight to Orchestrator–Workers or Agentic RAG for simple single-source lookups; start with static RAG or Prompt Chaining.
