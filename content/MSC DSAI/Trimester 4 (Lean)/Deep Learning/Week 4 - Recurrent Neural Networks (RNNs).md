> [!info] Beginner-Friendly Lean Notes
> **What This Week Answers:** How do neural networks understand order and remember context across sentences, audio, or time series—and why did vanilla RNNs evolve into LSTMs, GRUs, Attention, and eventually Transformers?
> **Read Time:** ~10 min | **Full Detailed Notes:** [Open Original Note](<../../Trimester 4/Deep Learning/Week 4 - Recurrent Neural Networks (RNNs).md>)

# The Big Picture: Giving Neural Networks a Memory for Time

Weeks 2 and 3 mastered 2-D snapshots (images). But sentences, spoken audio, power-grid telemetry, stock charts, and videos unfold **step by step in time**—scramble the order and the meaning vanishes! Standard static networks treat every input like an isolated spreadsheet row with zero memory of what came before.

Week 4 tells the complete evolutionary story of sequence modeling: **how recurrent loops add memory & weight sharing** (`4.1`) → **why vanilla RNNs suffer from short-term amnesia & how LSTMs fix it with a memory highway** (`4.2`) → **leaner GRUs, reading both ways (BiRNNs), Seq2Seq translation & Bahdanau Attention** (`4.3`) → **real-world production setups** (`4.4`) → **building a Shakespeare Character-Level LSTM in PyTorch** (`4.5`).

```mermaid
flowchart LR
    A["Static MLP (No Memory)"] --> B["4.1 Vanilla RNN (Feedback Loop)"]
    B --> C["4.2–4.3 LSTM & GRU (Gated Memory)"]
    C --> D["4.3 Seq2Seq + Attention"]
    D --> E["Week 5: Transformers (Parallel!)"]
```

---

# 4.1 Sequence Modelling & Vanilla RNN Architecture

In **sequence modelling**, ordered streams of **tokens** (words, characters, sound frames, or sensor ticks—usually mapped to dense number vectors called **embeddings**) carry meaning through order: *"bank"* depends on earlier words, spoken words emerge from ordered **phonemes** (tiny sound units), weather/stocks follow trends, and videos tell stories across ordered frames.

## Three Ways Standard MLPs Fail on Sequences

1. **Fixed Input Size:** MLPs demand one fixed input length before training, whereas sentences vary wildly ($4$ words vs. $100$). Padding wastes compute; cropping cuts off meaning!
2. **Zero Memory:** Every forward pass starts blank—step $t$ remembers nothing from step $t - 1$.
3. **No Temporal Parameter Sharing:** Each slot has separate weights, so recognizing a word at position $1$ doesn't transfer to position $5$, and parameters grow linearly with max length.

## The RNN Breakthrough: Hidden State, Unrolling & Weight Sharing

A **Recurrent Neural Network (RNN)** fixes all three flaws with a **feedback loop**: it maintains a fixed-size internal memory vector called the **hidden state ($h_t$)** summarizing everything seen from $x_1$ through $x_t$, updated at every step using the **exact same shared weight matrices** ($U$ input-to-hidden, $W$ hidden-to-hidden, $V$ hidden-to-output):

$$
h_t = f(W h_{t-1} + U x_t)
$$

*(Here $f$ is a non-linearity like $\tanh$ [outputs in $(-1, 1)$] or ReLU; whenever a prediction $y_t$ is needed, matrix $V$ projects $h_t$ to the output!)*

To see how information flows and run backpropagation, we **unroll the RNN through time**—stretching the loop horizontally into $T$ side-by-side copies of the *exact same cell*. Because $U, W, V$ are **shared across every time step**, processing *"She deposited cash bank"* ($T = 4$) and a $10$-word riverbank sentence uses the **exact same number of parameters**, while carrying earlier context into $h_T$ to disambiguate *"bank"*!

> [!warning] Two Overloaded Words in Sequence Modelling
> - **"State":** Vanilla RNN has *one* state ($h_t$); **LSTM** splits it into working hidden state ($h_t$) + long-term cell state ($C_t$); **Reinforcement Learning** uses "state" for the external world!
> - **"Depth":** Can mean **temporal depth** (unrolling 1 cell across $T = 100$ tokens!) OR **vertical depth** (stacking 2 LSTM layers on top of each other).

