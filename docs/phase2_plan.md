# Phase 2 Pre-Registration & Plan – Replicability (DUT Anti-UAV)

**Team:** Person K & Person M (FBE900 Term Project)
**Target Paper:** De Zan et al. (2026), *Early Versus Late RGB–Infrared Fusion for Counter-UAV Detection: A Comparative Study*, *IEEE Access*, 14, 149702–149712.

## 1. Independent Dataset & Licence / FAIR Note
* **Dataset:** DUT Anti-UAV (`wangdongdut/DUT-Anti-UAV`; Zhao et al., 2022, *IEEE-TITS*) — independent public UAV detection/tracking benchmark.
* **Availability & Licence / FAIR:** Upstream README lists Google Drive and Baidu links for Detection (`train`, `val`, `test`) and Tracking (`img`, `gt`), but does not print an explicit open-source licence in the README excerpt. Treat as research-only until verified upstream; no redistribution or classified/personal data.

## 2. Domain Shift (De Zan et al. vs. DUT Anti-UAV)
* **Sensors / Modality:** Synchronized RGB + Far-Infrared (7.5–13.5 µm, FLIR XT2) in the target paper vs. primarily visible-spectrum (RGB) surveillance imagery in DUT Anti-UAV.
* **Viewpoint & Scene:** Drone-to-drone tracking in controlled daylight hours vs. ground-to-air / outdoor scenes with different clutter and lighting.
* **Fusion Impact:** RGB-only YOLOv8s can be tested directly; FIR-dependent RGT early fusion cannot run without paired thermal frames.

## 3. Hypotheses ($H_0 / H_1$) & Protocols
* **H0 (Drop too large):** Mean mAP@50 drop on DUT Anti-UAV vs. the paper's RGB reference (97.0%) is 5.0 percentage points or greater.
* **H1 (Robust enough):** Mean mAP@50 drop on DUT Anti-UAV vs. the paper's RGB reference is less than 5.0 percentage points.
* **Transfer:** Source/reference weights evaluated on DUT Anti-UAV without retraining (external validity).
* **Retrain:** Same YOLOv8s recipe trained on DUT Anti-UAV train/val splits with fixed seeds (`42, 101, 202`) and evaluated on held-out test data (generalizability).
* **Analysis & Verdict:** Mean ± SD, 95% CIs, paired *t* or Wilcoxon test where paired runs exist; verdict in `Replicated`, `Partially replicated`, or `Not replicated` (or logged as blocked/scoped under the time cap).