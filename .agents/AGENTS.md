# SENTINEL — Project Agent Instructions

SENTINEL is a research-oriented cryptocurrency transaction fraud detection and graph machine learning system investigating potentially illicit Bitcoin transactions using the **Elliptic++** dataset.

## Research Roadmap (Progressive Stages)

1. Exploratory Data Analysis (EDA)
2. Classical Machine Learning Baselines
3. Imbalanced Classification
4. Anomaly Detection
5. Graph Analytics
6. Graph Neural Networks (GNNs)
7. Temporal Evaluation
8. Model Explainability

> **Governance Gate**: Every task follows `PLAN -> PLAN REVIEW -> OWNER APPROVAL -> TASK ASSIGNMENT -> IMPLEMENTATION -> INDEPENDENT REVIEW -> AUTOMATED TESTS -> OWNER APPROVAL -> MERGE`. Do not begin EDA, feature engineering, or model training without explicit Project Owner approval.

## Repository Structure

- `.agents/` — Antigravity customization root (`AGENTS.md`, `agents/`, `rules/`, `skills/`, `hooks.json`, `hooks/`)
- `.planning/templates/` — Governance templates (`TASK_CONTRACT_TEMPLATE.md`, `REVIEW_GATE_CHECKLIST.md`)
- `data/` — Dataset storage (git-ignored). Raw Elliptic++ files live read-only under `data/Transactions Dataset/`:
  - `txs_features.csv`
  - `txs_classes.csv`
  - `txs_edgelist.csv`
- `notebooks/` — Interactive EDA and visualization notebooks (must import reusable logic from `src/`)
- `src/` — Modular, tested Python source code for data loading, preprocessing, graph construction, modeling, evaluation, and explainability
- `tests/` — Automated unit and integration tests (Python stdlib `unittest` works with current `.venv`)
- `models/` — Serialized model artifacts and run metadata (binaries git-ignored)
- `reports/` — Reproducible evaluation summaries, audit logs, and explanation artifacts

## Environment & Tooling

- Use the existing project virtual environment: `.venv\Scripts\python.exe` (Windows).
- Do not replace, upgrade, or install Python packages unless explicitly approved by the Project Owner.
- Preserve the original raw files under `data/Transactions Dataset/` unmodified (enforced by `.agents/hooks.json`).
- Never commit large raw datasets to Git.
- The Elliptic++ authors' prebuilt notebooks may be consulted only as external reference material—never copy or use them as SENTINEL's implementation.

## Specialized Agents (`.agents/agents/`)

- `planner` — Converts requirements into atomic task contracts under `.planning/` with pre-plan reuse inventories; no implementation code.
- `plan-reviewer` — Adversarial read-only reviewer of proposed plans (`APPROVED`, `CHANGES_REQUESTED`, `REJECTED`).
- `execution-orchestrator` — Assigns approved contracts, polices file scopes, and tracks dependencies; orchestrates only.
- `data-engineer` — Ingestion, schema validation, temporal splitting, and leakage-free preprocessing; strict read-only on raw `data/`.
- `ml-engineer` — Feature engineering, classical/imbalanced ML, anomaly detection, evaluation, and explainability on downstream artifacts only.
- `graph-engineer` — Transaction graph representations, causal topological features, and GNN pipelines.
- `research-analyst` — Literature verification and methodological validation with mandatory citations (retains `search_web`).
- `independent-reviewer` — Blind, read-only code quality, Ponytail minimalism, security, and test-coverage reviewer (`file:line` citations required).
- `scientific-auditor` — Read-only auditor of experimental design, temporal/graph leakage, baseline fairness, and metric integrity.

## Persistent Rules (`.agents/rules/`)

All rules in `.agents/rules/` are `always_on` and enforce:
1. `ponytail-minimal-code.md` — Necessity checks, stdlib/existing-`.venv` priority, zero premature abstractions
2. `data-leakage-prevention.md` — Temporal and graph isolation, fold-scoped fitting
3. `reproducibility.md` — Seed control, environment logging, immutable raw data
4. `testing-requirements.md` — Mandatory tests for `src/` and honest execution reporting
5. `modular-architecture.md` — Separation of `src/` vs `notebooks/`, no code duplication
6. `documentation-and-explanations.md` — Docstrings, decision logs, grounded explainability
7. `no-fabricated-metrics.md` — Strict zero-fabrication policy for metrics, sizes, and outputs
