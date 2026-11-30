# 2.1 CNN Architecture and Feature Extraction

When you glance at a photograph of a cat, your brain immediately recognizes the animal—and if we shift that cat ten pixels to the left, it is still effortlessly a cat to you. Yet to a traditional fully connected neural network, shifting an image by just ten pixels rewrites reality into an unrecognizable, alien array of numbers. Why are standard neural networks so blind to visual context, and how do **Convolutional Neural Networks (CNNs)** teach machines to actually *see*?

In this section, we trace the architectural breakthrough of CNNs from the ground up: why standard networks break down on image data, how learnable convolutional filters extract spatial patterns with remarkable parameter efficiency, how stride and padding govern feature map geometry, and how pooling layers build translation-invariant, hierarchical representations of the visual world.

## Why Standard Fully Connected Networks Fail on Images

To appreciate why CNNs were invented, we first need to diagnose what goes wrong when we feed image data directly into a standard fully connected (dense) neural network. Unlike human vision, which immediately perceives shapes, structures, and context, a computer sees an image purely as a grid of pixel intensity numbers.

### Destruction of Spatial Topology and Proximity

A traditional neural network expects a flat, one-dimensional input vector—it reads inputs one value at a time rather than as a two-dimensional or three-dimensional spatial grid. Consequently, the very first step required to feed an image into a standard fully connected network is to **flatten** it into a single long line of raw numbers.

Why is flattening raw pixels so destructive? Because an image's meaning lives in the **spatial relationships** among neighboring pixels. Flattening tears apart the two-dimensional **topology** of the image and causes a severe **loss of proximity**: a pixel sitting at the top-left corner is suddenly separated by hundreds or thousands of array indices from the pixel sitting directly beneath it. The resulting matrix representation is effectively "blind"—the network receives a flat list of isolated intensity values stripped of the local context needed to interpret edges, curves, or shapes.

> [!example] Example: Flattening a $256 \times 256$ Image
> Consider feeding a modest $256 \times 256$ pixel image into a traditional fully connected neural network. Determine the length of the flattened spatial pixel vector and explain the immediate structural and parametric consequences of this representation.

**Solution:**

Before the first hidden layer can process a $256 \times 256$ spatial grid, the image must be unrolled row by row into a single one-dimensional vector. Multiplying its spatial dimensions yields:

$$
256 \times 256 = 65{,}536
$$

That single spatial plane is condensed into $65{,}536$ raw numbers in a single line (and for a full color image with multiple color channels, pixel depth increases the raw input count even further). Immediately, two structural problems arise: first, vertically adjacent pixels are now separated by $256$ indices in the vector, completely destroying local 2D proximity; second, because every one of these $65{,}536$ inputs must connect to every neuron in the first hidden layer, even a small hidden layer generates a massive weight matrix. $\blacksquare$

### Parameter Explosion, Overfitting, and Computational Bottlenecks

Flattening raw pixels triggers a cascade of three interconnected engineering failures:

1. **Parameter Explosion:** In a fully connected layer, every single input pixel connects independently to every neuron in the next layer. Even a few hidden layers rapidly balloon into millions or billions of learnable weights—an effect that becomes even worse for color images than for lighter grayscale images because multiple color channels carry distinct intensity values at every pixel coordinate.
2. **Severe Overfitting:** With such an excessive number of independent weights reading the image at a raw pixel-by-pixel level, the network has far too much capacity for its own good. Instead of learning generalizable visual features, it simply memorizes individual training images—including every irrelevant background quirk and pixel-level noise artifact.
3. **Computational Bottlenecks:** Updating and multiplying colossal weight matrices across every training iteration consumes enormous memory and compute time, making standard fully connected architectures impractical for real-world high-dimensional image data.

### The Location Problem (Lack of Translation Invariance)

Even if we somehow had infinite compute and data to train a giant fully connected network, we would still run headfirst into the **location problem**. Because each pixel coordinate has its own dedicated weights, a standard network ties what it learns directly to absolute pixel positions. If the model learns what a cat looks like in the center of a frame, moving that exact same cat to the bottom-right corner produces an entirely different input vector. To a fully connected network, the shifted cat looks completely unfamiliar, leaving the model brittle and unable to generalize across ordinary real-world variations in object position.

## Core Principles of Convolutional Neural Networks

CNNs solve every one of these failures by redesigning how a network reads spatial data around three foundational principles: **local receptive fields with weight sharing**, a **spatial hierarchy of vision**, and **translation invariance**.

### Local Receptive Fields and Weight Sharing

Instead of forcing every neuron to stare globally at the entire image all at once, a CNN borrows the intuition of a **magnifying glass**. Imagine a search party scanning a massive map section by section using a small magnifying glass. In a CNN, that magnifying glass is a compact, learnable weight matrix—such as a tiny $3 \times 3$ or $5 \times 5$ grid—called a **convolutional filter** (or **kernel**).

This small filter slides systematically across the entire image, examining one **compact local receptive field** at a time. Each filter acts as an independent pattern recognizer: one filter might specialize in detecting vertical edges, another in bright color gradients, and another in circular textures.

Here is where the true mathematical elegance enters: **weight sharing**. Rather than assigning distinct weights to every pixel coordinate in the image, the CNN reuses the *exact same* filter weights at every spatial location as the window slides across the input. Because we do not care whether a vertical edge sits in the top-left corner or the bottom-right corner, the same compact $3 \times 3$ weight matrix hunts for that pattern everywhere. Weight sharing dramatically slashes the total parameter count, keeps the model compact and computationally efficient, and directly mitigates overfitting.

> [!abstract] Definition: Weight Sharing
> **Weight sharing** is the architectural property of convolutional layers in which the exact same learnable filter (kernel) weights are reused across every spatial location of the input volume, enabling location-independent pattern detection with drastically fewer parameters than a fully connected layer.

### Spatial Hierarchy of Vision

A single convolutional filter only detects simple local patterns. So how does a CNN progress from raw pixels to recognizing a car, a human face, or an animal? By stacking convolutional layers sequentially to construct a **spatial hierarchy of vision**—an architecture that closely mimics the biological visual cortex of humans.

When light enters your eyes, your brain does not instantaneously perceive a face in a single step; it builds comprehension layer by layer, dividing the visual workload cleanly across depth:

- **Early layers** detect simple, **low-level features** directly from raw pixels—such as basic edges, corners, contrast shifts, colors, and line orientations.
- **Middle layers** combine those low-level edges and gradients into intermediate **textures, shapes, and motifs**.
- **Deep layers** assemble those motifs into complex, **high-level abstract objects**—combining disparate parts to recognize a human face, a car, or an animal.

Because every layer is not forced to interpret the entire scene from scratch, this hierarchical division of labor makes visual learning vastly more structured and effective.

### Translation Invariance

The final pillar of CNN vision is **translation invariance**—the positional robustness that lets a network identify a target object regardless of where it appears inside the frame. Structurally, CNNs combine weight sharing (which detects a feature anywhere it occurs) with **pooling layers**—often dubbed the *"I don't care where it is"* layer.

By scanning a localized neighborhood and retaining the dominant presence of a feature (such as the strongest activation via max pooling), the network strips away exact pixel coordinates while preserving pure semantic meaning. If the network spots signature features of a dog—like ears or a nose—it passes that semantic signal forward whether the dog shifts to the left, moves across the frame, or undergoes slight local distortions. Together, convolution, pooling, and hierarchical stacking form a vision pipeline robust enough for unpredictable real-world environments.

## Convolutional Layers: Filters, Feature Maps, Stride, and Padding

Now let us open up the mathematical engine inside a convolutional layer. Everything hinges on four tightly coupled concepts: **filters**, **activation maps**, **stride**, and **padding**.

### Filters (Kernels) and Depth Coverage

> [!abstract] Definition: Convolutional Filter (Kernel)
> A **filter** (or **kernel**) is a small window of learnable weights—typically a square spatial grid such as $3 \times 3$ or $5 \times 5$—that slides systematically across an input volume and computes an **element-wise dot product** (multiplying each filter weight by the overlapping input intensity value and summing the products) to produce a single scalar output at each spatial position.

During training, each individual filter is optimized to fire strongly when it encounters a specific visual cue, such as a sharp diagonal curve or a sudden shift in color contrast.

There is, however, one **golden rule** of convolutional filters that you must never forget: **a filter never looks only at a flat 2D surface—it always spans the entire depth of the input volume.** When processing a grayscale image of depth $1$, a $K \times K$ filter has depth $1$. When processing a standard RGB color image of depth $3$, the filter automatically extends across all three color channels (Red, Green, and Blue) simultaneously so that true color context is preserved in every single dot product.

> [!example] Example: Weight Count of a $5 \times 5$ Filter on an RGB Image
> Suppose a convolutional layer applies a $5 \times 5$ spatial filter to a standard RGB color image (depth $3$). How many learnable weights make up a single filter block, and why is it not simply $25$?

**Solution:**

Because a convolutional filter must cover the full depth of its input volume, a $5 \times 5$ filter operating on a $3$-channel RGB input is a three-dimensional $5 \times 5 \times 3$ block of weights. Computing the total number of weights in this single filter gives:

$$
5 \times 5 \times 3 = 75
$$

Rather than containing only $25$ weights for a flat slice, the filter contains $75$ learnable weights that process the Red, Green, and Blue channels simultaneously at every spatial position, summing their element-wise products into one scalar output. $\blacksquare$

### Activation Maps (Feature Maps) and Volume Stacking

When a single filter finishes sliding across every valid spatial position of the input image, its collected scalar dot-product outputs form a two-dimensional grid called an **activation map** (or **feature map**).

> [!abstract] Definition: Activation Map (Feature Map)
> An **activation map** (also called a **feature map**) is the 2D spatial grid produced by sliding a single convolutional filter across an input volume. Each entry indicates how strongly that filter's targeted feature matched the input at the corresponding spatial location—high values signify a strong match, while low values signify no match.

Think about what happens when we pass $16$ different learned filters over an image of the handwritten digit $9$. Even though the raw weight grids of those filters may look noisy and random on their own, each filter produces a remarkably distinct activation map: one filter lights up exclusively along the top curve of the $9$, another isolates the straight vertical tail, and a third highlights the empty negative space inside the loop.

Because real images contain many different visual cues, a single convolutional layer applies a whole **bank** of distinct filters—say $6$, $16$, or dozens of them—to the same input volume. Each filter generates its own 2D activation map, and **stacking** these maps along the depth axis constructs a rich multidimensional **output volume**. For example, applying $6$ filters (with dimensions preserved) to a flat $28 \times 28$ image produces a multi-layered $28 \times 28 \times 6$ feature volume whose depth equals the exact number of filters in that layer.

