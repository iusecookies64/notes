> [!info] Lean Exam Briefing
> **The Big Picture:** Instead of chasing explicit probability formulas or blurry pixel-by-pixel averages like VAEs, GANs turn image generation into a high-stakes game between a forger (Generator) and a detective (Discriminator) — forcing razor-sharp synthesis, then evolving fixes for unstable training, controllability, unpaired translation, and missing encoders.
> **Read Time:** ~7 min | **Full Deep-Dive:** [Open Original Note](<../../Trimester 4/Deep Learning/Week 9 - Generative Adversarial Networks (GANs).md>)

# The Big Picture: What This Week Is Really About

Think back to Week 8's Variational Autoencoders (VAEs). They give us stable likelihood-based training via the ELBO and smooth latent spaces — nice! The catch? When a model optimizes a pixel-wise reconstruction loss like MSE under multimodal uncertainty (say, two equally plausible edges or textures), the safest mathematical bet is to *average* them together. The result is faithful, smooth, and noticeably blurry.

**Generative Adversarial Networks (GANs)** throw out both explicit density formulas and pixel-wise reconstruction losses. Rather than grading images with a fixed formula, a GAN pits two neural networks against each other in a **two-player zero-sum game**: a **Generator ($G$)** tries to synthesize convincing fakes from random noise, while a **Discriminator ($D$)** tries to catch them. As $D$ gets sharper at spotting flaws, $G$ is forced to invent crisp, high-frequency realism.

Here is the exact story arc this week follows:
- First (`9.1`), we borrow the rules of this tug-of-war from **game theory** and define the standard minimax training loop.
- Next (`9.2`), we discover why that naive game breaks constantly in practice — vanishing gradients, mode collapse, and endless oscillations — and fix the geometry with **Earth Mover's Distance** and **WGAN-GP**.
- Once training actually works (`9.3`), we ask how to scale and steer it: **DCGAN** for clean convolutions, **cGAN** for class control, **CycleGAN** for unpaired style/domain swaps, and **InfoGAN** for unsupervised disentangled controls.
- Then (`9.4`), we fix GANs' biggest blind spot — they can generate images, *not* encode real ones — using **BiGAN** for bidirectional inference and anomaly detection.
- Finally (`9.5`), we put DCGAN and cGAN together in PyTorch as a **Conditional DCGAN (cDCGAN)** on MNIST to see the whole loop run end to end.

---

# 9.1 Game Theory & The Adversarial Loop

Normal deep learning optimizes one stationary loss $\mathcal{L}(\theta)$. GANs couple two networks with strictly opposite goals, so standard intuition ("just roll downhill to a minimum") breaks down. That is why we start with **game theory**.

## Zero-Sum Games, Minimax, and Nash Equilibrium

In a **two-player zero-sum game**, every gain for Player $A$ is an exact loss for Player $B$: $u_A(a, b) + u_B(a, b) = 0$. One single payoff function $u(a, b)$ tells the whole story — $A$ wants to maximize it, $B$ wants to minimize it. Assuming both players are rational and plan for the opponent's worst-case response, $A$ plays a **maximin** strategy (maximize the worst-case floor) while $B$ plays a **minimax** strategy (minimize $A$'s best-case ceiling).

In deterministic ("pure") games like Rock–Paper–Scissors, players can cycle forever with no stable winner. **Von Neumann's Minimax Theorem** resolves this once randomized (**mixed**) strategies are allowed: in every finite two-player zero-sum game, maximin equals minimax at a shared **Value of the Game**, creating a **saddle point** — a peak along $A$'s axis and a valley along $B$'s axis.

That brings us to the convergence target of GANs: a **Nash equilibrium**, a strategy pair $(a^*, b^*)$ where *neither* player can do better by unilaterally changing its own move while the opponent stays put (zero regret). In a two-player zero-sum game, minimax strategies always form a Nash equilibrium. Notice the conceptual shift: instead of seeking the bottom of a static bowl, GANs hunt for a balanced **saddle point** under continuous mutual adaptation.

## Analysis by Synthesis: Generator vs. Discriminator

