---
step: 05-implementation
sprint: s01-durable-inbox
status: done
human_check: done
---

# 05 — Implementation

## Summary
`relay.py` implements a JSON inbox, a two-sub-step worker (`collect`, `synthesize`), a `processed` map keyed by
`question:step`, an effect log and an atomic save. `tests/test_relay.py` covers the persistence, the
checkpoints, the reload/resume path, the status and the CLI.

## Evidence
| Criterion | Command or action | Observed result | Date |
| --- | --- | --- | --- |
| 1 | `python3 relay.py --state /tmp/r.json enqueue "compare two sources"` | printed `q001`; `status` showed `inbox: 1` | 2026-11-09 |
| 2 | `python3 relay.py --state /tmp/r.json step` | `{"done":["collect"],"id":"q001",...}`; `status` showed `processed: 1` | 2026-11-09 |
| 3 | save after one step, reload, `resume`, compare effect ids | each effect id appeared once; `effects: 2` | 2026-11-09 |
| 4 | `python3 relay.py --state /tmp/r.json status` | JSON with `inbox`, `next`, `processed`, `effects` | 2026-11-09 |
| 5 | `python3 -m unittest discover -s tests -v` | 5 tests passed | 2026-11-09 |

## Files changed
- `relay.py`
- `tests/test_relay.py`

## Left out
- A restart limit; the simulation has no crash loop to bound.
- A real external effect with its own idempotency key.
- A scheduler and a network service.

## Blockers
None.
