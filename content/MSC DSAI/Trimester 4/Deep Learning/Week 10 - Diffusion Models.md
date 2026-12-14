Across Weeks 8 and 9, we watched deep generative modeling wrestle with an uncomfortable tug-of-war. Variational Autoencoders (Week 8) gave us stable, likelihood-based training through the Evidence Lower Bound (ELBO) and smooth latent spaces, yet their reconstructions tended to blur across fine details. Generative Adversarial Networks (Week 9) delivered razor-sharp photorealism in a single forward pass, yet demanded a precarious minimax balancing act haunted by training instability and mode collapse.

Week 10 completes the generative triad with **Diffusion Models**—a family that resolves that trade-off by learning to sculpt structured data out of pure noise one tiny, mathematically tractable step at a time. Better yet, diffusion models do not ask you to start from scratch architecturally: they weave together three tools you already know well—Week 3's **U-Net**, Week 5's **sinusoidal positional embeddings** and **cross-attention**, and Week 8's **reparameterization trick** and **latent compression**. We begin with the fixed forward noising process (`10.1`), turn the Markov chain backward to derive Denoising Diffusion Probabilistic Models (`10.2`), break past the pixel-space compute wall with Latent Diffusion, Classifier-Free Guidance, and ControlNet (`10.3`), compare the entire generative triad alongside scientific applications (`10.4`), and wire a working DDPM in PyTorch on MNIST (`10.5`).

# 10.1 Introduction to Diffusion Models and the Forward Diffusion Process

## The Diffusion Paradigm: Destroy Slowly, Learn to Rebuild

If VAEs tried to generate images by squeezing them through a compressed bottleneck and GANs tried to generate them by pitting two rival networks against each other in an adversarial game, diffusion models take a radically different—and surprisingly gentle—route. To understand how a diffusion model *creates* structure, we first have to watch how it *destroys* structure.

The core intuition comes straight from **non-equilibrium statistical physics** (and non-equilibrium thermodynamics), the branch of physics that studies how ordered physical systems naturally dissolve into higher **entropy**—meaning greater disorder and randomness—over time. Picture dropping a single bead of ink into a glass of clear water. At the first instant, the ink sits in a crisp, recognizable shape. Moment by moment, random molecular collisions scatter the pigment outward until nothing remains except a uniform, featureless cloud.

Diffusion models turn this physical dissolution into a clean, two-phase generative framework:

1. **The Forward Process (Destroying Structure):** Starting from a clean, real data sample $x_0$, we repeatedly sprinkle in small amounts of Gaussian noise over $T$ discrete **timesteps**, creating a sequence of progressively grainier states $x_1, x_2, \dots, x_T$. By step $T$, all trace of the original image has vanished and $x_T$ is indistinguishable from pure random static. Crucially, *no neural network is needed for this phase*—it is completely fixed, mathematically tractable, and analytically transparent because we control the exact noise added at every step.
2. **The Reverse Process (Denoising to Creation):** If forward diffusion is ink dissolving into water, reverse diffusion is the remarkable feat of running that movie backward—pulling diffused pigment back together into a sharp, coherent picture. This is where deep learning enters. We train a neural network—classically a **U-Net** denoted $\epsilon_\theta(x_t, t)$—to look at a noisy image $x_t$ together with its corruption index $t$ and predict the exact noise component embedded inside it. Subtracting a carefully scaled portion of that predicted noise nudges the image one small step closer to cleanliness. Repeating that nudge across all $T$ steps gradually carves a high-fidelity sample out of random static, guided by **learned score functions** that track the underlying **data manifold** and push each iterate uphill toward realistic images.

Two terms in that description deserve an immediate check because you have seen them before with different jobs:

- **Timestep $t$ (Not Clock Time):** In Week 4's recurrent networks (and again in Week 11's Reinforcement Learning), $t$ indexes chronological time—words arriving in a sentence or actions unfolding in an environment. In diffusion models, $t \in \{0, 1, \dots, T\}$ has nothing to do with real-world time; it is simply a **corruption-level dial**, running from $t = 0$ (a pristine real sample) to $t = T$ (pure random noise).
- **U-Net (Repurposed from Segmentation to Noise Prediction):** In Week 3, you met the U-Net as a pixel-level semantic segmentation network that mapped an input image to a mask of object classes. Here, the exact same symmetric encoder–decoder backbone with skip connections is repurposed to take a noisy image $x_t$ and output a pixel-aligned tensor of the exact same shape—representing the predicted noise field $\epsilon_\theta(x_t, t)$ rather than class masks.

And what do **data manifold** and **learned score function** mean in plain English? Think of the space of all possible pixel grids: almost every random combination of pixel intensities looks like meaningless television snow, while genuine natural images (faces, digits, landscapes) occupy a thin, intricately curved lower-dimensional surface embedded inside that vast space—the **data manifold**. A **score function** is the gradient of the log probability density with respect to the image pixels: geometrically, it is a compass needle at every noisy point $x_t$ pointing uphill toward higher-density regions of the data manifold. Predicting the injected noise turns out to be directly proportional to estimating that compass direction.

> [!note] The Core Duality of Diffusion
> Every diffusion model rests on a clean division of labor: the **forward process** systematically increases entropy through fixed, parameter-free mathematical equations, while the **reverse process** restores signal through learned neural network weights $\theta$.

Before deriving each piece in detail, it helps to preview the three mathematical pillars that tie the entire diffusion framework together:

- **The Variance Schedule ($\beta_t$):** A predefined list of small positive numbers controlling exactly how much Gaussian noise enters at each timestep $t$. Common implementations use **linear** or **cosine** schedules so that structure erodes smoothly across the timeline rather than disappearing all at once.
- **The Reparameterization Trick (Closed-Form Direct Sampling):** Instead of adding noise in a slow loop $t$ times during training, we can leap straight from the clean image $x_0$ to any noisy state $x_t$ in one vectorized step using a cumulative signal-retention factor $\bar{\alpha}_t$:
  $$
  x_t = \sqrt{\bar{\alpha}_t}\, x_0 + \sqrt{1 - \bar{\alpha}_t}\, \epsilon, \quad \epsilon \sim \mathcal{N}(0, I)
  $$
  Here $\epsilon$ is a random tensor of independent standard Gaussian noise (mean $0$, variance $1$), matching the dimensions of $x_0$.
- **The Simplified Training Objective:** Rather than fighting an adversarial minimax battle, the network simply minimizes the average squared difference—mean squared error (MSE)—between the true injected noise $\epsilon$ and its prediction $\epsilon_\theta(x_t, t)$:
  $$
  \mathcal{L}_{\text{simple}} = \mathbb{E}_{t, x_0, \epsilon}\!\left[\left\|\epsilon - \epsilon_\theta(x_t, t)\right\|^2\right]
  $$
  There is no discriminator and no adversarial tug-of-war—just steady, well-behaved regression on noise.

## Why Diffusion Models Overtook GANs

For several years, the Generative Adversarial Networks we studied in Week 9 held the undisputed crown for photorealistic image synthesis. Yet if you remember training GANs, you also remember how delicate they were—tuning learning rates, nursing vanishing gradients, and praying the Generator and Discriminator did not destabilize each other. Why has modern generative AI pivoted so decisively toward diffusion models? Four structural advantages explain the shift:

1. **Training Stability:** GANs rely on a volatile two-player zero-sum game between a Generator and a Discriminator. If either network pulls ahead too quickly, gradients deteriorate and training collapses—often causing **mode collapse**, where the Generator stubbornly produces only a narrow handful of repetitive patterns. Diffusion models discard the adversarial game altogether. Because a single neural network solves a straightforward regression problem against known ground-truth noise, convergence is smooth, predictable, and free of mode collapse.
2. **Explicit Likelihood (Tractable Density Estimation):** Diffusion models provide tractable density estimation, allowing us to track probability densities quantitatively along the noising and denoising trajectory. GANs, by contrast, are implicit, likelihood-free models whose true data distribution is notoriously difficult to evaluate rigorously.
3. **Superior Quality and Diversity:** On complex, high-resolution, and highly diverse datasets, diffusion models achieve both stronger perceptual fidelity and broader sample diversity than GANs, faithfully covering the entire data distribution without dropping rare modes.
4. **An Elegant, Direct Objective:** Fragile minimax objectives are replaced by a clean score-based denoising loss—plain mean squared error on predicted noise.

> [!note] Choosing Between GANs and Diffusion in Practice
> Although diffusion models decisively outperform GANs on complex, highly diverse datasets, GANs are not obsolete. In simpler, lower-complexity generation scenarios where single-pass inference speed matters most, practitioners may still prefer GANs; diffusion shines when dataset complexity, diversity, and perceptual fidelity are paramount.

## Formal Mechanics of the Forward Diffusion Process

With the big-picture motivation in place, let us formalize the forward corruption step by step. Every generative model shares the same overarching mathematical mandate: learn how to map a simple, well-understood probability distribution—such as standard isotropic Gaussian noise—onto a complex, structured real-world data manifold. The forward diffusion process builds the exact mathematical bridge connecting those two worlds in reverse.

