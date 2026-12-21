Pre-trained Transformers (Week 6) and Reinforcement Learning from Human Feedback (Week 11) produce fluent, aligned large language models (LLMs), yet deploying them in production raises three structural constraints:

1. **Memory Wall:** Full fine-tuning or RLHF over billions of parameters requires hundreds of gigabytes of GPU video memory (**VRAM**) for weights, gradients, and optimizer states.
2. **Static Parametric Knowledge:** Base model weights encode knowledge only up to a training cut-off date, exclude private organizational data, and induce hallucination when queried on missing facts.
3. **Passive Text Loop:** A standalone text-in, text-out interface cannot query live databases, execute deterministic arithmetic, or trigger external APIs.

This module addresses all three constraints: Sections 12.1 and 12.2 cover **Parameter-Efficient Fine-Tuning (PEFT)**—specifically **LoRA**, **Prompt/Prefix Tuning**, and **QLoRA**—alongside the end-to-end supervised fine-tuning pipeline. Sections 12.3 through 12.5 move outside the model weights to **Retrieval-Augmented Generation (RAG)**, **AI Agents**, **Agentic RAG**, **Multi-Agent Systems (MAS)**, and governed enterprise deployment. Section 12.6 integrates both paradigms in a PyTorch LoRA fine-tuning and tool-calling agent implementation.

# 12.1 LLM Fine-Tuning and LoRA

After unsupervised pre-training on broad text corpora, an LLM exhibits general linguistic fluency but lacks specialization for narrow domains, strict output schemas, or specific workflows. Adapting the model involves choosing between updating every weight in the network (**full parameter fine-tuning**) or freezing the backbone and optimizing a compact auxiliary parameter subset (**parameter-efficient fine-tuning**).

## Full Parameter Fine-Tuning vs. Parameter-Efficient Fine-Tuning (PEFT)

### Full Parameter Fine-Tuning

Full parameter fine-tuning serves as the theoretical performance baseline against which parameter-efficient methods are benchmarked, allowing task supervision to alter representations throughout every layer.

> [!abstract] Definition: Full Parameter Fine-Tuning
> **Full parameter fine-tuning** is an adaptation strategy in which all layers of a pre-trained foundation model are unfrozen and every weight and bias across the network is updated via end-to-end backpropagation on task-specific labeled data.

During a training step, every parameter is marked trainable (`requires_grad = True`). Activations propagate through the input embeddings, all Transformer self-attention and feed-forward blocks, and the **language modeling head** (the final linear projection mapping hidden states to vocabulary logits). Backpropagation then computes gradients for every weight and bias in the network.

As established in Weeks 1 and 3, training consumes substantially more GPU VRAM than inference. Every trainable parameter requires memory for the weight itself, its backward-pass gradient, and its optimizer states (for example, Adam tracks first- and second-moment estimates in $32$-bit precision alongside $32$-bit master weights). Total memory and compute scale linearly with parameter count, typically demanding hundreds of gigabytes of VRAM and rendering full fine-tuning infeasible above $7\text{B}$ parameters without multi-GPU clusters and **model parallelism** (partitioning layers or tensors across multiple GPUs).

Three trade-offs define full parameter fine-tuning:

1. **Maximum Adaptability:** Updating the full parameter space provides the highest theoretical accuracy ceiling for deeply specialized domains when large, high-quality labeled datasets are available.
2. **Catastrophic Forgetting:** Because all pre-trained weights drift during optimization, over-training on a narrow dataset can overwrite representations encoding general reasoning and broad language capabilities.
3. **High Resource Bar:** Linearly scaling memory and compute budgets restrict full fine-tuning to cluster-scale infrastructure.

### Parameter-Efficient Fine-Tuning (PEFT)

Rather than modifying every weight, **PEFT** treats the pre-trained backbone as a fixed foundation of general linguistic knowledge and restricts optimization to a small steering subspace.

> [!abstract] Definition: Parameter-Efficient Fine-Tuning (PEFT)
> **Parameter-efficient fine-tuning (PEFT)** is a family of adaptation methods in which the vast majority of pre-trained model weights are frozen—receiving zero gradient updates—while only a compact subset of newly added modules or selected parameters are trained for the target task.

Three empirical properties make PEFT the standard production baseline:

- **Tiny Trainable Footprint:** Only $0.1\%$ to $1\%$ of total parameters are updated. Freezing the backbone eliminates gradient buffers and optimizer states for $>99\%$ of weights.
- **Accessible Hardware Requirements:** Adaptation fits on consumer-grade GPUs with as little as $16\text{ GB}$ of VRAM.
- **Comparable Performance:** Across standard benchmarks, PEFT routinely retains $>95\%$ of full fine-tuning accuracy.

Three PEFT families dominate practice, distinguished by where trainable parameters reside:

1. **Low-Rank Adaptation (LoRA):** Attaches trainable low-rank matrix pairs ($A$ and $B$) in parallel alongside frozen Transformer projection matrices, learning an additive weight correction.
2. **Adapter Modules:** Inserts sequential **bottleneck neural layers** between Transformer sub-layers (for example, projecting a $4096$-dimensional hidden vector down to $64$ dimensions, applying a nonlinearity, and projecting back to $4096$), training only the bottleneck weights.
3. **Prompt Tuning and Prefix Tuning:** Keeps all network weights frozen and prepends learnable continuous **virtual tokens**—optimized vectors in embedding or activation space rather than discrete vocabulary tokens—to the input sequence or internal layer activations. *(Note: here **prompt** denotes learned continuous vectors rather than human-written discrete text instructions; see Section 12.2.)*

### Choosing Between Full Fine-Tuning and PEFT

Selecting between full fine-tuning and PEFT balances marginal accuracy gains against VRAM limits, dataset scale, and multi-task serving overhead.

| Criterion | Full Parameter Fine-Tuning | Parameter-Efficient Fine-Tuning (PEFT / LoRA) |
| :--- | :--- | :--- |
| **Parameters Updated** | $100\%$ of weights and biases | Typically $0.1\%$ to $1\%$ (compact modules) |
| **Pre-Trained Knowledge** | Vulnerable to catastrophic forgetting | Preserved via frozen backbone weights |
| **Hardware & Cost** | Pre-training scale; hundreds of GBs VRAM; prohibitive above $7\text{B}$ without clusters | Consumer/mid-tier GPUs (down to $16\text{ GB}$ VRAM) |
| **Multi-Task Serving** | Requires storing a separate full copy of the model per task | One frozen base model + lightweight swappable task deltas |
| **Best-Fit Scenario** | Maximum precision required, large proprietary datasets, high-resource infrastructure | Rapid domain adaptation, limited hardware, multiple task-specific variants |

> [!note] Pragmatic Default, Not an Absolute Rule
> PEFT (and LoRA specifically) is the pragmatic default for most applications because it achieves $>95\%$ of full fine-tuning quality at a fraction of the compute cost. Full fine-tuning retains a higher theoretical ceiling only when small final accuracy margins carry high value and both large proprietary datasets and cluster infrastructure are available.

## Low-Rank Adaptation (LoRA)

Full fine-tuning of a frontier model such as GPT-3 ($175\text{B}$ parameters) requires storing gradients and optimizer states for all $175\text{B}$ weights and persisting separate multi-hundred-gigabyte checkpoints per task. **LoRA** eliminates both bottlenecks while matching full fine-tuning quality on most downstream tasks.

### Low-Rank Matrix Decomposition

LoRA is grounded in an empirical optimization observation: **the weight updates $\Delta W$ learned during fine-tuning reside in a low-dimensional intrinsic subspace.** Adapting an already-fluent backbone does not require independent movement across all $N \times M$ coordinates of a weight matrix; like a low-rank SVD approximation, $\Delta W$ has low effective **matrix rank** and can be factored into two thin matrices.

*(Terminology note: throughout LoRA, **rank** $r$ strictly denotes linear-algebraic **matrix rank**—the inner bottleneck dimension of the factorization—unrelated to retrieval **reranking** in Section 12.5 or preference **ranking** in Week 11 RLHF.)*

> [!abstract] Definition: Low-Rank Adaptation (LoRA)
> Given a frozen pre-trained weight matrix $W_0 \in \mathbb{R}^{N \times M}$, **Low-Rank Adaptation (LoRA)** constrains its task-specific weight update $\Delta W \in \mathbb{R}^{N \times M}$ to a low-rank decomposition formed by two trainable matrices $B \in \mathbb{R}^{N \times r}$ and $A \in \mathbb{R}^{r \times M}$, where $r \ll \min(N, M)$:
> $$
> W' = W_0 + \Delta W = W_0 + BA
> $$
> On an input vector $x \in \mathbb{R}^{M}$, the forward pass sums the frozen backbone output and the parallel low-rank branch:
> $$
> h = W_0 x + \Delta W x = W_0 x + BAx
> $$

For an input $x \in \mathbb{R}^{M}$ ($M$ input dimension, $N$ output dimension), the frozen upper path computes $W_0 x \in \mathbb{R}^{N}$. In the trainable bypass branch, $A \in \mathbb{R}^{r \times M}$ projects $x$ to a bottleneck vector $Ax \in \mathbb{R}^{r}$, and $B \in \mathbb{R}^{N \times r}$ projects back to $B(Ax) \in \mathbb{R}^{N}$, which sums element-wise with $W_0 x$. Since $\operatorname{rank}(BA) \le r$ and $r \ll \min(N, M)$, the update $\Delta W = BA$ is guaranteed to be low-rank.

