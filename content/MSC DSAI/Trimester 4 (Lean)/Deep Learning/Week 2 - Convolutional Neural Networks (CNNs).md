> [!info] Beginner-Friendly Lean Notes
> **What This Week Answers:** Why do standard neural networks fail miserably on photos, how do Convolutional Neural Networks (CNNs) actually "see" shapes efficiently, and how do we evaluate, regularize, and reuse pre-trained vision models?
> **Read Time:** ~10 min | **Full Detailed Notes:** [Open Original Note](<../../Trimester 4/Deep Learning/Week 2 - Convolutional Neural Networks (CNNs).md>)

# The Big Picture: Giving Neural Networks Eyes

In Week 1, a plain fully connected network handled a 30-column spreadsheet effortlessly. Try feeding a photo into that same network, and everything blows up: unrolling a picture into one giant 1-D list rips apart neighboring pixels and creates tens of millions of weights on Layer 1 alone!

**Convolutional Neural Networks (CNNs)** solve this by scanning small, reusable magnifying glasses (**filters**) across the 2-D picture—just like human vision builds up from tiny edges to textures to whole objects. Week 2 walks through the full stack: **how convolutions and pooling extract visual features** (`2.1`) → **turning feature maps into class labels & reusing pre-trained brains via transfer learning** (`2.2`) → **honest metrics under class imbalance & CNN regularizers** (`2.3`) → **a PyTorch CIFAR-10 showdown (plus catching a sneaky real-world data bug!)** (`2.4`).

```mermaid
flowchart LR
    A["Raw Image (H x W x 3)"] --> B["2.1 Conv + ReLU + Pool Backbone"]
    B --> C["2.2 Flatten/GAP + Dense Head"]
    C --> D["2.3 Metrics & Regularization"]
    D --> E["2.4 CIFAR-10 Lab: Scratch vs ResNet-18"]
```

---

# 2.1 CNN Architecture & Feature Extraction

## Why Standard Fully Connected Networks Fail on Images

Computers see a **grayscale** picture as a 2-D grid ($H \times W$) of **pixel** brightness numbers ($0$–$255$), and a color photo as three stacked grids (**Red, Green, Blue — RGB**) forming a 3-D **tensor** ($H \times W \times 3$), where each color plane is a **channel**. Feeding this into a Week 1 dense layer triggers **three fatal failures**:
1. **Destroys 2-D Neighborhoods (Flattening):** Unrolling a $256 \times 256$ image into a 1-D vector of **$65{,}536$ numbers** ($196{,}608$ for RGB!) pushes vertically touching pixels $256$ slots apart—tearing up edges and shapes.
2. **Parameter Explosion, Overfitting & Bottlenecks:** Connecting $65{,}536$ pixels to just $1{,}000$ hidden neurons takes **$65.5\text{ million}$ weights** in Layer 1 alone! That explodes memory/compute and lets the model memorize training noise.
3. **The Location Problem (No Shift Tolerance):** Every pixel position gets its own dedicated weight. Move a cat 20 pixels to the right (**geometric translation**), and totally different weights fire—the network has to relearn "cat" at every spot!

## Three CNN Superpowers

1. **Local Receptive Fields & Weight Sharing:** Instead of looking at every pixel at once, a small learnable grid (like $3 \times 3$ or $5 \times 5$) called a **convolutional filter** (or **kernel**) slides across the image, inspecting one small local patch (**local receptive field**) at a time. **Weight sharing** reuses the *exact same* filter weights everywhere—so detecting a vertical edge anywhere in a giant photo takes just $3 \times 3 = 9$ spatial weights!
   > [!warning] Overloaded Term: "Kernel" & "Channel"
   > - **Kernel:** In CNNs = a small learnable filter grid; in GPUs = a parallel CUDA code routine; in SVMs = a similarity math function.
   > - **Channel:** At the input = physical color planes (1 grayscale, 3 RGB); inside hidden layers = stacked 2-D outputs of different learned filters.
2. **Spatial Hierarchy of Vision:** Stacking layers divides visual understanding naturally: **Early layers** spot basic edges/corners/colors $\to$ **Middle layers** combine them into textures/parts (fur, wheels, eyes) $\to$ **Deep layers** recognize full objects (faces, cars).
3. **Translation Equivariance + Pooling = Translation Invariance:**
   - **Translation equivariance** ($f(T(\mathbf{x})) = T(f(\mathbf{x}))$): Convolution *alone* shifts its output map when the object shifts.
   - **Translation invariance** ($f(T(\mathbf{x})) = f(\mathbf{x})$): Pairing convolution with **pooling** (summarizing local neighborhoods) ignores tiny pixel shifts so the network recognizes the object anywhere!

