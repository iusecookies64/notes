Convolutional Neural Networks (Weeks 2–3) encode spatial locality and translation equivariance directly into sliding filters, whereas Transformers (Weeks 5–6) model global dependencies across 1D token sequences via parallel self-attention. Vision Transformers (ViTs) bridge these paradigms by partitioning 2D images into fixed-size patches, linearly projecting them into token embeddings, and processing the resulting sequence with a standard Transformer encoder.

This note develops the ViT framework and its successors: Section 7.1 traces the transition from CNNs to ViTs and derives the complete patch-to-logit pipeline; Section 7.2 formalizes visual self-attention, its $\mathcal{O}(N^2)$ scaling wall, sub-quadratic windowed attention, and training recipes for prior-free models; Section 7.3 benchmarks CNNs against ViTs and examines **DeiT**, the **Swin Transformer**, and CNN–ViT hybrids; Section 7.4 covers clinical, remote-sensing, and video (**ViViT**) deployments; and Section 7.5 implements `SimpleViT` from scratch alongside pretrained `vit_b_16` linear probing on CIFAR-10 in PyTorch.

# 7.1 Introduction to Vision Transformers and Their Architecture

## From CNNs to Vision Transformers

### The CNN Era: Localized Feature Extraction

CNNs construct hierarchical visual representations bottom-up—edges in early layers, textures and object parts in intermediate layers, and semantic categories in deep layers—using three structural mechanisms:

1. **Sliding Kernels:** Small learned filters (e.g., $3 \times 3$) convolve across the 2D grid to compute local dot products.
2. **Strong Inductive Bias:** CNNs hard-wire **spatial locality** (nearby pixels correlate more strongly than distant ones) and **translation equivariance / invariance**. Specifically, *translation equivariance* means shifting an input object shifts its feature map by the same offset due to shared sliding weights, whereas *translation invariance* (achieved via pooling) keeps the final prediction unchanged regardless of object position. These built-in priors yield high sample efficiency on small and mid-sized datasets.
3. **Pooling:** Progressive spatial downsampling (e.g., $2 \times 2$ max or average pooling) reduces compute while retaining dominant activations.

> [!note] Overloaded Term: "Inductive Bias"
> In machine learning, **inductive bias** denotes the structural assumptions built into a model class prior to seeing training data (e.g., spatial locality and weight sharing in CNNs). It is distinct from additive **neuron bias** $b$ in $\mathbf{w}^\top \mathbf{x} + b$ and **statistical estimator bias** ($\mathbb{E}[\hat{\theta}] - \theta$).

### Three Motivations for Moving Beyond CNNs

1. **The Limited Receptive Field:** A neuron's **receptive field** is the input spatial region capable of influencing its activation. Because convolutional kernels are locally bounded, capturing **long-range dependencies** across distant regions of a high-resolution scene requires stacking many layers, yielding only an indirect, progressive expansion of effective context.
2. **The NLP Catalyst and Multimodal Unification:** Transformers demonstrated that global self-attention captures flexible long-range dependencies in language. Extending Transformers to images places vision and text inside one shared token-sequence framework, enabling **multimodal unification**.
3. **The Scaling Advantage:** On datasets exceeding $100\text{M}$ images, hard-coded local priors limit expressiveness, whereas minimal-bias ViTs continue scaling cleanly and outperform CNNs.

### The Patch-Based Revolution and the Hybrid Horizon

Treating individual pixels as Transformer tokens is intractable: a $224 \times 224$ image contains $50{,}176$ pixels, producing a global attention matrix of $50{,}176^2 \approx 2.52 \times 10^9$ entries per head per layer. ViTs resolve this by grouping pixels into **patches**:

1. **Partition:** Split the image into non-overlapping $16 \times 16$ patches, yielding $14 \times 14 = 196$ tokens on a $224 \times 224$ image and shrinking the attention matrix to $196^2 = 38{,}416$ entries ($>65{,}000\times$ reduction).
2. **Embed:** Flatten each patch across color channels and apply a shared linear projection into embedding dimension $D$.
3. **Encode Position:** Add learnable positional embeddings to preserve 2D spatial layout.
4. **Attend Globally:** Process the sequence with self-attention, providing a **global receptive field** from Layer $1$.

In practice, pure CNNs and pure ViTs are increasingly complemented by **hybrid architectures** (such as the **Swin Transformer**) using **adaptive receptive fields** that combine local windowed efficiency with hierarchical global context.

## ViT Architecture: From Pixels to Class Predictions

Introduced by Dosovitskiy et al. (2020) (*"An Image is Worth $16 \times 16$ Words"*), ViT retains the standard Transformer encoder unchanged and isolates vision-specific adaptation to the input tokenization front end.

### Patch Embedding: Bridging 2D Images and 1D Sequences

A Transformer encoder accepts a 2D sequence matrix of shape $(N, D)$, whereas an image tensor arrives as $\mathbf{X} \in \mathbb{R}^{C \times H \times W}$ ($C$ channels, height $H$, width $W$). **Patch embedding** performs this conversion linearly.

> [!abstract] Definition: Patch Embedding
> Given an input image $\mathbf{X} \in \mathbb{R}^{C \times H \times W}$ and a fixed patch size $P$ such that $P$ divides both $H$ and $W$, **patch embedding** partitions $\mathbf{X}$ into
> $$
> N = \frac{H \cdot W}{P^2}
> $$
> non-overlapping patches $\mathbf{x}_p^i \in \mathbb{R}^{P^2 \cdot C}$ for $i = 1, \dots, N$, flattens each patch into a $1\text{D}$ vector, and maps it linearly into a $D$-dimensional latent space via a learnable projection matrix $\mathbf{E} \in \mathbb{R}^{(P^2 \cdot C) \times D}$:
> $$
> \mathbf{e}_i = \mathbf{x}_p^i \mathbf{E} \in \mathbb{R}^{D}, \qquad i = 1, \dots, N.
> $$

Here $H \cdot W$ is the pixel count per spatial plane, $P^2$ is the pixel count per patch, $\mathbf{x}_p^i$ concatenates all $P^2$ pixels across $C$ channels, and the shared matrix $\mathbf{E}$ maps every flattened patch into latent dimension $D$ (e.g., $D = 768$ in ViT-Base). Both $H$ and $W$ must be **evenly divisible** by $P$ for non-overlapping tiling (though specialized variants occasionally employ overlapping patches).

> [!note] Overloaded Terms: "Token", "Embedding", and "Resolution vs. Patch Grid"
> - **Token:** In NLP, a discrete vocabulary ID; in ViT, a continuous vector representing one $P \times P$ pixel patch (or special token like `[CLS]`).
> - **Embedding:** In NLP, a discrete lookup table (`nn.Embedding`); in ViT, a continuous linear projection ($\mathbf{x}_p^i \mathbf{E}$) of raw pixel values.
> - **Image Resolution vs. Patch Grid Size:** Image resolution is pixel dimensions $(H, W)$ (e.g., $224 \times 224$), whereas patch grid size is $(H/P, W/P)$ (e.g., $14 \times 14$).

> [!example] Example: Computing Patch Count and Sequence Dimensions for ViT-Base
> Consider a standard RGB image of resolution $224 \times 224$ ($H = 224$, $W = 224$, $C = 3$) fed into a Vision Transformer with patch size $P = 16$ and embedding dimension $D = 768$.
>
> 1. Verify that the image can be partitioned cleanly into $16 \times 16$ patches, and compute the total number of patches $N$.
> 2. Determine the dimension of each flattened raw patch vector before linear projection.
> 3. Determine the shape of the token sequence matrix immediately after linear projection, and again after prepending the `[CLS]` token.

