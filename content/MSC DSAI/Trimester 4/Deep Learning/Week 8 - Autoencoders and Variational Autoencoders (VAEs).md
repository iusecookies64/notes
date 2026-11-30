# 8.1 Introduction to Generative Modelling and Autoencoders

Over the course of traditional machine learning and supervised deep learning, most models you encounter share a single goal: take an input and predict a label. In this module, we cross a foundational bridge—moving from models that merely classify existing data toward **generative models** that understand the structure of the data well enough to synthesize brand-new, realistic instances. Along the way, we introduce **autoencoders**, the self-supervised neural architectures that compress high-dimensional reality into compact latent spaces and serve as a backbone for modern generative AI systems.

## Introduction to Generative Modelling

### Discriminative vs. Generative Models

Before diving into neural architectures, let us step back and ask a fundamental question about how a learning problem is framed: *What is a model actually trying to learn from data?* Depending on the answer, machine learning and deep learning models divide cleanly into two paradigms—**discriminative** and **generative**.

> [!abstract] Definition: Discriminative Model
> A **discriminative model** learns the conditional probability distribution $P(Y \mid X)$—that is, given an observed input $X$, it estimates the probability of each possible class label $Y$.

Think of discriminative models as algorithms that **draw lines**. Classic examples include Support Vector Machines (SVMs), Logistic Regression, and most standard deep learning classifiers. Geometrically, a discriminative model searches for a rigid decision boundary separating one class from another. Given any existing input $x$, the model can determine which side of the boundary it falls on and assign a label. However, a core limitation follows directly from this objective: because the model only learns *where the boundary lies* and never learns *what the data itself looks like*, it cannot generate new data. It can only categorize inputs that already exist.

> [!abstract] Definition: Generative Model
> A **generative model** learns the joint probability distribution $P(X, Y)$—or, in the unsupervised setting, the full marginal data distribution $P(X)$—capturing the underlying process by which the data is generated.

Rather than drawing a single dividing line, a generative model constructs a rich **probability landscape** over the entire input space. Because it models how realistic data points are distributed, we can sample from this landscape to create entirely new, plausible instances that were never present in the training set. Notice what this implies about expressive power: a generative model is a **strict superset** of a discriminative model. Knowing $P(X, Y)$ (or class-conditional distributions alongside priors) lets you both generate new samples *and* perform classification as just one operation among many.

> [!figure] Figure Placeholder: Figure 8.1 - Contrast between a discriminative model learning a rigid decision boundary separating classes and a generative model learning a continuous probability landscape over the data distribution.

| Dimension | Discriminative Models | Generative Models |
| :--- | :--- | :--- |
| **Learning Objective** | Conditional distribution $P(Y \mid X)$ | Joint distribution $P(X, Y)$ or data distribution $P(X)$ |
| **Geometric View** | Rigid decision boundary separating classes | Rich probability landscape over the input space |
| **Core Capability** | Categorization / prediction on existing inputs only | Sampling new, realistic data *and* classification (strict superset) |
| **Typical Examples** | SVMs, Logistic Regression, standard classifiers | Autoencoders (in generative pipelines), VAEs, Transformers, Diffusion Models |

> [!note] The Bridge to Generative AI
> Autoencoders and Variational Autoencoders (VAEs)—alongside Transformers—mark the conceptual transition from discriminative deep learning toward **Generative AI** (and, by extension, the generative backbones powering modern Agentic AI systems). Instead of depending solely on labeled inputs to output a class prediction, these architectures internalize the statistical patterns of the data so they can synthesize novel content.

### Latent Spaces and Representation Compression

Working directly in raw input space—such as thousands of pixel values in a high-resolution image, long audio waveforms, or $50$- to $100$-dimensional feature vectors—is computationally expensive and saturated with redundancy. Adjacent pixels in a photograph, for instance, are heavily correlated rather than carrying completely independent information. How do generative systems make high-dimensional synthesis tractable? They compress the data into a **latent space**.

> [!abstract] Definition: Latent Space
> A **latent space** is a lower-dimensional internal representation that eliminates redundancy while preserving essential structure, capturing the most semantically significant aspects of high-dimensional data.

In other words, the latent space acts as a compact, information-rich coordinate system. Three defining properties make a well-learned latent space so powerful:

1. **Compact:** Thousands of raw pixels or dozens of high-dimensional features are compressed into a small number of meaningful dimensions, drastically lowering infrastructure bandwidth and computational cost.
2. **Structured:** Similar inputs cluster near one another, while distinct concepts organize coherently so that smooth interpolation between concepts becomes possible.
3. **Generative:** Sampling a point directly in the latent space and passing it through a decoder yields a brand-new, realistic output in the original data domain.

### The Two-Stage Generative Pipeline

Because operating directly on raw high-dimensional signals is heavy on memory and compute, modern generative systems rarely generate raw pixels or waveforms from scratch. Instead, they rely on a **two-stage generative pipeline** that reads cleanly from left to right:

1. **Stage 1 — Compression:** Raw, high-dimensional inputs (images, video, speech) enter an **autoencoder**, which learns to map them into a compact, structured latent space. This compression preserves the semantic nature of the input while dramatically reducing downstream computational load.
2. **Stage 2 — Generation:** A dedicated generative process—such as a **Diffusion Model** or an **Autoregressive Model**—operates directly on these compact latent codes rather than raw inputs. Once new latent codes are generated, the decoder decompresses them back into the original data space, enabling fast, high-quality synthesis of images, video, and speech.

> [!note] Connection to Diffusion Models (Week 8 Review Q&A)
> A natural question arises when comparing autoencoders to modern **Diffusion Models** (such as Stable Diffusion): since both involve adding and removing noise, are they fundamentally different paradigms? In practice, **autoencoders form the architectural backbone of latent diffusion models**. Diffusion models build additional iterative noising and denoising machinery on top of the latent space, but Stage 1 compression and final decompression are performed by an autoencoder.

## Autoencoder Architecture

Now that we understand *why* compact latent representations matter, let us open the autoencoder itself and examine its internal machinery.

### The Self-Supervised Encoder–Bottleneck–Decoder Pipeline

> [!abstract] Definition: Autoencoder
> An **autoencoder** is a neural network trained to reconstruct its own input $x$. It compresses the input through an **encoder** into a compact latent code $z$ and then recovers a reconstruction $\hat{x}$ through a **decoder**, learning entirely from the discrepancy between $x$ and $\hat{x}$.

Notice something remarkable here: the autoencoder never receives a single external class label. Instead, the input $x$ serves as its own supervision target. The discrepancy between the original input $x$ and the reconstructed output $\hat{x}$ flows backward through a **self-supervised feedback loop**, teaching the network which underlying patterns are indispensable and which details are disposable noise.

