# Old Exam Question Map

## Source and caveats

`Old_Exam_Question.txt` collects topics reported by students from last year's oral exams. It is **not** an official syllabus: the messages are informal, some topics may belong to the previous year's program, and the sample is small. It is still the best available signal for exam preparation.

The frequency column is therefore approximate. It counts how often a topic appears across the reported exam sessions, not a precise statistical frequency.

## Priority map

| Priority | Topic | Approx. mentions | Book status | Where |
|---|---|---|---|---|
| **Very high** | Attention and Transformers: strengths, inductive bias, complexity, parallelization, scaling factor, RNN comparison | 5+ sessions | Covered | Chapters 4, 5 |
| **Very high** | Self-supervised learning: pretext tasks, SimCLR, MoCo/MoCo v2, BYOL, MAE, DINO, InfoNCE | 8+ sessions | Covered | Chapter 5 |
| **Very high** | Detection and segmentation: Faster/Fast R-CNN, Mask R-CNN, ROI pooling, single-stage detectors, U-Net, transpose convolution | 6+ sessions | Covered | Chapter 6 |
| **High** | Autoencoders vs VAE, VAE structure, autoencoder trivial solution and bottleneck | 5+ sessions | Covered | Chapter 8 |
| **High** | GCN/GAT formula, graph attention, oversmoothing | 5+ sessions | Covered | Chapter 11 |
| **High** | Hyperbolic geometry: Poincaré model, radius interpretation, exp/log maps, Euclidean-to-hyperbolic | 5+ sessions | Covered | Chapter 7 |
| **Medium-high** | CLIP: training, positives, zero-shot classification | 4 sessions | Covered | Chapter 10 |
| **Medium** | Diffusion models | 3 sessions | Covered | Chapter 9 |
| **Medium** | BERT: masking, embeddings, classification/fine-tuning | 2 sessions | Covered / partial | Chapter 4 |
| **Medium** | RNN inductive bias; RNN vs Transformer comparison | 3 sessions | Covered | Chapters 3--4 |
| **Medium** | TCN | 1 session | Covered | Chapter 3 |
| **Medium** | Semantic segmentation and U-Net | 2 sessions | Covered | Chapter 6 |
| **Medium** | Transpose convolution and upsampling | 2 sessions | Covered | Chapter 6 |
| **Medium** | InfoNCE and batch-size dependence | 1--2 sessions | Covered | Chapter 5 |
| **Low-medium** | GANs | 1 session | Covered | Chapter 8 |
| **Low-medium** | Hierarchical classification | 2 sessions | Covered / partial | Chapter 7 (entailment cones, radius as hierarchy) |
| **Low-medium** | Zero-shot learning | 2 sessions | Covered | Chapter 10 (CLIP zero-shot, prompts) |
| **Low-medium** | Overmoothing | 3 sessions | Covered | Chapter 11 |

## Chapter-by-chapter exam focus

### Chapter 1 — Foundations
Exam-relevant core: backpropagation, activation functions, initialization, normalization, dropout, SGD. These are prerequisites for every other topic; they are rarely the opening question but are often used to check whether the candidate understands the rest.

### Chapter 2 — CNNs
Exam-relevant core: convolution, padding/stride, receptive field, pooling, ResNet, transfer learning. Transpose convolution is examined with segmentation and is covered in Chapter 6.

### Chapter 3 — Sequence models
Exam-relevant core: TCN, RNN, LSTM/GRU, BPTT, gradient clipping. A frequent follow-up is the comparison with Transformers, which is in Chapter 4.

### Chapter 4 — Attention and Transformers
The highest-yield chapter. Frequent questions:
- strengths of attention;
- inductive bias of Transformers;
- computational complexity per layer and maximum path length;
- whether self-attention is parallelizable;
- role of the scaling factor `1/sqrt(D_k)`;
- BERT masking, embeddings, classification/fine-tuning;
- RNN vs Transformer.

### Chapter 5 — Self-supervised learning
The second highest-yield chapter. Frequent questions:
- what a pretext task is and examples;
- SimCLR architecture and NT-Xent;
- MoCo/MoCo v2 queue and momentum encoder;
- BYOL and why it does not collapse;
- MAE masking and asymmetric encoder-decoder;
- DINO, DINOv2, DINOv3;
- InfoNCE and why it depends on the batch/negative set.

### Chapter 6 — Detection and segmentation
The third highest-yield chapter. Frequent questions:
- Fast R-CNN vs Faster R-CNN;
- the losses used by Faster R-CNN;
- single-stage detectors;
- ROI pooling and RoI Align;
- Mask R-CNN architecture;
- semantic segmentation and U-Net;
- transpose convolution and upsampling.

### Chapter 7 — Hyperbolic learning
Frequent questions:
- why Euclidean space distorts hierarchies, and why hyperbolic volume growth helps;
- the Poincaré ball, geodesics, and the Poincaré distance;
- exponential and logarithmic maps;
- Möbius addition and scalar multiplication;
- hyperbolic MLR, hyperbolic linear layers, and Poincaré ResNet;
- the leading interpretations of the radius: certainty, hierarchy, class complexity;
- entailment cones and hierarchical classification;
- HypAD and HYSP as applications.

