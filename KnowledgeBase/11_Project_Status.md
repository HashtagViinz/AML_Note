# Project Status — Slides to Chapters

Snapshot: 2026-12-02.

Percentages are estimates of **technical concepts inserted**, not a raw count of PDF pages. `Core` counts the concepts needed to follow the lecture and answer exam questions; `Raw` also counts history, repeated outline slides, references, and administrative material.

## Deck-to-chapter map

| Deck | PDF pages | Chapter | Core inserted | Raw inserted | Status |
|---|---:|---|---:|---:|---|
| `01_AMLCV_intro.pdf` | 15 | — | 0% | 0% | Out of scope: non-technical introduction. |
| `02_AMLCV_neural_networks.pdf` | 37 | Chapter 1 | ~95% | ~85% | Complete; only modular API/code details are compressed. |
| `03_AMLCV_convnets.pdf` | 32 | Chapter 2 | ~95% | ~75% | Complete; history/human-brain slides are intentionally skipped. |
| `04_AMLCV_Pytorch_recap.pdf` | 33 | — | 0% | 0% | Out of scope by decision: practical tutorial. |
| `05_AMLCV_TrainingNN.pdf` | 96 | Chapters 1--2 | ~95% | ~90% | Complete; training foundations in Ch1, data augmentation and transfer learning in Ch2. |
| `06_AML_Sequence_Models_I.pdf` | 84 | Chapter 3 | ~100% | ~90% | Complete. |
| `07_AML_Sequence_Models_II.pdf` | 102 | Chapter 4 | ~100% | ~90% | Complete; two synthesis points are compressed. |
| `08_AML_Detection_Segmentation.pdf` | 148 | Chapter 6 | ~100% | ~85% | Complete; history, open-source frameworks, and repeated outlines are skipped. |
| `09_AML_SSL.pdf` | 122 | Chapter 5 | ~95% | ~85% | Complete; some ablation/result slides are compressed. |
| `10_AML_HyperbolicLearning.pdf` | 119 | Chapter 7 | ~100% | ~85% | Complete; history, HypLL install, and acknowledgements are skipped. |
| `11_AML_GenAI_VAE_GAN.pdf` | 145 | Chapter 8 | ~100% | ~90% | Complete; diffusion appears only in the taxonomy. |
| `Diffusion_and Flow_Matching_AML.pdf` | 86 | Chapter 9 | ~100% | ~85% | Complete; motivation and resources compressed. |
| `13_AML_HypImageText.pdf` | 55 | Chapter 10 | ~100% | ~90% | Complete; references and thank-you slide compressed. |
| `14_AML_GCN.pdf` | 64 | Chapter 11 | ~100% | ~85% | Complete; case-study introduction and further readings compressed. |

## Chapter status

| Chapter | Title | Source decks | Status |
|---|---|---|---|
| 1 | Foundations of Deep Learning and Optimization | 02 + 05 | Complete |
| 2 | Convolutional Neural Networks and Computer Vision | 03 + 05 | Complete |
| 3 | Sequence Models | 06 | Complete |
| 4 | Attention Mechanisms and Transformer Networks | 07 | Complete |
| 5 | Self-Supervised Learning | 09 | Complete |
| 6 | Object Detection and Segmentation | 08 | Complete |
| 7 | Hyperbolic Learning | 10 | Complete |
| 8 | Generative Models: Autoregressive, VAE, and GAN | 11 | Complete |
| 9 | Diffusion Models and Flow Matching | Diffusion and Flow Matching | Complete |
| 10 | CLIP and Hyperbolic Image-Text Alignment | 13 | Complete |
| 11 | Graph Neural Networks | 14 | Complete |

## What is still missing

### Whole chapters

None. All current decks are covered.

### Topics outside the current decks but present in old exam questions

- **GCN/GAT formula, graph attention, oversmoothing** — covered in Chapter 11.
- **Hierarchical classification** — covered by entailment cones in Chapters 7 and 10.
- **Zero-shot learning** — covered by CLIP in Chapter 10.

## Overall assessment

The book is strong for:

- attention and Transformers;
- self-supervised learning;
- detection and segmentation;
- hyperbolic learning;
- generative models: autoregressive, VAE, and GAN;
- diffusion models and flow matching;
- CLIP and hyperbolic image-text alignment;
- graph neural networks;
- sequence models and CNNs.

The book now covers **every block reported in the collected oral-exam questions**. The remaining work is consolidation and exam revision, not new chapters.

## How to update

When a missing chapter is written:

1. change its row from `Missing` to `Complete`;
2. update the percentage columns;
3. update `03_Lesson_Map.md`, `08_Concept_Map.md`, and `09_Slide_Key_Map.md`;
4. add a decision-log entry.
