# Concept Map: Lectures vs Book

This file maps the technical concepts of each lecture deck to the section of the book where they are covered. It is the reference for coverage checks and for deciding what is still missing.

## Legend

| Status | Meaning |
|---|---|
| **Complete** | The concept is stated and explained in the body text, with its equation or example. |
| **Partial** | The concept is mentioned, but the explanation is shorter than the lecture or lacks an equation/example. |
| **Moved** | The concept belongs to another chapter by editorial decision. |
| **Not core** | Historical, administrative, or tool-specific material that does not need full coverage. |
| **Out of scope** | The deck is intentionally excluded from the book. |

---

## Chapter 1 — Foundations of Deep Learning and Optimization

Decks: `02_AMLCV_neural_networks.pdf` + `05_AMLCV_TrainingNN.pdf` (training foundations).

| Lecture concept | Book location | Status |
|---|---|---|
| Image classification, linear classifier, scores | 1.2 | Complete |
| Softmax classifier and cross-entropy | 1.2.3 | Complete |
| MSE and binary cross-entropy | 1.2.1--1.2.2 | Complete |
| Regularization (L1/L2) | 1.7 | Complete |
| Stochastic Gradient Descent | 1.6 | Complete |
| Computational graph and backpropagation | 1.3 + FDS exercise | Complete |
| Local gradients and chain rule | 1.3 + FDS exercise | Complete |
| Backprop with vectors/matrices | 1.3 Notebox + FDS exercise | Partial: no modular API implementation details, but the math is covered. |
| Deeper networks and ReLU | 1.3--1.4 | Complete |
| Activation functions: Sigmoid, Tanh, ReLU, Leaky ReLU, ELU, GELU, Maxout | 1.4 | Complete |
| Data preprocessing (mean subtraction, normalization) | 1.9.1 | Complete |
| Weight initialization: Xavier and Kaiming/He | 1.5 | Complete |
| Batch Normalization and test-time statistics | 1.8.1 | Complete |
| Layer, Instance, Group Normalization | 1.8.2 | Complete |
| Dropout and inverted dropout | 1.7.1 | Complete |
| Training vs test error, early stopping | 1.9.2 | Complete |
| Hyperparameter search | 1.9.3 | Complete |
| Data augmentation, Cutout, Mixup | 2.9 | Moved to Chapter 2 |
| Transfer learning | 2.10 | Moved to Chapter 2 |

**Coverage:** core ~95%, raw ~85%. The only non-core gap is the detailed modular API/code walkthrough.

---

## Chapter 2 — Convolutional Neural Networks and Computer Vision

Deck: `03_AMLCV_convnets.pdf` + the vision-regularization part of `05_AMLCV_TrainingNN.pdf`.

| Lecture concept | Book location | Status |
|---|---|---|
| Digital image as a tensor, pinhole camera, digitization | 2.1 | Complete |
| Linear systems and superposition | 2.3.2 | Complete |
| Convolution layer, filters, feature maps, channels | 2.3 | Complete |
| Padding, stride, filter size | 2.3.1 | Complete |
| Convolution vs cross-correlation and 180-degree flip | 2.3.3 | Complete |
| Receptive field and its growth | 2.3.4 | Complete |
| Classic filters: identity, edge, blur, sharpen | 2.4 | Complete |
| Output shape and parameter counting for 3D volumes | 2.5 | Complete |
| Max pooling and average pooling | 2.6 | Complete |
| LeNet, AlexNet, VGG, ResNet | 2.7 | Complete |
| Hierarchical visualization of learned features | 2.8 | Complete |
| Data augmentation: flips, crops, color, Cutout, Mixup | 2.9 | Complete |
| Transfer learning and model zoos | 2.10 | Complete |
| History of CNNs and the human-brain analogy | 2.7 (brief context) | Not core: only a short historical mention. |
| "Enabling progress in DNNs" (data, GPU, algorithms) | Not developed | Partial: not a core model concept. |

**Coverage:** core ~95%, raw ~75%. The missing items are historical context, not technical concepts.

---

## Chapter 3 — Sequence Models

Deck: `06_AML_Sequence_Models_I.pdf`.

