This module develops the mathematical, optimization, systems, and implementation foundations of deep learning:
- **Section 1.1** formalizes neural networks as parameterized hierarchical function compositions trained via reverse-mode differentiation (backpropagation) and gradient descent, alongside gradient stability and generalization.
- **Section 1.2** covers optimization mechanics, adaptive first-order algorithms, regression/classification loss functions, high-dimensional loss-surface geometry, and regularization.
- **Section 1.3** translates linear layers into batched matrix operations (GEMMs), parameter/memory accounting, GPU execution, and the Roofline model.
- **Section 1.4** implements, benchmarks, and diagnoses a binary telecom churn classifier in PyTorch.

# 1.1 Foundations of Deep Learning

## Deep Learning vs. Traditional Machine Learning

### The Traditional Machine Learning Paradigm

Classical machine learning algorithms optimize model parameters over fixed, human-specified input attributes.

> [!abstract] Definition: Feature (Traditional Machine Learning)
> A **feature** is an explicitly measurable characteristic, attribute, or column of data used by a machine learning algorithm to make predictions or decisions.

In a traditional pipeline, domain experts construct these inputs manually through **feature engineering** (selecting, cleaning, and transforming domain variables), after which the learning algorithm fits weights within that fixed representation. This paradigm performs well on **structured (tabular) data** (organized rows and columns where each field carries explicit semantic meaning), but exhibits four structural bottlenecks on complex modalities:

1. **Fragility from Over-Specification:** Hand-crafted deterministic rules break under real-world distribution shifts such as varying lighting, viewpoint, or background noise.
2. **Inability to Handle Unstructured Data:** Raw sensory inputs—pixel grids, audio waveforms, video streams, and free-form text—constitute **unstructured data**, where individual raw measurements (e.g., a single pixel intensity) lack standalone semantic meaning and cannot be mapped directly into a flat tabular schema.
3. **Manual Feature Engineering Bottleneck:** Designing, validating, and maintaining domain-specific features does not scale across high-dimensional modalities.
4. **Early Performance Saturation:** Model accuracy plateaus once the fixed hand-crafted feature set cannot express finer underlying patterns, regardless of additional training data.

### The Rise of Deep Learning

Deep learning eliminates manual feature engineering by learning multi-stage transformations directly from raw numerical inputs. Raw data enters through an **input layer**, passes sequentially through multiple **hidden layers** (intermediate transformation stages whose target values are not explicitly supervised), and exits via an **output layer** that produces the prediction (e.g., a scalar regression estimate or an **output vector** of class probabilities).

Because representations are learned jointly with the objective, deep learning excels on unstructured modalities and exhibits **continuous scaling**: increasing dataset size, learnable **parameters** (weights and biases), and **depth** (number of stacked hidden layers) continues to improve performance rather than saturating early. This scaling property underpins modern Generative AI and Agentic AI systems. However, deep models do not universally dominate: on small, clean tabular datasets, traditional ML remains cheaper, faster, and interpretable, whereas deep networks often function as an opaque **"black box."**

| Dimension | Traditional Machine Learning | Deep Learning |
| :--- | :--- | :--- |
| **Best-Suited Data** | Structured, tabular data (clean rows and columns) | Unstructured data (images, audio, video, raw text) |
| **Feature Engineering** | Intensive manual crafting requiring domain expertise | Fully automated via hierarchical representation learning |
| **Data Requirements** | Performs well on limited or small datasets | Requires massive volumes of training data |
| **Compute & Training Cost** | Faster, cheaper, lower computational overhead | Expensive training requiring high compute (e.g., GPUs) |
| **Interpretability** | Highly transparent and interpretable | Operates largely as a "black box" with lower interpretability |
| **Scaling Behavior** | Prone to early performance saturation | Supports continuous scaling as data and parameters grow |

To formalize how multi-layered architectures replace manual feature rules, we now examine neural networks directly as parameterized mathematical functions.

## Neural Networks as Universal Mathematical Functions

Mathematically, a neural network is a parameterized composition of functions:

$$
\text{Input} \longrightarrow f_{\theta}(\text{Input}) \longrightarrow \text{Output}
$$

where $\theta$ collects all learnable **parameters** (**weights** and **biases**). Each layer consists of computational units (**neurons**) that compute an affine combination of their inputs, $z = \sum_i w_i x_i + b$, followed by a non-linear **activation function**. Weights $w_i$ scale the sensitivity to each input, while the bias $b$ provides an input-independent additive shift. Data flowing between layers is represented as a **tensor**—a multi-dimensional numerical array ($0$-D scalar, $1$-D vector, $2$-D matrix, or higher-order array such as a $4$-D RGB image batch indexed by batch size, channels, height, and width).

> [!warning] Overloaded Term: "Bias" in Deep Learning vs. Statistics
> Within a neural network layer, a **bias** ($b$) is a learnable additive offset parameter. This is distinct from **statistical bias** in the bias–variance trade-off (systematic error from underfitting) and **social or dataset bias** (skewed data distributions).

### Universal Approximation, Depth vs. Width, and Hierarchical Feature Reuse

The expressive capacity of $f_{\theta}$ rests on **universal approximation**:

> [!theorem] Universal Approximation Principle
> A neural network containing even a single hidden layer equipped with non-linear activation functions and sufficient **width** (number of hidden units) can approximate virtually any complex continuous non-linear input–output relationship.

Although a single sufficiently wide hidden layer suffices in theory, practical architectures favor **depth** over pure width for two reasons:

- **Depth vs. Width:** **Depth** stacks hidden layers sequentially, whereas **width** places units side by side within a single layer. A shallow, wide network often requires exponentially many units to represent compositional patterns that a deep network captures compactly and learns more efficiently.
- **Hierarchical Feature Reuse:** Earlier layers extract simple primitives that multiple deeper sub-networks share and recombine into complex concepts. For example, low-level edge detectors learned once in an early layer are reused concurrently by higher-level detectors for wheels, doors, or text rather than being relearned independently.

> [!note] Architectural Intuition Across Modalities
> Capacity allocation across layers depends on input structure. For image classification (e.g., sorting $100$ object categories), progressive spatial stages let feature groups capture distinct visual components. For sequential text tasks such as sentiment analysis—handled by **Recurrent Neural Networks (RNNs)** (which process tokens sequentially with a recurrent hidden state) and **Transformers** (which compute pairwise contextual attention across all tokens simultaneously)—stacking deep layers expands contextual reasoning capacity across stages.

### Representation Learning and the Feature Hierarchy

> [!abstract] Definition: Representation Learning
> **Representation learning** is the process by which a deep neural network automatically transforms raw input data from a tangled, unorganized **default representation** into a structured **semantic representation** where similar examples cluster together and clean decision boundaries can easily separate distinct categories.

In raw pixel space (the default representation), two images of the same dog under different lighting sit far apart under Euclidean distance, while unrelated objects against a uniform background sit close together—making classes non-separable by simple hyperplanes. Through successive non-linear transformations, the network maps inputs into a **semantic representation** organized by meaning rather than raw intensity.

This mapping forms a **bottom-up hierarchy of learned features** (illustrated on vision):

1. **Early Layers:** Extract low-level primitives such as edges, corners, and simple textures.
2. **Intermediate Layers:** Compose primitives into parts, curves, and motifs.
3. **Deepest Layers:** Assemble parts into whole semantic objects (e.g., faces, vehicles, or scenes).

### Real-World Applications and the Paradigm Shift

Automated representation learning underpins production systems across domains:

