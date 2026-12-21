Variational Autoencoders (Week 8) provide stable likelihood-based training via the ELBO and smooth latent spaces, but exhibit pixel-averaging blur. Generative Adversarial Networks (Week 9) synthesize sharp samples in one forward pass, but suffer from minimax instability and mode collapse. **Diffusion Models** resolve this trade-off by learning to invert a gradual, fixed Gaussian corruption process over $T$ small steps, combining stable regression training with state-of-the-art sample quality and full distribution coverage.

This framework integrates components from earlier modules: Week 3's **U-Net**, Week 5's **sinusoidal positional embeddings** and **cross-attention**, and Week 8's **reparameterization trick** and **autoencoder compression**. We formalize the forward noising chain (`10.1`), derive the reverse denoising formulation of DDPMs (`10.2`), address compute and controllability via Latent Diffusion, Classifier-Free Guidance, and ControlNet (`10.3`), compare the full generative triad alongside scientific applications (`10.4`), and detail a PyTorch DDPM on MNIST (`10.5`).

# 10.1 Introduction to Diffusion Models and the Forward Diffusion Process

## The Diffusion Paradigm: Destroy Slowly, Learn to Rebuild

Inspired by **non-equilibrium statistical physics** (thermodynamic entropy increase), diffusion models decompose generation into two phases:

1. **Forward Process (Fixed Corruption):** Starting from a clean sample $x_0$, small amounts of Gaussian noise are incrementally injected over $T$ discrete **timesteps**, generating progressively noisier states $x_1, x_2, \dots, x_T$ until $x_T \approx \mathcal{N}(0, I)$. This phase has no learnable parameters and is analytically tractable.
2. **Reverse Process (Learned Denoising):** A parameterized network—classically a **U-Net** $\epsilon_\theta(x_t, t)$—estimates the noise component embedded in $x_t$ at corruption level $t$. Subtracting a scaled fraction of $\epsilon_\theta(x_t, t)$ over $T$ iterative steps transports $x_T \sim \mathcal{N}(0, I)$ back onto the **data manifold** (the lower-dimensional surface occupied by real data within pixel space) via **learned score functions** $\nabla_{x_t} \log p(x_t)$ pointing toward higher-density regions.

> [!note] Overloaded Terms: Timestep $t$ and U-Net
> - **Timestep $t$:** Unlike sequential time in RNNs (Week 4) or RL (Week 11), $t \in \{0, 1, \dots, T\}$ here indexes **corruption level**, from clean data ($t = 0$) to pure isotropic noise ($t = T$).
> - **U-Net:** Repurposed from pixel-wise semantic segmentation (Week 3) to predict a pixel-aligned noise tensor $\epsilon_\theta(x_t, t)$ of the same shape as $x_t$.

> [!note] The Core Duality of Diffusion
> The **forward process** increases entropy via fixed, parameter-free Gaussian transitions, whereas the **reverse process** restores structure through learned neural network weights $\theta$.

<video src="dl_w10_forward_reverse_chain.webm" autoplay loop muted playsinline></video>

Three mathematical components govern the framework:
- **Variance Schedule ($\beta_t$):** Predefined schedule (commonly **linear** or **cosine**) controlling per-step noise variance.
- **Reparameterization Shortcut:** Direct $O(1)$ sampling of $x_t$ from $x_0$ via the cumulative retention factor $\bar{\alpha}_t$:
  $$
  x_t = \sqrt{\bar{\alpha}_t}\, x_0 + \sqrt{1 - \bar{\alpha}_t}\, \epsilon, \quad \epsilon \sim \mathcal{N}(0, I)
  $$
- **Simplified Objective:** Plain MSE regression against the injected noise $\epsilon$:
  $$
  \mathcal{L}_{\text{simple}} = \mathbb{E}_{t, x_0, \epsilon}\!\left[\left\|\epsilon - \epsilon_\theta(x_t, t)\right\|^2\right]
  $$

## Why Diffusion Models Overtook GANs

Diffusion models superseded GANs on complex generative benchmarks for four structural reasons:
1. **Training Stability:** Replacing the fragile two-player minimax game with single-network noise regression eliminates adversarial divergence and **mode collapse**.
2. **Explicit Likelihood (Tractable Density Estimation):** Unlike implicit, likelihood-free GANs, diffusion models permit tractable density bounds along the forward/reverse trajectory.
3. **Superior Quality and Diversity:** On complex, high-resolution, multimodal datasets, diffusion models achieve higher perceptual fidelity and full distribution coverage without dropping modes.
4. **Direct Objective:** Adversarial losses are replaced by simple MSE regression on Gaussian noise.

> [!note] Choosing Between GANs and Diffusion in Practice
> On simpler, lower-complexity distributions where single-pass inference latency is paramount, GANs remain competitive; diffusion dominates when dataset complexity, mode diversity, and perceptual fidelity are the primary criteria.

## Formal Mechanics of the Forward Diffusion Process

