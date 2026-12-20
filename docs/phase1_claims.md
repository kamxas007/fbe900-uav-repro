# Phase 1 Pre-Registration & Form B – Claim Table

**Target Paper:** De Zan, A., Tavaris, D., Foresti, G. L., & Scagnetto, I. (2026). *Early Versus Late RGB-Infrared Fusion for Counter-UAV Detection: A Comparative Study*. IEEE Access, 14, 149702–149712. https://doi.org/10.1109/ACCESS.2026.3735919

## Pre-Registration Setup
* **Planned Seeds (5 runs):** `42, 101, 202, 303, 404`
* **Success Criterion:** Reproduced if the mean across runs lies within ±1.0 percentage point of the paper's reported value (since SD/CI are not reported in the paper) and preserves the reported model ranking.
* **Missing Artifact Protocol:** Because the authors' exact Phase 1 dataset and code are not directly linked in the PDF, we cap artifact search/debugging at 6 hours, document any missing artifacts transparently, and apply the exact rubric verdict labels (`Reproduced`, `Reproduced with changes`, `Partially reproduced`, `Not reproduced`, or `Not reproducible`).

## Form B – Claim Table (Phase 1)

| Claim ID | Source (table/figure) | Metric | Reported value | Success criterion | Reproduced mean ± SD | 95% CI | Verdict |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| C1 | Table 2 (YOLOv8s, 300 epochs, 300 train / 100 val) | mAP@50 (RGT early fusion vs. RGB 97.0% & IR 89.8%) | 97.8% | Mean within ±1.0 pp of 97.8% and RGT > RGB > IR | Pending | Pending | Pending |
| C2 | Table 2 (YOLOv8s, 300 epochs, 300 train / 100 val) | mAP@50-95 & F1-Score (RGT early fusion) | 56.2% mAP@50-95; 95.2% F1 | Mean within ±1.0 pp of each metric and RGT > RGB/IR on mAP@50-95 | Pending | Pending | Pending |
| C3 | Table 4 (N = 100 aligned images, IoU = 0.5) | mAP@50, mR, mF1-score (Early-Fusion RGT vs. Late-Fusion RGB-IR) | Early: 75.7% / 83% / 77.8% vs. Late: 72% / 77% / 73.7% | Mean within ±1.0 pp of reported values and Early > Late gain holds | Pending | Pending | Pending |