### Stride and the Output Spatial Dimension Formula

How do we control how far the filter jumps from one position to the next? That step size is governed by the **stride** hyperparameter, denoted $s$.

- **Stride $s = 1$:** The filter crawls meticulously across the input one pixel at a time. For instance, with a filter width of $3$ moving across a sequence of pixels $1, 2, 3, 4, 5, 6, 7, 8$, the filter first reads $(1, 2, 3)$ to produce one output, then shifts by one position to $(2, 3, 4)$, then $(3, 4, 5)$, $(4, 5, 6)$, $(5, 6, 7)$, and so on. This preserves the maximum amount of fine-grained structural detail, but leaves the output feature map relatively large and computationally heavy.
- **Stride $s = 2$ (or larger):** The filter jumps two (or more) pixels at a time, skipping intermediate positions. Increasing the stride to $2$ cuts the spatial height and width roughly in half, yielding a smart engineering trade-off that drastically reduces computation at the cost of a small loss in fine-grained spatial precision.

To compute the exact spatial dimension of an output feature map from an unpadded square input of size $n \times n$, filter size $f \times f$, and stride $s$, we use the foundational convolutional output dimension formula:

> [!theorem] Convolutional Output Dimension Formula
> For an input of spatial size $n$, a convolutional filter of spatial size $f$, and a stride $s$ with no padding ($p = 0$), the spatial dimension $n_{\text{out}}$ of the resulting feature map is:
> $$
> n_{\text{out}} = \left\lfloor \frac{n - f}{s} \right\rfloor + 1
> $$
> When a symmetric zero-padding border of width $p$ is added around every side of the input perimeter (expanding the effective spatial size from $n$ to $n + 2p$), the formula generalizes directly to:
> $$
> n_{\text{out}} = \left\lfloor \frac{n + 2p - f}{s} \right\rfloor + 1
> $$

Let us unpack why the floor operator $\lfloor \cdot \rfloor$ and the $+ 1$ appear here. Subtracting $f$ from $n$ counts how many remaining pixels are available to shift past the filter's initial placement; dividing by $s$ tells us how many full steps of size $s$ fit within that remaining space (the floor discards any leftover pixels too narrow to fit a full filter window); and adding $1$ accounts for the very first position where the filter starts.

### Padding: Valid vs. Same Padding

Sliding a filter directly over a raw image immediately creates a subtle **boundary problem**. Notice what happens to different pixels as the window moves: pixels in the interior of the image are overlapped multiple times by the sliding filter, whereas pixels sitting on the outer edges and corners are visited only once. Worse still, without intervention, every convolutional layer shrinks the spatial dimensions of the feature map—because each $f \times f$ neighborhood collapses into a single scalar value—causing critical edge information to vanish rapidly in deep networks.

To solve this, we introduce **padding**, which acts like an artificial border or "cushion" of neutral values—typically **zeros** (**zero padding**)—added around the entire perimeter of the input matrix. In practice, two standard padding modes are used:

| Padding Mode | Mechanism | Effect on Spatial Dimensions | When to Use |
| :--- | :--- | :--- | :--- |
| **Valid Padding** | Applies no padding at all ($p = 0$). | Output shrinks naturally according to $\left\lfloor \frac{n - f}{s} \right\rfloor + 1$. | When spatial shrinkage is acceptable or desired and edge pixels do not require extra preservation. |
| **Same Padding** | Adds just enough zero-padding border around the perimeter so the output matches the input size (for $s = 1$). | Preserves the exact spatial height and width of the input volume. | When building deep networks on complex images where preserving border information and spatial resolution is crucial. |

### The Core Convolutional Layer Pipeline

Every convolutional layer in modern computer vision repeats the exact same operational cascade:

1. **Input Volume:** Receive either the raw input image or the stacked feature volume from the previous layer.
2. **Filter Bank Convolution:** Slide a bank of learnable filters over the input volume using the chosen stride $s$ and padding mode to compute raw activation maps.
3. **Non-Linear Activation (ReLU):** Pass the raw activation maps through a non-linear activation function such as **ReLU** to suppress negative noise and introduce non-linearity.
4. **Output Volume:** Stack the activated maps into a new 3D output volume, which immediately becomes the input to the next layer.

Repeating this cycle layer after layer allows the network to build progressively more abstract concepts directly from raw pixels.

> [!example] Example: Tracing a $32 \times 32 \times 3$ RGB Input Through Six $5 \times 5 \times 3$ Filters
> A $32 \times 32 \times 3$ RGB color image is passed through a convolutional layer containing $6$ learnable filters, each of size $5 \times 5 \times 3$, using valid padding ($p = 0$) and a stride of $s = 1$. Compute the spatial dimensions of each individual activation map and the dimensions of the final stacked output volume.

**Solution:**

Here the input spatial size is $n = 32$, the filter size is $f = 5$, the stride is $s = 1$, and there is no padding ($p = 0$). Substituting these values into the output dimension formula gives:

$$
\begin{aligned}
n_{\text{out}} &= \left\lfloor \frac{n - f}{s} \right\rfloor + 1 \\
               &= \left\lfloor \frac{32 - 5}{1} \right\rfloor + 1 \\
               &= 27 + 1 \\
               &= 28
\end{aligned}
$$

Each of the $6$ filters spans all $3$ RGB channels and produces one $28 \times 28$ activation map. Stacking all $6$ activation maps along the depth axis yields an output feature volume of dimensions $28 \times 28 \times 6$. $\blacksquare$

## Pooling Layers and Hierarchical Feature Extraction

Convolutional layers excel at spotting localized edges, lines, and textures, but they have one lingering weakness: they cling too tightly to **exact pixel coordinates**. If you nudge an image of a cat by a single pixel to the left, every convolutional activation shifts along with it, which can still confuse a rigid downstream classifier. That is why CNNs follow convolution and activation with **pooling layers**.

### Why Pooling Exists After Convolution

Pooling trains the network to care about *whether* a feature is present in a local neighborhood rather than *exactly which pixel coordinate* triggered it. Inserting pooling layers after convolution delivers four core benefits:

1. **Translation Invariance:** Minor shifts, rotations, or local spatial distortions no longer throw off the representation because exact pixel positions within a neighborhood are abstracted away.
2. **Spatial Compression:** Shrinking the height and width of feature maps dramatically reduces the number of values that deeper layers must process, saving substantial compute and memory.
3. **Larger Receptive Fields:** Because the spatial map becomes more compact after pooling, subsequent convolutional filters of the same small size (e.g., $3 \times 3$) automatically span a much larger percentage of the original raw image.
4. **Decreased Overfitting:** Discarding redundant, fine-grained spatial detail prevents the model from memorizing trivial pixel noise and forces it to focus on core structural concepts.

### Max Pooling

The most widely used pooling operation is **max pooling**. Intuitively, max pooling asks a sharp binary-flavored question about each local window: *"Did this specific feature fire strongly anywhere inside this neighborhood?"* All it takes is a single strong activation inside the window to pass a high signal forward.

> [!abstract] Definition: Max Pooling
> **Max pooling** is a downsampling operation that slides a pooling window (commonly $2 \times 2$ with stride $s = 2$) independently across each depth slice of a feature map and outputs only the **maximum** value within each local region, retaining peak feature presence while discarding weaker activations and background noise.

By keeping only the peak activation in each region, max pooling performs **peak feature detection** and **noise suppression**, which is why it became the standard default pooling mechanism in classic CNN architectures such as **AlexNet**, **VGG**, and **ResNet**.

> [!example] Example: $2 \times 2$ Max Pooling on a $4 \times 4$ Feature Map
> A single depth slice of a $4 \times 4$ feature map is downsampled using a $2 \times 2$ max pooling window with a stride of $s = 2$, dividing the grid into four non-overlapping $2 \times 2$ quadrants. The top-left quadrant contains $\{1, 1, 5, 6\}$, the top-right quadrant contains $\{2, 4, 7, 8\}$, the bottom-left quadrant has a maximum value of $3$, and the bottom-right quadrant has a maximum value of $4$. Determine the resulting downsampled feature map.

**Solution:**

Because the $2 \times 2$ window moves with stride $s = 2$ across a $4 \times 4$ grid, the output spatial dimension is $\left\lfloor \frac{4 - 2}{2} \right\rfloor + 1 = 2$, yielding a $2 \times 2$ output grid. Evaluating the maximum in each quadrant gives:

- **Top-left quadrant:** $\max(1, 1, 5, 6) = 6$
- **Top-right quadrant:** $\max(2, 4, 7, 8) = 8$
- **Bottom-left quadrant:** $\max = 3$
- **Bottom-right quadrant:** $\max = 4$

Assembling these four peak activations produces the compressed $2 \times 2$ output matrix:

$$
\begin{bmatrix}
6 & 8 \\
3 & 4
\end{bmatrix}
$$

The $4 \times 4$ map is compressed to one-quarter of its spatial area while retaining the strongest feature response from every region. $\blacksquare$

### Average Pooling and Global Average Pooling

Whereas max pooling asks whether a feature fired strongly in a single spot, **average pooling** asks a softer, more holistic question: *"How activated is this entire neighborhood on average?"*

> [!abstract] Definition: Average Pooling
> **Average pooling** is a downsampling operation that sums all activation values inside each pooling window and divides by the total number of cells in that window, distributing credit evenly across the neighborhood rather than keeping only the extreme peak.

Why would we choose average pooling over max pooling? Because taking the arithmetic mean yields a smoother representation that **preserves diffuse signals, smooth background textures, and holistic spatial context** that max pooling would otherwise wipe away. This makes average pooling particularly valuable for tasks demanding spatial continuity, such as **image segmentation** and **image captioning**.

In modern CNN architectures, average pooling is rarely placed in the middle layers; instead, it appears prominently at the very end of the convolutional backbone as **Global Average Pooling (GAP)**. Global average pooling collapses each entire 2D feature map into a single average scalar per channel, compactly preparing the extracted representation for final classification.

> [!example] Example: $2 \times 2$ Average Pooling on a $4 \times 4$ Feature Map
> Apply $2 \times 2$ average pooling with stride $s = 2$ to a $4 \times 4$ single-channel feature map whose four non-overlapping $2 \times 2$ quadrants contain the values:
> - Top-left: $\{2, 2, 9, 4\}$
> - Top-right: $\{7, 3, 6, 1\}$
> - Bottom-left: $\{8, 5, 3, 1\}$
> - Bottom-right: $\{2, 4, 2, 6\}$
>
> Compute the exact $2 \times 2$ downsampled output matrix.

**Solution:**

For each $2 \times 2$ window, we sum the $4$ entries and divide by $4$:

$$
\begin{aligned}
\text{Top-left} &= \frac{2 + 2 + 9 + 4}{4} = \frac{17}{4} = 4.25 \\
\text{Top-right} &= \frac{7 + 3 + 6 + 1}{4} = \frac{17}{4} = 4.25 \\
\text{Bottom-left} &= \frac{8 + 5 + 3 + 1}{4} = \frac{17}{4} = 4.25 \\
\text{Bottom-right} &= \frac{2 + 4 + 2 + 6}{4} = \frac{14}{4} = 3.5
\end{aligned}
$$

Collecting these four regional averages yields the complete $2 \times 2$ output feature map:

$$
\begin{bmatrix}
4.25 & 4.25 \\
4.25 & 3.5
\end{bmatrix}
$$

Notice how every entry in each window contributes equally to its corresponding output value, producing a smooth summary of regional activation rather than isolating a single extreme peak. $\blacksquare$

### Max Pooling vs. Average Pooling and Empirical Tuning

The key differences between the two pooling strategies are summarized below:

| Criterion | Max Pooling | Average Pooling |
| :--- | :--- | :--- |
| **Core Operation** | Selects the maximum value in each window. | Computes the arithmetic mean of all values in each window. |
| **What It Preserves** | Peak feature presence; sharpest local signal. | Diffuse signals, smooth textures, and background context. |
| **Noise Handling** | Actively suppresses weak activations and irrelevant noise. | Smooths values rather than discarding weaker activations. |
| **Typical Usage** | Default in intermediate layers of classic CNNs (AlexNet, VGG, ResNet). | Modern CNNs (especially as Global Average Pooling at the end of the network) and continuity-sensitive tasks (segmentation, captioning). |

> [!note] Empirical Selection of Stride, Padding, and Pooling
> There is no universal, one-size-fits-all choice of stride, padding, or pooling operator across all image datasets. While the underlying sliding-filter mechanism remains the same, the optimal combination of stride size, padding mode, and max versus average pooling depends on the specific characteristics of the images and is typically determined empirically through **trial and error** and validation performance.

### Downsampling, Receptive Field Growth, and the Full Extraction Pipeline

When we repeatedly cascade **Convolution $\to$ Activation (ReLU) $\to$ Pooling** blocks, we perform progressive **downsampling**. Trace what happens to a single unit's **receptive field**—the region of the original raw image that influences it—as depth increases:

- In the **early layers**, each unit's receptive field is tiny, viewing only a microscopic patch of raw pixels to capture elementary edges and blobs.
- As the feature maps compress through repeated convolution-and-pooling blocks, each deeper unit sees an exponentially broader span of the input. By the time the signal reaches **layer 4**, a single unit's receptive field can cover a massive $64 \times 64$ patch of the original image.

This progressive downsampling is the true engine of **hierarchical feature extraction**: the deeper we travel through the network, the more abstract, globally aware, and structurally intelligent every feature becomes. Once these repeated $\text{Conv} \to \text{Activation} \to \text{Pool}$ blocks finish distilling the image into a compact 3D volume of high-level features, the data is ready to transition into the classification stage.

---

# 2.2 CNN Classification and Transfer Learning

After repeated layers of filtering, activation, and pooling have extracted hundreds of rich spatial feature maps, a critical question remains: how does a CNN actually make up its mind and declare with confidence, *"This is a cat"* or *"This is a drivable road"*? And once we understand how a full CNN architecture is structured, how can we build high-accuracy vision systems in the real world without millions of labeled images or a supercomputer budget?

In this section, we first examine the **Classification Head**—how flattening and fully connected layers convert 3D spatial intelligence into probabilistic class predictions—and then unlock **Transfer Learning and Fine-Tuning**, the practical cornerstone of modern deep learning.

## Flattening and the Classification Head

### Bridging 3D Spatial Maps to 1D Decision Vectors

Up through the final pooling layer, every convolutional and pooling operation works strictly locally, keeping the learned representation locked inside a **3D spatial tensor** of shape $\text{Height} \times \text{Width} \times \text{Depth}$ ($H \times W \times D$). While this 3D grid is the secret strength of the feature extraction stage, it creates a hard boundary for final classification: a 3D spatial volume cannot map directly to a discrete set of category labels. To make a holistic judgment about the entire image, the network must cross-reference every detected feature against every other feature simultaneously.

This architectural turning point is handled by the **Flattening Layer**.

> [!abstract] Definition: Flattening Layer
> The **Flattening Layer** bridges the 3D convolutional feature space and the 1D decision space of fully connected layers by unrolling an $H \times W \times D$ feature map tensor into a single one-dimensional vector of length $H \times W \times D$.

Here is the golden rule of flattening: **flattening does not lose or destroy a single piece of information.** Every feature activation extracted by the convolutional backbone remains completely intact; only its structural arrangement changes from a 3D volume into a dense 1D "digital fingerprint" of the image. Note the crucial contrast with Section 2.1: flattening *raw pixels* at the input destroys spatial topology before any visual understanding occurs, whereas flattening *after* the convolutional and pooling backbone preserves already-extracted high-level semantic features so a global classifier can synthesize them.

> [!example] Example: Flattening a $7 \times 7 \times 512$ Feature Volume
> Suppose the final convolutional/pooling block of a production CNN outputs a 3D feature map tensor with height $H = 7$, width $W = 7$, and depth $D = 512$ channels. Determine the exact dimension of the 1D vector produced by the flattening layer.

**Solution:**

Flattening unrolls every entry of the 3D tensor into a single 1D array without discarding any values. Its length equals the product of all three tensor dimensions:

$$
H \times W \times D = 7 \times 7 \times 512 = 25{,}088
$$

The $7 \times 7 \times 512$ spatial tensor is therefore transformed into a single 1D feature vector containing exactly $25{,}088$ elements, ready to enter the fully connected classification head. $\blacksquare$

### Fully Connected (Dense) Layers as the Global Reasoning Stage

Once flattened into a 1D vector, the features enter the **Classification Head**, built from **fully connected (dense) layers**—structurally identical to a standard neural network. A memorable analogy captures the division of labor across the entire CNN: **if the convolutional layers are the eyes, the fully connected layers are the brain.**

Inside a fully connected layer, localized scanning is over. Every neuron in one layer connects to every single neuron in the next layer, so the entire feature vector hits the layer globally all at once. This global connectivity enables the network to integrate disparate visual clues scattered across the image. For example, if the flattened vector signals strong activations for *whiskers* near the top left, *fur texture* in the middle, and *pointy ears* near the top right, the dense layers weigh these global combinations together and conclude: *"This is a cat."*

### Mathematical Operations, Funnel Architecture, and Softmax

Tracing the technical flow through the classification head reveals three coordinated design mechanisms:

1. **Affine Transformation and Non-Linearity:** Each dense layer applies a standard matrix multiplication followed by a bias addition and a non-linear activation function:
   $$
   \mathbf{y} = \sigma(\mathbf{W}\mathbf{x} + \mathbf{b})
   $$
   where $\mathbf{x}$ is the layer's input vector, $\mathbf{W}$ is the weight matrix, $\mathbf{b}$ is the bias vector, and $\sigma(\cdot)$ is the activation function. Across the hidden dense layers, we use **ReLU** to suppress negative values and supply the non-linearity required to model complex relationships among classes.
2. **Funnel-Shaped Compression:** Rather than keeping layer widths constant, dense classification heads are designed to **narrow like a funnel**. For instance, the neuron count might compress sequentially from $4{,}096 \to 1{,}024 \to 256$ before terminating in an output layer whose width matches the exact number of target classes (such as $10$ neurons for a $10$-class digit recognizer). This funnel distills broad, high-dimensional feature evidence down into a razor-sharp final decision.
3. **Softmax Output Normalization:** The final dense layer produces raw class scores (logits), which are passed through the **Softmax** function. Softmax normalizes those raw scores into a clean, interpretable **probability distribution** across all target classes whose values sum to $100\%$ ($1.0$), delivering the network's final classification verdict.

## Transfer Learning and Fine-Tuning

Imagine you need to build a clinical AI system to detect a rare medical condition, but you only have $50$ labeled patient scans. Training a deep CNN from absolute zero on $50$ images would be an immediate disaster—the network would overfit instantaneously and fail on new patients. How do modern engineers achieve strong accuracy on small datasets without a massive budget? The answer is **Transfer Learning**.

### Why Training Deep Vision Models from Scratch Is Prohibitively Expensive

Building a modern deep vision architecture from scratch faces severe practical bottlenecks:

- **Massive Data Requirements:** Deep models are notoriously data-hungry, typically requiring millions of meticulously labeled images to learn rich visual representations without overfitting.
- **Extreme Compute, Infrastructure, and Cost:** Training from zero demands weeks of continuous high-end GPU compute time, substantial infrastructure, and thousands of dollars in energy expenses.
- **Redundant Learning:** Every team training from scratch wastes resources re-teaching the early layers how to detect basic edges, textures, and geometric primitives that are universal across almost all natural images.

Consider a simple human analogy: if you already know the alphabet, sentence structure, and how to read, you do not throw away your literacy and relearn letters from scratch just to study a medical textbook. You reuse your foundational reading skills and focus your effort exclusively on learning specialized medical terminology.

### Core Mechanics of Transfer Learning (Source to Target Domain)

**Pre-trained models** apply that exact principle to deep learning. These are elite networks already trained for thousands of GPU hours on massive public datasets such as **ImageNet** (the **source domain**), meaning their convolutional layers have already mastered an extensive visual vocabulary of edges, textures, shapes, and structural motifs.

> [!abstract] Definition: Transfer Learning
> **Transfer learning** is the technique of reusing the learned visual representations of a pre-trained model (trained on a large **source domain** dataset such as ImageNet) and adapting them to a new **target domain** task, drastically reducing data requirements, training time, and compute cost while achieving rapid convergence.

Mechanically, transfer learning splits the pre-trained CNN into two functional blocks:

1. **The Convolutional Featurizer (Base):** We retain the pre-trained convolutional backbone and **freeze** its weights—locking them so backpropagation cannot alter them—to preserve its rich visual vocabulary intact.
2. **The Custom Classification Head:** We slice off the original model's classification head (designed for the source dataset's classes) and attach a brand-new, task-specific classifier head tailored to our target categories (for example, detecting specific defects on a factory assembly line).

We then train the new head on our target dataset, effectively inheriting years of large-scale visual training for free.

### Feature Extraction vs. Fine-Tuning

When deploying transfer learning, you have two primary adaptation strategies to choose from:

1. **Feature Extraction:** The fastest, safest, and most computationally efficient approach. You treat the pre-trained convolutional base as a completely fixed, unchangeable blueprint—**freezing all base layers**—and train *exclusively* the newly added classification head. Because only a tiny fraction of parameters are updated, training completes in minutes on minimal hardware and carries strong protection against overfitting, making feature extraction ideal for small datasets or rapid prototyping.
2. **Fine-Tuning:** A more advanced adaptation strategy used when you need higher specialized precision or when your target domain diverges somewhat from the source domain. Instead of keeping the entire base locked, you **unfreeze some or all of the deeper convolutional layers** and update them jointly with your new classification head.

> [!warning] Always Use a Very Small Learning Rate When Fine-Tuning
> When unfreezing pre-trained convolutional layers during fine-tuning, you **must** deploy a very small learning rate. A gentle weight update allows the deeper filters to adapt smoothly to the nuances of your target data without destroying or overwriting the foundational visual knowledge the model already learned.

### Strategy Selection Matrix (Dataset Size vs. Task Similarity)

Choosing between feature extraction, partial fine-tuning, and full fine-tuning depends on two key engineering variables: **how large your target dataset is** and **how similar your target task is to the original pre-trained dataset** (e.g., ImageNet).

| Target Dataset Size | High Task Similarity (e.g., classifying a new animal breed using ImageNet) | Low Task Similarity (e.g., medical ultrasound scans using ImageNet) |
| :--- | :--- | :--- |
| **Small Dataset** | **Feature Extraction:** Freeze the entire pre-trained base and train only the new classification head. Fast, compute-efficient, and minimizes overfitting risk. | **Selective Freezing (Partial Retraining):** Tricky regime—freeze only the earliest layers (which detect universal lines and basic edges) and retrain the deeper layers and new head on your domain. |
| **Large Dataset** | **Fine-Tuning:** Unfreeze deeper (or all) base layers and gently retrain with a very small learning rate; ample data prevents overfitting and pushes accuracy to its maximum. | **Deep Fine-Tuning or Train from Scratch:** Fine-tune deeply across the network—or, if your dataset is truly massive and compute budget permits, train a model from scratch. |

### Practical Industry Considerations and Beyond Vision

In real-world business applications, cost, infrastructure, and turnaround time directly impact viability, which is why transfer learning is one of the most heavily used techniques in industry. Before adopting any pre-trained model, however, engineers should explicitly validate whether the pre-trained model aligns with the target task and whether the available target data matches its requirements. Finally, keep in mind that transfer learning is not unique to CNNs or computer vision: the exact same paradigm is widely used for text and sequence models (such as RNNs and modern text-based models) as well as general deep learning architectures.

---

# 2.3 CNN Evaluation Metrics and Regularisation

Building and training a CNN is only half the battle. Suppose your newly trained diagnostic CNN reports an impressive $99\%$ accuracy—should you deploy it? Not so fast. As we will see, raw accuracy can be a dangerous illusion on real-world imbalanced datasets, hiding a completely useless model. And even when our metrics are honest, a high-capacity CNN can easily cheat by memorizing training noise rather than learning generalizable visual concepts.

In this final section, we master the mathematical toolkit for **honest model evaluation** (confusion matrices, precision, recall, $F_1$ score, and ROC context) and the three core **regularisation defenses** (dropout, batch normalisation, and data augmentation) that turn brittle memorizers into production-ready vision models.

## Evaluation Metrics for Classification

### The Confusion Matrix

To evaluate a classification model honestly, we must move beyond a single headline number and inspect its definitive diagnostic truth table: the **confusion matrix**. A confusion matrix cross-tabulates every prediction produced by the model against the actual ground-truth label, revealing not only what the model gets right, but *exactly how* it fails.

| | **Predicted Positive (Yes / $1$)** | **Predicted Negative (No / $0$)** |
| :--- | :--- | :--- |
| **Actual Positive (Yes / $1$)** | **True Positive ($TP$):** Correctly predicted positive (flawless hit). | **False Negative ($FN$):** Missed positive (**Type II error**). |
| **Actual Negative (No / $0$)** | **False Positive ($FP$):** False alarm / "crying wolf" (**Type I error**). | **True Negative ($TN$):** Correctly predicted negative (correct rejection). |

In multiclass image classification (for instance, classifying images into humans, cats, and dogs), the confusion matrix extends naturally to track every pairwise mix-up—showing precisely when the model mistakes a dog for a cat or a human face for a cat face. Mastering the four core outcomes ($TP$, $TN$, $FP$, and $FN$) unlocks every classification metric that follows.

### Accuracy and the Imbalanced Dataset Trap

The most intuitive evaluation metric is **accuracy**, which measures the overall fraction of predictions the model got right:

> [!abstract] Definition: Accuracy
> **Accuracy** is the ratio of correctly classified instances (both true positives and true negatives) to the total number of predictions made:
> $$
> \text{Accuracy} = \frac{TP + TN}{TP + TN + FP + FN}
> $$

While accuracy gives a quick big-picture snapshot, it suffers from a notorious flaw: **accuracy is only reliable when classes are well balanced.** In real-world image and anomaly datasets, class distributions are frequently skewed—for example, a dataset containing $100$ human images, $10$ dog images, and only $5$ (or $10$) cat images will bias the model heavily toward the dominant human class. Under class imbalance, a model can boast $90\%$–$99\%$ accuracy on paper while failing catastrophically on the rare class we actually care about.

> [!example] Example: The Accuracy Paradox in $1\%$ Fraud Detection
> Suppose you are evaluating a binary classifier on a transaction dataset where genuine fraud is rare, occurring in only $1\%$ of all transactions (with the remaining $99\%$ being legitimate). A lazy, broken model ignores all input features and predicts "no fraud" (Negative) for every single transaction. Evaluate this model's accuracy and explain why it is misleading.

**Solution:**

Because the model predicts Negative on every transaction, it produces zero positive predictions ($TP = 0$ and $FP = 0$). Every legitimate transaction ($99\%$ of the dataset) is counted as a True Negative, while every fraudulent transaction ($1\%$ of the dataset) becomes a False Negative. Substituting these proportions into the accuracy formula gives:

$$
\text{Accuracy} = \frac{TP + TN}{TP + TN + FP + FN} = \frac{0 + 0.99}{0 + 0.99 + 0 + 0.01} = 0.99 = 99\%
$$

On paper, the model appears $99\%$ accurate. In reality, it is completely useless: it caught $0\%$ of actual fraud cases ($\text{Recall} = \frac{0}{0 + 0.01} = 0\%$), proving why raw accuracy fails on imbalanced datasets. $\blacksquare$

### Precision: Preventing Costly False Alarms

To pierce through the illusion of accuracy, we turn to two specialized metrics that separate the two kinds of errors. First is **precision**, which asks: *"Whenever my model raises its hand and predicts Positive, how often is it actually right?"*

> [!abstract] Definition: Precision
> **Precision** measures the purity of a model's positive predictions—the proportion of predicted positives that are truly positive:
> $$
> \text{Precision} = \frac{TP}{TP + FP}
> $$

Notice that **false positives ($FP$)** sit in the denominator: every false alarm drags precision down. Consequently, precision becomes your highest priority whenever **false positives ("crying wolf") carry severe costs or consequences**:

- **Email spam filters:** Poor precision means flagging an important business email from a client as spam, costing time and money.
- **Medical alerts triggering invasive follow-ups:** An unnecessary procedure sparked by a false positive can cause real harm to a patient.
- **Legal red flags or fraud accusations:** False allegations can damage reputation, trust, and finances.

### Recall: Maximizing Detection Completeness

**Recall** asks the exact complementary question: *"Out of all the actual positive cases present in reality, what fraction did my model successfully catch?"*

> [!abstract] Definition: Recall
> **Recall** measures the completeness of a model's positive detections—the proportion of actual positive instances that the model correctly identifies:
> $$
> \text{Recall} = \frac{TP}{TP + FN}
> $$

Here, **false negatives ($FN$)** sit in the denominator: every missed positive case lowers recall. Recall is therefore mission-critical in high-stakes domains where **missing a single true positive is disastrous**, even if catching them all means tolerating a few false alarms:

- **Rare disease detection and medical imaging (e.g., detecting pneumonia on X-ray scans):** Missing a life-threatening anomaly leaves a patient undiagnosed with severe clinical consequences.
- **Fraud detection:** Overlooking a genuine fraudulent transaction causes direct financial loss.
- **Safety systems (e.g., monitoring nuclear power plants):** Failing to flag a real hazard can lead to catastrophic failure.

### The $F_1$ Score: Balancing Precision and Recall

In an ideal world, every model would achieve $100\%$ precision and $100\%$ recall simultaneously. In practice, precision and recall exist in a strict **mathematical trade-off**: pushing a model to be more conservative raises precision but risks missing true cases (lowering recall), whereas making it more aggressive catches more positives (raising recall) at the expense of extra false alarms (lowering precision).

To summarize both metrics into a single honest number, we use the **$F_1$ score**.

> [!abstract] Definition: $F_1$ Score
> The **$F_1$ score** is the **harmonic mean** of precision and recall:
> $$
> F_1 = 2 \cdot \frac{\text{Precision} \cdot \text{Recall}}{\text{Precision} + \text{Recall}}
> $$

Why does the $F_1$ score use the **harmonic mean** instead of an ordinary arithmetic average? Because a standard arithmetic mean lets a high value in one metric disguise a catastrophic failure in the other, whereas the harmonic mean severely penalizes extreme imbalances—staying high *only* when both precision and recall are strong.

> [!example] Example: Arithmetic Mean vs. Harmonic Mean ($F_1$ Score)
> Suppose a classifier achieves a perfect $\text{Precision} = 100\%$ ($1.0$) but a completely broken $\text{Recall} = 0\%$ ($0.0$). Compare the standard arithmetic average of precision and recall against the $F_1$ score, and explain what this contrast reveals.

**Solution:**

Computing the standard arithmetic mean yields:

$$
\text{Arithmetic Mean} = \frac{1.0 + 0.0}{2} = 0.50 = 50\%
$$

Now computing the $F_1$ score (the harmonic mean) gives:

$$
F_1 = 2 \cdot \frac{1.0 \times 0.0}{1.0 + 0.0} = \frac{0}{1.0} = 0 = 0\%
$$

While the arithmetic mean misleadingly grants this broken model a $50\%$ score, the $F_1$ score immediately drops to $0\%$, refusing to let perfect precision mask total failure on recall. This property makes the $F_1$ score a gold-standard metric for evaluating models on imbalanced real-world datasets. $\blacksquare$

### Metric Selection in Practice and ROC Curves

Selecting the right metric always depends on the real-world cost of errors in your specific use case:

| Metric | Primary Focus | Error Penalized Most | Ideal Real-World Domain |
| :--- | :--- | :--- | :--- |
| **Accuracy** | Overall correctness across all classes | Both equally (misleading under imbalance) | Strictly balanced datasets only |
| **Precision** | Purity of positive predictions | False Positives ($FP$, Type I) | Spam filtering, costly alerts, legal flags |
| **Recall** | Completeness of positive detection | False Negatives ($FN$, Type II) | Disease/pneumonia screening, fraud detection, safety monitoring |
| **$F_1$ Score** | Balanced precision and recall | Extreme imbalance in either $FP$ or $FN$ | Imbalanced datasets and sensitive domains like medical scans/X-rays where both misses and false alarms matter |

> [!note] What About ROC Curves?
> In addition to precision, recall, and $F_1$, practitioners can also compute **ROC (Receiver Operating Characteristic)** curves, which combine sensitivity and specificity across classification thresholds. While ROC analysis can certainly be extended to image models, in practical imbalanced computer vision tasks—such as medical scans and X-rays—precision, recall, and especially the **$F_1$ score** already capture the operational trade-offs directly and are often the primary decision metrics.

## Regularisation Techniques for Deep CNNs

### The Overfitting Trap and the Goal of Regularisation

Modern deep neural networks possess millions of learnable parameters. While that high capacity allows CNNs to model intricate visual patterns, it also opens a dangerous shortcut: **memorizing training noise instead of learning generalizable features**. When a model **overfits**, it latches onto the accidental quirks, lighting idiosyncrasies, and random background artifacts of the training set. Its diagnostic signature is unmistakable: near-flawless accuracy on training data paired with a sharp collapse in performance on unseen real-world test data.

**Regularisation** is the set of structural constraints and training techniques designed to prevent this memorization. Crucially, regularisation is *not* about making the network weaker or less capable—it is about biasing the model toward simpler, more robust, and transferable representations. Three cornerstone regularisation tools dominate CNN training: **Dropout**, **Batch Normalisation**, and **Data Augmentation**.

### Dropout: Breaking Neuron Co-Adaptation

In an unregularized neural network, neighboring neurons frequently develop an unhealthy mutual dependency known as **co-adaptation**: a feature is recognized only when a specific clique of neurons fires together in lockstep. This produces fragile, brittle internal pathways that break easily on new data.

> [!abstract] Definition: Dropout
> **Dropout** is a stochastic regularisation technique that randomly deactivates hidden neurons during each training pass using a Bernoulli mask, forcing every remaining active neuron to become an independent, robust feature detector and eliminating neuron co-adaptation.

Here is how dropout operates during training and inference:

- **During Training:** On every forward pass, a Bernoulli mask—classically with probability $p = 0.5$ to randomly silence half of the hidden neurons—switches off a random subset of neurons completely. Knowing that its neighbors could vanish on any pass, no neuron can rely on another as a crutch. The remaining active neurons carry the full gradient signal, naturally encouraging **redundant, distributed feature representations** across the network.
- **During Testing (Inference):** Every neuron is reactivated so the full network contributes to predictions, and the weights are scaled by $p$ so that expected activations at test time match those seen during training. Mathematically, this behaves like averaging the predictions of an **exponential ensemble of subnetworks**, producing a substantially more stable classifier.

> [!note] Choosing the Dropout Rate in Practice
> While a $50\%$ dropout rate ($p = 0.5$) is a classic benchmark setting—especially in dense layers—it is not a rigid rule. In practice, practitioners frequently start with more conservative dropout rates such as $10\%$ to $15\%$ (often beginning around $10\%$ of neurons switched off) and tune the rate based on how severely the specific architecture overfits.

### Batch Normalisation: Stabilising Internal Dynamics

As activations flow forward through a deep CNN, updating weights in earlier layers continuously alters the statistical distribution of the inputs arriving at every deeper layer—a phenomenon known as **internal covariate shift**. Deeper layers are forced to constantly chase a moving target, which destabilizes optimization and slows down training.

**Batch Normalisation (BatchNorm)** resolves this instability by standardizing layer inputs to a consistent **zero mean and unit variance** across every mini-batch. To guarantee that forcing zero mean and unit variance does not restrict the layer's representational power, BatchNorm introduces two **learnable parameters**: a **scale** parameter $\gamma$ and a **shift** parameter $\beta$ (alongside the non-learnable batch/running statistics).

> [!abstract] Definition: Batch Normalisation Pipeline
> **Batch Normalisation** stabilizes internal layer distributions through a four-step pipeline applied to each mini-batch:
> 1. **Receive mini-batch inputs** arriving at the layer.
> 2. **Compute mini-batch statistics** (mean and variance across the current mini-batch).
> 3. **Normalize** the inputs to zero mean and unit variance (bringing all features onto a consistent scale).
> 4. **Scale and shift** the normalized values using the learnable parameters $\gamma$ (scale) and $\beta$ (shift) to produce the stabilized output.

Adding BatchNorm transforms training dynamics in two major ways:

- **Faster, More Stable Convergence:** Stabilized layer distributions permit significantly higher learning rates without risking training divergence, dramatically accelerating convergence.
- **Mild Built-In Regularisation:** Because every mini-batch introduces slight statistical noise through its unique batch mean and variance, BatchNorm acts as a mild regularizer on its own—often reducing or even eliminating the need for heavy dropout in modern CNNs.

### Data Augmentation: Expanding Datasets While Preserving Label Integrity

The single most effective cure for overfitting is feeding a data-hungry deep network more diverse training data—yet collecting and labeling new real-world images is slow and expensive. **Data augmentation** sidesteps this bottleneck by applying random mathematical transformations to existing training images, multiplying the effective dataset size and visual diversity for free while teaching the model invariance to real-world input variations.

Data augmentation relies on two main families of transformations governed by one critical domain rule:

1. **Geometric Transformations:** Operations such as **random cropping, rotation, scaling, and horizontal/vertical flipping** teach the network **spatial invariance** to changes in viewpoint, framing, and orientation.
2. **Pixel-Level (Photometric) Transformations:** Adjustments such as **brightness shifts, contrast shifts, and color jittering** build **photometric robustness** against unpredictable real-world lighting and camera conditions.
3. **Domain-Tailored Label Integrity:** Every augmentation must preserve the true class label of the image.

> [!warning] Preserve Label Integrity When Designing Augmentations
> Never apply augmentations blindly without checking domain semantics. Flipping a road scene horizontally is completely valid for a self-driving car AI (a valid road remains a valid road). However, flipping an image in a handwritten digit recognizer can turn a digit **$6$** into a digit **$9$** (or distort directional characters), silently corrupting your labels and harming accuracy.

### Putting It Together: Regularisation and Practical CNN Implementation

In a complete computer vision workflow—such as building a CNN image classifier on standard benchmarks like **CIFAR-10** (containing diverse categories such as buildings, humans, and everyday objects)—these techniques work hand in hand. You stack convolutional, activation, and pooling layers to extract hierarchical features, stabilize convergence with batch normalisation, expand limited training data with label-preserving augmentations, guard dense classification heads against co-adaptation with dropout, and verify true generalization using confusion matrices, precision, recall, and $F_1$ scores. When prototyping on large image datasets under memory or hardware constraints, starting with a representative subset of the training and test data allows you to validate the end-to-end CNN architecture before scaling up to the full dataset.

---

# 2.4 Experiential Learning: From-Scratch CNN vs. Transfer Learning on CIFAR-10

Theory gives us the blueprint, but running a real experiment in PyTorch reveals every practical nuance—from tensor reshaping and channel normalization to parameter budgets, CPU compute bottlenecks, and subtle data-loading bugs. In this hands-on lab (`Module_2_EL_.ipynb`), we put Sections 2.1 through 2.3 directly into action by building and comparing two image classifiers on a **low-data subset** of the **CIFAR-10** benchmark: a compact **VGG-style CNN trained from scratch** and a **pretrained ResNet-18 adapted via feature-extraction transfer learning**.

## Problem Framing and Experimental Design

### Why Compare From-Scratch Training Against Transfer Learning in a Low-Data Regime

**CIFAR-10** is a classic computer vision benchmark consisting of $60{,}000$ RGB color images of spatial resolution $32 \times 32$ distributed across $10$ object categories (`airplane`, `automobile`, `bird`, `cat`, `deer`, `dog`, `frog`, `horse`, `ship`, and `truck`). It is compact enough for rapid iteration yet visually challenging enough to expose the strengths and weaknesses of competing model designs.

As we discussed in Section 2.2, training a deep CNN from random initialization is notoriously data-hungry because the network must learn every low-level edge detector, texture filter, and high-level shape representation solely from the target dataset. Because training on all $60{,}000$ images is time-consuming—especially on CPU hardware—this practical deliberately constructs a **class-balanced subset** of $4{,}000$ images ($3{,}000$ for training, $1{,}000$ for testing). That constraint is not merely a shortcut; it faithfully mirrors a realistic **low-data regime** where **transfer learning** from a model pretrained on ImageNet ($1.2\text{M}$ images across $1{,}000$ classes) is expected to outperform a from-scratch CNN.

The practical pursues five concrete objectives:
1. Load CIFAR-10 and create a **class-balanced subset** ($3{,}000$ training and $1{,}000$ test images) for fast experimentation.
2. Implement and train a **VGG-style CNN from scratch** in PyTorch ($\text{Conv} \to \text{BN} \to \text{ReLU} \to \text{MaxPool}$ blocks plus a dense classification head).
3. Evaluate the from-scratch CNN on the held-out test subset via overall test accuracy and its epoch-by-epoch training loss curve.
4. Apply **feature-extraction transfer learning** using a **pretrained ResNet-18**—freezing the convolutional backbone and replacing only the final linear layer—and train the new head on the exact same subset.
5. Compare both approaches side by side on the same test set and analyze why pretrained representations dominate when training data is scarce.

### Experimental Setup and Reproducibility

Before loading any data or initializing weights, we lock all random number generators—Python's `random`, NumPy's `np.random`, and PyTorch's `torch.manual_seed`—to a fixed seed (`SEED = 42`) and dynamically detect hardware acceleration (`cuda` if available, otherwise `cpu`). Fixing the seed ensures that random weight initialization, stratified train/test splitting, and mini-batch shuffling remain reproducible across runs, making the head-to-head model comparison scientifically valid.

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

In the executed notebook environment, PyTorch reported `PyTorch: 2.11.0+cpu | device: cpu`—meaning every convolution, batch normalization, and gradient update ran on CPU rather than GPU, a detail that strongly shapes observed wall-clock training times.

## Data Loading and Model-Specific Preprocessing Pipelines

