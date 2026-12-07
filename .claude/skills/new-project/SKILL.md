---
name: new-project
description: Create a new study project in projects/<name>/, make it active, and start the framing module. Use for /new-project or when the user wants to study a new idea.
argument-hint: [project-name]
---

# /new-project $ARGUMENTS

1. If another project is active with unsaved progress, update its `state.md` and `journal.md` first (as `/stop` does).
2. Ask for a short project name if none is given. Turn it into a folder name: lowercase, letters, digits and dashes. Refuse a name already used in `projects/`.
3. Create the folder `projects/<name>/` and write the name in `projects/.active` first (the write guard asks before writing into a project that is not the active one). Then fill the folder from `templates/` (replace `{{project}}` and `{{date}}`): `brief.md`, `state.md` (19 modules `not-started`, pass 1, current step "framing"), `journal.md`, `decisions.md`, `user-tasks.md`, `searches.md`, `sources.md`, and the empty folders `inputs/`, `research/`, `registers/`, `challenges/`, `versions/`, `marketing/`, `report/`. If `templates/` does not exist yet, say so and stop.
4. Ask the token budget for the project (R19), in plain words: an estimate counted from the session logs, warned at 80 %, asked at 100 %. "Not set" is fine: the tool then only counts. Write it in `state.md`.
5. Say that the project data stays private on this computer and is never committed (R10).
6. Say that the user can drop their own documents (notes, figures, exports) in `projects/<name>/inputs/` at any time.
7. Start `framing` with the procedure of `.claude/skills/run/SKILL.md`: you lead the dialogue, one question at a time.
