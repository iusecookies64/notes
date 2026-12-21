Week 5 established the classic Encoder–Decoder Transformer using multi-head self-attention, positional encodings, causal masking, and cross-attention. In practice, modern NLP and generative AI systems decompose this two-stack architecture into specialized variants tailored to distinct information-flow requirements: bidirectional encoders for language comprehension, autoregressive decoders for open-ended generation and frontier Large Language Models (LLMs), and hybrid encoder–decoder models for sequence-to-sequence transduction.

This note traces that architectural divergence through scaling, hardware efficiency, decoding, and deployment. Section 6.1 examines the three Transformer design families and **BERT**'s bidirectional pre-training objectives. Section 6.2 covers the shift toward uniform **decoder-only LLMs**, causal masking, neural scaling laws, and emergent capabilities. Section 6.3 addresses two computational bottlenecks—GPU memory bandwidth via **FlashAttention** and structural interventions, alongside **subword tokenization**. Section 6.4 formalizes **decoding strategies** that map next-token distributions to discrete sequences. Section 6.5 compares **pre-training, fine-tuning, and Retrieval-Augmented Generation (RAG)**, and Section 6.6 implements **DistilBERT** sentiment classification fine-tuning in PyTorch and Hugging Face.

# 6.1 Transformer Variants and Encoder-Only Models

## The Classic Transformer Foundation

Prior to the Transformer (*Attention Is All You Need*, 2017), sequence modeling relied on Recurrent Neural Networks (RNNs), LSTMs, and GRUs, which process text sequentially one **token** (a discrete text unit such as a word or subword) at a time. Because hidden state $h_t$ depends on $h_{t-1}$, sequential recurrence prevents parallelization across GPU cores and degrades gradient propagation over long contexts.

The 2017 Transformer replaced recurrence with an **encoder stack** and a **decoder stack** built from three mechanisms:

1. **Self-Attention:** Computes pairwise interactions across all positions in a sequence in parallel, allowing each token to aggregate context from all other tokens without sequential recurrence.
2. **Cross-Attention:** Connects the decoder to the encoder's output representations, allowing each decoding step to condition directly on the full encoded source sequence.
3. **Positional Encoding:** Because attention operates as a permutation-equivariant set operation, positional encodings inject sequence-order coordinates directly into the input **embeddings** (dense vector representations of tokens).

Each encoder and decoder layer pairs attention with a **position-wise feed-forward network (FFN)**—a two-layer MLP applied identically and independently to each token vector. Isolating or recombining these shared self-attention and FFN blocks produces three distinct Transformer variants aligned to different task geometries.

## Three Primary Transformer Design Variants

Text comprehension and open-ended generation impose opposite constraints on information flow between positions: understanding benefits from unrestricted bidirectional context, whereas generation requires strict left-to-right causality.

### Encoder-Only Models

An **Encoder-Only** model retains only the Transformer encoder stack and discards the decoder and cross-attention layers.

> [!abstract] Definition: Encoder-Only Transformer
> An **Encoder-Only Transformer** is a Transformer variant composed exclusively of stacked encoder layers utilizing **unmasked, fully bidirectional self-attention**. Every token at position $i$ attends simultaneously to all tokens to its left ($j < i$) and all tokens to its right ($j > i$), producing deeply contextualized representations optimized for language comprehension rather than open-ended generation.

Because every token draws clues from both directions simultaneously (**bidirectional context**), encoder-only models excel at analysis, tagging, and representation tasks:

- **Text classification and sentiment analysis:** Maps an entire sequence representation to a global discrete label (e.g., positive vs. negative sentiment, spam filtering).
- **Named Entity Recognition (NER):** Performs token-level sequence tagging to locate and classify entities—for example, labeling `"Marie Curie"` as a person, `"Paris"` as a place, or `"France"` as a country.
- **Semantic similarity search and dense embeddings:** Compresses words, sentences, or passages into compact continuous vectors (**dense embeddings**, as opposed to high-dimensional sparse one-hot vectors) such that semantically similar texts cluster closely in vector space.

**BERT** (Bidirectional Encoder Representations from Transformers) is the canonical encoder-only architecture. Because its attention is unmasked and expects a complete input sequence, it is unsuitable for open-ended autoregressive generation.

### Decoder-Only Models

Tasks such as dialogue, essay composition, and code synthesis generate output sequentially without access to future tokens. Retaining only the decoder stack yields a **Decoder-Only** architecture.

> [!abstract] Definition: Decoder-Only Transformer
> A **Decoder-Only Transformer** is a Transformer variant composed exclusively of stacked decoder layers governed by a **causal mask**. Each token at step $t$ is strictly restricted to attending to itself and preceding tokens ($j \le t$), blocking any visibility into future tokens ($j > t$) and enforcing left-to-right **autoregressive generation**, where the token produced at step $t$ becomes part of the input context for step $t + 1$.

**Autoregressive generation** predicts the next token conditioned on all prior tokens and appends the prediction to the context for the subsequent step. The **causal mask** enforces this temporal ordering inside self-attention by zeroing out attention weights for $j > i$. Concentrating all parameters on next-token prediction, decoder-only architectures—including the **GPT** family, **Llama**, and **Claude**—form the backbone of modern Large Language Models (LLMs).

### Encoder-Decoder Models

