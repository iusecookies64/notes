Week 1 established dense fully connected networks, gradient-based optimization, and PyTorch training pipelines on flat tabular data. Applying dense layers directly to raw images destroys 2D spatial geometry and triggers prohibitive parameter growth; this module reconstructs neural architectures around spatial locality:
- **Section 2.1** diagnoses why dense networks fail on image grids and formalizes **Convolutional Neural Networks (CNNs)** via sliding filters, stride, padding, and pooling.
- **Section 2.2** connects spatial feature maps to a classification head and introduces **transfer learning** and fine-tuning.
- **Section 2.3** covers classification evaluation metrics under imbalance alongside CNN regularization (dropout, batch normalisation, and data augmentation).
- **Section 2.4** implements and benchmarks a from-scratch VGG-style CNN against a frozen pretrained ResNet-18 on CIFAR-10 in PyTorch, including diagnosing a silent data-pipeline misalignment bug.

# 2.1 CNN Architecture and Feature Extraction

## Why Standard Fully Connected Networks Fail on Images

Images are represented numerically as grids of **pixels** storing discrete intensity values (typically integers in $[0, 255]$). A **grayscale** image is a 2D matrix of shape $H \times W$, whereas a color image stacks three $H \times W$ planes for Red, Green, and Blue (**RGB**) into a 3D **tensor** of shape $H \times W \times 3$, where each plane is a **channel**. Feeding this spatial tensor directly into a dense network exposes three structural failures.

### Destruction of Spatial Topology and Proximity

A fully connected layer computes $\sigma(\mathbf{W}\mathbf{x} + \mathbf{b})$ over a 1D vector $\mathbf{x}$, forcing an image tensor to be **flattened** row by row before entering the network. Because visual primitives (edges, corners, contours) depend on intensity differences between spatially adjacent pixels, flattening tears apart 2D **topology** and separates vertically adjacent pixels by $W$ array indices (**loss of proximity**), stripping the representation of local geometric context.

> [!example] Example: Flattening a $256 \times 256$ Image
> Consider feeding a modest $256 \times 256$ pixel image into a traditional fully connected neural network. Determine the length of the flattened spatial pixel vector and explain the immediate structural and parametric consequences of this representation.

**Solution:**
Unrolling a $256 \times 256$ spatial grid yields a 1D vector of length:

$$
256 \times 256 = 65{,}536
$$

(For a $3$-channel RGB input, this triples to $256 \times 256 \times 3 = 196{,}608$.) Two consequences follow immediately: vertically adjacent pixels sit $256$ indices apart, destroying local 2D neighborhood structure; and connecting $65{,}536$ inputs to a modest $1{,}000$-unit hidden layer requires $65{,}536 \times 1{,}000 \approx 65.5\text{ million}$ weights in the first weight matrix alone. $\blacksquare$

### Parameter Explosion, Overfitting, and Computational Bottlenecks

Flattening raw pixels triggers three coupled failure modes:

1. **Parameter Explosion:** Dense pixel-to-neuron connectivity scales weights as $O(H \cdot W \cdot C \cdot d_{\text{hidden}})$, rapidly reaching tens of millions or billions of parameters (compounded by multi-channel color inputs).
2. **Severe Overfitting:** Excess degrees of freedom relative to dataset size cause the network to memorize training images and pixel-level noise rather than generalizable visual structure.
3. **Computational Bottlenecks:** Storing, multiplying, and differentiating massive dense matrices across every training iteration becomes memory- and compute-prohibitive.

### The Location Problem (Lack of Translation Invariance)

Because a dense layer assigns an independent weight to each absolute pixel coordinate, learned patterns remain tied to fixed spatial indices. Under a geometric **translation** (shifting an object horizontally or vertically without rotation or scaling), the same object activates an entirely disjoint set of input weights, preventing generalization across object positions.

Resolving topology destruction, parameter explosion, and positional brittleness requires replacing global dense connections with localized, position-invariant spatial operators.

## Core Principles of Convolutional Neural Networks

CNNs solve all three failures through **local receptive fields with weight sharing**, a **spatial hierarchy of vision**, and **translation invariance**.

### Local Receptive Fields and Weight Sharing

Instead of connecting every neuron globally to all pixels, a convolutional layer enforces **local connectivity**: a compact learnable weight matrix—typically $3 \times 3$ or $5 \times 5$, called a **convolutional filter** (or **kernel**)—scans across the image, reading only a **compact local receptive field** at each step. Each filter acts as a specialized local pattern detector (e.g., oriented edges, color gradients, or textures).

> [!note] Watch Out for an Overloaded Term: "Kernel"
> In **CNNs**, a kernel is a small learnable grid of spatial weights (synonymous with *convolutional filter*). This is distinct from a **CUDA GPU kernel** (a parallel compute routine executed across GPU threads) and an **SVM kernel** (an inner-product similarity function).

Crucially, **weight sharing** reuses the identical filter weights at every spatial coordinate as the filter slides across the input. Detecting a vertical edge anywhere in an image requires only $3 \times 3 = 9$ spatial weights regardless of image resolution, reducing parameter counts by orders of magnitude and curbing overfitting.

> [!abstract] Definition: Weight Sharing
> **Weight sharing** is the architectural property of convolutional layers in which the exact same learnable filter (kernel) weights are reused across every spatial location of the input volume, enabling location-independent pattern detection with drastically fewer parameters than a fully connected layer.

### Spatial Hierarchy of Vision

Composing local convolutional layers constructs a **spatial hierarchy of vision** across depth, dividing representation learning into progressive stages:

- **Early layers** extract **low-level features** directly from raw pixels (edges, corners, contrast shifts, colors, line orientations).
- **Middle layers** compose low-level primitives into intermediate **textures, shapes, and motifs** (e.g., fur patterns, wheel spokes, eye contours).
- **Deep layers** assemble motifs into **high-level semantic objects** (e.g., faces, vehicles, animals).

### Translation Invariance

Two distinct properties govern spatial shifts under transformation $T$:

- **Translation equivariance** ($f(T(\mathbf{x})) = T(f(\mathbf{x}))$): A standalone convolutional layer is translation equivariant—shifting the input by $10$ pixels shifts the filter's output activations by $10$ pixels at the same strength.
- **Translation invariance** ($f(T(\mathbf{x})) = f(\mathbf{x})$): The representation remains unchanged under input translation.

CNNs achieve practical **translation invariance** by pairing weight-sharing convolutions with **pooling layers**, which summarize local neighborhoods (e.g., taking the maximum activation) to discard exact pixel coordinates while retaining semantic feature presence under shifts and minor distortions.

We now formalize the exact arithmetic of convolutional layers—filters, activation maps, stride, and padding.

## Convolutional Layers: Filters, Feature Maps, Stride, and Padding

### Filters (Kernels) and Depth Coverage

> [!abstract] Definition: Convolutional Filter (Kernel)
> A **filter** (or **kernel**) is a small window of learnable weights—typically a square spatial grid such as $3 \times 3$ or $5 \times 5$—that slides systematically across an input volume and computes an **element-wise dot product** (multiplying each filter weight by the overlapping input intensity value and summing the products) to produce a single scalar output at each spatial position.

Terminologically, what deep learning calls "convolution" is strictly **cross-correlation**: frameworks such as PyTorch slide the kernel without flipping it horizontally and vertically. Because filter weights are learned via backpropagation rather than fixed, flipping merely re-indexes weights and leaves expressive power identical.

Consider sliding a $3 \times 3$ vertical-edge filter $\mathbf{K}$ over a $5 \times 5$ grayscale patch with bright left columns ($10$) and dark right columns ($0$):

$$
\text{Input patch} =
\begin{bmatrix}
10 & 10 & 0 & 0 & 0 \\
10 & 10 & 0 & 0 & 0 \\
10 & 10 & 0 & 0 & 0 \\
10 & 10 & 0 & 0 & 0 \\
10 & 10 & 0 & 0 & 0
\end{bmatrix},
\qquad
\text{Filter } \mathbf{K} =
\begin{bmatrix}
1 & 0 & -1 \\
1 & 0 & -1 \\
1 & 0 & -1
\end{bmatrix}
$$

Over columns $1$–$3$, the Frobenius inner product evaluates to $3(10\cdot 1 + 10\cdot 0 + 0\cdot (-1)) = +30$; shifting right to columns $2$–$4$ again yields $+30$; shifting to columns $3$–$5$ (all zeros) drops to $0$. Backpropagation learns such kernels automatically from data.

Importantly, **every convolutional filter always spans the entire depth $C_{\text{in}}$ of its input volume**: a $K \times K$ filter on a grayscale image has depth $1$, whereas on a $3$-channel RGB image it is a $K \times K \times 3$ block processing Red, Green, and Blue jointly at each spatial position.

> [!note] Watch Out for an Overloaded Term: "Channel"
> At a CNN's input, **channels** correspond to physical color planes ($1$ for grayscale, $3$ for RGB). Inside hidden layers, **channels** (**feature-map depth**) correspond to the $2$-D outputs of distinct learned filters. Regardless of input type, every filter in the subsequent layer spans all $C_{\text{in}}$ incoming channels simultaneously.

> [!example] Example: Weight Count of a $5 \times 5$ Filter on an RGB Image
> Suppose a convolutional layer applies a $5 \times 5$ spatial filter to a standard RGB color image (depth $3$). How many learnable weights make up a single filter block, and why is it not simply $25$?

**Solution:**
Because a convolutional filter spans the full input channel depth, a $5 \times 5$ filter on a $3$-channel RGB input is a $5 \times 5 \times 3$ tensor:

$$
5 \times 5 \times 3 = 75
$$

The filter contains $75$ learnable weights (plus $1$ optional scalar bias per filter), summing element-wise products across Red, Green, and Blue simultaneously into one scalar output per spatial location. $\blacksquare$

### Activation Maps (Feature Maps) and Volume Stacking

> [!abstract] Definition: Activation Map (Feature Map)
> An **activation map** (also called a **feature map**) is the 2D spatial grid produced by sliding a single convolutional filter across an input volume. Each entry indicates how strongly that filter's targeted feature matched the input at the corresponding spatial location—high values signify a strong match, while low values signify no match.

