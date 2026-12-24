> [!info] Lean Exam Briefing
> **The Big Picture:** Diffusion models trade one-shot generation for a gradual, reversible journey between clean data and pure noise—combining the training stability and full coverage of VAEs with sharper sample quality than GANs, then accelerating and steering the whole process inside compact latent spaces.
> **Read Time:** ~7 min | **Full Deep-Dive:** [Open Original Note](<../../Trimester 4/Deep Learning/Week 10 - Diffusion Models.md>)

# The Big Picture: What This Week Is Really About

Think about the generative models you met over the last two weeks. **VAEs** (Week 8) were the dependable, well-behaved engineers: stable to train via the ELBO, giving you smooth latent spaces—but their images came out soft and blurry from pixel averaging. **GANs** (Week 9) were the daredevils: razor-sharp images in a single forward pass, yet notorious for fragile minimax training games and **mode collapse**, where the model gets stuck pumping out variations of only a handful of examples.

**Diffusion Models** step in to break that deadlock. Instead of asking a neural network to hallucinate a finished masterpiece from static in one giant leap, diffusion models take inspiration from **non-equilibrium statistical physics** (thermodynamic entropy increase): they slowly destroy a real image over $T$ tiny steps until nothing remains except pure isotropic Gaussian noise, and then train a network to undo that damage one tiny step at a time. Because each micro-step is small and predictable, training collapses into straightforward MSE regression against injected noise—giving you rock-solid stability, tractable density bounds, full distribution coverage, and state-of-the-art visual fidelity.

Notice how Week 10 is also a capstone mash-up of the whole course so far. It borrows Week 3's **U-Net**, Week 5's **sinusoidal positional embeddings** and **cross-attention**, and Week 8's **reparameterization trick** and **autoencoder compression**. We start by formalizing the fixed forward noising chain (`10.1`), learn how **DDPMs** reverse it (`10.2`), tame high-resolution compute and add text/spatial steering via **Latent Diffusion**, **Classifier-Free Guidance**, and **ControlNet** (`10.3`), step back to compare the full VAE–GAN–Diffusion triad plus scientific breakthroughs (`10.4`), and finish with a compact PyTorch DDPM lab on MNIST (`10.5`).

---

# 10.1 Forward Diffusion: Destroy Slowly in One Jump

## Destroy Slowly, Learn to Rebuild

Imagine dropping a single speck of ink into a glass of water, frame by frame, until the whole glass turns uniformly cloudy. That is the **forward process**: starting from a clean sample $x_0$, we sprinkle in tiny amounts of Gaussian noise across $T$ discrete timesteps ($x_1, x_2, \dots, x_T$) until $x_T \approx \mathcal{N}(0, I)$—pure **isotropic Gaussian noise** (mean zero, independent coordinates, unit variance). Crucially, this phase has **no learnable parameters**; it is a fixed **Markov chain**, meaning each state $x_t$ depends only on the state immediately before it ($x_{t-1}$).

The **reverse process** plays that movie backward. A neural network $\epsilon_\theta(x_t, t)$—classically a **U-Net**—looks at a noisy sample $x_t$ and its corruption level $t$, predicts the noise hiding inside, and peels off a scaled fraction of it. Repeat that $T$ times and you push pure static back onto the **data manifold** (the thin, structured surface inside pixel space where real images live), guided by **learned score functions** $\nabla_{x_t} \log p(x_t)$ that point toward higher-density regions of real data.

> [!warning] Don't Mix Up Overloaded Terms
> - **Timestep $t$:** Unlike sequential time in RNNs (Week 4) or RL (Week 11), $t \in \{0, 1, \dots, T\}$ here indexes **corruption level**, from clean data ($t = 0$) to pure noise ($t = T$).
> - **U-Net:** Same symmetric encoder–decoder with skip connections from Week 3, now repurposed from segmentation masks to outputting a pixel-aligned noise tensor of the same shape as $x_t$.

