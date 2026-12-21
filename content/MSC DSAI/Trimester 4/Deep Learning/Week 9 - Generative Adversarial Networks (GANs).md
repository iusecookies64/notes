Variational Autoencoders (Week 8) achieve stable likelihood-based training via the ELBO and yield smooth latent spaces, but optimizing pixel-wise reconstruction losses (such as MSE) under multimodal uncertainty averages plausible details and produces blurry outputs. **Generative Adversarial Networks (GANs)** eliminate explicit density formulas and pixel-wise reconstruction losses altogether, framing synthesis as a two-player zero-sum game between a Generator and a Discriminator.

We formalize this adversarial framework from game theory (`9.1`), diagnose its training pathologies via Jensen–Shannon divergence and repair them with Wasserstein GANs and gradient penalties (`9.2`), scale and condition GANs across DCGAN, cGAN, CycleGAN, and InfoGAN (`9.3`), restore bidirectional latent inference via BiGAN (`9.4`), and implement a Conditional DCGAN on MNIST in PyTorch (`9.5`).

# 9.1 Introduction to GANs and Their Training Process

Unlike discriminative classifiers or single-objective VAEs that minimize a stationary loss function $\mathcal{L}(\theta)$, GANs couple two neural networks with strictly opposing objectives. Analyzing this simultaneous optimization requires the equilibrium concepts of **game theory**.

## Mathematical Preliminaries: Game Theory Foundations

### Strategic Interaction and Normal-Form Zero-Sum Games

A game models **strategic interaction**, where each agent's payoff depends jointly on its own action and the simultaneous action of its opponent. In **normal-form representation** (a payoff matrix), Player $A$ chooses a row $a \in \mathcal{S}_A$ and Player $B$ simultaneously chooses a column $b \in \mathcal{S}_B$, yielding payoffs $(u_A(a, b), u_B(a, b))$ (higher values preferred).

> [!abstract] Definition: Two-Player Zero-Sum Game
> A **two-player zero-sum game** is a strategic interaction between players $A$ and $B$ with strategy sets $\mathcal{S}_A, \mathcal{S}_B$ and payoff functions $u_A, u_B : \mathcal{S}_A \times \mathcal{S}_B \to \mathbb{R}$ satisfying
> $$
> u_A(a, b) + u_B(a, b) = 0 \quad \forall (a, b) \in \mathcal{S}_A \times \mathcal{S}_B
> $$
> Equivalently, $u_B(a, b) = -u_A(a, b)$, so the game is fully specified by a single payoff function $u(a, b) = u_A(a, b)$ that $A$ maximizes and $B$ minimizes.

### Adversarial Mindset: Maximin and Minimax Strategies

Under the assumption of mutual **rationality**, each player plans against the worst-case best response of its opponent.

> [!abstract] Definition: Maximin and Minimax Strategies
> Given Player $A$'s payoff function $u(a, b)$ in a zero-sum game:
> - **Maximin Strategy:** Player $A$ maximizes its worst-case guaranteed payoff:
>   $$
>   v_{\text{maximin}} = \max_{a \in \mathcal{S}_A} \min_{b \in \mathcal{S}_B} u(a, b)
>   $$
> - **Minimax Strategy:** Player $B$ minimizes Player $A$'s best-case payoff:
>   $$
>   v_{\text{minimax}} = \min_{b \in \mathcal{S}_B} \max_{a \in \mathcal{S}_A} u(a, b)
>   $$

### Von Neumann's Minimax Theorem and Saddle Points

Although $v_{\text{maximin}} \le v_{\text{minimax}}$ holds universally, von Neumann's theorem guarantees equality once randomized (**mixed**) strategies—probability distributions over pure strategies—are permitted (resolving cyclic games such as Rock–Paper–Scissors that lack a deterministic **pure-strategy** saddle point).

> [!theorem] Von Neumann's Minimax Theorem
> In every finite two-player zero-sum game (allowing mixed strategies), the maximin value equals the minimax value:
> $$
> \max_{a} \min_{b} u(a, b) = \min_{b} \max_{a} u(a, b) = v
> $$
> where the shared value $v$ is the **Value of the Game**.

Solving a finite zero-sum game proceeds by: (1) constructing the payoff matrix $u(a, b)$, (2) independently computing row minima (maximin) and column maxima (minimax), and (3) identifying the **saddle point** where both values coincide (a maximum along $A$'s coordinate and a minimum along $B$'s coordinate).

### Nash Equilibrium and Stability

Whereas single-agent optimization seeks a local loss minimum, two-player optimization targets a **Nash equilibrium**—a state of zero regret under unilateral deviation.

> [!abstract] Definition: Nash Equilibrium
> A strategy profile $(a^*, b^*)$ is a **Nash equilibrium** if neither player can improve its payoff by unilaterally deviating while the opponent's strategy remains fixed. For a zero-sum game with payoff $u(a, b)$ to Player $A$:
> $$
> u(a, b^*) \le u(a^*, b^*) \le u(a^*, b) \quad \forall \, a \in \mathcal{S}_A, \; b \in \mathcal{S}_B
> $$

In two-player zero-sum games, any pair of minimax strategies forms a Nash equilibrium; iterative mutual best-response updates aim toward this self-enforcing balance.

> [!note] Game-Theoretic Foundations for Adversarial Learning
> 1. **Mutual Rationality:** Neither network optimizes in isolation; each adapts continuously to an adversarial opponent.
> 2. **Minimax Existence:** Von Neumann's theorem guarantees a well-defined equilibrium value under pure conflict.
> 3. **Nash Stability:** The convergence target is a saddle-point Nash equilibrium rather than a global minimum of a single static loss.

## Generative Adversarial Networks: Philosophy and Architecture

To apply zero-sum game theory to density modeling, GANs replace discrete payoff matrices with two continuous, differentiable neural networks.

### Analysis by Synthesis

Discriminative models learn the conditional boundary $P(y \mid x)$. GANs instead pursue **analysis by synthesis**: learning to generate samples from the true data distribution $p_{\text{data}}(x)$ without specifying an explicit tractable likelihood function. Applications include super-resolution, satellite-to-map translation, and synthetic image generation. Compared with VAEs, GANs avoid pixel-wise averaging blur and produce sharper high-frequency details, though at the cost of explicit latent inference and training stability.

### The Generator Network

The **Generator ($G$)** defines a differentiable mapping $G: \mathcal{Z} \to \mathcal{X}$ from a low-dimensional **latent prior** $p_z(z)$ (e.g., $\mathcal{N}(0, I)$ or uniform) to the high-dimensional data space $\mathcal{X}$, implicitly inducing a model distribution $p_g$.

> [!note] Overloaded Term: Latent Vector $z$
> In Autoencoders and VAEs (Week 8), $z$ is inferred from a real sample $x$ by an encoder $q_\phi(z \mid x)$. In a standard GAN, there is **no encoder**: $z$ is pure unstructured prior noise fed into $G$, with no inverse lookup from real images back to $\mathcal{Z}$ (addressed later by BiGAN in Section 9.4).

Unlike normalizing flows—which constrain layers to be invertible with tractable Jacobian determinants—$G$ requires **no invertibility**, allowing unconstrained architectures and **single-pass generation** $z \mapsto G(z)$ at inference.

### The Discriminator Network

The **Discriminator ($D$)** is a binary classifier $D: \mathcal{X} \to (0, 1)$ ending in a Sigmoid activation, outputting the probability that input $x$ is real ($D(x) \to 1$) rather than synthesized by $G$ ($D(x) \to 0$). Crucially, **$D$ acts as a learned, adaptive perceptual loss function for $G$**, capturing structural features rather than rigid pixel-by-pixel differences while co-evolving with $G$. (In Section 9.2, Wasserstein GANs remove the Sigmoid and replace this bounded *Discriminator* with an unbounded *Critic*.)

## The Minimax Objective and Alternating Training Loop

