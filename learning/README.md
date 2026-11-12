# learning — the path from reader to operator

This is a doing path, not a reading list. Each lesson ends with an artifact and a verification. The path is
used by [`../tools/omp_learn.py`](../tools/omp_learn.py):

```sh
python3 tools/omp_learn.py path
python3 tools/omp_learn.py lesson 00
python3 tools/omp_learn.py complete 00
```

## The arc

| # | Lesson | Artifact |
| --- | --- | --- |
| 00 | Orientation | a one-paragraph problem statement |
| 01 | Your first project | `AGENTS.md` + `docs/PROCESS.md` |
| 02 | State and evidence | a valid `.pace/` tree and one receipt |
| 03 | Your first gate | a spec that passes the deterministic gate |
| 04 | Agent patterns | a role file and a dispatch brief |
| 05 | Headless omp | a `omp_run.py` receipt |
| 06 | Automation | a script that runs the gate and fails closed |
| 07 | Capstone | a small project with a full cycle |

## Rules

- Read the linked files before doing the exercise. The exercise assumes the vocabulary.
- Every lesson has a **verify** step. Do not mark it complete until the command or observation passes.
- Keep a `notes.md` in your workspace with the answers to the reflection questions. It is your handoff to
  yourself.
- If a lesson is too easy, do the "go deeper" line instead of skipping it.
- The capstone is the test: a person who did not watch you should be able to continue from your artifacts.

## What this path is not

- Not a certification. Completing the lessons means you practiced the mechanics.
- Not a substitute for the examples. Read [`../examples/beacon/`](../examples/beacon/README.md) when a lesson
  points to it.
- Not a race. The method is about judgment; speed comes later.
