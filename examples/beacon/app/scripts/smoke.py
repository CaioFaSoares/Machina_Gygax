#!/usr/bin/env python3
"""Exercise Beacon's three routes against a real ephemeral server."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import http.client  # noqa: E402
import threading  # noqa: E402

from app.server import make_server  # noqa: E402


def main() -> int:
    server = make_server(port=0)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    port = server.server_port
    checks: list[str] = []
    failures: list[str] = []

    def request(method: str, path: str, payload: dict | None = None):
        connection = http.client.HTTPConnection("127.0.0.1", port, timeout=5)
        body = json.dumps(payload).encode("utf-8") if payload is not None else None
        headers = {"Content-Type": "application/json"} if body else {}
        connection.request(method, path, body=body, headers=headers)
        response = connection.getresponse()
        data = response.read()
        connection.close()
        return response.status, json.loads(data.decode("utf-8") or "{}")

    try:
        status, payload = request("GET", "/health")
        if status == 200 and payload.get("status") == "ok":
            checks.append("health: 200 ok")
        else:
            failures.append(f"health: {status} {payload}")

        status, payload = request("POST", "/tickets", {"title": "Smoke", "body": "Created by the smoke script"})
        ticket = payload.get("ticket", {})
        if status == 201 and ticket.get("id"):
            checks.append(f"create: 201 {ticket['id']}")
        else:
            failures.append(f"create: {status} {payload}")

        status, payload = request("GET", "/tickets")
        if status == 200 and any(item.get("id") == ticket.get("id") for item in payload.get("tickets", [])):
            checks.append("list: contains the created ticket")
        else:
            failures.append(f"list: {status} {payload}")

        status, payload = request("POST", "/tickets", {"title": ""})
        if status == 400:
            checks.append("invalid: 400")
        else:
            failures.append(f"invalid: {status} {payload}")
    finally:
        server.shutdown()
        server.server_close()
        thread.join(timeout=5)

    for line in checks:
        print(f"ok   {line}")
    for line in failures:
        print(f"FAIL {line}")
    print(f"{len(checks)} passed, {len(failures)} failed")
    return 0 if not failures else 1


if __name__ == "__main__":
    raise SystemExit(main())
