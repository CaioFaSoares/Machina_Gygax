# gates — the machine half of an ICM gate

[`../05-icm.md`](../05-icm.md) defines the grammar: levels, ids, frontmatter, status machines and who may
turn each crank. This directory is the worked example of the **other half** — the code that runs before the
owner reads a step, and the code that refuses a write that would pass the owner's gate.

**Reference implementation: Beacon** in [`../../examples/beacon/`](../../examples/beacon/). Its gate layer is
small enough to read in one sitting and complete enough to port:

| Piece | Path | Job |
| --- | --- | --- |
| Declaration | `.pace/gate/gates.json` | every question, threshold, code check, role, guard rule and loop limit |
| Runner | `.pace/gate/gate.py` or `gate.mjs` | derive state, extract items, run code checks, judge, classify, receipt, freshness |
| Conductor | `.pace/gate/conduct.py` | current step + gate + open issues + dispatch package |
| Implementation loop | `.pace/gate/implement.py` | ticket execution, measured verification, retry/block |
| Write guard | `.omp/hooks/pre/icm-guard.ts` | block owner-only writes, warn on staleness, footer status |
| Receipts | `.pace/epics/*/receipts.jsonl`, `.../sprints/*/receipts.jsonl` | append-only verdict + owner decision |

The repository's [`../../tools/icm_gate.py`](../../tools/icm_gate.py) is a model-free implementation of the
deterministic half. It is the smallest useful gate, and it is the one to port first.

## 1. Two gates, never one

Every step has two different mechanisms, and conflating them is the defect that makes a process look gated
while nothing is gated.

| | Human gate | Machine gate |
| --- | --- | --- |
| Question | "Does the owner accept this artifact as the basis of the next step?" | "Does the artifact show the properties we said it must show?" |
| Authority | owner only | advisory |
| Mechanism | a field transition (`human_check: done`, `status: done`, sprint `open`/`closed`, epic `delivered`, issue `closed`) | code checks + judge probabilities + a receipt |
| Code may perform it? | **no, never** | yes |
| Evidence left | the field itself + the decision recorded on the receipt | `receipts.jsonl` line with verdict and hashes |

The machine gate exists to make the human gate cheap: the owner reads a written artifact, a receipt and a
short list of findings instead of re-deriving the whole step. It does not approve anything.

## 2. The invariants the code guarantees

These are the rules worth copying into any implementation. Each one is enforced somewhere, not merely
stated.

| # | Invariant | Where it is enforced |
| --- | --- | --- |
| G1 | The judge answers **atomic yes/no questions**; counting, ordering, existence, dates and ranking are code | `gates.json` questions + `CHECKS` in the runner; `gateOptions` computes the score |
| G2 | A tool, artifact, extraction or judge failure is **`blocked`**, never a favorable verdict | `batch` never throws; `evaluate` turns a missing answer into a failure; `run` maps any failure to `blocked` |
| G3 | No verdict writes a `status:`, passes a human gate or edits artifact text | the runner imports no write for artifacts; only `record` appends to `receipts.jsonl` |
| G4 | Receipts are written **only by code**; a blocked verdict is never recorded | `record` refuses `verdict: "blocked"`; the guard blocks edits to `receipts.jsonl` |
| G5 | The owner's decision is a **separate event**, written only after the owner says it | `recordDecision` requires an existing receipt and an explicit `accepted|rejected|adjusted` |
| G6 | A receipt is **content-addressed** and freshness is derived from it | hash over gate, scope, per-file artifact hashes, items, questions, model, options and runner code |
| G7 | Questions and thresholds have **one home**, and the enforced cannot edit the enforcement | `gates.json`; the hook blocks `.pace/gate/`, `.omp/hooks/`, `.omp/commands/`, `.omp/config.yml` |
| G8 | The guard is **field-level**, not file-level | an agent may edit a step card, but not the line that says `human_check: done` |
| G9 | The human gate has **no agent path** | no function in the runner writes `human_check`, `status` or `state` |

## 3. The pipeline in one graph

```mermaid
flowchart LR
  CFG["gates.json"] --> RUN["run(kernel, gate, args)"]
  RUN --> SCOPE["resolveScope"]
  RUN --> ART["artifactsOfGate<br/>sha256 per file"]
  SCOPE --> FACTS["facts() / current()<br/>derived from frontmatter"]
  ART --> TYPE{"gate type"}
  TYPE -->|state| STATE["steps in in-progress/review"]
  TYPE -->|items| ITEMS["extractItems + CHECKS"]
  TYPE -->|document| DOC["read declared artifacts"]
  TYPE -->|options| OPT["options × criteria"]
  STATE --> JUDGE["judgeBatch"]
  ITEMS --> JUDGE
  DOC --> JUDGE
  OPT --> JUDGE
  JUDGE --> CLASS["classify(value, bad_if, band)"]
  CLASS --> VERDICT{"failures? findings?"}
  VERDICT -->|failure| BLOCK["blocked<br/>not recorded"]
  VERDICT -->|finding / uncertain| FIND["findings"]
  VERDICT -->|none| CLEAN["no_findings"]
  FIND --> REC["record(r)<br/>append receipts.jsonl"]
  CLEAN --> REC
  REC --> FRESH["freshness(scope, step)"]
```

The arrow that matters: `blocked` never reaches `record`. A failed judge leaves no favorable trace.

## 4. The documents here

| File | What it shows |
| --- | --- |
| [`01-declaration.md`](01-declaration.md) | `gates.json`: gate types, question design, checks, roles, guard and loop configuration |
| [`02-runner.md`](02-runner.md) | the runner: derivation, extraction, classification, judging, verdict, receipt |
| [`03-code-checks.md`](03-code-checks.md) | the checks that must not be model questions: coverage, ownership, cycles, required sections |
| [`04-receipts.md`](04-receipts.md) | receipt composition, idempotency, owner decisions, freshness |
| [`05-enforcement.md`](05-enforcement.md) | write guard, staleness hook, conductor and the ticket loop |

## 5. Porting checklist

The order matters: each layer depends on the previous one being trustworthy.

1. **Derive state first.** `facts()` and `current()` over frontmatter. If the position is stored anywhere,
   stop; no gate built on a declared position is trustworthy.
2. **Declare one state gate.** It costs no model call beyond a batch and catches the contradiction that
   matters most: a step that says it is done while its own text says otherwise.
3. **Add one `items` gate with at least one code check.** Choose a check that is exact and that the model
   would otherwise guess — coverage, duplicate ownership, missing section.
4. **Add receipts before adding more gates.** If the verdict cannot be replayed and compared, more questions
   only produce more prose.
5. **Add `recordDecision` and `freshness`.** The pair is what turns a log into a gate: the owner's word is
   attached to a receipt, and a stale artifact is visible without asking anyone.
6. **Add the guard last.** It depends on the state derivation and on the owner-only field list already living
   in the same JSON the owner reviews.
7. **Calibrate before trusting a threshold.** `calibrated: false` is honest; a fixed band with no rejected
   receipts is not evidence of precision.
8. **Keep secrets out of judged text.** The artifact leaves the machine for the judge. Step files and issues
   must not carry credentials or personal data the product docs do not already hold.

## 6. What not to copy

- **The model name.** A moving target is not a contract. Pin a version once the band is calibrated.
- **The thresholds.** `[0.3, 0.7]` is a starting band, not a finding.
- **The question wording.** Each question is tuned to the artifact shape it reads. Copying a question without
  copying the artifact's section structure produces confident answers about text that is not there.

**Next:** [`01-declaration.md`](01-declaration.md).