Where discriminative models learn a boundary $P(y \mid x)$, GANs practice **analysis by synthesis** — learning to draw realistic samples from the true data distribution $p_{\text{data}}(x)$ without ever writing down a tractable likelihood formula. That unlocks super-resolution, satellite-to-map translation, and synthetic image generation with sharper details than VAEs, though at the cost of training stability and built-in inference.

Two networks replace the payoff matrix:
- **Generator ($G: \mathcal{Z} \to \mathcal{X}$):** Takes unstructured noise $z \sim p_z(z)$ (e.g., $\mathcal{N}(0, I)$ or uniform) and maps it in a **single forward pass** $z \mapsto G(z)$ into data space, implicitly inducing a generated distribution $p_g$. Unlike normalizing flows, $G$ needs **no invertibility** and no Jacobian determinants, so the architecture stays unconstrained.
- **Discriminator ($D: \mathcal{X} \to (0, 1)$):** A binary classifier ending in a Sigmoid that outputs the probability an input $x$ is real ($D(x) \to 1$) rather than fake ($D(G(z)) \to 0$). Think of $D$ as a **learned, adaptive perceptual loss function** for $G$: instead of rigid pixel-by-pixel differences, it captures structural cues and co-evolves right alongside $G$.

> [!warning] Overloaded Terms to Keep Straight
> - **Latent vector $z$:** In Week 8's autoencoders and VAEs, an encoder infers $z$ from real data via $q_\phi(z \mid x)$. In a standard GAN, there is **no encoder** — $z$ is just raw prior noise (BiGAN restores the inverse mapping in Section 9.4).
> - **Symbol $V$:** Means the attention *Value* matrix in Week 5, the game-theoretic *Value function* $V(D, G)$ here in Week 9, and the *state-value function* $V(s)$ in Week 11 (RL).

## The Minimax Objective & Alternating Training

Put $G$ and $D$ together and you get the classic GAN minimax objective:

$$
\min_{G} \max_{D} V(D, G) = \mathbb{E}_{x \sim p_{\text{data}}(x)}[\log D(x)] + \mathbb{E}_{z \sim p_z(z)}[\log(1 - D(G(z)))]
$$

In plain English, this just sums two log-probability scores: the first rewards $D$ for labeling real images as real ($D(x) \to 1$), and the second sets up the duel — $D$ tries to push fakes toward $0$, while $G$ tries to push those same fakes toward $1$. Since $D(\cdot) \in (0, 1)$, all log terms are non-positive. At the theoretical global **Nash equilibrium**, $G$ matches the real distribution exactly ($p_g = p_{\text{data}}$ everywhere), leaving even an optimal $D$ completely guessing: $D(x) = 0.5$ for every $x$.

Because we cannot solve this analytically for deep networks, training **alternates** two minibatch updates:
1. **Update $D$ (freeze $G$):** Feed real $x$ and frozen fakes $G(z)$ to $D$; take a gradient ascent step on $V(D, G)$ (equivalently minimizing binary cross-entropy $-V(D, G)$).
2. **Update $G$ (freeze $D$):** Sample fresh $z$, pass $G(z)$ through frozen $D$, and backpropagate gradients *through* $D$ into $G$ to update only $G$'s weights by minimizing $V(D, G)$.

---

# 9.2 Why Vanilla GANs Break — and How WGAN Fixes Them

On paper, alternating gradient descent–ascent sounds elegant. In practice, vanilla GANs stall, collapse, or spin in circles. Understanding *why* is one of the highest-yield exam topics this week.

## Three Core Failure Modes

### 1. Vanishing Gradients ("The Perfection Trap")

In supervised learning, a great classifier is great news. In a vanilla GAN, an overly accurate $D$ early in training **kills learning**. When fakes look terrible and $D(G(z)) = p \approx 0$, the minimax fake-term logit derivative is simply $-p$ (so at $p = 0.0001$, the gradient is $-0.0001 \approx 0$), starving $G$ of feedback.

A quick engineering patch is the **non-saturating Generator loss**: instead of minimizing $\log(1 - D(G(z)))$, minimize $-\log D(G(z))$, whose logit slope is $-(1 - p) = -0.9999$ at $p = 0.0001$. Even so, that does not fix the deeper geometric flaw! Plugging the optimal Discriminator $D^*$ into $V(D, G)$ proves that vanilla GANs are secretly minimizing the **Jensen–Shannon (JS) divergence** $D_{\text{JS}}(P_r \| P_g)$ between real data $P_r$ and fakes $P_g$.

