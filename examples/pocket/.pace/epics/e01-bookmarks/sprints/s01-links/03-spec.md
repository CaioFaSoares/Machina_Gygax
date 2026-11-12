---
step: 03-spec
sprint: s01-links
status: done
human_check: done
---

# 03 — Spec

## Implementation target
- Root: `pocket.py`, `tests/`
- Runtime: `python3 3.10+`
- Persistence: `SQLite file, default pocket.db`
- Toolchain: `python3 -m unittest discover -s tests -v`
- Forbidden fallbacks: `no network, no third-party package`
- Verification: `python3 -m unittest discover -s tests -v`

## Acceptance criteria
1. `add` inserts a bookmark and prints its integer id. Proof: `python3 pocket.py --db /tmp/p.db add https://example.com --title Example --tag reading` → prints `1`.
2. `list` prints id, title, url and tag for every bookmark. Proof: `python3 pocket.py --db /tmp/p.db list` → `1	Example	https://example.com	reading`.
3. `search` matches url, title or tag and excludes non-matches. Proof: `python3 pocket.py --db /tmp/p.db search reading` → the Example row; `search missing` → no rows.
4. `remove` deletes an existing id and exits 1 for an unknown id. Proof: `python3 pocket.py --db /tmp/p.db remove 1` → `removed`; the second run → `not found` and exit 1.

## Decisions cited
- `docs/decisions/accepted/D001-sqlite.md`

## Out of scope
- Sync, accounts, sharing.
- A web UI or a browser extension.
- Multiple tags per bookmark.
