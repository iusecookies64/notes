Weeks 2 and 3 exploited 2D spatial grid structure via Convolutional Neural Networks, skip connections, and spatial encoder–decoders (U-Net). Modality domains such as natural language, speech, sensor telemetry, and financial time series exhibit a fundamentally different structure: **ordered, variable-length sequences**, where the interpretation of step $t$ depends on prior context.

This week develops sequential deep learning across five stages: why static feedforward networks fail on sequences and how recurrent feedback introduces temporal memory (`4.1`); **Backpropagation Through Time (BPTT)**, spectral-radius gradient instabilities, stabilization (clipping and truncation), and **Long Short-Term Memory (LSTM)** cells (`4.2`); **Gated Recurrent Units (GRUs)**, **Bidirectional** architectures, **Seq2Seq Encoder–Decoders**, and **Bahdanau Attention** (`4.3`); production configurations (`4.4`); and an end-to-end PyTorch character-level LSTM text generator (`4.5`).

# 4.1 Introduction to Sequence Modelling and RNN Architecture

## Why Sequential Data Demands Time-Aware Models

Standard Multilayer Perceptrons (MLPs) treat every input as a static, independent vector. **Sequence modelling** processes ordered streams of discrete **tokens** (words, subwords, characters, or sampled measurements)—typically mapped to dense learned vectors called **embeddings**—so predictions at step $t$ incorporate historical context.

### The Sequential Nature of Real-World Data

Permuting sequence order destroys the underlying signal across sequential modalities:

- **Text and Natural Language:** Word order governs syntax and disambiguates polysemous terms (e.g., *"bank"* in financial vs. geographic contexts).
- **Speech and Audio:** Individual acoustic frames lack semantic content; **phonemes** (the smallest distinct units of spoken sound) and words emerge over ordered temporal trajectories.
- **Time-Series Data:** Weather trends, sensor telemetry, hourly power-grid loads, and financial asset trajectories depend on historical state evolution.
- **Motion and Video:** Video consists of chronologically ordered frames whose narrative and motion semantics vanish under permutation.

### Three Fundamental Limitations of Feedforward Networks (MLPs)

Flattening sequences into a standard MLP/ANN encounters three structural failures:

1. **Fixed Input Dimensions:** MLPs require fixed input dimensionality defined prior to training, whereas sequence lengths vary (e.g., $4$ vs. $100$ tokens). **Padding** (appending filler values) wastes compute, while **cropping** (truncating inputs) discards signal.
2. **Absence of Memory:** Feedforward activations reset between forward passes; step $t$ retains no internal representation of step $t - 1$.
3. **No Temporal Parameter Sharing:** MLPs assign dedicated weights to every input coordinate, preventing patterns learned at position $1$ from transferring automatically to position $5$ and causing parameter counts to scale linearly with maximum sequence length.

### The Structural Breakthrough: Feedback Loops and Memory

**Recurrent Neural Networks (RNNs)** resolve all three constraints by introducing a recurrent **feedback loop**.

> [!abstract] Definition: Recurrent Neural Network (RNN)
> A **Recurrent Neural Network (RNN)** is a sequence architecture in which hidden-layer activations from step $t - 1$ are fed back into the hidden layer at step $t$ using shared weight matrices, making the output at step $t$ a function of both the current input $x_t$ and the full prior input history $x_1, \dots, x_t$.

Because the same recurrent cell repeats at every time step $t$, parameter count remains invariant to sequence length while maintaining contextual continuity.

## Sequence Modelling Architectural Paradigms

Decoupling when inputs enter and when predictions are read yields three canonical recurrent topologies:

| Paradigm | Mapping Structure | Mechanism | Typical Applications |
| :--- | :--- | :--- | :--- |
| **Sequence-to-Vector (Seq2Vec)** | Many-to-One | Ingests a variable-length input sequence step by step and maps the terminal hidden state to a single prediction vector. | Sentiment classification, topic classification, review analysis. |
| **Vector-to-Sequence (Vec2Seq)** | One-to-Many | Initializes recurrence from a static vector (e.g., a CNN image embedding) and decodes an output sequence step by step. | Image captioning, conditional text generation. |
| **Sequence-to-Sequence (Seq2Seq)** | Many-to-Many | Maps an input sequence of length $T_x$ to an output sequence of potentially different length $T_y$. | Machine translation, document summarization, text generation. |

![[dl_w04_rnn_topologies_birnn.webp]]

### The Evolutionary Arc of Sequence Modelling

Each major sequence architecture emerged to resolve a concrete failure mode of its predecessor:

$$
\text{MLP (ANN)} \longrightarrow \text{RNN} \longrightarrow \text{LSTM / GRU} \longrightarrow \text{Transformers}
$$

- **MLP $\to$ RNN:** Added recurrent feedback, hidden-state memory, dynamic input lengths, and temporal weight sharing.
- **RNN $\to$ LSTM / GRU:** Resolved vanishing gradients and short-term memory decay via learnable additive gating.
- **LSTM / GRU $\to$ Transformers:** Eliminated sequential step-by-step recurrence bottlenecks using parallel attention mechanisms.

> [!note] Continuity of Core Failure Modes
> Vanishing/exploding gradients, sequence representation, and attention alignment remain central across generative and agentic AI systems; understanding how recurrent variants resolve these pathologies directly informs Transformer design.

## Inside the Recurrent Neural Network Architecture

### Structural Blueprint and the Hidden State

In a vanilla RNN, the recurrent loop carries a fixed-dimension vector called the **hidden state**, denoted $h_t$, initialized at $h_0$ (typically the zero vector).

> [!abstract] Definition: Hidden State ($h_t$)
> The **hidden state** $h_t$ is the fixed-size internal memory vector of an RNN at time step $t$, summarizing the sequence prefix $x_1, \dots, x_t$.

As an RNN processes *"deposit"*, *"cash"*, *"bank"*, $h_1 \to h_2 \to h_3$ sequentially accumulates financial context so $h_3$ disambiguates *"bank"* differently than if preceded by *"muddy"*, *"river"*.

> [!note] Overloaded Term: "State"
> - **Vanilla RNN:** $h_t$ is the sole internal activation vector carrying memory across steps.
> - **LSTM (Section 4.2):** Memory splits into a working **hidden state** $h_t$ and a protected **cell state** $C_t$.
> - **Reinforcement Learning (Week 11):** **State** denotes the observable configuration of an external environment rather than internal neural activations.

### The Recurrent Update Rule

> [!abstract] Definition: Vanilla RNN Recurrent Update Rule
> At each time step $t$, the hidden state $h_t$ is computed from the previous hidden state $h_{t-1}$ and current input vector $x_t$ as:
> $$
> h_t = f(W h_{t-1} + U x_t)
> $$
> where:
> - $x_t$ is the input vector at step $t$,
> - $h_{t-1}$ is the hidden state from step $t - 1$,
> - $U$ is the **input-to-hidden** weight matrix,
> - $W$ is the **hidden-to-hidden** (state-to-state) transition matrix, and
> - $f$ is an element-wise nonlinearity, typically $\tanh$ (bounding outputs to $(-1, 1)$) or $\text{ReLU}$.

The term $W h_{t-1}$ transforms prior state information while $U x_t$ projects new evidence; summing them and applying nonlinearity $f$ prevents multi-step compositions from collapsing into a single linear map. Whenever an output prediction $y_t$ is required, a third learnable matrix $V$ (**state-to-output**) projects $h_t$ into the target output space.

### Unrolling Through Time

To analyze information flow and compute gradients, the recursive loop is expanded horizontally across all $T$ steps via **Unrolling Through Time**.

> [!abstract] Definition: Unrolling Through Time
> **Unrolling through time** expands an RNN's recursive feedback loop across $T$ time steps into a directed acyclic computational graph consisting of $T$ sequential copies of the recurrent cell.

Unrolling makes explicit how $x_1$ propagates along $h_1 \to h_2 \to \dots \to h_T$ and converts the recursive loop into an acyclic graph compatible with standard chain-rule backpropagation.

<video src="dl_w04_rnn_unrolling_bptt.webm" autoplay loop muted playsinline></video>

> [!note] Overloaded Term: "Depth"
> Unlike vertical layer stacking in CNNs/MLPs, sequence models exhibit both **temporal depth** (unrolling a single cell across $T$ steps) and **vertical depth** (stacking multiple recurrent layers, such as the $2$-layer LSTM in Section 4.5). A $1$-layer RNN over $T = 100$ tokens forms a $100$-step-deep computational graph along time.

### Weight Sharing Across Arbitrary Sequence Lengths

