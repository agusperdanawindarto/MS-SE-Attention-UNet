# Multiscale Squeeze-and-Excitation Attention U-Net for Retinal Vessel Segmentation: A Controlled Multi-Seed Evaluation

Computational companion to the working original research manuscript (local revision V41, 1 December 2026).

**Proposed Model (P):** Multiscale Squeeze-and-Excitation Attention U-Net (MS-SE Attention U-Net). The repository was renamed to match the proposed model; its stable ID, history and original model identifiers remain unchanged for traceability. This retrospective revision selects MS-SE as the focus after the experiments; it is not a prospective or preregistered design, a new attention operator, or an accepted publication.

## Scientific scope and experiment inventory

| ID | Configuration | Seeds | Role |
|---|---|---|---|
| B1 | U-Net | 42, 123, 2025 | Conventional baseline |
| B2 | ResUNet | 42, 123, 2025 | Residual encoder baseline |
| B3 | Attention U-Net | 42, 123, 2025 | Primary gated baseline |
| **P** | **MS-SE Attention U-Net** | 42, 123, 2025 | **Proposed Model (this study)** |

The main manuscript compares **12 existing runs** (four distinct architectures). The three historical EAG-UNet full-gate runs are retained in all original CSVs and figures: their builder uses the same encoder, gates and decoder as B3. Their exclusion from the main architecture comparison is a retrospective redundancy decision, not an erasure of unfavorable results. See [full historical evidence](docs/supplementary_experimental_evidence.md). No new training or inference was conducted.

## Architecture and literature

The proposed MS-SE Attention U-Net (P) replaces the conventional encoder and bottleneck blocks of B3 with parallel 3×3 and 5×5 convolutions (each with stage-width channels), concatenation, 1×1 projection, batch normalization, ReLU and squeeze-and-excitation (ratio 8). Four decoder-guided additive gates and the conventional decoder are retained. The architecture is described by the actual [model builders](EAG_UNet_Complete_Experiment_Analysis.ipynb).

