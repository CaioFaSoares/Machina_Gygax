from __future__ import annotations

import http.client
import json
import threading
import unittest

from app.server import make_server


class ApiTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.server = make_server(port=0)
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()
        cls.port = cls.server.server_port

    @classmethod
    def tearDownClass(cls) -> None:
        cls.server.shutdown()
        cls.server.server_close()
        cls.thread.join(timeout=5)

    def request(self, method: str, path: str, payload: dict | None = None):
        connection = http.client.HTTPConnection("127.0.0.1", self.port, timeout=5)
        body = json.dumps(payload).encode("utf-8") if payload is not None else None
        headers = {"Content-Type": "application/json"} if body else {}
        connection.request(method, path, body=body, headers=headers)
        response = connection.getresponse()
        data = response.read()
        connection.close()
        return response.status, json.loads(data.decode("utf-8") or "{}")

    def test_health(self) -> None:
        status, payload = self.request("GET", "/health")
        self.assertEqual(status, 200)
        self.assertEqual(payload, {"status": "ok"})

    def test_create_and_list(self) -> None:
        status, payload = self.request("POST", "/tickets", {"title": "Printer", "body": "It is on fire"})
        self.assertEqual(status, 201)
        ticket = payload["ticket"]
        self.assertTrue(ticket["id"].startswith("T-"))
        self.assertEqual(ticket["title"], "Printer")

        status, payload = self.request("GET", "/tickets")
        self.assertEqual(status, 200)
        self.assertTrue(any(item["id"] == ticket["id"] for item in payload["tickets"]))

    def test_invalid_payload(self) -> None:
        status, payload = self.request("POST", "/tickets", {"title": ""})
        self.assertEqual(status, 400)
        self.assertIn("title", payload["error"])

    def test_unknown_route(self) -> None:
        status, payload = self.request("GET", "/nope")
        self.assertEqual(status, 404)
        self.assertEqual(payload, {"error": "not found"})


if __name__ == "__main__":
    unittest.main()
