# FBE900 UAV Reproducibility & Replicability Project

Reproducibility and replicability workflow for De Zan et al. (2026) (*IEEE Access*, DOI: `10.1109/ACCESS.2026.3735919`).

## Quick Setup & Reruns
```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python src/test_paths.py
python src/test_stats.py
python src/leakage_audit.py