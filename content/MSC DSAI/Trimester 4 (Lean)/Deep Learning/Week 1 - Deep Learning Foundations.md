> [!info] Beginner-Friendly Lean Notes
> **What This Week Answers:** How does a neural network learn patterns automatically from raw data, tune its own weights using math, run efficiently on GPU hardware, and get built from scratch in PyTorch?
> **Read Time:** ~10 min | **Full Detailed Notes:** [Open Original Note](<../../Trimester 4/Deep Learning/Week 1 - Deep Learning Foundations.md>)

# The Big Picture: Teaching Computers to Learn Features on Their Own

In traditional machine learning, humans do the heavy detective work first—hand-crafting neat spreadsheet columns (like "average monthly spend" or "number of edges") before a simple algorithm fits a rule on top. That breaks down completely on messy, real-world inputs like photos, audio clips, and free-form text. **Deep learning** flips the script: feed raw numbers straight into stacked layers of simple math units, and let the network discover its own useful patterns automatically.

Week 1 builds the entire foundation in four clear steps: **how neural networks learn and avoid training collapse** (`1.1`) → **how optimizers, loss functions, and regularization guide learning across tricky terrain** (`1.2`) → **how layers turn into matrix math running on CPUs and GPUs** (`1.3`) → **building and benchmarking a real PyTorch churn classifier** (`1.4`).

```mermaid
flowchart LR
    A["1.1 Network Anatomy & Backprop"] --> B["1.2 Loss, Optimizers & Regularization"]
    B --> C["1.3 Matrix Math & GPU Roofline"]
    C --> D["1.4 PyTorch Churn Lab"]
```

---

# 1.1 Foundations of Deep Learning

## Traditional Machine Learning vs. Deep Learning

In classical ML, a **feature** (an explicitly measured attribute or column of data) must be designed manually by domain experts (**feature engineering**). This works great on clean **structured (tabular) data** (neat rows and columns), but hits **four major walls** on complex data:
1. **Fragility:** Hand-written rules shatter when lighting, camera angle, or background noise shifts.
2. **Unstructured data blind spot:** Raw pixels, audio waves, video, and raw text (**unstructured data**) have no standalone meaning per single number (one pixel intensity tells you nothing on its own).
3. **Manual bottleneck:** Designing and maintaining features by hand does not scale.
4. **Early plateau:** Accuracy hits a ceiling once fixed hand-crafted features cannot capture subtler patterns, no matter how much extra data you add.

**Deep learning** removes manual feature crafting. Data enters an **input layer**, passes through multiple **hidden layers** (middle processing stages whose intermediate values are learned automatically rather than labeled by humans), and exits an **output layer** (a number or class probability vector). Unlike traditional ML, deep models show **continuous scaling**—adding more data, **parameters** (learnable weights and biases), and **depth** (stacked layers) keeps improving performance, powering modern Generative AI and Agentic AI.

| Dimension | Traditional Machine Learning | Deep Learning |
| :--- | :--- | :--- |
| **Best Data Type** | Structured, tabular spreadsheets | Unstructured (images, audio, video, text) |
| **Feature Engineering** | Manual, domain-expert driven | Automatic via stacked layers |
| **Data Needed** | Works well on small datasets | Needs massive datasets |
| **Compute & Cost** | Fast, cheap, low hardware needs | Expensive, needs **GPUs** (Graphics Processing Units) |
| **Interpretability** | Easy to inspect and explain | Often an opaque **"black box"** |
| **Scaling Behavior** | Plateaus early | Scales continuously with data & size |

## Neural Networks as Math Functions & Representation Learning

A neural network is just one big adjustable math function $f_{\theta}(\text{Input}) \to \text{Output}$, where $\theta$ holds every learnable **weight** (how strongly a **neuron** [basic math unit] reacts to an input) and **bias** (an adjustable constant offset added per neuron): $z = \sum_i w_i x_i + b$, followed by a non-linear **activation function** (a curved bend that lets the network learn non-straight patterns). Data travels between layers as a **tensor** (a multi-dimensional number grid: 0-D scalar, 1-D vector, 2-D matrix, or 4-D RGB image batch).

