# 5.1 Introduction to Transformers and Self-Attention

Before modern generative AI systems such as ChatGPT or Claude could process a single prompt, deep learning hit a structural brick wall. For years, sequence modeling relied on Recurrent Neural Networks (RNNs) and their gated extensions, which read text the way a human reads a book—one token at a time. As datasets expanded to web scale, that sequential habit turned from an intuitive design choice into a fatal compute bottleneck. To understand why the **Transformer** architecture completely reshaped artificial intelligence, we first need to diagnose the exact architectural failure that forced the field to abandon recurrence altogether.

## Limitations of Recurrent Neural Networks and the Crisis of Scale

In the pre-2017 era, sequential data was handled by Recurrent Neural Networks (RNNs) and their variants—Long Short-Term Memory (LSTM) networks for complex applications and Gated Recurrent Units (GRUs) for simpler ones. These models step linearly through a sequence, maintaining an internal hidden state that acts as a running memory updated at every time step.

That step-by-step recurrence creates two severe structural flaws:

1. **Long-Range Dependency Failure and Signal Degradation:** Because each hidden state depends directly on the previous one, a token at the beginning of a long document can only influence a token near the end by traveling through every intermediate hidden state. An RNN may readily recall what happened $5$ steps back, yet fail completely to retain information from $200$ steps back. Along that fragile chain, early signal fidelity deteriorates rapidly. While LSTMs and GRUs alleviated short-to-medium memory degradation, they remained fundamentally bound to word-by-word sequential updates.
2. **Vanishing Gradients Through Time:** During Backpropagation Through Time (BPTT), error gradients must propagate backward through hundreds of sequential time steps. As those derivatives multiply across long chains, gradients shrink exponentially, crippling the network's ability to learn long-range contextual dependencies.

When the deep learning community scaled datasets up to web-size corpora, this sequential constraint triggered what we call the **Crisis of Scale**. Modern accelerators—GPUs and TPUs—are engineered for massive parallelism, capable of executing millions of matrix operations concurrently. Yet because an RNN strictly requires the hidden state at time step $t - 1$ before it can even begin computing time step $t$, the hardware is forced to execute serially. Most of the available compute sits idle while training crawls along, making web-scale training impractical.

## The Transformer Paradigm Shift: Replacing Recurrence with Global Self-Attention

In 2017, Vaswani et al. broke through this bottleneck in their landmark paper, *"Attention Is All You Need"*. Their core insight was radical in its simplicity: discard recurrence entirely and replace step-by-step state passing with **global self-attention**, a mechanism that evaluates every token in a sequence simultaneously.

Instead of relaying information through a chain of intermediate hidden states, global self-attention lets every token attend directly to every other token in a single matrix operation. Regardless of whether two words sit adjacent to each other or separated across ten pages, the path length between them drops to a constant $O(1)$. Removing recurrence eliminates both the sequential compute bottleneck and the multi-step signal-degradation chain, unlocking massive parallelization across GPUs and TPUs.

> [!warning] The Quadratic Cost Trade-Off
> While global self-attention achieves constant $O(1)$ path length and full token-level parallelism, comparing every token against every other token means the attention step itself requires computation that grows quadratically with sequence length, i.e., $O(n^2)$ for a sequence of length $n$.

To turn this global attention primitive into a scalable deep architecture, the Transformer rests on three foundational pillars:

- **Multi-Head Attention:** Rather than running a single attention calculation per layer, the model splits its representations into multiple parallel heads so different heads can simultaneously specialize in grammar, pronoun resolution, and long-range thematic structure.
- **Positional Encoding:** Because evaluating all tokens simultaneously makes pure self-attention inherently order-agnostic, deterministic sinusoidal signals are added to the input embeddings to stamp each token with its sequence position without reintroducing recurrence.
- **Massive Scalability:** Combining full parallelization with stable gradient pathways enables architectures to scale reliably across billions of parameters and web-scale corpora.

At a high level, a Transformer block takes input embeddings, passes them through a multi-head attention sublayer followed by an Add & Norm step, then through a feed-forward sublayer followed by another Add & Norm step, and simply repeats that modular block across depth.

What began as a machine translation architecture rapidly became a universal backbone across artificial intelligence. As highlighted across the lectures and review session, Transformers originally emerged for text (extending the NLP domain previously dominated by RNNs and LSTMs) before expanding into multimodal domains:

| Model / System | Year / Lineage | Architectural Role & Breakthrough |
| :--- | :--- | :--- |
| **BERT** | 2018 (Encoder-only) | Bidirectional encoder that set state-of-the-art marks across $11$ NLP benchmarks and established the **pre-train then fine-tune** workflow. |
| **GPT-2 / GPT-3** | Post-2018 (Decoder-only) | Scaled Transformer decoders demonstrating emergent few-shot learning; *GPT* stands for *Generative Pre-trained Transformer*, meaning modern GPT systems are themselves Transformer models. |
| **T5** | Encoder–Decoder | Unified text-to-text Transformer powering translation, summarization, and question answering. |
| **Vision Transformer (ViT)** | 2020 (Vision) | Applied self-attention directly to flattened image patches, challenging long-standing CNN dominance in computer vision. |
| **AlphaFold 2** | 2021 (Structural Biology) | Leveraged Transformer attention mechanics to solve the $50$-year-old protein folding problem. |
| **Codex & Multimodal Models** | Modern Frontier | Extended the exact same attention backbone to code generation (Codex) and unified multimodal processing across text, images, audio, video, and code. |

## The Self-Attention Mechanism: Query, Key, and Value

How does a Transformer evaluate an entire sequence at once and figure out, for instance, that the word *"bank"* means something completely different in a financial report than in a sentence about a river? It does so through **self-attention**, which lets every token dynamically weigh the relevance of every other token in the same sequence.

To build intuition, imagine searching a massive library for a specific piece of information. You do not read every book cover to cover. Instead, you formulate a search **Query** (the question you are asking), match it against the **Keys** (the book titles or index-card labels describing what each volume contains), and retrieve the **Values** (the actual semantic content written inside the books that matched).

Before attention can run, raw text must be converted into numerical vectors that a neural network can process. Drawing from classic NLP representation learning (such as Word2Vec), each discrete token is mapped to a dense numerical vector called an **embedding**. Stacking these token embeddings for a sequence gives our input embedding matrix $X$.

