# 2. The harness

## 2.1 Definition

The harness is **the machinery that makes the method happen without the agent remembering it**. It is not
a model, not a chat, and not a scheduler. It has four parts, and each one exists because an agent forgot
something once:

| Part | Prevents | Where it lives |
| --- | --- | --- |
| **Command** with one mode per step | the agent inventing the next step | `.omp/commands/icm.md` or a small CLI |
| **Derived state** from the tree | a status field that drifts | `tools/icm_status.py` or an equivalent |
| **Hooks** for guard, freshness, stop, status | the flow depending on the agent's memory | `.omp/hooks/pre/*.ts` |
| **Receipts** in append-only JSONL | "done" as unfalsifiable prose | `receipts.jsonl` beside the scope |

The harness **does not call the judge**. The gate runs before the owner reads; the hook guarantees that it
happens at the right moment. This split matters because it keeps the guard cheap and deterministic: the
hook reads files and counts, the judge is a network call. The reference harness in this repository is
**omp**; the `omp/` section documents how its commands, hooks, skills and subagents work. The method
itself is harness-agnostic: any agent that can read files, run commands and expose a programmatic surface
can implement it.

## 2.2 State is derived

A conductor reads frontmatter only — `status`, `human_check`, epic `state`, sprint `status` — validates
the enums, validates ordering (`done` requires `human_check: done`; no `done` after an unfinished step; a
`closed` sprint requires every step finished), then resolves the current position as:

```
first non-delivered epic
  → its first unfinished step (01 or 02)
  → its first unclosed sprint
  → that sprint's first unfinished step (03 … 07)
```

Reading the state in one command:

```sh
grep -H '^state:'  .pace/epics/*/README.md
grep -H '^status:' $(find .pace -name CONTEXT.md)
grep -H '^status:\|^human_check:' $(find .pace/epics -name '0*.md')
ls docs/decisions/_proposed/
```

Properties worth keeping:

- **Derived per call, nothing persisted.** The panel is a projection; there is no state file to rot.
- **Indexes are convenience, never truth.** A generated index can be rebuilt; a hand-edited one is a second
  source of truth and a defect.
- **Validation fails closed.** A card without required frontmatter, an id that does not match the folder,
  an illegal transition, a folder without a card, a card citing a parent that does not exist → an error,
  not a warning.

The repository ships `tools/icm_status.py` as a working implementation of this derivation and validation.
It prints the current position, a table of the tree and, when only a human act remains, says so instead of
inventing a next step.

## 2.3 The command

One command, one mode per step, plus one explicit mode for the owner's decision. The mode is not free
text: `decide` takes `accepted|rejected|adjusted` and the command states that the agent never chooses it.

| Mode | What it does | What stays with the owner |
| --- | --- | --- |
| `status` (default) | panel: current step, gate, receipt, open issues, dispatch package | — |
| `continue` | advances **one** step, resolves findings, produces the receipt | the human gate |
| `decide` | records the owner's word on the current receipt; applies only the transition the owner names | the word itself |
| `implement` | ticket loop of `05` (or of the fix tickets of `06`) | the go, the step evidence, the commit |
| `options` | ranks N paths × M literal criteria, with tie handling in code | the choice |

The `options` mode is worth naming: it is the only place where a `choice` over several candidates is
aggregated into a ranking, and the aggregation is code — weights, ordering, tie threshold. The model may
order declared candidates; it never invents them.

## 2.4 The hooks

Four events, one job each. The names below are the omp hook surface; another harness may use different
names for the same four moments.

| Event | Job | Behavior |
| --- | --- | --- |
| `tool_call` on `edit`/`write` | **Guard** | Blocks writes that would pass a human gate (`human_check: done`, step `done`, sprint `open`/`closed`, epic `delivered`, issue `closed`), writes into accepted decisions or the decision log, hand-written receipts, and the judge's own files. With a UI the main agent asks the owner; without UI, or in a subagent, it blocks. |
| `tool_result` on `edit`/`write` | **Freshness** | If a file the current gate reads changed after the last receipt (or has none), inject the instruction to run the gate, once per turn. |
| `agent_end` | **Stop** | Same condition: fire one turn with the instruction, once per state, never in a loop. |
| `session_start`, `agent_end` | **Status** | Footer: `ICM <epic>/<sprint> · <step> · <gate>: <freshness>`. |

