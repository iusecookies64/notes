# 4.1 Introduction to Sequence Modelling and RNN Architecture

## Why Sequential Data Demands Time-Aware Models

Suppose someone walks up to you and says a single word: *"bank."* What image pops into your head? Are you thinking of a financial institution holding cash deposits, the muddy edge of a river, or the banking turn of a road or aircraft? Without knowing what came before and what comes after, an isolated data point is completely blind. The real world does not unfold as a collection of disconnected snapshots; it unfolds continuously over time, where order and context give individual observations their meaning.

Standard deep learning architectures like Multilayer Perceptrons (MLPs) are fundamentally frozen in time—they treat each input as a static, self-contained vector. **Sequence modelling** breaks through this static constraint by giving neural networks a sense of time, order, and memory, serving as the bedrock upon which modern deep learning and generative AI systems are built.

### The Sequential Nature of Real-World Data

Across nearly every real-world modality, scrambling the order of elements destroys the underlying information:

- **Text and Natural Language:** The strict ordering of words dictates grammatical structure and semantic meaning. A word like *"bank"* carries completely different meanings depending on whether earlier or later words discuss financial deposits or a body of water.
- **Speech and Audio:** An isolated slice of a physical sound wave holds zero semantic weight on its own. Recognizable phonemes, words, and vocal inflections emerge only when acoustic signals unfold along an exact temporal timeline.
- **Time-Series Data:** Weather trends, climate patterns, manufacturing sensor streams, hourly electrical grid loads, and financial markets are strictly defined by how their current states evolve relative to past trajectories.
- **Motion and Video:** A video is a temporal sequence of static image frames; meaningful narratives and motion exist solely because those frames occur in a specific chronological order. Scramble the frames, and the narrative disappears.

### Three Fundamental Limitations of Feedforward Networks (MLPs)

Why can we not simply feed sequential data into a traditional Artificial Neural Network (ANN) or Multilayer Perceptron (MLP)? Feedforward networks run into three structural walls when confronted with sequences:

1. **Fixed Input Dimensions:** An MLP demands a fixed-size feature vector determined prior to training. Real-world sequences, however, have variable lengths—one sentence may contain $4$ or $5$ words while another contains $10$ or $100$. Trying to force variable-length sequences into a fixed window via padding or cropping either wastes computation or discards crucial information.
2. **Complete Absence of Memory:** Standard feedforward networks process every input sample completely independently. Once an input travels downstream from the input layer to the output layer, the internal activations are cleared out before the next calculation. The network handles step $2$ as if step $1$ never occurred—so by the time it reaches the fifth sentence in a passage, it has zero recollection of what appeared in the first sentence.
3. **No Parameter Sharing Across Positions:** In a standard MLP, every input position has its own dedicated weights. A linguistic pattern or feature learned at position $1$ in a sequence cannot be automatically transferred to recognize the exact same pattern at position $5$. Worse still, assigning unique weights to every position across long text or audio sequences creates a massive pool of parameters that becomes computationally prohibitive and fails to generalize across temporal positions.

### The Structural Breakthrough: Feedback Loops and Memory

To overcome all three limitations simultaneously, we need an architecture that accepts dynamic input lengths, maintains an internal memory of past steps, and reuses the same learned weights across time. **Recurrent Neural Networks (RNNs)** achieve this through one remarkably elegant architectural addition: the **feedback loop**.

> [!abstract] Definition: Recurrent Neural Network (RNN)
> A **Recurrent Neural Network (RNN)** is a neural architecture designed for sequential data in which hidden layer activations are fed back into the hidden layer itself across consecutive time steps. Through this recurrent feedback loop and a shared set of weight matrices, the output at any step $t$ depends not only on the current input $x_t$ but on the entire history of inputs encountered up to time $t$.

Whereas data in a feedforward network travels strictly in one direction from input to output, an RNN cycles its internal representation forward through time. Because the exact same recurrent operation repeats at every step of the sequence—literally *recurring* as each new token arrives—the network gains the ability to process sequences of arbitrary length while preserving contextual continuity.

## Sequence Modelling Architectural Paradigms

Because an RNN reuses a unified weight matrix at every tick of the clock, it is not locked into a single input-output shape. Depending on whether the input, the output, or both are sequential, recurrent networks naturally give rise to three core architectural paradigms:

| Paradigm | Mapping Structure | How It Works | Typical Applications |
| :--- | :--- | :--- | :--- |
| **Sequence-to-Vector (Seq2Vec)** | Many-to-One | Ingests a variable-length input sequence step by step and condenses it into a single fixed-size vector for prediction. | Sentiment classification, topic classification, customer review analysis. |
| **Vector-to-Sequence (Vec2Seq)** | One-to-Many | Takes a single static vector (such as an image embedding or mathematical representation) and decodes it into an ongoing output sequence. | Image captioning, conditional text generation. |
| **Sequence-to-Sequence (Seq2Seq)** | Many-to-Many | Maps an input sequence of one length to an output sequence of a potentially different length. | Machine translation (e.g., German to English), document summarization, text generation. |

Notice how flexible this design is: the exact same recurrent memory mechanism can compress an entire paragraph into a single sentiment label, expand a single static image feature vector into a fluent descriptive caption, or translate a sentence from one language to another with an entirely different word count.

### The Evolutionary Arc of Sequence Modelling

Studying RNNs is not merely a historical exercise—it forms the conceptual foundation for modern AI. Sequence modelling evolved through a clear chain of architectural innovations, where each generation arose specifically to overcome the bottlenecks of its predecessor:

$$
\text{MLP (ANN)} \longrightarrow \text{RNN} \longrightarrow \text{LSTM / GRU} \longrightarrow \text{Transformers}
$$

- **MLP to RNN:** Introduced feedback loops, internal hidden-state memory, dynamic input lengths, and weight sharing across time.
- **RNN to LSTM / GRU:** Resolved the severe vanishing-gradient and short-term memory limitations of vanilla RNNs via specialized gating mechanisms.
- **LSTM / GRU to Transformers:** Overcame the strict word-by-word sequential processing bottleneck of recurrent models through attention mechanisms, giving rise to modern generative AI models (such as GPT) and agentic AI systems.

> [!note] Why Deep Foundations Matter for Generative AI
> Phenomena like vanishing gradients, exploding gradients, sequence representation, and attention scores did not disappear with the arrival of large generative models. Understanding how each recurrent architecture solves a concrete mathematical or structural failure directly equips you to understand, debug, and build modern Transformer-based systems.

## Inside the Recurrent Neural Network Architecture

Now let us open the hood and inspect the concrete mathematical mechanics that make an RNN work.

### Structural Blueprint and the Hidden State

At first glance, an RNN resembles a multi-layer feedforward network: an input layer feeds features into hidden layers, which ultimately converge on an output layer. The defining difference is the recurrent connection looping from a hidden layer right back into itself. This loop preserves the activations computed at the current step and feeds them back alongside the next external input.

The numerical vector carried along this feedback loop is called the **hidden state**, denoted $h_t$.

> [!abstract] Definition: Hidden State ($h_t$)
> The **hidden state** $h_t$ is the internal running operating memory of an RNN at time step $t$—a dense numerical vector summarizing everything the network has observed from the start of the sequence up through step $t$.

In plain terms, $h_t$ acts as an active information highway. As the network reads a sentence word by word, listens to speech phoneme by phoneme, or scans video frame by frame, $h_t$ continuously blends the fresh observation with the accumulated summary of everything that came before.

### The Recurrent Update Rule

How exactly does the network combine its past memory $h_{t-1}$ with the new incoming input $x_t$? At every time step $t$, the RNN updates its hidden state using the **recurrent update rule**:

> [!abstract] Definition: Vanilla RNN Recurrent Update Rule
> At each time step $t$, the hidden state $h_t$ is computed from the previous hidden state $h_{t-1}$ and the current input vector $x_t$ according to:
> $$
> h_t = f(W h_{t-1} + U x_t)
> $$
> where:
> - $x_t$ is the fresh incoming input vector at time step $t$,
> - $h_{t-1}$ is the stored hidden state vector carried forward from time step $t-1$,
> - $U$ is the **input-to-hidden** weight matrix encoding the current input,
> - $W$ is the **hidden-to-hidden** (state-to-state) transition weight matrix transforming past memory, and
> - $f$ is a nonlinear activation function, typically $\tanh$ or $\text{ReLU}$.

Let us unpack what this equation is doing intuitively. The term $W h_{t-1}$ takes everything the network remembers from the past and transforms it into the current step's representation space. The term $U x_t$ encodes the fresh piece of evidence arriving right now. Adding them together and passing the sum through the nonlinearity $f$ yields a single updated memory vector $h_t$ that captures the relationship between past context and present input.

Whenever the network needs to produce an output prediction $y_t$ at step $t$, a third weight matrix $V$ (the **state-to-output** weight matrix) projects the hidden state $h_t$ into the output space.

### Unrolling Through Time

A compact diagram with a circular arrow looping back onto a hidden node is elegant, but how do we actually visualize the computation across a long sequence—or compute gradients to train it? We perform an operation called **Unrolling Through Time** (also called unfolding).

> [!abstract] Definition: Unrolling Through Time
> **Unrolling through time** expands an RNN's recursive feedback loop horizontally across $T$ time steps into a chain of $T$ identical layers—one per step of the sequence.

Unrolling transforms the abstract recursive loop into a deep, feedforward-style computational graph stretching from step $1$ to step $T$. This expansion achieves two critical goals:

1. **Clarity of Information Flow:** It makes visually and mathematically explicit how an input token $x_1$ at the very beginning of a sequence travels through $h_1, h_2, \dots, h_T$ to influence a final prediction at step $T$.
2. **Trainability via Backpropagation:** Once laid out as a standard directed computational graph, we can apply the chain rule backward from the loss at later steps all the way back through time to update the network's weights.

