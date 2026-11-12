# 3. Judgment, not approval

## 3.1 What the judge is

A judge is a small, fast classifier that takes a **state** and a map of **named questions** and returns
the same keys with probabilities. It is not an agent. It does not write code, choose the next step, or
close a gate. Its only job is to make the owner's read cheaper by answering atomic questions about an
artifact before the owner sees it.

A useful judge has three primitives:

- `probability` — a value between 0 and 1 for one yes/no property;
- `choice` — probabilities over a closed set, plus confidence;
- `score` — a number with a legend.

The economics matter: a small classifier can cost fractions of a cent and answer in milliseconds. The
constraint is not cost; it is **latency in the critical path of the first turn**. That is why the gate is
never required for the turn to proceed, and why the default is `no judge` rather than a mandatory network
call.

## 3.2 The division of labor

The most important design rule in the whole method:

| The judge answers | Code answers |
| --- | --- |
| "Does this criterion name a proof?" | is the criterion count > 0 |
| "Does the point leave an unmade choice?" | which numbered items exist |
| "Is this claim unproven?" | did the command exit 0 |
| "Is this ticket covered by some other ticket?" (per criterion) | is every criterion number covered |
| "Which declared role fits this slice?" (`choice`) | is the role in the roster, is the file owned, is there a cycle |
| — | dates, existence, ordering, budget, arithmetic, ranking, tie |

Counting, order, existence, dates and ranking are code. A model that approximates a count is slower, more
expensive and less correct than a `len()`. Consequence: **every gate is a small pipeline**, not a prompt.

```
assemble state → run code checks → extract items → ask atomic questions → combine in code → verdict
```

## 3.3 The gates

Ten gates are enough for most software delivery. They are the same machine placed at different points.

| Gate | Step | What the judge answers | What code checks |
| --- | --- | --- | --- |
| `grilling` | 01 | per numbered point: an unmade choice left inside; a concrete decision | — |
| `domain` | 02 | per cited decision: Context explains a problem; Decision names one option | cited files exist; Context/Decision/Non-goals/Consequences filled; ≥ 2 options considered; glossary exists |
| `spec` | 03 | per criterion: a proof is named; no unit test is asked for | implementation target has root, runtime/toolchain, persistence, forbidden fallbacks, verification; cited decisions are accepted |
| `tickets` | 04 | per criterion: some ticket delivers it | every criterion covered; no file in two tickets; owner role in the roster; `Blocked by` targets exist; no cycle |
| `implementation` | 05 | per criterion: execution with observed result, not reading only; whole file: a claim without proof | verification commands at exit 0; measured file list |
| `fixes` | 06 | the `implementation` questions, over the fix tickets the loop closed | — |
| `review` | 06 | a finding without evidence; a finding without outcome | — |
| `handoff` | 07 | would a reader with no access to the session need what the text omits; is the mission clear; is execution claimed without proof | — |
| `state` | any | claims contradicted by the same text | statuses valid; `done` only with `human_check: done`; no `done` after an unfinished step |
| `options` | — | each option × each criterion | weighted score, ranking, tie |

Each gate declares **where its items come from** — a section regex, or the set of decision files cited by
the artifact. Item extraction is code, so a change in document shape breaks extraction loudly
(`pattern without an item` → `blocked`), never silently.

## 3.4 Verdict vocabulary

| Verdict | Meaning |
| --- | --- |
| `blocked` | tool, artifact, extraction or judge failure — **no usable judgment happened** |
| `findings` | there is a finding, or an answer is uncertain |
| `no_findings` | judgment ran and found nothing — **not approval** |
| `no_judge` | there is no driver installed. A first-class value, never rendered as `no_findings` |

Absence of judgment never produces a favorable verdict, never appears as `no_findings`, and never
disappears from the panel. Check it as `judge: <model> · calibrated: false` or `judge: none`.

The implementation loop's verdict is a different vocabulary, because it is code: `ok`, `retry`,
`blocked`. `ok` requires every verification at exit 0 **and** no criterion outside the clean band. A failed
test or an unproven criterion → `retry` with feedback assembled in code → after `max_iterations` (3) →
`blocked`.

## 3.5 What the judge never does

The list is short and every item is load-bearing:

1. **Never writes `status`**, never closes a step, never marks a sprint closed.
2. **Never generates artifact text.** It returns probabilities, not prose to paste.
3. **Never routes the loop.** At dispatch it *orders* declared candidates; code cuts the threshold and the
   owner picks the final role. The judge orders, the code routes, the owner decides.
4. **Never does arithmetic, dates, existence, counting or ranking.**
5. **Never sees the worker's conversation.** It judges artifacts, not dialogue.
6. **Never receives secrets.** The question "does this contain a credential?" belongs to a local stage,
   because answering it requires receiving the secret — and receiving it is the damage.
