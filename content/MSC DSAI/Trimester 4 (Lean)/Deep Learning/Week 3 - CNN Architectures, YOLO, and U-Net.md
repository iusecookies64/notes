> [!info] Lean Exam Briefing
> **The Big Picture:** Week 3 scales CNN building blocks along two axes: **architectural design** (how classic and modern backbones go deeper and leaner from LeNet-5 and AlexNet to VGG, GoogLeNet, ResNet, DenseNet, and EfficientNet) and **task granularity** (moving from whole-image labels to real-time bounding boxes with YOLO and pixel-exact masks with U-Net), backed by hands-on PyTorch and YOLOv8 labs.
> **Read Time:** ~7 min | **Full Deep-Dive:** [Open Original Note](<../../Trimester 4/Deep Learning/Week 3 - CNN Architectures, YOLO, and U-Net.md>)

# The Big Picture: What This Week Is Really About

Imagine trying to teach a computer to see before $2012$. You didn't let a neural network figure out what a dog or a bicycle looked like—you sat down and wrote **hand-crafted feature engineering** rules for edges, corners, and color histograms, then fed those numbers into a separate classifier. Nobody believed you could train a deep CNN end-to-end on real photographs because optimization stalled and compute was too weak. Then two things collided: massive labeled datasets (**ImageNet**) and parallel **GPUs**.

Week 3 tells the story of what happened next. Every architecture in this chapter reuses the same Week 2 primitives (convolutions, pooling, activations, normalization), yet solves a new engineering bottleneck as soon as the previous one gets fixed. First, **AlexNet** proves deep CNNs work at scale; then **VGG** shows uniform depth beats bulky filters; then **GoogLeNet**, **ResNet**, **DenseNet**, and **EfficientNet** tackle efficiency, vanishing gradients, feature reuse, and balanced scaling. Once whole-image classification is solved, the story shifts to a harder question: *what if a single label per photo isn't enough?* That pivot takes us from whole-image labels to **YOLO** (finding multiple objects in real time with bounding boxes and measuring them with IoU/mAP) and finally to **U-Net** (coloring every single pixel for biomedical segmentation).

```mermaid
flowchart LR
    A["Whole-Image Classification<br/>(AlexNet -> VGG -> ResNet / EfficientNet)"] --> B["Object Detection<br/>(YOLO + IoU / mAP)"]
    B --> C["Semantic Segmentation<br/>(U-Net pixel masks)"]
    C --> D["Lab Verification<br/>(PyTorch AlexNet/VGG + YOLOv8)"]
```

---

# 3.1 From Handcrafted Features to Deep CNN Backbones

## LeNet-5 and the 2012 AlexNet Breakthrough

Before anyone scaled up, **LeNet-5** (Yann LeCun) gave us the blueprint every modern CNN still inherits for handwritten digits and documents: a feature-extracting **backbone** (two convolutions interleaved with two pooling layers to build local shift invariance) feeding a **classification head** (fully connected layers over flattened feature maps).