Here is the geometric trap: in high-dimensional spaces (like $\mathbb{R}^{12288}$ for $64 \times 64 \times 3$ RGB images), $P_r$ and $P_g$ live on low-dimensional manifolds with **disjoint supports** — they basically never overlap. Take two 1D point masses, $\delta_0$ and $\delta_\theta$: whenever $\theta \neq 0$, $D_{\text{JS}} = \log 2$ identically, and only jumps to $0$ at $\theta = 0$. A flat plateau gives **zero derivative everywhere** for $\theta \neq 0$, guaranteeing vanishing gradients no matter whether the fake is miles away or almost touching reality.

### 2. Mode Collapse

In PyTorch, "mode" means `.train()` vs. `.eval()`; in generative modeling, a **mode** is a distinct cluster or peak of probability mass (like each of the 10 MNIST digits or different handwriting styles). **Mode collapse** happens when $G$ discovers one or two outputs that exploit blind spots in the current snapshot of $D$ and maps *all* noise vectors $z$ to them, ignoring the rest of the dataset. When $D$ catches up, $G$ jumps to a different single mode and chases its tail forever. Empirically, vanilla GANs can drop up to **72%** of data modes, whereas likelihood-based VAEs penalize missing modes.

### 3. Training Instability and Oscillations

Because every step for $G$ warps $D$'s loss landscape and vice versa, simultaneous gradient descent–ascent does not roll down a fixed surface. Even a toy bilinear game $\min_x \max_y xy$ with unique Nash equilibrium $(0, 0)$ updates in perpendicular steps $(-y, +x)$, causing the parameters to **orbit $(0, 0)$ in closed circles** instead of ever settling.

## Stabilization Toolkit

Before jumping to WGAN, practitioners developed several targeted patches:

| Failure Mode | Underlying Root Cause | Key Stabilization Remedies |
| :--- | :--- | :--- |
| **Vanishing Gradients** | Overly strong $D$ ($D(G(z)) \to 0$); JS divergence saturates to constant $\log 2$ on disjoint supports | Wasserstein loss (WGAN / WGAN-GP), input noise injection, spectral normalization |
| **Mode Collapse** | $G$ exploits narrow blind spots in a static snapshot of $D$ instead of covering full data diversity | Unrolled GANs, minibatch discrimination, spectral normalization, Wasserstein loss |
| **Oscillations & Instability** | Coupled, non-stationary minimax surfaces shifting every alternating step | Spectral normalization, input noise injection, unrolled GANs, WGAN-GP |

Here is how each helper works in one line: **Unrolled GANs** differentiate $G$ through $k$ simulated future steps of $D$ so collapsing gets penalized ahead of time; **Minibatch Discrimination** adds a cross-sample similarity layer so $D$ spots duplicate-looking batches; **Input Noise Injection** adds small Gaussian noise to $D$'s inputs to blur disjoint manifolds into overlap (caveat: too much noise ruins gradient quality); and **Spectral Normalization** divides each layer matrix $W$ in $D$ by its largest singular value $\sigma_{\max}(W)$, capping its Lipschitz stretch factor at $1$.

## Wasserstein GAN (WGAN) & Gradient Penalty (WGAN-GP)

Once you see that JS divergence only checks *overlap* instead of *distance*, the fix feels obvious: switch to a metric that actually measures how far apart two distributions are. **Earth Mover's Distance (EMD)**, or **Wasserstein-1 distance** $W(P_r, P_g)$, measures the minimum expected cost to transport probability mass from $P_g$ to reshape it into $P_r$. On our 1D point masses $\delta_0$ and $\delta_\theta$, $W = |\theta|$ — continuous everywhere with constant slope $\pm 1$ for $\theta \neq 0$! That buys us three wins: continuous gradients even on disjoint supports, non-saturating signals far from convergence, and a **loss curve that actually correlates with sample quality**.

