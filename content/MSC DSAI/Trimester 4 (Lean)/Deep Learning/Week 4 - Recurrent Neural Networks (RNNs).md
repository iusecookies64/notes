> [!info] Lean Exam Briefing
> **The Big Picture:** Static networks treat every input as an isolated snapshot, so they fall apart whenever order matters. This week builds sequential deep learning step by step—from vanilla RNN memory loops and exploding/vanishing gradients, to gated memory highways (LSTM, GRU), bidirectional context, dynamic attention over sequences, and a hands-on PyTorch Shakespeare generator.
> **Read Time:** ~7 min | **Full Deep-Dive:** [Open Original Note](<../../Trimester 4/Deep Learning/Week 4 - Recurrent Neural Networks (RNNs).md>)

# The Big Picture: What This Week Is Really About

Weeks 2 and 3 taught you how Convolutional Neural Networks exploit 2D grids of pixels. But text, speech, sensor telemetry, video frames, and financial time series are not frozen grids—they are **ordered, variable-length sequences** where what comes next depends entirely on what came before. Scramble the words of a sentence, the frames of a video, or the readings of a power grid, and the meaning evaporates.

This week follows a crisp problem-and-rescue story arc. Every time we solve one headache, a brand-new one pops up and forces the next architectural leap. Standard feedforward networks (MLPs) cannot handle variable lengths or remember the past, so we invent **RNNs** (`4.1`). Unrolling RNNs through time makes them trainable via **BPTT**, but long chains of matrix multiplications make gradients explode or vanish—forcing stabilization tricks like clipping and truncation, and eventually the **LSTM** memory highway (`4.2`). LSTMs are heavy, unidirectional, and choke when compressing long sentences into a single vector, so researchers introduce leaner **GRUs**, **Bidirectional** passes, **Seq2Seq Encoder–Decoders**, and **Bahdanau Attention** (`4.3`). Finally, we wire these models into real-world production setups (`4.4`) and build a character-level Shakespeare **LSTM** in PyTorch (`4.5`).

```mermaid
flowchart LR
    A["MLP (Static, no memory)"] --> B["RNN (Feedback loop + memory)"]
    B --> C["LSTM / GRU (Gated additive memory)"]
    C --> D["Attention + Seq2Seq (Dynamic focus)"]
    D --> E["Transformers (Week 5: Parallel self-attention)"]
```

---

# 4.1 Sequence Modelling and the Birth of RNNs

## Why Static MLPs Break on Sequences

In sequence modelling, we feed an ordered stream of discrete **tokens** (words, subwords, characters, or measurements)—usually converted into dense learned vectors called **embeddings**—so the prediction at step $t$ reflects history. Domains like language (polysemous words like *"bank"*), speech (acoustic frames forming **phonemes**), time-series (weather, sensors, hourly power-grid loads, financial trajectories), and video all break if you permute order.

Try flattening a sequence into a standard MLP and you immediately hit **three structural walls**:
1. **Fixed input size:** Real sequences vary from $4$ tokens to $100+$. **Padding** wastes compute on filler tokens; **cropping** throws away real signal.
2. **Zero memory:** Activations wipe clean on every forward pass, so step $t$ has no idea what happened at step $t-1$.
3. **No temporal parameter sharing:** Every input slot gets its own separate weights. Parameter counts balloon with maximum sequence length, and a pattern learned at position $1$ does not carry over to position $5$.

## The Recurrent Breakthrough and the Hidden State

A **Recurrent Neural Network (RNN)** knocks down all three walls with one simple idea: a **feedback loop**. At step $t$, the cell takes *both* the current input $x_t$ *and* its own previous **hidden state** $h_{t-1}$—a fixed-size internal memory vector summarizing everything seen so far ($x_1, \dots, x_t$).

$$
h_t = f(W h_{t-1} + U x_t)
$$

In plain English, this just says: *blend a transformed version of yesterday's memory ($W h_{t-1}$) with today's new evidence ($U x_t$), then squash it through a nonlinearity $f$ (usually $\tanh$ in $(-1, 1)$ or $\text{ReLU}$) so stacked steps don't collapse into one boring linear map.* Whenever the network needs to emit a prediction $y_t$, a third matrix $V$ (**state-to-output**) projects $h_t$ into output space.

