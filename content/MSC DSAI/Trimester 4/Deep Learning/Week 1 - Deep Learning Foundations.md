# 1.1 Foundations of Deep Learning

## Deep Learning vs. Traditional Machine Learning

Imagine being asked to sit down and write an exhaustive manual rulebook covering every possible variation of a human face—every shift in lighting, every camera angle, every subtle facial expression, and every shadow. Clearly, that task is impossible. Yet for decades, traditional machine learning operated close to that mindset: human domain experts painstakingly engineered the rules and attributes that algorithms were allowed to see. Deep learning fundamentally reversed this paradigm. Rather than hand-crafting rules for a computer to follow, we construct flexible, multi-layered mathematical functions that discover the right rules directly from raw data.

### The Traditional Machine Learning Paradigm

To appreciate why deep learning emerged, it helps to first understand how conventional machine learning works. Think of traditional machine learning like handing a student a rigid, comprehensive rulebook right before an exam. The measurable characteristics or attributes that an algorithm relies on to make decisions—called **features**—must be manually discovered, isolated, and coded by human experts.

> [!abstract] Definition: Feature (Traditional Machine Learning)
> A **feature** is an explicitly measurable characteristic, attribute, or column of data used by a machine learning algorithm to make predictions or decisions.

In a traditional pipeline, the algorithm never discovers on its own what makes a house expensive or what makes a photograph depict a cat. Instead, domain specialists—whether in healthcare, banking, or telecom—must draw on their industry expertise to decide which columns to collect, clean, and verify. Once those human-defined features are fixed, the machine's only remaining job is to tune weights within those rigid boundaries.

This workflow works very well on clean, **structured (tabular) data**—the kind of neatly organized numerical or categorical rows and columns you might open in an Excel spreadsheet. However, it exposes four severe bottlenecks when pushed into complex real-world environments:

1. **Fragility from Over-Specification:** Human-crafted rules are brittle. A deterministic rule that classifies objects accurately under clean laboratory conditions can fail completely when lighting shifts, background noise increases, or real-world messiness interferes.
2. **Inability to Handle Unstructured Data:** Raw sensory data—such as dense pixel matrices from images, high-frequency audio waveforms, video streams, or complex natural language documents—cannot be cleanly crammed into a flat spreadsheet table. Traditional ML models struggle to achieve strong performance on raw unstructured inputs.
3. **Manual Feature Engineering Bottleneck:** Relying on human domain experts to invent and maintain features is expensive, heavily domain-dependent, and painfully slow to scale.
4. **Early Performance Saturation:** Traditional machine learning models tend to hit a performance plateau relatively early. Even as datasets and problem complexity grow, performance flattens out because the underlying fixed feature representation cannot keep absorbing richer patterns.

### The Rise of Deep Learning

Deep learning overcomes these barriers by drawing loose inspiration from biological neurons to build multi-layered hierarchies that learn adaptively. Instead of asking an engineer to specify which edges, textures, or acoustic frequencies matter, you feed raw, unmanipulated data directly into an **input layer**. The data then flows through multiple **hidden layers** that progressively transform it into richer abstractions until the final prediction or output vector emerges from the **output layer**.

Because the architecture itself extracts features directly from raw inputs, deep learning excels on unstructured modalities (images, audio, video, and text). Just as importantly, deep learning supports **continuous scaling**: when an application grows from $10$ users to $2,000$ users—or when a task becomes dramatically more intricate—you can scale up data, model parameters, and network depth so the system keeps improving rather than saturating early. This sustained scalability is precisely what enabled the leap from foundational deep learning research to modern Generative AI and Agentic AI systems.

| Dimension | Traditional Machine Learning | Deep Learning |
| :--- | :--- | :--- |
| **Best-Suited Data** | Structured, tabular data (clean rows and columns) | Unstructured data (images, audio, video, raw text) |
| **Feature Engineering** | Intensive manual crafting requiring domain expertise | Fully automated via hierarchical representation learning |
| **Data Requirements** | Performs well on limited or small datasets | Requires massive volumes of training data |
| **Compute & Training Cost** | Faster, cheaper, lower computational overhead | Expensive training requiring high compute (e.g., GPUs) |
| **Interpretability** | Highly transparent and interpretable | Operates largely as a "black box" with lower interpretability |
| **Scaling Behavior** | Prone to early performance saturation | Supports continuous scaling as data and parameters grow |

## Neural Networks as Universal Mathematical Functions

Strip away all the marketing hype surrounding artificial intelligence, and what actually is a neural network? At its core, a neural network is simply a giant, highly flexible mathematical function:

$$
\text{Input} \longrightarrow f_{\theta}(\text{Input}) \longrightarrow \text{Output}
$$

An input goes in, the network applies its parameterized mathematical function, and an output comes out. All of the expressive power of this function comes from three structural ingredients: **layers**, **parameters** (weights and biases), and **depth**, working alongside non-linear **activation functions**. You can picture the weights and biases as millions of tunable knobs and levers that warp and reshape incoming data tensors until useful structure emerges from raw pixels or plain text.

### Universal Approximation, Depth vs. Width, and Hierarchical Feature Reuse

Why can a stack of simple mathematical operations model almost anything in the physical world? The theoretical foundation rests on **universal approximation**.

> [!theorem] Universal Approximation Principle
> A neural network containing even a single hidden layer equipped with non-linear activation functions and sufficient **width** (number of hidden units) can approximate virtually any complex continuous non-linear input–output relationship.

In plain terms, each unit inside a hidden layer applies a mathematical transformation, and combining enough of these units gives the network enough flexibility to fit arbitrarily intricate relationships.

That raises a natural design question: if a single sufficiently *wide* hidden layer is already a universal approximator, why do we build *deep* networks with many layers stacked one on top of another?

- **Depth vs. Width:** **Depth** refers to stacking multiple hidden layers sequentially, whereas **width** refers to placing more units side by side within a layer. While a shallow, wide architecture can theoretically approximate complex functions, deep networks compose patterns far more efficiently. For intricate problems, increasing depth often allows the network to learn complex relationships faster and more cleanly than a flat, wide layer alone.
- **Hierarchical Feature Reuse:** Deep architectures gain tremendous efficiency through **hierarchical feature reuse**. Lower (earlier) layers focus on simpler, low-complexity patterns, while deeper layers take those intermediate outputs and recombine them into high-complexity concepts. Deeper layers never have to recompute low-level patterns from scratch—they build directly atop what the lower layers already extracted.

> [!note] Architectural Intuition Across Modalities
> In practice, choosing how to distribute capacity across layers depends on the structure of the input. In image classification (e.g., sorting $100$ image categories), passing an image across progressive stages allows distinct feature groups to capture different parts and patterns of the visual scene. For textual applications such as social media sentiment analysis—handled by sequence architectures like Recurrent Neural Networks (RNNs) and Transformers—stacking deep layers one atop another boosts the contextual understanding capacity of each processing stage.

### Representation Learning and the Feature Hierarchy

The real magic of deep learning is not merely sorting items into buckets—it is **representation learning**.

> [!abstract] Definition: Representation Learning
> **Representation learning** is the process by which a deep neural network automatically transforms raw input data from a tangled, unorganized **default representation** into a structured **semantic representation** where similar examples cluster together and clean decision boundaries can easily separate distinct categories.

In the raw default representation, data points from different classes sit jumbled together so tightly that no simple geometric boundary can divide them. Layer by layer, the network bends and stretches the coordinate space into a semantic representation where categories cleanly separate—without any human ever telling the model what each category looks like.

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

## The Neural Network Training Pipeline

When a neural network is first created, it starts life completely blind. Its weights and biases are initialized randomly (or to arbitrary default values), meaning its earliest predictions are pure guesses. How does a collection of random numbers evolve into a system capable of rivaling or outperforming human experts?