Its pipeline rests on three clean components:

- **Input:** A real data sample $x_0$ drawn from the empirical data distribution $q(x_0)$.
- **Process:** A fixed, non-learned **Markov chain** that incrementally corrupts structure across $T$ discrete timesteps.
- **Output:** A sequence of progressively noisier latent states $x_1, x_2, \dots, x_T$, where the final state $x_T$ approximates **standard isotropic Gaussian noise** $\mathcal{N}(0, I)$.

Let us make sure two foundational probability terms here are crystal clear. First, **isotropic Gaussian noise** $\mathcal{N}(0, I)$ means every pixel/coordinate is drawn independently from a bell curve centered at mean $0$ with variance $1$; the covariance matrix is the identity matrix $I$ (ones along the diagonal, zeros everywhere else), so noise spreads equally in all directions with zero correlation between pixels. Second, a **Markov chain** satisfies the **Markov property**: each state $x_t$ depends *only* on its immediate predecessor $x_{t-1}$ and never directly on the earlier history $x_0, x_1, \dots, x_{t-2}$. That memoryless structure keeps the forward math clean, modular, and memory-efficient—and it is the exact same Markov property you will see again in Week 11 when we study Markov Decision Processes (MDPs), where an agent's next state depends solely on its current state and action.

> [!abstract] Definition: Forward Diffusion Transition Kernel
> Given a predefined variance schedule $\{\beta_t\}_{t=1}^{T}$ consisting of small positive numbers $0 < \beta_t < 1$, each single forward transition from $x_{t-1}$ to $x_t$ is defined by the Gaussian transition kernel:
> $$
> q(x_t \mid x_{t-1}) = \mathcal{N}\!\left(x_t;\; \sqrt{1 - \beta_t}\, x_{t-1},\; \beta_t I\right)
> $$
> where $q$ denotes the fixed forward distribution, $\beta_t$ is the noise variance injected at step $t$, and $I$ is the identity covariance matrix.

Pause and read the two parameters inside $\mathcal{N}(\cdot)$ carefully—they carry an elegant built-in safeguard. The first parameter, the mean $\sqrt{1 - \beta_t}\, x_{t-1}$, slightly **shrinks** the previous image toward zero, while the second parameter, the covariance $\beta_t I$, **injects fresh isotropic Gaussian noise** of variance $\beta_t$. Why shrink $x_{t-1}$ by $\sqrt{1 - \beta_t}$ instead of simply adding noise directly to $x_{t-1}$? Check the total variance: if $x_{t-1}$ already has variance $1$, multiplying it by $\sqrt{1 - \beta_t}$ scales its variance to $(\sqrt{1 - \beta_t})^2 = 1 - \beta_t$. Adding independent noise of variance $\beta_t$ yields a combined variance of $(1 - \beta_t) + \beta_t = 1$. That gentle shrinkage prevents the pixel values from exploding as noise accumulates over hundreds of steps, guaranteeing that the distribution converges cleanly to a unit-variance Gaussian $\mathcal{N}(0, I)$ rather than drifting off to infinity.

How small should $\beta_t$ be? Keeping every individual step tiny ensures that structure dissolves gradually—a condition that, as we will see in Section 10.2, is essential for making each reverse step learnable by a neural network. In a standard **linear schedule** over $T = 1000$ timesteps, $\beta_t$ ramps smoothly from $\beta_1 = 10^{-4}$ (one ten-thousandth) up to $\beta_T = 0.02$ (two hundredths). **Cosine schedules** provide an alternative smooth curve that reshapes how rapidly signal decays across the $T$-step timeline.

## Closed-Form Direct Sampling and Signal Decay

Now put on your deep learning engineer hat and imagine training this model on millions of images. Suppose during a training iteration we want to show the network a noisy image at step $t = 500$—or $t = 732$. If we relied literally on the step-by-step transition kernel $q(x_t \mid x_{t-1})$, we would have to sample $x_1$, then $x_2$, then $x_3$, looping sequentially through $499$ (or $731$) intermediate tensors just to prepare a single training example! Executing hundreds of sequential noising operations inside every mini-batch would make training impossibly slow.

Fortunately, Gaussian distributions enjoy a wonderful algebraic property: a weighted sum of independent Gaussians is still Gaussian. As a result, the entire Markov chain telescopes into a single closed-form jump from $x_0$ straight to any timestep $t$. To write it cleanly, we introduce two compact symbols derived purely from the fixed schedule $\beta_t$:

$$
\begin{aligned}
\alpha_t &= 1 - \beta_t \\
\bar{\alpha}_t &= \prod_{s=1}^{t} \alpha_s
\end{aligned}
$$

Read both symbols in plain English: $\alpha_t$ is the **per-step signal retention factor** (the fraction of variance preserved from step $t-1$ to step $t$, since $\beta_t$ is the fraction replaced by noise), and $\bar{\alpha}_t$ (pronounced "alpha-bar sub $t$") is the **cumulative signal retention factor** obtained by multiplying $\alpha_1 \cdot \alpha_2 \cdots \alpha_t$ all the way from step $1$ up to step $t$. Because the schedule $\{\beta_t\}$ is fixed before training starts, the entire vector of $\bar{\alpha}_t$ values can be precomputed once in milliseconds.

> [!theorem] Closed-Form Forward Sampling (Reparameterization Shortcut)
> For any timestep $t \in \{1, \dots, T\}$, the noisy state $x_t$ conditioned directly on the clean input $x_0$ follows the closed-form Gaussian distribution:
> $$
> q(x_t \mid x_0) = \mathcal{N}\!\left(x_t;\; \sqrt{\bar{\alpha}_t}\, x_0,\; (1 - \bar{\alpha}_t) I\right)
> $$
> Equivalently, applying the **reparameterization trick** with standard Gaussian noise $\epsilon \sim \mathcal{N}(0, I)$, we sample $x_t$ directly in one shot via:
> $$
> x_t = \sqrt{\bar{\alpha}_t}\, x_0 + \sqrt{1 - \bar{\alpha}_t}\, \epsilon
> $$

Recognize that **reparameterization trick**? It is the exact same move you learned in Week 8's Variational Autoencoders, where we rewrote a random draw from $\mathcal{N}(\mu, \sigma^2 I)$ as $\mu + \sigma \odot \epsilon$ using a fixed standard normal draw $\epsilon \sim \mathcal{N}(0, I)$. Here, the mean is $\sqrt{\bar{\alpha}_t}\, x_0$ and the standard deviation is $\sqrt{1 - \bar{\alpha}_t}$. Notice again how unit variance is preserved automatically at every single timestep $t$: the squared signal coefficient and squared noise coefficient always sum to exactly one, $\bar{\alpha}_t + (1 - \bar{\alpha}_t) = 1$.

To feel this formula working in real numbers, watch what happens to an image under the standard $T = 1000$ linear schedule ($\beta_1 = 10^{-4}$ to $\beta_{1000} = 0.02$) at three checkpoints:

- **Early corruption ($t = 1$):** Here $\beta_1 = 0.0001$, so $\alpha_1 = \bar{\alpha}_1 = 0.9999$. That gives a signal weight $\sqrt{\bar{\alpha}_1} \approx 0.99995$ and a noise weight $\sqrt{1 - \bar{\alpha}_1} = 0.01$. Your image is $99.995\%$ intact with barely a $1\%$ whisper of static.
- **Midway corruption ($t = 500$):** Multiplying $500$ retention factors slightly below $1$ compounds down to $\bar{\alpha}_{500} \approx 0.078$. Now the signal weight has dropped to $\sqrt{\bar{\alpha}_{500}} \approx 0.28$, while the noise weight has surged to $\sqrt{1 - \bar{\alpha}_{500}} \approx 0.96$—only faint silhouettes of $x_0$ peek through thick grain.
- **Terminal corruption ($t = 1000$):** By the end of the schedule, the cumulative product collapses to $\bar{\alpha}_{1000} \approx 4 \times 10^{-5}$. The signal weight shrinks to $\sqrt{\bar{\alpha}_{1000}} \approx 0.006 \approx 0$ while the noise weight reaches $\sqrt{1 - \bar{\alpha}_{1000}} \approx 1$, leaving pure random noise $\mathcal{N}(0, I)$ regardless of which image $x_0$ we began with.

> [!example] Example: Eliminating the Sequential Training Bottleneck at $t = 500$
> Suppose a diffusion model uses a $T = 1000$ step noise schedule $\{\beta_t\}_{t=1}^{1000}$, and a training loop randomly selects timestep $t = 500$ for a clean training image $x_0$. Compare how $x_{500}$ is obtained under naive sequential Markov simulation versus the closed-form reparameterization shortcut, and explain why this matters at training scale.