Computing the exact optimal transport plan over all couplings is intractable in pixel space, so **Kantorovich–Rubinstein duality** flips the problem into maximizing $\mathbb{E}_{P_r}[f(x)] - \mathbb{E}_{P_g}[f(\tilde{x})]$ over all **$1$-Lipschitz** functions $f$ (meaning $|f(x_1) - f(x_2)| \le \|x_1 - x_2\|$). Without that slope cap, $f$ would just shoot to $+\infty$ on real data and $-\infty$ on fakes. Notice a crucial naming shift here: WGAN drops the final Sigmoid layer, turning the bounded probability **Discriminator** into an unbounded scalar **Critic** ($D(x) \in (-\infty, +\infty)$) that estimates $f(x)$.

Early WGAN enforced $1$-Lipschitzness with **weight clipping** (clamping weights into $[-c, c]$, e.g., $[-0.01, 0.01]$), which shoved weights to the $\pm c$ boundaries, choked network capacity, and risked vanishing or exploding gradients. **WGAN-GP** solves this cleanly using the fact that an optimal $1$-Lipschitz Critic has unit gradient norm along straight lines between real samples $x$ and fake samples $\tilde{x}$:

$$
\mathcal{L}_{\text{WGAN-GP}} = \underbrace{\mathbb{E}_{\tilde{x} \sim P_g}[D(\tilde{x})] - \mathbb{E}_{x \sim P_r}[D(x)]}_{\text{Wasserstein Critic Loss}} + \underbrace{\lambda \, \mathbb{E}_{\hat{x} \sim P_{\hat{x}}}\!\left[\left(\|\nabla_{\hat{x}} D(\hat{x})\|_2 - 1\right)^2\right]}_{\text{Gradient Penalty}}
$$

In plain English, this tells the Critic to score real images higher than fake ones while softly penalizing any deviation from a gradient norm of $1$ on random straight-line blends $\hat{x} = \epsilon x + (1 - \epsilon)\tilde{x}$ (with $\epsilon \sim \mathcal{U}(0, 1)$ and typically $\lambda = 10$). Notice the exam detail: the gradient is taken with respect to the **interpolated input $\hat{x}$**, *not* the network weights.

---

# 9.3 Scaling Up and Steering GANs: Four Canonical Architectures

Now that we can stabilize training mathematically, a new headache shows up: early dense MLP GANs flatten images, throw away 2D spatial structure, and still only spit out random, uncontrollable samples. Four classic architectures solve scaling, control, unpaired translation, and interpretability one step at a time.

## DCGAN: Making Convolutions Stable

**Deep Convolutional GANs (DCGANs)** replaced fragile dense stacks with four enduring architectural rules:
1. **Strided & Transposed Convolutions (No Pooling):** Use learned strided convolutions to downsample in $D$ and **transposed convolutions** to upsample in $G$. Watch the wording: people often say "deconvolution," which is a misnomer — transposed convolution is *not* an algebraic inverse, just a learnable upsampler (and if kernel size is not divisible by stride, uneven overlap causes **checkerboard artifacts**).
2. **No Fully Connected Hidden Layers:** Keep 2D spatial hierarchies intact end to end.
3. **Batch Normalization in Both Networks:** Stabilizes intermediate activations and gradient flow.
4. **Standardized Activations:** **ReLU** inside $G$ with **Tanh** at the output (bounding pixels to $[-1, 1]$), and **LeakyReLU** (typically slope $0.2$) throughout $D$ to avoid dead neurons and keep backward gradients flowing to $G$.

In the classic DCGAN spatial pipeline, $G$ projects a $100$-dim noise vector $z$ into a small spatial tensor and runs four transposed convolutions ($8 \times 8 \to 16 \times 16 \to 32 \times 32 \to 64 \times 64$) while halving channels to output a $64 \times 64 \times 3$ image. $D$ mirrors that path in reverse with four strided convolutions down to a single real/fake score.

## cGAN: Telling the Generator *What* to Draw

Unconditional DCGANs roll the dice blindly. **Conditional GANs (cGANs)** hand both networks an auxiliary condition $y$ — a class label, attribute vector, or source image — writing $G(z \mid y)$ and $D(x \mid y)$. Conditioning **$D$ alongside $G$ is mandatory**: if $D$ were blind to $y$, $G$ could ignore your requested class and still fool $D$ with any realistic image. With $y$ fused into both (concatenated with $z$ in $G$, and attached as an extra spatial channel in $D$), $D$ runs a **two-part audit**: *"Is this realistic, AND does it actually match $y$?"* This simple idea powers **BigGAN** (high-res class-conditional generation) and **Pix2Pix** (**paired** image-to-image translation, such as satellite photos to street maps).

