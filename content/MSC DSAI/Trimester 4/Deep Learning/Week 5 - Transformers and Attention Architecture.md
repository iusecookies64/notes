Week 4 demonstrated that adding Bahdanau attention to a Seq2Seq network eliminates the fixed-length compression bottleneck by letting the decoder query all encoder hidden states. However, the underlying recurrent cells still execute sequentially token by token ($h_t$ waiting on $h_{t-1}$), idling GPU dense matrix-multiplication (GEMM) parallelism and retaining multi-step gradient chains.

Week 5 eliminates recurrence entirely following Vaswani et al. (*"Attention Is All You Need"*, 2017): formalizing Query–Key–Value **scaled dot-product self-attention** (`5.1`), extending it to **Multi-Head Attention** and **Positional Encoding** (`5.2`), assembling residual-stabilized **Encoder** and **Decoder** blocks (`5.3`), wiring the complete **Encoder–Decoder Transformer** (`5.4`), and implementing and verifying the attention engine from scratch in PyTorch (`5.5`).

# 5.1 Introduction to Transformers and Self-Attention

## Limitations of Recurrent Neural Networks and the Crisis of Scale

Prior to 2017, sequence modeling relied on vanilla RNNs, LSTMs (for complex long-horizon dependencies), and GRUs (for leaner compute). Stepping linearly along $t = 1, \dots, T$ imposes two structural liabilities:

1. **Long-Range Signal Degradation:** Information from an early token must pass through every intermediate hidden state $h_1 \to \dots \to h_T$, degrading signal fidelity across hundreds of steps even with gating.
2. **Vanishing Gradients Through Time:** Backpropagation Through Time (BPTT) multiplies recurrent Jacobians and activation derivatives across $T$ steps, attenuating error signals between distant tokens.

At web-corpus scale, this serial dependency creates the **Crisis of Scale**: GPUs and TPUs are optimized for parallel GEMM operations (Week 1), yet sequential dependence ($h_t$ requires $h_{t-1}$) prevents parallelization across sequence positions, leaving hardware underutilized.

## The Transformer Paradigm Shift: Replacing Recurrence with Global Self-Attention

Vaswani et al. (2017) replaced step-by-step recurrence with **global self-attention** (*intra-attention*), allowing every token in a sequence to interact directly with every other token in a single batched matrix multiplication. Unlike Week 4's cross-sequence RNN attention (decoder querying recurrent encoder states), **self-attention** operates within a single sequence without a recurrent backbone, reducing maximum path length between any two tokens from $O(n)$ (in sequence length $n$) to **$O(1)$** and enabling full token-level GPU/TPU parallelism.

> [!warning] The Quadratic Cost Trade-Off
> Comparing all $n$ tokens pairwise with $d$-dimensional representations requires an $n \times n$ attention matrix, yielding **$O(n^2 d)$** time/memory complexity for self-attention versus **$O(n d^2)$** for a recurrent layer. When $n < d$ (standard sentences), self-attention is both parallelizable and cheaper than recurrence; when $n \gg d$ (very long documents), the $O(n^2)$ scaling becomes the primary bottleneck (addressed in Week 6).

