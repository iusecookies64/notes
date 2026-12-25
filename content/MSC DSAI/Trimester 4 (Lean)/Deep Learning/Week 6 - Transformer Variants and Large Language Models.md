> [!info] Beginner-Friendly Lean Notes
> **What This Week Answers:** How did the original Transformer split into **BERT**, **GPT/LLMs**, and **T5**—and how do real AI teams make them fast on GPUs, break text into tokens, pick output words, and deploy them cheaply in business?
> **Read Time:** ~10 min | **Full Detailed Notes:** [Open Original Note](<../../Trimester 4/Deep Learning/Week 6 - Transformer Variants and Large Language Models.md>)

# The Big Picture: One Engine, Three Specialized Shapes

Week 5 built the classic two-part Translator (an **Encoder** to read, plus a **Decoder** to write). Very quickly, AI engineers realized you don't always need *both* halves! Reading comprehension wants to see the whole sentence at once, while chatbots need to write one word at a time.

Week 6 follows the entire modern LLM lifecycle: splitting the Transformer into **3 design families & BERT** (`6.1`) $\to$ scaling **Decoder-only LLMs** with scaling laws & alignment (`6.2`) $\to$ beating **GPU memory & vocabulary bottlenecks** (`6.3`) $\to$ choosing **decoding rules** to turn probabilities into text (`6.4`) $\to$ **Transfer Learning vs. Fine-Tuning vs. RAG** (`6.5`) $\to$ fine-tuning **DistilBERT** in PyTorch (`6.6`).

---

# 6.1 Three Transformer Variants and BERT

All three Transformer families reuse the exact same building blocks—**self-attention** and **FFNs** (position-wise feed-forward networks)—wired for different directions of information flow:

| Variant | How Attention Looks | Generates Text? | Best For | Famous Models |
| :--- | :--- | :---: | :--- | :--- |
| **Encoder-Only** | **Unmasked bidirectional** (sees left & right at once) | No (understanding only) | Sentiment/classification, **NER** (tagging names/places like `"Marie Curie"` / `"Paris"`), dense embeddings & semantic search | **BERT**, **DistilBERT** |
| **Decoder-Only** | **Causally masked** (sees only left/past tokens $j \le t$) | Yes (next-token loop) | Chat, essays, open-ended writing, code generation | **GPT**, **Llama**, **Claude** |
| **Encoder–Decoder** | Bidirectional encoder + causal decoder + **cross-attention** | Yes (tied to source) | Translation, **abstractive summarization** (writing fresh summaries, not copy-pasting), reference Q&A | **T5**, **BART** |

**Rule of thumb for picking a variant:** Match the attention flow to the task, and **don't waste a giant LLM** on simple classification when a tiny encoder runs faster and cheaper!

## BERT and Deep Bidirectional Reading

Strictly left-to-right models get stuck on **polysemous words** (words with multiple meanings, like `"bank"`). In *"I walked down to the bank to..."*, a left-to-right reader has not seen `"river"` or `"deposit"` yet, so it has to guess blind. **BERT** (Bidirectional Encoder Representations from Transformers) reads the entire sentence in both directions at once, immediately linking `"bank"` to `"river"` or `"deposit"`.

**Wait—why couldn't BERT just train on "predict the next word"?** Because in a multi-layer bidirectional network, word $i$ would secretly peek at word $i+1$ (**information leakage**) and cheat! BERT solved this with two **self-supervised** (no human labels needed!) pre-training games:

1. **Masked Language Modeling (MLM):** Randomly hide **$15\%$** of input tokens (mostly replacing them with `[MASK]`) and make BERT guess the missing words from the remaining $85\%$ context (e.g., `"The [MASK] barked loudly at the mailman"` $\to$ `"dog"`). This teaches grammar, **collocations** (natural pairings like *"heavy rain"*), and meaning without leaking answers.
2. **Next Sentence Prediction (NSP):** Feed sentence pairs $(A, B)$ — $50\%$ real consecutive pairs (`IsNext`) and $50\%$ random mismatches (`NotNext`) — so BERT learns document flow for Q&A and **textual inference** (checking if sentence B agrees with or contradicts A).