Inside self-attention, every token plays all three library roles simultaneously. Rather than using fixed rules, the Transformer projects $X$ through three trainable linear weight matrices—$W_Q$, $W_K$, and $W_V$—optimized end-to-end during training:

$$
Q = X W_Q, \qquad K = X W_K, \qquad V = X W_V
$$

In plain terms, learning $W_Q$, $W_K$, and $W_V$ allows the network to transform a static word embedding into three specialized representational spaces tailored to the task at hand:

- **Query ($Q$):** Each token's active question asking which other tokens in the sequence are relevant to its current context.
- **Key ($K$):** Each token's broadcasting label advertising the kind of information and context it holds.
- **Value ($V$):** Each token's actual semantic content to be blended into the output once a strong query–key match occurs.

## Scaled Dot-Product Attention

Once $Q$, $K$, and $V$ have been computed, how do we score relevance and assemble a context-aware vector for each token? We compute **scaled dot-product attention**.

> [!abstract] Definition: Scaled Dot-Product Attention
> Given Query matrix $Q$, Key matrix $K$ (with key vector dimensionality $d_k$), and Value matrix $V$, scaled dot-product attention is defined as:
> $$
> \text{Attention}(Q, K, V) = \text{softmax}\!\left(\frac{Q K^\top}{\sqrt{d_k}}\right) V
> $$

Let us unpack each stage of this equation so every matrix operation makes geometric and numerical sense:

1. **Pairwise Similarity Scoring ($Q K^\top$):** Multiplying $Q$ by the transpose $K^\top$ computes the dot product between every query vector and every key vector simultaneously. The resulting score matrix has one row per query token and one column per key token; larger entries indicate stronger mutual relevance.
2. **Dimensional Scaling ($\div \sqrt{d_k}$):** Why divide by $\sqrt{d_k}$? As the key vector dimension $d_k$ grows large, raw dot products grow dramatically in magnitude. Feeding very large positive or negative logits into the Softmax function pushes it into flat saturation regions where gradients approach zero, stalling backpropagation. Scaling by $1 / \sqrt{d_k}$ normalizes the spread of the scores, keeping activations inside a well-behaved regime with healthy gradient flow.
3. **Row-Wise Softmax Normalization:** Applying Softmax along each row converts the scaled similarity scores into a clean probability distribution whose entries lie in $[0, 1]$ and sum to $1$ across all key tokens. Highly relevant tokens receive strong attention weights, while noisy or irrelevant tokens are suppressed toward $0$.
4. **Value Aggregation ($\times V$):** Multiplying the normalized attention-weight matrix by $V$ produces, for every token, a contextually weighted sum of all Value vectors across the sequence.

> [!example] Example: Tracing Self-Attention on an Input Sequence
> Trace the complete forward data flow of single-head self-attention for the $5$-token input sequence: `"How"`, `"are"`, `"you"`, `"doing"`, `"?"`.

**Solution:**
1. **Embedding Lookup:** Each of the $5$ input tokens (`"How"`, `"are"`, `"you"`, `"doing"`, `"?"`) is mapped to a dense embedding vector, stacked row-wise into the input embedding matrix $X$.
2. **Linear Projections:** The matrix $X$ is projected simultaneously through the three learned weight matrices $W_Q$, $W_K$, and $W_V$ to yield the Query matrix $Q = X W_Q$, Key matrix $K = X W_K$, and Value matrix $V = X W_V$.
3. **Scaled Similarity Matrix:** Computing $Q K^\top / \sqrt{d_k}$ produces a $5 \times 5$ matrix of scaled similarity scores, where row $i$ measures how strongly token $i$ aligns with each of the $5$ tokens in the sequence.
4. **Softmax Attention Map:** Applying row-wise Softmax converts each row into a $5$-element probability distribution summing to $1$, yielding an interpretable $5 \times 5$ attention map highlighting which tokens matter most for each position.
5. **Context-Rich Hidden States:** Multiplying the $5 \times 5$ attention map by the Value matrix $V$ outputs $5$ updated, context-aware hidden state vectors—each one a weighted blend of semantic information gathered across the full sentence. $\blacksquare$

Before diving deeper in the next section, two extensions immediately build upon this core formula. First, running the attention operation $h$ times in parallel across distinct learned subspaces produces **Multi-Head Attention**, letting the model simultaneously track syntax, coreference (such as linking the pronoun `"it"` back to `"the cat"`), and long-range semantics without increasing network depth. Second, in autoregressive generative models (such as the GPT family), feeding an entire target sequence in parallel during training would allow tokens to cheat by looking ahead at future words. **Masked Self-Attention** prevents this future-token leakage by applying an upper-triangular causal mask before Softmax that sets all future positions to $-\infty$; after Softmax, those future positions receive an attention weight of exactly $0$, ensuring that position $i$ can only attend to positions $0, 1, \dots, i$.

---

# 5.2 Multi-Head Attention and Positional Encoding

With scaled dot-product attention in hand, we face two immediate architectural limitations. First, a single attention calculation behaves like a single spotlight—it struggles to track multiple linguistic relationships at the same time. Second, because self-attention compares all tokens simultaneously, it is completely blind to word order. In this section, we see how **Multi-Head Attention** and **Positional Encoding** resolve both challenges while preserving full parallelism.

## Multi-Head Attention

### The Bottleneck of Single-Head Attention

Human language layers many simultaneous relationships on top of one another: grammatical structure, pronoun coreference, local phrasing, and broad thematic context all coexist in the same sentence. When a model runs only a single attention function over a sequence, it computes just one set of token-to-token weights per forward pass. Because Softmax normalizes scores into a probability distribution summing to $1$, it naturally concentrates probability mass sharply onto the single most dominant connection. Those peaked distributions leave secondary—but equally vital—relationships in the dark. Single-head attention simply lacks the representational diversity required to model rich sequence structure.

### Architecture and Mathematical Formulation

The Transformer solves this bottleneck by running $h$ independent attention functions in parallel—an ensemble of specialized readers. Instead of forcing one head to capture every linguistic pattern over the full model dimension $d_{\text{model}}$, the architecture projects the input into $h$ lower-dimensional learned subspaces, each equipped with its own trainable projection matrices.

In practice, these parallel heads naturally specialize: one head can track local syntax, subject–verb agreement, and phrase boundaries; a second head can act as a coreference specialist linking pronouns to distant nouns; and a third head can capture broad thematic or long-range semantic similarity. All perspectives are evaluated concurrently without interfering with one another.