## Convolutional Layers: Filters, Feature Maps, Stride & Padding

At every stopping spot, a filter computes an **element-wise dot product** (multiply overlapping numbers and sum them up) to output one score. *(Fun fact: deep learning "convolution" is technically **cross-correlation** without flipping the filter—it makes zero difference because backpropagation learns the weights anyway!)* For example, sliding a $3 \times 3$ vertical-edge filter (`+1` left column, `0` middle, `-1` right) across a bright-to-dark $5 \times 5$ boundary scores **$+30$** right on the edge and **$0$** on uniform areas.

**Crucial Depth Rule:** Every filter *always* stretches across the **entire incoming channel depth $C_{\text{in}}$**! So a $5 \times 5$ filter on a $3$-channel RGB photo is actually a $5 \times 5 \times 3$ block containing **$75$ learnable weights** (+ 1 bias), collapsing Red, Green, and Blue together into one output score per spot.

- **Filter vs. Activation Map (Feature Map):** The **filter** is the saved weight block; the **activation map** is the 2-D heatmap output showing *where* that pattern matched strongly (high score) or didn't (low score). Running a bank of $K$ different filters (e.g., separate filters for the top loop, stem, and inner hole of a handwritten digit `9`) stacks $K$ maps into a 3-D output volume. *(Textbooks write channels-last $H \times W \times C$; **PyTorch** uses channels-first $(B, C, H, W)$!)*
- **Stride ($s$):** How many pixels the filter jumps each step ($s = 1$ keeps fine detail; $s = 2$ halves height/width faster).
- **Padding ($p$):** Without a border, corner/edge pixels barely get visited and images shrink away (**boundary problem**). Wrapping neutral zeros (**zero padding**) around the outside fixes this. *(Different from NLP sequence padding, which pads short sentences!)*
  - **Valid Padding ($p = 0$):** No border; output shrinks naturally.
  - **Same Padding:** Adds just enough border so output size equals input size (at $s = 1$, $p = \frac{f - 1}{2}$, e.g., $p = 1$ for $3 \times 3$, $p = 2$ for $5 \times 5$).

$$
n_{\text{out}} = \left\lfloor \frac{n + 2p - f}{s} \right\rfloor + 1
$$

*(Apply separately to height and width if non-square; floor $\lfloor\cdot\rfloor$ drops leftover partial edges.)*
- **Quick Worked Check:** Pass a $32 \times 32 \times 3$ RGB image through $6$ filters of size $5 \times 5 \times 3$ with valid padding ($p = 0$) and $s = 1$: $n_{\text{out}} = \lfloor(32 - 5)/1\rfloor + 1 = 28 \implies$ output volume is **$28 \times 28 \times 6$**!
- **4-Step Conv Layer Cascade:** `1. Input Volume` $\to$ `2. Slide Filter Bank` $\to$ `3. Apply ReLU` (zeros negative anti-matches) $\to$ `4. Stack Output Volume`.

## Pooling Layers & Receptive Field Growth

A **pooling layer** has **zero learnable weights** and shrinks height/width independently inside each channel (keeping depth $C$ unchanged). **Why add pooling?** (1) Builds **translation invariance**, (2) cuts memory & compute (**downsampling**), (3) expands each deep neuron's **receptive field** (the patch of raw image it sees—growing from $3 \times 3$ early on to roughly **$64 \times 64$ by Layer 4**!), and (4) reduces overfitting.

| Pooling Type | How It Works (e.g., $2 \times 2$, $s = 2$) | What It Keeps | Classic Uses |
| :--- | :--- | :--- | :--- |
| **Max Pooling** | Picks the **largest** number in each window *(e.g., $\{1,1,5,6\}\to 6$)* | Strongest feature match; suppresses weak noise | Intermediate layers of AlexNet, VGG, ResNet |
| **Average Pooling** | Takes the **mean** of each window *(e.g., $\{2,2,9,4\}\to 4.25$)* | Smooth background textures & continuity | Segmentation, captioning |
| **Global Average Pooling (GAP)** | Averages an *entire* $H \times W$ map into **1 number** *(e.g., $(512, 7, 7) \to 512$)* | Whole-channel summary with **0 weights!** | Modern classification heads (e.g., ResNet) |

