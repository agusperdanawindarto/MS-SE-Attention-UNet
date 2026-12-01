# Multiscale Squeeze-and-Excitation Attention U-Net for Retinal Vessel Segmentation: A Controlled Multi-Seed Evaluation

Computational companion to the original research manuscript (revision V41), prepared for *SN Computer Science*.

## Overview

MS-SE Attention U-Net integrates parallel multiscale feature extraction and squeeze-and-excitation (SE) channel recalibration into the encoder and bottleneck of an Attention U-Net architecture. The conventional decoder and its four additive skip gates are retained.

The study evaluates whether this specific integration improves retinal vessel segmentation, structural preservation and error suppression under a controlled three-seed protocol, while characterizing model capacity and limited cross-dataset transfer.

## Research gap and contributions

Improved region overlap does not necessarily imply better thin-vessel recovery, boundary accuracy or transferability. The study addresses these issues through matched training and evaluation conditions.

| Contribution / question | Research focus | Evaluation |
|---|---|---|
| C1 / RQ1 | Encoder-centric integration and comparative overlap | Dice, IoU, paired uncertainty |
| C2 / RQ2 | Structural preservation and error assessment | clDice, boundary F1, thin-centerline recall, precision, sensitivity, false-positive pixels |
| C3 / RQ3 | Performance–capacity characterization | Parameter counts, segmentation scores, logged epochs |
| C4 / RQ4 | Seed stability and limited cross-dataset transfer | Three matched FIVES seeds and frozen DRIVE transfer |

The contribution is the specific architectural integration and its retrospective controlled empirical evaluation, rather than a new attention operator or a novel loss function. The study does not isolate the independent effects of multiscale convolution, SE and increased capacity.

## Compared architectures

| ID | Model | Role |
|---|---|---|
| B1 | U-Net | Conventional baseline |
| B2 | ResUNet | Residual encoder/bottleneck baseline |
| B3 | Attention U-Net | Primary gated baseline |
| **P** | **MS-SE Attention U-Net** | **Proposed model** |

The main analysis uses **12 runs: four distinct architectures × three matched seeds (42, 123, 2025)**. Three structurally redundant historical control runs remain in the unmodified evidence archive but are not counted as an additional main architecture. No new training or inference was performed for this manuscript revision.

## Research framework

[Figure 1 — Research framework (vector PDF)](figures/manuscript/Fig1_Research_Framework.pdf) · [SVG](figures/manuscript/Fig1_Research_Framework.svg) · [Matplotlib source](figures/manuscript/Fig1_Research_Framework.py)

The original manuscript framework traces literature grounding, research questions, dataset partitioning, preprocessing, model development, shared training, validation-only model selection, FIVES testing, frozen DRIVE transfer and RQ-aligned evaluation. Literature-only comparisons are distinct from trained baselines.

## Proposed method

![Figure 2 — Baseline and proposed architecture](figures/manuscript/Fig2_Proposed_Method.svg)

[Figure 2 — Vector PDF](figures/manuscript/Fig2_Proposed_Method.pdf) · [SVG](figures/manuscript/Fig2_Proposed_Method.svg) · [Matplotlib source](figures/manuscript/Fig2_Proposed_Method.py)

Both B3 and P use RGB input (512 × 512 × 3), four encoder stages (24, 48, 96, 192 channels), a 384-channel bottleneck, 2 × 2 max-pooling, bilinear upsampling, 1 × 1 projections, four additive skip gates, decoder convolution blocks and a sigmoid vessel-probability output.

**Distinctive integration (amber in Figure 2):** all four encoder blocks and the bottleneck are replaced by MS-SE blocks. Each block uses parallel 3 × 3 and 5 × 5 convolutions, channel concatenation, 1 × 1 projection, batch normalization, ReLU and SE channel scaling (reduction ratio 8).

**Retained components:** additive attention gates, decoder reconstruction and the common training objective.