**BERT's 2-Phase Workflow:** **(1) Pre-train once** at huge cost on BooksCorpus + English Wikipedia ($3.3\text{ billion}$ words) $\to$ **(2) Fine-tune cheaply** by snapping on a tiny task head (like a 2-class sentiment classifier) and training briefly on labeled data.

---

# 6.2 Decoder-Only Models and Large Language Models (LLMs)

Why did frontier LLMs (**GPT, Llama, Claude**) drop the Encoder and Cross-Attention completely?
1. **Simpler architecture** (one uniform stack of identical decoder blocks, easy to split across GPU clusters).
2. **100% compute focus** (every single parameter trains on next-token prediction).
3. **Predictable scaling** across billions of parameters and trillions of tokens.

## Autoregressive Loop & Causal Mask Math

Decoder-only LLMs turn *every* task (Q&A, translation, coding) into text completion from a **prompt** via a **4-step autoregressive loop**: `(1) Feed current tokens` $\to$ `(2) Forward pass through N decoder blocks` $\to$ `(3) Project last hidden state to vocabulary logits (raw scores) + Softmax` $\to$ `(4) Pick next token, append it, repeat until <EOS>`.
*(Example: Given `"the cat sat on the"`, probabilities peak on `"mat"` over `"rug"`/`"roof"` and near zero on nonsense words.)*

At **training time**, we process all $T$ words in parallel on GPUs by adding a **causal mask** $M$ to raw attention scores $S$ *before* Softmax:

$$
M_{i,j} = \begin{cases} 0, & j \le i \\ -\infty, & j > i \end{cases} \qquad \Longrightarrow \qquad A_{i,j} = \text{softmax}(S + M)_{i,j}
$$

Because $e^{-\infty} = 0$, future words ($j > i$) get exact weight $0$ (`"The"` sees only `"The"`; `"cat"` sees `"The", "cat"`; `"sat"` sees all three).

## Scaling Laws, Chinchilla & Emergent Abilities

1. **Neural Scaling Laws:** As parameters ($N$), training tokens ($D$), or compute ($C$) increase, test loss $L$ drops smoothly as a **power law** (a straight downward line on a log-log chart), letting labs forecast huge training runs from small pilots.
2. **Compute Budget & Chinchilla Principle:** Training cost in **FLOPs** (floating-point math operations) is roughly:
   $$
   C \approx 6 N D
   $$
   *(Roughly $2$ FLOPs forward + $4$ FLOPs backward per parameter per token!)* DeepMind's **Chinchilla** study proved that making models huge without enough data wastes compute—for **compute-optimal** training, **scale data tokens $D$ in direct proportion to model size $N$**! (A smaller, well-fed model beats an oversized, undertrained one *and* runs faster!)
3. **Emergent Abilities:** Skills that look near-zero in small models and suddenly jump alive past a scale threshold—such as multi-step math/calculus and **In-Context Learning (ICL)** (learning a new task purely from prompt examples with *zero* weight updates: `"apple -> pomme", "house -> maison", "book ->"` $\to$ `"livre"`).
   > [!warning] The Emergence Debate
   > Some researchers argue "sudden jumps" are actually an **evaluation-metric illusion**: harsh all-or-nothing exact-match grading scores 4-of-5 right digits as `0`, hiding smooth gradual progress underneath!
4. **Beyond Raw Size:** Modern LLMs also focus on **(a) clean curated data** over messy scrapes, **(b) Post-Training Alignment** (turning a raw internet-mimicking **base model** into a safe helper via **SFT** [Supervised Fine-Tuning on good Q&A examples] + **RLHF** [Reinforcement Learning from Human Feedback ranking answers]), and **(c) low inference cost & latency** (response wait time).

---

# 6.3 Making Transformers Fast + Subword Tokenization

## The GPU Bottleneck: Why Attention Is Slow

Standard self-attention creates a $T \times T$ grid, so compute and memory grow quadratically: **$O(T^2)$**. Making a **context window** (max input length $T$) $10\times$ longer ($1{,}000 \to 10{,}000$) blows up the grid **$100\times$** ($10^6 \to 10^8$)!

