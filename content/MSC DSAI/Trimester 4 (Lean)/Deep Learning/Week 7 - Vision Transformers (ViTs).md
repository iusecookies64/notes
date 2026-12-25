> [!info] Beginner-Friendly Lean Notes
> **What This Week Answers:** How did AI teach the text-built **Transformer** to see images—why chop pictures into patches, how do **DeiT** and **Swin** fix its data hunger and speed wall, and when should you pick a **CNN** vs. a **ViT**?
> **Read Time:** ~9 min | **Full Detailed Notes:** [Open Original Note](<../../Trimester 4/Deep Learning/Week 7 - Vision Transformers (ViTs).md>)

# The Big Picture: Turning Pictures Into "Visual Sentences"

In Weeks 2–3, **CNNs** (Convolutional Neural Networks — image models that slide tiny $3 \times 3$ filters across pixels) ruled computer vision by spotting edges first, then textures, then whole objects. In Weeks 5–6, **Transformers** ruled text by letting every word look globally at every other word in parallel.

In 2020, Dosovitskiy et al. (*"An Image is Worth 16×16 Words"*) asked a bold question: **what if we slice an image into square tiles ("patches"), treat each tile like a word, and feed it into the exact same Transformer encoder?**

```mermaid
flowchart LR
    A["2D Image (224x224x3)"] --> B["Chop into 16x16 Patches (196 tokens)"]
    B --> C["Linear Projection + CLS + Position"]
    C --> D["Pre-Norm Transformer Encoder"]
    D --> E["MLP Head on CLS -> Class"]
```

Week 7 unpacks this **Vision Transformer (ViT)** pipeline (`7.1`) $\to$ fixes its high-resolution speed wall and heavy data hunger (`7.2`) $\to$ compares CNNs vs. ViTs, **DeiT**, **Swin**, and Hybrids (`7.3`) $\to$ explores Medical, Satellite, and Video (**ViViT**) deployments (`7.4`) $\to$ builds & fine-tunes ViTs in PyTorch (`7.5`).

---

# 7.1 From CNNs to Vision Transformers (ViT Architecture)

## Why Move Beyond CNNs?

CNNs shine on small-to-medium datasets because of **strong inductive bias** (built-in structural assumptions wired in before seeing any data—NOT neuron bias $b$ or statistical estimator bias!):
- **Spatial locality:** Assumes nearby pixels matter most (via sliding $3 \times 3$ filters).
- **Translation equivariance & invariance:** Sharing the same filter across the image means moving a cat shifts its feature map identically (*equivariance*), and **pooling** (shrinking grids) keeps the final `"cat"` label unchanged wherever it sits (*invariance*).

**Three reasons AI looked beyond CNNs:**
1. **Tunnel Vision (Limited Receptive Field):** A CNN filter only sees a tiny patch at a time; connecting distant corners of a big scene requires stacking many layers slowly and indirectly.
2. **Multimodal Unification:** Using Transformers for images puts vision and text inside **one shared token language**.
3. **Massive-Scale Winner:** Past **$100\text{M}$ images**, rigid local CNN assumptions hold accuracy back, whereas flexible ViTs keep scaling smoothly!

## Why Patches (Not Pixels)?

Treating every pixel as a token explodes memory: a $224 \times 224$ photo has $50{,}176$ pixels, creating a $50{,}176^2 \approx 2.52 \times 10^9$ attention grid per head! Chopping it into non-overlapping **$16 \times 16$ patches** yields just $14 \times 14 = \mathbf{196}$ tokens $\implies 196^2 = 38{,}416$ entries (**$>65{,}000\times$ smaller!**) while giving every patch a **global receptive field from Layer 1**!

## The 5-Step ViT Pipeline (Pixels to Predictions)

1. **Patchify & Flatten:** Slice image $\mathbf{X} \in \mathbb{R}^{C \times H \times W}$ ($C$ color channels, height $H$, width $W$ — both evenly divisible by patch size $P$) into $N = \frac{H \cdot W}{P^2}$ patches, flattening each into a vector $\mathbf{x}_p^i \in \mathbb{R}^{P^2 \cdot C}$.
2. **Linear Patch Embedding:** Multiply every flattened patch by one shared learnable matrix $\mathbf{E} \in \mathbb{R}^{(P^2 \cdot C) \times D}$ to map it into model width $D$:
   $$
   \mathbf{e}_i = \mathbf{x}_p^i \mathbf{E} \in \mathbb{R}^{D}
   $$
   *(ViT-Base Example: $224 \times 224$ RGB image with $P = 16, D = 768 \implies 14 \times 14 = \mathbf{196}$ patches; each raw patch has $16 \times 16 \times 3 = 768$ numbers; output matrix is `(196, 768)`.)*