- Equations (1)–(3): multiscale extraction, projection and channel recalibration.
- Equations (4)–(5): decoder-guided attention and skip refinement.
- Equations (6)–(7): mean binary cross-entropy plus soft Dice loss; flattened batch tensors, smoothing epsilon = 1e-6.

## Datasets and experimental protocol

| Setting | Configuration |
|---|---|
| FIVES official training partition | 600 annotation records, 595 unique input hashes |
| Training / validation | 510 / 90 records per seed; exact input hash groups kept disjoint |
| FIVES held-out test | 200 annotations, 199 unique input hashes; equal weight per unique hash |
| DRIVE frozen transfer | 20 annotated official training-partition images; no target tuning |
| Input and masks | 512 × 512 RGB, float32 / 255; nearest-neighbor mask resize and binarization at >127 |
| Training augmentation | Paired horizontal/vertical flips, brightness ±0.08, contrast 0.9–1.1, clipping to [0,1] |
| Optimizer | Adam, initial learning rate 1e-4 |
| Batch size / epoch ceiling / patience | 4 / 120 / 15 |
| Objective | Mean BCE + (1 − soft Dice) |
| Checkpoint and threshold | Validation Dice; threshold 0.10–0.90 in steps of 0.05 |
| Seeds | 42, 123, 2025 |

Validation and test data are not augmented. Each model/seed retains its own validation-selected checkpoint and threshold, frozen for testing and transfer. Exact hash separation does not establish patient-level independence.

## Main comparative results

| Model | Dice ± SD | IoU | clDice | Boundary F1 | Thin recall | Precision | Sensitivity |
|---|---:|---:|---:|---:|---:|---:|---:|
| U-Net | 0.847105 ± 0.000890 | 0.742618 | 0.870563 | 0.933727 | 0.853138 | 0.863762 | 0.838846 |
| ResUNet | 0.848770 ± 0.004859 | 0.744767 | 0.872108 | 0.936042 | 0.859118 | 0.858895 | 0.846596 |
| Attention U-Net | 0.849395 ± 0.003266 | 0.746055 | 0.872888 | 0.934985 | 0.858963 | 0.862342 | 0.844611 |
| MS-SE Attention U-Net | 0.888042 ± 0.004624 | 0.807635 | 0.893107 | 0.940041 | 0.867190 | 0.913081 | 0.870312 |

### Retrospective paired comparisons from existing run-level scores

| Comparison | Δ Dice | 95% paired t interval (unadjusted) | unadjusted p | Holm p |
|---|---:|---:|---:|---:|
| MS-SE − U-Net | 0.040937 | [0.027592, 0.054282] | 0.0057 | 0.0171 |
| MS-SE − ResUNet | 0.039272 | [0.020120, 0.058424] | 0.0126 | 0.0252 |
| MS-SE − Attention U-Net | 0.038648 | [0.019651, 0.057644] | 0.0128 | 0.0252 |

The Holm adjustment covers only the three selected main overlap contrasts. Three paired seeds (df = 2), unadjusted confidence intervals, and retrospective model selection limit inference; the results remain exploratory, not confirmatory. No new training or inference.

| Model | Parameters | Epochs (42 / 123 / 2025) | DRIVE Dice mean | Mean FP pixels |
|---|---:|---|---:|---:|
| U-Net | 4080937 | 104 / 76 / 71 | 0.759225 | 2392.12 |
| ResUNet | 4182649 | 75 / 75 / 71 | 0.763081 | 2541.42 |
| Attention U-Net | 4130441 | 93 / 71 / 87 | 0.759897 | 2436.12 |
| MS-SE Attention U-Net | 5253038 | 120 / 120 / 120 | 0.766352 | 1382.94 |

The proposed MS-SE Attention U-Net leads FIVES across all three seeds; its mean DRIVE advantage over B3 is only about 0.006455 and it does not lead at every transfer seed. Parameter count rises by 27.2% versus B3; all proposed-model runs reach the epoch ceiling. No FPS, FLOPs, latency or clinical claim is supported.

