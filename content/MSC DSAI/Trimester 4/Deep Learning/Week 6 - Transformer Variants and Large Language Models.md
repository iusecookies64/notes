# 6.1 Transformer Variants and Encoder-Only Models

## The Classic Transformer Foundation

Every major modern AI system—from conversational assistants to high-precision semantic search engines—traces its lineage back to a single architectural blueprint: the original Transformer introduced in the 2017 paper *Attention Is All You Need*. Before the Transformer, sequence modeling relied heavily on Recurrent Neural Networks (RNNs), LSTMs, and GRUs, which processed text strictly one token at a time. That sequential bottleneck prevented parallelization across modern accelerators and made long-range context difficult to preserve.

The original Transformer disrupted Natural Language Processing (NLP) by combining an encoder stack and a decoder stack around three foundational mechanisms:

1. **Self-Attention:** Replaces slow sequential recurrence by allowing every token in a sequence to interact with and weigh its relationship against every other token simultaneously.
2. **Cross-Attention:** Acts as a dynamic bridge during sequence generation, allowing the decoder to "look back" across the encoder's complete output representation so the generated text stays grounded in the source input.
3. **Positional Encoding:** Because parallel attention has no inherent sense of token order or time, positional encodings inject sequence-order coordinates directly into the input embeddings without relying on recurrent loops or rigid convolutions.

Notice how clean that pipeline is: input tokens combine with positional encodings, flow through the encoder's self-attention and feed-forward layers, pass across the cross-attention link into the decoder, and emerge as the target output sequence. Even more importantly, while the original architecture used both stacks together, researchers quickly realized that isolating or recombining these blocks produces three distinct model families—each with its own superpower. Despite their structural divergence, all three variants share the exact same core building blocks of self-attention and position-wise feed-forward networks.

## Three Primary Transformer Design Variants

Why do we not just use a single Transformer layout for every NLP problem? Because understanding a piece of text and generating new text place fundamentally different demands on how information should flow between tokens. Choosing the wrong variant leads to poor performance or wasted compute; choosing the right one aligns the architecture's attention pattern directly with the structure of the task.

### Encoder-Only Models

Imagine reading a sentence where the entire paragraph is visible to your eyes at the exact same instant. That is how an **Encoder-Only** model operates. It retains only the encoder stack of the original Transformer and strips away the decoder entirely.

> [!abstract] Definition: Encoder-Only Transformer
> An **Encoder-Only Transformer** is a Transformer variant composed exclusively of stacked encoder layers utilizing **unmasked, fully bidirectional self-attention**. Every token at position $i$ attends simultaneously to all tokens to its left ($j < i$) and all tokens to its right ($j > i$), producing deeply contextualized representations optimized for language comprehension rather than open-ended generation.

Because every token draws context from both directions at once, encoder-only frameworks are powerhouses for text comprehension, extraction, and semantic mapping. They excel at:

- **Text classification and sentiment analysis**, where a global understanding of the input determines its label.
- **Named Entity Recognition (NER)**, which scans paragraphs and documents to locate specific entities such as names of people, places, or countries.
- **Semantic similarity search and dense embeddings**, mapping words and passages with similar meanings close together in a continuous vector space for search engines.

The canonical representative of this family is **BERT** (Bidirectional Encoder Representations from Transformers). Because its attention is completely unmasked, an encoder-only model is designed for understanding and representation—not open-ended autoregressive text generation.

### Decoder-Only Models

Now flip the objective from deep hindsight to structured prediction. Suppose you want a model to write code, hold a conversation, or compose an essay one word at a time. For this, we remove the encoder stack and cross-attention layers altogether, leaving a **Decoder-Only** architecture.

> [!abstract] Definition: Decoder-Only Transformer
> A **Decoder-Only Transformer** is a Transformer variant composed exclusively of stacked decoder layers governed by a **causal mask**. Each token at step $t$ is strictly restricted to attending to itself and preceding tokens ($j \le t$), blocking any visibility into future tokens ($j > t$) and enforcing left-to-right **autoregressive generation**, where the token produced at step $t$ becomes part of the input context for step $t + 1$.

This causal constraint turns the model into a pure generative engine. By funneling all capacity into predicting what comes next, decoder-only architectures such as the **GPT** family, **Llama**, and **Claude** have become the dominant backbone of modern Large Language Models (LLMs), powering chat interfaces, automated code synthesis, and creative writing.

### Encoder-Decoder Models

What if your problem demands *both* deep bidirectional comprehension of an input and tightly controlled generation of a distinct output? Consider translating a paragraph from French to English or summarizing a dense legal document. Here, you want to read the entire source text bidirectionally before generating the target text word by word. That is exactly what an **Encoder-Decoder** model provides.

> [!abstract] Definition: Encoder-Decoder Transformer
> An **Encoder-Decoder Transformer** retains the classic dual-stack architecture: a bidirectional encoder builds a rich contextual representation of the entire source sequence, and an autoregressive, causally masked decoder generates the target sequence while continuously querying the encoder's output through **cross-attention** layers.

Think of this variant as a coordinated translation team: the encoder locks down the complete meaning and nuance of the source text, and the decoder consults that contextual map at every generation step. Models like **T5** and **BART** represent this family and serve as the gold standard for sequence-to-sequence tasks such as machine translation, abstractive text summarization, and extracting pinpoint answers from dense reference passages.

### Architectural Comparison and Selection Criteria

Lining all three paradigms side by side makes their structural trade-offs immediately clear:

| Variant | Attention Mechanism | Autoregressive Generation | Core Strengths & Typical Tasks | Representative Models |
| :--- | :--- | :--- | :--- | :--- |
| **Encoder-Only** | Unmasked bidirectional self-attention | No (comprehension-focused) | Text classification, sentiment analysis, NER, dense embeddings, semantic search | BERT, DistilBERT |
| **Decoder-Only** | Causally masked (unidirectional) self-attention | Yes (pure next-token loop) | Chat, open-ended text generation, creative writing, code synthesis | GPT family, Llama, Claude |
| **Encoder-Decoder** | Bidirectional encoder self-attention + causal decoder self-attention + cross-attention | Yes (conditioned on encoded source) | Machine translation, document summarization, reference-based question answering | T5, BART |

When deciding which variant to deploy in practice, let the task and resource budget guide your architecture:

1. **Match the attention flow to the task:** Use bidirectional encoder-only layouts for semantic understanding and classification, causal decoder-only layouts for open-ended creation and frontier LLM workflows, and encoder-decoder layouts for structured source-to-target transformations.
2. **Reuse a shared foundation:** Because all variants share the same self-attention and feed-forward core, you can often keep the underlying architecture constant while adapting it to new data domains.
3. **Respect hardware and latency constraints:** Even though decoder-only LLMs scale extraordinarily well, loading a massive generative LLM for a narrow classification or translation task can waste compute, memory, and latency. Compact encoder-only or encoder-decoder architectures often remain far more efficient for targeted production jobs.

## BERT and Deep Bidirectional Understanding

### The Context Bottleneck of Unidirectional Models

To appreciate why Google's 2018–2019 introduction of BERT (Devlin et al., 2019) reshaped NLP, consider the fundamental limitation of earlier unidirectional language models. A model restricted to reading strictly left-to-right (or strictly right-to-left) must interpret every word using only half of its surrounding clues. When a word has multiple distinct meanings, reading in only one direction forces the model to guess blind.

> [!example] Example: Word-Sense Disambiguation of "Bank"
> Consider the polysemous word `"bank"` appearing in two different contexts:
> 1. A sentence referring to a **river bank** (the edge of a river).
> 2. A sentence referring to a **deposit bank** (a financial institution where money is deposited).
>
> Explain why a strictly left-to-right unidirectional model struggles to disambiguate `"bank"`, and how BERT's encoder-only architecture resolves the ambiguity.

**Solution:**
Suppose a left-to-right model encounters the token `"bank"` before the clarifying words `"river"` or `"deposit"` appear later in the sentence. At the exact moment it computes the representation of `"bank"`, the model has access only to preceding tokens and is completely blind to the upcoming context, leaving the word's meaning unresolved. In contrast, BERT processes the entire sequence through an unmasked Transformer encoder stack simultaneously in both directions. Every token attends to both its left and right neighbors at once, pulling the representation of `"bank"` cleanly toward the geographical cluster when paired with `"river"` or toward the financial cluster when paired with `"deposit"`. $\blacksquare$

### Pre-Training Objective 1: Masked Language Modeling (MLM)