- **Computer Vision:** Autonomous driving perception, radiological tumor detection, manufacturing defect inspection, and facial recognition.
- **Natural Language Processing (NLP):** Large Language Models (LLMs) such as ChatGPT, machine translation, sentiment analysis, and summarization.
- **Audio and Speech:** Voice assistants (Siri, Alexa), real-time transcription, and audio synthesis.
- **Healthcare:** Drug discovery, protein-folding prediction (AlphaFold), medical imaging diagnosis, and personalized treatment planning.
- **Reinforcement Learning:** Game-playing agents (AlphaGo), robotic control, and dynamic recommendation systems.
- **Science and Research:** Climate modeling, particle physics simulation, materials discovery, and genomics.

Deep learning thus shifts software engineering from writing explicit deterministic rules to **curating data and specifying differentiable objectives**, allowing optimization to synthesize the program. Next, we formalize the training loop that optimizes $\theta$ from random initialization.

## The Neural Network Training Pipeline

At initialization, $\theta$ is populated randomly, producing arbitrary outputs. Training refines $\theta$ via an iterative **four-step feedback loop**:

1. **Forward Pass:** Input tensors propagate sequentially through all layers to yield predictions $\hat{y} = f_{\theta}(\mathbf{x})$.
2. **Error Calculation:** A **loss function** compares $\hat{y}$ against the **ground-truth target** $y$, returning a scalar error score (zero for exact predictions, larger for worse errors).
3. **Backpropagation:** Error sensitivities propagate backward from the output layer to the input layer to compute parameter gradients.
4. **Weight Update:** An **optimizer** updates weights and biases using these gradients to reduce loss on subsequent passes.

This cycle repeats until the loss stabilizes across iterations (**convergence**).

### How Backpropagation Works

> [!abstract] Definition: Backpropagation
> **Backpropagation** is the algorithm that applies the **chain rule** of calculus in reverse—from the output layer back to the input layer—to compute the gradient of the loss function $\mathcal{L}$ with respect to every weight $w$ and bias $b$ in the network.

Because $\mathcal{L}(\theta)$ depends on millions of weights and biases, backpropagation computes the vector of all partial derivatives $\nabla_{\theta}\mathcal{L}$ (the **gradient**). Consider a two-step scalar composition $h = w_1 x$, $\hat{y} = w_2 h$, and loss $\mathcal{L}(\hat{y})$. Caching $h$ during the forward pass allows a single reverse sweep via the chain rule:

$$
\frac{\partial \mathcal{L}}{\partial w_1} = \frac{\partial \mathcal{L}}{\partial \hat{y}} \cdot \frac{\partial \hat{y}}{\partial h} \cdot \frac{\partial h}{\partial w_1} = \frac{\partial \mathcal{L}}{\partial \hat{y}} \cdot w_2 \cdot x
$$

By reusing cached forward-pass activations and sharing upstream partial derivatives across branches, backpropagation computes $\nabla_{\theta}\mathcal{L}$ for all $P$ parameters in a single backward pass ($O(P)$ cost rather than $O(P^2)$ from finite-difference perturbations). Once $\nabla_{\theta}\mathcal{L}$ is computed, an update rule translates gradients into parameter steps.

<video src="dl_w01_backprop_flow.webm" autoplay loop muted playsinline></video>

## Gradient Descent and the Loss Landscape

Evaluating $\mathcal{L}(\theta)$ over parameter space defines a high-dimensional surface known as the **loss landscape**, where parameter vectors form horizontal coordinates and loss values form elevation. Because $\nabla_{\theta}\mathcal{L}$ points in the direction of steepest ascent, **gradient descent** steps in the opposite direction:

$$
w_{\text{new}} = w_{\text{old}} - \eta \frac{\partial \mathcal{L}}{\partial w}
$$

where $w_{\text{old}}$ and $w_{\text{new}}$ are the pre- and post-update parameter values, $\frac{\partial \mathcal{L}}{\partial w}$ is the partial derivative of the loss, and $\eta > 0$ is the **learning rate** controlling step size. For example, if $w_{\text{old}} = 2.0$, $\eta = 0.1$, and $\frac{\partial \mathcal{L}}{\partial w} = +4.0$, then $w_{\text{new}} = 2.0 - 0.1(4.0) = 1.6$; if $\frac{\partial \mathcal{L}}{\partial w} = -4.0$, then $w_{\text{new}} = 2.0 - 0.1(-4.0) = 2.4$. Repeated steps descend toward a minimum.

However, applying this update rule directly across deep stacks of layers triggers severe numerical instability during backpropagation.

## The Vanishing Gradient Problem and Stability Solutions

> [!warning] The Vanishing Gradient Problem
> As the error signal propagates backward through many deep layers, the chain rule continuously multiplies local derivatives together. If these local derivatives are even slightly smaller than $1$, repeated multiplication causes the overall gradient to shrink exponentially. By the time the signal reaches the earliest layers, the gradient decays close to $0$, leaving the initial weights unable to update and completely stalling training.

Across a $10$-layer stack where each layer's Jacobian factor is $0.25$, the gradient reaching layer $1$ scales by $0.25^{10} \approx 9.5 \times 10^{-7}$, effectively freezing early weights. Classical **saturating activation functions** exacerbate this decay: the **sigmoid** $\sigma(z) = \frac{1}{1 + e^{-z}} \in (0, 1)$ flattens as $\lvert z \rvert \to \infty$ (**saturated zones** where $\sigma'(z) \to 0$) and has a global maximum derivative of $\sigma'(0) = 0.25$.

Three architectural innovations resolve this instability:

1. **Rectified Linear Unit (ReLU):** $\text{ReLU}(z) = \max(0, z)$ has derivative $1$ everywhere for $z > 0$, preventing exponential attenuation across arbitrarily deep positive paths.
2. **Batch Normalization:** Standardizes hidden layer outputs per mini-batch (zero mean, unit variance, followed by learnable affine scale and shift parameters), keeping activations out of saturated regimes and smoothing optimization dynamics.
3. **Skip (Residual) Connections:** Rewrites a block mapping from $F(\mathbf{x})$ to $\mathbf{y} = F(\mathbf{x}) + \mathbf{x}$. The additive identity term contributes a unit Jacobian ($+1$) during backpropagation, providing an unattenuated gradient highway across deep blocks.

Because activation functions directly govern both gradient propagation and expressive capacity, we compare standard choices next.

## Activation Functions

Without non-linear activation functions between layers, any composition of linear transformations collapses algebraically into a single affine map: for $\mathbf{h} = \mathbf{W}_1\mathbf{x}$ and $\mathbf{y} = \mathbf{W}_2\mathbf{h}$, $\mathbf{y} = (\mathbf{W}_2\mathbf{W}_1)\mathbf{x} = \mathbf{W}_{\text{eff}}\mathbf{x}$. Non-linearities are therefore mandatory for deep networks to represent non-linear decision boundaries.

> [!warning] Overloaded Term: "Activation Function" vs. "Activations"
> An **activation function** is the fixed non-linear mapping applied element-wise (e.g., ReLU, Sigmoid). A layer's **activations** are the numerical output tensors produced *after* applying that function during a forward pass (which consume GPU memory during training).