Read the tokens *"deposited"*, *"cash"*, *"bank"* through that loop, and $h_1 \to h_2 \to h_3$ carries financial context forward so *"bank"* lands differently than after *"muddy"*, *"river"*.

## Unrolling Through Time and Weight Sharing

To understand or train that loop, we mentally **unroll it through time**: stretching it horizontally into $T$ side-by-side copies of the cell so it becomes an acyclic computational graph that standard backpropagation can traverse. That creates an important distinction: **temporal depth** (a single layer unrolled over $T = 100$ tokens acts like a $100$-step-deep graph in time) versus **vertical depth** (stacking multiple recurrent layers on top of each other).

Crucially, unrolling over $T = 4$ words or $T = 10$ words (or $T = 2{,}000$) adds **zero extra parameters**. Just as CNNs share spatial weights across pixels (Week 2), RNNs use **temporal weight sharing**—reusing the exact same three matrices $U$ (input-to-hidden), $W$ (hidden-to-hidden), and $V$ (state-to-output) at every single step. That gives you constant parameter count and **temporal generalization** (a pattern learned anywhere works everywhere).

| Paradigm | Mapping | How It Works | Typical Use Cases |
| :--- | :--- | :--- | :--- |
| **Seq2Vec** | Many-to-One | Reads the whole sequence; only the final hidden state makes one prediction. | Sentiment, topic, review classification. |
| **Vec2Seq** | One-to-Many | Starts from one static vector (e.g., CNN image embedding) and unrolls an output sequence. | Image captioning, conditional generation. |
| **Seq2Seq** | Many-to-Many | Maps an input of length $T_x$ to an output of potentially different length $T_y$. | Machine translation, summarization, text generation. |

> [!note] Watch Out: Overloaded Term — "State"
> In a **vanilla RNN**, $h_t$ is the only internal memory vector. In an **LSTM**, memory splits into working state $h_t$ and long-term cell state $C_t$. Later in **Reinforcement Learning (Week 11)**, "state" means the observable external environment—not neural activations at all.

---

# 4.2 Training RNNs and the LSTM Memory Highway

Once you unroll an RNN, you train it with **Backpropagation Through Time (BPTT)**: run the multivariable chain rule backward from step $T$ down to step $1$. Because the same matrix $W$ participates at every step, its total gradient simply sums the gradient contributions from every time step $t = 1, \dots, T$.

The catch? To compute those backward derivatives, full BPTT has to cache *every* intermediate hidden state $h_1, \dots, h_T$ during the forward pass, which costs **$O(T)$ memory**—painful on long sequences.

## The Bigger Headache: Vanishing and Exploding Gradients

Think of repeated scalar multiplication: $2.0^{50} \approx 1.13 \times 10^{15}$ blows up, while $0.5^{50} \approx 8.9 \times 10^{-16}$ evaporates to zero. In BPTT, the error signal flowing back from step $T$ to step $1$ gets multiplied by a chain of $T - 1$ **Jacobian matrices**, each scaling directly with $W$ and the activation derivative $f'$ (and $\tanh'(z) \le 1$, shrinking toward $0$ when saturated).

So the **spectral radius** $\rho(W)$—the largest absolute eigenvalue of $W$, measuring its maximum directional stretching factor—decides whether training survives:

| Spectral Radius | What Happens Backward | Training Impact |
| :--- | :--- | :--- |
| $\rho(W) > 1$ | **Exploding gradients** (exponential blow-up) | Wild updates and numerical overflow (`NaN`). |
| $\rho(W) < 1$ | **Vanishing gradients** (exponential decay to zero) | Early tokens never get learning signals; model can't learn long-range links. |
| $\rho(W) \approx 1$ | **Stable zone** (bounded gradient norms) | Clean propagation, but hard to keep balanced in a vanilla RNN. |

In practice, vanilla RNNs suffer from **short-term amnesia**: backward gradients fizzle out so fast that they stop being effective beyond roughly **$10$ time steps**.

