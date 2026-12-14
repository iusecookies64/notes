In Week 5, we dismantled the sequential bottleneck of recurrent neural networks and assembled the classic Encoder–Decoder Transformer from scratch—watching Query–Key–Value multi-head self-attention, positional encodings, causal masking, and cross-attention come alive in PyTorch. Yet if you look around modern AI systems today, almost none of them use that original two-stack blueprint untouched. Instead, researchers took the unified machinery from Week 5 and split it into specialized architectures tailored to fundamentally different jobs: bidirectional encoders that *understand* language deeply, autoregressive decoders that *generate* text and scale into frontier Large Language Models (LLMs), and hybrid encoder–decoder models that transform one sequence into another.

This week traces the full arc from that architectural split to hands-on deployment. We begin in Section 6.1 by exploring the three Transformer design families and how **BERT** unlocked deep bidirectional language comprehension. Section 6.2 follows the industry's pivot to uniform **decoder-only LLMs**, examining causal masking, neural scaling laws, and emergent abilities. Next, Section 6.3 confronts two severe engineering walls—reconnecting directly to Week 1's GPU memory bottleneck via **FlashAttention** and structural efficiency innovations, and unpacking how **subword tokenizers** turn raw text into compact integer sequences. Section 6.4 demystifies **decoding strategies** that convert next-token probability vectors into coherent prose, while Section 6.5 bridges back to Week 2's CNN transfer learning by tracing NLP's own "ImageNet moment" and weighing pre-training, fine-tuning, and Retrieval-Augmented Generation (RAG). Finally, Section 6.6 puts the entire pipeline into code as we fine-tune **DistilBERT** for sentiment classification in PyTorch and Hugging Face.

# 6.1 Transformer Variants and Encoder-Only Models

## The Classic Transformer Foundation

Every major modern AI system—from conversational assistants to high-precision semantic search engines—traces its lineage back to a single architectural blueprint: the original Transformer introduced in the 2017 paper *Attention Is All You Need*. As we saw in Weeks 4 and 5, sequence modeling previously relied on Recurrent Neural Networks (RNNs), LSTMs, and GRUs, which read text strictly one **token** (the basic discrete text unit—such as a word or word piece—fed into a language model) at a time. Because hidden state $t$ could not be computed until hidden state $t - 1$ finished, that sequential chain prevented parallelization across modern GPU accelerators and made long-range context hard to preserve across long documents.

The original Transformer disrupted Natural Language Processing (NLP) by pairing an **encoder stack** (which reads and encodes the input sequence) with a **decoder stack** (which generates the output sequence) around three foundational mechanisms we built in Week 5:

1. **Self-Attention:** Replaces slow token-by-token recurrence by allowing every token in a sequence to compare itself against every other token simultaneously, weighting which neighbors matter most for interpreting its meaning.
2. **Cross-Attention:** Acts as a dynamic bridge during sequence generation, allowing the decoder to "look back" across the encoder's complete output representation at every generation step so the newly written text stays faithfully grounded in the source input.
3. **Positional Encoding:** Because parallel attention treats a sequence like an unordered set with no built-in sense of "first" or "last," positional encodings inject sequence-order coordinates directly into the input **embeddings** (the dense numerical vectors representing each token's meaning) without relying on recurrent loops or rigid convolutions.

Inside each layer of both stacks, attention is paired with a **position-wise feed-forward network (FFN)**—a small multi-layer perceptron applied identically and independently to every token's vector after attention has mixed information across positions. Notice how clean the original pipeline is: input tokens combine with positional encodings, flow through the encoder's self-attention and feed-forward layers, pass across the cross-attention link into the decoder, and emerge as the target output sequence. Even more importantly, researchers quickly realized that you do not always need both stacks bolted together. Isolating or recombining these blocks yields three distinct model families—each with its own superpower—even though all three variants share the exact same core building blocks of self-attention and position-wise feed-forward networks.

## Three Primary Transformer Design Variants

Why do we not just use one universal Transformer layout for every NLP problem? Because *understanding* an existing passage of text and *generating* brand-new text place fundamentally different demands on how information should flow between tokens. Choosing the wrong variant leads to poor accuracy or wasted compute; choosing the right one aligns the architecture's attention pattern directly with the geometry of the task.

### Encoder-Only Models

Imagine reading a short paragraph where every single word is visible to your eyes at the exact same instant, letting clues at the end of a sentence clarify an ambiguous word at the beginning. That is how an **Encoder-Only** model operates. It keeps exclusively the encoder stack from the original Transformer and strips away the decoder and cross-attention layers completely.

> [!abstract] Definition: Encoder-Only Transformer
> An **Encoder-Only Transformer** is a Transformer variant composed exclusively of stacked encoder layers utilizing **unmasked, fully bidirectional self-attention**. Every token at position $i$ attends simultaneously to all tokens to its left ($j < i$) and all tokens to its right ($j > i$), producing deeply contextualized representations optimized for language comprehension rather than open-ended generation.

Because every token draws clues from both directions at once—a property called **bidirectional context**—encoder-only models act as specialized reading-comprehension engines. They excel whenever the goal is to analyze, tag, or map an input passage into a structured meaning:

- **Text classification and sentiment analysis**, where a global reading of the entire input determines a single label (such as positive vs. negative review, or spam vs. legitimate email).
- **Named Entity Recognition (NER)**, a token-level tagging task that scans paragraphs and documents to locate and categorize specific real-world entities—for example, labeling `"Marie Curie"` as a person, `"Paris"` as a place, or `"France"` as a country.
- **Semantic similarity search and dense embeddings**, where the model compresses words, sentences, or entire passages into compact continuous vectors (**dense embeddings**, in contrast to huge, mostly zero one-hot vectors) arranged so that texts with similar meanings sit geometrically close together in vector space—allowing search engines to match intent rather than exact keyword overlap.

The canonical representative of this family is **BERT** (Bidirectional Encoder Representations from Transformers). Because its attention is completely unmasked and expects a complete input passage all at once, an encoder-only model is designed for understanding and representation—not open-ended text generation.

### Decoder-Only Models

Now flip the objective from deep hindsight to structured prediction. Suppose you want a model to write Python code, hold a dialogue, or compose an essay one token at a time. You do not have a complete future sentence to peek at—you are inventing it step by step. For this, we discard the encoder stack and cross-attention layers altogether, leaving a **Decoder-Only** architecture.

> [!abstract] Definition: Decoder-Only Transformer
> A **Decoder-Only Transformer** is a Transformer variant composed exclusively of stacked decoder layers governed by a **causal mask**. Each token at step $t$ is strictly restricted to attending to itself and preceding tokens ($j \le t$), blocking any visibility into future tokens ($j > t$) and enforcing left-to-right **autoregressive generation**, where the token produced at step $t$ becomes part of the input context for step $t + 1$.

Let's unpack those two terms carefully, since they form the bedrock of modern generative AI. **Autoregressive generation** (which we first met in Week 4's Seq2Seq decoders) simply means predicting the next element of a sequence using all elements generated so far, then feeding your own prediction straight back in as input for the next step. A **causal mask** is the mathematical one-way mirror inside self-attention that enforces this direction of time: token $t$ can inspect history ($j \le t$), but future slots ($j > t$) are completely blocked out.

By funneling every layer and parameter into predicting what comes next, decoder-only architectures such as the **GPT** family, **Llama**, and **Claude** have become the dominant backbone of modern Large Language Models (LLMs), powering chat interfaces, automated code synthesis, and creative writing.

### Encoder-Decoder Models

What if your problem demands *both* deep bidirectional comprehension of an entire input *and* tightly controlled generation of a distinct output? Consider translating a paragraph from French to English, or writing an **abstractive summary** (generating concise new phrasing that captures the gist of a dense legal document, rather than merely copy-pasting sentences). Here, the input and output are two different sequences—a **sequence-to-sequence** problem—and you want to read the entire source text bidirectionally before generating the target text token by token. That is precisely what an **Encoder-Decoder** model preserves.

> [!abstract] Definition: Encoder-Decoder Transformer
> An **Encoder-Decoder Transformer** retains the classic dual-stack architecture: a bidirectional encoder builds a rich contextual representation of the entire source sequence, and an autoregressive, causally masked decoder generates the target sequence while continuously querying the encoder's output through **cross-attention** layers.

Think of this variant as a coordinated two-person translation team: the encoder reads the entire source passage front-to-back and back-to-front to lock down every nuance, while the decoder writes the target response word by word, consulting the encoder's contextual map through cross-attention at every step. Models like **T5** and **BART** represent this family and serve as the gold standard for sequence-to-sequence tasks such as machine translation, abstractive text summarization, and extracting pinpoint answers from dense reference passages.

### Architectural Comparison and Selection Criteria

Lining all three paradigms side by side makes their structural trade-offs immediately clear:

| Variant | Attention Mechanism | Autoregressive Generation | Core Strengths & Typical Tasks | Representative Models |
| :--- | :--- | :--- | :--- | :--- |
| **Encoder-Only** | Unmasked bidirectional self-attention | No (comprehension-focused) | Text classification, sentiment analysis, NER, dense embeddings, semantic search | BERT, DistilBERT |
| **Decoder-Only** | Causally masked (unidirectional) self-attention | Yes (pure next-token loop) | Chat, open-ended text generation, creative writing, code synthesis | GPT family, Llama, Claude |
| **Encoder-Decoder** | Bidirectional encoder self-attention + causal decoder self-attention + cross-attention | Yes (conditioned on encoded source) | Machine translation, document summarization, reference-based question answering | T5, BART |

When deciding which variant to deploy in practice, let the task structure and resource budget guide your choice:

1. **Match the attention flow to the task:** Use bidirectional encoder-only layouts for semantic understanding, tagging, and classification; causal decoder-only layouts for open-ended creation and frontier LLM workflows; and encoder-decoder layouts for structured source-to-target transformations.
2. **Reuse a shared foundation:** Because all three variants share the same self-attention and position-wise feed-forward core, you can often keep the underlying architecture constant while adapting it to new data domains.
3. **Respect hardware and latency constraints:** Even though decoder-only LLMs scale extraordinarily well, loading a massive generative LLM just to classify customer sentiment or translate short phrases wastes compute, GPU memory, and wall-clock latency. Compact encoder-only or encoder-decoder architectures often remain far faster and cheaper for targeted production jobs.