### Adversarial Value Function

> [!note] Overloaded Term: Symbol $V$
> Across this course, $V$ denotes the attention *Value* matrix (Week 5), the game-theoretic *Value function* $V(D, G)$ here (Week 9), and the *state-value function* $V(s)$ in Reinforcement Learning (Week 11).

> [!abstract] Definition: Standard GAN Minimax Objective
> Given real data distribution $p_{\text{data}}(x)$ and latent prior $p_z(z)$, $G$ and $D$ play the two-player zero-sum minimax game
> $$
> \min_{G} \max_{D} V(D, G) = \mathbb{E}_{x \sim p_{\text{data}}(x)}[\log D(x)] + \mathbb{E}_{z \sim p_z(z)}[\log(1 - D(G(z)))]
> $$

Since $D(\cdot) \in (0, 1)$, all log terms are non-positive (bounded above by $0$):
1. **Real-Data Term ($\mathbb{E}_{x \sim p_{\text{data}}(x)}[\log D(x)]$):** Depends only on $D$; maximizing it drives $D(x) \to 1$ on genuine data.
2. **Fake-Data Term ($\mathbb{E}_{z \sim p_z(z)}[\log(1 - D(G(z)))]$):** $D$ maximizes this term by driving $D(G(z)) \to 0$, whereas $G$ minimizes it by driving $D(G(z)) \to 1$.

At the theoretical global **Nash equilibrium**, $p_g = p_{\text{data}}$ everywhere, leaving an optimal Discriminator with no distinguishing signal and yielding
$$
D(x) = 0.5 \quad \forall x
$$

### Operational Alternating Training Pipeline

Because $\min_G \max_D V(D, G)$ cannot be solved analytically for deep networks, training alternates two minibatch gradient steps:

1. **Update $D$ (Freeze $G$):** Sample real data $x \sim p_{\text{data}}$ and prior noise $z \sim p_z$, generate $G(z)$ with $G$'s weights fixed, and update $D$ by gradient ascent on $V(D, G)$ (equivalently minimizing binary cross-entropy $-V(D, G)$).
2. **Update $G$ (Freeze $D$):** Sample fresh $z \sim p_z$, pass $G(z)$ through $D$ with $D$'s weights fixed, and backpropagate gradients *through* $D$ into $G$ to update only $G$'s weights by minimizing $V(D, G)$.

<video src="dl_w09_adversarial_game_flow.webm" autoplay loop muted playsinline></video>

> [!summary] Key Takeaways from Section 9.1
> - Zero-sum game theory, von Neumann's Minimax Theorem, and Nash equilibrium frame GAN training as a saddle-point search rather than single-loss minimization.
> - $G$ performs single-pass synthesis $z \mapsto G(z)$ without requiring invertibility, while $D \in (0, 1)$ acts as an adaptive, learned loss function.
> - Alternating gradient updates converge theoretically when $p_g = p_{\text{data}}$ and $D(x) = 0.5$ everywhere.

In practice, this alternating binary cross-entropy loop frequently stalls, collapses, or diverges. Section 9.2 shows that these failures follow directly from the geometry of Jensen–Shannon divergence and resolves them via optimal transport.

---

# 9.2 Training Challenges and Wasserstein GANs

## Core Failure Modes in Vanilla GAN Training

### Vanishing Gradients

Counter-intuitively, vanishing gradients occur when $D$ becomes accurate too quickly—such as early in training when $G(z)$ is easily distinguishable from real data and $D(G(z)) \approx 0$. Writing $p = D(G(z)) = \sigma(s)$ in terms of the pre-Sigmoid logit $s$, the derivative of the minimax fake term is
$$
\frac{d}{ds}\log\big(1 - \sigma(s)\big) = -\sigma(s) = -p
$$
When $p = 0.0001$, the gradient is $-0.0001 \approx 0$, starving $G$ of learning signal.

*(In practice, the **non-saturating Generator loss** replaces minimizing $\log(1 - D(G(z)))$ with minimizing $-\log D(G(z))$, whose logit derivative is $-(1 - p) = -0.9999$ at $p = 0.0001$. However, this heuristic does not fix the underlying distributional discontinuity.)*

For a fixed $G$, substituting the optimal Discriminator $D^*(x) = \frac{P_r(x)}{P_r(x) + P_g(x)}$ into $V(D, G)$ reduces the minimax objective to minimizing the **Jensen–Shannon (JS) divergence** between the real distribution $P_r$ ($p_{\text{data}}$) and generated distribution $P_g$:
$$
D_{\text{JS}}(P_r \| P_g) = \frac{1}{2} D_{\text{KL}}(P_r \| M) + \frac{1}{2} D_{\text{KL}}(P_g \| M), \quad M = \frac{1}{2}(P_r + P_g)
$$

In high-dimensional spaces (e.g., $\mathbb{R}^{12288}$ for $64 \times 64 \times 3$ images), $P_r$ and $P_g$ typically lie on low-dimensional manifolds with **disjoint supports**. Consider 1D point masses $P_r = \delta_0$ and $P_g = \delta_\theta$:
$$
D_{\text{JS}}(P_r \| P_g) = \begin{cases} \log 2 & \text{if } \theta \neq 0 \\ 0 & \text{if } \theta = 0 \end{cases}
$$
Because $D_{\text{JS}}$ is constant ($\log 2$) whenever supports do not overlap, $\frac{d}{d\theta} D_{\text{JS}} = 0$ everywhere for $\theta \neq 0$, guaranteeing vanishing gradients.

> [!warning] The Perfection Trap
> Unlike supervised classification, an overly accurate Discriminator destroys vanilla GAN training because saturated cross-entropy and constant JS divergence on disjoint manifolds eliminate gradients to $G$.

### Mode Collapse

> [!note] Overloaded Term: Mode
> In PyTorch, "mode" refers to layer execution state (`.train()` vs. `.eval()`). In generative modeling, a **mode** is a distinct cluster or peak of probability mass in a multimodal distribution (e.g., the ten MNIST digit classes or distinct handwriting styles).

**Mode collapse** occurs when $G$ maps diverse latent vectors $z$ onto a tiny subset of outputs that exploit local blind spots in the current snapshot of $D$, sacrificing coverage of $P_r$. As $D$ adapts to reject that collapsed mode, $G$ jumps to another single mode without converging. Empirically, vanilla GANs have been observed to drop up to **72%** of data modes, whereas likelihood-based VAEs penalize missing modes.

### Training Instability and Oscillations

Because each update to $G$ alters $D$'s loss surface and vice versa, simultaneous gradient descent–ascent does not optimize a stationary potential. Even the bilinear game $\min_x \max_y \, xy$ with unique Nash equilibrium $(0, 0)$ yields updates $(\Delta x, \Delta y) \propto (-y, +x)$ that orbit $(0, 0)$ on closed circles rather than converging.

![[dl_w09_loss_saturation_and_oscillation.webp]]

## Stabilization Techniques for Adversarial Training

Several targeted interventions mitigate these dynamics:

- **Wasserstein Loss:** Replaces JS divergence with a continuous optimal-transport metric providing informative gradients on disjoint supports.
- **Unrolled GANs:** Differentiates $G$'s loss through $k$ simulated ("unrolled") future gradient steps of $D$ rather than a static snapshot, penalizing $G$ ahead of time if it collapses onto a single mode.
- **Minibatch Discrimination:** Adds a cross-sample similarity layer inside $D$ so $D$ evaluates diversity across an entire minibatch rather than grading samples independently.
- **Input Noise Injection:** Adds small Gaussian noise to real and generated inputs entering $D$, thickening low-dimensional manifolds so supports overlap and smoothing sharp decision boundaries (though excessive noise degrades gradient quality).
- **Spectral Normalization:** Divides each layer weight matrix $W$ in $D$ by its largest singular value $\sigma_{\max}(W)$—capping the layer's maximum stretch factor (Lipschitz constant) at $1$ to prevent gradient explosion and an overpowering $D$.

