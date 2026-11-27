# AGENTS.md — Machina Gygax

This is a public knowledge repository about a method and a harness. It is not a product tracker and it has no
private context. Read this file before editing.

## What this is
A field manual for human–agent software delivery: the ICM folder grammar, the seven-step process, the optional
judge, the agent roster, and the omp harness patterns that make it run.

## Where each fact lives
- The system and process: `docs/`.
- The grammar and the gate layer: `methodology/`.
- The harness: `omp/`.
- The onboarding kit: `onboarding/`.
- The tools: `tools/`.
- The examples: `examples/`.
- The templates: `templates/`.
- The comparative notes: `research/`.
- The original skills: `skills/`.
- The guided path: `learning/`.
- The deploy kits: `development/deploy/`.

## What an agent may do
- Read the repository and propose edits.
- Add a document, a tool, an example or a test that follows `CONTRIBUTING.md`.
- Run the checks listed below.
- Fix a broken link, a failing test or a factual error.

## What an agent may not do
- Add private project names, paths, tickets, screenshots or credentials.
- Add a second status table or a dashboard that stores its own truth.
- Weaken a test, a gate or an example to make a check pass.
- Put a concrete model selector in a role file; use a `modelRoles` alias.
- Claim a command ran when it was only read.
- Add a dependency to `tools/`; the standard library is the contract.

## Evidence
`reading` is not `execution`. A claim that a tool works carries the command and the observed output. An
example's implementation record must name a command that exists in the repository.

## Commands
```sh
python3 -m unittest discover -s tools/tests -v
python3 onboarding/test_kit.py
python3 scripts/check_links.py
python3 tools/icm_status.py --root examples/beacon validate
python3 tools/icm_gate.py --root examples/beacon --step 05
```

## Style
- English only.
- One fact, one home. Point to the path; do not copy the paragraph.
- Relative links only; `scripts/check_links.py` must pass.
- Tables for comparisons, fenced code for commands, no marketing.
- A new claim carries an evidence tag from `CONTRIBUTING.md`.

## When in doubt
Stop and ask. A blocked edit with a clear reason is better than a plausible change that erodes the method.