> [!warning] Watch Out — Three Different Meanings of "Bias"!
> - **Neural network bias ($b$):** A learnable shift number added inside a layer (this week!).
> - **Statistical bias:** Systematic error from an overly simple model (**underfitting**).
> - **Social / dataset bias:** Skewed or unfair real-world training data.

**Why go deep instead of just wide?**
- **Universal Approximation Principle:** Theoretically, even *one* hidden layer with non-linear activations and enough **width** (neurons side by side) can approximate almost any continuous pattern.
- **Why depth wins in practice:** A shallow, ultra-wide network can need *exponentially* many neurons to capture layered patterns. Stacking layers (**depth**) gives **hierarchical feature reuse**—early layers learn basic building blocks (like edges) once, and deeper layers share and recombine them into complex ideas (wheels, doors, faces).
- **Representation Learning:** Raw pixels sit in a messy **default representation** (the same dog in dim vs. bright light looks totally different mathematically). Stacked non-linear layers bend this space into a clean **semantic representation** grouped by *meaning*, forming a bottom-up hierarchy: **Early layers** (edges, corners, textures) $\to$ **Middle layers** (parts, curves) $\to$ **Deepest layers** (whole objects like faces or cars).
- **Across modalities & real life:** Vision uses spatial layers; text uses **RNNs** (Recurrent Neural Networks—reading word-by-word with memory) and **Transformers** (comparing all words simultaneously via attention). Real-world uses span **Computer Vision** (self-driving cars, tumors, defects), **NLP** (Natural Language Processing—ChatGPT, translation), **Audio** (Siri, transcription), **Healthcare** (drug discovery, AlphaFold protein folding), **Reinforcement Learning** (AlphaGo, robotics), and **Science** (climate, physics, genomics). The big software shift: instead of writing rigid `if/else` rules, engineers curate data and define differentiable goals so optimization writes the program!

## The 4-Step Training Loop, Backpropagation & Gradient Descent

Weights start out completely **random**, so early guesses are garbage. Training fixes them via a **4-step feedback loop** repeated until error stops dropping (**convergence**):
1. **Forward Pass:** Push inputs through every layer to produce a prediction $\hat{y} = f_{\theta}(\mathbf{x})$.
2. **Error Calculation:** A **loss function** compares $\hat{y}$ against the true answer (**ground truth** $y$) and gives one error score.
3. **Backpropagation:** Send error blame *backward* from output to input using the calculus **chain rule** to compute the **gradient** ($\nabla_{\theta}\mathcal{L}$—a sensitivity score telling each weight which way nudges loss up or down). By reusing saved forward-pass values, **backpropagation** computes gradients for all $P$ parameters in a single backward sweep ($O(P)$ time instead of testing each weight one by one in $O(P^2)$ time!).
4. **Weight Update:** An **optimizer** nudges every weight downhill on the **loss landscape** (an error terrain where lower elevation = better model):

$$
w_{\text{new}} = w_{\text{old}} - \eta \frac{\partial \mathcal{L}}{\partial w}
$$

Here $\eta > 0$ is the **learning rate** (step size). Why the minus sign? Because the gradient points *uphill*, so subtracting it walks *downhill*. *(Quick check: if $w_{\text{old}} = 2.0$, $\eta = 0.1$, and slope $= +4.0$, then $w_{\text{new}} = 2.0 - 0.1(4.0) = 1.6$; if slope $= -4.0$, $w_{\text{new}} = 2.4$.)*

## Vanishing Gradients & Activation Functions

