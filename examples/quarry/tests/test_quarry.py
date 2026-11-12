from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from quarry import reconcile  # noqa: E402


class ReconcileTests(unittest.TestCase):
    def setUp(self) -> None:
        self.input = ROOT / "data" / "input.csv"
        self.reference = ROOT / "data" / "reference.csv"

    def test_counts_and_sums(self) -> None:
        report = reconcile(self.input, self.reference)
        self.assertEqual(report["input"]["rows"], 5)
        self.assertEqual(report["input"]["unique_ids"], 4)
        self.assertEqual(report["input"]["amount_sum"], 1025.75)
        self.assertEqual(report["reference"]["rows"], 4)
        self.assertEqual(report["reference"]["amount_sum"], 820.5)

    def test_duplicates_and_missing(self) -> None:
        report = reconcile(self.input, self.reference)
        self.assertEqual(report["input"]["duplicate_ids"], ["A-4"])
        self.assertEqual(report["missing_in_reference"], ["A-4"])
        self.assertEqual(report["missing_in_input"], ["A-5"])

    def test_mismatched_amount(self) -> None:
        report = reconcile(self.input, self.reference)
        self.assertEqual(report["mismatched_amounts"], [{"id": "A-3", "input": 75.25, "reference": 70.0}])

    def test_idempotent_hash(self) -> None:
        first = reconcile(self.input, self.reference)
        second = reconcile(self.input, self.reference)
        self.assertEqual(first["report_hash"], second["report_hash"])
        self.assertEqual(len(first["report_hash"]), 64)

    def test_cli_writes_json(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "report.json"
            result = subprocess.run(
                [sys.executable, str(ROOT / "quarry.py"),
                 "--input", str(self.input),
                 "--reference", str(self.reference),
                 "--out", str(out)],
                capture_output=True, text=True,
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            payload = json.loads(out.read_text(encoding="utf-8"))
            self.assertEqual(payload["input"]["rows"], 5)
            self.assertIn("report_hash", payload)


if __name__ == "__main__":
    unittest.main()
