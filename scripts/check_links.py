#!/usr/bin/env python3
"""Check that every relative Markdown link in the repository resolves.

Skips URLs, anchors and links inside fenced code blocks. No dependencies.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
SKIP_PREFIXES = ("http://", "https://", "mailto:", "tel:", "data:", "#")


def links_in(text: str):
    in_fence = False
    for number, line in enumerate(text.splitlines(), 1):
        stripped = line.strip()
        if stripped.startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        for match in LINK_RE.finditer(line):
            target = match.group(1).strip()
            if target.startswith("<") and target.endswith(">"):
                target = target[1:-1]
            if not target or target.startswith(SKIP_PREFIXES):
                continue
            if target.startswith("{{"):
                continue
            yield number, target


def check(root: Path) -> list[str]:
    errors: list[str] = []
    for path in sorted(root.rglob("*.md")):
        if any(part in (".git", "node_modules") for part in path.parts):
            continue
        text = path.read_text(encoding="utf-8", errors="ignore")
        for line, target in links_in(text):
            clean = target.split("#", 1)[0]
            if not clean:
                continue
            if clean.startswith("/"):
                errors.append(f"{path.relative_to(root)}:{line}: absolute path: {target}")
                continue
            resolved = (path.parent / clean).resolve()
            if not resolved.exists():
                errors.append(f"{path.relative_to(root)}:{line}: missing: {target}")
    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Check relative Markdown links.")
    parser.add_argument("--root", default=".", help="repository root (default: .)")
    args = parser.parse_args(argv)
    root = Path(args.root).expanduser().resolve()
    errors = check(root)
    if errors:
        for error in errors:
            print(error, file=sys.stderr)
        print(f"\n{len(errors)} broken link(s)", file=sys.stderr)
        return 1
    print("links: clean")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
