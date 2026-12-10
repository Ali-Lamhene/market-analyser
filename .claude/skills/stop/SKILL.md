---
name: stop
description: Close the working session cleanly - record where we are in the project base, add the journal entry, and stop the roadmap page server. Use for /stop or when the user says they stop for today.
---

# /stop

You are the main agent (`CLAUDE.md`, section 3). Everything is recorded in the project base through `scripts/db/store.py` (one JSON object on standard input, R16). Texts are in the project's language.

1. Name the active project (R20). If there is none, go to step 5.
2. Running subagents: wait for them, or say what will be lost. Never stop in the middle of recording a module result.
3. Record where we are, in one series of `store.py` calls:
   - `set-step`: `{"step": <0-5>, "current_step": "<one sentence, precise enough to resume exactly there>"}`.
   - Each request set aside during the session (R23) not recorded yet: `add-task` with `"owner": "agent"`, then `set-task` with `"status": "postponed"`.
   - `add-journal`: `{"author": "main", "text": "..."}`: what was done, decisions taken, what waits for the user. Never change older entries.
4. Check that `user/glossary.md` holds the words explained this session.
5. Run `python3 scripts/page/server.py stop`: the roadmap page stops being updated.
6. Tell the user in at most 3 lines: what was done, what they have to do before next time (open tasks), and that `/start` resumes exactly here.