The answer lies in a disciplined, iterative **four-step feedback loop**. Just like a student who takes a practice test, checks their mistakes, figures out why they made them, and adjusts their understanding before trying again, a neural network improves continuously through four repeating stages:

1. **Forward Pass:** Input data enters the input layer and travels forward through successive hidden layers of mathematical transformations until the output layer produces a prediction.
2. **Error Calculation:** The prediction is compared against the true ground-truth target using a **loss function**, yielding a precise numerical measure of how wrong the current guess was.
3. **Backpropagation:** Using the calculated error, the network traces responsibility backward from the output layer to the input layer, computing exactly how much every individual weight and bias contributed to the mistake.
4. **Weight Update:** An **optimizer** adjusts the weights and biases based on those computed contributions so that the next forward pass yields a smaller error.

This four-step cycle repeats over and over until the error decreases and flattens out across consecutive steps—a sign that the network has converged and training can stop.

### How Backpropagation Works

Once the error is measured, **backpropagation** takes over to assign credit (or blame) to every parameter in the network.

> [!abstract] Definition: Backpropagation
> **Backpropagation** is the algorithm that applies the **chain rule** of calculus in reverse—from the output layer back to the input layer—to compute the gradient of the loss function $\mathcal{L}$ with respect to every weight $w$ and bias $b$ in the network.

At each layer along the reverse journey, backpropagation computes local partial derivatives and chains them together to determine $\frac{\partial \mathcal{L}}{\partial w}$ for every weight. What makes backpropagation remarkably efficient is that it **reuses the exact same network architecture and intermediate computations** performed during the forward pass in reverse. Rather than perturbing each of millions of weights one by one and re-running the network to see what changes, backpropagation computes all parameter gradients in a single structured backward sweep.

## Gradient Descent and the Loss Landscape

Once backpropagation tells us the gradient for every weight, how do we actually update the parameters? We use an optimization method called **gradient descent**.

Picture the network's total error as a vast, high-dimensional geographic terrain known as a **loss landscape**. Regions of high error form steep, dangerous peaks, while regions of low error form deep, optimal valleys. Training a neural network is literally a search for the lowest valley on this landscape.

In calculus, the gradient $\frac{\partial \mathcal{L}}{\partial w}$ points in the direction of **steepest ascent**—moving *along* the gradient increases the loss. Therefore, to descend into a valley, we step in the **exact opposite direction** of the gradient:

$$
w_{\text{new}} = w_{\text{old}} - \eta \frac{\partial \mathcal{L}}{\partial w}
$$

Here, $w_{\text{old}}$ is the current weight (e.g., $w_1$), $w_{\text{new}}$ is the updated weight (e.g., $w_2$), $\frac{\partial \mathcal{L}}{\partial w}$ is the gradient of the loss with respect to that weight, and $\eta$ is the **learning rate** controlling the step size. By taking repeated incremental steps downhill, the model steadily lowers its cost until it settles into a minimum.

## The Vanishing Gradient Problem and Stability Solutions

While backpropagation and gradient descent sound clean on paper, stacking dozens—or hundreds—of hidden layers exposes a severe mathematical obstacle known as the **vanishing gradient problem**.

> [!warning] The Vanishing Gradient Problem
> As the error signal propagates backward through many deep layers, the chain rule continuously multiplies local derivatives together. If these local derivatives are even slightly smaller than $1$, repeated multiplication causes the overall gradient to shrink exponentially. By the time the signal reaches the earliest layers, the gradient decays close to $0$, leaving the initial weights unable to update and completely stalling training.

This problem becomes drastically worse when networks rely on classical saturating activation functions such as the **sigmoid** function. At its outer extremes (approaching $0$ and $1$), the sigmoid curve flattens out completely. In these **saturated zones**, the slope (derivative) becomes nearly $0$. Passing a backward gradient through multiple stacked sigmoid layers multiplies tiny numbers by tiny numbers, causing the learning signal to vanish almost immediately.

Modern deep learning resolves gradient instability using three complementary architectural breakthroughs:

1. **Rectified Linear Unit (ReLU):** Replacing sigmoid with ReLU preserves a constant derivative of $1$ for all positive inputs, eliminating positive-side saturation and allowing gradients to flow smoothly through deep stacks.
2. **Batch Normalization:** Normalizes layer activations across each mini-batch, stabilizing internal distributions and smoothing the optimization landscape.
3. **Skip (Residual) Connections:** Introduce shortcut pathways that bypass one or more deep layers, letting gradients flow directly across deep blocks without being repeatedly attenuated by long derivative chains.

## Activation Functions

Why do neural networks need activation functions at all? Simply put, **activation functions give neural networks their non-linear expressive power**. Without a non-linear activation between layers, composing any number of linear matrix multiplications collapses mathematically into a single flat linear equation—no matter how deep the network is, it could never represent non-linear boundaries.

Different activation functions shape both the representational behavior and gradient flow of a network:

| Activation Function | Output Range | Key Strengths | Primary Limitations |
| :--- | :--- | :--- | :--- |
| **Sigmoid** | $(0, 1)$ | Smooth probabilistic interpretation (useful for binary outputs) | Severe saturation at extremes causes vanishing gradients in deep layers |
| **Tanh** ($\tanh$) | $(-1, 1)$ | Zero-centered outputs help balance optimization compared to sigmoid | Still saturates at outer extremes, leading to vanishing gradients |
| **ReLU** | $[0, \infty)$ | Fast, simple, constant derivative of $1$ for positive inputs; industry workhorse | Can suffer from **dead neurons** when inputs remain negative (zero gradient) |
| **Leaky ReLU & ELU** | $(-\infty, \infty)$ (small negative slope / smooth negative tail) | Preserves a small non-zero gradient for negative inputs, preventing dead neurons | Slightly more design choice/computation than plain ReLU |

In practice, ReLU serves as the standard workhorse for hidden layers because it breaks the flatness of saturating activations and computes cheaply. Whenever **dead neurons** (units stuck outputting $0$ with zero gradient) become a concern, switching to **Leaky ReLU** or **ELU** keeps a small gradient alive even in the negative region.

## Overfitting, Generalization, and Regularization Overview

Achieving a near-zero error on the training set is *not* the real goal of deep learning. The true objective is **generalization**—ensuring that the trained model performs reliably on completely unseen real-world data.

> [!abstract] Definition: Overfitting
> **Overfitting** occurs when a model memorizes specific patterns and noise in the training dataset rather than learning generalizable underlying structure, resulting in overconfident, high performance on training data paired with poor performance on unseen validation or test data.

You can diagnose overfitting immediately from three classic warning signs:

- Training accuracy remains very high while validation accuracy drops.
- The training loss curve continues to decrease while the validation loss curve diverges upward.
- The model fails to perform reliably on unseen real-world or test inputs.

To keep models honest and force them to generalize, engineers deploy four core **regularization** strategies (whose optimization geometry we unpack further in Section 1.2):

1. **Dropout:** Randomly deactivates a set fraction of neurons (typically $20\%$–$50\%$) during each training pass. Because the network cannot rely on any single neuron always being active, it is forced to build redundant, robust internal pathways.
2. **$L_1$ and $L_2$ Regularization:** Add explicit mathematical penalty terms to the loss function based on weight magnitudes, encouraging smaller, simpler, better-distributed weights.
3. **Early Stopping:** Monitors validation error after every epoch and immediately halts training the moment validation performance stops improving.
4. **Data Augmentation:** Artificially expands training diversity by applying label-preserving transformations—such as flips, crops, and added noise—so the model learns invariance without collecting brand-new data.

---

# 1.2 Optimisation and Cost Functions

## Parameters vs. Hyperparameters

