> [!info] Lean Exam Briefing
> **The Big Picture:** Dense neural networks break down on images because flattening pixels destroys 2D geometry and blows up parameter counts; Convolutional Neural Networks (CNNs) solve this by reusing tiny sliding filters to build a hierarchy of visual features, pairing cleanly with transfer learning, imbalance-aware metrics, and smart regularisation to perform reliably even with limited data.
> **Read Time:** ~7 min | **Full Deep-Dive:** [Open Original Note](<../../Trimester 4/Deep Learning/Week 2 - Convolutional Neural Networks (CNNs).md>)

# The Big Picture: What This Week Is Really About

Imagine handing a photograph to a standard Week 1 fully connected network. To even accept the image, that network demands you chop the 2D grid into one giant, flat ribbon of numbers—throwing away which pixels sit next to which, exploding your weight count into the tens of millions, and forgetting how to recognize a cat the instant it steps three pixels to the left. Week 2 is the story of how deep learning fixed that mistake by redesigning neural networks around how images actually work.

Across four connected sections, you'll follow a clean engineering arc. First (**2.1**), we build the core CNN toolbox—sliding filters, padding, stride, and pooling—to extract spatial features without drowning in weights. Next (**2.2**), we bolt a decision-making head onto those features and discover a massive shortcut: **transfer learning**, where instead of training from scratch on tiny datasets, we borrow visual knowledge from giant pretrained models. Then (**2.3**), because good models can still lie on skewed data or memorize training noise, we bring in honest evaluation metrics (beyond misleading accuracy) and three frontline regularisers. Finally (**2.4**), we step into a real PyTorch lab on CIFAR-10 comparing a from-scratch VGG-style CNN against pretrained ResNet-18—complete with a classic real-world plot twist where a silent CSV bug hijacked the labels and taught an unforgettable debugging lesson.

---

# 2.1 CNN Architecture and Feature Extraction

## Why Flat Dense Networks Fail on Images

To a computer, a grayscale image is a 2D grid of pixel intensities (usually integers in $[0, 255]$) of shape $H \times W$. A color image stacks three of those planes—Red, Green, and Blue (**RGB**)—into a 3D tensor of shape $H \times W \times 3$, where each plane is a **channel**.

Feed that 3D grid into a standard dense layer and three things immediately go wrong:

1. **Spatial Geometry Gets Shredded:** Dense layers only read 1D vectors, so the image has to be flattened row by row. Pixels sitting right above and below each other suddenly land $W$ indices apart, erasing local edges, corners, and contours.
2. **Parameter Explosion, Overfitting, and Compute Pain:** In the worked example, flattening a modest $256 \times 256$ grayscale image produces $65{,}536$ inputs (or $196{,}608$ for RGB). Connecting that grayscale vector to just $1{,}000$ hidden neurons costs **65.5 million weights in the very first layer alone** ($O(H \cdot W \cdot C \cdot d_{\text{hidden}})$). With that many knobs to turn, the network happily memorizes pixel noise while chewing through memory and compute.
3. **The Location Problem:** Because each pixel coordinate owns its own private weights, shifting an object horizontally or vertically—a geometric **translation**—sends it into a totally different set of weights. The network has to relearn the same object at every position.

## The CNN Breakthrough: Local Filters, Weight Sharing, and Hierarchy

CNNs dodge all three traps with three elegant ideas. First, instead of staring at the entire image at once, a **convolutional filter** (or **kernel**) is a tiny learnable patch—typically $3 \times 3$ or $5 \times 5$—that slides across the image, inspecting a **local receptive field** at a time. Second, through **weight sharing**, the *exact same* filter weights are reused at every position. Detecting a vertical edge anywhere in the frame now takes only $3 \times 3 = 9$ spatial weights regardless of image size, slashing parameters and curing the location problem.

Third, stacking convolutional layers creates a **spatial hierarchy of vision**:
- **Early layers** spot low-level building blocks—edges, corners, colors, contrast shifts.
- **Middle layers** stitch those primitives into textures, shapes, and motifs (fur patterns, wheel spokes, eye contours).
- **Deep layers** assemble motifs into high-level semantic objects (faces, vehicles, animals).

