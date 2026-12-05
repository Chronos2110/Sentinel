---
trigger: always_on
---

# Ponytail Minimal-Code Principles

SENTINEL strictly enforces Ponytail's minimal-code philosophy to prevent AI-generated boilerplate, abstraction bloat, and redundant implementations.

## Mandatory Guardrails

1. **Pre-Plan Necessity & Reuse Check**:
   - Before adding any new file, class, or helper function, search `src/` and `tests/` and reuse existing utilities.
   - Do not create a new module or helper unless at least one concrete in-scope caller exists in the current approved Task Contract.
2. **Python Standard Library & Existing `.venv` Priority**:
   - Use Python stdlib (`csv`, `json`, `hashlib`, `pathlib`, `dataclasses`, `unittest`, `argparse`, `logging`) before reaching for external libraries.
   - Use only packages already installed in `.venv` (`requirements.txt`). Never add dependencies without explicit Project Owner approval.
3. **Zero Premature Abstraction**:
   - Do not introduce abstract base classes (`ABC`), `Protocol` hierarchies, factories, registries, or dependency-injection layers until **at least two** concrete implementations exist in the codebase ("Rule of Three").
   - Ban single-use pass-through wrappers, speculative configuration frameworks, and over-parameterized utility classes. Prefer plain functions and flat data structures (`dict`, `dataclass`, `NamedTuple`).
4. **Quantitative Complexity Limits**:
   - Keep functions cohesive and focused (target <= 50 lines, shallow nesting <= 3 levels); split only when logic genuinely separates distinct responsibilities.
   - Restrict code edits strictly to the `Allowed File Paths` of the approved Task Contract—zero unrequested refactoring of unrelated files.