### Weight Sharing Across Arbitrary Sequence Lengths

Seeing an RNN unrolled across $100$ or $2000$ time steps naturally raises a concern: *if we unfold the cell into hundreds of layers, does the number of parameters skyrocket?*

The answer is no, thanks to **Weight Sharing**. Regardless of whether a sequence has length $T = 4$, $T = 100$, or $T = 2000$, the RNN reuses the **exact same three weight matrices** at every single time step:

- **$U$ (Input-to-State):** Maps every incoming token $x_t$ into the hidden space.
- **$W$ (State-to-State):** Governs the recurrent memory transition from $h_{t-1}$ to $h_t$.
- **$V$ (State-to-Output):** Projects the hidden state $h_t$ to the output prediction.

By tying these matrices across the entire timeline, the model's parameter count stays completely fixed regardless of sequence length. This makes RNNs both parameter-efficient and capable of generalizing a learned temporal pattern whether it appears near the start, middle, or end of a sequence.

> [!example] Example: Tracing Context and Weight Sharing on Variable-Length Text
> Consider two sentences fed sequentially into the same RNN:
> - Sentence A ($T = 4$): *"She deposited cash bank."* (length $4$)
> - Sentence B ($T = 10$): A $10$-word sentence discussing sitting near a river bank.
>
> Explain how a single RNN processes both inputs without changing its parameter count and how it preserves earlier context when reaching the final word.

**Solution:**
In both cases, the RNN unrolls dynamically to match the length of the incoming sequence—$4$ time steps for Sentence A and $10$ time steps for Sentence B—while reusing the exact same three shared weight matrices $U$, $W$, and $V$ at every step. Consequently, the total number of learnable parameters remains strictly identical across both sentences.

At each step $t$, the network computes $h_t = f(W h_{t-1} + U x_t)$. For Sentence A, the early financial context (such as *"deposited"* and *"cash"*) is encoded via $U$ and folded into $h_2$ and $h_3$, then propagated forward via $W$ so that when $x_4$ (*"bank"*) arrives, $h_4$ blends the new token with the accumulated financial context. For Sentence B, the same recurrent rule carries the river-related context across $10$ steps to disambiguate the final token without requiring fixed-length padding or cropping. $\blacksquare$

### Recommended Readings

For further foundational study on sequence modelling and RNN architectures, refer to the classic sequence lectures by Nicholas Smith, Andrew Ng, and Gaurav Saurabh, Chapter 9 of Jurafsky & Martin's *Speech and Language Processing*, and the Stanford CS224N lecture slides on recurrent frameworks.

---

# 4.2 Training RNNs and Long Short-Term Memory (LSTM) Networks

Unrolling a recurrent network through time gives it memory and a trainable computational graph, yet training a vanilla RNN turns out to be mathematically treacherous. When an error signal must travel backward across dozens or hundreds of time steps, elementary linear algebra begins to work against us. Understanding *why* gradients blow up or vanish—and how engineers tamed both pathologies—leads directly to one of the most influential architectures in deep learning: the LSTM.

## Backpropagation Through Time (BPTT)

To train an unrolled RNN, we extend standard backpropagation into an algorithm called **Backpropagation Through Time (BPTT)**.

### Unrolled Gradient Computation and Shared-Weight Accumulation

In the forward pass, the RNN unrolls across all $T$ time steps, computing hidden states $h_1, h_2, \dots, h_T$ and outputs, and evaluates the total loss $L$. In the backward pass, BPTT reverses that journey, propagating error derivatives step by step backward from time $T$ toward time $1$.

There is one crucial twist compared to a standard feedforward network: because the weight matrix $W$ (along with $U$ and $V$) is **shared across every single time step**, it affects the loss at every step along the timeline. Therefore, the total gradient of the loss with respect to $W$ is not calculated at a single layer; instead, we compute the partial derivative contribution at every individual time step and **sum them across the entire sequence**:

$$
\frac{\partial L}{\partial W} = \sum_{t=1}^{T} \left( \frac{\partial L}{\partial W} \right)_t
$$

### Linear Memory Growth and Chain-Rule Complexity

Because each hidden state $h_t$ structurally depends on the previous hidden state $h_{t-1}$, computing the gradient of a late loss with respect to an early hidden state requires applying the chain rule repeatedly across every intermediate time step.

To evaluate those derivatives during the backward pass, full BPTT must retain all intermediate hidden states $h_1, h_2, \dots, h_T$ in memory during the forward pass. Consequently, the memory footprint of full BPTT grows **linearly** with the sequence length $T$ (that is, $O(T)$), making full BPTT computationally and memory prohibitive when sequences span thousands of tokens.

## Vanishing and Exploding Gradients

Why does this long chain of derivatives make vanilla RNNs notoriously hard to train? Think about what happens when you repeatedly multiply a single scalar $a$ by itself $100$ times: if $a = 1.05$, then $1.05^{100} \approx 131.5$ blows up rapidly; if $a = 0.95$, then $0.95^{100} \approx 0.0059$ collapses toward zero. Exactly the same compounding effect happens with matrices during BPTT.

### Repeated Jacobian Multiplication and Spectral Radius Regimes

Consider the gradient of the loss $L$ reaching the very first hidden state $h_1$ from the final step $T$. By the multivariable chain rule across the unrolled graph, this gradient equals the gradient at the final step multiplied by a chain of $T - 1$ **Jacobian matrices**, one per time step:

$$
\frac{\partial L}{\partial h_1} = \frac{\partial L}{\partial h_T} \prod_{t=2}^{T} \frac{\partial h_t}{\partial h_{t-1}}
$$

What lives inside each individual Jacobian factor $\frac{\partial h_t}{\partial h_{t-1}}$? Differentiating the recurrence $h_t = f(W h_{t-1} + U x_t)$ reveals that every Jacobian directly contains the **shared state-to-state transition matrix $W$** multiplied by the **derivative of the activation function** $f'$ (such as $\tanh'$). With $\tanh$ activations (whose derivative is bounded above by $1$), the **spectral radius** of $W$, denoted $\rho(W)$ (the largest absolute eigenvalue of $W$), bounds the norm of the Jacobian.

When we multiply these Jacobians together $T - 1$ times across a long sequence—say $T = 100$ tokens—even a tiny deviation of $\rho(W)$ above or below $1$ compounds exponentially, creating three distinct stability regimes:

| Spectral Radius Regime | Gradient Behavior Over Time | Effect on Training |
| :--- | :--- | :--- |
| $\rho(W) > 1$ | **Exploding Gradients:** Gradients grow exponentially with each backward step. | Weight updates jump wildly and diverge, destroying numerical stability and preventing convergence. |
| $\rho(W) < 1$ | **Vanishing Gradients:** Gradients shrink exponentially toward zero with each backward step. | Error signals from later steps disappear before reaching early steps; early weights stop updating and long-term dependencies cannot be learned. |
| $\rho(W) \approx 1$ | **Stable Zone:** Gradients neither blow up nor collapse. | Signals propagate cleanly across time, but maintaining this balance in practice requires careful initialization or gated architectures like LSTMs and GRUs. |

### Short-Term Amnesia in Vanilla RNNs

The vanishing gradient regime carries a devastating practical consequence: standard vanilla RNNs possess **short-term memory**, not long-term memory. Because the single hidden vector $h_t$ is repeatedly compressed and overwritten at every time step while backward gradients decay exponentially, early context dissolves into noise.

Imagine reading a $200$-page mystery novel where a crucial clue appears on page $1$, or reading $50$ pages of filler text and being asked to recall the subject of the very first sentence. At step $200$, a vanilla RNN might still recall step $150$, yet completely forget step $0$. Empirically, gradient magnitudes collapse so steeply backward through time that standard vanilla RNNs lose effectiveness after roughly **$10$ time steps**, making them incapable of capturing long-range dependencies in language, speech, or time-series data out of the box.

## Stabilization and Optimization Techniques

Before changing the RNN cell itself, deep learning practitioners developed two essential training-time engineering fixes: **Gradient Clipping** to arrest exploding gradients, and **Truncated BPTT** to manage memory, speed, and overfitting.

### Gradient Clipping for Exploding Gradients

Exploding gradients cause sudden, massive parameter spikes that throw optimization off a cliff. **Gradient Clipping** tames these runaway updates with a simple norm rescaling rule.

> [!abstract] Definition: Gradient Clipping
> Let $g$ denote the gradient vector and $\tau > 0$ be a chosen maximum norm threshold. Whenever the norm $\|g\|$ exceeds $\tau$, **gradient clipping** rescales $g$ down according to:
> $$
> g \leftarrow \frac{\tau}{\|g\|} g \quad \text{whenever } \|g\| > \tau
> $$

Why is this rescaling rule so effective? Notice that multiplying $g$ by the positive scalar $\frac{\tau}{\|g\|}$ **preserves the exact direction** of the gradient vector while capping its **magnitude** at exactly $\tau$. In practice, $\tau$ is typically chosen in the range $1 \le \tau \le 5$: a smaller $\tau$ clips more aggressively, so the threshold is tuned per task. Because clipping requires only a single norm computation per training step, it introduces negligible computational overhead and has become a universal safeguard for training recurrent networks.

> [!warning] Gradient Clipping Fixes Explosions, Not Vanishing Gradients
> Gradient clipping only caps gradients whose norm exceeds $\tau$. It cannot revive gradients that have already decayed exponentially toward zero. Solving the vanishing gradient problem requires structural architectural changes—specifically gated networks such as LSTMs and GRUs.