**Solution:**
1. Along both spatial axes,
   $$
   \frac{H}{P} = \frac{224}{16} = 14, \qquad \frac{W}{P} = \frac{224}{16} = 14.
   $$
   Both quotients are exact integers, yielding a $14 \times 14$ patch grid and
   $$
   N = \frac{H \cdot W}{P^2} = 14 \times 14 = 196 \text{ patches}.
   $$
2. Each $16 \times 16$ patch spans $C = 3$ channels, giving flattened raw vector dimension:
   $$
   P^2 \cdot C = 16 \times 16 \times 3 = 768.
   $$
3. Applying $\mathbf{E} \in \mathbb{R}^{768 \times 768}$ to all $196$ patches yields a sequence matrix of shape $(196, 768)$ (here $P^2 C = D = 768$ by coincidence, though $D$ is generally an independent hyperparameter). Prepending the `[CLS]` token produces an encoder input matrix of shape $(197, 768)$. $\blacksquare$

### The Learnable `[CLS]` Token: Global Image Representation

Because a Transformer encoder preserves sequence length rather than applying global spatial pooling, ViT adopts BERT's `[CLS]` convention to obtain a single image-level representation.

> [!abstract] Definition: Class (`[CLS]`) Token
> The **`[CLS]` token** is a single learnable embedding vector $\mathbf{x}_{\text{class}} \in \mathbb{R}^{D}$ prepended to the sequence of $N$ patch embeddings prior to entering the Transformer encoder, creating a total sequence length of $N + 1$. Its final encoder output state serves as the aggregated global image representation passed to the classification head.

Across encoder layers, multi-head self-attention allows $\mathbf{x}_{\text{class}}$ to attend selectively to informative patches and accumulate a global summary representation for classification.

### Position Embeddings: Injecting Spatial Structure

Pure self-attention is **permutation-invariant**: permuting the $N$ patch tokens leaves all pairwise interactions unchanged, erasing spatial structure. ViT restores spatial coordinates via learnable position embeddings.

> [!abstract] Definition: Learnable 1D Position Embeddings
> **Position embeddings** are a learnable matrix $\mathbf{E}_{\text{pos}} \in \mathbb{R}^{(N+1) \times D}$ added element-wise to the concatenated `[CLS]` and patch token embeddings to inject spatial structure into the permutation-invariant Transformer:
> $$
> \mathbf{z}_0 = \left[\mathbf{x}_{\text{class}};\; \mathbf{x}_p^1 \mathbf{E};\; \mathbf{x}_p^2 \mathbf{E};\; \dots;\; \mathbf{x}_p^N \mathbf{E}\right] + \mathbf{E}_{\text{pos}} \in \mathbb{R}^{(N+1) \times D}.
> $$

Unlike the fixed sinusoidal encodings of the 2017 NLP Transformer, $\mathbf{E}_{\text{pos}}$ is learned end-to-end via backpropagation. Although indexed as a flat 1D vector of length $N + 1$, optimization recovers 2D row, column, and proximity structure directly from data.

<video src="dl_w07_patch_tokenization_flow.webm" autoplay loop muted playsinline></video>

> [!note] Clarifying Patch Flattening and Token Interaction
> ViT does not tokenize individual pixels or scan along $x$- and $y$-axes separately; each token is a flattened $P \times P$ patch vector, and all patch tokens interact simultaneously via global self-attention.

### The Complete ViT Technical Pipeline

