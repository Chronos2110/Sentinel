# Task Contract: `<TASK_ID>`

**Phase**: `<NN — Phase Name>`  
**Status**: `DRAFT | PLAN_REVIEW | OWNER_APPROVED | IN_PROGRESS | IN_REVIEW | DONE | BLOCKED`  
**Assigned Agent**: `<data-engineer | ml-engineer | graph-engineer>`  
**Planner**: `planner`  
**Plan Reviewer Verdict**: `<PENDING | APPROVED | CHANGES_REQUESTED | REJECTED>`  
**Owner Sign-Off**: `<PENDING | APPROVED (Date)>`

---

## 1. Objective

<Single, concise statement of what this atomic task delivers and why it is needed now.>

---

## 2. Ponytail Necessity & Reuse Inventory

- **Existing Code Checked**: `<List src/ and tests/ files inspected prior to planning>`
- **Reused Modules / Symbols**: `<List exact existing functions/classes/stdlib modules reused>`
- **Proposed New Files / Symbols & Justification**:
  - `<path/to/file.py::symbol>` — `<Why no existing module or stdlib primitive suffices>`
- **Dependency Check**: `<Confirm stdlib + existing .venv packages only; list any package request separately>`

---

## 3. Scope Boundaries

### Allowed File Paths (Strict Write Scope)
- `src/<module>.py`
- `tests/test_<module>.py`

### Forbidden Actions
- Do NOT write, edit, move, or overwrite any file under `data/Transactions Dataset/` or raw `data/` paths.
- Do NOT modify files outside `Allowed File Paths`.
- Do NOT install, upgrade, or downgrade packages in `.venv` or `requirements.txt`.
- Do NOT copy code from Elliptic++ authors' prebuilt notebooks.
- Do NOT report unexecuted tests or estimated metrics.

---

## 4. Dependencies & Preconditions

- **Upstream Tasks**: `<None | TASK_IDs that must be DONE first>`
- **Data / Artifact Inputs**: `<Read-only input paths and expected schema/assumptions>`
- **Random Seed / Determinism**: `<Fixed seed policy if stochastic>`

---

## 5. Acceptance Criteria

1. `<Specific, testable functional requirement>`
2. `<Leakage-isolation invariant enforced (temporal / fold / graph boundary)>`
3. `<Docstrings and why-focused comments present on all public APIs>`
4. `<Ponytail check: zero premature abstractions, single-use wrappers, or duplicated helpers>`

---

## 6. Required Automated Tests (`unittest`)

- **Test File**: `tests/test_<module>.py`
- **Mandatory Cases**:
  - `<Schema / input validation edge case>`
  - `<Temporal or graph zero-leakage assertion>`
  - `<Deterministic output check under fixed seed>`
- **Required Command**: `.\.venv\Scripts\python.exe -m unittest tests.test_<module> -v`

---

## 7. Reviewer Checkpoints

1. **Plan Review Gate (`plan-reviewer`)**: Approved before Owner Sign-Off and dispatch.
2. **File-Scope Police (`execution-orchestrator`)**: `git diff --name-only` matches `Allowed File Paths`.
3. **Independent Code Review (`independent-reviewer`)**: Blind review passed with line-level citations.
4. **Scientific Audit (`scientific-auditor`)**: Leakage, baseline fairness, and metric integrity verified (mandatory for split/feature/model/eval tasks).
5. **Owner Final Approval**: Confirmed prior to merge.
