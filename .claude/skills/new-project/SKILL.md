---
name: new-project
description: Create a new study project (its base in projects/<name>/), make it active, set its token budget, and start the framing (step 1). Use for /new-project or when the user wants to study a new idea.
argument-hint: [idea or project name]
---

# /new-project $ARGUMENTS

You are the main agent (`CLAUDE.md`, section 3). Speak in the user's language. Ask with multiple-choice questions (R1b). Every write goes through `scripts/db/store.py` (R16).

1. **Save the current project first.** If a project is active, record where it stands as step 3 of `.claude/skills/stop/SKILL.md` does (current step, set-aside requests, journal). Do not stop the page server.
2. **The idea.** Ask the user to describe their project in one or two sentences (free text: no list of choices makes sense here). If `$ARGUMENTS` already describes it, use it. Keep the answer: it is also the first answer of the framing.
3. **The name.** Propose 2 or 3 short names drawn from the idea, as a multiple-choice question; the user can type their own. Turn the chosen name into a folder name: lowercase, letters without accents, digits and dashes (`velo-lyon`). Refuse a name already used in `projects/` and propose another.
4. **Create and activate.** Read the language in `user/settings.json` (`language`): the project keeps it for good. Then run, one after the other:
   - `python3 scripts/db/store.py init <name> --language <language>`: creates `projects/<name>/project.db` and the folder `projects/<name>/inputs/`;
   - `python3 scripts/db/store.py activate <name>`.
   Then `python3 scripts/page/server.py status`: if the server runs, the open page now shows the new project by itself; if not, run `python3 scripts/page/server.py start --open` and give the link.
5. **Token budget (R19).** Explain in plain words: a token is the unit that measures Claude's work, and the user's plan limits it; the tool counts the tokens of this project and, if a budget is set, warns at 80 % and asks before launching more subagents at 100 %. Choices: no budget (only count), or set an amount. Record it: `set-budget` with `{"token_budget": <number>}` or `{"token_budget": null}`.
6. **Privacy and documents.** Say in two lines: the project data stays private on this computer and is never committed (R10); the user can drop their own documents (notes, figures, exports) in `projects/<name>/inputs/` at any time.
7. **Record.** `set-step`: `{"step": 1, "current_step": "<framing: first question to ask>"}`, and `add-journal` (`"author": "main"`): project created, budget chosen.
8. **Start the framing (step 1)** with the `framing-interview` know-how, one question at a time. The idea from step 2 is already its first answer: do not ask it again.