Bidirectional reading solves lexical ambiguity, but it immediately introduces a subtle training trap. Why can't we train a bidirectional encoder using standard next-word prediction? Because if a model can see both left and right across multiple layers, each token would trivially "see itself" (information leakage from the future), allowing the network to cheat without learning any genuine linguistic structure.

BERT's creators solved this leakage problem with an elegant self-supervised cloze task: **Masked Language Modeling (MLM)**.

> [!abstract] Definition: Masked Language Modeling (MLM)
> **Masked Language Modeling** is a self-supervised pre-training objective for bidirectional encoders in which $15\%$ of the tokens in an input sequence are randomly selected and hidden before entering the network—most replaced with a dedicated `[MASK]` token. The bidirectional encoder processes the partially corrupted sequence using the remaining $85\%$ unmasked tokens as context, and an output softmax layer predicts the original identity of each masked token over the vocabulary.

In plain language, MLM turns raw text into a massive "fill-in-the-blank" exam. Because only $15\%$ of tokens are corrupted, the encoder still enjoys rich, intact bidirectional context from the other $85\%$ of the sentence—yet it is physically prevented from peeking at the answer for any masked position. To succeed across millions of sentences, the encoder is forced to master syntax, collocations, and nuanced word-level semantics.

### Pre-Training Objective 2: Next Sentence Prediction (NSP)

Understanding individual words in a sentence is powerful, yet real language tasks—like question answering or textual inference—require understanding how one sentence logically follows another across a document. To capture this inter-sentence coherence, BERT trains concurrently on a second objective: **Next Sentence Prediction (NSP)**.

> [!abstract] Definition: Next Sentence Prediction (NSP)
> **Next Sentence Prediction** is a binary classification pre-training objective in which the model receives pairs of sentences $(A, B)$:
> - In $50\%$ of training pairs, sentence $B$ is the actual consecutive sentence following sentence $A$ in the original corpus (labeled `IsNext`).
> - In the remaining $50\%$ of pairs, sentence $B$ is a random sentence sampled from elsewhere in the corpus (labeled `NotNext`).
>
> The model predicts whether $B$ genuinely follows $A$, encouraging the encoder stack to learn document-level coherence and inter-sentence relationships.

Together, MLM and NSP complement each other cleanly: MLM builds fine-grained token-level representations, while NSP teaches the encoder to reason across sentence boundaries.

### BERT's Two-Phase Operational Workflow

The real engineering breakthrough of BERT is not just how it reads, but how it separates expensive general learning from inexpensive task adaptation through a two-phase transfer learning pipeline:

1. **Phase 1 — Pre-Training:** The encoder stack is trained once at high computational cost on gigantic unlabeled text corpora—specifically **BooksCorpus** and **English Wikipedia**, totaling over $3.3\text{ billion}$ words. By solving millions of MLM and NSP tasks, BERT builds a robust, general-purpose language backbone.
2. **Phase 2 — Fine-Tuning:** Rather than training a new model from scratch for every problem, practitioners take the pre-trained BERT backbone, attach a lightweight task-specific output layer on top, and run a brief supervised training pass on a small labeled dataset.

> [!summary] Key Takeaway: The Encoder-Only Paradigm
> BERT proved that a single expensive pre-training run on unlabeled text unlocks fast, low-cost fine-tuning across downstream language understanding benchmarks—resetting state-of-the-art performance on text classification, question answering, and Named Entity Recognition in a fraction of the time and compute previously required.

---

# 6.2 Decoder-Only Models and Large Language Models (LLMs)

## The Architectural Shift to Decoder-Only Models

For years, the two-stack encoder-decoder design was regarded as the gold standard of sequence modeling. So why did frontier AI labs—building systems like GPT, Llama, and Claude—make the bold decision to strip away the encoder stack completely?

As models scaled into the billions of parameters, engineers discovered that maintaining two separate stacks connected by intricate cross-attention layers added architectural complexity without matching scaling returns. Replacing that dual stack with a single, uniform column of identical decoder blocks brought three compelling advantages:

- **Architectural simplicity:** Fewer distinct component types to engineer, balance, and distribute across GPU clusters.
- **Unified compute focus:** Every parameter and floating-point operation is dedicated to a single generative objective.
- **Exceptional scalability:** Uniform decoder stacks scale smoothly and predictably to massive parameter counts and trillion-token corpora.

## Autoregressive Generation and Causal Masking

### Autoregressive Next-Token Prediction Loop

How can a model designed to do just one thing—predict the next token—write working Python code, answer multi-step reasoning questions, or hold an open-ended dialogue? The trick is that a decoder-only model reframes *every* problem as a text completion puzzle.

Given a prompt, generation unfolds through a four-stage **autoregressive loop**:

1. **Input Sequence:** Feed the current sequence of tokens (initially the user prompt) into the model.
2. **Forward Pass:** Run a forward pass through the stacked decoder blocks to compute contextual hidden states.
3. **Probability Distribution:** Project the final hidden state to vocabulary-wide logits and convert them into a probability distribution over all possible next tokens.
4. **Sample and Append:** Select the next token from the distribution, append it to the running context sequence, and feed the expanded sequence straight back into Stage 1.

This cycle repeats step by step until the model generates a dedicated end-of-sequence token or reaches a configured stop condition.

### Mathematical Formulation of Causal Masking

While generation happens one token at a time during inference, training sequentially like that would be unbearably slow. During training, we want to feed the *entire* training sequence through the decoder in parallel so GPUs can compute loss at every position simultaneously.

Here we hit the decoder's version of the leakage problem: during a parallel training pass, position $2$ must not be allowed to look ahead at positions $3$ or $4$, or it would trivially copy the ground-truth next token instead of learning to predict it. We enforce this strict temporal boundary using a **causal mask** (also called an upper-triangular look-ahead mask).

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

Notice how mathematically tidy that is: on and below the main diagonal ($j \le i$), attention flows freely so each token sees itself and all past history; strictly above the diagonal ($j > i$), setting scores to $-\infty$ zeroes out all future probabilities after softmax, guaranteeing temporal integrity even when the entire sequence is trained in parallel.

### End-to-End Data Flow in a GPT-Style Decoder

Putting every piece together, we can trace the complete journey of text through a modern GPT-style decoder-only Transformer:

1. **Tokenization:** Raw text enters the Tokenizer and is converted into a sequence of discrete integer token IDs.
2. **Embeddings and Positional Coordinates:** Each token ID is mapped to a dense semantic embedding vector and combined with its positional encoding.
3. **Stacked Decoder Blocks ($N$ Layers):** The tensor passes sequentially through $N$ identical Transformer decoder blocks, each containing a **causal self-attention layer** followed by a **position-wise feed-forward network**.
4. **Vocabulary Projection:** The final decoder block outputs contextual hidden states, which a linear projection layer maps into an array of raw unnormalized scores (**logits**) spanning the entire vocabulary.
5. **Softmax and Sampling:** A softmax layer transforms the logits into a clean probability distribution over the vocabulary; a decoding rule selects the next token, appends it to the context, and restarts the autoregressive loop.

## Foundations of Large Language Models

### Next-Token Prediction at Scale

For a long time, skeptics argued that scaling up a next-token predictor would merely produce a bigger, more expensive parrot. Modern Large Language Models proved the opposite. During pre-training, base models such as **Llama 3** process trillions of tokens drawn from books, web pages, and open-source codebases. On every window of text, the model predicts the vocabulary-wide distribution for the next token, compares its prediction against the true token, and updates its parameters via backpropagation.

Repeating this simple objective billions of times across vast, diverse corpora forces the network to internalize far more than surface word statistics: to accurately predict the next token in a math proof, a software repository, or a historical essay, the network must acquire human syntax, semantic nuance, an internal repository of world facts, and logical reasoning patterns.

> [!example] Example: Next-Token Prediction Distribution
> Suppose a pre-trained decoder-only LLM receives the partial input context:
> `"the cat sat on the"`
> Describe how the model produces its next-token prediction and how candidate vocabulary words are ranked.

**Solution:**
The model tokenizes `"the cat sat on the"`, runs a single forward pass through its $N$ causally masked decoder blocks, projects the final hidden state of the last token to vocabulary-wide logits, and applies softmax to form a conditional probability distribution $P(w \mid \text{"the cat sat on the"})$ over every token in its vocabulary. Guided by linguistic patterns learned during pre-training, the distribution assigns the highest probability mass to contextually natural continuations—ranking `"mat"` substantially higher than less typical but plausible alternatives such as `"rug"` or `"roof"`, while assigning near-zero probability to syntactically or semantically incompatible words. $\blacksquare$

