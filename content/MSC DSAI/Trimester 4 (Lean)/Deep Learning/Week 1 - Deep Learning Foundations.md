> [!info] Lean Exam Briefing
> **The Big Picture:** Week 1 builds deep learning from the ground up in four layers—how neural networks learn representations via backpropagation, how optimizers and losses steer them across tricky landscapes, how matrix math meets GPU memory limits, and how all of it plays out in a real PyTorch churn classifier.
> **Read Time:** ~7 min | **Full Deep-Dive:** [Open Original Note](<../../Trimester 4/Deep Learning/Week 1 - Deep Learning Foundations.md>)

---

# The Big Picture: What This Week Is Really About

Imagine you are trying to teach a computer to recognize a dog in a photo, transcribe speech, or predict whether a telecom customer is about to cancel their plan. In traditional machine learning, you spent most of your energy acting as a detective—manually inventing clean spreadsheet columns (**features**) before the algorithm ever saw the data. That breaks down fast on raw pixels, audio, and free-form text, where a single pixel tells you almost nothing on its own.

Week 1 tells the story of how deep learning replaces hand-crafted rules with **learned pipelines**, and then immediately confronts the three real-world headaches that show up once you try to make them work. First (**1.1**), we turn raw inputs into stacked mathematical functions trained by **backpropagation** and **gradient descent**—and watch deep stacks stall unless we fix **vanishing gradients** and **overfitting**. Second (**1.2**), we realize bare-bones gradient descent bounces clumsily through steep valleys and flat plateaus, so we bring in tuned **learning rates**, adaptive **optimizers** (`Adam`, `RMSProp`, Momentum), task-matched **loss functions**, and **regularization**.

Third (**1.3**), theory hits silicon: every layer becomes giant matrix multiplications (**GEMMs**) where moving bytes—not doing math—is the real bottleneck on GPUs, framed by the **Roofline Model**. Finally (**1.4**), everything lands in a hands-on **PyTorch** telecom churn classifier, proving a crucial exam lesson: a model can brag about `75.7%` accuracy while quietly failing on the minority class you actually care about.

---

# 1.1 Foundations of Deep Learning

## From Hand-Crafted Features to Representation Learning

In classical ML, domain experts craft **features** (measurable attributes or spreadsheet columns) so algorithms can fit weights on clean **structured (tabular) data**. On complex modalities like raw images, audio waveforms, video, or text (**unstructured data**), that approach hits four walls: brittle rules that break under noise or lighting shifts, no natural tabular mapping for raw sensory inputs, an unscalable manual feature-engineering bottleneck, and **early performance saturation** (accuracy plateaus no matter how much more data you feed in).

Deep learning skips manual feature crafting by stacking layers—an **input layer**, multiple **hidden layers** (intermediate stages without explicit labels), and an **output layer**—so the network learns its own **representation**. Think of it as untangling a messy knot: raw pixels form a **default representation** where the same dog under different lighting looks completely unrelated by Euclidean distance. Stacked non-linear layers map that into a **semantic representation**, clustering similar concepts cleanly from the bottom up: early layers detect edges and textures, middle layers combine them into parts and curves, and deep layers assemble whole objects.

That shift—from writing explicit rules to **curating data and specifying differentiable objectives**—powers modern computer vision, NLP/LLMs, speech, healthcare (like AlphaFold), reinforcement learning (AlphaGo), and scientific modeling, while delivering **continuous scaling** as data, parameters, and depth grow. Still, deep learning does not win everywhere:

| Dimension | Traditional Machine Learning | Deep Learning |
| :--- | :--- | :--- |
| **Best Data** | Structured, tabular (rows & columns) | Unstructured (images, audio, video, text) |
| **Features** | Manual domain engineering | Automated hierarchical representation learning |
| **Data Need** | Works well on small datasets | Needs large data volumes |
| **Compute Cost** | Fast, cheap, CPU-friendly | Expensive; relies on GPUs/accelerators |
| **Interpretability** | Transparent and explainable | Mostly an opaque **"black box"** |
| **Scaling** | Plateaus early | Keeps improving with more data & parameters |