> [!warning] The Vanishing Gradient Trap
> Backpropagation multiplies local layer derivatives together backward through the network. If each layer's derivative is below $1$—for example, $0.25$ across $10$ layers—the signal shrinks to $0.25^{10} \approx 9.5 \times 10^{-7}$! Early layers receive almost zero update and freeze. Classic **saturating** functions like **Sigmoid** ($\sigma(z) = \frac{1}{1+e^{-z}}$, max slope $0.25$, flattens near $0$ at extremes) trigger this badly.

**Three heroes that fixed vanishing gradients:**
1. **ReLU** (Rectified Linear Unit, $\max(0, z)$): Slope is cleanly **$1$** for all $z > 0$—no exponential shrinking!
2. **Batch Normalization:** Re-centers each mini-batch's layer outputs to mean $0$, variance $1$ (plus learnable scale/shift), keeping numbers out of flat danger zones.
3. **Skip (Residual) Connections:** Computes $\mathbf{y} = F(\mathbf{x}) + \mathbf{x}$, giving gradients a direct $+1$ highway straight past deep blocks.

**Why are non-linear activation functions mandatory?** Without them, stacking two linear layers ($\mathbf{W}_2(\mathbf{W}_1\mathbf{x}) = \mathbf{W}_{\text{eff}}\mathbf{x}$) collapses algebraically into *one* flat linear layer—making depth pointless! *(Watch the wording: an **activation function** is the math rule like ReLU; **activations** are the actual numerical outputs produced during a forward pass, which eat up GPU memory.)*

| Activation Function | Output Range | Main Strength | Main Catch |
| :--- | :--- | :--- | :--- |
| **Sigmoid** | $(0, 1)$ | Clean probability feel (binary outputs) | Saturates at extremes $\to$ vanishing gradients; not zero-centered (causes zigzag updates) |
| **Tanh** ($\tanh$) | $(-1, 1)$ | **Zero-centered** (more balanced updates than Sigmoid) | Still flattens at $\pm 1$ $\to$ vanishing gradients |
| **ReLU** | $[0, \infty)$ | Fast, slope $= 1$ for $z > 0$; default workhorse | **Dead neurons** (if $z \le 0$ permanently, output & gradient stay $0$ forever) |
| **Leaky ReLU / ELU** | $(-\infty, \infty)$ | Keeps a tiny slope ($\alpha z$ or smooth curve) for $z < 0$ $\to$ no dead neurons | Slightly more math/tuning than plain ReLU |

## Generalization, Overfitting & Core Regularization

The real goal is **generalization** (doing well on *unseen* data). Always split data into **training** (learns weights), **validation** (tunes choices during development), and a locked **test set** (final unbiased exam). **Overfitting** happens when a network memorizes training noise instead of true patterns—spotted when training accuracy rises while validation accuracy drops (or validation loss climbs upward while training loss falls).

**Four classic regularizers** (guardrails that stop memorization):
1. **Dropout:** Randomly turns off $20\%$–$50\%$ of hidden neurons during each training pass (all stay active at test time), forcing redundant backup paths instead of fragile teamwork.
2. **$L_1$ and $L_2$ Regularization:** Adds a penalty for overly large weights to keep models simpler.
3. **Early Stopping:** Checks validation error after every **epoch** (one full pass over the dataset) and stops once validation quits improving.
4. **Data Augmentation:** Creates realistic extra variations (flips, crops, mild noise) without changing true labels.

---

# 1.2 Optimization, Cost Functions & Loss Landscapes

## Parameters vs. Hyperparameters, Batches & Learning Rate

- **Parameters** (weights & biases): Learned *automatically* by the model during training.
- **Hyperparameters** (learning rate, batch size, epochs, dropout rate, layer sizes): External settings chosen by the *engineer* before training starts.

Rather than waiting for the entire dataset (**full-batch** = 1 update per epoch), we slice data into **mini-batches**. *(Example: $1{,}000$ samples with **batch size** $100$ gives $10$ mini-batches $\to$ $10$ weight updates [**steps/iterations**] = $1$ **epoch**.)*
- **Small batches:** Less memory, many updates per epoch, but noisier gradient estimates.
- **Large batches:** Smoother, lower-variance gradients, but eat more memory and make fewer updates per epoch.

