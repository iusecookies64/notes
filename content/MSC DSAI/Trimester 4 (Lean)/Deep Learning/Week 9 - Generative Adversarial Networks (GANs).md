> [!info] Beginner-Friendly Lean Notes
> **What This Week Answers:** How can we make an AI generate razor-sharp synthetic data (instead of blurry averages) by pitting two neural networks against each other in a game—and how do we stop that game from collapsing?
> **Read Time:** ~9–10 min | **Full Detailed Notes:** [Open Original Note](<../../Trimester 4/Deep Learning/Week 9 - Generative Adversarial Networks (GANs).md>)

# The Big Picture: Teaching AI by Setting Up a Forger-vs.-Detective Game

In Week 8, **VAEs** (Variational Autoencoders) trained calmly and gave us smooth maps of data, yet their pixel-by-pixel error formulas averaged uncertain details together—making images look **blurry**. **GANs** (Generative Adversarial Networks) throw away pixel-averaging formulas completely! Instead, they set up a competitive two-player game:
- A **Generator ($G$)** acts like an art forger trying to paint convincing fakes from random noise.
- A **Discriminator ($D$)** acts like an art detective trying to tell genuine paintings apart from $G$'s fakes.

Because a blurry fake is instantly busted by the detective, the forger is forced to learn crisp, lifelike details. Week 9 walks through the **game-theory rules and training loop** (`9.1`) → **why basic GANs break and how Wasserstein GANs fix them** (`9.2`) → **four famous upgraded GAN designs** (`9.3`) → **adding a reverse encoder with BiGAN** (`9.4`) → **building a digit-making cDCGAN in PyTorch** (`9.5`).

---

# 9.1 Game Theory Foundations & How Vanilla GANs Train