| Lecture concept | Book location | Status |
|---|---|---|
| Sequence tasks and one-to-many/many-to-one/many-to-many | 3.1.1 | Complete |
| Forecasting and trajectory prediction | 3.1.2 | Complete |
| 1D convolutions on sequences | 3.2.1 | Complete |
| Causal convolutions | 3.2.2 | Complete |
| Dilated convolutions and receptive field | 3.2.2 | Complete |
| TCN trade-offs | 3.2.3 | Complete |
| Recurrence principle and hidden state | 3.3.1 | Complete |
| Vanilla RNN equations | 3.3.2 | Complete |
| Unrolling the computational graph | 3.3.3 | Complete |
| Sequence-to-sequence mappings | 3.3.4 | Complete |
| Character-level language modeling | 3.3.5 | Complete |
| Teacher forcing and autoregressive generation | 3.3.5 | Complete |
| Image captioning with CNN + RNN | 3.3.6 | Complete |
| Multilayer/stacked RNNs | 3.3.7 | Complete |
| BPTT and gradient flow | 3.4.1 | Complete |
| Exploding/vanishing gradients and clipping | 3.4.2 | Complete |
| Vanilla RNN trade-offs | 3.4.3 | Complete |
| LSTM dual state, gates, cell-state highway | 3.5 | Complete |
| GRU and LSTM-vs-GRU comparison | 3.5.5 | Complete |

**Coverage:** core ~100%, raw ~90%. The only raw gaps are repeated slide titles and administrative material.

---

## Chapter 4 — Attention Mechanisms and Transformer Networks

Deck: `07_AML_Sequence_Models_II.pdf`.

| Lecture concept | Book location | Status |
|---|---|---|
| Information bottleneck of vanilla Seq2Seq | 4.2.1 | Complete |
| Bahdanau additive attention | 4.2.2 | Complete |
| Step-by-step alignment example | 4.2.3 | Complete |
| Attention matrices and word reordering | 4.2.4 | Complete |
| Spatial attention / Show, Attend and Tell | 4.2.5 | Complete |
| General attention vs self-attention | 4.3.1 | Complete |
| Query, Key, Value formulation | 4.3.2 | Complete |
| Scaled dot-product and `1/sqrt(D_k)` | 4.3.2 | Complete |
| Maximum path length and complexity table | 4.3.3 | Complete |
| Permutation equivariance | 4.4.1 | Complete |
| Absolute positional encodings | 4.4.2 | Complete |
| Relative positional encodings | 4.4.3 | Complete |
| Causal masking | 4.4.4 | Complete |
| Multi-head self-attention | 4.4.5 | Complete |
| Transformer encoder block | 4.5.1 | Complete |
| Transformer decoder and cross-attention | 4.5.2 | Complete |
| RNN vs Transformer comparison | 4.5.3 | Complete |
| Visual self-similarity and non-local means | 4.6.1 | Complete |
| Vision-to-language pipeline evolution | 4.6.2 | Complete |
| Image Transformer and local self-attention | 4.6.3 | Complete |
| Vision Transformer (ViT) | 4.6.4 | Complete |
| BERT, MLM, NSP, fine-tuning | 4.7.2 | Complete |
| ELECTRA and replaced-token detection | 4.7.3 | Complete |
| Knowledge distillation | 4.7.4 | Complete |
| Image captioning with Transformers | 4.6.2 (one bullet) | Partial: covered as a stage of the evolution, not as a full architecture walkthrough. |
| Conclusions on BERT | 4.7.4 (final paragraph) | Partial: the practical takeaway is present, the slide's broader conclusions are compressed. |
| Self-similarity in music | Not covered | Not core for this course. |

**Coverage:** core ~100%, raw ~90%. The two partial items are synthesis material, not new mechanisms.

---

## Chapter 5 — Self-Supervised Learning

Deck: `09_AML_SSL.pdf`.

| Lecture concept | Book location | Status |
|---|---|---|
| Supervised bottleneck and learned representations | 5.1 | Complete |
| Pretext task / downstream task paradigm | 5.2.1 | Complete |
| Evaluation protocols (linear probe, fine-tuning, semi-supervised) | 5.2.2 | Complete |
| Rotation prediction | 5.3.1 | Complete |
| Relative patch location and jigsaw puzzles | 5.3.2 | Complete |
| Context encoders and inpainting | 5.3.3 | Complete |
| Image and video colorization | 5.3.4 | Complete |
| Masked Autoencoders (MAE) | 5.4 | Complete |
| Linear probing vs fine-tuning for MAE | 5.4.4 | Complete |
| Contrastive learning and InfoNCE | 5.5 | Complete |
| SimCLR | 5.5.3 | Complete |
| MoCo and MoCo v2 | 5.5.4 | Complete |
| BYOL | 5.6.2 | Complete |
| SimSiam | 5.6.3 | Complete |
| DINO | 5.6.4 | Complete |
| DINOv2 | 5.6.5 | Complete |
| DINOv3: scaling, Gram anchoring, post-training | 5.6.6 | Complete |
| Recap of key concepts | 5.8 | Complete: standard table + one-sentence `InsightBox`. |