> [!example] Example: Stabilizing an Exploding Gradient Update with Norm Clipping
> Suppose at a training step during BPTT, the computed gradient vector is $g = [30,\; 40]^\top$, and the clipping threshold is set to $\tau = 5$. Determine whether clipping is triggered, compute the clipped gradient vector $g_{\text{clipped}}$, and verify that the gradient direction is preserved while its magnitude is capped.

**Solution:**
First, compute the Euclidean norm of the gradient vector:
$$
\|g\| = \sqrt{30^2 + 40^2} = \sqrt{900 + 1600} = \sqrt{2500} = 50
$$
Since $\|g\| = 50 > \tau = 5$, gradient clipping is triggered. Applying the rescaling rule:
$$
\begin{aligned}
g_{\text{clipped}} &= \frac{\tau}{\|g\|} g \\
&= \frac{5}{50} \begin{bmatrix} 30 \\ 40 \end{bmatrix} \\
&= 0.1 \begin{bmatrix} 30 \\ 40 \end{bmatrix} = \begin{bmatrix} 3 \\ 4 \end{bmatrix}
\end{aligned}
$$
Checking the norm of the rescaled vector gives $\|g_{\text{clipped}}\| = \sqrt{3^2 + 4^2} = 5 = \tau$. Furthermore, the ratio of components remains $3 : 4 = 30 : 40$, confirming that the update retains the exact direction of the original gradient while capping its step magnitude at $\tau$. $\blacksquare$

### Truncated BPTT: Memory, Speed, and Overfitting Trade-Offs

Gradient clipping solves explosions, but it does nothing to shrink the $O(T)$ memory footprint of backpropagating through a sequence of thousands of tokens. The practical solution is **Truncated BPTT**.

> [!abstract] Definition: Truncated Backpropagation Through Time (Truncated BPTT)
> In **Truncated BPTT**, the network still executes the **forward pass** across the entire sequence (allowing hidden states to carry long-range context forward), but during the **backward pass**, gradient propagation is cut off after a fixed window of $k$ time steps.

Typically, the truncation horizon $k$ is set between $20$ and $200$ steps. This introduces a clean engineering trade-off: the network cannot learn parameter updates driven by gradient dependencies longer than $k$ steps, yet memory consumption drops sharply and training speeds up dramatically—an approximation that works remarkably well across most real-world tasks.

> [!note] Practical Insights on Truncated BPTT (From Review Q&A)
> Beyond saving memory and compute, Truncated BPTT serves two additional practical purposes:
> 1. **Avoiding Futile Long-Horizon Updates in Vanilla RNNs:** Since a vanilla RNN loses early memory well before $200$ steps anyway, cutting off backpropagation avoids wasting computation on decayed gradients.
> 2. **Mitigating Overfitting in Complex Models (Such as LSTMs):** Unrestrained backpropagation over very long sequences can cause high-capacity architectures like LSTMs to memorize the training data and overfit. Truncating backpropagation after a controlled number of steps acts as a practical brake against overfitting in LSTMs, whereas simpler architectures like GRUs generally require less aggressive truncation for overfitting alone.

## Long Short-Term Memory (LSTM) Networks

While gradient clipping and truncated BPTT make RNN training tractable, they do not cure the core architectural defect of vanilla RNNs: repeated multiplication by $W$ causes vanishing gradients and short-term amnesia. In 1997, Sepp Hochreiter and Jürgen Schmidhuber introduced a landmark architectural solution: the **Long Short-Term Memory (LSTM)** network.

### The Cell State: A Protected Memory Highway

The defining innovation of the LSTM is the separation of long-term memory from short-term working output through a dedicated vector called the **Cell State**, denoted $C_t$.

> [!abstract] Definition: LSTM Cell State ($C_t$)
> The **cell state** $C_t$ is a dedicated, protected memory highway running straight across the top of an LSTM across all time steps ($C_{t-1} \to C_t$). Unlike the vanilla hidden state, which is rewritten through nonlinear matrix transformations at every step, the cell state interacts only via controlled linear operations (element-wise scaling and addition), allowing critical information to persist intact across hundreds of time steps.

Think of the cell state as an express highway running directly from the first page of our mystery novel to page $200$. Minor details enter and exit only at controlled interchanges—called **gates**—so the clue from page $1$ can cruise straight to the final chapter without being overwritten or eroded.

### The Three Gating Mechanisms: Forget, Input, and Output Gates

How does an LSTM decide what stays on the memory highway, what new facts get written onto it, and what gets exposed to the outside world? It relies on **three learnable gating mechanisms**, each driven by a sigmoid ($\sigma$) activation function outputting values between $0$ and $1$:

1. **Forget Gate ($f_t$):** Examines the new incoming input $x_t$ and the previous hidden state $h_{t-1}$ through a sigmoid layer to decide which parts of the old cell state $C_{t-1}$ to erase and which to preserve. A gate value near $0$ means *"completely forget,"* while a value near $1$ means *"keep intact."*
2. **Input Gate ($i_t$) and Candidate Cell State ($\tilde{C}_t$):** Decides what new information should be written to long-term memory using two parallel pieces:
   - A $\tanh$ layer creates a vector of proposed new **candidate values** $\tilde{C}_t$.
   - A sigmoid **input gate** $i_t$ filters those candidate values, deciding which elements are important enough to write into the cell state.
3. **Output Gate ($o_t$):** Determines what the next hidden state $h_t$ should expose for the next step and the current prediction. It normalizes the updated cell state $C_t$ through a $\tanh$ activation and filters it element-wise with a sigmoid output gate $o_t$ so that only contextually relevant information surfaces.

| LSTM Component | Activation Function | Functional Role |
| :--- | :--- | :--- |
| **Forget Gate ($f_t$)** | Sigmoid ($\sigma \in (0, 1)$) | Controls how much of the previous cell state $C_{t-1}$ to retain ($1$) vs. erase ($0$). |
| **Input Gate ($i_t$)** | Sigmoid ($\sigma \in (0, 1)$) | Controls how much of the new candidate information $\tilde{C}_t$ to write into memory. |
| **Candidate State ($\tilde{C}_t$)** | $\tanh \in (-1, 1)$ | Proposes new candidate memory values derived from $x_t$ and $h_{t-1}$. |
| **Output Gate ($o_t$)** | Sigmoid ($\sigma \in (0, 1)$) | Controls how much of the normalized cell state $\tanh(C_t)$ to expose as the hidden state $h_t$. |

### Additive Cell-State Updates and Gradient Stability

Putting the forget gate, input gate, and candidate state together yields the core mathematical engine of the LSTM—its **additive cell-state update equation**:

> [!theorem] LSTM Cell State and Hidden State Update Equations
> At each time step $t$, the LSTM updates its cell state $C_t$ and produces its hidden state $h_t$ via:
> $$
> \begin{aligned}
> C_t &= f_t \odot C_{t-1} + i_t \odot \tilde{C}_t \\
> h_t &= o_t \odot \tanh(C_t)
> \end{aligned}
> $$
> where $\odot$ denotes element-wise multiplication.

Pause and look closely at the **addition operator ($+$)** in the cell state equation $C_t = f_t \odot C_{t-1} + i_t \odot \tilde{C}_t$. That single symbol is the mathematical secret that solves the vanishing gradient problem:

- In a vanilla RNN, the past state $h_{t-1}$ is repeatedly multiplied by the shared weight matrix $W$ and squashed through $\tanh$ at every time step, triggering exponential decay during BPTT.
- In an LSTM, the old cell state $C_{t-1}$ is merely scaled element-wise by the forget gate $f_t$ and **added** to the gated new candidate $i_t \odot \tilde{C}_t$. Because gradients can flow backward directly through the addition operation without repeated matrix multiplications by $W$—and whenever $f_t \approx 1$, the derivative passes along the highway virtually unimpeded—the error signal can travel hundreds of time steps into the past without decaying exponentially.

In short, additive updates transform the cell state into a stable gradient highway, giving LSTMs both short-term responsiveness (via $h_t$) and long-term persistence (via $C_t$).

### Strengths, Computational Complexity, and Use Cases

By stabilizing gradient flow, LSTMs unlocked reliable modelling across Natural Language Processing (NLP), speech recognition, and time-series prediction—while still pairing naturally with gradient clipping (for residual explosions) and truncated BPTT (for memory efficiency and overfitting control).

However, this expressive power carries a clear engineering cost: computing the forget gate, input gate, candidate state, and output gate requires **four distinct internal transformations (weight matrices)** at every single time step. That makes LSTMs parameter-heavy, computationally expensive on large datasets, and more prone to overfitting unless regularized (for instance, with dropout). This complexity directly motivated researchers to ask: *can we achieve the same long-term memory with a simpler, faster gated cell?*

### Recommended Readings

For deeper study of RNN optimization and LSTMs, consult the optimization lecture materials from the University of Toronto and IIT Madras, the foundational 1997 paper by Hochreiter and Schmidhuber (*Long Short-Term Memory*), and Christopher Olah's visual guide to LSTM networks.

---

# 4.3 Advanced RNN Architectures and Sequence-to-Sequence Models

LSTMs cured the vanishing gradient pathology of vanilla RNNs, yet two major architectural limitations remained. First, an LSTM's four internal gating transformations create substantial computational overhead. Second, standard RNNs and LSTMs read sequences strictly from left to right—making them blind to future context—and when assembled into basic Encoder-Decoder pipelines for translation, they hit an unexpected compression wall. In this section, we examine three breakthroughs that addressed these challenges: **GRUs**, **Bidirectional RNNs**, and **Seq2Seq models with Attention**.

## Gated Recurrent Units (GRUs)

### Simplifying the LSTM: Eliminating the Separate Cell State

In 2014, Kyunghyun Cho et al. introduced the **Gated Recurrent Unit (GRU)** to match LSTM memory performance with a streamlined, faster architecture. The GRU achieves this simplification in two strokes:

1. **No Separate Cell State:** It eliminates the separate cell state $C_t$ entirely, routing both long-term memory and active representation through a single hidden state $h_t$.
2. **Two Gates Instead of Three:** It replaces the LSTM's forget, input, and output gates with just **two learnable gates**—the **Update Gate** and the **Reset Gate**—alongside a **Candidate Hidden State**.

### Update Gate, Reset Gate, and Candidate State Mechanics

Let us trace how data flows through a GRU cell at time step $t$ as the incoming input $x_t$ and previous hidden state $h_{t-1}$ enter the cell:

1. **Reset Gate ($r_t$):** A sigmoid gate that controls how much of the past hidden state $h_{t-1}$ to expose when computing the new candidate state. By pushing $r_t$ toward $0$, the GRU can actively ignore irrelevant history when proposing new content.
2. **Candidate Hidden State ($\tilde{h}_t$):** A proposed new hidden state computed by combining the current input $x_t$ with the reset-gated past memory inside a $\tanh$ activation node.
3. **Update Gate ($z_t$):** A sigmoid gate that determines how much of the past hidden state $h_{t-1}$ to carry forward into the future versus how much to overwrite with the new candidate state $\tilde{h}_t$. When $z_t \approx 1$, past memory is preserved; when $z_t \approx 0$, new candidate information overwrites it.

Rather than maintaining separate forget and input gates, the GRU couples retention and overwriting through a single **linear interpolation** controlled by $z_t$:

> [!theorem] GRU Hidden State Linear Interpolation Update
> Using the update gate $z_t \in (0, 1)$, the GRU computes its new hidden state $h_t$ by linearly interpolating between the previous hidden state $h_{t-1}$ and the candidate hidden state $\tilde{h}_t$:
> $$
> h_t = z_t \odot h_{t-1} + (1 - z_t) \odot \tilde{h}_t
> $$
> where one branch multiplies $h_{t-1}$ directly by $z_t$, the complementary branch multiplies $\tilde{h}_t$ by $(1 - z_t)$, and the two branches are summed to produce $h_t$.

Just like the LSTM cell state, this additive interpolation gives the GRU built-in gradient stability without needing a separate cell state highway. Because the GRU omits the output gate and separate cell state, it uses far fewer parameters and trains significantly faster than an LSTM while delivering comparable accuracy on many sequence tasks.

### Comparing Vanilla RNN, LSTM, and GRU

| Feature | Vanilla RNN | LSTM | GRU |
| :--- | :--- | :--- | :--- |
| **Memory Representation** | Single hidden state $h_t$ | Separate cell state $C_t$ + hidden state $h_t$ | Single unified hidden state $h_t$ |
| **Number of Gates** | None ($0$) | $3$ gates (Forget $f_t$, Input $i_t$, Output $o_t$) + Candidate $\tilde{C}_t$ ($4$ transformations) | $2$ gates (Update $z_t$, Reset $r_t$) + Candidate $\tilde{h}_t$ ($3$ transformations) |
| **Long-Term Gradient Flow** | Suffers from vanishing/exploding gradients (loses effectiveness past $\sim 10$ steps) | Stabilized via additive cell-state updates ($C_t = f_t \odot C_{t-1} + i_t \odot \tilde{C}_t$) | Stabilized via additive linear interpolation ($h_t = z_t \odot h_{t-1} + (1 - z_t) \odot \tilde{h}_t$) |
| **Parameter Count & Speed** | Lowest parameter count; fastest per step | Highest parameter count; computationally heavier; higher overfitting risk | Fewer parameters than LSTM; faster training; comparable memory performance |
| **Typical Production Role** | Pedagogical baseline; very short sequences | Complex NLP, speech recognition, time-series forecasting | Efficient large-scale NLP, speech, and encoder backbones (especially BiGRU) |

## Bidirectional Recurrent Architectures

### Capturing Past and Future Context Simultaneously

Standard RNNs, LSTMs, and GRUs all share an inherent directional blind spot: they process sequences strictly from left to right ($t = 1 \to T$). At any position $t$, the network can only see **past** tokens $x_1, \dots, x_t$ and has zero visibility into **future** tokens $x_{t+1}, \dots, x_T$. Yet in many real-world language and audio tasks, what comes *after* a word is just as decisive as what came before it.

> [!abstract] Definition: Bidirectional RNN (BiRNN)
> A **Bidirectional RNN** runs two completely separate recurrent hidden layers concurrently over the same input sequence within a single bidirectional layer:
> - A **Forward Pass** processing tokens chronologically from position $1$ to $T$ to capture past (left) context.
> - A **Backward Pass** processing tokens in reverse from position $T$ down to $1$ to capture future (right) context.
>
> At every position $t$, the output layer $y_t$ combines the hidden states from both directions, yielding a representation informed by the entire sequence.

This bidirectional wrapper is completely modular: replacing the underlying recurrent cell yields a **Bidirectional RNN (BiRNN)**, **Bidirectional LSTM (BiLSTM)**, or **Bidirectional GRU (BiGRU)**.

> [!example] Example: Contextual Disambiguation with a Bidirectional Architecture
> Consider the sentence: *"The bank was muddy."*
>
> Explain why a unidirectional left-to-right RNN struggles to disambiguate the token *"bank"* at step $t = 2$, and describe how a Bidirectional RNN resolves the ambiguity.

**Solution:**
In a unidirectional left-to-right RNN, when the network processes $x_2 =$ *"bank"*, its hidden state $h_2$ depends solely on *"The"* and *"bank"*. Because the disambiguating clue *"muddy"* does not appear until $t = 4$, the model has no contextual basis at $t = 2$ to distinguish a financial bank from a riverbank.

In a Bidirectional RNN, each token $x_t$ is fed simultaneously into both a forward cell and a backward cell. While the forward hidden state at $t = 2$ summarizes left context (*"The bank"*), the backward hidden state propagates backward from $t = 4$ (*"muddy"*) through $t = 3$ (*"was"*) to $t = 2$ (*"bank"*). Combining both hidden states at $t = 2$ provides complete left-and-right context, immediately identifying *"bank"* as a riverbank. $\blacksquare$

### Bidirectional GRUs (BiGRUs), Real-World Applications, and Streaming Limitations

Combining bidirectional processing with the parameter efficiency of GRUs yields the **Bidirectional GRU (BiGRU)**—a fast, compact architecture with complete sequence awareness that is widely deployed across industry:

- **Machine Translation:** Encoders use BiGRUs to build a rich, full-sentence representation of the source text before translation begins.
- **Named Entity Recognition (NER):** Inspecting both left and right context around every token allows the model to pinpoint exact entity boundaries (e.g., separating people, organizations, and locations).
- **Speech Recognition:** Analyzing acoustic phonemes immediately preceding and following a target sound substantially improves transcription accuracy.

> [!warning] Fundamental Constraint: No Real-Time Streaming
> Because the backward pass must start at the final token $x_T$, a bidirectional architecture **requires the entire input sequence to be available before processing can begin**. Consequently, bidirectional RNNs, LSTMs, and GRUs are unsuitable for real-time, low-latency streaming workloads (such as live simultaneous speech transcription or causal real-time forecasting).

## Sequence-to-Sequence (Seq2Seq) Encoder-Decoder Models

How do you translate a sentence from English to French—or German to English—when the two languages follow completely different grammatical structures and contain different numbers of words? Standard token-aligned RNNs fail here because input length $T_x$ and output length $T_y$ do not match. The classical solution is the **Sequence-to-Sequence (Seq2Seq) Encoder-Decoder** architecture.

### The Encoder-Decoder Framework and Autoregressive Generation

A Seq2Seq model splits variable-length sequence mapping into two distinct recurrent components:

1. **The Encoder RNN:** Reads the source sequence one token at a time ($x_1, x_2, \dots, x_{T_x}$), updating its internal hidden state at every step. Once it finishes reading the source sequence, its **final hidden state** becomes the **Context Vector**—a single compact numerical summary representing the entire source sentence.
2. **The Decoder RNN:** Takes that context vector to initialize its own hidden state and generates the target sequence one token at a time in an **autoregressive chain**. At each decoding step, the word predicted at step $t - 1$ is fed back into the decoder as the input for step $t$, continuing until the model emits a special **end-of-sequence (`<EOS>`)** token.

### The Fixed-Length Compression Bottleneck

Although the Encoder-Decoder architecture is conceptually clean, it harbors a major structural flaw known as the **fixed-length compression bottleneck**.

> [!warning] The Fixed-Length Compression Bottleneck
> In a vanilla Seq2Seq model, the encoder must compress all information from an arbitrarily long source sequence—including complex syntax, subtle semantics, nested clauses, and long-range dependencies—into a **single fixed-size context vector**, and the decoder sees nothing else. Mathematically, this resembles trying to approximate an arbitrarily complex nonlinear function using a single point.

As the encoder steps through a long source sentence, early tokens are progressively forgotten or overwritten inside that fixed-capacity vector. Empirically, vanilla Seq2Seq translation quality drops off sharply for sentences longer than roughly **$20$ tokens**, causing long, complex translations to lose accuracy and coherence.

## The Attention Mechanism and the Road to Transformers

### Human Translation Intuition and Dynamic Context Vectors

To break the fixed-length bottleneck, researchers asked a deceptively simple question: *why force the decoder to rely on one static, compressed summary at all?* Think about how a human translator actually works. You do not read an entire page of German, close the book, memorize everything into one mental snapshot, and write out the English translation from memory. Instead, as you write each English word, your eyes flick back to the exact German words most relevant to what you are translating right now.

This insight inspired the **Attention Mechanism** (introduced by Bahdanau, Cho, and Bengio in 2015). Rather than compressing the entire source sentence into a single static vector, attention allows the decoder to access **all** encoder hidden states $h_1, h_2, \dots, h_{T_x}$ and construct a fresh, **dynamic context vector** $c_t$ customized for every single decoding step $t$.

