# Beacon app

A tiny support ticket service. It exists so the example has a real surface to verify.

## Run

```sh
python3 app/server.py --port 8080
```

## Routes

| Method | Path | Result |
| --- | --- | --- |
| GET | `/health` | `200 {"status":"ok"}` |
| GET | `/tickets` | `200 {"tickets":[...]}` |
| POST | `/tickets` | `201 {"ticket":{...}}`; `400` on invalid input |

## Verify

```sh
python3 -m unittest discover -s app/tests -v
python3 app/scripts/smoke.py
```

The tests and the smoke script start the server on an ephemeral port. No fixed port is required.

## Limits

The store is in memory; a restart loses tickets. Authentication, attachments and pagination are out of scope.