### Streaming and Memory-Efficient Dataset Construction

Rather than downloading the entire multi-hundred-megabyte dataset to local disk at once, the notebook streams a capped subset of `max_rows = 4000` rows directly from an Amazon S3 bucket (`train.csv`) using `boto3` and `pandas.read_csv(..., nrows=max_rows, dtype=np.uint8)`. Reading raw pixel bytes as `np.uint8` ($1\text{ byte}$ per value rather than $8\text{-byte}$ `float64`) cuts RAM usage by $8\times$, and explicitly deleting the DataFrame followed by `gc.collect()` immediately reclaims intermediate memory.

Two deliberate data-engineering safeguards follow raw ingestion:
- **Single Global Label Encoding:** Fitting one `LabelEncoder` (`global_encoder`) across all $4{,}000$ loaded labels *before* splitting prevents label-index swapping between training and test sets (a subtle bug that occurs when separate encoders are fit independently on each split).
- **Stratified Train/Test Splitting:** Calling `train_test_split(..., test_size=1000, random_state=42, stratify=encoded_labels_all)` preserves identical class proportions across the $3{,}000$-image training split and the $1{,}000$-image test split. Remember from Section 2.3 that maintaining class balance is what makes raw **accuracy** a meaningful comparison metric here.

To feed these arrays cleanly into PyTorch `DataLoader` objects without pre-materializing giant float32 tensors in memory, the notebook defines a lightweight custom `CSVDataset(Dataset)` that stores raw `uint8` pixel rows and reshapes each image on the fly inside `__getitem__` to $(32, 32, 3)$ before applying transforms:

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

Why can we not feed the exact same preprocessed tensors into both models? Because a **pretrained backbone expects inputs drawn from the exact spatial resolution and statistical distribution it saw during pretraining**. Feeding $32 \times 32$ CIFAR-normalized tensors directly into an ImageNet-pretrained ResNet-18 would cause severe distribution mismatch and collapse its learned filters.

Therefore, the notebook constructs **two parallel `torchvision.transforms.Compose` pipelines** wrapping the exact same underlying `(X_train, y_train)` and `(X_test, y_test)` splits:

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
| **PIL Conversion** | `T.ToPILImage()` | `T.ToPILImage()` | Converts the $(32, 32, 3)$ `uint8` NumPy array into a PIL image compatible with vision transforms. |
| **Spatial Resizing** | None (remains $32 \times 32$) | `T.Resize((224, 224))` | Upscales CIFAR-10 images to match ImageNet's standard $224 \times 224$ input geometry required by ResNet-18. |
| **Tensor Conversion** | `T.ToTensor()` | `T.ToTensor()` | Scales pixel intensities from $[0, 255]$ to $[0.0, 1.0]$ and transposes channel layout from $(H, W, C)$ to PyTorch's $(C, H, W)$. |
| **Channel Normalization** | Mean $(0.4914, 0.4822, 0.4465)$, Std $(0.2470, 0.2435, 0.2616)$ | Mean $(0.485, 0.456, 0.406)$, Std $(0.229, 0.224, 0.225)$ | Standardizes each RGB channel to zero mean and unit variance using dataset-specific statistics (CIFAR-10 vs. ImageNet). |

> [!note] Why Channel Normalization Matters Before Layer 1
> Normalizing every input channel via $x' = \frac{x - \mu_c}{\sigma_c}$ centers raw pixel intensities around $0$ with comparable variance across red, green, and blue channels. For `SimpleCNN`, this keeps initial gradients well-conditioned; for `ResNet-18`, matching ImageNet's exact $(\mu_c, \sigma_c)$ ensures that the frozen early convolutional filters fire at the exact activation scale they were calibrated for during pretraining.

## Reusable PyTorch Training and Evaluation Engine

### Fair-Comparison Training Loop and Selective Optimization

To guarantee an apples-to-apples comparison between the from-scratch CNN and the pretrained ResNet-18, the notebook encapsulates training and evaluation in two reusable helper functions so both models share the exact same loss function, optimizer family, learning rate ($\text{lr} = 10^{-3}$), and epoch budget ($5$ epochs).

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

Look closely at four important engineering details inside `train_model`:
1. **`nn.CrossEntropyLoss()` Expects Raw Logits:** Connecting back to Section 2.2, neither model ends with an explicit `nn.Softmax()` layer. PyTorch's `CrossEntropyLoss` internally fuses `LogSoftmax` and negative log-likelihood (`NLLLoss`) in a single numerically stable step.
2. **Optional `params` Argument for Selective Optimization:** By passing `params=trainable` for ResNet-18 while defaulting to `model.parameters()` for `SimpleCNN`, the **Adam** optimizer only maintains momentum/variance state and applies weight updates to unfrozen parameters.
3. **`model.train()` Activation:** Calling `model.train()` at the start of every epoch ensures that **Dropout** randomly masks neurons and **Batch Normalisation** computes live mini-batch statistics (directly implementing the training-time regularisation behavior from Section 2.3).
4. **Sample-Weighted Epoch Loss:** Multiplying each batch's mean `loss.item()` by `images.size(0)` and dividing by the exact total sample count `n` prevents a smaller trailing mini-batch (e.g., the final $56$-image batch when $3{,}000$ is divided by $64$) from skewing the epoch average.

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

Here, two safeguards work together during testing:
- **`@torch.no_grad()`** disables PyTorch's autograd engine, avoiding computation-graph storage to cut memory usage and speed up forward inference.
- **`model.eval()`** flips regularisation layers into inference mode—disabling **Dropout** (reactivating the full scaled ensemble) and locking **Batch Normalisation** to its learned running mean and variance rather than noisy test-batch statistics.
- Taking `model(images).argmax(1)` selects the class index with the highest raw logit (which is identical to selecting the highest Softmax probability since Softmax is strictly monotonic) and computes percentage classification accuracy across the test set.

## Model 1: Compact VGG-Style CNN from Scratch

### Architectural Blueprint and Layer-by-Layer Dimensions

Our baseline model, `SimpleCNN`, follows a clean **VGG-style** design tailored to $32 \times 32 \times 3$ RGB inputs. It stacks **three convolutional blocks**, each containing **two** $3 \times 3$ convolutions with padding $p = 1$ and stride $s = 1$ followed by `BatchNorm2d`, `ReLU`, and a $2 \times 2$ `MaxPool2d(2)` layer.

Let us verify the spatial geometry using the output dimension formula from Section 2.1:
- Inside every `Conv2d(cin, cout, kernel_size=3, padding=1)` with stride $s = 1$:
  $$
  n_{\text{out}} = \left\lfloor \frac{n + 2p - f}{s} \right\rfloor + 1 = \left\lfloor \frac{n + 2(1) - 3}{1} \right\rfloor + 1 = n
  $$
  This is exact **same padding**—preserving spatial resolution across both convolutions while doubling channel depth ($3 \to 32 \to 64 \to 128$).
- At the end of each block, `MaxPool2d(2)` (window $f = 2$, stride $s = 2$) halves both height and width: $32 \times 32 \to 16 \times 16 \to 8 \times 8 \to 4 \times 4$, cutting spatial area by $4\times$ per stage while rapidly growing the receptive field (Section 2.1).
- Finally, `nn.Flatten()` unrolls the $128 \times 4 \times 4$ feature volume into a $2{,}048$-dimensional vector, feeding a **funnel-shaped classification head** ($2{,}048 \to 256 \to C$, Section 2.2) regularized with `Dropout(0.5)` (Section 2.3).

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

Notice a striking structural fact in that table: even in a compact CNN, the single dense layer `Linear(2048 → 256)` accounts for $524{,}544$ parameters—more than $64\%$ of the entire $10$-class model—echoing Section 2.1's warning about how parameter-heavy fully connected layers are compared to weight-sharing convolutions!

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

Notice how all three pillars from Sections 2.1–2.3 converge cleanly in these $20$ lines: **weight-sharing convolutions** and **max pooling** extract hierarchical features; **`BatchNorm2d`** stabilizes internal layer distributions after every convolution so Adam can converge cleanly at $\text{lr} = 10^{-3}$; and **`Dropout(0.5)`** guards the parameter-dense $2{,}048 \to 256$ hidden layer against neuron co-adaptation. `SimpleCNN` is trained using `batch_size=64` (`shuffle=True`) for training and `batch_size=128` (`shuffle=False`) for evaluation, with `num_workers=0` (single-process loading for simplicity).

## Model 2: Feature-Extraction Transfer Learning with ResNet-18

### Freezing the Pretrained Backbone and Replacing the Classification Head

Returning to the Transfer Learning Strategy Selection Matrix from Section 2.2: we have a **small target dataset** ($3{,}000$ training images) and **high visual similarity** to ImageNet (everyday natural photographs of vehicles and animals). The textbook prescription for this quadrant is **Feature Extraction**: freeze the entire pretrained convolutional backbone and train *only* a brand-new linear classification head.

In PyTorch's `torchvision.models`, **ResNet-18** ends with a **Global Average Pooling (GAP)** layer (Section 2.1) that compresses its deepest $512$-channel feature maps into a compact $512$-dimensional feature vector, followed by a single linear classifier `resnet.fc` (`Linear(512 → 1000)` for ImageNet). Adapting it takes just four lines of code:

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

Because newly instantiated PyTorch layers default to `requires_grad=True`, replacing `resnet.fc` after the freezing loop leaves **only** the new linear head trainable while locking all $\approx 11.18\text{M}$ pretrained convolutional parameters against gradient updates.

### Parameter Efficiency and Input Resolution Trade-Offs

Comparing the two models' training configurations highlights a subtle but crucial systems trade-off between **parameter count** and **forward-pass compute**:

| Configuration Setting | Model 1 (`SimpleCNN`) | Model 2 (`ResNet-18` Feature Extraction) |
| :--- | :--- | :--- |
| **Input Resolution** | $32 \times 32 \times 3$ | $224 \times 224 \times 3$ ($49\times$ more pixels per image) |
| **Training / Test Batch Size** | $64$ / $128$ | $64$ / $64$ (halved test batch to control memory footprint) |
| **Loss Function & Optimizer** | `CrossEntropyLoss` + `Adam` ($\text{lr} = 10^{-3}$) | `CrossEntropyLoss` + `Adam` ($\text{lr} = 10^{-3}$, head params only) |
| **Epochs** | $5$ | $5$ |
| **Trainable Parameters ($C = 10$ intended)** | $815{,}018$ | $5{,}130$ ($512 \times 10 + 10$ — **$159\times$ fewer!**) |
| **Trainable Parameters ($C = 256$ executed)** | $878{,}240$ | $131{,}328$ ($512 \times 256 + 256$ — **$6.7\times$ fewer!**) |

