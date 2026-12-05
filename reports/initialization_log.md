# SENTINEL — Project Initialization Log

**Date**: 2026-12-05  
**Workspace**: `c:\Machine_Learning\Sentinel`  
**Python Environment**: `.venv\Scripts\python.exe`

## 1. Decisions & Architecture

1. **Antigravity Customization Root (`.agents/`)**:
   - Created `.agents/AGENTS.md` (workspace-wide project instructions, roadmap, phase gate, directory map, agent/rule index).
   - Created 4 specialized subagent definitions in `.agents/agents/` (`data-engineer.md`, `ml-engineer.md`, `graph-ml-engineer.md`, `qa-code-reviewer.md`) with explicit `subagent: true`, `mainAgent: false`, and scoped tool lists.
   - Created 6 persistent `trigger: always_on` rules in `.agents/rules/` (`data-leakage-prevention.md`, `reproducibility.md`, `testing-requirements.md`, `modular-architecture.md`, `documentation-and-explanations.md`, `no-fabricated-metrics.md`).
   - Created `.agents/skills/.gitkeep` to reserve the project skills directory.

2. **Project Directory Structure & Git Hygiene**:
   - Created `data/Transactions Dataset/`, `notebooks/`, `src/`, `tests/`, `models/`, and `reports/` (with `.gitkeep` in empty directories).
   - Created `.gitignore` excluding `data/`, `*.csv`, `*.parquet`, `*.h5`, `*.hdf5`, `.venv/`, caches, notebook checkpoints, and trained model binaries (`models/*` with `!models/.gitkeep`).
   - Preserved existing `requirements.txt`, `.venv/`, and `src/check_environment.py` without modifying or upgrading dependencies.

3. **Dataset Acquisition Strategy**:
   - Source: `https://github.com/git-disl/EllipticPlusPlus` (`Transactions Dataset/`).
   - Header inspection (`curl.exe -sIL`) confirmed the three CSVs are stored via Git LFS (`302 Found` redirecting to `https://media.githubusercontent.com/media/git-disl/EllipticPlusPlus/main/Transactions%20Dataset/<filename>`), with authoritative `Content-Length` and `ETag` (SHA-256) headers.
   - Downloaded directly via `curl.exe -fL --retry 3` following redirects to `media.githubusercontent.com` so full CSVs—not Git LFS pointer stubs—were retrieved.
   - Researcher prebuilt notebooks were not downloaded or copied.

## 2. Commands Executed

1. **Environment Verification**:
   - `.\.venv\Scripts\python.exe src\check_environment.py` → `Numpy: 2.5.5`, `Pandas: 3.1.2`, `Scikit-Learn: 1.9.1`, `Networkx: 3.7`
   - `.\.venv\Scripts\python.exe -m pip list` → Verified installed packages; `unittest` (stdlib) is available, while `pytest`, `torch`, `torch-geometric`, `xgboost`, `lightgbm`, and `shap` are not installed.
2. **Directory Creation**:
   - `New-Item -ItemType Directory -Force -Path ".agents/agents", ".agents/rules", ".agents/skills", "data/Transactions Dataset", "notebooks", "src", "tests", "models", "reports"`
3. **Dataset Header & File Download**:
   - `curl.exe -sIL "https://github.com/git-disl/EllipticPlusPlus/raw/main/Transactions%20Dataset/txs_classes.csv"`
   - `curl.exe -sIL "https://github.com/git-disl/EllipticPlusPlus/raw/main/Transactions%20Dataset/txs_features.csv"`
   - `curl.exe -sIL "https://github.com/git-disl/EllipticPlusPlus/raw/main/Transactions%20Dataset/txs_edgelist.csv"`
   - `curl.exe -fL --retry 3 -o "data/Transactions Dataset/txs_classes.csv" "https://github.com/git-disl/EllipticPlusPlus/raw/main/Transactions%20Dataset/txs_classes.csv"`
   - `curl.exe -fL --retry 3 -o "data/Transactions Dataset/txs_edgelist.csv" "https://github.com/git-disl/EllipticPlusPlus/raw/main/Transactions%20Dataset/txs_edgelist.csv"`
   - `curl.exe -fL --retry 3 -o "data/Transactions Dataset/txs_features.csv" "https://github.com/git-disl/EllipticPlusPlus/raw/main/Transactions%20Dataset/txs_features.csv"`

## 3. Observed Dataset Verification Results

| File | Bytes | Size (MiB) | SHA-256 | Matches Remote Header & ETag | LFS Pointer / HTML | Columns | Data Rows | Malformed Rows |
| --- | ---: | ---: | --- | --- | --- | ---: | ---: | ---: |
| `txs_classes.csv` | 2,361,914 | 2.25 | `013a11742969071a906878ded0319571df0657f9b7133e5c6cdb36217bf0d240` | Yes | No | 2 | 203,769 | 0 |
| `txs_edgelist.csv` | 4,470,584 | 4.26 | `a35053ba68a98e4382cae2ba65b9d9e36b23b6439e02dff084971b1b72a5156e` | Yes | No | 2 | 234,355 | 0 |
| `txs_features.csv` | 694,789,588 | 662.60 | `2db326ec8ddb68f1d810c1834e1ff62e0a8300378f0984a1e3b2ca82a439821b` | Yes | No | 184 | 203,769 | 0 |
