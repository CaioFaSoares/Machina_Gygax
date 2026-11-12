# A guide to ICM

This chapter explains **what the method is, why it has this shape and how each part works**. It is written to be
read in 20–30 minutes and consulted later. If you only want to assemble, read §1–§5 and go to
[`03-assembly.md`](03-assembly.md).

The normative grammar is [`../methodology/05-icm.md`](../methodology/05-icm.md). The general method, with its
origin and the four synthetic examples, is in [`../methodology/icm/`](../methodology/icm/README.md). When this
guide simplifies too much, that text wins.

## 1. The problem ICM solves

The problem is not "the model cannot write code". It is that, without a structure, **the owner becomes the
confirmation bottleneck**: they have to remember which step they are in, re-read the process to know the next
move, verify by themselves whether the agent actually ran anything, decide what deserves to be remembered, and
edit configuration to switch models. Five machine interruptions per advance, none of them judgment.

A multi-agent framework solves that with code: a graph, a scheduler, memory, retry, a queue, state. For
**sequential work with human review at each step**, that is overhead: the framework coordinates a pipeline that
a folder tree can coordinate, and hides the state in a runtime the person cannot read.

ICM's move: **the filesystem structure is the orchestration**.

- numbered folders represent stages;
- Markdown carries the contract, the prompt and the state for that stage;
- local scripts do the mechanical work that does not need a model;
- one agent, reading the files a stage names, plays the role that stage needs;
- a person reads and decides at the points that matter.

The result is a workspace a person can open and understand. "What state is the system in?" is answered by what
exists, not by querying a runtime.

## 2. What ICM is, in one paragraph

**Interpretable Context Methodology** is a protocol in which a numbered folder tree carries the sequence, the
file's own frontmatter carries its state, and every transition that matters stops at a human gate. Nothing
declares another file's status: the current position is **derived** by reading the tree. The consequence is that
an agent can be dropped into the project with no conversation history and still know where the work is, what it
may do and what it may not.

The original paper calls the protocol **Model Workspace Protocol (MWP)** in the abstract; the project and the
skill call it **ICM**. This repository uses "ICM".

> **It is not waterfall.** The cycle repeats every sprint, and what was learned in the previous sprint enters the
> next handoff. The difference is that, inside a sprint, the order is explicit and each stage has a verifiable
> output.

## 3. The four axioms

| # | Axiom | How the tree enforces it |
| --- | --- | --- |
| **A1** | The structure is the orchestration | a decision's folder is its status; the file number is the order |
| **A2** | One fact, one home | the card points to the spec; it does not repeat the criterion |
| **A3** | Nothing advances without a person reading it | `human_check: pending` blocks the handover, whatever the agent says |
| **A4** | State is derived, not declared | no status table; validation fails closed on an inconsistent tree |

These four are a compressed version of the ten defaults of the general method. The main difference: the general
method allows a script or a small model to pass the "check"; this variant requires the **owner** for the
transitions that authorize code or close a scope.

## 4. The three primitives

Every ICM workspace is a combination of three things. The "forms" are combinations, not different species.

| Primitive | Definition | Example |
| --- | --- | --- |
| **Sequence** | numbered steps; one step's output is the next step's input | `01-grilling` → `02-domain` → `03-spec` |
| **Shelf** | a folder of same-shaped files, each copied from a template | `docs/decisions/accepted/`, `records/acme/` |
| **Catalog** | a small file that points down and stores almost nothing | `AGENTS.md`, `README.md`, `CONTEXT.md` |

Two rules make the primitives useful:

- **A catalog holds no books.** When a routing file grows, it is absorbing payload; move the payload to a shelf
  and leave a pointer.
- **Primitives nest.** A record may contain a pipeline; a stage may be a knowledge bundle; a map may contain
  both. Each level keeps a small catalog that links down and stops.

## 5. The context hierarchy

The method names five layers. The numbers matter because **a wrong answer at L2 is usually a missing input path,
not a weak model**.

| Layer | Typical file | Question | Role | Size |
| --- | --- | --- | --- | --- |
| **L0** | `AGENTS.md` | Where am I? | routing | 300–800 tokens |
| **L1** | root `CONTEXT.md` | Where do I go? | routing | 200–500 tokens |
| **L2** | stage `CONTEXT.md` | What do I do? | **the control point** | 200–500 tokens |
| **L3** | `references/`, `_shared/` | What rules apply? | factory (stable) | 500–2k tokens |
| **L4** | `output/`, run artifacts | What am I working with? | product (per run) | varies |