**The Learning Rate ($\eta$) Goldilocks Problem:** Too low $\to$ painfully slow and stuck; too high $\to$ overshoots valleys, bounces wildly, or explodes to $\infty$; sweet spot $\to$ fast, smooth descent. **Three training stabilizers:** (1) **Learning Rate Decay** (shrink $\eta$ over time via step decay or $1/t$ so big early strides become gentle fine-tuning), (2) **Early Stopping**, and (3) **Data Shuffling** (reorder samples every epoch so batches stay fair and sequence order isn't memorized).

## Modern Optimizers: Navigating Steep Ravines

Plain **SGD** (Stochastic Gradient Descent—*stochastic* because each mini-batch is a noisy random estimate of the full gradient) bounces back and forth across steep canyon walls (**ravines**) and stalls on flat plateaus. Modern upgrades fix this:

| Optimizer | Plain-English Idea | Big Advantage | Best Use |
| :--- | :--- | :--- | :--- |
| **SGD** | Step straight opposite current mini-batch slope | Simple baseline | Easy terrain or hand-tuned schedules |
| **SGD + Momentum** | Keep a running **velocity** of past slopes | Opposite wall zigzags cancel out; steady valley direction speeds up & rolls past flats | Noisy landscapes & steep valleys |
| **RMSProp** | Track running average of **squared gradients** per weight; shrink steep steps, boost flat ones | Stops steep directions from overcorrecting | Shifting (**non-stationary**) tasks like RNNs |
| **Adam** | **Momentum + RMSProp** combined (tracks mean & squared gradients per weight) | Fast, smooth, needs very little hand-tuning | Go-to default for most deep learning |

## Loss vs. Cost & Choosing the Right Objective

A **loss function** scores error on *one single example*; a **cost function** averages those losses across the *whole batch or dataset* (the big objective the optimizer minimizes).

| Loss Function | Task | Math / Behavior | Best Scenario & Catch |
| :--- | :--- | :--- | :--- |
| **MSE** *(Mean Squared Error)* | Regression | $\frac{1}{N}\sum(y_i - \hat{y}_i)^2$ — squares error (10$\times$ error $\to$ 100$\times$ penalty) | Precision regression; **very sensitive to outliers** |
| **MAE** *(Mean Absolute Error)* | Regression | $\frac{1}{N}\sum\lvert y_i - \hat{y}_i\rvert$ — linear error penalty | Great with noisy outliers; **sharp corner at $0$** (non-differentiable $\to$ jitter near optimum) |
| **Huber Loss** | Regression | Quadratic (MSE) near $0$, linear (MAE) for huge errors | Smooth landing + outlier safety! |
| **Cross-Entropy** | Classification | $-\log(p_{\text{true}})$ using **Sigmoid** (binary **BCE**) or **Softmax** (multi-class) | Standard classifier loss; crushes confident mistakes ($50/50 \to 0.693$; $1\%$ on true class $\to 4.61$!) |
| **Focal Loss** | Imbalanced classification | Shrinks penalty on easy majority examples | Rare events (e.g., rare disease screening) so minority cases drive learning |
| **KL Divergence** | Distribution matching | Measures distance between two full probability curves | Generative **VAEs** (Variational Autoencoders) & **knowledge distillation** (small student copying big teacher) |

**4-Step Loss Picker:** `1. Define task (regression / classification / ranking)` $\to$ `2. Audit data (imbalance, noise, outliers)` $\to$ `3. Match loss` $\to$ `4. Watch train & validation curves`.

## High-Dimensional Landscapes, Curvature & Regularization

In a million-parameter loss landscape, you encounter **global minima** (best overall valley), **local minima** (trapped side valleys), **flat plateaus** (zero slope), **data noise** (bumpy jitter), and **saddle points** (flat points curving *up* in some directions and *down* in others—like a horse saddle).

> [!note] Golden Geometry Insight: Saddle Points Dominate!
> In $10^6+$ dimensions, **saddle points—NOT local minima—are the main trap**, because a true local minimum requires *all* million directions to curve upward at once! True curvature lives in the $P \times P$ **Hessian matrix** (second derivatives), which has $10^{12}$ entries for $1\text{M}$ weights—way too huge to compute. **Adam** sidesteps this by approximating curvature cheaply via squared gradients and rolling off saddles with momentum.

**How Regularization Reshapes the Terrain:**
- **$L_2$ Regularization (Ridge):** Adds $\lambda \sum w_j^2$—smooths sharp curves and shrinks all weights evenly so no single feature dominates. *(Watch out: PyTorch calls this **weight decay**; in plain SGD they are identical, but in Adam per-weight rescaling separates loss-level $L_2$ from decoupled weight decay.)*
- **$L_1$ Regularization (Lasso):** Adds $\lambda \sum \lvert w_j\rvert$—creates sharp axis corners that push useless weights to **exact $0$**, giving **sparse** (compact) models.
- **Batch Normalization** smooths the landscape so much that you can safely use noticeably larger learning rates.

---

# 1.3 Matrix Math, Parameter Counting & Hardware Efficiency

## Linear Layers & Exact Parameter Counting

A **fully connected (linear / dense) layer** connects every one of $n$ inputs to every one of $m$ outputs:

$$
\mathbf{y} = f(\mathbf{W}\mathbf{x} + \mathbf{b})
$$

Check the shapes: $\mathbf{x} \in \mathbb{R}^{n \times 1}$, weight matrix $\mathbf{W} \in \mathbb{R}^{m \times n}$ ($m$ rows for outputs, $n$ columns for inputs), bias $\mathbf{b} \in \mathbb{R}^{m \times 1}$, so $\mathbf{y} \in \mathbb{R}^{m \times 1}$. Counting weights ($m \cdot n$) plus biases ($m$) gives:

$$
\text{Total Parameters} = m \cdot n + m = m(n + 1)
$$

*(Examples: $n = 4 \to m = 3$ needs $3(4+1) = 15$ parameters; $1{,}000 \to 1{,}000$ needs $1{,}001{,}000$!)*

> [!note] GPU Training Memory $\neq$ Just Weight Storage!
> A GPU must simultaneously store **(1) model weights**, **(2) cached forward-pass activations** (saved for backprop), and **(3) optimizer states** (Adam stores two extra running averages per weight—**tripling** parameter state memory!).

In real training, $B$ samples pack into one matrix $\mathbf{X} \in \mathbb{R}^{n \times B}$. The forward pass computes $\mathbf{W}\mathbf{X} + \mathbf{b}$ (**broadcasting** $\mathbf{b}$ across all $B$ columns without copying it), and backpropagation passes gradients backward using the transpose $\mathbf{W}^T$. On GPUs, these big matrix products run as **GEMMs** (General Matrix Multiplications), sped up by wider layers (more parallelism), good batch sizes (**tiling** matrices into fast on-chip memory blocks), and **contiguous memory** (letting GPU threads grab wide chunks together via **coalesced reads**).

## The Efficiency Crisis, CPUs vs. GPUs & The Roofline Model

Modern AI faces a **Memory Wall**: moving tensors from external **HBM** (High Bandwidth Memory) to chip cores costs orders of magnitude more energy and time than doing the math itself! *(Real-world scale: a self-driving car prototype generating $\sim 6\text{ GB}$ of sensor data every $30\text{ s}$ needs liquid cooling just to shed compute heat.)*

| Feature | CPU *(Central Processing Unit)* | GPU *(Graphics Processing Unit)* |
| :--- | :--- | :--- |
| **Cores** | A few very complex, smart cores | Thousands of simpler parallel cores |
| **Best At** | Step-by-step logic, branching decisions | Millions of simultaneous matrix operations |
| **Goal** | **Low latency** (finish one task fast) | **High throughput** (finish huge batches together) |
| **Software** | Runs regular code directly | Uses specialized parallel **kernels** (e.g., CUDA GEMMs) |

> [!warning] Memory Capacity vs. Memory Bandwidth — And Why "Peak TFLOPs" Misleads!
> **Capacity** (e.g., $80\text{ GB}$) is how much fits in storage; **bandwidth** (GB/s) is how fast data travels to math cores. A model can fit in memory easily and still crawl!

The **Roofline Model** links real speed (**FLOPs/s**, where $1\text{ TFLOP} = 10^{12}$ math operations) to **Arithmetic Intensity** (math done per byte moved):

$$
\text{Arithmetic Intensity} = \frac{\text{Total Math Operations (FLOPs)}}{\text{Total Bytes Transferred}}, \qquad \text{Runtime} = \max\left(\frac{\text{Total Compute}}{\text{Peak Compute}},\; \frac{\text{Total Data Movement}}{\text{Peak Bandwidth}}\right)
$$

- **Memory-Bound (diagonal slope — "The Memory Wall"):** Low arithmetic intensity (like simple vector addition) leaves cores sitting idle waiting for data. Faster peak TFLOPs give **zero speedup** unless you reuse data inside fast on-chip **registers/caches**!
- **Compute-Bound (flat ceiling):** High arithmetic intensity (like $1{,}000 \times 1{,}000$ matrix multiplication reusing numbers $1{,}000\times$) keeps cores fully busy.

**Hardware + Software Co-Design Fixes:**
- **NVIDIA Tensor Cores** (e.g., A100): Single-cycle matrix blocks using **mixed-precision** ($16$-bit math halves memory traffic while $32$-bit master weights keep stability).
- **Google TPUs** (Tensor Processing Units): 2D **systolic arrays** pass numbers directly neighbor-to-neighbor on chip, slashing trips to external memory.
- **Software tricks:** **Quantization** (shrinking $32$-bit weights to $8$-bit integers [$4\times$ less memory/traffic] or $4$-bit), **Batching** (reusing one loaded $\mathbf{W}$ across $B$ inputs to climb the Roofline), and **Kernel Fusion** (combining `Linear + ReLU` in one pass so intermediate values stay on chip).

---

# 1.4 PyTorch Lab: Customer Churn Prediction

Using the **STAR method** (Situation, Task, Action, Result), this lab builds a binary classifier on the Kaggle *Telco Customer Churn* CSV ($7{,}043$ customers, $19$ attributes). Inspection catches two classic real-world traps: **class imbalance** ($73.46\%$ `No` vs. $26.54\%$ `Yes`—so predicting "No" always already scores $73.5\%$!) and **hidden text blanks** ($11$ empty spaces inside `TotalCharges`).

**5-Step Cleaning Pipeline:** (1) Drop `customerID` (no memorization), (2) coerce `TotalCharges` to numeric and drop the $11$ bad rows ($7{,}032$ left), (3) map `Churn` to $1/0$ and **one-hot encode** categories with `drop_first=True` (avoids redundant **multicollinearity** $\to 30$ features), (4) **stratified** $80/20$ split ($5{,}625$ train / $1{,}407$ test) and fit `StandardScaler` **only on train** to prevent **data leakage**, (5) convert to `float32` tensors on `device` (`cpu`/`cuda`) and reshape `y` via `.view(-1, 1)`.

**Model (`ChurnNetwork` — a 3-layer MLP [Multi-Layer Perceptron]):**
`Linear(30, 32) -> ReLU -> Linear(32, 16) -> ReLU -> Linear(16, 1)`
- Total learnable parameters: $(30\times 32 + 32) + (32\times 16 + 16) + (16\times 1 + 1) = 992 + 528 + 17 = \mathbf{1{,}537}$.
- **Why `BCEWithLogitsLoss()` instead of `Sigmoid` + `BCELoss`?** The final layer outputs a raw **logit** (unbounded log-odds score $z \in (-\infty, +\infty)$ where $z = 0 \iff p = 0.5$). `BCEWithLogitsLoss()` fuses Sigmoid + BCE internally using the **log-sum-exp trick** so extreme values never cause $\log(0)$ crashes; at test time we call `torch.sigmoid(logits)`.

**The Canonical PyTorch Loop:** `model.train()` $\to$ forward pass $\to$ loss $\to$ `optimizer.zero_grad()` *(mandatory because PyTorch adds new gradients onto old ones by default!)* $\to$ `loss.backward()` $\to$ `optimizer.step()` $\to$ `loss.item()` *(detaches graph to save RAM)*. At test time: `model.eval()` + `with torch.no_grad():`.

## Controlled Optimizer Benchmark (50 Full-Batch Epochs, $\eta = 0.001$)

Resetting `torch.manual_seed(42)` right before creating each model gives every optimizer the exact same starting point *(note: an earlier un-reset baseline Adam run got $75.69\%$ accuracy with only $16\%$ churn recall because prior random calls shifted its starting weights!)*:

| Optimizer | Final Train Loss | Test Accuracy | Plain-English Diagnosis |
| :--- | :---: | :---: | :--- |
| **SGD** | $0.7178$ | $30.63\%$ | Barely moved—stuck near random $50/50$ guessing ($\ln 2 \approx 0.693$)! |
| **Adam** | $0.5452$ | $73.42\%$ | Escaped the flat start, progressing steadily but conservatively in $50$ steps. |
| **RMSprop** | **$0.4222$** | **$79.96\%$** | Rescaled steep/flat features immediately—best loss & accuracy! |

**Best Model (`RMSprop`) Confusion Matrix ($1{,}407$ test customers):** $913$ True Negatives, $120$ False Positives, $162$ False Negatives (missed churners!), $212$ True Positives $\implies$ Churn **Recall** $= \frac{212}{374} = 56.68\%$, **Precision** $= \frac{212}{332} = 63.86\%$.

**Why was minority churn recall still weak (and how to fix it)?** (1) **Class imbalance** ($73.5\%$ vs. $26.5\%$) lets `No Churn` dominate gradients, (2) **small dataset ($5{,}625$ rows)** risks overfitting without regularizers, and (3) **full-batch training** did only $50$ total updates. **Fixes:** Use mini-batch `DataLoader`, upweight positives via `pos_weight` or **Focal Loss**, lower the decision threshold below $0.5$, and add Dropout/$L_2$/early stopping.

*(Bridge to Week 2: A dense MLP worked here because $30$ flat columns take only $1{,}537$ weights—but feeding a $224 \times 224 \times 3$ photo into a dense layer destroys 2D pixel layout and explodes past $150\text{ million}$ weights in Layer 1 alone!)*

---

# Quick Exam Cheat Sheet

## Plain-English Word List

| Term | Simple Meaning |
| :--- | :--- |
| **Feature / Feature Engineering** | A measurable data column / humans manually crafting those columns for classical ML. |
| **Tensor** | Multi-dimensional number grid (scalar, vector, matrix, or 4-D image batch). |
| **Parameters vs. Hyperparameters** | Internal weights/biases learned by training vs. external settings chosen by the engineer. |
| **Representation Learning** | Automatically bending raw messy inputs into an organized space grouped by meaning. |
| **Backpropagation** | Applying the calculus chain rule backward (output $\to$ input) to score every weight's error blame in $O(P)$ time. |
| **Vanishing Gradient** | Gradients shrinking exponentially ($<1$ multiplied across deep layers) until early layers freeze. |
| **ReLU / Dead Neuron** | $\max(0, z)$ keeps slope $= 1$ for $z > 0$ / neuron stuck forever at $z \le 0$ with $0$ gradient (fixed by Leaky ReLU/ELU). |
| **Epoch / Mini-Batch / Iteration** | One full dataset pass / one small slice of samples / one weight update. |
| **Momentum / RMSProp / Adam** | Gradient velocity / per-weight squared-gradient scaling / both combined (default optimizer). |
| **Saddle Point / Hessian** | Flat point curving up in some axes and down in others (main deep-net trap) / huge $P \times P$ curvature matrix. |
| **$L_1$ (Lasso) vs. $L_2$ (Ridge)** | Penalty forcing useless weights to exact $0$ (sparse) vs. smoothly shrinking all weights. |
| **GEMM / Arithmetic Intensity** | Fast GPU matrix multiplication / math ops performed per byte moved from memory. |
| **Roofline Model / Memory Wall** | Chart separating bandwidth-starved workloads from full-speed compute-bound workloads. |
| **Quantization / Kernel Fusion** | Shrinking 32-bit weights to 8/4-bit / merging adjacent ops on chip to cut memory trips. |
| **Logit / `BCEWithLogitsLoss`** | Raw unbounded log-odds score before Sigmoid / numerically safe fused Sigmoid + binary cross-entropy. |

## How to Answer Typical Subjective Exam Questions

1. **"When should you choose Deep Learning over Traditional ML, and why do deep networks beat shallow wide ones?"** — Contrast tabular/small/interpretable tasks (Traditional ML) against unstructured images/text/audio with massive data and continuous scaling (Deep Learning). Cite the **Universal Approximation Principle** (one wide layer works in theory), then explain **hierarchical feature reuse** (deep layers share edges $\to$ parts $\to$ objects compactly instead of exponentially many neurons).
2. **"What causes the Vanishing Gradient Problem, and how do modern networks solve it?"** — Explain reverse chain-rule multiplication of derivatives $< 1$ (e.g., Sigmoid max slope $0.25 \implies 0.25^{10} \approx 10^{-6}$ freezing early layers). Give the 3 fixes: **ReLU** (constant slope $1$ for $z > 0$), **Batch Normalization** (keeps activations out of flat saturation zones), and **Skip/Residual Connections** ($F(x)+x$ adds a $+1$ gradient highway).
3. **"Compare SGD, Momentum, RMSProp, and Adam, and explain what dominates high-dimensional loss landscapes."** — Show how vanilla SGD zigzags in steep ravines and stalls on plateaus; **Momentum** builds velocity to cancel zigzags, **RMSProp** scales each weight by squared gradients, and **Adam** combines both. Highlight that **saddle points** (not local minima!) dominate in $10^6+$ dimensions, and since the $P \times P$ Hessian is intractable, Adam approximates curvature cheaply.
4. **"Explain the Roofline Model and why high advertised GPU TFLOPs don't guarantee fast training."** — Distinguish memory capacity vs. bandwidth and define **Arithmetic Intensity** ($\text{FLOPs}/\text{Bytes}$). Quote $\text{Runtime} = \max(\text{Compute}/\text{Peak Compute}, \text{Data}/\text{Peak Bandwidth})$: low-intensity ops hit the **Memory Wall** (cores wait on HBM). Explain how **Tensor Cores (mixed precision)**, **TPU systolic arrays**, **quantization**, **batching**, and **kernel fusion** cut memory traffic.
5. **"Walk through the PyTorch churn pipeline and diagnose why 76%–80% accuracy still hides weak churn detection."** — Cover cleaning (`TotalCharges` blanks, `drop_first=True`, leakage-free `StandardScaler`, stratified split), `ChurnNetwork` ($1{,}537$ params via $m(n+1)$), `BCEWithLogitsLoss` stability, and the 5-step loop (`zero_grad` $\to$ `backward` $\to$ `step`). Point out the $73.5\% / 26.5\%$ imbalance (Adam got $16\%$ recall; RMSprop beat SGD/Adam at $79.96\%$ acc / $56.68\%$ recall) and prescribe `DataLoader`, `pos_weight`/Focal Loss, threshold tuning, and Dropout/$L_2$.
