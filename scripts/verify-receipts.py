#!/usr/bin/env python3
"""Verify all published task receipts against their artifact bytes."""
from stage_state import ROOT, verify_receipt


def main():
    receipts = sorted((ROOT / "company" / "status").glob("*.json"))
    if not receipts:
        raise SystemExit("No completion receipts have been published.")
    for receipt in receipts:
        try:
            count = verify_receipt(ROOT, receipt.stem)
        except (OSError, ValueError, KeyError) as error:
            raise SystemExit(str(error))
        print(f"{receipt.stem} · {count} verified")


if __name__ == "__main__":
    main()
