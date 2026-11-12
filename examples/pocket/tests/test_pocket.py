from __future__ import annotations

import sqlite3
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import pocket  # noqa: E402


class PocketTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.db = Path(self.tmp.name) / "pocket.db"
        self.connection = pocket.connect(self.db)

    def tearDown(self) -> None:
        self.connection.close()
        self.tmp.cleanup()

    def test_add_and_list(self) -> None:
        bookmark_id = pocket.add(self.connection, "https://example.com", "Example", "reading")
        self.assertIsInstance(bookmark_id, int)
        items = pocket.rows(self.connection)
        self.assertEqual(len(items), 1)
        self.assertEqual(items[0]["title"], "Example")

    def test_search(self) -> None:
        pocket.add(self.connection, "https://example.com", "Example", "reading")
        pocket.add(self.connection, "https://other.test", "Other", "work")
        self.assertEqual(len(pocket.rows(self.connection, "read")), 1)
        self.assertEqual(len(pocket.rows(self.connection, "other")), 1)
        self.assertEqual(len(pocket.rows(self.connection, "missing")), 0)

    def test_remove(self) -> None:
        bookmark_id = pocket.add(self.connection, "https://example.com", "Example")
        self.assertTrue(pocket.remove(self.connection, bookmark_id))
        self.assertFalse(pocket.remove(self.connection, bookmark_id))
        self.assertEqual(pocket.rows(self.connection), [])

    def test_invalid_url(self) -> None:
        with self.assertRaises(ValueError):
            pocket.add(self.connection, "  ", "Empty")

    def test_cli(self) -> None:
        code = pocket.main(["--db", str(self.db), "add", "https://example.com", "--title", "Example", "--tag", "reading"])
        self.assertEqual(code, 0)
        code = pocket.main(["--db", str(self.db), "search", "reading"])
        self.assertEqual(code, 0)


if __name__ == "__main__":
    unittest.main()