**Coverage:** core ~95%, raw ~85%. No core gaps identified; the remaining raw gaps are ablation and result slides that are compressed.

---

## Chapter 6 — Object Detection and Segmentation

Deck: `08_AML_Detection_Segmentation.pdf`.

| Lecture concept | Book location | Status |
|---|---|---|
| Task taxonomy: classification, semantic segmentation, detection, instance segmentation | 6.1 | Complete |
| Things vs stuff | 6.1 | Complete |
| Sliding-window segmentation and its limits | 6.2.1 | Complete |
| Fully convolutional networks | 6.2.2 | Complete |
| Nearest neighbor, bed of nails, unpooling, max unpooling, transpose convolution | 6.2.3 | Complete |
| U-Net and skip connections | 6.2.4 | Complete |
| Segmentation metrics (pixel accuracy, IoU, per-class accuracy) | 6.2.5 | Complete |
| Annotation challenges and datasets | 6.2.5 | Complete |
| Single-object detection and multi-task loss | 6.3.1 | Complete |
| Multiple objects, IoU, NMS | 6.3.2 | Complete |
| Selective search and R-CNN | 6.3.3 | Complete |
| Fast R-CNN, RoI pooling, RoI align | 6.3.4 | Complete |
| Faster R-CNN, RPN, anchors | 6.3.5 | Complete |
| YOLO, SSD, RetinaNet | 6.3.6 | Complete |
| DETR and set prediction | 6.3.7 | Complete |
| mAP evaluation | 6.3.8 | Complete |
| Mask R-CNN | 6.4 | Complete |
| Beyond 2D: dense captioning, scene graphs, 3D detection, Mesh R-CNN | 6.5 | Complete, compressed |
| Recap of key concepts | 6.6 | Complete |

**Coverage:** core ~100%, raw ~85%. Historical, open-source-framework, and repeated outline slides are intentionally skipped.

---

## Chapter 7 — Hyperbolic Learning

Deck: `10_AML_HyperbolicLearning.pdf`.

| Lecture concept | Book location | Status |
|---|---|---|
| Why hierarchies are a mismatch for Euclidean space | 7.1 | Complete |
| Negative curvature, exponential volume and distance | 7.1 | Complete |
| Hyperbolic signatures: parallels, triangle angles, circumference | 7.1 | Complete |
| Curvature scale and the Euclidean limit | 7.1 | Complete |
| Four models: Poincaré ball, Klein, half-plane, hyperboloid | 7.2 | Complete |
| Hyperboloid equation and projection | 7.2 | Complete |
| Poincaré ball, geodesics, boundary at infinity | 7.3 | Complete |
| Poincaré distance and exponential growth near the boundary | 7.3 | Complete |
| Tangent space, exponential map, logarithmic map | 7.4 | Complete |
| Möbius addition and Möbius scalar multiplication | 7.5 | Complete |
| Hyperbolic MLR and geometric interpretation | 7.6.1 | Complete |
| Hyperbolic linear layer and activation | 7.6.1 | Complete |
| HNN++ convolutions and $\beta$-concatenation | 7.6.2 | Complete |
| Poincaré ResNet | 7.6.2 | Complete |
| Riemannian SGD and hyperbolic optimizers | 7.6.3 | Complete |
| Sample-to-gyroplane, sample-to-prototype, sample-to-sample | 7.7 | Complete |
| Hyperbolic SSL and 3D vision | 7.7 | Complete |
| Hyperbolic radius as uncertainty and as hierarchy | 7.8.1, 7.8.2 | Complete |
| Entailment cones and entailment loss | 7.8.2 | Complete |
| Hyperbolic image embeddings pipeline | 7.9 | Complete |
| HypAD: hyperbolic reconstruction error and anomaly score | 7.9.1 | Complete |
| HYSP: self-paced SSL, Poincaré loss gradient, results | 7.9.2 | Complete |
| HALO: radius as class complexity | 7.9.3 | Complete |
| Hyp2Nav: Radius as situation complexity | 7.9.4 | Complete |
| Leading interpretations of the radius and their polarity | 7.9.5 | Complete |
| Pros and cons | 7.10 | Complete |
| Recap of key concepts | 7.11 | Complete: standard table + one-sentence `InsightBox`. |

