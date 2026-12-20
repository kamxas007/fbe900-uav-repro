# Phase 1 Summary & Verdicts (Reproducibility)

* **Target Paper:** De Zan et al. (2026), *Early Versus Late RGB-Infrared Fusion for Counter-UAV Detection: A Comparative Study*, *IEEE Access*, 14, 149702–149712.
* **Overall Phase 1 Verdict:** **Not reproducible** on the exact original Phase 1 artifacts due to missing direct public dataset/code links in the PDF (verified via `outputs/phase1_leakage_audit.json`).
* **Claim-Level Status:**
  * **C1 (Table 2 – RGT mAP@50 vs. RGB/IR):** Not reproducible (missing author dataset/weights).
  * **C2 (Table 2 – RGT mAP@50-95 & F1):** Not reproducible (missing author dataset/weights).
  * **C3/C4 (Table 4 – Early vs. Late Fusion on N=100):** Not reproducible (missing author aligned evaluation set & fusion script).
* **Honest Reporting Note:** All deviations and hardware constraints (local laptop without dedicated NVIDIA GPU; Colab T4 planned for any model runs) are logged in `docs/deviation_log.md`.