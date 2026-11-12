#!/usr/bin/env python3
"""Guided learning path for the Machina Gygax method.

Reads the Markdown lessons under learning/ and records progress in a small JSON
file. No model calls, no network.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path

import omp_common as common


def default_state() -> Path:
    env = os.environ.get("MACHINA_GYGAX_STATE")
    if env:
        return Path(env).expanduser()
    return Path.home() / ".machina-gygax" / "progress.json"


def default_learning() -> Path:
    return Path(__file__).resolve().parent.parent / "learning"


def lessons(directory: Path) -> list[dict]:
    items = []
    for path in sorted(directory.glob("*.md")):
        if path.name.lower() == "readme.md":
            continue
        number = path.name.split("-", 1)[0]
        if not number.isdigit():
            continue
        title = path.stem.split("-", 1)[-1].replace("-", " ").title()
        items.append({"number": number, "title": title, "path": path})
    return items


def load_progress(path: Path) -> dict:
    data = common.read_json(path, {})
    if not isinstance(data, dict):
        return {"completed": {}}
    data.setdefault("completed", {})
    if not isinstance(data["completed"], dict):
        data["completed"] = {}
    return data


def save_progress(path: Path, data: dict) -> None:
    common.atomic_write(path, json.dumps(data, indent=2) + "\n")


def find_lesson(items: list[dict], number: str) -> dict | None:
    normalized = number.zfill(2)
    return next((item for item in items if item["number"] == normalized), None)


def cmd_path(args: argparse.Namespace) -> int:
    directory = Path(args.learning_dir).expanduser()
    items = lessons(directory)
    progress = load_progress(Path(args.state).expanduser())
    completed = progress["completed"]
    if args.json:
        print(json.dumps([
            {"number": i["number"], "title": i["title"], "completed": i["number"] in completed}
            for i in items
        ], indent=2))
        return 0
    rows = []
    for item in items:
        mark = "x" if item["number"] in completed else " "
        rows.append([f"[{mark}]", item["number"], item["title"]])
    print(common.format_table(["done", "no.", "lesson"], rows))
    print(f"\n{len(completed)}/{len(items)} complete · state: {Path(args.state).expanduser()}")
    print("Start with: python3 tools/omp_learn.py lesson 00")
    return 0


def cmd_status(args: argparse.Namespace) -> int:
    directory = Path(args.learning_dir).expanduser()
    items = lessons(directory)
    progress = load_progress(Path(args.state).expanduser())
    completed = progress["completed"]
    next_lesson = next((item for item in items if item["number"] not in completed), None)
    payload = {
        "total": len(items),
        "completed": len(completed),
        "next": next_lesson["number"] if next_lesson else None,
        "next_title": next_lesson["title"] if next_lesson else None,
        "state": str(Path(args.state).expanduser()),
    }
    if args.json:
        print(json.dumps(payload, indent=2))
    else:
        print(f"completed: {payload['completed']}/{payload['total']}")
        if next_lesson:
            print(f"next:      {next_lesson['number']} — {next_lesson['title']}")
        else:
            print("next:      the capstone; you are done for now")
    return 0


def cmd_lesson(args: argparse.Namespace) -> int:
    directory = Path(args.learning_dir).expanduser()
    item = find_lesson(lessons(directory), args.number)
    if not item:
        print(f"lesson not found: {args.number}", file=sys.stderr)
        return 1
    if args.json:
        print(json.dumps({"number": item["number"], "title": item["title"], "text": common.read_text(item["path"])}, indent=2))
    else:
        print(common.read_text(item["path"]))
    return 0


def cmd_quiz(args: argparse.Namespace) -> int:
    directory = Path(args.learning_dir).expanduser()
    item = find_lesson(lessons(directory), args.number)
    if not item:
        print(f"lesson not found: {args.number}", file=sys.stderr)
        return 1
    text = common.read_text(item["path"])
    quiz = common.get_section(text, "Check yourself")
    if args.json:
        print(json.dumps({"number": item["number"], "quiz": quiz}, indent=2))
    else:
        print(quiz or "This lesson has no 'Check yourself' section.")
    return 0


def cmd_complete(args: argparse.Namespace) -> int:
    directory = Path(args.learning_dir).expanduser()
    item = find_lesson(lessons(directory), args.number)
    if not item:
        print(f"lesson not found: {args.number}", file=sys.stderr)
        return 1
    state_path = Path(args.state).expanduser()
    progress = load_progress(state_path)
    progress["completed"][item["number"]] = common.now_iso()
    save_progress(state_path, progress)
    if args.json:
        print(json.dumps({"completed": item["number"], "state": str(state_path)}, indent=2))
    else:
        print(f"completed {item['number']} — {item['title']}")
        print(f"state: {state_path}")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Guided learning path for the Machina Gygax method.")
    parser.add_argument("command", choices=["path", "status", "lesson", "complete", "quiz"])
    parser.add_argument("number", nargs="?", help="lesson number (00, 01, …)")
    parser.add_argument("--state", default=str(default_state()), help="progress JSON path")
    parser.add_argument("--learning-dir", default=str(default_learning()), help="learning/ directory")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    if args.command in ("lesson", "complete", "quiz") and not args.number:
        parser.error(f"{args.command} requires a lesson number")
    if args.command == "path":
        return cmd_path(args)
    if args.command == "status":
        return cmd_status(args)
    if args.command == "lesson":
        return cmd_lesson(args)
    if args.command == "complete":
        return cmd_complete(args)
    return cmd_quiz(args)


if __name__ == "__main__":
    raise SystemExit(main())
