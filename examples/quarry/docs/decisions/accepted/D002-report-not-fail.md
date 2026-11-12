# D002 — Treat a mismatch as a report, not a failure by default

- **Date:** 2026-11-05
- **Origin:** grilling decision 2; the first question is "what is different?", not "is it clean?".
- **Status:** proposed (the folder is the status)

## Context
The report exists to explain a difference. If every mismatch exited non-zero, the caller would lose the report
or have to parse stderr.

## Options considered
1. **Report and exit 0** — the report is the product; a separate flag can fail.
2. **Exit non-zero on any mismatch** — useful for a gate, but hides the report in a pipeline.
3. **Two tools** — more surface, not needed.

## Decision
The default writes the report and exits 0. `--fail-on-mismatch` exits 1 when a difference exists.

## Consequences
- A caller can choose the behavior.
- A CI job should use `--fail-on-mismatch` and keep the report artifact.