The forward pipeline maps a real sample $x_0 \sim q(x_0)$ through a fixed **Markov chain** to terminal **isotropic Gaussian noise** $\mathcal{N}(0, I)$ (mean $0$, identity covariance $I$, independent coordinates). By the **Markov property**, each state $x_t$ depends solely on $x_{t-1}$ and is conditionally independent of $x_0, \dots, x_{t-2}$ (a structure generalized to actions and rewards in Week 11's MDPs).

> [!abstract] Definition: Forward Diffusion Transition Kernel
> Given a variance schedule $\{\beta_t\}_{t=1}^{T}$ with $0 < \beta_t < 1$, each forward transition is defined by
> $$
> q(x_t \mid x_{t-1}) = \mathcal{N}\!\left(x_t;\; \sqrt{1 - \beta_t}\, x_{t-1},\; \beta_t I\right)
> $$

Scaling the mean by $\sqrt{1 - \beta_t}$ preserves unit variance across steps: if $\operatorname{Var}(x_{t-1}) = I$, then $\operatorname{Var}(\sqrt{1 - \beta_t}\, x_{t-1}) + \beta_t I = (1 - \beta_t)I + \beta_t I = I$, preventing signal magnitude from diverging as $t \to T$. Keeping each $\beta_t$ small ensures gradual degradation so reverse transitions remain learnable. In a standard **linear schedule** over $T = 1000$ steps, $\beta_t$ increases from $\beta_1 = 10^{-4}$ to $\beta_T = 0.02$; **cosine schedules** provide an alternative decay profile.

## Closed-Form Direct Sampling and Signal Decay

Simulating $x_0 \to x_1 \to \dots \to x_t$ sequentially inside every training batch is computationally prohibitive. Because linear combinations of independent Gaussians remain Gaussian, the Markov chain telescopes into a single closed-form step. Define:
$$
\begin{aligned}
\alpha_t &= 1 - \beta_t \\
\bar{\alpha}_t &= \prod_{s=1}^{t} \alpha_s
\end{aligned}
$$
where $\alpha_t$ is the **per-step signal retention factor** and $\bar{\alpha}_t$ is the **cumulative signal retention factor** (precomputed once from $\{\beta_t\}$).

> [!theorem] Closed-Form Forward Sampling (Reparameterization Shortcut)
> For any $t \in \{1, \dots, T\}$,
> $$
> q(x_t \mid x_0) = \mathcal{N}\!\left(x_t;\; \sqrt{\bar{\alpha}_t}\, x_0,\; (1 - \bar{\alpha}_t) I\right)
> $$
> Equivalently, via the **reparameterization trick** (Week 8) with $\epsilon \sim \mathcal{N}(0, I)$,
> $$
> x_t = \sqrt{\bar{\alpha}_t}\, x_0 + \sqrt{1 - \bar{\alpha}_t}\, \epsilon
> $$

Unit variance is preserved at every $t$ since $\bar{\alpha}_t + (1 - \bar{\alpha}_t) = 1$. Under the standard $T = 1000$ linear schedule ($\beta_1 = 10^{-4} \to \beta_{1000} = 0.02$):
- **Early ($t = 1$):** $\beta_1 = 0.0001$, $\alpha_1 = \bar{\alpha}_1 = 0.9999 \implies \sqrt{\bar{\alpha}_1} \approx 0.99995$, $\sqrt{1 - \bar{\alpha}_1} = 0.01$.
- **Midway ($t = 500$):** $\bar{\alpha}_{500} \approx 0.078 \implies \sqrt{\bar{\alpha}_{500}} \approx 0.28$, $\sqrt{1 - \bar{\alpha}_{500}} \approx 0.96$.
- **Terminal ($t = 1000$):** $\bar{\alpha}_{1000} \approx 4 \times 10^{-5} \implies \sqrt{\bar{\alpha}_{1000}} \approx 0.006 \approx 0$, $\sqrt{1 - \bar{\alpha}_{1000}} \approx 1$, so $x_T \approx \mathcal{N}(0, I)$.

![[dl_w10_noise_schedules.webp]]

> [!example] Example: Eliminating the Sequential Training Bottleneck at $t = 500$
> Suppose a diffusion model uses a $T = 1000$ step noise schedule $\{\beta_t\}_{t=1}^{1000}$, and a training loop randomly selects timestep $t = 500$ for a clean training image $x_0$. Compare how $x_{500}$ is obtained under naive sequential Markov simulation versus the closed-form reparameterization shortcut, and explain why this matters at training scale.

**Solution:**
Under naive sequential simulation, obtaining $x_{500}$ requires applying $q(x_k \mid x_{k-1})$ sequentially for $k = 1, \dots, 500$, computing and discarding $499$ intermediate tensors per sample, which is prohibitively slow across large datasets.

With the closed-form shortcut, $\bar{\alpha}_{500} = \prod_{s=1}^{500}(1 - \beta_s)$ is precomputed once, a single noise tensor $\epsilon \sim \mathcal{N}(0, I)$ is drawn, and $x_{500}$ is evaluated directly in $O(1)$:
$$
x_{500} = \sqrt{\bar{\alpha}_{500}}\, x_0 + \sqrt{1 - \bar{\alpha}_{500}}\, \epsilon
$$
This collapses $500$ sequential Markov steps into a single vectorized operation. $\blacksquare$

Across $t = 0 \to T$, $\sqrt{\bar{\alpha}_t} \to 0$ (signal decay) while $\sqrt{1 - \bar{\alpha}_t} \to 1$ (noise growth), and every draw $(x_0, \epsilon, t)$ yields an exact supervised pair $(x_t, \epsilon)$ for training the reverse process.

> [!summary] Section 10.1 Key Takeaways
> - Forward diffusion is a fixed Markov chain $q(x_t \mid x_{t-1}) = \mathcal{N}(x_t;\; \sqrt{1 - \beta_t}\, x_{t-1},\; \beta_t I)$ preserving unit variance and converging to $\mathcal{N}(0, I)$.
> - Linear or cosine variance schedules ($\beta_1 = 10^{-4} \to \beta_T = 0.02$ over $T = 1000$ steps) govern signal decay.
> - $\alpha_t = 1 - \beta_t$ and $\bar{\alpha}_t = \prod_{s=1}^t \alpha_s$ allow $O(1)$ direct sampling $x_t = \sqrt{\bar{\alpha}_t}\, x_0 + \sqrt{1 - \bar{\alpha}_t}\, \epsilon$, generating exact $(x_t, \epsilon)$ training pairs.
> - Diffusion outperforms GANs on complex datasets via regression stability, tractable density estimation, superior quality/diversity, and absence of mode collapse.

---

# 10.2 Reverse Diffusion and Denoising Diffusion Probabilistic Models (DDPMs)

## Theoretical Foundations of Reverse Diffusion

Generating samples requires inverting the forward chain from $x_T \sim \mathcal{N}(0, I)$ back to $x_0$. By Bayes' rule, evaluating the exact reverse posterior $q(x_{t-1} \mid x_t)$ requires integrating over the unknown, intractable data distribution $q(x_0)$. However, small forward step sizes guarantee a tractable local approximation:

> [!theorem] Gaussian Approximation of Reverse Transitions
> When the per-step forward noise variances $\beta_t$ are sufficiently small, the intractable true reverse transition $q(x_{t-1} \mid x_t)$ is well-approximated by a **Gaussian distribution**, enabling parameterization via a neural network:
> $$
> p_\theta(x_{t-1} \mid x_t) = \mathcal{N}\!\left(x_{t-1};\; \mu_\theta(x_t, t),\; \sigma_t^2 I\right)
> $$

Chaining $T$ small Gaussian steps allows the model to transport $\mathcal{N}(0, I)$ onto a complex multimodal data manifold without ever fitting a single-shot direct jump.

## Noise Prediction and the DDPM Simplified Objective

Predicting $x_0$ directly from $x_t$ at high noise levels induces mode averaging and visual blur (similar to VAE reconstruction losses). **Denoising Diffusion Probabilistic Models (DDPMs)** (Ho et al., 2020) show that optimizing the variational lower bound (ELBO) on data log-likelihood simplifies dramatically when $\mu_\theta(x_t, t)$ is reparameterized so the network $\epsilon_\theta(x_t, t)$ predicts the **injected Gaussian noise $\epsilon$**:

> [!abstract] Definition: Simplified DDPM Training Objective (Ho et al., 2020)
> Given $x_0 \sim q(x_0)$, $t \sim \text{Uniform}(\{1, \dots, T\})$, and $\epsilon \sim \mathcal{N}(0, I)$, the simplified DDPM objective minimizes
> $$
> \mathcal{L}_{\text{simple}}(\theta) = \mathbb{E}_{t, x_0, \epsilon}\!\left[\left\|\epsilon - \epsilon_\theta\!\left(\sqrt{\bar{\alpha}_t}\, x_0 + \sqrt{1 - \bar{\alpha}_t}\, \epsilon,\; t\right)\right\|^2\right]
> $$

Sampling $t$ uniformly trains a single shared parameter set $\theta$ across all noise regimes, from coarse structure recovery near $t = T$ to fine-detail denoising near $t = 1$.

## The Time-Conditioned U-Net Backbone

DDPMs implement $\epsilon_\theta(x_t, t)$ using a **U-Net** (Week 3)—a symmetric convolutional encoder–decoder with skip connections—mapping $x_t$ to a noise tensor of identical shape:
- **Multi-Scale Context + Skip Connections:** The downsampling encoder extracts global spatial structure while the upsampling decoder restores resolution; skip connections transfer high-resolution encoder features across matching scales.
- **Sinusoidal Positional Timestep Embeddings:** Repurposed from Transformer sequence encodings (Week 5), sinusoidal embeddings map scalar $t$ into a continuous frequency vector injected into feature maps throughout the U-Net, conditioning denoising behavior on the exact noise scale.

![[dl_w10_time_conditioned_unet.webp]]

## DDPM Training and Iterative Sampling Pipelines

### The Active DDPM Training Pipeline

1. Sample clean $x_0 \sim q(x_0)$.
2. Sample $t \sim \text{Uniform}(\{1, \dots, T\})$.
3. Sample $\epsilon \sim \mathcal{N}(0, I)$.
4. Compute $x_t = \sqrt{\bar{\alpha}_t}\, x_0 + \sqrt{1 - \bar{\alpha}_t}\, \epsilon$ in $O(1)$.
5. Predict $\epsilon_\theta(x_t, t)$ using the time-conditioned U-Net.
6. Update $\theta$ by gradient descent on $\|\epsilon - \epsilon_\theta(x_t, t)\|^2$.

### Inference Mode: The Reverse Denoising Update and Langevin Dynamics

At inference, sampling initializes $x_T \sim \mathcal{N}(0, I)$ and iterates from $t = T$ down to $t = 1$:

> [!abstract] Definition: DDPM Reverse Denoising Update Step
> For $t = T, T-1, \dots, 1$, the state $x_{t-1}$ is sampled via
> $$
> x_{t-1} = \frac{1}{\sqrt{\alpha_t}}\!\left(x_t - \frac{1 - \alpha_t}{\sqrt{1 - \bar{\alpha}_t}}\, \epsilon_\theta(x_t, t)\right) + \sigma_t z
> $$
> where $z \sim \mathcal{N}(0, I)$ for $t > 1$ and $z = 0$ at the final step $t = 1$.

Each term has an exact role: $\frac{1 - \alpha_t}{\sqrt{1 - \bar{\alpha}_t}}\epsilon_\theta(x_t, t)$ isolates one reverse step's noise contribution; $\frac{1}{\sqrt{\alpha_t}}$ inverts the forward mean shrinkage $\sqrt{1 - \beta_t} = \sqrt{\alpha_t}$ to yield the learned mean $\mu_\theta(x_t, t)$; and $+\sigma_t z$ injects calibrated stochasticity.

One reverse step executes five stages: (1) noisy input $x_t \to$ (2) timestep embedding injection $\to$ (3) predicted noise field $\epsilon_\theta(x_t, t) \to$ (4) stochastic reverse mean update $\mu_\theta(x_t, t) + \sigma_t z \to$ (5) iterative convergence to $x_0$.

<video src="dl_w10_ddpm_reverse_step.webm" autoplay loop muted playsinline></video>

The stochastic term $+\sigma_t z$ mirrors **Langevin dynamics**: a deterministic **drift** (score guidance $-\epsilon_\theta$) moves iterates toward high-density modes while **stochastic noise** ($\sigma_t z$) prevents collapse to over-smoothed averages and preserves sample diversity (with $z = 0$ at $t = 1$ for clean output). This DDPM formulation forms the basis of **Stable Diffusion**, **DALL-E**, and **Imagen**.

> [!summary] Section 10.2 Key Takeaways
> - Small $\beta_t$ ensures reverse transitions $q(x_{t-1} \mid x_t)$ are well-approximated by learnable Gaussians $p_\theta(x_{t-1} \mid x_t)$.
> - Ho et al.'s (2020) DDPM reparameterizes the reverse mean into MSE noise prediction $\mathcal{L}_{\text{simple}}(\theta)$.
> - A U-Net conditioned via sinusoidal positional embeddings of $t$ handles multi-scale denoising across all corruption levels.
> - Inference runs $T$ reverse Langevin-like steps from $x_T \sim \mathcal{N}(0, I)$ down to $x_0$ ($z = 0$ at $t = 1$).

Pixel-space DDPMs, however, incur extreme compute at high resolutions and offer no native semantic or spatial conditioning mechanism. Section 10.3 addresses both limitations.

---

# 10.3 Latent Diffusion, ControlNet, and Guided Diffusion

## The Pixel-Space Bottleneck

Evaluating a U-Net for $100$ to $1000$ sequential steps directly on high-resolution RGB tensors wastes substantial capacity modeling imperceptible high-frequency pixel fluctuations rather than semantic structure.

> [!example] Example: Dimensionality and Compute Overhead of Pixel-Space Diffusion
> Consider training and running a standard pixel-space diffusion model on $1000 \times 1000$ RGB images with up to $T = 1000$ sequential denoising steps. Quantify the raw per-image dimensionality processed at every denoising step and summarize the resulting training and inference bottlenecks.

**Solution:**
Each $1000 \times 1000$ RGB image has $1000 \times 1000 \times 3 = 3{,}000{,}000$ scalar dimensions. Generating one sample requires $100$ to $1000$ sequential U-Net passes over $3\text{M}$-dimensional tensors, spending most compute on imperceptible high-frequency pixel detail. At training scale, a high-resolution pixel-space run can require up to **$1000$ GPU days**, making both training and real-time inference prohibitive. $\blacksquare$

## Latent Diffusion Models (LDMs): A Two-Stage Architecture

**Latent Diffusion Models (LDMs)** decouple perceptual compression from iterative generative modeling in two stages.

### Stage 1: Perceptual Compression (The Autoencoder Bottleneck)

A pre-trained autoencoder encoder $\mathcal{E}$ compresses image $x$ into a perceptually equivalent **latent representation** $z = \mathcal{E}(x)$, and decoder $\mathcal{D}$ reconstructs $\hat{x} = \mathcal{D}(z)$, discarding imperceptible high-frequency pixel redundancy.

> [!note] Latent Tensor Structure: Standard VAE vs. LDM
> Unlike Week 8's VAEs—which compress images into flat 1D bottleneck vectors—an LDM latent $z = \mathcal{E}(x)$ is a **spatially structured 3D feature tensor** (a downsampled 2D spatial grid with latent channels), preserving spatial locality for convolutional U-Nets and patch-based Transformers.

Stage 1 relies on three design choices:
1. **VAE:** Continuous latent space supporting smooth interpolation (standard choice for continuous latent diffusion).
2. **VQGAN:** Discrete-token latent space via nearest-neighbor codebook quantization (used in masked generation variants).
3. **Frozen Compression Weights:** Once trained, both $\mathcal{E}$ and $\mathcal{D}$ are **frozen** during Stage 2; at inference, $\mathcal{D}$ runs once on the final denoised latent to recover full pixel resolution.

### Stage 2: Conditioning and Generation in Latent Space

The entire forward noising chain and reverse denoising loop run inside the compact latent space $z$:
- **Backbone Evolution (U-Net $\to$ DiT):** Classic LDMs use a latent **U-Net**; modern architectures increasingly adopt **Diffusion Transformers (DiTs)** (replacing convolutional blocks with Week 5 Transformer blocks for superior scaling).
- **Cross-Attention Conditioning:** Conditioning signals—such as **CLIP text embeddings**—enter the denoiser at every resolution level via **cross-attention** (Week 5). Spatial patches of the noisy latent supply **Queries ($Q$)**, while prompt token embeddings supply **Keys ($K$)** and **Values ($V$)**, aligning spatial regions with semantic tokens throughout denoising.

![[dl_w10_ldm_architecture.webp]]

> [!summary] The Efficiency Leap of Latent Diffusion
> By compressing once with a frozen VAE/VQGAN and running iterative denoising in compact latent space, LDMs drastically cut GPU compute while maintaining state-of-the-art fidelity—enabling systems like **Stable Diffusion** and **FLUX** to generate $50{,}000$ samples in minutes and run on consumer GPUs.

## Guided Diffusion: Steering Generation Without Retraining

**Conditional generation** steers denoising toward a class $y$, text prompt $c$, or spatial map. The **guidance problem** asks how to amplify conditional adherence without retraining the generative model from scratch.

### Classifier Guidance

Applying Bayes' rule to $p(x_t \mid y) = \frac{p(y \mid x_t)\, p(x_t)}{p(y)}$, taking logarithms ($\log p(x_t \mid y) = \log p(x_t) + \log p(y \mid x_t) - \log p(y)$), and differentiating with respect to $x_t$ (eliminating $\nabla_{x_t} \log p(y) = 0$) yields:

> [!theorem] Bayes' Rule Factorization for Classifier Guidance
> $$
> \nabla_{x_t} \log p(x_t \mid y) = \nabla_{x_t} \log p(x_t) + \nabla_{x_t} \log p(y \mid x_t)
> $$

An external classifier steers the unconditional diffusion score toward class $y$. However, Classifier Guidance has two major limitations:
- **Noise-Aware Classifier Overhead:** Standard clean-image classifiers fail on noisy $x_t$, requiring a dedicated **noise-aware classifier** trained across all noise levels $t$.
- **Fixed Label Set:** Restricted to closed, predefined discrete classes rather than open-vocabulary text prompts.

### Classifier-Free Guidance (CFG)

**Classifier-Free Guidance (CFG)** eliminates the external classifier by training a *single* model $\epsilon_\theta$ jointly on conditional and unconditional tasks: during training, the conditioning prompt $c$ is randomly replaced by a **null token** $\varnothing$, teaching the same weights $\theta$ to emit both $\epsilon_\theta(x_t, t, c)$ and $\epsilon_\theta(x_t, t, \varnothing)$.

> [!abstract] Definition: Classifier-Free Guidance (CFG) Blending Rule
> Given prompt $c$, null token $\varnothing$, and scalar **guidance scale** $w$, the guided noise prediction at step $t$ is
> $$
> \tilde{\epsilon}_\theta(x_t, t, c) = (1 + w)\,\epsilon_\theta(x_t, t, c) - w\,\epsilon_\theta(x_t, t, \varnothing)
> $$
> Equivalently, in extrapolation form:
> $$
> \tilde{\epsilon}_\theta(x_t, t, c) = \epsilon_\theta(x_t, t, \varnothing) + (1 + w)\!\left(\epsilon_\theta(x_t, t, c) - \epsilon_\theta(x_t, t, \varnothing)\right)
> $$

Setting $w = 0$ recovers standard conditional prediction $\epsilon_\theta(x_t, t, c)$; increasing $w > 0$ amplifies the prompt-specific shift $\epsilon_\theta(x_t, t, c) - \epsilon_\theta(x_t, t, \varnothing)$, increasing prompt alignment at the expense of sample diversity. *(Many codebases parameterize $s = 1 + w$, writing $\tilde{\epsilon}_\theta = \epsilon_{\text{uncond}} + s(\epsilon_{\text{cond}} - \epsilon_{\text{uncond}})$, where $s = 1$ corresponds to $w = 0$.)*

- **Strengths:** No external noise-aware classifier; native support for **open-vocabulary text prompts** (standard in Stable Diffusion).
- **Trade-Off:** Requires **two forward passes per denoising step** (conditional and unconditional), doubling inference compute.

## ControlNet: Adding Precise Spatial Grounding

Text conditioning via CFG cannot reliably specify exact pixel geometry (e.g., edge maps, depth maps, or human pose skeletons). **ControlNet** adds exact spatial conditioning to a pre-trained diffusion model without degrading its base weights via three components:
1. **Locked Base Model:** All pre-trained diffusion weights remain frozen.
2. **Trainable Encoder Copy:** Clones the pre-trained encoder into a trainable branch receiving the spatial control map.
3. **Zero-Convolution Connections:** Injects trainable branch features into the locked base model via **$1 \times 1$ zero convolutions**—convolutional layers whose weights and biases are initialized to exact $0$.

> [!note] Why Zero Convolutions Protect Base Model Quality
> Because weights and biases start at $0$, the trainable ControlNet branch initially contributes identically zero at step $0$, preserving the exact pre-trained base outputs with zero noise shock. Because incoming encoder-copy features are nonzero, backpropagation produces nonzero gradients immediately, smoothly activating spatial control during fine-tuning.

![[dl_w10_cfg_and_controlnet.webp]]

> [!summary] Section 10.3 Key Takeaways
> - **LDMs** overcome pixel-space compute bottlenecks ($3\text{M}$ dims, up to $1000$ GPU days) via frozen VAE/VQGAN compression into a 3D latent tensor $z = \mathcal{E}(x)$ and latent-space denoising (U-Net or DiT) conditioned via CLIP cross-attention.
> - **Classifier Guidance** uses Bayes' rule with an external noise-aware classifier, adding training overhead and restricting control to fixed discrete classes.
> - **Classifier-Free Guidance (CFG)** trains one network with null-token ($\varnothing$) dropout and extrapolates $(1 + w)\epsilon_\theta(x_t, t, c) - w\epsilon_\theta(x_t, t, \varnothing)$, supporting open-vocabulary prompts at $2\times$ per-step inference cost.
> - **ControlNet** injects spatial maps via a trainable encoder clone and zero-initialized $1 \times 1$ convolutions into a locked base model.

Section 10.4 synthesizes VAEs, GANs, and Diffusion Models side by side and surveys cross-domain scientific applications.

---

# 10.4 Diffusion Models: Comparison and Applications

## Comparative Analysis: VAEs, GANs, and Diffusion Models

### Variational Autoencoders (VAEs)
Encoder–decoder architecture maximizing the **ELBO** (reconstruction loss + KL divergence toward a Gaussian prior).
- **Strength:** Smooth, structured latent spaces suited for interpolation and representation learning (and Stage 1 compression in LDMs).
- **Limitation:** Blurry outputs under unimodal Gaussian decoder assumptions on multimodal uncertainty.

### Generative Adversarial Networks (GANs)
Likelihood-free two-player minimax game between Generator and Discriminator.
- **Strength:** Sharp photorealism and single-forward-pass inference.
- **Limitation:** Minimax training instability and mode collapse.

### Diffusion Models (DDPMs and LDMs)
Iterative score-based noise reversal across small Gaussian steps.
- **Strength:** State-of-the-art visual fidelity (outperforming GANs on **FID** benchmarks) and full distribution coverage without mode collapse, alongside tractable density estimation.
- **Limitation:** Slow iterative sampling ($\sim 1000$ sequential steps vs. single-pass GANs), partially mitigated by Latent Diffusion.

### Side-by-Side Comparison of Generative Paradigms

| Dimension | Variational Autoencoders (VAEs) | Generative Adversarial Networks (GANs) | Diffusion Models (DDPMs / LDMs) |
| :--- | :--- | :--- | :--- |
| **Core Paradigm** | Encoder–decoder | Adversarial (Generator vs. Discriminator) | Iterative noise-reversal (forward/reverse Markov chain) |
| **Training Objective** | Maximize ELBO (reconstruction loss + KL divergence) | Two-player zero-sum minimax adversarial loss | Simplified noise-prediction MSE (score-based denoising) |
| **Density Estimation** | Explicit lower bound (ELBO) | Likelihood-free (implicit) | Explicit / tractable density estimation |
| **Training Stability** | High (stable) | Low (unstable; hard to balance and converge) | High (stable, smooth single-network regression) |
| **Output Fidelity / Sharpness** | Moderate (tends to produce blurry outputs) | High (sharp photorealism) | State-of-the-art (beats GANs on FID benchmarks) |
| **Sample Diversity / Coverage** | Broad coverage (averages over modes) | Prone to mode collapse (limited variety) | Full distribution coverage; no mode collapse |
| **Latent Control** | Smooth, structured latent space (ideal for interpolation) | Less structured latent geometry | Strong semantic & spatial control via CFG, cross-attention, and ControlNet (and smooth VAE latents in LDMs) |
| **Inference Speed** | Fast (single decoder pass) | Lightning-fast (single Generator pass) | Slow (iterative multi-step denoising, e.g., $\sim 1000$ steps; accelerated via latent space in LDMs) |
| **Best-Fit Scenarios** | Representation learning, smooth interpolation, Stage 1 latent compression | Simpler domains or real-time applications demanding single-pass speed | Complex, highly diverse datasets requiring peak quality, diversity, and controllable synthesis |

## Cross-Domain Applications of Generative Diffusion

1. **Visual & Creative Imagery:** **Style transfer** (recasting content in a target style), **super-resolution scaling** (upscaling low-resolution images with coherent texture), **semantic inpainting** (filling masked regions consistently with context), and text-to-image systems (**Stable Diffusion**, **DALL-E**, **Imagen**, **FLUX**).
2. **Molecular Drug Design:** Generating **novel small molecules** optimized for target **binding affinity** in **ligand-based drug discovery** (designing small-molecule *ligands* that bind selectively to receptor proteins).
3. **Protein Structure Engineering:** Shifting structural biology from discriminative structure prediction to ***de novo* biological generation**:
   - **RFDiffusion:** Generates novel protein backbones from scratch.
   - **AlphaFold 3:** Integrates diffusion into biomolecular structure prediction.

> [!summary] Section 10.4 Key Takeaways
> - **VAEs** provide smooth latent geometry (powering LDM Stage 1) at the cost of blur; **GANs** give fast single-pass synthesis but suffer instability and mode collapse; **Diffusion Models** achieve top FID and full mode coverage at the cost of multi-step sampling latency.
> - Diffusion powers visual synthesis (**Stable Diffusion**, **DALL-E**, **Imagen**, **FLUX**), **molecular drug design**, and ***de novo* protein engineering** (**RFDiffusion**, **AlphaFold 3**).

Section 10.5 maps the DDPM equations directly onto a PyTorch implementation trained on MNIST.

---

# 10.5 Experiential Learning: Implementing a DDPM on MNIST

## End-to-End PyTorch DDPM Architecture

The classroom PyTorch DDPM implementation on $28 \times 28$ grayscale **MNIST** decomposes into three modules:

1. **DDPM Noise Scheduler Class:**
   - Precomputes the linear schedule $\beta_t$ (`torch.linspace`) over $T = 300$, $\alpha_t = 1 - \beta_t$, and $\bar{\alpha}_t = \prod_{s=1}^t \alpha_s$ (`torch.cumprod`).
   - Uniformly samples integer timesteps $t$ of shape `(B,)` per mini-batch, reshapes gathered $\bar{\alpha}_t$ values to `(B, 1, 1, 1)` for PyTorch **broadcasting** over `(B, C, H, W)`, draws $\epsilon$ via `torch.randn_like(x_0)`, and returns $(x_t, \epsilon)$ via $x_t = \sqrt{\bar{\alpha}_t}\, x_0 + \sqrt{1 - \bar{\alpha}_t}\, \epsilon$.
2. **Sinusoidal Positional Embeddings Module:**
   - Encodes scalar timesteps $t$ into sine/cosine frequency feature tensors injected into the U-Net so the denoiser conditions on corruption level.
3. **Simple U-Net Denoiser (`SimpleUNet`):**
   - Compact convolutional encoder–decoder tailored to MNIST ($28 \times 28$) with downsampling blocks (`down1`, `down2`) and an upsampling block (`up1`), ingesting $x_t$ and timestep embeddings to emit $\epsilon_\theta(x_t, t)$ of shape `(B, C, H, W)` (scaling block depth and channel widths for larger datasets).

## Training on MNIST and Reverse-Sampling Diagnostics

- **Setup:** MNIST converted to tensors via `DataLoader`, $T = 300$ scheduler, `SimpleUNet`, **Adam** optimizer, and **MSE** loss against ground-truth noise $\epsilon$.
- **Executed Convergence:** Across a **2-epoch** demonstration run, MSE denoising loss decreases from **$0.21$** (Epoch 1) to **$0.12$** (Epoch 2), confirming gradient flow and noise estimation.
- **Reverse Sampling & Diagnostics:** Sampling initializes $10$ tensors $x_T \sim \mathcal{N}(0, I)$ and iterates `for t in reversed(range(T))` without gradient tracking, plotting final outputs and intermediate trajectories.

> [!warning] Interpreting Under-Trained DDPM Samples
> After only $2$ training epochs, the $10$ reverse-sampled outputs appear **clumsy and noisy** despite the MSE drop ($0.21 \to 0.12$). Decreasing loss confirms that scheduling, embeddings, and backpropagation are wired correctly, whereas crisp digit synthesis requires substantially more epochs and schedule/architecture tuning.

Up through Week 10, every model—supervised classifiers, VAEs, GANs, and Diffusion Models—learned from a **static dataset** fixed in advance. **Week 11 (Reinforcement Learning)** removes static datasets altogether, generalizing the Markov chain into a **Markov Decision Process (MDP)** where an agent acts sequentially in a dynamic environment to maximize delayed rewards—laying the foundation for LLM alignment via **RLHF**.

---

# Skeleton Index

## 10.1 Introduction to Diffusion Models and the Forward Diffusion Process

### The Diffusion Paradigm: Destroy Slowly, Learn to Rebuild
- State the physical field motivating diffusion models and contrast the roles, parameterizations, and mechanisms of the forward and reverse processes.
- Distinguish the meaning of timestep $t$ and the role of the U-Net in diffusion models from their earlier roles in RNNs/RL and semantic segmentation.
- Define the data manifold and learned score functions, explaining how score functions guide reverse denoising.
- State the three core mathematical components of the diffusion framework (variance schedule, reparameterization shortcut, and simplified objective).

### Why Diffusion Models Overtook GANs
- Identify and explain the four structural advantages of diffusion models over GANs, including training stability, mode collapse, density estimation, and objective formulation.
- State the practical scenario in which GANs remain competitive against diffusion models.

### Formal Mechanics of the Forward Diffusion Process
- State the three components of the forward diffusion pipeline and define isotropic Gaussian noise and the Markov property.
- Write the forward diffusion transition kernel $q(x_t \mid x_{t-1})$ and prove how its mean scaling preserves unit variance across steps.
- Describe linear and cosine variance schedules $\beta_t$, stating the standard linear bounds and step count $T$.

### Closed-Form Direct Sampling and Signal Decay
- Explain the sequential computational bottleneck avoided by closed-form forward sampling.
- Define $\alpha_t$ and $\bar{\alpha}_t$, state the closed-form Gaussian $q(x_t \mid x_0)$ and reparameterization equation for $x_t$, and verify variance preservation across $t$.
- **Example: Eliminating the Sequential Training Bottleneck at $t = 500$** — Suppose a diffusion model uses a $T = 1000$ step noise schedule $\{\beta_t\}_{t=1}^{1000}$, and a training loop randomly selects timestep $t = 500$ for a clean training image $x_0$. Compare how $x_{500}$ is obtained under naive sequential Markov simulation versus the closed-form reparameterization shortcut, and explain why this matters at training scale.
- Track the magnitudes of the signal and noise weights at early, midway, and terminal steps across $t \in [1, 1000]$, and explain how forward sampling produces supervised $(x_t, \epsilon)$ training pairs.

## 10.2 Reverse Diffusion and Denoising Diffusion Probabilistic Models (DDPMs)

### Theoretical Foundations of Reverse Diffusion
- Explain why exact Bayesian inversion of $q(x_{t-1} \mid x_t)$ is intractable and state the small-step condition enabling Gaussian neural parameterization $p_\theta(x_{t-1} \mid x_t)$.

### Noise Prediction and the DDPM Simplified Objective
- Compare predicting $x_0$ directly versus predicting injected noise $\epsilon$, write Ho et al.'s simplified objective $\mathcal{L}_{\text{simple}}(\theta)$, relate it conceptually to ELBO optimization, and define every symbol.

### The Time-Conditioned U-Net Backbone
- Explain how U-Net skip connections and sinusoidal positional timestep embeddings cooperate across noise scales.

### DDPM Training and Iterative Sampling Pipelines
- Outline the six-step DDPM training iteration.
- Write the DDPM reverse denoising update formula for $x_{t-1}$, explain each scaling factor and terminal condition ($z = 0$ at $t = 1$), trace the five stages of a reverse step, and connect the stochastic update to Langevin dynamics.
- Name the flagship generative systems built on DDPM foundations.

## 10.3 Latent Diffusion, ControlNet, and Guided Diffusion

### The Pixel-Space Bottleneck
- Explain why pixel-space diffusion is computationally expensive at high resolutions.
- **Example: Dimensionality and Compute Overhead of Pixel-Space Diffusion** — Consider training and running a standard pixel-space diffusion model on $1000 \times 1000$ RGB images with up to $T = 1000$ sequential denoising steps. Quantify the raw per-image dimensionality processed at every denoising step and summarize the resulting training and inference bottlenecks.

### Latent Diffusion Models (LDMs): A Two-Stage Architecture
- Describe the two-stage LDM architecture, contrasting the spatial structure of an LDM latent $z = \mathcal{E}(x)$ with a standard VAE latent vector.
- Compare VAE versus VQGAN compressors in Stage 1 and state the training/inference state of $\mathcal{E}$ and $\mathcal{D}$.
- Trace the Stage 2 denoising backbone shift (U-Net $\to$ DiT) and explain how cross-attention injects CLIP embeddings (identifying $Q$, $K$, and $V$) alongside LDM efficiency gains.

### Guided Diffusion: Steering Generation Without Retraining
- Formulate the guidance problem, derive the Bayes' rule score factorization for Classifier Guidance, and state its two drawbacks.
- Explain how Classifier-Free Guidance (CFG) trains a single network with null-token ($\varnothing$) dropout, write both forms of the CFG inference blending rule (noting the $s = 1 + w$ convention), and state its strengths and compute trade-off.

### ControlNet: Adding Precise Spatial Grounding
- Explain why text prompts require ControlNet for spatial grounding, describe its three components, and explain how zero-initialized $1 \times 1$ convolutions protect base model quality at step $0$ while receiving gradients immediately.

## 10.4 Diffusion Models: Comparison and Applications

### Comparative Analysis: VAEs, GANs, and Diffusion Models
- Compare VAEs, GANs, and Diffusion Models across core paradigm, training objective, density estimation, stability, FID/sharpness, mode coverage, latent control, inference speed, and best-fit scenarios.

### Cross-Domain Applications of Generative Diffusion
- Summarize diffusion applications across visual imagery (style transfer, super-resolution, semantic inpainting, text-to-image engines), molecular drug design (binding affinity, ligands), and *de novo* protein structure engineering (RFDiffusion, AlphaFold 3).

## 10.5 Experiential Learning: Implementing a DDPM on MNIST

### End-to-End PyTorch DDPM Architecture
- Describe the PyTorch DDPM noise scheduler (`torch.linspace`, `torch.cumprod`, `(B, 1, 1, 1)` broadcasting, `torch.randn_like`), sinusoidal timestep embeddings, and `SimpleUNet` architecture for MNIST.

### Training on MNIST and Reverse-Sampling Diagnostics
- Outline the MNIST training setup ($T = 300$, Adam, MSE), interpret the 2-epoch loss trend ($0.21 \to 0.12$) alongside visual reverse-sampling diagnostics, and motivate the transition to Week 11 (Reinforcement Learning).
