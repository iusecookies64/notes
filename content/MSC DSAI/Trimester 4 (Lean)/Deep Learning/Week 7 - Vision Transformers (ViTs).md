> [!info] Lean Exam Briefing
> **The Big Picture:** Vision Transformers (ViTs) turn 2D images into 1D sequences of non-overlapping patches so a standard Transformer encoder can reason across the entire image at once—trading CNNs' small-data priors for massive scalability, global context, and cross-modal unification.
> **Read Time:** ~7 min | **Full Deep-Dive:** [Open Original Note](<../../Trimester 4/Deep Learning/Week 7 - Vision Transformers (ViTs).md>)

# The Big Picture: What This Week Is Really About

Think about how we saw images in Weeks 2–3 versus how we read language in Weeks 5–6. CNNs peek through tiny sliding keyholes—$3 \times 3$ filters—building edges into parts and parts into objects layer by layer. Transformers, on the other hand, drop a whole sentence on the table at once and let every word talk directly to every other word through self-attention. Week 7 asks a bold question: *what happens if we stop peeking through keyholes and let an image talk to itself the exact same way?*

The answer is the **Vision Transformer (ViT)**, and the story arc of this week follows one continuous chain of engineering trade-offs. First, you solve the pixel-count disaster by chopping images into $16 \times 16$ patches and feeding them into a standard Pre-Norm Transformer encoder (**7.1**). Immediately, two nasty headaches hit you: global self-attention explodes quadratically ($\mathcal{O}(N^2)$) on high-resolution images, and a model with no built-in spatial rules is wildly data-hungry (**7.2**). That sparks a wave of smarter architectures—**DeiT** steals spatial instincts from a CNN teacher, **Swin** restores speed and multi-scale vision via shifted windows, and **hybrids** blend both worlds (**7.3**). Finally, you see how this single token-based blueprint conquers radiology, satellites, and video (**7.4**), and you wire it up in PyTorch both from scratch and via transfer learning (**7.5**).

---

# 7.1 From CNNs to Vision Transformers: Architecture & Pipeline

## Why Move Beyond CNNs?

CNNs dominated vision for good reason. They stack three smart ingredients: **sliding kernels** (small learned filters like $3 \times 3$), **pooling** (e.g., $2 \times 2$ max/average pooling for downsampling), and a strong **inductive bias**—structural assumptions baked into the model before it ever sees data. Specifically, CNNs hard-wire *spatial locality* (nearby pixels relate more than distant ones) and *translation equivariance / invariance*. Equivariance means shifting an object shifts its feature map by the same offset because weights are shared across the grid; invariance (helped by pooling) keeps the final prediction the same no matter where the object sits. That is why CNNs shine on small and mid-sized datasets: they do not have to re-learn what an edge is at every corner of the photo.

So why ditch something that works so well? Three pressures pushed the field forward:

1. **Limited receptive field:** Because kernels are local, connecting two distant regions of a scene requires stacking many layers—an indirect, slow way to capture **long-range dependencies**.
2. **Multimodal unification:** Transformers already crushed long-range reasoning in text. Treating images as token sequences puts vision and language into one shared architecture.
3. **The scaling wall:** Once datasets cross $100\text{M}$ images, hard-coded local rules actually box a CNN in. ViTs, free of those rigid priors, keep improving smoothly with more data and compute.

## The Patch Trick: Turning 2D Pixels into 1D Tokens

You cannot just hand every pixel to a Transformer as its own token. A modest $224 \times 224$ image has $50{,}176$ pixels, which creates a global attention matrix of $50{,}176^2 \approx 2.52 \times 10^9$ entries *per head, per layer*—instant GPU meltdown.

Dosovitskiy et al. (2020), in *"An Image is Worth $16 \times 16$ Words"*, solved this by isolating the vision adaptation to the front end: chop the image $\mathbf{X} \in \mathbb{R}^{C \times H \times W}$ into non-overlapping square patches of side length $P$ (where $P$ must evenly divide both $H$ and $W$).

