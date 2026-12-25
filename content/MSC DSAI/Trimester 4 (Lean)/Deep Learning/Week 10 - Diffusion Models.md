> [!info] Beginner-Friendly Lean Notes
> **What This Week Answers:** How do modern image generators like Stable Diffusion and DALL-E beat GANs in both sharpness and stability—and how do we make them fast and controllable enough for consumer GPUs?
> **Read Time:** ~9 min | **Full Detailed Notes:** [Open Original Note](<../../Trimester 4/Deep Learning/Week 10 - Diffusion Models.md>)

# The Big Picture: Destroy Slowly with Static, Then Learn to Un-Blur Step by Step

Look at the generative journey so far: **VAEs** (Week 8) train smoothly but produce blurry images; **GANs** (Week 9) produce sharp images in one pass but are unstable and prone to mode collapse. **Diffusion Models** get the best of both worlds—inspired by **non-equilibrium statistical physics** (how ink spreads smoothly through water until mixed):

```mermaid
flowchart LR
    X0["Clean Image x_0"] -->|"Forward: Fixed tiny Gaussian noise (T steps)"| XT["Pure Static x_T ~ N(0, I)"]
    XT -->|"Reverse: Learned U-Net peels off noise step by step"| X0Hat["Fresh Sharp Image"]
```

Week 10 breaks this down into five crisp steps: the **fixed forward noising chain and its $O(1)$ math shortcut** (`10.1`) → **reverse denoising and DDPMs** (`10.2`) → **fixing speed and adding text/pose control via Latent Diffusion, CFG, and ControlNet** (`10.3`) → **comparing VAEs vs. GANs vs. Diffusion plus drug/protein science** (`10.4`) → **building a PyTorch DDPM on MNIST** (`10.5`).

---

# 10.1 The Forward Process: Controlled Corruption & the $O(1)$ Shortcut

Every diffusion model splits generation into two opposing halves (**the core duality**):
1. **Forward Process (Fixed, Zero Learned Weights):** Takes a clean image $x_0$ and sprinkles tiny doses of random Gaussian static over $T$ discrete **timesteps** ($x_1, x_2, \dots, x_T$) until only pure **isotropic Gaussian noise** $\mathcal{N}(0, I)$ (uncorrelated static with mean $0$ and variance $1$) remains.
2. **Reverse Process (Learned Neural Weights $\theta$):** Trains a network—classically a **U-Net** $\epsilon_\theta(x_t, t)$—to spot the noise hidden inside $x_t$ and peel it away step by step, guiding pure static back onto the **data manifold** (the slim surface of realistic images inside pixel space) via **learned score functions** $\nabla_{x_t} \log p(x_t)$ (arrows pointing uphill toward higher real-image density).

> [!note] Two Reused Terms to Keep Straight
> - **Timestep $t$:** Unlike clock time in RNNs (Week 4) or RL (Week 11), $t \in \{0, \dots, T\}$ here simply indexes **how noisy the image is** ($t=0$ = crystal clean, $t=T$ = pure TV static).
> - **U-Net:** Repurposed from Week 3 semantic segmentation to predict a pixel-aligned **noise map** of the exact same shape as $x_t$.

## Why Diffusion Overtook GANs

1. **Rock-Solid Training Stability:** One neural network doing plain regression—no fragile two-player game and **zero mode collapse**!
2. **Explicit Density Estimation:** Gives tractable likelihood bounds along the chain (unlike likelihood-free GANs).
3. **Top Quality & Full Diversity:** Beats GANs on **FID** (Fréchet Inception Distance — standard image realism/variety benchmark) on complex, multi-mode datasets.
4. **Simple MSE Loss:** Just ordinary squared error against known Gaussian noise!

*(When do GANs still compete? On simpler domains where **single-pass real-time speed** matters most!)*

## Forward Markov Chain & the $O(1)$ Reparameterization Shortcut

