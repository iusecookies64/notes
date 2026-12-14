In Weeks 2 and 3, we conquered two-dimensional visual data by exploiting spatial structure: Convolutional Neural Networks slid shared filters across image grids, skip connections stabilized gradients across deep stacks of layers, and spatial encoder-decoder models like U-Net mapped images to pixel-level masks. Real-world intelligence, however, rarely lives only in static snapshots. Language, speech, sensor telemetry, and financial markets unfold along a fundamentally different geometry—**ordered, variable-length sequences**, where the meaning of what arrives *now* depends heavily on what arrived *before*.

This week follows the continuous engineering story of how deep learning learned to handle time and memory. We begin in Section 4.1 by uncovering why feedforward networks fail on sequences and how a single feedback loop gives rise to the vanilla **Recurrent Neural Network (RNN)**. In Section 4.2, we train unrolled RNNs via **Backpropagation Through Time (BPTT)**, diagnose why long horizons trigger vanishing or exploding gradients, and see how **Long Short-Term Memory (LSTM)** cells cure short-term amnesia with a gated memory highway. Section 4.3 streamlines gating into **GRUs**, unlocks future context with **Bidirectional** models, exposes the compression wall of **Seq2Seq Encoder-Decoders**, and introduces the **Attention** breakthrough that paved the road to Transformers. Finally, Section 4.4 maps these mechanisms onto production tasks—sentiment analysis, text generation, and forecasting—before Section 4.5 puts everything into working PyTorch code by training a character-level Shakespeare LSTM from scratch.

# 4.1 Introduction to Sequence Modelling and RNN Architecture

## Why Sequential Data Demands Time-Aware Models

Suppose someone walks up to you and says a single word: *"bank."* What image pops into your head? Are you picturing a financial institution holding cash deposits, the muddy edge of a river, or the banked turn of a road or aircraft? Without knowing what came before and what comes after, an isolated data point is completely blind. The real world does not unfold as a collection of disconnected snapshots; it unfolds continuously over time, where order and context give individual observations their meaning.

Standard deep learning architectures like the Multilayer Perceptrons (MLPs) we studied in Week 1 are fundamentally frozen in time—they treat each input as a static, self-contained feature vector. **Sequence modelling** breaks through this static constraint by giving neural networks a sense of order, temporal continuity, and memory. In sequence modelling, we feed a stream of discrete units called **tokens** (such as words, subwords, or individual characters in text, or sampled measurements in audio and sensor streams) into the network one step at a time, first translating discrete symbols like words or characters into numerical vectors (often dense learned vectors called **embeddings**) that linear algebra can operate on. This temporal framing serves as the bedrock upon which modern deep learning and generative AI systems are built.

### The Sequential Nature of Real-World Data

Across nearly every real-world modality, scrambling the chronological order of elements destroys the underlying information:

- **Text and Natural Language:** The strict ordering of words dictates grammatical structure and semantic meaning. A word like *"bank"* carries completely different meanings depending on whether earlier or later words discuss financial deposits or a body of water.
- **Speech and Audio:** An isolated slice of a physical sound wave holds zero semantic weight on its own. Recognizable **phonemes** (the smallest distinct units of spoken sound), words, and vocal inflections emerge only when acoustic signals unfold along an exact temporal timeline.
- **Time-Series Data:** Weather trends, climate patterns, manufacturing sensor streams, hourly electrical grid loads, and financial markets are strictly defined by how their current measurements evolve relative to past trajectories.
- **Motion and Video:** A video is a temporal sequence of static image frames; meaningful narratives and motion exist solely because those frames occur in a specific chronological order. Scramble the frames, and the narrative disappears.

### Three Fundamental Limitations of Feedforward Networks (MLPs)

Why can we not simply flatten a sequence and feed it into a traditional Artificial Neural Network (ANN) or Multilayer Perceptron (MLP)? Feedforward networks run into three structural walls when confronted with sequential data:

1. **Fixed Input Dimensions:** An MLP demands a fixed-size input vector whose dimensionality is locked in before training begins. Real-world sequences, however, have variable lengths—one sentence may contain $4$ or $5$ words while another contains $10$ or $100$. Trying to force variable-length sequences into a fixed window via **padding** (appending dummy filler values to short inputs) or **cropping** (truncating long inputs) either wastes computation on empty slots or silently discards crucial information.
2. **Complete Absence of Memory:** Standard feedforward networks process every input sample independently. Once an input travels forward from the input layer to the output layer, the internal activations are cleared out before the next calculation begins. The network handles step $2$ as if step $1$ never occurred—so by the time it reaches the fifth sentence in a passage, it has zero recollection of what appeared in the first sentence.
3. **No Parameter Sharing Across Positions:** In a standard MLP, every input coordinate has its own dedicated weights. A linguistic pattern or phrase learned at position $1$ in a sequence cannot automatically transfer to recognize the exact same pattern at position $5$, because different neurons and weights govern those two slots. Worse still, assigning unique weights to every position across long text or audio sequences creates a massive pool of parameters that becomes computationally prohibitive and fails to generalize across temporal positions.

### The Structural Breakthrough: Feedback Loops and Memory

To overcome all three limitations at once, we need an architecture that accepts dynamic input lengths, maintains a running internal memory of past steps, and reuses the same learned weights across time. **Recurrent Neural Networks (RNNs)** achieve this through one remarkably elegant architectural addition: the **feedback loop**.

> [!abstract] Definition: Recurrent Neural Network (RNN)
> A **Recurrent Neural Network (RNN)** is a neural architecture designed for sequential data in which hidden layer activations are fed back into the hidden layer itself across consecutive time steps. Through this recurrent feedback loop and a shared set of weight matrices, the output at any step $t$ depends not only on the current input $x_t$ but on the entire history of inputs encountered up to time $t$.

Whereas data in a feedforward network travels strictly in one direction from input to output, an RNN cycles its internal representation forward through time. Because the exact same recurrent operation repeats at every tick $t$ of the sequence—literally *recurring* as each new token arrives—the network can process sequences of arbitrary length while preserving contextual continuity.

## Sequence Modelling Architectural Paradigms

Because an RNN applies the same recurrent cell at every time step rather than locking into a single fixed input-output layout, we can choose *when* to feed inputs in and *when* to read predictions out. Depending on whether the input, the output, or both form sequences, recurrent networks naturally give rise to three core architectural paradigms:

| Paradigm | Mapping Structure | How It Works | Typical Applications |
| :--- | :--- | :--- | :--- |
| **Sequence-to-Vector (Seq2Vec)** | Many-to-One | Ingests a variable-length input sequence step by step and condenses it into a single fixed-size vector for prediction. | Sentiment classification, topic classification, customer review analysis. |
| **Vector-to-Sequence (Vec2Seq)** | One-to-Many | Takes a single static vector (such as an image embedding extracted by a CNN from Weeks 2–3) and decodes it step by step into an ongoing output sequence. | Image captioning, conditional text generation. |
| **Sequence-to-Sequence (Seq2Seq)** | Many-to-Many | Maps an input sequence of one length to an output sequence of a potentially different length. | Machine translation (e.g., German to English), document summarization, text generation. |

Notice how flexible this design is: the exact same recurrent memory mechanism can compress an entire customer review into a single sentiment label, expand a static feature vector from a CNN into a fluent descriptive caption, or translate a sentence from one language into another with a completely different word count.

### The Evolutionary Arc of Sequence Modelling

Studying RNNs is far more than a historical warm-up—it forms the conceptual skeleton of modern AI. Sequence modelling evolved through a tight chain of architectural innovations, where each generation was invented specifically to fix a concrete failure mode of its predecessor:

$$
\text{MLP (ANN)} \longrightarrow \text{RNN} \longrightarrow \text{LSTM / GRU} \longrightarrow \text{Transformers}
$$

- **MLP to RNN:** Introduced feedback loops, internal hidden-state memory, dynamic input lengths, and parameter sharing across time.
- **RNN to LSTM / GRU:** Resolved the severe vanishing-gradient and short-term memory limitations of vanilla RNNs through specialized learnable gating mechanisms.
- **LSTM / GRU to Transformers:** Overcame the strict word-by-word sequential processing bottleneck of recurrent models through attention mechanisms, giving rise to modern generative AI models (such as GPT) and agentic AI systems.

> [!note] Why Deep Foundations Matter for Generative AI
> Phenomena like vanishing gradients, exploding gradients, sequence representation, and attention scores did not disappear with the arrival of large generative models. Understanding how each recurrent architecture solves a concrete mathematical or structural failure directly equips you to understand, debug, and build modern Transformer-based systems.

## Inside the Recurrent Neural Network Architecture

Now that we see *why* feedback loops unlock sequence modelling and *what* input-output shapes they support, let us open the hood and inspect the exact mathematical machinery running inside a vanilla RNN at every time step.

### Structural Blueprint and the Hidden State

At first glance, an RNN resembles a familiar feedforward network: an input layer passes features into a hidden layer, which feeds into an output layer. The defining structural difference is the recurrent connection looping from the hidden layer right back into itself. That loop preserves the activations computed at step $t - 1$ and hands them back into the hidden layer alongside the fresh external input $x_t$ arriving at step $t$.

The numerical vector carried along this feedback loop is called the **hidden state**, denoted $h_t$.

> [!abstract] Definition: Hidden State ($h_t$)
> The **hidden state** $h_t$ is the internal running operating memory of an RNN at time step $t$—a dense numerical vector of fixed size summarizing everything the network has observed from the start of the sequence up through step $t$.

Think of $h_t$ as a running scratchpad of fixed size (say, $256$ numbers) that the network updates after reading each new token. Before reading the first token $x_1$, the network starts with a blank initial hidden state $h_0$ (typically a vector of zeros). As it reads the three-word phrase *"deposit"*, *"cash"*, *"bank"*, step $1$ writes financial context into $h_1$; step $2$ blends *"cash"* with $h_1$ to sharpen that financial representation inside $h_2$; and step $3$ blends *"bank"* with $h_2$ so $h_3$ encodes a financial institution rather than a riverbank. Had the first two tokens been *"muddy"* and *"river"*, the exact same hidden-state slots would have accumulated an entirely different aquatic context by step $3$.

> [!note] Watch for an Overloaded Term: "State"
> Deep learning reuses the word **state** in distinct ways. Inside a vanilla RNN, the **hidden state** $h_t$ is simply the internal activation vector carrying working memory from one time step to the next. In Section 4.2, LSTMs split memory into two separate vectors—a working **hidden state** $h_t$ and a protected **cell state** $C_t$. Later in the course (Week 11, Reinforcement Learning), **state** shifts meaning again to describe the observable configuration of an external environment an agent interacts with, rather than a neural layer's internal activations.

### The Recurrent Update Rule