## Three Core Sequence Topologies

| Paradigm | Wiring | How It Works | Classic Uses |
| :--- | :--- | :--- | :--- |
| **Seq2Vec** | Many-to-One | Reads full sequence; outputs **1 verdict** from final state $h_T$. | Sentiment analysis, review/topic tagging |
| **Vec2Seq** | One-to-Many | Starts from 1 static vector (e.g., CNN image vector); generates a sequence. | Image captioning, conditional text |
| **Seq2Seq** | Many-to-Many | Maps input sequence ($T_x$) to output sequence ($T_y$, can be different length!). | Translation, summarization, text generation |

---

# 4.2 Training RNNs (BPTT) & Long Short-Term Memory (LSTM)

## Backpropagation Through Time (BPTT) & Spectral Radius Regimes

**BPTT** runs the calculus chain rule backward along the unrolled graph from step $T \to 1$. Because $W$ is shared at every step, its total gradient sums contributions from every step: $\frac{\partial L}{\partial W} = \sum_{t=1}^{T} (\frac{\partial L}{\partial W})_t$. Storing all intermediate states $h_1 \dots h_T$ costs **$O(T)$ memory** (heavy on long texts!).

**Why Vanilla RNNs Explode or Forget:** Passing error backward from $h_T$ to $h_1$ multiplies $T - 1$ step-by-step **Jacobian matrices** ($\prod_{t=2}^T \frac{\partial h_t}{\partial h_{t-1}}$), scaling exponentially with $W$'s **spectral radius $\rho(W)$** (its largest absolute eigenvalue = maximum stretching factor)—just like $2.0^{50} \approx 10^{15}$ explodes while $0.5^{50} \approx 10^{-15}$ vanishes!

| Spectral Radius | Gradient Behavior | Impact on Training |
| :--- | :--- | :--- |
| **$\rho(W) > 1$** | **Exploding Gradients** (exponential blow-up) | Wild updates & `NaN` numerical crashes |
| **$\rho(W) < 1$** | **Vanishing Gradients** (exponential shrink to $0$) | **Short-term amnesia**—vanilla RNNs lose memory past **$\sim 10$ steps!** |
| **$\rho(W) \approx 1$** | **Stable Zone** | Clean flow, but nearly impossible to maintain in vanilla RNNs |

## Two Training-Time Stabilizers

1. **Gradient Clipping (Stops Exploding Gradients!):** If gradient norm $\|g\| > \tau$ (typically $1 \le \tau \le 5$), rescale:
   $$
   g \leftarrow \frac{\tau}{\|g\|} g \quad \text{whenever } \|g\| > \tau
   $$
   This caps magnitude at $\tau$ while keeping the **exact same direction**! *(Worked check: $g = [30, 40]^T$, $\tau = 5 \implies \|g\| = \sqrt{900 + 1600} = 50 > 5 \implies g_{\text{clipped}} = \frac{5}{50}[30, 40]^T = [3, 4]^T$: norm is now $5$ and the $3:4$ direction is unchanged!)*
   > [!warning] Clipping Only Fixes *Exploding* Gradients!
   > Clipping stops `NaN` spikes, but **cannot rescue vanishing gradients**—fixing amnesia requires gated cells (LSTMs/GRUs).
2. **Truncated BPTT:** Forward pass runs across the whole sequence, but backprop stops after a fixed window of $k$ steps ($20 \le k \le 200$). Cuts memory from $O(T) \to O(k)$, skips wasted zero-gradient steps in vanilla RNNs, and acts as a regularizer preventing big LSTMs from memorizing long training texts.

## LSTM: The Protected Additive Memory Highway

Introduced by Hochreiter & Schmidhuber ($1997$), the **Long Short-Term Memory (LSTM)** splits memory into two lanes:
- **Cell State ($C_t$):** A protected **long-term memory conveyor belt** running straight through time.
- **Hidden State ($h_t$):** The **short-term working output** selectively read out from $C_t$.