3. **Prepend `[CLS]` Token + Add Learnable Position Embeddings:**
   - **`[CLS]` token ($\mathbf{x}_{\text{class}} \in \mathbb{R}^D$):** Borrowed from BERT! Because ViT has no spatial pooling, this extra learnable "summary slot" (making sequence length **$N + 1$**, e.g., **`197`**) gathers global scene info across layers.
   - **Learnable 1D Position Embeddings ($\mathbf{E}_{\text{pos}} \in \mathbb{R}^{(N+1) \times D}$):** Pure self-attention is **permutation-invariant** (shuffling puzzle pieces looks identical!). Unlike 2017's fixed sine waves, ViT learns $\mathbf{E}_{\text{pos}}$ via backpropagation—automatically discovering 2D row/column proximity!
   $$
   \mathbf{z}_0 = \left[\mathbf{x}_{\text{class}};\; \mathbf{x}_p^1 \mathbf{E};\; \dots;\; \mathbf{x}_p^N \mathbf{E}\right] + \mathbf{E}_{\text{pos}} \in \mathbb{R}^{(N+1) \times D}
   $$
4. **Pre-Norm Transformer Encoder Stack ($L$ layers):** Standard Multi-Head Self-Attention ($\operatorname{MHSA}$) + MLP with residual shortcuts, placing **LayerNorm BEFORE each sublayer** (**Pre-Norm**, unlike 2017 Post-Norm) to keep deep gradients clean:
   $$
   \mathbf{z}'_\ell = \operatorname{MHSA}(\operatorname{LN}(\mathbf{z}_{\ell-1})) + \mathbf{z}_{\ell-1}, \qquad \mathbf{z}_\ell = \operatorname{MLP}(\operatorname{LN}(\mathbf{z}'_\ell)) + \mathbf{z}'_\ell
   $$
5. **MLP Classification Head:** Take *only* the final `[CLS]` vector $\mathbf{z}_L^0 \to \operatorname{LN} \to$ MLP head $\to$ predicted class probabilities!

> [!note] Don't Confuse NLP vs. ViT Terms
> - **Token / Embedding:** In NLP, a discrete word ID looked up in a table; in ViT, a continuous $P \times P$ pixel patch projected through matrix $\mathbf{E}$.
> - **Image Resolution vs. Patch Grid:** Pixel size $(H, W) = (224, 224)$ vs. tile count $(H/P, W/P) = (14, 14)$.

---

# 7.2 Visual Self-Attention, Linear Windows & ViT Training Recipes

## Visual Self-Attention & the $O(N^2)$ High-Resolution Wall

Visual self-attention runs the exact same formula $\text{Attention}(\mathbf{Q}, \mathbf{K}, \mathbf{V}) = \text{softmax}(\mathbf{Q}\mathbf{K}^\top / \sqrt{d_k})\mathbf{V}$ across patches: a bird's **beak** patch queries matching keys on **feather, eye, and wing** patches while giving near-zero weight to background sky! *(Bonus: dynamic attention naturally ignores blank areas or localized blur/noise, though severe full-image corruption still fails—"garbage in, garbage out".)*

> [!warning] The High-Resolution Scaling Wall ($O(N^2)$)
> Doubling image height $H$ and width $W$ quadruples patch count $N$, multiplying attention cost by **$4^2 = 16\times$**!
> - On a **$512 \times 512$** image: pixel-level = $262{,}144$ tokens ($6.87 \times 10^{10}$ entries — impossible!). With $16 \times 16$ patches = $1{,}024$ tokens ($1.05 \times 10^6$ entries — still **$>27\times$ bigger** than $224 \times 224$!).
> - Multi-megapixel **medical scans** and **satellite imagery** quickly break vanilla $O(N^2)$ ViTs!

