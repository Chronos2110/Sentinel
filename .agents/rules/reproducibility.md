---
trigger: always_on
---

# Reproducibility

Every experiment, data artifact, and report in SENTINEL must be deterministically reproducible.

## Mandatory Rules

1. **Seed Control**:
   - Explicitly set and record random seeds for `random`, `numpy`, `scikit-learn` (`random_state`), and any deep learning / graph libraries used.
2. **Environment Discipline**:
   - Execute all project code using the existing project virtual environment (`.venv\Scripts\python.exe`).
   - Do not upgrade, downgrade, or replace dependencies in `.venv` or `requirements.txt` without explicit user approval.
   - Log exact Python and package versions alongside experimental results.
3. **Immutable Raw Data**:
   - Never modify, overwrite, or re-save over the raw CSV files under `data/Transactions Dataset/`.
   - Store any derived or preprocessed artifacts in separate clearly named subdirectories under `data/` (git-ignored) with deterministic generation scripts in `src/`.
4. **Experiment Traceability**:
   - Record the exact CLI command, git commit/state (if applicable), dataset file hashes, split boundaries, hyperparameters, and model serialization path in `reports/` or run metadata for every experiment.
