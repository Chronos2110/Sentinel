## Task Contract Reference

- **Task Contract ID**: `<!-- e.g. P01-T01 -->`
- **Task Contract Path**: `<!-- e.g. .planning/phases/01-eda/P01-T01-PLAN.md -->`
- **Target Branch**: `phase-<NN>/<task-name>` -> `main`

---

## Summary of Changes

- <!-- Concise summary of changes strictly within Allowed File Paths -->

---

## Review Gate Verdicts (Mandatory)

### Independent Reviewer (`independent-reviewer`)
- **Verdict**: `<!-- APPROVED | CHANGES_REQUESTED | REJECTED -->`
- **Reviewer Notes / Line Citations**:
  - <!-- Attach summary or path to REVIEW.md -->

### Scientific Auditor (`scientific-auditor`)
- **Verdict**: `<!-- PASSED | FAILED | N/A (Governance/Docs Only) -->`
- **Audit Notes (Leakage / Baselines / Metrics)**:
  - <!-- Attach summary or path to audit output -->

---

## Automated Tests & Reproduction

- **Exact Test Command**:
  ```powershell
  .\.venv\Scripts\python.exe -m unittest discover -s tests -v
  ```
- **Observed Test Output**:
  ```text
  <!-- Paste exact Ran N tests / OK output here -->
  ```
- **Additional Reproduction Commands** (if applicable):
  ```powershell
  <!-- Exact CLI commands executed -->
  ```

---

## Ponytail Minimalism Self-Audit

- [ ] Pre-plan reuse inventory completed; no existing `src/` helper or Python stdlib utility was duplicated.
- [ ] Every new file, class, and function has a concrete in-scope caller in the approved Task Contract.
- [ ] Zero premature abstractions (no single-implementation ABCs, factories, or pass-through wrappers).
- [ ] Only stdlib and approved `.venv` (`requirements.txt`) dependencies are imported.
- [ ] Changes stay strictly within the Task Contract's `Allowed File Paths`; `data/` remains untouched.
- [ ] Docstrings added for all public modules/classes/functions and why-focused comments where non-obvious.