| Failure Mode | Underlying Root Cause | Key Stabilization Remedies |
| :--- | :--- | :--- |
| **Vanishing Gradients** | Overly strong $D$ drives $D(G(z)) \to 0$; JS divergence saturates to a constant on disjoint supports | Wasserstein loss (WGAN / WGAN-GP), input noise injection, spectral normalization |
| **Mode Collapse** | $G$ exploits narrow blind spots in a static snapshot of $D$ instead of modeling full data variety | Unrolled GANs, minibatch discrimination, spectral normalization, Wasserstein loss |
| **Oscillations & Instability** | Non-stationary, coupled minimax loss surfaces shifting at every alternating gradient step | Spectral normalization, input noise injection, unrolled GANs, WGAN-GP |

## Wasserstein GANs (WGAN) and Earth Mover's Distance

### Why Jensen–Shannon Divergence Fails

JS divergence measures overlap rather than metric distance in $\mathcal{X}$. For disjoint distributions $P_r = \delta_0$ and $P_g = \delta_\theta$, $D_{\text{JS}}$ remains $\log 2$ regardless of whether $|\theta| = 10$ or $|\theta| = 0.001$, providing zero directional signal toward $P_r$.

### The Earth Mover's (Wasserstein) Distance

WGAN replaces $D_{\text{JS}}$ with the **Wasserstein-1 metric**, or **Earth Mover's Distance (EMD)**, which measures the minimum expected transport cost to transform $P_g$ into $P_r$.

> [!abstract] Definition: Earth Mover's (Wasserstein-1) Distance
> For distributions $P_r$ and $P_g$, the **Earth Mover's Distance** is
> $$
> W(P_r, P_g) = \inf_{\gamma \in \Pi(P_r, P_g)} \mathbb{E}_{(x, y) \sim \gamma}\big[\|x - y\|\big]
> $$
> where $\Pi(P_r, P_g)$ is the set of all joint distributions (transport plans) $\gamma(x, y)$ with marginals $P_r$ and $P_g$.

For the 1D point masses $P_r = \delta_0$ and $P_g = \delta_\theta$, only one transport plan exists, yielding $W(P_r, P_g) = |\theta|$—continuous everywhere and differentiable with slope $\pm 1$ for all $\theta \neq 0$. Consequently, EMD:
- remains **continuous and differentiable** almost everywhere, even on disjoint supports;
- supplies **non-saturating gradients** across separated regions of $\mathcal{X}$; and
- provides a **meaningful loss curve** correlated with sample quality as $W(P_r, P_g) \to 0$.

<video src="dl_w09_js_vs_wasserstein_animation.webm" autoplay loop muted playsinline></video>

### Kantorovich–Rubinstein Duality and the Critic

Evaluating $\inf_{\gamma \in \Pi(P_r, P_g)}$ directly in high-dimensional pixel space is intractable. Optimal transport duality converts this minimization over couplings into a maximization over scalar functions.

> [!theorem] Kantorovich–Rubinstein Duality
> The Wasserstein-1 distance admits the dual representation
> $$
> W(P_r, P_g) = \sup_{\|f\|_L \le 1} \Big( \mathbb{E}_{x \sim P_r}[f(x)] - \mathbb{E}_{\tilde{x} \sim P_g}[f(\tilde{x})] \Big)
> $$
> where the supremum ranges over all **$1$-Lipschitz continuous** functions $f: \mathcal{X} \to \mathbb{R}$, satisfying $|f(x_1) - f(x_2)| \le \|x_1 - x_2\|$ for all $x_1, x_2 \in \mathcal{X}$.

The $1$-Lipschitz bound prevents $f$ from diverging to $+\infty$ on $P_r$ and $-\infty$ on $P_g$ on disjoint supports.

> [!note] Terminology Shift: Discriminator vs. Critic
> - **Vanilla GAN Discriminator:** Ends with a Sigmoid layer, outputting a bounded probability $D(x) \in (0, 1)$ trained via binary cross-entropy.
> - **WGAN Critic:** Drops the Sigmoid completely, outputting an **unbounded scalar score** $D(x) \in (-\infty, +\infty)$ approximating $f(x)$ under the $1$-Lipschitz constraint, eliminating Sigmoid saturation.

### Enforcing the 1-Lipschitz Constraint: Weight Clipping vs. WGAN-GP

Early WGAN implementations enforced Lipschitz continuity via **weight clipping**—clamping Critic weights to $[-c, c]$ (e.g., $[-0.01, 0.01]$) after each step—which forced weights to cluster at $\pm c$, severely restricted capacity, and induced vanishing or exploding gradients depending on $c$.

**WGAN-GP (WGAN with Gradient Penalty)** exploits the property that an optimal $1$-Lipschitz Critic has gradient norm $\|\nabla_x f(x)\|_2 = 1$ almost everywhere along straight lines between real samples $x$ and generated samples $\tilde{x}$, penalizing deviations from unit gradient norm on interpolated points.

> [!abstract] Definition: WGAN-GP Critic Objective
> Let $x \sim P_r$, $\tilde{x} = G(z) \sim P_g$, and $\hat{x} = \epsilon x + (1 - \epsilon)\tilde{x}$ with $\epsilon \sim \mathcal{U}(0, 1)$. The WGAN-GP Critic minimizes
> $$
> \mathcal{L}_{\text{WGAN-GP}} = \underbrace{\mathbb{E}_{\tilde{x} \sim P_g}[D(\tilde{x})] - \mathbb{E}_{x \sim P_r}[D(x)]}_{\text{Wasserstein Critic Loss}} + \underbrace{\lambda \, \mathbb{E}_{\hat{x} \sim P_{\hat{x}}}\!\left[\left(\|\nabla_{\hat{x}} D(\hat{x})\|_2 - 1\right)^2\right]}_{\text{Gradient Penalty}}
> $$
> where $\lambda$ is typically set to $\lambda = 10$ and $\nabla_{\hat{x}} D(\hat{x})$ is the gradient with respect to the **input** $\hat{x}$ (not network parameters).

> [!summary] Key Takeaways from Section 9.2
> - Vanishing gradients, mode collapse (dropping up to $72\%$ of modes), and oscillations arise from saturating cross-entropy and constant JS divergence on disjoint manifolds.
> - Stabilization methods include Wasserstein loss, unrolled GANs, minibatch discrimination, input noise injection, and spectral normalization.
> - EMD provides continuous, non-saturating gradients on disjoint supports; Kantorovich–Rubinstein duality yields WGAN's unbounded $1$-Lipschitz **Critic**.
> - **WGAN-GP** replaces brittle weight clipping with a gradient penalty on straight-line interpolations $\hat{x}$ ($\lambda = 10$).

With stability addressed mathematically, Section 9.3 turns to convolutional scaling and explicit generation control across four canonical GAN architectures.

---

# 9.3 Advanced GAN Architectures

## Deep Convolutional GANs (DCGANs)

Early fully connected MLPs flattened 2D images into 1D vectors, discarding spatial locality and inflating parameter counts. Radford et al. introduced **Deep Convolutional GANs (DCGANs)** to stabilize purely convolutional image synthesis.

### The Four DCGAN Architectural Guidelines

1. **Replace Pooling with Strided Convolutions:** Remove deterministic pooling layers; use **strided convolutions** in $D$ for learned downsampling and **transposed (fractional-strided) convolutions** in $G$ for learned upsampling.
   - *Overloaded term:* "Deconvolution" is a common misnomer for **transposed convolution**; it is not an algebraic inverse of convolution, but a learnable upsampler that inserts zero-spacing between inputs and applies a learned filter. (If kernel size is not divisible by stride, uneven patch overlap produces **checkerboard artifacts**.)
