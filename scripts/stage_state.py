"""Local attempt records shared by the dispatcher and the Herdr pane."""
import fcntl
import hashlib
import json
import os
import tempfile
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RUNS = ROOT / ".run" / "stages"
ACTIVE = {"queued", "running"}


def now():
    return datetime.now(timezone.utc).isoformat()


@contextmanager
def dispatch_lock():
    RUNS.mkdir(parents=True, exist_ok=True)
    with (RUNS / ".dispatch.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        yield


def read(path):
    return json.loads(path.read_text())


def save(path, data):
    with tempfile.NamedTemporaryFile(mode="w", dir=path.parent, delete=False) as handle:
        temporary = Path(handle.name)
        json.dump(data, handle, indent=2)
        handle.write("\n")
    try:
        os.replace(temporary, path)
    finally:
        temporary.unlink(missing_ok=True)


def attempts(stage="*"):
    paths = RUNS.glob(f"{stage}/*/state.json")
    return sorted(((path, read(path)) for path in paths), key=lambda pair: pair[1]["queued_at"])


def set_status(path, data, state, **fields):
    data.update(status=state, **fields)
    save(path, data)


def verify_receipt(root, task):
    data = read(root / "company" / "status" / f"{task}.json")
    if not isinstance(data, dict) or data.get("task") != task or data.get("status") != "complete":
        raise ValueError(f"Invalid completion receipt: {task}")
    hashes = data.get("sha256")
    if not isinstance(hashes, dict) or not hashes:
        raise ValueError(f"Missing artifact hashes in receipt: {task}")
    for artifact, digest in hashes.items():
        path = (root / artifact).resolve()
        if not path.is_relative_to(root) or not path.is_file():
            raise ValueError(f"Missing repository artifact: {artifact}")
        if hashlib.sha256(path.read_bytes()).hexdigest() != digest:
            raise ValueError(f"Checksum failed: {artifact}")
    return len(hashes)
