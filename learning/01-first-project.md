# 01 — Your first project

## Objective
Create the smallest project skeleton that a second person can read: `AGENTS.md`, `docs/PROCESS.md`, one epic,
one sprint, and the first grilling. No code yet.

## Read
- [`../onboarding/03-assembly.md`](../onboarding/03-assembly.md) §3, acts 1–6.
- [`../templates/AGENTS.md`](../templates/AGENTS.md) and [`../templates/PROCESS.md`](../templates/PROCESS.md).
- [`../examples/beacon/AGENTS.md`](../examples/beacon/AGENTS.md) for a filled example.

## Do
1. Choose a small project with a result you can observe in a week. Write the result in one sentence.
2. Create a directory `my-project/` with:
   - `AGENTS.md` (under 60 lines; it routes);
   - `docs/PROCESS.md` (the seven steps, owner and gate);
   - `docs/decisions/{_proposed,accepted,_rejected}/`;
   - `.pace/epics/e01-<slug>/README.md`, `01-grilling.md`, `02-domain.md`;
   - `.pace/epics/e01-<slug>/sprints/s01-<slug>/CONTEXT.md` plus the five step files.
3. Fill the epic card: observable result, proof, non-goals.
4. Fill `01-grilling.md` with at least three decisions, two discards and two open questions. Give each
   decision an origin (a quote, a document, a measurement).
5. Leave the sprint `status: conditional` with an artifact condition. Do not open it.

## Verify
```sh
python3 tools/icm_status.py --root my-project validate
python3 tools/icm_status.py --root my-project next
```

The validator must be clean. The next act must be `01-grilling` or `02-domain`, not a sprint step.

## Reflect
- Which decision was hardest to write with an origin? Why?
- Did you catch yourself writing a hypothesis as a decision?
- Is the observable result one sentence? If not, what is still fuzzy?

## Check yourself
1. Why does the epic own `01` and `02` instead of every sprint?
2. What makes `conditional` different from `open`?
3. Why is a `not-applicable` step kept instead of deleted?

## Done when
The tree validates, the grilling has decisions/discards/open questions with origins, and the sprint is
`conditional` and unopened.

## Go deeper
Write the `02-domain` decision proposals as one file per decision. Do not put a status field in a decision file;
the folder is the status.