Three learnable **Sigmoid ($\sigma$) gates** outputting values in $(0, 1)$ ($0$ = block/erase, $1$ = keep/pass) plus one $\tanh$ candidate control traffic via element-wise multiplication ($\odot$, **Hadamard product**, e.g., $[0.9, 0.0] \odot [5.0, 3.0] = [4.5, 0.0]$):
1. **Forget Gate ($f_t$):** Decides what old info in $C_{t-1}$ to erase (e.g., forgetting an old sentence's subject gender) vs. keep ($f_t \approx 1$).
2. **Input Gate ($i_t$) & Candidate ($\tilde{C}_t \in (-1, 1)$):** Proposes new info ($\tilde{C}_t$) and filters what gets written ($i_t$).
3. **Output Gate ($o_t$):** Filters $\tanh(C_t)$ to expose only relevant parts as $h_t$.

$$
C_t = f_t \odot C_{t-1} + i_t \odot \tilde{C}_t, \qquad h_t = o_t \odot \tanh(C_t)
$$

**Why the `$+$` sign is pure magic:** Just like ResNet's $F(x) + x$ in Week 3, updating $C_t$ by **addition** (rather than repeated matrix multiplication + $\tanh$ squashing) lets backward gradients glide across **hundreds of steps** whenever $f_t \approx 1$! *Trade-off:* Four internal transformations ($f_t, i_t, \tilde{C}_t, o_t$) mean **$\sim 4\times$ the parameters** of a vanilla RNN (slower & needs dropout to curb overfitting).

---

# 4.3 GRUs, Bidirectional RNNs, Seq2Seq & Attention

## Gated Recurrent Units (GRUs): Simpler, Faster, Almost Equal

**GRU** (Cho et al., $2014$) keeps the additive gradient highway while trimming fat: it **removes the separate cell state $C_t$** (one unified $h_t$) and cuts down to **2 gates** ($3$ internal transforms $\implies$ **$\sim 25\%$ fewer parameters** than an LSTM, faster training, similar memory!):
1. **Reset Gate ($r_t$):** Scales how much old $h_{t-1}$ to drop before computing candidate $\tilde{h}_t$.
2. **Update Gate ($z_t$):** Merges LSTM's forget + input gates via clean linear interpolation:

$$
h_t = z_t \odot h_{t-1} + (1 - z_t) \odot \tilde{h}_t
$$

| Feature | Vanilla RNN | LSTM | GRU |
| :--- | :--- | :--- | :--- |
| **Memory** | Single $h_t$ | Separate $C_t$ + $h_t$ | Unified $h_t$ |
| **Gates / Transforms** | $0$ gates | $3$ gates ($f, i, o$) + $\tilde{C}_t$ ($4$ transforms) | $2$ gates ($z, r$) + $\tilde{h}_t$ ($3$ transforms) |
| **Long Memory** | Fails past ~10 steps | Hundreds of steps (additive $C_t$) | Hundreds of steps (additive $h_t$) |
| **Params & Speed** | Smallest / fastest | Largest (~4$\times$ RNN) / heaviest | ~25% leaner than LSTM / faster |

## Bidirectional RNNs (BiRNN / BiLSTM / BiGRU)

Unidirectional RNNs only read left-to-right ($1 \to T$). In *"The bank was muddy"*, at word 2 (*"bank"*), a left-to-right RNN hasn't seen *"muddy"* yet and can't tell money-bank from riverbank! A **Bidirectional RNN** runs **two passes**—Forward ($1 \to T$) AND Backward ($T \to 1$)—and **concatenates** both states at every step $t$, seeing both past and future! **BiGRUs** are widely used in machine translation encoders, **NER** (Named Entity Recognition—tagging names/places like *"Washington"*), and speech recognition.

> [!warning] Fundamental Catch: Zero Real-Time Streaming!
> Because the backward pass starts at the *final* token $x_T$, bidirectional models are **non-causal** and must wait for the entire sequence to finish—impossible for live transcription or real-time forecasting!

## Seq2Seq Encoder–Decoder & Bahdanau Attention

*(Note: U-Net in Week 3 was a **spatial** encoder–decoder over pixels; **Seq2Seq** is a **temporal** encoder–decoder over variable-length sequences!)*
- **Encoder RNN:** Reads source tokens $x_1 \dots x_{T_x}$ and compresses everything into its final state (**Context Vector**).
- **Decoder RNN:** Starts from that context vector and generates output words **autoregressively** (feeding each predicted token back as the next input until `<EOS>`—*End of Sequence*). *(During training, **teacher forcing** feeds true ground-truth words at each step to keep training stable!)*

**The Fixed-Length Bottleneck:** Cramming an entire long paragraph into *one* fixed vector overwrites early words—vanilla Seq2Seq translation plunges sharply past **$\sim 20$ tokens**!

**Bahdanau Attention ($2015$) Fixes the Bottleneck:** Instead of throwing away intermediate encoder states, Attention keeps **all** encoder states $h_1 \dots h_{T_x}$ and builds a custom **dynamic context vector $c_t$** at every decoder step $t$ in **3 smooth, differentiable steps**:
1. **Alignment Scores ($e_{t,i}$):** Score how relevant each encoder word $h_i$ is to current decoder state $s_t$.
2. **Softmax Weights ($\alpha_{t,i}$):** Convert scores into attention percentages summing to $1$: $\alpha_{t,i} = \frac{\exp(e_{t,i})}{\sum_j \exp(e_{t,j})}$.
3. **Weighted Sum ($c_t$):** Spotlight the exact source words needed right now: $c_t = \sum_{i=1}^{T_x} \alpha_{t,i} h_i$ *(e.g., $85\%$ focus on the verb at position $3$!)*.

Everything is **end-to-end differentiable** (no manual word alignments needed!), smashing the $20$-token cliff. *Why move to Transformers (Week 5)?* Because even with cross-attention, recurrent encoders/decoders still step one token at a time ($h_t$ waits on $h_{t-1}$), blocking GPU parallelization!

---

# 4.4 Real-World RNN Production Applications

In production, teams swap vanilla RNNs for **LSTMs** (max memory fidelity) or **GRUs** (leaner, faster) using three main wiring patterns:

| Domain | Wiring | Concrete Example / Use Cases |
| :--- | :--- | :--- |
| **Sentiment Analysis** | Many-to-One (Seq2Vec) | *"the film was great"* updates $h_1 \to h_4$; **only $h_4$** goes to classifier $\to$ Positive ($0.92$). Captures *"not"* & *"very"*. Used for reviews, tweets, support tickets. |
| **Text Generation** | Many-to-Many (Autoregressive) | Seed *"once upon a"* $\to$ predicts *"time"* and loops it back as next input. Powers autocomplete, chatbots, code assistants. |
| **Time-Series Forecasting** | Many-to-Many (Continuous $x_t$) | Predicts numerical trajectories: financial stocks, hourly power-grid load, weather/climate trends. |

---

# 4.5 PyTorch Lab: Character-Level Shakespeare LSTM

`Module_4_EL_.ipynb` (CPU, `SEED = 42`) trains a **self-supervised** (labels come free by shifting text right by 1 character!) **Character-Level LSTM** on `Shakespeare_data.csv` loaded from S3 (**$7{,}881{,}227$ characters**—since the CSV lacked a `"Lines"` column, it flattened play titles, act.scene.line refs, speakers, and dialogue; includes a *Coriolanus* fallback).

**Data & Model Pipeline:**
- **Character Vocabulary ($V = 77$ unique chars):** Tiny vocab with zero out-of-vocabulary words, stored as `torch.long` (required by `nn.Embedding` & `CrossEntropyLoss`).
- **Sliding Windows (`CharDataset`):** `SEQ_LEN = 100` creates $7{,}881{,}127$ overlapping pairs (`X = data[i : i+100]`, `Y = data[i+1 : i+101]`—applying **teacher forcing** at all $100$ spots), batched at `batch_size = 64, shuffle = True, drop_last = True`.
- **`CharLSTM` ($951{,}245$ trainable params):** `nn.Embedding(77, 128)` $\to$ `nn.LSTM(128, 256, num_layers=2, batch_first=True, dropout=0.2)` $\to$ `nn.Linear(256, 77)`. *(Does inter-layer dropout hurt LSTM long-term memory? **No!** It's just a temporary per-step training mask preventing co-adaptation, not deleting memory!)*

**Training & Loss Progression:** Reshapes logits `(64, 100, 77)` $\to$ `(6400, 77)` for `nn.CrossEntropyLoss()`, optimizes with `Adam` ($\eta = 3 \times 10^{-3}$), and runs **`torch.nn.utils.clip_grad_norm_(model.parameters(), 5.0)`** before `optimizer.step()`! *(If streaming contiguous batches instead of shuffled windows, you'd also `.detach()` hidden states for Truncated BPTT.)* Across $3$ epochs (capped at `200` batches/epoch for CPU speed):
- Batch `0` loss **$4.3465$** matches exact random uniform guessing: $-\ln(1/77) = \ln(77) \approx \mathbf{4.3438}$!
- Epoch average loss drops smoothly: **$1.9887 \to 1.3414 \to 1.2415$** (learning spacing $\to$ words $\to$ full play/speaker formatting!).

## Temperature-Controlled Autoregressive Generation

Under `model.eval()` and `@torch.no_grad()`, `generate()` warms up `(h_n, c_n)` on `"First Citizen:\n"`, then samples one character at a time using **sampling temperature $T > 0$** (an inference-only dial—*don't confuse $T$ = temperature with $T$ = sequence length!*):

$$
p_i = \frac{\exp(z_i / T)}{\sum_{j=1}^{V} \exp(z_j / T)}
$$

- **Low $T = 0.5$ (Conservative):** Sharpens top logits (e.g., $[2, 1] \to [4, 2]$). Produces clean play titles (`The Tempest`, `Twelfth Night`), valid `1.3.224` indices, and real English (*"Alas the nature to be heart for the better"*), with occasional loops (`not not`).
- **High $T = 1.0$ (Creative):** Flattens probabilities, producing bolder Shakespearean phrasing and invented titles (`Must and Lost`), but more spelling noise (`concuse`, `anights`).

> [!warning] Missing Production Step Before Saving `char_lstm.pt`!
> The lab saves `model.state_dict()` + `stoi`/`itos`/`config` (reload with `map_location=device`) **without checking held-out validation loss or Perplexity!** **Perplexity** $= \exp(\text{CE Loss})$ measures effective branching choices per step: dropping loss from $4.34 \to 1.24$ shrinks uncertainty from **$e^{4.34} \approx 77$ random chars down to $e^{1.24} \approx 3.5$ choices**! Always evaluate on held-out text and benchmark `nn.RNN` and `nn.GRU` on the same pipeline.

---

# Quick Exam Cheat Sheet

## Plain-English Word List

| Term | Simple Meaning |
| :--- | :--- |
| **Token / Embedding** | Single sequence unit (word/char/frame) / dense learned vector representing that token. |
| **Hidden State ($h_t$) / Unrolling** | Fixed-size internal memory vector at step $t$ / stretching an RNN loop into $T$ side-by-side copies. |
| **Temporal Weight Sharing** | Reusing the exact same $U, W, V$ matrices at every time step—parameter count ignores length $T$! |
| **BPTT / Truncated BPTT** | Chain-rule backprop backward across $T$ steps ($O(T)$ RAM) / stopping backprop after $k$ steps ($O(k)$ RAM). |
| **Spectral Radius ($\rho(W)$)** | Largest absolute eigenvalue of $W$: $>1$ explodes gradients, $<1$ vanishes gradients (short-term amnesia). |
| **Gradient Clipping** | Rescaling $g \leftarrow \frac{\tau}{\|g\|}g$ when $\|g\|>\tau$ to stop `NaN` explosions while keeping direction. |
| **LSTM Cell State ($C_t$) & Gates** | Protected additive long-term highway regulated by Sigmoid Forget ($f_t$), Input ($i_t$), and Output ($o_t$) gates. |
| **Hadamard Product ($\odot$)** | Element-by-element vector multiplication used by gates to keep ($1$) or block ($0$) entries. |
| **GRU (Update $z_t$ & Reset $r_t$)** | Leaner 2-gate cell unifying memory into $h_t$ (~25% fewer params than LSTM, similar accuracy). |
| **BiRNN / Non-Causal** | Forward + backward passes concatenated for past+future context / needs full sequence (no live streaming!). |
| **Seq2Seq / Teacher Forcing** | Encoder–Decoder across time / feeding true target tokens during training instead of model guesses. |
| **Bahdanau Attention** | Dynamic per-step weighted average ($c_t = \sum \alpha_{t,i} h_i$) over all encoder states—breaks 20-token cliff. |
| **Autoregressive / Temperature ($T$)** | Feeding each predicted token back as next input / inference dial trading safety (low $T$) vs. creativity (high $T$). |
| **Perplexity ($\exp(\text{CE Loss})$)** | Effective number of equally likely next-token choices the model is debating between. |

## How to Answer Typical Subjective Exam Questions

1. **"Why do standard MLPs fail on sequences, and how do RNNs fix those flaws?"** — List MLPs' 3 failures: fixed input dimensions (padding/cropping), zero memory, and no temporal parameter sharing. Explain RNN feedback $h_t = f(W h_{t-1} + U x_t)$, unrolling through time, shared $U, W, V$ across variable lengths (e.g., 4-word vs. 10-word *"bank"* sentences), and the 3 topologies (Seq2Vec, Vec2Seq, Seq2Seq).
2. **"Explain exploding vs. vanishing gradients in BPTT using spectral radius, and clarify what Gradient Clipping and Truncated BPTT can and cannot fix."** — Show the Jacobian product $\prod \frac{\partial h_t}{\partial h_{t-1}}$: $\rho(W) > 1$ explodes (`NaN`); $\rho(W) < 1$ vanishes (short-term amnesia past ~10 steps). **Gradient Clipping** ($g \leftarrow \frac{\tau}{\|g\|}g$, e.g., $[30,40]^T \to [3,4]^T$ at $\tau=5$) stops explosions only—never vanishing! **Truncated BPTT** cuts memory $O(T) \to O(k)$ and curbs overfitting.
3. **"How do LSTMs and GRUs solve vanishing gradients, and when would you pick one over the other?"** — Write LSTM's $C_t = f_t \odot C_{t-1} + i_t \odot \tilde{C}_t$ and GRU's $h_t = z_t \odot h_{t-1} + (1 - z_t) \odot \tilde{h}_t$. Emphasize the **additive `+` path** (like ResNet!) avoiding repeated matrix/$\tanh$ squashing. Compare LSTM (separate $C_t$, 3 gates, ~4$\times$ RNN params, max fidelity) vs. GRU (unified $h_t$, 2 gates, ~25% leaner, faster).
4. **"Explain Bidirectional RNNs, the Seq2Seq compression bottleneck, and how Bahdanau Attention resolves it (plus why Transformers came next)."** — Use *"The bank was muddy"* to show forward+backward context (and warn: non-causal = no live streaming!). Show vanilla Seq2Seq degrading past ~20 tokens from cramming everything into 1 vector, walk through Attention's 3 differentiable steps ($e_{t,i} \to \text{Softmax } \alpha_{t,i} \to c_t = \sum \alpha_{t,i} h_i$), and note sequential recurrence still blocks GPU parallelism $\to$ Transformers!
5. **"Walk through the PyTorch Character-Level LSTM lab: self-supervised framing, gradient clipping, temperature $T$, and perplexity."** — Explain 1-char shifted windows ($7.88\text{M}$ chars, $V=77$, `SEQ_LEN=100`, teacher forcing), `CharLSTM` ($951\text{k}$ params), `clip_grad_norm_(5.0)`, initial loss $4.35 \approx \ln(77)$ dropping to $1.24$ (perplexity shrinking $77 \to 3.5$ choices!), and $T = 0.5$ (clean/conservative) vs. $T = 1.0$ (creative/noisier), plus why held-out validation must happen before saving `char_lstm.pt`.