Before tuning a deep learning pipeline, you need a crystal-clear boundary between what the model learns on its own and what you, as the engineer, must configure in advance.

> [!abstract] Definition: Parameters vs. Hyperparameters
> - **Parameters** (specifically **weights** and **biases**) are the internal numerical values learned and updated automatically by the model during training.
> - **Hyperparameters** (such as learning rate, batch size, number of epochs, dropout rate, and network architecture) are external configuration settings chosen by the engineer *before* training begins to guide how the model learns.

A helpful analogy is a student completing an academic semester. The **parameters** are the actual knowledge the student absorbs over the term through practice and feedback. The **hyperparameters** are the external study conditions set up beforehand—which textbooks to use, the curriculum design, and the study schedule. Good hyperparameters do not hand the model the final answers, but they strongly determine whether the model can efficiently discover the best internal parameters.

## Training Mechanics: Epochs and Batch Size

Two fundamental hyperparameters control the rhythm and memory footprint of every training run: **epochs** and **batch size**.

> [!abstract] Definition: Epoch and Batch Size
> - An **epoch** is one complete pass of the entire training dataset through the neural network.
> - The **batch size** is the number of training examples grouped together and processed before performing a single gradient calculation and weight update.

Think of an epoch as completing one full revision of an entire study guide. In real-world deep learning, however, datasets are far too massive to load into memory and process all at once. Instead, we slice the dataset into manageable mini-batches and repeat a tight inner loop: *load a batch $\to$ compute gradients $\to$ update weights $\to$ repeat until the epoch completes*.

Choosing the batch size involves an important engineering trade-off:

- **Small Batch Sizes:** Yield fast, highly frequent weight updates with lower memory consumption, but each batch is a noisy snapshot of the dataset—leading to volatile, noisier updates.
- **Large Batch Sizes:** Produce smoother, lower-variance, highly stable gradient estimates, but at the cost of higher memory overhead and fewer, more delayed weight updates per epoch.

## Learning Rate Dynamics: The Goldilocks Problem

Among all hyperparameters, the **learning rate** ($\eta$) is arguably the single most critical lever you will tune. It governs the exact step size the optimizer takes downhill along the loss landscape—setting the speed at which learning occurs. Choosing it is often called the **Goldilocks problem** of AI because neither extreme works:

- **Too Low:** The model takes microscopic steps, leading to agonizingly slow training that wastes time and leaves the optimizer prone to getting trapped in suboptimal local dips.
- **High / Much Too High:** Steps are far too aggressive. The optimizer violently overshoots the target valley, causing zigzagging oscillations, upward bouncing in loss, or complete destabilization and divergence.
- **Just Right ("Sweet Spot"):** The optimizer descends smoothly and efficiently directly toward the lowest achievable loss.

### Engineering Stability Throughout Training

Even with a sensible initial learning rate, real training runs require active engineering safeguards to remain stable and efficient:

1. **Learning Rate Decay (Schedules):** Rather than holding the learning rate fixed, we allow large, fast strides early in training and systematically shrink the step size as the model nears a valley for fine precision—for example, via **step decay** or $1/t$ **decay**.
2. **Early Stopping:** Continuously monitors validation error at every epoch and halts training as soon as validation performance plateaus, preventing both overfitting and wasted compute.
3. **Data Shuffling:** Randomizes the order of training samples at the start of every epoch so the network cannot memorize the sequence in which examples appear.

## Modern Optimization Algorithms

Standard **Stochastic Gradient Descent (SGD)** updates weights using only the current mini-batch gradient. While it forms the theoretical backbone of neural network optimization, raw SGD can crawl slowly across flat plateaus or oscillate wildly back and forth inside narrow, steep ravines. Modern deep learning therefore relies on smarter optimizers that track gradient history:

- **SGD with Momentum:** Introduces a **velocity** term that accumulates a running history of past gradients—much like a heavy ball rolling downhill. Consistent downhill directions build speed, pushing the optimizer smoothly through flat plateaus while dampening wasteful side-to-side oscillations in steep ravines.
- **RMSProp:** Adapts the learning rate individually for every single parameter by dividing its update by a running average of recent squared gradients. This tames steep directions to prevent violent overcorrection, making RMSProp especially strong for **non-stationary problems** such as recurrent neural networks.
- **Adam (Adaptive Moment Estimation):** Combines the strengths of both momentum (tracking gradient velocity) and RMSProp (per-parameter adaptive scaling from squared gradients). By adapting every parameter's effective step size to local terrain geometry, Adam converges rapidly and reliably, making it the standard default optimizer for most modern deep learning workloads.

| Optimizer | Core Mechanism | Key Advantage | Typical Use Case |
| :--- | :--- | :--- | :--- |
| **SGD** | Steps directly opposite current mini-batch gradient | Simple, foundational baseline | Simple landscapes or carefully tuned schedules |
| **SGD + Momentum** | Accumulates gradient velocity across past steps | Accelerates consistent progress; dampens ravine oscillations; clears plateaus | Steep valleys and noisy gradient landscapes |
| **RMSProp** | Scales each parameter's LR by running average of squared gradients | Prevents overcorrection along steep axes | Non-stationary tasks (e.g., RNNs) |
| **Adam** | Combines momentum with RMSProp-style per-parameter adaptation | Fast, stable convergence with minimal manual tuning | Default go-to optimizer for most deep learning workloads |

## Loss Functions vs. Cost Functions

How does a neural network know when it made a mistake—and how severe that mistake was? It relies on a mathematical compass. Before comparing specific formulas, it is worth clearing up a subtle distinction that frequently trips up newcomers:

> [!abstract] Definition: Loss Function vs. Cost Function
> - A **loss function** quantifies the prediction error for a **single individual data point**, providing localized feedback on one prediction.
> - A **cost function** aggregates (typically averages) those individual losses across the **entire training dataset** (or batch). The cost function is the grand global objective that the optimizer seeks to minimize.

Choosing the wrong cost function is like using a map of New York to navigate London: even a powerful optimizer will steer your model toward the wrong destination.

## Regression and Classification Loss Functions

The right loss function encodes both your task type and your assumptions about noise, outliers, and class balance.

### Regression Loss Functions

1. **Mean Squared Error (MSE):** The industry standard for continuous regression tasks (such as house price estimation, weather forecasting, and function fitting). Given $N$ samples with ground-truth targets $y_i$ and model predictions $\hat{y}_i$:
   $$
   \text{MSE} = \frac{1}{N} \sum_{i=1}^{N} (y_i - \hat{y}_i)^2
   $$
   Why do we square the error? Squaring accomplishes two critical mathematical goals simultaneously: it guarantees every error term is **non-negative**, and it **penalizes large deviations far more severely** than small errors. That makes MSE ideal for precision-critical regression, though its heavy quadratic penalty also means extreme outliers can strongly pull the model.

2. **Mean Absolute Error (MAE):** Applies a **linear** penalty to deviations:
   $$
   \text{MAE} = \frac{1}{N} \sum_{i=1}^{N} \lvert y_i - \hat{y}_i \rvert
   $$
   Because errors are not squared, MAE is highly **robust against extreme outliers and noisy targets**. Its main mathematical drawback is that the absolute value function is **non-differentiable at $0$**.

3. **Huber Loss:** Combines the best traits of both MSE and MAE. It acts **quadratically** (like MSE) for small errors—ensuring smooth differentiability near $0$—and switches to **linear** behavior (like MAE) for large deviations so extreme outliers do not destabilize training.

### Classification and Distribution Loss Functions

