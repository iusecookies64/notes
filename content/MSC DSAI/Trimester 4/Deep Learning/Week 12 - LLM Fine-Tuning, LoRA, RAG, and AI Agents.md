# 12.1 LLM Fine-Tuning and LoRA

Once a large language model (LLM) has finished pre-training on massive corpora of general text, it possesses broad linguistic competence and world knowledge, yet it is rarely specialized for a particular downstream domain, output format, or operational workflow. The central engineering question after pre-training is therefore two-fold: *how do we adapt the model to a specific task, and how do we make that adaptation computationally affordable?*

Two fundamentally different philosophies answer this question. One route updates every single weight and bias across the entire neural network—known as **full parameter fine-tuning**. The other route freezes nearly the entire pre-trained backbone and trains only a tiny fraction of newly introduced or selectively unfrozen parameters—known as **parameter-efficient fine-tuning (PEFT)**. Understanding both routes in architecture, philosophy, and memory economics establishes the core vocabulary for modern LLM adaptation: frozen weights, trainable parameters, low-rank updates, adapters, and inference-time weight merging.

## Full Parameter Fine-Tuning vs. Parameter-Efficient Fine-Tuning (PEFT)

### Full Parameter Fine-Tuning

Full parameter fine-tuning is the most direct adaptation strategy, and every parameter-efficient technique is benchmarked against it. Rather than assuming pre-trained representations should remain untouched, full fine-tuning allows the target task's loss signal to reshape representations throughout the entire network.

> [!abstract] Definition: Full Parameter Fine-Tuning
> **Full parameter fine-tuning** is an adaptation strategy in which all layers of a pre-trained foundation model are unfrozen and every weight and bias across the entire network is updated via end-to-end backpropagation on task-specific labeled data.

In its technical execution flow, task-specific labeled examples enter the loaded pre-trained foundation model with every layer unfrozen. During backpropagation, gradients propagate continuously through every transformer layer—from the input embeddings all the way through the intermediate attention and feed-forward blocks to the output language modeling head—updating every parameter to yield a completely re-specialized model.

Because every parameter receives a gradient update, GPU memory must hold not only the model weights themselves, but also the corresponding gradients and optimizer states for all parameters. Consequently, compute and memory costs mirror those of pre-training and scale linearly with model size. In practice, full fine-tuning often demands hundreds of gigabytes of GPU memory, making it prohibitive for models exceeding $7\text{B}$ parameters without specialized cluster infrastructure or model parallelism.

Three defining properties summarize the trade-offs of full fine-tuning:

1. **Maximum Adaptability:** Updating the full parameter space provides the highest performance ceiling for deeply specialized domains, provided sufficient high-quality labeled data is available.
2. **Catastrophic Forgetting:** Because all weights are free to move, over-training on a narrow dataset can overwrite and distort the foundational general-purpose knowledge acquired during pre-training.
3. **High Resource Bar:** The linear scaling of memory and compute renders full fine-tuning practically infeasible on consumer or mid-tier hardware without distributed model-parallelism strategies.

### Parameter-Efficient Fine-Tuning (PEFT)

If full fine-tuning treats the pre-trained model as completely malleable, parameter-efficient fine-tuning takes the opposite philosophical stance: the pre-trained model already encodes rich general knowledge that should be *preserved*, not rewritten.

> [!abstract] Definition: Parameter-Efficient Fine-Tuning (PEFT)
> **Parameter-efficient fine-tuning (PEFT)** is a family of adaptation methods in which the vast majority of pre-trained model weights are frozen—receiving zero gradient updates—while only a compact subset of newly added modules or selected parameters are trained to steer model behavior for the target task.

Three empirical figures explain why PEFT shifted from being viewed as a resource-constrained compromise to becoming the industry standard:

- **Tiny Trainable Footprint:** Typically only $0.1\%$ to $1\%$ of parameters are trained relative to the full model size.
- **Accessible Hardware Requirements:** Fine-tuning becomes feasible on consumer-grade GPUs, even with as little as $16\text{ GB}$ of video memory (VRAM).
- **Comparable Performance:** Across most standard benchmarks, PEFT matches full fine-tuning closely, routinely delivering more than $95\%$ of full fine-tuning performance at a small fraction of the compute and memory cost.

In practice, three major PEFT families dominate, distinguished primarily by *where* their trainable parameters are placed:

1. **Low-Rank Adaptation (LoRA):** Injects pairs of small, trainable low-rank decomposition matrices ($A$ and $B$) in parallel alongside frozen attention weight matrices.
2. **Adapter Modules:** Inserts small bottleneck neural layers sequentially between transformer sub-layers, projecting wide hidden representations down to a narrow bottleneck, applying a transformation, and projecting back up so only the narrow bottleneck weights are trained.
3. **Prompt Tuning and Prefix Tuning:** Leaves all model weights completely untouched and instead prepends learnable continuous virtual tokens to the input sequence (or layer activations).

### Choosing Between Full Fine-Tuning and PEFT

Deciding between full fine-tuning and PEFT comes down to weighing marginal accuracy gains against hardware constraints, data scale, and serving requirements.

| Criterion | Full Parameter Fine-Tuning | Parameter-Efficient Fine-Tuning (PEFT / LoRA) |
| :--- | :--- | :--- |
| **Parameters Updated** | $100\%$ of weights and biases | Typically $0.1\%$ to $1\%$ (compact modules) |
| **Pre-Trained Knowledge** | Vulnerable to catastrophic forgetting | Preserved via frozen backbone weights |
| **Hardware & Cost** | Pre-training scale; hundreds of GBs VRAM; prohibitive above $7\text{B}$ without clusters | Consumer/mid-tier GPUs (down to $16\text{ GB}$ VRAM) |
| **Multi-Task Serving** | Requires storing a separate full copy of the model per task | One frozen base model + lightweight swappable task deltas |
| **Best-Fit Scenario** | Maximum precision required, large proprietary datasets, high-resource infrastructure | Rapid domain adaptation, limited hardware, multiple task-specific variants |

> [!note] Pragmatic Default, Not an Absolute Rule
> For most real-world applications, PEFT (and LoRA specifically) is the pragmatic default because it achieves $>95\%$ of full fine-tuning quality at a tiny fraction of the cost. However, when the final few percentage points of accuracy carry substantial value—and both large proprietary datasets and cluster-scale infrastructure are available—full fine-tuning retains the highest theoretical performance ceiling.

## Low-Rank Adaptation (LoRA)

To appreciate the engineering elegance of LoRA, consider the concrete bottleneck of adapting a frontier-scale model such as GPT-3, which contains $175\text{B}$ parameters. Performing full fine-tuning requires maintaining gradients and optimizer states for all $175\text{B}$ weights simultaneously, consuming hundreds of gigabytes of GPU memory and huge storage overhead for every downstream checkpoint. LoRA resolves this bottleneck with a simple goal: *match full fine-tuning quality while freezing the pre-trained weights entirely and training only compact, task-specific weight updates.*

### Low-Rank Matrix Decomposition

Why is it even possible to capture a meaningful behavioral shift in a massive weight matrix using a tiny fraction of its parameters? LoRA rests on a crucial empirical observation: **weight updates learned during fine-tuning reside in a low-dimensional intrinsic subspace.** Rather than needing every independent degree of freedom in a full $N \times M$ update matrix $\Delta W$, a low-rank factorization of rank $r \ll \min(N, M)$ captures the essential task-specific directions without wasting capacity on directions that do not affect the target task.

> [!abstract] Definition: Low-Rank Adaptation (LoRA)
> Given a frozen pre-trained weight matrix $W_0 \in \mathbb{R}^{N \times M}$, **Low-Rank Adaptation (LoRA)** constrains its task-specific weight update $\Delta W \in \mathbb{R}^{N \times M}$ to a low-rank decomposition formed by the product of two trainable matrices $B \in \mathbb{R}^{N \times r}$ and $A \in \mathbb{R}^{r \times M}$, where the rank $r \ll \min(N, M)$:
> $$
> W' = W_0 + \Delta W = W_0 + BA
> $$
> During the forward pass on an input vector $x \in \mathbb{R}^{M}$, the input travels through the frozen backbone and the low-rank branch in parallel, and their outputs are summed:
> $$
> h = W_0 x + \Delta W x = W_0 x + BAx
> $$

