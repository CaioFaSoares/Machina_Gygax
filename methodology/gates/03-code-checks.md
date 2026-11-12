# 3. The checks that must not be model questions

If a property can be counted, compared or found in a file, it is code. Asking a model to count is slower,
more expensive and less correct. This file lists the checks that belong in the deterministic half of the
gate, with the failure each one prevents.

## 3.1 State validation

| Check | Rule | Failure it prevents |
| --- | --- | --- |
| `state_enums` | every status is a member of its enum | a typo that makes a step invisible to the derivation |
| `state_parents` | every step's `sprint:`/`epic:` points at an existing card | an orphan step that looks done |
| `state_done_requires_human` | `status: done` requires `human_check: done` | an agent closing its own gate |
| `state_order` | no `done` step after an unfinished one | a workflow that skips a step but looks green |
| `state_closed_sprint` | a `closed` sprint has every step finished | a closed sprint with abandoned work |
| `state_decision_folders` | a decision file is in exactly one folder | a decision that is both proposed and accepted |
| `state_artifact_name` | the step id matches the file name | a card that lies about its position |

These are cheap and exact. Run them on every gate, not only on the state gate.

## 3.2 Spec checks

| Check | Rule | Failure it prevents |
| --- | --- | --- |
| `spec_target` | the implementation target names root, runtime/toolchain, persistence, forbidden fallbacks and verification | an implementation that invents its own stack |
| `spec_criteria_count` | at least one numbered criterion exists | an empty spec with a green check |
| `spec_criterion_proof` | every criterion names a command or a user action and the expected result | a criterion that cannot fail |
| `spec_no_unit_test_demand` | a criterion does not ask for unit tests of a function/helper/mapper/component/wiring | a test policy that contradicts the gate |
| `spec_cited_decisions_accepted` | every cited decision is in `accepted/` | a spec built on a rejected decision |

The proof check is a heuristic in code (it looks for a command or an action and a result), and the judge
reads the meaning. The code check catches the obvious empty case; the judge catches the plausible-but-vague
one.

## 3.3 Ticket checks

| Check | Rule | Failure it prevents |
| --- | --- | --- |
| `tickets_cover_criteria` | every criterion number appears in some ticket's `Covers` | a criterion nobody delivers |
| `tickets_one_writer` | no `Files:` path appears in two tickets | two agents editing one file |
| `tickets_roles` | every `Owner` exists in the roster | a ticket assigned to a role that does not exist |
| `tickets_done_when` | every ticket has an observable `Done when` | a ticket that can never be closed |
| `tickets_edges` | every `Blocked by` target exists | a dependency on a phantom ticket |
| `tickets_acyclic` | the blocking graph has no cycle | a loop that can never start |
| `tickets_size` | a ticket declares at most one vertical slice | a "ticket" that is the whole sprint |

One file in two tickets is a finding even when the two tickets are in different sprints, because the second
sprint can start while the first is still open.

## 3.4 Implementation checks

| Check | Rule | Failure it prevents |
| --- | --- | --- |
| `impl_evidence_per_criterion` | every criterion has a command and an observed result | a criterion marked done from reading |
| `impl_command_exists` | a verification command whose prerequisite does not exist is `skipped`, not passed | a green gate over an unbuilt target |
| `impl_exit_code` | the recorded result includes an exit code or an equivalent observable | "it worked" with no measurement |
| `impl_no_protected_write` | the measured file list contains no protected path | an agent editing the gate |
| `impl_owned_files` | the measured file list is a subset of the ticket's `Files:` | a subagent writing outside its slice |
| `impl_no_commit` | the loop did not commit, tag or push | an agent taking an owner's act |
| `impl_diff_size` | the measured diff is not empty when the ticket claims a change | a no-op iteration that "passed" |

The loop measures the disk before and after. The subagent's prose is not evidence; the measured file list
and the verification output are.

## 3.5 Review and handoff checks

| Check | Rule | Failure it prevents |
| --- | --- | --- |
| `review_finding_evidence` | every finding has a `file:line`, a command or an observed result | a finding that cannot be checked |
| `review_finding_outcome` | every finding says how it was handled: fixed, ticketed, rejected with reason | a finding that disappears |
| `handoff_required_sections` | where it stopped, what is open, decisions, traps, next act | a handoff that needs the chat |
| `handoff_no_unproven_claim` | a claim of execution carries a command and result | a narrative that reads like evidence |
| `handoff_paths_resolve` | every path cited exists | a handoff that sends the reader to a dead end |

The handoff gate is a good example of the split: the code checks the sections and the paths; the judge asks
whether a reader with no session would need something the text omits.

## 3.6 Placeholder and template checks

| Check | Rule | Failure it prevents |
| --- | --- | --- |
| `placeholder_free` | no `{one sentence}`, `{{TOKEN}}`, `TODO`, `TBD` in a final artifact | a template masquerading as an output |
| `template_not_artifact` | a file under `_templates/` is not cited as an artifact | a blank page accepted as a decision |
| `empty_section` | a required section has content, not only a heading | a section that exists but says nothing |
| `link_resolves` | every relative link resolves | a workspace that rots silently |

A placeholder check is intentionally dumb. Its value is that it is exact and cheap, and it catches the case a
reader forgives.

## 3.7 Checks that should stay with the judge

Do not move these into code:

- whether a decision is coherent with the problem it claims to solve;
- whether a criterion's proof actually exercises the criterion;
- whether a review finding is substantively correct;
- whether a handoff would be sufficient for a reader who lacks the session;
- whether an option is a good fit for a declared criterion.

These are semantic. Code can check that a proof *exists*; it cannot check that the proof is *the right one*.
The judge is advisory on the semantic half; the owner decides.

## 3.8 A note on false findings

A code check can be wrong. When a finding looks wrong, read the check before the probability. In the recorded
false positive, the model was right and the regex was wrong. A false finding from code is cheaper to fix than
one from the model, but it is still a defect: it teaches the owner to ignore the gate.

Every check should have a negative fixture: an artifact that must fail. A check that has never failed is a
check nobody has tested.

**Next:** [`04-receipts.md`](04-receipts.md).