> [!abstract] Definition: Multi-Head Attention
> For an input representation $X$ and $h$ parallel attention heads, each head $i \in \{1, \dots, h\}$ projects the input via its own learned weight matrices $W_i^Q$, $W_i^K$, and $W_i^V$ and computes scaled dot-product attention:
> $$
> \text{head}_i = \text{Attention}\!\left(X W_i^Q,\, X W_i^K,\, X W_i^V\right)
> $$
> The outputs of all $h$ heads are then horizontally concatenated and passed through a final learned linear projection $W^O$:
> $$
> \text{MultiHead}(Q, K, V) = \text{Concat}(\text{head}_1, \text{head}_2, \dots, \text{head}_h)\, W^O
> $$

Tracing the complete architectural flow from the original Vaswani et al. block diagram clarifies how dimensions align at every step:

1. **Parallel Linear Projections:** $Q$, $K$, and $V$ each pass through $h$ distinct linear layers ($W_i^Q$, $W_i^K$, $W_i^V$), mapping representations into per-head subspaces of dimension $d_k$ (and value dimension $d_v$).
2. **Parallel Scaled Dot-Product Attention:** All $h$ heads run $\text{softmax}(Q_i K_i^\top / \sqrt{d_k}) V_i$ simultaneously. Inside each head, scaling by $\sqrt{d_k}$ keeps gradients away from Softmax saturation, Softmax acts as a smooth soft selector, and multiplication by $V_i$ aggregates context-rich features.
3. **Concatenation:** The $h$ independent head outputs are gathered and stacked horizontally along the feature axis into a single wide matrix of dimension $h \cdot d_v$.
4. **Final Output Projection ($W^O$):** Multiplying the concatenated matrix by the learned weight matrix $W^O$ maps the combined features back to the model dimension $d_{\text{model}}$, blending the diverse viewpoints learned across all heads into one cohesive representation for downstream layers.

### Cross-Domain Applications of Multi-Head Attention

Because multi-head attention models arbitrary pairwise relationships with greater flexibility and expressiveness than fixed-receptive-field 2D convolutions, it has evolved into a universal relationship-modeling engine far beyond text:

| Domain | Representative Models | How Multi-Head Attention Is Used |
| :--- | :--- | :--- |
| **Natural Language Processing** | BERT, GPT, T5 | Tracks long-range syntax, semantics, and document-level context for translation, summarization, question answering, and generation. |
| **Computer Vision** | Vision Transformers (ViT) | Applies multi-head self-attention directly to flattened image patches for classification and detection without relying on traditional convolutional layers. |
| **Structural Biology** | AlphaFold 2 | Models complex spatial interactions between amino acids to solve protein folding and accelerate downstream drug discovery. |
| **Multimodal AI** | CLIP, Flamingo | Uses cross-attention to bridge text and image tokens, enabling joint reasoning across heterogeneous modalities (text, image, audio, video). |

## Positional Encoding

### Order-Agnosticism and Symmetry Blindness

Consider two sentences: *"The dog chased the cat"* and *"The cat chased the dog."* Any human recognizes immediately that they describe opposite events. To pure self-attention, however, these two sentences are mathematically identical.

Why? Unlike an RNN that inherently consumes tokens left-to-right, self-attention computes pairwise dot products strictly from token content. The similarity between two words is unaffected by whether they are adjacent or separated by hundreds of tokens. Without explicit positional information, a Transformer suffers from **symmetry blindness** and treats an ordered sentence like an unordered bag of words.

> [!note] Can Increased Model Depth or More Attention Heads Compensate for Poor Positional Information?
> A common question (raised directly during the Week 5 Review session) is whether stacking more Transformer layers or adding more attention heads can compensate for weak or missing positional signals—or conversely, whether deep multi-head stacking might scramble positional order. The answer to both is **no**:
> - Positional encoding is a **fundamental prerequisite**, not an optional feature. No amount of extra depth or attention heads can reconstruct token order if pure content-based attention never receives positional information.
> - Because positional encodings are injected into the embeddings *before* the sequence enters the stacked encoder/decoder blocks, increasing depth or adding parallel heads does not disturb the encoded sequence order.

### Sinusoidal Positional Encoding

To break symmetry blindness without reintroducing slow sequential recurrence, the Transformer generates a unique numerical fingerprint vector $\text{PE}_{\text{pos}} \in \mathbb{R}^{d_{\text{model}}}$ for each sequence index $\text{pos}$ and adds it element-wise directly to the corresponding token embedding:

$$
X_{\text{pos\_aware}} = X + \text{PE}
$$

Because $\text{PE}_{\text{pos}}$ shares the exact same dimension $d_{\text{model}}$ as the token embedding, element-wise addition adds zero extra layers and preserves full parallelization. Identical words appearing at different positions now carry distinct combined representations.

Rather than numbering tokens with raw integers $1, 2, \dots, N$ (which grow unboundedly for long sequences), Vaswani et al. construct positional vectors from sine and cosine waves spanning a geometric progression of frequencies.

> [!abstract] Definition: Sinusoidal Positional Encoding
> For token position $\text{pos}$ and embedding dimension index $2i$ (even) or $2i + 1$ (odd), with model dimension $d_{\text{model}}$, the sinusoidal positional encoding is defined as:
> $$
> \begin{aligned}
> \text{PE}_{(\text{pos},\, 2i)} &= \sin\!\left(\frac{\text{pos}}{10000^{2i / d_{\text{model}}}}\right) \\
> \text{PE}_{(\text{pos},\, 2i+1)} &= \cos\!\left(\frac{\text{pos}}{10000^{2i / d_{\text{model}}}}\right)
> \end{aligned}
> $$

Think of this vector as a spectrum of waves across the embedding dimensions. In the lower dimensions (small $i$), the wavelengths are short and the sinusoids oscillate rapidly, capturing fine-grained local relationships between neighboring words. In the higher dimensions (large $i$), the wavelengths are long and the functions fluctuate slowly, capturing broad structural context and long-range position across the sequence.

This sinusoidal formulation offers four key mathematical advantages:

1. **Deterministic and Parameter-Free:** Values are computed algorithmically from closed-form functions, adding zero extra learnable parameters.
2. **Length Generalization:** Because sine and cosine waves are defined continuously for any index, the model can extrapolate to sequence lengths longer than those encountered during training.
3. **Continuous and Differentiable:** Smooth bounded values provide a gradient-friendly geometric space during backpropagation.
4. **Principled Relative-Distance Encoding:** Any shifted position $\text{pos} + k$ can be expressed as a linear transformation of the encoding at $\text{pos}$, and the gap between any two positional signatures remains consistent across the sequence. This allows attention layers to learn to attend by relative offset rather than absolute index alone.

### Fixed Sinusoidal vs. Learned Positional Embeddings

An alternative to fixed sinusoids is a **trainable (learned) positional embedding** table, which assigns a randomly initialized vector to each position index and optimizes it via gradient descent alongside the rest of the model. While both families benchmark comparably on fixed-length tasks, they carry distinct architectural trade-offs across four dimensions:

| Comparison Dimension | Fixed Sinusoidal Encoding | Trainable / Learned Positional Embeddings |
| :--- | :--- | :--- |
| **Parameters** | Zero parameter overhead (deterministic formula). | Adds a learnable parameter vector for every supported position index. |
| **Sequence Length** | Unbounded; naturally extrapolates beyond training lengths. | Strictly capped at the maximum length seen during training (e.g., BERT's classic $512$-token limit). |
| **Positional Signal** | Mathematically principled; consistent relative-distance structure across the entire sequence. | Empirically adapted to training-set distributions, without built-in extrapolation structure. |
| **Where Used** | Original Transformer (Vaswani et al., 2017). | Early BERT and GPT models optimizing fixed-length benchmarks. |

### Modern Positional Encoding Innovations for Long Contexts

As frontier Large Language Models pushed toward $100{,}000+$-token context windows, researchers developed specialized positional schemes that inject relative position directly into attention computations rather than merely adding fixed vectors to input embeddings:

- **Relative Position Encoding (Shaw et al.):** Injects pairwise token-separation distances directly into the attention mechanism instead of adding positional vectors at the input embedding stage.
- **Rotary Position Embedding (RoPE):** Encodes position by rotating Query and Key vectors in a complex vector space, yielding strong relative-position awareness. RoPE is widely adopted in frontier models such as LLaMA / LLaMA 3, GPT-NeoX, Gemma, and Mistral.
- **ALiBi (Attention with Linear Biases):** Pioneers in models like BLOOM and MPT; injects a linear distance penalty directly into attention scores without modifying token embeddings at all.
- **YaRN and xPos:** Employ frequency-interpolation and scaling strategies to stretch Transformer context windows past $100{,}000$ tokens (as in long-context Mistral variants) without losing long-range coherence.

---

# 5.3 Transformer Encoder and Decoder Blocks

Stacking neural layers deeply has always been a high-wire act: without careful stabilization, activations blow up or gradients vanish, causing deep architectures to collapse during training. The Transformer solves this through two tightly engineered, repeatable blueprints—the **Encoder Block** and the **Decoder Block**—that combine attention with residual skip highways, layer normalization, and position-wise feed-forward networks.

## The Transformer Encoder Block

### Objective and Block Anatomy

The Transformer Encoder converts a raw input sequence into deeply contextualized numerical representations (embeddings) by stacking $N$ identical encoder blocks on top of one another ($N = 6$ in the original Vaswani et al. architecture). Before entering the stack, input token embeddings are summed with sinusoidal positional encodings. Every encoder block then processes all tokens in parallel through two core sublayers, each wrapped by an **Add & Norm** step:

1. **Multi-Head Self-Attention Sublayer:** Computes scaled dot-product attention across multiple heads simultaneously so every token gathers global syntactic, semantic, and positional context from every other token in the sequence.
2. **Position-Wise Feed-Forward Network (FFN) Sublayer:** Applies a non-linear feature transformation independently to each token representation.

### Residual Skip Connections and Layer Normalization (Add & Norm)

Why can Transformers be stacked dozens or even nearly a hundred layers deep without vanishing gradients? The secret lies in pairing **residual skip connections** with **Layer Normalization**.

In a **residual connection**, the original sublayer input $x$ is added directly to the sublayer's transformed output:

$$
\text{Output} = \text{Sublayer}(x) + x
$$

This identity shortcut creates an unobstructed gradient highway during backpropagation, allowing learning signals to flow cleanly back to early layers while preserving foundational input features. Equally importantly, the skip path means each sublayer only needs to learn a small incremental refinement on top of its input rather than relearning a full transformation from scratch.

Alongside residual addition sits **Layer Normalization**. As representations move across sublayers, activation scales can drift widely—some values growing huge while others stay tiny—disturbing optimization. Layer Normalization stabilizes activations independently for each individual token across its hidden feature dimensions.

> [!abstract] Definition: Layer Normalization
> For a token activation vector $x$ with per-token feature mean $\mu$ and standard deviation $\sigma$, Layer Normalization standardizes the vector and applies learned element-wise scale ($\gamma$) and shift ($\beta$) parameters:
> $$
> \text{LayerNorm}(x) = \gamma \odot \frac{x - \mu}{\sigma} + \beta
> $$

By learning $\gamma$ and $\beta$, the network keeps activations numerically well-behaved without sacrificing expressive control over its output range.

A crucial architectural distinction separates classic and modern deep Transformers regarding *where* Layer Normalization is placed:

| Normalization Placement | Mathematical Form | Training Behavior & Usage |
| :--- | :--- | :--- |
| **Post-Layer Normalization (Post-LN)** | $\text{LayerNorm}\!\left(x + \text{Sublayer}(x)\right)$ | Used in the original 2017 Transformer. Normalizes *after* the residual addition, which works well for moderate depths but can leave gradients unstable in very deep stacks. |
| **Pre-Layer Normalization (Pre-LN)** | $x + \text{Sublayer}\!\left(\text{LayerNorm}(x)\right)$ | Standard in modern deep LLMs (e.g., GPT-3, LLaMA). Normalizes *before* entering the sublayer, preserving a clean residual highway and enabling stable training at depths of $96$ layers or more. |

### Position-Wise Feed-Forward Network (FFN)

Once multi-head self-attention has gathered global cross-token context, every token vector enters the **Position-Wise Feed-Forward Network (FFN)**. Unlike attention, the FFN operates independently and identically on each token position in parallel with zero cross-token interaction.

Structurally, the FFN consists of two linear transformations separated by a non-linear activation function—such as ReLU, GELU, or modern gated variants like SwiGLU. The first linear layer expands the token's dimensionality roughly fourfold ($d_{\text{ff}} \approx 4\, d_{\text{model}}$), giving the network ample capacity to model rich non-linear feature interactions before the second linear layer projects the vector back down to $d_{\text{model}}$.

### Dropout Regularization and Hierarchical Stacking

To prevent overfitting, Transformers apply **Dropout** (switching off a random fraction of activations during training, with a standard default rate of $p = 0.1$) at three strategic locations:

1. **Embedding + Positional Encoding Dropout:** Immediately after adding sinusoidal positional encodings to the base token embeddings, reducing memorization of raw positional signals.
2. **Attention Sublayer Dropout:** Applied to the output of each attention sublayer, preventing over-reliance on specific token pairs.
3. **FFN Sublayer Dropout:** Applied after each feed-forward transformation, regularizing per-token feature refinement.

Stacking $N$ identical encoder blocks creates **hierarchical abstraction**. Early layers tend to capture local syntactic patterns, while deeper layers synthesize complex semantics, compositional structure, and multi-hop reasoning across distant tokens. Pre-trained deep encoder stacks serve as the foundational backbone for models like **BERT** (language), **Vision Transformers** (images), and scientific protein models such as **ESM-2**.

## The Transformer Decoder Block

### Autoregressive Generation Pipeline

Whereas an encoder reads an entire input sequence all at once to build contextual representations, the **Transformer Decoder** drives **autoregressive generation**: it produces output text sequentially, one token at a time. At every generation step, the decoder conditions its next-token prediction on two sources of information:

1. The history of all target tokens it has already generated, and
2. The global contextual memory vectors supplied by the encoder (in encoder–decoder architectures).

Each newly predicted token is appended to the partial output and fed back as input for the next step, looping until the model emits a special end-of-sequence (`<EOS>`) token.

> [!example] Example: Autoregressive Decoding Loop
> Trace how a Transformer decoder generates the French translation `"le chat dort"` step by step starting from a beginning-of-sequence start token `<START>`.

**Solution:**
1. **Step 1:** The decoder receives `<START>` (alongside the encoder's source context) and predicts the first token `"le"`.
2. **Step 2:** `"le"` is fed back into the decoder so the input history becomes `["<START>", "le"]`, from which the decoder predicts `"chat"`.
3. **Step 3:** `"chat"` is appended to form `["<START>", "le", "chat"]`, and the decoder predicts `"dort"`.
4. **Termination:** The loop continues feeding each emitted token back as input until the decoder generates the `<EOS>` token, signaling that generation is complete. $\blacksquare$

### Three Sublayers of the Decoder Block

To balance causal left-to-right target modeling with grounding in the source sequence, each Transformer Decoder block contains **three** core sublayers (compared to two in the encoder), each wrapped by a residual skip connection and Layer Normalization:

1. **Multi-Head Masked Self-Attention (Base Sublayer):** During training, the entire target sequence is fed into the decoder in parallel for efficiency. Without intervention, token $i$ could peek ahead at token $i + 1$, making next-word prediction trivial during training and useless at inference time. Masked self-attention solves this by applying an upper-triangular **causal mask** before Softmax that sets all future positions ($j > i$) to $-\infty$. Passing $-\infty$ through Softmax yields an exact attention weight of $0$, strictly restricting token $i$ to attend only to positions $0, 1, \dots, i$.
2. **Multi-Head Cross-Attention (Middle Sublayer):** This sublayer forms the bridge between the encoder and the decoder. Here, the roles of $Q$, $K$, and $V$ split across the two halves of the model:
   - **Queries ($Q$)** come from the decoder's current hidden state, expressing *what information the decoder needs next*.
   - **Keys ($K$)** and **Values ($V$)** come directly from the final output of the encoder stack, representing the source sequence's advertised labels and semantic content.
   
   Matching decoder queries against encoder keys computes attention weights that selectively pull the most relevant source context from encoder values into the current generation step.
3. **Position-Wise Feed-Forward Network (Top Sublayer):** After fusing target history and source context, each token vector passes independently through the two-layer FFN (normalized, expanded roughly fourfold to $d_{\text{ff}}$ via ReLU or SwiGLU, projected back to $d_{\text{model}}$, and combined via a residual connection and Layer Normalization). In deep decoder stacks, this position-wise FFN acts effectively as a **key-value memory store** that encodes and recalls factual knowledge during generation.

### Deep Decoder Stability (Pre-LN vs. Post-LN)

Just as in the encoder, deep decoder stacks rely heavily on **Pre-Layer Normalization** paired with residual skip connections. While Post-LN normalizes only after adding the residual—risking unstable gradients in very deep stacks—Pre-LN normalizes before entering each sublayer and adds the residual last. This clean gradient highway makes it feasible to train massive decoder stacks containing $96$ layers or more (as in GPT-3 and LLaMA).

### Output Projection, Softmax, and Decoding Strategies

How do the numerical hidden-state vectors emerging from the top of the decoder stack become human-readable words? They pass through the output pipeline:

1. **Linear Vocabulary Projection:** A final linear layer projects each hidden state vector into a vector of raw scores (**logits**) whose length equals the model's entire vocabulary size—typically spanning $30{,}000$ to $50{,}000$ unique tokens.
2. **Softmax Probability Distribution:** Applying Softmax transforms those raw logits into a valid probability distribution over every possible next word in the vocabulary.
3. **Token Selection (Decoding):** The model selects the next token from this distribution using a decoding strategy:
   - **Greedy Decoding:** Deterministically chooses the single token with the highest probability at every step.
   - **Sampling Methods (Top-$k$ and Temperature Sampling):** Sample stochastically from the distribution (using temperature to adjust sharpness or restricting choices to the top $k$ candidates) to balance fluency and diversity.

Once selected, the token is appended to the output sequence and fed back into the decoder to predict the subsequent token.

---

# 5.4 Complete Transformer Architecture

Having inspected every mechanism individually, we can now assemble the complete end-to-end Transformer machine—a masterclass in modular, composable design—and examine how its routing, training objective, and scaling properties made it the default engine of modern AI.

## End-to-End Encoder–Decoder Assembly

The full Transformer functions as a unified sequence-to-sequence architecture built from four composable pillars working in harmony:

1. **Sinusoidal Positional Encoding** to inject sequence order directly into input and target embeddings.
2. **Multi-Head Attention** to model diverse syntactic, semantic, and cross-sequence dependencies in parallel.
3. **Residual Skip Connections and Layer Normalization** to stabilize activations and preserve clean gradient flow across deep stacks.
4. **Position-Wise Feed-Forward Networks** to execute rich non-linear feature transformations independently at every token.

In the original Vaswani et al. (2017) architecture, the system pairs a stack of $N = 6$ identical **Encoder** layers with a stack of $N = 6$ identical **Decoder** layers:

- **Encoder Stack (Left Half):** Reads the complete source sequence (converted to embeddings plus positional encodings) in parallel through $N$ stacked blocks—each pairing Multi-Head Self-Attention and a Position-Wise FFN with Add & Norm—to construct a deep contextualized memory of the source input.
- **Decoder Stack (Right Half):** Takes the target sequence (shifted right during training, or previously generated tokens during inference), adds positional encodings, and passes it through $N$ stacked blocks—each running Masked Multi-Head Self-Attention, Cross-Attention (querying the encoder's Keys and Values), and a Position-Wise FFN, each wrapped with Add & Norm—before a final Linear + Softmax layer emits next-token probabilities.

## Unified Q–K–V Attention Routing

One of the most elegant aspects of the Transformer is that all three attention sublayers across the entire architecture execute the exact same scaled dot-product $Q$–$K$–$V$ operation; they differ purely in **where $Q$, $K$, and $V$ come from** and **whether a causal mask is applied**:

| Attention Variant | Location in Architecture | Source of $Q$ | Source of $K$ & $V$ | Masking | Functional Role |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Bidirectional Self-Attention** | Encoder block | Encoder layer input | Same encoder layer input | Unmasked (padding mask only if needed) | Builds full global context across the entire source sequence. |
| **Masked Self-Attention** | Decoder block (sublayer 1) | Decoder target input | Same decoder target input | Causal upper-triangular mask ($-\infty$ pre-softmax) | Captures past target context while preventing future-token leakage. |
| **Cross-Attention** | Decoder block (sublayer 2) | Decoder hidden states | Final Encoder output (memory) | Unmasked over source tokens | Aligns target generation with relevant source-side information. |

## Training Objectives, Parallel Loss Computation, and Scaling Laws

How is this complete encoder–decoder assembly trained? Because causal masking guarantees that position $t$ in the decoder depends strictly on target positions $0, \dots, t$, the model can process the entire target sequence in parallel during training and predict next-token probability distributions at every position simultaneously.

At each position, **Cross-Entropy Loss** measures the divergence between the predicted vocabulary probability distribution and the true ground-truth target token, generating the error signal that updates all weights across both encoder and decoder via backpropagation. Because both forward propagation and cross-entropy loss evaluation happen in parallel across all tokens, training scales cleanly and predictably as we increase data, parameter count, and compute. These dependable scaling laws explain why the Transformer displaced RNNs and became the standard foundation across language modeling, computer vision, structural biology, and multimodal AI.

> [!note] Practical Industry Perspective: Transformers vs. Classical Machine Learning
> As discussed during the Week 5 Review Q&A, understanding the progression from **Machine Learning $\to$ Deep Learning $\to$ Transformers** is essential because Transformers underpin modern Generative AI and Agentic AI systems. At the same time, classical Machine Learning has not disappeared in industry: for highly specialized, narrowly scoped problems—such as bank fraud detection—organizations frequently retain targeted ML models, because generic LLMs can be overloaded with broad information and lack task-specific precision.

---

# 5.5 Experiential Learning: Implementing Self-Attention and Multi-Head Attention from Scratch in PyTorch

In the Week 5 Experiential Learning lab (`Module_5_EL_.ipynb`), we translate the mathematical theory of scaled dot-product attention, single-head self-attention, multi-head attention, and causal masking into clean, runnable PyTorch code from first principles. As emphasized during the Week 5 Review walkthrough, feed-forward layers and standard library wrappers are easy to drop in, whereas **attention is the heart of the Transformer**; building it from scratch—and validating it against PyTorch's reference `nn.MultiheadAttention`—ensures genuine architectural mastery rather than black-box package dependence.

## Problem Framing and Objectives

Removing recurrence via self-attention provides three immediate engineering wins: **direct long-range connections** (single-step reach between any two tokens), **full parallelism** (matrix multiplications across all positions simultaneously), and **interpretability** (attention weight matrices explicitly reveal which tokens attend to which).

The notebook sets six concrete objectives:

1. Implement **scaled dot-product attention** from scratch: $\text{softmax}(QK^\top / \sqrt{d_k}) V$, including optional masking.
2. Build a **single-head self-attention** module with learned $W_q, W_k, W_v, W_o$ linear projections.
3. Extend it to **multi-head attention**—splitting `embed_dim` into $h$ parallel heads, attending independently per head, concatenating, and applying a final linear projection.
4. Verify tensor shapes on dummy batches and confirm that attention weights form valid row-wise probability distributions.
5. Demonstrate **causal (look-ahead) masking** as required in autoregressive decoders.
6. Cross-check the from-scratch implementation against PyTorch's built-in `nn.MultiheadAttention`.

## Environment Setup

We fix the random seed (`torch.manual_seed(0)`) for reproducibility and automatically detect GPU availability (falling back to CPU when no CUDA device is attached):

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

The core function accepts tensors `Q`, `K`, `V` of shape `(batch, heads, seq_len, d_k)` (where the `heads` dimension is optional, so it works seamlessly for both single-head and multi-head attention) and an optional broadcastable `mask` where `0` marks forbidden positions.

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

Notice two clean PyTorch idioms here: `K.transpose(-2, -1)` transposes only the last two axes (`seq_len` and `d_k`) regardless of whether a `heads` dimension is present, and `scores.masked_fill(mask == 0, float("-inf"))` zeroes out blocked positions automatically after `torch.softmax(..., dim=-1)`.

## Single-Head Self-Attention Module

Next, we wrap `scaled_dot_product_attention` inside a PyTorch `nn.Module` equipped with four learned linear layers (`W_q`, `W_k`, `W_v`, `W_o`), mapping `(batch, seq_len, embed_dim)` inputs to outputs of the exact same shape:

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

Preserving the exact input-to-output shape `(2, 6, 32)` is what makes attention blocks composable with residual skip connections (`x + out`) and deep layer stacking.

## Multi-Head Attention from Scratch

To extend single-head attention to $h$ parallel heads, we follow the five-step pipeline: **project $\to$ reshape into heads $\to$ attend per head $\to$ concatenate $\to$ project**. We enforce the divisibility assertion `embed_dim % num_heads == 0` so that each head operates on an equal subspace dimension $d_k = \text{embed\_dim} / h$. Notice also that accepting separate `query`, `key`, and `value` arguments lets this exact same class serve both **self-attention** (`query = key = value = x`) and **cross-attention** (`query` from decoder, `key = value` from encoder).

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

Two subtle PyTorch implementation details are worth noting:
- If a 2D mask of shape `(Sq, Sk)` is supplied, `mask.unsqueeze(0).unsqueeze(0)` reshapes it to `(1, 1, Sq, Sk)` so it broadcasts cleanly across all batches and all $h$ heads.
- When recombining heads, calling `.contiguous()` after `.transpose(1, 2)` is required before `.view(batch, -1, self.embed_dim)` so the tensor's memory layout supports reshaping.

## Causal (Look-Ahead) Masking Demonstration

To verify decoder-style autoregressive masking, we construct a lower-triangular binary mask with `torch.tril` where `1` permits attention and `0` blocks future tokens above the main diagonal:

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

Inspecting the output matrix confirms two properties immediately: every strictly upper-triangular entry is exactly `0.0000` (zero future leakage), and within the permitted lower triangle, each row sums to $1$ with larger entries (such as $0.40$ and $0.34$ in row $2$, or $0.32$ in row $3$) highlighting which earlier tokens receive greater focus.

## Cross-Check Against PyTorch's `nn.MultiheadAttention`

Finally, we validate our from-scratch `MultiHeadAttention` against PyTorch's built-in `nn.MultiheadAttention(..., batch_first=True)` on the same input shape `(2, 10, 64)` with `embed_dim=64` and `num_heads=8`. Because the two modules use independently initialized random weights, exact floating-point entries differ, but output shapes and causal-masking invariants must match identically.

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

> [!warning] Mask Polarity and Autograd Warning
> - **Opposite Mask Conventions:** Our custom `scaled_dot_product_attention` uses `1 = attend, 0 = block` (`torch.tril`), whereas PyTorch's built-in `nn.MultiheadAttention` expects a boolean `attn_mask` where `True = block` (`torch.triu(..., diagonal=1).bool()`).
> - **Detaching Before Scalar Conversion:** In the executed notebook cell, calling `float(upper.sum())` on a tensor tracking gradients emitted a harmless PyTorch `UserWarning`; in production or logging code, call `upper.sum().detach().item()` first.

## Summary of Tensor Shapes, Key Observations, and Practice Exercise

The table below summarizes all verified module configurations and tensor shapes from the notebook:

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

---

# Skeleton Index

## 5.1 Introduction to Transformers and Self-Attention

### Limitations of Recurrent Neural Networks and the Crisis of Scale
- Identify the sequential processing bottleneck in RNNs, LSTMs, and GRUs, and compare when GRUs versus LSTMs were traditionally chosen.
- Explain why early sequence information degrades over long distances in recurrent architectures.
- Explain the Crisis of Scale: how sequential step-by-step dependence interacts with modern parallel hardware (GPUs/TPUs) and web-scale datasets.
- Explain how vanishing gradients arise during Backpropagation Through Time (BPTT) and how they affect long-range dependency learning.

### The Transformer Paradigm Shift: Replacing Recurrence with Global Self-Attention
- Explain how global self-attention in Vaswani et al. (2017) replaces recurrence and state the resulting path length between any two tokens in a sequence.
- State the computational time-complexity trade-off of global self-attention with respect to sequence length.
- Enumerate and explain the three architectural pillars that enable massive Transformer scalability.
- Describe the high-level repeating flow of a Transformer block.
- Summarize the real-world impact and architectural roles of BERT, GPT-2/GPT-3, T5, Vision Transformers (ViT), AlphaFold 2, Codex, and multimodal Transformers, including how Transformers evolved from text-only models to multimodal systems.

### The Self-Attention Mechanism: Query, Key, and Value
- Explain how self-attention resolves contextual word ambiguity (using the word *"bank"* as an illustration) and relate Query, Key, and Value to the library catalog analogy.
- Explain how raw text is converted into numerical embeddings (noting its NLP / Word2Vec lineage) before entering attention.
- Define the learned linear projections that produce $Q$, $K$, and $V$ from the input embedding matrix $X$, and explain why learning these weight matrices makes attention adaptable across tasks.

### Scaled Dot-Product Attention
- State the complete mathematical formula for scaled dot-product attention.
- Explain the geometric role of the query–key dot product and what each row of the resulting score matrix represents.
- Derive and justify why scaling by the key dimension is necessary to prevent Softmax saturation and vanishing gradients.
- Explain the role of row-wise Softmax normalization and final multiplication by the Value matrix.
- **Worked Example:** Trace the complete forward data flow of single-head self-attention for the $5$-token input sequence `"How"`, `"are"`, `"you"`, `"doing"`, `"?"`, from raw tokens to context-rich hidden states.
- Preview the roles of Multi-Head Attention (including syntactic, coreference, and long-range semantic tracking) and Masked Self-Attention (enforcing left-to-right causality during autoregressive training).

## 5.2 Multi-Head Attention and Positional Encoding

### Multi-Head Attention
**The Bottleneck of Single-Head Attention**
- Explain why a single attention head produces peaked distributions and fails to capture multiple simultaneous linguistic relationships.

**Architecture and Mathematical Formulation**
- State the equations for each individual attention head and for the combined multi-head attention output.
- Trace the complete Multi-Head Attention pipeline from input $X$ through parallel projections, scaled dot-product attention, concatenation, and the final output projection, specifying how dimensions change at each stage.
- Give concrete examples of how different attention heads can specialize across syntax, coreference, and long-range semantics.

**Cross-Domain Applications of Multi-Head Attention**
- Compare how multi-head attention (and cross-attention) is applied across NLP (BERT, GPT, T5), Computer Vision (ViT vs. 2D convolutions), Structural Biology (AlphaFold 2 and drug discovery), and Multimodal AI (CLIP, Flamingo).

### Positional Encoding
**Order-Agnosticism and Symmetry Blindness**
- Demonstrate why pure self-attention is order-agnostic using the sentences *"The dog chased the cat"* and *"The cat chased the dog."*
- Analyze whether increasing Transformer depth or the number of attention heads can compensate for poor positional information, and explain whether deep stacking disturbs injected positional order.

**Sinusoidal Positional Encoding**
- Explain how positional encoding vectors are combined with token embeddings and why this preserves full parallelism without extra layers.
- State the closed-form sinusoidal positional encoding formulas for even and odd embedding dimensions.
- Explain the frequency behavior across lower versus higher embedding dimensions.
- State and justify the four mathematical advantages of sinusoidal positional encoding over simple integer numbering.

**Fixed Sinusoidal vs. Learned Positional Embeddings**
- Compare fixed sinusoidal positional encoding against trainable/learned positional embeddings across four dimensions: parameters, sequence length, positional signal, and practical usage.

**Modern Positional Encoding Innovations for Long Contexts**
- Explain the core mechanism and representative models for Relative Position Encoding (Shaw et al.), RoPE, ALiBi, and long-context interpolation methods (YaRN and xPos).

## 5.3 Transformer Encoder and Decoder Blocks

### The Transformer Encoder Block
**Objective and Block Anatomy**
- State the primary objective of the Transformer Encoder, the repeating sublayer anatomy of each block, and the number of stacked encoder blocks used in the original Transformer paper.

**Residual Skip Connections and Layer Normalization (Add & Norm)**
- State the residual connection equation and explain both its gradient-flow benefit and its incremental-refinement benefit.
- State the mathematical formulation of Layer Normalization (including per-token statistics and learned parameters) and explain why normalization is required between sublayers.
- Contrast Post-Layer Normalization (Post-LN) and Pre-Layer Normalization (Pre-LN) in terms of formulation, gradient stability, and applicability to very deep models.

**Position-Wise Feed-Forward Network (FFN)**
- Describe the structure, expansion ratio, activation choices, and per-token parallel execution of the Position-Wise Feed-Forward Network.

**Dropout Regularization and Hierarchical Stacking**
- Identify the three specific locations where dropout regularization is applied in the Transformer Encoder, state the purpose of each, and recall the default dropout rate.
- Explain how stacking encoder blocks yields hierarchical abstraction from early layers to deeper layers, and name representative language, vision, and scientific protein models built on encoder stacks.

### The Transformer Decoder Block
**Autoregressive Generation Pipeline**
- Contrast how the decoder operates during generation versus the encoder, specifying the two conditioning sources and stopping criterion.
- **Worked Example:** Trace how a Transformer decoder generates the French translation `"le chat dort"` step by step starting from a beginning-of-sequence start token `<START>`.

**Three Sublayers of the Decoder Block**
- Describe the three stacked sublayers of a Transformer Decoder block in order from bottom to top.
- Explain how Masked Self-Attention prevents look-ahead leakage during parallel training using pre-softmax masking.
- Explain how Multi-Head Cross-Attention routes Queries, Keys, and Values between the encoder and decoder to ground generation in the source sequence.
- Explain the functional role of the decoder's Position-Wise FFN as a factual memory store in deep stacks.

**Deep Decoder Stability (Pre-LN vs. Post-LN)**
- Explain why Pre-LN combined with residual skip connections is essential for training very deep decoder architectures.

**Output Projection, Softmax, and Decoding Strategies**
- Trace how final decoder hidden states are transformed into vocabulary probabilities and converted into generated tokens.
- Compare greedy decoding, top-$k$ sampling, and temperature sampling.

## 5.4 Complete Transformer Architecture

### End-to-End Encoder–Decoder Assembly
- Enumerate the four core composable pillars of the full Transformer architecture.
- Trace the complete end-to-end data flow through the $N$-layer Encoder and $N$-layer Decoder stacks.

### Unified Q–K–V Attention Routing
- Compare Bidirectional Self-Attention, Masked Self-Attention, and Cross-Attention in terms of location, sources of $Q$, $K$, and $V$, masking strategy, and functional role.

### Training Objectives, Parallel Loss Computation, and Scaling Laws
- Explain how causal masking and Cross-Entropy Loss enable parallel training across all target tokens and drive predictable scaling laws with data, parameters, and compute.
- Analyze when organizations still choose classical Machine Learning over Transformer-based LLMs in production, and explain how ML, Deep Learning, and Transformers connect to Generative AI and Agentic AI.

## 5.5 Experiential Learning: Implementing Self-Attention and Multi-Head Attention from Scratch in PyTorch

### Problem Framing and Objectives
- State the three core benefits of replacing recurrence with self-attention and explain why implementing attention from scratch is valuable despite built-in library modules.

### Scaled Dot-Product Attention Implementation
- Write the PyTorch implementation of `scaled_dot_product_attention(Q, K, V, mask=None)`, including dimensional scaling, optional pre-softmax masking, Softmax normalization, and value aggregation.
- Predict the output tensor shape, attention weight shape, and row-sum invariant for a given `(batch, seq, d_k)` input.

### Single-Head Self-Attention Module
- Design a PyTorch `SelfAttention(nn.Module)` class with learned projection layers and trace input, output, and attention-map shapes.

### Multi-Head Attention from Scratch
- Design a PyTorch `MultiHeadAttention(nn.Module)` class covering the divisibility constraint, head-splitting reshape/transpose logic, 2D mask broadcasting, head recombination, and output projection.
- Explain how the same `forward(query, key, value, mask=None)` signature supports both self-attention and cross-attention.

### Causal (Look-Ahead) Masking Demonstration
- Implement `causal_mask(seq_len)` and describe the resulting pattern in the post-softmax attention weight matrix.

### Cross-Check Against PyTorch's `nn.MultiheadAttention`
- Explain how to validate a from-scratch multi-head attention module against PyTorch's built-in `nn.MultiheadAttention`, including why exact numerical values differ, how mask polarity conventions differ between custom and built-in implementations, and how to handle scalar conversion on gradient-tracking tensors.

### Practice Exercise
- **Exercise:** Using the from-scratch `SelfAttention` and `MultiHeadAttention` implementations built in `Module_5_EL_.ipynb`, replace the random dummy tensors with a different form of input data (for example, embedded real token sequences or custom structured feature batches of varying sequence lengths and batch sizes). Run both your from-scratch `MultiHeadAttention` and PyTorch's built-in `nn.MultiheadAttention` on the new data (with and without causal masking), and verify whether output shapes, row-wise Softmax normalization, and zero future-token attention weights remain consistent.
