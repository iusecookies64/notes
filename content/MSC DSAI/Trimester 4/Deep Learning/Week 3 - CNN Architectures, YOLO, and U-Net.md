Week 2 established the core primitives of Convolutional Neural Networks (CNNs): learnable filters, stride, padding, pooling, Batch Normalization, regularization, and transfer learning for whole-image classification. This week extends those primitives along two axes: **architectural scaling** (how backbones such as AlexNet, VGG, GoogLeNet, ResNet, DenseNet, and EfficientNet organize depth, filter geometry, and skip connectivity) and **task granularity** (moving from whole-image labels to real-time bounding-box **object detection** with YOLO and IoU/mAP evaluation, and to pixel-level **semantic segmentation** with U-Net), concluding with from-scratch PyTorch and Ultralytics implementations.

# 3.1 Evolution of CNN Architectures and AlexNet

## The Architectural Revolution in Computer Vision

### From Handcrafted Features to Deep Hierarchical Blueprints

Prior to $2012$, computer vision pipelines relied on **hand-crafted feature engineering**: fixed mathematical descriptors for edges, corners, or color histograms extracted manually and passed to a separate classifier. Training deep CNNs end-to-end on large natural-image datasets was widely considered infeasible due to optimization bottlenecks and limited compute. The convergence of GPU parallelism and large-scale labeled datasets (ImageNet) enabled networks to learn hierarchical visual representations directly from raw pixels—early layers extracting edges and textures, deeper layers composing object parts and complete objects. All modern vision backbones share Week 2's convolutional primitives; they differ in how they structure depth, kernel geometry, and inter-layer connectivity.

### LeNet-5: The Foundational CNN Template

Developed by Yann LeCun and colleagues for handwritten digit and document recognition, **LeNet-5** established the structural template still used by modern CNNs, dividing processing into a feature-extracting **backbone** and a task-specific **classification head**:

1. **Spatial Feature Extraction:** Two convolutional layers sliding learnable filters across the 2D input grid to extract local spatial patterns.
2. **Spatial Downsampling:** Two pooling layers interleaved between convolutions to reduce spatial height and width, building local shift **invariance** and reducing compute.
3. **Classification Head:** Fully connected layers mapping flattened spatial feature maps to final class predictions.

> [!note] The Enduring CNN Blueprint
> Every major vision backbone—from AlexNet and VGG to modern production architectures—preserves LeNet-5's core progression: convolutional layers for hierarchical feature extraction, pooling for spatial downsampling, and dense or global-pooled heads for prediction.

## AlexNet: The 2012 Deep Learning Turning Point

### ImageNet and the ILSVRC Stress Test

Progress beyond small grayscale digits stalled until **$2012$**, when **AlexNet** won the **ImageNet Large Scale Visual Recognition Challenge (ILSVRC)**. **ImageNet** comprises over $15\text{ million}$ labeled images; the ILSVRC benchmark subset contains **$1.2\text{ million}$ training images across $1{,}000$ object categories**, providing sufficient data volume alongside GPU compute to train deep architectures from raw pixels.

ILSVRC evaluates multi-class image classifiers using two error metrics:

- **Top-1 Error:** Percentage of test images where the model's single highest-probability prediction does not match the ground-truth label.
- **Top-5 Error:** Percentage of test images where the ground-truth label does not appear among the model's top five highest-probability predictions (e.g., predicting *Labrador retriever* first and *golden retriever* second on a *golden retriever* image counts as a top-1 miss but a top-5 hit).

### Layer-by-Layer Anatomy and Engineering Scale

AlexNet scaled LeNet-5 to **$8$ learned layers** (counting only layers with trainable weights, excluding parameter-free pooling and activation layers):

- **Five Convolutional Layers:** Layer $1$ uses large $11 \times 11$ kernels ($96$ filters), followed by ReLU and max pooling. Across the five stages (e.g., expanding to $384$ filters with padding $1$ in Conv3), max pooling shrinks spatial resolution while channel depth grows to encode higher-level object parts.
- **Three Fully Connected Layers:** Flattened spatial maps feed into two $4{,}096$-unit dense layers, terminating in a **$1{,}000$-way softmax classifier** that converts raw class scores (**logits**) into a probability distribution summing to $1$.

Standard from-scratch PyTorch implementations (Section 3.6) take $227 \times 227$ RGB inputs (whereas the original training pipeline sampled random $224 \times 224$ crops from $256 \times 256$ images). AlexNet contained approximately **$60\text{ million}$ parameters**, $650{,}000$ neurons, and $630\text{ million}$ connections, trained using Stochastic Gradient Descent (SGD) with momentum parallelized across two NVIDIA GPUs for roughly one week.

### ReLU: Breaking the Saturation Bottleneck

Earlier deep networks stalled because traditional **saturating non-linearities** (sigmoid, $\tanh$) flatten at large positive or negative inputs, driving their derivatives toward zero. During backpropagation, multiplying small local derivatives across layers shrinks gradients exponentially—the **vanishing gradient problem**. AlexNet replaced saturating activations with the **Rectified Linear Unit (ReLU)**.