<video src="dl_w12_lora_bypass_animation.webm" autoplay loop muted playsinline></video>

Comparing trainable parameter counts before and after factorization gives:

$$
\begin{aligned}
\text{Full update parameters } (\Delta W) &= N \times M \\
\text{LoRA update parameters } (A \text{ and } B) &= (r \times M) + (N \times r) = r(N + M)
\end{aligned}
$$

For a square Transformer attention projection with $N = M = 4096$, a full update requires $4096 \times 4096 = 16{,}777{,}216$ ($\approx 16.8\text{M}$) trainable parameters. Factoring with $r = 8$ uses $A \in \mathbb{R}^{8 \times 4096}$ and $B \in \mathbb{R}^{4096 \times 8}$, totaling $8 \times (4096 + 4096) = 65{,}536$ parameters—a $256\times$ reduction ($>99.6\%$ fewer parameters) for that single matrix. Choosing $r \in [4, 16]$ when $N, M$ are in the thousands routinely achieves a $100\times$ to $1000\times$ parameter reduction per adapted layer.

### Attachment Points Inside Transformer Layers

LoRA does not stack sequential layers and never increases network depth; it attaches parallel bypass branches onto existing linear projections. In Transformer self-attention (Week 5), tokens are projected via **Query ($Q$)**, **Key ($K$)**, **Value ($V$)**, and **Output ($O$)** weight matrices, followed by a position-wise feed-forward network (**MLP**). Standard LoRA targets **$Q$** and **$V$** projections to steer attention routing and retrieved content while freezing $K$ and $O$, and optionally adapts MLP projections when higher capacity is needed.

Three structural properties follow from parallel attachment:

1. **Frozen Backbone Integrity:** $W_0$ receives zero gradient updates, preventing overwriting of pre-trained knowledge.
2. **Parallel Low-Rank Path:** $x$ traverses $W_0$ and the $A \to B$ branch concurrently without increasing sequential depth.
3. **Additive Output Fusion:** Summing $W_0 x + BAx$ preserves exact output dimensionality $N$ for downstream layers.

### Initialization Strategy and Training Stability

Initializing $A$ and $B$ symmetrically fails in both directions:

- **Both Random:** At step $0$, $\Delta W = BA \neq \mathbf{0}$, injecting random perturbations into pre-trained attention layers before optimization begins.
- **Both Zero:** $\Delta W = \mathbf{0}$ initially, but by the chain rule $\nabla_B \mathcal{L} \propto (Ax)^\top$ and $\nabla_A \mathcal{L} \propto B^\top$; with $A = \mathbf{0}$ and $B = \mathbf{0}$, both gradients vanish identically and training never starts.

LoRA uses **asymmetric initialization**:

- **$B = \mathbf{0}$** (all zeros).
- **$A$ initialized with random Gaussian entries.**

At step $0$, $\Delta W = \mathbf{0} \cdot A = \mathbf{0}$, while non-zero $A$ ensures $\nabla_B \mathcal{L}$ is non-zero on the first backward pass, moving $B$ away from zero and unlocking non-zero gradients for $A$ on subsequent steps. This yields three guarantees:

1. **Exact Pre-Trained Baseline:** At iteration $0$, $W' = W_0 + \mathbf{0} = W_0$.
2. **Non-Zero Gradient Flow & Memory Relief:** Gaussian $A$ breaks symmetry immediately while frozen $W_0$ requires no gradients or optimizer states.
3. **Stable Convergence:** Starting from an exact identity perturbation avoids early optimization turbulence.

### Memory Footprint, Weight Merging, and Classic Adapters Compared

*(Terminology note: **adapter** originally referred to sequential bottleneck layers between Transformer blocks, whereas current usage often calls a saved LoRA $(A, B)$ pair a "LoRA adapter.")*

On the $175\text{B}$-parameter GPT-3 benchmark, LoRA delivers:

- **$\sim 10{,}000\times$ Parameter Reduction:** Trainable parameters shrink to roughly $37\text{M}$.
- **$\sim 3\times$ Less GPU Memory:** Omitting gradients and optimizer states for frozen weights cuts total training VRAM by roughly three times.
- **$0\text{ ms}$ Added Inference Latency:** After training, $BA$ is added directly into $W_0$ offline to form a single merged matrix $W' = W_0 + BA$.

Because $W' = W_0 + BA \in \mathbb{R}^{N \times M}$ matches the original matrix shape, the parallel branch disappears from the inference compute graph ($0\text{ ms}$ latency overhead). For multi-tenant serving, one frozen copy of $W_0$ remains in GPU memory while megabyte-sized $(A, B)$ delta checkpoints are swapped or unmerged/re-merged per task.

| Architectural Aspect | Classic Sequential Adapters | LoRA (Parallel + Merged) |
| :--- | :--- | :--- |
| **Placement** | Inserted sequentially between transformer blocks (`Layer -> Adapter -> Layer`) | Attached in parallel alongside frozen projection weights (`Q`, `V`) |
| **Compute Graph Depth** | Increases depth; sequential execution across modules | Preserves original depth; parallel path during training |
| **Inference Latency** | Adds non-zero latency to every forward pass | $0\text{ ms}$ extra latency once $W' = W_0 + BA$ is merged offline |

---

# 12.2 Advanced PEFT Techniques (QLoRA) and Fine-Tuning Pipeline

Although LoRA eliminates gradients and optimizer states for frozen weights, loading a $70\text{B}$-parameter backbone in $16$-bit floating point ($2\text{ bytes}$/parameter) still consumes $140\text{ GB}$ of static VRAM before activations or training batches enter memory. Extending PEFT requires compressing frozen weights via quantization (**QLoRA**) or steering activations via learned virtual tokens (**prompt/prefix tuning**), followed by a disciplined three-stage fine-tuning pipeline.

## Taxonomy of PEFT Methods

At $70\text{B}$-parameter scale, full parameter fine-tuning—storing weights, gradients, and high-precision Adam optimizer states at roughly $12\text{ bytes}$/parameter—requires $\sim 840\text{ GB}$ of VRAM ($70\text{B} \times 12\text{ bytes} \approx 840\text{ GB}$), exceeding single-node hardware while risking catastrophic forgetting. PEFT methods partition into three structural families:

1. **Additive Methods:** Insert new trainable bottleneck adapter layers sequentially between frozen Transformer blocks.
2. **Reparameterization Methods:** Preserve network depth by parameterizing weight updates in a low-dimensional form during training (e.g., $\Delta W = BA$ in LoRA) and collapsing back to $W' = W_0 + BA$ for inference.
3. **Selective Methods:** Add zero new parameters and unfreeze only a targeted subset of existing layers or components (such as bias terms or top layers).

## Prompt Tuning and Prefix Tuning

**Prompt tuning** and **prefix tuning** adapt a frozen LLM purely in embedding or activation space without modifying any weight matrices. A *hard (discrete) prompt* consists of human-written text mapped to discrete vocabulary token embeddings. **Soft prompts** replace discrete words with learnable continuous **virtual tokens** in $\mathbb{R}^d$ optimized directly via backpropagation while all base weights remain frozen, allowing steering directions unrestricted by vocabulary discretization.

> [!abstract] Definition: Prompt Tuning vs. Prefix Tuning
> - **Prompt Tuning** prepends a single set of learnable continuous virtual tokens exclusively to the **input layer**, yielding the smallest memory and parameter footprint.
> - **Prefix Tuning** injects learned continuous prefix vectors that modify activations (attention keys and values) at **every transformer layer**, providing layer-by-layer representation control.

> [!warning] Expressiveness Caveat
> Prompt tuning and prefix tuning avoid adapter overhead entirely, but both are significantly less expressive than adapter-based and reparameterization methods (such as LoRA) on complex downstream tasks. They are best suited to ultra-lightweight tasks under severe memory constraints and low task complexity.

![[dl_w12_peft_taxonomy_geometry.webp]]

## QLoRA: Quantized Low-Rank Adaptation

When a task requires LoRA's expressiveness on a $70\text{B}+$ model within single-GPU VRAM limits, the frozen $16$-bit backbone becomes the binding bottleneck. **QLoRA** resolves this via $4$-bit storage quantization paired with $16$-bit computation.

> [!abstract] Definition: QLoRA (Quantized Low-Rank Adaptation)
> **QLoRA** extends LoRA by quantizing the frozen pre-trained base model weights down to **$4$-bit NormalFloat (`NF4`)** precision while keeping the trainable low-rank adapter matrices ($A$ and $B$) in **$16$-bit precision**.

Unlike pure low-bit inference quantization (which executes arithmetic directly in `INT8` or `INT4` for speed), QLoRA decouples storage precision from compute precision:

1. **Frozen Base Model Quantized to $4$-Bit `NF4`:** A $4$-bit representation has $2^4 = 16$ discrete levels. Uniform quantization wastes bins in sparse weight tails while under-resolving dense regions near zero. Because pre-trained weights empirically follow a zero-centered normal distribution, **NormalFloat (`NF4`)** spaces its $16$ levels along equal-probability quantiles of a standard normal distribution, allocating high resolution near zero. During forward and backward passes, each frozen block is dequantized on the fly to $16$-bit for exact matrix multiplication and discarded back to $4$-bit storage.
2. **Trainable Low-Rank Adapters in $16$-Bit:** Keeping $A$ and $B$ ($<0.1\%$ of total parameters) in $16$-bit floating point prevents small gradient updates from rounding to zero, preserving training stability at negligible memory cost.