## CycleGAN: Translating Without Paired Data

Pix2Pix hits a wall whenever exact pixel-aligned pairs $(x_i, y_i)$ are impossible to collect — nobody has photographs of the exact same horse standing in the exact same pose painted as a zebra. **CycleGAN** works with **unpaired** sets $X$ and $Y$ using two symmetric generators ($G: X \to Y$ and $F: Y \to X$) and two discriminators ($D_Y$ for domain $Y$, $D_X$ for domain $X$).

Adversarial loss alone fails here because $G$ could turn every horse into the same single convincing zebra and throw away the pose. **Cycle consistency** closes that loophole by demanding round-trip fidelity — $F(G(x)) \approx x$ (forward) and $G(F(y)) \approx y$ (backward) — enforced with a bidirectional $L_1$ reconstruction loss:

$$
\mathcal{L}_{\text{cyc}}(G, F) = \mathbb{E}_{x \sim p_{\text{data}}(x)}\big[\|F(G(x)) - x\|_1\big] + \mathbb{E}_{y \sim p_{\text{data}}(y)}\big[\|G(F(y)) - y\|_1\big]
$$

In plain English, if you translate a horse to a zebra and back to a horse, you should get the original horse back. Using **$L_1$** instead of $L_2$ (MSE) keeps those round-trip reconstructions sharper, forcing the translators to preserve structure while swapping only style.

## InfoGAN: Unsupervised Disentangled Controls

What if you have *neither* labels $y$ (cGAN) *nor* separated domain folders (CycleGAN), yet you still want interpretable sliders — like digit rotation or stroke thickness? **InfoGAN** splits the Generator's input into incompressible random noise $z$ (unstructured variation) and a **structured latent code $c$** (interpretable semantic factors). To stop $G$ from ignoring $c$, it subtracts $\lambda \, I(c; G(z, c))$ from the minimax objective $V(D, G)$: since $G$ minimizes the overall objective, it tries to **maximize mutual information** between $c$ and the generated image (unlike Pearson correlation, mutual information captures *nonlinear* dependence too). Computing the exact posterior $P(c \mid x)$ is intractable, so InfoGAN attaches an **auxiliary network $Q$** — sharing early convolutional layers with $D$ — to output $Q(c \mid G(z, c))$ and maximize a tractable variational lower bound.

| Architecture | Core Problem Addressed | Key Structural / Objective Innovation | Primary Use Case |
| :--- | :--- | :--- | :--- |
| **DCGAN** | Unstable, dense MLP GANs | Strided/transposed convs, no FC hidden layers, BatchNorm, ReLU/Tanh ($G$) & LeakyReLU ($D$) | Stable unconditional image synthesis |
| **cGAN** | No control over output class/content | Feeds condition $y$ into *both* $G(z \mid y)$ and $D(x \mid y)$ | Class-targeted synthesis; basis for BigGAN & Pix2Pix |
| **CycleGAN** | Paired translation data is unavailable | Dual $(G, F)$ & $(D_X, D_Y)$ with bidirectional $L_1$ cycle consistency | Unpaired domain translation (e.g., horse $\leftrightarrow$ zebra) |
| **InfoGAN** | Entangled, black-box latent vector $z$ | Splits input into $(z, c)$; maximizes $I(c; G(z, c))$ via shared auxiliary decoder $Q$ | Unsupervised disentangled semantic factors |

---

# 9.4 Restoring the Encoder: BiGAN & Module Synthesis

Every architecture so far still has one glaring asymmetry compared with VAEs: it only runs **forward** ($z \mapsto G(z)$). Hand a standard GAN a real photograph $x$, and it has no inverse encoder to map $x$ back to a latent code $z$ — blocking unsupervised feature extraction, latent nearest-neighbor retrieval, and editing real images.

## Bidirectional GANs (BiGAN)

