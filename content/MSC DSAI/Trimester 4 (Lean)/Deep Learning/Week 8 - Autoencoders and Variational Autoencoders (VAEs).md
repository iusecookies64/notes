> [!info] Beginner-Friendly Lean Notes
> **What This Week Answers:** How do neural networks switch from *labeling* existing data to *creating* brand-new data—why do standard **Autoencoders** fail as generators, and how do **Variational Autoencoders (VAEs)** fix them using smooth probability maps?
> **Read Time:** ~9 min | **Full Detailed Notes:** [Open Original Note](<../../Trimester 4/Deep Learning/Week 8 - Autoencoders and Variational Autoencoders (VAEs).md>)

# The Big Picture: From Grading Pictures to Painting New Ones

Across Weeks 1–7, most models were **discriminative**—looking at an input and guessing a label (*"Is this a 3 or an 8?"*). **Week 8 flips into Generative Modeling**: learning the hidden recipe behind the data itself so a model can compress signals, catch unseen fraud/defects, and **invent realistic new samples**!

```mermaid
flowchart LR
    A["8.1 Autoencoders (Compress & Rebuild)"] --> B["8.2 Variants + VAEs & Reparameterization"]
    B --> C["8.3 ELBO Loss & Smooth Latent Maps"]
    C --> D["8.4 Images, Drugs & Anomaly Detection"]
    D --> E["8.5 PyTorch MNIST VAE Lab"]
```

---

# 8.1 Generative Modeling and Standard Autoencoders

## Discriminative vs. Generative Models

| Dimension | Discriminative Models | Generative Models |
| :--- | :--- | :--- |
| **What It Learns** | Conditional probability $P(Y \mid X)$ (*label given input*) | Joint $P(X, Y)$ or full data distribution $P(X)$ |
| **Visual Picture** | A **decision boundary** separating classes (e.g., checking loop closure to tell `"3"` from `"8"`) | A **probability landscape** assigning high scores to real data and zero to noise |
| **Superpower** | Classifies existing inputs only | **Creates new realistic data** *and* can classify via Bayes' rule ($P(Y \mid X) = P(X,Y)/P(X)$) — strict superset! |
| **Examples** | SVMs, Logistic Regression, CNN/ViT classifiers | Autoencoders (in generative pipelines), VAEs, Transformers, Diffusion Models |

## Latent Spaces & the Two-Stage Generative Pipeline

Raw inputs are bloated with redundancy: a $256 \times 256$ RGB image has $196{,}608$ pixels; an MNIST digit has $784$; tabular data has $50\text{--}100$ columns. Generating directly in raw pixels is painfully slow, so modern AI compresses inputs into a compact **latent space** (a lower-dimensional hidden summary map with three traits: **Compact**, **Structured** [similar items sit close together], and **Generative** [sampling points yields valid outputs]).

> [!note] How Autoencoders Partner With Diffusion Models (e.g., Stable Diffusion)
> Autoencoders and **Diffusion Models** are **not rivals**—they form a **Two-Stage Generative Pipeline**:
> - **Stage 1 (Compression):** An **autoencoder** shrinks huge images/audio/video into a tiny latent space.
> - **Stage 2 (Generation):** A **Diffusion** or **Autoregressive** model generates new latent codes cheaply, and the autoencoder's decoder blows them back up to full resolution!

## Standard Autoencoder Architecture

An **autoencoder** is a **self-supervised** network (no human labels needed—the raw input $x$ serves as its own target!) built from three parts:

1. **Encoder ($z = f(x)$):** Compresses input $x$ through narrowing nonlinear layers (ReLU/sigmoid), learning curved patterns that linear **PCA** (Principal Component Analysis) cannot capture.
2. **Bottleneck ($\dim(z) < \dim(x)$):** The tightest middle layer—the most **information-dense** layer in the network!
   > [!warning] The Identity-Mapping Trap (Why No Skip Connections!)
   > Without a narrow bottleneck (or regularizer), a $784$-neuron hidden layer trying to copy $784$-pixel MNIST digits simply memorizes the **identity function** ($x \mapsto x$)—getting zero error while learning **nothing**! That is why, unlike Week 3's **U-Net** or **ResNet**, an autoencoder forbids bypass skip connections around the bottleneck.
3. **Decoder ($\hat{x} = g(z)$):** Mirrors the encoder in reverse (e.g., $16 \to 128 \to 784$) to rebuild $\hat{x}$. Because the tiny bottleneck cannot fit random static, it naturally **filters out noise**!