## Two Quick Band-Aids: Clipping and Truncation

Before reinventing the cell, two training-time fixes help stabilize BPTT:

- **Gradient Clipping:** If the gradient vector's $L_2$ norm $\|g\|$ exceeds a threshold $\tau$ (typically $1 \le \tau \le 5$), rescale it down to length $\tau$:
  $$
  g \leftarrow \frac{\tau}{\|g\|} g \quad \text{whenever } \|g\| > \tau
  $$
  In plain English, this just *shortens an overly aggressive gradient arrow to length $\tau$ without changing the direction it points.* For instance, a runaway gradient $[30, 40]^\top$ (norm $50$) clipped at $\tau = 5$ becomes $[3, 4]^\top$—exact same $3:4$ direction, safe magnitude $5$.

- **Truncated BPTT:** Run the *forward* pass across the whole sequence so hidden states carry full history, but cut off the *backward* pass after a fixed window of $k$ steps (typically $20 \le k \le 200$). Memory drops from $O(T)$ to $O(k)$ and training speeds up. Bonus: in vanilla RNNs it stops wasting compute on gradients that already decayed to zero, and in high-capacity LSTMs it acts like a **regularizer** that curbs overfitting (simpler GRUs generally need less truncation).

> [!warning] Exam Trap: Gradient Clipping Is One-Sided
> Gradient clipping stops **exploding** gradients (`NaN` spikes), **not vanishing** gradients. Once a gradient shrinks toward zero, rescaling it by $\tau/\|g\|$ never fires—you need an architectural fix.

## The Architectural Cure: Long Short-Term Memory (LSTM)

In $1997$, Hochreiter and Schmidhuber solved vanishing gradients with the **LSTM**—the temporal cousin of ResNet's additive skip connections (Week 3). Instead of cramming everything through one vector that gets repeatedly multiplied by $W$ and squashed by $\tanh$, the LSTM splits memory into two lanes:

- **Cell state ($C_t$):** A protected long-term **memory highway** running straight across time, modified gently via element-wise gating and **addition**.
- **Hidden state ($h_t$):** The short-term **working state** selectively read out from $C_t$ for current predictions and next-step gate decisions.

Three learnable **sigmoid ($\sigma \in (0, 1)$) gates** act like tiny valves ($0$ = block/erase, $1$ = pass/keep), each inspecting $h_{t-1}$ and $x_t$, paired with one **$\tanh$ candidate layer** ($\in (-1, 1)$):