The **filter** is the learnable weight block stored as model parameters, whereas the **activation map** is the transient 2D output tensor computed per forward pass. Applying multiple distinct filters to the same input (e.g., different filters lighting up on the top loop, straight stem, or interior negative space of a handwritten digit $9$) produces a **bank** of activation maps stacked along the depth axis into a 3D output volume (e.g., $6$ filters preserving $28 \times 28$ resolution yield a $28 \times 28 \times 6$ volume).

Textbooks typically write 3D volumes **channels-last** ($H \times W \times C$), whereas PyTorch stores **channels-first** tensors of shape $(C, H, W)$—and batched 4D tensors of shape $(B, C, H, W)$ (e.g., $(32, 6, 28, 28)$ for batch size $B = 32$).

### Stride and the Output Spatial Dimension Formula

The **stride** hyperparameter $s$ sets the pixel step size between consecutive filter placements:

- **Stride $s = 1$:** Moves one pixel at a time (e.g., windows $(1,2,3), (2,3,4), \dots, (6,7,8)$ across $8$ pixels), preserving maximum spatial detail at higher compute cost.
- **Stride $s = 2$ (or larger):** Jumps $s$ pixels per step (e.g., $(1,2,3), (3,4,5), (5,6,7)$), cutting spatial height and width roughly in half to reduce compute at the cost of fine spatial precision.

> [!theorem] Convolutional Output Dimension Formula
> For an input of spatial size $n$, a convolutional filter of spatial size $f$, and a stride $s$ with no padding ($p = 0$), the spatial dimension $n_{\text{out}}$ of the resulting feature map is:
> $$
> n_{\text{out}} = \left\lfloor \frac{n - f}{s} \right\rfloor + 1
> $$
> When a symmetric zero-padding border of width $p$ is added around every side of the input perimeter (expanding the effective spatial size from $n$ to $n + 2p$), the formula generalizes directly to:
> $$
> n_{\text{out}} = \left\lfloor \frac{n + 2p - f}{s} \right\rfloor + 1
> $$

Here $n$ is input height or width (applied separately per axis for non-square grids), $p$ is zero-padding width per border ($2p$ across opposite sides), $f$ is filter width, $s$ is stride, and $\lfloor \cdot \rfloor$ discards trailing partial windows that cannot fit a full $f \times f$ filter. On our earlier $5 \times 5$ patch with $f = 3, p = 0, s = 1$, $n_{\text{out}} = \lfloor(5 - 3)/1\rfloor + 1 = 3$.

### Padding: Valid vs. Same Padding

Without padding, convolution exhibits a **boundary problem**: interior pixels participate in many receptive fields while border and corner pixels are visited minimally, and every unpadded convolution shrinks spatial resolution until deep feature maps vanish. **Padding** wraps a border of neutral values—typically zeros (**zero padding**)—around the perimeter. (Unlike sequence padding in NLP, which appends dummy tokens to equalize sentence lengths in a batch, CNN padding adds a 2D spatial border.)

| Padding Mode | Mechanism | Effect on Spatial Dimensions | When to Use |
| :--- | :--- | :--- | :--- |
| **Valid Padding** | Applies no padding at all ($p = 0$). | Output shrinks naturally according to $\left\lfloor \frac{n - f}{s} \right\rfloor + 1$. | When spatial shrinkage is acceptable or desired and edge pixels do not require extra preservation. |
| **Same Padding** | Adds just enough zero-padding border around the perimeter so the output matches the input size (for $s = 1$). | Preserves the exact spatial height and width of the input volume. | When building deep networks on complex images where preserving border information and spatial resolution is crucial. |

For unit stride ($s = 1$), setting $n + 2p - f + 1 = n$ gives $p = \frac{f - 1}{2}$ (so $p = 1$ for $f = 3$, and $p = 2$ for $f = 5$).

### The Core Convolutional Layer Pipeline

Each convolutional layer executes a four-step cascade:
1. **Input Volume:** Receive the raw image or prior layer's stacked feature volume.
2. **Filter Bank Convolution:** Slide the filter bank across the volume with stride $s$ and padding $p$.
3. **Non-Linear Activation (ReLU):** Apply $\text{ReLU}(z) = \max(0, z)$ element-wise to zero out negative anti-matches and preserve non-linearity.
4. **Output Volume:** Stack the activated maps along the channel axis into the next 3D tensor.

> [!example] Example: Tracing a $32 \times 32 \times 3$ RGB Input Through Six $5 \times 5 \times 3$ Filters
> A $32 \times 32 \times 3$ RGB color image is passed through a convolutional layer containing $6$ learnable filters, each of size $5 \times 5 \times 3$, using valid padding ($p = 0$) and a stride of $s = 1$. Compute the spatial dimensions of each individual activation map and the dimensions of the final stacked output volume.

**Solution:**
With $n = 32$, $f = 5$, $s = 1$, and $p = 0$:

$$
\begin{aligned}
n_{\text{out}} &= \left\lfloor \frac{n - f}{s} \right\rfloor + 1 \\
               &= \left\lfloor \frac{32 - 5}{1} \right\rfloor + 1 \\
               &= 27 + 1 \\
               &= 28
\end{aligned}
$$

Each of the $6$ filters produces a $28 \times 28$ activation map; stacking all $6$ maps yields an output volume of $28 \times 28 \times 6$ (or $(B, 6, 28, 28)$ in PyTorch). $\blacksquare$

Because convolution alone remains translation equivariant and retains tight pixel-coordinate coupling, CNNs interleave **pooling layers** to introduce spatial invariance and compress feature maps.

## Pooling Layers and Hierarchical Feature Extraction

### Why Pooling Exists After Convolution

A **pooling layer** contains **zero learnable weights** and applies a fixed deterministic summary independently to each channel—compressing $H$ and $W$ while preserving channel depth $C$. Pooling delivers four benefits:

1. **Translation Invariance:** Abstracting exact pixel coordinates inside local windows makes representations robust to small shifts and distortions.
2. **Spatial Compression:** Downsampling $H$ and $W$ reduces activation memory and downstream FLOPs.
3. **Larger Receptive Fields:** A neuron's **receptive field** is the region of raw input pixels that mathematically influences its activation; spatial compression causes fixed-size deeper filters (e.g., $3 \times 3$) to span much larger areas of the input image.
4. **Decreased Overfitting:** Discarding fine-grained spatial noise forces reliance on robust structural cues.

### Max Pooling

> [!abstract] Definition: Max Pooling
> **Max pooling** is a downsampling operation that slides a pooling window (commonly $2 \times 2$ with stride $s = 2$) independently across each depth slice of a feature map and outputs only the **maximum** value within each local region, retaining peak feature presence while discarding weaker activations and background noise.

By performing **peak feature detection** and **noise suppression**, max pooling became the default downsampling operator in classic CNNs such as **AlexNet**, **VGG**, and **ResNet**.

> [!example] Example: $2 \times 2$ Max Pooling on a $4 \times 4$ Feature Map
> A single depth slice of a $4 \times 4$ feature map is downsampled using a $2 \times 2$ max pooling window with a stride of $s = 2$, dividing the grid into four non-overlapping $2 \times 2$ quadrants. The top-left quadrant contains $\{1, 1, 5, 6\}$, the top-right quadrant contains $\{2, 4, 7, 8\}$, the bottom-left quadrant has a maximum value of $3$, and the bottom-right quadrant has a maximum value of $4$. Determine the resulting downsampled feature map.

**Solution:**
With $n = 4$, $f = 2$, and $s = 2$, the output dimension is $\left\lfloor \frac{4 - 2}{2} \right\rfloor + 1 = 2$. Taking the maximum in each quadrant ($\max(1,1,5,6)=6$, $\max(2,4,7,8)=8$, $3$, and $4$) yields the $2 \times 2$ output matrix:

$$
\begin{bmatrix}
6 & 8 \\
3 & 4
\end{bmatrix}
$$

The spatial area is reduced by $4\times$ while preserving peak regional responses. $\blacksquare$

### Average Pooling and Global Average Pooling

> [!abstract] Definition: Average Pooling
> **Average pooling** is a downsampling operation that sums all activation values inside each pooling window and divides by the total number of cells in that window, distributing credit evenly across the neighborhood rather than keeping only the extreme peak.

Averaging preserves diffuse background textures and spatial continuity, making it valuable for dense prediction tasks such as **image segmentation** (pixel-wise labeling) and **image captioning**. In modern classification backbones, it is typically deployed at the end of the feature extractor as **Global Average Pooling (GAP)**, averaging each entire $H \times W$ channel plane into a single scalar (e.g., collapsing $(512, 7, 7)$ across all $49$ spatial entries per channel directly into a $512$-dimensional vector with zero parameters).

> [!example] Example: $2 \times 2$ Average Pooling on a $4 \times 4$ Feature Map
> Apply $2 \times 2$ average pooling with stride $s = 2$ to a $4 \times 4$ single-channel feature map whose four non-overlapping $2 \times 2$ quadrants contain the values:
> - Top-left: $\{2, 2, 9, 4\}$
> - Top-right: $\{7, 3, 6, 1\}$
> - Bottom-left: $\{8, 5, 3, 1\}$
> - Bottom-right: $\{2, 4, 2, 6\}$
>
> Compute the exact $2 \times 2$ downsampled output matrix.

**Solution:**
Computing the arithmetic mean of each $2 \times 2$ window:

$$
\begin{aligned}
\text{Top-left} &= \frac{2 + 2 + 9 + 4}{4} = \frac{17}{4} = 4.25 \\
\text{Top-right} &= \frac{7 + 3 + 6 + 1}{4} = \frac{17}{4} = 4.25 \\
\text{Bottom-left} &= \frac{8 + 5 + 3 + 1}{4} = \frac{17}{4} = 4.25 \\
\text{Bottom-right} &= \frac{2 + 4 + 2 + 6}{4} = \frac{14}{4} = 3.5
\end{aligned}
$$

Assembling the results gives:

$$
\begin{bmatrix}
4.25 & 4.25 \\
4.25 & 3.5
\end{bmatrix}
$$

Every entry contributes equally to its regional summary. $\blacksquare$

### Max Pooling vs. Average Pooling and Empirical Tuning

