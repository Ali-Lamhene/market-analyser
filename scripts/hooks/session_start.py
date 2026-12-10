#!/usr/bin/env python3
"""SessionStart hook: put the active project and where it stands in context.

Claude Code adds what this script prints to the start of the session, so
the main agent knows where the study stands before the first message
(rule R20). The project's state lives in its base (projects/<p>/project.db);
the agent reads the rest with scripts/db/store.py show.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import active_project, project_root, read_input, user_settings  # noqa: E402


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
    sys.path.insert(0, os.path.join(root, "scripts", "db"))
    try:
        import store
        con = store.open_project(project)
        try:
            p = con.execute("SELECT step, current_step FROM project WHERE id = 1").fetchone()
            pending = con.execute("SELECT COUNT(*) FROM decisions WHERE status = 'pending'").fetchone()[0]
            todo = con.execute("SELECT COUNT(*) FROM tasks WHERE owner = 'user' AND status IN ('todo', 'in_progress')").fetchone()[0]
        finally:
            con.close()
    except Exception as e:
        print(f"market-analyser: active project '{project}', but its base cannot be read: {e}")
        return
    print(f"market-analyser: active project '{project}', step {p['step']}, current step: "
          f"{p['current_step'] or '(not set)'}. {pending} pending decision(s), {todo} open user task(s). "
          f"Read the base (python3 scripts/db/store.py show) before acting (R20). /start resumes here.")


if __name__ == "__main__":
    main()
