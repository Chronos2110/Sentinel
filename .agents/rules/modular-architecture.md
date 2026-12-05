---
trigger: always_on
---

# Modular Architecture

SENTINEL follows a clean, layered Python codebase so research workflows remain auditable and reusable.

## Mandatory Rules

1. **Separation of `src/` and `notebooks/`**:
   - Reusable data loaders, validators, splitters, feature transformers, graph builders, models, evaluators, and explainability utilities belong in `src/`.
   - `notebooks/` are strictly for interactive EDA, visualization, and analysis narratives that import functions/classes from `src/`. Never trap core pipeline logic inside notebooks.
2. **Single-Responsibility & DRY Code**:
   - Keep functions and classes small, cohesive, and single-purpose with shallow nesting.
   - Extract shared helpers rather than duplicating data-loading, validation, or metric-computation logic across modules or scripts.
3. **Clean Boundaries**:
   - Isolate I/O (reading CSVs, saving models/reports) from pure transformations and model scoring so components remain easy to unit test.
4. **Original Implementation**:
   - Do not copy or adapt the Elliptic++ authors' prebuilt classification notebooks as SENTINEL's implementation. External notebooks may only be consulted as domain reference material.