2. **Eliminate Fully Connected Hidden Layers:** Remove dense hidden layers atop convolutional stacks to preserve 2D spatial hierarchies end-to-end.
3. **Apply Batch Normalization to Both Networks:** Normalize intermediate activations in both $G$ and $D$ to stabilize gradient flow and prevent initialization-induced collapse.
4. **Standardize Activation Functions:**
   - **Generator:** $\text{ReLU}$ in all hidden layers and $\text{Tanh}$ at the output layer, bounding pixels symmetrically in $[-1, 1]$.
   - **Discriminator:** $\text{LeakyReLU}$ (typically slope $0.2$) in all layers to prevent dead neurons and maintain backward gradient flow into $G$.

### DCGAN Spatial Pipeline

- **Generator Path:** Projects and reshapes a $100$-dimensional noise vector $z$ into a small, deep spatial tensor, then applies **four transposed convolutional layers**, doubling spatial dimensions at each stage ($8 \times 8 \to 16 \times 16 \to 32 \times 32 \to 64 \times 64$) while halving channel depth to output a $64 \times 64 \times 3$ RGB image.
- **Discriminator Path:** Mirrors $G$ in reverse—passing a $64 \times 64 \times 3$ image through **four strided convolutional layers** with $\text{LeakyReLU}$ activations before collapsing to a scalar real-vs-fake probability.

## Conditional GANs (cGANs)

Unconditional DCGANs sample blindly across the full dataset distribution. **Conditional GANs (cGANs)** introduce controllable synthesis by conditioning **both** $G$ and $D$ on an auxiliary variable $y$ (e.g., class label, attribute vector, or source image).

### Conditioning Both Networks

Conditioning $D$ alongside $G$ is mandatory: if $D$ were blind to $y$, $G$ could ignore $y$ and still fool $D$ with realistic samples from any class.
- **Generator:** Concatenates $y$ (or its embedding) with $z$ prior to synthesis.
- **Discriminator:** Fuses $y$ with $x$ (e.g., as an additional spatial channel), enforcing a **two-part audit**: visual realism *and* semantic consistency with $y$.

> [!abstract] Definition: Conditional GAN (cGAN) Minimax Objective
> Conditioning both networks on auxiliary information $y$ yields
> $$
> \min_{G} \max_{D} V(D, G) = \mathbb{E}_{x \sim p_{\text{data}}(x)}[\log D(x \mid y)] + \mathbb{E}_{z \sim p_z(z)}[\log(1 - D(G(z \mid y) \mid y))]
> $$

### Scaling the Conditional Paradigm

This conditioning mechanism underpins **BigGAN** (high-resolution class-conditional synthesis), **Pix2Pix** (**paired image-to-image translation** where $y$ is an aligned source image, such as aerial satellite imagery to street maps), and attribute-guided latent editing.

## CycleGAN: Unpaired Cross-Domain Image Translation

Paired translation (Pix2Pix) requires exact pixel-aligned training pairs $(x_i, y_i)$, which are often unavailable or impossible to collect. **CycleGAN** learns cross-domain translation from **unpaired** collections—two unordered sets $X$ and $Y$ (e.g., horses and zebras) with no one-to-one correspondence.

### Dual Architecture for Unpaired Domains

CycleGAN pairs two symmetric mappings and two adversaries:
- **Generators:** $G: X \to Y$ and $F: Y \to X$.
- **Discriminators:** $D_Y$ distinguishes real $y \in Y$ from $G(x)$, and $D_X$ distinguishes real $x \in X$ from $F(y)$.

### Cycle-Consistency Constraint

Adversarial loss on $D_Y$ alone ensures only that $G(x)$ resembles *some* sample in $Y$, allowing $G$ to ignore the input structure of $x$ and collapse onto a single template. **Cycle consistency** prevents content loss by requiring round-trip invertibility: if $G$ erases the input's pose, $F$ cannot reconstruct $x$ from $G(x)$.

> [!abstract] Definition: Cycle-Consistency Constraint and Loss
> Given $G: X \to Y$ and $F: Y \to X$, **cycle consistency** requires
> $$
> F(G(x)) \approx x \quad \text{(Forward)}, \qquad G(F(y)) \approx y \quad \text{(Backward)}
> $$
> enforced via the bidirectional $L_1$ reconstruction loss added to both adversarial losses:
> $$
> \mathcal{L}_{\text{cyc}}(G, F) = \mathbb{E}_{x \sim p_{\text{data}}(x)}\big[\|F(G(x)) - x\|_1\big] + \mathbb{E}_{y \sim p_{\text{data}}(y)}\big[\|G(F(y)) - y\|_1\big]
> $$

Using the $L_1$ norm rather than $L_2$ (MSE) preserves sharper round-trip reconstructions, forcing $G$ and $F$ to retain geometric structure while swapping domain style without paired supervision.

![[dl_w09_dcgan_cgan_cyclegan_architectures.webp]]

## InfoGAN: Unsupervised Disentangled Representation Learning

While cGANs require labeled $y$ and CycleGAN requires separated domain sets, **InfoGAN** learns **disentangled** semantic factors from a single unlabeled dataset—ensuring individual latent coordinates govern distinct factors (e.g., rotation, stroke width) rather than entangled combinations.

### Structured Latent Decomposition and Mutual Information

InfoGAN partitions the Generator's input into:
- **Incompressible noise $z$:** Captures unstructured stochastic variation.
- **Structured latent code $c$:** Captures interpretable semantic factors.

To prevent $G$ from ignoring $c$, InfoGAN maximizes the **mutual information** $I(c; G(z, c))$. Unlike Pearson correlation (which detects only linear association), mutual information quantifies general statistical dependence (linear or nonlinear) via entropy reduction: if $G$ ignores $c$, $I(c; G(z, c)) = 0$.

### InfoGAN Objective and Auxiliary Network $Q$

> [!abstract] Definition: InfoGAN Regularized Minimax Objective
> With regularization weight $\lambda > 0$, InfoGAN optimizes
> $$
> \min_{G} \max_{D} V_I(D, G) = V(D, G) - \lambda \, I\big(c; G(z, c)\big)
> $$

Because $G$ minimizes $V_I$, the negative sign drives $G$ to maximize $I(c; G(z, c))$. Exact computation of $I(c; G(z, c))$ requires the intractable posterior $P(c \mid x)$; InfoGAN resolves this by introducing an **auxiliary network $Q$**—sharing early convolutional layers with $D$—that outputs an approximate posterior $Q(c \mid G(z, c))$, maximizing a tractable variational lower bound on $I(c; G(z, c))$ jointly with $G$.

| Architecture | Core Problem Addressed | Key Structural / Objective Innovation | Primary Application |
| :--- | :--- | :--- | :--- |
| **DCGAN** | Unstable, low-resolution dense GANs | Strided/transposed convs, no FC hidden layers, BatchNorm, ReLU/Tanh ($G$) & LeakyReLU ($D$) | Stable, high-fidelity unconditional image synthesis |
| **cGAN** | No user control over generated output | Injects conditioning label $y$ into both $G(z \mid y)$ and $D(x \mid y)$ | Class-targeted synthesis, foundation for BigGAN & Pix2Pix |
| **CycleGAN** | Paired translation datasets are scarce or impossible | Dual $(G, F)$ and $(D_X, D_Y)$ with bidirectional cycle-consistency loss $F(G(x)) \approx x$ | Unpaired cross-domain image translation (e.g., horse $\leftrightarrow$ zebra) |
| **InfoGAN** | Entangled, black-box latent space $z$ | Splits input into $(z, c)$; maximizes $I(c; G(z, c))$ using auxiliary decoder $Q$ | Unsupervised discovery of disentangled semantic factors |