At $70\text{B}$ scale, storing frozen weights at $4\text{ bits}$ ($0.5\text{ bytes}$/parameter) reduces static backbone memory from $\sim 140\text{ GB}$ to $\sim 35\text{ GB}$. Including activations and $16$-bit adapters, total training VRAM drops to $\sim 46\text{ GB}$:

| Fine-Tuning Strategy ($70\text{B}$-Parameter Model) | Approximate VRAM Required | Hardware Feasibility |
| :--- | :---: | :--- |
| **Full Parameter Fine-Tuning** | $\sim 840\text{ GB}$ | Multi-node enterprise GPU clusters |
| **QLoRA ($4$-bit `NF4` Base + $16$-bit Adapters)** | $\sim 46\text{ GB}$ | $>10\times$ reduction; feasible on single-GPU setups and high-end consumer GPUs (e.g., RTX 4090) |

![[dl_w12_memory_wall_qlora.webp]]

### Decision Matrix: Selecting a PEFT Strategy

| Strategy | Structural Family | When to Choose It |
| :--- | :--- | :--- |
| **LoRA** | Reparameterization | **Default choice**; near full fine-tuning quality at low compute cost with $0\text{ ms}$ inference latency after merging. |
| **QLoRA** | Reparameterization + Quantization | **Hardware-constrained large models**; enables fine-tuning $70\text{B}+$ models on a single GPU via $4$-bit `NF4` base quantization. |
| **Prompt / Prefix Tuning** | Continuous Virtual Tokens | **Ultra-lightweight tasks** with tight memory limits, low complexity, and zero adapter overhead. |
| **Full Fine-Tuning** | Full Parameter Update | **Maximum precision ceiling** on large proprietary datasets with cluster-scale compute. |

## End-to-End Fine-Tuning Pipeline

Operationalizing LoRA or QLoRA requires a disciplined three-stage pipeline: **Dataset Preparation**, **Training Loop**, and **Evaluation**.

### Stage 1: Dataset Preparation

Fine-tuning outcomes depend primarily on dataset cleanliness, diversity, and schema consistency rather than raw volume. Three curation practices govern Stage 1:

1. **Structured Triple Schema:** Format each record as an `(instruction, context, output)` triple specifying the task directive, input material, and gold-standard target response.
2. **JSONL Serialization:** Store data as newline-delimited JSON (**JSONL**)—one independent JSON object per line (`{"instruction": "...", "context": "...", "output": "..."}`)—enabling line-by-line streaming, worker sharding, and scaling to millions of records without loading an entire array into RAM.
3. **Quality Control:** Deduplicate and audit examples so samples are diverse, accurate, and representative of inference inputs, avoiding overfitting.

Raw records pass through four transformation steps anchored by the supervised target output:

1. **Raw Data:** Curated instruction–response documents.
2. **Tokenization:** Subword tokenization (Weeks 5–6) converting strings into integer token IDs.
3. **Instruction Formatting:** Wrapping samples in a consistent **prompt template** of role and boundary markers matching inference syntax.
4. **Training Batches:** Padding and packing sequences into fixed-shape tensors for GPU execution.

> [!warning] Train–Inference Formatting Mismatch
> Any divergence between training and deployment preprocessing—especially altering the **prompt template** (for instance, omitting a system prompt during training but prepending one at inference)—degrades observed model performance even when optimization succeeded. Maintain strict template parity across training and inference (demonstrated empirically in Section 12.6).

### Stage 2: The Training Loop (Supervised Fine-Tuning)

Stage 2 executes **Supervised Fine-Tuning (SFT)**: unlike unsupervised pre-training on web corpora (Week 6) or RLHF reward optimization (Week 11), SFT minimizes next-token **cross-entropy loss** over curated instruction–response examples, shifting the model's output distribution toward the target domain, tone, or schema. Before training begins, committing upfront to full fine-tuning versus PEFT/LoRA fixes both the VRAM budget and multi-task serving architecture.

### Stage 3: Evaluation

Training loss alone cannot distinguish generalization from verbatim memorization. Production validation requires three complementary checks:

1. **Held-Out Validation Set:** Evaluate on unseen examples excluded from training to measure generalization.
2. **Quantitative Metrics and Loss Curves:** Track automated task metrics alongside training and validation loss curves. Divergence where training loss falls while validation loss plateaus or rises indicates **overfitting** and identifies the early-stopping checkpoint.
3. **Qualitative Review:** Manually inspect model outputs in a playground or UI for instruction adherence, coherence, tone, and edge-case behavior not captured by aggregate metrics.

> [!summary] Practical Skeleton of Fine-Tuning
> 1. **Narrow the Distribution:** Fine-tuning shifts an LLM's output probability distribution toward a target domain, style, or schema.
> 2. **Data Quality Beats Volume:** Clean, diverse, well-formatted examples consistently outperform larger noisy scrapes.
> 3. **PEFT as the Pragmatic Default:** LoRA and QLoRA achieve near full fine-tuning accuracy at a fraction of the memory and compute cost.

---

# 12.3 Retrieval-Augmented Generation (RAG) and AI Agents

Sections 12.1 and 12.2 modified an LLM's **parametric memory** (knowledge encoded directly in model weights). *(Terminology note: **memory** carries four distinct meanings across this module: GPU VRAM, neural parametric memory, non-parametric external document stores, and multi-step conversational/agent state.)* Even an ideally fine-tuned LLM remains bounded by what it knows at inference time and its inability to interact with external systems. **RAG** and **AI Agents** resolve both limits without altering base weights.

## Retrieval-Augmented Generation (RAG)

Any standalone LLM faces three structural constraints: knowledge frozen at a training cut-off date, zero visibility into private or proprietary repositories (internal policies, customer records, incident logs), and **hallucination**. Because causal LMs generate the statistically most plausible next token rather than querying a verified fact table, missing facts yield fluent fabrications. **Grounding** mitigates hallucination by anchoring generation to verified passages injected directly into the prompt.

> [!abstract] Definition: Retrieval-Augmented Generation (RAG)
> **Retrieval-Augmented Generation (RAG)** is an architectural pattern that leaves LLM weights unchanged and dynamically retrieves verified external document passages at query time, injecting them into the prompt so the model generates factual, source-grounded, and citable responses.

Decoupling reasoning from knowledge storage allows one base LLM to serve multiple enterprise domains—such as customer support over product manuals, legal research over case law, and internal knowledge bases over company wikis—with auditable source citations.

> [!note] Fine-Tuning vs. RAG
> **Fine-tuning changes how the model behaves** (style, output format, domain reasoning), whereas **retrieval changes what the model knows** (live, private, verifiable facts). Production systems routinely combine both.

To avoid re-parsing entire corpora on every request, RAG splits into an **offline indexing pipeline** (run initially and on document updates) and a millisecond-latency **online query-time path**.

### Offline Indexing Pipeline

The offline pipeline builds a searchable semantic index across four stages:

1. **Ingest (Document Loading):** Loaders (e.g., LangChain document loaders) parse PDFs, web pages, Notion workspaces, SQL tables, and CSVs into standardized `Document` objects containing extracted text and metadata (filename, page number).
2. **Split (Text Chunking):** Long documents exceed context limits and dilute retrieval precision. `RecursiveCharacterTextSplitter` (baseline `chunk_size=1000`, `chunk_overlap=200`) splits recursively along natural boundaries (`\n\n`, `\n`, spaces, then raw characters). A **$200$-character overlap** prevents boundary severing: if a policy clause spans characters $950$–$1050$, Chunk 1 covers $0$–$1000$ while Chunk 2 covers $800$–$1800$, keeping the full clause intact in Chunk 2.
3. **Embed (Vector Representation):** An embedding model (e.g., `text-embedding-ada-002` or Sentence Transformers) maps each chunk to a dense semantic vector so conceptually equivalent phrasing clusters together.
4. **Store (Vector Database Indexing):** Vectors, text chunks, and metadata are indexed in a **vector database** (**Pinecone**, **Chroma**, **FAISS**, or **Weaviate**) for fast nearest-neighbor search.

```python
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import Chroma

# 1. Ingest: Load document into a list of Document objects
loader = PyPDFLoader("company_policy.pdf")
documents = loader.load()

# 2. Split: Partition into overlapping chunks to preserve boundary context
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200,
)
chunks = text_splitter.split_documents(documents)

# 3. Embed & 4. Store: Compute dense embeddings and persist the vector index
embeddings = OpenAIEmbeddings(model="text-embedding-ada-002")
vectorstore = Chroma.from_documents(chunks, embeddings)
```

### Online Query-Time Pipeline

At query time, requests execute three sequential steps:

1. **Retrieval:** Embed the user query into the same vector space and retrieve the **top-$k$** nearest chunks.
2. **Augmentation:** Assemble a prompt combining the retrieved chunks and the user query.
3. **Generation:** Generate a grounded response strictly from the supplied context.

Two configuration parameters directly govern RAG quality:

- **Top-$k$ (`k=4`):** Controls the number of retrieved passages. Too small risks omitting critical facts; too large injects distractors and consumes context budget.
- **Temperature (`temperature=0`):** Scales logits inside softmax prior to sampling. Setting `temperature=0` enforces deterministic greedy decoding, eliminating sampling variance for factual QA.

![[dl_w12_rag_pipeline.webp]]

> [!example] Example: LangChain Online Retrieval QA Chain (Refund Policy Query)
> Assemble a source-grounded LangChain online QA pipeline that retrieves the top $k = 4$ chunks from an existing Chroma vector store, enforces deterministic generation (`temperature=0`), returns source documents for auditability, and answers a query about a refund policy.