Even though ResNet-18 updates dramatically fewer weights during backpropagation (and requires no gradient computation through the frozen layers), every training batch must still execute a **forward pass** of $224 \times 224$ images through $18$ residual layers. On CPU-only hardware (`PyTorch 2.11.0+cpu`), that $49\times$ spatial upscaling makes each ResNet-18 epoch substantially slower in wall-clock seconds than `SimpleCNN` ($1{,}155\text{ s}$ vs. $63\text{ s}$), whereas on a GPU—or when caching frozen backbone features offline—feature extraction completes in seconds.

## Experimental Results, Diagnostic Analysis, and Key Takeaways

### Executed Notebook Outputs and Loss/Accuracy Visualizations

The table below records the **exact observed training losses, test accuracies, parameter counts, and wall-clock runtimes** produced when `Module_2_EL_.ipynb` was executed on CPU:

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

Section 3.6 of the notebook renders two Matplotlib diagnostic plots comparing these runs side by side:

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

Pause and look closely at those numbers like a seasoned ML engineer: why did **both** a well-built VGG-style CNN and a pretrained ResNet-18 start with a cross-entropy loss near $5.5$ and land around $5\%$ test accuracy instead of $50\%$–$80\%$?

The smoking gun sits right in the stdout of Cell 4:
`Detected 256 unique classes: [0, 1, 2, ..., 255]`

> [!warning] Real-World Data Engineering Pitfall: Silent Label-Column Misalignment
> In `load_s3_csv_subset`, the loader assumed the target class label lived in column `0` (`labels = df.iloc[:, 0].values`, `pixels = df.iloc[:, 1:].values`) while casting the entire CSV to `dtype=np.uint8`. Instead of reading $10$ CIFAR-10 class labels, `df.iloc[:, 0]` extracted an $8$-bit pixel intensity (or `uint8`-wrapped column) spanning all $256$ integer values $0$–$255$!
>
> Three quantitative fingerprints immediately confirm this bug:
> 1. **Initial Loss Scale:** For $C$ classes, uniform random predictions yield an expected initial cross-entropy loss of $\ln(C)$. For $10$ classes, $\ln(10) \approx 2.30$; for $256$ classes, $\ln(256) \approx 5.55$—matching Epoch 1's observed losses ($5.5191$ and $5.8286$) almost exactly!
> 2. **Inflated Head Parameter Counts:** Because `NUM_CLASSES = len(global_encoder.classes_)` dynamically wired the classifier heads to $256$ outputs, `ResNet-18`'s head jumped from $5{,}130$ parameters to $512 \times 256 + 256 = 131{,}328$, and `SimpleCNN` grew from $815{,}018$ to $878{,}240$.
> 3. **Overfitting to Pixel Noise:** ResNet-18's steeper training loss drop ($5.83 \to 3.98$) paired with stagnant $5.00\%$ test accuracy shows the $131\text{k}$-parameter linear head memorizing spurious correlations in $3{,}000$ training samples (~$12$ samples per pseudo-class) against meaningless pixel-value targets.
>
> **Lesson for practice:** Always inspect `df.head()`, verify `NUM_CLASSES == 10`, check label distributions, and sanity-check whether Epoch 1 loss matches $\ln(C)$ before trusting training runs!

### Expected CIFAR-10 Benchmark Comparison and Core Engineering Takeaways

When the CSV label column is properly aligned (so `NUM_CLASSES = 10` on a clean class-balanced CIFAR-10 subset, as summarized in Section 4 of the notebook), the expected performance gap cleanly validates the theory from Section 2.2:

| Approach (Clean $10$-Class CIFAR-10 Subset) | Trainable Parameters | Typical Test Accuracy Range | Behavioral Profile |
| :--- | :--- | :--- | :--- |
| **From-Scratch `SimpleCNN`** | $815{,}018$ | $\approx 50\%$–$65\%$ | Must learn all low-level and high-level filters from only a few thousand images; data-hungry and prone to under-representing rich visual variation. |
| **Frozen-Backbone `ResNet-18` (Transfer Learning)** | $5{,}130$ | $\approx 80\%$ or higher | Reuses universal ImageNet visual features and optimizes only a compact $512 \to 10$ linear head; converges rapidly with minimal overfitting. |

> [!summary] Four Core Takeaways from the Week 2 Experiential Learning Lab
> 1. **Transfer learning wins decisively in the low-data regime:** ImageNet-pretrained features transfer readily to natural-image tasks like CIFAR-10, letting a tiny linear classifier outperform a full custom CNN trained from zero.
> 2. **Fewer trainable parameters curb overfitting and speed convergence:** Freezing the convolutional backbone slashes trainable parameters by over two orders of magnitude ($5{,}130$ vs. $815{,}018$ for $10$ classes), focusing gradient updates strictly on class separation.
> 3. **Preprocessing must match the pretrained model:** Pretrained backbones like ResNet-18 require matching spatial resolution ($224 \times 224$) and ImageNet channel normalization (`IMAGENET_MEAN`, `IMAGENET_STD`); mismatched pipelines severely degrade accuracy.
> 4. **Always validate data schema and loss baselines early:** Checking `NUM_CLASSES`, inspecting raw column layout, and verifying that Epoch 1 cross-entropy loss approximates $\ln(C)$ catches silent pipeline bugs before wasting compute (such as $19+$ minutes of CPU training).

---

# Skeleton Index

## 2.1 CNN Architecture and Feature Extraction

### Why Standard Fully Connected Networks Fail on Images

**Destruction of Spatial Topology and Proximity**
- Explain why traditional fully connected networks must flatten raw input images and how this operation affects spatial topology, pixel proximity, and visual context.
- **Worked Example:** Consider feeding a modest $256 \times 256$ pixel image into a traditional fully connected neural network. Determine the length of the flattened spatial pixel vector and explain the immediate structural and parametric consequences of this representation.

**Parameter Explosion, Overfitting, and Computational Bottlenecks**
- Explain the three interconnected failures—parameter explosion, overfitting, and computational bottlenecks—that arise when connecting flattened image inputs (both grayscale and color) to fully connected hidden layers.

**The Location Problem (Lack of Translation Invariance)**
- Explain why standard fully connected networks suffer from the location problem when an object shifts position inside an image frame.

### Core Principles of Convolutional Neural Networks

**Local Receptive Fields and Weight Sharing**
- Explain the magnifying-glass analogy for convolutional filters and local receptive fields.
- Define weight sharing and explain how it resolves parameter explosion while enabling location-independent pattern detection.

**Spatial Hierarchy of Vision**
- Describe the spatial hierarchy of vision in CNNs, contrasting the types of features extracted by early, middle, and deep layers, and explain its biological inspiration and workload-division benefit.

**Translation Invariance**
- Define translation invariance in the context of CNNs and explain how weight sharing and pooling collaborate to achieve positional robustness.

### Convolutional Layers: Filters, Feature Maps, Stride, and Padding

**Filters (Kernels) and Depth Coverage**
- Define a convolutional filter (kernel) and describe the mathematical operation it performs at each spatial location.
- State the golden rule regarding filter depth across multi-channel input volumes.
- **Worked Example:** Suppose a convolutional layer applies a $5 \times 5$ spatial filter to a standard RGB color image (depth $3$). How many learnable weights make up a single filter block, and why is it not simply $25$?

**Activation Maps (Feature Maps) and Volume Stacking**
- Define an activation map (feature map), interpret high versus low activation values, and explain how applying a bank of multiple filters constructs a 3D output volume.
- Illustrate with the handwritten digit $9$ how distinct learned filters respond to different visual cues within the same input image.

**Stride and the Output Spatial Dimension Formula**
- Define stride and analyze the trade-off between a smaller stride and a larger stride in terms of spatial detail and computational cost.
- State the convolutional output spatial dimension formula for both unpadded and symmetrically padded inputs, and explain the role of every term in the expression.

**Padding: Valid vs. Same Padding**
- Explain the boundary problem that arises when sliding filters across an unpadded image.
- Define padding and compare valid padding versus same padding in terms of mechanism, output spatial dimensions, and appropriate use cases.

**The Core Convolutional Layer Pipeline**
- Trace the complete operational sequence inside a single convolutional layer from input volume to output volume, including the role of the non-linear activation function.
- **Worked Example:** A $32 \times 32 \times 3$ RGB color image is passed through a convolutional layer containing $6$ learnable filters, each of size $5 \times 5 \times 3$, using valid padding ($p = 0$) and a stride of $s = 1$. Compute the spatial dimensions of each individual activation map and the dimensions of the final stacked output volume.

### Pooling Layers and Hierarchical Feature Extraction

**Why Pooling Exists After Convolution**
- Explain the spatial limitation left behind by convolutional layers alone and state the four major advantages provided by pooling layers.

**Max Pooling**
- Define max pooling, state the intuitive question it asks of each local region, explain its effect on noise and peak signals, and name classic CNN architectures that use it by default.
- **Worked Example:** A single depth slice of a $4 \times 4$ feature map is downsampled using a $2 \times 2$ max pooling window with a stride of $s = 2$, dividing the grid into four non-overlapping $2 \times 2$ quadrants. The top-left quadrant contains $\{1, 1, 5, 6\}$, the top-right quadrant contains $\{2, 4, 7, 8\}$, the bottom-left quadrant has a maximum value of $3$, and the bottom-right quadrant has a maximum value of $4$. Determine the resulting downsampled feature map.

**Average Pooling and Global Average Pooling**
- Define average pooling and explain what visual properties it preserves compared to max pooling.
- Define Global Average Pooling (GAP), describe where it is placed in modern CNN architectures, and identify vision tasks where average pooling is particularly effective.
- **Worked Example:** Apply $2 \times 2$ average pooling with stride $s = 2$ to a $4 \times 4$ single-channel feature map whose four non-overlapping $2 \times 2$ quadrants contain the values: Top-left $\{2, 2, 9, 4\}$, Top-right $\{7, 3, 6, 1\}$, Bottom-left $\{8, 5, 3, 1\}$, and Bottom-right $\{2, 4, 2, 6\}$. Compute the exact $2 \times 2$ downsampled output matrix.

**Max Pooling vs. Average Pooling and Empirical Tuning**
- Compare max pooling and average pooling across core operation, preserved visual evidence, noise handling, and typical architectural placement.
- Explain how hyperparameters such as stride, padding mode, and pooling type are chosen in practice for a given image dataset.

**Downsampling, Receptive Field Growth, and the Full Extraction Pipeline**
- Explain how repeated convolution-activation-pooling blocks perform downsampling and drive receptive field growth from early layers to deep layers.