> [!figure] Figure Placeholder: Figure 8.2 - Standard autoencoder pipeline showing input $x$ entering the encoder, passing through the narrow latent bottleneck $z$, expanding through the decoder to $\hat{x}$, and feeding back via reconstruction loss.

### The Encoder

The **encoder** is the network's compression engine. It defines a learned, non-linear compression mapping from the high-dimensional input $x$ to a lower-dimensional latent vector $z$:

$$
z = f(x)
$$

Architecturally, the encoder consists of stacked dense (fully connected) or convolutional layers whose widths narrow step by step toward the latent code, paired with non-linear activation functions such as ReLU or sigmoid. Two key capabilities emerge from this design:

- **Dimensionality reduction:** Progressively narrowing layers strip away redundant correlations while retaining the salient structure of the input.
- **Feature extraction:** Non-linear activations allow the encoder to capture complex, abstract patterns rather than merely linear projections.

### The Bottleneck

Sitting directly between the encoder and decoder is the **bottleneck**—the narrowest layer in the entire architecture, where $\dim(z) < \dim(x)$. Why do we deliberately squeeze the information flow through such a tight channel?

> [!warning] The Identity-Mapping Trap
> Without a bottleneck constraint (or an equivalent regularizer), a neural network trained to reconstruct its own input can simply **memorize the identity mapping**—copying $x$ directly to $\hat{x}$ without learning any meaningful structure or features. The goal of an autoencoder is never to copy its input verbatim, but to understand the underlying patterns that generate it.

By forcing all information through a narrow layer, the bottleneck acts as an information filter. Only the most essential generative factors survive compression, making the bottleneck the most information-dense layer in the network—the place where the model's learned understanding of the data resides.

> [!figure] Figure Placeholder: Figure 8.3 - Layer-width profile of an autoencoder highlighting the bottleneck as the narrowest, most information-dense layer between encoder and decoder.

### The Decoder

Once the latent code $z$ is produced, the **decoder** acts as the reconstruction artist, performing learned decompression back into the original input space:

$$
\hat{x} = g(z)
$$

Expanding from narrow to wide, the decoder exhibits three characteristic properties:

1. **Symmetric design:** Decoder layers typically mirror the encoder's layers in reverse order.
2. **Noise filtering:** Because the bottleneck discards irrelevant fluctuations, the decoder reconstructs the core signal while filtering out incidental noise present in the original input.
3. **Output fidelity:** The closer the reconstruction $\hat{x}$ matches the true input $x$, the more faithfully the latent code $z$ has captured the underlying data structure.

### Reconstruction Loss

How does the autoencoder know whether its latent code is any good? Training is guided entirely by minimizing a **reconstruction loss**, which quantifies the discrepancy between the original input $x$ and its reconstruction $\hat{x}$. For continuous-valued inputs, the most common choice is **Mean Squared Error (MSE)**, averaged across all $n$ components of the input:

$$
\mathcal{L}_{\text{MSE}}(x, \hat{x}) = \frac{1}{n} \sum_{i=1}^{n} (x_i - \hat{x}_i)^2
$$

This single loss function acts as the network's sole teacher, driving three simultaneous consequences:

- **Penalizes discrepancy:** Every componentwise deviation between $x$ and $\hat{x}$ raises the loss signal and generates corrective gradients.
- **Drives compression:** Coupled with the bottleneck, minimizing reconstruction error compels the encoder to preserve only the most vital information.
- **Enables self-supervised learning:** No manual labels are required because the input $x$ itself defines the learning target.

Even in its basic form, this unified encoder–bottleneck–decoder framework powers four classic unsupervised tasks: **feature extraction**, **image denoising**, **dimensionality reduction**, and **unsupervised anomaly detection**.

> [!summary] Section 8.1 Takeaways
> - **Discriminative vs. Generative:** Discriminative models learn $P(Y \mid X)$ to classify inputs; generative models learn $P(X)$ or $P(X, Y)$, forming a strict superset capable of both generation and classification.
> - **Two-Stage Pipeline:** Modern generative systems compress high-dimensional inputs into a compact, structured latent space (Stage 1: autoencoder) and perform synthesis directly on latent codes (Stage 2: diffusion or autoregressive model).
> - **Autoencoder Triad:** The encoder ($z = f(x)$) compresses, the bottleneck filters out redundancy and prevents identity memorization, and the decoder ($\hat{x} = g(z)$) reconstructs, all supervised solely by reconstruction loss.

---

# 8.2 Autoencoder Variants and Variational Autoencoders (VAEs)

A narrow physical bottleneck is not the only way to prevent an autoencoder from lazily copying its input—nor is a deterministic bottleneck sufficient when we want to *generate* brand-new data. In this section, we first explore three regularized autoencoder variants that enforce meaningful representations through sparsity, noise corruption, and local flatness. We then confront the structural flaw that keeps standard autoencoders from being true generative models and see how **Variational Autoencoders (VAEs)** solve it by shifting from deterministic points to probability distributions.

## Types of Autoencoders

Every autoencoder variant builds on the same left-to-right skeleton: an encoder maps high-dimensional input $x$ to a hidden representation $h = f(x)$, a decoder reconstructs $x' = g(h)$, and reconstruction error drives learning. In a standard (undercomplete) autoencoder, we enforce $\dim(h) < \dim(x)$ so the network cannot copy $x$. What if we want a wider hidden layer, stronger robustness to corrupted inputs, or invariance to small perturbations? Each variant introduces a distinct **inductive bias**.

### Sparse Autoencoders

Suppose your hidden layer is **overcomplete**—meaning it has at least as many units as the input ($\dim(h) \ge \dim(x)$)—or your real-world data is inherently sparse with many inactive or uninformative regions. Without extra constraints, an overcomplete hidden layer would effortlessly learn the identity function. **Sparse autoencoders** solve this by forcing almost all hidden units to remain inactive (close to zero) for any given input, so that only a small, selective subset of neurons fires at once.

> [!abstract] Definition: Sparse Autoencoder Objective
> A **sparse autoencoder** augments the standard reconstruction loss with a sparsity penalty $\Omega(h)$ applied to the latent activations $h = f(x)$:
> $$
> \mathcal{L}_{\text{sparse}}(x) = \mathcal{L}_{\text{recon}}\!\left(x, g(f(x))\right) + \Omega(h)
> $$
> where $\Omega(h)$ is typically either an $L_1$ norm penalty on $h$ or a KL divergence penalizing deviations from a low target average activation rate.