## Neural Networks as Composed Functions (and Why Depth Wins)

Mathematically, a neural network is just one giant parameterized function $\text{Input} \to f_{\theta}(\text{Input}) \to \text{Output}$, where $\theta$ collects all learnable **weights** (input sensitivities) and **biases** (additive shifts per neuron). Data travels between layers as **tensors**—scalars (`0`-D), vectors (`1`-D), matrices (`2`-D), or higher-dimensional arrays like image batches (`4`-D: batch size, channels, height, width).

The **Universal Approximation Principle** guarantees that even *one* hidden layer with non-linear activations and enough **width** (neurons side by side) can approximate virtually any continuous non-linear relationship. So why build deep networks instead of giant wide pancakes? Two reasons: a shallow wide network can need exponentially many neurons to match a compact deep one, and **depth** unlocks **hierarchical feature reuse**—early edge detectors learned once are shared across higher-level detectors for wheels, doors, or text. That same stacking idea powers sequential text models too, from **RNNs** (stepping token by token with hidden state) to **Transformers** (comparing all tokens simultaneously via attention).

## How a Network Actually Learns: The Four-Step Loop

Starting from random weights (meaning garbage predictions), every network trains through a tight four-step feedback loop until loss stabilizes (**convergence**):

```mermaid
flowchart LR
    A["1. Forward Pass (Predict y-hat)"] --> B["2. Loss Calculation (Score Error)"]
    B --> C["3. Backpropagation (Chain Rule Gradients)"]
    C --> D["4. Weight Update (Optimizer Step)"]
    D --> A
```

**Backpropagation** is simply the chain rule of calculus run in reverse. By caching forward-pass values and reusing upstream derivatives from output to input, it computes the gradient $\nabla_{\theta}\mathcal{L}$ for all $P$ parameters in **one backward sweep**—$O(P)$ work instead of poking each parameter one by one at $O(P^2)$ cost.

Because the gradient points **uphill** (steepest ascent on the **loss landscape**), **gradient descent** steps in the opposite direction:

$$
w_{\text{new}} = w_{\text{old}} - \eta \frac{\partial \mathcal{L}}{\partial w}
$$

In plain English, this just says: *take your current weight and nudge it downhill by the slope, scaled by a step size $\eta$ (the **learning rate**).* If the slope is positive (`+4.0`), you subtract to move left (`2.0 -> 1.6` at $\eta = 0.1$); if it is negative (`-4.0`), you move right (`2.0 -> 2.4`).

## Vanishing Gradients and Activation Functions

Here is the first nasty surprise of going deep: without **non-linear activation functions**, stacking linear layers collapses algebraically into *one* flat linear map, killing all expressive power. Yet classic smooth activations like **Sigmoid** saturate (flatten out) at large inputs, and its derivative never exceeds `0.25`.

Multiply small derivatives across deep layers via the chain rule and you trigger the **vanishing gradient problem**. For example, across `10` layers with a factor of `0.25` each, the gradient shrinks by $0.25^{10} \approx 9.5 \times 10^{-7}$—early layers practically freeze. Three breakthroughs fix this:

1. **ReLU ($\max(0, z)$):** Keeps a constant slope of `1` for all positive inputs, stopping exponential shrink.
2. **Batch Normalization:** Re-centers and rescales hidden outputs per mini-batch (with learnable scale/shift), keeping values out of flat saturated zones and smoothing training.
3. **Skip (Residual) Connections:** Computes $\mathbf{y} = F(\mathbf{x}) + \mathbf{x}$, where the identity path adds a `+1` gradient highway straight through deep blocks.

