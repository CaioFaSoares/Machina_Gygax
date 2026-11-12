# D003 — Use PostgreSQL for the first slice

- **Date:** 2026-11-03
- **Origin:** a proposed alternative during grilling.
- **Status:** proposed (the folder is the status)

## Context
A real support product will need durable, concurrent storage. The question is whether the first slice should
start there.

## Options considered
1. **PostgreSQL now** — durable from day one, but adds a service, a driver, a migration and credentials.
2. **In-memory now, a database when the flow is proven** — delays the durability decision.

## Decision
Not adopted for the first slice.

## Non-goals
- A production persistence design.

## Consequences
- The decision is deferred, not rejected forever. A later decision can supersede it.

## Reason
The first slice is about the request/response flow. Starting with a database would make the verification
depend on a service the example does not need, and the failure would be harder to attribute.