Look closely at what happens geometrically along the lower (trainable) branch. First, $A \in \mathbb{R}^{r \times M}$ projects the $M$-dimensional input vector $x$ down into a compact $r$-dimensional bottleneck space. Next, $B \in \mathbb{R}^{N \times r}$ projects that $r$-dimensional representation back up to the $N$-dimensional output space. Finally, this task-specific correction $BAx$ is added element-wise to the frozen pre-trained output $W_0 x$.

Counting the trainable parameters immediately reveals the magnitude of the compression:

$$
\begin{aligned}
\text{Full update parameters } (\Delta W) &= N \times M \\
\text{LoRA update parameters } (A \text{ and } B) &= (r \times M) + (N \times r) = r(N + M)
\end{aligned}
$$

Because $r$ is typically chosen between $4$ and $16$ while $N$ and $M$ are in the thousands, replacing $N \times M$ with $r(N + M)$ routinely produces a $100\times$ to $1000\times$ reduction in trainable parameters per adapted matrix, while still expressing rich task-specific adjustments.

### Attachment Points Inside Transformer Layers

Where inside a transformer block should these parallel low-rank branches be attached? Crucially, LoRA does **not** extend model depth and does **not** insert new sequential layers into the network. Instead, it attaches as a parallel bypass branch alongside existing linear projection matrices.

In standard practice, LoRA targets the **Query ($Q$)** and **Value ($V$)** projection matrices inside the self-attention layers—leaving the Key ($K$) and Output ($O$) projections frozen—and can optionally be attached to the feed-forward (MLP) layers as well. Three structural properties follow directly from this attachment design:

1. **Frozen Backbone Integrity:** Because $W_0$ receives zero gradient updates throughout training, nothing the base model learned during pre-training can be overwritten.
2. **Parallel Low-Rank Path:** Every input $x$ passes through $W_0$ and the $A \to B$ path simultaneously rather than sequentially.
3. **Additive Output Fusion:** The outputs of both paths simply sum at the layer exit ($h = W_0 x + BAx$), keeping the representation dimensionality unchanged.

### Initialization Strategy and Training Stability

A subtle yet indispensable detail of LoRA is how matrices $A$ and $B$ are initialized before gradient descent begins. Suppose both $A$ and $B$ were initialized randomly; then at step zero, $\Delta W = BA \neq \mathbf{0}$, injecting random noise into every adapted attention projection and immediately disrupting the finely calibrated pre-trained weights.

To prevent this instability, LoRA uses an asymmetric initialization:

- **Matrix $B$ is initialized to all zeros ($B = \mathbf{0}$).**
- **Matrix $A$ is initialized with random Gaussian values.**

At the start of training, the product $\Delta W = BA = \mathbf{0}$ is identically zero. This guarantees three practical benefits:

1. **Exact Pre-Trained Baseline:** On iteration zero, $W' = W_0 + \mathbf{0} = W_0$, so the adapted model behaves identically to the pre-trained model with zero initial disruption.
2. **Non-Zero Gradient Flow & Memory Relief:** Initializing $A$ with random Gaussian values breaks symmetry so gradients have meaningful directions to flow during the first backward pass. Meanwhile, because gradients flow exclusively through $A$ and $B$, frozen $W_0$ requires no gradient storage or optimizer states, delivering immediate VRAM savings.
3. **Stable Convergence:** Starting from an exact identity perturbation avoids the training instability typical of randomly initialized adapter modules.

### Memory Footprint, Weight Merging, and Classic Adapters Compared

Why did LoRA rapidly displace classic sequential adapter layers as the standard PEFT architecture in production? The payoff comes down to three concrete operational numbers—most strikingly illustrated on the $175\text{B}$-parameter GPT-3 benchmark:

- **$\sim 10{,}000\times$ Parameter Reduction:** Trainable parameters for GPT-3 ($175\text{B}$) drop to roughly $37\text{M}$.
- **$\sim 3\times$ Less GPU Memory:** Eliminating gradient and optimizer-state storage for the frozen backbone cuts total training VRAM by roughly three times relative to full fine-tuning, opening fine-tuning to consumer-grade hardware.
- **$0\text{ ms}$ Added Inference Latency:** Once training finishes, the low-rank update is folded directly into the base weights offline by computing $W' = W_0 + BA$.

Because $W'$ has the exact same matrix dimensions and requires the exact same number of matrix multiplications as $W_0$, no adapter branch remains in the compute graph at deployment time. Furthermore, in multi-tenant or multi-task serving, a single frozen base model $W_0$ can reside permanently in memory while lightweight task-specific $(A, B)$ adapter pairs are swapped in and out cheaply.

This structural difference separates LoRA decisively from traditional sequential adapter layers:

| Architectural Aspect | Classic Sequential Adapters | LoRA (Parallel + Merged) |
| :--- | :--- | :--- |
| **Placement** | Inserted sequentially between transformer blocks (`Layer -> Adapter -> Layer`) | Attached in parallel alongside frozen projection weights (`Q`, `V`) |
| **Compute Graph Depth** | Increases depth; each module waits for the previous one | Preserves original depth; parallel path during training |
| **Inference Latency** | Adds non-zero latency to every forward pass in production | $0\text{ ms}$ extra latency once $W' = W_0 + BA$ is merged offline |

---

# 12.2 Advanced PEFT Techniques (QLoRA) and Fine-Tuning Pipeline

While standard LoRA slashes trainable parameter counts and eliminates inference latency, the frozen base model itself still sits in GPU memory—typically in $16$-bit precision—which remains a hard barrier for massive models like $70\text{B}$-parameter LLMs. To complete the PEFT picture, we widen the toolkit in two directions: **downward in memory** via quantization (**QLoRA**), and **sideways in method** via continuous virtual-token tuning (**prompt tuning** and **prefix tuning**). We then step back from individual weight-adaptation mechanisms to examine the **end-to-end fine-tuning pipeline** required to turn raw data into a validated, production-worthy model.

## Taxonomy of PEFT Methods

Consider the concrete memory barrier of full fine-tuning at the $70\text{B}$-parameter scale: updating $100\%$ of weights while storing full gradients and optimizer states demands roughly $840\text{ GB}$ of VRAM—far beyond any single server node—while still risking catastrophic forgetting. A helpful analogy clarifies the PEFT philosophy: *full fine-tuning is like sending a master chef back to culinary school for twenty years just to learn one regional cuisine, whereas PEFT is a focused two-week specialization course that preserves all prior mastery while adding the target skill.*

Every PEFT technique encountered in the literature can be categorized into one of three structural families:

1. **Additive Methods:** Insert brand-new trainable adapter modules sequentially between existing transformer blocks.
2. **Reparameterization Methods:** Keep the architecture depth unchanged and decompose weight updates into low-rank matrices sitting in parallel alongside frozen weights (with LoRA as the canonical example).
3. **Selective Methods:** Introduce no new parameters at all; instead, they unfreeze and fine-tune only a carefully chosen subset of existing layers or components while keeping the rest of the stack frozen.

## Prompt Tuning and Prefix Tuning

Rather than modifying model weights or inserting bottleneck layers, prompt tuning and prefix tuning operate purely in activation and embedding space. Both share a single compelling intuition: instead of manually hand-crafting discrete text prompts, we can learn optimal **continuous embedding instructions** directly in vector space via backpropagation—which are far more expressive than sequences of discrete vocabulary words—while leaving every base weight completely frozen.

Despite sharing this continuous virtual-token philosophy, the two methods differ sharply in *where* their learned vectors act:

> [!abstract] Definition: Prompt Tuning vs. Prefix Tuning
> - **Prompt Tuning** prepends a single set of learnable continuous virtual tokens exclusively to the **input layer**, giving it the lightest memory and parameter footprint.
> - **Prefix Tuning** injects learned continuous prefix vectors that modify activations at **every transformer layer**, providing richer layer-by-layer control over the model's internal representations.

> [!warning] Expressiveness Caveat
> Although prompt tuning and prefix tuning avoid adapter overhead entirely, both approaches are significantly less expressive than adapter-based and reparameterization methods (such as LoRA) on complex downstream tasks. Consequently, they are best reserved for ultra-lightweight tasks where memory constraints are severe and task complexity is low.

## QLoRA: Quantized Low-Rank Adaptation

What if you need the full expressiveness of LoRA on a $70\text{B}$-parameter model, yet you only have access to a single high-end consumer GPU? Even with standard LoRA freezing the base model, holding $70\text{B}$ parameters in $16$-bit floating point still exceeds single-GPU memory. **QLoRA** solves this by combining low-rank adaptation with aggressive $4$-bit quantization of the frozen backbone.

> [!abstract] Definition: QLoRA (Quantized Low-Rank Adaptation)
> **QLoRA** extends LoRA by quantizing the frozen pre-trained base model weights down to **$4$-bit NormalFloat (`NF4`)** precision while keeping the trainable low-rank adapter matrices ($A$ and $B$) in **$16$-bit precision**.

Tracing the QLoRA execution flow from left to right highlights how two distinct memory optimizations compound together:

1. **Frozen Base Model Quantized to $4$-Bit `NF4`:** Storing the static backbone in $4$-bit `NF4` precision rather than $16$-bit dramatically slashes the dominant static memory footprint of the model weights.
2. **Trainable Low-Rank Adapters in $16$-Bit:** Restricting trainable parameters to under $0.1\%$ of the original model ensures that gradients and optimizer states—normally the largest consumers of VRAM during full fine-tuning—become almost negligible, while keeping adapter updates numerically stable in $16$-bit precision.

The resulting memory reduction transforms who is able to fine-tune frontier-scale LLMs:

| Fine-Tuning Strategy ($70\text{B}$-Parameter Model) | Approximate VRAM Required | Hardware Feasibility |
| :--- | :---: | :--- |
| **Full Parameter Fine-Tuning** | $\sim 840\text{ GB}$ | Multi-node enterprise GPU clusters |
| **QLoRA ($4$-bit `NF4` Base + $16$-bit Adapters)** | $\sim 46\text{ GB}$ | More than $10\times$ reduction; brings $70\text{B}$ models within reach of single-GPU setups (and high-end consumer GPUs such as an RTX 4090) |

### Decision Matrix: Selecting a PEFT Strategy

Choosing the right strategy depends directly on your hardware ceiling, data volume, and task complexity:

| Strategy | Structural Family | When to Choose It |
| :--- | :--- | :--- |
| **LoRA** | Reparameterization | **Default choice** for most use cases; delivers near full fine-tuning quality at a fraction of compute cost with zero inference latency after merging. |
| **QLoRA** | Reparameterization + Quantization | **Hardware is the binding constraint**; enables fine-tuning $70\text{B}+$ models on a single consumer GPU (e.g., RTX 4090) via $4$-bit `NF4` base quantization. |
| **Prompt / Prefix Tuning** | Continuous Virtual Tokens | **Ultra-lightweight tasks** where memory is critical, task complexity is low, and zero adapter overhead is desired. |
| **Full Fine-Tuning** | Full Parameter Update | **Maximum precision ceiling** required on large proprietary datasets with cluster-scale compute available. |

## End-to-End Fine-Tuning Pipeline

Selecting a method like LoRA or QLoRA is only half the story; executing a successful fine-tuning run requires disciplined engineering across a **three-stage pipeline**: **Dataset Preparation**, the **Training Loop**, and **Evaluation**. Each stage consumes and produces concrete artifacts, and each carries its own distinct failure modes.

### Stage 1: Dataset Preparation

Data curation is the true foundation of every fine-tuning run. As a blunt rule of thumb from production engineering: *most disappointing fine-tuning runs are data problems wearing the costume of a modeling problem.* A smaller, cleanly curated dataset consistently outperforms a large, noisy one.

Three core practices govern dataset curation:

1. **Structured Triple Schema:** Format every training example as an `(instruction, context, output)` triple. The *instruction* specifies what the model should do, the *context* supplies the input material to work with, and the *output* serves as the supervised target against which the loss is computed.
2. **JSONL Serialization:** Store records as newline-delimited JSON (**JSONL**)—exactly one JSON object per line—providing standardized, streaming-friendly, scalable ingestion into training pipelines.
3. **Quality Control:** Verify that samples are diverse, clean, and representative of target usage; repetitive or low-quality examples quickly induce overfitting and degrade generalization.

Once curated, raw content moves through a four-step data transformation pipeline, anchored throughout by the supervised target output:

1. **Raw Data:** Curated documents and instruction–response examples.
2. **Tokenization:** Converts text strings into integer token identifiers consumed by the model.
3. **Instruction Formatting:** Wraps tokenized inputs in consistent prompt templates matching the exact structure the model will encounter at inference time.
4. **Training Batches:** Packs and groups formatted samples efficiently to maximize GPU throughput.

> [!warning] Train–Inference Formatting Mismatch
> If any preprocessing stage—most notoriously the **prompt template** used during instruction formatting—differs between training and deployment, the deployed model will appear to have learned far less than it actually did. Keep formatting templates strictly identical across training and inference.

### Stage 2: The Training Loop (Supervised Fine-Tuning)

In Stage 2, the model undergoes **Supervised Fine-Tuning (SFT)**. The training objective minimizes **cross-entropy loss** between the model's predicted token distributions and the ground-truth target outputs, iteratively narrowing and shifting the model's output probability distribution toward the target domain.

Before the first epoch begins, the practitioner makes one critical upfront decision—selecting between **full fine-tuning** (updating every parameter for maximum flexibility at high VRAM and compute cost) and **PEFT/LoRA** (freezing the base model and updating low-rank matrices). This upfront choice dictates the hardware requirements of the run as well as how easily multiple task-specific variants can be maintained afterward.

### Stage 3: Evaluation

Never judge a fine-tuned model by training loss alone. Confirming readiness for the target task requires **three complementary forms of evidence**:

1. **Held-Out Validation Set:** Evaluate on unseen examples excluded from training to confirm genuine generalization rather than memorization.
2. **Quantitative Metrics and Loss Curves:** Track automated task-specific accuracy metrics alongside training and validation loss curves over steps/epochs. A healthy run shows both curves declining together; the point where training loss continues falling while validation loss flattens out or turns upward marks the onset of **overfitting** and serves as the signal to stop training.
3. **Qualitative Review:** Manually inspect model responses through a playground or custom user interface to assess instruction-following fidelity, coherence, and edge-case behavior. A model can improve on every automated quantitative benchmark yet remain practically unusable—qualitative inspection is the safeguard that catches those failure modes.

> [!summary] Practical Skeleton of Fine-Tuning
> 1. **Narrow the Distribution:** Fine-tuning shifts a model's output distribution toward a specific domain or style—its primary advantage over prompting alone.
> 2. **Data Quality Beats Volume:** Prioritize clean, diverse, high-signal examples over raw dataset size.
> 3. **PEFT as the Pragmatic Default:** LoRA and QLoRA achieve near full fine-tuning quality at a fraction of the compute budget, making them the standard choice for most practitioners.

---

# 12.3 Retrieval-Augmented Generation (RAG) and AI Agents

