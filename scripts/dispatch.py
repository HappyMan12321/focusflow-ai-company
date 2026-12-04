#!/usr/bin/env python3
"""Submit a fixed stage to its role's Herdr terminal."""
import argparse
import json
import os
import shlex
import subprocess
import time
from datetime import datetime
from pathlib import Path
from uuid import uuid4

from stage_state import ACTIVE, ROOT, RUNS, attempts, dispatch_lock, now, read, save, set_status, verify_receipt

STAGES = {
    "preflight-reviewer": ("reviewer", None, ()),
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


CHECKPOINT_OUTPUTS = {
    "plan": tuple(f"company/tasks/{name}.md" for name in
                  ("01-research", "02-strategy", "03-marketing", "04-build")),
    "commission-review": ("company/tasks/05-review.md",),
    "commission-revision": ("company/tasks/06-revision.md", "company/tasks/07-recheck.md"),
    "integrate": ("company/final/launch-package.md",),
}


def herdr(layout, *args):
    binary = os.getenv("FOCUSFLOW_HERDR_BIN", "herdr")
    return subprocess.run([binary, "--session", layout["session"], *args],
                          text=True, capture_output=True, timeout=10, check=True).stdout


def check_idle(layout, pane):
    for _ in range(3):
        result = json.loads(herdr(layout, "pane", "process-info", "--pane", pane))
        info = result["result"]["process_info"]
        if all(process["pid"] == info["shell_pid"] for process in info["foreground_processes"]):
            return
        time.sleep(0.2)
    raise ValueError(f"Herdr pane {pane} is busy. Wait for its current command to finish.")


def process_exists(pid):
    try:
        os.kill(pid, 0)
    except ProcessLookupError:
        return False
    except PermissionError:
        return True
    return True


def send(args):
    role, assignment, receipts = STAGES[args.stage]
    if role is None:
        role = args.role
        if role is None:
            raise ValueError("Choose the specialist assigned in task 06 through --role.")
    task = None
    if assignment:
        assignment = Path("company") / assignment
        if not (ROOT / assignment).is_file():
            raise ValueError(f"Assignment is missing: {assignment}")
        if assignment.parent.name == "tasks":
            task = assignment.stem
    for prerequisite in receipts:
        try:
            verify_receipt(ROOT, prerequisite)
        except FileNotFoundError as error:
            raise ValueError(f"Waiting for prerequisite receipt or missing artifact: {prerequisite}") from error
    if task and (ROOT / "company" / "status" / f"{task}.json").is_file():
        verify_receipt(ROOT, task)
        raise ValueError(f"Assignment already complete: {task}")
    outputs = CHECKPOINT_OUTPUTS.get(args.stage, ())
    layout = read(args.record)
    pane = layout["panes"][role]

    with dispatch_lock():
        previous = attempts(args.stage)
        if previous:
            last = previous[-1][1]
            if last["status"] == "succeeded" and args.stage != "preflight-reviewer":
                raise ValueError("This stage already succeeded.")
            if last["status"] != "succeeded" and not args.retry:
                raise ValueError("Inspect --status and use --retry to resume this incomplete stage.")
        elif outputs and all((ROOT / name).is_file() for name in outputs) and not args.retry:
            raise ValueError("Stage outputs already exist. Inspect them before explicitly using --retry.")

        check_idle(layout, pane)
        for path, data in attempts():
            same_stage = data["stage"] == args.stage
            same_pane = data["session"] == layout["session"] and data["pane"] == pane
            if not (same_stage or same_pane) or data["status"] not in ACTIVE:
                continue
            age = (datetime.fromisoformat(now()) - datetime.fromisoformat(data["queued_at"])).total_seconds()
            live = data["status"] == "running" and process_exists(data["pid"])
            if live or age < 20 or not (args.retry and same_stage):
                raise ValueError(f"Stage {data['stage']} has an active attempt. Inspect {path}.")
            set_status(path, data, "abandoned", finished_at=now(), detail="The previous pane runner is no longer active.")

        path = RUNS / args.stage / uuid4().hex / "state.json"
        path.parent.mkdir(parents=True)
        data = {
            "stage": args.stage, "session": layout["session"], "pane": pane, "role": role,
            "tool": "opencode" if role == "reviewer" else "codex",
            "assignment": assignment.as_posix() if assignment else None,
            "receipt": task, "outputs": outputs, "timeout": args.timeout,
            "status": "queued", "queued_at": now(),
        }
        save(path, data)
        command = shlex.join(["python3", str(ROOT / "scripts/run-stage.py"), str(path)])
        try:
            herdr(layout, "pane", "run", pane, command)
        except subprocess.CalledProcessError as error:
            set_status(path, data, "failed", finished_at=now(), detail=error.stderr.strip() or str(error))
            raise
    print(f"{args.stage} queued in {pane}. Status: {path}", flush=True)
    return path


def wait_for_stage(path, timeout):
    start = time.monotonic()
    while True:
        data = read(path)
        if data["status"] not in ACTIVE:
            print(f"{data['stage']}: {data['status']}. {data.get('detail', '')}")
            return 0 if data["status"] == "succeeded" else 1
        elapsed = time.monotonic() - start
        if data["status"] == "queued" and elapsed >= 20:
            raise ValueError(f"The pane has not started the stage. Inspect {path} before retrying.")
        if elapsed >= timeout + 30:
            raise ValueError(f"Stopped waiting for a status update. Inspect {path} and its pane.")
        time.sleep(0.25)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stage", choices=STAGES)
    parser.add_argument("--role", choices=("researcher", "strategist", "marketer", "builder"))
    parser.add_argument("--record", type=Path, default=ROOT / ".run" / "layout.json")
    parser.add_argument("--timeout", type=int, default=600, help="Agent deadline in seconds (default: 600).")
    parser.add_argument("--wait", action="store_true", help="Wait for the recorded stage result.")
    parser.add_argument("--status", action="store_true", help="Show the latest local attempt.")
    parser.add_argument("--retry", action="store_true", help="Resume an incomplete stage in an idle pane.")
    args = parser.parse_args()
    if args.timeout < 1:
        parser.error("--timeout must be positive.")
    try:
        if args.status:
            history = attempts(args.stage)
            if not history:
                raise ValueError("No local attempt has been recorded.")
            path, data = history[-1]
            print(json.dumps({"record": str(path), **data}, indent=2))
            return 0
        path = send(args)
        return wait_for_stage(path, args.timeout) if args.wait else 0
    except subprocess.CalledProcessError as error:
        parser.exit(1, f"Herdr command failed: {error.stderr.strip() or error}\n")
    except (OSError, subprocess.TimeoutExpired, ValueError, KeyError) as error:
        parser.exit(1, f"{error}\n")


if __name__ == "__main__":
    raise SystemExit(main())
