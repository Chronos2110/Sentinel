---
trigger: always_on
---

# Testing Requirements

All production and pipeline code in `src/` must be verified with automated tests in `tests/`.

## Mandatory Rules

1. **Coverage Scope**:
   - Every module added to `src/` must have corresponding unit and/or integration tests in `tests/`.
   - Tests must validate data schemas, `txId` alignment, temporal split boundaries (zero leakage), deterministic behavior under fixed seeds, and metric/evaluation edge cases.
2. **Synthetic & Non-Destructive Fixtures**:
   - Unit tests should use small, fast, deterministic synthetic DataFrames/graphs so tests run quickly without mutating or requiring full raw dataset scans unless explicitly marked as integration checks.
   - Never modify files under `data/Transactions Dataset/` during testing.
3. **Test Runner Discipline**:
   - Use Python stdlib `unittest` (available in `.venv` without adding dependencies) or an approved test runner present in `.venv`.
   - Run relevant tests after every code change and report exact pass/fail/skip counts observed. Never claim tests pass without running them after the final edit.
