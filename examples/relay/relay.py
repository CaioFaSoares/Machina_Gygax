#!/usr/bin/env python3
"""Relay — a small durable-inbox simulation.

The point is the state machine, not a production runtime: an inbox, a checkpoint
after each sub-step, replay-safe effects and a resume that does not duplicate an
effect.

State is one JSON file. Writes are atomic (temp file + rename).
"""

from __future__ import annotations

import argparse
import json
import os
from pathlib import Path

SUB_STEPS = ["collect", "synthesize"]


def load(path: str | Path) -> dict:
    target = Path(path)
    if not target.exists():
        return {"inbox": [], "processed": {}, "effects": [], "next_id": 1}
    data = json.loads(target.read_text(encoding="utf-8"))
    data.setdefault("inbox", [])
    data.setdefault("processed", {})
    data.setdefault("effects", [])
    data.setdefault("next_id", 1)
    return data


def save(path: str | Path, state: dict) -> None:
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    tmp = target.with_name(f".{target.name}.tmp-{os.getpid()}")
    tmp.write_text(json.dumps(state, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    os.replace(tmp, target)


def enqueue(state: dict, question: str) -> str:
    item_id = f"q{state['next_id']:03d}"
    state["next_id"] += 1
    state["inbox"].append({"id": item_id, "question": question, "done": []})
    return item_id


def _apply(state: dict, item: dict, step: str) -> None:
    key = f"{item['id']}:{step}"
    if key in state["processed"]:
        return
    effect_id = f"fx-{item['id']}-{step}"
    state["processed"][key] = effect_id
    state["effects"].append(effect_id)
    item.setdefault("done", []).append(step)


def step(state: dict) -> dict | None:
    """Process one sub-step of the first inbox item. Returns the item or None."""
    if not state["inbox"]:
        return None
    item = state["inbox"][0]
    for sub_step in SUB_STEPS:
        if sub_step not in item.get("done", []):
            _apply(state, item, sub_step)
            if len(item.get("done", [])) == len(SUB_STEPS):
                state["inbox"].pop(0)
            return item
    state["inbox"].pop(0)
    return item


def resume(state: dict) -> dict | None:
    """Continue the first item from its checkpoints; no effect is applied twice."""
    return step(state)


def status(state: dict) -> dict:
    return {
        "inbox": len(state["inbox"]),
        "next": state["inbox"][0]["id"] if state["inbox"] else None,
        "processed": len(state["processed"]),
        "effects": len(state["effects"]),
        "open_steps": [
            {"id": item["id"], "done": item.get("done", []), "remaining": [s for s in SUB_STEPS if s not in item.get("done", [])]}
            for item in state["inbox"]
        ],
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Relay — durable inbox simulation")
    parser.add_argument("--state", default="relay.json", help="state file (default: relay.json)")
    sub = parser.add_subparsers(dest="command", required=True)

    p_enqueue = sub.add_parser("enqueue")
    p_enqueue.add_argument("question")

    sub.add_parser("step")
    sub.add_parser("resume")
    sub.add_parser("status")

    p_drop = sub.add_parser("drop")
    p_drop.add_argument("id")

    args = parser.parse_args(argv)
    state = load(args.state)

    if args.command == "enqueue":
        item_id = enqueue(state, args.question)
        save(args.state, state)
        print(item_id)
    elif args.command == "step":
        item = step(state)
        save(args.state, state)
        print(json.dumps(item, sort_keys=True) if item else "idle")
    elif args.command == "resume":
        item = resume(state)
        save(args.state, state)
        print(json.dumps(item, sort_keys=True) if item else "idle")
    elif args.command == "status":
        print(json.dumps(status(state), indent=2, sort_keys=True))
    elif args.command == "drop":
        before = len(state["inbox"])
        state["inbox"] = [item for item in state["inbox"] if item["id"] != args.id]
        save(args.state, state)
        print("dropped" if len(state["inbox"]) < before else "not found")
        return 0 if len(state["inbox"]) < before else 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