| Activation Function | Output Range | Key Strengths | Primary Limitations |
| :--- | :--- | :--- | :--- |
| **Sigmoid** | $(0, 1)$ | Smooth probabilistic interpretation (useful for binary outputs) | Severe saturation at extremes causes vanishing gradients in deep layers |
| **Tanh** ($\tanh$) | $(-1, 1)$ | Zero-centered outputs help balance optimization compared to sigmoid | Still saturates at outer extremes, leading to vanishing gradients |
| **ReLU** | $[0, \infty)$ | Fast, simple, constant derivative of $1$ for positive inputs; industry workhorse | Can suffer from **dead neurons** when inputs remain negative (zero gradient) |
| **Leaky ReLU & ELU** | $(-\infty, \infty)$ (small negative slope / smooth negative tail) | Preserves a small non-zero gradient for negative inputs, preventing dead neurons | Slightly more design choice/computation than plain ReLU |

Two properties clarify the table:
- **Zero-Centering ($\tanh(z) = \frac{e^z - e^{-z}}{e^z + e^{-z}}$):** Strictly positive sigmoid outputs force all weight updates into the same layer to share identical signs, inducing inefficient zigzagging optimization trajectories; zero-centered $\tanh$ outputs mitigate this bias, though $\tanh$ still saturates at $\pm 1$.
- **Dead Neurons:** Because $\text{ReLU}(z) = 0$ and $\text{ReLU}'(z) = 0$ for $z \le 0$, a large step pushing a unit's pre-activation negative across all training samples zeroes out its gradients permanently. Replacing ReLU with **Leaky ReLU** (slope $\alpha z$ for $z < 0$, e.g., $\alpha = 0.01$) or **ELU** (Exponential Linear Unit, smooth negative exponential tail) preserves non-zero gradients for negative inputs.

![[dl_w01_activations_gradients.webp]]

High representational capacity, however, creates the risk of fitting training noise rather than true data structure.

## Overfitting, Generalization, and Regularization Overview

The objective of training is **generalization**—accurate prediction on unseen inputs—evaluated using a held-out **validation set** (used iteratively during development to monitor generalization and tune design choices) and a locked **test set** (evaluated once at completion).

> [!abstract] Definition: Overfitting
> **Overfitting** occurs when a model memorizes specific patterns and noise in the training dataset rather than learning generalizable underlying structure, resulting in overconfident, high performance on training data paired with poor performance on unseen validation or test data.

Diagnostic indicators of overfitting include:
- High training accuracy paired with degrading validation accuracy.
- Decreasing training loss while validation loss diverges upward.
- Poor generalization on unseen test or production data.

**Regularization** constrains effective model capacity or perturbs training dynamics to prevent memorization:

1. **Dropout:** Randomly zeroes a fraction of hidden units (typically $20\%$–$50\%$) per training pass while retaining all units at inference, preventing fragile co-adaptation and forcing redundant pathways.
2. **$L_1$ and $L_2$ Regularization:** Adds parameter-norm penalties to the loss to discourage extreme weights and promote simpler solutions.
3. **Early Stopping:** Evaluates validation error after each **epoch** (one complete pass through the training dataset) and halts training once validation performance ceases to improve.
4. **Data Augmentation:** Expands effective sample diversity via label-preserving transformations (e.g., image flips, crops, or small random noise).

With the network anatomy and training loop established, Section 1.2 examines the optimization engine—hyperparameter configuration, adaptive optimizers, loss design, landscape geometry, and regularization mechanics.

---

# 1.2 Optimisation and Cost Functions

Converting the high-level four-step loop into fast, stable training requires separating model-learned state from designer choices, scheduling batch updates and step sizes, choosing task-aligned objectives, and selecting optimizers suited to high-dimensional non-convex geometry.

## Parameters vs. Hyperparameters

> [!abstract] Definition: Parameters vs. Hyperparameters
> - **Parameters** (specifically **weights** and **biases**) are the internal numerical values learned and updated automatically by the model during training.
> - **Hyperparameters** (such as learning rate, batch size, number of epochs, dropout rate, and network architecture) are external configuration settings chosen by the engineer *before* training begins to guide how the model learns.

While parameters are optimized automatically via backpropagation and gradient descent, hyperparameters govern the optimization trajectory and capacity constraints.

## Training Mechanics: Epochs and Batch Size

> [!abstract] Definition: Epoch and Batch Size
> - An **epoch** is one complete pass of the entire training dataset through the neural network.
> - The **batch size** is the number of training examples grouped together and processed before performing a single gradient calculation and weight update.

Large datasets are partitioned into **mini-batches** rather than processed in a single pass, executing an inner loop: *load mini-batch $\to$ compute gradients $\to$ update parameters*.

> [!warning] Overloaded Terms: "Batch," "Mini-Batch," "Iteration," and "Epoch"
> For a $1,000$-sample training set with **batch size** $100$, there are $10$ **mini-batches**. Each mini-batch produces $1$ parameter update (**step** or **iteration**), so $10$ iterations complete $1$ **epoch**. Colloquially, "batch" often refers to a mini-batch, whereas setting batch size $= N$ ($1$ update per epoch) is **full-batch** training.

Batch size introduces a statistical and memory trade-off:
- **Small Batch Sizes:** Low memory overhead and frequent updates per epoch, but higher gradient estimator variance across batches yields noisier trajectories.
- **Large Batch Sizes:** Lower-variance gradient estimates averaged over more samples, at the expense of higher memory consumption and fewer updates per epoch.

## Learning Rate Dynamics: The Goldilocks Problem

The **learning rate** ($\eta$) scales the gradient step size and is typically the most sensitive hyperparameter:

- **Too Low:** Negligible step sizes yield slow convergence, wasted compute, and vulnerability to stalling in shallow suboptimal basins.
- **High / Too High:** Excessive steps overshoot valleys onto opposing steep walls, causing oscillation or divergence ($\mathcal{L} \to \infty$).
- **Optimal ("Sweet Spot"):** Smooth, rapid descent toward low-loss basins.

### Engineering Stability Throughout Training

Three complementary safeguards stabilize training across epochs:

1. **Learning Rate Decay (Schedules):** Reduces $\eta$ over time (e.g., **step decay**, multiplying by a fixed factor every $k$ epochs, or $1/t$ **decay**, scaling inversely with step $t$) so large early strides transition to fine-grained settling near minima.
2. **Early Stopping:** Monitors validation error per epoch and terminates training when validation loss plateaus or rises.
3. **Data Shuffling:** Permutes sample order before each epoch so mini-batches remain statistically representative and sequence artifacts cannot be memorized.

## Modern Optimization Algorithms

Standard **Stochastic Gradient Descent (SGD)**—*stochastic* because each mini-batch gradient is a noisy unbiased estimator of the full-dataset gradient—updates parameters using only the current step's gradient. On anisotropic surfaces featuring **steep ravines** (high curvature orthogonal to the valley, gentle slope along the valley floor), raw SGD oscillates violently across the steep walls while making slow progress along the floor, and stalls on flat plateaus.

Modern optimizers incorporate gradient history and per-parameter scaling:

- **SGD with Momentum:** Accumulates an exponentially weighted moving average (**velocity**) of past gradients. Opposing oscillatory components across steep ravine walls cancel, while consistent components along the valley floor accumulate to accelerate progress and traverse flat plateaus.
- **RMSProp (Root Mean Square Propagation):** Tracks an exponentially decaying moving average of **squared gradients** per parameter and divides each parameter's update by the square root of this average. Directions with large gradients are damped; flat directions receive larger relative steps, making RMSProp well suited to **non-stationary problems** (e.g., RNNs).
- **Adam (Adaptive Moment Estimation):** Combines first-moment tracking (Momentum's running mean of gradients) with second-moment tracking (RMSProp's running mean of squared gradients) to deliver fast, well-conditioned per-parameter adaptation with minimal tuning.