| Component | Activation | Plain-English Job |
| :--- | :--- | :--- |
| **Forget gate ($f_t$)** | $\sigma$ | Decides what old memories in $C_{t-1}$ to wipe (e.g., an old sentence's subject gender) vs. keep. |
| **Input gate ($i_t$)** | $\sigma$ | Decides how much of the new candidate proposal to write into memory. |
| **Candidate ($\tilde{C}_t$)** | $\tanh$ | Proposes signed new information from $x_t$ and $h_{t-1}$. |
| **Output gate ($o_t$)** | $\sigma$ | Filters normalized cell state $\tanh(C_t)$ to expose only what's relevant as $h_t$. |

Using element-wise (**Hadamard**) multiplication $\odot$, the entire LSTM update boils down to:

$$
\begin{aligned}
C_t &= f_t \odot C_{t-1} + i_t \odot \tilde{C}_t \\
h_t &= o_t \odot \tanh(C_t)
\end{aligned}
$$

In plain English, this just says: *take yesterday's archive, keep the bits you didn't forget, **add** the filtered new facts, and then peek at the parts you need right now.* That single **plus sign (`+`)** is the magic trick: when $f_t \approx 1$, gradients cruise straight back along $C_t \to C_{t-1}$ across hundreds of steps without exponential decay.

**The trade-off:** Computing $f_t, i_t, \tilde{C}_t$, and $o_t$ takes **four internal weight transformations per step**—roughly **$4\times$ the parameters** of a vanilla RNN of the same width—which raises compute cost and overfitting risk without regularization (like dropout).

---

# 4.3 GRUs, Bidirectional Context, Seq2Seq, and Attention

## Gated Recurrent Units (GRUs): Leaner Memory

Once LSTMs proved additive gating works, Cho et al. ($2014$) asked: *can we keep the highway with fewer moving parts?* The **GRU** makes two clean cuts: it **merges** $C_t$ and $h_t$ back into a single hidden state $h_t$, and trims four transformations down to **three** (two sigmoid gates + one $\tanh$ candidate):

- **Reset gate ($r_t$):** Controls how much past state $h_{t-1}$ influences the new candidate $\tilde{h}_t$ (pushing $r_t \to 0$ lets the cell drop irrelevant history).
- **Update gate ($z_t$):** Merges the LSTM's forget and input gates into one slider balancing old memory vs. new candidate.

$$
h_t = z_t \odot h_{t-1} + (1 - z_t) \odot \tilde{h}_t
$$

In plain English, *the new state is a weighted blend between keeping yesterday's state ($z_t$) and adopting today's candidate ($1 - z_t$).* When $z_t \approx 1$, gradients flow straight through additively—giving you LSTM-like memory with roughly **$25\%$ fewer parameters** and faster training.

| Feature | Vanilla RNN | LSTM | GRU |
| :--- | :--- | :--- | :--- |
| **Memory** | Single $h_t$ | Split $C_t$ + $h_t$ | Unified $h_t$ |
| **Gates (+ Candidate)** | $0$ gates | $3$ gates + $\tilde{C}_t$ ($4$ transforms) | $2$ gates + $\tilde{h}_t$ ($3$ transforms) |
| **Long-Term Flow** | Collapses past $\sim 10$ steps | Additive $C_t$ update | Additive linear interpolation |
| **Params & Speed** | Fewest; fastest | Most ($\sim 4\times$ RNN); heavier; higher overfit risk | $\sim 25\%$ fewer than LSTM; faster |
| **Typical Role** | Baseline / very short sequences | Complex NLP, speech, time-series | Efficient NLP, speech, BiGRU encoders |

## Bidirectional Architectures: Seeing Both Ways

A normal RNN reads strictly left-to-right. Hit the word *"bank"* in *"The bank was muddy."* at step $t = 2$, and a unidirectional RNN is completely blind because the clue *"muddy"* hasn't arrived yet at $t = 4$.

A **Bidirectional RNN** (giving us **BiRNN**, **BiLSTM**, and **BiGRU**) simply runs two independent passes over the sequence—one **forward** ($1 \to T$) and one **backward** ($T \to 1$)—and typically concatenates their hidden states at every position $t$. Now *"bank"* sees both *"The"* on its left and *"was muddy"* on its right. **BiGRUs** are especially popular in machine translation encoding, **Named Entity Recognition (NER)** (e.g., disambiguating *"Washington"*), and speech recognition.

> [!warning] The Non-Causal Catch
> Because the backward pass starts at the final token $x_T$, bidirectional models **require the entire sequence upfront**. They are **non-causal** and cannot run on real-time low-latency streaming (like live captioning or causal forecasting).

## Seq2Seq Encoder–Decoders and the Compression Bottleneck

In Week 3, U-Net's encoder–decoder worked *spatially* (shrinking pixels, then upsampling a mask). In **Seq2Seq**, the encoder–decoder works *temporally*: an **Encoder RNN** reads a variable-length source sequence ($T_x$) and hands off its final hidden state as a single fixed-size **context vector**. A **Decoder RNN** starts from that vector and generates the target sequence ($T_y$) **autoregressively**—feeding each predicted token back as the next input until it emits **`<EOS>`**. *(During training, we usually use **teacher forcing**: feeding the ground-truth previous token instead of the model's own guess so errors don't compound while learning.)*

The fatal flaw? Trying to stuff an entire long sentence's grammar, meaning, and details into **one fixed-length vector** drops intermediate states and overwrites early words. Empirically, vanilla Seq2Seq translation quality falls off a cliff past roughly **$20$ tokens**.

## Bahdanau Attention: Dynamic Focus (and the Road to Transformers)

Imagine a human translator: you don't read a $50$-word paragraph once, slam the book shut, and translate from memory. You glance back at the exact source word you need right now. **Bahdanau Attention** ($2015$) lets the decoder do the same by keeping **all** encoder hidden states $h_1, \dots, h_{T_x}$ and building a fresh **dynamic context vector** $c_t$ at every decoding step $t$:

1. **Alignment scores ($e_{t,i}$):** A small learnable network scores how well the current decoder state $s_t$ matches each encoder state $h_i$.
2. **Softmax weights ($\alpha_{t,i}$):** Turns those raw scores into positive attention weights that sum to $1$.
3. **Weighted sum ($c_t$):** $c_t = \sum_{i=1}^{T_x} \alpha_{t,i} h_i$ — *in plain English, take a custom spotlighted average of the source states focused on whichever words matter for this output step.*

Every step is smoothly differentiable, so the model learns soft word alignment end-to-end with zero manual alignment labels—crushing the $20$-token bottleneck. *(Note the overloaded term: this is encoder–decoder **cross-attention**; Week 5 introduces **self-attention** inside a single sequence.)* Still, even with attention, recurrent networks must compute $h_t$ step by step—blocking token-level GPU parallelism. That leftover bottleneck is precisely why **Week 5** throws away recurrence for **Transformers**.

---

# 4.4 RNNs in Production

With the same shared matrices ($W, U, V$) and state $h_t$, production systems just swap wiring based on the task—and routinely swap vanilla RNNs for **LSTMs** (maximum long-range fidelity) or **GRUs** (leaner, faster, comparable accuracy):

| Application | Configuration | What Flows In $\to$ Out | Examples |
| :--- | :--- | :--- | :--- |
| **Sentiment Analysis** | Many-to-One (Seq2Vec) | Whole review updates $h_t$ (catching negations like *"not"*); only final state $h_T$ enters the classifier. | Movie/product reviews, tweets, support-ticket triage. |
| **Text Generation** | Many-to-Many (Autoregressive) | Seed tokens prime $h_t$; each sampled next token feeds back as the next input. | Autocomplete, chatbots, code assistants. |
| **Time-Series Forecasting** | Many-to-Many / Sequential | Continuous real-valued measurements sampled over time predict future values. | Asset prices, hourly power-grid loads, temperature/climate. |

Two quick mental traces from the notes make this concrete: in sentiment analysis on *"the film was great"*, steps $1$–$3$ stay silent while updating memory, and only $h_4$ goes to the classification head (predicting **Positive**, confidence $0.92$). In autoregressive text generation, feeding *"once"* predicts *"upon"*, *"upon"* predicts *"a"*, and *"a"* predicts *"time"*—stitching coherent continuations together one token at a time.

---

# 4.5 Lab Walkthrough: Character-Level Shakespeare LSTM in PyTorch

To tie the whole week together, `Module_4_EL_.ipynb` builds an end-to-end **self-supervised** character-level LSTM in PyTorch (`PyTorch 2.11.0+cpu`, fixed `SEED = 42` for reproducibility):

1. **Data & Fallback:** Loads `Shakespeare_data.csv` from local paths or SageMaker S3 (**$7{,}881{,}227$ characters**), with an embedded *Coriolanus* fallback ($40\times$) if offline. Because the CSV lacked a `"Lines"` column, it flattened all text columns—capturing play titles, act.scene.line indices, speaker names, and dialogue.
2. **Character Vocab & Encoding:** Builds `stoi`/`itos` lookup maps over just **$V = 77$ unique characters** (zero out-of-vocabulary words and captures spelling/formatting, at the cost of much longer sequences—which is why we need an LSTM!). Encodes text as `torch.long` ($64$-bit integers required by `nn.Embedding` and `nn.CrossEntropyLoss`).
3. **Sliding Windows (`CharDataset`):** Slices overlapping windows of length $T = 100$ where target $Y$ is input $X$ shifted right by one character—automatic **teacher forcing** across $7{,}881{,}127$ training samples ($123{,}142$ batches/epoch at `batch_size=64`, `shuffle=True`, `drop_last=True`).
4. **Model (`CharLSTM`):** `nn.Embedding(77, 128)` $\to$ 2-layer `nn.LSTM(128, 256, batch_first=True, dropout=0.2)` $\to$ `nn.Linear(256, 77)` (**$951{,}245$ trainable parameters**). Because PyTorch LSTM dropout applies *between* stacked layers, it is enabled only when `num_layers > 1`. And no, dropout does **not** destroy LSTM long-term memory—it's just a temporary stochastic training mask, not permanent deletion.
5. **Training Loop:** Trains with `CrossEntropyLoss` (reshaping `(B, T, V)` logits to `(6400, 77)`), **Adam** ($\eta = 3 \times 10^{-3}$), and in-place norm clipping (`clip_grad_norm_` with $\tau = 5.0$) for $3$ epochs (capped at $200$ batches/epoch for a fast CPU demo). Hidden states reset on every shuffled window (whereas stateful streaming across contiguous batches would require `.detach()` for Truncated BPTT). Batch $0$ starts at loss **$4.3465$**—matching the uniform random guess sanity check $\ln(77) \approx 4.3438$—and average epoch loss drops smoothly: **$1.9887 \to 1.3414 \to 1.2415$**, progressing from random gibberish to spaces, words, play headers, act/scene indices, and speaker tags.
6. **Temperature-Controlled Generation & Saving:** Under `model.eval()` and `@torch.no_grad()`, warms up `(h_n, c_n)` on a seed prompt and samples one character at a time via `torch.multinomial` after dividing logits by **sampling temperature $T > 0$**:
   $$
   p_i = \frac{\exp(z_i / T)}{\sum_{j=1}^{V} \exp(z_j / T)}
   $$
   In plain English, *dividing by a small $T$ exaggerates the gap between the top guess and runners-up; dividing by a large $T$ levels the playing field.* At **$T = 0.5$** (conservative), outputs nail play-title/act.scene.line formatting and standard words (with slight repetition like `not not`). At **$T = 1.0$** (creative), outputs get bolder and more Shakespearean (`wherefore therefore`, invented title `Must and Lost`) with extra spelling noise (`concuse`, `anights`). Finally, the checkpoint `char_lstm.pt` saves `model.state_dict()`, `stoi`, `itos`, and `config` (never pickling raw class definitions), reloaded portably via `map_location=device`.

> [!warning] Missing Production Step & Practice Extensions
> The walkthrough saves `char_lstm.pt` **without evaluating on a held-out validation/test set**. In production, always measure validation Cross-Entropy loss or **perplexity** ($\exp(\text{Cross-Entropy Loss})$—effective branching choices per step: dropping loss $4.34 \to 1.24$ shrinks guessing from $\approx 77$ choices to $\approx 3.5$!). Follow-up practice extensions: add train/val/test evaluation before saving, and benchmark `nn.RNN`, `nn.GRU`, and `nn.LSTM` side by side on the exact same pipeline.

---

# Exam Cheat Sheet: Key Points to Write

## Key Terms & Plain-English Meanings

| Term / Symbol | Plain-English Meaning |
| :--- | :--- |
| **Token / Embedding** | Discrete sequence unit (word, subword, char, measurement) / its dense learned vector. |
| **Hidden State ($h_t$)** | Fixed-size working memory vector summarizing prefix $x_1, \dots, x_t$. |
| **Shared Matrices ($U, W, V$)** | Input-to-hidden ($U$), hidden-to-hidden ($W$), and state-to-output ($V$) reused at every step. |
| **Unrolling Through Time** | Expanding the feedback loop into a $T$-step acyclic graph for analysis and BPTT. |
| **BPTT / Truncated BPTT** | Chain rule backward through time ($O(T)$ memory) / cut off backward pass at window $k$ ($O(k)$ memory). |
| **Spectral Radius ($\rho(W)$)** | Largest absolute eigenvalue of $W$: $>1$ explodes, $<1$ vanishes, $\approx 1$ stable. |
| **Gradient Clipping ($\tau$)** | Rescales $\|g\| > \tau$ back to norm $\tau$ while preserving direction (fixes explosions only). |
| **Cell State ($C_t$) & $\odot$** | LSTM's additive long-term memory highway updated via Hadamard (element-wise) gating. |
| **LSTM vs. GRU Gates** | LSTM: Forget, Input, Output + Candidate ($4$ transforms). GRU: Reset, Update + Candidate ($3$ transforms). |
| **BiRNN / BiGRU** | Forward + backward passes concatenated; full context, but non-causal (no live streaming). |
| **Teacher Forcing** | Feeding ground-truth target tokens into the decoder during training (vs. autoregressive inference). |
| **Bahdanau Attention ($e_{t,i}, \alpha_{t,i}, c_t$)** | Alignment scores $\to$ Softmax weights $\to$ dynamic weighted average of *all* encoder states. |
| **Sampling Temperature ($T$)** | Inference-only Softmax divisor: low $T$ = safe/repetitive, high $T$ = creative/noisy. |
| **Perplexity** | $\exp(\text{Cross-Entropy Loss})$ — effective number of equally likely next-token choices. |

## If Asked in the Exam

- **"Why can't MLPs handle sequences, and how do RNNs fix this?"** Hit the 3 MLP failures (fixed input size $\to$ padding/cropping waste, no memory, no temporal weight sharing), then introduce the RNN feedback loop $h_t = f(W h_{t-1} + U x_t)$, unrolling through time, temporal weight sharing ($U, W, V$), and temporal generalization.
- **"Explain vanishing/exploding gradients in RNNs and how we fix them."** Tie repeated Jacobian multiplication to the spectral radius $\rho(W)$ ($>1$ vs. $<1$ vs. $\approx 1$) and short-term amnesia ($\sim 10$ steps). Separate fixes cleanly: **gradient clipping** fixes explosions only (preserves direction); **Truncated BPTT** cuts memory $O(T) \to O(k)$ and regularizes; **LSTMs/GRUs** solve vanishing gradients via additive gated memory paths.
- **"Compare Vanilla RNN, LSTM, and GRU."** Contrast memory lanes ($h_t$ vs. $C_t + h_t$ vs. unified $h_t$), gate counts ($0$ vs. $4$ transforms vs. $3$ transforms), additive gradient flow, parameter count ($\sim 4\times$ RNN for LSTM; $\sim 25\%$ less for GRU), speed, overfitting risk, and production roles.
- **"Why did Seq2Seq need Attention, and why did we still move to Transformers?"** Contrast temporal Seq2Seq vs. spatial U-Net, highlight the fixed-length context bottleneck ($\sim 20$-token cliff), trace Bahdanau's 3 steps ($e_{t,i} \to \alpha_{t,i} \to c_t$), note end-to-end differentiability, and close with the remaining sequential recurrence bottleneck blocking GPU parallelism (motivating Week 5 Transformers).
- **"Explain key design choices in the PyTorch character-level LSTM lab."** Mention self-supervised shifted-window teacher forcing, `V = 77` char vocab trade-offs & `torch.long`, 2-layer `CharLSTM` + inter-layer dropout myth, loss sanity check ($\ln 77 \approx 4.34$), `clip_grad_norm_`, inference temperature $T$, checkpointing `state_dict()` + `map_location`, and missing held-out perplexity evaluation.

## Common Traps to Avoid

- **Claiming gradient clipping fixes vanishing gradients:** It only caps norms above $\tau$—it cures *exploding* gradients, never vanishing ones.
- **Confusing symbol $T$ and overloaded terms:** $T$ means *sequence length* in BPTT/tensor shapes, but *sampling temperature* in Softmax decoding. Similarly, distinguish "state" (RNN/LSTM vs. RL), "encoder–decoder" (spatial U-Net vs. temporal Seq2Seq), "depth" (temporal vs. vertical), and "attention" (cross-attention vs. Week 5 self-attention).
- **Deploying BiRNN/BiGRU for live streaming:** Bidirectional models need $x_T$ upfront, making them non-causal and unusable for real-time low-latency streams.
- **Thinking LSTM dropout destroys long-term memory:** Inter-layer dropout is only a stochastic training-time mask; it prevents co-adaptation without deleting memory pathways.
