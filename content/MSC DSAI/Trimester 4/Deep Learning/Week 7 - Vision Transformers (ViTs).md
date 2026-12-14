Across the first half of this course, two distinct architectural worlds evolved almost completely in parallel. In Weeks 2 and 3, Convolutional Neural Networks (CNNs)—from VGG and ResNet to YOLO and U-Net—proved themselves masters of computer vision by baking spatial geometry directly into small, sliding filters. Then, in Weeks 5 and 6, Transformers revolutionized Natural Language Processing (NLP) by discarding rigid local scanning in favor of global self-attention, allowing every token in a sequence to interact directly with every other token in parallel.

Week 7 closes that architectural circle by asking a deceptively simple question: *what happens if we slice a 2D image into a grid of small squares, treat each square just like a word token, and hand the resulting sequence straight to a standard Transformer encoder?* To answer that, we will first trace the **Vision Transformer (ViT)** architecture end-to-end from raw pixels to class probabilities (`7.1`), then open up the engine of visual self-attention to confront its quadratic cost wall and the pretraining and regularization recipes needed to tame data-hungry ViTs (`7.2`). From there, we compare CNNs and ViTs head-to-head and study how landmark successors like **DeiT**, the **Swin Transformer**, and CNN–ViT hybrids overcome vanilla ViT's limits (`7.3`), see how this single backbone transfers across medical imaging, Earth observation, and video (`7.4`), and finally build a ViT from scratch and fine-tune an ImageNet-pretrained `vit_b_16` on CIFAR-10 in PyTorch (`7.5`).

# 7.1 Introduction to Vision Transformers and Their Architecture

## From CNNs to Vision Transformers

For nearly a decade, Convolutional Neural Networks (CNNs) were the undisputed workhorses of computer vision. Yet over the past few years, the very same Transformer architecture that reshaped NLP has fundamentally transformed how neural networks perceive images. To understand *why* Vision Transformers (ViTs) emerged—and why they did not simply make CNNs obsolete overnight—we first need to look closely at what made CNNs so effective in the first place, and where their hard-wired design starts to hit a ceiling.

### The CNN Era: Localized Feature Extraction

Recall from Weeks 2 and 3 that a CNN reads an image from the bottom up: early layers inspect tiny pixel neighborhoods to spot edges and color gradients, middle layers assemble those edges into textures and object parts, and deep layers compose parts into full semantic objects. Three architectural pillars define this localized paradigm:

1. **Sliding Kernels:** Small, learned weight matrices (filters, such as $3 \times 3$ kernels) slide across the spatial grid of the image, computing localized dot products to detect edges, textures, and color gradients.
2. **Strong Inductive Bias:** CNNs hard-code two geometric assumptions directly into their wiring: **spatial locality** (the assumption that pixels close to one another are far more strongly related than pixels on opposite sides of the frame) and **translation equivariance / invariance**. It helps to keep those two translation properties distinct: *translation equivariance* means that shifting an object in the input image shifts its detected feature map by the exact same offset (because the same kernel weights slide everywhere), whereas *translation invariance* means the final prediction stays unchanged regardless of where the object sits in the frame (achieved once pooling aggregates features across locations). Because a CNN never has to rediscover these basic rules of 2D space from scratch, it learns remarkably efficiently on small and mid-sized datasets.
3. **Pooling:** Progressively downsampling spatial feature maps (such as taking the maximum or average within $2 \times 2$ blocks) reduces computational cost while preserving the strongest, most dominant activations as representations move deeper into the network.

> [!note] Overloaded Term: "Inductive Bias"
> In machine learning, the word *bias* wears at least three different hats. Here, **inductive bias** refers to the built-in structural assumptions an architecture makes about the problem before seeing a single training example (such as a CNN assuming spatial locality and weight sharing). Do not confuse this with the additive scalar **neuron bias** $b$ in $\mathbf{w}^\top \mathbf{x} + b$, nor with **statistical estimator bias** ($\mathbb{E}[\hat{\theta}] - \theta$) from the bias–variance trade-off.

This local-to-global hierarchy works wonderfully when training data is modest. So why did vision researchers bother looking for an alternative?

### Three Motivations for Moving Beyond CNNs

The shift from convolutions to self-attention in computer vision was driven by three converging forces:

1. **The Limited Receptive Field:** A neuron's **receptive field** is the region of the original input image that can influence its activation. Because convolutional kernels are spatially tiny and fixed, a single convolutional layer only sees a small neighborhood of pixels. Capturing **long-range dependencies** across distant corners of a scene—say, relating the left and right edges of a high-resolution image to decide whether two separated segments belong to the same bridge—requires stacking dozens of convolutional layers so the receptive field gradually widens. Stacking deep layers is computationally expensive and still offers only an indirect, blurred approximation of true global interaction.
2. **The NLP Catalyst (and Multimodal Unification):** As we saw in Weeks 5 and 6, Transformers in NLP demonstrated that global self-attention learns richer, more flexible relationships than rigid local operations. Beyond pure image accuracy, CNNs are not natively built to process language. When modern applications pair visual inputs with text—such as matching photographs to captions or answering questions about a diagram—extending the Transformer architecture from text to images enables **multimodal unification**: both language and vision live inside one shared sequence-of-embeddings and attention framework.
3. **The Scaling Advantage:** When trained on massive datasets exceeding $100\text{M}$ images, Vision Transformers consistently outperform CNNs. At that scale, a CNN's hard-coded local priors actually turn into a glass ceiling, restricting the kinds of patterns the model can express. A ViT's lack of rigid architectural assumptions becomes a decisive asset, freeing the network to discover richer visual relationships directly from data.

### The Patch-Based Revolution and the Hybrid Horizon

That raises the central engineering puzzle of Week 7: *how do you feed a two-dimensional grid of pixels into a Transformer built for one-dimensional sequences of words?*

Your first instinct might be to flatten the image and treat every individual pixel as its own token. Try the arithmetic on a standard $224 \times 224$ photograph, though, and that idea collapses instantly: the image holds $224 \times 224 = 50{,}176$ pixels. Because standard self-attention compares every token against every other token, a single attention head in a single layer would need to compute $50{,}176^2 \approx 2.52 \times 10^9$ pairwise attention weights—over two and a half billion scores for one image!

Vision Transformers sidestep this explosion with a remarkably simple insight: instead of treating individual pixels as words, group small blocks of pixels into **patches** and treat each patch as a visual token. Doing so transforms a 2D image into a Transformer-ready sequence in four clean steps:

1. **Partition:** Divide the image into a regular grid of non-overlapping $16 \times 16$ pixel patches. On a $224 \times 224$ image, this produces just $14 \times 14 = 196$ patches—shrinking the attention matrix from $2.52 \times 10^9$ entries down to $196^2 = 38{,}416$ entries (a reduction of more than $65{,}000\times$).
2. **Embed:** Flatten each $16 \times 16$ patch across its color channels into a one-dimensional numerical vector, then linearly project it into a fixed-size embedding space.
3. **Encode Position:** Add learnable positional encodings to every patch vector so the model knows where on the 2D canvas each patch came from.
4. **Attend Globally:** Pass the sequence into self-attention layers so every patch communicates directly and simultaneously with every other patch, giving every layer a **global receptive field** from Layer $1$ onward with zero spatial distance limit.

Before we dive into the exact math of ViT, it is worth noting right away that neither pure CNNs nor pure ViTs dominate every real-world setting. As we will explore in Section 7.3, the field has moved into a **hybrid era** exemplified by architectures like the **Swin Transformer**, which combine local windowed attention and hierarchical multi-scale feature maps to recapture CNN-like efficiency while keeping Transformer flexibility. Increasingly, modern vision models converge toward **adaptive receptive fields**—neither permanently trapped in tiny local neighborhoods nor forced to pay full global attention cost everywhere.

## ViT Architecture: From Pixels to Class Predictions

Introduced by Dosovitskiy et al. (2020) in *"An Image is Worth $16 \times 16$ Words: Transformers for Image Recognition at Scale"*, the Vision Transformer replaces convolutional feature extraction entirely with a clean, scalable Transformer encoder. The beauty of their design is its minimalism: **everything inside the Transformer encoder remains essentially identical to the NLP Transformer from Week 5**. All the vision-specific engineering happens right at the front door, where a 3D image tensor is converted into a 1D sequence of numerical vectors.

Let us walk through each piece of that front-door conversion—patch embedding, the `[CLS]` token, and position embeddings—before assembling the complete pipeline.

### Patch Embedding: Bridging 2D Images and 1D Sequences

A standard Transformer encoder expects a 2D matrix of shape $(N, D)$—a sequence of $N$ token vectors, each of length $D$. A raw color image, by contrast, arrives as a 3D tensor $\mathbf{X} \in \mathbb{R}^{C \times H \times W}$, where $C$ is the number of color channels ($C = 3$ for RGB), $H$ is the image height in pixels, and $W$ is the image width in pixels. **Patch embedding** is the linear bridge that converts this $(C, H, W)$ pixel volume into an $(N, D)$ sequence of patch tokens.

> [!abstract] Definition: Patch Embedding
> Given an input image $\mathbf{X} \in \mathbb{R}^{C \times H \times W}$ and a fixed patch size $P$ such that $P$ divides both $H$ and $W$, **patch embedding** partitions $\mathbf{X}$ into
> $$
> N = \frac{H \cdot W}{P^2}
> $$
> non-overlapping patches $\mathbf{x}_p^i \in \mathbb{R}^{P^2 \cdot C}$ for $i = 1, \dots, N$, flattens each patch into a $1\text{D}$ vector, and maps it linearly into a $D$-dimensional latent space via a learnable projection matrix $\mathbf{E} \in \mathbb{R}^{(P^2 \cdot C) \times D}$:
> $$
> \mathbf{e}_i = \mathbf{x}_p^i \mathbf{E} \in \mathbb{R}^{D}, \qquad i = 1, \dots, N.
> $$

Let us translate every piece of this formula into plain English:
- In the patch count $N = \frac{H \cdot W}{P^2}$, the numerator $H \cdot W$ is the total number of pixels in a single 2D spatial plane of the image, while the denominator $P^2 = P \times P$ is the number of pixels inside one square patch. Dividing one by the other yields the exact number of tiles $N$ needed to cover the picture without gaps or overlaps.
- Each flattened patch $\mathbf{x}_p^i \in \mathbb{R}^{P^2 \cdot C}$ stacks all $P^2$ pixels from each of the $C$ color channels into one long row vector of raw pixel intensities.
- The shared learnable weight matrix $\mathbf{E} \in \mathbb{R}^{(P^2 \cdot C) \times D}$ multiplies every flattened patch vector to produce its $D$-dimensional **patch embedding** $\mathbf{e}_i \in \mathbb{R}^{D}$ (for instance, $D = 768$ in ViT-Base). Notice that the *same* matrix $\mathbf{E}$ is applied to all $N$ patches, so every patch is mapped into the same shared visual representation space.

> [!note] Overloaded Terms: "Token", "Embedding", and "Resolution vs. Patch Grid"
> Because ViT borrows terminology directly from NLP, three familiar words shift their operational meaning here:
> - **Token:** In Weeks 5–6, a token was a discrete word or subword ID drawn from a finite dictionary. In ViT, a **token** is a continuous numerical vector representing one flattened $P \times P$ tile of raw pixels (or a special summary vector like `[CLS]`).
> - **Embedding:** In NLP, an embedding layer is a discrete lookup table (`nn.Embedding`) that fetches a row vector by integer word ID. In ViT, **patch embedding** is a *continuous linear transformation* ($\mathbf{x}_p^i \mathbf{E}$) applied to raw pixel values.
> - **Image Resolution vs. Patch Grid Size:** Image *resolution* is measured in pixels as $(H, W)$ (e.g., $224 \times 224$), whereas the **patch grid size** is measured in patches as $(H/P, W/P)$ (e.g., $14 \times 14$). Keeping pixel resolution distinct from patch grid dimensions is essential whenever we count tokens or resize images for pretrained models.

Notice also a strict engineering requirement built into the definition: both $H$ and $W$ must be **evenly divisible** by $P$ so the grid tiles the image cleanly without leftover border pixels. While standard ViT uses strictly disjoint, non-overlapping patches, some specialized variants introduce slight overlap between neighboring patches to capture boundary continuity explicitly. Let us work through the exact numbers for ViT-Base so these tensor shapes become second nature.

> [!example] Example: Computing Patch Count and Sequence Dimensions for ViT-Base
> Consider a standard RGB image of resolution $224 \times 224$ ($H = 224$, $W = 224$, $C = 3$) fed into a Vision Transformer with patch size $P = 16$ and embedding dimension $D = 768$.
>
> 1. Verify that the image can be partitioned cleanly into $16 \times 16$ patches, and compute the total number of patches $N$.
> 2. Determine the dimension of each flattened raw patch vector before linear projection.
> 3. Determine the shape of the token sequence matrix immediately after linear projection, and again after prepending the `[CLS]` token.

**Solution:**

First, we check divisibility along both spatial axes to find the patch grid dimensions:

$$
\frac{H}{P} = \frac{224}{16} = 14, \qquad \frac{W}{P} = \frac{224}{16} = 14.
$$

Because both quotients are exact integers, the $224 \times 224$ pixel image partitions cleanly into a $14 \times 14$ grid of patches. Multiplying the grid height and grid width gives the total number of patch tokens:

$$
N = \frac{H \cdot W}{P^2} = 14 \times 14 = 196.
$$

Next, each $16 \times 16$ patch spans all $C = 3$ RGB color channels, so unrolling a single patch into a $1\text{D}$ vector yields length:

$$
P^2 \cdot C = 16 \times 16 \times 3 = 768.
$$

Interestingly, for $P = 16$ and $C = 3$ in ViT-Base, the raw flattened patch dimension ($768$) happens to equal the latent embedding dimension ($D = 768$), though in general $D$ is an independent hyperparameter we can set smaller or larger than $P^2 \cdot C$. Applying the learnable linear projection $\mathbf{E} \in \mathbb{R}^{768 \times 768}$ to each of the $196$ flattened patches produces a patch token sequence matrix of shape $(196, 768)$. Finally, prepending the single learnable `[CLS]` token (which we examine next) increases the sequence length from $N$ to $N + 1$, giving an input sequence matrix of shape $(197, 768)$ for the Transformer encoder. $\blacksquare$

### The Learnable `[CLS]` Token: Global Image Representation