There is a subtle distinction worth keeping sharp for exams. A standalone convolutional layer gives you **translation equivariance**—shift the input image by $10$ pixels and the output activation simply shifts by $10$ pixels. Practical **translation invariance** (where the representation stays steady despite small shifts) only emerges when we pair convolutions with **pooling layers**.

> [!note] Two Overloaded Words to Keep Straight
> - **"Kernel":** In CNNs, it's a small learnable grid of weights (synonymous with *filter*)—*not* a CUDA GPU compute routine or an SVM similarity function.
> - **"Channel":** At the input, channels are physical color planes ($1$ grayscale, $3$ RGB). Inside hidden layers, channels are the stacked 2D outputs produced by different learned filters.

## Inside a Convolutional Layer: Filters, Stride, and Padding

At each stop on the image, a filter computes an element-wise dot product and sums the result into a single number: high values mean a strong feature match, low values mean no match. Technically, PyTorch performs **cross-correlation** (sliding without flipping the filter), which is mathematically harmless here because backpropagation learns the filter weights from scratch anyway.

One rule students frequently forget: **every filter always spans the full input channel depth $C_{\text{in}}$**. In the RGB worked example, a single $5 \times 5$ filter on a $3$-channel color image isn't $25$ weights—it's a $5 \times 5 \times 3$ block containing **$75$ learnable weights** (plus $1$ optional bias), blending Red, Green, and Blue together at once.

Don't confuse the **filter** with the **activation map** (or **feature map**). The filter is the stored block of learnable weights; the activation map is the transient 2D output grid created each forward pass. Run a bank of distinct filters (say, different detectors lighting up on the top loop versus the stem of a handwritten $9$), stack their maps along the depth axis, and you get a 3D output volume. Textbooks write these channels-last ($H \times W \times C$), while PyTorch stores channels-first $(C, H, W)$—or batched $(B, C, H, W)$.

Two hyperparameters control how the filter moves and handles edges:
- **Stride ($s$):** The pixel step size. $s = 1$ moves one pixel at a time (maximum detail, heavier compute); $s = 2$ leaps two pixels at a time, cutting height and width roughly in half.
- **Padding ($p$):** Without a border, interior pixels get visited over and over while edge pixels barely participate, and every layer shrinks the image until deep maps vanish (the **boundary problem**). CNN padding wraps a 2D border of zeros around the frame (unlike NLP sequence padding, which appends dummy tokens to equalize sentence lengths).

Both combine into one headline formula for output height or width (applied per axis if non-square):

$$
n_{\text{out}} = \left\lfloor \frac{n + 2p - f}{s} \right\rfloor + 1
$$

In plain English, this just says: add the border padding to both sides of the image size $n$, subtract the filter width $f$ to see how far the window can slide, divide by your step size $s$ (dropping any partial leftover fit), and add $1$ for the starting position.

| Padding Mode | Setup | Effect on Spatial Size | Best For |
| :--- | :--- | :--- | :--- |
| **Valid Padding** | No border ($p = 0$) | Shrinks each layer | When shrinking is fine and border pixels aren't critical |
| **Same Padding** | $p = (f - 1)/2$ (for $s = 1$) | Preserves exact $H$ and $W$ | Deep networks where border cues and resolution matter |

Put it all together and every convolutional layer follows the same four-step rhythm: **Input Volume $\to$ Filter Bank Convolution $\to$ ReLU ($\max(0, z)$) to kill negative anti-matches $\to$ Stacked Output Volume**. In the worked example, passing a $32 \times 32 \times 3$ image through six $5 \times 5 \times 3$ filters with valid padding ($p = 0$) and $s = 1$ produces a $28 \times 28 \times 6$ output volume.

## Pooling: Compressing Space and Growing Vision

Once a convolutional layer spots features, **pooling layers** step in to summarize local neighborhoods. Crucial fact: pooling has **zero learnable weights** and operates independently on each channel—shrinking $H$ and $W$ while keeping depth $C$ untouched. Why bother? Four payoffs: better **translation invariance**, **spatial compression** (less memory and compute), less **overfitting** to tiny pixel quirks, and **larger receptive fields**. Because pooling shrinks the grid, a simple $3 \times 3$ filter four layers deep ends up effectively seeing roughly a $64 \times 64$ patch of the original image!

