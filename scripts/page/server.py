#!/usr/bin/env python3
"""Start, stop or check the local server of the roadmap page.

Usage:
  python3 scripts/page/server.py start [--open]   start it (or reuse it), give the link
  python3 scripts/page/server.py stop             stop it
  python3 scripts/page/server.py status           say if it runs, and its link

Called by /start and /stop, and by the SessionEnd hook, so the server lives
only as long as the Claude Code session. The server (serve.py) runs as a
separate background process and follows the active project by itself.

- Port 8765, or the next free one up to 8784.
- Its process number and port are kept in projects/.server.json (private).
- --open also opens the page in the default browser.
Each command prints one JSON object: {"ok": true, ...} or {"ok": false, "error": ...}.
Standard library only. Linux and macOS.
"""

import argparse
import json
import os
import signal
import socket
import subprocess
import sys
import time
import urllib.request
import webbrowser

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
PROJECTS = os.path.join(ROOT, "projects")
STATE = os.path.join(PROJECTS, ".server.json")
LOG = os.path.join(PROJECTS, ".server.log")
SERVE = os.path.join(HERE, "serve.py")
FIRST_PORT, LAST_PORT = 8765, 8784
WAIT_SECONDS = 5


def url(port):
    return f"http://127.0.0.1:{port}/"


def read_state():
    try:
        with open(STATE, encoding="utf-8") as f:
            data = json.load(f)
        return data if isinstance(data, dict) else None
    except (OSError, ValueError):
        return None


def forget():
    try:
        os.remove(STATE)
    except FileNotFoundError:
        pass


def answers(port):
    """True if our page server answers on this port (not another program)."""
    try:
        with urllib.request.urlopen(url(port) + "api/revision", timeout=1) as r:
            return r.headers.get("Server", "").startswith("market-analyser")
    except Exception:
        return False


def alive(pid):
    try:
        os.kill(pid, 0)
        return True
    except (OSError, TypeError):
        return False


def running():
    """The state of the running server, or None (and a stale file is removed)."""
    s = read_state()
    if s and alive(s.get("pid")) and answers(s.get("port")):
        return s
    if s:
        forget()
    return None


def free(port):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        # Same option as serve.py, so a port just released by a stopped
        # server counts as free.
        sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        try:
            sock.bind(("127.0.0.1", port))
            return True
        except OSError:
            return False


def start(open_page):
    s = running()
    reused = s is not None
    if not s:
        port = next((p for p in range(FIRST_PORT, LAST_PORT + 1) if free(p)), None)
        if port is None:
            raise RuntimeError(f"no free port between {FIRST_PORT} and {LAST_PORT}")
        os.makedirs(PROJECTS, exist_ok=True)
        with open(LOG, "ab") as log:
            proc = subprocess.Popen(
                [sys.executable, SERVE, "--port", str(port)],
                stdin=subprocess.DEVNULL, stdout=log, stderr=log,
                start_new_session=True, cwd=ROOT)
        deadline = time.time() + WAIT_SECONDS
        while not answers(port):
            if proc.poll() is not None or time.time() > deadline:
                if proc.poll() is None:
                    proc.terminate()
                raise RuntimeError(f"the server did not start: see {os.path.relpath(LOG, ROOT)}")
            time.sleep(0.1)
        s = {"pid": proc.pid, "port": port, "started": time.strftime("%Y-%m-%dT%H:%M:%S")}
        with open(STATE, "w", encoding="utf-8") as f:
            json.dump(s, f)
    opened = webbrowser.open(url(s["port"])) if open_page else False
    return {"url": url(s["port"]), "reused": reused, "opened": bool(opened)}


def stop():
    s = running()
    if not s:
        return {"stopped": False, "reason": "not running"}
    os.kill(s["pid"], signal.SIGTERM)
    deadline = time.time() + WAIT_SECONDS
    while alive(s["pid"]) and time.time() < deadline:
        try:
            os.waitpid(s["pid"], os.WNOHANG)  # reap it if it is our child
        except ChildProcessError:
            pass
        time.sleep(0.1)
    if alive(s["pid"]):
        os.kill(s["pid"], signal.SIGKILL)
    forget()
    return {"stopped": True}


def status():
    s = running()
    return {"running": True, "url": url(s["port"]), "pid": s["pid"]} if s else {"running": False}


def main():
    p = argparse.ArgumentParser(description="Start, stop or check the roadmap page server.")
    p.add_argument("command", choices=["start", "stop", "status"])
    p.add_argument("--open", action="store_true", help="start: also open the page in the browser")
    a = p.parse_args()
    try:
        out = start(a.open) if a.command == "start" else stop() if a.command == "stop" else status()
    except Exception as e:
        print(json.dumps({"ok": False, "error": str(e)}, ensure_ascii=False))
        sys.exit(1)
    print(json.dumps({"ok": True, **out}, ensure_ascii=False))


if __name__ == "__main__":
    main()