> [!note] The 61% Rule (Memory-Bound, Not Math-Bound!)
> Profiling GPUs shows an eye-opening surprise:
> - Matrix math accounts for **$99\%$** of raw calculations (FLOPs).
> - Yet shuffling intermediate tensors back and forth between big, slow off-chip **HBM** (High Bandwidth Memory) and tiny, ultra-fast on-chip **SRAM** eats **$61\%$** of total wall-clock time!

Modern efficient Transformers use **hardware-software co-design** to slash memory traffic and quadratic blowup:

| Technique | Bottleneck Fixed | Plain-English Mechanism | Exact or Approx? |
| :--- | :--- | :--- | :--- |
| **FlashAttention** | Slow GPU HBM traffic ($61\%$ rule) | **Tiling** (process chunks inside fast SRAM, never write $T \times T$ to HBM) + **Recomputation** (recompute tiles during backprop instead of storing them $\to$ $O(T)$ memory!) | **100% Exact** math |
| **Sparse Attention (DSA / NSA)** | $O(T^2)$ sequence growth | Skip useless pairs: **DSA** dynamically picks top-$k$ keys; **NSA** uses fixed GPU-friendly hierarchical local windows | Approximation |
| **Mixture of Experts (MoE)** | Huge FFN cost vs. capacity | A **router** wakes up only the top specialized FFN **experts** per token (**conditional computation**) | Structural FFN change |
| **Latent KV Compression (MLA)** | Bloated **KV cache** during decode | After parallel **prefill** (reading prompt), sequential **decode** caches past $K, V$ in HBM; **MLA** shrinks $K, V$ into a tiny low-rank vector per token | Low-rank KV compression |
| **Hybrid Stacks** | Long-context runtime | Mixes standard attention layers with linear-time $O(T)$ layers like **SSMs** (State Space Models) | Mixed backbone |

## Tokenization: Turning Text Into Numbers

Why not chop text by **whole words**? Vocabularies $|V|$ explode with typos/jargon, and unseen words trigger **OOV** (Out-Of-Vocabulary) crashes! Why not chop by **single characters**? Zero OOV, *but* sequences $T$ become super long (crushing $O(T^2)$ attention!). **Subword tokenization** hits the sweet spot: common words stay whole, while rare words split into reusable pieces (**morphemes**).

| Tokenizer | How It Builds Vocabulary | Space & Piece Style | Best Strength | Used In |
| :--- | :--- | :--- | :--- | :--- |
| **BPE** *(Byte Pair Encoding)* | Bottom-up: greedily merges **most frequent** adjacent pair (`"low"`/`"lower"`; `"unhappiness"` $\to$ `["un", "happi", "ness"]`) | Needs whitespace splitting first | Simple, fast, captures roots cleanly | **GPT** family |
| **WordPiece** | Bottom-up: merges pair maximizing language-model likelihood (**PMI** — favors sticky pairs, not just frequent letters) | Uses `##` for word continuations (`"playing"` $\to$ `["play", "##ing"]`) | Higher-information merges than raw counts | **BERT**, **DistilBERT** |
| **SentencePiece** | Raw Unicode stream (no space-splitting!); runs **BPE** or top-down **Unigram** pruning | Encodes spaces explicitly as `_` | **100% reversible**; works on unspaced scripts (**Chinese, Japanese, Thai**) | **T5**, **mBERT** |

> [!note] Vocabulary Size Trade-Off ($|V|$ vs. $T$)
> Bigger $|V|$ packs more letters per token $\to$ shorter sequences $T$ (cheaper $O(T^2)$ attention), **but** bloats the embedding & output tables in GPU memory!

---

# 6.4 Decoding Strategies (Picking the Next Word)

Ideally we want the full sequence $y = (y_1, \dots, y_L)$ with the highest overall probability $\prod_{t=1}^{L} P(y_t \mid x, y_{<t})$. Checking all $|V|^L$ combinations (e.g., $50{,}000^{20}$) is impossible, so we use fast approximations:

## Deterministic Methods (Predictable, No Dice Rolling)
- **Greedy Search:** Always grab the single highest-% token right now ($\arg\max$). Super fast, **but myopic (short-sighted)**: picking `"A"` ($0.5 \to 0.4$, joint $0.20$) misses `"B"` ($0.4 \to 0.9$, joint **$0.36$**)!
- **Beam Search:** Tracks the top-$k$ running paths (**beam width** $k$) in parallel, finding higher joint-probability sentences (e.g., catches the $0.36$ path with $k=2$).
- **Shared flaw:** Both greedy and beam suffer **text degeneration** on open-ended writing—safe, bland, repetitive loops (*"I don't know. I don't know..."*).

## Stochastic Sampling (Controlled Creativity)
1. **Temperature Scaling ($T > 0$):** Divides raw logits $z_i$ by $T$ before Softmax:
   $$
   P_T(w_i) = \frac{\exp(z_i / T)}{\sum_{j=1}^{|V|} \exp(z_j / T)}
   $$
   - **$T < 1$ (Cold/Sharp):** Focuses on top picks ($T \to 0^+$ becomes Greedy). For logits `(2, 1, 0)`: $T=0.5$ sharpens `(66.5%, 24.5%, 9.0%)` to `(86.7%, 11.7%, 1.6%)`.
   - **$T > 1$ (Hot/Flat):** Boosts creativity ($T=2.0$ flattens to `(50.6%, 30.7%, 18.6%)`), **but** raises collective odds on thousands of weird **long-tail** nonsense words!
2. **Top-$k$ Filtering:** Keeps only the top $k$ words, zeroes the rest, and renormalizes. **Catch:** A fixed $k = 20$ keeps ~17 junk words on a certain prompt (`"The capital of France is"`) yet cuts valid nouns on an open prompt (`"Yesterday I walked into the"`).
3. **Nucleus Sampling (Top-$p$) — Modern Default!** Keeps the **smallest top group** whose probabilities add up to at least $p$ (e.g., $p = 0.90$): $\sum_{w \in V^{(p)}} P(w \mid x, y_{<t}) \ge p$. Automatically shrinks to **1 word** when confident and expands to **35+ words** when uncertain!

**Task-Matching Cheat Rule:** Use **Greedy, Beam, or low $T$** for math, coding, and translation; combine **Temperature + Top-$p$** (tuned empirically on validation examples) for chat and creative writing.

---

# 6.5 Transfer Learning, Fine-Tuning & RAG (Enterprise Strategy)

