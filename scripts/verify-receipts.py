#!/usr/bin/env python3
"""Verify all published task receipts against their artifact bytes."""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main():
    receipts = sorted((ROOT / "company" / "status").glob("*.json"))
    if not receipts:
        raise SystemExit("No completion receipts have been published.")
    for receipt in receipts:
        data = json.loads(receipt.read_text())
        if data["task"] != receipt.stem or data["status"] != "complete" or not data["sha256"]:
            raise SystemExit(f"Invalid completion receipt: {receipt.name}")
        for artifact, digest in data["sha256"].items():
            path = (ROOT / artifact).resolve()
            if not path.is_relative_to(ROOT) or not path.is_file():
                raise SystemExit(f"Missing repository artifact: {artifact}")
            if hashlib.sha256(path.read_bytes()).hexdigest() != digest:
                raise SystemExit(f"Checksum failed: {artifact}")
        print(f"{receipt.stem} · {len(data['sha256'])} verified")


if __name__ == "__main__":
    main()