| Pooling Type | How It Works | What It Keeps & Suppresses | Typical Role |
| :--- | :--- | :--- | :--- |
| **Max Pooling** | Outputs the largest value per window (e.g., $2 \times 2$, $s = 2$) | Keeps peak feature presence; actively suppresses weak noise | Default intermediate downsampler in AlexNet, VGG, ResNet |
| **Average Pooling** | Outputs the arithmetic mean per window | Preserves diffuse textures and smooth spatial continuity | Dense tasks like image segmentation and captioning |

Modern classifiers also lean heavily on **Global Average Pooling (GAP)** right at the end of the feature extractor: it averages an entire $H \times W$ plane into a single number—collapsing $(512, 7, 7)$ straight into a $512$-D vector with zero parameters. (As for picking stride, padding, and pooling type on a real project, there is no universal magic setting—you tune them empirically on validation performance.)

```mermaid
flowchart LR
    A["Input Image (H x W x C)"] --> B["Conv + ReLU (Extract Features)"]
    B --> C["Pooling (Downsample Space)"]
    C --> D["Flatten or GAP (3D to 1D)"]
    D --> E["Dense Head + Softmax (Class Probs)"]
```

---

# 2.2 CNN Classification and Transfer Learning

## From 3D Feature Maps to Class Probabilities

Modern vision networks split cleanly into two parts: a **backbone** (the convolutional base / featurizer that extracts spatial features) and a task-specific **head** bolted on the end. For classification, the head needs to weigh evidence from *all* corners of the image together—ear shape up top, fur in the middle, paws below—to pick a class.

That means bridging a 3D feature volume down to a 1D vector, either with GAP (like ResNet) or a **Flattening Layer**. Flattening simply unrolls $H \times W \times D$ into one long vector with **zero information loss** (for example, $7 \times 7 \times 512$ becomes $25{,}088$ numbers). Notice the huge contrast with Section 2.1: flattening *raw pixels at the input* ruins spatial structure, whereas flattening *after* the convolutional backbone only rearranges already-extracted semantic features.

From there, the classification head stacks **fully connected (dense) layers** in a **funnel shape** (narrowing, say, $4{,}096 \to 1{,}024 \to 256 \to C$), using ReLU inside hidden layers for non-linearity. The final linear layer emits unbounded raw scores called **logits**, and **Softmax** turns those logits into a clean probability distribution summing to $1.0$ across all $C$ classes.

## Transfer Learning: Don't Reinvent the Edge Detector

Once you see how neatly a CNN splits into backbone and head, an obvious question pops up: *why train all those edge, corner, and texture filters from scratch every single time?* Training from zero on a small dataset (say, $50$ medical scans) hurts in three ways: it demands millions of labeled images, burns weeks of GPU time, and wastes effort relearning the exact same universal early visual primitives.

**Transfer learning** takes a shortcut. You grab a **pretrained model** already trained on a massive **source domain**—most famously **ImageNet** (over $1.2\text{ million}$ images across $1{,}000$ classes)—and adapt it to your **target domain**:
1. Keep the pretrained convolutional **backbone** and **freeze** its weights (`requires_grad = False` in PyTorch so backpropagation leaves them untouched).
2. Rip off the old $1{,}000$-class head, attach a fresh head sized to your target classes, and train on your data.

You have two ways to dial how much you adapt:
- **Feature Extraction:** Keep the entire backbone frozen and train only the new head. Fast, low compute, minimal overfitting.
- **Fine-Tuning:** Unfreeze deeper (or all) backbone layers so they gently adapt alongside the head for maximum accuracy.

> [!warning] The Fine-Tuning Learning Rate Trap
> Whenever you unfreeze pretrained backbone layers, **always use a very small learning rate**. A high learning rate sends big, noisy gradients from your freshly initialized head straight back into the backbone and catastrophically overwrites the visual features it already learned.