7. **Never gets more context than the question needs.** Unrelated material in the state costs accuracy.
   Budget: 64k for state + questions, 32k for state + the longest question.

## 3.6 The gate as a dataset

Every human check records `(verdict, human decision)`. The calibration loop:

```mermaid
flowchart LR
  R["receipt<br/>verdict + probabilities"] --> H["owner reads artifact<br/>reads receipt"]
  H --> D["decision<br/>accepted / rejected / adjusted"]
  D --> P["pair in receipts.jsonl"]
  P --> C{"enough pairs?"}
  C -->|no| A["findings are leads to read,<br/>not reasons to block"]
  C -->|yes| T["calibrate threshold,<br/>then pin the judge version"]
```

State today in most projects: **not calibrated.** The uncertain band `[0.3, 0.7]` is a generic starting
range, not a measured one. While the pairs do not exist, a finding is a lead to read, not a reason to
block. Pinning a judge version matters because calibration belongs to the pair `(driver, version)`; a
threshold calibrated on one model says nothing about another.

## 3.7 Question design

A question is a boolean property of one text, not a request for an opinion.

| Rule | Bad | Good |
| --- | --- | --- |
| One property | "Is the spec complete, coherent and testable?" | "Does this criterion name a command or user action and the expected result?" |
| The text is named | "Is this good?" | "The text is one acceptance criterion. Does it …?" |
| The failure direction is explicit | no `bad_if` | `bad_if: "high"` for a property that must **not** be present; `"low"` for one that must |
| The unit is the artifact, not the author | "Did the agent do a good job?" | "Does the target record an executed command and its observed result?" |
| Answerable from the text alone | "Will this work in production?" | "Does the text name the persistence mechanism?" |

`bad_if` semantics are easy to invert. If `value` is the probability that the property is true:

- `bad_if: "high"` means "true is bad" (for example, "asks for unit tests");
- `bad_if: "low"` means "true is good" (for example, "names a proof").

Three consequences:

- **A compound question cannot be calibrated.** If two properties share an id, a rejection cannot tell
  which one drove it.
- **A question that asks for a count belongs in code.**
- **A question without a negative case is suspect.** If no plausible artifact could ever score low, the
  question is ceremony.

## 3.8 Failure modes observed in production

| Case | What happened | Rule that came out |
| --- | --- | --- |
| **Placeholder regex bug** | A gate flagged a valid decision from a code check, not from the judge — the regex for "placeholder" matched legitimate content. | A false finding from **code** is cheaper to fix than one from the model. When a finding looks wrong, read the check before the probability. |
| **`cat` read as "reading only"** | A criterion was satisfied by `cat`, and the judge called it reading-only. | The question's wording is the real bug surface; it is the one file the owner must review. |
| **Global `UNCERTAIN` blocked a ticket** | A global question scored below the band, the loop retried three times with no file change, then blocked. | A global question below the band is **advice**; a retry with no measured change must stop as `blocked` instead of spinning. |
| **`handoff` gate always flags** | A question scored high on every handoff because it conflated "cites paths" with "needs session memory". | A gate that fires on 100% of items has zero information. Reword or retire it — never keep it as noise. |
| **Judge reading intent** | The judge answered the literal question and the human answer key was wrong. | Write questions literally; split negations into two atomic questions and combine in code. |
| **Language divergence** | Two languages produced 4/5 agreement with no confidence bias. | Running both languages is a **question-ambiguity detector**, not a translation step. |

## 3.9 Privacy and blast radius

The state leaves the machine for the judge. Artifacts carry product decisions and code; zero-data-retention
may exist only on an enterprise plan. Consequences:

- Step files and handovers **must not carry secrets, credentials or personal data** beyond what the product
  documents already hold.
- A gate's state is derived from the tree, so **the judged content is auditable** before it is sent.
- The designed answer for private projects is a port with drivers: remote judge, a local scorer, or
  **none**. The local path does not need network; it gives scores without calibration, so the band must be
  wider and the cut more conservative. The `none` state is what makes removal safe: the controller still
  conducts, measures, records and dispatches, and the panel shows `judge: none`.
- A local privacy audit ("does this contain a secret?") is still a human rule in most projects, not a
  control. Do not present it as one.

The repository's `tools/icm_gate.py` is deliberately model-free: the deterministic half of the gate is the
part you can run in an air-gapped environment. Add a judge only when the owner's reading time is the
constraint, and keep the `none` path working.

## What this does not cover

The calibration study, which no public project in this repository has completed. The limits and the open
questions are in [`../methodology/icm/05-limits.md`](../methodology/icm/05-limits.md). The next file,
[`04-agents.md`](04-agents.md), describes the roles that do the work.