$$
N = \frac{H \cdot W}{P^2}
$$

In plain English, this just says: divide the image area ($H \cdot W$ pixels) by the area of one patch ($P^2$ pixels) to get your token count $N$. On a $224 \times 224$ RGB image with $P = 16$, you get a $14 \times 14$ grid of $N = 196$ patches—shrinking the attention matrix from billions of entries down to $196^2 = 38{,}416$ (a $>65{,}000\times$ drop). Each patch is flattened across its color channels into a vector of length $P^2 \cdot C$ ($16 \times 16 \times 3 = 768$ in the ViT-Base worked example) and linearly projected by a shared matrix $\mathbf{E}$ into latent dimension $D$ (e.g., $D = 768$, giving sequence shape $(196, 768)$—matching raw patch size there only by coincidence).

Notice how vision repurposes NLP words here: a **token** is a continuous patch vector (not a discrete vocabulary ID), an **embedding** is a linear projection of raw pixels (not a lookup table), and **image resolution** $(H, W)$ is distinct from **patch grid size** $(H/P, W/P)$.

## `[CLS]` Token, Position Embeddings & the Encoder Stack

Once you have $N$ patch vectors, two small problems remain before the Transformer encoder can classify the image:

- **No global summary:** Unlike CNNs, a Transformer preserves sequence length instead of spatially pooling down to one vector. ViT borrows BERT's **`[CLS]` token**—one learnable vector prepended to the sequence (making length $N + 1$, or $197$ in ViT-Base). As layers stack, `[CLS]` attends selectively to useful patches and becomes the final global image summary.
- **No sense of space:** Pure self-attention is *permutation-invariant*—shuffle the patches like puzzle pieces and the pairwise math stays identical. To fix that, ViT adds **learnable 1D position embeddings** $\mathbf{E}_{\text{pos}} \in \mathbb{R}^{(N+1) \times D}$ element-wise to the sequence. Unlike the 2017 NLP Transformer's fixed sinusoidal encodings, these are trained end-to-end and naturally recover 2D row, column, and proximity structure from data. (And crucially, ViT does *not* tokenize single pixels or scan rows and columns separately—all flattened patch tokens interact simultaneously.)

From there, the pipeline hands off to a completely standard **Pre-Norm** Transformer encoder stack of $L$ blocks, followed by Layer Normalization ($\operatorname{LN}$) and an MLP classification head on the final `[CLS]` state. Putting $\operatorname{LN}$ *before* each MHSA and MLP sub-layer (instead of after the residual addition, as in 2017 Post-Norm Transformers) keeps a clean residual identity highway open for smoother deep optimization. Everything downstream—activations, losses, backpropagation—stays standard.

```mermaid
flowchart LR
    A["Image (C, H, W)"] --> B["Split into N Patches (P x P)"]
    B --> C["Flatten + Linear Projection E"]
    C --> D["Prepend [CLS] + Add E_pos"]
    D --> E["L Pre-Norm Encoder Blocks (MHSA + MLP)"]
    E --> F["Extract [CLS] + LN + MLP Head"]
    F --> G["Class Logits"]
```

> [!summary] Section 7.1 Anchor
> Keep CNNs' sliding priors in mind as the foil: ViT replaces local convolutions with patch tokenization ($P \times P$), `[CLS]` aggregation, and learnable position embeddings, then runs an unchanged Pre-Norm Transformer encoder.

---

# 7.2 Self-Attention, Scaling Walls & Training ViTs

## Visual Self-Attention: $\mathbf{Q}, \mathbf{K}, \mathbf{V}$ on Patches