Because only a handful of units can activate for any given example, the network cannot rely on memorizing raw coordinates. Instead, each active unit is pressured to specialize in a selective, high-level, disentangled feature—making sparse autoencoders especially effective for feature extraction and datasets where many components are sparse or unimportant.

> [!figure] Figure Placeholder: Figure 8.4 - Overcomplete sparse autoencoder hidden layer illustrating only a small fraction of units firing for a given input under a sparsity penalty.

### Denoising Autoencoders (DAEs)

Rather than restricting the hidden layer directly, **denoising autoencoders** change the *task itself*: they force the network to recover clean reality from deliberately damaged inputs.

> [!abstract] Definition: Denoising Autoencoder (DAE)
> A **denoising autoencoder** first corrupts a clean input $x$ into a noisy version $\tilde{x}$ via a conditional corruption distribution $C(\tilde{x} \mid x)$—such as additive Gaussian noise, random masking, or salt-and-pepper noise—and trains the encoder–decoder to reconstruct the original **clean** input $x$ from $\tilde{x}$:
> $$
> x \xrightarrow{\;C(\tilde{x} \mid x)\;} \tilde{x} \xrightarrow{\;\text{Encoder}\;} h = f(\tilde{x}) \xrightarrow{\;\text{Decoder}\;} \hat{x} = g(h) \approx x
> $$

Think about what the model must learn to undo corruption. If you randomly mask out pixels or sprinkle Gaussian noise onto a photograph, simply copying the corrupted input $\tilde{x}$ produces a terrible reconstruction error against the clean target $x$. To succeed, the autoencoder must learn the geometry of the **true underlying data manifold** so it can project noisy off-manifold points back onto valid data. In effect, corruption-based training behaves like aggressive data augmentation or input-layer dropout, significantly improving generalization and directly powering image restoration (turning low-quality, noisy images into clean reconstructions).

### Contractive Autoencoders (CAEs)

Both sparse and denoising autoencoders encourage robustness indirectly. **Contractive autoencoders** regularize the encoder *directly* by penalizing how rapidly the latent representation $h = f(x)$ changes when the input $x$ is slightly perturbed.

> [!abstract] Definition: Contractive Autoencoder (CAE) Objective
> A **contractive autoencoder** adds a Jacobian penalty—the squared Frobenius norm of the encoder's Jacobian matrix $J_f(x)$—to the reconstruction loss:
> $$
> \mathcal{L}_{\text{CAE}}(x) = \mathcal{L}_{\text{recon}}\!\left(x, g(f(x))\right) + \lambda \left\| J_f(x) \right\|_F^2
> $$
> where $J_f(x)$ captures all first-order partial derivatives of the latent code $h$ with respect to the input $x$, and $\lambda > 0$ controls the penalty strength.

Why is this Jacobian penalty so insightful? It creates a property known as **manifold invariance**:

- **Locally flat off the manifold:** Perturbations moving *away* from the data manifold (random noise, irrelevant junk) are strongly contracted, producing almost no change in the latent code $h$.
- **Sensitive along the manifold:** Because the reconstruction loss still demands accurate recovery of distinct valid inputs, the encoder cannot collapse everything to a constant. Variations *along* the true data manifold still produce meaningful changes in $h$.

As a result, the model distinguishes genuine data variation from noise-induced fluctuation, yielding noise-resistant, manifold-invariant encodings.

> [!figure] Figure Placeholder: Figure 8.5 - Contractive autoencoder geometry showing large off-manifold perturbations mapping to nearly identical latent codes while movement along the data manifold preserves distinct encodings.

### Comparison of Autoencoder Variants

| Autoencoder Variant | Regularization Mechanism | Bottleneck Requirement | Key Inductive Bias / Effect | Primary Use Cases |
| :--- | :--- | :--- | :--- | :--- |
| **Standard (Undercomplete)** | Architectural width constraint $\dim(h) < \dim(x)$ | Narrow bottleneck required | Compresses data by discarding redundancy | Dimensionality reduction, basic feature extraction |
| **Sparse AE** | Sparsity penalty $\Omega(h)$ ($L_1$ or KL divergence to low activation) | Works even with overcomplete hidden layers | Only a few units fire per input; selective, high-level features | Sparse data, disentangled feature extraction |
| **Denoising AE (DAE)** | Input corruption $\tilde{x} \sim C(\tilde{x} \mid x)$ (Gaussian, masking, salt-and-pepper) | Flexible | Learns data manifold by projecting noisy inputs back to clean $x$; acts like input dropout | Image denoising/restoration, robust representation learning |
| **Contractive AE (CAE)** | Squared Frobenius norm of encoder Jacobian $\left\| J_f(x) \right\|_F^2$ | Flexible | Locally flat off-manifold, sensitive along manifold (**manifold invariance**) | Noise-resistant, invariant feature encodings |

## Variational Autoencoders (VAEs)

So far, every autoencoder we have built is a remarkable compression and denoising machine. Yet if you try to use a standard autoencoder to *invent* a brand-new handwritten digit or human face by picking a random latent vector $z$ and feeding it to the decoder, the result is almost always garbled noise. Why?

### Why Standard Autoencoders Fail as Generative Models

A standard autoencoder is **deterministic**: it maps each input $x$ to a single fixed point $z$ in latent space. During training, the network only cares about accurately reconstructing the specific training examples it has seen; it places **zero constraint** on how points are arranged relative to one another or what lives in the empty space between them.

Three failure modes follow immediately:

1. **Isolated point mapping:** Training inputs encode to discrete, isolated clusters ("islands") scattered irregularly across latent space.
2. **No continuous manifold (unstructured gaps):** The voids between encoded islands are never visited during training, so the decoder has no idea how to interpret them. Sampling a random point from a gap—or walking linearly across a gap—decodes to meaningless noise or visual artifacts.
3. **Unsuitability for dense generation:** Whenever you work with dense, complex data where gaps cannot be tolerated, deterministic point mappings fail to provide a reliable generative landscape.

> [!figure] Figure Placeholder: Figure 8.6 - Contrast between a standard autoencoder's sparse latent space (isolated clusters separated by meaningless voids) and a VAE's continuous, overlapping latent space.

The goal of a **Variational Autoencoder (VAE)** is to eliminate these voids by transforming the latent space into a **smooth, continuous, structured, and sampleable manifold**.

### Probabilistic Architecture: Recognition and Generative Models

How does a VAE fill in the gaps? By making a decisive conceptual leap: instead of encoding an input $x$ into a single fixed vector $z$, the VAE encodes $x$ into a **probability distribution** over the latent space.