4. **Cross-Entropy Loss:** The standard loss for categorical classification (such as image sorting or binary outcome prediction). Conceptually, cross-entropy measures the divergence—or **unexpected surprise**—between the model's predicted probability distribution and the true target distribution.
   - For multi-class classification, cross-entropy is paired with the **Softmax** function, which transforms raw output scores into a normalized probability distribution summing to $1$.
   - For binary classification (e.g., predicting $0$ vs. $1$), it is paired with the **Sigmoid** function as **Binary Cross-Entropy (BCE)**.
   - For a single sample where the model assigns probability $p_{\text{true}}$ to the true class, the loss is simply:
     $$
     \mathcal{L}_{\text{CE}} = -\log(p_{\text{true}})
     $$
   Notice what happens as $p_{\text{true}} \to 0$: the negative logarithm shoots steeply upward toward $+\infty$. If the model is *confidently wrong*, cross-entropy punishes it harshly.

5. **Focal Loss:** Designed specifically for **severely imbalanced classification datasets**—for example, detecting rare medical anomalies or predicting diabetes versus non-diabetes in a population where healthy patients vastly outnumber diabetic patients. Under standard cross-entropy, abundant easy examples can overwhelm training. Focal loss **dynamically down-weights easy-to-classify examples** (assigning lower weight to confident easy cases and higher focus to hard cases), forcing the model to concentrate on difficult, minority-class samples.

6. **Kullback–Leibler (KL) Divergence:** Measures the divergence between entire continuous probability distributions rather than discrete class labels alone. It forms a mathematical cornerstone of generative models such as **Variational Autoencoders (VAEs)** and plays a central role in **knowledge distillation**.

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

## Navigating High-Dimensional Loss Landscapes

When gradient descent optimizes millions of weights simultaneously, it traverses a complex high-dimensional loss landscape filled with distinct geometric hazards:

- **Global Minima:** The true mathematical optimum—the deepest valley with the lowest overall cost.
- **Local Minima:** Suboptimal pockets that can trap simple optimizers lacking momentum.
- **Flat Plateaus:** Nearly level regions where gradients approach $0$, causing training to stagnate.
- **Saddle Points:** Regions where the surface curves *upward* along some directions and *downward* along others. Deep learning research has shown that in high-dimensional parameter spaces, **saddle points—not local minima—are the primary optimization obstacle**.
- **Data Noise:** Small inconsistencies in raw training data distort the loss surface itself; because weight updates depend directly on loss derivatives, noisy loss surfaces can perturb gradients and degrade final predictions.

### Beyond First-Order Gradients: Curvature and the Hessian

A standard first-order gradient tells you which way is downhill, but it tells you nothing about the **curvature** of the surrounding terrain—whether you are standing inside a broad, gently sloping bowl, balancing on a narrow ridge, or stuck near a saddle point.

Mathematically, local curvature—whether the surface bends positively, negatively, or sits flat ($0$ curvature) along each direction—is captured by second-order curvature properties of the **Hessian matrix**. While computing the exact Hessian for massive networks is expensive, modern adaptive optimizers like **Adam** exploit curvature-analogous statistics (via running squared gradients) alongside **momentum**. This combination allows the optimizer to glide safely across flat plateaus, dampen destructive side-to-side oscillations inside steep ravines, and escape high-dimensional saddle points.

## Regularization as Loss Landscape Modification

A deceptively low training cost can hide severe overfitting. Rather than hoping an optimizer magically avoids memorizing noise, **regularization directly reshapes the loss landscape** to favor simpler, more generalizable solutions:

- **$L_2$ Regularization (Ridge):** Adds the sum of **squared weights** as a penalty term to the cost function. Geometrically, this smooths out the loss landscape and keeps weight values small and evenly distributed across features, preventing the network from over-relying on any single feature.
- **$L_1$ Regularization (Lasso):** Adds the sum of **absolute weights** as a penalty term. Geometrically, this introduces sharp corners into the loss landscape that actively drive less important feature weights all the way to exact $0$, creating compact, **sparse** models.

In practice, engineers combine $L_1$/$L_2$ penalties with **Dropout** (typically $20\%$–$50\%$ neuron deactivation during training), **Data Augmentation** (flips, crops, noise), and **Batch Normalization**. Beyond stabilizing internal layer distributions and smoothing the optimization landscape, batch normalization also lets engineers safely use **significantly higher learning rates**, accelerating convergence without destabilizing training.

---

# 1.3 Neural Network Architecture, Parameter Counting, and Efficiency

## Fully Connected (Linear) Layers

Whether you are building a basic tabular classifier, a computer vision model, or a frontier Transformer, one fundamental building block appears everywhere: the **fully connected (linear) layer**.

In a fully connected layer, every incoming input neuron connects directly to every outgoing output neuron. Its structural job is to project or compress an incoming input vector into a new representation. Just as a basic straight line in elementary algebra follows $y = mx + c$, a linear layer generalizes that affine transformation into higher dimensions using matrix multiplication, followed by a non-linear activation function $f$:

> [!abstract] Definition: Fully Connected (Linear) Layer
> Given an input column vector $\mathbf{x} \in \mathbb{R}^{n \times 1}$, a fully connected layer with $m$ output neurons applies a weight matrix $\mathbf{W} \in \mathbb{R}^{m \times n}$, adds a bias vector $\mathbf{b} \in \mathbb{R}^{m \times 1}$, and passes the result through an activation function $f$:
> $$
> \mathbf{y} = f(\mathbf{W}\mathbf{x} + \mathbf{b})
> $$

### Weight Matrix Geometry

The capacity and architecture of a linear layer are completely determined by the shape of its weight matrix $\mathbf{W}$:

- **Columns** correspond to the $n$ incoming input signals.
- **Rows** correspond to the $m$ outgoing output neurons—meaning each individual row of $\mathbf{W}$ contains the complete set of $n$ connection weights feeding into one specific output neuron.
- **Bias Vector:** Each of the $m$ output neurons receives one independent scalar shift from $\mathbf{b} \in \mathbb{R}^{m \times 1}$.

Checking dimensions confirms the matrix geometry cleanly: multiplying an $(m \times n)$ weight matrix by an $(n \times 1)$ input column vector yields an $(m \times 1)$ vector, and adding the $(m \times 1)$ bias vector produces the final $(m \times 1)$ output vector $\mathbf{y}$.

## Manual Parameter Counting and Memory Footprint

Behind a single concise line of code defining a linear layer lies a vast grid of learnable numbers. If you fail to track parameter counts, model sizes can balloon silently—exhausting GPU memory and crashing training runs. Equally important, parameter count reflects **model complexity**: building a massive, parameter-heavy model for a simple problem wastes memory and invites overfitting.

Every learnable value in a linear layer is either a weight or a bias. You can count the exact total in three reliable steps:

1. **Identify Dimensions:** Determine the number of incoming inputs $n$ and outgoing outputs $m$.
2. **Count Weights:** Multiply inputs by outputs to obtain $m \times n$ weight parameters.
3. **Count Biases and Sum:** Add $m$ bias parameters (one per output neuron) to arrive at the master formula:

$$
\text{Total Parameters} = m \cdot n + m = m(n + 1)
$$

> [!example] Example: Counting Parameters and Verifying Shapes of a Linear Layer
> Consider a fully connected linear layer that projects an input vector of dimension $n$ to an output vector of dimension $m$. Determine the exact dimensions of the weight matrix $\mathbf{W}$, the bias vector $\mathbf{b}$, and the output vector $\mathbf{y}$, and derive the total count of learnable parameters in the layer.

**Solution:**
Let the input column vector be $\mathbf{x} \in \mathbb{R}^{n \times 1}$. Because each of the $m$ output neurons connects to all $n$ input signals, each output neuron requires $n$ weights, forming one row of $\mathbf{W}$. Stacking all $m$ rows gives a weight matrix of shape $\mathbf{W} \in \mathbb{R}^{m \times n}$.