Which strategy should you pick? Match it to your dataset size and how close your task looks to ImageNet:

| Target Dataset Size | High Task Similarity (e.g., new animal breed) | Low Task Similarity (e.g., medical ultrasound) |
| :--- | :--- | :--- |
| **Small Dataset** | **Feature Extraction:** Freeze the entire backbone; train only the new head. Fast and safe from overfitting. | **Selective Freezing:** Freeze only the earliest universal edge layers; retrain deeper layers plus the new head. |
| **Large Dataset** | **Fine-Tuning:** Unfreeze deeper/all layers with a very small learning rate to push accuracy highest. | **Deep Fine-Tuning or From Scratch:** Fine-tune deeply—or train from scratch if data and budget are huge. |

Before shipping a pretrained model, verify that your target data aligns with its source domain and input preprocessing—and remember this pretrain-then-adapt pattern isn't just for vision; it powers sequence and language models too.

---

# 2.3 CNN Evaluation Metrics and Regularisation

## Why Accuracy Lies (and What to Measure Instead)

Once your CNN starts making predictions, how do you know if it's actually good? Start with the **confusion matrix**, which sorts predictions against ground truth into four buckets (and expands to $C \times C$ for multiclass tasks): **True Positives ($TP$)**, **True Negatives ($TN$)**, **False Positives ($FP$, Type I error / false alarm)**, and **False Negatives ($FN$, Type II error / missed hit)**.

Overall **accuracy** ($\frac{TP + TN}{\text{total}}$) looks comforting—until your classes are imbalanced. In the classic **1% fraud** worked example, a completely broken model that ignores every feature and always yells "no fraud!" still scores **99% accuracy** while catching **0%** of actual fraud. That's why accuracy is trustworthy *only* on balanced datasets.

When errors carry unequal costs, switch to targeted metrics:

| Metric | Plain-English Question | Error It Punishes Most | Use It When... |
| :--- | :--- | :--- | :--- |
| **Accuracy** | Overall, how often was I right? | Both equally (breaks on skew) | Classes are strictly balanced |
| **Precision** | Of everything I flagged positive, how much really was? | False Positives ($FP$, Type I) | False alarms hurt (spam filters, invasive medical alerts, legal flags) |
| **Recall** | Of all real positives out there, how many did I catch? | False Negatives ($FN$, Type II) | Misses are catastrophic (pneumonia X-rays, fraud, safety monitoring) |
| **$F_1$ Score** | Are Precision and Recall *both* healthy? | Collapse in *either* $FP$ or $FN$ | Imbalanced datasets where both misses and false alarms matter |

Raising your decision threshold boosts precision while hurting recall (and lowering it does the opposite). The **$F_1$ score** balances them using their **harmonic mean**:

$$
F_1 = 2 \cdot \frac{\text{Precision} \cdot \text{Recall}}{\text{Precision} + \text{Recall}}
$$