### Neural Scaling Laws and Compute-Optimal Training (Chinchilla)

Training a frontier LLM can cost millions of dollars in compute. No engineering team wants to launch a multi-month training run blind and hope the final loss is acceptable. Fortunately, empirical deep learning research uncovered remarkably predictable blueprints known as **Neural Scaling Laws**.

> [!theorem] Power-Law Scaling and the Chinchilla Compute-Optimal Principle
> As model parameter count $N$, training dataset size $D$ (measured in tokens), or training compute budget $C$ increases, a Large Language Model's test loss $L$ decreases smoothly as a **power law**—appearing as a straight downward-sloping line on a log-log plot.
>
> Under the standard Transformer training compute approximation:
> $$
> C \approx 6 N D
> $$
> DeepMind's **Chinchilla** study established that scaling parameter count $N$ alone produces severely undertrained models that waste compute. To achieve **compute-optimal** performance for a fixed budget $C$, training data volume $D$ must scale in direct proportion to parameter count $N$.

Why is $C \approx 6ND$ so valuable in engineering practice? Because the power-law trend is stable across orders of magnitude, AI labs can run inexpensive pilot experiments on small models, fit the scaling curve, and accurately forecast the final test loss of a massive full-scale model *before* committing millions of dollars of GPU time. The Chinchilla finding also reshaped industry priorities: a giant model starved of data is less capable—and far more expensive to run—than a smaller model trained on proportionally more tokens.

### Emergent Abilities and the Measurement Debate

While scaling laws let us forecast smooth drops in cross-entropy loss, downstream task performance sometimes exhibits a startlingly different curve: **Emergent Abilities**.

> [!abstract] Definition: Emergent Ability
> An **emergent ability** is a capability that is virtually absent (near random or flat performance) in smaller language models, yet appears abruptly once model scale crosses a critical threshold—behaving like a qualitative phase shift without any explicit architectural or code changes.

Canonical examples of abilities that surface at large scale include:

- **Multi-step arithmetic and advanced calculus**, where the model chains together intermediate logical steps.
- **In-Context Learning (ICL)**, where the model learns to perform an entirely new task on the fly from just a few input-output examples placed inside the prompt—without updating a single network weight.

> [!warning] Open Scientific Debate: Is Emergence a Metric Artifact?
> Researchers remain actively divided on whether emergent abilities represent true sudden phase transitions. One prominent critique argues that sharp performance jumps can be an artifact of **rigid, discontinuous evaluation metrics** (such as strict all-or-nothing exact-match accuracy). Under a strict metric, a model that gets $90\%$ of a multi-step reasoning chain right still scores $0$, concealing steady, smooth underlying progress until the model finally clears the last hurdle—whereas graded or partial-credit accuracy measures reveal more continuous improvement.

### Beyond Raw Scale: Data Quality, Alignment, and Inference Efficiency

As the LLM ecosystem has matured, three major insights have moved the field far beyond naive parameter scaling:

1. **Data Quality Over Raw Quantity:** Overtraining a smaller, well-designed model on tightly curated, high-quality datasets consistently outperforms training a much larger model on noisy web scrapes.
2. **Post-Training Alignment (SFT and RLHF):** Pure next-token pre-training yields a *base model* that simply autocompletes text—it is not yet a helpful, safe assistant. Turning a base model into a practical conversational system requires an alignment pipeline consisting of **Supervised Fine-Tuning (SFT)** followed by **Reinforcement Learning from Human Feedback (RLHF)** (covered in deeper detail in later fine-tuning modules).
3. **The Efficiency Frontier:** Industry priorities are shifting from *"bigger is better"* to *"efficient is better."* Real-world deployment evaluates models not just by benchmark scores, but by **inference cost**, **latency** (the wall-clock time, in milliseconds or seconds, required to produce a response), and hardware deployment constraints.

---

# 6.3 Advanced Transformer Techniques and Tokenisation

## Hardware Bottlenecks in Standard Self-Attention

Up to this point, self-attention has looked almost magical. So what goes wrong when we try to scale a Transformer from a short paragraph to an entire book or codebase? It slams straight into a brutal mathematical and hardware wall.

In standard scaled dot-product attention, every token in a sequence of length $T$ computes an attention score with every other token, forming a $T \times T$ attention matrix. Both time and memory therefore scale quadratically:

$$
\text{Complexity} = O(T^2)
$$

Double your sequence length $T$, and your attention memory footprint quadruples. Yet the deepest surprise emerges only when you profile a modern GPU running standard attention: the bottleneck is **not** arithmetic speed. Modern GPU tensor cores perform matrix multiplications at blistering speed, yet they spend most of their time sitting idle, starved for data moving back and forth across the GPU memory bus. In hardware terms, standard attention is **memory-bandwidth bound** (I/O-bound), not compute bound.

> [!note] The 61% Rule of GPU Attention Profiling
> Profiling standard Transformer execution reveals a striking imbalance known as the **61% Rule**:
> - Dense matrix multiplications account for **$99\%$** of all raw arithmetic operations (FLOPs).
> - Yet memory traffic management (reading and writing intermediate tensors between slow High Bandwidth Memory and compute units) consumes **$61\%$** of total runtime.

Any serious effort to accelerate Transformers at long context lengths must therefore attack memory traffic and quadratic memory growth—not just FLOP counts.

## Hardware-Aware and Architectural Efficiency Innovations

### FlashAttention: Tiling and Recomputation

Introduced in 2022, **FlashAttention** took a remarkably clean approach: instead of approximating attention and sacrificing accuracy, it computes **exact** mathematical attention dramatically faster by redesigning the algorithm around the GPU's physical memory hierarchy.

A modern GPU has a large, relatively slow main memory (**High Bandwidth Memory, or HBM**) and a tiny, ultra-fast on-chip cache (**SRAM**). Standard attention repeatedly materializes the giant $T \times T$ attention matrix in HBM, reads it back for softmax, writes it out again, and reads it back to multiply by $V$. FlashAttention eliminates those expensive HBM round-trips using two tightly coupled techniques:

1. **Tiling:** Breaks the large Query ($Q$), Key ($K$), and Value ($V$) matrices into compact blocks ("tiles") small enough to fit completely inside ultra-fast on-chip SRAM. Attention blocks are computed directly in SRAM and accumulated incrementally without ever writing the full $T \times T$ attention matrix out to HBM.
2. **Recomputation:** During the backward pass of training, standard attention loads the giant saved attention matrix from HBM to compute gradients. FlashAttention refuses to store that intermediate matrix at all; instead, it saves only tiny block-level normalization metadata and cheaply recomputes the attention blocks on the fly inside SRAM during backpropagation.

In essence, FlashAttention trades a small amount of cheap, abundant arithmetic compute for massive reductions in slow memory I/O—achieving major speedups and linear memory usage with zero loss in numerical exactness.

### Sparse Attention: DSA and NSA

FlashAttention keeps every token attending to every other token, which still performs $O(T^2)$ arithmetic work. A complementary strategy is **Sparse Attention**, motivated by a simple observation: in a long document, most pairs of tokens have virtually zero semantic connection, so computing dense all-to-all attention wastes both memory and compute. By zeroing out inactive connections and attending only to the most relevant subset of tokens, sparse attention shortens the effective sequence length and breaks the quadratic memory wall.

Sparse attention is implemented through two main paradigms:

- **Data-Dependent Sparse Attention (DSA):** Dynamically evaluates token relevance at runtime and selects only the top-$k$ most critical tokens for each query to attend to.
- **Neural Sparse Attention (NSA):** Enforces structured, hierarchical local attention windows using fixed algorithmic sparsity patterns, keeping memory access regular and hardware-friendly.

### Structural Interventions Beyond Attention

Beyond optimizing the attention matrix itself, modern frontier architectures deploy three major structural interventions that each target a distinct scaling bottleneck:

1. **Mixture of Experts (MoE):** Replaces the single dense feed-forward network inside each Transformer block with multiple specialized "expert" sub-networks paired with a dynamic **router**. For each token, the router activates only the best-matching expert(s). This dramatically expands total parameter capacity (knowledge storage) without increasing active compute cost per token.
2. **Latent KV Compression / Multi-Head Latent Attention (MLA):** During autoregressive generation, caching past Keys and Values (the KV cache) grows linearly with context length and saturates memory bandwidth. MLA compresses the bulky KV cache into a compact, low-rank latent vector per token, slashing memory footprint and bandwidth pressure at inference time.
3. **Hybrid Stacks:** Interleaves standard long-context self-attention layers with linear-time sequence layers such as **State Space Models (SSMs)**, combining the precision recall of attention with the linear-time efficiency of recurrent/state-space processing.