The forward chain obeys the **Markov property** (each state $x_t$ depends only on $x_{t-1}$, ignoring earlier history):
$$
q(x_t \mid x_{t-1}) = \mathcal{N}\!\left(x_t;\; \sqrt{1 - \beta_t}\, x_{t-1},\; \beta_t I\right)
$$
Here $\beta_t \in (0, 1)$ is the **variance schedule** (typically **linear** from $\beta_1 = 10^{-4}$ to $\beta_{1000} = 0.02$ over $T = 1000$ steps, or a smoother **cosine** schedule). *Why shrink $x_{t-1}$ by $\sqrt{1 - \beta_t}$?* To keep total variance pinned at $1$ (`(1 - \beta_t) + \beta_t = 1`) so pixel magnitudes never explode as $t \to T$!

**The training bottleneck & closed-form shortcut:** If training picks random $t = 500$, running $500$ sequential steps just to make one noisy image would be painfully slow! Because sums of Gaussians stay Gaussian, define per-step signal kept $\alpha_t = 1 - \beta_t$ and cumulative signal kept $\bar{\alpha}_t = \prod_{s=1}^t \alpha_s$ (precomputed once). Using Week 8's **reparameterization trick**, we jump straight from $x_0$ to any $x_t$ in **$O(1)$ (one single formula!)**:
$$
x_t = \sqrt{\bar{\alpha}_t}\, x_0 + \sqrt{1 - \bar{\alpha}_t}\, \epsilon, \qquad \epsilon \sim \mathcal{N}(0, I)
$$
Watch how signal fades and static takes over across $T = 1000$ (linear schedule):
- **Early ($t = 1$):** Signal $\sqrt{\bar{\alpha}_1} \approx 0.99995$, noise $\sqrt{1-\bar{\alpha}_1} = 0.01$ (almost untouched).
- **Midway ($t = 500$):** Signal $\approx 0.28$, noise $\approx 0.96$ (heavy static, coarse shape left).
- **End ($t = 1000$):** Signal $\approx 0.006 \approx 0$, noise $\approx 1$ (pure $\mathcal{N}(0, I)$ static!).

Every single draw gives a clean supervised pair: input $x_t$ and exact answer key $\epsilon$!

---

# 10.2 Reverse Diffusion & DDPMs (Learning to Undo the Static)

Reversing the chain exactly via Bayes' rule $q(x_{t-1} \mid x_t)$ is impossible because we don't know the full real-world image distribution $q(x_0)$. **Key mathematical rescue:** When forward steps $\beta_t$ are tiny, each reverse step is safely approximated by a **Gaussian** $p_\theta(x_{t-1} \mid x_t) = \mathcal{N}(\mu_\theta(x_t, t), \sigma_t^2 I)$! Chaining $T$ tiny Gaussian steps lets a simple network sculpt pure static into complex, crisp images.

## Why Predict the Noise $\epsilon$ Instead of the Clean Image $x_0$?

Asking a network to guess $x_0$ directly from heavy static makes it average possibilities and produce VAE-style blur. **DDPMs** (Denoising Diffusion Probabilistic Models — Ho et al., 2020) showed that maximizing the variational bound (**ELBO**) boils down to plain **MSE** on predicting the injected noise $\epsilon$:
$$
\mathcal{L}_{\text{simple}}(\theta) = \mathbb{E}_{t, x_0, \epsilon}\!\left[\left\|\epsilon - \epsilon_\theta\!\left(\sqrt{\bar{\alpha}_t}\, x_0 + \sqrt{1 - \bar{\alpha}_t}\, \epsilon,\; t\right)\right\|^2\right]
$$

**The Time-Conditioned U-Net Backbone:** One shared U-Net handles *every* noise level $t \in \{1, \dots, T\}$. Its encoder–decoder + **skip connections** combine global layout with crisp fine edges, while **sinusoidal positional timestep embeddings** (borrowed from Week 5 Transformers!) tell every layer the exact corruption level $t$.

