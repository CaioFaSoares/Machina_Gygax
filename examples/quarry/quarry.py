#!/usr/bin/env python3
"""Quarry — reconcile a procurement extract against a reference list.

Standard library only. The report is deterministic: the same inputs produce the
same `report_hash`.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
from collections import Counter
from pathlib import Path


def read_rows(path: str | Path) -> list[dict[str, str]]:
    with Path(path).open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        required = {"id", "supplier", "amount"}
        if not required.issubset(reader.fieldnames or []):
            missing = required - set(reader.fieldnames or [])
            raise ValueError(f"{path}: missing columns {sorted(missing)}")
        rows = []
        for row in reader:
            rows.append({
                "id": (row.get("id") or "").strip(),
                "supplier": (row.get("supplier") or "").strip(),
                "amount": (row.get("amount") or "").strip(),
            })
        return rows


def parse_amount(value: str) -> float:
    return round(float(value), 2)


def duplicates(rows: list[dict[str, str]]) -> list[str]:
    counts = Counter(row["id"] for row in rows)
    return sorted(key for key, count in counts.items() if count > 1)


def reconcile(input_path: str | Path, reference_path: str | Path) -> dict:
    input_rows = read_rows(input_path)
    reference_rows = read_rows(reference_path)

    input_by_id = {row["id"]: row for row in input_rows}
    reference_by_id = {row["id"]: row for row in reference_rows}

    mismatched = []
    for key in sorted(set(input_by_id) & set(reference_by_id)):
        left = parse_amount(input_by_id[key]["amount"])
        right = parse_amount(reference_by_id[key]["amount"])
        if abs(left - right) > 0.01:
            mismatched.append({"id": key, "input": left, "reference": right})

    report = {
        "input": {
            "path": str(input_path),
            "rows": len(input_rows),
            "unique_ids": len(input_by_id),
            "amount_sum": round(sum(parse_amount(row["amount"]) for row in input_rows), 2),
            "duplicate_ids": duplicates(input_rows),
        },
        "reference": {
            "path": str(reference_path),
            "rows": len(reference_rows),
            "unique_ids": len(reference_by_id),
            "amount_sum": round(sum(parse_amount(row["amount"]) for row in reference_rows), 2),
            "duplicate_ids": duplicates(reference_rows),
        },
        "missing_in_reference": sorted(set(input_by_id) - set(reference_by_id)),
        "missing_in_input": sorted(set(reference_by_id) - set(input_by_id)),
        "mismatched_amounts": mismatched,
    }
    body = json.dumps(report, sort_keys=True, separators=(",", ":")).encode("utf-8")
    report["report_hash"] = hashlib.sha256(body).hexdigest()
    return report


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Reconcile a procurement extract against a reference list.")
    parser.add_argument("--input", required=True)
    parser.add_argument("--reference", required=True)
    parser.add_argument("--out", help="write the JSON report here")
    parser.add_argument("--fail-on-mismatch", action="store_true", help="exit 1 if any mismatch is found")
    args = parser.parse_args(argv)

    report = reconcile(args.input, args.reference)
    text = json.dumps(report, indent=2, sort_keys=True) + "\n"
    if args.out:
        Path(args.out).write_text(text, encoding="utf-8")
    else:
        print(text, end="")

    has_mismatch = bool(
        report["missing_in_reference"]
        or report["missing_in_input"]
        or report["mismatched_amounts"]
        or report["input"]["duplicate_ids"]
        or report["reference"]["duplicate_ids"]
    )
    if args.fail_on_mismatch and has_mismatch:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
