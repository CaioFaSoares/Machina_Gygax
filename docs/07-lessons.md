# 7. What we learned

This is the part of the manual that is easiest to skip and most expensive to ignore. Each item states the
lesson, the mechanism that produced it, and the rule that was adopted. Items are ordered by how much they
change the design, not by when they were learned.

The evidence tags are honest about provenance: `[doc]` and `[code]` point into this repository; `[run]`
names a command or an example that exercises the claim; `[INFERENCE]` is a reading, not a measurement.
Where the original practice had stronger evidence than a public example can reproduce, the text says so
instead of inventing a number.

## 7.1 What works, and can be trusted

| Claim | Evidence |
| --- | --- |
| The pipeline drives itself once a command exists | `[run]` the seven-step files in `examples/beacon/.pace/`; the position is derivable with `tools/icm_status.py` |
| A deterministic gate before the human read finds real defects | `[run]` `tools/icm_gate.py` on `examples/beacon`; it catches missing proofs, placeholder text and uncovered criteria |
| Judgment is cheap enough to be per-step | `[INFERENCE]` a small classifier's cost is fractions of a cent; the constraint is latency, not price |
| The guard survives contact with real work | `[code]` the field-level rule is a path + content pair, so the agent can still write the rest of the card |
| One receipt per verdict makes the process auditable after the fact | `[doc]` `methodology/gates/04-receipts.md`; the receipt carries the hashes of what it read |
| The judge keeps the owner's language | `[doc]` `methodology/icm/01-method.md` §1.8: language is an ambiguity detector, not a translation step |

What this table does **not** say: that the judge is accurate, that the loop improves delivery time, or that
the method generalizes without the owner. Those are in §7.2.

## 7.2 What is not proven

| Claim that cannot be made | Why |
| --- | --- |
| "The gate is accurate" | No public calibration exists. A threshold without rejected receipts is a default, not an instrument. |
| "The implementation loop works end to end at scale" | The examples exercise the closed loop once; none is a long project with weeks of tickets. |
| "The panels give situational awareness" | The conductor and the agent hub are separate views in most harnesses. No public example joins them. |
| "Memory works" | The admission funnel is a design; no public store in this repository has been measured over a long journal. |
| "The method is portable without the owner" | Every port described here was made by the same author. The independent-operator test is still open. |

The last point is the honest boundary. The method protects judgment from being lost, invented or attributed
to the wrong person. It does not replace judgment, and it does not make a bad process good — it makes a good
process inspectable.

## 7.3 The rules

The incidents below come from the practice that produced this manual. The artifacts are not public; the rules
are what survived. Where a claim depends on a private measurement, the text marks it `[INFERENCE]` instead of
inventing a citation.

### L1 — Judgment is advice; measurement is proof

The single most repeated failure is an agent calling something done. The answer is not a stricter prompt; it
is separating the two kinds of evidence:

- **prose is judged** by a model, per atomic question, with a probability;
- **fact is measured** by code, with a command and an exit code.

`[doc]` The measured verification is on the `verification` line; the criteria text is the subagent's
declaration. The judge passes no gate; the owner does.

> **Rule.** `no_findings` is not approval. A passing gate is a precondition for the human read, never a
> substitute for it. Anything that can be measured must not be asked of the model.

### L2 — The receipt is the contract between agent and owner

A verdict that cannot be recomputed is an opinion. Content addressing makes it recomputable, comparable and
cacheable: hash of the artifacts read + questions + model + runner code.

`[run]` When a runner changes but a cached module keeps serving old code, the receipt is wrong. Append-only
means the error stays visible; the next receipt supersedes it. That is the point.

> **Rule.** Nothing is claimed as verified without a receipt that can be re-derived. A failed judgment
> writes no receipt, so failure never looks like a clean verdict.

### L3 — The human decision is a datum, not a formality

Record `(verdict, decision)` as a pair. Without it, thresholds never leave the generic band.

`[doc]` `methodology/gates/04-receipts.md` §4.7. A log of approvals measures nothing. A rejection — even
when the artifact is fixed in the same session — is the negative class that calibration needs.

> **Rule.** Record `rejected` and `adjusted` as carefully as `accepted`. A dataset of approvals is not a
> dataset.

### L4 — The question's wording is the real bug surface

Four separate incidents, one cause: the question was ambiguous.

| Incident | Cause |
| --- | --- |
| Two traceability misses | the input contained a negation ("we never got to X") — the subject *was* mentioned |
| `cat` judged as "reading only" | the question did not distinguish observing from executing |
| A `handoff` question fires on every handoff | it conflates "cites paths" with "needs session memory" |
| A `domain` finding from a code check | not the model: a placeholder regex in **code** |

> **Rule.** Questions live in one owner-reviewed file, are written literally, split negations into two
> atomic questions combined in code, and are re-tested against real artifacts before being trusted. A gate
> that fires on every item carries zero information.

### L5 — Argue with the check before the probability

When a finding looks wrong, read the code check first. In the recorded false positive, the model was right
and the regex was wrong.

> **Rule.** Findings are read in the artifact (`file:line`) and, for item-level gates, against the code
> check that produced the item. Neither is repeated as fact until read.

### L6 — Hooks, not memory

Every behavior that depended on the agent remembering failed at least once; every behavior moved into a hook
held. The four jobs are minimal and sufficient: guard, freshness, stop, status.

The cheapest version of the same idea is a capability the agent does not have. A step skill with
`disable-model-invocation: true` cannot be called by the agent at all.

> **Rule.** If a rule matters, encode it as a capability the agent does not have or a check the harness runs
> — not as an instruction in a prompt.

### L7 — Structure carries the context; status is derived