## BERT and Deep Bidirectional Understanding

### The Context Bottleneck of Unidirectional Models

To appreciate why Google's 2018–2019 introduction of **BERT** (Devlin et al., 2019) reshaped NLP overnight, look at the fundamental blind spot of earlier **unidirectional** language models. A model restricted to reading strictly left-to-right (or strictly right-to-left) must interpret every word using only half of its surrounding clues. When it hits a **polysemous word**—a single spelling that carries multiple distinct meanings depending on context—reading in only one direction forces the model to guess blind.

> [!example] Example: Word-Sense Disambiguation of "Bank"
> Consider the polysemous word `"bank"` appearing in two different contexts:
> 1. A sentence referring to a **river bank** (the edge of a river).
> 2. A sentence referring to a **deposit bank** (a financial institution where money is deposited).
>
> Explain why a strictly left-to-right unidirectional model struggles to disambiguate `"bank"`, and how BERT's encoder-only architecture resolves the ambiguity.

**Solution:**
Suppose a left-to-right model encounters `"bank"` near the beginning of a sentence—for instance, *"I walked down to the bank to..."*—before the clarifying words `"river"` or `"deposit"` arrive later on the right. At the exact step when the unidirectional model builds its internal vector for `"bank"`, it can look only at the preceding words (`"I walked down to the"`) and is completely blind to everything that follows, leaving the word's sense unresolved. In contrast, BERT passes the entire sentence through an unmasked Transformer encoder stack simultaneously in both directions. Every token attends to both its left and right neighbors at once, pulling the contextual representation of `"bank"` cleanly toward the geographical cluster when `"river"` appears elsewhere in the sentence, or toward the financial cluster when `"deposit"` appears. $\blacksquare$

### Pre-Training Objective 1: Masked Language Modeling (MLM)

Deep bidirectional reading solves lexical ambiguity, yet it immediately creates a subtle training paradox. Why can't we train a bidirectional encoder using standard next-word prediction? Imagine stacking multiple bidirectional self-attention layers and asking position $i$ to predict token $i + 1$: because token $i$ can attend to position $i + 1$ directly (or indirectly through neighboring tokens in earlier layers), each token would trivially "see itself" across layers—a fatal form of **information leakage** from the target into the input. The network would simply learn to copy the visible answer rather than mastering grammar or meaning.

BERT's creators broke this deadlock with an elegant **self-supervised** training game—meaning the supervision labels are manufactured automatically out of raw unlabeled text rather than hand-annotated by humans—modeled on a classic **cloze task** (a fill-in-the-blank reading comprehension exercise): **Masked Language Modeling (MLM)**.

> [!abstract] Definition: Masked Language Modeling (MLM)
> **Masked Language Modeling** is a self-supervised pre-training objective for bidirectional encoders in which $15\%$ of the tokens in an input sequence are randomly selected and hidden before entering the network—most replaced with a dedicated `[MASK]` token. The bidirectional encoder processes the partially corrupted sequence using the remaining $85\%$ unmasked tokens as context, and an output softmax layer predicts the original identity of each masked token over the vocabulary.

In plain English, MLM turns raw books and encyclopedia articles into a massive fill-in-the-blank exam. For example, feeding `"The [MASK] barked loudly at the mailman"` lets the encoder inspect `"The"` on the left *and* `"barked loudly at the mailman"` on the right, making `"dog"` the overwhelming prediction. Because only $15\%$ of tokens are corrupted, the encoder still enjoys rich, intact bidirectional context from the remaining $85\%$ of the sentence—yet it is physically prevented from peeking at the answer for any masked slot. Repeating this across millions of sentences forces the encoder to internalize syntax, **collocations** (words that habitually pair together, such as *"heavy rain"* rather than *"strong rain"*), and nuanced word-level semantics.

> [!warning] Overloaded Term Alert: "Masking" in BERT vs. Causal Masking in Decoders
> Notice that NLP uses the word **"mask"** for two completely different mechanisms—and we will meet a third in Section 6.6!
> - **Input token masking (`[MASK]`) in BERT's MLM** physically hides $15\%$ of input words *before* the encoder runs so the model can learn bidirectionally by filling in the blanks.
> - **Causal attention masking in decoders** never replaces input words with `[MASK]`; instead, it blocks attention weights inside self-attention so token $t$ cannot peek at future tokens $j > t$.

### Pre-Training Objective 2: Next Sentence Prediction (NSP)

Mastering individual words inside a single sentence is powerful, yet many real-world language tasks—such as question answering or **textual inference** (deciding whether one statement logically implies or contradicts another)—require understanding how two separate sentences relate across a document. Because MLM only asks the model to guess missing single tokens, BERT trains concurrently on a second self-supervised objective: **Next Sentence Prediction (NSP)**.

> [!abstract] Definition: Next Sentence Prediction (NSP)
> **Next Sentence Prediction** is a binary classification pre-training objective in which the model receives pairs of sentences $(A, B)$:
> - In $50\%$ of training pairs, sentence $B$ is the actual consecutive sentence following sentence $A$ in the original corpus (labeled `IsNext`).
> - In the remaining $50\%$ of pairs, sentence $B$ is a random sentence sampled from elsewhere in the corpus (labeled `NotNext`).
>
> The model predicts whether $B$ genuinely follows $A$, encouraging the encoder stack to learn document-level coherence and inter-sentence relationships.

Together, MLM and NSP complement each other neatly: MLM sculpts fine-grained, token-level contextual meanings, while NSP teaches the encoder to track topic continuity and logical flow across sentence boundaries.

### BERT's Two-Phase Operational Workflow

The real engineering breakthrough of BERT is not merely *how* it reads, but how it separates one huge, expensive general-learning phase from fast, inexpensive task adaptation—echoing the CNN transfer learning workflow we studied in Week 2:

1. **Phase 1 — Pre-Training:** The encoder stack (the reusable **backbone**) is trained once at high computational cost on gigantic unlabeled text corpora—specifically **BooksCorpus** and **English Wikipedia**, totaling over $3.3\text{ billion}$ words. By solving millions of self-supervised MLM and NSP tasks, BERT builds a robust, general-purpose linguistic foundation.
2. **Phase 2 — Fine-Tuning:** Rather than training a brand-new network from scratch for every problem, practitioners load the pre-trained BERT backbone, bolt a lightweight **task-specific output layer (head)** on top (for example, a small linear classifier for sentiment or token labels for NER), and run a brief supervised training pass on a small labeled dataset.

> [!summary] Key Takeaway: The Encoder-Only Paradigm
> BERT proved that a single expensive pre-training run on unlabeled text unlocks fast, low-cost fine-tuning across downstream language understanding benchmarks—resetting state-of-the-art performance on text classification, question answering, and Named Entity Recognition in a fraction of the time and compute previously required.

With BERT, we saw how far the *encoder* half of the Transformer can go when dedicated purely to understanding text. Yet what happens if we flip the coin completely—discarding the encoder, keeping only the causally masked *decoder*, and scaling it up to billions of parameters and trillions of words? That exact pivot launched the era of modern Large Language Models.

---

# 6.2 Decoder-Only Models and Large Language Models (LLMs)

## The Architectural Shift to Decoder-Only Models

For years, the classic two-stack encoder–decoder design was regarded as the gold standard of sequence modeling. So why did frontier AI labs—building systems like **GPT**, **Llama**, and **Claude**—make the bold decision to strip away the encoder stack and cross-attention layers completely?

As models scaled from millions into billions of parameters, engineers discovered that maintaining two separate stacks wired together by intricate cross-attention layers added engineering friction without delivering matching scaling returns. Replacing that dual stack with a single, uniform column of identical decoder blocks unlocked three compelling advantages:

- **Architectural simplicity:** Fewer distinct layer types to engineer, tune, and partition across massive GPU clusters.
- **Unified compute focus:** Every parameter and floating-point operation is devoted to one clean generative objective rather than split between encoding and decoding stacks.
- **Exceptional scalability:** Uniform decoder stacks scale smoothly and predictably to massive parameter counts and trillion-token corpora.

## Autoregressive Generation and Causal Masking

### Autoregressive Next-Token Prediction Loop

How can a model trained to do just one seemingly modest task—predict the very next token—write working Python code, solve multi-step reasoning problems, or carry on an open-ended conversation? The unifying insight is that a decoder-only model reframes *every* problem as a text-completion puzzle. Whether you ask a question, supply buggy code, or request a translation, your input simply becomes the **prompt** (the initial sequence of context tokens), and the model generates the answer by predicting what tokens should follow.

Given a prompt, inference unfolds through a four-stage **autoregressive loop**:

1. **Input Sequence:** Feed the current sequence of tokens (initially the user's prompt) into the model.
2. **Forward Pass:** Run a forward pass through the stacked decoder blocks to compute contextual **hidden states** (the high-dimensional vector representations summarizing each token in light of its preceding context).
3. **Probability Distribution:** Project the final hidden state of the latest position to vocabulary-wide **logits** (raw, unbounded real-valued scores—one per token in the vocabulary—that can be positive or negative) and pass them through softmax to form a valid probability distribution (non-negative values summing to $1$) over every possible next token.
4. **Sample and Append:** Select the next token from that distribution, append it to the running context sequence, and feed the expanded sequence straight back into Stage 1.

This cycle repeats one token at a time until the model emits a special **end-of-sequence (EOS) token** (a reserved vocabulary ID signaling that the response is complete) or hits a configured maximum length limit.

### Mathematical Formulation of Causal Masking

Notice a critical difference between **inference** and **training**. During inference, the model must generate one token at a time because it does not yet know what word it will choose next. During training, however, we already possess the entire ground-truth text document up front—so training token by token like an RNN would squander our GPU's parallelism. Instead, we feed all $T$ tokens of a training sequence through the decoder simultaneously in a single batched pass, asking position $1$ to predict token $2$, position $2$ to predict token $3$, and so on, computing loss across all $T$ positions at once.

That parallel training pass immediately creates the decoder's version of information leakage: when position $2$ computes its self-attention weights, it must *not* be allowed to peek at position $3$ or $4$, or it would trivially copy the ground-truth next token instead of learning to predict it. As we first saw in Week 5, we enforce this strict temporal boundary using a **causal mask** (also called an upper-triangular look-ahead mask).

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

Let's translate every piece of those two equations into plain English. Here $T$ is the **sequence length** (the total number of tokens in the window), row index $i \in \{1, \dots, T\}$ identifies the **query token** currently gathering context, column index $j \in \{1, \dots, T\}$ identifies the **key token** being looked at, and $k$ in the denominator simply sums across all $T$ candidate key positions in row $i$ so the row's attention weights $A_{i,j}$ normalize to $1$. In the numerator, $\exp(S_{i,j} + M_{i,j})$ converts each masked score into a positive weight:
- For any past or current position ($j \le i$, on or below the main diagonal), $M_{i,j} = 0$, leaving the raw score $S_{i,j}$ untouched so attention flows freely.
- For any future position ($j > i$, strictly above the main diagonal), $M_{i,j} = -\infty$, pushing $S_{i,j} + (-\infty) = -\infty$ so $\exp(-\infty) = 0$.

To see this concretely on a tiny $3$-token sequence `"The"`, `"cat"`, `"sat"` ($T = 3$), row $1$ (`"The"`) has mask $[0, -\infty, -\infty]$ and attends only to `"The"`; row $2$ (`"cat"`) has mask $[0, 0, -\infty]$ and attends to `"The"` and `"cat"`; row $3$ (`"sat"`) has mask $[0, 0, 0]$ and sees all three tokens. Adding $M$ before softmax guarantees strict left-to-right temporal integrity even when the GPU processes all $T$ positions in parallel.

### End-to-End Data Flow in a GPT-Style Decoder

Putting every component together, we can trace the complete journey of text through a modern GPT-style decoder-only Transformer:

1. **Tokenization:** Raw text enters the **tokenizer** and is split into a sequence of discrete integer token IDs.
2. **Embeddings and Positional Coordinates:** Each token ID looks up a dense semantic embedding vector and combines with its positional encoding so the model knows token order.
3. **Stacked Decoder Blocks ($N$ Layers):** The sequence tensor passes through $N$ identical Transformer decoder blocks stacked one atop another, each containing a **causal self-attention layer** followed by a **position-wise feed-forward network**.
4. **Vocabulary Projection:** The final decoder block outputs contextual hidden states, and a linear projection layer maps the latest hidden state into an array of raw unnormalized scores (**logits**) spanning every entry in the vocabulary.
5. **Softmax and Sampling:** A softmax layer converts those logits (unbounded real scores) into a normalized probability distribution over the vocabulary (values in $[0, 1]$ summing to $1$); a decoding rule selects the next token, appends it to the context, and restarts the autoregressive loop.

*(Watch out for a common notation shift in the literature: in Step 3 above, $N$ denotes the number of stacked **decoder layers**, whereas in the scaling laws coming right up, $N$ is the standard symbol for a model's **total trainable parameter count**!)*

## Foundations of Large Language Models

### Next-Token Prediction at Scale

For a long time, skeptics argued that scaling up a simple next-token predictor would merely produce a bigger, more expensive parrot. Modern Large Language Models proved the opposite. During **pre-training**, base models such as **Llama 3** process trillions of tokens drawn from books, web pages, and open-source codebases. On every window of text, the model predicts the vocabulary-wide distribution for the next token, measures the error against the actual next token, and updates its parameters via backpropagation.

Repeating this single self-supervised objective billions of times across vast, diverse corpora forces the network to internalize far more than surface word frequencies. Think about what it takes to predict the next token accurately inside a mathematical proof, a Python codebase, or a historical essay: to keep driving prediction loss down, the network has no choice but to learn human syntax, semantic nuance, an internal repository of world facts, and multi-step logical reasoning patterns.

> [!example] Example: Next-Token Prediction Distribution
> Suppose a pre-trained decoder-only LLM receives the partial input context:
> `"the cat sat on the"`
> Describe how the model produces its next-token prediction and how candidate vocabulary words are ranked.

**Solution:**
The model tokenizes `"the cat sat on the"`, runs a single forward pass through its $N$ causally masked decoder blocks, linearly projects the final hidden state of the last token (`"the"`) into vocabulary-wide logits, and applies softmax to produce a conditional probability distribution $P(w \mid \text{"the cat sat on the"})$ over every token $w$ in its vocabulary. Guided by linguistic patterns absorbed during pre-training, the distribution concentrates probability mass on contextually natural continuations—ranking `"mat"` substantially higher than less typical but still plausible alternatives such as `"rug"` or `"roof"`, while assigning near-zero probability to syntactically or semantically incompatible words. $\blacksquare$

### Neural Scaling Laws and Compute-Optimal Training (Chinchilla)

Training a frontier LLM can cost millions of dollars in GPU time. No engineering team wants to launch a multi-month training run blind and merely hope the final loss comes out low enough. Fortunately, empirical deep learning research uncovered remarkably predictable mathematical trends known as **Neural Scaling Laws**.

> [!theorem] Power-Law Scaling and the Chinchilla Compute-Optimal Principle
> As model parameter count $N$, training dataset size $D$ (measured in tokens), or training compute budget $C$ increases, a Large Language Model's test loss $L$ decreases smoothly as a **power law**—appearing as a straight downward-sloping line on a log-log plot.
>
> Under the standard Transformer training compute approximation:
> $$
> C \approx 6 N D
> $$
> DeepMind's **Chinchilla** study established that scaling parameter count $N$ alone produces severely undertrained models that waste compute. To achieve **compute-optimal** performance for a fixed budget $C$, training data volume $D$ must scale in direct proportion to parameter count $N$.

Let's unpack both parts of this theorem clearly. Saying test loss $L$ follows a **power law** in a resource $X$ (such as $N$, $D$, or $C$) means $L$ shrinks proportionally to $X^{-\alpha}$ for some positive exponent $\alpha$; taking logarithms on both sides turns that curve into a straight line ($\log L = -\alpha \log X + \text{const}$) across orders of magnitude. In the compute formula $C \approx 6 N D$:
- $C$ is the total training compute measured in **FLOPs** (floating-point operations—elementary arithmetic additions and multiplications).
- $N$ is the model's total **parameter count** (number of trainable weights).
- $D$ is the **training dataset size** measured in total tokens seen during training.
- The constant **$6$** captures the standard forward-plus-backward cost per parameter per token: roughly $2$ FLOPs per parameter (one multiply and one add) during the forward pass, plus roughly $4$ FLOPs per parameter during backpropagation to compute gradients for both activations and weights ($2 + 4 = 6$).

Why is $C \approx 6ND$ so valuable in engineering practice? Because the power-law straight line stays rock-steady across orders of magnitude, AI labs can run inexpensive pilot experiments on small models, fit the scaling trend, and accurately forecast the final test loss of a massive full-scale model *before* committing millions of dollars of GPU cluster time. DeepMind's **Chinchilla** finding also reshaped industry priorities: **compute-optimal** training means extracting the lowest possible loss for a fixed compute budget $C$, and Chinchilla proved that a giant model starved of data is less capable—and far more expensive to run at inference—than a smaller model trained on proportionally more tokens.

### Emergent Abilities and the Measurement Debate

While neural scaling laws predict smooth, continuous drops in next-token cross-entropy loss, downstream benchmark scores sometimes display a startlingly different shape: **Emergent Abilities**.

> [!abstract] Definition: Emergent Ability
> An **emergent ability** is a capability that is virtually absent (near random or flat performance) in smaller language models, yet appears abruptly once model scale crosses a critical threshold—behaving like a qualitative phase shift without any explicit architectural or code changes.

Canonical examples of capabilities that surface sharply at large scale include:

- **Multi-step arithmetic and advanced calculus**, where the model chains together several intermediate logical or algebraic steps to reach a final answer.
- **In-Context Learning (ICL)**, where the model adapts to perform a brand-new task on the fly purely from a few input–output examples placed inside the prompt—without running a single gradient step or updating a single network weight. For instance, pasting just two pairs like `"apple -> pomme"`, `"house -> maison"`, followed by `"book ->"` is enough for a large LLM to infer the translation task and output `"livre"` straight from its forward-pass activations.

> [!warning] Open Scientific Debate: Is Emergence a Metric Artifact?
> Researchers remain actively divided on whether emergent abilities represent true sudden phase transitions. One prominent critique argues that sharp performance jumps can be an artifact of **rigid, discontinuous evaluation metrics** (such as strict all-or-nothing exact-match accuracy). Under a strict metric, a model that gets $90\%$ of a multi-step reasoning chain right—say, computing $4$ out of $5$ digits of a product correctly—still scores $0$, concealing steady, smooth underlying progress until the model finally clears the last hurdle—whereas graded or partial-credit accuracy measures reveal more continuous improvement.

### Beyond Raw Scale: Data Quality, Alignment, and Inference Efficiency

As the LLM ecosystem has matured, three major insights have moved the field far beyond naive parameter scaling:

1. **Data Quality Over Raw Quantity:** Overtraining a smaller, well-designed model on tightly curated, high-quality datasets consistently outperforms training a much larger model on noisy web scrapes.
2. **Post-Training Alignment (SFT and RLHF):** Pure next-token pre-training produces a raw **base model** that simply autocompletes text in the style of the internet—ask it a question, and it might respond by generating three more questions instead of an answer! Turning a base model into a helpful, safe conversational assistant requires an **alignment** pipeline: first **Supervised Fine-Tuning (SFT)** (training on curated prompt–ideal-response demonstrations so the model learns to follow instructions), followed by **Reinforcement Learning from Human Feedback (RLHF)** (using human preference rankings to reward helpful, honest, and safe responses over unhelpful or harmful ones—explored in greater depth in later fine-tuning modules).
3. **The Efficiency Frontier:** Industry priorities are shifting from *"bigger is better"* to *"efficient is better."* Real-world production deployments judge models not just by benchmark scores, but by **inference cost**, **latency** (the wall-clock time, measured in milliseconds or seconds, from receiving a prompt to producing a response), and hardware deployment constraints.

That shift toward efficiency forces us to open the hood of the Transformer itself. When we stretch a decoder-only LLM to long documents or serve millions of users simultaneously, two severe engineering walls stand in the way: the quadratic GPU memory bottleneck inside self-attention, and how raw human text gets sliced into integer tokens in the first place. Let's tackle both next.

---

# 6.3 Advanced Transformer Techniques and Tokenisation

## Hardware Bottlenecks in Standard Self-Attention

Up to this point, self-attention has looked almost magical. So what goes wrong when we try to stretch a Transformer from a short paragraph to an entire book or software repository? It slams headfirst into a brutal mathematical and hardware wall—the exact GPU **memory wall** we first encountered in Week 1.

In standard scaled dot-product attention, every token in a sequence of length $T$ computes an affinity score with every other token, forming a dense $T \times T$ attention matrix. Both arithmetic time and memory consumption therefore scale quadratically with sequence length $T$:

$$
\text{Complexity} = O(T^2)
$$

To feel what $O(T^2)$ really costs, imagine increasing your **context window** (the maximum number of tokens a model can read at once) by a factor of $10$—from $T = 1{,}000$ tokens to $T = 10{,}000$ tokens. The number of entries in the $T \times T$ score matrix leaps from $1\text{ million}$ to $100\text{ million}$—a $100\times$ explosion! Double your sequence length $T$, and your attention memory footprint quadruples.

Yet the deepest surprise emerges only when you profile a modern GPU executing standard attention: the true bottleneck is **not** arithmetic speed. Recall Week 1's roofline trade-off between **compute-bound** workloads (where the GPU's matrix-multiply Tensor Cores run flat out, limited by raw FLOPs per second) and **memory-bandwidth-bound** (or **I/O-bound**) workloads (where those blazing-fast Tensor Cores sit idle, starved while waiting for tensors to travel back and forth across the GPU memory bus). Standard self-attention falls squarely into the memory-bandwidth-bound regime.

> [!note] The 61% Rule of GPU Attention Profiling
> Profiling standard Transformer execution reveals a striking imbalance known as the **61% Rule**:
> - Dense matrix multiplications account for **$99\%$** of all raw arithmetic operations (FLOPs).
> - Yet memory traffic management (reading and writing intermediate tensors between slow High Bandwidth Memory and compute units) consumes **$61\%$** of total runtime.

Any serious effort to accelerate Transformers at long context lengths must therefore attack memory traffic and quadratic memory growth—not just FLOP counts.

## Hardware-Aware and Architectural Efficiency Innovations

### FlashAttention: Tiling and Recomputation

Introduced in 2022, **FlashAttention** took a remarkably clean approach: instead of approximating attention and sacrificing accuracy, it computes **exact** mathematical attention—producing the identical numerical result (up to tiny floating-point rounding)—dramatically faster by redesigning the algorithm around the GPU's physical memory hierarchy.

As we saw in Week 1, a modern GPU houses two very different tiers of memory:
- **High Bandwidth Memory (HBM):** The GPU's large off-chip main memory (tens of gigabytes), spacious enough to hold huge tensors, yet comparatively slow to read from and write to.
- **SRAM:** A tiny on-chip cache (typically tens of megabytes) fabricated right beside the compute cores, delivering dramatically faster read/write bandwidth than HBM.

Look at why standard attention crawls on this hardware: it multiplies $Q K^\top$ and writes the entire giant $T \times T$ score matrix out to slow HBM; reads it *back* from HBM to compute row-wise softmax; writes the normalized $T \times T$ attention matrix out to HBM again; and reads it *back* a third time to multiply by $V$. FlashAttention eliminates those wasteful HBM round-trips using two tightly coupled techniques:

1. **Tiling:** Slices the large Query ($Q$), Key ($K$), and Value ($V$) matrices into compact blocks (**tiles**) small enough to fit completely inside ultra-fast on-chip SRAM. Attention scores, running softmax normalization, and weighted Value sums are computed tile by tile right inside SRAM—so the full $T \times T$ attention matrix is **never materialized or written out to HBM** at all.
2. **Recomputation:** During the backward pass of training, standard attention has to reload the saved $T \times T$ attention matrix from HBM to calculate gradients. FlashAttention refuses to store that massive intermediate matrix in the first place; instead, it saves only tiny block-level normalization statistics (just a couple of scalars per row) and cheaply recomputes each attention tile on the fly inside SRAM during backpropagation.

In essence, FlashAttention makes a brilliant hardware trade: it spends a small amount of cheap, abundant, otherwise-idle arithmetic compute to slash slow HBM memory I/O—achieving major wall-clock speedups and linear memory usage with zero loss in mathematical exactness.

### Sparse Attention: DSA and NSA

FlashAttention solves the memory-traffic bottleneck, yet because every token still attends to every other token, it still performs $O(T^2)$ arithmetic work. A complementary strategy is **Sparse Attention**, built on a simple empirical observation: inside a long document, most pairs of tokens have virtually zero semantic relationship, so computing dense all-to-all attention scores wastes both memory and compute. By zeroing out irrelevant token pairs and attending only to a focused subset of tokens, sparse attention shrinks the effective attention span and breaks the quadratic scaling wall.

Sparse attention is implemented through two main paradigms:

- **Data-Dependent Sparse Attention (DSA):** Dynamically inspects token content at runtime and routes each query to attend only to its top-$k$ most critical key tokens (here $k$ is the small subset size of keys kept per query).
- **Neural Sparse Attention (NSA):** Enforces structured, hierarchical local attention windows using fixed algorithmic sparsity patterns—sacrificing arbitrary dynamic selection so that memory accesses stay regular, predictable, and GPU-friendly.

### Structural Interventions Beyond Attention

Beyond optimizing the attention matrix itself, modern frontier architectures deploy three major structural interventions that each target a distinct scaling bottleneck:

1. **Mixture of Experts (MoE):** Inside a standard Transformer block, every token passes through the exact same massive dense feed-forward network (FFN). MoE replaces that single monolithic FFN with multiple smaller, specialized **expert** sub-networks guarded by a lightweight learned gating network called a **router**. For each incoming token, the router scores the experts and activates only the best-matching expert(s)—a strategy called **conditional computation**. This decouples *total parameter capacity* (huge stored knowledge across all experts) from *active compute per token* (only a small fraction of parameters fire for any given token).
2. **Latent KV Compression / Multi-Head Latent Attention (MLA):** To see what MLA solves, consider the two phases of LLM inference. When you submit a prompt, the model first processes all prompt tokens in parallel (**prefill**); then it enters token-by-token generation (**decode**). During decode, past tokens never change their Key ($K$) and Value ($V$) vectors, so rather than recomputing them from scratch at every single step, inference engines store all past $K$ and $V$ tensors in GPU memory—this stored history is the **KV cache**. As context length grows, that KV cache expands linearly and quickly saturates HBM memory capacity and bandwidth. **MLA** solves this by projecting the bulky multi-head Keys and Values down into a single compact, **low-rank latent vector** per token before storing them in the cache—slashing inference memory footprint and bandwidth pressure while recovering high-quality attention on the fly.
3. **Hybrid Stacks:** Interleaves standard long-context self-attention layers with linear-time ($O(T)$) sequence layers such as **State Space Models (SSMs)**—modern recurrent-style sequence layers that fold history into a compact running state without building a $T \times T$ matrix. Mixing the two combines the sharp, pinpoint recall of full self-attention with the fast linear-time scaling of state-space processing.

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

Notice that every single efficiency cost we just analyzed—from $O(T^2)$ attention matrices to linear KV-cache growth—hinges directly on sequence length $T$. That raises a surprisingly consequential question: *how many tokens does a sentence actually turn into?* The answer is governed by the very first gatekeeper of every NLP pipeline: the **tokenizer**.

### The Vocabulary Crisis: Word-Level vs. Character-Level vs. Subword

Neural networks cannot read raw characters or English words—they process only numerical tensors. **Tokenization** is the preprocessing step that chops raw text into discrete text chunks (**tokens**) and maps each unique chunk to an integer ID inside a fixed lookup dictionary called the **vocabulary** (of size $|V|$).

Designing that vocabulary is surprisingly delicate. Consider what happens at the two naive extremes:

- **Word-Level Tokenization:** Assigns every unique whole word its own integer ID. Because human language contains millions of words, plurals, verb conjugations, technical jargon, and typos, $|V|$ explodes—and the instant a deployed model meets a rare word or slight misspelling not listed in its dictionary, it suffers an **Out-Of-Vocabulary (OOV)** failure (collapsing the word into a generic blind unknown token and erasing its meaning).
- **Character-Level Tokenization:** Assigns an integer ID to each individual letter and punctuation mark. This eliminates OOV failures completely (any spelling can be spelled letter by letter), but causes sequence lengths $T$ to explode—dramatically magnifying the $O(T^2)$ self-attention cost—and forces the model to reconstruct basic word meanings from long chains of isolated characters.

Modern Transformers live cleanly in the sweet spot between those extremes: **Subword Tokenization**. By keeping frequent words intact while splitting rare or compound words into reusable **morphemes** (meaning-bearing word pieces such as prefixes, roots, and suffixes), subword tokenizers build a compact, fixed-size vocabulary $|V|$ that can represent *any* text string with zero OOV failures while keeping sequence lengths $T$ short and semantically meaningful.

### Byte Pair Encoding (BPE)

Originally invented as a general-purpose data compression algorithm (and adapted to NLP in the classic Sennrich et al. work), **Byte Pair Encoding (BPE)** is the bottom-up, frequency-driven subword tokenizer popularized by the **GPT** family.

> [!abstract] Definition: Byte Pair Encoding (BPE)
> **Byte Pair Encoding** constructs a subword vocabulary iteratively from the bottom up:
> 1. Initialize the base vocabulary with every individual character present in the training corpus.
> 2. Scan the corpus and count all co-occurring adjacent pairs of tokens.
> 3. Merge the single most frequent adjacent pair into a new subword token and add it to the vocabulary.
> 4. Repeat Steps 2–3 until the vocabulary reaches the target size $|V|$.

Let's watch that loop tick on a tiny toy corpus containing just `"low"`, `"low"`, and `"lower"`:
- Start with individual characters: `["l", "o", "w"]`, `["l", "o", "w"]`, `["l", "o", "w", "e", "r"]`.
- Count adjacent pairs: `("l", "o")` appears $3$ times and `("o", "w")` appears $3$ times, while `("w", "e")` and `("e", "r")` appear once each.
- Merge the top pair `("l", "o")` $\to$ `"lo"`, turning the corpus into `["lo", "w"]`, `["lo", "w"]`, `["lo", "w", "e", "r"]`.
- On the next pass, `("lo", "w")` appears $3$ times, so it merges into `"low"`, leaving `["low"]`, `["low"]`, `["low", "e", "r"]`!

Run that exact counting-and-merging loop over billions of words, and BPE automatically discovers common stems, prefixes, and suffixes purely from corpus frequency—without any hand-coded grammar rules.

> [!example] Example: Morphological Decomposition via BPE
> Show how a BPE tokenizer handles a relatively rare derived word like `"unhappiness"` while keeping sequence length short and avoiding an out-of-vocabulary failure.

**Solution:**
Starting from individual characters and applying its learned frequency-based merge table, BPE fuses frequent character sequences into common morpheme-level subwords—splitting `"unhappiness"` cleanly into `["un", "happi", "ness"]`. Even if the exact full word `"unhappiness"` never occurred often enough to earn its own dedicated vocabulary slot, the tokenizer represents it in just three meaningful subword tokens, preserving its semantic structure (negation prefix + root + noun suffix) while preventing both OOV failure and character-level sequence-length explosion. $\blacksquare$

### WordPiece

When Google built **BERT**, its engineers opted for a statistically driven cousin of BPE called **WordPiece**. Notice BPE's blind spot: raw frequency counts can greedily merge two letters simply because both letters are extraordinarily common on their own, even if they do not form a particularly cohesive unit. WordPiece asks a sharper probabilistic question: *which merge boosts the statistical likelihood of the training corpus the most?*

> [!abstract] Definition: WordPiece Tokenization
> **WordPiece** builds a subword vocabulary bottom-up by evaluating each candidate adjacent token pair using a **Pointwise Mutual Information (PMI)**-style score to select the merge that maximizes overall language model likelihood on the training data—prioritizing combinations with high informational value rather than sheer repetition. To distinguish word starts from word continuations, any subword occurring in the middle or end of a word is prefixed with dual hash symbols (`##`).

Intuitively, a **Pointwise Mutual Information (PMI)**-style score compares how often two pieces $a$ and $b$ appear *together* against how often you would expect them to bump into each other purely by chance given their individual frequencies (roughly favoring pairs with high $\frac{\text{count}(ab)}{\text{count}(a)\,\text{count}(b)}$). That ensures WordPiece merges genuinely tightly coupled linguistic fragments rather than merely frequent coincidences. Meanwhile, the `##` prefix lets the model distinguish a standalone word or word start from a glued-on suffix.

> [!example] Example: WordPiece Continuation Prefix (`##`)
> Illustrate how WordPiece tokenizes the inflected word `"playing"` using its continuation marker convention.

**Solution:**
WordPiece separates the word into its base root `"play"` (word-initial, carrying no prefix) followed by the suffix token `"##ing"` (prefixed with `##` to signal that it attaches directly to the preceding token with no intervening space), yielding `["play", "##ing"]`. $\blacksquare$

### SentencePiece

Both BPE and WordPiece carry a subtle hidden assumption: before running any subword merges, they rely on whitespace-based **pre-tokenization** to chop raw sentences into preliminary "words." That works smoothly for English and European languages, yet breaks down immediately on scripts such as **Chinese**, **Japanese**, and **Thai**, which do not put spaces between words at all.

**SentencePiece** removes this language-specific assumption completely.

> [!abstract] Definition: SentencePiece
> **SentencePiece** is a language-agnostic tokenization framework that treats input text as a raw, unbroken **Unicode character stream** without language-specific pre-tokenization. Spaces are treated identically to ordinary characters and encoded explicitly using a dedicated meta-character (an underscore `_`). SentencePiece is **fully reversible** (detokenization reconstructs the exact original string) and supports either **BPE** or **Unigram** optimization internally.

Notice two clever design details here. First, because spaces are explicitly preserved as visible `_` markers (e.g., turning `"New York"` into pieces carrying `_` at the start of space-preceded chunks), detokenization is **fully reversible**: you simply concatenate the subwords and turn every `_` back into a space to recover the exact original string byte for byte. Second, SentencePiece lets you choose its internal training engine—either bottom-up **BPE** merging or **Unigram** optimization (a top-down probabilistic method that starts with a large candidate vocabulary and iteratively prunes away the tokens whose removal hurts overall corpus likelihood the least until reaching size $|V|$). Because it requires zero whitespace assumptions, SentencePiece is the standard choice for modern multilingual architectures such as **T5** and **mBERT**.

### Vocabulary Engineering Trade-Offs and Comparison

| Algorithm | Merge / Selection Criterion | Whitespace & Subword Notation | Primary Strength | Representative Models |
| :--- | :--- | :--- | :--- | :--- |
| **BPE** | Highest raw co-occurrence frequency of adjacent pairs | Relies on pre-tokenization (whitespace) | Simple, fast, captures morphological roots cleanly | GPT family |
| **WordPiece** | Maximum training-data language model likelihood (PMI-based score) | Relies on pre-tokenization; uses `##` prefix for non-initial subwords | Prioritizes high-information merges over raw repetition | BERT, DistilBERT |
| **SentencePiece** | Supports either **BPE** or **Unigram** optimization internally | Raw Unicode stream; encodes spaces with meta-character (`_`) | Fully reversible; works natively on non-spaced multilingual scripts (Chinese, Japanese, Thai) | T5, mBERT |

> [!note] Core Vocabulary Trade-Off: Memory vs. Sequence Length
> Choosing a vocabulary size $|V|$ involves a fundamental engineering trade-off:
> - **Larger vocabularies** pack more characters into each token, shortening effective sequence lengths $T$ and directly reducing quadratic $O(T^2)$ self-attention cost.
> - **However**, larger vocabularies inflate both the input embedding lookup table (which stores one dense vector for every token in $|V|$) and the final output projection matrix (which computes a logit for every token in $|V|$), demanding significantly more GPU memory and parameter storage.

Now put the entire pipeline together: raw text enters a subword tokenizer, becomes compact integer IDs, flows through hardware-efficient Transformer blocks, and emerges as a probability distribution over all $|V|$ vocabulary tokens. Yet the model still hasn't chosen a single word to display to the user! How we pick tokens from that probability vector—and why the choice of algorithm separates robotic, repetitive loops from crisp reasoning or lively prose—is the focus of Section 6.4.

---

# 6.4 Inference and Decoding Strategies

## The Decoding Search Space Problem

Once a Large Language Model completes its forward pass on your prompt, it does *not* hand back a finished sentence. It hands back a single vector of probabilities spanning every token in its vocabulary $V$. The bridge between those raw numbers and fluent, coherent human text is the **decoding strategy**—the rule that chooses which token to emit at each step of generation.

*(Watch for a standard notation swap starting here: in Sections 6.2 and 6.3, $T$ stood for sequence length. In decoding literature, $L$ denotes the generated **output sequence length**, freeing the letter $T$ to denote **Temperature** below.)*

Formally, given an input prompt $x$, the ideal goal of decoding is to discover the complete output token sequence $y = (y_1, y_2, \dots, y_L)$ that maximizes the joint conditional probability of the entire response:

$$
y^* = \arg\max_{y} P(y \mid x) = \arg\max_{y} \prod_{t=1}^{L} P(y_t \mid x, y_{<t})
$$

Let's read that equation left to right: $y^*$ is the globally most probable finished sequence; $y_{<t} = (y_1, \dots, y_{t-1})$ denotes all tokens generated *prior* to step $t$; and by the chain rule of probability, the probability of the whole sequence factors into the product of step-by-step next-token probabilities $P(y_t \mid x, y_{<t})$ predicted by our autoregressive decoder.

Why can't we simply evaluate every candidate sequence $y$ and return the exact global winner $y^*$? Picture the branching search tree: at step $1$, there are $|V|$ candidate first tokens; at step $2$, each branch splits into $|V|$ more choices, giving $|V|^2$ paths; after $L$ steps, the tree holds $|V|^L$ possible sequences. Even for a modest vocabulary of $|V| = 50{,}000$ tokens and a short $20$-token sentence ($L = 20$), $|V|^L = 50{,}000^{20}$ vastly exceeds the number of atoms in the observable universe. Because the search space explodes **exponentially** with length $L$, exact global search is mathematically intractable.

In practice, we rely on approximate decoding algorithms, which split cleanly into two families: **deterministic** local optimization methods (always producing the exact same output for a given prompt and model) and **stochastic sampling** methods (introducing controlled randomness to produce diverse, natural phrasing).

## Deterministic Decoding Methods

### Greedy Search

The simplest possible approximation is **Greedy Search**: at every generation step $t$, ignore all future branching and commit immediately to the single token $w$ in the vocabulary $V$ with the highest probability right now:

$$
y_t = \arg\max_{w \in V} P(w \mid x, y_{<t})
$$

Greedy search is fast, deterministic, and trivial to implement. Its core flaw is **myopia** (short-sightedness): grabbing the highest-scoring token at step $t$ can walk the model into a low-probability dead end—or trap it in boring, repetitive text loops—while overlooking a slightly lower-probability choice at step $t$ that would have unlocked a far stronger continuation overall.

A two-step sketch makes this concrete: suppose at step $1$ token `"A"` has probability $0.5$ and token `"B"` has probability $0.4$. Greedy immediately picks `"A"` and discards `"B"` forever. Yet suppose the best continuation after `"A"` only has probability $0.4$ (joint path score $0.5 \times 0.4 = 0.20$), whereas `"B"` leads to a rock-solid continuation with probability $0.9$ (joint path score $0.4 \times 0.9 = 0.36$). Greedy never even sees the better $0.36$ sequence.

### Beam Search

To widen that narrow horizon, **Beam Search** keeps $k$ parallel partial sequences (**hypotheses**) alive at every time step instead of just one, where $k$ is called the **beam width**. At each step, every active hypothesis is expanded with candidate next tokens, and the algorithm retains only the top $k$ sequences with the highest cumulative probability scores, pruning away all weaker branches. Returning to our two-step sketch above, a beam width of $k = 2$ carries both `"A"` ($0.5$) and `"B"` ($0.4$) forward to step $2$, expands both, and immediately discovers the superior $0.36$ path over the $0.20$ path.

Beam search noticeably improves grammatical polish and global coherence compared to greedy decoding. Yet both greedy search and beam search share a well-known failure mode in open-ended generation: maximizing likelihood too aggressively tends to favor bland, overly safe phrases and awkward repetition loops (for instance, *"I don't know. I don't know. I don't know..."*, because repeating an already-seen phrase often carries artificially high probability)—a phenomenon documented in depth by Holtzman et al. as *text degeneration*.

## Stochastic Sampling Methods

To break out of repetitive deterministic loops and produce natural, engaging prose, we replace strict argmax selection with **stochastic sampling**—drawing the next token randomly according to the predicted probability distribution. Three core controls shape how modern systems sample safely.

### Temperature Scaling

Before converting raw **logits** $z = (z_1, \dots, z_{|V|})$ (unbounded pre-softmax scores from the final linear layer) into probabilities via softmax, **Temperature Scaling** rescales every logit by dividing it by a positive scalar $T > 0$:

> [!abstract] Definition: Temperature Scaling
> Given raw vocabulary logits $z_i$ and a temperature parameter $T > 0$, the temperature-scaled softmax probability of token $w_i$ is:
> $$
> P_T(w_i) = \frac{\exp(z_i / T)}{\sum_{j=1}^{|V|} \exp(z_j / T)}
> $$
> - **$T > 1$ (High Temperature):** Flattens the distribution, raising the relative probability of less common words and increasing creative diversity.
> - **$T < 1$ (Low Temperature):** Sharpens the distribution, concentrating probability mass on the model's highest-confidence predictions for focused, conservative output.
> - **$T = 1$:** Preserves the unmodified model distribution.

Notice the exact mechanism in the numerator $\exp(z_i / T)$ and normalization denominator $\sum_{j=1}^{|V|} \exp(z_j / T)$: dividing logits by $T$ stretches or compresses the gaps between rival scores before exponentiation amplifies them. Check a tiny $3$-token example with raw logits $z = (2.0, 1.0, 0.0)$:
- At **$T = 1.0$** (unmodified), the probabilities are $(66.5\%, 24.5\%, 9.0\%)$.
- At **$T = 0.5$** (cold), dividing by $0.5$ doubles the logit gaps to $(4.0, 2.0, 0.0)$, sharpening probabilities to $(86.7\%, 11.7\%, 1.6\%)$—and in the limit $T \to 0^+$, $100\%$ of the probability collapses onto the single largest logit, recovering Greedy Search.
- At **$T = 2.0$** (hot), dividing by $2.0$ halves the logit gaps to $(1.0, 0.5, 0.0)$, flattening probabilities to $(50.6\%, 30.7\%, 18.6\%)$—and as $T \to \infty$, all tokens become equally likely (pure uniform randomness).

Temperature scaling alone carries a real hazard: when $T > 1$ flattens the distribution, tens of thousands of implausible tokens sitting in the vocabulary's **long tail**—each individually tiny, yet collectively numerous—soak up substantial total probability mass, risking sudden nonsensical word choices mid-sentence.

### Top-k Filtering

To protect stochastic sampling from that chaotic long tail, **Top-$k$ Filtering** truncates the candidate pool strictly to the $k$ most probable tokens (for instance, top $10$ or top $20$), sets the probability of every token outside that top-$k$ list to zero, and **renormalizes** the surviving probabilities (dividing each surviving token's probability by their sum so the truncated pool totals $1$ again) before drawing a sample.

*(Note how the letter $k$ is reused across Week 6: in Section 6.3's DSA it counted the top-$k$ attended key tokens; in Beam Search it meant the **beam width** of parallel partial sequences; here in Top-$k$ filtering it counts the **fixed pool size** of candidate vocabulary tokens kept at a single step.)*

While top-$k$ cleanly prunes absurd low-probability words, its **static pool size $k$** creates a subtle mismatch with real language uncertainty:

- **When the model is highly confident** (a sharp, peaked distribution—say after `"The capital of France is"`, where only $2$ or $3$ tokens make sense), a fixed $k = 20$ forces $17$ poor, low-probability tokens into the candidate pool.
- **When the model is genuinely uncertain** (a flat distribution—say after `"Yesterday I walked into the"`, where $50$ nouns are equally valid creative continuations), a fixed $k = 20$ arbitrarily chops off valid options.

### Nucleus Sampling (Top-p)

To eliminate the rigidity of a static $k$, Holtzman et al. introduced **Nucleus Sampling**, widely known as **Top-$p$ Sampling**.

> [!abstract] Definition: Nucleus Sampling (Top-p)
> Given a cumulative probability threshold $p \in (0, 1]$ (commonly $p \approx 0.90$), **Nucleus Sampling** sorts vocabulary tokens in descending order of probability and forms the smallest top-ranked subset $V^{(p)} \subseteq V$ (the **nucleus**) whose cumulative probability mass meets or exceeds $p$:
> $$
> \sum_{w \in V^{(p)}} P(w \mid x, y_{<t}) \ge p
> $$
> Probabilities outside $V^{(p)}$ are zeroed out, the remaining probabilities inside $V^{(p)}$ are renormalized, and the next token is sampled from $V^{(p)}$.

Let's read that sum concretely: you sort all tokens from most likely to least likely and keep adding tokens into the subset $V^{(p)}$ until their combined probability reaches at least $p$ (say $90\%$), then discard the entire remaining tail and renormalize $V^{(p)}$. Look at how gracefully the nucleus adapts to model confidence:
- On a razor-sharp distribution where the top token already holds $92\%$ probability, the nucleus $V^{(0.90)}$ shrinks automatically to just that **$1$ token**—letting zero junk slip in.
- On a flat creative prompt where it takes $35$ plausible words to accumulate $90\%$ probability mass, the nucleus $V^{(0.90)}$ expands automatically to keep all **$35$ tokens** alive.

That dynamic adaptability makes Top-$p$ sampling the preferred default strategy across modern generative AI systems.

## Aligning Decoding Parameters to Downstream Tasks

| Decoding Strategy | Category | Core Mechanism | Strengths | Limitations / Pitfalls | Best-Fit Tasks |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Greedy Search** | Deterministic | Picks single highest-probability token at each step | Extremely fast, deterministic | Myopic; prone to dull, repetitive loops | Fast factual lookup, strict coding baselines |
| **Beam Search** | Deterministic | Maintains top-$k$ cumulative-score hypotheses in parallel | Stronger global coherence than greedy | Higher compute; still vulnerable to safe/repetitive degeneration | Structured reasoning, math, translation |
| **Temperature ($T$)** | Stochastic modifier | Divides logits by $T$ before softmax | Smoothly dials focus ($T < 1$) vs. diversity ($T > 1$) | High $T$ alone admits chaotic long-tail tokens | Combined with Top-$k$ or Top-$p$ across tasks |
| **Top-$k$ Filtering** | Stochastic truncation | Samples only from fixed top-$k$ tokens | Prunes nonsensical long tail cleanly | Static $k$ fails to adapt to peaked vs. flat confidence | Controlled creative generation |
| **Nucleus (Top-$p$)** | Stochastic adaptive truncation | Samples from smallest prefix summing to $\ge p$ | Dynamically shrinks/expands pool with confidence | Requires tuning $p$ alongside $T$ | Natural dialogue, storytelling, general chat (modern default) |

Just like architectural selection in Section 6.1, decoding choices must be driven by the task:

- **Precision-critical tasks** (logical reasoning, multi-step mathematics, factual code generation): favor deterministic strategies (Greedy or Beam Search) or low temperature ($T < 1$) where accuracy and predictability matter most.
- **Open-ended generative tasks** (natural dialogue, creative writing, storytelling): favor stochastic sampling combining Temperature with Top-$k$ or Top-$p$ Nucleus Sampling.

> [!note] Empirical Tuning in Practice
> There are no rigid universal cutoffs for $T$, $k$, or $p$. In production workflows (such as translation, chat, or summarization), choosing decoding hyperparameters is an iterative **trial-and-error** process: select a sensible baseline configuration, inspect outputs on representative validation prompts, and adjust until coherence and diversity hit the sweet spot.

So far, we have followed the entire lifecycle of modern Transformers: architecture families, scaling laws, hardware efficiency, subword tokenization, and controllable decoding. Now let's step back and ask a practical engineering question: how do ordinary organizations harness these massive pre-trained models without spending millions of dollars training one from scratch? That brings us to transfer learning—NLP's equivalent of Week 2's computer vision revolution—and the enterprise decision between pre-training, fine-tuning, and Retrieval-Augmented Generation.

---

# 6.5 Transfer Learning with Transformers

## Overcoming Historical NLP Bottlenecks

Before Transformers arrived, building high-performing NLP systems felt like reinventing the wheel for every single domain: you trained one isolated model from scratch for medical records, another from scratch for legal briefs, and yet another for customer reviews. Why did general-purpose transfer learning—something computer vision engineers had enjoyed for years with ImageNet-pretrained CNNs (Week 2)—remain stubbornly out of reach in early NLP? Two structural bottlenecks blocked the way:

1. **Static Word Embeddings:** Earlier embedding algorithms such as **Word2Vec** mapped every word in the dictionary to a single, frozen coordinate vector regardless of surrounding words. Returning to our earlier polysemy example, `"bank"` always received the exact same static vector whether it sat inside a financial audit or a poem about a river—forcing downstream models to do all contextual disambiguation themselves.
2. **The Sequential RNN Bottleneck:** Recurrent Neural Networks processed text strictly one token after another. Because step $t$ could not begin until step $t - 1$ finished, RNNs could not saturate modern GPUs in parallel, struggled to carry memory cleanly across long sequences, and made web-scale general pre-training computationally impractical.

## Multi-Head Self-Attention: The Engine of Contextual Transfer

The Transformer dismantled both bottlenecks at once by replacing token-by-token recurrence with parallel **Multi-Head Self-Attention**. Recall from Week 5 how data flows through a single Transformer layer in four clean stages:

1. Raw text is segmented into discrete subword tokens.
2. Token embedding vectors are summed with positional encodings to record word order.
3. Learned linear projections transform the token vectors into parallel **Query ($Q$)**, **Key ($K$)**, and **Value ($V$)** matrices to compute multi-head attention.
4. A residual **Add & Norm** connection—adding the sub-layer's original input straight back onto its attention output (a skip connection that preserves gradient flow) and applying **Layer Normalization** (rescaling each token's activations to keep numbers well-behaved)—stabilizes the representation and feeds it into a position-wise feed-forward network.

At the mathematical heart of Stage 3 sits **Scaled Dot-Product Attention**:

> [!abstract] Definition: Scaled Dot-Product Attention
> Given Query matrix $Q$, Key matrix $K$ (each of key dimension $d_k$), and Value matrix $V$, **Scaled Dot-Product Attention** computes context-aware output representations as:
> $$
> \text{Attention}(Q, K, V) = \text{softmax}\!\left(\frac{Q K^\top}{\sqrt{d_k}}\right) V
> $$
> - The dot product $Q K^\top$ scores how strongly every token should attend to every other token in the sequence.
> - Dividing by $\sqrt{d_k}$ scales down large dot-product magnitudes so softmax does not saturate, stabilizing gradients during backpropagation.
> - Softmax normalizes the scores into attention weights, which compute a dynamic weighted sum of the Value vectors $V$.

Let's read each piece intuitively: think of every token issuing a **Query** ($Q$, *"what context am I looking for?"*) that is compared via dot products against every other token's **Key** ($K^\top$, *"what information do I advertise?"*). Because dot products between $d_k$-dimensional vectors grow in variance proportionally to $d_k$, dividing the numerator $Q K^\top$ by $\sqrt{d_k}$ keeps the pre-softmax scores at a steady scale—preventing **softmax saturation** (where huge positive or negative inputs push softmax outputs close to $0$ or $1$ and flatten gradients almost to zero). Multiplying the resulting attention probabilities by the **Value** vectors ($V$, *"the actual semantic content to retrieve"*) produces a freshly contextualized vector for every token.

Running this exact mechanism across **multiple independent attention heads in parallel** lets every layer simultaneously track grammar, resolve pronoun references, and synthesize nuanced semantics—creating **dynamic contextual embeddings** where `"bank"` automatically shifts its coordinates to match its surrounding sentence.

## The NLP ImageNet Moment: Pre-Train Once, Fine-Tune Anywhere

GPU-parallel execution plus dynamic contextual representations triggered what the AI community calls the **"NLP ImageNet Moment"**—true general-purpose **Transfer Learning**. Remember from Week 2 how computer vision transformed once teams stopped training CNNs from random weights and instead downloaded ImageNet-pretrained backbones, swapping out only the final classification head? Transformers brought that exact two-phase playbook to language—with an even bigger advantage: whereas ImageNet required millions of hand-labeled photos, NLP pre-training is self-supervised on raw, unlabeled text. Modern NLP therefore follows a universal motto: *"Pre-train once, fine-tune anywhere."*

- **Phase 1 — Pre-Training:** Train a massive **foundation model** (a large general-purpose backbone such as **BERT**, **GPT**, or **T5**) once on billions of unlabeled tokens at high computational cost to internalize broad linguistic structure and world knowledge.
- **Phase 2 — Fine-Tuning:** Load those pre-trained weights, bolt a lightweight task-specific head on top, and train briefly on a targeted labeled dataset. Because the backbone already understands language, fine-tuning achieves near-state-of-the-art accuracy on sentiment classification, translation, or question answering in just minutes on a single GPU.

Notice a subtle nuance in how practitioners use the term **fine-tuning**: sometimes it means freezing the pre-trained backbone and training *only* the newly attached classification head, and more commonly (as we will do in Section 6.6) it means updating *both* the new head and the full backbone together using a tiny learning rate. That naturally raises an important concern: *does fine-tuning on specialized data erase what the model originally knew?* When fine-tuning focuses primarily on adapting the outer task-specific layers while leaving the core foundational layers largely intact (or nudging them gently with a small learning rate), the model preserves its general pre-trained language competence while cleanly acquiring the new downstream skill.

## Evaluating Fine-Tuned Models and Choosing an Enterprise Strategy

### Verifying Transfer Learning Performance

After fine-tuning a Transformer on domain-specific data, how do you verify that it genuinely absorbed the new task *and* preserved its baseline language ability? Practitioners combine two complementary checks:

1. **Direct Probing (Qualitative Verification):** Query the fine-tuned model directly with concrete test prompts drawn from the newly introduced domain to inspect whether its responses are accurate, coherent, and sensible.
2. **Task-Specific Evaluation Metrics (Quantitative Verification):** Measure generalization rigorously on a **held-out test set** (labeled examples never seen during training) using metrics matched to the task—for text classification, that includes overall accuracy alongside **precision** (of all items the model predicted positive, what fraction truly are positive), **recall** (of all truly positive items, what fraction the model caught), and a **confusion matrix** (the grid counting true/false positives and true/false negatives to expose *which* classes the model confuses), while translation, summarization, and question answering use their own dedicated automated metrics.

### Pre-Training from Scratch vs. Fine-Tuning vs. RAG

In real-world enterprise deployments—such as building a specialized **banking** or **healthcare** chatbot—engineering leaders face a pivotal architectural decision: should they pre-train a model from scratch, fine-tune an existing pre-trained backbone, or keep a generic model's weights fixed and supply external knowledge at runtime?

Here is the catch with pure parametric weights: any pre-trained model captures a **static snapshot** of the world frozen at its training cutoff date. Ask it about breaking news or newly revised policies—for instance, updated **RBI financial regulations**—and it can become outdated and **hallucinate** (confidently fabricating plausible-sounding but factually false answers). **Retrieval-Augmented Generation (RAG)** directly solves this problem without ever retraining the base model's weights. At runtime, when a user asks a question, a RAG pipeline searches an external, up-to-date database of policy or domain documents, retrieves the most relevant passages, and pastes them directly into the LLM's input prompt as grounding context so the model answers straight from verified evidence. Importantly, adding updated documents to a RAG knowledge store augments existing context rather than forcing a full model retrain—making periodic knowledge updates (every $6$ to $12$ months, or even daily) dramatically cheaper than repeating pre-training.

| Enterprise Strategy | Core Mechanism | Data & Compute Cost | Handling Evolving Knowledge (e.g., New Regulations) | When to Choose |
| :--- | :--- | :--- | :--- | :--- |
| **Pre-Training from Scratch** | Train an entire LLM from random weights on massive domain/general corpora | Extremely high (massive GPU clusters & data curation) | Requires costly full retraining every $6$–$12$ months to stay current | Almost exclusively tech giants (Google, Microsoft, Meta, OpenAI) with massive infrastructure |
| **Fine-Tuning (Transfer Learning)** | Take a pre-trained backbone, attach/adapt outer task layers on labeled domain data | Low to moderate (minutes to hours on modest hardware) | Requires periodic re-fine-tuning if task distribution shifts | Adapting a base model to a specific structured task (classification, NER, domain tone/format) |
| **Retrieval-Augmented Generation (RAG)** | Keep generic LLM weights fixed; retrieve current external/policy documents as runtime context | Very low (no weight retraining required) | Cheaply update the external document store whenever policies or facts change | Small, mid-size, and large organizations needing accurate, real-time domain answers (e.g., banking/healthcare chatbots) |

> [!note] Industry Rule of Thumb
> Even large enterprises rarely train foundation models from scratch. The standard industry playbook is to adopt an existing pre-trained foundation model and combine **fine-tuning** (for task structure and behavior) with **RAG** (for dynamic, rapidly evolving organizational facts and policies).

Everything we have studied across Sections 6.1 through 6.5—bidirectional encoders, WordPiece subword tokenization, logits and softmax, and Phase 2 transfer learning—now converges in code. In Section 6.6, we step directly into PyTorch and Hugging Face to fine-tune a compact BERT variant (**DistilBERT**) for binary sentiment classification from setup to live inference.

---

# 6.6 Experiential Learning: Fine-Tuning DistilBERT for Sentiment Classification

## Problem Framing and Motivation: Why DistilBERT?

Full-scale Transformer encoders like BERT-Base deliver exceptional contextual accuracy, yet their parameter count and inference latency can be heavy for laptops, CPUs, or latency-sensitive services. In this Experiential Learning lab (`Module_6_EL_.ipynb`), we build an end-to-end transfer learning pipeline for binary sentiment classification using **DistilBERT**—introduced by Sanh et al. (2019) in *"DistilBERT, a distilled version of BERT: smaller, faster, cheaper and lighter."*

How does DistilBERT shrink BERT without throwing away its hard-won language understanding? Rather than removing individual weights (*pruning*) or storing weights in lower-bit arithmetic (*quantization*), it uses **knowledge distillation**: a compact $6$-layer **student** network is trained to imitate a full $12$-layer BERT-Base **teacher**. Crucially, instead of learning only from rigid one-hot answers ($0$ or $1$), the student is trained to match the teacher's full **soft probability distribution** over candidate tokens—absorbing the subtle relative similarities between plausible words that the large teacher discovered during pre-training. This produces an impressive efficiency profile:

- Retains **$97\%$** of BERT's language comprehension capabilities.
- Reduces parameter count by **$40\%$**.
- Runs **$60\%$** faster than full BERT.

Our lab walks through five engineering stages: (1) setting up the PyTorch and Hugging Face environment, (2) tokenizing raw movie-review text with `DistilBertTokenizerFast` and wrapping it into a PyTorch `Dataset`, (3) initializing `DistilBertForSequenceClassification` with pre-trained weights and a newly attached $2$-class head, (4) fine-tuning the model with `AdamW` and linear warmup scheduling, and (5) running sentiment inference on an unseen review.

> [!note] Hugging Face `Trainer` API vs. Explicit PyTorch Training Loop
> Notice an instructive engineering nuance in the notebook: the setup imports Hugging Face's high-level `Trainer` and `TrainingArguments` (alongside a `compute_metrics` callback), which in larger production workflows automate gradient accumulation, evaluation intervals, scheduling, and device placement. In the executed training cell, however, the lab runs a **native PyTorch training loop** using `DataLoader`, `AdamW`, `get_linear_schedule_with_warmup`, and gradient clipping so that every single step—forward pass, automatic loss computation, backpropagation, gradient clipping, and scheduler stepping—remains completely transparent.

## Environment Setup and Dependencies

First, the notebook installs `tf-keras` (resolving `tf-keras-2.21.0` for Hugging Face compatibility in the SageMaker environment) and imports PyTorch, NumPy, and the Hugging Face `transformers` library (the standard open-source hub for pre-trained Transformer checkpoints and tokenizers). Calling `torch.manual_seed(42)` fixes PyTorch's random number generator so weight initialization of the new classification head and batch shuffling remain reproducible across runs, while `device` automatically selects a CUDA GPU if present or falls back cleanly to CPU.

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

Remember from Section 6.3 that Transformers never read raw Python strings—they expect rectangular batches of integer token IDs. Because real sentences have different lengths (a **ragged batch**), calling the tokenizer with `padding=True`, `truncation=True`, and `max_length=128` enforces a uniform tensor shape across the batch: any review longer than $128$ tokens is clipped, while shorter reviews are padded at the end with dummy `[PAD]` tokens up to the longest review in the batch.

To stop self-attention from wasting attention weight on those meaningless padding tokens, the tokenizer returns *two* synchronized tensors:
- **`input_ids`**: the sequence of integer WordPiece vocabulary IDs representing each token.
- **`attention_mask`**: a parallel binary tensor containing $1$ for every genuine token and $0$ for every artificial `[PAD]` slot, instructing self-attention to ignore padded positions completely.

> [!warning] Overloaded Term Alert: All Three "Masks" in Week 6
> You have now seen the word **"mask"** mean three completely distinct mechanisms across Transformer models:
> 1. **MLM `[MASK]` token (Section 6.1):** Replaces $15\%$ of genuine input words with a blank placeholder during BERT pre-training so the bidirectional encoder must guess them from context.
> 2. **Causal attention mask (Section 6.2):** An upper-triangular $-\infty$ matrix applied inside decoder self-attention so token $i$ cannot attend to future tokens $j > i$.
> 3. **Padding `attention_mask` (Section 6.6):** A binary $1/0$ mask telling the encoder to skip artificial `[PAD]` tokens added only to make variable-length reviews fit inside a rectangular batch tensor.

To connect our tokenized dictionary to PyTorch's batching machinery, we define a custom `Dataset` subclass, `TextClassificationDataset`: `__len__` tells PyTorch how many samples exist, and `__getitem__` packages the `idx`-th sample's `input_ids`, `attention_mask`, and target `labels` into a single dictionary of PyTorch tensors matching the exact keyword interface expected by Hugging Face models. We then construct a lightweight $4$-sample binary sentiment dataset ($1$ = Positive, $0$ = Negative) and tokenize it with `DistilBertTokenizerFast.from_pretrained("distilbert-base-uncased")`—a fast Rust-backed WordPiece tokenizer matched to the checkpoint (`base` refers to standard model width; `uncased` lowercases all text before splitting, so `"Great"` and `"great"` share one token ID).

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

Next, we define `compute_metrics(eval_pred)`, which receives a tuple of raw model **logits** (one unnormalized score per class) and ground-truth `labels`, picks each example's winning class index via `np.argmax(logits, axis=-1)` (taking the index of the highest score along the final class axis), and computes mean classification accuracy. As highlighted during the Week 6 review Q&A, when moving from a toy batch to a real held-out test set, this exact callback is where you should also plug in a **confusion matrix**, **precision**, and **recall** to verify classification quality beyond simple accuracy.

We then download the pre-trained `distilbert-base-uncased` checkpoint via `DistilBertForSequenceClassification.from_pretrained(..., num_labels=2)` and move it onto `device` with `.to(device)`. Pay close attention to the warning Hugging Face prints below: it explicitly notifies us that `pre_classifier.weight`, `pre_classifier.bias`, `classifier.weight`, and `classifier.bias` were **newly initialized** with random numbers rather than loaded from the checkpoint. That warning is not an error—it is Phase 2 transfer learning happening right before your eyes! The pre-trained $6$-layer DistilBERT encoder backbone is loaded intact, while a brand-new two-layer binary classification head is bolted onto the top, ready to learn how to map DistilBERT's contextual representation into Negative ($0$) vs. Positive ($1$) logits.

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

Before running the loop, let's summarize the exact architecture and optimization hyperparameters configured in the notebook—and understand *why* each optimization choice is standard for Transformer fine-tuning:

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

Four PyTorch and Hugging Face idioms here are worth unpacking carefully:
1. **`AdamW` (Adam with Decoupled Weight Decay):** Standard `Adam` mixes $\ell_2$ regularization into its adaptive gradient moments, which distorts regularization strength across parameters. `AdamW` applies **decoupled weight decay** ($\lambda = 0.01$), shrinking weights gently toward zero directly during the parameter update step instead. Notice also how tiny the learning rate is ($\eta = 5 \times 10^{-5}$, compared to $10^{-3}$ when training networks from scratch)—we want to steer the pre-trained encoder gently rather than wrecking its linguistic knowledge.
2. **Linear Learning-Rate Warmup (`get_linear_schedule_with_warmup`):** Because the new `classifier` head starts with random weights, its very first gradients are noisy. **Warmup** ramps the learning rate smoothly from $0$ up to $\eta$ over `num_warmup_steps` so early random gradients from the fresh head do not deliver a violent shock to the pre-trained encoder layers, then decays the learning rate linearly back to $0$ over the remaining steps.
3. **Automatic Loss Computation (`outputs.loss`):** A neat ergonomic feature of Hugging Face classification models is that passing `labels=labels` alongside `input_ids` and `attention_mask` instructs the model to compute the cross-entropy loss internally and return it directly in `outputs.loss` (alongside the raw predictions in `outputs.logits`).
4. **Gradient Clipping (`clip_grad_norm_`):** After `loss.backward()` computes gradients, `torch.nn.utils.clip_grad_norm_(model.parameters(), max_norm=1.0)` checks the combined $\ell_2$ norm of all gradients and rescales them if they exceed $1.0$, guarding Transformer layers against sudden exploding updates before `optimizer.step()` updates weights and `scheduler.step()` advances the learning rate.

We set `model.train()` (activating training-only behaviors like dropout), wrap `train_dataset` in a `DataLoader` (`batch_size=2, shuffle=True`), clear old gradients with `optimizer.zero_grad()` on every batch, and run $3$ epochs ($6$ total steps).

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

Look closely at that average loss progression: it starts at $0.7063$ in Epoch $1$—right around the theoretical random-chance baseline for binary cross-entropy, $-\ln(0.5) = \ln 2 \approx 0.693$, because the newly initialized head begins by guessing roughly $50\% / 50\%$. It then drops cleanly to $0.6631$ in Epoch $2$, before rebounding slightly to $0.6817$ in Epoch $3$. As emphasized in the Week 6 review walkthrough, tracking epoch loss gives an immediate diagnostic signal: when loss stops decreasing and begins climbing back up (from $0.6631$ to $0.6817$), **stopping at Epoch 2** avoids wasting compute or degrading the weights further. Note also that because our demonstration uses only $4$ samples ($6$ total steps, $5$ of which are spent ramping up the learning rate during warmup), the loss fluctuations are naturally noisier than what you observe on a full-scale dataset.

## Inference Verification and Practical Takeaways

With fine-tuning complete, we run live inference on a brand-new positive review. Look at the exact PyTorch and Hugging Face inference idioms inside `predict_sentiment`:
- `model.eval()` switches off stochastic training layers (like dropout) so predictions are clean and deterministic.
- `tokenizer(text, return_tensors="pt", truncation=True, padding=True).to(device)` converts the single raw string directly into PyTorch tensors (`"pt"`) containing `input_ids` and `attention_mask` on the target device.
- `with torch.no_grad():` disables PyTorch's autograd gradient tape to save memory and speed up inference.
- `model(**inputs).logits` unpacks the dictionary keys (`input_ids` and `attention_mask`) as keyword arguments into DistilBERT and extracts the $2$ raw class logits.
- `torch.softmax(logits, dim=-1)` turns those raw logits into class probabilities summing to $1$, and `torch.argmax(probabilities, dim=-1).item()` extracts the winning integer class ID ($0$ or $1$) as a plain Python integer so we can look up the human-readable label and confidence percentage.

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

The fine-tuned model correctly classifies the unseen sentence as **Positive** with **$50.46\%$ confidence**. Why is the confidence only modestly above $50\%$? Because the newly initialized classification head only saw $4$ labeled training sentences across $6$ tiny gradient steps—just enough to tilt the decision boundary in the right direction, while illustrating why larger labeled datasets are required to build sharp, well-calibrated probability margins.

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

Across Week 6, we watched a single architectural primitive—self-attention—transform the entire landscape of natural language: splitting into bidirectional encoders like BERT and DistilBERT for deep comprehension, scaling as uniform decoder-only LLMs under power-law compute budgets, overcoming GPU memory and vocabulary walls through FlashAttention and subword tokenization, and adapting rapidly to downstream tasks through pre-train-then-fine-tune transfer learning. That raises an electrifying cross-domain question for **Week 7 — Vision Transformers (ViTs)**: if self-attention and large-scale pre-training conquered 1D text sequences so decisively, can we slice 2D images into patch "tokens" and let this exact same Transformer backbone challenge Convolutional Neural Networks head-to-head on computer vision?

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
