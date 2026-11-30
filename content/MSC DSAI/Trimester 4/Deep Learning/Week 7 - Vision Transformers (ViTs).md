# 7.1 Introduction to Vision Transformers and Their Architecture

## From CNNs to Vision Transformers

For nearly a decade, Convolutional Neural Networks (CNNs) were the undisputed workhorses of computer vision. Yet over the past few years, the same Transformer architecture that reshaped Natural Language Processing (NLP) has fundamentally transformed how neural networks perceive images. To understand *why* Vision Transformers (ViTs) emerged—and why they did not simply make CNNs obsolete overnight—we first need to look closely at what made CNNs so effective and where their design starts to hit a ceiling.

### The CNN Era: Localized Feature Extraction

Convolutional networks process images by scanning them locally and building representations from the bottom up, moving progressively from raw pixels to edges, textures, object parts, and finally semantic concepts. Three architectural pillars define this paradigm:

1. **Sliding Kernels:** Small, learned filters slide across the spatial grid of the image, detecting localized patterns such as edges, textures, and color gradients.
2. **Strong Inductive Bias:** CNNs bake **spatial locality** (nearby pixels belong together) and **translation invariance/equivariance** (a pattern matters regardless of where it sits in the frame) directly into their wiring. Because the network does not have to rediscover these geometric facts from scratch, CNNs are remarkably efficient on small and mid-sized datasets.
3. **Pooling:** Progressively downsampling spatial feature maps reduces computational cost while preserving the strongest, most dominant activations as features move deeper into the network.

This local-to-global hierarchy works wonderfully when data is modest. So why did researchers look for an alternative?

### Three Motivations for Moving Beyond CNNs

The shift from convolutions to attention in vision was pushed forward by three converging forces:

1. **The Limited Receptive Field:** Because convolutional kernels are spatially small and fixed, a single layer only sees a tiny neighborhood of pixels. Capturing **long-range dependencies** across distant parts of an image—say, relating the left and right sides of a high-resolution scene—requires stacking many convolutional layers on top of one another. Stacking deep layers is computationally expensive and still produces an imperfect approximation of true global interaction.
2. **The NLP Catalyst (and Multimodal Unification):** Transformers in NLP demonstrated that global self-attention learns richer, more flexible relationships than rigid local operations. Beyond pure image accuracy, CNNs are not natively designed to understand language. When real-world tasks pair images with textual descriptions (for example, matching visual scenes with captions or text prompts), extending the Transformer architecture from text to vision allows both modalities to operate within a unified embedding-and-attention framework.
3. **The Scaling Advantage:** When trained on massive datasets exceeding $100\text{M}$ images, Vision Transformers consistently outperform CNNs. At this scale, a CNN's hard-coded spatial priors actually become a constraint, whereas a ViT's lack of rigid architectural assumptions turns into a major advantage—allowing the model to discover richer visual relationships directly from data.

### The Patch-Based Revolution and the Hybrid Horizon

How do you feed a two-dimensional grid of pixels into a Transformer built for one-dimensional sequences of words? Treating every single pixel as a token quickly explodes computationally, so ViT takes a simpler, more elegant route—splitting the image into patches and turning those patches into tokens in four steps:

1. **Partition:** Divide the image into a regular grid of non-overlapping $16 \times 16$ pixel patches (producing $196$ patches for a standard $224 \times 224$ image).
2. **Embed:** Flatten each patch into a one-dimensional vector and project it linearly into a fixed-dimension embedding space.
3. **Encode Position:** Add learnable positional encodings so the model knows where in the image each patch originated.
4. **Attend Globally:** Apply self-attention so every patch communicates simultaneously with every other patch, with no spatial distance limit.

It is worth pausing right away to note that neither pure CNNs nor pure ViTs dominate every regime. As we will explore in depth later, the field has entered a **hybrid era** exemplified by architectures such as the **Swin Transformer**, which combine local windowed attention and hierarchical feature maps to recover CNN-like efficiency while preserving Transformer flexibility. Increasingly, modern vision models are converging toward **adaptive receptive fields**—neither strictly local nor uniformly global.

## ViT Architecture: From Pixels to Class Predictions

Introduced by Dosovitskiy et al. (2020) in *"An Image is Worth $16 \times 16$ Words: Transformers for Image Recognition at Scale"*, the Vision Transformer replaces convolutional feature extraction entirely with a clean, scalable Transformer encoder. The key insight is that **everything inside the Transformer encoder remains essentially identical to NLP**—the decisive architectural bridge happens right at the input, where a 2D image is transformed into a 1D sequence of numerical embeddings.

### Patch Embedding: Bridging 2D Images and 1D Sequences

Standard Transformers expect a one-dimensional sequence of token vectors, whereas an image is a three-dimensional tensor of shape $(C, H, W)$ representing channels $C$, height $H$, and width $W$. **Patch embedding** bridges this dimensional gap.

> [!abstract] Definition: Patch Embedding
> Given an input image $\mathbf{X} \in \mathbb{R}^{C \times H \times W}$ and a fixed patch size $P$ such that $P$ divides both $H$ and $W$, **patch embedding** partitions $\mathbf{X}$ into
> $$
> N = \frac{H \cdot W}{P^2}
> $$
> non-overlapping patches $\mathbf{x}_p^i \in \mathbb{R}^{P^2 \cdot C}$ for $i = 1, \dots, N$, flattens each patch into a $1\text{D}$ vector, and maps it linearly into a $D$-dimensional latent space via a learnable projection matrix $\mathbf{E} \in \mathbb{R}^{(P^2 \cdot C) \times D}$:
> $$
> \mathbf{e}_i = \mathbf{x}_p^i \mathbf{E} \in \mathbb{R}^{D}, \qquad i = 1, \dots, N.
> $$

In plain language, rather than asking the Transformer to look at raw pixels one by one, we slice the picture into a neat grid of small tiles—each tile being a collection of pixels—unroll each tile into a flat vector, and project it into an embedding vector of size $D$ (for instance, $D = 768$ in ViT-Base). Notice an important engineering requirement: the image dimensions $H$ and $W$ must be **evenly divisible** by the patch size $P$ so the grid partitions cleanly. While standard ViT uses disjoint, non-overlapping patches, specialized variants occasionally introduce slight overlap between adjacent patches to capture boundary continuity explicitly.

> [!example] Example: Computing Patch Count and Sequence Dimensions for ViT-Base
> Consider a standard RGB image of resolution $224 \times 224$ ($H = 224$, $W = 224$, $C = 3$) fed into a Vision Transformer with patch size $P = 16$ and embedding dimension $D = 768$.
>
> 1. Verify that the image can be partitioned cleanly into $16 \times 16$ patches, and compute the total number of patches $N$.
> 2. Determine the dimension of each flattened raw patch vector before linear projection.
> 3. Determine the shape of the token sequence matrix immediately after linear projection, and again after prepending the `[CLS]` token.

**Solution:**

First, we check divisibility along both spatial axes:

$$
\frac{H}{P} = \frac{224}{16} = 14, \qquad \frac{W}{P} = \frac{224}{16} = 14.
$$

Because both quotients are integers, the image splits cleanly into a $14 \times 14$ grid of patches. Multiplying the grid dimensions gives the total number of patch tokens:

$$
N = \frac{H \cdot W}{P^2} = 14 \times 14 = 196.
$$

Next, each $16 \times 16$ patch spans all $C = 3$ RGB color channels, so flattening a single patch yields a $1\text{D}$ vector of length:

$$
P^2 \cdot C = 16 \times 16 \times 3 = 768.
$$

The linear projection $\mathbf{E} \in \mathbb{R}^{768 \times 768}$ maps each flattened patch into the $D = 768$-dimensional embedding space, forming a patch token matrix of shape $(196, 768)$. Finally, prepending the single learnable `[CLS]` token increases the sequence length by $1$, yielding an input sequence matrix of shape $(197, 768)$ for the Transformer encoder. $\blacksquare$

### The Learnable `[CLS]` Token: Global Image Representation

Once we have $N$ patch embeddings, a natural question arises: *how do we turn $N$ separate patch representations into a single prediction for the entire image?* Unlike CNNs, which typically end with global spatial average pooling, standard Transformer encoders output one updated hidden vector per input token and have no built-in image-level summary mechanism.

> [!abstract] Definition: Class (`[CLS]`) Token
> The **`[CLS]` token** is a single learnable embedding vector $\mathbf{x}_{\text{class}} \in \mathbb{R}^{D}$ prepended to the sequence of $N$ patch embeddings prior to entering the Transformer encoder, creating a total sequence length of $N + 1$. Its final encoder output state serves as the aggregated global image representation passed to the classification head.

Think of the `[CLS]` token as a dedicated "summary collector" traveling through the network alongside the image patches. At the beginning of training, it is just a learnable parameter vector. Layer by layer, through multi-head self-attention, it learns to attend to the most informative patches across the entire image and absorb global scene context. By the final encoder block, its hidden state acts as the learned summary of the full picture, ready to be mapped directly to class scores.

### Position Embeddings: Injecting Spatial Structure

There is still one glaring problem with our token sequence. Self-attention compares every token against every other token purely through dot products—it has no built-in notion of order or 2D geometry. In other words, self-attention is **permutation-invariant**: it treats the input tokens as an unordered bag of patches. Without explicit spatial cues, the model would have no way to tell whether patch $1$ came from the top-left corner or patch $196$ came from the bottom-right corner—shuffling the patches like puzzle pieces would produce the exact same attention interactions.

> [!abstract] Definition: Learnable 1D Position Embeddings
> **Position embeddings** are a learnable matrix $\mathbf{E}_{\text{pos}} \in \mathbb{R}^{(N+1) \times D}$ added element-wise to the concatenated `[CLS]` and patch token embeddings to inject spatial structure into the permutation-invariant Transformer:
> $$
> \mathbf{z}_0 = \left[\mathbf{x}_{\text{class}};\; \mathbf{x}_p^1 \mathbf{E};\; \mathbf{x}_p^2 \mathbf{E};\; \dots;\; \mathbf{x}_p^N \mathbf{E}\right] + \mathbf{E}_{\text{pos}} \in \mathbb{R}^{(N+1) \times D}.
> $$

Crucially, ViT does not rely on hand-crafted geometric formulas here; $\mathbf{E}_{\text{pos}}$ is **learned end-to-end during training**. That way, the model discovers for itself which spatial relationships (adjacency, rows, columns, relative layout) matter most for visual recognition.

