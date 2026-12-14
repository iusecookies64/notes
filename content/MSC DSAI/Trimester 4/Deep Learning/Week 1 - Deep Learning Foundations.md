Welcome to the opening foundation of deep learning. If you are comfortable with linear algebra, multivariable calculus, probability, and classical machine learning—but brand new to neural-network terminology—this first week builds the entire conceptual stack from first principles, without assuming any prior deep learning vocabulary.

We will trace four tightly connected questions that form the backbone of every modern deep learning system. First, in **Section 1.1**, we uncover what a neural network actually is mathematically, how it discovers features automatically from raw data, and how the four-step training loop (forward pass, loss calculation, backpropagation, and gradient descent) turns random numbers into working models. Second, in **Section 1.2**, we step inside the optimization engine: separating what the model learns from what you configure, navigating treacherous high-dimensional loss landscapes with modern optimizers like Adam and RMSProp, choosing the right mathematical loss function, and reshaping the landscape via regularization. Third, in **Section 1.3**, we ground the math in silicon—translating layers into matrix multiplications, counting learnable parameters and memory budgets by hand, and understanding why GPUs, the Roofline model, and hardware-software co-design determine how fast neural networks actually run. Finally, in **Section 1.4**, we put every single piece into working **PyTorch** code by building, benchmarking, and diagnosing a real-world telecom customer churn classifier.

# 1.1 Foundations of Deep Learning

## Deep Learning vs. Traditional Machine Learning

Imagine being asked to sit down and write an exhaustive manual rulebook covering every possible variation of a human face—every shift in lighting, every camera angle, every subtle facial expression, and every shadow. Clearly, that task is impossible. Yet for decades, traditional machine learning operated close to that mindset: human domain experts painstakingly engineered the rules and attributes that algorithms were allowed to see. Deep learning fundamentally reversed this paradigm. Rather than hand-crafting rules for a computer to follow, we construct flexible, multi-layered mathematical functions that discover the right rules directly from raw data.

### The Traditional Machine Learning Paradigm

To appreciate why deep learning emerged, it helps to first understand how conventional machine learning works. Think of traditional machine learning like handing a student a rigid, comprehensive rulebook right before an exam. The measurable characteristics or attributes that an algorithm relies on to make decisions—called **features**—must be manually discovered, isolated, and coded by human experts.

> [!abstract] Definition: Feature (Traditional Machine Learning)
> A **feature** is an explicitly measurable characteristic, attribute, or column of data used by a machine learning algorithm to make predictions or decisions.

In a traditional pipeline, the algorithm never discovers on its own what makes a house expensive or what makes a photograph depict a cat. Instead, domain specialists—whether in healthcare, banking, or telecom—must draw on their industry expertise to decide which columns to collect, clean, and verify (a manual craft known as **feature engineering**). Once those human-defined features are fixed, the machine's only remaining job is to tune weights within those rigid boundaries.

This workflow works very well on clean, **structured (tabular) data**—the kind of neatly organized numerical or categorical rows and columns you might open in an Excel spreadsheet, where each column already carries clear human meaning (like monthly billing amount or contract duration). However, it exposes four severe bottlenecks when pushed into complex real-world environments:

1. **Fragility from Over-Specification:** Human-crafted rules are brittle. A deterministic rule that classifies objects accurately under clean laboratory conditions can fail completely when lighting shifts, background noise increases, or real-world messiness interferes.
2. **Inability to Handle Unstructured Data:** Raw sensory data—such as dense grids of pixel brightness values in images, high-frequency audio waveforms, video streams, or free-form natural language documents—is called **unstructured data** because individual raw measurements (say, pixel $(12, 47)$ having brightness $183$) carry almost no standalone meaning and cannot be cleanly crammed into a flat spreadsheet table. Traditional ML models struggle to achieve strong performance on raw unstructured inputs.
3. **Manual Feature Engineering Bottleneck:** Relying on human domain experts to invent, test, and maintain features is expensive, heavily domain-dependent, and painfully slow to scale.
4. **Early Performance Saturation:** Traditional machine learning models tend to hit a performance plateau relatively early. Even as datasets and problem complexity grow, accuracy flattens out because the underlying fixed feature representation cannot keep absorbing richer patterns.

### The Rise of Deep Learning

Deep learning overcomes these barriers by drawing loose inspiration from biological neurons to build multi-layered hierarchies that learn adaptively. Instead of asking an engineer to specify which edges, textures, or acoustic frequencies matter, you feed raw, unmanipulated numerical data directly into an **input layer**—the entry point that simply receives the raw input values (for instance, pixel intensities or standardized customer measurements). From there, the data flows sequentially through multiple **hidden layers**—intermediate mathematical stages that progressively transform the numbers into richer abstractions. They are called "hidden" simply because they sit strictly between the observable input and the final output; unlike the final target labels, nobody tells the network what values these intermediate layers should produce, so the network discovers their transformations on its own. Finally, the transformed signal reaches the **output layer**, which produces the model's final prediction—for example, a single predicted price or an **output vector** listing predicted probabilities across several classes.

Because the architecture itself extracts features directly from raw inputs, deep learning excels on unstructured modalities (images, audio, video, and text). Just as importantly, deep learning supports **continuous scaling**: when an application grows from $10$ users to $2,000$ users—or when a task becomes dramatically more intricate—you can scale up training data, the number of learnable **parameters** (internal numerical knobs inside the network), and network **depth** (the number of stacked hidden layers) so the system keeps improving rather than saturating early. This sustained scalability is precisely what enabled the leap from foundational deep learning research to modern Generative AI and Agentic AI systems. The table below contrasts the practical trade-offs between the two paradigms—notice that deep learning does not universally replace traditional ML, because on small, clean tabular datasets, traditional models remain cheaper, faster, and far easier to interpret (whereas deep networks often behave like a **"black box"** whose millions of internal calculations are hard to inspect by eye).

| Dimension | Traditional Machine Learning | Deep Learning |
| :--- | :--- | :--- |
| **Best-Suited Data** | Structured, tabular data (clean rows and columns) | Unstructured data (images, audio, video, raw text) |
| **Feature Engineering** | Intensive manual crafting requiring domain expertise | Fully automated via hierarchical representation learning |
| **Data Requirements** | Performs well on limited or small datasets | Requires massive volumes of training data |
| **Compute & Training Cost** | Faster, cheaper, lower computational overhead | Expensive training requiring high compute (e.g., GPUs) |
| **Interpretability** | Highly transparent and interpretable | Operates largely as a "black box" with lower interpretability |
| **Scaling Behavior** | Prone to early performance saturation | Supports continuous scaling as data and parameters grow |

Now that we know *why* deep learning shifts the burden from manual feature rules to multi-layered architectures, let's strip away the biological metaphors and look at what a neural network actually is in pure mathematics.

## Neural Networks as Universal Mathematical Functions

Strip away all the marketing hype surrounding artificial intelligence, and what actually is a neural network? At its core, a neural network is simply a giant, highly flexible mathematical function:

$$
\text{Input} \longrightarrow f_{\theta}(\text{Input}) \longrightarrow \text{Output}
$$

Here, $\text{Input}$ is the raw numerical data entering the model, $f_{\theta}$ is the composed mathematical function implemented by the network's layers, and the subscript $\theta$ denotes the complete set of all learnable **parameters**—specifically the network's **weights** and **biases**—packed into one collection. Change the numbers in $\theta$, and you change what function $f_{\theta}$ computes.

How do these parameters work at the smallest scale? Inside each layer sit individual computational nodes called **neurons** (or **units**). Suppose a single unit receives two numerical inputs $x_1$ and $x_2$. It computes a weighted sum $z = w_1 x_1 + w_2 x_2 + b$, then passes $z$ through a non-linear **activation function** (a curved mathematical rule that bends the straight linear response, which we will analyze shortly). Each **weight** ($w_1, w_2$) scales how strongly its corresponding input influences the neuron—large positive weights amplify an input, negative weights suppress it, and a zero weight ignores it—while the **bias** ($b$) shifts the neuron's output up or down independently of the input, playing the exact same role as the $y$-intercept $c$ in the line equation $y = mx + c$.

> [!warning] Overloaded Term: "Bias" in Deep Learning vs. Statistics
> Watch out for the word **bias**, which changes meaning depending on context. Inside a neural network layer, a **bias** ($b$) is simply a learnable additive offset parameter—a geometric shift that lets a neuron fire even when its inputs are zero. That is completely distinct from **statistical bias** in the bias–variance trade-off (systematic error caused by an overly simplistic model underfitting the data) and from **social or dataset bias** (skewed real-world data).

All of the expressive power of $f_{\theta}$ comes from combining three structural ingredients—**layers**, **parameters** (weights and biases), and **depth**—alongside non-linear **activation functions**. You can picture the weights and biases as millions of tunable knobs and levers that warp and reshape incoming data **tensors** until useful structure emerges from raw pixels or plain text. In deep learning, the word **tensor** is simply the universal umbrella term for a multi-dimensional array of numbers: a single scalar is a $0$-D tensor, a $1$-D list of numbers (a vector) is a $1$-D tensor, a $2$-D grid (a matrix) is a $2$-D tensor, and a batch of RGB color images is a $4$-D tensor (indexed by batch size, color channels, height, and width).

### Universal Approximation, Depth vs. Width, and Hierarchical Feature Reuse

Why can a stack of simple weighted sums and non-linear curves model almost anything in the physical world? The theoretical foundation rests on **universal approximation**.

> [!theorem] Universal Approximation Principle
> A neural network containing even a single hidden layer equipped with non-linear activation functions and sufficient **width** (number of hidden units) can approximate virtually any complex continuous non-linear input–output relationship.

In plain terms, each unit inside a hidden layer applies a simple curved mathematical transformation, and combining enough of these units side by side gives the network enough flexibility to piece together arbitrarily intricate relationships—much like approximating any smooth curve by adding together enough small bumps or step-like pieces.

That raises a natural design question: if a single sufficiently *wide* hidden layer is already a universal approximator, why do we build *deep* networks with many layers stacked one on top of another?

- **Depth vs. Width:** **Depth** refers to stacking multiple hidden layers sequentially, whereas **width** refers to placing more units side by side within a single layer. While a shallow, wide architecture can theoretically approximate complex functions, it often needs an astronomically large number of units to memorize every combination of inputs directly. Deep networks compose patterns far more efficiently: for intricate problems, increasing depth allows the network to learn complex relationships faster and more cleanly than a flat, wide layer alone.
- **Hierarchical Feature Reuse:** Deep architectures gain tremendous efficiency through **hierarchical feature reuse**. Lower (earlier) layers focus on simpler, low-complexity patterns, while deeper layers take those intermediate outputs and recombine them into high-complexity concepts. For instance, if an early layer learns to detect vertical and horizontal edges, dozens of deeper detectors (for doors, windows, wheels, and text) can all reuse those exact same edge detectors instead of each learning edges from scratch. Deeper layers never have to recompute low-level patterns—they build directly atop what the lower layers already extracted.

> [!note] Architectural Intuition Across Modalities
> In practice, choosing how to distribute capacity across layers depends on the structure of the input. In image classification (e.g., sorting $100$ image categories), passing an image across progressive stages allows distinct feature groups to capture different parts and patterns of the visual scene. For textual applications such as social media sentiment analysis—handled by sequence-processing architectures like **Recurrent Neural Networks (RNNs)** (which read words step by step while carrying a running memory) and **Transformers** (which compare all words in a sequence simultaneously to weigh contextual relationships)—stacking deep layers one atop another boosts the contextual understanding capacity of each processing stage.

### Representation Learning and the Feature Hierarchy

The real magic of deep learning is not merely sorting items into buckets—it is **representation learning**.

> [!abstract] Definition: Representation Learning
> **Representation learning** is the process by which a deep neural network automatically transforms raw input data from a tangled, unorganized **default representation** into a structured **semantic representation** where similar examples cluster together and clean decision boundaries can easily separate distinct categories.

To make this concrete, think of two photographs of the same dog: one taken in bright sunlight and one in dim shade. In their raw **default representation** (thousands of raw pixel brightness numbers), those two images sit miles apart mathematically, while two completely different objects shot against the same white wall sit close together. Data points from different classes are jumbled together so tightly that no simple geometric boundary (like a flat plane) can divide them. Layer by layer, the network bends, stretches, and folds this coordinate space into a **semantic representation**—a coordinate system organized by *meaning* rather than raw pixel brightness—where all dogs cluster cleanly in one region and all cats in another, without any human ever coding what a dog looks like.

This semantic representation is constructed as a **bottom-up hierarchy of learned features**. Consider how a deep vision network processes an image:

1. **Early Layers:** Learn low-level visual primitives such as raw edges, sharp corners, and simple textures.
2. **Intermediate Layers:** Combine those primitives into recognizable components, curves, and specific shapes.
3. **Deepest Layers:** Assemble those shapes to identify full, complex objects—such as cars, human faces, or entire natural scenes.

Every level is built directly out of the level beneath it, and none of these intermediate stages are designed by hand.

### Real-World Applications and the Paradigm Shift

Automated representation learning now underpins breakthroughs across nearly every major scientific and industrial domain:

- **Computer Vision:** Self-driving car navigation, microscopic tumor detection in radiology, automated manufacturing quality control, and everyday facial recognition.
- **Natural Language Processing (NLP):** Large Language Models (LLMs) such as ChatGPT, real-time translation, sentiment analysis, and document summarization.
- **Audio and Speech:** Voice assistants such as Siri and Alexa, real-time speech transcription, and music generation.
- **Healthcare:** Drug discovery, protein-folding prediction via AlphaFold, radiology diagnosis, and personalized treatment planning.
- **Reinforcement Learning:** Game-playing agents such as AlphaGo, robotic control, and dynamic recommendation engines.
- **Science and Research:** Climate modeling, particle physics simulations, materials science discovery, and genomics analysis.

Zooming out, deep learning represents a fundamental shift in how we engineer software: we have moved from writing explicit deterministic programs to **curating high-quality data and designing mathematical objectives**, letting optimization algorithms discover the program automatically. Combining massive datasets, modern GPU compute, and architectural innovation continues to push this frontier toward increasingly generalizable intelligence.

That brings us to the operational heart of deep learning: knowing *what* a parameterized function $f_{\theta}$ can represent is only half the story. How does a network actually *find* the right millions of weights and biases $\theta$ starting from scratch?