The classic mistake is loading the whole workspace at every step. The stage contract must name **what it needs**,
not "read everything". The practical rule: **≤ 8,000 tokens per stage**, and what is not in the contract should
not be necessary.

## 6. The tree and the levels

The reference variant uses these levels and ids. They are not decorative: they appear in tickets, receipts and
handoffs.

| Level | Id | Lives at | Unit of meaning |
| --- | --- | --- | --- |
| Project | — | repo root | the whole delivery |
| **Epic** | `eNN-slug` | `.pace/epics/eNN-slug/` | a durable front with one observable result |
| **Sprint** | `sNN-slug` | `.pace/epics/eNN-slug/sprints/sNN-slug/` | one execution of the cycle |
| **Step** | `NN-slug` | epic root (`01`, `02`) or sprint root (`03`–`07`) | **one artifact + one gate; the unit of the method** |
| **Ticket** | `sNN-tNN` | inside the sprint's `04-tickets.md` | a vertical slice with one owner |
| **Decision** | `D###` | `docs/decisions/{_proposed,accepted,_rejected}/` | one decision per file; folder = status |
| **Issue** | `P##` | `.pace/issues/` | work outside a sprint |
| **Handover** | date + subject | `.pace/handovers/` | one session's passage to the next |
| **Receipt** | hash | `receipts.jsonl` beside the scope it judges | verdict + owner decision, append-only |

Rules that make the ids useful:

- lowercase, hyphens, no accents; zero-padded numbers;
- **sprints are numbered across the whole project**, not per epic;
- a step is never renumbered; an epic id never changes after its first sprint.

### 6.1 The reference tree

```text
.pace/
  epics/eNN-slug/
    README.md                 epic card: goal, proof, non-goals, sprint roadmap
    01-grilling.md            once per epic — closes the scope into decisions
    02-domain.md              once per epic — decisions become proposals + glossary
    receipts.jsonl                 receipts for 01–02
    sprints/sNN-slug/
      CONTEXT.md              sprint card: outcome, condition, status, dates
      03-spec.md              numbered criteria + implementation target
      04-tickets.md           slices, one owner per file, blocking edges
      05-implementation.md    evidence per criterion: command, observed result
      06-review.md            verdicts and how each finding was handled
      07-handoff.md           what the next run needs to know
      receipts.jsonl               receipts for 03–07
  issues/Pnn-slug.md          outside a sprint: bug, chore, security, decision
  handovers/YYYY-MM-DD-subject.md
  agents/                     the roster (one source; the harness links to it)
  _templates/                 one template per level
  gate/                        the runner, the gates JSON, the guard
docs/decisions/{_proposed,accepted,_rejected}/ + log.md
```

Three placement rules that are easy to get wrong:

1. **The step file sits at the level that owns the step.** `01`/`02` sit at the epic root because the epic asks
   once; `03`–`07` sit at the sprint root and run once per sprint. The sprint card lists them; it does not
   contain them.
2. **Receipts live beside the scope they judge**, in the same `receipts.jsonl` the reviewer reads — not in a global
   log and not inside the artifact.
3. **Handovers are project-level**, not step-level. They carry what the session learned (traps, gates waiting,
   next prompt), which no single step owns.

### 6.2 If status lives in issues

The tracker variant does not use `.pace/`: a canonical document holds the requirements and the **tracker issue
is the only status home**. It is a valid variant, not a lesser method: the gate moves from "which step" to
"which approved requirement", and the evidence moves from the step card to the handover plus the issue.

What does not work is keeping both homes. If the issue is the status, the Markdown does not declare status; if
the tree is the status, the issue is not a second tracker.

## 7. The seven steps

One cycle, seven steps, **one artifact per step and one human gate per step**. A sprint is one complete
execution of the cycle; an epic is the durable front that groups sprints toward one observable result.

| Step | Work | Output | Human gate |
| --- | --- | --- | --- |
| `01-grilling` | interrogate the need until decisions, discards and open questions separate | decisions, each with an origin | the owner recognizes the decisions as theirs; no hypothesis becomes a decision by inference |
| `02-domain` | record architectural decisions and domain terms | ADRs/proposals, glossary | reads context and consequences of each; approves the terms |
| `03-spec` | turn decisions into a verifiable specification | acceptance criteria, implementation target | scope, criteria, target, forbidden fallbacks |
| `04-tickets` | split the spec into vertical slices ordered by dependency | tickets with owner, `Done when`, edges | granularity and blocks, **before** publishing |
| `05-implementation` | execute one authorized slice at a time | code + evidence per criterion | the real path was exercised |
| `06-review` | compare delivery against criteria, spec and contracts | verdicts + how each finding was handled | accepts the handling of findings |
| `07-handoff` | pass the context on without the conversation | handoff: where it stopped, what is open, traps | resumable without the chat |

