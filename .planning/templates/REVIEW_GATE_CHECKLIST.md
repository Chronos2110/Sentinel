# Review Gate Checklist — SENTINEL

Use this dual rubric at `INDEPENDENT REVIEW` (`independent-reviewer`) and `SCIENTIFIC AUDIT` (`scientific-auditor`). Both reviewers operate strictly read-only and must cite exact `file:line` paths and verbatim command outputs.

---

## Part A: Independent Code Review (`independent-reviewer`)

**Verdict Options**: `REVIEW_STATUS: APPROVED` | `REVIEW_STATUS: CHANGES_REQUESTED`

### 1. Contract & File-Scope Compliance
- [ ] Modified/added files match the approved Task Contract's `Allowed File Paths` exactly.
- [ ] No edits or writes target `data/Transactions Dataset/` or raw `data/` files.
- [ ] No unapproved changes to `requirements.txt` or `.venv`.

### 2. Ponytail Minimalism & Code Quality
- [ ] **Necessity**: Every new file, class, and function has a concrete caller in scope.
- [ ] **Reuse**: No reimplementation of existing `src/` helpers or Python stdlib features (`csv`, `json`, `pathlib`, `hashlib`, `dataclasses`, `unittest`).
- [ ] **Zero Premature Abstraction**: No single-implementation ABCs/interfaces, pass-through wrappers, speculative factories, or config frameworks.
- [ ] **Clean Separation**: Reusable logic lives in `src/`, not trapped in `notebooks/`; I/O is separated from pure transforms.
- [ ] **Documentation**: Concise docstrings on all public modules, classes, and functions; inline comments explain *why*, not *what*.

### 3. Security & Robustness
- [ ] No hardcoded secrets, credentials, or unsafe deserialization (`pickle`/`eval` on untrusted inputs without safeguards).
- [ ] Explicit error handling on missing files, malformed schemas, empty inputs, or boundary conditions—no silent masking.

### 4. Automated Test Verification
- [ ] Unit tests exist in `tests/` using deterministic synthetic fixtures (no raw-data mutation).
- [ ] `.\.venv\Scripts\python.exe -m unittest discover -s tests -v` executed after final edit with **0 failures** and **0 unexpected skips**.
- [ ] Exact pass/fail/skip counts quoted verbatim in review output.

---

## Part B: Scientific Audit (`scientific-auditor`)

**Verdict Options**: `AUDIT_STATUS: PASSED` | `AUDIT_STATUS: FAILED`

### 1. Temporal & Graph Leakage Prevention
- [ ] Temporal splits strictly enforce `max(train_time) < min(val_time) <= max(val_time) < min(test_time)` (or causal expanding/rolling windows).
- [ ] Zero `txId` overlap across train, validation, and test partitions verified by assertion/test.
- [ ] Scalers, imputers, encoders, feature selectors, resamplers, and threshold selection fit **only** on training splits.
- [ ] Graph features and GNN message passing isolate future edges (`> t`) and never consume validation/test labels.

### 2. Experimental Design & Baseline Fairness
- [ ] Baselines and candidate models evaluated on identical temporal splits, feature contracts, and random seeds.
- [ ] Imbalance-appropriate metrics reported (e.g., PR-AUC, precision/recall at explicit operating thresholds, F1, ROC-AUC).
- [ ] Decision thresholds selected on validation data only—never tuned on test data.
- [ ] Original implementation verified (Elliptic++ authors' prebuilt notebooks not copied).

### 3. Reproducibility & Metric Integrity
- [ ] Random seeds explicitly pinned and recorded (`random`, `numpy`, `scikit-learn`, etc.).
- [ ] Exact CLI command, Python/`.venv` package versions, split boundaries, and artifact paths logged in `reports/` or run metadata.
- [ ] Every dataset count, file size, checksum, and evaluation metric matches directly observed tool/script outputs—zero fabrication or extrapolation.
- [ ] Any explainability output (feature importance, SHAP, GNN attributions) is derived directly from executed model artifacts.
