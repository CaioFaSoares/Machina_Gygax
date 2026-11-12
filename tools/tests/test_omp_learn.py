from __future__ import annotations

import contextlib
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path

TOOLS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(TOOLS))

import omp_learn  # noqa: E402


class LearnToolTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.learning = self.root / "learning"
        self.learning.mkdir()
        (self.learning / "README.md").write_text("# Learning\n", encoding="utf-8")
        (self.learning / "00-first.md").write_text(
            "# 00 — First\n\n## Objective\nDo a thing.\n\n## Check yourself\n1. What?\n",
            encoding="utf-8",
        )
        (self.learning / "01-second.md").write_text(
            "# 01 — Second\n\n## Objective\nDo another thing.\n",
            encoding="utf-8",
        )
        self.state = self.root / "progress.json"

    def tearDown(self):
        self.tmp.cleanup()

    def run_tool(self, *args):
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            code = omp_learn.main([
                "--learning-dir", str(self.learning),
                "--state", str(self.state),
                *args,
            ])
        return code, buf.getvalue()

    def test_path(self):
        code, out = self.run_tool("path", "--json")
        self.assertEqual(code, 0)
        payload = json.loads(out)
        self.assertEqual(len(payload), 2)
        self.assertEqual(payload[0]["number"], "00")
        self.assertFalse(payload[0]["completed"])

    def test_lesson_and_quiz(self):
        code, out = self.run_tool("lesson", "00")
        self.assertEqual(code, 0)
        self.assertIn("Do a thing.", out)
        code, out = self.run_tool("quiz", "00")
        self.assertEqual(code, 0)
        self.assertIn("What?", out)

    def test_complete_and_status(self):
        code, out = self.run_tool("complete", "00", "--json")
        self.assertEqual(code, 0)
        payload = json.loads(out)
        self.assertEqual(payload["completed"], "00")
        self.assertTrue(self.state.is_file())
        code, out = self.run_tool("status", "--json")
        self.assertEqual(code, 0)
        payload = json.loads(out)
        self.assertEqual(payload["completed"], 1)
        self.assertEqual(payload["next"], "01")

    def test_missing_lesson(self):
        code, _ = self.run_tool("lesson", "99")
        self.assertEqual(code, 1)


if __name__ == "__main__":
    unittest.main()