**The epic asks once** (`01`, `02`); the sprints inherit the answers and spend the run on the slice. A step that
does not apply keeps its file with `status: not-applicable` and **one line of reason** — it is never deleted.
Absence without a reason is indistinguishable from "nobody did it".

## 8. State, gate, check and receipt

These four words are the most confused in the process. The method needs all four, and they are not
interchangeable.

| Word | Question | Example | Who writes it |
| --- | --- | --- | --- |
| **state** | Where are we? | `status: in-progress`, `human_check: pending` | the artifact's own frontmatter; the owner for gated transitions |
| **check** | Did this artifact pass the property the stage names? | `check.md` = `pass` / `fail: why` | a person, a script or a small model |
| **gate** | May the work move to the next authorized state? | `human_check: done`, sprint `closed` | **the owner only** |
| **receipt** | What did the machine read, and what did the owner decide? | `receipts.jsonl`: verdict + decision | code for the verdict; the owner for the decision |

A check can be automatic. A gate is an authority transition. A receipt is evidence about both. A process that
calls all four "gate" ends up with gates nobody can audit.

### 8.1 State machines

```text
epic    proposed → in-progress → delivered
sprint  conditional → open → in-progress → review → closed
step    open → in-progress → review → done          (human_check: pending → done)
issue   open → in-progress → review → closed
                     ↘ blocked (blocked_by)
```

| Transition | Who may | Why |
| --- | --- | --- |
| epic `delivered` | the owner only | it is a claim about the whole front |
| sprint `open` / `closed` | the owner only | opening authorizes code; closing admits the result |
| step → `review` | the agent | the artifact and the evidence are complete |
| step `done` + `human_check: done` | **the owner only** | it is the gate |
| issue `closed` | the owner only | same gate, smaller scope |
| move out of `_proposed/`, any line in `log.md` | the owner only | decision authority |
| write a receipt | code only | a hand-written receipt is invalid by definition |

Two rules the vocabulary encodes:

- **`conditional` is a promise to a fact, not a date.** The condition names an artifact that must exist.
- **`in-progress` is the authorization.** A sprint or issue in that state is what lets an agent touch product
  code — and only inside the files its tickets assign.

### 8.2 Derivation and validation

The current position is resolved in one pass:

```text
first non-delivered epic
  → its first unfinished step (01 or 02)
  → its first unclosed sprint
  → that sprint's first unfinished step (03 … 07)
```

Validation runs before derivation and **fails closed**:

- statuses are members of the enum;
- `done` requires `human_check: done`;
- no step is `done` after an unfinished one;
- a `closed` sprint has every step finished;
- the step's parent (`sprint:`/`epic:`) exists;
- a decision file lives in exactly one folder.

That is what turns the tree into a state machine, not a folder convention. The repository's
[`../tools/icm_status.py`](../tools/icm_status.py) implements it.

## 9. Evidence: `reading` ≠ `execution`

The most repeated rule in the method, in three parts:

1. **Every claim about what exists carries a path.** Relative to the repo root, as code: `app/server.py:44`.
2. **Every claim about what works says how it was obtained:** `reading` or `execution`.
3. **Execution brings the exact command and the observed result.** Nothing that was only read is called
   verified; a partial result is never presented as complete.

Consequences in code:

- the `05-implementation` gate asks **two** questions per criterion: "does the target record an executed
  command or a user action with the observed result?" and "is the only proof that someone read a document?" —
  the second, if high, is the failure;
- the loop records verification on a `verification` line with exit code and output tail; the subagent's prose
  about the criterion is **not** proof;
- a missing tool produces a `blocked` step or issue naming what is missing. No toolchain fallback: no language
  swap, no second runtime, no approximation in another directory;
- a declared command whose prerequisite does not exist yet is recorded as **`skipped`**, not passed.

## 10. Roles, roster and authority

A roster is a list of roles with stable ids, each with tools and prohibitions. It is not a personality; it is an
authority contract.