> [!abstract] Definition: Variational Autoencoder (VAE)
> A **Variational Autoencoder** is a probabilistic generative model composed of two neural networks operating over a latent variable $z$ with a standard Gaussian prior $p(z) = \mathcal{N}(0, I)$:
> 1. **Probabilistic Encoder (Recognition Model) $q(z \mid x)$:** Maps an input $x$ to the parameters of a Gaussian distribution—a mean vector $\mu$ and a standard deviation $\sigma$ (or variance $\sigma^2$, often parameterized as log-variance $\log \sigma^2$).
> 2. **Probabilistic Decoder (Generative Model) $p(x \mid z)$:** Takes a latent vector $z$ sampled from $q(z \mid x)$ and reconstructs (or generates) an output $\hat{x}$ in the original data space.

Because each training input now claims a smooth, overlapping *region* (a Gaussian cloud centered at $\mu$ with spread $\sigma$) rather than an isolated point, the decoder is forced to decode *every* nearby point in that neighborhood into a plausible version of $x$. As clouds from different inputs overlap smoothly around the origin, the empty voids vanish.

### Overview of the Evidence Lower Bound (ELBO)

To make this probabilistic machinery work, we cannot just minimize reconstruction error—if we did, the encoder would simply shrink $\sigma \to 0$ and push the means $\mu$ far apart, collapsing right back into a deterministic autoencoder with isolated islands! Instead, a VAE is trained by maximizing the **Evidence Lower Bound (ELBO)**, which balances two opposing forces:

1. **Reconstruction fidelity:** Forces the decoder $p(x \mid z)$ to rebuild $x$ faithfully from sampled codes $z$, ensuring the latent representations retain meaningful data features.
2. **KL divergence regularization:** Penalizes divergence between the learned latent distribution $q(z \mid x)$ and the standard Gaussian prior $p(z) = \mathcal{N}(0, I)$ (or $\mathcal{N}(0, 1)$ in 1D). This pulls all encoded distributions toward the origin with unit spread, preventing memorization and forcing compact, overlapping, centered representations.

Together, these two competing forces produce the VAE's signature **emergent property**: a **continuous, complete latent space**. Small steps in $z$ yield smooth, perceptually meaningful transitions in the decoded output—unlocking face morphing, digit interpolation, and controlled generation.

### The Reparameterization Trick

There is, however, one subtle engineering obstacle hiding right in the middle of the VAE pipeline. Between the encoder (which outputs $\mu$ and $\sigma$) and the decoder (which takes $z$), we have to *sample*:

$$
z \sim \mathcal{N}(\mu, \sigma^2)
$$

Why does that break training? Sampling from a probability distribution is a **stochastic node** inside the computational graph. During backpropagation, gradients cannot differentiate through a random draw, so error signals from the reconstruction loss hit a dead end and never reach the encoder weights.

> [!theorem] The Reparameterization Trick (Kingma & Welling, 2013)
> Rather than sampling $z$ directly from $\mathcal{N}(\mu, \sigma^2)$, externalize all stochasticity into an independent auxiliary noise variable $\epsilon$ drawn from a fixed standard normal distribution, and express $z$ as a deterministic, differentiable function of $\mu$ and $\sigma$:
> $$
> z = \mu + \sigma \odot \epsilon, \qquad \epsilon \sim \mathcal{N}(0, I)
> $$
> (written componentwise as $z = \mu + \sigma \epsilon$ with $\epsilon \sim \mathcal{N}(0, 1)$).

Let us unpack why this single algebraic substitution is so elegant. The distribution of $z = \mu + \sigma \odot \epsilon$ is mathematically identical to $\mathcal{N}(\mu, \operatorname{diag}(\sigma^2))$, yet the randomness $\epsilon$ now enters the graph as an external, parameter-free input. From the perspective of backpropagation, $z$ is just a smooth linear operation on $\mu$ and $\sigma$. Gradients therefore flow unimpeded from the decoder right back through $\mu$ and $\sigma$ into the encoder, enabling stable **end-to-end training** via standard backpropagation.

> [!figure] Figure Placeholder: Figure 8.7 - Computational graph comparison before and after the reparameterization trick: a blocked stochastic node $z \sim \mathcal{N}(\mu, \sigma^2)$ (left) versus externalized noise $\epsilon \sim \mathcal{N}(0, I)$ allowing unobstructed gradient flow through $\mu$ and $\sigma$ (right).

> [!summary] Section 8.2 Takeaways
> - **Autoencoder Variants:** Sparse AEs use activation penalties ($\Omega(h)$) for selective features; Denoising AEs use corrupted inputs $C(\tilde{x} \mid x)$ to learn robust data manifolds; Contractive AEs penalize the encoder Jacobian Frobenius norm for manifold invariance.
> - **Probabilistic Shift:** VAEs replace fixed latent points with Gaussian distributions $q(z \mid x)$, turning fragmented latent islands into a smooth, sampleable generative manifold.
> - **ELBO & Reparameterization:** Maximizing the ELBO balances reconstruction accuracy against KL regularization toward $\mathcal{N}(0, I)$, while $z = \mu + \sigma \odot \epsilon$ moves randomness outside the gradient path for end-to-end backpropagation.

---

# 8.3 VAE Loss Function and Latent Space Exploration

We have seen *what* a Variational Autoencoder does intuitively; now let us examine *why* its loss function takes the exact mathematical form it does, and then step inside the learned latent space to see how we traverse, visualize, and disentangle its coordinates.

## Deriving and Deconstructing the VAE Loss Function

### From Deterministic Points to Probabilistic Distributions

Recall the core contrast between the two paradigms: under deterministic mapping ($x \mapsto z$), inputs land on isolated clusters with undefined voids between them, so interpolating through gaps produces garbage. Under probabilistic mapping ($x \mapsto (\mu, \sigma^2)$), each input induces a smooth distribution over latent codes, producing a continuous, structured space where sampling *anywhere* generates coherent, realistic outputs. To train this probabilistic generative model rigorously, we start from maximum likelihood.

### Why Direct Marginal Likelihood Optimization Is Intractable

Ideally, we want our generative model to assign high probability to the observed training data—that is, we want to maximize the **marginal likelihood** $p(x)$ (or equivalently $\log p(x)$) by summing over all possible latent causes $z$ that could have generated $x$:

$$
p(x) = \int p(x \mid z)\, p(z)\, dz
$$

Unfortunately, direct optimization fails for a fundamental mathematical reason: computing this integral requires integrating over the *entire* high-dimensional latent space for every data point, which is **mathematically intractable** when $p(x \mid z)$ is parameterized by a complex deep neural network.

By **Bayes' theorem**, the exact posterior distribution over latent variables given an observed input is:

$$
p(z \mid x) = \frac{p(x \mid z)\, p(z)}{p(x)}
$$

