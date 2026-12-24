> [!info] Lean Exam Briefing
> **The Big Picture:** Week 5 replaces step-by-step RNNs with the Transformer (*"Attention Is All You Need"*, 2017)—an architecture where every token talks directly to every other token in parallel using Query–Key–Value attention, multi-head subspaces, positional waves, and stabilized residual blocks.
> **Read Time:** ~7 min | **Full Deep-Dive:** [Open Original Note](<../../Trimester 4/Deep Learning/Week 5 - Transformers and Attention Architecture.md>)

# The Big Picture: What This Week Is Really About

Think about the journey from Week 4 to Week 5. In Week 4, adding Bahdanau attention to an RNN felt like a miracle because the decoder could finally peek back at every encoder state instead of cramming a whole sentence into one tiny vector. Yet there was still a glaring traffic jam under the hood: the RNN *itself* marched one word at a time, waiting for $h_{t-1}$ before computing $h_t$. In the age of massive GPUs and web-scale datasets, that serial line meant expensive hardware sat mostly idle while long-distance signals still faded across hundreds of steps.

Week 5 tells the story of how Vaswani et al. (2017) tore out recurrence completely. Instead of passing a fragile baton down a long hallway of hidden states, every token now sits around the same conference table and talks to every other token simultaneously in one batched matrix multiplication. From that single bold idea, each section solves the next obvious headache: how tokens measure relevance (**5.1**), how a model tracks several relationships *and* word order at once (**5.2**), how to stack blocks deeply and generate text without peeking ahead (**5.3**), how to wire the full machine for parallel training (**5.4**), and how all those tensor shapes actually look when you build attention from scratch in PyTorch (**5.5**).

---

# 5.1 Introduction to Transformers and Self-Attention

## Why Recurrence Hit a Wall (The Crisis of Scale)

Before 2017, sequence modeling meant choosing between vanilla RNNs, LSTMs (for complex long-horizon dependencies), and GRUs (for leaner compute). All three stepped linearly from $t = 1$ to $T$, creating two stubborn headaches: early words lost fidelity as they passed through every intermediate hidden state (**long-range signal degradation**), and Backpropagation Through Time (BPTT) multiplied derivatives across $T$ steps until gradients shrank away (**vanishing gradients through time**).

At web scale, those mathematical weaknesses collided with hardware reality—the **Crisis of Scale**. GPUs and TPUs thrive on massive parallel dense matrix multiplications (GEMM, from Week 1), but because $h_t$ cannot start until $h_{t-1}$ finishes, recurrent networks cannot parallelize across positions in a sentence.

## The Paradigm Shift: Global Self-Attention

Vaswani et al. (2017) replaced recurrence with **global self-attention** (*intra-attention*), where every token inside a single sequence attends directly to every other token in one parallel pass. Unlike Week 4's RNN attention (where a decoder queried recurrent encoder states), pure self-attention needs no recurrent backbone at all. That slashes the maximum path length between any two tokens from $O(n)$ down to **$O(1)$**.

> [!warning] The Quadratic Cost Trade-Off
> Comparing every pair of $n$ tokens with $d$-dimensional vectors builds an $n \times n$ matrix, costing $O(n^2 d)$ time and memory versus $O(n d^2)$ for a recurrent layer. For typical sentences where $n < d$, self-attention is both cheaper and massively parallel; for very long documents where $n \gg d$, that $O(n^2)$ wall becomes the main bottleneck (tackled in Week 6).

