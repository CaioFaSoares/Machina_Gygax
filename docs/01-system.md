# 1. The system

## 1.1 What is being built, and why this shape

The problem is not "the model cannot write code". The problem is that **the owner becomes the
confirmation bottleneck**: they have to remember which step they are in, re-read the process to know the
next move, verify by themselves whether the agent actually ran anything, decide what deserves to be
remembered, and edit configuration to switch models. Five machine interruptions per advance, none of
them judgment.

The design answer, stable across every scale and every delivery type, is a division of labor:

| Question | Answered by | Mechanism |
| --- | --- | --- |
| Where am I, what is next, what blocks it? | **code**, derived from the tree | conduct layer |
| Did the work actually happen? | **code**, by running the declared command | verification |
| Is this artifact coherent, complete, honest? | **model**, as advice | the judge, atomic questions |
| Who does the work, on which files? | **code**, over a declared candidate set | dispatch |
| Is it done? | **the owner**, always | human gate |

The promise, in one sentence: *you say what you want; the harness walks you through the method, proves the
work happened before calling it done, and stops at every decision that is yours.*

## 1.2 The five layers

Every project that uses the method has the same five layers, even where they are implemented by prose
only. The implementations differ in maturity, not in species.

| Layer | What it is | Minimum form | Strong form |
| --- | --- | --- | --- |
| **State** | where a fact lives; folder = status | numbered folders + frontmatter | validated enums, parent references, derived position |
| **Conduct** | derive current step, next gate, blockers | a documented `status` command | a script that reads the tree and returns one position |
| **Judgment** | probabilistic verdict before the human reads | none, or a checklist | atomic questions + code checks + content-addressed receipt |
| **Execution** | specialized roles, one writer per file | one agent at a time | roster with closed tool lists, dispatch and measured verification |
| **Guard & record** | hooks, receipts, append-only journal | prose rules | field-level write guard + append-only JSONL |

The layers are independent on purpose. You can start with State and Conduct only, and the method still
works. Judgment, Execution and Guard are optimizations that pay for themselves at a certain volume and
risk. `docs/05-process.md` §5.1 states the same idea as a ladder: chat → saved prompt → folders and one
agent → command → gate → loop. Only climb when the rung below is genuinely automated and repeating.

## 1.3 The loop

```mermaid
flowchart LR
  A["artifacts of the step<br/>frontmatter · handovers · cites"] --> C
  C["conduct<br/>derive step + gate"] --> G
  G["judge gate<br/>atomic questions"] --> V["verdict + receipt<br/>(hash of files, questions, model, runner)"]
  V -->|findings / uncertain| F["agent fixes,<br/>gate re-runs"]
  F --> G
  V -->|clean| H["owner reads<br/>artifact + receipt"]
  H -->|accept / reject / adjust| R["decision recorded<br/>next to the receipt"]
  R --> N["next step opens"]
  H -->|refuse| F
  W["write guard"] -.->|blocks| F
  FR["freshness"] -.->|artifact changed after verdict| G
```

Three properties make this work, and each was learned the hard way:

1. **The gate never closes anything.** The judge answers questions; it never writes `status:`, closes a
   step, generates artifact text or chooses the next action. The interest of the design is that a false
   positive costs a re-read, not a wrong delivery.
2. **The receipt is content-addressed**, so it can be recomputed and compared. Hash over `(artifact hash,
   question hash, model version)`; a strong implementation also hashes the runner's own source, so a code
   change invalidates old receipts.
3. **The verdict and the human decision are stored as a pair.** This is what turns daily use into
   calibration data; without it, thresholds stay generic forever.

## 1.4 Invariants that survived every port

The four ICM axioms plus five engineering invariants. They appear in every `AGENTS.md` and in every role
contract; they are the portable part of the method.

| # | Invariant | Consequence in practice |
| --- | --- | --- |
| A1 | **The structure is the orchestration.** Where a file lives is its status. | No `status:` field on decisions; a rejected decision is a file in `_rejected/`. |
| A2 | **One fact, one home.** Point to the path; never copy. | Handovers cite `D001`, they do not restate it. Duplicated contracts are a defect. |
| A3 | **Nothing advances without a human reading it.** | Exactly one human gate per step; no agent passes it. |
| A4 | **State is derived, not declared.** | No file lists the status of other files; indexes are regenerable. |
| I1 | **Evidence or silence.** | Every claim says `reading` or `execution`; execution brings command and observed result. |
| I2 | **One writer per file.** | The owner is declared *before* the split, not after. |
| I3 | **A coordinator does not write product.** | `00` routes, `40` coordinates, `30` slices; the 4x roles implement. |
| I4 | **The human gate is not delegated.** | Reviewers produce `agree|challenge|block`; they never approve. |
| I5 | **A missing tool is `blocked`, never a fallback.** | No second runtime, no language swap, no approximation in another directory. |

The invariants are deliberately few. Every additional rule must name the failure it prevents; a rule without
a failure is ceremony.

## 1.5 Generations

The method was not designed once. Each generation added a layer and, with it, a correction. The names are
the synthetic examples in `examples/`; the sequence is the useful part.

| Gen | Example | Added | Corrected |
| --- | --- | --- | --- |
| 0 | **Pocket** (CLI, light) | ICM as a filesystem state machine: numbered steps, frontmatter, a derived position | state declared in an index drifts from the cards |
| 1 | **Beacon** (web, standard) | a command with one mode per step; a judge gate; hooks for guard, freshness and stop; receipts | the agent's "done" is prose; the gate + measured verification separates prose from fact |
| 2 | **Quarry** (data, high) | roster with tiers and per-role models; human-invoked skills; ownership-based parallelism | a pipeline whose skills can be skipped is a pipeline with documentary gates only |
| 3 | **Relay** (durable agent, high) | durable inbox, checkpoint, resume, approval boundaries as data | uptime is not authority; a teammate must be resumable and its failures visible |
| 4 | **Beacon at scale** | epic/sprint split; conditional sprints; protected fields; ticket loop with measured verification | judgment must not be the last word on a retry; a global `UNCERTAIN` is advice, not a block |

What each generation contributed, stated as a design rule:

- **Gen 0 → 1:** if the agent can skip a check, the check is not a gate. Move the check into a command or a
  hook.
- **Gen 1 → 2:** a role is an authority contract, not a personality. Put the model in the environment and
  the prohibitions in the file.
- **Gen 2 → 3:** durability does not grant autonomy. A long-lived teammate still cannot pass a human gate,
  and its memory is not evidence.
- **Gen 3 → 4:** parallelism is bounded by file ownership, not by the absence of edges in a graph. Two
  writers on one file is the failure mode that costs the most to untangle.

`docs/06-examples.md` describes the four synthetic projects and what each one teaches. The limits of the
sequence — what was measured and what is still design — are in `methodology/icm/05-limits.md`.