**BiGAN** fixes that by coordinating **three networks** without needing a single class label: a Generator $G(z)$, an **Encoder $E(x)$**, and a **Joint Discriminator $D$** that never looks at an image or latent vector alone. Instead, $D$ grades **joint data–latent pairs**: real images paired with their encoded latents $(x, E(x))$ versus generated images paired with their source seeds $(G(z), z)$.

```mermaid
flowchart LR
    X["Real Data (x)"] --> E["Encoder E"]
    E --> T1["Encoder Tuple: (x, E(x))"]
    Z["Prior Noise (z)"] --> G["Generator G"]
    G --> T2["Generator Tuple: (G(z), z)"]
    T1 --> D["Joint Discriminator D"]
    T2 --> D
```

Even though $E$ never directly sees $G(z)$ and $G$ never directly sees $E(x)$, competing against $D$ forces the joint distributions of $(x, E(x))$ and $(G(z), z)$ to match identically. Here is the neat proof sketch: if $G(z_0) = x_0$ but $E(x_0) = z_1 \neq z_0$, then the Generator puts probability mass at $(x_0, z_0)$ while the Encoder puts it at $(x_0, z_1)$, handing $D$ an easy win. So at **Nash equilibrium**, $E$ and $G$ are forced to become **functional inverses** almost everywhere — $E(G(z)) \approx z$ and $G(E(x)) \approx x$ — with **no pixel-wise reconstruction loss**.

## What BiGAN Unlocks

Because BiGAN makes no domain-specific assumptions (like 2D image grids), the learned encoder $E(x)$ transfers across modalities for **classification** (competitive with self-supervised benchmarks), **retrieval**, attribute editing, and **smooth latent interpolation** between real images via $G((1 - \alpha)E(x_1) + \alpha E(x_2))$.

Even cooler is **unsupervised anomaly detection**. Train BiGAN *only* on normal data, then score new inputs by round-trip reconstruction error $\|x - G(E(x))\|$. Normal samples live on the learned manifold and reconstruct cleanly (low error); out-of-distribution anomalies get snapped by $E$ to the nearest normal code and decoded into a normal lookalike, producing a **high reconstruction error**. This *Efficient GAN-Based Anomaly Detection* setup has been validated without labeled anomalies on both **MRI medical imaging** and **network intrusion detection** datasets.

## The Whole GAN Evolution at a Glance

| GAN Family | Limitation It Fixed | Defining Mechanism / Objective | Headline Strengths & Use Cases |
| :--- | :--- | :--- | :--- |
| **Vanilla GAN** | Explicit density & blurry pixel losses | Two-player minimax game with BCE loss | Foundational analysis-by-synthesis framework |
| **WGAN / WGAN-GP** | JS saturation, vanishing grads, mode collapse | Earth Mover's Distance + $1$-Lipschitz Critic + GP ($\lambda = 10$) | Smooth gradients & reliable loss-quality curve |
| **DCGAN** | Unstable dense MLP generation | Strided/transposed convs, no FC hidden, BatchNorm, ReLU/Tanh/LeakyReLU | Sharp, scalable convolutional synthesis |
| **cGAN** | Random, unsteerable sampling | Condition $y$ injected into both $G$ and $D$ | Class-targeted synthesis; BigGAN & Pix2Pix base |
| **CycleGAN** | Scarcity of paired cross-domain data | Dual $(G, F)$, $(D_X, D_Y)$ + $L_1$ cycle consistency | Unpaired translation (horse $\leftrightarrow$ zebra) |
| **InfoGAN** | Entangled black-box latent $z$ | Split $(z, c)$ + mutual info via shared $Q$ | Unsupervised semantic factor discovery |
| **BiGAN** | One-way generation (no encoder) | Encoder $E$ + Joint $D$ on $(x, E(x))$ vs. $(G(z), z)$ | Feature learning, retrieval, anomaly detection |

---

# 9.5 Lab Walkthrough: Conditional DCGAN (cDCGAN) on MNIST

The Week 9 lab (`Module_9_EL_.ipynb`) combines DCGAN's convolutional blueprint with cGAN conditioning (Mirza & Osindero, 2014) on the exact same $28 \times 28$ MNIST `DataLoader` (`batch_size=128`) from Week 8's VAE lab, so you can compare VAEs and GANs head-to-head.

## Pipeline & Architecture Highlights