**Solution:**
Instantiate `ChatOpenAI` with `temperature=0`, wrap the Chroma store via `.as_retriever(search_kwargs={"k": 4})`, and link them with `RetrievalQA.from_chain_type(..., return_source_documents=True)` so each answer returns its supporting chunks alongside `response["result"]`:

```python
from langchain.chains import RetrievalQA
from langchain_openai import ChatOpenAI

# Instantiate deterministic LLM for factual grounding
llm = ChatOpenAI(model_name="gpt-4", temperature=0)

# Assemble the RetrievalQA chain with top-k retrieval and auditable citations
qa_chain = RetrievalQA.from_chain_type(
    llm=llm,
    retriever=vectorstore.as_retriever(search_kwargs={"k": 4}),
    return_source_documents=True,
)

# Execute a grounded query
response = qa_chain.invoke({"query": "What is our refund policy?"})
print(response["result"])
```

Setting `return_source_documents=True` exposes `response["source_documents"]`, enabling verifiable citations and claim-level auditability. $\blacksquare$

Four advantages make RAG central to enterprise deployment: **zero retraining overhead**, **reduced hallucinations with direct citations**, **full modularity** (embedding model, vector store, and LLM are independently swappable), and **real-time knowledge updates** via re-indexing.

## Introduction to AI Agents

Standard RAG remains a passive, single-pass pipeline: it retrieves text once, emits one reply, and cannot decide whether to compute, query structured databases, recover from empty lookups, or execute external actions. **AI Agents** wrap an LLM inside an autonomous control loop that observes state, selects actions, invokes tools, and iterates until an objective is achieved.

*(Terminology note: in Week 11 Reinforcement Learning, an **agent** is a policy network $\pi_\theta(a \mid s)$ optimized via reward feedback inside an MDP. Here, an **LLM-powered AI agent** is a runtime software control loop driven by a pre-trained LLM reasoning over natural language and tool outputs without RL weight updates.)*

### The PEAS Framework

Classical AI specifies any agent's operational boundary via four **PEAS** elements, preventing scope creep prior to implementation:

> [!abstract] Definition: PEAS Framework
> Every AI agent is formally characterized by four elements:
> - **Performance Measure ($P$):** Objective criteria defining task success.
> - **Environment ($E$):** Operational space in which the agent acts (web, software system, physical world).
> - **Actuators ($A$):** Mechanisms through which the agent modifies or outputs to its environment (API calls, code execution, motor signals, text responses).
> - **Sensors ($S$):** Inputs through which the agent perceives environment state (text prompts, database query outputs, cameras, microphones).

For an automated customer-support refund agent: $P$ is accurate, policy-compliant ticket resolution; $E$ is the support portal and order database; $S$ are user messages and database query results; and $A$ are refund API calls and outgoing replies.

### From Rule-Based Reflex Agents to LLM-Powered Autonomous Agents

Traditional **rule-based reflex agents** relied on rigid `if–then` rules and finite state machines that failed on unanticipated inputs. Replacing static rule tables with an LLM reasoning engine enables four interdependent capabilities—removing any one reduces the system back to a static script:

1. **Goal Decomposition:** Factoring open-ended objectives into concrete subtasks.
2. **Planning:** Sequencing subtasks and tool invocations efficiently.
3. **Tool Use:** Calling external APIs, search engines, and deterministic code execution.
4. **Self-Correction:** Inspecting intermediate tool observations, detecting errors or gaps, and adjusting subsequent steps.

### The Core Agent Loop: Observe–Reason–Act–Refine

An agent executes a continuous four-stage cycle rather than a one-shot completion:

1. **Observe:** Ingest the current environment state via sensors (user prompt plus prior tool outputs).
2. **Reason:** Determine the next action or tool invocation given the goal and observations.
3. **Act:** Execute a tool call or emit a final response via actuators.
4. **Refine:** Evaluate the returned observation; if incomplete or erroneous, revise arguments or strategy and iterate until the objective is met or the step budget expires.

For example, given *"What should I wear in Tokyo today?"*, the agent **Observes** the query, **Reasons** that live weather is absent from frozen weights, **Acts** by calling `get_weather(location='Tokyo')`, receives `"Sunny, 22°C"`, and **Refines** by verifying the retrieved observation (or retrying with corrected arguments on error) before emitting a grounded recommendation. Production reliability depends primarily on loop robustness and clean tool contracts rather than single-turn model benchmarks.

<video src="dl_w12_react_agent_loop.webm" autoplay loop muted playsinline></video>

### Enterprise Agent Engineering: Google Agent Development Kit (ADK) for Java

Because enterprise banking, **ERP** (*Enterprise Resource Planning*, core software systems managing accounting, procurement, and operations), and back-office microservices frequently run on Java rather than Python notebooks, **Google's Agent Development Kit (ADK)** brings production agent orchestration natively to Java across four capabilities:

- **Java-Native Workflows:** Embeds agent orchestration directly inside existing enterprise Java stacks.
- **Structured Multi-Agent Patterns:** Natively supports **sequential**, **parallel**, and **loop-based** execution topologies.
- **Built-In Memory and Guardrails:** Supplies state persistence across turns/sessions, runtime policy **guardrails** constraining permitted inputs, tool calls, and outputs, and event-flow management.
- **MCP Integration:** Connects directly to **Model Context Protocol (MCP)** servers for standardized dynamic tool discovery and invocation.

---

# 12.4 Agentic RAG and Agent Orchestration

Combining RAG (Section 12.3) with autonomous agent loops yields **Agentic RAG**, replacing fixed single-shot retrieval with dynamic routing, multi-source querying, and self-correction. Scaling beyond single-agent scope limits then motivates **Multi-Agent Systems (MAS)** and structured orchestration topologies.

## Agentic RAG

In **static (single-shot) RAG**, every prompt unconditionally triggers one vector-store lookup and feeds the resulting top-$k$ chunks directly to generation—even when retrieval is unnecessary or when initial chunks miss the answer.

> [!abstract] Definition: Agentic RAG
> **Agentic RAG** is an autonomous retrieval architecture in which an LLM agent acts as a decision layer—judging whether retrieval is needed at all, selecting which external source or tool to query, evaluating whether retrieved context is sufficient, and iteratively reformulating or re-routing searches until a well-grounded answer can be synthesized.

Three architectural consequences follow:

1. **Decision Layer:** The agent assesses each query first to answer directly from parametric knowledge when appropriate or invoke retrieval selectively.
2. **True Autonomy:** The system dynamically chooses what to query, when to reformulate searches, and when collected evidence is sufficient.
3. **Token Efficiency vs. Latency Trade-Off:** Skipping retrieval on trivial queries saves context tokens and compute, while iterative retries on complex queries trade higher latency and engineering complexity for higher factual accuracy.

### The Five-Stage Agentic Retrieval Loop

Agentic RAG operates as a closed five-stage loop:

1. **Query Input:** Receives a complex or multi-part user request.
2. **Router and Planner:** Decomposes the query into sub-questions and selects appropriate retrieval tools and search formulations.
3. **Tool Execution:** Routes each subquery to the optimal data backend—a **vector database** for unstructured semantic text (manuals/policies), a **SQL database** for exact structured records (revenue tables, inventory), or **live web search** for current external events.
4. **Evaluator (The Self-Correction Gate):** Inspects retrieved outputs for relevance and completeness prior to generation.
   - **Iterative Return Path:** If retrieved evidence is stale, incomplete, or off-topic, control loops back to the Router and Planner to rewrite queries or switch tools—a feedback path absent in static single-shot RAG.
5. **Synthesizer:** Composes a final, citation-backed answer once the Evaluator confirms sufficient grounded evidence.

Consider a **multi-hop question** (where Step 2 depends on Step 1): *"Did our Q3 refund rate exceed the threshold set in the updated 2025 enterprise SLA?"* Here an **SLA** (*Service Level Agreement*) is a formal contractual commitment defining service thresholds and penalties. The Router splits the query across a **SQL database** (exact Q3 refund rate) and a **vector database** (2025 SLA clause). If vector retrieval returns an outdated 2023 SLA chunk, the **Evaluator** detects the date mismatch and triggers the iterative return path to re-query specifically for the 2025 revision before the **Synthesizer** computes the comparison and cites both sources.

### Core Capabilities and Engineering Trade-Offs

Three capabilities drive Agentic RAG: **planning and decomposition**, **multi-source integration**, and **real-time self-correction**.

> [!note] Intelligence Lives in the Workflow
> Performance in Agentic RAG stems from the control-flow graph rather than a single monolithic LLM call. Specialized, cost-appropriate models should be assigned to distinct workflow roles (**planner**, **evaluator**, and **generator**).

Because multi-step routing and evaluation add latency and operational overhead, reserve **Agentic RAG** for multi-hop, cross-source queries where precision and citation rigor are mandatory, and use **static single-shot RAG** for straightforward single-source lookups requiring sub-second latency.

## Multi-Agent Systems (MAS) and Agent Orchestration

Autonomous systems target four foundational principles of agency: **intentionality** (goal-directed action), **forethought** (anticipating downstream effects and planning ahead), **self-reactiveness** (adapting execution as conditions change), and **self-reflectiveness** (monitoring and critiquing own outputs). Assigning all responsibilities across large multi-domain workflows to one agent exposes three structural bottlenecks.

### The Single-Agent Bottleneck