| Activation | Output Range | Why You Pick It | Watch Out For |
| :--- | :--- | :--- | :--- |
| **Sigmoid** | $(0, 1)$ | Clean probability interpretation (binary outputs) | Saturates hard; max slope `0.25` causes vanishing gradients; not zero-centered (zigzag updates) |
| **Tanh** | $(-1, 1)$ | Zero-centered outputs balance updates better than Sigmoid | Still saturates at $\pm 1$ |
| **ReLU** | $[0, \infty)$ | Fast, simple, constant slope `1` for $z > 0$ (workhorse) | **Dead neurons** if pre-activations stay $\le 0$ (permanent zero gradient) |
| **Leaky ReLU / ELU** | $(-\infty, \infty)$ | Small negative slope / smooth negative tail prevents dead neurons | Slightly more tuning or compute than plain ReLU |

## Overfitting, Generalization, and Keeping Models Honest

High capacity is a double-edged sword: a network can memorize training noise instead of true patterns (**overfitting**). That shows up as falling training loss paired with rising **validation loss**, and poor accuracy on unseen data. Always separate the **training set** (updates weights), **validation set** (monitors generalization and tunes choices during development), and locked **test set** (final one-time score).

Four core **regularization** tools push the model back toward genuine **generalization**: **Dropout** (randomly switches off `20%`–`50%` of neurons per training pass to stop fragile co-adaptation), **$L_1$/$L_2$ penalties** (discouraging extreme weights), **early stopping** (halting when validation error stops improving), and **data augmentation** (creating label-preserving variations like flips, crops, or mild noise).

---

# 1.2 Optimisation and Cost Functions

Once you know *how* a single weight updates, the next headache is making millions of weights converge quickly and reliably without blowing up or getting stuck.

## Knobs, Batches, and the Goldilocks Learning Rate

First, keep two roles crystal clear: **parameters** (weights and biases) are learned *automatically* by the model; **hyperparameters** (learning rate, batch size, epochs, dropout, architecture) are set *by you* before training starts.

Instead of pushing an entire dataset through memory for one update (**full-batch**), we slice it into **mini-batches**. Think of `1,000` samples with batch size `100`: that gives `10` mini-batches, `10` parameter updates (**iterations/steps**), and `1` complete pass (**epoch**). Small batches use less memory and update often but give noisier gradients; large batches give steadier gradient estimates but burn more memory and perform fewer updates per epoch.

Your most sensitive knob is the **learning rate** ($\eta$)—a classic Goldilocks problem:
- **Too low:** Crawls painfully slowly, wastes compute, stalls in shallow basins.
- **Too high:** Overshoots valleys and ricochets off steep walls until loss explodes ($\mathcal{L} \to \infty$).
- **Just right:** Descends quickly and smoothly.

To stay stable over time, pair a good starting $\eta$ with **learning rate decay** (like step decay or $1/t$ schedules—big strides early, tiny steps to settle), **early stopping**, and **data shuffling** every epoch so batches stay unbiased.

## Beyond Vanilla SGD: Momentum, RMSProp, and Adam

Mini-batch gradient descent is called **stochastic** because each batch only approximates the true full-dataset slope. Vanilla **SGD** uses *only* the current step's gradient, so inside narrow **steep ravines** (steep walls, gentle valley floor) it zigzags furiously back and forth while barely moving forward, and stalls on flat plateaus.

Modern optimizers add memory and per-parameter scaling:

| Optimizer | Core Idea (Plain English) | Strength | Typical Use Case |
| :--- | :--- | :--- | :--- |
| **SGD** | Follow the current batch slope straight downhill | Simple baseline | Simple terrain or carefully tuned schedules |
| **SGD + Momentum** | Keep a running average (**velocity**) of past slopes | Opposite wall zigzags cancel; builds speed along floors & plateaus | Steep valleys and noisy gradients |
| **RMSProp** | Divide each weight's step by the RMS of its recent squared gradients | Tames steep axes while boosting flat axes | Non-stationary tasks (e.g., RNNs) |
| **Adam** | Momentum (1st moment) + RMSProp scaling (2nd moment) | Fast, stable, adapts per parameter with little tuning | Default go-to optimizer for most DL tasks |

