from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import relay  # noqa: E402


class RelayTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.state_path = Path(self.tmp.name) / "relay.json"
        self.state = relay.load(self.state_path)

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def test_enqueue_persists(self) -> None:
        item_id = relay.enqueue(self.state, "compare two sources")
        relay.save(self.state_path, self.state)
        reloaded = relay.load(self.state_path)
        self.assertEqual(reloaded["inbox"][0]["id"], "q001")
        self.assertEqual(item_id, "q001")

    def test_step_writes_checkpoints(self) -> None:
        relay.enqueue(self.state, "compare two sources")
        item = relay.step(self.state)
        self.assertEqual(item["done"], ["collect"])
        self.assertIn("q001:collect", self.state["processed"])
        item = relay.step(self.state)
        self.assertEqual(item["done"], ["collect", "synthesize"])
        self.assertEqual(self.state["inbox"], [])

    def test_resume_does_not_duplicate_effect(self) -> None:
        relay.enqueue(self.state, "compare two sources")
        relay.step(self.state)  # collect
        relay.save(self.state_path, self.state)
        reloaded = relay.load(self.state_path)
        before = list(reloaded["effects"])
        relay.resume(reloaded)
        self.assertEqual(reloaded["effects"][: len(before)], before)
        self.assertEqual(len(reloaded["effects"]), 2)
        self.assertEqual(len(set(reloaded["effects"])), 2)

    def test_status(self) -> None:
        relay.enqueue(self.state, "one")
        relay.enqueue(self.state, "two")
        payload = relay.status(self.state)
        self.assertEqual(payload["inbox"], 2)
        self.assertEqual(payload["next"], "q001")

    def test_cli_roundtrip(self) -> None:
        result = subprocess.run(
            [sys.executable, str(ROOT / "relay.py"), "--state", str(self.state_path), "enqueue", "question"],
            capture_output=True, text=True,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout.strip(), "q001")
        result = subprocess.run(
            [sys.executable, str(ROOT / "relay.py"), "--state", str(self.state_path), "status"],
            capture_output=True, text=True,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        payload = json.loads(result.stdout)
        self.assertEqual(payload["inbox"], 1)


if __name__ == "__main__":
    unittest.main()