**Coverage:** core ~100%, raw ~85%. The historical timeline, the HypLL library installation, and the acknowledgement slides are intentionally skipped; some benchmark result tables are compressed.

---

## Chapter 8 — Generative Models

Deck: `11_AML_GenAI_VAE_GAN.pdf`.

| Lecture concept | Book location | Status |
|---|---|---|
| Supervised vs unsupervised learning | 8.1 | Complete |
| Generative vs discriminative models and Bayes' rule | 8.1 | Complete |
| Conditional generative models and why generative models matter | 8.1 | Complete |
| Taxonomy: explicit/implicit density, tractable/approximate, direct/indirect | 8.2 | Complete |
| Maximum likelihood estimation | 8.3.1 | Complete |
| Autoregressive factorization and chain rule | 8.3.2 | Complete |
| PixelRNN/PixelCNN and the cost of pixel-level generation | 8.3.2 | Complete |
| Autoencoder architecture and reconstruction loss | 8.4.1 | Complete |
| Bottleneck and the trivial identity solution | 8.4.1 | Complete |
| PCA as a linear autoencoder | 8.4.2 | Complete |
| AE key concepts and limitations | 8.4.3 | Complete |
| VAE probabilistic model: prior, decoder, encoder | 8.5.1 | Complete |
| Intractability of the marginal likelihood and posterior | 8.5.2 | Complete |
| ELBO derivation and the KL gap | 8.5.3 | Complete |
| Gaussian KL and VAE training loss | 8.5.4 | Complete |
| Reparameterization trick | 8.5.5 | Complete |
| Reconstruction--KL tension | 8.5.6 | Complete |
| Sampling and disentangling | 8.5.7 | Complete |
| GAN generator, discriminator, and architectures | 8.6.1 | Complete |
| Minimax objective and optimal discriminator | 8.6.2 | Complete |
| Alternating training and non-saturating loss | 8.6.3 | Complete |
| DC-GAN | 8.6.4 | Complete |
| GAN strengths and weaknesses | 8.6.5 | Complete |
| Comparison of autoregressive, VAE, and GAN | 8.7 | Complete |
| Diffusion models | 8.2 | Taxonomy only: the deck names diffusion in the taxonomy but does not develop it. |
| Recap of key concepts | 8.8 | Complete: standard table + one-sentence `InsightBox`. |

**Coverage:** core ~100%, raw ~90%. The deck does not contain a diffusion lecture; diffusion appears only as a leaf in the taxonomy. Historical asides and the acknowledgement slide are skipped.

---

## Chapter 9 — Diffusion Models and Flow Matching

Deck: `Diffusion_and Flow_Matching_AML.pdf`.

| Lecture concept | Book location | Status |
|---|---|---|
| Why diffusion: generative modeling and sampling | 9.1 | Complete |
| Score function and Tweedie's formula | 9.1 | Complete |
| Denoiser-to-score relation | 9.1 | Complete |
| Langevin dynamics: continuous and discretized | 9.2 | Complete |
| Manifold hypothesis, score accuracy, annealed Langevin | 9.2 | Complete |
| DDPM forward process and closed form | 9.3.1 | Complete |
| DDPM reverse process and variance | 9.3.2 | Complete |
| DDPM noise-prediction loss and sampling | 9.3.3 | Complete |
| Classifier guidance | 9.4 | Complete |
| Classifier-free guidance | 9.4 | Complete |
| Pixel diffusion cost and latent diffusion | 9.5.1 | Complete |
| Autoencoder latent space and two-stage training | 9.5.1 | Complete |
| Diffusion Transformers (DiTs), patchify, adaLN-Zero | 9.5.2 | Complete |
| Flow matching: trajectories, vector fields, ODEs | 9.6.1 | Complete |
| Conditional vs marginal paths | 9.6.2 | Complete |
| Optimal-transport path and flow-matching loss | 9.6.2 | Complete |
| Stable Diffusion 3 and multimodal joint attention | 9.6.3 | Complete |
| Flow inversion and image editing | 9.7 | Complete |
| Diffusion vs flow matching comparison | 9.8 | Complete |
| Recap of key concepts | 9.9 | Complete: standard table + one-sentence `InsightBox`. |