## The Neural Network Training Pipeline

When a neural network is first created, it starts life completely blind. Its weights and biases are initialized randomly (or to arbitrary default values), meaning its earliest predictions are pure guesses. How does a collection of random numbers evolve into a system capable of rivaling or outperforming human experts?

The answer lies in a disciplined, iterative **four-step feedback loop**. Just like a student who takes a practice test, checks their mistakes, figures out why they made them, and adjusts their understanding before trying again, a neural network improves continuously through four repeating stages:

1. **Forward Pass:** Input data enters the input layer and travels forward through successive hidden layers of mathematical transformations until the output layer produces a prediction.
2. **Error Calculation:** The prediction is compared against the true **ground-truth target** (the verified correct label or numerical answer in the training data) using a **loss function**, yielding a single numerical score measuring how wrong the current guess was (where $0$ means perfection and larger values mean worse mistakes).
3. **Backpropagation:** Using the calculated error, the network traces responsibility backward from the output layer to the input layer, computing exactly how much every individual weight and bias contributed to the mistake.
4. **Weight Update:** An **optimizer**—the mathematical update algorithm that decides how to adjust parameters given their error signals—nudges the weights and biases so that the next forward pass yields a smaller error.

This four-step cycle repeats over and over until the error decreases and flattens out across consecutive steps—a state called **convergence**, signaling that the network has settled into a good parameter configuration and training can stop.

### How Backpropagation Works

Once the loss function puts a number on the network's mistake, **backpropagation** (short for *backward propagation of errors*) takes over to assign credit—or blame—to every single weight and bias inside the network.

> [!abstract] Definition: Backpropagation
> **Backpropagation** is the algorithm that applies the **chain rule** of calculus in reverse—from the output layer back to the input layer—to compute the gradient of the loss function $\mathcal{L}$ with respect to every weight $w$ and bias $b$ in the network.

Let's pause to clarify a subtle piece of terminology from multivariable calculus that shows up everywhere in deep learning: **derivative vs. gradient**. For a function of a single variable $g(x)$, its slope is a single scalar *derivative* $\frac{dg}{dx}$. A neural network's loss $\mathcal{L}$, however, depends simultaneously on thousands or millions of weights and biases. We therefore take the **partial derivative** $\frac{\partial \mathcal{L}}{\partial w}$ with respect to each individual weight $w$—measuring how steeply the loss $\mathcal{L}$ rises or falls when we nudge that single weight $w$ while holding every other parameter fixed. Packing all of those partial derivatives together into one vector gives the **gradient** of the loss.

How does the **chain rule** let backpropagation compute all of those partial derivatives so fast? Imagine a tiny two-step chain where an input $x$ is multiplied by a first weight $w_1$ to create an intermediate value $h = w_1 x$, which is then multiplied by a second weight $w_2$ to create the prediction $\hat{y} = w_2 h$, which feeds into the loss $\mathcal{L}(\hat{y})$. During the forward pass, we naturally compute and save the intermediate value $h$. Now reverse direction: at the end, we compute how sensitive the loss is to the output ($\frac{\partial \mathcal{L}}{\partial \hat{y}}$), then multiply backward by each layer's local slope using the chain rule:

$$
\frac{\partial \mathcal{L}}{\partial w_1} = \frac{\partial \mathcal{L}}{\partial \hat{y}} \cdot \frac{\partial \hat{y}}{\partial h} \cdot \frac{\partial h}{\partial w_1} = \frac{\partial \mathcal{L}}{\partial \hat{y}} \cdot w_2 \cdot x
$$

Here, $\frac{\partial \mathcal{L}}{\partial \hat{y}}$ is the error sensitivity at the output, $\frac{\partial \hat{y}}{\partial h} = w_2$ is the local slope of the second step, and $\frac{\partial h}{\partial w_1} = x$ is the local slope of the first step. What makes backpropagation remarkably efficient is that it **reuses the exact same network architecture and intermediate computations** performed during the forward pass in reverse. Rather than perturbing each of millions of weights one by one and re-running the entire network a million times to see what changes, backpropagation computes every single $\frac{\partial \mathcal{L}}{\partial w}$ and $\frac{\partial \mathcal{L}}{\partial b}$ in a single structured backward sweep.

Backpropagation tells us *which way* every weight pulls the error. Next, we need a concrete rule that turns those gradients into actual parameter updates.

## Gradient Descent and the Loss Landscape

Once backpropagation tells us the gradient for every weight, how do we actually update the parameters? We use an optimization method called **gradient descent**.

Picture the network's total error as a vast, high-dimensional geographic terrain known as a **loss landscape**, where your horizontal coordinates represent the values of all weights and biases, and your vertical elevation represents the resulting loss $\mathcal{L}$. Regions of high error form steep, dangerous peaks, while regions of low error form deep, optimal valleys. Training a neural network is literally a search for the lowest valley on this landscape.

In multivariable calculus, the gradient $\frac{\partial \mathcal{L}}{\partial w}$ points in the direction of **steepest ascent**—moving *along* the positive gradient climbs uphill and increases the loss. Therefore, to descend into a valley, we step in the **exact opposite direction** of the gradient, which is why a minus sign sits in the update rule:

$$
w_{\text{new}} = w_{\text{old}} - \eta \frac{\partial \mathcal{L}}{\partial w}
$$

Let's translate every piece of this equation: $w_{\text{old}}$ is the parameter's current value before the update (e.g., $w_1$), $w_{\text{new}}$ is its updated value after the step (e.g., $w_2$), $\frac{\partial \mathcal{L}}{\partial w}$ is the partial derivative (local slope) of the loss $\mathcal{L}$ with respect to that weight, and $\eta$ (the Greek letter *eta*) is the **learning rate**—a positive scalar controlling how big a step we take downhill.

A quick numerical check makes the minus sign crystal clear. Suppose a weight currently sits at $w_{\text{old}} = 2.0$, the learning rate is $\eta = 0.1$, and backpropagation tells us the slope is $\frac{\partial \mathcal{L}}{\partial w} = +4.0$. A positive slope means increasing $w$ climbs *uphill*, so the valley lies to the left; plugging in gives $w_{\text{new}} = 2.0 - (0.1)(4.0) = 1.6$, shifting $w$ cleanly left toward lower loss. Conversely, if the slope were negative (say, $-4.0$, meaning downhill lies to the right), subtracting a negative *adds* to the weight: $w_{\text{new}} = 2.0 - (0.1)(-4.0) = 2.4$, moving right into the valley. By taking repeated incremental steps downhill, the model steadily lowers its cost until it settles into a minimum.

On paper, stacking layers and running gradient descent looks completely smooth. Yet the moment researchers tried stacking dozens of layers together, a crippling calculus bottleneck brought learning to a halt.

## The Vanishing Gradient Problem and Stability Solutions

While backpropagation and gradient descent sound clean on paper, stacking dozens—or hundreds—of hidden layers exposes a severe mathematical obstacle known as the **vanishing gradient problem**.

> [!warning] The Vanishing Gradient Problem
> As the error signal propagates backward through many deep layers, the chain rule continuously multiplies local derivatives together. If these local derivatives are even slightly smaller than $1$, repeated multiplication causes the overall gradient to shrink exponentially. By the time the signal reaches the earliest layers, the gradient decays close to $0$, leaving the initial weights unable to update and completely stalling training.

To feel how violently exponential decay strikes, imagine a $10$-layer network where every layer's local derivative is $0.25$. Because the chain rule multiplies those local slopes together from output back to input, the error signal reaching the first layer is scaled by $0.25^{10} \approx 9.5 \times 10^{-7}$—less than one-millionth of its original strength! Even if the final layer sees a large error, the earliest layers receive an update so tiny that their weights stay effectively frozen.

This problem becomes drastically worse when networks rely on classical **saturating activation functions** such as the **sigmoid** function, $\sigma(z) = \frac{1}{1 + e^{-z}}$, which squashes any real number $z$ into an S-shaped curve strictly between $0$ and $1$. At its outer extremes (when $z$ is strongly negative so $\sigma(z) \to 0$, or strongly positive so $\sigma(z) \to 1$), the sigmoid curve flattens out almost completely horizontally. In these **saturated zones**, the slope (derivative) becomes nearly $0$—and even at its steepest midpoint ($z = 0$), the sigmoid's maximum derivative is only $0.25$. Passing a backward gradient through multiple stacked sigmoid layers multiplies tiny numbers by tiny numbers, causing the learning signal to vanish almost immediately.

Modern deep learning resolves gradient instability using three complementary architectural breakthroughs:

1. **Rectified Linear Unit (ReLU):** Defined simply as $\text{ReLU}(z) = \max(0, z)$, replacing sigmoid with ReLU preserves a constant derivative of $1$ for all positive inputs ($z > 0$). Multiplying $1 \times 1 \times \dots \times 1$ across ten or fifty layers never decays—eliminating positive-side saturation and allowing gradients to flow smoothly through deep stacks.
2. **Batch Normalization:** During training, each hidden layer's outputs can drift into extreme numerical ranges (shifting data into flat regions or destabilizing downstream layers). Batch normalization continuously re-centers and rescales layer outputs across each mini-batch (subtracting the batch mean and dividing by the batch standard deviation, followed by learnable scale and shift parameters), stabilizing internal distributions and smoothing the optimization landscape.
3. **Skip (Residual) Connections:** Instead of forcing a signal to travel exclusively through a transformation block $F(\mathbf{x})$, a skip connection adds the block's input straight to its output ($\mathbf{y} = F(\mathbf{x}) + \mathbf{x}$). This introduces a shortcut pathway bypassing one or more deep layers: during backpropagation, the derivative of the $+\mathbf{x}$ identity path is simply $1$, letting gradients flow directly across deep blocks without being repeatedly attenuated by long derivative chains.

Notice how central the choice of activation function was to solving vanishing gradients. Let's now examine activation functions directly—both why they are mathematically mandatory and how the standard options compare.

## Activation Functions

Why do neural networks need activation functions at all? Simply put, **activation functions give neural networks their non-linear expressive power**. Without a non-linear activation between layers, composing any number of linear matrix multiplications collapses mathematically into a single flat linear equation—no matter how deep the network is, it could never represent curved, non-linear boundaries. You can see this in two lines of algebra: if Layer 1 computes $\mathbf{h} = \mathbf{W}_1 \mathbf{x}$ and Layer 2 computes $\mathbf{y} = \mathbf{W}_2 \mathbf{h}$ with no non-linearity in between, substituting gives $\mathbf{y} = (\mathbf{W}_2 \mathbf{W}_1)\mathbf{x} = \mathbf{W}_{\text{eff}} \mathbf{x}$. Even $100$ stacked linear layers would collapse into a single matrix $\mathbf{W}_{\text{eff}}$, no more expressive than linear regression!

> [!warning] Overloaded Term: "Activation Function" vs. "Activations"
> Deep learning practitioners use the word **activation** in two closely related ways. An **activation function** is the fixed non-linear mathematical rule applied to each neuron's output (such as ReLU or Sigmoid). A layer's **activations**, by contrast, are the actual numerical output values produced by the neurons *after* applying that function during a forward pass (for example, when Section 1.3 budgets GPU memory for storing "activations"). Context always tells you whether we mean the *rule* or the *computed numbers*.

Different activation functions shape both the representational behavior and gradient flow of a network:

| Activation Function | Output Range | Key Strengths | Primary Limitations |
| :--- | :--- | :--- | :--- |
| **Sigmoid** | $(0, 1)$ | Smooth probabilistic interpretation (useful for binary outputs) | Severe saturation at extremes causes vanishing gradients in deep layers |
| **Tanh** ($\tanh$) | $(-1, 1)$ | Zero-centered outputs help balance optimization compared to sigmoid | Still saturates at outer extremes, leading to vanishing gradients |
| **ReLU** | $[0, \infty)$ | Fast, simple, constant derivative of $1$ for positive inputs; industry workhorse | Can suffer from **dead neurons** when inputs remain negative (zero gradient) |
| **Leaky ReLU & ELU** | $(-\infty, \infty)$ (small negative slope / smooth negative tail) | Preserves a small non-zero gradient for negative inputs, preventing dead neurons | Slightly more design choice/computation than plain ReLU |

Let's unpack two subtle terms from this table. First, why does **Tanh** ($\tanh(z) = \frac{e^z - e^{-z}}{e^z + e^{-z}}$) being **zero-centered** help compared to Sigmoid? Because Sigmoid outputs are strictly positive (always $> 0$), all incoming inputs to the next layer have the same sign, which can force gradients on its weights to move awkwardly in all-positive or all-negative zigzagging steps; Tanh outputs both negative and positive values centered around $0$, balancing those updates—though Tanh still flattens out near $-1$ and $+1$ and thus still suffers from vanishing gradients in deep stacks. Second, what is a **dead neuron** in ReLU? Because $\text{ReLU}(z) = 0$ for every $z \le 0$, if a large weight update pushes a neuron's weighted sum into negative territory for every training example, its output becomes $0$ and its derivative becomes $0$—so backpropagation multiplies its gradient by $0$ and the neuron can never recover.

In practice, ReLU serves as the standard workhorse for hidden layers because it breaks the flatness of saturating activations and computes cheaply. Whenever **dead neurons** (units stuck outputting $0$ with zero gradient) become a concern, switching to **Leaky ReLU** (which multiplies negative inputs by a tiny positive slope like $0.01z$ instead of zeroing them out) or **ELU** (Exponential Linear Unit, which curves smoothly into negative values) keeps a small gradient alive even in the negative region.

With non-linear activations, stable gradients, and deep hierarchies, a neural network gains immense capacity to fit almost any training dataset—which immediately introduces the opposite danger: fitting the training data *too* well.

## Overfitting, Generalization, and Regularization Overview

Achieving a near-zero error on the training set is *not* the real goal of deep learning. The true objective is **generalization**—ensuring that the trained model performs reliably on completely unseen real-world data. To test generalization honestly, engineers hold back two separate splits from the training set: a **validation set** (unseen data checked repeatedly *during* training to monitor generalization and tune design choices) and a **test set** (a locked-away final exam touched only once at the very end to estimate real-world performance).