Progress on natural photos stalled until **ImageNet** (over $15\text{ million}$ labeled images) and its **ILSVRC** benchmark ($1.2\text{ million}$ training images across $1{,}000$ classes). ILSVRC scores models with **top-1 error** (your single best guess is wrong) and **top-5 error** (the right label isn't even in your top five—for instance, guessing *Labrador retriever* first and *golden retriever* second on a golden retriever image counts as a top-1 miss but a top-5 hit).

In $2012$, **AlexNet** won ILSVRC with a **$15.3\%$ top-5 error**—beating the runner-up ($\sim 26\%$) by **$10.8\%$** and kicking off GPU-accelerated deep learning. It scaled LeNet-5 to **$8$ learned layers** ($5$ convolutional, starting with big $11 \times 11$ filters, plus $3$ fully connected layers ending in a $1{,}000$-way softmax), roughly **$60\text{M}$ parameters** trained on two GPUs for about a week. Three breakthroughs kept it from stalling or memorizing the training set:

- **ReLU over saturating activations:** Old sigmoid and $\tanh$ curves flatten at extreme values, killing gradients through backpropagation (**vanishing gradient problem**). ReLU fixes that brutally simply:
  $$
  f(x) = \max(0, x)
  $$
  In plain English, this just says: *pass positive numbers straight through unchanged (slope $1$), and clamp negative numbers to zero*. With a clean slope of $1$ on positive inputs, gradients stay alive, letting AlexNet train **$6\times$ faster** than an identical $\tanh$ version.
- **Dropout ($p = 0.5$):** Placed in the first two dense layers, it randomly silences half the neurons each step so neurons cannot form brittle partnerships (**co-adaptation**).
- **Data Augmentation & LRN:** Random $224 \times 224$ crops and horizontal flips from $256 \times 256$ images expand each training photo into **$2{,}048$ distinct patches** (32 horizontal shifts $\times$ 32 vertical shifts $\times$ 2 flips), paired with PCA color jittering for lighting invariance and $10$-crop averaging at test time. **Local Response Normalization (LRN)** mimics biological lateral inhibition across neighboring channels. Together, augmentation and LRN cut top-1 error by roughly **$2.4\%$**.

> [!warning] Don't Use Classifiers as Denoisers
> Standard CNN classifiers like AlexNet and VGGNet are *not* built to clean up heavily noisy images—they fit on noise rather than restoring clean signal. High-fidelity denoising needs dedicated generative models such as **diffusion models** (e.g., Stable Diffusion).

## The Post-AlexNet Race: GoogLeNet, ResNet, DenseNet, EfficientNet

Once AlexNet proved deep CNNs worked, researchers asked: *how do we go deeper and smarter without drowning in parameters or dead gradients?*

- **GoogLeNet (2014) — Multi-Scale Efficiency:** Objects appear at different sizes, so its **Inception module** runs $1 \times 1$, $3 \times 3$, and $5 \times 5$ convolutions *in parallel* and concatenates their channels. The secret weapon is the **$1 \times 1$ convolution**, which squeezes channel depth at every pixel (**channel bottleneck**) before expensive spatial filters run. Result: $22$ layers with only **$\sim 5\text{M}$ core parameters** ($12\times$ fewer than AlexNet; $6.8\text{M}$ in full comparisons).
- **ResNet (2015) — Solving Degradation:** Pushing plain CNNs past $\sim 20$ layers causes **degradation**—*training* error itself climbs higher than in shallower models (different from overfitting, where training error stays low). Plain layers struggle to learn a simple identity copy ($y = x$). **Residual skip connections** add a direct shortcut around a block via element-wise addition: output $= F(x) + x$. Setting the extra weights to zero trivially gives you the identity, and backpropagation gets an unhindered $+1$ gradient highway. ResNet reached **$152$ layers** and **$3.57\%$ top-5 error**.
- **DenseNet — Maximum Feature Reuse:** Inside each **dense block**, every layer receives *channel-concatenated* outputs from *all* earlier layers, creating $\frac{L(L+1)}{2}$ connections (e.g., $10$ instead of $4$ for $L=4$). Each layer adds **$k$** new channels (**growth rate**), and **transition layers** (BatchNorm $\to$ $1 \times 1$ conv $\to$ $2 \times 2$ average pool) shrink channels and resolution between blocks. Standard variants are DenseNet-121, 169, 201, and 264.
- **EfficientNet — Balanced Scaling:** Pumping up depth, width, or resolution *alone* quickly hits diminishing returns. Starting from a baseline found by **Neural Architecture Search (NAS)**, **compound scaling** scales depth, width, and resolution *together* using one compute-budget knob, the **compound coefficient $\phi$**.

| Architecture | Year | Signature Idea | Depth | Params | ILSVRC Top-5 Error |
| :--- | :---: | :--- | :---: | :---: | :---: |
| **LeNet-5** | Foundational | Conv $\to$ Pool $\to$ FC template | $5$ layers | Minimal | Digits / documents |
| **AlexNet** | $2012$ | ReLU, Dropout, LRN, $11 \times 11$ start, dual-GPU | $8$ learned | $60\text{M}$ | $15.3\%$ (1st) |
| **VGGNet** | $2014$ | Uniform stacked $3 \times 3$ filters | $16 / 19$ | $138\text{M} / 144\text{M}$ | $7.3\%$ (2nd cls, 1st loc) |
| **GoogLeNet** | $2014$ | Inception parallel filters + $1 \times 1$ bottleneck | $22$ | $5\text{M}$–$6.8\text{M}$ | 1st ($2014$) |
| **ResNet** | $2015$ | Residual skip additions ($F(x) + x$) | $152$ | Efficient | $3.57\%$ (1st) |
| **DenseNet** | Post-$2015$ | Dense concat blocks, growth rate $k$, transitions | $121$–$264$ | Fewer | SOTA CIFAR/ImageNet |
| **EfficientNet** | Modern | NAS baseline + compound scaling ($\phi$) | Scalable | Best ratio | SOTA accuracy/FLOP |

---

# 3.2 VGG Networks: Uniform Depth and Transfer Learning

In $2014$, **VGGNet** (Simonyan and Zisserman) threw out AlexNet's chunky $11 \times 11$ and $5 \times 5$ kernels and built everything from neat stacks of **$3 \times 3$ convolutions** ($3 \times 3$ is the smallest odd symmetric kernel with a true center pixel) and $2 \times 2$ max pooling. It took **1st in localization** and **2nd in classification** ($7.3\%$ top-5 error), more than halving AlexNet's error.

Why does a stack of tiny filters beat one big filter? Because the **effective receptive field** (the patch of input pixels a neuron sees) grows linearly: two $3 \times 3$ layers see a $5 \times 5$ patch, and three see a $7 \times 7$ patch. The worked example makes the payoff crystal clear:
- **Three $3 \times 3$ vs. one $7 \times 7$:** $27$ vs. $49$ weights per channel (**$\sim 45\%$ fewer parameters**), plus three ReLU non-linearities instead of one.
- **Two $3 \times 3$ vs. one $5 \times 5$:** $18$ vs. $25$ weights per channel (**$28\%$ fewer parameters**), plus double the non-linearity.

Structurally, every time max pooling halves spatial size across VGG's five stages, **channel width doubles** ($64 \to 128 \to 256 \to 512 \to 512$) before hitting three dense layers ($4{,}096 \to 4{,}096 \to 1{,}000$). Variants are named by total learnable weight layers: **VGG-11, VGG-13, VGG-16** ($138\text{M}$ params), and **VGG-19** ($144\text{M}$ params). Adding three extra conv layers for VGG-19 gives diminishing accuracy returns at higher memory and latency cost, making **VGG-16** the production sweet spot.

Training $\sim 140\text{M}$ parameters without BatchNorm (which didn't exist yet) took discipline: SGD with momentum $0.9$, $L_2$ weight decay ($5 \times 10^{-4}$), dropout ($p=0.5$) in the dense head, **multi-scale training** (resizing shorter sides randomly inside $[256, 512]$ before cropping $224 \times 224$), and **progressive initialization** (train VGG-11 first, then copy its weights to kick-start VGG-16/19).

Even after ResNet arrived, VGG stayed famous as a **transfer learning** workhorse via two distinct modes:
- **Feature Extraction (Frozen Base):** Freeze all conv weights and train only a new classifier head—fast and ideal for **small** target datasets so the huge backbone doesn't overfit.
- **Fine-Tuning:** Unfreeze deeper conv blocks alongside the head and train with a **very small learning rate** so you adapt high-level features without wrecking generic edge detectors—best when you have enough domain data.

Beyond ImageNet, VGG powers medical imaging, two-stage detection backbones (**Faster R-CNN**), **facial embeddings**, industrial/satellite QA, and **neural style transfer** (using a BatchNorm-free VGG so raw feature magnitudes cleanly measure **perceptual loss**, separating content from style).

---

# 3.3 YOLO: Seeing Everything in One Forward Pass

Whole-image classifiers collapse a busy street scene into a single word. **Object detection** has to tell you *what* is in the scene and draw a tight **bounding box** around *where* each object sits. Earlier two-stage detectors like **R-CNN** generated thousands of candidate crops and ran a heavy CNN on each crop separately—far too slow for live video ($24$–$30\text{ FPS}$) and messy to train end-to-end.

In $2016$, **YOLO** (*You Only Look Once*) reframed detection as a **single unified regression pass**: look at the entire image *once* and predict all boxes, confidences, and classes simultaneously. That pushed **Base YOLO to $45\text{ FPS}$** and **Fast YOLO to $155\text{ FPS}$**, while global scene context cut down background false positives.

## How YOLOv1 Encodes an Image

YOLOv1 divides the image into an $S \times S$ grid ($S = 7$, so $49$ cells) and enforces a simple **spatial responsibility rule**: *whichever cell contains an object's center is solely responsible for predicting it*. Each cell outputs $B$ candidate boxes ($B = 2$) described by $(x, y, w, h, \text{Confidence})$—where $(x, y)$ are normalized relative to the **cell**, while $(w, h)$ are normalized relative to the **full image** (so a box can stretch bigger than its cell)—plus $C$ shared conditional class probabilities $P(\text{Class}_i \mid \text{Object})$.

$$
\text{Confidence} = P(\text{Object}) \times \text{IoU}_{\text{pred}}^{\text{truth}}
$$

In plain English, a box's confidence asks two questions at once: *is there really an object here, and how tightly does my box overlap the truth?* Crucially, this confidence score is **class-agnostic**; multiplying it by the cell's conditional class probability gives the final class-specific score at inference. All predictions pack into one clean tensor:

$$
S \times S \times (B \cdot 5 + C)
$$

In plain English, every cell in the $S \times S$ grid holds $5$ numbers per box plus $1$ probability per class. On Pascal VOC ($S=7, B=2, C=20$), the lab/example tensor is $7 \times 7 \times 30$.

## Training Loss, NMS, and the Road to YOLOv8

YOLOv1 trains end-to-end with a **multi-component weighted MSE loss**:
1. **Localization loss:** Boosted by $\lambda_{\text{coord}} = 5$ and computed on **$\sqrt{w}$ and $\sqrt{h}$** instead of raw widths and heights. Why square roots? A $0.05$ width miss ruins a tiny box far more than a giant one; in the source example, $\sqrt{\cdot}$ penalizes the small-box error **over $13\times$ harder**.
2. **Confidence loss:** Weights occupied cells at $\lambda_{\text{obj}} = 1$ but down-weights empty background cells at $\lambda_{\text{noobj}} = 0.5$ so empty space doesn't push every confidence to zero.
3. **Classification loss:** Penalizes wrong class probabilities *only* in cells that actually contain an object.

At inference, duplicate boxes pile up around the same target. **Non-Maximum Suppression (NMS)** cleans them up: drop boxes below a minimum confidence, sort high-to-low, lock in the top box, erase any same-class box overlapping it beyond an IoU threshold (e.g., $>0.5$), and repeat.

Early YOLOv1 struggled with **small objects**, **crowded cells**, **unusual aspect ratios**, and **MSE localization errors** (plus an inherent speed-vs-resolution trade-off). Each successor knocked down a wall:

| Version | Year | Key Upgrade | Problem Solved |
| :--- | :---: | :--- | :--- |
| **YOLOv1** | $2016$ | $7 \times 7$ single-pass grid, weighted MSE loss | Real-time detection ($45 / 155\text{ FPS}$) |
| **YOLOv2 (YOLO9000)** | $2017$ | **Anchor boxes**, BatchNorm, multi-scale training | Aspect ratios, stability, $9{,}000+$ classes |
| **YOLOv3** | $2018$ | Darknet-53, **Feature Pyramids** ($3$ heads), BCE loss | Small objects & multi-label tags |
| **YOLOv4** | $2020$ | CSPNet backbone, **PANet** neck, **Mosaic** augmentation | Speed-accuracy frontier |
| **YOLOv5** | $2020$ | Ultralytics PyTorch, CSP, Mosaic, refined NMS | Industry deployment workhorse |
| **YOLOv8** | Modern | **Anchor-free** heads, unified CLI/API | Adds **instance segmentation** & **pose estimation** |

---

# 3.4 Evaluating Detectors and Real-World Failure Modes

A predicted box almost never matches ground truth to the exact pixel, so we grade overlap with **Intersection over Union (IoU)**:

$$
\text{IoU} = \frac{|B_{\text{pred}} \cap B_{\text{gt}}|}{|B_{\text{pred}} \cup B_{\text{gt}}|}
$$

In plain English, divide the **overlapping area** by the **combined area** ($0$ = no touch, $1$ = perfect match). A class-matched box counts as a **True Positive ($TP$)** only if $\text{IoU} \ge \tau$ (typically $\tau = 0.5$, tightened toward $0.95$ in safety-critical domains like autonomous robotics or surgery). **False Positives ($FP$)** include wrong classes, background alarms, loose boxes ($\text{IoU} < \tau$), and duplicates; **False Negatives ($FN$)** are missed objects. **True Negatives ($TN$)** are ill-defined because there are infinitely many empty rectangles in an image—so plain accuracy is unusable!

Instead, we track **Precision** (how clean your alarms are) and **Recall** (how few real objects you miss). Raising the confidence threshold boosts precision at the expense of recall, and sweeping the confidence threshold from $1$ to $0$ traces a **Precision–Recall (PR) curve**. Its area is **Average Precision (AP)**, and averaging AP across all classes gives **Mean Average Precision (mAP)**:
- **$\text{mAP}_{50}$:** Lenient single threshold ($\tau = 0.50$) — rewards finding objects roughly right.
- **$\text{mAP}_{50\text{--}95}$:** Averages across $\tau = 0.50, 0.55, \dots, 0.95$ — punishes sloppy box edges.

Production systems run a closed five-stage loop: **train $\to$ single-pass forward pass $\to$ confidence filter & NMS $\to$ score (Precision, Recall, mAP) $\to$ feed errors back into data and threshold tuning**. Two real-world examples from the notes show why score interpretation matters:
- **Partial Occlusion (YOLOv8 bus photo):** Clear foreground objects (`bus`, three pedestrians) score **$83\%$–$87\%$**, while a cropped pedestrian and stop sign at the left edge plunge to **$26\%$**—so your confidence threshold decides whether you drop edge clues or invite false alarms.
- **Bangalore Traffic-Camera Challan:** A solo motorcyclist carrying a guitar on his back got fined for a "helmetless pillion rider." Root causes: an **out-of-distribution (OOD)** training gap (guitars rarely appear on bikes) plus **spatial adjacency and threshold calibration** letting a weird silhouette near the rider's shoulder clear the alert bar.

---

# 3.5 U-Net: Pixel-Exact Segmentation with Tiny Datasets

Bounding boxes still scoop up ugly background pixels around tumors or biological cells. **Semantic segmentation** goes all the way down to **one class label per pixel** (unlike **instance segmentation**, which separately labels `cell #1`, `cell #2`, etc.). In biomedical imaging, expert masks are so expensive that datasets often contain only **tens of labeled scans**. Older sliding-window CNNs classified one patch per pixel—wasting massive redundant compute on overlapping patches and losing global anatomical context.

**U-Net** replaced patch scanning with a symmetric, single-pass **U-shaped encoder–decoder**:
- **Contracting Path (Encoder) — *"what"*:** Repeated $3 \times 3$ conv + ReLU and $2 \times 2$ max pool shrink spatial size while doubling channels ($64 \to 128 \to 256 \to 512 \to 1{,}024$ at the **bottleneck**).
- **Expanding Path (Decoder) — *"where"*:** **Transposed convolutions** (up-convolutions) double spatial size while halving channels, paired with $3 \times 3$ convs. Original U-Net uses unpadded (`valid`) convolutions, so the output mask comes out **slightly smaller** than the input tile; a final **$1 \times 1$ convolution** maps each pixel's channels to $C$ class logits.
- **Skip Connections — restoring sharp borders:** Because max pooling blurs spatial coordinates, U-Net **copies and concatenates** high-res encoder feature maps (center-cropped if needed) directly onto matching decoder layers, fusing deep context with crisp edges.

> [!note] Two Overloaded Exam Terms to Keep Straight
> 1. **"Skip connection":** **ResNet** uses short-range *element-wise addition* (gradient flow); **DenseNet** uses intra-block *channel concatenation* (feature reuse); **U-Net** uses long-range encoder-to-decoder *copy-and-concatenate* (boundary recovery).
> 2. **"Bottleneck":** In **GoogLeNet/ResNet**, it's a $1 \times 1$ *channel squeeze*; in **U-Net**, it's the deepest bridge where *spatial resolution* hits minimum and *channel depth* peaks ($1{,}024$).

To train on tiny biomedical datasets without overfitting or fusing neighboring cells together, U-Net pairs **elastic deformations** (smooth random warps applied *identically* to image and mask, plus flips/rotations) with a **border-weighted loss** that slaps heavy penalties on $1$-pixel gaps between touching cells. Notice too that U-Net's spatial **encoder–decoder** idea reappears in time for RNNs (Week 4) and Transformers (Week 5).

---

# 3.6 Experiential Learning: PyTorch Backbones & YOLOv8 in Practice

The Module 3 lab (`Module_3_EL_.ipynb`, running on SageMaker `PyTorch 2.11.0+cpu` with `opencv-python-headless`) turns all this theory into working code across four takeaways:

1. **AlexNet from Scratch:** Built from primitive `nn.Conv2d` / `nn.MaxPool2d` / `nn.Linear` layers expecting channels-first $(N, 3, 227, 227)$ tensors and returning **raw logits** (no trailing Softmax, because `nn.CrossEntropyLoss` folds `log_softmax` internally for numerical stability). Stage 1 shrinks $227 \to 55 \to 27$; `AdaptiveAvgPool2d((6, 6))` and `torch.flatten(x, 1)` keep the dense head safe from minor size changes. Legacy LRN is omitted, and `Dropout(p=0.5)` sits *before* `Linear` (whereas `torchvision`-style VGG puts it *after* `Linear -> ReLU`).
2. **Config-Driven VGG Factory:** A dictionary (`VGG_CONFIGS` using integers for channels and `"M"` for max pool) lets one `VGG` class spin up `VGG11`–`VGG19`, with an optional `batch_norm=True` flag that removes the need for progressive initialization.
3. **Where All the Parameters Hide:** A dummy `torch.no_grad()` forward pass reveals an eye-opening memory bottleneck:

| Model | Input $\to$ Output | Total Params | First Dense Layer (`FC1`) Share |
| :--- | :--- | :---: | :---: |
| **AlexNet** | $(2, 3, 227, 227) \to (2, 1000)$ | $62{,}378{,}344$ ($\approx 62.4\text{M}$) | $\approx 37.8\text{M}$ (**$60.5\%$**) |
| **VGG16** | $(2, 3, 224, 224) \to (2, 1000)$ | $138{,}357{,}544$ ($\approx 138.4\text{M}$) | $\approx 102.8\text{M}$ (**$74.3\%$**; all FC $\approx 90\%$) |

   That huge dense-head bill is *exactly* why later backbones like ResNet switched to **Global Average Pooling (GAP)**, turning each spatial map into a single number.
4. **Sanity Training & YOLOv8 Nano Inference:** Streaming $5{,}000$ rows from an S3 CSV safely (`nrows=5000`, `dtype=np.uint8`, `del df; gc.collect()`, `num_workers=0`) revealed **$256$ unique classes**—so setting `num_classes` dynamically prevented a crash. Over $20$ CPU batches (Adam, $\text{lr}=10^{-4}$), loss dropped from $5.5489$ to $5.1185$, right against the untrained random-guessing baseline $\ln(256) \approx 5.5452$, proving clean gradients. Finally, `yolov8n.pt` ($6.2\text{ MB}$) ran **letterbox resizing** to $(1,3,640,480)$ on `bus.jpg` in $\sim 317\text{ ms}$ on CPU ($24.2\text{ ms}$ pre, $254.7\text{ ms}$ inference, $37.9\text{ ms}$ post/NMS), flagging edge-clipped objects at $0.26$ confidence (just above Ultralytics' $0.25$ display bar). One classic gotcha: `results[0].plot()` returns **BGR** pixels, so flip channels (`[:, :, ::-1]`) before plotting in Matplotlib!

Everything in Week 3 works on fixed **2D spatial grids**. Up next in **Week 4**, data stops standing still—text, speech, and sensor streams unfold in time, motivating **RNNs**.

---

# Exam Cheat Sheet: Key Points to Write

## Key Terms & Plain-English Meanings

| Term | Plain-English Meaning |
| :--- | :--- |
| **Top-1 / Top-5 Error** | Top-1: #1 guess is wrong. Top-5: true label isn't in the top 5 guesses. |
| **ReLU** | $\max(0, x)$; stops vanishing gradients on positive inputs ($6\times$ faster than $\tanh$). |
| **Degradation** | Deep plain CNNs get worse *training* error (not overfitting); fixed by ResNet skip additions. |
| **$1 \times 1$ Convolution** | Cross-channel linear projection at each pixel; shrinks channels/FLOPs (Inception bottleneck). |
| **Compound Scaling ($\phi$)** | EfficientNet knob that scales depth, width, and resolution *together*. |
| **Effective Receptive Field** | Input pixel patch influencing a neuron; three $3 \times 3$ layers match one $7 \times 7$ ($\sim 45\%$ fewer weights). |
| **Spatial Responsibility Rule** | In YOLO, only the grid cell holding an object's center predicts it. |
| **Anchor Box / Anchor-Free** | Predefined prototype shapes (v2) vs. direct boundary regression from centers (v8). |
| **NMS** | Post-processing that keeps the highest-confidence box and deletes overlapping same-class duplicates. |
| **IoU & $\text{mAP}_{50}$ / $\text{mAP}_{50\text{--}95}$** | Overlap / Union. $\text{mAP}_{50}$ grades at $\tau=0.50$; $\text{mAP}_{50\text{--}95}$ averages across $0.50$–$0.95$. |
| **Semantic vs. Instance Seg.** | Same label for all pixels of a class vs. separating individual objects (`cell #1`, `cell #2`). |
| **Global Average Pooling (GAP)** | Averages each feature map to 1 scalar to avoid massive dense-head parameter bloat. |
| **Letterbox Resizing** | Aspect-ratio-preserving resize with gray padding used internally by YOLOv8. |

## If Asked in the Exam

1. **Compare CNN backbone evolution (AlexNet $\to$ VGG $\to$ GoogLeNet $\to$ ResNet $\to$ DenseNet $\to$ EfficientNet):** Anchor each model to the *problem it solved*—scale/ReLU/Dropout (AlexNet), uniform $3 \times 3$ depth (VGG), multi-scale + $1 \times 1$ efficiency (GoogLeNet), degradation/vanishing gradients via $F(x)+x$ (ResNet), feature reuse via dense concat & growth rate $k$ (DenseNet), balanced NAS + $\phi$ scaling (EfficientNet).
2. **Contrast Feature Extraction vs. Fine-Tuning in Transfer Learning (VGG):** Mention frozen base + new head for *small* datasets (avoiding overfitting $138\text{M}$ weights) vs. unfreezing deeper blocks with a *very small learning rate* for larger domain data.
3. **Explain YOLO's architecture, loss, and NMS:** Cover single-pass $S \times S \times (B\cdot 5 + C)$ regression, spatial responsibility, class-agnostic confidence vs. conditional class probabilities, weighted MSE ($\lambda_{\text{coord}}=5$, $\sqrt{w}/\sqrt{h}$, $\lambda_{\text{noobj}}=0.5$), and the 4-step NMS loop.
4. **Why isn't Accuracy used for Object Detection? Contrast $\text{mAP}_{50}$ vs. $\text{mAP}_{50\text{--}95}$:** Explain ill-defined $TN$, define IoU + Precision/Recall trade-off via confidence threshold, PR curve $\to$ AP $\to$ mAP, and loose vs. tight localization rigor.
5. **Explain U-Net's design for biomedical data scarcity:** Symmetric encoder ("what") + bottleneck ($1{,}024$ ch) + up-conv decoder ("where") + copy-and-concatenate skips + elastic deformations (identical on image & mask) + border-weighted loss for touching cells.

## Common Traps to Avoid

- **Mixing up "skip connection" or "bottleneck":** ResNet adds ($F(x)+x$), DenseNet concatenates within blocks, U-Net copies/crops/concatenates encoder-to-decoder. Likewise, a bottleneck in GoogLeNet/ResNet is a $1 \times 1$ channel squeeze, whereas in U-Net it is the deepest minimum-resolution, max-channel ($1{,}024$) bridge.
- **Confusing degradation with overfitting:** Degradation hurts *training error* in very deep plain CNNs; overfitting keeps training error low while validation error rises.
- **Forgetting confidence vs. class probability in YOLOv1:** Confidence $= P(\text{Object}) \times \text{IoU}$ is class-agnostic; multiply it by $P(\text{Class}_i \mid \text{Object})$ at inference.
- **PyTorch lab gotchas:** Don't put a trailing `Softmax` before `nn.CrossEntropyLoss` (it expects raw logits), don't assume CNN weights lie in conv layers (`FC1` holds $60.5\%$ of AlexNet and $74.3\%$ of VGG16), and don't forget `[:, :, ::-1]` BGR $\to$ RGB conversion when plotting Ultralytics `r.plot()` output in Matplotlib.
