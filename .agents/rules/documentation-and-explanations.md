---
trigger: always_on
---

# Documentation and Explanation Requirements

Research clarity and auditability require clear code documentation and grounded explanations.

## Mandatory Rules

1. **Code Docstrings & Comments**:
   - Every public module, class, and function in `src/` must include a concise docstring documenting its purpose, inputs, outputs, and key assumptions.
   - Inline comments must explain *why* (domain semantics, temporal boundary rationale, numerical stability, or edge-case guards), not *what* the syntax does.
   - Preserve unrelated existing comments and docstrings when editing files.
2. **Decision & Experiment Logging**:
   - Document every data cleaning choice, class mapping, feature selection decision, split cutoff, and modeling trade-off in `reports/` or module docstrings.
3. **Grounded Model Explainability**:
   - Feature importance, SHAP values, anomaly scores, and GNN node/edge attributions must be derived directly from executed model artifacts and evaluated against verified domain features—never inferred heuristically without running the explainer.