| Efficiency Technique | Primary Bottleneck Targeted | Core Mechanism | Exact or Structural Change? |
| :--- | :--- | :--- | :--- |
| **FlashAttention** | GPU HBM memory I/O bandwidth ($61\%$ rule) | Tiling $Q, K, V$ into fast SRAM + backward-pass recomputation | Exact attention (hardware-aware I/O optimization) |
| **Sparse Attention (DSA / NSA)** | Quadratic $O(T^2)$ sequence scaling | Attend only to top-$k$ dynamic tokens (DSA) or fixed hierarchical local windows (NSA) | Sparse approximation of full attention |
| **Mixture of Experts (MoE)** | Feed-forward compute vs. parameter capacity | Dynamic router dispatches each token to specialized FFN experts | Conditional computation in FFN layers |
| **Latent KV Compression (MLA)** | Inference KV-cache memory & bandwidth | Downsamples KV cache into a low-rank latent vector per token | Low-rank compression of KV cache |
| **Hybrid Stacks** | Long-context runtime scaling | Interleaves standard attention layers with linear-time layers (e.g., SSMs) | Mixed-layer backbone architecture |

> [!summary] Hardware-Software Co-Design
> Modern efficient Transformers demonstrate a unifying engineering principle: frontier AI performance no longer comes solely from abstract mathematical ideas, but from **co-designing model architectures to align directly with underlying hardware memory hierarchies**.

## Tokenization and Vocabulary Construction

### The Vocabulary Crisis: Word-Level vs. Character-Level vs. Subword

Neural networks do not read raw letters or words—they operate exclusively on discrete numeric vectors. Every NLP pipeline therefore begins at a critical gateway: **Tokenization**, which splits raw text into discrete units and maps each unit to an integer ID from a fixed vocabulary.

Why is designing a tokenizer surprisingly tricky? Consider the two naive extremes:

- **Word-Level Tokenization:** Assigns every unique word in a language its own integer ID. Because human language contains millions of words, inflections, technical terms, and typos, the vocabulary explodes in size—and the moment a deployed model encounters a rare word or minor misspelling, it triggers an **Out-Of-Vocabulary (OOV)** failure.
- **Character-Level Tokenization:** Assigns an ID to each individual letter or symbol. This eliminates OOV errors completely, but causes sequence lengths $T$ to explode (magnifying the $O(T^2)$ attention cost) and dilutes semantic meaning across long chains of isolated characters.

The modern solution sits cleanly between the two extremes: **Subword Tokenization**, which aims to build a compact, fixed-size vocabulary capable of representing *any* text string with zero unknown tokens while keeping sequence lengths short and morphologically meaningful.

### Byte Pair Encoding (BPE)

Originally invented as a data compression algorithm (and adapted to NLP in the classic Sennrich et al. work), **Byte Pair Encoding (BPE)** is the bottom-up, frequency-driven backbone popularized by the **GPT** family.

> [!abstract] Definition: Byte Pair Encoding (BPE)
> **Byte Pair Encoding** constructs a subword vocabulary iteratively from the bottom up:
> 1. Initialize the base vocabulary with every individual character present in the training corpus.
> 2. Scan the corpus and count all co-occurring adjacent pairs of tokens.
> 3. Merge the single most frequent adjacent pair into a new subword token and add it to the vocabulary.
> 4. Repeat Steps 2–3 until the vocabulary reaches the target size $|V|$.

Because frequent stems, prefixes, and suffixes co-occur repeatedly across text, BPE naturally discovers meaningful linguistic morphemes without hand-crafted grammar rules.

> [!example] Example: Morphological Decomposition via BPE
> Show how a BPE tokenizer handles a relatively rare derived word like `"unhappiness"` while keeping sequence length short and avoiding an out-of-vocabulary failure.

**Solution:**
Starting from individual characters and applying learned frequency-based merge rules, BPE fuses frequent character sequences into common morpheme-level subwords—splitting `"unhappiness"` cleanly into `["un", "happi", "ness"]`. Even if the exact full word `"unhappiness"` never appeared often enough to earn its own vocabulary entry, the tokenizer represents it in just three meaningful subword tokens, preserving semantic intent (negation prefix + root + noun suffix) while preventing sequence-length explosion. $\blacksquare$

### WordPiece

When Google built **BERT**, its engineers opted for a statistically driven variation on subword merging called **WordPiece**. While BPE greedily merges whichever adjacent pair appears most often by raw frequency count, WordPiece asks a smarter probabilistic question: *which merge increases the likelihood of the training corpus the most?*

> [!abstract] Definition: WordPiece Tokenization
> **WordPiece** builds a subword vocabulary bottom-up by evaluating each candidate adjacent token pair using a **Pointwise Mutual Information (PMI)**-style score to select the merge that maximizes overall language model likelihood on the training data—prioritizing combinations with high informational value rather than sheer repetition. To distinguish word starts from word continuations, any subword occurring in the middle or end of a word is prefixed with dual hash symbols (`##`).

> [!example] Example: WordPiece Continuation Prefix (`##`)
> Illustrate how WordPiece tokenizes the inflected word `"playing"` using its continuation marker convention.

**Solution:**
WordPiece separates the word into its base root `"play"` (word-initial, no prefix) followed by the suffix token `"##ing"` (marked with `##` to indicate that it attaches directly to the preceding token without an intervening space), yielding `["play", "##ing"]`. $\blacksquare$

### SentencePiece

Both BPE and WordPiece share a subtle hidden assumption: before merging subwords, they rely on whitespace to split text into preliminary "words." That works smoothly for English, but breaks down completely for languages such as **Chinese**, **Japanese**, and **Thai**, which do not separate words with spaces.

**SentencePiece** removes this language-specific barrier altogether.

> [!abstract] Definition: SentencePiece
> **SentencePiece** is a language-agnostic tokenization framework that treats input text as a raw, unbroken **Unicode character stream** without language-specific pre-tokenization. Spaces are treated identically to ordinary characters and encoded explicitly using a dedicated meta-character (an underscore `_`). SentencePiece is **fully reversible** (detokenization reconstructs the exact original string) and supports either **BPE** or **Unigram** optimization internally.

Because it handles whitespace natively and works identically across scripts, SentencePiece is the standard choice for modern multilingual architectures such as **T5** and **mBERT**.

### Vocabulary Engineering Trade-Offs and Comparison

| Algorithm | Merge / Selection Criterion | Whitespace & Subword Notation | Primary Strength | Representative Models |
| :--- | :--- | :--- | :--- | :--- |
| **BPE** | Highest raw co-occurrence frequency of adjacent pairs | Relies on pre-tokenization (whitespace) | Simple, fast, captures morphological roots cleanly | GPT family |
| **WordPiece** | Maximum training-data language model likelihood (PMI-based score) | Relies on pre-tokenization; uses `##` prefix for non-initial subwords | Prioritizes high-information merges over raw repetition | BERT, DistilBERT |
| **SentencePiece** | Supports either **BPE** or **Unigram** optimization internally | Raw Unicode stream; encodes spaces with meta-character (`_`) | Fully reversible; works natively on non-spaced multilingual scripts (Chinese, Japanese, Thai) | T5, mBERT |

> [!note] Core Vocabulary Trade-Off: Memory vs. Sequence Length
> Choosing a vocabulary size $|V|$ involves a fundamental engineering trade-off:
> - **Larger vocabularies** pack more characters into each token, shortening effective sequence lengths $T$ and reducing quadratic self-attention cost.
> - **However**, larger vocabularies inflate the embedding lookup table and final output projection matrix, demanding significantly more GPU memory and parameter storage.

---

# 6.4 Inference and Decoding Strategies

## The Decoding Search Space Problem

Once a Large Language Model finishes its forward pass on your prompt, it does *not* hand back a finished sentence. It outputs a vector of probabilities spanning every single token in its vocabulary. The bridge between those raw probabilities and fluent, coherent human text is the **decoding strategy**.

Formally, given an input prompt $x$, the ideal goal of decoding is to discover the complete output sequence $y = (y_1, y_2, \dots, y_L)$ that maximizes the joint conditional probability:

$$
y^* = \arg\max_{y} P(y \mid x) = \arg\max_{y} \prod_{t=1}^{L} P(y_t \mid x, y_{<t})
$$

Why can't we just evaluate every possible sequence $y$ and pick the global winner? Look at the branching search tree: at step $1$, there are $|V|$ candidate tokens; at step $2$, there are $|V|^2$ paths; after $L$ steps, the search space contains $|V|^L$ possible sequences. Because this search space grows **exponentially** with sequence length $L$, exact global search is mathematically intractable.

