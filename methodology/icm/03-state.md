# 3. State on disk

The method's most consequential rule is that **state is what exists**, not a field in a tracker and not a
sentence in a conversation. A workspace can be opened by a person or an agent with no history and read as a
state machine.

## 3.1 Three ways a form carries state

| Form | Where state lives | How it is read |
| --- | --- | --- |
| **Pipeline** | a stage's `output/` and its `check.md` | scan `stages/*/output/` for files and verdicts |
| **Record library** | one status line in each record's `CONTEXT.md` | scan `records/*/CONTEXT.md`; a generated `_index.md` is a convenience |
| **Context map / system map** | frontmatter (`type:`, `consumes:`, `produces:`, `status:`) | query labels; links draw the graph |

In all three, the catalog is not the state. `_index.md`, `AGENTS.md` and graph views are projections. They
can be regenerated; they cannot be edited into truth.

## 3.2 Pipeline: the handoff is the state

```mermaid
flowchart LR
  A["01_research<br/>contract + inputs"] --> B["output/research.md<br/>+ check.md"]
  B --> C["02_script<br/>reads ../01_research/output/research.md"]
  C --> D["output/script_draft.md<br/>+ check.md"]
  D --> E["03_production"]
```

- A stage is **done** when its output exists and its check passes.
- A stage is **blocked** when an input it names is missing or its check says `fail`.
- The next stage reads whatever is in the previous `output/`; there is no separate "approved" flag unless the
  contract adds one.
- A stage that does not apply keeps its folder and says why; it is not deleted. Absence without a reason is
  indistinguishable from "nobody did it".

This is the shape the seven-step process extends with frontmatter enums and a human gate. The general method
allows a script or a model to pass the check; this variant requires the owner for the transitions that
authorize code or close a scope.

## 3.3 Record library: the status is per record

A record library has no global "run". Each record is created from a template, accumulates, and carries its
own lifecycle (`briefed → active → archived`). The generated index is one line per record, built from the
records' frontmatter.

Two failure modes are specific to this form:

- **Status kept in the index** rather than the record. The index then drifts and becomes a second truth.
- **A half-created record** with one file and no status. Finish the stamp or archive it; do not leave a shape
  that looks like a record but cannot be read.

## 3.4 Derived, not declared

The distinction is easy to state and easy to violate:

| Declared state | Derived state |
| --- | --- |
| a table says sprint 3 is in progress | the sprint card says `in-progress` and its steps say what they say |
| a dashboard says "3 of 7 done" | count the step cards whose status is `done` and `human_check: done` |
| an index says issue P04 is closed | the issue card says `status: closed` |
| the agent says "we finished the spec" | the spec file exists, its check passed, and the owner's field says so |

A derived state can be recomputed after a crash, a branch switch or a new session. A declared one has to be
maintained, and the maintenance is exactly the work that gets skipped under pressure.

The general method's derivation is simple: **what exists**. This variant adds a validation pass before
derivation, because a tree with invalid enums or an illegal ordering would otherwise produce a confident but
wrong "next step". The rule is "derive, but fail closed on inconsistency".

## 3.5 The four words, kept apart

These are the most conflated terms in process design. The method needs all four, and they are not
interchangeable.

| Word | Question | Example | Who writes it |
| --- | --- | --- | --- |
| **state** | Where are we? | `status: in-progress`, `human_check: pending` | the artifact's own frontmatter; owner for gated transitions |
| **check** | Did this artifact pass the property the stage names? | `check.md` = `pass` / `fail: why` | person, script or small model |
| **gate** | May the work move to the next authorized state? | `human_check: done`, sprint `closed` | owner only |
| **receipt** | What did the machine read, and what did the owner decide? | `receipts.jsonl` verdict + decision | code for the verdict; owner for the decision |

A check can be automatic. A gate is an authority transition. A receipt is evidence about both. A process that
uses "gate" for all four ends up with gates that no one can audit.

## 3.6 The current position

This variant's derivation is one pass:

```
first non-delivered epic
  → its first unfinished step (01 or 02)
  → its first unclosed sprint
  → that sprint's first unfinished step (03 … 07)
```

Two properties are worth naming because they generalize:

- **The projection returns a human act when the only thing left is a human act.** A conductor returns
  `step: null` with the note "marking it delivered is the owner's act". It does not invent a next step.
- **Validation is not optional.** Enum membership, `done` requiring `human_check: done`, no `done` after an
  unfinished step, a closed sprint with unfinished steps, a missing parent card — each is a failure that
  blocks the gate rather than a warning that gets ignored.

## 3.7 The U-curve of human editing

The pipeline form expects a U-curve of human editing: heavy at the first stage (direction-setting), light in
the middle (constrained by the decisions and the spec), heavy at the last (aligning output with the earlier
decisions). The design consequence is to make the first and last outputs especially easy to edit.

This is not a claim about all work, but it explains why the method puts a person at the boundaries and not in
every step: the middle is where the constraints do the work, and the ends are where judgment has the highest
leverage.

## 3.8 State and the zero-context reader

The handoff is the test of the state layer. A reader with no access to the session must be able to answer:

- where the work stopped;
- what is open, and what would close it;
- what was decided and why;
- what must not be done;
- what the next concrete action is.

If the handoff needs the conversation, the state is still in someone's memory, not on disk. The walk test is
the same idea applied to the whole workspace; the `07-handoff` gate is the same idea applied to one artifact.

**Next:** [`04-in-practice.md`](04-in-practice.md).