## 2.2 CNN Classification and Transfer Learning

### Flattening and the Classification Head

**Bridging 3D Spatial Maps to 1D Decision Vectors**
- Explain why a 3D feature map tensor cannot map directly to class labels and define the flattening layer.
- State the golden rule regarding information preservation during flattening, and contrast flattening after convolutional feature extraction against flattening raw input pixels.
- **Worked Example:** Suppose the final convolutional/pooling block of a production CNN outputs a 3D feature map tensor with height $H = 7$, width $W = 7$, and depth $D = 512$ channels. Determine the exact dimension of the 1D vector produced by the flattening layer.

**Fully Connected (Dense) Layers as the Global Reasoning Stage**
- Explain the role of fully connected layers as the classification head ("eyes versus brain" analogy) and describe how global connectivity enables combining disparate visual clues across an image.

**Mathematical Operations, Funnel Architecture, and Softmax**
- Write the governing mathematical equation of a fully connected layer and state the activation function used in hidden layers and its purpose.
- Explain the funnel-shaped neuron count design strategy in a classification head.
- Explain the function of the final Softmax layer in producing classification verdicts.

### Transfer Learning and Fine-Tuning

**Why Training Deep Vision Models from Scratch Is Prohibitively Expensive**
- List the major bottlenecks of training deep vision networks from scratch and explain the human-learning analogy motivating pre-trained models.

**Core Mechanics of Transfer Learning (Source to Target Domain)**
- Define transfer learning in terms of source domain and target domain.
- Explain how a pre-trained CNN is split into functional blocks during transfer learning, what freezing weights means, and how the classification head is adapted.

**Feature Extraction vs. Fine-Tuning**
- Compare feature extraction and fine-tuning in terms of frozen versus unfrozen layers, computational cost, overfitting risk, and adaptation precision.
- Explain the critical learning-rate requirement during fine-tuning and why violating it harms performance.

**Strategy Selection Matrix (Dataset Size vs. Task Similarity)**
- Determine the recommended transfer learning strategy for each of the four combinations of target dataset size (small vs. large) and task similarity to the pre-trained dataset (high vs. low).

**Practical Industry Considerations and Beyond Vision**
- Explain what practitioners should validate before adopting a pre-trained model and identify non-vision domains where transfer learning is also widely applied.

## 2.3 CNN Evaluation Metrics and Regularisation

### Evaluation Metrics for Classification

**The Confusion Matrix**
- Construct a binary confusion matrix and define all four quadrants—True Positive, True Negative, False Positive, and False Negative—including which quadrants correspond to Type I and Type II errors.
- Explain how confusion matrices extend to diagnose errors in multiclass image classification.

**Accuracy and the Imbalanced Dataset Trap**
- Define accuracy, state its formula, and explain the exact data condition required for accuracy to be reliable.
- Explain why accuracy becomes misleading under class imbalance in both binary and multiclass image datasets.
- **Worked Example:** Suppose you are evaluating a binary classifier on a transaction dataset where genuine fraud is rare, occurring in only $1\%$ of all transactions (with the remaining $99\%$ being legitimate). A lazy, broken model ignores all input features and predicts "no fraud" (Negative) for every single transaction. Evaluate this model's accuracy and explain why it is misleading.

**Precision: Preventing Costly False Alarms**
- Define precision, state its formula and the intuitive question it answers, and identify real-world scenarios where precision is the critical priority.

**Recall: Maximizing Detection Completeness**
- Define recall, state its formula and the intuitive question it answers, and identify high-stakes domains where recall is mandatory.

**The $F_1$ Score: Balancing Precision and Recall**
- Explain the mathematical trade-off between precision and recall.
- Define the $F_1$ score, state its formula, and explain why its specific form of averaging prevents a strong score in one metric from masking failure in the other.
- **Worked Example:** Suppose a classifier achieves a perfect $\text{Precision} = 100\%$ ($1.0$) but a completely broken $\text{Recall} = 0\%$ ($0.0$). Compare the standard arithmetic average of precision and recall against the $F_1$ score, and explain what this contrast reveals.

**Metric Selection in Practice and ROC Curves**
- Compare accuracy, precision, recall, and the $F_1$ score in terms of focus, penalized error type, and target domains.
- Explain what an ROC curve combines and how ROC analysis compares in practical utility to precision, recall, and $F_1$ for imbalanced medical image classification.

### Regularisation Techniques for Deep CNNs

**The Overfitting Trap and the Goal of Regularisation**
- Explain why high-capacity deep networks fall into the overfitting trap, state the diagnostic signature of overfitting, and articulate the true objective of regularisation.

**Dropout: Breaking Neuron Co-Adaptation**
- Define neuron co-adaptation and explain how dropout breaks it during training via stochastic deactivation.
- Explain how dropout behaves during inference (test time), including weight scaling and the ensemble interpretation.
- Discuss practical considerations for selecting the dropout rate.

**Batch Normalisation: Stabilising Internal Dynamics**
- Define internal covariate shift and explain why it hinders training in deep networks.
- Trace the four-step Batch Normalisation pipeline, distinguish between its learnable and non-learnable parameters, and explain why the learnable parameters are necessary.
- Analyze the effects of Batch Normalisation on learning rates, convergence speed, and regularisation.

**Data Augmentation: Expanding Datasets While Preserving Label Integrity**
- Define data augmentation and distinguish between geometric transformations and pixel-level (photometric) transformations in terms of what invariances each builds.
- State the label-integrity rule for domain-tailored data augmentation and illustrate when a specific transformation is valid versus label-corrupting.

**Putting It Together: Regularisation and Practical CNN Implementation**
- Describe how architectural blocks, regularisation methods, evaluation metrics, and practical dataset subsetting fit together when prototyping a CNN classifier on a benchmark dataset such as CIFAR-10.

## 2.4 Experiential Learning: From-Scratch CNN vs. Transfer Learning on CIFAR-10

### Problem Framing and Experimental Design

**Why Compare From-Scratch Training Against Transfer Learning in a Low-Data Regime**
- Describe the CIFAR-10 benchmark (dataset size, image resolution, channels, and class structure) and explain why deliberately training on a class-balanced subset creates an informative comparison between from-scratch CNN training and transfer learning.
- List the five core experimental objectives of the Week 2 experiential learning lab.

**Experimental Setup and Reproducibility**
- Identify every random number generator that should be seeded at the start of a PyTorch vision experiment and explain why reproducibility and dynamic device selection are essential for a valid head-to-head comparison.

### Data Loading and Model-Specific Preprocessing Pipelines

**Streaming and Memory-Efficient Dataset Construction**
- Explain the memory-optimization techniques used when streaming an image CSV subset from cloud storage (data type choice, explicit garbage collection, and on-the-fly reshaping inside a custom PyTorch `Dataset`).
- Explain why a single global label encoder must be fit *before* train/test splitting and why stratified splitting is essential when evaluating models with overall accuracy.

**Parallel Preprocessing Pipelines: Native CIFAR-10 vs. Pretrained ResNet-18**
- Explain why a from-scratch CIFAR-10 CNN and an ImageNet-pretrained ResNet-18 require separate `torchvision.transforms` pipelines over the exact same underlying data splits.
- Compare the two preprocessing pipelines across PIL conversion, spatial resizing, tensor scaling/layout transposition, and per-channel RGB normalization, and explain why channel normalization matters before the first convolutional layer.

### Reusable PyTorch Training and Evaluation Engine

**Fair-Comparison Training Loop and Selective Optimization**
- Explain how designing a shared training helper function ensures a fair experimental comparison, and justify the role of four key PyTorch implementation details: raw logits with `CrossEntropyLoss`, passing an optional `params` argument to the optimizer, invoking `model.train()`, and computing sample-weighted epoch loss.

**Inference Mode and Accuracy Evaluation**
- Explain the distinct roles of `@torch.no_grad()` and `model.eval()` during test-set evaluation, and explain why selecting the predicted class via `argmax` over raw logits is mathematically equivalent to taking `argmax` after Softmax.

### Model 1: Compact VGG-Style CNN from Scratch

**Architectural Blueprint and Layer-by-Layer Dimensions**
- Specify the layer structure of each convolutional block in the compact VGG-style `SimpleCNN` and derive how kernel size, padding, stride, and max pooling govern spatial resolution and channel depth from the input image down to the flattened feature vector.
- Trace the exact output tensor dimensions and parameter counts across every stage of `SimpleCNN`, and analyze how parameters are distributed between the convolutional backbone and the fully connected classification head.

**Implementation and Regularisation Mechanics**
- Write the PyTorch `nn.Module` architecture for `SimpleCNN` and explain how its convolutional blocks, batch normalization layers, funnel dense head, and dropout layer operationalize the concepts from Sections 2.1–2.3.

### Model 2: Feature-Extraction Transfer Learning with ResNet-18

**Freezing the Pretrained Backbone and Replacing the Classification Head**
- Justify why feature extraction (rather than full fine-tuning or training from scratch) is the recommended transfer learning strategy for a small CIFAR-10 subset using an ImageNet-pretrained model.
- Describe the exact PyTorch steps required to load pretrained ResNet-18, freeze its backbone weights, inspect the pooled feature dimension, replace its final linear classifier head, and pass only trainable parameters to the optimizer.

**Parameter Efficiency and Input Resolution Trade-Offs**
- Compare `SimpleCNN` and frozen-backbone `ResNet-18` across input resolution, batch sizes, trainable parameter count, and CPU wall-clock runtime, explaining why a model with drastically fewer trainable parameters can still take much longer per epoch on CPU hardware.

### Experimental Results, Diagnostic Analysis, and Key Takeaways

**Executed Notebook Outputs and Loss/Accuracy Visualizations**
- Describe the two diagnostic plots generated to compare the two models and explain what contrasting patterns in training loss curves versus test accuracy bars reveal about model optimization and generalization.

**Diagnosing the Label-Column Misalignment in the S3 Run**
- Diagnose how a CSV column-indexing and data-type mismatch during data loading can silently corrupt supervised classification targets, and identify the three quantitative fingerprints (initial cross-entropy loss baseline relative to class count $C$, classifier head parameter count, and train-loss vs. test-accuracy divergence) that expose such a bug.
- State the sanity checks a practitioner should run before committing compute to a full training loop.

**Expected CIFAR-10 Benchmark Comparison and Core Engineering Takeaways**
- Contrast the expected performance profile of a from-scratch `SimpleCNN` against frozen-backbone `ResNet-18` transfer learning on a properly aligned $10$-class CIFAR-10 subset.
- Synthesize the four core engineering takeaways of the Week 2 lab regarding low-data regimes, parameter efficiency, preprocessing alignment, and early data-pipeline validation.