*(Hyperparameters like stride, padding, and pooling type are tuned empirically on validation data.)*

---

# 2.2 Classification Heads & Transfer Learning

Every vision classifier has two halves: a **backbone** (convolutional base that extracts spatial features) and a **classification head** (turns features into final class probabilities).

## From 3-D Feature Maps to Class Probabilities

To weigh clues across the whole photo simultaneously (combining upper-left ears, center fur, and bottom-right paws into "cat"), we convert the backbone's 3-D volume into a 1-D vector using either **GAP** or a **Flattening Layer** (unrolling $H \times W \times D$ into one list—e.g., $7 \times 7 \times 512 \to \mathbf{25{,}088}$ numbers—with **zero information loss**; safe *here* because convolutions already extracted spatial meaning!).

Next, a **funnel-shaped** stack of dense layers (e.g., $4{,}096 \to 1{,}024 \to 256 \to C$) runs $\mathbf{y} = \text{ReLU}(\mathbf{W}\mathbf{x} + \mathbf{b})$ to distill evidence down to $C$ raw scores (**logits**). Finally, **Softmax** ($\frac{e^{z_k}}{\sum_j e^{z_j}}$) turns logits into clean probabilities adding up to $1.0$.

## Transfer Learning & Fine-Tuning

Training a deep CNN from random weights on a tiny dataset (say $50$ medical scans) fails due to **data hunger** (needs millions of images), **huge GPU cost**, and **wasted work relearning universal edges**.

**Transfer Learning** solves this by taking a **pre-trained model** already trained on a massive **source domain** like **ImageNet** ($>1.2\text{ million}$ images, $1{,}000$ classes) and adapting it to your **target domain**:
1. **Feature Extraction (Freeze Backbone):** Lock all convolutional weights (`requires_grad = False`), chop off the old $1{,}000$-class head, attach a fresh head for your classes, and train *only* the new head. Fast, cheap, low overfitting!
2. **Fine-Tuning (Selective / Full Unfreezing):** Unfreeze deeper (or all) backbone layers so high-level detectors adapt gently to your domain while universal early edge filters stay stable.

> [!warning] Golden Rule of Fine-Tuning: Use a VERY Small Learning Rate!
> A brand-new random head sends huge, noisy early gradients. Pair that with a high learning rate on unfrozen layers, and you will smash the pre-trained visual knowledge you borrowed!

| Target Dataset Size | High Similarity to ImageNet *(e.g., new dog breeds)* | Low Similarity *(e.g., medical ultrasound scans)* |
| :--- | :--- | :--- |
| **Small Dataset** | **Feature Extraction:** Freeze entire backbone; train only the new head. | **Selective Freezing:** Freeze only earliest universal edge layers; retrain deeper layers + head. |
| **Large Dataset** | **Fine-Tuning:** Unfreeze deep/all layers and train gently with a tiny LR. | **Deep Fine-Tuning or Train from Scratch** (if dataset & GPU budget are truly massive). |

