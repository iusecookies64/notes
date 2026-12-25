> [!info] Beginner-Friendly Lean Notes
> **What This Week Answers:** Why did AI abandon step-by-step sequence models (RNNs/LSTMs), and how does the **Transformer** let every word look at every other word at once so modern AI can scale to billions of parameters?
> **Read Time:** ~9 min | **Full Detailed Notes:** [Open Original Note](<../../Trimester 4/Deep Learning/Week 5 - Transformers and Attention Architecture.md>)

# The Big Picture: Deleting the Assembly Line

In Week 4, adding attention helped an **RNN** (Recurrent Neural Network — a model that reads text one word at a time) stop cramming a whole sentence into a single summary box. Yet RNNs still worked like a **single-file assembly line**: Word 10 could not be processed until Word 9 finished. Meanwhile, modern **GPUs** (Graphics Processing Units — chips built to do thousands of math calculations at the exact same time) sat mostly idle waiting!

In 2017, Vaswani et al. (*"Attention Is All You Need"*) threw out recurrence completely and built the **Transformer**. Instead of passing a baton from word to word, every word talks directly to every other word in parallel.

```mermaid
flowchart LR
    A["5.1 Self-Attention (Q, K, V)"] --> B["5.2 Multi-Head + Position Order"]
    B --> C["5.3 Encoder & Decoder Blocks"]
    C --> D["5.4 Full Transformer + Training"]
    D --> E["5.5 PyTorch Lab (From Scratch)"]
```

---

# 5.1 Introduction to Transformers and Self-Attention

## Why RNNs Hit the "Crisis of Scale"

Before 2017, text models relied on **RNNs**, **LSTMs** (Long Short-Term Memory — heavier gates for long-distance context), and **GRUs** (Gated Recurrent Units — a leaner, faster alternative). Stepping strictly along $t = 1, \dots, T$ created three fatal limits:

1. **Fading Memory (Long-Range Signal Degradation):** Information from Word 1 had to survive passing through every intermediate step $h_1 \to \dots \to h_T$, getting blurry across long paragraphs.
2. **Vanishing Gradients Through Time:** During **BPTT** (Backpropagation Through Time — sending error signals backward step-by-step to update weights), multiplying small numbers across $T$ steps shrinks early error signals to almost zero, so the model stops learning distant links.
3. **The Crisis of Scale:** GPUs and **TPUs** (Tensor Processing Units — Google's AI chips) are built for huge parallel matrix multiplications (**GEMM** — General Matrix Multiply). Because $h_t$ depends on $h_{t-1}$, RNNs cannot parallelize across a sentence, making web-scale training painfully slow.

## The Transformer Shift: Global Self-Attention

The Transformer replaces step-by-step reading with **global self-attention** (also called *intra-attention* — every token in a sentence compares itself directly to every other token in the *same* sentence in one parallel matrix operation). Unlike Week 4's RNN attention (where a decoder looked back at a sequential encoder), self-attention needs **no recurrence at all**. The maximum distance between any two words shrinks from $O(n)$ steps to **$O(1)$** (one single hop!).

> [!warning] The Quadratic Cost Trade-Off ($O(n^2 d)$ vs. $O(n d^2)$)
> Comparing every word to every other word in a sequence of length $n$ with vector width $d$ creates an $n \times n$ score grid, costing **$O(n^2 d)$** time and memory versus **$O(n d^2)$** for an RNN.
> - On normal sentences ($n < d$), self-attention is both **faster and fully parallel**.
> - On huge documents ($n \gg d$), the $n^2$ grid explodes in memory (solved in Week 6!).

Three design pillars make Transformers scale cleanly: **(1) Multi-Head Attention** (many viewpoints at once), **(2) Positional Encoding** (injecting word order), and **(3) Residual "Add & Norm" Blocks** (keeping deep stacks stable, extending Week 3's ResNets).

That single repeating block (`Attention -> Add & Norm -> FFN -> Add & Norm`) revolutionized all of AI:

| Model / System | Type & Era | Why It Mattered |
| :--- | :--- | :--- |
| **BERT** | 2018 (Encoder-only) | Read text in both directions; broke records on $11$ NLP benchmarks and started the **pre-train then fine-tune** era. |
| **GPT-2 / GPT-3** | Post-2018 (Decoder-only) | *Generative Pre-trained Transformer* (yes, GPT *is* a Transformer!) — unlocked few-shot learning at scale. |
| **T5** | Encoder–Decoder | Unified translation, summarization, and Q&A into one text-to-text format. |
| **Vision Transformer (ViT)** | 2020 (Vision) | Applied self-attention directly to image patches, rivaling CNNs. |
| **AlphaFold 2** | 2021 (Biology) | Used Transformer attention to solve the $50$-year-old protein folding problem. |
| **Codex & Multimodal AI** | Modern Frontier | Extended the exact same engine to programming code, images, audio, and video. |

## How Self-Attention Works: Query, Key, and Value

Word meaning depends on context: *"bank"* means money in *"deposited cash at the bank"* and mud in *"grassy bank of the river"*; in *"The cat sat on the mat because it was tired"*, `"it"` points to `"cat"`.

First, text is split into **tokens** (words, word pieces, or punctuation) and converted via a lookup table into **embeddings** (lists of numbers capturing meaning, like Word2Vec) stacked into a matrix $X \in \mathbb{R}^{n \times d_{\text{model}}}$.

Think of self-attention like searching a library. Each token plays **three different roles**, so we multiply $X$ by **three separate learned weight matrices** ($W_Q, W_K, W_V$) instead of reusing raw $X$:

$$
Q = X W_Q, \qquad K = X W_K, \qquad V = X W_V
$$

- **Query ($Q \in \mathbb{R}^{n \times d_k}$):** What context this token is *looking for* (your search bar text).
- **Key ($K \in \mathbb{R}^{n \times d_k}$):** What tags/clues each token *advertises* (the book titles on the shelf).
- **Value ($V \in \mathbb{R}^{n \times d_v}$):** The actual *information content* copied out when matched (the pages inside the book).

> [!note] Watch for Overloaded Terms
> - **Self-Attention vs. Cross-Attention vs. Week 4 RNN Attention:** In **self-attention**, $Q, K, V$ all come from the *same* sequence. Later in `5.3`, **masked self-attention** hides future words, and **cross-attention** takes $Q$ from the decoder and $K, V$ from the encoder.
> - **Value ($V$):** Here $V$ is a feature matrix of token content—NOT a single number or a Reinforcement Learning value function $V(s)$.

## Scaled Dot-Product Attention (and Why We Divide by $\sqrt{d_k}$)

$$
\text{Attention}(Q, K, V) = \text{softmax}\!\left(\frac{Q K^\top}{\sqrt{d_k}}\right) V
$$

It runs in **4 clean steps**:
1. **Score similarity ($Q K^\top$):** Take the **dot product** (multiplying matching numbers and adding them up) between every Query $q_i$ and every Key $k_j$, creating an $n \times n$ grid of raw scores (**logits**).
2. **Scale down ($\div \sqrt{d_k}$):** Why? If numbers in $q_i$ and $k_j$ each have mean $0$ and variance $1$, adding $d_k$ products together gives variance $d_k$ (standard deviation $\sqrt{d_k}$). At $d_k = 512$, raw scores swing around $\pm 22.6$! Huge numbers like `[25, 0, -15]` make **Softmax** (the function turning raw scores into percentages) saturate to `[1.0000, 0.0000, 0.0000]`, where gradients shrink to zero and learning stalls. Dividing by $\sqrt{d_k}$ resets variance neatly back to $1$!
3. **Turn into weights (Row-wise Softmax):** Converts each token's row into positive attention weights $\alpha_{i,j} \in [0, 1]$ summing to $100\%$.
4. **Blend Values ($\times V$):** Each token's new output is a weighted mix of Value vectors ($\text{out}_i = \sum_j \alpha_{i,j} v_j$). If `"it"` puts $82\%$ weight on `"cat"`, $82\%$ of `"it"`'s new vector comes from `"cat"`!

*Quick 5-Token Trace (`"How"`, `"are"`, `"you"`, `"doing"`, `"?"`):* Look up $5$ embeddings ($X \in \mathbb{R}^{5 \times d_{\text{model}}}$) $\to$ project into $Q, K, V$ $\to$ compute $5 \times 5$ scaled scores $Q K^\top / \sqrt{d_k}$ $\to$ apply row-wise Softmax ($5 \times 5$ weights summing to $1$ per row) $\to$ multiply by $V$ to get $5$ context-aware vectors!

---

# 5.2 Multi-Head Attention and Positional Encoding

Single-head attention has two blind spots: (1) one spotlight can only focus well on one relationship at a time, and (2) pure attention has zero sense of word order.

## Multi-Head Attention (Many Spotlights at Once)

In *"The cat sat on the warm mat because it was tired"*, understanding `"it"` requires tracking grammar (`"was"`), who `"it"` refers to (`"cat"`), and its state (`"tired"`) simultaneously. Because one Softmax row must sum to $1$, a strong match hogs most of the weight and starves other clues.

**Multi-Head Attention** runs $h$ parallel attention **heads** (independent lower-dimensional subspaces, NOT to be confused with a CNN's final *classification head*!). In the original 2017 paper ($d_{\text{model}} = 512$, $h = 8$), each head gets width $d_k = d_v = 512 / 8 = 64$, so total compute stays roughly the **same** as one big head while heads specialize in syntax, pronouns, or broad meaning!

$$
\text{head}_i = \text{Attention}\!\left(Q W_i^Q,\, K W_i^K,\, V W_i^V\right), \qquad \text{MultiHead}(Q, K, V) = \text{Concat}(\text{head}_1, \dots, \text{head}_h)\, W^O
$$

**The 4 stages:** `(1) Parallel projections` $\to$ `(2) Parallel scaled dot-product attention` $\to$ `(3) Concatenate` (glue all $h$ outputs side-by-side back to width $d_{\text{model}}$) $\to$ `(4) Multiply by output matrix` $W^O$. **Why is $W^O$ essential?** Without it, each head's findings stay trapped in separate columns; $W^O$ mixes insights from all $h$ heads together!

*(Cross-domain reach: Multi-head attention powers **NLP** [BERT, GPT, T5], **Vision** [ViT patches], **Biology** [AlphaFold 2 amino-acid links], and **Multimodal AI** [CLIP, Flamingo linking text & images via cross-attention].)*

## Positional Encoding (Teaching Order Without Recurrence)

Pure self-attention only compares word vectors, never their slot numbers. It is **permutation-equivariant** (**symmetry blindness** — like a "bag of words"): *"The dog chased the cat"* and *"The cat chased the dog"* produce the **exact same word vectors**, merely shuffled!

> [!warning] Depth Cannot Fix Missing Order
> Stacking 100 layers or 64 heads still **cannot** detect word order if you forget positional encoding—every attention layer remains order-blind! Injecting order once at the bottom preserves it cleanly through any depth.

We inject a position stamp $\text{PE}_{\text{pos}} \in \mathbb{R}^{d_{\text{model}}}$ by **adding** it element-wise to the token embedding: $X_{\text{pos\_aware}} = X + \text{PE}$. *(Addition is preferred over concatenation so the vector width doesn't bloat; in high dimensions, learned $W^Q, W^K, W^V$ easily separate meaning from position.)*

Why not just add slot numbers `1, 2, 3...`? They grow huge and drown out embeddings. Why not `pos / length` in $[0, 1]$? Then the step size between adjacent words changes whenever sentence length changes!

Vaswani et al. (2017) solved this using **Sinusoidal Positional Encoding** (alternating sine and cosine waves of different speeds):

$$
\text{PE}_{(\text{pos},\, 2i)} = \sin\!\left(\frac{\text{pos}}{10000^{2i / d_{\text{model}}}}\right), \qquad \text{PE}_{(\text{pos},\, 2i+1)} = \cos\!\left(\frac{\text{pos}}{10000^{2i / d_{\text{model}}}}\right)
$$

- **Multi-scale waves:** Early dimensions wiggle fast (wavelength $\approx 6.3$ tokens, capturing nearby offsets); late dimensions crawl slowly (wavelength $\approx 62{,}832$ tokens, capturing macro position)—just like the hands of a clock!
- **4 big perks:** **(1) Zero extra parameters**, **(2) extrapolates** to lengths longer than training, **(3) bounded smoothly in $[-1, 1]$**, and **(4) linear relative-offset math** (thanks to trig angle-addition rules, shifting from `pos` to `pos + k` is a fixed $2 \times 2$ rotation depending *only* on distance $k$!).

| Feature | Fixed Sinusoidal Encoding | Learned Positional Embeddings |
| :--- | :--- | :--- |
| **Parameters** | Zero (fixed math formula) | Learns a vector for every slot $0 \dots L_{\max}-1$ |
| **Max Length** | Unbounded (extrapolates) | Strictly capped at training limit (e.g., BERT's $512$ tokens) |
| **Signal** | Clean built-in relative-distance math | Adapts purely to training data; weak extrapolation |
| **Used In** | Original 2017 Transformer | Early BERT and GPT models |

**Modern Long-Context Upgrades ($100{,}000+$ tokens):** Adding absolute positions at the input fades over huge documents, so modern LLMs inject **relative distance directly inside attention**:
- **Relative Position Encoding (Shaw et al.):** Adds pairwise offset $i - j$ into attention interactions.
- **RoPE (Rotary Position Embedding):** Rotates $Q$ and $K$ vectors by position angles so $q_i \cdot k_j$ depends purely on relative gap $i - j$ (used in **LLaMA / LLaMA 3, Gemma, Mistral, GPT-NeoX**).
- **ALiBi (Attention with Linear Biases):** Subtracts a simple distance penalty from raw $QK^\top$ scores (**BLOOM, MPT**).
- **YaRN & xPos:** Rescale rotary frequencies to stretch context past $100{,}000$ tokens.

---

# 5.3 Transformer Encoder and Decoder Blocks

## The Encoder Block (Deep Reader)

The original Transformer stacks $N = 6$ identical **Encoder blocks** to build layered meaning (local grammar in early blocks $\to$ deep semantics in upper blocks, powering **BERT**, **ViT**, and protein model **ESM-2**). Each block has **two sublayers** wrapped in **Add & Norm**:

1. **Multi-Head Self-Attention:** Mixes information *across* tokens.
2. **Position-Wise FFN (Feed-Forward Network):** Transforms *each token independently* through two nonlinear layers, expanding width $4\times$ (e.g., $512 \to 2048 \to 512$) using ReLU, GELU, or gated SwiGLU:
   $$
   \text{FFN}(x) = \phi(x W_1 + b_1)\, W_2 + b_2
   $$

### Residual Connections, LayerNorm, and Dropout

- **Residual Skip Connection (`Output = Sublayer(x) + x`):** Adds a direct shortcut around each sublayer (just like Week 3's ResNet). During backpropagation, its derivative adds a clean `+1`, creating an **unblocked gradient highway** and letting each layer make small refinements instead of rebuilding from scratch.
- **Layer Normalization (LayerNorm):** Stabilizes numbers by standardizing **across the $d_{\text{model}}$ features of each individual token**, then applying learned scale $\gamma$ and shift $\beta$:
  $$
  \text{LayerNorm}(x) = \gamma \odot \frac{x - \mu}{\sigma} + \beta
  $$
  *(Why NOT BatchNorm? **BatchNorm** averages across the mini-batch, which breaks on padded variable-length text and tiny LLM batches; LayerNorm treats every token independently!)*
- **Post-LN vs. Pre-LN:** Original 2017 Transformers used **Post-LN** ($\text{LN}(x + \text{Sublayer}(x))$), which gets unstable in super-deep networks. Modern $96+$-layer LLMs (GPT-3, LLaMA) use **Pre-LN** ($x + \text{Sublayer}(\text{LN}(x))$), keeping the main residual highway completely untouched!
- **Dropout ($p = 0.1$):** Randomly zeroes $10\%$ of values at **3 places** to prevent memorization: `(1)` after Embedding + PE, `(2)` after Attention output, and `(3)` after FFN output (before residual addition).

## The Decoder Block (Step-by-Step Writer)

The **Decoder** generates output **autoregressively** (one word at a time, feeding each new word back in as input until emitting `<EOS>` [End of Sequence]). *Example translating `"the cat sleeps"` to French:* feed `["<START>"]` $\to$ predict `"le"` $\to$ feed `["<START>", "le"]` $\to$ predict `"chat"` $\to$ feed `["<START>", "le", "chat"]` $\to$ predict `"dort"` $\to$ stop at `<EOS>`.

Each Decoder block has **three sublayers** (each with Add & Norm, using Pre-LN in very deep LLMs):

1. **Multi-Head Masked Self-Attention (Bottom):** During training, we feed the entire target sentence in parallel on the GPU. To stop position $i$ from cheating by peeking at future words ($j > i$), we add an upper-triangular **causal mask** setting future scores to **$-\infty$ BEFORE Softmax**.
   > [!warning] Why Mask BEFORE Softmax (Not Zero After)?
   > Suppose Token 1's raw scores are `[2.0, 1.0, 5.0]` where Token 3 (`5.0`) is in the future:
   > - **Right (before Softmax):** `[2.0, 1.0, -inf]` $\to$ Softmax gives **`[0.73, 0.27, 0.00]`** (since $e^{-\infty} = 0$, valid past weights sum cleanly to **$1.00$**!).
   > - **Wrong (zero after Softmax):** Softmax first gives `[0.05, 0.02, 0.93]`, then zeroing leaves `[0.05, 0.02, 0.00]` — broken weights that don't sum to $1$!
   >
   > *(Note: **Causal mask** blocks future words $j > i$; **Padding mask** blocks dummy `<PAD>` filler slots in short sentences—both use the same pre-softmax $-\infty$ trick!)*
2. **Multi-Head Cross-Attention (Middle):** Bridges decoder and encoder! **Queries ($Q$)** come from the decoder (asking *"what source word do I need next?"*), while **Keys ($K$) and Values ($V$)** come from the final **encoder memory**.
3. **Position-Wise FFN (Top):** Nonlinear per-token processor; in deep decoder stacks, FFNs also act like **key–value factual memory stores**.

**Final Output Head:** After $N$ decoder blocks, a Linear layer projects $d_{\text{model}}$ to raw scores across the whole vocabulary ($30{,}000\text{--}50{,}000$ words) $\to$ Softmax turns them into probabilities $\to$ pick a word via **Greedy Decoding** (always pick highest %, fast but repetitive), **Temperature ($T$)** (divide logits by $T$ before Softmax: $T < 1$ focused, $T > 1$ creative), or **Top-$k$** (sample only from the top $k$ words).

---

# 5.4 Complete Transformer Architecture & Training

Put $N = 6$ Encoder blocks and $N = 6$ Decoder blocks together:
- **Encoder stack** reads the whole source sentence once and outputs contextual **encoder memory**.
- **Decoder stack** trains in parallel using **teacher forcing** (feeding the true target sequence **shifted right** by one slot—e.g., feed `["<START>", "le", "chat", "dort"]` to predict `["le", "chat", "dort", "<EOS>"]` all at once!).

## Unified Q–K–V Routing Table (Same Engine, 3 Wiring Modes!)

| Attention Variant | Where It Sits | Source of $Q$ | Source of $K$ & $V$ | Masking | Job |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Bidirectional Self-Attention** | Encoder | Encoder input | Same encoder input | Padding only | Full global context across source text |
| **Masked Self-Attention** | Decoder (sublayer 1) | Target input | Same target input | **Causal** ($-\infty$ future) | Past target context without peeking ahead |
| **Cross-Attention** | Decoder (sublayer 2) | Decoder states | Final **Encoder** output | Source padding only | Aligns translation/output with source meaning |

Because causal masking guarantees every step $t$ only sees $\le t$, one single GPU forward pass computes **Cross-Entropy Loss** ($-\log \hat{p}_t(y_t^*)$ — punishing low probability on the true word) for *every* target word simultaneously! Together with Pre-LN stability, this parallel training unlocks smooth **scaling laws** as data, parameters, and compute grow.

> [!note] Industry Reality Check: Transformers Aren't Always Needed!
> Even though $\text{ML} \to \text{Deep Learning} \to \text{Transformers}$ powers modern Generative and Agentic AI, **classical ML** is still preferred for narrow, structured tabular tasks (like bank fraud detection) where giant LLMs add cost and latency without beating specialized models.

---

# 5.5 PyTorch Lab Takeaways (From Scratch vs. Built-In)

In `Module_5_EL_.ipynb`, we build `scaled_dot_product_attention`, `SelfAttention`, and `MultiHeadAttention` from scratch and cross-check against `torch.nn.MultiheadAttention`:

1. **Shape-agnostic attention:** Using `Q.size(-1)` for $d_k$ and `K.transpose(-2, -1)` lets the exact same function handle both 3D `(batch, seq, d_k)` and 4D `(batch, heads, seq, d_k)` tensors; `.masked_fill(mask == 0, float("-inf"))` applies masking cleanly.
2. **Fused Multi-Head trick:** Instead of looping over $h$ separate `nn.Linear` layers, use one `nn.Linear(embed_dim, embed_dim)` (checking `embed_dim % num_heads == 0`), split heads via `.view(B, -1, H, d_k).transpose(1, 2)` $\to$ `(B, H, S, d_k)`, run batched attention, then glue back via `.transpose(1, 2).contiguous().view(B, -1, embed_dim)` before `W_o`. *(Why `.contiguous()`? Transposing scrambles memory layout, and `.view()` requires contiguous memory!)*
3. **Self-Attention & Cross-Attention in one class:** Passing `forward(query, key, value, mask)` handles self-attention (`x, x, x`) AND cross-attention (`dec, enc, enc`).
4. **Verified invariants:** Row weights always sum to $1.0$ (`torch.allclose`); causal-masked weights have strictly `0.0000` above the diagonal (`(2, 10, 64)` shapes match `nn.MultiheadAttention`!).

> [!warning] Three Classic PyTorch Implementation Traps
> 1. **`batch_first=True`:** PyTorch's built-in `nn.MultiheadAttention` historically defaults to `(seq, batch, embed)`; pass `batch_first=True` to match `(B, S, E)`.
> 2. **Opposite Mask Conventions:** Custom code used `1 = attend, 0 = block` (`torch.tril`), while `nn.MultiheadAttention` expects boolean `True = block` (`torch.triu(..., diagonal=1).bool()`).
> 3. **Detaching Scalars:** Calling `float(tensor)` on a gradient-tracked tensor triggers a PyTorch warning—use `tensor.detach().item()` instead!

---

# Quick Exam Cheat Sheet

## Plain-English Word List

| Term | Simple Meaning |
| :--- | :--- |
| **Crisis of Scale** | RNNs read one word at a time, leaving parallel GPUs sitting idle on web-scale data. |
| **Self-Attention** | Every token in a sentence directly scores and blends info from every other token in $O(1)$ hops. |
| **Query / Key / Value ($Q, K, V$)** | What a token searches for ($Q$), what tag it advertises ($K$), and the content it shares ($V$). |
| **Scaling Factor ($\sqrt{d_k}$)** | Divides raw dot products so variance stays $1$, preventing Softmax from flattening gradients to zero. |
| **Multi-Head Attention** | Splits embeddings into $h$ parallel subspaces so heads track syntax, pronouns, and meaning at once. |
| **Permutation-Equivariant** | Order-blind ("symmetry blindness")—shuffling words yields the same vectors just shuffled! |
| **Sinusoidal PE / RoPE / ALiBi** | Fixed wave stamps for order (2017) / rotating $Q, K$ for long context / distance penalties on scores. |
| **Residual Skip + LayerNorm** | Shortcut `x + Sublayer(x)` for gradient flow + per-token standardization (works on variable-length text). |
| **Post-LN vs. Pre-LN** | Normalizing after addition (2017) vs. before sublayer (modern deep LLMs—cleaner gradient highway). |
| **Position-Wise FFN** | Two-layer nonlinear MLP applied to each token individually ($4\times$ expand & shrink); stores facts in decoders. |
| **Causal Mask vs. Padding Mask** | Blocks future words ($j > i$) during decoding vs. blocks dummy `<PAD>` tokens—both use $-\infty$ pre-softmax. |
| **Cross-Attention** | Decoder's $Q$ queries the Encoder's $K$ and $V$ memory to align output with source text. |
| **Teacher Forcing (Shifted Right)** | Feeding ground-truth target words shifted by 1 slot so all decoder steps train in parallel on GPUs. |

## How to Answer Typical Subjective Exam Questions

1. **"Why did Transformers replace RNNs/LSTMs, and what is the main trade-off?"** — Explain RNNs' 3 limits: long-range memory fade, vanishing gradients via BPTT, and the **Crisis of Scale** (sequential $h_t$ waiting on $h_{t-1}$ wastes GPU GEMM parallelism). Transformers use global self-attention with **$O(1)$ path length** and full parallelism. State the trade-off: **$O(n^2 d)$** vs. RNN's $O(n d^2)$ (great when $n < d$, expensive on super-long contexts $n \gg d$).
2. **"Explain Scaled Dot-Product Attention and prove why dividing by $\sqrt{d_k}$ is necessary."** — Write $\text{Attention}(Q,K,V) = \text{softmax}(QK^\top/\sqrt{d_k})V$. Explain $Q, K, V$ as separate projections from $X$. Show the variance math: unit-variance $q_i, k_j$ produce dot products with variance $d_k$ ($\text{SD} = \sqrt{d_k}$; at $512$, $\approx 22.6$). Huge logits saturate Softmax to one-hot distributions where gradients vanish; dividing by $\sqrt{d_k}$ restores unit variance.
3. **"Why do Transformers need both Multi-Head Attention and Positional Encoding?"** — A single Softmax row gets dominated by one link; **Multi-Head** splits $d_{\text{model}}$ into $h$ parallel subspaces (same compute!) to track syntax, coreference, and semantics at once, fused by $W^O$. Pure self-attention has **symmetry blindness** (*"dog chased cat"* vs. *"cat chased dog"*); neither extra layers nor heads fix it! Contrast fixed **Sinusoidal PE** (zero params, extrapolates, linear relative shift) vs. **Learned PE** (capped length like BERT's 512) and modern **RoPE / ALiBi**.
4. **"Compare the Encoder and Decoder blocks, and explain why causal masking must happen BEFORE Softmax."** — Encoder has 2 sublayers (bidirectional self-attention + FFN); Decoder has 3 (**masked** self-attention + **cross-attention** [$Q$ from decoder, $K,V$ from encoder] + FFN), all wrapped in Add & Norm (**Pre-LN** keeps the residual gradient highway clean in deep stacks, unlike 2017 **Post-LN**). Adding $-\infty$ *before* Softmax makes $e^{-\infty} = 0$ so valid past weights renormalize to $1.0$; zeroing *after* Softmax ruins the denominator and leaves unnormalized weights.
5. **"How do all three attention types differ inside a complete Encoder–Decoder Transformer?"** — Draw/describe the unified Q–K–V table: Encoder uses unmasked **bidirectional self-attention**; Decoder sublayer 1 uses **causal masked self-attention** (enabling parallel right-shifted teacher-forcing training with Cross-Entropy Loss); Decoder sublayer 2 uses **cross-attention** ($Q$ from decoder, $K, V$ from encoder memory).