| Criterion | Max Pooling | Average Pooling |
| :--- | :--- | :--- |
| **Core Operation** | Selects the maximum value in each window. | Computes the arithmetic mean of all values in each window. |
| **What It Preserves** | Peak feature presence; sharpest local signal. | Diffuse signals, smooth textures, and background context. |
| **Noise Handling** | Actively suppresses weak activations and irrelevant noise. | Smooths values rather than discarding weaker activations. |
| **Typical Usage** | Default in intermediate layers of classic CNNs (AlexNet, VGG, ResNet). | Modern CNNs (especially as Global Average Pooling at the end of the network) and continuity-sensitive tasks (segmentation, captioning). |

> [!note] Empirical Selection of Stride, Padding, and Pooling
> Optimal stride, padding mode, and pooling type vary by dataset and task, and are selected empirically via validation performance and trial-and-error tuning.

### Downsampling, Receptive Field Growth, and the Full Extraction Pipeline

Cascading **Convolution $\to$ ReLU $\to$ Pooling** blocks performs progressive **downsampling**—shrinking $H$ and $W$ while typically expanding channel depth $C$. Early units have tiny receptive fields ($3 \times 3$ or $5 \times 5$) capturing edges, whereas by **layer 4**, repeated spatial pooling expands a single unit's receptive field to span roughly $64 \times 64$ raw pixels, enabling global object reasoning.

Once this convolutional stack produces a compact 3D volume of semantic features, Section 2.2 shows how to map those features into class probabilities and reuse pretrained backbones via transfer learning.

---

# 2.2 CNN Classification and Transfer Learning

## Flattening and the Classification Head

Modern vision architectures partition cleanly into a **backbone** (or **convolutional base** / **featurizer**—the stack of convolutional, activation, and pooling layers extracting spatial features) and a task-specific **head** bolted onto the end (for whole-image categorization, the **classification head**).

### Bridging 3D Spatial Maps to 1D Decision Vectors

Because classification requires weighing features jointly across the entire image to output a vector of class scores, the $H \times W \times D$ tensor emitted by the backbone must be converted into a 1D representation—either via Global Average Pooling (as in ResNet) or, in classical CNNs, a **Flattening Layer**:

> [!abstract] Definition: Flattening Layer
> The **Flattening Layer** bridges the 3D convolutional feature space and the 1D decision space of fully connected layers by unrolling an $H \times W \times D$ feature map tensor into a single one-dimensional vector of length $H \times W \times D$.

Flattening merely reshapes memory layout with **zero information loss**. Unlike flattening raw pixels at input (which destroys spatial topology before feature extraction), flattening *after* the convolutional backbone preserves already-extracted semantic activations so a global classifier can combine them.

> [!example] Example: Flattening a $7 \times 7 \times 512$ Feature Volume
> Suppose the final convolutional/pooling block of a production CNN outputs a 3D feature map tensor with height $H = 7$, width $W = 7$, and depth $D = 512$ channels. Determine the exact dimension of the 1D vector produced by the flattening layer.

**Solution:**
Flattening unrolls all entries of the 3D tensor into a 1D vector of length:

$$
H \times W \times D = 7 \times 7 \times 512 = 25{,}088
$$

The $7 \times 7 \times 512$ tensor becomes a $25{,}088$-dimensional feature vector ready for the fully connected head. $\blacksquare$

### Fully Connected (Dense) Layers as the Global Reasoning Stage

Once flattened, dense layers provide global all-to-all connectivity across the feature vector. While convolutions operate strictly locally, dense layers integrate spatially distant evidence concurrently (e.g., combining upper-left ear activations, central fur texture, and lower-right paw activations into a unified class verdict).

### Mathematical Operations, Funnel Architecture, and Softmax

The classification head coordinates three mechanisms:

1. **Affine Transformation and Non-Linearity:** Each hidden dense layer computes:
   $$
   \mathbf{y} = \sigma(\mathbf{W}\mathbf{x} + \mathbf{b})
   $$
   where $\mathbf{x}$ is the incoming 1D feature vector, $\mathbf{W}$ and $\mathbf{b}$ are the learnable weight matrix and bias vector, and $\sigma(\cdot)$ is **ReLU** in hidden layers to maintain non-linearity.
2. **Funnel-Shaped Compression:** Layer widths narrow progressively (e.g., $4{,}096 \to 1{,}024 \to 256 \to C$), distilling high-dimensional evidence down to $C$ class neurons.
3. **Softmax Output Normalization:** The final linear layer outputs unbounded real-valued scores called **logits**. Passing the logit vector through **Softmax** ($\text{softmax}(\mathbf{z})_k = \frac{e^{z_k}}{\sum_j e^{z_j}}$) converts logits into a normalized probability distribution summing to $1.0$ across all $C$ target classes.

Training a complete CNN from random initialization, however, demands massive labeled datasets and compute—motivating **transfer learning**.

## Transfer Learning and Fine-Tuning

### Why Training Deep Vision Models from Scratch Is Prohibitively Expensive

Initializing every convolutional filter randomly and training solely on a small target dataset (e.g., $50$ labeled medical scans) incurs three bottlenecks:
- **Massive Data Requirements:** Deep CNNs require millions of labeled images to learn generalizable hierarchies without overfitting.
- **Extreme Compute and Cost:** Training from scratch demands weeks of high-end GPU clusters and high energy expenditure.
- **Redundant Learning:** Every training run wastes compute relearning universal early-layer primitives (edges, corners, color gradients).

### Core Mechanics of Transfer Learning (Source to Target Domain)

**Pre-trained models** are networks already trained on large-scale **source domain** benchmarks—most notably **ImageNet** ($>1.2\text{ million}$ images across $1{,}000$ classes)—whose backbones encode reusable visual representations.

> [!abstract] Definition: Transfer Learning
> **Transfer learning** is the technique of reusing the learned visual representations of a pre-trained model (trained on a large **source domain** dataset such as ImageNet) and adapting them to a new **target domain** task, drastically reducing data requirements, training time, and compute cost while achieving rapid convergence.

Mechanically, transfer learning splits the pre-trained model at its backbone–head boundary:
1. **Convolutional Backbone:** Retain the pre-trained convolutional layers and **freeze** their weights (setting `requires_grad = False` in PyTorch so backpropagation skips updating them).
2. **Custom Classification Head:** Remove the source $1{,}000$-class head and attach a newly initialized head matching the target class count, training it on target data.

### Feature Extraction vs. Fine-Tuning

1. **Feature Extraction (Full Backbone Freezing):** Freezes the entire convolutional base and trains only the new classification head. Minimizes compute and overfitting risk; optimal for small datasets or rapid prototyping.
2. **Fine-Tuning (Selective or Full Unfreezing):** Unfreezes deeper (or all) convolutional layers while keeping universal early edge filters frozen or gently updated, allowing high-level filters to adapt jointly with the head to target-domain nuances.

> [!warning] Always Use a Very Small Learning Rate When Fine-Tuning
> Unfrozen pre-trained layers require a very small learning rate. Large, noisy gradients from a randomly initialized classification head under a high learning rate can catastrophically overwrite pre-trained backbone representations.

### Strategy Selection Matrix (Dataset Size vs. Task Similarity)

| Target Dataset Size | High Task Similarity (e.g., classifying a new animal breed using ImageNet) | Low Task Similarity (e.g., medical ultrasound scans using ImageNet) |
| :--- | :--- | :--- |
| **Small Dataset** | **Feature Extraction:** Freeze the entire pre-trained base and train only the new classification head. Fast, compute-efficient, and minimizes overfitting risk. | **Selective Freezing (Partial Retraining):** Tricky regime—freeze only the earliest layers (which detect universal lines and basic edges) and retrain the deeper layers and new head on your domain. |
| **Large Dataset** | **Fine-Tuning:** Unfreeze deeper (or all) base layers and gently retrain with a very small learning rate; ample data prevents overfitting and pushes accuracy to its maximum. | **Deep Fine-Tuning or Train from Scratch:** Fine-tune deeply across the network—or, if your dataset is truly massive and compute budget permits, train a model from scratch. |

### Practical Industry Considerations and Beyond Vision

Before adopting a pre-trained model in production, engineers must verify alignment between the pre-trained source domain/input preprocessing and the target data. The same pretraining–adaptation paradigm extends beyond CNNs to sequence and language models (such as RNNs and modern text architectures).

With both from-scratch CNNs and transfer learning established, Section 2.3 develops honest evaluation metrics under class imbalance and regularization defenses against overfitting.

---

# 2.3 CNN Evaluation Metrics and Regularisation

## Evaluation Metrics for Classification

### The Confusion Matrix

A **confusion matrix** cross-tabulates predicted labels against **ground-truth labels**, separating errors by type:

| | **Predicted Positive (Yes / $1$)** | **Predicted Negative (No / $0$)** |
| :--- | :--- | :--- |
| **Actual Positive (Yes / $1$)** | **True Positive ($TP$):** Correctly predicted positive (flawless hit). | **False Negative ($FN$):** Missed positive (**Type II error**). |
| **Actual Negative (No / $0$)** | **False Positive ($FP$):** False alarm / "crying wolf" (**Type I error**). | **True Negative ($TN$):** Correctly predicted negative (correct rejection). |

For $C$-class problems, this generalizes to a $C \times C$ matrix tracking exact pairwise class confusions.

### Accuracy and the Imbalanced Dataset Trap

> [!abstract] Definition: Accuracy
> **Accuracy** is the ratio of correctly classified instances (both true positives and true negatives) to the total number of predictions made:
> $$
> \text{Accuracy} = \frac{TP + TN}{TP + TN + FP + FN}
> $$

Accuracy is reliable **only on balanced datasets**. Under class skew (e.g., $100$ humans, $10$ dogs, $5$–$10$ cats), accuracy masks complete failure on minority classes.

> [!example] Example: The Accuracy Paradox in $1\%$ Fraud Detection
> Suppose you are evaluating a binary classifier on a transaction dataset where genuine fraud is rare, occurring in only $1\%$ of all transactions (with the remaining $99\%$ being legitimate). A lazy, broken model ignores all input features and predicts "no fraud" (Negative) for every single transaction. Evaluate this model's accuracy and explain why it is misleading.

**Solution:**
Predicting Negative universally gives $TP = 0$, $FP = 0$, $TN = 0.99$, and $FN = 0.01$:

$$
\text{Accuracy} = \frac{TP + TN}{TP + TN + FP + FN} = \frac{0 + 0.99}{0 + 0.99 + 0 + 0.01} = 0.99 = 99\%
$$

Despite $99\%$ accuracy, $\text{Recall} = \frac{0}{0 + 0.01} = 0\%$, catching zero fraud cases and proving accuracy misleading under severe imbalance. $\blacksquare$

### Precision: Preventing Costly False Alarms

> [!abstract] Definition: Precision
> **Precision** measures the purity of a model's positive predictions—the proportion of predicted positives that are truly positive:
> $$
> \text{Precision} = \frac{TP}{TP + FP}
> $$

Precision is prioritized whenever **false positives ($FP$)** carry high cost:
- **Email spam filters:** Misclassifying critical client correspondence as spam.
- **Medical alerts triggering invasive follow-ups:** Unnecessary procedures harming patients.
- **Legal red flags or fraud accusations:** Reputational and financial damage from false allegations.

### Recall: Maximizing Detection Completeness

> [!abstract] Definition: Recall
> **Recall** measures the completeness of a model's positive detections—the proportion of actual positive instances that the model correctly identifies:
> $$
> \text{Recall} = \frac{TP}{TP + FN}
> $$

Recall is prioritized whenever **false negatives ($FN$)** are catastrophic:
- **Rare disease detection and medical imaging (e.g., pneumonia on X-ray scans):** Missed pathology leaves patients untreated.
- **Fraud detection:** Undetected fraudulent transactions cause direct financial loss.
- **Safety systems (e.g., nuclear plant monitoring):** Missed hazards risk catastrophic failure.

### The $F_1$ Score: Balancing Precision and Recall

Raising the classification decision threshold increases precision at the expense of recall; lowering it increases recall at the expense of precision. The **$F_1$ score** combines both via their harmonic mean:

> [!abstract] Definition: $F_1$ Score
> The **$F_1$ score** is the **harmonic mean** of precision and recall:
> $$
> F_1 = 2 \cdot \frac{\text{Precision} \cdot \text{Recall}}{\text{Precision} + \text{Recall}}
> $$

Because the numerator multiplies $\text{Precision} \cdot \text{Recall}$, the harmonic mean collapses toward $0$ if either metric fails, preventing high performance on one metric from masking collapse on the other.

> [!example] Example: Arithmetic Mean vs. Harmonic Mean ($F_1$ Score)
> Suppose a classifier achieves a perfect $\text{Precision} = 100\%$ ($1.0$) but a completely broken $\text{Recall} = 0\%$ ($0.0$). Compare the standard arithmetic average of precision and recall against the $F_1$ score, and explain what this contrast reveals.

**Solution:**
Computing both averages:

$$
\text{Arithmetic Mean} = \frac{1.0 + 0.0}{2} = 0.50 = 50\%, \qquad F_1 = 2 \cdot \frac{1.0 \times 0.0}{1.0 + 0.0} = 0 = 0\%
$$

Whereas the arithmetic mean assigns a misleading $50\%$, $F_1$ drops to $0\%$, accurately exposing total recall failure. $\blacksquare$

### Metric Selection in Practice and ROC Curves

| Metric | Primary Focus | Error Penalized Most | Ideal Real-World Domain |
| :--- | :--- | :--- | :--- |
| **Accuracy** | Overall correctness across all classes | Both equally (misleading under imbalance) | Strictly balanced datasets only |
| **Precision** | Purity of positive predictions | False Positives ($FP$, Type I) | Spam filtering, costly alerts, legal flags |
| **Recall** | Completeness of positive detection | False Negatives ($FN$, Type II) | Disease/pneumonia screening, fraud detection, safety monitoring |
| **$F_1$ Score** | Balanced precision and recall | Extreme imbalance in either $FP$ or $FN$ | Imbalanced datasets and sensitive domains like medical scans/X-rays where both misses and false alarms matter |

> [!note] What About ROC Curves?
> **ROC (Receiver Operating Characteristic)** curves plot **sensitivity** (Recall / True Positive Rate, $\frac{TP}{TP + FN}$) against $1 - \text{specificity}$ (where **specificity** is the True Negative Rate $\frac{TN}{TN + FP}$) across all decision thresholds. While informative for threshold analysis, precision, recall, and **$F_1$** often reflect operational error trade-offs more directly in imbalanced medical vision tasks.

When evaluation metrics expose a wide gap between training performance and unseen test accuracy, regularisation is required to prevent memorization.

## Regularisation Techniques for Deep CNNs

### The Overfitting Trap and the Goal of Regularisation

High-capacity CNNs can memorize training-set noise, lighting quirks, and background artifacts—yielding near-perfect training accuracy alongside degraded test accuracy. **Regularisation** biases optimization toward simpler, robust representations via three primary CNN mechanisms: **Dropout**, **Batch Normalisation**, and **Data Augmentation**.

### Dropout: Breaking Neuron Co-Adaptation

Without regularisation, neurons can develop **co-adaptation**, functioning only when specific subsets of neighboring neurons co-activate in lockstep.

> [!abstract] Definition: Dropout
> **Dropout** is a stochastic regularisation technique that randomly deactivates hidden neurons during each training pass using a Bernoulli mask, forcing every remaining active neuron to become an independent, robust feature detector and eliminating neuron co-adaptation.

- **During Training:** Each hidden unit is independently zeroed with probability $p$ (classically $p = 0.5$) via a Bernoulli mask on every forward pass, forcing redundant distributed representations.
- **During Testing (Inference):** All neurons remain active and weights/activations are scaled to match training-time expectations (in PyTorch, `nn.Dropout` uses *inverted dropout*, dividing active training activations by $1 - p$ so inference requires no scaling). Effectively, dropout approximates an exponential ensemble of subnetworks.

> [!note] Choosing the Dropout Rate in Practice
> Although $p = 0.5$ is standard in dense heads, practitioners often start with lower rates ($10\%$–$15\%$) and tune based on observed overfitting severity.

### Batch Normalisation: Stabilising Internal Dynamics

Updating earlier-layer weights continuously shifts the distribution of activations entering deeper layers—known as **internal covariate shift**—destabilizing gradients. **Batch Normalisation (BatchNorm)** standardizes layer inputs per mini-batch to zero mean and unit variance, then applies **learnable** affine parameters $\gamma$ (scale) and $\beta$ (shift) so representational capacity (e.g., optimal pre-ReLU thresholds) is preserved.

> [!abstract] Definition: Batch Normalisation Pipeline
> **Batch Normalisation** stabilizes internal layer distributions through a four-step pipeline applied to each mini-batch:
> 1. **Receive mini-batch inputs** $\{x_1, \dots, x_m\}$ arriving at the layer.
> 2. **Compute mini-batch statistics** (mean $\mu_B$ and variance $\sigma_B^2$ across the current mini-batch).
> 3. **Normalize** the inputs to zero mean and unit variance (bringing all features onto a consistent scale).
> 4. **Scale and shift** the normalized values using the learnable parameters $\gamma$ (scale) and $\beta$ (shift) to produce the stabilized output.

Algebraically:

$$
\begin{aligned}
\mu_B &= \frac{1}{m}\sum_{i=1}^{m} x_i, & \sigma_B^2 &= \frac{1}{m}\sum_{i=1}^{m} (x_i - \mu_B)^2 \\
\hat{x}_i &= \frac{x_i - \mu_B}{\sqrt{\sigma_B^2 + \epsilon}}, & y_i &= \gamma \hat{x}_i + \beta
\end{aligned}
$$

Here $m$ is the number of aggregated elements (for PyTorch `BatchNorm2d`, aggregated per channel across both batch $B$ and spatial dimensions $H \times W$), $\epsilon \approx 10^{-5}$ prevents division by zero, and $\gamma, \beta$ are learned via backpropagation. During training, BatchNorm maintains non-learnable exponential moving averages (**running statistics**) of $\mu_B$ and $\sigma_B^2$, which replace batch statistics deterministically at test time. BatchNorm enables significantly **higher learning rates** and provides **mild built-in regularisation** via mini-batch statistic noise.

### Data Augmentation: Expanding Datasets While Preserving Label Integrity

**Data augmentation** applies stochastic, label-preserving transformations on the fly during training to increase effective dataset diversity:

1. **Geometric Transformations:** Random cropping, rotation, scaling, and horizontal/vertical flipping instill **spatial invariance** to viewpoint and framing.
2. **Pixel-Level (Photometric) Transformations:** Brightness, contrast, and color jittering instill **photometric robustness** to lighting and sensor shifts.
3. **Domain-Tailored Label Integrity:** Transformations must never alter the true ground-truth class.

> [!warning] Preserve Label Integrity When Designing Augmentations
> Validate augmentations against domain semantics: horizontal flipping preserves a road scene for autonomous driving, whereas flipping handwritten digits can turn **$6$** into **$9$**, corrupting labels.

### Putting It Together: Regularisation and Practical CNN Implementation

On benchmarks such as **CIFAR-10**, an end-to-end vision workflow combines stacked $\text{Conv} \to \text{BatchNorm} \to \text{ReLU} \to \text{Pool}$ blocks, label-preserving augmentations, dropout in dense heads, and confusion-matrix/$F_1$ evaluation—prototyping first on representative balanced subsets before full-dataset scaling. Section 2.4 executes this pipeline in PyTorch.

---

# 2.4 Experiential Learning: From-Scratch CNN vs. Transfer Learning on CIFAR-10

This lab (`Module_2_EL_.ipynb`) benchmarks a from-scratch **VGG-style CNN** (stacked $3 \times 3$ convolutions and $2 \times 2$ max pooling) against an ImageNet-pretrained **ResNet-18** adapted via **feature-extraction transfer learning** on a low-data subset of **CIFAR-10**.

## Problem Framing and Experimental Design

### Why Compare From-Scratch Training Against Transfer Learning in a Low-Data Regime