> [!abstract] Definition: Overfitting
> **Overfitting** occurs when a model memorizes specific patterns and noise in the training dataset rather than learning generalizable underlying structure, resulting in overconfident, high performance on training data paired with poor performance on unseen validation or test data.

Think of a student who memorizes the exact wording of fifty practice exam questions instead of understanding the underlying math: they score $100\%$ on the practice sheet but stumble on brand-new questions. You can diagnose overfitting immediately from three classic warning signs:

- Training accuracy remains very high while validation accuracy drops.
- The training loss curve continues to decrease while the validation loss curve diverges upward.
- The model fails to perform reliably on unseen real-world or test inputs.

To keep models honest and force them to generalize, engineers deploy **regularization**—techniques that deliberately constrain a model's capacity or add controlled difficulty during training so memorization is discouraged. Four core regularization strategies form the foundation (whose optimization geometry we unpack further in Section 1.2):

1. **Dropout:** Randomly deactivates (temporarily sets to $0$) a set fraction of neurons—typically $20\%$–$50\%$—during each training pass (while keeping all neurons active during final inference). Because the network cannot rely on any single neuron always being present, it is forced to build redundant, robust internal pathways rather than fragile memorized shortcuts.
2. **$L_1$ and $L_2$ Regularization:** Add explicit mathematical penalty terms to the loss function based on weight magnitudes, discouraging giant, extreme weights and encouraging smaller, simpler, better-distributed parameters.
3. **Early Stopping:** Monitors validation error after every **epoch** (one full pass through the training dataset) and immediately halts training the moment validation performance stops improving—capturing the model right before it shifts from learning general patterns to memorizing noise.
4. **Data Augmentation:** Artificially expands training diversity by applying label-preserving transformations—such as flipping or cropping an image of a cat (it is still a cat!) or injecting small random noise—so the model learns invariance without collecting brand-new data.

We now understand the anatomy of a neural network—its layers, activations, backpropagation, gradient descent, and regularization defenses. Next, in Section 1.2, we step directly into the optimization engine to see how engineers configure training runs, why adaptive optimizers outperform basic gradient descent, which mathematical loss functions match which tasks, and how high-dimensional loss landscapes behave in practice.

---

# 1.2 Optimisation and Cost Functions

In Section 1.1, we introduced backpropagation and gradient descent as the core feedback loop that turns random initial weights into a trained network. Turning that high-level loop into a reliable, fast-converging training run, however, raises four immediate engineering questions: *Which knobs does the model learn versus which ones must you configure? How do you slice massive datasets and pick step sizes so training neither crawls nor explodes? Which mathematical loss function best encodes your real-world task? And how do modern optimizers navigate high-dimensional error terrains without getting trapped?* Let's tackle each one in sequence.

## Parameters vs. Hyperparameters

Before tuning a deep learning pipeline, you need a crystal-clear boundary between what the model learns on its own and what you, as the engineer, must configure in advance. In everyday programming, people casually call any configuration input a "parameter," so deep learning draws a strict terminological split to prevent confusion:

> [!abstract] Definition: Parameters vs. Hyperparameters
> - **Parameters** (specifically **weights** and **biases**) are the internal numerical values learned and updated automatically by the model during training.
> - **Hyperparameters** (such as learning rate, batch size, number of epochs, dropout rate, and network architecture) are external configuration settings chosen by the engineer *before* training begins to guide how the model learns.

A helpful analogy is a student completing an academic semester. The **parameters** are the actual knowledge the student absorbs over the term through practice and feedback. The **hyperparameters** are the external study conditions set up beforehand—which textbooks to use, the curriculum design, and the study schedule. Good hyperparameters do not hand the model the final answers, but they strongly determine whether the model can efficiently discover the best internal parameters.

## Training Mechanics: Epochs and Batch Size

Among those external hyperparameters, two fundamental choices control the rhythm and memory footprint of every training run: **epochs** and **batch size**.

> [!abstract] Definition: Epoch and Batch Size
> - An **epoch** is one complete pass of the entire training dataset through the neural network.
> - The **batch size** is the number of training examples grouped together and processed before performing a single gradient calculation and weight update.

Think of an epoch as completing one full revision of an entire study guide. In real-world deep learning, however, datasets are far too massive to load into memory and process all at once. Instead, we slice the dataset into manageable **mini-batches** and repeat a tight inner loop: *load a batch $\to$ compute gradients $\to$ update weights $\to$ repeat until the epoch completes*.

> [!warning] Overloaded Terms: "Batch," "Mini-Batch," "Iteration," and "Epoch"
> These scheduling terms are easy to mix up at first, so lock them down with a tiny numerical example. Suppose your training set has $1,000$ examples and you choose a **batch size** of $100$. Dividing the dataset into chunks of $100$ yields $10$ **mini-batches**. Running the four-step loop on one mini-batch performs $1$ weight update (often called one **step** or **iteration**). Stepping through all $10$ mini-batches completes $1$ **epoch** (meaning the network has seen all $1,000$ examples once, and its weights have been updated $10$ times). In everyday speech, engineers often shorten "mini-batch" to simply "batch," whereas feeding the entire dataset in a single chunk (batch size $= 1,000$, giving only $1$ weight update per epoch) is specifically called **full-batch** training—a contrast we will see firsthand in Section 1.4.

Choosing the batch size involves an important statistical and engineering trade-off:

- **Small Batch Sizes:** Yield fast, highly frequent weight updates per epoch with lower memory consumption, but because each mini-batch is only a tiny random snapshot of the full dataset, its estimated gradient has higher statistical variance—leading to volatile, noisier updates.
- **Large Batch Sizes:** Average the error across many examples at once, producing smoother, lower-variance, highly stable gradient estimates, but at the cost of higher memory overhead and fewer, more delayed weight updates per epoch.

## Learning Rate Dynamics: The Goldilocks Problem

Once you know *how often* weights update, the next question is *how far* they move on each update. Among all hyperparameters, the **learning rate** ($\eta$)—the step-size multiplier in Section 1.1's gradient descent rule $w_{\text{new}} = w_{\text{old}} - \eta \frac{\partial \mathcal{L}}{\partial w}$—is arguably the single most critical lever you will tune. It governs the exact step size the optimizer takes downhill along the loss landscape, setting the speed at which learning occurs. Imagine standing on the rim of a steep U-shaped bowl trying to reach the bottom; choosing $\eta$ is often called the **Goldilocks problem** of AI because neither extreme works:

- **Too Low:** The model takes microscopic steps, leading to agonizingly slow training that wastes compute time and leaves the optimizer prone to getting trapped in shallow, suboptimal local dips.
- **High / Much Too High:** Steps are far too aggressive. The optimizer leaps completely past the bottom of the valley onto an even steeper wall on the opposite side, causing violent zigzagging oscillations, upward bouncing in loss, or complete destabilization and divergence (where loss shoots toward infinity).
- **Just Right ("Sweet Spot"):** The optimizer descends smoothly and efficiently directly toward the lowest achievable loss.

### Engineering Stability Throughout Training

Even with a sensible initial learning rate, real training runs require active engineering safeguards to remain stable and efficient from the first epoch to the last:

1. **Learning Rate Decay (Schedules):** A step size that is great for racing across broad hills early in training is often too coarse to settle cleanly into the very bottom of a narrow valley later on. Rather than holding $\eta$ fixed, a **learning rate schedule** allows large, fast strides early in training and systematically shrinks $\eta$ as the model nears a valley for fine precision—for example, via **step decay** (dropping $\eta$ by a fixed factor every set number of epochs) or $1/t$ **decay** (smoothly shrinking $\eta$ in inverse proportion to the training step count $t$).
2. **Early Stopping:** Continuously monitors validation error at every epoch and halts training as soon as validation performance plateaus, preventing both overfitting and wasted compute.
3. **Data Shuffling:** Randomizes the order of training samples at the start of every epoch so the network cannot memorize the sequence in which examples appear—and so consecutive mini-batches do not contain lopsided streaks of a single class that yank weights back and forth.

## Modern Optimization Algorithms

Suppose you have picked a sensible batch size and learning rate schedule—is vanilla gradient descent enough? Standard **Stochastic Gradient Descent (SGD)**—called *stochastic* because each mini-batch is a random subset of the data, making its gradient a noisy random estimate of the true full-dataset gradient—updates weights using *only* the current mini-batch gradient. While SGD forms the theoretical backbone of neural network optimization, real loss surfaces rarely look like neat circular bowls. Often they resemble long, narrow canyons (**steep ravines**) where the side walls drop sharply while the canyon floor slopes only gently toward the exit. On such terrain, raw SGD bounces wastefully back and forth between the steep walls while crawling painfully slowly along the floor—and stalls almost completely across flat plateaus.

Modern deep learning therefore relies on smarter optimizers that remember past gradients and adapt to local geometry:

- **SGD with Momentum:** Introduces a **velocity** term that accumulates an exponentially weighted running history of past gradients—much like a heavy ball rolling downhill. Along the steep canyon walls, back-and-forth gradients point in opposite directions and cancel out, dampening wasteful side-to-side oscillations; meanwhile, consistent gentle slopes along the canyon floor add up in the same direction, building speed to push the optimizer smoothly through flat plateaus.
- **RMSProp (Root Mean Square Propagation):** Adapts the effective learning rate individually for every single parameter by tracking a running average of its recent **squared gradients** and dividing its update by the square root of that running average. If a weight sits along a violently steep direction (large squared gradients), its step size is automatically shrunk to prevent overcorrection; if it sits along a gentle direction (small squared gradients), it gets a relatively healthier step. This per-parameter balancing makes RMSProp especially strong for **non-stationary problems**—tasks where gradient magnitudes and data statistics shift over time, such as recurrent neural networks.
- **Adam (Adaptive Moment Estimation):** Combines the strengths of both Momentum (tracking the first statistical moment—the running mean, or velocity, of past gradients) and RMSProp (tracking the second moment—per-parameter adaptive scaling from running squared gradients). By simultaneously preserving directional inertia and adapting every parameter's effective step size to local terrain geometry, Adam converges rapidly and reliably, making it the standard default optimizer for most modern deep learning workloads.

| Optimizer | Core Mechanism | Key Advantage | Typical Use Case |
| :--- | :--- | :--- | :--- |
| **SGD** | Steps directly opposite current mini-batch gradient | Simple, foundational baseline | Simple landscapes or carefully tuned schedules |
| **SGD + Momentum** | Accumulates gradient velocity across past steps | Accelerates consistent progress; dampens ravine oscillations; clears plateaus | Steep valleys and noisy gradient landscapes |
| **RMSProp** | Scales each parameter's LR by running average of squared gradients | Prevents overcorrection along steep axes | Non-stationary tasks (e.g., RNNs) |
| **Adam** | Combines momentum with RMSProp-style per-parameter adaptation | Fast, stable convergence with minimal manual tuning | Default go-to optimizer for most deep learning workloads |

Every optimizer above—whether raw SGD or Adam—can only descend the terrain you give it. That raises the next fundamental question: *what exact mathematical formula carves out that error terrain in the first place?*

## Loss Functions vs. Cost Functions

How does a neural network know when it made a mistake—and how severe that mistake was? It relies on a mathematical compass. Before comparing specific formulas, it is worth clearing up a subtle terminological distinction that frequently trips up newcomers (especially because codebases and papers casually use the word "loss" for both):

> [!abstract] Definition: Loss Function vs. Cost Function
> - A **loss function** quantifies the prediction error for a **single individual data point**, providing localized feedback on one prediction.
> - A **cost function** aggregates (typically averages) those individual losses across the **entire training dataset** (or batch). The cost function is the grand global objective that the optimizer seeks to minimize.

Choosing the wrong cost function is like using a map of New York to navigate London: even the sharpest optimizer will steer your model reliably toward the wrong destination.

## Regression and Classification Loss Functions

The right loss function encodes both your task type—predicting a continuous number (**regression**) versus assigning discrete categories (**classification**)—and your practical assumptions about measurement noise, extreme outliers, and class balance.

### Regression Loss Functions

1. **Mean Squared Error (MSE):** The industry standard for continuous regression tasks (such as house price estimation, weather forecasting, and function fitting). Given $N$ samples indexed by $i = 1, \dots, N$, where $y_i$ is the true ground-truth target for sample $i$ and $\hat{y}_i$ (read "y-hat") is the model's predicted value:
   $$
   \text{MSE} = \frac{1}{N} \sum_{i=1}^{N} (y_i - \hat{y}_i)^2
   $$
   Here, $(y_i - \hat{y}_i)$ is the signed prediction error for sample $i$, squaring converts it into a squared error, and $\frac{1}{N}\sum_{i=1}^{N}$ averages across all $N$ examples. Why do we square the error? Squaring accomplishes two critical mathematical goals simultaneously: it guarantees every error term is **non-negative** (so positive and negative errors cannot cancel out), and it **penalizes large deviations far more severely** than small errors—an error of $1$ adds $1^2 = 1$ to the sum, whereas an error of $10$ adds $10^2 = 100$. That makes MSE ideal for precision-critical regression, though its heavy quadratic penalty also means a few corrupted extreme outliers can strongly pull the entire model off course.

2. **Mean Absolute Error (MAE):** Applies a **linear** penalty to deviations by replacing the square with an absolute value $\lvert y_i - \hat{y}_i \rvert$ (using the same $N$, $y_i$, and $\hat{y}_i$):
   $$
   \text{MAE} = \frac{1}{N} \sum_{i=1}^{N} \lvert y_i - \hat{y}_i \rvert
   $$
   Because errors are not squared (an error of $10$ costs only $10\times$ an error of $1$, not $100\times$), MAE is highly **robust against extreme outliers and noisy targets**. Its main mathematical drawback is that the V-shaped absolute value function is **non-differentiable at $0$**—its slope jumps abruptly from $-1$ to $+1$ right at zero error, which can cause gradients to jitter around the exact minimum unless the learning rate is shrunk carefully.

3. **Huber Loss:** Combines the best traits of both MSE and MAE. It acts **quadratically** (like MSE) for small errors—ensuring smooth differentiability and gentle, shrinking gradients near $0$—and switches seamlessly to **linear** behavior (like MAE) for large deviations beyond a chosen threshold so extreme outliers do not destabilize training.

### Classification and Distribution Loss Functions

