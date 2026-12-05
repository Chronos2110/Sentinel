"""PreToolUse hook blocking write/edit operations targeting raw data directories."""

import json
import os
import re
import sys
from pathlib import Path

RAW_DIR_MARKERS = (
    "data/transactions dataset",
    "data/raw",
)
RAW_FILENAMES = (
    "txs_features.csv",
    "txs_classes.csv",
    "txs_edgelist.csv",
)
MUTATING_CMD_RE = re.compile(
    r"(>>?|set-content|add-content|out-file|remove-item|move-item|rename-item|"
    r"copy-item|new-item|\brm\b|\bdel\b|\berase\b|\brmdir\b|\brd\b|\bmv\b|"
    r"\bcp\b|\btruncate\b|\battrib\b|\bsed\s+-i|\btee\b|to_csv\(|to_parquet\(|"
    r"open\([^)]*['\"][wax+])",
    re.IGNORECASE,
)


def _norm(path_str: str, cwd: str) -> str:
    p = Path(path_str)
    if not p.is_absolute() and cwd:
        p = Path(cwd) / p
    return os.path.normcase(os.path.abspath(str(p))).replace("\\", "/")


def _is_protected_write_path(target_path: str, cwd: str) -> bool:
    norm_target = _norm(target_path, cwd)
    norm_cwd = _norm(".", cwd) if cwd else ""
    data_root = f"{norm_cwd}/data" if norm_cwd else "/data"
    if norm_target == data_root or norm_target.startswith(f"{data_root}/"):
        return True
    return any(marker in norm_target for marker in RAW_DIR_MARKERS)


def _is_mutating_raw_command(command: str) -> bool:
    lowered = command.replace("\\", "/").lower()
    targets_raw = (
        any(marker in lowered for marker in RAW_DIR_MARKERS)
        or any(name in lowered for name in RAW_FILENAMES)
        or bool(re.search(r"(^|[\s'\"/])data/", lowered))
    )
    if not targets_raw:
        return False
    return bool(MUTATING_CMD_RE.search(lowered))


def main() -> int:
    try:
        payload = json.load(sys.stdin)
    except Exception:
        print(json.dumps({"decision": "deny", "reason": "Invalid PreToolUse hook payload."}))
        return 0

    tool_call = payload.get("toolCall", {})
    tool_name = tool_call.get("name", "")
    args = tool_call.get("args", {}) or {}
    cwd = payload.get("cwd", "")

    if tool_name in ("write_file", "edit_file"):
        target = args.get("Path") or args.get("path") or ""
        if not target or _is_protected_write_path(str(target), str(cwd)):
            print(
                json.dumps(
                    {
                        "decision": "deny",
                        "reason": (
                            "Blocked by protect-raw-data hook: write/edit operations "
                            "targeting data/ or raw dataset directories are prohibited."
                        ),
                    }
                )
            )
            return 0

    if tool_name == "run_command":
        cmd = args.get("CommandLine") or args.get("commandLine") or ""
        if _is_mutating_raw_command(str(cmd)):
            print(
                json.dumps(
                    {
                        "decision": "deny",
                        "reason": (
                            "Blocked by protect-raw-data hook: shell command appears to "
                            "modify or delete protected files under data/ or raw datasets."
                        ),
                    }
                )
            )
            return 0

    print(json.dumps({"decision": "allow"}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