**CIFAR-10** contains $60{,}000$ $32 \times 32$ RGB images across $10$ classes (`airplane`, `automobile`, `bird`, `cat`, `deer`, `dog`, `frog`, `horse`, `ship`, `truck`). Using a **class-balanced subset** of $4{,}000$ images ($3{,}000$ train, $1{,}000$ test) reduces CPU runtime and simulates a **low-data regime** where ImageNet-pretrained representations ($1.2\text{M}$ images, $1{,}000$ classes) should substantially outperform from-scratch training.

Lab objectives:
1. Construct a **class-balanced subset** ($3{,}000$ train, $1{,}000$ test) of CIFAR-10.
2. Implement and train a **VGG-style CNN from scratch** ($\text{Conv} \to \text{BN} \to \text{ReLU} \to \text{MaxPool}$ + dense head).
3. Evaluate test accuracy and training loss trajectory.
4. Apply **feature-extraction transfer learning** with **pretrained ResNet-18** (frozen backbone, replaced linear head).
5. Compare both models under identical optimization settings and analyze the results.

### Experimental Setup and Reproducibility

Seeding Python's `random`, NumPy's `np.random`, and PyTorch's `torch.manual_seed` independently to `SEED = 42` ensures reproducible splits, weight initializations, and batch shuffling. Execution dynamically selects `cuda` or `cpu`; the notebook executed on `PyTorch: 2.11.0+cpu | device: cpu`.

```python
import time, random
import numpy as np
import torch
import torch.nn as nn
import torch.nn.functional as F

SEED = 42
random.seed(SEED)
np.random.seed(SEED)
torch.manual_seed(SEED)

device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
print("PyTorch:", torch.__version__, "| device:", device)

CLASSES = ["airplane", "automobile", "bird", "cat", "deer",
           "dog", "frog", "horse", "ship", "truck"]
```

## Data Loading and Model-Specific Preprocessing Pipelines

### Streaming and Memory-Efficient Dataset Construction

The notebook streams `max_rows = 4000` rows of `train.csv` from Amazon S3 via `boto3` and `pandas.read_csv(..., nrows=max_rows, dtype=np.uint8)`. Storing pixels as `uint8` ($1\text{ byte}$ vs. $8\text{-byte}$ `float64`) cuts RAM footprint $8\times$, followed by deleting temporary DataFrames and calling `gc.collect()`.

Two data-pipeline safeguards are applied:
- **Single Global Label Encoding:** Fitting `LabelEncoder` (`global_encoder`) across all $4{,}000$ labels *before* splitting maps targets to contiguous integers $0, \dots, C - 1$ consistently across splits.
- **Stratified Train/Test Splitting:** `train_test_split(..., test_size=1000, random_state=42, stratify=encoded_labels_all)` preserves class balance across the $3{,}000$ train and $1{,}000$ test samples so accuracy remains valid.

A custom `CSVDataset(Dataset)` stores raw `uint8` rows and lazily reshapes each sample to $(32, 32, 3)$ inside `__getitem__` before applying transforms, with `self.labels` cast to `torch.long` ($64$-bit integers required by `nn.CrossEntropyLoss`):

```python
import io, gc, boto3
import pandas as pd
import numpy as np
from urllib.parse import urlparse
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from torch.utils.data import Dataset, DataLoader
import torchvision.transforms as T

class CSVDataset(Dataset):
    """Memory-efficient Dataset reading already-encoded label integers."""
    def __init__(self, encoded_labels, pixels_np, transform=None, img_shape=(32, 32, 3)):
        self.transform = transform
        self.img_shape = img_shape
        self.labels = torch.tensor(encoded_labels, dtype=torch.long)
        self.pixels = pixels_np

    def __len__(self):
        return len(self.labels)

    def __getitem__(self, idx):
        img = self.pixels[idx].reshape(self.img_shape)
        label = self.labels[idx]
        if self.transform:
            img = self.transform(img)
        return img, label
```

### Parallel Preprocessing Pipelines: Native CIFAR-10 vs. Pretrained ResNet-18

Because pretrained backbones require the exact input resolution and channel statistics used during pretraining, two separate `torchvision.transforms.Compose` pipelines wrap the identical splits:

```python
IMAGENET_MEAN = [0.485, 0.456, 0.406]
IMAGENET_STD  = [0.229, 0.224, 0.225]

tf_small = T.Compose([
    T.ToPILImage(),
    T.ToTensor(),
    T.Normalize((0.4914, 0.4822, 0.4465), (0.2470, 0.2435, 0.2616)),
])

tf_resnet = T.Compose([
    T.ToPILImage(),
    T.Resize((224, 224)),
    T.ToTensor(),
    T.Normalize(IMAGENET_MEAN, IMAGENET_STD),
])
```

| Pipeline Component | `tf_small` (`SimpleCNN`) | `tf_resnet` (`ResNet-18`) | Purpose |
| :--- | :--- | :--- | :--- |
| **PIL Conversion** | `T.ToPILImage()` | `T.ToPILImage()` | Converts the $(32, 32, 3)$ `uint8` NumPy array into a PIL image object compatible with vision transforms. |
| **Spatial Resizing** | None (remains $32 \times 32$) | `T.Resize((224, 224))` | Upscales CIFAR-10 images to match ImageNet's standard $224 \times 224$ input geometry required by ResNet-18. |
| **Tensor Conversion** | `T.ToTensor()` | `T.ToTensor()` | Scales pixel intensities from $[0, 255]$ to $[0.0, 1.0]$ (`float32`) and transposes channel layout from $(H, W, C)$ to PyTorch's channels-first $(C, H, W)$. |
| **Channel Normalization** | Mean $(0.4914, 0.4822, 0.4465)$, Std $(0.2470, 0.2435, 0.2616)$ | Mean $(0.485, 0.456, 0.406)$, Std $(0.229, 0.224, 0.225)$ | Standardizes each RGB channel to zero mean and unit variance using dataset-specific statistics (CIFAR-10 vs. ImageNet). |

> [!note] Why Channel Normalization Matters Before Layer 1
> Applying $x' = \frac{x - \mu_c}{\sigma_c}$ per RGB channel $c$ centers inputs at zero with unit variance. This conditions early gradients in `SimpleCNN` and ensures `ResNet-18`'s frozen early filters receive the exact activation scale calibrated during ImageNet pretraining.

## Reusable PyTorch Training and Evaluation Engine

### Fair-Comparison Training Loop and Selective Optimization

Both models share a unified training function using `CrossEntropyLoss`, `Adam` ($\text{lr} = 10^{-3}$), and $5$ epochs:

```python
def train_model(model, train_loader, epochs=5, lr=1e-3, params=None):
    model.to(device)
    criterion = nn.CrossEntropyLoss()
    optimizer = torch.optim.Adam(
        params if params is not None else model.parameters(), lr=lr
    )
    history = []
    for epoch in range(1, epochs + 1):
        model.train()
        running, n = 0.0, 0
        for images, labels in train_loader:
            images, labels = images.to(device), labels.to(device)
            optimizer.zero_grad()
            loss = criterion(model(images), labels)
            loss.backward()
            optimizer.step()
            running += loss.item() * images.size(0)
            n += images.size(0)
        avg = running / n
        history.append(avg)
        print(f"  epoch {epoch}/{epochs} | train loss {avg:.4f}")
    return history
```

Four key implementation details:
1. **`nn.CrossEntropyLoss()` Expects Raw Logits:** Fuses `LogSoftmax` and `NLLLoss` numerically stably without an explicit `nn.Softmax()` output layer.
2. **Optional `params` Argument:** Passing only unfrozen parameters for ResNet-18 prevents Adam from allocating state buffers for frozen weights.
3. **`model.train()` Activation:** Enables Dropout Bernoulli masking and live mini-batch statistics in BatchNorm.
4. **Sample-Weighted Epoch Loss:** Weighting `loss.item()` by `images.size(0)` prevents smaller trailing batches (e.g., $56$ samples when $3{,}000$ is divided by $64$) from skewing the epoch mean.

### Inference Mode and Accuracy Evaluation

```python
@torch.no_grad()
def evaluate(model, test_loader):
    model.eval()
    correct, total = 0, 0
    for images, labels in test_loader:
        images, labels = images.to(device), labels.to(device)
        preds = model(images).argmax(1)
        correct += (preds == labels).sum().item()
        total += labels.size(0)
    return 100.0 * correct / total
```

- **`@torch.no_grad()`** disables autograd graph construction to cut memory and speed up inference.
- **`model.eval()`** disables Dropout and switches BatchNorm to frozen running statistics.
- **`.argmax(1)` on Raw Logits:** Because Softmax is strictly monotonic, `argmax` over raw logits is identical to `argmax` over probabilities.

## Model 1: Compact VGG-Style CNN from Scratch

### Architectural Blueprint and Layer-by-Layer Dimensions

`SimpleCNN` stacks three VGG-style blocks, each containing two `Conv2d(cin, cout, 3, padding=1)` layers paired with `BatchNorm2d(cout)` and `ReLU(inplace=True)`, followed by `MaxPool2d(2)` ($f = 2, s = 2$).

- Each `Conv2d` uses **same padding** ($p = 1$ for $f = 3, s = 1$):
  $$
  n_{\text{out}} = \left\lfloor \frac{n + 2(1) - 3}{1} \right\rfloor + 1 = n
  $$
  preserving spatial resolution while widening channels ($3 \to 32 \to 64 \to 128$).
- Each `MaxPool2d(2)` halves spatial dimensions: $32 \times 32 \to 16 \times 16 \to 8 \times 8 \to 4 \times 4$.
- `nn.Flatten()` (`start_dim=1`) unrolls $(128, 4, 4)$ into $2{,}048$ features for a funnel dense head ($2{,}048 \to 256 \to C$) with `Dropout(0.5)`.

Parameter counts follow:
- `Conv2d(cin, cout, f)`: $(f^2 \cdot C_{\text{in}} + 1) \cdot C_{\text{out}}$ parameters.
- `BatchNorm2d(cout)`: $2 \cdot C_{\text{out}}$ parameters ($\gamma$ and $\beta$).
- `Linear(d_in, d_out)`: $(d_{\text{in}} + 1) \cdot d_{\text{out}}$ parameters.

For **Block 1**: $(3^2 \cdot 3 + 1)\cdot 32 + 2\cdot 32 + (3^2 \cdot 32 + 1)\cdot 32 + 2\cdot 32 = 896 + 64 + 9{,}248 + 64 = 10{,}272$. Auditing all stages:

| Stage | Layer Specification | Output Shape $(C \times H \times W)$ | Parameter Count |
| :--- | :--- | :--- | :--- |
| **Input** | Normalized CIFAR-10 RGB Image | $3 \times 32 \times 32$ | $0$ |
| **Block 1** | `Conv(3→32, 3×3, p=1)` + `BN` + `ReLU` $\to$ `Conv(32→32, 3×3, p=1)` + `BN` + `ReLU` $\to$ `MaxPool2d(2)` | $32 \times 16 \times 16$ | $10{,}272$ |
| **Block 2** | `Conv(32→64, 3×3, p=1)` + `BN` + `ReLU` $\to$ `Conv(64→64, 3×3, p=1)` + `BN` + `ReLU` $\to$ `MaxPool2d(2)` | $64 \times 8 \times 8$ | $55{,}680$ |
| **Block 3** | `Conv(64→128, 3×3, p=1)` + `BN` + `ReLU` $\to$ `Conv(128→128, 3×3, p=1)` + `BN` + `ReLU` $\to$ `MaxPool2d(2)` | $128 \times 4 \times 4$ | $221{,}952$ |
| **Flatten** | `nn.Flatten()` | $2{,}048$ | $0$ |
| **Hidden FC** | `Linear(2048 → 256)` + `ReLU` + `Dropout(0.5)` | $256$ | $524{,}544$ |
| **Output FC** | `Linear(256 → C)` | $C$ ($10$ intended / $256$ executed) | $2{,}570$ ($C = 10$) / $65{,}792$ ($C = 256$) |
| **Total** | **All Parameters (100% Trainable)** | — | **$815{,}018$ ($C = 10$) / $878{,}240$ ($C = 256$)** |

The single dense layer `Linear(2048 → 256)` accounts for $524{,}544$ parameters—over $64\%$ of the entire $10$-class model.

### Implementation and Regularisation Mechanics

```python
class SimpleCNN(nn.Module):
    def __init__(self, num_classes=10):
        super().__init__()
        def block(cin, cout):
            return nn.Sequential(
                nn.Conv2d(cin, cout, 3, padding=1), nn.BatchNorm2d(cout), nn.ReLU(inplace=True),
                nn.Conv2d(cout, cout, 3, padding=1), nn.BatchNorm2d(cout), nn.ReLU(inplace=True),
                nn.MaxPool2d(2),
            )
        self.features = nn.Sequential(
            block(3, 32),    # 32x32 -> 16x16
            block(32, 64),   # 16x16 -> 8x8
            block(64, 128),  # 8x8   -> 4x4
        )
        self.classifier = nn.Sequential(
            nn.Flatten(),
            nn.Linear(128 * 4 * 4, 256), nn.ReLU(inplace=True), nn.Dropout(0.5),
            nn.Linear(256, num_classes),
        )

    def forward(self, x):
        return self.classifier(self.features(x))
```

`SimpleCNN` trains with `batch_size=64, shuffle=True` and evaluates with `batch_size=128, shuffle=False` (`num_workers=0`).

## Model 2: Feature-Extraction Transfer Learning with ResNet-18

### Freezing the Pretrained Backbone and Replacing the Classification Head

With a **small target dataset** ($3{,}000$ images) and **high visual similarity** to ImageNet, the Section 2.2 selection matrix specifies **Feature Extraction**: freeze the pretrained backbone and optimize only a new linear head. In `torchvision.models`, **ResNet-18** terminates in Global Average Pooling ($512$-D output) followed by `resnet.fc` (`Linear(512 → 1000)`):

```python
from torchvision import models

# 1. Load ResNet-18 pretrained on ImageNet-1K
resnet = models.resnet18(weights=models.ResNet18_Weights.IMAGENET1K_V1)

# 2. Freeze every backbone parameter
for p in resnet.parameters():
    p.requires_grad = False

# 3. Replace the 1000-class ImageNet head with a new target head (requires_grad=True by default)
in_features = resnet.fc.in_features  # 512
resnet.fc = nn.Linear(in_features, NUM_CLASSES)

# 4. Collect only the trainable head parameters for Adam
trainable = [p for p in resnet.parameters() if p.requires_grad]
```

Setting `p.requires_grad = False` locks all $\approx 11.18\text{M}$ backbone parameters; replacing `resnet.fc` leaves only the newly constructed linear head trainable (`requires_grad=True` by default).

### Parameter Efficiency and Input Resolution Trade-Offs

| Configuration Setting | Model 1 (`SimpleCNN`) | Model 2 (`ResNet-18` Feature Extraction) |
| :--- | :--- | :--- |
| **Input Resolution** | $32 \times 32 \times 3$ | $224 \times 224 \times 3$ ($49\times$ more pixels per image) |
| **Training / Test Batch Size** | $64$ / $128$ | $64$ / $64$ (halved test batch to control memory footprint) |
| **Loss Function & Optimizer** | `CrossEntropyLoss` + `Adam` ($\text{lr} = 10^{-3}$) | `CrossEntropyLoss` + `Adam` ($\text{lr} = 10^{-3}$, head params only) |
| **Epochs** | $5$ | $5$ |
| **Trainable Parameters ($C = 10$ intended)** | $815{,}018$ | $5{,}130$ ($512 \times 10 + 10$ — **$159\times$ fewer!**) |
| **Trainable Parameters ($C = 256$ executed)** | $878{,}240$ | $131{,}328$ ($512 \times 256 + 256$ — **$6.7\times$ fewer!**) |

Upscaling inputs from $32 \times 32$ to $224 \times 224$ increases pixel count by $7^2 = 49\times$. Although ResNet-18 backpropagates gradients only through the linear head, every batch still executes an $18$-layer forward pass at $224 \times 224$—yielding $1{,}155\text{ s}$ CPU runtime vs. $63\text{ s}$ for `SimpleCNN` (a bottleneck mitigated on GPU or by caching frozen backbone features offline).

## Experimental Results, Diagnostic Analysis, and Key Takeaways

### Executed Notebook Outputs and Loss/Accuracy Visualizations

Observed execution outputs from `Module_2_EL_.ipynb` on CPU:

| Metric / Epoch | Model 1: `SimpleCNN` (From Scratch) | Model 2: `ResNet-18` (Transfer Learning) |
| :--- | :--- | :--- |
| **Detected Output Classes (`NUM_CLASSES`)** | $256$ | $256$ |
| **Trainable Parameters** | $878{,}240$ | $131{,}328$ |
| **Epoch 1 Train Loss** | $5.5191$ | $5.8286$ |
| **Epoch 2 Train Loss** | $5.3487$ | $5.1143$ |
| **Epoch 3 Train Loss** | $5.2543$ | $4.6930$ |
| **Epoch 4 Train Loss** | $5.1454$ | $4.3213$ |
| **Epoch 5 Train Loss** | $5.0665$ | $3.9792$ |
| **Test Subset Accuracy ($N = 1{,}000$)** | **$5.80\%$** | **$5.00\%$** |
| **Total Wall-Clock Time (CPU)** | $63\text{ s}$ | $1{,}155\text{ s}$ ($\approx 19.3\text{ min}$) |

Section 3.6 plots the training loss curves and test accuracy bars:

```python
import matplotlib.pyplot as plt

plt.figure(figsize=(7, 4))
plt.plot(range(1, len(hist_cnn) + 1), hist_cnn, marker="o", label="CNN from scratch")
plt.plot(range(1, len(hist_tl) + 1),  hist_tl,  marker="s", label="Transfer learning")
plt.xlabel("Epoch"); plt.ylabel("Train loss"); plt.title("Training loss")
plt.legend(); plt.grid(True, alpha=0.3); plt.show()

plt.figure(figsize=(5, 4))
plt.bar(["CNN\nfrom scratch", "Transfer\nlearning"], [acc_cnn, acc_tl],
        color=["#4C72B0", "#55A868"])
plt.ylabel("Test accuracy (%)"); plt.title("Accuracy on CIFAR-10 subset"); plt.ylim(0, 100)
plt.show()
```

> [!figure] Figure Placeholder: Training Loss Curve (`SimpleCNN` vs. `ResNet-18`)
> Line plot (`700 × 400`) plotting epoch-by-epoch training cross-entropy loss over Epochs $1$–$5$: `CNN from scratch` (circle markers) declines gradually from $5.5191$ to $5.0665$, while `Transfer learning` (square markers) drops much more steeply from $5.8286$ down to $3.9792$, showing faster optimization of the linear head over pretrained representations.

> [!figure] Figure Placeholder: Test Accuracy Comparison Bar Chart
> Side-by-side bar chart (`500 × 400`, y-axis $0\%$–$100\%$) displaying test-set accuracy for `CNN from scratch` ($5.80\%$, blue `#4C72B0`) and `Transfer learning` ($5.00\%$, green `#55A868`)—immediately signaling visually that something went severely wrong in the executed data pipeline despite steadily falling training losses!

### Diagnosing the Label-Column Misalignment in the S3 Run

Cell 4 stdout isolates the root cause immediately:
`Detected 256 unique classes: [0, 1, 2, ..., 255]`

> [!warning] Real-World Data Engineering Pitfall: Silent Label-Column Misalignment
> In `load_s3_csv_subset`, assuming the label sat in column `0` (`labels = df.iloc[:, 0].values`, `pixels = df.iloc[:, 1:].values`) while casting the CSV to `dtype=np.uint8` extracted an $8$-bit pixel intensity column spanning $0$–$255$ instead of $10$ CIFAR-10 classes.
>
> Three quantitative fingerprints confirm this bug:
> 1. **Initial Loss Scale:** At random initialization across $C$ classes ($p_y \approx \frac{1}{C}$), expected cross-entropy loss is $-\ln\!\left(\frac{1}{C}\right) = \ln(C)$. For $C = 10$, $\ln(10) \approx 2.30$; for $C = 256$, $\ln(256) \approx 5.55$—matching Epoch 1's $5.5191$ and $5.8286$.
> 2. **Inflated Head Parameter Counts:** `NUM_CLASSES = len(global_encoder.classes_)` wired $256$ output logits, inflating `ResNet-18`'s head from $5{,}130$ to $512 \times 256 + 256 = 131{,}328$ and `SimpleCNN` from $815{,}018$ to $878{,}240$.
> 3. **Overfitting to Pixel Noise:** ResNet-18's rapid training loss drop ($5.83 \to 3.98$) alongside $5.00\%$ test accuracy reflects the $131\text{k}$-parameter linear head memorizing spurious correlations across $\approx 12$ training samples per pseudo-class.
>
> **Pre-training sanity checks:** Always verify `df.head()`, confirm `NUM_CLASSES == 10`, inspect label distributions, and check that Epoch 1 loss matches $\ln(C)$.