Everything in Sections 12.1 and 12.2 altered the *weights* inside a language model. We now pivot to two complementary paradigms that keep the base weights intact and dramatically expand what a model can know and do: **Retrieval-Augmented Generation (RAG)**, which supplies verified external knowledge at query time, and **AI Agents**, which embed an LLM inside an autonomous observe–reason–act–refine loop capable of planning and calling external tools.

## Retrieval-Augmented Generation (RAG)

Even the most capable pre-trained LLM suffers from three structural limitations: it is **frozen in time** behind a fixed training cut-off date, it has **no access to private or proprietary data**, and it exhibits a dangerous tendency to **hallucinate**—generating fluent, confident, yet entirely fabricated answers whenever required facts are missing from its parametric memory.

RAG addresses all three weaknesses without touching a single model weight.

> [!abstract] Definition: Retrieval-Augmented Generation (RAG)
> **Retrieval-Augmented Generation (RAG)** is an architectural pattern that leaves LLM weights unchanged and dynamically retrieves verified external document passages at query time, injecting them into the prompt so the model generates factual, source-grounded, and citable responses.

This pattern underpins a wide variety of real-world applications using the exact same underlying base LLM: **customer support bots** grounded in product documentation, **legal research assistants** grounded in case law, and **internal knowledge bases** grounded in company wikis. In each case, anchoring responses in retrieved snippets makes explicit citations possible.

> [!note] Fine-Tuning vs. RAG
> A clean mental rule separates the first half of Module 12 from RAG: **fine-tuning changes how the model behaves** (style, format, domain reasoning patterns), whereas **retrieval changes what the model knows** (up-to-date, private, verifiable facts). Most mature production systems end up combining both.

Every RAG system splits cleanly into two halves: an **offline indexing pipeline** (run once to prepare the knowledge base) and an **online query-time path** (executed on every incoming user question).

### Offline Indexing Pipeline

The offline pipeline prepares raw external documents for rapid semantic search across four modular stages:

1. **Ingest (Document Loading):** LangChain document loaders extract text from heterogeneous sources including PDFs, web URLs, Notion workspaces, SQL databases, and CSV files.
2. **Split (Text Chunking):** Long documents are divided into smaller passages that fit comfortably inside the LLM's context window. A standard starting point is LangChain's `RecursiveCharacterTextSplitter` configured with `chunk_size=1000` characters and `chunk_overlap=200` characters. That $200$-character overlap is crucial: it prevents sentences or key ideas from being sliced in half across adjacent chunk boundaries.
3. **Embed (Vector Representation):** Each text chunk is converted into a dense numerical embedding vector capturing semantic meaning using models such as OpenAI's `text-embedding-ada-002` or open-source alternatives like Sentence Transformers.
4. **Store (Vector Database Indexing):** The resulting vectors and associated chunks are stored in a high-speed vector database—such as **Pinecone**, **Chroma**, **FAISS**, or **Weaviate**—enabling fast semantic similarity lookup.

In LangChain, each line of the offline indexing script maps one-to-one to these four stages:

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

Once `Chroma.from_documents` completes, the knowledge base is indexed and ready; this offline script does not need to run again until source documents are added or modified.

### Online Query-Time Pipeline

When a user asks a question, the online path executes three sequential operations:

1. **Retrieval:** Semantic search queries the vector store to retrieve the top-$k$ most semantically similar document chunks.
2. **Augmentation:** A LangChain prompt template merges the retrieved context passages with the user's question into a single structured prompt.
3. **Generation:** The LLM synthesizes its answer exclusively from the supplied context, sharply curtailing opportunities for hallucination.

Two configuration knobs are the first levers to tune whenever a RAG system underperforms:

- **Top-$k$ (`k=4`):** Controls how many semantically similar chunks are returned per query (e.g., $k = 4$ fetches the four best-matching passages).
- **Temperature (`temperature=0`):** Setting temperature to $0$ is strongly recommended for factual RAG tasks because it removes sampling randomness, keeping answers deterministic, consistent, and strictly anchored to retrieved text.

> [!example] Example: LangChain Online Retrieval QA Chain (Refund Policy Query)
> Assemble a source-grounded LangChain online QA pipeline that retrieves the top $k = 4$ chunks from an existing Chroma vector store, enforces deterministic generation (`temperature=0`), returns source documents for auditability, and answers a query about a refund policy.

**Solution:**
We pair a deterministic chat model wrapper (`temperature=0`) with the vector store exposed as a top-$k$ retriever (`k=4`) inside a `RetrievalQA` chain, setting `return_source_documents=True` so the exact supporting chunks are returned alongside the answer:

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

Setting `return_source_documents=True` is what transforms a standard model call into an auditable, citable system: every generated claim can be verified directly against the exact chunks returned in `response["source_documents"]`. $\blacksquare$

Four strategic advantages make RAG a cornerstone of enterprise AI:

- **Zero Retraining Overhead:** Knowledge is injected dynamically at inference time rather than baked into weights.
- **Reduced Hallucinations & Direct Citations:** Grounding responses in verified source passages enables verifiable citations and sharply improves factual accuracy.
- **Full Modularity:** Embedding models, vector databases, and LLMs are decoupled and can be upgraded independently.
- **Real-Time Knowledge Updates:** Updating the underlying source documents immediately updates the model's accessible knowledge without any retraining cycle.

## Introduction to AI Agents

Whereas Sections 12.1–12.3 (RAG) focused on a single model and the inputs it receives, **AI agents** shift the focus to autonomous systems that perceive an environment, decide on actions, use tools, and iterate toward an objective.

### The PEAS Framework

Classical artificial intelligence provides a timeless vocabulary—the **PEAS framework**—that defines the operational boundaries of any agent, whether as simple as a thermostat or as sophisticated as an LLM-powered software engineer. Specifying all four PEAS components before writing a single line of code prevents agent projects from drifting out of scope.

> [!abstract] Definition: PEAS Framework
> Every AI agent is formally characterized by four elements:
> - **Performance Measure ($P$):** The objective criteria defining what success looks like—the yardstick against which agent behavior is evaluated.
> - **Environment ($E$):** The operational space in which the agent acts (e.g., the live web, a software system, or the physical world).
> - **Actuators ($A$):** The mechanisms through which the agent acts back on its environment (e.g., API calls, code execution, motor signals, or text responses).
> - **Sensors ($S$):** The inputs through which the agent perceives the state of its environment (e.g., text prompts, database queries, cameras, or microphones).

### From Rule-Based Reflex Agents to LLM-Powered Autonomous Agents

What fundamentally changed with the arrival of large language models is the **reasoning engine**. Traditional reflex agents relied on hard-coded if–then rules and fixed state machines; they could never generalize beyond the explicit scenarios enumerated by their designers. In an LLM-powered agent, the language model serves as a flexible, context-aware, adaptable reasoning engine capable of handling novel, unforeseen inputs.

This flexible reasoning engine unlocks four core capabilities. Crucially, *remove any one of these four capabilities and the system ceases to be a genuine agent, collapsing back into a rigid pipeline*:

1. **Goal Decomposition:** Breaking complex, open-ended objectives into smaller, manageable subtasks.
2. **Planning:** Sequencing subtasks and actions strategically to reach the goal efficiently.
3. **Tool Use:** Invoking external APIs, executing search queries, and running code—bridging abstract linguistic reasoning with real-world state and computation.
4. **Self-Correction:** Inspecting its own outputs and tool results, identifying shortfalls, and retrying or adjusting course automatically.

### The Core Agent Loop: Observe–Reason–Act–Refine

All four capabilities compress into a single continuous cycle that distinguishes an agent from a standalone LLM completion:

1. **Observe:** Read the current state of the environment through sensors.
2. **Reason:** Decide what action or tool invocation to take next given the goal and observations.
3. **Act:** Execute a tool call or emit an output via actuators.
4. **Refine:** Evaluate the returned observation and retry or adjust whenever the result falls short.

