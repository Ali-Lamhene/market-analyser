#!/usr/bin/env python3
"""PostToolUse hook: log every web search and page read of the study.

Appends one line per call to projects/<active>/fetch-log:
time (UTC) <TAB> tool <TAB> agent <TAB> URL or query.

Proof for the verifier and the challenger: a URL cited as *sourced* must
appear here (it was really visited). This hook never writes searches.md.
Nothing is logged when no project is active.
"""

import datetime
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import active_project, project_root, read_input  # noqa: E402


def target(tool, tool_input):
    if tool == "WebSearch":
        return "query: " + str(tool_input.get("query", ""))
    return str(tool_input.get("url", ""))


def main():
    try:
        data = read_input()
        root = project_root(data)
        project = active_project(root)
        if not project:
            return
        tool = data.get("tool_name", "").split("__")[-1]
        value = target(tool, data.get("tool_input") or {})
        value = " ".join(value.split())  # one line, no tabs
        if not value:
            return
        agent = data.get("agent_type") or "main"
        now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        path = os.path.join(root, "projects", project, "fetch-log")
        with open(path, "a", encoding="utf-8") as f:
            f.write(f"{now}\t{tool}\t{agent}\t{value}\n")
    except Exception:
        pass  # Logging must never block the work.


if __name__ == "__main__":
    main()