- **stable ids** (`00`, `20`, `42`, `60`): the ticket names the owner by id;
- **one writer per file**: two roles do not write the same file; if they need it, they exchange a compact message
  first;
- **prohibitions longer than instructions**: "do not write outside the ticket's files", "do not commit", "do not
  edit a protected path";
- **the model does not live in the role**: the role is a contract, the model is environment configuration. This
  lets you switch the engine without rewriting the contract;
- **the judge never writes, routes or closes**: it answers atomic questions; code combines; the owner decides.

For a small project, three roles are enough: entry/lead, implementation and review. For a project with a
client, five. For production with sensitive data, eight or more. The number is not a virtue; it is a
consequence of risk and real parallelism.

## 11. The guard and protected paths

The tree is also the permission model. Two classes:

| Class | Examples | Rule |
| --- | --- | --- |
| **Protected paths** | `.pace/gate/`, `.omp/hooks/`, `.omp/commands/`, `.omp/config.yml` | no agent writes; the enforcement is not editable by the enforced |
| **Owner-only fields** | step `human_check: done` and `status: done`; sprint `status: open`/`closed`; epic `state: delivered`; issue `status: closed`; `docs/decisions/accepted/`, `_rejected/`, `log.md` | the guard blocks the write, or asks when a UI is present |

The guard is **field-level, not file-level**: the agent can still write the rest of the card. That is what keeps
it usable. Without a guard, the discipline is textual; with a guard, the forbidden transition does not happen.

## 12. What is optional

The core is small. Much of what appears in the examples is **layer**, not requirement:

| Piece | Required? | When it is worth it |
| --- | --- | --- |
| Tree + frontmatter + owner gates | **yes** | always |
| `AGENTS.md` / `CONTEXT.md` | **yes** | always |
| Seven steps | **yes** | always, but `02`/`04`/`06` may be `not-applicable` with a reason |
| Roster of 3 roles | **yes** | the minimum to separate doing from reviewing |
| Judge + receipts | no | volume, an external client, or an audit need |
| Hooks / mechanical guard | no | more than one writer, or a real risk of passing a gate |
| Ticket loop with dispatch | no | more than a handful of tickets |
| Durable flows / durable teammates | no | work that crosses many sessions and needs continuity |
| Multiple harnesses / engine routing | no | cost or model limits are a real problem |

The adoption order the research recommends is the order of usefulness, not ambition: **conduct without a TUI →
minimal frame → judgment in the flow → decision and record → sessions and worker → memory and engine switching.**
Everything before "sessions and worker" works with the tree and the owner alone.

**Privacy:** the human gate is local by nature; the judge is optional. If the content cannot leave the
machine/network, do not use an external judge or LLM: use a script check and human reading, and keep secrets out
of specs, issues, logs and receipts. The safe default, when the classification is undefined, is **local**.

## 13. Three rigor levels

The guide uses three levels so it does not sell the same weight to every project. They are an **onboarding
adaptation**; the full grammar still applies.

| Level | When | What changes |
| --- | --- | --- |
| **Light** | personal prototype, short deadline, low risk | 3 roles; `01`, `03`, `05`, `07` required; `02`, `04`, `06` may be `not-applicable` with a reason; no judge/receipt; manual or smoke verification |
| **Standard** | client or small team, real product | 5 roles; all 7 steps; owner gates; evidence by command; a handoff per sprint |
| **High** | production, sensitive data, external client, audit | 8+ roles; all 7 steps; receipts; judge; guard; ticket loop; explicit decisions and non-goals |

The level does not change the axioms. It changes **how much artifact you write** and **how many transitions have
a gate**.

## 14. The zero-context reader test

The handoff is the test of the state. A reader with no access to the session must be able to answer:

- where the work stopped;
- what is open, and what would close each item;
- what was decided and why;
- what must not be done;
- what the next concrete action is.

If the handoff needs the conversation, the state is still in someone's memory, not on disk. The `07-handoff` is
that test applied to one artifact; the repository's `HANDOFF` is the same test applied to the folder.

## 15. Anti-patterns

| Anti-pattern | Why it breaks the grammar |
| --- | --- |
| A status table, dashboard or index | drifts the moment a card changes; becomes a second source |
| A card that copies the spec | two homes; the copy wins in practice because it is read first |
| A directory per step when the step is one file | depth without an artifact; the reference tree keeps steps flat |
| Renumbering or reusing ids | the id is the anchor in tickets, receipts and handoffs |
| `not-applicable` without a reason | indistinguishable from "nobody did it" |
| A condition written as a date | unverifiable; the tree cannot tell whether it holds |
| Writing `human_check: done` to unblock | the only transition with no agent path — by design |
| Asking the model what code can count | slow, expensive and non-deterministic |
| Letting the judge choose the next step | the judge judges; it does not conduct |
| Merging "check", "gate" and "receipt" | nobody can audit who authorized what |

