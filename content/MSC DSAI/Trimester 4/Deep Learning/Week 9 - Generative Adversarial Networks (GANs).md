In Week 8, we launched our deep generative modeling arc with Autoencoders and Variational Autoencoders (VAEs). Those models gave us smooth, structured latent spaces and rock-solid likelihood-based training—yet they came with a stubborn visual trade-off: whenever a model is judged by a pixel-by-pixel reconstruction loss like mean squared error, uncertainty over fine edges or textures pushes it to hedge its bets by averaging across plausible details, leaving generated images noticeably blurry. Week 9 asks a bold question: **what if we abandon explicit pixel-wise reconstruction losses and tractable density formulas altogether, and instead pit two neural networks against each other in a zero-sum competition until forged samples become indistinguishable from real data?**

That single idea—the **Generative Adversarial Network (GAN)**—unfolds across this week as one connected engineering story. We begin in **Section 9.1** by importing the mathematical machinery of two-player competition from game theory (zero-sum matrices, von Neumann's Minimax Theorem, and Nash equilibria) and translating it into the classic GAN minimax objective and alternating training loop. In **Section 9.2**, we confront why that elegant loop frequently breaks down in practice—vanishing gradients, mode collapse, and endless oscillations—trace those failures back to the geometry of Jensen–Shannon divergence, and repair them at the root with Wasserstein GANs and gradient penalties (WGAN-GP). **Section 9.3** then scales stable GANs to rich visual domains and introduces precision creative control across four landmark architectures (DCGAN, cGAN, CycleGAN, and InfoGAN). In **Section 9.4**, we close the one-way architectural gap left by standard GANs—the missing backward map from real images to latent codes—using Bidirectional GANs (BiGAN) for unsupervised representation learning and anomaly detection. Finally, **Section 9.5** brings the entire theory into working PyTorch code by building and training a Conditional DCGAN (cDCGAN) on the exact same MNIST dataset from Week 8 to synthesize requested digits on demand.

# 9.1 Introduction to GANs and Their Training Process

Alongside VAEs and Transformers, **Generative Adversarial Networks (GANs)** stand as one of the foundational paradigms that reshaped how deep learning systems synthesize high-dimensional visual data from scratch. Look closely at the middle word in the name: *adversarial*. Every neural network we have trained so far—whether a CNN classifier from Weeks 2–3 or a VAE from Week 8—optimized a single loss function in isolation, marching downhill on one fixed error surface. GANs tear up that playbook. Two neural networks optimize strictly opposing objectives at the exact same time, meaning neither network can settle down without accounting for an intelligent, adaptive rival.

Before wiring up a single convolutional layer, we need precise mathematical language for what it means for two rational agents to compete and reach a stable standoff. That brings us directly to the foundations of **game theory**.

## Mathematical Preliminaries: Game Theory Foundations

Why open a deep learning module with twentieth-century economics and game theory? Because once two networks pull the same objective in opposite directions, our usual intuition of "find the bottom of the loss valley" breaks down. Game theory gives us the exact geometry—minimax payoffs, saddle points, and Nash equilibria—that replaces simple minimization whenever competition enters the training loop.

### Strategic Interaction and Normal-Form Zero-Sum Games

In everyday conversation, a "game" sounds like a pastime. Mathematically, however, a game is a rigorous model of **strategic interaction**: any situation where your outcome depends not just on the move you make, but simultaneously on the move your opponent makes at that exact instant.

To analyze simultaneous moves systematically, game theorists write a game in **normal-form representation**, commonly visualized as a **game matrix** (or payoff table). Picture a grid where Player $A$ picks a row $a$ from their set of legal moves $\mathcal{S}_A$ (called a **strategy set**) and Player $B$ simultaneously picks a column $b$ from their strategy set $\mathcal{S}_B$. The cell where their chosen row and column intersect contains a pair of numerical scores $(u_A(a, b), u_B(a, b))$, where $u_A$ and $u_B$ are **payoff functions** measuring how desirable that outcome is to each player (higher is better—the exact opposite sign convention of a loss function).

GANs belong to the sharpest, most uncompromising corner of game theory: games governed by the **zero-sum property**, where every point won by one player comes straight out of the other player's pocket. If Player $A$ wins $+5$ in some cell of the matrix, Player $B$ must take $-5$; add the two entries in any cell and you always get $0$.

> [!abstract] Definition: Two-Player Zero-Sum Game
> A **two-player zero-sum game** is a strategic interaction between two players, $A$ and $B$, with strategy sets $\mathcal{S}_A$ and $\mathcal{S}_B$ and payoff functions $u_A(a, b)$ and $u_B(a, b)$ such that for every strategy pair $(a, b) \in \mathcal{S}_A \times \mathcal{S}_B$,
> $$
> u_A(a, b) + u_B(a, b) = 0
> $$
> Equivalently, $u_B(a, b) = -u_A(a, b)$, meaning one player's gain is identically the other player's loss.

Let us read every piece of that notation in plain English. The Cartesian product $\mathcal{S}_A \times \mathcal{S}_B$ is simply the full set of all possible row–column move pairs $(a, b)$. Because $u_B(a, b) = -u_A(a, b)$ for every single pair, there is no win–win compromise anywhere in the grid: cooperation is structurally impossible, and competition is absolute—a state of pure **adversarial conflict**. Even better, knowing $u_A(a, b)$ automatically tells us $u_B(a, b)$, so we can summarize the entire game using a single payoff function $u(a, b) = u_A(a, b)$ that Player $A$ tries to push **up** and Player $B$ tries to pull **down**.

### Adversarial Mindset: Maximin and Minimax Strategies

Living inside a zero-sum game forces both players into an **adversarial mindset**. You cannot build your plan around wishful thinking that your opponent will slip up; you must assume your rival is completely **rational** and will choose the worst possible counter-move against whatever you pick. Suppose, for instance, you are Player $A$ scanning a payoff grid: a row offering a tempting $+10$ in one column is actually a trap if another column in that same row hands you $-100$, because a sharp opponent will immediately pick that column.

This defensive, worst-case reasoning produces two mirror-image decision rules written in terms of Player $A$'s payoff $u(a, b) = u_A(a, b)$:

> [!abstract] Definition: Maximin and Minimax Strategies
> - **Maximin Strategy (Maximizing Worst-Case Gain):** Player $A$ inspects each available row $a \in \mathcal{S}_A$, identifies the *minimum* payoff Player $B$ could force in that row, and chooses the row that makes this worst-case guarantee as large as possible:
>   $$
>   v_{\text{maximin}} = \max_{a \in \mathcal{S}_A} \min_{b \in \mathcal{S}_B} u(a, b)
>   $$
> - **Minimax Strategy (Minimizing Opponent's Best-Case Gain):** Player $B$ inspects each available column $b \in \mathcal{S}_B$, identifies the *maximum* payoff Player $A$ could extract in that column, and chooses the column that forces this upper bound to be as small as possible:
>   $$
>   v_{\text{minimax}} = \min_{b \in \mathcal{S}_B} \max_{a \in \mathcal{S}_A} u(a, b)
>   $$

Read those nested operators from the inside out, and the logic clicks immediately. In $v_{\text{maximin}}$, the inner $\min_{b}$ asks, *"If I commit to move $a$, how badly can $B$ punish me?"*—giving row $a$'s worst-case floor—and the outer $\max_{a}$ picks the row with the highest possible floor. Symmetrically, in $v_{\text{minimax}}$, the inner $\max_{a}$ asks, *"If $B$ commits to move $b$, what is the biggest score $A$ can extract?"*—giving column $b$'s worst-case ceiling for $B$—and the outer $\min_{b}$ clamps that ceiling down as low as possible.

### Von Neumann's Minimax Theorem and Saddle Points

Immediately, a deep mathematical question pops up. Player $A$ is pushing a guaranteed floor upward ($v_{\text{maximin}}$), while Player $B$ is pushing an opponent ceiling downward ($v_{\text{minimax}}$). Clearly the floor can never exceed the ceiling ($v_{\text{maximin}} \le v_{\text{minimax}}$), but do the two numbers actually collide at the exact same value? One of the cornerstones of modern mathematics—proved by John von Neumann—guarantees that they do.

> [!theorem] Von Neumann's Minimax Theorem
> In every finite, two-player zero-sum game (allowing mixed/randomized strategies when necessary), the maximin value is exactly equal to the minimax value:
> $$
> \max_{a} \min_{b} u(a, b) = \min_{b} \max_{a} u(a, b) = v
> $$
> This shared converging value $v$ is called the **Value of the Game**.

Solving a finite zero-sum game under von Neumann's theorem unfolds in three clean steps:

1. **Construct the Game Matrix:** List every strategy combination $(a, b)$ for both players alongside its zero-sum payoff $u(a, b)$.
2. **Independent Strategy Evaluation:** Scan each row to find its minimum and compute the maximin floor across rows; completely independently, scan each column to find its maximum and compute the minimax ceiling across columns.
3. **Locate the Equivalence (Saddle) Point:** Find where the maximin floor and minimax ceiling meet at the exact same entry $v$. Geometrically, this meeting point is a **saddle point**—picture a horse saddle or a mountain pass: walking along Player $A$'s direction puts you at a hilltop (maximum), while walking perpendicular along Player $B$'s direction puts you at a valley floor (minimum).

What happens if a payoff table has no single cell that is simultaneously the smallest number in its row and the largest in its column—meaning no saddle point exists when players are restricted to deterministic (**pure**) strategies? Think of Rock–Paper–Scissors: if you deterministically play Rock every round, your opponent immediately switches to Paper and crushes you. Von Neumann proved that once players are allowed **mixed (randomized) strategies**—choosing probability distributions over their moves (such as playing Rock, Paper, and Scissors with probability $\frac{1}{3}$ each)—a shared equilibrium value $v$ is *always* guaranteed to exist, even under pure adversarial conflict.

### Nash Equilibrium and Stability

Building on von Neumann's result, John Nash generalized strategic stability beyond strictly zero-sum games into the celebrated concept of a **Nash equilibrium**. Notice right away that a **Nash equilibrium** is fundamentally different from the **loss minimum** you are used to from earlier weeks. In standard supervised learning or Week 8's VAE, we minimize one scalar loss $\mathcal{L}(\theta)$ and look for the bottom of a bowl where nudging any parameter in any direction increases the loss. In a two-player game, no bowl bottom exists for both players simultaneously; instead, we look for a self-locking standoff where *neither* player gains anything by switching strategies on their own (**unilateral deviation**).

> [!abstract] Definition: Nash Equilibrium
> A **Nash equilibrium** is a strategy profile $(a^*, b^*)$ from which no player can increase their payoff by unilaterally deviating, assuming the opponent's strategy remains fixed. Formally, for a zero-sum game with payoff $u(a, b)$ to Player $A$,
> $$
> u(a, b^*) \le u(a^*, b^*) \le u(a^*, b) \quad \forall \, a \in \mathcal{S}_A, \; b \in \mathcal{S}_B
> $$

Look at both halves of that double inequality to see why it encodes a state of **zero regret**. The left inequality, $u(a, b^*) \le u(a^*, b^*)$, says that as long as Player $B$ sticks to $b^*$, every alternative move $a$ gives Player $A$ a score no higher than $a^*$. The right inequality, $u(a^*, b^*) \le u(a^*, b)$, says that as long as Player $A$ sticks to $a^*$, every alternative move $b$ leaves Player $A$'s score at least as high (meaning Player $B$'s payoff $-u$ can only get worse). Looking back at the outcome, neither player wishes they had acted differently.

The crucial bridge linking von Neumann and Nash is that **in two-player zero-sum games, the pair of minimax strategies always forms a Nash equilibrium**: minimax optimality directly implies Nash stability. Conceptually, two rational rivals converge toward this standoff through a recurring strategic cycle—choosing moves, evaluating mutual best responses, revising choices by anticipating how the opponent will react, and finally locking into a self-enforcing balance where unilateral tinkering helps neither side.

> [!note] Three Game-Theoretic Pillars for GANs
> 1. **Anticipate Rationality:** Adversarial deep learning models cannot optimize in isolation; each network must adapt continuously to an intelligent opponent.
> 2. **Minimax Equals Safety:** Von Neumann's theorem guarantees that an optimal defensive strategy exists even under pure adversarial conflict.
> 3. **Nash Equals Stability:** The Nash equilibrium defines the self-enforcing target state where the competitive loop balances out cleanly.

## Generative Adversarial Networks: Philosophy and Architecture

Now let us turn these abstract rows, columns, and saddle points into concrete neural networks. Instead of picking from a finite list of discrete moves, our two "players" are deep neural networks whose "strategies" are their continuous weight parameters.

### Analysis by Synthesis and the Counterfeiter–Detective Analogy

Most neural networks from Weeks 2–7 are **discriminative**: they accept an observation $x$ (such as an image) and map it to a label $y$, learning the conditional boundary $P(y \mid x)$. GANs invert that entire workflow through a philosophy called **analysis by synthesis**. Instead of merely sorting existing images into buckets, our goal is to understand the true underlying data distribution $P(x)$ deeply enough to *synthesize* realistic new samples from scratch—without ever having to write down an explicit probability density formula (like a Gaussian likelihood).

The easiest way to see how competition replaces explicit density estimation is the classic **counterfeiter and detective analogy**:

- The **Generator ($G$)** acts as a **counterfeiter** trying to print forged currency (synthetic images) that looks completely indistinguishable from genuine bills (real training images).
- The **Discriminator ($D$)** acts as an **expert detective** inspecting a mixed stream of genuine bills and forgeries, trying to flag which ones are real and which ones are fake.

Every time the detective spots a telltale flaw—say, smudged ink or crooked watermarks—that feedback exposes the counterfeiter's weakness and forces the counterfeiter to sharpen its craft. As the forgeries get crisper, the detective must examine subtler details to keep catching them. This escalating, iterative arms race is the **adversarial process**—the engine driving GANs to produce remarkably crisp, photorealistic images.

In practice, this framework unlocked a broad spectrum of computer vision breakthroughs, including **super-resolution** (upscaling blurry low-resolution photos into sharp high-resolution ones), **satellite-to-map image translation**, **synthetic image creation**, and generating realistic data to support downstream vision tasks. Compared with Week 8's VAEs, GANs frequently yield sharper fine-grained details because they never average uncertain pixels under a rigid pixel-wise reconstruction loss—though both VAEs and GANs remain indispensable depending on whether explicit latent inference, training stability, or razor-sharp visual synthesis is the priority.

### The Generator Network

Let us zoom in on our counterfeiter, the Generator $G$. Its sole mission is to manufacture synthetic samples $G(z)$ that look indistinguishable from genuine training data and fool the Discriminator.

How does a deterministic neural network conjure diverse, richly detailed images out of thin air? It begins by sampling a **latent code** $z$—a low-dimensional vector of pure random numbers drawn from a simple, easy-to-sample **prior distribution** $p_z(z)$, such as an isotropic standard Gaussian $\mathcal{N}(0, I)$ or a uniform distribution. Think of $z$ as a random seed of creative variation: change the seed, and $G$ paints a different synthetic image.

Notice an important **overloaded term** right here: the phrase **latent vector $z$**. In Week 8's Autoencoders and VAEs, a latent vector $z$ was *extracted from a real image* by an encoder network $q_\phi(z \mid x)$ to represent that specific image's compressed semantics. In a standard GAN, there is **no encoder at all**—$z$ is purely unstructured random noise fed into the front of $G$, with no built-in way to look up which $z$ corresponds to a real photograph (we will not restore an encoder-mapped latent code until BiGAN in Section 9.4).

Mathematically, the Generator defines a flexible mapping $G: \mathcal{Z} \to \mathcal{X}$ from low-dimensional latent space $\mathcal{Z}$ into high-dimensional data space $\mathcal{X}$ (for example, turning a $100$-number noise vector into thousands of RGB pixels), bringing two major engineering advantages:

- **No Invertibility Required:** Unlike flow-based generative models—which restrict every layer to be mathematically invertible with a tractable Jacobian determinant so exact likelihoods can be computed—$G$ needs no inverse mapping at all. That frees us to use highly expressive, unconstrained neural architectures.
- **Single Forward Pass:** Once trained, generating a full synthetic image requires only a single forward pass $z \mapsto G(z)$, with no slow iterative refinement loop at inference time.

### The Discriminator Network

Standing opposite the Generator is our expert detective, the Discriminator $D$. On the surface, $D$ is a familiar binary classifier: feed it an input $x$, and it predicts whether $x$ came from the true training dataset (real) or was fabricated by the Generator (fake).

By ending with a Sigmoid activation, the Discriminator outputs a bounded scalar probability $D(x) \in (0, 1)$:

- When $D(x) \to 1$, the Discriminator is confident that $x$ is **real**.
- When $D(x) \to 0$, the Discriminator believes that $x$ is **fake**.

Look beneath the surface, however, and you will see what makes $D$ truly revolutionary: **the Discriminator functions as a learned, adaptive loss function for the Generator**. A hand-crafted loss like mean squared error compares images one pixel at a time—meaning shifting a sharp black line by just one pixel incurs a huge error penalty, nudging the model toward blurry gray averages. By contrast, $D$ learns high-level perceptual structure (edges, textures, global geometry) directly from real images, and its grading standards continuously evolve alongside $G$, feeding $G$ rich, task-aware gradient signals. (Keep the bounded probability range $D(x) \in (0, 1)$ clearly in mind: in Section 9.2, Wasserstein GANs will drop the Sigmoid entirely and replace this probabilistic *Discriminator* with an unbounded *Critic*.)

## The Minimax Objective and Alternating Training Loop

We now have our two players ($G$ and $D$) and our game-theoretic vocabulary (zero-sum minimax games and Nash equilibria). Let us write down the exact equation that pits them against each other.

### Adversarial Value Function

We cast GAN training as a two-player zero-sum minimax game governed by a single scalar **value function** $V(D, G)$. Pause for a quick warning on an **overloaded term**: across this course, the symbol $V$ wears three completely different hats. In Week 5's attention mechanism, $V$ stood for the *Value* matrix holding token feature vectors; in Week 11's Reinforcement Learning, $V(s)$ will denote a state's expected cumulative return. Here in game theory, $V(D, G)$ means the **game payoff value**—the single shared score that $D$ tries to maximize and $G$ tries to minimize.

> [!abstract] Definition: Standard GAN Minimax Objective
> Given the true data distribution $p_{\text{data}}(x)$ and latent prior distribution $p_z(z)$, the Generator $G$ and Discriminator $D$ optimize the minimax game
> $$
> \min_{G} \max_{D} V(D, G) = \mathbb{E}_{x \sim p_{\text{data}}(x)}[\log D(x)] + \mathbb{E}_{z \sim p_z(z)}[\log(1 - D(G(z)))]
> $$

Let us translate every single symbol in this **adversarial loss** into plain English before watching both players tug on it:

- $p_{\text{data}}(x)$ is the true, unknown probability distribution of genuine training samples (e.g., all real handwritten digits or photographs), and $\mathbb{E}_{x \sim p_{\text{data}}(x)}[\cdot]$ is the expected value (average) computed over real samples $x$ drawn from that dataset.
- $p_z(z)$ is the simple noise prior from which we sample random seeds $z$, and $\mathbb{E}_{z \sim p_z(z)}[\cdot]$ is the average over synthetic samples $G(z)$ generated by passing those seeds through $G$ (which implicitly defines the Generator's output distribution $p_g$).
- Because $D(\cdot) \in (0, 1)$, taking a logarithm always produces a number $\le 0$: it reaches its upper ceiling of $0$ when the argument inside $\log(\cdot)$ approaches $1$, and plunges steeply toward $-\infty$ when that argument approaches $0$.

With that sign check in place, unpack both halves of $V(D, G)$:

1. **Real-Data Term — $\mathbb{E}_{x \sim p_{\text{data}}(x)}[\log D(x)]$:** This is the expected log-probability that the Discriminator correctly identifies genuine training samples as real. To maximize this term (pulling it up toward $0$), $D$ pushes $D(x) \to 1$ for real samples. Notice that $G$ does not appear in this term at all.
2. **Fake-Data Term — $\mathbb{E}_{z \sim p_z(z)}[\log(1 - D(G(z)))]$:** This is the expected log-probability that the Discriminator correctly spots the Generator's forgeries as fake, and it is where the tug-of-war happens:
   - The **Discriminator** wants to **maximize** this term by driving $D(G(z)) \to 0$. Plug in a concrete number: if $D$ assigns $D(G(z)) = 0.01$ to a fake, then $1 - D(G(z)) = 0.99$ and $\log(0.99) \approx -0.01$—right next to the ceiling of $0$.
   - The **Generator** wants to **minimize** this exact same term by fooling $D$ into outputting $D(G(z)) \to 1$. If $G$ tricks $D$ into assigning $D(G(z)) = 0.99$, then $\log(1 - 0.99) = \log(0.01) \approx -4.61$—dragging $V(D, G)$ sharply downward toward $-\infty$.

Where does this tug-of-war settle at its theoretical **Nash equilibrium**? At the global optimum where the Generator's distribution matches the true data distribution identically ($p_g = p_{\text{data}}$), every real sample and every forged sample are statistically identical. Even an infinitely powerful detective has zero distinguishing evidence left and is reduced to pure coin-flipping, outputting
$$
D(x) = 0.5
$$
for every input $x$. At that exact equilibrium point, neither network can improve by unilaterally changing its weights—the adversarial game has done its job and synthesis is perfected.

### Operational Alternating Training Pipeline

For finite $2 \times 2$ matrices, we could inspect rows and columns directly. For deep neural networks with millions of continuous weights, we cannot solve $\min_G \max_D V(D, G)$ in a single closed-form step. Instead, we approximate the minimax game through an **alternating gradient-based loop** repeated over thousands of minibatches:

1. **Step 1 — Sharpen the Detective (Freeze $G$, Train $D$):**
   - Hold the weights of $G$ completely fixed so the counterfeiter holds still while the detective studies its latest fakes.
   - Feed a minibatch of real training images $x$ and a minibatch of generated images $G(z)$ into $D$.
   - Compute the binary classification objective—maximizing $V(D, G)$, which in PyTorch we implement by minimizing its negative, $-V(D, G)$, via standard binary cross-entropy—and update **only** the weights of $D$ through backpropagation.
2. **Step 2 — Improve the Counterfeiter (Freeze $D$, Train $G$):**
   - Hold the weights of $D$ completely fixed so the grading rubric stays stationary for one step.
   - Sample fresh random noise vectors $z \sim p_z(z)$, generate synthetic images $G(z)$, and feed them into the frozen $D$.
   - Measure how harshly $D$ rejected those fakes and backpropagate gradients **through** $D$ all the way back into $G$—note carefully that "freezing $D$" means we do *not* alter $D$'s weights, yet we still pass chain-rule derivatives backward through $D$ so $G$ learns exactly which pixel tweaks make $D$ assign a higher realness score. Update **only** the weights of $G$.

Cycling back and forth between Step 1 and Step 2 iteratively pushes both networks upward in skill until, ideally, $D$'s predictions flatten around $0.5$ and $G$ synthesizes crisp, realistic samples.

> [!summary] Key Takeaways from Section 9.1
> - Game theory formalizes GAN training as a two-player zero-sum game where von Neumann's Minimax Theorem and Nash equilibrium define the theoretical convergence target—a saddle point rather than a single-loss valley bottom.
> - GANs perform *analysis by synthesis* via an adaptive adversarial loop: $G$ maps unstructured random noise $z$ to data in a single forward pass (requiring no invertibility), while $D$ serves as a learned, dynamic loss function outputting bounded probabilities in $(0, 1)$.
> - Training alternates between freezing $G$ to maximize $V(D, G)$ over $D$ and freezing $D$ to minimize $V(D, G)$ over $G$, theoretically converging when $p_g = p_{\text{data}}$ and $D(x) = 0.5$ everywhere.

In theory, this alternating loop reads like clockwork. Yet the moment practitioners ran it on real datasets, they hit a wall of stalled training, bizarrely repetitive outputs, and wild divergence. As we are about to discover in Section 9.2, those headaches are not mere implementation glitches—they are mathematical consequences built directly into the minimax cross-entropy objective we just wrote down.

---

# 9.2 Training Challenges and Wasserstein GANs

On paper, the alternating minimax loop from Section 9.1 looks clean and self-correcting. In practice, however, training a vanilla GAN is notoriously fragile—networks stall after a few dozen batches, collapse onto a single repetitive image, or oscillate wildly without ever converging. Crucially, the failures we are about to unpack are **not** mere coding bugs or bad hyperparameter luck; they are deep mathematical consequences baked directly into the standard minimax binary cross-entropy objective.

## Core Failure Modes in Vanilla GAN Training

Because $G$ and $D$ pull the same value function in strictly opposite directions, even a mild imbalance in their relative skill can derail the entire training dynamic. Three major failure modes dominate vanilla GAN training.

### Vanishing Gradients

Counter-intuitively, the first catastrophic failure strikes when the **Discriminator gets too good too quickly**. Picture the opening iterations of training: $G$'s weights are still freshly initialized, so its outputs $G(z)$ look like chaotic TV static. Separating random static from genuine photographs is trivially easy for $D$.

As a result, $D$ rapidly climbs toward near-perfect accuracy and confidently assigns $D(G(z)) \approx 0$ to every generated sample. Look at what happens mathematically inside the standard Generator objective $\log(1 - D(G(z)))$ when $D$ becomes that confident. Write the Discriminator's probability output as $p = D(G(z)) = \sigma(s)$, where $s$ is the raw pre-Sigmoid score (logit). Differentiating the minimax fake term with respect to $s$ gives
$$
\frac{d}{ds}\log\big(1 - \sigma(s)\big) = -\sigma(s) = -p
$$
Plug in a concrete number from early training: when $D$ easily rejects a blurry fake with $p = D(G(z)) = 0.0001$, the slope feeding backward into $G$ is literally $-0.0001 \approx 0$! The curve of $\log(1 - \sigma(s))$ flattens out completely on the left, starving the Generator of any usable gradient signal. Without feedback explaining *which pixel changes* would make its fakes more believable, the Generator freezes in place.

*(This explains a classic practical trick you will see immediately in our Section 9.5 PyTorch lab: the **non-saturating Generator loss**. Instead of minimizing $\log(1 - D(G(z)))$, practitioners have $G$ minimize $-\log D(G(z))$—equivalently, maximize $\log D(G(z))$. Its derivative with respect to logit $s$ is $-(1 - \sigma(s)) = -(1 - p)$, which equals $-0.9999$ when $p = 0.0001$: a strong, clear gradient right when $G$ needs it most! Yet even that heuristic only patches the symptom; a deeper geometric defect still lurks underneath.)*

To see that deeper defect, step back to the level of probability distributions—recalling the **KL divergence** $D_{\text{KL}}$ you studied in Week 1 and Week 8. Mathematically, if $D$ reaches its theoretical optimum for a fixed $G$, optimizing the vanilla GAN minimax objective becomes equivalent to minimizing the **Jensen–Shannon (JS) divergence** between the real data distribution $P_r$ (the same distribution written $p_{\text{data}}$ in Section 9.1) and the generated distribution $P_g$ (the distribution of $G(z)$):
$$
D_{\text{JS}}(P_r \| P_g) = \frac{1}{2} D_{\text{KL}}(P_r \| M) + \frac{1}{2} D_{\text{KL}}(P_g \| M), \quad M = \frac{1}{2}(P_r + P_g)
$$
In plain English, JS divergence takes the midpoint mixture $M$ halfway between $P_r$ and $P_g$, measures how far each distribution sits from that midpoint via KL divergence, and averages the two.

Now check what happens when $P_r$ and $P_g$ have **disjoint (non-overlapping) supports**—meaning the regions where each distribution places non-zero probability do not intersect at all. In high-dimensional pixel spaces (such as $64 \times 64 \times 3$ images living in $\mathbb{R}^{12288}$), both real photos and generated outputs lie on razor-thin lower-dimensional sheets (*manifolds*) that almost never intersect early in training—or even mid-training. Consider a tiny 1D mini-example: suppose $P_r$ puts $100\%$ of its probability mass at $x = 0$, while $P_g$ puts $100\%$ of its mass at $x = \theta$ for some adjustable Generator parameter $\theta$. Whenever $\theta \neq 0$, the two distributions never touch, and plugging them into the formula above gives
$$
D_{\text{JS}}(P_r \| P_g) = \begin{cases} \log 2 & \text{if } \theta \neq 0 \\ 0 & \text{if } \theta = 0 \end{cases}
$$
Pause and stare at that step function! Whether $\theta = 10$ or $\theta = 0.001$, the JS divergence sits flat at the exact same constant ceiling $\log 2$, plunging abruptly to $0$ only at $\theta = 0$. The derivative of a constant is identically zero ($\frac{d}{d\theta} D_{\text{JS}} = 0$ everywhere away from $0$), guaranteeing vanishing gradients whenever $P_r$ and $P_g$ sit apart.

> [!warning] The Perfection Trap
> In standard supervised learning, a highly accurate classifier is always desirable. In a vanilla GAN, an overly accurate Discriminator destroys training because saturated cross-entropy (and flat JS divergence on disjoint supports) cuts off the gradient pipeline to the Generator.

### Mode Collapse

Even when gradients stay alive, GANs routinely fall into a second failure called **mode collapse**—a catastrophic loss of output diversity.

Before unpacking the mechanism, flag an **overloaded term**: the word **mode**. In Python and PyTorch, you often hear about "training mode" versus "evaluation mode" (such as `netG.eval()` in Section 9.5). In probability and generative modeling, a **mode** means something entirely different: a **peak or distinct cluster of probability mass** inside a multi-modal data distribution. On the MNIST dataset, for instance, each digit class (`0` through `9`)—and even distinct handwriting styles of a given digit—forms a separate mode of $P_r$.

In a healthy training run, the Generator learns to cover every mode in $P_r$, synthesizing varied, realistic samples across all ten digits. Now imagine what happens if $G$ stumbles onto a single hyper-convincing image of the digit `'1'` that exploits a blind spot in today's frozen snapshot of $D$. Remember what $G$'s objective rewards: fooling the *current* $D$, not covering all ten digit classes! Gradient descent eagerly pushes $G$ to map *every* random noise vector $z$ onto near-identical copies of that winning `'1'` and stop exploring `'0'` through `'9'` altogether. On the next iteration, $D$ adapts and starts rejecting `'1'`s, so $G$ simply leaps to a single repetitive `'8'`, collapsing all over again.

The empirical damage is striking: studies have shown vanilla GANs dropping up to **72%** of the modes present in the training data. Instead of capturing the full richness of the real dataset, the Generator churns out repetitive clones of just a few patterns, undermining real-world utility—once diversity collapses, the model fails to represent unseen variations and gives away much of its edge over alternatives like Week 8's VAEs, whose likelihood-based objective strongly discourages dropping modes.

### Training Instability and Oscillations

Beyond flat gradients and collapsed modes, GANs often refuse to settle down at all, instead exhibiting endless **oscillations**. Standard gradient descent relies on walking downhill across a fixed, stationary terrain. In simultaneous minimax optimization, neither network enjoys a stationary terrain: every weight update to $G$ immediately warps the loss landscape of $D$, and every weight update to $D$ immediately warps the loss landscape of $G$.

Even the simplest possible two-variable minimax game, $\min_x \max_y \, x y$, illustrates the geometry. Its unique Nash equilibrium sits at $(0, 0)$, yet taking gradient descent steps on $x$ (moving in direction $-y$) simultaneously with gradient ascent steps on $y$ (moving in direction $+x$) produces rotational motion that orbits in an endless circle around $(0, 0)$ instead of spiraling inward. In high-dimensional neural networks, those coupled shifts cause $G$ and $D$ to chase each other around parameter space indefinitely unless we stabilize the dynamics.

## Stabilization Techniques for Adversarial Training

Before arriving at the full Wasserstein overhaul, researchers assembled a practical toolkit of targeted remedies aimed at curbing flat gradients, mode collapse, and coupled oscillations:

- **Wasserstein Loss:** Replaces the saturating binary cross-entropy objective with a smooth, continuous transport metric (developed in full right below) that supplies informative, non-zero gradients even when $P_r$ and $P_g$ have disjoint supports.
- **Unrolled GANs:** Stops $G$ from exploiting a frozen, short-sighted snapshot of $D$. Before updating $G$'s weights, the algorithm simulates ("unrolls") several hypothetical future gradient updates of $D$ and differentiates $G$'s loss through that *future* Discriminator. If $G$ starts collapsing onto `'1'`s, it immediately feels the backlash $D$ would unleash a few steps later, deterring mode collapse.
- **Minibatch Discrimination:** Breaks $D$ out of single-image myopia. Ordinarily, $D$ grades each image $x_i$ completely independently, so it cannot tell if $G$ handed it $64$ identical copies of the same `'1'`. Minibatch discrimination adds a layer inside $D$ that computes pairwise similarity statistics *across* samples in the same minibatch—letting $D$ instantly spot suspiciously low batch diversity and penalize $G$.
- **Input Noise Injection:** Adds small, controlled random noise to both real and generated inputs entering $D$. Geometrically, sprinkling gentle noise onto two thin, non-overlapping manifolds slightly "puffs them up" so their supports begin to overlap and smooths razor-sharp decision cliffs (though excessive or corrupted image noise can degrade gradient quality if left unchecked).
- **Spectral Normalization:** Controls $D$'s smoothness directly at its weight matrices. In linear algebra, the **largest singular value** $\sigma_{\max}(W)$ of a layer's weight matrix $W$ measures the maximum factor by which that matrix can stretch an input vector. Spectral normalization rescales each layer weight matrix to $W / \sigma_{\max}(W)$, capping its maximum stretch factor at $1$ so $D$ cannot overpower $G$ or generate explosive gradients.

| Failure Mode | Underlying Root Cause | Key Stabilization Remedies |
| :--- | :--- | :--- |
| **Vanishing Gradients** | Overly strong $D$ drives $D(G(z)) \to 0$; JS divergence saturates to a constant on disjoint supports | Wasserstein loss (WGAN / WGAN-GP), input noise injection, spectral normalization |
| **Mode Collapse** | $G$ exploits narrow blind spots in a static snapshot of $D$ instead of modeling full data variety | Unrolled GANs, minibatch discrimination, spectral normalization, Wasserstein loss |
| **Oscillations & Instability** | Non-stationary, coupled minimax loss surfaces shifting at every alternating gradient step | Spectral normalization, input noise injection, unrolled GANs, WGAN-GP |

## Wasserstein GANs (WGAN) and Earth Mover's Distance

While heuristics like minibatch discrimination and noise injection treat specific symptoms, **Wasserstein GANs (WGANs)** perform root-cause surgery: they throw out the saturating Jensen–Shannon divergence and replace it with a geometric distance metric that knows *how far apart* two distributions lie even when they never touch.

### Why Jensen–Shannon Divergence Fails

Picture two probability distributions as shapes resting on a high-dimensional plane. JS divergence only checks where the two shapes overlap. Returning to our 1D example ($P_r$ at $0$ and $P_g$ at $\theta \neq 0$), whether the two shapes sit one millimeter apart or a million miles apart, JS divergence reports the exact same flat constant $\log 2$. Nudging $P_g$ closer to $P_r$ changes the JS score by zero—leaving the Generator blind with zero gradient signal.

### The Earth Mover's (Wasserstein) Distance

**Wasserstein GANs (WGANs)** resolve that blindness by adopting the **Wasserstein-1 metric**, vividly nicknamed the **Earth Mover's Distance (EMD)**.

Imagine two piles of dirt: one sculpted into the shape of the real data distribution $P_r$, and the other sculpted into the shape of our generated distribution $P_g$. The Earth Mover's Distance measures the **minimum total physical work** needed to shovel dirt from one pile and reshape it into the exact contour of the other, where moving a grain of dirt costs the *amount of dirt multiplied by the distance it travels*.

Check how EMD transforms our 1D example ($P_r$ at $0$, $P_g$ at $\theta$): to move $100\%$ of the dirt from location $\theta$ to location $0$, every grain travels a distance $|\theta|$, so $W(P_r, P_g) = |\theta|$. Instead of JS divergence's flat $\log 2$ cliff with zero slope, EMD creates a clean V-shaped ramp with slope $+1$ for $\theta > 0$ and $-1$ for $\theta < 0$—handing $G$ a crisp, steady arrow pointing straight toward $\theta = 0$ no matter how far apart the two distributions start!

> [!abstract] Definition: Earth Mover's (Wasserstein-1) Distance
> For two probability distributions $P_r$ and $P_g$, the **Earth Mover's Distance** is the minimum expected transport cost over all joint transport plans $\gamma \in \Pi(P_r, P_g)$ whose marginals are $P_r$ and $P_g$:
> $$
> W(P_r, P_g) = \inf_{\gamma \in \Pi(P_r, P_g)} \mathbb{E}_{(x, y) \sim \gamma}\big[\|x - y\|\big]
> $$

Let us translate every symbol of this optimal-transport equation into plain English:

- $\gamma(x, y)$ is a **joint transport plan**—think of it as a shipping manifest specifying how much probability mass ("dirt") is hauled from source coordinate $x$ to destination coordinate $y$.
- $\Pi(P_r, P_g)$ is the set of all *valid* shipping manifests whose **marginals** match $P_r$ and $P_g$ (meaning the total dirt picked up from every starting point adds up to $P_r$, and the total dirt dropped off at every destination adds up to $P_g$).
- $\|x - y\|$ is the Euclidean distance traveled from $x$ to $y$, so $\mathbb{E}_{(x, y) \sim \gamma}[\|x - y\|]$ is the total average hauling effort required by plan $\gamma$.
- $\inf_{\gamma \in \Pi(P_r, P_g)}$ is the **infimum** (greatest lower bound—effectively the minimum) over all valid plans, selecting the cheapest possible way to reshape $P_g$ into $P_r$.

Because EMD tracks **physical transport distance** rather than statistical overlap, it delivers three decisive upgrades over JS divergence:

- It remains **continuous and differentiable** almost everywhere, even when $P_r$ and $P_g$ occupy completely disjoint supports.
- It provides a **smooth, non-zero gradient signal** across separated regions of pixel space, preventing the Generator from stalling.
- Its numerical value is **geometrically meaningful**: unlike vanilla GAN loss (which bounces around with little correlation to image quality), a falling Wasserstein distance directly tracks the generated distribution moving closer to the true data distribution.

### Kantorovich–Rubinstein Duality and the Critic

There is one glaring practical obstacle: directly searching over all possible shipping plans $\gamma \in \Pi(P_r, P_g)$ in a $12{,}288$-dimensional image space is computationally intractable. Remarkably, a classical theorem from optimal transport—**Kantorovich–Rubinstein duality**—rewrites that impossible search over joint plans into an expectation difference over a single scalar neural network!

> [!theorem] Kantorovich–Rubinstein Duality
> The Earth Mover's distance admits the dual representation
> $$
> W(P_r, P_g) = \sup_{\|f\|_L \le 1} \Big( \mathbb{E}_{x \sim P_r}[f(x)] - \mathbb{E}_{\tilde{x} \sim P_g}[f(\tilde{x})] \Big)
> $$
> where the supremum is taken over all **$1$-Lipschitz continuous** functions $f: \mathcal{X} \to \mathbb{R}$, i.e., functions satisfying $|f(x_1) - f(x_2)| \le \|x_1 - x_2\|$ for all $x_1, x_2 \in \mathcal{X}$.

Read every piece of this dual formula carefully. The symbol $\sup$ (supremum, effectively maximum) searches over all scalar scoring functions $f$ whose **Lipschitz constant** $\|f\|_L$ is at most $1$. What does **$1$-Lipschitz continuous** mean geometrically? Look at $|f(x_1) - f(x_2)| \le \|x_1 - x_2\|$: if you nudge an image by a small distance $\Delta x$, the score $f(x)$ is allowed to change by *at most* $\Delta x$—meaning the steepness (gradient norm $\|\nabla_x f(x)\|_2$) of $f$ can never exceed $1$ anywhere. Why is that speed limit non-negotiable? Without capping the slope of $f$, the network could simply assign score $+\infty$ to every real image $x \sim P_r$ and $-\infty$ to every fake image $\tilde{x} = G(z) \sim P_g$, blowing the score gap $\mathbb{E}_{x \sim P_r}[f(x)] - \mathbb{E}_{\tilde{x} \sim P_g}[f(\tilde{x})]$ up to infinity instead of measuring true transport distance!

Notice how this theorem creates an essential **terminology shift (overloaded term)**: **Discriminator vs. Critic**.
- In a vanilla GAN, the **Discriminator** finishes with a Sigmoid layer and outputs a bounded probability $D(x) \in (0, 1)$ trained with binary cross-entropy.
- In a WGAN, we remove the Sigmoid layer entirely and rename the network a **Critic** (still frequently denoted $D$, playing the role of $f$): it outputs an **unbounded continuous real-valued score** in $(-\infty, +\infty)$ reflecting relative "realness" rather than a probability. Removing the Sigmoid eliminates Sigmoid saturation completely, and training simply maximizes the expected score gap between real samples and generated samples—provided the Critic obeys the **$1$-Lipschitz constraint**.

### Enforcing the 1-Lipschitz Constraint: Weight Clipping vs. WGAN-GP

That leaves one final engineering question: how do we actually guarantee that a deep neural network Critic stays $1$-Lipschitz throughout training?

The original WGAN paper tried a blunt shortcut called **weight clipping**—after every gradient update, clamping every weight of the Critic inside a tiny fixed box $[-c, c]$ (such as $[-0.01, 0.01]$). While trivial to implement, weight clipping acted like a straitjacket on optimization: weights piled up at the extreme walls $-c$ and $+c$ (crippling the Critic's capacity so it could only learn overly simplistic functions), and choosing $c$ slightly too small triggered vanishing gradients while choosing $c$ slightly too large triggered exploding gradients across deep layers.

The modern standard, **WGAN-GP (Wasserstein GAN with Gradient Penalty)**, discards brittle weight clipping altogether. Instead, it builds directly on a clean mathematical property of optimal $1$-Lipschitz critics: their gradient norm equals $1$ almost everywhere along the straight lines connecting real points $x$ and generated points $\tilde{x}$. Because checking every point in high-dimensional space is impossible, WGAN-GP samples random interpolated points $\hat{x}$ along those straight-line bridges and adds a smooth penalty whenever the Critic's slope strays from $1$.

> [!abstract] Definition: WGAN-GP Critic Objective
> Let $x \sim P_r$ be a real sample, $\tilde{x} = G(z) \sim P_g$ be a generated sample, and let $\hat{x}$ be a randomly interpolated point along the straight line between $x$ and $\tilde{x}$:
> $$
> \hat{x} = \epsilon x + (1 - \epsilon)\tilde{x}, \quad \epsilon \sim \mathcal{U}(0, 1)
> $$
> The WGAN-GP Critic minimizes the regularized loss
> $$
> \mathcal{L}_{\text{WGAN-GP}} = \underbrace{\mathbb{E}_{\tilde{x} \sim P_g}[D(\tilde{x})] - \mathbb{E}_{x \sim P_r}[D(x)]}_{\text{Wasserstein Critic Loss}} + \underbrace{\lambda \, \mathbb{E}_{\hat{x} \sim P_{\hat{x}}}\!\left[\left(\|\nabla_{\hat{x}} D(\hat{x})\|_2 - 1\right)^2\right]}_{\text{Gradient Penalty}}
> $$
> where the penalty coefficient $\lambda$ is typically set to $\lambda = 10$.

Let us translate every piece of $\mathcal{L}_{\text{WGAN-GP}}$ so there is zero ambiguity:

- **Interpolation $\hat{x} = \epsilon x + (1 - \epsilon)\tilde{x}$:** Drawing a uniform random number $\epsilon \sim \mathcal{U}(0, 1)$ selects a random point along the straight segment joining real image $x$ and fake image $\tilde{x}$ (for example, $\epsilon = 0.5$ is an exact $50/50$ pixel blend).
- **Wasserstein Critic Loss ($\mathbb{E}_{\tilde{x} \sim P_g}[D(\tilde{x})] - \mathbb{E}_{x \sim P_r}[D(x)]$):** Notice the sign reversal compared with Kantorovich–Rubinstein's supremum! Because deep learning optimizers *minimize* loss functions, minimizing $(\text{average fake score} - \text{average real score})$ is mathematically identical to maximizing $(\text{average real score} - \text{average fake score})$.
- **Gradient Penalty ($\lambda \, \mathbb{E}_{\hat{x} \sim P_{\hat{x}}}[(\|\nabla_{\hat{x}} D(\hat{x})\|_2 - 1)^2]$):** Look closely at the subscript on $\nabla_{\hat{x}} D(\hat{x})$—this is the gradient of the Critic's scalar score with respect to its **input pixels** $\hat{x}$ (not its network weights!). Taking its Euclidean ($L_2$) norm $\|\nabla_{\hat{x}} D(\hat{x})\|_2$ measures the local slope steepness of $D$ at $\hat{x}$, subtracting $1$ and squaring penalizes slopes that are either too steep ($> 1$) or overly flat ($< 1$), and the coefficient $\lambda$ (typically $\lambda = 10$) sets how strictly this unit-slope rule is enforced.

By anchoring $\|\nabla_{\hat{x}} D(\hat{x})\|_2$ smoothly near $1$ across the interpolated space between real and generated data, WGAN-GP keeps the Critic's gradients well-behaved everywhere—neither saturating to zero nor exploding—stopping the Generator from exploiting unpenalized blind spots and delivering reliable convergence alongside crisp sample quality.

> [!summary] Key Takeaways from Section 9.2
> - Vanilla GAN failure modes—vanishing gradients, mode collapse (losing up to $72\%$ of modes), and minimax oscillations—stem directly from saturating binary cross-entropy and flat JS divergence on disjoint distributions.
> - Stabilization remedies include Wasserstein loss, unrolled GANs, minibatch discrimination, input noise injection, and spectral normalization.
> - Earth Mover's Distance (EMD) measures physical transport effort rather than overlap, providing continuous, non-saturating gradients across disjoint supports; via Kantorovich–Rubinstein duality, WGAN replaces the bounded binary Discriminator with an unbounded $1$-Lipschitz **Critic**.
> - **WGAN-GP** replaces brittle weight clipping with a smooth gradient penalty on straight-line interpolations $\hat{x}$ (typically with $\lambda = 10$), robustly enforcing the $1$-Lipschitz constraint.

With the mathematical stability of the adversarial game understood and tamed, our story turns from *stability* to **scale and control**. How do we architect deep convolutional GANs that generate sharp high-resolution images reliably, and how do we steer the Generator so it produces exactly what we want—specific classes, cross-domain translations without paired data, or cleanly disentangled semantic sliders? Section 9.3 explores the four landmark architectures that solved those challenges.

---

# 9.3 Advanced GAN Architectures

Once training stability is mathematically understood, two immediate practical questions take center stage. First, how do we scale GANs from tiny toy vectors to crisp, high-resolution images without convolutional training collapsing? Second, how do we move from passively drawing random images out of thin air to **controlling** what the Generator produces—requesting a chosen object class, translating images across visual domains without paired examples, or independently dialing semantic factors like rotation, stroke thickness, or facial expression? This section examines four landmark architectures that answered those questions one by one.

## Deep Convolutional GANs (DCGANs)

Early GAN implementations relied on fully connected (multi-layer perceptron) networks. Flattening a 2D image into a 1D vector throws away spatial neighborhood structure and explodes parameter counts, causing dense GANs to struggle badly on complex visual datasets. To bridge adversarial game theory and modern computer vision, Radford and colleagues introduced **Deep Convolutional GANs (DCGANs)**, replacing fragile dense stacks with a disciplined convolutional blueprint.

### The Four DCGAN Architectural Guidelines

Through extensive experimentation, DCGAN established four concrete architectural constraints that dramatically improved both training stability and image sharpness:

1. **Replace Pooling with Strided Convolutions:** Remove fixed, non-learnable spatial pooling layers (such as max pooling, which discards fine positional coordinates). Instead, use **strided convolutions** in the Discriminator and **transposed (fractional-strided) convolutions** in the Generator so both networks learn their own spatial downsampling and upsampling weights end-to-end.
   - *Watch out for an overloaded term:* in literature and code, **transposed convolution** is frequently nick-named "deconvolution," which is misleading—it is **not** a mathematical inverse operation that reverses a forward convolution! Mechanically, a transposed convolution is a learnable spatial upsampler: conceptually, it inserts empty spacing between input pixels (fractional striding) and slides a learned filter across them so each input cell paints a weighted patch onto a larger output grid. *(One subtle geometric pitfall to watch for when designing these layers is **checkerboard artifacts**: if a transposed convolution's kernel size is not cleanly divisible by its stride, adjacent stamped patches overlap unevenly, leaving faint grid-like patterns on generated images—a nuance you will see handled carefully in our Section 9.5 PyTorch lab.)*
2. **Eliminate Fully Connected Hidden Layers:** Strip out dense hidden layers sitting on top of convolutional feature maps, letting deep, purely convolutional stacks preserve 2D spatial hierarchies directly from input to output.
3. **Apply Batch Normalization to Both Networks:** Insert Batch Normalization (from Weeks 2–3) across both the Generator and Discriminator to normalize intermediate activations to zero mean and unit variance—stabilizing gradient flow, curbing poor initialization effects that can collapse every sample to a single point, and accelerating convergence.
4. **Standardize Activation Functions:**
   - **Generator:** Use $\text{ReLU}$ in all hidden layers for fast, non-saturating forward activations, and $\text{Tanh}$ at the final output layer so generated pixel intensities map cleanly and symmetrically into $[-1, 1]$ (matching normalized real images).
   - **Discriminator:** Use $\text{LeakyReLU}$ across all layers. Unlike standard $\text{ReLU}$—which outputs exact zero for negative pre-activations and can create "dead neurons" that block backpropagation—$\text{LeakyReLU}$ preserves a small negative slope (commonly $0.2$), ensuring non-zero gradients continue flowing backward from $D$ into $G$.

### DCGAN Spatial Pipeline

Tracing the tensor shapes through a classic DCGAN reveals a strikingly symmetric visual pipeline:

- **Generator Path (Upsampling):** Begins with a $100$-dimensional random noise vector $z$, projects and reshapes it into a small, deep spatial feature map, and feeds it through **four transposed convolutional layers**. At each stage, spatial height and width double while channel depth shrinks (expanding from a tiny high-channel core up to $8 \times 8$, $16 \times 16$, $32 \times 32$, and finally $64 \times 64$), transforming the compact latent seed into a crisp $64 \times 64 \times 3$ RGB image.
- **Discriminator Path (Downsampling):** Runs the exact mirror-image hierarchy in reverse. It ingests a $64 \times 64 \times 3$ RGB image and passes it through **four strided convolutional layers** paired with $\text{LeakyReLU}$ activations, progressively halving spatial dimensions while expanding channel depth until a final layer collapses the features into a single scalar real-versus-fake probability.

## Conditional GANs (cGANs)

DCGANs solved visual quality and scaling, yet they remain completely **stochastic** (unconditional): every time you sample a noise vector $z$, you pull a blindfolded draw from the entire dataset distribution with zero control over what appears. What if you specifically want an image of a cat, or exclusively the handwritten digit `'7'`?

### Conditioning Both Networks

**Conditional GANs (cGANs)** add direct user control by feeding an extra **conditioning variable** $y$—most commonly a class label, though $y$ can equally be an attribute vector or even another image—into **both** networks simultaneously.

Pause and ask: *why must we pass $y$ to the Discriminator as well, rather than only to the Generator?* Imagine handing $G$ the request $y = \text{"7"}$ while keeping $D$ completely blind to $y$. Then $G$ could ignore $y$ altogether and draw a gorgeous `'3'`—and a blind $D$ would happily certify that `'3'` as a realistic digit! Injecting $y$ into both players closes that loophole completely:

- **In the Generator:** The label embedding $y$ is concatenated directly with the random noise vector $z$ right before the first layer, steering spatial synthesis toward class $y$ from the ground up.
- **In the Discriminator:** The exact same label $y$ is fused alongside the image features (either concatenated as an extra spatial channel—as we will code in Section 9.5—or merged into a hidden layer) for joint inspection. Now the detective runs a **two-part audit**: (1) does this image look visually realistic, **and** (2) does it genuinely match the requested label $y$? A flawless `'3'` paired with the label $y = \text{"7"}$ gets flagged immediately as fake.

> [!abstract] Definition: Conditional GAN (cGAN) Minimax Objective
> Conditioning both $G$ and $D$ on auxiliary information $y$ modifies the standard minimax game to
> $$
> \min_{G} \max_{D} V(D, G) = \mathbb{E}_{x \sim p_{\text{data}}(x)}[\log D(x \mid y)] + \mathbb{E}_{z \sim p_z(z)}[\log(1 - D(G(z \mid y) \mid y))]
> $$

Read the conditioning bar `|` in plain English: $G(z \mid y)$ denotes the synthetic image produced from random seed $z$ *given* target condition $y$, while $D(x \mid y)$ denotes the Discriminator's estimated probability that image $x$ is a genuine training sample *given* that it claims to belong to condition $y$.

### Scaling the Conditional Paradigm

This remarkably clean conditioning recipe scales far beyond simple digit labels and serves as the direct foundation for several landmark vision systems:

- **BigGAN:** Large-scale, class-conditional synthesis of high-resolution natural imagery across hundreds of object categories.
- **Pix2Pix:** **Paired image-to-image translation**, where the conditioning input $y$ is an entire source image rather than a scalar class label—especially effective when preserving fine, minute spatial details, such as translating aerial satellite imagery into detailed street-map representations.
- **Latent Space Manipulation:** Guided, attribute-aware image editing across structured visual domains.

## CycleGAN: Unpaired Cross-Domain Image Translation

Supervised image-to-image translation systems like Pix2Pix achieve crisp, pixel-accurate conversions, yet they carry one steep data prerequisite: they rely on **paired training data**. Pause to distinguish **paired** versus **unpaired** image translation clearly:

- In **paired translation** (such as Pix2Pix), every training input $x_i$ comes with an exact, pixel-for-pixel ground-truth partner $y_i$—for instance, a photograph aligned pixel-by-pixel with its exact architectural sketch, or a satellite photo matched precisely to the street map of the same city block.
- In **unpaired translation**, you have no matched pairs at all—only two separate, unordered folders of images, such as **Domain $X$** (1,000 random photos of horses) and **Domain $Y$** (1,000 random photos of zebras), with zero one-to-one correspondence between any individual horse and any individual zebra.

In the real world, collecting aligned pairs is often expensive, labor-intensive, or physically impossible (you cannot photograph the exact same horse standing in the exact same meadow pose as a zebra).

### Dual Architecture for Unpaired Domains

**CycleGAN** eliminates the paired-data requirement altogether by setting up a symmetric **dual architecture** that learns to translate smoothly in both directions at once:

- **Two Generators:** $G: X \to Y$ translates images from domain $X$ into domain $Y$ (horse $\to$ zebra), while $F: Y \to X$ translates images back from domain $Y$ into domain $X$ (zebra $\to$ horse).
- **Two Discriminators:** $D_Y$ distinguishes real domain-$Y$ images from translated outputs $G(x)$, while $D_X$ distinguishes real domain-$X$ images from translated outputs $F(y)$.

### Cycle-Consistency Constraint

Wait—stop and spot the obvious loophole! Without paired ground-truth targets, the adversarial loss on $D_Y$ only demands that $G(x)$ look like *some* convincing zebra. What stops $G$ from completely ignoring the input horse's posture, size, and sunny meadow background and simply outputting the exact same stock photograph of a zebra for every horse you feed it?

CycleGAN's breakthrough answer is the **cycle-consistency constraint**. Think of how round-trip language translation works: if you translate an English sentence into French, and then translate that French sentence straight back into English, you ought to recover your original English sentence unchanged. CycleGAN enforces the exact same round-trip integrity on images: if $G$ throws away the input horse's pose when painting zebra stripes, then the reverse generator $F$ has no way of knowing which pose to recreate when translating back to Domain $X$!

> [!abstract] Definition: Cycle-Consistency Constraint and Loss
> Given generators $G: X \to Y$ and $F: Y \to X$, **cycle consistency** requires that translating an image to the target domain and back reconstructs the original input:
> $$
> F(G(x)) \approx x \quad \text{(Forward Cycle Consistency)}
> $$
> $$
> G(F(y)) \approx y \quad \text{(Backward Cycle Consistency)}
> $$
> Mathematically, this is enforced via a bidirectional reconstruction loss added alongside the two standard adversarial losses:
> $$
> \mathcal{L}_{\text{cyc}}(G, F) = \mathbb{E}_{x \sim p_{\text{data}}(x)}\big[\|F(G(x)) - x\|_1\big] + \mathbb{E}_{y \sim p_{\text{data}}(y)}\big[\|G(F(y)) - y\|_1\big]
> $$

Look at every piece of $\mathcal{L}_{\text{cyc}}(G, F)$ in plain English. The first term averages the **$L_1$ (mean absolute) pixel difference** $\|F(G(x)) - x\|_1$ across real domain-$X$ images after completing the forward loop $X \to Y \to X$; the second term symmetrically measures $\|G(F(y)) - y\|_1$ across real domain-$Y$ images completing the backward loop $Y \to X \to Y$. (Using $L_1$ distance rather than squared $L_2$/MSE error penalizes pixel discrepancies linearly instead of encouraging blurry averages, keeping round-trip reconstructions sharper.) Optimizing both adversarial losses together with bidirectional cycle-consistency forces $G$ and $F$ to preserve the underlying geometric pose and scene structure while swapping only the target domain's visual style—without a single paired training image.

## InfoGAN: Unsupervised Disentangled Representation Learning

Let us step back and trace how much control we have gained so far. Conditional GANs gave us targeted generation *provided* we supply explicit human labels $y$; CycleGAN transferred styles across domains *provided* we sort images into two domain collections. Now ask a bolder question: what if we have a single **unlabeled** dataset with zero annotations—can we force the Generator's internal latent space to organize itself into clean, human-interpretable sliders automatically?

In a standard GAN, the random noise vector $z$ operates as an opaque, **entangled** black box: every single coordinate of $z$ controls a messy jumble of unrelated visual features simultaneously. Nudging one coordinate of $z$ hoping to add facial hair might accidentally alter skin tone, lighting angle, and age all at once. **Disentanglement** means separating those hidden factors of variation so each individual control coordinate governs one distinct, interpretable semantic attribute cleanly.

### Structured Latent Decomposition and Mutual Information

**InfoGAN** achieves unsupervised disentanglement by splitting the Generator's input vector into two purposefully different components:

- **Incompressible noise $z$:** Captures unstructured, messy stochastic variation (such as subtle pixel-level quirks or minor background noise).
- **Structured latent code $c$:** Dedicated to clean, independent, interpretable semantic factors—such as digit rotation angle, stroke thickness, or facial expression.

Once again, spot the loophole immediately: if we simply hand $(z, c)$ to $G$, nothing in the standard minimax game stops $G$ from completely ignoring $c$ and synthesizing every image exclusively from $z$!

InfoGAN closes that loophole by borrowing a core quantity from information theory: **mutual information**, written $I(c; G(z, c))$. Pause to flag an important conceptual distinction—**mutual information versus linear correlation**. Ordinary Pearson correlation only detects straight-line linear relationships between two numbers; two variables linked by a complex nonlinear curve (or a mapping from a scalar angle $c$ to a $28 \times 28$ rotated image) can have zero linear correlation while being strongly dependent. **Mutual information** $I(X; Y)$, by contrast, measures *any* statistical dependence—linear or wildly nonlinear—quantifying exactly how much uncertainty (entropy) about $X$ vanishes once you observe $Y$.

Here, if $G$ ignores $c$, then the generated image $G(z, c)$ is statistically independent of $c$ and $I(c; G(z, c)) = 0$. Conversely, forcing $I(c; G(z, c))$ to be large demands that the generated image contain clear, unmistakable visual evidence of the exact code $c$ that created it—automatically nudging each dimension of $c$ to claim a distinct, prominent visual concept (like tilt or stroke width) with zero human supervision.

### InfoGAN Objective and Auxiliary Network $Q$

> [!abstract] Definition: InfoGAN Regularized Minimax Objective
> InfoGAN augments the standard GAN minimax objective with a mutual information regularization term weighted by hyperparameter $\lambda > 0$:
> $$
> \min_{G} \max_{D} V_I(D, G) = V(D, G) - \lambda \, I\big(c; G(z, c)\big)
> $$

Check the sign carefully: $V(D, G)$ is the ordinary adversarial game value, $\lambda > 0$ controls how strongly we weight disentanglement against raw realism, and the **minus sign** is essential—because the Generator *minimizes* $V_I(D, G)$, subtracting $\lambda \, I(c; G(z, c))$ drives $G$ to **maximize** the mutual information $I(c; G(z, c))$.

There is just one mathematical hurdle: computing $I(c; G(z, c))$ exactly requires knowing the intractable true **posterior distribution** $P(c \mid x)$ (the exact probability of latent code $c$ given image $x$). InfoGAN sidesteps that intractability cleanly by adding a lightweight **auxiliary network $Q$** acting as a structural decoder:

- $Q$ shares all of its early convolutional backbone layers with the Discriminator $D$, adding only a tiny parallel output head at negligible computational cost.
- Given a synthetic image $G(z, c)$, $Q$ outputs an approximate posterior distribution $Q(c \mid G(z, c))$ trying to guess back the exact structured code $c$ that generated that image.

Think of $G$ and $Q$ as playing a cooperative game of visual charades inside the larger adversarial game against $D$: $G$ paints the meaning of code $c$ cleanly onto the image so $Q$ can read $c$ right back off the pixels. Training $G$ and $Q$ jointly maximizes a tractable lower bound on $I(c; G(z, c))$, letting the network automatically discover disentangled, human-interpretable knobs that let us steer visual attributes step by step.

| Architecture | Core Problem Addressed | Key Structural / Objective Innovation | Primary Application |
| :--- | :--- | :--- | :--- |
| **DCGAN** | Unstable, low-resolution dense GANs | Strided/transposed convs, no FC hidden layers, BatchNorm, ReLU/Tanh ($G$) & LeakyReLU ($D$) | Stable, high-fidelity unconditional image synthesis |
| **cGAN** | No user control over generated output | Injects conditioning label $y$ into both $G(z \mid y)$ and $D(x \mid y)$ | Class-targeted synthesis, foundation for BigGAN & Pix2Pix |
| **CycleGAN** | Paired translation datasets are scarce or impossible | Dual $(G, F)$ and $(D_X, D_Y)$ with bidirectional cycle-consistency loss $F(G(x)) \approx x$ | Unpaired cross-domain image translation (e.g., horse $\leftrightarrow$ zebra) |
| **InfoGAN** | Entangled, black-box latent space $z$ | Splits input into $(z, c)$; maximizes $I(c; G(z, c))$ using auxiliary decoder $Q$ | Unsupervised discovery of disentangled semantic factors |

> [!summary] Key Takeaways from Section 9.3
> - **DCGANs** make deep visual GAN training stable through four principled convolutional rules (strided/transposed convolutions, no dense hidden layers, BatchNorm, standardized ReLU/Tanh/LeakyReLU activations).
> - **Conditional GANs** enable targeted generation by feeding conditioning variable $y$ into both $G$ and $D$ for joint realism-and-label auditing, underpinning advanced models like BigGAN and Pix2Pix.
> - **CycleGAN** achieves unpaired image-to-image translation via two generators, two discriminators, and bidirectional $L_1$ cycle-consistency ($F(G(x)) \approx x$ and $G(F(y)) \approx y$).
> - **InfoGAN** achieves unsupervised disentanglement by partitioning inputs into $(z, c)$ and maximizing mutual information $I(c; G(z, c))$ via a shared-backbone auxiliary decoder $Q$.

Yet even after mastering convolutional stability, conditional control, unpaired translation, and unsupervised disentanglement, every GAN family we have met so far shares one stubborn blind spot. Even InfoGAN's auxiliary head $Q$ only recovers the small semantic code $c$ from *synthetic* images—none of these models gives us a true inverse encoder that takes an arbitrary *real* image $x$ and maps it backward into the full latent space $z$. Section 9.4 closes that gap.

---

# 9.4 Adversarial Encoders and GAN Summary

Across all the architectures we have explored so far—vanilla GANs, WGANs, DCGANs, cGANs, CycleGAN, and even InfoGAN—one fundamental structural asymmetry remains. Let us pinpoint what is missing compared with Week 8's autoencoders and VAEs, and see how closing that gap transforms GANs into full-fledged unsupervised representation learners and anomaly detectors.

## The Missing Inverse Mapping in Standard GANs

Recall from Section 9.1 that a standard GAN is a **one-way street**. Its Generator smoothly maps a low-dimensional random seed $z$ forward into a sharp, high-dimensional image $x = G(z)$. Unlike Week 8's Variational Autoencoder—which paired a decoder $p_\theta(x \mid z)$ with an inference encoder $q_\phi(z \mid x)$—a vanilla GAN has **no inverse mapping mechanism** to travel backward from an existing real image $x$ to its corresponding latent code $z$.

Why does this one-way limitation hurt in practice? Because without an Encoder, a standard GAN cannot compress a *real* input image into a compact semantic feature vector. That leaves a major gap for downstream tasks: you cannot directly feed real images into a vanilla GAN to extract features for classification, run semantic similarity retrieval (matching images by nearest neighbors in latent space), or edit a real photograph by nudging its latent coordinates.

## Bidirectional GANs (BiGAN)

**Bidirectional GANs (BiGANs)** eliminate this one-way bottleneck by introducing a third neural network alongside the Generator and Discriminator, building a complete two-way bridge between data space $\mathcal{X}$ and latent space $\mathcal{Z}$. Notice how this also reunites the two meanings of **latent vector $z$** we flagged in Section 9.1: in BiGAN, $z$ acts both as the prior noise seed feeding $G$ *and* as the encoder-inferred representation $E(x)$ extracted from real data!

### Three-Network Bidirectional Architecture

BiGAN coordinates three interacting networks:

1. **Generator ($G$):** Maps random latent seeds $z \sim p_z(z)$ forward into synthetic data samples $G(z)$.
2. **Encoder ($E$):** Maps real data samples $x \sim p_{\text{data}}(x)$ backward into low-dimensional latent representations $E(x)$.
3. **Joint Discriminator ($D$):** Here sits BiGAN's core architectural breakthrough. Rather than grading an image $x$ in isolation, $D$ inspects **joint data–latent pairs** $(x, z)$ drawn from two competing paths:
   - **Encoder Path (Real Data Tuple):** $(x, E(x))$, pairing a genuine image from the dataset with the latent code produced by the Encoder.
   - **Generator Path (Synthetic Data Tuple):** $(G(z), z)$, pairing a forged image produced by the Generator with the exact random seed that created it.

Pause and notice something subtle and clever: $E$ never directly sees $G(z)$, and $G$ never directly sees $E(x)$! Yet because $D$ examines *both* the image and the latent code together as a single pair, $D$ can catch any mismatch between what an image depicts and what its paired latent code claims—forcing $E$ and $G$ into lockstep indirectly.

### Joint Adversarial Training and Functional Inversion

How do all three networks optimize together? Crucially, the Encoder $E$ and Generator $G$ do **not** fight each other. Instead, **$E$ and $G$ cooperate as a single team against the Discriminator $D$** inside one unified minimax game.

> [!abstract] Definition: BiGAN Minimax Objective
> The Generator $G$, Encoder $E$, and Joint Discriminator $D$ optimize the adversarial objective
> $$
> \min_{G, E} \max_{D} V(D, E, G) = \mathbb{E}_{x \sim p_{\text{data}}(x)}\big[\log D(x, E(x))\big] + \mathbb{E}_{z \sim p_z(z)}\big[\log\big(1 - D(G(z), z)\big)\big]
> $$

Read both expectation terms just as we did in Section 9.1, now upgraded to joint tuples: $D(x, E(x))$ is the Discriminator's estimated probability that a pair came from the real Encoder path (which $D$ pushes toward $1$), while $D(G(z), z)$ is its estimated probability for a synthetic Generator pair (which $D$ pushes toward $0$). Meanwhile, the $(G, E)$ team minimizes $V(D, E, G)$ together so both joint distributions merge until $D$ is reduced to coin-flipping ($0.5$) on every pair.

This joint alignment triggers a remarkable mathematical payoff at equilibrium.

> [!theorem] BiGAN Nash Equilibrium Inversion Property
> At the optimal Nash equilibrium of the BiGAN minimax game, the joint distributions of $(x, E(x))$ and $(G(z), z)$ match identically, and the Encoder $E$ becomes the **functional inverse** of the Generator $G$ almost everywhere:
> $$
> E \approx G^{-1} \quad \Longleftrightarrow \quad E(G(z)) \approx z \quad \text{and} \quad G(E(x)) \approx x
> $$

Why must $E$ become the inverse of $G$ without ever training $E(G(z))$ directly with a reconstruction loss? Think through a quick concrete check. Suppose the Generator maps seed $z_0$ to a specific image $x_0 = G(z_0)$, placing the pair $(x_0, z_0)$ on the Generator path. If the Encoder mapped that exact same image $x_0$ to a *different* latent vector $z_1 = E(x_0) \neq z_0$, then the Encoder path would produce $(x_0, z_1)$ while the Generator path produces $(x_0, z_0)$—and an optimal Discriminator would immediately tell the two paths apart! The *only* way both joint distributions can match everywhere at Nash equilibrium is if $E(x_0) = z_0$, forcing $E$ and $G$ to invert one another almost everywhere.

Notice too what is completely absent from this entire training pipeline: **human labels**. No class annotations enter the objective at any stage; rich, semantically structured inverse encodings emerge purely from the joint adversarial game, making BiGAN entirely **unsupervised**.

## Applications of Bidirectional Adversarial Encoders

Because BiGAN bridges data space and latent space in both directions without supervision, it unlocks two flagship real-world applications.

### Unsupervised Feature Learning and Latent Manipulation

Unlike domain-specific heuristics that bake in hand-crafted assumptions (such as 2D grid locality or sequential order), BiGAN's minimax objective makes **no structural assumptions** about the input data type. Consequently, the latent representations $E(x)$ it discovers generalize cleanly across diverse data modalities.

Once trained, the Encoder's outputs act as "free representations" that can be plugged straight into downstream **classification** and **retrieval** pipelines without requiring labeled pretraining data. Furthermore, because the bidirectional latent space captures genuine high-dimensional semantics, you can map two real photographs $x_1$ and $x_2$ into latent codes $E(x_1)$ and $E(x_2)$, smoothly blend between them, and pass the intermediate codes through $G$ for smooth **interpolation** and controlled editing of specific visual attributes. Empirically, BiGAN representations have proved competitive with state-of-the-art self-supervised learning methods on standard image classification benchmarks.

### Unsupervised Anomaly Detection

BiGAN's second prominent application flows directly from its round-trip reconstruction ability. Train BiGAN exclusively on *normal* (healthy/benign) examples so $E$ and $G$ learn to invert one another tightly across the normal data manifold. At test time, take any incoming sample $x$, encode it to $E(x)$, immediately decode it back to $G(E(x))$, and measure the **reconstruction error** between $x$ and $G(E(x))$:

- **Normal (In-Distribution) Samples:** Lie on the training manifold where $E$ and $G$ were jointly aligned, so the round trip $x \to E(x) \to G(E(x))$ reproduces the input faithfully with **low reconstruction error**.
- **Anomalous (Out-of-Distribution) Samples:** Fall outside the normal manifold learned during training—imagine a brain MRI containing an unseen lesion or a suspicious network traffic burst. The Encoder projects that unfamiliar input onto the closest "normal" latent code, and the Generator reconstructs a normal-looking counterpart, producing a **high reconstruction error**.

That round-trip discrepancy serves directly as an unsupervised **anomaly detection score**, flagging outliers without ever needing labeled anomaly examples during training. Published as *Efficient GAN-Based Anomaly Detection*, this BiGAN framework has been validated successfully in high-stakes domains including **MRI medical imaging** and **network intrusion detection** datasets.

## Module 9 Synthesis: GAN Evolution and Perspective

Stepping back across the entire module reveals a tight, cause-and-effect engineering story. We started with **game theory** (zero-sum payoff matrices, von Neumann's Minimax Theorem, and Nash equilibria) and translated it into the **standard GAN alternating training loop**. Confronting its built-in pathologies—vanishing gradients from saturating binary cross-entropy and flat JS divergence, mode collapse, and minimax oscillations—led directly to **Wasserstein GANs** (Earth Mover's Distance, Kantorovich–Rubinstein duality, $1$-Lipschitz Critics, and **WGAN-GP**). Once stability was addressed, we scaled visual generation and gained fine-grained control through **DCGANs** and **cGANs**, broke free of paired supervision with **CycleGAN**, unlocked unsupervised semantic disentanglement with **InfoGAN**, and finally built a two-way feature bridge with **BiGAN**.

Viewed in the wider landscape of deep generative modeling, GANs stand alongside VAEs (Week 8) and Transformers as one of the foundational pillars that launched modern generative AI—especially for razor-sharp visual synthesis. Even as newer generative paradigms have emerged, mastering the adversarial mechanism and the major industry-relevant GAN families (especially DCGANs, cGANs, WGAN-GP, and BiGANs) remains essential, and pushing adversarial models toward even higher-resolution and multi-modal synthesis continues as an active research frontier.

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
> - Standard GANs are one-way generators ($z \to x$) lacking an inverse mapping for extracting latent representations from real inputs.
> - **BiGAN** adds an Encoder $E$ and trains a Joint Discriminator over data–latent pairs $(x, E(x))$ and $(G(z), z)$, teaming $E$ and $G$ together against $D$ until $E \approx G^{-1}$ almost everywhere at Nash equilibrium.
> - BiGAN enables fully unsupervised **feature learning** (competitive with self-supervised benchmarks) and **anomaly detection** via round-trip reconstruction error (validated on MRI imaging and network intrusion datasets).

With the full theoretical arc of GANs now in place, it is time to get our hands dirty in PyTorch. In Section 9.5, we fuse the convolutional architecture rules of **DCGAN** with the label-injection mechanism of **cGAN** to build, train, and inspect a Conditional DCGAN on the exact same MNIST dataset you used for VAEs in Week 8.

---

# 9.5 Experiential Learning: Conditional DCGAN (cDCGAN) for Targeted MNIST Digit Synthesis

In this hands-on lab (`Module_9_EL_.ipynb`), we translate theory directly into PyTorch code by building a **Conditional Deep Convolutional GAN (cDCGAN)** from scratch—fusing the convolutional stability rules of **DCGAN** with the class-guided control of **cGAN** (Mirza & Osindero, 2014).

## Problem Framing and Objectives

Unconditional DCGANs transform random noise vectors into crisp synthetic digits, yet they give us zero control over *which* digit comes out—every draw samples blindly across all ten MNIST classes. By feeding class labels into both the Generator and the Discriminator, a **cDCGAN** lets us synthesize rows of any chosen digit class on demand without ever altering trained weights.

Notice a deliberate pedagogical bridge from Week 8's lab: we run on the exact same **MNIST** dataset and PyTorch `DataLoader` scaffolding we used for Variational Autoencoders. Keeping the dataset and data-loading pipeline identical lets you contrast VAE and GAN implementations—and their distinct loss dynamics—head-to-head on the exact same $28 \times 28$ handwritten digits.

This lab carries out four concrete engineering tasks:

1. Build a `ConditionalGenerator` combining transposed convolutions with learned class-label embeddings.
2. Build a `ConditionalDiscriminator` combining strided convolutions with spatial label feature maps.
3. Configure and run the alternating minimax training loop using Binary Cross-Entropy Loss (`nn.BCELoss`) and Adam optimizers on MNIST.
4. Perform targeted, class-conditioned synthesis to generate a grid of synthetic samples for a chosen digit class (digit `7`).

## Environment Setup and Data Pipeline

First, we import PyTorch, `torchvision`, and Matplotlib, pin the random seed (`42`) for reproducible weight initialization and noise draws, and select GPU or CPU execution.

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

Next, we construct the MNIST training `DataLoader`. Pay close attention to the two-step preprocessing pipeline inside `transforms.Compose`:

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

Why does `transforms.Normalize((0.5,), (0.5,))` matter so much here? First, `ToTensor()` rescales raw 8-bit grayscale intensities from $[0, 255]$ into $[0, 1]$. Next, `Normalize((0.5,), (0.5,))` applies the affine transformation $\frac{x - 0.5}{0.5} = 2x - 1$, remapping every real pixel symmetrically from $[0, 1]$ into $[-1, 1]$. Remember DCGAN Guideline 4 from Section 9.3: our Generator ends with a `nn.Tanh()` activation, whose outputs naturally live in $(-1, 1)$. Aligning the real dataset's pixel range directly with the Generator's output range ensures the Discriminator compares real and fake images on an identical scale and accelerates adversarial convergence.

## Conditional Generator and Discriminator Architectures

A reassuring engineering truth makes GAN implementation far less intimidating than its game-theoretic reputation: neither network uses exotic custom layers—both `ConditionalGenerator` and `ConditionalDiscriminator` are standard PyTorch convolutional `nn.Module` architectures coupled through an adversarial loss.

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

Let us unpack every PyTorch GAN idiom at work inside these two classes so you can read the code line by line:

- **Class Conditioning via `nn.Embedding` and Channel Concatenation (`ConditionalGenerator`):** Instead of hard-coding static one-hot vectors, `nn.Embedding(10, 10)` creates a learnable lookup table that maps each integer class label $y \in \{0, \dots, 9\}$ to a $10$-dimensional continuous vector refined by backpropagation. Calling `.unsqueeze(2).unsqueeze(3)` reshapes that `(B, 10)` embedding into a 4D spatial tensor `(B, 10, 1, 1)` so `torch.cat([z, lbl_emb], dim=1)` can stack it directly along the channel dimension alongside the random noise tensor $z$ of shape `(B, 100, 1, 1)`—producing a unified `(B, 110, 1, 1)` input.
- **Transposed Convolution Arithmetic (`ConvTranspose2d`):** Recall from Section 9.3 that transposed convolutions perform learnable spatial upsampling with output size $H_{\text{out}} = (H_{\text{in}} - 1)s - 2p + k$ (for stride $s$, padding $p$, and kernel size $k$). Notice how setting `bias=False` avoids redundant bias weights right before `BatchNorm2d` (which already includes a learned shift parameter), and trace the clever second layer (`kernel_size=3, stride=2, padding=1`):
  - Layer 1 ($1 \to 4$): $(1 - 1)\cdot 1 - 0 + 4 = 4$.
  - Layer 2 ($4 \to 7$): $(4 - 1)\cdot 2 - 2 + 3 = 7$—landing precisely on $7 \times 7$ so that two clean doublings via `kernel_size=4, stride=2, padding=1` ($7 \to 14 \to 28$, where kernel $4$ is evenly divisible by stride $2$, helping curb checkerboard artifacts!) hit MNIST's exact $28 \times 28$ resolution. The final layer omits `BatchNorm2d` and finishes with `nn.Tanh()` so pixel intensities stay smoothly bounded in $(-1, 1)$.
- **Spatial Label Injection (`ConditionalDiscriminator`):** To let convolutional filters inspect image strokes and the claimed class label simultaneously at every pixel coordinate, `nn.Embedding(10, 28 * 28)` maps each integer label into a $784$-dimensional learned vector that `.view(-1, 1, 28, 28)` reshapes into a $28 \times 28$ spatial map. Concatenating it with the $1$-channel grayscale digit creates a $2$-channel input `(B, 2, 28, 28)`. Two strided `Conv2d` layers with `LeakyReLU(0.2, inplace=True)` (preserving a $0.2$ negative slope so gradients never die) halve spatial dimensions from $28 \to 14 \to 7$—omitting BatchNorm on the very first layer so raw input statistics remain intact—and a final $7 \times 7$ convolution collapses the $7 \times 7$ feature grid to a single $1 \times 1$ logit squeezed through `nn.Sigmoid()` and flattened via `.view(-1, 1)` into a `(B, 1)` real-versus-fake probability.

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

With both architectures defined, we instantiate `netG` and `netD`, pair them with `nn.BCELoss()` and separate Adam optimizers (`lr=0.0002`, `betas=(0.5, 0.999)`), and execute the alternating two-step training loop from Section 9.1.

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

Four subtle PyTorch idioms inside this loop directly implement the theory from Sections 9.1 and 9.2:

1. **Mapping `nn.BCELoss()` to the Minimax Objective:** Binary Cross-Entropy computes $-\big[t \log \hat{p} + (1 - t)\log(1 - \hat{p})\big]$ for target $t \in \{0, 1\}$ and predicted probability $\hat{p}$. Passing `real_targets` ($t = 1$) gives `lossD_real` $= -\log D(x \mid y)$, while passing `fake_targets` ($t = 0$) gives `lossD_fake` $= -\log(1 - D(G(z \mid y) \mid y))$. Summing them yields `lossD` $= -V(D, G)$, so minimizing `lossD` via `optD.step()` is mathematically identical to maximizing $V(D, G)$!
2. **Detaching Fakes (`fake_imgs.detach()`) During $D$'s Update:** Without `.detach()`, PyTorch's autograd graph stays wired all the way back into `netG`, wasting computation computing gradients through `netG` during `lossD.backward()` and risking gradient leakage. Calling `.detach()` snips `fake_imgs` cleanly off `netG`'s computation graph, enforcing the "freeze $G$, train $D$" rule in one method call.
3. **Non-Saturating Generator Objective & Implicitly Frozen $D$:** Right after `optD.step()`, we pass the *un-detached* `fake_imgs` back into the freshly updated `netD` and call `lossG = criterion(out_fake_g, real_targets)`. Labeling fakes with `real_targets` ($t = 1$) computes $-\log D(G(z \mid y) \mid y)$—directly implementing the **non-saturating Generator loss** from Section 9.2 (maximizing $\log D(G(z \mid y))$ instead of minimizing the flat $\log(1 - D(G(z \mid y)))$) for crisp early gradients! And notice how `netD` stays frozen during this step: `lossG.backward()` routes chain-rule gradients *through* `netD` back into `netG`, while calling only `optG.step()` (and never `optD.step()`) leaves `netD`'s weights untouched.
4. **Balanced Adam Hyperparameters (`lr=0.0002`, `betas=(0.5, 0.999)`):** Pairing matched learning rates (`0.0002`) with a reduced first-moment momentum parameter ($\beta_1 = 0.5$ instead of PyTorch's standard $0.9$) keeps Adam's velocity from overshooting across rapidly shifting minimax loss surfaces, stabilizing training and helping prevent mode collapse.

**Executed Training Output (CPU, 2 Epochs):**

| Epoch | Discriminator Loss (`Loss D`) | Generator Loss (`Loss G`) |
| :---: | :---: | :---: |
| `1 / 2` | `1.1197` | `0.7335` |
| `2 / 2` | `1.1137` | `0.7527` |

**Analyzing the Metrics:** To anchor these numbers intuitively, recall from Section 9.1 that at pure coin-flipping Nash equilibrium ($D = 0.5$ everywhere), `Loss D` would sit at $-2\log(0.5) = \log 4 \approx 1.3863$ and `Loss G` at $-\log(0.5) = \log 2 \approx 0.6931$. Over these two quick CPU demonstration epochs, `Loss D` edges gently downward (`1.1197` $\to$ `1.1137`) while `Loss G` ticks slightly upward (`0.7335` $\to$ `0.7527`), sitting right in a healthy, non-collapsed adversarial regime where neither player has completely crushed the other. Because MNIST is relatively large for CPU execution, $2$ epochs serves primarily as a functional sanity check verifying that both networks update smoothly without diverging; as highlighted during the review session, training for more epochs (e.g., $5$ to $10+$ epochs) and tuning hyperparameters is necessary to push image sharpness higher and achieve tighter adversarial balance.

## Class-Conditioned Digit Synthesis and Visualization

Once `netG` is trained, generating a targeted row of digits requires zero weight updates. Look closely at the four inference steps inside `generate_conditional_digits`:

1. Call `netG.eval()` to switch PyTorch's BatchNorm layers from training mode to evaluation mode so they use stable running statistics rather than single-batch statistics *(remembering our Section 9.2 terminology check: here "mode" refers to PyTorch's layer behavior flag, not a statistical mode of the data distribution!)*.
2. Wrap sampling in `with torch.no_grad():` to disable autograd graph tracking and save memory/compute.
3. Draw $10$ independent noise vectors `z = torch.randn(...)` (varying handwriting style) while pinning every label to the requested digit via `torch.full((num_samples,), target_class, ...)` (here `target_class=7`).
4. Invert the dataset normalization via `(fake_imgs + 1) / 2.0`, mapping `Tanh` pixel values from $[-1, 1]$ cleanly back to $[0, 1]$ for Matplotlib grayscale rendering.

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

> [!figure] Figure Placeholder: Conditional Generation Grid — 10 synthetic grayscale MNIST samples generated by `netG` conditioned on `target_class=7`

## Key Practical Takeaways

- **Label Embedding Fusion:** Concatenating continuous label embeddings with $z$ in the Generator and projecting them into spatial feature maps in the Discriminator provides explicit class guidance throughout every convolutional layer.
- **Normalization Matching:** Scaling real images to $[-1, 1]$ aligns the dataset directly with the Generator's final `Tanh` activation range, accelerating adversarial convergence.
- **Adversarial Balance:** Pairing matched learning rates (`0.0002`) with a reduced Adam momentum ($\beta_1 = 0.5$) between $D$ and $G$ curbs oscillations and mitigates mode collapse during conditional training.
- **Targeted Synthesis Without Retraining:** At inference time (`netG.eval()` + `torch.no_grad()`), varying $z$ while fixing `labels` produces diverse stylistic variations of any requested digit class on demand.

> [!summary] Key Takeaways from Section 9.5
> - The PyTorch cDCGAN combines DCGAN's convolutional blueprint with Mirza & Osindero's label conditioning across both `ConditionalGenerator` and `ConditionalDiscriminator`.
> - Practical training stability depends on matching $[-1, 1]$ data normalization to `Tanh`, detaching fake samples during $D$'s update, using the non-saturating `real_targets` loss for $G$, and setting balanced Adam parameters (`lr=0.0002`, $\beta_1=0.5$).
> - While $2$ CPU epochs validate the end-to-end pipeline (`Loss D`: `1.1197` $\to$ `1.1137`; `Loss G`: `0.7335` $\to$ `0.7527`), additional epochs are required for crisp visual convergence.

Looking ahead to **Week 10 (Diffusion Models)**, pause to appreciate the grand trade-off our generative journey has uncovered so far. Week 8's VAEs delivered rock-solid likelihood stability and full mode coverage, yet struggled with visual blur; Week 9's GANs proved that neural networks can synthesize razor-sharp imagery without explicit likelihoods, yet even with WGAN-GP, DCGAN discipline, and tuned Adam momentum, their two-player minimax tightrope remains notoriously delicate and forever shadowed by mode collapse. Week 10 asks whether we can finally get the best of both worlds—recovering calm, single-objective likelihood-style training stability while surpassing GANs in both photorealistic fidelity and mode diversity by learning to reverse gradual Gaussian noise corruption one small step at a time.

---

# Skeleton Index

## 9.1 Introduction to GANs and Their Training Process

### Mathematical Preliminaries: Game Theory Foundations

**Strategic Interaction and Normal-Form Zero-Sum Games**
- Explain the visual trade-off of likelihood-based VAE reconstruction losses that motivates adversarial generative modeling.
- Distinguish between the everyday notion of a game and its mathematical definition as strategic interaction.
- Describe the normal-form representation (game matrix) and explain how strategy sets and payoff functions determine outcomes.
- Define a two-player zero-sum game mathematically and explain why it models pure adversarial conflict using a single payoff function.

**Adversarial Mindset: Maximin and Minimax Strategies**
- Explain the assumption of player rationality in an adversarial zero-sum setting.
- Define and write the mathematical expressions for both the maximin strategy and the minimax strategy.
- Contrast what each player optimizes under maximin versus minimax logic.

**Von Neumann's Minimax Theorem and Saddle Points**
- State von Neumann's Minimax Theorem and define the Value of the Game.
- Outline the three-step procedure for solving a finite two-player zero-sum game and describe the geometry of a saddle point.
- Contrast pure (deterministic) strategies with mixed (randomized) strategies, and explain how equilibrium is guaranteed when no pure saddle point exists.

**Nash Equilibrium and Stability**
- Define Nash equilibrium formally, explain its zero-regret interpretation under unilateral deviation, and contrast it with a standard single-loss minimum.
- State the relationship between minimax strategies and Nash equilibrium in two-player zero-sum games.
- Trace the strategic cycle by which rational players arrive at a self-enforcing equilibrium.
- Summarize the three core game-theoretic pillars relevant to adversarial deep learning.

### Generative Adversarial Networks: Philosophy and Architecture

**Analysis by Synthesis and the Counterfeiter–Detective Analogy**
- Contrast discriminative models with generative models operating under the analysis-by-synthesis paradigm.
- Explain the counterfeiter–detective analogy for GANs and describe the continuous adversarial feedback loop.
- List major real-world image applications of GANs and contrast GANs conceptually with variational autoencoders (VAEs).

**The Generator Network**
- State the objective, input prior, and output mapping of the Generator $G$.
- Contrast the meaning of the latent vector $z$ in a standard GAN versus in Week 8's autoencoders and VAEs.
- Explain the two key mathematical and operational properties of the Generator regarding invertibility and forward-pass inference.

**The Discriminator Network**
- State the objective, output range, and interpretation of the Discriminator $D$.
- Explain why viewing the Discriminator as an adaptive, learned loss function improves upon static pixel-wise metrics such as MSE.

### The Minimax Objective and Alternating Training Loop

**Adversarial Value Function**
- Distinguish the meaning of the game-theoretic value function $V(D, G)$ from other uses of the symbol $V$ across deep learning (attention and reinforcement learning).
- Write the full minimax objective function for a standard GAN and define every distribution and expectation symbol appearing in it.
- Interpret both expectation terms in $V(D, G)$ from the opposing perspectives of $D$ and $G$.
- State the output behavior of $D(x)$ at theoretical Nash equilibrium and explain why it occurs.

**Operational Alternating Training Pipeline**
- Walk through the two alternating steps of the GAN training loop, specifying which network's weights are frozen and how gradients flow through both networks in each step.

## 9.2 Training Challenges and Wasserstein GANs

### Core Failure Modes in Vanilla GAN Training

**Vanishing Gradients**
- Explain the counter-intuitive condition on the Discriminator ("The Perfection Trap") that triggers vanishing gradients in a vanilla GAN.
- Analyze the gradient behavior of the standard minimax Generator loss with respect to the Discriminator logit when fakes are confidently rejected, and contrast it with the non-saturating Generator loss.
- Define the Jensen–Shannon (JS) divergence in terms of KL divergence, connect it to optimal-Discriminator GAN training, and analyze its value and gradient when $P_r$ and $P_g$ have disjoint supports.

**Mode Collapse**
- Distinguish the statistical meaning of a *mode* in generative modeling from PyTorch execution modes.
- Define mode collapse and trace the mechanism by which the Generator falls into this failure mode on a multi-modal dataset.
- Describe the empirical impact of mode collapse on data distribution coverage and compare it with VAE behavior.

**Training Instability and Oscillations**
- Explain why simultaneous minimax optimization causes persistent oscillations rather than steady convergence under standard gradient descent.

### Stabilization Techniques for Adversarial Training

- Explain the mechanism by which each stabilization technique mitigates GAN training failures: Wasserstein loss, unrolled GANs, minibatch discrimination, input noise injection (including its caveat), and spectral normalization.
- Map each core GAN failure mode to its underlying root cause and corresponding stabilization remedies.

### Wasserstein GANs (WGAN) and Earth Mover's Distance

**Why Jensen–Shannon Divergence Fails**
- Explain geometrically why JS divergence fails to provide usable gradient information for separated probability distributions.

**The Earth Mover's (Wasserstein) Distance**
- Define the Earth Mover's Distance (Wasserstein-1 metric) both intuitively (via the dirt-pile analogy) and mathematically, identifying every term in the optimal-transport expression.
- Contrast how EMD and JS divergence behave on two separated 1D point-mass distributions, and summarize the mathematical and geometric advantages of EMD for training generative models.

**Kantorovich–Rubinstein Duality and the Critic**
- Explain why directly computing optimal transport in high dimensions is intractable and state Kantorovich–Rubinstein duality.
- State and interpret the Lipschitz condition required for Kantorovich–Rubinstein duality, and explain what happens to the dual objective if this constraint is removed.
- Contrast a vanilla GAN's binary **Discriminator** with a WGAN's continuous **Critic** in terms of output activation, range, and saturation behavior.

**Enforcing the 1-Lipschitz Constraint: Weight Clipping vs. WGAN-GP**
- Explain how early WGAN weight clipping attempts to enforce the Lipschitz constraint and why it causes optimization bottlenecks.
- Write the full WGAN-GP Critic objective function, define the interpolated sampling points $\hat{x}$ and the gradient variable being differentiated, and state the typical value of the penalty hyperparameter $\lambda$.
- Explain how the gradient penalty stabilizes Critic gradients across the data space.

## 9.3 Advanced GAN Architectures

### Deep Convolutional GANs (DCGANs)

**The Four DCGAN Architectural Guidelines**
- Explain why early fully connected GANs struggled on complex image datasets.
- State all four architectural constraints established by Radford et al. for DCGANs (covering spatial resizing, hidden layers, normalization, and activation choices in both networks).
- Clarify the mechanism of transposed (fractional-strided) convolutions versus mathematical deconvolution, and explain what causes checkerboard artifacts.

**DCGAN Spatial Pipeline**
- Trace the spatial and channel transformations through both the DCGAN Generator upsampling path and the Discriminator downsampling path.

### Conditional GANs (cGANs)

**Conditioning Both Networks**
- State the limitation of unconditional DCGANs that Conditional GANs address.
- Explain why the conditioning variable $y$ must be supplied to both $G$ and $D$, describe how it is fused into each network, and write the conditional minimax objective.
- Explain the two-part audit enforced by the conditional Discriminator.

**Scaling the Conditional Paradigm**
- Identify major downstream architectures and applications built on conditional GANs, including the specific use case highlighted for Pix2Pix.

### CycleGAN: Unpaired Cross-Domain Image Translation

**Dual Architecture for Unpaired Domains**
- Contrast paired image-to-image translation (e.g., Pix2Pix) with unpaired translation in CycleGAN.
- Describe the dual generator–discriminator architecture of CycleGAN across domains $X$ and $Y$.

**Cycle-Consistency Constraint**
- Explain why adversarial losses alone are insufficient for unpaired translation and motivate cycle consistency using the round-trip language-translation analogy.
- Write the forward and backward cycle-consistency conditions and the bidirectional cycle-consistency reconstruction loss, justifying the choice of distance norm and explaining how it preserves scene content without paired supervision.

### InfoGAN: Unsupervised Disentangled Representation Learning

**Structured Latent Decomposition and Mutual Information**
- Explain the entanglement limitation of the latent vector $z$ in standard GANs and define disentanglement.
- Describe how InfoGAN decomposes the Generator input and explain why maximizing mutual information prevents $G$ from ignoring the structured code.
- Contrast mutual information with linear (Pearson) correlation.

**InfoGAN Objective and Auxiliary Network $Q$**
- Write the regularized InfoGAN minimax objective and explain the sign of the mutual information term.
- Explain why exact mutual information is intractable and how the auxiliary network $Q$ (sharing backbone layers with $D$) approximates it efficiently.
- Compare DCGAN, cGAN, CycleGAN, and InfoGAN across the problem solved, key innovation, and primary application.

## 9.4 Adversarial Encoders and GAN Summary

### The Missing Inverse Mapping in Standard GANs

- Explain why a standard GAN is a "one-way street" compared with VAEs and identify the downstream tasks this limitation prevents.

### Bidirectional GANs (BiGAN)

**Three-Network Bidirectional Architecture**
- Identify the three networks in a BiGAN and describe how the BiGAN Joint Discriminator differs structurally from a standard GAN Discriminator.
- Specify the exact joint data–latent tuples produced by the Encoder path and the Generator path, and explain how $D$ aligns $E$ and $G$ indirectly.

**Joint Adversarial Training and Functional Inversion**
- Write the BiGAN minimax objective and explain how $E$, $G$, and $D$ interact during training.
- State the functional inversion property achieved at BiGAN's optimal Nash equilibrium, sketch intuitively why matching the joint distributions forces inversion, and explain why the entire process is unsupervised.

### Applications of Bidirectional Adversarial Encoders

**Unsupervised Feature Learning and Latent Manipulation**
- Explain why BiGAN latent features transfer broadly across domains and list their downstream uses in classification, retrieval, interpolation, and attribute editing.

**Unsupervised Anomaly Detection**
- Explain step by step how BiGAN performs unsupervised anomaly detection via round-trip reconstruction error, contrasting normal (in-distribution) versus anomalous (out-of-distribution) inputs.
- Identify the two real-world validation domains cited for *Efficient GAN-Based Anomaly Detection*.

### Module 9 Synthesis: GAN Evolution and Perspective

- Trace the conceptual evolution of GANs across Module 9 from game theory to adversarial encoders, summarizing the core limitation addressed, defining mechanism, and primary use case of each GAN family.

## 9.5 Experiential Learning: Conditional DCGAN (cDCGAN) for Targeted MNIST Digit Synthesis

### Problem Framing and Objectives

- State the limitation of unconditional DCGANs addressed by the Module 9 lab and list the four core implementation tasks.
- Explain the pedagogical benefit of reusing the same MNIST dataset and PyTorch `DataLoader` workflow as the Week 8 VAE lab.

### Environment Setup and Data Pipeline

- Describe the MNIST preprocessing pipeline (`ToTensor` followed by `Normalize`) and explain why matching real pixel scaling to the Generator's final activation range accelerates training.

### Conditional Generator and Discriminator Architectures

- Explain how `ConditionalGenerator` fuses learned class embeddings (`nn.Embedding`) with random noise $z$, why `bias=False` precedes `BatchNorm2d`, and trace the transposed-convolution spatial upsampling dimensions to reach MNIST's $28 \times 28$ resolution.
- Explain how `ConditionalDiscriminator` projects class labels into spatial feature channels and trace its strided-convolution downsampling stages to produce a scalar probability.

### Adversarial Training Loop and Executed Metrics

- Explain how `nn.BCELoss` on real and fake targets maps mathematically to maximizing the adversarial value function $V(D, G)$.
- Explain why calling `.detach()` on generated images is required during the Discriminator update.
- Explain how the Generator loss is formulated with `nn.BCELoss` to avoid early gradient saturation while leaving Discriminator weights unchanged.
- Explain how the Adam learning rate and first-moment momentum settings promote adversarial balance and mitigate mode collapse.
- Interpret the observed two-epoch CPU training trend between `Loss D` and `Loss G` relative to theoretical equilibrium benchmarks, and explain what changes are needed for sharper visual convergence.

### Class-Conditioned Digit Synthesis and Visualization

- Outline the inference-time procedure for generating a grid of synthetic samples conditioned on a single target digit class without altering model weights, explaining the roles of evaluation mode, `torch.no_grad()`, label pinning, and pixel denormalization.

### Key Practical Takeaways

- Summarize the four core engineering takeaways from implementing and training a cDCGAN in PyTorch.
- Contrast the generative modeling trade-offs across VAEs (Week 8) and GANs (Week 9), and explain the motivation leading into Diffusion Models (Week 10).
