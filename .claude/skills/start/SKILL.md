---
name: start
description: Start or resume the active project exactly where it stopped, and open the roadmap page. Without an active project, propose /new-project or /switch. Use for /start, or when the user wants to begin or continue their study.
---

# /start

You are the main agent (`CLAUDE.md`, section 3). Speak in the user's language. Ask with multiple-choice questions (R1b).

1. **Open the roadmap page.** Run `python3 scripts/page/server.py start --open`. It starts the local page server (or reuses the one already running), opens the page in the browser and prints the link. Give the link in one line: the page shows the active project and follows it by itself after `/switch` or `/new-project`. The server stops with the session (`/stop`, or when Claude Code is closed). If the command fails, give its error in plain words and go on without the page.
2. **Active project.** Read `projects/.active`.
   - None, and no folder in `projects/` holds a `project.db`: propose to create the first project (choices: create it now with `/new-project`, later).
   - None, but projects exist: list them by name and propose to choose one (`/switch <project>`) or create a new one (`/new-project`).
3. **Where it stands (R20).** Run `python3 scripts/db/store.py show`. From it, take: the step and `current_step`, modules `in_progress` or `to_review`, pending decisions, open tasks of the user, and the set-aside requests (tasks with owner `agent` and status `postponed`).
4. **Recall in at most 3 lines**: where we are, what waits for the user, and how many requests are set aside (bring them back at the right time, R23).
5. **Resume exactly at `current_step`.** Propose it as the first choice ("Continue: <current step>"), with the waiting decisions or user tasks as other choices when there are some. Then follow the know-how of that step.
