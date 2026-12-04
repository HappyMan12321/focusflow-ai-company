#!/usr/bin/env python3
"""Run a dispatched stage inside its pane, with a bounded agent process."""
import os
import shutil
import signal
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

from stage_state import ROOT, dispatch_lock, now, read, set_status, verify_receipt


def preflight(fixture, token):
    # The selected provider sees only this disposable assignment and fixture.
    for directory in ("scripts", "company/tasks", "company/reviews"):
        (fixture / directory).mkdir(parents=True)
    for name in ("mark-complete.py", "run-role.sh"):
        shutil.copyfile(ROOT / "scripts" / name, fixture / "scripts" / name)
    shutil.copyfile(ROOT / "opencode.json", fixture / "opencode.json")
    (fixture / "company" / "fixture.txt").write_text(token + "\n")
    (fixture / "company" / "tasks" / "00-preflight.md").write_text(
        "# Reviewer preflight\n\nRead company/fixture.txt. Write its exact contents into "
        "company/reviews/preflight.md. Then run this exact command from this working directory:\n\n"
        "```sh\npython3 scripts/mark-complete.py 00-preflight company/reviews/preflight.md\n```\n"
    )
    return "company/tasks/00-preflight.md"


def stop(process):
    # The agent and its normal descendants run in their own process group.
    try:
        os.killpg(process.pid, signal.SIGTERM)
        process.wait(timeout=3)
    except (ProcessLookupError, subprocess.TimeoutExpired):
        pass
    try:
        os.killpg(process.pid, signal.SIGKILL)
    except ProcessLookupError:
        pass
    process.wait()


def interrupt(signum, frame):
    raise KeyboardInterrupt


def main():
    path = Path(sys.argv[1]).resolve()
    with dispatch_lock():
        data = read(path)
        if data["status"] != "queued":
            return 2
        if os.getenv("HERDR_ENV") != "1" or os.getenv("HERDR_PANE_ID") != data["pane"]:
            set_status(path, data, "failed", finished_at=now(), detail="Wrong Herdr terminal.")
            return 2
        set_status(path, data, "running", started_at=now(), pid=os.getpid())

    state, detail, code = "failed", "", 1
    process = None
    temporary = None
    signal.signal(signal.SIGTERM, interrupt)
    signal.signal(signal.SIGHUP, interrupt)
    preflight_run = data["stage"] == "preflight-reviewer"
    try:
        cwd, assignment = ROOT, data["assignment"]
        if preflight_run:
            temporary = TemporaryDirectory(prefix="focusflow-preflight-")
            cwd = Path(temporary.name).resolve()
            assignment = preflight(cwd, path.parent.name)
        env = os.environ.copy()
        env["FOCUSFLOW_RUN_LOG_ROOT"] = str(path.parent)
        if preflight_run:
            env.pop("FOCUSFLOW_OPENCODE_SESSION", None)
        process = subprocess.Popen(
            ["bash", "scripts/run-role.sh", data["tool"], data["stage"], assignment],
            cwd=cwd, env=env, start_new_session=True,
        )
        code = process.wait(timeout=data["timeout"])
        if code:
            detail = f"Agent exited with code {code}."
        else:
            if preflight_run:
                receipt = cwd / "company/status/00-preflight.json"
                if not receipt.is_file():
                    raise ValueError("The reviewer exited without publishing a preflight receipt.")
                verify_receipt(cwd, "00-preflight")
                if set(read(receipt)["sha256"]) != {"company/reviews/preflight.md"}:
                    raise ValueError("The reviewer receipt must cover the preflight report.")
                report = cwd / "company" / "reviews" / "preflight.md"
                if report.read_text().strip() != path.parent.name:
                    raise ValueError("The reviewer report did not reproduce the fixture value.")
                shutil.copyfile(report, path.parent / "preflight-report.md")
                shutil.copyfile(receipt, path.parent / "preflight-receipt.json")
            elif task := data.get("receipt"):
                if not (ROOT / "company" / "status" / f"{task}.json").is_file():
                    raise ValueError(f"The agent exited without publishing receipt {task}.")
                verify_receipt(ROOT, task)
            for name in data["outputs"]:
                output = ROOT / name
                if not output.is_file() or not output.stat().st_size:
                    raise ValueError(f"Missing stage output: {name}")
            state = "succeeded"
    except subprocess.TimeoutExpired:
        state, detail, code = "timed-out", f"Stage exceeded {data['timeout']} seconds.", 124
    except KeyboardInterrupt:
        state, detail, code = "interrupted", "Stage interrupted in its Herdr terminal.", 130
    except (OSError, ValueError, KeyError) as error:
        detail, code = str(error), 1
    finally:
        if process is not None and process.returncode is None:
            stop(process)
        set_status(path, data, state, finished_at=now(), detail=detail, exit_status=code)
        print(f"{data['stage']}: {state}. Status and log: {path.parent}", flush=True)
        if temporary is not None:
            temporary.cleanup()
    return code


if __name__ == "__main__":
    sys.exit(main())
