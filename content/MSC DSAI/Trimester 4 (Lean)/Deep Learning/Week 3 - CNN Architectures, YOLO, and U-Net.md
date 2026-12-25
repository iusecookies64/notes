> [!info] Beginner-Friendly Lean Notes
> **What This Week Answers:** How did CNNs evolve from 5 layers to 152+ layers without collapsing, how does YOLO spot multiple moving objects in real time, and how does U-Net label every single pixel in a medical scan?
> **Read Time:** ~10 min | **Full Detailed Notes:** [Open Original Note](<../../Trimester 4/Deep Learning/Week 3 - CNN Architectures, YOLO, and U-Net.md>)

# The Big Picture: Smarter Backbones & Sharper Vision Tasks

Week 2 taught a CNN to answer one question: *"What is in this photo?"* (**whole-image classification**). Week 3 pushes computer vision along **two big directions**:
1. **Scaling Up Vision Backbones (`3.1`–`3.2`):** How landmark models—**LeNet-5, AlexNet, VGGNet, GoogLeNet, ResNet, DenseNet, and EfficientNet**—pushed depth from 5 layers to 152+ layers while cutting wasted parameters.
2. **Going Beyond One Label Per Photo (`3.3`–`3.5`):** Drawing real-time boxes around *multiple* objects with **YOLO** (`3.3`) + grading them with **IoU & mAP** (`3.4`), and coloring *every individual pixel* with **U-Net** (`3.5`)—followed by building AlexNet, VGG16, and running **YOLOv8** in Python (`3.6`).

```mermaid
flowchart LR
    A["3.1–3.2 Classification Backbones (AlexNet to EfficientNet)"] --> B["3.3–3.4 Object Detection (YOLO + IoU & mAP)"]
    B --> C["3.5 Pixel Segmentation (U-Net)"]
    C --> D["3.6 PyTorch & YOLOv8 Lab"]
```

---

# 3.1 Evolution of CNN Architectures & AlexNet

Before $2012$, computer vision relied on **hand-crafted features** (human-written math rules for edges or color histograms). Two breakthroughs flipped everything: massive labeled datasets (**ImageNet**—$15\text{M}$ total images; its **ILSVRC** competition subset has **$1.2\text{M}$ images across $1{,}000$ classes**) and fast **GPU** parallelism.

**LeNet-5** (Yann LeCun, handwritten digits) set the timeless blueprint every CNN still uses: **Convolutional layers** (extract features) $\to$ **Pooling** (shrink space) $\to$ **Fully Connected (FC) head** (classify).

## AlexNet (2012): The Turning Point