**Solution:**
Under naive sequential Markov simulation, generating $x_{500}$ requires applying the transition kernel $q(x_k \mid x_{k-1})$ sequentially for $k = 1, 2, \dots, 500$—meaning $499$ intermediate noisy tensors $x_1, \dots, x_{499}$ must be computed and discarded before finally reaching $x_{500}$. Repeating hundreds of sequential forward steps for every single sample across millions of training images would make large-scale training prohibitively slow.

Using the closed-form shortcut, we precompute the cumulative product $\bar{\alpha}_{500} = \prod_{s=1}^{500} (1 - \beta_s)$ once from the fixed schedule, draw a single standard Gaussian tensor $\epsilon \sim \mathcal{N}(0, I)$, and compute:

$$
x_{500} = \sqrt{\bar{\alpha}_{500}}\, x_0 + \sqrt{1 - \bar{\alpha}_{500}}\, \epsilon
$$

This collapses $500$ sequential Markov steps into $O(1)$—a single vectorized tensor operation—making large-scale diffusion training fast and computationally viable. $\blacksquare$

Stepping back to view the entire trajectory from $t = 0$ to $t = T$, the two scaling weights trace a clean crossover:

- **Signal Decay ($\sqrt{\bar{\alpha}_t} \to 0$):** Because every per-step factor satisfies $\alpha_s = 1 - \beta_s < 1$, multiplying more of them together drives $\bar{\alpha}_t$—and thus the signal weight $\sqrt{\bar{\alpha}_t}$—monotonically down toward $0$ as $t \to T$. The clean input $x_0$ steadily dissolves.
- **Noise Growth ($\sqrt{1 - \bar{\alpha}_t} \to 1$):** Simultaneously, the noise weight $\sqrt{1 - \bar{\alpha}_t}$ climbs monotonically toward $1$, crossing the falling signal curve along the schedule until $x_T \approx \epsilon \sim \mathcal{N}(0, I)$.

Most importantly, none of this controlled destruction goes to waste. Every time we evaluate $x_t = \sqrt{\bar{\alpha}_t}\, x_0 + \sqrt{1 - \bar{\alpha}_t}\, \epsilon$, we instantly fabricate a perfectly labeled **supervised training pair** $(x_t, \epsilon)$: a noisy input image paired with the *exact* noise tensor that corrupted it. Those self-generated supervised pairs—together with the known Gaussian starting distribution $x_T \approx \mathcal{N}(0, I)$—are the exact ingredients we need to train the reverse process in the next section.

> [!summary] Section 10.1 Key Takeaways
> - Forward diffusion is a **fixed, non-learned Markov chain** that gradually destroys image structure with isotropic Gaussian noise over $T$ timesteps via $q(x_t \mid x_{t-1}) = \mathcal{N}(x_t;\; \sqrt{1 - \beta_t}\, x_{t-1},\; \beta_t I)$.
> - The variance schedule $\beta_t$ (linear or cosine, typically $10^{-4} \to 0.02$ over $T = 1000$ steps) controls signal degradation while maintaining unit variance.
> - The **reparameterization shortcut** via $\alpha_t = 1 - \beta_t$ and $\bar{\alpha}_t = \prod_{s=1}^{t} \alpha_s$ enables $O(1)$ one-shot sampling of any $x_t$ from $x_0$, automatically yielding supervised $(x_t, \epsilon)$ training pairs without sequential loops.
> - As $t \to T$, $\sqrt{\bar{\alpha}_t} \to 0$ and $\sqrt{1 - \bar{\alpha}_t} \to 1$, converging to a known standard Gaussian prior $\mathcal{N}(0, I)$.
> - Diffusion models surpass GANs on complex datasets through adversarial-free stability, tractable density estimation, superior quality and diversity, and a simple noise-regression objective.

---

# 10.2 Reverse Diffusion and Denoising Diffusion Probabilistic Models (DDPMs)

## Theoretical Foundations of Reverse Diffusion

In Section 10.1, we built a clean, parameter-free forward machine that dissolves any real image $x_0$ into pure Gaussian static—and gives us exact supervised $(x_t, \epsilon)$ pairs in $O(1)$ time along the way. Now comes the generative heart of the chapter: turning that Markov chain backward so we can start from pure noise and sculpt a realistic image out of thin air.

The reverse diffusion process rests directly on the three guarantees we just proved for the forward chain:

1. The forward corruption is a fixed, non-learned Markov chain governed solely by the variance schedule $\beta_t$.
2. Any intermediate noisy state $x_t$ can be sampled directly from $x_0$ in closed form via $\bar{\alpha}_t$.
3. The terminal state $x_T$ converges to a known, tractable prior distribution: $x_T \approx \mathcal{N}(0, I)$.

At first glance, however, running the chain backward hits a daunting theoretical brick wall. To compute the true reverse transition probability $q(x_{t-1} \mid x_t)$ analytically via Bayes' rule, we would need to know the exact probability density of the entire real-world data distribution $q(x_0)$—the probability of every conceivable natural image in pixel space. For real images, that distribution is completely intractable.

How, then, can a neural network ever hope to invert the chain? The answer lies in a **monumental mathematical breakthrough** from diffusion theory:

> [!theorem] Gaussian Approximation of Reverse Transitions
> When the forward noise variance updates $\beta_t$ at each individual timestep are sufficiently small, the intractable true reverse transition $q(x_{t-1} \mid x_t)$ is closely approximated by a **Gaussian distribution**, which can be parameterized by a neural network $p_\theta(x_{t-1} \mid x_t)$ with learned mean $\mu_\theta(x_t, t)$ and variance $\sigma_t^2 I$ (where $\theta$ denotes the trainable network parameters).

Stop and appreciate why keeping $\beta_t$ tiny changes everything. Asking a neural network to leap directly from pure static $x_T$ to a clean image $x_0$ in one shot would force it to approximate an astronomically tangled, multimodal distribution. By slicing the journey into hundreds of tiny Gaussian steps, each *individual* reverse transition collapses into a simple, well-behaved bell curve that a neural network can readily parameterize. Chaining $T$ of these learned Gaussian Markov steps together smoothly transports pure isotropic noise all the way back onto the intricate real-world data manifold.

## Noise Prediction and the DDPM Simplified Objective

Once we know a neural network can parameterize each Gaussian reverse transition $p_\theta(x_{t-1} \mid x_t)$, an immediate architectural choice arises: *what exact target should the network be trained to output?*

Early approaches asked the network to inspect a noisy image $x_t$ and directly predict the clean original image $x_0$. In practice, guessing a crisp image straight out of heavy noise proved notoriously unstable and pushed the network toward blurry, averaged-out outputs—echoing the same mode-averaging blur we saw in Week 8's VAEs under direct pixel reconstruction.

