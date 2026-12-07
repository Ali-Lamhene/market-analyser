---
name: stop
description: Close the working session cleanly - update state.md and the journal; the study version stays open. Use for /stop or when the user says they stop for today.
---

# /stop

1. Name the active project (R20).
2. Running subagents: wait for them or say what will be lost. Never stop in the middle of a merge.
3. Rewrite `state.md`: module table, current step (precise enough to resume exactly there), "set aside" list, open study version, modules `to-review`.
4. Add an entry at the end of `journal.md` (never rewrite older entries): date, what was done, decisions taken, what is waiting for the user.
5. Check that `user/glossary.md` holds the words explained this session.
6. Tell the user in at most 3 lines: what was done, what they have to do before next time (open tasks), and that `/study` resumes exactly here. The study version stays open.