> [!summary] Key Takeaways from Section 9.3
> - **DCGAN** stabilizes convolutional synthesis via strided/transposed convolutions, no dense hidden layers, BatchNorm, and standardized ReLU/Tanh/LeakyReLU activations.
> - **cGAN** injects conditioning $y$ into both $G$ and $D$, underpinning BigGAN and paired translation (Pix2Pix).
> - **CycleGAN** enables unpaired translation via dual mappings $(G, F)$, dual discriminators $(D_X, D_Y)$, and bidirectional $L_1$ cycle consistency.
> - **InfoGAN** achieves unsupervised disentanglement by maximizing mutual information $I(c; G(z, c))$ through a shared-backbone auxiliary decoder $Q$.

None of the architectures above, however, provides a full inverse mapping from an arbitrary *real* image $x$ back to its latent representation $z$. Section 9.4 closes this directional asymmetry.

---

# 9.4 Adversarial Encoders and GAN Summary

## The Missing Inverse Mapping in Standard GANs

Standard GANs define only a forward map $G: \mathcal{Z} \to \mathcal{X}$. Unlike VAEs (which pair a decoder $p_\theta(x \mid z)$ with an inference encoder $q_\phi(z \mid x)$), standard GANs cannot project real data $x$ into $\mathcal{Z}$—precluding unsupervised feature extraction for classification, latent nearest-neighbor retrieval, or latent-space editing of real samples.

## Bidirectional GANs (BiGAN)

**Bidirectional GANs (BiGANs)** restore two-way inference between $\mathcal{X}$ and $\mathcal{Z}$, unifying the prior seed $z$ and inferred latent representation $E(x)$ within one adversarial framework.

### Three-Network Bidirectional Architecture

BiGAN coordinates three networks:
1. **Generator ($G$):** Maps $z \sim p_z(z)$ forward to $G(z)$.
2. **Encoder ($E$):** Maps real data $x \sim p_{\text{data}}(x)$ backward to $E(x)$.
3. **Joint Discriminator ($D$):** Distinguishes **joint data–latent pairs** $(x, z)$ sampled from two paths:
   - **Encoder Path (Real Tuple):** $(x, E(x))$.
   - **Generator Path (Synthetic Tuple):** $(G(z), z)$.

Although $E$ never sees $G(z)$ and $G$ never sees $E(x)$ directly, grading joint pairs forces $E$ and $G$ into mutual consistency.

### Joint Adversarial Training and Functional Inversion

The Encoder $E$ and Generator $G$ cooperate against the Joint Discriminator $D$ in a single minimax objective without class labels:

> [!abstract] Definition: BiGAN Minimax Objective
> The networks $G$, $E$, and $D$ optimize
> $$
> \min_{G, E} \max_{D} V(D, E, G) = \mathbb{E}_{x \sim p_{\text{data}}(x)}\big[\log D(x, E(x))\big] + \mathbb{E}_{z \sim p_z(z)}\big[\log\big(1 - D(G(z), z)\big)\big]
> $$

> [!theorem] BiGAN Nash Equilibrium Inversion Property
> At the optimal Nash equilibrium of the BiGAN minimax game, the joint distributions of $(x, E(x))$ and $(G(z), z)$ match identically, and $E$ is the **functional inverse** of $G$ almost everywhere:
> $$
> E \approx G^{-1} \quad \Longleftrightarrow \quad E(G(z)) \approx z \quad \text{and} \quad G(E(x)) \approx x
> $$

If $G(z_0) = x_0$ but $E(x_0) = z_1 \neq z_0$, the Generator path places mass at $(x_0, z_0)$ while the Encoder path places mass at $(x_0, z_1)$, allowing an optimal $D$ to separate them. Thus matching the joint distributions forces $E(x_0) = z_0$ almost everywhere without an explicit pixel-wise reconstruction loss.

![[dl_w09_bigan_architecture.webp]]

## Applications of Bidirectional Adversarial Encoders

### Unsupervised Feature Learning and Latent Manipulation

Because BiGAN's minimax objective makes no domain-specific structural assumptions (such as 2D grid locality), the learned representations $E(x)$ transfer across data modalities for downstream **classification**, **retrieval**, **smooth latent interpolation** between real images via $G((1-\alpha)E(x_1) + \alpha E(x_2))$, and attribute editing—achieving classification performance competitive with self-supervised learning benchmarks.

### Unsupervised Anomaly Detection

When trained exclusively on normal (in-distribution) data, BiGAN detects outliers via round-trip **reconstruction error** $\|x - G(E(x))\|$:
- **Normal samples** lie on the learned manifold and reconstruct accurately (**low error**).
- **Anomalous (out-of-distribution) samples** are projected by $E$ onto the nearest normal latent code and decoded by $G$ into a normal counterpart, yielding **high reconstruction error**.

This framework (*Efficient GAN-Based Anomaly Detection*) has been validated on **MRI medical imaging** and **network intrusion detection** datasets without labeled anomalies.

## Module 9 Synthesis: GAN Evolution and Perspective

| GAN Family | Core Limitation Addressed | Defining Mechanism / Objective | Headline Strengths & Use Cases |
| :--- | :--- | :--- | :--- |
| **Vanilla GAN** | Explicit density modeling & blurry pixel losses | Two-player minimax game with BCE adversarial loss | Foundational analysis-by-synthesis framework |
| **WGAN / WGAN-GP** | JS saturation, vanishing gradients, mode collapse | Earth Mover's Distance + $1$-Lipschitz Critic + gradient penalty ($\lambda = 10$) | Stable, smooth gradients & reliable convergence |
| **DCGAN** | Unstable fully connected image generation | Strided/transposed convs, no FC hidden layers, BatchNorm, ReLU/Tanh/LeakyReLU | Sharp, scalable deep convolutional synthesis |
| **cGAN** | Purely random, uncontrollable sampling | Label/condition $y$ injected into both $G$ and $D$ | Class-targeted synthesis; basis for BigGAN & Pix2Pix |
| **CycleGAN** | Scarcity of paired cross-domain datasets | Dual generators/discriminators + bidirectional cycle consistency | Unpaired domain translation (e.g., horse $\leftrightarrow$ zebra) |
| **InfoGAN** | Entangled, uninterpretable latent vector $z$ | Structured code $c$ + mutual information maximization via $Q$ | Unsupervised semantic factor discovery & control |
| **BiGAN** | One-way generation with no inverse mapping | Encoder $E$ + joint Discriminator on $(x, E(x))$ vs. $(G(z), z)$ | Unsupervised feature learning, retrieval, anomaly detection |

> [!summary] Key Takeaways from Section 9.4
> - Standard GANs lack an inverse encoder $x \mapsto z$.
> - **BiGAN** trains $E$ and $G$ jointly against a Joint Discriminator over $(x, E(x))$ and $(G(z), z)$, achieving $E \approx G^{-1}$ almost everywhere at Nash equilibrium without supervision.
> - BiGAN enables unsupervised **feature learning**, latent manipulation, and **anomaly detection** via round-trip reconstruction error (validated on MRI and network intrusion datasets).

Section 9.5 implements a **Conditional DCGAN (cDCGAN)** in PyTorch on MNIST, combining DCGAN's convolutional stability with cGAN conditioning.

---

# 9.5 Experiential Learning: Conditional DCGAN (cDCGAN) for Targeted MNIST Digit Synthesis

## Problem Framing and Objectives

Synthesized from `Module_9_EL_.ipynb`, this implementation builds a **cDCGAN** (Mirza & Osindero, 2014) on the same $28 \times 28$ **MNIST** `DataLoader` pipeline used in Week 8's VAE lab, enabling direct comparison of VAE and GAN architectures and loss dynamics:
1. Construct `ConditionalGenerator` combining `ConvTranspose2d` with learned class embeddings.
2. Construct `ConditionalDiscriminator` combining strided `Conv2d` with spatial label feature maps.
3. Run the alternating minimax training loop using `nn.BCELoss` and Adam optimizers.
4. Synthesize class-conditioned samples for a target digit (`target_class=7`) at inference.

## Environment Setup and Data Pipeline

