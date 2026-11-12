# Project reference — Beacon

> **Generated on** 2026-11-11 · **mode** answers · **version** 1.0 · **slug** `beacon`.
> **Nature:** a working document generated from the questionnaire. It is not a gate, it does not open a sprint,
> and it does not replace the grammar in `methodology/05-icm.md`. If a recommendation does not fit, edit it
> and record why in §14.

## 0. How to use this document

1. Read §1 and confirm the answers are right.
2. Read §3 and §4 to understand the shape and the gates for **your** case.
3. Use §7 as the first-sprint plan.
4. Use §8 in the grilling conversation.
5. Mark §9 when you start; update §14 when something changes.
6. If you used the scaffold, review every file before treating the assembly as done.

**Rule:** the document recommends; the owner decides. Anything marked `TODO` is yours.

## 1. Answer snapshot

| Field | Answer |
| --- | --- |
| Project | Beacon |
| Observable result | a support agent can create a ticket, list the queue and see that the service is healthy |
| Delivery type | web |
| Stack | Python 3.10+ standard library; in-memory store; no deploy |
| Already exists? | prototype |
| Who approves | owner |
| Team | one full-stack person, with a read-only reviewer |
| Dominant risk | quality |
| Rigor | standard → level **standard (L1–L2)** |
| Agent tool | omp |
| Status home | tree |
| Deadline / cadence | one week; review after the first slice |
| Privacy | external |
| First deliverable | GET /health, POST /tickets, GET /tickets with validation and a smoke script |
| Verification | python3 -m unittest discover -s app/tests -v && python3 app/scripts/smoke.py |
| Out of scope | authentication, attachments, notifications, a database, a UI |

## 2. The result, before the technology

**Observable result:** a support agent can create a ticket, list the queue and see that the service is healthy

**First slice:** GET /health, POST /tickets, GET /tickets with validation and a smoke script

If the first slice is not observable by someone outside the project, the first act is not to code: rewrite the
sentence until it describes an action and a result. The stack comes after.

## 3. Recommended shape

A **standard pipeline**: epic and sprint levels, five roles, all seven steps, and one human gate per step. A deterministic gate is recommended; a judge is optional.

### 3.1 Tree

```text
beacon/
  AGENTS.md
  docs/
    PROCESS.md
    product.md
    glossary.md
    decisions/{_proposed,accepted,_rejected}/ + log.md
  .pace/
    epics/e01-beacon/
      README.md
      01-grilling.md
      02-domain.md
      receipts.jsonl
      sprints/s01-beacon/
        CONTEXT.md
        03-spec.md … 07-handoff.md
        receipts.jsonl
    handovers/
    agents/
```

### 3.2 Minimum roles

| Role | Purpose | Tools |
| --- | --- | --- |
| `00-lead` | routes work, integrates, writes proposals | `read, grep, glob, task, write` |
| `01-reviewer` | independent decision/delivery review | `read, grep, glob` |
| `20-architecture` | coherence between epic, spec, decisions and glossary | `read, grep, glob` |
| `42-implementer` | implements one slice inside its files | `read, grep, glob, bash, edit, write` |
| `60-reviewer` | delivery verdict against criteria and evidence | `read, grep, glob` |

A role is an authority contract, not a persona. The model is configuration, not part of the role. Every role carries its prohibitions and its return format.

> A role is an authority contract, not a personality. The model is configuration, not part of the role. For
> **standard** rigor, the roles above are the minimum; add another only when there is real parallel work or a
> review the current role cannot perform.

## 4. The seven steps in your case

| Step | Output | Gate | This project |
| --- | --- | --- | --- |
| `01-grilling` | decisions, discards, open questions | the owner recognizes the decisions as theirs | required |
| `02-domain` | decisions and glossary | terms and consequences | required |
| `03-spec` | numbered criteria and implementation target | scope, proof, forbidden fallbacks | required |
| `04-tickets` | vertical slices with owners and edges | granularity and blocks | required |
| `05-implementation` | code and evidence per criterion | the real path was exercised | required |
| `06-review` | verdicts and how findings were handled | the owner accepts the handling | required |
| `07-handoff` | passage without the conversation | resumable without the chat | required |

A step that does not apply keeps its file with `status: not-applicable` and one line of reason. It is never deleted.

> `not-applicable` keeps the file with one line of reason. Never delete the step. If the condition changes, it
> returns.

## 5. Verification and evidence

**Declared verification:** python3 -m unittest discover -s app/tests -v && python3 app/scripts/smoke.py

