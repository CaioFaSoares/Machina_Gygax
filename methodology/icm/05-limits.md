# 5. Limits, failure modes, and what is not proven

A method document that only lists invariants transfers the problem to the next person. This one lists where
ICM loses, what the examples actually measure, and which claims remain unproven.

## 5.1 When not to use it

| Situation | Why ICM is the wrong tool |
| --- | --- |
| **One-line work** — typo, version bump, `z-index` | seven folders for a one-line change is ceremony; commit and move |
| **Real-time multi-agent collaboration** | the method has no leases, no concurrent writers, no conflict resolution |
| **High-concurrency multi-user serving** | state on disk is not a transactional store |
| **Automated mid-pipeline branching** | a person (or a named check) decides at each boundary; automatic branching needs framework code |
| **Work with no decision inside** | the process exists to protect decisions from being lost or invented; without decisions it is overhead |
| **A process that has not repeated yet** | build the pipeline after the second real run, not before the first |

The ladder is the useful summary: chat → saved prompt/skill → folders and one agent. Only climb when the rung
below is genuinely automated and repeating. "A workspace for a thing done twice is scaffolding, not
architecture."

## 5.2 Failure modes observed

### 5.2.1 The gate is honored in form, not in substance

A card may record "skills called: —" and a process-debt section stating that the human authorized publication
in conversation but the record was born outside the skill. The substance was honored; the form was not. The
response is the right one: record the bypass. A bypass that is written down is information; a silent one is
corruption. But it also shows the limit of a documentary gate: it cannot distinguish "the human approved" from
"the agent proceeded and the human later agreed".

### 5.2.2 The gate becomes a reading aid, not a veto

A log with verdicts and owner decisions can show many `accepted` and zero `rejected`. That is the important
number. The gate is being read, and its findings are acted on before acceptance, but no receipt has been
rejected, so there is **no evidence that a finding was wrong**. The threshold is a default, not a calibrated
instrument.

This is not a failure of the gate. It is a failure of the evidence: a gate that only ever agrees cannot be
distinguished from a rubber stamp by its own log.

### 5.2.3 Status drift through a convenience index

A convenience index is not source state. The moment someone edits the index to "fix" a status, the workspace
has two truths. The rule is not "keep the index accurate"; it is "the index is generated or it is wrong".

Same failure with a dashboard, a status table or a project board that is not the artifact.

### 5.2.4 The contract is copied into the card

A run card that copies the contract's process section looks complete and is already stale. The card should be
short: status, result, skills called, handovers, links. The contract is the stable home.

### 5.2.5 A missing tool becomes a fallback

A missing tool is `blocked`, not a reason to switch language, add a second runtime, or implement an
approximation in a different directory. The failure is tempting because a fallback lets the run continue; the
consequence is that the artifact no longer proves the declared target, and the verification is measuring a
different system.

### 5.2.6 Over-structure

A three-step process expanded to seven empty folders, a roster of 21 roles activated in full, a `CONTEXT.md`
for a folder with one file. The cost is not only time: every empty folder is a question the next agent has to
answer, and every unused role is a dispatch decision that produces nothing. Scaffold the smallest structure
that carries the work.

### 5.2.7 The template masquerades as an artifact

A section containing `{one sentence}` or `{store, or none}` looks filled to a reader and is empty to a
process. A mechanical placeholder check catches it; a documentary process usually does not. If a template can
be mistaken for an output, the check must include a mechanical test.

### 5.2.8 Judged text is not private

The artifact leaves the machine for the judge. Step files and issues must not carry secrets, credentials or
personal data beyond what the product documents already hold. A local judge reduces the exposure; it does not
remove the need for the rule.

## 5.3 What is measured, and what is not

