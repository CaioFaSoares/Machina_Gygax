# Project reference — {{NAME}}

> **Generated on** {{DATE}} · **mode** {{MODE}} · **version** {{VERSION}} · **slug** `{{SLUG}}`.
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
| Project | {{NAME}} |
| Observable result | {{RESULT}} |
| Delivery type | {{TYPE}} |
| Stack | {{STACK}} |
| Already exists? | {{EXISTS}} |
| Who approves | {{APPROVER}} |
| Team | {{TEAM}} |
| Dominant risk | {{RISK}} |
| Rigor | {{RIGOR}} → level **{{LEVEL}}** |
| Agent tool | {{TOOL}} |
| Status home | {{STATUS_HOME}} |
| Deadline / cadence | {{DEADLINE}} |
| Privacy | {{PRIVACY}} |
| First deliverable | {{FIRST_DELIVERY}} |
| Verification | {{VERIFICATION}} |
| Out of scope | {{OUT_OF_SCOPE}} |

## 2. The result, before the technology

**Observable result:** {{RESULT}}

**First slice:** {{FIRST_DELIVERY}}

If the first slice is not observable by someone outside the project, the first act is not to code: rewrite the
sentence until it describes an action and a result. The stack comes after.

## 3. Recommended shape

{{FORM}}

### 3.1 Tree

{{TREE}}

### 3.2 Minimum roles

{{ROLES}}

> A role is an authority contract, not a personality. The model is configuration, not part of the role. For
> **{{RIGOR}}** rigor, the roles above are the minimum; add another only when there is real parallel work or a
> review the current role cannot perform.

## 4. The seven steps in your case

{{GATES}}

> `not-applicable` keeps the file with one line of reason. Never delete the step. If the condition changes, it
> returns.

## 5. Verification and evidence

{{VERIFICATION_SECTION}}

**Evidence rule:** every claim that something works needs an executed command and an observed result, or a user
action with a described outcome. "I read the code" is `reading`, not `execution`.

## 6. Risk and alerts

{{RISK_SECTION}}

## 7. First sprint

{{FIRST_SPRINT}}

## 8. Questions to start

{{QUESTIONS}}

## 9. First-session checklist

{{CHECKLIST}}

## 10. Readings in this repository

{{READINGS}}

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

{{NEXT_ACTS}}

## 13. Scaffold

{{SCAFFOLD_NOTE}}

## 14. Change log

| Date | What changed | Why |
| --- | --- | --- |
| {{DATE}} | reference generated ({{MODE}}) | first version |

> Update this table when the result, the stack, the risk, the rigor or the first deliverable changes. A stale
> reference is worse than none: it gives confidence to a decision that has already changed.
