# examples — four synthetic projects, one method

**Every example in this directory is synthetic.** They are not client deliveries, and they do not describe a
private system. They exist to show how the same grammar bends to different delivery types, risks and team
sizes.

| Example | Delivery | Rigor | What it teaches | Run |
| --- | --- | --- | --- | --- |
| [Beacon](beacon/README.md) | web support portal | standard | the full seven-step cycle with a runnable HTTP service and real evidence | `python3 -m unittest discover -s beacon/app/tests -v` and `python3 beacon/app/scripts/smoke.py` |
| [Quarry](quarry/README.md) | data reconciliation | high | data evidence: counts, sums, reconciliation, idempotency | `python3 -m unittest discover -s quarry/tests -v` and the reconciliation CLI |
| [Pocket](pocket/README.md) | personal CLI | light | how little structure a small project needs while keeping the human gate | `python3 -m unittest discover -s pocket/tests -v` |
| [Relay](relay/README.md) | durable research assistant | high | durable inbox, checkpoint, resume and approval boundaries | `python3 -m unittest discover -s relay/tests -v` |

Run the commands from this directory (`examples/`) or adjust the paths. Each README has the exact sequence.

## What is invariant across all four

- **A unit of work.** A step file, a ticket, a slice.
- **A state home.** `.pace/` frontmatter; the folder is the status.
- **A check.** A command or a user action with an observed result.
- **A human gate.** The owner closes; the agent prepares.
- **One writer per file.** Declared before the dispatch.
- **A handoff.** A reader without the conversation can continue.

## What changes

| | Beacon | Quarry | Pocket | Relay |
| --- | --- | --- | --- | --- |
| Roles | 3 | 1–5 | 1–2 | 4 |
| Judge/receipts | illustrative | illustrative | none | illustrative |
| `02`/`04`/`06` | all present | all present | `not-applicable` | all present |
| Proof | HTTP + tests | counts + hash | CLI + tests | restart + effect count |
| What can go wrong unseen | a broken interaction | a silent data error | a local UX bug | a duplicated effect |

## How to read an example

1. Read its `README.md` and `AGENTS.md`.
2. Read the epic card and `01-grilling.md`; the decisions are the context.
3. Read `03-spec.md` and `04-tickets.md`; the criteria and the ownership are the contract.
4. Read `05-implementation.md`; the evidence is the proof.
5. Read `06-review.md` and `07-handoff.md`; the findings and the next act are the state.
6. Run the verification. If it fails, the example is wrong; fix it.

## What these examples are not

- **Not a benchmark.** They are small, deterministic and chosen to be readable.
- **Not a template to copy wholesale.** Copy the shape and the discipline; the size belongs to your risk.
- **Not a substitute for the grammar.** The normative definition is
  [`../methodology/05-icm.md`](../methodology/05-icm.md).

## Validating the examples

```sh
python3 ../tools/icm_status.py --root beacon validate
python3 ../tools/icm_status.py --root quarry validate
python3 ../tools/icm_status.py --root pocket validate
python3 ../tools/icm_status.py --root relay validate
```

The deterministic gate runs on a step:

```sh
python3 ../tools/icm_gate.py --root beacon --step 03
python3 ../tools/icm_gate.py --root quarry --step 05
python3 ../tools/icm_gate.py --root pocket --step 03
python3 ../tools/icm_gate.py --root relay --step 05
```