Unrolling over $T = 100$ or $T = 2{,}000$ steps does not increase parameter count because **Weight Sharing** reuses the exact same three matrices—**$U$ (input-to-state)**, **$W$ (state-to-state)**, and **$V$ (state-to-output)**—at every step $t = 1, \dots, T$. Analogous to spatial weight sharing in CNNs (Week 2), temporal weight sharing keeps parameter count independent of sequence length $T$ and confers **temporal generalization**, enabling patterns learned at one position to apply at any other position.

> [!example] Example: Tracing Context and Weight Sharing on Variable-Length Text
> Consider two sentences fed sequentially into the same RNN:
> - Sentence A ($T = 4$): *"She deposited cash bank."* (length $4$)
> - Sentence B ($T = 10$): A $10$-word sentence discussing sitting near a river bank.
>
> Explain how a single RNN processes both inputs without changing its parameter count and how it preserves earlier context when reaching the final word.

**Solution:**
The RNN unrolls to $4$ steps for Sentence A and $10$ steps for Sentence B while reusing the identical shared matrices $U$, $W$, and $V$ at every step, keeping total parameter count constant. Applying $h_t = f(W h_{t-1} + U x_t)$, early tokens in Sentence A (*"deposited"*, *"cash"*) are projected by $U$ and propagated through $h_2 \to h_3$ via $W$ so $h_4$ disambiguates *"bank"* financially. For Sentence B, the same recurrence propagates river-related context across $10$ steps without requiring fixed-length padding or truncation. $\blacksquare$

While unrolling yields a trainable directed acyclic graph, propagating gradients backward across long chains of shared matrix multiplications introduces severe linear-algebraic instabilities.

---

# 4.2 Training RNNs and Long Short-Term Memory (LSTM) Networks

## Backpropagation Through Time (BPTT)

**Backpropagation Through Time (BPTT)** applies the multivariable chain rule backward along the horizontally unrolled computational graph from step $T$ to step $1$.

### Unrolled Gradient Computation and Shared-Weight Accumulation

In the forward pass, the RNN computes $h_1, \dots, h_T$ and evaluates scalar loss $L$. Because the transition matrix $W$ (as well as $U$ and $V$) is shared across all steps $t = 1, \dots, T$, its total loss gradient sums the partial contributions from every time step:
$$
\frac{\partial L}{\partial W} = \sum_{t=1}^{T} \left( \frac{\partial L}{\partial W} \right)_t
$$

### Linear Memory Growth and Chain-Rule Complexity

Computing exact backward derivatives requires caching all intermediate hidden states $h_1, \dots, h_T$ during the forward pass. Full BPTT therefore incurs **$O(T)$ memory complexity**, growing linearly with sequence length $T$ and becoming prohibitive on multi-thousand-token sequences.

## Vanishing and Exploding Gradients

Repeatedly multiplying scalars illustrates exponential sensitivity: $2.0^{50} \approx 1.13 \times 10^{15}$ and $1.05^{100} \approx 131.5$ diverge, whereas $0.5^{50} \approx 8.9 \times 10^{-16}$ and $0.95^{100} \approx 0.0059$ collapse toward zero. Matrix products in BPTT exhibit the identical exponential behavior.

### Repeated Jacobian Multiplication and Spectral Radius Regimes

By the chain rule across the unrolled graph, the gradient reaching $h_1$ from the loss at step $T$ factors into a product of $T - 1$ step-wise **Jacobian matrices**:
$$
\frac{\partial L}{\partial h_1} = \frac{\partial L}{\partial h_T} \prod_{t=2}^{T} \frac{\partial h_t}{\partial h_{t-1}}
$$
Differentiating $h_t = f(W h_{t-1} + U x_t)$ shows each Jacobian $\frac{\partial h_t}{\partial h_{t-1}}$ scales directly with the shared transition matrix $W$ and the activation derivative $f'$ (for $\tanh$, $\tanh'(z) \le 1$, saturating near $0$ for large pre-activations). Consequently, the **spectral radius** $\rho(W)$—the largest absolute eigenvalue of $W$, governing its maximum directional stretching factor—dictates gradient stability across long horizons:

| Spectral Radius Regime | Gradient Behavior Over Time | Effect on Training |
| :--- | :--- | :--- |
| $\rho(W) > 1$ | **Exploding Gradients:** Exponential growth across backward steps. | Divergent parameter updates and numerical overflow (`NaN`). |
| $\rho(W) < 1$ | **Vanishing Gradients:** Exponential decay toward zero across backward steps. | Distant error signals vanish before reaching early states; early weights fail to learn long-range dependencies. |
| $\rho(W) \approx 1$ | **Stable Zone:** Bounded gradient norms. | Clean temporal propagation, though difficult to maintain in vanilla RNNs without specialized initialization or gating. |

![[dl_w04_vanishing_exploding_gradients.webp]]

### Short-Term Amnesia in Vanilla RNNs

Because $h_t$ is repeatedly transformed through $W$ and $f$ while backward gradients decay exponentially, vanilla RNNs suffer from **short-term amnesia**: empirically, gradient signals collapse so rapidly that vanilla RNNs lose effectiveness beyond roughly **$10$ time steps**.

## Stabilization and Optimization Techniques

Before modifying the recurrent cell itself, two training-time techniques address gradient explosion and memory cost.

### Gradient Clipping for Exploding Gradients

> [!abstract] Definition: Gradient Clipping
> Let $g$ be the parameter gradient vector, $\|g\|$ its Euclidean ($L_2$) norm, and $\tau > 0$ a maximum norm threshold (typically $1 \le \tau \le 5$). Whenever $\|g\| > \tau$, **gradient clipping** rescales $g$ as:
> $$
> g \leftarrow \frac{\tau}{\|g\|} g \quad \text{whenever } \|g\| > \tau
> $$

Because $\frac{\tau}{\|g\|} \in (0, 1)$ is a positive scalar, rescaling preserves the exact descent direction of $g$ while capping its norm at $\tau$, adding negligible computational overhead.

> [!warning] Scope of Gradient Clipping
> Gradient clipping arrests **exploding** gradients (`NaN` spikes) but **cannot recover vanishing gradients**. Eliminating exponential decay requires architectural gating (LSTMs/GRUs).

> [!example] Example: Stabilizing an Exploding Gradient Update with Norm Clipping
> Suppose at a training step during BPTT, the computed gradient vector is $g = [30,\; 40]^\top$, and the clipping threshold is set to $\tau = 5$. Determine whether clipping is triggered, compute the clipped gradient vector $g_{\text{clipped}}$, and verify that the gradient direction is preserved while its magnitude is capped.

**Solution:**
Compute the $L_2$ norm of $g$:
$$
\|g\| = \sqrt{30^2 + 40^2} = \sqrt{900 + 1600} = \sqrt{2500} = 50
$$
Since $\|g\| = 50 > \tau = 5$, clipping is triggered:
$$
\begin{aligned}
g_{\text{clipped}} &= \frac{\tau}{\|g\|} g \\
&= \frac{5}{50} \begin{bmatrix} 30 \\ 40 \end{bmatrix} = 0.1 \begin{bmatrix} 30 \\ 40 \end{bmatrix} = \begin{bmatrix} 3 \\ 4 \end{bmatrix}
\end{aligned}
$$
Verifying magnitude and direction: $\|g_{\text{clipped}}\| = \sqrt{3^2 + 4^2} = 5 = \tau$, and the component ratio $3 : 4 = 30 : 40$ is unchanged. $\blacksquare$

### Truncated BPTT: Memory, Speed, and Overfitting Trade-Offs

> [!abstract] Definition: Truncated Backpropagation Through Time (Truncated BPTT)
> In **Truncated BPTT**, the forward pass runs across the full sequence (carrying hidden states forward), while backpropagation is truncated after a fixed window of $k$ steps (typically $20 \le k \le 200$).

Truncated BPTT lowers memory complexity from $O(T)$ to $O(k)$ and accelerates training, trading away parameter updates driven by dependencies longer than $k$ steps.

> [!note] Practical Benefits of Truncated BPTT
> 1. **Eliminating Futile Long-Horizon Compute in Vanilla RNNs:** Avoids backpropagating through steps where vanilla gradients have already decayed to zero.
> 2. **Mitigating Overfitting in High-Capacity Models (LSTMs):** Limiting backpropagation horizon acts as a regularizer preventing high-capacity LSTMs from memorizing long training sequences (simpler GRUs generally require less truncation for overfitting control).

Because neither clipping nor truncation prevents multiplicative decay inside $h_t$, resolving vanishing gradients required redesigning the cell around an **additive memory path**—the temporal analogue of ResNet's additive skip connections (Week 3).

## Long Short-Term Memory (LSTM) Networks

Introduced by Hochreiter and Schmidhuber ($1997$), the **Long Short-Term Memory (LSTM)** cell decouples long-term archival storage from step-by-step working transformations.

### The Cell State: A Protected Memory Highway