**Coverage:** core ~100%, raw ~85%. The opening motivation, resource lists, and the final question slide are compressed; the technical derivation, architecture, guidance, and editing sections are complete.

---

## Chapter 10 — CLIP and Hyperbolic Image-Text Alignment

Deck: `13_AML_HypImageText.pdf` (updated version of deck 12).

| Lecture concept | Book location | Status |
|---|---|---|
| SimCLR recap and the move to image-text contrast | 10.1 | Complete |
| CLIP objective and symmetric InfoNCE | 10.1 | Complete |
| CLIP training data and scaling | 10.1 | Complete |
| Zero-shot classification and prompt engineering | 10.2 | Complete |
| Why image-text pairs form a hierarchy | 10.3.1 | Complete |
| Lorentz model: inner product, hyperboloid, distance, exp map | 10.3.2 | Complete |
| MERU: hyperbolic CLIP, exp map, entailment loss | 10.3.3 | Complete |
| MERU results and interpretability | 10.3.3 | Complete |
| Beyond global alignment: local boxes | 10.4.1 | Complete |
| HyCoCLIP hierarchy: text box, text, image box, image | 10.4.1 | Complete |
| Box generation with spaCy and GLIP | 10.4.2 | Complete |
| HyCoCLIP training: contrastive plus entailment | 10.4.3 | Complete |
| Hierarchical entailment loss hCE (inter-modal and intra-modal terms) | 10.4.3 | Complete |
| HyCoCLIP zero-shot, retrieval, hierarchical, detection results | 10.4.3 | Complete |
| Final comparison of CLIP, MERU, HyCoCLIP | 10.5 | Complete |
| Recap of key concepts | 10.6 | Complete: standard table + one-sentence `InsightBox`. |

**Coverage:** core ~100%, raw ~90%. The opening recap, course logistics, references, and thank-you slide are compressed; the CLIP, MERU, and HyCoCLIP technical content is complete.

---

## Chapter 11 — Graph Neural Networks

Deck: `14_AML_GCN.pdf`.

| Lecture concept | Book location | Status |
|---|---|---|
| Why graph data cannot be modelled as arrays | 11.1 | Complete |
| Case studies: earthquake stress, trajectories, pose forecasting | 11.1 | Complete, compressed |
| Graph notation: vertices, edges, adjacency, node features | 11.1 | Complete |
| From CNN to graph message passing | 11.2.1 | Complete |
| GCN update: neighbor term and self term | 11.2.2 | Complete |
| Matrix form and sparse computation | 11.2.2 | Complete |
| Classical GCN with self-loops and shared weights | 11.2.2 | Complete |
| Supervised and unsupervised training | 11.2.3 | Complete |
| GAT attention coefficients and softmax | 11.3.1 | Complete |
| Attention mechanism and multi-head attention | 11.3.2 | Complete |
| GAT advantages: parallel, sparse, local, inductive | 11.3.2 | Complete |
| Stacking layers and receptive field | 11.4.1 | Complete |
| Over-smoothing and its lessons | 11.4.2 | Complete |
| Shallow expressiveness: deeper MLPs, pre/post layers | 11.4.3 | Complete |
| Skip connections and jumping knowledge | 11.4.3 | Complete |
| STS-GCN graph construction | 11.5.1 | Complete |
| Space-time factorization $A^{st}=A^sA^t$ | 11.5.2 | Complete |
| Encoder--decoder architecture and results | 11.5.3 | Complete |
| Recap of key concepts | 11.6 | Complete: standard table + one-sentence `InsightBox`. |

**Coverage:** core ~100%, raw ~85%. The long case-study introduction and further-reading list are compressed; the GCN, GAT, over-smoothing, and STS-GCN technical content is complete.

---

## Decks not in the book

| Deck | Reason | Status |
|---|---|---|
| `01_AMLCV_intro.pdf` | Course introduction, non-technical | Out of scope |
| `04_AMLCV_Pytorch_recap.pdf` | PyTorch tool tutorial | Out of scope by decision |

## How to update this map

1. Add a row when a new concept is inserted in a chapter.
2. Change `Partial` to `Complete` only when the concept is explained in the body text, not just mentioned in a caption.
3. If a concept moves to another chapter, update both rows and `03_Lesson_Map.md`.
4. Recompute the coverage estimates with the procedure in `04_Coverage_Methodology.md`.