Foundational references: [U-Net](https://doi.org/10.1007/978-3-319-24574-4_28), [residual learning](https://doi.org/10.1109/CVPR.2016.90), [attention gates](https://doi.org/10.1016/j.media.2019.01.012), [SE](https://doi.org/10.1109/TPAMI.2019.2913372). Closely related literature: [MSMA Net (2025)](https://doi.org/10.1038/s41598-024-84255-w), [MCSE-U-Net (2024)](https://doi.org/10.21037/qims-23-1454), and [RepFed-Net (2026)](https://doi.org/10.1038/s41598-026-46617-4). RepFed-Net uses a different federated training setting. These are literature comparisons only, not retrained baselines. The contribution is the specific encoder-centric integration and controlled empirical evidence; no first-ever combination or component-level causality is claimed.

## Research framework and architecture (manuscript Figures 1–2)

The following vector schematics match the local V41 manuscript. They describe the archived experiment, not additional training or a new experiment.

### Figure 1 — Literature-grounded research framework

![Figure 1 — Research framework](figures/manuscript/Fig1_Research_Framework.svg)

[Vector PDF](figures/manuscript/Fig1_Research_Framework.pdf) · [SVG](figures/manuscript/Fig1_Research_Framework.svg) · [Python/Matplotlib source](figures/manuscript/Fig1_Research_Framework.py)

The framework distinguishes trained baselines, the proposed configuration, literature-only comparisons, grouped FIVES splits, preprocessing, training-only augmentation, validation-only selection, held-out FIVES testing, frozen DRIVE transfer and RQ-aligned evaluation. Solid arrows denote experimental flow; dashed arrows denote literature/design relationships.

### Figure 2 — Baseline and proposed architecture

![Figure 2 — Proposed method](figures/manuscript/Fig2_Proposed_Method.svg)

[Vector PDF](figures/manuscript/Fig2_Proposed_Method.pdf) · [SVG](figures/manuscript/Fig2_Proposed_Method.svg) · [Python/Matplotlib source](figures/manuscript/Fig2_Proposed_Method.py)

B3 and P share RGB inputs (512 × 512 × 3), four encoder stages (24, 48, 96, 192 channels), a 384-channel bottleneck, 2 × 2 pooling, bilinear upsampling, 1 × 1 projections, four additive skip gates, decoder convolution blocks and a 1 × 1 sigmoid output. Amber highlights the four encoder blocks and bottleneck replaced by MS-SE. The existing attention gate and the common objective are not claimed as novel.

- Equations (1)–(3): parallel 3 × 3 / 5 × 5 convolutions, concatenation, projection, BN/ReLU and SE scaling (reduction ratio 8).
- Equations (4)–(5): retained decoder-guided additive attention and skip refinement.
- Equations (6)–(7): shared objective, mean BCE + (1 − soft Dice); flattened batch tensors with smoothing epsilon = 1e-6.

Run the two figure scripts with Python and Matplotlib (original export: Matplotlib 3.7.2). They export PDF, SVG and 600-dpi PNG schematics; they do not train or evaluate models. The PDF and SVG masters in this repository are identical to the local V41 figure masters.

## Research questions and contributions

| RQ / contribution | Focus | Evidence |
|---|---|---|
| RQ1 / C1 | Encoder-centric integration and comparative overlap | Dice, IoU, paired seed contrasts and matched-image descriptive comparisons |
| RQ2 / C2 | Structural preservation and error assessment | clDice, boundary F1, thin-centerline recall, precision, sensitivity, FP pixels, qualitative predictions |
| RQ3 / C3 | Performance–capacity characterization | Parameter counts, segmentation scores and logged epochs |
| RQ4 / C4 | Seed stability and limited frozen transfer | Three matched FIVES seeds and DRIVE training-partition evaluation |

See the [manuscript evidence map](docs/manuscript_evidence_map.md) for the links to manuscript figures and tables. The questions and focus configuration were formulated retrospectively from completed experiments.

## Manuscript notation and LaTeX preparation

P denotes the **proposed MS-SE Attention U-Net**, not a separate model. B1–B3 denote the three baseline architectures. Full model names are preferred in prose and literature tables; compact IDs in figures and numerical tables must be defined in the caption or accompanying text. The main paper reports 12 existing runs; all 15 archived runs remain available.

The target journal is [SN Computer Science](https://link.springer.com/journal/42979). The local V41 manuscript uses the Springer Nature `sn-jnl` template (`pdflatex`, `sn-mathphys-num`), numbered citations, editable equations/tables, BibTeX and vector figures. The local pdfLaTeX/BibTeX build was checked successfully (21 pages); the Word version was rendered using LibreOffice (14 pages). The updated Fig. 2 is on PDF page 8 and Word page 6. This is a local documentation/artwork revision; it does not establish an online Overleaf build, editorial-portal approval, submission status or acceptance. The complete unpublished manuscript and submission correspondence are not distributed here.

## Shared protocol

FIVES: 600 official training records (595 unique hashes), 510/90 train/validation per seed with exact-byte groups disjoint; 200 official test records (199 unique hashes, one vote per hash). Deterministic preprocessing: area resize to 512×512, BGR-to-RGB conversion, float32 image normalization by 255, nearest-neighbor mask resize and binary mask threshold >127. Training only: paired horizontal/vertical flips, brightness ±0.08, contrast 0.9–1.1 and clipping to [0,1]. Validation and testing are not augmented. Adam (initial learning rate 1e-4), batch 4, maximum 120 epochs, patience 15, mean BCE + (1 − soft Dice), epsilon 1e-6. Checkpoint and threshold (0.10–0.90, step 0.05) chosen on validation only. Frozen transfer: 20 annotated DRIVE official training-partition images; no target tuning. Exact hash grouping cannot prove patient-level independence.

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

## Evidence and reproducibility

- [C1–C4 / RQ1–RQ4 evidence map](docs/manuscript_evidence_map.md)
- [All 15 historical runs and supplementary analyses](docs/supplementary_experimental_evidence.md)
- [Run-level CSV](results/run_level_metrics_15.csv), [aggregate CSV](results/model_metrics_mean_sd_ci95.csv), [per-image CSV](results/per_image_metrics_15.csv), [threshold curves](results/validation_threshold_curves.csv), [historical paired contrasts](results/paired_Dice_t_tests.csv), [main paired contrasts with Holm adjustment](results/msse_main_paired_contrasts_holm.csv)
- [Analysis notebook](EAG_UNet_Complete_Experiment_Analysis.ipynb), [requirements](requirements.txt), [data availability](DATA_AVAILABILITY.md)

## Publication artwork (Figures 7–8)

The repository has been renamed from EAG-UNet to **MS-SE-Attention-UNet**; the repository ID and history are unchanged. The historical notebook filename and experiment identifiers are retained for provenance.

- [Figure 7 — actual predictions](figures/manuscript/Fig7_MSSE_600dpi.png): 3708 × 1908 px, export 618 dpi at 6.00 in; native source detail equivalent to 309 dpi.
- [Figure 8 — archived Grad-CAM](figures/manuscript/Fig8_MSSE_600dpi.png): 3192 × 1962 px, export 619.8 dpi at 5.15 in; native source detail equivalent to 309.9 dpi.

These are deterministic crops of the higher-resolution original repository grids, excluding only the redundant full-gate model column, with fresh labels and exact 2× nearest-neighbor pixel replication. All three historical cases remain in the same order. No masks, attribution values, image detail or predictions were generated. Nominal 600+ dpi export does not create 600 dpi native detail. The original grids and hashes remain available. FIVES source: Jin et al., dataset [Figshare](https://doi.org/10.6084/m9.figshare.19688169.v1), CC BY 4.0; reuse remains subject to attribution and applicable dataset terms. For LaTeX, use the higher-resolution repository artwork at the specified widths rather than the smaller Word previews.

### Historical gallery (five configurations, including redundant full-gate control)

The archived images are unchanged. Main manuscript uses the four distinct architectures; the historical case selection is anchored to EAG seed-42 Dice quantiles (10th, 50th, 90th). Prediction panels may be subsetted for presentation only, without recalculating masks. Grad-CAM is relative attribution, not clinical validation.

**FIVES Dice**

![FIVES Dice](figures/fig01_fives_dice.png)

**Structural metrics**

![Structural metrics](figures/fig02_four_metrics.png)

**DRIVE transfer**

![DRIVE transfer](figures/fig03_drive_training_transfer.png)

**Seed variability**

![Seed variability](figures/fig04_seed_variability.png)

**Threshold sensitivity**

![Threshold sensitivity](figures/fig05_threshold_sensitivity.png)

**Image-level scores**

![Image-level scores](figures/fig06_image_level_boxplots.png)

**Predictions**

![Predictions](figures/fig07_prediction_grid.png)

**Grad-CAM**

![Grad-CAM](figures/fig08_gradcam_grid.png)

## Reproduction limits and attribution

The public CSVs support retrospective reanalysis. Full reproduction requires original FIVES data, grouped split manifests, checkpoint weights and training implementation; these are not distributed. The notebook optionally re-executes saved checkpoints, not training. Cite [FIVES](https://doi.org/10.1038/s41597-022-01564-3) and [DRIVE](https://doi.org/10.1109/TMI.2004.825627). FIVES source attribution and upstream rights remain applicable. No claim of journal acceptance is made. The public files support retrospective analysis rather than a complete end-to-end retraining package.

AI assistance was used for manuscript restructuring, documentation and deterministic schematic/plot code; authors must review all claims and artwork. No experimental values, raw outputs, or historical files were altered by this documentation update.