## Picking the Right Loss Function

A **loss function** scores error on *one* sample; a **cost function** averages those losses across the whole dataset or batch. Picking the right objective follows a four-step checklist: **define the task** (regression vs. classification), **audit the data** (outliers, noise, imbalance), **match the loss**, and **watch training/validation curves**.

For binary or multi-class classification, **Cross-Entropy** converts raw scores (via **Sigmoid** for binary, **Softmax** for multi-class) into probabilities and scores the true class with:

$$
\mathcal{L}_{\text{CE}} = -\log(p_{\text{true}})
$$

In plain English, this *lightly rewards confident right guesses and violently punishes confident wrong ones.* Using natural logs, `p = 0.99` costs just `0.01`, a coin-flip `0.50` costs `0.693`, and a cocky miss at `0.01` costs `4.61` (shooting toward $+\infty$ as confidence in the wrong answer hits `100%`).

| Loss Function | Task | Behavior / Intuition | When to Use It |
| :--- | :--- | :--- | :--- |
| **MSE** | Regression | Squares errors (error of `10` hurts `100×` more than error of `1`) | Precision-critical regression; **very sensitive to outliers** |
| **MAE** | Regression | Linear penalty ($\lvert y - \hat{y} \rvert$) | Noisy targets/outliers; **non-differentiable kink at `0`** |
| **Huber Loss** | Regression | Quadratic near `0`, linear for big errors | Best of both worlds: smooth minimum + outlier robustness |
| **Cross-Entropy** | Classification | $-\log(p_{\text{true}})$ with Sigmoid/Softmax | Default classification objective |
| **Focal Loss** | Imbalanced Classification | Down-weights easy majority samples | Rare events (e.g., rare disease screening) |
| **KL Divergence** | Distribution Matching | Gap between two continuous probability distributions | Generative models (**VAEs**) and **knowledge distillation** |

## Navigating High-Dimensional Landscapes and Regularization

In small 2D bowls, you worry about getting trapped in a **local minimum**. In deep networks with millions of parameters ($P \sim 10^6+$), **saddle points**—flat spots where some directions slope up and others slope down—*dominate*, because making *every single* direction curve upward at once is astronomically unlikely.

Exact curvature lives in the $P \times P$ **Hessian matrix**, which is completely intractable to build ($P = 10^6$ means $10^{12}$ entries!). That is why **Adam** and momentum are so clever: they mimic diagonal curvature scaling cheaply using only first-order gradients, clearing plateaus, calming ravines, and slipping off saddle points.

**Regularization** literally reshapes this terrain so simpler weights sit in lower-cost valleys:
- **$L_2$ (Ridge):** Adds a squared-weight penalty ($\lambda \sum w_j^2$), smoothing sharp curvature and shrinking weights evenly.
- **$L_1$ (Lasso):** Adds an absolute-weight penalty ($\lambda \sum \lvert w_j \rvert$), creating sharp axis corners that snap useless weights to **exact zero** (**sparse** models).
- **Batch Normalization** bonus: Beyond fighting vanishing gradients, it smooths the loss surface so you can safely crank up the learning rate.

> [!warning] Exam Distinction: $L_2$ Regularization vs. Weight Decay
> Adding $L_2$ loss and applying **weight decay** ($-\eta \lambda w$) are identical in plain **SGD**, but adaptive optimizers like **Adam** rescale gradients per parameter—decoupling loss-level $L_2$ penalties from true decoupled weight decay.

---

# 1.3 Architecture, Parameter Counting, and Hardware Efficiency

Clean math still has to run on physical silicon. Once models grow large, understanding **shapes, parameter counts, and GPU memory physics** separates designs that fly from designs that crash.

## Inside a Linear Layer (and Counting Every Parameter)

A **fully connected (linear / dense) layer** connects all $n$ inputs to all $m$ output neurons:

$$
\mathbf{y} = f(\mathbf{W}\mathbf{x} + \mathbf{b})
$$

