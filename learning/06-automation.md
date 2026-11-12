# 06 — Automation

## Objective
Make the deterministic checks run without a human remembering them. A script that fails closed is worth more
than a checklist that depends on discipline.

## Read
- [`../methodology/gates/05-enforcement.md`](../methodology/gates/05-enforcement.md) §5.1–5.4.
- [`../tools/icm_status.py`](../tools/icm_status.py) and [`../tools/icm_gate.py`](../tools/icm_gate.py) `--help`.
- [`../omp/02-configuration.md`](../omp/02-configuration.md) §2.8 for approval modes.

## Do
1. Write `scripts/check.sh` at the repository root, next to `tools/`:
   ```sh
   #!/usr/bin/env sh
   set -eu
   python3 tools/icm_status.py --root my-project validate
   python3 tools/icm_status.py --root my-project status
   python3 tools/icm_gate.py --root my-project --step 03
   ```
2. Make it executable and run it. It must exit non-zero if validation or the gate fails.
3. Add a pre-commit hook (or a CI step) that runs `scripts/check.sh`. Keep it fast and model-free.
4. Add a `tool_call` hook that blocks writes to `.pace/gate/`, `receipts.jsonl`, `docs/decisions/accepted/` and
   the owner-only fields. Test it with a deliberate write.
5. Write one paragraph in `notes/06-automation.md` explaining what the script still cannot check, and who
   must check it.

## Verify
- Break a status on purpose (for example, `status: done` without `human_check: done`). `scripts/check.sh`
  must fail with a specific message. Restore it.
- Attempt to write `human_check: done` through the agent. The hook must block with a reason.
- Remove the hook and watch the write succeed, so you know the hook is what is doing the work.

## Reflect
- Which rule did you almost put in a prompt instead of a check?
- What did the hook miss on the first try?
- Is the script fast enough to run on every change? If not, what should move to CI?

## Check yourself
1. Why is a hook stronger than an instruction in `AGENTS.md`?
2. Why must the guard be field-level rather than file-level?
3. What does the script do when a tool is missing?

## Done when
`scripts/check.sh` fails closed, the hook blocks a protected write, and the note names the semantic checks
that remain human.

## Go deeper
Add a `tool_result` freshness check that runs the gate once per turn when an artifact changed. Explain why it
must fire once, not in a loop.
