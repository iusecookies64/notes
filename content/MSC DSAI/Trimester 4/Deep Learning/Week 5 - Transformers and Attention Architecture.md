Week 4 left us on an unmistakable cliffhanger. Adding attention to a Seq2Seq network shattered the fixed-length context bottleneck by letting a decoder reach directly back to every encoder hidden state—yet the underlying recurrent engine still forced both encoder and decoder to chew through text strictly one token at a time. That left the massive matrix-multiplication (GEMM) parallel engines of modern GPUs from Week 1 sitting mostly idle and kept long-range gradient paths fragile.

Week 5 asks the bold question posed in the landmark 2017 paper *"Attention Is All You Need"*: what happens if we throw away recurrence altogether and let every token attend directly to every other token in parallel? Over the five sections below, we will assemble the **Transformer** architecture piece by piece like an engineering blueprint: starting with the core Query–Key–Value scaled dot-product attention primitive (`5.1`), expanding it with Multi-Head Attention and Positional Encoding so the model captures rich relationships and knows word order (`5.2`), wrapping attention inside residual-stabilized Encoder and Decoder blocks (`5.3`), wiring the full Encoder–Decoder Transformer together and examining how it trains at scale (`5.4`), and finally implementing and verifying the entire attention engine from scratch in PyTorch (`5.5`).

# 5.1 Introduction to Transformers and Self-Attention

Before modern generative AI systems such as ChatGPT or Claude could process a single prompt, deep learning hit a structural brick wall. For years, sequence modeling relied on Recurrent Neural Networks (RNNs) and their gated extensions from Week 4, which read text the way a human reads a book—strictly one token at a time. As training datasets expanded from curated benchmarks to web-scale corpora, that sequential habit stopped being a harmless inductive bias and became a fatal compute bottleneck. To see why the **Transformer** architecture completely reshaped artificial intelligence, let us first diagnose the exact architectural failure that forced the field to abandon recurrence.

## Limitations of Recurrent Neural Networks and the Crisis of Scale

In the pre-2017 era, sequential data was handled by Recurrent Neural Networks (RNNs) and their gated variants—Long Short-Term Memory (LSTM) networks for complex sequence tasks and Gated Recurrent Units (GRUs) for simpler, lighter-weight ones. As we saw in Week 4, these models march linearly through an input sequence one step at a time, maintaining an internal hidden state $h_t$ that acts as a running summary updated at every time step $t$ from the previous hidden state $h_{t-1}$ and the current token $x_t$.

That step-by-step recurrence inflicts two severe structural flaws:

1. **Long-Range Dependency Failure and Signal Degradation:** Because each hidden state depends directly on the one immediately before it, information from a token near the start of a long document can only reach a token near the end by surviving a relay race through every intermediate hidden state. An RNN may easily remember what happened $5$ steps back, yet lose track entirely of a crucial subject introduced $200$ steps earlier. Along that fragile chain of repeated matrix multiplications and nonlinearities, early signal fidelity decays rapidly. Although LSTMs and GRUs alleviated short-to-medium memory degradation using gating mechanisms, they remained fundamentally locked into word-by-word sequential updates.
2. **Vanishing Gradients Through Time:** During **Backpropagation Through Time (BPTT)**—the chain-rule pass that unrolls a recurrent network across time steps to compute weight updates—error gradients must flow backward through hundreds of sequential steps. Each step multiplies the gradient by recurrent weight matrices and activation derivatives; across long chains, those repeated products shrink exponentially toward zero, crippling the network's ability to connect distant causes and effects.

When the deep learning community scaled datasets up to web-size corpora, this sequential constraint triggered what we call the **Crisis of Scale**. Modern hardware accelerators—GPUs and TPUs—are engineered for massive data-level parallelism, capable of executing millions of floating-point matrix operations concurrently (the dense GEMM workloads we examined in Week 1). Yet because an RNN cannot even begin computing hidden state $h_t$ until $h_{t-1}$ finishes, the hardware is forced into serial execution along the sequence axis. Most of the chip's arithmetic capacity sits idle while training crawls along, making web-scale sequence modeling fundamentally impractical.

## The Transformer Paradigm Shift: Replacing Recurrence with Global Self-Attention

In 2017, Vaswani et al. broke through this wall in *"Attention Is All You Need"*. Their core insight was radical in its simplicity: discard recurrence entirely and replace step-by-step hidden-state passing with **global self-attention**—an operation that lets every token in a sequence compare itself against every other token simultaneously in a single batched matrix multiplication.

Notice the conceptual leap from Week 4's RNN attention. In Week 4, attention acted as a bridge on top of a slow recurrent backbone, letting a decoder state look back at encoder states. In a Transformer, **self-attention** (sometimes called *intra-attention*) removes the recurrent backbone completely and lets a sequence attend *to itself*. Instead of relaying information hop by hop across $200$ hidden states, any two tokens—whether sitting right next to each other or separated by ten pages—communicate directly in a single step. The maximum path length between any pair of tokens drops from $O(n)$ in an RNN (where $n$ is the sequence length) to a constant $O(1)$. Removing recurrence eliminates both the sequential compute bottleneck and the multi-step signal-degradation chain, unlocking massive parallelization across GPUs and TPUs.

> [!warning] The Quadratic Cost Trade-Off
> Global self-attention is not a free lunch. While it achieves constant $O(1)$ path length and full token-level parallelism, comparing every one of the $n$ tokens against all $n$ tokens using $d$-dimensional token vectors requires computing an $n \times n$ grid of pairwise interactions. That makes the attention step's computational complexity $O(n^2 d)$ (growing quadratically, $O(n^2)$, with sequence length $n$), in contrast to a recurrent layer's $O(n d^2)$ cost (linear in $n$, quadratic in hidden width $d$). For typical sentences where $n < d$, self-attention is both parallelizable *and* computationally cheaper than recurrence; for very long documents where $n \gg d$, however, the $O(n^2)$ memory and compute wall becomes the central scaling challenge—one we will tackle directly in Week 6.

To turn this global self-attention primitive into a deep, scalable architecture, the Transformer rests on three foundational pillars that we will unpack across this week:

- **Multi-Head Attention:** Rather than running a single attention calculation per layer, the model splits its internal representation into multiple parallel attention subspaces ("heads") so different heads can simultaneously track grammar, pronoun resolution, and long-range thematic structure.
- **Positional Encoding:** Because evaluating all tokens simultaneously makes pure self-attention blind to word order, deterministic sinusoidal waves are added to the input token vectors to stamp each token with its position—without reintroducing recurrence.
- **Massive Scalability:** Combining full token-level parallelism with clean, residual-stabilized gradient pathways enables Transformers to scale reliably across billions of parameters and web-scale corpora.