Design decisions inside the guard, and why:

- **Owner-only fields, not owner-only files.** Declare field-level rules: a step file containing
  `human_check: done|status: done`, a sprint card containing `status: (open|closed)`, an epic containing
  `state: delivered`, an issue containing `status: closed`. Everything else in those files stays writable.
  This is the difference between a guard people keep and a guard people disable.
- **One home for the protected list.** The list lives in the same JSON the owner reviews; the hook does not
  carry its own copy.
- **Blocked is not an error.** No agent closes a gated step by hand to unblock itself; blocking is the
  correct behavior.
- **Freshness compares hashes, not timestamps.** A file that changed and changed back is current again; a
  file touched without a semantic change is still current; a file that disappeared is stale. A `blocked`
  receipt is never written, so it never counts as a receipt.

Two traps are worth recording because they recur:

- **Symlinked temp directories.** On macOS `/tmp` is a symlink to `/private/tmp`; a guard that compares
  strings will see two different paths for the same file. Compare real paths.
- **Cached modules in an eval kernel.** After editing a runner, the old code may keep running and record a
  receipt with the wrong verdict. Reset the kernel, or run the runner in a fresh process.

## 2.5 The receipt

One line per event, append-only, written only by code.

| Field group | Content |
| --- | --- |
| identity | `gate`, `scope` (epic/sprint), `step`, timestamp |
| hash | 16-hex id over gate + scope + per-file artifact hashes + item ids + question ids + configured model + options + runner code hash |
| body | per-item verdicts with probabilities, global questions, `findings` list |
| provenance | the model that actually answered, `calibrated` flag, token/cost when available |
| decision | written by a separate call, only after the owner speaks: `accepted|rejected|adjusted` + the receipt it refers to |

Rules that make it usable:

- **Idempotent by receipt.** Re-recording the same verdict is a no-op; a `blocked` verdict is refused,
  which means a failed judge never leaves a favorable trace.
- **A decision requires an existing receipt** in the same file. You cannot record an approval for a gate
  that was never run.
- **Never rewrite history.** A wrong receipt stays; a later receipt supersedes it. Append-only is what lets
  a reader see the error instead of a cleaned-up story.
- **Freshness is derivable from it**, because it carries the hashes of its inputs.

`tools/icm_gate.py` implements the deterministic half: it validates the artifact, produces findings and,
with `--write`, appends a content-addressed receipt. It does not call a model. That is deliberate: the
first gate should be one you can replay offline.

## 2.6 What the harness is not

- **Not a tracker.** It stores no queue, prioritizes nothing, decides nothing about what you do first. A
  second control plane is prohibited by design.
- **Not the authority.** The owner decides; the harness records the decision.
- **Not a memory store.** It defines the admission gate and the adapters; the store is a separate concern.
- **Not the UI.** Panels are projections of the same state. A dashboard that stores its own truth is a
  second source, not a view.
- **Not the editor.** The editing surface belongs to the worker. Reimplementing it is where the largest
  quality gap appears.

## 2.7 Known gaps in the harness layer

| Gap | Evidence | Consequence |
| --- | --- | --- |
| The conductor panel and the agent hub are two unrelated views | `[INFERENCE]` from using both | You cannot see "which step" and "what each subagent is doing" in one screen. |
| Model switching by role is manual in many setups | `[doc] omp/02-configuration.md` | A preset that does not reach per-agent overrides makes a group switch a hand edit. Fix: alias in the override, concrete selector only in `modelRoles`. |
| Parallel dispatch is often prose, not code | `[doc] docs/05-process.md` §5.7 | Parallelism is human-invoked; the loop is serial, one ticket per iteration. |
| A roster copied instead of linked | `[doc] methodology/02-regions.md` §2.7 | Two copies diverge; the model routing in one copy is stale. One source, harness link. |

## What this does not cover

The exact hook API of other harnesses, and the UI of any particular conductor. The next file,
[`03-judgment.md`](03-judgment.md), describes the optional judge; [`04-agents.md`](04-agents.md)
describes the execution layer; [`05-process.md`](05-process.md) describes the seven steps.