In plain English: multiply the input vector $\mathbf{x}$ ($n \times 1$) by weight matrix $\mathbf{W}$ ($m \times n$ — one row per output neuron), add one bias per output $\mathbf{b}$ ($m \times 1$), and pass through non-linearity $f$. That yields exact parameter count:

$$
\text{Total Parameters} = m \cdot n + m = m(n + 1)
$$

In plain English: *every output neuron gets $n$ incoming weights plus `1` bias.* So `4 -> 3` needs `3 × 5 = 15` parameters, while `1,000 -> 1,000` already eats `1,001,000`!

> [!note] Weights Are NOT the Whole Memory Bill
> During training, GPU memory must hold **parameters**, **activation memory** (cached forward-pass tensors needed for backprop), and **optimizer states** (e.g., **Adam** stores first- and second-moment buffers per weight, tripling parameter state memory).

## Matrix Math, GEMMs, and Why GPUs Crush CPUs

In real training, we pack $B$ samples into a matrix $\mathbf{X}$ ($n \times B$) so the forward pass becomes $\mathbf{W}\mathbf{X} + \mathbf{b}$ (where $\mathbf{b}$ adds across all $B$ columns via **broadcasting** with no extra copying), and backpropagation multiplies incoming gradients by the transpose $\mathbf{W}^T$. These dense matrix–matrix multiplies are **GEMMs** (*General Matrix Multiplications*)—and GPUs eat them for breakfast when layers are wide, batch sizes support on-chip **tiling**, and data sits contiguously in memory for **coalesced reads**.

Here is the hardware twist: transistor scaling has slowed while models exploded, so **moving data from external High Bandwidth Memory (HBM) to cores—not doing arithmetic—dominates time and energy** (for scale, an autonomous car prototype generating `~6 GB` of sensor data every `30 s` needs liquid cooling).

| Characteristic | CPU | GPU |
| :--- | :--- | :--- |
| **Cores** | A few complex cores | Thousands of simpler specialized cores |
| **Strength** | Sequential logic, branching, control flow | Massive parallel matrix math |
| **Optimizes For** | **Low latency** (finish one task fast) | **High throughput** (finish tons of math/sec) |
| **Execution** | Runs standard sequential code natively | Uses parallel **kernels** (e.g., CUDA GEMM libraries) |

## The Roofline Model and the Memory Wall

Never confuse **memory capacity** (how much fits, e.g., `80 GB`) with **memory bandwidth** (how fast bytes move, GB/s or TB/s). A model can fit easily in VRAM and still crawl because it is starved for bytes.

The **Roofline Model** measures **arithmetic intensity** (FLOPs done per byte loaded from memory—where `1 TFLOP` = $10^{12}$ floating-point ops). Vector addition has terrible intensity (mostly loading bytes for one add), while multiplying two `1,000 × 1,000` matrices loads `2 × 10⁶` scalars to perform `2 × 10⁹` multiply–adds (`1,000×` reuse!). That splits every workload into two regimes:
- **Memory-Bound (diagonal slope — "The Memory Wall"):** Cores sit idle waiting on bandwidth. Buying faster FLOPs does *nothing* without better cache/register reuse.
- **Compute-Bound (flat ceiling):** Data reuse is high enough to keep math units maxed out.

The total execution time is always governed by whichever limit hurts more:

$$
\text{Runtime} = \max\left(\frac{\text{Total Compute}}{\text{Peak Compute}},\; \frac{\text{Total Data Movement}}{\text{Peak Bandwidth}}\right)
$$

In plain English: *a job finishes no faster than its slower bottleneck—either the raw math ceiling or the memory-pipe speed.* That is why advertised **peak TFLOPs** can be deceptive on low-intensity workloads.

## Hardware and Software Co-Design