Three pillars turn raw self-attention into a scalable deep backbone: **Multi-Head Attention** (parallel subspaces for different patterns), **Positional Encoding** (injecting word order without recurrence), and **Residual Scalability** (wrapping sublayers in **Add & Norm** blocks, extending Week 3's ResNet idea). Starting in machine translation, that repeating `[Attention -> Add & Norm -> FFN -> Add & Norm]` blueprint took over modern AI:

| Model / System | Lineage / Year | Why It Matters |
| :--- | :--- | :--- |
| **BERT** | 2018 (Encoder-only) | Bidirectional encoder that set records across $11$ NLP benchmarks and launched the **pre-train then fine-tune** workflow. |
| **GPT-2 / GPT-3** | Post-2018 (Decoder-only) | Scaled *Generative Pre-trained Transformers* demonstrating emergent few-shot learning. |
| **T5** | Encoder–Decoder | Unified text-to-text framework for translation, summarization, and question answering. |
| **Vision Transformer (ViT)** | 2020 (Vision) | Fed flattened image patches straight into self-attention, challenging CNN dominance. |
| **AlphaFold 2** | 2021 (Structural Biology) | Used attention mechanics to solve the $50$-year-old protein folding problem. |
| **Codex & Multimodal Models** | Modern Frontier | Extended the same backbone to code, images, audio, and video. |

## Query, Key, Value—and Why We Divide by $\sqrt{d_k}$

Picture self-attention as a dynamic search engine running inside a single sentence. It resolves ambiguous words—like *"bank"* (cash vs. river) or who *"it"* refers to in *"The cat sat on the mat because it was tired"*—by letting tokens dynamically borrow context from each other.

First, raw text is split into **tokens** (words, subwords, or punctuation) and mapped via a learned embedding table (extending Word2Vec-style vectors) into a matrix $X \in \mathbb{R}^{n \times d_{\text{model}}}$. Then, because what a token looks for differs from what it advertises and what information it actually passes along, we multiply $X$ by three *separate* learned weight matrices to get **Query ($Q$)** (what token $i$ seeks), **Key ($K$)** (what attributes token $j$ advertises), and **Value ($V$)** (the content vector retrieved when token $j$ is attended to). Usually $d_k = d_v$.

> [!note] Watch for Overloaded Terms
> In Week 4, attention linked a decoder to an encoder; in **self-attention**, $Q, K, V$ all come from the same sequence $X$ (we'll add masked and cross-attention in **5.3**). Also, **Value ($V$)** here is a retrieved feature matrix—not a scalar number or the RL value function $V(s)$.

Everything clicks together in the single most famous equation of the week—**scaled dot-product attention**:

$$
\text{Attention}(Q, K, V) = \text{softmax}\!\left(\frac{Q K^\top}{\sqrt{d_k}}\right) V
$$

In plain English, this says: score how well every Query matches every Key via a dot product ($Q K^\top$), shrink those scores by $\sqrt{d_k}$ so they stay well-behaved, turn each row into positive weights summing to $1$ with Softmax, and return a weighted blend of the Value vectors (so if $\alpha_{\text{it},\text{cat}} = 0.82$, then $82\%$ of *"it"*'s new vector comes from *"cat"*).

Why bother dividing by $\sqrt{d_k}$? Because when you sum $d_k$ independent zero-mean, unit-variance products, the dot product's variance grows to $d_k$ (standard deviation $\sqrt{d_k}$). At $d_k = 4$, scores bounce around $\pm 2$; at $d_k = 512$, they swing near $\pm 22.6$. Huge logits push Softmax into near one-hot saturation—for example, $[25, 0, -15]$ turns into roughly $[1.0000,\; 1.4 \times 10^{-11},\; 4.2 \times 10^{-18}]$—where gradients proportional to $p_j(1 - p_j)$ essentially die. Dividing by $\sqrt{d_k}$ resets the variance back to $1$.

In the worked example tracing `"How"`, `"are"`, `"you"`, `"doing"`, `"?"`, all $5$ tokens travel together from an embedding matrix into $Q, K, V$, form a $5 \times 5$ scaled similarity grid, pass through row-wise Softmax into attention weights, and multiply by $V$ to emerge as $5$ context-aware vectors in one shot.

---

# 5.2 Multi-Head Attention and Positional Encoding

Solving long-range mixing immediately creates two new headaches: a single attention map gets tunnel vision, and pure self-attention has zero clue about word order. **5.2** fixes both without touching recurrence.

## Multi-Head Attention: More Than One Lens at a Time

In *"The cat sat on the warm mat because it was tired"*, understanding *"it"* requires watching *"was"* (subject–verb agreement), *"cat"* (coreference), and *"tired"* (state) simultaneously. Because a single Softmax row sums to $1$, one huge dot product hogs almost all the probability mass and starves secondary clues.

**Multi-Head Attention** solves this by projecting $Q, K, V$ into $h$ parallel lower-dimensional **subspaces**, each with its own learned projections:

$$
\text{MultiHead}(Q, K, V) = \text{Concat}(\text{head}_1, \text{head}_2, \dots, \text{head}_h)\, W^O
$$

In plain English, this runs $h$ specialized attention searches side by side, glues their answers back together side by side, and mixes them through a final linear layer $W^O$. (Don't confuse an attention **head** with a CNN **classification head** from Week 2—here, heads live *inside* every Transformer layer!) With $d_{\text{model}} = 512$ and $h = 8$ heads, each head uses $d_k = d_v = 512/8 = 64$, keeping compute roughly equal to one full-width head while letting heads specialize in local syntax, distant coreference, or thematic similarity. Without $W^O$, each head's findings would stay trapped in separate column slices.

The same multi-head mechanism powers fields far beyond translation: **NLP** (BERT, GPT, T5), **Computer Vision** (ViT attending over flattened image patches), **Structural Biology** (AlphaFold 2 mapping interactions among amino acids), and **Multimodal AI** (CLIP and Flamingo bridging text and images via cross-attention).

## Positional Encoding: Curing Symmetry Blindness

Look back at the attention formula: dot products $q_i \cdot k_j$ care only about *what* a token is, never *where* it sits. Pure self-attention is therefore **permutation-equivariant**—it suffers from **symmetry blindness**, treating *"The dog chased the cat"* and *"The cat chased the dog"* like shuffled bags of words whose outputs merely trade places. Stacking extra layers or adding extra heads **cannot** fix this, because every unencoded layer stays order-blind.

The fix is injecting a positional vector $\text{PE}_{\text{pos}}$ **before** the stacks using element-wise addition ($X + \text{PE}$). Addition beats concatenation because concatenation widens the matrix past $d_{\text{model}}$ and inflates every downstream layer, whereas in high dimensions semantic and positional signals coexist cleanly for $W_Q, W_K, W_V$ to separate.

Why not just add raw integers ($1, 2, \dots, N$) or fractions ($\text{pos}/N$)? Raw integers explode and drown out embeddings; length-normalized fractions warp the spacing between adjacent words whenever sentence length changes. Instead, Vaswani et al. (2017) use **sinusoidal positional encoding**—alternating $\sin$ and $\cos$ waves across even and odd dimensions:

$$
\text{PE}_{(\text{pos},\, 2i)} = \sin\!\left(\frac{\text{pos}}{10000^{2i / d_{\text{model}}}}\right), \qquad \text{PE}_{(\text{pos},\, 2i+1)} = \cos\!\left(\frac{\text{pos}}{10000^{2i / d_{\text{model}}}}\right)
$$

In plain English, every token position gets a unique barcode made of sine and cosine waves swinging from fast local ripples (wavelength $2\pi \approx 6.3$ tokens) to ultra-slow global waves (wavelength $2\pi \cdot 10000 \approx 62{,}832$ tokens). Better yet, shifting by $k$ steps simply rotates each sine–cosine pair by a fixed $2 \times 2$ matrix depending *only* on $k$. That gives four wins: zero extra parameters, natural length extrapolation beyond training lengths, smooth values bounded in $[-1, 1]$, and linear relative-offset structure.

| Dimension | Fixed Sinusoidal Encoding | Learned Positional Embeddings |
| :--- | :--- | :--- |
| **Parameters** | Zero extra parameters (closed-form formula). | One trainable vector per position slot. |
| **Sequence Length** | Unbounded; extrapolates beyond training length. | Hard-capped at max training length (e.g., BERT's $512$ tokens). |
| **Positional Signal** | Built-in consistent relative-distance geometry. | Empirically fitted to training data; no built-in extrapolation. |
| **Where Used** | Original Transformer (2017). | Early BERT and GPT models on fixed-length benchmarks. |

At massive context lengths ($100{,}000+$ tokens), absolute input-level encodings degrade—motivating modern methods that inject relative position directly inside attention: **Relative PE** (Shaw et al., adds pairwise $i - j$ offsets), **RoPE** (rotates $Q$ and $K$ so their dot product depends only on relative angle $i - j$; used in LLaMA/LLaMA 3, GPT-NeoX, Gemma, Mistral), **ALiBi** (subtracts linear distance penalties from $Q K^\top$ logits; BLOOM, MPT), and **YaRN / xPos** (scaling rotary frequencies past $100{,}000$ tokens, e.g., long-context Mistral variants).

---

# 5.3 Transformer Encoder and Decoder Blocks

Now that we can mix context across multiple heads and stamp in word order, we need to stack these layers deeply without activations blowing up or gradients vanishing—and build a companion block that can generate text one token at a time.

## The Encoder Block: Deep Contextual Understanding

The original Transformer stacks $N = 6$ identical **Encoder** blocks. Every block keeps width $d_{\text{model}}$ and pairs two sublayers—**Multi-Head Self-Attention** (mixing information *across* tokens) and a **Position-Wise Feed-Forward Network (FFN)** (transforming *each* token independently)—wrapping both in **Add & Norm**.

The **Add** is a residual skip connection, $\text{Output} = \text{Sublayer}(x) + x$, just like Week 3's ResNet. Differentiating leaves a $+1$ identity shortcut so gradients flow straight back, turning each sublayer into an incremental tweak.

The **Norm** is **Layer Normalization**, not BatchNorm. BatchNorm normalizes across the mini-batch per channel (which breaks on variable-length padded sequences and small-batch LLMs); **LayerNorm** normalizes independently across the $d_{\text{model}}$ features of *each single token*, then rescales with learned $\gamma$ and $\beta$. Where you place LayerNorm matters dramatically at scale:

| Placement | Form | Behavior & Modern Usage |
| :--- | :--- | :--- |
| **Post-LN** | $\text{LayerNorm}(x + \text{Sublayer}(x))$ | Original 2017 design; fine for moderate depth, but gradients can turn unstable in very deep stacks. |
| **Pre-LN** | $x + \text{Sublayer}(\text{LayerNorm}(x))$ | Standard in modern LLMs (GPT-3, LLaMA); keeps a clean identity highway, stabilizing $96+$ layers. |

Meanwhile, the **Position-Wise FFN** acts as each token's private nonlinear processor: it expands width roughly $4\times$ ($d_{\text{ff}} \approx 4 d_{\text{model}}$, e.g., $512 \to 2048$), applies a nonlinearity (ReLU, GELU, or gated SwiGLU), and projects back to $d_{\text{model}}$. To prevent overfitting, **dropout** ($p = 0.1$) sits in three spots: after adding embeddings and positional encodings, after each attention sublayer, and after each FFN (both before residual addition). Stacking encoder blocks builds hierarchy—local syntax early, richer semantics deeper—powering **BERT**, **ViT**, and protein models like **ESM-2**.

## The Decoder Block: Generating Without Cheating

While the encoder digests an entire source sequence at once, the **Decoder** performs **autoregressive generation**: predicting one token at a time, feeding it back in, and stopping at `<EOS>`. In the worked translation example for `"the cat sleeps"`, `<START>` predicts `"le"`, then `["<START>", "le"]` predicts `"chat"`, then adding `"chat"` predicts `"dort"`, continuing until `<EOS>`.

To stay fast during *training*, we feed the whole target sequence into the decoder at once—which would let token $2$ peek at token $3$ unless we block it! That is why every Decoder block has **three** Add & Norm-wrapped sublayers (using Pre-LN in very deep $96+$-layer decoders):

1. **Masked Self-Attention (Bottom):** Applies an upper-triangular **causal mask** setting future logits ($j > i$) to $-\infty$ **before Softmax**. Why before, not after? Because $e^{-\infty} = 0$, so valid weights still sum exactly to $1.0$ (e.g., logits $[2.0, 1.0, 5.0]$ masked to $[2.0, 1.0, -\infty]$ give $[0.73, 0.27, 0.00]$). Zeroing *after* Softmax leaves $[0.05, 0.02, 0.00]$ and breaks the probability distribution.
2. **Multi-Head Cross-Attention (Middle):** Bridges the two halves—taking **Queries ($Q$)** from the decoder and **Keys ($K$) / Values ($V$)** from the final encoder output (generalizing Week 4's Seq2Seq attention).
3. **Position-Wise FFN (Top):** Same per-token nonlinear layer; in deep decoders, FFNs also act as key–value factual memory stores.

> [!note] Causal Mask vs. Padding Mask
> Both use the same pre-softmax $-\infty$ trick for different jobs: a **causal (look-ahead) mask** hides future tokens in decoder self-attention, while a **padding mask** hides artificial `<PAD>` tokens in variable-length batches across encoders and decoders.

At the very top of the decoder stack, a linear projection maps $d_{\text{model}}$ to raw logits across the vocabulary ($30{,}000\text{--}50{,}000$ tokens), Softmax turns them into probabilities, and a decoding strategy picks the next token: **Greedy decoding** ($\arg\max$: fast and deterministic, but prone to repetition), **Temperature sampling** (dividing logits by $T > 0$ before Softmax—$T < 1$ sharpens, $T > 1$ flattens), or **Top-$k$ sampling** (sampling only from the $k$ most likely tokens).

---

# 5.4 Complete Transformer Architecture

Put the four composable pieces together—sinusoidal positional encoding, multi-head attention, residual + LayerNorm, and position-wise FFNs—and you get the full **Encoder–Decoder Transformer** ($N = 6$ blocks on each side in Vaswani et al., 2017):

```mermaid
flowchart LR
    Src["Source Tokens"] --> EmbE["Embed + PE"]
    EmbE --> Enc["Encoder Stack (N blocks: Self-Attn + FFN)"]
    Enc --> Mem["Encoder Memory (K, V)"]
    Tgt["Shifted-Right Target"] --> EmbD["Embed + PE"]
    EmbD --> Dec["Decoder Stack (N blocks: Masked Self-Attn, Cross-Attn, FFN)"]
    Mem --> Dec
    Dec --> Head["Linear + Softmax"]
    Head --> Out["Next-Token Probabilities"]
```

During training, **teacher forcing** feeds the ground-truth target **shifted right** by one slot—so to predict `["le", "chat", "dort", "<EOS>"]`, the decoder receives `["<START>", "le", "chat", "dort"]` all at once. Notice the beauty of the unified design: every attention sublayer in the entire network runs the *exact same* scaled dot-product engine, differing only in where $Q, K, V$ come from and how it is masked:

| Attention Variant | Where It Lives | $Q$ Comes From | $K$ & $V$ Come From | Masking | Job |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Bidirectional Self-Attention** | Encoder | Encoder input | Same encoder input | Padding only | Global context across the whole source. |
| **Masked Self-Attention** | Decoder (sublayer 1) | Decoder input | Same decoder input | Causal ($-\infty$) | Past target context without future leakage. |
| **Cross-Attention** | Decoder (sublayer 2) | Decoder state | Final Encoder memory | None over source | Aligns output generation with source facts. |

Because causal masking guarantees position $t$ only sees target tokens $\le t$ plus encoder memory, a single forward pass computes every next-token distribution simultaneously. Averaging **Cross-Entropy Loss** across all target positions trains the whole stack in parallel—and combined with Pre-LN stability, yields smooth **scaling laws** as data, parameters, and compute grow.

> [!note] Reality Check from Industry
> Transformers power modern Generative and Agentic AI, yet classical ML still wins on narrow, structured problems (like bank fraud detection) where generic LLMs add heavy overhead or lack task-specific precision.

---

# 5.5 PyTorch Lab: Building Attention from Scratch

To prove there's no hidden magic behind the equations, the Week 5 lab (`Module_5_EL_.ipynb`, run on PyTorch `2.11.0+cpu` with seed `0`) builds the core attention stack from scratch and cross-checks it against PyTorch's built-in `nn.MultiheadAttention`.

Here is what each step builds and proves:
- **Scaled Dot-Product Attention:** Using trailing-axis operations (`Q.size(-1)` and `K.transpose(-2, -1)`) lets one function handle both 3D `(B, S, d_k)` and 4D `(B, H, S, d_k)` tensors. Filling masked `0` entries with `-inf` before `torch.softmax(..., dim=-1)` guarantees every query row sums to $1.0$.
- **Single-Head `SelfAttention`:** Wraps the function with four `nn.Linear(embed_dim, embed_dim)` projections ($W_q, W_k, W_v, W_o$), cleanly preserving `(B, S, E)` shape for residual stacking.
- **Multi-Head `MultiHeadAttention`:** Instead of looping over $h$ layers, it fuses projections into single `nn.Linear` layers (asserting `embed_dim % num_heads == 0`), splits heads via `.view` and `.transpose(1, 2)` into `(B, H, S, d_k)`, broadcasts 2D masks with `.unsqueeze(0).unsqueeze(0)`, packs memory via `.contiguous()` before `.view` to concatenate heads, and finishes with `W_o`. Because `forward` accepts separate `(query, key, value)`, it works for both self-attention and cross-attention.
- **Causal Masking & Built-in Cross-Check:** A lower-triangular mask (`torch.tril`) zeros out every strictly upper-triangular weight while keeping row sums at $1.0$. Cross-checking against `nn.MultiheadAttention(..., batch_first=True)` confirms matching output shapes and `0.0` future-weight sums (exact floats differ only because random initializations differ).

| Module / Test | Config | Input Shape | Output Shape | Attention Map Shape | Verified Invariant |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `scaled_dot_product_attention` | $d_k = 16$, unmasked | `(2, 5, 16)` | `(2, 5, 16)` | `(2, 5, 5)` | Rows sum to $1.0$. |
| `SelfAttention` | `embed_dim=32`, $1$ head | `(2, 6, 32)` | `(2, 6, 32)` | `(2, 6, 6)` | Preserves `(B, S, E)`. |
| `MultiHeadAttention` (Scratch) | `embed_dim=64`, $h=8$ | `(2, 10, 64)` | `(2, 10, 64)` | `(2, 8, 10, 10)` | Parallel per-head maps. |
| Causal Masked `MHA` | `embed_dim=64`, $h=8$, $S=6$ | `(1, 6, 64)` | `(1, 6, 64)` | `(1, 8, 6, 6)` | Upper triangle is `0.00`. |
| `nn.MultiheadAttention` | `batch_first=True`, $h=8$ | `(2, 10, 64)` | `(2, 10, 64)` | `(2, 10, 10)` (avg) | Shape match; future sum `0.0`. |

*(The practice exercise asks you to swap dummy tensors for real embedded sequences or custom structured batches and verify the same shape, normalization, and causal-mask invariants—setting the stage for **Week 6**, where we explore BERT vs. GPT splits, subword tokenization, and $O(n^2)$ scaling fixes.)*

---

# Exam Cheat Sheet: Key Points to Write

## Key Terms & Plain-English Meanings

| Term | Plain-English Meaning |
| :--- | :--- |
| **Crisis of Scale** | Sequential RNN steps ($h_t$ waits on $h_{t-1}$) leave parallel GPUs/TPUs underutilized at web scale. |
| **Self-Attention** | Every token attends to every other token inside the *same* sequence ($O(1)$ path length, $O(n^2 d)$ cost). |
| **Query / Key / Value** | Learned projections: what a token seeks ($Q$), advertises ($K$), and delivers as content ($V$). |
| **$\sqrt{d_k}$ Scaling** | Keeps dot-product variance at $1$ so Softmax doesn't saturate and kill gradients. |
| **Multi-Head Attention** | $h$ parallel lower-dim attention subspaces concatenated and mixed via $W^O$. |
| **Symmetry Blindness** | Permutation equivariance—pure attention treats word order as invisible without positional encoding. |
| **Sinusoidal PE / RoPE / ALiBi** | Fixed multi-frequency waves (2017) vs. modern relative methods (rotary angles; linear distance penalties) for $100\text{k}+$ contexts. |
| **LayerNorm (Pre-LN / Post-LN)** | Normalizes per token across $d_{\text{model}}$; Pre-LN keeps the residual highway clean for $96+$-layer stacks. |
| **Position-Wise FFN** | Two-layer per-token nonlinear MLP ($4\times$ expansion with ReLU/GELU/SwiGLU); factual store in deep decoders. |
| **Causal / Padding Mask** | Pre-softmax $-\infty$ masks hiding future target tokens (causal) or `<PAD>` tokens (padding). |
| **Teacher Forcing** | Training the decoder in parallel on right-shifted ground-truth target tokens. |
| **Greedy / Temp / Top-$k$** | Decoding choices: pick max token / scale logit sharpness ($T$) / restrict sampling to top $k$. |

## If Asked in the Exam

1. **"Why did Transformers replace RNNs, and what's the catch?"** Hit long-range degradation, BPTT vanishing gradients, and the Crisis of Scale (serial $h_t$ idling GEMM hardware). Highlight $O(1)$ path length and parallelism—then state the $O(n^2 d)$ vs. $O(n d^2)$ trade-off (cheaper when $n < d$, bottleneck when $n \gg d$).
2. **"Explain scaled dot-product attention and why we divide by $\sqrt{d_k}$."** Walk through $Q, K, V$ projections, dot-product similarity, variance growing to $d_k$ (SD $\sqrt{d_k}$), Softmax saturation killing $p_j(1 - p_j)$ gradients, row normalization, and weighted $V$ aggregation.
3. **"Why Multi-Head Attention and Positional Encoding?"** Single Softmax starves secondary clues $\to$ $h$ subspaces ($d_k = d_{\text{model}}/h$) + $W^O$ mixing. Pure attention is permutation-equivariant $\to$ add sinusoidal PE (bounded, zero params, extrapolates, linear offset rotation); contrast fixed vs. learned (BERT $512$-cap) and mention RoPE/ALiBi for long contexts.
4. **"Compare Encoder vs. Decoder blocks and the three attention variants."** Encoder ($2$ sublayers: Bidirectional Self-Attn + FFN) vs. Decoder ($3$ sublayers: Causal Masked Self-Attn + Cross-Attn + FFN), Pre-LN vs. Post-LN, LayerNorm vs. BatchNorm, and the Q/K/V routing table.
5. **"How do you implement and verify Multi-Head Attention in PyTorch?"** Mention fused projections, `embed_dim % num_heads == 0`, `(B, S, E) -> (B, H, S, d_k)` split, `masked_fill(..., -inf)`, `.contiguous()` before `.view`, `batch_first=True`, and `nn.MultiheadAttention` cross-checks.

## Common Traps to Avoid

- **Zeroing future weights *after* Softmax:** Always apply the $-\infty$ mask **before** Softmax; zeroing afterward corrupts the denominator so valid weights no longer sum to $1$.
- **Thinking more layers or heads fix missing word order:** Unencoded self-attention stays permutation-equivariant at *any* depth or head count—positional encoding is mandatory.
- **Confusing BatchNorm with LayerNorm (or head/value/mask terms):** LayerNorm normalizes *per token* across features, never across the batch. Keep attention heads distinct from CNN classification heads, and causal masks distinct from padding masks.
- **PyTorch lab polarity flip & autograd trap:** Custom `torch.tril` masks use `1 = attend, 0 = block`, whereas `nn.MultiheadAttention`'s boolean `attn_mask` (`torch.triu(..., diagonal=1).bool()`) uses **`True = block`**. Also call `.detach().item()` instead of `float(...)` on tensors tracking gradients to avoid warnings.