## Training vs. Sampling (and Langevin Dynamics)

**Training Loop (fast & parallel!):** Pick clean $x_0$ → pick random $t$ → draw noise $\epsilon \sim \mathcal{N}(0, I)$ → build $x_t$ in $O(1)$ → predict $\epsilon_\theta(x_t, t)$ → update $\theta$ on $\|\epsilon - \epsilon_\theta\|^2$.

**Inference Sampling (slow & sequential):** Start from pure static $x_T \sim \mathcal{N}(0, I)$, then loop backward $t = T, T-1, \dots, 1$:
$$
x_{t-1} = \frac{1}{\sqrt{\alpha_t}}\!\left(x_t - \frac{1 - \alpha_t}{\sqrt{1 - \bar{\alpha}_t}}\,\epsilon_\theta(x_t, t)\right) + \sigma_t z
$$
where $z \sim \mathcal{N}(0, I)$ for $t > 1$, and **$z = 0$ on the very last step ($t = 1$)** so the final image is crisp!
- **Plain-English breakdown:** Subtract this step's predicted noise chunk → divide by $\sqrt{\alpha_t}$ to undo the forward shrinkage → add a tiny pinch of fresh noise $+\sigma_t z$.
- **Connection to Langevin dynamics:** Pulling along $-\epsilon_\theta$ (**deterministic drift**) steers samples toward realistic images, while adding $+\sigma_t z$ (**calibrated randomness**) prevents collapse into averaged mush and preserves sample variety. This exact DDPM recipe powers **Stable Diffusion**, **DALL-E**, and **Imagen**!

---

# 10.3 Fixing Speed & Adding Control: Latent Diffusion, CFG & ControlNet

Standard pixel-space DDPMs have two big headaches: **massive compute** and **weak control**.

## 1. The Pixel-Space Bottleneck $\to$ Latent Diffusion Models (LDMs)

A $1000 \times 1000$ RGB image has **$3{,}000{,}000$ raw numbers**! Pushing $3\text{M}$ numbers through a U-Net $100\text{--}1000$ times wastes huge compute modeling invisible pixel dust—taking up to **$1{,}000$ GPU days** to train!

**Latent Diffusion Models (LDMs)** split the job into two smart stages:
1. **Stage 1 — Frozen Perceptual Compression:** A pre-trained autoencoder encoder $\mathcal{E}$ shrinks image $x$ into a compact **latent representation** $z = \mathcal{E}(x)$ that keeps meaning while tossing invisible pixel clutter.
   - *Choice of compressor:* Continuous **VAE** (smooth latent space — standard for continuous LDMs) or discrete-codebook **VQGAN**.
   - *Important distinction:* Unlike Week 8 VAEs (flat 1D vectors), an LDM latent $z$ is a **spatially structured 3D feature tensor** (smaller height/width grid with channels) so conv U-Nets still see 2D layout! Both $\mathcal{E}$ and decoder $\mathcal{D}$ are **frozen** during Stage 2; at inference, $\mathcal{D}$ runs just **once** at the very end!
2. **Stage 2 — Diffusion & Cross-Attention in Latent Space:** The entire noising/denoising loop runs inside tiny $z$, slashing compute so **Stable Diffusion** and **FLUX** run on consumer GPUs (generating $50{,}000$ samples in minutes!).
   - *Backbone shift:* Classic LDMs use a latent **U-Net**; newer models increasingly swap in **DiTs** (Diffusion Transformers — Week 5 Transformer blocks scaling even better).
   - *Text conditioning:* **CLIP text embeddings** enter every resolution via **cross-attention** (Week 5): noisy image patches act as **Queries ($Q$)**, while prompt words supply **Keys ($K$)** and **Values ($V$)**!

## 2. Guided Diffusion: Classifier Guidance vs. Classifier-Free Guidance (CFG)