- **Matching Scale (`[-1, 1]`):** `Normalize((0.5,), (0.5,))` rescales MNIST pixels from $[0, 1]$ to $[-1, 1]$ so real images match the Generator's final `Tanh` activation range.
- **`ConditionalGenerator`:** Embeds integer class labels with `nn.Embedding(10, 10)`, reshapes to $(B, 10, 1, 1)$, and concatenates with noise $z$ ($100$-dim) to form $(B, 110, 1, 1)$. Four `ConvTranspose2d` layers upsample $1 \to 4 \to 7 \to 14 \to 28$ (`bias=False` before `BatchNorm2d`, `ReLU` inside, `Tanh` with no BatchNorm at the end; the final two layers use $k=4, s=2, p=1$ so stride divides kernel size and avoids checkerboards).
- **`ConditionalDiscriminator`:** Maps each label via `nn.Embedding(10, 28 * 28)` into a full $1 \times 28 \times 28$ spatial channel and stacks it onto the image to form a 2-channel input. Two strided `Conv2d` layers with `LeakyReLU(0.2)` (skipping BatchNorm on layer 1) downsample $28 \to 14 \to 7$, ending with a $7 \times 7$ conv + `Sigmoid` outputting a single probability.

## Training Trickery & Observed Results

Four small PyTorch details tie the lab straight back to theory:
1. **`nn.BCELoss()` equals $-V(D, G)$:** Summing BCE on real ($t=1$) and fake ($t=0$) batches turns minimizing `lossD` into maximizing $V(D, G)$.
2. **`.detach()` during $D$'s step:** Passing `fake_imgs.detach()` stops $D$'s gradients from updating `netG`.
3. **Non-saturating Generator loss:** Feeding un-detached `fake_imgs` with `real_targets` ($t=1$) computes $-\log D(G(z \mid y) \mid y)$, routing gradients through `netD` while only stepping `optG`.
4. **Calmer Adam settings:** `lr=0.0002` and `betas=(0.5, 0.999)` (lowering $\beta_1$ from $0.9$ to $0.5$) curb momentum overshoot on oscillating minimax surfaces.

Over **2 CPU epochs** (`PyTorch 2.11.0+cpu`), losses stayed steady with no collapse: **Epoch 1** `Loss D = 1.1197`, `Loss G = 0.7335`; **Epoch 2** `Loss D = 1.1137`, `Loss G = 0.7527`. Compare those to the theoretical Nash equilibrium ($D = 0.5$): `Loss D` $= \log 4 \approx 1.3863$ and `Loss G` $= \log 2 \approx 0.6931$ — balanced dynamics, though more epochs (e.g., $5\text{--}10+$) are needed for crisp digits. At inference, the script switches to `netG.eval()` and `torch.no_grad()`, pins `labels` to `target_class=7` while varying $z$, and denormalizes `(fake_imgs + 1) / 2.0` back to $[0, 1]$.

> [!summary] Bridge to Week 10 (Diffusion Models)
> GANs beat VAEs on single-pass sharpness, yet adversarial minimax training stays fragile and prone to mode collapse. **Week 10 (Diffusion Models)** resolves that trade-off by dropping the two-player game entirely for a single regression objective that reverses gradual Gaussian noise corruption step by step.

---

# Exam Cheat Sheet: Key Points to Write

## Key Terms & Plain-English Meanings

