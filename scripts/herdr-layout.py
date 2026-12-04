#!/usr/bin/env python3
"""Set up one fresh Herdr workspace and retain the IDs needed for dispatch."""
import argparse
import json
import os
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ROLES = ("researcher", "strategist", "marketer", "builder", "reviewer")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--session", default="focusflow-studio")
    parser.add_argument("--record", type=Path, default=ROOT / ".run" / "layout.json")
    args = parser.parse_args()
    if args.record.exists():
        parser.error(f"Layout already recorded at {args.record}")

    def call(*words):
        binary = os.getenv("FOCUSFLOW_HERDR_BIN", "herdr")
        value = subprocess.check_output([binary, "--session", args.session, *words], text=True)
        return json.loads(value)["result"]

    workspace = call("workspace", "create", "--cwd", str(ROOT), "--label", "FocusFlow Launch Studio")
    identifier = workspace["workspace"]["workspace_id"]
    call("tab", "rename", workspace["tab"]["tab_id"], "Coordinator")
    panes = {"coordinator": workspace["root_pane"]["pane_id"]}
    for role in ROLES:
        tab = call("tab", "create", "--workspace", identifier, "--cwd", str(ROOT), "--label", role.title())
        panes[role] = tab["root_pane"]["pane_id"]
    record = {"session": args.session, "workspace": identifier, "panes": panes}
    args.record.parent.mkdir(parents=True, exist_ok=True)
    args.record.write_text(json.dumps(record, indent=2) + "\n")
    print(json.dumps(record, indent=2))


if __name__ == "__main__":
    main()
