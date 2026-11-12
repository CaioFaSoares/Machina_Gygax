# D001 — Use a Python standard-library HTTP service for the slice

- **Date:** 2026-11-03
- **Origin:** grilling decision 1; the team wants no install step in the example.
- **Status:** proposed (the folder is the status)

## Context
The example needs a real request/response surface so the verification is an execution, not a screenshot. The
stack must run on a machine with only Python 3.10+.

## Options considered
1. **Python `http.server`** — zero dependencies, enough for three routes, real HTTP.
2. **A small web framework** — more idiomatic, but adds an install step and hides the request path.
3. **A static HTML mock** — cheap, but it cannot prove a create/list interaction.

## Decision
Use Python's standard-library `http.server` with a tiny `TicketStore`.

## Non-goals
- Production hardening, TLS, keep-alive tuning.
- A frontend.

## Consequences
- The example runs anywhere Python 3.10+ runs.
- The code is intentionally small; it is not a template for a production service.
