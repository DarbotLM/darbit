# darbit AGPL-3.0 License - https://github.com/darbotlm/darbit/blob/main/LICENSE

from __future__ import annotations

import json
import webbrowser
from datetime import UTC, datetime
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse
from uuid import uuid4

from darbit import __version__

PLATFORM_ROOT = Path.home() / ".darbit" / "platform"
EVENTS_FILE = PLATFORM_ROOT / "events.jsonl"
UPLOADS_DIR = PLATFORM_ROOT / "uploads"

INDEX_HTML = """<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Darbit Platform</title>
  <style>
    :root { color-scheme: dark; font-family: Inter, system-ui, sans-serif; background: #08111f; color: #e6edf7; }
    body { margin: 0; min-height: 100vh; display: grid; place-items: center; }
    main { width: min(920px, calc(100% - 48px)); }
    h1 { font-size: clamp(2.4rem, 8vw, 5.4rem); margin: 0; letter-spacing: -0.06em; }
    p { color: #9fb0c7; line-height: 1.7; max-width: 720px; }
    .accent { color: #42d3b2; }
    .grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(210px, 1fr)); gap: 16px; margin-top: 36px; }
    article { background: #101d30; border: 1px solid #263b55; border-radius: 16px; padding: 20px; }
    article strong { display: block; margin-bottom: 8px; }
    code { color: #8ec5ff; }
    a { color: #42d3b2; }
  </style>
</head>
<body>
<main>
  <h1>Darbit <span class="accent">Platform</span></h1>
  <p>Detection Analysis Reasoning Bounded Interpolation Transformer. This portable service keeps settings,
  training events, model artifacts, and platform integration on this machine.</p>
  <div class="grid">
    <article><strong>Runtime</strong><span id="runtime">Checking local API</span></article>
    <article><strong>Events</strong><span id="events">Loading</span></article>
    <article><strong>Storage</strong><code>~/.darbit/platform</code></article>
  </div>
  <p>Public documentation: <a href="https://darbotlm.github.io/darbit/">darbotlm.github.io/darbit</a></p>
</main>
<script>
Promise.all([fetch('./api/health').then(r => r.json()), fetch('./api/events').then(r => r.json())])
  .then(([health, events]) => {
    document.querySelector('#runtime').textContent = `Darbit ${health.version} is ready`;
    document.querySelector('#events').textContent = `${events.count} persisted`;
  })
  .catch(() => { document.querySelector('#runtime').textContent = 'Local API unavailable'; });
</script>
</body>
</html>
"""


class DarbitPlatformHandler(BaseHTTPRequestHandler):
    """Serve the local Darbit platform API and user interface."""

    server_version = "DarbitPlatform"

    def _json(self, payload: dict | list, status: HTTPStatus = HTTPStatus.OK) -> None:
        body = json.dumps(payload, separators=(",", ":")).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _body(self) -> dict:
        length = int(self.headers.get("Content-Length", "0"))
        return json.loads(self.rfile.read(length)) if length else {}

    def _append_event(self, payload: dict) -> None:
        PLATFORM_ROOT.mkdir(parents=True, exist_ok=True)
        record = {"timestamp": datetime.now(UTC).isoformat(), **payload}
        with EVENTS_FILE.open("a", encoding="utf-8") as stream:
            stream.write(json.dumps(record, separators=(",", ":")) + "\n")

    def do_GET(self) -> None:
        path = urlparse(self.path).path.rstrip("/") or "/"
        if path in {"/", "/settings"}:
            body = INDEX_HTML.encode()
            self.send_response(HTTPStatus.OK)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        elif path in {"/health", "/api/health"}:
            self._json({"status": "ok", "version": __version__, "portable": True})
        elif path == "/api/settings":
            self._json({"platform": "local", "storage": str(PLATFORM_ROOT), "telemetry": "local-only"})
        elif path == "/api/events":
            count = sum(1 for _ in EVENTS_FILE.open(encoding="utf-8")) if EVENTS_FILE.exists() else 0
            self._json({"count": count, "path": str(EVENTS_FILE)})
        else:
            self._json({"error": "not found"}, HTTPStatus.NOT_FOUND)

    def do_POST(self) -> None:
        path = urlparse(self.path).path.rstrip("/")
        payload = self._body()
        if path.endswith("/training/metrics"):
            self._append_event(payload)
            self._json({"accepted": True, "cancelled": False})
        elif path.endswith("/models/upload"):
            upload_id = uuid4().hex
            filename = Path(str(payload.get("filename") or f"{upload_id}.bin")).name
            target = UPLOADS_DIR / f"{upload_id}-{filename}"
            host, port = self.server.server_address
            public_host = "127.0.0.1" if host in {"0.0.0.0", "::"} else host
            self._json(
                {
                    "uploadUrl": f"http://{public_host}:{port}/api/uploads/{target.name}",
                    "uploadPath": str(target),
                    "gcsPath": str(target),
                }
            )
        elif path.startswith("/api/webhooks/"):
            self._append_event({"path": path, **payload})
            self._json({"accepted": True})
        else:
            self._json({"error": "not found"}, HTTPStatus.NOT_FOUND)

    def do_PUT(self) -> None:
        path = urlparse(self.path).path
        if not path.startswith("/api/uploads/"):
            self._json({"error": "not found"}, HTTPStatus.NOT_FOUND)
            return
        upload_name = Path(path).name
        UPLOADS_DIR.mkdir(parents=True, exist_ok=True)
        target = UPLOADS_DIR / upload_name
        length = int(self.headers.get("Content-Length", "0"))
        with target.open("wb") as stream:
            remaining = length
            while remaining:
                chunk = self.rfile.read(min(1024 * 1024, remaining))
                if not chunk:
                    break
                stream.write(chunk)
                remaining -= len(chunk)
        self._json({"stored": True, "path": str(target)})

    def log_message(self, format: str, *args) -> None:
        """Suppress default access logs; the CLI prints the service URL."""


def serve(host: str = "127.0.0.1", port: int = 8765, open_browser: bool = True) -> None:
    """Run the portable Darbit platform until interrupted."""
    if host not in {"127.0.0.1", "::1", "localhost"}:
        raise ValueError("Darbit serve binds to loopback only.")
    PLATFORM_ROOT.mkdir(parents=True, exist_ok=True)
    server = ThreadingHTTPServer((host, port), DarbitPlatformHandler)
    url = f"http://{host}:{server.server_port}"
    print(f"Darbit platform serving at {url}")
    if open_browser:
        webbrowser.open(url)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()
