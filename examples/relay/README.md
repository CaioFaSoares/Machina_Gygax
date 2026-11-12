# Relay — durability without autonomy

**Synthetic example.** It exists to show the durable-teammate pattern, not a production runtime.

Relay is a small durable inbox: enqueue a question, process it in two sub-steps, checkpoint after each step,
restart, resume and show that each effect was applied once.

## Run

From `examples/relay/`:

```sh
python3 -m unittest discover -s tests -v
python3 relay.py --state /tmp/relay.json enqueue "compare two sources"
python3 relay.py --state /tmp/relay.json step
python3 relay.py --state /tmp/relay.json status
python3 relay.py --state /tmp/relay.json resume
```

## What to notice

| Artifact | What it demonstrates |
| --- | --- |
| `relay.py` | a state machine: inbox, checkpoints, effect log, atomic save |
| `tests/test_relay.py` | the reload/resume path; no duplicate effect |
| `03-spec.md` | the restart proof is a criterion, not a promise |
| `05-implementation.md` | the observed effect count, not "it resumes" |
| `06-review.md` | the crash-between-effect-and-write boundary is written down |
| `.pace/agents/` | lead, reviewer, implementer and verifier; the verifier only measures |
| `07-handoff.md` | the production gaps: restart limit, idempotency key, concurrent writers |

## The lesson

Durability does not grant authority. Relay can receive, process and resume; it cannot approve a gate, and its
uptime is not evidence. The gate is still the owner's, and the state is still a file a person can read.

## Status

The sprint is closed and the epic is delivered. Validate:

```sh
python3 ../../tools/icm_status.py --root . validate
python3 ../../tools/icm_gate.py --root . --step 05
```

## Receipts

`receipts.jsonl` is illustrative. It shows the verdict + owner decision shape, including a finding that is
accepted as a documented boundary. It is not a replay of a real model run.

## What is intentionally missing

- A restart limit and a crash-loop policy.
- An idempotency key for a real external effect.
- Concurrent writers and a lease.
- A scheduler, a network service and a UI.