```python
import torch
import torch.nn as nn
import torch.optim as optim
import torchvision
import torchvision.transforms as transforms
from torch.utils.data import DataLoader
import matplotlib.pyplot as plt

torch.manual_seed(42)
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
print("PyTorch:", torch.__version__, "| device:", device)
```

**Observed Environment Output:**

```text
PyTorch: 2.11.0+cpu | device: cpu
```

```python
# 1. Dataset Setup (Normalized to [-1, 1] for Tanh Generator activation)
transform = transforms.Compose([
    transforms.ToTensor(),
    transforms.Normalize((0.5,), (0.5,))
])
train_dataset = torchvision.datasets.MNIST(
    root='./data', train=True, download=True, transform=transform
)
train_loader = DataLoader(train_dataset, batch_size=128, shuffle=True)
```

`ToTensor()` scales pixels to $[0, 1]$, and `Normalize((0.5,), (0.5,))` maps $[0, 1] \to [-1, 1]$ via $2x - 1$, matching the `nn.Tanh()` output range of `ConditionalGenerator` so real and fake inputs share identical scale.

## Conditional Generator and Discriminator Architectures

```python
# Conditional Generator & Discriminator Architectures

class ConditionalGenerator(nn.Module):
    def __init__(self, z_dim=100, num_classes=10, embed_size=10, feature_g=64):
        super().__init__()
        # Label embedding layer
        self.label_emb = nn.Embedding(num_classes, embed_size)
        
        # Generator transpose convolution backbone
        self.gen = nn.Sequential(
            # Input: (z_dim + embed_size) x 1 x 1
            nn.ConvTranspose2d(z_dim + embed_size, feature_g * 4, 4, 1, 0, bias=False),
            nn.BatchNorm2d(feature_g * 4),
            nn.ReLU(True),
            # State: (feature_g * 4) x 4 x 4
            nn.ConvTranspose2d(feature_g * 4, feature_g * 2, 3, 2, 1, bias=False),
            nn.BatchNorm2d(feature_g * 2),
            nn.ReLU(True),
            # State: (feature_g * 2) x 7 x 7
            nn.ConvTranspose2d(feature_g * 2, feature_g, 4, 2, 1, bias=False),
            nn.BatchNorm2d(feature_g),
            nn.ReLU(True),
            # State: (feature_g) x 14 x 14
            nn.ConvTranspose2d(feature_g, 1, 4, 2, 1, bias=False),
            nn.Tanh()
            # Output: 1 x 28 x 28
        )

    def forward(self, z, labels):
        # Embed label and concatenate with noise z
        lbl_emb = self.label_emb(labels).unsqueeze(2).unsqueeze(3)
        x = torch.cat([z, lbl_emb], dim=1)
        return self.gen(x)


class ConditionalDiscriminator(nn.Module):
    def __init__(self, num_classes=10, img_size=28, feature_d=64):
        super().__init__()
        self.img_size = img_size
        # Label embedding mapped to 1 x img_size x img_size channel
        self.label_emb = nn.Embedding(num_classes, img_size * img_size)
        
        # Discriminator convolution backbone
        self.disc = nn.Sequential(
            # Input: 2 channels (1 image + 1 label channel) x 28 x 28
            nn.Conv2d(2, feature_d, 4, 2, 1, bias=False),
            nn.LeakyReLU(0.2, inplace=True),
            # State: feature_d x 14 x 14
            nn.Conv2d(feature_d, feature_d * 2, 4, 2, 1, bias=False),
            nn.BatchNorm2d(feature_d * 2),
            nn.LeakyReLU(0.2, inplace=True),
            # State: (feature_d * 2) x 7 x 7
            nn.Conv2d(feature_d * 2, 1, 7, 1, 0, bias=False),
            nn.Sigmoid()
            # Output: 1 x 1 x 1 probability
        )

    def forward(self, img, labels):
        # Expand label embedding into a spatial image channel
        lbl_emb = self.label_emb(labels).view(-1, 1, self.img_size, self.img_size)
        x = torch.cat([img, lbl_emb], dim=1)
        return self.disc(x).view(-1, 1)
```

- **Class Conditioning (`ConditionalGenerator`):** `nn.Embedding(10, 10)` maps integer labels to $(B, 10)$, reshaped via `.unsqueeze(2).unsqueeze(3)` to $(B, 10, 1, 1)$ and concatenated with $z$ $(B, 100, 1, 1)$ into $(B, 110, 1, 1)$.
- **`ConvTranspose2d` Arithmetic:** Using $H_{\text{out}} = (H_{\text{in}} - 1)s - 2p + k$: Layer 1 maps $1 \to 4$ ($(1-1)\cdot 1 - 0 + 4 = 4$); Layer 2 maps $4 \to 7$ ($(4-1)\cdot 2 - 2 + 3 = 7$); Layers 3–4 use $k=4, s=2, p=1$ (where $s \mid k$, mitigating checkerboard artifacts) to double $7 \to 14 \to 28$. `bias=False` avoids redundant bias before `BatchNorm2d`, and the final layer omits `BatchNorm2d` before `Tanh()`.
- **Spatial Label Injection (`ConditionalDiscriminator`):** `nn.Embedding(10, 28 * 28)` maps each label to a $784$-dim vector reshaped to $(B, 1, 28, 28)$ and concatenated with the image to form $(B, 2, 28, 28)$. Two strided `Conv2d` layers with `LeakyReLU(0.2, inplace=True)` (omitting BatchNorm on layer 1) downsample $28 \to 14 \to 7$, and a $7 \times 7$ convolution with `Sigmoid()` outputs $(B, 1)$.

| Network | Stage / Layer | Kernel / Stride / Pad | Normalization & Activation | Output Tensor Shape $(C \times H \times W)$ |
| :--- | :--- | :---: | :--- | :---: |
| **`ConditionalGenerator`** | Input (`cat([z, emb])`) | — | — | $110 \times 1 \times 1$ |
| | `ConvTranspose2d` (1) | $4 / 1 / 0$ | `BatchNorm2d` + `ReLU` | $256 \times 4 \times 4$ |
| | `ConvTranspose2d` (2) | $3 / 2 / 1$ | `BatchNorm2d` + `ReLU` | $128 \times 7 \times 7$ |
| | `ConvTranspose2d` (3) | $4 / 2 / 1$ | `BatchNorm2d` + `ReLU` | $64 \times 14 \times 14$ |
| | `ConvTranspose2d` (4) | $4 / 2 / 1$ | `Tanh` | $1 \times 28 \times 28$ |
| **`ConditionalDiscriminator`** | Input (`cat([img, emb])`) | — | — | $2 \times 28 \times 28$ |
| | `Conv2d` (1) | $4 / 2 / 1$ | `LeakyReLU(0.2)` | $64 \times 14 \times 14$ |
| | `Conv2d` (2) | $4 / 2 / 1$ | `BatchNorm2d` + `LeakyReLU(0.2)` | $128 \times 7 \times 7$ |
| | `Conv2d` (3) | $7 / 1 / 0$ | `Sigmoid` | $1 \times 1 \times 1 \to (B, 1)$ |

## Adversarial Training Loop and Executed Metrics

