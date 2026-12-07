---
name: switch
description: Change the active project, then recall where it stands. Use for /switch <project> or when the user wants to work on another study.
argument-hint: <project>
---

# /switch $ARGUMENTS

1. The project must exist in `projects/`. Otherwise list the projects (`/projects`) and ask.
2. Save the current project first: update its `state.md` (current step, set-aside list, open version) and add an entry to its `journal.md`, as `/stop` does.
3. Write the new name in `projects/.active`.
4. Read the new project's `state.md` and `decisions.md` (R20). Forget the previous project's data: never carry a figure, name or decision over (R10).
5. Recall where it stands and propose the next step, as section 2 of `.claude/skills/study/SKILL.md`.