In practice, we rely on approximate decoding algorithms, which divide cleanly into two families: **deterministic local optimization methods** and **stochastic sampling methods**.

## Deterministic Decoding Methods

### Greedy Search

The simplest approximation is **Greedy Search**: at every generation step $t$, ignore all future branching and pick the single token with the highest immediate probability:

$$
y_t = \arg\max_{w \in V} P(w \mid x, y_{<t})
$$

Greedy search is fast, deterministic, and easy to implement. Its flaw is severe **myopia**: a token that looks optimal at step $t$ can lock the model into a low-probability dead end—or trap it in boring, repetitive text loops—while overlooking a slightly lower-probability token at step $t$ that would have unlocked a much higher-scoring, more coherent continuation overall.

### Beam Search

To broaden that narrow horizon, **Beam Search** tracks $k$ parallel partial hypotheses simultaneously at every step, where $k$ is called the **beam width**. At each time step, every active hypothesis is expanded with candidate next tokens, and the algorithm retains only the top $k$ sequences with the highest cumulative probability scores, pruning all weaker branches.

Beam search noticeably improves grammatical structure and global coherence compared to greedy decoding. Yet both greedy search and beam search share a well-known failure mode in open-ended generation: maximizing likelihood too aggressively often yields dull, overly safe, or awkwardly repetitive loops—a phenomenon studied in depth by Holtzman et al. as *text degeneration*.

## Stochastic Sampling Methods

To escape repetitive deterministic loops and unlock natural, engaging language, we introduce controlled randomness—sampling the next token stochastically from the predicted probability distribution rather than always taking the argmax. Three core controls govern modern stochastic sampling.

### Temperature Scaling

Before converting raw logits $z = (z_1, \dots, z_{|V|})$ into probabilities via softmax, **Temperature Scaling** divides every logit by a positive scalar $T > 0$:

> [!abstract] Definition: Temperature Scaling
> Given raw vocabulary logits $z_i$ and a temperature parameter $T > 0$, the temperature-scaled softmax probability of token $w_i$ is:
> $$
> P_T(w_i) = \frac{\exp(z_i / T)}{\sum_{j=1}^{|V|} \exp(z_j / T)}
> $$
> - **$T > 1$ (High Temperature):** Flattens the distribution, raising the relative probability of less common words and increasing creative diversity.
> - **$T < 1$ (Low Temperature):** Sharpens the distribution, concentrating probability mass on the model's highest-confidence predictions for focused, conservative output.
> - **$T = 1$:** Preserves the unmodified model distribution.

Temperature alone carries a hazard: when $T > 1$ flattens the curve, thousands of implausible tokens sitting in the vocabulary's "long tail" collectively accumulate non-trivial probability mass, risking sudden nonsensical word choices.

### Top-k Filtering

To protect stochastic sampling from that chaotic long tail, **Top-$k$ Filtering** restricts sampling strictly to the $k$ most probable tokens (for instance, top $10$ or top $20$), sets all remaining token probabilities to zero, and renormalizes the truncated pool before sampling.

While top-$k$ prevents absurd low-probability words, its **static pool size $k$** creates a subtle mismatch with real language uncertainty:

- **When the model is highly confident** (a sharp, peaked distribution where only $2$ or $3$ tokens make sense), a fixed $k = 20$ forces $17$ poor, low-probability tokens into the candidate pool.
- **When the model is genuinely uncertain** (a flat distribution where $50$ words are equally valid creative continuations), a fixed $k = 20$ arbitrarily chops off valid options.

### Nucleus Sampling (Top-p)

To eliminate the rigidity of a static $k$, Holtzman et al. introduced **Nucleus Sampling**, widely known as **Top-$p$ Sampling**.

> [!abstract] Definition: Nucleus Sampling (Top-p)
> Given a cumulative probability threshold $p \in (0, 1]$ (commonly $p \approx 0.90$), **Nucleus Sampling** sorts vocabulary tokens in descending order of probability and forms the smallest top-ranked subset $V^{(p)} \subseteq V$ (the **nucleus**) whose cumulative probability mass meets or exceeds $p$:
> $$
> \sum_{w \in V^{(p)}} P(w \mid x, y_{<t}) \ge p
> $$
> Probabilities outside $V^{(p)}$ are zeroed out, the remaining probabilities inside $V^{(p)}$ are renormalized, and the next token is sampled from $V^{(p)}$.

Look at how gracefully nucleus sampling adapts to model confidence: when the model is highly certain and the distribution is razor-sharp, the nucleus automatically shrinks to just a handful of focused tokens; when the model is uncertain and the distribution flattens, the nucleus automatically expands to preserve rich diversity. That dynamic adaptability makes Top-$p$ sampling the preferred default strategy across modern generative AI systems.

## Aligning Decoding Parameters to Downstream Tasks

| Decoding Strategy | Category | Core Mechanism | Strengths | Limitations / Pitfalls | Best-Fit Tasks |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Greedy Search** | Deterministic | Picks single highest-probability token at each step | Extremely fast, deterministic | Myopic; prone to dull, repetitive loops | Fast factual lookup, strict coding baselines |
| **Beam Search** | Deterministic | Maintains top-$k$ cumulative-score hypotheses in parallel | Stronger global coherence than greedy | Higher compute; still vulnerable to safe/repetitive degeneration | Structured reasoning, math, translation |
| **Temperature ($T$)** | Stochastic modifier | Divides logits by $T$ before softmax | Smoothly dials focus ($T < 1$) vs. diversity ($T > 1$) | High $T$ alone admits chaotic long-tail tokens | Combined with Top-$k$ or Top-$p$ across tasks |
| **Top-$k$ Filtering** | Stochastic truncation | Samples only from fixed top-$k$ tokens | Prunes nonsensical long tail cleanly | Static $k$ fails to adapt to peaked vs. flat confidence | Controlled creative generation |
| **Nucleus (Top-$p$)** | Stochastic adaptive truncation | Samples from smallest prefix summing to $\ge p$ | Dynamically shrinks/expands pool with confidence | Requires tuning $p$ alongside $T$ | Natural dialogue, storytelling, general chat (modern default) |

Just like architectural selection, decoding choices must be driven by the task:

- **Precision-critical tasks** (logical reasoning, multi-step mathematics, factual code generation): favor deterministic strategies (Greedy or Beam Search) or low temperature ($T < 1$) where accuracy and predictability matter most.
- **Open-ended generative tasks** (natural dialogue, creative writing, storytelling): favor stochastic sampling combining Temperature with Top-$k$ or Top-$p$ Nucleus Sampling.

> [!note] Empirical Tuning in Practice
> There are no rigid universal cutoffs for $T$, $k$, or $p$. In production workflows (such as translation, chat, or summarization), choosing decoding hyperparameters is an iterative **trial-and-error** process: select a sensible baseline configuration, inspect outputs on representative validation prompts, and adjust until coherence and diversity hit the sweet spot.

---

# 6.5 Transfer Learning with Transformers

## Overcoming Historical NLP Bottlenecks

Before Transformers, building high-performing NLP models meant starting from scratch for nearly every domain—training one isolated model from day one for medical records, another from day one for legal briefs, and yet another for customer reviews. Why was general-purpose transfer learning so hard to achieve in early NLP? Two structural hurdles stood in the way:

1. **Static Word Embeddings:** Earlier embedding methods such as **Word2Vec** assigned every word a single, rigid vector regardless of context. Returning to our earlier example, `"bank"` received the exact same static coordinates whether it appeared inside a financial report or a description of a river.
2. **The Sequential RNN Bottleneck:** Recurrent Neural Networks processed text strictly token by token. Because step $t$ depended directly on step $t - 1$, RNNs could not be parallelized across modern GPUs, struggled to retain context over long sequences, and made web-scale general pre-training computationally infeasible.

## Multi-Head Self-Attention: The Engine of Contextual Transfer

The Transformer dismantled both bottlenecks simultaneously by replacing sequential recurrence with **Multi-Head Self-Attention**. Inside a single Transformer layer, data flows through four clean stages:

1. Raw text is segmented into discrete subword tokens.
2. Token embedding vectors are summed with positional encodings.
3. Learned linear projections map the inputs into parallel **Query ($Q$)**, **Key ($K$)**, and **Value ($V$)** matrices to compute multi-head attention.
4. A residual **Add & Norm** connection stabilizes the output and passes it into a position-wise feed-forward network.