Modern AI breaks the memory wall by co-designing chips and software:
- **NVIDIA Tensor Cores** (e.g., A100) do single-cycle matrix multiply–accumulate using **mixed precision** (heavy GEMMs in `16`-bit to halve traffic, master weights in `32`-bit for stability).
- **Google TPUs** use **systolic arrays**—2D grids passing operands and partial sums directly between neighboring cores to avoid constant HBM round-trips.
- **Quantization:** Shrinks FP32 weights (`4` bytes) to INT8 (`1` byte, `4×` smaller traffic) or `4`-bit (`0.5` bytes) for faster inference.
- **Batching:** Reuses the loaded weight matrix $\mathbf{W}$ across $B$ inputs, sliding workloads *up* the Roofline slope toward compute-bound efficiency.
- **Kernel Fusion:** Combines consecutive ops (like $\text{ReLU}(\mathbf{W}\mathbf{x} + \mathbf{b})$) into one kernel so intermediate values stay in fast on-chip registers instead of bouncing back to HBM.

---

# 1.4 Experiential Learning: Customer Churn Prediction in PyTorch

This lab puts every piece of Week 1 together on the Kaggle **Telco Customer Churn** dataset (`7,043` rows, `21` columns, `19` customer/service attributes) framed via the **STAR** method (Situation, Task, Action, Result):

```mermaid
flowchart LR
    A["Raw CSV (7,043 rows)"] --> B["Clean, One-Hot & Split"]
    B --> C["Leak-Free Scale & Tensors"]
    C --> D["ChurnNetwork (1,537 params)"]
    D --> E["BCEWithLogitsLoss + Optimizers"]
    E --> F["Eval: Metrics & Confusion Matrix"]
```

## Framing and Cleaning Real-World Tabular Data

Initial inspection immediately catches two classic real-world traps: **class imbalance** (`73.46%` `No` churn vs. `26.54%` `Yes` churn—so guessing "No" every time already scores `~73.5%` accuracy!), and **hidden missing values** (`df.isna()` showed zero nulls, yet `TotalCharges` loaded as text because `11` rows held blank strings).

The five-step cleanup fixes those traps before a single neuron runs: drop non-predictive `customerID`, coerce `TotalCharges` to numeric and drop the `11` bad rows (`7,032` left), map `Churn` to `1/0` and one-hot encode categoricals with `drop_first=True` (avoiding perfect **multicollinearity**, giving `30` features), do a **stratified `80/20` split** (`5,625` train / `1,407` test) and fit `StandardScaler` **only on training data** (preventing **data leakage** while smoothing scale-induced ravines), and convert to `float32` tensors with targets reshaped to `(N, 1)` to prevent silent broadcasting bugs.

## Building the Network and Training Loop

`ChurnNetwork` subclasses `nn.Module` with `nn.Sequential`: `Linear(30, 32) -> ReLU -> Linear(32, 16) -> ReLU -> Linear(16, 1)`. Using $m(n+1)$ per layer gives **`992 + 528 + 17 = 1,537` learnable parameters**.

Notice the final layer has **no Sigmoid**! It outputs a raw unbounded **logit** $z$ (log-odds; $z=0 \iff p=0.5$), paired with **`nn.BCEWithLogitsLoss()`**. Fusing Sigmoid and BCE via the log-sum-exp trick stops numerical underflow and $\log(0)$ blow-ups; you apply `torch.sigmoid(logits)` only at inference to get probabilities.

In the PyTorch training loop (`50` full-batch epochs on CPU, `seed=42`, Adam `lr=0.001`), five habits are exam staples: `model.train()` enables training behavior, **`optimizer.zero_grad()`** wipes old gradients (PyTorch *accumulates* them by default!), `loss.backward()` runs autograd, `optimizer.step()` updates weights, and `loss.item()` grabs a plain float so the autograd graph doesn't leak memory. At test time, switch to `model.eval()` and `with torch.no_grad():`.

The baseline Adam loss dropped cleanly from `0.6586` (epoch `10`) to `0.4835` (epoch `50`), hitting **`75.69%` test accuracy**—yet its `Churn` recall was a dismal **`0.16`** (precision `0.68`, $F_1$ `0.26`). It looked good overall only by leaning heavily on `No Churn` (recall `0.97`).