| Optimizer | Core Mechanism | Key Advantage | Typical Use Case |
| :--- | :--- | :--- | :--- |
| **SGD** | Steps directly opposite current mini-batch gradient | Simple, foundational baseline | Simple landscapes or carefully tuned schedules |
| **SGD + Momentum** | Accumulates gradient velocity across past steps | Accelerates consistent progress; dampens ravine oscillations; clears plateaus | Steep valleys and noisy gradient landscapes |
| **RMSProp** | Scales each parameter's LR by running average of squared gradients | Prevents overcorrection along steep axes | Non-stationary tasks (e.g., RNNs) |
| **Adam** | Combines momentum with RMSProp-style per-parameter adaptation | Fast, stable convergence with minimal manual tuning | Default go-to optimizer for most deep learning workloads |

<video src="dl_w01_optimizer_ravine.webm" autoplay loop muted playsinline></video>

Because every optimizer descends the surface induced by the objective, we next examine how loss and cost functions define that terrain.

## Loss Functions vs. Cost Functions

> [!abstract] Definition: Loss Function vs. Cost Function
> - A **loss function** quantifies the prediction error for a **single individual data point**, providing localized feedback on one prediction.
> - A **cost function** aggregates (typically averages) those individual losses across the **entire training dataset** (or batch). The cost function is the grand global objective that the optimizer seeks to minimize.

## Regression and Classification Loss Functions

Objective selection depends on task type—continuous **regression** versus discrete **classification**—alongside noise structure, outliers, and class imbalance.

### Regression Loss Functions

1. **Mean Squared Error (MSE):** Standard objective for continuous regression over $N$ samples $(y_i, \hat{y}_i)$:
   $$
   \text{MSE} = \frac{1}{N} \sum_{i=1}^{N} (y_i - \hat{y}_i)^2
   $$
   Squaring ensures non-negativity and imposes a quadratic penalty on large errors (e.g., an error of $10$ contributes $100\times$ the penalty of an error of $1$). While effective for precision-critical regression, MSE is highly sensitive to extreme outliers.

2. **Mean Absolute Error (MAE):** Replaces the squared residual with an absolute deviation:
   $$
   \text{MAE} = \frac{1}{N} \sum_{i=1}^{N} \lvert y_i - \hat{y}_i \rvert
   $$
   Linear error scaling confers robustness against outliers and noisy targets, though MAE is **non-differentiable at $0$** (the derivative jumps from $-1$ to $+1$), causing gradient jitter near the optimum unless $\eta$ is decayed carefully.

3. **Huber Loss:** Behaves quadratically (like MSE) for errors below a threshold—preserving smooth differentiability near $0$—and linearly (like MAE) above the threshold for outlier robustness.

### Classification and Distribution Loss Functions

4. **Cross-Entropy Loss:** Measures information-theoretic divergence between predicted probabilities and ground-truth labels:
   - For multi-class classification ($K > 2$ mutually exclusive classes), raw logits are normalized via **Softmax** ($\text{softmax}(\mathbf{z})_k = \frac{e^{z_k}}{\sum_j e^{z_j}}$) to form a probability distribution summing to $1$.
   - For binary classification, a single raw score passes through the **Sigmoid** function, giving **Binary Cross-Entropy (BCE)**.
   - When the model assigns probability $p_{\text{true}} \in (0, 1]$ to the true class, single-sample cross-entropy reduces to:
     $$
     \mathcal{L}_{\text{CE}} = -\log(p_{\text{true}})
     $$
     Using natural logarithms: confident correct predictions ($p_{\text{true}} = 0.99$) incur $-\ln(0.99) \approx 0.01$, uniform $50/50$ guessing incurs $-\ln(0.50) = \ln 2 \approx 0.693$, and confident errors ($p_{\text{true}} = 0.01$) incur $-\ln(0.01) \approx 4.61$, diverging to $+\infty$ as $p_{\text{true}} \to 0$.

5. **Focal Loss:** Designed for **severely imbalanced datasets** (e.g., rare disease screening such as diabetes detection). Standard cross-entropy allows abundant easy majority-class examples to dominate aggregate gradients; Focal Loss dynamically down-weights well-classified examples to concentrate updates on hard, minority-class samples.