At the mathematical heart of Stage 3 sits **Scaled Dot-Product Attention**:

> [!abstract] Definition: Scaled Dot-Product Attention
> Given Query matrix $Q$, Key matrix $K$ (each of key dimension $d_k$), and Value matrix $V$, **Scaled Dot-Product Attention** computes context-aware output representations as:
> $$
> \text{Attention}(Q, K, V) = \text{softmax}\!\left(\frac{Q K^\top}{\sqrt{d_k}}\right) V
> $$
> - The dot product $Q K^\top$ scores how strongly every token should attend to every other token in the sequence.
> - Dividing by $\sqrt{d_k}$ scales down large dot-product magnitudes so softmax does not saturate, stabilizing gradients during backpropagation.
> - Softmax normalizes the scores into attention weights, which compute a dynamic weighted sum of the Value vectors $V$.

Running this exact computation across **multiple independent attention heads in parallel** enables every layer of the network to simultaneously track syntactic structure, resolve word references, and synthesize deep context-aware semantics—producing dynamic embeddings where `"bank"` automatically shifts its coordinates based on its surroundings.

## The NLP ImageNet Moment: Pre-Train Once, Fine-Tune Anywhere

Parallel hardware execution plus dynamic contextual representations unlocked what the AI community calls the **"NLP ImageNet Moment"**—true general-purpose **Transfer Learning**. Instead of training narrow, isolated models from scratch, modern NLP follows a universal two-phase paradigm: *"Pre-train once, fine-tune anywhere."*

- **Phase 1 — Pre-Training:** Train a massive foundation model (such as BERT, GPT, or T5) once on billions of unlabeled tokens at high computational cost to internalize broad linguistic structure and world knowledge.
- **Phase 2 — Fine-Tuning:** Reuse those pre-trained weights, attach a small task-specific head on top, and train briefly on a targeted labeled dataset. Because the model already understands language, fine-tuning achieves near-state-of-the-art results on sentiment classification, translation, or question answering in just minutes on a single GPU.

A natural question arises when fine-tuning a pre-trained model on specialized data: *does adapting the model erase what it originally knew?* When fine-tuning focuses primarily on adapting the outer task-specific layers while leaving the core foundational layers largely intact (or gently updated at a small learning rate), the model retains its general pre-trained language capabilities while acquiring the new downstream skill.

## Evaluating Fine-Tuned Models and Choosing an Enterprise Strategy

### Verifying Transfer Learning Performance

After fine-tuning a model on domain-specific data, how do you verify that it actually learned the new knowledge *and* preserved its baseline capabilities? Two complementary checks are used together:

1. **Direct Probing (Qualitative Verification):** Query the fine-tuned model directly on test prompts derived from the newly introduced domain data to confirm accurate, sensible responses.
2. **Task-Specific Evaluation Metrics (Quantitative Verification):** Measure performance rigorously on held-out test data using standard metrics tailored to the task—for instance, accuracy, precision, recall, and a **confusion matrix** for text classification, or dedicated automated metrics for machine translation, summarization, and question answering.

### Pre-Training from Scratch vs. Fine-Tuning vs. RAG

In real-world enterprise deployments (such as building a specialized **banking** or **healthcare** chatbot), organizations face a crucial strategic choice: should they train a model from scratch, fine-tune an existing pre-trained model, or augment a generic model with external knowledge at runtime?

Because pre-trained models capture a static snapshot of knowledge from their training date, they can become outdated and hallucinate on recent events or newly changed policies (for example, updated RBI financial regulations). **Retrieval-Augmented Generation (RAG)** directly addresses this limitation by retrieving relevant, up-to-date policy or domain documents at runtime and supplying them as prompt context to an existing LLM—without ever retraining the base model's weights. Importantly, adding updated documents to a RAG knowledge base augments prior context rather than forcing a full model retrain, keeping periodic knowledge updates (e.g., every $6$ to $12$ months) dramatically cheaper than repeating pre-training.

| Enterprise Strategy | Core Mechanism | Data & Compute Cost | Handling Evolving Knowledge (e.g., New Regulations) | When to Choose |
| :--- | :--- | :--- | :--- | :--- |
| **Pre-Training from Scratch** | Train an entire LLM from random weights on massive domain/general corpora | Extremely high (massive GPU clusters & data curation) | Requires costly full retraining every $6$–$12$ months to stay current | Almost exclusively tech giants (Google, Microsoft, Meta, OpenAI) with massive infrastructure |
| **Fine-Tuning (Transfer Learning)** | Take a pre-trained backbone, attach/adapt outer task layers on labeled domain data | Low to moderate (minutes to hours on modest hardware) | Requires periodic re-fine-tuning if task distribution shifts | Adapting a base model to a specific structured task (classification, NER, domain tone/format) |
| **Retrieval-Augmented Generation (RAG)** | Keep generic LLM weights fixed; retrieve current external/policy documents as runtime context | Very low (no weight retraining required) | Cheaply update the external document store whenever policies or facts change | Small, mid-size, and large organizations needing accurate, real-time domain answers (e.g., banking/healthcare chatbots) |

> [!note] Industry Rule of Thumb
> Even large enterprises rarely train foundation models from scratch. The standard industry playbook is to adopt an existing pre-trained foundation model and combine **fine-tuning** (for task structure and behavior) with **RAG** (for dynamic, rapidly evolving organizational facts and policies).

---

# 6.6 Experiential Learning: Fine-Tuning DistilBERT for Sentiment Classification

## Problem Framing and Motivation: Why DistilBERT?

Full-scale Transformer encoders like BERT-Base deliver exceptional contextual accuracy, yet their parameter count and inference latency can be heavy for resource-constrained deployments. In this Experiential Learning lab (`Module_6_EL_.ipynb`), we implement an end-to-end transfer learning pipeline for binary sentiment classification using **DistilBERT**—introduced by Sanh et al. (2019) in *"DistilBERT, a distilled version of BERT: smaller, faster, cheaper and lighter."*

Through **knowledge distillation**, DistilBERT is trained as a compact student network matching the soft probability outputs of a full BERT-Base teacher. This yields an impressive efficiency profile:

- Retains **$97\%$** of BERT's language comprehension capabilities.
- Reduces parameter count by **$40\%$**.
- Runs **$60\%$** faster than full BERT.

Our lab walks through five engineering stages: (1) setting up the PyTorch and Hugging Face environment, (2) tokenizing raw movie-review text with `DistilBertTokenizerFast` and wrapping it into a PyTorch `Dataset`, (3) initializing `DistilBertForSequenceClassification` with pre-trained weights and a newly attached $2$-class head, (4) fine-tuning the model with `AdamW` and linear warmup scheduling, and (5) running sentiment inference on an unseen review.

> [!note] Hugging Face `Trainer` API vs. Explicit PyTorch Training Loop
> Notice an instructive engineering nuance in the notebook: the setup imports Hugging Face's high-level `Trainer` and `TrainingArguments` (alongside a `compute_metrics` callback), which in larger workflows automate gradient accumulation, evaluation intervals, scheduling, and device placement. In the executed training cell, however, the lab runs a **native PyTorch training loop** using `DataLoader`, `AdamW`, `get_linear_schedule_with_warmup`, and gradient clipping so that every mechanics step—forward pass, automatic loss computation, backpropagation, clipping, and scheduler stepping—remains completely transparent.

## Environment Setup and Dependencies

First, the notebook installs `tf-keras` (resolving `tf-keras-2.21.0` for Hugging Face compatibility in the SageMaker environment) and imports PyTorch, NumPy, and the Hugging Face `transformers` modules. Setting a fixed random seed (`torch.manual_seed(42)`) ensures reproducible initialization and batch shuffling.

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

Transformers expect tokenized integer inputs (`input_ids`) paired with an `attention_mask` (so padded positions are ignored during self-attention). We create a custom PyTorch `Dataset` subclass, `TextClassificationDataset`, that returns a dictionary of tensors—including `labels`—matching the exact interface expected by both PyTorch `DataLoader` and Hugging Face models.

We then define a lightweight $4$-sample binary sentiment dataset ($1$ = Positive, $0$ = Negative) and tokenize it using the pre-trained `distilbert-base-uncased` tokenizer (which uses lowercase WordPiece subword tokenization) with automatic truncation and padding capped at `max_length=128`.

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

Next, we define `compute_metrics(eval_pred)` to convert raw model logits into predicted class indices via `argmax` and compute classification accuracy. As highlighted during the Week 6 review Q&A, when moving to a real held-out test set, this exact function is where you should also plug in a **confusion matrix**, **precision**, and **recall** to verify classification quality beyond simple accuracy.