Once patch embedding hands us $N$ separate $D$-dimensional patch vectors, we immediately face a practical design question: *how do we collapse $N$ patch representations into a single classification decision for the whole image?* A CNN solves this with global spatial average pooling—averaging each feature channel across height and width. A standard Transformer encoder, however, outputs one updated vector for every input token and has no built-in spatial pooling layer.

Drawing directly from BERT in Week 6—where a special `[CLS]` token was prepended to every sentence to collect a sentence-level summary—ViT prepends a learnable classification token to the sequence of visual patches.

> [!abstract] Definition: Class (`[CLS]`) Token
> The **`[CLS]` token** is a single learnable embedding vector $\mathbf{x}_{\text{class}} \in \mathbb{R}^{D}$ prepended to the sequence of $N$ patch embeddings prior to entering the Transformer encoder, creating a total sequence length of $N + 1$. Its final encoder output state serves as the aggregated global image representation passed to the classification head.

Think of the `[CLS]` token as a dedicated "summary collector" traveling alongside the $N$ image patches through every encoder block. At the start of training, $\mathbf{x}_{\text{class}}$ is just a single learnable parameter vector—it does not come from any pixel patch. Layer by layer, through multi-head self-attention, it queries all $N$ patch tokens, learns to assign high attention weights to the most informative regions of the scene, and absorbs global context into its own $D$-dimensional vector. By the end of the final encoder block, its output state acts as an attention-pooled summary of the entire image, ready to be handed directly to the classifier.

### Position Embeddings: Injecting Spatial Structure

Even with patch tokens and a `[CLS]` token in hand, one crucial ingredient is still missing. Recall from Week 5 that self-attention computes pairwise dot products between every token and every other token with zero built-in awareness of sequence order or 2D coordinates. Mathematically, pure self-attention is **permutation-invariant**: it treats its input as an unordered bag of tokens.

To see why that is fatal for vision, imagine cutting a photograph of a face into $196$ square jigsaw pieces and throwing them into a bag. If you scramble the order of those $196$ patches—putting an eye in the bottom-right corner and the chin at the top—pure self-attention would compute the exact same pairwise interactions between patches and reach the exact same prediction! Without explicit spatial coordinates, the Transformer cannot tell whether patch $1$ came from the top-left corner or the bottom-right corner.

> [!abstract] Definition: Learnable 1D Position Embeddings
> **Position embeddings** are a learnable matrix $\mathbf{E}_{\text{pos}} \in \mathbb{R}^{(N+1) \times D}$ added element-wise to the concatenated `[CLS]` and patch token embeddings to inject spatial structure into the permutation-invariant Transformer:
> $$
> \mathbf{z}_0 = \left[\mathbf{x}_{\text{class}};\; \mathbf{x}_p^1 \mathbf{E};\; \mathbf{x}_p^2 \mathbf{E};\; \dots;\; \mathbf{x}_p^N \mathbf{E}\right] + \mathbf{E}_{\text{pos}} \in \mathbb{R}^{(N+1) \times D}.
> $$

Reading $\mathbf{z}_0$ term by term clarifies the exact geometry:
- Inside the brackets, we stack $N + 1$ row vectors of dimension $D$: the `[CLS]` vector $\mathbf{x}_{\text{class}}$ sits at index $0$, followed by the $N$ projected patch embeddings $\mathbf{x}_p^1 \mathbf{E}, \dots, \mathbf{x}_p^N \mathbf{E}$.
- The matrix $\mathbf{E}_{\text{pos}}$ has shape $(N + 1) \times D$—one learnable $D$-dimensional position vector for each of the $N$ patch slots plus one for the `[CLS]` token at index $0$. Adding $\mathbf{E}_{\text{pos}}$ element-wise stamps each token with a unique spatial signature before it enters Layer $1$.
- Notice how this differs from the fixed sinusoidal positional encodings we saw in the original 2017 NLP Transformer (Week 5). ViT does not rely on hand-crafted trigonometric formulas; instead, $\mathbf{E}_{\text{pos}}$ is **learned end-to-end by backpropagation**. Remarkably, even though $\mathbf{E}_{\text{pos}}$ is indexed as a flat $1\text{D}$ list of $N + 1$ positions, training teaches the model to discover $2\text{D}$ spatial geometry (row alignment, column alignment, and patch proximity) on its own.

> [!note] Clarifying Patch Flattening and Token Interaction
> A common misconception is that ViT treats individual pixels as tokens or scans separately along the $x$- and $y$-axes. In reality, each token represents a full $P \times P$ **patch** of pixels flattened from 2D into a 1D embedding vector. Once flattened, projected, and augmented with $\mathbf{E}_{\text{pos}}$, the sequence enters standard Transformer self-attention, where every patch token can interact simultaneously with every other patch token in a single global operation.

### The Complete ViT Technical Pipeline

Putting patch embedding, the `[CLS]` token, learnable position embeddings, and the standard Transformer encoder together gives a remarkably clean end-to-end pipeline from raw pixels to class probabilities (such as *bird*, *ball*, or *car*):

