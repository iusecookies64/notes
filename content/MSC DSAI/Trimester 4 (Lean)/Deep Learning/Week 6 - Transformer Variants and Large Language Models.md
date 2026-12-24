> [!info] Lean Exam Briefing
> **The Big Picture:** Modern NLP splits the classic 2017 Transformer into specialists—bidirectional encoders for reading, causal decoder-only LLMs for generating, and hybrids for translating—then makes them fast, fluent, and practical through hardware-aware attention, subword tokenization, smart decoding, transfer learning, and RAG.
> **Read Time:** ~7 min | **Full Deep-Dive:** [Open Original Note](<../../Trimester 4/Deep Learning/Week 6 - Transformer Variants and Large Language Models.md>)

# The Big Picture: What This Week Is Really About

Imagine you just built the classic 2017 Transformer—two towering stacks (an encoder to read input text, a decoder to write output text) that finally freed NLP from slow, word-by-word Recurrent Neural Networks. That invention worked brilliantly for translation, so naturally engineers asked the next obvious question: *do we always need both halves?* If you only want to classify sentiment, carrying a generation stack around is dead weight. If you want a chatbot that writes code and essays from scratch, you don't need a separate reading stack either.

So Week 6 tells one clean, connected story of specialization and scale. First, we split the Transformer into three design families and look closely at **BERT** (the superstar reader) and **decoder-only LLMs** (the superstar writers driven by next-token prediction and scaling laws). Once models grow huge, two painful walls hit us immediately: GPUs choke moving giant attention matrices in memory, and naive word splitting explodes sequence length—giving us **FlashAttention**, sparse/latent/MoE tricks, and **subword tokenization**. From there, we ask how an LLM turns raw probability lists into natural prose (**decoding strategies**), how real organizations avoid spending millions retraining from scratch (**transfer learning, fine-tuning, and RAG**), and finally what Phase 2 fine-tuning looks like in code using a compact **DistilBERT** sentiment lab.

---

# 6.1 Splitting the Classic Transformer: Variants & BERT

Before Transformers (*Attention Is All You Need*, 2017), RNNs, LSTMs, and GRUs marched through text one **token** at a time. Because step $h_t$ waited on $h_{t-1}$, GPUs couldn't parallelize training and long-range gradients faded. The Transformer replaced recurrence with three ingredients paired with a **position-wise feed-forward network (FFN)** (a small two-layer MLP applied independently to every token):

- **Self-Attention:** Lets every token look at every other token in parallel.
- **Cross-Attention:** Lets the decoder consult the encoder's finished summary of the source text.
- **Positional Encoding:** Stamps word order into token **embeddings**, since pure attention treats text like an unordered set.

Recombining those exact same self-attention and FFN Lego bricks gives three specialized architectures, each matching a different direction of information flow.

## The Three Transformer Design Families

Think of reading comprehension versus writing a story. Reading works best when you can peek forward and backward across the whole sentence. Writing works best when you stay strictly left-to-right so you don't cheat off future words that don't exist yet.

| Variant | Attention Flow | Can Generate Freely? | Best-Fit Tasks | Flagship Models |
| :--- | :--- | :--- | :--- | :--- |
| **Encoder-Only** | Unmasked bidirectional self-attention | No (comprehension) | Classification, sentiment, NER, dense embeddings, semantic search | BERT, DistilBERT |
| **Decoder-Only** | Causally masked (left-to-right) self-attention | Yes (next-token loop) | Chat, open-ended writing, code synthesis, general LLMs | GPT family, Llama, Claude |
| **Encoder-Decoder** | Bidirectional encoder + causal decoder + cross-attention | Yes (conditioned on source) | Translation, abstractive summarization, reference-based QA | T5, BART |

In practice, pick a variant using three rules: **match attention flow to the task**, remember they **share the same building blocks** (so engineering patterns carry over), and **respect latency and memory**—throwing a massive decoder-only LLM at narrow sentiment tagging or short translation wastes compute when a compact encoder or hybrid will do.

## BERT: Teaching a Reader to Think Both Ways

Why does bidirectional context matter so much? Take the classic polysemous word `"bank"` in *"I walked down to the bank to..."* A strictly left-to-right model stuck at `"bank"` hasn't seen `"river"` or `"deposit"` yet, so it has to guess blind. **BERT** (Devlin et al., 2019) passes the whole sentence through unmasked self-attention simultaneously, so `"bank"` pulls clues from both sides and locks onto the right meaning immediately.