The landmark 2020 paper by Ho and colleagues—which introduced **Denoising Diffusion Probabilistic Models (DDPMs)**—found a far cleaner and more stable parameterization. Technically, training a diffusion model optimizes a variational lower bound on data log-likelihood (the multi-step cousin of Week 8's ELBO). Ho et al. showed that if we reparameterize the reverse Gaussian mean $\mu_\theta(x_t, t)$ so the neural network $\epsilon_\theta(x_t, t)$ simply predicts the **exact Gaussian noise $\epsilon$** that was injected into $x_0$ to form $x_t$, that intricate variational objective collapses into an astonishingly simple mean squared error loss. Subtracting the predicted noise gently peels away corruption step by step, dramatically stabilizing optimization and yielding far sharper synthesis.

> [!abstract] Definition: Simplified DDPM Training Objective (Ho et al., 2020)
> Given a clean sample $x_0 \sim q(x_0)$, a uniformly sampled timestep $t \sim \text{Uniform}(\{1, \dots, T\})$, and standard Gaussian noise $\epsilon \sim \mathcal{N}(0, I)$, the simplified DDPM objective minimizes the mean squared error (MSE) between the ground-truth noise and the network's noise prediction:
> $$
> \mathcal{L}_{\text{simple}}(\theta) = \mathbb{E}_{t, x_0, \epsilon}\!\left[\left\|\epsilon - \epsilon_\theta\!\left(\sqrt{\bar{\alpha}_t}\, x_0 + \sqrt{1 - \bar{\alpha}_t}\, \epsilon,\; t\right)\right\|^2\right]
> $$

Let us translate every symbol in this deceptively compact formula:

- $\theta$: the learnable weights of our denoising neural network.
- $\mathbb{E}_{t, x_0, \epsilon}[\cdot]$: the expected value (average in practice across mini-batches) over random timesteps $t$, training images $x_0$, and fresh noise draws $\epsilon$.
- $\epsilon$: the ground-truth standard normal noise tensor $\mathcal{N}(0, I)$ sampled during training.
- $\bar{\alpha}_t = \prod_{s=1}^{t}(1 - \beta_s)$: the cumulative signal retention factor controlling the exact blend of image and static at step $t$.
- $x_t = \sqrt{\bar{\alpha}_t}\, x_0 + \sqrt{1 - \bar{\alpha}_t}\, \epsilon$: the closed-form corrupted image handed to the network.
- $\epsilon_\theta(x_t, t)$: the network's predicted noise tensor, which has the exact same height, width, and channels as $x_t$.
- $\|\cdot\|^2$: the squared Euclidean ($L_2$) norm, measuring pixel-wise mean squared error between the true noise and the predicted noise.

Because each training step draws $t$ uniformly across $\{1, \dots, T\}$, a single shared network learns how to denoise across the entire corruption spectrum—from sculpting global structure out of heavy static near $t = T$ down to buffing away faint grain near $t = 1$.

## The Time-Conditioned U-Net Backbone

What neural network architecture actually implements $\epsilon_\theta(x_t, t)$? In standard DDPMs, the workhorse denoiser is a **U-Net**—the symmetric encoder–decoder convolutional network shaped like the letter "U" that you first met in Week 3 for semantic segmentation (and closely related in spirit to Week 8's autoencoders, which also compress and reconstruct visual signals for denoising). Rather than outputting per-pixel segmentation labels, our repurposed U-Net takes a noisy image $x_t$ and outputs a pixel-aligned noise prediction $\epsilon_\theta(x_t, t)$ of the exact same spatial resolution.

Two architectural mechanisms make the U-Net uniquely effective at this job:

- **Multi-Scale Context via Encoder–Decoder + Skip Connections:** As an image moves down the **encoder (downsampling)** path, spatial resolution shrinks while receptive fields widen, letting the network grasp coarse, global semantic layout (such as the overall shape of an object). Moving back up the **decoder (upsampling)** path restores full pixel resolution. **Skip connections** bridge matching resolution scales across the "U," passing crisp local features directly from encoder to decoder so the predicted noise field respects both broad composition and fine-grained pixel texture simultaneously.
- **Sinusoidal Positional Timestep Embeddings:** Think about how differently the U-Net must behave at $t = 900$ (almost pure snow, where only rough silhouettes exist) versus $t = 20$ (nearly clean, where only microscopic grain remains). Because one shared set of weights handles every corruption level, we must tell the U-Net *which* timestep $t$ it is currently looking at. We do this by repurposing Week 5's **sinusoidal positional embeddings**—the same bank of sine and cosine frequencies that Transformers use to encode token positions in a sequence—to encode the scalar noise index $t$ into a rich continuous vector injected into the U-Net's feature maps. That conditioning lets the network adapt seamlessly from aggressive coarse-structure recovery early in reverse sampling to delicate detail refinement at the end.

## DDPM Training and Iterative Sampling Pipelines

Combining our closed-form forward shortcut, the time-conditioned U-Net, and the simplified MSE objective yields two crisp operational loops: a fast, single-step **training loop** and an iterative, $T$-step **sampling (inference) loop**.

### The Active DDPM Training Pipeline

Notice how remarkably lightweight each training iteration is—there are no sequential Markov loops inside backpropagation:

1. Pull a clean image $x_0$ from the data loader.
2. Sample a random timestep uniformly across the schedule, $t \sim \text{Uniform}(\{1, \dots, T\})$ (for example, $T = 1000$).
3. Draw a fresh standard Gaussian noise tensor $\epsilon \sim \mathcal{N}(0, I)$ matching the shape of $x_0$.
4. Jump directly to step $t$ in $O(1)$ time using the closed-form equation $x_t = \sqrt{\bar{\alpha}_t}\, x_0 + \sqrt{1 - \bar{\alpha}_t}\, \epsilon$.
5. Feed $x_t$ along with the sinusoidal embedding of $t$ into the U-Net to obtain the noise prediction $\epsilon_\theta(x_t, t)$.
6. Compute the simplified MSE loss $\|\epsilon - \epsilon_\theta(x_t, t)\|^2$ and update the U-Net parameters $\theta$ via gradient descent until convergence.

### Inference Mode: The Reverse Denoising Update and Langevin Dynamics

Once training converges, we switch to **inference (sampling) mode** to synthesize brand-new images from scratch. We start at the top of the corruption schedule at step $T$ by drawing pure, structureless Gaussian noise $x_T \sim \mathcal{N}(0, I)$. Then, walking backward step by step from $t = T$ down to $t = 1$, we repeatedly apply the **reverse denoising update rule**.

> [!abstract] Definition: DDPM Reverse Denoising Update Step
> At each reverse timestep $t$ (iterating from $T$ down to $1$), the less-noisy state $x_{t-1}$ is sampled from $x_t$ and the U-Net noise prediction $\epsilon_\theta(x_t, t)$ via:
> $$
> x_{t-1} = \frac{1}{\sqrt{\alpha_t}}\!\left(x_t - \frac{1 - \alpha_t}{\sqrt{1 - \bar{\alpha}_t}}\, \epsilon_\theta(x_t, t)\right) + \sigma_t z
> $$
> where $z \sim \mathcal{N}(0, I)$ injects controlled stochasticity scaled by the step standard deviation $\sigma_t$ (with $z = 0$ at the final step $t = 1$).

Do not let the fractions intimidate you—every single piece of this equation has a clear mechanical purpose:

- **Subtracting One Step's Worth of Noise:** Recall that $\epsilon_\theta(x_t, t)$ estimates the *cumulative* standard normal noise inside $x_t$, whose total weight in $x_t$ is $\sqrt{1 - \bar{\alpha}_t}$, while $1 - \alpha_t = \beta_t$ is the small slice of noise variance added specifically at step $t$. The ratio $\frac{1 - \alpha_t}{\sqrt{1 - \bar{\alpha}_t}}$ scales the predicted noise down to just the portion needed for a single reverse step, and subtracting it nudges $x_t$ cleaner.
- **Undoing the Forward Shrinkage:** Remember from Section 10.1 that the forward kernel shrank $x_{t-1}$ by $\sqrt{1 - \beta_t} = \sqrt{\alpha_t}$? Dividing by $\sqrt{\alpha_t}$ (the $\frac{1}{\sqrt{\alpha_t}}$ factor out front) rescales the signal right back up. Together, $\mu_\theta(x_t, t) = \frac{1}{\sqrt{\alpha_t}}\!\left(x_t - \frac{1 - \alpha_t}{\sqrt{1 - \bar{\alpha}_t}}\, \epsilon_\theta(x_t, t)\right)$ is precisely the learned mean of the reverse Gaussian $p_\theta(x_{t-1} \mid x_t)$.
- **Re-injecting Calibrated Noise ($+\sigma_t z$):** Finally, we add fresh standard Gaussian noise $z \sim \mathcal{N}(0, I)$ scaled by $\sigma_t$—except at the very last step $t = 1$, where we set $z = 0$ so the finished image $x_0$ is crisp rather than dusted with leftover static.

Visually, one complete reverse step moves through five clean stations along the denoising track:

1. **Noisy Input:** The current noisy tensor $x_t$ enters the U-Net.
2. **Timestep Embedding:** The sinusoidal positional embedding of $t$ informs the U-Net of the exact noise level.
3. **Predicted Noise Field:** The U-Net outputs its pixel-aligned estimate $\epsilon_\theta(x_t, t)$.
4. **Stochastic Update Step:** The scaled predicted noise is subtracted from $x_t$, rescaled by $1/\sqrt{\alpha_t}$ to form $\mu_\theta(x_t, t)$, and perturbed with controlled stochasticity $\sigma_t z$.
5. **Iterative Convergence to Clean Sample:** Repeating this loop across all $T$ steps progressively transforms pure static $x_T$ into a coherent, high-fidelity synthesized image $x_0$.

That final term $+\sigma_t z$ often sparks a fair question: *why on earth would we sprinkle fresh random noise back in when our whole goal is to remove noise?* The intuition comes from **Langevin dynamics**, a classic sampling method from statistical physics that explores a probability distribution by combining two forces: a deterministic **drift** pushing uphill toward high-probability regions (our learned score direction supplied by subtracting predicted noise) plus a small **random thermal jitter** ($\sigma_t z$). Without that stochasticity, trajectories would settle into dull, over-smoothed averages; adding calibrated noise keeps exploration alive and preserves rich sample diversity across runs.

This end-to-end DDPM recipe—a fixed Gaussian destruction chain, a time-conditioned U-Net trained with simple MSE noise prediction, and a Langevin-like reverse sampling loop—laid the direct architectural foundation for landmark generative systems including **Stable Diffusion**, **DALL-E**, and **Imagen**.

> [!summary] Section 10.2 Key Takeaways
> - Computing the true reverse transition $q(x_{t-1} \mid x_t)$ exactly is intractable, but keeping $\beta_t$ small ensures each reverse step is well-approximated by a learnable Gaussian $p_\theta(x_{t-1} \mid x_t)$.
> - Ho et al.'s (2020) **DDPM** replaces unstable direct $x_0$ prediction with simplified MSE **noise prediction** $\mathcal{L}_{\text{simple}}(\theta)$, turning variational diffusion training into stable regression.
> - A **U-Net** (repurposed from Week 3) paired with **sinusoidal positional timestep embeddings** (repurposed from Week 5) combines multi-scale spatial context with noise-level awareness.
> - Sampling starts from $x_T \sim \mathcal{N}(0, I)$ and iterates the reverse denoising update for $T$ steps, using Langevin-like score guidance plus controlled stochasticity $\sigma_t z$ ($z = 0$ at $t = 1$) to synthesize sharp, diverse images.

---

# 10.3 Latent Diffusion, ControlNet, and Guided Diffusion

## The Pixel-Space Bottleneck

Section 10.2 gave us a complete, rock-solid DDPM pipeline—yet if you try to scale a raw pixel-space DDPM from small benchmark thumbnails up to megapixel photography, you slam directly into two practical walls: **crushing compute cost** and **lack of fine-grained control**. Let us tackle the compute wall first.

Why is pixel-space diffusion so expensive? Because every single reverse denoising step—anywhere from $100$ to $1000$ sequential passes through the U-Net—must process full-resolution RGB tensors. Worse still, an enormous fraction of that computation is wasted reconstructing microscopic, high-frequency pixel fluctuations that the human eye cannot even perceive, rather than focusing capacity on high-level semantic composition.

> [!example] Example: Dimensionality and Compute Overhead of Pixel-Space Diffusion
> Consider training and running a standard pixel-space diffusion model on $1000 \times 1000$ RGB images with up to $T = 1000$ sequential denoising steps. Quantify the raw per-image dimensionality processed at every denoising step and summarize the resulting training and inference bottlenecks.

**Solution:**
Each $1000 \times 1000$ RGB image contains $1000 \times 1000 \times 3 = 3{,}000{,}000$ (three million) scalar pixel values. Because a pixel-space DDPM executes between $100$ and $1000$ sequential forward passes through the U-Net directly on these full-resolution tensors, generating even a single image demands hundreds to thousands of massive tensor evaluations, much of which is spent modeling imperceptible high-frequency pixel clutter. At training scale, a single high-resolution pixel-space run can consume up to **$1000$ GPU days**, rendering pixel-space synthesis prohibitively expensive for both training and real-time inference. $\blacksquare$

## Latent Diffusion Models (LDMs): A Two-Stage Architecture

To break through the pixel-space wall, researchers introduced a clever divide-and-conquer design—one that calls directly back on the autoencoders we studied in Week 8: **Latent Diffusion Models (LDMs)**. Instead of forcing one massive diffusion network to juggle both global semantic layout *and* microscopic pixel detail simultaneously, an LDM splits perceptual compression from iterative generation into two specialized stages.

### Stage 1: Perceptual Compression (The Autoencoder Bottleneck)

In Stage 1, a pre-trained autoencoder uses its encoder $\mathcal{E}$ to compress each high-resolution pixel image $x$ into a much smaller **latent representation** $z = \mathcal{E}(x)$ that remains *perceptually equivalent* to the original, while its decoder $\mathcal{D}$ reconstructs the pixel image via $\hat{x} = \mathcal{D}(z)$. Put simply, Stage 1 strips away redundant, invisible high-frequency pixel noise while faithfully retaining core semantic structure and visual detail.

Notice an important distinction in terminology here—**latent space ($z$)** does not have the exact same shape it had in Week 8:

- In Week 8's standard VAEs, the latent code $z$ was typically a flat 1D bottleneck vector (say, $16$ or $64$ scalars) summarizing an entire image globally.
- In an LDM, $z = \mathcal{E}(x)$ is a **spatially structured 3D feature tensor**—a downsampled 2D spatial grid with latent channels (retaining height, width, and spatial neighborhoods, only at a fraction of pixel resolution). Preserving that 2D grid lets spatial architectures like U-Nets and patch-based transformers operate directly inside latent space!

Three core design choices govern Stage 1:

1. **Variational Autoencoder (VAE):** Produces a **continuous latent space** supporting smooth interpolation—this is the standard perceptual compressor used in latent diffusion pipelines, putting Week 8's smooth-latent strength directly to work.
2. **Vector-Quantized GAN (VQGAN):** An alternative compressor that snaps continuous encoder features to their nearest entries in a learned codebook, representing images as **discrete tokens** rather than continuous vectors; this variant is commonly used in masked generation frameworks.
3. **Frozen Encoder and Decoder During Diffusion Training:** Once Stage 1 finishes training, both the encoder $\mathcal{E}$ and decoder $\mathcal{D}$ are **frozen**. During Stage 2 diffusion training, gradients update only the latent denoising network; at inference time, the frozen decoder $\mathcal{D}$ runs once in a single lightweight pass to lift the final denoised latent back up to full pixel resolution.

### Stage 2: Conditioning and Generation in Latent Space

With images compressed into latent tensors $z$ orders of magnitude smaller than the raw RGB pixel grid, Stage 2 runs the entire forward noising chain and reverse denoising loop directly inside this compact latent space.

Two major architectural innovations power modern Stage 2 latent diffusion:

- **Evolving Denoising Backbones (U-Net $\to$ DiT):** Classic latent diffusion systems deploy a convolutional **U-Net** inside latent space. More recent state-of-the-art architectures have transitioned from convolutional U-Nets to **Diffusion Transformers (DiTs)**, replacing the convolutional backbone with Week 5's Transformer blocks for vastly superior mathematical scalability as model and dataset sizes grow.
- **Cross-Attention Conditioning:** How do we steer a latent diffusion model using natural-language prompts or other modalities? Conditioning signals—such as **text embeddings from CLIP** (a pre-trained vision–language encoder that maps images and text descriptions into a shared semantic vector space)—are injected into the denoiser at every resolution level via **cross-attention** layers. Notice how **cross-attention** from Week 5 is repurposed across modalities here: whereas Week 5's translation decoder used cross-attention so target-language words could attend to source-language words, here the **Queries ($Q$)** come from spatial patches of the noisy latent image tensor while the **Keys ($K$)** and **Values ($V$)** come from the text prompt's token embeddings. At every denoising step, cross-attention matches visual regions to semantic words, guiding the latent trajectory directly toward the requested scene.

> [!summary] The Efficiency Leap of Latent Diffusion
> By compressing once with a frozen VAE or VQGAN and running all iterative denoising inside the compact latent tensor space, LDMs drastically slash GPU compute without sacrificing state-of-the-art fidelity. Production systems built on this paradigm—such as **Stable Diffusion** and **FLUX**—can synthesize $50{,}000$ samples in minutes and run directly on consumer-grade GPUs.

## Guided Diffusion: Steering Generation Without Retraining

An unconditional diffusion model can synthesize remarkably crisp images, yet completely at random—like asking an artist to paint "something realistic" without naming a subject. **Conditional generation** anchors the reverse denoising trajectory to a target class label $y$, natural-language text prompt $c$, or structural control map.

That brings us to the central **guidance problem**: *How can we steer a diffusion model's denoising trajectory forcefully toward a specific target without retraining the entire generative model from scratch?* Solving this problem sparked a clear three-stage evolution—from **Classifier Guidance**, to **Classifier-Free Guidance (CFG)**, to **ControlNet**—and it helps to keep the three terms distinct: *Classifier Guidance* recruits a separate external classifier network, *Classifier-Free Guidance* blends conditional and unconditional predictions from one network, and the *guidance scale* ($w$ or $s$) is the scalar knob controlling how aggressively inference amplifies prompt adherence.

### Classifier Guidance

The earliest steering approach, **Classifier Guidance**, exploits an elegant identity from **Bayes' rule**. Start with Bayes' rule for the conditional density of a noisy image $x_t$ given target class $y$: $p(x_t \mid y) = \frac{p(y \mid x_t)\, p(x_t)}{p(y)}$. Taking logarithms converts multiplication and division into addition and subtraction, $\log p(x_t \mid y) = \log p(x_t) + \log p(y \mid x_t) - \log p(y)$. When we then take the gradient $\nabla_{x_t}$ with respect to the image pixels to obtain the **score**, the constant prior term $\log p(y)$ vanishes completely because it does not depend on $x_t$, leaving two clean additive pieces:

> [!theorem] Bayes' Rule Factorization for Classifier Guidance
> The score of the conditional distribution $p(x_t \mid y)$ for a target class $y$ decomposes into the unconditional score plus the gradient of a classifier's log-likelihood:
> $$
> \nabla_{x_t} \log p(x_t \mid y) = \nabla_{x_t} \log p(x_t) + \nabla_{x_t} \log p(y \mid x_t)
> $$

Geometrically, at every reverse step the unconditional diffusion score $\nabla_{x_t} \log p(x_t)$ nudges $x_t$ toward *any* realistic image, while an external classifier inspects $x_t$ and adds its gradient $\nabla_{x_t} \log p(y \mid x_t)$—acting like a compass boost that bends the trajectory specifically toward class $y$.

In practice, however, Classifier Guidance comes with two heavy drawbacks:

- **External Noise-Aware Classifier Overhead:** Because the classifier must evaluate heavily corrupted intermediate images $x_t$ across the entire schedule, an ordinary clean-image classifier fails completely. You must train a dedicated **noise-aware classifier** across all noise levels (and per target label setup), multiplying engineering and compute overhead.
- **Fixed Label Set:** Because a classifier maps images to a closed, predefined vocabulary of discrete class labels, this technique cannot generalize naturally to open-ended, arbitrary text prompts.

### Classifier-Free Guidance (CFG)

Can we get the exact same prompt-steering punch *without* ever training an external classifier? **Classifier-Free Guidance (CFG)** delivers a remarkably clean "yes" by teaching a *single* diffusion model to perform both conditional and unconditional denoising inside the same set of weights $\theta$.

The training modification takes barely one line of logic: during conditional training, we **randomly drop the conditioning prompt** $c$ on a fraction of batches and swap in an empty **null token** $\varnothing$ (representing "no prompt"). Because the exact same network sees both prompted and unprompted examples, it learns to output both the conditional noise estimate $\epsilon_\theta(x_t, t, c)$ and the unconditional noise estimate $\epsilon_\theta(x_t, t, \varnothing)$.

At inference time, we extrapolate away from the generic unconditional estimate in the direction of the prompt-specific estimate:

> [!abstract] Definition: Classifier-Free Guidance (CFG) Blending Rule
> Given a conditioning prompt $c$, an empty null token $\varnothing$, and a scalar **guidance scale** $w$, the guided noise prediction at timestep $t$ is:
> $$
> \tilde{\epsilon}_\theta(x_t, t, c) = (1 + w)\,\epsilon_\theta(x_t, t, c) - w\,\epsilon_\theta(x_t, t, \varnothing)
> $$

To see why this formula works like turning up the **contrast dial on your text prompt**, rewrite the exact same equation by grouping terms around the unconditional baseline:

$$
\tilde{\epsilon}_\theta(x_t, t, c) = \epsilon_\theta(x_t, t, \varnothing) + (1 + w)\!\left(\epsilon_\theta(x_t, t, c) - \epsilon_\theta(x_t, t, \varnothing)\right)
$$

Look at the difference inside the parentheses: $\epsilon_\theta(x_t, t, c) - \epsilon_\theta(x_t, t, \varnothing)$ isolates the pure *prompt signal*—precisely how the prompt $c$ shifts the noise prediction away from a generic, unguided image. Setting $w = 0$ recovers the ordinary conditional prediction $\epsilon_\theta(x_t, t, c)$. Cranking $w > 0$ extrapolates further along that prompt direction, sharpening adherence to the text at the expense of narrowing sample diversity. *(Watch out for a common notation convention across papers and codebases: many implementations fold $1 + w$ into a single multiplier $s = 1 + w$, writing $\tilde{\epsilon}_\theta = \epsilon_{\text{uncond}} + s\,(\epsilon_{\text{cond}} - \epsilon_{\text{uncond}})$. In that parameterization, $s = 1$ matches $w = 0$, and larger $s$ plays the exact same prompt-amplifying role.)*

- **Key Strengths:** Eliminates the external noise-aware classifier entirely; supports **open-vocabulary text prompts** out of the box with zero per-class retraining; integrates seamlessly into language-conditioned latent diffusion engines like Stable Diffusion.
- **Primary Trade-Off:** Because every reverse step needs *both* $\epsilon_\theta(x_t, t, c)$ and $\epsilon_\theta(x_t, t, \varnothing)$, CFG requires **two forward passes per denoising step**—doubling inference compute compared to unconditional sampling.

## ControlNet: Adding Precise Spatial Grounding

Classifier-Free Guidance solves *what* should appear in a synthesized image using natural language, yet text alone has an inherent blind spot: language is clumsy at specifying exact **spatial grounding**. Try describing in words alone the exact pixel coordinates of an architectural blueprint's edges, a precise depth map, or the exact joint angles of a human skeleton's pose—text prompts will still leave the model guessing on geometry.

**ControlNet** delivers exact spatial grounding—the *where* and *how* of image synthesis—by attaching a spatial conditioning module onto a pre-trained diffusion model *without* corrupting its original learned weights. Its architecture coordinates three components:

1. **Locked Base Model:** Every weight of the pre-trained diffusion model stays strictly frozen, safeguarding its broad visual knowledge and baseline generation quality.
2. **Trainable Encoder Copy:** ControlNet clones the encoder of the pre-trained diffusion model into a parallel **trainable branch** that ingests the spatial control signal—such as an edge map, depth map, or human pose skeleton.
3. **Zero-Convolution Connections:** The trainable branch injects its spatial features back into the locked base model through **zero convolutions**—$1 \times 1$ convolutional layers whose weights and biases are both explicitly initialized to exact $0$.

Be careful not to misread the phrase **zero convolution**: it does *not* mean a layer permanently frozen at zero! Only its *initial* weights and biases at step $0$ equal zero. Because the input feature maps arriving from the trainable encoder copy are nonzero, backpropagation still computes nonzero weight gradients right away, smoothly unlocking the spatial control pathway during fine-tuning.

> [!note] Why Zero Convolutions Protect Base Model Quality
> Because every zero-convolution layer begins with zero weights and zero biases, the trainable ControlNet branch adds *identically zero* into the locked base model at training step $0$. As a result, the combined system initially reproduces the pre-trained diffusion model's exact high-quality outputs with zero random-noise shock or training instability. As gradient descent progresses, the zero-convolution weights smoothly grow away from zero, progressively layering precise spatial constraints onto the intact base model.

> [!summary] Section 10.3 Key Takeaways
> - **LDMs** break the prohibitive pixel-space bottleneck ($3\text{M}$ values per $1000 \times 1000$ image, up to $1000$ GPU days) via a two-stage pipeline: Stage 1 frozen VAE/VQGAN perceptual compression into a spatially structured latent tensor $z = \mathcal{E}(x)$, plus Stage 2 latent-space diffusion (U-Net or DiT) conditioned via CLIP cross-attention.
> - **Classifier Guidance** splits the conditional score via Bayes' rule using an external noise-aware classifier, but adds training overhead and stays restricted to fixed discrete class labels.
> - **Classifier-Free Guidance (CFG)** trains one network with random null-token ($\varnothing$) dropout and blends $(1 + w)\epsilon_\theta(x_t, t, c) - w\epsilon_\theta(x_t, t, \varnothing)$ at inference—delivering open-vocabulary prompt control at the cost of $2\times$ forward passes per step.
> - **ControlNet** supplies exact spatial grounding (edges, depth, poses) via a trainable encoder clone wired into a locked base model through **zero convolutions**, protecting original generation quality from step $0$.

---

# 10.4 Diffusion Models: Comparison and Applications

## Comparative Analysis: VAEs, GANs, and Diffusion Models

Now that we have traced diffusion from basic pixel-space DDPMs all the way to Latent Diffusion, CFG, and ControlNet, let us zoom out and synthesize the entire generative modeling trilogy from Weeks 8, 9, and 10: **Variational Autoencoders (VAEs)**, **Generative Adversarial Networks (GANs)**, and **Diffusion Models**. Rather than one family trivially dominating every engineering constraint, each occupies a distinct corner of the generative trade-off triangle—balancing **latent structure**, **inference speed**, and **sample quality & diversity**.

### Variational Autoencoders (VAEs)
Recall from Week 8 that VAEs follow an **encoder–decoder paradigm** trained by maximizing the **Evidence Lower Bound (ELBO)**—an objective that balances a pixel-wise reconstruction loss against a **KL divergence** regularizer pulling the encoder's latent distribution toward a smooth Gaussian prior.

- **Core Strength:** Yields a smooth, structured latent space tailor-made for controlled interpolation and disentangled representation learning. That exact geometric smoothness is why VAEs did not disappear when diffusion arrived—instead, they became the Stage 1 perceptual compressor powering modern Latent Diffusion Models!
- **Core Limitation:** **Blurry outputs**—standard Gaussian decoder assumptions incentivize the model to average across multiple plausible visual modes when uncertain, trading away razor-sharp fine texture for broad distributional coverage.

### Generative Adversarial Networks (GANs)
As we saw in Week 9, GANs abandon explicit probability density modeling entirely in favor of a **two-player adversarial minimax game**. A Generator synthesizes candidate samples to fool a Discriminator, while the Discriminator learns to separate real training data from synthetic fakes; in the minimax log-likelihood adversarial objective, the Generator minimizes precisely what the Discriminator tries to maximize.

- **Core Strength:** Crisp **photorealism** paired with **lightning-fast, single-step inference**—generating a finished image takes only a single forward pass through the Generator at runtime.
- **Core Limitation:** Notorious **training instability** (fragile convergence that depends heavily on balancing both networks) and **mode collapse**, where the Generator fixates on a narrow subset of outputs and discards broad dataset variety.

### Diffusion Models (DDPMs and LDMs)
Diffusion models adopt an **iterative noise-reversal (score-based) paradigm**. Rather than attempting to synthesize a complex image in a single leap, they learn a noise-prediction / score network across hundreds of small, analytically tractable Gaussian steps, restoring explicit density estimation without sacrificing sharpness.

- **Core Strength:** **State-of-the-art visual fidelity**—outperforming GANs on **FID** (Fréchet Inception Distance, the distributional benchmark from Week 9 measuring how closely generated image features match real image features) across major visual benchmarks—paired with **full distribution coverage** that eliminates mode collapse on complex, highly diverse datasets.
- **Core Limitation:** **Slow iterative sampling**—generating one sample can require up to $\sim 1000$ sequential reverse passes through the denoiser compared to a GAN's single forward pass, raising inference latency and runtime compute (although Latent Diffusion Models slash the per-step tensor cost dramatically).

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

Although photorealistic image synthesis put diffusion models in the headlines, nothing in the mathematics of Section 10.1 or Section 10.2 requires $x_0$ to be an array of RGB pixels. Any domain that calls for sampling accurately from extraordinarily complex, high-dimensional distributions can harness iterative denoising—reshaping fields well beyond computer vision:

1. **Visual & Creative Imagery:** Alongside GANs, diffusion models power high-speed **style transfer** (recasting an image's content in a chosen visual style), intelligent **super-resolution scaling** (reconstructing plausible fine texture to upscale low-resolution images), and **semantic inpainting** (filling masked or missing regions coherently with surrounding context), as well as flagship text-to-image engines including **Stable Diffusion**, **DALL-E**, **Imagen**, and **FLUX**.
2. **Molecular Drug Design:** In computational chemistry, diffusion models generate **novel small molecules** tailored for desired **binding affinity** (how tightly and selectively a candidate drug binds to its biological target), directly accelerating **ligand-based drug discovery** pipelines—where a *ligand* is a small molecule engineered to dock onto a specific receptor protein.
3. **Protein Structure Engineering:** In structural biology, diffusion has catalyzed a fundamental paradigm shift—moving from purely *discriminative structure prediction* (inferring the 3D fold of an already-known sequence) to ***de novo* biological generation** (designing brand-new biological structures "from scratch"):
   - **RFDiffusion** synthesizes entirely novel protein backbones from scratch.
   - **AlphaFold 3** integrates diffusion directly into biomolecular structure prediction.

> [!summary] Section 10.4 Key Takeaways
> - **VAEs** excel at smooth, structured latent spaces (and Stage 1 LDM compression) but blur across modes; **GANs** deliver sharp, single-pass synthesis but suffer from training instability and mode collapse; **Diffusion Models** achieve top FID fidelity and complete distribution coverage at the cost of slow iterative sampling.
> - Beyond imagery (Stable Diffusion, DALL-E, Imagen, FLUX, style transfer, super-resolution, inpainting), generative diffusion is transforming **molecular drug design** and ***de novo* protein engineering** (**RFDiffusion**, **AlphaFold 3**).

---

# 10.5 Experiential Learning: Implementing a DDPM on MNIST

Seeing how diffusion stacks up conceptually against VAEs and GANs is illuminating, yet nothing cements the math of Sections 10.1 and 10.2 faster than tracing how every equation turns into tensor operations in PyTorch. In the Week 10 review session, we walked through an end-to-end **PyTorch DDPM implementation** trained on the **MNIST** handwritten digits dataset ($28 \times 28$ grayscale images). Every class and loop in that implementation maps one-to-one onto a theoretical building block from earlier in this note.

## End-to-End PyTorch DDPM Architecture

The implementation decomposes cleanly into three modular PyTorch components:

1. **DDPM Noise Scheduler Class:**
   - Precomputes the fixed noise schedule tensors once at initialization across a configurable horizon—set to $T = 300$ for fast classroom experimentation. In idiomatic PyTorch, the linear schedule $\beta_t$ is generated with `torch.linspace`, per-step retention is computed elementwise as $\alpha_t = 1 - \beta_t$, and the cumulative product $\bar{\alpha}_t = \prod_{s=1}^{t} \alpha_s$ is obtained in one vectorized call via `torch.cumprod`.
   - For each incoming mini-batch of $B$ images, uniformly samples a batch of random integer timesteps $t$ of shape `(B,)` matching the mini-batch size.
   - Implements the closed-form forward noising shortcut directly in vectorized tensor code:
     $$
     x_t = \sqrt{\bar{\alpha}_t}\, x_0 + \sqrt{1 - \bar{\alpha}_t}\, \epsilon
     $$
     Here two practical PyTorch idioms make batched noising bug-free: first, after gathering the per-sample scalars $\bar{\alpha}_t$ for the batch, we reshape them from `(B,)` to `(B, 1, 1, 1)` so PyTorch **broadcasting** multiplies each image cleanly across its `(C, H, W)` axes (channel, height, and width); second, we draw the ground-truth noise $\epsilon$ via `torch.randn_like(x_0)` so its shape, dtype, and device match $x_0$ automatically. The scheduler returns both the corrupted batch $x_t$ and the exact ground-truth noise tensor $\epsilon$ as the supervised training pair.

2. **Sinusoidal Positional Embeddings Module:**
   - Computes sine/cosine-based timestep embeddings parameterized by a chosen embedding dimension and converts the resulting frequency features into PyTorch tensors.
   - Feeds this continuous temporal representation into the U-Net (typically projected to match feature-map channel counts and added across spatial locations) so the denoiser knows the exact corruption level $t$ of every sample in the mini-batch.

3. **Simple U-Net Denoiser (`SimpleUNet`):**
   - A compact convolutional encoder–decoder tailored to MNIST's small spatial resolution, structured around convolutional downsampling blocks (`down1`, `down2`) and an upsampling block (`up1`).
   - Injects the sinusoidal timestep embeddings directly into its convolutional forward pass and outputs a predicted noise tensor $\epsilon_\theta(x_t, t)$ matching the input image shape `(B, C, H, W)`. (When moving from MNIST to larger, higher-resolution datasets, the number of downsampling/upsampling stages and their channel widths scale up accordingly.)

## Training on MNIST and Reverse-Sampling Diagnostics

With the three modules wired together, the training and evaluation workflow mirrors the two DDPM pipelines from Section 10.2 step for step:

- **Dataset & Optimization Setup:** The MNIST dataset is downloaded, converted into PyTorch tensors via a tensor transform, and batched through a `DataLoader`. The training setup pairs the $T = 300$ DDPM noise scheduler with `SimpleUNet`, the **Adam** optimizer, and **Mean Squared Error (MSE)** loss.
- **Training Loop & Observed Convergence:** In each epoch, for every mini-batch of clean MNIST digits $x_0$, the loop uniformly samples random timesteps $t$, invokes the DDPM scheduler to generate $(x_t, \epsilon)$ in $O(1)$ time, passes $(x_t, t)$ through `SimpleUNet` to predict the noise field $\epsilon_\theta(x_t, t)$, computes the MSE loss against the ground-truth $\epsilon$, and updates weights via backpropagation. Even across a minimal **2-epoch** demonstration run, the MSE denoising loss drops noticeably from **$0.21$** (Epoch 1) to **$0.12$** (Epoch 2), confirming that the U-Net is actively learning to identify injected Gaussian noise.
- **Reverse Sampling Visualization & Diagnostic Takeaway:** To inspect actual generative quality rather than trusting loss numbers alone, the evaluation routine initializes $10$ samples as pure Gaussian noise $x_T \sim \mathcal{N}(0, I)$, runs the iterative reverse denoising loop backward across timesteps (`for t in reversed(range(T))`, computing the reverse mean update step by step without gradient tracking), and plots both the final denoised digits and the progressive denoising sequence from static toward structure.

> [!warning] Interpreting Under-Trained DDPM Samples
> After only $2$ training epochs on MNIST, the $10$ reverse-sampled digit outputs appear **clumsy and noisy** rather than crisp handwritten digits. That visual check serves as an essential practical diagnostic: although a falling MSE loss ($0.21 \to 0.12$) verifies that the forward scheduler, sinusoidal embeddings, and U-Net gradients are wired correctly, $2$ epochs is far too short for the reverse denoiser to converge to sharp digits. Achieving clean samples requires training for significantly more epochs and tuning architecture and schedule hyperparameters.

Step back for a moment and look at the entire arc of the course up through Week 10. Whether we trained discriminative networks on labeled pairs (Weeks 1–7) or generative VAEs, GANs, and Diffusion Models on unlabeled data distributions (Weeks 8–10), *every single model learned from a static dataset handed to it in advance*. In **Week 11 - Reinforcement Learning**, we enter a fundamentally different learning paradigm where no fixed dataset of right answers exists at all: an autonomous agent must learn sequential decision-making directly through trial, error, and delayed rewards—building straight on the Markov chain intuition from Section 10.1 (now generalized into Markov Decision Processes), and laying the foundation for how modern large language models are aligned with human preferences via RLHF.

---

# Skeleton Index

## 10.1 Introduction to Diffusion Models and the Forward Diffusion Process

### The Diffusion Paradigm: Destroy Slowly, Learn to Rebuild
- State the physical phenomenon and field that inspired diffusion models, and explain the ink-in-water analogy for the forward and reverse processes.
- Contrast the forward process and the reverse process in terms of what each does to data structure, whether parameters are learned, and what neural architecture drives denoising.
- Distinguish the roles of the timestep index $t$ and the U-Net in diffusion models from their earlier roles in sequence models and semantic segmentation.
- Define the data manifold and learned score functions, and explain how score functions guide reverse denoising.
- Identify the three core mathematical pillars of the diffusion framework (variance schedule, closed-form direct sampling, and training objective) and state their roles.

### Why Diffusion Models Overtook GANs
- Identify and explain the four major advantages of diffusion models over GANs.
- Compare the training dynamics of diffusion models against GANs' minimax game, including their behavior with respect to mode collapse.
- Contrast diffusion models and GANs in terms of likelihood and density estimation.
- Explain the practical nuance regarding when practitioners might still prefer GANs versus when diffusion models excel.

### Formal Mechanics of the Forward Diffusion Process
- State the overarching mathematical mandate of generative models and list the three components of the forward diffusion pipeline (input, process, output).
- Define standard isotropic Gaussian noise and the Markov property in the context of forward diffusion, explaining why the Markov property matters computationally.
- Write the forward diffusion transition kernel $q(x_t \mid x_{t-1})$, explain the roles of its mean and covariance parameters, and analyze how the mean scaling affects total variance over repeated steps.
- Describe the variance schedule $\beta_t$, name its two common functional forms, and state its typical magnitude range and total step count $T$.

### Closed-Form Direct Sampling and Signal Decay
- Explain the sequential computational bottleneck that arises if forward diffusion is simulated step by step during training.
- Define $\alpha_t$ and the cumulative signal retention factor $\bar{\alpha}_t$, state both the closed-form distribution $q(x_t \mid x_0)$ and the reparameterization sampling equation for $x_t$ (relating the reparameterization trick back to VAEs), and analyze how the total variance behaves across timesteps.
- **Example: Eliminating the Sequential Training Bottleneck at $t = 500$** — Suppose a diffusion model uses a $T = 1000$ step noise schedule $\{\beta_t\}_{t=1}^{1000}$, and a training loop randomly selects timestep $t = 500$ for a clean training image $x_0$. Compare how $x_{500}$ is obtained under naive sequential Markov simulation versus the closed-form reparameterization shortcut, and explain why this matters at training scale.
- Analyze how the signal coefficient and the noise coefficient evolve across early, midway, and terminal steps from $t = 0$ to $t = T$, and describe the resulting terminal distribution of $x_T$.
- Explain how the forward process automatically generates supervised training pairs for the reverse denoising network.

## 10.2 Reverse Diffusion and Denoising Diffusion Probabilistic Models (DDPMs)

### Theoretical Foundations of Reverse Diffusion
- State the three properties of the forward process that the reverse process relies upon.
- Explain why computing the true reverse transition $q(x_{t-1} \mid x_t)$ analytically via Bayes' rule is intractable for real-world image datasets.
- State the condition on forward step size and the resulting distributional approximation that enables neural network parameterization $p_\theta(x_{t-1} \mid x_t)$.

### Noise Prediction and the DDPM Simplified Objective
- Compare directly predicting the clean image $x_0$ versus predicting the injected noise $\epsilon$, and evaluate the stability and quality implications of each approach.
- State the simplified DDPM training objective $\mathcal{L}_{\text{simple}}(\theta)$ introduced by Ho et al. (2020), relate it conceptually to variational lower-bound training, and define every symbol inside it.

### The Time-Conditioned U-Net Backbone
- Explain why the U-Net architecture (encoder–decoder with skip connections) is the standard denoising backbone for DDPMs, relating it to semantic segmentation U-Nets and autoencoders.
- Explain how the timestep $t$ is encoded and injected into the U-Net via sinusoidal positional embeddings and why noise-level awareness is necessary across the denoising timeline.

### DDPM Training and Iterative Sampling Pipelines
- Outline the complete step-by-step DDPM training loop for a single iteration.
- Write the DDPM reverse denoising update formula for computing $x_{t-1}$ from $x_t$ and $\epsilon_\theta(x_t, t)$, interpreting every scaling factor, the learned reverse mean, and the stochasticity term (including its behavior at the final step).
- Trace the five stations of a single reverse denoising pass from noisy input to updated state.
- Describe the full inference (sampling) loop starting from step $T$, and explain the Langevin dynamics intuition behind combining noise prediction with controlled stochasticity.
- Name the major modern generative image systems whose groundwork was laid by DDPM.

## 10.3 Latent Diffusion, ControlNet, and Guided Diffusion

### The Pixel-Space Bottleneck
- Explain why standard pixel-space diffusion is computationally prohibitive at high resolutions, including how compute is wasted on imperceptible details.
- **Example: Dimensionality and Compute Overhead of Pixel-Space Diffusion** — Consider training and running a standard pixel-space diffusion model on $1000 \times 1000$ RGB images with up to $T = 1000$ sequential denoising steps. Quantify the raw per-image dimensionality processed at every denoising step and summarize the resulting training and inference bottlenecks.

### Latent Diffusion Models (LDMs): A Two-Stage Architecture
- Explain the divide-and-conquer strategy of Latent Diffusion Models and identify the distinct roles of Stage 1 and Stage 2.
- Contrast the structure of the latent representation $z$ in an LDM against the latent representation in a standard VAE.
- Compare the three key Stage 1 autoencoder design choices: VAE, VQGAN, and the encoder/decoder training state during Stage 2 diffusion.
- Trace the architectural evolution of the Stage 2 denoising core from convolutional U-Nets to Diffusion Transformers (DiTs) and explain why DiTs were adopted.
- Explain how cross-attention layers inject conditioning signals (such as CLIP text embeddings) at each resolution level during latent denoising, identifying what supplies Queries, Keys, and Values and contrasting this with sequence-to-sequence cross-attention.
- Summarize the computational efficiency gains of LDMs and name major real-world systems built on this paradigm.

### Guided Diffusion: Steering Generation Without Retraining
- Contrast unconditional generation with conditional generation, formulate the core guidance problem, and distinguish Classifier Guidance, Classifier-Free Guidance, and guidance scale.
- Derive and state the Bayes' rule score factorization underlying Classifier Guidance, explain how an external classifier steers each denoising step, and identify its two primary limitations.
- Explain how Classifier-Free Guidance (CFG) trains a single network for both conditional and unconditional generation without an external classifier.
- Write the CFG inference blending formula using the guidance scale $w$ alongside its equivalent extrapolation form, analyze how varying $w$ (or the alternative total-multiplier convention $s$) affects generation, and evaluate CFG's strengths alongside its computational trade-off.

### ControlNet: Adding Precise Spatial Grounding
- Explain why text prompts and CFG alone are insufficient for precise spatial grounding, giving concrete examples of spatial conditioning inputs.
- Describe the three architectural components of ControlNet (base model state, encoder clone, and connecting layers).
- Define zero convolutions, clarify how their parameters evolve during backpropagation, and analyze how their initialization affects early training behavior and base model quality preservation.

## 10.4 Diffusion Models: Comparison and Applications

### Comparative Analysis: VAEs, GANs, and Diffusion Models
- Summarize the core paradigm, training objective, key strength, and primary limitation of Variational Autoencoders (VAEs).
- Summarize the core paradigm, training objective, key strength, and primary limitation of Generative Adversarial Networks (GANs).
- Summarize the core paradigm, training objective, key strength, and primary limitation of Diffusion Models (DDPMs and LDMs).
- Compare VAEs, GANs, and Diffusion Models across density estimation, training stability, output fidelity/FID, sample diversity/mode coverage, latent control, and inference speed, and determine which family best fits different practical scenarios.

### Cross-Domain Applications of Generative Diffusion
- Identify the major visual and creative imagery tasks and flagship systems powered by diffusion models, briefly defining each visual task.
- Explain how diffusion models are applied in molecular drug design, defining the key domain terms.
- Describe the role of diffusion models in protein structure engineering, naming two landmark systems and explaining how they shift the field's paradigm.

## 10.5 Experiential Learning: Implementing a DDPM on MNIST

### End-to-End PyTorch DDPM Architecture
- Describe the responsibilities, schedule precomputation, tensor broadcasting mechanics, and outputs of the PyTorch DDPM noise scheduler class.
- Explain how sinusoidal positional embeddings are constructed and injected into the denoiser in the PyTorch implementation.
- Describe the structure of the `SimpleUNet` denoiser used for MNIST and explain how it adapts when applied to datasets of different dimensions.

### Training on MNIST and Reverse-Sampling Diagnostics
- Outline the MNIST data pipeline, optimizer, loss function, and timestep configuration used to execute the DDPM training loop.
- Explain how the iterative reverse-sampling loop is executed and how training loss and visual reverse-sampling outputs are used together to diagnose under-training in a short-epoch DDPM run, stating the corrective actions required to produce crisp generated digits.