Three architectural pillars turn self-attention into a scalable deep backbone:
- **Multi-Head Attention:** Runs $h$ parallel attention subspaces to capture syntax, coreference, and long-range semantics simultaneously.
- **Positional Encoding:** Adds deterministic sinusoidal vectors to token embeddings to inject sequence order without recurrence.
- **Residual Scalability:** Wraps attention and position-wise feed-forward sublayers in residual **Add & Norm** blocks (extending Week 3's ResNet principle).

Originating in machine translation, this repeating `[Attention -> Add & Norm -> FFN -> Add & Norm]` block became the universal architecture across modalities:

| Model / System | Year / Lineage | Architectural Role & Breakthrough |
| :--- | :--- | :--- |
| **BERT** | 2018 (Encoder-only) | Bidirectional encoder that set state-of-the-art marks across $11$ NLP benchmarks and established the **pre-train then fine-tune** workflow. |
| **GPT-2 / GPT-3** | Post-2018 (Decoder-only) | Scaled Transformer decoders demonstrating emergent few-shot learning; *GPT* stands for *Generative Pre-trained Transformer*, meaning modern GPT systems are themselves Transformer models. |
| **T5** | Encoder–Decoder | Unified text-to-text Transformer powering translation, summarization, and question answering. |
| **Vision Transformer (ViT)** | 2020 (Vision) | Applied self-attention directly to flattened image patches, challenging long-standing CNN dominance in computer vision. |
| **AlphaFold 2** | 2021 (Structural Biology) | Leveraged Transformer attention mechanics to solve the $50$-year-old protein folding problem. |
| **Codex & Multimodal Models** | Modern Frontier | Extended the exact same attention backbone to code generation (Codex) and unified multimodal processing across text, images, audio, video, and code. |

## The Self-Attention Mechanism: Query, Key, and Value

Self-attention resolves contextual ambiguity (e.g., *"bank"* in *"deposited cash at the bank"* vs. *"grassy bank of the river"*, or pronoun coreference in *"The cat sat on the mat because it was tired"*) by scoring pairwise token relevance dynamically.

Raw text is segmented into **tokens** (words, subwords, or punctuation) and mapped via a learned embedding lookup table (extending Word2Vec-style distributed representations) to vectors of width $d_{\text{model}}$. Stacking $n$ token embeddings row-wise forms the input matrix $X \in \mathbb{R}^{n \times d_{\text{model}}}$.

Because what a token seeks (*Query*), what it advertises (*Key*), and what semantic content it supplies (*Value*) differ functionally, $X$ is projected through three separate trainable weight matrices—$W_Q, W_K \in \mathbb{R}^{d_{\text{model}} \times d_k}$ and $W_V \in \mathbb{R}^{d_{\text{model}} \times d_v}$ (typically $d_k = d_v$):
$$
Q = X W_Q, \qquad K = X W_K, \qquad V = X W_V
$$
- **Query Matrix ($Q \in \mathbb{R}^{n \times d_k}$):** Row $i$ ($q_i$) encodes what context token $i$ seeks.
- **Key Matrix ($K \in \mathbb{R}^{n \times d_k}$):** Row $j$ ($k_j$) encodes the syntactic/semantic attributes token $j$ advertises.
- **Value Matrix ($V \in \mathbb{R}^{n \times d_v}$):** Row $j$ ($v_j$) holds the content vector retrieved when token $j$ is attended to.

> [!note] Watch for Overloaded Terms: "Self-Attention" and "Value"
> - **Self-Attention vs. Cross-Attention vs. RNN Attention:** In Week 4, attention paired a decoder query with encoder states. In **self-attention**, $Q, K, V$ all derive from the same sequence $X$. Section `5.3` introduces **masked (causal) self-attention** (blocking future tokens within $X$) and **cross-attention** ($Q$ from decoder; $K, V$ from encoder).
> - **Value ($V$):** Here $V = X W_V$ is a retrieved feature matrix—distinct from a scalar quantity or the reinforcement-learning *value function* $V(s)$.

## Scaled Dot-Product Attention

> [!abstract] Definition: Scaled Dot-Product Attention
> Given Query matrix $Q \in \mathbb{R}^{n \times d_k}$, Key matrix $K \in \mathbb{R}^{n \times d_k}$, and Value matrix $V \in \mathbb{R}^{n \times d_v}$, scaled dot-product attention computes:
> $$
> \text{Attention}(Q, K, V) = \text{softmax}\!\left(\frac{Q K^\top}{\sqrt{d_k}}\right) V
> $$

The computation executes four steps:

1. **Pairwise Similarity Scoring ($Q K^\top \in \mathbb{R}^{n \times n}$):** Computes unnormalized attention logits between every query–key pair:
   $$
   (Q K^\top)_{i,j} = q_i \cdot k_j = \sum_{r=1}^{d_k} q_{i,r}\, k_{j,r}
   $$
2. **Dimensional Scaling ($\div \sqrt{d_k}$):** If coordinates of $q_i$ and $k_j$ are independent zero-mean, unit-variance random variables, each product term has mean $0$ and variance $1$, so summing $d_k$ terms yields:
   $$
   \text{Var}(q_i \cdot k_j) = d_k \implies \text{SD}(q_i \cdot k_j) = \sqrt{d_k}
   $$
   At $d_k = 4$, dot products fluctuate around $\pm 2$; at $d_k = 512$, standard deviation reaches $\sqrt{512} \approx 22.6$. Large logits saturate Softmax into near one-hot distributions—for instance, $\text{softmax}([25,\, 0,\, -15]) \approx [1.0000,\; 1.4 \times 10^{-11},\; 4.2 \times 10^{-18}]$—where gradients $\propto p_j(1 - p_j)$ vanish. Dividing by $\sqrt{d_k}$ restores unit variance:
   $$
   \text{Var}\!\left(\frac{q_i \cdot k_j}{\sqrt{d_k}}\right) = \frac{d_k}{(\sqrt{d_k})^2} = 1
   $$

![[dl_w05_softmax_scaling_effect.webp]]

3. **Row-Wise Softmax Normalization ($\mathbb{R}^{n \times n}$):** Converts each row $i$ into attention weights $\alpha_{i,j} \in [0, 1]$ summing to $1$:
   $$
   \alpha_{i,j} = \frac{\exp\!\left(\frac{q_i \cdot k_j}{\sqrt{d_k}}\right)}{\sum_{m=1}^{n} \exp\!\left(\frac{q_i \cdot k_m}{\sqrt{d_k}}\right)}
   $$
4. **Value Aggregation ($\in \mathbb{R}^{n \times d_v}$):** Outputs a convex combination of Value vectors per token:
   $$
   \text{out}_i = \sum_{j=1}^{n} \alpha_{i,j}\, v_j
   $$
   (e.g., if $\alpha_{\text{it},\text{cat}} = 0.82$, $82\%$ of *"it"*'s output vector comes from $v_{\text{cat}}$).

> [!example] Example: Tracing Self-Attention on an Input Sequence
> Trace the complete forward data flow of single-head self-attention for the $5$-token input sequence: `"How"`, `"are"`, `"you"`, `"doing"`, `"?"`.

**Solution:**
1. **Embedding Lookup:** The $5$ tokens map to $d_{\text{model}}$-dimensional vectors stacked row-wise into $X \in \mathbb{R}^{5 \times d_{\text{model}}}$.
2. **Linear Projections:** Multiply $X$ by learned $W_Q, W_K, W_V$ to obtain $Q = X W_Q \in \mathbb{R}^{5 \times d_k}$, $K = X W_K \in \mathbb{R}^{5 \times d_k}$, and $V = X W_V \in \mathbb{R}^{5 \times d_v}$.
3. **Scaled Similarity Matrix:** Compute $Q K^\top / \sqrt{d_k} \in \mathbb{R}^{5 \times 5}$, where row $i$ records token $i$'s scaled alignment logits against all $5$ tokens (e.g., row $4$ for `"doing"` against `"How"`, `"are"`, `"you"`, `"doing"`, `"?"`).
4. **Softmax Attention Map:** Row-wise Softmax converts each row into a $5$-element probability distribution summing to $1$.
5. **Context-Rich Hidden States:** Multiplying the $5 \times 5$ weight matrix by $V \in \mathbb{R}^{5 \times d_v}$ yields $5$ contextualized output vectors in $\mathbb{R}^{5 \times d_v}$. $\blacksquare$

<video src="dl_w05_scaled_dot_product_attention.webm" autoplay loop muted playsinline></video>

Two extensions immediately follow from this primitive: running $h$ parallel attention subspaces (**Multi-Head Attention**, Section `5.2`) and adding a pre-softmax $-\infty$ upper-triangular mask ($e^{-\infty} = 0$) to block future tokens during autoregressive training (**Masked Self-Attention**, Section `5.3`).

---

# 5.2 Multi-Head Attention and Positional Encoding

Single-head scaled dot-product attention exhibits two limitations: (1) a single Softmax distribution struggles to attend to multiple distinct relationships simultaneously, and (2) pure self-attention is invariant to token ordering. **Multi-Head Attention** and **Positional Encoding** resolve both without reintroducing recurrence.

## Multi-Head Attention

### The Bottleneck of Single-Head Attention

In a sentence such as *"The cat sat on the warm mat because it was tired"*, contextualizing *"it"* requires simultaneously tracking subject–verb agreement (*"was"*), pronoun coreference (*"cat"*), and semantic state (*"tired"*). Because Softmax normalizes a single row to sum to $1$, exponential concentration onto one dominant dot product starves secondary relationships within a single attention map.

### Architecture and Mathematical Formulation

Multi-Head Attention resolves this by projecting into $h$ parallel lower-dimensional **subspaces**, each with independent learned $W_i^Q, W_i^K, W_i^V$ matrices.

> [!note] Watch for an Overloaded Term: "Head"
> In CNNs (Week 2), a **classification head** is the final prediction layer at the network output. In **Multi-Head Attention**, a **head** is one of $h$ parallel attention subspaces operating inside each Transformer layer.

For $d_{\text{model}} = 512$ and $h = 8$ heads (Vaswani et al., 2017), setting per-head dimensions to $d_k = d_v = d_{\text{model}} / h = 512 / 8 = 64$ keeps total FLOPs comparable to a single full-width head while allowing heads to specialize independently (e.g., local syntax, distant coreference, broad thematic similarity).

> [!abstract] Definition: Multi-Head Attention
> Given streams $Q, K, V$ (all equal to $X \in \mathbb{R}^{n \times d_{\text{model}}}$ in self-attention) and $h$ heads with projections $W_i^Q \in \mathbb{R}^{d_{\text{model}} \times d_k}$, $W_i^K \in \mathbb{R}^{d_{\text{model}} \times d_k}$, $W_i^V \in \mathbb{R}^{d_{\text{model}} \times d_v}$, each head $i \in \{1, \dots, h\}$ computes:
> $$
> \text{head}_i = \text{Attention}\!\left(Q W_i^Q,\, K W_i^K,\, V W_i^V\right)
> $$
> Head outputs are concatenated and projected via $W^O \in \mathbb{R}^{(h \cdot d_v) \times d_{\text{model}}}$:
> $$
> \text{MultiHead}(Q, K, V) = \text{Concat}(\text{head}_1, \text{head}_2, \dots, \text{head}_h)\, W^O
> $$

This executes four stages:
1. **Parallel Linear Projections:** Map inputs to per-head $(n \times d_k)$ Queries/Keys and $(n \times d_v)$ Values.
2. **Parallel Scaled Dot-Product Attention:** Compute all $h$ outputs $\text{head}_i \in \mathbb{R}^{n \times d_v}$ concurrently.
3. **Concatenation:** Stack head outputs horizontally into $\mathbb{R}^{n \times (h \cdot d_v)}$ ($= \mathbb{R}^{n \times d_{\text{model}}}$ when $d_v = d_{\text{model}} / h$).
4. **Output Projection ($W^O$):** Without $W^O$, each head's features remain isolated in disjoint column slices; $W^O$ linearly mixes information across all $h$ heads into a unified $d_{\text{model}}$-dimensional representation.

![[dl_w05_multi_head_attention_flow.webp]]

### Cross-Domain Applications of Multi-Head Attention

| Domain | Representative Models | How Multi-Head Attention Is Used |
| :--- | :--- | :--- |
| **Natural Language Processing** | BERT, GPT, T5 | Tracks long-range syntax, semantics, and document-level context for translation, summarization, question answering, and generation. |
| **Computer Vision** | Vision Transformers (ViT) | Applies multi-head self-attention directly to flattened image patches for classification and detection without relying on traditional convolutional layers. |
| **Structural Biology** | AlphaFold 2 | Models complex spatial interactions between amino acids to solve protein folding and accelerate downstream drug discovery. |
| **Multimodal AI** | CLIP, Flamingo | Uses cross-attention to bridge text and image tokens, enabling joint reasoning across heterogeneous modalities (text, image, audio, video). |

## Positional Encoding

### Order-Agnosticism and Symmetry Blindness

In $\text{softmax}(Q K^\top / \sqrt{d_k}) V$, pairwise scores $q_i \cdot k_j$ depend solely on token vectors, never sequence indices. Pure self-attention is therefore **permutation-equivariant**: shuffling *"The dog chased the cat"* into *"The cat chased the dog"* yields the exact same contextualized vectors per word, merely permuted—making pure attention order-blind (**symmetry blindness**, analogous to a bag of words).

> [!note] Depth and Multi-Head Count vs. Positional Information
> - Stacking more layers or adding heads **cannot** compensate for missing positional encoding, because every unencoded self-attention layer remains permutation-equivariant.
> - Injecting positional encodings into embeddings *before* the encoder/decoder stacks preserves order cleanly across arbitrary depth and head count.

### Sinusoidal Positional Encoding

To encode order without recurrence, a positional vector $\text{PE}_{\text{pos}} \in \mathbb{R}^{d_{\text{model}}}$ is **added element-wise** to token embeddings $X \in \mathbb{R}^{n \times d_{\text{model}}}$:
$$
X_{\text{pos\_aware}} = X + \text{PE}
$$
Addition is preferred over concatenation because concatenation increases embedding width beyond $d_{\text{model}}$ (enlarging all downstream projection matrices); high-dimensional addition lets semantic and positional subspaces coexist for learned $W^Q, W^K, W^V$ to disentangle.

Raw integer indices ($1, 2, \dots, N$) grow unboundedly and swamp embeddings, while length-normalized indices ($\text{pos} / N \in [0, 1]$) distort adjacent-token step sizes across varying sequence lengths. Vaswani et al. (2017) use bounded multi-frequency sinusoids:

> [!abstract] Definition: Sinusoidal Positional Encoding
> For position index $\text{pos} \in \{0, 1, 2, \dots\}$ and dimension pair index $i \in \{0, 1, \dots, d_{\text{model}}/2 - 1\}$:
> $$
> \begin{aligned}
> \text{PE}_{(\text{pos},\, 2i)} &= \sin\!\left(\frac{\text{pos}}{10000^{2i / d_{\text{model}}}}\right) \\
> \text{PE}_{(\text{pos},\, 2i+1)} &= \cos\!\left(\frac{\text{pos}}{10000^{2i / d_{\text{model}}}}\right)
> \end{aligned}
> $$

Wavelengths scale geometrically from $2\pi \approx 6.3$ tokens ($i = 0$, capturing fine local offsets) to $2\pi \cdot 10000 \approx 62{,}832$ tokens (high $i$, capturing macro position), producing a unique bounded signature in $[-1, 1]^{d_{\text{model}}}$. Furthermore, for each frequency $\omega_i = 1 / 10000^{2i / d_{\text{model}}}$, trigonometric angle-addition identities ensure that shifting $\text{pos} \to \text{pos} + k$ multiplies $[\sin(\omega_i\,\text{pos}),\, \cos(\omega_i\,\text{pos})]^\top$ by a fixed $2 \times 2$ rotation matrix depending **only on offset $k$**. This yields four advantages:

1. **Zero Extra Parameters:** Deterministic closed-form computation.
2. **Length Extrapolation:** Defined for arbitrary integer indices beyond training lengths.
3. **Smooth Bounded Range:** Values in $[-1, 1]$ preserve gradient stability.
4. **Linear Relative-Offset Structure:** Enables attention layers to learn relative-distance patterns ($\text{pos} + k$ as a fixed linear transformation of $\text{pos}$).

![[dl_w05_sinusoidal_positional_encoding.webp]]

### Fixed Sinusoidal vs. Learned Positional Embeddings

An alternative assigns a trainable lookup vector in $\mathbb{R}^{d_{\text{model}}}$ to each slot $0, \dots, L_{\max} - 1$:

| Comparison Dimension | Fixed Sinusoidal Encoding | Trainable / Learned Positional Embeddings |
| :--- | :--- | :--- |
| **Parameters** | Zero parameter overhead (deterministic formula). | Adds a learnable parameter vector for every supported position index. |
| **Sequence Length** | Unbounded; naturally extrapolates beyond training lengths. | Strictly capped at the maximum length seen during training (e.g., BERT's classic $512$-token limit). |
| **Positional Signal** | Mathematically principled; consistent relative-distance structure across the entire sequence. | Empirically adapted to training-set distributions, without built-in extrapolation structure. |
| **Where Used** | Original Transformer (Vaswani et al., 2017). | Early BERT and GPT models optimizing fixed-length benchmarks. |

### Modern Positional Encoding Innovations for Long Contexts

Absolute input-level encodings degrade across $100{,}000+$-token contexts, prompting relative position injection directly inside attention:

- **Relative Position Encoding (Shaw et al.):** Injects pairwise relative offset $i - j$ directly into key/value attention interactions.
- **Rotary Position Embedding (RoPE):** Rotates Query and Key vectors in complex space by position-proportional angles so $q_i \cdot k_j$ depends purely on relative angle $i - j$ (used in LLaMA / LLaMA 3, GPT-NeoX, Gemma, Mistral).
- **ALiBi (Attention with Linear Biases):** Subtracts head-specific linear distance penalties directly from raw $Q K^\top$ logits without modifying embeddings (used in BLOOM, MPT).
- **YaRN and xPos:** Apply frequency-interpolation and scaling on rotary encodings to extend context windows past $100{,}000$ tokens (e.g., long-context Mistral variants).

With Multi-Head Attention and Positional Encoding defined, stacking them deeply without gradient degradation or activation drift requires **Encoder** and **Decoder** residual blocks.

---

# 5.3 Transformer Encoder and Decoder Blocks

## The Transformer Encoder Block

### Objective and Block Anatomy

The **Transformer Encoder** maps input sequences to deeply contextualized representations by stacking $N$ identical blocks ($N = 6$ in Vaswani et al., 2017) atop position-encoded embeddings. Each block preserves width $d_{\text{model}}$ across two sublayers, each wrapped with **Add & Norm**:

1. **Multi-Head Self-Attention Sublayer** (cross-token context mixing).
2. **Position-Wise Feed-Forward Network (FFN) Sublayer** (per-token nonlinear transformation).

### Residual Skip Connections and Layer Normalization (Add & Norm)

A **residual skip connection** adds a sublayer's input directly to its output:
$$
\text{Output} = \text{Sublayer}(x) + x
$$
Differentiating adds an identity term ($+1$) to the sublayer Jacobian, creating an uninterrupted gradient highway (as in ResNet, Week 3) and framing each sublayer as an incremental refinement over $x$.

> [!note] Watch for an Overloaded Term: LayerNorm vs. BatchNorm
> **Batch Normalization** (Week 2) normalizes across the mini-batch per channel, which fails on variable-length padded sequences and small-batch LLM training. **Layer Normalization (LayerNorm)** normalizes independently **across the $d_{\text{model}}$ features of each individual token**, with zero cross-batch or cross-token dependence.

For a token vector $x \in \mathbb{R}^{d_{\text{model}}}$, compute per-token mean $\mu = \frac{1}{d_{\text{model}}} \sum_{j=1}^{d_{\text{model}}} x_j$ and standard deviation $\sigma = \sqrt{\frac{1}{d_{\text{model}}} \sum_{j=1}^{d_{\text{model}}} (x_j - \mu)^2 + \epsilon}$ ($\epsilon > 0$ for numerical stability):

> [!abstract] Definition: Layer Normalization
> $$
> \text{LayerNorm}(x) = \gamma \odot \frac{x - \mu}{\sigma} + \beta
> $$
> where $\gamma, \beta \in \mathbb{R}^{d_{\text{model}}}$ are learned element-wise scale and shift parameters preserving representational capacity after zero-mean, unit-variance standardization.

Normalizing before vs. after residual addition separates the original 2017 design from modern deep LLMs:

| Normalization Placement | Mathematical Form | Training Behavior & Usage |
| :--- | :--- | :--- |
| **Post-Layer Normalization (Post-LN)** | $\text{LayerNorm}\!\left(x + \text{Sublayer}(x)\right)$ | Used in the original 2017 Transformer. Normalizes *after* the residual addition, which works well for moderate depths but can leave gradients unstable in very deep stacks. |
| **Pre-Layer Normalization (Pre-LN)** | $x + \text{Sublayer}\!\left(\text{LayerNorm}(x)\right)$ | Standard in modern deep LLMs (e.g., GPT-3, LLaMA). Normalizes *before* entering the sublayer, preserving a clean residual highway and enabling stable training at depths of $96$ layers or more. |

In Pre-LN, the identity shortcut $x \mapsto x + \dots$ bypasses normalization layers completely, stabilizing deep gradient propagation.

### Position-Wise Feed-Forward Network (FFN)

While attention computes a weighted linear blend *across tokens*, the **Position-Wise FFN** applies a two-layer nonlinear map identically and independently to *each* token vector $x \in \mathbb{R}^{d_{\text{model}}}$:
$$
\text{FFN}(x) = \phi(x W_1 + b_1)\, W_2 + b_2
$$
Here $W_1 \in \mathbb{R}^{d_{\text{model}} \times d_{\text{ff}}}$ ($b_1 \in \mathbb{R}^{d_{\text{ff}}}$) expands width roughly fourfold to $d_{\text{ff}} \approx 4\, d_{\text{model}}$ (e.g., $512 \to 2048$), $\phi$ applies nonlinearity (ReLU, GELU, or gated SwiGLU), and $W_2 \in \mathbb{R}^{d_{\text{ff}} \times d_{\text{model}}}$ ($b_2 \in \mathbb{R}^{d_{\text{model}}}$) projects back to $d_{\text{model}}$.

### Dropout Regularization and Hierarchical Stacking

**Dropout** (default rate $p = 0.1$) is applied at three points:
1. After summing token embeddings and positional encodings.
2. On the output of each attention sublayer prior to residual addition.
3. On the output of each FFN sublayer prior to residual addition.

Stacking $N$ encoder blocks builds hierarchical abstraction (local syntax in early blocks $\to$ compositional semantics in deeper blocks), powering **BERT**, **ViT**, and protein models such as **ESM-2**.

## The Transformer Decoder Block

### Autoregressive Generation Pipeline

The **Transformer Decoder** performs **autoregressive generation**: emitting target tokens sequentially, feeding each predicted token back as input for the next step conditioned on (1) previously generated target tokens and (2) encoder memory (in encoder–decoder models), until emitting `<EOS>`.

> [!example] Example: Autoregressive Decoding Loop
> Trace how a Transformer decoder generates the French translation `"le chat dort"` step by step starting from a beginning-of-sequence start token `<START>`.

**Solution:**
1. **Step 1:** Conditioned on `["<START>"]` and encoder source memory (e.g., for `"the cat sleeps"`), the decoder predicts `"le"`.
2. **Step 2:** Append `"le"` $\to$ input `["<START>", "le"]`; the decoder predicts `"chat"`.
3. **Step 3:** Append `"chat"` $\to$ input `["<START>", "le", "chat"]`; the decoder predicts `"dort"`.
4. **Termination:** Append `"dort"` $\to$ `["<START>", "le", "chat", "dort"]`; decoding continues until `<EOS>` is emitted. $\blacksquare$

### Three Sublayers of the Decoder Block

Each Decoder block contains **three** sublayers, each wrapped with residual addition and LayerNorm:

1. **Multi-Head Masked Self-Attention (Base):** During training, the entire ground-truth target sequence is processed in parallel on GPUs. To prevent position $i$ from attending to future positions $j > i$, an upper-triangular **causal mask** sets future logits to $-\infty$ **before Softmax**. Setting future logits to $-\infty$ *before* Softmax is mathematically mandatory: for a $3$-token row of scaled logits $[2.0, 1.0, 5.0]$ where token $2$ is future, replacing $5.0$ with $-\infty$ yields $\text{softmax}([2.0, 1.0, -\infty]) = [0.73, 0.27, 0.00]$ (since $e^{-\infty} = 0$, valid prefix weights sum exactly to $1.0$); zeroing *after* Softmax leaves $[0.05, 0.02, 0.00]$, corrupting the denominator and violating normalization.

<video src="dl_w05_causal_masking_mechanism.webm" autoplay loop muted playsinline></video>

2. **Multi-Head Cross-Attention (Middle):** Bridges decoder and encoder: **Queries ($Q$)** originate from the decoder's masked self-attention output, while **Keys ($K$) and Values ($V$)** come from the final encoder stack output (generalizing Week 4's Seq2Seq attention).
3. **Position-Wise Feed-Forward Network (Top):** Two-layer per-token transformation ($d_{\text{model}} \to d_{\text{ff}} \to d_{\text{model}}$ with ReLU/SwiGLU); in deep decoder stacks, FFNs also act as key–value factual memory stores.

> [!note] Overloaded Term: "Masking" (Causal vs. Padding Masks)
> Both masks use the same pre-softmax $-\infty$ mechanism for distinct purposes:
> - **Causal (look-ahead) mask:** Blocks future positions ($j > i$) in decoder self-attention.
> - **Padding mask:** Blocks artificial `<PAD>` tokens in variable-length batches (used in encoders and decoders).

### Deep Decoder Stability (Pre-LN vs. Post-LN)

Like encoders, very deep decoders ($96+$ layers in GPT-3, LLaMA) rely on **Pre-LN** across all three sublayers to keep the residual identity gradient path unattenuated.

### Output Projection, Softmax, and Decoding Strategies

After $N$ decoder blocks, hidden vectors in $\mathbb{R}^{d_{\text{model}}}$ pass through:
1. **Linear Vocabulary Projection:** Maps $d_{\text{model}}$ to raw logits over vocabulary size ($30{,}000\text{--}50{,}000$ tokens).
2. **Softmax:** Normalizes logits into a next-token probability distribution.
3. **Decoding Strategy:**
   - **Greedy Decoding:** Picks $\arg\max$ at each step (deterministic, fast, prone to repetition).
   - **Temperature & Top-$k$ Sampling:** **Temperature ($T > 0$)** divides logits before Softmax ($T < 1$ sharpens, $T > 1$ flattens); **Top-$k$** restricts sampling to the $k$ highest-probability tokens.

---

# 5.4 Complete Transformer Architecture

## End-to-End Encoder–Decoder Assembly

The complete Transformer combines four composable mechanisms: (1) sinusoidal positional encoding, (2) multi-head attention, (3) residual skip connections + LayerNorm, and (4) position-wise FFNs. Vaswani et al. (2017) stack $N = 6$ **Encoder** blocks and $N = 6$ **Decoder** blocks:

- **Encoder Stack:** Embeds the source sequence, adds positional encodings, and passes it through $N$ blocks (`Multi-Head Self-Attention -> Add & Norm -> FFN -> Add & Norm`) to produce contextualized **encoder memory**.
- **Decoder Stack:** During training, target inputs are **shifted right** by one slot via parallel **teacher forcing** (e.g., to predict `["le", "chat", "dort", "<EOS>"]`, feed `["<START>", "le", "chat", "dort"]` simultaneously). Embeddings + positional encodings pass through $N$ blocks (`Masked Self-Attention -> Cross-Attention(K, V from Encoder) -> FFN`, each with Add & Norm), followed by linear vocabulary projection and Softmax.

![[dl_w05_transformer_encoder_decoder.webp]]

## Unified Q–K–V Attention Routing

All three attention layers share the exact same scaled dot-product module, differing only in $Q, K, V$ routing and masking:

| Attention Variant | Location in Architecture | Source of $Q$ | Source of $K$ & $V$ | Masking | Functional Role |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Bidirectional Self-Attention** | Encoder block | Encoder layer input | Same encoder layer input | Unmasked (padding mask only if needed) | Builds full global context across the entire source sequence. |
| **Masked Self-Attention** | Decoder block (sublayer 1) | Decoder target input | Same decoder target input | Causal upper-triangular mask ($-\infty$ pre-softmax) | Captures past target context while preventing future-token leakage. |
| **Cross-Attention** | Decoder block (sublayer 2) | Decoder hidden states | Final Encoder output (memory) | Unmasked over source tokens | Aligns target generation with relevant source-side information. |

## Training Objectives, Parallel Loss Computation, and Scaling Laws

Because causal masking ensures position $t$ depends strictly on target positions $\le t$ and encoder memory, a single forward pass computes all next-token distributions $\hat{p}_t$ in parallel. Averaging **Cross-Entropy Loss** ($-\log \hat{p}_t(y_t^*)$) over all target positions backpropagates gradients simultaneously through decoder, cross-attention, and encoder stacks. Combined with Pre-LN residual stability, this parallel optimization produces smooth **scaling laws** as data, parameters, and compute grow.

> [!note] Practical Industry Perspective: Transformers vs. Classical Machine Learning
> While the progression $\text{ML} \to \text{Deep Learning} \to \text{Transformers}$ underpins modern Generative and Agentic AI, classical ML remains preferred for narrow, domain-specific structured problems (such as bank fraud detection) where generic LLMs introduce unnecessary overhead or lack task-specific precision.

To verify these tensor transformations directly, we now implement scaled dot-product attention, single-head self-attention, multi-head attention, and causal masking from scratch in PyTorch.

---

# 5.5 Experiential Learning: Implementing Self-Attention and Multi-Head Attention from Scratch in PyTorch

## Problem Framing and Objectives

The Week 5 practical (`Module_5_EL_.ipynb`) verifies self-attention's three advantages—$O(1)$ long-range reach, batched GEMM parallelism, and explicit attention-weight interpretability—across six objectives:

1. Implement **scaled dot-product attention** ($\text{softmax}(Q K^\top / \sqrt{d_k}) V$) with optional masking.
2. Build **single-head self-attention** with learned $W_q, W_k, W_v, W_o$ projections.
3. Extend to **multi-head attention** (subspace splitting, parallel attention, concatenation, output projection).
4. Verify tensor shapes and row-wise Softmax normalization on dummy batches.
5. Demonstrate **causal (look-ahead) masking**.
6. Cross-check shapes and causal masking invariants against `torch.nn.MultiheadAttention`.

## Environment Setup

```python
import math
import torch
import torch.nn as nn
import torch.nn.functional as F

torch.manual_seed(0)
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
print("PyTorch:", torch.__version__, "| device:", device)
```

**Executed Output:**
```text
PyTorch: 2.11.0+cpu | device: cpu
```

## Scaled Dot-Product Attention Implementation

Using `Q.size(-1)` for $d_k$ and `K.transpose(-2, -1)` to transpose only the last two axes allows identical code to process 3D `(batch, seq, d_k)` and 4D `(batch, heads, seq, d_k)` tensors. Mask entries equal to `0` are filled with `-inf` prior to `torch.softmax(..., dim=-1)`, and `torch.allclose` verifies unit row sums within floating-point tolerance:

```python
def scaled_dot_product_attention(Q, K, V, mask=None):
    """
    Q, K, V: (batch, heads, seq_len, d_k)   [heads dim is optional]
    mask:    broadcastable to (..., seq_q, seq_k); positions with 0 are blocked.
    Returns: (output, attention_weights)
    """
    d_k = Q.size(-1)
    scores = torch.matmul(Q, K.transpose(-2, -1)) / math.sqrt(d_k)  # (..., seq_q, seq_k)

    if mask is not None:
        scores = scores.masked_fill(mask == 0, float("-inf"))

    attn = torch.softmax(scores, dim=-1)   # weights over keys
    output = torch.matmul(attn, V)         # weighted sum of values
    return output, attn

# Quick shape and normalization check
q = torch.randn(2, 5, 16)   # (batch, seq, d_k)
out, w = scaled_dot_product_attention(q, q, q)
print("output:", tuple(out.shape), "| attention weights:", tuple(w.shape))
print("weights sum to 1 per query row?", torch.allclose(w.sum(-1), torch.ones(2, 5)))
```

**Executed Output:**
```text
output: (2, 5, 16) | attention weights: (2, 5, 5)
weights sum to 1 per query row? True
```

## Single-Head Self-Attention Module

Wrapping `scaled_dot_product_attention` with `nn.Linear(embed_dim, embed_dim)` projections $W_q, W_k, W_v, W_o$ (operating along the trailing `embed_dim` axis) preserves `(batch, seq_len, embed_dim)` shape for residual compatibility:

```python
class SelfAttention(nn.Module):
    def __init__(self, embed_dim):
        super().__init__()
        self.embed_dim = embed_dim
        self.W_q = nn.Linear(embed_dim, embed_dim)
        self.W_k = nn.Linear(embed_dim, embed_dim)
        self.W_v = nn.Linear(embed_dim, embed_dim)
        self.W_o = nn.Linear(embed_dim, embed_dim)

    def forward(self, x, mask=None):
        # x: (batch, seq_len, embed_dim)
        Q, K, V = self.W_q(x), self.W_k(x), self.W_v(x)
        out, attn = scaled_dot_product_attention(Q, K, V, mask)
        return self.W_o(out), attn

sa = SelfAttention(embed_dim=32)
x = torch.randn(2, 6, 32)          # (batch, seq_len, embed_dim)
y, attn = sa(x)
print("input:", tuple(x.shape), "-> output:", tuple(y.shape))
print("attention map:", tuple(attn.shape), "(batch, seq_q, seq_k)")
```

**Executed Output:**
```text
input: (2, 6, 32) -> output: (2, 6, 32)
attention map: (2, 6, 6) (batch, seq_q, seq_k)
```

## Multi-Head Attention from Scratch

Instead of looping over $h$ separate `nn.Linear` layers, `MultiHeadAttention` fuses all $h$ projections into single `nn.Linear(embed_dim, embed_dim)` layers (`assert embed_dim % num_heads == 0`) and supports both self-attention (`query = key = value = x`) and cross-attention via distinct `query, key, value` arguments:

```python
class MultiHeadAttention(nn.Module):
    def __init__(self, embed_dim, num_heads):
        super().__init__()
        assert embed_dim % num_heads == 0, "embed_dim must be divisible by num_heads"
        self.embed_dim = embed_dim
        self.num_heads = num_heads
        self.d_k = embed_dim // num_heads

        self.W_q = nn.Linear(embed_dim, embed_dim)
        self.W_k = nn.Linear(embed_dim, embed_dim)
        self.W_v = nn.Linear(embed_dim, embed_dim)
        self.W_o = nn.Linear(embed_dim, embed_dim)

    def _split_heads(self, t, batch):
        # (batch, seq, embed_dim) -> (batch, num_heads, seq, d_k)
        t = t.view(batch, -1, self.num_heads, self.d_k)
        return t.transpose(1, 2)

    def forward(self, query, key, value, mask=None):
        # query/key/value: (batch, seq_len, embed_dim). For self-attention pass the same x.
        batch = query.size(0)

        Q = self._split_heads(self.W_q(query), batch)   # (B, H, Sq, d_k)
        K = self._split_heads(self.W_k(key),   batch)   # (B, H, Sk, d_k)
        V = self._split_heads(self.W_v(value), batch)   # (B, H, Sk, d_k)

        if mask is not None and mask.dim() == 2:
            mask = mask.unsqueeze(0).unsqueeze(0)        # broadcast over batch & heads

        out, attn = scaled_dot_product_attention(Q, K, V, mask)  # (B, H, Sq, d_k)

        # Concatenate heads: (B, H, Sq, d_k) -> (B, Sq, embed_dim)
        out = out.transpose(1, 2).contiguous().view(batch, -1, self.embed_dim)
        return self.W_o(out), attn

mha = MultiHeadAttention(embed_dim=64, num_heads=8)
x = torch.randn(2, 10, 64)
y, attn = mha(x, x, x)              # self-attention: q=k=v=x
print("input:", tuple(x.shape), "-> output:", tuple(y.shape))
print("attention:", tuple(attn.shape), "(batch, heads, seq_q, seq_k)")
```

**Executed Output:**
```text
input: (2, 10, 64) -> output: (2, 10, 64)
attention: (2, 8, 10, 10) (batch, heads, seq_q, seq_k)
```

Tracing tensor shapes for $B = 2, S = 10, E = 64, H = 8$ ($d_k = 8$):
1. `.view(batch, -1, 8, 8)` reshapes `(2, 10, 64)` to `(2, 10, 8, 8)` (`(B, S, H, d_k)`).
2. `.transpose(1, 2)` yields `(2, 8, 10, 8)` (`(B, H, S, d_k)`), aligning `(S, d_k)` as the trailing axes for batched `torch.matmul`.
3. `mask.unsqueeze(0).unsqueeze(0)` expands a 2D `(Sq, Sk)` mask to `(1, 1, 10, 10)` for zero-copy broadcasting across batch and heads.
4. `out.transpose(1, 2).contiguous().view(batch, -1, 64)` restores `(2, 10, 8, 8)`, packs strided memory contiguously via `.contiguous()` (required before `.view` after `.transpose`), and concatenates heads back to `(2, 10, 64)` before `self.W_o(out)`.

## Causal (Look-Ahead) Masking Demonstration

`torch.tril` generates a lower-triangular mask (`1 = attend`, `0 = block`):

```python
def causal_mask(seq_len):
    # 1 = keep, 0 = block (upper triangle above diagonal is blocked)
    return torch.tril(torch.ones(seq_len, seq_len)).long()

seq_len = 6
m = causal_mask(seq_len)
print("Causal mask (1=attend, 0=blocked):\n", m)

x = torch.randn(1, seq_len, 64)
_, attn = mha(x, x, x, mask=m)
print("\nHead-0 attention weights (row=query, col=key):")
print(attn[0, 0].round(decimals=2))
print("\nNote: upper-triangular entries are 0 -> no attention to future tokens.")
```

**Executed Output:**
```text
Causal mask (1=attend, 0=blocked):
 tensor([[1, 0, 0, 0, 0, 0],
        [1, 1, 0, 0, 0, 0],
        [1, 1, 1, 0, 0, 0],
        [1, 1, 1, 1, 0, 0],
        [1, 1, 1, 1, 1, 0],
        [1, 1, 1, 1, 1, 1]])

Head-0 attention weights (row=query, col=key):
tensor([[1.0000, 0.0000, 0.0000, 0.0000, 0.0000, 0.0000],
        [0.5200, 0.4800, 0.0000, 0.0000, 0.0000, 0.0000],
        [0.2600, 0.3400, 0.4000, 0.0000, 0.0000, 0.0000],
        [0.1600, 0.2600, 0.3200, 0.2600, 0.0000, 0.0000],
        [0.1700, 0.2000, 0.2000, 0.2100, 0.2300, 0.0000],
        [0.2000, 0.2200, 0.1400, 0.1200, 0.2100, 0.1100]],
       grad_fn=<RoundBackward1>)

Note: upper-triangular entries are 0 -> no attention to future tokens.
```

Every strictly upper-triangular entry is `0.0000`, and every lower-triangular row sums to $1.0$.

## Cross-Check Against PyTorch's `nn.MultiheadAttention`

Passing `batch_first=True` overrides PyTorch's historical `(seq_len, batch, embed_dim)` default to match `(B, S, E)`. Independent random weight initializations yield different exact floats, while output shapes and zero future-weight invariants match:

```python
embed_dim, num_heads, seq, batch = 64, 8, 10, 2
x = torch.randn(batch, seq, embed_dim)

# From-scratch implementation
ours = MultiHeadAttention(embed_dim, num_heads)
out_ours, _ = ours(x, x, x)

# PyTorch built-in (batch_first=True to match our (B, S, E) layout)
torch_mha = nn.MultiheadAttention(embed_dim, num_heads, batch_first=True)
out_torch, w_torch = torch_mha(x, x, x)

print("ours  output shape:", tuple(out_ours.shape))
print("torch output shape:", tuple(out_torch.shape))
print("shapes match:", out_ours.shape == out_torch.shape)

# Verify causal masking zeroes the future for the built-in module too
attn_mask = torch.triu(torch.ones(seq, seq), diagonal=1).bool()  # True = block
_, w_masked = torch_mha(x, x, x, attn_mask=attn_mask)
upper = torch.triu(w_masked[0], diagonal=1)
print("built-in causal attn future-weight sum (~0):", float(upper.sum()))
```

**Executed Output:**
```text
ours  output shape: (2, 10, 64)
torch output shape: (2, 10, 64)
shapes match: True
built-in causal attn future-weight sum (~0): 0.0
```

`torch.triu(torch.ones(seq, seq), diagonal=1).bool()` sets entries strictly above the main diagonal (`diagonal=1`, allowing self-attention on the diagonal) to `True`.

> [!warning] Mask Polarity and Autograd Warning
> - **Opposite Mask Conventions:** Custom `scaled_dot_product_attention` uses `1 = attend, 0 = block` (`torch.tril`), whereas `nn.MultiheadAttention` expects boolean `attn_mask` with `True = block` (`torch.triu(..., diagonal=1).bool()`).
> - **Detaching Before Scalar Conversion:** Calling `float(upper.sum())` directly on a tensor with `grad_fn` triggers a PyTorch `UserWarning`; in logging/production code, detach first via `upper.sum().detach().item()`.

## Summary of Tensor Shapes, Key Observations, and Practice Exercise

| Experiment / Module | Configuration | Input Shape | Output Shape | Attention Weight Shape | Verified Property |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `scaled_dot_product_attention` | $d_k = 16$, unmasked | `(2, 5, 16)` | `(2, 5, 16)` | `(2, 5, 5)` | Each query row sums to $1$ (`True`). |
| `SelfAttention` | `embed_dim=32`, $1$ head | `(2, 6, 32)` | `(2, 6, 32)` | `(2, 6, 6)` | Shape preserved `(B, S, E)`. |
| `MultiHeadAttention` (Scratch) | `embed_dim=64`, $h=8$, $d_k=8$ | `(2, 10, 64)` | `(2, 10, 64)` | `(2, 8, 10, 10)` | Parallel per-head maps `(B, H, Sq, Sk)`. |
| Causal Masked `MultiHeadAttention` | `embed_dim=64`, $h=8$, $S=6$ | `(1, 6, 64)` | `(1, 6, 64)` | `(1, 8, 6, 6)` | Upper triangle strictly $0.00$. |
| `nn.MultiheadAttention` Cross-Check | `embed_dim=64`, $h=8$, `batch_first=True` | `(2, 10, 64)` | `(2, 10, 64)` | `(2, 10, 10)` (averaged) | Shapes match (`True`); future-weight sum `0.0`. |

Key practical invariants:
- **Scaling by $\sqrt{d_k}$:** Prevents dot-product variance growth from saturating Softmax.
- **Multi-head subspace splitting:** Projects $d_{\text{model}}$ into $h$ parallel subspaces of width $d_k = d_{\text{model}} / h$.
- **Unified pre-softmax $-\infty$ masking:** Handles unmasked encoder, causal decoder, and padding masks uniformly.
- **Batched GEMM parallelism:** Processes all tokens simultaneously across GPUs/TPUs.

### Recommended Practice Exercise

> [!abstract] Problem Statement
> Using the from-scratch `SelfAttention` and `MultiHeadAttention` implementations built in `Module_5_EL_.ipynb`, replace the random dummy tensors with a different form of input data (for example, embedded real token sequences or custom structured feature batches of varying sequence lengths and batch sizes). Run both your from-scratch `MultiHeadAttention` and PyTorch's built-in `nn.MultiheadAttention` on the new data (with and without causal masking), and verify whether output shapes, row-wise Softmax normalization, and zero future-token attention weights remain consistent.

Having constructed the unified Encoder–Decoder Transformer from first principles, **Week 6 - Transformer Variants and Large Language Models** examines why modern AI split into Encoder-only (BERT) and Decoder-only (GPT) architectures, how subword tokenization handles open vocabularies, how systems mitigate $O(n^2)$ attention scaling, and how advanced decoding strategies control generation.

---

# Skeleton Index

## 5.1 Introduction to Transformers and Self-Attention

### Limitations of Recurrent Neural Networks and the Crisis of Scale
- Identify the sequential processing bottleneck in RNNs, LSTMs, and GRUs, and compare when GRUs versus LSTMs were traditionally chosen.
- Explain why early sequence information degrades over long distances in recurrent architectures.
- Explain how vanishing gradients arise during Backpropagation Through Time (BPTT) and how they affect long-range dependency learning.
- Explain the Crisis of Scale: how sequential step-by-step dependence interacts with modern parallel hardware (GPUs/TPUs and dense matrix-multiplication workloads) and web-scale datasets.

### The Transformer Paradigm Shift: Replacing Recurrence with Global Self-Attention
- Explain how global self-attention in Vaswani et al. (2017) replaces recurrence, contrast it with Week 4's RNN attention, and state the resulting maximum path length between any two tokens in a sequence.
- Compare the computational complexity of global self-attention against a recurrent layer in terms of sequence length $n$ and embedding dimension $d$, and analyze when each becomes more costly.
- Enumerate and explain the three foundational pillars that enable massive Transformer scalability.
- Describe the high-level repeating flow of a Transformer block.
- Summarize the real-world impact and architectural roles of BERT, GPT-2/GPT-3, T5, Vision Transformers (ViT), AlphaFold 2, Codex, and multimodal Transformers, including how Transformers evolved from text-only models to multimodal systems.

### The Self-Attention Mechanism: Query, Key, and Value
- Explain how self-attention resolves contextual word ambiguity (e.g., polysemous words and pronoun coreference) and define the functional roles of Query, Key, and Value.
- Define tokens and embeddings (noting their classic NLP / Word2Vec lineage) and specify the structure of the input embedding matrix $X$.
- State the learned linear projections that produce $Q$, $K$, and $V$ from $X$, specify the matrix dimensions, and justify why three separate learned projection matrices are used rather than reusing $X$ directly.
- Distinguish overloaded terms across deep learning contexts: self-attention vs. cross-attention vs. Week 4 RNN attention, and an attention Value vector vs. other meanings of "value."

### Scaled Dot-Product Attention
- State the complete mathematical formula for scaled dot-product attention and specify the dimensions and role of every matrix.
- Explain the geometric role of the query–key dot product and what each row of the resulting attention-logit matrix represents.
- Derive statistically how dot-product variance scales with key dimension $d_k$, and justify why dimensional scaling is necessary to prevent Softmax saturation and vanishing gradients.
- Explain the role of row-wise Softmax normalization and final multiplication by the Value matrix.
- **Example: Tracing Self-Attention on an Input Sequence:** Trace the complete forward data flow of single-head self-attention for the $5$-token input sequence `"How"`, `"are"`, `"you"`, `"doing"`, `"?"`, from raw tokens to context-rich hidden states.
- Preview the roles of Multi-Head Attention and Masked Self-Attention.

## 5.2 Multi-Head Attention and Positional Encoding

### Multi-Head Attention

**The Bottleneck of Single-Head Attention**
- Explain why a single attention head produces peaked Softmax distributions and struggles to capture multiple simultaneous linguistic relationships.

**Architecture and Mathematical Formulation**
- Distinguish an attention *head* in a Transformer from a *classification head* in a CNN, and explain how splitting $d_{\text{model}}$ across $h$ subspaces preserves computational efficiency.
- State the equations for each individual attention head and for the combined multi-head attention output, specifying the dimensions of every matrix.
- Trace the complete four-stage Multi-Head Attention pipeline from inputs $Q, K, V$ through parallel projections, scaled dot-product attention, concatenation, and the final output projection $W^O$, justifying why $W^O$ is needed after concatenation.
- Give concrete examples of how different attention heads can specialize across linguistic relationships.

**Cross-Domain Applications of Multi-Head Attention**
- Compare how multi-head attention (and cross-attention) is applied across NLP (BERT, GPT, T5), Computer Vision (ViT vs. 2D convolutions), Structural Biology (AlphaFold 2 and drug discovery), and Multimodal AI (CLIP, Flamingo).

### Positional Encoding

**Order-Agnosticism and Symmetry Blindness**
- Demonstrate why pure self-attention is permutation-equivariant and suffers from symmetry blindness using the sentences *"The dog chased the cat"* and *"The cat chased the dog."*
- Analyze whether increasing Transformer depth or the number of attention heads can compensate for missing positional information, and explain whether deep stacking disturbs injected positional order.

**Sinusoidal Positional Encoding**
- Explain how positional encoding vectors are combined with token embeddings, and compare element-wise addition against concatenation.
- Explain why naive integer numbering or length-normalized scalar indices fail as positional encodings.
- State the closed-form sinusoidal positional encoding formulas for even and odd embedding dimensions and define every symbol.
- Explain the frequency and wavelength progression across lower versus higher embedding dimensions, and explain why pairing sine and cosine enables linear relative-offset transformations.
- State and justify the four mathematical advantages of sinusoidal positional encoding.

**Fixed Sinusoidal vs. Learned Positional Embeddings**
- Compare fixed sinusoidal positional encoding against trainable/learned positional embeddings across four dimensions: parameters, sequence length, positional signal, and practical usage.

**Modern Positional Encoding Innovations for Long Contexts**
- Explain the limitations of absolute input-level positional encodings at long context lengths and compare modern relative/rotary/linear-bias positional encoding methods and their representative models.

## 5.3 Transformer Encoder and Decoder Blocks

### The Transformer Encoder Block

**Objective and Block Anatomy**
- State the primary objective of the Transformer Encoder, the repeating sublayer anatomy of each block, and the number of stacked encoder blocks used in the original Transformer paper.

**Residual Skip Connections and Layer Normalization (Add & Norm)**
- State the residual skip connection equation, link it to ResNets, and explain both its gradient-highway benefit and its incremental-refinement benefit.
- Contrast Layer Normalization with Batch Normalization, explaining why sequence modeling requires normalizing across each token's features rather than across the mini-batch.
- State the mathematical formulation of Layer Normalization (including per-token statistics and learned scale/shift parameters) and explain why learned affine parameters are retained after standardization.
- Contrast Post-Layer Normalization (Post-LN) and Pre-Layer Normalization (Pre-LN) in terms of formulation, residual-path cleanliness, gradient stability, and applicability to very deep stacks.

**Position-Wise Feed-Forward Network (FFN)**
- Contrast the cross-token mixing role of attention with the per-token non-linear transformation role of the Position-Wise FFN.
- State the two-layer FFN formulation, inner expansion ratio, activation choices, and dimension flow across each token position.

**Dropout Regularization and Hierarchical Stacking**
- Identify the three specific locations where dropout regularization is applied in the Transformer Encoder, state the purpose of each, and recall the default dropout rate.
- Explain how stacking encoder blocks yields hierarchical abstraction from early layers to deeper layers, and name representative language, vision, and scientific protein models built on encoder stacks.

### The Transformer Decoder Block

**Autoregressive Generation Pipeline**
- Define autoregressive generation, contrast how the decoder operates versus the encoder, and specify both conditioning sources and the stopping criterion.
- **Example: Autoregressive Decoding Loop:** Trace how a Transformer decoder generates the French translation `"le chat dort"` step by step starting from a beginning-of-sequence start token `<START>`.

**Three Sublayers of the Decoder Block**
- Describe the three stacked sublayers of a Transformer Decoder block in order from bottom to top.
- Explain how Masked Self-Attention prevents look-ahead leakage during parallel training, and justify why masking must be applied before Softmax rather than zeroing future weights afterward.
- Explain how Multi-Head Cross-Attention routes Queries, Keys, and Values between the encoder and decoder to ground generation in the source sequence.
- Explain the functional role of the decoder's Position-Wise FFN as a factual memory store in deep stacks.
- Distinguish causal (look-ahead) masking from padding masking.

**Deep Decoder Stability (Pre-LN vs. Post-LN)**
- Explain why Pre-LN combined with residual skip connections is essential for training very deep decoder architectures.

**Output Projection, Softmax, and Decoding Strategies**
- Trace how final decoder hidden states are transformed into vocabulary logits, probability distributions, and generated tokens.
- Compare greedy decoding, temperature sampling, and top-$k$ sampling.

## 5.4 Complete Transformer Architecture

### End-to-End Encoder–Decoder Assembly
- Enumerate the four core composable pillars of the full Transformer architecture.
- Trace the complete end-to-end data flow through the $N$-layer Encoder and $N$-layer Decoder stacks.
- Explain how right-shifted target inputs and parallel teacher forcing operate during Transformer training.

### Unified Q–K–V Attention Routing
- Compare Bidirectional Self-Attention, Masked Self-Attention, and Cross-Attention in terms of location, sources of $Q$, $K$, and $V$, masking strategy, and functional role.

### Training Objectives, Parallel Loss Computation, and Scaling Laws
- Explain how causal masking and Cross-Entropy Loss enable parallel training across all target tokens and drive predictable scaling laws with data, parameters, and compute.
- Analyze when organizations still choose classical Machine Learning over Transformer-based LLMs in production, and explain how ML, Deep Learning, and Transformers connect to Generative AI and Agentic AI.

## 5.5 Experiential Learning: Implementing Self-Attention and Multi-Head Attention from Scratch in PyTorch

### Problem Framing and Objectives
- State the three core benefits of replacing recurrence with self-attention and explain why implementing attention from scratch is valuable despite built-in library modules.

### Environment Setup
- Explain how to configure reproducible seeding and hardware-agnostic device selection in PyTorch.

### Scaled Dot-Product Attention Implementation
- Implement scaled dot-product attention with optional masking, explaining how trailing-axis indexing/transposition, pre-softmax inf-filling, Softmax axis selection, and floating-point row-sum checks operate.
- Predict the output tensor shape, attention weight shape, and row-sum invariant for a given `(batch, seq, d_k)` input.

### Single-Head Self-Attention Module
- Design a single-head `SelfAttention(nn.Module)` class with learned projection layers, explain how `nn.Linear` operates across `(batch, seq_len, embed_dim)`, and trace input, output, and attention-map shapes.

### Multi-Head Attention from Scratch
- Design a `MultiHeadAttention(nn.Module)` class covering fused linear projections, the divisibility constraint, head-splitting reshape and transpose mechanics (`(B, S, E)` to `(B, H, S, d_k)`), 2D mask broadcasting, head recombination (including why memory contiguity is needed before reshaping), and the final output projection.
- Explain how the same `forward(query, key, value, mask=None)` signature supports both self-attention and cross-attention.

### Causal (Look-Ahead) Masking Demonstration
- Explain how to construct a lower-triangular causal mask and describe the resulting structure in the post-softmax attention weight matrix.

### Cross-Check Against PyTorch's `nn.MultiheadAttention`
- Explain how to validate a from-scratch multi-head attention module against PyTorch's built-in `nn.MultiheadAttention`, including why `batch_first=True` is required, why exact numerical outputs differ, how mask polarity conventions differ between custom and built-in implementations, and how to handle scalar conversion safely on gradient-tracking tensors.

### Summary of Tensor Shapes, Key Observations, and Practice Exercise
- Consolidate the input, output, and attention-weight shapes and verified invariants across all implemented attention modules.
- **Practice Exercise:** Using the from-scratch `SelfAttention` and `MultiHeadAttention` implementations built in `Module_5_EL_.ipynb`, replace the random dummy tensors with a different form of input data (for example, embedded real token sequences or custom structured feature batches of varying sequence lengths and batch sizes). Run both your from-scratch `MultiHeadAttention` and PyTorch's built-in `nn.MultiheadAttention` on the new data (with and without causal masking), and verify whether output shapes, row-wise Softmax normalization, and zero future-token attention weights remain consistent.