> [!note] Clarifying Patch Flattening and Token Interaction
> A common misconception is that ViT treats individual pixels as tokens or scans separately along the $x$- and $y$-axes. In reality, each token represents a full $P \times P$ **patch** of pixels flattened from 2D into a 1D embedding vector. Once flattened and augmented with $\mathbf{E}_{\text{pos}}$, the sequence enters standard Transformer self-attention, where every patch token can interact simultaneously with every other patch token in a single global operation.

### The Complete ViT Technical Pipeline

Putting all the pieces together yields a remarkably clean end-to-end pipeline from raw pixels to class probabilities (such as *bird*, *ball*, or *car*):

1. **Patchify & Flatten:** Split the input image $\mathbf{X} \in \mathbb{R}^{C \times H \times W}$ into $N = HW / P^2$ non-overlapping $P \times P$ patches and flatten each patch.
2. **Linear Projection:** Project each flattened patch into dimension $D$ using the learnable projection $\mathbf{E}$.
3. **Prepend `[CLS]` & Add Position Embeddings:** Concatenate $\mathbf{x}_{\text{class}}$ at position $0$ and add learnable 1D position embeddings $\mathbf{E}_{\text{pos}}$ element-wise to form $\mathbf{z}_0 \in \mathbb{R}^{(N+1) \times D}$.
4. **Transformer Encoder Stack:** Pass $\mathbf{z}_0$ through $L$ identical Transformer encoder blocks. Inside each block $\ell \in \{1, \dots, L\}$, tokens pass through **Layer Normalization ($\operatorname{LN}$)**, **Multi-Head Self-Attention ($\operatorname{MHSA}$)**, and a position-wise **MLP (Feed-Forward Network)**, with **residual connections** linking each stage:
   $$
   \begin{aligned}
   \mathbf{z}'_\ell &= \operatorname{MHSA}(\operatorname{LN}(\mathbf{z}_{\ell-1})) + \mathbf{z}_{\ell-1}, \\
   \mathbf{z}_\ell &= \operatorname{MLP}(\operatorname{LN}(\mathbf{z}'_\ell)) + \mathbf{z}'_\ell.
   \end{aligned}
   $$
5. **MLP Classification Head:** Extract the final hidden state of the `[CLS]` token, $\mathbf{z}_L^0$, pass it through Layer Normalization and an MLP classification head, and output class probabilities (e.g., via Softmax).

Notice how clean the division of labor is: once the image has been converted into numerical embeddings, the rest of the network uses the exact same machinery as a standard Transformer—multi-head attention, feed-forward layers, standard activation functions (such as ReLU, Leaky ReLU, Sigmoid, Tanh, or Softmax at the output), and standard neural loss functions optimized via backpropagation.

> [!summary] Key Takeaways from Section 7.1
> - **CNNs vs. ViTs at a Glance:** CNNs excel with limited data thanks to baked-in spatial locality and translation invariance, whereas ViTs trade away hard-coded priors for global self-attention that scales superiorly beyond $100\text{M}$ images.
> - **Patch Embedding:** Splitting images into $P \times P$ patches, flattening them, and linearly projecting them into $D$-dimensional vectors converts 2D images into 1D Transformer token sequences.
> - **`[CLS]` Token & Position Embeddings:** The learnable `[CLS]` token aggregates a global image summary for classification, while learnable 1D position embeddings overcome self-attention's permutation invariance.
> - **End-to-End Simplicity & Hybrid Future:** After patch tokenization, ViT relies purely on standard Transformer encoder blocks (LayerNorm, MHSA, MLP, residuals), while modern hybrid architectures like Swin merge local efficiency with global modeling.

---

# 7.2 Self-Attention and Training Vision Transformers

## Self-Attention for Images

Now that we know how an image enters a Vision Transformer as a sequence of patch tokens, let us look inside the engine that powers it: **visual self-attention**. How do image patches actually "talk" to each other, why does that conversation become prohibitively expensive at high resolutions, and how do modern attention schemes tame that cost?

### The Query–Key–Value ($\mathbf{Q}, \mathbf{K}, \mathbf{V}$) Mechanism for Visual Tokens

In NLP, self-attention lets every word in a sentence dynamically attend to every other word. In vision, the exact same mechanism lets every image patch dynamically interact with every other patch, transforming static pixel blocks into context-aware representations. Each token projects into three distinct roles:

> [!abstract] Definition: Visual Self-Attention ($\mathbf{Q}, \mathbf{K}, \mathbf{V}$)
> For a sequence of $N$ patch token embeddings linearly projected into **Queries** $\mathbf{Q}$, **Keys** $\mathbf{K}$, and **Values** $\mathbf{V}$ (with key dimension $d_k$), scaled dot-product self-attention computes context-aware token representations as
> $$
> \operatorname{Attention}(\mathbf{Q}, \mathbf{K}, \mathbf{V}) = \operatorname{softmax}\!\left(\frac{\mathbf{Q}\mathbf{K}^\top}{\sqrt{d_k}}\right)\mathbf{V},
> $$
> where:
> - **Query ($\mathbf{Q}$):** Represents *what this patch is looking for* in other patches.
> - **Key ($\mathbf{K}$):** Represents *what this patch offers* to match incoming queries.
> - **Value ($\mathbf{V}$):** Holds the *actual visual information* to be extracted and aggregated.

Tracing the data flow makes the intuition concrete: first, we compute pairwise similarity scores between every patch's query and every other patch's key ($\mathbf{Q}\mathbf{K}^\top / \sqrt{d_k}$); second, we apply **Softmax** so the scores form normalized attention weights; third, we multiply those weights by the value vectors $\mathbf{V}$; and fourth, we sum them to produce an output vector enriched with global context.

> [!note] How Self-Attention Handles Localized Blur and Noise
> Because multi-head self-attention dynamically computes importance weights across patches, ViTs naturally focus on semantically informative regions while down-weighting blank whitespace or localized quality defects (such as a slightly blurred patch). However, this built-in resilience has limits: if an entire image is severely corrupted or unreadable, the classic "garbage in, garbage out" principle still applies to both CNNs and ViTs.

### The Global Attention Bottleneck: Quadratic Complexity

Global self-attention is wonderfully expressive—every patch can talk directly to every other patch in a single hop. Unfortunately, that expressiveness comes with a steep computational price tag.

Because every one of the $N$ tokens computes a similarity score with all $N$ tokens, the attention weight matrix has dimensions $N \times N$. Both memory usage and compute cost therefore scale quadratically as $\mathcal{O}(N^2)$. Doubling the token count $N$ quadruples the compute; even more dramatically, doubling an image's height and width quadruples $N$, which increases attention cost by a factor of $16$.

> [!warning] The High-Resolution Bottleneck
> Quadratic $\mathcal{O}(N^2)$ attention complexity severely restricts real-time inference on high-resolution imagery. Domains requiring fine-grained spatial detail—such as **medical imaging** and **satellite analysis**—cannot easily afford full global attention over tens or hundreds of thousands of tokens.

> [!example] Example: Quantifying the Quadratic Attention Bottleneck at High Resolution
> Consider a high-resolution $512 \times 512$ image.
>
> 1. If every individual pixel were treated directly as a token, how many tokens $N_{\text{pix}}$ would be created, and how many entries would the resulting global attention matrix contain?
> 2. If the same $512 \times 512$ image is instead tokenized into non-overlapping $16 \times 16$ patches, how many patch tokens $N_{\text{patch}}$ are created, and how many entries are in its global attention matrix?
> 3. Compare the two scales and explain the practical consequence for high-resolution deployment.

**Solution:**

1. Treating each pixel of a $512 \times 512$ image as a separate token gives
   $$
   N_{\text{pix}} = 512 \times 512 = 262{,}144 \text{ tokens}.
   $$
   A full global attention matrix over $N_{\text{pix}}$ tokens therefore contains
   $$
   N_{\text{pix}}^2 = (262{,}144)^2 = 68{,}719{,}476{,}736 \approx 6.87 \times 10^{10} \text{ entries},
   $$
   which is vastly too large for real-time inference or standard GPU memory.
2. Using $16 \times 16$ patches reduces the token count by a factor of $16^2 = 256$:
   $$
   N_{\text{patch}} = \frac{512 \times 512}{16^2} = 32 \times 32 = 1{,}024 \text{ tokens}.
   $$
   Its global attention matrix contains
   $$
   N_{\text{patch}}^2 = (1{,}024)^2 = 1{,}048{,}576 \approx 1.05 \times 10^{6} \text{ entries}.
   $$
3. Patchification reduces the attention matrix size by a factor of $256^2 = 65{,}536$, making standard resolutions tractable. Yet even with patches, scaling further to ultra-high-resolution medical scans or satellite tiles still causes $\mathcal{O}(N^2)$ growth to blow up, motivating sub-quadratic local and windowed attention mechanisms. $\blacksquare$

### Exploiting Spatial Regularity: Foveal Vision and Window-Based Attention

Why waste compute comparing every single patch to every distant corner at every layer when natural images have strong **local spatial structure**? Adjacent pixels and neighboring patches naturally share texture, color, and semantic content—locality is a powerful inductive bias.

A helpful intuition comes from **human foveal vision**. Humans do not process an entire visual scene at full acuity all at once; instead, we assemble scene understanding through directed local glimpses across meaningful regions. **Window-based self-attention** mirrors this strategy mathematically:

1. **Partition** the spatial token grid into fixed-size, non-overlapping local windows.
2. **Compute Window Self-Attention** independently within each window's local patch set.
3. **Merge Window Outputs** to preserve spatial coherence across the image.

Because each window has a fixed, constant number of tokens, computing attention inside one window costs a constant amount of work. Total cost therefore scales **linearly** with the number of tokens—dropping complexity from $\mathcal{O}(N^2)$ down to $\mathcal{O}(N)$ and making high-resolution imagery computationally tractable.

### Advanced Efficient Attention: Shifted Windows and Neighborhood Attention

Restricting attention to fixed non-overlapping windows solves the quadratic bottleneck, *but introduces a new catch*: tokens in separate windows can never communicate with one another! Two elegant techniques restore cross-region connectivity without surrendering linear efficiency:

- **Shifted Windows (as in Swin Transformer):** In alternating layers, the window grid undergoes a cyclic boundary shift by half a window stride. Patches that sat in separate windows during layer $\ell$ now share a window in layer $\ell + 1$, forging cross-window connections every other layer so global context accumulates across depth without ever running full $\mathcal{O}(N^2)$ attention.
- **Neighborhood Attention (as in NAT):** Rather than partitioning the image into fixed box windows, each individual token attends to a fixed-size local neighborhood centered directly around itself. This preserves translation-friendly spatial locality and maintains a constant receptive field size per token while keeping computation linear and scalable for deep visual architectures.

| Attention Pattern | Receptive Field (Single Layer) | Complexity w.r.t. $N$ | Cross-Region Communication | Primary Strength |
| :--- | :--- | :--- | :--- | :--- |
| **Global Self-Attention (ViT)** | Entire image | $\mathcal{O}(N^2)$ | Direct all-to-all in every layer | Maximum global flexibility at moderate resolution |
| **Local Window Attention** | Fixed non-overlapping window | $\mathcal{O}(N)$ | None across window boundaries | Fast linear scaling on high-resolution inputs |
| **Shifted Window Attention (Swin)** | Local window (shifted alternately) | $\mathcal{O}(N)$ | Cyclic cross-window links every other layer | Linear cost with progressive global receptive field |
| **Neighborhood Attention (NAT)** | Fixed token-centered neighborhood | $\mathcal{O}(N)$ | Overlapping neighborhoods across tokens/layers | Preserves strict spatial locality & constant receptive field |

## Training Vision Transformers

Understanding ViT's architecture is only half the story. In practice, training a Vision Transformer from scratch behaves very differently from training a ResNet—if you feed a vanilla ViT a small dataset with basic training settings, it will often underperform a CNN dramatically. Let us unpack *why* ViTs are so data-hungry and which pretraining, augmentation, and regularization recipes unlock their full potential.

### The Data-Hungry Reality and Scaling Laws

Because ViTs discard convolutional inductive biases (spatial locality and translation equivariance), they start as a blank slate with respect to 2D image geometry. They have to learn from raw experience what neighboring pixels mean, how shapes compose, and how objects remain invariant to shifts.

As a result, building generic, transferable visual representations from scratch requires massive pretraining datasets—most famously **ImageNet-21K** ($14\text{M}$ images) or **JFT-300M** ($300\text{M}$ images). Happily, ViTs obey a reliable **scaling law**: when model parameters and training data volume grow together, performance improves predictably rather than saturating early.

Broadly, large-scale pretraining follows two paradigms:

- **Supervised Pretraining (Large Labels):** Training on massive labeled corpora like ImageNet-21K or JFT-300M yields top-tier accuracy, but collecting millions of human annotations and paying the compute bill is costly.
- **Self-Supervised Pretraining (Scarce Labels):** When annotations are scarce or expensive, self-supervised objectives such as **masked autoencoding** learn rich, transferable representations directly from unlabeled images by reconstructing missing patches.

### Pretraining Strategies for Efficiency

Not every research group or engineering team has JFT-300M and a warehouse of accelerators. Three high-leverage pretraining strategies make ViTs dramatically more efficient:

1. **Masked Autoencoding (MAE):** Randomly mask out a very high fraction—up to $75\%$—of an image's patches, and train the model to reconstruct the missing regions from the visible $25\%$. Because so little of the picture remains visible, the model cannot cheat using superficial local texture interpolation; it is forced to learn holistic, global visual structure without any manual labels.
2. **Knowledge Distillation:** Compress a high-capacity teacher model (for example, **DeiT-III**) into a compact, fast student model (such as **TinyViT**). The student mimics the teacher's predictive behavior, preserving strong accuracy at a fraction of the computational and memory budget.
3. **Resolution Curriculum:** Rather than paying full high-resolution compute costs throughout pretraining, pretrain first at a lower resolution (such as $192 \times 192$) and then fine-tune at the target higher resolution (such as $224 \times 224$). This simple curriculum meaningfully cuts memory consumption and accelerates convergence.

### Data Augmentation: Pushing ViTs Toward Shape Over Color

Data augmentation plays a dual role when training ViTs. First, when training data is limited, geometric and photometric transformations (such as rotations and crops) expand the effective dataset size and curb overfitting. Second, ViTs are inherently less sensitive to fine-grained local edges than CNNs, making them susceptible to shortcut learning based on superficial color or texture cues. Strategic augmentation counteracts this tendency and pushes the model toward **global shape reasoning**:

- **Color Jittering (Blurring, Grayscaling, and Solarization):** Intentionally distorts or strips away local color correlations so the network cannot take shortcuts based on hue alone.
- **Random Cropping:** Uses carefully calibrated crop offsets that preserve the integrity of the main subject while exposing the Transformer to diverse scales and viewpoints.
- **RandAugment and MixUp:** The right augmentation intensity depends directly on dataset scale. On massive datasets, light augmentation suffices; in smaller data regimes, heavier regularization-style augmentations such as **MixUp** become essential to prevent overfitting.

### Regularization and Training Stability for Deep ViTs

As ViTs grow deeper (for instance, **ViT-H** with $32$ or more Transformer layers), optimization becomes increasingly delicate—gradients can become unstable and over-parameterized blocks can easily overfit. Two targeted regularization and stabilization mechanisms keep deep ViTs well-behaved:

> [!abstract] Definition: Stochastic Depth and LayerScale
> - **Stochastic Depth:** A regularization technique that randomly drops (skips) entire Transformer encoder layers during each training step, forcing every layer to learn independent, meaningful representations rather than co-adapting lazily.
> - **LayerScale:** A stabilization mechanism that multiplies each residual sub-layer's output by learnable per-channel scaling weights, smoothing gradient flow and preventing training divergence in very deep ViTs (e.g., $\ge 32$ layers).

Stepping back, the end-to-end ViT training pipeline links every component we have discussed into one coherent flow:

$$
\text{Dataset} \longrightarrow \text{Augmentation} \longrightarrow \text{Patch Tokenization} \longrightarrow \text{Transformer Encoder (Stochastic Depth + LayerScale)} \longrightarrow \text{Pretraining / Fine-Tuning}.
$$

> [!summary] Key Takeaways from Section 7.2
> - **Q, K, V Visual Self-Attention:** Every patch acts as a query, key, and value, turning static pixels into context-aware tokens—but full global attention incurs $\mathcal{O}(N^2)$ quadratic cost that bottlenecks high-resolution tasks.
> - **Sub-Quadratic Attention:** Windowed attention (inspired by human foveal vision) lowers complexity to $\mathcal{O}(N)$, while **shifted windows** (Swin) and **neighborhood attention** (NAT) preserve cross-region and global context efficiently.
> - **Data Scale & Efficiency:** Lacking CNN priors, ViTs rely on large-scale pretraining (ImageNet-21K, JFT-300M) or efficiency techniques like **Masked Autoencoding** (up to $75\%$ masking), **Knowledge Distillation** (e.g., DeiT-III $\to$ TinyViT), and **Resolution Curricula** ($192^2 \to 224^2$).
> - **Augmentation & Regularization:** Color jittering, random cropping, RandAugment, and MixUp push ViTs toward shape over color, while **Stochastic Depth** and **LayerScale** stabilize very deep architectures.

---

# 7.3 Vision Transformer Variants and Performance Comparison

## CNNs vs. Vision Transformers

Whenever a new architecture arrives, the practical question is never *"which model is cooler?"*—it is *"which model should I actually choose for my data, compute budget, and task?"* Comparing CNNs and Vision Transformers reveals a clean, fundamental trade-off governed by **inductive bias** and **data scale**.

### Inductive Bias: Baked-In Spatial Priors vs. Learned Global Correlations

At the heart of the CNN-vs.-ViT debate lies how much geometry we hard-code into the network before it ever sees a single training image:

- **CNNs (Strong Spatial Inductive Bias):** Convolutional architectures explicitly encode two major geometric priors:
  1. **Spatial (Geographical) Locality:** Small local filters inspect compact neighborhoods, building edges, textures, and semantic parts hierarchically.
  2. **Translation Equivariance:** Shared kernel weights slide identically across the entire image, guaranteeing that a feature—such as a cat's ear—is detected the same way whether it appears in the top-left corner or the center. On tiny datasets, this weight sharing is a huge gift because the network never has to relearn the same visual pattern at every spatial coordinate.
- **ViTs (Minimal Inductive Bias):** Vision Transformers strip away hand-crafted spatial priors entirely. By slicing the image into fixed-size patches and running global multi-head self-attention, every patch can attend to every other patch from layer $1$ with zero locality assumption. The model must learn spatial correlations purely from data—yet once sufficient data and compute are available, performance scales almost linearly without hitting a rigid architectural ceiling.

### Performance Comparison Across Regimes

Because of this inductive bias trade-off, **dataset scale is the decisive variable**:

- **Small Data Regime:** CNNs clearly dominate. Their strong locality and translation priors compensate for scarce training examples, preventing overfitting where a scratch-trained ViT would struggle.
- **Large Data Regime:** Once pretrained on massive datasets such as ImageNet-21K or JFT-300M, ViTs surpass CNNs and continue scaling smoothly with additional data and parameters.
- **Robustness:** ViTs demonstrate stronger generalization under noise, distribution shifts, and image corruptions/perturbations. Because self-attention dynamically aggregates global shape and focuses on semantically meaningful regions (ignoring irrelevant whitespace and localized noise), ViTs tend to be less brittle than purely local convolutional filters.

| Dimension | Convolutional Neural Networks (CNNs) | Vision Transformers (ViTs) |
| :--- | :--- | :--- |
| **Inductive Bias** | Strong (baked-in spatial locality & translation equivariance) | Minimal (learns all spatial correlations from data) |
| **Small-Data Regime** | **Winner** — strong priors compensate for scarce examples | Struggles from scratch without pretraining or distillation |
| **Large-Data Scaling** | Saturates earlier under rigid local receptive fields | **Winner** — scales almost linearly on ImageNet-21K / JFT-300M |
| **Data Efficiency** | High on small/mid-sized datasets | Requires massive pretraining (or strong augmentation/distillation) |
| **Long-Range Dependencies** | Requires stacking many layers; expensive and indirect | Direct global interaction from the very first layer |
| **Robustness (Noise & Shifts)** | More sensitive to local perturbations and corruptions | **More robust** against noise, corruptions, and distribution shifts |
| **Ideal Deployment Regime** | Edge devices, resource-constrained & small-data tasks | Large-scale recognition, transfer learning, foundation models |

### Hybrid Architectures: Combining Local Textures and Global Context

If CNNs dominate local efficiency on smaller datasets and ViTs dominate global reasoning at scale, why not combine them? That is precisely the motivation behind **hybrid vision architectures**.

Hybrid models inject convolutional locality into the early stages of a Vision Transformer to build a strong spatial foundation of local feature maps (edges and fine textures), and then hand those representations to Transformer blocks for global contextual reasoning. Architectures such as **CvT**, **CoAtNet**, and **EfficientViT** represent state-of-the-art performance across numerous benchmarks, effectively closing the data-efficiency gap across regimes.

> [!note] Practical Complexity of Hybrid Models
> While hybrid CNN + ViT designs deliver strong benchmark accuracy, combining convolutional stems with heavy Transformer blocks increases architectural complexity and deployment weight. In practice, teams weigh these accuracy gains against engineering simplicity and inference overhead.

## Vision Transformer Variants

The original ViT proved that pure attention could conquer image classification at massive scale, but it left two glaring practical barriers: **extreme data appetite** and **quadratic $\mathcal{O}(N^2)$ compute** on high-resolution images. Two landmark successors—**DeiT** and the **Swin Transformer**—directly solved those two bottlenecks.

### Original Vision Transformer (ViT)

The original ViT slices an image into $16 \times 16$ patches, flattens and projects them into tokens, and runs standard global self-attention across every pair of patches. Its simplicity and global representation power are remarkable, but it carries two core constraints:

1. **Massive Pretraining Requirement:** Generalizing well requires huge labeled corpora like JFT-300M.
2. **Quadratic Complexity:** Its $\mathcal{O}(N^2)$ global attention cost becomes prohibitive for high-resolution imagery and dense prediction tasks (object detection, semantic segmentation), and its single-scale feature grid lacks multi-scale pyramids.

### DeiT: Data-Efficient Image Transformers

**DeiT** directly attacks ViT's data-hunger bottleneck. Rather than collecting $300\text{M}$ images to teach a Transformer spatial priors from scratch, DeiT borrows those priors from an architecture that already has them: a **pretrained CNN teacher**.

> [!abstract] Definition: DeiT Knowledge Distillation Mechanism
> **DeiT (Data-Efficient Image Transformer)** augments the standard ViT input sequence with a dedicated learnable **distillation token** (alongside the `[CLS]` token) so the Transformer student learns to match the soft-label predictions of a pretrained **CNN teacher** via knowledge distillation—absorbing convolutional inductive biases without needing JFT-scale pretraining.

Think of it like pairing a brilliant, flexible student (ViT) with an experienced local-geometry tutor (a CNN). By learning from the CNN teacher's soft labels, DeiT achieves state-of-the-art accuracy trained from scratch on **ImageNet-1K** alone—making Vision Transformers practical in moderate-data regimes.

### Swin Transformer: Hierarchical Feature Maps and Shifted Windows

While DeiT solves the *data* bottleneck, the **Swin Transformer** solves the *resolution and multi-scale* bottleneck. Instead of keeping a single uniform patch resolution from start to finish like vanilla ViT, Swin constructs a **hierarchical feature pyramid**—just like a CNN backbone—making it a drop-in powerhouse for dense prediction tasks such as object detection and semantic segmentation.

Three core design innovations define Swin:

1. **Hierarchical Feature Maps (4 Stages):** Swin processes the image across four progressive stages, producing multi-scale feature maps from fine-grained spatial detail down to rich, coarse semantic features.
2. **Patch Merging:** Between consecutive stages, adjacent patches are concatenated and linearly projected—**halving the spatial resolution** while **doubling semantic richness** (channel depth). This serves as Swin's attention-era equivalent of convolutional pooling/downsampling.
3. **Local Window Attention + Shifted Windows:** Within each layer, self-attention is restricted to non-overlapping local windows, dropping complexity from $\mathcal{O}(N^2)$ to **linear $\mathcal{O}(N)$**. In alternating layers, the window partition is shifted by **half a window stride**, enabling cross-window communication at **zero extra computational cost**. Stacked across multiple layers, every token indirectly achieves a **global receptive field** without ever paying the quadratic cost of global attention.

> [!example] Example: Comparing Attention Complexity — Global ViT vs. Swin Windowed Attention
> Consider a feature map containing $N = H_f \times W_f$ patch tokens. Compare the asymptotic number of pairwise token interactions computed in a single self-attention layer under:
>
> 1. **Standard ViT Global Self-Attention** across all $N$ tokens.
> 2. **Swin Local Windowed Self-Attention**, where the feature map is partitioned into non-overlapping square windows of fixed size $M \times M$ (so each window contains $M^2$ tokens, with $M$ held constant as image resolution grows).

**Solution:**

1. Under **Global Self-Attention**, every one of the $N$ tokens attends to all $N$ tokens, producing an $N \times N$ attention matrix with $N^2$ pairwise interactions. Thus, the complexity scales quadratically with the number of tokens:
   $$
   \text{Cost}_{\text{global}} = \mathcal{O}(N^2).
   $$
2. Under **Local Windowed Self-Attention**, each window contains $M^2$ tokens, so computing self-attention inside a single window requires $(M^2)^2 = M^4$ pairwise interactions. Because the $N$ tokens are partitioned into $N / M^2$ non-overlapping windows, the total number of pairwise interactions across the entire feature map is
   $$
   \text{Cost}_{\text{window}} = \left(\frac{N}{M^2}\right) \cdot (M^2)^2 = M^2 N.
   $$
   Since the window size $M$ is fixed (independent of image resolution), $M^2$ is a constant factor, yielding linear complexity in $N$:
   $$
   \text{Cost}_{\text{window}} = \mathcal{O}(M^2 N) = \mathcal{O}(N).
   $$
   Alternating layers then shift these fixed windows by $\lfloor M/2 \rfloor$ patches to link neighboring windows without increasing the asymptotic $\mathcal{O}(N)$ complexity. $\blacksquare$

### Choosing the Right Architecture: Practical Decision Guide

With pure CNNs, ViT, DeiT, Swin, and hybrid backbones all on the table, architecture selection boils down to matching data volume, resolution, and task structure:

| Architecture | Core Mechanism | Attention Complexity | Best Suited For |
| :--- | :--- | :--- | :--- |
| **CNN** | Sliding local kernels + pooling | Local (linear in pixels) | Edge deployment, small datasets, strong local priors |
| **Original ViT** | $16 \times 16$ patches + single-scale global MHSA | $\mathcal{O}(N^2)$ | Very large-scale datasets (e.g., ImageNet-21K/JFT-300M) & global image classification |
| **DeiT** | ViT + distillation token from CNN teacher | $\mathcal{O}(N^2)$ | Limited/medium datasets (ImageNet-1K scale) without JFT-scale pretraining |
| **Swin Transformer** | 4-stage feature pyramid + patch merging + shifted windows | $\mathcal{O}(N)$ | High-resolution images, object detection, semantic segmentation (dense prediction) |
| **Hybrid (CvT, CoAtNet, EfficientViT)** | Early CNN layers + deep Transformer blocks | Hybrid | Bridging local texture efficiency and global reasoning across diverse data regimes |

> [!summary] Key Takeaways from Section 7.3
> - **Match Architecture to Data Regime:** CNNs win on small data and edge deployments via strong inductive bias; ViTs win at massive scale and offer superior robustness to noise and distribution shifts.
> - **DeiT Democratizes ViTs:** Soft-label knowledge distillation from a pretrained CNN teacher transfers spatial priors into a Transformer student, achieving strong ImageNet-1K performance without massive pretraining.
> - **Swin Unlocks Dense Prediction:** Combining 4-stage hierarchical feature maps, patch merging, and shifted local windows lowers complexity from $\mathcal{O}(N^2)$ to $\mathcal{O}(N)$ while preserving global context across layers.
> - **Hybrids Close the Gap:** Combining early convolutional locality with Transformer globality (CvT, CoAtNet, EfficientViT) delivers state-of-the-art versatility across regimes, subject to higher model complexity.

---

# 7.4 Applications of Vision Transformers

## From Language to Vision: An Architecture-Agnostic Backbone

One of the most striking lessons of Module 7 is that the Transformer encoder is genuinely **architecture-agnostic across modalities**. By simply converting raw 2D pixels into a sequence of $16 \times 16$ patch tokens with positional embeddings, the same multi-head self-attention backbone borrowed from NLP captures long-range spatial dependencies from the very first layer—something local convolutional filters structurally cannot do in one hop.

Across every real-world deployment, however, practitioners must evaluate a recurring trade-off: **computational cost versus the benefit of global contextual reasoning**. In domains where distant regions of a visual signal are tightly linked semantically, ViTs deliver transformative gains.

## Medical Imaging: Precision Diagnostics

Medical scans—including **MRI scans** and **X-rays**—are treated directly as images and represent one of the highest-impact domains for Vision Transformers. While CNNs excel at spotting localized textures, subtle pathologies frequently span distant anatomical tissue regions across a scan, creating long-range dependencies that localized convolutional filters struggle to relate.

Vision Transformers address this in three key ways:

- **Patch-Level Mapping for Tumor Segmentation & Anomaly Detection:** Each image patch becomes a diagnostic token that supports fine-grained, pixel-level segmentation and anomaly detection.
- **Global Anatomical Context:** Self-attention links anatomically related regions across the entire scan simultaneously rather than restricting context to small sliding windows.
- **Organ Boundary Delineation:** By combining global anatomical layout with patch representations, ViTs consistently outperform localized CNNs on organ boundary delineation tasks.

### Real-World Clinical Deployment and Governance

Moving a medical ViT from a research notebook into a real hospital involves three critical practical realities:

1. **Domain-Specific Models Over Generic Pretraining:** A general-purpose ViT pretrained on everyday photographs (cats, dogs, buses) cannot simply be deployed directly on clinical MRI or X-ray diagnostics—the visual domain shift is far too large. While open-source medical models hosted on platforms like Hugging Face are valuable for learning and prototyping, large hospitals and healthcare enterprises typically build proprietary flagship models from scratch on internal clinical datasets (starting on smaller curated sets and scaling up over time), then reuse those internal models across downstream clinical workflows.
2. **Where the Model Sits in Production:** Contrary to a common assumption, ViTs are **not** embedded directly inside the physical MRI or X-ray scanner hardware. Instead, the scanner saves acquired images into hospital storage or a secure cloud system, and the AI model operates inside the downstream clinical software pipeline—sitting cleanly between image storage and diagnostic report generation.
3. **Human-in-the-Loop Validation and Medical Ethics:** Although ViTs can automate preliminary analysis and substantially assist radiology teams, high-stakes regulated domains such as healthcare and financial services prohibit fully autonomous unverified diagnosis. Ethical standards and clinical governance require a licensed physician or radiologist to cross-validate AI-generated findings before any report is released to a patient.

## Remote Sensing: Earth Observation at Scale

Satellite imagery poses a very different—yet equally global—set of challenges: enormous spatial extent, multiple spectral bands, and heterogeneous terrain where consistent interpretation across wide geographic areas is essential.

Vision Transformers shine in Earth observation across three key dimensions:

- **Land Cover Classification:** Accurately distinguishing forest, urban, water, and agricultural zones across massive geographic spans.
- **Disaster Assessment:** Rapidly mapping flood damage or wildfire extent immediately after an event to guide emergency response.
- **High Spatial Consistency:** Global self-attention enforces uniform, coherent classification across vast and varied terrain where purely local classifiers can lose global context.

## Video Understanding: Extending ViTs to Space and Time (ViViT)

Standard Vision Transformers operate on single static frames, which misses the defining dimension of video: **motion over time**. **ViViT (Video Vision Transformer)** extends the ViT paradigm into the temporal dimension by treating an entire video clip as a sequence of **spatiotemporal tokens**:

- **3D Tubelets:** Generalize 2D spatial patches into 3D spatiotemporal blocks that simultaneously encode width, height, and time across consecutive frames.
- **Temporal Attention Blocks:** Model how visual elements and actions evolve across frames, unlocking **activity recognition** far beyond what static image snapshots can capture.

| Application Domain | Representative Tasks | Why Global Self-Attention Wins Over Local CNNs | Key Adaptations & Practical Considerations |
| :--- | :--- | :--- | :--- |
| **Medical Imaging** | Tumor segmentation, anomaly detection, organ boundary delineation (MRI, X-ray) | Subtle pathologies span distant anatomical regions across full scans | Domain-specific training; cloud/software pipeline deployment; mandatory physician validation |
| **Remote Sensing** | Land cover classification (forest, urban, water, agriculture), flood/wildfire disaster assessment | Maintains consistent reasoning across enormous geographic extent & heterogeneous terrain | Multi-spectral inputs; high-resolution efficiency (e.g., Swin) |
| **Video Understanding** | Activity and action recognition across frames | Links how objects and actions evolve temporally across entire video sequences | **ViViT**: 3D tubelet embeddings + temporal attention blocks |

> [!summary] Key Takeaways from Section 7.4
> - **Global Context Across Modalities:** Turning visual signals into patch tokens allows the NLP Transformer encoder to capture long-range structure across medicine, geospatial imagery, and video.
> - **Domain-Specific Precision:** ViTs excel in organ boundary delineation (medical imaging), wide-area land cover and disaster mapping (remote sensing), and spatiotemporal activity recognition (**ViViT** with 3D tubelets).
> - **Production Reality:** Real-world deployment requires balancing compute cost against global context, building domain-appropriate models, integrating into downstream software systems, and maintaining human-in-the-loop oversight in sensitive industries.

---

# 7.5 Experiential Learning: Building and Fine-Tuning Vision Transformers in PyTorch

## Problem Framing and Setup

To bridge theory with hands-on engineering, the Module 7 Experiential Learning lab (`Module_7_EL_.ipynb`) implements Vision Transformers in PyTorch from two complementary angles:

1. **From First Principles (`SimpleViT`):** Building a minimal Vision Transformer from scratch—custom patch embedding, learnable `[CLS]` token, learnable positional embeddings, Transformer encoder stack, and MLP classification head—and verifying tensor shapes on a dummy batch.
2. **Transfer Learning (`vit_b_16`):** Loading an ImageNet-pretrained Vision Transformer via `torchvision`, freezing its feature-extraction backbone, replacing its classification head for a target task, fine-tuning on CIFAR-10 pixel data read from CSV, and visualizing predictions.

> [!note] From-Scratch vs. Pretrained in Industry
> In production industry settings, teams overwhelmingly favor **pretrained ViT backbones** (from `torchvision` or Hugging Face) for cost, data, and compute efficiency. Still, implementing a minimal ViT from scratch is essential for truly understanding tensor flows, positional embedding constraints, and architectural debugging.

### Environment Setup

We start by importing PyTorch and `torchvision`, fixing the random seed (`42`) for reproducibility, and selecting GPU acceleration if available (falling back to CPU otherwise).

```python
import math
import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import DataLoader, TensorDataset
import torchvision.models as models

torch.manual_seed(42)
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
print("PyTorch:", torch.__version__, "| device:", device)
```

**Observed Output:**

```text
PyTorch: 2.11.0+cpu | device: cpu
```

## Part 1: Building a Vision Transformer from Scratch

### Convolutional Patch Embedding (`PatchEmbedding`)

At first glance, slicing an image into non-overlapping $P \times P$ patches, flattening each patch, and multiplying by a linear projection matrix sounds like it requires manual tensor slicing and reshaping. In PyTorch, however, there is a remarkably clean trick: a single `nn.Conv2d` layer with `kernel_size=patch_size` and `stride=patch_size` performs **non-overlapping patch extraction, flattening, and linear projection into `embed_dim` channels in one fused operation**.

After the convolution maps $(B, C, H, W) \to (B, D, H/P, W/P)$, calling `.flatten(2)` collapses the 2D patch grid into a single sequence dimension of length $N = (H/P)(W/P)$, and `.transpose(1, 2)` swaps the channel and sequence axes to produce the Transformer-ready tensor $(B, N, D)$.

```python
# Custom Patch Embedding Module

class PatchEmbedding(nn.Module):
    def __init__(self, in_channels=3, patch_size=16, embed_dim=768):
        super().__init__()
        self.patch_size = patch_size
        # 2D Conv with kernel_size == stride creates non-overlapping patch projections
        self.proj = nn.Conv2d(in_channels, embed_dim, kernel_size=patch_size, stride=patch_size)

    def forward(self, x):
        # x: (batch, C, H, W) -> (batch, embed_dim, grid_h, grid_w)
        x = self.proj(x)
        # flatten grid space into sequence dimension and transpose: (batch, num_patches, embed_dim)
        x = x.flatten(2).transpose(1, 2)
        return x
```

### Minimal ViT Architecture (`SimpleViT`) and Shape Verification

Next, we assemble `SimpleViT` around `PatchEmbedding`. Notice four careful architectural details in the implementation:

- **Divisibility Check:** `assert img_size % patch_size == 0` enforces that the image splits evenly into $N = (\text{img\_size} // \text{patch\_size})^2$ patches ($14^2 = 196$ for $224 \times 224$ with $P = 16$).
- **Learnable `[CLS]` and Position Embeddings:** `cls_token` has shape $(1, 1, D)$ and is broadcast across batch size $B$ via `.expand(B, -1, -1)` before concatenating along `dim=1`. `pos_embed` has shape $(1, N + 1, D)$ and adds element-wise to the full sequence.
- **Transformer Encoder Stack:** Uses `nn.TransformerEncoderLayer` with `d_model=256`, `nhead=8`, `dim_feedforward=512` (`embed_dim * 2`), `batch_first=True`, stacked to `depth=4` layers via `nn.TransformerEncoder`.
- **Classification Head:** Extracts index `0` (`x[:, 0]`), corresponding to the `[CLS]` token representation, and passes it through `nn.LayerNorm(embed_dim)` and `nn.Linear(embed_dim, num_classes)`.

```python
# Simple Vision Transformer (From Scratch)

class SimpleViT(nn.Module):
    def __init__(self, img_size=224, patch_size=16, in_channels=3, num_classes=10, embed_dim=256, depth=4, heads=8):
        super().__init__()
        assert img_size % patch_size == 0, "Image size must be divisible by patch size"

        num_patches = (img_size // patch_size) ** 2
        self.patch_embed = PatchEmbedding(in_channels, patch_size, embed_dim)

        # Learnable [CLS] token and positional embeddings
        self.cls_token = nn.Parameter(torch.zeros(1, 1, embed_dim))
        self.pos_embed = nn.Parameter(torch.zeros(1, num_patches + 1, embed_dim))

        # Encoder transformer block stack
        encoder_layer = nn.TransformerEncoderLayer(
            d_model=embed_dim, nhead=heads, dim_feedforward=embed_dim * 2, batch_first=True
        )
        self.transformer = nn.TransformerEncoder(encoder_layer, num_layers=depth)

        # Classification head attached to [CLS] output
        self.mlp_head = nn.Sequential(
            nn.LayerNorm(embed_dim),
            nn.Linear(embed_dim, num_classes)
        )

    def forward(self, x):
        B = x.shape[0]
        x = self.patch_embed(x)  # (B, num_patches, embed_dim)

        # Expand [CLS] token across batch and prepend to sequence
        cls_tokens = self.cls_token.expand(B, -1, -1)
        x = torch.cat((cls_tokens, x), dim=1)  # (B, num_patches + 1, embed_dim)
        x = x + self.pos_embed

        # Pass through Transformer
        x = self.transformer(x)

        # Extract representation at [CLS] position (index 0)
        cls_rep = x[:, 0]
        return self.mlp_head(cls_rep)


# Shape verification check
model_scratch = SimpleViT(img_size=224, patch_size=16, num_classes=10).to(device)
dummy_img = torch.randn(2, 3, 224, 224, device=device)
output = model_scratch(dummy_img)

print("Input Shape :", tuple(dummy_img.shape))
print("Output Shape:", tuple(output.shape), "(batch_size, num_classes)")
```

**Observed Output:**

```text
Input Shape : (2, 3, 224, 224)
Output Shape: (2, 10) (batch_size, num_classes)
```

Tracing the exact tensor shape at every stage confirms that the architectural plumbing matches our theory one-to-one:

| Pipeline Stage | Operation | Tensor Shape (for $B = 2$) |
| :--- | :--- | :--- |
| Input Batch | Raw RGB image batch | $(2, 3, 224, 224)$ |
| Conv2d Projection | `nn.Conv2d(3, 256, kernel_size=16, stride=16)` | $(2, 256, 14, 14)$ |
| Flatten & Transpose | `.flatten(2).transpose(1, 2)` | $(2, 196, 256)$ |
| Prepend `[CLS]` + PosEmbed | `torch.cat((cls_tokens, x), dim=1) + pos_embed` | $(2, 197, 256)$ |
| Transformer Encoder | $4$-layer, $8$-head Transformer encoder | $(2, 197, 256)$ |
| Extract `[CLS]` Token | `x[:, 0]` | $(2, 256)$ |
| MLP Classification Head | `LayerNorm(256)` $\to$ `Linear(256, 10)` | $(2, 10)$ |

## Part 2: Transfer Learning with Pretrained `vit_b_16`

### Freezing the Backbone and Adapting the Classification Head

Rather than training millions of ViT parameters from scratch on a small dataset, we load `torchvision`'s ImageNet-pretrained **ViT-Base/16** (`vit_b_16`) with `ViT_B_16_Weights.DEFAULT`, freeze every parameter in the pretrained backbone (`param.requires_grad = False`), and replace the final classification layer (`vit.heads.head`) with a freshly initialized `nn.Linear(in_features, num_classes)` tailored to our downstream label space.

```python
# Fine-Tuning a Pretrained ViT

def get_pretrained_vit(num_classes):
    # Load pretrained Vision Transformer backbone
    weights = models.ViT_B_16_Weights.DEFAULT
    vit = models.vit_b_16(weights=weights)

    # Freeze backbone parameters
    for param in vit.parameters():
        param.requires_grad = False

    # Replace classification head with custom Linear layer for target task
    in_features = vit.heads.head.in_features
    vit.heads.head = nn.Linear(in_features, num_classes)

    return vit, weights.transforms()

num_classes = 5
model_pretrained, vit_transforms = get_pretrained_vit(num_classes)
model_pretrained = model_pretrained.to(device)

print("Pretrained ViT loaded and linear head adapted for", num_classes, "classes.")
```

**Observed Output:**

```text
Pretrained ViT loaded and linear head adapted for 5 classes.
```

### Loading Flattened CIFAR-10 Pixel Data and Fine-Tuning

Next, we apply this transfer-learning pattern to real image data stored in a tabular pixel CSV (`train.csv` hosted on S3, containing CIFAR-10 images across $10$ classes). Each row stores a `label` plus $3{,}072$ raw pixel columns (`pixel_0` through `pixel_3071`), corresponding to $3 \times 32 \times 32 = 3{,}072$ values per CIFAR-10 image.

> [!warning] Mandatory Input Resolution Matching for Pretrained ViTs
> Pretrained `vit_b_16` has fixed learnable position embeddings for a $14 \times 14$ patch grid derived from $224 \times 224$ inputs. Because CIFAR-10 images are only $32 \times 32$, feeding them directly into `vit_b_16` causes a shape mismatch and fails. We **must** resize every tensor to $(224, 224)$ and apply standard ImageNet channel normalization (`mean=[0.485, 0.456, 0.406]`, `std=[0.229, 0.224, 0.225]`).

To keep CPU execution fast during the walkthrough, the script subsamples the first `max_samples=20` rows, uses `batch_size=4` ($5$ batches per epoch), optimizes strictly the unfrozen head (`model.heads.head.parameters()`) with `AdamW` at learning rate $\eta = 10^{-3}$ and `CrossEntropyLoss`, and trains for $2$ epochs.

```python
import pandas as pd
import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import Dataset, DataLoader
import torchvision.models as models
import torchvision.transforms as transforms
import s3fs

device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
print("Using device:", device)


# 1. PIXEL MATRIX CSV DATASET
class PixelCSVDataset(Dataset):
    """
    Handles CSVs containing raw pixel columns (e.g. pixel_0 ... pixel_3071)
    Reconstructs 1D flattened rows into 3D (C, H, W) Image Tensors for ViT.
    """
    def __init__(self, csv_s3_path, transform=None, max_samples=20):
        self.transform = transform
        self.fs = s3fs.S3FileSystem(anon=False)

        print(f"Reading Pixel CSV from S3: {csv_s3_path}...")
        with self.fs.open(csv_s3_path, "rb") as f:
            self.df = pd.read_csv(f, nrows=max_samples)

        print(f"Subsampled to first {len(self.df)} samples.")

        # Extract label column
        self.labels = self.df["label"].values

        # Extract pixel columns (filters out 'label' or non-pixel headers)
        pixel_cols = [col for col in self.df.columns if col.startswith("pixel_")]
        self.pixel_data = self.df[pixel_cols].values

        print(f"Detected {len(pixel_cols)} pixel columns.")

    def __len__(self):
        return len(self.df)

    def __getitem__(self, idx):
        # 1. Extract 1D array of 3072 pixel values
        pixels = self.pixel_data[idx]

        # 2. Reshape 3072 array -> 3 channels, 32x32 image (CIFAR-10 standard structure)
        # Tensor float range [0.0, 1.0]
        img_tensor = torch.tensor(pixels, dtype=torch.float32).view(3, 32, 32) / 255.0

        # 3. Apply ViT Resizing (32x32 -> 224x224) and Normalization
        if self.transform:
            img_tensor = self.transform(img_tensor)

        label = int(self.labels[idx])
        return img_tensor, label


# 2. PRETRAINED VIT MODEL SETUP
def get_adapted_vit(num_classes):
    weights = models.ViT_B_16_Weights.DEFAULT
    vit_model = models.vit_b_16(weights=weights)

    # Freeze backbone
    for param in vit_model.parameters():
        param.requires_grad = False

    in_features = vit_model.heads.head.in_features
    vit_model.heads.head = nn.Linear(in_features, num_classes)
    return vit_model


# 3. MAIN RUN
if __name__ == "__main__":
    S3_CSV_PATH = "s3://amazon-sagemaker-540659180896-eu-north-1-b8vaiydi1i5zwz/shared/train.csv"

    # Transforms operating directly on standard Torch Image Tensors
    data_transforms = transforms.Compose([
        transforms.Resize((224, 224)),
        transforms.Normalize(
            mean=[0.485, 0.456, 0.406],
            std=[0.229, 0.224, 0.225]
        )
    ])

    dataset = PixelCSVDataset(
        csv_s3_path=S3_CSV_PATH,
        transform=data_transforms,
        max_samples=20
    )

    dataloader = DataLoader(dataset, batch_size=4, shuffle=True, num_workers=0)

    # CIFAR-10 has 10 classes
    model = get_adapted_vit(num_classes=10).to(device)

    criterion = nn.CrossEntropyLoss()
    optimizer = optim.AdamW(model.heads.head.parameters(), lr=1e-3)

    print("\nRunning Training Loop on Pixel Data:")
    model.train()
    for epoch in range(2):
        for batch_idx, (images, labels) in enumerate(dataloader):
            images, labels = images.to(device), labels.to(device)

            optimizer.zero_grad()
            outputs = model(images)
            loss = criterion(outputs, labels)
            loss.backward()
            optimizer.step()

            print(f"Epoch [{epoch+1}/2] | Batch [{batch_idx+1}/{len(dataloader)}] | Loss: {loss.item():.4f}")

    print("\nTraining completed successfully on pixel data CSV!")
```

### Observed Training Metrics and Loss Dynamics

Executing the training loop on CPU over the $20$ subsampled CIFAR-10 rows ($3{,}072$ pixel columns detected, $5$ mini-batches of size $4$ per epoch) produced the following exact batch-level cross-entropy losses:

| Epoch | Batch $1/5$ | Batch $2/5$ | Batch $3/5$ | Batch $4/5$ | Batch $5/5$ | Epoch Mean Loss |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Epoch $1/2$** | $1.9917$ | $2.4520$ | $1.9911$ | $2.8309$ | $2.0250$ | $2.2581$ |
| **Epoch $2/2$** | $1.7692$ | $1.5984$ | $1.4494$ | $1.1455$ | $1.2655$ | $1.4456$ |

Look closely at the trajectory across both epochs:

- **Epoch 1:** The loss oscillates unevenly between $1.9911$ and $2.8309$ (starting near the random $10$-class cross-entropy baseline of $\ln 10 \approx 2.3026$). Because the newly initialized linear head is taking its very first gradient steps over tiny shuffled $4$-sample batches, a single epoch is clearly insufficient and unreliable.
- **Epoch 2:** The average loss drops substantially from $2.2581$ down to $1.4456$, declining monotonically across batches $1$ through $4$ ($1.7692 \to 1.5984 \to 1.4494 \to 1.1455$) before a small uptick to $1.2655$ on batch $5$. This shows that the frozen ImageNet-pretrained `vit_b_16` representations transfer rapidly even on a tiny sample, while also illustrating why practitioners monitor loss trajectories closely (adjusting epoch counts, dataset size, or stopping criteria rather than blindly running extra steps).

### Inference and Prediction Visualization

Finally, we evaluate the adapted model on individual samples in `model.eval()` mode inside `torch.no_grad()`, convert logits to class probabilities via Softmax, extract the top prediction and confidence score, and **invert the ImageNet normalization** (`unnormalized_img = torch.clamp(image_tensor * std + mean, 0, 1)`) before permuting $(C, H, W) \to (H, W, C)$ so `matplotlib` displays natural RGB colors with green (correct) or red (incorrect) prediction labels.

```python
import matplotlib.pyplot as plt
import torch
import torch.nn.functional as F

# Class labels for CIFAR-10 dataset
CIFAR10_CLASSES = [
    'airplane', 'automobile', 'bird', 'cat', 'deer',
    'dog', 'frog', 'horse', 'ship', 'truck'
]

def test_and_visualize_predictions(model, dataset, num_samples=5):
    """
    Selects sample images, runs model inference, prints top predictions,
    and displays the reconstructed image.
    """
    model.eval()

    # Normalization constants used during training
    mean = torch.tensor([0.485, 0.456, 0.406]).view(3, 1, 1)
    std = torch.tensor([0.229, 0.224, 0.225]).view(3, 1, 1)

    fig, axes = plt.subplots(1, num_samples, figsize=(15, 3))
    if num_samples == 1:
        axes = [axes]

    with torch.no_grad():
        for i in range(num_samples):
            # Fetch individual sample from dataset
            image_tensor, true_label = dataset[i]

            # Add batch dimension and move to device
            input_tensor = image_tensor.unsqueeze(0).to(device)

            # Forward pass
            outputs = model(input_tensor)
            probabilities = F.softmax(outputs, dim=1)

            # Get top prediction and probability
            top_prob, top_catid = torch.topk(probabilities, 1)
            pred_label = top_catid.item()
            confidence = top_prob.item() * 100

            # Revert ViT normalization for proper image plotting
            unnormalized_img = image_tensor * std + mean
            unnormalized_img = torch.clamp(unnormalized_img, 0, 1)

            # Convert Tensor (C, H, W) -> NumPy (H, W, C)
            np_img = unnormalized_img.permute(1, 2, 0).cpu().numpy()

            # Display Image with Predictions
            axes[i].imshow(np_img)
            axes[i].axis('off')

            title_color = 'green' if pred_label == true_label else 'red'
            axes[i].set_title(
                f"Pred: {CIFAR10_CLASSES[pred_label]} ({confidence:.1f}%)\nTrue: {CIFAR10_CLASSES[true_label]}",
                color=title_color,
                fontsize=10
            )

    plt.tight_layout()
    plt.show()

# Run the test visualization on first 5 samples
test_and_visualize_predictions(model, dataset, num_samples=5)
```

## Key Engineering Takeaways and Exercises

Three practical lessons tie the notebook together:

1. **Convolutional Patch Projections:** Using `nn.Conv2d` with `kernel_size = stride = patch_size` achieves exact non-overlapping linear patch projection in one vectorized layer without explicit image-slicing loops.
2. **`[CLS]` Token Pooling:** Prepending a dedicated learnable token allows global spatial pooling purely through self-attention, eliminating the need for spatial average pooling.
3. **Feature Extractor Freezing (Linear Probing):** Freezing the `vit_b_16` backbone and optimizing only the replaced `vit.heads.head` restricts gradient updates to the final linear classifier, yielding faster convergence and dramatically lower overfitting risk on small custom datasets.

### Exercises

#### Problem 1: Tensor Shapes and Parameter Counts in `SimpleViT`

> [!abstract] Problem Statement
> Consider the `SimpleViT` architecture from `Module_7_EL_.ipynb` instantiated with `img_size=224`, `patch_size=16`, `in_channels=3`, `num_classes=10`, `embed_dim=256`, `depth=4`, and `heads=8`, operating on an input batch $\mathbf{X} \in \mathbb{R}^{B \times 3 \times 224 \times 224}$.
>
> 1. Derive the exact tensor shapes produced by `self.patch_embed(x)`, after prepending `self.cls_token`, and at the final output of `self.mlp_head(cls_rep)`.
> 2. Compute the exact number of learnable scalar parameters in `self.patch_embed.proj` (including its default PyTorch bias), `self.cls_token`, and `self.pos_embed`.

**Solution:**

1. With $H = W = 224$ and $P = 16$, the patch grid has dimensions $224 / 16 = 14$ along each axis, giving $N = 14^2 = 196$ patches.
   - `self.patch_embed.proj` maps $(B, 3, 224, 224) \to (B, 256, 14, 14)$; applying `.flatten(2).transpose(1, 2)` yields shape $(B, 196, 256)$.
   - Expanding `self.cls_token` to $(B, 1, 256)$ and concatenating along dimension $1$ produces shape $(B, 197, 256)$.
   - `self.transformer` preserves shape $(B, 197, 256)$. Extracting `x[:, 0]` yields $(B, 256)$, and `self.mlp_head` projects $(B, 256) \to (B, 10)$.
2. The parameter counts are:
   - `self.patch_embed.proj` (`nn.Conv2d(3, 256, kernel_size=16, stride=16)`):
     $$
     (3 \times 16 \times 16) \times 256 + 256 = 768 \times 256 + 256 = 196{,}608 + 256 = 196{,}864.
     $$
   - `self.cls_token` of shape $(1, 1, 256)$: $1 \times 1 \times 256 = 256$.
   - `self.pos_embed` of shape $(1, 197, 256)$: $1 \times 197 \times 256 = 50{,}432$. $\blacksquare$

#### Problem 2: Resolution Compatibility and Normalization Inversion for CIFAR-10 Transfer Learning

> [!abstract] Problem Statement
> In `PixelCSVDataset`, each row of `train.csv` contains $3{,}072$ pixel entries in $[0, 255]$ representing a CIFAR-10 image. The preprocessing pipeline reshapes each row to $(3, 32, 32)$, divides by $255.0$, resizes to $(224, 224)$, and applies channel-wise normalization $\tilde{x}_c = (x_c - \mu_c) / \sigma_c$ with $\boldsymbol{\mu} = (0.485, 0.456, 0.406)$ and $\boldsymbol{\sigma} = (0.229, 0.224, 0.225)$.
>
> 1. Explain mathematically why resizing from $32 \times 32$ to $224 \times 224$ is mandatory before passing tensors to pretrained `vit_b_16`.
> 2. Verify that `unnormalized_img = image_tensor * std + mean` in `test_and_visualize_predictions` is the exact algebraic inverse of the normalization transform, and state why `.clamp(0, 1)` and `.permute(1, 2, 0)` are applied before calling `plt.imshow`.

**Solution:**

1. Pretrained `vit_b_16` uses patch size $P = 16$ and stores a fixed positional embedding tensor $\mathbf{E}_{\text{pos}} \in \mathbb{R}^{1 \times 197 \times 768}$ corresponding to $N = (224/16)^2 = 196$ patches plus $1$ `[CLS]` token. An unresized $32 \times 32$ image yields only $N' = (32/16)^2 = 4$ patches, producing sequence length $N' + 1 = 5 \neq 197$. Element-wise addition $\mathbf{z}_0 + \mathbf{E}_{\text{pos}}$ is therefore undefined unless the image is resized to $224 \times 224$ (or $\mathbf{E}_{\text{pos}}$ is interpolated).
2. Given $\tilde{x}_c = (x_c - \mu_c)/\sigma_c$ with $\sigma_c > 0$, multiplying by $\sigma_c$ and adding $\mu_c$ yields
   $$
   \tilde{x}_c \sigma_c + \mu_c = \frac{x_c - \mu_c}{\sigma_c} \sigma_c + \mu_c = x_c,
   $$
   recovering the original scaled intensity $x_c \in [0, 1]$ for each channel $c \in \{0, 1, 2\}$. Clamping via `torch.clamp(..., 0, 1)` eliminates minor floating-point or interpolation overshoots outside $[0, 1]$ before display, and `.permute(1, 2, 0)` converts PyTorch's channel-first layout $(C, H, W)$ to `matplotlib`'s required channel-last layout $(H, W, C)$. $\blacksquare$

#### Problem 3: Diagnosing Linear-Probing Loss Dynamics and Architecture Selection

> [!abstract] Problem Statement
> During CPU linear probing of pretrained `vit_b_16` on $20$ CIFAR-10 samples (`batch_size=4`, $5$ batches/epoch, `AdamW` with $\eta = 10^{-3}$), the recorded batch losses are:
> - Epoch $1$: $1.9917,\; 2.4520,\; 1.9911,\; 2.8309,\; 2.0250$
> - Epoch $2$: $1.7692,\; 1.5984,\; 1.4494,\; 1.1455,\; 1.2655$
>
> 1. Compute the mean loss for each epoch and interpret the observed difference between Epoch $1$ and Epoch $2$.
> 2. Suppose a team must build an image classifier on a custom dataset of $10{,}000$ labeled images without access to JFT-300M pretraining compute. Contrast training a vanilla ViT from scratch against (i) fine-tuning a pretrained ViT with a frozen backbone, (ii) using DeiT, and (iii) using a CNN.

**Solution:**

1. The epoch mean losses are:
   $$
   \begin{aligned}
   \bar{\mathcal{L}}_1 &= \frac{1.9917 + 2.4520 + 1.9911 + 2.8309 + 2.0250}{5} = \frac{11.2907}{5} = 2.25814, \\
   \bar{\mathcal{L}}_2 &= \frac{1.7692 + 1.5984 + 1.4494 + 1.1455 + 1.2655}{5} = \frac{7.2280}{5} = 1.44560.
   \end{aligned}
   $$
   Epoch $1$ hovers near the uniform $10$-class random-guess cross-entropy $\ln 10 \approx 2.3026$ with high batch-to-batch variance due to mini-batch size $4$ and random head initialization. In Epoch $2$, mean loss falls by $0.8125$ ($36.0\%$) with a downward trend across batches $1$–$4$ ($1.7692 \to 1.1455$) and minor noise on batch $5$ ($1.2655$), confirming that frozen pretrained features adapt rapidly while demonstrating that a single epoch is insufficient.
2. With only $10{,}000$ images, a vanilla ViT trained from scratch lacks spatial inductive bias (locality and translation equivariance) and will severely underfit or overfit. In contrast:
   - **(i) Frozen-backbone pretrained ViT:** Transfers learned spatial and global representations from ImageNet, updating only the linear head to achieve rapid convergence with minimal overfitting risk.
   - **(ii) DeiT:** Uses soft-label knowledge distillation from a pretrained CNN teacher via a distillation token to inject spatial priors without requiring JFT-scale pretraining.
   - **(iii) CNN:** Leverages baked-in spatial locality and translation equivariance to generalize effectively on small datasets with low compute overhead. $\blacksquare$

---

# Skeleton Index

## 7.1 Introduction to Vision Transformers and Their Architecture

### From CNNs to Vision Transformers

**The CNN Era: Localized Feature Extraction**
- Explain the three defining architectural properties of CNNs and how they construct feature hierarchies.
- Analyze why CNNs are efficient on small and mid-sized datasets.

**Three Motivations for Moving Beyond CNNs**
- Identify the three primary motivations that drove the transition from CNNs to Vision Transformers.
- Explain why CNNs struggle with long-range dependencies and why Transformers offer an advantage in settings combining vision and text.
- Analyze how dataset scale affects the relative performance of CNNs versus Vision Transformers.

**The Patch-Based Revolution and the Hybrid Horizon**
- Outline the four conceptual steps that convert a 2D image into tokens for global self-attention.
- Explain why the vision field is moving toward hybrid architectures and adaptive receptive fields, citing a flagship example.

### ViT Architecture: From Pixels to Class Predictions

**Patch Embedding: Bridging 2D Images and 1D Sequences**
- Define patch embedding mathematically for an input image $\mathbf{X} \in \mathbb{R}^{C \times H \times W}$ with patch size $P$ and embedding dimension $D$.
- State the divisibility constraint between image dimensions and patch size, and clarify the difference between pixel-level tokens and patch-level tokens.
- **Worked Example (Computing Patch Count and Sequence Dimensions for ViT-Base):** Consider a standard RGB image of resolution $224 \times 224$ ($H = 224$, $W = 224$, $C = 3$) fed into a Vision Transformer with patch size $P = 16$ and embedding dimension $D = 768$. (1) Verify that the image can be partitioned cleanly into $16 \times 16$ patches, and compute the total number of patches $N$. (2) Determine the dimension of each flattened raw patch vector before linear projection. (3) Determine the shape of the token sequence matrix immediately after linear projection, and again after prepending the `[CLS]` token.

**The Learnable `[CLS]` Token: Global Image Representation**
- Explain why standard Transformers lack an inherent image-level summary mechanism.
- Define the `[CLS]` token, state how it modifies sequence length, and describe how it aggregates global context for classification.

**Position Embeddings: Injecting Spatial Structure**
- Explain why self-attention is permutation-invariant and what breaks if positional information is omitted.
- Define learnable 1D position embeddings, write the input sequence equation $\mathbf{z}_0$, and explain why ViT learns position embeddings rather than hand-crafting them.

**The Complete ViT Technical Pipeline**
- Trace the complete end-to-end ViT pipeline from raw pixel input to final class probabilities.
- Write the layer update equations for a Transformer encoder block incorporating LayerNorm, Multi-Head Self-Attention, MLP, and residual connections.
- Identify which parts of a ViT differ from an NLP Transformer and which components (activations, losses, backpropagation) remain unchanged.

## 7.2 Self-Attention and Training Vision Transformers

### Self-Attention for Images

**The Query–Key–Value ($\mathbf{Q}, \mathbf{K}, \mathbf{V}$) Mechanism for Visual Tokens**
- Define the roles of Query ($\mathbf{Q}$), Key ($\mathbf{K}$), and Value ($\mathbf{V}$) for visual patch tokens and write the scaled dot-product self-attention equation.
- Trace the four-step attention computation flow from similarity scores to context-aware output tokens.
- Analyze how multi-head self-attention responds to localized blur or image noise versus severe whole-image degradation.

**The Global Attention Bottleneck: Quadratic Complexity**
- Derive the asymptotic complexity of global self-attention in terms of token count $N$ and explain its scaling behavior as image resolution grows.
- Identify practical application domains adversely affected by the global attention bottleneck.
- **Worked Example (Quantifying the Quadratic Attention Bottleneck at High Resolution):** Consider a high-resolution $512 \times 512$ image. (1) If every individual pixel were treated directly as a token, how many tokens $N_{\text{pix}}$ would be created, and how many entries would the resulting global attention matrix contain? (2) If the same $512 \times 512$ image is instead tokenized into non-overlapping $16 \times 16$ patches, how many patch tokens $N_{\text{patch}}$ are created, and how many entries are in its global attention matrix? (3) Compare the two scales and explain the practical consequence for high-resolution deployment.

**Exploiting Spatial Regularity: Foveal Vision and Window-Based Attention**
- Explain the human foveal vision analogy and how local spatial structure motivates window-based self-attention.
- Trace the workflow of window-based self-attention and state its effect on asymptotic computational complexity.

**Advanced Efficient Attention: Shifted Windows and Neighborhood Attention**
- Explain how shifted windows (as in Swin) establish cross-window communication across layers without resorting to full global attention.
- Explain how neighborhood attention (as in NAT) defines each token's receptive field and preserves spatial locality.
- Compare global self-attention, local window attention, shifted window attention, and neighborhood attention in terms of receptive field, complexity, and cross-region communication.

### Training Vision Transformers

**The Data-Hungry Reality and Scaling Laws**
- Explain why ViTs require substantially more training data than CNNs to learn generic visual representations from scratch, citing representative large-scale pretraining datasets.
- State the ViT scaling law and compare supervised versus self-supervised pretraining trade-offs.

**Pretraining Strategies for Efficiency**
- Explain the mechanism and objective of Masked Autoencoding (MAE) in self-supervised ViT pretraining.
- Explain how knowledge distillation improves ViT efficiency, naming representative teacher and student models.
- Explain the resolution curriculum strategy and how it impacts memory usage and convergence.

**Data Augmentation: Pushing ViTs Toward Shape Over Color**
- Explain why data augmentation is essential for ViTs both for dataset expansion and for overcoming edge/texture bias.
- Describe the roles of color jittering (including blurring, grayscaling, and solarization), random cropping, RandAugment, and MixUp, and explain how augmentation strength should vary with dataset size.

**Regularization and Training Stability for Deep ViTs**
- Define Stochastic Depth and explain how it regularizes Transformer layers during training.
- Define LayerScale and explain why it is necessary for stabilizing very deep ViT architectures.
- Trace the complete ViT training flow from raw dataset to pretraining/fine-tuning.

## 7.3 Vision Transformer Variants and Performance Comparison

### CNNs vs. Vision Transformers

**Inductive Bias: Baked-In Spatial Priors vs. Learned Global Correlations**
- Define the two core spatial inductive biases built into CNNs and explain why they aid learning on tiny datasets.
- Contrast CNN inductive biases against the minimal-bias paradigm of Vision Transformers.

**Performance Comparison Across Regimes**
- Compare CNNs and ViTs across small data regimes, large data regimes, data efficiency, long-range dependency modeling, and robustness to noise, corruptions, and distribution shifts.

**Hybrid Architectures: Combining Local Textures and Global Context**
- Explain how hybrid architectures combine CNN layers and Transformer blocks, name three representative hybrid models, and discuss the practical trade-off in architectural complexity.

### Vision Transformer Variants

**Original Vision Transformer (ViT)**
- Summarize the core mechanics and the two primary limitations of the original Vision Transformer.

**DeiT: Data-Efficient Image Transformers**
- Explain the problem DeiT solves, the architectural role of the distillation token, how a CNN teacher guides the Transformer student, and the resulting benchmark capability.

**Swin Transformer: Hierarchical Feature Maps and Shifted Windows**
- Explain the three core mechanisms of the Swin Transformer: hierarchical feature maps, patch merging, and shifted local window attention.
- Analyze how patch merging modifies spatial resolution and semantic richness across stages.
- **Worked Example (Comparing Attention Complexity — Global ViT vs. Swin Windowed Attention):** Consider a feature map containing $N = H_f \times W_f$ patch tokens. Compare the asymptotic number of pairwise token interactions computed in a single self-attention layer under: (1) Standard ViT Global Self-Attention across all $N$ tokens. (2) Swin Local Windowed Self-Attention, where the feature map is partitioned into non-overlapping square windows of fixed size $M \times M$ (so each window contains $M^2$ tokens, with $M$ held constant as image resolution grows).

**Choosing the Right Architecture: Practical Decision Guide**
- Given a vision task's dataset scale, image resolution, and prediction type (classification vs. dense prediction), justify when to select CNNs, vanilla ViT, DeiT, Swin Transformer, or hybrid architectures.

## 7.4 Applications of Vision Transformers

### From Language to Vision: An Architecture-Agnostic Backbone
- Explain why the NLP Transformer encoder transfers effectively across visual domains and state the core deployment trade-off practitioners must evaluate.

### Medical Imaging: Precision Diagnostics
- Compare ViTs against localized CNNs on medical imaging tasks such as tumor segmentation, anomaly detection, and organ boundary delineation.
- Analyze three real-world clinical deployment considerations: domain-specific training vs. generic natural-image pretraining, where the model resides in hospital radiology infrastructure, and human-in-the-loop physician validation.

### Remote Sensing: Earth Observation at Scale
- Identify the distinctive challenges of satellite imagery and explain how ViTs support land cover classification, disaster assessment, and spatial consistency across wide terrain.

### Video Understanding: Extending ViTs to Space and Time (ViViT)
- Explain how ViViT extends single-frame ViTs to video understanding using 3D tubelets and temporal attention blocks for activity recognition.

## 7.5 Experiential Learning: Building and Fine-Tuning Vision Transformers in PyTorch

### Problem Framing and Setup
- State the two workflows implemented in `Module_7_EL_.ipynb` and explain why both from-scratch implementation and pretrained transfer learning are valuable.

### Part 1: Building a Vision Transformer from Scratch
- Explain how `nn.Conv2d` implements non-overlapping linear patch projection in `PatchEmbedding`, and trace the tensor reshape operations required to obtain $(B, N, D)$.
- Trace the complete forward pass and intermediate tensor shapes of `SimpleViT` from input batch $(B, C, H, W)$ to output logits $(B, \text{num\_classes})$.

### Part 2: Transfer Learning with Pretrained `vit_b_16`
- Explain the steps to adapt `torchvision`'s pretrained `vit_b_16` for a custom number of classes via backbone freezing and head replacement.
- Describe how `PixelCSVDataset` reconstructs 3D image tensors from flattened CIFAR-10 pixel CSV rows, and explain why resizing and ImageNet normalization are required before passing images to `vit_b_16`.
- Explain how inference and visualization revert ImageNet normalization and adjust tensor axis ordering for display.

### Key Engineering Takeaways and Exercises
- Summarize the three core engineering takeaways from the experiential learning lab (convolutional patch projection, `[CLS]` token pooling, and feature extractor freezing).
- **Problem 1 (Tensor Shapes and Parameter Counts in `SimpleViT`):** Consider the `SimpleViT` architecture from `Module_7_EL_.ipynb` instantiated with `img_size=224`, `patch_size=16`, `in_channels=3`, `num_classes=10`, `embed_dim=256`, `depth=4`, and `heads=8`, operating on an input batch $\mathbf{X} \in \mathbb{R}^{B \times 3 \times 224 \times 224}$. (1) Derive the exact tensor shapes produced by `self.patch_embed(x)`, after prepending `self.cls_token`, and at the final output of `self.mlp_head(cls_rep)`. (2) Compute the exact number of learnable scalar parameters in `self.patch_embed.proj` (including its default PyTorch bias), `self.cls_token`, and `self.pos_embed`.
- **Problem 2 (Resolution Compatibility and Normalization Inversion for CIFAR-10 Transfer Learning):** In `PixelCSVDataset`, each row of `train.csv` contains $3{,}072$ pixel entries in $[0, 255]$ representing a CIFAR-10 image. The preprocessing pipeline reshapes each row to $(3, 32, 32)$, divides by $255.0$, resizes to $(224, 224)$, and applies channel-wise normalization $\tilde{x}_c = (x_c - \mu_c) / \sigma_c$ with $\boldsymbol{\mu} = (0.485, 0.456, 0.406)$ and $\boldsymbol{\sigma} = (0.229, 0.224, 0.225)$. (1) Explain mathematically why resizing from $32 \times 32$ to $224 \times 224$ is mandatory before passing tensors to pretrained `vit_b_16`. (2) Verify that `unnormalized_img = image_tensor * std + mean` in `test_and_visualize_predictions` is the exact algebraic inverse of the normalization transform, and state why `.clamp(0, 1)` and `.permute(1, 2, 0)` are applied before calling `plt.imshow`.
- **Problem 3 (Diagnosing Linear-Probing Loss Dynamics and Architecture Selection):** During CPU linear probing of pretrained `vit_b_16` on $20$ CIFAR-10 samples (`batch_size=4`, $5$ batches/epoch, `AdamW` with $\eta = 10^{-3}$), the recorded batch losses are: Epoch $1$: $1.9917,\; 2.4520,\; 1.9911,\; 2.8309,\; 2.0250$; Epoch $2$: $1.7692,\; 1.5984,\; 1.4494,\; 1.1455,\; 1.2655$. (1) Compute the mean loss for each epoch and interpret the observed difference between Epoch $1$ and Epoch $2$. (2) Suppose a team must build an image classifier on a custom dataset of $10{,}000$ labeled images without access to JFT-300M pretraining compute. Contrast training a vanilla ViT from scratch against (i) fine-tuning a pretrained ViT with a frozen backbone, (ii) using DeiT, and (iii) using a CNN.