## The Controlled Optimizer Benchmark: SGD vs. Adam vs. RMSprop

To compare optimizers fairly, the lab reset `torch.manual_seed(42)` *inside* `train_model()` right before creating each network, keeping architecture, data, `BCEWithLogitsLoss`, `lr = 0.001`, and `50` full-batch epochs identical:

| Optimizer | Final Training Loss | Test Accuracy | What Happened (50 Full-Batch Steps, $\eta = 0.001$) |
| :--- | :---: | :---: | :--- |
| **SGD** | `0.7178` | `30.63%` | No momentum or adaptive scaling—stalled near coin-flip BCE (`ln 2 ≈ 0.693`) |
| **Adam** | `0.5452` | `73.42%` | Escaped the plateau smoothly, though more conservative in just `50` steps |
| **RMSprop** | **`0.4222`** | **`79.96%`** | Immediate squared-gradient rescaling drove the fastest, lowest-loss descent |

> [!note] Why Did Adam Score `75.69%` Earlier vs. `73.42%` Here?
> An earlier `ChurnNetwork` instantiation consumed PyTorch's RNG state after `torch.manual_seed(42)`, giving the baseline a luckier starting point! Resetting the seed inside `train_model()` removes initialization bias—and proves short `50`-step runs are sensitive to starting weights (plus hardware/PyTorch versions).

Checking **RMSprop's** confusion matrix (`1,407` test rows: `TN = 913`, `FP = 120`, `FN = 162`, `TP = 212`) shows **`56.68%` churn recall**, **`63.86%` churn precision**, and **`79.96%` accuracy**—far better than baseline Adam, yet still missing `162` of `374` real churners.

## Why High Accuracy Lied (and Why MLPs Hit a Wall on Images)

Three culprits explain the weak minority recall: **class imbalance** (`73.5%` / `26.5%` under unweighted loss and a `0.5` threshold), **overfitting risk** on just `5,625` rows with no regularization, and **crude full-batch training** (`50` total updates, no mini-batch `DataLoader`, no LR schedule). The practical fixes map straight back to Sections 1.1–1.2: mini-batch `DataLoader`, optimizer-specific tuning (higher $\eta$ + momentum for SGD), `pos_weight` in `BCEWithLogitsLoss` or **Focal Loss**, **threshold tuning** below `0.5`, Dropout/$L_2$ + early stopping, and tracking class-level precision, recall, $F_1$, and confusion matrices.

And notice the grand bridge to **Week 2**: our MLP thrived here because `30` flat columns have no spatial layout (`1,537` parameters). Flatten a single `224 × 224 × 3` RGB image (`150,528` inputs) into just *one* `1,000`-unit dense layer and you destroy 2D geometry while exploding past **`150 million` parameters**. That sets up **Convolutional Neural Networks (CNNs)**.

---

# Exam Cheat Sheet: Key Points to Write

## Key Terms & Plain-English Meanings

| Term | Plain-English Meaning |
| :--- | :--- |
| **Representation Learning** | Automatically turning raw tangled inputs into layered semantic features (edges → parts → objects). |
| **Backpropagation** | Reverse-mode chain rule computing all $P$ gradients in one $O(P)$ backward sweep by caching forward activations. |
| **Vanishing Gradient** | Repeated multiplication of `< 1` local derivatives shrinks early-layer gradients near zero, stalling training. |
| **Dead Neuron** | ReLU unit stuck at $z \le 0$, outputting `0` with `0` gradient permanently. |
| **Epoch / Iteration / Batch** | Epoch = 1 full dataset pass; Batch = samples per update; Iteration = 1 mini-batch weight update. |
| **Saddle Point** | Zero-gradient spot curving up in some directions and down in others—dominates high-dimensional DL surfaces. |
| **GEMM** | Dense matrix–matrix multiplication—the core compute primitive GPUs optimize via tiling and coalesced reads. |
| **Arithmetic Intensity** | FLOPs computed per byte moved from memory; separates memory-bound vs. compute-bound workloads. |
| **Roofline Model** | Charts throughput vs. arithmetic intensity, bounded by peak bandwidth ("memory wall") or peak FLOPs. |
| **Logit vs. Probability** | Logit = unbounded raw log-odds ($z \in (-\infty, \infty)$); apply Sigmoid/Softmax to get probabilities in $(0, 1)$. |
| **Data Leakage** | Fitting scalers/transforms using test data (e.g., fitting `StandardScaler` before the train/test split). |
| **Precision / Recall / $F_1$** | Precision = purity of positive flags; Recall = share of real positives caught; $F_1$ = their harmonic mean. |

