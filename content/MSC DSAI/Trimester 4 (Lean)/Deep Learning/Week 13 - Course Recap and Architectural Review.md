> [!info] Lean Exam Briefing
> **The Big Picture:** Week 13 pulls Weeks 1–12 into one cohesive story: deep learning evolved from hardcoded spatial and temporal priors toward flexible, parallelizable global attention, while expanding from classification into stable generative synthesis and autonomous agent ecosystems.
> **Read Time:** ~7 min | **Full Deep-Dive:** [Open Original Note](<../../Trimester 4/Deep Learning/Week 13 - Course Recap and Architectural Review.md>)

# The Big Picture: What This Week Is Really About

Think of Weeks 1–12 not as twelve random architectures you have to memorize before the exam, but as one continuous engineering argument. Every week solves a bottleneck left behind by the week before it. You start with a single neural network trying to learn patterns straight from raw numbers, realize dense layers choke on images, invent convolutions to respect 2D space, invent recurrence to handle sequences, blow past recurrence's serial speed limit with parallel self-attention, and then pull the exact same attention trick back onto images.

That is only the first half of the story. Once deep networks got good at *recognizing* the world ($P(y \mid x)$), the field asked two bigger questions: how do we *generate* new data ($P(x)$), and how do we build systems that *act* and stay grounded in the real world? That unlocks the second arc—moving from brittle Autoencoders and smooth-but-blurry VAEs, through sharp-but-volatile GANs, to rock-solid Diffusion Models, and finally into Reinforcement Learning, human preference alignment (RLHF), memory-efficient fine-tuning (LoRA/QLoRA), retrieval (RAG), and multi-agent systems.

This capstone note organizes the entire course into four lenses so you can answer big synthesis questions effortlessly in the exam: a week-by-week recap of the journey (**13.1**), seven quick-revision module cards (**13.2**), a head-to-head showdown of representation backbones (**13.3**), and the causal chain of generative models (**13.4**).

---

# 13.1 The 12-Week Story: From First Neuron to Multi-Agent Systems

Before diving into individual weeks, zoom out to the **five course learning outcomes (CLOs)**. Every exam question traces back to one of them:

1. **Foundations and Optimization:** Core deep learning mechanics, training pipelines, cost functions, and optimization.
2. **Computer Vision Execution:** CNNs from scratch or transfer learning, plus YOLO single-shot object detection.
3. **Sequence and Attention Modeling:** Recurrent models alongside Transformer architectures for language and vision.
4. **Generative Framework Synthesis:** Building, optimizing, and evaluating VAEs, GANs, and diffusion models.
5. **Advanced Adaptive AI and Alignment:** Deep reinforcement learning, PEFT, and multi-agent orchestration.

## Act I: Foundations and Vision (Weeks 1–3)

In **Week 1 (Foundations & Training Mechanics)**, we ditched hand-engineered features for **end-to-end** stacks of linear layers and nonlinear activations. Training is just a loop: **forward propagation** makes predictions and measures error (**MSE** for regression, **cross-entropy** for classification), **backpropagation** pushes gradients backward via the multivariable chain rule, and **gradient descent** nudges weights down a **non-convex loss landscape**. Deep stacks suffer from **vanishing gradients** as small derivatives multiply together, while tuning **learning rate**, **batch size**, and **epochs** keeps training moving on parallel **GPUs** (making VRAM management crucial). *Lab takeaway:* built a standalone PyTorch network from scratch with a custom loop, custom losses, and optimizer benchmarking.

Then **Week 2 (CNNs)** hit the first scaling wall: flattening a $224 \times 224$ RGB image creates over $150{,}000$ inputs for a dense layer, blowing up parameters and destroying 2D geometry. **CNNs** bake in two visual priors—**spatial hierarchy** (edges → textures → parts → objects) and **translation invariance**—by sliding small learnable **filters (kernels)** with controlled **stride**, **padding**, and **pooling** (like $2 \times 2$ max pooling) before flattening into a **classification head**. **Dropout**, **batch normalization**, and **data augmentation** stabilize learning; imbalanced classes demand **confusion matrices**, **precision**, **recall**, and **$F_1$ score**. Instead of starting from zero, **transfer learning** reuses pretrained backbones via **frozen feature extraction** or **targeted layer fine-tuning**. *Lab takeaway:* compared a scratch CNN on CIFAR-10 against pretrained transfer learning.

