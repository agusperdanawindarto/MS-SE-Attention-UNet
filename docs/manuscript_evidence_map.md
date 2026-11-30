# Manuscript evidence map — MS-SE Attention U-Net

**Working title:** Multiscale Squeeze-and-Excitation Attention U-Net for Retinal Vessel Segmentation: A Controlled Multi-Seed Evaluation

**Model notation:** B1 = U-Net; B2 = ResUNet; B3 = Attention U-Net (primary baseline); P = MS-SE Attention U-Net (**Proposed Model**). The proposed model is the retrospectively selected integrated configuration, not a new operator or a prospective hypothesis. Use the full name in literature comparisons and define P explicitly in figure/table captions.

| Contribution and RQ | Evidence | Main manuscript placement |
|---|---|---|
| C1/RQ1 — encoder-centric integration and overlap | Model builders; FIVES Dice, IoU; paired contrasts from the 12 existing main runs | Figs. 1–2, Tables 1–3, Fig. 4 |
| C2/RQ2 — structural preservation and error | clDice, boundary F1, thin recall, precision, sensitivity, FP counts; original qualitative predictions | Tables 3–4, Figs. 5, 7–8 |
| C3/RQ3 — capacity and stopping | Parameter counts and epochs, no runtime claim | Table 5 |
| C4/RQ4 — stability and transfer | Three seed-level FIVES scores and frozen DRIVE training partition results | Fig. 6, Table 6 |

[All run records](../results/run_level_metrics_15.csv), [aggregate metrics](../results/model_metrics_mean_sd_ci95.csv), [supplementary evidence](supplementary_experimental_evidence.md). Main selection is retrospective: 12 main runs and 3 historical EAG full-gate runs; the latter are retained, have the same architecture as standard Attention U-Net, and are not treated as an independent architecture. Historical paired EAG–Attention Dice difference 0.000572, p=0.5807; no superiority or equivalence conclusion. The historical qualitative cases are retained transparently. No ablation, runtime, or new training is claimed. MSMA Net and MCSE-U-Net are literature-only comparators.

| Comparison | Δ Dice | 95% paired t interval (unadjusted) | unadjusted p | Holm p |
|---|---:|---:|---:|---:|
| MS-SE − U-Net | 0.040937 | [0.027592, 0.054282] | 0.0057 | 0.0171 |
| MS-SE − ResUNet | 0.039272 | [0.020120, 0.058424] | 0.0126 | 0.0252 |
| MS-SE − Attention U-Net | 0.038648 | [0.019651, 0.057644] | 0.0128 | 0.0252 |

The Holm adjustment covers only the three selected main overlap contrasts. Three paired seeds (df = 2), unadjusted confidence intervals, and retrospective model selection limit inference; the results remain exploratory, not confirmatory. No new training or inference.

[Holm-adjusted main contrasts](../results/msse_main_paired_contrasts_holm.csv).

## Additional matched-image evidence and artwork

| Baseline | P higher / 597 | Baseline higher | Median paired Dice delta |
|---|---:|---:|---:|
| U-Net | 577 (96.6%) | 20 | 0.042709 |
| ResUNet | 575 (96.3%) | 22 | 0.039872 |
| Attention U-Net | 577 (96.6%) | 20 | 0.039787 |

The main manuscript RQ1 includes all matched-image wins/losses and descriptive median differences, not independent-subject inference. [Per-seed CSV](../results/msse_matched_image_dice.csv). Figures 7–8 use archived predictions/attribution panels, cropped and relabelled; higher-resolution 600+ dpi export canvases are in [figures/manuscript](../figures/manuscript). The exported resolution does not add native image detail. No historical record has been deleted.