How does the network mathematically blend its past summary $h_{t-1}$ with the fresh incoming vector $x_t$? At every time step $t$, the RNN computes its updated hidden state via the **recurrent update rule**:

> [!abstract] Definition: Vanilla RNN Recurrent Update Rule
> At each time step $t$, the hidden state $h_t$ is computed from the previous hidden state $h_{t-1}$ and the current input vector $x_t$ according to:
> $$
> h_t = f(W h_{t-1} + U x_t)
> $$
> where:
> - $x_t$ is the fresh incoming input vector (such as a token embedding or numerical sensor reading) at time step $t$,
> - $h_{t-1}$ is the stored hidden state vector carried forward from time step $t-1$,
> - $U$ is the **input-to-hidden** weight matrix projecting the current input $x_t$ into the hidden-state dimension,
> - $W$ is the **hidden-to-hidden** (state-to-state) transition weight matrix transforming past memory $h_{t-1}$ to carry relevant history forward, and
> - $f$ is an element-wise nonlinear activation function, typically $\tanh$ (which squashes values into $(-1, 1)$ so activations stay bounded) or $\text{ReLU}$.

Let us translate every piece of this formula into plain English. The matrix-vector product $W h_{t-1}$ asks: *"Given everything we remembered up to the previous step, what parts of that history should carry forward now?"* Meanwhile, $U x_t$ asks: *"What new evidence is arriving at the current step?"* Adding these two vectors element by element fuses old context with new evidence, and passing the sum through the nonlinearity $f$ produces the updated hidden state $h_t$—preventing consecutive linear steps from collapsing into a single linear transformation and capturing rich nonlinear relationships across time.

Whenever the task calls for an output prediction $y_t$ at step $t$ (whether at every step in a Many-to-Many model or only at the final step $T$ in a Many-to-One model), a third learnable matrix $V$—the **state-to-output** weight matrix—projects $h_t$ from hidden space into the task's output space (such as class scores or next-token probabilities).

### Unrolling Through Time

A compact diagram showing a circular arrow looping back onto a single hidden block is neat, but how do we trace information across a $100$-word sentence—or run backpropagation to compute gradients? We perform **Unrolling Through Time** (also called *unfolding*).

> [!abstract] Definition: Unrolling Through Time
> **Unrolling through time** expands an RNN's recursive feedback loop horizontally across $T$ time steps into a chain of $T$ identical computational layers—one copy of the recurrent cell for each step of the input sequence.

Unrolling converts the compact recursive loop into a familiar directed, feedforward-style computational graph stretching from step $1$ to step $T$. That horizontal expansion achieves two essential goals:

1. **Clarity of Information Flow:** It makes visually and mathematically explicit how an early token $x_1$ travels step by step through $h_1 \to h_2 \to \dots \to h_T$ to shape a prediction at step $T$.
2. **Trainability via Backpropagation:** Once laid out as an acyclic computational graph, we can apply the chain rule backward from the loss at later steps all the way back through earlier steps to update the network's weights.

> [!note] Watch for an Overloaded Term: "Depth"
> In Weeks 1–3, **depth** meant stacking multiple distinct hidden layers vertically from input to output. In sequence models, **depth** splits into two orthogonal directions: **temporal depth** (unrolling a *single* recurrent cell horizontally across $T$ time steps) and **vertical depth** (stacking multiple separate recurrent layers on top of one another, such as the $2$-layer LSTM we build in Section 4.5). Even a $1$-layer vanilla RNN unrolled over $T = 100$ tokens behaves like a $100$-layer-deep computational graph along the time axis!

### Weight Sharing Across Arbitrary Sequence Lengths

Seeing an RNN unrolled across $100$ or $2000$ time steps immediately raises a practical worry: *if unfolding turns one cell into hundreds of horizontal layers, does our parameter count explode?*

No—and the reason is **Weight Sharing**, a principle you already met in Week 2's CNNs, now adapted from space to time. In a CNN, weight sharing slid the exact same convolutional filter across 2D spatial positions $(x, y)$ so an edge detector worked anywhere in an image. In an RNN, weight sharing reuses the **exact same three weight matrices** at every single time step $t = 1, \dots, T$, regardless of whether a sequence has length $T = 4$, $T = 100$, or $T = 2000$:

- **$U$ (Input-to-State):** Maps every incoming token vector $x_t$ into the hidden space.
- **$W$ (State-to-State):** Governs the recurrent memory transition from $h_{t-1}$ to $h_t$.
- **$V$ (State-to-Output):** Projects the hidden state $h_t$ to the output prediction space.

Because these three matrices are tied across the entire timeline, the model's parameter count stays completely fixed no matter how long the sequence grows. Even better, tying weights across time gives the model **temporal generalization**: a grammatical pattern or trend learned near the start of a sentence is immediately recognized if it appears near the middle or end.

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

Unrolling an RNN through time hands us a clean computational graph, which seems to promise straightforward training with standard backpropagation. Yet the moment we actually send error gradients backward through that horizontal chain of shared weights, a deep linear-algebraic trap snaps shut. Let us examine how RNN training works—and why vanilla RNNs break down over long horizons.

---

# 4.2 Training RNNs and Long Short-Term Memory (LSTM) Networks

Unrolling a recurrent network through time gives it memory and a trainable computational graph, yet training a vanilla RNN turns out to be mathematically treacherous. When an error signal must travel backward across dozens or hundreds of time steps, elementary linear algebra begins to work against us. Understanding *why* gradients blow up or vanish—and how engineers tamed both pathologies—leads directly to one of the most influential architectures in deep learning: the **Long Short-Term Memory (LSTM)** network.

## Backpropagation Through Time (BPTT)

To train an unrolled RNN, we extend standard feedforward backpropagation into an algorithm called **Backpropagation Through Time (BPTT)**. Rather than introducing a brand-new calculus rule, BPTT simply applies the familiar chain rule from Week 1 backward along the horizontally unrolled computational graph from the final time step $T$ back to step $1$.

### Unrolled Gradient Computation and Shared-Weight Accumulation

In the forward pass, the RNN unrolls across all $T$ time steps, computing hidden states $h_1, h_2, \dots, h_T$ and outputs, and evaluates the total loss $L$ (the scalar error measuring how far the network's predictions fell from the ground truth). In the backward pass, BPTT reverses that journey, propagating error derivatives step by step backward from time $T$ toward time $1$.

There is one crucial twist compared to a standard feedforward network: because the transition weight matrix $W$ (along with $U$ and $V$) is **shared across every single time step**, the exact same entries of $W$ influence the loss at step $1$, step $2$, and every step up to $T$. By the multivariable chain rule, whenever a single parameter feeds into multiple points of a computational graph, its total gradient equals the **sum** of the individual partial derivative contributions arriving from every point where it was used:

$$
\frac{\partial L}{\partial W} = \sum_{t=1}^{T} \left( \frac{\partial L}{\partial W} \right)_t
$$

Reading this equation in plain English: $\frac{\partial L}{\partial W}$ is the total gradient we hand to our optimizer to update the shared matrix $W$; each term $\left(\frac{\partial L}{\partial W}\right)_t$ is the sensitivity of the loss to how $W$ behaved specifically at time step $t$; and the summation $\sum_{t=1}^{T}$ adds all $T$ per-step signals together into one unified weight update.

### Linear Memory Growth and Chain-Rule Complexity

Because each hidden state $h_t$ structurally depends on the previous hidden state $h_{t-1}$, computing how a late error affects an early hidden state forces BPTT to apply the chain rule repeatedly across every intermediate time step between them.

To evaluate those local derivatives during the backward pass, full BPTT must keep all intermediate hidden states $h_1, h_2, \dots, h_T$ cached in memory throughout the forward pass. As a result, the memory footprint of full BPTT grows **linearly** with the sequence length $T$—written $O(T)$ in asymptotic complexity notation—meaning doubling the sequence length doubles the memory required. When sequences span thousands of tokens, full BPTT quickly becomes computationally and memory prohibitive.

## Vanishing and Exploding Gradients

Memory cost aside, why does this long chain of derivatives make vanilla RNNs notoriously hard to train? Think about what happens when you repeatedly multiply a single scalar $a$ by itself across dozens of steps. If $a = 2.0$, after just $50$ steps $2.0^{50} \approx 1.13 \times 10^{15}$ explodes into astronomical numbers; if $a = 0.5$, then $0.5^{50} \approx 8.9 \times 10^{-16}$ collapses to numerical zero. Even a barely noticeable deviation from $1$ compounds dramatically over $100$ steps: if $a = 1.05$, then $1.05^{100} \approx 131.5$ blows up rapidly, whereas if $a = 0.95$, then $0.95^{100} \approx 0.0059$ shrinks to less than a hundredth of its original strength. Exactly the same compounding effect happens with matrices during BPTT.

### Repeated Jacobian Multiplication and Spectral Radius Regimes

Consider the error gradient flowing from the final step $T$ all the way back to the very first hidden state $h_1$. Applying the multivariable chain rule step by step across the unrolled graph expresses this gradient as the final error gradient multiplied by a product of $T - 1$ **Jacobian matrices**—one matrix per time step:

$$
\frac{\partial L}{\partial h_1} = \frac{\partial L}{\partial h_T} \prod_{t=2}^{T} \frac{\partial h_t}{\partial h_{t-1}}
$$

Let us unpack every piece of this formula:
- $\frac{\partial L}{\partial h_1}$ is the gradient reaching step $1$—the learning signal telling the network how to adjust early memory representations.
- $\frac{\partial L}{\partial h_T}$ is the gradient originating from the loss at the final time step $T$.
- Each factor $\frac{\partial h_t}{\partial h_{t-1}}$ is a **Jacobian matrix**: a square grid of partial derivatives recording how a tiny nudge to each coordinate of the previous hidden state $h_{t-1}$ alters each coordinate of the current hidden state $h_t$.
- The product symbol $\prod_{t=2}^{T}$ multiplies all $T - 1$ of those Jacobian matrices together in sequence as the signal travels backward through time.

What lives inside each individual Jacobian factor $\frac{\partial h_t}{\partial h_{t-1}}$? Differentiating the recurrence $h_t = f(W h_{t-1} + U x_t)$ reveals that every single Jacobian directly contains the **shared state-to-state transition matrix $W$** multiplied by the **derivative of the activation function** $f'$ (such as $\tanh'$, whose slope is at most $1$ and shrinks toward $0$ whenever pre-activations become large). Because $\tanh'(z) \le 1$, the **spectral radius** of $W$, denoted $\rho(W)$—defined as the largest absolute eigenvalue of $W$, which intuitively measures the maximum factor by which $W$ can stretch or shrink a vector along any direction in one step—governs the norm of each Jacobian factor.

When we multiply these Jacobians together $T - 1$ times across a long sequence—say $T = 100$ tokens—even a tiny deviation of $\rho(W)$ above or below $1$ compounds exponentially, creating three distinct stability regimes:

| Spectral Radius Regime | Gradient Behavior Over Time | Effect on Training |
| :--- | :--- | :--- |
| $\rho(W) > 1$ | **Exploding Gradients:** Gradients grow exponentially with each backward step. | Weight updates jump wildly and diverge, destroying numerical stability and preventing convergence. |
| $\rho(W) < 1$ | **Vanishing Gradients:** Gradients shrink exponentially toward zero with each backward step. | Error signals from later steps disappear before reaching early steps; early weights stop updating and long-term dependencies cannot be learned. |
| $\rho(W) \approx 1$ | **Stable Zone:** Gradients neither blow up nor collapse. | Signals propagate cleanly across time, but maintaining this balance in practice requires careful initialization or gated architectures like LSTMs and GRUs. |

### Short-Term Amnesia in Vanilla RNNs

The vanishing gradient regime carries a devastating practical consequence: standard vanilla RNNs possess **short-term memory**, not long-term memory. Because the single hidden vector $h_t$ is repeatedly compressed and overwritten through $W$ and $f$ at every step while backward gradients decay exponentially toward zero, early context dissolves into noise.

Imagine reading a $200$-page mystery novel where a crucial clue appears on page $1$, or reading $50$ pages of filler text and being asked to recall the subject of the very first sentence. At step $200$, a vanilla RNN might still recall step $150$, yet completely forget step $0$. Empirically, gradient magnitudes collapse so steeply backward through time that standard vanilla RNNs lose effectiveness after roughly **$10$ time steps**, making them incapable of capturing long-range dependencies in language, speech, or time-series data out of the box.

## Stabilization and Optimization Techniques

Before redesigning the recurrent cell itself, deep learning practitioners developed two essential training-time engineering fixes: **Gradient Clipping** to arrest exploding gradients, and **Truncated BPTT** to manage memory, speed, and overfitting.

### Gradient Clipping for Exploding Gradients

Exploding gradients cause sudden, massive parameter spikes that throw optimization off a cliff—one bad step can push weights into `NaN` territory and ruin hours of training. **Gradient Clipping** tames these runaway updates with a clean norm-rescaling safeguard.

> [!abstract] Definition: Gradient Clipping
> Let $g$ denote the gradient vector across model parameters, $\|g\|$ denote its **Euclidean ($L_2$) norm** (its overall length in parameter space), and $\tau > 0$ be a chosen maximum norm threshold. Whenever $\|g\|$ exceeds $\tau$, **gradient clipping** rescales $g$ down according to:
> $$
> g \leftarrow \frac{\tau}{\|g\|} g \quad \text{whenever } \|g\| > \tau
> $$

Unpacking the fraction $\frac{\tau}{\|g\|}$ reveals why this rule is so geometrically clean. Whenever the gradient's length $\|g\|$ (the denominator) exceeds our safety ceiling $\tau$ (the numerator), the ratio $\frac{\tau}{\|g\|}$ is a positive scalar strictly less than $1$. Multiplying the entire vector $g$ by that single positive scalar **preserves the exact direction** of steepest descent while shrinking its **magnitude** to equal $\tau$ exactly. In practice, $\tau$ is typically chosen in the range $1 \le \tau \le 5$: a smaller $\tau$ clips more aggressively, so the threshold is tuned per task. Because clipping requires only a single norm computation per training step, it adds negligible overhead and has become a universal safeguard for training recurrent networks (we will invoke it directly in our PyTorch lab in Section 4.5).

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

Gradient clipping stops explosions, but it does nothing to shrink the $O(T)$ memory footprint of backpropagating through a sequence of thousands of tokens. The practical solution is **Truncated BPTT**.

> [!abstract] Definition: Truncated Backpropagation Through Time (Truncated BPTT)
> In **Truncated BPTT**, the network still executes the **forward pass** across the entire sequence (allowing hidden states to carry long-range context forward), but during the **backward pass**, gradient propagation is cut off after a fixed window of $k$ time steps.

Typically, the truncation horizon $k$ is set between $20$ and $200$ steps. This creates a clean engineering trade-off: the network cannot learn parameter updates driven by gradient dependencies longer than $k$ steps, yet memory consumption drops from $O(T)$ to $O(k)$ and training speeds up dramatically—an approximation that works remarkably well across most real-world tasks.

> [!note] Practical Insights on Truncated BPTT (From Review Q&A)
> Beyond saving memory and compute, Truncated BPTT serves two additional practical purposes:
> 1. **Avoiding Futile Long-Horizon Updates in Vanilla RNNs:** Since a vanilla RNN loses early memory well before $200$ steps anyway, cutting off backpropagation avoids wasting computation on decayed gradients.
> 2. **Mitigating Overfitting in Complex Models (Such as LSTMs):** Unrestrained backpropagation over very long sequences can cause high-capacity architectures like LSTMs to memorize the training data and overfit. Truncating backpropagation after a controlled number of steps acts as a practical brake against overfitting in LSTMs, whereas simpler architectures like GRUs generally require less aggressive truncation for overfitting alone.

Gradient clipping tames explosions and Truncated BPTT tames memory, yet neither fix addresses the deepest flaw in the vanilla RNN: repeated multiplication by $W$ still erases long-range gradients. How can we redesign the recurrent cell itself so gradients cruise across hundreds of time steps intact? Recall how Week 3's ResNet rescued deep CNNs by adding an **additive skip connection** that let gradients bypass multiplicative decay. Long before ResNets, researchers discovered the temporal equivalent of that exact principle.

## Long Short-Term Memory (LSTM) Networks

In 1997, Sepp Hochreiter and Jürgen Schmidhuber introduced a landmark architectural solution to the vanilla RNN's vanishing-gradient pathology: the **Long Short-Term Memory (LSTM)** network. Rather than forcing a single hidden vector to juggle both long-term storage and immediate step-by-step nonlinear transformations, the LSTM separates those two jobs cleanly.

### The Cell State: A Protected Memory Highway

The defining innovation of the LSTM is a dedicated second memory vector called the **Cell State**, denoted $C_t$, which runs straight across the top of the unrolled network like a conveyor belt or express highway.

> [!abstract] Definition: LSTM Cell State ($C_t$)
> The **cell state** $C_t$ is a dedicated, protected long-term memory highway running straight across an LSTM across all time steps ($C_{t-1} \to C_t$). Unlike the vanilla hidden state, which is rewritten through nonlinear matrix multiplications at every step, the cell state is updated only through controlled linear operations (element-wise scaling and addition), allowing critical information to persist intact across hundreds of time steps.

Notice how cleanly this distinguishes the two vectors carried between steps of an LSTM:
- The **cell state $C_t$** is **long-term archival memory**—an express highway running directly from page $1$ of our mystery novel to page $200$. Minor details enter and leave only at controlled highway interchanges, so a clue written on page $1$ can cruise undisturbed to the final chapter.
- The **hidden state $h_t$** is **short-term working memory**—a selective readout extracted from $C_t$ at step $t$ to expose only what is relevant for the current prediction and the next step's gating decisions.

### The Three Gating Mechanisms: Forget, Input, and Output Gates

How does an LSTM decide what stays on the conveyor belt, what new facts get written onto it, and what gets read out into $h_t$? It relies on **three learnable gating mechanisms**. In sequence modelling, a **gate** is simply a tiny neural layer with a **sigmoid** ($\sigma$) activation function outputting a vector of numbers smoothly bounded between $0$ and $1$. Each entry of a gate vector acts like a continuous dimmer switch for the corresponding memory slot: a value near $0$ closes the valve (*"block or erase"*), while a value near $1$ opens it wide (*"keep or pass completely"*).

At each time step $t$, all three gates inspect the concatenation of the previous working memory $h_{t-1}$ and the current input $x_t$:

1. **Forget Gate ($f_t$):** Passes $x_t$ and $h_{t-1}$ through a sigmoid layer to decide which slots of the old cell state $C_{t-1}$ to erase and which to preserve. A gate entry near $0$ signals *"completely forget this slot"* (for example, forgetting the gender of a previous sentence's subject when a new sentence introduces a new subject), while an entry near $1$ signals *"keep intact."*
2. **Input Gate ($i_t$) and Candidate Cell State ($\tilde{C}_t$):** Decides what fresh information deserves to be written onto the memory highway using two parallel branches:
   - A $\tanh$ layer generates a vector of proposed new **candidate values** $\tilde{C}_t \in (-1, 1)$—using $\tanh$ rather than sigmoid so proposals can be either positive or negative increments to memory.
   - A sigmoid **input gate** $i_t \in (0, 1)$ filters those candidate values slot by slot, scaling down noisy proposals toward $0$ and admitting important new facts near $1$.
3. **Output Gate ($o_t$):** Determines how much of the updated cell state $C_t$ should be exposed as the working hidden state $h_t$ for the current output prediction and the next step's gate calculations. It squashes $C_t$ into $(-1, 1)$ through a $\tanh$ activation and filters it element by element through the sigmoid output gate $o_t$ so only contextually relevant memory surfaces right now.

| LSTM Component | Activation Function | Functional Role |
| :--- | :--- | :--- |
| **Forget Gate ($f_t$)** | Sigmoid ($\sigma \in (0, 1)$) | Controls how much of the previous cell state $C_{t-1}$ to retain ($1$) vs. erase ($0$). |
| **Input Gate ($i_t$)** | Sigmoid ($\sigma \in (0, 1)$) | Controls how much of the new candidate information $\tilde{C}_t$ to write into memory. |
| **Candidate State ($\tilde{C}_t$)** | $\tanh \in (-1, 1)$ | Proposes new candidate memory values derived from $x_t$ and $h_{t-1}$. |
| **Output Gate ($o_t$)** | Sigmoid ($\sigma \in (0, 1)$) | Controls how much of the normalized cell state $\tanh(C_t)$ to expose as the hidden state $h_t$. |

### Additive Cell-State Updates and Gradient Stability

To apply a gate vector to a memory vector slot by slot, LSTMs use the **Hadamard product** (also called *element-wise multiplication*), written $\odot$. Unlike matrix multiplication, $\odot$ simply multiplies matching coordinates of two same-sized vectors: for instance, if a two-slot cell state holds $C_{t-1} = [5.0,\; 3.0]^\top$ and the forget gate outputs $f_t = [0.9,\; 0.0]^\top$, then $f_t \odot C_{t-1} = [4.5,\; 0.0]^\top$—preserving $90\%$ of slot $1$ while completely wiping slot $2$.

Putting the forget gate, input gate, candidate state, and output gate together gives the core mathematical engine of the LSTM:

> [!theorem] LSTM Cell State and Hidden State Update Equations
> At each time step $t$, the LSTM updates its cell state $C_t$ and produces its hidden state $h_t$ via:
> $$
> \begin{aligned}
> C_t &= f_t \odot C_{t-1} + i_t \odot \tilde{C}_t \\
> h_t &= o_t \odot \tanh(C_t)
> \end{aligned}
> $$
> where $\odot$ denotes the **Hadamard product** (element-wise multiplication), $f_t$ is the forget gate, $C_{t-1}$ is the previous cell state, $i_t$ is the input gate, $\tilde{C}_t$ is the candidate cell state, and $o_t$ is the output gate.

Read both lines in plain English:
- **New Cell State ($C_t$):** Take the **surviving old memory** ($f_t \odot C_{t-1}$) and **add** the **filtered new evidence** ($i_t \odot \tilde{C}_t$).
- **New Hidden State ($h_t$):** Normalize the updated cell state into $(-1, 1)$ via $\tanh(C_t)$, then multiply element-wise by the **output valve** $o_t$ to expose only the coordinates needed right now.

Pause and look closely at that **addition operator ($+$)** inside $C_t = f_t \odot C_{t-1} + i_t \odot \tilde{C}_t$. That single symbol is the mathematical breakthrough that cures the vanishing gradient problem:

- In a vanilla RNN, the past state $h_{t-1}$ is repeatedly multiplied by the shared weight matrix $W$ and compressed through $\tanh$ at every time step, forcing BPTT to multiply $T - 1$ Jacobians together and triggering exponential decay.
- In an LSTM, the old cell state $C_{t-1}$ is never multiplied by a recurrent matrix $W$ or squashed by $\tanh$ on its way to $C_t$; it is merely scaled element-wise by $f_t$ and **added** to $i_t \odot \tilde{C}_t$. During backpropagation, an addition node distributes gradients straight through untouched (just like the additive residual skip connections in Week 3's ResNets!), so the direct path from $C_t$ back to $C_{t-1}$ scales the gradient primarily by $f_t$. Whenever the LSTM learns to keep a long-range fact open ($f_t \approx 1$), the error signal rides backward down the cell-state conveyor belt across hundreds of time steps with virtually zero exponential decay.

In short, additive updates transform the cell state into a stable gradient highway, giving LSTMs both nimble short-term responsiveness (via $h_t$) and reliable long-term persistence (via $C_t$).

### Strengths, Computational Complexity, and Use Cases

By stabilizing gradient flow, LSTMs unlocked reliable modelling across Natural Language Processing (NLP), speech recognition, and time-series prediction—while still pairing naturally with gradient clipping (to guard against residual explosions) and truncated BPTT (to keep memory bounded and curb overfitting).

However, this expressive power carries a real engineering bill: computing the forget gate, input gate, candidate state, and output gate requires **four distinct internal weight transformations** at every single time step—roughly four times the parameter count of a vanilla RNN of the same hidden dimension. That makes LSTMs parameter-heavy, computationally expensive on large datasets, and more prone to overfitting unless regularized (for instance, with dropout). This overhead naturally prompted researchers to ask: *can we keep the LSTM's additive gradient highway inside a leaner, faster gated cell?*

### Recommended Readings

For deeper study of RNN optimization and LSTMs, consult the optimization lecture materials from the University of Toronto and IIT Madras, the foundational 1997 paper by Hochreiter and Schmidhuber (*Long Short-Term Memory*), and Christopher Olah's visual guide to LSTM networks.

---

# 4.3 Advanced RNN Architectures and Sequence-to-Sequence Models

LSTMs cured the vanishing gradient pathology of vanilla RNNs, yet two major architectural challenges remained. First, an LSTM's four internal gating transformations create substantial parameter and compute overhead. Second, standard RNNs and LSTMs scan sequences strictly from left to right—making them blind to future context—and when wired into basic Encoder-Decoder pipelines for tasks like translation, they collide with an unexpected compression wall. In this section, we trace three breakthroughs that conquered each obstacle in turn: **GRUs**, **Bidirectional RNNs**, and **Seq2Seq models with Attention**.

## Gated Recurrent Units (GRUs)

### Simplifying the LSTM: Eliminating the Separate Cell State

In 2014, Kyunghyun Cho et al. introduced the **Gated Recurrent Unit (GRU)** to answer the exact question we closed Section 4.2 with: *how can we preserve the LSTM's additive gradient highway in a leaner, faster cell?* The GRU achieves this simplification in two architectural strokes:

1. **No Separate Cell State:** It removes the separate cell state $C_t$ altogether, routing both long-term persistence and active working memory through a single unified hidden state $h_t$.
2. **Two Gates Instead of Three:** It replaces the LSTM's forget, input, and output gates with just **two learnable sigmoid gates**—the **Update Gate** and the **Reset Gate**—paired with a **Candidate Hidden State** ($3$ internal transformations instead of $4$).

### Update Gate, Reset Gate, and Candidate State Mechanics

Let us trace how information moves through a GRU cell at time step $t$ as the incoming token vector $x_t$ and previous hidden state $h_{t-1}$ enter:

1. **Reset Gate ($r_t \in (0, 1)$):** A sigmoid gate that controls how much of the past hidden state $h_{t-1}$ is allowed to influence the newly proposed candidate state. Pushing entries of $r_t$ toward $0$ lets the GRU actively drop irrelevant history—for example, clearing out an old clause's details when a fresh sentence starts—before proposing new content.
2. **Candidate Hidden State ($\tilde{h}_t \in (-1, 1)$):** A proposed new hidden state computed by combining the current input $x_t$ with the reset-gated past memory inside a $\tanh$ activation node.
3. **Update Gate ($z_t \in (0, 1)$):** A sigmoid gate that replaces both the LSTM's forget gate and input gate at once, deciding how much of the old hidden state $h_{t-1}$ to copy forward versus how much to overwrite with the fresh candidate $\tilde{h}_t$. When $z_t \approx 1$, past memory is preserved untouched; when $z_t \approx 0$, new candidate information overwrites it.

Rather than letting independent forget and input gates separately scale old and new memory, the GRU couples retention and overwriting through a single **linear interpolation** governed by $z_t$:

> [!theorem] GRU Hidden State Linear Interpolation Update
> Using the update gate $z_t \in (0, 1)$, the GRU computes its new hidden state $h_t$ by linearly interpolating element-wise between the previous hidden state $h_{t-1}$ and the candidate hidden state $\tilde{h}_t$:
> $$
> h_t = z_t \odot h_{t-1} + (1 - z_t) \odot \tilde{h}_t
> $$
> where $\odot$ is the Hadamard (element-wise) product, one branch retains fraction $z_t$ of the old hidden state $h_{t-1}$, the complementary branch mixes in fraction $(1 - z_t)$ of the candidate state $\tilde{h}_t$, and the two branches are added to produce $h_t$.

Think of $z_t$ as a smooth cross-fader knob on a mixing console for every coordinate of memory: if a coordinate sets $z_t = 0.9$, then $90\%$ of the old hidden state passes straight through while the remaining $1 - 0.9 = 10\%$ blends in the new candidate; if $z_t = 0.1$, the mix flips to $10\%$ old and $90\%$ new. Just like the LSTM's cell-state equation, this **additive** cross-fade gives the GRU built-in gradient stability—when $z_t \approx 1$, gradients flow backward directly through $h_t \to h_{t-1}$ without repeated nonlinear squashing—yet without maintaining a separate cell state or output gate. As a result, a GRU carries roughly $25\%$ fewer parameters than a matching LSTM and trains noticeably faster while achieving comparable accuracy across many sequence benchmarks.

### Comparing Vanilla RNN, LSTM, and GRU

| Feature | Vanilla RNN | LSTM | GRU |
| :--- | :--- | :--- | :--- |
| **Memory Representation** | Single hidden state $h_t$ | Separate cell state $C_t$ + hidden state $h_t$ | Single unified hidden state $h_t$ |
| **Number of Gates** | None ($0$) | $3$ gates (Forget $f_t$, Input $i_t$, Output $o_t$) + Candidate $\tilde{C}_t$ ($4$ transformations) | $2$ gates (Update $z_t$, Reset $r_t$) + Candidate $\tilde{h}_t$ ($3$ transformations) |
| **Long-Term Gradient Flow** | Suffers from vanishing/exploding gradients (loses effectiveness past $\sim 10$ steps) | Stabilized via additive cell-state updates ($C_t = f_t \odot C_{t-1} + i_t \odot \tilde{C}_t$) | Stabilized via additive linear interpolation ($h_t = z_t \odot h_{t-1} + (1 - z_t) \odot \tilde{h}_t$) |
| **Parameter Count & Speed** | Lowest parameter count; fastest per step | Highest parameter count; computationally heavier; higher overfitting risk | Fewer parameters than LSTM; faster training; comparable memory performance |
| **Typical Production Role** | Pedagogical baseline; very short sequences | Complex NLP, speech recognition, time-series forecasting | Efficient large-scale NLP, speech, and encoder backbones (especially BiGRU) |

## Bidirectional Recurrent Architectures

Gating solved *how far back* a recurrent network can remember, yet vanilla RNNs, LSTMs, and GRUs still share a subtle directional blind spot: they only ever read forward in time.

### Capturing Past and Future Context Simultaneously

A standard recurrent network processes tokens strictly from left to right ($t = 1 \to T$). At any position $t$, its hidden state can inspect **past** tokens $x_1, \dots, x_t$ but has zero visibility into **future** tokens $x_{t+1}, \dots, x_T$. In many real-world language and acoustic tasks, however, the words arriving *after* a token are just as decisive for its meaning as the words that came before.

> [!abstract] Definition: Bidirectional RNN (BiRNN)
> A **Bidirectional RNN** runs two completely separate recurrent hidden layers concurrently over the same input sequence within a single bidirectional layer:
> - A **Forward Pass** processing tokens chronologically from position $1$ to $T$ to capture past (left) context.
> - A **Backward Pass** processing tokens in reverse from position $T$ down to $1$ to capture future (right) context.
>
> At every position $t$, the output layer $y_t$ combines the hidden states from both directions (typically by concatenating them into a single enriched vector), yielding a representation informed by the entire sequence.

Because bidirectionality is simply a two-pass wrapper around any recurrent cell, swapping out the cell type modularly gives a **Bidirectional RNN (BiRNN)**, **Bidirectional LSTM (BiLSTM)**, or **Bidirectional GRU (BiGRU)**.

> [!example] Example: Contextual Disambiguation with a Bidirectional Architecture
> Consider the sentence: *"The bank was muddy."*
>
> Explain why a unidirectional left-to-right RNN struggles to disambiguate the token *"bank"* at step $t = 2$, and describe how a Bidirectional RNN resolves the ambiguity.

**Solution:**
In a unidirectional left-to-right RNN, when the network processes $x_2 =$ *"bank"*, its hidden state $h_2$ depends solely on *"The"* and *"bank"*. Because the disambiguating clue *"muddy"* does not appear until $t = 4$, the model has no contextual basis at $t = 2$ to distinguish a financial bank from a riverbank.

In a Bidirectional RNN, each token $x_t$ is fed simultaneously into both a forward cell and a backward cell. While the forward hidden state at $t = 2$ summarizes left context (*"The bank"*), the backward hidden state propagates backward from $t = 4$ (*"muddy"*) through $t = 3$ (*"was"*) to $t = 2$ (*"bank"*). Combining both hidden states at $t = 2$ provides complete left-and-right context, immediately identifying *"bank"* as a riverbank. $\blacksquare$

### Bidirectional GRUs (BiGRUs), Real-World Applications, and Streaming Limitations

Pairing bidirectional context with the compact parameter footprint of GRUs produces the **Bidirectional GRU (BiGRU)**—a fast, full-context backbone widely deployed across industry:

- **Machine Translation:** Encoders use BiGRUs to build a rich, full-sentence representation of the source text before translation begins.
- **Named Entity Recognition (NER):** The task of locating and classifying real-world entity spans (such as people, organizations, and locations) in raw text; inspecting both left and right context around every token allows the model to pinpoint exact entity boundaries (for example, telling whether *"Washington"* refers to a person or a city).
- **Speech Recognition:** Analyzing acoustic phonemes immediately preceding and following a target sound substantially improves transcription accuracy.

> [!warning] Fundamental Constraint: No Real-Time Streaming
> Because the backward pass must start at the final token $x_T$, a bidirectional architecture is inherently **non-causal**—it **requires the entire input sequence to be available before processing can begin**. Consequently, bidirectional RNNs, LSTMs, and GRUs cannot be used for real-time, low-latency streaming workloads (such as live simultaneous speech transcription or causal real-time forecasting, where future inputs have not happened yet).

Bidirectional architectures excel whenever every input token maps neatly to a local label at the same position (like tagging entities in NER). But what happens when the input sequence and the output sequence have completely different lengths and word orders—as in translating a German paragraph into English? That challenge brings us to the **Sequence-to-Sequence Encoder-Decoder** paradigm.

## Sequence-to-Sequence (Seq2Seq) Encoder-Decoder Models

How do you translate a sentence from English to French—or German to English—when the two languages follow completely different grammatical word orders and contain different numbers of words? Standard token-aligned RNNs break down here because input length $T_x$ and output length $T_y$ do not match one-to-one. The classical solution is the **Sequence-to-Sequence (Seq2Seq) Encoder-Decoder** architecture.

> [!note] Watch for an Overloaded Term: "Encoder-Decoder"
> You already met an **Encoder-Decoder** architecture in Week 3 (U-Net for image segmentation). There, the encoder compressed a 2D image *spatially* through strided convolutions and pooling into a compact bottleneck feature map, and the decoder upsampled it back to a pixel-level mask. In Seq2Seq modelling, **Encoder-Decoder** shifts from space to *time*: one recurrent network reads an entire variable-length source sequence across time into a vector summary, and a second recurrent network unfolds that summary step by step into a target sequence of completely different length.

### The Encoder-Decoder Framework and Autoregressive Generation

A Seq2Seq model splits variable-length sequence mapping into two distinct recurrent networks working in tandem:

1. **The Encoder RNN:** Reads the source sequence one token at a time ($x_1, x_2, \dots, x_{T_x}$), updating its internal hidden state at every step. Once it reaches the end of the source sequence, its **final hidden state** becomes the **Context Vector**—a single fixed-size numerical summary representing the entire source sentence.
2. **The Decoder RNN:** Initializes its own hidden state from that context vector and generates the target sequence one token at a time in an **autoregressive chain**. The word **autoregressive** literally means *self-regressing* (predicting the next value from your own past outputs): at inference time, whatever word the decoder predicts at step $t - 1$ is fed right back into the decoder as the input for step $t$, continuing until the model emits a special sentinel symbol called the **end-of-sequence (`<EOS>`)** token signaling that translation is complete. *(During training, rather than feeding back early noisy predictions that could derail the rest of the sentence, decoders are typically trained with **teacher forcing**—supplying the ground-truth target token at each step, a technique we will see directly in our PyTorch training loop in Section 4.5.)*

### The Fixed-Length Compression Bottleneck

Although the Encoder-Decoder blueprint is clean and general, it hides a severe structural flaw known as the **fixed-length compression bottleneck**.

> [!warning] The Fixed-Length Compression Bottleneck
> In a vanilla Seq2Seq model, the encoder must compress all information from an arbitrarily long source sequence—including complex syntax, subtle semantics, nested clauses, and long-range dependencies—into a **single fixed-size context vector**, and the decoder sees nothing else. Mathematically, this resembles trying to approximate an arbitrarily complex nonlinear function using a single point.

Imagine trying to squeeze every fact, modifier, and nested clause of a $40$-word German sentence into one fixed vector of $256$ numbers before writing a single word of English. As the encoder reads further into a long source sentence, early tokens are inevitably crowded out or overwritten inside that fixed-capacity vector. Empirically, vanilla Seq2Seq translation quality drops off sharply for sentences longer than roughly **$20$ tokens**, causing long, complex translations to lose accuracy and coherence.

## The Attention Mechanism and the Road to Transformers

### Human Translation Intuition and Dynamic Context Vectors

To break the fixed-length bottleneck, researchers asked a deceptively simple question: *why force the decoder to rely on a single frozen snapshot of the source sentence at all?* Think about how a human translator actually works. You do not read an entire page of German, slam the book shut, compress the whole page into one static mental summary, and write out the English from memory. Instead, as you write each English word, your eyes flick back to the specific German words most relevant to what you are translating right now.

This insight inspired the **Attention Mechanism** (introduced by Bahdanau, Cho, and Bengio in 2015). Rather than discarding every intermediate encoder state and keeping only the last one, attention lets the decoder inspect **all** encoder hidden states $h_1, h_2, \dots, h_{T_x}$ at every decoding step and build a brand-new, **dynamic context vector** $c_t$ tailored specifically to the target word currently being generated.

> [!note] Watch for an Overloaded Term: "Attention"
> Here, **attention** refers specifically to **encoder-decoder alignment** (often called *cross-attention*), where a recurrent decoder looks back across an encoder's sequence of hidden states. In Week 5, Transformers will generalize this exact weighted-lookup idea into **self-attention**, allowing tokens within the *same* sequence to attend directly to one another without any recurrent backbone at all.

### Three-Step Mathematical Mechanics of Attention

At each decoding time step $t$ (while the decoder sits in hidden state $s_t$), the attention mechanism constructs the custom dynamic context vector $c_t$ through a clean three-step mathematical pipeline:

1. **Compute Alignment Scores ($e_{t,i}$):** A small learnable neural network compares the current decoder state $s_t$ against every encoder hidden state $h_i$ (for each source position $i = 1, \dots, T_x$), outputting a raw, unbounded real-valued **alignment score** (also called an *attention score*) $e_{t,i}$. Larger scores signal that source position $i$ is strongly relevant to producing target word $t$.
2. **Normalize via Softmax into Attention Weights ($\alpha_{t,i}$):** Because raw scores $e_{t,i}$ can be any positive or negative real numbers, we pass all $T_x$ scores for step $t$ through a **Softmax** function to turn them into normalized **attention weights** $\alpha_{t,i} \in (0, 1)$ forming a valid probability distribution across the source sentence:
   $$
   \alpha_{t,i} = \frac{\exp(e_{t,i})}{\sum_{j=1}^{T_x} \exp(e_{t,j})}, \qquad \sum_{i=1}^{T_x} \alpha_{t,i} = 1
   $$
   In this fraction, the **numerator** $\exp(e_{t,i})$ converts each raw score into a strictly positive weight that exponentially rewards higher alignment, while the **denominator** $\sum_{j=1}^{T_x} \exp(e_{t,j})$ sums those exponentiated scores over all source positions $j = 1, \dots, T_x$ so that the resulting weights $\alpha_{t,i}$ sum cleanly to $1$.
3. **Compute the Dynamic Context Vector ($c_t$):** Finally, we take the weighted sum of all encoder hidden states using those attention weights:
   $$
   c_t = \sum_{i=1}^{T_x} \alpha_{t,i} h_i
   $$
   Here, each source hidden state vector $h_i$ is scaled by its attention weight $\alpha_{t,i}$, and summing across $i = 1, \dots, T_x$ blends them into a single vector $c_t$ of the same dimension as $h_i$.

Let us see how $c_t$ works on a concrete four-word translation step. Suppose at decoding step $t$, the decoder is about to emit the English verb, and the matching source verb sits at position $3$. The attention weights might put $\alpha_{t,3} = 0.85$ on $h_3$ and tiny weights ($0.05$ each) on $h_1, h_2, h_4$. Plugging those weights into $c_t = \sum_{i=1}^{4} \alpha_{t,i} h_i$ hands the decoder a razor-sharp snapshot dominated by $h_3$. On the very next decoding step $t + 1$, the alignment scores update for the new decoder state $s_{t+1}$, shifting the spotlight smoothly onto whichever source token matters next—completely eliminating the $20$-token compression cliff on long, complex sentences.

### End-to-End Differentiability and Why Attention Led to Transformers

A crucial mathematical virtue of this three-step pipeline is that alignment scoring, Softmax normalization, and weighted summation are all **smoothly differentiable**. No human ever needs to hand-label which source word corresponds to which target word; standard backpropagation sends gradients straight through $c_t$, $\alpha_{t,i}$, and $e_{t,i}$, teaching the network automatically *where to look* at every step.

Even after attention cured the Seq2Seq compression bottleneck, however, recurrent architectures kept one stubborn hardware and scalability limitation: **strict sequential processing**. Because an RNN, LSTM, or GRU must read a document token by token (waiting for $h_{t-1}$ before it can even begin computing $h_t$), it **cannot parallelize computation across sequence positions** on modern GPUs. Combined with the heavy parameter complexity of LSTMs, training on massive text corpora remained slow. By discarding recurrence altogether and placing the attention mechanism at the heart of a fully parallelizable architecture, researchers created the **Transformer**—the direct foundation of modern Generative AI, and the centerpiece of Week 5.

### Recommended Readings

For deeper empirical comparisons and original derivations, refer to the GRU papers by Cho et al. (2014) and Chung et al., the foundational attention paper by Bahdanau, Cho, and Bengio (2015), and the Carnegie Mellon deep learning lecture materials.

With the full theoretical toolkit in hand—from vanilla recurrence and BPTT to LSTM/GRU gating, bidirectionality, Seq2Seq, and attention—let us step back from internal cell equations and see how these sequence models are wired up in real-world production systems.

---

# 4.4 Applications of Recurrent Neural Networks

Now that we have unpacked the theory, training stabilization, and gated architectures behind RNNs, let us see how these frameworks translate into real-world production systems. Across industries—from the predictive keyboard on your phone to automated power-grid forecasting—deploying a recurrent model comes down to pairing the right recurrent backbone with the right input-output configuration for the problem at hand.

## Core Production Configurations

Recall from Section 4.1 that every recurrent architecture rests on two pillars: the **hidden state** $h_t$ (carrying running context forward across time) and **shared weight matrices** (reusing the same $W$, $U$, and $V$ at every step for fixed parameter count and temporal generalization). Simply by choosing *when* the network reads inputs and *when* it emits outputs, engineers adapt that same backbone across three major production domains:

| Application Domain | RNN Configuration | Input-Output Pattern | Representative Use Cases |
| :--- | :--- | :--- | :--- |
| **Sentiment Analysis** | Many-to-One (Seq2Vec) | Processes entire token sequence; emits one classification prediction from the final hidden state. | Product reviews, social media tweets, customer support ticket triage. |
| **Text Generation** | Many-to-Many (Autoregressive) | Feeds seed tokens in and feeds each predicted token back as the next input. | Mobile autocomplete engines, conversational chatbots, code generation assistants. |
| **Time-Series Forecasting** | Many-to-Many / Sequential | Models historical numerical trajectories to forecast future values over time. | Financial stock forecasting, hourly power grid load prediction, climate & temperature modelling. |

## Sentiment Analysis (Many-to-One)

In **Sentiment Analysis**, the model receives a variable-length sequence of words—such as a movie review, tweet, or customer support ticket—and must assign an overall **polarity label** (positive, negative, or neutral) capturing the writer's attitude.

This calls for a **Many-to-One (Seq2Vec)** configuration. First, raw text goes through **tokenization** (splitting the string into ordered discrete tokens mapped to numeric vectors). As each token enters the network, the hidden state updates step by step, accumulating both emotional tone and syntactic modifiers (such as negations like *"not"* or intensifiers like *"very"*). Crucially, the network emits **no intermediate output** mid-sentence; instead, it waits until the entire sequence has been read and feeds only the **very final hidden state** $h_T$ into a linear **classification layer** (followed by Softmax or sigmoid) that outputs class probabilities. Because $h_T$ summarizes the whole sequence, the model accurately captures sentiment even when decisive descriptive words appear at the very end of a long review.

> [!example] Example: Many-to-One Sentiment Classification
> Trace how a Many-to-One RNN processes the four-word movie review *"the film was great"* to produce a sentiment prediction.

**Solution:**
The review is tokenized into $T = 4$ sequential inputs: $x_1 =$ *"the"*, $x_2 =$ *"film"*, $x_3 =$ *"was"*, and $x_4 =$ *"great"*.
1. At steps $t = 1, 2, 3$, the network updates its hidden states $h_1 \to h_2 \to h_3$ using shared weights without generating an output label, carrying forward the subject (*"the film"*) and verb context (*"was"*).
2. At step $t = 4$, the final token *"great"* combines with $h_3$ to produce the terminal hidden state $h_4$, which encodes the entire review's semantic and emotional summary.
3. Only $h_4$ is passed to the output classification layer, which evaluates the final sentiment—scoring **Positive** with a confidence score of $0.92$. $\blacksquare$

## Text Generation (Many-to-Many Autoregressive)

Whereas sentiment analysis compresses an entire passage down to a single label, **Text Generation** moves in the opposite direction: producing fluent, contextually coherent text one word or character at a time. This relies on a **Many-to-Many** architecture trained on **next-token prediction**—at every step $t$, predicting a probability distribution over the entire vocabulary for what token should appear at step $t + 1$.

At inference time, text generation runs as an **autoregressive chain** (just like the Seq2Seq decoder from Section 4.3): you supply an initial **seed prompt** to prime the hidden state, the network outputs a probability distribution over the next token, you select one token from that distribution, and that chosen token is immediately fed back into the network as the input for the subsequent time step. Reusing its shared weight matrices across every tick, the model unrolls an open-ended continuation that stays grammatically and stylistically consistent—the core mechanism behind mobile autocomplete engines, conversational chatbots, and code generation assistants.

> [!example] Example: Autoregressive Next-Token Text Generation
> Trace how an autoregressive Many-to-Many RNN generates text starting from the seed prompt *"once upon a"*.

**Solution:**
The network processes the seed tokens sequentially so that its hidden state absorbs the fairy-tale phrasing context:
1. Feeding *"once"* predicts the next token *"upon"*.
2. Feeding *"upon"* (with the updated hidden state) predicts *"a"*.
3. Feeding *"a"* predicts *"time"*, extending the sequence to *"once upon a time"*.

At every step, each predicted output becomes the next step's input while the shared weights and running hidden state maintain fluency across the generated chain. $\blacksquare$

## Time-Series Forecasting

Sequence modelling is not restricted to discrete language tokens. In **Time-Series Forecasting**, each input $x_t$ is a continuous real-valued number (or vector of measurements) recorded at regular time intervals, and the recurrent hidden state tracks momentum, seasonality, and historical trends to forecast future values across quantitative industries:

- **Finance:** Investment algorithms analyze historical price sequences to forecast stock trajectories and market performance.
- **Utility Management:** Energy providers project hourly electrical power grid loads from past consumption curves to optimize electricity generation and distribution.
- **Meteorology and Climate Science:** Weather models analyze historical atmospheric measurements to model complex climate patterns and forecast temperature fluctuations over time.

## Deploying Gated Architectures in Production

Although vanilla RNNs cleanly illustrate recurrence, hidden states, and temporal weight sharing, they are rarely deployed standalone in real-world production systems because of the vanishing gradient problem and $\sim 10$-step memory horizon we diagnosed in Section 4.2. Reliable production deployments almost always substitute **gated architectures**:

- **LSTMs** when preserving complex, long-range dependencies via the protected cell-state highway is paramount.
- **GRUs** when a streamlined two-gate footprint with faster training times and comparable accuracy is preferred.

Because LSTM and GRU cells expose the exact same sequence-in, hidden-state-out interface as a vanilla RNN, any application prototyped with a vanilla RNN—sentiment analysis, text generation, or forecasting—can be upgraded directly by swapping in LSTM or GRU layers. To see how every theoretical piece we have studied—token encoding, stacked LSTM layers, dropout, BPTT, gradient clipping, and autoregressive sampling—comes together in real code, let us walk through a complete end-to-end PyTorch text-generation lab.

---

# 4.5 Experiential Learning: Character-Level LSTM Text Generation in PyTorch

To bridge the sequence-modelling theory from Sections 4.1–4.4 with hands-on code, let us walk through the complete Week 4 Experiential Learning practical (`Module_4_EL_.ipynb`): building, training, and sampling from a **Character-Level LSTM** in PyTorch on a real Shakespeare corpus. Because language is inherently sequential—the probability of the next character depends on everything that came before—ordinary feedforward networks with no memory cannot capture these dependencies (Section 4.1), and plain RNNs struggle over long spans due to vanishing and exploding gradients (Section 4.2). By contrast, an LSTM cell (Hochreiter & Schmidhuber, 1997) uses its forget, input, and output gates to preserve context across long sequences, making it naturally suited to autoregressive text generation (Section 4.4): predict the next character, feed it back in, and repeat one character at a time.

## Situation, Objectives, and Environment Setup

### Pipeline Objectives and Architecture Overview

The practical lab guides us through an end-to-end **self-supervised** text-generation workflow—meaning the training labels are carved automatically out of raw unlabeled text rather than annotated by humans—consisting of six connected stages:

1. **Load and inspect** a real literary dataset from Kaggle (the Shakespeare corpus), backed by a resilient local fallback mechanism.
2. **Build a character-level vocabulary** from all unique characters and encode the raw text into a 1D PyTorch integer tensor.
3. **Prepare fixed-length training sequences** using a sliding-window `CharDataset` (where each target sequence is the input shifted right by one character) batched via PyTorch `DataLoader`.
4. **Implement a 2-layer character-level LSTM** (`CharLSTM`) in PyTorch following the modular `Embedding -> LSTM -> Linear` blueprint with inter-layer dropout.
5. **Train the network** with Cross-Entropy loss, the Adam optimizer, and gradient clipping, tracking the steady reduction in loss across batches and epochs.
6. **Generate new text autoregressively** from a seed prompt using temperature-controlled sampling, and **persist the trained checkpoint** (`char_lstm.pt`) for later inference.

### Environment Verification, Seeding, and Device Configuration

Before loading datasets or defining neural modules in PyTorch, always verify your runtime environment, PyTorch version, and compute accelerator (`cuda` GPU vs. `cpu`) at the start of every session. Because every tensor operation, `DataLoader`, and recurrent module depends on PyTorch being properly configured, checking the installation first prevents subtle downstream environment errors. Equally important, we lock random seeds across Python's `random`, NumPy, and PyTorch (`SEED = 42`) so data shuffling, parameter initialization, and sampling remain reproducible.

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

Why model text at the **character** level instead of whole words? Recall from Section 4.1 that a **token** is simply the atomic discrete unit fed into a sequence model. Choosing individual **characters** as our tokens keeps the vocabulary tiny—just letters, digits, punctuation, spaces, and newlines—so the model never encounters an "unknown word" and can naturally learn spelling, capitalization, and dramatic line breaks from scratch. The trade-off is that sequences become longer in token count (a $15$-word sentence might span $80$–$100$ characters), which is precisely why we need an LSTM's long-range memory rather than a vanilla RNN.

In a **character-level language model**, the vocabulary is simply the sorted set of every **unique character** appearing in the corpus. Preprocessing transforms the raw string into numeric tensors in three steps:

1. Extract the sorted set of unique characters; its length defines the **vocabulary size** ($V = \text{vocab\_size} = 77$ for this Shakespeare corpus).
2. Construct two bidirectional lookup tables:
   - **Character-to-Index (`stoi`, i.e., `char_to_idx`):** encodes raw characters into integer IDs in $\{0, 1, \dots, V - 1\}$.
   - **Index-to-Character (`itos`, i.e., `idx_to_char`):** decodes predicted integer IDs back into readable characters during generation.
3. Convert the entire encoded integer sequence into a 1D **PyTorch tensor** of dtype `torch.long` ($64$-bit signed integers, which PyTorch strictly requires for discrete lookup indices passed into `nn.Embedding` and integer class labels passed into `nn.CrossEntropyLoss`).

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

How do we turn a single raw string of nearly eight million characters into supervised training pairs without hand-labeling anything? **Next-token shifting!** We slice the encoded stream into overlapping fixed-length windows of length $T = \text{SEQ\_LEN} = 100$ characters (a tunable hyperparameter). For any starting index $i$:

- The **input sequence** $X$ is `data[i : i + SEQ_LEN]`.
- The **target sequence** $Y$ is `data[i + 1 : i + SEQ_LEN + 1]`—shifted exactly one character to the right.

At every position $t \in \{1, \dots, 100\}$, the model receives the true ground-truth characters up through step $t$ and predicts character $t + 1$ (this training pattern—feeding ground-truth inputs at every step rather than the model's own potentially mistaken predictions—is **teacher forcing** in action, contrasting with the purely autoregressive feedback loop we will run at inference time). Because every position inside the window emits a next-character prediction, each $100$-character window supplies $100$ supervised training signals at once!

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

Notice how `CharDataset` yields `len(data) - SEQ_LEN` $= 7{,}881{,}127$ overlapping training windows (we stop `SEQ_LEN` characters before the end so the final shifted target still stays in bounds). Wrapping it in a PyTorch `DataLoader` with `batch_size=64` (packing $64$ windows into one parallel mini-batch), `shuffle=True` (randomizing window order each epoch so gradient updates aren't biased by sequential play sections), and `drop_last=True` (discarding any trailing partial mini-batch so every batch keeps uniform shape) produces $123{,}142$ batches per full epoch, with both input batch `xb` and target batch `yb` having shape `(64, 100)`.

## Character-Level LSTM Architecture and Regularization

### Layer Design, Hyperparameters, and Trainable Parameters

Rather than treating the recurrent model as a black box, `CharLSTM` explicitly chains three modular PyTorch layers—`Embedding -> LSTM -> Linear`—that convert discrete integer IDs into continuous vector representations, propagate memory across time through stacked LSTM cells, and project each step's hidden state into vocabulary scores:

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

Let us unpack each PyTorch idiom and tensor shape `(B, T, H)`—where `B` is the batch size ($64$), `T` is the sequence length ($100$), and `H` is the feature or hidden dimension at that stage—as a batch travels through `forward`:

- **`nn.Embedding(77, 128)`:** A learnable lookup table with $77$ rows and $128$ columns. Instead of feeding a sparse $77$-entry one-hot vector for each character, passing an integer index tensor `x` of shape `(B, T)` looks up a dense $128$-dimensional continuous **embedding** vector for every character, producing `emb` of shape `(B, T, 128)`. During backpropagation, characters playing similar roles (such as vowels, uppercase speaker-name letters, or punctuation marks) learn similar embedding vectors.
- **`nn.LSTM(128, 256, num_layers=2, batch_first=True, dropout=0.2)`:** Stacks $L = 2$ vertical LSTM layers (combining vertical depth $2$ with horizontal temporal unrolling across $T = 100$ steps). Setting `batch_first=True` configures `nn.LSTM` to accept and return tensors shaped `(B, T, H)` directly rather than PyTorch's historical default `(T, B, H)`, avoiding manual transposes. Setting `dropout=dropout if num_layers > 1 else 0.0` guards against PyTorch's warning when `num_layers == 1`, because PyTorch applies LSTM dropout *between* stacked recurrent layers rather than after the final layer. Notice what `self.lstm(emb, hidden)` returns: `out` of shape `(B, T, 256)` holds the top layer's hidden state $h_t$ at every time step $t = 1, \dots, T$, while `hidden` is a 2-tuple `(h_n, c_n)` storing the final hidden states and final cell states across both layers. When `hidden=None` (the default during independent shuffled training batches), PyTorch initializes both $h_0$ and $c_0$ to zeros cleanly at the start of every window.
- **`nn.Linear(256, 77)`:** Applies the same linear projection (our state-to-output weight matrix $V$ plus bias) independently to every time step's $256$-dim hidden vector, producing `logits` of shape `(B, T, 77)`. Here, **logits** are raw, unnormalized real-valued scores—one score per possible next character—which Softmax (or `CrossEntropyLoss` internally) converts into probabilities.

The instantiated architecture and exact tensor flow are summarized below:

| Layer | PyTorch Module | Input Shape | Output Shape | Key Hyperparameters |
| :--- | :--- | :--- | :--- | :--- |
| **Embedding** | `nn.Embedding(77, 128)` | `(B, T)` | `(B, T, 128)` | $V = 77$, $d_{\text{embed}} = 128$ |
| **LSTM Backbone** | `nn.LSTM(128, 256, num_layers=2, batch_first=True, dropout=0.2)` | `(B, T, 128)` | `(B, T, 256)` + `(h_n, c_n)` | $d_{\text{hidden}} = 256$, $L = 2$, $p_{\text{drop}} = 0.2$ |
| **Linear Head** | `nn.Linear(256, 77, bias=True)` | `(B, T, 256)` | `(B, T, 77)` | Maps hidden states to $77$ logits |

Inspecting the instantiated model reports **$951{,}245$ trainable parameters**—weights and biases that are actively updated by gradient descent during backpropagation (as opposed to **non-trainable parameters**, such as frozen pretrained weights or fixed buffers, which remain unchanged during training). Notice that because each LSTM layer houses $4$ internal weight transformations (forget, input, candidate, and output gates from Section 4.2), the $2$-layer LSTM backbone accounts for the overwhelming majority of those nearly one million parameters.

### Dropout and Long-Term Memory in LSTMs

Setting `dropout = 0.2` randomly switches off $20\%$ of activations between the first and second LSTM layers during training steps to combat overfitting, which is a common hazard in high-capacity multi-layer recurrent networks.

> [!note] Does Dropout Destroy Long-Term Memory in an LSTM? (From Review Q&A)
> **No.** A common misconception is that applying dropout permanently erases information stored in the LSTM. In reality, dropout does **not** remove neurons or permanently delete memory pathways from the network—it acts purely as a temporary stochastic **on/off switch** during training. A neuron switched off at one training step is switched back on at another, forcing the network not to over-rely on any single co-adapted pathway while keeping its long-term memory capacity intact.

## Training Loop, Loss Progression, and Autoregressive Inference

### Optimization Setup, Gradient Clipping, and Loss Convergence

With `CharLSTM` instantiated, training treats next-character prediction at every time step as a $77$-class classification problem using **Cross-Entropy Loss** and the **Adam** optimizer. Look closely at four practical PyTorch sequence idioms operating inside the training loop:

1. **Independent Windows vs. Hidden-State Detaching:** Notice the line `logits, _ = model(xb)` discards the returned `hidden = (h_n, c_n)` tuple. Because `DataLoader` uses `shuffle=True`, every mini-batch contains $64$ independent $100$-character windows sampled from unrelated places in the Shakespeare corpus—so we want fresh zero-initialized states on every batch rather than carrying stale memory across disconnected scenes. *(In stateful streaming setups where consecutive batches continue the exact same document and you do pass `hidden` from batch to batch, you must explicitly detach it via `hidden = tuple(h.detach() for h in hidden)` so PyTorch implements Truncated BPTT rather than trying to backpropagate all the way back to batch $0$.)*
2. **Tensor Flattening for Cross-Entropy:** PyTorch's `nn.CrossEntropyLoss()` internally applies `log_softmax` to raw logits and expects 2D predictions of shape `(N, C)` paired with 1D integer class targets of shape `(N,)`. Therefore, we reshape `logits` from `(B, T, V)` to `(B * T, V)`—using `-1` to infer `64 * 100 = 6400`, giving `(6400, 77)`—and `yb` from `(B, T)` to `(B * T,)` (i.e., `(6400,)`), evaluating the average loss across all $6{,}400$ character predictions in the mini-batch in one vectorized call.
3. **In-Place Gradient Clipping:** Right after `loss.backward()` (which runs BPTT across all $100$ steps) and right before `optimizer.step()`, we call `torch.nn.utils.clip_grad_norm_(model.parameters(), 5.0)`. In PyTorch, the trailing underscore `_` signals an **in-place** modification of every parameter's `.grad` tensor. This single line implements the exact Euclidean norm rescaling rule $g \leftarrow \frac{\tau}{\|g\|} g$ from Section 4.2 with threshold $\tau = 5.0$, capping occasional exploding recurrent gradients before they can derail Adam updates.
4. **Training Mode Activation:** Calling `model.train()` before the epoch loop ensures the $20\%$ inter-layer LSTM dropout stays active throughout training.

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

That first batch loss of $4.3465$ is a textbook sanity check! Before seeing any training data, a randomly initialized model assigns roughly uniform probability $p = 1 / 77$ to every character in the vocabulary. Plugging $p = 1 / 77$ into the negative log-likelihood formula for Cross-Entropy loss gives $-\ln(1 / 77) = \ln(77) \approx 4.3438$—matching our observed Batch $0$ loss almost to the third decimal place. Within just $200$ batches per epoch across $3$ epochs, the average loss drops sharply from **$1.9887$ in Epoch $1$** to **$1.3414$ in Epoch $2$**, and down to **$1.2415$ by Epoch $3$**. This steady decline confirms that the character-level LSTM is rapidly learning orthographic patterns, word boundaries, punctuation, and dramatic script formatting, and lifting the `MAX_BATCHES` cap on a GPU can push the loss even lower.

### Temperature-Controlled Autoregressive Text Generation

Once training finishes, we switch from teacher-forced training to true **autoregressive inference**. We place the model in evaluation mode (`model.eval()`, turning off stochastic dropout) and wrap the function with `@torch.no_grad()` (telling PyTorch not to build an autograd computation graph or store intermediate activations for backprop, cutting inference memory and latency), then generate brand-new text step by step:

1. **Seed Warm-Up:** Encode the initial seed string (e.g., `"First Citizen:\n"`) into a batch-size-$1$ tensor of shape `(1, len(seed))` and run `logits, hidden = model(x)` once to fill the LSTM's hidden and cell states `hidden = (h_n, c_n)` with the prompt's context.
2. **One-Step Autoregressive Loop (Carrying State Forward):** Grab the final prompt character using the slice `last = x[:, -1:]` (slicing `-1:` instead of indexing `-1` preserves the 2D shape `(1, 1)` expected by `CharLSTM`). On each loop iteration, call `logits, hidden = model(last, hidden)`, passing the carried-over `hidden` tuple back in so the LSTM advances one character at a time without ever reprocessing the entire prefix.
3. **Temperature Scaling & Multinomial Sampling:** Extract the raw logits $z$ at the current step (`logits[:, -1, :]`), divide every logit by a **temperature** scalar $T > 0$, convert the scaled logits into a probability vector via Softmax across the vocabulary dimension (`dim=-1`), and draw one character index stochastically via `torch.multinomial(probs, num_samples=1)` (sampling probabilistically instead of always picking the single highest-scoring character prevents the generator from getting stuck in dull repetitive loops). Finally, decode the sampled index via `itos` and feed it back as `last`:
   $$
   p_i = \frac{\exp(z_i / T)}{\sum_{j=1}^{V} \exp(z_j / T)}
   $$
   Translating every symbol: $z_i$ is the raw model logit for candidate character $i$, $T > 0$ is the sampling temperature knob, the numerator $\exp(z_i / T)$ exponentiates the temperature-scaled score for character $i$, the denominator sums $\exp(z_j / T)$ across all $V$ characters in the vocabulary so probabilities sum to $1$, and $p_i$ is the resulting sampling probability of character $i$. To feel how dividing by $T$ changes the curve, imagine two candidate characters with logits $[2.0,\; 1.0]$: dividing by $T = 0.5$ widens their gap to $[4.0,\; 2.0]$ (Softmax probabilities $[0.88,\; 0.12]$, sharper and safer), whereas dividing by $T = 2.0$ narrows their gap to $[1.0,\; 0.5]$ (Softmax probabilities $[0.62,\; 0.38]$, flatter and more exploratory).

> [!note] Watch for an Overloaded Term and Symbol: "Temperature" ($T$)
> Borrowed from the Boltzmann distribution in statistical physics, **temperature** in language modelling is strictly an **inference-time decoding knob**, *never* a learned training parameter. Also note the standard symbol collision across sequence literature: the capital letter $T$ denoted **sequence length** in Sections 4.1–4.5's BPTT and tensor-shape notation (`(B, T)`), whereas inside Softmax sampling equations $T$ denotes **sampling temperature**—always read $T$ from its surrounding formula context!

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

Once a trained model achieves strong performance, you should persist it to disk so it can be reloaded for inference without retraining from scratch. Rather than pickling the entire Python class instance (which breaks easily if code or file paths move), PyTorch's standard checkpointing idiom saves **`model.state_dict()`**—a clean dictionary mapping each layer's parameter name to its learned weight and bias tensors—bundled inside a single checkpoint file (`char_lstm.pt`) alongside the vocabulary lookup tables (`stoi`, `itos`) and architectural configuration (`vocab_size`) needed to reconstruct the exact model and decode its outputs later:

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

Notice how `map_location=device` remaps saved tensors cleanly onto whichever hardware is available—ensuring a checkpoint trained on a GPU can still be loaded seamlessly on a CPU (and vice versa)—after which we re-instantiate `CharLSTM`, populate its learned weights via `load_state_dict`, and immediately run `generate(...)` on new prompts.

### Key Experimental Takeaways

> [!summary] Core Lessons from the Character-Level LSTM Lab
> 1. **Self-Supervised Sequence Framing:** Shifting the target sequence by one character converts raw unlabeled text into millions of next-token prediction targets—no manual annotation required.
> 2. **Emergent Structural Learning:** As training loss drops, a character-level model progresses organically from near-random characters $\to$ spaces $\to$ short words $\to$ character names, act/scene numbering, and line breaks mirroring the play script format.
> 3. **Gated Memory Matters:** The LSTM's forget, input, and output gates allow it to retain context across $100$-character windows and maintain consistent play-script structure over long spans, which plain RNNs struggle to sustain.
> 4. **Temperature Is Strictly an Inference Knob:** Lower temperature ($\approx 0.5$) trades creativity for safer, more repetitive continuations, whereas higher temperature ($\approx 1.0+$) increases diversity and noise without altering trained weights.
> 5. **Scale Drives Quality:** Because a character-level model starts with zero built-in knowledge of words or grammar, output fluency improves markedly with larger corpora, wider/deeper models, and full-epoch GPU training (`MAX_BATCHES = None`).

### Required Practice Extensions: Model Evaluation and Architecture Benchmarking

> [!warning] Missing Production Step: Evaluate Before Saving
> The walkthrough notebook intentionally omits a formal **quantitative evaluation** phase between training and saving `char_lstm.pt`. In real workflows, you must always compute evaluation metrics—such as held-out validation/test Cross-Entropy loss or **perplexity** (defined as $\exp(\text{Cross-Entropy Loss})$, which intuitively measures the effective number of equally likely characters the model is still uncertain between at each step; for example, dropping loss from $4.34$ to $1.24$ slashes effective uncertainty from $e^{4.34} \approx 77$ choices down to roughly $e^{1.24} \approx 3.5$ choices)—on unseen data to verify generalization *before* persisting a checkpoint for downstream deployment.

Two structured follow-up exercises extend this experiential learning lab:
1. **Add Evaluation Metrics:** Split the corpus into training and held-out validation/test segments and implement a dedicated evaluation routine prior to saving `char_lstm.pt` to quantify how well the trained character-level LSTM generalizes on unseen text.
2. **Benchmark Recurrent Architectures:** Reuse the exact same Shakespeare dataset, `CharDataset` sliding-window pipeline, and training loop to train a **vanilla RNN** (`nn.RNN`) and a **GRU** (`nn.GRU`), then systematically compare loss convergence, training speed, parameter count, and generated text quality across all three architectures (RNN vs. GRU vs. LSTM).

Step back and look at how far Week 4 has carried us: from static MLPs incapable of remembering the previous word, through vanilla RNNs, BPTT stabilization, LSTM and GRU gated memory highways, bidirectional context, Seq2Seq Encoder-Decoders, and dynamic attention—right into a working PyTorch character-level generator. Yet even with LSTM gates and encoder-decoder attention in place, one structural ceiling refuses to budge: recurrence forces step $t$ to wait for step $t - 1$. That sequential lockstep leaves the massively parallel GPU hardware we rely on (from Week 1) unable to parallelize across token positions within a sequence, and still strains very long contexts. In **Week 5**, we take the decisive next leap—dropping recurrence completely and building the **Transformer** purely out of parallel **self-attention**.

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

**Sequence Mapping Paradigms**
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
- **Worked Example:** Consider two sentences fed sequentially into the same RNN—Sentence A of length $4$ (*"She deposited cash bank."*) and Sentence B of length $10$ discussing a riverbank. Explain how a single RNN processes both inputs without changing its parameter count and how it preserves earlier context when reaching the final word.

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
- **Worked Example:** Suppose at a training step during BPTT, the computed gradient vector is $g = [30,\; 40]^\top$, and the clipping threshold is set to $\tau = 5$. Determine whether clipping is triggered, compute the clipped gradient vector $g_{\text{clipped}}$, and verify that the gradient direction is preserved while its magnitude is capped.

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
- **Worked Example:** Consider the sentence *"The bank was muddy."* Explain why a unidirectional left-to-right RNN struggles to disambiguate the token *"bank"* at step $t = 2$, and describe how a Bidirectional RNN resolves the ambiguity.

**Bidirectional GRUs (BiGRUs), Real-World Applications, and Streaming Limitations**
- Explain why BiGRUs are widely used in machine translation, Named Entity Recognition (NER), and speech recognition, and state the fundamental deployment constraint that rules out bidirectional models for real-time streaming tasks.

### Sequence-to-Sequence (Seq2Seq) Encoder-Decoder Models

**The Encoder-Decoder Framework and Autoregressive Generation**
- Contrast temporal Seq2Seq Encoder-Decoders with spatial Encoder-Decoders (such as U-Net), describe the roles of the encoder, context vector, and autoregressive decoder (including how decoding terminates), and distinguish autoregressive inference from teacher forcing during training.

**The Fixed-Length Compression Bottleneck**
- Explain the fixed-length compression bottleneck in vanilla Seq2Seq models and state the approximate sentence length at which performance degrades sharply.

### The Attention Mechanism and the Road to Transformers

**Human Translation Intuition and Dynamic Context Vectors**
- Explain the human translation intuition behind attention, describe how dynamic context vectors overcome the static compression bottleneck, and distinguish encoder-decoder attention from self-attention.

**Three-Step Mathematical Mechanics of Attention**
- State and explain the three-step attention computation: alignment scores $e_{t,i}$, Softmax attention weights $\alpha_{t,i}$, and the dynamic context vector $c_t$.

**End-to-End Differentiability and Why Attention Led to Transformers**
- Explain why attention is trainable end-to-end and analyze the remaining structural bottleneck of LSTMs and GRUs that motivated the shift to Transformer architectures.

## 4.4 Applications of Recurrent Neural Networks

### Core Production Configurations

**Matching Configurations to Tasks**
- Map sentiment analysis, text generation, and time-series forecasting to their corresponding RNN configurations and input-output patterns.

### Sentiment Analysis (Many-to-One)

**Many-to-One Classification Workflow**
- Explain how a Many-to-One RNN processes tokenized variable-length text for sentiment classification and why only the final hidden state is passed to the classification layer.
- **Worked Example:** Trace how a Many-to-One RNN processes the four-word movie review *"the film was great"* to produce a sentiment prediction.

### Text Generation (Many-to-Many Autoregressive)

**Autoregressive Generation Workflow**
- Explain how an autoregressive Many-to-Many RNN generates coherent text from a seed prompt and list three real-world applications.
- **Worked Example:** Trace how an autoregressive Many-to-Many RNN generates text starting from the seed prompt *"once upon a"*.

### Time-Series Forecasting

**Temporal Modelling Across Industries**
- Explain how time-series inputs differ from discrete text tokens and describe three industry use cases of RNN-based time-series forecasting (finance, utility management, and meteorology).

### Deploying Gated Architectures in Production

**Production Readiness**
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
- **Worked Example:** After training the `CharLSTM` model on the Shakespeare corpus, you invoke the generation function twice on the same seed prompt: once with a low temperature (e.g., $T = 0.1$ or $T = 0.5$) and once with a higher temperature near $T = 1.0$. Compare the qualitative behavior of the two outputs.

### Model Persistence, Key Observations, and Practice Extensions

**Saving and Reloading Checkpoints**
- Explain what `model.state_dict()` stores, specify all artifacts that should be saved in a PyTorch language-model checkpoint, and trace the exact steps (including `map_location`) to reload the model across devices for inference.

**Key Experimental Takeaways**
- Trace the progression of linguistic structure learned by a character-level LSTM as loss decreases, and analyze how data size, model capacity, and training duration affect output quality.

**Required Practice Extensions: Model Evaluation and Architecture Benchmarking**
- Define perplexity in terms of Cross-Entropy loss, explain why quantitative evaluation on held-out data must precede checkpoint saving, and identify the remaining structural limitation of recurrent models that motivates Transformers.
- **Practice Extension 1 (Add Evaluation Metrics):** Split the Shakespeare corpus into training and held-out validation/test segments and implement a dedicated evaluation routine prior to saving `char_lstm.pt` to quantify how well the trained character-level LSTM generalizes on unseen text.
- **Practice Extension 2 (Benchmark Recurrent Architectures):** Reuse the exact same Shakespeare dataset, `CharDataset` sliding-window pipeline, and training loop to train a vanilla RNN (`nn.RNN`) and a GRU (`nn.GRU`), then systematically compare loss convergence, training speed, parameter count, and generated text quality across all three architectures (RNN vs. GRU vs. LSTM).