Next, each of the $m$ output neurons requires one independent bias shift, giving a bias vector $\mathbf{b} \in \mathbb{R}^{m \times 1}$. Computing the affine transformation:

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
> While learnable parameter count is the starting point, actual GPU memory consumption during training must also budget for **activation memory** (intermediate outputs stored during the forward pass for backpropagation) and **optimizer states** (such as running momentum and squared-gradient buffers maintained by optimizers like Adam).

## Matrix Operations in Forward Pass, Backpropagation, and GEMMs

During the **forward pass**, the linear layer executes as a single unified matrix multiplication $\mathbf{W}\mathbf{x} + \mathbf{b}$, with modern deep learning frameworks automatically **broadcasting** the bias vector $\mathbf{b}$ across every sample in a mini-batch concurrently. When training switches to **backpropagation**, gradients flow backward through the exact same geometric structure by utilizing the **transpose** of the weight matrix, $\mathbf{W}^T$, cleanly redistributing error responsibility in reverse without recomputing layer geometry.

### Hardware Intuition: Why GEMMs Matter

Why do linear layers run so well on modern deep learning hardware? In computer architecture, dense matrix multiplications are executed as **General Matrix Multiplications (GEMMs)**—the single most intensely optimized primitive on modern GPUs. This creates direct links between architectural design and runtime speed:

- **Wider Layers:** Increase parallel processing efficiency and maximize hardware memory throughput.
- **Batch Size:** Directly shapes how matrices are tiled across GPU execution cores.
- **Contiguous Memory Layouts:** Ensure rapid, coalesced memory reads during intensive training loops.

## The Efficiency Crisis and Processor Architectures (CPUs vs. GPUs)

Modern AI is colliding head-first with a silent physical crisis. Traditional silicon transistor scaling has slowed dramatically and can no longer keep pace with exponential growth in model sizes. Even more critically, **data movement—not arithmetic—dominates energy and time**. Physically shuttling tensors from external High Bandwidth Memory (HBM) across a chip to the compute cores consumes orders of magnitude more energy than performing the actual multiplications and additions.

To appreciate the scale of this physical constraint, consider a single modern autonomous vehicle test prototype: it generates roughly $6\text{ GB}$ of raw sensor data every $30\text{ s}$, producing so much thermal energy that it requires dedicated liquid cooling systems simply to stay operational. The future of deep learning therefore depends not merely on building *bigger* models, but on building *efficient* models.

### CPUs vs. GPUs

Handling massive tensor workloads requires matching the workload to the right processor architecture:

| Characteristic | Central Processing Unit (CPU) | Graphics Processing Unit (GPU) |
| :--- | :--- | :--- |
| **Core Architecture** | A few highly complex cores | Thousands of simpler, specialized cores |
| **Execution Strengths** | Intricate sequential logic, branching decisions, complex control flow | Massive data parallelism (millions of simultaneous matrix operations) |
| **Optimization Target** | **Low latency** on sequential / interactive tasks | **High throughput** on parallel matrix workloads |
| **Programming Note** | Runs traditional sequential code natively | Requires specialized software/kernels to convert operations for parallel execution |

Because deep learning is dominated by millions of independent matrix operations, GPUs—with thousands of parallel cores working simultaneously—outclass sequential CPUs by orders of magnitude.

## The Roofline Model and the Memory Wall

When a neural network runs slower than expected on expensive hardware, how do you diagnose what is actually holding it back? Engineers rely on a diagnostic framework called the **Roofline Model**, which plots achieved operational performance against **arithmetic intensity**.

> [!abstract] Definition: Arithmetic Intensity
> **Arithmetic intensity** is the ratio of mathematical operations performed (FLOPs) to the bytes of data transferred from memory:
> $$
> \text{Arithmetic Intensity} = \frac{\text{Total Mathematical Operations}}{\text{Total Bytes Transferred}}
> $$

On the Roofline plot, every workload falls into one of two distinct regimes:

1. **Memory-Bound Regime (Diagonal Slope — "The Memory Wall"):** Workloads with low arithmetic intensity sit on the steep diagonal slope and are **bandwidth-limited**. The processor spends most of its time starved, waiting for data to arrive from memory. In this regime, buying a chip with more raw peak FLOPs delivers *zero* speedup unless the kernel can reuse data more effectively in on-chip registers or caches.
2. **Compute-Bound Regime (Flat Horizontal Ceiling):** Workloads with high arithmetic intensity reach the flat horizontal roofline ceiling, fully saturating the processor's arithmetic units. This is where true hardware efficiency lives.

Formally, the execution runtime of any kernel is bounded by the larger of its compute time and its memory-transfer time:

$$
\text{Runtime} = \max\left(\frac{\text{Total Compute}}{\text{Peak Compute}},\; \frac{\text{Total Data Movement}}{\text{Peak Bandwidth}}\right)
$$

> [!warning] Peak TFLOPs Can Be Deceptive
> Advertised peak TFLOPs numbers only describe the flat ceiling of the Roofline chart. If an operation cannot reuse data locally in caches or registers, its runtime is locked to $\frac{\text{Total Data Movement}}{\text{Peak Bandwidth}}$, and no amount of raw FLOPs will accelerate it.

## Hardware Acceleration and Software Optimization Strategies

Breaking past the memory wall requires **symbiotic co-design**—advancing both specialized AI hardware and memory-aware software algorithms together.

### Domain-Specific Hardware Accelerators

- **NVIDIA Tensor Cores:** Specialized hardware units engineered to execute matrix–matrix multiplications within a single clock cycle. Architectures like the **NVIDIA A100** deliver hundreds of TFLOPs of throughput by leveraging optimized **mixed-precision** arithmetic.
- **Google TPUs and Systolic Arrays:** Tensor Processing Units (TPUs) arrange processing elements in a physical two-dimensional grid called a **systolic array**, where data flows continuously from core to core in a pipelined wave. Passing intermediate values directly between neighboring units dramatically reduces expensive round-trips to external memory.

### Software-Level Optimization Strategies

At the software level, engineers accelerate execution and shrink memory bottlenecks using three primary techniques (alongside memory-aware architectural blocks such as efficient attention management):

