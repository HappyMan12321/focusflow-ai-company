#!/usr/bin/env python3
"""Submit a fixed stage to its role's Herdr terminal."""
import argparse
import json
import os
import shlex
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STAGES = {
    "plan": ("coordinator", "checkpoints/01-plan.md", ()),
    "research": ("researcher", "tasks/01-research.md", ()),
    "strategy": ("strategist", "tasks/02-strategy.md", ("01-research",)),
    "marketing": ("marketer", "tasks/03-marketing.md", ("02-strategy",)),
    "build": ("builder", "tasks/04-build.md", ("03-marketing",)),
    "commission-review": ("coordinator", "checkpoints/02-commission-review.md",
                          ("01-research", "02-strategy", "03-marketing", "04-build")),
    "review": ("reviewer", "tasks/05-review.md", ("04-build",)),
    "commission-revision": ("coordinator", "checkpoints/03-commission-revision.md", ("05-review",)),
    "revise": (None, "tasks/06-revision.md", ("05-review",)),
    "recheck": ("reviewer", "tasks/07-recheck.md", ("06-revision",)),
    "integrate": ("coordinator", "checkpoints/04-integrate.md", ("07-recheck",)),
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stage", choices=STAGES)
    parser.add_argument("--role", choices=("researcher", "strategist", "marketer", "builder"))
    parser.add_argument("--record", type=Path, default=ROOT / ".run" / "layout.json")
    args = parser.parse_args()
    role, assignment, receipts = STAGES[args.stage]
    if role is None:
        role = args.role
        if role is None:
            parser.error("Choose the specialist assigned in task 06 through --role.")
    assignment = Path("company") / assignment
    if not (ROOT / assignment).is_file():
        parser.error(f"Assignment is missing: {assignment}")
    for receipt in receipts:
        if not (ROOT / "company" / "status" / f"{receipt}.json").is_file():
            parser.error(f"Waiting for prerequisite: {receipt}")
    if assignment.parent.name == "tasks":
        existing = ROOT / "company" / "status" / f"{assignment.stem}.json"
        if existing.is_file():
            parser.error(f"Assignment already complete: {existing.name}")

    layout = json.loads(args.record.read_text())
    tool = "opencode" if role == "reviewer" else "codex"
    command = shlex.join(["bash", "scripts/run-role.sh", tool, args.stage, str(assignment)])
    binary = os.getenv("FOCUSFLOW_HERDR_BIN", "herdr")
    subprocess.run([binary, "--session", layout["session"], "pane", "run",
                    layout["panes"][role], command], check=True)
    print(f"{args.stage} → {role}, {tool}, {layout['panes'][role]}")


if __name__ == "__main__":
    main()
