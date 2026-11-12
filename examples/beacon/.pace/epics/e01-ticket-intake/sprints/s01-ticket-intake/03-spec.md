---
step: 03-spec
sprint: s01-ticket-intake
status: done
human_check: done
---

# 03 — Spec

## Implementation target
- Root: `app/`
- Runtime: `python3 3.10+`
- Persistence: `in-memory`
- Toolchain: `python3 -m unittest discover -s app/tests -v`
- Forbidden fallbacks: `none — the example must run with the Python standard library`
- Verification: `python3 -m unittest discover -s app/tests -v && python3 app/scripts/smoke.py`

## Acceptance criteria
1. `GET /health` returns 200 with the body `{"status":"ok"}`. Proof: `python3 -m unittest discover -s app/tests -v` → `test_health` passes; `python3 app/scripts/smoke.py` → `health: 200 ok`.
2. `POST /tickets` with a non-empty title and body returns 201 with a ticket whose id matches `T-NNN`. Proof: `python3 app/scripts/smoke.py` → `create: 201 T-001`.
3. `GET /tickets` includes the ticket created in criterion 2. Proof: `python3 app/scripts/smoke.py` → `list: contains the created ticket`.
4. `POST /tickets` with an empty title returns 400 with an error that names the missing field. Proof: `python3 -m unittest discover -s app/tests -v` → `test_invalid_payload` passes; `python3 app/scripts/smoke.py` → `invalid: 400`.
5. `python3 app/scripts/smoke.py` exits 0 and prints four passed checks. Proof: run the command; observe `4 passed, 0 failed` and exit code 0.

## Decisions cited
- `docs/decisions/accepted/D001-http-service.md`
- `docs/decisions/accepted/D002-in-memory-store.md`

## Out of scope
- Authentication, roles and multi-tenant isolation.
- Attachments, notifications, search and pagination.
- A durable database and a UI.