**Reconstruction Loss:** For continuous inputs of $n$ values, standard autoencoders minimize **MSE** (Mean Squared Error):

$$
\mathcal{L}_{\text{MSE}}(x, \hat{x}) = \frac{1}{n} \sum_{i=1}^{n} (x_i - \hat{x}_i)^2
$$

This powers feature extraction, image denoising, dimensionality reduction, and unsupervised anomaly detection.

---

# 8.2 Autoencoder Variants and Variational Autoencoders (VAEs)

## Three Regularized Autoencoder Variants

Standard **undercomplete** autoencoders require $\dim(h) < \dim(x)$. What if you want a wide (**overcomplete**, $\dim(h) \ge \dim(x)$) hidden layer or extra noise immunity without identity copying? Add explicit **inductive biases** (training penalties or input corruption):

| Variant | Trick Added | Bottleneck Needed? | What It Forces the Model to Learn | Best Use |
| :--- | :--- | :---: | :--- | :--- |
| **Standard (Undercomplete)** | Narrow middle layer $\dim(h) < \dim(x)$ | Yes | Discards pixel redundancy | Basic compression & features |
| **Sparse AE** | Activation penalty $\Omega(h)$ ($L_1$ norm $\lambda\sum\|h_j\|$ or KL keeping avg firing low, e.g., $0.05$) | No (works overcomplete!) | Only a few neurons fire per input $\to$ selective, disentangled parts | Sparse data, selective features |
| **Denoising AE (DAE)** | Corrupt input $x \to \tilde{x}$ (Gaussian noise, masking, salt-and-pepper); rebuild **clean** $x$ | Flexible | Copying $\tilde{x}$ fails $\to$ learns the true **data manifold** (clean surface) & projects noise back (like input dropout!) | Image denoising & robust features |
| **Contractive AE (CAE)** | Penalty $\lambda \|J_f(x)\|_F^2 = \lambda\sum (\frac{\partial h_j}{\partial x_i})^2$ (encoder Jacobian Frobenius norm) | Flexible | **Manifold invariance:** ignores off-manifold noise jitter while staying sensitive along real data changes | Noise-invariant encodings |

## Why Standard Autoencoders FAIL as Generators

A deterministic autoencoder maps each training image to one sharp point $z = f(x)$ and cares *only* about rebuilding seen images. In a 2D map, digit `"1"` might land at $(-8, 3)$ and digit `"7"` at $(12, -5)$ with near-zero error—leaving huge empty **latent voids** (dead zones) in between! Pick the midpoint $(2, -1)$ and decode it: you get meaningless garbled static. **Golden rule: low reconstruction error does NOT mean good generative quality!**

## Variational Autoencoders (VAEs) & the Reparameterization Trick

A **VAE** eliminates latent voids by turning single points into overlapping **Gaussian bell curves** pulled toward a standard normal **prior** $p(z) = \mathcal{N}(0, I)$:
- **Probabilistic Encoder (Recognition Model) $q(z \mid x)$:** Outputs a distribution's **mean** $\mu$ and **spread** $\sigma$ (usually parameterized as log-variance $\log \sigma^2$).
- **Probabilistic Decoder (Generative Model) $p(x \mid z)$:** Samples a point $z$ from that bell curve and rebuilds $\hat{x}$.

Because overlapping bell curves cover the whole center around $\mathcal{N}(0, I)$, the decoder learns to turn *every* neighborhood into valid outputs—so at test time, you simply draw random $z \sim \mathcal{N}(0, I)$ and decode brand-new realistic samples!