1. **Context Pollution:** Packing unrelated system instructions, large tool schemas, and long intermediate traces into one context window degrades attention and reasoning across the entire task. *(Remedy: Context partitioning across isolated agents.)*
2. **Expertise Mismatch:** Forcing one generalist agent to act simultaneously as software engineer, domain researcher, and quality auditor degrades performance in every role. *(Remedy: Role specialization.)*
3. **Sequential Latency:** Single-agent execution is strictly linear; one slow step blocks all downstream progress. *(Remedy: Parallelization.)*

### Multi-Agent Partitioning

> [!abstract] Definition: Multi-Agent System (MAS)
> A **Multi-Agent System (MAS)** partitions a complex problem space across a coordinated team of specialized agents, where each agent owns a narrow role with its own dedicated system prompt, tailored toolset, and isolated context window.

A canonical software-engineering MAS topology separates five roles:

- **Orchestrator:** Decomposes the global objective and dispatches subtasks.
- **Coder Agent:** Writes code using only code-focused instructions and tools.
- **Researcher Agent:** Retrieves documentation and API specifications without polluting the coder's context window.
- **Reviewer Agent:** Audits correctness and requirements inside an independent context window.
- **Aggregation Step:** Merges verified specialist outputs into the final deliverable.

Partitioning trades higher coordination complexity (handoffs, retries, message schemas) for modular reliability, isolated high-signal contexts, and concurrency.

### Four Production Orchestration Patterns

Production multi-agent topologies reduce to four canonical patterns:

| Pattern | Visual Shape | Mechanism | Key Strength & Trade-Off |
| :--- | :---: | :--- | :--- |
| **Prompt Chaining** | Line | Fixed linear sequence of steps separated by quality gates. | Predictable, auditable, easy to debug; **always start here**. |
| **Routing** | Switch | Front-end classifier dispatches each input to the single best-fit specialist based on intent. | Clean specialization; only one specialist runs per request. |
| **Parallelization** | Fan | Fans out subtasks to multiple agents concurrently and merges results. | Multi-perspective analysis and dramatically lower wall-clock latency. |
| **Orchestrator–Workers** | Hub | Central LLM dynamically plans, delegates subtasks, and synthesizes outputs at runtime. | Maximum flexibility for open-ended tasks, but highest cost and debugging complexity. |

Concretely: **Prompt Chaining** executes a deterministic pipeline (e.g., draft $\to$ JSON schema **quality gate** $\to$ polish); **Routing** dispatches billing queries vs. technical tickets to separate specialists; **Parallelization** concurrently dispatches a contract to Legal Risk and Financial Terms agents before merging reports; and **Orchestrator–Workers** dynamically synthesizes subtasks at runtime when steps cannot be specified statically.

> [!warning] Start Simple and Escalate Deliberately
> Always adopt the simplest coordination pattern that satisfies task requirements—starting with **prompt chaining** before escalating to **orchestrator–workers**. Each added agent expands failure modes, latency, observability needs, and debugging complexity.

![[dl_w12_agentic_rag_and_mas.webp]]

### Technical Infrastructure and Interoperability Protocols

At enterprise scale, orchestration functions as the **enterprise control plane** governing execution flow, trace observability, and security enforcement via three infrastructure pillars:

1. **State Management:** Persists shared memory and **checkpointing** (saving graph state after each node to support human-in-the-loop approval, crash recovery, and decision auditing) using orchestration frameworks such as **LangGraph** and **LangChain**.
2. **Model Context Protocol (MCP):** An open standard governing how an agent discovers and invokes external tools (`Agent <-> MCP <-> Tools`), enabling tool servers to be added or swapped without modifying agent code.
3. **Agent-to-Agent Protocol (A2A):** An open standard governing direct peer-to-peer communication, capability discovery, and structured task handoffs between independent agents (`Agent <-> A2A <-> Agent`) across teams or frameworks.

Functionally: **MCP connects an agent to tools; A2A connects an agent to other agents.**

---

# 12.5 Applications: Domain-Specific Chatbots, RAG, and Production Deployment

Domain-specific chatbots illustrate the gap between minimal RAG prototypes and compliant enterprise production systems, where governance, retrieval precision, and security determine reliability.

## Why Generic Chatbots Fail in Enterprise Settings

Deploying an ungrounded off-the-shelf LLM fails for three structural reasons:

1. **No Domain Context:** Generic pre-trained weights lack internal policies, proprietary workflows, and institutional knowledge.
2. **The Hallucination Gap:** On out-of-distribution queries, ungrounded models fabricate figures, contractual clauses, or procedures in confident prose, creating operational and legal liability.
3. **Cost and Scale Limits:** Context-window caps and per-token inference billing prevent stuffing large, evolving enterprise repositories directly into every prompt.

A **governed RAG architecture** resolves all three issues by pairing the LLM with a continuously updated, permission-controlled external source of truth queried on demand.

## Production Indexing and Query Execution Architecture

### Offline Indexing Discipline

Retrieval quality is bounded at index time by three choices:

1. **Chunking Strategy:** Overlapping text partitioning ensures clauses spanning chunk boundaries remain intact in at least one chunk; severed context at index time cannot be recovered by downstream prompting.
2. **Neural Embeddings:** Dense vector projections encode semantic similarity beyond exact lexical matching.
3. **Vector Database:** Production vector stores such as **Pinecone**, **Weaviate**, or **`pgvector`** (a PostgreSQL extension adding vector indexing directly inside relational databases) support millisecond-scale similarity search.

### Online Query Execution

Live user requests traverse four stages:

1. **Embed the Query:** Encode the query using the **exact same embedding model** used during offline indexing; mismatched models map text into incompatible vector spaces.
2. **Top-$k$ Cosine Similarity Retrieval:** Score query vector $u$ against indexed chunk vectors $v$ via cosine similarity:
   $$
   \cos(\theta) = \frac{u \cdot v}{\|u\|\|v\|}
   $$
   Normalizing the dot product $u \cdot v$ by $\|u\|\|v\|$ removes vector magnitude bias so passage length does not skew ranking, returning the $k$ semantically closest passages.
3. **Augmented Prompt Construction:** Inject the top-$k$ chunks alongside the query with strict grounding instructions.
4. **Grounded Generation:** Synthesize the reply exclusively from retrieved context, producing verifiable **citations** and end-to-end **audit trails** required in regulated sectors such as finance, healthcare, and law.

## Engineering Beyond the Prototype: The 13-Layer Production RAG Stack

Enterprise RAG platforms are structured across **thirteen defensive layers** addressing governance, retrieval precision, and security. Three layers are especially critical:

1. **Data Governance:** Ingest exclusively from authorized, version-controlled sources, and enforce **Role-Based Access Control (RBAC)** (*restricting data access according to a user's organizational role*) **at retrieval time rather than display time**. If RBAC checks run only after generation, restricted documents (e.g., executive payroll ranges) enter the LLM's context window and can leak via paraphrasing or prompt manipulation; filtering inside the retrieval query prevents unauthorized chunks from reaching the model.
2. **Retrieval Quality:** Dense vector search captures broad semantics but can miss exact identifiers such as product SKUs, statutory section numbers, or error codes (e.g., `ERR-4092`). Production pipelines stack three enhancements:
   - **Hybrid Search:** Combines dense semantic search with sparse lexical/keyword search so both paraphrases and exact tokens match.
   - **Metadata Filtering:** Pre-filters candidates by structured attributes (date, department, document version) so superseded policies do not contaminate current queries.
   - **Cross-Encoder Reranking:** Whereas bi-encoder vector search embeds query and chunk separately for speed, **reranking** feeds top candidate `(query, chunk)` pairs jointly into a **cross-encoder** that applies cross-text attention to re-score and elevate the highest-relevance passages. *(Terminology note: **reranking** orders retrieved passages by relevance, unrelated to LoRA matrix **rank** $r$ in Section 12.1.)*
3. **Security and Compliance:** Enforces automated **Personally Identifiable Information (PII)** redaction (scrubbing names, SSNs, emails, and account IDs before indexing or external API calls), **prompt injection defenses** (neutralizing adversarial instructions embedded in queries or retrieved documents attempting to override system rules), and **immutable audit logs** recording exact source chunks behind every generated output.

## Operating RAG as a Living Production System

Because enterprise documents evolve, user queries drift, and underlying models change, production RAG requires continuous lifecycle operations:

> [!summary] Production RAG Best Practices
> 1. **RAG Is Architecture, Not a Prompt:** Reliability depends on curated sources, overlapping chunking, matched embeddings, and hybrid/reranked retrieval rather than prompt phrasing alone.
> 2. **Trust Through Auditability:** Grounding in governed sources enables verifiable citations, retrieval-time RBAC enforcement, and regulatory compliance.
> 3. **Production Is a Living System:** Sustaining accuracy requires continuous monitoring, **human-in-the-loop (HITL)** review of flagged responses, automated **RAGAS** (*Retrieval-Augmented Generation Assessment*) suites measuring faithfulness and relevance, and regression testing across document or model updates.

---

# 12.6 Experiential Learning: LoRA Fine-Tuning and Tool-Calling AI Agent Pipeline

The Week 12 Experiential Learning notebook (`Module_12_EL_.ipynb`) unifies PEFT and agentic execution in native PyTorch and Hugging Face `peft` by attaching LoRA adapters to a lightweight causal LLM, running a supervised fine-tuning loop over trainable adapter weights only, registering deterministic Python tools, and executing a **ReAct** (*Reason + Act*) control loop.

## Problem Framing and Experimental Setup

The pipeline implements four components:

1. Attach LoRA adapters (Hu et al., 2021) to a lightweight causal LLM using Hugging Face `peft`.
2. Execute a native PyTorch SFT loop optimizing exclusively the LoRA parameters.
3. Build a modular `TOOL_REGISTRY` mapping structured action calls to local Python functions.
4. Implement a `run_agent` loop performing regex-based action parsing, local execution, observation injection, and final synthesis.

### Environment and Hyperparameter Configuration

Executed in a SageMaker CPU kernel (`torch 2.14.0+cpu`, `transformers 4.57.6`, `peft 0.21.1`, `accelerate 1.15.0`), the lab uses `HuggingFaceTB/SmolLM2-135M-Instruct` ($135\text{M}$ parameters) with portable CUDA hooks ready when a GPU is available:

- **`allow_tf32=True`:** Enables NVIDIA TensorFloat-32 (`TF32`) matrix multiplication, preserving `float32` exponent range while trimming mantissa precision for Tensor Core acceleration (Week 1).
- **`attn_implementation="sdpa"`:** Dispatches PyTorch's fused **Scaled Dot-Product Attention** kernel (including FlashAttention backends where supported).
- **Mixed-Precision `autocast` and `GradScaler`:** Computes forward passes in `bfloat16` (if supported, matching `float32` exponent range) or `float16`; under `float16`, `GradScaler` scales loss upward prior to `backward()` and unscales before `optimizer.step()` to prevent gradient underflow.

| Component / Hyperparameter | Value / Setting |
| :--- | :--- |
| **Base Causal LLM** | `HuggingFaceTB/SmolLM2-135M-Instruct` ($135\text{M}$ parameters) |
| **Attention Implementation** | PyTorch Scaled Dot-Product Attention (`sdpa`) |
| **LoRA Rank ($r$)** | $r = 8$ |
| **LoRA Scaling (`lora_alpha`)** | $\alpha = 16$ |
| **Target Modules** | `["q_proj", "v_proj"]` (self-attention Query & Value projections) |
| **LoRA Dropout / Bias** | `lora_dropout = 0.05`, `bias = "none"`, `task_type = "CAUSAL_LM"` |
| **Chat Prompt Template** | ChatML (`<\|im_start\|>user ... <\|im_end\|>`, `<\|im_start\|>assistant ... <\|im_end\|>`) |
| **Tokenization & Padding** | `max_length = 128`; dynamic `DataCollatorForSeq2Seq` with `pad_to_multiple_of = 8` |
| **Optimizer & Learning Rate** | `AdamW` over trainable parameters only (`p.requires_grad`), $\eta = 3 \times 10^{-4}$ |
| **Training Schedule** | `batch_size = 2`, `epochs = 3`, $2$ instruction–action training pairs |
| **Agent Decoding Settings** | Greedy decoding (`do_sample = False`), `max_new_tokens = 64`, `max_steps = 3` |

## Implementation Walkthrough

### Part 1: Upfront Tokenization, LoRA Attachment, and Native PyTorch Training Loop

Five implementation details govern Part 1:

- **Aliasing `pad_token` to `eos_token`:** Causal LLMs often lack a dedicated pad token; setting `tokenizer.pad_token = tokenizer.eos_token` enables safe batching.
- **ChatML Formatting & Causal LM Label Shifting:** `prepare_data` wraps `(instruction, response)` pairs in ChatML tags and sets `labels = tensor_ids.clone()`. `AutoModelForCausalLM` shifts `labels` internally by one position so logits at step $t$ compute cross-entropy against token $t + 1$.
- **Dynamic Padding with `-100` Label Masking:** `DataCollatorForSeq2Seq(tokenizer, pad_to_multiple_of=8)` pads each mini-batch to the batch's longest sequence (rounded to a multiple of $8$ for Tensor Core alignment) and assigns `-100` (PyTorch's cross-entropy ignore index) to padded label positions.
- **`LoraConfig` and $\alpha / r$ Scaling:** `get_peft_model` freezes $W_0$ (`requires_grad = False`) and injects $A, B$ onto `q_proj` and `v_proj` ($<1\%$ trainable parameters). The low-rank branch is scaled by $\frac{\alpha}{r} = \frac{16}{8} = 2$, decoupling update magnitude from rank $r = 8$, with `lora_dropout=0.05` and `bias="none"`.
- **Filtered `AdamW` Optimizer States:** Passing `filter(lambda p: p.requires_grad, model.parameters())` allocates AdamW moments strictly for LoRA matrices; `optimizer.zero_grad(set_to_none=True)` and `pin_memory`/`non_blocking=True` reduce overhead.

```python
import os
import torch
from torch.optim import AdamW
from torch.utils.data import DataLoader, Dataset
from peft import LoraConfig, get_peft_model
from transformers import AutoModelForCausalLM, AutoTokenizer, DataCollatorForSeq2Seq

# 1. Hardware & System Speedups
torch.backends.cuda.matmul.allow_tf32 = True
torch.backends.cudnn.allow_tf32 = True
os.environ["TOKENIZERS_PARALLELISM"] = "true"

device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

# 2. Ultra-Lightweight Model (135M parameters)
MODEL_ID = "HuggingFaceTB/SmolLM2-135M-Instruct"

tokenizer = AutoTokenizer.from_pretrained(MODEL_ID, use_fast=True)
if tokenizer.pad_token is None:
    tokenizer.pad_token = tokenizer.eos_token


# 3. Upfront Tokenization
def prepare_data(data, tokenizer):
    formatted_texts = [
        f"<|im_start|>user\n{item['instruction']}<|im_end|>\n<|im_start|>assistant\n{item['response']}<|im_end|>"
        for item in data
    ]
    encodings = tokenizer(formatted_texts, truncation=True, max_length=128)

    samples = []
    for input_ids in encodings["input_ids"]:
        tensor_ids = torch.tensor(input_ids, dtype=torch.long)
        samples.append({"input_ids": tensor_ids, "labels": tensor_ids.clone()})
    return samples


class FastInstructionDataset(Dataset):
    def __init__(self, samples):
        self.samples = samples

    def __len__(self):
        return len(self.samples)

    def __getitem__(self, idx):
        return self.samples[idx]


# 4. Load Base Model
model = AutoModelForCausalLM.from_pretrained(
    MODEL_ID,
    torch_dtype=(
        torch.bfloat16
        if (torch.cuda.is_available() and torch.cuda.is_bf16_supported())
        else torch.float16
    ),
    attn_implementation="sdpa",
).to(device)

# 5. Attach LoRA Adapters
peft_config = LoraConfig(
    r=8,
    lora_alpha=16,
    target_modules=["q_proj", "v_proj"],
    lora_dropout=0.05,
    bias="none",
    task_type="CAUSAL_LM",
)
model = get_peft_model(model, peft_config)

# 6. Toy Tool-Calling Dataset & Dynamic Padding DataLoader
training_data = [
    {
        "instruction": "What is 45 multiplied by 12?",
        "response": "ACTION: calculator(expr='45 * 12')",
    },
    {
        "instruction": "Check the current weather in Tokyo.",
        "response": "ACTION: get_weather(location='Tokyo')",
    },
]

dataset = FastInstructionDataset(prepare_data(training_data, tokenizer))
data_collator = DataCollatorForSeq2Seq(
    tokenizer, pad_to_multiple_of=8, return_tensors="pt"
)

dataloader = DataLoader(
    dataset,
    batch_size=2,
    shuffle=True,
    collate_fn=data_collator,
    pin_memory=(device.type == "cuda"),
)

# 7. Optimizer & Lightweight Training Loop
use_bf16 = device.type == "cuda" and torch.cuda.is_bf16_supported()
optimizer = AdamW(filter(lambda p: p.requires_grad, model.parameters()), lr=3e-4)
scaler = (
    torch.amp.GradScaler("cuda")
    if (device.type == "cuda" and not use_bf16)
    else None
)

model.train()
epochs = 3
dtype = torch.bfloat16 if use_bf16 else torch.float16

for epoch in range(epochs):
    total_loss = 0.0
    for batch in dataloader:
        input_ids = batch["input_ids"].to(device, non_blocking=True)
        attention_mask = batch["attention_mask"].to(device, non_blocking=True)
        labels = batch["labels"].to(device, non_blocking=True)

        optimizer.zero_grad(set_to_none=True)

        with torch.amp.autocast(device_type=device.type, dtype=dtype):
            outputs = model(
                input_ids=input_ids,
                attention_mask=attention_mask,
                labels=labels,
            )
            loss = outputs.loss

        if scaler:
            scaler.scale(loss).backward()
            scaler.step(optimizer)
            scaler.update()
        else:
            loss.backward()
            optimizer.step()

        total_loss += loss.item()

    print(f"Epoch [{epoch + 1}/{epochs}] - Average Loss: {total_loss / len(dataloader):.4f}")
```

### Part 2: Modular Tool Registry and System Prompt

Part 2 defines the PEAS actuators with two structural safeguards:

- **Input Sanitization in `calculator`:** Passing raw model text into `eval()` creates an arbitrary code-execution vulnerability. Applying the whitelist `re.sub(r"[^0-9\+\-\*\/\(\)\.]", "", expr)` restricts input to arithmetic tokens, while `try/except` returns syntax errors as string observations.
- **Decoupled `TOOL_REGISTRY` and Explicit `SYSTEM_PROMPT` Contract:** Mapping tool identifiers to functions decouples dispatch from the loop, while `SYSTEM_PROMPT` specifies the exact `ACTION: tool_name(param='value')` syntax.

