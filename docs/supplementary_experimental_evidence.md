# Supplementary experimental evidence — controlled multi-seed evaluation

Reanalysis of existing public CSVs only; no training, inference or new benchmark. The MS-SE Attention U-Net is the focus configuration, not a claimed novel architecture. EAG-UNet is the historical matched-control identifier. All numbers use the archived protocol.

## S1. Complete FIVES metric means

| Model | Dice ± SD | IoU | clDice | Boundary F1 (2 px) | Thin-centerline recall (2 px) | Precision | Sensitivity |
|---|---:|---:|---:|---:|---:|---:|---:|
| U-Net | 0.847105 ± 0.000890 | 0.742618 | 0.870563 | 0.933727 | 0.853138 | 0.863762 | 0.838846 |
| ResUNet | 0.848770 ± 0.004859 | 0.744767 | 0.872108 | 0.936042 | 0.859118 | 0.858895 | 0.846596 |
| Attention U-Net | 0.849395 ± 0.003266 | 0.746055 | 0.872888 | 0.934985 | 0.858963 | 0.862342 | 0.844611 |
| EAG-UNet | 0.849967 ± 0.003254 | 0.746846 | 0.872827 | 0.934844 | 0.856014 | 0.863412 | 0.844650 |
| MS-SE Attention U-Net | 0.888042 ± 0.004624 | 0.807635 | 0.893107 | 0.940041 | 0.867190 | 0.913081 | 0.870312 |

Full sample SDs and t-based 95% confidence-interval half-widths for each metric are in [aggregate CSV](../results/model_metrics_mean_sd_ci95.csv).

## S2. Additional error, transfer and threshold measures

| Model | Mean FP pixels ± SD | DRIVE clDice ± SD | Validation thresholds (42 / 123 / 2025) |
|---|---:|---:|---|
| U-Net | 2392.12 ± 15.88 | 0.775054 ± 0.007162 | 0.45 / 0.40 / 0.45 |
| ResUNet | 2541.42 ± 127.38 | 0.778497 ± 0.002457 | 0.40 / 0.45 / 0.40 |
| Attention U-Net | 2436.12 ± 96.24 | 0.778587 ± 0.005008 | 0.40 / 0.40 / 0.40 |
| EAG-UNet | 2407.72 ± 46.37 | 0.776611 ± 0.006843 | 0.45 / 0.45 / 0.35 |
| MS-SE Attention U-Net | 1382.94 ± 142.96 | 0.790636 ± 0.005955 | 0.55 / 0.45 / 0.45 |

FP count is averaged over the 199 unique input contents per seed, then summarized across three seeds; it is not a false-positive rate. DRIVE clDice is a limited frozen transfer result from 20 annotated official training-partition images per run, not the official DRIVE test benchmark. Thresholds were selected on validation only. Full curves: [CSV](../results/validation_threshold_curves.csv) and [gallery figure](../figures/fig05_threshold_sensitivity.png).

## S3. Complete run inventory

| Configuration | Seed | FIVES Dice | DRIVE Dice | Threshold | Epochs |
|---|---:|---:|---:|---:|---:|
| U-Net | 42 | 0.846098 | 0.759509 | 0.45 | 104 |
| U-Net | 123 | 0.847433 | 0.755064 | 0.40 | 76 |
| U-Net | 2025 | 0.847786 | 0.763103 | 0.45 | 71 |
| ResUNet | 42 | 0.843648 | 0.760771 | 0.40 | 75 |
| ResUNet | 123 | 0.853315 | 0.764577 | 0.45 | 75 |
| ResUNet | 2025 | 0.849347 | 0.763894 | 0.40 | 71 |
| Attention U-Net | 42 | 0.845813 | 0.757403 | 0.40 | 93 |
| Attention U-Net | 123 | 0.850164 | 0.758693 | 0.40 | 71 |
| Attention U-Net | 2025 | 0.852207 | 0.763595 | 0.40 | 87 |
| EAG-UNet | 42 | 0.846253 | 0.753992 | 0.45 | 93 |
| EAG-UNet | 123 | 0.852315 | 0.759911 | 0.45 | 75 |
| EAG-UNet | 2025 | 0.851332 | 0.765479 | 0.35 | 72 |
| MS-SE Attention U-Net | 42 | 0.891672 | 0.770071 | 0.55 | 120 |
| MS-SE Attention U-Net | 123 | 0.889618 | 0.770970 | 0.45 | 120 |
| MS-SE Attention U-Net | 2025 | 0.882836 | 0.758014 | 0.45 | 120 |

The [source CSV](../results/run_level_metrics_15.csv) contains all individual metrics, thresholds, epochs, recorded parameter counts and checkpoint byte counts. Checkpoint bytes do not establish runtime efficiency.

## S4. Direct focus-versus-baseline comparisons

| Comparator | Δ FIVES Dice (percentage points) | Δ DRIVE Dice (percentage points) | Δ recorded parameters |
|---|---:|---:|---:|
| U-Net | 4.094 | 0.713 | 1172101 |
| ResUNet | 3.927 | 0.327 | 1070389 |
| Attention U-Net | 3.865 | 0.645 | 1122597 |
| EAG-UNet | 3.808 | 0.656 | 1122597 |

Differences are descriptive; paired p-values are only those reported in the archived [paired contrasts CSV](../results/paired_Dice_t_tests.csv). No new hypothesis test or component-wise causal claim is made.

## S5. Image-level distribution

| Model | P25 | Median | P75 |
|---|---:|---:|---:|
| U-Net | 0.835360 | 0.871635 | 0.889213 |
| ResUNet | 0.836131 | 0.870566 | 0.888787 |
| Attention U-Net | 0.837847 | 0.872023 | 0.891846 |
| EAG-UNet | 0.839165 | 0.873534 | 0.891025 |
| MS-SE Attention U-Net | 0.872314 | 0.913042 | 0.935622 |

These descriptive quartiles pool 199 hash-grouped image scores per seed (597 image-seed observations per model). Images repeat across seeds; these are not independent subjects or inferential sample sizes. [Original image-level CSV](../results/per_image_metrics_15.csv); [archived boxplot](../figures/fig06_image_level_boxplots.png). The quartiles use linear interpolation and may differ from plots using annotation-level grouping.

## S6. Archive consistency check

- 15 distinct model/seed records; 3,000 annotation-level FIVES metric rows; 2,985 hash-grouped image-seed-model contributions; 255 validation-threshold rows.
- Each model/seed group contains 200 annotation records, 199 unique hashes and 17 threshold candidates: verified.
- All eight hash-grouped FIVES metric means recomputed from archived per-image CSV; maximum absolute discrepancy from the run-level CSV: 9.992e-16 (including FP pixel means).
- Validation-selected threshold mismatch against archived maximum validation Dice: 0/15.
- Public CSV consistency is not independent verification of raw image bytes, train/test split manifests, or checkpoint execution.

## S7. Qualitative results

[Prediction grid](../figures/fig07_prediction_grid.png) and [Grad-CAM grid](../figures/fig08_gradcam_grid.png) use archived seed-42 results for three EAG-selected cases and all five models. [Case selection](../results/qualitative_case_selection.csv) and [attribution manifest](../results/gradcam_attribution_manifest.csv) provide provenance. These are qualitative illustrations, not a clinical validation or an estimate of failure frequencies.