6. **Kullback–Leibler (KL) Divergence:** Quantifies divergence between continuous probability distributions rather than discrete single-label targets. It is foundational in generative models such as **Variational Autoencoders (VAEs)** (learning smooth latent distributions for sampling) and **knowledge distillation** (training a compact student network to match a larger teacher network's output distribution).

| Loss Function | Primary Task | Mathematical Behavior | Best Scenario / Trade-off |
| :--- | :--- | :--- | :--- |
| **MSE** | Continuous regression | Quadratic penalty on errors | Precision-critical regression; heavily penalizes large errors and outliers |
| **MAE** | Continuous regression | Linear penalty on errors | Robust to extreme outliers and noisy targets; non-differentiable at $0$ |
| **Huber Loss** | Continuous regression | Quadratic near $0$, linear for large errors | Smooth optimization near $0$ plus outlier robustness |
| **Cross-Entropy** | Binary / multi-class classification | Negative log-likelihood ($-\log p_{\text{true}}$) with Sigmoid / Softmax | Standard classification; severely penalizes confident mistakes |
| **Focal Loss** | Imbalanced classification | Dynamically down-weights easy examples | Rare-event / imbalanced classes (e.g., rare disease detection) |
| **KL Divergence** | Distribution matching | Divergence between continuous distributions | Generative models (VAEs) and knowledge distillation |

![[dl_w01_loss_functions_comparison.webp]]

### A Four-Step Framework for Selecting a Loss Function

1. **Define the Core Task:** Identify regression, classification, or ranking.
2. **Audit the Dataset:** Check for severe class imbalance, label noise, or extreme outliers.
3. **Shortlist and Match:** Select the aligned objective (MSE, MAE, Huber, Cross-Entropy, Focal Loss, or KL Divergence).
4. **Monitor Training Curves:** Inspect training and validation loss trajectories for stable convergence.

Once the objective defines the loss surface, high-dimensional geometry dictates how optimizers navigate it.

## Navigating High-Dimensional Loss Landscapes

High-dimensional loss surfaces $\mathcal{L}(\theta)$ present five characteristic structures:

- **Global Minima:** Lowest overall cost across parameter space.
- **Local Minima:** Basin where all local directions curve upward, which can trap momentum-free methods.
- **Flat Plateaus:** Near-zero gradient regions where optimization stalls.
- **Saddle Points:** Stationary points ($\nabla_{\theta}\mathcal{L} = \mathbf{0}$) with mixed curvature—upward along some eigen-directions and downward along others. In high-dimensional networks ($P \sim 10^6+$), **saddle points—not local minima—dominate** because a true local minimum requires all $P$ Hessian eigenvalues to be simultaneously positive, whereas a single negative curvature direction provides an escape path.
- **Data Noise:** Measurement errors and mislabeled samples perturb the empirical loss surface, introducing gradient variance.

### Beyond First-Order Gradients: Curvature and the Hessian

First-order gradients $\nabla_{\theta}\mathcal{L}$ specify local slope without capturing surface **curvature**, which is encoded by the $P \times P$ **Hessian matrix** $\mathbf{H}_{ij} = \frac{\partial^2 \mathcal{L}}{\partial w_i \partial w_j}$. Forming $\mathbf{H}$ explicitly is intractable for large networks ($P = 10^6 \implies 10^{12}$ entries). Adaptive optimizers such as **Adam** approximate diagonal curvature scaling cheaply via running squared gradients while using momentum to traverse plateaus, damp ravine oscillations, and escape saddle points without computing second-order derivatives.

## Regularization as Loss Landscape Modification

Regularization alters the optimization landscape directly so simpler parameter configurations sit in lower-cost basins:

- **$L_2$ Regularization (Ridge):** Adds $\lambda \sum_j w_j^2$ ($\lambda > 0$) to the cost, smoothing sharp curvature and shrinking weights uniformly to prevent single-feature over-reliance.
- **$L_1$ Regularization (Lasso):** Adds $\lambda \sum_j \lvert w_j \rvert$ to the cost, creating coordinate-axis corners that drive uninformative weights to exact $0$ and yield **sparse** models.

> [!warning] Overloaded / Related Term: "$L_2$ Regularization" vs. "Weight Decay"
> Frameworks such as PyTorch often label $L_2$ regularization as **weight decay** because differentiating $\frac{\lambda}{2} w^2$ in plain SGD adds a $-\eta \lambda w$ shrinkage term at every update. While equivalent under vanilla SGD, adaptive optimizers like Adam rescale gradients per parameter, decoupling loss-level $L_2$ penalties from decoupled weight decay.

Combining $L_1$/$L_2$ penalties with **Dropout** ($20\%$–$50\%$), **Data Augmentation**, and **Batch Normalization** improves generalization; additionally, Batch Normalization's smoothing of the optimization landscape permits substantially larger learning rates without divergence.

Next, Section 1.3 grounds these layers and updates in exact matrix dimensions, parameter counts, and GPU hardware physics.

---

# 1.3 Neural Network Architecture, Parameter Counting, and Efficiency

Every forward pass, gradient step, and optimizer state maps to dense linear algebra executed on memory-constrained silicon. Designing efficient architectures requires exact parameter/memory accounting and an understanding of hardware compute vs. bandwidth limits.

## Fully Connected (Linear) Layers

A **fully connected (linear) layer** (or **dense layer**) connects every input coordinate to every output neuron, generalizing an affine transformation followed by an element-wise non-linearity $f$:

> [!abstract] Definition: Fully Connected (Linear) Layer
> Given an input column vector $\mathbf{x} \in \mathbb{R}^{n \times 1}$, a fully connected layer with $m$ output neurons applies a weight matrix $\mathbf{W} \in \mathbb{R}^{m \times n}$, adds a bias vector $\mathbf{b} \in \mathbb{R}^{m \times 1}$, and passes the result through an activation function $f$:
> $$
> \mathbf{y} = f(\mathbf{W}\mathbf{x} + \mathbf{b})
> $$

Here $\mathbf{x}$ is the $n$-dimensional input, $\mathbf{W}$ stores pairwise connection weights, $\mathbf{b}$ provides per-neuron bias shifts, $f(\cdot)$ is applied element-wise, and $\mathbf{y} \in \mathbb{R}^{m \times 1}$ holds the layer's output activations.

### Weight Matrix Geometry

- **Columns ($n$):** Index the $n$ input signals.
- **Rows ($m$):** Index the $m$ output neurons; row $i$ contains the $n$ weights feeding neuron $i$.
- **Bias Vector ($\mathbf{b} \in \mathbb{R}^{m \times 1}$):** Adds one independent scalar offset per output neuron.

## Manual Parameter Counting and Memory Footprint

Tracking learnable parameters prevents silent memory exhaustion and bounds **model complexity** (mitigating overfitting). For a linear layer mapping $n$ inputs to $m$ outputs, $\mathbf{W}$ holds $m \cdot n$ weights and $\mathbf{b}$ holds $m$ biases:

$$
\text{Total Parameters} = m \cdot n + m = m(n + 1)
$$

For example, $n = 4 \to m = 3$ requires $3(4 + 1) = 15$ parameters, whereas $n = 1,000 \to m = 1,000$ requires $1,000 \times 1,001 = 1,001,000$ parameters.

> [!example] Example: Counting Parameters and Verifying Shapes of a Linear Layer
> Consider a fully connected linear layer that projects an input vector of dimension $n$ to an output vector of dimension $m$. Determine the exact dimensions of the weight matrix $\mathbf{W}$, the bias vector $\mathbf{b}$, and the output vector $\mathbf{y}$, and derive the total count of learnable parameters in the layer.

**Solution:**
Let $\mathbf{x} \in \mathbb{R}^{n \times 1}$. Because each of the $m$ output neurons connects to all $n$ inputs, $\mathbf{W} \in \mathbb{R}^{m \times n}$, and each output neuron receives one scalar bias, giving $\mathbf{b} \in \mathbb{R}^{m \times 1}$. Checking the affine transformation dimensions:

$$
\begin{aligned}
\text{shape}(\mathbf{W}\mathbf{x} + \mathbf{b}) &= (m \times n)(n \times 1) + (m \times 1) \\
&= (m \times 1)
\end{aligned}
$$

Hence $\mathbf{y} \in \mathbb{R}^{m \times 1}$. Summing the $m \cdot n$ entries in $\mathbf{W}$ and $m$ entries in $\mathbf{b}$ gives:

$$
\text{Total Parameters} = m \cdot n + m = m(n + 1)
$$

This count directly determines the layer's parameter memory footprint. $\blacksquare$

> [!note] Total Training Memory Footprint
> Training memory exceeds parameter storage alone: GPUs must also hold **activation memory** (cached forward-pass intermediate tensors required by backpropagation) and **optimizer states** (e.g., Adam maintains both first- and second-moment buffers per parameter, tripling parameter state memory).

## Matrix Operations in Forward Pass, Backpropagation, and GEMMs

During training, $B$ samples are packed into a mini-batch matrix $\mathbf{X} \in \mathbb{R}^{n \times B}$. The forward pass computes $\mathbf{W}\mathbf{X} + \mathbf{b}$, where $\mathbf{W}\mathbf{X} \in \mathbb{R}^{m \times B}$ and $\mathbf{b} \in \mathbb{R}^{m \times 1}$ is added across all $B$ columns via **broadcasting** without physical duplication. During backpropagation, incoming output error gradients of dimension $m$ map back to $n$-dimensional input gradients via multiplication by the transpose $\mathbf{W}^T \in \mathbb{R}^{n \times m}$.

### Hardware Intuition: Why GEMMs Matter

Dense matrix–matrix multiplications execute as **General Matrix Multiplications (GEMMs)**, the primary compute primitive optimized on GPUs:

- **Wider Layers:** Larger dimensions expose greater multiply–add parallelism and improve hardware utilization.
- **Batch Size:** Controls matrix **tiling**—partitioning matrices into sub-blocks sized to fit in fast on-chip memory adjacent to compute cores.
- **Contiguous Memory Layouts:** Sequential storage enables **coalesced memory reads**, letting parallel GPU threads fetch wide data blocks in single memory transactions.

## The Efficiency Crisis and Processor Architectures (CPUs vs. GPUs)

Transistor scaling has slowed relative to exponential model growth, and **data movement—not arithmetic—dominates energy and latency**. Fetching tensors from external **High Bandwidth Memory (HBM)** to arithmetic cores consumes orders of magnitude more energy and time than the floating-point operations themselves. High data-rate systems illustrate the thermal pressure: an autonomous vehicle prototype generating $\sim 6\text{ GB}$ of sensor data every $30\text{ s}$ requires liquid cooling to dissipate compute heat.

### CPUs vs. GPUs

Processor choice reflects the trade-off between **latency** (time to complete a single task) and **throughput** (total tasks completed per unit time):

| Characteristic | Central Processing Unit (CPU) | Graphics Processing Unit (GPU) |
| :--- | :--- | :--- |
| **Core Architecture** | A few highly complex cores | Thousands of simpler, specialized cores |
| **Execution Strengths** | Intricate sequential logic, branching decisions, complex control flow | Massive data parallelism (millions of simultaneous matrix operations) |
| **Optimization Target** | **Low latency** on sequential / interactive tasks | **High throughput** on parallel matrix workloads |
| **Programming Note** | Runs traditional sequential code natively | Requires specialized software/kernels to convert operations for parallel execution |

GPUs execute parallel tensor workloads via specialized routines called **kernels** (such as CUDA GEMM libraries invoked by PyTorch), outperforming CPUs by orders of magnitude on matrix-heavy deep learning workloads. Even on GPUs, however, peak compute is only realized when memory bandwidth keeps pace with arithmetic demand.

## The Roofline Model and the Memory Wall

> [!warning] Overloaded / Confusable Terms: "Memory Capacity" vs. "Memory Bandwidth"
> **Memory capacity** (e.g., $80\text{ GB}$) is total storage volume, whereas **memory bandwidth** (GB/s or TB/s) is the maximum data-transfer rate between memory and compute cores. A model can fit comfortably within capacity yet stall on insufficient bandwidth.

The **Roofline Model** relates achieved throughput (in **FLOPs/s**, where $1\text{ TFLOP} = 10^{12}$ Floating-Point Operations) to **arithmetic intensity**:

> [!abstract] Definition: Arithmetic Intensity
> **Arithmetic intensity** is the ratio of mathematical operations performed (FLOPs) to the bytes of data transferred from memory:
> $$
> \text{Arithmetic Intensity} = \frac{\text{Total Mathematical Operations}}{\text{Total Bytes Transferred}}
> $$

Element-wise vector addition has very low arithmetic intensity (two loads per FLOP), whereas multiplying two $1,000 \times 1,000$ matrices loads $2 \times 10^6$ scalars to perform $2 \times 10^9$ multiply–add operations via $1,000\times$ data reuse (high arithmetic intensity).

Workloads fall into two Roofline regimes:

1. **Memory-Bound Regime (Diagonal Slope — "The Memory Wall"):** Low arithmetic intensity leaves cores starved waiting on memory bandwidth. Higher peak FLOP hardware yields zero speedup without better data reuse in fast on-chip **registers** and **caches**.
2. **Compute-Bound Regime (Flat Horizontal Ceiling):** High arithmetic intensity saturates arithmetic units, achieving peak hardware efficiency.

Execution runtime is bounded by the slower of compute and memory transfer:

$$
\text{Runtime} = \max\left(\frac{\text{Total Compute}}{\text{Peak Compute}},\; \frac{\text{Total Data Movement}}{\text{Peak Bandwidth}}\right)
$$

where the first ratio reflects compute-limited time and the second reflects bandwidth-limited transfer time.

> [!warning] Peak TFLOPs Can Be Deceptive
> Advertised peak TFLOPs represent only the horizontal Roofline ceiling. Without sufficient cache/register data reuse, runtime remains bottlenecked at $\frac{\text{Total Data Movement}}{\text{Peak Bandwidth}}$ regardless of raw arithmetic capacity.

![[dl_w01_roofline_model.webp]]

## Hardware Acceleration and Software Optimization Strategies

Overcoming the memory wall requires **symbiotic co-design** across specialized accelerators and memory-aware software.

### Domain-Specific Hardware Accelerators

- **NVIDIA Tensor Cores:** Execute matrix–matrix multiply–accumulate primitives in a single clock cycle. Chips such as the **NVIDIA A100** achieve hundreds of TFLOPs via **mixed-precision** arithmetic—computing heavy GEMMs in $16$-bit floating point (halving memory traffic and accelerating throughput) while retaining $32$-bit master parameters for numerical stability.
- **Google TPUs and Systolic Arrays:** **Tensor Processing Units (TPUs)** arrange processing elements in a 2D **systolic array** where operands and partial sums flow rhythmically from neighbor to neighbor on chip, minimizing repeated round-trips to external memory.

### Software-Level Optimization Strategies

1. **Quantization:** Converts $32$-bit floating-point weights ($4\text{ bytes}$) into compact $8$-bit integers ($1\text{ byte}$, cutting memory footprint and bandwidth traffic by $4\times$) or $4$-bit formats ($0.5\text{ bytes}$) to accelerate inference.
2. **Batching:** Processes $B$ inputs simultaneously against a shared weight matrix $\mathbf{W}$. Amortizing the fixed memory transfer of $\mathbf{W}$ across $B$ samples raises arithmetic intensity up the Roofline slope toward the compute-bound ceiling.
3. **Kernel Fusion:** Fuses consecutive operations (e.g., $\text{ReLU}(\mathbf{W}\mathbf{x} + \mathbf{b})$) into a single GPU kernel, keeping intermediate tensors in on-chip registers rather than writing and re-reading them from external HBM.

Section 1.4 now translates these mathematical, optimization, and systems principles into an end-to-end PyTorch classification pipeline.

---

# 1.4 Experiential Learning: Customer Churn Prediction Using PyTorch

This lab implements an end-to-end **Telecom Customer Churn Prediction** classifier in **PyTorch** using the Kaggle *Telco Customer Churn* dataset (`WA_Fn-UseC_-Telco-Customer-Churn.csv`, hosted on AWS SageMaker / Amazon S3), following the canonical lifecycle:

$$
\text{Dataset} \longrightarrow \text{Preprocessing} \longrightarrow \text{Neural Network} \longrightarrow \text{Forward Pass} \longrightarrow \text{Loss} \longrightarrow \text{Backpropagation} \longrightarrow \text{Optimizer} \longrightarrow \text{Training} \longrightarrow \text{Evaluation}
$$

## Problem Framing with the STAR Method

- **Situation:** Predict whether a telecom customer will churn based on $19$ account and service attributes (e.g., tenure, monthly charges, total charges, contract type, internet service, payment method).
- **Task:** Build, train, evaluate, and benchmark a binary classifier in PyTorch addressing six engineering questions:
  1. How to prepare a real-world tabular dataset for PyTorch?
  2. How to define a feed-forward network in PyTorch?
  3. How the PyTorch training loop executes forward passes, loss computation, and backpropagation?
  4. Which loss function matches binary classification?
  5. How **SGD**, **Adam**, and **RMSprop** compare under controlled conditions?
  6. Which optimizer yields the strongest test performance?
- **Action:** Clean and encode features, perform a stratified split and leakage-free standardization, build `ChurnNetwork`, train with `BCEWithLogitsLoss`, and benchmark SGD, Adam, and RMSprop under identical initializations and hyperparameters.
- **Result:** Compare loss trajectories, test accuracy, precision, recall, $F_1$, and confusion matrices, then diagnose class imbalance, low minority recall, and overfitting risk.

## Data Inspection and Preprocessing Pipeline

Setting PyTorch and NumPy random seeds (`42`) ensures reproducible weight initialization and splitting, while `torch.device('cuda' if torch.cuda.is_available() else 'cpu')` dynamically selects GPU (`cuda`) or falls back to `cpu` (this lab executed on `cpu`). The raw CSV has shape $(7,043, 21)$:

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

Initial inspection reveals two critical data traits:
- **Class Imbalance:** $5,174$ ($73.46\%$) `No` (retained) vs. $1,869$ ($26.54\%$) `Yes` (churned); a trivial majority-class classifier already achieves $\approx 73.5\%$ accuracy.
- **Hidden Missing Values in String Columns:** `df.isna().sum()` reports zero nulls, yet `TotalCharges` is stored as text due to $11$ blank-string rows.

### Data Cleaning, Encoding, and Feature Scaling

Gradient descent is sensitive to unscaled feature ranges (e.g., `TotalCharges` in $[0, 8000]$ vs. binary indicators in $\{0, 1\}$, creating steep ravines). The preprocessing pipeline executes five steps:

1. **Drop Identifiers:** Remove `customerID` to prevent memorization of non-predictive keys.
2. **Coerce String Numerics & Drop Invalid Rows:** Apply `pd.to_numeric(..., errors='coerce')` on `TotalCharges` and drop the $11$ resulting `NaN` rows, leaving $7,032$ clean records.
3. **Encode Target & Categoricals:** Map `Churn` (`Yes`/`No` $\to 1/0$) and apply **one-hot encoding** (`pd.get_dummies(..., drop_first=True, dtype=float)`) to avoid perfect **multicollinearity** (exact linear redundancy among dummy columns), yielding $30$ features of shape $(7,032, 30)$.
4. **Stratified Split & Leakage-Free Scaling:** Perform an $80\% / 20\%$ split with `stratify=y` ($5,625$ train, $1,407$ test, preserving the $\approx 73.4\% / 26.6\%$ ratio). Fit `StandardScaler` exclusively on `X_train` (`.fit_transform()`) and apply `.transform()` to `X_test` to prevent **data leakage**.
5. **PyTorch Tensor Conversion:** Cast to `torch.float32` (matching default layer weights), transfer to `device`, and reshape targets via `.view(-1, 1)` from `(5625,)` to `(5625, 1)` to match single-logit network outputs without broadcasting bugs.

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

We define a three-layer feed-forward **Multi-Layer Perceptron (MLP)** subclassing `nn.Module`, chaining `nn.Linear` and `nn.ReLU` inside `nn.Sequential`:

$$
\mathbb{R}^{30} \xrightarrow{\text{Linear}(30, 32)} \text{ReLU} \xrightarrow{\text{Linear}(32, 16)} \text{ReLU} \xrightarrow{\text{Linear}(16, 1)} \text{Logit } z \in \mathbb{R}
$$

Batching samples along axis $0$ transforms `X_train` sequentially: $(5625, 30) \to (5625, 32) \to (5625, 16) \to (5625, 1)$.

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

Applying the parameter-counting formula $m(n + 1)$ per layer gives $1,537$ total learnable parameters:

| Layer | Transformation | Activation | Weight Matrix Shape | Bias Shape | Learnable Parameters |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **Hidden Layer 1** | `nn.Linear(30, 32)` | `ReLU` | $32 \times 30$ | $32$ | $30 \times 32 + 32 = 992$ |
| **Hidden Layer 2** | `nn.Linear(32, 16)` | `ReLU` | $16 \times 32$ | $16$ | $32 \times 16 + 16 = 528$ |
| **Output Layer** | `nn.Linear(16, 1)` | None (Raw Logit) | $1 \times 16$ | $1$ | $16 \times 1 + 1 = 17$ |
| **Total** | — | — | — | — | **$1,537$** |

> [!warning] Overloaded / Subtle Distinction: "Logit" vs. "Probability"
> A **logit** $z \in (-\infty, +\infty)$ is the unbounded log-odds score $\ln\frac{p}{1-p}$ emitted by the final linear layer ($z = 0 \iff p = 0.5$). Converting logits to probabilities in $(0, 1)$ requires applying `torch.sigmoid(z)`.

> [!note] Why `BCEWithLogitsLoss` Instead of `Sigmoid` + `BCELoss`?
> Omitting `nn.Sigmoid()` and using `nn.BCEWithLogitsLoss()` fuses Sigmoid and Binary Cross-Entropy via the **log-sum-exp trick**, preventing numerical underflow and $\log(0)$ overflow for extreme logits. At inference, `torch.sigmoid(logits)` recovers probabilities explicitly.

## Baseline PyTorch Training Loop and Evaluation (Adam)

Training runs for $50$ epochs with `optim.Adam(model.parameters(), lr=0.001)` using **full-batch** updates over all $5,625$ training rows ($1$ update per epoch):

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

Key PyTorch mechanics:
- `model.train()` activates training-mode behavior (e.g., Dropout/BatchNorm).
- `optimizer.zero_grad()` clears `.grad` buffers before `loss.backward()`, because PyTorch accumulates gradients across backward calls by default.
- `loss.backward()` triggers reverse-mode **autograd**, and `optimizer.step()` updates all $1,537$ parameters in place.
- `loss.item()` extracts a plain Python float, detaching the autograd graph to prevent memory retention.

Observed training loss logs confirm monotonic convergence:

| Epoch | $10 / 50$ | $20 / 50$ | $30 / 50$ | $40 / 50$ | $50 / 50$ |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Training Loss (`BCEWithLogitsLoss`)** | $0.6586$ | $0.6140$ | $0.5662$ | $0.5197$ | $0.4835$ |

For test evaluation ($1,407$ samples), `model.eval()` sets inference mode and `with torch.no_grad():` disables autograd graph tracking. Thresholding `torch.sigmoid(logits)` at $0.5$ yields binary predictions evaluated via `scikit-learn` (after `.cpu().numpy()`):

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

Here **Precision** ($\frac{\text{TP}}{\text{TP}+\text{FP}}$) measures positive-prediction purity, **Recall** ($\frac{\text{TP}}{\text{TP}+\text{FN}}$) measures true-positive coverage, **$F_1$-Score** is their harmonic mean, and **Support** is true class count:

| Class / Average | Precision | Recall | $F_1$-Score | Support |
| :--- | :---: | :---: | :---: | :---: |
| **No Churn ($0$)** | $0.76$ | $0.97$ | $0.85$ | $1,033$ |
| **Churn ($1$)** | $0.68$ | **$0.16$** | **$0.26$** | $374$ |
| **Macro Avg** | $0.72$ | $0.57$ | $0.56$ | $1,407$ |
| **Weighted Avg** | $0.74$ | $0.76$ | $0.70$ | $1,407$ |
| **Overall Accuracy** | — | — | **$0.76$** ($75.69\%$) | $1,407$ |

Despite $75.69\%$ overall accuracy, minority-class churn recall is only $0.16$. We next benchmark **SGD**, **Adam**, and **RMSprop** under strictly controlled conditions.

## Controlled Optimizer Benchmark: SGD vs. Adam vs. RMSprop

> [!example] Example: Controlled Optimizer Benchmark on Customer Churn Prediction
> Using the preprocessed telecom churn dataset ($5,625$ training samples, $1,407$ test samples, $30$ standardized features), the same neural network architecture (`Linear(30, 32) -> ReLU -> Linear(32, 16) -> ReLU -> Linear(16, 1)`), `BCEWithLogitsLoss`, identical initial weights (`torch.manual_seed(42)`), full-batch updates for $50$ epochs, and a fixed learning rate of $\eta = 0.001$, implement a controlled benchmark comparing **SGD**, **Adam**, and **RMSprop** on final training loss, convergence trajectory, test accuracy, and the best model's confusion matrix.

**Solution:**
Resetting `torch.manual_seed(42)` inside `train_model()` immediately prior to instantiating `ChurnNetwork` guarantees identical initial coordinates on the loss landscape across all three optimizers:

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

Benchmark outputs:

| Optimizer | Learning Rate ($\eta$) | Epochs (Full-Batch) | Final Training Loss | Test Accuracy |
| :--- | :---: | :---: | :---: | :---: |
| **SGD** | $0.001$ | $50$ | $0.7178$ ($0.717783$) | $30.63\%$ ($0.306326$) |
| **Adam** | $0.001$ | $50$ | $0.5452$ ($0.545225$) | $73.42\%$ ($0.734186$) |
| **RMSprop** | $0.001$ | $50$ | **$0.4222$** ($0.422232$) | **$79.96\%$** ($0.799574$) |

> [!note] Why Did Adam Differ Between Step 8 ($75.69\%$) and Step 11 ($73.42\%$)?
> In Step 8, an earlier `ChurnNetwork(input_dim)` call in Step 6 had consumed PyTorch's RNG state after `torch.manual_seed(42)`, giving Step 8 a different weight initialization. Resetting `torch.manual_seed(42)` inside `train_model()` removes initialization variance across optimizers and demonstrates sensitivity to initial weights over short $50$-step runs.

**Convergence Curves and Confusion Matrix Evaluation:**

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

![[dl_w01_optimizer_convergence.webp]]

- **SGD ($0.7178$ loss, $30.63\%$ accuracy):** Without momentum or adaptive scaling, $\eta = 0.001$ over $50$ steps stalls near the uniform-guessing binary cross-entropy baseline ($-\ln(0.50) = \ln 2 \approx 0.693$).
- **Adam ($0.5452$ loss, $73.42\%$ accuracy):** Escapes the initial plateau via adaptive moment estimates, converging more conservatively than RMSprop within $50$ full-batch steps.
- **RMSprop ($0.4222$ loss, $79.96\%$ accuracy):** Rescales steps immediately using running squared gradients, descending monotonically to the lowest loss and highest accuracy.

Inspecting the confusion matrix (**True Negatives $\text{TN}$**, **False Positives $\text{FP}$**, **False Negatives $\text{FN}$**, **True Positives $\text{TP}$**) of the top-performing optimizer (`RMSprop`) on the $1,407$ test samples:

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

From these counts: **Churn Recall** $= \frac{\text{TP}}{\text{TP} + \text{FN}} = \frac{212}{374} = 56.68\%$, **Churn Precision** $= \frac{\text{TP}}{\text{TP} + \text{FP}} = \frac{212}{212 + 120} = 63.86\%$, and **Overall Accuracy** $= \frac{913 + 212}{1,407} = 79.96\%$, though $162$ churners remain false negatives. Controlled experiments holding architecture, seed, and $\eta$ fixed show that optimizer ranking depends on the specific loss landscape, batching regime, and budget. $\blacksquare$

> [!note] Dynamic Execution and Reproducibility Caveat
> Exact test accuracy and final training loss vary with preprocessing choices, RNG state, PyTorch version, and hardware (`cpu` vs. `cuda`), and should be evaluated dynamically rather than hard-coded.

## Diagnosing Low Recall, Class Imbalance, and Overfitting

Three factors explain why the baseline Adam model achieved only $16\%$ churn recall and why even RMSprop misses $162$ of $374$ churners:

1. **Class Imbalance ($73.46\%$ No Churn vs. $26.54\%$ Churn):** Under unweighted `BCEWithLogitsLoss()` and a $0.5$ threshold, majority-class samples dominate the gradient, biasing probabilities downward and depressing minority recall.
2. **Small Dataset Size and Overfitting Risk:** With $5,625$ training rows, an unregularized MLP can overfit noise rather than subtle minority-class signals.
3. **Unoptimized Hyperparameters and Full-Batch Training:** Executing only $50$ total gradient updates with fixed $\eta = 0.001$, no mini-batch `DataLoader` (which shuffles and slices data into mini-batches for multiple updates per epoch and helpful gradient noise), no learning rate schedule, no Dropout/$L_2$ weight decay, and no imbalance-aware weighting leaves substantial headroom.

Actionable improvements include mini-batch `DataLoader` training, per-optimizer hyperparameter tuning (e.g., momentum and higher $\eta$ for SGD), `pos_weight` in `BCEWithLogitsLoss` (upweighting missed positives) or **Focal Loss**, **decision-threshold tuning** below $0.5$, Dropout/$L_2$ regularization with early stopping, and tracking class-level precision, recall, $F_1$, and confusion matrices.

Finally, observe why a fully connected MLP succeeds on this tabular dataset: $30$ flat columns carry no spatial geometry, keeping `ChurnNetwork` at $1,537$ parameters. Feeding a raw $224 \times 224 \times 3$ RGB image ($150,528$ values) into a dense layer destroys 2D spatial topology upon flattening and explodes to over $150\text{ million}$ parameters in a single $1,000$-unit hidden layer. Preserving spatial geometry with tractable parameter counts motivates **Week 2: Convolutional Neural Networks (CNNs)**.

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
- Formulate a neural network as a parameterized mathematical function $f_{\theta}$, identifying the structural components that provide its expressive power.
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
- Define backpropagation and analyze the computational complexity advantage of reverse-mode gradient computation over parameter-by-parameter perturbation.

### Gradient Descent and the Loss Landscape

**Loss Landscape and Parameter Updates**
- Define the loss landscape and state the gradient descent weight update rule, interpreting each symbol and justifying the sign of the update.

### The Vanishing Gradient Problem and Stability Solutions

**Cause and Mitigation of Vanishing Gradients**
- Explain the mathematical mechanism behind the vanishing gradient problem during backpropagation through deep networks.
- Analyze how saturating activation functions affect gradient propagation across stacked layers.
- Describe and justify the three primary architectural stability solutions used to combat vanishing gradients.

### Activation Functions

**Role and Comparison of Activation Functions**
- Prove why non-linear activation functions are mathematically indispensable in multi-layer neural networks, and distinguish between an activation function and a layer's activations.
- Compare Sigmoid, Tanh, ReLU, and Leaky ReLU / ELU in terms of output range, gradient behavior, strengths, and limitations (including zero-centering, saturation, and dead neurons).

### Overfitting, Generalization, and Regularization Overview

**Generalization, Overfitting Diagnostics, and Core Regularizers**
- Distinguish between training, validation, and test sets; contrast memorization with generalization; and define overfitting.
- List the diagnostic warning signs that indicate a model is overfitting.
- Explain the mechanisms of Dropout, $L_1$/$L_2$ regularization, early stopping, and data augmentation.

## 1.2 Optimisation and Cost Functions

### Parameters vs. Hyperparameters

**Distinction and Relationship**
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
- Explain why mini-batch gradient descent is called "stochastic" and analyze where vanilla SGD struggles on anisotropic terrain (such as steep ravines and plateaus).
- Explain the mechanisms, strengths, and typical use cases of SGD, SGD with Momentum, RMSProp, and Adam.
- Compare how momentum and adaptive per-parameter scaling address different terrain geometries.

### Loss Functions vs. Cost Functions

**Terminological Distinction**
- Distinguish between a loss function and a cost function.

### Regression and Classification Loss Functions

**Regression Losses**
- State the formulation of MSE, translate each symbol, explain the mathematical properties of squaring errors, and analyze its behavior in the presence of outliers.
- State the formulation of MAE and compare its outlier sensitivity and differentiability properties against MSE.
- Explain how Huber loss bridges the properties of MSE and MAE.

**Classification and Distribution Losses**
- Explain Cross-Entropy loss mathematically, including its activation pairings (Sigmoid vs. Softmax) for binary and multi-class classification and its behavior under confident errors.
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