Before Transformers, NLP couldn't copy computer vision's ImageNet transfer learning because **(1) Word2Vec embeddings were static** (`"bank"` had one fixed vector regardless of context) and **(2) RNNs were too sequential** to pre-train on the whole web. Parallel **Multi-Head Self-Attention** created the **"NLP ImageNet Moment"**: pre-train a **foundation model** once on billions of unlabeled tokens, then **fine-tune** cheaply on your task (updating just the new head, or gently tuning all layers with a tiny learning rate so general skills aren't wiped out).

*(How to verify fine-tuning worked? Combine **qualitative probing** [test domain prompts] with **quantitative held-out metrics**: accuracy, **precision**, **recall**, and a **confusion matrix**.)*

## When Knowledge Changes: Scratch vs. Fine-Tuning vs. RAG

A model's weights are a **frozen snapshot** of its training date—ask it about newly revised **RBI financial regulations**, and it guesses wrongly (**hallucinates**). **RAG** (Retrieval-Augmented Generation) fixes this *without retraining*: it fetches live policy documents from a database and pastes them into the prompt as grounding evidence!

| Strategy | How It Works | Cost | Handling Changing Facts (e.g., RBI Rules) | Best For |
| :--- | :--- | :--- | :--- | :--- |
| **Pre-Train from Scratch** | Train from random weights on huge corpora | Extreme (mega GPU clusters) | Needs costly full retraining every $6$–$12$ months | Tech giants only (OpenAI, Google, Meta) |
| **Fine-Tuning** | Adapt outer/task layers of a pre-trained backbone on labeled data | Low–Moderate (minutes–hours) | Must re-fine-tune if task shifts | Teaching a specific task, format, classification, NER, or tone |
| **RAG** | Keep LLM frozen; fetch live external docs into the prompt at runtime | Very Low (no retraining!) | Instantly update the doc database anytime | Banking/healthcare chatbots needing accurate, live facts |

> [!note] Enterprise Golden Rule
> Most real companies don't pre-train from scratch—they combine **Fine-Tuning** (for task format/style) with **RAG** (for live, verifiable facts)!

---

# 6.6 Lab Summary: Fine-Tuning DistilBERT for Sentiment

In `Module_6_EL_.ipynb`, we fine-tune **DistilBERT** (`distilbert-base-uncased`)—a compact $6$-layer **student** trained via **knowledge distillation** (mimicking a $12$-layer BERT **teacher's** soft probabilities) that keeps **$97\%$** of BERT's accuracy with **$40\%$ fewer parameters** and **$60\%$ faster speed**!

> [!warning] Three Different "Masks" in Week 6 — Don't Confuse Them!
> 1. **BERT MLM `[MASK]` (`6.1`):** Replaces $15\%$ of input words for fill-in-the-blank pre-training.
> 2. **Decoder Causal Mask (`6.2`):** Upper-triangular $-\infty$ inside attention blocking future tokens $j > i$.
> 3. **Padding `attention_mask` (`6.6`):** Binary `1/0` mask telling batches to ignore `[PAD]` filler slots.

**Key PyTorch & Hugging Face workflow (`4` dummy movie reviews, `batch_size=2`, `3` epochs = `6` steps):**
- **Tokenization:** `DistilBertTokenizerFast` (`padding=True`, `truncation=True`, `max_length=128`) creates synchronized `input_ids` + `attention_mask` wrapped in a `Dataset`.
- **Model swap:** `DistilBertForSequenceClassification.from_pretrained("distilbert-base-uncased", num_labels=2)` keeps the pre-trained encoder and attaches a fresh random `pre_classifier` + `classifier` head (triggering the expected "newly initialized weights" message!).
- **Safe training idioms:** Explicit PyTorch loop (transparent alternative to Hugging Face's high-level `Trainer`) using **`AdamW`** ($\eta = 5\times 10^{-5}$, decoupled weight decay $0.01$), **linear warmup** (`5` of `6` steps so noisy random-head gradients don't wreck the pre-trained encoder!), **gradient clipping** (`max_norm=1.0`), and automatic cross-entropy via `labels=labels`.
- **Executed Loss Diagnostic:** Epoch 1 avg **`0.7063`** (right near 50/50 random binary guess $\ln 2 \approx 0.693$) $\to$ Epoch 2 drops to **`0.6631`** $\to$ Epoch 3 rebounds to **`0.6817`** $\implies$ **stop at Epoch 2** to avoid overfitting/wasted steps!
- **Inference (`model.eval()` + `torch.no_grad()`):** `"The performance was surprisingly brilliant and engaging!"` predicts **Positive (`50.46%` confidence)**—right direction, modest confidence because the new head only saw $4$ samples ($6$ steps)!

---

# Quick Exam Cheat Sheet

## Plain-English Word List

| Term | Simple Meaning |
| :--- | :--- |
| **Encoder / Decoder / Enc-Dec** | Bidirectional reader (BERT) / left-to-right writer (GPT) / reader-to-writer translator (T5). |
| **MLM & NSP (BERT)** | Guess $15\%$ `[MASK]`ed words & judge `IsNext`/`NotNext` pairs—self-supervised pre-training. |
| **Chinchilla Law ($C \approx 6ND$)** | Don't starve giant models—scale training tokens $D$ proportionally with parameters $N$. |
| **Emergent Ability & ICL** | Skills jumping alive at scale (like learning from prompt examples with zero weight updates). |
| **SFT & RLHF (Alignment)** | Turning a raw text-completing base model into a helpful, safe assistant using human feedback. |
| **61% Rule & FlashAttention** | Slow HBM memory traffic eats $61\%$ of runtime; FlashAttention tiles inside fast SRAM + recomputes (exact $O(T)$ memory!). |
| **MoE / MLA / Hybrid Stacks** | Route tokens to active FFN experts / compress decode KV cache / mix attention with $O(T)$ SSMs. |
| **BPE / WordPiece / SentencePiece** | Frequency merges (GPT) / PMI likelihood + `##` (BERT) / raw Unicode `_` for unspaced scripts (T5). |
| **Greedy / Beam / Degeneration** | Top-1 myopic / top-$k$ paths / both fall into boring repetitive loops in open writing. |
| **Temperature / Top-$k$ / Top-$p$** | Rescale randomness / fixed top-$k$ pool / adaptive probability nucleus ($V^{(p)}$, modern default!). |
| **RAG vs. Fine-Tuning** | Fetch live external docs to stop hallucinations vs. update weights for task format/classification. |
| **DistilBERT (Distillation)** | Student trained on BERT teacher's soft probabilities: $97\%$ accuracy, $40\%$ smaller, $60\%$ faster. |

## How to Answer Typical Subjective Exam Questions

1. **"Compare Encoder-Only, Decoder-Only, and Encoder–Decoder Transformers with examples, and explain how BERT avoids cheating during pre-training."** — Contrast bidirectional self-attention (**BERT**: classification, NER, embeddings), causal masked self-attention (**GPT/Llama/Claude**: chat, code), and dual-stack + cross-attention (**T5/BART**: translation, abstractive summarization). Explain `"bank"` disambiguation; naive bidirectional next-word prediction leaks token $i+1$, so BERT uses **MLM** ($15\%$ `[MASK]`) + **NSP** (50/50 consecutive pairs).
2. **"Explain Neural Scaling Laws, the Chinchilla finding, Emergent Abilities, and why a base LLM needs Alignment."** — Loss falls as a smooth power law with $N, D, C$ ($C \approx 6ND$). **Chinchilla** proved $D$ must scale proportionally with $N$ for compute-optimal training. Define **Emergent Abilities** (e.g., ICL `"apple -> pomme"`) plus the discontinuous-metric debate. Raw base models only mimic web text, requiring **SFT + RLHF** to become safe assistants.
3. **"Why is standard attention slow on GPUs, and how do FlashAttention, MoE, and MLA fix different bottlenecks?"** — Cite $O(T^2)$ scaling and the **61% Rule** (HBM memory traffic, not math FLOPs, dominates runtime). **FlashAttention** computes *exact* attention via SRAM **tiling + recomputation** ($O(T)$ memory); **MoE** routes tokens to sparse FFN experts; **MLA** compresses the decode **KV cache** into compact latent vectors; **Sparse Attention (DSA/NSA)** & **Hybrid Stacks** cut $O(T^2)$.
4. **"Compare BPE, WordPiece, and SentencePiece, and contrast Greedy, Beam, Temperature, Top-$k$, and Top-$p$ decoding."** — Explain why subwords beat whole words (OOV) and characters (long $T$). Contrast BPE (raw frequency, GPT), WordPiece (PMI likelihood, `##`, BERT), and SentencePiece (raw Unicode `_`, reversible, Chinese/Japanese/Thai, T5). Explain why $|V|^L$ requires approximate decoding, why Greedy/Beam degenerate, and why **Top-$p$ (Nucleus)** dynamically adapts to sharp vs. flat confidence better than static Top-$k$.
5. **"A bank wants a chatbot answering live RBI policy questions—should it pre-train from scratch, fine-tune, or use RAG? Also explain the DistilBERT lab loss curve."** — Pre-training is tech-giant-only and freezes facts; fine-tuning teaches task structure/classification (like our DistilBERT sentiment head with `AdamW` + warmup); **RAG** retrieves live RBI docs at runtime cheaply without hallucinations! For the lab: Epoch 1 (`0.7063` $\approx \ln 2$) $\to$ Epoch 2 (`0.6631`) $\to$ Epoch 3 (`0.6817`) shows stopping at **Epoch 2** prevents overfitting.