```python
import re

def calculator(expr: str) -> str:
    """Evaluates mathematical expressions safely."""
    try:
        clean_expr = re.sub(r"[^0-9\+\-\*\/\(\)\.]", "", expr)
        result = eval(clean_expr)
        return f"Calculated Result: {result}"
    except Exception as e:
        return f"Calculation Error: {str(e)}"


def get_weather(location: str) -> str:
    """Simulates fetching real-time weather data."""
    weather_db = {
        "tokyo": "Sunny, 22°C",
        "london": "Rainy, 14°C",
        "new york": "Partly Cloudy, 18°C",
    }
    return weather_db.get(
        location.lower(), f"Weather data unavailable for {location}."
    )


TOOL_REGISTRY = {
    "calculator": calculator,
    "get_weather": get_weather,
}

SYSTEM_PROMPT = """You are a helpful assistant with access to tools.
To call a tool, output exactly: ACTION: tool_name(param='value')
Available Tools:
- calculator(expr='string'): Evaluates simple math expressions.
- get_weather(location='string'): Fetches weather status for a city.
"""
```

### Part 3: ReAct-Style Agent Control Loop

`run_agent` implements the **Observe $\to$ Reason $\to$ Act $\to$ Refine** loop across four mechanics:

- **Inference Mode & Greedy Decoding:** `model.eval()` disables dropout, `torch.no_grad()` disables autograd graph construction, and `do_sample=False` enforces deterministic greedy decoding.
- **Isolating Newly Generated Tokens:** Slicing `output_ids[0][inputs.input_ids.shape[1]:]` strips the input prompt from `model.generate()` output.
- **Regex Tool Dispatch:** Matching `re.search(r"ACTION:\s*(\w+)\((.*?)\)", generated_text)` extracts the tool name and quoted argument, invokes `TOOL_REGISTRY[tool_name]`, and appends `<|im_start|>user\nOBSERVATION: {observation}<|im_end|>` to `conversation` for up to `max_steps=3`.
- **Termination Branches:** Unrecognized tools log `[Tool Error]` and break; completions lacking an `ACTION:` directive return immediately as `[Final Answer]`.

```python
def run_agent(query: str, model, tokenizer, max_steps=3):
    model.eval()
    conversation = (
        f"<|im_start|>system\n{SYSTEM_PROMPT}<|im_end|>\n"
        f"<|im_start|>user\n{query}<|im_end|>\n"
        f"<|im_start|>assistant\n"
    )

    for step in range(max_steps):
        inputs = tokenizer(conversation, return_tensors="pt").to(device)

        with torch.no_grad():
            output_ids = model.generate(
                **inputs,
                max_new_tokens=64,
                pad_token_id=tokenizer.pad_token_id,
                do_sample=False,
            )

        generated_text = tokenizer.decode(
            output_ids[0][inputs.input_ids.shape[1]:], skip_special_tokens=True
        ).strip()
        print(f"\n[Agent Thought/Action - Step {step + 1}]: {generated_text}")

        # Parse structured tool invocation: ACTION: tool_name(param='value')
        match = re.search(r"ACTION:\s*(\w+)\((.*?)\)", generated_text)

        if match:
            tool_name, raw_args = match.group(1), match.group(2)

            if tool_name in TOOL_REGISTRY:
                arg_match = re.search(r"\w+=['\"](.*?)['\"]", raw_args)
                arg_val = arg_match.group(1) if arg_match else raw_args.strip("'\"")

                observation = TOOL_REGISTRY[tool_name](arg_val)
                print(f"[Tool Observation]: {observation}")

                conversation += (
                    f"{generated_text}\n<|im_end|>\n"
                    f"<|im_start|>user\nOBSERVATION: {observation}<|im_end|>\n"
                    f"<|im_start|>assistant\n"
                )
            else:
                print(f"[Tool Error]: Unrecognized tool '{tool_name}'")
                break
        else:
            print(f"\n[Final Answer]: {generated_text}")
            return generated_text


# Execute Agent Query Test
query = "What is the result of 45 multiplied by 12?"
run_agent(query, model, tokenizer)
```

## Executed Outputs, Critical Analysis, and Takeaways

### Fine-Tuning Loss Progression

Running $3$ epochs over the $2$-sample batch on `HuggingFaceTB/SmolLM2-135M-Instruct` yielded a monotonic reduction in average cross-entropy loss:

| Epoch | Average Training Loss |
| :---: | :---: |
| $1 / 3$ | `3.3036` |
| $2 / 3$ | `3.2601` |
| $3 / 3$ | `3.2133` |

This trajectory verifies gradient flow through the `q_proj` and `v_proj` low-rank adapter matrices while the base model remained frozen.

### Agent Test Execution Output

Testing `"What is the result of 45 multiplied by 12?"` produced the following Step 1 output and terminated without entering the `ACTION:` branch:

```text
[Agent Thought/Action - Step 1]: To find the result of 45 multiplied by 12, we can use the multiplication table of 12. The multiplication table for 12 is:
12 = 1 × 12
12 = 2 × 12
12 = 4 × 12

[Final Answer]: To find the result of 45 multiplied by 12, we can use the multiplication table of 12. The multiplication table for 12 is:
12 = 1 × 12
12 = 2 × 12
12 = 4 × 12
```

> [!warning] Diagnostic Insight from the Executed Output
> Two compounding fine-tuning failures explain why the model hallucinated arithmetic (`12 = 2 × 12`, `12 = 4 × 12`) instead of emitting `ACTION: calculator(expr='45 * 12')`:
> 1. **Insufficient Optimization Updates:** Training $2$ samples with `batch_size = 2` for $3$ epochs executed only **$3$ total gradient steps**, reducing loss slightly from `3.3036` to `3.2133` without overriding pre-trained conversational defaults.
> 2. **Train–Inference Formatting Mismatch:** `prepare_data` omitted `SYSTEM_PROMPT`, whereas `run_agent` prepended `<|im_start|>system\n{SYSTEM_PROMPT}<|im_end|>`, reproducing the formatting mismatch flagged in Section 12.2. Additionally, the incorrect multiplication output confirms why small LLMs require deterministic tool execution for arithmetic.

### Key Takeaways from the Experiential Learning Pipeline

- **Parameter Efficiency in Practice:** Attaching LoRA adapters ($r = 8$, $\alpha = 16$) to `q_proj` and `v_proj` keeps trainable parameters below $1\%$ of model size and restricts `AdamW` state allocation strictly to adapter weights.
- **Explicit Trigger Conventions Simplify Parsing:** Standardizing calls around `ACTION: tool_name(param='value')` enables deterministic regex dispatch.
- **Grounding via Observation Feedback:** Injecting tool results as `OBSERVATION:` turns anchors subsequent reasoning in deterministic computation and external state.

Week 12 completes the operational progression from weights (PEFT/LoRA/QLoRA) to knowledge grounding (RAG) and action orchestration (Agents/MAS). Week 13 synthesizes the entire 12-week curriculum into comparative architectural and generative frameworks.

---

# Skeleton Index

## 12.1 LLM Fine-Tuning and LoRA

### Full Parameter Fine-Tuning vs. Parameter-Efficient Fine-Tuning (PEFT)

**Full Parameter Fine-Tuning**
- Define full parameter fine-tuning and trace its forward and backward execution flow, including the role of the language modeling head.
- Explain why GPU memory and compute scale with model size in full fine-tuning (weights, gradients, optimizer states, model parallelism), and state the parameter threshold requiring multi-GPU infrastructure.
- State the three defining trade-offs of full parameter fine-tuning, including the mechanism of catastrophic forgetting.

**Parameter-Efficient Fine-Tuning (PEFT)**
- Define PEFT structurally and philosophically with respect to pre-trained backbone weights.
- State the typical trainable parameter fraction, consumer GPU VRAM requirement, and benchmark accuracy profile of PEFT relative to full fine-tuning.
- Contrast the three PEFT families (LoRA, adapter modules, prompt/prefix tuning) by parameter placement and steering mechanism.

**Choosing Between Full Fine-Tuning and PEFT**
- Compare full fine-tuning and PEFT across parameter updates, knowledge preservation, hardware cost, and multi-task serving.
- Formulate the decision criterion separating PEFT as the pragmatic default from full fine-tuning.

### Low-Rank Adaptation (LoRA)

**Low-Rank Matrix Decomposition**
- State the empirical hypothesis justifying low-rank factorization of $\Delta W$, and distinguish linear-algebraic *rank* in LoRA from ranking concepts elsewhere in the course.
- Define LoRA mathematically: specify the shapes of $W_0$, $\Delta W$, $B$, and $A$, state $W'$ and the forward-pass output $h$, and trace the projection dimensions along the trainable branch.
- Derive the trainable parameter counts before and after low-rank decomposition, evaluate the reduction on a concrete square matrix, and state typical rank ranges and parameter-reduction magnitudes.

**Attachment Points Inside Transformer Layers**
- Identify the Transformer attention projections (and optional layers) targeted by LoRA and explain how parallel attachment preserves network depth.
- State the three structural properties resulting from parallel low-rank attachment.

**Initialization Strategy and Training Stability**
- Specify LoRA's asymmetric initialization for $A$ and $B$, and explain why initializing both randomly or both to zero fails.
- Explain the three consequences of asymmetric initialization for step-zero behavior, gradient flow and memory relief, and convergence stability.

**Memory Footprint, Weight Merging, and Classic Adapters Compared**
- Quantify LoRA's parameter reduction, GPU VRAM reduction, and inference latency impact at $175\text{B}$ scale, and distinguish the two meanings of *adapter*.
- Explain how offline weight merging removes inference latency and enables multi-tenant serving.
- Contrast LoRA with classic sequential adapters across placement, compute graph depth, and production inference latency.

