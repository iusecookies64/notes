> [!info] Beginner-Friendly Lean Notes
> **What This Week Answers:** How do all 12 weeks of Deep Learning fit together into one unified story—so you can compare any representation architecture (CNN, RNN, Transformer, ViT) or generative model (AE, VAE, GAN, Diffusion) effortlessly in an exam?
> **Read Time:** ~9–10 min | **Full Detailed Notes:** [Open Original Note](<../../Trimester 4/Deep Learning/Week 13 - Course Recap and Architectural Review.md>)

# The Big Picture: One Continuous Story Across All 12 Weeks

Don't try to memorize 12 isolated chapters! The entire course follows **one clean overarching arc**:
1. **Backbone evolution:** Hand-crafted rules (spatial CNN filters, step-by-step RNN loops) progressively give way to **flexible, massively parallel global attention** as data and GPU compute scale.
2. **Task expansion:** Models expand from **discriminative** labeling ($P(y \mid x)$) $\to$ **generative** creation ($P(x)$) $\to$ **autonomous action & aligned enterprise systems** (RL, RLHF, PEFT, RAG, Multi-Agent Systems).

Week 13 locks in the full syllabus across four capstone views: the **12-week journey & 4 unifying pillars** (`13.1`) → **7 rapid-fire module revision cards** (`13.2`) → the **Architecture Showdown: CNNs vs. RNNs vs. Transformers vs. ViTs** (`13.3`) → the **Generative Showdown: Autoencoders vs. VAEs vs. GANs vs. Diffusion** (`13.4`).

---

# 13.1 The 12-Week Learning Journey & Five Course Outcomes

Every topic maps to **five Course Learning Outcomes (CLOs)**: **(1)** Foundations & optimization, **(2)** Computer Vision (CNNs, transfer learning, YOLO), **(3)** Sequences & Attention (RNNs, Transformers, ViTs), **(4)** Generative models (VAEs, GANs, Diffusion), and **(5)** Adaptive AI & Alignment (RL/DQN/PPO, RLHF, PEFT/LoRA, RAG, Multi-Agent Systems).

## The Complete 12-Week Roadmap at a Glance