### Three-Step Mathematical Mechanics of Attention

At each decoding time step $t$ (when the decoder is in state $s_t$), the attention mechanism builds the dynamic context vector $c_t$ through a clean three-step mathematical pipeline:

1. **Compute Alignment Scores ($e_{t,i}$):** A small neural network evaluates how relevant each encoder hidden state $h_i$ (for $i = 1, \dots, T_x$) is to the current decoder state $s_t$, producing raw **alignment scores** (also called attention scores) $e_{t,i}$. Higher scores indicate parts of the source input that are more important for the current target word.
2. **Normalize via Softmax into Attention Weights ($\alpha_{t,i}$):** The raw alignment scores are passed through a **Softmax** function to produce normalized **attention weights** $\alpha_{t,i}$, forming a valid probability distribution over the source positions that sums to $1$:
   $$
   \alpha_{t,i} = \frac{\exp(e_{t,i})}{\sum_{j=1}^{T_x} \exp(e_{t,j})}, \qquad \sum_{i=1}^{T_x} \alpha_{t,i} = 1
   $$
3. **Compute the Dynamic Context Vector ($c_t$):** Finally, we take the weighted sum of all encoder hidden states using the attention weights:
   $$
   c_t = \sum_{i=1}^{T_x} \alpha_{t,i} h_i
   $$

Let us unpack what $c_t$ gives the decoder. At step $t$, if source token $3$ receives attention weight $\alpha_{t,3} = 0.85$ while other positions receive tiny weights near $0$, then $c_t$ delivers a highly focused snapshot concentrated on $h_3$. At step $t + 1$, the weights shift dynamically to focus on whichever source words matter next—eliminating the $20$-token compression cliff on long, complex sentences.

### End-to-End Differentiability and Why Attention Led to Transformers

A crucial mathematical property of the attention mechanism is that all three steps—alignment scoring, Softmax normalization, and weighted summation—are **fully differentiable**. Consequently, the model learns *where to look* entirely automatically via end-to-end backpropagation alongside the rest of the network.

Even after attention cured the Seq2Seq bottleneck, however, recurrent networks retained one stubborn hardware and scalability limitation: **strict sequential processing**. Because an RNN, LSTM, or GRU must process a document word by word (waiting for $h_{t-1}$ before computing $h_t$), it **cannot parallelize computation across sequence positions**. Combined with the heavy parameter complexity of LSTMs, training on massive document collections remains slow. By stripping away recurrence and placing the attention mechanism at the core of a fully parallelizable architecture, researchers created the **Transformer**—the direct foundation of modern Generative AI.

### Recommended Readings

For deeper empirical comparisons and original derivations, refer to the GRU papers by Cho et al. (2014) and Chung et al., the foundational attention paper by Bahdanau, Cho, and Bengio (2015), and the Carnegie Mellon deep learning lecture materials.

---

# 4.4 Applications of Recurrent Neural Networks

Now that we have unpacked the theory, training stabilization, and gated architectures behind RNNs, let us see how these frameworks translate into real-world production systems. Across industries—from the predictive keyboard on your phone to automated power-grid forecasting—recurrent models rely on matching the right input-output configuration to the problem at hand.

## Core Production Configurations

Recall that every RNN derives its power from two pillars: the **hidden state** $h_t$ (carrying running context forward) and **shared weight matrices** (reusing the same $W$, $U$, and $V$ across every step for parameter efficiency). By choosing *when* outputs are emitted, engineers adapt this same backbone to three major production domains:

| Application Domain | RNN Configuration | Input-Output Pattern | Representative Use Cases |
| :--- | :--- | :--- | :--- |
| **Sentiment Analysis** | Many-to-One (Seq2Vec) | Processes entire token sequence; emits one classification prediction from the final hidden state. | Product reviews, social media tweets, customer support ticket triage. |
| **Text Generation** | Many-to-Many (Autoregressive) | Feeds seed tokens in and feeds each predicted token back as the next input. | Mobile autocomplete engines, conversational chatbots, code generation assistants. |
| **Time-Series Forecasting** | Many-to-Many / Sequential | Models historical numerical trajectories to forecast future values over time. | Financial stock forecasting, hourly power grid load prediction, climate & temperature modelling. |

## Sentiment Analysis (Many-to-One)

In **Sentiment Analysis**, the model receives a variable-length sequence of words—such as a movie review, tweet, or customer support ticket—and must assign an overall polarity label (positive, negative, or neutral).

This calls for a **Many-to-One** configuration. As each token enters the network, the hidden state updates step by step, accumulating the emotional tone and syntactic modifiers of the text. Crucially, the network emits **no intermediate output** during the middle of the sentence; instead, it waits until the entire sequence has been read and feeds only the **very final hidden state** $h_T$ into the classification layer. Because $h_T$ summarizes the whole sequence, the model accurately captures sentiment even when decisive descriptive words appear at the very end of a long review.

> [!example] Example: Many-to-One Sentiment Classification
> Trace how a Many-to-One RNN processes the four-word movie review *"the film was great"* to produce a sentiment prediction.

**Solution:**
The review is tokenized into $T = 4$ sequential inputs: $x_1 =$ *"the"*, $x_2 =$ *"film"*, $x_3 =$ *"was"*, and $x_4 =$ *"great"*.
1. At steps $t = 1, 2, 3$, the network updates its hidden states $h_1 \to h_2 \to h_3$ using shared weights without generating an output label, carrying forward the subject (*"the film"*) and verb context (*"was"*).
2. At step $t = 4$, the final token *"great"* combines with $h_3$ to produce the terminal hidden state $h_4$, which encodes the entire review's semantic and emotional summary.
3. Only $h_4$ is passed to the output classification layer, which evaluates the final sentiment—scoring **Positive** with a confidence score of $0.92$. $\blacksquare$

## Text Generation (Many-to-Many Autoregressive)

In **Text Generation**, the objective is to produce fluent, contextually coherent text one word or character at a time. This relies on a **Many-to-Many** architecture trained on next-token prediction.

At inference time, text generation operates as an **autoregressive chain**: you supply an initial **seed** prompt, the network predicts the probability distribution for the next token, and that predicted token is immediately fed back into the network as the input for the subsequent time step. Reusing its shared weight matrices across every iteration, the model unrolls an open-ended sequence that stays grammatically and contextually consistent—the foundational mechanism behind autocomplete systems, chatbots, and code assistants.

> [!example] Example: Autoregressive Next-Token Text Generation
> Trace how an autoregressive Many-to-Many RNN generates text starting from the seed prompt *"once upon a"*.

**Solution:**
The network processes the seed tokens sequentially so that its hidden state absorbs the fairy-tale phrasing context:
1. Feeding *"once"* predicts the next token *"upon"*.
2. Feeding *"upon"* (with the updated hidden state) predicts *"a"*.
3. Feeding *"a"* predicts *"time"*, extending the sequence to *"once upon a time"*.

At every step, each predicted output becomes the next step's input while the shared weights and running hidden state maintain fluency across the generated chain. $\blacksquare$

## Time-Series Forecasting

Because RNNs naturally capture how present values depend on historical trajectories, they are widely used for **Time-Series Forecasting** across quantitative industries:

- **Finance:** Investment algorithms analyze historical price sequences to forecast stock trajectories and market performance.
- **Utility Management:** Energy providers project hourly electrical power grid loads from past consumption curves to optimize electricity generation and distribution.
- **Meteorology and Climate Science:** Weather models analyze historical atmospheric measurements to model complex climate patterns and forecast temperature fluctuations over time.

## Deploying Gated Architectures in Production

Although vanilla RNNs cleanly illustrate recurrence, hidden states, and weight sharing, they are rarely deployed standalone in real-world production systems because of the vanishing gradient problem on long sequences. Reliable production deployments almost always substitute **gated architectures**:

- **LSTMs** when preserving complex, long-range dependencies via the protected cell-state highway is paramount.
- **GRUs** when a streamlined two-gate footprint with faster training times and comparable accuracy is preferred.

Whatever application is prototyped with a vanilla RNN—sentiment analysis, text generation, or forecasting—can be directly upgraded by dropping in LSTM or GRU layers.

---

# 4.5 Experiential Learning: Character-Level LSTM Text Generation in PyTorch

To bridge the sequence-modelling theory from Sections 4.1–4.4 with hands-on code, let us walk through the complete Week 4 Experiential Learning practical (`Module_4_EL_.ipynb`): building, training, and sampling from a **Character-Level LSTM** in PyTorch on a real Shakespeare corpus. Because language is inherently sequential—the probability of the next character depends on everything that came before—ordinary feedforward networks with no memory cannot capture these dependencies (Section 4.1), and plain RNNs struggle over long spans due to vanishing and exploding gradients (Section 4.2). By contrast, an LSTM cell (Hochreiter & Schmidhuber, 1997) uses its forget, input, and output gates to preserve context across long sequences, making it naturally suited to autoregressive text generation (Section 4.4): predict the next character, feed it back in, and repeat one character at a time.

## Situation, Objectives, and Environment Setup

### Pipeline Objectives and Architecture Overview

The practical lab guides us through an end-to-end self-supervised text-generation workflow consisting of six connected stages:

1. **Load and inspect** a real literary dataset from Kaggle (the Shakespeare corpus), backed by a resilient local fallback mechanism.
2. **Build a character-level vocabulary** from all unique characters and encode the raw text into a 1D PyTorch integer tensor.
3. **Prepare fixed-length training sequences** using a sliding-window `CharDataset` (where each target sequence is the input shifted right by one character) batched via PyTorch `DataLoader`.
4. **Implement a 2-layer character-level LSTM** (`CharLSTM`) in PyTorch following the modular `Embedding -> LSTM -> Linear` blueprint with inter-layer dropout.
5. **Train the network** with Cross-Entropy loss, the Adam optimizer, and gradient clipping, tracking the steady reduction in loss across batches and epochs.
6. **Generate new text autoregressively** from a seed prompt using temperature-controlled sampling, and **persist the trained checkpoint** (`char_lstm.pt`) for later inference.

