---
epic: e01-bookmarks
title: a local bookmark CLI with add, list, search and remove
state: delivered
---

# e01 — bookmarks

## Observable result
A person can run `pocket.py add`, `list`, `search` and `remove` against a local database and get the expected
rows back.

## Proof of delivery
`python3 -m unittest discover -s tests -v` passes; a real CLI sequence adds a bookmark, finds it and removes
it.

## Non-goals
- Sync, accounts, sharing.
- A web UI or a browser extension.
- Full-text ranking.
- Import/export.

## Sprints
| Sprint | Result | Condition |
| --- | --- | --- |
| s01-links | the four commands and their tests | D001 accepted |