4. **Cross-Entropy Loss:** The standard loss for categorical classification (such as image sorting or binary outcome prediction). Rather than measuring raw numerical distance like MSE, cross-entropy measures the divergence—or **unexpected surprise**—between the model's predicted probability distribution and the true target distribution.
   - For multi-class classification (choosing among $K > 2$ mutually exclusive classes), cross-entropy is paired with the **Softmax** function, which takes a vector of raw unconstrained output scores from the network, exponentiates each score (making every value strictly positive), and divides by their sum so the outputs form a normalized probability distribution summing to $1$.
   - For binary classification (predicting class $0$ vs. class $1$), it is paired with the **Sigmoid** function as **Binary Cross-Entropy (BCE)**, turning a single raw output score into the predicted probability of class $1$.
   - For a single sample where the model assigns probability $p_{\text{true}} \in (0, 1]$ to whichever class is actually correct, the cross-entropy loss simplifies cleanly to:
     $$
     \mathcal{L}_{\text{CE}} = -\log(p_{\text{true}})
     $$
   Let's test this formula with three tiny numbers (using the natural logarithm $\ln$): if the model is confidently right ($p_{\text{true}} = 0.99$), the loss is $-\ln(0.99) \approx 0.01$ (virtually zero penalty); if the model is purely guessing $50/50$ ($p_{\text{true}} = 0.50$), the loss is $-\ln(0.50) = \ln 2 \approx 0.693$; and if the model is confidently wrong ($p_{\text{true}} = 0.01$), the loss spikes to $-\ln(0.01) \approx 4.61$. Notice what happens as $p_{\text{true}} \to 0$: the negative logarithm shoots steeply upward toward $+\infty$. If the model is *confidently wrong*, cross-entropy punishes it harshly.

5. **Focal Loss:** Designed specifically for **severely imbalanced classification datasets**—for example, detecting rare medical anomalies or predicting diabetes versus non-diabetes in a population where healthy patients vastly outnumber diabetic patients. Under standard cross-entropy, thousands of easy majority-class examples each contribute a small loss that sums up to overwhelm the gradient from rare positive cases. Focal loss modifies cross-entropy by **dynamically down-weighting easy-to-classify examples** (multiplying well-classified confident examples by a tiny factor while keeping high weight on misclassified hard cases), forcing the model to concentrate its updates on difficult, minority-class samples.

6. **Kullback–Leibler (KL) Divergence:** Measures the information-theoretic divergence between entire continuous probability distributions rather than scoring a single discrete class label alone (quantifying how far a learned probability distribution strays from a target reference distribution). It forms a mathematical cornerstone of generative models such as **Variational Autoencoders (VAEs)**—networks that learn a smooth probability distribution over hidden representations so they can sample realistic new data—and plays a central role in **knowledge distillation**, where a compact "student" network is trained to match the full output probability distribution of a much larger "teacher" network.

| Loss Function | Primary Task | Mathematical Behavior | Best Scenario / Trade-off |
| :--- | :--- | :--- | :--- |
| **MSE** | Continuous regression | Quadratic penalty on errors | Precision-critical regression; heavily penalizes large errors and outliers |
| **MAE** | Continuous regression | Linear penalty on errors | Robust to extreme outliers and noisy targets; non-differentiable at $0$ |
| **Huber Loss** | Continuous regression | Quadratic near $0$, linear for large errors | Smooth optimization near $0$ plus outlier robustness |
| **Cross-Entropy** | Binary / multi-class classification | Negative log-likelihood ($-\log p_{\text{true}}$) with Sigmoid / Softmax | Standard classification; severely penalizes confident mistakes |
| **Focal Loss** | Imbalanced classification | Dynamically down-weights easy examples | Rare-event / imbalanced classes (e.g., rare disease detection) |
| **KL Divergence** | Distribution matching | Divergence between continuous distributions | Generative models (VAEs) and knowledge distillation |

### A Four-Step Framework for Selecting a Loss Function

Selecting a loss function should be treated as a first-class architectural decision—choosing poorly causes poor convergence or biased predictions. Follow a structured four-step engineering sequence:

1. **Define the Core Task:** Determine whether the problem is regression, classification, or ranking.
2. **Audit the Dataset:** Inspect for anomalies such as severe class imbalance, high target noise, or extreme outliers.
3. **Shortlist and Match:** Choose the loss tailored to those characteristics (e.g., MSE, MAE, Huber, Cross-Entropy, Focal Loss, or KL Divergence).
4. **Monitor Training Curves:** Continuously inspect training and validation loss trajectories to confirm predictable, stable convergence.

Once your chosen loss function defines the elevation at every point in parameter space, what does that high-dimensional landscape actually look like to an optimizer trying to traverse it?

## Navigating High-Dimensional Loss Landscapes

When gradient descent optimizes millions of weights simultaneously, it does not stroll down a smooth 2D parabola—it traverses a vast, high-dimensional loss landscape filled with distinct geometric hazards:

- **Global Minima:** The true mathematical optimum—the deepest valley on the entire surface with the lowest overall cost.
- **Local Minima:** Suboptimal pockets (valleys surrounded by higher ground in every direction) that can trap simple optimizers lacking momentum.
- **Flat Plateaus:** Nearly level regions where gradients approach $0$, causing training to stagnate.
- **Saddle Points:** Imagine sitting on a horse saddle: the surface curves *upward* along one axis (front-to-back, like a valley) and *downward* along another axis (left-to-right, like a ridge), while right at the center the slope is flat ($0$). Deep learning research has shown that in high-dimensional parameter spaces, **saddle points—not local minima—are the primary optimization obstacle**. Intuitively, for a zero-gradient point in a $1,000,000$-parameter network to be a true local minimum, *every single one* of those $1,000,000$ directions must curve upward simultaneously—an astronomically rare coincidence compared to having at least one downward escape direction!
- **Data Noise:** Small inconsistencies, measurement errors, or mislabeled records in raw training data distort the loss surface itself; because weight updates depend directly on loss derivatives, noisy loss surfaces can perturb gradients and degrade final predictions.

### Beyond First-Order Gradients: Curvature and the Hessian

A standard **first-order gradient** (first partial derivatives $\frac{\partial \mathcal{L}}{\partial w_i}$) tells you only the local *slope*—which way is downhill right now—but tells you nothing about the **curvature** of the surrounding terrain: whether you are standing inside a broad, gently sloping bowl, balancing on a razor-narrow ridge, or stalling right on a saddle point.

Mathematically, local curvature—whether the surface bends positively (bowl-shaped), negatively (hill-shaped), or sits flat ($0$ curvature) along every pair of directions—is captured by the **Hessian matrix**, the $P \times P$ matrix of all second-order partial derivatives $\frac{\partial^2 \mathcal{L}}{\partial w_i \partial w_j}$ across the network's $P$ parameters. In deep learning, however, computing and storing an exact Hessian is hopelessly impractical (even a modest $1$-million-parameter network would require a Hessian with $10^{12}$ entries!). Instead, modern adaptive optimizers like **Adam** exploit cheap, curvature-analogous per-parameter statistics (via running squared gradients) alongside **momentum**. This combination allows the optimizer to glide safely across flat plateaus, dampen destructive side-to-side oscillations inside steep ravines, and escape high-dimensional saddle points without paying the cost of exact second-order calculus.

## Regularization as Loss Landscape Modification

Even if an optimizer successfully locates a deep valley on the training loss surface, a deceptively low training cost can hide severe overfitting. Rather than hoping an optimizer magically avoids memorizing noise, **regularization directly reshapes the loss landscape** by modifying the objective function itself so that simpler, more generalizable solutions sit in lower valleys:

- **$L_2$ Regularization (Ridge):** Adds a scaled sum of **squared weights** ($\lambda \sum_j w_j^2$, where $\lambda > 0$ is a hyperparameter setting the penalty strength and $w_j$ are the model's weights) directly to the cost function. Geometrically, this smooths out sharp spikes in the loss landscape and keeps weight values small and evenly distributed across features, preventing the network from over-relying on any single feature.
- **$L_1$ Regularization (Lasso):** Adds a scaled sum of **absolute weights** ($\lambda \sum_j \lvert w_j \rvert$) to the cost function. Geometrically, this introduces sharp corners along the coordinate axes of the loss landscape that actively drive less important feature weights all the way to exact $0$—creating compact, **sparse** models (models whose weight matrices contain mostly zeros, effectively pruning uninformative features).

> [!warning] Overloaded / Related Term: "$L_2$ Regularization" vs. "Weight Decay"
> In deep learning frameworks like PyTorch, you will frequently see $L_2$ regularization referred to as **weight decay**. Why? Because when you differentiate the squared penalty $\frac{\lambda}{2} w^2$ and plug it into plain gradient descent, it subtracts an extra term $-\eta \lambda w$ at every step—literally shrinking ("decaying") every weight slightly toward $0$ on each update. Keep in mind that while the two are mathematically identical for plain SGD, adaptive optimizers like Adam rescale gradients per parameter, which subtly decouples pure weight decay from adding an $L_2$ term to the loss.

In practice, engineers combine $L_1$/$L_2$ penalties with **Dropout** (typically $20\%$–$50\%$ random neuron deactivation during training), **Data Augmentation** (flips, crops, noise), and **Batch Normalization**. Beyond stabilizing internal layer distributions and smoothing the optimization landscape, batch normalization also lets engineers safely use **significantly higher learning rates**, accelerating convergence without destabilizing training.

We now have the complete mathematical playbook for optimizing a neural network—hyperparameters, optimizers, loss functions, landscapes, and regularization. Yet none of this happens in the abstract: every forward pass, gradient, and optimizer state lives inside concrete matrices occupying finite silicon memory. In Section 1.3, we peel back the abstraction to look directly at the matrix algebra of layers, how to count parameters and memory by hand, and why GPU hardware physics governs deep learning performance.

---

# 1.3 Neural Network Architecture, Parameter Counting, and Efficiency

Up to this point, we have treated neural network layers somewhat abstractly—as generic boxes transforming inputs into predictions and passing gradients backward. To actually design models, size their memory budgets, and understand why training runs fast or stalls on real computers, we need to open one of those boxes and inspect the exact linear algebra and silicon hardware underneath.

## Fully Connected (Linear) Layers

Whether you are building a basic tabular classifier, a computer vision model, or a frontier Transformer, one fundamental building block appears everywhere: the **fully connected (linear) layer** (also commonly called a **dense layer**).

Why is it called "fully connected"? Because every single incoming input neuron wires directly to every single outgoing output neuron—no input is skipped. Its structural job is to project, mix, or compress an incoming input vector into a new coordinate representation. Just as a straight line in elementary algebra follows the scalar equation $y = mx + c$, a linear layer generalizes that **affine transformation** (a linear matrix multiplication followed by a constant vector shift) into arbitrary dimensions, and then passes the shifted result through an element-wise non-linear activation function $f$:

> [!abstract] Definition: Fully Connected (Linear) Layer
> Given an input column vector $\mathbf{x} \in \mathbb{R}^{n \times 1}$, a fully connected layer with $m$ output neurons applies a weight matrix $\mathbf{W} \in \mathbb{R}^{m \times n}$, adds a bias vector $\mathbf{b} \in \mathbb{R}^{m \times 1}$, and passes the result through an activation function $f$:
> $$
> \mathbf{y} = f(\mathbf{W}\mathbf{x} + \mathbf{b})
> $$

Let's read every symbol in plain English: $\mathbf{x}$ is the $n$-dimensional incoming feature vector (one entry per input signal); $\mathbf{W}$ is the learnable $m \times n$ matrix storing all pairwise connection strengths between inputs and outputs; $\mathbf{b}$ is the learnable $m$-dimensional bias vector shifting each output neuron's threshold; $f(\cdot)$ is the non-linear activation function (such as ReLU) applied independently to each of the $m$ entries; and $\mathbf{y}$ is the layer's $m$-dimensional output vector (its activations).

### Weight Matrix Geometry

The capacity and architecture of a linear layer are completely determined by the shape of its weight matrix $\mathbf{W}$:

- **Columns** correspond to the $n$ incoming input signals.
- **Rows** correspond to the $m$ outgoing output neurons—meaning each individual row of $\mathbf{W}$ contains the complete set of $n$ connection weights feeding into one specific output neuron (taking the dot product of Row $i$ with $\mathbf{x}$ produces the weighted sum for output neuron $i$).
- **Bias Vector:** Each of the $m$ output neurons receives one independent scalar shift from $\mathbf{b} \in \mathbb{R}^{m \times 1}$.

A quick concrete shape check makes this geometry effortless to visualize. Suppose a layer maps $n = 4$ incoming numbers to $m = 3$ outgoing neurons: $\mathbf{W}$ has shape $3 \times 4$, $\mathbf{x}$ has shape $4 \times 1$, and $\mathbf{b}$ has shape $3 \times 1$. Multiplying $(3 \times 4)(4 \times 1)$ yields a $(3 \times 1)$ vector, and adding the $(3 \times 1)$ bias produces the $(3 \times 1)$ output $\mathbf{y}$. In general, multiplying an $(m \times n)$ weight matrix by an $(n \times 1)$ input column vector yields an $(m \times 1)$ vector, and adding the $(m \times 1)$ bias vector produces the final $(m \times 1)$ output vector $\mathbf{y}$.

## Manual Parameter Counting and Memory Footprint

Behind a single concise line of code defining a linear layer lies a vast grid of learnable numbers. If you fail to track parameter counts, model sizes can balloon silently—exhausting GPU memory and crashing training runs. Equally important, parameter count reflects **model complexity**: building a massive, parameter-heavy model for a simple problem wastes memory and invites overfitting.

Every learnable value in a linear layer is either a weight or a bias. You can count the exact total in three reliable steps:

1. **Identify Dimensions:** Determine the number of incoming inputs $n$ and outgoing outputs $m$.
2. **Count Weights:** Multiply inputs by outputs to obtain $m \times n$ weight parameters (one entry for every cell of $\mathbf{W}$).
3. **Count Biases and Sum:** Add $m$ bias parameters (one per output neuron, matching the length of $\mathbf{b}$) to arrive at the master formula:

$$
\text{Total Parameters} = m \cdot n + m = m(n + 1)
$$

Here, $m \cdot n$ counts every entry in $\mathbf{W}$, the trailing $+ m$ counts every entry in $\mathbf{b}$, and factoring out $m$ yields $m(n + 1)$ (each of the $m$ output neurons owns $n$ incoming weights plus $1$ bias). Plugging in tiny numbers shows how fast counts grow: our $n = 4 \to m = 3$ toy layer holds $3(4 + 1) = 15$ parameters, whereas a single wider layer mapping $n = 1,000$ inputs to $m = 1,000$ outputs already holds $1,000 \times 1,001 = 1,001,000$ learnable numbers!

> [!example] Example: Counting Parameters and Verifying Shapes of a Linear Layer
> Consider a fully connected linear layer that projects an input vector of dimension $n$ to an output vector of dimension $m$. Determine the exact dimensions of the weight matrix $\mathbf{W}$, the bias vector $\mathbf{b}$, and the output vector $\mathbf{y}$, and derive the total count of learnable parameters in the layer.

**Solution:**
Let the input column vector be $\mathbf{x} \in \mathbb{R}^{n \times 1}$. Because each of the $m$ output neurons connects to all $n$ input signals, each output neuron requires $n$ weights, forming one row of $\mathbf{W}$. Stacking all $m$ rows gives a weight matrix of shape $\mathbf{W} \in \mathbb{R}^{m \times n}$.

Next, each of the $m$ output neurons requires one independent bias shift, giving a bias vector $\mathbf{b} \in \mathbb{R}^{m \times 1}$. Checking dimensions across the affine transformation confirms that the inner dimensions ($n$) match and the resulting sum aligns cleanly:

$$
\begin{aligned}
\text{shape}(\mathbf{W}\mathbf{x} + \mathbf{b}) &= (m \times n)(n \times 1) + (m \times 1) \\
&= (m \times 1)
\end{aligned}
$$

Thus, the output vector has shape $\mathbf{y} \in \mathbb{R}^{m \times 1}$. Summing the $m \cdot n$ weight entries in $\mathbf{W}$ and the $m$ bias entries in $\mathbf{b}$ yields the exact learnable parameter count:

$$
\text{Total Parameters} = m \cdot n + m = m(n + 1)
$$

This count directly governs the layer's parameter memory footprint. $\blacksquare$

> [!note] Total Training Memory Footprint
> While learnable parameter count is the starting point, actual GPU memory consumption during training must also budget for **activation memory** (the intermediate numerical outputs produced by each layer during the forward pass, which must stay cached in memory so backpropagation's chain rule can reuse them) and **optimizer states** (extra per-parameter buffers maintained by adaptive optimizers—for instance, Adam stores both a running momentum velocity and a running squared-gradient average for every weight and bias, tripling the state stored per parameter!).

## Matrix Operations in Forward Pass, Backpropagation, and GEMMs

So far we wrote $\mathbf{W}\mathbf{x} + \mathbf{b}$ for a *single* column vector $\mathbf{x}$. In real training, we never feed examples one by one—we pack an entire mini-batch of $B$ examples side by side into a single input matrix $\mathbf{X} \in \mathbb{R}^{n \times B}$. During the **forward pass**, the linear layer executes as a single unified matrix multiplication $\mathbf{W}\mathbf{X} + \mathbf{b}$. Notice a tiny shape mismatch: $\mathbf{W}\mathbf{X}$ has shape $(m \times B)$, whereas the bias vector $\mathbf{b}$ has shape $(m \times 1)$. Modern deep learning frameworks resolve this automatically through **broadcasting**—conceptually stretching the single $(m \times 1)$ bias column across all $B$ columns without manually duplicating it in memory, so every sample in the mini-batch receives the exact same bias shift concurrently.

When training switches to **backpropagation**, gradients flow backward through the exact same geometric structure by utilizing the **transpose** of the weight matrix, $\mathbf{W}^T \in \mathbb{R}^{n \times m}$ (formed by swapping the rows and columns of $\mathbf{W}$). Think about the dimensions: the forward pass mapped an $n$-dimensional input to an $m$-dimensional output using $\mathbf{W}$ ($m \times n$). On the return trip, an $m$-dimensional error gradient arrives at the layer's output and must be mapped back to an $n$-dimensional error gradient for the layer's inputs; multiplying by the $(n \times m)$ transpose $\mathbf{W}^T$ flips the dimensions cleanly back from $m$ to $n$, redistributing error responsibility in reverse without recomputing layer geometry.

### Hardware Intuition: Why GEMMs Matter

Why do linear layers run so fast on modern deep learning hardware? In computer architecture, dense matrix–matrix multiplications are executed as **General Matrix Multiplications (GEMMs)**—the single most intensely optimized mathematical primitive on modern GPUs. This creates direct links between architectural design and runtime speed:

- **Wider Layers:** Larger matrix dimensions expose more independent multiply–add operations, increasing parallel processing efficiency and maximizing hardware memory throughput.
- **Batch Size:** Directly shapes how matrices are **tiled** (sliced into small rectangular sub-blocks that fit inside ultra-fast on-chip memory right next to the compute cores) across GPU execution cores.
- **Contiguous Memory Layouts:** Storing matrix entries sequentially side by side in memory enables rapid, **coalesced memory reads**—allowing dozens of parallel GPU threads to pull a wide block of numbers in a single memory transaction instead of making scattered, slow lookups during intensive training loops.

Understanding that neural networks boil down to massive GEMMs immediately explains *why* modern deep learning runs on specialized processors rather than ordinary laptop CPUs—and why hardware physics now sets the speed limit for AI.

## The Efficiency Crisis and Processor Architectures (CPUs vs. GPUs)

Modern AI is colliding head-first with a silent physical crisis. Traditional silicon transistor scaling has slowed dramatically and can no longer keep pace with exponential growth in model sizes. Even more critically, **data movement—not arithmetic—dominates energy and time**. Physically shuttling tensors from external **High Bandwidth Memory (HBM)**—the large, high-speed stacked memory modules sitting alongside a GPU chip—across silicon wires to the actual arithmetic compute cores consumes orders of magnitude more energy than performing the multiplications and additions themselves.

To appreciate the scale of this physical constraint, consider a single modern autonomous vehicle test prototype: it generates roughly $6\text{ GB}$ of raw sensor data every $30\text{ s}$, producing so much thermal energy that it requires dedicated liquid cooling systems simply to stay operational. The future of deep learning therefore depends not merely on building *bigger* models, but on building *efficient* models.

### CPUs vs. GPUs

Handling massive tensor workloads requires matching the workload to the right processor architecture. Two performance metrics define the split: **latency** measures how fast a *single* task finishes from start to finish (like a sports car racing one passenger down a highway), whereas **throughput** measures how many *total* tasks complete per second (like a fleet of buses moving thousands of passengers simultaneously).

| Characteristic | Central Processing Unit (CPU) | Graphics Processing Unit (GPU) |
| :--- | :--- | :--- |
| **Core Architecture** | A few highly complex cores | Thousands of simpler, specialized cores |
| **Execution Strengths** | Intricate sequential logic, branching decisions, complex control flow | Massive data parallelism (millions of simultaneous matrix operations) |
| **Optimization Target** | **Low latency** on sequential / interactive tasks | **High throughput** on parallel matrix workloads |
| **Programming Note** | Runs traditional sequential code natively | Requires specialized software/kernels to convert operations for parallel execution |

Notice the last row: GPUs cannot simply execute ordinary sequential Python loops across thousands of cores automatically—they rely on specialized low-level parallel programs called **kernels** (such as pre-built CUDA GEMM libraries that frameworks like PyTorch invoke behind the scenes) to dispatch operations across thousands of cores simultaneously. Because deep learning is dominated by millions of independent matrix operations, GPUs—with thousands of parallel cores working simultaneously—outclass sequential CPUs by orders of magnitude.

Even on a top-of-the-line GPU, however, throwing more raw compute power at a neural network does not always make it faster. To understand *when* compute helps and *when* memory traffic chokes everything, engineers turn to the Roofline Model.

## The Roofline Model and the Memory Wall

When a neural network runs slower than expected on expensive hardware, how do you diagnose what is actually holding it back? Before answering, separate two hardware memory terms that newcomers often conflate:

> [!warning] Overloaded / Confusable Terms: "Memory Capacity" vs. "Memory Bandwidth"
> **Memory capacity** (measured in gigabytes, e.g., $80\text{ GB}$) is *how much* data can sit in memory at once—like the floor space of a warehouse. **Memory bandwidth** (measured in GB/s or TB/s) is *how fast* bytes can stream from memory to the compute cores—like the number of highway lanes leaving the warehouse. A neural network can easily fit inside a GPU's memory capacity and still run painfully slowly if memory bandwidth cannot keep the compute cores fed!

Engineers diagnose this exact balance using the **Roofline Model**, which plots a workload's achieved operational speed (in **FLOPs/s**, where one **FLOP** is a single Floating-Point Operation such as one addition or multiplication, and one **TFLOP** is $10^{12}$ FLOPs) against its **arithmetic intensity**:

> [!abstract] Definition: Arithmetic Intensity
> **Arithmetic intensity** is the ratio of mathematical operations performed (FLOPs) to the bytes of data transferred from memory:
> $$
> \text{Arithmetic Intensity} = \frac{\text{Total Mathematical Operations}}{\text{Total Bytes Transferred}}
> $$

The numerator counts how much real arithmetic work the processor gets done; the denominator counts how many bytes had to be hauled across the memory bus to feed that math. A quick contrast makes the ratio tangible: adding two vectors element by element loads two numbers from memory just to perform a single addition (very *low* arithmetic intensity—lots of byte movement for minimal math), whereas multiplying two large $1,000 \times 1,000$ matrices loads $2 \times 10^6$ numbers yet performs $2 \times 10^9$ multiply–add operations because every loaded number is reused $1,000$ times (very *high* arithmetic intensity).

On the Roofline plot, every workload falls into one of two distinct regimes:

1. **Memory-Bound Regime (Diagonal Slope — "The Memory Wall"):** Workloads with low arithmetic intensity sit on the steep diagonal slope and are **bandwidth-limited**. The processor spends most of its time starved, waiting for data to arrive from memory. In this regime, buying a chip with more raw peak FLOPs delivers *zero* speedup unless the kernel can reuse data more effectively inside tiny, ultra-fast on-chip **registers** and **caches** (small scratchpad storage sitting directly next to the compute cores).
2. **Compute-Bound Regime (Flat Horizontal Ceiling):** Workloads with high arithmetic intensity reach the flat horizontal roofline ceiling, fully saturating the processor's arithmetic units. This is where true hardware efficiency lives.

Formally, because a processor cannot finish faster than either its math hardware or its memory bus permits, the execution runtime of any kernel is bounded by the larger of its compute time and its memory-transfer time:

$$
\text{Runtime} = \max\left(\frac{\text{Total Compute}}{\text{Peak Compute}},\; \frac{\text{Total Data Movement}}{\text{Peak Bandwidth}}\right)
$$

Let's read both fractions inside the $\max(\cdot, \cdot)$: the first fraction, $\frac{\text{Total Compute}}{\text{Peak Compute}}$, divides the kernel's total required FLOPs by the chip's maximum arithmetic rate (FLOPs/s), giving the time required if memory were infinitely fast. The second fraction, $\frac{\text{Total Data Movement}}{\text{Peak Bandwidth}}$, divides the total bytes moved between memory and chip by the memory bus's peak transfer rate (bytes/s), giving the time required just to ferry the bytes. Whichever term is larger strictly dominates wall-clock runtime.

> [!warning] Peak TFLOPs Can Be Deceptive
> Advertised peak TFLOPs numbers only describe the flat ceiling of the Roofline chart. If an operation cannot reuse data locally in caches or registers, its runtime is locked to $\frac{\text{Total Data Movement}}{\text{Peak Bandwidth}}$, and no amount of raw FLOPs will accelerate it.

## Hardware Acceleration and Software Optimization Strategies

Breaking past the memory wall requires **symbiotic co-design**—engineering both specialized AI hardware and memory-aware software algorithms specifically for one another so fewer bytes move and more arithmetic happens per byte fetched.

### Domain-Specific Hardware Accelerators

- **NVIDIA Tensor Cores:** Specialized matrix-math circuits built inside modern GPUs to execute small matrix–matrix multiplications within a single clock cycle. Architectures like the **NVIDIA A100** deliver hundreds of TFLOPs of throughput by leveraging optimized **mixed-precision** arithmetic—executing heavy matrix multiplications in compact $16$-bit floating-point formats (which move twice as fast and compute far faster than standard $32$-bit numbers) while maintaining high-precision $32$-bit master copies where needed to preserve training stability.
- **Google TPUs and Systolic Arrays:** **Tensor Processing Units (TPUs)** are custom AI chips that arrange arithmetic processing elements in a physical two-dimensional grid called a **systolic array** (named after the rhythmic pumping of a heartbeat). Rather than repeatedly fetching and storing intermediate numbers from external memory, data flows continuously from core to core in a synchronized, pipelined wave—passing partial sums directly between neighboring units and dramatically reducing expensive round-trips to external memory.

### Software-Level Optimization Strategies

At the software level, engineers accelerate execution and shrink memory bottlenecks using three primary techniques (alongside memory-aware architectural blocks such as efficient attention management):

1. **Quantization:** Compresses model weights from high-precision $32$-bit floating-point numbers ($4$ bytes per weight) down to compact low-precision discrete formats—such as $8$-bit integers ($1$ byte per weight, immediately cutting the model's memory footprint and bandwidth traffic by $4\times$ and speeding up inference) or even $4$-bit formats ($0.5$ bytes per weight) to further boost effective memory bandwidth.
2. **Batching:** Aggregates multiple input examples into a single parallel matrix pass. Why does this beat the memory wall? Fetching a layer's weight matrix $\mathbf{W}$ from external memory costs the exact same byte transfer whether you process $1$ input or $64$ inputs—so batching amortizes that memory-bandwidth cost across many samples, climbing right up the Roofline slope toward high arithmetic intensity and full GPU core utilization.
3. **Kernel Fusion:** Combines multiple sequential operations into a single unified GPU kernel pass. Without fusion, executing $\text{ReLU}(\mathbf{W}\mathbf{x} + \mathbf{b})$ would run one kernel to compute $\mathbf{W}\mathbf{x} + \mathbf{b}$ and write the intermediate tensor out to slow external memory, then launch a second kernel to read that entire tensor *back* from external memory just to apply ReLU. By caching intermediate results directly inside fast on-chip registers, kernel fusion completely eliminates redundant slow reads and writes to external memory.

We have now built the complete Week 1 foundation—from how neural networks represent functions and learn via backpropagation, through optimizers, loss functions, and regularization, down to linear layer parameter counts and GPU execution physics. In Section 1.4, we turn every one of those ideas into working code by constructing, training, benchmarking, and diagnosing a real-world telecom customer churn classifier in PyTorch.

---

# 1.4 Experiential Learning: Customer Churn Prediction Using PyTorch

To see how every foundation from Week 1—tabular preprocessing, linear layers and parameter counting (Section 1.3), ReLU activations (Section 1.1), Binary Cross-Entropy loss, backpropagation, epochs, learning rates, and adaptive optimizers (Section 1.2)—comes together in working code, this experiential learning lab builds an end-to-end **Telecom Customer Churn Prediction** pipeline in **PyTorch** (a widely used Python deep learning library built around GPU-accelerated tensors and automatic differentiation) using the Kaggle *Telco Customer Churn* dataset (`WA_Fn-UseC_-Telco-Customer-Churn.csv`, hosted on AWS SageMaker and loaded directly from Amazon S3).

Across the entire notebook, the implementation follows the canonical PyTorch modeling lifecycle:

$$
\text{Dataset} \longrightarrow \text{Preprocessing} \longrightarrow \text{Neural Network} \longrightarrow \text{Forward Pass} \longrightarrow \text{Loss} \longrightarrow \text{Backpropagation} \longrightarrow \text{Optimizer} \longrightarrow \text{Training} \longrightarrow \text{Evaluation}
$$

## Problem Framing with the STAR Method

When tackling real-world deep learning problems, structuring the project using the **STAR** framework keeps every modeling and engineering decision clear and accountable:

- **Situation:** A telecom company wants to predict whether a customer is likely to churn (leave the service) based on real account and service attributes such as tenure, monthly charges, total charges, contract type, internet service, and payment method.
- **Task:** Build, train, evaluate, and systematically compare a binary classification neural network in PyTorch to answer six core engineering questions:
  1. How do you prepare a real-world Kaggle tabular dataset for PyTorch?
  2. How do you define a simple feed-forward neural network in PyTorch?
  3. How does the PyTorch training loop execute forward passes, loss computation, and backpropagation?
  4. Which loss function should be used for binary classification?
  5. How do **SGD**, **Adam**, and **RMSprop** compare under controlled settings?
  6. Which optimizer delivers the best test performance on this dataset?
- **Action:** Clean and encode the tabular dataset, apply stratified splitting and feature scaling, construct a multi-layer `ChurnNetwork`, train with `BCEWithLogitsLoss`, and benchmark SGD, Adam, and RMSprop under identical initial conditions and hyperparameters.
- **Result:** Compare convergence curves, final training loss, test accuracy, class-level precision, recall, $F_1$ score, and the best model's confusion matrix, then diagnose practical bottlenecks such as class imbalance, low churn recall, and overfitting risk.

## Data Inspection and Preprocessing Pipeline

Before touching any neural network layer, we lock down reproducibility and hardware placement. Because neural network weight initialization and train–test splits rely on pseudorandom numbers, fixing both the PyTorch and NumPy random seeds (`42`) ensures repeatable runs. Next, `torch.device('cuda' if torch.cuda.is_available() else 'cpu')` checks whether an NVIDIA GPU (accessed via NVIDIA's `cuda` platform) is present and falls back gracefully to `cpu` if not (in the lab execution, training ran on `cpu`). Loading `WA_Fn-UseC_-Telco-Customer-Churn.csv` yields a raw table of shape $(7,043, 21)$ containing $19$ customer/service attributes, a `customerID` identifier, and the binary target `Churn`:

```python
import copy
import numpy as np
import pandas as pd
import torch
import torch.nn as nn
import torch.optim as optim
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

torch.manual_seed(42)
np.random.seed(42)

device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
print('Device:', device)  # Output: Device: cpu

# Load dataset (hosted on Amazon S3 in the SageMaker lab environment)
DATA_PATH = 's3://amazon-sagemaker-540659180896-eu-north-1-b8vaiydi1i5zwz/shared/WA_Fn-UseC_-Telco-Customer-Churn.csv'
df = pd.read_csv(DATA_PATH)
print('Dataset shape:', df.shape)  # Output: (7043, 21)
```

Inspecting the raw columns and target counts immediately reveals two crucial real-world data characteristics:

- **Class Imbalance:** Out of $7,043$ customers, $5,174$ ($73.46\%$) are `No` (retained) and only $1,869$ ($26.54\%$) are `Yes` (churned). A naive model that simply predicts "No Churn" for everyone would already score roughly $73.5\%$ accuracy without learning anything useful!
- **Hidden Missing Values in String Columns:** Calling `df.isna().sum()` reports *zero* missing values across all $21$ columns. Yet `TotalCharges` is stored as text rather than a float because $11$ rows contain blank strings—a classic tabular data trap that only surfaces when coercing strings to numbers.

### Data Cleaning, Encoding, and Feature Scaling

Neural networks operate strictly on dense numerical tensors, and gradient descent is highly sensitive to mismatched feature scales—if one column ranges from $0$ to $8,000$ (`TotalCharges`) while another sits at $0$ or $1$, the loss surface stretches into the narrow, steep ravines we analyzed in Section 1.2. Why does each step in the preprocessing pipeline matter?

1. **Drop Non-Predictive Identifiers:** `customerID` is a unique row label that carries zero generalizable signal and would encourage pure memorization.
2. **Coerce String Numerics & Drop Corrupted Rows:** Converting `TotalCharges` via `pd.to_numeric(..., errors='coerce')` turns the $11$ blank text entries into `NaN`, and dropping those rows shrinks the clean dataset from $7,043$ to $7,032$ rows.
3. **Encode Target & Categorical Predictors:** Map `Churn` from `Yes`/`No` to binary floats ($1$/$0$), and apply **one-hot encoding** (`pd.get_dummies(..., drop_first=True, dtype=float)`) to turn every text category column into binary $0/1$ indicator columns. Setting `drop_first=True` removes one redundant baseline category per column (since knowing all other indicators are $0$ already implies the omitted baseline) to prevent perfect **multicollinearity** (exact linear redundancy among input columns), expanding the input matrix to **$30$ numerical features** of shape $(7,032, 30)$.
4. **Stratified Train–Test Split & Leakage-Free Scaling:** Split the data $80\% / 20\%$ using `stratify=y` so both the $5,625$ training rows and $1,407$ test rows preserve the exact $\approx 73.4\% / 26.6\%$ class balance. Then standardize every feature to zero mean and unit standard deviation with `StandardScaler`, fitting `.fit_transform()` **only** on `X_train` and applying `.transform()` (using the training mean and standard deviation) to `X_test`—never fit on test data, or held-out test statistics cause **data leakage** into training.
5. **PyTorch Tensor Conversion:** Cast arrays to `torch.float32` (standard $32$-bit single-precision floats matching PyTorch layer weights) and transfer them to `device` with `.to(device)` (PyTorch requires data and model parameters to reside on the same processor). Finally, reshape `y_train` and `y_test` using `.view(-1, 1)`: passing `-1` lets PyTorch infer the row count automatically, turning flat $1$-D vectors of shape `(5625,)` into $2$-D column tensors of shape `(5625, 1)` so target shapes $(N, 1)$ match our network's single-output tensor without silent broadcasting bugs.

```python
# Step 4: Clean and encode tabular data
df = df.drop(columns=['customerID'])
df['TotalCharges'] = pd.to_numeric(df['TotalCharges'], errors='coerce')
df = df.dropna(subset=['TotalCharges']).reset_index(drop=True)
df['Churn'] = df['Churn'].map({'Yes': 1, 'No': 0})

X = pd.get_dummies(df.drop(columns=['Churn']), drop_first=True, dtype=float)
y = df['Churn'].astype(np.float32).values  # X.shape -> (7032, 30)

# Step 5: Stratified 80/20 split, standardization, and tensor conversion
X_train, X_test, y_train, y_test = train_test_split(
    X.values, y, test_size=0.20, random_state=42, stratify=y
)

scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

X_train = torch.tensor(X_train, dtype=torch.float32).to(device)
X_test = torch.tensor(X_test, dtype=torch.float32).to(device)
y_train = torch.tensor(y_train, dtype=torch.float32).view(-1, 1).to(device)
y_test = torch.tensor(y_test, dtype=torch.float32).view(-1, 1).to(device)
# Shapes: X_train -> torch.Size([5625, 30]), X_test -> torch.Size([1407, 30])
```

With clean, standardized tensors ready in memory, we can now construct our first neural network directly out of the linear layers and ReLU activations from Sections 1.1 and 1.3.

## Model Architecture, Parameter Count, and Loss Function

To classify $30$-dimensional standardized customer vectors, we build a **feed-forward neural network** (often called a **Multi-Layer Perceptron**, or **MLP**, where data flows strictly forward through stacked fully connected layers without loops). In PyTorch, every custom network subclasses `nn.Module` (calling `super().__init__()` so PyTorch automatically tracks all nested layer parameters for backpropagation and device placement). Inside, `nn.Sequential` chains three fully connected `nn.Linear(in_features, out_features)` layers interspersed with non-linear `nn.ReLU()` activations, and the `forward(self, x)` method defines the forward pass executed whenever we call `model(x)`:

$$
\mathbb{R}^{30} \xrightarrow{\text{Linear}(30, 32)} \text{ReLU} \xrightarrow{\text{Linear}(32, 16)} \text{ReLU} \xrightarrow{\text{Linear}(16, 1)} \text{Logit } z \in \mathbb{R}
$$

Notice how tensor shapes evolve step by step across the entire training set: because PyTorch stores datasets with *samples along rows*, `X_train` enters with shape $(5625, 30)$, passes through `nn.Linear(30, 32)` to become $(5625, 32)$, compresses through `nn.Linear(32, 16)` to $(5625, 16)$, and exits `nn.Linear(16, 1)` as $(5625, 1)$—one raw score per customer.

```python
input_dim = X_train.shape[1]  # 30 features

class ChurnNetwork(nn.Module):
    def __init__(self, input_dim):
        super().__init__()
        self.network = nn.Sequential(
            nn.Linear(input_dim, 32),
            nn.ReLU(),
            nn.Linear(32, 16),
            nn.ReLU(),
            nn.Linear(16, 1)
        )

    def forward(self, x):
        return self.network(x)

model = ChurnNetwork(input_dim).to(device)
criterion = nn.BCEWithLogitsLoss()
```

Applying the manual parameter-counting rule from Section 1.3 ($\text{Parameters} = (d_{\text{in}} \times d_{\text{out}}) + d_{\text{out}}$, where $d_{\text{in}}$ is the incoming feature dimension and $d_{\text{out}}$ is the outgoing neuron count), we can inspect the exact capacity of `ChurnNetwork`:

| Layer | Transformation | Activation | Weight Matrix Shape | Bias Shape | Learnable Parameters |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **Hidden Layer 1** | `nn.Linear(30, 32)` | `ReLU` | $32 \times 30$ | $32$ | $30 \times 32 + 32 = 992$ |
| **Hidden Layer 2** | `nn.Linear(32, 16)` | `ReLU` | $16 \times 32$ | $16$ | $32 \times 16 + 16 = 528$ |
| **Output Layer** | `nn.Linear(16, 1)` | None (Raw Logit) | $1 \times 16$ | $1$ | $16 \times 1 + 1 = 17$ |
| **Total** | — | — | — | — | **$1,537$** |

> [!warning] Overloaded / Subtle Distinction: "Logit" vs. "Probability"
> Notice that the output layer produces a **logit** $z \in (-\infty, +\infty)$, *not* a probability $p \in (0, 1)$. A **logit** is the raw, unbounded real score emitted by the final linear layer before any Sigmoid squashing (mathematically, the log-odds $\ln\frac{p}{1-p}$: $z = 0$ corresponds to probability $0.5$, strongly positive $z$ pushes $p$ close to $1$, and strongly negative $z$ pushes $p$ close to $0$). Never treat a raw logit directly as a probability without passing it through `torch.sigmoid(z)` first!

> [!note] Why `BCEWithLogitsLoss` Instead of `Sigmoid` + `BCELoss`?
> Notice that `ChurnNetwork` deliberately omits a final `nn.Sigmoid()` layer and outputs a raw unbounded **logit** $z$. Pairing raw logits with `nn.BCEWithLogitsLoss()` fuses the Sigmoid squashing function and Binary Cross-Entropy loss (Section 1.2) into a single numerically stable computation via the **log-sum-exp trick** (an algebraic rearrangement that avoids computing extreme exponentials like $e^{100}$ or taking $\log(0)$)—preventing floating-point underflow or $\log(0)$ blow-ups when logits are very large or very negative. During inference, we explicitly apply `torch.sigmoid(logits)` to convert logits into churn probabilities in $(0, 1)$.

## Baseline PyTorch Training Loop and Evaluation (Adam)

With the architecture and loss function (`criterion`) defined, we wire up Section 1.1's four-step feedback loop using **Adam** (`optim.Adam(model.parameters(), lr=0.001)`) at learning rate $\eta = 0.001$ for $50$ epochs. Notice that this lab feeds the entire `X_train` tensor ($5,625$ samples) in a single pass per epoch—meaning each epoch executes just one **full-batch** gradient update rather than multiple mini-batch iterations:

```python
# Step 8: Baseline training loop using Adam
model = ChurnNetwork(input_dim).to(device)
criterion = nn.BCEWithLogitsLoss()
optimizer = optim.Adam(model.parameters(), lr=0.001)

epochs = 50
train_losses = []

for epoch in range(epochs):
    model.train()

    outputs = model(X_train)          # 1. Forward pass (raw logits)
    loss = criterion(outputs, y_train) # 2. Compute BCEWithLogitsLoss

    optimizer.zero_grad()             # 3. Clear gradients from previous step
    loss.backward()                   # 4. Backpropagate gradients
    optimizer.step()                  # 5. Update weights and biases

    train_losses.append(loss.item())

    if (epoch + 1) % 10 == 0:
        print(f'Epoch [{epoch+1}/{epochs}], Loss: {loss.item():.4f}')
```

Every single PyTorch idiom inside that loop maps directly to the theory we just learned:

- `model.train()` puts the network into training mode (essential whenever layers such as Dropout or Batch Normalization behave differently during training versus evaluation).
- `outputs = model(X_train)` executes `forward()` to produce raw logits of shape $(5625, 1)$, and `criterion(outputs, y_train)` computes the mean `BCEWithLogitsLoss` cost across all $5,625$ customers.
- `optimizer.zero_grad()`, `loss.backward()`, and `optimizer.step()` drive optimization. Why is `optimizer.zero_grad()` essential before every backward pass? Because PyTorch **accumulates** (adds) newly computed gradients into each parameter's `.grad` buffer by default; forgetting to zero them would sum gradients across epochs and corrupt the descent direction. Calling `loss.backward()` invokes PyTorch's automatic differentiation engine (**autograd**), sweeping backward through the recorded computation graph to fill every `.grad` buffer, and `optimizer.step()` reads those gradients to update all $1,537$ weights and biases in place.
- `loss.item()` extracts the scalar cost as a plain Python float so storing it in `train_losses` does not accidentally keep the entire autograd graph alive in memory.

Logging the training loss every $10\text{th}$ epoch confirms smooth, monotonic convergence across the $50$ full-batch updates:

| Epoch | $10 / 50$ | $20 / 50$ | $30 / 50$ | $40 / 50$ | $50 / 50$ |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Training Loss (`BCEWithLogitsLoss`)** | $0.6586$ | $0.6140$ | $0.5662$ | $0.5197$ | $0.4835$ |

Next, we evaluate generalization on the $1,407$ held-out test customers. We switch the network to inference mode via `model.eval()` (turning off training-only behaviors like Dropout) and wrap the forward pass in `with torch.no_grad():`—disabling PyTorch's autograd graph tracking to save memory and speed up prediction since no backward pass is needed. Applying `torch.sigmoid(logits)` converts raw logits into probabilities in $(0, 1)$, which we threshold at $0.5$ (`(probabilities >= 0.5).float()`) to get binary $0/1$ class predictions. Calling `.cpu().numpy()` converts PyTorch tensors back into plain NumPy arrays on host memory for `scikit-learn`'s evaluation utilities:

```python
# Step 9: Evaluate the baseline Adam model
model.eval()

with torch.no_grad():
    logits = model(X_test)
    probabilities = torch.sigmoid(logits)
    predictions = (probabilities >= 0.5).float()

accuracy = accuracy_score(y_test.cpu().numpy(), predictions.cpu().numpy())
print('Test Accuracy:', round(accuracy, 4))
print(classification_report(
    y_test.cpu().numpy(),
    predictions.cpu().numpy(),
    target_names=['No Churn', 'Churn']
))
```

Evaluating this baseline Adam model on the $1,407$ held-out test customers produces an overall **Test Accuracy of $75.69\%$ ($0.7569$)**—a reasonable starting point for churn prediction (where $>70\%$–$75\%$ is considered a decent baseline)—but inspecting the full classification report tells a much more revealing story. Here, **Precision** measures what fraction of predicted positives are actually right, **Recall** measures what fraction of *actual* positives the model successfully catches, **$F_1$-Score** is the harmonic mean balancing precision and recall, and **Support** is the true number of test customers in each class:

| Class / Average | Precision | Recall | $F_1$-Score | Support |
| :--- | :---: | :---: | :---: | :---: |
| **No Churn ($0$)** | $0.76$ | $0.97$ | $0.85$ | $1,033$ |
| **Churn ($1$)** | $0.68$ | **$0.16$** | **$0.26$** | $374$ |
| **Macro Avg** | $0.72$ | $0.57$ | $0.56$ | $1,407$ |
| **Weighted Avg** | $0.74$ | $0.76$ | $0.70$ | $1,407$ |
| **Overall Accuracy** | — | — | **$0.76$** ($75.69\%$) | $1,407$ |

Although overall accuracy looks solid at $75.69\%$, the baseline catches **only $16\%$ of customers who actually churn** (recall $= 0.16$) while correctly flagging $97\%$ of retained customers—a stark reminder of why accuracy alone is misleading on imbalanced datasets.

That naturally raises two experimental questions: first, how much of this result comes from our choice of optimizer (**Adam** vs. **SGD** vs. **RMSprop**)? And second, once we pick the strongest optimizer, what deeper causes still limit churn recall? Let's run a strictly controlled optimizer benchmark next.

## Controlled Optimizer Benchmark: SGD vs. Adam vs. RMSprop

How dramatically does the choice of optimizer reshape learning when every other variable is held strictly constant?

> [!example] Example: Controlled Optimizer Benchmark on Customer Churn Prediction
> Using the preprocessed telecom churn dataset ($5,625$ training samples, $1,407$ test samples, $30$ standardized features), the same neural network architecture (`Linear(30, 32) -> ReLU -> Linear(32, 16) -> ReLU -> Linear(16, 1)`), `BCEWithLogitsLoss`, identical initial weights (`torch.manual_seed(42)`), full-batch updates for $50$ epochs, and a fixed learning rate of $\eta = 0.001$, implement a controlled benchmark comparing **SGD**, **Adam**, and **RMSprop** on final training loss, convergence trajectory, test accuracy, and the best model's confusion matrix.

**Solution:**
To guarantee a strictly fair apples-to-apples comparison, we encapsulate training and evaluation inside a reusable `train_model()` helper that resets `torch.manual_seed(42)` immediately before instantiating `ChurnNetwork`. This ensures that SGD, Adam, and RMSprop all begin from the exact same initial weights—the exact same starting coordinates on the loss landscape:

```python
# Step 10 & 11: Controlled optimizer benchmark
def train_model(optimizer_name, lr=0.001, epochs=50):
    torch.manual_seed(42)
    model = ChurnNetwork(input_dim).to(device)
    criterion = nn.BCEWithLogitsLoss()

    if optimizer_name == 'SGD':
        optimizer = optim.SGD(model.parameters(), lr=lr)
    elif optimizer_name == 'Adam':
        optimizer = optim.Adam(model.parameters(), lr=lr)
    elif optimizer_name == 'RMSprop':
        optimizer = optim.RMSprop(model.parameters(), lr=lr)
    else:
        raise ValueError('Unknown optimizer')

    losses = []
    for epoch in range(epochs):
        model.train()
        outputs = model(X_train)
        loss = criterion(outputs, y_train)

        optimizer.zero_grad()
        loss.backward()
        optimizer.step()
        losses.append(loss.item())

    model.eval()
    with torch.no_grad():
        probabilities = torch.sigmoid(model(X_test))
        predictions = (probabilities >= 0.5).float()

    accuracy = accuracy_score(y_test.cpu().numpy(), predictions.cpu().numpy())
    return model, losses, accuracy

results = {}
for optimizer_name in ['SGD', 'Adam', 'RMSprop']:
    _, losses_i, accuracy_i = train_model(optimizer_name, lr=0.001, epochs=50)
    results[optimizer_name] = {
        'accuracy': accuracy_i,
        'final_loss': losses_i[-1],
        'losses': losses_i
    }
```

Executing all three controlled experiments yields the following benchmark table:

| Optimizer | Learning Rate ($\eta$) | Epochs (Full-Batch) | Final Training Loss | Test Accuracy |
| :--- | :---: | :---: | :---: | :---: |
| **SGD** | $0.001$ | $50$ | $0.7178$ ($0.717783$) | $30.63\%$ ($0.306326$) |
| **Adam** | $0.001$ | $50$ | $0.5452$ ($0.545225$) | $73.42\%$ ($0.734186$) |
| **RMSprop** | $0.001$ | $50$ | **$0.4222$** ($0.422232$) | **$79.96\%$** ($0.799574$) |

> [!note] Why Did Adam Differ Between Step 8 ($75.69\%$) and Step 11 ($73.42\%$)?
> In the standalone run (Step 8), an earlier `model = ChurnNetwork(input_dim)` call in Step 6 had already consumed PyTorch's random number stream after `torch.manual_seed(42)`, so Step 8's re-instantiated model started from a *different* random weight initialization. Resetting `torch.manual_seed(42)` inside `train_model()` eliminates initialization variance across optimizers—and illustrates firsthand how sensitive short $50$-step training runs are to initial weights.

**Convergence Curves and Confusion Matrix Evaluation:**

Plotting each optimizer's per-epoch loss curve exposes *why* their final accuracies diverge so dramatically:

```python
# Step 13: Plot optimizer convergence
import matplotlib.pyplot as plt

plt.figure(figsize=(8, 5))
for name, values in results.items():
    plt.plot(values['losses'], label=name)

plt.xlabel('Epoch')
plt.ylabel('Training Loss')
plt.title('Optimizer Convergence Comparison')
plt.legend()
plt.grid(True)
plt.show()
```

> [!figure] Figure Placeholder: Optimizer Convergence Comparison - Training loss trajectories over 50 epochs for SGD, Adam, and RMSprop at learning rate 0.001

Connecting these curves back to the optimization theory from Section 1.2 clarifies what happens on the loss landscape:

- **SGD ($0.7178$ loss, $30.63\%$ accuracy):** With no momentum and no adaptive per-parameter scaling, a small fixed learning rate of $\eta = 0.001$ across only $50$ full-batch steps barely nudges the weights from their random initialization. Its loss curve flattens almost immediately near the random-chance $50/50$ cross-entropy ceiling we derived in Section 1.2 ($-\ln(0.50) = \ln 2 \approx 0.693$), leaving predictions worse than guessing the majority class.
- **Adam ($0.5452$ loss, $73.42\%$ accuracy):** Adam steadily descends using adaptive moment estimates, escaping the initial plateau, though over just $50$ full-batch updates it converges more conservatively than RMSprop on this tabular landscape.
- **RMSprop ($0.4222$ loss, $79.96\%$ accuracy):** RMSprop rescales each parameter's step size immediately via an exponentially decaying moving average of squared gradients, descending smoothly and continuously without flattening prematurely to achieve the lowest loss and nearly $80\%$ test accuracy.

Finally, selecting the best-performing optimizer (`RMSprop`) and inspecting its **confusion matrix**—a $2 \times 2$ breakdown cross-tabulating true customer labels against model predictions into **True Negatives ($\text{TN}$)** (retained customers correctly predicted to stay), **False Positives ($\text{FP}$)** (retained customers falsely flagged as leaving), **False Negatives ($\text{FN}$)** (churning customers the model missed), and **True Positives ($\text{TP}$)** (churning customers correctly caught)—quantifies how well it separates actual churners from retained customers on the $1,407$ test samples:

```python
# Step 14: Confusion Matrix for the best optimizer
best_optimizer = max(results, key=lambda name: results[name]['accuracy'])
best_model, _, best_accuracy = train_model(best_optimizer, lr=0.001, epochs=50)

best_model.eval()
with torch.no_grad():
    best_predictions = (torch.sigmoid(best_model(X_test)) >= 0.5).int().cpu().numpy()

cm = confusion_matrix(y_test.cpu().numpy(), best_predictions)
```

| | **Predicted: No Churn ($0$)** | **Predicted: Churn ($1$)** | **Row Total (Actual Support)** |
| :--- | :---: | :---: | :---: |
| **Actual: No Churn ($0$)** | **$913$** ($\text{TN}$) | $120$ ($\text{FP}$) | $1,033$ |
| **Actual: Churn ($1$)** | $162$ ($\text{FN}$) | **$212$** ($\text{TP}$) | $374$ |

Reading these counts directly into the metric formulas shows concrete progress: **Churn Recall** ($\frac{\text{TP}}{\text{TP} + \text{FN}}$) climbs from the baseline Adam run's $16\%$ up to $212 / 374 = 56.68\%$, **Churn Precision** ($\frac{\text{TP}}{\text{TP} + \text{FP}}$) reaches $212 / (212 + 120) = 63.86\%$, and overall accuracy ($\frac{\text{TN} + \text{TP}}{\text{Total}}$) hits $(913 + 212) / 1,407 = 79.96\%$ across all test customers. Even so, $162$ churning customers still slip through undetected as false negatives.

The experiment reinforces a core practical principle: optimizer performance depends on the specific dataset, batching regime, and hyperparameter configuration rather than a single universal rule, and controlled experiments holding architecture, seed, and $\eta$ constant enable objective engineering decisions. $\blacksquare$

> [!note] Dynamic Execution and Reproducibility Caveat
> As emphasized in the notebook's Result summary, exact test accuracy and final training loss depend dynamically on preprocessing choices, random seed state, PyTorch version, and underlying hardware (`cpu` vs. `cuda`). Results should always be computed dynamically upon execution rather than hard-coded.

## Diagnosing Low Recall, Class Imbalance, and Overfitting

Why did our baseline Adam model capture only $16\%$ recall on the churning class despite $75.69\%$ overall accuracy—and why does even the $79.96\%$-accurate RMSprop model still miss $162$ of $374$ churners? Three interconnected practical causes explain this behavior:

1. **Class Imbalance ($73.46\%$ No Churn vs. $26.54\%$ Churn):** Under standard unweighted `BCEWithLogitsLoss()` and a default $0.5$ probability threshold, the loss gradient is dominated by the majority `No Churn` class. A network can slash overall loss simply by pushing predicted probabilities downward toward `No Churn`, inflating overall accuracy while starving minority-class recall.
2. **Small Dataset Size and Overfitting Risk:** With only $5,625$ training rows ($7,032$ total after cleaning), a feed-forward neural network can easily overfit noise or fail to generalize nuanced minority churn patterns robustly without stronger regularization or more data.
3. **Unoptimized Hyperparameters and Full-Batch Training:** Running just $50$ full-batch epochs (only $50$ gradient updates total!) with a fixed learning rate ($\eta = 0.001$), no mini-batch `DataLoader` (PyTorch's utility that automatically shuffles the dataset each epoch and slices it into mini-batches—giving dozens of gradient updates per epoch plus healthier stochastic gradient noise instead of just $1$ full-batch step), no learning rate schedule, no regularization (Dropout / $L_2$ weight decay), and no imbalance-aware loss leaves substantial performance on the table.

Bridging foundational theory with production-grade deep learning engineering means acting directly on these diagnostics: adopting mini-batch training via PyTorch `DataLoader`, tuning learning rates and epoch counts per optimizer (e.g., giving SGD momentum and a higher $\eta$), addressing class imbalance via `pos_weight` in `BCEWithLogitsLoss` (a scalar multiplier that penalizes missed positive churners more heavily than false alarms), **Focal Loss** (Section 1.2), or **decision-threshold tuning** (lowering the classification cutoff below $0.5$ to catch more at-risk customers), adding regularization with validation-set early stopping, and always monitoring class-level precision, recall, $F_1$, and confusion matrices alongside overall accuracy.

Step back for a moment and notice *why* our fully connected `ChurnNetwork` worked so cleanly on this telecom dataset: each customer was described by a compact, flat vector of $30$ tabular features whose column order carries no physical geometry, keeping the entire network down to just $1,537$ parameters. Now ask what happens when we leave flat spreadsheets behind and feed raw $2$-D visual data—say, a $224 \times 224$ RGB color image ($224 \times 224 \times 3 = 150,528$ pixel values)—into a fully connected layer. Flattening that $2$-D pixel grid into one long $150,528$-element vector immediately destroys the spatial layout telling the network which pixels sit beside one another, and wiring it into even a modest $1,000$-neuron hidden layer would explode to over $150$ million parameters in a *single* layer! Preserving $2$-D spatial structure while keeping parameter counts tractable is the exact architectural breakthrough we turn to next in **Week 2: Convolutional Neural Networks (CNNs)**.

---

# Skeleton Index

## 1.1 Foundations of Deep Learning

### Deep Learning vs. Traditional Machine Learning

**The Traditional Machine Learning Paradigm**
- Define what a feature is in traditional machine learning.
- Explain how traditional machine learning relies on domain expertise and structured tabular data.
- Identify and explain the four primary limitations of traditional machine learning pipelines.

**The Rise of Deep Learning**
- Explain the roles of the input layer, hidden layers (and why they are called "hidden"), and output layer in eliminating manual feature engineering.
- Explain the concept of continuous scaling in deep learning and contrast it with traditional ML scaling behavior.
- Compare traditional machine learning and deep learning across data type, feature engineering, dataset size, computational cost, interpretability, and scaling behavior.

### Neural Networks as Universal Mathematical Functions

**Parameterized Functions, Neurons, and Tensors**
- Explain why a neural network can be understood as a parameterized mathematical function $f_{\theta}$, identifying the structural components that provide its expressive power.
- Explain the roles of weights and biases inside an artificial neuron, distinguish a layer's learnable bias from statistical or dataset bias, and define what a tensor is across dimensions.

**Universal Approximation, Depth vs. Width, and Hierarchical Feature Reuse**
- State the Universal Approximation Principle.
- Contrast network depth versus width and explain how deep architectures leverage hierarchical feature reuse.
- Discuss how architectural depth versus width relates to different data modalities such as images and text (including sequence architectures like RNNs and Transformers).

**Representation Learning and the Feature Hierarchy**
- Define representation learning and contrast a default representation with a semantic representation.
- Trace the bottom-up hierarchy of learned features across early, intermediate, and deepest layers using a computer vision example.

**Real-World Applications and the Paradigm Shift**
- List major real-world deep learning applications across computer vision, NLP, audio/speech, healthcare, reinforcement learning, and scientific research.
- Explain the overarching software paradigm shift introduced by deep learning.

### The Neural Network Training Pipeline

**The Four-Step Training Loop and Backpropagation**
- Describe the initial state of a neural network before training begins.
- State and explain the four sequential steps of the neural network training feedback loop and its stopping criterion (convergence).
- Distinguish between a scalar derivative, a partial derivative, and a gradient.
- Define backpropagation and analyze what makes it computationally efficient when computing parameter gradients across deep networks.

### Gradient Descent and the Loss Landscape

**Loss Landscape and Parameter Updates**
- Describe the loss landscape analogy for neural network optimization.
- State the gradient descent weight update rule, interpret each symbol, and justify the sign/direction of parameter updates relative to the gradient.

### The Vanishing Gradient Problem and Stability Solutions

**Cause and Mitigation of Vanishing Gradients**
- Explain the mathematical mechanism behind the vanishing gradient problem during backpropagation through deep networks.
- Analyze how saturating activation functions affect gradient propagation across stacked layers.
- Describe and justify the three primary architectural stability solutions used to combat vanishing gradients.

### Activation Functions

**Role and Comparison of Activation Functions**
- Explain why non-linear activation functions are mathematically indispensable in multi-layer neural networks, and distinguish between an activation function and a layer's activations.
- Compare Sigmoid, Tanh, ReLU, and Leaky ReLU / ELU in terms of output range, gradient behavior, strengths, and limitations (including zero-centering, saturation, and dead neurons).

### Overfitting, Generalization, and Regularization Overview

**Generalization, Overfitting Diagnostics, and Core Regularizers**
- Distinguish between training, validation, and test sets; contrast memorization with generalization; and define overfitting.
- List the diagnostic warning signs that indicate a model is overfitting.
- Explain the mechanisms of Dropout, $L_1$/$L_2$ regularization, early stopping, and data augmentation.

## 1.2 Optimisation and Cost Functions

### Parameters vs. Hyperparameters

**Distinction and Analogy**
- Define parameters and hyperparameters, give examples of each, and explain their relationship.

### Training Mechanics: Epochs and Batch Size

**Epochs, Mini-Batches, and Trade-Offs**
- Define epoch and batch size, distinguish among mini-batch, full-batch, iteration/step, and epoch, and describe the inner mini-batch training loop.
- Analyze the statistical and computational trade-offs between selecting a small batch size versus a large batch size.

### Learning Rate Dynamics: The Goldilocks Problem

**Learning Rate Regimes and Stability Tools**
- Define the learning rate and analyze training behavior across low, optimal, and overly high regimes.
- Explain how learning rate decay schedules, early stopping, and data shuffling affect training stability.

### Modern Optimization Algorithms

**Beyond Vanilla SGD**
- Explain why mini-batch gradient descent is called "stochastic" and analyze where vanilla SGD struggles on complex terrain.
- Explain the mechanisms, strengths, and typical use cases of SGD, SGD with Momentum, RMSProp, and Adam.
- Compare how momentum and adaptive per-parameter scaling address different terrain geometries.

### Loss Functions vs. Cost Functions

**Terminological Distinction**
- Distinguish between a loss function and a cost function.

### Regression and Classification Loss Functions

**Regression Losses**
- State the formulation of MSE, translate each symbol, explain the mathematical reasons for squaring errors, and analyze its behavior in the presence of outliers.
- State the formulation of MAE and compare its outlier sensitivity and differentiability properties against MSE.
- Explain how Huber loss bridges the properties of MSE and MAE.

**Classification and Distribution Losses**
- Explain Cross-Entropy loss conceptually and mathematically, including its activation pairings (Sigmoid vs. Softmax) for binary and multi-class classification and its behavior under confident errors.
- Explain the mechanism of Focal Loss for severely imbalanced datasets and give a real-world example of an imbalanced task.
- State the purpose and primary applications of KL Divergence (including VAEs and knowledge distillation).

**Loss Selection Framework**
- Outline the four-step engineering sequence for selecting and validating a loss function.

### Navigating High-Dimensional Loss Landscapes

**Geometric Obstacles and Curvature**
- Define global minima, local minima, flat plateaus, and saddle points, and identify which obstacle dominates high-dimensional deep learning landscapes and why.
- Explain how data noise impacts loss landscapes, gradients, and weight updates.
- Explain the limitation of first-order gradients, define the role of the Hessian matrix and local curvature, and explain how adaptive optimizers with momentum navigate complex terrain without computing the exact Hessian.

### Regularization as Loss Landscape Modification

**Geometric Effects of Regularizers and Normalization**
- Contrast how $L_2$ (Ridge) and $L_1$ (Lasso) regularization modify the loss landscape and resulting weight distributions, and explain the relationship between $L_2$ regularization and weight decay.
- Analyze how batch normalization interacts with learning rate selection and convergence stability.

## 1.3 Neural Network Architecture, Parameter Counting, and Efficiency

### Fully Connected (Linear) Layers

**Mathematical Formulation and Weight Matrix Geometry**
- Define a fully connected (linear) layer mathematically and map each symbol (input vector, weight matrix, bias vector, activation function, output vector).
- Explain how rows and columns of the weight matrix map to inputs and outputs, and verify matrix dimensions.

### Manual Parameter Counting and Memory Footprint

**Counting Rules and Memory Accounting**
- Derive the general formula for counting all learnable parameters in a linear layer from input and output dimensions.
- Explain why counting parameters matters for hardware constraints and model complexity, and identify the additional memory components consumed during training beyond raw weights.
- **Worked Example — Counting Parameters and Verifying Shapes of a Linear Layer:** Consider a fully connected linear layer that projects an input vector of dimension $n$ to an output vector of dimension $m$. Determine the exact dimensions of the weight matrix $\mathbf{W}$, the bias vector $\mathbf{b}$, and the output vector $\mathbf{y}$, and derive the total count of learnable parameters in the layer.

### Matrix Operations in Forward Pass, Backpropagation, and GEMMs

**Forward/Backward Execution and Hardware Mapping**
- Explain how bias broadcasting works across mini-batches in the forward pass and how the weight matrix transpose enables backpropagation.
- Define GEMMs and explain how layer width, batch size (tiling), and contiguous/coalesced memory layouts influence GPU execution efficiency.

### The Efficiency Crisis and Processor Architectures (CPUs vs. GPUs)

**Physical Bottlenecks and Processor Comparison**
- Explain the hardware efficiency crisis in deep learning, focusing on transistor scaling versus the energy and time cost of data movement from HBM to compute cores.
- Compare CPUs and GPUs in terms of core count, core complexity, execution strengths, latency versus throughput optimization, and programming/kernel requirements.

### The Roofline Model and the Memory Wall

**Arithmetic Intensity and Performance Bounds**
- Distinguish between memory capacity and memory bandwidth, and define arithmetic intensity.
- Explain the Roofline Model, contrasting the memory-bound regime ("memory wall") with the compute-bound regime and the role of on-chip registers and caches.
- State the formal runtime bound equation relating total compute, peak compute, total data movement, and peak bandwidth, and explain why advertised peak TFLOPs figures can be misleading.

### Hardware Acceleration and Software Optimization Strategies

**Specialized Hardware and Algorithmic Optimizations**
- Explain the operating mechanisms of NVIDIA Tensor Cores (including mixed-precision arithmetic) and Google TPU systolic arrays, and analyze their impact on compute throughput and memory traffic.
- Explain the mechanisms of quantization, batching, and kernel fusion, and analyze how each alters memory traffic and Roofline regime efficiency.

## 1.4 Experiential Learning: Customer Churn Prediction Using PyTorch

### Problem Framing with the STAR Method

**Structured Problem Formulation and Workflow**
- Trace the end-to-end PyTorch modeling workflow from raw dataset to evaluation.
- Explain the four components of the STAR method and outline the six core engineering questions framed by the telecom customer churn lab.

### Data Inspection and Preprocessing Pipeline

**Data Quality Diagnostics and Tabular Preparation**
- Identify the key data characteristics revealed during initial inspection of a real-world telecom churn dataset (including target distribution and hidden missing values in text-formatted numeric columns).
- Outline and justify each step required to clean, encode, split, scale, and convert raw tabular customer data into PyTorch tensors (including preventing multicollinearity, data leakage, and tensor shape/device mismatches).

### Model Architecture, Parameter Count, and Loss Function

**Network Design and Numerically Stable Binary Loss**
- Explain the roles of `nn.Module`, `nn.Sequential`, `nn.Linear`, and `forward` in defining a three-layer feed-forward network in PyTorch, and calculate its total learnable parameter count from input, hidden, and output dimensions.
- Distinguish between a raw logit and a probability, justify pairing raw logits with `BCEWithLogitsLoss` instead of an explicit Sigmoid layer plus `BCELoss`, and describe how probabilities are recovered during inference.

### Baseline PyTorch Training Loop and Evaluation (Adam)

**Canonical Training Loop and Inference Mechanics**
- Trace the sequential steps inside a PyTorch training loop—explaining the roles of `model.train()`, `optimizer.zero_grad()`, `loss.backward()`, `optimizer.step()`, and `loss.item()`—and justify why gradients must be cleared before every backward pass.
- Distinguish between full-batch updates and mini-batch updates per epoch.
- Explain the purpose of `model.eval()` and `torch.no_grad()` during test-set inference, and define precision, recall, $F_1$-score, and support to justify evaluating them alongside overall accuracy.

### Controlled Optimizer Benchmark: SGD vs. Adam vs. RMSprop

**Controlled Benchmarking, Convergence, and Confusion Matrix Analysis**
- **Worked Example — Controlled Optimizer Benchmark on Customer Churn Prediction:** Using the preprocessed telecom churn dataset ($5,625$ training samples, $1,407$ test samples, $30$ standardized features), the same neural network architecture (`Linear(30, 32) -> ReLU -> Linear(32, 16) -> ReLU -> Linear(16, 1)`), `BCEWithLogitsLoss`, identical initial weights (`torch.manual_seed(42)`), full-batch updates for $50$ epochs, and a fixed learning rate of $\eta = 0.001$, implement a controlled benchmark comparing SGD, Adam, and RMSprop on final training loss, convergence trajectory, test accuracy, and the best model's confusion matrix.
- Explain why resetting the random seed immediately before instantiating each model is essential for a fair optimizer comparison, and discuss how execution environment factors affect reproducibility.
- Analyze the differing convergence behaviors of SGD, Adam, and RMSprop under a small fixed learning rate and limited full-batch steps, and explain how to derive class-level recall, precision, and overall accuracy from a binary confusion matrix ($\text{TN}, \text{FP}, \text{FN}, \text{TP}$).

### Diagnosing Low Recall, Class Imbalance, and Overfitting

**Error Analysis, Engineering Levers, and Limits of Fully Connected Layers**
- Diagnose the three primary causes behind low minority-class churn recall despite high overall accuracy in the baseline neural network.
- Propose concrete modeling, optimization, loss-function (`DataLoader`, `pos_weight`, Focal Loss, decision-threshold tuning, regularization), and evaluation strategies to improve minority-class detection and generalization.
- Analyze why fully connected layers suit compact flat tabular vectors yet break down in spatial structure and parameter count when applied directly to raw $2$-D image grids.