A standard model call terminates as soon as text is generated; an agent keeps cycling through **Observe $\to$ Reason $\to$ Act $\to$ Refine** until its performance measure is satisfied or its step/compute budget runs out. In practice, agent effectiveness depends far more on the robustness of this continuous feedback loop—and on the quality of external tools paired with the LLM—than on the raw capability of any single model invocation.

### Enterprise Agent Engineering: Google Agent Development Kit (ADK) for Java

Most AI tutorials live inside Python notebooks, yet a vast share of enterprise production infrastructure runs on Java. **Google's Agent Development Kit (ADK)** bridges this gap by bringing enterprise-grade agent orchestration directly into Java ecosystems. Four architectural features turn a prototype reasoning loop into a supervised, production-deployable system:

- **Java-Native Workflows:** Integrates agent orchestration directly into established enterprise Java stacks rather than forcing Python-only deployments.
- **Structured Multi-Agent Patterns:** Natively supports **sequential**, **parallel**, and **loop-based** task flows—the three structural shapes to which almost every enterprise workflow reduces.
- **Built-In Memory and Guardrails:** Supplies out-of-the-box state persistence, safety controls, and event-flow management so engineering teams do not have to rebuild core governance infrastructure from scratch.
- **MCP Integration:** Connects directly to **Model Context Protocol (MCP)** servers, allowing external tools to be added or swapped dynamically without modifying agent code.

---

# 12.4 Agentic RAG and Agent Orchestration

Combining the grounded retrieval mechanics of RAG with the autonomous decision-making of AI agents yields **Agentic RAG**. Yet even a single autonomous agent eventually hits structural ceilings as task complexity grows, leading directly to **Multi-Agent Systems (MAS)** and disciplined **Agent Orchestration**.

## Agentic RAG

In the conventional RAG pipeline from Section 12.3, execution follows one rigid, single-shot path: *every* incoming query triggers a vector search, and whatever chunks come back on that first attempt are fed straight to the generator. **Agentic RAG** replaces that blind reflex with an explicit reasoning loop.

Think of the difference using an **open-book exam analogy**. A weak student reflexively flips through their textbook for *every single question*—even basic facts they already know—and runs out of time. A strong student answers straightforward questions directly from memory and consults their notes selectively, checking whether the page they found actually answers the question and flipping elsewhere if it does not.

> [!abstract] Definition: Agentic RAG
> **Agentic RAG** is an autonomous retrieval architecture in which an LLM agent acts as a decision layer—judging whether retrieval is needed at all, selecting which external source or tool to query, evaluating whether retrieved context is sufficient, and iteratively reformulating or re-routing searches until a well-grounded answer can be synthesized.

Three immediate architectural consequences distinguish Agentic RAG from a fixed pipeline:

1. **Decision Layer:** The model evaluates each incoming query to decide whether it can answer directly or must retrieve external evidence first.
2. **True Autonomy:** The system dynamically controls *what* to search, *when* to retry, and *when* to stop—three decisions hardcoded in conventional RAG.
3. **Token Efficiency:** Skipping unnecessary retrieval on simple queries avoids wasted compute and context tokens, concentrating resources on genuinely hard queries (at the trade-off of higher latency and architectural complexity on complex runs).

### The Five-Stage Agentic Retrieval Loop

Agentic RAG operates as a closed five-stage workflow:

1. **Query Input:** The user submits a complex, potentially multi-part question.
2. **Router and Planner:** The LLM analyzes the query, decomposes it if needed, and chooses the appropriate retrieval tool and search strategy.
3. **Tool Execution:** The chosen tool queries the best-fit destination—a **vector database** (for semantic similarity), a **SQL database** (for structured factual records), or **live web search** (for up-to-the-minute external information).
4. **Evaluator (The Self-Correction Gate):** The retrieved context is inspected in real time to verify whether it is relevant and sufficient to answer the question.
   - **Iterative Return Path:** If the retrieved evidence is insufficient, incomplete, or irrelevant, control loops back to the Router and Planner to reformulate the query or route to a different tool. A conventional single-shot RAG pipeline has no return path—whatever the first search returns is what the user receives.
5. **Synthesizer:** Once grounded, sufficient evidence is verified, the synthesizer produces a final, citation-backed answer.

### Core Capabilities and Engineering Trade-Offs

Three tightly coupled capabilities power this loop: **planning and decomposition** (breaking multi-hop questions into discrete subtasks), **multi-source integration** (routing each subtask dynamically across SQL stores, vector databases, and live web search), and **real-time self-correction** (iterating until evidence passes sufficiency checks before generating an answer).

> [!note] Intelligence Lives in the Workflow
> In Agentic RAG, intelligence does not reside inside any single massive model call—it lives in the **workflow** that decides which step to run next. Design the system like a flowchart, assigning specialized, task-optimized models to distinct roles (**planner**, **evaluator**, and **generator**) rather than invoking one slow, expensive monolithic model for every step.

Because iterative planning and evaluation add latency and system complexity, Agentic RAG is **not** universally superior to standard RAG:

- **Use Agentic RAG** for complex, multi-hop queries where factual accuracy, cross-source reasoning, and rigorous citation grounding are non-negotiable.
- **Stick to Plain Single-Shot RAG** for straightforward, single-source lookups where low latency and operational simplicity matter most.

## Multi-Agent Systems (MAS) and Agent Orchestration