Notice the catch: because the intractable marginal likelihood $p(x)$ sits right in the denominator, the true posterior $p(z \mid x)$ is equally inaccessible. This is precisely why a VAE introduces a tractable neural approximation—the recognition model $q(z \mid x)$—to stand in for the unknown true posterior $p(z \mid x)$.

### The Evidence Lower Bound (ELBO) as a Surrogate Objective

Since we cannot evaluate or maximize $\log p(x)$ directly, we maximize a tractable surrogate objective that bounds $\log p(x)$ from below: the **Evidence Lower Bound (ELBO)**. The derivation follows a clean three-step route:

1. **Confront the intractable likelihood:** $\log p(x) = \log \int p(x, z)\, dz$ cannot be computed directly.
2. **Derive the ELBO using Jensen's inequality:** Multiply and divide inside the integral by our tractable encoder distribution $q(z \mid x)$ and apply **Jensen's inequality** to the concave logarithm function:
   $$
   \begin{aligned}
   \log p(x) &= \log \int p(x, z)\, dz \\
             &= \log \int q(z \mid x)\, \frac{p(x, z)}{q(z \mid x)}\, dz \\
             &= \log \mathbb{E}_{q(z \mid x)} \!\left[ \frac{p(x, z)}{q(z \mid x)} \right] \\
             &\ge \mathbb{E}_{q(z \mid x)} \!\left[ \log \frac{p(x, z)}{q(z \mid x)} \right]
   \end{aligned}
   $$
   Factoring $p(x, z) = p(x \mid z)p(z)$ splits this lower bound cleanly into two interpretable terms:
   $$
   \begin{aligned}
   \text{ELBO} &= \mathbb{E}_{q(z \mid x)} \!\left[ \log \frac{p(x \mid z)\, p(z)}{q(z \mid x)} \right] \\
               &= \mathbb{E}_{q(z \mid x)} \!\left[ \log p(x \mid z) \right] - \mathbb{E}_{q(z \mid x)} \!\left[ \log \frac{q(z \mid x)}{p(z)} \right] \\
               &= \mathbb{E}_{q(z \mid x)} \!\left[ \log p(x \mid z) \right] - D_{\text{KL}}\!\left( q(z \mid x) \,\|\, p(z) \right)
   \end{aligned}
   $$
3. **Maximize the ELBO:** Train the encoder and decoder jointly via gradient ascent on the ELBO (or, identically in standard deep learning frameworks, minimize the negative ELBO loss $\mathcal{L}_{\text{VAE}} = -\text{ELBO}$ via gradient descent).

> [!theorem] Evidence Lower Bound (ELBO) Objective
> For any observation $x$ and approximate posterior $q(z \mid x)$, the log marginal likelihood is lower-bounded by the ELBO:
> $$
> \log p(x) \ge \text{ELBO}(x) = \mathbb{E}_{q(z \mid x)} \!\left[ \log p(x \mid z) \right] - D_{\text{KL}}\!\left( q(z \mid x) \,\|\, p(z) \right)
> $$
> Equivalently, the training loss to minimize is:
> $$
> \mathcal{L}_{\text{VAE}}(x) = -\mathbb{E}_{q(z \mid x)} \!\left[ \log p(x \mid z) \right] + D_{\text{KL}}\!\left( q(z \mid x) \,\|\, p(z) \right)
> $$

Maximizing the ELBO serves a dual purpose: it pushes the true log-likelihood $\log p(x)$ upward while tightening the gap between our variational approximation $q(z \mid x)$ and the true posterior.

### Deconstructing the Two Competing Terms

Look closely at $\mathcal{L}_{\text{VAE}}(x)$: its two components pull the network in opposite directions, and that healthy tension is what shapes a usable generative space.

1. **Reconstruction Loss** ($-\mathbb{E}_{q(z \mid x)}[\log p(x \mid z)]$):
   Measures how faithfully the decoder recreates the original input $x$ from a latent vector $z$ sampled from $q(z \mid x)$. In practice, it is implemented as **Binary Cross-Entropy (BCE)** for normalized/binary image pixels or **Mean Squared Error (MSE)** for continuous data. This term forces the network to preserve essential data features across the encoding and decoding cycle.
2. **KL Divergence Regularizer** ($D_{\text{KL}}(q(z \mid x) \,\|\, p(z))$):
   Measures the distributional distance between the learned approximate posterior $q(z \mid x)$ and the standard Gaussian prior $p(z) = \mathcal{N}(0, I)$. This term acts as a regularizer that **prevents overfitting** to individual training examples—stopping the encoder from collapsing into isolated point-masses scattered arbitrarily across space and keeping the latent space smooth, centered, and organized for generation.

> [!note] Closing the Loop with Reparameterization
> To compute gradients of $\mathcal{L}_{\text{VAE}}(x)$ with respect to the encoder parameters, we evaluate the expectation via a sample $z$ drawn using the **reparameterization trick**:
> $$
> z = \mu + \sigma \odot \epsilon, \qquad \epsilon \sim \mathcal{N}(0, I)
> $$
> Because the stochastic noise $\epsilon$ lives outside the parameter path, gradients of both the reconstruction loss and the KL divergence flow smoothly back through $\mu$ and $\sigma$ to update the encoder end-to-end.

## Latent Space Exploration

Once a VAE (or structured autoencoder) is trained, the latent space itself becomes an object of exploration—the currency of modern representation learning. Every complex data point (an image, a sentence, a sound) lives on a high-dimensional manifold, and the intentional bottleneck compresses it into an internal coordinate system storing abstract knowledge about the world.

To inspect and verify how high-dimensional latent coordinates organize concepts (such as clustering digits or visual attributes), practitioners commonly project the latent vectors into two or three dimensions using visualization methods such as **PCA** (Principal Component Analysis) and **t-SNE**.

### Traversing the Latent Space: Interpolation

Because a well-trained VAE creates a continuous, structured latent manifold, we can navigate smoothly between any two encoded concepts $z_A$ and $z_B$ and decode intermediate points along the path. Two primary interpolation strategies are used:

1. **Linear Interpolation (Lerp):**
   Traces a straight Euclidean line segment between $z_A$ and $z_B$ as a parameter $t$ varies from $0$ to $1$:
   $$
   z(t) = (1 - t)\, z_A + t\, z_B, \qquad t \in [0, 1]
   $$
   Linear interpolation is the simplest traversal method and works effectively in well-structured, convex latent spaces.
2. **Spherical Linear Interpolation (Slerp):**
   Rather than cutting across straight chords, **slerp** follows the curvature of the high-dimensional latent manifold (moving along a spherical arc), often producing more natural, consistent transitions when latent vectors concentrate near a high-dimensional shell.

