#!/usr/bin/env python3
"""Demo-only health endpoint for Phase A workflow walkthrough."""

from __future__ import annotations

import json
from http.server import BaseHTTPRequestHandler, HTTPServer


class HealthHandler(BaseHTTPRequestHandler):
    def do_GET(self) -> None:  # noqa: N802 (BaseHTTPRequestHandler requires this name)
        if self.path != "/health":
            self.send_response(404)
            self.end_headers()
            return

        payload = {"status": "ok"}
        body = json.dumps(payload).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, format: str, *args: object) -> None:
        # Silence request logs for the demo script.
        return


def main() -> None:
    server = HTTPServer(("127.0.0.1", 8000), HealthHandler)
    print("Demo health endpoint listening on http://127.0.0.1:8000/health")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