```python
# 2. Network Instantiation
z_dim = 100
netG = ConditionalGenerator(z_dim=z_dim).to(device)
netD = ConditionalDiscriminator().to(device)

criterion = nn.BCELoss()
optG = optim.Adam(netG.parameters(), lr=0.0002, betas=(0.5, 0.999))
optD = optim.Adam(netD.parameters(), lr=0.0002, betas=(0.5, 0.999))

# 3. Execution Training Loop
epochs = 2
print("\nExecuting cDCGAN Training Loop on MNIST:")

for epoch in range(epochs):
    for batch_idx, (real_imgs, labels) in enumerate(train_loader):
        batch_size = real_imgs.size(0)
        real_imgs, labels = real_imgs.to(device), labels.to(device)
        
        real_targets = torch.ones(batch_size, 1, device=device)
        fake_targets = torch.zeros(batch_size, 1, device=device)

        # Train Discriminator: max log(D(x|y)) + log(1 - D(G(z|y)))
        optD.zero_grad()
        
        # Real images loss
        out_real = netD(real_imgs, labels)
        lossD_real = criterion(out_real, real_targets)
        
        # Fake images loss
        z = torch.randn(batch_size, z_dim, 1, 1, device=device)
        fake_imgs = netG(z, labels)
        out_fake = netD(fake_imgs.detach(), labels)
        lossD_fake = criterion(out_fake, fake_targets)
        
        lossD = lossD_real + lossD_fake
        lossD.backward()
        optD.step()

        # Train Generator: max log(D(G(z|y)))
        optG.zero_grad()
        
        out_fake_g = netD(fake_imgs, labels)
        lossG = criterion(out_fake_g, real_targets)
        
        lossG.backward()
        optG.step()

    print(f"Epoch [{epoch+1}/{epochs}] | Loss D: {lossD.item():.4f} | Loss G: {lossG.item():.4f}")
```

Key implementation mechanics:
1. **`nn.BCELoss()` Minimax Mapping:** Since $\text{BCE}(\hat{p}, t) = -[t\log\hat{p} + (1-t)\log(1-\hat{p})]$, `lossD_real + lossD_fake` $= -[\log D(x \mid y) + \log(1 - D(G(z \mid y) \mid y))] = -V(D, G)$, so minimizing `lossD` maximizes $V(D, G)$.
2. **Detaching Fakes (`fake_imgs.detach()`):** Cuts `netG` out of `lossD`'s autograd graph during $D$'s update.
3. **Non-Saturating Generator Objective:** Passing un-detached `fake_imgs` with `real_targets` ($t=1$) computes $-\log D(G(z \mid y) \mid y)$, implementing the non-saturating loss from Section 9.2; `lossG.backward()` routes gradients through `netD` into `netG`, while calling only `optG.step()` keeps `netD`'s weights unchanged.
4. **Adam Hyperparameters (`lr=0.0002`, `betas=(0.5, 0.999)`):** Reducing $\beta_1$ from $0.9$ to $0.5$ prevents momentum overshoot on non-stationary minimax surfaces.

**Executed Training Output (CPU, 2 Epochs):**

| Epoch | Discriminator Loss (`Loss D`) | Generator Loss (`Loss G`) |
| :---: | :---: | :---: |
| `1 / 2` | `1.1197` | `0.7335` |
| `2 / 2` | `1.1137` | `0.7527` |

At theoretical Nash equilibrium ($D = 0.5$), `Loss D` $= -2\log(0.5) = \log 4 \approx 1.3863$ and `Loss G` $= -\log(0.5) = \log 2 \approx 0.6931$. Over 2 CPU epochs, `Loss D` (`1.1197` $\to$ `1.1137`) and `Loss G` (`0.7335` $\to$ `0.7527`) stay balanced without collapse; additional epochs (e.g., $5\text{--}10+$) and tuning are needed for crisp visual convergence.

## Class-Conditioned Digit Synthesis and Visualization

At inference, `netG.eval()` switches BatchNorm to running statistics, `torch.no_grad()` disables autograd, `labels` is pinned via `torch.full(...)` while varying $z \sim \mathcal{N}(0, I)$, and `(fake_imgs + 1) / 2.0` maps `Tanh` outputs from $[-1, 1]$ back to $[0, 1]$:

```python
# Conditional Synthesis & Visualization

def generate_conditional_digits(netG, target_class=7, num_samples=10):
    netG.eval()
    with torch.no_grad():
        # Generate noise vectors and set all target labels to chosen class
        z = torch.randn(num_samples, z_dim, 1, 1, device=device)
        labels = torch.full((num_samples,), target_class, dtype=torch.long, device=device)
        
        # Generate conditioned fake images
        fake_imgs = netG(z, labels).cpu()
        
        # Denormalize from [-1, 1] to [0, 1]
        fake_imgs = (fake_imgs + 1) / 2.0

    # Render generated image row
    fig, axes = plt.subplots(1, num_samples, figsize=(12, 2))
    for i in range(num_samples):
        axes[i].imshow(fake_imgs[i].squeeze(), cmap='gray')
        axes[i].axis('off')
        
    plt.suptitle(f"Conditional Generation: All Synthetic Samples for Digit Class [{target_class}]")
    plt.tight_layout()
    plt.show()

# Generate 10 synthetic images conditioned explicitly on digit class '7'
generate_conditional_digits(netG, target_class=7, num_samples=10)
```

![[dl_w09_cdcgan_mnist_grid.webp]]

## Key Practical Takeaways

- **Label Embedding Fusion:** Concatenating learned embeddings with $z$ in $G$ and projecting them into spatial channels in $D$ enforces class conditioning across all convolutional layers.
- **Normalization Matching:** Scaling real inputs to $[-1, 1]$ aligns with `Tanh` outputs.
- **Adversarial Balance:** Matched `lr=0.0002` and $\beta_1 = 0.5$ curb oscillations and mode collapse.
- **Targeted Synthesis:** Under `netG.eval()` and `torch.no_grad()`, varying $z$ at fixed `labels` synthesizes diverse samples of a requested class without retraining.

> [!summary] Key Takeaways from Section 9.5
> - The cDCGAN pairs DCGAN's convolutional blueprint with class conditioning in both `ConditionalGenerator` and `ConditionalDiscriminator`.
> - Stability relies on $[-1, 1]$ normalization, `fake_imgs.detach()` during $D$'s update, non-saturating `real_targets` loss for $G$, and Adam with `lr=0.0002`, $\beta_1=0.5$.
> - Two CPU epochs validate balanced optimization (`Loss D`: `1.1197` $\to$ `1.1137`; `Loss G`: `0.7335` $\to$ `0.7527`), with further epochs required for sharp visual convergence.

While GANs synthesize sharp samples in one pass, their adversarial minimax dynamics remain fragile and prone to mode collapse. **Week 10 (Diffusion Models)** resolves this trade-off by replacing two-player competition with a single regression objective that learns to reverse gradual Gaussian noise corruption step by step.

---

# Skeleton Index

## 9.1 Introduction to GANs and Their Training Process

### Mathematical Preliminaries: Game Theory Foundations

**Strategic Interaction and Normal-Form Zero-Sum Games**
- Explain the visual trade-off of likelihood-based VAE reconstruction losses that motivates adversarial generative modeling.
- Define strategic interaction, normal-form representation (payoff matrix), strategy sets, and payoff functions.
- Define a two-player zero-sum game mathematically and explain why a single payoff function suffices.

**Adversarial Mindset: Maximin and Minimax Strategies**
- Explain the assumption of player rationality in an adversarial zero-sum setting.
- Write the mathematical expressions for the maximin strategy and minimax strategy and contrast what each player optimizes.

**Von Neumann's Minimax Theorem and Saddle Points**
- State von Neumann's Minimax Theorem and define the Value of the Game.
- Outline the three-step procedure for solving a finite two-player zero-sum game, describe the geometry of a saddle point, and contrast pure versus mixed strategies.

**Nash Equilibrium and Stability**
- Define Nash equilibrium formally, explain its unilateral-deviation zero-regret property, and contrast it with a standard single-loss minimum.
- State the relationship between minimax strategies and Nash equilibrium in two-player zero-sum games and summarize the three game-theoretic pillars for adversarial deep learning.

### Generative Adversarial Networks: Philosophy and Architecture

**Analysis by Synthesis**
- Contrast discriminative models with generative models operating under the analysis-by-synthesis paradigm, list key image applications of GANs, and compare GANs with VAEs.

**The Generator Network**
- State the objective, input prior, and mapping of the Generator $G$.
- Contrast the meaning of the latent vector $z$ in a standard GAN versus in Week 8's autoencoders and VAEs.
- State the two structural and operational properties of $G$ regarding invertibility and forward-pass inference.

