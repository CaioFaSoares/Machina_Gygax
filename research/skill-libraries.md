# Skill libraries — `SKILL.md` as a capability

**Read:** 2026-11. **Status:** `using` (the format, not a scraped library).

## The mechanism

A skill is a directory with a `SKILL.md` at its root. The frontmatter declares a `name` and a `description`
that says **when to use it**; the body holds the procedure, and longer material lives in `references/` that is
loaded on demand. The harness discovers skills from the project and the user config, exposes the descriptions
in the tool surface, and loads the body only when the task matches.

Two properties matter:

- **The trigger is the description.** A skill that describes what it *is* is harder to select than one that
  describes when to use it.
- **Loading is lazy.** The full procedure does not consume context until it is relevant.

## What is worth abstracting

| Primitive | Why it survives |
| --- | --- |
| `SKILL.md` with a when-to-use description | the model can select without reading the body |
| `references/` loaded on demand | the context budget stays small |
| One directory per skill | discovery, copy and review are trivial |
| Human-invoked skills | `disable-model-invocation: true` removes the capability from the agent entirely |
| A provenance note for variants | a copy without a source is debt |

## The tension

- A scraped library accumulates duplicates, stale APIs, local paths and license ambiguity. Curation is the
  work, not the scrape.
- A skill is an execution layer, not a method layer. It can accelerate a task; it cannot replace a gate, a
  ticket or a decision.
- A skill that is always loaded is a second system prompt. Keep it small and lazy.
- A skill that cannot fail is a suggestion. If it matters, pair it with a check.

## In this repository

`skills/` contains four original skills written for this method: conduct, review, session forensics and
dispatch. They are deliberately small and cite the files they need. The directory is not a mirror of any
public or private skill marketplace.

## Source

- omp skill discovery docs (`omp read omp://skills.md`).
- The public Agent Skills convention (`SKILL.md` with name/description, references loaded on demand).
