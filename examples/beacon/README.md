# Beacon — a complete web slice

**Synthetic example.** It exists to show the method, not a real delivery.

Beacon is a tiny support ticket service. It has a real HTTP surface, a real test module, a cold-start smoke
script and a full `.pace/` tree around them. It is the flagship example because the proof is an execution, not
a screenshot.

## Run

From `examples/beacon/`:

```sh
python3 -m unittest discover -s app/tests -v
python3 app/scripts/smoke.py
```

Both commands start the service on an ephemeral port. No install, no database, no network.

To run the service by hand:

```sh
python3 app/server.py --port 8080
curl http://127.0.0.1:8080/health
```

## What to notice

| Artifact | What it demonstrates |
| --- | --- |
| `AGENTS.md` | a routing file: facts, permissions, evidence, privacy, and no status table |
| `docs/PROCESS.md` | the seven steps, the status vocabulary and the owner's acts |
| `.pace/epics/e01-ticket-intake/01-grilling.md` | decisions with an origin, discards and open questions |
| `02-domain.md` + `docs/decisions/` | the folder is the status; a rejected decision keeps its reason |
| `03-spec.md` | numbered criteria, each with a command or user action and an expected result |
| `04-tickets.md` | vertical slices, one owner per file, a blocking edge, coverage |
| `05-implementation.md` | evidence per criterion: command, observed result, date |
| `06-review.md` | findings with `file:line` and an outcome |
| `07-handoff.md` | a zero-context handoff: where it stopped, what is proven, what is open, traps |
| `.pace/agents/` | lead, reviewer and implementer contracts; the reviewer is read-only |
| `receipts.jsonl` | illustrative verdict + owner decision pairs |

## The tree

```text
beacon/
  AGENTS.md
  docs/
    PROCESS.md
    product.md
    glossary.md
    decisions/{_proposed,accepted,_rejected}/ + log.md
  .pace/
    epics/e01-ticket-intake/
      README.md
      01-grilling.md
      02-domain.md
      receipts.jsonl
      sprints/s01-ticket-intake/
        CONTEXT.md
        03-spec.md … 07-handoff.md
        receipts.jsonl
    handovers/2026-11-10-ticket-intake.md
    agents/00-lead.md, 20-reviewer.md, 42-implementation.md
  app/
    server.py
    tests/test_api.py
    scripts/smoke.py
    README.md
```

## Status

The sprint is closed and the epic is delivered. That is a property of the example, not a claim about your
project. Run the validator:

```sh
python3 ../../tools/icm_status.py --root . validate
python3 ../../tools/icm_status.py --root . status
```

## What is intentionally missing

- Authentication, roles and multi-tenancy.
- A durable store; D003 defers PostgreSQL.
- A UI, notifications, attachments and pagination.
- A deployment pipeline.

The example is small enough to read in one sitting and real enough to fail. That is the point.

## The receipts are illustrative

`receipts.jsonl` shows the shape of a verdict and an owner decision, with plausible hashes and ids. It is not a
replay of a real model run. If you run `python3 ../../tools/icm_gate.py --root . --step 03 --write`, the tool
will append a real deterministic receipt next to the illustrative ones; that is the intended way to replace
them.