## Why Diffusion Models Overtook GANs

On complex, high-resolution, multimodal datasets, diffusion pushed ahead of GANs for four structural reasons:

- **Training Stability:** One network doing smooth regression beats a twitchy two-player minimax game—no adversarial divergence and no **mode collapse**.
- **Explicit Likelihood:** Unlike implicit, likelihood-free GANs, diffusion admits tractable density bounds along the forward/reverse chain.
- **Quality and Diversity Together:** Higher perceptual fidelity while covering all modes of the data distribution instead of dropping rare ones.
- **Dead-Simple Objective:** Replace adversarial losses with plain MSE regression on Gaussian noise.

That said, GANs are not obsolete everywhere: on simpler domains where **single-pass inference latency** matters most, GANs stay very competitive.

## Variance Schedules and the $O(1)$ Reparameterization Shortcut

At each forward step, we shrink the previous image slightly by $\sqrt{1 - \beta_t}$ and add Gaussian noise with variance $\beta_t$, where the **variance schedule** $\{\beta_t\}_{t=1}^{T}$ keeps $0 < \beta_t < 1$. Why shrink the signal? To preserve **unit variance**—since $(1 - \beta_t) + \beta_t = 1$, activations neither explode nor vanish on the way to $t = T$. In a standard **linear schedule** over $T = 1000$ steps, $\beta_t$ ramps from $\beta_1 = 10^{-4}$ to $\beta_{1000} = 0.02$; **cosine schedules** offer an alternative decay profile.

