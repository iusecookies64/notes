Across Weeks 1 through 7, deep learning architectures primarily solved **discriminative** tasks—mapping observed inputs to class labels, bounding boxes, pixel masks, or next-token distributions. **Week 8** shifts to **Generative Modeling**: learning the underlying data distribution $P(X)$ directly so a model can both compress inputs into structured representations and synthesize novel samples.

Section 8.1 contrasts discriminative and generative modeling and introduces the deterministic **autoencoder**. Section 8.2 covers regularized autoencoder variants (sparse, denoising, contractive), diagnoses why deterministic autoencoders fail as generators, and introduces **Variational Autoencoders (VAEs)** with the **reparameterization trick**. Section 8.3 derives the **Evidence Lower Bound (ELBO)** via Jensen's inequality, analyzes its closed-form KL regularizer, and examines latent interpolation and disentanglement. Section 8.4 surveys vision, drug discovery, and anomaly detection applications, and Section 8.5 details a PyTorch MNIST VAE implementation.

# 8.1 Introduction to Generative Modelling and Autoencoders

## Introduction to Generative Modelling

### Discriminative vs. Generative Models

Supervised and unsupervised models split into two probabilistic paradigms depending on which distribution they estimate.

> [!abstract] Definition: Discriminative Model
> A **discriminative model** learns the conditional probability distribution $P(Y \mid X)$—that is, given an observed input $X$, it estimates the probability of each possible class label $Y$.

Examples include Support Vector Machines (SVMs), Logistic Regression, and standard CNN or Transformer classifiers. Geometrically, a discriminative model learns a **decision boundary** separating classes in feature space (e.g., distinguishing handwritten "$3$" from "$8$" by checking loop closure). Because it models only the boundary between classes rather than the data distribution itself, it can classify existing inputs but cannot synthesize new instances.

> [!abstract] Definition: Generative Model
> A **generative model** learns the joint probability distribution $P(X, Y)$—or, in the unsupervised setting where no labels exist, the full marginal data distribution $P(X)$—capturing the underlying process by which the data is generated.

Geometrically, a generative model constructs a **probability landscape** over the input space, assigning high density to valid data configurations and near-zero density to unstructured noise, enabling direct sampling of novel instances. Moreover, generative models strictly subsume discriminative models: knowing $P(X, Y)$ (or $P(X \mid Y)$ and $P(Y)$) yields $P(Y \mid X) = P(X, Y) / P(X)$ via Bayes' rule.

> [!figure] Figure Placeholder: Figure 8.1 - Contrast between a discriminative model learning a rigid decision boundary separating classes and a generative model learning a continuous probability landscape over the data distribution.

| Dimension | Discriminative Models | Generative Models |
| :--- | :--- | :--- |
| **Learning Objective** | Conditional distribution $P(Y \mid X)$ | Joint distribution $P(X, Y)$ or data distribution $P(X)$ |
| **Geometric View** | Rigid decision boundary separating classes | Rich probability landscape over the input space |
| **Core Capability** | Categorization / prediction on existing inputs only | Sampling new, realistic data *and* classification (strict superset) |
| **Typical Examples** | SVMs, Logistic Regression, standard classifiers | Autoencoders (in generative pipelines), VAEs, Transformers, Diffusion Models |

> [!note] The Bridge to Generative AI
> Autoencoders and VAEs—alongside Transformers—mark the transition from discriminative prediction to **Generative AI** (and the generative backbones of modern Agentic AI systems), internalizing statistical data structure to synthesize novel content without relying solely on class labels.

### Latent Spaces and Representation Compression

Modeling $P(X)$ directly in raw coordinate space is computationally expensive and statistically redundant: a $256 \times 256$ RGB image has $196{,}608$ pixels, an MNIST digit has $784$ pixels, audio spans tens of thousands of samples, and tabular records commonly span $50$–$100$ features. Generative models therefore compress inputs into a lower-dimensional **latent space**.

> [!abstract] Definition: Latent Space
> A **latent space** is a lower-dimensional internal representation that eliminates redundancy while preserving essential structure, capturing the most semantically significant aspects of high-dimensional data.

*(Terminology note: "latent space" denotes deterministic compressed coordinate vectors in standard autoencoders, a continuous probability density regularized by a prior in VAEs, and a perceptual compression space for iterative denoising in latent diffusion models.)*

A well-learned latent space exhibits three properties:
1. **Compact:** Compresses high-dimensional raw signals into low-dimensional coordinates, reducing memory, bandwidth, and compute.
2. **Structured:** Groups semantically similar inputs into coherent neighborhoods so smooth paths correspond to meaningful transitions.
3. **Generative:** Coordinates sampled inside the space decode back into plausible, novel data instances.

### The Two-Stage Generative Pipeline

Because running iterative or autoregressive synthesis directly over raw high-dimensional pixels or waveforms is prohibitively slow, modern generative systems decouple compression from synthesis:

1. **Stage 1 — Compression:** An **autoencoder** maps raw inputs (images, video, audio) into a compact, structured latent space, discarding pixel-level redundancy.
2. **Stage 2 — Generation:** A generative model—such as a **Diffusion Model** (iterative denoising) or an **Autoregressive Model** (sequential latent-token prediction)—synthesizes new latent codes, which the autoencoder decoder decompresses back to full resolution.

> [!note] Connection to Diffusion Models (Week 8 Review Q&A)
> Autoencoders are not mutually exclusive with **Diffusion Models** (e.g., Stable Diffusion); rather, autoencoders form the architectural Stage 1 compression and decompression backbone on which latent diffusion performs iterative noising and denoising.

## Autoencoder Architecture

### The Self-Supervised Encoder–Bottleneck–Decoder Pipeline

> [!abstract] Definition: Autoencoder
> An **autoencoder** is a neural network trained to reconstruct its own input $x$. It compresses the input through an **encoder** into a compact latent code $z$ and then recovers a reconstruction $\hat{x}$ through a **decoder**, learning entirely from the discrepancy between $x$ and $\hat{x}$.

Because the raw input $x$ acts as its own target without external labels, training is **self-supervised**.

*(Terminology note: unlike Week 3's **U-Net**, which maps images to segmentation masks with skip connections bypassing the middle, or Weeks 4–5's **Seq2Seq/Transformer**, which translates between distinct sequences, an autoencoder maps $x \to \hat{x}$ in the same domain and forbids bypass skip connections so all information must pass through $z$.)*

> [!figure] Figure Placeholder: Figure 8.2 - Standard autoencoder pipeline showing input $x$ entering the encoder, passing through the narrow latent bottleneck $z$, expanding through the decoder to $\hat{x}$, and feeding back via reconstruction loss.