### Environment Verification, Seeding, and Device Configuration

Before loading datasets or defining neural modules in PyTorch, always verify your runtime environment, PyTorch version, and compute accelerator (`cuda` vs. `cpu`) at the start of every session. Because every tensor operation, `DataLoader`, and recurrent module depends on PyTorch being properly configured, checking the installation first prevents subtle downstream environment errors. Equally important, we lock random seeds across Python's `random`, NumPy, and PyTorch (`SEED = 42`) so data shuffling, parameter initialization, and sampling remain reproducible.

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

In the notebook execution environment, this setup verified `PyTorch: 2.11.0+cpu | device: cpu`.

## Data Loading, Vocabulary Construction, and Sequence Preparation

### Corpus Loading and Fallback Strategy

The lab uses a **Shakespeare play corpus** (`Shakespeare_data.csv`), checking candidate paths in order—local working directory, a `data/` subfolder, and a remote Amazon SageMaker S3 bucket URI. Good engineering practice pairs external data loading with an embedded **fallback sample dataset** (`SAMPLE_FALLBACK`, repeating a brief *Coriolanus* excerpt $40$ times): if neither local nor remote storage is reachable, the loader gracefully falls back to the built-in text so the entire pipeline remains runnable and testable.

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

In the notebook run, the CSV loaded from S3 and yielded **$7{,}881{,}227$ total characters**. Notice an important subtlety in the preview output:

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

Because `Shakespeare_data.csv` did not contain a column literally named `"Lines"`, `load_csv_text()` triggered the `else` branch and flattened all `object`-type columns (play title, act/scene/line reference, speaker name, and spoken line) separated by newlines. That exact formatting shows up later in what the trained model learns to generate!

### Character-Level Vocabulary and Tensor Encoding

In a **character-level language model**, the vocabulary is simply the sorted set of every **unique character** appearing in the corpus (uppercase and lowercase letters, digits, punctuation, spaces, and newlines). Preprocessing transforms the raw string into numeric tensors in three steps:

1. Extract the sorted set of unique characters; its length defines the **vocabulary size** ($V = \text{vocab\_size} = 77$ for this Shakespeare corpus).
2. Construct two bidirectional lookup tables:
   - **Character-to-Index (`stoi`, i.e., `char_to_idx`):** encodes raw characters into integer IDs in $\{0, 1, \dots, V - 1\}$.
   - **Index-to-Character (`itos`, i.e., `idx_to_char`):** decodes predicted integer IDs back into readable characters during generation.
3. Convert the entire encoded integer sequence into a 1D **PyTorch tensor** of dtype `torch.long` (the integer type required by `nn.Embedding` and `nn.CrossEntropyLoss`).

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

This cell produced a vocabulary size of $V = 77$, an encoded tensor of shape `(7881227,)`, and verified round-trip encoding on `"First"`: `[28, 59, 68, 69, 70] -> First`.

### Sliding-Window Dataset and PyTorch DataLoader

How do we turn a single raw string of nearly eight million characters into supervised training examples without hand-labeling anything? **Next-token shifting!** We slice the encoded stream into overlapping fixed-length windows of length $T = \text{SEQ\_LEN} = 100$ characters (a tunable hyperparameter). For any starting index $i$:

- The **input sequence** $X$ is `data[i : i + SEQ_LEN]`.
- The **target sequence** $Y$ is `data[i + 1 : i + SEQ_LEN + 1]`—shifted exactly one character to the right.

At every position $t \in \{1, \dots, 100\}$, the model receives characters up to step $t$ and learns to predict character $t + 1$. This self-supervised framing means every single window provides $100$ prediction targets simultaneously!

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

Notice how `CharDataset` yields `len(data) - SEQ_LEN` $= 7{,}881{,}127$ overlapping training windows. Wrapping it in a PyTorch `DataLoader` with `batch_size=64`, `shuffle=True`, and `drop_last=True` (discarding any trailing partial mini-batch so every batch has uniform shape) produces $123{,}142$ batches per full epoch, with both input batch `xb` and target batch `yb` having shape `(64, 100)`.

## Character-Level LSTM Architecture and Regularization

### Layer Design, Hyperparameters, and Trainable Parameters

Rather than treating the recurrent model as a black box, `CharLSTM` explicitly chains three modular PyTorch layers—`Embedding -> LSTM -> Linear`—that map discrete character IDs into dense representations, evolve temporal memory through stacked LSTM cells, and project each step's hidden state back to vocabulary logits:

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

Look closely at two clean PyTorch design details here:
- `batch_first=True` configures `nn.LSTM` to accept tensors shaped `(batch, seq_len, features)` directly from `DataLoader` and `nn.Embedding`, avoiding manual transposes.
- `dropout=dropout if num_layers > 1 else 0.0` guards against PyTorch's warning when `num_layers == 1`, because PyTorch applies LSTM dropout *between* stacked recurrent layers rather than after the final layer.

The instantiated architecture and exact tensor flow are summarized below:

| Layer | PyTorch Module | Input Shape | Output Shape | Key Hyperparameters |
| :--- | :--- | :--- | :--- | :--- |
| **Embedding** | `nn.Embedding(77, 128)` | `(B, T)` | `(B, T, 128)` | $V = 77$, $d_{\text{embed}} = 128$ |
| **LSTM Backbone** | `nn.LSTM(128, 256, num_layers=2, batch_first=True, dropout=0.2)` | `(B, T, 128)` | `(B, T, 256)` + `(h_n, c_n)` | $d_{\text{hidden}} = 256$, $L = 2$, $p_{\text{drop}} = 0.2$ |
| **Linear Head** | `nn.Linear(256, 77, bias=True)` | `(B, T, 256)` | `(B, T, 77)` | Maps hidden states to $77$ logits |

Inspecting the instantiated model reports **$951{,}245$ trainable parameters**—weights that are actively updated by gradient descent during backpropagation (as opposed to **non-trainable parameters**, such as frozen pretrained weights or fixed buffers, which remain unchanged during training). Notice that because each LSTM layer houses $4$ internal weight transformations (forget, input, candidate, and output gates from Section 4.2), the $2$-layer LSTM backbone accounts for the overwhelming majority of those nearly one million parameters.

### Dropout and Long-Term Memory in LSTMs

Setting `dropout = 0.2` randomly switches off $20\%$ of activations between the first and second LSTM layers during training steps to combat overfitting, which is a common hazard in high-capacity multi-layer recurrent networks.

> [!note] Does Dropout Destroy Long-Term Memory in an LSTM? (From Review Q&A)
> **No.** A common misconception is that applying dropout permanently erases information stored in the LSTM. In reality, dropout does **not** remove neurons or permanently delete memory pathways from the network—it acts purely as a temporary stochastic **on/off switch** during training. A neuron switched off at one training step is switched back on at another, forcing the network not to over-rely on any single co-adapted pathway while keeping its long-term memory capacity intact.

## Training Loop, Loss Progression, and Autoregressive Inference

### Optimization Setup, Gradient Clipping, and Loss Convergence

Training treats next-character prediction at every time step as a $77$-class classification problem using **Cross-Entropy Loss** and the **Adam** optimizer. Crucially, notice two practical mechanics inside the training loop:

1. **Tensor Flattening for Cross-Entropy:** PyTorch's `nn.CrossEntropyLoss()` expects 2D predictions of shape `(N, C)` and 1D integer targets of shape `(N,)`. Therefore, we reshape `logits` from `(B, T, V)` to `(B * T, V)` (i.e., `(6400, 77)`) and `yb` from `(B, T)` to `(B * T,)` (i.e., `(6400,)`), computing average loss across all $6{,}400$ character predictions in the batch in one vectorized call.
2. **Gradient Clipping:** Right after `loss.backward()` and before `optimizer.step()`, we call `torch.nn.utils.clip_grad_norm_(model.parameters(), 5.0)`. This directly implements the **gradient clipping** stabilization rule from Section 4.2 with threshold $\tau = 5.0$, capping the global gradient norm so occasional exploding recurrent gradients cannot derail Adam updates.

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

Look at the actual loss progression logged across the $3$-epoch run (every $50$ batches):

| Epoch | Batch $0$ Loss | Batch $50$ Loss | Batch $100$ Loss | Batch $150$ Loss | Epoch Average Loss |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **Epoch 1** | $4.3465$ | $2.2199$ | $1.7561$ | $1.5090$ | **$1.9887$** |
| **Epoch 2** | $1.4490$ | $1.4009$ | $1.3259$ | $1.2553$ | **$1.3414$** |
| **Epoch 3** | $1.2550$ | $1.2874$ | $1.2554$ | $1.2206$ | **$1.2415$** |

That first batch loss of $4.3465$ is a fantastic sanity check! Before seeing any data, a randomly initialized model assigns roughly uniform probability $1 / 77$ to each character, whose theoretical Cross-Entropy loss is $\ln(77) \approx 4.3438$—almost an exact match. Within just $200$ batches per epoch across $3$ epochs, the average loss drops sharply from **$1.9887$ in Epoch $1$** to **$1.3414$ in Epoch $2$**, and down to **$1.2415$ by Epoch $3$**. This steady decline confirms that the character-level LSTM is rapidly learning orthographic patterns, word boundaries, punctuation, and dramatic script formatting, and lifting the `MAX_BATCHES` cap on a GPU can push the loss even lower.

### Temperature-Controlled Autoregressive Text Generation