### Matched image–seed descriptive evidence (RQ1)

| Baseline | P higher / 597 | Baseline higher | Median paired Dice delta |
|---|---:|---:|---:|
| U-Net | 577 (96.6%) | 20 | 0.042709 |
| ResUNet | 575 (96.3%) | 22 | 0.039872 |
| Attention U-Net | 577 (96.6%) | 20 | 0.039787 |

Within each model/seed, annotation-level Dice is averaged by exact input hash; the same 199 hashes are paired across models for each seed. Ties use an absolute tolerance of 1e-12. The pooled 597 observations per comparison repeat test images across seeds and are not independent patients. All losses are retained; no new inference or significance test was performed. [Complete per-seed results](results/msse_matched_image_dice.csv).

## Qualitative evaluation

### Figure 7 — Retinal vessel predictions

![Figure 7 — Predictions](figures/manuscript/Fig7_MSSE_600dpi.png)

### Figure 8 — Grad-CAM visualization

![Figure 8 — Grad-CAM](figures/manuscript/Fig8_MSSE_600dpi.png)

These panels show the four main configurations using archived predictions and relative attributions. The artwork is deterministically cropped and relabelled; 2× nearest-neighbor pixel replication does not create new native detail. Grad-CAM is not clinical validation.

## Evidence and reproducibility

- [RQ1–RQ4 / C1–C4 evidence map](docs/manuscript_evidence_map.md)
- [Run-level metrics archive](results/run_level_metrics_15.csv)
- [Aggregate metrics](results/model_metrics_mean_sd_ci95.csv)
- [Per-image metrics archive](results/per_image_metrics_15.csv)
- [Validation threshold curves](results/validation_threshold_curves.csv)
- [Main paired contrasts with Holm adjustment](results/msse_main_paired_contrasts_holm.csv)
- [Matched-image descriptive analysis](results/msse_matched_image_dice.csv)
- [Supplementary evidence archive](docs/supplementary_experimental_evidence.md)
- [Data availability and reproduction guidance](DATA_AVAILABILITY.md)
- [Python requirements](requirements.txt)

All 15 archived run records are retained for provenance, including the 12 main runs. The public evidence supports retrospective reanalysis; full retraining requires original datasets, split manifests, checkpoints and training implementation that are not fully distributed here. Figure 1 and Figure 2 were generated with Python/Matplotlib and can be regenerated using their linked scripts.

## Related literature

- [U-Net](https://doi.org/10.1007/978-3-319-24574-4_28)
- [Residual learning](https://doi.org/10.1109/CVPR.2016.90)
- [Attention gates](https://doi.org/10.1016/j.media.2019.01.012)
- [Squeeze-and-excitation](https://doi.org/10.1109/TPAMI.2019.2913372)
- [MCSE-U-Net (2024)](https://doi.org/10.21037/qims-23-1454)
- [MSMA Net (2025)](https://doi.org/10.1038/s41598-024-84255-w)
- [RepFed-Net (2026)](https://doi.org/10.1038/s41598-026-46617-4)

The latter three are literature-only comparisons, not experimentally retrained baselines.

## Limitations and attribution

The findings are retrospective and exploratory, based on three matched seeds and a restricted external transfer sample. No isolated component causality, capacity-matched ablation, runtime superiority or clinical effectiveness is established.

Dataset references: [FIVES](https://doi.org/10.1038/s41597-022-01564-3), [FIVES dataset (CC BY 4.0)](https://doi.org/10.6084/m9.figshare.19688169.v1), and [DRIVE](https://doi.org/10.1109/TMI.2004.825627). Upstream data-use conditions apply.

AI assistance supported manuscript preparation, retrospective statistical reanalysis and deterministic visualizations. The authors retain responsibility for accuracy and scientific integrity. The local Springer LaTeX manuscript has been compiled successfully; this repository does not claim journal acceptance or distribute the complete unpublished manuscript.