## Fixing $O(N^2)$: Foveal-Inspired Windowed Attention ($O(N)$)

Inspired by **human foveal vision** (our eye's center inspects local details cleanly rather than staring at the entire room at once), modern ViTs compute attention inside small fixed neighborhoods—dropping cost from $O(N^2)$ to linear **$O(N)$**!

| Attention Type | Single-Layer View | Complexity | Cross-Region Links? | Best Trait |
| :--- | :--- | :---: | :--- | :--- |
| **Global MHSA (ViT)** | Entire image | $\mathcal{O}(N^2)$ | Direct all-to-all every layer | Full flexibility at moderate resolution |
| **Local Window** | Fixed non-overlapping window (e.g., $7 \times 7$) | $\mathcal{O}(N)$ | **None** across borders | Fast linear scaling on huge images |
| **Shifted Window (Swin)** | Non-overlapping window, **shifted half a step** on alternating layers | $\mathcal{O}(N)$ | **Yes!** Cyclic boundary shift bridges neighbors every 2nd layer | Linear speed + progressive global context |
| **Neighborhood (NAT)** | Fixed token-centered window ($3 \times 3$ or $7 \times 7$) | $\mathcal{O}(N)$ | **Yes!** Overlapping neighborhoods | Strict spatial locality & constant receptive field |

*(Distinction: A CNN **sliding window** overlaps at every pixel within *one* layer; Swin's **shifted window** uses fast non-overlapping grids inside each layer and shifts once *between* consecutive layers!)*

## Training Prior-Free ViTs Without Starving Them

Because ViTs have no hard-coded edge filters, training from scratch on small datasets lags CNNs. Four modern recipes solve this:

1. **Massive Pretraining:** Supervised pretraining on **ImageNet-21K** ($14\text{M}$ images) or **JFT-300M** ($300\text{M}$ images) unlocks smooth scaling laws; **self-supervised** pretraining fills the gap when labels are rare (medical/satellite).
2. **Three Efficiency Pretraining Tricks:**
   - **MAE (Masked Autoencoding):** Like BERT's MLM, hides up to **$75\%$** of image patches and reconstructs them from the visible $25\%$! *(Why $75\%$ instead of BERT's $15\%$? Nearby pixels are visually repetitive, so $15\%$ would be trivial to guess locally!)*
   - **Knowledge Distillation:** A tiny student (**TinyViT**) learns from a big teacher's (**DeiT-III**) soft probability distributions.
   - **Resolution Curriculum:** Pretrain cheaply at **$192 \times 192$** ($144$ patches $\implies 20{,}736$ entries) before fine-tuning at **$224 \times 224$** ($196$ patches $\implies 38{,}416$ entries) — nearly halving early memory!
3. **Aggressive Data Augmentation (Shape Over Color Shortcuts):** Without CNN edge priors, ViTs cheat using surface colors. **Color jittering** (blur, grayscale, **solarization** — flipping bright intensities to keep object silhouettes while scrambling surface colors), **random cropping**, **RandAugment**, and **MixUp** (blending two images & labels like $0.7\text{ cat} + 0.3\text{ dog}$) force shape learning! *(Rule: smaller dataset $\implies$ stronger augmentation.)*
4. **Deep Stability ($\ge 32$ layers, e.g., ViT-H):**
   - **Stochastic Depth:** Randomly skips entire encoder blocks during training so layers can't lazily rely on each other.
   - **LayerScale:** Multiplies each residual branch by tiny learnable per-channel weights ($\operatorname{diag}(\lambda_1, \dots, \lambda_D)$ starting near $0$), keeping ultra-deep blocks calm and stable early on.

---

# 7.3 CNNs vs. ViTs, Plus DeiT, Swin & Hybrids

## Head-to-Head: CNNs vs. Vision Transformers

| Dimension | CNNs | Vision Transformers (ViTs) |
| :--- | :--- | :--- |
| **Inductive Bias** | **Strong** (hard-coded locality & translation equivariance) | **Minimal** (learns geometry purely from data) |
| **Small Data** | **Winner** (built-in priors save samples) | Weak from scratch without pretraining/distillation |
| **Massive Data ($>100\text{M}$)** | Plateaus earlier | **Winner** (scales smoothly on ImageNet-21K / JFT-300M) |
| **Long-Range Context** | Slow/indirect (needs many layers) | Direct global view from Layer 1 |
| **Noise & Shift Robustness** | More sensitive to local texture corruptions | **More robust** to noise & **distribution shifts** (lighting/weather) via global shape |
| **Best Use** | Edge devices, small data, low compute | Large-scale vision, transfer learning, foundation models |

## Fixing Vanilla ViT's Two Limits: DeiT, Swin & Hybrids

Vanilla ViT struggles on **(1) medium/small datasets** and **(2) dense prediction tasks** (object detection & pixel segmentation need multi-scale pyramids, not one fixed $16 \times 16$ grid!). Three upgrades fix both:

1. **DeiT (Data-Efficient Image Transformer):** Adds a second learnable **`[DIST]` (distillation) token** next to `[CLS]` (sequence length $N + 2$). `[CLS]` learns from true labels while `[DIST]` mimics a pretrained **CNN teacher's** soft probabilities!
   - *Key exam distinction:* DistilBERT (Week 6) used distillation for *same-family compression*; **DeiT** uses it for **cross-architecture inductive bias transfer** (CNN $\to$ ViT), training competitively on just **ImageNet-1K** ($1.28\text{M}$ images)!
2. **Swin Transformer (*S*hifted *Win*dow):** Builds a CNN-style **4-stage hierarchical feature pyramid** for detection & segmentation using **Patch Merging** (concatenating $2 \times 2$ patches into $4C \to 2C$ channels, cutting tokens $4\times$ while doubling channels) + **Shifted Local Windows**.
   - *Why is Swin $O(N)$?* Partition $N$ tokens into $N / M^2$ windows of fixed size $M \times M$ ($M^2$ tokens each $\implies (M^2)^2 = M^4$ pairs per window):
     $$
     \text{Cost}_{\text{window}} = \left(\frac{N}{M^2}\right) \cdot M^4 = M^2 N = \mathcal{O}(N)
     $$
     *(Since window size $M$, e.g., $7$, stays constant as images grow, cost scales linearly!)*
3. **Hybrid Models (CvT, CoAtNet, EfficientViT):** Put an early **CNN stem** (local textures + small-data efficiency) in front of deep **Transformer blocks** (global reasoning). Strong across data sizes, though slightly more complex to deploy.

| Architecture | Core Trick | Attention Cost | Best Suited For |
| :--- | :--- | :---: | :--- |
| **CNN** | Sliding local filters + pooling | Local (linear) | Edge devices, small data |
| **Original ViT** | $16 \times 16$ patches + single-scale global MHSA | $\mathcal{O}(N^2)$ | Huge pretraining & global classification |
| **DeiT** | ViT + `[DIST]` token from CNN teacher | $\mathcal{O}(N^2)$ | Medium data (ImageNet-1K) without JFT-300M |
| **Swin** | 4-stage pyramid + patch merging + shifted windows | $\mathcal{O}(N)$ | High-res images, detection & segmentation |
| **Hybrids** | Early CNN layers + deep Transformer stack | Hybrid | Balancing local textures & global context |

---

# 7.4 Real-World Deployments (Medical, Satellite & Video)

Because any tokenized input works in the same encoder, ViTs are **architecture-agnostic across modalities**—winning whenever distant context matters more than raw compute cost:

| Domain | Tasks | Why Global Self-Attention Wins | Real-World Adaptations & Rules |
| :--- | :--- | :--- | :--- |
| **Medical Imaging** *(MRI, X-ray)* | Tumor segmentation, anomaly detection, crisp organ boundaries | Links distant anatomy at once (e.g., comparing left vs. right lungs) | **(1)** Train domain-specific hospital models (avoid natural-photo domain shift); **(2)** run in downstream cloud/clinical software (not inside scanner hardware); **(3)** mandatory **Human-in-the-Loop** physician validation! |
| **Remote Sensing** *(Satellite)* | Land cover (forest, urban, water, farms), flood & wildfire mapping | Consistent reasoning across vast, mixed terrain | Multi-spectral channels ($C > 3$: near-infrared, thermal — just widen $\mathbf{E}$ to $P^2 C$!); often uses linear **Swin** for huge tiles. |
| **Video Understanding** *(**ViViT**)* | Activity & action recognition across time | Connects how objects and actions evolve across frames | **3D Tubelets** ($t \times h \times w$ space-time blocks) + **factorized** spatial & temporal attention (avoids exploding full space-time $O((THW)^2)$!). |

---

# 7.5 PyTorch Lab Takeaways (`SimpleViT` & `vit_b_16` on CIFAR-10)

In `Module_7_EL_.ipynb`, we verify both a from-scratch ViT and practical **linear probing** (freezing a pretrained backbone and training only the final linear classifier):

1. **The `Conv2d` Patch Trick (`SimpleViT`):** Instead of manually slicing arrays, **`nn.Conv2d(C, D, kernel_size=P, stride=P)`** extracts non-overlapping patches, flattens them, and applies linear projection $\mathbf{E}$ in **one single GPU layer**!
   - Shape trace ($B=2$, $224 \times 224 \times 3$, $P=16$, $D=256$): `(2, 3, 224, 224)` $\to$ `Conv2d` `(2, 256, 14, 14)` $\to$ `.flatten(2).transpose(1, 2)` `(2, 196, 256)` $\to$ prepend `cls_token` + `pos_embed` **`(2, 197, 256)`** $\to$ $4$-layer Transformer $\to$ take `x[:, 0]` `(2, 256)` $\to$ MLP head **`(2, 10)`**.
   - *(Parameter sanity check: `Conv2d` = $(3 \times 16 \times 16) \times 256 + 256 = \mathbf{196{,}864}$; `cls_token` = $\mathbf{256}$; `pos_embed` = $197 \times 256 = \mathbf{50{,}432}$.)*
2. **Pretrained `vit_b_16` Linear Probing (CIFAR-10 CSV):** Load `ViT_B_16_Weights.DEFAULT`, freeze backbone (`param.requires_grad = False`), swap `vit.heads.head = nn.Linear(768, 10)`, and train *only* the head with `AdamW` ($\eta = 10^{-3}$).
3. **Executed Loss Dynamics (`20` samples, `batch_size=4`, `2` epochs):** Epoch 1 mean **`2.2581`** (near 10-class random guess $\ln 10 \approx 2.3026$) $\to$ Epoch 2 plunges **$36\%$** to **`1.4456`**, proving frozen ImageNet features adapt fast on tiny data!

> [!warning] Mandatory Resize & Plotting Traps for Pretrained ViTs
> - **Why resize CIFAR-10 from $32 \times 32$ to $224 \times 224$?** Pretrained `vit_b_16` has fixed `pos_embed` of shape `(1, 197, 768)` ($196$ patches $+ 1$ `[CLS]`). Unresized $32 \times 32$ images give only $(32/16)^2 = 4$ patches ($5$ tokens $\neq 197$) $\implies$ **instant shape crash!**
> - **Undoing ImageNet normalization for `matplotlib`:** Multiply back `img * std + mean` (exact algebraic inverse of $(x - \mu)/\sigma$), apply `.clamp(0, 1)` to remove tiny rounding overshoots, and `.permute(1, 2, 0)` to convert PyTorch `(C, H, W)` to `matplotlib` `(H, W, C)`.

---

# Quick Exam Cheat Sheet

## Plain-English Word List

| Term | Simple Meaning |
| :--- | :--- |
| **Inductive Bias** | Built-in assumptions wired into a model before seeing data (CNN locality/translation equivariance vs. minimal in ViT). |
| **Patch Embedding** | Slicing an image into $N = HW/P^2$ non-overlapping $P \times P$ tiles and projecting them to width $D$ (via `Conv2d` with `k=s=P`). |
| **`[CLS]` Token & `pos_embed`** | Learnable summary token aggregating global scene info + learnable 1D position matrix breaking permutation invariance. |
| **Pre-Norm Encoder** | Putting LayerNorm *before* attention/MLP inside residual blocks for stable deep ViT training. |
| **Foveal / Window Attention** | Computing attention inside fixed local windows to cut cost from $O(N^2)$ to linear $O(N)$. |
| **Shifted Windows (Swin) / NAT** | Shifting non-overlapping windows between layers (Swin) or token-centered local neighborhoods (NAT) for $O(N)$ global flow. |
| **MAE ($75\%$ Masking)** | Self-supervised vision pretraining: hide $75\%$ of patches (vs. $15\%$ in BERT) and reconstruct them from the visible $25\%$. |
| **Solarization / MixUp** | Flipping bright pixels to break color shortcuts / blending two images & labels to smooth boundaries. |
| **Stochastic Depth / LayerScale** | Randomly skipping whole blocks / tiny learnable residual multipliers to stabilize deep ($\ge 32$-layer) ViTs. |
| **DeiT (`[DIST]` Token)** | Transfers CNN inductive bias to a ViT student via a CNN teacher's soft targets—trains well on ImageNet-1K! |
| **Patch Merging (Swin)** | Grouping $2 \times 2$ patches ($4C \to 2C$) across 4 pyramid stages for dense detection & segmentation. |
| **ViViT (3D Tubelets)** | Video ViT using $t \times h \times w$ space-time chunks + factorized spatial/temporal attention. |
| **Linear Probing** | Freezing a pretrained ViT backbone (`requires_grad=False`) and training only the new linear classification head. |

## How to Answer Typical Subjective Exam Questions

1. **"Trace how a Vision Transformer turns a $224 \times 224$ RGB image into a class prediction, and explain why we use patches instead of pixels."** — Show pixel-level math ($50{,}176^2 \approx 2.52 \times 10^9$ entries) vs. $16 \times 16$ patches ($14 \times 14 = 196$ tokens, $38{,}416$ entries — $>65{,}000\times$ reduction!). Trace the 5 steps: flatten ($16 \times 16 \times 3 = 768$) $\to$ linear projection $\mathbf{E}$ $\to$ prepend `[CLS]` (`197` tokens) + add learnable $\mathbf{E}_{\text{pos}}$ $\to$ Pre-Norm Transformer encoder stack $\to$ MLP head on final `[CLS]` state.
2. **"Compare CNNs vs. ViTs, and advise a team with only $10{,}000$ images."** — Contrast strong inductive bias (locality + translation equivariance $\implies$ CNNs win on small data/edge) vs. minimal bias (global view from Layer 1 $\implies$ ViTs win $>100\text{M}$ images & resist noise/distribution shifts). For $10{,}000$ images, **never train vanilla ViT from scratch**—choose **(i) frozen-backbone pretrained ViT (linear probing)**, **(ii) DeiT** (CNN teacher distillation), or **(iii) a CNN**!
3. **"Why do vanilla ViTs struggle on high-resolution images and object detection, and how does the Swin Transformer solve both?"** — Show $O(N^2)$ scaling ($512 \times 512$ jumps $>27\times$ over $224 \times 224$) and single-scale resolution limits. Explain Swin's 3 pillars: **4-stage feature pyramid**, **Patch Merging** ($2 \times 2$ patches $4C \to 2C$), and **Shifted Local Windows**—prove $(N/M^2) \cdot M^4 = M^2 N = \mathcal{O}(N)$ while cyclic shifts link neighboring windows across layers!
4. **"How do MAE, DeiT, Data Augmentation, Stochastic Depth, and LayerScale help train ViTs effectively?"** — **MAE** masks $75\%$ of patches (higher than BERT's $15\%$ due to pixel redundancy) for label-free pretraining; **DeiT** transfers CNN priors via a `[DIST]` token; **Augmentations** (solarization, cropping, RandAugment, MixUp) push shape over color shortcuts; **Stochastic Depth** (layer skipping) + **LayerScale** (near-zero per-channel residual weights) stabilize $\ge 32$-layer stacks.
5. **"Explain ViT applications in Medical Imaging, Remote Sensing, and Video (ViViT), plus the mandatory resize rule in PyTorch transfer learning."** — Medical: global anatomy & organ boundaries + 3 governance rules (domain-specific training, clinical software pipeline, mandatory physician Human-in-the-Loop). Remote sensing: multi-spectral $C > 3$ channels & disaster mapping. Video (**ViViT**): 3D tubelets + factorized space-time attention. PyTorch: pretrained `vit_b_16` has fixed `pos_embed` for $197$ tokens ($224 \times 224$), so $32 \times 32$ CIFAR-10 ($5$ tokens) **must** be resized to $224 \times 224$!
