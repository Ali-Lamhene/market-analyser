#!/usr/bin/env python3
"""Local server for the HTML views, so the user can comment from the page.

Usage: python3 scripts/report/serve.py [--project P] [--port 8765]
Then open http://127.0.0.1:8765/ (the working view).

- Listens on 127.0.0.1 only and sends nothing outside the machine.
- Serves only the files of projects/<P>/report/.
- POST /api/comment adds one line to projects/<P>/comments.md, status "open".
  Only this server adds lines; the main agent marks them "treated" (R16).
- Refuses requests whose Host or Origin is not this server, so another web
  page open in the browser cannot write comments.
Standard library only. Stop with Ctrl+C.
"""

import argparse
import json
import os
import re
import sys
import threading
from datetime import datetime
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
MODULES = {
    "framing", "intake", "competitors", "demand", "risks", "personas", "market",
    "business-model", "hypotheses", "offer", "creatives", "synthesis", "positioning",
    "environment", "operations", "naming", "channels", "plan", "visibility", "general",
}
HEADER = """# Comments: {project}

<!-- Written by scripts/report/serve.py when the user comments from the HTML page.
The main agent reads the open ones, applies them (new module version, change marked
"declared by the user"), then sets Status to "treated <date> (<module> v<n>)". -->

| ID | Date | Module | Version | Passage | Comment | Status |
|---|---|---|---|---|---|---|
"""
LOCK = threading.Lock()


def clean(text, limit):
    """One table cell: no line break, no pipe, bounded length."""
    text = re.sub(r"\s+", " ", str(text)).strip().replace("|", "/")
    return text[:limit]


def add_comment(path, project, module, version, excerpt, text):
    with LOCK:
        if not os.path.exists(path):
            with open(path, "w", encoding="utf-8") as f:
                f.write(HEADER.format(project=project))
        with open(path, encoding="utf-8") as f:
            content = f.read()
        numbers = [int(n) for n in re.findall(r"^\| C(\d+) \|", content, flags=re.M)]
        cid = f"C{max(numbers, default=0) + 1}"
        line = (f"| {cid} | {datetime.now().strftime('%Y-%m-%d %H:%M')} | {module} | {version} | "
                f"{excerpt} | {text} | open |\n")
        with open(path, "a", encoding="utf-8") as f:
            if not content.endswith("\n"):
                f.write("\n")
            f.write(line)
        return cid


def make_handler(project, port):
    pdir = os.path.join(ROOT, "projects", project)
    report_dir = os.path.realpath(os.path.join(pdir, "report"))
    comments = os.path.join(pdir, "comments.md")
    allowed_hosts = {f"127.0.0.1:{port}", f"localhost:{port}"}
    allowed_origins = {f"http://{h}" for h in allowed_hosts}

    class Handler(BaseHTTPRequestHandler):
        server_version = "market-analyser"

        def log_message(self, fmt, *args):
            sys.stderr.write("%s %s\n" % (self.command, self.path))

        def send(self, code, body, ctype="application/json; charset=utf-8"):
            data = body if isinstance(body, bytes) else json.dumps(body, ensure_ascii=False).encode()
            self.send_response(code)
            self.send_header("Content-Type", ctype)
            self.send_header("Content-Length", str(len(data)))
            self.send_header("Cache-Control", "no-store")
            self.send_header("X-Content-Type-Options", "nosniff")
            self.end_headers()
            self.wfile.write(data)

        def trusted(self):
            if self.headers.get("Host", "") not in allowed_hosts:
                return False
            origin = self.headers.get("Origin")
            return origin is None or origin in allowed_origins

        def do_GET(self):
            if not self.trusted():
                return self.send(403, {"error": "forbidden host or origin"})
            path = self.path.split("?", 1)[0]
            if path == "/api/ping":
                return self.send(200, {"ok": True, "project": project})
            name = "work.html" if path in ("/", "") else path.lstrip("/")
            if not re.fullmatch(r"(work|v\d+)\.html", name):
                return self.send(404, {"error": "not found"})
            full = os.path.realpath(os.path.join(report_dir, name))
            if not full.startswith(report_dir + os.sep) or not os.path.isfile(full):
                return self.send(404, {"error": "not found: generate it first"})
            with open(full, "rb") as f:
                self.send(200, f.read(), "text/html; charset=utf-8")

        def do_POST(self):
            if not self.trusted():
                return self.send(403, {"error": "forbidden host or origin"})
            if self.path != "/api/comment":
                return self.send(404, {"error": "not found"})
            if not self.headers.get("Content-Type", "").startswith("application/json"):
                return self.send(415, {"error": "JSON only"})
            size = int(self.headers.get("Content-Length") or 0)
            if size <= 0 or size > 20000:
                return self.send(413, {"error": "comment too long"})
            try:
                data = json.loads(self.rfile.read(size))
            except ValueError:
                return self.send(400, {"error": "bad JSON"})
            module = str(data.get("module", ""))
            version = str(data.get("version", ""))
            text = clean(data.get("text", ""), 4000)
            if module not in MODULES or not re.fullmatch(r"(v\d+)?", version) or not text:
                return self.send(400, {"error": "bad module, version or empty text"})
            cid = add_comment(comments, project, module, version,
                              clean(data.get("excerpt", ""), 160), text)
            return self.send(200, {"ok": True, "id": cid})

    return Handler


def main():
    p = argparse.ArgumentParser(description="Local server for comments from the HTML page.")
    p.add_argument("--project")
    p.add_argument("--port", type=int, default=8765)
    a = p.parse_args()
    project = a.project
    if not project:
        try:
            with open(os.path.join(ROOT, "projects", ".active"), encoding="utf-8") as f:
                project = f.read().strip()
        except OSError:
            p.error("no active project: give --project")
    if not re.fullmatch(r"[A-Za-z0-9_-]+", project) or not os.path.isdir(os.path.join(ROOT, "projects", project)):
        p.error(f"project not found: {project}")
    server = ThreadingHTTPServer(("127.0.0.1", a.port), make_handler(project, a.port))
    print(f"Project {project}: open http://127.0.0.1:{a.port}/  (Ctrl+C to stop)")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