Conceptually, designing autonomous agent systems is guided by four foundational principles of agency: **intentionality** (goal-directed action), **forethought** (anticipating steps and planning ahead), **self-reactiveness** (executing and regulating actions dynamically), and **self-reflectiveness** (monitoring and evaluating one's own outputs). When we attempt to force a single agent to uphold all four principles across large, multi-domain problems, it runs straight into hard architectural limits.

### The Single-Agent Bottleneck

Three compounding failure modes define the single-agent bottleneck—and each maps directly to a multi-agent remedy:

1. **Context Pollution:** Cramming unrelated instructions, tool schemas, and intermediate histories into one overloaded prompt degrades reasoning quality across the entire task, not merely on the latest instruction. *(Remedy: Context partitioning across isolated agents.)*
2. **Expertise Mismatch:** Asking a single generalist agent to handle specialized domains—such as software engineering, research retrieval, and quality review—results in shallow performance where every task is handled adequately and none is done well. *(Remedy: Role specialization.)*
3. **Sequential Latency:** A single agent can execute only one step at a time along a linear path, lacking concurrency and creating brittleness where one stalled step blocks everything downstream. *(Remedy: Parallelization.)*

### Multi-Agent Partitioning

> [!abstract] Definition: Multi-Agent System (MAS)
> A **Multi-Agent System (MAS)** partitions a complex problem space across a coordinated team of specialized agents, where each agent owns a narrow role with its own dedicated system prompt, tailored toolset, and isolated context window.

A canonical production topology illustrates how specialization eliminates context pollution:

- **Orchestrator:** Receives the user's request, decomposes the objective, and dispatches subtasks.
- **Coder Agent:** Implements code and technical solutions.
- **Researcher Agent:** Gathers supporting evidence, documentation, and domain context.
- **Reviewer Agent:** Validates correctness, quality, and adherence to requirements.
- **Aggregation Step:** Combines the verified specialist outputs into a cohesive final deliverable.

Because each specialist operates inside its own clean context window, the orchestrator synthesizes high-signal results without cross-task context pollution. The honest engineering trade-off is **higher coordination complexity**, offset by substantially greater reliability, modularity, and execution parallelism.

### Four Production Orchestration Patterns

Nearly every production multi-agent architecture is constructed from four fundamental coordination patterns—visually memorable as a **line, switch, fan, and hub**:

| Pattern | Visual Shape | Mechanism | Key Strength & Trade-Off |
| :--- | :---: | :--- | :--- |
| **Prompt Chaining** | Line | Fixed linear sequence of steps separated by quality gates. | Predictable, auditable, easy to debug; **always start here**. |
| **Routing** | Switch | Front-end classifier dispatches each input to the single best-fit specialist based on intent. | Clean specialization; only one specialist runs per request. |
| **Parallelization** | Fan | Fans out subtasks to multiple agents concurrently and merges results. | Multi-perspective analysis and dramatically lower wall-clock latency. |
| **Orchestrator–Workers** | Hub | Central LLM dynamically plans, delegates subtasks, and synthesizes outputs at runtime. | Maximum flexibility for open-ended tasks, but highest cost and debugging complexity. |

> [!warning] Start Simple and Escalate Deliberately
> Always prefer the simplest orchestration shape that solves the problem—starting with **prompt chaining** before escalating to dynamic **orchestrator–workers** architectures. Every additional agent adds new failure modes, latency overhead, observability requirements, and debugging surface area.

### Technical Infrastructure and Interoperability Protocols

In enterprise environments, orchestration functions as the **enterprise control plane**, governing execution flow, observability, and policy enforcement so autonomous systems are operable rather than merely impressive prototypes. Underneath the coordination patterns sit three essential infrastructure layers:

1. **State Management:** Provides persistent memory and checkpointing across multi-step workflows using orchestration frameworks such as **LangGraph** and **LangChain**; without shared state management, each step starts blind.
2. **Model Context Protocol (MCP):** Standardizes how agents discover and invoke external tools (`Agent <-> MCP <-> Tools`). Because tools register behind the MCP interface, new tools can be added or updated without rewriting agent code.
3. **Agent-to-Agent Protocol (A2A):** Standardizes direct peer-to-peer communication and structured task handoff between independent agents (`Agent <-> A2A <-> Agent`).

Hold onto this crisp protocol boundary: **MCP is how an agent reaches a tool; A2A is how an agent reaches another agent.** Together with persistent state management, these open protocols form the interoperability backbone for scalable, composable enterprise AI systems.

---

# 12.5 Applications: Domain-Specific Chatbots, RAG, and Production Deployment

Domain-specific chatbots are usually the first LLM application organizations attempt—and the exact place where the gap between a working laptop prototype and a reliable, compliant enterprise deployment is widest. Moving across that gap requires treating RAG not as a clever prompt trick, but as a disciplined, multi-layered production architecture.

## Why Generic Chatbots Fail in Enterprise Settings

Deploying an ungrounded, off-the-shelf chatbot inside an organization fails reliably for three structural reasons:

1. **No Domain Context:** A generic model has no knowledge of company-specific policies, internal workflows, or unwritten tribal knowledge, forcing it to guess.
2. **The Hallucination Gap:** When queries are underspecified relative to its training data, the LLM produces confident yet factually incorrect prose—an unacceptable operational and legal risk whenever answers carry real-world consequences.
3. **Cost and Scale Limits:** Context window ceilings and per-token inference pricing make it impossible to stuff vast, continuously changing proprietary document repositories into every prompt.

A **governed RAG architecture** resolves all three failures simultaneously by connecting a fluent language model to a **governed, continuously updatable, domain-specific source of truth** at query time. That single qualifier—*governed*—is what separates an enterprise production system from a prototype demo.

## Production Indexing and Query Execution Architecture

### Offline Indexing Discipline

At production scale, retrieval quality is largely determined before a single user query arrives, resting on three core indexing choices:

1. **Chunking Strategy:** Splitting documents into **overlapping passages** ensures that a sentence straddling the boundary between two consecutive chunks appears whole inside at least one chunk via the shared overlap region. *If chunking is designed poorly, no amount of downstream prompt engineering can repair the lost context.*
2. **Neural Embeddings:** Cleaned text chunks are mapped into dense numerical vectors that capture underlying semantic meaning rather than rigid surface keywords.
3. **Vector Database:** High-performance vector stores—such as **Pinecone**, **Weaviate**, or **`pgvector`**—index these embeddings to support millisecond-scale similarity search across enterprise corpora.

### Online Query Execution

Every live user request flows through four tightly coupled stages:

1. **Embed the Query:** The incoming question is encoded using the **exact same embedding model** employed during offline indexing. Using mismatched embedding models maps the query and documents into incompatible vector spaces, causing retrieval to degrade silently into random noise.
2. **Top-$k$ Cosine Similarity Retrieval:** Cosine similarity search fetches the $k$ most semantically relevant passages—matching conceptual meaning rather than brittle exact keywords.
3. **Augmented Prompt Construction:** Retrieved passages are injected alongside the user's original question, explicitly constraining the generator to verified facts.
4. **Grounded Generation:** The LLM synthesizes its response solely from the supplied snippets, enabling verifiable **citations** and end-to-end **audit trails**—often the decisive requirement separating an approved regulated-industry deployment from a rejected one.

## Engineering Beyond the Prototype: The 13-Layer Production RAG Stack

While a demo RAG notebook needs only a few dozen lines of code, an enterprise production retrieval system is conventionally structured across **thirteen engineering layers**, each neutralizing a distinct real-world failure mode. Skipping layers introduces unacceptable operational and compliance risk at scale. Three layers warrant particular focus:

1. **Data Governance:** Ingest documents exclusively from authorized, versioned sources, and enforce **Role-Based Access Control (RBAC) at retrieval time rather than display time**. Enforcing RBAC inside retrieval guarantees that unauthorized passages never enter the LLM's context window in the first place.
2. **Retrieval Quality:** Plain dense vector search is rarely precise enough on its own in production. Enterprise pipelines combine **hybrid search** (fusing dense semantic embeddings with sparse lexical/keyword search), **metadata filtering** (scoping retrieval by date, department, or document version), and **cross-encoder reranking** (re-scoring candidate chunks jointly against the query) to substantially boost retrieval precision.
3. **Security and Compliance:** Production deployments mandate automated **Personally Identifiable Information (PII) redaction**, **prompt injection defenses**, and **immutable audit logs** recording what sources informed every generated response.

## Operating RAG as a Living Production System

Launching a domain-specific chatbot is not a one-time deployment event—documents evolve, user query distributions shift, and underlying models change. Three core engineering principles close Module 12:

> [!summary] Production RAG Best Practices
> 1. **RAG Is Architecture, Not a Prompt:** Reliability hinges on source document quality, overlapping chunking strategy, consistent embedding choice, and hybrid/reranked retrieval discipline—not on clever prompt wording.
> 2. **Trust Through Auditability:** Grounding outputs in private, governed enterprise sources enables citation trails, RBAC policy enforcement, and regulatory compliance.
> 3. **Production Is a Living System:** Sustaining accuracy over time requires continuous active monitoring, **human-in-the-loop (HITL)** review, automated **RAGAS** evaluation suites, and ongoing regression testing.

---

# 12.6 Experiential Learning: LoRA Fine-Tuning and Tool-Calling AI Agent Pipeline

To unify the theory of parameter-efficient fine-tuning (Sections 12.1–12.2) with autonomous tool-calling agents (Sections 12.3–12.4), the Week 12 Experiential Learning notebook (`Module_12_EL_.ipynb`) constructs an end-to-end pipeline in native PyTorch and Hugging Face `peft`. Specifically, it injects LoRA adapters into an ultra-lightweight causal LLM, executes a custom supervised fine-tuning loop updating only the adapter parameters, wires up a modular Python tool registry, and runs a ReAct-style agent control loop that parses structured tool actions, executes local functions, and feeds observations back into the model's context.

## Problem Framing and Experimental Setup

Full fine-tuning of causal LLMs requires prohibitive GPU memory for weights, gradients, and optimizer states, while converting a static text generator into an interactive agent requires structured tool invocation and multi-step feedback. The notebook addresses both challenges through four modular tasks:

1. Attach LoRA adapters (Hu et al., 2021) to a lightweight causal LLM using Hugging Face `peft`.
2. Run a native PyTorch instruction-following fine-tuning loop optimizing exclusively the LoRA parameters.
3. Build a modular `TOOL_REGISTRY` mapping structured action calls to local Python functions.
4. Implement an agent control loop (`run_agent`) supporting regex-based action parsing, local execution, observation injection, and final response synthesis.

### Environment and Hyperparameter Configuration

In the executed notebook environment (SageMaker CPU kernel with PyTorch `2.14.0+cpu`, `transformers 4.57.6`, `peft 0.21.1`, and `accelerate 1.15.0`), the pipeline selects the ultra-lightweight `HuggingFaceTB/SmolLM2-135M-Instruct` backbone ($135\text{M}$ parameters) so training and inference run rapidly even without a discrete GPU, while including CUDA optimizations (`allow_tf32=True`, `attn_implementation="sdpa"`, `bfloat16`/`float16` autocast, and `GradScaler`) when a GPU is available.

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

Rather than relying on a high-level trainer wrapper, the notebook exposes every step of the supervised fine-tuning loop directly. Notice how `prepare_data` formats each `(instruction, response)` pair into ChatML delimiters and clones `input_ids` into `labels` for causal next-token cross-entropy loss, while `LoraConfig` restricts trainable weights to `q_proj` and `v_proj` (keeping trainable parameters under $1\%$ of total model size). Finally, `AdamW` filters explicitly for `p.requires_grad`, ensuring optimizer states are allocated *only* for the LoRA adapter matrices.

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

To connect the language model to deterministic external computation and live data lookups, the notebook defines two Python actuators—`calculator` (sanitizing input with a regex character whitelist before evaluation) and `get_weather` (backed by a simulated city weather dictionary)—registers them inside `TOOL_REGISTRY`, and exposes their exact calling convention in `SYSTEM_PROMPT`.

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

Finally, `run_agent` implements the Observe–Reason–Act–Refine execution cycle. At each step (up to `max_steps=3`), it generates a response using greedy decoding (`do_sample=False`), checks for the structured trigger pattern `ACTION: tool_name(param='value')` via regex, dispatches matched calls through `TOOL_REGISTRY`, and appends the returned `OBSERVATION:` back into the ChatML conversation transcript so the model can synthesize a grounded final answer on the subsequent pass.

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

Running the $3$-epoch native PyTorch loop over the $2$-sample batch on `HuggingFaceTB/SmolLM2-135M-Instruct` produced a steady, monotonic drop in average cross-entropy loss:

| Epoch | Average Training Loss |
| :---: | :---: |
| $1 / 3$ | `3.3036` |
| $2 / 3$ | `3.2601` |
| $3 / 3$ | `3.2133` |

This consistent decrease confirms that gradients propagated cleanly through the injected `q_proj` and `v_proj` LoRA matrices while leaving the base model weights frozen.

### Agent Test Execution Output

When tested on the prompt `"What is the result of 45 multiplied by 12?"`, the notebook produced the following Step 1 output and terminated immediately as a direct final answer (without triggering the `ACTION:` regex branch):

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
> Look closely at why the agent did **not** emit `ACTION: calculator(expr='45 * 12')` on Step 1—and instead hallucinated broken arithmetic! First, training used only $2$ samples with `batch_size = 2` for $3$ epochs, amounting to just **$3$ total gradient updates**, reducing loss only modestly from `3.3036` to `3.2133`. Second, training formatted samples without `SYSTEM_PROMPT`, whereas `run_agent` prepended `SYSTEM_PROMPT` at inference—an exact real-world instance of the **train–inference prompt formatting mismatch** warned about in Section 12.2! This output vividly demonstrates both why adequate diverse data and template consistency are mandatory for reliable tool-calling fine-tuning, and why grounding small LLMs in external tools (like `calculator`) is essential to prevent arithmetic hallucinations.

### Key Takeaways from the Experiential Learning Pipeline

- **Parameter Efficiency in Practice:** Attaching LoRA adapters ($r = 8$, $\alpha = 16$) exclusively to `q_proj` and `v_proj` keeps trainable parameters below $1\%$ of total model size and limits `AdamW` optimizer state allocation strictly to those adapter matrices.
- **Explicit Trigger Conventions Simplify Parsing:** Standardizing tool invocations around an explicit prefix syntax (`ACTION: tool_name(param='value')`) enables lightweight, deterministic regex extraction without brittle natural-language heuristics.
- **Grounding via Observation Feedback:** Appending tool execution outputs as `OBSERVATION:` turns inside the conversation context grounds subsequent generation in verified external computation and live data rather than parametric guesswork.

---

# Skeleton Index

## 12.1 LLM Fine-Tuning and LoRA

### Full Parameter Fine-Tuning vs. Parameter-Efficient Fine-Tuning (PEFT)

**Full Parameter Fine-Tuning**
- Define full parameter fine-tuning and trace its end-to-end technical execution flow.
- Explain how compute and GPU memory costs scale with model size in full fine-tuning, and identify the parameter-count threshold where specialized infrastructure becomes necessary.
- State the three defining properties (upside and risks) of full parameter fine-tuning, including the mechanism behind catastrophic forgetting.

**Parameter-Efficient Fine-Tuning (PEFT)**
- Define PEFT in terms of both architecture (which weights change) and philosophy (how pre-trained knowledge is treated).
- State the typical fraction of trainable parameters, consumer hardware memory requirements, and benchmark accuracy profile of PEFT relative to full fine-tuning.
- Contrast the three common PEFT families (LoRA, adapter modules, and prompt/prefix tuning) by describing where each places its trainable parameters.

**Choosing Between Full Fine-Tuning and PEFT**
- Compare full fine-tuning and PEFT across parameter updates, pre-trained knowledge preservation, hardware cost, and multi-task serving.
- Formulate the decision rule for choosing between PEFT as a pragmatic default and full fine-tuning.

### Low-Rank Adaptation (LoRA)

**Low-Rank Matrix Decomposition**
- Explain the empirical hypothesis about fine-tuning weight updates that justifies low-rank factorization.
- Define LoRA mathematically: specify the shapes of $W_0$, $\Delta W$, $B$, and $A$, state the adapted weight formula $W'$, and write the forward-pass output equation $h$.
- Derive the trainable parameter count before and after low-rank decomposition, and state the typical rank range and order-of-magnitude parameter reduction achieved.

**Attachment Points Inside Transformer Layers**
- Identify which projection matrices inside transformer self-attention (and optional additional layers) LoRA typically targets, and explain how its parallel branch preserves network depth.
- State the three structural properties resulting from attaching LoRA in parallel alongside $W_0$.

**Initialization Strategy and Training Stability**
- Specify how LoRA initializes matrices $A$ and $B$ prior to training.
- Explain the three consequences of this asymmetric initialization for starting behavior, gradient flow and memory savings, and training stability.

**Memory Footprint, Weight Merging, and Classic Adapters Compared**
- Quantify LoRA's parameter reduction, GPU memory reduction, and inference latency impact on a GPT-3-scale model.
- Explain how offline weight merging eliminates deployment latency and enables cheap multi-task model serving.
- Contrast LoRA with classic sequential adapter layers in terms of placement, compute graph depth, and production inference latency.

## 12.2 Advanced PEFT Techniques (QLoRA) and Fine-Tuning Pipeline

### Taxonomy of PEFT Methods
- Quantify the VRAM requirement of full fine-tuning a $70\text{B}$-parameter model and explain the culinary analogy contrasting full fine-tuning with PEFT.
- Classify and distinguish the three structural families of PEFT: additive, reparameterization, and selective methods.

### Prompt Tuning and Prefix Tuning
- Explain the shared vector-space intuition behind prompt tuning and prefix tuning.
- Differentiate prompt tuning from prefix tuning based on where learned virtual vectors act inside the transformer.
- State the expressiveness limitation of virtual-token methods compared to adapter-based approaches.

### QLoRA: Quantized Low-Rank Adaptation
- Define QLoRA by specifying the numerical precisions used for both the frozen base model and the trainable low-rank adapters.
- Trace the QLoRA workflow and explain how its two memory optimizations combine to reduce $70\text{B}$-model VRAM requirements to single-GPU scale.
- Construct a decision matrix selecting among LoRA, QLoRA, prompt/prefix tuning, and full fine-tuning based on hardware constraints, dataset scale, and task complexity.

### End-to-End Fine-Tuning Pipeline
- **Stage 1: Dataset Preparation**
  - State the three core dataset curation practices (sample schema, serialization format, and quality control).
  - Trace the four-stage data transformation pipeline from raw documents to GPU training batches, and identify the supervised signal anchoring all four stages.
  - Diagnose the most common train–inference consistency bug in instruction fine-tuning.
- **Stage 2: The Training Loop (Supervised Fine-Tuning)**
  - State the optimization objective of supervised fine-tuning and explain how it alters the model's output distribution.
  - Explain why choosing between full fine-tuning and PEFT before training is a pivotal upfront decision.
- **Stage 3: Evaluation**
  - Describe the three complementary forms of evaluation evidence required to validate a fine-tuned model.
  - Explain how to diagnose overfitting from training and validation loss curves and identify when to stop training.
  - Explain why qualitative manual review is indispensable even when automated quantitative metrics improve.
  - Summarize the three closing practical principles of fine-tuning.

## 12.3 Retrieval-Augmented Generation (RAG) and AI Agents

### Retrieval-Augmented Generation (RAG)
- Identify the three core limitations of standalone pre-trained LLMs that motivate RAG, and define RAG architecturally.
- Contrast fine-tuning and RAG in terms of what each modifies in an LLM system, and list three representative RAG enterprise use cases.
- **Offline Indexing Pipeline**
  - Trace the four stages of the offline RAG indexing pipeline (ingest, split, embed, store) and name common tools/choices for each stage.
  - Explain the purpose of chunk overlap in recursive character text splitting.
  - Outline the LangChain implementation flow for loading a PDF, splitting into overlapping chunks, generating embeddings, and indexing into a Chroma vector store.
- **Online Query-Time Pipeline**
  - Trace the three stages of the online query path (retrieval, augmentation, generation).
  - Explain the role of the top-$k$ parameter and the recommended temperature setting for factual RAG tasks.
  - **Worked Example:** Assemble a source-grounded LangChain online QA pipeline that retrieves the top $k = 4$ chunks from an existing Chroma vector store, enforces deterministic generation (`temperature=0`), returns source documents for auditability, and answers a query about a refund policy.
  - Summarize the four main architectural benefits of RAG over retraining.

### Introduction to AI Agents
- **The PEAS Framework**
  - Define each of the four components of the PEAS framework with concrete examples, and explain why specifying them upfront matters.
- **From Rule-Based Reflex Agents to LLM-Powered Autonomous Agents**
  - Contrast traditional rule-based reflex agents with modern LLM-powered autonomous agents.
  - Define the four core capabilities of modern LLM agents (goal decomposition, planning, tool use, self-correction) and explain what happens if any single capability is removed.
- **The Core Agent Loop: Observe–Reason–Act–Refine**
  - Trace the four stages of the continuous agent loop and explain how it fundamentally differs from a standalone LLM call.
- **Enterprise Agent Engineering: Google Agent Development Kit (ADK) for Java**
  - Explain why a Java-native agent framework matters for enterprises, and list the four core capabilities provided by Google's ADK.

## 12.4 Agentic RAG and Agent Orchestration

### Agentic RAG
- Contrast conventional single-shot RAG with Agentic RAG using the open-book exam analogy, and explain its three architectural consequences (decision layer, autonomy, token efficiency).
- **The Five-Stage Agentic Retrieval Loop**
  - Trace all five stages of the agentic retrieval loop (query input, router/planner, tool execution, evaluator, synthesizer) and explain the role of the evaluator's self-correction return path.
- **Core Capabilities and Engineering Trade-Offs**
  - Explain the three capabilities powering Agentic RAG (planning/decomposition, multi-source routing across SQL/vector/web stores, and real-time self-correction).
  - Explain the design principle that "intelligence lives in the workflow" and how specialized models are assigned across roles.
  - Specify the scenarios where Agentic RAG justifies its extra latency and complexity versus where plain single-shot RAG remains preferable.

### Multi-Agent Systems (MAS) and Agent Orchestration
- Name the four foundational principles of agency that multi-agent architectures aim to realize.
- **The Single-Agent Bottleneck**
  - Define the three compounding failure modes of a single-agent design (context pollution, expertise mismatch, sequential latency) and map each to its multi-agent remedy.
- **Multi-Agent Partitioning**
  - Define a Multi-Agent System (MAS), trace the canonical orchestrator–coder–researcher–reviewer–aggregation topology, and state the core engineering trade-off.
- **Four Production Orchestration Patterns**
  - Compare prompt chaining, routing, parallelization, and orchestrator–workers in terms of structure, execution flow, strengths, and complexity trade-offs.
  - State the practical escalation guideline for choosing among orchestration patterns.
- **Technical Infrastructure and Interoperability Protocols**
  - Explain why orchestration acts as the enterprise control plane.
  - Define state management, the Model Context Protocol (MCP), and the Agent-to-Agent Protocol (A2A), and state the sharp functional distinction between MCP and A2A.

## 12.5 Applications: Domain-Specific Chatbots, RAG, and Production Deployment

### Why Generic Chatbots Fail in Enterprise Settings
- Identify the three failure modes of generic chatbots in enterprise settings and explain why *governance* distinguishes production RAG from a prototype demo.

### Production Indexing and Query Execution Architecture
- Explain the three critical offline indexing levers (overlapping chunking, semantic embeddings, and vector database selection) and why poor chunking cannot be fixed downstream.
- Trace the four steps of online query execution, explain why indexing and query embedding models must match strictly, and explain why grounded generation enables auditability.

### Engineering Beyond the Prototype: The 13-Layer Production RAG Stack
- Explain the rationale behind structuring production RAG into layered defenses, and detail the mechanisms required in three critical layers: data governance (including when RBAC must be enforced), retrieval quality (hybrid search, metadata filtering, cross-encoder reranking), and security (PII redaction, prompt injection defense, immutable audit logs).

### Operating RAG as a Living Production System
- Summarize the three closing production deployment principles, including the monitoring, evaluation, and testing practices required to keep a live RAG system reliable over time.

## 12.6 Experiential Learning: LoRA Fine-Tuning and Tool-Calling AI Agent Pipeline

### Problem Framing, Setup, and LoRA Fine-Tuning Implementation
- **Experiential Learning Task:** Given a lightweight causal LLM (`HuggingFaceTB/SmolLM2-135M-Instruct`), design an end-to-end native PyTorch and Hugging Face `peft` pipeline that: (1) formats instruction–action pairs into ChatML templates and tokenizes them with dynamic padding, (2) attaches LoRA adapters to the self-attention Query and Value projection matrices, (3) runs a mixed-precision fine-tuning loop updating only trainable adapter parameters, (4) defines a modular `TOOL_REGISTRY` containing safe `calculator` and simulated `get_weather` functions alongside an explicit tool-calling `SYSTEM_PROMPT`, and (5) executes a multi-step ReAct-style `run_agent` loop that parses `ACTION: tool_name(param='value')` calls via regex, runs local functions, and feeds `OBSERVATION:` results back into the conversation context.
- Explain which model parameters should be passed to the optimizer when fine-tuning a `peft` model and why.
- Explain how the `calculator` wrapper safely evaluates arithmetic expressions and how `run_agent` handles matched tools, unrecognized tools, and direct final answers.

### Output Diagnosis and Takeaways
- Analyze the executed training loss trajectory across epochs and explain what it verifies about gradient flow through the LoRA adapters.
- Evaluate the executed agent behavior on the test query `"What is the result of 45 multiplied by 12?"` and diagnose the training and prompt-formatting factors behind the observed output.
- Summarize the three core architectural takeaways from combining LoRA fine-tuning with a structured tool-calling agent loop.