Whichever path we choose, meaningful traversal depends on the **smoothness requirement**: a well-trained generative manifold must be structured, convex, and smooth so that every small step in $z$ translates into a gradual, perceptually coherent change in the decoded output $x$.

### Entanglement vs. Disentangled Representations

Smoothness alone lets us morph smoothly between two examples, but what if we want *surgical control*—changing only a person's age or lighting without accidentally altering their pose or identity? That brings us to the distinction between **entangled** and **disentangled** latent representations.

> [!abstract] Definition: Entangled vs. Disentangled Representations
> - In an **entangled representation** (typical of standard autoencoders), changing a single latent dimension simultaneously alters multiple unrelated output attributes.
> - In a **disentangled representation**, each independent underlying generative factor (such as age, lighting, or pose) is isolated into its own dedicated, statistically independent latent variable.

How do VAEs promote disentanglement? The KL divergence penalty pushes the learned posterior $q(z \mid x)$ toward an isotropic (diagonal-covariance) standard Gaussian prior $\mathcal{N}(0, I)$, whose components are statistically independent. **$\beta$-VAEs** strengthen this effect by weighting the KL divergence penalty, placing greater pressure on each latent coordinate to encode a distinct, independent generative factor.

> [!figure] Figure Placeholder: Figure 8.8 - Comparison of an entangled latent space (left, where varying one coordinate changes multiple attributes simultaneously) and a disentangled latent space (right, where each coordinate controls a single independent factor).

Disentanglement is prized across representation learning for three concrete reasons:

1. **Controllability:** A single attribute (such as age, lighting, or pose) can be edited cleanly without degrading overall output quality or corrupting unrelated features.
2. **Downstream performance:** Independent, cleanly separated latent features significantly simplify downstream classification, clustering, and transfer learning tasks.
3. **Interpretability:** Researchers and practitioners can inspect individual coordinates and understand precisely what real-world concept each dimension encodes.

> [!summary] Section 8.3 Takeaways
> - **Why ELBO Exists:** Direct optimization of $p(x) = \int p(x \mid z)p(z)\,dz$ and the true posterior $p(z \mid x)$ is intractable; Jensen's inequality yields the tractable ELBO lower bound.
> - **Competing Forces:** The VAE loss balances reconstruction accuracy (BCE or MSE) against KL divergence regularization toward $\mathcal{N}(0, I)$, preventing overfitting and maintaining a smooth latent space.
> - **Latent Traversal & Disentanglement:** Structured, convex, smooth manifolds support linear ($z(t) = (1-t)z_A + t z_B$) and spherical (slerp) interpolation, while VAEs and $\beta$-VAEs encourage disentangled coordinates for controllable, interpretable, and transferable representations.

---

# 8.4 Applications of Autoencoders and VAEs

Having built the full mathematical and architectural toolkit—from deterministic bottlenecks to probabilistic encoders, ELBO optimization, and Kingma and Welling's (2013) reparameterization trick—let us see how structured latent spaces solve real-world problems across computer vision, pharmaceutical science, and industrial monitoring.

## Choosing Between Standard Autoencoders and VAEs

Before exploring specific domains, how do you decide in practice whether to reach for a standard autoencoder or a Variational Autoencoder?

- **Standard Autoencoders** are often sufficient for straightforward dimensionality reduction, denoising, or **sparse datasets** where occasional gaps in the latent space do not compromise the downstream task.
- **Variational Autoencoders (VAEs)** are preferred whenever you are working with **dense, complex data** or tasks where **latent-space gaps cannot be tolerated**—such as high-fidelity image generation, medical imaging, or financial fraud detection (where leaving unmodeled voids in the representation could allow fraudulent patterns to slip undetected). Because every input is mapped probabilistically onto a smooth manifold, VAEs ensure continuous coverage across the data space.

## Image Generation

Because a VAE organizes its latent space so that nearby points decode to visually similar outputs, sampling from the prior or walking along latent directions generates novel, realistic images. Three major workflows leverage this capability:

1. **Latent Arithmetic:** Adding, subtracting, or shifting latent vectors smoothly edits semantic visual attributes—for example, adding a smile, shifting lighting conditions, or blending two facial identities smoothly together.
2. **Data Augmentation:** Generating synthetic training instances expands small or imbalanced datasets (across images, text, and tabular domains), improving downstream model robustness in low-data regimes.
3. **Generative Art:** Artists and researchers sample and interpolate across VAE latent manifolds for creative visual exploration and high-quality image synthesis.

> [!figure] Figure Placeholder: Figure 8.9 - Latent arithmetic in a VAE latent space illustrating smooth feature manipulation (such as adding a smile, altering lighting, and blending identities).

## Drug Discovery

In pharmaceutical research, searching through the astronomical space of discrete molecular graphs by trial and error in a wet lab is extraordinarily slow and expensive. VAEs transform this search problem by encoding discrete chemical molecules into a **continuous latent space**, turning chemical space into a smooth, navigable landscape. Drug discovery pipelines exploit this landscape in three sequential moves:

1. **Explore Neighborhoods:** Encode known active drug molecules and sample in their immediate latent neighborhood to discover structurally similar yet chemically novel candidates.
2. **Property Optimization:** Navigate systematically through the continuous latent space toward regions satisfying desired pharmacological targets—such as improved solubility or stronger binding affinity.
3. **Accelerated Screening:** Generate thousands of promising candidate molecules *in silico* (computationally), dramatically reducing both the cost and timeline of physical wet-lab screening.

> [!figure] Figure Placeholder: Figure 8.10 - Three-stage molecular latent space map for drug discovery: neighborhood exploration around active molecules, property optimization, and accelerated in-silico screening.

## Anomaly Detection

Autoencoders and VAEs offer an elegant, label-free approach to **anomaly detection**—especially valuable when anomalous events are rare, diverse, or expensive to annotate.

> [!note] Core Mechanism of Reconstruction-Based Anomaly Detection
> The model is trained **exclusively on normal data** (learning both the clean normal manifold and how to filter out noise). At inference time, normal inputs lie on the learned manifold and are reconstructed faithfully with low error. Anomalous inputs, however, represent patterns the model has never learned; when passed through the bottleneck and decoder, they produce an **abnormally high reconstruction loss**, immediately flagging them as anomalies.

> [!figure] Figure Placeholder: Figure 8.11 - Reconstruction loss chart contrasting low reconstruction error for normal data against high reconstruction error spikes flagging anomalous inputs.

This principle powers three critical real-world domains:

1. **Fraud Detection:** In finance, autoencoders and VAEs learn patterns of legitimate user behavior and flag unusual transactions that deviate sharply from established normal profiles.
2. **Manufacturing Quality Control:** On production lines, models trained on defect-free product imagery spot defective items automatically whenever reconstruction error exceeds a normal threshold.
3. **Medical Diagnosis:** In medical imaging, VAEs detect rare pathologies where labeled anomalous scans are scarce or unavailable, highlighting regions that fail to reconstruct as normal anatomy.

## Foundational Impact and Ecosystem Role

Beyond these standalone use cases, VAEs remain a cornerstone of modern deep learning because they bridge **probabilistic inference** and **neural networks** in a single scalable framework. Together with standard autoencoders, they provide the latent-space compression backbone for contemporary generative architectures (including latent diffusion models like Stable Diffusion) and form a foundational building block in the broader Generative AI and Agentic AI ecosystem.

| Application Domain | Core Latent-Space Mechanism | Representative Use Cases |
| :--- | :--- | :--- |
| **Image Generation** | Smooth, structured manifold where nearby $z$ produce similar images | Latent arithmetic (smiles, lighting, blending), data augmentation, generative art |
| **Drug Discovery** | Continuous encoding of discrete molecules into a navigable chemical landscape | Neighborhood exploration, solubility/binding-affinity optimization, *in silico* screening |
| **Anomaly Detection** | Trained exclusively on normal data; anomalies trigger high reconstruction loss | Financial fraud detection, manufacturing defect inspection, rare medical pathology detection |

---

# 8.5 Experiential Learning: Implementing a VAE on MNIST in PyTorch

In the Week 8 review session, the theoretical concepts of probabilistic encoding, reparameterization, ELBO loss, and linear interpolation are brought together in a hands-on **PyTorch** implementation of a Variational Autoencoder trained from scratch on the **MNIST** handwritten digit dataset.

## Lab Objective and Dataset Setup

The goal of the lab is to construct a complete VAE class from scratch, train it on handwritten digit images, verify convergence through the combined reconstruction and KL loss, and demonstrate smooth latent-space traversal by decoding interpolated latent vectors back into recognizable digits.