How do we make the model follow a class label $y$ or text prompt $c$ *strictly* without retraining from scratch?

- **Classifier Guidance:** Uses Bayes' rule to split the score:
  $$
  \nabla_{x_t}\log p(x_t \mid y) = \nabla_{x_t}\log p(x_t) + \nabla_{x_t}\log p(y \mid x_t)
  $$
  An external classifier nudges denoising toward class $y$. *Two major flaws:* (1) standard classifiers fail on noisy $x_t$, forcing you to train a separate **noise-aware classifier**, and (2) it only handles **fixed discrete class lists**, not open text prompts!
- **Classifier-Free Guidance (CFG — the modern standard!):** Train **one single model** jointly as both conditional and unconditional by randomly dropping prompt $c$ to a **null token $\varnothing$** during training. At inference, blend and exaggerate the prompt's push using **guidance scale $w$** (or $s = 1 + w$ in codebases):
  $$
  \tilde{\epsilon}_\theta(x_t, t, c) = (1 + w)\,\epsilon_\theta(x_t, t, c) - w\,\epsilon_\theta(x_t, t, \varnothing)
  $$
  *(Equivalently: $\epsilon_{\text{uncond}} + (1 + w)(\epsilon_{\text{cond}} - \epsilon_{\text{uncond}})$.)*
  Setting $w = 0$ gives normal conditional output; raising $w > 0$ forces tighter prompt obedience at the cost of lower diversity.
  - **Pros:** Zero external classifier; native **open-vocabulary text prompts**.
  - **Trade-off:** Needs **two forward passes per step** (with $c$ and with $\varnothing$), doubling per-step inference compute!

## 3. ControlNet: Locking Down Exact Spatial Geometry

Even strong CFG text prompts cannot reliably enforce exact edge outlines, depth maps, or human stick-figure poses. **ControlNet** bolts exact spatial control onto a pre-trained model without ruining its learned skills using three parts:
1. **Locked Base Model:** Pre-trained weights stay completely frozen.
2. **Trainable Encoder Copy:** Clones the encoder to read the spatial map (pose, edges, depth).
3. **$1 \times 1$ Zero Convolutions:** Connects the copy to the locked base through $1 \times 1$ conv layers whose **weights and biases start at exact $0$**.

> [!note] Why Zero Convolutions Are Genius
> At training step $0$, multiplying by $0$ sends **zero noise shock** into the locked base model—preserving exact pre-trained quality! Yet because incoming copy features are nonzero, backpropagation produces nonzero gradients right away, smoothly fading spatial control in during fine-tuning.

---

# 10.4 Comparing VAEs, GANs & Diffusion + Real-World Science

| Dimension | VAEs (Week 8) | GANs (Week 9) | Diffusion Models (DDPM / LDM) |
| :--- | :--- | :--- | :--- |
| **Core Idea** | Encoder–decoder latent map | Forger vs. Detective minimax game | Iterative noise-reversal Markov chain |
| **Objective** | ELBO (reconstruction + KL) | Adversarial zero-sum loss | Simple noise-prediction MSE |
| **Density Estimation** | Explicit lower bound (ELBO) | Likelihood-free (implicit) | Explicit / tractable density bounds |
| **Training Stability** | High (calm & stable) | Low (volatile, hard to balance) | High (smooth single-network regression) |
| **Sharpness / FID** | Moderate (tends to blur) | High (sharp photorealism) | **State-of-the-art** (beats GANs on FID) |
| **Variety / Diversity** | Broad (averages modes) | Prone to **mode collapse** | **Full coverage**; zero mode collapse |
| **Control** | Smooth latent interpolation | Less structured latent space | Rich text & spatial control (CFG, cross-attention, ControlNet) |
| **Inference Speed** | **Fast** (1 decoder pass) | **Lightning-fast** (1 $G$ pass) | **Slow** ($\sim 1000$ steps; sped up via LDM) |
| **Best Fit** | Representation learning, LDM Stage 1 compressor | Simpler domains needing instant 1-pass speed | Complex, diverse datasets needing peak quality & control |