The safest exam answer on the radius: name the two classical interpretations (certainty and hierarchy), add class complexity from HALO, and note that the polarity is learned and task-dependent.

### Chapter 8 — Generative models
Frequent questions:
- supervised vs unsupervised and generative vs discriminative;
- autoencoder: bottleneck, reconstruction loss, trivial solution, and why sampling is hard;
- VAE: encoder and decoder distributions, why the likelihood is intractable, ELBO derivation;
- reparameterization trick and why it is needed;
- reconstruction--KL tension and what happens with one loss only;
- GAN: generator/discriminator, minimax objective, optimal discriminator, non-saturating loss;
- DC-GAN and why GAN training is unstable.

The safest exam answer on VAEs: derive the ELBO from Jensen's inequality, then explain that the gap to the true log-likelihood is the KL between the approximate and true posterior.

### Chapter 9 — Diffusion and flow matching
Frequent questions:
- why the score replaces the density, and Tweedie's formula;
- Langevin dynamics and why annealing is needed;
- DDPM forward process, reverse process, training loss, and sampling;
- classifier guidance versus classifier-free guidance;
- latent diffusion and the DiT/adaLN architecture;
- flow matching: ODE, conditional versus marginal paths, optimal-transport path, and training loss;
- Stable Diffusion 3 and multimodal joint attention;
- inversion of a flow model for image editing;
- diffusion (SDE) versus flow matching (ODE).

The safest exam answer on diffusion: start from the score, derive the DDPM forward/reverse processes, write the noise-prediction loss, and connect guidance to conditional sampling. For flow matching, write the OT path and its velocity target.

### Chapter 10 — CLIP and hyperbolic image-text alignment
Frequent questions:
- CLIP objective, positives/negatives, and symmetric loss;
- zero-shot classification, class prompts, and prompt ensembling;
- why image-text pairs are hierarchical;
- Lorentz model: inner product, hyperboloid, distance, exponential map;
- MERU: hyperbolic CLIP and entailment loss;
- HyCoCLIP: compositional boxes and intra-modal/inter-modal hierarchy;
- differences between CLIP, MERU, and HyCoCLIP.

The safest exam answer on CLIP: write the symmetric InfoNCE loss, explain that the batch provides the negatives, then show how class-name embeddings turn the model into a zero-shot classifier.

### Chapter 11 — Graph neural networks
Frequent questions:
- why graph data cannot be represented as a grid;
- the GCN update and its matrix form;
- the GAT attention coefficients, softmax, and multi-head attention;
- receptive field and over-smoothing;
- skip connections and how to keep a shallow GNN expressive;
- the STS-GCN space-time factorization and its application to pose forecasting.

The safest exam answer on GNNs: write the GCN update, rewrite it as $\tilde{A}H W^\top$ with $\tilde{A}=D^{-1}(A+I)$, then explain over-smoothing with the receptive-field overlap argument and the skip-connection remedy.

## What the book already does well

- **Attention/Transformers:** complete and detailed; includes the scaling factor, complexity, masking, MHSA, ViT, BERT, ELECTRA, and distillation.
- **SSL:** complete for the methods actually taught this year; DINOv2/v3 are now covered.
- **Detection/segmentation:** complete for the core of deck 08, including Faster R-CNN losses and Mask R-CNN.
- **Hyperbolic learning:** complete for deck 10, including the radius interpretations and the HypAD/HYSP/HALO/Hyp2Nav applications.
- **Generative models:** complete for the technical core of deck 11: autoregressive models, autoencoders, VAE, and GAN.
- **Diffusion and flow matching:** complete for the diffusion/flow deck, including DDPM, guidance, latent diffusion, DiTs, flow matching, SD3, and inversion.
- **CLIP and hyperbolic image-text:** complete for deck 13, including CLIP zero-shot, MERU, HyCoCLIP, and the hierarchical entailment loss.
- **Graph neural networks:** complete for deck 14, including GCN, GAT, over-smoothing, skip connections, and STS-GCN.
- **Sequence models:** TCN, RNN, LSTM, GRU, BPTT are covered.

## What is still missing for a fully exam-proof book

No reported oral-exam topic is missing after Chapter 11. The book covers every block listed in the collected questions.

## Verdict

The book is **complete for the reported oral-exam topics**: attention, SSL, detection/segmentation, hyperbolic learning, generative models, diffusion and flow matching, CLIP, graph neural networks, and sequence models.

The remaining work is consolidation: keep the symbol standard consistent, re-read the cross-references, and revise the recap tables before the exam.

## How to update this map

- Add a row when a missing topic is written into a chapter.
- Change `Missing` to `Covered` only when the chapter explains the concept, not when it merely cites it.
- Keep the frequency approximate and based on the collected messages.
- Update `08_Concept_Map.md` and `09_Slide_Key_Map.md` when a topic moves from missing to covered.