Folder = status removes the whole class of "the index says closed, the card says in progress". A
convenience index that contradicts the cards is the documented instance of the defect. It is why no later
generation keeps a status table.

> **Rule.** No file declares the status of another file. Indexes are regenerable projections.
> `grep -H '^status:'` over the cards is the truth.

### L8 — One writer per file, declared before the split

Parallelism is bounded by ownership, not by the dependency graph. Two agents editing one file is the failure
mode that costs the most time to untangle.

> **Rule.** The owner of each file is named in the ticket before dispatch. Overlap is resolved by transfer,
> never by interleaving.

### L9 — The model is environment; the role is contract

A `model` in a role's frontmatter is a design error. A concrete selector in the per-agent override table
makes a group switch a manual edit.

> **Rule.** The role contract carries `name, description, tools, spawns, blocking`. The model is resolved
> from the environment; the override carries an **alias**, and the concrete selector lives only in
> `modelRoles`, so a preset can switch the whole group at once.

### L10 — A missing tool is `blocked`, not an opportunity

Every project repeats it; the mechanical version is: a verification command whose prerequisite file does not
exist yet is recorded as `skipped`, and a command missing from the machine blocks the step.

> **Rule.** No toolchain fallback, no language swap, no "approximation in another directory". The block names
> what is missing.

### L11 — Test policy has to match the gate

When a project replaces test-first with "smoke proves every change; the permanent suite is one e2e per
critical journey", it must change the `spec` gate in the same commit. A gate that asks for unit tests will
be satisfied by unit tests, whatever the prose says.

> **Rule.** When the test policy changes, the judge's questions change in the same commit.

### L12 — Guard fields, not files

Blocking a whole file makes the guard an obstacle; blocking the fields that *are* the human gate keeps it a
boundary. Field-level rules leave the rest of the card writable.

> **Rule.** The protected list has one home (the JSON the owner reviews), and it names the transitions that
> belong to the owner: step `human_check: done`/`status: done`, sprint `open|closed`, epic `delivered`, issue
> `closed`, decision moves, the log, receipts.

### L13 — A bypass must be written down

A card that records "skills called: —" and a process-debt paragraph is better than a card that pretends the
gate was honored. The owner may override any gate; the override is recorded next to the artifact it
affected.

> **Rule.** Silence is the defect, not the override.

### L14 — The judge must be optional, and its absence must be loud

Make `none` a first-class driver state: the product conducts, measures, records and dispatches without any
judging model, and the panel says `judge: none`. Calibration is scoped to `(driver, version)`.

> **Rule.** Absence of judgment never produces a favorable verdict, never renders as `no_findings`, and
> never disappears from the panel. Switching drivers does not rewrite old receipts.

### L15 — Judgment must not be the last word on a retry

An advisory global question below the band caused three retries with no file change, then a block. The fix
was two rules: a global `UNCERTAIN` below the band is advisory, and a `retry` with no measured change stops
as `blocked`.

> **Rule.** The loop's exit conditions are code and measured (exit code, changed files). The model can cause
> a retry; it cannot cause an infinite one.

### L16 — Do not marry the editing surface

The edit format is itself a variable; a provider can change it between releases and can change its terms to
block a harness from using a subscription.

> **Rule.** The worker is chosen per role behind a contract (in-process loop for method, external CLI for
> editing), pinned, isolated behind our own interface, with a declared fallback. The method must not depend
> on a CLI's internals.

### L17 — Complexity must match observability

A desktop window you can look at can use a requirement gate and a minimal suite. A commercial platform whose
failures land on a client needs field-level guards, measured verification and receipts.

> **Rule.** Choose the gate by what can go wrong unseen. More gates is not more rigor; a gate nobody reads is
> worse than no gate, because it consumes the owner's attention.

## 7.4 Operational traps, already paid for

| Trap | What to do |
| --- | --- |
| `/tmp` on macOS is a symlink to `/private/tmp`; path guards compare real paths | Compare `realpath`, never the string |
| A cached ES module keeps running old code and records a wrong receipt | Reset the kernel after editing a runner; prefer a fresh process |
| A persistent shell with exported variables made a missing-variable check pass falsely | Use `env -u VAR` for such checks; never trust inherited state |
| Subagents ask the owner mid-run and bypass the step | The dispatch package states that questions go back to the coordinator |
| A dependency pin conflict blocks a ticket | Pins are a spec decision; a conflict goes back to the owner, not to the code |
| A generated block is overwritten by regeneration | Keep generated text inside its own markers; refuse to overwrite a hand-written record |
| A roster is copied instead of linked | One source, harness link; never a copy |
| A placeholder template is mistaken for an artifact | A mechanical placeholder check is part of the gate |

## 7.5 What would change the most, cheapest

Three measurements, in this order, would upgrade every claim in this manual from "designed" to "observed":

1. **One rejected receipt.** Read a finding, disagree in writing, record `rejected` with the reason. That
   single line creates the negative class and makes the calibration question concrete.
2. **One closed implementation loop on a longer project.** The loop is the only major mechanism that has not
   been exercised across weeks of tickets in public.
3. **One freshness interruption in real work** — artifact changed after the verdict, hook fired, gate
   re-ran, receipt superseded. Witnessing it once is worth more than the design text.

Until then, the right posture is the one the documents already use: the structure is trustworthy where it is
derived and enforced, and the judgment is the owner's.

## What this does not cover

The open decisions and risks are in [`09-open.md`](09-open.md). The measured limits of the method are in
[`../methodology/icm/05-limits.md`](../methodology/icm/05-limits.md). The recipe that applies these lessons
is in [`08-recipe.md`](08-recipe.md).
