#!/usr/bin/env python3
"""SessionEnd hook: stop the roadmap page server with the Claude Code session.

The server (scripts/page/server.py) lives only as long as the session, even
when the user closes Claude Code without /stop. On /clear the session goes
on, so the server is kept.
"""

import os
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import project_root, read_input  # noqa: E402


def main():
    try:
        data = read_input()
    except Exception:
        data = {}
    if data.get("reason") == "clear":
        return
    root = project_root(data)
    subprocess.run([sys.executable, os.path.join(root, "scripts", "page", "server.py"), "stop"],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=10, check=False)


if __name__ == "__main__":
    main()
