# D001 — Reconcile with the Python standard library

- **Date:** 2026-11-05
- **Origin:** grilling decision 1; the example must run without an install step.
- **Status:** proposed (the folder is the status)

## Context
The report is a set of counts, sums and key differences over two CSVs. A dataframe library would be convenient
but adds a dependency and hides the arithmetic.

## Options considered
1. **`csv` + `collections`** — exact, auditable, no dependency.
2. **pandas** — concise, but a large dependency and a different failure surface.
3. **SQL** — powerful, but needs a database or a parser.

## Decision
Use `csv`, `collections.Counter` and plain Python arithmetic.

## Consequences
- The report is deterministic and testable without a data framework.
- A future large extract may need a streaming or SQL implementation; that is a new decision.