That creates a clever training puzzle. If you let a bidirectional encoder predict the next word normally, multi-layer attention leaks the answer straight from position $i + 1$ into position $i$—it just copies instead of learning language! BERT solves this with two self-supervised pre-training games:

- **Masked Language Modeling (MLM):** Before the text enters BERT, hide $15\%$ of tokens (usually swapped with a `[MASK]` placeholder) and ask the encoder to fill in the blanks using the remaining $85\%$ unmasked context. Given `"The [MASK] barked loudly at the mailman"`, BERT reads both sides to predict `"dog"`—absorbing syntax, word pairings (collocations like *"heavy rain"*), and meaning without peeking.
- **Next Sentence Prediction (NSP):** MLM alone focuses on words, not document flow needed for QA or textual inference. So BERT also receives sentence pairs $(A, B)$—$50\%$ genuinely consecutive (`IsNext`) and $50\%$ random (`NotNext`)—and predicts whether $B$ actually follows $A$.

Together, they power BERT's **two-phase workflow**: spend big compute once to **pre-train** the encoder on unlabeled corpora (**BooksCorpus** and **English Wikipedia**, over $3.3\text{ billion}$ words), then cheaply **fine-tune** it on small labeled datasets by snapping on a lightweight task-specific output head.

> [!warning] Don't Mix Up "Masking"!
> BERT's `[MASK]` **hides $15\%$ of input words** before the encoder runs so it can practice fill-in-the-blank learning. A decoder's **causal attention mask** keeps all input words intact and instead blocks attention scores to future positions inside self-attention. (We'll meet a *third* mask—padding `attention_mask`—in Section 6.6!)

---

# 6.2 Decoder-Only Models & Large Language Models

Once you want open-ended generation instead of pure comprehension, the story shifts sharply. As models grew from millions to billions of parameters, juggling two separate stacks glued by cross-attention added engineering friction without better scaling returns. Frontier LLMs—**GPT**, **Llama**, and **Claude**—consolidated on one uniform column of identical decoder blocks for three reasons: **architectural simplicity** (easier to shard across GPUs), **unified compute focus** (every parameter chases one objective), and **smooth, predictable scalability**.

## The Autoregressive Loop & Causal Masking

A decoder-only LLM reframes *every* task—translation, QA, coding—as text completion starting from a prompt. At inference time, it runs a simple repeating cycle until emitting an **end-of-sequence (EOS) token** or hitting a length cap:

```mermaid
flowchart LR
    A["Input Prompt + Tokens"] --> B["N Causal Decoder Blocks"]
    B --> C["Project to Logits & Softmax"]
    C --> D["Sample Next Token"]
    D -->|Append until EOS| A
```

Notice the asymmetry between inference and training. Inference generates **one token at a time** because the future hasn't been written yet. Training already has the whole sentence of length $T$, so GPUs want to process every position in parallel. To stop position $i$ from cheating by reading token $j > i$, the **causal mask** $M$ adds $0$ for allowed positions ($j \le i$) and $-\infty$ for future positions ($j > i$) right before softmax. Because $\exp(-\infty) = 0$, every future token gets an exact attention weight of zero—keeping parallel training strictly left-to-right.

Inside a GPT-style model, raw text follows a crisp 5-step path: tokenize into IDs → sum token embeddings with positional encodings → pass through $N$ identical causal decoder blocks → project the last hidden state to vocabulary **logits** (unbounded raw scores) → apply softmax and sample the next token. *(Watch the notation shift: here $N$ is layer count; in scaling laws below, $N$ is total trainable parameters.)*

## Next-Token Prediction, Scaling Laws & Chinchilla

If you ask a base model like **Llama 3** to finish `"the cat sat on the"`, it projects its final hidden state across the entire vocabulary so `"mat"` rises above `"rug"` or `"roof"`, while nonsense sinks near zero. Doing that across trillions of tokens of books, web text, and code forces the network to absorb grammar, facts, and multi-step reasoning purely to drive down cross-entropy loss.

Because frontier runs cost fortunes, labs rely on empirical **Neural Scaling Laws**: as parameters $N$, training tokens $D$, or compute $C$ grow, test loss falls smoothly as a **power law** (a straight downward line on a log-log plot). Under the standard Transformer training compute approximation:

$$
C \approx 6ND
$$

In plain English, this just estimates total training compute in FLOPs by multiplying parameter count ($N$) by training tokens ($D$) times $6$—roughly $2$ FLOPs per parameter per token on the forward pass plus $4$ on the backward pass. DeepMind's **Chinchilla** study showed the big catch: cranking up $N$ without enough tokens leaves giant models *undertrained*. For a fixed compute budget $C$, **compute-optimal** training scales data $D$ directly in proportion to model size $N$—smaller, well-fed models beat oversized, data-starved ones and cost less to serve too.

## Emergent Abilities & Going Beyond Raw Scale

While cross-entropy loss drops smoothly, some downstream benchmarks jump abruptly once scale crosses a threshold—called **emergent abilities**. Classic examples include multi-step arithmetic/calculus and **In-Context Learning (ICL)**, where a model picks up a brand-new task purely from prompt examples (`"apple -> pomme"`, `"house -> maison"`, `"book ->"` produces `"livre"`) with zero weight updates.

> [!warning] The Emergence Debate
> Are emergent abilities real phase shifts, or artifacts of harsh **all-or-nothing metrics**? Under strict exact-match accuracy, getting $4$ of $5$ digits right still scores $0$—hiding smooth underlying progress until the final digit clicks. Continuous or partial-credit metrics often reveal gradual improvement instead.

Modern LLM labs also know raw parameter count isn't the whole story. They push along three extra axes: **data quality over raw quantity** (curated signal beats noisy web scrapes), **post-training alignment** (a raw base model just imitates internet text, so **Supervised Fine-Tuning (SFT)** on prompt–response pairs plus **RLHF** using human preference rankings turns it into a helpful assistant), and **inference efficiency** (optimizing serving cost and **latency**—wall-clock time from prompt to output).

---

# 6.3 Breaking the Bottlenecks: Efficiency & Tokenization

Once you scale decoder-only LLMs to long contexts and massive traffic, two stubborn bottlenecks crash the party: **memory traffic inside self-attention** and **bloated token sequences**.

## The $O(T^2)$ Wall & the 61% Rule

Standard self-attention builds a dense $T \times T$ matrix over sequence length $T$, so both compute and memory grow as $O(T^2)$. Multiply your context window by $10\times$ (from $1{,}000$ to $10{,}000$ tokens), and the matrix balloons by $100\times$ (from $10^6$ to $10^8$ entries). Worse, profiling reveals attention isn't limited by math speed (**compute-bound**)—it's starved by data movement (**memory-bandwidth / I/O-bound**). That's the **61% Rule**: dense matrix multiplications account for **$99\%$ of FLOPs**, yet shuffling tensors back and forth to slow GPU memory eats **$61\%$ of total runtime**.

Modern GPUs have two memory tiers: huge, slower off-chip **High Bandwidth Memory (HBM)** and tiny, blazing-fast on-chip **SRAM**. Standard attention keeps bouncing the giant $T \times T$ matrix between SRAM and HBM. **FlashAttention** (2022) refuses to materialize it in HBM at all, using **tiling** (computing attention block-by-block inside fast SRAM) and **recomputation** (saving only tiny normalization scalars for backpropagation and recomputing tiles on the fly). That trades cheap spare arithmetic for huge HBM savings—delivering **exact** attention with $O(T)$ memory and real wall-clock speedups.

FlashAttention keeps every token pair; four other **hardware–software co-design** tricks reshape the architecture itself:

| Technique | Bottleneck Targeted | Core Idea | Exact or Structural? |
| :--- | :--- | :--- | :--- |
| **FlashAttention** | HBM I/O bandwidth ($61\%$ rule) | SRAM tiling + backward recomputation | Exact (I/O optimization) |
| **Sparse Attention (DSA / NSA)** | $O(T^2)$ pair count | Top-$k$ dynamic tokens (**DSA**) or fixed hierarchical local windows (**NSA**) | Sparse approximation |
| **Mixture of Experts (MoE)** | FFN compute vs. capacity | Learned **router** activates only top experts per token (conditional computation) | Structural FFN change |
| **Latent KV Compression (MLA)** | Decode KV-cache memory | Projects cached $K, V$ into compact low-rank latent vectors per token | Low-rank KV compression |
| **Hybrid Stacks** | Long-context scaling | Interleaves attention with linear-time $O(T)$ layers like **SSMs** | Mixed-layer backbone |

*(Quick inference reminder for MLA: serving has a parallel **prefill** phase reading the prompt and a sequential **decode** phase generating one token at a time—where caching past Keys and Values in HBM, the **KV cache**, balloons with $T$ and throttles speed.)*

## Tokenization: Shrinking Sequences Without Losing Words

Because attention and KV-cache costs scale directly with $T$, how you slice raw text into token IDs (your **vocabulary** of size $|V|$) matters enormously. Whole-word splitting blows up $|V|$ and breaks on unseen jargon or typos (**Out-Of-Vocabulary / OOV** failures). Character-level splitting eliminates OOVs, but stretches $T$ dramatically and makes early layers assemble meaning from single letters. **Subword tokenization** hits the sweet spot: keep common words whole, break rare ones into reusable morphemes.

| Algorithm | How It Builds Merges | Whitespace & Markers | Key Strength | Used In |
| :--- | :--- | :--- | :--- | :--- |
| **BPE** | Bottom-up: merges **most frequent** adjacent pair | Pre-tokenizes on whitespace | Simple, fast; clean roots (`"unhappiness"` → `["un", "happi", "ness"]`) | GPT family |
| **WordPiece** | Bottom-up: **PMI-style** score maximizing corpus likelihood | Pre-tokenizes; marks continuations with `##` (`"playing"` → `["play", "##ing"]`) | Favors cohesive morphemes over sheer repetition | BERT, DistilBERT |
| **SentencePiece** | Internal **BPE** or top-down **Unigram** pruning | Raw Unicode stream; encodes spaces as `_` | Fully reversible; handles non-spaced scripts (Chinese, Japanese, Thai) | T5, mBERT |

And keep the **core vocabulary trade-off** handy for exams: a **larger $|V|$** packs more characters per token (shrinking $T$ and $O(T^2)$ attention cost), *but* swells both the input embedding table and final output projection matrix in GPU memory.

---

# 6.4 Decoding Strategies: Turning Probabilities into Words

*(Heads up on notation: in this section, $L$ is output length and $T$ is **Temperature**, not sequence length! Also note $k$ gets reused across DSA, Beam Search, and Top-$k$.)*

A Transformer doesn't hand you a finished sentence—it hands you a probability distribution over $|V|$ tokens at every step. Finding the single mathematically best sequence of length $L$ requires searching $|V|^L$ paths (like $50{,}000^{20}$!), which is utterly intractable. So we rely on approximate **deterministic** or **stochastic** decoding rules.

- **Deterministic (pick the highest-scoring paths):** **Greedy Search** grabs the top token at each step—fast, yet *myopic*. In the note's mini-example, picking `"A"` ($0.5$) locks you into a best continuation of $0.4$ (joint score $0.20$), missing `"B"` ($0.4$) followed by $0.9$ (joint score $0.36$). **Beam Search** keeps the top $k$ partial hypotheses alive at once, finding that $0.36$ winner and improving global coherence. Still, both likelihood-maximizers suffer from **text degeneration** (Holtzman et al.): bland phrasing and repetitive loops (*"I don't know. I don't know..."*) in open-ended text.
- **Stochastic (add controlled randomness):** **Temperature Scaling** rescales raw logits $z_i$ by $T > 0$ before softmax:

$$
P_T(w_i) = \frac{\exp(z_i / T)}{\sum_{j=1}^{|V|} \exp(z_j / T)}
$$

In plain English, dividing logits by $T$ is a **confidence dial**. Low $T < 1$ widens gaps between logits, sharpening probabilities toward safe picks (as $T \to 0^+$, it collapses to Greedy Search). High $T > 1$ flattens gaps, boosting variety (as $T \to \infty$, probabilities go uniform)—but flattening lifts thousands of goofy **long-tail** words. To trim that tail, **Top-$k$ Filtering** samples only from the top $k$ tokens and renormalizes, though a fixed $k$ is rigid (too sloppy when the model is sure about `"Paris"`, too restrictive when dozens of nouns fit). **Nucleus Sampling (Top-$p$)** fixes that by taking the smallest top-ranked set $V^{(p)}$ whose cumulative probability hits $p$ (often $0.90$): it shrinks to $1$ token when confident and widens automatically when uncertain.

| Strategy | Type | Mechanism | Best-Fit Tasks & Watch-Out |
| :--- | :--- | :--- | :--- |
| **Greedy Search** | Deterministic | Single argmax token each step | Fast factual lookups, coding baselines; myopic & repetitive |
| **Beam Search** | Deterministic | Tracks top-$k$ cumulative hypotheses | Math, reasoning, translation; higher cost, still risks loops |
| **Temperature ($T$)** | Stochastic dial | Divides logits by $T$ pre-softmax | Pair with Top-$k$/Top-$p$; high $T$ alone admits long-tail noise |
| **Top-$k$** | Stochastic filter | Fixed top-$k$ pool, renormalized | Controlled creativity; static $k$ ignores model confidence |
| **Nucleus (Top-$p$)** | Stochastic filter | Dynamic prefix summing to $\ge p$ | Dialogue, stories, chat (modern default); tune $p$ with $T$ |

Rule of thumb: **precision tasks** (math, logic, code) want Greedy, Beam, or low $T < 1$; **open-ended writing** wants Temperature paired with Top-$k$ or Top-$p$, tuned empirically on real validation outputs.

---

# 6.5 Transfer Learning & Enterprise Strategy

Before Transformers, NLP never had computer vision's "ImageNet moment" (pre-train once, adapt anywhere) because of two roadblocks: **static embeddings** like **Word2Vec** gave `"bank"` one frozen vector regardless of sentence meaning, and **sequential RNNs** couldn't parallelize web-scale pre-training.

## Multi-Head Self-Attention: The Engine of Transfer

Transformers broke both roadblocks with a clean four-stage layer: split text into subword tokens → sum embeddings with positional encodings → project into **Query ($Q$)**, **Key ($K$)**, and **Value ($V$)** matrices for parallel multi-head attention → apply residual **Add & Norm** plus the FFN. The core calculation is **Scaled Dot-Product Attention**:

$$
\text{Attention}(Q, K, V) = \text{softmax}\!\left(\frac{Q K^\top}{\sqrt{d_k}}\right) V
$$

In plain English, $QK^\top$ scores how strongly each token matches every other token, dividing by $\sqrt{d_k}$ keeps huge scores from flattening softmax gradients, and the resulting weights take a custom blend of the Value vectors $V$. Running multiple heads in parallel lets one layer track syntax, coreference, and semantics at once—turning static words into **dynamic contextual embeddings**.

That unlocked the **"NLP ImageNet Moment"**: pre-train a foundation model (**BERT**, **GPT**, **T5**) once on billions of unlabeled tokens, then fine-tune cheaply on labeled data—either updating just the new task head or nudging all weights with a tiny learning rate. You check whether transfer worked in two complementary ways: **direct probing** (qualitative test prompts for domain accuracy) and **held-out test metrics** (quantitative accuracy, precision, recall, and a confusion matrix).

## Pre-Training vs. Fine-Tuning vs. RAG

Here's the catch every enterprise hits on day one: a model's weights are a **static snapshot** frozen on its training cutoff. Ask it about newly revised **RBI financial regulations**, and a pure parametric model guesses or **hallucinates**. **Retrieval-Augmented Generation (RAG)** fixes that at runtime by pulling current documents from an external store and pasting them straight into the prompt—far cheaper than full retraining every $6$–$12$ months.

| Strategy | Core Mechanism | Cost | Evolving Facts (e.g., New Regulations) | Who Uses It |
| :--- | :--- | :--- | :--- | :--- |
| **Pre-Training from Scratch** | Train from random weights on huge corpora | Extremely high | Full retrain every $6$–$12$ months | Mostly tech giants (Google, Meta, OpenAI, Microsoft) |
| **Fine-Tuning** | Adapt pre-trained backbone on labeled data | Low–moderate | Re-fine-tune if task distribution shifts | Teams tailoring format, tone, classification, or NER |
| **RAG** | Keep weights fixed; inject retrieved live docs | Very low | Just update the external document index | Most enterprises needing current, factual answers (banking, healthcare) |

The industry default is **both, not either/or**: use **fine-tuning** to teach style, format, and task behavior, and **RAG** to supply fresh, verifiable facts.

---

# 6.6 Lab Briefing: Fine-Tuning DistilBERT for Sentiment

To turn Phase 2 transfer learning from theory into practice, `Module_6_EL_.ipynb` fine-tunes **DistilBERT** (Sanh et al., 2019) for binary movie-review sentiment. Full BERT-Base is heavy, so DistilBERT uses **knowledge distillation**—training a compact $6$-layer *student* to mimic the soft probability outputs of a $12$-layer BERT-Base *teacher* (instead of pruning or quantization). The payoff: **$97\%$ of BERT's performance**, **$40\%$ fewer parameters**, and **$60\%$ faster execution**.

While the notebook imports Hugging Face's high-level `Trainer` API, it deliberately writes an explicit **native PyTorch loop** so every forward pass, loss, clip, and scheduler step stays visible. Here is the conceptual workflow and what happened when it ran:

1. **Setup & Tokenization Contract:** Set `torch.manual_seed(42)` and auto-select CUDA/CPU (`cpu` in the run). Wrap $4$ tiny labeled reviews (`1` positive, `0` negative) using `DistilBertTokenizerFast` (`distilbert-base-uncased`, lowercase WordPiece) with `padding=True`, `truncation=True`, and `max_length=128` inside `TextClassificationDataset`. This produces synchronized `input_ids` and a binary `attention_mask` (`1` real token, `0` `[PAD]`).
2. **Swapping the Task Head:** Loading `DistilBertForSequenceClassification(..., num_labels=2)` keeps the pre-trained $6$-layer encoder and randomly initializes the `pre_classifier` and `classifier` layers—triggering an *expected* warning reminding you to train the new head. A `compute_metrics` helper handles accuracy (and hooks precision/recall/confusion matrix for real test sets).
3. **Training Idioms:** Use `DataLoader` (`batch_size=2`, shuffled), **`AdamW`** ($\eta = 5 \times 10^{-5}$, weight decay $0.01$) so small updates preserve pre-trained knowledge, **linear warmup** (`5` warmup steps of `6` total steps across $3$ epochs) so noisy initial head gradients don't wreck encoder weights, built-in **cross-entropy loss** triggered by passing `labels`, and **gradient clipping** (`max_norm=1.0`).
4. **Executed Loss & Inference Check:** Average epoch loss starts near the random binary cross-entropy baseline ($\ln 2 \approx 0.693$) at **`0.7063`** (Epoch 1), drops to **`0.6631`** (Epoch 2), and rebounds to **`0.6817`** (Epoch 3)—meaning **stopping at Epoch 2** avoids wasting compute or degrading weights. In `predict_sentiment` (`model.eval()` + `torch.no_grad()` + softmax + argmax), the unseen sentence *"The performance was surprisingly brilliant and engaging!"* is predicted **Positive** with **`50.46%` confidence**—a slim margin strictly because a freshly initialized head only got $6$ gradient steps on $4$ dummy sentences.

> [!warning] All Three "Masks" of Week 6 in One Place
> 1. **MLM `[MASK]` token (6.1):** Replaces $15\%$ of input tokens so BERT learns bidirectional cloze prediction.
> 2. **Causal attention mask (6.2):** Upper-triangular $-\infty$ matrix inside decoder self-attention blocking future tokens ($j > i$).
> 3. **Padding `attention_mask` (6.6):** Binary $1/0$ mask telling self-attention to ignore artificial `[PAD]` tokens in batched inputs.

**Key lab takeaways:** distillation delivers near-BERT accuracy at a fraction of the cost; encoders expect matched `input_ids` + `attention_mask` tensors; `from_pretrained(..., num_labels=...)` makes task swapping effortless; and real deployment needs held-out test sets with precision, recall, and confusion matrices—never a single-sentence spot check. *(Up next in Week 7: extending this exact Transformer backbone to 2D image patches in **Vision Transformers**!)*

---

# Exam Cheat Sheet: Key Points to Write

## Key Terms & Plain-English Meanings

| Term | Plain-English Meaning |
| :--- | :--- |
| **Autoregressive Generation** | Predicting one token at a time, appending it to the prompt, and repeating until EOS. |
| **MLM / NSP** | BERT's pre-training tasks: fill in $15\%$ masked tokens / classify `IsNext` vs. `NotNext` pairs. |
| **Causal Mask** | Upper-triangular $-\infty$ mask in decoder self-attention that forces future weights to $0$. |
| **Chinchilla Optimal** | With $C \approx 6ND$, scale tokens $D$ proportionally to parameters $N$ instead of starving big models. |
| **In-Context Learning (ICL)** | Doing a new task from prompt examples alone, with zero gradient updates. |
| **SFT / RLHF** | Post-training alignment steps turning a raw base model into a helpful, safe assistant. |
| **61% Rule / FlashAttention** | $99\%$ of FLOPs are matmuls, yet $61\%$ of runtime is HBM memory traffic; FlashAttention tiles in SRAM + recomputes to hit $O(T)$ memory exactly. |
| **MoE / MLA / SSM Hybrid** | Conditional FFN routing (MoE), low-rank KV-cache compression (MLA), mixing attention with linear-time layers (SSMs). |
| **BPE / WordPiece / SentencePiece** | Subword tokenizers merging by frequency (BPE), PMI likelihood with `##` (WordPiece), or raw Unicode `_` spaces (SentencePiece). |
| **Nucleus (Top-$p$)** | Dynamic sampling pool of top tokens whose cumulative probability hits $p$ (modern default). |
| **RAG** | Injecting fresh retrieved documents into the prompt at runtime instead of retraining weights. |
| **Knowledge Distillation** | Training a smaller student (DistilBERT) to match a teacher's (BERT-Base) soft probabilities. |

## If Asked in the Exam

1. **Compare Encoder-Only, Decoder-Only, and Encoder-Decoder Transformers:** Anchor on attention flow (bidirectional vs. causal vs. both + cross-attention), generation ability, flagship examples (BERT / GPT-Llama-Claude / T5-BART), and task-to-hardware selection criteria.
2. **Explain how BERT achieves bidirectional understanding without cheating:** Contrast unidirectional `"bank"` ambiguity with unmasked self-attention; explain why naive bidirectional next-token prediction leaks targets; detail MLM ($15\%$/$85\%$), NSP ($50/50$), and the two-phase pre-train → fine-tune workflow.
3. **Discuss LLM scaling, Chinchilla, and emergent abilities:** Write $C \approx 6ND$ and unpack $2+4$ FLOPs; state Chinchilla's $N \propto D$ insight; give ICL/arithmetic as emergence examples **and** mention the discontinuous exact-match metric debate; note data quality, SFT/RLHF, and latency.
4. **How do modern Transformers overcome long-context and tokenization bottlenecks?** Cite $O(T^2)$ and the 61% Rule (HBM vs. SRAM), walk through FlashAttention tiling + recomputation, compare DSA/NSA, MoE, MLA, and hybrid SSMs, and contrast BPE vs. WordPiece vs. SentencePiece plus the $|V|$ vs. $T$ memory trade-off.
5. **Contrast Pre-Training, Fine-Tuning, and RAG (or walk through DistilBERT fine-tuning):** Emphasize static weights/hallucination on evolving policies (e.g., RBI regulations), cost/update cycles, and the hybrid rule of thumb; for the lab, highlight distillation ratios ($97\% / 40\% / 60\%$), `input_ids` + padding `attention_mask`, `AdamW` + warmup + clipping, and diagnosing Epoch 2 stopping (`0.7063 → 0.6631 → 0.6817`).

## Common Traps to Avoid

- **Conflating the three "masks":** Always specify whether you mean BERT's input `[MASK]`, the decoder's causal $-\infty$ mask, or the batching padding `1/0` `attention_mask`.
- **Mixing up overloaded symbols:** $N$ means decoder layers in architecture flow *and* parameters in scaling laws; $T$ means sequence length in 6.2–6.3 *and* Temperature in 6.4; $k$ is reused in DSA, Beam Search, and Top-$k$.
- **Treating FlashAttention as an approximation:** It produces **exact** attention (unlike Sparse Attention); it speeds things up by cutting HBM memory traffic, not dropping token pairs.
- **Assuming `Top-k` adapts or big models always win:** Fixed $k$ fails on sharp vs. flat distributions (that's why Top-$p$ exists), and big data-starved models lose to Chinchilla-balanced smaller ones.