> [!abstract] Definition: Rectified Linear Unit (ReLU)
> For any real-valued pre-activation input $x$, the Rectified Linear Unit is defined as:
> $$
> f(x) = \max(0, x)
> $$
> ReLU acts as the identity for positive inputs ($f'(x) = 1$ for $x > 0$) and clamps non-positive inputs to $0$.

Because $f'(x) = 1$ across the positive regime, gradients propagate backward without exponential attenuation. In published benchmarks, AlexNet with ReLU trained **$6\times$ faster** than an identical architecture using $\tanh$, eliminating the need for specialized input normalization solely to prevent activation saturation.

### Regularization: Dropout, Data Augmentation, and Local Response Normalization

With $\sim 60\text{ million}$ parameters—concentrated heavily in the $4{,}096$-unit dense layers—overfitting posed a severe risk. AlexNet introduced three complementary regularization mechanisms:

1. **Dropout Regularization:** Applied inside the first two fully connected layers with drop probability $p = 0.5$. Randomly zeroing half of hidden activations per training step prevents **co-adaptation** (brittle dependencies between specific neurons), forcing redundant feature learning.
2. **Data Augmentation:** Enforced **geometric invariance** (position and reflection invariance) and **photometric invariance** (illumination invariance) via label-preserving transformations:
   - **Random Crops and Horizontal Reflections:** Extracting random $224 \times 224$ patches and horizontal flips from $256 \times 256$ images, expanding distinct training patches by a factor of $2{,}048$.
   - **PCA-Based Color Jittering:** Performing Principal Component Analysis (PCA) on ImageNet RGB pixel values and perturbing each training image along the principal illumination axes to simulate lighting shifts.
   - **Test-Time Cropping:** Averaging predictions across $10$ crops of size $224 \times 224$ (four corners, center, and their horizontal reflections) to reduce prediction variance.
3. **Local Response Normalization (LRN):** Modeled on biological **lateral inhibition**, normalizing each neuron's response against the squared activations of adjacent channels at the same spatial location to amplify dominant features and improve generalization.

Together, data augmentation and LRN reduced AlexNet's **top-1 error rate by roughly $2.4\%$**.

> [!example] Example: Computing AlexNet's Training Patch Expansion Factor
> During training, AlexNet resizes base images to $256 \times 256$ pixels and extracts random $224 \times 224$ crops along with their horizontal reflections. Verify how this augmentation scheme expands the effective number of distinct training patches per image by a factor of $2{,}048$.

**Solution:**
Sliding a $224 \times 224$ window across a $256 \times 256$ image yields $256 - 224 = 32$ offset positions per spatial axis (under the standard $256 - 224$ shift convention). Pairing each spatial crop with its horizontal reflection doubles the count:
$$
\begin{aligned}
\text{Expansion Factor} &= (256 - 224) \times (256 - 224) \times 2 \\
&= 32 \times 32 \times 2 \\
&= 1{,}024 \times 2 = 2{,}048
\end{aligned}
$$
Each training image therefore yields $2{,}048$ distinct cropped-and-flipped patches without additional labeling. $\blacksquare$

### Historic Impact, Practical Implementation, and Limitations

AlexNet won ILSVRC $2012$ with a **$15.3\%$ top-5 test error rate**, outperforming the runner-up ($\sim 26\%$) by **$10.8\%$** and establishing GPU-accelerated deep learning and **transfer learning** (adapting pre-trained weights to downstream vision tasks) as standard practice.

When implementing AlexNet or VGGNet from scratch on benchmarks such as **CIFAR-10** (e.g., streaming $5{,}000$ images from CSV pixel arrays, resizing to $227 \times 227$, and normalizing, as in Section 3.6), practitioners verify both **total parameters** and **trainable parameters** (identical when training from scratch; fewer trainable parameters when freezing layers during transfer learning) and confirm monotonically decreasing loss (e.g., $5.54 \to 5.11$).

> [!warning] Image Denoising Limitations of Standard CNN Classifiers
> Standard classification CNNs (AlexNet, VGGNet) are not designed for heavy image denoising. Resizing and convolutional filtering provide minimal smoothing, so severely degraded inputs cause classifiers to fit on noise rather than restore clean signal. Dedicated generative models—such as **diffusion models** (e.g., Stable Diffusion), which learn explicitly to reverse progressive noise corruption—are required for high-fidelity denoising.

## Beyond AlexNet: GoogLeNet, ResNet, DenseNet, and EfficientNet

Once AlexNet demonstrated scalable CNN training, subsequent architectures addressed multi-scale efficiency (**GoogLeNet**), extreme-depth optimization (**ResNet**), feature reuse (**DenseNet**), and principled scaling (**EfficientNet**), alongside uniform depth (**VGGNet**, Section 3.2).

### GoogLeNet and the Inception Module

Winner of ILSVRC $2014$, **GoogLeNet** addressed scale variation across objects using the **Inception module**, which approximates sparse connectivity with dense parallel filter banks. An Inception module applies **$1 \times 1$, $3 \times 3$, and $5 \times 5$ convolutions concurrently** to the same input feature map and **concatenates** their outputs along the channel axis (preserving spatial dimensions $H \times W$).

A **$1 \times 1$ convolution** performs no spatial mixing; at every coordinate $(h, w)$, it computes a learnable linear projection across all input channels. Used as a **channel bottleneck** (e.g., compressing $256$ channels to $64$ before $3 \times 3$ or $5 \times 5$ kernels), $1 \times 1$ convolutions drastically reduce FLOPs and parameters. GoogLeNet achieved **$22$ layers** with only **$\sim 5\text{M}$ core parameters** ($12\times$ fewer than AlexNet; $6.8\text{M}$ in full architectural comparisons).

### ResNet and Residual Skip Connections

Stacking plain convolutional layers past $\sim 20$ layers triggers **degradation**: *training error* itself increases compared to shallower networks (distinct from overfitting, where training error remains low), exacerbated by vanishing gradients. Although deeper plain networks could theoretically learn identity mappings ($y = x$) in extra layers, non-linear stacks struggle to optimize toward identity.

**ResNet ($2015$)** resolved degradation via the **residual skip connection**, adding a direct identity shortcut across intermediate layers via **element-wise addition**: for block input $x$ and residual mapping $F(x)$, the block outputs $F(x) + x$. Driving extra layer weights toward zero trivially recovers the identity mapping, and differentiating $F(x) + x$ preserves a constant $+1$ gradient term along the shortcut, preventing vanishing gradients. ResNet scaled to **$152$ layers** and won ILSVRC $2015$ with a **$3.57\%$ top-5 error**.

<video src="dl_w03_residual_gradient_flow.webm" autoplay loop muted playsinline></video>

### DenseNet: Dense Feature Reuse and Transition Layers

**DenseNet** (Huang et al.) demonstrates that **"skip connection"** is an overloaded term: unlike ResNet's short-range *element-wise addition*, DenseNet uses *channel concatenation* across an entire **dense block**. Every layer in an $L$-layer dense block receives concatenated feature maps from all preceding layers and passes its outputs to all subsequent layers, yielding:
$$
\text{Connections} = \frac{L(L + 1)}{2}
$$
For $L = 4$, layers receive $1, 2, 3, 4$ input streams respectively, totaling $\frac{4(5)}{2} = 10$ connections (versus $4$ in sequential stacks). This maximizes **feature reuse**, strengthens gradient propagation, and reduces parameter counts.

Each layer contributes **$k$** new feature maps, where **$k$** is the **growth rate** (after $\ell$ layers from $k_0$ initial channels, depth reaches $k_0 + \ell k$). Between dense blocks, **transition layers** control width and resolution via three sequential operations:

1. **Batch Normalization**
2. **$1 \times 1$ Convolution** (channel compression)
3. **$2 \times 2$ Average Pooling** (halving spatial $H$ and $W$)

Standard variants include **DenseNet-121, 169, 201, and 264**. (A third distinct meaning of "skip connection"—encoder-to-decoder concatenation—appears in U-Net in Section 3.5.)

![[dl_w03_inception_and_skips.webp]]

### EfficientNet and Compound Scaling

Scaling a single dimension—**depth** (more layers), **width** (more channels), or **input resolution**—in isolation yields diminishing returns. **EfficientNet** (Tan and Le) introduced **compound scaling** atop a baseline discovered via **Neural Architecture Search (NAS)** (automated search over candidate network topologies).

> [!abstract] Definition: Compound Scaling
> **Compound scaling** uniformly scales network **depth**, **width**, and **input image resolution** simultaneously using fixed optimal scaling ratios parameterized by a single user-defined **compound coefficient $\phi$** reflecting available compute budget.

Higher input resolution requires greater depth (larger receptive fields) and greater width (capturing finer patterns across more pixels); balancing all three via $\phi$ achieves state-of-the-art accuracy per FLOP and parameter.

### Comparative Overview of Landmark CNN Architectures

| Architecture | Year | Key Architectural Innovation | Depth | Parameters | ILSVRC Top-5 Error |
| :--- | :---: | :--- | :---: | :---: | :---: |
| **LeNet-5** | Foundational | Interleaved Conv $\to$ Pool $\to$ FC blueprint | $5$ layers ($2$ Conv, $2$ Pool, FC) | Minimal | Handwritten digits / documents |
| **AlexNet** | $2012$ | ReLU, Dropout ($p=0.5$), LRN, dual-GPU training, $11 \times 11$ first filters | $8$ learned layers ($5$ Conv + $3$ FC) | $60\text{M}$ | $15.3\%$ (1st place) |
| **VGGNet** | $2014$ | Uniform stacked $3 \times 3$ filters, modular blocks | $16$ / $19$ layers | $138\text{M}$ / $144\text{M}$ | $7.3\%$ (2nd cls, 1st loc) |
| **GoogLeNet** | $2014$ | Inception modules (parallel $1 \times 1$, $3 \times 3$, $5 \times 5$ filters) | $22$ layers | $5\text{M}$–$6.8\text{M}$ | 1st place ($2014$) |
| **ResNet** | $2015$ | Residual skip connections solving degradation | $152$ layers | Efficient at extreme depth | $3.57\%$ (1st place) |
| **DenseNet** | Post-$2015$ | Dense blocks ($\frac{L(L+1)}{2}$ links), growth rate $k$, transition layers | $121$ / $169$ / $201$ / $264$ | Significantly fewer | SOTA on CIFAR & ImageNet |
| **EfficientNet** | Modern | NAS baseline + compound scaling ($\phi$) of depth, width, resolution | Scalable | Maximum efficiency | SOTA accuracy/efficiency |

Having surveyed the macro-evolution of CNN backbones, we now examine **VGGNet**, whose uniform $3 \times 3$ modular blocks formalized the template for deep transfer learning.

---

# 3.2 VGG Networks: Deep CNN Design and Transfer Learning

## The Depth-First Philosophy of VGG

### Replacing Large Kernels with Uniform Small Convolutions

In $2014$, Simonyan and Zisserman (**VGGNet**) replaced AlexNet's large, heterogeneous filters ($11 \times 11$, $5 \times 5$) with uniform **$3 \times 3$ convolutions**, ReLU activations, and $2 \times 2$ max pooling—pushing depth rather than kernel size. Geometrically, $3 \times 3$ is the smallest odd-sized symmetric kernel that retains a well-defined center pixel alongside left/right, up/down, and diagonal neighbors ($1 \times 1$ lacks spatial context; $2 \times 2$ lacks a symmetric center).

At ILSVRC $2014$, VGG won **1st place in localization** (class label plus bounding box) and **2nd place in classification** ($7.3\%$ top-5 error, cutting AlexNet's $15.3\%$ error by more than half), establishing **network depth** as the primary driver of representation power.

### Receptive Fields, Parameter Efficiency, and Non-Linearity

Although a single $3 \times 3$ filter has a small footprint, stacking consecutive $3 \times 3$ stride-$1$ layers grows the **effective receptive field**—the region of input pixels influencing a given output neuron—linearly: one layer spans $3 \times 3$, two layers span $5 \times 5$, and three layers span $7 \times 7$. Replacing a single large filter with a $3 \times 3$ stack provides two mathematical advantages:

1. **Reduced Parameter Count:** Achieves the identical effective receptive field with substantially fewer weights, providing implicit regularization.
2. **Increased Non-Linearity:** Inserts multiple ReLU activations (e.g., $2$ or $3$ instead of $1$) within the same receptive field, increasing discriminative capacity.

> [!example] Example: Parameter and Receptive-Field Comparison for Stacked Convolutions
> Suppose a convolutional stage operates over a constant channel depth $C$ (or per single channel, setting $C = 1$).
> 1. Compare the parameter count and effective receptive field of a single $7 \times 7$ convolutional filter against a stack of three consecutive $3 \times 3$ convolutional filters. Calculate the percentage reduction in parameters.
> 2. Perform the same comparison between a single $5 \times 5$ convolutional filter and a stack of two consecutive $3 \times 3$ convolutional filters.

**Solution:**
With equal input and output channel depth $C$, a $k \times k$ convolutional layer requires $k^2 C^2$ weight parameters; because $C^2$ factors out uniformly, percentage reductions are independent of $C$.

1. **Three stacked $3 \times 3$ filters vs. one $7 \times 7$ filter:**
   Both span a $7 \times 7$ effective receptive field ($3 \to 5 \to 7$). A single $7 \times 7$ filter uses $7 \times 7 = 49$ parameters per channel ($49 C^2$ total), whereas three $3 \times 3$ layers use:
   $$
   \begin{aligned}
   \text{Parameters (three } 3 \times 3\text{)} &= 3 \times (3 \times 3) = 27 \text{ parameters per channel} \\
   \text{Parameter Reduction} &= \frac{49 - 27}{49} = \frac{22}{49} \approx 44.9\% \approx 45\%
   \end{aligned}
   $$
   The stack cuts parameters by $\sim 45\%$ while applying three ReLU activations instead of one.

2. **Two stacked $3 \times 3$ filters vs. one $5 \times 5$ filter:**
   Both span a $5 \times 5$ effective receptive field ($3 \to 5$). A single $5 \times 5$ filter requires $5 \times 5 = 25$ parameters per channel ($25 C^2$ total), whereas two $3 \times 3$ layers require:
   $$
   \begin{aligned}
   \text{Parameters (two } 3 \times 3\text{)} &= 2 \times (3 \times 3) = 18 \text{ parameters per channel} \\
   \text{Parameter Reduction} &= \frac{25 - 18}{25} = \frac{7}{25} = 28\%
   \end{aligned}
   $$
   This yields a $28\%$ parameter reduction while doubling non-linearity. $\blacksquare$

## Modular VGG Architecture and Variants

### Anatomy of the VGG Block and Channel Progression

VGG processes $224 \times 224$ RGB inputs through **five convolutional stages** followed by **three fully connected layers** ($4{,}096$, $4{,}096$, and $1{,}000$-way softmax). Each stage stacks $3 \times 3$ convolutions (stride $1$, padding $1$, preserving spatial dimensions) with ReLU, ending in $2 \times 2$ max pooling (stride $2$, halving height and width). After each spatial halving (which cuts spatial area by $4\times$), **channel width doubles**:
$$
64 \;\longrightarrow\; 128 \;\longrightarrow\; 256 \;\longrightarrow\; 512 \;\longrightarrow\; 512
$$
This trades spatial granularity for semantic channel capacity while balancing per-stage FLOPs. Variants are named by total **learnable weight layers** (convolutional plus $3$ FC layers):

| Variant | Convolutional Layers | Fully Connected Layers | Total Weight Layers | Total Parameters | Role / Notes |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **VGG-11** | $8$ | $3$ | $11$ | Smaller baseline | Minimal baseline; used to initialize deeper variants |
| **VGG-13** | $10$ | $3$ | $13$ | Intermediate | Standard intermediate configuration |
| **VGG-16** | $13$ | $3$ | $16$ | $138\text{ million}$ | Production sweet spot (accuracy vs. cost) |
| **VGG-19** | $16$ | $3$ | $19$ | $144\text{ million}$ | Deepest standard variant ($+3$ conv layers in deeper blocks) |

### VGG-16 vs. VGG-19: The Law of Diminishing Returns

Adding three convolutional layers to form VGG-19 increases parameters from $138\text{M}$ to $144\text{M}$ ($\sim 140\text{M}$ overall) and adds GPU memory and latency overhead for only marginal accuracy gains, while pushing plain stacks close to the degradation regime addressed by ResNet. Consequently, **VGG-16** is preferred in practical deployments.

## Training Discipline and Regularization Strategy

### Optimization, Weight Decay, and Dropout

Training $\sim 140\text{M}$ parameters without severe overfitting required strict optimization settings:

- **Optimizer:** Mini-batch SGD with batch size $256$ and **momentum $0.9$**.
- **Learning Rate Schedule:** Initial learning rate $0.01$, halved upon validation accuracy plateaus.
- **$L_2$ Weight Decay:** Coefficient $5 \times 10^{-4}$ across learnable weights.
- **Dropout:** Rate $p = 0.5$ inside the $4{,}096$-unit FC layers, where the vast majority of parameters reside (verified in Section 3.6).

### Progressive Initialization and Multi-Scale Training

Prior to Batch Normalization and residual connections, deep stacks were unstable from random initialization. VGG used **progressive initialization**: training **VGG-11** to convergence first, then transferring its weights to initialize the early and final layers of VGG-16 and VGG-19 (initializing only newly added intermediate layers randomly).

To build **scale invariance**, VGG applied **multi-scale training (jittering)**: randomly resizing each training image so its shorter side fell in $[256, 512]$ before extracting a $224 \times 224$ crop (paired with random horizontal flips and RGB color shifts), exposing filters to both full-object and close-up part views.

## Transfer Learning, Applications, and Historical Legacy

### Feature Extraction vs. Fine-Tuning

Pre-trained on $1.2\text{M}$ ImageNet images across $1{,}000$ classes, VGG's convolutional stack serves as a general-purpose feature extractor adapted via two transfer learning regimes:

1. **Feature Extraction (Frozen Base):** Freeze all convolutional weights (`requires_grad = False`) and train only a newly attached classifier head. Fast and effective for **small** target datasets, preventing the $138\text{M}$-parameter backbone from overfitting.
2. **Fine-Tuning:** Unfreeze deeper convolutional blocks alongside the new head and train with a **very small learning rate** so high-level features adapt gradually without destroying generic early edge filters; preferred when sufficient labeled domain data is available.

### Real-World Applications and Lasting Legacy

Beyond ImageNet, VGG remains widely used in:

- **Medical Imaging:** Tumor and anomaly detection under limited labeled scan availability.
- **Object Detection Backbones:** Default feature extractor in two-stage detectors such as **Faster R-CNN** (typically VGG-16).
- **Face Recognition:** Extracting discriminative **facial embeddings** (compact feature vectors summarizing facial geometry).
- **Neural Style Transfer:** Passing images through a frozen VGG network (**without Batch Normalization**, as BatchNorm rescales channel statistics and distorts raw feature magnitudes) to compute **perceptual loss**, separating structural **content** (deeper spatial maps) from **style** (cross-channel texture correlations), powering aesthetic stylizations (e.g., Studio Ghibli or vintage 1970s/1980s photo styles).
- **Satellite Imagery & Industrial QA:** Land-use classification, environmental monitoring, and automated visual defect inspection.

> [!summary] VGG's Place in Deep Learning History
> VGG bridges AlexNet ($2012$) and ResNet ($2015$). Its lasting legacy rests on three pillars: serving as a **benchmark baseline** for evaluating architectures and transfer learning, providing a clean modular **educational blueprint**, and functioning as a **robust feature-extraction backbone**.

While VGG-16 excels at whole-image classification and serves as a backbone inside two-stage detectors, standalone classifiers collapse a multi-object scene into a single label. Detecting multiple objects with simultaneous class labels and coordinates in real time requires single-shot detection—**YOLO**.

---

# 3.3 Introduction to YOLO and Its Detection Architecture

## From Two-Stage Pipelines to Single-Shot Detection

### Bottlenecks of Two-Stage Detectors (R-CNN)

**Object detection** outputs both class labels and tight axis-aligned **bounding boxes** around every target in a scene. Prior to YOLO, two-stage detectors such as **R-CNN** (*Regions with CNN features*) split detection into two separate stages:

1. **Stage 1 — Region Proposal:** Generate thousands of candidate rectangular crops potentially containing objects.
2. **Stage 2 — Independent Classification:** Run a heavy CNN (e.g., AlexNet or VGG-16) independently on each proposed crop to classify its content and refine box coordinates.

Running a CNN thousands of times per frame made two-stage pipelines **too slow for real-time video** and **difficult to optimize end-to-end** due to disjoint stage objectives.

### The YOLO Philosophy: Unified Single-Pass Regression

Introduced in $2016$, **YOLO** (*You Only Look Once*) unified detection into a single network evaluation.

> [!abstract] Definition: Single-Shot Detection (YOLO Paradigm)
> **YOLO** reframes object detection as a **single unified regression problem**: one CNN processes the entire image in a **single forward pass**, predicting continuous bounding-box coordinates, objectness confidence scores, and class probabilities simultaneously.

By eliminating separate proposal and per-crop classification stages, YOLO exceeded live video rates ($24\text{--}30\text{ FPS}$):

- **Base YOLO:** **$45\text{ FPS}$** on standard GPU hardware.
- **Fast YOLO:** **$155\text{ FPS}$**.

Furthermore, inspecting the **entire image globally** provides scene context, reducing **background false positives** relative to isolated crop classifiers.

## Grid-Based Spatial Encoding and Output Tensor

### Grid Division and the Spatial Responsibility Rule

YOLO partitions the input image into an $S \times S$ spatial grid ($S = 7$ in **YOLOv1**, yielding $49$ cells) and resolves multi-cell ambiguity via a strict assignment rule.

> [!abstract] Definition: Spatial Responsibility Rule
> If the geometric **center** of a ground-truth object falls inside a grid cell, that cell—and only that cell—is responsible for predicting and localizing that object.

### Bounding Box Parameterization and Confidence Scores

Each grid cell predicts $B$ candidate bounding boxes ($B = 2$ in YOLOv1), each parameterized by **$5$ values** $(x, y, w, h, \text{Confidence})$ across two coordinate reference frames:

- **$(x, y)$:** Box center coordinates **relative to the grid cell**, normalized to $[0, 1]$.
- **$(w, h)$:** Box width and height **relative to the full image**, normalized to $[0, 1]$ (allowing a single cell to predict boxes larger than the cell itself; e.g., in a $448 \times 448$ image with $7 \times 7$ grid of $64 \times 64$ cells, a dog centered in cell $(3, 4)$ spanning $224 \times 112$ px has $(x, y) = (0.5, 0.5)$ and $(w, h) = (0.50, 0.25)$).
- **Confidence Score:** Joint measure of object presence and box alignment.

> [!abstract] Definition: YOLO Bounding Box Confidence Score
> $$
> \text{Confidence} = P(\text{Object}) \times \text{IoU}_{\text{pred}}^{\text{truth}}
> $$
> where $P(\text{Object}) \in [0, 1]$ is the probability that the box contains an object, and $\text{IoU}_{\text{pred}}^{\text{truth}} \in [0, 1]$ is the **Intersection over Union** (Section 3.4) between predicted and ground-truth boxes. If no object is present ($P(\text{Object}) = 0$), the target confidence is $0$.

Each cell also predicts **$C$ conditional class probabilities**, $P(\text{Class}_i \mid \text{Object})$ for $i \in \{1, \dots, C\}$ (one shared set per cell in YOLOv1, regardless of $B$). Do not conflate the two scores:
- **Confidence score** ($P(\text{Object}) \times \text{IoU}_{\text{pred}}^{\text{truth}}$) is *class-agnostic*.
- **Conditional class probability** ($P(\text{Class}_i \mid \text{Object})$) conditions on object presence.

At inference, multiplying them yields the **class-specific confidence score** per box:
$$
P(\text{Class}_i \mid \text{Object}) \times P(\text{Object}) \times \text{IoU}_{\text{pred}}^{\text{truth}} = P(\text{Class}_i) \times \text{IoU}_{\text{pred}}^{\text{truth}}
$$

### End-to-End Architecture and Unified Output Tensor

YOLOv1 passes the image through a convolutional stack (opening with a $7 \times 7$, stride-$2$ convolution) followed by two fully connected layers that reshape the output into one unified tensor of shape:
$$
S \times S \times (B \cdot 5 + C)
$$

> [!example] Example: Deriving the YOLOv1 Output Tensor Dimensions
> The original YOLOv1 architecture divides an input image into a $7 \times 7$ grid ($S = 7$), predicts $B = 2$ bounding boxes per cell (each parameterized by $5$ values: $x, y, w, h$, and confidence), and is trained on the Pascal VOC dataset with $C = 20$ object classes. Determine the exact dimensions of YOLOv1's unified output tensor and explain what each slice encodes.

**Solution:**
Substituting $S = 7$, $B = 2$, and $C = 20$ into the per-cell depth formula gives:
$$
\begin{aligned}
\text{Depth per cell} &= B \cdot 5 + C \\
&= (2 \times 5) + 20 \\
&= 10 + 20 = 30
\end{aligned}
$$
Across the $7 \times 7$ grid, the unified output tensor has shape:
$$
7 \times 7 \times 30
$$
At each cell $(i, j)$, the first $10$ channels encode the two candidate bounding boxes ($5$ values each: $x, y, w, h, \text{Confidence}$), and the remaining $20$ channels encode the conditional class probabilities over the $20$ Pascal VOC classes. $\blacksquare$

## Training and Post-Processing Mechanics

### The Multi-Component YOLO Loss Function

YOLOv1 optimizes an end-to-end weighted sum-squared error (MSE) objective over three components balanced by hyperparameters $\lambda_{\text{coord}}$, $\lambda_{\text{obj}}$, and $\lambda_{\text{noobj}}$:

1. **Localization Loss (Box Coordinate Error):** Penalizes squared errors in $(x, y, w, h)$ strictly for the responsible predictor box in occupied cells, incorporating two critical refinements:
   - **Coordinate Weighting ($\lambda_{\text{coord}} = 5$):** Emphasizes spatial localization accuracy relative to confidence and classification terms.
   - **Square-Root Dimensions ($\sqrt{w}, \sqrt{h}$):** Raw MSE penalizes identical absolute errors identically regardless of object size. For example, a $+0.05$ width error on a small box ($w = 0.04 \to 0.09$) vs. a large box ($w = 0.81 \to 0.86$) yields the same raw squared error $(0.05)^2 = 0.0025$, despite doubling the small box's width. Using square roots gives $(\sqrt{0.09} - \sqrt{0.04})^2 = 0.0100$ vs. $(\sqrt{0.86} - \sqrt{0.81})^2 \approx 0.0007$—penalizing the small-box error $>13\times$ more heavily.
2. **Confidence Loss (Objectness Error):** Asymmetric weighting prevents empty cells from overwhelming gradients:
   - **Occupied Cells ($\lambda_{\text{obj}} = 1$):** Unit weight on responsible boxes containing an object.
   - **Empty Cells ($\lambda_{\text{noobj}} = 0.5$):** Down-weights the majority empty cells so background gradients do not drive all confidences to zero.
3. **Classification Loss:** Squared error across the $C$ conditional class probabilities, evaluated **only** on cells containing an object center.

### Non-Maximum Suppression (NMS)

A single forward pass often yields multiple overlapping candidate boxes around the same object. **Non-Maximum Suppression (NMS)** prunes duplicates in post-processing:

1. **Confidence Filtering:** Discard boxes below a minimum confidence threshold.
2. **Ranking:** Sort surviving boxes in descending order of confidence.
3. **Iterative Suppression:** Select the highest-confidence box as a confirmed detection and discard any lower-confidence box of the same class whose overlap exceeds a threshold (e.g., $\text{IoU} > 0.5$).
4. **Repeat:** Continue with the next highest-confidence surviving box until exhausted.

For example, given `car` proposals with confidences $0.92, 0.81, 0.65$ around one vehicle and $0.88$ around a separate vehicle ($\text{IoU} = 0$ with the first), NMS locks in $0.92$, suppresses $0.81$ and $0.65$ ($\text{IoU} > 0.5$), and retains $0.88$ on the next iteration.

<video src="dl_w03_yolo_grid_nms.webm" autoplay loop muted playsinline></video>

## Architectural Trade-Offs, Limitations, and Evolution

### Speed-Resolution Trade-Offs and Core Structural Limitations

YOLO exhibits a direct **resolution vs. speed trade-off**: higher input resolution improves small-object recall at the cost of higher convolutional FLOPs and lower FPS. Early YOLOv1 also faced **four structural limitations**:

1. **Small Object Detection:** Coarse $7 \times 7$ grid and heavy downsampling miss tiny or distant objects.
2. **Crowded Scenes:** Fixed $B$ boxes and one class per cell fail when multiple targets occupy the same cell.
3. **Aspect Ratio Generalization:** Regressing raw $(w, h)$ from scratch struggles with atypical aspect ratios.
4. **Localization Errors from MSE Loss:** Even with $\sqrt{w}, \sqrt{h}$, MSE localization loss imperfectly weights coordinate drift across scales and cell borders.

### Evolution Across YOLO Versions (YOLOv1 to YOLOv8)

Subsequent versions systematically addressed these limitations while retaining single-pass inference:

- **Anchor Boxes vs. Anchor-Free Heads:** **YOLOv2** introduced **anchor boxes** (predefined prototype box shapes at each cell, letting the network predict offsets/scales rather than raw dimensions); **YOLOv8** moved to **anchor-free** heads predicting boundaries directly from feature-map centers.
- **Feature Pyramids & Multi-Label Classification:** **YOLOv3** added **Feature Pyramids** (three detection heads at fine, medium, and coarse spatial scales) and replaced softmax with **binary cross-entropy** for overlapping multi-label tags (e.g., `person` and `woman`).
- **Backbone–Neck–Head & Mosaic Augmentation:** **YOLOv4/v5** standardized a **backbone** (Darknet-53 / CSPNet) $\to$ **neck** (PANet multi-scale feature fusion) $\to$ **head** pipeline, paired with **Mosaic data augmentation** (stitching four training images into one 4-panel collage).
- **Task Expansion:** **YOLOv8** extends single-pass inference to **instance segmentation** (per-instance pixel masks) and **pose estimation** (keypoint localization).

| Version | Year | Key Architectural Innovations | Primary Impact / Problem Solved |
| :--- | :---: | :--- | :--- |
| **YOLOv1** | $2016$ | $7 \times 7$ grid single-pass regression, multi-part loss, $20$ Pascal VOC classes | Pioneered real-time detection ($45\text{ FPS}$; Fast YOLO $155\text{ FPS}$) |
| **YOLOv2 (YOLO9000)** | $2017$ | **Anchor boxes**, **batch normalization**, **multi-scale training** | Improved shape/aspect-ratio handling, training stability; scaled to $9{,}000+$ categories |
| **YOLOv3** | $2018$ | **Darknet-53** backbone, **Feature Pyramids** ($3$ detection heads at $3$ scales), **binary cross-entropy** | Vastly improved small-object detection; enabled multi-label classification |
| **YOLOv4** | $2020$ | **CSPNet** (Cross-Stage Partial) backbone, **PANet** neck, **Mosaic data augmentation** | Set new benchmarks in speed-accuracy efficiency |
| **YOLOv5** | $2020$ | Ultralytics PyTorch framework, CSP backbones, Mosaic augmentation, refined NMS | Widely adopted industry workhorse for ease of deployment |
| **YOLOv8** | Modern | Ultralytics **anchor-free** detection heads, unified CLI & API | State-of-the-art speed & accuracy; extends beyond detection to **instance segmentation** and **pose estimation** |

Because both YOLO's confidence target and NMS depend directly on box overlap, rigorous evaluation of any detector requires formalizing **Intersection over Union (IoU)** and **Mean Average Precision (mAP)**.

---

# 3.4 YOLO Applications and Object Detection Evaluation

## Intersection over Union (IoU): From Overlap to Decisions

### Formal Definition and Decision Thresholding

Unlike discrete class labels, predicted bounding boxes are continuous coordinates that rarely align to the exact pixel. **Intersection over Union (IoU)** maps continuous box overlap to a scalar in $[0, 1]$ for binary correctness thresholding.

> [!abstract] Definition: Intersection over Union (IoU)
> Given predicted bounding box $B_{\text{pred}}$ and ground-truth box $B_{\text{gt}}$, the **Intersection over Union** is:
> $$
> \text{IoU} = \frac{\text{Area of Overlap}}{\text{Area of Union}} = \frac{|B_{\text{pred}} \cap B_{\text{gt}}|}{|B_{\text{pred}} \cup B_{\text{gt}}|}
> $$
> where $|B_{\text{pred}} \cup B_{\text{gt}}| = |B_{\text{pred}}| + |B_{\text{gt}}| - |B_{\text{pred}} \cap B_{\text{gt}}|$.

An $\text{IoU} = 0$ indicates disjoint boxes; $\text{IoU} = 1$ indicates exact alignment. For example, a $10 \times 10$ predicted square (area $100$) shifted $2\text{ px}$ right of a $10 \times 10$ ground-truth square yields overlap $8 \times 10 = 80$ and union $100 + 100 - 80 = 120$, giving $\text{IoU} = \frac{80}{120} \approx 0.67$.

A class-matched prediction counts as a **True Positive ($TP$)** iff it meets threshold $\tau$:
$$
\text{IoU} \ge \tau
$$
Standard benchmarks use $\tau = 0.5$, whereas safety-critical domains (autonomous robotics, surgical imaging) tighten $\tau$ toward $0.95$.

## Evaluating Object Detectors

### Precision and Recall in Object Detection

Under a fixed IoU threshold $\tau$, predictions fall into three categories:

- **True Positive ($TP$):** Correct class label with $\text{IoU} \ge \tau$.
- **False Positive ($FP$):** Background false alarm, wrong class, insufficient overlap ($\text{IoU} < \tau$), or duplicate box on an already-matched object.
- **False Negative ($FN$):** Ground-truth object missed or localized below $\tau$.

**True Negatives ($TN$)** are ill-defined in object detection because infinitely many background rectangles correctly contain no object, precluding standard classification accuracy. Detectors are instead evaluated via **Precision** (low false-alarm rate) and **Recall** (low missed-detection rate):
$$
\text{Precision} = \frac{TP}{TP + FP}, \qquad \text{Recall} = \frac{TP}{TP + FN}
$$
Raising the **confidence threshold** increases precision at the cost of recall; lowering it increases recall at the risk of more false positives.

### Mean Average Precision: mAP50 vs. mAP50-95

Sweeping the **confidence threshold** from $1.0$ down to $0.0$ at a fixed IoU threshold $\tau$ traces a **Precision–Recall (PR) curve** per class. The area under a class's PR curve is its **Average Precision (AP)**, and averaging AP across all $C$ classes yields **Mean Average Precision (mAP)**. Two standard protocols vary how strictly $\tau$ is set:

1. **$\text{mAP}_{50}$ (mAP@50):** Evaluates mAP at a single lenient threshold $\tau = 0.50$, measuring detection and coarse localization.
2. **$\text{mAP}_{50\text{--}95}$ (mAP@50:95):** Averages mAP across thresholds from $\tau = 0.50$ to $\tau = 0.95$ (typically in steps of $0.05$), demanding tight bounding-box localization.

![[dl_w03_iou_map_eval.webp]]

## Production Deployment Loop and Real-World Applications

### End-to-End Inference, Filtering, and Evaluation Loop

Production detection systems operate as a closed five-stage loop:

1. **Dataset & Training:** Train or fine-tune on annotated bounding boxes.
2. **Forward Pass:** Run single-pass inference on image or video frames.
3. **Confidence Filtering & NMS:** Discard low-confidence boxes and apply IoU-based NMS (Section 3.3).
4. **Evaluation & Scoring:** Match detections against ground truth across $\tau \in [0.50, 0.95]$ to compute Precision, Recall, $\text{mAP}_{50}$, and $\text{mAP}_{50\text{--}95}$.
5. **Iterative Refinement:** Feed observed false positives, missed small objects, and loose boxes back into data curation, threshold tuning, and retraining.

### Industry Deployments and Ultralytics Inference

YOLO is deployed across autonomous vehicles, medical imaging (X-ray/MRI lesions), manufacturing defect inspection, retail checkout/inventory, security and surveillance (intrusion, traffic monitoring, face-mask compliance verification on human faces), and sports analytics. In practice, teams deploy pre-trained checkpoints (e.g., **YOLOv8** via **Ultralytics** and OpenCV) for direct inference or fine-tuning rather than training from scratch.

> [!example] Example: Interpreting YOLOv8 Detections and Confidence Scores Under Partial Occlusion
> Running a pre-trained Ultralytics YOLOv8 model on a street-scene bus photograph produces $6$ detected objects with the following labels and confidence scores:
> - **Bus:** $87\%$
> - **Person 1:** $87\%$
> - **Person 2:** $85\%$
> - **Person 3:** $83\%$
> - **Person 4:** $26\%$
> - **Stop sign:** $26\%$
>
> Explain why the first four detections carry high confidence ($83\%$–$87\%$) while the last two detections drop sharply to $26\%$, and describe how confidence thresholding governs which boxes appear in a final deployment.

**Solution:**
A YOLO confidence score reflects both object presence probability and expected box $\text{IoU}$. The bus and first three pedestrians are fully visible and unoccluded, providing strong visual features and high confidences ($83\%$–$87\%$). Person 4 and the stop sign are **partially occluded** or clipped at the frame edge, reducing available visual evidence and lowering confidence to $26\%$. In deployment, a higher confidence threshold (e.g., $50\%$) filters out the $26\%$ detections to maintain high precision, whereas a lower threshold retains partially visible targets at the cost of potential false positives. $\blacksquare$

### Diagnosing Real-World Detection Failures

> [!example] Example: Root-Cause Analysis of a Real-World Traffic-Camera Misclassification
> In a real-world automated traffic-enforcement incident in Bangalore, a solo motorcyclist carrying a guitar strapped to his back was automatically issued a traffic challan by an AI-enabled CCTV system claiming there was a pillion rider not wearing a helmet. Diagnose the two primary technical root causes behind this detection failure.

**Solution:**
1. **Training Dataset Coverage Gap (Out-of-Distribution Input):** The detector was trained on standard traffic scenes (helmeted/unhelmeted riders and pillion passengers) without sufficient representation of **out-of-distribution (OOD)** objects such as a guitar strapped to a rider's back. Its silhouette near the shoulder approximated a second torso/head, causing the model to force an unfamiliar shape into its closest known class.
2. **Spatial Adjacency, Visibility, and Confidence Thresholding:** Placing an unfamiliar object immediately adjacent to the rider/helmet region under degraded CCTV angles distorts confidence calibration. When the resulting misclassification exceeds the pipeline's confidence threshold—or clutter blocks helmet verification—the system triggers a false-positive violation alert. $\blacksquare$

Bounding boxes remain axis-aligned rectangles that include background pixels around irregular shapes such as tumors or biological cells. Achieving pixel-exact delineation requires **semantic segmentation** and **U-Net**.

---

# 3.5 U-Net for Image Segmentation

## The Semantic Segmentation Challenge

### Pixel-Level Prediction and Biomedical Data Scarcity

> [!abstract] Definition: Semantic Segmentation
> **Semantic segmentation** performs **dense pixel-level prediction**: assigning a class label to every pixel $(r, c)$ in an input image to produce a 2D **segmentation mask** of matching spatial layout.

Unlike **instance segmentation** (e.g., YOLOv8 distinguishing `cell #1`, `cell #2`, `cell #3`), semantic segmentation assigns the same category label (`cell`) to all pixels of that class—requiring dedicated loss design to separate touching instances. In biomedical imaging, expert pixel-level annotation is costly, leaving datasets with often only **tens of labeled scans** and demanding strong architectural inductive biases to avoid overfitting.

### Limitations of Sliding-Window Segmentation

Early segmentation CNNs extracted a local patch around each pixel and classified pixels sequentially, causing two failures:

1. **Redundant Computation:** Neighboring pixels share nearly identical patches, yet features were recomputed from scratch per pixel.
2. **Loss of Global Context:** Small isolated patches obscured wider anatomical layout needed to disambiguate locally similar textures.

**U-Net** replaced patch-wise scanning with a **single end-to-end encoder–decoder forward pass** that captures global context and predicts the full dense mask simultaneously.

## The Symmetric U-Shaped Architecture

U-Net comprises a mirrored **Contracting Path (Encoder)** capturing *"what"* is present, a deep **Bottleneck (Bridge)**, and an **Expanding Path (Decoder)** restoring *"where"* each structure lies.

### Contracting Path (Encoder) and Bottleneck

The contracting path stacks repeated **$3 \times 3$ convolutions + ReLU** followed by **$2 \times 2$ max pooling**. At each stage, spatial resolution halves while channel depth doubles up to the bottleneck:
$$
64 \;\longrightarrow\; 128 \;\longrightarrow\; 256 \;\longrightarrow\; 512 \;\longrightarrow\; 1{,}024 \text{ (Bottleneck)}
$$
Note the overloaded term **bottleneck**: in GoogLeNet/ResNet (Section 3.1), a bottleneck is a $1 \times 1$ channel squeeze; in U-Net, the bottleneck is the deepest stage where *spatial resolution* is maximally compressed and *channel depth* reaches its peak ($1{,}024$), encoding broad receptive-field context.

### Expanding Path (Decoder) and Final Pixel Mapping

The expanding path mirrors the encoder via **transposed convolutions** (**up-convolutions**) that upsample spatial resolution ($2\times$ per stage, e.g., $28 \times 28 \to 56 \times 56$ by tiling scaled learnable $2 \times 2$ filters) while halving channel depth, followed by $3 \times 3$ convolutions and ReLU.

Because the original U-Net uses **unpadded (valid) $3 \times 3$ convolutions** (`padding = 0`), each convolution trims $1$ pixel from each border ($-2$ in height and width), making the final output segmentation mask **slightly smaller** than the input tile. At the final layer, a **$1 \times 1$ convolution** projects each pixel's multi-channel vector onto the $C$ target class logits.

### Skip Connections: Restoring Fine Spatial Boundaries

Max pooling down the encoder discards high-frequency spatial boundary precision that cannot be reconstructed cleanly from the compressed bottleneck alone.

> [!abstract] Definition: U-Net Skip Connections
> At each matching resolution level, U-Net **copies and concatenates** high-resolution encoder feature maps onto the upsampled decoder feature maps along the channel axis (center-cropping encoder maps to match decoder dimensions when valid convolutions shrink spatial size).

Concatenation fuses deep semantic context from the decoder with uncorrupted spatial boundary detail from the encoder. Thus **"skip connection"** takes three distinct architectural forms across CNNs:
- **ResNet:** Short-range **element-wise addition** ($F(x) + x$) for gradient preservation.
- **DenseNet:** Intra-block **channel concatenation** across all preceding layers for feature reuse.
- **U-Net:** Long-range encoder-to-decoder **copy-and-concatenate** (with cropping) for spatial boundary recovery.

![[dl_w03_unet_architecture.webp]]

> [!note] Encoder-Decoder Paradigm Beyond Vision
> U-Net instantiates the general **encoder-decoder** pattern in space (compressing 2D pixels into latent feature maps and expanding back to pixel masks). In sequence modeling (Week 4) and Transformers (Week 5), the same pattern operates over time, compressing source token sequences into context representations and decoding target sequences.

## Training Effectively with Scarce Annotations

### Elastic Deformations and Geometric Augmentation

To prevent overfitting on small biomedical datasets, U-Net applies **elastic deformations**—smooth, random spatial warps applied **identically** to input images and ground-truth masks to simulate natural tissue variation—paired with standard **rotations** and **flips**.

### Border-Weighted Loss and End-to-End Training Loop

Because semantic segmentation assigns one shared `cell` label to all cells, standard unweighted pixel loss often merges touching cells across a $1$-pixel gap. U-Net applies a **border-weighted loss function** assigning substantially **higher loss weights to inter-cell border pixels**, forcing sharp separation boundaries. The end-to-end training loop iterates: (1) augment image–mask pairs, (2) forward pass through encoder, bottleneck, skip-connected decoder, and $1 \times 1$ head, (3) compute border-weighted pixel loss, and (4) backpropagate and update weights.

> [!summary] Core Architecture Comparison: Classification vs. Detection vs. Segmentation
> | Vision Task | Representative Model | Output Granularity | Signature Structural Mechanism |
> | :--- | :--- | :--- | :--- |
> | **Image Classification** | AlexNet, VGG, ResNet, DenseNet, EfficientNet | Single class label per image | Hierarchical Conv/Pool stack + global/dense classifier |
> | **Object Detection** | YOLO (v1–v8) | Bounding boxes $(x, y, w, h)$, confidence, class labels | Single-pass $S \times S$ grid regression + IoU-based NMS |
> | **Semantic Segmentation** | U-Net | Dense class label for every individual pixel | Symmetric encoder-decoder + copy-and-concatenate skip connections |

To solidify these architectural mechanics, we now implement AlexNet and VGG from primitive PyTorch layers, audit their parameter distributions, sanity-train on streamed image data, and run YOLOv8 inference.

---

# 3.6 Experiential Learning: Implementing AlexNet, VGG16, and YOLOv8 Inference

## Lab Objectives and Environment Setup

The Module 3 lab (`Module_3_EL_.ipynb`) covers five milestones:

1. **AlexNet from Scratch:** Construct AlexNet from primitive `nn` modules without `torchvision.models`.
2. **Configuration-Driven VGG Builder:** Implement a parameterized `VGG` factory supporting `VGG11`, `VGG13`, `VGG16`, and `VGG19` with optional BatchNorm.
3. **Shape and Parameter Verification:** Verify output tensor shapes under `torch.no_grad()` and count total vs. trainable parameters.
4. **Cloud-Streamed Sanity Training:** Train AlexNet briefly on memory-bounded Amazon S3 CSV data to verify gradient flow and loss reduction.
5. **YOLOv8 Inference and Visualization:** Run `yolov8n.pt` via `ultralytics`, inspect detections, and plot RGB-converted bounding boxes.

The Amazon SageMaker notebook uses `PyTorch 2.11.0+cpu`, `torchvision`, `ultralytics`, `matplotlib`, and `opencv-python-headless` (which omits desktop GUI/X11 dependencies on headless cloud servers):

```python
import torch
import torch.nn as nn
import torch.nn.functional as F

print("PyTorch version:", torch.__version__)
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
print("Using device:", device)
```

In execution, `torch.cuda.is_available()` returned `False`, so all runs executed on `cpu`.

## Building Classic CNN Classifiers from Scratch

### AlexNet Implementation from Primitive PyTorch Layers

PyTorch uses channels-first tensors $(N, C, H, W)$. Expecting $(N, 3, 227, 227)$ RGB inputs and returning $(N, C)$ raw **logits** (omitting Softmax because `nn.CrossEntropyLoss` folds `log_softmax` internally for numerical stability), AlexNet progresses as follows:

| Stage | Layer Specification | Output Shape ($C \times H \times W$) |
| :--- | :--- | :--- |
| **Stage 1** | $\text{Conv } 11 \times 11,\ s = 4,\ p = 0,\ 96\text{ filters} \to \text{ReLU} \to \text{MaxPool } 3 \times 3,\ s = 2$ | $96 \times 27 \times 27$ |
| **Stage 2** | $\text{Conv } 5 \times 5,\ p = 2,\ 256\text{ filters} \to \text{ReLU} \to \text{MaxPool } 3 \times 3,\ s = 2$ | $256 \times 13 \times 13$ |
| **Stage 3** | $\text{Conv } 3 \times 3,\ p = 1,\ 384\text{ filters} \to \text{ReLU}$ | $384 \times 13 \times 13$ |
| **Stage 4** | $\text{Conv } 3 \times 3,\ p = 1,\ 384\text{ filters} \to \text{ReLU}$ | $384 \times 13 \times 13$ |
| **Stage 5** | $\text{Conv } 3 \times 3,\ p = 1,\ 256\text{ filters} \to \text{ReLU} \to \text{MaxPool } 3 \times 3,\ s = 2$ | $256 \times 6 \times 6$ |
| **Classifier** | $\text{AdaptiveAvgPool}(6, 6) \to \text{Flatten}(9{,}216) \to \text{FC } 4{,}096 \to \text{FC } 4{,}096 \to \text{FC } C$ | $(N, C)$ logits |

Applying Week 2's spatial output formula $H_{\text{out}} = \lfloor \frac{H_{\text{in}} - k + 2p}{s} \rfloor + 1$ to Stage 1's opening convolution ($k = 11, s = 4, p = 0$) and overlapping max pool ($k = 3, s = 2$) confirms the dimensions:
$$
H_{\text{conv1}} = \left\lfloor \frac{227 - 11 + 2(0)}{4} \right\rfloor + 1 = 55, \qquad H_{\text{pool1}} = \left\lfloor \frac{55 - 3}{2} \right\rfloor + 1 = 27
$$

```python
class AlexNet(nn.Module):
    """AlexNet implemented from scratch (Krizhevsky et al., 2012).
    Expects input of shape (N, 3, 227, 227)."""

    def __init__(self, num_classes: int = 1000, dropout: float = 0.5):
        super().__init__()
        self.features = nn.Sequential(
            # Conv1
            nn.Conv2d(3, 96, kernel_size=11, stride=4, padding=0),
            nn.ReLU(inplace=True),
            nn.MaxPool2d(kernel_size=3, stride=2),
            # Conv2
            nn.Conv2d(96, 256, kernel_size=5, padding=2),
            nn.ReLU(inplace=True),
            nn.MaxPool2d(kernel_size=3, stride=2),
            # Conv3
            nn.Conv2d(256, 384, kernel_size=3, padding=1),
            nn.ReLU(inplace=True),
            # Conv4
            nn.Conv2d(384, 384, kernel_size=3, padding=1),
            nn.ReLU(inplace=True),
            # Conv5
            nn.Conv2d(384, 256, kernel_size=3, padding=1),
            nn.ReLU(inplace=True),
            nn.MaxPool2d(kernel_size=3, stride=2),
        )
        # Adaptive pool makes the classifier robust to small input-size changes
        self.avgpool = nn.AdaptiveAvgPool2d((6, 6))
        self.classifier = nn.Sequential(
            nn.Dropout(p=dropout),
            nn.Linear(256 * 6 * 6, 4096),
            nn.ReLU(inplace=True),
            nn.Dropout(p=dropout),
            nn.Linear(4096, 4096),
            nn.ReLU(inplace=True),
            nn.Linear(4096, num_classes),
        )

    def forward(self, x):
        x = self.features(x)
        x = self.avgpool(x)
        x = torch.flatten(x, 1)
        x = self.classifier(x)
        return x
```

Key implementation details:
- **`torch.flatten(x, 1)`:** Preserves batch axis `0` while flattening `(256, 6, 6)` into `(N, 9216)`.
- **`nn.AdaptiveAvgPool2d((6, 6))`:** Enforces a $6 \times 6$ grid prior to flattening regardless of minor input-size shifts (e.g., $224 \times 224$ vs. $227 \times 227$), preventing `nn.Linear` shape mismatches.
- **`inplace=True` & Omitted LRN:** `inplace=True` reduces activation memory allocation; legacy LRN layers are omitted per modern PyTorch convention while retaining `Dropout(p=0.5)` ahead of the first two dense layers.

### Configuration-Driven VGG Architecture Builder

A configuration dictionary encodes channel counts and `"M"` max-pooling markers, allowing a single `VGG` class and `_make_layers` factory to instantiate all standard variants:

```python
# Standard VGG configurations. Numbers = conv out-channels, "M" = maxpool.
VGG_CONFIGS = {
    "VGG11": [64, "M", 128, "M", 256, 256, "M", 512, 512, "M", 512, 512, "M"],
    "VGG13": [64, 64, "M", 128, 128, "M", 256, 256, "M", 512, 512, "M", 512, 512, "M"],
    "VGG16": [64, 64, "M", 128, 128, "M", 256, 256, 256, "M",
              512, 512, 512, "M", 512, 512, 512, "M"],
    "VGG19": [64, 64, "M", 128, 128, "M", 256, 256, 256, 256, "M",
              512, 512, 512, 512, "M", 512, 512, 512, 512, "M"],
}


class VGG(nn.Module):
    """VGG implemented from scratch (Simonyan & Zisserman, 2014).
    Expects input of shape (N, 3, 224, 224)."""

    def __init__(self, config="VGG16", num_classes=1000, batch_norm=False, dropout=0.5):
        super().__init__()
        self.features = self._make_layers(VGG_CONFIGS[config], batch_norm)
        self.avgpool = nn.AdaptiveAvgPool2d((7, 7))
        self.classifier = nn.Sequential(
            nn.Linear(512 * 7 * 7, 4096),
            nn.ReLU(inplace=True),
            nn.Dropout(p=dropout),
            nn.Linear(4096, 4096),
            nn.ReLU(inplace=True),
            nn.Dropout(p=dropout),
            nn.Linear(4096, num_classes),
        )

    @staticmethod
    def _make_layers(config, batch_norm):
        layers = []
        in_channels = 3
        for v in config:
            if v == "M":
                layers.append(nn.MaxPool2d(kernel_size=2, stride=2))
            else:
                layers.append(nn.Conv2d(in_channels, v, kernel_size=3, padding=1))
                if batch_norm:
                    layers.append(nn.BatchNorm2d(v))
                layers.append(nn.ReLU(inplace=True))
                in_channels = v
        return nn.Sequential(*layers)

    def forward(self, x):
        x = self.features(x)
        x = self.avgpool(x)
        x = torch.flatten(x, 1)
        x = self.classifier(x)
        return x
```

Five `"M"` pooling stages divide a $224 \times 224$ input by $2^5 = 32$ to $7 \times 7$ with $512$ channels ($25{,}088$ flattened features). Setting `batch_norm=True` inserts `nn.BatchNorm2d(v)` before each ReLU (`VGG-BN`, removing the need for progressive initialization), and `Dropout(p=0.5)` follows `Linear -> ReLU` per `torchvision` convention (unlike `AlexNet`, which places `Dropout` before `Linear`).

### Forward-Pass Verification and Parameter Analysis

Running a synthetic $N = 2$ batch inside `torch.no_grad()` disables autograd graph construction while checking shapes and counting total vs. trainable parameters:

```python
def count_parameters(model):
    total = sum(p.numel() for p in model.parameters())
    trainable = sum(p.numel() for p in model.parameters() if p.requires_grad)
    return total, trainable

with torch.no_grad():
    x_alex = torch.randn(2, 3, 227, 227, device=device)
    x_vgg = torch.randn(2, 3, 224, 224, device=device)
    out_alex = alexnet(x_alex)
    out_vgg = vgg16(x_vgg)

for name, model, out in [("AlexNet", alexnet, out_alex), ("VGG16", vgg16, out_vgg)]:
    total, trainable = count_parameters(model)
    print(f"{name:8s} | output shape: {tuple(out.shape)} | "
          f"params: {total:,} (trainable: {trainable:,})")
```

| Model | Input Tensor Shape | Output Shape | Total Parameters | Trainable Parameters | First FC Layer (`FC1`) Share |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **AlexNet** | $(2, 3, 227, 227)$ | $(2, 1000)$ | $62{,}378{,}344$ ($\approx 62.4\text{M}$) | $62{,}378{,}344$ | $9{,}216 \times 4{,}096 + 4{,}096 \approx 37.8\text{M}$ ($60.5\%$) |
| **VGG16** | $(2, 3, 224, 224)$ | $(2, 1000)$ | $138{,}357{,}544$ ($\approx 138.4\text{M}$) | $138{,}357{,}544$ | $25{,}088 \times 4{,}096 + 4{,}096 \approx 102.8\text{M}$ ($74.3\%$) |

> [!note] Why Fully Connected Layers Dominate Classic CNN Memory
> Despite $13$ convolutional layers, **$74.3\%$ of VGG16's $138.4\text{M}$ parameters** sit in `FC1` ($25{,}088 \to 4{,}096$), and all three FC layers comprise nearly $90\%$ of total weights; similarly, `FC1` consumes $60.5\%$ of AlexNet's weights. Later backbones like ResNet eliminated this bottleneck using **Global Average Pooling (GAP)**, averaging each $512$-channel spatial map to a scalar so a single linear head requires only $512 \times 1{,}000 \approx 0.5\text{M}$ weights.

![[dl_w03_alexnet_vgg_params.webp]]

## Sanity-Training Pipeline on Streamed Cloud Data

### Memory-Efficient S3 Data Loading and Preprocessing

To sanity-check backpropagation without exhausting notebook RAM, `load_s3_csv_memory_efficient` streams `train.csv` (one label column + $3{,}072$ pixel columns for $32 \times 32 \times 3$ RGB images) using three safeguards: `nrows=5000` capping, `dtype=np.uint8` ($8\times$ smaller than `int64`/`float64`), and explicit `del df; gc.collect()`. `CSVDataset` encodes targets via `LabelEncoder` as `torch.long` (required by `nn.CrossEntropyLoss`), reshapes pixels to `(32, 32, 3)`, upsamples to $227 \times 227$, converts to channels-first `[0, 1]` floats via `T.ToTensor()`, and normalizes with CIFAR-10 channel statistics ($\mu = [0.4914, 0.4822, 0.4465]$, $\sigma = [0.2470, 0.2435, 0.2616]$):

```python
class CSVDataset(Dataset):
    """Memory-efficient Dataset reading flat image pixels with encoded targets."""
    def __init__(self, labels_np, pixels_np, transform=None, img_shape=(32, 32, 3)):
        self.transform = transform
        self.img_shape = img_shape
        self.label_encoder = LabelEncoder()
        encoded_labels = self.label_encoder.fit_transform(labels_np)

        self.labels = torch.tensor(encoded_labels, dtype=torch.long)
        self.pixels = pixels_np
        self.num_classes = len(self.label_encoder.classes_)

    def __len__(self):
        return len(self.labels)

    def __getitem__(self, idx):
        img = self.pixels[idx].reshape(self.img_shape)
        label = self.labels[idx]
        if self.transform:
            img = self.transform(img)
        return img, label


def load_s3_csv_memory_efficient(s3_uri: str, max_rows: int = 5000):
    """Streams S3 CSV with optimized dtypes and row limits to prevent RAM exhaustion."""
    parsed = urlparse(s3_uri)
    bucket, key = parsed.netloc, parsed.path.lstrip("/")
    s3_client = boto3.client("s3")
    response = s3_client.get_object(Bucket=bucket, Key=key)

    df = pd.read_csv(io.BytesIO(response["Body"].read()), nrows=max_rows, dtype=np.uint8)
    labels = df.iloc[:, 0].values
    pixels = df.iloc[:, 1:].values

    del df
    gc.collect()
    return labels, pixels
```

`DataLoader(..., num_workers=0)` avoids worker-process memory duplication, and the training loop executes the standard five-step cycle (`model.train()`, `optimizer.zero_grad()`, forward/loss, `loss.backward()`, `optimizer.step()`):

```python
transform = T.Compose([
    T.ToPILImage(),
    T.Resize((227, 227)),
    T.ToTensor(),
    T.Normalize(mean=[0.4914, 0.4822, 0.4465], std=[0.2470, 0.2435, 0.2616]),
])

labels, pixels = load_s3_csv_memory_efficient(TRAIN_S3_URI, max_rows=5000)
trainset = CSVDataset(labels, pixels, transform=transform)
loader = DataLoader(trainset, batch_size=16, shuffle=True, num_workers=0)

model = AlexNet(num_classes=trainset.num_classes).to(device)
criterion = nn.CrossEntropyLoss()
optimizer = torch.optim.Adam(model.parameters(), lr=1e-4)

model.train()
max_batches = 20
for i, (images, target_labels) in enumerate(loader):
    if i >= max_batches:
        break
    images, target_labels = images.to(device), target_labels.to(device)

    optimizer.zero_grad()
    outputs = model(images)
    loss = criterion(outputs, target_labels)
    loss.backward()
    optimizer.step()

    if i % 5 == 0:
        print(f"batch {i:3d} | loss = {loss.item():.4f}")
```

### Training Configuration and Observed Loss Trajectory

Streaming `5000` rows detected **$256$ unique classes** (`uint8` range $0\text{--}255$ in column `0`); setting `num_classes = trainset.num_classes` dynamically prevented an out-of-bounds target error in `nn.CrossEntropyLoss`.

| Training Parameter / Metric | Value Observed in Lab |
| :--- | :--- |
| **Subset Loaded** | $5{,}000$ samples streamed from S3 (`dtype=np.uint8`) |
| **Detected Classes ($C$)** | $256$ unique classes (via `LabelEncoder`) |
| **Batch Size / Workers** | `batch_size = 16`, `shuffle = True`, `num_workers = 0` |
| **Loss Function & Optimizer** | `nn.CrossEntropyLoss()`, `Adam` ($\text{lr} = 10^{-4}$) |
| **Sanity Run Length** | `max_batches = 20` on `cpu` |

| Batch Index | Cross-Entropy Loss |
| :--- | :--- |
| **Batch `0`** | $5.5489$ |
| **Batch `5`** | $5.5542$ |
| **Batch `10`** | $5.5484$ |
| **Batch `15`** | $5.1185$ |

For an untrained classifier predicting roughly uniform probabilities $p_k \approx \frac{1}{256}$, the expected initial cross-entropy loss is:
$$
\mathcal{L}_0 = -\ln\left(\frac{1}{256}\right) = \ln(256) \approx 5.5452
$$
Starting at $5.5489$ and decreasing to $5.1185$ by Batch `15` confirms clean gradient propagation across all eight layers.

## End-to-End Object Detection with Ultralytics YOLOv8

### Single-Pass Inference Pipeline and Runtime Profile

Loading the nano checkpoint **`yolov8n.pt`** ($6.2\text{ MB}$) runs single-pass detection on `https://ultralytics.com/images/bus.jpg` ($134.2\text{ KB}$):

```python
from ultralytics import YOLO
import matplotlib.pyplot as plt

# 'yolov8n.pt' = nano model: small & fast, downloaded automatically on first run.
model_yolo = YOLO("yolov8n.pt")
SAMPLE = "https://ultralytics.com/images/bus.jpg"

results = model_yolo(SAMPLE)  # single-pass inference + built-in NMS

for r in results:
    print(f"Detected {len(r.boxes)} objects:")
    for box in r.boxes:
        cls_id = int(box.cls[0])
        conf = float(box.conf[0])
        xyxy = [round(v, 1) for v in box.xyxy[0].tolist()]
        print(f"  {r.names[cls_id]:12s} conf={conf:.2f} box={xyxy}")

# r.plot() returns a BGR NumPy array with boxes drawn; convert BGR -> RGB for Matplotlib.
annotated = results[0].plot()          # (H, W, 3) BGR
annotated_rgb = annotated[:, :, ::-1]  # BGR -> RGB

plt.figure(figsize=(8, 8))
plt.imshow(annotated_rgb)
plt.axis("off")
plt.title("YOLOv8 detections")
plt.show()
```

Internally, `model_yolo(SAMPLE)` applies **letterbox resizing** (aspect-ratio-preserving scaling with gray edge padding) to shape $(1, 3, 640, 480)$, runs the single-pass forward network, and executes confidence filtering plus NMS. CPU latencies: **Preprocess** $24.2\text{ ms}$, **Inference** $254.7\text{ ms}$, **Postprocess (box decoding + NMS)** $37.9\text{ ms}$ ($\sim 317\text{ ms}$ total).

### Detection Results, Confidence Analysis, and Visualization

Unpacking `r.boxes` returns class ID (`box.cls[0]`, mapped via `r.names[cls_id]`), confidence (`box.conf[0]`), and pixel corner coordinates `[x1, y1, x2, y2]` (`box.xyxy[0]`):

| # | Predicted Class | Confidence | Bounding Box $[x_1, y_1, x_2, y_2]$ (px) | Spatial & Visual Interpretation |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `bus` | $0.87$ | $[22.9, 231.3, 805.0, 756.8]$ | Dominant central vehicle spanning most of the frame |
| 2 | `person` | $0.87$ | $[48.6, 398.6, 245.3, 902.7]$ | Clearly visible foreground pedestrian |
| 3 | `person` | $0.85$ | $[669.5, 392.2, 809.7, 877.0]$ | Unoccluded pedestrian on the right |
| 4 | `person` | $0.83$ | $[221.5, 405.8, 345.0, 857.5]$ | Clearly visible pedestrian near center-left |
| 5 | `person` | $0.26$ | $[0.0, 550.5, 63.0, 873.4]$ | Severely cropped at the extreme left edge ($x_1 = 0.0$, width $63\text{ px}$) |
| 6 | `stop sign` | $0.26$ | $[0.1, 254.5, 32.6, 324.9]$ | Tiny, heavily clipped edge object ($32.5 \times 70.4\text{ px}$ at $x_1 = 0.1$) |

Unoccluded central targets achieve $0.83\text{--}0.87$ confidence, while the edge-clipped detections ($x_1 = 0.0, 0.1$) drop to $0.26$, just above Ultralytics' $0.25$ display threshold. Finally, `results[0].plot()` returns an OpenCV **BGR** `(H, W, 3)` array, requiring `annotated[:, :, ::-1]` channel reversal to **RGB** for `matplotlib.pyplot.imshow()`.

## Lab Synthesis and Architectural Takeaways

> [!summary] Key Practical Lessons from Module 3 Experiential Learning
> 1. **Spatial Geometry Made Concrete:** Implementing `nn.Conv2d` and `nn.MaxPool2d` verifies how kernel size, stride, and padding govern resolution (e.g., AlexNet Stage 1 reducing $227 \times 227 \to 55 \times 55 \to 27 \times 27$).
> 2. **Depth with Uniform Small Kernels:** A configuration dictionary and layer factory cleanly generate `VGG11`–`VGG19` (with optional `BatchNorm2d`).
> 3. **The Dense-Head Parameter Bottleneck:** `FC1` alone holds $60.5\%$ of AlexNet's $62.4\text{M}$ parameters and $74.3\%$ of VGG16's $138.4\text{M}$ parameters, directly motivating Global Average Pooling in modern architectures.
> 4. **Classification vs. Single-Pass Detection:** AlexNet and VGG emit $(N, C)$ whole-image logits, whereas YOLOv8 predicts multiple pixel-space bounding boxes, labels, and confidences in a single forward pass.

Every architecture in Week 3—from image classifiers to YOLO and U-Net—operates on fixed **2D spatial grids**. Real-world modalities such as text, speech, and financial or sensor telemetry unfold as **ordered, variable-length temporal sequences**, motivating **Recurrent Neural Networks (RNNs)** in **Week 4**.

---

# Skeleton Index

## 3.1 Evolution of CNN Architectures and AlexNet

### The Architectural Revolution in Computer Vision

**From Handcrafted Features to Deep Hierarchical Blueprints**
- Contrast pre-2012 handcrafted feature engineering against end-to-end deep convolutional feature learning and identify the major forces behind the post-2012 leap in computer vision.
- Identify what modern benchmark CNN architectures share in common and what fundamentally differentiates them.

**LeNet-5: The Foundational CNN Template**
- State the original task for which LeNet-5 was created and identify its primary creator.
- Describe the staged architectural blueprint of LeNet-5—distinguishing its feature-extracting backbone from its classification head—and explain why it remains foundational for contemporary CNNs.

### AlexNet: The 2012 Deep Learning Turning Point

**ImageNet and the ILSVRC Stress Test**
- Distinguish the full ImageNet database from the curated ILSVRC benchmark subset in terms of scale and purpose, and explain why training deep CNNs on real-world image datasets was considered nearly impossible prior to 2012.
- Contrast **top-1 error** against **top-5 error** on large multi-class image benchmarks.

**Layer-by-Layer Anatomy and Engineering Scale**
- Trace the layer-by-layer structure of AlexNet from input image to final classification output, including its convolutional stack, pooling stages, dense layers, and softmax output classifier.
- Describe the engineering scale and multi-GPU training setup required to train AlexNet.

**ReLU: Breaking the Saturation Bottleneck**
- Define the Rectified Linear Unit (ReLU) mathematically.
- Explain how ReLU mitigates the vanishing gradient problem compared to traditional saturating activations and describe its impact on training speed and input normalization.

**Regularization: Dropout, Data Augmentation, and Local Response Normalization**
- Explain how dropout operates during training, identify where it is placed in AlexNet, and explain how it prevents brittle neuron co-adaptations.
- Describe the spatial cropping, reflection, PCA-based color-jittering, and test-time averaging strategies used by AlexNet.
- Explain the mechanism and biological inspiration of Local Response Normalization (LRN) and summarize the combined generalization impact of data augmentation and LRN.
- **Example: Computing AlexNet's Training Patch Expansion Factor:** During training, AlexNet resizes base images to $256 \times 256$ pixels and extracts random $224 \times 224$ crops along with their horizontal reflections. Verify how this augmentation scheme expands the effective number of distinct training patches per image by a factor of $2{,}048$.

**Historic Impact, Practical Implementation, and Limitations**
- Summarize AlexNet's ILSVRC 2012 breakthrough and its lasting legacy on subsequent architectures, hardware usage, and transfer learning.
- Distinguish **total parameters** from **trainable parameters** and explain how practitioners monitor optimization health when implementing AlexNet from scratch on a dataset like CIFAR-10.
- Analyze why standard CNN classifiers like AlexNet and VGGNet are ineffective for heavy image denoising and identify the class of generative models better suited for that task.

### Beyond AlexNet: GoogLeNet, ResNet, DenseNet, and EfficientNet

**GoogLeNet and the Inception Module**
- Explain the core design philosophy of GoogLeNet's Inception module and describe how it processes multiple filter sizes in parallel and combines their outputs.
- Explain how a $1 \times 1$ convolution operates across feature channels, why it serves as a channel bottleneck, and compare GoogLeNet's depth and parameter efficiency relative to AlexNet.

**ResNet and Residual Skip Connections**
- Distinguish the accuracy **degradation** problem in very deep plain CNNs from overfitting.
- Explain how ResNet's residual skip connections operate mechanically to resolve vanishing gradients and degradation, enabling extreme depth.

**DenseNet: Dense Feature Reuse and Transition Layers**
- Contrast DenseNet's inter-layer skip-connection mechanism against ResNet's, describe how layers are wired inside a dense block, and state the formula for the number of connections as a function of layer count.
- Explain the key advantages of dense connectivity over traditional sequential architectures.
- List the sequence of operations inside a DenseNet transition layer, define the growth rate hyperparameter, and name common DenseNet variants.

**EfficientNet and Compound Scaling**
- Critique naive single-dimension network scaling.
- Define EfficientNet's compound scaling principle, identifying the dimensions scaled together, how the baseline is obtained via Neural Architecture Search (NAS), and the role of the compound coefficient.

**Comparative Overview of Landmark CNN Architectures**
- Compare LeNet-5, AlexNet, VGGNet, GoogLeNet, ResNet, DenseNet, and EfficientNet across their signature architectural innovations, depth philosophy, and efficiency trade-offs.

## 3.2 VGG Networks: Deep CNN Design and Transfer Learning

### The Depth-First Philosophy of VGG

**Replacing Large Kernels with Uniform Small Convolutions**
- State the central architectural proposition of VGGNet, contrast its filter design against AlexNet, and justify why $3 \times 3$ is the smallest symmetric spatial kernel.
- Distinguish **classification** from **localization**, summarize VGG's performance at ILSVRC 2014, and state the fundamental principle it proved about network depth versus filter size.

**Receptive Fields, Parameter Efficiency, and Non-Linearity**
- Define **effective receptive field** and explain the mathematical advantages of replacing a single large convolutional filter with a stack of uniform small filters.
- **Example: Parameter and Receptive-Field Comparison for Stacked Convolutions:** Suppose a convolutional stage operates over a constant channel depth $C$ (or per single channel, setting $C = 1$). (1) Compare the parameter count and effective receptive field of a single $7 \times 7$ convolutional filter against a stack of three consecutive $3 \times 3$ convolutional filters, and calculate the percentage reduction in parameters. (2) Perform the same comparison between a single $5 \times 5$ convolutional filter and a stack of two consecutive $3 \times 3$ convolutional filters.

### Modular VGG Architecture and Variants

**Anatomy of the VGG Block and Channel Progression**
- Describe the structure of a modular VGG block, trace how spatial resolution and channel depth evolve across the convolutional stages and dense head, and explain why channel depth expands following spatial downsampling.
- Explain the naming convention of VGG variants (VGG-11, VGG-13, VGG-16, VGG-19) in terms of learnable convolutional and fully connected weight layers.

**VGG-16 vs. VGG-19: The Law of Diminishing Returns**
- Compare the architectural differences, parameter footprints, memory consumption, speed, and accuracy between VGG-16 and VGG-19.
- Justify which VGG variant is favored in practical production deployments and why.

### Training Discipline and Regularization Strategy

**Optimization, Weight Decay, and Dropout**
- Specify the optimizer (with momentum), learning-rate adjustment policy, $L_2$ weight-decay regularization, and dense-layer dropout discipline used to train VGG.

**Progressive Initialization and Multi-Scale Training**
- Explain VGG's progressive initialization strategy and why it was necessary for deep variants.
- Describe multi-scale training (jittering) and data augmentation in VGG and explain what visual invariance they enforce.

### Transfer Learning, Applications, and Historical Legacy

**Feature Extraction vs. Fine-Tuning**
- Explain why pre-trained ImageNet VGG weights transfer effectively across unrelated domains.
- Contrast **feature extraction** against **fine-tuning**, specifying which layers are frozen or updated, how the learning rate is adjusted, and when each strategy is preferred.

**Real-World Applications and Lasting Legacy**
- List major real-world domains where VGG is deployed, define **facial embeddings**, and explain how VGG's intermediate feature maps define a **perceptual loss** for neural style transfer (including why variants without Batch Normalization are preferred).
- Explain the pillars of VGG's enduring legacy within the CNN architectural timeline.

## 3.3 Introduction to YOLO and Its Detection Architecture

### From Two-Stage Pipelines to Single-Shot Detection

**Bottlenecks of Two-Stage Detectors (R-CNN)**
- Distinguish **object detection** (with bounding boxes) from image classification and describe the sequential stages of traditional two-stage detectors like R-CNN.
- Identify the computational and optimization bottlenecks that prevent two-stage pipelines from achieving real-time deployment.

**The YOLO Philosophy: Unified Single-Pass Regression**
- Define how YOLO reframes object detection as a single-pass regression problem compared to two-stage pipelines.
- Contrast the speed profile of Base YOLO and Fast YOLO relative to live video frame rates and explain why global image inspection improves background accuracy.

### Grid-Based Spatial Encoding and Output Tensor

**Grid Division and the Spatial Responsibility Rule**
- Explain how YOLO partitions an input image and state the spatial responsibility rule determining which cell detects a given object.

**Bounding Box Parameterization and Confidence Scores**
- List the parameters predicted for every bounding box and distinguish the coordinate reference frame used for center coordinates versus width and height.
- State the mathematical formula for a bounding box's confidence score and interpret high versus zero confidence values.
- Distinguish **confidence score** from **conditional class probability**, explain how class probabilities are represented per grid cell in YOLOv1, and explain how the two quantities combine at inference.

**End-to-End Architecture and Unified Output Tensor**
- Trace the high-level convolutional-to-dense flow of YOLOv1 and state the general output tensor dimension formula in terms of grid size, boxes per cell, and class count.
- **Example: Deriving the YOLOv1 Output Tensor Dimensions:** The original YOLOv1 architecture divides an input image into a $7 \times 7$ grid ($S = 7$), predicts $B = 2$ bounding boxes per cell (each parameterized by $5$ values: $x, y, w, h$, and confidence), and is trained on the Pascal VOC dataset with $C = 20$ object classes. Determine the exact dimensions of YOLOv1's unified output tensor and explain what each slice encodes.

### Training and Post-Processing Mechanics

**The Multi-Component YOLO Loss Function**
- Decompose YOLO's end-to-end loss function into its distinct error components.
- Explain why width and height errors use square-root transformations inside the localization loss.
- Justify the asymmetric weighting scheme across coordinate error, occupied-cell confidence error, and empty-cell confidence error.

**Non-Maximum Suppression (NMS)**
- Explain why YOLO generates overlapping candidate boxes during inference.
- Trace the step-by-step Non-Maximum Suppression (NMS) algorithm used to produce clean final detections.

### Architectural Trade-Offs, Limitations, and Evolution

**Speed-Resolution Trade-Offs and Core Structural Limitations**
- Analyze the trade-off between input image resolution and inference frame rate in YOLO.
- Identify and explain the core structural limitations of early YOLO models (small objects, crowded scenes, aspect ratio generalization, and MSE localization errors).

**Evolution Across YOLO Versions (YOLOv1 to YOLOv8)**
- Distinguish **bounding boxes**, **anchor boxes**, and **anchor-free** detection heads, and explain the roles of Feature Pyramids, binary cross-entropy, backbone–neck–head anatomy, and Mosaic data augmentation.
- Trace the major architectural additions from YOLOv1 through YOLOv2 (YOLO9000), YOLOv3, YOLOv4, YOLOv5, and YOLOv8, linking each innovation to the limitation or capability it improved.

## 3.4 YOLO Applications and Object Detection Evaluation

### Intersection over Union (IoU): From Overlap to Decisions

**Formal Definition and Decision Thresholding**
- Define Intersection over Union (IoU) mathematically, interpret its numerator, denominator, range, and boundary values.
- Explain how IoU thresholding converts continuous box outputs into discrete correctness decisions and analyze how safety-critical applications adjust this threshold.

### Evaluating Object Detectors

**Precision and Recall in Object Detection**
- Define True Positives ($TP$), False Positives ($FP$), and False Negatives ($FN$) in object detection and explain why True Negatives ($TN$) are ill-defined for bounding-box evaluation.
- Define Precision and Recall mathematically, specify which failure mode each metric tracks, and analyze how varying the confidence threshold trades them off.

**Mean Average Precision: mAP50 vs. mAP50-95**
- Explain how the Precision-Recall curve, Average Precision (AP), and Mean Average Precision (mAP) are constructed, and contrast the role of the confidence threshold against the IoU threshold.
- Distinguish between $\text{mAP}_{50}$ and $\text{mAP}_{50\text{--}95}$ in terms of IoU thresholding rigor and what each reveals about localization tightness.

### Production Deployment Loop and Real-World Applications

**End-to-End Inference, Filtering, and Evaluation Loop**
- Map out the full closed-loop lifecycle of a deployed YOLO system from dataset training through inference, filtering, evaluation, and iterative refinement.

**Industry Deployments and Ultralytics Inference**
- Identify major industrial domains deploying real-time YOLO detection and explain why practitioners typically load pre-trained models via frameworks like Ultralytics rather than training from scratch.
- **Example: Interpreting YOLOv8 Detections and Confidence Scores Under Partial Occlusion:** Running a pre-trained Ultralytics YOLOv8 model on a street-scene bus photograph produces $6$ detected objects with the following labels and confidence scores: Bus ($87\%$), Person 1 ($87\%$), Person 2 ($85\%$), Person 3 ($83\%$), Person 4 ($26\%$), and Stop sign ($26\%$). Explain why the first four detections carry high confidence ($83\%$–$87\%$) while the last two detections drop sharply to $26\%$, and describe how confidence thresholding governs which boxes appear in a final deployment.

**Diagnosing Real-World Detection Failures**
- **Example: Root-Cause Analysis of a Real-World Traffic-Camera Misclassification:** In a real-world automated traffic-enforcement incident in Bangalore, a solo motorcyclist carrying a guitar strapped to his back was automatically issued a traffic challan by an AI-enabled CCTV system claiming there was a pillion rider not wearing a helmet. Diagnose the two primary technical root causes behind this detection failure.

## 3.5 U-Net for Image Segmentation

### The Semantic Segmentation Challenge

**Pixel-Level Prediction and Biomedical Data Scarcity**
- Contrast image classification, object detection, **semantic segmentation**, and **instance segmentation** in terms of output granularity and clinical utility.
- Explain the unique data scarcity challenge faced in biomedical image segmentation.

**Limitations of Sliding-Window Segmentation**
- Describe how earlier sliding-window CNN segmentation models operated and explain their major flaws.
- Explain how U-Net's end-to-end paradigm resolves those flaws.

### The Symmetric U-Shaped Architecture

**Contracting Path (Encoder) and Bottleneck**
- Describe the layer operations inside U-Net's contracting path and trace how spatial dimensions and feature channel depth evolve down to the bottleneck.
- Explain the representational role of the contracting path and bottleneck, and contrast the meaning of **bottleneck** in U-Net against its meaning in GoogLeNet/ResNet.

**Expanding Path (Decoder) and Final Pixel Mapping**
- Explain how U-Net's expanding path restores spatial resolution and channel depth, and describe the mechanism of **transposed convolutions** (up-convolutions).
- Explain why the final output segmentation mask in the original U-Net is slightly smaller than the input tile.
- State the role of the final $1 \times 1$ convolutional projection layer in generating the output class channels.

**Skip Connections: Restoring Fine Spatial Boundaries**
- Explain what spatial information is lost during encoder downsampling.
- Describe how U-Net skip connections operate across matching resolution levels and explain why combining encoder and decoder feature maps yields accurate object boundaries.
- Compare the three distinct meanings of **skip connections** across ResNet, DenseNet, and U-Net, and explain how the **encoder-decoder** paradigm generalizes beyond computer vision.

### Training Effectively with Scarce Annotations

**Elastic Deformations and Geometric Augmentation**
- Explain what elastic deformations do to training images (and their corresponding masks) and why they are uniquely suited to biomedical segmentation.
- Identify the additional geometric augmentations paired with elastic deformations.

**Border-Weighted Loss and End-to-End Training Loop**
- Explain the motivation and mechanism of U-Net's border-weighted loss function when segmenting closely packed cells.
- Trace the complete end-to-end U-Net training loop from annotated inputs to weight updates.

## 3.6 Experiential Learning: Implementing AlexNet, VGG16, and YOLOv8 Inference

### Lab Objectives and Environment Setup
- State the five practical objectives of the Module 3 experiential learning lab and explain the pedagogical value of building classic CNNs from primitive PyTorch layers.
- Explain how PyTorch performs hardware-agnostic device selection and why a headless OpenCV package is used in cloud notebook environments.

### Building Classic CNN Classifiers from Scratch

**AlexNet Implementation from Primitive PyTorch Layers**
- Interpret PyTorch's $(N, C, H, W)$ tensor convention and explain why PyTorch classification models output raw logits without a trailing Softmax layer.
- Trace the layer-by-layer spatial dimensions, channel counts, kernel sizes, strides, and padding of AlexNet from its expected input resolution through its five convolutional stages and dense classifier head, and compute the intermediate spatial dimensions after Stage 1's opening convolution and pooling layer.
- Explain the practical purpose of `torch.flatten(x, 1)`, adaptive pooling before flattening, in-place activations, and dropout placement inside AlexNet's PyTorch implementation.

**Configuration-Driven VGG Architecture Builder**
- Explain how a configuration-driven dictionary and layer-factory method enable a single `VGG` class to instantiate `VGG11`, `VGG13`, `VGG16`, and `VGG19`.
- Trace how spatial resolution and channel depth evolve across VGG's pooling stages from input image to flattened classifier vector.
- Explain how optional Batch Normalization is integrated inside the VGG layer factory and contrast dropout placement between the lab's AlexNet and VGG classifier heads.

**Forward-Pass Verification and Parameter Analysis**
- Describe how to verify a custom PyTorch model's output tensor shapes under `torch.no_grad()` and count total versus trainable parameters using a dummy mini-batch.
- Compare the parameter footprints of AlexNet and VGG16, analyze how parameters are distributed between the convolutional backbone and classifier head, and explain how **Global Average Pooling (GAP)** addresses this bottleneck in later architectures.

### Sanity-Training Pipeline on Streamed Cloud Data

**Memory-Efficient S3 Data Loading and Preprocessing**
- Explain the memory-optimization safeguards used when streaming flattened image CSV data from Amazon S3 in a RAM-constrained environment.
- Contrast the roles of PyTorch's `Dataset` and `DataLoader` (including `num_workers=0`), describe how `CSVDataset` encodes labels and transforms images for AlexNet, and outline the five-step PyTorch training loop choreography.

**Training Configuration and Observed Loss Trajectory**
- Explain why dynamically setting the classifier's output dimension from the encoded dataset prevents runtime errors during training.
- State how to compute the expected initial cross-entropy loss of an untrained classifier over $C$ classes and explain how comparing early-batch training losses against this baseline validates the end-to-end training loop.

### End-to-End Object Detection with Ultralytics YOLOv8

**Single-Pass Inference Pipeline and Runtime Profile**
- Describe the end-to-end steps executed internally when invoking a pre-trained Ultralytics YOLOv8 model on an input image—including **letterbox resizing**—and identify the three latency stages reported per image.
- Explain how to extract each detection's class name, confidence score, and pixel-space corner coordinates from Ultralytics `Results` objects.

**Detection Results, Confidence Analysis, and Visualization**
- Analyze how an object's position near image boundaries and pixel footprint relate to its predicted detection confidence on the sample street scene.
- Explain why channel-order conversion is required before displaying Ultralytics' plotted detection array with Matplotlib.

### Lab Synthesis and Architectural Takeaways
- Synthesize the core architectural and practical takeaways connecting from-scratch AlexNet/VGG implementations, dense-head parameter scaling, and single-pass YOLOv8 object detection, and explain the structural limitation of 2D spatial CNNs that motivates sequential models next.
