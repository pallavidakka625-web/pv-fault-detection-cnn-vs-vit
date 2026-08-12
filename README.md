# Fault Detection and Classification in Photovoltaic Solar Panels Using Deep Learning and Infrared Thermography

MSc Data Science final year project. A controlled comparison of a convolutional neural network
(ResNet-18) against a Vision Transformer (ViT-Small) for twelve-class fault classification of
infrared photovoltaic module imagery, with Grad-CAM explainability.

## Research question

Infrared thermography can survey a solar site in hours, but interpreting the resulting imagery is
still largely manual. Several photovoltaic fault signatures — activated bypass diodes, offline
modules — are defined by the thermal state of the module as a whole rather than by any single
localised feature. The hypothesis was that a Vision Transformer's global self-attention would
therefore outperform a convolutional network on this task.

**It did not.** The hypothesis was not supported, and that negative result is the project's main
finding.

## Results

Held-out test set of 3,000 images, never seen during training or model selection.

| Model | Test accuracy | Macro-F1 | Trainable params | Inference (ms/img) |
|---|---|---|---|---|
| ResNet-18 (CNN) | **0.611** | **0.578** | 11.2 M | 4.72 |
| ViT-Small | 0.575 | 0.537 | 21.7 M | 10.23 |
| Majority-class baseline | 0.500 | 0.056 | — | — |

The CNN wins on both metrics with half the parameters and roughly twice the speed. McNemar's paired
test gives χ² = 14.91, p = 0.0001, so the difference is statistically significant — though from a
single training seed, which is the project's principal methodological limitation.

Collapsing the task to binary healthy-versus-faulty detection is far stronger:

| Metric | ResNet-18 | ViT-Small |
|---|---|---|
| Accuracy | 0.743 | 0.719 |
| Fault recall | 0.988 | 0.987 |
| Missed faults | 18 / 1500 | 19 / 1500 |
| False alarms | 753 | 824 |

Most twelve-class error is therefore confusion *between* fault types, not failure to detect that a
fault is present.

The most likely explanation for the transformer's underperformance is the dataset's native
resolution of **24 × 40 pixels**. Each 16 × 16 patch the transformer attends over corresponds to
roughly 1.7 × 2.9 pixels of genuinely measured data; the rest is interpolation. The convolutional
network's stronger local inductive bias is better matched to that regime.

## Dataset

[InfraredSolarModules](https://github.com/RaptorMaps/InfraredSolarModules) (Millendorf, Obropta &
Vadhavkar, ICLR 2020 Workshop on AI for Earth Sciences) — 20,000 infrared images, 12 classes,
24 × 40 px, 57:1 imbalance between the largest and smallest class. The notebook clones it directly,
so no manual data preparation is needed.

## Repository contents

| Path | Description |
|---|---|
| `PV_Fault_Detection_CNN_vs_ViT.ipynb` | The complete implementation, with all cell outputs preserved |
| `report_build/build_report.py` | Injects the report body into the university .docx template |
| `report_build/report_content.py` | All report prose, tables and figure placements |
| `report_build/figures/` | Figures extracted from the executed notebook |
| `report_build/PV_Fault_Detection_MSc_Project_Report.docx` | The generated report |

## Running the notebook

Open in Google Colab with a GPU runtime and run all cells. Dependencies (`timm`, `grad-cam`,
`torchmetrics`, `statsmodels`) install in-notebook; the dataset downloads automatically.

> **Note:** the committed notebook already contains the executed outputs that the report cites.
> Re-running it will produce slightly different numbers, since full bit-level determinism is not
> enforced (cuDNN kernel selection is non-deterministic). The seed is fixed at 42, so results
> reproduce closely but not exactly.

Environment used for the reported results: Python 3.12.13, PyTorch 2.11.0+cu128, timm 1.0.28,
scikit-learn 1.6.1, NumPy 2.0.2, pandas 2.2.2, NVIDIA Tesla T4.

## Rebuilding the report

```bash
cd report_build
python build_report.py
```

Requires `pillow` and the university template `MSc Project Report Template.docx` in the same
directory. The template itself is not redistributed here.

## Scope note

The original project brief referred to a multi-modal dataset pairing thermal imagery with
current-voltage curve measurements. That dataset could not be verified to exist in any
bibliographic record, so the multi-modal component was removed from scope and the project was
re-scoped around a verifiable public benchmark. This is documented in the report.

## References

Key references for the work are listed in full in the report. The central ones are Millendorf et
al. (2020) for the dataset, He et al. (2016) for ResNet, Dosovitskiy et al. (2021) for the Vision
Transformer, and Selvaraju et al. (2017) for Grad-CAM.