ILSVRC grades classifiers on **Top-1 Error** (was the #1 guess wrong?) and **Top-5 Error** (was the true answer missing from the top 5 guesses?—e.g., guessing *Labrador* #1 and *golden retriever* #2 on a golden retriever is a top-1 miss but a top-5 hit).

**AlexNet** crushed ILSVRC $2012$ with **$15.3\%$ top-5 error** (beating the ~26% runner-up by **$10.8\%$**!) using **$8$ learned layers** ($5$ Conv layers opening with big $11 \times 11$ filters + $3$ FC layers: $4{,}096 \to 4{,}096 \to 1{,}000$ Softmax), **$\sim 60\text{ million}$ parameters**, trained across two NVIDIA GPUs for ~1 week. Its four signature tricks:
1. **ReLU ($f(x) = \max(0, x)$):** Replaced saturating $\tanh$/Sigmoid so positive gradients stayed $1$—training **$6\times$ faster** than $\tanh$!
2. **Dropout ($p = 0.5$):** Placed in the first two giant $4{,}096$-unit FC layers to stop neuron co-adaptation.
3. **Data Augmentation:** Created **$2{,}048\times$ more patches** from $256 \times 256$ images by taking random $224 \times 224$ crops + horizontal flips ($(256 - 224)^2 \times 2 = 32 \times 32 \times 2 = \mathbf{2{,}048}$!), plus **PCA color jittering** (nudging RGB lighting) and **10-crop test averaging**.
4. **Local Response Normalization (LRN):** Inspired by biological **lateral inhibition** (bright neurons suppress neighbors across adjacent channels); augmentation + LRN cut top-1 error by ~2.4%.

> [!warning] Don't Use Standard CNN Classifiers for Heavy Image Denoising!
> AlexNet and VGGNet are built to classify, not clean noisy images—severely corrupted photos make them fit noise. High-fidelity denoising needs generative **diffusion models** (like Stable Diffusion) trained specifically to reverse noise.

## Beyond AlexNet: Four Landmark Breakthroughs

1. **GoogLeNet (2014 — Inception Module):** Objects come in all sizes, so an **Inception module** runs **$1 \times 1$, $3 \times 3$, and $5 \times 5$ filters in parallel** and stacks (**concatenates**) their channel outputs together! Using **$1 \times 1$ convolutions** as a **channel bottleneck** (shrinking channels like $256 \to 64$ before expensive $3 \times 3$/$5 \times 5$ filters) gave **$22$ layers** with only **$\sim 5\text{M}$–$6.8\text{M}$ params** ($12\times$ fewer than AlexNet!).
2. **ResNet (2015 — Residual Skip Connections):** Stacking plain CNN layers past ~20 triggers **degradation** (*training error itself* gets worse—NOT overfitting!). ResNet adds a direct shortcut across layers: output $= F(x) + x$. Now pushing weights toward zero easily learns an identity pass ($y = x$), and backpropagation gets a constant $+1$ gradient highway! Result: **$152$ layers** and **$3.57\%$ top-5 error**!
3. **DenseNet:** Inside each $L$-layer **dense block**, *every* layer sends its feature maps to *all* later layers via **channel concatenation**—creating $\frac{L(L+1)}{2}$ connections (e.g., $L = 4 \to 10$ links vs. $4$ in a plain chain!). Each layer adds **$k$** channels (**growth rate**), and **transition layers** (`BatchNorm` $\to$ `$1 \times 1$ Conv` $\to$ `$2 \times 2$ AvgPool`) shrink channels and resolution between blocks. Variants: DenseNet-121, 169, 201, 264.
4. **EfficientNet:** Scaling *only* depth, width, or resolution wastes compute. Starting from a baseline found by **NAS** (Neural Architecture Search—automated architecture search), **Compound Scaling** scales **depth, width, and input resolution together** using one compute dial **$\phi$** for top accuracy per FLOP.

| Architecture | Year | Signature Innovation | Depth | Parameters | ILSVRC Top-5 Error |
| :--- | :---: | :--- | :---: | :---: | :---: |
| **LeNet-5** | Classic | `Conv -> Pool -> FC` template | $5$ layers | Tiny | Digits / documents |
| **AlexNet** | $2012$ | ReLU, Dropout ($0.5$), LRN, 2 GPUs, $11 \times 11$ filters | $8$ learned | $60\text{M}$ | $15.3\%$ (1st) |
| **VGGNet** | $2014$ | Uniform stacked $3 \times 3$ filters | $16$ / $19$ | $138\text{M}$ / $144\text{M}$ | $7.3\%$ (2nd cls, 1st loc) |
| **GoogLeNet** | $2014$ | Inception parallel filters + $1 \times 1$ bottlenecks | $22$ | $5\text{M}$–$6.8\text{M}$ | 1st ($2014$) |
| **ResNet** | $2015$ | Residual skip additions ($F(x)+x$) solving degradation | $152$ | Efficient | $3.57\%$ (1st) |
| **DenseNet** | Post-$15$ | Dense blocks ($\frac{L(L+1)}{2}$ links), growth rate $k$ | $121$–$264$ | Very compact | SOTA CIFAR/ImageNet |
| **EfficientNet** | Modern | NAS baseline + compound scaling ($\phi$) | Scalable | Max efficiency | SOTA accuracy/FLOP |

---

# 3.2 VGG Networks: Deep Uniform Design & Transfer Learning

In $2014$, **VGGNet** (1st in **localization** [label + box], 2nd in classification at $7.3\%$ top-5 error) proved that **depth with small uniform $3 \times 3$ filters** beats giant $11 \times 11$ filters. *(Why $3 \times 3$? It is the smallest odd symmetric grid with a clear center pixel and all 8 neighbors!)*

## Why Stacking Small $3 \times 3$ Filters Beats One Big Filter

Stacking stride-1 $3 \times 3$ layers grows the **effective receptive field** (how much raw image a neuron sees) linearly ($3 \to 5 \to 7$) with **two huge bonuses**—fewer weights AND more ReLU non-linearities:
- **Three $3 \times 3$ layers vs. one $7 \times 7$ filter:** Both see a $7 \times 7$ patch, but three $3 \times 3$ layers use only $3 \times 9 = 27$ weights/channel vs. $49$ (**$\sim 45\%$ fewer parameters!**) and apply **3 ReLUs** instead of 1!
- **Two $3 \times 3$ layers vs. one $5 \times 5$ filter:** Both see a $5 \times 5$ patch, using $2 \times 9 = 18$ vs. $25$ weights/channel (**$28\%$ fewer parameters!**) and **2 ReLUs** instead of 1!

## Modular Anatomy, Variants & Training Discipline

VGG feeds $224 \times 224$ RGB images through **5 stages** of stacked $3 \times 3$ convs (`stride 1, padding 1`) + $2 \times 2$ max pooling, **doubling channels every time space halves**: $64 \to 128 \to 256 \to 512 \to 512$, ending with **3 FC layers** ($4{,}096 \to 4{,}096 \to 1{,}000$). Variants count learnable weight layers: **VGG-11** (8 conv + 3 FC), **VGG-13** (10+3), **VGG-16** (**$138\text{M}$ params — practical sweet spot!**), and **VGG-19** ($144\text{M}$ params — diminishing returns: extra memory/latency for tiny accuracy gain).

**How VGG trained $140\text{M}$ weights before BatchNorm existed:** Mini-batch SGD (batch $256$, momentum $0.9$, LR $0.01$ halved on plateau), $L_2$ weight decay ($5 \times 10^{-4}$), Dropout ($0.5$) in FC layers, **progressive initialization** (train VGG-11 first and copy its weights to initialize VGG-16/19!), and **multi-scale training (jittering)** (randomly resize short side to $[256, 512]$ before cropping $224 \times 224$ for scale invariance).

**Transfer Learning & Real-World Legacy:** Pre-trained VGG is reused via **Feature Extraction** (freeze base on small data) or **Fine-Tuning** (unfreeze deeper blocks with a *very small LR*). It powers medical tumor detection, **Faster R-CNN** detection backbones, **facial embeddings** (compact face-geometry vectors), satellite/QA inspection, and **Neural Style Transfer** (passing images through frozen VGG **without BatchNorm**—since BatchNorm distorts raw channel scales—to compute **perceptual loss** separating structural *content* from cross-channel texture *style*).

---

# 3.3 YOLO: Real-Time Single-Shot Object Detection

**Object detection** predicts *both* class labels and tight **bounding boxes** for every object in a scene. Older **two-stage detectors** like **R-CNN** (*Regions with CNN features*) first proposed thousands of candidate boxes (Stage 1), then ran a heavy CNN separately on every single crop (Stage 2)—making them way too slow for live video and hard to optimize end-to-end.

**YOLO** (*You Only Look Once*, $2016$) flipped detection into **one unified single-pass regression**: one CNN looks at the *entire image once*, predicting boxes, confidences, and classes simultaneously! Seeing the whole scene cuts background false alarms, and speed jumps past live video ($24$–$30\text{ FPS}$): **Base YOLO = $45\text{ FPS}$**, **Fast YOLO = $155\text{ FPS}$**!

## Grid Encoding & Output Tensor $S \times S \times (B \cdot 5 + C)$

YOLO chops the image into an $S \times S$ grid ($7 \times 7$ in YOLOv1) using one strict **Spatial Responsibility Rule**: **whichever grid cell holds an object's geometric center is solely responsible for detecting it.**

Each cell outputs $B$ candidate boxes ($B = 2$ in YOLOv1) of **5 numbers** $(x, y, w, h, \text{Confidence})$ plus **$C$ conditional class probabilities** $P(\text{Class}_i \mid \text{Object})$:
- **$(x, y)$:** Center coordinates inside $[0, 1]$ **relative to that grid cell**.
- **$(w, h)$:** Box width & height inside $[0, 1]$ **relative to the whole image** (so a tiny cell can still predict a giant bus!).
- **Confidence Score (class-agnostic):** $\text{Confidence} = P(\text{Object}) \times \text{IoU}_{\text{pred}}^{\text{truth}}$ ($0$ if empty!). At test time, multiply Confidence $\times P(\text{Class}_i \mid \text{Object})$ to get the class-specific score!
- **Worked YOLOv1 Tensor Check (Pascal VOC, $S=7, B=2, C=20$):** Depth per cell $= B \cdot 5 + C = (2 \times 5) + 20 = 30 \implies$ output tensor shape is **$7 \times 7 \times 30$**!

## Multi-Part Loss & Non-Maximum Suppression (NMS)

**YOLOv1's 3-Part Loss:**
1. **Localization Loss ($\lambda_{\text{coord}} = 5$):** Squared error on $(x, y, \sqrt{w}, \sqrt{h})$ for occupied responsible boxes. *Why square roots?* A $+0.05$ width mistake doubles a tiny box ($0.04 \to 0.09$) yet barely nudges a huge box ($0.81 \to 0.86$); taking square roots penalizes the small-box mistake **$>13\times$ harder**!
2. **Confidence Loss:** Full weight ($\lambda_{\text{obj}} = 1$) on occupied boxes, half weight ($\lambda_{\text{noobj}} = 0.5$) on empty cells so abundant background cells don't push every confidence to $0$.
3. **Classification Loss:** Evaluated *only* on cells containing an object center.

**Non-Maximum Suppression (NMS) — Cleaning Duplicate Boxes:** Because multiple boxes often fire on the same object, NMS cleans up in **4 steps**: `(1) Drop boxes below confidence threshold` $\to$ `(2) Sort highest-to-lowest confidence` $\to$ `(3) Keep top box & delete overlapping same-class boxes with IoU > 0.5` $\to$ `(4) Repeat`. *(Example: car boxes `0.92, 0.81, 0.65` on Car A + `0.88` on Car B $\to$ keeps `0.92` and `0.88`, deletes `0.81` & `0.65`!)*

## YOLOv1 Limits & Evolution (v1 $\to$ v8)

Higher resolution improves small-object recall at the cost of lower FPS. Early YOLOv1 struggled with **(1) tiny objects**, **(2) crowded scenes** (limited boxes & 1 class per cell), **(3) weird aspect ratios**, and **(4) MSE localization drift**. Newer versions solved each flaw:

| Version | Year | Key Upgrades | Problem Solved |
| :--- | :---: | :--- | :--- |
| **YOLOv1** | $2016$ | $7 \times 7$ grid single-pass regression | Real-time detection ($45$–$155\text{ FPS}$) |
| **YOLOv2** | $2017$ | **Anchor boxes** (preset box shapes), BatchNorm, multi-scale | Better aspect ratios; scaled to $9{,}000+$ classes |
| **YOLOv3** | $2018$ | Darknet-53, **Feature Pyramids** (3 scale heads), BCE loss | Tiny-object detection + overlapping multi-labels |
| **YOLOv4 / v5** | $2020$ | **CSPNet** backbone, **PANet** neck, **Mosaic** (4-photo collage), PyTorch | Top speed/accuracy + easy production deployment |
| **YOLOv8** | Modern | **Anchor-free** heads, unified Ultralytics CLI/API | SOTA speed/accuracy + **instance segmentation** & **pose estimation** |

---

# 3.4 Evaluating Detectors: IoU, mAP & Real-World Failures

Predicted boxes almost never match ground truth to the exact pixel, so we grade box overlap with **IoU (Intersection over Union)**:

$$
\text{IoU} = \frac{\text{Area of Overlap}}{\text{Area of Union}} = \frac{|B_{\text{pred}} \cap B_{\text{gt}}|}{|B_{\text{pred}}| + |B_{\text{gt}}| - |B_{\text{pred}} \cap B_{\text{gt}}|}
$$

*(Quick check: a $10 \times 10$ box shifted $2\text{ px}$ right overlaps by $8 \times 10 = 80$, union $= 100 + 100 - 80 = 120 \implies \text{IoU} = 80/120 \approx 0.67$.)* A class-matched box counts as a **True Positive ($TP$)** iff $\text{IoU} \ge \tau$ (standard $\tau = 0.50$; strict robotics/surgery $\tau \to 0.95$).

**Why no "Accuracy" in object detection?** Because infinitely many empty rectangles in the background could count as **True Negatives ($TN$)**! Instead, we compute **Precision** ($\frac{TP}{TP+FP}$) and **Recall** ($\frac{TP}{TP+FN}$), sweep the confidence threshold from $1.0 \to 0.0$ to draw a **Precision–Recall (PR) curve**, measure the area under it (**Average Precision / AP** per class), and average across all classes for **Mean Average Precision (mAP)**:
- **$\text{mAP}_{50}$:** Measured at lenient $\tau = 0.50$ (did we find the object roughly?).
- **$\text{mAP}_{50\text{--}95}$:** Averaged across $\tau = 0.50, 0.55, \dots, 0.95$ (demands razor-tight boxes!).

**Production Loop:** `Train` $\to$ `Single-Pass Inference` $\to$ `Confidence Filter + NMS` $\to$ `Score (Precision, Recall, mAP)` $\to$ `Fix Errors & Retrain`.

**Two Exam-Ready Real-World Cases:**
1. **YOLOv8 Street-Bus Photo:** Unoccluded bus ($87\%$) and 3 pedestrians ($83\%$–$87\%$) score high; **partially occluded** / frame-clipped Person 4 ($26\%$) and stop sign ($26\%$) drop sharply—raising the confidence threshold (e.g., to $50\%$) boosts precision by dropping uncertain edge clips!
2. **Bangalore Helmet-Camera False Challan:** An AI traffic CCTV fined a solo motorcyclist carrying a **guitar on his back** for "pillion rider without a helmet!" **Two root causes:** (1) **Out-of-Distribution (OOD) dataset gap** (model never saw strapped guitars, forcing the shoulder silhouette into its closest class = pillion rider) and (2) **spatial adjacency + threshold calibration** near the helmet zone triggering a false-positive alert.

---

# 3.5 U-Net: Pixel-Level Semantic Segmentation

Bounding boxes still include messy background corners around irregular shapes like tumors or cells. **Semantic segmentation** predicts a class label for **every single pixel** $(r, c)$ to output a full 2-D **segmentation mask** *(unlike **instance segmentation**, which separates `cell #1` from `cell #2`)*. Early **sliding-window** CNNs classified one pixel patch at a time—wasting massive redundant compute on overlapping patches and losing wide anatomical context.

**U-Net** solves this in **one single forward pass** with a symmetric U-shaped **Encoder–Decoder**:
1. **Contracting Path (Encoder — "What"):** Stacked unpadded $3 \times 3$ Convs + ReLU + $2 \times 2$ Max Pooling halve spatial size while doubling channels up to the **Bottleneck**: $64 \to 128 \to 256 \to 512 \to \mathbf{1{,}024}$. *(Watch overloaded **"bottleneck"**: $1 \times 1$ channel squeeze in GoogLeNet/ResNet vs. deepest spatially compressed bridge in U-Net!)*
2. **Expanding Path (Decoder — "Where"):** **Transposed convolutions** (**up-convolutions**) double spatial resolution and halve channels back up; because original U-Net uses unpadded (`valid`) $3 \times 3$ convs, the output mask is slightly smaller than the input; a final **$1 \times 1$ convolution** maps every pixel to $C$ class logits.
3. **Skip Connections (Copy-and-Concatenate):** Pooling loses razor-sharp pixel borders. At every matching level, U-Net **copies and concatenates** high-res encoder maps (center-cropped to match) onto decoder maps, fusing *deep meaning* with *crisp edges*!

> [!note] Three Distinct Meanings of "Skip Connection" in Week 3!
> - **ResNet:** Short-range **element-wise addition** ($F(x)+x$) $\to$ preserves gradients.
> - **DenseNet:** Intra-block **channel concatenation** across all earlier layers $\to$ maximizes feature reuse.
> - **U-Net:** Long encoder-to-decoder **copy-and-concatenate** $\to$ restores fine pixel boundaries!

**Winning on Tiny Biomedical Datasets (Often Just Tens of Scans!):**
- **Elastic Deformations:** Smooth random rubber-sheet warps applied **identically** to both image and ground-truth mask (plus flips/rotations) mimic real tissue variation without overfitting.
- **Border-Weighted Loss:** Gives **much higher loss penalty to 1-pixel borders between touching cells**, stopping semantic segmentation from gluing adjacent cells into one blob!

| Vision Task | Representative Models | Output Granularity | Signature Mechanism |
| :--- | :--- | :--- | :--- |
| **Image Classification** | AlexNet, VGG, ResNet, DenseNet, EfficientNet | 1 label per whole image | Hierarchical Conv/Pool + dense/GAP head |
| **Object Detection** | YOLO (v1–v8) | Boxes $(x,y,w,h)$, confidence, classes | Single-pass $S \times S$ grid + IoU-based NMS |
| **Semantic Segmentation** | U-Net | 1 class label per individual pixel | Symmetric Encoder–Decoder + copy-concat skips |

*(Note: This **Encoder–Decoder** idea—compressing then expanding—jumps from 2-D space here to 1-D time in Week 4 Seq2Seq models!)*

---

# 3.6 PyTorch & Ultralytics Lab: AlexNet, VGG16 & YOLOv8

In `Module_3_EL_.ipynb` (CPU, `PyTorch 2.11.0`, `opencv-python-headless` for headless cloud servers):
1. **AlexNet & Config-Driven VGG From Scratch:**
   - **AlexNet** (`(N, 3, 227, 227)` $\to$ Conv1 $11\times 11, s=4$ shrinks $227 \to 55$, Pool1 $3\times 3, s=2 \to 27$, down to $256 \times 6 \times 6$): uses **`nn.AdaptiveAvgPool2d((6, 6))`** so slight size changes ($224$ vs. $227$) never crash `nn.Linear`, omits legacy LRN, and returns raw logits (for `CrossEntropyLoss`). Total: **$62{,}378{,}344$ ($\approx 62.4\text{M}$) params**—and **`FC1` alone ($9{,}216 \to 4{,}096$) eats $37.8\text{M}$ ($60.5\%$)**!
   - **VGG Factory:** One dictionary (`VGG11`–`VGG19`, numbers = conv channels, `"M"` = MaxPool) with optional `BatchNorm2d` (removes need for progressive initialization!). **VGG16** totals **$138{,}357{,}544$ ($\approx 138.4\text{M}$) params**—and **`FC1` alone ($25{,}088 \to 4{,}096$) eats $102.8\text{M}$ ($74.3\%$)**, with all 3 FC layers taking ~90%! *(That huge FC bloat is exactly why ResNet switched to **Global Average Pooling**!)*
2. **S3 Cloud Sanity Training ($5{,}000$ `uint8` rows, `batch_size=16`, Adam $10^{-4}$, 20 batches):** Dynamically set `num_classes = 256` (from `LabelEncoder` on column `0`). Batch `0` loss **$5.5489$** matched exact random-guess cross-entropy $\ln(256) \approx 5.5452$, dropping cleanly to **$5.1185$** by Batch `15`—proving healthy gradient flow across all 8 layers.
3. **Ultralytics YOLOv8 (`yolov8n.pt`, $6.2\text{ MB}$ nano model) on `bus.jpg`:** Automatically applies aspect-preserving **letterbox resizing** to $(1, 3, 640, 480)$, runs single-pass detection + built-in NMS in ~317 ms on CPU (24 ms preprocess + 255 ms inference + 38 ms postprocess), finds the 6 objects ($0.83$–$0.87$ central vs. $0.26$ edge-cropped just above the $0.25$ display floor), and flips OpenCV's **BGR** output to **RGB** (`[:, :, ::-1]`) for Matplotlib.

---

# Quick Exam Cheat Sheet

## Plain-English Word List

| Term | Simple Meaning |
| :--- | :--- |
| **Top-1 vs. Top-5 Error** | #1 prediction wrong vs. true label missing from top 5 predictions (ILSVRC metrics). |
| **Inception / $1 \times 1$ Bottleneck** | Parallel $1\times 1, 3\times 3, 5\times 5$ filters / $1\times 1$ conv shrinking channels to slash compute. |
| **Degradation vs. Overfitting** | *Training* error worsens in too-deep plain nets vs. low training error with bad test error. |
| **Residual Skip ($F(x)+x$)** | ResNet's additive shortcut creating a $+1$ gradient highway for 152+ layers. |
| **Dense Block / Growth Rate $k$** | DenseNet concatenating all prior layers ($\frac{L(L+1)}{2}$ links), adding $k$ maps per layer. |
| **Compound Scaling ($\phi$)** | EfficientNet scaling depth, width, and resolution *together* from one NAS baseline. |
| **Effective Receptive Field** | Input pixel span seen by a neuron (three $3\times 3$ convs match $7\times 7$ with $45\%$ fewer weights!). |
| **Perceptual Loss** | Using frozen VGG (no BatchNorm) feature maps to separate content & style in Style Transfer. |
| **Single-Shot Detection (YOLO)** | Predicting all boxes, confidences, and classes in one CNN pass ($45$–$155\text{ FPS}$). |
| **NMS (Non-Maximum Suppression)** | Post-processing cleanup keeping highest-confidence boxes and deleting overlapping duplicates ($\text{IoU} > 0.5$). |
| **IoU / $\text{mAP}_{50}$ / $\text{mAP}_{50\text{--}95}$** | Box overlap ratio ($\frac{\text{Overlap}}{\text{Union}}$) / mean AP at $\tau=0.5$ vs. strict average $\tau=0.50\text{--}0.95$. |
| **OOD (Out-of-Distribution)** | Unseen real-world inputs outside training data (e.g., guitar on a rider's back). |
| **Semantic vs. Instance Segmentation** | Labeling every pixel by class (`cell`) vs. separating individual objects (`cell #1`, `cell #2`). |
| **Transposed Convolution** | Learnable upsampling layer doubling spatial size in U-Net's decoder. |
| **Elastic Deformation / Border Loss** | Tissue-like image+mask warps / extra penalty on 1-px borders so touching cells don't merge. |

## How to Answer Typical Subjective Exam Questions

1. **"Trace CNN evolution from AlexNet to EfficientNet—what problem did each landmark solve?"** — **AlexNet (2012):** ReLU ($6\times$ faster), Dropout, $2{,}048\times$ augmentation, GPUs ($15.3\%$ top-5). **VGG (2014):** Uniform $3\times 3$ depth ($7.3\%$). **GoogLeNet (2014):** Parallel Inception + $1\times 1$ bottlenecks ($5\text{M}$ params). **ResNet (2015):** $F(x)+x$ skips beat degradation ($152$ layers, $3.57\%$). **DenseNet:** $\frac{L(L+1)}{2}$ concat links for reuse. **EfficientNet:** NAS + compound scaling ($\phi$).
2. **"Prove why VGG stacks $3 \times 3$ filters instead of one $7 \times 7$ filter, and explain why FC1 is VGG16's biggest bottleneck."** — Three $3\times 3$ layers match a $7\times 7$ receptive field using $27$ vs. $49$ params/channel (**$\sim 45\%$ reduction**, and $28\%$ for two $3\times 3$ vs. $5\times 5$) while adding **3 ReLUs** instead of 1. Yet in VGG16 ($138.4\text{M}$ params), `FC1` ($25{,}088 \to 4{,}096$) alone eats **$74.3\%$** ($102.8\text{M}$) of all weights—motivating Global Average Pooling!
3. **"Explain how YOLOv1 encodes predictions, why its loss uses $\sqrt{w}, \sqrt{h}$ and $\lambda_{\text{noobj}} = 0.5$, and how NMS works."** — State the $S \times S$ grid, center-cell responsibility rule, and $S \times S \times (B\cdot 5 + C)$ tensor ($7\times 7\times 30$ on VOC). Explain $\sqrt{w}, \sqrt{h}$ (penalizes tiny-box errors $>13\times$ harder), $\lambda_{\text{noobj}} = 0.5$ (stops empty cells from zeroing confidences), and the 4-step NMS loop using IoU.
4. **"Why is Accuracy useless in object detection? Compare $\text{mAP}_{50}$ vs. $\text{mAP}_{50\text{--}95}$ and diagnose a real-world failure."** — Infinite empty background boxes make $TN$ meaningless, so use IoU ($\ge \tau$ for $TP$), Precision, Recall, and PR-curve area (mAP). Contrast coarse $\text{mAP}_{50}$ ($\tau=0.5$) with tight $\text{mAP}_{50\text{--}95}$ ($\tau=0.50\text{--}0.95$). Cite the Bangalore guitar-as-pillion-rider challan (**OOD gap** + spatial adjacency/thresholding) or the YOLOv8 $26\%$ occluded edge clips.
5. **"Explain U-Net's architecture, contrast all three types of 'skip connections,' and explain how U-Net trains on tiny medical datasets."** — Detail the symmetric Encoder ("what", down to $1{,}024$ bottleneck), Decoder ("where", transposed convs + $1\times 1$ head), and copy-and-concatenate skips restoring sharp borders. Contrast ResNet (addition), DenseNet (intra-block concat), and U-Net (encoder-decoder concat). Highlight **elastic deformations** (applied identically to image & mask) and **border-weighted loss** to separate touching cells.