**Cross-Domain Applications Beyond Art:**
1. **Visual & Creative Media:** Style transfer, super-resolution upscaling, semantic **inpainting** (filling masked holes consistently), and text-to-image engines (**Stable Diffusion**, **DALL-E**, **Imagen**, **FLUX**).
2. **Molecular Drug Design:** Generating novel small-molecule **ligands** (drug molecules binding to target proteins) optimized for high **binding affinity**.
3. **Protein Structure Engineering:** Shifting biology to ***de novo* generation** (designing brand-new proteins from scratch)—powered by **RFDiffusion** (novel protein backbones) and **AlphaFold 3** (biomolecular structure prediction).

---

# 10.5 PyTorch Lab Snapshot: DDPM on MNIST

The classroom PyTorch DDPM on $28 \times 28$ grayscale MNIST uses three compact blocks:
1. **DDPM Noise Scheduler:** Precomputes linear $\beta_t$ (`torch.linspace`) over $T = 300$, $\alpha_t = 1 - \beta_t$, and $\bar{\alpha}_t$ (`torch.cumprod`). Samples random $t$ of shape `(B,)`, reshapes $\bar{\alpha}_t$ to `(B, 1, 1, 1)` for PyTorch **broadcasting** over `(B, C, H, W)`, draws $\epsilon$ via `torch.randn_like(x_0)`, and returns $(x_t, \epsilon)$ in $O(1)$.
2. **Sinusoidal Positional Embeddings:** Converts scalar $t$ into sine/cosine frequency vectors fed into the U-Net.
3. **`SimpleUNet`:** Small conv encoder–decoder (`down1`, `down2`, `up1`) taking $x_t$ and timestep embeddings to emit $\epsilon_\theta(x_t, t)$ of shape `(B, C, H, W)`.

> [!warning] Reading the 2-Epoch MNIST Lab Result Correctly
> Trained with **Adam** + **MSE**, denoising loss drops cleanly from **$0.21$ (Epoch 1) $\to$ $0.12$ (Epoch 2)**—confirming scheduler, embeddings, and backprop work! Yet the $10$ reverse-sampled digits (`for t in reversed(range(T))`, no grad) still look **clumsy and noisy** because 2 epochs is heavily under-trained; crisp digits require many more epochs and tuning.

*Bridge to Week 11:* Through Week 10, every model learned from a **fixed static dataset**. **Week 11 (Reinforcement Learning)** removes static datasets altogether, upgrading Markov chains into **Markov Decision Processes (MDPs)** where an agent acts in a live world!

---

# Quick Exam Cheat Sheet

## Plain-English Word List

| Term | Simple Meaning |
| :--- | :--- |
| **Forward / Reverse Diffusion** | Fixed Markov chain adding Gaussian static to $x_0$ / Learned U-Net peeling off noise step by step from $x_T$. |
| **Variance Schedule ($\beta_t$) & $\bar{\alpha}_t$** | Per-step noise size (linear or cosine) / cumulative signal kept ($\prod (1-\beta_s)$) enabling $O(1)$ jump to any $x_t$. |
| **Data Manifold & Score Function** | Slim surface of real images inside pixel space / gradient arrows $\nabla_{x_t}\log p(x_t)$ pointing back toward real data. |
| **DDPM Simplified Loss ($\mathcal{L}_{\text{simple}}$)** | Plain MSE predicting the injected noise $\epsilon$ instead of clean $x_0$ (avoids blur, simplifies ELBO). |
| **Langevin Dynamics** | Reverse step pairing deterministic pull ($-\epsilon_\theta$) with tiny fresh noise ($+\sigma_t z$, $z=0$ at $t=1$) to keep variety. |
| **Latent Diffusion Model (LDM)** | Stage 1 frozen VAE/VQGAN compresses to a **3D spatial latent** $z$; Stage 2 runs U-Net/DiT diffusion inside $z$. |
| **Cross-Attention (CLIP)** | Noisy latent patches ($Q$) attend to text prompt tokens ($K, V$) to align image regions with words. |
| **Classifier-Free Guidance (CFG)** | Randomly drops prompt to $\varnothing$ in training; extrapolates $(1+w)\epsilon_{\text{cond}} - w\epsilon_{\text{uncond}}$ at $2\times$ step cost. |
| **ControlNet & Zero Convolutions** | Frozen base + trainable encoder copy linked via zero-initialized $1\times1$ convs (zero step-0 shock, instant gradients!). |
| **RFDiffusion / AlphaFold 3** | Flagship scientific diffusion systems for *de novo* protein backbone generation and biomolecular structure prediction. |

