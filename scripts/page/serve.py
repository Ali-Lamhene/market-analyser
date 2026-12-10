#!/usr/bin/env python3
"""Local server of the roadmap page. Reads the project base at each request.

Usage: python3 scripts/page/serve.py [--project P] [--port 8765]
Then open http://127.0.0.1:8765/
Normally started and stopped by scripts/page/server.py (/start, /stop).

- Without --project, follows the active project (projects/.active), read
  at each request: after /switch or /new-project the open page shows the
  new project by itself.

- Listens on 127.0.0.1 only and sends nothing outside the machine.
- Serves the fixed page (scripts/page/static/), the same for every project:
  it is never regenerated.
- GET  /api/revision  project name and a number that grows at every write:
                      the page polls it and reloads the data when either
                      changes.
- GET  /api/data      the whole project, from scripts/db/store.py snapshot().
- POST /api/param     the user changes a parameter from the page; written
                      through store.py, author "user", level "declared".
                      Refused if the page shows another project than the
                      active one.
- Refuses requests whose Host or Origin is not this server, so another web
  page open in the browser cannot read or write the project.
Standard library only (plus store.py). Stop with Ctrl+C.
"""

import argparse
import json
import os
import signal
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, "scripts", "db"))
import store  # noqa: E402

STATIC = os.path.join(HERE, "static")
FILES = {
    "/": ("index.html", "text/html; charset=utf-8"),
    "/app.js": ("app.js", "text/javascript; charset=utf-8"),
    "/style.css": ("style.css", "text/css; charset=utf-8"),
}
MAX_BODY = 20000


def make_handler(fixed_project, port):
    allowed_hosts = {f"127.0.0.1:{port}", f"localhost:{port}"}
    allowed_origins = {f"http://{h}" for h in allowed_hosts}

    class Handler(BaseHTTPRequestHandler):
        server_version = "market-analyser"

        def log_message(self, fmt, *args):
            if not self.path.startswith("/api/revision"):
                sys.stderr.write("%s %s\n" % (self.command, self.path))

        def send(self, code, body, ctype="application/json; charset=utf-8"):
            data = body if isinstance(body, bytes) else json.dumps(body, ensure_ascii=False).encode()
            self.send_response(code)
            self.send_header("Content-Type", ctype)
            self.send_header("Content-Length", str(len(data)))
            self.send_header("Cache-Control", "no-store")
            self.send_header("X-Content-Type-Options", "nosniff")
            self.send_header("Content-Security-Policy",
                             "default-src 'self'; script-src 'self'; style-src 'self'; connect-src 'self'")
            self.end_headers()
            self.wfile.write(data)

        def trusted(self):
            if self.headers.get("Host", "") not in allowed_hosts:
                return False
            origin = self.headers.get("Origin")
            return origin is None or origin in allowed_origins

        def with_base(self, action, expected=None):
            project = fixed_project or store.active_project()
            if not project:
                return self.send(200, {"ok": False, "error": "no active project", "project": None})
            if expected is not None and expected != project:
                return self.send(409, {"ok": False, "error": "the active project changed: reload the page"})
            try:
                con = store.open_project(project)
                try:
                    return self.send(200, {"ok": True, "project": project, **action(con)})
                finally:
                    con.close()
            except store.StoreError as e:
                return self.send(400, {"ok": False, "error": str(e)})

        def do_GET(self):
            if not self.trusted():
                return self.send(403, {"error": "forbidden host or origin"})
            path = self.path.split("?", 1)[0]
            if path == "/api/revision":
                return self.with_base(lambda con: {"revision": store.revision(con)})
            if path == "/api/data":
                return self.with_base(store.snapshot)
            if path in FILES:
                name, ctype = FILES[path]
                with open(os.path.join(STATIC, name), "rb") as f:
                    return self.send(200, f.read(), ctype)
            return self.send(404, {"error": "not found"})

        def do_POST(self):
            if not self.trusted():
                return self.send(403, {"error": "forbidden host or origin"})
            if self.path != "/api/param":
                return self.send(404, {"error": "not found"})
            if not self.headers.get("Content-Type", "").startswith("application/json"):
                return self.send(415, {"error": "JSON only"})
            size = int(self.headers.get("Content-Length") or 0)
            if size <= 0 or size > MAX_BODY:
                return self.send(413, {"error": "body too long"})
            try:
                data = json.loads(self.rfile.read(size))
            except ValueError:
                return self.send(400, {"error": "bad JSON"})
            if not isinstance(data, dict):
                return self.send(400, {"error": "bad JSON"})
            # The page may change only parameters, as the user, nothing else.
            fields = {k: data.get(k) for k in ("key", "num", "text", "unit", "currency", "year", "area")}
            fields.update(kind="param", level="declared", author=store.USER,
                          reason=str(data.get("reason") or "changed from the page")[:500])
            return self.with_base(lambda con: store.add_value(con, fields), str(data.get("project") or ""))

    return Handler


def stop_on_signal(signum, frame):
    """SIGTERM (sent by server.py stop) ends the server like Ctrl+C."""
    raise KeyboardInterrupt


def main():
    p = argparse.ArgumentParser(description="Local server of the roadmap page.")
    p.add_argument("--project")
    p.add_argument("--port", type=int, default=8765)
    a = p.parse_args()
    if a.project:
        try:
            store.open_project(a.project).close()
        except store.StoreError as e:
            p.error(str(e))
    server = ThreadingHTTPServer(("127.0.0.1", a.port), make_handler(a.project, a.port))
    shown = a.project or "active project"
    print(f"{shown}: open http://127.0.0.1:{a.port}/  (Ctrl+C to stop)", flush=True)
    signal.signal(signal.SIGTERM, stop_on_signal)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