We then load the pre-trained checkpoint `distilbert-base-uncased` using `DistilBertForSequenceClassification.from_pretrained(..., num_labels=2)`. Pay close attention to the warning Hugging Face prints upon loading: it explicitly tells us that `pre_classifier.weight`, `pre_classifier.bias`, `classifier.weight`, and `classifier.bias` were **newly initialized** rather than loaded from the checkpoint. That message is transfer learning happening right before your eyes—the pre-trained DistilBERT encoder weights are preserved, while a fresh binary classification head is bolted onto the top, ready to be fine-tuned.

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

Before running the training loop, let's summarize the exact architecture and optimization hyperparameters configured in the notebook:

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

Notice a neat convenience in Hugging Face sequence classification models: passing `labels=labels` directly into `model(input_ids=..., attention_mask=..., labels=...)` automatically computes the cross-entropy loss and returns it via `outputs.loss`.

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

Look closely at that average loss progression: it starts near $\ln 2 \approx 0.693$ (random binary chance) at $0.7063$ in Epoch $1$, drops cleanly to $0.6631$ in Epoch $2$, and then rebounds slightly to $0.6817$ in Epoch $3$. As emphasized in the Week 6 review walkthrough, tracking epoch loss gives an immediate diagnostic signal: when loss stops decreasing and begins climbing back up (from $0.6631$ to $0.6817$), **stopping at Epoch 2** avoids wasting compute or degrading the weights further. Note also that because our demonstration uses only $4$ samples ($6$ total steps, $5$ of which are spent ramping up the learning rate during warmup), the loss fluctuations are naturally noisy compared to a full dataset.

## Inference Verification and Practical Takeaways

With fine-tuning complete, we switch the model into evaluation mode (`model.eval()`), disable gradient tracking (`torch.no_grad()`), tokenize an unseen positive review, apply `torch.softmax(logits, dim=-1)` to obtain class probabilities, and read off the predicted sentiment and confidence score.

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

The fine-tuned model correctly classifies the unseen sentence as **Positive** with **$50.46\%$ confidence**. Why is the confidence only modestly above $50\%$? Because the newly initialized classification head only saw $4$ labeled training sentences across $6$ gradient steps—just enough to tilt the decision boundary in the right direction, while demonstrating that larger labeled datasets are required to build sharp, well-calibrated probability margins.

### Key Takeaways from the Lab

1. **Knowledge Distillation Pays Off:** DistilBERT delivers Transformer-grade contextual understanding at $40\%$ fewer parameters and $60\%$ faster execution while preserving $97\%$ of BERT's comprehension.
2. **Input Tensor Contract:** Transformer classification heads require both `input_ids` and `attention_mask` produced by the matched pre-trained tokenizer.
3. **Transfer Learning Ergonomics:** Swapping `num_labels` in `DistilBertForSequenceClassification.from_pretrained(...)` adapts a pre-trained encoder to custom classification tasks with minimal code overhead, and Hugging Face's `Trainer` API further streamlines boilerplate for production training runs.
4. **Rigorous Evaluation Beyond Single-Sentence Tests:** Checking a single sample verifies pipeline wiring, but real validation requires a dedicated held-out test set evaluated with accuracy, precision, recall, and a confusion matrix inside `compute_metrics`.

### Suggested Practice Extensions

Building directly on the instructor's recommendations from the Week 6 review walkthrough, try extending the notebook in three ways:

1. **Domain Data Substitution:** Replace the $4$ dummy movie reviews with a larger set of domain-specific or organization-relevant labeled texts (split cleanly into train and test sets) and observe how loss convergence and prediction confidence improve.
2. **Rich Classification Metrics:** Expand `compute_metrics(eval_pred)` to compute and return a confusion matrix, precision, and recall alongside accuracy on a held-out evaluation set.
3. **Model Checkpoint Comparison:** Repeat the exact same pipeline using another pre-trained Transformer checkpoint (e.g., full `bert-base-uncased` or an alternative architecture) and compare training speed, memory footprint, and classification accuracy against `distilbert-base-uncased`.

---

# Skeleton Index

## 6.1 Transformer Variants and Encoder-Only Models

### The Classic Transformer Foundation
- Identify and explain the three core architectural innovations introduced by the original Transformer (*Attention Is All You Need*, 2017) and explain why they displaced sequential RNNs.
- State the shared structural building blocks common to all modern Transformer design variants.

### Three Primary Transformer Design Variants

**Encoder-Only Models**
- Define an Encoder-Only Transformer and describe its attention pattern.
- List the downstream tasks for which encoder-only models excel (including explaining Named Entity Recognition and semantic search) and name a representative model.
- Explain why encoder-only architectures are unsuitable for open-ended text generation.

**Decoder-Only Models**
- Define a Decoder-Only Transformer, describe its core masking constraint, and explain its step-by-step generation behavior.
- List the primary downstream applications of decoder-only models and name representative model families.

**Encoder-Decoder Models**
- Define an Encoder-Decoder Transformer and trace how data flows from the source sequence through the encoder, cross-attention link, and decoder.
- Identify the downstream tasks where encoder-decoder models serve as the gold standard and name representative models.

**Architectural Comparison and Selection Criteria**
- Compare Encoder-Only, Decoder-Only, and Encoder-Decoder architectures across attention mechanism, generation capability, target tasks, and representative models.
- State the engineering criteria for selecting the appropriate Transformer variant for a given NLP task and resource budget.

### BERT and Deep Bidirectional Understanding

**The Context Bottleneck of Unidirectional Models**
- Explain the fundamental limitation of unidirectional (left-to-right or right-to-left) language models when processing ambiguous words.
- **Example (Word-Sense Disambiguation of "Bank"):** Consider the polysemous word `"bank"` appearing in two different contexts: (1) a sentence referring to a river bank, and (2) a sentence referring to a deposit bank. Explain why a strictly left-to-right unidirectional model struggles to disambiguate `"bank"`, and how BERT's encoder-only architecture resolves the ambiguity.

**Pre-Training Objective 1: Masked Language Modeling (MLM)**
- Explain why naive bidirectional prediction causes information leakage during training.
- Define Masked Language Modeling (MLM), including the masking proportion, masking mechanism, and how the encoder predicts hidden tokens.

**Pre-Training Objective 2: Next Sentence Prediction (NSP)**
- Motivate why MLM alone is insufficient for document-level tasks.
- Define Next Sentence Prediction (NSP), including how training sentence pairs are constructed and labeled, and what downstream capabilities it supports.

**BERT's Two-Phase Operational Workflow**
- Describe BERT's two-phase operational workflow (pre-training corpus scale and cost vs. downstream fine-tuning workflow and efficiency).

## 6.2 Decoder-Only Models and Large Language Models (LLMs)

### The Architectural Shift to Decoder-Only Models
- Explain why modern frontier LLMs dropped the encoder stack and cross-attention layers in favor of a uniform decoder-only stack.

### Autoregressive Generation and Causal Masking

**Autoregressive Next-Token Prediction Loop**
- Explain how decoder-only models reframe diverse tasks as sequence completion.
- Trace all four stages of the autoregressive generation loop and state how generation terminates.

**Mathematical Formulation of Causal Masking**
- Explain why parallel training of a decoder requires a temporal boundary.
- Define the causal mask matrix $M$ mathematically, show how it combines with the raw attention score matrix $S$ before softmax, and prove why future token weights vanish.

**End-to-End Data Flow in a GPT-Style Decoder**
- Trace the complete end-to-end data pipeline inside a modern GPT-style decoder-only model from raw text input to sampled output token.

### Foundations of Large Language Models

**Next-Token Prediction at Scale**
- Explain how repeated next-token prediction over massive unlabeled corpora induces syntax, semantics, factual knowledge, and reasoning.
- **Example (Next-Token Prediction Distribution):** Suppose a pre-trained decoder-only LLM receives the partial input context `"the cat sat on the"`. Describe how the model produces its next-token prediction and how candidate vocabulary words (such as `"mat"`, `"rug"`, and `"roof"`) are ranked.

**Neural Scaling Laws and Compute-Optimal Training (Chinchilla)**
- State the power-law relationship linking test loss to parameter count $N$, data volume $D$, and compute budget $C$.
- State the Transformer training compute approximation formula relating $C$, $N$, and $D$, and explain how AI labs use it to forecast large-scale training runs.
- State the core finding of DeepMind's Chinchilla study regarding the relationship between model size and training data volume.