**Week 3 (Classic Vision, Detection & Segmentation)** turned CNNs into real spatial tools. **AlexNet** proved GPU-trained deep CNNs dominate ImageNet using **ReLU** ($\max(0, x)$, avoiding sigmoid saturation) and dropout. **VGG** (**VGG-16**, **VGG-19**) showed that stacking uniform $3 \times 3$ filters matches huge receptive fields with fewer parameters and extra nonlinearity. For localization, **YOLO** ditched slow multi-stage region proposals for **single-shot regression** over a spatial **grid of cells**, predicting **bounding boxes** (refined from **anchor configurations**) and **confidence scores** in one pass—trading speed against **Intersection over Union (IoU)**. For pixel-level **semantic segmentation**, **U-Net** introduced a symmetric **encoder-decoder** with **skip connections** concatenating sharp high-resolution encoder maps straight to the decoder. *Lab takeaway:* coded AlexNet and VGG from scratch and ran real-time detection with Ultralytics YOLO.

## Act II: Sequences, Attention, and Multimodal Convergence (Weeks 4–7)

Once images were handled, **Week 4 (RNNs)** tackled variable-length 1D sequences (text, audio, time series) using **weight sharing across time** to update a running **hidden state**. Unrolling across $t = 1, \dots, T$ exposes **backpropagation through time (BPTT)**, where multiplying the recurrent matrix repeatedly triggers **vanishing or exploding gradients**. **LSTMs** solved long-horizon decay with a linear **cell state** highway controlled by **forget**, **input**, and **output gates**; **GRUs** streamlined that to two gates. Offline tasks can run **bidirectional** passes for past and future context. Still, classic recurrent **Seq2Seq** models cram an entire input sentence into one fixed-size vector—a brutal **information bottleneck**. *Lab takeaway:* built an LSTM for autoregressive text generation or sentiment classification.