## If Asked in the Exam

1. **Why Deep Learning over Traditional ML—and why depth over width?**
   Contrast manual features + early saturation + tabular focus vs. automated representation learning + continuous scaling + unstructured data; cite the **Universal Approximation Principle** vs. **hierarchical feature reuse** and exponential efficiency of depth; note traditional ML still wins on small, clean tabular datasets requiring interpretability.
2. **Explain vanishing gradients and how modern networks beat them.**
   Walk through chain-rule multiplication of small derivatives (Sigmoid max slope `0.25`; $0.25^{10} \approx 9.5 \times 10^{-7}$), then give the three fixes: **ReLU** (unit slope for $z > 0$), **Batch Normalization** (keeps inputs out of saturation, smooths surface), and **Skip/Residual Connections** ($\mathbf{y} = F(\mathbf{x}) + \mathbf{x}$ gives `+1` gradient highway).
3. **Compare optimizers and loss functions for a given scenario.**
   Map **SGD** (baseline, struggles in ravines), **Momentum** (velocity cancels zigzagging), **RMSProp** (per-parameter squared-gradient damping for non-stationary tasks), and **Adam** (both combined, default choice). Pair **MSE** (outliers hurt), **MAE** (robust, kink at `0`), **Huber** (hybrid), **Cross-Entropy** (punishes confident wrongs), **Focal Loss** (imbalanced rare events), and **KL Divergence** (VAEs/distillation).
4. **Compute linear layer parameters/memory and diagnose hardware bottlenecks.**
   Use $m(n+1)$ per layer plus activation memory and optimizer states (Adam triples parameter state). Explain CPU (low latency) vs. GPU (high throughput), **Roofline** memory-bound vs. compute-bound regimes, and fixes: **Tensor Cores / mixed precision**, **TPU systolic arrays**, **quantization**, **batching**, and **kernel fusion**.
5. **Critique a PyTorch binary classifier beyond accuracy.**
   Mention `BCEWithLogitsLoss` (log-sum-exp numerical stability over `Sigmoid + BCELoss`), `zero_grad()` (default accumulation), `model.eval()` + `torch.no_grad()`, train-only scaling (no leakage), controlled seed resetting, why accuracy misleads on imbalanced churn (`73.5%` majority), and fixes (`pos_weight`, Focal Loss, threshold tuning, `DataLoader`, regularization).

## Common Traps to Avoid

- **Overloaded words:** Layer **bias** ($b$, additive shift) $\neq$ statistical bias (underfitting) $\neq$ dataset/social bias. An **activation function** (e.g., ReLU) $\neq$ **activations** (the cached forward-pass output tensors eating VRAM).
- **Peak TFLOPs illusion:** High advertised FLOPs mean nothing if your workload is **memory-bound** (low arithmetic intensity)—bandwidth, not capacity or FLOPs, is the bottleneck.
- **Weight decay vs. $L_2$:** Equivalent in vanilla SGD, **not** identical under adaptive optimizers like Adam.
- **PyTorch silent bugs:** Forgetting `optimizer.zero_grad()` accumulates gradients across steps; forgetting `.view(-1, 1)` on targets causes shape broadcasting bugs; adding `nn.Sigmoid()` before `BCEWithLogitsLoss` double-applies Sigmoid!