With the image turned into patch tokens, every patch gets three linear projections: a **Query ($\mathbf{Q}$)** (*what I'm looking for*), a **Key ($\mathbf{K}$)** (*what I offer*), and a **Value ($\mathbf{V}$)** (*the visual info I carry*). Scaled dot-product self-attention wires them together:

$$
\operatorname{Attention}(\mathbf{Q}, \mathbf{K}, \mathbf{V}) = \operatorname{softmax}\!\left(\frac{\mathbf{Q}\mathbf{K}^\top}{\sqrt{d_k}}\right)\mathbf{V}
$$

In plain English, this just says: score how well every patch's query matches every other patch's key, scale down by $\sqrt{d_k}$ so softmax does not saturate, turn scores into weights with row-wise softmax, and take a weighted sum of the values. Think of a bird's beak patch actively pulling context from eye, wing, and feather patches while practically ignoring the empty sky—and naturally down-weighting localized blur or noise (though severe whole-image degradation still triggers "garbage in, garbage out").

## The Quadratic Wall & How Windowed Attention Breaks It

That all-to-all $\mathbf{Q}\mathbf{K}^\top$ matrix is $N \times N$, so memory and compute scale as **$\mathcal{O}(N^2)$**. Double the image's height and width, and token count $N$ quadruples—which blasts attention cost up by $4^2 = 16\times$! In the $512 \times 512$ worked example, patchifying into $16 \times 16$ tiles shrinks pixel-level attention ($262{,}144$ tokens, $\approx 6.87 \times 10^{10}$ entries) by $65{,}536\times$ down to $1{,}024$ tokens ($\approx 1.05 \times 10^6$ entries). Yet even *that* is $>27\times$ heavier than $224 \times 224$ ($38{,}416$ entries), choking real-time high-resolution domains like **medical imaging** and **satellite analysis**.

The escape hatch comes from nature: **human foveal vision**. Your eye focuses sharp acuity on one small patch at a time rather than resolving every detail globally in one glance. **Window-based self-attention** copies that idea by partitioning the grid into fixed-size non-overlapping windows (e.g., $7 \times 7$ patches) and computing attention locally inside each window. Hold window size fixed, and doubling $N$ simply doubles the number of windows—dropping complexity from $\mathcal{O}(N^2)$ to **$\mathcal{O}(N)$**.

Of course, locked windows cannot talk across borders. Two clever fixes restore cross-region flow while keeping $\mathcal{O}(N)$ scaling:

- **Shifted Windows (Swin Transformer):** Alternate between a regular non-overlapping window grid in layer $\ell$ and a cyclically shifted grid (shifted by half a window stride along both axes) in layer $\ell + 1$. Adjacent border tokens get linked every other layer at zero asymptotic cost.
- **Neighborhood Attention (NAT):** Let every token attend to a fixed-size local neighborhood centered right on itself (e.g., $3 \times 3$ or $7 \times 7$). Overlapping neighborhoods naturally propagate context across layers.

| Attention Pattern | Single-Layer Receptive Field | Complexity in $N$ | Cross-Region Flow | Core Strength |
| :--- | :--- | :--- | :--- | :--- |
| **Global (ViT)** | Entire image | $\mathcal{O}(N^2)$ | Direct all-to-all | Maximum flexibility at moderate resolution |
| **Local Window** | Fixed non-overlapping window | $\mathcal{O}(N)$ | None across borders | Fast linear scaling on huge images |
| **Shifted Window (Swin)** | Local window, shifted alternately | $\mathcal{O}(N)$ | Cyclic links every other layer | Linear cost + progressive global context |
| **Neighborhood (NAT)** | Fixed token-centered neighborhood | $\mathcal{O}(N)$ | Overlapping neighborhoods | Strict spatial locality & constant field |

## How to Train a Prior-Free Monster

Solving speed still leaves ViT's second headache: **it is fiercely data-hungry**. Without CNN priors, a scratch-trained ViT has to discover 2D geometry and edges from raw data, so it lags CNNs on small datasets. Massive pretraining—**ImageNet-21K** ($14\text{M}$ labeled images, $\sim 21{,}000$ classes) or **JFT-300M** ($300\text{M}$ images)—unlocks smooth **scaling laws** where ViTs improve reliably as data and parameters grow. Practitioners pick between *supervised* pretraining (strong quality, costly labels) and *self-supervised* pretraining (label-free targets, vital in medicine and satellites).

Three efficiency tricks make ViT pretraining practical:

1. **Masked Autoencoding (MAE):** Adapts BERT's masked language modeling to images, except it hides up to **$75\%$** of patches instead of $15\%$. Because neighboring pixels are highly redundant, $15\%$ masking lets a model cheat via trivial local copying; $75\%$ forces genuine global geometric understanding without labels.
2. **Knowledge Distillation:** Trains a nimble student (like **TinyViT**) on the soft probability targets of a big teacher (like **DeiT-III**), preserving subtle inter-class similarities that one-hot labels throw away.
3. **Resolution Curriculum:** Pretrain cheaply at lower resolution (e.g., $192 \times 192$ $\to$ $144$ patches, $20{,}736$ entries) and fine-tune at target resolution ($224 \times 224$ $\to$ $196$ patches, $38{,}416$ entries), nearly halving early quadratic attention memory.

Even during fine-tuning, ViTs love taking **shortcut learning** routes on color or surface texture. Strong **geometric** (random cropping) and **photometric** augmentations push the model toward global *shape* instead: **color jittering** (blurring, grayscaling, and **solarization**, which inverts pixels above a brightness threshold to keep silhouettes while wrecking raw color cues), **RandAugment** (randomized transformation pipelines), and **MixUp** (blending two images and labels, e.g., $0.7\text{ cat} + 0.3\text{ dog}$, to smooth decision boundaries). Rule of thumb: smaller datasets need *stronger* augmentation.

Finally, push a ViT past $\ge 32$ layers (like **ViT-H**) and layers start co-adapting lazily while residual signals explode. Two stabilizers save deep training: **Stochastic Depth** (randomly dropping entire encoder layers during training steps so every layer pulls its own weight) and **LayerScale** (multiplying each residual sub-layer output by tiny, learnable per-channel weights initialized near zero so deep blocks start near-identity and gradients stay calm).

---

# 7.3 Variants & Performance: CNNs vs. ViTs, DeiT, Swin & Hybrids

## CNNs vs. ViTs Across Data Regimes

Think of the CNN-vs-ViT showdown as **nature (built-in priors) versus nurture (learned from massive data)**. CNNs win when data or edge compute is tight because locality and translation equivariance give them a massive head start. ViTs win once pretrained at huge scale—scaling almost linearly on ImageNet-21K and JFT-300M—and prove noticeably more robust against noise, corruptions, and **distribution shifts** (changes in lighting, weather, sensors, or style) because they aggregate global shape.

| Dimension | CNNs | Vision Transformers (ViTs) |
| :--- | :--- | :--- |
| **Inductive Bias** | Strong (locality & translation equivariance) | Minimal (learns geometry from data) |
| **Small-Data Regime** | **Winner** — priors compensate for scarce data | Struggles from scratch without pretraining/distillation |
| **Large-Data Scaling** | Saturates earlier under rigid local filters | **Winner** — scales cleanly on ImageNet-21K / JFT-300M |
| **Long-Range Dependencies** | Indirect; needs many stacked layers | Direct global interaction from Layer $1$ |
| **Robustness (Noise / Shifts)** | More sensitive to local perturbations | **More robust** to corruptions & distribution shifts |
| **Best Fit** | Edge devices, resource-constrained & small-data tasks | Large-scale recognition, transfer learning, foundation models |

Want the best of both worlds? **Hybrid architectures**—**CvT**, **CoAtNet**, and **EfficientViT**—place an early convolutional stem (for crisp local textures and spatial priors) ahead of deep Transformer blocks (for global reasoning). The catch: higher architectural complexity and deployment footprint.

## Fixing Vanilla ViT: DeiT and Swin

Original ViT had two glaring blind spots: it leaned heavily on JFT-scale pretraining, and its single-scale $\mathcal{O}(N^2)$ patch grid struggled with **dense prediction** tasks like object detection and semantic segmentation, which thrive on multi-scale feature pyramids.

**DeiT (Data-Efficient Image Transformer)** attacks the data problem without needing JFT-300M. Alongside `[CLS]`, it appends a second learnable **distillation token (`[DIST]`)** (length $N + 2$). `[CLS]` learns from ground-truth hard labels while `[DIST]` mimics the soft predictions of a pretrained **CNN teacher**. Combined with strong augmentation and regularization, DeiT trains competitively straight on **ImageNet-1K** ($1.28\text{M}$ images). Notice the twist: unlike DistilBERT's same-family compression (Week 6), DeiT uses distillation for **cross-architecture inductive bias transfer**—injecting CNN spatial priors into a ViT student.

**Swin Transformer** (*Shifted window*) attacks both the $\mathcal{O}(N^2)$ bottleneck and single-scale rigidity, turning ViT into a true dense-prediction backbone using three parts:

1. **4-Stage Hierarchical Feature Maps:** Starts with fine patches and progressively coarsens resolution into a multi-scale pyramid.
2. **Patch Merging:** Between stages, concatenates each $2 \times 2$ block of $C$-channel tokens into $4C$ and projects linearly to $2C$—halving height and width ($4\times$ fewer tokens) while doubling channels, just like stride-$2$ convolution downsampling.
3. **Shifted Window Attention:** Keeps attention inside fixed $M \times M$ windows and shifts partitions by $\lfloor M/2 \rfloor$ in alternating layers. As the worked example shows, total cost becomes:

$$
\text{Cost}_{\text{window}} = \left(\frac{N}{M^2}\right) \cdot (M^2)^2 = M^2 N = \mathcal{O}(N)
$$

In plain English, this just says: you split $N$ tokens into $N/M^2$ windows, pay $(M^2)^2$ inside each window, and because window side $M$ stays constant as images grow, compute grows linearly with $N$ rather than quadratically.

| Architecture | Core Mechanism | Attention Cost | Pick It When… |
| :--- | :--- | :--- | :--- |
| **CNN** | Sliding local kernels + pooling | Local (linear in pixels) | Small datasets, edge hardware, tight compute |
| **Original ViT** | $16 \times 16$ patches + single-scale global MHSA | $\mathcal{O}(N^2)$ | Massive pretraining & global classification |
| **DeiT** | ViT + `[DIST]` token from CNN teacher | $\mathcal{O}(N^2)$ | Medium datasets (ImageNet-1K) without JFT compute |
| **Swin Transformer** | 4-stage pyramid + patch merging + shifted windows | $\mathcal{O}(N)$ | High-res images, detection, segmentation (dense prediction) |
| **Hybrid (CvT / CoAtNet / EfficientViT)** | Early CNN stem + deep Transformer stack | Hybrid | Balancing local textures & global context across regimes |

---

# 7.4 Real-World Applications: Medicine, Satellites & Video

Once *any* signal is chopped into $D$-dimensional tokens with positional cues, the Transformer encoder becomes **architecture-agnostic**. Every real-world deployment simply balances **computational cost against global contextual reasoning**—and ViTs pull ahead whenever distant pieces of a scene determine the answer.

| Domain | Key Tasks | Why Global Self-Attention Wins | Adaptations & Real-World Catch |
| :--- | :--- | :--- | :--- |
| **Medical Imaging** | Tumor segmentation, anomaly detection, organ boundary delineation (MRI, X-ray) | Subtle clues span distant anatomy (e.g., bilateral symmetry, mass-to-organ context) | Natural-image domain shift requires domain-specific training; runs in hospital cloud/software pipelines (not inside scanner hardware); **mandatory physician human-in-the-loop validation** |
| **Remote Sensing** | Land cover classification (forest, urban, water, agriculture), flood/wildfire disaster assessment | Keeps consistent labeling across huge, varied terrain | Multi-spectral inputs ($C > 3$, e.g., near-infrared, thermal) only require resizing projection input width $C$; often pairs with Swin for ultra-high-res tiles |
| **Video (`ViViT`)** | Activity & action recognition across frames | Tracks how objects and actions evolve over an entire clip | Extends patches to **3D tubelets** ($t \times h \times w$ across $t$ frames) + **factorized** spatial/temporal attention to avoid quadratic blowup across space $\times$ time |

> [!warning] Clinical Governance Trap
> Never claim a generic ImageNet ViT can diagnose MRI scans autonomously inside scanner hardware. Regulations and ethics prohibit fully autonomous high-stakes diagnosis in healthcare and finance; ViTs run downstream in clinical software pipelines and always require licensed physician sign-off.

---

# 7.5 Hands-On Lab: SimpleViT & Pretrained `vit_b_16` in PyTorch

The Week 7 lab (`Module_7_EL_.ipynb`) pairs two complementary workflows: building a minimal **`SimpleViT` from scratch** (to demystify every tensor shape) and **linear probing** a pretrained **`vit_b_16`** on flattened CIFAR-10 pixel rows (matching what industry actually ships).

## Part 1: `SimpleViT` From Scratch

The neatest engineering trick in `PatchEmbedding` is using a single `nn.Conv2d(in_channels=C, out_channels=D, kernel_size=P, stride=P)`. Because `kernel_size` equals `stride`, the filter steps cleanly across disjoint $P \times P$ tiles and executes flattening plus the linear projection in one vectorized GPU operation. Calling `.flatten(2).transpose(1, 2)` reshapes `(B, D, H/P, W/P)` into the `(B, N, D)` sequence expected by `batch_first=True` Transformer encoders.

In `SimpleViT` (`img_size=224`, `patch_size=16`, `in_channels=3`, `num_classes=10`, `embed_dim=256`, `depth=4`, `heads=8`), `cls_token` and `pos_embed` are registered as trainable `nn.Parameter` tensors; `.expand(B, -1, -1)` broadcasts `[CLS]` across the batch before concatenation; and `x[:, 0]` feeds `LayerNorm` + `Linear` to produce logits of shape `(B, 10)`. Tracing the shapes and parameters (Problem 1):

- **Shape flow:** `(B, 3, 224, 224)` $\to$ `(B, 196, 256)` after patch embedding $\to$ `(B, 197, 256)` after `[CLS]` + `pos_embed` and encoder $\to$ `(B, 256)` at `x[:, 0]` $\to$ `(B, 10)` logits.
- **Exact starter parameter counts:** `patch_embed.proj` has $(3 \times 16 \times 16) \times 256 + 256 = 196{,}864$ parameters (don't forget the default Conv2d bias!); `cls_token` has $256$; `pos_embed` has $197 \times 256 = 50{,}432$.

## Part 2: Linear Probing Pretrained `vit_b_16` on CIFAR-10

**`vit_b_16`** stands for ViT-Base with $16 \times 16$ patches ($D = 768$). For **linear probing**, you load `ViT_B_16_Weights.DEFAULT`, freeze the entire backbone (`param.requires_grad = False`), replace `vit.heads.head` with a fresh `nn.Linear(in_features, num_classes)`, and optimize *only* that head using `AdamW` ($\eta = 10^{-3}$) and `CrossEntropyLoss`.

Each row of CIFAR-10 `train.csv` stores $3{,}072$ flattened pixels (`3 x 32 x 32`). `PixelCSVDataset` reshapes each row to `(3, 32, 32) / 255.0`, **resizes to `(224, 224)`**, and applies channel-wise ImageNet normalization $\tilde{x}_c = (x_c - \mu_c)/\sigma_c$ with `mean=[0.485, 0.456, 0.406]` and `std=[0.229, 0.224, 0.225]`. Why is resizing mandatory (Problem 2)? Because pretrained `vit_b_16` stores a fixed `pos_embed` of shape `(1, 197, 768)` ($196$ patches $+ 1$ `[CLS]`). Leave an image at $32 \times 32$ and you only get $2 \times 2 = 4$ patches ($5$ tokens total)—instant shape crash when adding $\mathbf{E}_{\text{pos}}$.

- **Loss dynamics (Problem 3):** Training $20$ samples (`batch_size=4`, $5$ batches/epoch) for $2$ epochs on CPU produced Epoch 1 mean loss **$2.2581$**—right next to random $10$-class guessing ($\ln 10 \approx 2.3026$) with noisy small-batch swings. By Epoch 2, mean loss fell **$36.0\%$** to **$1.4456$** (dropping steadily across batches $1$–$4$ from $1.7692 \to 1.1455$ with a small bump to $1.2655$ on batch $5$). Frozen ImageNet features adapt fast, so one epoch is not enough and active loss monitoring matters.
- **Inference & plotting:** Switch to `model.eval()` and `torch.no_grad()`, add a batch axis (`.unsqueeze(0)`), convert logits via `F.softmax`, then undo normalization (`image_tensor * std + mean`—the exact algebraic inverse of $(x_c - \mu_c)/\sigma_c$), `.clamp(0, 1)` to kill floating-point overshoots, and `.permute(1, 2, 0)` to convert PyTorch `(C, H, W)` to `matplotlib`'s `(H, W, C)`.
- **10k-image exam scenario (Problem 3):** With only $10{,}000$ images and no JFT-300M compute, a scratch-trained vanilla ViT underfits or overfits. Winning choices are (i) **frozen-backbone pretrained ViT** (fast convergence, minimal overfitting), (ii) **DeiT** (distills CNN priors without JFT), or (iii) a **CNN** (baked-in spatial priors, low compute).

> [!note] Looking Ahead to Week 8
> Weeks 1–7 largely tackled *discriminative* tasks (mapping inputs to labels/masks, aside from Week 6's autoregressive LLMs). Week 8 pivots to **Generative Modeling**—learning $P(X)$ via **Autoencoders** and **VAEs** to compress, reconstruct, and generate new data.

---

# Exam Cheat Sheet: Key Points to Write

## Key Terms & Plain-English Meanings

| Term / Acronym | Plain-English Meaning |
| :--- | :--- |
| **Inductive Bias** | Structural assumptions baked into a model before seeing data (e.g., CNN locality & weight sharing)—*not* neuron bias $b$ or statistical estimator bias. |
| **Translation Equivariance / Invariance** | Shifting an input shifts CNN feature maps identically (equivariance) while pooling keeps the final prediction unchanged (invariance). |
| **Patch Embedding** | Flattening non-overlapping $P \times P$ tiles and projecting them linearly into $D$-dim vectors ($N = HW/P^2$). In PyTorch: `nn.Conv2d` with `kernel_size=stride=P`. |
| **`[CLS]` Token** | Learnable token prepended to the patch sequence (making length $N+1$) that aggregates global image meaning for classification. |
| **Learnable 1D Pos. Embeddings ($\mathbf{E}_{\text{pos}}$)** | Trainable vectors added to tokens to break self-attention's permutation invariance and restore 2D spatial layout. |
| **Pre-Norm** | Placing LayerNorm *before* MHSA/MLP rather than after the residual add, preserving an unobstructed identity gradient path. |
| **$\mathbf{Q}, \mathbf{K}, \mathbf{V}$** | Query (what a patch seeks), Key (what it offers), Value (the info passed forward) in scaled dot-product attention. |
| **Window / Shifted Window Attention** | Restricting attention to fixed $M \times M$ windows ($\mathcal{O}(N)$), then shifting partitions by $\lfloor M/2 \rfloor$ in alternating layers (**Swin**) to connect borders. |
| **Patch Merging** | Swin's downsampling step: concatenates $2 \times 2$ tokens ($4C$) and linearly projects to $2C$ ($4\times$ fewer tokens). |
| **MAE (Masked Autoencoding)** | Self-supervised pretraining hiding up to $75\%$ of patches so the model learns global structure without labels. |
| **Stochastic Depth & LayerScale** | Deep-ViT ($\ge 32$ layers) stabilizers: randomly skipping encoder layers, and scaling residual outputs by tiny learnable per-channel weights. |
| **DeiT (`[DIST]` Token)** | Data-Efficient Image Transformer: adds a distillation token that mimics a pretrained CNN teacher on ImageNet-1K ($1.28\text{M}$). |
| **ViViT (3D Tubelets)** | Video ViT using spatiotemporal $t \times h \times w$ blocks and factorized spatial/temporal attention. |
| **Linear Probing** | Freezing a pretrained ViT backbone (`requires_grad=False`) and training only a replaced classification head. |

## If Asked in the Exam

1. **Trace the ViT pipeline & calculate dimensions/params:** Give the formula $N = HW/P^2$, mention divisibility, flattened patch size $P^2 C$, linear projection $\mathbf{E}$, `[CLS]` ($N+1$), learnable $\mathbf{E}_{\text{pos}}$, Pre-Norm encoder stack, and MLP head. In PyTorch, remember `nn.Conv2d` bias when counting `patch_embed.proj` parameters!
2. **Compare CNNs vs. ViTs (or pick an architecture for a scenario):** Contrast strong inductive bias (CNNs win small data/edge) vs. minimal bias (ViTs win $>100\text{M}$ / ImageNet-21K / JFT-300M scale & distribution shifts). Match **DeiT** to medium data without JFT, **Swin** to high-res dense prediction (detection/segmentation), **Hybrids** (CvT/CoAtNet/EfficientViT) to balanced regimes, and **linear probing** to tiny custom datasets ($10\text{k}$ images).
3. **Explain the $\mathcal{O}(N^2)$ bottleneck & efficient fixes:** Show why doubling $H$ and $W$ quadruples $N$ and multiplies global attention by $16\times$ (quote $224^2$ vs. $512^2$!). Contrast fixed window attention, **Swin shifted windows** ($\mathcal{O}(M^2 N) = \mathcal{O}(N)$), and **NAT** overlapping neighborhoods.
4. **How do you train a ViT without overfitting or diverging?** Hit **pretraining** (supervised on ImageNet-21K/JFT-300M vs. self-supervised **MAE at $75\%$** masking), **efficiency** (distillation, resolution curriculum $192^2 \to 224^2$), **shape-biasing augmentations** (solarization/jitter, random crop, RandAugment, MixUp), and **deep stability** (Stochastic Depth + LayerScale).
5. **Apply ViTs beyond 2D RGB images:** Mention **medical imaging** (long-range anatomy + 3 governance rules: domain-specific training, software pipeline not scanner hardware, human-in-the-loop physician), **remote sensing** (multi-spectral $C > 3$, Swin tiles), and **video / ViViT** (3D tubelets + factorized attention).

## Common Traps to Avoid

- **Overloaded jargon mix-ups:** Do *not* confuse architectural *inductive bias* with neuron bias $b$ or estimator bias; do *not* confuse Swin's *shifted window* (non-overlapping within a layer, shifted between layers) with a CNN's *sliding window* (overlapping within one layer); and distinguish *DeiT distillation* (cross-architecture bias transfer: CNN $\to$ ViT) from *DistilBERT* (same-family compression).
- **Forgetting why $32 \times 32$ crashes `vit_b_16`:** Pretrained `pos_embed` is locked to `(1, 197, 768)` for $224 \times 224$ inputs. Unresized $32 \times 32$ produces only $5$ tokens ($2 \times 2$ patches $+$ `[CLS]`), breaking element-wise addition.
- **Wrong MAE masking ratio:** Saying $15\%$ (like BERT) misses the exam point—spatial redundancy in images demands up to **$75\%$** masking.
- **Claiming ViTs always beat CNNs:** They lose to CNNs when trained from scratch on small datasets without pretraining, distillation, or heavy augmentation.
