# research — comparative notes, not a plan

This directory holds short cards about other systems: what they do, which primitive is worth abstracting, and
what tension remains. A card is not an endorsement, a roadmap or a decision. Its status changes only when
someone observes the behavior in use.

Each card answers three questions:

1. What is the mechanism?
2. What is worth stealing, independent of the vendor?
3. What breaks if you copy it without the context?

## Cards

| Card | Subject | Why it is here |
| --- | --- | --- |
| [`harness-design.md`](harness-design.md) | the harness as the variable, not the model | grounds the design of the `omp/` layer and the method's improvement loop |
| [`durable-agents.md`](durable-agents.md) | checkpoints, inboxes, replay safety | grounds `methodology/04-durable-teams.md` and the Relay example |
| [`spec-driven-development.md`](spec-driven-development.md) | spec → clarify → plan → tasks | the closest public instance of the guided-artifact idea |
| [`skill-libraries.md`](skill-libraries.md) | `SKILL.md` as a file-as-data capability | grounds the `skills/` layer and the discovery rules |
| [`judgment-models.md`](judgment-models.md) | small classifiers as gates | grounds `docs/03-judgment.md` and the calibration question |

## The rule for adding a card

- Name the source and the date read.
- State the mechanism in your own words.
- State one tension. A card without a tension is marketing.
- Mark what is `[doc]`, `[run]` or `[INFERENCE]`.
- Do not copy a vendor's benchmark as if it transferred to a live product.
- Do not let a card become a plan. If it changes a decision, write a decision file.

## What this directory is not

- Not a vendor comparison. The cards are not scored.
- Not a reading list of everything. It is the subset that changed a design choice.
- Not current. Each card names the date it was read; assume the world moved.
