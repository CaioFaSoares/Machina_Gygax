# 00 — Orientation

## Objective
Explain, in your own words, the problem the method solves and the five layers that answer it. You are not
learning commands yet; you are learning what to look for.

## Read
- [`../README.md`](../README.md) — the system in one page.
- [`../docs/01-system.md`](../docs/01-system.md) — the five layers and the loop.
- [`../docs/07-lessons.md`](../docs/07-lessons.md) §7.1–7.2 — what works and what is not proven.

## Do
Write `notes/00-orientation.md` with:

1. A one-paragraph description of a project you might run through this method. Name the observable result, not
   the technology.
2. The five layers in your own words. For each, one sentence on what would break without it.
3. Three things an agent must *not* be able to do in your project.
4. One thing you are unsure about. Mark it `open`.

## Verify
Read your paragraph to someone (or to the duck). Can they say what a person will be able to do when the
project is done? If not, rewrite the paragraph. The test is observable behavior, not a feature list.

## Reflect
- Which layer is missing in the way you work today?
- Which invariant feels like overhead? What failure is it preventing?
- What would you need to see to trust an agent's "done"?

## Check yourself
1. What is the difference between the structure being the orchestration and a framework being the
   orchestration?
2. Why is "state is derived" stronger than "state is stored"?
3. What does the owner decide that no agent may decide?

## Done when
`notes/00-orientation.md` exists, the observable result is a sentence a stranger can understand, and the three
prohibitions are specific enough to test.

## Go deeper
Read [`../methodology/icm/01-method.md`](../methodology/icm/01-method.md) and write down the one default you
would break on purpose, and why.