Once trained, we switch the model into inference mode (`model.eval()` to disable dropout) wrapped in `@torch.no_grad()` (to skip gradient tracking and save memory) and generate brand-new text autoregressively:

1. **Seed Warm-Up:** Encode the initial seed string (e.g., `"First Citizen:\n"`) into a batch-size-$1$ tensor `(1, len(seed))` and pass it through `model(x)` to build up the LSTM's hidden and cell states `hidden = (h_n, c_n)` over the prompt.
2. **One-Step Autoregressive Loop:** Starting from the final character `last = x[:, -1:]`, repeatedly call `logits, hidden = model(last, hidden)` so the recurrent state carries forward step by step without reprocessing the entire prefix.
3. **Temperature Scaling & Multinomial Sampling:** Divide the final step's raw logits $z$ by a **temperature** scalar $T > 0$, convert to a probability distribution via Softmax, sample the next character index with `torch.multinomial`, decode it via `itos`, and feed it back as `last`:
   $$
   p_i = \frac{\exp(z_i / T)}{\sum_{j=1}^{V} \exp(z_j / T)}
   $$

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
> **Temperature** ($T > 0$) is an inference-time decoding hyperparameter—a **sampling knob**, *not* a training parameter—applied by dividing logits by $T$ before Softmax sampling to trade off conservatism against diversity:
> - **Low temperature** (e.g., near $0.1$ or $0.5$): sharpens the probability distribution around the highest-probability characters, yielding **more conservative**, safer, and more repetitive continuations.
> - **Higher temperature** (e.g., near $1.0$ or higher): flattens the distribution so lower-probability continuations are sampled more frequently, yielding **more creative and diverse**—but potentially noisier—text.

Below are the actual $300$-character continuations generated in the notebook from the seed `"First Citizen:\n"` after just $3$ capped epochs:

| Setting | Actual Generated Excerpt (Notebook Output) | Qualitative Behavior |
| :--- | :--- | :--- |
| **$T = 0.5$ (Conservative)** | `The Tempest` / `1.2.362` / `POMPEY` / `The recelvest the mind, where is a prince,` / `Titus Andronicus` / `5.2.102` / `MARCUS ANDRONICUS` / `Why, who will not not be I would propersanders and traitor` / `Twelfth Night` / `1.3.224` / `SICINIUS` / `Alas the nature to be heart for the better.` | Faithfully reproduces the CSV's play-title, act.scene.line, speaker, and dialogue structure with mostly real English words, though occasional repetition (`not not`) and invented spellings (`propersanders`) appear. |
| **$T = 1.0$ (Creative)** | `Must and Lost` / `3.1.74` / `Second Gentleman` / `your concuse of them love, wherefore therefore, no anights` / `Richard III` / `4.2.218` / `KING RICHARD II` / `That sake the blinding the brother, when thy vow you:` / `A Winters Tale` / `1.3.162` / `CHARMIAN` / `Sir--What thou do. more for these wish, what how, lew brother dow` | Produces bolder, more varied Shakespearean phrasing (`wherefore therefore`, `when thy vow you:`) and imaginative play titles (`Must and Lost`), at the cost of higher spelling noise (`concuse`, `anights`, `lew`). |

> [!example] Example: Effect of Temperature on Character-Level Text Generation
> After training the `CharLSTM` model on the Shakespeare corpus, you invoke the generation function twice on the same seed prompt: once with a low temperature (e.g., $T = 0.1$ or $T = 0.5$) and once with a higher temperature near $T = 1.0$. Compare the qualitative behavior of the two outputs.

**Solution:**
Dividing logits by a small temperature ($T = 0.1$–$0.5$) magnifies differences between top logits and the rest, so Softmax concentrates probability mass tightly onto the highest-likelihood characters. This produces conservative, structurally clean, and sometimes repetitive continuations (such as valid play names, act/scene numbers, and common words like *"Alas the nature to be heart for the better"* at $T = 0.5$, or nearly deterministic loops near $T = 0.1$). At $T = 1.0$, logits remain unsharpened, preserving a flatter probability distribution that samples less frequent continuations—producing noticeably more creative and varied phrasing while still capturing the stylistic cadence of the Shakespeare corpus, alongside increased spelling errors and grammatical drift. $\blacksquare$

## Model Persistence, Key Observations, and Practice Extensions

### Saving and Reloading Checkpoints

Once a trained model achieves strong performance, you should persist it to disk so it can be reloaded for inference without retraining from scratch. In PyTorch, best practice is to save a checkpoint dictionary (`char_lstm.pt`) containing not only `model.state_dict()`, but also the vocabulary lookup tables (`stoi`, `itos`) and architectural configuration (`vocab_size`) needed to reconstruct the exact model and decode its outputs later:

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

Notice how `map_location=device` ensures a checkpoint trained on a GPU can still be loaded seamlessly on a CPU (and vice versa), after which we re-instantiate `CharLSTM`, load the saved weights via `load_state_dict`, and immediately run `generate(...)` on new prompts.

### Key Experimental Takeaways

> [!summary] Core Lessons from the Character-Level LSTM Lab
> 1. **Self-Supervised Sequence Framing:** Shifting the target sequence by one character converts raw unlabeled text into millions of next-token prediction targets—no manual annotation required.
> 2. **Emergent Structural Learning:** As training loss drops, a character-level model progresses organically from near-random characters $\to$ spaces $\to$ short words $\to$ character names, act/scene numbering, and line breaks mirroring the play script format.
> 3. **Gated Memory Matters:** The LSTM's forget, input, and output gates allow it to retain context across $100$-character windows and maintain consistent play-script structure over long spans, which plain RNNs struggle to sustain.
> 4. **Temperature Is Strictly an Inference Knob:** Lower temperature ($\approx 0.5$) trades creativity for safer, more repetitive continuations, whereas higher temperature ($\approx 1.0+$) increases diversity and noise without altering trained weights.
> 5. **Scale Drives Quality:** Because a character-level model starts with zero built-in knowledge of words or grammar, output fluency improves markedly with larger corpora, wider/deeper models, and full-epoch GPU training (`MAX_BATCHES = None`).

### Required Practice Extensions: Model Evaluation and Architecture Benchmarking

> [!warning] Missing Production Step: Evaluate Before Saving
> The walkthrough notebook intentionally omits a formal **quantitative evaluation** phase between training and saving `char_lstm.pt`. In real workflows, you must always compute evaluation metrics (such as held-out validation/test Cross-Entropy loss or perplexity) on unseen data to verify generalization *before* persisting a checkpoint for downstream deployment.

Two structured follow-up exercises extend this experiential learning lab:
1. **Add Evaluation Metrics:** Split the corpus into training and held-out validation/test segments and implement a dedicated evaluation routine prior to saving `char_lstm.pt` to quantify how well the trained character-level LSTM generalizes on unseen text.
2. **Benchmark Recurrent Architectures:** Reuse the exact same Shakespeare dataset, `CharDataset` sliding-window pipeline, and training loop to train a **vanilla RNN** (`nn.RNN`) and a **GRU** (`nn.GRU`), then systematically compare loss convergence, training speed, parameter count, and generated text quality across all three architectures (RNN vs. GRU vs. LSTM).

---

# Skeleton Index

## 4.1 Introduction to Sequence Modelling and RNN Architecture

### Why Sequential Data Demands Time-Aware Models

**The Sequential Nature of Real-World Data**
- Explain why static models fail on inherently sequential real-world domains and give concrete examples across text, speech/audio, time-series, and video.

**Three Fundamental Limitations of Feedforward Networks (MLPs)**
- State and explain the three structural limitations that prevent standard MLPs/ANNs from modelling sequential data effectively.

**The Structural Breakthrough: Feedback Loops and Memory**
- Define a Recurrent Neural Network (RNN) and explain how the feedback loop resolves the limitations of feedforward networks.

### Sequence Modelling Architectural Paradigms

**Sequence Mapping Paradigms**
- Compare Sequence-to-Vector (Seq2Vec), Vector-to-Sequence (Vec2Seq), and Sequence-to-Sequence (Seq2Seq) in terms of input-output structure, mechanism, and real-world applications.

**The Evolutionary Arc of Sequence Modelling**
- Trace the historical evolution from MLPs to Transformers, identifying the key limitation each new architecture was designed to overcome.

### Inside the Recurrent Neural Network Architecture

**Structural Blueprint and the Hidden State**
- Define the hidden state $h_t$ and explain its role in the structural blueprint of an RNN.

**The Recurrent Update Rule**
- State the vanilla RNN hidden-state update equation, define every matrix, vector, and activation function involved, and explain how outputs are projected from the hidden state.

**Unrolling Through Time**
- Define unrolling through time and explain the two main purposes it serves for understanding and training RNNs.

**Weight Sharing Across Arbitrary Sequence Lengths**
- Identify the three shared weight matrices in a vanilla RNN, state their respective roles, and explain why weight sharing enables arbitrary sequence lengths and temporal generalization.
- **Worked Example:** Consider two sentences fed sequentially into the same RNN—Sentence A of length $4$ (*"She deposited cash bank."*) and Sentence B of length $10$ discussing a riverbank. Explain how a single RNN processes both inputs without changing its parameter count and how it preserves earlier context when reaching the final word.

## 4.2 Training RNNs and Long Short-Term Memory (LSTM) Networks

### Backpropagation Through Time (BPTT)

**Unrolled Gradient Computation and Shared-Weight Accumulation**
- Explain how Backpropagation Through Time (BPTT) computes gradients for a shared weight matrix $W$ across an unrolled sequence of length $T$.

**Linear Memory Growth and Chain-Rule Complexity**
- Analyze how the memory requirement of full BPTT scales with sequence length $T$ and explain why.

### Vanishing and Exploding Gradients