In plain English, because Precision and Recall are multiplied in the numerator, **$F_1$ collapses toward zero if either one fails**. In the worked example, a model with $100\%$ precision and $0\%$ recall gets a flattering $50\%$ simple average—but a brutal $0\%$ $F_1$, exposing the failure immediately. (You may also hear about **ROC curves**, which plot sensitivity/Recall against $1 - \text{specificity}$ across thresholds; they're great for threshold analysis, though Precision, Recall, and $F_1$ often reflect operational trade-offs more directly in imbalanced medical imaging.)

## Three Regularisers That Stop Overfitting

Even with honest metrics, a deep CNN has enough capacity to memorize lighting quirks and background noise—giving near-perfect training accuracy alongside terrible test accuracy. **Regularisation** fixes that by nudging training toward simpler, more robust patterns. Week 2 relies on three workhorses:

1. **Dropout (Break Co-Adaptation):** Sometimes neurons get lazy and only work when specific neighbor neurons fire together (**co-adaptation**). During training, Dropout randomly switches off each hidden neuron with probability $p$ via a Bernoulli mask (classically $p = 0.5$ in dense heads, though practitioners often start around $10\%$–$15\%$ and tune). Every surviving neuron is forced to learn useful features on its own. At test time, every neuron stays *on*—PyTorch uses *inverted dropout*, dividing active training values by $1 - p$ so inference needs no extra rescaling—effectively mimicking an ensemble of smaller networks.
2. **Batch Normalisation (Stabilise Internal Flow):** As early weights update, the distribution of activations fed into deeper layers constantly shifts (**internal covariate shift**), destabilizing gradients. **BatchNorm** stabilizes each mini-batch in four steps: take the batch inputs, compute batch mean $\mu_B$ and variance $\sigma_B^2$, normalize to zero mean and unit variance, and then apply *learnable* scale ($\gamma$) and shift ($\beta$) so the layer keeps full expressive power. At test time, it swaps in non-learnable **running statistics** tracked during training. Payoff: significantly higher learning rates, faster convergence, and mild built-in regularisation from batch noise.
3. **Data Augmentation (Free Diversity):** Generate slightly modified copies of training images on the fly—**geometric** tweaks (random crops, rotations, scaling, flips) for spatial invariance, and **photometric** tweaks (brightness, contrast, color jitter) for lighting and sensor robustness.

> [!warning] Don't Break Your Labels While Augmenting
> Every augmentation must be **label-preserving**. Flipping a road scene horizontally is great for autonomous driving—flipping handwritten digits turns a **$6$** into a **$9$** and poisons your labels.

---

# 2.4 Experiential Learning: From-Scratch CNN vs. Transfer Learning on CIFAR-10

## The Head-to-Head Experiment Setup

To see Sections 2.1–2.3 in action, the lab (`Module_2_EL_.ipynb`) simulates a **low-data regime** using a class-balanced slice of **CIFAR-10** ($4{,}000$ of its $60{,}000$ images: $3{,}000$ train, $1{,}000$ test, all $32 \times 32$ RGB across $10$ classes). It streams rows from S3 in compact `uint8` format ($8\times$ less RAM than `float64`), calls `gc.collect()`, fits one global `LabelEncoder` *before* doing a stratified split (so both splits share class balance and consistent IDs), wraps everything in a lazy `CSVDataset` (casting labels to `torch.long` for `CrossEntropyLoss`), and seeds Python, NumPy, and PyTorch separately (`SEED = 42`) for fair reproducibility.

Two crucial engineering details keep the comparison honest:
- **Matching Preprocessing Pipelines:** Both models read the *exact same* images through different `torchvision.transforms` pipelines. `SimpleCNN` gets native $32 \times 32$ inputs normalized with CIFAR-10 stats; `ResNet-18` gets images upscaled to **$224 \times 224$** ($49\times$ more pixels!) and normalized with **ImageNet** mean/std so its frozen early filters see the exact activation scale they were calibrated for.
- **Shared Training & Eval Engine:** Both train for $5$ epochs using `CrossEntropyLoss` (which expects **raw logits**, no extra Softmax layer!) and `Adam` ($\text{lr} = 10^{-3}$), with an optional `params` argument so Adam skips tracking frozen weights. Training enables `model.train()` and computes sample-weighted epoch loss; evaluation uses `@torch.no_grad()`, `model.eval()`, and `.argmax(1)` straight on raw logits (since Softmax is monotonic, the winner is identical).

## Meet the Two Contenders

| Feature | Model 1: `SimpleCNN` (From Scratch) | Model 2: Pretrained `ResNet-18` (Feature Extraction) |
| :--- | :--- | :--- |
| **Architecture** | 3 VGG-style blocks (two $3 \times 3$ `Conv-BN-ReLU` + `MaxPool2d(2)`); channels $3 \to 32 \to 64 \to 128$; spatial $32 \to 16 \to 8 \to 4$; Flatten ($2{,}048$) $\to$ `Linear(256)` + `Dropout(0.5)` $\to C$ | ImageNet-1K pretrained backbone ($\approx 11.18\text{M}$ params **frozen**) + new `resnet.fc` (`Linear(512 -> C)`) |
| **Input Resolution** | $32 \times 32 \times 3$ | $224 \times 224 \times 3$ ($49\times$ more pixels) |
| **Trainable Params ($C = 10$)** | **$815{,}018$** (over $64\%$ sit in `Linear(2048 -> 256)` alone!) | **$5{,}130$** (**$159\times$ fewer!**) |
| **CPU Wall-Clock Time** | **$63\text{ s}$** | **$1{,}155\text{ s}$** ($\approx 19.3\text{ min}$) |
| **Clean $10$-Class Expected Accuracy** | $\approx 50\%$–$65\%$ | **$\approx 80\%+$** |

Notice the neat systems trade-off hiding in that table: even though ResNet-18 backpropagates gradients through only a tiny linear head, every batch still executes a full $18$-layer forward pass at $224 \times 224$—explaining why CPU runtime jumped nearly $20\times$ (easily mitigated on GPU or by caching frozen backbone features offline).

## The Plot Twist: Diagnosing a Silent Data Bug

When the notebook actually ran on S3 data, *both* models bombed—`SimpleCNN` hit **$5.80\%$** test accuracy and `ResNet-18` hit **$5.00\%$**! Why? One stdout line cracked the case: `Detected 256 unique classes: [0, 1, 2, ..., 255]`. Assuming the class label sat in CSV column `0` while reading as `uint8` had silently grabbed a **pixel intensity column** instead of the $10$ CIFAR-10 labels!

Three quantitative fingerprints gave the bug away immediately:
1. **Epoch 1 Loss Scale:** Random guessing across $C$ classes gives cross-entropy loss $-\ln(1/C) = \ln(C)$. For $10$ classes, that's $\approx 2.30$; for $256$, it's **$\ln(256) \approx 5.55$**—matching the observed Epoch 1 losses ($5.5191$ and $5.8286$).
2. **Inflated Head Sizes:** `NUM_CLASSES = 256` silently ballooned `SimpleCNN` from $815{,}018$ to $878{,}240$ params and `ResNet-18`'s head from $5{,}130$ to $131{,}328$.
3. **Pure Noise Memorization:** `ResNet-18`'s training loss fell fast ($5.83 \to 3.98$) while test accuracy stayed stuck at $5.00\%$—its $131\text{k}$-parameter head just memorized spurious patterns across $\approx 12$ samples per fake class.

> [!summary] Four Takeaways to Carry Into the Exam (and Real Projects)
> 1. **Transfer learning dominates low-data vision:** With properly aligned $10$-class labels, frozen `ResNet-18` hits $\approx 80\%+$ while from-scratch `SimpleCNN` lags around $50\%$–$65\%$.
> 2. **Fewer trainable weights curb overfitting:** $5{,}130$ vs. $815{,}018$ parameters focuses learning cleanly on separating classes.
> 3. **Always match pretrained preprocessing:** Wrong resolution or normalization breaks frozen backbone filters.
> 4. **Run sanity checks before burning compute:** Inspect `df.head()`, confirm `NUM_CLASSES`, and check that Epoch 1 cross-entropy loss is near $\ln(C)$ before walking away from a $19$-minute training run.

*(Up next in Week 3: scaling depth with landmark architectures like AlexNet, VGG, and ResNet—plus swapping classification heads for YOLO object detection and U-Net segmentation.)*

---

# Exam Cheat Sheet: Key Points to Write

## Key Terms & Plain-English Meanings

| Term / Acronym | Plain-English Meaning |
| :--- | :--- |
| **Filter / Kernel** | Small learnable weight block (e.g., $3 \times 3 \times C_{\text{in}}$) that slides across an input to detect a local pattern |
| **Weight Sharing** | Reusing the exact same filter weights at every spatial location, slashing parameter counts |
| **Activation / Feature Map** | Transient 2D grid produced by sliding one filter across an input volume |
| **Stride ($s$)** | Step size (in pixels) between consecutive filter placements |
| **Valid vs. Same Padding** | Valid ($p = 0$) shrinks output; Same ($p = (f - 1)/2$ at $s = 1$) preserves input size |
| **Receptive Field** | Region of raw input pixels that mathematically influences a neuron's activation |
| **GAP** | Global Average Pooling — averages each $H \times W$ channel map into a single scalar (zero params) |
| **Backbone vs. Head** | Convolutional feature extractor (backbone) paired with a task-specific output module (head) |
| **Logits & Softmax** | Unbounded raw class scores (logits) converted into probabilities summing to $1.0$ by Softmax |
| **Transfer Learning** | Reusing a pretrained source-domain backbone (e.g., ImageNet) for a new target task |
| **Feature Extraction vs. Fine-Tuning** | Freezing the entire backbone (train head only) vs. unfreezing deeper/all layers with a very small LR |
| **Precision / Recall / $F_1$** | Positive-prediction purity / real-positive catch rate / harmonic mean of both |
| **Dropout** | Randomly zeros hidden units during training to break neuron co-adaptation |
| **BatchNorm** | Normalizes mini-batch activations ($\mu_B, \sigma_B^2$) + learnable $\gamma, \beta$ to stabilize training |
| **Internal Covariate Shift** | Constant shift in layer input distributions as earlier weights update during training |

## If Asked in the Exam

1. **Why do CNNs outperform dense networks on images?**
   Hit the three dense failures (flattening destroys 2D topology/proximity; $O(H \cdot W \cdot C \cdot d_{\text{hidden}})$ parameter explosion $\to$ overfitting/compute cost; no translation invariance) and pair each with the CNN fix (local receptive fields + weight sharing, spatial hierarchy of features, pooling for translation invariance). Mention the $256 \times 256 \to 65.5\text{M}$ first-layer weight example.
2. **Compute output dimensions or parameter counts of a CNN layer.**
   Quote $n_{\text{out}} = \lfloor (n + 2p - f)/s \rfloor + 1$ per spatial axis. Remember: filter depth *always* equals $C_{\text{in}}$ (so `Conv2d` params = $(f^2 C_{\text{in}} + 1) C_{\text{out}}$, `BatchNorm2d` = $2 C_{\text{out}}$, `Linear` = $(d_{\text{in}} + 1) d_{\text{out}}$), and pooling has **zero** weights and keeps $C$ unchanged.
3. **When should you use feature extraction, fine-tuning, selective freezing, or training from scratch?**
   Draw the $2 \times 2$ **Dataset Size $\times$ Task Similarity** matrix. Stress freezing with `requires_grad = False`, passing only trainable weights to the optimizer, and using a **very small learning rate** during fine-tuning.
4. **Which metric fits an imbalanced medical/fraud problem—and why not accuracy?**
   Explain the **1% fraud accuracy paradox** ($99\%$ accuracy, $0\%$ recall). Tie Precision to costly $FP$ (Type I), Recall to catastrophic $FN$ (Type II), and $F_1$ (harmonic mean) to balanced failure detection (mention $100\%$ P + $0\%$ R $\to F_1 = 0\%$ vs. $50\%$ simple mean).
5. **Explain the three CNN regularisers and key PyTorch/lab pitfalls.**
   Define Dropout (co-adaptation, inverted dropout at train vs. eval), BatchNorm (4-step pipeline, $\gamma/\beta$ + running stats, higher LR), and Augmentation (geometric vs. photometric + label integrity). Cite the lab: CIFAR-10 vs. ImageNet preprocessing mismatch, raw logits into `CrossEntropyLoss`, and catching label bugs via initial loss $\approx \ln(C)$.

## Common Traps to Avoid

- **Equivariance $\neq$ invariance:** Convolution alone is translation *equivariant*; pooling helps create practical translation *invariance*.
- **Forgetting filter depth:** A $5 \times 5$ filter on an RGB image has $5 \times 5 \times 3 = 75$ weights, *not* $25$.
- **Putting `nn.Softmax()` before `nn.CrossEntropyLoss()`:** PyTorch's `CrossEntropyLoss` fuses `LogSoftmax` + `NLLLoss` and expects **raw logits**.
- **Blind augmentations & blind training runs:** Never flip digits that change meaning ($6 \leftrightarrow 9$), and always check `NUM_CLASSES` plus Epoch 1 loss ($\approx \ln(C)$) before running long training jobs.