## 16. When ICM is not the best tool

- **Highly concurrent, branching work** where several people write in the same scope at the same time: the
  coordination cost of the tree rises; a collaboration runtime may be better.
- **Exploration without delivery**: if there is no observable result and no review per step, the gate becomes
  theater.
- **A one-afternoon script**: the overhead of seven steps is larger than the problem. Use the light level or do
  not use it.
- **A team that will not read**: the method depends on human reading at the gates. Without it, it only produces
  documentation nobody uses.

The full limits, with what was measured and what was not, are in
[`../methodology/icm/05-limits.md`](../methodology/icm/05-limits.md).

## 17. How to read this repository

| If you want… | Read | Where |
| --- | --- | --- |
| the grammar | ICM tree, ids, frontmatter, derivation | [`../methodology/05-icm.md`](../methodology/05-icm.md) |
| the origin and the research | the general method | [`../methodology/icm/01-method.md`](../methodology/icm/01-method.md) |
| the gate in code | declaration, runner, checks, receipts | [`../methodology/gates/README.md`](../methodology/gates/README.md) |
| the seven steps | artifacts and gates | [`../docs/05-process.md`](../docs/05-process.md) |
| a new-project recipe | mounting order | [`../docs/08-recipe.md`](../docs/08-recipe.md) |
| how to ask | guiding | [`../methodology/01-guiding.md`](../methodology/01-guiding.md) |
| the regions and the roster | org chart | [`../methodology/02-regions.md`](../methodology/02-regions.md) |
| what went wrong | lessons | [`../docs/07-lessons.md`](../docs/07-lessons.md) |
| the limits | what is not proven | [`../methodology/icm/05-limits.md`](../methodology/icm/05-limits.md) |
| the harness | omp surfaces and patterns | [`../omp/README.md`](../omp/README.md) |

## 18. FAQ

**Do I need a multi-agent framework?**
No. You need a tree, Markdown files and an agent that can read. The framework is optional; the gate and the state
on disk are not.

**Do I need a judge?**
No. The judge is a cheap judgment layer before the human read. It helps with volume and audit; it does not
replace the owner.

**Do I need receipts?**
Only if you need to prove later what was read and decided. In a small project, the card + the handoff may be
enough. With an external client, the receipt is what separates "the agent said" from "the owner decided".

**Can I use a tracker instead of `.pace/`?**
Yes; it is the tracker variant. Choose one status home and do not mirror the other.

**Can I start with the code that already exists?**
Yes. The order changes: inventory of the current state → `AGENTS.md` → freeze existing decisions → first spec of
the next change. Do not rewrite history or invent a clean past.

**How many documents do I need?**
One artifact per step, sized for the next reader to act. If a document does not change a decision, it is
decoration.

**Is this bureaucratic?**
It can be, if you apply high rigor to a small project. The light level exists for that. What is not optional is
the human gate on the transitions that authorize code.

**How do I know the method is working?**
When a new person can continue without the conversation, when the agent cannot pass a gate alone, and when the
implementation evidence is an executed command, not a promise.

## 19. Minimal glossary

| Term | Meaning |
| --- | --- |
| **Epic** | a durable front with one observable result; asks once (`01`/`02`) |
| **Sprint** | one execution of the cycle; runs `03`–`07` |
| **Step** | one artifact + one gate; the unit of the method |
| **Gate** | an authority transition; the owner decides |
| **Check** | a property verification; may be automatic |
| **Receipt** | a record of what the machine read and what the owner decided |
| **Handoff** | a passage of context without the conversation |
| **Grilling** | an interrogation that separates decisions, discards and open questions |
| **Domain** | architecture decisions and vocabulary |
| **Spec** | numbered acceptance criteria + implementation target |
| **Ticket** | a vertical slice with one owner and a done condition |
| **Roster** | a list of roles with ids, tools and prohibitions |
| **Guard** | enforcement that blocks a write to a protected path or field |
| **ICM** | Interpretable Context Methodology |

**Next:** answer the [questionnaire](01-questionnaire.md) and follow the [assembly](03-assembly.md).