*(Why can't we train a VAE with reconstruction loss alone? The encoder would shrink $\sigma \to 0$ and scatter $\mu$ far apart, collapsing right back into isolated deterministic dots! We need the **ELBO** objective in `8.3`.)*

### The Reparameterization Trick (Kingma & Welling, 2013)

There is one big training snag: **backpropagation cannot flow through a random dice roll** ($z \sim \mathcal{N}(\mu, \sigma^2)$)! The **Reparameterization Trick** moves the randomness *outside* the network into a parameter-free standard noise variable $\epsilon$:

$$
z = \mu + \sigma \odot \epsilon, \qquad \epsilon \sim \mathcal{N}(0, I)
$$

Check the math: $\mathbb{E}[z] = \mu$ and $\operatorname{Var}(z) = \sigma^2$ (exact same distribution!), yet $z$ is now a clean, differentiable formula in $\mu$ and $\sigma$ ($\frac{\partial z}{\partial \mu} = 1$, $\frac{\partial z}{\partial \sigma} = \epsilon$)—restoring full end-to-end gradient flow into the encoder!

---

# 8.3 The VAE Loss Function (ELBO) and Latent Space Exploration

## Deriving the ELBO (Why Direct Likelihood Fails)

Ideally we want to maximize the probability of real data (**marginal likelihood / model evidence**):

$$
p(x) = \int p(x \mid z)\, p(z)\, dz
$$

With a nonlinear neural decoder, this high-dimensional integral is **mathematically intractable** (even a $10$-point grid in $32$D takes $10^{32}$ runs per image!), making the exact Bayes posterior $p(z \mid x) = \frac{p(x \mid z)p(z)}{p(x)}$ impossible too.

Using our encoder $q(z \mid x)$ and **Jensen's inequality** ($\log \mathbb{E}[U] \ge \mathbb{E}[\log U]$, since $\log$ curves downward), we build a tractable lower bound called the **ELBO (Evidence Lower Bound)**:

$$
\log p(x) \ge \text{ELBO}(x) = \underbrace{\mathbb{E}_{q(z \mid x)}[\log p(x \mid z)]}_{\text{Reconstruction Accuracy}} - \underbrace{D_{\text{KL}}\!\left(q(z \mid x) \,\|\, p(z)\right)}_{\text{Stay Close to } \mathcal{N}(0, I)}
$$

In code, we **minimize** $\mathcal{L}_{\text{VAE}}(x) = -\text{ELBO}(x) = \text{Reconstruction Loss} + \text{KL Penalty}$.
*(Bonus proof via Bayes' rule: the gap $\log p(x) - \text{ELBO}(x) = D_{\text{KL}}(q(z \mid x) \,\|\, p(z \mid x)) \ge 0$, so maximizing ELBO both raises data likelihood AND makes $q(z \mid x)$ match the true posterior!)*

## The Tug-of-War Inside VAE Loss

1. **Reconstruction Loss** ($-\mathbb{E}_{q(z \mid x)}[\log p(x \mid z)]$): Measures output sharpness—**BCE** (Binary Cross-Entropy) for pixels in $[0, 1]$, or **MSE** for continuous Gaussian data. Too strong alone $\implies \sigma \to 0$ (deterministic islands!).
2. **KL Divergence Regularizer** ($D_{\text{KL}}(q(z \mid x) \,\|\, p(z))$): Keeps the latent map smooth and centered at $\mathcal{N}(0, I)$. For diagonal Gaussians, it has a clean **closed-form formula**:
   $$
   D_{\text{KL}}\!\left(q(z \mid x) \,\|\, p(z)\right) = -\frac{1}{2} \sum_{j=1}^{d} \left(1 + \log \sigma_j^2 - \mu_j^2 - \sigma_j^2\right)
   $$
   - Zero penalty at $\mu_j = 0, \sigma_j^2 = 1$; pulls $|\mu_j| > 0$ back toward $0$; **explodes to $+\infty$ if $\sigma_j^2 \to 0$** (blocking point collapse!); penalizes $\sigma_j^2 \to \infty$.
   - > [!warning] Posterior Collapse Trap
     > If the KL penalty completely overpowers reconstruction, every input collapses onto plain $\mathcal{N}(0, I)$ and the decoder **ignores $z$ altogether** (**posterior collapse**)!

## Exploring the Latent Map: Interpolation & Disentanglement

Because real latent spaces have $d = 16, 32,$ or $128$ dimensions, we project them to 2D/3D using **PCA** (linear) or **t-SNE** (nonlinear local clusters) to inspect groupings.

- **Lerp vs. Slerp (Smooth Traversal):**
  - **Linear Interpolation (Lerp):** Straight line $z(t) = (1 - t)z_A + t z_B$ ($t \in [0, 1]$) — works great in low dimensions.
  - **Spherical Linear Interpolation (Slerp):** Follows a curved spherical arc! In high dimensions ($d \gg 1$), Gaussian probability mass concentrates in a hollow **shell** at radius $\sqrt{d}$ rather than at the origin; straight Lerp cuts through the empty low-density center, while Slerp stays on the realistic high-density shell!
- **Entangled vs. Disentangled Representations:**
  - **Entangled** (typical standard AE): Moving one latent slider changes multiple unrelated traits at once.
  - **Disentangled:** Each coordinate controls **one clean independent factor** (age, lighting, or pose), yielding **controllability**, **better downstream performance**, and **interpretability**.
  - Because $p(z) = \mathcal{N}(0, I)$ has independent (isotropic) axes, VAEs naturally nudge coordinates apart. **$\beta$-VAEs** multiply KL by $\beta > 1$ to enforce even cleaner disentanglement (trading slightly softer reconstructions).

---

# 8.4 Applications (and When to Pick AE vs. VAE)

**Selection Rule (Data Density & Void Tolerance):**
- Pick a **Standard Autoencoder** for basic compression, denoising, or **sparse data** where you never sample between points.
- Pick a **VAE** for **dense, complex data** where latent voids are dangerous—image synthesis, medical imaging, or financial fraud detection (where empty voids create blind spots for new fraud schemes!).

| Domain | How the Latent Space Works | Real-World Examples |
| :--- | :--- | :--- |
| **Image Generation** | Smooth continuous map where nearby $z$ decode to similar pictures | **Latent arithmetic** ($z_{\text{person}} + (\bar{z}_{\text{smiling}} - \bar{z}_{\text{neutral}})$ adds a smile while keeping identity!), data augmentation, generative art |
| **Drug Discovery** | Turns discrete chemical graphs into a smooth differentiable landscape | Explore neighbors of active drugs, gradient-optimize solubility & target binding, screen thousands of candidates ***in silico*** (computer simulation) before wet-lab synthesis |
| **Anomaly Detection** *(Label-Free!)* | Train **ONLY on normal data**; unseen anomalies get forced onto the nearest normal template $\implies$ **sharp reconstruction-error spike**! | Financial fraud detection, factory quality inspection (scratches/cracks), rare medical pathology detection |

*(Foundational impact: VAEs bridged classical Bayesian inference with deep backpropagation and form Stage 1 of modern Latent Diffusion models like Stable Diffusion.)*

---

# 8.5 PyTorch Lab Takeaways: Building an MNIST VAE

The Week 8 lab trains a fully connected PyTorch VAE on **MNIST** ($28 \times 28 = 784$ grayscale digits scaled to $[0, 1]$ via `ToTensor`, `batch_size=128`, `Adam`, `5` epochs):

1. **Why predict `logvar` ($\log \sigma^2$) instead of $\sigma$?** Linear layers output any number in $(-\infty, +\infty)$; predicting $\log \sigma^2$ lets the layer stay unconstrained while guaranteeing strictly positive $\sigma^2 = e^{\log \sigma^2} > 0$! Inside `reparameterize`: `std = torch.exp(0.5 * logvar)`, `eps = torch.randn_like(std)`, `return mu + eps * std`.
2. **Exact Loss Formula (`vae_loss`):**
   - **BCE:** `F.binary_cross_entropy(recon_x, x, reduction='sum')`
   - **KLD:** `-0.5 * torch.sum(1 + logvar - mu.pow(2) - logvar.exp())`
   > [!warning] The `reduction='sum'` vs. `reduction='mean'` Trap!
   > Always use **`reduction='sum'`** on BCE to match the ELBO's sum over all $784$ pixels and stay balanced with summed KLD! Switching to `reduction='mean'` shrinks BCE by **$784\times$**, letting KL crush reconstruction and trigger **posterior collapse**!
3. **Training & Interpolation Results:**
   - Average per-image loss drops from **`165` $\to$ `110`** across $5$ epochs (magnitudes in the hundreds are normal because BCE sums across $784$ pixels; stop training once loss **plateaus**).
   - Decoding **$10$ `torch.linspace` steps** between two random vectors $z_A, z_B$ smoothly morphs an indistinct shape into a clear handwritten **`2`**, confirming a continuous, hole-free manifold! *(Slightly blurry after $5$ epochs? Just train more epochs!)*
4. **Extending to Finance/Healthcare:** Swap `input_dim` to normalized tabular transaction features or normal medical scans to flag high-error fraud/pathologies.
5. **Bridge to Week 9 (GANs):** Pixel-wise BCE/MSE averages across uncertain fine textures, making VAE images slightly soft—**Week 9 (GANs)** replaces pixel loss with adversarial two-player training for razor-sharp realism!

---

# Quick Exam Cheat Sheet

## Plain-English Word List

| Term | Simple Meaning |
| :--- | :--- |
| **Discriminative vs. Generative** | Learns class boundary $P(Y \mid X)$ vs. full data landscape $P(X)$ or $P(X,Y)$ (can sample + classify). |
| **Latent Space** | Compact, structured hidden coordinate map stripping away raw pixel/feature clutter. |
| **Identity-Mapping Trap** | Without a narrow bottleneck or penalty, an autoencoder just memorizes $x \mapsto x$ and learns nothing. |
| **Sparse / Denoising / Contractive AE** | Penalizes active neurons ($\Omega(h)$) / rebuilds clean $x$ from noisy $\tilde{x}$ / penalizes encoder Jacobian $\|J_f(x)\|_F^2$. |
| **Latent Voids** | Empty gaps between isolated training dots in a standard AE—decode to garbled noise! |
| **VAE ($q(z \mid x)$ & $p(x \mid z)$)** | Maps inputs to Gaussian bell curves anchored to $\mathcal{N}(0, I)$ so sampling generates valid new data. |
| **Reparameterization Trick** | $z = \mu + \sigma \odot \epsilon$ ($\epsilon \sim \mathcal{N}(0, I)$) — externalizes randomness so backprop flows into the encoder. |
| **ELBO (Evidence Lower Bound)** | Tractable lower bound on $\log p(x)$ via Jensen's inequality: Reconstruction accuracy minus KL penalty. |
| **Posterior Collapse** | Failure when KL overpowers reconstruction (e.g., BCE `reduction='mean'`), making the decoder ignore $z$. |
| **Lerp vs. Slerp** | Straight-line vs. spherical-arc interpolation (Slerp stays on the high-dim Gaussian shell around radius $\sqrt{d}$). |
| **Disentanglement & $\beta$-VAE** | Isolating 1 trait per latent axis (age, pose, lighting); $\beta > 1$ strengthens separation with slight blur trade-off. |
| **Latent Arithmetic & *In Silico*** | Adding trait vectors ($z + \Delta z_{\text{smile}}$) / virtual computer screening of drug candidates before wet labs. |

## How to Answer Typical Subjective Exam Questions

1. **"Contrast discriminative vs. generative models, and explain why standard autoencoders need a bottleneck yet still fail as generators."** — Compare $P(Y \mid X)$ boundaries vs. $P(X,Y)$ landscapes (generative subsumes discriminative via Bayes' rule). Explain the **identity-mapping trap** ($x \mapsto x$ without $\dim(z) < \dim(x)$ or skip-free choke point). Standard AEs fail as generators because point mappings leave **latent voids** (e.g., midpoint between `"1"` and `"7"` decodes to noise)—low reconstruction error $\neq$ generative quality!
2. **"Compare Sparse, Denoising, and Contractive Autoencoders."** — All add inductive bias so even overcomplete hidden layers learn structure: **Sparse** penalizes activations ($L_1$ or KL) for selective units; **DAE** corrupts $x \to \tilde{x}$ and recovers clean $x$ to learn the data manifold; **CAE** adds $\lambda \|J_f(x)\|_F^2$ for **manifold invariance** (flat to off-manifold noise, sensitive along valid data).
3. **"Derive/explain the VAE ELBO loss, the closed-form KL term, and the Reparameterization Trick."** — Direct marginal likelihood $p(x) = \int p(x \mid z)p(z)\,dz$ is intractable; Jensen's inequality gives $\text{ELBO} = \mathbb{E}_{q(z \mid x)}[\log p(x \mid z)] - D_{\text{KL}}(q(z \mid x) \,\|\, p(z))$. Explain the reconstruction (BCE/MSE) vs. KL tug-of-war ($-\frac{1}{2}\sum(1 + \log\sigma_j^2 - \mu_j^2 - \sigma_j^2)$ prevents $\sigma \to 0$ and keeps $\mu \approx 0$, while excess KL causes **posterior collapse**). Explain $z = \mu + \sigma \odot \epsilon$ ($\epsilon \sim \mathcal{N}(0, I)$) to bypass the non-differentiable sampling node.
4. **"Explain Lerp vs. Slerp, Disentanglement ($\beta$-VAEs), and why VAEs use `reduction='sum'` on MNIST BCE."** — In high $d$, Gaussian mass lies on a shell of radius $\sqrt{d}$, so **Slerp** avoids the empty origin that straight **Lerp** cuts through. **Disentanglement** isolates 1 factor per axis (boosted by $\beta$-VAE $\beta > 1$) for controllability and interpretability. Using `reduction='mean'` shrinks 784-pixel BCE $784\times$, letting KL trigger **posterior collapse**!
5. **"How are VAEs used in Drug Discovery, Anomaly Detection, and Modern Diffusion Models?"** — **Drugs:** encode discrete chemical graphs into a continuous space to gradient-optimize solubility/binding and screen *in silico*. **Anomalies:** train *only* on normal data; unseen fraud/defects/tumors produce a high reconstruction-loss spike. **Diffusion:** Autoencoders/VAEs act as **Stage 1** compression/decompression inside the Two-Stage Pipeline (e.g., Stable Diffusion), while Week 9 **GANs** tackle VAE blurriness.