### Expected CIFAR-10 Benchmark Comparison and Core Engineering Takeaways

With properly aligned $10$-class labels (`NUM_CLASSES = 10`, Section 4 of the notebook), the expected benchmark confirms Section 2.2:

| Approach (Clean $10$-Class CIFAR-10 Subset) | Trainable Parameters | Typical Test Accuracy Range | Behavioral Profile |
| :--- | :--- | :--- | :--- |
| **From-Scratch `SimpleCNN`** | $815{,}018$ | $\approx 50\%$–$65\%$ | Must learn all low-level and high-level filters from only a few thousand images; data-hungry and prone to under-representing rich visual variation. |
| **Frozen-Backbone `ResNet-18` (Transfer Learning)** | $5{,}130$ | $\approx 80\%$ or higher | Reuses universal ImageNet visual features and optimizes only a compact $512 \to 10$ linear head; converges rapidly with minimal overfitting. |

> [!summary] Four Core Takeaways from the Week 2 Experiential Learning Lab
> 1. **Transfer learning wins decisively in the low-data regime:** ImageNet-pretrained features transfer readily to natural-image tasks like CIFAR-10, letting a tiny linear classifier outperform a full custom CNN trained from zero.
> 2. **Fewer trainable parameters curb overfitting and speed convergence:** Freezing the convolutional backbone slashes trainable parameters by over two orders of magnitude ($5{,}130$ vs. $815{,}018$ for $10$ classes), focusing gradient updates strictly on class separation.
> 3. **Preprocessing must match the pretrained model:** Pretrained backbones like ResNet-18 require matching spatial resolution ($224 \times 224$) and ImageNet channel normalization (`IMAGENET_MEAN`, `IMAGENET_STD`); mismatched pipelines severely degrade accuracy.
> 4. **Always validate data schema and loss baselines early:** Checking `NUM_CLASSES`, inspecting raw column layout, and verifying that Epoch 1 cross-entropy loss approximates $\ln(C)$ catches silent pipeline bugs before wasting compute (such as $19+$ minutes of CPU training).

Having established whole-image classification with convolutional blocks and transfer learning, **Week 3** investigates how landmark backbones (**AlexNet**, **VGG**, and **ResNet**) scale depth without gradient collapse, and how replacing classification heads enables **object detection (YOLO)** and **semantic segmentation (U-Net)**.

---

# Skeleton Index

## 2.1 CNN Architecture and Feature Extraction

### Why Standard Fully Connected Networks Fail on Images

- Explain how a computer represents grayscale versus RGB color images using pixels, channels, and tensors.

**Destruction of Spatial Topology and Proximity**
- Explain why traditional fully connected networks must flatten raw input images and how this operation affects spatial topology, pixel proximity, and visual context.
- **Worked Example:** Consider feeding a modest $256 \times 256$ pixel image into a traditional fully connected neural network. Determine the length of the flattened spatial pixel vector and explain the immediate structural and parametric consequences of this representation.

**Parameter Explosion, Overfitting, and Computational Bottlenecks**
- Explain the three interconnected failures—parameter explosion, overfitting, and computational bottlenecks—that arise when connecting flattened image inputs (both grayscale and color) to fully connected hidden layers.

**The Location Problem (Lack of Translation Invariance)**
- Define geometric translation and explain why standard fully connected networks suffer from the location problem when an object shifts position inside an image frame.

### Core Principles of Convolutional Neural Networks

**Local Receptive Fields and Weight Sharing**
- Explain local connectivity and how convolutional filters scan local receptive fields.
- Distinguish the meaning of the overloaded term *kernel* across CNNs, GPU computing, and classical machine learning.
- Define weight sharing and explain how it resolves parameter explosion while enabling location-independent pattern detection.

**Spatial Hierarchy of Vision**
- Describe the spatial hierarchy of vision in CNNs, contrasting the types of features extracted by early, middle, and deep layers, and explain the workload-division benefit across depth.

**Translation Invariance**
- Distinguish translation equivariance from translation invariance, identify which property a standalone convolutional layer satisfies, and explain how weight sharing and pooling collaborate to achieve positional robustness.

### Convolutional Layers: Filters, Feature Maps, Stride, and Padding

**Filters (Kernels) and Depth Coverage**
- Define a convolutional filter (kernel), describe the mathematical operation it performs at each spatial location, and distinguish deep learning "convolution" from true mathematical convolution (explaining why flipping does not change representational power when weights are learned).
- State the rule regarding filter depth across multi-channel input volumes, and contrast the meaning of the overloaded term *channel* at raw image inputs versus inside hidden CNN layers.
- **Worked Example:** Suppose a convolutional layer applies a $5 \times 5$ spatial filter to a standard RGB color image (depth $3$). How many learnable weights make up a single filter block, and why is it not simply $25$?

**Activation Maps (Feature Maps) and Volume Stacking**
- Define an activation map (feature map), distinguish a filter (kernel) from an activation map, and interpret high versus low activation values.
- Illustrate with the handwritten digit $9$ how distinct learned filters respond to different visual cues within the same input image, explain how a filter bank stacks into a 3D output volume, and contrast channels-last versus PyTorch's channels-first batched tensor layout.

**Stride and the Output Spatial Dimension Formula**
- Define stride as a hyperparameter and analyze the trade-off between a smaller stride and a larger stride in terms of spatial detail and computational cost.
- State the convolutional output spatial dimension formula for both unpadded and symmetrically padded inputs, explain the role of every variable and operator in the expression, and explain how to handle non-square inputs.

**Padding: Valid vs. Same Padding**
- Explain the boundary problem that arises when sliding filters across an unpadded image, and contrast spatial CNN padding against sequence padding in text models.
- Define padding, compare valid padding versus same padding in terms of mechanism, output spatial dimensions, and appropriate use cases, and derive the symmetric padding width required for same padding at unit stride.

**The Core Convolutional Layer Pipeline**
- Trace the complete four-step operational sequence inside a single convolutional layer from input volume to output volume, including the role of the non-linear activation function.
- **Worked Example:** A $32 \times 32 \times 3$ RGB color image is passed through a convolutional layer containing $6$ learnable filters, each of size $5 \times 5 \times 3$, using valid padding ($p = 0$) and a stride of $s = 1$. Compute the spatial dimensions of each individual activation map and the dimensions of the final stacked output volume.

### Pooling Layers and Hierarchical Feature Extraction

**Why Pooling Exists After Convolution**
- Explain the spatial limitation left behind by convolutional layers alone, specify whether pooling layers contain learnable weights and how they affect channel depth, define receptive field, and state the four major advantages provided by pooling layers.

**Max Pooling**
- Define max pooling, explain its effect on noise and peak signals, and name classic CNN architectures that use it by default.
- **Worked Example:** A single depth slice of a $4 \times 4$ feature map is downsampled using a $2 \times 2$ max pooling window with a stride of $s = 2$, dividing the grid into four non-overlapping $2 \times 2$ quadrants. The top-left quadrant contains $\{1, 1, 5, 6\}$, the top-right quadrant contains $\{2, 4, 7, 8\}$, the bottom-left quadrant has a maximum value of $3$, and the bottom-right quadrant has a maximum value of $4$. Determine the resulting downsampled feature map.

**Average Pooling and Global Average Pooling**
- Define average pooling and explain what visual properties it preserves compared to max pooling.
- Define Global Average Pooling (GAP), describe where it is placed in modern CNN architectures and how it transforms a 3D feature volume, and identify vision tasks where average pooling is particularly effective.
- **Worked Example:** Apply $2 \times 2$ average pooling with stride $s = 2$ to a $4 \times 4$ single-channel feature map whose four non-overlapping $2 \times 2$ quadrants contain the values: Top-left $\{2, 2, 9, 4\}$, Top-right $\{7, 3, 6, 1\}$, Bottom-left $\{8, 5, 3, 1\}$, and Bottom-right $\{2, 4, 2, 6\}$. Compute the exact $2 \times 2$ downsampled output matrix.

**Max Pooling vs. Average Pooling and Empirical Tuning**
- Compare max pooling and average pooling across core operation, preserved visual evidence, noise handling, and typical architectural placement.
- Explain how hyperparameters such as stride, padding mode, and pooling type are chosen in practice for a given image dataset.

**Downsampling, Receptive Field Growth, and the Full Extraction Pipeline**
- Explain how repeated convolution-activation-pooling blocks perform downsampling and drive receptive field growth from early layers to deep layers.

## 2.2 CNN Classification and Transfer Learning

### Flattening and the Classification Head

- Distinguish the architectural roles of a CNN backbone (convolutional base / featurizer) and a task-specific head.

**Bridging 3D Spatial Maps to 1D Decision Vectors**
- Explain why a 3D feature map tensor cannot map directly to class labels, define the flattening layer, and compare its role with Global Average Pooling.
- State the information-preservation property of flattening, and contrast flattening after convolutional feature extraction against flattening raw input pixels.
- **Worked Example:** Suppose the final convolutional/pooling block of a production CNN outputs a 3D feature map tensor with height $H = 7$, width $W = 7$, and depth $D = 512$ channels. Determine the exact dimension of the 1D vector produced by the flattening layer.

**Fully Connected (Dense) Layers as the Global Reasoning Stage**
- Explain the role of fully connected layers as the global reasoning classification head and describe how all-to-all connectivity integrates disparate visual clues across an image.

**Mathematical Operations, Funnel Architecture, and Softmax**
- Write the governing mathematical equation of a fully connected layer, explain the role of every symbol, and state the activation function used in hidden layers and its purpose.
- Explain the funnel-shaped neuron count design strategy in a classification head.
- Define logits and explain how the final Softmax layer converts them into classification verdicts.

