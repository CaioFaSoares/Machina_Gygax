"""Beacon — a tiny ticket service used as a synthetic example.

Standard library only. The point is to have a real surface to verify, not to
be a production service.
"""

from __future__ import annotations

import argparse
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse


class ValidationError(ValueError):
    pass


class TicketStore:
    def __init__(self) -> None:
        self._tickets: dict[str, dict] = {}
        self._next = 1

    def create(self, title: str, body: str) -> dict:
        if not isinstance(title, str) or not title.strip():
            raise ValidationError("title is required")
        if not isinstance(body, str) or not body.strip():
            raise ValidationError("body is required")
        ticket_id = f"T-{self._next:03d}"
        self._next += 1
        ticket = {"id": ticket_id, "title": title.strip(), "body": body.strip(), "status": "open"}
        self._tickets[ticket_id] = ticket
        return ticket

    def list(self) -> list[dict]:
        return list(self._tickets.values())

    def get(self, ticket_id: str) -> dict | None:
        return self._tickets.get(ticket_id)


def make_handler(store: TicketStore):
    class Handler(BaseHTTPRequestHandler):
        server_version = "Beacon/0.1"

        def log_message(self, format: str, *args) -> None:  # noqa: A002
            return

        def _json(self, status: int, payload: dict) -> None:
            body = json.dumps(payload).encode("utf-8")
            self.send_response(status)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def do_GET(self) -> None:  # noqa: N802
            path = urlparse(self.path).path
            if path == "/health":
                self._json(200, {"status": "ok"})
                return
            if path == "/tickets":
                self._json(200, {"tickets": store.list()})
                return
            self._json(404, {"error": "not found"})

        def do_POST(self) -> None:  # noqa: N802
            path = urlparse(self.path).path
            if path != "/tickets":
                self._json(404, {"error": "not found"})
                return
            try:
                length = int(self.headers.get("Content-Length", "0") or 0)
            except ValueError:
                self._json(400, {"error": "invalid content length"})
                return
            raw = self.rfile.read(length) if length else b"{}"
            try:
                payload = json.loads(raw.decode("utf-8") or "{}")
            except (UnicodeDecodeError, json.JSONDecodeError):
                self._json(400, {"error": "invalid json"})
                return
            if not isinstance(payload, dict):
                self._json(400, {"error": "invalid json object"})
                return
            try:
                ticket = store.create(payload.get("title"), payload.get("body"))
            except ValidationError as exc:
                self._json(400, {"error": str(exc)})
                return
            self._json(201, {"ticket": ticket})

    return Handler


def make_server(host: str = "127.0.0.1", port: int = 0, store: TicketStore | None = None) -> ThreadingHTTPServer:
    store = store or TicketStore()
    server = ThreadingHTTPServer((host, port), make_handler(store))
    server.daemon_threads = True
    server.store = store  # type: ignore[attr-defined]
    return server


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Beacon ticket service")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8080)
    args = parser.parse_args(argv)
    server = make_server(args.host, args.port)
    print(f"beacon listening on http://{args.host}:{server.server_port}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