### The Encoder

The **encoder** implements a parameterized non-linear compression mapping $f$ from input $x$ to latent code $z$:

$$
z = f(x)
$$

Built from progressively narrowing dense or convolutional layers with non-linear activations (e.g., ReLU, sigmoid), the encoder provides:
- **Dimensionality reduction:** Discards redundant feature correlations while retaining global structure.
- **Non-linear feature extraction:** Learns curved manifold representations unattainable by linear Principal Component Analysis (PCA).

### The Bottleneck

The **bottleneck** is the narrowest hidden layer, satisfying $\dim(z) < \dim(x)$. Without a dimension pinch or regularizer, a $784$-neuron hidden layer trained to reconstruct $784$-pixel MNIST digits can trivially minimize error to zero by learning the **identity mapping** ($x \mapsto x$) without extracting any structural features.

> [!warning] The Identity-Mapping Trap
> Without a bottleneck constraint (or an equivalent regularizer), a neural network trained to reconstruct its own input can simply **memorize the identity mapping**—copying $x$ directly to $\hat{x}$ without learning any meaningful structure or features.

*(Terminology note: unlike Week 3's **ResNet** $1 \times 1$ bottleneck—which reduces FLOPs while an identity skip connection bypasses it—an autoencoder bottleneck has no bypass and acts as a strict information choke point.)*

Because every reconstruction cue must traverse $z$, the bottleneck is the most **information-dense layer** in the model.

> [!figure] Figure Placeholder: Figure 8.3 - Layer-width profile of an autoencoder highlighting the bottleneck as the narrowest, most information-dense layer between encoder and decoder.

### The Decoder

The **decoder** implements a parameterized non-linear decompression mapping $g$ from latent code $z$ back to input space:

$$
\hat{x} = g(z)
$$

Typically structured symmetrically to the encoder in reverse (e.g., $16 \to 128 \to 784$ for an encoder $784 \to 128 \to 16$), the decoder exhibits:
1. **Symmetric design:** Mirrors encoder layer widths in reverse order.
2. **Noise filtering:** Lacks bottleneck capacity to preserve random input noise, reconstructing the clean underlying signal.
3. **Output fidelity:** Minimizes discrepancy between $\hat{x}$ and $x$ to enforce informative compression in $z$.

### Reconstruction Loss

For continuous inputs of $n$ components (e.g., $n = 784$ pixels), training minimizes the **Mean Squared Error (MSE)** reconstruction loss:

$$
\mathcal{L}_{\text{MSE}}(x, \hat{x}) = \frac{1}{n} \sum_{i=1}^{n} (x_i - \hat{x}_i)^2
$$

where $x_i$ and $\hat{x}_i$ are the $i$-th ground-truth and reconstructed components. Minimizing $\mathcal{L}_{\text{MSE}}$ penalizes componentwise discrepancy, drives compact encoding through the bottleneck, and enables self-supervised optimization for **feature extraction**, **image denoising**, **dimensionality reduction**, and **unsupervised anomaly detection**.

> [!summary] Section 8.1 Takeaways
> - **Discriminative vs. Generative:** Discriminative models learn $P(Y \mid X)$; generative models learn $P(X)$ or $P(X, Y)$, strictly subsuming classification while enabling synthesis.
> - **Two-Stage Pipeline:** Autoencoders perform Stage 1 latent compression for Stage 2 latent generative models (diffusion, autoregressive).
> - **Autoencoder Triad:** Encoder ($z = f(x)$), bottleneck ($\dim(z) < \dim(x)$ preventing identity memorization), and decoder ($\hat{x} = g(z)$) trained via self-supervised reconstruction loss.

While an undercomplete bottleneck prevents trivial copying, overcomplete or robust representation learning requires alternative inductive biases—and even regularized deterministic autoencoders remain unable to generate novel samples reliably.

---

# 8.2 Autoencoder Variants and Variational Autoencoders (VAEs)

## Types of Autoencoders

Representing the hidden layer as $h = f(x)$ and reconstruction as $x' = g(h)$, **undercomplete** autoencoders enforce $\dim(h) < \dim(x)$. To support **overcomplete** layers ($\dim(h) \ge \dim(x)$) or greater perturbation robustness without identity copying, regularized variants introduce explicit **inductive biases** into the training objective or input pipeline.

### Sparse Autoencoders

A **sparse autoencoder** allows wide or overcomplete hidden layers while constraining almost all hidden units to remain near zero for any given input, forcing each active unit to encode a selective, reusable pattern.

> [!abstract] Definition: Sparse Autoencoder Objective
> A **sparse autoencoder** augments the standard reconstruction loss with a sparsity penalty $\Omega(h)$ applied to the latent activations $h = f(x)$:
> $$
> \mathcal{L}_{\text{sparse}}(x) = \mathcal{L}_{\text{recon}}\!\left(x, g(f(x))\right) + \Omega(h)
> $$
> where $\Omega(h)$ is typically either an $L_1$ norm penalty on $h$ or a KL divergence penalizing deviations from a low target average activation rate.

An **$L_1$ penalty** ($\lambda \sum_j |h_j|$) drives unneeded activations to zero, while a **KL divergence penalty** constrains each neuron's batch-averaged firing rate toward a low target (e.g., $0.05$). This sparsity pressure induces selective, disentangled features suitable for feature extraction and inherently sparse domains.

> [!figure] Figure Placeholder: Figure 8.4 - Overcomplete sparse autoencoder hidden layer illustrating only a small fraction of units firing for a given input under a sparsity penalty.

### Denoising Autoencoders (DAEs)

**Denoising autoencoders (DAEs)** break the identity-mapping trap by corrupting inputs prior to encoding and requiring recovery of the uncorrupted target.

> [!abstract] Definition: Denoising Autoencoder (DAE)
> A **denoising autoencoder** first corrupts a clean input $x$ into a noisy version $\tilde{x}$ via a conditional corruption distribution $C(\tilde{x} \mid x)$—such as additive Gaussian noise, random masking, or salt-and-pepper noise—and trains the encoder–decoder to reconstruct the original **clean** input $x$ from $\tilde{x}$:
> $$
> x \xrightarrow{\;C(\tilde{x} \mid x)\;} \tilde{x} \xrightarrow{\;\text{Encoder}\;} h = f(\tilde{x}) \xrightarrow{\;\text{Decoder}\;} \hat{x} = g(h) \approx x
> $$

Because copying $\tilde{x}$ reproduces the corruption and incurs high loss against $x$, the DAE must learn the **data manifold**—the low-dimensional surface of realistic inputs embedded within ambient pixel space—and project off-manifold noise back onto it, acting similarly to input dropout and improving generalization and image restoration.

### Contractive Autoencoders (CAEs)

**Contractive autoencoders (CAEs)** regularize the encoder analytically by penalizing its local Jacobian sensitivity with respect to input perturbations.

> [!abstract] Definition: Contractive Autoencoder (CAE) Objective
> A **contractive autoencoder** adds a Jacobian penalty—the squared Frobenius norm of the encoder's Jacobian matrix $J_f(x)$—to the reconstruction loss:
> $$
> \mathcal{L}_{\text{CAE}}(x) = \mathcal{L}_{\text{recon}}\!\left(x, g(f(x))\right) + \lambda \left\| J_f(x) \right\|_F^2
> $$
> where $J_f(x)$ captures all first-order partial derivatives of the latent code $h$ with respect to the input $x$, and $\lambda > 0$ controls the penalty strength.

With squared Frobenius norm

$$
\left\| J_f(x) \right\|_F^2 = \sum_{i, j} \left( \frac{\partial h_j}{\partial x_i} \right)^2,
$$

the competing objectives induce **manifold invariance**:
- **Locally flat off the manifold:** Minimizing $\|J_f(x)\|_F^2$ contracts perturbations orthogonal to the data manifold (noise, sensor jitter) so perturbed inputs map to nearly identical codes $h$.
- **Sensitive along the manifold:** $\mathcal{L}_{\text{recon}}$ prevents trivial collapse ($J_f(x) = 0$) by requiring distinct valid inputs along the data manifold to remain separable in $h$.

> [!figure] Figure Placeholder: Figure 8.5 - Contractive autoencoder geometry showing large off-manifold perturbations mapping to nearly identical latent codes while movement along the data manifold preserves distinct encodings.

### Comparison of Autoencoder Variants

| Autoencoder Variant | Regularization Mechanism | Bottleneck Requirement | Key Inductive Bias / Effect | Primary Use Cases |
| :--- | :--- | :--- | :--- | :--- |
| **Standard (Undercomplete)** | Architectural width constraint $\dim(h) < \dim(x)$ | Narrow bottleneck required | Compresses data by discarding redundancy | Dimensionality reduction, basic feature extraction |
| **Sparse AE** | Sparsity penalty $\Omega(h)$ ($L_1$ or KL divergence to low activation) | Works even with overcomplete hidden layers | Only a few units fire per input; selective, high-level features | Sparse data, disentangled feature extraction |
| **Denoising AE (DAE)** | Input corruption $\tilde{x} \sim C(\tilde{x} \mid x)$ (Gaussian, masking, salt-and-pepper) | Flexible | Learns data manifold by projecting noisy inputs back to clean $x$; acts like input dropout | Image denoising/restoration, robust representation learning |
| **Contractive AE (CAE)** | Squared Frobenius norm of encoder Jacobian $\left\| J_f(x) \right\|_F^2$ | Flexible | Locally flat off-manifold, sensitive along manifold (**manifold invariance**) | Noise-resistant, invariant feature encodings |

## Variational Autoencoders (VAEs)

### Why Standard Autoencoders Fail as Generative Models

Deterministic autoencoders map each input $x$ to a single fixed coordinate $z = f(x)$, optimizing solely for reconstruction accuracy on seen training points with zero structural constraint on global latent layout. In a 2D MNIST latent space, the encoder can map digit "$1$" near $(-8, 3)$ and digit "$7$" near $(12, -5)$ with near-zero reconstruction error, yet the intervening midpoint $(2, -1)$ lies in an unvisited **latent void** that decodes to garbled artifacts. Thus, **low reconstruction error does not imply high generative quality**:

1. **Isolated point mapping:** Training examples cluster into discrete, irregular islands.
2. **No continuous manifold (unstructured gaps):** Random sampling or linear traversal across voids produces unrealistic noise or artifacts.
3. **Unsuitability for dense generation:** Dense, complex data distributions cannot tolerate unmodeled voids.

> [!figure] Figure Placeholder: Figure 8.6 - Contrast between a standard autoencoder's sparse latent space (isolated clusters separated by meaningless voids) and a VAE's continuous, overlapping latent space.

### Probabilistic Architecture: Recognition and Generative Models

A **Variational Autoencoder (VAE)** eliminates latent voids by mapping each input to a probability distribution over latent space anchored to a standard isotropic Gaussian prior:
- **Prior $p(z) = \mathcal{N}(0, I)$:** Baseline isotropic distribution over latent codes.
- **Approximate posterior / recognition model $q(z \mid x)$:** Probabilistic encoder mapping $x$ to Gaussian parameters $(\mu, \sigma)$.
- **Likelihood / generative model $p(x \mid z)$:** Probabilistic decoder mapping sampled $z$ back to input space $\hat{x}$.

> [!abstract] Definition: Variational Autoencoder (VAE)
> A **Variational Autoencoder** is a probabilistic generative model composed of two neural networks operating over a latent variable $z$ with a standard Gaussian prior $p(z) = \mathcal{N}(0, I)$:
> 1. **Probabilistic Encoder (Recognition Model) $q(z \mid x)$:** Maps an input $x$ to the parameters of a Gaussian distribution—a mean vector $\mu$ and a standard deviation $\sigma$ (or variance $\sigma^2$, often parameterized as log-variance $\log \sigma^2$).
> 2. **Probabilistic Decoder (Generative Model) $p(x \mid z)$:** Takes a latent vector $z$ sampled from $q(z \mid x)$ and reconstructs (or generates) an output $\hat{x}$ in the original data space.

Because each input encodes to an overlapping Gaussian region rather than a discrete point, the decoder must reconstruct valid outputs across entire neighborhoods. Anchored around $\mathcal{N}(0, I)$, distributions overlap smoothly, enabling generation by sampling $z \sim \mathcal{N}(0, I)$ and running the decoder alone.

### Overview of the Evidence Lower Bound (ELBO)

Training a probabilistic encoder–decoder with reconstruction loss alone causes optimization collapse: the encoder drives $\sigma \to 0$ and separates means $\mu$ arbitrarily far apart, reverting to deterministic isolated islands. Training therefore maximizes the **Evidence Lower Bound (ELBO)**, balancing:

1. **Reconstruction fidelity:** Ensures $p(x \mid z)$ accurately recovers $x$ from sampled $z$, preserving informative separation.
2. **KL divergence regularization:** Penalizes $D_{\text{KL}}(q(z \mid x) \,\|\, p(z))$ toward $\mathcal{N}(0, I)$ (or $\mathcal{N}(0, 1)$ in 1D), pulling means toward $0$ and variances toward $1$ to prevent deterministic collapse ($\sigma \to 0$) and cluster scattering.

Balancing these forces yields a **continuous, complete latent space** supporting smooth interpolation and synthesis.

### The Reparameterization Trick

Sampling $z \sim \mathcal{N}(\mu, \sigma^2)$ introduces a **stochastic node** inside the computational graph through which backpropagation cannot differentiate with respect to $\mu$ and $\sigma$.

> [!theorem] The Reparameterization Trick (Kingma & Welling, 2013)
> Rather than sampling $z$ directly from $\mathcal{N}(\mu, \sigma^2)$, externalize all stochasticity into an independent auxiliary noise variable $\epsilon$ drawn from a fixed standard normal distribution, and express $z$ as a deterministic, differentiable function of $\mu$ and $\sigma$:
> $$
> z = \mu + \sigma \odot \epsilon, \qquad \epsilon \sim \mathcal{N}(0, I)
> $$
> (written componentwise as $z = \mu + \sigma \epsilon$ with $\epsilon \sim \mathcal{N}(0, 1)$).

Since $\epsilon_j \sim \mathcal{N}(0, 1)$ is parameter-free, the moments of $z_j = \mu_j + \sigma_j \epsilon_j$ match $\mathcal{N}(\mu, \operatorname{diag}(\sigma^2))$ identically:

$$
\mathbb{E}[z_j] = \mu_j + \sigma_j\,\mathbb{E}[\epsilon_j] = \mu_j, \qquad \operatorname{Var}(z_j) = \sigma_j^2\,\operatorname{Var}(\epsilon_j) = \sigma_j^2
$$

and an affine transform of a Gaussian remains Gaussian. Treating $\epsilon$ as an external input renders $z$ deterministic and differentiable in $\mu$ and $\sigma$ ($\frac{\partial z}{\partial \mu} = 1$, $\frac{\partial z}{\partial \sigma} = \epsilon$), restoring **end-to-end backpropagation** to the encoder.

> [!figure] Figure Placeholder: Figure 8.7 - Computational graph comparison before and after the reparameterization trick: a blocked stochastic node $z \sim \mathcal{N}(\mu, \sigma^2)$ (left) versus externalized noise $\epsilon \sim \mathcal{N}(0, I)$ allowing unobstructed gradient flow through $\mu$ and $\sigma$ (right).

> [!summary] Section 8.2 Takeaways
> - **Autoencoder Variants:** Sparse AEs penalize hidden activations ($\Omega(h)$); DAEs reconstruct clean targets from corrupted inputs $C(\tilde{x} \mid x)$; CAEs penalize $\|J_f(x)\|_F^2$ for manifold invariance.
> - **Probabilistic Shift:** VAEs replace point encodings with distributions $q(z \mid x)$ to eliminate latent voids.
> - **ELBO & Reparameterization:** The ELBO balances reconstruction against KL regularization toward $\mathcal{N}(0, I)$, while $z = \mu + \sigma \odot \epsilon$ enables end-to-end gradient flow.

Section 8.3 derives the ELBO formally from maximum likelihood and Bayes' theorem, gives the closed-form Gaussian KL formula, and analyzes latent traversal and disentanglement.

---

# 8.3 VAE Loss Function and Latent Space Exploration

## Deriving and Deconstructing the VAE Loss Function

### From Deterministic Points to Probabilistic Distributions

Moving from deterministic point mappings ($x \mapsto z$) to probabilistic distributions ($x \mapsto (\mu, \sigma^2)$) produces a continuous, sampleable generative manifold. To formalize its training objective, we apply **maximum likelihood estimation** to the data distribution.

### Why Direct Marginal Likelihood Optimization Is Intractable

Maximum likelihood maximizes the **marginal likelihood** (or **model evidence**) $p(x)$—equivalently $\log p(x)$—by marginalizing over latent $z$:

$$
p(x) = \int p(x \mid z)\, p(z)\, dz
$$

When $p(x \mid z)$ is a non-linear neural decoder, this integral has no closed form and is **mathematically intractable** in high dimensions (e.g., for $z \in \mathbb{R}^{32}$, even a $10$-point grid per axis requires $10^{32}$ decoder evaluations per sample). By **Bayes' theorem**, the true posterior

$$
p(z \mid x) = \frac{p(x \mid z)\, p(z)}{p(x)}
$$

depends on $p(x)$ in the denominator and is equally intractable. Variational inference therefore introduces a tractable parametric recognition network $q_\phi(z \mid x)$ (abbreviated $q(z \mid x)$) paired with generative decoder $p_\theta(x \mid z)$ ($p(x \mid z)$) to approximate $p(z \mid x)$.

### The Evidence Lower Bound (ELBO) as a Surrogate Objective

1. **Intractable Target:** Express marginal log-likelihood via joint $p(x, z) = p(x \mid z)\, p(z)$ as $\log p(x) = \log \int p(x, z)\, dz$.
2. **Derive the ELBO via Jensen's Inequality:** Introduce $q(z \mid x)$ to rewrite the integral as an expectation over $q(z \mid x)$, then apply **Jensen's inequality** ($\log \mathbb{E}[U] \ge \mathbb{E}[\log U]$ by concavity of $\log$):
   $$
   \begin{aligned}
   \log p(x) &= \log \int p(x, z)\, dz \\
             &= \log \int q(z \mid x)\, \frac{p(x, z)}{q(z \mid x)}\, dz \\
             &= \log \mathbb{E}_{q(z \mid x)} \!\left[ \frac{p(x, z)}{q(z \mid x)} \right] \\
             &\ge \mathbb{E}_{q(z \mid x)} \!\left[ \log \frac{p(x, z)}{q(z \mid x)} \right]
   \end{aligned}
   $$
   Substituting $p(x, z) = p(x \mid z)\, p(z)$ and splitting the log-quotient yields the **ELBO**:
   $$
   \begin{aligned}
   \text{ELBO} &= \mathbb{E}_{q(z \mid x)} \!\left[ \log \frac{p(x \mid z)\, p(z)}{q(z \mid x)} \right] \\
               &= \mathbb{E}_{q(z \mid x)} \!\left[ \log p(x \mid z) \right] - \mathbb{E}_{q(z \mid x)} \!\left[ \log \frac{q(z \mid x)}{p(z)} \right] \\
               &= \mathbb{E}_{q(z \mid x)} \!\left[ \log p(x \mid z) \right] - D_{\text{KL}}\!\left( q(z \mid x) \,\|\, p(z) \right)
   \end{aligned}
   $$
3. **Optimize Jointly:** Train encoder and decoder by maximizing $\text{ELBO}(x)$, or equivalently minimizing $\mathcal{L}_{\text{VAE}}(x) = -\text{ELBO}(x)$.

> [!theorem] Evidence Lower Bound (ELBO) Objective
> For any observation $x$ and approximate posterior $q(z \mid x)$, the log marginal likelihood is lower-bounded by the ELBO:
> $$
> \log p(x) \ge \text{ELBO}(x) = \mathbb{E}_{q(z \mid x)} \!\left[ \log p(x \mid z) \right] - D_{\text{KL}}\!\left( q(z \mid x) \,\|\, p(z) \right)
> $$
> Equivalently, the training loss to minimize is:
> $$
> \mathcal{L}_{\text{VAE}}(x) = -\mathbb{E}_{q(z \mid x)} \!\left[ \log p(x \mid z) \right] + D_{\text{KL}}\!\left( q(z \mid x) \,\|\, p(z) \right)
> $$

By Bayes' rule, the exact gap between evidence and lower bound is $\log p(x) - \text{ELBO}(x) = D_{\text{KL}}(q(z \mid x) \,\|\, p(z \mid x)) \ge 0$. Maximizing the ELBO simultaneously increases $\log p(x)$ and drives $q(z \mid x)$ closer to the true posterior $p(z \mid x)$.

### Deconstructing the Two Competing Terms

1. **Reconstruction Loss** ($-\mathbb{E}_{q(z \mid x)}[\log p(x \mid z)]$):
   Evaluates how well $p(x \mid z)$ recovers $x$ from sampled $z$. Under a factorized Bernoulli likelihood (pixels in $[0, 1]$), this reduces to **Binary Cross-Entropy (BCE)**; under an isotropic Gaussian likelihood, it reduces to **Mean Squared Error (MSE)**. Unregularized, it pushes $\sigma \to 0$ and separates $\mu$ arbitrarily.
2. **KL Divergence Regularizer** ($D_{\text{KL}}(q(z \mid x) \,\|\, p(z))$):
   Penalizes divergence of $q(z \mid x)$ from $p(z) = \mathcal{N}(0, I)$, preventing overfitting and maintaining a smooth, centered manifold. If it dominates reconstruction completely, every input collapses to $\mathcal{N}(0, I)$ and the decoder ignores $z$ (**posterior collapse**).

For diagonal Gaussian $q(z \mid x) = \mathcal{N}(\mu, \operatorname{diag}(\sigma^2))$ and $p(z) = \mathcal{N}(0, I)$ in $d$ dimensions, the KL divergence evaluates analytically in closed form:

$$
D_{\text{KL}}\!\left( q(z \mid x) \,\|\, p(z) \right) = -\frac{1}{2} \sum_{j=1}^{d} \left( 1 + \log \sigma_j^2 - \mu_j^2 - \sigma_j^2 \right)
$$

Term-by-term behavior for each coordinate $j \in \{1, \dots, d\}$:
- At the prior ($\mu_j = 0, \sigma_j^2 = 1$): $1 + \log(1) - 0 - 1 = 0$ (zero penalty).
- Mean drift ($|\mu_j| > 0$): contributes $+\frac{1}{2}\mu_j^2$, pulling $\mu_j \to 0$.
- Variance collapse ($\sigma_j^2 \to 0$): $\log \sigma_j^2 \to -\infty$ drives the penalty to $+\infty$, blocking deterministic point collapse.
- Variance explosion ($\sigma_j^2 \to \infty$): $-\sigma_j^2$ dominates $+\log \sigma_j^2$, penalizing unbounded spread.

> [!note] Closing the Loop with Reparameterization
> While the KL term differentiates directly in closed form with respect to $\mu$ and $\log \sigma^2$, differentiating the reconstruction expectation $-\mathbb{E}_{q(z \mid x)}[\log p(x \mid z)]$ with respect to encoder weights requires evaluating samples via the reparameterization trick:
> $$
> z = \mu + \sigma \odot \epsilon, \qquad \epsilon \sim \mathcal{N}(0, I)
> $$

## Latent Space Exploration

### The Latent Space as an Internal Coordinate System

High-dimensional inputs (images, text, audio) reside on low-dimensional manifolds mapped by the bottleneck into structured coordinates. Because latent dimensions ($d = 16, 32, 128$) exceed direct visual plotting, representations are projected to 2D/3D using **PCA** (linear maximum-variance axes) or **t-SNE** (non-linear local neighborhood preservation) to inspect class clustering.

### Traversing the Latent Space: Interpolation

1. **Linear Interpolation (Lerp):** Traces a Euclidean segment between two latent vectors $z_A$ and $z_B$:
   $$
   z(t) = (1 - t)\, z_A + t\, z_B, \qquad t \in [0, 1]
   $$
   Effective in low-dimensional or well-convexified latent spaces.
2. **Spherical Linear Interpolation (Slerp):** Follows a great-circle spherical arc between $z_A$ and $z_B$. In high dimensions ($d \gg 1$), probability mass of $\mathcal{N}(0, I)$ concentrates in a thin hyperspherical shell around radius $\sqrt{d}$ rather than near the origin; linear chords cut through the low-density interior near $0$, whereas slerp stays on the high-density shell for consistent transitions.

Valid traversal requires **manifold smoothness**: small steps in $z$ must yield gradual, perceptually coherent transitions in $\hat{x}$.

### Entanglement vs. Disentangled Representations

> [!abstract] Definition: Entangled vs. Disentangled Representations
> - In an **entangled representation** (typical of standard autoencoders), changing a single latent dimension simultaneously alters multiple unrelated output attributes.
> - In a **disentangled representation**, each independent underlying generative factor (such as age, lighting, or pose) is isolated into its own dedicated, statistically independent latent variable.

Because $p(z) = \mathcal{N}(0, I)$ has an **isotropic** (diagonal) covariance matrix $I$, pushing $q(z \mid x)$ toward $\mathcal{N}(0, I)$ encourages statistically independent latent coordinates. **$\beta$-VAEs** amplify this pressure by weighting the KL term with $\beta > 1$ ($-\mathbb{E}_{q(z \mid x)}[\log p(x \mid z)] + \beta\, D_{\text{KL}}(q(z \mid x) \,\|\, p(z))$), isolating single generative factors at the trade-off of slightly softer reconstructions.

> [!figure] Figure Placeholder: Figure 8.8 - Comparison of an entangled latent space (left, where varying one coordinate changes multiple attributes simultaneously) and a disentangled latent space (right, where each coordinate controls a single independent factor).

Disentanglement provides three advantages:
1. **Controllability:** Individual attributes (age, lighting, pose) can be edited independently.
2. **Downstream performance:** Orthogonal factors simplify downstream classification, clustering, and transfer learning.
3. **Interpretability:** Individual coordinates correspond directly to inspectable domain factors.

> [!summary] Section 8.3 Takeaways
> - **ELBO Derivation:** Direct optimization of $p(x)$ and $p(z \mid x)$ is intractable; Jensen's inequality produces the ELBO surrogate objective.
> - **Competing Terms:** Reconstruction loss (BCE/MSE) competes with closed-form KL regularization toward $\mathcal{N}(0, I)$ to prevent overfitting and voids.
> - **Traversal & Disentanglement:** Smooth manifolds support lerp and high-dimensional slerp, while isotropic priors and $\beta$-VAEs promote controllable, interpretable disentangled coordinates.

With the probabilistic formulation and manifold properties established, Section 8.4 covers model selection criteria and applications across vision, chemistry, and anomaly detection.

---

# 8.4 Applications of Autoencoders and VAEs

## Choosing Between Standard Autoencoders and VAEs

Selection depends on **data density** and **tolerance for latent-space voids**:
- **Standard Autoencoders:** Sufficient for dimensionality reduction, denoising, or **sparse datasets** where inputs are only encoded and reconstructed without sampling intermediate points.
- **Variational Autoencoders (VAEs):** Required for **dense, complex data** and tasks intolerant of latent voids—such as image synthesis, medical imaging, or financial fraud detection (where unmodeled voids create blind spots for novel fraudulent patterns).

## Image Generation

1. **Latent Arithmetic:** Semantic attribute vectors—e.g., $\Delta z_{\text{smile}} = \bar{z}_{\text{smiling}} - \bar{z}_{\text{neutral}}$—shift target encodings $z_{\text{person}} + \Delta z_{\text{smile}}$ to edit attributes while preserving identity.
2. **Data Augmentation:** Sampling and perturbing latent codes generates synthetic examples to address scarce or imbalanced datasets across image, text, and tabular domains.
3. **Generative Art:** Prior sampling and smooth latent interpolation support creative synthesis.

> [!figure] Figure Placeholder: Figure 8.9 - Latent arithmetic in a VAE latent space illustrating smooth feature manipulation (such as adding a smile, altering lighting, and blending identities).

## Drug Discovery

Molecules are **discrete chemical graphs**, making combinatorial wet-lab search expensive and preventing direct gradient-based optimization in discrete graph space. VAEs encode molecules into a **continuous, differentiable latent landscape** enabling three steps:

1. **Explore Neighborhoods:** Sample near latent encodings of known active compounds to discover structurally similar novel candidates.
2. **Property Optimization:** Couple the latent space with a property predictor to optimize along smooth gradients for solubility or target binding affinity before decoding back to valid molecular graphs.
3. **Accelerated Screening:** Generate thousands of candidate molecules ***in silico*** (via computer simulation) to prioritize compounds prior to physical wet-lab synthesis.

> [!figure] Figure Placeholder: Figure 8.10 - Three-stage molecular latent space map for drug discovery: neighborhood exploration around active molecules, property optimization, and accelerated in-silico screening.

## Anomaly Detection

Supervised classifiers struggle when anomalous events (zero-day fraud, rare defects, rare pathologies) are scarce or unlabeled. Autoencoders and VAEs enable label-free **reconstruction-based anomaly detection**.

> [!note] Core Mechanism of Reconstruction-Based Anomaly Detection
> The model is trained **exclusively on normal data** (learning both the clean normal manifold and how to filter out noise). At inference time, normal inputs lie on the learned manifold and are reconstructed faithfully with low error. Anomalous inputs, however, represent patterns the model has never learned; when passed through the bottleneck and decoder, they produce an **abnormally high reconstruction loss**, immediately flagging them as anomalies.

Because the bottleneck and prior allocate capacity strictly to normal patterns, an unfamiliar anomaly projects onto the closest normal template, creating a sharp spike in reconstruction error $\|x - \hat{x}\|$.

> [!figure] Figure Placeholder: Figure 8.11 - Reconstruction loss chart contrasting low reconstruction error for normal data against high reconstruction error spikes flagging anomalous inputs.

Applications include:
1. **Fraud Detection:** Modeling legitimate transaction profiles to flag high-error anomalous transactions.
2. **Manufacturing Quality Control:** Training on defect-free product imagery to detect scratches, cracks, or missing components above calibrated error thresholds.
3. **Medical Diagnosis:** Training on normal scans to flag rare pathologies and localize spatial anomaly maps via per-region reconstruction error.

## Foundational Impact and Ecosystem Role

VAEs unified classical **variational Bayesian inference** with scalable **deep backpropagation**, establishing the Stage 1 latent-space compression backbone used by modern latent diffusion systems (such as Stable Diffusion) across Generative and Agentic AI.

| Application Domain | Core Latent-Space Mechanism | Representative Use Cases |
| :--- | :--- | :--- |
| **Image Generation** | Smooth, structured manifold where nearby $z$ produce similar images | Latent arithmetic (smiles, lighting, blending), data augmentation, generative art |
| **Drug Discovery** | Continuous encoding of discrete molecules into a navigable chemical landscape | Neighborhood exploration, solubility/binding-affinity optimization, *in silico* screening |
| **Anomaly Detection** | Trained exclusively on normal data; anomalies trigger high reconstruction loss | Financial fraud detection, manufacturing defect inspection, rare medical pathology detection |

Section 8.5 implements the complete PyTorch VAE training and latent-interpolation pipeline on MNIST.

---

# 8.5 Experiential Learning: Implementing a VAE on MNIST in PyTorch

## Lab Objective and Dataset Setup

The Week 8 implementation builds a PyTorch VAE from scratch, trains it on handwritten digits via ELBO loss, and verifies manifold continuity via latent interpolation.

- **Dataset:** **MNIST** ($28 \times 28$ grayscale digits) via `torchvision` (generalizable to **CIFAR-10** or custom directories by updating dataset path and `input_dim`).
- **Preprocessing & Loading:** `ToTensor` rescales $8$-bit pixel intensities from $[0, 255]$ to $[0, 1]$ for Binary Cross-Entropy; `DataLoader` uses `batch_size = 128` and `shuffle = True`.

## Model Architecture: Encoder, Reparameterization, and Decoder

The baseline architecture uses fully connected **linear layers** with **ReLU** activations parameterized by `input_dim` ($784$ for flattened MNIST), `hidden_dim`, and `latent_dim`:

1. **Encoder Block (`encode`):** Maps flattened input through a linear + ReLU hidden layer into two parallel linear heads predicting mean $\mu$ and **log-variance** $\log \sigma^2$ (`logvar`). Predicting $\log \sigma^2 \in (-\infty, +\infty)$ allows unconstrained linear outputs while guaranteeing strictly positive $\sigma^2 = e^{\log \sigma^2} > 0$ and numerical stability.
2. **Reparameterization Layer (`reparameterize`):**
   - `std = torch.exp(0.5 * logvar)` ($\sigma = \exp(\tfrac{1}{2}\log \sigma^2)$).
   - `eps = torch.randn_like(std)` ($\epsilon \sim \mathcal{N}(0, I)$ matching shape, dtype, and device).
   - Returns `mu + eps * std` ($z = \mu + \sigma \odot \epsilon$).
3. **Decoder Block (`decode`):** Expands $z$ from `latent_dim` through a linear + ReLU hidden layer back to `input_dim` (typically with sigmoid output for $[0, 1]$ BCE targets) to produce $\hat{x}$.
4. **Forward Pass (`forward`):** Chains `encode` $\to$ `reparameterize` $\to$ `decode`, returning $(\hat{x}, \mu, \log \sigma^2)$.

## Loss Function and Training Loop

- **Custom VAE Loss (`vae_loss`):** Sums reconstruction and KL terms using the **Adam** optimizer:
  1. **Binary Cross-Entropy (BCE):** `F.binary_cross_entropy(recon_x, x, reduction='sum')`. Using `reduction='sum'` (summing across all $784$ pixels and batch items) matches the ELBO's factorized pixel likelihood $\sum_{i=1}^{784} \log p(x_i \mid z)$ and balances the summed KL term; `reduction='mean'` would shrink reconstruction loss by $784\times$, allowing KL to trigger posterior collapse.
  2. **KL Divergence (KLD):** Computed analytically in closed form via `-0.5 * torch.sum(1 + logvar - mu.pow(2) - logvar.exp())`.
- **Training Loop:** Runs for **$5$ epochs** (configurable), accumulating `vae_loss` across mini-batches, updating weights via Adam, and reporting average per-image loss per epoch.
- **Observed Convergence & Stopping Criterion:** Across $5$ epochs on MNIST, average per-image loss decreased from **$165$** to **$110$** (magnitudes in the hundreds reflect summed $784$-pixel BCE plus summed KLD). Training continues while loss drops meaningfully and stops upon reaching a **plateau**.

## Latent Space Interpolation and Reconstruction Evaluation

Manifold continuity is tested via **linear interpolation**:
1. Sample two random latent vectors $z_A$ and $z_B$.
2. Generate **$10$ evenly spaced interpolation steps** via `torch.linspace` ($t \in [0, 1]$) to compute $z(t) = (1 - t)\, z_A + t\, z_B$.
3. Decode all $10$ latent vectors in inference mode into a $10$-frame visual sequence (the same decoding pattern used for 2D latent grids).

Across the $10$ decoded frames, reconstructions transition smoothly from an indistinct initial shape into a clear handwritten digit **$2$**, confirming a continuous, hole-free manifold.

> [!note] Diagnosing Blurry Reconstructions
> After only $5$ epochs, decoded digits may still appear soft or indistinct; training for additional epochs reduces reconstruction loss further and yields sharper reconstructions.

## Extending the Implementation to Real-World Domains

- **Financial Fraud Detection:** Replace pixel inputs with normalized tabular transaction features (adjusting `input_dim`), train exclusively on normal transactions, and flag elevated per-transaction reconstruction error.
- **Medical Imaging:** Train on normal scans to flag rare pathologies via elevated reconstruction loss or generate synthetic scans from latent sampling for data augmentation.

While VAEs guarantee stable ELBO training and smooth latent traversal, pixel-wise reconstruction losses (BCE/MSE) and simple Gaussian likelihoods average across uncertain fine textures, yielding slightly softer samples than natural photographs. **Week 9** addresses this limitation by replacing explicit pixel reconstruction losses with adversarial two-player training in **Generative Adversarial Networks (GANs)**.

---

# Skeleton Index

## 8.1 Introduction to Generative Modelling and Autoencoders

### Introduction to Generative Modelling

**Discriminative vs. Generative Models**
- Define a discriminative model in terms of its probabilistic objective and list representative examples.
- State the core limitation of discriminative models and describe their geometric interpretation.
- Define a generative model in terms of its probabilistic objective and contrast its geometric interpretation with that of a discriminative model.
- Compare the expressive capabilities of generative models and discriminative models.
- Explain the role of autoencoders and VAEs in the transition from discriminative deep learning to modern Generative AI and Agentic AI.

**Latent Spaces and Representation Compression**
- Define a latent space and motivate why high-dimensional synthesis requires representation compression.
- List and explain the three defining properties of a well-learned latent space.
- Contrast how the term *latent space* is interpreted across standard autoencoders, VAEs, and latent diffusion models.

**The Two-Stage Generative Pipeline**
- Outline the two-stage generative pipeline from raw input to synthesized output, specifying the role of each stage and examples of Stage 2 generative models.
- Explain the computational advantage of operating in latent space rather than raw input space.
- Explain the architectural relationship between autoencoders and modern diffusion models (such as Stable Diffusion).

### Autoencoder Architecture

**The Self-Supervised Encoder–Bottleneck–Decoder Pipeline**
- Define an autoencoder and explain why its training loop is self-supervised.
- Contrast the role of an encoder–decoder architecture in an autoencoder against its role in segmentation and sequence-translation networks.

**The Encoder**
- State the mathematical mapping performed by the encoder, its typical layer types and activations, and the two core properties it provides.

**The Bottleneck**
- Define the bottleneck layer and explain what failure occurs if a network trained to reconstruct its input lacks a bottleneck or regularizer.
- Explain why the bottleneck is considered the most information-dense layer in the architecture, and contrast its role with a residual-network bottleneck block.

**The Decoder**
- State the mathematical mapping performed by the decoder and explain its three characteristic properties.

**Reconstruction Loss**
- Define reconstruction loss and write the standard continuous-input loss formula across $n$ components, interpreting every symbol.
- Explain the three consequences of training solely with reconstruction loss.
- List four core unsupervised applications of standard autoencoders.

## 8.2 Autoencoder Variants and Variational Autoencoders (VAEs)

### Types of Autoencoders

**Sparse Autoencoders**
- Distinguish between undercomplete and overcomplete hidden layers, define inductive bias in this context, and explain how a sparse autoencoder achieves compression even when overcomplete.
- Write the general objective function of a sparse autoencoder and state the two common forms of its sparsity penalty.
- Describe the effect of sparsity constraints on learned features and identify when sparse autoencoders are especially appropriate.

**Denoising Autoencoders (DAEs)**
- Describe the end-to-end training pipeline of a denoising autoencoder, including the corruption distribution and three common corruption types.
- Define the data manifold view of high-dimensional inputs and explain how recovering clean targets from corrupted inputs forces the network to learn the manifold and improves generalization.

**Contractive Autoencoders (CAEs)**
- Write the contractive autoencoder objective function, define the encoder Jacobian matrix and its squared Frobenius norm, and explain what each term measures.
- Define manifold invariance and explain how the Jacobian penalty affects perturbations orthogonal to versus along the data manifold.

**Comparison of Autoencoder Variants**
- Compare undercomplete, sparse, denoising, and contractive autoencoders across regularization mechanism, bottleneck requirement, inductive bias, and primary use cases.

### Variational Autoencoders (VAEs)

**Why Standard Autoencoders Fail as Generative Models**
- Explain the structural flaw in a standard autoencoder's latent space, distinguish reconstruction error from generative quality, and detail the three consequences that prevent reliable data generation.

**Probabilistic Architecture: Recognition and Generative Models**
- Contrast deterministic point mapping with probabilistic encoding in a VAE.
- Define the latent prior, the recognition model (encoder), and the generative model (decoder) in a VAE.
- Explain how mapping inputs to distributions eliminates voids in the latent space.

**Overview of the Evidence Lower Bound (ELBO)**
- Analyze what happens if a probabilistic autoencoder is trained using reconstruction loss alone.
- Describe the two competing forces in the ELBO and state the emergent property produced by balancing them.

**The Reparameterization Trick**
- Identify the backpropagation problem caused by stochastic sampling inside a VAE.
- State the reparameterization equation (Kingma & Welling, 2013), verify its distributional equivalence to direct sampling, and explain how it restores end-to-end differentiability.

## 8.3 VAE Loss Function and Latent Space Exploration

### Deriving and Deconstructing the VAE Loss Function

**From Deterministic Points to Probabilistic Distributions**
- Contrast deterministic latent mapping with probabilistic latent mapping in terms of latent-space geometry and generative validity.

**Why Direct Marginal Likelihood Optimization Is Intractable**
- Write the integral expression for the marginal data likelihood $p(x)$ and explain why direct optimization is intractable.
- Write Bayes' theorem for the true posterior $p(z \mid x)$, explain why it is equally intractable, and motivate introducing a variational recognition model $q(z \mid x)$.

**The Evidence Lower Bound (ELBO) as a Surrogate Objective**
- Derive the Evidence Lower Bound (ELBO) as a tractable lower bound on $\log p(x)$.
- State the three-step route from the intractable likelihood to joint encoder–decoder training, write the corresponding VAE loss function to minimize, and identify the exact quantity measuring the gap between $\log p(x)$ and the ELBO.

**Deconstructing the Two Competing Terms**
- Interpret the reconstruction loss term in the VAE objective, state its standard implementations for images versus continuous data, and analyze its behavior if left unregularized.
- Interpret the KL divergence regularizer in the VAE objective, analyze its effect on overfitting and latent-space structure, and identify the failure mode when it dominates reconstruction.
- Write the closed-form KL divergence between a diagonal Gaussian approximate posterior and a standard normal prior, and analyze how each term behaves across shifts in mean and changes in variance.
- Explain how the reparameterization trick integrates with ELBO optimization during backpropagation.

### Latent Space Exploration

**The Latent Space as an Internal Coordinate System**
- Explain the manifold view of high-dimensional data and identify two techniques used to visualize high-dimensional latent spaces.

**Traversing the Latent Space: Interpolation**
- Write the equation for linear interpolation (lerp) between two latent vectors $z_A$ and $z_B$.
- Contrast spherical linear interpolation (slerp) with linear interpolation in high-dimensional Gaussian latent spaces and state the manifold smoothness requirement for valid traversal.

**Entanglement vs. Disentangled Representations**
- Distinguish between entangled and disentangled latent representations.
- Explain how VAEs and $\beta$-VAEs encourage disentanglement.
- List and explain three reasons why disentangled representations matter in practice.

## 8.4 Applications of Autoencoders and VAEs

### Choosing Between Standard Autoencoders and VAEs
- Analyze the criteria for choosing between a standard autoencoder and a Variational Autoencoder based on data density and tolerance for latent-space gaps.

### Image Generation
- Explain how a VAE's structured latent space enables image synthesis and describe three specific image-generation use cases (latent arithmetic, data augmentation, and generative art).

### Drug Discovery
- Explain how encoding discrete molecules into a continuous latent space transforms drug discovery and outline the three sequential workflow steps.

### Anomaly Detection
- Explain the training setup and inference mechanism by which autoencoders and VAEs detect anomalies without anomalous training labels.
- Describe three real-world anomaly detection applications (fraud detection, manufacturing quality control, and medical diagnosis).

### Foundational Impact and Ecosystem Role
- Summarize the overarching impact of VAEs in bridging probabilistic inference with deep learning and supporting modern generative ecosystems.

## 8.5 Experiential Learning: Implementing a VAE on MNIST in PyTorch

### Lab Objective and Dataset Setup
- Outline the PyTorch data preparation pipeline for training a VAE on MNIST (including dataset source, tensor transformation and scaling, and `DataLoader` configuration).

### Model Architecture: Encoder, Reparameterization, and Decoder
- Describe the layer structure, activation function, and dual encoder outputs of the PyTorch VAE class, and justify parameterizing variance in log space.
- Trace the `encode`, `reparameterize`, `decode`, and `forward` methods—including how standard deviation and external noise are constructed in PyTorch—and specify what values `forward` returns.

### Loss Function and Training Loop
- Specify the two terms combined in the custom PyTorch VAE loss function, justify the choice of reduction mode for the reconstruction term, state how the KL term is computed, and identify the optimizer used in training.
- Outline the per-epoch training loop and state the practical stopping criterion based on epoch-loss behavior.

### Latent Space Interpolation and Reconstruction Evaluation
- Describe the procedure used to evaluate the trained MNIST VAE via latent-space linear interpolation in PyTorch.
- Explain how to diagnose and address soft or indistinct reconstructions observed early in training.

### Extending the Implementation to Real-World Domains
- Explain how to adapt the MNIST VAE pipeline to tabular financial fraud detection and medical image analysis.
- Analyze the visual trade-off caused by pixel-wise reconstruction losses and Gaussian assumptions in VAEs, and explain how it motivates alternative generative frameworks.