**Week 5 (Transformers)** threw out recurrence altogether. **Scaled dot-product self-attention** projects every token in parallel into **Query ($Q$)**, **Key ($K$)**, and **Value ($V$)** vectors, compares pairs via $QK^T$, scales by $1/\sqrt{d_k}$ to stop softmax saturation, and uses **multi-head attention** to track different syntactic and semantic links at once. Because attention ignores order, sinusoidal **positional encodings** inject position. **Encoder blocks** pair self-attention with position-wise feed-forward layers, additive **residual connections**, and **layer normalization**. **Decoder blocks** add **causal masked attention** (no peeking at future tokens) and **cross-attention** (reading the encoder's output). *Lab takeaway:* implemented self-attention and multi-head attention from scratch.

**Week 6 (Transformer Archetypes & LLMs)** split the Transformer into three species: **encoder-only** (**BERT**, bidirectional via **MLM** and **NSP**), **decoder-only** (**GPT**, causal **next-token prediction**), and full **encoder-decoder** (transduction). Scaling LLMs hinges on three pillars: **scaling laws** and compute thresholds sparking **emergent capabilities**; **subword tokenization** (**BPE**, **WordPiece**, **SentencePiece**) balancing compact vocabularies with open-vocabulary coverage; and **decoding strategies**—deterministic (**greedy search**, **beam search**) versus stochastic (**top-$k$**, **nucleus/top-$p$** sampling). *Lab takeaway:* fine-tuned DistilBERT using Hugging Face Transformers.

**Week 7 (Vision Transformers)** closed the loop by feeding images into a text-style Transformer. A **ViT** slices an image into square patches, linearly projects them into **patch embeddings**, prepends a learnable **classification token**, adds 1D **positional embeddings**, and runs global **patch self-attention**. Freed from hardcoded convolutional locality, pure ViTs face **data scale constraints** and demand massive pretraining. Efficiency fixes restore some help: **DeiT** distills knowledge from CNN teachers, while **Swin Transformers** bring back local hierarchy via shifted windowed attention and progressive patch merging. *Lab takeaway:* built a patch embedding layer and fine-tuned a pretrained vision model via `timm` and Hugging Face.

## Act III: Generative Models (Weeks 8–10)

**Week 8 (Autoencoders & VAEs)** flipped the mission from discriminative ($P(y \mid x)$) to generative ($P(x)$). **Deterministic autoencoders** squeeze inputs through a **latent bottleneck** to reconstruct them; **sparse**, **denoising**, and **contractive** variants (the last penalizing the Jacobian norm) stop trivial identity copying. Still, plain autoencoders leave unmapped holes in latent space. **VAEs** fix those holes by predicting Gaussian parameters (mean and log-variance), restoring gradient flow through sampling via the **reparameterization trick**, and maximizing the **ELBO** (balancing reconstruction against a **KL divergence** pull toward a standard normal prior). *Lab takeaway:* built an MNIST VAE and interpolated across its smooth latent space.

**Week 9 (GANs)** attacked the blurry averages caused by pixel-wise VAE losses. A **generator** and **discriminator** clash in a zero-sum **minimax game** aiming for **Nash equilibrium**. The reward is crisp realism; the cost is **mode collapse**, **training volatility**, and **vanishing gradients**. **WGANs** calm training with the continuous **Earth Mover (Wasserstein) distance** and **gradient penalties**. Specialized spins include **DCGANs** (convolutional stability), **cGANs** (label-steered outputs), **CycleGANs** (unpaired translation via cycle consistency), and **InfoGANs** (disentangled latent control via mutual information). *Lab takeaway:* implemented a DCGAN for digit or face synthesis.

**Week 10 (Diffusion Models)** fused GAN sharpness with VAE stability by breaking generation into hundreds of gentle steps: a fixed **forward Markov chain** adds Gaussian noise on a variance schedule, and a learned **reverse process** peels it off step by step. **DDPMs** train with a clean noise-prediction MSE objective; **Latent Diffusion Models (LDMs)** cut compute by diffusing inside a pretrained autoencoder's **perceptual latent space**. Steering comes from **classifier guidance**, **classifier-free guidance** (including text cross-attention), and **ControlNet** (zero-initialized encoder copies injecting spatial maps). *Lab takeaway:* built a DDPM pipeline with Hugging Face `diffusers`.

## Act IV: Action, Alignment, and Production LLMs (Weeks 11–12)

**Week 11 (Deep RL & Alignment)** moved from static datasets to interactive worlds modeled as **Markov Decision Processes (MDPs)**—**states**, **actions**, **rewards**, **transition dynamics**, **policies**, and **discount factor** $\gamma \in [0, 1)$. **Value-based** methods estimate state- and action-values ($Q$) via the **Bellman equation**; **DQNs** stabilize this using **experience replay** and **target networks**. **Policy gradients** (**REINFORCE**) optimize policies directly, while **actor-critic** methods (**A2C**, **PPO**) cut variance with **advantage** baselines and clipped trust-region updates. **RLHF** scores LLM outputs with a reward model trained on human preference rankings and tunes the model with PPO. *Lab takeaway:* trained a DQN agent on Gymnasium CartPole.

**Week 12 (LLM Adaptation, RAG & Multi-Agent Systems)** brought LLMs into production hardware limits. Instead of costly **full-parameter fine-tuning**, **PEFT** adapts tiny pieces: **LoRA** injects parallel low-rank updates ($0\text{ ms}$ extra latency once merged), **QLoRA** quantizes the frozen base model to $4$-bit, and **prompt/prefix tuning** optimizes virtual tokens. To combat stale weights and hallucinations, **RAG** (via **LangChain** and vector databases) grounds answers in retrieved passages. **Autonomous agents** (built on **PEAS**, **Observe–Reason–Act–Refine** loops, tool calling, and **Google ADK**) scale up to **Agentic RAG** and **Multi-Agent Systems (MAS)** coordinated via state checkpointing, **MCP**, and **A2A** across governed 13-layer enterprise stacks. *Lab takeaway:* attached LoRA adapters via Hugging Face `peft` and built a ReAct tool-calling agent.

> [!summary] The Four Unifying Pillars of the Course
> 1. **Foundational Optimization:** Non-convex loss navigation, hyperparameters, and gradient stability.
> 2. **Local Primitives → Global Attention:** Moving from spatial kernels and serial loops to parallel global self-attention.
> 3. **Generative Evolution:** From smooth probabilistic latents (VAEs) to sharp adversarial games (GANs) to stable noise reversal (Diffusion).
> 4. **Adaptive AI Ecosystems:** Combining RL/RLHF alignment, PEFT/LoRA adaptation, RAG grounding, and multi-agent orchestration.

---

# 13.2 The Seven-Module Revision Map

If you only have two minutes before walking into the exam hall, notice how the twelve weeks collapse cleanly into **seven revision modules**—and how one thesis runs underneath all seven: *hand-engineered structural priors steadily give way to structure learned straight from data as datasets and parallel compute grow.*

| Module | Weeks | Core Territory | Must-Mention Exam Anchors |
| :--- | :---: | :--- | :--- |
| **Module 1** | 1 | Deep Learning Foundations | End-to-end parameterized functions, backprop, hyperparameters, MSE/cross-entropy, GPU parallelism |
| **Module 2** | 2–3 | Computer Vision & Detection | CNN visual priors, AlexNet → VGG ($3 \times 3$ depth), YOLO single-shot grid regression |
| **Module 3** | 4 | Sequence Modeling | RNN temporal weight sharing, BPTT gradient decay, LSTM/GRU gating, Seq2Seq bottleneck |
| **Module 4** | 5–6 | Transformers & LLMs | Scaled dot-product self-attention, positional encodings, BERT/GPT archetypes, BPE/SentencePiece, scaling |
| **Module 5** | 7 | Vision Transformers | Patch embeddings, global visual attention, pretraining data hunger, Swin shifted windows |
| **Module 6** | 8–10 | Deep Generative Frameworks | VAEs (reparameterization & ELBO), GANs (minimax & WGAN), DDPMs, Latent Diffusion |
| **Module 7** | 11–12 | RL & LLM Adaptation | MDPs, DQN/PPO, RLHF alignment, LoRA/QLoRA, RAG, multi-agent orchestration |

> [!note] Watch the Same Words Shift Meaning Across Weeks
> Exam questions love testing whether you track terminology across modules:
> - **Encoder-decoder** shifts from spatial concatenation (**U-Net**, W3) → sequence transduction (**Seq2Seq/Transformer**, W4–5) → latent compression (**AE/VAE**, W8) → perceptual compressor (**LDM**, W10).
> - **Skip connection** shifts from channel concatenation (**U-Net**, W3) → additive identity shortcuts (**residual/Transformer blocks**, W5).
> - **Latent space** shifts from a bottleneck code (**AE/VAE**, W8) → a compressed denoising canvas (**LDM**, W10).
> - **Attention** splits into three roles: **self-attention**, **causal self-attention**, and **cross-attention**.
> - **Markov** appears twice as memorylessness: noise chains (**Diffusion**, W10) and decision steps (**MDPs**, W11).

---

# 13.3 How Backbones Evolved: CNNs, RNNs, Transformers, and ViTs

Think of Section 13.3 as one clean architectural tug-of-war: **how much structure should we hardcode into the wiring versus let the model learn from data and GPU scale?**

```mermaid
flowchart LR
    A["CNNs (Spatial priors: locality & invariance)"] --> B["RNNs (Temporal priors: step-by-step order)"]
    B --> C["Transformers (No built-in bias: parallel global attention)"]
    C --> D["ViTs (Attention returns to images via patches)"]
```

## CNNs: Hardcoded Spatial Structure

CNNs assume two visual rules before seeing a single training example—their **inductive biases**: **locality** (nearby pixels belong together) and **translation invariance** (a cat ear means the same thing anywhere on the canvas). Sliding a shared $3 \times 3$ kernel over a $224 \times 224$ image slashes a unit's weights from $50{,}176$ down to just $9$ shared parameters! (PyTorch technically computes cross-correlation without flipping the kernel, which spans the exact same learnable function class.)

The payoff is brilliant **sample efficiency** on small and medium datasets and clean hierarchical features. The catch is **slowly growing receptive fields**: two stacked $3 \times 3$ layers still only see a $5 \times 5$ patch, so connecting opposite corners of an image forces deep, costly stacks like VGG-16 and VGG-19.

## RNNs: Hardcoded Temporal Order

RNNs bake in sequential order by feeding the previous hidden state $h_{t-1}$ back into step $t$:

$$
h_t = \tanh(W_{hh} h_{t-1} + W_{xh} x_t + b)
$$

In plain English, this just says the network's new memory is a squashed blend of its old memory and the current input, using the *same* weight matrices at every time step (**temporal weight sharing**). That lets one compact network handle sequences of any length.

The trouble hits twice. First, **BPTT gradient decay**: repeatedly multiplying by $W_{hh}$ blows gradients up or shrinks them to dust (think $0.8^{50} \approx 1.4 \times 10^{-5}$ versus $1.2^{50} \approx 9{,}100$). LSTMs and GRUs patched that with gates. Second—and *far more decisive*—the **sequential hardware bottleneck**: because $h_t$ has to wait for $h_{t-1}$, training demands $O(n)$ serial steps that leave parallel GPU cores sitting idle.

> [!warning] The Real Reason Transformers Replaced RNNs
> Vanishing gradients gave us **LSTMs and GRUs**. It was the **sequential hardware bottleneck**—inability to parallelize across GPU clusters—that forced the jump to **Transformers**.

## Transformers: Bias-Free Global Self-Attention

Transformers throw out both spatial kernels and serial loops, letting every token talk to every other token simultaneously:

$$
\text{Attention}(Q, K, V) = \text{softmax}\!\left(\frac{QK^T}{\sqrt{d_k}}\right) V
$$

In plain English, each token broadcasts a Query ($Q$) to check how well it matches every token's Key ($K$), softens those similarity scores into weights (dividing by $\sqrt{d_k}$ keeps large dot products from flattening softmax gradients into zero), and mixes the Value ($V$) vectors accordingly. Same sequence for $Q, K, V$ means **self-attention**; $Q$ from one stream and $K, V$ from another means **cross-attention**.

Running **multi-head attention** tracks multiple relationships in parallel, and **positional encodings** restore order because raw attention is **permutation-invariant**. The new bill? **Quadratic complexity ($O(n^2)$)** from the $n \times n$ score matrix: doubling sequence length ($1{,}000 \to 2{,}000$) quadruples attention entries ($10^6 \to 4 \times 10^6$), and a $10\times$ jump costs $100\times$ more compute and memory.

## ViTs: Closing the Architectural Circle

ViTs drop convolutions completely and feed images to a Transformer encoder by slicing an $H \times W$ image into non-overlapping $P \times P$ patches, giving sequence length:

$$
N = \frac{H \cdot W}{P^2}
$$

In plain English, patch size $P$ is your dial between fine detail and compute cost. On a $224 \times 224$ image, $P = 16$ creates $N = 14 \times 14 = 196$ tokens; halving $P$ to $8$ quadruples $N$ to $784$ and explodes $O(N^2)$ attention cost by $16\times$.

Without CNN guardrails, pure ViTs lose to CNNs on small datasets—but with massive pretraining, global canvas-wide attention lets them relate distant regions in a single layer and pull ahead.

## Backbone Comparison Matrix

| Attribute | CNNs | RNNs (LSTM / GRU) | Transformers | Vision Transformers (ViTs) |
| :--- | :--- | :--- | :--- | :--- |
| **Core Engine** | Shared local filter kernels | Hidden-state feedback loops | Scaled dot-product self-attention | Patch tokenization + self-attention |
| **Inductive Bias** | **High** (locality & invariance) | **High** (temporal order) | **None** (permutation-invariant) | **Low** (learned from data) |
| **Compute Profile** | Parallel over local regions | Strictly sequential ($O(n)$ serial) | Massively parallel global ops | Massively parallel patch ops |
| **Context Scaling** | Weak (linear receptive-field growth) | Moderate (gated, still serial) | Excellent (all-to-all global) | Excellent (canvas-wide global) |
| **Data Hunger** | Efficient on small/medium data | Efficient on short sequences | Needs large pretraining data | Extremely data-hungry |

> [!warning] Two Qualifications Every Strong Exam Answer Needs
> 1. **Data Volume Matters:** Low-bias models win only at large scale; on small or medium datasets without massive pretraining, high-bias CNNs still beat pure ViTs.
> 2. **Hardware Shapes Winners:** Attention dominates because modern GPU clusters reward massive parallel matrix ops over serial steps.

---

# 13.4 How Generative AI Evolved: Autoencoders, VAEs, GANs, and Diffusion

Generative modeling is a **causal chain of fixes**: every new family cures the biggest headache of its predecessor—and trades it for a fresh headache of its own.

```mermaid
flowchart LR
    AE["Autoencoders (Stable, but latent holes)"] --> VAE["VAEs (Smooth latents, but blurry)"]
    VAE --> GAN["GANs (Sharp 1-pass, but unstable)"]
    GAN --> Diff["Diffusion (Sharp & stable, but slow sampling)"]
```

## Classical Autoencoders: Compression Without Generation

A **classical autoencoder** is deterministic and self-supervised: compress $x$ into a narrow **latent bottleneck**, then reconstruct $\hat{x}$ by minimizing MSE (or BCE for $[0, 1]$-normalized inputs). **Denoising**, **sparse**, and **contractive** autoencoders (via **Jacobian regularization**) stop the network from lazily memorizing the identity function. Training is super stable—yet as *generators*, plain autoencoders fail because they pack training points into isolated islands with empty, unmapped gaps between them. Pick a random coordinate in the gap, and the decoder outputs nonsense.

## VAEs: Plugging the Gaps (at the Cost of Blur)

**VAEs** turn those islands into a smooth **probabilistic latent space**. Instead of outputting one fixed point, the encoder outputs Gaussian parameters $\mu$ and $\log\sigma^2$ (giving $\sigma = \exp(\tfrac{1}{2}\log\sigma^2) > 0$). Because sampling directly blocks backprop, VAEs use the **reparameterization trick**:

$$
z = \mu + \sigma \odot \epsilon
$$

In plain English, instead of rolling a die *inside* the network graph, you push the random noise $\epsilon \sim \mathcal{N}(0, I)$ outside and simply shift-and-scale it using the learnable $\mu$ and $\sigma$—restoring clean gradient flow. Training maximizes the **ELBO**:

$$
\mathcal{L}_{\text{ELBO}} = \mathbb{E}_{q_\phi(z \mid x)}[\log p_\theta(x \mid z)] - D_{\text{KL}}\!\left(q_\phi(z \mid x) \,\|\, p(z)\right)
$$

In plain English, the first term rewards faithful reconstruction, while subtracting the **KL divergence** tugs every encoded distribution toward a standard normal bell curve $\mathcal{N}(0, I)$ so no gaps survive. That unlocks smooth **latent interpolation**, anomaly detection, and molecular design. The catch? Pixel-wise reconstruction averages over plausible sharp details, making samples characteristically **blurry**.

## GANs: Trading Stability for Sharpness

**GANs** throw out encoders and likelihoods completely. A **Generator ($G$)** turns noise into fakes; a **Discriminator ($D$)** hunts for fakes in a zero-sum **minimax game**. At the ideal **Nash equilibrium**, $G$ matches real data and $D$ is reduced to a $50/50$ coin flip ($0.5$). Because blurry averages scream "fake," GANs produce **razor-sharp, high-frequency realism** in a single fast forward pass.

The price is notorious **training volatility**—specifically **vanishing gradients** (an overpowered discriminator hits near-$100\%$ accuracy and flattens $G$'s gradients) and **mode collapse** ($G$ memorizes a tiny handful of safe templates that fool $D$ and ignores the rest of the data's diversity). Remedies like **WGANs** (continuous **Earth Mover / Wasserstein distance** plus **gradient penalties**), **DCGANs**, and **cGANs** help, though GANs still lack explicit density mapping and remain tricky to stabilize.

## Diffusion Models: Stability Meets Realism (at the Cost of Speed)

**Diffusion models** refuse to take the leap from noise to image in one jump. First, a fixed **forward Markov chain** slowly buries clean data under Gaussian noise using a variance schedule $\beta_t \in (0, 1)$. Then a neural network (usually a **U-Net**, preserving sharp edges via skip connections alongside global context) learns the **reverse denoising process** using a remarkably clean objective:

$$
\mathcal{L}_{\text{simple}} = \mathbb{E}_{t,\, x_0,\, \epsilon}\!\left[\|\epsilon - \epsilon_\theta(x_t, t)\|^2\right]
$$

In plain English, you grab a noisy image at random step $t$ and train the network with plain MSE to guess *which exact Gaussian noise* was just added. With zero adversarial game, training scales smoothly with **zero mode collapse** and state-of-the-art realism and diversity. The catch is **sampling latency**: while training parallelizes across random steps $t$, *inference* has to chain hundreds or thousands of sequential denoising steps. **Latent Diffusion Models (LDMs)** cut pixel-space cost by running diffusion inside a pretrained autoencoder's compressed latent space (often steered by text cross-attention), though multi-step sampling is still much slower than single-pass VAEs or GANs.

## Generative Model Comparison Matrix

| Dimension | Classical Autoencoders | VAEs | GANs | Diffusion Models |
| :--- | :--- | :--- | :--- | :--- |
| **Paradigm** | Deterministic bottleneck | Probabilistic explicit density | Implicit minimax game | Iterative denoising |
| **Latent Space** | Unregularized, unmapped gaps | Smooth Gaussian (KL-regularized) | No encoder; prior noise input | Pixel space (DDPM) or latent (LDM) |
| **Training Stability** | High (regression loss) | High (ELBO objective) | Low (mode collapse, volatility) | Very high (noise MSE loss) |
| **Output Quality** | Poor on random samples | Low–moderate (blurry/smooth) | High sharpness, lower diversity | Excellent detail & diversity |
| **Sampling Speed** | Fast (1 pass) | Fast (1 pass) | Fast (1 pass) | Slow (hundreds of passes) |

> [!summary] The Execution Inversion Profile (Huge Exam Point!)
> **GANs** train *unstably* but sample *fast* in one pass. **Diffusion models** flip that upside down: they train *reliably* with zero mode collapse, but sample *slowly* across many sequential steps—making sampling latency reduction the biggest frontier post-diffusion.

Across all twelve weeks, you can diagnose **any** modern AI system with four questions: *(1) What inductive bias is hardcoded vs. learned at scale? (2) How does it use parallel hardware in training and inference? (3) How are its loss and latent space built for stability and fidelity? (4) How are its deployed weights adapted, aligned, grounded, and orchestrated?*

---

# Exam Cheat Sheet: Key Points to Write

## Key Terms & Plain-English Meanings

| Term / Acronym | Plain-English Exam Meaning |
| :--- | :--- |
| **Inductive Bias** | Built-in structural assumptions wired into an architecture *before* training (e.g., CNN locality). |
| **BPTT** | Backpropagation through time; unrolling an RNN across steps $t = 1 \dots T$ to compute gradients. |
| **Scaled Dot-Product Attention** | Parallel token-matching via $QK^T / \sqrt{d_k}$; scaling keeps softmax from saturating. |
| **PEFT / LoRA / QLoRA** | Adapting frozen LLMs cheaply: LoRA trains low-rank updates ($0\text{ ms}$ merged latency); QLoRA adds $4$-bit quantization. |
| **Reparameterization Trick** | Writing $z = \mu + \sigma \odot \epsilon$ so backprop flows around random sampling in a VAE. |
| **ELBO** | VAE objective balancing reconstruction fidelity against a KL-divergence pull toward $\mathcal{N}(0, I)$. |
| **Mode Collapse** | GAN failure where the generator keeps outputting a narrow set of templates that fool $D$. |
| **DDPM vs. LDM** | DDPM diffuses in raw pixel space; LDM diffuses inside a pretrained autoencoder's compressed latent space. |
| **MDP & RLHF** | MDP frames RL decisions (with discount $\gamma \in [0, 1)$); RLHF aligns LLMs to human preferences using a reward model + PPO. |
| **RAG / MAS / MCP / A2A** | RAG grounds LLMs in vector-retrieved passages; MAS orchestrates tool-calling agents via state checkpoints, MCP, and A2A. |

## If Asked in the Exam

1. **Trace the evolution from CNNs and RNNs to Transformers and ViTs:** Lead with the **inductive bias vs. scale** trade-off. Mention CNN locality/translation invariance (and slow receptive-field growth), RNN temporal weight sharing (and BPTT decay + the **$O(n)$ sequential hardware bottleneck**), Transformer parallel global attention (and its $O(n^2)$ bill), and ViT patch tokenization ($N = HW/P^2$). Always add the two qualifications: **data volume** and **parallel hardware**.
2. **Explain why Transformers replaced RNNs:** Distinguish clearly between the two problems: vanishing gradients motivated **LSTMs/GRUs**, whereas the **sequential hardware bottleneck** on parallel GPUs forced the jump to Transformers.
3. **Compare Autoencoders, VAEs, GANs, and Diffusion Models:** Tell it as a causal chain—unmapped gaps (AE) → KL-smoothed latents & blur (VAE, reparameterization + ELBO) → minimax sharpness & volatility/mode collapse (GAN, Nash equilibrium, WGAN fix) → stable stepwise denoising & sampling latency (Diffusion, U-Net, DDPM vs. LDM). End with the **execution inversion profile**.
4. **How do you take a pretrained LLM into production?** Cover all four levers from Weeks 11–12: alignment (**RLHF** with reward model + PPO), low-memory adaptation (**PEFT**: LoRA, QLoRA, prompt/prefix tuning), grounding against stale weights/hallucinations (**RAG** with vector stores & LangChain), and action (**PEAS**, Observe–Reason–Act–Refine agents, **Agentic RAG**, **MAS** with checkpointing, MCP, and A2A).
5. **Contrast key architectural pairs:** Be ready with sharp 1-line contrasts for **encoder-only (BERT, MLM/NSP) vs. decoder-only (GPT, causal autoregressive)**, **self-attention vs. causal attention vs. cross-attention**, **discriminative ($P(y \mid x)$) vs. generative ($P(x)$)**, and **deterministic (greedy/beam) vs. stochastic (top-$k$/nucleus) decoding**.

## Common Traps to Avoid

- **Mixing up the three "biases":** Architectural **inductive bias** (structural wiring priors) is *not* statistical estimator bias and *not* the learnable additive layer vector $b$ in $h_t$.
- **Assuming ViTs always beat CNNs:** Pure ViTs lose to CNNs on small or medium datasets without massive pretraining; they only pull ahead once data and compute scale up (or when helped by DeiT distillation / Swin windows).
- **Saying diffusion models are "always better" than GANs:** They dominate on stability, diversity, and sharpness, but lose badly on **inference speed** due to hundreds of sequential denoising steps (even as LDMs cut pixel-space cost).
- **Confusing the symbol $N$ or reused terms:** In Section 13.3, $N$ is the ViT **patch count**; in Section 13.4, $N$ is the **dataset sample count**. Likewise, never assume *encoder-decoder*, *skip connection*, or *latent space* means the same thing in Week 3, Week 5, Week 8, and Week 10.