- **Dataset:** **MNIST** (handwritten digits such as $1, 2, 3, 4, \dots$), loaded directly via `torchvision`. (As noted in the walkthrough, the same pipeline generalizes seamlessly to other image datasets such as **CIFAR-10** or custom image directories by pointing to the dataset's root path.)
- **Preprocessing & Loading:** Images are transformed into PyTorch tensors (`ToTensor`) and wrapped in a PyTorch `DataLoader` configured with:
  - `batch_size = 128` (feeding $128$ images per optimization step), and
  - `shuffle = True` (randomizing batch order during training).

## Model Architecture: Encoder, Reparameterization, and Decoder

The VAE is encapsulated as a PyTorch model class parameterized by three configurable dimensions—`input_dim`, `hidden_dim`, and `latent_dim` (set according to the MNIST image size, and adaptable to other datasets). All layers in this baseline implementation are **linear (fully connected) layers** paired with **ReLU** activations:

1. **Encoder Block (`encode`):**
   - Maps the input through a linear hidden layer with a ReLU activation, then branches into two parallel linear heads:
     - One head outputs the latent mean vector $\mu$.
     - The second head outputs the **log-variance** $\log \sigma^2$ (`logvar`), applying the logarithm for numerical convenience and stability.
2. **Reparameterization Layer (`reparameterize`):**
   - Takes $\mu$ and $\log \sigma^2$, computes the standard deviation $\sigma$, samples external standard Gaussian noise $\epsilon$ (`eps`), and returns the differentiable latent sample:
     $$
     z = \mu + \sigma \odot \epsilon
     $$
3. **Decoder Block (`decode`):**
   - Mirrors the compression in reverse, mapping the latent vector $z$ from `latent_dim` through a linear hidden layer (with ReLU activation) back to `input_dim` to produce the reconstructed image batch.
4. **Forward Pass (`forward`):**
   - Chains `encode` $\to$ `reparameterize` $\to$ `decode`, returning three outputs required by the loss function: the reconstructed batch $\hat{x}$, the mean $\mu$, and the log-variance $\log \sigma^2$.

## Loss Function and Training Loop

Training pairs the custom VAE loss with the **Adam** optimizer:

- **Custom VAE Loss (`vae_loss`):** Sums the two ELBO components directly:
  1. **Binary Cross-Entropy (BCE)** between the input batch and reconstructed batch (the reconstruction loss).
  2. **KL Divergence (KLD)** computed analytically from $\mu$ and $\log \sigma^2$ against the standard Gaussian prior $\mathcal{N}(0, I)$.
- **Training Loop:**
  - Runs for **$5$ epochs** (configurable).
  - For each epoch, initializes a running total loss of $0$, iterates over batches from the `DataLoader`, invokes the model to obtain $(\hat{x}, \mu, \log \sigma^2)$, evaluates `vae_loss`, updates weights via Adam, and averages the accumulated loss across the epoch.
- **Observed Convergence & Stopping Criterion:**
  - Across the $5$ training epochs on MNIST, the average epoch loss decreased steadily from **$165$** down to **$110$**.
  - **Practical Guideline:** Continue increasing the number of epochs as long as the loss continues to drop meaningfully; stop once the loss curve flattens into a **plateau** where consecutive epochs show negligible change.

## Latent Space Interpolation and Reconstruction Evaluation

To verify that the trained VAE has genuinely learned a smooth, continuous latent manifold rather than memorizing isolated inputs, we test **linear interpolation** in latent space:

1. Sample two random latent vectors $z_A$ and $z_B$.
2. Generate **$10$ evenly spaced interpolation steps** between them using PyTorch's `torch.linspace` function, computing intermediate latent vectors along the linear path.
3. Pass all $10$ interpolated latent vectors through the trained **decoder** to produce a sequence of $10$ decoded images.

In the session demonstration, the $10$ decoded frames smoothly evolve from an indistinct initial form into a clearly distinguishable handwritten digit **$2$**—confirming that the model learned a structured latent space capable of continuous reconstruction.

> [!note] Diagnosing Blurry Reconstructions
> After only $5$ epochs, decoded digits may still appear somewhat soft or indistinct. Increasing the number of training epochs to further reduce the reconstruction loss yields sharper, clearer reconstructed digits.

## Extending the Implementation to Real-World Domains

Once validated on MNIST, the exact same PyTorch VAE template can be adapted to real-world tasks with minimal structural change:

- **Financial Fraud Detection:** Replace image tensors with numerical tabular transaction records, train the VAE on normal transactions, and monitor reconstruction loss to flag anomalous, potentially fraudulent transactions.
- **Medical Imaging:** Train the VAE on normal medical image datasets to verify clean anatomical reconstruction, then use elevated reconstruction errors to flag rare pathologies or generate synthetic samples for augmentation.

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

**The Two-Stage Generative Pipeline**
- Outline the two-stage generative pipeline from raw input to synthesized output, specifying the role of each stage and examples of Stage 2 generative models.
- Explain the computational advantage of operating in latent space rather than raw input space.
- Explain the architectural relationship between autoencoders and modern diffusion models (such as Stable Diffusion).

### Autoencoder Architecture
**The Self-Supervised Encoder–Bottleneck–Decoder Pipeline**
- Define an autoencoder and explain why its training loop is self-supervised.

**The Encoder**
- State the mathematical mapping performed by the encoder, its typical layer types and activations, and the two core properties it provides.

**The Bottleneck**
- Define the bottleneck layer and explain what failure occurs if a network trained to reconstruct its input lacks a bottleneck or regularizer.
- Explain why the bottleneck is considered the most information-dense layer in the architecture.

**The Decoder**
- State the mathematical mapping performed by the decoder and explain its three characteristic properties.

**Reconstruction Loss**
- Define reconstruction loss and write the standard continuous-input loss formula across $n$ components.
- Explain the three consequences of training solely with reconstruction loss.
- List four core unsupervised applications of standard autoencoders.

## 8.2 Autoencoder Variants and Variational Autoencoders (VAEs)

### Types of Autoencoders
**Sparse Autoencoders**
- Explain how a sparse autoencoder achieves compression even with an overcomplete hidden layer.
- Write the general objective function of a sparse autoencoder and state the two common forms of its sparsity penalty.
- Describe the effect of sparsity constraints on learned features and identify when sparse autoencoders are especially appropriate.

**Denoising Autoencoders (DAEs)**
- Describe the end-to-end training pipeline of a denoising autoencoder, including the corruption distribution and three common corruption types.
- Explain how recovering clean targets from corrupted inputs forces the network to learn the data manifold and improves generalization.

**Contractive Autoencoders (CAEs)**
- Write the contractive autoencoder objective function and explain what the encoder Jacobian matrix measures.
- Define manifold invariance and explain how the Jacobian penalty affects perturbations orthogonal to versus along the data manifold.

**Comparison of Autoencoder Variants**
- Compare undercomplete, sparse, denoising, and contractive autoencoders across regularization mechanism, bottleneck requirement, inductive bias, and primary use cases.

### Variational Autoencoders (VAEs)
**Why Standard Autoencoders Fail as Generative Models**
- Explain the structural flaw in a standard autoencoder's latent space and detail the three consequences that prevent reliable data generation.

**Probabilistic Architecture: Recognition and Generative Models**
- Contrast deterministic point mapping with probabilistic encoding in a VAE.
- Define the recognition model (encoder), the generative model (decoder), and the latent prior distribution in a VAE.
- Explain intuitively how mapping inputs to distributions eliminates voids in the latent space.

**Overview of the Evidence Lower Bound (ELBO)**
- Explain what would happen if a probabilistic autoencoder were trained using reconstruction loss alone.
- Describe the two competing forces in the ELBO and state the emergent property produced by balancing them.

**The Reparameterization Trick**
- Identify the backpropagation problem caused by stochastic sampling inside a VAE.
- State the reparameterization equation (Kingma & Welling, 2013) and explain how it restores end-to-end differentiability.

## 8.3 VAE Loss Function and Latent Space Exploration

### Deriving and Deconstructing the VAE Loss Function
**From Deterministic Points to Probabilistic Distributions**
- Contrast deterministic latent mapping with probabilistic latent mapping in terms of latent-space geometry and generative validity.

**Why Direct Marginal Likelihood Optimization Is Intractable**
- Write the integral expression for the marginal data likelihood $p(x)$ and explain why direct optimization is intractable.
- Explain why the true posterior $p(z \mid x)$ is also intractable and why a recognition model $q(z \mid x)$ is introduced.

**The Evidence Lower Bound (ELBO) as a Surrogate Objective**
- Derive the Evidence Lower Bound (ELBO) as a tractable lower bound on $\log p(x)$.
- State the three-step route from the intractable likelihood to joint encoder–decoder training and write the corresponding VAE loss function to minimize.

**Deconstructing the Two Competing Terms**
- Interpret the reconstruction loss term in the VAE objective and state its standard implementations for images versus continuous data.
- Interpret the KL divergence regularizer in the VAE objective and analyze its effect on overfitting and latent-space structure.
- Explain how the reparameterization trick integrates with ELBO optimization during backpropagation.

### Latent Space Exploration
**The Latent Space as an Internal Coordinate System**
- Explain the manifold view of high-dimensional data and identify two techniques used to visualize high-dimensional latent spaces.

**Traversing the Latent Space: Interpolation**
- Write the equation for linear interpolation (lerp) between two latent vectors $z_A$ and $z_B$.
- Contrast spherical linear interpolation (slerp) with linear interpolation and state the manifold smoothness requirement for valid traversal.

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
- Explain how encoding molecules into a continuous latent space transforms drug discovery and outline the three sequential workflow steps.

### Anomaly Detection
- Explain the training setup and inference mechanism by which autoencoders and VAEs detect anomalies without anomalous training labels.
- Describe three real-world anomaly detection applications (fraud detection, manufacturing quality control, and medical diagnosis).

### Foundational Impact and Ecosystem Role
- Summarize the overarching impact of VAEs in bridging probabilistic inference with deep learning and supporting modern generative ecosystems.

## 8.5 Experiential Learning: Implementing a VAE on MNIST in PyTorch

### Lab Objective and Dataset Setup
- Outline the PyTorch data preparation pipeline for training a VAE on MNIST (including dataset source, tensor transformation, and `DataLoader` configuration).

### Model Architecture: Encoder, Reparameterization, and Decoder
- Describe the layer structure, activation function, and dual encoder outputs of the PyTorch VAE class.
- Trace the `encode`, `reparameterize`, `decode`, and `forward` methods and specify what values `forward` returns.

### Loss Function and Training Loop
- Specify the two terms combined in the custom PyTorch VAE loss function and identify the optimizer used in training.
- Outline the per-epoch training loop and state the practical stopping criterion based on epoch-loss behavior.

### Latent Space Interpolation and Reconstruction Evaluation
- Describe the procedure used to evaluate the trained MNIST VAE via latent-space linear interpolation in PyTorch.
- Explain how to diagnose and improve slightly blurry reconstructions observed after a small number of epochs.

### Extending the Implementation to Real-World Domains
- Explain how to adapt the MNIST VAE pipeline to tabular financial fraud detection and medical image analysis.