1. **Patchify & Flatten:** Partition $\mathbf{X} \in \mathbb{R}^{C \times H \times W}$ into $N = HW / P^2$ non-overlapping $P \times P$ patches $\mathbf{x}_p^i \in \mathbb{R}^{P^2 \cdot C}$.
2. **Linear Projection:** Map each patch via shared $\mathbf{E} \in \mathbb{R}^{(P^2 \cdot C) \times D}$.
3. **Prepend `[CLS]` & Add Position Embeddings:** Form $\mathbf{z}_0 \in \mathbb{R}^{(N+1) \times D}$.
4. **Transformer Encoder Stack:** Process $\mathbf{z}_0$ through $L$ encoder blocks using **Layer Normalization ($\operatorname{LN}$)**, **Multi-Head Self-Attention ($\operatorname{MHSA}$)**, a position-wise **MLP**, and residual connections:
   $$
   \begin{aligned}
   \mathbf{z}'_\ell &= \operatorname{MHSA}(\operatorname{LN}(\mathbf{z}_{\ell-1})) + \mathbf{z}_{\ell-1}, \\
   \mathbf{z}_\ell &= \operatorname{MLP}(\operatorname{LN}(\mathbf{z}'_\ell)) + \mathbf{z}'_\ell.
   \end{aligned}
   $$
   Unlike the 2017 Post-Norm Transformer (where $\operatorname{LN}$ followed residual addition), ViT uses **Pre-Norm** placement ($\operatorname{LN}$ prior to each sub-layer), preserving an unobstructed residual identity path that stabilizes deep encoder optimization.
5. **MLP Classification Head:** Pass the final `[CLS]` state $\mathbf{z}_L^0 \in \mathbb{R}^D$ through $\operatorname{LN}$ and an MLP classification head (with standard activations such as ReLU, Leaky ReLU, Sigmoid, Tanh, or Softmax at output) trained end-to-end via backpropagation.

![[dl_w07_vit_encoder_pipeline.webp]]

> [!summary] Key Takeaways from Section 7.1
> - **CNNs vs. ViTs:** CNNs leverage hard-coded spatial locality and translation equivariance for small-data efficiency; ViTs use global self-attention that scales superiorly beyond $100\text{M}$ images.
> - **Patch Embedding:** Non-overlapping $P \times P$ patchification and linear projection convert 2D images into 1D token sequences while avoiding pixel-level quadratic blowup.
> - **`[CLS]` & Position Embeddings:** `[CLS]` aggregates a global representation while learnable 1D position embeddings break permutation invariance.
> - **Pre-Norm Encoder Stack:** After tokenization, ViT relies strictly on standard Pre-Norm Transformer encoder blocks, while hybrid successors like Swin reintroduce local efficiency.

Converting an image into $N$ patch tokens exposes two immediate challenges: the $\mathcal{O}(N^2)$ scaling of global attention at high resolutions and the high data requirement of prior-free encoders.

---

# 7.2 Self-Attention and Training Vision Transformers

## Self-Attention for Images

### The Query–Key–Value ($\mathbf{Q}, \mathbf{K}, \mathbf{V}$) Mechanism for Visual Tokens

Visual self-attention applies scaled dot-product attention across the projected patch token sequence so each patch aggregates context globally across the image.

> [!abstract] Definition: Visual Self-Attention ($\mathbf{Q}, \mathbf{K}, \mathbf{V}$)
> For a sequence of $N$ patch token embeddings linearly projected into **Queries** $\mathbf{Q} \in \mathbb{R}^{N \times d_k}$, **Keys** $\mathbf{K} \in \mathbb{R}^{N \times d_k}$, and **Values** $\mathbf{V} \in \mathbb{R}^{N \times d_v}$ (with key/query dimension $d_k$ and value dimension $d_v$), scaled dot-product self-attention computes context-aware token representations as
> $$
> \operatorname{Attention}(\mathbf{Q}, \mathbf{K}, \mathbf{V}) = \operatorname{softmax}\!\left(\frac{\mathbf{Q}\mathbf{K}^\top}{\sqrt{d_k}}\right)\mathbf{V},
> $$
> where:
> - **Query ($\mathbf{Q}$):** Represents *what this patch is looking for* in other patches.
> - **Key ($\mathbf{K}$):** Represents *what this patch offers* to match incoming queries.
> - **Value ($\mathbf{V}$):** Holds the *actual visual information* to be extracted and aggregated.

Computation proceeds in four steps: (1) pairwise dot products $\mathbf{Q}\mathbf{K}^\top \in \mathbb{R}^{N \times N}$, (2) variance scaling by $1/\sqrt{d_k}$ to prevent softmax saturation, (3) row-wise softmax normalization, and (4) weighted aggregation against $\mathbf{V}$. For instance, a beak patch queries matching keys on feather, eye, and wing patches across the frame while assigning near-zero weight to background sky.

> [!note] How Self-Attention Handles Localized Blur and Noise
> Dynamic attention weighting lets ViTs focus on informative semantic regions while down-weighting blank regions or localized blur/noise; however, severe whole-image degradation still degrades performance ("garbage in, garbage out").

### The Global Attention Bottleneck: Quadratic Complexity

Because $\mathbf{Q}\mathbf{K}^\top$ has shape $N \times N$, both memory and compute scale as $\mathcal{O}(N^2)$. Doubling $N$ quadruples attention cost; doubling both image height $H$ and width $W$ quadruples $N$, increasing attention cost by $4^2 = 16\times$.

> [!warning] The High-Resolution Bottleneck
> Quadratic $\mathcal{O}(N^2)$ attention complexity severely restricts real-time inference on high-resolution imagery in domains such as **medical imaging** and **satellite analysis**.

> [!example] Example: Quantifying the Quadratic Attention Bottleneck at High Resolution
> Consider a high-resolution $512 \times 512$ image.
>
> 1. If every individual pixel were treated directly as a token, how many tokens $N_{\text{pix}}$ would be created, and how many entries would the resulting global attention matrix contain?
> 2. If the same $512 \times 512$ image is instead tokenized into non-overlapping $16 \times 16$ patches, how many patch tokens $N_{\text{patch}}$ are created, and how many entries are in its global attention matrix?
> 3. Compare the two scales and explain the practical consequence for high-resolution deployment.

**Solution:**
1. Pixel-level tokenization yields
   $$
   N_{\text{pix}} = 512 \times 512 = 262{,}144 \text{ tokens},
   $$
   requiring a global attention matrix of
   $$
   N_{\text{pix}}^2 = (262{,}144)^2 = 68{,}719{,}476{,}736 \approx 6.87 \times 10^{10} \text{ entries},
   $$
   which is infeasible for real-time GPU execution.
2. With $16 \times 16$ patches, token count drops by $16^2 = 256$:
   $$
   N_{\text{patch}} = \frac{512 \times 512}{16^2} = 32 \times 32 = 1{,}024 \text{ tokens},
   $$
   yielding an attention matrix of
   $$
   N_{\text{patch}}^2 = (1{,}024)^2 = 1{,}048{,}576 \approx 1.05 \times 10^{6} \text{ entries}.
   $$
3. Patchification reduces matrix size by $256^2 = 65{,}536\times$, yet moving from $224 \times 224$ ($38{,}416$ entries) to $512 \times 512$ ($1.05 \times 10^6$ entries) still scales cost by $>27\times$. Multi-megapixel medical or satellite images re-trigger the $\mathcal{O}(N^2)$ bottleneck, motivating linear sub-quadratic attention. $\blacksquare$

![[dl_w07_attention_complexity_scaling.webp]]

### Exploiting Spatial Regularity: Foveal Vision and Window-Based Attention

Natural images exhibit strong local spatial correlation. Analogous to **human foveal vision**—where the high-acuity retinal fovea inspects scenes via directed local fixations rather than resolving every detail globally at once—**window-based self-attention** restricts interaction locally:

1. **Partition** the 2D patch grid into fixed-size non-overlapping local windows (e.g., $7 \times 7$ patches).
2. **Compute Window Self-Attention** independently within each window.
3. **Merge Window Outputs** back onto the 2D spatial grid.

Holding window size constant fixes per-window attention cost as a constant; doubling total tokens $N$ merely doubles the number of windows, reducing asymptotic complexity from $\mathcal{O}(N^2)$ to **$\mathcal{O}(N)$**.

### Advanced Efficient Attention: Shifted Windows and Neighborhood Attention

Fixed non-overlapping windows prevent cross-boundary communication across depth. Two mechanisms restore global information flow while preserving $\mathcal{O}(N)$ complexity:

- **Shifted Windows (Swin Transformer):** Layer $\ell$ computes attention in a regular non-overlapping grid; Layer $\ell + 1$ applies a **cyclic boundary shift** of the window partition by half a window stride along both axes (e.g., shifting an $8 \times 8$ grid of $4 \times 4$ windows by $2$ patches), bridging adjacent boundary tokens across alternating layers at zero asymptotic overhead.
- **Neighborhood Attention (NAT):** Each token attends to a fixed-size local neighborhood centered on itself (e.g., $3 \times 3$ or $7 \times 7$ surrounding patches). Overlapping neighborhoods propagate context across layers while maintaining translation-friendly locality and constant per-token receptive field.

> [!note] Overloaded Term: "Shifted Window" vs. "Sliding Window"
> A CNN *sliding window* evaluates overlapping receptive fields at every position *within* a single layer. Swin's *shifted window* uses **non-overlapping** partitions within each layer for hardware efficiency and shifts the partition *once between consecutive layers*.

<video src="dl_w07_swin_shifted_windows.webm" autoplay loop muted playsinline></video>

| Attention Pattern | Receptive Field (Single Layer) | Complexity w.r.t. $N$ | Cross-Region Communication | Primary Strength |
| :--- | :--- | :--- | :--- | :--- |
| **Global Self-Attention (ViT)** | Entire image | $\mathcal{O}(N^2)$ | Direct all-to-all in every layer | Maximum global flexibility at moderate resolution |
| **Local Window Attention** | Fixed non-overlapping window | $\mathcal{O}(N)$ | None across window boundaries | Fast linear scaling on high-resolution inputs |
| **Shifted Window Attention (Swin)** | Local window (shifted alternately) | $\mathcal{O}(N)$ | Cyclic cross-window links every other layer | Linear cost with progressive global receptive field |
| **Neighborhood Attention (NAT)** | Fixed token-centered neighborhood | $\mathcal{O}(N)$ | Overlapping neighborhoods across tokens/layers | Preserves strict spatial locality & constant receptive field |

## Training Vision Transformers

### The Data-Hungry Reality and Scaling Laws

Lacking convolutional spatial priors, scratch-trained ViTs must learn 2D geometry, local strokes, and translation structure directly from data—lagging CNNs on small datasets under standard training recipes. Large-scale pretraining on **ImageNet-21K** ($14\text{M}$ labeled images, $\sim 21{,}000$ classes) or **JFT-300M** ($300\text{M}$ images) unlocks smooth **scaling laws** where ViT performance improves consistently with joint increases in parameters and data:

- **Supervised Pretraining:** High representation quality on massive labeled corpora (ImageNet-21K, JFT-300M), at high annotation and compute cost.
- **Self-Supervised Pretraining:** Generates supervisory targets directly from unlabeled images (e.g., **masked autoencoding**) when labels are scarce, as in medical or satellite domains.

### Pretraining Strategies for Efficiency

1. **Masked Autoencoding (MAE):** Adapts BERT's MLM to images by masking up to **$75\%$** of patches and reconstructing missing patches from the visible $25\%$. Because adjacent image patches are spatially redundant, a $15\%$ mask ratio would permit trivial local interpolation; $75\%$ masking forces global semantic and geometric modeling without labels.
2. **Knowledge Distillation:** Trains a compact *student* (e.g., **TinyViT**) to match the soft output probability distributions (*soft targets*) of a high-capacity *teacher* (e.g., **DeiT-III**), transferring inter-class similarity structure absent in one-hot labels.
3. **Resolution Curriculum:** Pretrains at lower resolution (e.g., $192 \times 192$, yielding $144$ patches and $20{,}736$ attention entries at $P=16$) before fine-tuning at target resolution ($224 \times 224$, $196$ patches, $38{,}416$ entries), nearly halving early quadratic attention memory and accelerating convergence.

### Data Augmentation: Pushing ViTs Toward Shape Over Color

Without edge-detecting convolutional priors, ViTs are prone to **shortcut learning** on superficial color or texture cues. **Geometric** (crops, rotations) and **photometric** (color/intensity) augmentations expand effective data diversity and bias representations toward global shape:

- **Color Jittering (Blurring, Grayscaling, Solarization):** Perturbs textures and hues; **solarization** inverts intensities above a brightness threshold, preserving object silhouettes while disrupting raw surface color shortcuts.
- **Random Cropping:** Samples multi-scale object framings with calibrated offsets preserving the primary subject.
- **RandAugment and MixUp:** **RandAugment** applies randomized transformation pipelines of tunable magnitude; **MixUp** linearly interpolates two images and their one-hot targets (e.g., $0.7\text{ cat} + 0.3\text{ dog}$), smoothing decision boundaries. Augmentation intensity scales inversely with dataset size.

### Regularization and Training Stability for Deep ViTs

Scaling ViT depth to $\ge 32$ layers (e.g., **ViT-H**) induces layer co-adaptation and residual signal explosion.

> [!abstract] Definition: Stochastic Depth and LayerScale
> - **Stochastic Depth:** A regularization technique that randomly drops (skips) entire Transformer encoder layers during each training step, forcing every layer to learn independent, meaningful representations rather than co-adapting lazily.
> - **LayerScale:** A stabilization mechanism that multiplies each residual sub-layer's output by learnable per-channel scaling weights, smoothing gradient flow and preventing training divergence in very deep ViTs (e.g., $\ge 32$ layers).

LayerScale inserts a learnable diagonal vector $\operatorname{diag}(\lambda_1, \dots, \lambda_D)$ initialized near zero before each residual addition (e.g., $\mathbf{z}'_\ell = \mathbf{z}_{\ell-1} + \operatorname{diag}(\lambda_1, \dots, \lambda_D)\,\operatorname{MHSA}(\operatorname{LN}(\mathbf{z}_{\ell-1}))$), keeping deep blocks near-identity early in training for stable gradient propagation. End-to-end ViT training follows:

$$
\text{Dataset} \longrightarrow \text{Augmentation} \longrightarrow \text{Patch Tokenization} \longrightarrow \text{Transformer Encoder (Stochastic Depth + LayerScale)} \longrightarrow \text{Pretraining / Fine-Tuning}.
$$

> [!summary] Key Takeaways from Section 7.2
> - **Visual Self-Attention:** $\mathbf{Q}, \mathbf{K}, \mathbf{V}$ attention yields global patch interaction at $\mathcal{O}(N^2)$ cost; windowed, shifted-window (Swin), and neighborhood (NAT) attention reduce complexity to $\mathcal{O}(N)$.
> - **Data & Pretraining Efficiency:** MAE ($75\%$ masking), knowledge distillation (DeiT-III $\to$ TinyViT), and resolution curricula ($192^2 \to 224^2$) reduce label and compute demands.
> - **Augmentation & Stability:** Color jittering, cropping, RandAugment, and MixUp mitigate color shortcuts, while Stochastic Depth and LayerScale stabilize deep ViTs.

Next, Section 7.3 benchmarks CNNs against ViTs across data regimes and examines how **DeiT**, **Swin**, and **hybrid architectures** resolve vanilla ViT's data and multi-scale limitations.

---

# 7.3 Vision Transformer Variants and Performance Comparison

## CNNs vs. Vision Transformers

### Inductive Bias: Baked-In Spatial Priors vs. Learned Global Correlations

- **CNNs (Strong Spatial Inductive Bias):** Hard-code **spatial locality** and **translation equivariance** via shared sliding kernels, multiplying effective sample efficiency on small datasets by preventing redundant re-learning across spatial coordinates.
- **ViTs (Minimal Inductive Bias):** Allow all-to-all global interaction from Layer $1$. While requiring substantial data to learn geometric structure, removing local kernel constraints prevents early accuracy saturation at scale.

### Performance Comparison Across Regimes

- **Small Data Regime:** CNNs outperform scratch-trained ViTs due to built-in locality and translation priors.
- **Large Data Regime:** Pretrained on ImageNet-21K or JFT-300M, ViTs surpass CNNs and continue scaling with data and capacity.
- **Robustness:** Global shape aggregation makes ViTs more robust than local CNNs against noise, corruptions, and **distribution shifts** (statistical shifts in lighting, weather, sensors, or style between training and test domains).

| Dimension | Convolutional Neural Networks (CNNs) | Vision Transformers (ViTs) |
| :--- | :--- | :--- |
| **Inductive Bias** | Strong (baked-in spatial locality & translation equivariance) | Minimal (learns all spatial correlations from data) |
| **Small-Data Regime** | **Winner** — strong priors compensate for scarce examples | Struggles from scratch without pretraining or distillation |
| **Large-Data Scaling** | Saturates earlier under rigid local receptive fields | **Winner** — scales almost linearly on ImageNet-21K / JFT-300M |
| **Data Efficiency** | High on small/mid-sized datasets | Requires massive pretraining (or strong augmentation/distillation) |
| **Long-Range Dependencies** | Requires stacking many layers; expensive and indirect | Direct global interaction from the very first layer |
| **Robustness (Noise & Shifts)** | More sensitive to local perturbations and corruptions | **More robust** against noise, corruptions, and distribution shifts |
| **Ideal Deployment Regime** | Edge devices, resource-constrained & small-data tasks | Large-scale recognition, transfer learning, foundation models |

![[dl_w07_cnn_vs_vit_scaling.webp]]

### Hybrid Architectures: Combining Local Textures and Global Context

**Hybrid architectures** (**CvT**, **CoAtNet**, **EfficientViT**) pair an early *convolutional stem* (extracting fine local textures with strong spatial priors) with deep Transformer encoder blocks for global reasoning, achieving strong accuracy across data regimes.

> [!note] Practical Complexity of Hybrid Models
> Combining convolutional stems with Transformer blocks increases architectural complexity and deployment footprint, trading simplicity for cross-regime accuracy.

## Vision Transformer Variants

### Original Vision Transformer (ViT)

Vanilla ViT uses $16 \times 16$ patches and global MHSA at a single constant spatial resolution across all $L$ layers, leaving two limitations: (1) dependence on JFT-scale pretraining, and (2) $\mathcal{O}(N^2)$ attention cost plus single-scale features ill-suited for **dense prediction** tasks (object detection, semantic segmentation) that require multi-scale feature pyramids.

### DeiT: Data-Efficient Image Transformers

**DeiT** eliminates JFT-scale pretraining requirements by transferring convolutional priors from a pretrained CNN teacher.

> [!abstract] Definition: DeiT Knowledge Distillation Mechanism
> **DeiT (Data-Efficient Image Transformer)** augments the standard ViT input sequence with a dedicated learnable **distillation token** (alongside the `[CLS]` token) so the Transformer student learns to match the soft-label predictions of a pretrained **CNN teacher** via knowledge distillation—absorbing convolutional inductive biases without needing JFT-scale pretraining.

Adding `[DIST]` yields sequence length $N + 2$; `[CLS]` trains against ground-truth hard labels while `[DIST]` trains against the CNN teacher's soft predictions. Combined with strong augmentation and regularization, DeiT trains competitively from scratch on **ImageNet-1K** ($1.28\text{M}$ images).

> [!note] Overloaded Term: "Knowledge Distillation" (DistilBERT vs. DeiT)
> In DistilBERT (Week 6), distillation performs *model compression* within the same architecture family (Transformer $\to$ smaller Transformer). In **DeiT**, distillation performs **cross-architecture inductive bias transfer** (CNN teacher $\to$ ViT student), injecting spatial locality and equivariance via soft targets.

### Swin Transformer: Hierarchical Feature Maps and Shifted Windows

The **Swin Transformer** (**S**hifted **win**dow) constructs a multi-scale **hierarchical feature pyramid** suitable for dense prediction backbones via three mechanisms:

1. **Hierarchical Feature Maps (4 Stages):** Starts with fine-grained patches and progressively coarsens resolution across four stages.
2. **Patch Merging:** Between stages, concatenates each $2 \times 2$ neighborhood of $C$-dimensional patch tokens into a $4C$-dimensional vector and linearly projects to $2C$ channels—halving height and width ($4\times$ token reduction) while doubling channel depth (analogous to stride-$2$ convolutional downsampling).
3. **Local Window Attention + Shifted Windows:** Restricts attention to fixed $M \times M$ windows ($\mathcal{O}(N)$ complexity) and shifts window partitions by $\lfloor M/2 \rfloor$ patches in alternating layers to build cross-window global receptive fields over depth at zero asymptotic cost.

> [!example] Example: Comparing Attention Complexity — Global ViT vs. Swin Windowed Attention
> Consider a feature map containing $N = H_f \times W_f$ patch tokens. Compare the asymptotic number of pairwise token interactions computed in a single self-attention layer under:
>
> 1. **Standard ViT Global Self-Attention** across all $N$ tokens.
> 2. **Swin Local Windowed Self-Attention**, where the feature map is partitioned into non-overlapping square windows of fixed size $M \times M$ (so each window contains $M^2$ tokens, with $M$ held constant as image resolution grows).

**Solution:**
Let $H_f, W_f$ be the feature map dimensions ($N = H_f W_f$) and $M$ the fixed window side length (e.g., $M = 7$).
1. **Global Self-Attention:** Every token attends to all $N$ tokens, producing an $N \times N$ score matrix with $N^2$ pairwise interactions:
   $$
   \text{Cost}_{\text{global}} = \mathcal{O}(N^2).
   $$
2. **Local Windowed Self-Attention:** Each $M \times M$ window contains $M^2$ tokens, requiring $(M^2)^2 = M^4$ pairwise interactions per window. Partitioning $N$ tokens into $N / M^2$ non-overlapping windows yields total work:
   $$
   \text{Cost}_{\text{window}} = \underbrace{\left(\frac{N}{M^2}\right)}_{\text{number of windows}} \cdot \underbrace{(M^2)^2}_{\text{interactions per window}} = M^2 N.
   $$
   Because $M$ is constant as resolution scales, $M^2$ is constant (e.g., $49$), giving linear scaling:
   $$
   \text{Cost}_{\text{window}} = \mathcal{O}(M^2 N) = \mathcal{O}(N).
   $$
   Shifting the window partition by $\lfloor M/2 \rfloor$ in alternating layers preserves this $\mathcal{O}(N)$ complexity. $\blacksquare$

### Choosing the Right Architecture: Practical Decision Guide

| Architecture | Core Mechanism | Attention Complexity | Best Suited For |
| :--- | :--- | :--- | :--- |
| **CNN** | Sliding local kernels + pooling | Local (linear in pixels) | Edge deployment, small datasets, strong local priors |
| **Original ViT** | $16 \times 16$ patches + single-scale global MHSA | $\mathcal{O}(N^2)$ | Very large-scale datasets (e.g., ImageNet-21K/JFT-300M) & global image classification |
| **DeiT** | ViT + distillation token from CNN teacher | $\mathcal{O}(N^2)$ | Limited/medium datasets (ImageNet-1K scale) without JFT-scale pretraining |
| **Swin Transformer** | 4-stage feature pyramid + patch merging + shifted windows | $\mathcal{O}(N)$ | High-resolution images, object detection, semantic segmentation (dense prediction) |
| **Hybrid (CvT, CoAtNet, EfficientViT)** | Early CNN layers + deep Transformer blocks | Hybrid | Bridging local texture efficiency and global reasoning across diverse data regimes |

> [!summary] Key Takeaways from Section 7.3
> - **Data Regime Trade-Off:** CNNs dominate small-data and edge tasks via built-in priors; ViTs excel at massive scale and under distribution shifts.
> - **DeiT:** Transfers CNN inductive bias into a ViT student via a `[DIST]` token, reaching strong accuracy on ImageNet-1K.
> - **Swin:** Combines 4-stage pyramids, patch merging, and shifted windows for $\mathcal{O}(N)$ dense prediction.
> - **Hybrids:** Merge early convolutional locality with deep Transformer context at higher architectural complexity.

With data-efficient (DeiT) and linear-scaling multi-scale (Swin) variants established, Section 7.4 examines how this token-based backbone generalizes across medical, geospatial, and video modalities.

---

# 7.4 Applications of Vision Transformers

## From Language to Vision: An Architecture-Agnostic Backbone

Once a signal is tokenized into $D$-dimensional vectors with positional embeddings, the Transformer encoder is **architecture-agnostic across modalities**. Every deployment balances **computational cost against global contextual reasoning**, favoring ViTs where distant correlations determine semantic meaning.

## Medical Imaging: Precision Diagnostics

Digital clinical scans (**MRI**, **X-rays**) often require long-range anatomical comparisons (e.g., bilateral lung symmetry or mass-to-organ geometry) that small convolutional kernels cannot link directly:

- **Patch-Level Mapping:** Supports tumor **segmentation** and anomaly detection by mapping patch tokens to dense pixel predictions.
- **Global Anatomical Context:** Links distant anatomical structures in parallel from Layer $1$.
- **Organ Boundary Delineation:** Outperforms localized CNNs when tracing contiguous organ boundaries against surrounding tissue.

### Real-World Clinical Deployment and Governance

1. **Domain-Specific Models Over Generic Pretraining:** Natural-image backbones (cats, vehicles) suffer severe domain shift on radiology scans. While open-source medical checkpoints (e.g., Hugging Face) support prototyping, healthcare institutions typically train proprietary models on curated internal clinical cohorts and reuse them across workflows.
2. **Downstream Software Integration:** ViTs do not reside inside physical MRI/X-ray scanner hardware; scanners write imagery to hospital storage or secure cloud repositories, and the model runs in the downstream clinical software pipeline prior to reporting.
3. **Human-in-the-Loop Validation:** Clinical ethics and regulation prohibit fully autonomous diagnosis in high-stakes healthcare and finance; licensed physicians or radiologists must validate AI outputs before patient release.

## Remote Sensing: Earth Observation at Scale

Satellite imagery covers wide terrain with **multiple spectral bands** ($C > 3$, e.g., near-infrared and thermal channels alongside RGB). Because patch projection $\mathbf{E} \in \mathbb{R}^{(P^2 \cdot C) \times D}$ flattens all $C$ channels per patch, multi-spectral adaptation requires adjusting only input channel width $C$:

- **Land Cover Classification:** Distinguishes forest, urban, water, and agricultural zones over wide geographic spans.
- **Disaster Assessment:** Maps flood damage and wildfire extent rapidly post-event.
- **High Spatial Consistency:** Global attention (often paired with linear-time Swin backbones on ultra-high-resolution tiles) enforces consistent classification across heterogeneous terrain.

## Video Understanding: Extending ViTs to Space and Time (ViViT)

Static 2D ViTs omit temporal motion across frames. **ViViT (Video Vision Transformer)** extends ViT to $(T, H, W)$ video clips using **spatiotemporal tokens**:

- **3D Tubelets:** Extracts $t \times h \times w$ volumetric blocks spanning $t$ consecutive frames and linearly projects each tubelet into a $D$-dimensional embedding encoding appearance and short-term motion.
- **Temporal Attention Blocks:** Models action evolution across frames for **activity recognition**. Because full all-to-all attention across all space-time tokens scales quadratically in their product, **factorizing** spatial and temporal attention keeps compute tractable.

![[dl_w07_vivit_tubelet_tokenization.webp]]

| Application Domain | Representative Tasks | Why Global Self-Attention Wins Over Local CNNs | Key Adaptations & Practical Considerations |
| :--- | :--- | :--- | :--- |
| **Medical Imaging** | Tumor segmentation, anomaly detection, organ boundary delineation (MRI, X-ray) | Subtle pathologies span distant anatomical regions across full scans | Domain-specific training; cloud/software pipeline deployment; mandatory physician validation |
| **Remote Sensing** | Land cover classification (forest, urban, water, agriculture), flood/wildfire disaster assessment | Maintains consistent reasoning across enormous geographic extent & heterogeneous terrain | Multi-spectral inputs; high-resolution efficiency (e.g., Swin) |
| **Video Understanding** | Activity and action recognition across frames | Links how objects and actions evolve temporally across entire video sequences | **ViViT**: 3D tubelet embeddings + temporal attention blocks |

> [!summary] Key Takeaways from Section 7.4
> - **Modality Agnosticism:** Tokenized patches or tubelets enable identical Transformer encoders to capture long-range structure across radiology, remote sensing, and video (**ViViT**).
> - **Deployment Governance:** Production pipelines require domain-specific training, software-layer integration, compute-vs-context balancing, and mandatory human-in-the-loop oversight in regulated domains.

Section 7.5 translates these architectural equations into PyTorch code via a from-scratch `SimpleViT` implementation and pretrained `vit_b_16` transfer learning on CIFAR-10.

---

# 7.5 Experiential Learning: Building and Fine-Tuning Vision Transformers in PyTorch

## Problem Framing and Setup

`Module_7_EL_.ipynb` implements two complementary PyTorch workflows:
1. **`SimpleViT` (From Scratch):** Custom convolutional patch embedding, `[CLS]` token, learnable positional embeddings, Transformer encoder stack, and MLP head verified on synthetic image tensors.
2. **`vit_b_16` (Transfer Learning):** ImageNet-pretrained `torchvision` backbone with frozen encoder weights and a fine-tuned linear head on flattened CIFAR-10 CSV pixel data.

> [!note] From-Scratch vs. Pretrained in Industry
> Production systems overwhelmingly adopt **pretrained ViT backbones** (`torchvision` / Hugging Face) for compute and data efficiency; building a minimal ViT from scratch clarifies tensor shapes and architectural debugging.

### Environment Setup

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

A `nn.Conv2d(in_channels=C, out_channels=D, kernel_size=P, stride=P)` layer executes non-overlapping patch extraction, flattening, and linear projection $\mathbf{x}_p^i \mathbf{E} + \mathbf{b}$ in a single fused kernel: each of the $D$ filters has shape $(C, P, P)$ ($P^2 C$ weights matching one column of $\mathbf{E}$), and `stride=P` steps disjointly across tiles, mapping `(B, C, H, W)` $\to$ `(B, D, H/P, W/P)`. Calling `.flatten(2).transpose(1, 2)` collapses the spatial grid into $N = (H/P)(W/P)$ tokens and yields `(B, N, D)` for `batch_first=True` Transformer blocks.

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

`SimpleViT` enforces `assert img_size % patch_size == 0`, registers `cls_token` and `pos_embed` as trainable `nn.Parameter` tensors, broadcasts `cls_token` across batch size $B$ via `.expand(B, -1, -1)`, processes `(B, N + 1, embed_dim)` through a $4$-layer `nn.TransformerEncoder` (`batch_first=True`), and extracts `x[:, 0]` into `nn.LayerNorm` + `nn.Linear`.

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

**ViT-Base/16** (`vit_b_16`, Base capacity, $16 \times 16$ patches, $D = 768$) is loaded with `ViT_B_16_Weights.DEFAULT`. For **linear probing**, we freeze all backbone parameters (`param.requires_grad = False`) and replace `vit.heads.head` with a trainable `nn.Linear(in_features, num_classes)`.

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

Each row of the S3 CIFAR-10 `train.csv` holds `label` and $3{,}072$ pixel intensities (`pixel_0`–`pixel_3071`) representing $3 \times 32 \times 32$ values in $[0, 255]$.

> [!warning] Mandatory Input Resolution Matching for Pretrained ViTs
> Pretrained `vit_b_16` stores fixed learnable position embeddings of shape $(1, 197, 768)$ for $224 \times 224$ inputs ($14 \times 14 = 196$ patches $+ 1$ `[CLS]`). Unresized $32 \times 32$ images yield only $2 \times 2 = 4$ patches ($5$ tokens), causing a shape mismatch against $\mathbf{E}_{\text{pos}}$. Inputs must be resized to $(224, 224)$ and ImageNet-normalized (`mean=[0.485, 0.456, 0.406]`, `std=[0.229, 0.224, 0.225]`).

`PixelCSVDataset` reshapes rows via `.view(3, 32, 32) / 255.0`, applies transforms, and trains only `model.heads.head.parameters()` using `AdamW` ($\eta = 10^{-3}$) and `nn.CrossEntropyLoss()` on `max_samples=20` (`batch_size=4`, $2$ epochs).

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

| Epoch | Batch $1/5$ | Batch $2/5$ | Batch $3/5$ | Batch $4/5$ | Batch $5/5$ | Epoch Mean Loss |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Epoch $1/2$** | $1.9917$ | $2.4520$ | $1.9911$ | $2.8309$ | $2.0250$ | $2.2581$ |
| **Epoch $2/2$** | $1.7692$ | $1.5984$ | $1.4494$ | $1.1455$ | $1.2655$ | $1.4456$ |

- **Epoch 1:** Mean loss ($2.2581$) hovers near the uniform $10$-class random-guess cross-entropy baseline ($\ln 10 \approx 2.3026$) with high variance over size-$4$ batches.
- **Epoch 2:** Mean loss drops $36.0\%$ to $1.4456$, decreasing across batches $1$–$4$ ($1.7692 \to 1.1455$) before a minor uptick to $1.2655$ on batch $5$, confirming rapid adaptation of frozen ImageNet features and demonstrating that active loss monitoring is required to choose epoch budgets.

### Inference and Prediction Visualization

`test_and_visualize_predictions` sets `model.eval()` and `torch.no_grad()`, prepends a batch axis via `.unsqueeze(0)`, computes `F.softmax(outputs, dim=1)` and `torch.topk(probabilities, 1)`, inverts normalization (`image_tensor * std + mean`), clamps to $[0, 1]$, and permutes `(C, H, W)` $\to$ `(H, W, C)` for `matplotlib`.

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

1. **Convolutional Patch Projections:** `nn.Conv2d` with `kernel_size = stride = patch_size` executes non-overlapping patch extraction and linear projection in a single vectorized layer.
2. **`[CLS]` Token Pooling:** A learnable summary token aggregates global image semantics via self-attention without spatial pooling.
3. **Feature Extractor Freezing (Linear Probing):** Freezing the `vit_b_16` backbone and training only `vit.heads.head` achieves rapid convergence with minimal overfitting risk on small datasets.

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

Across Weeks 1 through 7, models primarily addressed **discriminative** mappings from inputs to labels or masks (with Week 6's autoregressive LLMs introducing sequence generation). **Week 8** transitions into **Generative Modeling**—learning the underlying data distribution $P(X)$ via **Autoencoders** and **Variational Autoencoders (VAEs)** to compress, reconstruct, and synthesize novel data.

---

# Skeleton Index

## 7.1 Introduction to Vision Transformers and Their Architecture

### From CNNs to Vision Transformers

**The CNN Era: Localized Feature Extraction**
- Explain the three defining architectural properties of CNNs and how they construct feature hierarchies.
- Distinguish translation equivariance from translation invariance, and disambiguate architectural inductive bias from neuron bias and statistical estimator bias.
- Analyze why CNNs are efficient on small and mid-sized datasets.

**Three Motivations for Moving Beyond CNNs**
- Identify the three primary motivations that drove the transition from CNNs to Vision Transformers.
- Define receptive field and explain why CNNs struggle with long-range dependencies compared to global self-attention.
- Explain why extending Transformers from language to vision enables multimodal unification, and analyze how dataset scale changes the relative performance of CNNs versus Vision Transformers.

**The Patch-Based Revolution and the Hybrid Horizon**
- Explain why treating individual pixels directly as Transformer tokens is computationally intractable, and outline the four conceptual steps that convert a 2D image into tokens for global self-attention.
- Explain why the vision field is moving toward hybrid architectures and adaptive receptive fields, citing a flagship example.

### ViT Architecture: From Pixels to Class Predictions

**Patch Embedding: Bridging 2D Images and 1D Sequences**
- Define patch embedding mathematically for an input image $\mathbf{X} \in \mathbb{R}^{C \times H \times W}$ with patch size $P$ and embedding dimension $D$, interpreting every symbol, numerator, and denominator.
- State the divisibility constraint between image dimensions and patch size, and contrast the vision meanings of "token", "embedding", and "image resolution vs. patch grid size" against their NLP or general usage.
- **Worked Example (Computing Patch Count and Sequence Dimensions for ViT-Base):** Consider a standard RGB image of resolution $224 \times 224$ ($H = 224$, $W = 224$, $C = 3$) fed into a Vision Transformer with patch size $P = 16$ and embedding dimension $D = 768$. (1) Verify that the image can be partitioned cleanly into $16 \times 16$ patches, and compute the total number of patches $N$. (2) Determine the dimension of each flattened raw patch vector before linear projection. (3) Determine the shape of the token sequence matrix immediately after linear projection, and again after prepending the `[CLS]` token.

**The Learnable `[CLS]` Token: Global Image Representation**
- Explain why standard Transformers lack an inherent image-level summary mechanism compared to CNNs.
- Define the `[CLS]` token, state how it modifies sequence length, and describe how it aggregates global context for classification across encoder layers.

**Position Embeddings: Injecting Spatial Structure**
- Explain why self-attention is permutation-invariant and what fails if positional information is omitted.
- Define learnable 1D position embeddings, write the input sequence equation $\mathbf{z}_0$ (interpreting every matrix and dimension), and contrast ViT's learnable embeddings against fixed sinusoidal encodings.
- Clarify the distinction between pixel-level tokenization, axis-separate scanning, and flattened patch tokenization.

**The Complete ViT Technical Pipeline**
- Trace the complete end-to-end ViT pipeline from raw pixel input to final class probabilities.
- Write the layer update equations for a Transformer encoder block incorporating LayerNorm, Multi-Head Self-Attention, MLP, and residual connections, and contrast Pre-Norm versus Post-Norm LayerNorm placement.
- Identify which parts of a ViT differ from an NLP Transformer and which components (activations, losses, backpropagation) remain unchanged.

## 7.2 Self-Attention and Training Vision Transformers

### Self-Attention for Images

**The Query–Key–Value ($\mathbf{Q}, \mathbf{K}, \mathbf{V}$) Mechanism for Visual Tokens**
- Define the roles of Query ($\mathbf{Q}$), Key ($\mathbf{K}$), and Value ($\mathbf{V}$) for visual patch tokens and write the scaled dot-product self-attention equation, explaining the role of the scaling denominator.
- Trace the four-step attention computation flow from similarity scores to context-aware output tokens.
- Analyze how multi-head self-attention responds to localized blur or image noise versus severe whole-image degradation.

**The Global Attention Bottleneck: Quadratic Complexity**
- Derive the asymptotic complexity of global self-attention in terms of token count $N$ and analyze how memory and compute scale when image height and width double.
- Identify practical application domains adversely affected by the global attention bottleneck.
- **Worked Example (Quantifying the Quadratic Attention Bottleneck at High Resolution):** Consider a high-resolution $512 \times 512$ image. (1) If every individual pixel were treated directly as a token, how many tokens $N_{\text{pix}}$ would be created, and how many entries would the resulting global attention matrix contain? (2) If the same $512 \times 512$ image is instead tokenized into non-overlapping $16 \times 16$ patches, how many patch tokens $N_{\text{patch}}$ are created, and how many entries are in its global attention matrix? (3) Compare the two scales and explain the practical consequence for high-resolution deployment.

**Exploiting Spatial Regularity: Foveal Vision and Window-Based Attention**
- Explain the human foveal vision motivation and how local spatial structure motivates window-based self-attention.
- Trace the workflow of window-based self-attention and justify its asymptotic computational complexity in $N$.

**Advanced Efficient Attention: Shifted Windows and Neighborhood Attention**
- Explain the cross-boundary limitation of fixed non-overlapping windows and how shifted windows (as in Swin) establish cross-region communication across alternating layers without resorting to full global attention.
- Contrast Swin's shifted window partition against a CNN's sliding window mechanism.
- Explain how neighborhood attention (as in NAT) defines each token's receptive field and preserves spatial locality.
- Compare global self-attention, local window attention, shifted window attention, and neighborhood attention in terms of receptive field, complexity, cross-region communication, and primary strength.

### Training Vision Transformers

**The Data-Hungry Reality and Scaling Laws**
- Explain why ViTs require substantially more training data than CNNs to learn generic visual representations from scratch, citing representative large-scale pretraining datasets.
- State the ViT scaling law and compare supervised versus self-supervised pretraining trade-offs.

**Pretraining Strategies for Efficiency**
- Explain the mechanism and objective of Masked Autoencoding (MAE) in self-supervised ViT pretraining, and justify why its masking ratio differs from masked language modeling in BERT.
- Explain how knowledge distillation improves ViT efficiency via soft targets, naming representative teacher and student models.
- Explain the resolution curriculum strategy and analyze how it impacts memory usage, attention cost, and convergence.

**Data Augmentation: Pushing ViTs Toward Shape Over Color**
- Distinguish geometric from photometric augmentations and explain why data augmentation is essential for ViTs both for dataset expansion and for preventing shortcut learning.
- Describe the mechanisms and roles of color jittering (including blurring, grayscaling, and solarization), random cropping, RandAugment, and MixUp, and explain how augmentation strength should vary with dataset size.

**Regularization and Training Stability for Deep ViTs**
- Define Stochastic Depth and explain how it combats layer co-adaptation during training.
- Define LayerScale and explain mechanically how it stabilizes gradient flow in very deep ViT architectures.
- Trace the complete end-to-end ViT training pipeline from raw dataset to pretraining/fine-tuning.

## 7.3 Vision Transformer Variants and Performance Comparison

### CNNs vs. Vision Transformers

**Inductive Bias: Baked-In Spatial Priors vs. Learned Global Correlations**
- Define the two core spatial inductive biases built into CNNs and explain why weight sharing aids learning on small datasets.
- Contrast CNN inductive biases against the minimal-bias paradigm of Vision Transformers.

**Performance Comparison Across Regimes**
- Compare CNNs and ViTs across small data regimes, large data regimes, data efficiency, long-range dependency modeling, robustness to noise, corruptions, and distribution shifts, and ideal deployment settings.

**Hybrid Architectures: Combining Local Textures and Global Context**
- Explain how hybrid architectures combine early convolutional stems with deep Transformer blocks, name three representative hybrid models, and analyze the practical trade-off in architectural complexity and deployment weight.

### Vision Transformer Variants

**Original Vision Transformer (ViT)**
- Summarize the core mechanics and the two primary limitations of the original Vision Transformer, including why single-scale patch grids challenge dense prediction tasks.

**DeiT: Data-Efficient Image Transformers**
- Explain the problem DeiT solves, the architectural role of the distillation token alongside `[CLS]`, how a pretrained CNN teacher guides the Transformer student, and the resulting benchmark capability.
- Contrast the structural goal of knowledge distillation in DeiT against knowledge distillation in DistilBERT.

**Swin Transformer: Hierarchical Feature Maps and Shifted Windows**
- Explain the three core mechanisms of the Swin Transformer: four-stage hierarchical feature maps, patch merging, and shifted local window attention.
- Describe mechanically how patch merging transforms spatial resolution and channel depth between consecutive stages, and state its CNN analogue.
- **Worked Example (Comparing Attention Complexity — Global ViT vs. Swin Windowed Attention):** Consider a feature map containing $N = H_f \times W_f$ patch tokens. Compare the asymptotic number of pairwise token interactions computed in a single self-attention layer under: (1) Standard ViT Global Self-Attention across all $N$ tokens. (2) Swin Local Windowed Self-Attention, where the feature map is partitioned into non-overlapping square windows of fixed size $M \times M$ (so each window contains $M^2$ tokens, with $M$ held constant as image resolution grows).

**Choosing the Right Architecture: Practical Decision Guide**
- Given a vision task's dataset scale, image resolution, and prediction type (classification vs. dense prediction), justify when to select CNNs, vanilla ViT, DeiT, Swin Transformer, or hybrid architectures.

## 7.4 Applications of Vision Transformers

### From Language to Vision: An Architecture-Agnostic Backbone
- Explain why the NLP Transformer encoder transfers cleanly across visual modalities and state the core deployment trade-off practitioners must evaluate.

### Medical Imaging: Precision Diagnostics
- Compare ViTs against localized CNNs on medical imaging tasks such as tumor segmentation, anomaly detection, and organ boundary delineation.
- Analyze three real-world clinical deployment and governance considerations: domain-specific training vs. generic natural-image pretraining, where the model resides in hospital radiology infrastructure, and human-in-the-loop physician validation.

### Remote Sensing: Earth Observation at Scale
- Identify the distinctive challenges of satellite imagery (including multi-spectral bands) and explain how ViTs adapt to extra spectral channels while supporting land cover classification, disaster assessment, and spatial consistency across wide terrain.

### Video Understanding: Extending ViTs to Space and Time (ViViT)
- Explain how ViViT extends single-frame ViTs to video understanding using 3D tubelets and temporal attention blocks for activity recognition, and explain why space–time attention factorization is necessary.

## 7.5 Experiential Learning: Building and Fine-Tuning Vision Transformers in PyTorch

### Problem Framing and Setup
- State the two workflows implemented in `Module_7_EL_.ipynb` and explain why both from-scratch implementation and pretrained transfer learning are valuable.

**Environment Setup**
- Identify the core PyTorch/torchvision imports, seed configuration, and device selection logic used in the lab.

### Part 1: Building a Vision Transformer from Scratch

**Convolutional Patch Embedding (`PatchEmbedding`)**
- Explain mathematically why `nn.Conv2d` with `kernel_size = stride = patch_size` implements exact non-overlapping linear patch projection in `PatchEmbedding`, and trace the tensor reshape operations (`.flatten(2)` and `.transpose(1, 2)`) required to obtain $(B, N, D)$.

**Minimal ViT Architecture (`SimpleViT`) and Shape Verification**
- Explain the roles of `nn.Parameter`, `.expand(B, -1, -1)`, and `batch_first=True` in `SimpleViT`, and trace the complete forward pass and intermediate tensor shapes from input batch $(B, C, H, W)$ to output logits $(B, \text{num\_classes})$.

### Part 2: Transfer Learning with Pretrained `vit_b_16`

**Freezing the Backbone and Adapting the Classification Head**
- Explain the naming convention of `vit_b_16` and the steps to adapt `torchvision`'s pretrained backbone for a custom number of classes via parameter freezing (`requires_grad = False`) and classification head replacement.

**Loading Flattened CIFAR-10 Pixel Data and Fine-Tuning**
- Describe how `PixelCSVDataset` implements PyTorch's `Dataset` interface to reconstruct 3D image tensors from flattened CIFAR-10 pixel CSV rows, explain why resizing and ImageNet normalization are required before passing images to `vit_b_16`, and analyze the role of `AdamW` on head-only parameters.

**Observed Training Metrics and Loss Dynamics**
- Interpret the observed Epoch 1 vs. Epoch 2 batch loss dynamics relative to a uniform random-guess baseline.

**Inference and Prediction Visualization**
- Explain the roles of `model.eval()`, `torch.no_grad()`, `.unsqueeze(0)`, Softmax, normalization inversion, `.clamp(0, 1)`, and `.permute(1, 2, 0)` during inference and prediction visualization.

### Key Engineering Takeaways and Exercises
- Summarize the three core engineering takeaways from the experiential learning lab (convolutional patch projection, `[CLS]` token pooling, and feature extractor freezing).
- **Problem 1 (Tensor Shapes and Parameter Counts in `SimpleViT`):** Consider the `SimpleViT` architecture from `Module_7_EL_.ipynb` instantiated with `img_size=224`, `patch_size=16`, `in_channels=3`, `num_classes=10`, `embed_dim=256`, `depth=4`, and `heads=8`, operating on an input batch $\mathbf{X} \in \mathbb{R}^{B \times 3 \times 224 \times 224}$. (1) Derive the exact tensor shapes produced by `self.patch_embed(x)`, after prepending `self.cls_token`, and at the final output of `self.mlp_head(cls_rep)`. (2) Compute the exact number of learnable scalar parameters in `self.patch_embed.proj` (including its default PyTorch bias), `self.cls_token`, and `self.pos_embed`.
- **Problem 2 (Resolution Compatibility and Normalization Inversion for CIFAR-10 Transfer Learning):** In `PixelCSVDataset`, each row of `train.csv` contains $3{,}072$ pixel entries in $[0, 255]$ representing a CIFAR-10 image. The preprocessing pipeline reshapes each row to $(3, 32, 32)$, divides by $255.0$, resizes to $(224, 224)$, and applies channel-wise normalization $\tilde{x}_c = (x_c - \mu_c) / \sigma_c$ with $\boldsymbol{\mu} = (0.485, 0.456, 0.406)$ and $\boldsymbol{\sigma} = (0.229, 0.224, 0.225)$. (1) Explain mathematically why resizing from $32 \times 32$ to $224 \times 224$ is mandatory before passing tensors to pretrained `vit_b_16`. (2) Verify that `unnormalized_img = image_tensor * std + mean` in `test_and_visualize_predictions` is the exact algebraic inverse of the normalization transform, and state why `.clamp(0, 1)` and `.permute(1, 2, 0)` are applied before calling `plt.imshow`.
- **Problem 3 (Diagnosing Linear-Probing Loss Dynamics and Architecture Selection):** During CPU linear probing of pretrained `vit_b_16` on $20$ CIFAR-10 samples (`batch_size=4`, $5$ batches/epoch, `AdamW` with $\eta = 10^{-3}$), the recorded batch losses are: Epoch $1$: $1.9917,\; 2.4520,\; 1.9911,\; 2.8309,\; 2.0250$; Epoch $2$: $1.7692,\; 1.5984,\; 1.4494,\; 1.1455,\; 1.2655$. (1) Compute the mean loss for each epoch and interpret the observed difference between Epoch $1$ and Epoch $2$. (2) Suppose a team must build an image classifier on a custom dataset of $10{,}000$ labeled images without access to JFT-300M pretraining compute. Contrast training a vanilla ViT from scratch against (i) fine-tuning a pretrained ViT with a frozen backbone, (ii) using DeiT, and (iii) using a CNN.