For a **web** delivery, the proof is usually the real browser flow + an e2e test of the critical journey + accessibility. A screenshot, a help text or a compiling build is not proof: a static screenshot.

The first act is to confirm that the command exists and fails for the right reason. If it does not, the spec is not ready.

**Privacy:** the judged text may leave the machine. Keep secrets, credentials and personal data out of specs, issues and receipts.

**Evidence rule:** every claim that something works needs an executed command and an observed result, or a user
action with a described outcome. "I read the code" is `reading`, not `execution`.

## 6. Risk and alerts

**Dominant risk:** `quality` — strong criteria, independent review, e2e of the critical journey.

Questions this risk makes mandatory:
- Which journey is critical enough for an e2e test?
- What would make you reject a delivery that meets the criteria?

## 7. First sprint

1. **Confirm the result:** a support agent can create a ticket, list the queue and see that the service is healthy
2. **Write `01-grilling`:** decisions, discards and open questions for the first slice (GET /health, POST /tickets, GET /tickets with validation and a smoke script).
3. **Write `02-domain`:** one decision per file; record the stack and the data contract.
4. **Write `03-spec`:** numbered criteria, each with a proof. Declare the verification command.
5. **Write `04-tickets`:** split into vertical slices; name the owner and the files.
6. **Ask the owner to open the sprint:** `conditional` is not `open`.
7. **Implement one ticket at a time:** record command + observed result.
8. **Review and handoff:** a zero-context reader must be able to continue.

## 8. Questions to start

| Who | Question |
| --- | --- |
| Owner | What does a person do when this is done? |
| Owner | What would make you reject a delivery that meets the criteria? |
| Owner | Who can say no, alone? |
| Product | What is the first vertical slice, end to end? |
| Product | What is out of scope in this cycle? |
| Technical | What command or action proves the web surface? |
| Technical | What is missing on this machine that would block the first slice? |
| Risk | Which journey is critical enough for an e2e test? |

## 9. First-session checklist

- [ ] I can state the observable result in one sentence.
- [ ] I know who approves and who executes (owner).
- [ ] I chose one status home (tree).
- [ ] `AGENTS.md` exists and routes; it does not declare status.
- [ ] `docs/PROCESS.md` names the seven steps and the owner.
- [ ] The first `01-grilling` has decisions, discards and open questions with origins.
- [ ] The first slice has a declared verification command.
- [ ] I know what I will not do in this cycle.
- [ ] I know where the handoff goes.

## 10. Readings in this repository

- [`docs/01-system.md`](../../docs/01-system.md) — the five layers and the loop.
- [`docs/05-process.md`](../../docs/05-process.md) — the seven steps.
- [`methodology/05-icm.md`](../../methodology/05-icm.md) — the folder grammar.
- [`methodology/gates/README.md`](../../methodology/gates/README.md) — the machine gate.
- [`omp/README.md`](../../omp/README.md) — the harness.
- [`examples/beacon/README.md`](../../examples/beacon/README.md) — a complete standard-rigor tree.
- [`examples/pocket/README.md`](../../examples/pocket/README.md) — a light-rigor tree.

## 11. What not to do

- **Do not open a sprint before `01` and `02` have `human_check: done`.** `conditional` is a promise; opening
  is the owner's act.
- **Do not write `done`, `human_check: done`, `state: delivered` or close an issue to unblock yourself.** The
  gate is the authority; if you bypass it, the method loses its meaning.
- **Do not create a second tracker.** The chosen status home is the only one.
- **Do not copy the spec into the card.** The card points; the spec is the home of the criterion.
- **Do not invent a candidate, a path or a decision.** Use what exists; if it is missing, record an open
  question.
- **Do not ask the model what code can count.** Counting, hashing, status and validation are code.
- **Do not call "delivered" something that is only on disk.** The working tree is not an acceptance.
- **Do not publish data or secrets** that §1 marks as restricted.

## 12. Next acts

1. Inventory what exists, decide what to keep, and pick the next change.
2. Conduct the first grilling; do not open a sprint before `01` and `02` are accepted.
3. Write the first spec and declare its verification command.
4. Run the first slice; record command + observed result, not a narrative.

## 13. Scaffold

No scaffold was requested. Use `--scaffold <path>` to create one.

## 14. Change log

| Date | What changed | Why |
| --- | --- | --- |
| 2026-11-11 | reference generated (answers) | first version |

> Update this table when the result, the stack, the risk, the rigor or the first deliverable changes. A stale
> reference is worse than none: it gives confidence to a decision that has already changed.
