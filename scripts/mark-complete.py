#!/usr/bin/env python3
"""Publish an immutable completion receipt for files in the shared repository."""
import hashlib
import json
import os
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
from tempfile import NamedTemporaryFile

ROOT = Path(__file__).resolve().parents[1]


def main():
    if len(sys.argv) < 3 or not re.fullmatch(r"[0-9]{2}-[a-z-]+", sys.argv[1]):
        sys.exit("Usage: mark-complete.py NN-task output-path [output-path ...]")
    task = sys.argv[1]
    if not (ROOT / "company" / "tasks" / f"{task}.md").is_file():
        sys.exit(f"Unknown task: {task}")

    artifacts = {}
    for argument in sys.argv[2:]:
        path = (ROOT / argument).resolve()
        if not path.is_relative_to(ROOT) or not path.is_file() or not path.stat().st_size:
            sys.exit(f"Expected a nonempty repository file: {argument}")
        artifacts[path.relative_to(ROOT).as_posix()] = hashlib.sha256(path.read_bytes()).hexdigest()

    receipt = {
        "task": task,
        "status": "complete",
        "completed_at_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "pane": os.getenv("HERDR_PANE_ID"),
        "tool": os.getenv("FOCUSFLOW_TOOL"),
        "sha256": artifacts,
    }
    directory = ROOT / "company" / "status"
    directory.mkdir(exist_ok=True)
    target = directory / f"{task}.json"
    with NamedTemporaryFile(mode="w", dir=directory, delete=False, encoding="utf-8") as handle:
        temp = Path(handle.name)
        json.dump(receipt, handle, indent=2)
        handle.write("\n")
    try:
        os.link(temp, target)
    except FileExistsError:
        sys.exit(f"Completion receipt already exists: {target.relative_to(ROOT)}")
    finally:
        temp.unlink()
    print(target.relative_to(ROOT))


if __name__ == "__main__":
    main()