## 12.2 Advanced PEFT Techniques (QLoRA) and Fine-Tuning Pipeline

### Taxonomy of PEFT Methods
- Explain why standard LoRA can still exceed single-GPU VRAM at $70\text{B}$-parameter scale and state the full fine-tuning VRAM requirement at that scale.
- Classify and distinguish the three structural PEFT families: additive, reparameterization, and selective methods.

### Prompt Tuning and Prefix Tuning
- Distinguish discrete text prompts from continuous virtual tokens (*soft prompts*), and explain how virtual-token methods steer a frozen network.
- Differentiate prompt tuning from prefix tuning based on layer placement.
- State the expressiveness limitation of virtual-token methods relative to adapters/LoRA and identify their target regime.

### QLoRA: Quantized Low-Rank Adaptation
- Define QLoRA by specifying the numerical precisions of the frozen base model and trainable adapters.
- Explain how `NF4` distributes quantization levels relative to uniform quantization, contrast low-bit inference quantization with QLoRA's storage-vs.-compute decoupling, and explain why adapters remain in higher precision.
- Quantify the $70\text{B}$-model VRAM comparison between full fine-tuning and QLoRA and state the resulting hardware feasibility.

**Decision Matrix: Selecting a PEFT Strategy**
- Construct a decision matrix selecting among LoRA, QLoRA, prompt/prefix tuning, and full fine-tuning by structural family, hardware limits, dataset scale, and task complexity.

### End-to-End Fine-Tuning Pipeline

**Stage 1: Dataset Preparation**
- State the three dataset curation practices (sample triple schema, serialization format and streaming/sharding advantage, quality control).
- Trace the four-step data transformation pipeline from raw data to training batches.
- Diagnose the train–inference formatting mismatch failure mode.

**Stage 2: The Training Loop (Supervised Fine-Tuning)**
- State the SFT optimization objective and explain how it modifies the model's output probability distribution relative to pre-training and RLHF.
- Explain why selecting full fine-tuning versus PEFT/LoRA is a critical pre-training commitment.

**Stage 3: Evaluation**
- Describe the three complementary forms of validation evidence required after fine-tuning.
- Explain how to diagnose overfitting from training and validation loss curves.
- Explain why qualitative review remains necessary alongside quantitative metrics, and summarize the three practical principles of fine-tuning.

## 12.3 Retrieval-Augmented Generation (RAG) and AI Agents

**Four Meanings of Memory**
- Distinguish the four meanings of *memory* encountered in LLM engineering (VRAM, parametric weights, non-parametric external stores, agent conversational state).

### Retrieval-Augmented Generation (RAG)
- Identify the three structural limitations of standalone LLMs motivating RAG, explain hallucination versus grounding, and define RAG architecturally.
- Contrast fine-tuning and RAG in terms of what each alters in an LLM system, and list enterprise RAG use cases.

**Offline Indexing Pipeline**
- Explain why RAG separates offline indexing from online querying, trace the four offline indexing stages (ingest, split, embed, store), and name standard tools for each.
- Explain how recursive character splitting operates and why chunk overlap preserves boundary context.
- Outline the LangChain code flow for loading a PDF into `Document` objects, chunking, embedding, and persisting to Chroma.

**Online Query-Time Pipeline**
- Trace the three stages of online query execution (retrieval, augmentation, generation).
- Explain the roles of top-$k$ retrieval and sampling temperature in factual RAG.
- **Worked Example:** Assemble a source-grounded LangChain online QA pipeline that retrieves the top $k = 4$ chunks from an existing Chroma vector store, enforces deterministic generation (`temperature=0`), returns source documents for auditability, and answers a query about a refund policy.
- Summarize the four architectural benefits of RAG over retraining.

### Introduction to AI Agents
- Contrast an LLM-powered AI agent with a Reinforcement Learning agent from Week 11.

**The PEAS Framework**
- Define the four PEAS components with a concrete example, and explain why specifying them upfront prevents scope creep.

**From Rule-Based Reflex Agents to LLM-Powered Autonomous Agents**
- Contrast rule-based reflex agents with LLM-powered autonomous agents.
- Define the four interdependent capabilities of LLM agents (goal decomposition, planning, tool use, self-correction) and state the consequence of removing any one.

**The Core Agent Loop: Observe–Reason–Act–Refine**
- Trace the four stages of the continuous agent loop and explain how it differs from one-shot LLM generation.

**Enterprise Agent Engineering: Google Agent Development Kit (ADK) for Java**
- Explain why Java-native agent orchestration matters for enterprise stacks (including ERP systems), and state the four core capabilities of Google ADK.

## 12.4 Agentic RAG and Agent Orchestration

### Agentic RAG
- Contrast static single-shot RAG with Agentic RAG, define Agentic RAG, and explain its three architectural consequences (decision layer, autonomy, token efficiency vs. latency).

**The Five-Stage Agentic Retrieval Loop**
- Trace all five stages of the agentic retrieval loop (query input, router/planner, multi-store tool execution, evaluator, synthesizer) and explain the role of the iterative return path on multi-hop queries.

**Core Capabilities and Engineering Trade-Offs**
- Explain the three capabilities powering Agentic RAG (planning/decomposition, multi-source routing, real-time self-correction).
- Explain the design principle that intelligence resides in the workflow and how distinct models map to planner, evaluator, and generator roles.
- Specify when Agentic RAG justifies added latency and complexity versus when static single-shot RAG is preferable.

### Multi-Agent Systems (MAS) and Agent Orchestration
- Name and define the four foundational principles of agency.

**The Single-Agent Bottleneck**
- Define the three single-agent failure modes (context pollution, expertise mismatch, sequential latency) and map each to its multi-agent remedy.

**Multi-Agent Partitioning**
- Define a Multi-Agent System (MAS), trace the canonical orchestrator–coder–researcher–reviewer–aggregation topology, and state its primary trade-off.

**Four Production Orchestration Patterns**
- Compare prompt chaining, routing, parallelization, and orchestrator–workers across visual shape, execution mechanism, strengths, and complexity trade-offs.
- State the practical escalation rule for selecting orchestration patterns.

**Technical Infrastructure and Interoperability Protocols**
- Explain why orchestration acts as the enterprise control plane.
- Define state management (including checkpointing), MCP, and A2A, and state the exact functional boundary separating MCP from A2A.

## 12.5 Applications: Domain-Specific Chatbots, RAG, and Production Deployment

### Why Generic Chatbots Fail in Enterprise Settings
- Identify the three structural failure modes of ungrounded chatbots in enterprises and explain how governance separates production RAG from prototypes.

### Production Indexing and Query Execution Architecture

**Offline Indexing Discipline**
- Explain the three offline indexing levers (overlapping chunking, neural embeddings, vector databases including `pgvector`) and why index-time chunking errors cannot be fixed downstream.

**Online Query Execution**
- Trace the four online query stages, explain why indexing and query embedding models must match strictly, write and interpret cosine similarity retrieval, and explain how grounded generation provides auditability.

### Engineering Beyond the Prototype: The 13-Layer Production RAG Stack
- Explain the purpose of the 13-layer production RAG stack and detail mechanisms in three critical layers: data governance (including retrieval-time vs. display-time RBAC enforcement), retrieval quality (hybrid search, metadata filtering, cross-encoder reranking vs. LoRA rank), and security and compliance (PII redaction, prompt injection defenses, immutable audit logs).

### Operating RAG as a Living Production System
- Summarize the three closing production RAG principles, including monitoring, HITL review, automated RAGAS evaluation, and regression testing.

## 12.6 Experiential Learning: LoRA Fine-Tuning and Tool-Calling AI Agent Pipeline

### Problem Framing, Setup, and LoRA Fine-Tuning Implementation
- **Experiential Learning Task:** Given a lightweight causal LLM (`HuggingFaceTB/SmolLM2-135M-Instruct`), design an end-to-end native PyTorch and Hugging Face `peft` pipeline that: (1) formats instruction–action pairs into ChatML templates and tokenizes them with dynamic padding, (2) attaches LoRA adapters to the self-attention Query and Value projection matrices, (3) runs a mixed-precision fine-tuning loop updating only trainable adapter parameters, (4) defines a modular `TOOL_REGISTRY` containing safe `calculator` and simulated `get_weather` functions alongside an explicit tool-calling `SYSTEM_PROMPT`, and (5) executes a multi-step ReAct-style `run_agent` loop that parses `ACTION: tool_name(param='value')` calls via regex, runs local functions, and feeds `OBSERVATION:` results back into the conversation context.
- Explain the roles of `allow_tf32`, `sdpa`, `autocast`, and `GradScaler`.
- Explain how ChatML tokenization, causal LM label shifting, dynamic padding, and `-100` label masking interact in data preparation.
- Explain each `LoraConfig` hyperparameter (including $\alpha / r$ scaling) and specify which parameters are passed to `AdamW` and why.
- Explain how `calculator` sanitizes inputs, how `run_agent` slices newly generated tokens, and how it branches on matched tools, unrecognized tools, and direct final answers.

### Executed Outputs, Critical Analysis, and Takeaways
- Analyze the executed training loss trajectory across epochs and explain what it confirms about LoRA gradient flow.
- Evaluate the executed agent output on `"What is the result of 45 multiplied by 12?"` and diagnose the optimization and prompt-formatting causes behind the observed behavior.
- Summarize the three key takeaways from integrating LoRA fine-tuning with a structured tool-calling agent loop.