**The Discriminator Network**
- State the objective, output range, and interpretation of the Discriminator $D$, and explain why it functions as an adaptive perceptual loss superior to static pixel-wise MSE.

### The Minimax Objective and Alternating Training Loop

**Adversarial Value Function**
- Distinguish the meaning of the game-theoretic value function $V(D, G)$ from other uses of the symbol $V$ across deep learning (attention and reinforcement learning).
- Write the standard GAN minimax objective function, define every distribution and term, and interpret both expectation terms from the opposing perspectives of $D$ and $G$.
- State the output behavior of $D(x)$ at theoretical Nash equilibrium and explain why it occurs.

**Operational Alternating Training Pipeline**
- Outline the two alternating minibatch gradient steps of GAN training, specifying which network's weights are frozen and how gradients propagate in each step.

## 9.2 Training Challenges and Wasserstein GANs

### Core Failure Modes in Vanilla GAN Training

**Vanishing Gradients**
- Explain "The Perfection Trap" for the Discriminator and derive the logit derivative of the minimax Generator loss versus the non-saturating Generator loss.
- Define the Jensen–Shannon (JS) divergence in terms of KL divergence, connect it to optimal-Discriminator GAN training, and analyze its value and gradient when $P_r$ and $P_g$ have disjoint supports (including the 1D point-mass case).

**Mode Collapse**
- Distinguish the statistical meaning of a *mode* in generative modeling from PyTorch execution modes.
- Define mode collapse, trace its mechanism on multimodal distributions, and state its empirical impact on mode coverage compared with VAEs.

**Training Instability and Oscillations**
- Explain why simultaneous gradient descent–ascent on coupled minimax surfaces causes oscillations, illustrating with $\min_x \max_y xy$.

### Stabilization Techniques for Adversarial Training

- Explain the mechanism of each stabilization remedy: Wasserstein loss, unrolled GANs, minibatch discrimination, input noise injection (and its caveat), and spectral normalization.
- Map each core GAN failure mode to its root cause and stabilization remedies.

### Wasserstein GANs (WGAN) and Earth Mover's Distance

**Why Jensen–Shannon Divergence Fails**
- Explain geometrically why JS divergence fails to provide gradient information for disjoint distributions.

**The Earth Mover's (Wasserstein) Distance**
- Define the Earth Mover's Distance (Wasserstein-1 metric) mathematically, identify every term, evaluate it on 1D point masses, and state its three optimization advantages over JS divergence.

**Kantorovich–Rubinstein Duality and the Critic**
- State Kantorovich–Rubinstein duality, explain why it is needed, interpret the $1$-Lipschitz constraint (and what happens without it), and contrast a vanilla GAN's binary **Discriminator** with a WGAN's unbounded **Critic**.

**Enforcing the 1-Lipschitz Constraint: Weight Clipping vs. WGAN-GP**
- Explain why weight clipping creates optimization bottlenecks.
- Write the WGAN-GP Critic objective, define the interpolated points $\hat{x}$, identify the differentiation variable in the gradient penalty, state the typical value of $\lambda$, and explain how the penalty stabilizes gradients.

## 9.3 Advanced GAN Architectures

### Deep Convolutional GANs (DCGANs)

**The Four DCGAN Architectural Guidelines**
- Explain why early fully connected GANs struggled on image datasets and state all four DCGAN guidelines.
- Clarify transposed convolution versus mathematical deconvolution and explain what causes checkerboard artifacts.

**DCGAN Spatial Pipeline**
- Trace spatial and channel dimensions through the classic DCGAN Generator and Discriminator paths.

### Conditional GANs (cGANs)

**Conditioning Both Networks**
- State why conditioning variable $y$ must be fed into both $G$ and $D$, describe how it is fused, explain the conditional Discriminator's two-part audit, and write the cGAN minimax objective.

**Scaling the Conditional Paradigm**
- Identify downstream architectures built on cGANs (including BigGAN and Pix2Pix's paired translation use case).

### CycleGAN: Unpaired Cross-Domain Image Translation

**Dual Architecture for Unpaired Domains**
- Contrast paired versus unpaired image-to-image translation and describe CycleGAN's dual generator–discriminator architecture.

**Cycle-Consistency Constraint**
- Explain why adversarial losses alone fail on unpaired translation, state forward and backward cycle-consistency conditions, write the bidirectional $L_1$ cycle-consistency loss, and justify the $L_1$ norm.

### InfoGAN: Unsupervised Disentangled Representation Learning

**Structured Latent Decomposition and Mutual Information**
- Define entanglement versus disentanglement, describe how InfoGAN decomposes $(z, c)$, and explain why maximizing mutual information $I(c; G(z, c))$ (contrasting it with Pearson correlation) prevents $G$ from ignoring $c$.

**InfoGAN Objective and Auxiliary Network $Q$**
- Write the regularized InfoGAN minimax objective (explaining the sign of the regularization term), explain how auxiliary network $Q$ approximates the intractable posterior, and compare DCGAN, cGAN, CycleGAN, and InfoGAN.

## 9.4 Adversarial Encoders and GAN Summary

### The Missing Inverse Mapping in Standard GANs

- Explain the directional asymmetry of standard GANs compared with VAEs and identify the downstream tasks it prevents.

### Bidirectional GANs (BiGAN)

**Three-Network Bidirectional Architecture**
- Identify BiGAN's three networks, specify the joint tuples produced by the Encoder and Generator paths, and explain how the Joint Discriminator aligns $E$ and $G$ indirectly.

**Joint Adversarial Training and Functional Inversion**
- Write the BiGAN minimax objective, state the Nash equilibrium functional inversion property $E \approx G^{-1}$, prove intuitively why matching joint distributions forces inversion, and note why training is unsupervised.

### Applications of Bidirectional Adversarial Encoders

**Unsupervised Feature Learning and Latent Manipulation**
- Explain why BiGAN representations generalize across domains and list their downstream applications.

**Unsupervised Anomaly Detection**
- Explain how BiGAN performs unsupervised anomaly detection via round-trip reconstruction error, contrasting normal versus anomalous samples and naming its two cited validation domains.

### Module 9 Synthesis: GAN Evolution and Perspective

- Trace the cause-and-effect evolution across all seven GAN families in Module 9 by limitation addressed, defining mechanism, and primary use case.

## 9.5 Experiential Learning: Conditional DCGAN (cDCGAN) for Targeted MNIST Digit Synthesis

### Problem Framing and Objectives

- State the objective of the cDCGAN lab, list its four implementation tasks, and explain the benefit of reusing Week 8's MNIST pipeline.

### Environment Setup and Data Pipeline

- Describe the MNIST preprocessing pipeline and explain why normalizing pixels to $[-1, 1]$ matches the Generator's `Tanh` activation.

### Conditional Generator and Discriminator Architectures

- Explain how `ConditionalGenerator` fuses `nn.Embedding` with $z$, why `bias=False` precedes `BatchNorm2d`, and trace `ConvTranspose2d` spatial dimensions to $28 \times 28$.
- Explain how `ConditionalDiscriminator` injects labels as spatial channels and trace its downsampling stages to a $(B, 1)$ probability.

### Adversarial Training Loop and Executed Metrics

- Map `nn.BCELoss` on real and fake targets to maximizing $V(D, G)$, explain the roles of `.detach()` and the non-saturating `real_targets` Generator loss, justify Adam's `lr=0.0002` and $\beta_1=0.5$, and interpret the 2-epoch CPU `Loss D` and `Loss G` values relative to theoretical Nash equilibrium.

### Class-Conditioned Digit Synthesis and Visualization

- Outline the inference procedure for targeted digit synthesis (`netG.eval()`, `torch.no_grad()`, label pinning, and denormalization).

### Key Practical Takeaways

- Summarize the four practical cDCGAN engineering takeaways and contrast VAEs (Week 8) and GANs (Week 9) to motivate Diffusion Models (Week 10).