Normal neural networks minimize one fixed error score—like hiking down into a valley. A GAN trains **two competing networks at once**, so we borrow four ideas from **game theory** (the math of strategic competition where your score depends on your rival's move too):

1. **Two-Player Zero-Sum Game:** One player's gain is the other player's exact loss ($u_A(a, b) + u_B(a, b) = 0$). One shared scoreboard $u(a, b)$ suffices: Player $A$ tries to maximize it while Player $B$ tries to minimize it.
2. **Maximin vs. Minimax:** Assuming both players are smart (**rational**), Player $A$ picks the safest guaranteed floor (**maximin**: $\max_a \min_b u(a, b)$) while Player $B$ pushes down $A$'s ceiling (**minimax**: $\min_b \max_a u(a, b)$).
3. **Von Neumann's Minimax Theorem:** In games like Rock–Paper–Scissors, a fixed (**pure**) move loses—there is no single deterministic balance point. Once you allow randomized (**mixed**) strategies, von Neumann proved that maximin equals minimax at a shared **Value of the Game** ($v$) sitting at a **saddle point** (a peak along one player's direction and a valley along the other's!).
4. **Nash Equilibrium:** A self-enforcing balance $(a^*, b^*)$ where **neither player can improve by changing alone** (zero regret). That saddle point—not a simple bowl-bottom minimum—is what GANs aim for!

## The Two Players: Analysis by Synthesis

Instead of predicting a label $P(y \mid x)$ (**discriminative**), GANs follow **analysis by synthesis** (learning the true data distribution $p_{\text{data}}(x)$ by trying to generate realistic samples directly, without an explicit probability formula):

- **Generator ($G$):** Takes random noise $z \sim p_z(z)$ (like a Gaussian or uniform vector) and transforms it into a fake sample $G(z)$ in **one fast forward pass**. Unlike normalizing flows, $G$ needs **no invertibility** (any neural layers work!).
  - *Watch out for overloaded term **$z$**:* In Week 8 VAEs, an encoder creates $z$ from a real image $x$. In a vanilla GAN, there is **no encoder**—$z$ is pure random starting noise! (BiGAN fixes this in `9.4`.)
- **Discriminator ($D$):** A binary classifier ending in a **Sigmoid** (squashes output into a $(0, 1)$ probability: $1$ = real, $0$ = fake). Think of $D$ as a **smart, adaptive teacher** that judges whole-picture realism instead of rigid pixel-by-pixel error!

## The Minimax Scoreboard & Alternating Loop

*(Term check: **$V$** meant the Value matrix in Week 5 Attention, means the **game Value function $V(D, G)$** here, and will mean **state value $V(s)$** in Week 11 RL!)*

$$
\min_{G} \max_{D} V(D, G) = \mathbb{E}_{x \sim p_{\text{data}}(x)}[\log D(x)] + \mathbb{E}_{z \sim p_z(z)}[\log(1 - D(G(z)))]
$$

In plain English, each side pulls on this formula from opposite ends:
- **Real-data term ($\log D(x)$):** Only involves $D$. Maximizing it teaches $D$ to score real images close to $1$.
- **Fake-data term ($\log(1 - D(G(z)))$):** $D$ maximizes it by scoring fakes close to $0$; $G$ minimizes it by fooling $D$ into scoring fakes close to $1$.
- **At perfect Nash equilibrium:** Fake data matches real data ($p_g = p_{\text{data}}$), so even the best detective is reduced to a pure coin flip: **$D(x) = 0.5$ everywhere**!

**How training actually runs (alternating 2-step loop):**
1. **Train $D$ (freeze $G$):** Feed real images + fake $G(z)$ images; update only $D$'s weights to tell them apart (minimizing binary cross-entropy $-V$).
2. **Train $G$ (freeze $D$):** Feed fresh fakes $G(z)$ into frozen $D$; send error signals *backward through $D$* into $G$ and update only $G$'s weights to fool $D$ better.

---

# 9.2 Why Vanilla GANs Break — and How Wasserstein GANs Fix Them

In real life, that alternating loop is notoriously fragile. Three classic headaches ruin vanilla GANs:

1. **Vanishing Gradients ("The Perfection Trap"):** Early in training, $G$'s fakes look terrible, so $D$ instantly scores $p = D(G(z)) \approx 0$. Look at the slope of $G$'s minimax loss with respect to $D$'s pre-Sigmoid score $s$:
   $$
   \frac{d}{ds}\log(1 - \sigma(s)) = -\sigma(s) = -p
   $$
   When $p = 0.0001$, the slope is $-0.0001 \approx 0$—$G$ gets almost **zero learning signal**!
   *(Quick practical patch: switch $G$ to minimizing **$-\log D(G(z))$**—the **non-saturating loss**, whose slope is $-(1-p) = -0.9999$!)*
   **The deeper geometry bug:** With an optimal $D^*$, vanilla GAN minimizes **JS divergence** (Jensen–Shannon divergence — an overlap score between real distribution $P_r$ and fake distribution $P_g$). In high-dimensional pixel space, $P_r$ and $P_g$ sit on thin surfaces that barely touch (**disjoint supports**). Like two separate spikes at $0$ and $\theta$, $D_{\text{JS}}$ stays flat at $\log 2$ whenever $\theta \neq 0$ (whether $\theta = 10$ or $\theta = 0.001$!)—giving **zero slope** pointing toward real data!
2. **Mode Collapse:** A **mode** is a natural cluster in data (e.g., each digit $0\text{--}9$—not PyTorch's `.train()/.eval()` mode!). $G$ discovers one lucky blind spot in $D$ and outputs only that one digit over and over, ignoring all other variety. Vanilla GANs can drop up to **72%** of data modes!
3. **Oscillations & Instability:** Because updating $G$ changes $D$'s target (and vice versa), simultaneous gradient updates can circle forever without converging—just like $\min_x \max_y \, xy$ orbiting $(0,0)$ in closed loops!

> [!warning] The Perfection Trap
> In regular classification, a 99.9% accurate model is great. In a vanilla GAN, a **too-accurate Discriminator destroys training** because saturated logs and flat JS divergence kill $G$'s gradients!

## Five Practical Stabilization Fixes

| Failure Mode | Root Cause | Stabilization Remedies |
| :--- | :--- | :--- |
| **Vanishing Gradients** | Overly strong $D$ ($p \to 0$); flat JS divergence on non-overlapping data surfaces | **Wasserstein loss (WGAN / WGAN-GP)**, **input noise injection**, **spectral normalization** |
| **Mode Collapse** | $G$ exploits narrow blind spots in one frozen snapshot of $D$ | **Unrolled GANs**, **minibatch discrimination**, **spectral normalization**, **Wasserstein loss** |
| **Oscillations** | Shifting two-player surface at every alternating step | **Spectral normalization**, **input noise injection**, **unrolled GANs**, **WGAN-GP** |

*Quick plain-English look at the non-WGAN helpers:*
- **Unrolled GANs:** $G$ looks $k$ simulated steps ahead to see how $D$ would counter-attack, stopping cheap mode-collapse tricks.
- **Minibatch Discrimination:** Adds a layer inside $D$ that compares samples *across a whole batch*, catching $G$ when all fakes look identical.
- **Input Noise Injection:** Adds light Gaussian fuzz to images entering $D$ so real and fake surfaces overlap (too much fuzz hurts gradient quality!).
- **Spectral Normalization:** Divides every weight matrix $W$ in $D$ by its largest stretch factor $\sigma_{\max}(W)$, capping its slope at $1$ so $D$ never overpowers $G$.

## Wasserstein GAN (WGAN) & Gradient Penalty (WGAN-GP)

Instead of checking overlap (JS divergence), **WGAN** measures the **Earth Mover's Distance (EMD / Wasserstein-1)**—think of the minimum work needed to shovel a pile of fake dirt ($P_g$) into the exact shape of the real pile ($P_r$):
$$
W(P_r, P_g) = \inf_{\gamma \in \Pi(P_r, P_g)} \mathbb{E}_{(x, y) \sim \gamma}\big[\|x - y\|\big]
$$
For two separated 1D spikes at $0$ and $\theta$, $W = |\theta|$! Even when they don't touch, EMD stays **continuous**, gives a steady **slope of $\pm 1$**, and its loss value meaningfully tracks visual quality as it shrinks toward $0$.

Because checking every possible dirt-shoveling plan $\gamma$ is impossible in pixel space, **Kantorovich–Rubinstein duality** converts EMD into maximizing the score gap between real and fake data using a smooth **$1$-Lipschitz** function $f$ (meaning its slope never exceeds $1$: $|f(x_1) - f(x_2)| \le \|x_1 - x_2\|$, so scores cannot explode to $\pm\infty$):
$$
W(P_r, P_g) = \sup_{\|f\|_L \le 1} \Big(\mathbb{E}_{x \sim P_r}[f(x)] - \mathbb{E}_{\tilde{x} \sim P_g}[f(\tilde{x})]\Big)
$$

> [!note] Terminology Shift: Discriminator $\to$ Critic
> A vanilla GAN **Discriminator** ends in a Sigmoid and outputs a bounded probability in $(0, 1)$. A WGAN **Critic** **removes the Sigmoid completely** and outputs an **unbounded real-number score** in $(-\infty, +\infty)$, killing Sigmoid saturation!

**How do we enforce the $1$-Lipschitz slope limit?**
- *Old way (**Weight Clipping**):* Clamp Critic weights into $[-0.01, 0.01]$ after every step. *Problem:* Weights bunch up at the walls, crippling network capacity and causing vanishing or exploding gradients!
- *Modern fix (**WGAN-GP** — Gradient Penalty):* Pick random straight-line blends $\hat{x} = \epsilon x + (1-\epsilon)\tilde{x}$ between real and fake images ($\epsilon \sim \mathcal{U}(0,1)$) and penalize the Critic whenever its **input-gradient** norm strays from $1$ (typically $\lambda = 10$):
  $$
  \mathcal{L}_{\text{WGAN-GP}} = \underbrace{\mathbb{E}_{\tilde{x} \sim P_g}[D(\tilde{x})] - \mathbb{E}_{x \sim P_r}[D(x)]}_{\text{Wasserstein Critic Loss}} + \underbrace{\lambda\,\mathbb{E}_{\hat{x}}\!\left[\left(\|\nabla_{\hat{x}} D(\hat{x})\|_2 - 1\right)^2\right]}_{\text{Gradient Penalty (w.r.t. input } \hat{x}\text{)}}
  $$

---

# 9.3 Four Famous Upgraded GAN Designs

Once training stability was understood, researchers scaled GANs to crisp images and added control:

1. **DCGAN (Deep Convolutional GAN):** Early flat MLPs destroyed 2D image geometry. DCGAN stabilized convolutional image generation with **four architectural rules**:
   - Replace pooling with **strided convolutions** (learned shrinking in $D$) and **transposed convolutions** (learned growing in $G$). *(Careful: people call it "deconvolution," which is misleading—it's not a math inverse! Also, if kernel size isn't divisible by stride, uneven overlap creates **checkerboard artifacts**.)*
   - Remove fully connected hidden layers on top of conv stacks.
   - Apply **Batch Normalization** in both $G$ and $D$.
   - Use **ReLU** + **Tanh** (bounding pixels to $[-1, 1]$) in $G$, and **LeakyReLU** (slope $0.2$) in $D$ to avoid dead neurons.
   - *Classic spatial path:* $100$-dim noise $z \to$ four transposed convs ($8\times 8 \to 16\times 16 \to 32\times 32 \to 64\times 64\times 3$ RGB) in $G$; mirrored by four strided convs in $D$.
2. **cGAN (Conditional GAN):** Vanilla DCGANs generate random classes blindly. A cGAN feeds a control label/condition $y$ into **both** $G(z \mid y)$ and $D(x \mid y)$:
   $$
   \min_G \max_D V(D, G) = \mathbb{E}_{x \sim p_{\text{data}}}[\log D(x \mid y)] + \mathbb{E}_{z \sim p_z}[\log(1 - D(G(z \mid y) \mid y))]
   $$
   *Why condition $D$ too?* If $D$ ignores $y$, $G$ can ignore $y$ and still fool $D$ with any realistic image! Conditioning both forces a **two-part audit**: looks real **AND** matches $y$. This underpins **BigGAN** and **Pix2Pix** (**paired** image-to-image translation, like aligned satellite photos $\to$ street maps).
3. **CycleGAN (Unpaired Translation):** Paired images are often impossible to get (you can't photograph the exact same horse as a zebra!). CycleGAN learns from two **unpaired** folders $X$ and $Y$ using **two generators** ($G: X \to Y$, $F: Y \to X$) and **two discriminators** ($D_Y, D_X$). To stop $G$ from erasing the horse's pose, it adds a **cycle-consistency** round-trip check ($F(G(x)) \approx x$ and $G(F(y)) \approx y$) using sharper **$L_1$** error (instead of blurry $L_2$/MSE):
   $$
   \mathcal{L}_{\text{cyc}}(G, F) = \mathbb{E}_{x}\big[\|F(G(x)) - x\|_1\big] + \mathbb{E}_{y}\big[\|G(F(y)) - y\|_1\big]
   $$
4. **InfoGAN (Unsupervised Disentanglement):** What if you have **no labels** but still want clean control knobs (**disentangled factors** like digit tilt or stroke thickness)? InfoGAN splits input into random noise $z$ + structured code $c$, and adds a bonus for **mutual information** $I(c; G(z, c))$ (measures general linear + nonlinear dependence, unlike Pearson correlation):
   $$
   \min_G \max_D V_I(D, G) = V(D, G) - \lambda\, I\big(c; G(z, c)\big)
   $$
   Because $G$ minimizes $V_I$, the minus sign pushes $G$ to maximize $I$ so $c$ can't be ignored! Since exact $I$ is intractable, a lightweight **auxiliary network $Q$** (sharing early conv layers with $D$) tries to read $c$ back from the generated image.

| Architecture | Core Problem Fixed | Defining Trick | Headline Use Case |
| :--- | :--- | :--- | :--- |
| **DCGAN** | Unstable, bloated MLP image GANs | Strided/transposed convs, no dense hidden layers, BatchNorm, ReLU/Tanh & LeakyReLU | Sharp, scalable image generation |
| **cGAN** | No control over what gets generated | Feeds condition $y$ into **both** $G(z \mid y)$ and $D(x \mid y)$ | Class-targeted synthesis; basis for BigGAN & Pix2Pix |
| **CycleGAN** | No pixel-aligned paired datasets | Dual $(G, F)$ & $(D_X, D_Y)$ + bidirectional $L_1$ cycle consistency | Unpaired domain swaps (horse $\leftrightarrow$ zebra) |
| **InfoGAN** | Tangled, black-box noise $z$ | Splits $(z, c)$ + maximizes mutual information $I(c; G(z,c))$ via helper $Q$ | Unsupervised discovery of interpretable control knobs |

---

# 9.4 Adding a Reverse Map: BiGAN (Bidirectional GAN)

Every GAN above only runs **one way** ($z \to x$). You cannot take a real photo $x$ and ask for its latent code $z$—which blocks feature extraction, search, or editing real photos.

**BiGAN** (Bidirectional GAN) adds a third network—an **Encoder ($E$)** mapping real data $x \mapsto E(x)$—and upgrades $D$ into a **Joint Discriminator** that grades **data–latent pairs** from two paths:
- **Encoder path (real pair):** $(x, E(x))$
- **Generator path (fake pair):** $(G(z), z)$

$$
\min_{G, E} \max_{D} V(D, E, G) = \mathbb{E}_{x \sim p_{\text{data}}}[\log D(x, E(x))] + \mathbb{E}_{z \sim p_z}[\log(1 - D(G(z), z))]
$$

Notice the magic: $E$ never directly sees $G(z)$, and $G$ never directly sees $E(x)$! Yet if $G(z_0) = x_0$ while $E(x_0) = z_1 \neq z_0$, the Joint Discriminator easily separates $(x_0, z_0)$ from $(x_0, z_1)$. Therefore, matching the joint distributions at Nash equilibrium forces **$E \approx G^{-1}$** (functional inverse: $E(G(z)) \approx z$ and $G(E(x)) \approx x$) almost everywhere—without any blurry pixel MSE!

**Two powerful real-world applications:**
1. **Unsupervised feature learning & editing:** Because BiGAN makes no 2D-grid assumptions, $E(x)$ works across data types for downstream classification, nearest-neighbor retrieval, and smooth blending between real images via $G((1-\alpha)E(x_1) + \alpha E(x_2))$.
2. **Unsupervised anomaly detection:** Train BiGAN *only* on normal data, then flag outliers using round-trip error $\|x - G(E(x))\|$. Normal items reconstruct accurately (**low error**); unusual anomalies get pulled onto the nearest "normal" version (**high error**). Validated on **MRI medical scans** and **network intrusion detection** with zero labeled anomalies!

---

# 9.5 PyTorch Lab Snapshot: Conditional DCGAN on MNIST

The Week 9 lab (`Module_9_EL_.ipynb`) combines DCGAN + cGAN to generate chosen $28 \times 28$ MNIST digits (e.g., `target_class=7`):
- **Scale matching:** Real MNIST pixels are scaled to $[-1, 1]$ via `Normalize((0.5,), (0.5,))` to match the Generator's `Tanh()` output range.
- **`ConditionalGenerator`:** Embeds class label via `nn.Embedding(10, 10)`, stacks it with $100$-dim noise $z$ into $110 \times 1 \times 1$, and upsamples through four `ConvTranspose2d` layers ($1 \to 4 \to 7 \to 14 \to 28$; final two use $k=4, s=2, p=1$ so stride divides kernel, curbing checkerboards).
- **`ConditionalDiscriminator`:** Maps each label via `nn.Embedding(10, 784)` into a $1 \times 28 \times 28$ spatial map stacked with the image ($2$ channels), then downsamples via strided `Conv2d` + `LeakyReLU(0.2)` + `Sigmoid()`.
- **Four crucial training tricks:**
  1. `lossD_real + lossD_fake` with `nn.BCELoss()` equals $-V(D, G)$, so minimizing it maximizes $V$.
  2. Call **`fake_imgs.detach()`** while updating $D$ so gradients don't leak into $G$.
  3. Update $G$ with **`real_targets` ($1$)** on un-detached `fake_imgs`—implementing the **non-saturating** loss $-\log D(G(z \mid y) \mid y)$!
  4. Use **Adam with `lr=0.0002`, `betas=(0.5, 0.999)`** (lowering $\beta_1$ from $0.9$ to $0.5$ prevents momentum overshoot on shifting minimax surfaces).
- **Executed 2-epoch CPU check:** `Loss D` ($1.1197 \to 1.1137$) and `Loss G` ($0.7335 \to 0.7527$) stay healthy near theoretical Nash equilibrium ($\log 4 \approx 1.3863$, $\log 2 \approx 0.6931$). At inference, `netG.eval()` + `torch.no_grad()` + `(fake_imgs + 1)/2` generate 10 varied `7`s (more epochs needed for razor-sharp digits).

---

# Quick Exam Cheat Sheet

## Plain-English Word List

| Term | Simple Meaning |
| :--- | :--- |
| **Zero-Sum Game / Nash Equilibrium** | One player's gain = other's exact loss / saddle-point balance where neither player wants to move alone ($D = 0.5$). |
| **Generator ($G$) / Discriminator ($D$)** | Forger turning noise $z$ into fakes in one pass / Detective scoring real ($1$) vs. fake ($0$) as a learned adaptive loss. |
| **Vanishing Gradients (Perfection Trap)** | $D$ gets too accurate ($p \to 0$) and JS divergence goes flat ($\log 2$) on non-overlapping surfaces, starving $G$ of slope. |
| **Mode Collapse** | $G$ repeats only a few safe templates that fool $D$, dropping up to $72\%$ of real data variety. |
| **Earth Mover's Distance (WGAN)** | Minimum transport effort from fake pile $P_g$ to real pile $P_r$; stays smooth even when distributions don't touch. |
| **Critic & $1$-Lipschitz (WGAN-GP)** | Sigmoid-free unbounded scorer whose slope is kept near $1$ via a **gradient penalty** ($\lambda = 10$) on real–fake blends $\hat{x}$. |
| **DCGAN / Transposed Conv** | Stable conv GAN (strided/transposed convs, no dense hidden layers, BatchNorm, ReLU/Tanh & LeakyReLU); watch checkerboards! |
| **cGAN / Pix2Pix** | Feeds condition $y$ into **both** $G$ and $D$ for two-part realism + label audit (paired image translation). |
| **CycleGAN & Cycle Consistency** | Unpaired domain swap ($G, F, D_X, D_Y$) keeping content intact via $L_1$ round-trip check $F(G(x)) \approx x$. |
| **InfoGAN & Auxiliary $Q$** | Unsupervised disentanglement splitting $(z, c)$ and maximizing mutual information $I(c; G(z,c))$ via shared-backbone $Q$. |
| **BiGAN** | Adds Encoder $E$ + Joint Discriminator over $(x, E(x))$ vs. $(G(z), z)$, forcing $E \approx G^{-1}$ for features & anomaly detection. |

## How to Answer Typical Subjective Exam Questions

1. **"Explain the GAN minimax game and Nash equilibrium using game theory."** — Contrast GANs (**analysis by synthesis**, sharp details) with blurry pixel-averaging VAEs. Define zero-sum game, maximin/minimax, von Neumann's theorem (saddle point), and Nash equilibrium. Write $\min_G \max_D V(D, G)$, unpack both log terms, explain the alternating freeze-$G$/freeze-$D$ loop, and note that equilibrium gives $p_g = p_{\text{data}}$ and $D(x) = 0.5$ everywhere.
2. **"Why do vanilla GANs fail, and how does WGAN-GP fix them?"** — Detail the 3 failure modes: **vanishing gradients** (Perfection Trap: slope $-p \to 0$ and flat JS divergence $\log 2$ on disjoint manifolds), **mode collapse** (dropping up to 72% of modes), and **oscillations** ($\min_x \max_y xy$). Show how **EMD** stays continuous ($W = |\theta|$), Kantorovich–Rubinstein duality yields an unbounded $1$-Lipschitz **Critic** (no Sigmoid!), and **WGAN-GP** replaces brittle weight clipping with an input-gradient penalty ($\lambda=10$) on interpolations $\hat{x}$.
3. **"Compare DCGAN, cGAN, CycleGAN, and InfoGAN—what problem does each solve?"** — **DCGAN:** stabilizes conv images (4 rules + checkerboard note). **cGAN:** adds label control $y$ to *both* $G$ and $D$ (two-part audit; underpins BigGAN/Pix2Pix). **CycleGAN:** eliminates paired datasets via dual $(G, F)$, $(D_X, D_Y)$, and $L_1$ cycle consistency ($F(G(x)) \approx x$). **InfoGAN:** discovers unsupervised disentangled factors $(z, c)$ by maximizing $I(c; G(z, c))$ via auxiliary network $Q$.
4. **"How does BiGAN learn an inverse encoder without pixel MSE, and where is it used?"** — Standard GANs only map $z \to x$. BiGAN adds $E(x)$ and trains a Joint Discriminator on $(x, E(x))$ vs. $(G(z), z)$. Matching joint distributions at Nash equilibrium forces $E \approx G^{-1}$ almost everywhere. Highlight unsupervised feature learning/interpolation and **anomaly detection** via round-trip error $\|x - G(E(x))\|$ (MRI & network intrusion).
5. **"Explain the key PyTorch implementation details of a Conditional DCGAN on MNIST."** — Match real pixels to $[-1,1]$ for `Tanh`; concatenate label embeddings with $z$ in $G$ and reshape embeddings into a $1\times28\times28$ channel in $D$; detach `fake_imgs` when updating $D$; use `real_targets` ($1$) for $G$'s non-saturating loss; and set Adam `lr=0.0002`, $\beta_1 = 0.5$ to damp minimax oscillations.