Here is the first headache: if you want to train at timestep $t = 500$, simulating $x_0 \to x_1 \to \dots \to x_{500}$ step by step computes and throws away **$499$ intermediate tensors** for every single training image. At scale, that kills throughput. Fortunately, combining Gaussians always yields another Gaussian, so defining per-step retention $\alpha_t = 1 - \beta_t$ and cumulative retention $\bar{\alpha}_t = \prod_{s=1}^{t} \alpha_s$ collapses the entire chain into **one $O(1)$ jump** (using Week 8's reparameterization trick):

$$
x_t = \sqrt{\bar{\alpha}_t}\, x_0 + \sqrt{1 - \bar{\alpha}_t}\, \epsilon, \quad \epsilon \sim \mathcal{N}(0, I)
$$

In plain English, this just says: *to jump straight to corruption level $t$, take a blend of the clean image $x_0$ and fresh Gaussian static $\epsilon$, weighted so their squared shares always add up to $1$.* Under the standard $T = 1000$ linear schedule, that blend smoothly shifts from almost-clean early on ($t = 1$: signal weight $\approx 0.99995$, noise weight $= 0.01$), to mostly fuzzy static midway ($t = 500$: signal $\approx 0.28$, noise $\approx 0.96$), to virtually pure noise at the end ($t = 1000$: signal $\approx 0.006$, noise $\approx 1$). Even better, every jump hands us a free supervised training pair $(x_t, \epsilon)$ for Section 10.2.

---

# 10.2 Reverse Diffusion & DDPMs: Learning to Rebuild

## Why Small Steps Make the Reverse Problem Solvable

If you try to invert the forward chain exactly using Bayes' rule, $q(x_{t-1} \mid x_t)$ forces you to integrate over the entire unknown data distribution $q(x_0)$—completely intractable. The rescue comes from keeping each forward noise step $\beta_t$ small: when the corruption per step is tiny, the true reverse step $q(x_{t-1} \mid x_t)$ is closely approximated by a **Gaussian distribution** whose mean we can learn with a neural network $p_\theta(x_{t-1} \mid x_t)$. Instead of guessing one impossible leap from static to photo, the model strings together $T$ gentle Gaussian nudges.

## Predict the Noise, Not the Clean Image

Once you decide to learn reverse steps, a natural instinct is: *why not ask the network to predict the clean image $x_0$ directly?* At high noise levels, that backfires—just like VAE reconstruction losses, the network hedges across plausible images, producing **mode averaging and blur**.

**Denoising Diffusion Probabilistic Models (DDPMs)** (Ho et al., 2020) show that reparameterizing the variational lower bound (ELBO) so the network $\epsilon_\theta(x_t, t)$ instead predicts the **exact noise $\epsilon$ that was added** strips the training loss down to something breathtakingly simple:

$$
\mathcal{L}_{\text{simple}}(\theta) = \mathbb{E}_{t, x_0, \epsilon}\!\left[\left\|\epsilon - \epsilon_\theta(x_t, t)\right\|^2\right]
$$

In plain English, this just says: *grab a random clean image, pick a random noise level $t$, mix in random static $\epsilon$ in one jump, and penalize the network for how far its noise guess $\epsilon_\theta(x_t, t)$ is from the true static $\epsilon$.* Sampling $t$ uniformly lets a **single shared set of weights $\theta$** learn coarse layout recovery near $t = T$ and razor-fine texture cleanup near $t = 1$.

## The Time-Conditioned U-Net & Two Modes of Operation

The classic DDPM noise predictor is a **time-conditioned U-Net**: its downsampling path reads global context (is this a face or a car?), its upsampling path rebuilds pixel resolution, and **skip connections** hand fine-grained spatial details across matching scales. Because removing noise at $t = 900$ is a totally different task than removing it at $t = 10$, we feed scalar $t$ through **sinusoidal positional embeddings** (borrowed from Week 5 Transformers) and inject that continuous frequency vector throughout the U-Net layers.

Once trained, DDPM runs in two completely different rhythms:

| Phase | How It Runs | Compute Profile |
| :--- | :--- | :--- |
| **Training** | Pick random $x_0$, random $t$, random $\epsilon$; jump to $x_t$ in $O(1)$; predict $\epsilon_\theta(x_t, t)$; step on MSE. | Fast per iteration (no sequential loop over $t$). |
| **Inference (Sampling)** | Start from pure noise $x_T \sim \mathcal{N}(0, I)$; loop backward $t = T \to 1$, subtracting scaled predicted noise and adding fresh noise $\sigma_t z$ (except $z = 0$ at $t = 1$). | Slow (must execute all $T$ sequential U-Net passes). |

Notice that little $+\sigma_t z$ term injected during sampling (turned off at $t = 1$ so the final image is clean). It mirrors **Langevin dynamics**: the predicted noise acts like a deterministic **drift** pulling the iterate toward high-density real data, while the fresh noise $\sigma_t z$ prevents the trajectory from collapsing into over-smoothed averages and keeps samples diverse. This exact DDPM blueprint underpins **Stable Diffusion**, **DALL-E**, and **Imagen**.

---

# 10.3 Latent Diffusion, Guidance & ControlNet: Making It Fast and Steerable

Pixel-space DDPMs work brilliantly in theory, yet run into two brick walls in practice: **brutal compute cost** and **no built-in steering wheel** for text prompts or exact layouts. Section 10.3 solves both.

## The Pixel-Space Bottleneck & Two-Stage Latent Diffusion

Imagine running a pixel-space DDPM on $1000 \times 1000$ RGB images. Every single image carries **$3{,}000{,}000$ ($3\text{M}$) scalar values**, and generating one picture forces $100$ to $1000$ sequential U-Net passes over those $3\text{M}$-dimensional tensors—burning most of your GPU budget perfecting imperceptible high-frequency pixel wiggle. At training scale, a high-resolution pixel-space run can demand up to **$1000$ GPU days**.

**Latent Diffusion Models (LDMs)** fix this by splitting the job into two stages:

1. **Stage 1 — Perceptual Compression (Frozen Autoencoder):** Train an autoencoder once to map image $x$ into a compact **latent representation** $z = \mathcal{E}(x)$ and back via $\hat{x} = \mathcal{D}(z)$, throwing away invisible high-frequency redundancy. Crucially, unlike Week 8's standard VAEs (which flatten images into 1D vectors), an LDM latent $z$ is a **spatially structured 3D feature tensor**—a downsampled 2D grid with channels—so convolutions and patch-based Transformers still understand where objects sit. Stage 1 typically uses either a continuous **VAE** (smooth interpolation, standard for continuous latent diffusion) or a discrete-token **VQGAN** (nearest-neighbor codebook quantization, used in masked variants). Once trained, **both $\mathcal{E}$ and $\mathcal{D}$ are frozen**.
2. **Stage 2 — Latent-Space Denoising & Conditioning:** The entire forward noising and reverse denoising chain happens inside the tiny latent tensor $z$. Classic LDMs run a latent **U-Net**, while modern systems increasingly swap in **Diffusion Transformers (DiTs)** using Week 5 Transformer blocks for stronger scaling. Text conditioning—such as **CLIP text embeddings**—enters at every resolution via **cross-attention**: spatial patches of the noisy latent supply **Queries ($Q$)**, while prompt token embeddings supply **Keys ($K$)** and **Values ($V$)**, letting regions of the image literally ask the prompt what belongs there. At the very end, the frozen decoder $\mathcal{D}$ runs **once** to expand the finished latent back to full pixels.

```mermaid
flowchart LR
    X["Input Image (x)"] --> E["Frozen Encoder (E)"]
    E --> Z0["3D Latent (z_0)"]
    Z0 --> DM["Latent Denoiser: U-Net or DiT"]
    P["CLIP Prompt Tokens (K, V)"] --> DM
    CN["Spatial Map via ControlNet"] --> DM
    DM --> Zhat["Denoised Latent (z_0)"]
    Zhat --> D["Frozen Decoder (D)"]
    D --> Xhat["Generated Image (x_hat)"]
```

That compression leap lets systems like **Stable Diffusion** and **FLUX** crank out **$50{,}000$ samples in minutes** and run smoothly on consumer GPUs.

## Guided Diffusion: Steering Prompts Without Retraining

Once you can generate images fast, you want them to *obey* a target class $y$ or open-ended text prompt $c$—without retraining the whole model every time.

**Classifier Guidance** was the first attempt. Taking the log and gradient of Bayes' rule splits the conditional score cleanly into two parts:

$$
\nabla_{x_t} \log p(x_t \mid y) = \nabla_{x_t} \log p(x_t) + \nabla_{x_t} \log p(y \mid x_t)
$$

In plain English, this just says: *to push a noisy image toward class $y$, follow the unconditional diffusion score toward "real-looking image," plus a nudge from a classifier pointing toward "looks like class $y$."* Neat idea, two painful catches: standard classifiers fail on noisy $x_t$, so you must train a separate **noise-aware classifier** across all $t$, and you are stuck with a **fixed closed set of discrete class labels** rather than open-vocabulary text.

**Classifier-Free Guidance (CFG)** throws away the external classifier completely. During training, you randomly swap the prompt $c$ for a **null token** $\varnothing$ so a *single* network learns to act both conditionally and unconditionally. At inference, you extrapolate away from the unconditioned guess using scalar **guidance scale** $w$:

$$
\tilde{\epsilon}_\theta(x_t, t, c) = (1 + w)\,\epsilon_\theta(x_t, t, c) - w\,\epsilon_\theta(x_t, t, \varnothing)
$$

In plain English, this just says: *start at the unconditional prediction, measure the direction the prompt pulls it ($\epsilon_{\text{cond}} - \epsilon_{\text{uncond}}$), and crank up that prompt-specific push by $(1 + w)$.* (Many codebases rename $s = 1 + w$, so $s = 1$ matches $w = 0$.) Setting $w = 0$ gives plain conditional output; cranking $w > 0$ sharpens prompt faithfulness at the cost of lower sample diversity. You unlock **open-vocabulary text prompts** with no extra classifier, though you pay **$2\times$ per-step inference compute** because each step runs the network twice (once with $c$, once with $\varnothing$).

## ControlNet: Pinning Down Exact Geometry

Even strong CFG text prompts struggle to say *"put a person in this exact pose skeleton"* or *"follow this exact edge map."* **ControlNet** bolts precise spatial control onto a pre-trained diffusion model without wrecking what it already knows, using three pieces:

1. **Locked Base Model:** Freeze every pre-trained diffusion weight.
2. **Trainable Encoder Copy:** Clone the encoder into a parallel branch that reads the spatial control map (edges, depth, pose skeletons).
3. **Zero-Convolution Connections:** Wire that branch back into the locked model using **$1 \times 1$ zero convolutions** (weights and biases initialized to exact $0$).

> [!note] Why Initialize Convolutions to Exact Zero?
> At training step $0$, multiplying by zero guarantees the ControlNet branch adds **identically zero** output—so the base model starts undamaged with zero noise shock. Meanwhile, because the incoming features from the encoder copy are nonzero, backpropagation still computes nonzero gradients right away, smoothly dialing in spatial control as fine-tuning progresses.

---

# 10.4 The Generative Triad & Real-World Applications

Put Weeks 8, 9, and 10 side by side and a crystal-clear engineering trade-off appears: you rarely get speed, stability, smoothness, quality, and diversity all for free.

| Dimension | VAEs (Week 8) | GANs (Week 9) | Diffusion / LDMs (Week 10) |
| :--- | :--- | :--- | :--- |
| **Core Paradigm** | Encoder–decoder | Adversarial (Generator vs. Discriminator) | Iterative noise reversal (Markov chain) |
| **Objective** | Maximize ELBO (reconstruction + KL) | Two-player zero-sum minimax game | Simplified MSE noise prediction (score-based) |
| **Density Estimation** | Explicit lower bound (ELBO) | Likelihood-free (implicit) | Explicit / tractable density estimation |
| **Training Stability** | High (stable) | Low (hard to balance) | High (smooth single-network regression) |
| **Output Sharpness** | Moderate (often blurry) | High (sharp photorealism) | State-of-the-art (beats GANs on FID) |
| **Sample Diversity** | Broad (averages modes) | Prone to mode collapse | Full distribution coverage; no mode collapse |
| **Latent / Conditioning Control** | Smooth latent space (great interpolation) | Less structured latent geometry | Strong text & spatial control (CFG, cross-attention, ControlNet) |
| **Inference Speed** | Fast (single decoder pass) | Lightning-fast (single Generator pass) | Slow (iterative multi-step, e.g., $\sim 1000$ steps; sped up in LDMs) |
| **Best Fit** | Representation learning, interpolation, LDM Stage 1 compression | Simpler domains needing real-time single-pass speed | Complex, diverse domains demanding top quality, diversity & control |

Notice the neat synergy: diffusion models did not bury VAEs—**LDMs literally recruit VAEs** as Stage 1 compressors to keep their smooth latent geometry while fixing their blur with Stage 2 denoising.

Outside synthetic art, the same iterative denoising mindset has spilled across science:

- **Visual & Creative Imagery:** Style transfer, super-resolution scaling, semantic inpainting (filling masked regions coherently), and flagship text-to-image engines (**Stable Diffusion**, **DALL-E**, **Imagen**, **FLUX**).
- **Molecular Drug Design:** Generating **novel small-molecule ligands** optimized for target **binding affinity** in ligand-based drug discovery.
- **Protein Structure Engineering:** Moving structural biology from mere prediction to ***de novo* biological generation**—with **RFDiffusion** synthesizing novel protein backbones from scratch and **AlphaFold 3** embedding diffusion into biomolecular structure prediction.

---

# 10.5 Lab Walkthrough: Building a Tiny DDPM on MNIST

The classroom PyTorch lab turns all of Section 10.1 and 10.2 into three crisp building blocks trained on $28 \times 28$ grayscale **MNIST** digits:

1. **DDPM Noise Scheduler:** Precomputes a linear $\beta_t$ schedule (`torch.linspace`) over $T = 300$ steps, computes $\alpha_t = 1 - \beta_t$ and cumulative $\bar{\alpha}_t$ (`torch.cumprod`), samples random batch timesteps $t$ of shape `(B,)`, reshapes gathered $\bar{\alpha}_t$ to `(B, 1, 1, 1)` so PyTorch **broadcasts** over `(B, C, H, W)` image tensors, draws noise via `torch.randn_like(x_0)`, and returns exact $(x_t, \epsilon)$ training pairs in one jump.
2. **Sinusoidal Positional Embeddings:** Converts each scalar timestep $t$ into a sine/cosine frequency tensor fed into the denoiser so it knows how noisy the input is.
3. **`SimpleUNet` Denoiser:** A lightweight encoder–decoder tailored to $28 \times 28$ MNIST (`down1`, `down2`, `up1`) that predicts a noise tensor of identical shape `(B, C, H, W)`.

Training hooks MNIST up via `DataLoader`, optimizes `SimpleUNet` with **Adam** against **MSE** loss on the injected noise $\epsilon$, and samples $10$ new digits by starting from pure noise and running `for t in reversed(range(T))` with gradient tracking disabled.

> [!warning] Diagnostic Reality Check: Falling Loss $\neq$ Crisp Digits Yet
> In the **2-epoch** demo run, MSE denoising loss drops nicely from **$0.21$** (Epoch 1) to **$0.12$** (Epoch 2)—yet the $10$ generated digits still look **clumsy and noisy**. Do not panic on an exam or in the lab: a steady loss drop confirms the scheduler, embeddings, broadcasting, and backpropagation are all wired properly, while crisp digit generation simply demands far more epochs and tuning.

And notice the grand arc as this week closes: through Week 10, every model—classifiers, VAEs, GANs, and Diffusion—learned from a **static dataset** handed to it in advance. **Week 11 (Reinforcement Learning)** throws away the static dataset and promotes the Markov chain into a **Markov Decision Process (MDP)**, where an agent acts inside a changing environment to earn delayed rewards—setting the stage for aligning LLMs with **RLHF**.

---

# Exam Cheat Sheet: Key Points to Write

## Key Terms & Plain-English Meanings

| Term | Plain-English Meaning |
| :--- | :--- |
| **Forward / Reverse Process** | Fixed parameter-free Markov chain that adds Gaussian noise ($x_0 \to x_T$) vs. learned neural network that iteratively peels it away ($x_T \to x_0$). |
| **Variance Schedule ($\beta_t$)** | Predefined per-step noise variance (linear: $10^{-4} \to 0.02$ over $T = 1000$, or cosine) that keeps degradation gradual and variance bounded. |
| **$\alpha_t$ and $\bar{\alpha}_t$** | Per-step signal retention ($1 - \beta_t$) and cumulative retention ($\prod_{s=1}^t \alpha_s$) enabling $O(1)$ jumps from $x_0$ to $x_t$. |
| **Data Manifold & Score Function** | Low-dimensional surface of real data inside pixel space; $\nabla_{x_t} \log p(x_t)$ points toward denser, more realistic regions. |
| **DDPM** | Denoising Diffusion Probabilistic Model (Ho et al., 2020): trains a time-conditioned U-Net via MSE noise prediction $\epsilon_\theta(x_t, t)$. |
| **Langevin Dynamics** | Reverse-step intuition pairing deterministic score drift ($-\epsilon_\theta$) with calibrated noise ($+\sigma_t z$, set to $0$ at $t = 1$) to preserve diversity. |
| **LDM (Latent Diffusion Model)** | Two-stage architecture: frozen VAE/VQGAN compresses to a 3D latent tensor; U-Net or **DiT** denoises in latent space; decoder runs once at the end. |
| **VQGAN** | Alternative Stage 1 compressor producing discrete-token latent spaces via nearest-neighbor codebook quantization. |
| **CLIP Cross-Attention** | Injects text semantics into denoising: noisy latent patches act as Queries ($Q$), prompt token embeddings act as Keys ($K$) and Values ($V$). |
| **CFG (Classifier-Free Guidance)** | Trains one model with null-token ($\varnothing$) dropout; extrapolates between conditional and unconditional noise at $2\times$ per-step compute. |
| **ControlNet** | Locks base diffusion weights, clones a trainable encoder for spatial maps, and connects via zero-initialized $1 \times 1$ convolutions. |
| **RFDiffusion / AlphaFold 3** | Scientific diffusion landmarks for *de novo* protein backbone generation and biomolecular structure prediction. |

## If Asked in the Exam

- **"Why did diffusion models overtake GANs, and when would you still pick a GAN?"** Hit the 4 pillars (regression stability / no mode collapse, explicit tractable density bounds, superior FID quality + full mode coverage, simple MSE objective). Add the caveat: GANs still win on simpler domains requiring real-time single-pass inference.
- **"How do DDPMs avoid slow sequential simulation during training—and why must inference still loop?"** Quote $\alpha_t$, $\bar{\alpha}_t$, and the closed-form $O(1)$ reparameterization jump (saving $499$ discarded steps at $t = 500$); contrast with inference, where unknown $x_0$ forces $T$ sequential reverse steps with sinusoidal timestep conditioning and Langevin-style $+\sigma_t z$.
- **"How do Latent Diffusion Models solve pixel-space bottlenecks?"** Mention $1000 \times 1000$ RGB $= 3\text{M}$ scalars (up to $1000$ GPU days), Stage 1 frozen VAE/VQGAN producing a **3D spatial latent tensor** (unlike flat 1D VAE vectors), Stage 2 U-Net/DiT + CLIP cross-attention ($Q$ = latent patches, $K, V$ = prompt tokens), and one final decoder pass ($50{,}000$ samples in minutes).
- **"Compare Classifier Guidance vs. Classifier-Free Guidance vs. ControlNet."** Classifier Guidance: Bayes' rule score split, needs external noise-aware classifier, closed class labels only. CFG: null-token $\varnothing$ dropout, single model, open-vocabulary text, $w$ controls alignment vs. diversity, $2\times$ per-step passes. ControlNet: exact spatial geometry (edges/depth/pose), frozen base + trainable encoder clone + zero convolutions.
- **"Compare VAEs, GANs, and Diffusion Models (plus applications)."** Walk through objective, stability, density estimation, sharpness (FID), mode coverage, latent control, and inference speed; link to text-to-image engines, ligand binding-affinity drug design, RFDiffusion, and AlphaFold 3.

## Common Traps to Avoid

- **Treating $t$ as chronological sequence time:** In diffusion, $t$ measures **noise/corruption level** ($t = 0$ clean, $t = T$ pure noise), not video frames or RNN/RL steps.
- **Saying LDM latents are flat 1D vectors like classic VAEs:** LDM Stage 1 outputs a **3D spatially structured feature tensor** so U-Nets and DiTs preserve spatial locality.
- **Forgetting CFG's compute cost or $s = 1 + w$ convention:** CFG doubles per-step inference passes (conditional + unconditional), and $w = 0$ equals $s = 1$ (plain conditional prediction, not unconditional).
- **Assuming zero-initialized convolutions block gradients:** Zero weights/biases mean **zero output shock at step $0$**, *not* dead gradients—nonzero incoming encoder-copy features let backpropagation flow immediately.
