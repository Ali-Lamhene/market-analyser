#!/usr/bin/env python3
"""SessionStart hook: put the active project and its state.md in context.

Claude Code adds what this script prints to the start of the session, so
the main agent knows where the study stands before the first message
(rule R20). It still reads decisions.md itself.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import active_project, project_root, read_input, user_settings  # noqa: E402

MAX_CHARS = 6000


def main():
    try:
        data = read_input()
    except Exception:
        data = {}
    root = project_root(data)
    if user_settings(root).get("setup_complete") is not True:
        print("market-analyser: first use, setup not finished. Only /setup may run "
              "(see the setup skill); at the user's first message, propose it.")
        return
    project = active_project(root)
    if not project:
        print("market-analyser: no active project. /start proposes /new-project, or /switch if projects exist.")
        return
    path = os.path.join(root, "projects", project, "state.md")
    try:
        with open(path, encoding="utf-8") as f:
            state = f.read()
    except OSError:
        print(f"market-analyser: active project '{project}', but its state.md is missing.")
        return
    if len(state) > MAX_CHARS:
        state = state[:MAX_CHARS] + "\n[... cut: read the full file]"
    comments = os.path.join(root, "projects", project, "comments.md")
    try:
        with open(comments, encoding="utf-8") as f:
            n_open = sum(1 for line in f if line.rstrip().endswith("| open |"))
    except OSError:
        n_open = 0
    if n_open:
        print(f"market-analyser: {n_open} open comment(s) from the HTML page in "
              f"projects/{project}/comments.md: read them first (/run, section 8).")
    print(f"market-analyser: active project '{project}'. Read decisions.md before acting (R20).\n"
          f"Content of projects/{project}/state.md:\n\n{state}")


if __name__ == "__main__":
    main()
