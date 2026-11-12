# 1. Guiding, not asking from a blank page

## 1.1 The failure being fixed

A blank-box interaction has a shape:

> Owner: "what should we do next?" — Agent: "what would you like to build?" — Owner: *re-derives five
> minutes of context out loud* — Agent: *writes a plausible plan from generic knowledge*.

Three costs, all avoidable:

1. **Re-derivation.** The owner reconstructs state that already exists in the tree: which step is open, what
   was decided, what is blocked, what failed last time.
2. **Generic output.** With no derived state, the agent answers from the model's prior, not from the project.
   The result reads well and applies to nobody.
3. **Wrong unit of decision.** The owner is asked to *design* when they wanted to *decide*.

The guided interaction flips all three: the harness derives the state, writes the candidate artifact, and asks
one bounded question.

## 1.2 What "guided" concretely means

Five properties. Each one is exercised somewhere in the examples; the last column names the mechanism that
makes it mechanical rather than disciplined.

| Property | What it looks like | Mechanism |
| --- | --- | --- |
| **1. The state is derived before the question is asked** | a panel: current step, gate, freshness of its receipt, open issues, what is blocked and why | `tools/icm_status.py`; the conductor |
| **2. The artifact exists before the owner reads it** | the owner is shown a *written* decision, spec, slice or plan — not a topic to discuss | `01-grilling.md` → numbered points; `02-domain.md` → decision proposals |
| **3. Options come from declared facts** | candidates are the roles, paths and decisions that exist; the judge may order them, never invent them | `gates.json` `conduct.roles_by_step`; the role roster |
| **4. The question is bounded and single** | approve / reject / adjust one artifact, or choose among N named options — never "thoughts?" | `decide accepted|rejected|adjusted`; the requirement gate |
| **5. The answer is recorded with what was read** | receipt + decision pair; the record says which artifact and which verdict the owner had in front of them | `receipts.jsonl`; the decisions log |

The fifth property is what makes guiding *honest*. Without it, "guided" degrades into "the agent decided and
the owner nodded", and nobody can tell later which one happened.

## 1.3 Anatomy of a guided question

A guided question is a small structured object. Every bad interaction is missing one of the fields:

```
fact        what the tree says, with a path           (derived, not asked)
artifact    the proposal being judged, written out    (exists before the question)
options     named alternatives, each with a source    (declared, not invented)
default     what happens if the owner says nothing    (explicit, so silence is a choice)
consequence one line per option: what it costs/blocks (evidence, not vibes)
ask         exactly one decision                      (approve / reject / adjust / choose)
record      verdict + decision + what was read        (written next to the artifact)
```

Two examples, one from each end of the scale:

**Pocket — the requirement gate.** The fact is "no approved requirement covers this bookmark import." The
artifact is the requirement text with its observable acceptance. The options are approve, approve with a
change, reject with a reason. The default is: no code. The consequence is printed in `AGENTS.md`. The ask is
one decision. The record is a status flip plus the owner's literal quote in the decision log.

**Beacon — the epic grilling.** The fact is the reference material and the existing product decisions. The
artifact is `01-grilling.md` with numbered points, each already closed or explicitly open. The gate runs per
point ("is there an unmade choice inside?"), the owner reads the artifact, and `02-domain` turns the approved
points into proposals. The default is: no sprint starts. The record is `human_check: done` plus a receipt and
an `accepted` decision.

## 1.4 Guiding does not mean leading

The line is easy to blur, and blurring it is how a harness becomes a personality. Four rules:

1. **The proposal must be falsifiable.** Every claim in it carries a path or a measured result. A proposal the
   owner cannot check is not guidance, it is a pitch.
2. **"None of these" is always available.** A closed option set that cannot be refused is a trap. The record
   must accept a fourth answer: none, and why.
3. **The harness never answers its own question.** If the code can determine the answer, it must not ask; if
   only the owner can, it must not pre-fill the decision. The rigid version of this rule is already in place:
   the judge never writes a `status:`.
4. **Guidance is bounded by the gate.** The harness may propose the next step and the shape of the work; it
   may not pass the gate, close the sprint, or move a decision out of `_proposed/`.

## 1.5 Where the guidance is weakest

| Weakness | Why it persists | What would fix it |
| --- | --- | --- |
| The proposal is only as good as the derived state | derivation reads frontmatter and paths; it does not understand intent | a projection that includes the last receipt's findings and the open questions, not only statuses |
| Multi-step guidance becomes a queue of questions | each step asks one thing; the owner still does N reads | a *plan* artifact: one page with the next three steps and the single decision that unblocks all of them |
| The default is often implicit | "no sprint starts" is documented in prose, not printed at the question | make the default a required field of the question, shown next to the ask |
| Guidance ends at the artifact | after the decision, the next move is derived again from zero | a durable lead that carries the plan across sessions |

## 1.6 The transferable sentence

**Never present an empty form. Present the derived state, the written artifact, the declared options, the
default, and one question — then record what was read when the answer came.**

That sentence is the whole methodology of interaction; everything else in this region is an implementation
detail of it.

A public instance of the same shape, worth reading next to this document: Spec Kit's SDD chain, where the
spec is written before the plan, ambiguity is marked `[NEEDS CLARIFICATION]` instead of guessed, and
clarification is capped at five questions per pass.

**Next:** [`02-regions.md`](02-regions.md) for the org chart that decides who acts on the answer.
