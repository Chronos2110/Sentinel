---
trigger: always_on
---

# Data Leakage Prevention

Cryptocurrency transaction fraud detection on Elliptic++ is both **temporal** and **graph-structured**. Preventing information leakage is mandatory across all stages.

## Mandatory Rules

1. **Temporal Isolation**:
   - Respect transaction time steps strictly. Never allow future time steps to leak into training, feature scaling, threshold selection, or validation folds.
   - All train/validation/test splits for temporal evaluation must enforce `max(train_time) < min(val_time) <= max(val_time) < min(test_time)` (or strictly causal expanding/rolling windows).
2. **Fold-Scoped Transformations**:
   - Fit scalers, imputers, encoders, dimensionality reducers, feature selectors, and class-imbalance resamplers (e.g., SMOTE, undersampling) **only on the training split/fold**, then transform validation and test splits.
3. **Graph & Neighborhood Isolation**:
   - Never compute target-encoded node features, label propagation, or neighborhood label statistics using validation or test labels.
   - For inductive or temporal graph evaluation, restrict message passing and structural feature computation (degree, centrality, ego-graph aggregates) at step `t` to nodes and edges observed up to step `t` (or the designated evaluation boundary).
4. **Entity & Identifier Integrity**:
   - Verify zero overlap of `txId`s across train, validation, and test partitions before training or evaluation.
   - Keep raw unsplit files in `data/Transactions Dataset/` strictly read-only.