**Emergent Abilities and the Measurement Debate**
- Define emergent abilities in Large Language Models and give concrete examples (including defining in-context learning).
- Summarize the open scientific debate regarding whether emergent abilities reflect true phase transitions or evaluation metric artifacts.

**Beyond Raw Scale: Data Quality, Alignment, and Inference Efficiency**
- Analyze the role of data curation quality relative to raw model parameter count.
- Explain why a raw pre-trained base model is not yet a helpful assistant, and name the alignment stages used to transform it.
- Explain the industry shift toward inference efficiency and define latency in model deployment.

## 6.3 Advanced Transformer Techniques and Tokenisation

### Hardware Bottlenecks in Standard Self-Attention
- State the time and memory scaling complexity of standard self-attention with respect to sequence length $T$.
- Distinguish between compute-bound and memory-bandwidth-bound GPU execution, and state the empirical breakdown of arithmetic operations versus memory-traffic runtime observed when profiling standard Transformer attention.

### Hardware-Aware and Architectural Efficiency Innovations

**FlashAttention: Tiling and Recomputation**
- Contrast GPU High Bandwidth Memory (HBM) and on-chip SRAM, and explain why standard attention wastes time moving data between them.
- Explain how FlashAttention computes exact attention using Tiling and backward-pass Recomputation.

**Sparse Attention: DSA and NSA**
- Explain the motivation behind Sparse Attention and how it addresses quadratic sequence scaling.
- Compare Data-Dependent Sparse Attention (DSA) and Neural Sparse Attention (NSA).

**Structural Interventions Beyond Attention**
- Explain the mechanism and target bottleneck of each of the following: Mixture of Experts (MoE), Latent KV Compression / Multi-Head Latent Attention (MLA), and Hybrid Stacks (e.g., interleaving attention with State Space Models).
- Compare FlashAttention, Sparse Attention, MoE, MLA, and Hybrid Stacks by bottleneck targeted and core mechanism, and state the overarching principle of hardware-software co-design.

### Tokenization and Vocabulary Construction

**The Vocabulary Crisis: Word-Level vs. Character-Level vs. Subword**
- Compare word-level, character-level, and subword tokenization in terms of vocabulary size, out-of-vocabulary handling, sequence length, and semantic preservation.

**Byte Pair Encoding (BPE)**
- State the bottom-up iterative algorithm used by Byte Pair Encoding (BPE) to construct a vocabulary and identify the model family that popularized it.
- **Example (Morphological Decomposition via BPE):** Show how a BPE tokenizer handles a relatively rare derived word like `"unhappiness"` while keeping sequence length short and avoiding an out-of-vocabulary failure.

**WordPiece**
- Contrast WordPiece's merge criterion against BPE's frequency-based merging, explain its subword continuation notation, and identify the model family that uses it.
- **Example (WordPiece Continuation Prefix):** Illustrate how WordPiece tokenizes the inflected word `"playing"` using its continuation marker convention.

**SentencePiece**
- Explain why BPE and WordPiece struggle on languages such as Chinese, Japanese, and Thai.
- Explain how SentencePiece processes raw text and whitespace, state its reversibility property and internal optimization engines, and name multilingual models that adopt it.

**Vocabulary Engineering Trade-Offs and Comparison**
- Compare BPE, WordPiece, and SentencePiece across merge criterion, whitespace handling, key strength, and representative models.
- Analyze the engineering trade-off between vocabulary size, effective sequence length, and hardware memory consumption.

## 6.4 Inference and Decoding Strategies

### The Decoding Search Space Problem
- State the formal optimization objective of text decoding given prompt $x$ and explain why exact global search over output sequences is intractable.
- Name the two broad categories of approximate decoding strategies.

### Deterministic Decoding Methods

**Greedy Search**
- Define Greedy Search mathematically and analyze its speed and primary failure modes.

**Beam Search**
- Explain how Beam Search operates with beam width $k$, how it improves upon Greedy Search, and what common text-generation flaw both deterministic methods share.

### Stochastic Sampling Methods

**Temperature Scaling**
- Write the temperature-scaled softmax equation and analyze how varying temperature $T$ reshapes the output probability distribution (including the risk associated with flattening the distribution).

**Top-k Filtering**
- Explain the Top-$k$ filtering procedure and analyze why a fixed pool size $k$ fails in both high-confidence and low-confidence states.

**Nucleus Sampling (Top-p)**
- Define Nucleus Sampling (Top-$p$) mathematically and explain how its candidate pool dynamically adapts across sharp vs. flat probability distributions.

### Aligning Decoding Parameters to Downstream Tasks
- Compare Greedy Search, Beam Search, Temperature Scaling, Top-$k$, and Nucleus Sampling across mechanism, strengths, and limitations.
- Map deterministic vs. stochastic decoding strategies to appropriate downstream task families and describe how decoding hyperparameters are tuned in practice.

## 6.5 Transfer Learning with Transformers

### Overcoming Historical NLP Bottlenecks
- Explain the two historical limitations—static word embeddings (e.g., Word2Vec) and the sequential RNN bottleneck—that prevented scalable transfer learning before Transformers.

### Multi-Head Self-Attention: The Engine of Contextual Transfer
- Trace the four-stage data flow inside a single Transformer attention layer.
- Write the Scaled Dot-Product Attention formula, unpack the roles of $Q$, $K$, $V$, and the scaling factor, and explain what running multiple attention heads in parallel accomplishes.

### The NLP ImageNet Moment: Pre-Train Once, Fine-Tune Anywhere
- Describe the two-phase "NLP ImageNet Moment" workflow (Pre-Training followed by Fine-Tuning) and name representative foundation models and downstream tasks.
- Explain why fine-tuning a pre-trained model on specialized data preserves its existing foundational language capabilities.

### Evaluating Fine-Tuned Models and Choosing an Enterprise Strategy

**Verifying Transfer Learning Performance**
- Describe the two complementary approaches for verifying that a fine-tuned model learned new domain knowledge.

**Pre-Training from Scratch vs. Fine-Tuning vs. RAG**
- Compare Pre-Training from Scratch, Fine-Tuning, and Retrieval-Augmented Generation (RAG) across computational cost, handling of evolving real-time knowledge (e.g., changing financial regulations), and enterprise suitability (e.g., building a banking or healthcare chatbot).

## 6.6 Experiential Learning: Fine-Tuning DistilBERT for Sentiment Classification

### Problem Framing and Motivation: Why DistilBERT?
- Explain how DistilBERT is derived via knowledge distillation and state its empirical trade-offs relative to full BERT-Base in comprehension retention, parameter count, and speed.
- Contrast Hugging Face's high-level `Trainer` API with an explicit PyTorch training loop in terms of abstraction and visibility.

### Environment Setup and Dependencies
- List the core libraries, Hugging Face components, reproducibility setup, and device selection step used to initialize the fine-tuning environment.

### Dataset Preparation and Subword Tokenization
- Describe the role of `TextClassificationDataset`, `input_ids`, `attention_mask`, and `DistilBertTokenizerFast` (including padding, truncation, and maximum sequence length) in preparing raw text for PyTorch fine-tuning.

### Model Initialization and Evaluation Metric Helper
- Explain what happens to the model weights when loading `DistilBertForSequenceClassification.from_pretrained(...)` with a custom `num_labels`, and interpret the newly initialized layer warning.
- Describe how `compute_metrics` evaluates predictions and how to extend it for robust test-set evaluation.

### Fine-Tuning Loop, Hyperparameters, and Executed Loss Trajectory
- Recall the key training components and hyperparameters used in the lab (optimizer, learning rate schedule, gradient clipping, automatic loss computation via `labels`, and batching).
- **Lab Diagnostic Task:** Given a $3$-epoch DistilBERT fine-tuning run on a $4$-sample binary sentiment dataset where average epoch loss drops from Epoch $1$ to Epoch $2$ and rises again in Epoch $3$, diagnose what this trajectory indicates and what stopping action should be taken.

### Inference Verification and Practical Takeaways
- Trace the steps inside `predict_sentiment(text, model, tokenizer)` from raw string to predicted class label and confidence percentage.
- **Lab Inference Analysis:** Explain why fine-tuning a newly initialized classification head on only $4$ labeled samples classifies `"The performance was surprisingly brilliant and engaging!"` as Positive yet yields a modest confidence score.

**Key Takeaways from the Lab**
- Summarize the four core engineering takeaways regarding distillation efficiency, required Transformer input tensors, transfer learning API ergonomics, and rigorous test-set evaluation.

**Suggested Practice Extensions**
- State the three practical extensions recommended for strengthening and benchmarking the sentiment classification pipeline.