At a high level, the repeating rhythm of a Transformer block is strikingly clean: input token vectors pass through a multi-head attention sublayer followed by an **Add & Norm** step (a residual skip connection paired with normalization, echoing Week 3's ResNet intuition), then through a feed-forward sublayer followed by another Add & Norm step, and the architecture simply stacks that modular block across depth.

What began as a machine translation architecture rapidly became a universal backbone across artificial intelligence. As highlighted across the lectures and review session, Transformers first took over text (expanding the NLP domain previously dominated by RNNs and LSTMs) before unifying vision, biology, code, and multimodal systems:

| Model / System | Year / Lineage | Architectural Role & Breakthrough |
| :--- | :--- | :--- |
| **BERT** | 2018 (Encoder-only) | Bidirectional encoder that set state-of-the-art marks across $11$ NLP benchmarks and established the **pre-train then fine-tune** workflow. |
| **GPT-2 / GPT-3** | Post-2018 (Decoder-only) | Scaled Transformer decoders demonstrating emergent few-shot learning; *GPT* stands for *Generative Pre-trained Transformer*, meaning modern GPT systems are themselves Transformer models. |
| **T5** | Encoder–Decoder | Unified text-to-text Transformer powering translation, summarization, and question answering. |
| **Vision Transformer (ViT)** | 2020 (Vision) | Applied self-attention directly to flattened image patches, challenging long-standing CNN dominance in computer vision. |
| **AlphaFold 2** | 2021 (Structural Biology) | Leveraged Transformer attention mechanics to solve the $50$-year-old protein folding problem. |
| **Codex & Multimodal Models** | Modern Frontier | Extended the exact same attention backbone to code generation (Codex) and unified multimodal processing across text, images, audio, video, and code. |

With the architectural motivation clear, let us zoom in on the engine at the center of every model in that table: how does a Transformer actually compute self-attention?

## The Self-Attention Mechanism: Query, Key, and Value

Think about the word *"bank"* in two sentences: *"She deposited cash at the bank"* versus *"He sat on the grassy bank of the river."* The spelling is identical, yet the meaning shifts completely depending on neighboring words like *"deposited"* or *"river."* Or consider the sentence *"The cat sat on the mat because it was tired."* How does a model look at the whole sentence at once and figure out that *"it"* refers to *"the cat"* rather than *"the mat"*? It does so through **self-attention**, which lets every token dynamically score how relevant every other token in the same sequence is to its own meaning, and then pull information accordingly.

To make this concrete, picture searching a vast library for an answer. You do not read every book cover to cover. Instead, you bring a search **Query** (the specific question you are trying to answer—like *"it"* asking *"which singular animate noun in this sentence am I referring to?"*), scan it against the **Keys** (the index-card labels on every book advertising what that volume is about—like *"cat"* advertising *"singular animate noun, subject of the clause"*), and once you find the strongest matches, you pull out the **Values** (the actual rich semantic content inside those matched books—the meaning of *"cat"*—to blend into your understanding of *"it"*).

Before any matrix multiplication can run, raw text must be turned into numbers. Text is first split into discrete units called **tokens** (words, subwords, or punctuation marks). Drawing on classic NLP representation learning such as Word2Vec, each token is looked up in an embedding table and mapped to a dense numerical vector of length $d_{\text{model}}$ called an **embedding**—a continuous coordinate representation where semantically similar words live near each other in vector space. Stacking the embeddings of all $n$ tokens in our sequence row by row gives the input embedding matrix $X \in \mathbb{R}^{n \times d_{\text{model}}}$, where row $i$ is token $i$'s vector.

Inside self-attention, every single token plays all three library roles simultaneously: it asks a question (Query), advertises what it offers to other tokens (Key), and carries content to share when selected (Value). Why not just reuse the raw embedding matrix $X$ directly for all three roles? Because what a word *looks for* in its neighbors is rarely identical to what it *advertises* about itself or what semantic *content* it contributes when attended to. Instead, the Transformer projects $X$ through three separate trainable linear weight matrices—$W_Q$, $W_K$, and $W_V$—whose entries are learned end-to-end via backpropagation:

$$
Q = X W_Q, \qquad K = X W_K, \qquad V = X W_V
$$

Let us check the shapes and meaning of every matrix in those three projections:

- **Input Embedding Matrix ($X \in \mathbb{R}^{n \times d_{\text{model}}}$):** $n$ rows (one per token in the sequence) and $d_{\text{model}}$ columns (the model's embedding width).
- **Learned Projection Weights ($W_Q, W_K \in \mathbb{R}^{d_{\text{model}} \times d_k}$ and $W_V \in \mathbb{R}^{d_{\text{model}} \times d_v}$):** Trainable linear maps that rotate, compress, or re-weight the static token embeddings into three specialized spaces—where $d_k$ is the Query/Key vector dimension and $d_v$ is the Value vector dimension (often set equal, $d_k = d_v$).
- **Query Matrix ($Q \in \mathbb{R}^{n \times d_k}$):** Row $i$ ($q_i$) encodes token $i$'s active question asking which other tokens in the sequence are relevant to its current context.
- **Key Matrix ($K \in \mathbb{R}^{n \times d_k}$):** Row $j$ ($k_j$) encodes token $j$'s broadcasting label advertising the syntactic or semantic role it holds.
- **Value Matrix ($V \in \mathbb{R}^{n \times d_v}$):** Row $j$ ($v_j$) holds token $j$'s actual semantic content to be blended into the output whenever another token's Query matches token $j$'s Key.

> [!note] Watch for Overloaded Terms: "Self-Attention" and "Value"
> Two words here shift meaning across contexts in deep learning:
> - **Self-attention vs. Cross-attention vs. RNN attention:** In Week 4, attention always paired a *decoder* query with *encoder* states. Here in **self-attention**, $Q$, $K$, and $V$ all originate from the *same* sequence $X$. Later in Section `5.3`, we will see **masked (causal) self-attention** (still from the same sequence, but blocking future tokens) and **cross-attention** (where $Q$ comes from the decoder while $K$ and $V$ come from the encoder, directly generalizing Week 4's mechanism).
> - **Value ($V$):** In attention, a Value is a *retrieved content vector* produced by $X W_V$. Do not conflate it with a plain scalar value or with the *value function* $V(s)$ from reinforcement learning (expected future return), which you will encounter later in the course.

## Scaled Dot-Product Attention

Once we have computed $Q$, $K$, and $V$, how do we turn them into a single clean, parallelizable formula that scores every token pair and builds a context-aware output vector for every token? We compute **scaled dot-product attention**.

> [!abstract] Definition: Scaled Dot-Product Attention
> Given Query matrix $Q \in \mathbb{R}^{n \times d_k}$, Key matrix $K \in \mathbb{R}^{n \times d_k}$ (with query/key dimensionality $d_k$), and Value matrix $V \in \mathbb{R}^{n \times d_v}$, scaled dot-product attention is defined as:
> $$
> \text{Attention}(Q, K, V) = \text{softmax}\!\left(\frac{Q K^\top}{\sqrt{d_k}}\right) V
> $$

Every symbol in this single equation plays a precise geometric and numerical role. Let us trace the computation step by step from the inside out:

1. **Pairwise Similarity Scoring ($Q K^\top \in \mathbb{R}^{n \times n}$):** Multiplying $Q$ (shape $n \times d_k$) by the transpose $K^\top$ (shape $d_k \times n$) computes the dot product between every query vector $q_i$ and every key vector $k_j$ simultaneously:
   $$
   (Q K^\top)_{i,j} = q_i \cdot k_j = \sum_{r=1}^{d_k} q_{i,r}\, k_{j,r}
   $$
   Geometrically, the dot product measures alignment: if token $i$'s Query points in the same direction as token $j$'s Key, their dot product is large and positive; if they are orthogonal or opposed, the score is near zero or negative. Row $i$ of $Q K^\top$ therefore gives token $i$'s raw compatibility scores—often called **attention logits**—against all $n$ tokens in the sequence.

2. **Dimensional Scaling (Dividing by $\sqrt{d_k}$):** Why is the denominator $\sqrt{d_k}$ indispensable rather than cosmetic? Consider a quick statistical sanity check. Suppose the coordinates of $q_i$ and $k_j$ are independent random variables with mean $0$ and variance $1$. Each individual product term $q_{i,r} k_{j,r}$ also has mean $0$ and variance $1$. When we sum $d_k$ such terms in the dot product $q_i \cdot k_j$, the mean stays $0$, but the variances add up:
   $$
   \text{Var}(q_i \cdot k_j) = d_k \implies \text{SD}(q_i \cdot k_j) = \sqrt{d_k}
   $$
   Put concrete numbers on that: if $d_k = 4$, raw dot products fluctuate mildly around $\pm 2$; if $d_k = 512$, the variance explodes to $512$ and typical raw dot products swing wildly around $\pm 22.6$! Now imagine feeding a row of large raw scores like $[25,\, 0,\, -15]$ into Softmax:
   $$
   \text{softmax}([25,\, 0,\, -15]) \approx [1.0000,\; 1.4 \times 10^{-11},\; 4.2 \times 10^{-18}]
   $$
   The distribution collapses into an almost rigid one-hot spike. In that flat **saturation region**, the derivative of Softmax with respect to its inputs (which scales with $p_j(1 - p_j)$) vanishes toward zero, stalling backpropagation completely. Dividing the numerator $Q K^\top$ by $\sqrt{d_k}$ rescales the variance right back to unity:
   $$
   \text{Var}\!\left(\frac{q_i \cdot k_j}{\sqrt{d_k}}\right) = \frac{d_k}{(\sqrt{d_k})^2} = 1
   $$
   Regardless of how wide $d_k$ grows, the scores stay in a moderate numerical range where Softmax produces smooth probabilities and healthy gradients.

3. **Row-Wise Softmax Normalization ($\text{softmax}(\cdot) \in \mathbb{R}^{n \times n}$):** Applying Softmax independently across each row $i$ exponentiates every scaled logit and divides by the row sum:
   $$
   \alpha_{i,j} = \frac{\exp\!\left(\frac{q_i \cdot k_j}{\sqrt{d_k}}\right)}{\sum_{m=1}^{n} \exp\!\left(\frac{q_i \cdot k_m}{\sqrt{d_k}}\right)}
   $$
   Each row $i$ now forms a valid probability distribution—every attention weight $\alpha_{i,j} \in [0, 1]$ and $\sum_{j=1}^n \alpha_{i,j} = 1$. Tokens whose Keys strongly match token $i$'s Query receive high weights, while irrelevant tokens are smoothly suppressed toward $0$.

4. **Value Aggregation (Multiplying by $V \in \mathbb{R}^{n \times d_v}$):** Finally, multiplying the $n \times n$ attention-weight matrix by $V$ produces the output matrix of shape $n \times d_v$, where token $i$'s new context-aware representation is simply the weighted blend of all Value vectors across the sequence:
   $$
   \text{out}_i = \sum_{j=1}^{n} \alpha_{i,j}\, v_j
   $$
   If token $i$ is the pronoun *"it"* and $\alpha_{i,\text{cat}} = 0.82$, then $82\%$ of *"it"*'s updated vector is pulled directly from *"cat"*'s semantic Value vector!

> [!example] Example: Tracing Self-Attention on an Input Sequence
> Trace the complete forward data flow of single-head self-attention for the $5$-token input sequence: `"How"`, `"are"`, `"you"`, `"doing"`, `"?"`.

**Solution:**
Let us walk the $5$-token sequence through every matrix operation in order so the dimensions lock into place:
1. **Embedding Lookup:** Each of the $5$ discrete tokens (`"How"`, `"are"`, `"you"`, `"doing"`, `"?"`) is mapped to a dense $d_{\text{model}}$-dimensional embedding vector and stacked row-wise into the input embedding matrix $X \in \mathbb{R}^{5 \times d_{\text{model}}}$.
2. **Linear Projections:** The matrix $X$ is projected simultaneously through the three learned weight matrices $W_Q$, $W_K$, and $W_V$ to yield the Query matrix $Q = X W_Q$, Key matrix $K = X W_K$, and Value matrix $V = X W_V$, each containing $5$ rows (one per token).
3. **Scaled Similarity Matrix:** Computing $Q K^\top / \sqrt{d_k}$ multiplies a $5 \times d_k$ matrix by a $d_k \times 5$ matrix and divides every entry by $\sqrt{d_k}$, producing a $5 \times 5$ matrix of scaled similarity logits. Row $i$ records how strongly token $i$ aligns with each of the $5$ tokens in the sentence (for instance, row $4$ for `"doing"` scoring its affinity with `"How"`, `"are"`, `"you"`, `"doing"`, and `"?"`).
4. **Softmax Attention Map:** Applying row-wise Softmax converts each of the $5$ rows into a $5$-element probability distribution summing to $1$. The resulting $5 \times 5$ attention map explicitly reveals which tokens carry the highest weight when contextualizing each position.
5. **Context-Rich Hidden States:** Multiplying this $5 \times 5$ attention map by the Value matrix $V$ ($5 \times d_v$) outputs $5$ updated, context-aware hidden state vectors—each one a tailored weighted blend of semantic information gathered across the entire question. $\blacksquare$

Before we leave Section `5.1`, notice that two crucial extensions immediately grow out of this exact formula, and they will guide our next two sections. First, running scaled dot-product attention $h$ times in parallel across distinct learned subspaces produces **Multi-Head Attention**, allowing the model to track syntax, coreference (such as linking the pronoun `"it"` back to `"the cat"`), and long-range semantics all at once without increasing network depth. Second, in **autoregressive** generative models (models like the GPT family that generate text one token at a time from left to right), feeding an entire target sentence in parallel during training creates a cheating hazard: token $i$ could peek ahead at future token $i + 1$. **Masked Self-Attention** seals off this future-token leakage by applying an upper-triangular causal mask *before* Softmax that sets all future logits to $-\infty$; after Softmax, since $e^{-\infty} = 0$, every future position receives an attention weight of exactly $0$, forcing position $i$ to attend strictly to positions $0, 1, \dots, i$. Let us now unpack how Multi-Head Attention and Positional Encoding turn this single-head primitive into a genuinely order-aware, multi-perspective sequence engine.

---

# 5.2 Multi-Head Attention and Positional Encoding

Scaled dot-product attention solved the recurrence bottleneck and unlocked GPU parallelism, yet it immediately leaves us with two glaring architectural limitations. First, a single attention calculation behaves like a single spotlight—it struggles to track several overlapping linguistic relationships at the exact same time. Second, because self-attention compares every token against every other token simultaneously using only their content, it is completely blind to word order. In this section, we add two indispensable mechanisms—**Multi-Head Attention** and **Positional Encoding**—that solve both limitations while preserving full sequence-level parallelism.

## Multi-Head Attention

### The Bottleneck of Single-Head Attention

Human language stacks many independent relationships on top of the exact same words simultaneously: grammatical subject–verb agreement, pronoun coreference, local phrasing, and broad thematic topic all operate at once. Suppose a model reads *"The cat sat on the warm mat because it was tired."* To contextualize *"it"*, the model simultaneously wants to check grammar (linking *"it"* to the singular verb *"was"*), resolve coreference (linking *"it"* back to *"cat"*), and pull semantic tone (linking *"it"* to *"tired"*).

When a model runs only a single attention function over a sequence, it computes just one set of token-to-token weights per forward pass. Because Softmax normalizes every row into a single probability distribution summing to $1$, its exponential nature naturally concentrates probability mass sharply onto whichever single match has the highest dot product. Those peaked distributions force a zero-sum tug-of-war: focusing strongly on one dominant connection leaves secondary—but equally vital—relationships starved of weight. Single-head attention simply lacks the representational diversity required to model rich sequence structure.

### Architecture and Mathematical Formulation

The Transformer breaks this single-spotlight bottleneck by running $h$ independent attention functions in parallel—like assembling a panel of $h$ specialized readers who examine the exact same sentence simultaneously from different angles. Rather than forcing one giant attention map to capture every linguistic pattern over the full embedding width $d_{\text{model}}$, the architecture projects the input into $h$ smaller learned **subspaces** (lower-dimensional projections of the full vector space), each equipped with its own trainable Query, Key, and Value weight matrices.

> [!note] Watch for an Overloaded Term: "Head"
> In Week 2's Convolutional Neural Networks, a **classification head** meant a final dense layer bolted onto the *end* of a network to produce class predictions. Inside a Transformer's **Multi-Head Attention**, the word **head** means something completely different: it refers to one of $h$ parallel attention subspaces operating *inside every layer* simultaneously.

How does this stay computationally affordable? Suppose the model dimension is $d_{\text{model}} = 512$ and we choose $h = 8$ heads (the original Vaswani et al. configuration). Instead of running $8$ full-width $512$-dimensional attention layers (which would multiply compute by $8$), we divide the $512$ features evenly across the $8$ heads so each head works in a compact subspace of width $d_k = d_v = d_{\text{model}} / h = 512 / 8 = 64$. The total floating-point work stays roughly identical to a single full-width head, yet the network gains $8$ independent attention maps that never have to fight over a single Softmax budget.

In practice, these parallel heads naturally specialize during training: one head can track local syntax, subject–verb agreement, and phrase boundaries; a second head can act as a coreference specialist linking pronouns to distant nouns; and a third head can capture broad thematic or long-range semantic similarity. All perspectives are evaluated concurrently without interfering with one another.

> [!abstract] Definition: Multi-Head Attention
> For an input representation $X \in \mathbb{R}^{n \times d_{\text{model}}}$ (or, more generally, query, key, and value streams $Q, K, V$) and $h$ parallel attention heads, each head $i \in \{1, \dots, h\}$ projects the input via its own learned weight matrices $W_i^Q \in \mathbb{R}^{d_{\text{model}} \times d_k}$, $W_i^K \in \mathbb{R}^{d_{\text{model}} \times d_k}$, and $W_i^V \in \mathbb{R}^{d_{\text{model}} \times d_v}$ and computes scaled dot-product attention:
> $$
> \text{head}_i = \text{Attention}\!\left(X W_i^Q,\, X W_i^K,\, X W_i^V\right)
> $$
> The outputs of all $h$ heads are then horizontally concatenated and passed through a final learned linear projection $W^O \in \mathbb{R}^{(h \cdot d_v) \times d_{\text{model}}}$:
> $$
> \text{MultiHead}(Q, K, V) = \text{Concat}(\text{head}_1, \text{head}_2, \dots, \text{head}_h)\, W^O
> $$

Let us translate every piece of this formulation and trace the exact dimensions through the four stages of the Vaswani et al. Multi-Head Attention block diagram:

1. **Parallel Linear Projections ($W_i^Q, W_i^K, W_i^V$):** Each input stream ($Q$, $K$, and $V$—all equal to $X$ in self-attention, or coming from separate decoder and encoder streams in cross-attention) passes through $h$ distinct learned linear layers, projecting $d_{\text{model}}$-dimensional token vectors down into per-head query/key subspaces of dimension $d_k$ and value subspaces of dimension $d_v$.
2. **Parallel Scaled Dot-Product Attention ($\text{head}_i \in \mathbb{R}^{n \times d_v}$):** All $h$ heads simultaneously evaluate $\text{softmax}(Q_i K_i^\top / \sqrt{d_k}) V_i$. Inside each head $i$, dividing by $\sqrt{d_k}$ keeps scores out of Softmax saturation, row-wise Softmax acts as a smooth soft selector over keys, and multiplying by $V_i$ produces an $n \times d_v$ matrix of context-rich features tailored to head $i$'s specialty.
3. **Concatenation ($\text{Concat}(\dots) \in \mathbb{R}^{n \times (h \cdot d_v)}$):** The $h$ independent head outputs are gathered and glued side by side along the feature axis into a single wide matrix of width $h \cdot d_v$ (which equals $d_{\text{model}}$ under the standard choice $d_v = d_{\text{model}} / h$).
4. **Final Output Projection ($W^O \in \mathbb{R}^{(h \cdot d_v) \times d_{\text{model}}}$):** Why do we need one last linear multiplication after concatenation? Simply stacking heads side by side puts head $1$'s syntax features in the first $d_v$ columns, head $2$'s coreference features in the next $d_v$ columns, and so on—keeping their discoveries siloed in separate slices. Multiplying by the learned mixing matrix $W^O$ blends information *across* all $h$ heads, projecting the combined viewpoints back to $d_{\text{model}}$ as one cohesive representation for downstream layers.

### Cross-Domain Applications of Multi-Head Attention

Because multi-head attention models arbitrary pairwise relationships dynamically—unlike the fixed local receptive fields of Week 2's 2D convolutions—it has evolved into a universal relationship-modeling engine far beyond text:

| Domain | Representative Models | How Multi-Head Attention Is Used |
| :--- | :--- | :--- |
| **Natural Language Processing** | BERT, GPT, T5 | Tracks long-range syntax, semantics, and document-level context for translation, summarization, question answering, and generation. |
| **Computer Vision** | Vision Transformers (ViT) | Applies multi-head self-attention directly to flattened image patches for classification and detection without relying on traditional convolutional layers. |
| **Structural Biology** | AlphaFold 2 | Models complex spatial interactions between amino acids to solve protein folding and accelerate downstream drug discovery. |
| **Multimodal AI** | CLIP, Flamingo | Uses cross-attention to bridge text and image tokens, enabling joint reasoning across heterogeneous modalities (text, image, audio, video). |

With Multi-Head Attention in place, every token can now gather rich, multi-perspective context from across the entire sequence in parallel. Yet if we ran this layer on real language right now, it would still fail a basic preschool test—because it has no idea which word came first and which came last.

## Positional Encoding

### Order-Agnosticism and Symmetry Blindness

Consider two short sentences: *"The dog chased the cat"* and *"The cat chased the dog."* Any human recognizes immediately that they describe opposite events. To pure self-attention, however, these two sentences produce the exact same set of contextualized word vectors—just reordered.

Why does that happen? Look back at the scaled dot-product formula $\text{softmax}(Q K^\top / \sqrt{d_k}) V$. Every similarity score $q_i \cdot k_j$ depends *solely* on the numerical vectors of tokens $i$ and $j$, never on their indices $i$ or $j$ in the sequence. Mathematically, pure self-attention is **permutation-equivariant**: if you shuffle the input tokens into any order, the pairwise dot products and weighted sums for each word remain completely unchanged, and the outputs simply come out shuffled in the exact same way. Whether two words sit right next to each other or $500$ tokens apart makes zero mathematical difference. Unlike an RNN that implicitly encodes order by stepping strictly left-to-right, pure self-attention suffers from **symmetry blindness**—it treats an ordered sentence like an unordered **bag of words**.

> [!note] Can Increased Model Depth or More Attention Heads Compensate for Poor Positional Information?
> A common question (raised directly during the Week 5 Review session) is whether stacking more Transformer layers or adding more attention heads can compensate for weak or missing positional signals—or conversely, whether deep multi-head stacking might scramble positional order. The answer to both is **no**:
> - Positional encoding is a **fundamental prerequisite**, not an optional feature. Because every self-attention layer is permutation-equivariant, stacking $100$ of them or adding $64$ heads still leaves the entire network order-blind if positional information was never injected.
> - Because positional encodings are added into the embeddings *before* the sequence enters the stacked encoder/decoder blocks, increasing depth or adding parallel heads does not disturb the encoded sequence order.

### Sinusoidal Positional Encoding

How do we break symmetry blindness and tell the model where each token sits—without reintroducing slow sequential recurrence? The Transformer generates a unique numerical fingerprint vector $\text{PE}_{\text{pos}} \in \mathbb{R}^{d_{\text{model}}}$ for each sequence index $\text{pos}$ and adds it element-wise directly to that token's embedding vector:

$$
X_{\text{pos\_aware}} = X + \text{PE}
$$

Here $X \in \mathbb{R}^{n \times d_{\text{model}}}$ is the input token embedding matrix, $\text{PE} \in \mathbb{R}^{n \times d_{\text{model}}}$ is the matrix of positional fingerprint vectors (row $\text{pos}$ holding $\text{PE}_{\text{pos}}$), and $X_{\text{pos\_aware}} \in \mathbb{R}^{n \times d_{\text{model}}}$ is the resulting position-stamped input fed into the first Transformer block.

Wait—why **add** $\text{PE}$ to $X$ instead of **concatenating** them side by side? Concatenating a positional vector onto every embedding would widen the token vector beyond $d_{\text{model}}$, forcing every downstream weight matrix ($W^Q, W^K, W^V$, FFN layers) to grow larger and consume more memory. By keeping $\text{PE}_{\text{pos}}$ at the exact same dimension $d_{\text{model}}$ and using element-wise addition, we add zero extra layers, preserve full parallelism, and let the high-dimensional embedding space carry both semantic meaning ("what word is this?") and position ("where does it appear?") simultaneously so identical words at different positions carry distinct combined representations—which the learned $W^Q$, $W^K$, and $W^V$ projections readily disentangle.

Now comes the clever design question: what numbers should go inside $\text{PE}_{\text{pos}}$? A naive idea is to stamp token $1$ with $1$, token $2$ with $2$, and token $N$ with $N$. That fails immediately: for long sequences, raw integers grow unboundedly and swamp the small, learned word embeddings; and if you try rescaling indices into $[0, 1]$ by dividing by sequence length $N$, then the gap between adjacent words shifts wildly depending on whether a sentence has $5$ words or $500$ words. Vaswani et al. solved this elegantly by building each positional vector out of bounded sine and cosine waves spanning a geometric progression of frequencies.

> [!abstract] Definition: Sinusoidal Positional Encoding
> For token position index $\text{pos} \in \{0, 1, 2, \dots\}$ and embedding dimension index $2i$ (even) or $2i + 1$ (odd), with $i \in \{0, 1, \dots, d_{\text{model}}/2 - 1\}$ and model dimension $d_{\text{model}}$, the sinusoidal positional encoding is defined as:
> $$
> \begin{aligned}
> \text{PE}_{(\text{pos},\, 2i)} &= \sin\!\left(\frac{\text{pos}}{10000^{2i / d_{\text{model}}}}\right) \\
> \text{PE}_{(\text{pos},\, 2i+1)} &= \cos\!\left(\frac{\text{pos}}{10000^{2i / d_{\text{model}}}}\right)
> \end{aligned}
> $$

Let us decode every component of these two formulas so the geometry becomes intuitive:

- **Numerator ($\text{pos}$):** The token's integer position in the sequence ($0, 1, 2, \dots$).
- **Dimension indices ($2i$ and $2i + 1$):** Each pair of adjacent coordinates in the $d_{\text{model}}$-dimensional vector shares a single frequency indexed by $i$, placing a $\sin$ wave in the even slot ($2i$) and a $\cos$ wave in the neighboring odd slot ($2i + 1$).
- **Denominator ($10000^{2i / d_{\text{model}}}$):** A wavelength-scaling factor that grows geometrically with $i$ from $1$ (when $i = 0$) up to $10000$ (as $2i$ approaches $d_{\text{model}}$).

Picture this positional vector like the hands of a multi-hand clock (or the bits of a continuous binary counter). In the lower dimensions (small $i$), the denominator is close to $1$, so the wavelengths are short ($2\pi \approx 6.3$ tokens at $i = 0$) and the sine and cosine waves oscillate rapidly—like a fast second hand capturing fine-grained local offsets between adjacent words. In the higher dimensions (large $i$), the denominator approaches $10000$, so the wavelengths are enormous ($2\pi \cdot 10000 \approx 62{,}832$ tokens) and the waves drift slowly—like an hour hand tracking broad macro-position across a long document. Every position $\text{pos}$ thus gets a unique, bounded signature in $[-1, 1]^{d_{\text{model}}}$.

Even better, pairing $\sin$ and $\cos$ at each frequency $\omega_i = 1 / 10000^{2i / d_{\text{model}}}$ unlocks a neat linear-algebra property. By the standard trigonometric angle-addition identities, shifting any position $\text{pos}$ forward by a fixed offset $k$ corresponds to multiplying each $[\sin(\omega_i\,\text{pos}),\, \cos(\omega_i\,\text{pos})]^\top$ pair by a fixed $2 \times 2$ rotation matrix that depends *only* on the relative offset $k$—not on the absolute position $\text{pos}$.

Altogether, this sinusoidal formulation delivers four key mathematical advantages:

1. **Deterministic and Parameter-Free:** Values are computed algorithmically from closed-form functions, adding zero extra learnable parameters.
2. **Length Generalization:** Because sine and cosine waves are defined continuously for any integer index $\text{pos}$, the model can extrapolate to sequence lengths longer than those encountered during training.
3. **Continuous and Differentiable:** Smooth, bounded values in $[-1, 1]$ keep embeddings well-scaled and provide a gradient-friendly geometric space during backpropagation.
4. **Principled Relative-Distance Encoding:** Any shifted position $\text{pos} + k$ can be expressed as a fixed linear transformation of the encoding at $\text{pos}$, and the geometric relationship between any two positional signatures depends consistently on their separation $k$. This allows attention layers to learn to attend by relative offset (e.g., *"look two tokens to the left"*) rather than memorizing absolute positions alone.

### Fixed Sinusoidal vs. Learned Positional Embeddings

Instead of designing a closed-form wave formula, couldn't we simply let gradient descent *learn* a separate positional vector for every slot—just like a word embedding table? That alternative is called a **trainable (learned) positional embedding** table: each position index $0, 1, \dots, L_{\max} - 1$ gets a randomly initialized vector in $\mathbb{R}^{d_{\text{model}}}$ that is updated alongside the rest of the network during training. While fixed sinusoidal and learned positional embeddings benchmark comparably on fixed-length tasks, they carry distinct architectural trade-offs across four dimensions:

| Comparison Dimension | Fixed Sinusoidal Encoding | Trainable / Learned Positional Embeddings |
| :--- | :--- | :--- |
| **Parameters** | Zero parameter overhead (deterministic formula). | Adds a learnable parameter vector for every supported position index. |
| **Sequence Length** | Unbounded; naturally extrapolates beyond training lengths. | Strictly capped at the maximum length seen during training (e.g., BERT's classic $512$-token limit). |
| **Positional Signal** | Mathematically principled; consistent relative-distance structure across the entire sequence. | Empirically adapted to training-set distributions, without built-in extrapolation structure. |
| **Where Used** | Original Transformer (Vaswani et al., 2017). | Early BERT and GPT models optimizing fixed-length benchmarks. |

### Modern Positional Encoding Innovations for Long Contexts

Adding fixed positional vectors once at the input embedding layer worked remarkably well for sentences of a few hundred tokens, but as frontier Large Language Models pushed toward $100{,}000+$-token context windows, researchers discovered that absolute input-level encodings degrade over extreme distances. Modern architectures therefore inject **relative position** directly into the attention computations themselves:

- **Relative Position Encoding (Shaw et al.):** Injects pairwise token-separation distances directly into the attention mechanism (modifying key/value interactions by relative offset $i - j$) instead of relying solely on positional vectors added at the input embedding stage.
- **Rotary Position Embedding (RoPE):** Encodes position by geometrically rotating each token's Query and Key vectors in a complex vector space by an angle proportional to its position—so when $q_i$ and $k_j$ take a dot product, the result depends naturally on their relative angular difference $i - j$. RoPE is widely adopted in frontier models such as LLaMA / LLaMA 3, GPT-NeoX, Gemma, and Mistral.
- **ALiBi (Attention with Linear Biases):** Pioneered in models like BLOOM and MPT; skips modifying token embeddings altogether and instead subtracts a head-specific linear distance penalty directly from the raw $Q K^\top$ attention logits, softly biasing tokens to attend more strongly to nearby context while extrapolating cleanly to longer sequences.
- **YaRN and xPos:** Employ frequency-interpolation and scaling strategies on top of rotary encodings to stretch Transformer context windows past $100{,}000$ tokens (as in long-context Mistral variants) without losing long-range coherence.

Now that we can stamp every token with its position and let multiple attention heads gather rich context in parallel, a vital engineering challenge remains: how do we stack attention sublayers dozens of layers deep without activations exploding or gradients vanishing? That brings us to the two repeating architectural blueprints of the Transformer—the Encoder Block and the Decoder Block.

---

# 5.3 Transformer Encoder and Decoder Blocks

Stacking neural layers deeply has always been a high-wire act: without careful stabilization, activation magnitudes drift wildly or gradients vanish across depth, causing deep networks to stall or diverge during training. The Transformer solves this engineering problem with two tightly engineered, repeatable building blocks—the **Encoder Block** (designed to read and deeply understand an entire input sequence) and the **Decoder Block** (designed to generate an output sequence one token at a time)—by pairing multi-head attention with residual skip highways, Layer Normalization, and position-wise feed-forward networks.

## The Transformer Encoder Block

### Objective and Block Anatomy

The job of the **Transformer Encoder** is to transform a raw input sequence into deeply contextualized numerical representations (embeddings) by stacking $N$ identical encoder blocks on top of one another ($N = 6$ in the original Vaswani et al. architecture). Before entering the first block, raw token embeddings are summed with sinusoidal positional encodings as we saw in Section `5.2`. Every encoder block then processes all $n$ tokens in parallel through two core sublayers, each wrapped in an **Add & Norm** stabilization step:

1. **Multi-Head Self-Attention Sublayer:** Computes scaled dot-product attention across $h$ parallel heads simultaneously so every token gathers global syntactic, semantic, and positional context from every other token in the sequence.
2. **Position-Wise Feed-Forward Network (FFN) Sublayer:** Applies a rich non-linear feature transformation independently to each individual token representation.

Because every sublayer preserves the exact tensor width $d_{\text{model}}$, the output of block $1$ drops seamlessly into block $2$, block $2$ into block $3$, and so on all the way through block $N$.

### Residual Skip Connections and Layer Normalization (Add & Norm)

Why can Transformers be stacked dozens—or even nearly a hundred—layers deep without suffering from vanishing gradients? The secret lies in pairing **residual skip connections** (the exact same breakthrough idea that enabled deep ResNets in Week 3) with **Layer Normalization**.

In a **residual skip connection**, the original input vector $x$ entering a sublayer is added directly back to that sublayer's transformed output:

$$
\text{Output} = \text{Sublayer}(x) + x
$$

This simple addition delivers two huge optimization benefits. First, during backpropagation, differentiating $\text{Output}$ with respect to $x$ produces an identity term ($1$) alongside the sublayer's Jacobian—creating an unobstructed **gradient highway** so error signals can flow straight back to the earliest layers without shrinking exponentially. Second, the skip path reframes each sublayer's learning job: instead of trying to rebuild an entire token representation from scratch, each sublayer only needs to learn a small incremental *refinement* (the residual $\text{Sublayer}(x)$) on top of the already-useful representation $x$.

Right alongside residual addition sits **Layer Normalization**. As token vectors flow through repeated attention and feed-forward operations, activation magnitudes can drift—some coordinates exploding while others collapse near zero—which destabilizes gradient descent. Layer Normalization rescales activations cleanly at every sublayer.

> [!note] Watch for an Overloaded Term: LayerNorm vs. Week 2's BatchNorm
> In Week 2's CNNs, we stabilized activations with **Batch Normalization (BatchNorm)**, which computes the mean and variance *across all examples in a mini-batch* for each feature channel. That breaks down for sequence modeling: sentences have variable lengths (requiring padding), token statistics vary wildly across sequence positions, and large language models often train with small per-device batch sizes. **Layer Normalization (LayerNorm)** flips the normalization axis completely: it computes the mean $\mu$ and standard deviation $\sigma$ **independently for each individual token vector across its own $d_{\text{model}}$ hidden features**, with zero dependence on other tokens or other examples in the batch!

Concretely, for a single token activation vector $x = (x_1, x_2, \dots, x_{d_{\text{model}}}) \in \mathbb{R}^{d_{\text{model}}}$, LayerNorm first computes that token's own feature mean $\mu = \frac{1}{d_{\text{model}}} \sum_{j=1}^{d_{\text{model}}} x_j$ and feature standard deviation $\sigma = \sqrt{\frac{1}{d_{\text{model}}} \sum_{j=1}^{d_{\text{model}}} (x_j - \mu)^2 + \epsilon}$ (where $\epsilon > 0$ is a tiny constant preventing division by zero), then standardizes and rescales the vector.

> [!abstract] Definition: Layer Normalization
> For a token activation vector $x \in \mathbb{R}^{d_{\text{model}}}$ with per-token feature mean $\mu$ and standard deviation $\sigma$, Layer Normalization standardizes the vector and applies learned element-wise scale ($\gamma \in \mathbb{R}^{d_{\text{model}}}$) and shift ($\beta \in \mathbb{R}^{d_{\text{model}}}$) parameters:
> $$
> \text{LayerNorm}(x) = \gamma \odot \frac{x - \mu}{\sigma} + \beta
> $$

Here $\odot$ denotes element-wise (Hadamard) multiplication. Centering by $x - \mu$ and dividing by $\sigma$ forces each token's coordinates to mean $0$ and variance $1$, while learning $\gamma$ and $\beta$ ensures this standardization never handicaps expressiveness: if a downstream layer genuinely needs a particular feature to have a larger scale or a nonzero baseline, $\gamma$ and $\beta$ smoothly restore it while keeping optimization numerically well-behaved.

A subtle yet pivotal architectural evolution separates the original 2017 Transformer from modern ultra-deep LLMs regarding *where* Layer Normalization sits relative to the residual addition:

| Normalization Placement | Mathematical Form | Training Behavior & Usage |
| :--- | :--- | :--- |
| **Post-Layer Normalization (Post-LN)** | $\text{LayerNorm}\!\left(x + \text{Sublayer}(x)\right)$ | Used in the original 2017 Transformer. Normalizes *after* the residual addition, which works well for moderate depths but can leave gradients unstable in very deep stacks. |
| **Pre-Layer Normalization (Pre-LN)** | $x + \text{Sublayer}\!\left(\text{LayerNorm}(x)\right)$ | Standard in modern deep LLMs (e.g., GPT-3, LLaMA). Normalizes *before* entering the sublayer, preserving a clean residual highway and enabling stable training at depths of $96$ layers or more. |

Why does shifting LayerNorm inside the sublayer branch make such a dramatic difference at depth $96$? In Post-LN, even the skip connection must pass through a LayerNorm at every single block, slightly rescaling and distorting gradients at each hop. In Pre-LN, the identity shortcut $x \mapsto x + \dots$ runs completely untouched from the bottom layer to the top layer, giving gradients an uninterrupted expressway.

### Position-Wise Feed-Forward Network (FFN)

Notice what multi-head self-attention actually does to each token: it builds a *weighted linear blend* of Value vectors gathered from other positions. That mixes information **across tokens**, but it does not apply a rich non-linear transformation **across the feature dimensions** inside each token. That second job belongs to the **Position-Wise Feed-Forward Network (FFN)**.

Unlike attention, the FFN operates completely independently and identically on every token position in parallel—with zero cross-token interaction (hence *"position-wise"*). Structurally, it is a classic two-layer fully connected network with a non-linear activation function $\phi$ in between (such as ReLU, GELU, or modern gated variants like SwiGLU):

$$
\text{FFN}(x) = \phi(x W_1 + b_1)\, W_2 + b_2
$$

Let us check the dimensions of each parameter for a token vector $x \in \mathbb{R}^{d_{\text{model}}}$:
- The first linear layer ($W_1 \in \mathbb{R}^{d_{\text{model}} \times d_{\text{ff}}}$, bias $b_1 \in \mathbb{R}^{d_{\text{ff}}}$) **expands** the token's representation roughly fourfold to an inner hidden width $d_{\text{ff}} \approx 4\, d_{\text{model}}$ (for example, $512 \to 2048$ in the base Transformer), giving the non-linearity $\phi$ generous room to form complex feature combinations.
- The second linear layer ($W_2 \in \mathbb{R}^{d_{\text{ff}} \times d_{\text{model}}}$, bias $b_2 \in \mathbb{R}^{d_{\text{model}}}$) **compresses** that expanded representation right back down to $d_{\text{model}}$ so it can be added cleanly back onto the residual stream.

### Dropout Regularization and Hierarchical Stacking

To prevent overfitting on finite training corpora, Transformers apply **Dropout**—randomly zeroing out a fraction of activations during training (with a standard default drop probability of $p = 0.1$) so the network cannot over-rely on any single co-adapted pathway—at three strategic locations:

1. **Embedding + Positional Encoding Dropout:** Applied immediately after summing sinusoidal positional encodings with the base token embeddings, reducing memorization of raw positional signals.
2. **Attention Sublayer Dropout:** Applied to the output of each attention sublayer (before the residual addition), preventing over-reliance on specific token pairs.
3. **FFN Sublayer Dropout:** Applied after each feed-forward transformation, regularizing per-token feature refinement.

Stacking $N$ identical encoder blocks builds **hierarchical abstraction** across depth—much like early vs. deep layers in a CNN, except over sequences. Early encoder blocks tend to resolve local syntax, phrasing, and nearby dependencies, while deeper blocks synthesize abstract semantics, compositional structure, and multi-hop reasoning across distant tokens. Pre-trained deep encoder stacks serve as the foundational backbone for bidirectional understanding models like **BERT** (language), **Vision Transformers** (images), and scientific protein models such as **ESM-2**.

An encoder stack excels at reading a complete input and producing rich contextual representations—yet by itself, it cannot *write* a brand-new output sequence word by word. For generation tasks like translation or text completion, we need the encoder's counterpart: the Transformer Decoder Block.

## The Transformer Decoder Block

### Autoregressive Generation Pipeline

Whereas an encoder reads an entire input sequence all at once to build bidirectional representations, the **Transformer Decoder** drives **autoregressive generation**: it produces output text sequentially, one token at a time, where *"autoregressive"* literally means feeding each newly predicted token back into the model as part of the input for the next prediction. At every generation step, the decoder conditions its next-token prediction on two sources of information:

1. The history of all target tokens it has already generated so far, and
2. The global contextual memory vectors supplied by the encoder (in encoder–decoder architectures).

Each newly emitted token is appended to the partial target sequence and fed back into the decoder, looping step by step until the model predicts a special end-of-sequence (`<EOS>`) token.

> [!example] Example: Autoregressive Decoding Loop
> Trace how a Transformer decoder generates the French translation `"le chat dort"` step by step starting from a beginning-of-sequence start token `<START>`.

**Solution:**
Let us follow the target sequence as it grows one token per forward pass:
1. **Step 1:** The decoder receives the initial seed sequence `["<START>"]` alongside the encoder's contextualized source memory (say, for `"the cat sleeps"`) and predicts the first French token `"le"`.
2. **Step 2:** `"le"` is appended to the decoder input so the history becomes `["<START>", "le"]`; conditioned on both this partial French prefix and the encoder memory, the decoder predicts `"chat"`.
3. **Step 3:** `"chat"` is appended to form `["<START>", "le", "chat"]`, and the decoder predicts `"dort"`.
4. **Termination:** `"dort"` is fed back in (`["<START>", "le", "chat", "dort"]`), and the loop continues feeding each emitted token back as input until the decoder outputs the `<EOS>` token, signaling that the translation is complete. $\blacksquare$

### Three Sublayers of the Decoder Block

Notice the two-way tug-of-war the decoder must manage: it has to stay fluent and consistent with the target words it has *already* generated (without peeking at future words), *and* it has to stay faithful to the source sentence stored in the encoder. Consequently, each Transformer Decoder block contains **three** core sublayers (compared to two in the encoder), each wrapped by its own residual skip connection and Layer Normalization:

1. **Multi-Head Masked Self-Attention (Base Sublayer):** Why do we need masking here when inference already runs one token at a time? Because during *training*, we know the entire ground-truth target sentence in advance, so for GPU efficiency we feed the whole target sequence into the decoder *all at once in parallel*. Without intervention, token $i$ could peek ahead at token $i + 1$, making next-word prediction trivially easy during training and completely broken at inference time! **Masked self-attention** prevents this look-ahead leakage by applying an upper-triangular **causal mask** *before* Softmax that sets every future position ($j > i$) to $-\infty$.

   Why set blocked logits to $-\infty$ *before* Softmax rather than simply zeroing out future weights *after* Softmax? Consider a concrete $3$-token row where token $1$ (allowed to see tokens $0$ and $1$, blocked from future token $2$) has raw scaled logits $[2.0,\, 1.0,\, 5.0]$. Replacing the future logit $5.0$ with $-\infty$ *before* Softmax feeds $[2.0,\, 1.0,\, -\infty]$ into Softmax: since $e^{-\infty} = 0$, the future position receives an exact attention weight of $0$, and the full probability mass of $1.0$ distributes cleanly across the valid prefix ($[0.73,\, 0.27,\, 0.00]$). If instead you ran Softmax first and zeroed token $2$ afterward, that huge future logit $5.0$ would dominate Softmax's denominator—leaving $[0.05,\, 0.02,\, 0.00]$, which neither sums to $1$ nor prevents token $2$'s magnitude from distorting the weights on tokens $0$ and $1$! Pre-softmax $-\infty$ masking guarantees that position $i$ attends strictly to positions $0, 1, \dots, i$ with mathematically exact renormalization.

2. **Multi-Head Cross-Attention (Middle Sublayer):** This sublayer is the direct bridge between the encoder and the decoder—and the Transformer generalization of Week 4's Seq2Seq attention. Here, the exact same scaled dot-product engine runs, except the roles of $Q$, $K$, and $V$ split across the two halves of the architecture:
   - **Queries ($Q$)** come from the decoder's current hidden state (coming out of the masked self-attention sublayer), expressing *what source information the decoder needs next*.
   - **Keys ($K$)** and **Values ($V$)** come directly from the final output of the encoder stack, representing the source sequence's advertised labels and contextualized semantic content.

   For example, when translating `"the cat sleeps"` and having just produced `"le chat"`, the decoder's Query asks for the main verb, matches strongly against the encoder's Key for `"sleeps"`, and pulls `"sleeps"`'s Value straight into the decoder to help emit `"dort"`.

3. **Position-Wise Feed-Forward Network (Top Sublayer):** After fusing target history (via masked self-attention) with source context (via cross-attention), each token vector passes independently through the two-layer position-wise FFN—normalized, expanded roughly fourfold to $d_{\text{ff}}$ via ReLU or SwiGLU, projected back down to $d_{\text{model}}$, and combined via a residual connection and Layer Normalization. Interestingly, in deep decoder stacks, these position-wise FFN layers act effectively as a **key-value memory store** that encodes and recalls factual knowledge during generation.

> [!note] Watch for an Overloaded Term: "Masking" (Causal vs. Padding Masks)
> In Transformers, the word **mask** covers two distinct mechanisms that share the exact same pre-softmax $-\infty$ implementation:
> - A **causal (look-ahead) mask** enforces left-to-right causality inside a decoder's masked self-attention sublayer by blocking future positions ($j > i$).
> - A **padding mask** blocks artificial `<PAD>` filler tokens appended to shorter sequences in a mini-batch so real tokens never waste attention weight on empty padding slots (used in encoders and decoders alike).

### Deep Decoder Stability (Pre-LN vs. Post-LN)

Just as in the encoder, deep decoder stacks rely heavily on **Pre-Layer Normalization** paired with residual skip connections. While Post-LN normalizes only after adding the residual—risking unstable gradients in very deep stacks—Pre-LN normalizes before entering each sublayer and adds the residual last. Preserving that clean identity gradient highway across all three sublayers per block is what makes it feasible to train massive decoder stacks containing $96$ layers or more (as in GPT-3 and LLaMA).

### Output Projection, Softmax, and Decoding Strategies

After passing through all $N$ stacked decoder blocks, each position outputs a continuous $d_{\text{model}}$-dimensional hidden-state vector. How does that vector of floating-point numbers become a human-readable word? It passes through a three-step output pipeline:

1. **Linear Vocabulary Projection:** A final linear layer multiplies each hidden-state vector by an output weight matrix to produce a long vector of raw unnormalized scores (**logits**) whose length equals the model's entire vocabulary size—typically spanning $30{,}000$ to $50{,}000$ unique tokens.
2. **Softmax Probability Distribution:** Applying Softmax across the vocabulary dimension converts those raw logits into a valid probability distribution summing to $1$ over every possible next token in the vocabulary.
3. **Token Selection (Decoding):** Finally, a **decoding strategy** picks one concrete token from that probability distribution:
   - **Greedy Decoding:** Deterministically selects the single token with the highest probability ($\arg\max$) at every step—fast and predictable, though prone to repetitive or overly generic phrasing.
   - **Sampling Methods (Top-$k$ and Temperature Sampling):** Sample stochastically from the distribution to balance fluency and creative diversity. **Temperature sampling** divides the raw logits by a temperature hyperparameter $T > 0$ before Softmax (lower $T < 1$ sharpens high-probability peaks toward deterministic output; higher $T > 1$ flattens the distribution to encourage novelty), while **Top-$k$ sampling** restricts the draw strictly to the $k$ most probable candidate tokens so absurd long-tail words are never chosen.

Once selected, the chosen token is appended to the partial output sequence and fed back into the decoder to predict the subsequent token. With both the Encoder Block and Decoder Block fully engineered, let us now wire the two stacks together into the complete end-to-end Transformer architecture and examine how the entire machine trains in parallel at web scale.

---

# 5.4 Complete Transformer Architecture

Having engineered every component individually—from scaled dot-product scoring to multi-head subspaces, sinusoidal waves, residual LayerNorm highways, and position-wise FFNs—we can now snap the complete end-to-end **Transformer** together. Viewing the whole machine at once reveals a masterclass in modular, composable design—and makes immediately clear why its unified routing, parallel training objective, and predictable scaling laws turned it into the default engine of modern AI.

## End-to-End Encoder–Decoder Assembly

The full Transformer functions as a unified sequence-to-sequence architecture built from four composable pillars working in harmony:

1. **Sinusoidal Positional Encoding** to stamp sequence order directly onto both source and target token embeddings.
2. **Multi-Head Attention** to model diverse syntactic, semantic, and cross-sequence dependencies simultaneously across parallel subspaces.
3. **Residual Skip Connections and Layer Normalization** to stabilize activation scales and preserve unobstructed gradient flow across deep stacks.
4. **Position-Wise Feed-Forward Networks** to execute rich non-linear feature transformations independently at every token position.

In the original Vaswani et al. (2017) blueprint, the complete system pairs a stack of $N = 6$ identical **Encoder** layers on the left with a stack of $N = 6$ identical **Decoder** layers on the right:

- **Encoder Stack (Left Half):** Ingests the entire source sequence at once, looks up token embeddings, adds sinusoidal positional encodings, and passes the matrix in parallel through $N$ stacked encoder blocks—each pairing Multi-Head Self-Attention and a Position-Wise FFN with Add & Norm. What emerges from the top encoder layer is a deep, contextualized **encoder memory** representing every source token in light of the whole input sentence.
- **Decoder Stack (Right Half):** Processes the target sequence through embeddings plus sinusoidal positional encodings and feeds it through $N$ stacked decoder blocks—each running Masked Multi-Head Self-Attention, Cross-Attention (querying the final encoder memory's Keys and Values), and a Position-Wise FFN, each wrapped with Add & Norm—before a final Linear vocabulary projection and Softmax layer emit next-token probabilities.

Notice one subtle wiring detail on the decoder input: during *inference*, the decoder receives the tokens it has generated so far one by one; during *training*, the target sequence is **shifted right** by one position via **teacher forcing** (feeding the ground-truth prefix rather than the model's own potentially noisy guesses, just as in Week 4's Seq2Seq training—except now completely parallelized). Concretely, if the ground-truth French translation we want the decoder to predict is `["le", "chat", "dort", "<EOS>"]`, we prepend `<START>` and feed `["<START>", "le", "chat", "dort"]` into the decoder all at once. Position $0$ (`<START>`) then predicts `"le"`, position $1$ (`"le"`, seeing only `<START>, le`) predicts `"chat"`, position $2$ (`"chat"`, seeing only `<START>, le, chat`) predicts `"dort"`, and position $3$ predicts `<EOS>`—teaching all four steps simultaneously in a single parallel pass!

## Unified Q–K–V Attention Routing

Perhaps the single most elegant architectural insight of the Transformer is that all three attention sublayers across the entire encoder–decoder diagram execute the **exact same** scaled dot-product $Q$–$K$–$V$ operation. They differ purely in **where $Q$, $K$, and $V$ originate** and **whether a causal mask is applied**:

| Attention Variant | Location in Architecture | Source of $Q$ | Source of $K$ & $V$ | Masking | Functional Role |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Bidirectional Self-Attention** | Encoder block | Encoder layer input | Same encoder layer input | Unmasked (padding mask only if needed) | Builds full global context across the entire source sequence. |
| **Masked Self-Attention** | Decoder block (sublayer 1) | Decoder target input | Same decoder target input | Causal upper-triangular mask ($-\infty$ pre-softmax) | Captures past target context while preventing future-token leakage. |
| **Cross-Attention** | Decoder block (sublayer 2) | Decoder hidden states | Final Encoder output (memory) | Unmasked over source tokens | Aligns target generation with relevant source-side information. |

Notice how cleanly this unifies the whole blueprint: you do not need three separate attention algorithms—one single multi-head attention module (which we will code from scratch in Section `5.5`) powers every attention sublayer in the Transformer simply by changing which tensors you pass into `query`, `key`, `value`, and `mask`.

## Training Objectives, Parallel Loss Computation, and Scaling Laws

How is this complete encoder–decoder assembly trained end-to-end? Thanks to right-shifted teacher forcing paired with causal masking, position $t$ in the decoder mathematically depends *strictly* on target positions $0, \dots, t$ (and the encoder memory). Consequently, instead of running an agonizing sequential training loop like an RNN, the Transformer runs one single forward pass over the entire target sequence in parallel and produces next-token probability distributions $\hat{p}_t$ at every position $t$ simultaneously.

At each target position $t$, **Cross-Entropy Loss** measures how surprised the model is by the true ground-truth target token $y_t^*$—specifically $-\log \hat{p}_t(y_t^*)$, which approaches $0$ when the model assigns probability near $1$ to the right next word and spikes steeply when it assigns low probability. Averaging this loss across all target positions yields a clean scalar objective whose gradients flow simultaneously back through every decoder block, across the cross-attention bridge, and all the way down through every encoder block in parallel.

Because both forward propagation and Cross-Entropy Loss evaluation parallelize cleanly across all tokens on modern GPUs and TPUs—with Pre-LN residual highways keeping gradients healthy across depth—Transformers exhibit remarkably predictable **scaling laws**: smooth, dependable reductions in loss as we systematically increase training data volume, model parameter count, and compute budget. Those reliable scaling laws explain why the Transformer displaced RNNs and became the standard foundation across language modeling, computer vision, structural biology, and multimodal AI.

> [!note] Practical Industry Perspective: Transformers vs. Classical Machine Learning
> As discussed during the Week 5 Review Q&A, understanding the progression from **Machine Learning $\to$ Deep Learning $\to$ Transformers** is essential because Transformers underpin modern Generative AI and Agentic AI systems. At the same time, classical Machine Learning has not disappeared in industry: for highly specialized, narrowly scoped problems—such as bank fraud detection—organizations frequently retain targeted ML models, because generic LLMs can be overloaded with broad information and lack task-specific precision.

Diagrams and equations give us a clean mental blueprint of the Transformer, yet nothing locks the tensor geometry into muscle memory like writing the attention mechanism from first principles. Let us now open PyTorch and build scaled dot-product attention, single-head self-attention, multi-head attention, and causal masking completely from scratch—and verify every tensor shape and invariant against PyTorch's official implementation.

---

# 5.5 Experiential Learning: Implementing Self-Attention and Multi-Head Attention from Scratch in PyTorch

In the Week 5 Experiential Learning lab (`Module_5_EL_.ipynb`), we translate every piece of mathematical machinery from Sections `5.1`–`5.4`—scaled dot-product attention, single-head self-attention, multi-head attention, and causal masking—into clean, runnable PyTorch code built from first principles. As emphasized during the Week 5 Review walkthrough, feed-forward layers and off-the-shelf library wrappers are easy to drop in, whereas **attention is the heart of the Transformer**; coding it from scratch and validating it against PyTorch's reference `nn.MultiheadAttention` builds genuine architectural intuition rather than black-box package dependence.

## Problem Framing and Objectives

Replacing recurrence with self-attention delivers three immediate engineering wins that we can verify directly in code: **direct long-range connections** (single-step $O(1)$ reach between any two tokens), **full parallelism** (batched matrix multiplications processing all sequence positions simultaneously), and **interpretability** (explicit attention weight matrices revealing which tokens attend to which).

The notebook walks through six concrete objectives:

1. Implement **scaled dot-product attention** from scratch: $\text{softmax}(QK^\top / \sqrt{d_k}) V$, including optional masking.
2. Build a **single-head self-attention** module with learned $W_q, W_k, W_v, W_o$ linear projections.
3. Extend it to **multi-head attention**—splitting `embed_dim` into $h$ parallel heads, attending independently per head, concatenating, and applying a final linear projection.
4. Verify tensor shapes on dummy batches and confirm that attention weights form valid row-wise probability distributions.
5. Demonstrate **causal (look-ahead) masking** as required in autoregressive decoders.
6. Cross-check the from-scratch implementation against PyTorch's built-in `nn.MultiheadAttention`.

## Environment Setup

We fix PyTorch's random number generator seed (`torch.manual_seed(0)`) so every random weight initialization and dummy tensor is reproducible, and automatically detect whether a CUDA GPU is available (falling back cleanly to CPU when no GPU is attached):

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

Let us start with the foundational primitive from Section `5.1`. Our function accepts tensors `Q`, `K`, and `V` of shape `(batch, heads, seq_len, d_k)`—where the `heads` axis is optional, meaning the exact same 8 lines of code handle both 3D single-head tensors `(batch, seq_len, d_k)` and 4D multi-head tensors `(batch, heads, seq_len, d_k)`—plus an optional **broadcastable** `mask` tensor where `0` marks forbidden positions.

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

Let us unpack each PyTorch tensor idiom at work here so nothing feels opaque:
- `Q.size(-1)` reads the size of the *last* axis ($d_k = 16$), regardless of whether `Q` has $3$ dimensions or $4$.
- `K.transpose(-2, -1)` swaps *only* the final two axes—turning `(..., seq_k, d_k)` into `(..., d_k, seq_k)`—so `torch.matmul(Q, K.transpose(-2, -1))` performs batched matrix multiplication across all leading axes (`batch`, and `heads` if present) simultaneously, producing `(..., seq_q, seq_k)` scaled scores.
- `scores.masked_fill(mask == 0, float("-inf"))` returns a tensor where every entry whose corresponding mask value equals `0` is overwritten with $-\infty$ *before* `torch.softmax(scores, dim=-1)`. Applying Softmax along `dim=-1` (the key axis, i.e., across every query row) turns $-\infty$ into exact `0.0` while normalizing all permitted entries to sum to $1$.
- `torch.allclose(w.sum(-1), torch.ones(2, 5))` checks whether every query row's sum equals `1.0` within standard floating-point tolerance (using `allclose` rather than exact `==` because floating-point additions like `0.99999994` can differ from `1.0` in the last bit).

## Single-Head Self-Attention Module

Raw `scaled_dot_product_attention` has no trainable parameters of its own. Next, we wrap it inside a PyTorch `nn.Module` equipped with four learned linear projection layers (`nn.Linear(embed_dim, embed_dim)` implementing $W_q$, $W_k$, $W_v$, and $W_o$). Recall that in PyTorch, `nn.Linear` applies the learned weight matrix strictly to the *last* axis (`embed_dim`) independently for every batch item and every token position—transforming `(batch, seq_len, embed_dim)` inputs into outputs of the exact same shape:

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

Preserving the exact input-to-output shape `(2, 6, 32)` is what makes an attention sublayer plug straight into residual skip connections (`x + out`) and deep stacked Transformer blocks.

## Multi-Head Attention from Scratch

Now we upgrade single-head attention to $h$ parallel heads following the exact five-step pipeline from Section `5.2`: **project $\to$ reshape into heads $\to$ attend per head $\to$ concatenate $\to$ project**.

Before reading the code, notice a clever GPU optimization hidden inside `MultiHeadAttention.__init__`: instead of creating $h$ separate tiny `nn.Linear(embed_dim, d_k)` layers and running a slow Python `for`-loop over heads, we pack all $h$ heads' weight matrices side by side into one single `nn.Linear(embed_dim, embed_dim)` layer per stream (`W_q`, `W_k`, `W_v`). That computes all $h$ head projections in one fused matrix multiplication, after which we simply slice the output tensor into $h$ heads of width $d_k = \text{embed\_dim} / h$ (enforcing divisibility with `assert embed_dim % num_heads == 0`). Notice also that accepting three separate `query`, `key`, and `value` arguments lets this exact same class power both **self-attention** (`query = key = value = x`) and **cross-attention** (`query` from the decoder, `key = value` from the encoder memory), mirroring the unified routing table from Section `5.4`.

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

Let us trace a concrete tensor from our test run—batch size $B = 2$, sequence length $S = 10$, embedding width $E = 64$, and $H = 8$ heads ($d_k = 64 / 8 = 8$)—step by step through `_split_heads` and head recombination so every reshape is crystal clear:

1. **Split Embedding Axis (`view`):** After `self.W_q(query)` produces shape `(2, 10, 64)`, calling `.view(batch, -1, 8, 8)` (where `-1` tells PyTorch to infer the sequence length $10$ automatically) folds the $64$-wide feature axis into $8$ heads of width $8$, yielding `(2, 10, 8, 8)`—layout `(B, S, H, d_k)`. (PyTorch's `.view` reinterprets the existing contiguous memory with zero data copying; `.reshape` performs the same job while copying only if needed.)
2. **Swap Sequence and Head Axes (`transpose(1, 2)`):** Why not attend right away? Because `torch.matmul` multiplies the *last two axes*, which need to be `(S, d_k)`! Calling `.transpose(1, 2)` swaps axis `1` (`S`) and axis `2` (`H`) to give `(2, 8, 10, 8)`—layout `(B, H, S, d_k)`. Now `scaled_dot_product_attention` runs all $2 \times 8 = 16$ independent $10 \times 10$ attention matrices simultaneously in one batched call!
3. **Broadcast 2D Masks (`unsqueeze`):** If the caller passes a 2D mask of shape `(Sq, Sk)` such as `(10, 10)`, calling `mask.unsqueeze(0).unsqueeze(0)` inserts two length-$1$ leading axes to make `(1, 1, 10, 10)`. PyTorch's broadcasting rules then automatically stretch that single mask across all $B = 2$ batch items and all $H = 8$ heads without duplicating memory.
4. **Recombine / Concatenate Heads (`transpose` + `contiguous` + `view`):** Attention outputs `(2, 8, 10, 8)`. Calling `.transpose(1, 2)` restores `(2, 10, 8, 8)` (`(B, S, H, d_k)`). Because `.transpose()` merely changes tensor strides rather than physically rearranging bytes in RAM, we must call `.contiguous()` to pack the memory cleanly before `.view(batch, -1, self.embed_dim)` flattens `(8, 8)` back into `64`—producing `(2, 10, 64)` (`(B, S, E)`), which is the exact horizontal concatenation of all $8$ heads ready for `self.W_o(out)`.

## Causal (Look-Ahead) Masking Demonstration

To verify decoder-style autoregressive masking from Section `5.3`, we construct a lower-triangular binary mask using `torch.tril` ("triangle lower"), which preserves ones on and below the main diagonal and zeroes out everything strictly above it—matching our custom convention where `1` permits attention and `0` blocks future tokens ($j > i$):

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

Inspecting `attn[0, 0]` (batch item $0$, head $0$) confirms both invariants immediately: every strictly upper-triangular entry is an exact `0.0000` (zero future leakage), and within the permitted lower triangle, every row forms a clean probability distribution summing to $1$—starting at row $0$ (forced to put `1.0000` on itself) and progressively distributing focus across earlier tokens (such as $0.40$ and $0.34$ in row $2$, or $0.32$ in row $3$).

## Cross-Check Against PyTorch's `nn.MultiheadAttention`

Finally, we sanity-check our from-scratch `MultiHeadAttention` against PyTorch's built-in `nn.MultiheadAttention(..., batch_first=True)` on the identical input shape `(2, 10, 64)` with `embed_dim=64` and `num_heads=8`. Notice why `batch_first=True` matters: for historical reasons, PyTorch's built-in `nn.MultiheadAttention` defaults to `(seq_len, batch, embed_dim)` layout; passing `batch_first=True` aligns it with our standard `(B, S, E)` convention `(batch, seq_len, embed_dim)`. Because the two modules initialize their linear weight matrices with independent random numbers, their exact floating-point entries will differ, yet output tensor shapes and causal-masking invariants must match identically:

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

Look closely at `torch.triu(torch.ones(seq, seq), diagonal=1).bool()`: `torch.triu` ("triangle upper") with `diagonal=1` keeps ones strictly *above* the main diagonal (excluding the diagonal itself, since a token is allowed to attend to itself!) and `.bool()` converts `1`/`0` to `True`/`False`.

> [!warning] Mask Polarity and Autograd Warning
> - **Opposite Mask Conventions:** Our custom `scaled_dot_product_attention` uses `1 = attend, 0 = block` (`torch.tril`), whereas PyTorch's built-in `nn.MultiheadAttention` expects a boolean `attn_mask` with the exact opposite polarity, where `True = block` (`torch.triu(..., diagonal=1).bool()`). Mixing these up is one of the most common bugs in custom Transformer code!
> - **Detaching Before Scalar Conversion:** Because `w_masked` is tracked by PyTorch's automatic differentiation graph (notice `grad_fn=...` earlier), calling Python's `float(upper.sum())` directly on a gradient-tracking tensor emitted a harmless PyTorch `UserWarning` in the notebook; in production or logging code, always sever the autograd graph first via `upper.sum().detach().item()`.

## Summary of Tensor Shapes, Key Observations, and Practice Exercise

The table below consolidates every verified module configuration, tensor shape, and invariant checked across the lab:

| Experiment / Module | Configuration | Input Shape | Output Shape | Attention Weight Shape | Verified Property |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `scaled_dot_product_attention` | $d_k = 16$, unmasked | `(2, 5, 16)` | `(2, 5, 16)` | `(2, 5, 5)` | Each query row sums to $1$ (`True`). |
| `SelfAttention` | `embed_dim=32`, $1$ head | `(2, 6, 32)` | `(2, 6, 32)` | `(2, 6, 6)` | Shape preserved `(B, S, E)`. |
| `MultiHeadAttention` (Scratch) | `embed_dim=64`, $h=8$, $d_k=8$ | `(2, 10, 64)` | `(2, 10, 64)` | `(2, 8, 10, 10)` | Parallel per-head maps `(B, H, Sq, Sk)`. |
| Causal Masked `MultiHeadAttention` | `embed_dim=64`, $h=8$, $S=6$ | `(1, 6, 64)` | `(1, 6, 64)` | `(1, 8, 6, 6)` | Upper triangle strictly $0.00$. |
| `nn.MultiheadAttention` Cross-Check | `embed_dim=64`, $h=8$, `batch_first=True` | `(2, 10, 64)` | `(2, 10, 64)` | `(2, 10, 10)` (averaged) | Shapes match (`True`); future-weight sum `0.0`. |

**Key Takeaways from the Practical:**

- **Scaling by $\sqrt{d_k}$ is non-negotiable:** Without dimensional scaling, high-dimensional dot products grow large and saturate Softmax, killing gradients.
- **Multiple heads unlock subspace diversity:** Splitting $d_{\text{model}}$ into $h$ learned subspaces of width $d_k = d_{\text{model}} / h$ lets the model capture distinct syntactic, semantic, and positional patterns simultaneously.
- **Unified pre-softmax $-\infty$ masking:** The exact same attention implementation serves encoder self-attention (no mask), decoder self-attention (causal mask), and padding masks simply by changing the mask tensor.
- **Pure matrix-multiplication parallelism:** All token positions are processed concurrently in batched matrix multiplications, explaining why Transformers dramatically outperform RNNs on modern accelerators.

### Recommended Practice Exercise

> [!abstract] Problem Statement
> Using the from-scratch `SelfAttention` and `MultiHeadAttention` implementations built in `Module_5_EL_.ipynb`, replace the random dummy tensors with a different form of input data (for example, embedded real token sequences or custom structured feature batches of varying sequence lengths and batch sizes). Run both your from-scratch `MultiHeadAttention` and PyTorch's built-in `nn.MultiheadAttention` on the new data (with and without causal masking), and verify whether output shapes, row-wise Softmax normalization, and zero future-token attention weights remain consistent.

Having engineered and coded the complete Encoder–Decoder Transformer architecture from first principles, a fascinating question awaits us in **Week 6 - Transformer Variants and Large Language Models**: why did modern AI split this unified two-stack blueprint apart into specialized Encoder-only families (like BERT) and Decoder-only giants (like GPT and modern LLMs), how did engineers conquer attention's $O(n^2)$ memory bottleneck and invent subword tokenization for open-vocabulary text, and how do advanced decoding strategies turn raw vocabulary probabilities into fluent, controllable language generation?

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
- Explain how self-attention resolves contextual word ambiguity (using *"bank"* and pronoun coreference as illustrations) and relate Query, Key, and Value to the library catalog analogy.
- Define tokens and embeddings (noting their classic NLP / Word2Vec lineage) and specify the structure of the input embedding matrix $X$.
- State the learned linear projections that produce $Q$, $K$, and $V$ from $X$, specify the matrix dimensions, and justify why three separate learned projection matrices are used rather than reusing $X$ directly.
- Distinguish overloaded terms across deep learning contexts: self-attention vs. cross-attention vs. Week 4 RNN attention, and an attention Value vector vs. other meanings of "value."

### Scaled Dot-Product Attention
- State the complete mathematical formula for scaled dot-product attention and translate every matrix and dimension into plain English.
- Explain the geometric role of the query–key dot product and what each row of the resulting attention-logit matrix represents.
- Derive statistically how dot-product variance scales with key dimension $d_k$, and justify why dimensional scaling is necessary to prevent Softmax saturation and vanishing gradients.
- Explain the role of row-wise Softmax normalization and final multiplication by the Value matrix.
- **Worked Example:** Trace the complete forward data flow of single-head self-attention for the $5$-token input sequence `"How"`, `"are"`, `"you"`, `"doing"`, `"?"`, from raw tokens to context-rich hidden states.
- Preview the roles of Multi-Head Attention (including syntactic, coreference, and long-range semantic tracking) and Masked Self-Attention (enforcing left-to-right causality during autoregressive training).

## 5.2 Multi-Head Attention and Positional Encoding

### Multi-Head Attention
**The Bottleneck of Single-Head Attention**
- Explain why a single attention head produces peaked Softmax distributions and struggles to capture multiple simultaneous linguistic relationships.

**Architecture and Mathematical Formulation**
- Distinguish an attention *head* in a Transformer from a *classification head* in a CNN, and explain how splitting $d_{\text{model}}$ across $h$ subspaces preserves computational efficiency.
- State the equations for each individual attention head and for the combined multi-head attention output, specifying the dimensions of every matrix.
- Trace the complete four-stage Multi-Head Attention pipeline from input $X$ through parallel projections, scaled dot-product attention, concatenation, and the final output projection $W^O$, justifying why $W^O$ is needed after concatenation.
- Give concrete examples of how different attention heads can specialize across syntax, coreference, and long-range semantics.

**Cross-Domain Applications of Multi-Head Attention**
- Compare how multi-head attention (and cross-attention) is applied across NLP (BERT, GPT, T5), Computer Vision (ViT vs. 2D convolutions), Structural Biology (AlphaFold 2 and drug discovery), and Multimodal AI (CLIP, Flamingo).

### Positional Encoding
**Order-Agnosticism and Symmetry Blindness**
- Demonstrate why pure self-attention is permutation-equivariant and suffers from symmetry blindness using the sentences *"The dog chased the cat"* and *"The cat chased the dog."*
- Analyze whether increasing Transformer depth or the number of attention heads can compensate for missing positional information, and explain whether deep stacking disturbs injected positional order.

**Sinusoidal Positional Encoding**
- Explain how positional encoding vectors are combined with token embeddings, and compare element-wise addition against concatenation.
- Explain why naive integer numbering or length-normalized scalar indices fail as positional encodings.
- State the closed-form sinusoidal positional encoding formulas for even and odd embedding dimensions and translate every symbol.
- Explain the frequency and wavelength progression across lower versus higher embedding dimensions, and explain why pairing sine and cosine enables linear relative-offset transformations.
- State and justify the four mathematical advantages of sinusoidal positional encoding.

**Fixed Sinusoidal vs. Learned Positional Embeddings**
- Compare fixed sinusoidal positional encoding against trainable/learned positional embeddings across four dimensions: parameters, sequence length, positional signal, and practical usage.

**Modern Positional Encoding Innovations for Long Contexts**
- Explain the core mechanism and representative models for Relative Position Encoding (Shaw et al.), RoPE, ALiBi, and long-context interpolation methods (YaRN and xPos).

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
- **Worked Example:** Trace how a Transformer decoder generates the French translation `"le chat dort"` step by step starting from a beginning-of-sequence start token `<START>`.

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

### Scaled Dot-Product Attention Implementation
- Write the PyTorch implementation of `scaled_dot_product_attention(Q, K, V, mask=None)`, explaining the roles of `Q.size(-1)`, `K.transpose(-2, -1)`, `masked_fill`, `torch.softmax(..., dim=-1)`, and `torch.allclose`.
- Predict the output tensor shape, attention weight shape, and row-sum invariant for a given `(batch, seq, d_k)` input.

### Single-Head Self-Attention Module
- Design a PyTorch `SelfAttention(nn.Module)` class with learned projection layers, explain how `nn.Linear` operates across `(batch, seq_len, embed_dim)`, and trace input, output, and attention-map shapes.

### Multi-Head Attention from Scratch
- Design a PyTorch `MultiHeadAttention(nn.Module)` class covering fused linear projections, the divisibility constraint, head-splitting reshape and transpose mechanics (`(B, S, E)` to `(B, H, S, d_k)`), 2D mask broadcasting via `unsqueeze`, head recombination via `transpose`/`contiguous`/`view`, and the final output projection.
- Explain how the same `forward(query, key, value, mask=None)` signature supports both self-attention and cross-attention.

### Causal (Look-Ahead) Masking Demonstration
- Implement `causal_mask(seq_len)` and describe the resulting structure in the post-softmax attention weight matrix.

### Cross-Check Against PyTorch's `nn.MultiheadAttention`
- Explain how to validate a from-scratch multi-head attention module against PyTorch's built-in `nn.MultiheadAttention`, including why `batch_first=True` is required, why exact numerical outputs differ, how mask polarity conventions differ between custom and built-in implementations, and how to handle scalar conversion safely on gradient-tracking tensors.

### Recommended Practice Exercise
- **Exercise:** Using the from-scratch `SelfAttention` and `MultiHeadAttention` implementations built in `Module_5_EL_.ipynb`, replace the random dummy tensors with a different form of input data (for example, embedded real token sequences or custom structured feature batches of varying sequence lengths and batch sizes). Run both your from-scratch `MultiHeadAttention` and PyTorch's built-in `nn.MultiheadAttention` on the new data (with and without causal masking), and verify whether output shapes, row-wise Softmax normalization, and zero future-token attention weights remain consistent.