*(Always verify that your target preprocessing matches the pre-trained model's! Transfer learning also powers NLP/sequence models, not just vision.)*

---

# 2.3 Honest Evaluation Metrics & CNN Regularization

## Confusion Matrix & Why Accuracy Lies on Imbalanced Data

A **confusion matrix** compares predicted labels vs. **ground truth** (extends to $C \times C$ for multi-class):
- **True Positive ($TP$):** Correctly caught positive.
- **True Negative ($TN$):** Correctly rejected negative.
- **False Positive ($FP$ — Type I error):** False alarm ("crying wolf").
- **False Negative ($FN$ — Type II error):** Missed real case!

> [!warning] The Accuracy Paradox ($1\%$ Fraud Example!)
> **Accuracy** $= \frac{TP + TN}{\text{Total}}$ is trustworthy **only on balanced datasets**. If only $1\%$ of bank transactions are fraud, a lazy broken model that screams "No Fraud!" every single time scores **$99\%$ Accuracy** while catching **$0\%$ of actual fraud** ($\text{Recall} = 0\%$)!

| Metric | Formula | Plain-English Meaning | Prioritize When... |
| :--- | :---: | :--- | :--- |
| **Accuracy** | $\frac{TP+TN}{TP+TN+FP+FN}$ | Overall % right | Classes are strictly balanced |
| **Precision** | $\frac{TP}{TP+FP}$ | Of everything flagged positive, how many truly were? | **False alarms ($FP$) hurt most:** spam filters, invasive medical alerts, legal flags |
| **Recall** *(Sensitivity)* | $\frac{TP}{TP+FN}$ | Of all real positives, how many did we catch? | **Missed cases ($FN$) are catastrophic:** pneumonia X-rays, fraud, nuclear safety |
| **$F_1$ Score** | $2 \cdot \frac{\text{Precision} \cdot \text{Recall}}{\text{Precision} + \text{Recall}}$ | **Harmonic mean** of Precision & Recall | Imbalanced data / medical scans where *both* errors matter! |

**Why harmonic mean ($F_1$) beats a simple average?** Suppose a broken classifier gets $\text{Precision} = 100\%$ and $\text{Recall} = 0\%$. A regular average gives a misleading **$50\%$**, whereas $F_1 = 2 \cdot \frac{1 \times 0}{1 + 0} = \mathbf{0\%}$—instantly exposing total failure! Raising your decision threshold boosts Precision (hurts Recall); lowering it boosts Recall (hurts Precision). *(Note: **ROC curves** plot Sensitivity/Recall against $1 - \text{Specificity}$ [where Specificity $= \frac{TN}{TN+FP}$] across thresholds, though Precision/Recall/$F_1$ often track operational risk more directly under heavy imbalance.)*

## Three Key CNN Regularizers Against Overfitting

1. **Dropout (Breaking Co-Adaptation):** Without it, neurons form brittle "crutch teams" (**co-adaptation**). During training, Dropout randomly zeroes hidden neurons (classic $p = 0.5$ in dense heads, though engineers often start at $10\%$–$15\%$) using a coin-flip (**Bernoulli**) mask so every neuron stands on its own. At test time, **all** neurons stay on (PyTorch uses *inverted dropout*, dividing active training values by $1 - p$ so test math stays clean), acting like an ensemble of sub-networks.
2. **Batch Normalization (BatchNorm):** As early weights update, inputs entering deeper layers constantly shift (**internal covariate shift**), wobbling gradients. BatchNorm stabilizes each mini-batch in **4 steps**:
   *(1) Receive mini-batch $\to$ (2) compute batch mean $\mu_B$ & variance $\sigma_B^2$ $\to$ (3) normalize $\hat{x}_i = \frac{x_i - \mu_B}{\sqrt{\sigma_B^2 + \epsilon}}$ ($\epsilon \approx 10^{-5}$ avoids dividing by $0$) $\to$ (4) rescale/shift via **learnable** $y_i = \gamma \hat{x}_i + \beta$ so the layer keeps full expressiveness.*
   At test time, it uses stored **running averages** (non-learnable moving averages). Bonus: allows **higher learning rates** and adds mild regularization!
3. **Data Augmentation:** Creates on-the-fly variations during training: **Geometric** (crops, rotations, flips, scaling $\to$ viewpoint invariance) and **Photometric** (brightness, contrast, color jitter $\to$ lighting robustness).
   > [!warning] Never Break Label Integrity!
   > Flipping a street photo horizontally still shows a valid road—but flipping a handwritten **`6`** turns it into a **`9`**, poisoning your labels!

---

# 2.4 PyTorch Lab: Scratch CNN vs. Pretrained ResNet-18 on CIFAR-10

This lab (`Module_2_EL_.ipynb`, run on CPU with `SEED = 42` across `random`, NumPy, and PyTorch) simulates a **low-data regime** using a stratified $4{,}000$-image subset ($3{,}000$ train / $1{,}000$ test) of **CIFAR-10** ($60{,}000$ tiny $32 \times 32$ RGB photos across $10$ classes).

**Smart Data Engineering:** Stream pixels as `uint8` ($1\text{ byte}$ vs. $8\text{-byte}$ `float64` = **$8\times$ less RAM**), call `gc.collect()`, fit one global `LabelEncoder` *before* stratified splitting, store labels as `torch.long` (required by `nn.CrossEntropyLoss`), and reshape lazily inside `CSVDataset`. Because pre-trained models demand matching inputs, two separate transform pipelines run on the *same* split:
- **`tf_small` (`SimpleCNN`):** Keeps native $32 \times 32$ + CIFAR-10 channel mean/std.
- **`tf_resnet` (`ResNet-18`):** Resizes to **$224 \times 224$** ($49\times$ more pixels!) + ImageNet mean/std ($x' = \frac{x - \mu_c}{\sigma_c}$).

**Shared Training Engine:** Both use `CrossEntropyLoss` (expects raw logits—no explicit Softmax!), `Adam` ($\eta = 10^{-3}$), $5$ epochs, sample-weighted epoch loss (so smaller trailing batches don't skew averages), and `model.eval()` + `@torch.no_grad()` + `.argmax(1)` on logits at test time. For ResNet-18, passing *only* unfrozen head weights (`params`) avoids wasting Adam memory on frozen layers.

**The Two Contenders:**
- **Model 1 — `SimpleCNN` (From Scratch):** Three VGG-style blocks (`Conv 3×3 p=1 -> BN -> ReLU` $\times 2$ + `MaxPool2d(2)`, widening channels $3 \to 32 \to 64 \to 128$ while shrinking $32\times 32 \to 4\times 4$) + `Flatten(2048)` + `Linear(2048->256)` + `ReLU` + `Dropout(0.5)` + `Linear(256->C)`.
  - Parameter rules: `Conv2d` $= (f^2 C_{\text{in}} + 1)C_{\text{out}}$, `BatchNorm2d` $= 2 C_{\text{out}}$, `Linear` $= (d_{\text{in}} + 1)d_{\text{out}}$.
  - For $C = 10$: **$815{,}018$ trainable params**—and `Linear(2048->256)` *alone* eats $524{,}544$ (**over $64\%$** of the entire model!).
- **Model 2 — `ResNet-18` (Feature Extraction):** Freeze all $\sim 11.18\text{M}$ ImageNet backbone weights (`requires_grad = False`), replace `resnet.fc` (`512 -> C`). For $C = 10$: only **$5{,}130$ trainable params** (**$159\times$ fewer!**). *CPU catch:* Upscaling to $224 \times 224$ still runs an $18$-layer forward pass per batch, taking $1{,}155\text{ s}$ ($\sim 19\text{ min}$) on CPU vs. $63\text{ s}$ for `SimpleCNN`!

> [!warning] Real-World Lab Catch: The Silent Label-Column Misalignment Bug!
> During the actual S3 CSV execution, assuming labels sat in column `0` (`df.iloc[:, 0]`) cast as `uint8` accidentally grabbed a **pixel brightness column ($0$–$255$)** instead of the $10$ CIFAR-10 classes! **Three instant clues exposed it:**
> 1. **Initial loss $\approx \ln(C)$:** Random guessing over $10$ classes starts near $\ln(10) \approx 2.30$; this run started at **$5.52$ / $5.83$**—matching $\ln(256) \approx \mathbf{5.55}$!
> 2. **Inflated heads:** `NUM_CLASSES = 256` ballooned ResNet's head to $131{,}328$ params and `SimpleCNN` to $878{,}240$.
> 3. **Memorizing pixel noise:** ResNet's train loss plunged ($5.83 \to 3.98$) while test accuracy stayed stuck at **$5.00\%$** (`SimpleCNN`: **$5.80\%$**).
>
> **Sanity-check habit:** Always print `df.head()`, assert `NUM_CLASSES == 10`, and check that Epoch 1 loss matches $\ln(C)$ before burning compute!

**Clean 10-Class Benchmark & 4 Core Takeaways:** With properly aligned labels, from-scratch `SimpleCNN` ($815\text{k}$ params) hits roughly **$50\%$–$65\%$** accuracy, while frozen `ResNet-18` ($5{,}130$ params) jumps to **$\ge 80\%$**—proving **(1)** transfer learning dominates low-data regimes, **(2)** fewer trainable weights curb overfitting, **(3)** preprocessing must strictly match pretraining, and **(4)** early schema/loss sanity checks prevent silent failures.

---

# Quick Exam Cheat Sheet

## Plain-English Word List

| Term | Simple Meaning |
| :--- | :--- |
| **Pixel / Channel / Tensor** | Single brightness dot / one 2-D plane (RGB color or hidden feature map) / multi-D number block. |
| **Convolutional Filter (Kernel)** | Small learnable weight window ($3\times 3$, $5\times 5$) that slides across an image spanning all input channels. |
| **Weight Sharing** | Reusing the exact same filter weights at every spatial spot—slashes parameter count massively. |
| **Activation (Feature) Map** | 2-D heatmap output showing where a filter found strong matches. |
| **Stride / Valid vs. Same Padding** | Filter step size / no border (shrinks) vs. zero border keeping exact input size ($p=(f-1)/2$ at $s=1$). |
| **Receptive Field** | Region of raw input pixels that mathematically influences one neuron (grows deeper via pooling). |
| **Max / Avg / Global Avg Pooling** | Parameter-free downsampling taking local peak / local mean / entire-channel mean into 1 scalar. |
| **Equivariance vs. Invariance** | Output shifts with input (conv alone) vs. output stays unchanged under small shifts (conv + pooling). |
| **Backbone vs. Head** | Convolutional feature extractor vs. task-specific predictor (flatten/GAP + dense + Softmax). |
| **Transfer Learning / Freezing** | Reusing ImageNet-pretrained weights on a new task / locking layers (`requires_grad=False`). |
| **Accuracy Paradox** | High accuracy (e.g., $99\%$) hiding $0\%$ recall on rare classes like $1\%$ fraud. |
| **Precision / Recall / $F_1$** | Positive purity (low $FP$) / detection completeness (low $FN$) / harmonic mean catching failure in either. |
| **Dropout / Co-Adaptation** | Random training-time neuron shutoff breaking brittle neuron teamwork. |
| **BatchNorm / Internal Covariate Shift** | Per-batch normalize + learnable $\gamma, \beta$ stabilizing shifting hidden-layer distributions. |

## How to Answer Typical Subjective Exam Questions

1. **"Why do dense MLPs fail on images, and how do CNNs solve each flaw?"** — Show a $256\times 256$ image ($65{,}536$ pixels; $65.5\text{M}$ Layer-1 weights): flattening destroys 2-D proximity, explodes parameters/overfitting, and breaks under object shifts. CNNs fix all three via **local receptive fields + weight sharing**, a **spatial hierarchy** (edges $\to$ parts $\to$ objects), and **convolution (equivariance) + pooling (invariance)**.
2. **"Compute output size & filter weights, and compare Max, Average, and Global Average Pooling."** — State $n_{\text{out}} = \lfloor\frac{n + 2p - f}{s}\rfloor + 1$ and remember filters span **all** $C_{\text{in}}$ channels (e.g., $5\times 5$ on RGB $= 75$ weights; $32\times 32\times 3$ with six $5\times 5$ valid stride-1 filters $\to 28\times 28\times 6$). Contrast Max (sharp peaks, noise suppression), Average (smooth textures), and GAP (0-parameter spatial collapse replacing massive dense heads).
3. **"Compare Feature Extraction vs. Fine-Tuning and decide using the 2×2 Transfer Learning Matrix."** — Explain freezing the ImageNet backbone (`requires_grad=False`) + new head (Feature Extraction: best for small + similar datasets) vs. unfreezing deeper/all layers with a **very small learning rate** (Fine-Tuning: large + similar, or selective freezing for small + dissimilar). Warn that high LR destroys pre-trained features!
4. **"Why can 99% accuracy be terrible, and when do you pick Precision, Recall, or $F_1$?"** — Give the $1\%$ fraud paradox ($99\%$ accuracy, $0\%$ recall) and $100\%$ Precision / $0\%$ Recall example (arithmetic mean $50\%$ vs. harmonic **$F_1 = 0\%$**). Map **Precision** to costly false alarms (spam, legal flags), **Recall** to deadly misses (pneumonia X-rays, fraud), and **$F_1$** to imbalanced domains needing both.
5. **"Explain Dropout, BatchNorm, Data Augmentation, and how to catch a silent label bug like in the CIFAR-10 lab."** — Detail Dropout (breaks co-adaptation, inverted scaling), BatchNorm (4-step normalize + $\gamma, \beta$ + running test stats), and Augmentation (geometric + photometric while preserving **label integrity**—no flipping `6` into `9`!). Cite the lab's $256$-class bug exposed by Epoch 1 loss $\approx \ln(256) \approx 5.55$ instead of $\ln(10) \approx 2.30$.