1. **Quantization:** Compresses model weights from high-precision $32$-bit floating-point numbers down to compact low-precision representations—such as $8$-bit integers (immediately cutting the model's memory footprint by $4\times$ and speeding up inference) or even $4$-bit formats to further boost effective memory bandwidth.
2. **Batching:** Aggregates multiple input examples into a single parallel matrix pass, maximizing GPU core utilization and amortizing the memory-bandwidth cost of loading model weights across many samples.
3. **Kernel Fusion:** Combines multiple sequential operations into a single unified GPU kernel pass. By caching intermediate results directly inside fast on-chip registers, kernel fusion completely eliminates redundant slow reads and writes to external memory.

---

# 1.4 Experiential Learning: Customer Churn Prediction Using PyTorch

To see how every foundation from Week 1—tabular preprocessing, linear layers and parameter counting (Section 1.3), ReLU activations (Section 1.1), Binary Cross-Entropy loss, backpropagation, epochs, learning rates, and adaptive optimizers (Section 1.2)—comes together in working code, this experiential learning lab builds an end-to-end **Telecom Customer Churn Prediction** pipeline in **PyTorch** using the Kaggle *Telco Customer Churn* dataset (`WA_Fn-UseC_-Telco-Customer-Churn.csv`, hosted on AWS SageMaker and loaded directly from Amazon S3).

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

Before touching any neural network layer, we lock down reproducibility by fixing both the PyTorch and NumPy random seeds (`42`) and selecting the compute device dynamically (`cuda` if a GPU is available, otherwise `cpu`; in the lab execution, training ran on `cpu`). Loading `WA_Fn-UseC_-Telco-Customer-Churn.csv` yields a raw table of shape $(7,043, 21)$ containing $19$ customer/service attributes, a `customerID` identifier, and the binary target `Churn`:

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

Neural networks operate strictly on dense numerical tensors, and gradient descent is highly sensitive to mismatched feature scales (recall the elongated loss-landscape ravines from Section 1.2). Why does each step in the preprocessing pipeline matter?

1. **Drop Non-Predictive Identifiers:** `customerID` is a unique row label that carries zero generalizable signal and would encourage pure memorization.
2. **Coerce String Numerics & Drop Corrupted Rows:** Converting `TotalCharges` via `pd.to_numeric(..., errors='coerce')` turns the $11$ blank text entries into `NaN`, and dropping those rows shrinks the clean dataset from $7,043$ to $7,032$ rows.
3. **Encode Target & Categorical Predictors:** Map `Churn` from `Yes`/`No` to binary floats ($1$/$0$), and apply one-hot encoding (`pd.get_dummies(..., drop_first=True, dtype=float)`) to all categorical predictors. Setting `drop_first=True` removes one redundant baseline level per category to prevent perfect multicollinearity, expanding the input matrix to **$30$ numerical features** of shape $(7,032, 30)$.
4. **Stratified Train–Test Split & Leakage-Free Scaling:** Split the data $80\% / 20\%$ using `stratify=y` so both the $5,625$ training rows and $1,407$ test rows preserve the exact $\approx 73.4\% / 26.6\%$ class balance. Fit `StandardScaler` **only** on `X_train` and apply `.transform()` to `X_test`—never fit on test data, or validation statistics leak into training.
5. **PyTorch Tensor Conversion:** Cast arrays to `torch.float32` tensors on `device`, and reshape `y_train` and `y_test` with `.view(-1, 1)` so target shapes $(N, 1)$ match the single-logit output of our network.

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

## Model Architecture, Parameter Count, and Loss Function

To classify $30$-dimensional standardized customer vectors, we subclass `nn.Module` and stack three fully connected (`nn.Linear`) layers interspersed with non-linear `nn.ReLU()` activations inside `nn.Sequential`:

$$
\mathbb{R}^{30} \xrightarrow{\text{Linear}(30, 32)} \text{ReLU} \xrightarrow{\text{Linear}(32, 16)} \text{ReLU} \xrightarrow{\text{Linear}(16, 1)} \text{Logit } z \in \mathbb{R}
$$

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

Applying the manual parameter-counting rule from Section 1.3 ($\text{Parameters} = (d_{\text{in}} \times d_{\text{out}}) + d_{\text{out}}$), we can inspect the exact capacity of `ChurnNetwork`:

| Layer | Transformation | Activation | Weight Matrix Shape | Bias Shape | Learnable Parameters |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **Hidden Layer 1** | `nn.Linear(30, 32)` | `ReLU` | $32 \times 30$ | $32$ | $30 \times 32 + 32 = 992$ |
| **Hidden Layer 2** | `nn.Linear(32, 16)` | `ReLU` | $16 \times 32$ | $16$ | $32 \times 16 + 16 = 528$ |
| **Output Layer** | `nn.Linear(16, 1)` | None (Raw Logit) | $1 \times 16$ | $1$ | $16 \times 1 + 1 = 17$ |
| **Total** | — | — | — | — | **$1,537$** |

> [!note] Why `BCEWithLogitsLoss` Instead of `Sigmoid` + `BCELoss`?
> Notice that `ChurnNetwork` deliberately omits a final `nn.Sigmoid()` layer and outputs a raw unbounded **logit** $z$. Pairing raw logits with `nn.BCEWithLogitsLoss()` fuses the Sigmoid squashing function and Binary Cross-Entropy loss (Section 1.2) into a single numerically stable computation via the log-sum-exp trick—preventing floating-point underflow or $\log(0)$ blow-ups when logits are very large or very negative. During inference, we explicitly apply `torch.sigmoid(logits)` to convert logits into churn probabilities in $(0, 1)$.

## Baseline PyTorch Training Loop and Evaluation (Adam)

With the architecture and loss defined, we train a baseline model using **Adam** at learning rate $\eta = 0.001$ for $50$ epochs. Notice that this lab feeds the entire `X_train` tensor ($5,625$ samples) in a single pass per epoch—meaning each epoch executes one **full-batch** gradient update rather than mini-batch iterations:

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

Look closely at the three lines driving optimization: `optimizer.zero_grad()`, `loss.backward()`, and `optimizer.step()`. Why is `optimizer.zero_grad()` essential before every backward pass? Because PyTorch **accumulates** gradients into each parameter's `.grad` buffer by default; forgetting to zero them would sum gradients across epochs and corrupt the descent direction.

Logging the training loss every $10\text{th}$ epoch confirms smooth, monotonic convergence across the $50$ full-batch updates:

| Epoch | $10 / 50$ | $20 / 50$ | $30 / 50$ | $40 / 50$ | $50 / 50$ |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Training Loss (`BCEWithLogitsLoss`)** | $0.6586$ | $0.6140$ | $0.5662$ | $0.5197$ | $0.4835$ |

Next, we switch the network to inference mode via `model.eval()` and wrap the forward pass in `with torch.no_grad():`—disabling autograd graph tracking to save memory and speed up prediction. Applying `torch.sigmoid(logits)` recovers predicted probabilities, which we threshold at $0.5$:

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

Evaluating this baseline Adam model on the $1,407$ held-out test customers produces an overall **Test Accuracy of $75.69\%$ ($0.7569$)**—a reasonable starting point for churn prediction (where $>70\%$–$75\%$ is considered a decent baseline)—but the full classification report tells a much more revealing story:

| Class / Average | Precision | Recall | $F_1$-Score | Support |
| :--- | :---: | :---: | :---: | :---: |
| **No Churn ($0$)** | $0.76$ | $0.97$ | $0.85$ | $1,033$ |
| **Churn ($1$)** | $0.68$ | **$0.16$** | **$0.26$** | $374$ |
| **Macro Avg** | $0.72$ | $0.57$ | $0.56$ | $1,407$ |
| **Weighted Avg** | $0.74$ | $0.76$ | $0.70$ | $1,407$ |
| **Overall Accuracy** | — | — | **$0.76$** ($75.69\%$) | $1,407$ |

Although overall accuracy looks solid at $75.69\%$, the baseline catches **only $16\%$ of customers who actually churn** (recall $= 0.16$) while correctly flagging $97\%$ of retained customers—a stark reminder of why accuracy alone is misleading on imbalanced datasets.

## Controlled Optimizer Benchmark: SGD vs. Adam vs. RMSprop

How dramatically does the choice of optimizer reshape learning when every other variable is held strictly constant?

> [!example] Example: Controlled Optimizer Benchmark on Customer Churn Prediction
> Using the preprocessed telecom churn dataset ($5,625$ training samples, $1,407$ test samples, $30$ standardized features), the same neural network architecture (`Linear(30, 32) -> ReLU -> Linear(32, 16) -> ReLU -> Linear(16, 1)`), `BCEWithLogitsLoss`, identical initial weights (`torch.manual_seed(42)`), full-batch updates for $50$ epochs, and a fixed learning rate of $\eta = 0.001$, implement a controlled benchmark comparing **SGD**, **Adam**, and **RMSprop** on final training loss, convergence trajectory, test accuracy, and the best model's confusion matrix.

**Solution:**
To guarantee a strictly fair apples-to-apples comparison, we encapsulate training and evaluation inside a reusable `train_model()` helper that resets `torch.manual_seed(42)` immediately before instantiating `ChurnNetwork`. This ensures that SGD, Adam, and RMSprop all begin from the exact same point on the loss landscape:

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

- **SGD ($0.7178$ loss, $30.63\%$ accuracy):** With no momentum and no adaptive per-parameter scaling, a small fixed learning rate of $\eta = 0.001$ across only $50$ full-batch steps barely nudges the weights from their random initialization. Its loss curve flattens almost immediately near the random-chance ceiling ($\ln 2 \approx 0.693$), leaving predictions worse than guessing the majority class.
- **Adam ($0.5452$ loss, $73.42\%$ accuracy):** Adam steadily descends using adaptive moment estimates, escaping the initial plateau, though over just $50$ full-batch updates it converges more conservatively than RMSprop on this tabular landscape.
- **RMSprop ($0.4222$ loss, $79.96\%$ accuracy):** RMSprop rescales each parameter's step size immediately via an exponentially decaying moving average of squared gradients, descending smoothly and continuously without flattening prematurely to achieve the lowest loss and nearly $80\%$ test accuracy.

Finally, selecting the best-performing optimizer (`RMSprop`) and inspecting its confusion matrix on the $1,407$ test samples quantifies how well it separates actual churners from retained customers:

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

From the confusion matrix, RMSprop lifts **Churn Recall** from the baseline Adam run's $16\%$ up to $212 / 374 = 56.68\%$ (with Churn Precision of $212 / (212 + 120) = 63.86\%$) while correctly classifying $(913 + 212) / 1,407 = 79.96\%$ of all test customers. Even so, $162$ churning customers still slip through undetected as false negatives.

The experiment reinforces a core practical principle: optimizer performance depends on the specific dataset, batching regime, and hyperparameter configuration rather than a single universal rule, and controlled experiments holding architecture, seed, and $\eta$ constant enable objective engineering decisions. $\blacksquare$

> [!note] Dynamic Execution and Reproducibility Caveat
> As emphasized in the notebook's Result summary, exact test accuracy and final training loss depend dynamically on preprocessing choices, random seed state, PyTorch version, and underlying hardware (`cpu` vs. `cuda`). Results should always be computed dynamically upon execution rather than hard-coded.

## Diagnosing Low Recall, Class Imbalance, and Overfitting

Why did our baseline Adam model capture only $16\%$ recall on the churning class despite $75.69\%$ overall accuracy—and why does even the $79.96\%$-accurate RMSprop model still miss $162$ of $374$ churners? Three interconnected practical causes explain this behavior:

1. **Class Imbalance ($73.46\%$ No Churn vs. $26.54\%$ Churn):** Under standard unweighted `BCEWithLogitsLoss()` and a default $0.5$ probability threshold, the loss gradient is dominated by the majority `No Churn` class. A network can slash overall loss simply by pushing predicted probabilities downward toward `No Churn`, inflating overall accuracy while starving minority-class recall.
2. **Small Dataset Size and Overfitting Risk:** With only $5,625$ training rows ($7,032$ total after cleaning), a feed-forward neural network can easily overfit noise or fail to generalize nuanced minority churn patterns robustly without stronger regularization or more data.
3. **Unoptimized Hyperparameters and Full-Batch Training:** Running just $50$ full-batch epochs (only $50$ gradient updates total!) with a fixed learning rate ($\eta = 0.001$), no mini-batch `DataLoader` (which would provide many more gradient steps per epoch and healthier stochastic noise), no learning rate schedule, no regularization (Dropout / $L_2$ weight decay), and no imbalance-aware loss leaves substantial performance on the table.

Bridging foundational theory with production-grade deep learning engineering means acting directly on these diagnostics: adopting mini-batch training via PyTorch `DataLoader`, tuning learning rates and epoch counts per optimizer (e.g., giving SGD momentum and a higher $\eta$), addressing class imbalance via `pos_weight` in `BCEWithLogitsLoss`, **Focal Loss** (Section 1.2), or decision-threshold tuning, adding regularization with validation-set early stopping, and always monitoring class-level precision, recall, $F_1$, and confusion matrices alongside overall accuracy.

---

# Skeleton Index

## 1.1 Foundations of Deep Learning

### Deep Learning vs. Traditional Machine Learning

**The Traditional Machine Learning Paradigm**
- Define what a feature is in traditional machine learning.
- Explain how traditional machine learning relies on domain expertise and structured tabular data.
- Identify and explain the four primary limitations of traditional machine learning pipelines (rule fragility, unstructured data, manual feature engineering, and scaling/saturation behavior).

**The Rise of Deep Learning**
- Explain how deep neural networks eliminate manual feature engineering across input, hidden, and output layers.
- Explain the concept of continuous scaling in deep learning and contrast it with traditional ML scaling behavior.
- Compare traditional machine learning and deep learning across data type, feature engineering, dataset size, computational cost, interpretability, and scaling behavior.

### Neural Networks as Universal Mathematical Functions

**Universal Approximation, Depth vs. Width, and Hierarchical Feature Reuse**
- Explain why a neural network can be stripped down and understood as a parameterized mathematical function, identifying the structural components that provide its expressive power.
- State the Universal Approximation Principle.
- Contrast network depth versus width and explain how deep architectures leverage hierarchical feature reuse.
- Discuss how architectural depth versus width relates to different data modalities such as images and text.

**Representation Learning and the Feature Hierarchy**
- Define representation learning and contrast a default representation with a semantic representation.
- Trace the bottom-up hierarchy of learned features across early, intermediate, and deepest layers using a computer vision example.

**Real-World Applications and the Paradigm Shift**
- List major real-world deep learning applications across computer vision, NLP, audio/speech, healthcare, reinforcement learning, and scientific research.
- Explain the overarching software paradigm shift introduced by deep learning.

### The Neural Network Training Pipeline

**The Four-Step Training Loop and Backpropagation**
- Describe the initial state of a neural network before training begins.
- State and explain the four sequential steps of the neural network training feedback loop and its stopping criterion.
- Define backpropagation and explain why reusing the forward pass architecture makes it computationally efficient.

### Gradient Descent and the Loss Landscape

**Loss Landscape and Parameter Updates**
- Describe the loss landscape analogy for neural network optimization.
- State the gradient descent weight update rule and justify the direction of parameter updates relative to the gradient.

### The Vanishing Gradient Problem and Stability Solutions

**Cause and Mitigation of Vanishing Gradients**
- Explain the mathematical mechanism behind the vanishing gradient problem during backpropagation through deep networks.
- Analyze how saturating activation functions affect gradient propagation in deep networks.
- Describe the three primary architectural stability solutions used to combat vanishing gradients.

### Activation Functions

**Role and Comparison of Activation Functions**
- Explain why non-linear activation functions are mathematically indispensable in multi-layer neural networks.
- Compare Sigmoid, Tanh, ReLU, and Leaky ReLU / ELU in terms of output range, gradient behavior, strengths, and limitations (including saturation and dead neurons).

### Overfitting, Generalization, and Regularization Overview

**Generalization, Overfitting Diagnostics, and Core Regularizers**
- Distinguish between memorization and generalization, and define overfitting.
- List the diagnostic warning signs that indicate a model is overfitting.
- Explain the mechanisms of Dropout, $L_1$/$L_2$ regularization, early stopping, and data augmentation.

## 1.2 Optimisation and Cost Functions

### Parameters vs. Hyperparameters

**Distinction and Analogy**
- Define parameters and hyperparameters, give examples of each, and explain their relationship.

### Training Mechanics: Epochs and Batch Size

**Epochs, Mini-Batches, and Trade-Offs**
- Define epoch and batch size and describe the inner mini-batch training loop.
- Analyze the trade-offs between selecting a small batch size versus a large batch size.

### Learning Rate Dynamics: The Goldilocks Problem

**Learning Rate Regimes and Stability Tools**
- Define the learning rate and analyze training behavior when it is set too low, too high, or optimally.
- Explain how learning rate decay schedules, early stopping, and data shuffling stabilize training.

### Modern Optimization Algorithms

**Beyond Vanilla SGD**
- Explain the mechanisms, strengths, and primary use cases of SGD, SGD with Momentum, RMSProp, and Adam.
- Compare how momentum and adaptive per-parameter scaling address different terrain geometries.

### Loss Functions vs. Cost Functions

**Terminological Distinction**
- Distinguish between a loss function and a cost function.

### Regression and Classification Loss Functions

**Regression Losses**
- State the formulation of MSE, explain the mathematical reasons for squaring errors, and analyze its behavior in the presence of outliers.
- State the formulation of MAE and compare its behavior under outliers and its differentiability properties against MSE.
- Explain how Huber loss combines properties of MSE and MAE.

**Classification and Distribution Losses**
- Explain Cross-Entropy loss conceptually and mathematically, including its activation pairings for binary and multi-class classification and its behavior under high-confidence errors.
- Explain how Focal Loss handles severe class imbalance and give a real-world example of an imbalanced task.
- State the purpose and primary applications of KL Divergence.

**Loss Selection Framework**
- Outline the four-step engineering sequence for selecting and validating a loss function.

### Navigating High-Dimensional Loss Landscapes

**Geometric Obstacles and Curvature**
- Define global minima, local minima, flat plateaus, and saddle points, and identify which obstacle dominates high-dimensional deep learning landscapes.
- Explain how data noise impacts loss landscapes, gradients, and weight updates.
- Explain the limitation of first-order gradients, the role of Hessian curvature, and how adaptive optimizers with momentum navigate complex terrain.

### Regularization as Loss Landscape Modification

**Geometric Effects of Regularizers and Normalization**
- Contrast how $L_2$ (Ridge) and $L_1$ (Lasso) regularization modify the loss landscape and resulting weight distributions.
- Explain how batch normalization interacts with learning rate selection and convergence stability.

## 1.3 Neural Network Architecture, Parameter Counting, and Efficiency

### Fully Connected (Linear) Layers

**Mathematical Formulation and Weight Matrix Geometry**
- Define a fully connected (linear) layer mathematically and map each term (input, weight matrix, bias vector, activation).
- Explain how rows and columns of the weight matrix map to inputs and outputs, and verify matrix dimensions.

### Manual Parameter Counting and Memory Footprint

**Counting Rules and Memory Accounting**
- Derive the general formula for counting all learnable parameters in a linear layer from input and output dimensions.
- Explain why counting parameters matters for hardware constraints and model complexity, and list the additional memory components consumed during training.
- **Worked Example — Counting Parameters and Verifying Shapes of a Linear Layer:** Consider a fully connected linear layer that projects an input vector of dimension $n$ to an output vector of dimension $m$. Determine the exact dimensions of the weight matrix $\mathbf{W}$, the bias vector $\mathbf{b}$, and the output vector $\mathbf{y}$, and derive the total count of learnable parameters in the layer.

### Matrix Operations in Forward Pass, Backpropagation, and GEMMs

**Forward/Backward Execution and Hardware Mapping**
- Explain how bias broadcasting works in the forward pass and how the weight matrix transpose enables efficient backpropagation.
- Define GEMMs and explain how layer width, batch size, and contiguous memory layouts influence GPU execution efficiency.

### The Efficiency Crisis and Processor Architectures (CPUs vs. GPUs)

**Physical Bottlenecks and Processor Comparison**
- Explain the hardware efficiency crisis in deep learning, focusing on transistor scaling versus energy cost of data movement.
- Compare CPUs and GPUs in terms of core count, core complexity, execution model, and latency versus throughput optimization.

### The Roofline Model and the Memory Wall

**Arithmetic Intensity and Performance Bounds**
- Define arithmetic intensity.
- Explain the Roofline Model, contrasting the memory-bound regime ("memory wall") with the compute-bound regime.
- State the formal runtime bound equation relating total compute, peak compute, total data movement, and peak bandwidth, and explain why peak TFLOPs figures can be misleading.

### Hardware Acceleration and Software Optimization Strategies

**Specialized Hardware and Algorithmic Optimizations**
- Explain how NVIDIA Tensor Cores and Google TPU systolic arrays accelerate deep learning computations and reduce memory traffic.
- Explain how quantization, batching, and kernel fusion improve execution efficiency and reduce memory bottlenecks.

## 1.4 Experiential Learning: Customer Churn Prediction Using PyTorch

### Problem Framing with the STAR Method

**Structured Problem Formulation and Workflow**
- Trace the end-to-end PyTorch modeling workflow from raw dataset to evaluation.
- Explain the four components of the STAR method and outline the six core engineering questions framed by the telecom customer churn lab.

### Data Inspection and Preprocessing Pipeline

**Data Quality Diagnostics and Tabular Preparation**
- Identify the key data characteristics revealed during initial inspection of a real-world telecom churn dataset (including target distribution and hidden missing values in text-formatted numeric columns).
- Outline and justify each step required to preprocess raw tabular customer data for PyTorch (dropping identifiers, numeric coercion, target encoding, one-hot encoding with dummy-variable handling, stratified splitting, leakage-free feature scaling, and tensor shape/dtype conversion).

### Model Architecture, Parameter Count, and Loss Function

**Network Design and Numerically Stable Binary Loss**
- Specify the layer-by-layer structure of a three-layer fully connected binary classification network in PyTorch and calculate its total learnable parameter count from input, hidden, and output dimensions.
- Explain why outputting raw logits paired with a fused logits-based binary cross-entropy loss is preferred over placing an explicit Sigmoid activation inside the network's `forward` method, and describe how probabilities are obtained during inference.

### Baseline PyTorch Training Loop and Evaluation (Adam)

**Canonical Training Loop and Inference Mechanics**
- Trace the sequential steps inside a PyTorch training loop and explain why gradients must be explicitly cleared before every backward pass.
- Distinguish between full-batch updates and mini-batch updates per epoch.
- Explain the purpose of switching a model to evaluation mode and disabling gradient tracking during test-set inference, and justify why overall accuracy must be inspected alongside class-level precision, recall, and $F_1$ score.

### Controlled Optimizer Benchmark: SGD vs. Adam vs. RMSprop

**Controlled Benchmarking, Convergence, and Confusion Matrix Analysis**
- **Worked Example — Controlled Optimizer Benchmark on Customer Churn Prediction:** Using the preprocessed telecom churn dataset ($5,625$ training samples, $1,407$ test samples, $30$ standardized features), the same neural network architecture (`Linear(30, 32) -> ReLU -> Linear(32, 16) -> ReLU -> Linear(16, 1)`), `BCEWithLogitsLoss`, identical initial weights (`torch.manual_seed(42)`), full-batch updates for $50$ epochs, and a fixed learning rate of $\eta = 0.001$, implement a controlled benchmark comparing SGD, Adam, and RMSprop on final training loss, convergence trajectory, test accuracy, and the best model's confusion matrix.
- Explain why resetting the random seed immediately before instantiating each model is essential for a fair optimizer comparison, and discuss how execution environment factors affect reproducibility.
- Analyze the differing convergence behaviors of SGD, Adam, and RMSprop under a small fixed learning rate and limited full-batch steps, and explain how to derive class-level recall and precision from a binary confusion matrix.

### Diagnosing Low Recall, Class Imbalance, and Overfitting

**Error Analysis and Engineering Levers**
- Analyze the three primary causes behind low minority-class churn recall despite high overall accuracy in a baseline neural network (class imbalance, small dataset size/overfitting risk, and unoptimized training configuration).
- Propose concrete modeling, optimization, loss-function, and evaluation strategies to improve minority-class detection and generalization.
