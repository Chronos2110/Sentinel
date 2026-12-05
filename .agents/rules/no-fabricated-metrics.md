---
trigger: always_on
---

# No Fabricated Metrics or Results

Scientific integrity is non-negotiable. Every claim in code comments, `reports/`, or user responses must be backed by directly observed evidence.

## Mandatory Rules

1. **Zero Fabrication**:
   - Never invent, extrapolate, estimate, or fill in dataset metadata (row counts, column counts, class balances, missingness rates), file sizes, checksums, or model metrics (PR-AUC, ROC-AUC, F1, precision, recall, latency).
2. **Observed Tool Output Only**:
   - Only report metrics, schemas, file sizes, and test results directly observed in files read/written or command outputs from the current session.
   - Clearly distinguish between raw counts, filtered/sampled results, and synthetic-test results.
3. **Transparent Failure Reporting**:
   - If a download, validation check, script, or test fails or returns partial output, report the exact failure, exit code, and gaps immediately. Never silently work around a failure or mask an incomplete result.