| Claim | Evidence | Status |
| --- | --- | --- |
| The pipeline ran end to end in more than one delivery type | the four examples, each with a runnable verification | `[run]` observed at example scale |
| The human gate can be enforced by code | the field-level guard design; `tools/icm_gate.py` for the deterministic half | `[code]` implemented; bypass attempts not exhaustively tested |
| Receipts make freshness derivable | the hash map and the `freshness()` design | `[code]` implemented in the reference; no end-to-end test of every state |
| The judge improves the owner's reading | design reasoning and the failure modes above | `[INFERENCE]` correlation, not a controlled comparison |
| The judge's thresholds are calibrated | no rejected receipts; `calibrated: false` | **not measured** |
| ICM reduces defect rate or delivery time | no controlled study | **not measured** |
| A step's context stays under ~8k tokens | the recommendation; no instrument | `[INFERENCE]` |
| The method generalizes beyond this team | four synthetic examples, one lineage, one author | **not established** |

The method is a design argument, not a benchmark. The evidence is stronger on "the artifacts exist and were
used" and weaker on "the method causes better outcomes".

## 5.4 Open questions

1. **How is the judge calibrated?** The receipt/decision pair is the raw material: a rejected finding is a
   negative example, an accepted one a positive. Nobody has run the calibration loop publicly. Until then,
   `calibrated: false` is the honest field.
2. **Is a check a gate?** The general method allows a script or a model to pass the check. This variant
   separates the machine check (advisory) from the owner gate (authority). The separation is clearer, but it
   doubles the vocabulary; a project that only needs a script may not need the second word.
3. **Who owns a criterion that spans two regions?** The reference tree proves the whole criterion with the
   integrated verification, not by giving one region the criterion. That is a workaround, not a theory of
   cross-region gates.
4. **Is `docs/` part of the same grammar?** Decisions are (folder = status); `product.md` and the glossary are
   living documents with no status. The boundary is stated but not derived.
5. **How does ICM coexist with durable teammates?** A durable agent has its own memory and schedule; ICM
   assumes the artifact is the memory. The two can coexist if the durable agent reads/writes the tree, but no
   public example has run that combination long enough to show where the state diverges.
6. **What is the smallest viable workspace?** Three steps (`01`, `04`, `07`) may pay for themselves. That is a
   hypothesis from one team, not a measured threshold.

## 5.5 What the method guarantees, and what it does not

**Guarantees, by construction:**

- a decision has a home, and its status is its folder or a field in its own file;
- a step that claims to be done has a human check (in this variant) or a named check (in the general method);
- a machine verdict can be replayed against the bytes it read;
- a stale artifact is visible without asking anyone;
- a new session can resume from the tree, not from the conversation.

**Does not guarantee:**

- that the decision was good;
- that the spec covers the real requirement;
- that the verification command exercises the criterion;
- that the judge's probability is right;
- that the owner read carefully;
- that the process is faster than a competent person with a good memory.

The last point is the honest boundary. ICM protects judgment from being lost, invented or attributed to the
wrong person. It does not replace judgment, and it does not make a bad process good — it makes a good process
inspectable.

## 5.6 What would change our mind

- **A rejected-receipt corpus.** If the owner rejects a finding and the artifact was in fact fine, the
  question or threshold is wrong. Ten such cases would be enough to recalibrate one gate.
- **A second team running the same contracts without the original author.** The transplant recipe exists; the
  independent run does not.
- **A comparison on a real project.** Same work, two processes, defect and rework measured. Expensive and
  rare; without it, the benefit claim stays a design argument.
- **A failure of the state derivation under concurrency.** If two writers can produce a tree that the validator
  calls valid while the work is duplicated, the "one writer per file" rule needs an enforcement stronger than
  a ticket field.

Until one of those arrives, the right posture is the one the documents already use: the structure is
trustworthy where it is derived and enforced, and the judgment is the owner's.

**Next:** [`../gates/README.md`](../gates/README.md) for the machine half, or
[`../../docs/09-open.md`](../../docs/09-open.md) for the open decisions.