## How to Answer Typical Subjective Exam Questions

1. **"Explain the forward diffusion process and why the $O(1)$ closed-form shortcut is essential."** — Write the Markov transition $q(x_t \mid x_{t-1}) = \mathcal{N}(\sqrt{1-\beta_t}\, x_{t-1}, \beta_t I)$ and show how $\sqrt{1-\beta_t}$ preserves unit variance. Define $\alpha_t = 1-\beta_t$ and $\bar{\alpha}_t = \prod_{s=1}^t \alpha_s$, giving $x_t = \sqrt{\bar{\alpha}_t}\, x_0 + \sqrt{1-\bar{\alpha}_t}\, \epsilon$. Use the $t=500$ example: collapses $500$ slow sequential loops into one vectorized step, creating exact $(x_t, \epsilon)$ training pairs!
2. **"How do DDPMs train and sample, and why predict noise $\epsilon$ instead of $x_0$?"** — Small $\beta_t$ keeps reverse transitions Gaussian. Predicting $x_0$ directly causes mode averaging/blur; predicting $\epsilon$ via $\mathcal{L}_{\text{simple}} = \mathbb{E}[\|\epsilon - \epsilon_\theta(x_t, t)\|^2]$ with a sinusoidal time-conditioned U-Net gives stable training. Write the reverse update formula, explain each factor + $z=0$ at $t=1$, and connect to Langevin dynamics (drift + noise).
3. **"Why is pixel-space diffusion impractical at high resolution, and how do LDMs fix it?"** — Cite the $1000\times1000\times3 = 3\text{M}$-dimension example (100–1000 U-Net steps, up to 1000 GPU days). Explain Stage 1 (frozen VAE/VQGAN compressing into a **3D spatial tensor**, not a flat 1D vector; decoded once at end) and Stage 2 (latent U-Net/DiT + CLIP cross-attention where patches=$Q$, text=$K, V$), enabling consumer-GPU engines like Stable Diffusion and FLUX.
4. **"Compare Classifier Guidance, Classifier-Free Guidance (CFG), and ControlNet."** — Classifier Guidance uses Bayes' rule with a separate **noise-aware classifier** (extra overhead, fixed classes only). **CFG** trains one model with null-token $\varnothing$ dropout and extrapolates $(1+w)\epsilon_c - w\epsilon_\varnothing$ (open text prompts, $2\times$ per-step cost). **ControlNet** handles exact spatial geometry (poses/edges/depth) via a locked base + trainable encoder copy + **$1\times1$ zero convolutions** (zero step-0 noise shock, immediate nonzero gradients).
5. **"Compare VAEs, GANs, and Diffusion Models and name key non-art applications."** — Contrast the generative triad: VAEs (ELBO, stable, smooth latents, blurry, fast), GANs (minimax, sharp, 1-pass fast, unstable + mode collapse), Diffusion (noise MSE, stable, top FID + full coverage, slow multi-step sampling mitigated by LDMs). Mention molecular drug design (binding-affinity ligands) and *de novo* protein engineering (**RFDiffusion**, **AlphaFold 3**).