Sequence-to-sequence transduction tasks—such as machine translation and **abstractive summarization** (generating novel concise phrasing capturing a document's content rather than copying source sentences)—require bidirectional comprehension of a source sequence paired with autoregressive generation of a distinct target sequence.

> [!abstract] Definition: Encoder-Decoder Transformer
> An **Encoder-Decoder Transformer** retains the classic dual-stack architecture: a bidirectional encoder builds a rich contextual representation of the entire source sequence, and an autoregressive, causally masked decoder generates the target sequence while continuously querying the encoder's output through **cross-attention** layers.

Models such as **T5** and **BART** exemplify this paradigm for machine translation, abstractive summarization, and reference-grounded question answering.

### Architectural Comparison and Selection Criteria

| Variant | Attention Mechanism | Autoregressive Generation | Core Strengths & Typical Tasks | Representative Models |
| :--- | :--- | :--- | :--- | :--- |
| **Encoder-Only** | Unmasked bidirectional self-attention | No (comprehension-focused) | Text classification, sentiment analysis, NER, dense embeddings, semantic search | BERT, DistilBERT |
| **Decoder-Only** | Causally masked (unidirectional) self-attention | Yes (pure next-token loop) | Chat, open-ended text generation, creative writing, code synthesis | GPT family, Llama, Claude |
| **Encoder-Decoder** | Bidirectional encoder self-attention + causal decoder self-attention + cross-attention | Yes (conditioned on encoded source) | Machine translation, document summarization, reference-based question answering | T5, BART |

![[dl_w06_transformer_variants_masks.webp]]

Practical architecture selection follows three criteria:

1. **Match attention flow to task structure:** Use bidirectional encoder-only models for comprehension, tagging, and classification; causal decoder-only models for open-ended generation and general LLM workflows; and encoder-decoder models for structured source-to-target transduction.
2. **Reuse a shared foundation:** Because all three variants share self-attention and position-wise FFN blocks, engineering and adaptation workflows transfer cleanly across domains.
3. **Respect hardware and latency constraints:** Deploying a multi-billion-parameter decoder-only LLM for narrow classification or short-phrase translation wastes compute, GPU memory, and latency compared to compact encoder-only or encoder-decoder models.

## BERT and Deep Bidirectional Understanding

### The Context Bottleneck of Unidirectional Models

Strictly **unidirectional** language models (reading strictly left-to-right or right-to-left) must encode each token using only one side of its context. This creates severe ambiguity on **polysemous words**—words sharing one spelling across distinct meanings.

> [!example] Example: Word-Sense Disambiguation of "Bank"
> Consider the polysemous word `"bank"` appearing in two different contexts:
> 1. A sentence referring to a **river bank** (the edge of a river).
> 2. A sentence referring to a **deposit bank** (a financial institution where money is deposited).
>
> Explain why a strictly left-to-right unidirectional model struggles to disambiguate `"bank"`, and how BERT's encoder-only architecture resolves the ambiguity.

**Solution:**
If a left-to-right model encounters `"bank"` early in a sentence—such as *"I walked down to the bank to..."*—before disambiguating tokens (`"river"` or `"deposit"`) appear to the right, its representation of `"bank"` at that position can condition only on the prefix `"I walked down to the"`. Because future tokens are masked or unseen, the sense remains unresolved at that token's encoding step. BERT resolves this by passing the full sequence through unmasked bidirectional self-attention: every token attends simultaneously to both left and right context, shifting the representation of `"bank"` toward the geographical sense when `"river"` appears anywhere in the sentence and toward the financial sense when `"deposit"` appears. $\blacksquare$

### Pre-Training Objective 1: Masked Language Modeling (MLM)

Training a multi-layer bidirectional encoder directly on next-token prediction fails due to **information leakage**: through multi-layer bidirectional attention, position $i$ can attend directly or indirectly to position $i + 1$, allowing the network to copy the target token rather than learn linguistic structure. **BERT** (Devlin et al., 2019) resolves this via a **self-supervised** cloze (fill-in-the-blank) objective called **Masked Language Modeling (MLM)**.

> [!abstract] Definition: Masked Language Modeling (MLM)
> **Masked Language Modeling** is a self-supervised pre-training objective for bidirectional encoders in which $15\%$ of the tokens in an input sequence are randomly selected and hidden before entering the network—most replaced with a dedicated `[MASK]` token. The bidirectional encoder processes the partially corrupted sequence using the remaining $85\%$ unmasked tokens as context, and an output softmax layer predicts the original identity of each masked token over the vocabulary.

For instance, given `"The [MASK] barked loudly at the mailman"`, the encoder attends to both `"The"` and `"barked loudly at the mailman"` to predict `"dog"`. Because $85\%$ of tokens remain intact while masked slots are hidden from the input, the model cannot leak target answers and is forced to learn syntax, **collocations** (habitual word pairings such as *"heavy rain"* rather than *"strong rain"*), and contextual semantics across unlabeled corpora.

> [!warning] Overloaded Term Alert: "Masking" in BERT vs. Causal Masking in Decoders
> - **Input token masking (`[MASK]`) in BERT's MLM** physically replaces $15\%$ of input tokens *before* the encoder runs so the model learns bidirectionally by predicting hidden slots.
> - **Causal attention masking in decoders** leaves input tokens intact and instead adds $-\infty$ to upper-triangular attention scores inside self-attention so token $t$ cannot attend to future tokens $j > t$.

### Pre-Training Objective 2: Next Sentence Prediction (NSP)

Token-level MLM alone does not explicitly train representations for inter-sentence relationships required by question answering or **textual inference** (determining whether one sentence entails or contradicts another). BERT therefore jointly trains on **Next Sentence Prediction (NSP)**.

> [!abstract] Definition: Next Sentence Prediction (NSP)
> **Next Sentence Prediction** is a binary classification pre-training objective in which the model receives pairs of sentences $(A, B)$:
> - In $50\%$ of training pairs, sentence $B$ is the actual consecutive sentence following sentence $A$ in the original corpus (labeled `IsNext`).
> - In the remaining $50\%$ of pairs, sentence $B$ is a random sentence sampled from elsewhere in the corpus (labeled `NotNext`).
>
> The model predicts whether $B$ genuinely follows $A$, encouraging the encoder stack to learn document-level coherence and inter-sentence relationships.

### BERT's Two-Phase Operational Workflow

BERT decouples expensive general representation learning from lightweight task adaptation:

1. **Phase 1 — Pre-Training:** The encoder **backbone** is trained once on large unlabeled corpora—specifically **BooksCorpus** and **English Wikipedia**, totaling over $3.3\text{ billion}$ words—using self-supervised MLM and NSP.
2. **Phase 2 — Fine-Tuning:** Practitioners load the pre-trained backbone, attach a lightweight **task-specific output head** (e.g., a linear classifier for sentiment or token-level heads for NER), and run supervised training on a small labeled downstream dataset.

> [!summary] Key Takeaway: The Encoder-Only Paradigm
> BERT established that a single expensive self-supervised pre-training pass on unlabeled text enables fast, low-cost fine-tuning across downstream language understanding benchmarks.

While encoder-only models optimize comprehension, generative AI and frontier LLMs require open-ended synthesis—motivating the industry's consolidation around uniform decoder-only architectures.

---

# 6.2 Decoder-Only Models and Large Language Models (LLMs)

## The Architectural Shift to Decoder-Only Models

As language models scaled from millions to billions of parameters, maintaining separate encoder and decoder stacks coupled by cross-attention introduced engineering overhead without superior scaling returns. Frontier LLMs such as **GPT**, **Llama**, and **Claude** standardized on a uniform stack of identical decoder blocks for three reasons:

- **Architectural simplicity:** Fewer distinct module types to implement, tune, and shard across distributed GPU clusters.
- **Unified compute focus:** All parameters and FLOPs optimize a single generative next-token objective rather than being split across two stacks.
- **Exceptional scalability:** Uniform decoder columns scale smoothly and predictably across parameter counts and trillion-token datasets.

## Autoregressive Generation and Causal Masking

### Autoregressive Next-Token Prediction Loop

A decoder-only LLM unifies diverse tasks—question answering, translation, code synthesis—as text completion conditioned on an initial **prompt**. Inference executes a four-stage **autoregressive loop**:

1. **Input Sequence:** Pass the current token sequence (initially the prompt) into the model.
2. **Forward Pass:** Compute contextual **hidden states** across the stacked decoder blocks.
3. **Probability Distribution:** Project the final hidden state at the last position to vocabulary-wide **logits** (unbounded real-valued scores per vocabulary token) and apply softmax to obtain a normalized next-token probability distribution.
4. **Sample and Append:** Select a token from the distribution, append it to the context sequence, and return to Stage 1.

Generation terminates when the model emits a special **end-of-sequence (EOS) token** or reaches a maximum length limit.

### Mathematical Formulation of Causal Masking

While inference is sequential because future predictions do not yet exist, training uses complete ground-truth sequences of length $T$. Processing all $T$ tokens in a single parallel forward pass—where position $i$ predicts token $i + 1$—requires preventing position $i$ from attending to future positions $j > i$ to avoid target leakage.

> [!abstract] Definition: Causal Masking
> In a decoder-only self-attention layer operating on a sequence of length $T$, let $S \in \mathbb{R}^{T \times T}$ denote the raw pre-softmax attention score matrix, where entry $S_{i,j}$ measures the affinity between query token $i$ and key token $j$. The **causal mask** $M \in \mathbb{R}^{T \times T}$ is an upper-triangular matrix defined by:
> $$
> M_{i,j} =
> \begin{cases}
> 0, & \text{if } j \le i \\
> -\infty, & \text{if } j > i
> \end{cases}
> $$
> Adding $M$ to $S$ prior to applying the row-wise softmax yields masked attention weights:
> $$
> A_{i,j} = \text{softmax}(S + M)_{i,j} = \frac{\exp(S_{i,j} + M_{i,j})}{\sum_{k=1}^{T} \exp(S_{i,k} + M_{i,k})}
> $$
> Because $\exp(-\infty) = 0$, every future position $j > i$ receives an exact attention weight of $A_{i,j} = 0$.

Here $i \in \{1, \dots, T\}$ indexes the query position, $j \in \{1, \dots, T\}$ indexes the key position, and $k$ sums over all candidate keys in row $i$. For a $T = 3$ sequence (`"The"`, `"cat"`, `"sat"`), row $1$ has mask $[0, -\infty, -\infty]$ (attends only to `"The"`), row $2$ has $[0, 0, -\infty]$ (attends to `"The"`, `"cat"`), and row $3$ has $[0, 0, 0]$ (attends to all three). Thus, parallel GPU training preserves strict left-to-right causality.

<video src="dl_w06_autoregressive_causal_mask.webm" autoplay loop muted playsinline></video>

### End-to-End Data Flow in a GPT-Style Decoder

1. **Tokenization:** Raw text is segmented into discrete integer token IDs.
2. **Embeddings and Positional Coordinates:** Token IDs index dense embedding vectors summed with positional encodings.
3. **Stacked Decoder Blocks ($N$ Layers):** The sequence tensor passes through $N$ identical decoder blocks, each containing causal self-attention and a position-wise FFN.
4. **Vocabulary Projection:** A linear head projects the final hidden state of the latest position to vocabulary logits.
5. **Softmax and Sampling:** Softmax normalizes logits into probabilities; a decoding rule selects the next token, appends it, and repeats the loop.

*(Notation distinction: in architectural block counts, $N$ denotes the number of decoder layers; in scaling laws below, $N$ denotes total trainable parameters.)*

## Foundations of Large Language Models

### Next-Token Prediction at Scale

During **pre-training**, base models such as **Llama 3** process trillions of tokens from books, web corpora, and source code, minimizing cross-entropy loss on next-token prediction across every context window. Driving down next-token loss across mathematical derivations, codebases, and prose forces the model to internalize syntax, semantics, world facts, and multi-step reasoning patterns.

> [!example] Example: Next-Token Prediction Distribution
> Suppose a pre-trained decoder-only LLM receives the partial input context:
> `"the cat sat on the"`
> Describe how the model produces its next-token prediction and how candidate vocabulary words are ranked.

**Solution:**
The model tokenizes `"the cat sat on the"`, runs a forward pass through its $N$ causally masked decoder blocks, linearly projects the final hidden state at the last token (`"the"`) to vocabulary logits, and applies softmax to form $P(w \mid \text{"the cat sat on the"})$ over all $w \in V$. Learned statistical and semantic patterns concentrate probability mass on contextually coherent continuations—ranking `"mat"` higher than plausible alternatives like `"rug"` or `"roof"`, while assigning near-zero probability to syntactically or semantically incompatible tokens. $\blacksquare$

### Neural Scaling Laws and Compute-Optimal Training (Chinchilla)

Because frontier pre-training runs incur massive compute budgets, empirical **Neural Scaling Laws** provide quantitative forecasts linking resource allocation to test loss.

> [!theorem] Power-Law Scaling and the Chinchilla Compute-Optimal Principle
> As model parameter count $N$, training dataset size $D$ (measured in tokens), or training compute budget $C$ increases, a Large Language Model's test loss $L$ decreases smoothly as a **power law**—appearing as a straight downward-sloping line on a log-log plot.
>
> Under the standard Transformer training compute approximation:
> $$
> C \approx 6 N D
> $$
> DeepMind's **Chinchilla** study established that scaling parameter count $N$ alone produces severely undertrained models that waste compute. To achieve **compute-optimal** performance for a fixed budget $C$, training data volume $D$ must scale in direct proportion to parameter count $N$.

A power law $L \propto X^{-\alpha}$ ($\alpha > 0$) yields a linear log-log relation $\log L = -\alpha \log X + \text{const}$ across orders of magnitude, enabling labs to extrapolate full-scale test loss from small pilot runs. In $C \approx 6ND$, $C$ is total compute in **FLOPs** (floating-point operations), $N$ is total trainable parameters, $D$ is training tokens, and the factor $6$ reflects roughly $2$ FLOPs per parameter per token in the forward pass (multiply-accumulate) plus $4$ FLOPs during backpropagation (activation and weight gradients). **Compute-optimal** training minimizes loss under a fixed budget $C$: Chinchilla demonstrated that smaller models trained on proportionally larger token budgets $D$ outperform oversized, data-starved models while also reducing inference cost.

![[dl_w06_scaling_laws_chinchilla.webp]]

### Emergent Abilities and the Measurement Debate

Unlike smooth power-law reductions in cross-entropy loss, downstream task benchmarks sometimes exhibit sharp discontinuities termed **Emergent Abilities**.

> [!abstract] Definition: Emergent Ability
> An **emergent ability** is a capability that is virtually absent (near random or flat performance) in smaller language models, yet appears abruptly once model scale crosses a critical threshold—behaving like a qualitative phase shift without any explicit architectural or code changes.

Canonical examples include:

- **Multi-step arithmetic and advanced calculus:** Chaining intermediate algebraic or logical operations to reach an exact solution.
- **In-Context Learning (ICL):** Adapting to a novel task at inference time solely from input–output demonstrations placed in the prompt, with zero gradient updates—for example, prompting `"apple -> pomme"`, `"house -> maison"`, `"book ->"` elicits `"livre"` directly from forward activations.

> [!warning] Open Scientific Debate: Is Emergence a Metric Artifact?
> Researchers remain divided on whether emergent abilities represent true phase transitions or artifacts of **discontinuous evaluation metrics** (such as all-or-nothing exact-match accuracy). Under strict exact-match scoring, a model solving $4$ of $5$ digits correctly scores $0$, masking smooth underlying progress until the final step succeeds—whereas continuous or partial-credit metrics often reveal gradual improvement.

### Beyond Raw Scale: Data Quality, Alignment, and Inference Efficiency

Modern LLM development extends beyond naive parameter scaling along three axes:

1. **Data Quality Over Raw Quantity:** Overtraining compact architectures on curated, high-signal corpora consistently outperforms training larger models on noisy web scrapes.
2. **Post-Training Alignment (SFT and RLHF):** Next-token pre-training yields a raw **base model** that mimics internet text completion rather than following instructions. Converting a base model into a safe, helpful assistant requires **alignment**: **Supervised Fine-Tuning (SFT)** on curated prompt–response demonstrations, followed by **Reinforcement Learning from Human Feedback (RLHF)** using human preference rankings.
3. **The Efficiency Frontier:** Production systems optimize for **inference cost**, **latency** (wall-clock time from prompt submission to generated output), and hardware constraints rather than parameter count alone.

Scaling decoder-only LLMs to long contexts and high throughput encounters two immediate engineering bottlenecks—quadratic self-attention memory traffic and token sequence length—addressed next.

---

# 6.3 Advanced Transformer Techniques and Tokenisation

## Hardware Bottlenecks in Standard Self-Attention

In standard scaled dot-product attention over sequence length $T$, computing pairwise affinities yields a dense $T \times T$ attention matrix, causing both arithmetic work and memory footprint to scale quadratically:

$$
\text{Complexity} = O(T^2)
$$

Increasing the **context window** (maximum input sequence length $T$) by $10\times$ from $T = 1{,}000$ to $T = 10{,}000$ increases the $T \times T$ attention matrix from $10^6$ to $10^8$ entries ($100\times$). Profiling reveals that standard attention is constrained not by raw FLOPs (**compute-bound**), but by data movement (**memory-bandwidth-bound** / **I/O-bound**).

> [!note] The 61% Rule of GPU Attention Profiling
> Profiling standard Transformer execution reveals an imbalance known as the **61% Rule**:
> - Dense matrix multiplications account for **$99\%$** of all raw arithmetic operations (FLOPs).
> - Yet memory traffic management (reading and writing intermediate tensors between slow High Bandwidth Memory and compute units) consumes **$61\%$** of total runtime.

Accelerating long-context Transformers therefore requires reducing HBM memory traffic and breaking quadratic $T \times T$ storage.

## Hardware-Aware and Architectural Efficiency Innovations

### FlashAttention: Tiling and Recomputation

Modern GPUs separate memory into two tiers: large, slower off-chip **High Bandwidth Memory (HBM)** (tens of GBs) and tiny, ultra-fast on-chip **SRAM** (tens of MBs) adjacent to compute cores. Standard attention writes the $T \times T$ score matrix $QK^\top$ to HBM, reads it back for row-wise softmax, writes the normalized $T \times T$ matrix to HBM, and reads it again to multiply by $V$.

**FlashAttention** (2022) computes **exact** mathematical attention without materializing the $T \times T$ matrix in HBM via two coupled techniques:

1. **Tiling:** Partitions $Q$, $K$, and $V$ into blocks small enough to reside in on-chip SRAM. Attention scores, incremental softmax normalization, and weighted $V$ sums are accumulated tile-by-tile inside SRAM, avoiding HBM round-trips for the $T \times T$ matrix.
2. **Recomputation:** Rather than storing the $T \times T$ attention matrix for backpropagation, FlashAttention stores only small block-level softmax normalization scalars and recomputes each attention tile on the fly inside SRAM during the backward pass.

This trades cheap, otherwise-idle arithmetic recomputation to slash slow HBM I/O, achieving substantial wall-clock speedups and $O(T)$ attention memory with zero approximation error.

<video src="dl_w06_flashattention_tiling.webm" autoplay loop muted playsinline></video>

### Sparse Attention: DSA and NSA

Because most token pairs in long documents have negligible semantic interaction, **Sparse Attention** restricts attention to a subset of pairs to reduce the $O(T^2)$ arithmetic count:

- **Data-Dependent Sparse Attention (DSA):** Dynamically evaluates token content at runtime to route each query exclusively to its top-$k$ most relevant key tokens.
- **Neural Sparse Attention (NSA):** Enforces fixed, hierarchical local sparsity patterns to keep memory access patterns regular and GPU-friendly.

### Structural Interventions Beyond Attention

Three complementary architectural mechanisms target FFN capacity, inference KV-cache growth, and asymptotic sequence scaling:

1. **Mixture of Experts (MoE):** Replaces a single dense FFN with multiple specialized **expert** sub-networks gated by a learned **router**. For each token, the router activates only the top-scoring expert(s) (**conditional computation**), decoupling total parameter capacity from active per-token FLOPs.
2. **Latent KV Compression / Multi-Head Latent Attention (MLA):** LLM inference splits into parallel **prefill** (processing prompt tokens) and sequential **decode** (generating tokens one-by-one). During decode, engines cache past Key and Value tensors in HBM (**KV cache**), which grows linearly with $T$ and saturates memory bandwidth. **MLA** projects multi-head $K$ and $V$ tensors into a compact **low-rank latent vector** per token before caching, reducing KV-cache footprint and HBM traffic.
3. **Hybrid Stacks:** Interleaves standard attention layers with linear-time ($O(T)$) sequence layers such as **State Space Models (SSMs)**, combining exact associative recall from attention with linear-time state propagation.

| Efficiency Technique | Primary Bottleneck Targeted | Core Mechanism | Exact or Structural Change? |
| :--- | :--- | :--- | :--- |
| **FlashAttention** | GPU HBM memory I/O bandwidth ($61\%$ rule) | Tiling $Q, K, V$ into fast SRAM + backward-pass recomputation | Exact attention (hardware-aware I/O optimization) |
| **Sparse Attention (DSA / NSA)** | Quadratic $O(T^2)$ sequence scaling | Attend only to top-$k$ dynamic tokens (DSA) or fixed hierarchical local windows (NSA) | Sparse approximation of full attention |
| **Mixture of Experts (MoE)** | Feed-forward compute vs. parameter capacity | Dynamic router dispatches each token to specialized FFN experts | Conditional computation in FFN layers |
| **Latent KV Compression (MLA)** | Inference KV-cache memory & bandwidth | Downsamples KV cache into a low-rank latent vector per token | Low-rank compression of KV cache |
| **Hybrid Stacks** | Long-context runtime scaling | Interleaves standard attention layers with linear-time layers (e.g., SSMs) | Mixed-layer backbone architecture |

> [!summary] Hardware-Software Co-Design
> Modern efficient Transformers co-design model architectures and algorithms directly around physical GPU memory hierarchies rather than optimizing abstract FLOP counts in isolation.

## Tokenization and Vocabulary Construction

Since attention and KV-cache costs depend directly on sequence length $T$, the mapping from raw text to token IDs—handled by the **tokenizer** over a fixed **vocabulary** of size $|V|$—directly governs both efficiency and representational quality.

### The Vocabulary Crisis: Word-Level vs. Character-Level vs. Subword

- **Word-Level Tokenization:** Assigns an ID per whole word. Morphological variants, jargon, and typos inflate $|V|$, and unseen words cause **Out-Of-Vocabulary (OOV)** failures (collapsing to an unknown token).
- **Character-Level Tokenization:** Assigns an ID per character, eliminating OOV failures but drastically inflating sequence length $T$ (magnifying $O(T^2)$ attention cost) and forcing early layers to assemble word semantics from raw characters.
- **Subword Tokenization:** Preserves frequent whole words while splitting rare or compound words into reusable **morphemes** (prefixes, roots, suffixes), achieving a compact fixed $|V|$, zero OOV failures, and short sequence lengths $T$.

### Byte Pair Encoding (BPE)

Adapted from data compression (Sennrich et al.) and popularized by the **GPT** family, **BPE** builds a subword vocabulary greedily from character co-occurrence frequencies.

> [!abstract] Definition: Byte Pair Encoding (BPE)
> **Byte Pair Encoding** constructs a subword vocabulary iteratively from the bottom up:
> 1. Initialize the base vocabulary with every individual character present in the training corpus.
> 2. Scan the corpus and count all co-occurring adjacent pairs of tokens.
> 3. Merge the single most frequent adjacent pair into a new subword token and add it to the vocabulary.
> 4. Repeat Steps 2–3 until the vocabulary reaches the target size $|V|$.

On a corpus containing `"low"`, `"low"`, and `"lower"`, initial character sequences `["l","o","w"]`, `["l","o","w"]`, `["l","o","w","e","r"]` have `("l","o")` and `("o","w")` appearing $3$ times each; merging `("l","o")` $\to$ `"lo"` yields `["lo","w"]`, and merging `("lo","w")` $\to$ `"low"` yields `["low"]`, `["low"]`, `["low","e","r"]`.

> [!example] Example: Morphological Decomposition via BPE
> Show how a BPE tokenizer handles a relatively rare derived word like `"unhappiness"` while keeping sequence length short and avoiding an out-of-vocabulary failure.

**Solution:**
Applying its learned frequency-based merge table from character primitives upward, BPE segments `"unhappiness"` into common morphological subwords `["un", "happi", "ness"]`. Even if the full derived word is absent as a single vocabulary entry, it is encoded in three semantically structured tokens without OOV collapse or character-level length explosion. $\blacksquare$

### WordPiece

Used in **BERT**, **WordPiece** replaces raw frequency merging with a likelihood-driven criterion so common incidental letter pairs do not outrank cohesive morphemes.

> [!abstract] Definition: WordPiece Tokenization
> **WordPiece** builds a subword vocabulary bottom-up by evaluating each candidate adjacent token pair using a **Pointwise Mutual Information (PMI)**-style score to select the merge that maximizes overall language model likelihood on the training data—prioritizing combinations with high informational value rather than sheer repetition. To distinguish word starts from word continuations, any subword occurring in the middle or end of a word is prefixed with dual hash symbols (`##`).

A PMI-style score favors pairs $(a, b)$ with high $\frac{\text{count}(ab)}{\text{count}(a)\,\text{count}(b)}$, prioritizing statistically coupled fragments over pairs whose components merely occur often independently.

> [!example] Example: WordPiece Continuation Prefix (`##`)
> Illustrate how WordPiece tokenizes the inflected word `"playing"` using its continuation marker convention.

**Solution:**
WordPiece splits `"playing"` into the word-initial root `"play"` and the continuation suffix `"##ing"`, where `##` denotes attachment to the preceding token without an intervening space, yielding `["play", "##ing"]`. $\blacksquare$

### SentencePiece

Both BPE and WordPiece typically rely on whitespace-based **pre-tokenization**, which fails on scripts without word-boundary spaces such as **Chinese**, **Japanese**, and **Thai**.

> [!abstract] Definition: SentencePiece
> **SentencePiece** is a language-agnostic tokenization framework that treats input text as a raw, unbroken **Unicode character stream** without language-specific pre-tokenization. Spaces are treated identically to ordinary characters and encoded explicitly using a dedicated meta-character (an underscore `_`). SentencePiece is **fully reversible** (detokenization reconstructs the exact original string) and supports either **BPE** or **Unigram** optimization internally.

Encoding spaces explicitly as `_` guarantees lossless byte-for-byte detokenization. Internally, SentencePiece supports bottom-up **BPE** or top-down **Unigram** pruning (iteratively removing candidate tokens from a large initial vocabulary whose deletion minimally reduces corpus likelihood until reaching $|V|$). It is standard in multilingual models such as **T5** and **mBERT**.

### Vocabulary Engineering Trade-Offs and Comparison

| Algorithm | Merge / Selection Criterion | Whitespace & Subword Notation | Primary Strength | Representative Models |
| :--- | :--- | :--- | :--- | :--- |
| **BPE** | Highest raw co-occurrence frequency of adjacent pairs | Relies on pre-tokenization (whitespace) | Simple, fast, captures morphological roots cleanly | GPT family |
| **WordPiece** | Maximum training-data language model likelihood (PMI-based score) | Relies on pre-tokenization; uses `##` prefix for non-initial subwords | Prioritizes high-information merges over raw repetition | BERT, DistilBERT |
| **SentencePiece** | Supports either **BPE** or **Unigram** optimization internally | Raw Unicode stream; encodes spaces with meta-character (`_`) | Fully reversible; works natively on non-spaced multilingual scripts (Chinese, Japanese, Thai) | T5, mBERT |

> [!note] Core Vocabulary Trade-Off: Memory vs. Sequence Length
> - **Larger $|V|$:** Packs more characters per token, shortening sequence length $T$ and reducing $O(T^2)$ attention cost.
> - **However:** Larger $|V|$ expands both the input embedding table and the final output projection matrix, increasing GPU parameter count and memory footprint.

Once tokenized inputs pass through the Transformer to produce next-token probability vectors, generating coherent text requires an explicit **decoding strategy**.

---

# 6.4 Inference and Decoding Strategies

## The Decoding Search Space Problem

*(Notation shift: in Sections 6.2–6.3, $T$ denoted sequence length; in decoding below, $L$ denotes output sequence length and $T$ denotes **Temperature**.)*

Given prompt $x$, exact maximum-likelihood decoding seeks the output sequence $y = (y_1, y_2, \dots, y_L)$ maximizing joint conditional probability:

$$
y^* = \arg\max_{y} P(y \mid x) = \arg\max_{y} \prod_{t=1}^{L} P(y_t \mid x, y_{<t})
$$

where $y_{<t} = (y_1, \dots, y_{t-1})$ denotes previously generated tokens. Because each of the $L$ steps branches across $|V|$ choices, the search space has size $|V|^L$ (e.g., $50{,}000^{20}$ for $L=20$), rendering exhaustive global search intractable. Practical decoding relies on approximate **deterministic** or **stochastic sampling** algorithms.

## Deterministic Decoding Methods

### Greedy Search

**Greedy Search** commits at each step $t$ to the locally most probable token:

$$
y_t = \arg\max_{w \in V} P(w \mid x, y_{<t})
$$

While fast and deterministic, greedy search suffers from **myopia**: choosing a high-probability token at step $t$ can miss a much higher joint-probability path. For example, if `"A"` ($0.5$) leads to a best continuation of $0.4$ (joint score $0.20$), whereas `"B"` ($0.4$) leads to $0.9$ (joint score $0.36$), greedy search commits to `"A"` and misses the $0.36$ path.

### Beam Search

**Beam Search** mitigates myopia by tracking $k$ parallel partial **hypotheses** (where $k$ is the **beam width**) at each step, expanding each with candidate next tokens, and pruning down to the top $k$ sequences by cumulative probability. With $k = 2$, the example above retains both `"A"` and `"B"` at step $1$ and selects the $0.36$ path at step $2$.

Although beam search improves fluency and global coherence over greedy search, both deterministic likelihood-maximizing methods suffer from **text degeneration** in open-ended generation (Holtzman et al.)—producing bland phrasing and repetitive loops (e.g., *"I don't know. I don't know..."*) where repeated spans accumulate artificially high likelihood.

## Stochastic Sampling Methods

Stochastic decoding samples from the predicted distribution rather than taking strict argmaxes, using three primary controls.

### Temperature Scaling

**Temperature Scaling** divides raw pre-softmax logits $z = (z_1, \dots, z_{|V|})$ by a positive scalar $T > 0$ before softmax.

> [!abstract] Definition: Temperature Scaling
> Given raw vocabulary logits $z_i$ and a temperature parameter $T > 0$, the temperature-scaled softmax probability of token $w_i$ is:
> $$
> P_T(w_i) = \frac{\exp(z_i / T)}{\sum_{j=1}^{|V|} \exp(z_j / T)}
> $$
> - **$T > 1$ (High Temperature):** Flattens the distribution, raising the relative probability of less common words and increasing creative diversity.
> - **$T < 1$ (Low Temperature):** Sharpens the distribution, concentrating probability mass on the model's highest-confidence predictions for focused, conservative output.
> - **$T = 1$:** Preserves the unmodified model distribution.

For logits $z = (2.0, 1.0, 0.0)$:
- $T = 1.0$ gives $(66.5\%, 24.5\%, 9.0\%)$.
- $T = 0.5$ amplifies logit gaps to $(4.0, 2.0, 0.0)$, sharpening to $(86.7\%, 11.7\%, 1.6\%)$; as $T \to 0^+$, the distribution collapses onto the argmax (recovering Greedy Search).
- $T = 2.0$ compresses gaps to $(1.0, 0.5, 0.0)$, flattening to $(50.6\%, 30.7\%, 18.6\%)$; as $T \to \infty$, probabilities converge to uniform.

At $T > 1$, flattening elevates collective probability mass across tens of thousands of implausible **long-tail** tokens, risking incoherent samples.

### Top-k Filtering

**Top-$k$ Filtering** truncates the vocabulary to the $k$ highest-probability tokens, zeroes all others, and **renormalizes** the remaining $k$ probabilities to sum to $1$ before sampling. *(Notation distinction: $k$ denotes top-$k$ attended keys in DSA, beam width in Beam Search, and candidate pool size here.)*

A **static pool size $k$** adapts poorly to varying model entropy:
- On **peaked distributions** (e.g., `"The capital of France is"`), fixed $k = 20$ retains $\sim 17$ low-probability noise tokens.
- On **flat distributions** (e.g., `"Yesterday I walked into the"`), fixed $k = 20$ prematurely truncates dozens of valid nouns.

### Nucleus Sampling (Top-p)

**Nucleus Sampling (Top-$p$)** (Holtzman et al.) replaces a fixed token count with a dynamic cumulative probability threshold.

> [!abstract] Definition: Nucleus Sampling (Top-p)
> Given a cumulative probability threshold $p \in (0, 1]$ (commonly $p \approx 0.90$), **Nucleus Sampling** sorts vocabulary tokens in descending order of probability and forms the smallest top-ranked subset $V^{(p)} \subseteq V$ (the **nucleus**) whose cumulative probability mass meets or exceeds $p$:
> $$
> \sum_{w \in V^{(p)}} P(w \mid x, y_{<t}) \ge p
> $$
> Probabilities outside $V^{(p)}$ are zeroed out, the remaining probabilities inside $V^{(p)}$ are renormalized, and the next token is sampled from $V^{(p)}$.

With $p = 0.90$, if the top token holds $92\%$ mass, $V^{(0.90)}$ shrinks to $1$ token; if probability is spread across many valid options, $V^{(0.90)}$ expands dynamically (e.g., to $35$ tokens). This adaptive filtering makes Top-$p$ the standard default for generative text.

![[dl_w06_decoding_strategies.webp]]

## Aligning Decoding Parameters to Downstream Tasks

| Decoding Strategy | Category | Core Mechanism | Strengths | Limitations / Pitfalls | Best-Fit Tasks |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Greedy Search** | Deterministic | Picks single highest-probability token at each step | Extremely fast, deterministic | Myopic; prone to dull, repetitive loops | Fast factual lookup, strict coding baselines |
| **Beam Search** | Deterministic | Maintains top-$k$ cumulative-score hypotheses in parallel | Stronger global coherence than greedy | Higher compute; still vulnerable to safe/repetitive degeneration | Structured reasoning, math, translation |
| **Temperature ($T$)** | Stochastic modifier | Divides logits by $T$ before softmax | Smoothly dials focus ($T < 1$) vs. diversity ($T > 1$) | High $T$ alone admits chaotic long-tail tokens | Combined with Top-$k$ or Top-$p$ across tasks |
| **Top-$k$ Filtering** | Stochastic truncation | Samples only from fixed top-$k$ tokens | Prunes nonsensical long tail cleanly | Static $k$ fails to adapt to peaked vs. flat confidence | Controlled creative generation |
| **Nucleus (Top-$p$)** | Stochastic adaptive truncation | Samples from smallest prefix summing to $\ge p$ | Dynamically shrinks/expands pool with confidence | Requires tuning $p$ alongside $T$ | Natural dialogue, storytelling, general chat (modern default) |

- **Precision-critical tasks** (math, logical reasoning, deterministic code): use Greedy Search, Beam Search, or low temperature ($T < 1$).
- **Open-ended generation** (dialogue, storytelling): combine Temperature with Top-$k$ or Top-$p$ sampling.

> [!note] Empirical Tuning in Practice
> Decoding hyperparameters ($T$, $k$, $p$) have no universal thresholds; production tuning iteratively evaluates representative validation outputs to balance coherence and diversity.

Because training frontier Transformers from scratch is prohibitively costly for most organizations, practical deployment leverages **transfer learning** and external retrieval.

---

# 6.5 Transfer Learning with Transformers

## Overcoming Historical NLP Bottlenecks

Prior to Transformers, NLP lacked general-purpose transfer learning comparable to ImageNet-pretrained CNNs due to two bottlenecks:

1. **Static Word Embeddings:** Methods such as **Word2Vec** assigned each word a single fixed vector independent of context (e.g., `"bank"` received the identical vector in financial and river contexts).
2. **Sequential RNN Bottleneck:** Token-by-token recurrence prevented GPU parallelization and degraded long-range dependency retention, making web-scale self-supervised pre-training impractical.

## Multi-Head Self-Attention: The Engine of Contextual Transfer

Transformers eliminated both bottlenecks via parallel **Multi-Head Self-Attention** inside a four-stage layer pipeline:

1. Segment text into subword tokens.
2. Sum token embeddings with positional encodings.
3. Project token representations into **Query ($Q$)**, **Key ($K$)**, and **Value ($V$)** matrices for parallel multi-head attention.
4. Apply residual **Add & Norm** (skip connection + Layer Normalization) followed by a position-wise FFN.

> [!abstract] Definition: Scaled Dot-Product Attention
> Given Query matrix $Q$, Key matrix $K$ (each of key dimension $d_k$), and Value matrix $V$, **Scaled Dot-Product Attention** computes context-aware output representations as:
> $$
> \text{Attention}(Q, K, V) = \text{softmax}\!\left(\frac{Q K^\top}{\sqrt{d_k}}\right) V
> $$
> - The dot product $Q K^\top$ scores how strongly every token should attend to every other token in the sequence.
> - Dividing by $\sqrt{d_k}$ scales down large dot-product magnitudes so softmax does not saturate, stabilizing gradients during backpropagation.
> - Softmax normalizes the scores into attention weights, which compute a dynamic weighted sum of the Value vectors $V$.

Running multiple independent attention heads in parallel allows each layer to capture syntactic, coreference, and semantic relations simultaneously, producing **dynamic contextual embeddings** where token vectors shift according to surrounding context.

## The NLP ImageNet Moment: Pre-Train Once, Fine-Tune Anywhere

Parallel self-supervised pre-training enabled general-purpose NLP transfer learning without requiring manual labels at pre-training scale:

- **Phase 1 — Pre-Training:** Train a **foundation model** (e.g., **BERT**, **GPT**, **T5**) once on billions of unlabeled tokens to acquire general syntax and world knowledge.
- **Phase 2 — Fine-Tuning:** Load the pre-trained backbone, attach a task-specific head, and train briefly on labeled downstream data (either updating only the head or updating all weights with a small learning rate). Adapting outer task layers gently preserves general pre-trained competence while specializing behavior.

## Evaluating Fine-Tuned Models and Choosing an Enterprise Strategy

### Verifying Transfer Learning Performance

Evaluating a fine-tuned Transformer combines two checks:

1. **Direct Probing (Qualitative):** Query the model with domain-specific test prompts to verify output coherence and domain accuracy.
2. **Task-Specific Evaluation Metrics (Quantitative):** Evaluate on a **held-out test set** using task-appropriate metrics—for classification, accuracy alongside **precision**, **recall**, and a **confusion matrix**.

### Pre-Training from Scratch vs. Fine-Tuning vs. RAG

Parametric weights encode a **static snapshot** frozen at training cutoff; on evolving facts (e.g., revised **RBI financial regulations**), pure pre-trained models become outdated and **hallucinate**. **Retrieval-Augmented Generation (RAG)** resolves this at inference time without weight retraining by querying an up-to-date external document store and injecting retrieved passages into the prompt as grounding context. Updating a RAG index is substantially cheaper than periodic full-model retraining ($6$–$12$ month cycles).

| Enterprise Strategy | Core Mechanism | Data & Compute Cost | Handling Evolving Knowledge (e.g., New Regulations) | When to Choose |
| :--- | :--- | :--- | :--- | :--- |
| **Pre-Training from Scratch** | Train an entire LLM from random weights on massive domain/general corpora | Extremely high (massive GPU clusters & data curation) | Requires costly full retraining every $6$–$12$ months to stay current | Almost exclusively tech giants (Google, Microsoft, Meta, OpenAI) with massive infrastructure |
| **Fine-Tuning (Transfer Learning)** | Take a pre-trained backbone, attach/adapt outer task layers on labeled domain data | Low to moderate (minutes to hours on modest hardware) | Requires periodic re-fine-tuning if task distribution shifts | Adapting a base model to a specific structured task (classification, NER, domain tone/format) |
| **Retrieval-Augmented Generation (RAG)** | Keep generic LLM weights fixed; retrieve current external/policy documents as runtime context | Very low (no weight retraining required) | Cheaply update the external document store whenever policies or facts change | Small, mid-size, and large organizations needing accurate, real-time domain answers (e.g., banking/healthcare chatbots) |

> [!note] Industry Rule of Thumb
> Most enterprises adopt an existing foundation model and combine **fine-tuning** (for task structure, format, and style) with **RAG** (for dynamic, verifiable factual knowledge).

Section 6.6 implements Phase 2 fine-tuning in PyTorch and Hugging Face using **DistilBERT** for binary sentiment classification.

---

# 6.6 Experiential Learning: Fine-Tuning DistilBERT for Sentiment Classification

## Problem Framing and Motivation: Why DistilBERT?

Full-scale BERT-Base encoders incur high parameter counts and inference latency on constrained hardware. In `Module_6_EL_.ipynb`, we fine-tune **DistilBERT** (Sanh et al., 2019), a compressed $6$-layer **student** encoder trained via **knowledge distillation**—matching the soft token probability distributions of a $12$-layer BERT-Base **teacher** rather than relying on weight pruning or quantization. DistilBERT achieves:

- **$97\%$** of BERT's language comprehension performance,
- **$40\%$** fewer parameters, and
- **$60\%$** faster execution.

The workflow spans five stages: (1) environment setup, (2) subword tokenization and `Dataset` wrapping, (3) loading `DistilBertForSequenceClassification`, (4) fine-tuning with `AdamW` and linear warmup, and (5) inference verification.

> [!note] Hugging Face `Trainer` API vs. Explicit PyTorch Training Loop
> While the setup imports Hugging Face's high-level `Trainer` and `TrainingArguments` (with `compute_metrics`) used in larger workflows, the training cell executes an explicit **native PyTorch loop** (`DataLoader`, `AdamW`, `get_linear_schedule_with_warmup`, gradient clipping) to keep forward, backward, and scheduler steps transparent.

## Environment Setup and Dependencies

Setting `torch.manual_seed(42)` ensures reproducible head initialization and batch shuffling; `device` selects CUDA if available and CPU otherwise.

```python
# Install tf-keras dependency if needed in the notebook environment
# pip install tf-keras

import torch
from torch.utils.data import Dataset
from transformers import (
    DistilBertTokenizerFast,
    DistilBertForSequenceClassification,
    Trainer,
    TrainingArguments,
)
import numpy as np

torch.manual_seed(42)
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
print("PyTorch:", torch.__version__, "| device:", device)
```

**Executed Output:**
```text
PyTorch: 2.11.0+cpu | device: cpu
```

## Dataset Preparation and Subword Tokenization

Variable-length text batches require `padding=True`, `truncation=True`, and `max_length=128` to form rectangular tensors. `DistilBertTokenizerFast.from_pretrained("distilbert-base-uncased")` (lowercase WordPiece tokenization) returns synchronized `input_ids` and binary `attention_mask` ($1$ for real tokens, $0$ for `[PAD]` tokens).

> [!warning] Overloaded Term Alert: All Three "Masks" in Week 6
> 1. **MLM `[MASK]` token (Section 6.1):** Replaces $15\%$ of input tokens during BERT pre-training for bidirectional cloze prediction.
> 2. **Causal attention mask (Section 6.2):** An upper-triangular $-\infty$ matrix inside decoder self-attention blocking attention to $j > i$.
> 3. **Padding `attention_mask` (Section 6.6):** A binary $1/0$ mask instructing self-attention to ignore artificial `[PAD]` positions in rectangular batches.

`TextClassificationDataset` wraps `encodings` and `labels` into the dictionary interface expected by Hugging Face models.

```python
# Dataset Preparation & Tokenization

class TextClassificationDataset(Dataset):
    def __init__(self, encodings, labels):
        self.encodings = encodings
        self.labels = labels

    def __getitem__(self, idx):
        # Format dictionary of tensors for PyTorch / Hugging Face compatibility
        item = {key: torch.tensor(val[idx]) for key, val in self.encodings.items()}
        item["labels"] = torch.tensor(self.labels[idx])
        return item

    def __len__(self):
        return len(self.labels)


# 1. Dummy dataset setup (Text samples & binary sentiment labels)
train_texts = [
    "I loved this movie, it was absolutely wonderful!",
    "Terrible experience, I hated every minute of it.",
    "Great acting and marvelous direction.",
    "Boring plot, waste of time and money.",
]
train_labels = [1, 0, 1, 0]  # 1: Positive, 0: Negative

# 2. Tokenize text using DistilBERT Fast Tokenizer
tokenizer = DistilBertTokenizerFast.from_pretrained("distilbert-base-uncased")
train_encodings = tokenizer(
    train_texts, truncation=True, padding=True, max_length=128
)

train_dataset = TextClassificationDataset(train_encodings, train_labels)
print(
    "Tokenized batch shape (input_ids):",
    len(train_encodings["input_ids"]),
    "samples processed.",
)
```

**Executed Output:**
```text
Tokenized batch shape (input_ids): 4 samples processed.
```

## Model Initialization and Evaluation Metric Helper

`compute_metrics(eval_pred)` computes mean accuracy from logits and labels (and serves as the hook for precision, recall, and confusion matrices on full held-out test sets). Loading `DistilBertForSequenceClassification.from_pretrained("distilbert-base-uncased", num_labels=2)` preserves the pre-trained $6$-layer encoder while randomly initializing `pre_classifier` and `classifier` head weights, triggering the expected newly-initialized-weights notice.

```python
# Model Setup & Evaluation Metric

def compute_metrics(eval_pred):
    logits, labels = eval_pred
    predictions = np.argmax(logits, axis=-1)
    acc = np.mean(predictions == labels)
    return {"accuracy": acc}


# Load pretrained DistilBERT with a sequence classification head
model_name = "distilbert-base-uncased"
num_labels = 2

model = DistilBertForSequenceClassification.from_pretrained(
    model_name, num_labels=num_labels
).to(device)

print(f"Loaded {model_name} sequence classification architecture.")
```

**Executed Output:**
```text
Some weights of DistilBertForSequenceClassification were not initialized from the model checkpoint at distilbert-base-uncased and are newly initialized: ['classifier.bias', 'classifier.weight', 'pre_classifier.bias', 'pre_classifier.weight']
You should probably TRAIN this model on a down-stream task to be able to use it for predictions and inference.
Loaded distilbert-base-uncased sequence classification architecture.
```

## Fine-Tuning Loop, Hyperparameters, and Executed Loss Trajectory

| Configuration Parameter | Value | Purpose |
| :--- | :--- | :--- |
| **Pre-Trained Checkpoint** | `distilbert-base-uncased` | Distilled $6$-layer encoder backbone (lowercase WordPiece) |
| **Task Head** | `DistilBertForSequenceClassification` (`num_labels = 2`) | Binary sentiment classification head (`pre_classifier` + `classifier`) |
| **Max Sequence Length** | $128$ | Caps tokenized sequence length via truncation/padding |
| **Batch Size / Shuffling** | $2$ / `shuffle=True` | Yields $2$ mini-batches per epoch across $4$ training samples |
| **Optimizer** | `AdamW` ($\eta = 5 \times 10^{-5}$, weight decay $\lambda = 0.01$) | Standard Transformer fine-tuning optimizer with decoupled weight decay |
| **Epochs & Total Steps** | $3$ epochs ($6$ total optimizer steps) | Short fine-tuning run for demonstration |
| **LR Scheduler** | `get_linear_schedule_with_warmup` | `num_warmup_steps = 5`, `num_training_steps = 6` |
| **Gradient Clipping** | `max_norm = 1.0` | Prevents exploding gradients during Transformer updates |

Key optimization idioms:
1. **`AdamW`:** Decouples weight decay ($\lambda = 0.01$) from adaptive gradient moments; the small learning rate ($\eta = 5 \times 10^{-5}$) adapts pre-trained weights without catastrophic forgetting.
2. **Linear Warmup (`get_linear_schedule_with_warmup`):** Ramps the learning rate from $0$ to $\eta$ over `num_warmup_steps = 5` so noisy initial gradients from the random head do not destabilize pre-trained encoder layers, then decays linearly to $0$.
3. **Automatic Cross-Entropy (`outputs.loss`):** Passing `labels=labels` computes cross-entropy internally alongside `outputs.logits`.
4. **Gradient Clipping (`clip_grad_norm_`):** Caps total gradient $\ell_2$ norm at `max_norm=1.0` before `optimizer.step()` and `scheduler.step()`.

```python
from torch.optim import AdamW
from torch.utils.data import DataLoader
from transformers import get_linear_schedule_with_warmup

# 1. DataLoader Setup
train_loader = DataLoader(train_dataset, batch_size=2, shuffle=True)

# 2. Native PyTorch AdamW Optimizer
optimizer = AdamW(model.parameters(), lr=5e-5, weight_decay=0.01)

epochs = 3
total_steps = len(train_loader) * epochs
scheduler = get_linear_schedule_with_warmup(
    optimizer,
    num_warmup_steps=5,
    num_training_steps=total_steps,
)

# 3. Training Loop Execution
model.train()
print("\nExecuting Training Loop:")

for epoch in range(epochs):
    total_loss = 0.0
    for batch_idx, batch in enumerate(train_loader):
        input_ids = batch["input_ids"].to(device)
        attention_mask = batch["attention_mask"].to(device)
        labels = batch["labels"].to(device)

        optimizer.zero_grad()

        # DistilBERT computes cross-entropy loss automatically when labels are passed
        outputs = model(
            input_ids=input_ids,
            attention_mask=attention_mask,
            labels=labels,
        )

        loss = outputs.loss
        loss.backward()

        torch.nn.utils.clip_grad_norm_(model.parameters(), max_norm=1.0)
        optimizer.step()
        scheduler.step()

        total_loss += loss.item()
        print(
            f"Epoch [{epoch + 1}/{epochs}] | "
            f"Batch [{batch_idx + 1}/{len(train_loader)}] | "
            f"Loss: {loss.item():.4f}"
        )

    avg_loss = total_loss / len(train_loader)
    print(f"--- Epoch {epoch + 1} Average Loss: {avg_loss:.4f} ---\n")

print("Fine-tuning finished successfully!")
```

**Executed Training Metrics:**

| Epoch | Batch 1 Loss | Batch 2 Loss | Epoch Average Loss |
| :---: | :---: | :---: | :---: |
| **1 / 3** | $0.7121$ | $0.7004$ | $0.7063$ |
| **2 / 3** | $0.6611$ | $0.6650$ | $0.6631$ |
| **3 / 3** | $0.7139$ | $0.6495$ | $0.6817$ |

Epoch $1$ averages $0.7063$, near the binary random-chance cross-entropy baseline $-\ln(0.5) = \ln 2 \approx 0.693$. Average loss decreases to $0.6631$ in Epoch $2$ before rebounding to $0.6817$ in Epoch $3$—indicating that **stopping at Epoch 2** avoids compute waste or weight degradation (with noisy per-step behavior expected given $4$ samples and $5$ warmup steps out of $6$ total steps).

![[dl_w06_distilbert_finetuning_results.webp]]

## Inference Verification and Practical Takeaways

In `predict_sentiment`, `model.eval()` disables stochastic training layers (e.g., dropout), `with torch.no_grad():` disables autograd tracking, `tokenizer(..., return_tensors="pt")` produces PyTorch tensors, `torch.softmax(logits, dim=-1)` converts logits to class probabilities, and `torch.argmax(..., dim=-1).item()` extracts the predicted class index.

```python
# Inference & Classification Verification

def predict_sentiment(text, model, tokenizer):
    model.eval()
    inputs = tokenizer(
        text, return_tensors="pt", truncation=True, padding=True
    ).to(device)

    with torch.no_grad():
        logits = model(**inputs).logits
        probabilities = torch.softmax(logits, dim=-1)
        pred_label = torch.argmax(probabilities, dim=-1).item()

    confidence = probabilities[0][pred_label].item() * 100
    label_map = {0: "Negative", 1: "Positive"}
    return label_map[pred_label], confidence


# Test sample inference
test_sample = "The performance was surprisingly brilliant and engaging!"
label, conf = predict_sentiment(test_sample, model, tokenizer)
print(f"\nTest Sentence: '{test_sample}'")
print(f"Predicted Class: {label} ({conf:.2f}% confidence)")
```

**Executed Output:**
```text
Test Sentence: 'The performance was surprisingly brilliant and engaging!'
Predicted Class: Positive (50.46% confidence)
```

The model classifies the unseen sentence as **Positive** with **$50.46\%$ confidence**—a modest margin above $50\%$ because the newly initialized head received only $6$ gradient steps over $4$ samples.

### Key Takeaways from the Lab

1. **Knowledge Distillation Pays Off:** DistilBERT retains $97\%$ of BERT's comprehension with $40\%$ fewer parameters and $60\%$ faster execution.
2. **Input Tensor Contract:** Transformer encoders require synchronized `input_ids` and `attention_mask` tensors from the matched tokenizer.
3. **Transfer Learning Ergonomics:** Setting `num_labels` in `DistilBertForSequenceClassification.from_pretrained(...)` swaps only the classification head, while Hugging Face's `Trainer` automates production boilerplate.
4. **Rigorous Evaluation Beyond Single-Sentence Tests:** Production validation requires a held-out test set evaluated via accuracy, precision, recall, and confusion matrices inside `compute_metrics`.

### Suggested Practice Extensions

1. **Domain Data Substitution:** Replace the $4$ dummy reviews with a larger domain-specific labeled dataset split into train/test sets and track convergence and probability calibration.
2. **Rich Classification Metrics:** Extend `compute_metrics(eval_pred)` to return precision, recall, and a confusion matrix alongside accuracy.
3. **Model Checkpoint Comparison:** Benchmark `bert-base-uncased` or alternative checkpoints against `distilbert-base-uncased` on training speed, memory footprint, and accuracy.

Week 6 showed how self-attention unifies comprehension, autoregressive generation, and transfer learning across 1D token sequences. **Week 7 — Vision Transformers (ViTs)** extends this identical Transformer backbone to 2D spatial grids by tokenizing images into fixed-size patches and evaluating ViTs against Convolutional Neural Networks.

---

# Skeleton Index

## 6.1 Transformer Variants and Encoder-Only Models

### The Classic Transformer Foundation
- Identify and explain the three core architectural innovations introduced by the original Transformer (*Attention Is All You Need*, 2017) and explain why they displaced sequential RNNs.
- State the shared structural building blocks common to all modern Transformer design variants and explain the role of the position-wise feed-forward network.

### Three Primary Transformer Design Variants

**Encoder-Only Models**
- Define an Encoder-Only Transformer and describe its attention pattern.
- List the downstream tasks for which encoder-only models excel (including explaining Named Entity Recognition, dense embeddings, and semantic similarity search) and name a representative model.
- Explain why encoder-only architectures are unsuitable for open-ended text generation.

**Decoder-Only Models**
- Define a Decoder-Only Transformer, describe its core masking constraint, and explain how autoregressive generation operates step by step.
- List the primary downstream applications of decoder-only models and name representative model families.

**Encoder-Decoder Models**
- Define an Encoder-Decoder Transformer and trace how data flows from the source sequence through the encoder, cross-attention link, and decoder.
- Identify the downstream tasks where encoder-decoder models serve as the gold standard (including explaining abstractive summarization) and name representative models.

**Architectural Comparison and Selection Criteria**
- Compare Encoder-Only, Decoder-Only, and Encoder-Decoder architectures across attention mechanism, generation capability, target tasks, and representative models.
- State the engineering criteria for selecting the appropriate Transformer variant for a given NLP task and resource budget.

### BERT and Deep Bidirectional Understanding

**The Context Bottleneck of Unidirectional Models**
- Explain the fundamental limitation of unidirectional (left-to-right or right-to-left) language models when processing polysemous words.
- **Example (Word-Sense Disambiguation of "Bank"):** Consider the polysemous word `"bank"` appearing in two different contexts: (1) a sentence referring to a river bank, and (2) a sentence referring to a deposit bank. Explain why a strictly left-to-right unidirectional model struggles to disambiguate `"bank"`, and how BERT's encoder-only architecture resolves the ambiguity.

**Pre-Training Objective 1: Masked Language Modeling (MLM)**
- Explain why naive bidirectional next-word prediction causes information leakage during training.
- Define Masked Language Modeling (MLM), including the self-supervised cloze setup, masking proportion, masking mechanism, and how the encoder predicts hidden tokens.
- Contrast BERT's `[MASK]` input token masking with a decoder's causal attention mask.

**Pre-Training Objective 2: Next Sentence Prediction (NSP)**
- Motivate why MLM alone is insufficient for document-level tasks such as question answering and textual inference.
- Define Next Sentence Prediction (NSP), including how training sentence pairs are constructed and labeled, and what downstream capabilities it supports.

**BERT's Two-Phase Operational Workflow**
- Describe BERT's two-phase operational workflow (pre-training corpus scale and cost vs. downstream fine-tuning with a task-specific output head).

## 6.2 Decoder-Only Models and Large Language Models (LLMs)

### The Architectural Shift to Decoder-Only Models
- Explain why modern frontier LLMs dropped the encoder stack and cross-attention layers in favor of a uniform decoder-only stack.

### Autoregressive Generation and Causal Masking

**Autoregressive Next-Token Prediction Loop**
- Explain how decoder-only models reframe diverse tasks as text-completion problems.
- Trace all four stages of the autoregressive generation loop (including distinguishing logits from probabilities) and state how generation terminates.

**Mathematical Formulation of Causal Masking**
- Contrast parallel decoder training with sequential token-by-token inference, and explain why parallel training requires a temporal boundary.
- Define the causal mask matrix $M$ mathematically, show how it combines with the raw attention score matrix $S$ before softmax, unpack every index and term in the equation, and prove its effect on future token weights.

**End-to-End Data Flow in a GPT-Style Decoder**
- Trace the complete five-stage data pipeline inside a modern GPT-style decoder-only model from raw text input to sampled output token.

### Foundations of Large Language Models

**Next-Token Prediction at Scale**
- Explain how repeated next-token prediction over massive unlabeled corpora induces syntax, semantics, factual knowledge, and reasoning.
- **Example (Next-Token Prediction Distribution):** Suppose a pre-trained decoder-only LLM receives the partial input context `"the cat sat on the"`. Describe how the model produces its next-token prediction and how candidate vocabulary words are ranked.

**Neural Scaling Laws and Compute-Optimal Training (Chinchilla)**
- State the power-law relationship linking test loss to parameter count $N$, data volume $D$, and compute budget $C$, and describe its appearance on a log-log plot.
- State the Transformer training compute approximation formula relating $C$, $N$, and $D$, explain the meaning of each symbol and the origin of its constant factor, and explain how AI labs use it to forecast large-scale training runs.
- State the core finding of DeepMind's Chinchilla study regarding compute-optimal scaling between model size and training data volume.

**Emergent Abilities and the Measurement Debate**
- Define emergent abilities in Large Language Models and give concrete examples (including defining In-Context Learning).
- Summarize the open scientific debate regarding whether emergent abilities reflect true phase transitions or evaluation metric artifacts.

**Beyond Raw Scale: Data Quality, Alignment, and Inference Efficiency**
- Analyze the role of data curation quality relative to raw model parameter count.
- Explain why a raw pre-trained base model is not yet a helpful assistant, and explain the alignment stages (SFT and RLHF) used to transform it.
- Explain the industry shift toward inference efficiency and define latency in model deployment.

## 6.3 Advanced Transformer Techniques and Tokenisation

### Hardware Bottlenecks in Standard Self-Attention
- State the time and memory scaling complexity of standard self-attention with respect to sequence length $T$ and analyze its impact on long context windows.
- Distinguish between compute-bound and memory-bandwidth-bound GPU execution, and state the empirical breakdown of arithmetic operations versus memory-traffic runtime observed when profiling standard Transformer attention.

### Hardware-Aware and Architectural Efficiency Innovations

**FlashAttention: Tiling and Recomputation**
- Contrast GPU High Bandwidth Memory (HBM) and on-chip SRAM, and explain why standard attention wastes time moving intermediate matrices between them.
- Explain how FlashAttention computes exact attention using Tiling and backward-pass Recomputation, and state the compute-versus-I/O trade-off it exploits.

**Sparse Attention: DSA and NSA**
- Explain the motivation behind Sparse Attention and how it addresses quadratic sequence scaling.
- Compare Data-Dependent Sparse Attention (DSA) and Neural Sparse Attention (NSA).

**Structural Interventions Beyond Attention**
- Explain the mechanism and target bottleneck of Mixture of Experts (MoE), including the role of the router and conditional computation.
- Distinguish the prefill and decode phases of LLM inference, explain what the KV cache stores and why it becomes a bottleneck, and explain how Latent KV Compression / Multi-Head Latent Attention (MLA) addresses it.
- Explain how Hybrid Stacks combine self-attention with linear-time sequence layers such as State Space Models (SSMs).
- Compare FlashAttention, Sparse Attention, MoE, MLA, and Hybrid Stacks by bottleneck targeted and core mechanism, and state the overarching principle of hardware-software co-design.

### Tokenization and Vocabulary Construction

**The Vocabulary Crisis: Word-Level vs. Character-Level vs. Subword**
- Compare word-level, character-level, and subword tokenization in terms of vocabulary size $|V|$, out-of-vocabulary (OOV) handling, sequence length $T$, and morphological/semantic preservation.

**Byte Pair Encoding (BPE)**
- State the bottom-up iterative algorithm used by Byte Pair Encoding (BPE) to construct a vocabulary and identify the model family that popularized it.
- **Example (Morphological Decomposition via BPE):** Show how a BPE tokenizer handles a relatively rare derived word like `"unhappiness"` while keeping sequence length short and avoiding an out-of-vocabulary failure.

**WordPiece**
- Contrast WordPiece's PMI-based likelihood merge criterion against BPE's raw frequency-based merging, explain its subword continuation notation, and identify the model family that uses it.
- **Example (WordPiece Continuation Prefix):** Illustrate how WordPiece tokenizes the inflected word `"playing"` using its continuation marker convention.

**SentencePiece**
- Explain why whitespace-dependent tokenizers like BPE and WordPiece struggle on languages such as Chinese, Japanese, and Thai.
- Explain how SentencePiece processes raw text and whitespace, state its reversibility property and internal optimization engines (BPE vs. Unigram), and name multilingual models that adopt it.

**Vocabulary Engineering Trade-Offs and Comparison**
- Compare BPE, WordPiece, and SentencePiece across merge criterion, whitespace handling, key strength, and representative models.
- Analyze the engineering trade-off between vocabulary size $|V|$, effective sequence length $T$, and GPU parameter/memory consumption.

## 6.4 Inference and Decoding Strategies

### The Decoding Search Space Problem
- State the formal joint-probability optimization objective of text decoding given prompt $x$, unpack every symbol, and explain why exact global search over output sequences of length $L$ is intractable.
- Name and contrast the two broad categories of approximate decoding strategies.

### Deterministic Decoding Methods

**Greedy Search**
- Define Greedy Search mathematically and analyze its speed and primary failure modes (including myopia).

**Beam Search**
- Explain how Beam Search operates with beam width $k$, how it improves upon Greedy Search, and what common text-generation flaw (text degeneration) both deterministic methods share.

### Stochastic Sampling Methods

**Temperature Scaling**
- Write the temperature-scaled softmax equation, unpack every variable, and analyze how varying temperature $T$ (including extreme limits) reshapes the output probability distribution and introduces long-tail risk.

**Top-k Filtering**
- Explain the Top-$k$ filtering and renormalization procedure, and analyze how a fixed pool size $k$ behaves under sharp (high-confidence) versus flat (low-confidence) probability distributions.

**Nucleus Sampling (Top-p)**
- Define Nucleus Sampling (Top-$p$) mathematically and explain how its candidate pool $V^{(p)}$ dynamically adapts across sharp versus flat probability distributions.

### Aligning Decoding Parameters to Downstream Tasks
- Compare Greedy Search, Beam Search, Temperature Scaling, Top-$k$, and Nucleus Sampling across mechanism, strengths, and limitations.
- Map deterministic versus stochastic decoding strategies to appropriate downstream task families and describe how decoding hyperparameters are tuned in practice.

## 6.5 Transfer Learning with Transformers

### Overcoming Historical NLP Bottlenecks
- Explain the two historical limitations—static word embeddings (e.g., Word2Vec) and the sequential RNN bottleneck—that prevented scalable transfer learning before Transformers.

### Multi-Head Self-Attention: The Engine of Contextual Transfer
- Trace the four-stage data flow inside a single Transformer attention layer, including the role of the residual Add & Norm connection.
- Write the Scaled Dot-Product Attention formula, unpack the roles of $Q$, $K$, $V$, and the scaling factor $\sqrt{d_k}$, and explain what running multiple attention heads in parallel accomplishes.

### The NLP ImageNet Moment: Pre-Train Once, Fine-Tune Anywhere
- Describe the two-phase "NLP ImageNet Moment" workflow (Pre-Training followed by Fine-Tuning), compare it to computer vision transfer learning, and name representative foundation models and downstream tasks.
- Distinguish head-only versus full-model fine-tuning and explain how fine-tuning on specialized data preserves a model's foundational language capabilities.

### Evaluating Fine-Tuned Models and Choosing an Enterprise Strategy

**Verifying Transfer Learning Performance**
- Describe the two complementary approaches (direct probing and task-specific quantitative metrics including precision, recall, and confusion matrices) for verifying that a fine-tuned model learned new domain knowledge.

**Pre-Training from Scratch vs. Fine-Tuning vs. RAG**
- Explain why static pre-trained models suffer from outdated knowledge and hallucinations on evolving policies (e.g., new RBI financial regulations), and trace how Retrieval-Augmented Generation (RAG) mitigates this at runtime.
- Compare Pre-Training from Scratch, Fine-Tuning, and RAG across core mechanism, data/compute cost, handling of evolving knowledge, and enterprise suitability (e.g., banking or healthcare chatbots).

## 6.6 Experiential Learning: Fine-Tuning DistilBERT for Sentiment Classification

### Problem Framing and Motivation: Why DistilBERT?
- Explain how DistilBERT is derived via teacher–student knowledge distillation (contrasting soft-probability matching with other compression strategies) and state its empirical trade-offs relative to full BERT-Base in comprehension retention, parameter count, and speed.
- Contrast Hugging Face's high-level `Trainer` API with an explicit PyTorch training loop in terms of abstraction and visibility.

### Environment Setup and Dependencies
- List the core libraries, Hugging Face components, reproducibility setup, and device selection step used to initialize the fine-tuning environment.

### Dataset Preparation and Subword Tokenization
- Describe the role of `TextClassificationDataset`, `input_ids`, `attention_mask`, and `DistilBertTokenizerFast` (including `padding`, `truncation`, `max_length`, and `uncased` WordPiece tokenization) in preparing ragged text batches for PyTorch fine-tuning.
- Contrast all three distinct uses of the term "mask" across Week 6: BERT's MLM `[MASK]` token, GPT's causal attention mask, and Hugging Face's padding `attention_mask`.

### Model Initialization and Evaluation Metric Helper
- Explain what happens to the model weights when loading `DistilBertForSequenceClassification.from_pretrained(...)` with a custom `num_labels`, and interpret the newly initialized layer warning.
- Describe how `compute_metrics` evaluates predictions from raw logits and how to extend it for robust held-out test-set evaluation.

### Fine-Tuning Loop, Hyperparameters, and Executed Loss Trajectory
- Explain the purpose of each core training component and hyperparameter used in the lab: `DataLoader` batching, `AdamW` decoupled weight decay and small fine-tuning learning rate, linear learning-rate warmup scheduling, automatic cross-entropy loss via `labels`, and gradient norm clipping.
- **Lab Diagnostic Task:** Given a $3$-epoch DistilBERT fine-tuning run on a $4$-sample binary sentiment dataset where average epoch loss starts near the random binary cross-entropy baseline in Epoch $1$, drops in Epoch $2$, and rises again in Epoch $3$, diagnose what this trajectory indicates and what stopping action should be taken.

### Inference Verification and Practical Takeaways
- Trace the steps inside `predict_sentiment(text, model, tokenizer)`—including `model.eval()`, `torch.no_grad()`, tensor tokenization, `outputs.logits`, softmax, and `argmax`—from raw string to predicted class label and confidence percentage.
- **Lab Inference Analysis:** Explain why fine-tuning a newly initialized classification head on only $4$ labeled samples classifies `"The performance was surprisingly brilliant and engaging!"` as Positive yet yields a modest confidence score.

**Key Takeaways from the Lab**
- Summarize the four core engineering takeaways regarding distillation efficiency, required Transformer input tensors, transfer learning API ergonomics, and rigorous test-set evaluation.

**Suggested Practice Extensions**
- State the three practical extensions recommended for strengthening and benchmarking the sentiment classification pipeline.