### Transfer Learning and Fine-Tuning

**Why Training Deep Vision Models from Scratch Is Prohibitively Expensive**
- List the major data, compute, and redundancy bottlenecks of training deep vision networks from scratch.

**Core Mechanics of Transfer Learning (Source to Target Domain)**
- Define transfer learning in terms of source domain (such as ImageNet) and target domain.
- Explain how a pre-trained CNN is split into functional blocks during transfer learning, what freezing weights means mechanically, and how the classification head is adapted.

**Feature Extraction vs. Fine-Tuning**
- Compare feature extraction (freezing) and fine-tuning (selective or full unfreezing) in terms of frozen versus unfrozen layers, computational cost, overfitting risk, and adaptation precision.
- Explain the critical learning-rate requirement during fine-tuning and why violating it harms pre-trained visual representations.

**Strategy Selection Matrix (Dataset Size vs. Task Similarity)**
- Determine the recommended transfer learning strategy for each of the four combinations of target dataset size (small vs. large) and task similarity to the pre-trained dataset (high vs. low).

**Practical Industry Considerations and Beyond Vision**
- Explain what practitioners should validate before adopting a pre-trained model and identify non-vision domains where transfer learning is also widely applied.

## 2.3 CNN Evaluation Metrics and Regularisation

### Evaluation Metrics for Classification

**The Confusion Matrix**
- Construct a binary confusion matrix and define ground-truth labels alongside all four quadrants—True Positive, True Negative, False Positive, and False Negative—including which quadrants correspond to Type I and Type II errors.
- Explain how confusion matrices extend to diagnose errors in multiclass image classification.

**Accuracy and the Imbalanced Dataset Trap**
- Define accuracy, state its formula, and state the exact data condition required for accuracy to be reliable.
- Explain why accuracy becomes misleading under class imbalance in both binary and multiclass image datasets.
- **Worked Example:** Suppose you are evaluating a binary classifier on a transaction dataset where genuine fraud is rare, occurring in only $1\%$ of all transactions (with the remaining $99\%$ being legitimate). A lazy, broken model ignores all input features and predicts "no fraud" (Negative) for every single transaction. Evaluate this model's accuracy and explain why it is misleading.

**Precision: Preventing Costly False Alarms**
- Define precision, state its formula, and identify real-world scenarios where precision is the critical priority.

**Recall: Maximizing Detection Completeness**
- Define recall, state its formula, and identify high-stakes domains where recall is mandatory.

**The $F_1$ Score: Balancing Precision and Recall**
- Explain the mathematical trade-off between precision and recall in terms of adjusting the classification decision threshold.
- Define the $F_1$ score, state its formula, and explain why its specific form of averaging prevents a strong score in one metric from masking failure in the other.
- **Worked Example:** Suppose a classifier achieves a perfect $\text{Precision} = 100\%$ ($1.0$) but a completely broken $\text{Recall} = 0\%$ ($0.0$). Compare the standard arithmetic average of precision and recall against the $F_1$ score, and explain what this contrast reveals.

**Metric Selection in Practice and ROC Curves**
- Compare accuracy, precision, recall, and the $F_1$ score in terms of focus, penalized error type, and target domains.
- Define sensitivity and specificity, explain what an ROC curve combines across classification thresholds, and compare ROC analysis in practical utility against precision, recall, and $F_1$ for imbalanced medical image classification.

### Regularisation Techniques for Deep CNNs

**The Overfitting Trap and the Goal of Regularisation**
- Explain why high-capacity deep networks fall into the overfitting trap, state the diagnostic signature of overfitting, and articulate the true objective of regularisation.

**Dropout: Breaking Neuron Co-Adaptation**
- Define neuron co-adaptation and explain how dropout breaks it during training via stochastic deactivation using a Bernoulli mask.
- Explain how dropout behaves during inference (test time), including expectation matching (weight scaling / inverted dropout) and the ensemble interpretation.
- Discuss practical considerations for selecting the dropout rate.

**Batch Normalisation: Stabilising Internal Dynamics**
- Define internal covariate shift and explain why it hinders training in deep networks.
- State the four-step Batch Normalisation pipeline and write the governing equations, translating every symbol—including the numerical stability term, learnable scale and shift parameters, and non-learnable running statistics—and explaining why both the learnable parameters and running statistics are necessary.
- Analyze the effects of Batch Normalisation on learning rates, convergence speed, and regularisation.

**Data Augmentation: Expanding Datasets While Preserving Label Integrity**
- Define data augmentation and distinguish between geometric transformations and pixel-level (photometric) transformations in terms of what invariances each builds.
- State the label-integrity rule for domain-tailored data augmentation and illustrate when a specific transformation is valid versus label-corrupting.

**Putting It Together: Regularisation and Practical CNN Implementation**
- Describe how architectural blocks, regularisation methods, evaluation metrics, and practical dataset subsetting fit together when prototyping a CNN classifier on a benchmark dataset such as CIFAR-10.

## 2.4 Experiential Learning: From-Scratch CNN vs. Transfer Learning on CIFAR-10

### Problem Framing and Experimental Design

**Why Compare From-Scratch Training Against Transfer Learning in a Low-Data Regime**
- Describe the CIFAR-10 benchmark (dataset size, image resolution, channels, and class structure) and explain why deliberately training on a class-balanced subset creates an informative comparison between a from-scratch VGG-style CNN and pretrained ResNet-18 transfer learning.
- List the five core experimental objectives of the Week 2 experiential learning lab.

**Experimental Setup and Reproducibility**
- Identify every random number generator that should be seeded separately at the start of a PyTorch vision experiment and explain why reproducibility and dynamic device selection are essential for a valid head-to-head comparison.

### Data Loading and Model-Specific Preprocessing Pipelines

**Streaming and Memory-Efficient Dataset Construction**
- Explain the memory-optimization techniques used when streaming an image CSV subset from cloud storage (data type choice, explicit garbage collection, and lazy on-the-fly reshaping inside a custom PyTorch `Dataset` paired with a `DataLoader`), and justify the required label tensor dtype.
- Explain why a single global label encoder must be fit *before* train/test splitting and why stratified splitting is essential when evaluating models with overall accuracy.

**Parallel Preprocessing Pipelines: Native CIFAR-10 vs. Pretrained ResNet-18**
- Explain why a from-scratch CIFAR-10 CNN and an ImageNet-pretrained ResNet-18 require separate `torchvision.transforms` pipelines over the exact same underlying data splits.
- Compare the two preprocessing pipelines across PIL conversion, spatial resizing, tensor scaling/layout transposition, and per-channel RGB normalization, state the channel normalization formula with all symbols explained, and explain why channel normalization matters before the first convolutional layer.

### Reusable PyTorch Training and Evaluation Engine

**Fair-Comparison Training Loop and Selective Optimization**
- Trace the five-step per-batch PyTorch training loop and explain how designing a shared training helper function ensures a fair experimental comparison, justifying four key implementation details: raw logits with `CrossEntropyLoss`, passing an optional `params` argument to the optimizer, invoking `model.train()`, and computing sample-weighted epoch loss.

**Inference Mode and Accuracy Evaluation**
- Explain the distinct roles of `@torch.no_grad()` and `model.eval()` during test-set evaluation, and explain why selecting the predicted class via `argmax` along the class dimension over raw logits is mathematically equivalent to taking `argmax` after Softmax.

### Model 1: Compact VGG-Style CNN from Scratch

**Architectural Blueprint and Layer-by-Layer Dimensions**
- Specify the layer structure of each convolutional block in the compact VGG-style `SimpleCNN` and derive how kernel size, padding, stride, max pooling, and `nn.Flatten()` govern spatial resolution and channel depth from the input image down to the flattened feature vector.
- State the general parameter-counting rules for `Conv2d`, `BatchNorm2d`, and `Linear` layers, trace the output tensor dimensions and parameter counts across every stage of `SimpleCNN`, and analyze how parameters are distributed between the convolutional backbone and the fully connected classification head.

**Implementation and Regularisation Mechanics**
- Write the PyTorch `nn.Module` architecture for `SimpleCNN` (separating backbone and head) and explain how its convolutional blocks, batch normalization layers, funnel dense head, dropout layer, and `DataLoader` configuration operationalize the concepts from Sections 2.1–2.3.

### Model 2: Feature-Extraction Transfer Learning with ResNet-18

**Freezing the Pretrained Backbone and Replacing the Classification Head**
- Justify why feature extraction (rather than full fine-tuning or training from scratch) is the recommended transfer learning strategy for a small CIFAR-10 subset using an ImageNet-pretrained model.
- Describe the exact PyTorch steps required to load pretrained ResNet-18, freeze its backbone weights via `requires_grad`, inspect the pooled feature dimension, replace its final linear classifier head, and pass only trainable parameters to the optimizer.

**Parameter Efficiency and Input Resolution Trade-Offs**
- Compare `SimpleCNN` and frozen-backbone `ResNet-18` across input resolution, batch sizes, trainable parameter count, and CPU wall-clock runtime, analyzing the systems trade-off between trainable parameter count, spatial input resolution, and forward-pass compute on CPU versus GPU hardware.

### Experimental Results, Diagnostic Analysis, and Key Takeaways

**Executed Notebook Outputs and Loss/Accuracy Visualizations**
- Describe the two diagnostic plots generated to compare the two models and explain what contrasting patterns in training loss curves versus test accuracy bars reveal about model optimization and generalization.

**Diagnosing the Label-Column Misalignment in the S3 Run**
- Diagnose how a CSV column-indexing and data-type mismatch during data loading can silently corrupt supervised classification targets, derive the expected initial cross-entropy loss of a uniform random classifier over $C$ classes, and identify the three quantitative fingerprints that expose such a bug.
- State the sanity checks a practitioner should run before committing compute to a full training loop.

**Expected CIFAR-10 Benchmark Comparison and Core Engineering Takeaways**
- Contrast the expected performance profile of a from-scratch `SimpleCNN` against frozen-backbone `ResNet-18` transfer learning on a properly aligned $10$-class CIFAR-10 subset.
- Synthesize the four core engineering takeaways of the Week 2 lab regarding low-data regimes, parameter efficiency, preprocessing alignment, and early data-pipeline validation.
