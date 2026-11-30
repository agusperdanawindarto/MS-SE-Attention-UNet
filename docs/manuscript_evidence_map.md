# Manuscript evidence map

**Working title:** Revisiting Attention-Gated and Multiscale Feature Fusion for Retinal Vessel Segmentation: A Controlled Multi-Seed Evaluation

This is a retrospective, evidence-driven revision of the existing 15-run comparison, not a new experiment, trained architecture, or accepted publication. No raw data or checkpoint binaries were added or modified. The historical repository and model identifiers remain stable.

## Research questions and existing evidence

| RQ | Manuscript evidence | Repository source |
|---|---|---|
| RQ1: Overlap and paired uncertainty | Tables 3–4; Fig. 4 | [Run-level scores](../results/run_level_metrics_15.csv), [aggregate metrics](../results/model_metrics_mean_sd_ci95.csv), [paired contrasts](../results/paired_Dice_t_tests.csv) |
| RQ2: MS-SE overlap and structural preservation | Table 3; Fig. 5 | [Aggregate metrics](../results/model_metrics_mean_sd_ci95.csv), [per-image scores](../results/per_image_metrics_15.csv), [structural metric gallery](../figures/fig02_four_metrics.png) |
| RQ3: Model size and stopping behavior | Table 5 | [Run-level scores, parameter counts and epochs](../results/run_level_metrics_15.csv) |
| RQ4: Seed stability and limited frozen transfer | Table 6; Fig. 6 | [Run-level scores](../results/run_level_metrics_15.csv), [seed variability](../figures/fig04_seed_variability.png), [DRIVE transfer](../figures/fig03_drive_training_transfer.png) |
| Qualitative context | Figs. 7–8 | [Prediction grid](../figures/fig07_prediction_grid.png), [Grad-CAM](../figures/fig08_gradcam_grid.png), [case selection](../results/qualitative_case_selection.csv), [attribution manifest](../results/gradcam_attribution_manifest.csv) |
| Architecture and model selection | Figs. 1–3; Table 2 | [Analysis notebook](../EAG_UNet_Complete_Experiment_Analysis.ipynb), [threshold curves](../results/validation_threshold_curves.csv) |

## Additional archived evidence

The revised main manuscript Section 4.6 and Table 7 summarize precision, sensitivity, false-positive pixel counts and DRIVE clDice (mean ± sample SD), direct focus-versus-four-comparator Dice differences, and the archived metric/threshold consistency check. Section 4.7 discusses limitations.

[Supplementary experimental evidence](supplementary_experimental_evidence.md) includes precision, sensitivity, FP pixel counts, DRIVE clDice, all 15 seed-level scores and selected thresholds, descriptive per-image quartiles, and the focus-versus-four-comparator differences. The complete [validation sensitivity figure](../figures/fig05_threshold_sensitivity.png) and [image-level boxplot](../figures/fig06_image_level_boxplots.png) complement the main manuscript rather than represent extra training runs. Main manuscript figures 1–2 are revised literature-grounded schematics; the archived gallery is a separate sequence and does not contain those two revised schematics.

## Interpretation constraints

- The notebook's `build_eag_unet(gate_mode="full")` and `build_attention_unet_standard` use the same convolutional encoder, four additive gates and decoder. The negative-control contrast does not demonstrate superiority or statistical equivalence.
- MS-SE changes the encoder/bottleneck to parallel 3×3 and 5×5 convolution, projection, normalization, ReLU and SE (ratio 8), retaining the gated decoder. Its higher observed scores cannot identify an isolated component effect. Recorded parameter counts are not latency, FPS, FLOPs or peak memory.
- The paired t intervals and p-values use three matched seed pairs (two degrees of freedom), without adjustment for multiple comparisons. Seed-specific train/validation partitions also vary.
- FIVES exact byte-hash disjointness does not establish patient-level or near-duplicate independence. DRIVE uses the 20 official training images, not the official test benchmark.
- Qualitative cases 71_d, 115_g and 69_d were selected from EAG seed-42 Dice at the 10th, 50th and 90th percentiles; these examples are not representative failure frequencies. Attribution is not clinical explainability.
- Public artifacts allow reanalysis of archived metrics; full training reproduction and checkpoint-level re-execution require additional local artifacts. No claim of new training, inference, journal submission or acceptance is made.

The repository retains the historical experiment identifiers and the original numeric files. The manuscript figure numbers are not necessarily the same as gallery filenames.