> [!abstract] Definition: LSTM Cell State ($C_t$)
> The **cell state** $C_t$ is a dedicated long-term memory pathway running across all time steps ($C_{t-1} \to C_t$). Rather than undergoing nonlinear matrix multiplication at every step, $C_t$ is modified solely via element-wise gating and addition, preserving information across hundreds of time steps.

The LSTM separates two state vectors:
- **Cell State ($C_t$):** Long-term persistent memory updated linearly via controlled gating.
- **Hidden State ($h_t$):** Short-term working state selectively read out from $C_t$ for current predictions and next-step gate inputs.

### The Three Gating Mechanisms: Forget, Input, and Output Gates

Each **gate** is a learnable layer with a **sigmoid ($\sigma$)** activation outputting values in $(0, 1)$ per memory coordinate ($0$ blocks/erases; $1$ retains/passes). Every gate inspects the concatenation of $h_{t-1}$ and $x_t$:

1. **Forget Gate ($f_t$):** Sigmoid layer determining which components of $C_{t-1}$ to erase ($f_t \approx 0$, e.g., clearing a prior sentence's subject gender) vs. retain ($f_t \approx 1$).
2. **Input Gate ($i_t$) and Candidate Cell State ($\tilde{C}_t$):** Parallel write mechanism:
   - $\tilde{C}_t \in (-1, 1)$ ($\tanh$ layer) proposes signed candidate updates.
   - $i_t \in (0, 1)$ (sigmoid layer) filters which candidate coordinates are written to memory.
3. **Output Gate ($o_t$):** Sigmoid layer filtering $\tanh(C_t) \in (-1, 1)$ element-wise to expose only contextually relevant features as $h_t$.

| LSTM Component | Activation Function | Functional Role |
| :--- | :--- | :--- |
| **Forget Gate ($f_t$)** | Sigmoid ($\sigma \in (0, 1)$) | Controls how much of the previous cell state $C_{t-1}$ to retain ($1$) vs. erase ($0$). |
| **Input Gate ($i_t$)** | Sigmoid ($\sigma \in (0, 1)$) | Controls how much of the new candidate information $\tilde{C}_t$ to write into memory. |
| **Candidate State ($\tilde{C}_t$)** | $\tanh \in (-1, 1)$ | Proposes new candidate memory values derived from $x_t$ and $h_{t-1}$. |
| **Output Gate ($o_t$)** | Sigmoid ($\sigma \in (0, 1)$) | Controls how much of the normalized cell state $\tanh(C_t)$ to expose as the hidden state $h_t$. |

### Additive Cell-State Updates and Gradient Stability

Gates modulate state vectors via the **Hadamard (element-wise) product** $\odot$ (e.g., for $C_{t-1} = [5.0, 3.0]^\top$ and $f_t = [0.9, 0.0]^\top$, $f_t \odot C_{t-1} = [4.5, 0.0]^\top$).

> [!theorem] LSTM Cell State and Hidden State Update Equations
> At each time step $t$, the LSTM updates its cell state $C_t$ and hidden state $h_t$ via:
> $$
> \begin{aligned}
> C_t &= f_t \odot C_{t-1} + i_t \odot \tilde{C}_t \\
> h_t &= o_t \odot \tanh(C_t)
> \end{aligned}
> $$
> where $\odot$ denotes the Hadamard product, $f_t$ is the forget gate, $i_t$ is the input gate, $\tilde{C}_t$ is the candidate cell state, and $o_t$ is the output gate.

The **addition operator ($+$)** in $C_t = f_t \odot C_{t-1} + i_t \odot \tilde{C}_t$ resolves vanishing gradients: unlike a vanilla RNN where $h_{t-1}$ is repeatedly multiplied by $W$ and compressed by $\tanh$, $C_{t-1}$ is only scaled element-wise by $f_t$ and added to $i_t \odot \tilde{C}_t$. During backpropagation, the direct gradient path $\frac{\partial C_t}{\partial C_{t-1}}$ scales primarily by $f_t$ (analogous to ResNet's additive shortcut), allowing gradients to propagate over hundreds of steps without exponential decay whenever $f_t \approx 1$.

<video src="dl_w04_lstm_cell_highway.webm" autoplay loop muted playsinline></video>

### Strengths, Computational Complexity, and Use Cases

LSTMs stabilized training across NLP, speech recognition, and time-series forecasting (commonly paired with gradient clipping and truncated BPTT). However, computing $f_t$, $i_t$, $\tilde{C}_t$, and $o_t$ requires **four internal weight transformations per step**—roughly $4\times$ the parameters of a vanilla RNN of equal hidden width—increasing compute cost and overfitting risk without regularization (such as dropout). This parameter overhead motivated leaner gated cells, bidirectional context, and attention-based sequence-to-sequence models.

---

# 4.3 Advanced RNN Architectures and Sequence-to-Sequence Models

## Gated Recurrent Units (GRUs)

### Simplifying the LSTM: Eliminating the Separate Cell State

Introduced by Cho et al. ($2014$), the **Gated Recurrent Unit (GRU)** preserves the LSTM's additive gradient path while reducing complexity by:

1. **Unifying Memory:** Eliminating the separate cell state $C_t$ and routing all memory through a single hidden state $h_t$.
2. **Reducing Gates:** Replacing the LSTM's three gates plus candidate ($4$ transformations) with **two sigmoid gates** plus a candidate state ($3$ transformations).

### Update Gate, Reset Gate, and Candidate State Mechanics

At step $t$, the GRU computes:

1. **Reset Gate ($r_t \in (0, 1)$):** Sigmoid gate scaling how much of $h_{t-1}$ influences the candidate state (pushing $r_t \to 0$ drops irrelevant prior context before forming $\tilde{h}_t$).
2. **Candidate Hidden State ($\tilde{h}_t \in (-1, 1)$):** $\tanh$-activated proposal combining $x_t$ and the reset-gated $r_t \odot h_{t-1}$.
3. **Update Gate ($z_t \in (0, 1)$):** Sigmoid gate merging the roles of the LSTM's forget and input gates, controlling the balance between retaining $h_{t-1}$ ($z_t \approx 1$) and overwriting with $\tilde{h}_t$ ($z_t \approx 0$).

> [!theorem] GRU Hidden State Linear Interpolation Update
> Given update gate $z_t \in (0, 1)$, the GRU computes $h_t$ by element-wise linear interpolation between $h_{t-1}$ and $\tilde{h}_t$:
> $$
> h_t = z_t \odot h_{t-1} + (1 - z_t) \odot \tilde{h}_t
> $$

When $z_t \approx 1$, this additive update transmits gradients across $h_t \to h_{t-1}$ without repeated nonlinear squashing. Without a separate cell state or output gate, GRUs use roughly **$25\%$ fewer parameters** than matched LSTMs and train faster with comparable accuracy.

### Comparing Vanilla RNN, LSTM, and GRU

| Feature | Vanilla RNN | LSTM | GRU |
| :--- | :--- | :--- | :--- |
| **Memory Representation** | Single hidden state $h_t$ | Separate cell state $C_t$ + hidden state $h_t$ | Single unified hidden state $h_t$ |
| **Number of Gates** | None ($0$) | $3$ gates (Forget $f_t$, Input $i_t$, Output $o_t$) + Candidate $\tilde{C}_t$ ($4$ transformations) | $2$ gates (Update $z_t$, Reset $r_t$) + Candidate $\tilde{h}_t$ ($3$ transformations) |
| **Long-Term Gradient Flow** | Suffers from vanishing/exploding gradients (loses effectiveness past $\sim 10$ steps) | Stabilized via additive cell-state updates ($C_t = f_t \odot C_{t-1} + i_t \odot \tilde{C}_t$) | Stabilized via additive linear interpolation ($h_t = z_t \odot h_{t-1} + (1 - z_t) \odot \tilde{h}_t$) |
| **Parameter Count & Speed** | Lowest parameter count; fastest per step | Highest parameter count; computationally heavier; higher overfitting risk | Fewer parameters than LSTM; faster training; comparable memory performance |
| **Typical Production Role** | Pedagogical baseline; very short sequences | Complex NLP, speech recognition, time-series forecasting | Efficient large-scale NLP, speech, and encoder backbones (especially BiGRU) |

![[dl_w04_gru_cell_comparison.webp]]

## Bidirectional Recurrent Architectures

### Capturing Past and Future Context Simultaneously

Unidirectional RNNs scan strictly left-to-right ($t = 1 \to T$), conditioning $h_t$ only on past tokens $x_1, \dots, x_t$ without access to future tokens $x_{t+1}, \dots, x_T$.

> [!abstract] Definition: Bidirectional RNN (BiRNN)
> A **Bidirectional RNN** runs two independent recurrent layers over the input sequence simultaneously:
> - A **Forward Pass** scanning $t = 1 \to T$ (left context).
> - A **Backward Pass** scanning $t = T \to 1$ (right context).
>
> At each position $t$, the output combines (typically concatenates) the forward and backward hidden states, encoding full-sequence context.

Applying this two-pass wrapper to RNN, LSTM, or GRU cells yields **BiRNN**, **BiLSTM**, and **BiGRU**.

> [!example] Example: Contextual Disambiguation with a Bidirectional Architecture
> Consider the sentence: *"The bank was muddy."*
>
> Explain why a unidirectional left-to-right RNN struggles to disambiguate the token *"bank"* at step $t = 2$, and describe how a Bidirectional RNN resolves the ambiguity.

**Solution:**
In a unidirectional left-to-right RNN, at $t = 2$ ($x_2 =$ *"bank"*), $h_2$ depends solely on *"The"* and *"bank"*. Because the disambiguating token *"muddy"* arrives at $t = 4$, the model has no signal at $t = 2$ to distinguish a financial institution from a riverbank. In a Bidirectional RNN, the forward state at $t = 2$ captures *"The bank"*, while the backward state propagates from $t = 4$ (*"muddy"*) through $t = 3$ (*"was"*) to $t = 2$. Concatenating both states provides full left-and-right context at $t = 2$, resolving *"bank"* as a riverbank. $\blacksquare$

### Bidirectional GRUs (BiGRUs), Real-World Applications, and Streaming Limitations

**BiGRUs** combine bidirectional context with compact parameter count and are widely deployed in:
- **Machine Translation:** Encoding full source-sentence context prior to decoding.
- **Named Entity Recognition (NER):** Locating and classifying entity spans (persons, organizations, locations) using bidirectional boundary context (e.g., disambiguating *"Washington"*).
- **Speech Recognition:** Conditioning phoneme classification on preceding and following acoustic frames.

> [!warning] Fundamental Constraint: No Real-Time Streaming
> Because the backward pass initializes at $x_T$, bidirectional models are **non-causal** and require the complete input sequence before computing outputs—ruling them out for real-time low-latency streaming (live transcription or causal forecasting).

While bidirectional models handle aligned token-level tagging, tasks with distinct input and output lengths and word orders (e.g., translation) require decoupling encoding from decoding.

## Sequence-to-Sequence (Seq2Seq) Encoder-Decoder Models

> [!note] Overloaded Term: "Encoder-Decoder"
> In Week 3 (U-Net), the encoder–decoder operated *spatially* (downsampling 2D pixels to a bottleneck and upsampling to a pixel mask). In Seq2Seq modeling, **Encoder–Decoder** operates *temporally*: an encoder compresses a variable-length source sequence ($T_x$) into latent representations, and a decoder generates a target sequence of independent length ($T_y$).

### The Encoder-Decoder Framework and Autoregressive Generation

A vanilla Seq2Seq architecture pairs two recurrent networks:

1. **Encoder RNN:** Processes source tokens $x_1, \dots, x_{T_x}$; its **final hidden state** serves as a single fixed-size **Context Vector** summarizing the entire source sequence.
2. **Decoder RNN:** Initializes from the context vector and generates the target sequence **autoregressively**—at inference, each predicted token at step $t - 1$ becomes the input at step $t$ until an **end-of-sequence (`<EOS>`)** token is emitted. *(During training, decoders typically use **teacher forcing**: feeding ground-truth target tokens at each step rather than model predictions to stabilize optimization, as implemented in Section 4.5.)*

### The Fixed-Length Compression Bottleneck

> [!warning] The Fixed-Length Compression Bottleneck
> Vanilla Seq2Seq forces the encoder to compress all syntactic, semantic, and relational information from an arbitrarily long source sequence into a **single fixed-size context vector**, discarding intermediate hidden states.

As source length grows, early tokens are overwritten in that fixed capacity; empirically, vanilla Seq2Seq translation quality degrades sharply beyond roughly **$20$ tokens**.

## The Attention Mechanism and the Road to Transformers

### Human Translation Intuition and Dynamic Context Vectors

Rather than compressing the entire source into one static terminal vector, **Bahdanau Attention** (Bahdanau, Cho, and Bengio, $2015$) retains **all** encoder hidden states $h_1, \dots, h_{T_x}$ and computes a tailored **dynamic context vector** $c_t$ at every decoding step $t$.

> [!note] Overloaded Term: "Attention"
> Here **attention** denotes **encoder–decoder alignment** (cross-attention) between a recurrent decoder state and encoder states. Week 5 generalizes this into **self-attention** within a single sequence without recurrence.

### Three-Step Mathematical Mechanics of Attention

At decoding step $t$ with decoder hidden state $s_t$, attention computes $c_t$ in three steps:

1. **Alignment Scores ($e_{t,i}$):** A small learnable network scores compatibility between decoder state $s_t$ and every encoder state $h_i$ ($i = 1, \dots, T_x$), producing unbounded real-valued scores $e_{t,i}$.
2. **Softmax Normalization ($\alpha_{t,i}$):** Softmax converts raw scores into normalized attention weights $\alpha_{t,i} \in (0, 1)$ summing to $1$:
   $$
   \alpha_{t,i} = \frac{\exp(e_{t,i})}{\sum_{j=1}^{T_x} \exp(e_{t,j})}, \qquad \sum_{i=1}^{T_x} \alpha_{t,i} = 1
   $$
3. **Dynamic Context Vector ($c_t$):** Weighted sum of encoder hidden states:
   $$
   c_t = \sum_{i=1}^{T_x} \alpha_{t,i} h_i
   $$

For example, in a $4$-word source sentence where the relevant verb sits at $i = 3$, weights such as $\alpha_{t,3} = 0.85$ and $0.05$ on $i \in \{1, 2, 4\}$ focus $c_t$ predominantly on $h_3$; at step $t + 1$, updated $s_{t+1}$ shifts the weights dynamically, eliminating the $20$-token compression cliff.

![[dl_w04_seq2seq_bahdanau_attention.webp]]

### End-to-End Differentiability and Why Attention Led to Transformers

Alignment scoring, Softmax, and weighted summation are **smoothly differentiable**, enabling end-to-end learning of source–target alignment via backpropagation without manual word-alignment labels. However, even with attention, recurrent encoders and decoders remain bound to **strict sequential processing** ($h_t$ must wait for $h_{t-1}$), preventing token-level GPU parallelization and motivating pure attention architectures (**Transformers**, Week 5).

---

# 4.4 Applications of Recurrent Neural Networks

## Core Production Configurations

Reusing shared matrices $W, U, V$ and hidden state $h_t$, production systems select input–output wiring by task:

| Application Domain | RNN Configuration | Input-Output Pattern | Representative Use Cases |
| :--- | :--- | :--- | :--- |
| **Sentiment Analysis** | Many-to-One (Seq2Vec) | Processes entire token sequence; emits one classification prediction from the final hidden state. | Product reviews, social media tweets, customer support ticket triage. |
| **Text Generation** | Many-to-Many (Autoregressive) | Feeds seed tokens in and feeds each predicted token back as the next input. | Mobile autocomplete engines, conversational chatbots, code generation assistants. |
| **Time-Series Forecasting** | Many-to-Many / Sequential | Models historical numerical trajectories to forecast future values over time. | Financial stock forecasting, hourly power grid load prediction, climate & temperature modelling. |

## Sentiment Analysis (Many-to-One)

**Sentiment Analysis** assigns a polarity label (positive, negative, neutral) to variable-length text. Tokenized inputs update $h_t$ step by step—capturing negations (*"not"*) and modifiers (*"very"*)—with no intermediate outputs; only the terminal state $h_T$ passes to a linear classification head and Softmax/sigmoid layer.

> [!example] Example: Many-to-One Sentiment Classification
> Trace how a Many-to-One RNN processes the four-word movie review *"the film was great"* to produce a sentiment prediction.

**Solution:**
The sequence is tokenized into $T = 4$ inputs: $x_1 =$ *"the"*, $x_2 =$ *"film"*, $x_3 =$ *"was"*, $x_4 =$ *"great"*.
1. Steps $t = 1, 2, 3$ update $h_1 \to h_2 \to h_3$ via shared weights without emitting predictions.
2. Step $t = 4$ combines *"great"* with $h_3$ to produce terminal state $h_4$.
3. Only $h_4$ enters the classification head, predicting **Positive** (confidence $0.92$). $\blacksquare$

## Text Generation (Many-to-Many Autoregressive)

**Text Generation** trains a Many-to-Many network on **next-token prediction** across every step $t$. At inference, generation runs **autoregressively**: a seed prompt initializes $h_t$, a token is sampled from the predicted vocabulary distribution, and that token is fed back as the next input (powering autocomplete, chatbots, and code assistants).

> [!example] Example: Autoregressive Next-Token Text Generation
> Trace how an autoregressive Many-to-Many RNN generates text starting from the seed prompt *"once upon a"*.

**Solution:**
Processing the seed tokens primes the hidden state sequentially:
1. Input *"once"* predicts *"upon"*.
2. Input *"upon"* (with updated $h_t$) predicts *"a"*.
3. Input *"a"* predicts *"time"*, yielding *"once upon a time"*.

Each predicted output becomes the next step's input while shared weights and $h_t$ maintain contextual continuity. $\blacksquare$

## Time-Series Forecasting

In **Time-Series Forecasting**, inputs $x_t$ are continuous real-valued measurements (scalars or vectors) sampled at regular intervals, tracking momentum, seasonality, and trends in **finance** (asset price trajectories), **utility management** (hourly power-grid load forecasting), and **meteorology** (temperature and climate modeling).

## Deploying Gated Architectures in Production

Because vanilla RNNs degrade past $\sim 10$ steps, production pipelines substitute **LSTMs** (when maximum long-range memory fidelity is required) or **GRUs** (when leaner two-gate compute and faster training with comparable accuracy are preferred), using the same sequence-in/state-out interface.

---

# 4.5 Experiential Learning: Character-Level LSTM Text Generation in PyTorch

## Situation, Objectives, and Environment Setup

### Pipeline Objectives and Architecture Overview

The Module 4 practical (`Module_4_EL_.ipynb`) implements an end-to-end **self-supervised** (labels derived automatically from unlabeled text) **Character-Level LSTM** in PyTorch across six stages:

1. **Load and inspect** a Shakespeare corpus with an embedded fallback dataset.
2. **Build a character-level vocabulary** and encode text into a 1D `torch.long` tensor.
3. **Construct sliding-window training pairs** (`CharDataset`, target shifted right by $1$) batched via `DataLoader`.
4. **Implement a $2$-layer `CharLSTM`** (`Embedding -> LSTM -> Linear` with inter-layer dropout).
5. **Train** with Cross-Entropy loss, Adam, and norm gradient clipping.
6. **Generate text autoregressively** with temperature scaling and **save** the checkpoint (`char_lstm.pt`).

### Environment Verification, Seeding, and Device Configuration

Random seeds (`SEED = 42`) are fixed across `random`, NumPy, and PyTorch for reproducibility, and device availability is detected:

```python
import os, math, random
import numpy as np
import torch
import torch.nn as nn

SEED = 42
random.seed(SEED); np.random.seed(SEED); torch.manual_seed(SEED)

device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
print("PyTorch:", torch.__version__, "| device:", device)
```

Execution output: `PyTorch: 2.11.0+cpu | device: cpu`.

## Data Loading, Vocabulary Construction, and Sequence Preparation

### Corpus Loading and Fallback Strategy

`load_csv_text` checks local paths and a remote Amazon SageMaker S3 URI for `Shakespeare_data.csv`, falling back to `SAMPLE_FALLBACK` (*Coriolanus* excerpt repeated $40\times$) if unreachable:

```python
import os
import pandas as pd

SAMPLE_FALLBACK = """
First Citizen:
Before we proceed any further, hear me speak.

All:
Speak, speak.
""" * 40


def load_csv_text(column_name="Lines"):
    csv_candidates = [
        "Shakespeare_data.csv",
        "data/Shakespeare_data.csv",
        "s3://amazon-sagemaker-540659180896-eu-north-1-b8vaiydi1i5zwz/shared/Shakespeare_data.csv",
    ]

    for path in csv_candidates:
        try:
            df = pd.read_csv(path)
            print(f"Loaded dataset from: {path}")

            # Extract specified column or join all text columns
            if column_name in df.columns:
                return "\n".join(df[column_name].dropna().astype(str))
            else:
                return "\n".join(
                    df.select_dtypes(include="object")
                    .fillna("")
                    .values.flatten()
                )
        except Exception:
            continue

    print(
        "CSV dataset not found or unreadable — using built-in fallback sample."
    )
    return SAMPLE_FALLBACK


text = load_csv_text()
print(f"Total characters: {len(text):,}")
print("--- preview ---")
print(text[:250])
```

Loading from S3 yielded **$7{,}881{,}227$ total characters**. Because the CSV lacked a `"Lines"` column, the `else` branch flattened all `object` columns (play title, act.scene.line reference, speaker, and dialogue):

```text
Henry IV


ACT I
Henry IV


SCENE I. London. The palace.
Henry IV


Enter KING HENRY, LORD JOHN OF LANCASTER, the EARL of WESTMORELAND, SIR WALTER BLUNT, and others
Henry IV
1.1.1
KING HENRY IV
So shaken as we are, so wan with care,
Henry IV
1.1.2
KI
```

### Character-Level Vocabulary and Tensor Encoding

Character-level tokenization yields a compact vocabulary ($V = 77$ unique characters, avoiding out-of-vocabulary words and capturing spelling and formatting) at the cost of longer sequence lengths (requiring LSTM memory). Sequences are stored as `torch.long` ($64$-bit integers, required by `nn.Embedding` and `nn.CrossEntropyLoss`):

```python
chars = sorted(set(text))
vocab_size = len(chars)
stoi = {ch: i for i, ch in enumerate(chars)}   # char -> index
itos = {i: ch for ch, i in stoi.items()}       # index -> char

encode = lambda s: [stoi[c] for c in s]
decode = lambda l: "".join(itos[i] for i in l)

data = torch.tensor(encode(text), dtype=torch.long)
print(f"Vocabulary size: {vocab_size}")
print(f"Encoded data shape: {tuple(data.shape)}")
print("Sample encode/decode:", encode("First")[:5], "->", decode(encode("First")))
```

Observed output: `Vocabulary size: 77`, `Encoded data shape: (7881227,)`, `"First" -> [28, 59, 68, 69, 70] -> First`.

### Sliding-Window Dataset and PyTorch DataLoader

`CharDataset` slices overlapping windows of length $T = \text{SEQ\_LEN} = 100$: input $X = \text{data}[i : i + T]$ and shifted target $Y = \text{data}[i + 1 : i + T + 1]$, applying **teacher forcing** across all $100$ positions per window.

```python
from torch.utils.data import Dataset, DataLoader

SEQ_LEN = 100   # characters per training sample

class CharDataset(Dataset):
    def __init__(self, data, seq_len):
        self.data = data
        self.seq_len = seq_len
    def __len__(self):
        return len(self.data) - self.seq_len
    def __getitem__(self, idx):
        x = self.data[idx : idx + self.seq_len]
        y = self.data[idx + 1 : idx + self.seq_len + 1]  # shifted by one
        return x, y

dataset = CharDataset(data, SEQ_LEN)
loader = DataLoader(dataset, batch_size=64, shuffle=True, drop_last=True)
print(f"Training samples: {len(dataset):,} | batches/epoch: {len(loader):,}")

xb, yb = next(iter(loader))
print("Input batch:", tuple(xb.shape), "| Target batch:", tuple(yb.shape))
```

This yields `len(data) - SEQ_LEN` $= 7{,}881{,}127$ windows and $123{,}142$ batches per epoch (`batch_size=64`, `shuffle=True`, `drop_last=True` to drop incomplete trailing batches), with `xb` and `yb` shaped `(64, 100)`.

## Character-Level LSTM Architecture and Regularization

### Layer Design, Hyperparameters, and Trainable Parameters

```python
class CharLSTM(nn.Module):
    def __init__(self, vocab_size, embed_dim=128, hidden_dim=256,
                 num_layers=2, dropout=0.2):
        super().__init__()
        self.embed = nn.Embedding(vocab_size, embed_dim)
        self.lstm = nn.LSTM(embed_dim, hidden_dim, num_layers=num_layers,
                            batch_first=True,
                            dropout=dropout if num_layers > 1 else 0.0)
        self.fc = nn.Linear(hidden_dim, vocab_size)

    def forward(self, x, hidden=None):
        # x: (batch, seq_len)
        emb = self.embed(x)                     # (batch, seq_len, embed_dim)
        out, hidden = self.lstm(emb, hidden)    # (batch, seq_len, hidden_dim)
        logits = self.fc(out)                   # (batch, seq_len, vocab_size)
        return logits, hidden

model = CharLSTM(vocab_size).to(device)
n_params = sum(p.numel() for p in model.parameters())
print(model)
print(f"Trainable parameters: {n_params:,}")
```

Using `(B, T, H)` convention via `batch_first=True`, `dropout=dropout if num_layers > 1 else 0.0` avoids PyTorch warnings when `num_layers == 1` (since LSTM dropout applies *between* stacked layers). When `hidden=None`, $(h_0, c_0)$ default to zeros; `self.lstm` returns top-layer outputs `(B, T, 256)` and final tuple `(h_n, c_n)`. Total parameter count is **$951{,}245$ trainable parameters** (vs. non-trainable frozen parameters/buffers), dominated by the $4$ internal gate matrices per LSTM layer.

| Layer | PyTorch Module | Input Shape | Output Shape | Key Hyperparameters |
| :--- | :--- | :--- | :--- | :--- |
| **Embedding** | `nn.Embedding(77, 128)` | `(B, T)` | `(B, T, 128)` | $V = 77$, $d_{\text{embed}} = 128$ |
| **LSTM Backbone** | `nn.LSTM(128, 256, num_layers=2, batch_first=True, dropout=0.2)` | `(B, T, 128)` | `(B, T, 256)` + `(h_n, c_n)` | $d_{\text{hidden}} = 256$, $L = 2$, $p_{\text{drop}} = 0.2$ |
| **Linear Head** | `nn.Linear(256, 77, bias=True)` | `(B, T, 256)` | `(B, T, 77)` | Maps hidden states to $77$ logits |

### Dropout and Long-Term Memory in LSTMs

> [!note] Does Dropout Destroy Long-Term Memory in an LSTM?
> **No.** Dropout (`p = 0.2` between LSTM layers) acts purely as a stochastic per-step mask during training, not permanent deletion of weights or memory pathways. Neurons masked at one step remain active at others, preventing co-adaptation while preserving long-term memory capacity.

## Training Loop, Loss Progression, and Autoregressive Inference

### Optimization Setup, Gradient Clipping, and Loss Convergence

Key training idioms:
1. **State Handling:** `logits, _ = model(xb)` resets hidden states per shuffled independent window (`shuffle=True`). In stateful streaming across contiguous batches, states must be detached (`tuple(h.detach() for h in hidden)`) to enforce Truncated BPTT.
2. **Flattening for Cross-Entropy:** `nn.CrossEntropyLoss()` expects `(N, C)` logits and `(N,)` targets, so `(B, T, V)` and `(B, T)` are reshaped to `(6400, 77)` and `(6400,)`.
3. **In-Place Gradient Clipping:** `torch.nn.utils.clip_grad_norm_(model.parameters(), 5.0)` enforces $g \leftarrow \frac{\tau}{\|g\|} g$ ($\tau = 5.0$) before `optimizer.step()`.
4. **Training Mode:** `model.train()` activates inter-layer dropout.

| Training Hyperparameter | Value in Lab | Purpose |
| :--- | :--- | :--- |
| Sequence Length ($T$) | $100$ | Context window per sample |
| Batch Size ($B$) | $64$ | Mini-batch size ($6{,}400$ token targets/batch) |
| Loss Function | `nn.CrossEntropyLoss()` | Multi-class next-character negative log-likelihood |
| Optimizer & Learning Rate ($\eta$) | Adam, $\eta = 3 \times 10^{-3}$ | Adaptive per-parameter gradient updates |
| Gradient Clipping Threshold ($\tau$) | $5.0$ | Prevents exploding gradients during BPTT |
| Epochs / Max Batches per Epoch | $3$ epochs / $200$ batches | Fast CPU demo cap (set `MAX_BATCHES = None` for full epochs) |

```python
criterion = nn.CrossEntropyLoss()
optimizer = torch.optim.Adam(model.parameters(), lr=3e-3)

EPOCHS = 3
MAX_BATCHES = 200   # cap batches/epoch for a fast demo; set to None to use all

model.train()
for epoch in range(1, EPOCHS + 1):
    running, count = 0.0, 0
    for i, (xb, yb) in enumerate(loader):
        if MAX_BATCHES is not None and i >= MAX_BATCHES:
            break
        xb, yb = xb.to(device), yb.to(device)

        optimizer.zero_grad()
        logits, _ = model(xb)                                  # (B, T, V)
        loss = criterion(logits.reshape(-1, vocab_size),       # (B*T, V)
                         yb.reshape(-1))                        # (B*T,)
        loss.backward()
        torch.nn.utils.clip_grad_norm_(model.parameters(), 5.0)
        optimizer.step()

        running += loss.item(); count += 1
        if i % 50 == 0:
            print(f"epoch {epoch} | batch {i:4d} | loss {loss.item():.4f}")
    print(f"== epoch {epoch} done | avg loss {running/max(count,1):.4f} ==")
```

| Epoch | Batch $0$ Loss | Batch $50$ Loss | Batch $100$ Loss | Batch $150$ Loss | Epoch Average Loss |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **Epoch 1** | $4.3465$ | $2.2199$ | $1.7561$ | $1.5090$ | **$1.9887$** |
| **Epoch 2** | $1.4490$ | $1.4009$ | $1.3259$ | $1.2553$ | **$1.3414$** |
| **Epoch 3** | $1.2550$ | $1.2874$ | $1.2554$ | $1.2206$ | **$1.2415$** |

The initial Batch $0$ loss ($4.3465$) matches the uniform random baseline $-\ln(1 / 77) = \ln(77) \approx 4.3438$, and average epoch loss falls steadily from $1.9887 \to 1.3414 \to 1.2415$.

### Temperature-Controlled Autoregressive Text Generation

Under `model.eval()` and `@torch.no_grad()`, `generate` warms up `(h_n, c_n)` on the seed string, steps one character at a time (`last = x[:, -1:]` preserving 2D shape `(1, 1)`), divides logits $z_i$ by **sampling temperature $T > 0$**, and samples via `torch.multinomial`:
$$
p_i = \frac{\exp(z_i / T)}{\sum_{j=1}^{V} \exp(z_j / T)}
$$
For logits $[2.0, 1.0]$, $T = 0.5$ scales them to $[4.0, 2.0]$ (Softmax $[0.88, 0.12]$), whereas $T = 2.0$ yields $[1.0, 0.5]$ (Softmax $[0.62, 0.38]$).

> [!note] Overloaded Symbol and Term: "Temperature" ($T$)
> **Sampling temperature $T$** is an inference-time decoding hyperparameter (never a learned parameter). Note the symbol collision: $T$ denotes **sequence length** in BPTT/tensor shapes and **temperature** inside Softmax sampling.

```python
@torch.no_grad()
def generate(model, seed="First Citizen:\n", length=400, temperature=0.8):
    model.eval()
    idxs = encode(seed)
    x = torch.tensor([idxs], dtype=torch.long, device=device)

    # warm up the hidden state on the seed
    logits, hidden = model(x)
    out = list(seed)
    last = x[:, -1:]  # last character

    for _ in range(length):
        logits, hidden = model(last, hidden)
        logits = logits[:, -1, :] / temperature
        probs = torch.softmax(logits, dim=-1)
        nxt = torch.multinomial(probs, num_samples=1)  # sample
        out.append(itos[nxt.item()])
        last = nxt
    return "".join(out)

print("----- temperature = 0.5 (conservative) -----")
print(generate(model, temperature=0.5, length=300))
print("\n----- temperature = 1.0 (creative) -----")
print(generate(model, temperature=1.0, length=300))
```

> [!abstract] Definition: Sampling Temperature
> **Temperature** ($T > 0$) is an inference-time decoding hyperparameter scaling logits prior to Softmax:
> - **Low $T$** (e.g., $0.1$–$0.5$): Sharpens probability mass onto top logits, yielding conservative, structured, and potentially repetitive output.
> - **High $T$** (e.g., $\ge 1.0$): Flattens the distribution, increasing lexical diversity and creativity at the risk of spelling/grammatical errors.

| Setting | Actual Generated Excerpt (Notebook Output) | Qualitative Behavior |
| :--- | :--- | :--- |
| **$T = 0.5$ (Conservative)** | `The Tempest` / `1.2.362` / `POMPEY` / `The recelvest the mind, where is a prince,` / `Titus Andronicus` / `5.2.102` / `MARCUS ANDRONICUS` / `Why, who will not not be I would propersanders and traitor` / `Twelfth Night` / `1.3.224` / `SICINIUS` / `Alas the nature to be heart for the better.` | Faithfully reproduces play-title, act.scene.line, speaker, and dialogue structure with mostly real English words, though occasional repetition (`not not`) and invented spellings (`propersanders`) appear. |
| **$T = 1.0$ (Creative)** | `Must and Lost` / `3.1.74` / `Second Gentleman` / `your concuse of them love, wherefore therefore, no anights` / `Richard III` / `4.2.218` / `KING RICHARD II` / `That sake the blinding the brother, when thy vow you:` / `A Winters Tale` / `1.3.162` / `CHARMIAN` / `Sir--What thou do. more for these wish, what how, lew brother dow` | Produces bolder, varied Shakespearean phrasing (`wherefore therefore`, `when thy vow you:`) and imaginative play titles (`Must and Lost`), with higher spelling noise (`concuse`, `anights`, `lew`). |

> [!example] Example: Effect of Temperature on Character-Level Text Generation
> After training the `CharLSTM` model on the Shakespeare corpus, you invoke the generation function twice on the same seed prompt: once with a low temperature (e.g., $T = 0.1$ or $T = 0.5$) and once with a higher temperature near $T = 1.0$. Compare the qualitative behavior of the two outputs.

**Solution:**
Dividing logits by $T \in [0.1, 0.5]$ amplifies gaps between leading logits and lower-ranked alternatives, concentrating Softmax mass on high-probability characters. This produces structurally clean, conservative continuations (valid play titles, act/scene indices, and standard vocabulary like *"Alas the nature to be heart for the better"* at $T = 0.5$, or repetitive loops near $T = 0.1$). At $T = 1.0$, unsharpened logits preserve probability mass across rarer choices, yielding higher lexical diversity and stylistic variety alongside increased spelling noise and grammatical drift. $\blacksquare$

## Model Persistence, Key Observations, and Practice Extensions

### Saving and Reloading Checkpoints

PyTorch checkpoints persist `model.state_dict()` (parameter-name-to-tensor mapping) alongside `stoi`, `itos`, and `config` rather than pickling class definitions; `map_location=device` ensures cross-device portability (GPU $\leftrightarrow$ CPU):

```python
# Save
torch.save({"model_state": model.state_dict(),
            "stoi": stoi, "itos": itos,
            "config": {"vocab_size": vocab_size}}, "char_lstm.pt")
print("Saved to char_lstm.pt")

# Reload example
# ckpt = torch.load("char_lstm.pt", map_location=device)
# model2 = CharLSTM(ckpt["config"]["vocab_size"]).to(device)
# model2.load_state_dict(ckpt["model_state"])
```

### Key Experimental Takeaways

> [!summary] Core Lessons from the Character-Level LSTM Lab
> 1. **Self-Supervised Framing:** Shifting text by one character yields $7.88\text{M}$ supervised next-token targets without manual labels.
> 2. **Emergent Structure:** Decreasing loss progresses from random characters $\to$ spacing $\to$ words $\to$ play headers, act.scene.line indices, and speaker formatting.
> 3. **Gated Memory:** LSTM gates sustain structure across $100$-character windows.
> 4. **Temperature Decoding:** $T$ trades off conservatism vs. diversity strictly at inference.
> 5. **Scale:** Fluency improves with larger corpora, wider/deeper layers, and full-epoch GPU runs (`MAX_BATCHES = None`).

### Required Practice Extensions: Model Evaluation and Architecture Benchmarking

> [!warning] Missing Production Step: Evaluate Before Saving
> The walkthrough omits held-out validation/test evaluation before saving `char_lstm.pt`. Production pipelines must compute validation Cross-Entropy loss or **perplexity** ($\exp(\text{Cross-Entropy Loss})$, measuring effective branching uncertainty—e.g., dropping loss from $4.34$ to $1.24$ reduces effective uniform choices from $e^{4.34} \approx 77$ to $e^{1.24} \approx 3.5$) on unseen text prior to deployment.

Two follow-up extensions apply this pipeline:
1. **Add Evaluation Metrics:** Split the corpus into train and held-out validation/test sets and evaluate loss/perplexity prior to saving `char_lstm.pt`.
2. **Benchmark Recurrent Architectures:** Train `nn.RNN` and `nn.GRU` on the same `CharDataset` and training loop, comparing loss convergence, speed, parameter counts, and sample quality against `nn.LSTM`.

Even with LSTM/GRU gating and encoder–decoder attention, recurrence remains bound to sequential step-by-step execution ($h_t$ waiting on $h_{t-1}$), preventing sequence-level GPU parallelization. **Week 5** removes recurrence completely in favor of parallel **self-attention** and the **Transformer**.

---

# Skeleton Index

## 4.1 Introduction to Sequence Modelling and RNN Architecture

### Why Sequential Data Demands Time-Aware Models

**The Sequential Nature of Real-World Data**
- Explain why static models fail on inherently sequential real-world domains, define tokens and embeddings in sequence modelling, and give concrete examples across text, speech/audio, time-series, and video.

**Three Fundamental Limitations of Feedforward Networks (MLPs)**
- State and explain the three structural limitations that prevent standard MLPs/ANNs from modelling sequential data effectively.

**The Structural Breakthrough: Feedback Loops and Memory**
- Define a Recurrent Neural Network (RNN) and explain how its feedback loop addresses the limitations of feedforward networks.

### Sequence Modelling Architectural Paradigms
- Compare Sequence-to-Vector (Seq2Vec), Vector-to-Sequence (Vec2Seq), and Sequence-to-Sequence (Seq2Seq) in terms of input-output structure, mechanism, and real-world applications.

**The Evolutionary Arc of Sequence Modelling**
- Trace the historical evolution from MLPs to Transformers, identifying the key limitation each new architecture was designed to overcome.

### Inside the Recurrent Neural Network Architecture

**Structural Blueprint and the Hidden State**
- Define the hidden state $h_t$, explain its role in the structural blueprint of an RNN, and distinguish how the term "state" is used across vanilla RNNs, LSTMs, and Reinforcement Learning.

**The Recurrent Update Rule**
- State the vanilla RNN hidden-state update equation, define every matrix, vector, and activation function involved, and explain how outputs are projected from the hidden state.

**Unrolling Through Time**
- Define unrolling through time, explain the two main purposes it serves for understanding and training RNNs, and distinguish temporal depth from vertical depth.

**Weight Sharing Across Arbitrary Sequence Lengths**
- Identify the three shared weight matrices in a vanilla RNN, contrast temporal weight sharing in RNNs with spatial weight sharing in CNNs, and explain why temporal weight sharing enables arbitrary sequence lengths and temporal generalization.
- **Example: Tracing Context and Weight Sharing on Variable-Length Text:** Consider two sentences fed sequentially into the same RNN: Sentence A ($T = 4$: *"She deposited cash bank."*) and Sentence B ($T = 10$, discussing sitting near a river bank). Explain how a single RNN processes both inputs without changing its parameter count and how it preserves earlier context when reaching the final word.

## 4.2 Training RNNs and Long Short-Term Memory (LSTM) Networks

### Backpropagation Through Time (BPTT)

**Unrolled Gradient Computation and Shared-Weight Accumulation**
- Explain how Backpropagation Through Time (BPTT) computes gradients for a shared weight matrix $W$ across an unrolled sequence of length $T$ and state the shared-weight gradient expression.

**Linear Memory Growth and Chain-Rule Complexity**
- Analyze how the memory requirement of full BPTT scales with sequence length $T$ and explain why.

### Vanishing and Exploding Gradients

**Repeated Jacobian Multiplication and Spectral Radius Regimes**
- Write the chain-rule expression relating the gradient at an early hidden state to the final hidden state via Jacobian matrices, and explain what each Jacobian matrix and the spectral radius $\rho(W)$ measure.
- Analyze the three gradient stability regimes determined by the spectral radius of $W$ and explain the impact of each regime on convergence and learning.

**Short-Term Amnesia in Vanilla RNNs**
- Explain why vanilla RNNs suffer from short-term amnesia and state roughly how quickly their effectiveness degrades over time steps.

### Stabilization and Optimization Techniques

**Gradient Clipping for Exploding Gradients**
- State the gradient clipping rule, explain what geometric property of the gradient vector it preserves, specify its typical threshold range, and identify which gradient pathology it solves (and which it does not).
- **Example: Stabilizing an Exploding Gradient Update with Norm Clipping:** Suppose at a training step during BPTT, the computed gradient vector is $g = [30,\; 40]^\top$, and the clipping threshold is set to $\tau = 5$. Determine whether clipping is triggered, compute the clipped gradient vector $g_{\text{clipped}}$, and verify that the gradient direction is preserved while its magnitude is capped.

**Truncated BPTT: Memory, Speed, and Overfitting Trade-Offs**
- Define Truncated BPTT, specify the typical truncation window range, and analyze its trade-offs in memory, speed, dependency length, and overfitting across vanilla RNNs, LSTMs, and GRUs.

### Long Short-Term Memory (LSTM) Networks

**The Cell State: A Protected Memory Highway**
- Define the LSTM cell state $C_t$ and contrast its role and interactions against both the LSTM hidden state $h_t$ and a vanilla RNN hidden state.

**The Three Gating Mechanisms: Forget, Input, and Output Gates**
- Explain how sigmoid gates and $\tanh$ candidate layers function inside an LSTM, and describe the activation functions and functional roles of the forget gate, input gate, candidate cell state, and output gate.

**Additive Cell-State Updates and Gradient Stability**
- Define the Hadamard product $\odot$, state the LSTM cell-state and hidden-state update equations, and explain mathematically how the cell-state update mitigates the vanishing gradient problem.

**Strengths, Computational Complexity, and Use Cases**
- Summarize the primary use cases of LSTMs and explain the computational and parameter complexity trade-off introduced by their internal gating structure.

## 4.3 Advanced RNN Architectures and Sequence-to-Sequence Models

### Gated Recurrent Units (GRUs)

**Simplifying the LSTM: Eliminating the Separate Cell State**
- Explain how the Gated Recurrent Unit (GRU) simplifies the LSTM architecture structurally.

**Update Gate, Reset Gate, and Candidate State Mechanics**
- Describe the roles of the reset gate, candidate hidden state, and update gate in a GRU, and state the equation for computing $h_t$.

**Comparing Vanilla RNN, LSTM, and GRU**
- Compare vanilla RNNs, LSTMs, and GRUs across memory representation, gating count, gradient stability, parameter count/speed, and production roles.

### Bidirectional Recurrent Architectures

**Capturing Past and Future Context Simultaneously**
- Define a Bidirectional RNN, explain how its forward and backward passes operate, and state how outputs combine directional context.
- **Example: Contextual Disambiguation with a Bidirectional Architecture:** Consider the sentence *"The bank was muddy."* Explain why a unidirectional left-to-right RNN struggles to disambiguate the token *"bank"* at step $t = 2$, and describe how a Bidirectional RNN resolves the ambiguity.

**Bidirectional GRUs (BiGRUs), Real-World Applications, and Streaming Limitations**
- Explain why BiGRUs are widely used in machine translation, Named Entity Recognition (NER), and speech recognition, and state the fundamental deployment constraint that rules out bidirectional models for real-time streaming tasks.

### Sequence-to-Sequence (Seq2Seq) Encoder-Decoder Models

**The Encoder-Decoder Framework and Autoregressive Generation**
- Contrast temporal Seq2Seq Encoder-Decoders with spatial Encoder-Decoders (such as U-Net), describe the roles of the encoder, context vector, and autoregressive decoder (including how decoding terminates), and distinguish autoregressive inference from teacher forcing during training.

**The Fixed-Length Compression Bottleneck**
- Explain the fixed-length compression bottleneck in vanilla Seq2Seq models and state the approximate sentence length at which performance degrades sharply.

### The Attention Mechanism and the Road to Transformers

**Human Translation Intuition and Dynamic Context Vectors**
- Explain the motivation for dynamic context vectors over static compression bottlenecks, and distinguish encoder-decoder attention from self-attention.

**Three-Step Mathematical Mechanics of Attention**
- State and explain the three-step attention computation: alignment scores $e_{t,i}$, Softmax attention weights $\alpha_{t,i}$, and the dynamic context vector $c_t$.

**End-to-End Differentiability and Why Attention Led to Transformers**
- Explain why attention is trainable end-to-end and analyze the remaining structural bottleneck of LSTMs and GRUs that motivated the shift to Transformer architectures.

## 4.4 Applications of Recurrent Neural Networks

### Core Production Configurations
- Map sentiment analysis, text generation, and time-series forecasting to their corresponding RNN configurations and input-output patterns.

### Sentiment Analysis (Many-to-One)
- Explain how a Many-to-One RNN processes tokenized variable-length text for sentiment classification and why only the final hidden state is passed to the classification layer.
- **Example: Many-to-One Sentiment Classification:** Trace how a Many-to-One RNN processes the four-word movie review *"the film was great"* to produce a sentiment prediction.

### Text Generation (Many-to-Many Autoregressive)
- Explain how an autoregressive Many-to-Many RNN generates coherent text from a seed prompt and list three real-world applications.
- **Example: Autoregressive Next-Token Text Generation:** Trace how an autoregressive Many-to-Many RNN generates text starting from the seed prompt *"once upon a"*.

### Time-Series Forecasting
- Explain how time-series inputs differ from discrete text tokens and describe three industry use cases of RNN-based time-series forecasting (finance, utility management, and meteorology).

### Deploying Gated Architectures in Production
- Explain why production sequence systems replace vanilla RNNs with LSTMs or GRUs and compare when each gated architecture is preferred.

## 4.5 Experiential Learning: Character-Level LSTM Text Generation in PyTorch

### Situation, Objectives, and Environment Setup

**Pipeline Objectives and Architecture Overview**
- Outline the six end-to-end stages of building a self-supervised character-level LSTM text generator in PyTorch and explain why LSTMs are suited to this task over feedforward networks and vanilla RNNs.

**Environment Verification, Seeding, and Device Configuration**
- Explain why verifying the PyTorch version, configuring the compute device, and setting random seeds across libraries are essential first steps in a PyTorch practical.

### Data Loading, Vocabulary Construction, and Sequence Preparation

**Corpus Loading and Fallback Strategy**
- Explain the purpose of maintaining an embedded fallback dataset when loading a text corpus from local or remote storage, and explain how CSV column selection affects the resulting raw text stream.

**Character-Level Vocabulary and Tensor Encoding**
- Analyze the trade-offs of character-level versus word-level tokenization, describe how a character-level vocabulary and lookup tables (`stoi`, `itos`) are constructed, and state why encoded sequences must be stored as `torch.long` tensors.

**Sliding-Window Dataset and PyTorch DataLoader**
- Explain how a sliding-window `CharDataset` frames raw text as a self-supervised, teacher-forced next-token prediction task using shifted pairs $(X, Y)$, derive its sample count in terms of corpus length and sequence length, and state the roles of `shuffle` and `drop_last` in `DataLoader`.

### Character-Level LSTM Architecture and Regularization

**Layer Design, Hyperparameters, and Trainable Parameters**
- Trace the `(B, T, H)` tensor shapes through the three layers of `CharLSTM` (`nn.Embedding`, stacked `nn.LSTM`, and `nn.Linear` producing logits), explain the roles of `batch_first=True`, `hidden = (h_n, c_n)`, and conditional inter-layer dropout, and distinguish trainable parameters from non-trainable parameters.

**Dropout and Long-Term Memory in LSTMs**
- Explain how dropout regularizes a multi-layer LSTM and analyze whether applying dropout destroys an LSTM's long-term memory.

### Training Loop, Loss Progression, and Autoregressive Inference

**Optimization Setup, Gradient Clipping, and Loss Convergence**
- Specify the loss function, tensor reshaping requirement, optimizer, in-place gradient clipping step (`clip_grad_norm_`), and per-batch training cycle used to train `CharLSTM`, and explain how hidden states are handled across shuffled independent batches versus stateful Truncated BPTT.
- Explain how to sanity-check the initial random-baseline Cross-Entropy loss for a vocabulary of size $V$ and interpret loss progression across batches and epochs.

**Temperature-Controlled Autoregressive Text Generation**
- Describe the seed warm-up and step-by-step autoregressive sampling loop (including why `model.eval()`, `@torch.no_grad()`, state carrying, and `torch.multinomial` are used).
- Define sampling temperature $T$ (and distinguish it from sequence length $T$), state the temperature-scaled Softmax formula, determine whether $T$ is a training or inference parameter, and compare the qualitative effects of low versus high temperature values.
- **Example: Effect of Temperature on Character-Level Text Generation:** After training the `CharLSTM` model on the Shakespeare corpus, you invoke the generation function twice on the same seed prompt: once with a low temperature (e.g., $T = 0.1$ or $T = 0.5$) and once with a higher temperature near $T = 1.0$. Compare the qualitative behavior of the two outputs.

### Model Persistence, Key Observations, and Practice Extensions

**Saving and Reloading Checkpoints**
- Explain what `model.state_dict()` stores, specify all artifacts that should be saved in a PyTorch language-model checkpoint, and trace the exact steps (including `map_location`) to reload the model across devices for inference.

**Key Experimental Takeaways**
- Trace the progression of linguistic structure learned by a character-level LSTM as loss decreases, and analyze how data size, model capacity, and training duration affect output quality.

**Required Practice Extensions: Model Evaluation and Architecture Benchmarking**
- Define perplexity in terms of Cross-Entropy loss, explain why quantitative evaluation on held-out data must precede checkpoint saving, and identify the remaining structural limitation of recurrent models that motivates Transformers.
- **Practice Extension 1 (Add Evaluation Metrics):** Split the Shakespeare corpus into training and held-out validation/test segments and implement a dedicated evaluation routine prior to saving `char_lstm.pt` to quantify how well the trained character-level LSTM generalizes on unseen text.
- **Practice Extension 2 (Benchmark Recurrent Architectures):** Reuse the exact same Shakespeare dataset, `CharDataset` sliding-window pipeline, and training loop to train a vanilla RNN (`nn.RNN`) and a GRU (`nn.GRU`), then systematically compare loss convergence, training speed, parameter count, and generated text quality across all three architectures (RNN vs. GRU vs. LSTM).