**Repeated Jacobian Multiplication and Spectral Radius Regimes**
- Write the chain-rule expression relating the gradient at an early hidden state to the final hidden state via Jacobian matrices.
- Analyze the three gradient stability regimes determined by the spectral radius of $W$ and explain the impact of each regime on convergence and learning.

**Short-Term Amnesia in Vanilla RNNs**
- Explain why vanilla RNNs suffer from short-term amnesia and state roughly how quickly their effectiveness degrades over time steps.

### Stabilization and Optimization Techniques

**Gradient Clipping for Exploding Gradients**
- State the gradient clipping rule, explain what geometric property of the gradient vector it preserves, specify its typical threshold range, and identify which gradient pathology it solves (and which it does not).
- **Worked Example:** Suppose at a training step during BPTT, the computed gradient vector is $g = [30,\; 40]^\top$, and the clipping threshold is set to $\tau = 5$. Determine whether clipping is triggered, compute the clipped gradient vector $g_{\text{clipped}}$, and verify that the gradient direction is preserved while its magnitude is capped.

**Truncated BPTT: Memory, Speed, and Overfitting Trade-Offs**
- Define Truncated BPTT, specify the typical truncation window range, and analyze its trade-offs in memory, speed, dependency length, and overfitting across vanilla RNNs, LSTMs, and GRUs.

### Long Short-Term Memory (LSTM) Networks

**The Cell State: A Protected Memory Highway**
- Define the LSTM cell state $C_t$ and explain how its interactions differ from those of a vanilla RNN hidden state.

**The Three Gating Mechanisms: Forget, Input, and Output Gates**
- Describe the activation functions and functional roles of the forget gate, input gate, candidate cell state, and output gate in an LSTM.

**Additive Cell-State Updates and Gradient Stability**
- State the LSTM cell-state and hidden-state update equations and explain mathematically why additive updates solve the vanishing gradient problem.

**Strengths, Computational Complexity, and Use Cases**
- Summarize the primary use cases of LSTMs and explain the computational complexity trade-off introduced by their internal gating structure.

## 4.3 Advanced RNN Architectures and Sequence-to-Sequence Models

### Gated Recurrent Units (GRUs)

**Simplifying the LSTM: Eliminating the Separate Cell State**
- Explain how the Gated Recurrent Unit (GRU) simplifies the LSTM architecture structurally.

**Update Gate, Reset Gate, and Candidate State Mechanics**
- Describe the roles of the reset gate, candidate hidden state, and update gate in a GRU, and state the linear interpolation equation for computing $h_t$.

**Comparing Vanilla RNN, LSTM, and GRU**
- Compare vanilla RNNs, LSTMs, and GRUs across memory representation, gating count, gradient stability, parameter count/speed, and production roles.

### Bidirectional Recurrent Architectures

**Capturing Past and Future Context Simultaneously**
- Define a Bidirectional RNN, explain how its forward and backward passes operate, and state how outputs combine directional context.
- **Worked Example:** Consider the sentence *"The bank was muddy."* Explain why a unidirectional left-to-right RNN struggles to disambiguate the token *"bank"* at step $t = 2$, and describe how a Bidirectional RNN resolves the ambiguity.

**Bidirectional GRUs (BiGRUs), Real-World Applications, and Streaming Limitations**
- Explain why BiGRUs are widely used in machine translation, NER, and speech recognition, and state the fundamental deployment constraint that rules out bidirectional models for real-time streaming tasks.

### Sequence-to-Sequence (Seq2Seq) Encoder-Decoder Models

**The Encoder-Decoder Framework and Autoregressive Generation**
- Describe the roles of the encoder, context vector, and autoregressive decoder in a Seq2Seq model, including how decoding terminates.

**The Fixed-Length Compression Bottleneck**
- Explain the fixed-length compression bottleneck in vanilla Seq2Seq models and state the approximate sentence length at which performance degrades sharply.

### The Attention Mechanism and the Road to Transformers

**Human Translation Intuition and Dynamic Context Vectors**
- Explain the human translation intuition behind attention and how dynamic context vectors overcome the static compression bottleneck.

**Three-Step Mathematical Mechanics of Attention**
- Derive and explain the three-step attention computation: alignment scores $e_{t,i}$, Softmax attention weights $\alpha_{t,i}$, and the dynamic context vector $c_t$.

**End-to-End Differentiability and Why Attention Led to Transformers**
- Explain why attention is trainable end-to-end and analyze the remaining sequential bottleneck of LSTMs and GRUs that motivated the shift to Transformer architectures.

## 4.4 Applications of Recurrent Neural Networks

### Core Production Configurations

**Matching Configurations to Tasks**
- Map sentiment analysis, text generation, and time-series forecasting to their corresponding RNN configurations and input-output patterns.

### Sentiment Analysis (Many-to-One)

**Many-to-One Classification Workflow**
- Explain how a Many-to-One RNN processes variable-length text for sentiment classification and why only the final hidden state is used.
- **Worked Example:** Trace how a Many-to-One RNN processes the four-word movie review *"the film was great"* to produce a sentiment prediction.

### Text Generation (Many-to-Many Autoregressive)

**Autoregressive Generation Workflow**
- Explain how an autoregressive Many-to-Many RNN generates coherent text from a seed prompt and list three real-world applications.
- **Worked Example:** Trace how an autoregressive Many-to-Many RNN generates text starting from the seed prompt *"once upon a"*.

### Time-Series Forecasting

**Temporal Modelling Across Industries**
- Describe three industry use cases of RNN-based time-series forecasting (finance, utility management, and meteorology).

### Deploying Gated Architectures in Production

**Production Readiness**
- Explain why production sequence systems replace vanilla RNNs with LSTMs or GRUs.

## 4.5 Experiential Learning: Character-Level LSTM Text Generation in PyTorch

### Situation, Objectives, and Environment Setup

**Pipeline Objectives and Architecture Overview**
- Outline the six end-to-end stages of building a character-level LSTM text generator in PyTorch and explain why LSTMs are suited to this task over feedforward networks and vanilla RNNs.

**Environment Verification, Seeding, and Device Configuration**
- Explain why verifying the PyTorch version, configuring the compute device, and setting random seeds across libraries are essential first steps in a PyTorch practical.

### Data Loading, Vocabulary Construction, and Sequence Preparation

**Corpus Loading and Fallback Strategy**
- Explain the purpose of maintaining an embedded fallback dataset when loading a text corpus from local or remote storage, and explain how CSV column selection affects the resulting raw text stream.

**Character-Level Vocabulary and Tensor Encoding**
- Describe how a character-level vocabulary is constructed, explain the roles of `stoi` (`char_to_idx`) and `itos` (`idx_to_char`), and state why encoded sequences must be stored as `torch.long` tensors.

**Sliding-Window Dataset and PyTorch DataLoader**
- Explain how a sliding-window `CharDataset` frames raw text as a self-supervised next-token prediction task using shifted pairs $(X, Y)$, derive its sample count in terms of corpus length and sequence length, and state the roles of `shuffle` and `drop_last` in `DataLoader`.

### Character-Level LSTM Architecture and Regularization

**Layer Design, Hyperparameters, and Trainable Parameters**
- Trace the tensor shapes through the three layers of `CharLSTM` (embedding, stacked LSTM, and linear head), explain the roles of `batch_first=True` and conditional inter-layer dropout, and distinguish trainable parameters from non-trainable parameters.

**Dropout and Long-Term Memory in LSTMs**
- Explain how dropout regularizes a multi-layer LSTM and analyze whether applying dropout destroys an LSTM's long-term memory.

### Training Loop, Loss Progression, and Autoregressive Inference

**Optimization Setup, Gradient Clipping, and Loss Convergence**
- Specify the loss function, tensor reshaping requirement, optimizer, gradient clipping step, and per-batch training cycle used to train `CharLSTM`.
- Explain how to sanity-check the initial random-baseline Cross-Entropy loss for a vocabulary of size $V$ and interpret loss progression across batches and epochs.

**Temperature-Controlled Autoregressive Text Generation**
- Describe the seed warm-up and step-by-step autoregressive sampling loop (including why `model.eval()` and `@torch.no_grad()` are used).
- Define sampling temperature $T$, state the temperature-scaled Softmax formula, explain whether $T$ is a training or inference parameter, and compare the qualitative effects of low versus high temperature values.
- **Worked Example:** After training the `CharLSTM` model on the Shakespeare corpus, you invoke the generation function twice on the same seed prompt: once with a low temperature (e.g., $T = 0.1$ or $T = 0.5$) and once with a higher temperature near $T = 1.0$. Compare the qualitative behavior of the two outputs.

### Model Persistence, Key Observations, and Practice Extensions

**Saving and Reloading Checkpoints**
- Specify all artifacts that should be saved in a PyTorch language-model checkpoint and trace the exact steps to reload the model across devices for inference.

**Key Experimental Takeaways**
- Trace the progression of linguistic structure learned by a character-level LSTM as loss decreases, and analyze how data size, model capacity, and training duration affect output quality.

**Required Practice Extensions: Model Evaluation and Architecture Benchmarking**
- Explain why quantitative evaluation on held-out data must precede checkpoint saving.
- **Practice Extension 1 (Add Evaluation Metrics):** Split the Shakespeare corpus into training and held-out validation/test segments and implement a dedicated evaluation routine prior to saving `char_lstm.pt` to quantify how well the trained character-level LSTM generalizes on unseen text.
- **Practice Extension 2 (Benchmark Recurrent Architectures):** Reuse the exact same Shakespeare dataset, `CharDataset` sliding-window pipeline, and training loop to train a vanilla RNN (`nn.RNN`) and a GRU (`nn.GRU`), then systematically compare loss convergence, training speed, parameter count, and generated text quality across all three architectures (RNN vs. GRU vs. LSTM).