1. **Patchify & Flatten:** Partition the input image $\mathbf{X} \in \mathbb{R}^{C \times H \times W}$ into $N = HW / P^2$ non-overlapping $P \times P$ patches and flatten each patch into a vector $\mathbf{x}_p^i \in \mathbb{R}^{P^2 \cdot C}$.
2. **Linear Projection:** Project each flattened patch into latent dimension $D$ using the shared learnable matrix $\mathbf{E} \in \mathbb{R}^{(P^2 \cdot C) \times D}$.
3. **Prepend `[CLS]` & Add Position Embeddings:** Concatenate $\mathbf{x}_{\text{class}}$ at position $0$ and add the learnable $1\text{D}$ position embedding matrix $\mathbf{E}_{\text{pos}}$ element-wise to form the encoder input sequence $\mathbf{z}_0 \in \mathbb{R}^{(N+1) \times D}$.
4. **Transformer Encoder Stack:** Pass $\mathbf{z}_0$ sequentially through $L$ identical Transformer encoder blocks. Inside each block $\ell \in \{1, \dots, L\}$, the token sequence $\mathbf{z}_{\ell-1}$ passes through **Layer Normalization ($\operatorname{LN}$)**, **Multi-Head Self-Attention ($\operatorname{MHSA}$)**, and a position-wise **MLP (Feed-Forward Network)**, with **residual (skip) connections** bridging both sub-layers:
   $$
   \begin{aligned}
   \mathbf{z}'_\ell &= \operatorname{MHSA}(\operatorname{LN}(\mathbf{z}_{\ell-1})) + \mathbf{z}_{\ell-1}, \\
   \mathbf{z}_\ell &= \operatorname{MLP}(\operatorname{LN}(\mathbf{z}'_\ell)) + \mathbf{z}'_\ell.
   \end{aligned}
   $$
   Here $\mathbf{z}_{\ell-1} \in \mathbb{R}^{(N+1) \times D}$ is the sequence entering block $\ell$, $\mathbf{z}'_\ell$ is the intermediate sequence after cross-patch attention mixes information across tokens, and $\mathbf{z}_\ell$ is the block's output after the MLP refines each token independently. Notice an important architectural nuance compared to the original 2017 Transformer in Week 5: where the original NLP paper placed LayerNorm *after* each residual addition (**Post-Norm**), ViT applies LayerNorm *before* each sub-layer (**Pre-Norm**). Placing $\operatorname{LN}$ inside the residual branch leaves an unobstructed identity highway from input to output, which stabilizes gradient flow in deep encoders.
5. **MLP Classification Head:** After the final block $L$, extract only the updated `[CLS]` token vector at index $0$, denoted $\mathbf{z}_L^0 \in \mathbb{R}^D$, pass it through Layer Normalization and an MLP classification head, and convert the resulting logits into class probabilities (for example, via Softmax).

Step back and appreciate how cleanly the engineering separates: once patch embedding and position embeddings convert the 2D image into a $(N + 1) \times D$ matrix of numerical tokens, **the entire rest of the network uses standard Transformer and deep-learning machinery**—multi-head self-attention, feed-forward layers, standard activation functions (such as ReLU, Leaky ReLU, Sigmoid, Tanh, or Softmax at the output), and standard neural loss functions optimized end-to-end via backpropagation.

> [!summary] Key Takeaways from Section 7.1
> - **CNNs vs. ViTs at a Glance:** CNNs excel with limited data thanks to baked-in spatial locality and translation equivariance/invariance, whereas ViTs trade away hard-coded priors for global self-attention that scales superiorly beyond $100\text{M}$ images.
> - **Patch Embedding:** Splitting images into $P \times P$ patches, flattening them, and linearly projecting them into $D$-dimensional vectors converts 2D images into 1D Transformer token sequences while avoiding the quadratic pixel-level explosion.
> - **`[CLS]` Token & Position Embeddings:** The learnable `[CLS]` token aggregates a global image summary for classification, while learnable 1D position embeddings overcome self-attention's permutation invariance.
> - **End-to-End Simplicity & Hybrid Future:** After patch tokenization, ViT relies purely on standard Pre-Norm Transformer encoder blocks (LayerNorm, MHSA, MLP, residuals), while modern hybrid architectures like Swin merge local efficiency with global modeling.

With the architectural skeleton of ViT in place, two urgent questions immediately follow: *how does self-attention actually operate across image patches—and what happens to its cost when image resolution climbs?* And once we strip away CNN inductive biases, *how do we actually train a Vision Transformer without it overfitting or collapsing?* We tackle both in Section 7.2.

---

# 7.2 Self-Attention and Training Vision Transformers

## Self-Attention for Images

Now that we know how an image enters a Vision Transformer as a sequence of patch tokens, let us look inside the engine that powers every encoder block: **visual self-attention**. How do image patches actually "talk" to each other across an entire scene, why does that conversation hit a computational wall at high resolutions, and how do modern attention patterns tame that cost without sacrificing global understanding?

### The Query–Key–Value ($\mathbf{Q}, \mathbf{K}, \mathbf{V}$) Mechanism for Visual Tokens

In Week 5, we saw how self-attention lets every word in a sentence dynamically attend to every other word—resolving pronouns or long-distance grammatical links in a single step. In vision, the exact same mathematical operation lets every image patch dynamically gather context from every other patch, turning isolated $16 \times 16$ pixel tiles into context-aware semantic tokens. Each input token embedding is linearly projected into three distinct vector roles:

> [!abstract] Definition: Visual Self-Attention ($\mathbf{Q}, \mathbf{K}, \mathbf{V}$)
> For a sequence of $N$ patch token embeddings linearly projected into **Queries** $\mathbf{Q} \in \mathbb{R}^{N \times d_k}$, **Keys** $\mathbf{K} \in \mathbb{R}^{N \times d_k}$, and **Values** $\mathbf{V} \in \mathbb{R}^{N \times d_v}$ (with key/query dimension $d_k$ and value dimension $d_v$), scaled dot-product self-attention computes context-aware token representations as
> $$
> \operatorname{Attention}(\mathbf{Q}, \mathbf{K}, \mathbf{V}) = \operatorname{softmax}\!\left(\frac{\mathbf{Q}\mathbf{K}^\top}{\sqrt{d_k}}\right)\mathbf{V},
> $$
> where:
> - **Query ($\mathbf{Q}$):** Represents *what this patch is looking for* in other patches.
> - **Key ($\mathbf{K}$):** Represents *what this patch offers* to match incoming queries.
> - **Value ($\mathbf{V}$):** Holds the *actual visual information* to be extracted and aggregated.

Unpacking every factor in the formula clarifies what happens during a forward pass:
1. **Pairwise Similarity ($\mathbf{Q}\mathbf{K}^\top$):** Multiplying the $N \times d_k$ query matrix by the transposed $d_k \times N$ key matrix produces an $N \times N$ matrix of raw compatibility scores—entry $(i, j)$ measures how strongly patch $i$'s query matches patch $j$'s key.
2. **Variance Scaling ($1 / \sqrt{d_k}$):** Dividing by the square root of the key dimension $d_k$ keeps dot-product magnitudes well-scaled as $d_k$ grows, preventing large raw scores from saturating Softmax into near-zero gradients.
3. **Normalization ($\operatorname{softmax}$):** Applying Softmax row-wise converts each patch's raw scores into non-negative attention weights summing to $1$.
4. **Weighted Aggregation ($\cdot \mathbf{V}$):** Multiplying the $N \times N$ attention weight matrix by the value matrix $\mathbf{V}$ sums the visual information of all patches weighted by their relevance, outputting an enriched vector for every token.

To make that concrete, imagine a photograph of a bird perched against a blue sky. A patch containing the bird's beak sends out a Query looking for complementary anatomical clues; patches containing feathers, eyes, and wings present matching Keys, earning high Softmax weights, while uniform blue sky patches earn near-zero weights. Multiplying those weights by $\mathbf{V}$ enriches the beak token with wing and body context—even if the wing sits ten patches away on the opposite side of the image.

> [!note] How Self-Attention Handles Localized Blur and Noise
> Because multi-head self-attention dynamically computes importance weights across patches, ViTs naturally focus on semantically informative regions while down-weighting blank whitespace or localized quality defects (such as a slightly blurred patch). However, this built-in resilience has limits: if an entire image is severely corrupted or unreadable, the classic "garbage in, garbage out" principle still applies to both CNNs and ViTs.

### The Global Attention Bottleneck: Quadratic Complexity

Global self-attention is extraordinarily expressive: every patch communicates directly with every other patch in a single hop, giving ViT a global receptive field from Layer $1$ onward. Unfortunately, that all-to-all conversation comes with a steep computational price tag.

Because every one of the $N$ tokens computes a similarity score with all $N$ tokens, the attention weight matrix $\mathbf{Q}\mathbf{K}^\top$ has dimensions $N \times N$. Both memory footprint and compute cost therefore scale quadratically as $\mathcal{O}(N^2)$ with the token count $N$. Notice how unforgiving quadratic scaling becomes for 2D images:
- Doubling the number of tokens $N$ quadruples ($2^2 = 4\times$) the attention cost.
- Worse still, doubling an image's height $H$ **and** width $W$ (for example, moving from $224 \times 224$ to $448 \times 448$ with the same $16 \times 16$ patch size) quadruples the patch count $N$, which increases the $N \times N$ attention cost by a factor of $4^2 = 16\times$!

> [!warning] The High-Resolution Bottleneck
> Quadratic $\mathcal{O}(N^2)$ attention complexity severely restricts real-time inference on high-resolution imagery. Domains requiring fine-grained spatial detail—such as **medical imaging** and **satellite analysis**—cannot easily afford full global attention over tens or hundreds of thousands of tokens.

Let us quantify just how dramatically patchification helps—and where even $16 \times 16$ patches start feeling the squeeze—on a high-resolution $512 \times 512$ image.

> [!example] Example: Quantifying the Quadratic Attention Bottleneck at High Resolution
> Consider a high-resolution $512 \times 512$ image.
>
> 1. If every individual pixel were treated directly as a token, how many tokens $N_{\text{pix}}$ would be created, and how many entries would the resulting global attention matrix contain?
> 2. If the same $512 \times 512$ image is instead tokenized into non-overlapping $16 \times 16$ patches, how many patch tokens $N_{\text{patch}}$ are created, and how many entries are in its global attention matrix?
> 3. Compare the two scales and explain the practical consequence for high-resolution deployment.

**Solution:**

1. Treating each pixel of a $512 \times 512$ image as a separate token gives
   $$
   N_{\text{pix}} = 512 \times 512 = 262{,}144 \text{ tokens}.
   $$
   A full global attention matrix over $N_{\text{pix}}$ tokens therefore contains
   $$
   N_{\text{pix}}^2 = (262{,}144)^2 = 68{,}719{,}476{,}736 \approx 6.87 \times 10^{10} \text{ entries},
   $$
   which is vastly too large for real-time inference or standard GPU memory.
2. Using $16 \times 16$ patches reduces the token count by a factor of $16^2 = 256$:
   $$
   N_{\text{patch}} = \frac{512 \times 512}{16^2} = 32 \times 32 = 1{,}024 \text{ tokens}.
   $$
   Its global attention matrix contains
   $$
   N_{\text{patch}}^2 = (1{,}024)^2 = 1{,}048{,}576 \approx 1.05 \times 10^{6} \text{ entries}.
   $$
3. Patchification shrinks the attention matrix by a factor of $256^2 = 65{,}536$, making standard resolutions tractable. Yet notice that just moving from $224 \times 224$ ($38{,}416$ entries) to $512 \times 512$ ($1.05 \times 10^6$ entries) already multiplied the attention matrix by over $27\times$. Scaling further to multi-megapixel medical scans or satellite tiles causes $\mathcal{O}(N^2)$ growth to blow up all over again—directly motivating sub-quadratic local and windowed attention mechanisms. $\blacksquare$

### Exploiting Spatial Regularity: Foveal Vision and Window-Based Attention

Why spend compute comparing every single patch against every distant corner in every single layer when natural images exhibit strong **local spatial structure**? Adjacent pixels and neighboring patches usually belong to the same surface, texture, or object part—spatial locality is not just an old CNN habit, it is a genuine physical property of the visual world.

A remarkably intuitive blueprint comes from **human foveal vision**. The *fovea* is the tiny high-acuity center of the human retina: rather than resolving every detail across our entire field of view simultaneously, our eyes assemble a complete understanding of a scene by taking directed, sharp local glimpses across meaningful regions. **Window-based self-attention** translates this biological principle directly into linear algebra:

1. **Partition** the 2D spatial grid of patch tokens into fixed-size, non-overlapping rectangular local windows (for example, $7 \times 7$ patches per window).
2. **Compute Window Self-Attention** independently among only the patches sitting inside each window, ignoring tokens outside that window during this layer.
3. **Merge Window Outputs** back into the full 2D spatial grid to preserve spatial layout across the image.

Why does this break the quadratic barrier? Because the number of tokens inside each window is held **constant** regardless of how large the full image grows. Computing self-attention inside a single fixed-size window therefore takes a constant amount of work; doubling the total number of tokens $N$ simply doubles the number of windows to process. Total computational cost drops from quadratic $\mathcal{O}(N^2)$ down to **linear $\mathcal{O}(N)$**, making high-resolution imagery tractable once more.

### Advanced Efficient Attention: Shifted Windows and Neighborhood Attention

Restricting attention to fixed non-overlapping windows conquers the $\mathcal{O}(N^2)$ wall, *but immediately introduces a glaring flaw*: if window borders never move, tokens living in separate windows can never talk to each other! Even after $20$ layers, the top-left quadrant of an image would remain completely blind to the bottom-right quadrant. Two elegant mechanisms restore cross-region communication while preserving linear $\mathcal{O}(N)$ scaling:

- **Shifted Windows (as in Swin Transformer):** In Layer $\ell$, attention runs inside a standard non-overlapping grid of windows. In the very next layer $\ell + 1$, the window partition undergoes a **cyclic boundary shift** by half a window stride along both height and width. To see why this works, picture an $8 \times 8$ grid of patch tokens split into four $4 \times 4$ windows in Layer $\ell$: two adjacent patches sitting right on opposite sides of the vertical dividing line cannot attend to each other. In Layer $\ell + 1$, shifting the partition grid by $2$ patches moves the window borders so that both of those patches now sit together inside a single central window! Alternating regular and shifted windows forges cross-window bridges every other layer, allowing information to propagate across the entire image over depth without ever computing full $\mathcal{O}(N^2)$ global attention.
- **Neighborhood Attention (as in NAT):** Rather than chopping the image into fixed box windows that sit at arbitrary grid lines, each individual token attends directly to a fixed-size local neighborhood centered around itself (such as the $3 \times 3$ or $7 \times 7$ patch ring immediately surrounding that token). Because neighboring tokens have overlapping neighborhoods, information naturally flows across the whole grid as layers stack, preserving translation-friendly spatial locality and a constant receptive field per token while keeping computation linear and scalable for deep vision models.

> [!note] Overloaded Term: "Shifted Window" vs. "Sliding Window"
> It is easy to blur Swin's **shifted window** with a CNN's **sliding window** (or NAT's token-centered neighborhood), but they work very differently. A CNN *sliding window* steps across every spatial position *within the same layer*, producing overlapping receptive fields around every location. Swin's *shifted window* partitions the grid into **non-overlapping** boxes within a single layer (keeping matrix multiplications fast and hardware-friendly), and shifts the entire box partition *once between consecutive layers* so boundary tokens trade neighbors across depth.

Putting all four visual attention schemes side by side reveals the clean spectrum from full global expressiveness to hardware-efficient linear locality:

| Attention Pattern | Receptive Field (Single Layer) | Complexity w.r.t. $N$ | Cross-Region Communication | Primary Strength |
| :--- | :--- | :--- | :--- | :--- |
| **Global Self-Attention (ViT)** | Entire image | $\mathcal{O}(N^2)$ | Direct all-to-all in every layer | Maximum global flexibility at moderate resolution |
| **Local Window Attention** | Fixed non-overlapping window | $\mathcal{O}(N)$ | None across window boundaries | Fast linear scaling on high-resolution inputs |
| **Shifted Window Attention (Swin)** | Local window (shifted alternately) | $\mathcal{O}(N)$ | Cyclic cross-window links every other layer | Linear cost with progressive global receptive field |
| **Neighborhood Attention (NAT)** | Fixed token-centered neighborhood | $\mathcal{O}(N)$ | Overlapping neighborhoods across tokens/layers | Preserves strict spatial locality & constant receptive field |

## Training Vision Transformers

Taming the $\mathcal{O}(N^2)$ compute cost of self-attention solves the *architectural speed* problem, yet understanding ViT's forward pass is still only half the battle. In practice, training a Vision Transformer from scratch behaves completely differently from training a ResNet: feed a vanilla ViT a small dataset using standard CNN hyperparameters, and it will often lag behind a CNN by a wide margin. Let us unpack *why* ViTs are inherently data-hungry and examine the pretraining, augmentation, and regularization recipes that turn them into high-performing visual backbones.

### The Data-Hungry Reality and Scaling Laws

Because ViTs discard convolutional inductive biases—spatial locality and translation equivariance—they begin training as a structural blank slate with respect to 2D image geometry. Before a scratch-trained ViT can even recognize a simple curve, it must infer from raw statistical patterns that adjacent patches belong together, how local strokes compose into shapes, and why an object shifted left or right still belongs to the same class.

Learning those geometric fundamentals directly from experience demands massive pretraining corpora—most famously **ImageNet-21K** ($14\text{M}$ labeled images across roughly $21{,}000$ categories) or Google's proprietary **JFT-300M** ($300\text{M}$ images). The reward for paying that scale-up cost is a clean **scaling law**: unlike CNNs whose accuracy tends to plateau early under fixed local priors, ViT performance rises smoothly and predictably whenever model parameter count and training dataset volume grow together.

Broadly, large-scale pretraining follows two paradigms depending on how many labels you can afford:

- **Supervised Pretraining (Large Labels):** Training with explicit class annotations on massive datasets like ImageNet-21K or JFT-300M produces top-tier visual representations, but collecting millions of human labels and funding the GPU/TPU compute budget is expensive.
- **Self-Supervised Pretraining (Scarce Labels):** When manual annotations are scarce or costly (as in medical scans or satellite archives), self-supervised objectives generate their own training signal directly from raw unlabeled images—for example, hiding portions of an image and training the network to predict the missing patches via **masked autoencoding**.

### Pretraining Strategies for Efficiency

Very few teams possess JFT-300M and an industrial cluster of accelerators. Three high-leverage pretraining strategies dramatically lower the data, label, and compute barrier for training effective ViTs:

1. **Masked Autoencoding (MAE):** Recall how BERT in Week 6 learned language structure by masking out $15\%$ of words in a sentence and predicting the blanks. **MAE** adapts that idea to images with one crucial twist: instead of masking $15\%$, it randomly masks out up to **$75\%$** of an image's patches and trains the model to reconstruct the missing regions from only the visible $25\%$. Why such an aggressive masking ratio? Unlike words in a sentence, adjacent image patches are highly redundant—masking only $15\%$ would let the network cheat by cheaply copying colors and textures from immediate neighbors. Hiding $75\%$ of the image forces the encoder to learn genuine global object geometry and scene semantics without a single human label.
2. **Knowledge Distillation:** Rather than forcing a small ViT to discover visual structure alone, **knowledge distillation** trains a compact, fast *student* model (such as **TinyViT**) to mimic the rich output probability distributions—called *soft targets*—of a much stronger, high-capacity *teacher* model (such as **DeiT-III**). Those soft targets carry far more nuance than a one-hot class label (revealing, for instance, that a photograph of a wolf looks slightly like a husky and nothing like a sailboat), allowing the compact student to retain strong accuracy at a fraction of the compute and memory budget.
3. **Resolution Curriculum:** In machine learning, a *curriculum* starts training on an easier, cheaper version of the problem before stepping up to full difficulty. A **resolution curriculum** pretrains the ViT first at a lower spatial resolution (such as $192 \times 192$) and then fine-tunes at the target higher resolution (such as $224 \times 224$). With $16 \times 16$ patches, $192 \times 192$ yields only $12 \times 12 = 144$ patches compared to $196$ at $224 \times 224$—shrinking the quadratic $N^2$ attention matrix by nearly half ($20{,}736$ vs. $38{,}416$ entries), meaningfully cutting memory consumption and speeding up early convergence.

### Data Augmentation: Pushing ViTs Toward Shape Over Color

Data augmentation plays two distinct roles when training Vision Transformers. First, when training data is modest, applying **geometric transformations** (spatial changes such as random crops and rotations) and **photometric transformations** (pixel color and intensity adjustments) multiplies the effective variety of training views and curbs overfitting. Second, because vanilla ViTs lack built-in edge-detecting convolutional kernels, they are more vulnerable to **shortcut learning**—latching onto superficial color or local texture correlations (like predicting "cow" whenever it sees green grass) rather than actual object geometry. Strategic augmentation breaks those color shortcuts and forces the Transformer toward **global shape reasoning**:

- **Color Jittering (Blurring, Grayscaling, and Solarization):** Intentionally perturbs or removes local color cues—softening high-frequency textures via blurring, removing hue via grayscaling, or applying **solarization** (inverting pixel intensities above a brightness threshold so surface colors look surreal while object silhouettes stay intact)—preventing the model from relying on hue shortcuts alone.
- **Random Cropping:** Extracts sub-regions using carefully calibrated crop offsets that keep the primary subject intact while exposing the Transformer to diverse scales, positions, and framing viewpoints.
- **RandAugment and MixUp:** **RandAugment** applies randomized combinations of image transformations at a tunable strength, while **MixUp** takes two training images and linearly blends both their pixels and their one-hot labels (for instance, overlaying $70\%$ of a cat image with $30\%$ of a dog image and setting the target to $0.7\text{ cat} + 0.3\text{ dog}$), smoothing decision boundaries and discouraging overconfident memorization. Crucially, the right augmentation intensity scales inversely with dataset size: massive datasets need only light augmentation, whereas smaller data regimes depend heavily on aggressive regularization-style augmentations like MixUp to prevent overfitting.

### Regularization and Training Stability for Deep ViTs

Scaling ViTs up in depth—for instance, **ViT-H (Huge)** with $32$ or more stacked Transformer encoder blocks—introduces two optimization headaches: deeply over-parameterized blocks tend to **co-adapt** (relying lazily on one another instead of learning robust features independently), and signals accumulating across dozens of residual additions can cause unstable gradients or outright training divergence. Two targeted mechanisms keep deep ViTs well-behaved:

> [!abstract] Definition: Stochastic Depth and LayerScale
> - **Stochastic Depth:** A regularization technique that randomly drops (skips) entire Transformer encoder layers during each training step, forcing every layer to learn independent, meaningful representations rather than co-adapting lazily.
> - **LayerScale:** A stabilization mechanism that multiplies each residual sub-layer's output by learnable per-channel scaling weights, smoothing gradient flow and preventing training divergence in very deep ViTs (e.g., $\ge 32$ layers).

Think of **Stochastic Depth** as dropout elevated from individual neurons to whole Transformer blocks: because each block might be bypassed on any given forward pass, every surviving block must stand on its own feet. **LayerScale**, meanwhile, inserts a tiny learnable diagonal scaling vector right before each residual addition (e.g., $\mathbf{z}'_\ell = \mathbf{z}_{\ell-1} + \operatorname{diag}(\lambda_1, \dots, \lambda_D)\,\operatorname{MHSA}(\operatorname{LN}(\mathbf{z}_{\ell-1}))$) initialized to very small positive values near zero. Early in training, this keeps deep blocks behaving almost like clean identity mappings so gradients flow effortlessly from top to bottom; as training progresses, each channel's scaling weight $\lambda_j$ grows smoothly to bring deeper representations online without destabilizing optimization.

Stepping back, the full ViT training pipeline links every component from raw pixels to adapted weights into one coherent workflow:

$$
\text{Dataset} \longrightarrow \text{Augmentation} \longrightarrow \text{Patch Tokenization} \longrightarrow \text{Transformer Encoder (Stochastic Depth + LayerScale)} \longrightarrow \text{Pretraining / Fine-Tuning}.
$$

> [!summary] Key Takeaways from Section 7.2
> - **Q, K, V Visual Self-Attention:** Every patch acts as a query, key, and value, turning static pixels into context-aware tokens—but full global attention incurs $\mathcal{O}(N^2)$ quadratic cost that bottlenecks high-resolution tasks.
> - **Sub-Quadratic Attention:** Windowed attention (inspired by human foveal vision) lowers complexity to $\mathcal{O}(N)$, while **shifted windows** (Swin) and **neighborhood attention** (NAT) preserve cross-region and global context efficiently.
> - **Data Scale & Efficiency:** Lacking CNN priors, ViTs rely on large-scale pretraining (ImageNet-21K, JFT-300M) or efficiency techniques like **Masked Autoencoding** (up to $75\%$ masking), **Knowledge Distillation** (e.g., DeiT-III $\to$ TinyViT), and **Resolution Curricula** ($192^2 \to 224^2$).
> - **Augmentation & Regularization:** Color jittering, random cropping, RandAugment, and MixUp push ViTs toward shape over color, while **Stochastic Depth** and **LayerScale** stabilize very deep architectures.

Now that we see both the mechanics of visual self-attention and the heavy training machinery required to support a prior-free ViT, a natural engineering question follows: *when should we choose a CNN versus a ViT—and how did the next generation of Vision Transformer variants redesign the architecture itself to solve ViT's data and resolution limits?* Section 7.3 puts CNNs, vanilla ViT, DeiT, Swin, and hybrid models head-to-head.

---

# 7.3 Vision Transformer Variants and Performance Comparison

## CNNs vs. Vision Transformers

Whenever a new architecture arrives, the real engineering question is never *"which model sounds more modern?"*—it is *"which model should I actually choose given my dataset size, image resolution, compute budget, and target task?"* Comparing CNNs and Vision Transformers reveals a clean, fundamental trade-off driven by the interaction between **inductive bias** and **data scale**.

### Inductive Bias: Baked-In Spatial Priors vs. Learned Global Correlations

At the heart of the CNN-versus-ViT comparison lies a single structural question: *how much 2D geometry should we hard-code into the network before it ever sees a single training image?*

- **CNNs (Strong Spatial Inductive Bias):** Convolutional architectures hard-wire two major geometric priors directly into their layer operations:
  1. **Spatial (Geographical) Locality:** Small local filters inspect compact pixel neighborhoods, building edges, textures, and semantic parts hierarchically from bottom to top.
  2. **Translation Equivariance:** The exact same learned kernel weights slide across every $(x, y)$ position in the image, guaranteeing that a visual pattern—such as a cat's ear—triggers the exact same filter response whether it appears in the top-left corner or dead center. On small datasets, this weight sharing acts like a massive free multiplier on training data because the network never has to relearn what a cat's ear looks like at every coordinate on the canvas.
- **ViTs (Minimal Inductive Bias):** Vision Transformers strip away those hand-crafted spatial priors almost completely. By slicing the image into fixed-size patches and running global multi-head self-attention, every patch can attend directly to every other patch from Layer $1$ onward with zero locality constraint. That freedom comes with a steep startup cost—the model must infer spatial geometry purely from data—yet once sufficient data and compute are available, performance scales almost linearly without hitting the rigid architectural ceiling imposed by small local kernels.

### Performance Comparison Across Regimes

Because of this inductive-bias trade-off, **dataset scale is the decisive variable** separating the two families:

- **Small Data Regime:** CNNs clearly dominate. Their built-in spatial locality and translation equivariance compensate for scarce labeled examples, preventing severe overfitting in regimes where a scratch-trained ViT struggles to even learn neighborhood geometry.
- **Large Data Regime:** Once pretrained on massive datasets such as ImageNet-21K or JFT-300M, ViTs overtake CNNs and continue scaling smoothly as data volume and parameter counts increase.
- **Robustness:** ViTs demonstrate noticeably stronger generalization under noise, image corruptions/perturbations, and **distribution shifts** (real-world mismatches where test images differ statistically from training images due to lighting changes, weather, camera noise, or stylistic variation). Because self-attention dynamically aggregates global object shape across patches while down-weighting irrelevant whitespace and localized noise, ViTs are less brittle than convolutional filters that can be fooled by small local texture corruptions.

| Dimension | Convolutional Neural Networks (CNNs) | Vision Transformers (ViTs) |
| :--- | :--- | :--- |
| **Inductive Bias** | Strong (baked-in spatial locality & translation equivariance) | Minimal (learns all spatial correlations from data) |
| **Small-Data Regime** | **Winner** — strong priors compensate for scarce examples | Struggles from scratch without pretraining or distillation |
| **Large-Data Scaling** | Saturates earlier under rigid local receptive fields | **Winner** — scales almost linearly on ImageNet-21K / JFT-300M |
| **Data Efficiency** | High on small/mid-sized datasets | Requires massive pretraining (or strong augmentation/distillation) |
| **Long-Range Dependencies** | Requires stacking many layers; expensive and indirect | Direct global interaction from the very first layer |
| **Robustness (Noise & Shifts)** | More sensitive to local perturbations and corruptions | **More robust** against noise, corruptions, and distribution shifts |
| **Ideal Deployment Regime** | Edge devices, resource-constrained & small-data tasks | Large-scale recognition, transfer learning, foundation models |

### Hybrid Architectures: Combining Local Textures and Global Context

Looking at the comparison table above sparks an immediate idea: *if CNNs excel at extracting local textures efficiently on modest datasets while ViTs excel at global semantic reasoning at scale, why treat them as mutually exclusive?* That question launched the family of **hybrid vision architectures**.

Hybrid backbones place lightweight convolutional layers in the early stages of the network—often called a *convolutional stem*—to extract sharp local feature maps (edges, corners, and fine textures) with built-in spatial locality and translation equivariance, and then pass those compact feature maps into deeper Transformer encoder blocks for global contextual reasoning. Flagship hybrid architectures such as **CvT** (Convolutional Vision Transformer), **CoAtNet**, and **EfficientViT** achieve state-of-the-art accuracy across numerous benchmarks, effectively bridging the data-efficiency gap across regimes.

> [!note] Practical Complexity of Hybrid Models
> While hybrid CNN + ViT designs deliver strong benchmark accuracy, combining convolutional stems with heavy Transformer blocks increases architectural complexity and deployment weight. In practice, teams weigh these accuracy gains against engineering simplicity and inference overhead.

## Vision Transformer Variants

Hybrid CNN–ViT models are one route to fixing vanilla ViT's weaknesses, but researchers also asked whether pure Vision Transformers themselves could be redesigned to solve the two glaring practical barriers left by the original 2020 paper: **extreme data appetite** and **quadratic $\mathcal{O}(N^2)$ compute** on high-resolution images. Two landmark successors—**DeiT** and the **Swin Transformer**—directly solved those two bottlenecks.

### Original Vision Transformer (ViT)

The original ViT slices an image into $16 \times 16$ patches, flattens and projects them into tokens, and runs standard global self-attention across every pair of patches at a single constant spatial resolution from Layer $1$ to Layer $L$. Its architectural simplicity and global representation power are remarkable, yet it leaves two core practical constraints:

1. **Massive Pretraining Requirement:** Generalizing well from scratch requires enormous labeled corpora such as JFT-300M.
2. **Quadratic Complexity and Single-Scale Features:** Its $\mathcal{O}(N^2)$ global attention cost becomes prohibitive on high-resolution imagery. Equally important, vanilla ViT keeps the same coarse $14 \times 14$ patch grid at every layer instead of building multi-scale feature pyramids. That makes it awkward for **dense prediction** tasks—tasks such as object detection (YOLO/Faster R-CNN in Week 3) and semantic segmentation (U-Net in Week 3) that must predict bounding boxes or pixel-level masks across objects of wildly different sizes rather than outputting a single class label per image.

### DeiT: Data-Efficient Image Transformers

**DeiT** directly attacks ViT's first bottleneck: extreme data hunger. Rather than spending millions of dollars collecting $300\text{M}$ images so a Transformer can rediscover basic 2D spatial geometry from scratch, DeiT borrows those priors directly from a model that already has them built in: a **pretrained CNN teacher**.

> [!abstract] Definition: DeiT Knowledge Distillation Mechanism
> **DeiT (Data-Efficient Image Transformer)** augments the standard ViT input sequence with a dedicated learnable **distillation token** (alongside the `[CLS]` token) so the Transformer student learns to match the soft-label predictions of a pretrained **CNN teacher** via knowledge distillation—absorbing convolutional inductive biases without needing JFT-scale pretraining.

Look closely at how this works mechanically: DeiT adds one more learnable vector—the **distillation token** (`[DIST]`)—to the input sequence alongside `[CLS]` and the $N$ image patches, making the sequence length $N + 2$. Both `[CLS]` and `[DIST]` interact freely with all image patches (and with each other) inside the Transformer encoder via self-attention. At the output, however, they answer to two different bosses: the `[CLS]` token is trained against the ground-truth hard dataset labels, while the `[DIST]` token is trained to match the pretrained CNN teacher's predicted class probabilities (its soft labels).

> [!note] Overloaded Term: "Knowledge Distillation" (DistilBERT vs. DeiT)
> In Week 6, we met **knowledge distillation** through DistilBERT, where the goal was pure *model compression*—shrinking a large Transformer teacher into a smaller, faster Transformer student of the same architecture family. In **DeiT**, distillation serves a deeper structural purpose: **cross-architecture inductive bias transfer**. Because the teacher is a CNN, its soft predictions implicitly encode spatial locality and translation equivariance, allowing the Transformer student to absorb convolutional priors through gradients rather than hard-coded convolutions.

Think of it like pairing a brilliant, flexible student (ViT) with an experienced local-geometry tutor (a CNN). Guided by that CNN teacher—alongside strong data augmentation and regularization—DeiT achieves state-of-the-art accuracy trained entirely from scratch on **ImageNet-1K** alone ($1.28\text{M}$ images), making pure Vision Transformers genuinely practical in moderate-data regimes.

### Swin Transformer: Hierarchical Feature Maps and Shifted Windows

While DeiT solves the *data* bottleneck, the **Swin Transformer** (whose name is short for **S**hifted **win**dow Transformer) solves the *resolution and multi-scale* bottleneck. Instead of keeping one fixed, coarse patch grid from Layer $1$ to Layer $L$ like vanilla ViT, Swin constructs a **hierarchical feature pyramid**—just like ResNet or U-Net backbones from Weeks 2 and 3, where shallow high-resolution maps localize tiny edges and small objects while deep low-resolution maps capture coarse, whole-object semantics. That hierarchical design turns Swin into a drop-in general-purpose backbone for dense prediction tasks such as object detection and semantic segmentation.

Three core design innovations work together to define Swin:

1. **Hierarchical Feature Maps (4 Stages):** Swin processes an image across four progressive stages, starting from fine-grained small patches (preserving sharp spatial detail) and progressively coarsening the grid into rich, high-level semantic features.
2. **Patch Merging:** Between consecutive stages, Swin shrinks spatial dimensions without using hand-crafted max-pooling. Specifically, a **patch merging** layer groups every $2 \times 2$ square of neighboring patch tokens, concatenates their $C$-dimensional feature vectors into a single $4C$-dimensional vector, and applies a learnable linear projection down to $2C$ channels. The net effect **halves both spatial height and width** (reducing token count by $4\times$) while **doubling semantic richness** (channel depth)—acting as Swin's attention-era counterpart to stride-$2$ convolutional downsampling.
3. **Local Window Attention + Shifted Windows:** Within each stage, self-attention runs strictly inside non-overlapping local windows of fixed size $M \times M$, slashing complexity from $\mathcal{O}(N^2)$ to **linear $\mathcal{O}(N)$**. As we saw in Section 7.2, alternating encoder blocks shift the window grid by **half a window stride** ($\lfloor M/2 \rfloor$ patches), creating cross-window bridges at **zero extra asymptotic computational cost**. Stacked across stages and layers, every token indirectly achieves a **global receptive field** without ever paying the quadratic cost of all-to-all attention.

Let us prove algebraically why fixed-size local windows reduce self-attention from quadratic to linear complexity in $N$.

> [!example] Example: Comparing Attention Complexity — Global ViT vs. Swin Windowed Attention
> Consider a feature map containing $N = H_f \times W_f$ patch tokens. Compare the asymptotic number of pairwise token interactions computed in a single self-attention layer under:
>
> 1. **Standard ViT Global Self-Attention** across all $N$ tokens.
> 2. **Swin Local Windowed Self-Attention**, where the feature map is partitioned into non-overlapping square windows of fixed size $M \times M$ (so each window contains $M^2$ tokens, with $M$ held constant as image resolution grows).

**Solution:**

Here $H_f$ and $W_f$ denote the height and width of the current patch feature map, so $N = H_f \times W_f$ is the total number of tokens, while $M$ is the fixed side length of each square attention window in patches (e.g., $M = 7$).

1. Under **Global Self-Attention**, every one of the $N$ tokens computes an attention score with all $N$ tokens, producing an $N \times N$ attention matrix containing $N^2$ pairwise interactions. Thus, complexity scales quadratically with the total token count $N$:
   $$
   \text{Cost}_{\text{global}} = \mathcal{O}(N^2).
   $$
2. Under **Local Windowed Self-Attention**, each window contains $M \times M = M^2$ tokens, so running all-to-all self-attention *inside a single window* requires $(M^2)^2 = M^4$ pairwise token interactions. Because the $N$ total tokens tile cleanly into $N / M^2$ non-overlapping windows, summing the work across all windows gives
   $$
   \text{Cost}_{\text{window}} = \underbrace{\left(\frac{N}{M^2}\right)}_{\text{number of windows}} \cdot \underbrace{(M^2)^2}_{\text{interactions per window}} = M^2 N.
   $$
   Since the window side length $M$ is held fixed as image resolution grows, $M^2$ is simply a constant multiplier (for instance, $7^2 = 49$), leaving complexity strictly **linear** in $N$:
   $$
   \text{Cost}_{\text{window}} = \mathcal{O}(M^2 N) = \mathcal{O}(N).
   $$
   Alternating layers then shift these fixed $M \times M$ windows by $\lfloor M/2 \rfloor$ patches to link neighboring windows across depth without changing the asymptotic $\mathcal{O}(N)$ complexity. $\blacksquare$

### Choosing the Right Architecture: Practical Decision Guide

With pure CNNs, vanilla ViT, DeiT, Swin Transformer, and hybrid CNN–ViT backbones all available in modern deep learning toolkits, selecting the right architecture comes down to matching three constraints: dataset volume, image resolution, and task structure (whole-image classification versus dense pixel/box prediction):

| Architecture | Core Mechanism | Attention Complexity | Best Suited For |
| :--- | :--- | :--- | :--- |
| **CNN** | Sliding local kernels + pooling | Local (linear in pixels) | Edge deployment, small datasets, strong local priors |
| **Original ViT** | $16 \times 16$ patches + single-scale global MHSA | $\mathcal{O}(N^2)$ | Very large-scale datasets (e.g., ImageNet-21K/JFT-300M) & global image classification |
| **DeiT** | ViT + distillation token from CNN teacher | $\mathcal{O}(N^2)$ | Limited/medium datasets (ImageNet-1K scale) without JFT-scale pretraining |
| **Swin Transformer** | 4-stage feature pyramid + patch merging + shifted windows | $\mathcal{O}(N)$ | High-resolution images, object detection, semantic segmentation (dense prediction) |
| **Hybrid (CvT, CoAtNet, EfficientViT)** | Early CNN layers + deep Transformer blocks | Hybrid | Bridging local texture efficiency and global reasoning across diverse data regimes |

> [!summary] Key Takeaways from Section 7.3
> - **Match Architecture to Data Regime:** CNNs win on small data and edge deployments via strong inductive bias; ViTs win at massive scale and offer superior robustness to noise and distribution shifts.
> - **DeiT Democratizes ViTs:** Soft-label knowledge distillation from a pretrained CNN teacher transfers spatial priors into a Transformer student via a dedicated distillation token, achieving strong ImageNet-1K performance without massive pretraining.
> - **Swin Unlocks Dense Prediction:** Combining 4-stage hierarchical feature maps, patch merging, and shifted local windows lowers complexity from $\mathcal{O}(N^2)$ to $\mathcal{O}(N)$ while preserving global context across layers.
> - **Hybrids Close the Gap:** Combining early convolutional locality with Transformer globality (CvT, CoAtNet, EfficientViT) delivers state-of-the-art versatility across regimes, subject to higher model complexity.

Once DeiT solved ViT's data barrier and Swin solved its high-resolution scaling barrier, Vision Transformers quickly moved far beyond academic benchmarks like ImageNet. In Section 7.4, we examine how this single token-and-attention blueprint generalizes across high-stakes visual modalities—from hospital radiology scans and planetary satellite imagery to motion-rich video streams.

---

# 7.4 Applications of Vision Transformers

## From Language to Vision: An Architecture-Agnostic Backbone

One of the deepest takeaways of Week 7 is that the Transformer encoder is genuinely **architecture-agnostic across modalities**. Once an input signal is sliced into tokens and mapped into a sequence of $D$-dimensional vectors with positional embeddings, the Transformer's multi-head self-attention layers neither know nor care whether those vectors originally came from English words, everyday photographs, medical MRI slices, multi-spectral satellite images, or multi-frame video clips. Simply turning raw 2D pixels into $16 \times 16$ patch tokens lets the same backbone inherited from NLP capture long-range spatial dependencies from the very first layer—something local convolutional filters structurally cannot achieve in a single hop.

Across every real-world deployment, however, engineers face one recurring design trade-off: **computational cost versus the payoff of global contextual reasoning**. In domains where distant parts of a visual signal carry essential joint meaning, Vision Transformers deliver transformative gains.

## Medical Imaging: Precision Diagnostics

Medical scans—including **MRI scans** and **X-rays**—are treated directly as digital images and represent one of the highest-impact arenas for Vision Transformers. While CNNs are strong at spotting sharp local textures, subtle clinical pathologies frequently depend on long-range anatomical relationships spanning distant regions of a scan (for instance, comparing symmetry across the left and right lungs, or tracking how an abnormal mass relates to surrounding organs)—dependencies that small sliding convolutional kernels struggle to link directly.

Vision Transformers improve diagnostic precision in three concrete ways:

- **Patch-Level Mapping for Tumor Segmentation & Anomaly Detection:** Each image patch becomes a diagnostic token feeding into dense pixel-level **segmentation** (outlining the exact region belonging to a tumor or lesion) and anomaly detection.
- **Global Anatomical Context:** Self-attention connects anatomically related structures across the entire scan in parallel rather than locking early layers inside small local windows.
- **Organ Boundary Delineation:** By pairing fine patch representations with whole-scan anatomical layout, ViTs consistently outperform localized CNNs on organ boundary delineation—precisely tracing where one organ ends and neighboring tissue begins.

### Real-World Clinical Deployment and Governance

Moving a medical ViT from a research notebook into a working hospital requires navigating three critical production and governance realities:

1. **Domain-Specific Models Over Generic Pretraining:** A general-purpose ViT pretrained on everyday natural photographs (cats, dogs, buses) cannot simply be dropped onto clinical MRI or X-ray diagnostics—the visual domain shift in texture, contrast, and diagnostic semantics is far too large. While open-source medical models hosted on platforms like Hugging Face are valuable for learning and rapid prototyping, large hospitals and healthcare enterprises typically train proprietary flagship models from scratch on curated internal clinical datasets (starting with smaller verified cohorts and scaling up over time), then reuse those internal models across downstream clinical workflows.
2. **Where the Model Sits in Production:** Contrary to a common misconception, ViTs are **not** embedded directly inside the physical MRI or X-ray scanner hardware. Instead, the scanner acquires raw imagery and writes it into hospital storage or a secure cloud repository; the AI model runs inside the **downstream clinical software pipeline**, sitting cleanly between image storage and diagnostic report generation.
3. **Human-in-the-Loop Validation and Medical Ethics:** Although ViTs automate preliminary screening and substantially accelerate radiology teams, high-stakes regulated domains such as healthcare and financial services strictly prohibit fully autonomous, unverified diagnosis. Medical ethics and clinical governance mandate **human-in-the-loop validation**: a licensed physician or radiologist must cross-validate every AI-generated finding before any report is released to a patient.

## Remote Sensing: Earth Observation at Scale

Satellite imagery presents a very different—yet equally global—set of modeling demands: enormous geographic extent, **multiple spectral bands**, and heterogeneous terrain where consistent interpretation across hundreds of square kilometers is essential. Notice how effortlessly ViT adapts to *multi-spectral* inputs: whereas an ordinary camera captures $C = 3$ visible channels (Red, Green, Blue), Earth-observation satellites capture additional bands of the electromagnetic spectrum (such as near-infrared or thermal channels, giving $C > 3$). Because patch embedding simply flattens all $C$ channels of a patch and projects them via $\mathbf{E} \in \mathbb{R}^{(P^2 \cdot C) \times D}$, incorporating extra spectral bands requires changing only the input channel width $C$.

Vision Transformers stand out in Earth observation across three key tasks:

- **Land Cover Classification:** Accurately distinguishing forest, urban, water, and agricultural zones across massive geographic spans.
- **Disaster Assessment:** Rapidly mapping flood damage or wildfire extent immediately after an event to guide emergency response teams.
- **High Spatial Consistency:** Global self-attention enforces uniform, coherent predictions across vast and varied terrain where purely local classifiers can misclassify isolated patches once broader geographic context disappears (often paired with linear-complexity backbones like Swin to keep ultra-high-resolution tiles tractable).

## Video Understanding: Extending ViTs to Space and Time (ViViT)

Standard Vision Transformers process a single static 2D frame, missing the defining dimension of video: **motion and change over time**. A single snapshot of someone holding a basketball cannot tell you whether they are about to shoot, pass, or dribble—you need to observe how pixels evolve across consecutive frames. **ViViT (Video Vision Transformer)** extends the ViT blueprint into the temporal dimension by converting a full 3D video clip (height $H$, width $W$, and $T$ frames over time) into a sequence of **spatiotemporal tokens**:

- **3D Tubelets:** Generalize 2D spatial patches into 3D spatiotemporal blocks. Instead of slicing one frame into flat $P \times P$ squares, ViViT extracts small $t \times h \times w$ volumetric blocks spanning $t$ consecutive frames—picture a tiny animated flipbook tile—and linearly projects each 3D tubelet into a single $D$-dimensional embedding vector that jointly encodes spatial appearance and short-term motion.
- **Temporal Attention Blocks:** Model how visual elements and actions unfold across frames, unlocking **activity recognition** far beyond what static frame classifiers can see. Crucially, running full all-to-all attention simultaneously across every spatial patch in every frame would scale quadratically in the product of space and time tokens—quickly exhausting memory on long clips. Separating (**factorizing**) attention across spatial tokens within frames and temporal tokens across frames lets ViViT capture rich space-time dynamics while keeping compute manageable.

Comparing all three domains highlights how one token-and-attention principle adapts cleanly to wildly different visual modalities:

| Application Domain | Representative Tasks | Why Global Self-Attention Wins Over Local CNNs | Key Adaptations & Practical Considerations |
| :--- | :--- | :--- | :--- |
| **Medical Imaging** | Tumor segmentation, anomaly detection, organ boundary delineation (MRI, X-ray) | Subtle pathologies span distant anatomical regions across full scans | Domain-specific training; cloud/software pipeline deployment; mandatory physician validation |
| **Remote Sensing** | Land cover classification (forest, urban, water, agriculture), flood/wildfire disaster assessment | Maintains consistent reasoning across enormous geographic extent & heterogeneous terrain | Multi-spectral inputs; high-resolution efficiency (e.g., Swin) |
| **Video Understanding** | Activity and action recognition across frames | Links how objects and actions evolve temporally across entire video sequences | **ViViT**: 3D tubelet embeddings + temporal attention blocks |

> [!summary] Key Takeaways from Section 7.4
> - **Global Context Across Modalities:** Turning visual signals into patch or tubelet tokens allows the NLP Transformer encoder to capture long-range structure across medicine, geospatial imagery, and video.
> - **Domain-Specific Precision:** ViTs excel in organ boundary delineation (medical imaging), wide-area land cover and disaster mapping (remote sensing), and spatiotemporal activity recognition (**ViViT** with 3D tubelets and temporal attention).
> - **Production Reality:** Real-world deployment requires balancing compute cost against global context, building domain-appropriate models, integrating into downstream software systems, and maintaining human-in-the-loop oversight in regulated industries.

Seeing Vision Transformers generalize across radiology scans, satellite grids, and video streams proves the power of treating visual data as token sequences. To turn all of these diagrams and formulas into solid engineering intuition, let us now open PyTorch in Section 7.5: first building a Vision Transformer from scratch so every single tensor shape is crystal clear, and then fine-tuning an ImageNet-pretrained `vit_b_16` on real CIFAR-10 images.

---

# 7.5 Experiential Learning: Building and Fine-Tuning Vision Transformers in PyTorch

## Problem Framing and Setup

To connect every architectural formula from Sections 7.1–7.4 directly to working code, the Module 7 Experiential Learning lab (`Module_7_EL_.ipynb`) builds and runs Vision Transformers in PyTorch from two complementary angles:

1. **From First Principles (`SimpleViT`):** Constructing a minimal Vision Transformer from scratch—custom patch embedding, learnable `[CLS]` token, learnable positional embeddings, Transformer encoder stack, and MLP classification head—and verifying every tensor shape on a dummy image batch.
2. **Transfer Learning (`vit_b_16`):** Loading an ImageNet-pretrained Vision Transformer via `torchvision`, freezing its feature-extraction backbone, replacing its classification head for a target task, fine-tuning on real CIFAR-10 pixel data read from CSV, and visualizing predictions.

> [!note] From-Scratch vs. Pretrained in Industry
> In production industry settings, teams overwhelmingly favor **pretrained ViT backbones** (from `torchvision` or Hugging Face) for cost, data, and compute efficiency. Still, implementing a minimal ViT from scratch is essential for truly understanding tensor flows, positional embedding constraints, and architectural debugging.

### Environment Setup

We begin by importing PyTorch and `torchvision`, fixing the random seed (`42`) for reproducible parameter initialization and shuffling, and automatically selecting a CUDA GPU when available (falling back gracefully to CPU otherwise).

```python
import math
import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import DataLoader, TensorDataset
import torchvision.models as models

torch.manual_seed(42)
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
print("PyTorch:", torch.__version__, "| device:", device)
```

**Observed Output:**

```text
PyTorch: 2.11.0+cpu | device: cpu
```

## Part 1: Building a Vision Transformer from Scratch

### Convolutional Patch Embedding (`PatchEmbedding`)

At first glance, implementing Section 7.1's patch embedding definition—chopping a $(B, C, H, W)$ tensor into disjoint $P \times P$ tiles, flattening each tile into a vector of length $P^2 C$, and multiplying by $\mathbf{E} \in \mathbb{R}^{(P^2 C) \times D}$—sounds like it calls for awkward slicing loops. In PyTorch, however, there is a remarkably elegant mathematical equivalence: a single `nn.Conv2d` layer with `kernel_size=patch_size` and `stride=patch_size` executes **non-overlapping patch extraction, flattening, and linear projection into `embed_dim` channels in one fused, hardware-accelerated operation**.

Why are they mathematically identical? Consider what `nn.Conv2d(in_channels=C, out_channels=D, kernel_size=P, stride=P)` actually stores and computes:
- It learns $D$ separate convolutional filters, each of shape $(C, P, P)$—holding $P^2 \cdot C$ scalar weights, which corresponds one-to-one with one column of our projection matrix $\mathbf{E} \in \mathbb{R}^{(P^2 C) \times D}$ (plus an optional bias per output dimension).
- Because `stride` equals `kernel_size` ($P$), the filters never overlap: they jump cleanly from one $P \times P$ tile directly to the next, computing the exact dot product $\mathbf{x}_p^i \mathbf{E} + \mathbf{b}$ for every patch $i = 1, \dots, N$ simultaneously!

That convolution transforms the batch tensor from `(B, C, H, W)` to `(B, D, H/P, W/P)`, where axes `2` and `3` still hold the 2D patch grid. Two one-line PyTorch tensor operations then reformat it into a Transformer sequence:
- **`.flatten(2)`** collapses all axes from index `2` onward (`H/P` and `W/P`) into a single sequence axis of length $N = (H/P)(W/P)$, producing shape `(B, D, N)`.
- **`.transpose(1, 2)`** swaps axis `1` (`D`) and axis `2` (`N`), producing `(B, N, D)`—the exact `(batch_size, seq_len, embed_dim)` layout expected by PyTorch's `batch_first=True` Transformer blocks.

```python
# Custom Patch Embedding Module

class PatchEmbedding(nn.Module):
    def __init__(self, in_channels=3, patch_size=16, embed_dim=768):
        super().__init__()
        self.patch_size = patch_size
        # 2D Conv with kernel_size == stride creates non-overlapping patch projections
        self.proj = nn.Conv2d(in_channels, embed_dim, kernel_size=patch_size, stride=patch_size)

    def forward(self, x):
        # x: (batch, C, H, W) -> (batch, embed_dim, grid_h, grid_w)
        x = self.proj(x)
        # flatten grid space into sequence dimension and transpose: (batch, num_patches, embed_dim)
        x = x.flatten(2).transpose(1, 2)
        return x
```

### Minimal ViT Architecture (`SimpleViT`) and Shape Verification

With `PatchEmbedding` ready, we assemble the complete `SimpleViT` pipeline around it. Pay close attention to four PyTorch idioms that implement the theory of Section 7.1 cleanly:

- **Divisibility Guard:** `assert img_size % patch_size == 0` enforces at construction time that the image splits evenly into $N = (\text{img\_size} // \text{patch\_size})^2$ non-overlapping patches ($14^2 = 196$ patches for $224 \times 224$ with $P = 16$).
- **Learnable Parameters (`nn.Parameter`) and Batch Broadcasting (`.expand`):** Wrapping raw tensors in `nn.Parameter(...)` registers `cls_token` and `pos_embed` inside `model.parameters()` so the optimizer updates them via backpropagation. Because `cls_token` is stored once with shape `(1, 1, embed_dim)`, calling `self.cls_token.expand(B, -1, -1)` creates a zero-copy broadcast view of shape `(B, 1, embed_dim)` across all $B$ images in the batch (where `-1` tells PyTorch to leave those axis lengths unchanged). Concatenating along the token-sequence axis (`dim=1`) yields `(B, N + 1, embed_dim)`, after which `+ self.pos_embed` broadcasts `(1, N + 1, embed_dim)` element-wise across the entire batch.
- **Transformer Encoder Stack (`nn.TransformerEncoderLayer`):** Configures one encoder block with `d_model=256`, `nhead=8`, `dim_feedforward=512` (`embed_dim * 2`), and crucially **`batch_first=True`** (avoiding PyTorch's legacy `(seq_len, batch, dim)` axis order), then replicates it `depth=4` times using `nn.TransformerEncoder`.
- **`[CLS]` Extraction and Classification Head:** After the encoder stack outputs `(B, 197, 256)`, slicing `x[:, 0]` grabs index `0` along the sequence axis (the updated `[CLS]` vector for every image in the batch), producing `(B, 256)`, which passes through `nn.LayerNorm(embed_dim)` and `nn.Linear(embed_dim, num_classes)` to output raw class logits.

```python
# Simple Vision Transformer (From Scratch)

class SimpleViT(nn.Module):
    def __init__(self, img_size=224, patch_size=16, in_channels=3, num_classes=10, embed_dim=256, depth=4, heads=8):
        super().__init__()
        assert img_size % patch_size == 0, "Image size must be divisible by patch size"

        num_patches = (img_size // patch_size) ** 2
        self.patch_embed = PatchEmbedding(in_channels, patch_size, embed_dim)

        # Learnable [CLS] token and positional embeddings
        self.cls_token = nn.Parameter(torch.zeros(1, 1, embed_dim))
        self.pos_embed = nn.Parameter(torch.zeros(1, num_patches + 1, embed_dim))

        # Encoder transformer block stack
        encoder_layer = nn.TransformerEncoderLayer(
            d_model=embed_dim, nhead=heads, dim_feedforward=embed_dim * 2, batch_first=True
        )
        self.transformer = nn.TransformerEncoder(encoder_layer, num_layers=depth)

        # Classification head attached to [CLS] output
        self.mlp_head = nn.Sequential(
            nn.LayerNorm(embed_dim),
            nn.Linear(embed_dim, num_classes)
        )

    def forward(self, x):
        B = x.shape[0]
        x = self.patch_embed(x)  # (B, num_patches, embed_dim)

        # Expand [CLS] token across batch and prepend to sequence
        cls_tokens = self.cls_token.expand(B, -1, -1)
        x = torch.cat((cls_tokens, x), dim=1)  # (B, num_patches + 1, embed_dim)
        x = x + self.pos_embed

        # Pass through Transformer
        x = self.transformer(x)

        # Extract representation at [CLS] position (index 0)
        cls_rep = x[:, 0]
        return self.mlp_head(cls_rep)


# Shape verification check
model_scratch = SimpleViT(img_size=224, patch_size=16, num_classes=10).to(device)
dummy_img = torch.randn(2, 3, 224, 224, device=device)
output = model_scratch(dummy_img)

print("Input Shape :", tuple(dummy_img.shape))
print("Output Shape:", tuple(output.shape), "(batch_size, num_classes)")
```

**Observed Output:**

```text
Input Shape : (2, 3, 224, 224)
Output Shape: (2, 10) (batch_size, num_classes)
```

Tracing the exact tensor shape at every stage verifies that our PyTorch plumbing matches the mathematical pipeline of Section 7.1 one-to-one:

| Pipeline Stage | Operation | Tensor Shape (for $B = 2$) |
| :--- | :--- | :--- |
| Input Batch | Raw RGB image batch | $(2, 3, 224, 224)$ |
| Conv2d Projection | `nn.Conv2d(3, 256, kernel_size=16, stride=16)` | $(2, 256, 14, 14)$ |
| Flatten & Transpose | `.flatten(2).transpose(1, 2)` | $(2, 196, 256)$ |
| Prepend `[CLS]` + PosEmbed | `torch.cat((cls_tokens, x), dim=1) + pos_embed` | $(2, 197, 256)$ |
| Transformer Encoder | $4$-layer, $8$-head Transformer encoder | $(2, 197, 256)$ |
| Extract `[CLS]` Token | `x[:, 0]` | $(2, 256)$ |
| MLP Classification Head | `LayerNorm(256)` $\to$ `Linear(256, 10)` | $(2, 10)$ |

## Part 2: Transfer Learning with Pretrained `vit_b_16`

Building `SimpleViT` from scratch makes every tensor dimension transparent, yet as we established in Section 7.2, training millions of ViT parameters from random initialization on a small dataset leads straight to overfitting. In everyday engineering, we therefore lean on **transfer learning**: start from a Vision Transformer already pretrained on millions of images and adapt only its final decision layer to our target task.

### Freezing the Backbone and Adapting the Classification Head

Here we load `torchvision`'s ImageNet-pretrained **ViT-Base/16** (`vit_b_16`—the **B**ase capacity model using **$16 \times 16$** patches and $D = 768$) using `ViT_B_16_Weights.DEFAULT`, which fetches the recommended pretrained weights alongside `weights.transforms()` (the exact resize and normalization recipe used during pretraining).

We then perform **backbone freezing** (often called **linear probing**): looping through every parameter in `vit.parameters()` and setting `param.requires_grad = False` instructs PyTorch's autograd engine not to compute gradients or update any weights inside the patch embedder or Transformer encoder stack. Next, we inspect the final classifier's input width (`in_features = vit.heads.head.in_features`, which is $768$ for ViT-Base) and swap `vit.heads.head` with a freshly initialized `nn.Linear(in_features, num_classes)`. Because new `nn.Linear` layers default to `requires_grad = True`, **only this lightweight linear head trains**, while the rich pretrained visual backbone stays locked intact.

```python
# Fine-Tuning a Pretrained ViT

def get_pretrained_vit(num_classes):
    # Load pretrained Vision Transformer backbone
    weights = models.ViT_B_16_Weights.DEFAULT
    vit = models.vit_b_16(weights=weights)

    # Freeze backbone parameters
    for param in vit.parameters():
        param.requires_grad = False

    # Replace classification head with custom Linear layer for target task
    in_features = vit.heads.head.in_features
    vit.heads.head = nn.Linear(in_features, num_classes)

    return vit, weights.transforms()

num_classes = 5
model_pretrained, vit_transforms = get_pretrained_vit(num_classes)
model_pretrained = model_pretrained.to(device)

print("Pretrained ViT loaded and linear head adapted for", num_classes, "classes.")
```

**Observed Output:**

```text
Pretrained ViT loaded and linear head adapted for 5 classes.
```

### Loading Flattened CIFAR-10 Pixel Data and Fine-Tuning

Next, we put this transfer-learning pattern to work on real images stored inside a tabular pixel CSV (`train.csv` hosted on S3, containing CIFAR-10 images across $10$ object classes). Each CSV row holds a `label` plus $3{,}072$ raw pixel columns (`pixel_0` through `pixel_3071`), corresponding to $3 \times 32 \times 32 = 3{,}072$ intensity values in $[0, 255]$ per CIFAR-10 image.

> [!warning] Mandatory Input Resolution Matching for Pretrained ViTs
> Pretrained `vit_b_16` has fixed learnable position embeddings for a $14 \times 14$ patch grid derived from $224 \times 224$ inputs ($196$ patches plus $1$ `[CLS]` token $= 197$ slots). Because CIFAR-10 images are only $32 \times 32$, feeding them directly into `vit_b_16` produces only $2 \times 2 = 4$ patches, causing an immediate shape mismatch when adding $\mathbf{E}_{\text{pos}}$. We **must** resize every tensor to $(224, 224)$ and apply standard ImageNet channel normalization (`mean=[0.485, 0.456, 0.406]`, `std=[0.229, 0.224, 0.225]`) so the input distribution matches what the frozen backbone expects.

Before reading the full training script, notice three clean PyTorch engineering patterns at work inside it:
- **Custom `Dataset` (`PixelCSVDataset`):** Subclassing `torch.utils.data.Dataset` requires just two methods—`__len__` (telling `DataLoader` how many samples exist) and `__getitem__(idx)` (reconstructing a single sample on demand). Inside `__getitem__`, `.view(3, 32, 32) / 255.0` reshapes the flat $3{,}072$-number row into a 3D `(C, H, W)` image tensor and rescales pixel intensities from $[0, 255]$ into $[0.0, 1.0]$ before resizing and normalizing.
- **Targeted Optimizer (`AdamW`):** Passing strictly `model.heads.head.parameters()` to `optim.AdamW` at learning rate $\eta = 10^{-3}$ updates only the unfrozen classification head (using AdamW's decoupled weight decay, the standard optimizer for Transformers).
- **Loss and CPU Subsampling:** We minimize `nn.CrossEntropyLoss()` (which internally applies Softmax and negative log-likelihood directly to raw logits). To keep CPU execution snappy during the walkthrough, the script subsamples the first `max_samples=20` rows, groups them into `batch_size=4` ($5$ mini-batches per epoch), and runs $2$ training epochs.

```python
import pandas as pd
import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import Dataset, DataLoader
import torchvision.models as models
import torchvision.transforms as transforms
import s3fs

device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
print("Using device:", device)


# 1. PIXEL MATRIX CSV DATASET
class PixelCSVDataset(Dataset):
    """
    Handles CSVs containing raw pixel columns (e.g. pixel_0 ... pixel_3071)
    Reconstructs 1D flattened rows into 3D (C, H, W) Image Tensors for ViT.
    """
    def __init__(self, csv_s3_path, transform=None, max_samples=20):
        self.transform = transform
        self.fs = s3fs.S3FileSystem(anon=False)

        print(f"Reading Pixel CSV from S3: {csv_s3_path}...")
        with self.fs.open(csv_s3_path, "rb") as f:
            self.df = pd.read_csv(f, nrows=max_samples)

        print(f"Subsampled to first {len(self.df)} samples.")

        # Extract label column
        self.labels = self.df["label"].values

        # Extract pixel columns (filters out 'label' or non-pixel headers)
        pixel_cols = [col for col in self.df.columns if col.startswith("pixel_")]
        self.pixel_data = self.df[pixel_cols].values

        print(f"Detected {len(pixel_cols)} pixel columns.")

    def __len__(self):
        return len(self.df)

    def __getitem__(self, idx):
        # 1. Extract 1D array of 3072 pixel values
        pixels = self.pixel_data[idx]

        # 2. Reshape 3072 array -> 3 channels, 32x32 image (CIFAR-10 standard structure)
        # Tensor float range [0.0, 1.0]
        img_tensor = torch.tensor(pixels, dtype=torch.float32).view(3, 32, 32) / 255.0

        # 3. Apply ViT Resizing (32x32 -> 224x224) and Normalization
        if self.transform:
            img_tensor = self.transform(img_tensor)

        label = int(self.labels[idx])
        return img_tensor, label


# 2. PRETRAINED VIT MODEL SETUP
def get_adapted_vit(num_classes):
    weights = models.ViT_B_16_Weights.DEFAULT
    vit_model = models.vit_b_16(weights=weights)

    # Freeze backbone
    for param in vit_model.parameters():
        param.requires_grad = False

    in_features = vit_model.heads.head.in_features
    vit_model.heads.head = nn.Linear(in_features, num_classes)
    return vit_model


# 3. MAIN RUN
if __name__ == "__main__":
    S3_CSV_PATH = "s3://amazon-sagemaker-540659180896-eu-north-1-b8vaiydi1i5zwz/shared/train.csv"

    # Transforms operating directly on standard Torch Image Tensors
    data_transforms = transforms.Compose([
        transforms.Resize((224, 224)),
        transforms.Normalize(
            mean=[0.485, 0.456, 0.406],
            std=[0.229, 0.224, 0.225]
        )
    ])

    dataset = PixelCSVDataset(
        csv_s3_path=S3_CSV_PATH,
        transform=data_transforms,
        max_samples=20
    )

    dataloader = DataLoader(dataset, batch_size=4, shuffle=True, num_workers=0)

    # CIFAR-10 has 10 classes
    model = get_adapted_vit(num_classes=10).to(device)

    criterion = nn.CrossEntropyLoss()
    optimizer = optim.AdamW(model.heads.head.parameters(), lr=1e-3)

    print("\nRunning Training Loop on Pixel Data:")
    model.train()
    for epoch in range(2):
        for batch_idx, (images, labels) in enumerate(dataloader):
            images, labels = images.to(device), labels.to(device)

            optimizer.zero_grad()
            outputs = model(images)
            loss = criterion(outputs, labels)
            loss.backward()
            optimizer.step()

            print(f"Epoch [{epoch+1}/2] | Batch [{batch_idx+1}/{len(dataloader)}] | Loss: {loss.item():.4f}")

    print("\nTraining completed successfully on pixel data CSV!")
```

### Observed Training Metrics and Loss Dynamics

Executing the training loop on CPU over the $20$ subsampled CIFAR-10 rows ($3{,}072$ pixel columns detected, $5$ mini-batches of size $4$ per epoch) produced the following exact batch-level cross-entropy losses:

| Epoch | Batch $1/5$ | Batch $2/5$ | Batch $3/5$ | Batch $4/5$ | Batch $5/5$ | Epoch Mean Loss |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Epoch $1/2$** | $1.9917$ | $2.4520$ | $1.9911$ | $2.8309$ | $2.0250$ | $2.2581$ |
| **Epoch $2/2$** | $1.7692$ | $1.5984$ | $1.4494$ | $1.1455$ | $1.2655$ | $1.4456$ |

Look closely at the loss trajectory across both epochs:

- **Epoch 1:** The loss oscillates unevenly between $1.9911$ and $2.8309$, hovering near the uniform $10$-class random-guess cross-entropy baseline of $\ln 10 \approx 2.3026$. Because the freshly initialized linear head is taking its very first gradient updates over tiny shuffled $4$-sample batches, a single epoch is clearly insufficient and noisy.
- **Epoch 2:** The epoch mean loss drops markedly from $2.2581$ down to $1.4456$, falling monotonically across batches $1$ through $4$ ($1.7692 \to 1.5984 \to 1.4494 \to 1.1455$) before a small uptick to $1.2655$ on batch $5$. That rapid drop confirms how well the frozen ImageNet-pretrained `vit_b_16` representations transfer even on a tiny sample, while reminding practitioners to monitor loss curves actively—tuning epoch counts, dataset size, and stopping criteria rather than running fixed epochs blindly.

### Inference and Prediction Visualization

Finally, we inspect qualitative predictions on individual images. Notice the standard PyTorch inference safeguards in `test_and_visualize_predictions`:
- Calling **`model.eval()`** puts layers such as Dropout into deterministic evaluation mode, while wrapping the loop in **`with torch.no_grad():`** disables gradient tracking to save memory and speed up forward passes.
- Because `dataset[i]` returns a single 3D image tensor of shape `(3, 224, 224)` whereas ViT expects a 4D batch `(B, 3, 224, 224)`, calling **`.unsqueeze(0)`** prepends a batch axis of size $1$.
- Applying **`F.softmax(outputs, dim=1)`** converts raw logits into class probabilities summing to $1$, and **`torch.topk(probabilities, 1)`** extracts the winning class index and its confidence percentage.
- Before plotting with `matplotlib`, we **invert the ImageNet normalization** (`unnormalized_img = image_tensor * std + mean`), clamp tiny floating-point or resize overshoots back into $[0, 1]$ (`torch.clamp(unnormalized_img, 0, 1)`), and reorder axes from PyTorch's channel-first `(C, H, W)` to `matplotlib`'s channel-last `(H, W, C)` via **`.permute(1, 2, 0)`**, tinting each panel title green (correct) or red (incorrect).

```python
import matplotlib.pyplot as plt
import torch
import torch.nn.functional as F

# Class labels for CIFAR-10 dataset
CIFAR10_CLASSES = [
    'airplane', 'automobile', 'bird', 'cat', 'deer',
    'dog', 'frog', 'horse', 'ship', 'truck'
]

def test_and_visualize_predictions(model, dataset, num_samples=5):
    """
    Selects sample images, runs model inference, prints top predictions,
    and displays the reconstructed image.
    """
    model.eval()

    # Normalization constants used during training
    mean = torch.tensor([0.485, 0.456, 0.406]).view(3, 1, 1)
    std = torch.tensor([0.229, 0.224, 0.225]).view(3, 1, 1)

    fig, axes = plt.subplots(1, num_samples, figsize=(15, 3))
    if num_samples == 1:
        axes = [axes]

    with torch.no_grad():
        for i in range(num_samples):
            # Fetch individual sample from dataset
            image_tensor, true_label = dataset[i]

            # Add batch dimension and move to device
            input_tensor = image_tensor.unsqueeze(0).to(device)

            # Forward pass
            outputs = model(input_tensor)
            probabilities = F.softmax(outputs, dim=1)

            # Get top prediction and probability
            top_prob, top_catid = torch.topk(probabilities, 1)
            pred_label = top_catid.item()
            confidence = top_prob.item() * 100

            # Revert ViT normalization for proper image plotting
            unnormalized_img = image_tensor * std + mean
            unnormalized_img = torch.clamp(unnormalized_img, 0, 1)

            # Convert Tensor (C, H, W) -> NumPy (H, W, C)
            np_img = unnormalized_img.permute(1, 2, 0).cpu().numpy()

            # Display Image with Predictions
            axes[i].imshow(np_img)
            axes[i].axis('off')

            title_color = 'green' if pred_label == true_label else 'red'
            axes[i].set_title(
                f"Pred: {CIFAR10_CLASSES[pred_label]} ({confidence:.1f}%)\nTrue: {CIFAR10_CLASSES[true_label]}",
                color=title_color,
                fontsize=10
            )

    plt.tight_layout()
    plt.show()

# Run the test visualization on first 5 samples
test_and_visualize_predictions(model, dataset, num_samples=5)
```

## Key Engineering Takeaways and Exercises

Three practical engineering lessons tie the entire PyTorch lab back to the theory of Week 7:

1. **Convolutional Patch Projections:** Using `nn.Conv2d` with `kernel_size = stride = patch_size` achieves exact non-overlapping linear patch projection in a single hardware-vectorized layer without explicit image-slicing loops.
2. **`[CLS]` Token Pooling:** Prepending a dedicated learnable token enables global spatial aggregation purely through self-attention, eliminating the need for CNN-style spatial average pooling.
3. **Feature Extractor Freezing (Linear Probing):** Freezing the `vit_b_16` backbone and optimizing only the replaced `vit.heads.head` restricts gradient updates to the final linear classifier, delivering fast convergence and drastically lower overfitting risk on small custom datasets.

### Exercises

#### Problem 1: Tensor Shapes and Parameter Counts in `SimpleViT`

> [!abstract] Problem Statement
> Consider the `SimpleViT` architecture from `Module_7_EL_.ipynb` instantiated with `img_size=224`, `patch_size=16`, `in_channels=3`, `num_classes=10`, `embed_dim=256`, `depth=4`, and `heads=8`, operating on an input batch $\mathbf{X} \in \mathbb{R}^{B \times 3 \times 224 \times 224}$.
>
> 1. Derive the exact tensor shapes produced by `self.patch_embed(x)`, after prepending `self.cls_token`, and at the final output of `self.mlp_head(cls_rep)`.
> 2. Compute the exact number of learnable scalar parameters in `self.patch_embed.proj` (including its default PyTorch bias), `self.cls_token`, and `self.pos_embed`.

**Solution:**

1. With $H = W = 224$ and $P = 16$, the patch grid has dimensions $224 / 16 = 14$ along each axis, giving $N = 14^2 = 196$ patches.
   - `self.patch_embed.proj` maps $(B, 3, 224, 224) \to (B, 256, 14, 14)$; applying `.flatten(2).transpose(1, 2)` yields shape $(B, 196, 256)$.
   - Expanding `self.cls_token` to $(B, 1, 256)$ and concatenating along dimension $1$ produces shape $(B, 197, 256)$.
   - `self.transformer` preserves shape $(B, 197, 256)$. Extracting `x[:, 0]` yields $(B, 256)$, and `self.mlp_head` projects $(B, 256) \to (B, 10)$.
2. The parameter counts are:
   - `self.patch_embed.proj` (`nn.Conv2d(3, 256, kernel_size=16, stride=16)`):
     $$
     (3 \times 16 \times 16) \times 256 + 256 = 768 \times 256 + 256 = 196{,}608 + 256 = 196{,}864.
     $$
   - `self.cls_token` of shape $(1, 1, 256)$: $1 \times 1 \times 256 = 256$.
   - `self.pos_embed` of shape $(1, 197, 256)$: $1 \times 197 \times 256 = 50{,}432$. $\blacksquare$

#### Problem 2: Resolution Compatibility and Normalization Inversion for CIFAR-10 Transfer Learning

> [!abstract] Problem Statement
> In `PixelCSVDataset`, each row of `train.csv` contains $3{,}072$ pixel entries in $[0, 255]$ representing a CIFAR-10 image. The preprocessing pipeline reshapes each row to $(3, 32, 32)$, divides by $255.0$, resizes to $(224, 224)$, and applies channel-wise normalization $\tilde{x}_c = (x_c - \mu_c) / \sigma_c$ with $\boldsymbol{\mu} = (0.485, 0.456, 0.406)$ and $\boldsymbol{\sigma} = (0.229, 0.224, 0.225)$.
>
> 1. Explain mathematically why resizing from $32 \times 32$ to $224 \times 224$ is mandatory before passing tensors to pretrained `vit_b_16`.
> 2. Verify that `unnormalized_img = image_tensor * std + mean` in `test_and_visualize_predictions` is the exact algebraic inverse of the normalization transform, and state why `.clamp(0, 1)` and `.permute(1, 2, 0)` are applied before calling `plt.imshow`.

**Solution:**

1. Pretrained `vit_b_16` uses patch size $P = 16$ and stores a fixed positional embedding tensor $\mathbf{E}_{\text{pos}} \in \mathbb{R}^{1 \times 197 \times 768}$ corresponding to $N = (224/16)^2 = 196$ patches plus $1$ `[CLS]` token. An unresized $32 \times 32$ image yields only $N' = (32/16)^2 = 4$ patches, producing sequence length $N' + 1 = 5 \neq 197$. Element-wise addition $\mathbf{z}_0 + \mathbf{E}_{\text{pos}}$ is therefore undefined unless the image is resized to $224 \times 224$ (or $\mathbf{E}_{\text{pos}}$ is interpolated).
2. Given $\tilde{x}_c = (x_c - \mu_c)/\sigma_c$ with $\sigma_c > 0$, multiplying by $\sigma_c$ and adding $\mu_c$ yields
   $$
   \tilde{x}_c \sigma_c + \mu_c = \frac{x_c - \mu_c}{\sigma_c} \sigma_c + \mu_c = x_c,
   $$
   recovering the original scaled intensity $x_c \in [0, 1]$ for each channel $c \in \{0, 1, 2\}$. Clamping via `torch.clamp(..., 0, 1)` eliminates minor floating-point or interpolation overshoots outside $[0, 1]$ before display, and `.permute(1, 2, 0)` converts PyTorch's channel-first layout $(C, H, W)$ to `matplotlib`'s required channel-last layout $(H, W, C)$. $\blacksquare$

#### Problem 3: Diagnosing Linear-Probing Loss Dynamics and Architecture Selection

> [!abstract] Problem Statement
> During CPU linear probing of pretrained `vit_b_16` on $20$ CIFAR-10 samples (`batch_size=4`, $5$ batches/epoch, `AdamW` with $\eta = 10^{-3}$), the recorded batch losses are:
> - Epoch $1$: $1.9917,\; 2.4520,\; 1.9911,\; 2.8309,\; 2.0250$
> - Epoch $2$: $1.7692,\; 1.5984,\; 1.4494,\; 1.1455,\; 1.2655$
>
> 1. Compute the mean loss for each epoch and interpret the observed difference between Epoch $1$ and Epoch $2$.
> 2. Suppose a team must build an image classifier on a custom dataset of $10{,}000$ labeled images without access to JFT-300M pretraining compute. Contrast training a vanilla ViT from scratch against (i) fine-tuning a pretrained ViT with a frozen backbone, (ii) using DeiT, and (iii) using a CNN.

**Solution:**

1. The epoch mean losses are:
   $$
   \begin{aligned}
   \bar{\mathcal{L}}_1 &= \frac{1.9917 + 2.4520 + 1.9911 + 2.8309 + 2.0250}{5} = \frac{11.2907}{5} = 2.25814, \\
   \bar{\mathcal{L}}_2 &= \frac{1.7692 + 1.5984 + 1.4494 + 1.1455 + 1.2655}{5} = \frac{7.2280}{5} = 1.44560.
   \end{aligned}
   $$
   Epoch $1$ hovers near the uniform $10$-class random-guess cross-entropy $\ln 10 \approx 2.3026$ with high batch-to-batch variance due to mini-batch size $4$ and random head initialization. In Epoch $2$, mean loss falls by $0.8125$ ($36.0\%$) with a downward trend across batches $1$–$4$ ($1.7692 \to 1.1455$) and minor noise on batch $5$ ($1.2655$), confirming that frozen pretrained features adapt rapidly while demonstrating that a single epoch is insufficient.
2. With only $10{,}000$ images, a vanilla ViT trained from scratch lacks spatial inductive bias (locality and translation equivariance) and will severely underfit or overfit. In contrast:
   - **(i) Frozen-backbone pretrained ViT:** Transfers learned spatial and global representations from ImageNet, updating only the linear head to achieve rapid convergence with minimal overfitting risk.
   - **(ii) DeiT:** Uses soft-label knowledge distillation from a pretrained CNN teacher via a distillation token to inject spatial priors without requiring JFT-scale pretraining.
   - **(iii) CNN:** Leverages baked-in spatial locality and translation equivariance to generalize effectively on small datasets with low compute overhead. $\blacksquare$

Stepping back across Weeks 1 through 7, notice a unifying pattern: almost every architecture we built—from MLPs and CNNs to BERT and Vision Transformers—solved **discriminative** tasks, compressing high-dimensional inputs into class labels, bounding boxes, or segmentation masks (with Week 6's autoregressive LLMs offering our first glimpse of generation). In **Week 8**, we cross into the **Generative AI** chapter of the course and flip the question completely: instead of only predicting labels from data, how can a neural network learn the underlying probability distribution of the data itself so it can reconstruct and synthesize brand-new samples? That journey begins next with **Autoencoders** and **Variational Autoencoders (VAEs)**.

---

# Skeleton Index

## 7.1 Introduction to Vision Transformers and Their Architecture

### From CNNs to Vision Transformers

**The CNN Era: Localized Feature Extraction**
- Explain the three defining architectural properties of CNNs and how they construct feature hierarchies.
- Distinguish translation equivariance from translation invariance, and disambiguate architectural inductive bias from neuron bias and statistical estimator bias.
- Analyze why CNNs are efficient on small and mid-sized datasets.

**Three Motivations for Moving Beyond CNNs**
- Identify the three primary motivations that drove the transition from CNNs to Vision Transformers.
- Define receptive field and explain why CNNs struggle with long-range dependencies compared to global self-attention.
- Explain why extending Transformers from language to vision enables multimodal unification, and analyze how dataset scale changes the relative performance of CNNs versus Vision Transformers.

**The Patch-Based Revolution and the Hybrid Horizon**
- Explain why treating individual pixels directly as Transformer tokens is computationally intractable, and outline the four conceptual steps that convert a 2D image into tokens for global self-attention.
- Explain why the vision field is moving toward hybrid architectures and adaptive receptive fields, citing a flagship example.

### ViT Architecture: From Pixels to Class Predictions

**Patch Embedding: Bridging 2D Images and 1D Sequences**
- Define patch embedding mathematically for an input image $\mathbf{X} \in \mathbb{R}^{C \times H \times W}$ with patch size $P$ and embedding dimension $D$, interpreting every symbol, numerator, and denominator.
- State the divisibility constraint between image dimensions and patch size, and contrast the vision meanings of "token", "embedding", and "image resolution vs. patch grid size" against their NLP or general usage.
- **Worked Example (Computing Patch Count and Sequence Dimensions for ViT-Base):** Consider a standard RGB image of resolution $224 \times 224$ ($H = 224$, $W = 224$, $C = 3$) fed into a Vision Transformer with patch size $P = 16$ and embedding dimension $D = 768$. (1) Verify that the image can be partitioned cleanly into $16 \times 16$ patches, and compute the total number of patches $N$. (2) Determine the dimension of each flattened raw patch vector before linear projection. (3) Determine the shape of the token sequence matrix immediately after linear projection, and again after prepending the `[CLS]` token.

**The Learnable `[CLS]` Token: Global Image Representation**
- Explain why standard Transformers lack an inherent image-level summary mechanism compared to CNNs.
- Define the `[CLS]` token, state how it modifies sequence length, and describe how it aggregates global context for classification across encoder layers.

**Position Embeddings: Injecting Spatial Structure**
- Explain why self-attention is permutation-invariant and what fails if positional information is omitted.
- Define learnable 1D position embeddings, write the input sequence equation $\mathbf{z}_0$ (interpreting every matrix and dimension), and contrast ViT's learnable embeddings against fixed sinusoidal encodings.
- Clarify the distinction between pixel-level tokenization, axis-separate scanning, and flattened patch tokenization.

**The Complete ViT Technical Pipeline**
- Trace the complete end-to-end ViT pipeline from raw pixel input to final class probabilities.
- Write the layer update equations for a Transformer encoder block incorporating LayerNorm, Multi-Head Self-Attention, MLP, and residual connections, and contrast Pre-Norm versus Post-Norm LayerNorm placement.
- Identify which parts of a ViT differ from an NLP Transformer and which components (activations, losses, backpropagation) remain unchanged.

## 7.2 Self-Attention and Training Vision Transformers

### Self-Attention for Images

**The Query–Key–Value ($\mathbf{Q}, \mathbf{K}, \mathbf{V}$) Mechanism for Visual Tokens**
- Define the roles of Query ($\mathbf{Q}$), Key ($\mathbf{K}$), and Value ($\mathbf{V}$) for visual patch tokens and write the scaled dot-product self-attention equation, explaining the role of the scaling denominator.
- Trace the four-step attention computation flow from similarity scores to context-aware output tokens.
- Analyze how multi-head self-attention responds to localized blur or image noise versus severe whole-image degradation.

**The Global Attention Bottleneck: Quadratic Complexity**
- Derive the asymptotic complexity of global self-attention in terms of token count $N$ and analyze how memory and compute scale when image height and width double.
- Identify practical application domains adversely affected by the global attention bottleneck.
- **Worked Example (Quantifying the Quadratic Attention Bottleneck at High Resolution):** Consider a high-resolution $512 \times 512$ image. (1) If every individual pixel were treated directly as a token, how many tokens $N_{\text{pix}}$ would be created, and how many entries would the resulting global attention matrix contain? (2) If the same $512 \times 512$ image is instead tokenized into non-overlapping $16 \times 16$ patches, how many patch tokens $N_{\text{patch}}$ are created, and how many entries are in its global attention matrix? (3) Compare the two scales and explain the practical consequence for high-resolution deployment.

**Exploiting Spatial Regularity: Foveal Vision and Window-Based Attention**
- Explain the human foveal vision analogy and how local spatial structure motivates window-based self-attention.
- Trace the workflow of window-based self-attention and justify its asymptotic computational complexity in $N$.

**Advanced Efficient Attention: Shifted Windows and Neighborhood Attention**
- Explain the cross-boundary limitation of fixed non-overlapping windows and how shifted windows (as in Swin) establish cross-region communication across alternating layers without resorting to full global attention.
- Contrast Swin's shifted window partition against a CNN's sliding window mechanism.
- Explain how neighborhood attention (as in NAT) defines each token's receptive field and preserves spatial locality.
- Compare global self-attention, local window attention, shifted window attention, and neighborhood attention in terms of receptive field, complexity, cross-region communication, and primary strength.

### Training Vision Transformers

**The Data-Hungry Reality and Scaling Laws**
- Explain why ViTs require substantially more training data than CNNs to learn generic visual representations from scratch, citing representative large-scale pretraining datasets.
- State the ViT scaling law and compare supervised versus self-supervised pretraining trade-offs.

**Pretraining Strategies for Efficiency**
- Explain the mechanism and objective of Masked Autoencoding (MAE) in self-supervised ViT pretraining, and justify why its masking ratio differs from masked language modeling in BERT.
- Explain how knowledge distillation improves ViT efficiency via soft targets, naming representative teacher and student models.
- Explain the resolution curriculum strategy and analyze how it impacts memory usage, attention cost, and convergence.

**Data Augmentation: Pushing ViTs Toward Shape Over Color**
- Distinguish geometric from photometric augmentations and explain why data augmentation is essential for ViTs both for dataset expansion and for preventing shortcut learning.
- Describe the mechanisms and roles of color jittering (including blurring, grayscaling, and solarization), random cropping, RandAugment, and MixUp, and explain how augmentation strength should vary with dataset size.

**Regularization and Training Stability for Deep ViTs**
- Define Stochastic Depth and explain how it combats layer co-adaptation during training.
- Define LayerScale and explain mechanically how it stabilizes gradient flow in very deep ViT architectures.
- Trace the complete end-to-end ViT training pipeline from raw dataset to pretraining/fine-tuning.

## 7.3 Vision Transformer Variants and Performance Comparison

### CNNs vs. Vision Transformers

**Inductive Bias: Baked-In Spatial Priors vs. Learned Global Correlations**
- Define the two core spatial inductive biases built into CNNs and explain why weight sharing aids learning on small datasets.
- Contrast CNN inductive biases against the minimal-bias paradigm of Vision Transformers.

**Performance Comparison Across Regimes**
- Compare CNNs and ViTs across small data regimes, large data regimes, data efficiency, long-range dependency modeling, robustness to noise, corruptions, and distribution shifts, and ideal deployment settings.

**Hybrid Architectures: Combining Local Textures and Global Context**
- Explain how hybrid architectures combine early convolutional stems with deep Transformer blocks, name three representative hybrid models, and analyze the practical trade-off in architectural complexity and deployment weight.

### Vision Transformer Variants

**Original Vision Transformer (ViT)**
- Summarize the core mechanics and the two primary limitations of the original Vision Transformer, including why single-scale patch grids challenge dense prediction tasks.

**DeiT: Data-Efficient Image Transformers**
- Explain the problem DeiT solves, the architectural role of the distillation token alongside `[CLS]`, how a pretrained CNN teacher guides the Transformer student, and the resulting benchmark capability.
- Contrast the structural goal of knowledge distillation in DeiT against knowledge distillation in DistilBERT.

**Swin Transformer: Hierarchical Feature Maps and Shifted Windows**
- Explain the three core mechanisms of the Swin Transformer: four-stage hierarchical feature maps, patch merging, and shifted local window attention.
- Describe mechanically how patch merging transforms spatial resolution and channel depth between consecutive stages, and state its CNN analogue.
- **Worked Example (Comparing Attention Complexity — Global ViT vs. Swin Windowed Attention):** Consider a feature map containing $N = H_f \times W_f$ patch tokens. Compare the asymptotic number of pairwise token interactions computed in a single self-attention layer under: (1) Standard ViT Global Self-Attention across all $N$ tokens. (2) Swin Local Windowed Self-Attention, where the feature map is partitioned into non-overlapping square windows of fixed size $M \times M$ (so each window contains $M^2$ tokens, with $M$ held constant as image resolution grows).

**Choosing the Right Architecture: Practical Decision Guide**
- Given a vision task's dataset scale, image resolution, and prediction type (classification vs. dense prediction), justify when to select CNNs, vanilla ViT, DeiT, Swin Transformer, or hybrid architectures.

## 7.4 Applications of Vision Transformers

### From Language to Vision: An Architecture-Agnostic Backbone
- Explain why the NLP Transformer encoder transfers cleanly across visual modalities and state the core deployment trade-off practitioners must evaluate.

### Medical Imaging: Precision Diagnostics
- Compare ViTs against localized CNNs on medical imaging tasks such as tumor segmentation, anomaly detection, and organ boundary delineation.
- Analyze three real-world clinical deployment and governance considerations: domain-specific training vs. generic natural-image pretraining, where the model resides in hospital radiology infrastructure, and human-in-the-loop physician validation.

### Remote Sensing: Earth Observation at Scale
- Identify the distinctive challenges of satellite imagery (including multi-spectral bands) and explain how ViTs adapt to extra spectral channels while supporting land cover classification, disaster assessment, and spatial consistency across wide terrain.

### Video Understanding: Extending ViTs to Space and Time (ViViT)
- Explain how ViViT extends single-frame ViTs to video understanding using 3D tubelets and temporal attention blocks for activity recognition, and explain why space–time attention factorization is necessary.

## 7.5 Experiential Learning: Building and Fine-Tuning Vision Transformers in PyTorch

### Problem Framing and Setup
- State the two workflows implemented in `Module_7_EL_.ipynb` and explain why both from-scratch implementation and pretrained transfer learning are valuable.

### Part 1: Building a Vision Transformer from Scratch
- Explain mathematically why `nn.Conv2d` with `kernel_size = stride = patch_size` implements exact non-overlapping linear patch projection in `PatchEmbedding`, and trace the tensor reshape operations (`.flatten(2)` and `.transpose(1, 2)`) required to obtain $(B, N, D)$.
- Explain the roles of `nn.Parameter`, `.expand(B, -1, -1)`, and `batch_first=True` in `SimpleViT`, and trace the complete forward pass and intermediate tensor shapes from input batch $(B, C, H, W)$ to output logits $(B, \text{num\_classes})$.

### Part 2: Transfer Learning with Pretrained `vit_b_16`
- Explain the naming convention of `vit_b_16` and the steps to adapt `torchvision`'s pretrained backbone for a custom number of classes via parameter freezing (`requires_grad = False`) and classification head replacement.
- Describe how `PixelCSVDataset` implements PyTorch's `Dataset` interface to reconstruct 3D image tensors from flattened CIFAR-10 pixel CSV rows, explain why resizing and ImageNet normalization are required before passing images to `vit_b_16`, and analyze the role of `AdamW` on head-only parameters.
- Interpret the observed Epoch 1 vs. Epoch 2 batch loss dynamics relative to a uniform random-guess baseline.
- Explain the roles of `model.eval()`, `torch.no_grad()`, `.unsqueeze(0)`, Softmax, normalization inversion, `.clamp(0, 1)`, and `.permute(1, 2, 0)` during inference and prediction visualization.

### Key Engineering Takeaways and Exercises
- Summarize the three core engineering takeaways from the experiential learning lab (convolutional patch projection, `[CLS]` token pooling, and feature extractor freezing).
- **Problem 1 (Tensor Shapes and Parameter Counts in `SimpleViT`):** Consider the `SimpleViT` architecture from `Module_7_EL_.ipynb` instantiated with `img_size=224`, `patch_size=16`, `in_channels=3`, `num_classes=10`, `embed_dim=256`, `depth=4`, and `heads=8`, operating on an input batch $\mathbf{X} \in \mathbb{R}^{B \times 3 \times 224 \times 224}$. (1) Derive the exact tensor shapes produced by `self.patch_embed(x)`, after prepending `self.cls_token`, and at the final output of `self.mlp_head(cls_rep)`. (2) Compute the exact number of learnable scalar parameters in `self.patch_embed.proj` (including its default PyTorch bias), `self.cls_token`, and `self.pos_embed`.
- **Problem 2 (Resolution Compatibility and Normalization Inversion for CIFAR-10 Transfer Learning):** In `PixelCSVDataset`, each row of `train.csv` contains $3{,}072$ pixel entries in $[0, 255]$ representing a CIFAR-10 image. The preprocessing pipeline reshapes each row to $(3, 32, 32)$, divides by $255.0$, resizes to $(224, 224)$, and applies channel-wise normalization $\tilde{x}_c = (x_c - \mu_c) / \sigma_c$ with $\boldsymbol{\mu} = (0.485, 0.456, 0.406)$ and $\boldsymbol{\sigma} = (0.229, 0.224, 0.225)$. (1) Explain mathematically why resizing from $32 \times 32$ to $224 \times 224$ is mandatory before passing tensors to pretrained `vit_b_16`. (2) Verify that `unnormalized_img = image_tensor * std + mean` in `test_and_visualize_predictions` is the exact algebraic inverse of the normalization transform, and state why `.clamp(0, 1)` and `.permute(1, 2, 0)` are applied before calling `plt.imshow`.
- **Problem 3 (Diagnosing Linear-Probing Loss Dynamics and Architecture Selection):** During CPU linear probing of pretrained `vit_b_16` on $20$ CIFAR-10 samples (`batch_size=4`, $5$ batches/epoch, `AdamW` with $\eta = 10^{-3}$), the recorded batch losses are: Epoch $1$: $1.9917,\; 2.4520,\; 1.9911,\; 2.8309,\; 2.0250$; Epoch $2$: $1.7692,\; 1.5984,\; 1.4494,\; 1.1455,\; 1.2655$. (1) Compute the mean loss for each epoch and interpret the observed difference between Epoch $1$ and Epoch $2$. (2) Suppose a team must build an image classifier on a custom dataset of $10{,}000$ labeled images without access to JFT-300M pretraining compute. Contrast training a vanilla ViT from scratch against (i) fine-tuning a pretrained ViT with a frozen backbone, (ii) using DeiT, and (iii) using a CNN.
