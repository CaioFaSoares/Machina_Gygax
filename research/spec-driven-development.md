# Spec-driven development — write the artifact before the code

**Read:** 2026-11. **Status:** `reference`.

## The mechanism

Spec-driven development (SDD) is a chain of artifacts: a constitution (standing rules), a specification
(what and why), a clarification pass (bounded questions), a plan (how), tasks (vertical slices), and a
convergence step (does the delivery match the spec?). The spec is written before the plan, and ambiguity is
marked `[NEEDS CLARIFICATION]` instead of guessed.

The closest public instance is Spec Kit. Its useful constraints:

- **A constitution is a file**, not a vibe. It holds the non-negotiables.
- **Clarification is capped.** A pass asks at most five questions; the rest become explicit open items.
- **The plan is downstream of the spec.** A plan that changes the spec is a spec change, not a plan detail.
- **Tasks are vertical slices**, each with a criterion and a proof.
- **Convergence is a check**, not a vibe: compare the delivery to the spec and the plan.

## What is worth abstracting

| Primitive | Why it survives |
| --- | --- |
| Spec before plan | prevents a plan that solves the wrong problem elegantly |
| Explicit ambiguity | `[NEEDS CLARIFICATION]` is better than a plausible guess |
| Bounded clarification | protects the owner's attention; stops an infinite interview |
| A constitution | one home for the rules that must not be renegotiated per feature |
| Convergence check | the delivery is compared to the artifact, not to the memory of it |

## The tension

- A spec can become a second product: long, stale, and unread. The method needs a size limit and a gate.
- The chain assumes the spec is knowable before the code. Exploratory work needs a spike, not a fake spec.
- A constitution that is never amended becomes a fossil. It needs an owner and a supersession rule.
- The tooling can encourage ceremony: seven templates for a one-line change. The rigor level must be a
  decision.

## In this repository

The seven-step process is a spec-driven chain with a human gate at each step. `03-spec` is the spec;
`04-tickets` is the task breakdown; `06-review` is the convergence check. The difference is the explicit
`reading`/`execution` evidence rule and the optional machine gate.

## Source

- Spec Kit public documentation and templates, read at repository level.
