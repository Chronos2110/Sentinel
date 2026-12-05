# Contributing to SENTINEL

SENTINEL follows a strict, research-grade engineering governance workflow designed to prevent AI code bloat, data leakage, and unverified scientific claims.

---

## 1. Branch Naming & Commits

### Branch Naming Convention
Every implementation task MUST run on a dedicated branch created from `main`:

```text
phase-<NN>/<task-name>
```

Examples:
- `phase-01/eda-schema-loader`
- `phase-02/classical-logistic-baseline`
- `phase-06/inductive-graphsage-pipeline`

### Conventional Commits Standard
Use Conventional Commits for every commit:

```text
<type>(<scope>): <concise imperative summary>
```

Allowed types:
- `feat` — new data, modeling, graph, evaluation, or governance capability
- `fix` — bug, leakage, or schema defect fix
- `test` — adding or strengthening `unittest` coverage
- `docs` — documentation, governance specs, or verified reports
- `refactor` — strictly scoped simplification (no unrequested churn)
- `chore` — CI, tooling, or configuration updates

Example: `feat(governance): establish SENTINEL engineering governance and agent architecture`

---

## 2. Mandatory Governance & Review Gate Sequence

All work MUST progress sequentially through these 9 gates:

```text
PLAN
  -> PLAN REVIEW
  -> OWNER APPROVAL
  -> TASK ASSIGNMENT
  -> IMPLEMENTATION
  -> INDEPENDENT REVIEW
  -> AUTOMATED TESTS
  -> OWNER APPROVAL
  -> MERGE
```

| Gate | Actor | Required Input / Output |
| :--- | :--- | :--- |
| 1. **PLAN** | `planner` | Inspects `src/` reuse inventory; writes `.planning/` Task Contract using `.planning/templates/TASK_CONTRACT_TEMPLATE.md`. |
| 2. **PLAN REVIEW** | `plan-reviewer` | Read-only adversarial check; returns `APPROVED`, `CHANGES_REQUESTED`, or `REJECTED` with justification. |
| 3. **OWNER APPROVAL** | Project Owner | Explicit sign-off on Task Contract and scope before any code edits. |
| 4. **TASK ASSIGNMENT** | `execution-orchestrator` | Dispatches approved contract to `data-engineer`, `ml-engineer`, or `graph-engineer`. |
| 5. **IMPLEMENTATION** | Assigned Specialist | Implements minimal `src/` code + `tests/` on `phase-<NN>/<task-name>` strictly within `Allowed File Paths`. |
| 6. **INDEPENDENT REVIEW** | `independent-reviewer` & `scientific-auditor` | Read-only audit against `.planning/templates/REVIEW_GATE_CHECKLIST.md` with `file:line` citations. |
| 7. **AUTOMATED TESTS** | Local `.venv` + GitHub CI + CodeRabbit | `.\.venv\Scripts\python.exe -m unittest discover -s tests -v`, CI dataset guard & import audit, and CodeRabbit PR checks pass. |
| 8. **OWNER APPROVAL** | Project Owner | Reviews PR checklist, verdicts, and observed test/metric outputs. |
| 9. **MERGE** | Project Owner / Maintainer | Merges PR to `main` and updates `.planning/STATE.md`. |

---

## 3. Environment & Data Rules

- Use `.venv\Scripts\python.exe` for all local Python execution and tests.
- Never install or upgrade packages without explicit Project Owner approval.
- Never write, edit, move, or stage raw files under `data/Transactions Dataset/` (enforced locally by `.agents/hooks.json` and remotely by `.github/workflows/ci.yml`).

---

## 4. Required GitHub Branch Protection (Manual Setup After Push)

> [!IMPORTANT]
> Local Git configuration cannot enforce remote GitHub branch protection rules automatically. Once you add a GitHub remote and push `main`, enable **Branch protection rules** for `main` in GitHub Repository **Settings -> Branches**:
> 1. Require a pull request before merging (at least 1 approval from the Project Owner).
> 2. Require status checks to pass before merging (`Dataset Guard, Import Audit & Unit Tests` from `.github/workflows/ci.yml`).
> 3. Require conversation resolution before merging (including CodeRabbit review threads).
> 4. Restrict direct pushes and disallow force pushes on `main`.