| Term | Plain-English Meaning |
| :--- | :--- |
| **Zero-Sum Game / Saddle Point** | Two-player game where $u_A + u_B = 0$; equilibrium is a max along one axis and min along the other |
| **Nash Equilibrium** | State of zero regret where neither player improves by unilaterally changing strategy ($D(x)=0.5$, $p_g=p_{\text{data}}$) |
| **JS Divergence ($D_{\text{JS}}$)** | Overlap-based divergence minimized by vanilla GANs; stuck at constant $\log 2$ on disjoint manifolds |
| **Mode Collapse** | $G$ maps diverse $z$ to a few outputs exploiting $D$'s blind spots (can drop up to $72\%$ of modes) |
| **Earth Mover's Distance (EMD)** | Wasserstein-1 minimum transport cost between $P_g$ and $P_r$; smooth gradients even on disjoint supports |
| **Critic vs. Discriminator** | Vanilla $D$ outputs bounded Sigmoid probability $(0,1)$; WGAN Critic drops Sigmoid for unbounded score $(-\infty, +\infty)$ |
| **$1$-Lipschitz Constraint** | Slope cap ($\lvert f(x_1) - f(x_2)\rvert \le \|x_1 - x_2\|$) keeping the WGAN Critic finite on disjoint supports |
| **WGAN-GP ($\lambda = 10$)** | Replaces brittle weight clipping with a penalty forcing Critic gradient norm $\approx 1$ on straight-line blends $\hat{x}$ |
| **Spectral Normalization** | Divides each weight matrix $W$ by $\sigma_{\max}(W)$ to cap a layer's Lipschitz constant at $1$ |
| **Cycle Consistency ($L_1$)** | Round-trip rule ($F(G(x))\approx x$, $G(F(y))\approx y$) preventing content loss in unpaired CycleGAN translation |
| **Mutual Information $I(c; G(z,c))$** | Measures linear *or nonlinear* dependence between InfoGAN code $c$ and output, maximized via shared head $Q$ |
| **BiGAN Joint Discriminator** | Grades tuples $(x, E(x))$ vs. $(G(z), z)$, forcing $E \approx G^{-1}$ without pixel-wise reconstruction loss |

## If Asked in the Exam

1. **Why compare GANs to VAEs (and bridge to Diffusion)?** Contrast VAEs' tractable ELBO + smooth latent space + MSE blur against GANs' sharp single-pass synthesis + adaptive learned loss ($D$) + missing encoder/instability/mode collapse — and note Diffusion's single regression objective.
2. **Explain why vanilla GANs suffer vanishing gradients.** Walk from the "Perfection Trap" ($D(G(z)) \to 0 \implies -p \approx 0$) through the non-saturating fix ($-\log D(G(z))$), then hit the deeper point: optimal $D^*$ turns minimax into $D_{\text{JS}}$, which is flat ($\log 2$) with zero derivative on disjoint high-dimensional manifolds.
3. **Why is WGAN-GP better than vanilla GAN and original WGAN?** Explain EMD's continuous transport cost on disjoint supports → Kantorovich–Rubinstein duality yielding the unbounded $1$-Lipschitz Critic → why weight clipping clusters weights at $\pm c$ → how WGAN-GP enforces unit gradient norm on interpolated inputs $\hat{x}$ ($\lambda = 10$).
4. **Pick the right GAN variant for a scenario.** Unstable dense image generation → **DCGAN**; class-targeted or paired translation → **cGAN** (BigGAN / Pix2Pix); unpaired domain transfer → **CycleGAN** ($L_1$ cycle consistency); unsupervised disentangled sliders → **InfoGAN** ($z, c$ + $Q$); encoding real images or anomaly detection → **BiGAN** ($\|x - G(E(x))\|$).
5. **Trace the cDCGAN PyTorch loop.** Mention $[-1, 1]$ normalization matching `Tanh`, label embeddings fused into *both* $G$ (vector concat) and $D$ (spatial channel), `fake_imgs.detach()`, non-saturating `real_targets` for $G$, Adam `lr=0.0002` with $\beta_1 = 0.5$, and Nash equilibrium benchmark losses ($\log 4 \approx 1.3863$ for $D$, $\log 2 \approx 0.6931$ for $G$).

## Common Traps to Avoid

- **Conditioning only $G$ in a cGAN:** Fails completely — $D$ *must* also receive $y$, otherwise $G$ ignores the label and still fools $D$ with realistic samples from any class.
- **Saying WGAN-GP penalizes weight gradients:** Wrong! The gradient penalty differentiates the Critic output with respect to the **interpolated input image $\hat{x}$**, *not* the network parameters.
- **Confusing "deconvolution" with transposed convolution:** Transposed convolution is *not* an algebraic inverse — it is a learnable upsampler (and mismatched kernel/stride causes checkerboard artifacts).
- **Mixing up overloaded terms:** Standard GAN $z$ is pure prior noise (no encoder), not VAE's inferred latent; $V(D, G)$ is game-theoretic value (not attention $V$ or RL $V(s)$); "mode" in mode collapse is a distribution peak (not `.train()`/`.eval()`).