| Week | Core Problem Solved | Signature Math / Architecture | PyTorch Lab |
| :---: | :--- | :--- | :--- |
| **1** | Replace manual ML features | Backprop, non-convex landscapes, MSE / cross-entropy, vanishing gradients, GPUs | Neural net + custom loop & optimizer benchmark |
| **2** | Dense layers explode on raw pixels ($224^2 \times 3 > 150\text{K}$) | **CNNs** (spatial hierarchy, translation invariance, pooling, dropout, BatchNorm, $F_1$, transfer learning) | CIFAR-10 CNN from scratch vs. transfer learning |
| **3** | Deep vision, fast detection & pixel masks | **AlexNet** (ReLU), **VGG** ($3\times 3$ stacks), **YOLO** (1-shot grid + IoU), **U-Net** (encoder–decoder + skips) | AlexNet/VGG from scratch + Ultralytics YOLO |
| **4** | Variable-length ordered sequences | **RNNs** (weight sharing, BPTT decay), **LSTM** (cell state + 3 gates), **GRU** (2 gates), Seq2Seq bottleneck | LSTM text generation / sentiment |
| **5** | Serial RNN stalls & Seq2Seq bottleneck | **Transformer**: scaled dot-product self-attention ($Q, K, V$), multi-head, positional encodings, causal & cross-attention | Self-attention & multi-head from scratch |
| **6** | Scaling Transformers to LLMs | **BERT** (encoder, MLM/NSP), **GPT** (decoder, autoregressive), **BPE/WordPiece/SentencePiece**, greedy/beam/top-$k$/top-$p$ | DistilBERT fine-tuning (Hugging Face) |
| **7** | Unify vision & language backbones | **ViT** (patch embeddings, `[CLS]`, global attention), inductive bias vs. scale, **DeiT**, **Swin** | Patch embedding + `timm` / HF vision fine-tuning |
| **8** | Generate new data $P(x)$ smoothly | **Autoencoders** (sparse, denoising, contractive) $\to$ **VAEs** (probabilistic latents, reparameterization, **ELBO**) | MNIST VAE + latent interpolation |
| **9** | Fix blurry VAE pixel averages | **GANs** (minimax Nash game), **WGAN-GP** (Earth Mover's distance), DCGAN, cGAN, CycleGAN, InfoGAN | DCGAN digit/face synthesis |
| **10** | Get GAN sharpness + VAE stability | **DDPMs** (forward Markov noise, noise-MSE U-Net), **LDMs** (latent diffusion), CFG, **ControlNet** | DDPM pipeline (`diffusers`) |
| **11** | Act in live worlds for delayed rewards | **MDPs** ($\gamma$), Bellman, **DQN** (replay + target net), **REINFORCE / A2C / PPO**, **RLHF** | DQN on Gymnasium `CartPole` |
| **12** | Ship billion-param LLMs in production | **LoRA / QLoRA**, prompt/prefix tuning, **RAG** (LangChain + vector DB), **ReAct** agents, **Agentic RAG / MAS** (MCP, A2A) | `peft` LoRA + ReAct tool-calling agent |

> [!note] Four Unifying Pillars (and Evolving Buzzwords to Watch!)
> **Four Pillars:** (1) Non-convex optimization & gradient flow; (2) Local primitives $\to$ parallel global attention; (3) Probabilistic blur (VAE) $\to$ sharp volatility (GAN) $\to$ stable stepwise denoising (Diffusion); (4) Adaptive, aligned, grounded multi-agent AI.
> **Watch reused words:** *Encoder–decoder* & *skip connections* start as spatial U-Net concatenation (W3), shift to sequence transduction + additive Transformer residuals (W5), and power latent compression (W8/W10)! Also distinguish **self-attention**, **causal self-attention**, and **cross-attention**.

---

# 13.2 Seven Module Revision Cards (Ultra-Fast Cram Table)

The overarching thesis across all seven modules: **hand-engineered structural rules are progressively replaced by structure learned from massive data and parallel compute.**

| Module (Weeks) | Core Territory | Must-Recall Exam Anchors |
| :--- | :--- | :--- |
| **M1 (W1)** | Deep Learning Foundations | Parameterized functions, backprop, hyperparameters, vanishing gradients, MSE vs. cross-entropy, GPU parallelism |
| **M2 (W2–3)** | Vision, CNNs & Detection | Hardcoded locality & translation invariance; AlexNet $\to$ VGG uniform $3\times 3$ stacks; YOLO 1-shot grid regression |
| **M3 (W4)** | Sequences & Recurrence | Time weight sharing; BPTT vanishing/exploding gradients $\to$ LSTM/GRU gates; Seq2Seq fixed-vector bottleneck |
| **M4 (W5–6)** | Transformers & LLMs | Parallel $Q, K, V$ attention + positional encodings; BERT vs. GPT archetypes; BPE/SentencePiece; emergent scaling |
| **M5 (W7)** | Vision Transformers | Images as patch sentences; global layer-1 attention; high data hunger $\to$ hierarchical **Swin** windows & **DeiT** |
| **M6 (W8–10)** | Generative Frameworks | VAE (reparameterization + ELBO) $\to$ GAN (minimax + WGAN) $\to$ DDPM (noise MSE) $\to$ LDM (latent speedup) |
| **M7 (W11–12)** | RL & LLM Production | MDPs, DQN/PPO, RLHF alignment; LoRA/QLoRA low-VRAM tuning; RAG grounding; multi-agent orchestration |

---

# 13.3 Architecture Showdown: CNNs vs. RNNs vs. Transformers vs. ViTs

Comparing these four backbones boils down to one central trade-off: **how much architectural inductive bias** *(built-in structural assumptions wired into layers before training—distinct from statistical bias or additive layer bias vector $b$!)* **should you hardcode versus learn from scale?**

1. **CNNs (Hardcoded Spatial Rules):** Build in **locality** (neighboring pixels relate strongly) and **translation invariance** (a visual feature means the same thing anywhere on the canvas). Sliding a $3\times 3$ kernel $K$ via 2D convolution $S(i,j) = \sum_m \sum_n I(i-m, j-n)\,K(m,n)$ *(PyTorch computes cross-correlation $I(i+m, j+n)$, learning the identical function class)* cuts a $224 \times 224$ detector from $50{,}176$ weights down to **$9$ shared parameters**!
   - *Strength:* Great sample efficiency on small/medium datasets.
   - *Constraint:* **Receptive field** grows slowly and linearly with depth (two $3\times 3$ layers cover only $5\times 5$), requiring deep stacks (VGG-16/19) for global context.
2. **RNNs / LSTMs / GRUs (Hardcoded Time Order):** Process variable-length sequences via recursive hidden state $h_t = \tanh(W_{hh} h_{t-1} + W_{xh} x_t + b)$, reusing $(W_{hh}, W_{xh})$ across time.
   - *Two bottlenecks:* (1) **BPTT exponential gradient decay/explosion** (multiplying $0.8^{50} \approx 1.4\times 10^{-5}$, $1.2^{50} \approx 9{,}100$)—eased by LSTM/GRU gates; (2) **Strict $O(n)$ sequential hardware bottleneck** (step $t$ must wait for $t-1$, leaving parallel GPUs idle!).
   > [!warning] The True Catalyst Behind Transformers
   > Vanishing gradients motivated LSTMs/GRUs, **but the $O(n)$ sequential GPU bottleneck forced the leap to Transformers**—serial loops simply couldn't scale on parallel GPU clusters!
3. **Transformers (Bias-Free Global Self-Attention):** Connects every token to every other token in parallel:
   $$
   \text{Attention}(Q, K, V) = \text{softmax}\!\left(\frac{QK^T}{\sqrt{d_k}}\right) V
   $$
   Dividing by $\sqrt{d_k}$ keeps dot-product variance at $1$ so softmax doesn't saturate; **multi-head attention** tracks multiple relationships concurrently; **positional encodings** restore order (since pure attention is **permutation-invariant**).
   - *The Quadratic Bill:* Pairwise $n \times n$ scoring scales as **$O(n^2)$**! Doubling $n = 1{,}000 \to 2{,}000$ quadruples entries ($1\text{M} \to 4\text{M}$); $10\times$ length = **$100\times$ cost**!
4. **Vision Transformers / ViTs (Closing the Circle):** Slices an $H \times W$ image into non-overlapping $P \times P$ patches, yielding $N = \frac{H \cdot W}{P^2}$ tokens (on $224 \times 224$, $P=16 \implies 196$ tokens; halving $P=8 \implies 784$ tokens and **$16\times$ attention cost!**), prepends `[CLS]`, adds 1D positional embeddings, and drops CNN spatial priors completely. Underperforms CNNs on small data, yet **beats CNNs at massive pretraining scale** by connecting distant pixels in Layer 1!

| Attribute | CNNs | RNNs (LSTM / GRU) | Transformers | Vision Transformers (ViTs) |
| :--- | :--- | :--- | :--- | :--- |
| **Engine** | Local sliding filter kernels | Recursive hidden-state loop | Scaled dot-product attention | Patch tokens + self-attention |
| **Inductive Bias** | **High** (locality & shift invariance) | **High** (sequential time order) | **None** (permutation-invariant) | **Low** (learns geometry from data) |
| **Compute Profile** | Parallel over local image regions | Strictly sequential ($O(n)$ serial) | Massively parallel ($O(n^2)$) | Massively parallel over patches |
| **Context Scaling** | Weak (linearly growing receptive field) | Moderate (gated, recurrence-bound) | Excellent (all-to-all global) | Excellent (canvas-wide global) |
| **Data Needed** | **Small / medium** datasets | Short ordered sequences | Large pretraining datasets | **Massive** pretraining datasets |

> [!warning] Two Real-World Qualifications (Don't Oversimplify in Exams!)
> 1. **Data Volume Matters:** Low-bias Transformers/ViTs win *only* at huge data scale; on small/medium datasets without massive pretraining, high-bias **CNNs still win!**
> 2. **Hardware Shapes Winners:** Self-attention dominates because modern **parallel GPU clusters** reward wide matrix multiplication over serial loops.

---

# 13.4 Generative Showdown: Autoencoders vs. VAEs vs. GANs vs. Diffusion

Think of the four generative families as a **causal chain**—every new family solves its predecessor's biggest headache while introducing a new trade-off among *sharpness*, *stability/diversity*, and *sampling speed*:

1. **Classical Autoencoders (Deterministic Compression):** Self-supervised encoder–decoder minimizing MSE ($\mathcal{L}_{\text{AE}} = \frac{1}{N}\sum \|x_i - \hat{x}_i\|^2$); regularized variants (**denoising**, **sparse**, **contractive** Jacobian penalty) prevent trivial copying.
   - *Fatal generative flaw:* Unconstrained latent space has **unmapped gaps**—picking a random coordinate generates garbled junk!
2. **Variational Autoencoders / VAEs (Smooth Probabilistic Map):** Encoder predicts Gaussian $(\mu, \log\sigma^2)$; **reparameterization trick** ($z = \mu + \sigma \odot \epsilon$) restores backprop through sampling; maximizes **ELBO**:
   $$
   \mathcal{L}_{\text{ELBO}} = \mathbb{E}_{q_\phi(z \mid x)}[\log p_\theta(x \mid z)] - D_{\text{KL}}\!\left(q_\phi(z \mid x)\,\|\,p(z)\right)
   $$
   - *Fixed:* Smooth, gap-free latent space ideal for interpolation and LDM compression!
   - *New flaw:* Pixel-wise reconstruction expectations average high-frequency details $\to$ **blurry outputs**.
3. **GANs (Adversarial Sharpness):** Drops encoder & explicit density for a zero-sum minimax game ($\min_G \max_D V(D,G)$) targeting **Nash equilibrium** ($D = 0.5$).
   - *Fixed:* Razor-sharp, lifelike images in **one fast forward pass**!
   - *New flaw:* **Vanishing gradients** & **mode collapse** (mitigated by WGAN-GP, DCGAN, cGAN, yet still temperamental).
4. **Diffusion Models (Stepwise Noise Reversal):** Fixed forward Markov chain ($q(x_t \mid x_{t-1}) = \mathcal{N}(\sqrt{1-\beta_t}\, x_{t-1}, \beta_t I)$) + U-Net reverse noise regression ($\mathcal{L}_{\text{simple}} = \mathbb{E}[\|\epsilon - \epsilon_\theta(x_t, t)\|^2]$).
   - *Fixed:* State-of-the-art sharpness, rock-solid training, and **zero mode collapse**!
   - *New flaw:* **Slow multi-step sampling latency** (hundreds of sequential steps)—greatly reduced by **Latent Diffusion (LDMs)** running inside a pretrained autoencoder's latent space, yet still slower than 1-pass VAEs/GANs!

| Dimension | Classical AE | VAE | GAN | Diffusion (DDPM / LDM) |
| :--- | :--- | :--- | :--- | :--- |
| **Paradigm** | Deterministic compression | Probabilistic explicit density | Implicit minimax game | Iterative noise reversal |
| **Latent Space** | Un-regularized; wide gaps | Smooth Gaussian (KL) | No encoder (prior noise $z$) | Pixel space or compressed LDM latent |
| **Training Stability** | High (plain MSE) | High (ELBO bound) | **Low** (mode collapse, volatility) | **Massively stable** (noise MSE) |
| **Sample Quality** | Poor on random draws | Moderate (oversmoothed blur) | High (sharp, lower variety) | **State-of-the-art** (sharp + diverse) |
| **Inference Speed** | Fast (1 pass) | Fast (1 pass) | **Fast (1 pass)** | **Slow** (hundreds of sequential steps) |

> [!note] The Execution Inversion Profile & Four Master Diagnostic Questions
> Notice the mirror flip: **GANs train unstably yet sample in 1 instant pass; Diffusion trains calmly yet samples slowly over many steps** (making fast sampling the main frontier!).
> Use these **4 diagnostic questions** to critique *any* modern AI system in an exam essay:
> 1. What **inductive bias** does it hardcode vs. learn from scale?
> 2. How does it exploit **parallel GPU hardware** in training & inference?
> 3. How are its **loss and latent space** designed for stability vs. fidelity?
> 4. In deployment, how is it **adapted** (PEFT), **aligned** (RLHF), **grounded** (RAG), and **orchestrated** (Agents/MAS)?

---

# Quick Exam Cheat Sheet

## Plain-English Word List

| Term | Simple Meaning |
| :--- | :--- |
| **Inductive Bias** | Built-in architectural assumptions wired in before training (NOT statistical bias or additive layer bias $b$!). |
| **Receptive Field** | Region of input pixels an output neuron can see (grows linearly with CNN depth vs. instant global in ViTs). |
| **Sequential Bottleneck ($O(n)$)** | Serial RNN dependency ($h_t$ waits on $h_{t-1}$) starving parallel GPUs—the main trigger for Transformers. |
| **Quadratic Complexity ($O(n^2)$)** | All-to-all Transformer attention matrix cost ($10\times$ longer sequence $\implies 100\times$ compute/memory!). |
| **Patch Tokenization ($N = HW/P^2$)** | Slicing an image into $P\times P$ tiles so ViTs process pixels identically to text tokens (halving $P \implies 16\times$ attention cost!). |
| **Unmapped Latent Gaps** | Empty holes in deterministic AE latent space causing garbled random samples (fixed by VAE KL regularization). |
| **Execution Inversion Profile** | GANs = hard training, fast 1-pass inference; Diffusion = easy stable training, slow multi-step inference. |
| **Latent Diffusion Convergence** | Combines Week 8 autoencoders (Stage 1 compression), Week 3 U-Nets, Week 5 cross-attention, and Week 10 denoising! |

## How to Answer Typical Subjective Exam Questions

1. **"Explain the architectural progression from CNNs $\to$ RNNs $\to$ Transformers $\to$ ViTs."** — Frame around **inductive bias vs. scale**. CNNs hardcode locality/translation invariance (great on small data, slow linear receptive field). RNNs hardcode time order (BPTT decay $\to$ LSTM/GRU, plus fatal $O(n)$ **serial GPU bottleneck**). Transformers drop priors for parallel $O(n^2)$ global attention + positional encodings. ViTs slice images into $N = HW/P^2$ patches to unify vision/text—winning at massive pretraining scale, while **CNNs still win on small data**!
2. **"Why did Transformers replace RNNs even after LSTMs and GRUs solved vanishing gradients?"** — Highlight the **hardware-driven catalyst**: LSTMs/GRUs used cell states and gates to ease BPTT gradient decay, yet remained strictly **$O(n)$ sequential** ($h_t$ depends on $h_{t-1}$). Transformers process all tokens in parallel matrix ops suited to GPU clusters, trading serial delay for $O(n^2)$ pairwise attention.
3. **"Trace the causal chain of generative models from Autoencoders $\to$ VAEs $\to$ GANs $\to$ Diffusion."** — Every step fixes its predecessor's failure: **AEs** suffer unmapped latent gaps $\to$ **VAEs** add Gaussian KL + reparameterization + ELBO for smooth latents, but pixel averaging causes **blur** $\to$ **GANs** remove pixel MSE for sharp 1-pass minimax synthesis, introducing **volatility & mode collapse** $\to$ **Diffusion** uses stable stepwise noise MSE for peak sharpness + full diversity, introducing **sampling latency** (partially eased by **LDMs**).
4. **"How do the four generative families trade off stability, quality, diversity, and inference speed?"** — Draw/summarize the 4-way matrix and highlight the **Execution Inversion Profile** (GANs train unstably / sample in 1 pass vs. Diffusion trains stably / samples slowly across hundreds of steps), noting how VAEs now serve as Stage 1 compressors inside Latent Diffusion!
5. **"Using the course's 4 diagnostic lenses, evaluate how a modern production AI system combines Weeks 1–12."** — Walk through **(1) Inductive bias & backbone** (parallel Transformer/ViT scaled via BPE & GPUs), **(2) Hardware parallelism** ($O(n^2)$ attention vs. serial bottlenecks), **(3) Objective & latent design** (autoregressive/ELBO/minimax/noise-MSE), and **(4) Production adaptation** (RLHF alignment, LoRA/QLoRA low-VRAM tuning, governed RAG grounding, and multi-agent MCP/A2A orchestration).
