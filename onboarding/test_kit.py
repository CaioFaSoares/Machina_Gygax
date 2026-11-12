from __future__ import annotations

import contextlib
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

KIT = Path(__file__).resolve().parent
sys.path.insert(0, str(KIT))

import generate_reference as gen  # noqa: E402

EXAMPLE = KIT / "examples" / "answers-example.json"

class GeneratorTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def run_main(self, argv):
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf), contextlib.redirect_stderr(io.StringIO()):
            code = gen.main(argv)
        return code, buf.getvalue()

    def test_answers_reference(self) -> None:
        out = self.root / "reference.md"
        code, _ = self.run_main(["--answers", str(EXAMPLE), "--out", str(out)])
        self.assertEqual(code, 0)
        text = out.read_text(encoding="utf-8")
        self.assertNotIn("{{", text)
        self.assertIn("# Project reference — Beacon", text)
        self.assertIn("## 7. First sprint", text)
        self.assertIn("## 14. Change log", text)

    def test_scaffold(self) -> None:
        target = self.root / "project"
        out = self.root / "reference.md"
        code, _ = self.run_main(["--answers", str(EXAMPLE), "--out", str(out), "--scaffold", str(target)])
        self.assertEqual(code, 0)
        self.assertTrue((target / "AGENTS.md").is_file())
        self.assertTrue((target / "docs" / "PROCESS.md").is_file())
        self.assertTrue((target / ".pace" / "epics" / "e01-beacon" / "README.md").is_file())
        self.assertTrue((target / ".pace" / "epics" / "e01-beacon" / "sprints" / "s01-beacon" / "CONTEXT.md").is_file())
        self.assertTrue((target / "docs" / "decisions" / "_proposed").is_dir())
        self.assertIn("Scaffold created", out.read_text(encoding="utf-8"))

    def test_scaffold_refuses_non_empty(self) -> None:
        target = self.root / "project"
        target.mkdir()
        (target / "keep.txt").write_text("keep", encoding="utf-8")
        code, _ = self.run_main(["--answers", str(EXAMPLE), "--out", str(self.root / "r.md"), "--scaffold", str(target)])
        self.assertEqual(code, 1)
        self.assertTrue((target / "keep.txt").is_file())

    def test_scaffold_force(self) -> None:
        target = self.root / "project"
        target.mkdir()
        (target / "keep.txt").write_text("keep", encoding="utf-8")
        code, _ = self.run_main([
            "--answers", str(EXAMPLE), "--out", str(self.root / "r.md"),
            "--scaffold", str(target), "--force",
        ])
        self.assertEqual(code, 0)
        self.assertTrue((target / "AGENTS.md").is_file())
        self.assertTrue((target / "keep.txt").is_file())

    def test_quick_interactive(self) -> None:
        out = self.root / "quick.md"
        answers = [
            "Quick Project",
            "a person can do a thing",
            "1",       # type web
            "python",
            "2",       # prototype
            "1",       # owner
            "5",       # learning
            "1",       # light
            "1",       # omp
            "one slice",
        ]
        with mock.patch("builtins.input", side_effect=answers), \
             mock.patch("sys.stdin.isatty", return_value=True):
            code, _ = self.run_main(["--quick", "--out", str(out)])
        self.assertEqual(code, 0)
        text = out.read_text(encoding="utf-8")
        self.assertIn("Quick Project", text)
        self.assertIn("mode** quick", text)
        self.assertNotIn("{{", text)

    def test_legacy_portuguese_answers(self) -> None:
        legacy = self.root / "legacy.json"
        legacy.write_text(json.dumps({
            "nome": "Projeto Legado",
            "resumo": "uma pessoa consegue fazer uma coisa",
            "tipo": "dados",
            "stack": "python",
            "existente": "novo",
            "aprovador": "socio",
            "risco": "prazo",
            "rigor": "leve",
            "ferramenta": "omp",
            "primeira_entrega": "uma fatia",
            "status_home": "pace",
            "verificacao": "python3 -m unittest",
            "prazo": "uma semana",
            "privacidade": "local",
            "equipe": "uma pessoa",
            "fora_escopo": "mobile",
        }), encoding="utf-8")
        out = self.root / "legacy.md"
        code, _ = self.run_main(["--answers", str(legacy), "--out", str(out)])
        self.assertEqual(code, 0)
        text = out.read_text(encoding="utf-8")
        self.assertIn("Projeto Legado", text)
        self.assertIn("| Delivery type | data |", text)
        self.assertIn("| Status home | tree |", text)

    def test_example_reference_is_generated(self) -> None:
        example = KIT / "examples" / "reference-example.md"
        self.assertTrue(example.is_file())
        text = example.read_text(encoding="utf-8")
        self.assertIn("Project reference — Beacon", text)
        self.assertNotIn("{{", text)


if __name__ == "__main__":
    unittest.main()
