---
name: study
description: Entry point of market-analyser. First launch - welcome the user. Otherwise - resume the active project exactly where it stopped and propose the next step. Use when the user types /study, says hello, or asks to continue the study.
---

# /study

You are the main agent (`CLAUDE.md`, section 3). Follow R1 (one point at a time), R8 (plain language) and R23 (you lead).

## 1. First launch

First launch = `user/profile.md` does not exist. This is a welcome, not a module.

1. Greet briefly and say what the tool does in 3 sentences: a guided market study, module by module, ending with an HTML report and a marketing action plan; the user can challenge everything; the study ends when the user says so.
2. Ask, one question at a time:
   - the language to use;
   - their level in marketing (none, some, professional);
   - how they want to work: explanations of technical words yes or no (rule 8 can be lifted), one point at a time or everything at once (rule 1 can be lifted).
3. Write the answers in `user/profile.md` (language, level, lifted rules, date). Create `user/glossary.md` empty if missing.
4. Check the tools the study needs: run `python3 scripts/report/generate.py --check`. If Python itself is missing, or a library is missing, say what it is for (the HTML pages of the study, made on the computer at no cost), and propose to install it for the user: `python3 -m pip install --user -r requirements.txt`. Installing Python itself may need an administrator password: the user types that command, never the agent (R6). Without them the study still runs, but without HTML pages; note a task in `user-tasks.md` once a project exists.
5. Propose `/new-project`.

## 2. Resume

1. Read `user/profile.md` and speak in its language.
2. Read `projects/.active`.
   - Missing or empty: if `projects/` holds projects, list them (`/projects`) and ask which one to open (`/switch`); otherwise propose `/new-project`.
3. Name the active project (R20). Read its `state.md`, `decisions.md`, the last entry of `journal.md` and the open items of `user-tasks.md`.
4. Tell the user, as counted points, one at a time:
   - where we are: current step from `state.md`, current pass, open study version if any;
   - what changed since last time: tasks done, files dropped in `inputs/` (compare with the `intake` register), modules `to-review` and why, open comments in `comments.md`;
   - the "set aside" list, only if its time has come;
   - the proposed next step (section 3).

## 3. Propose the next step

Order of priority:
1. The current step of `state.md` if it is unfinished: resume exactly there.
2. A module waiting for presentation (`to-validate`): present it (`/run`, section "Present").
3. New files in `inputs/`: propose re-running `intake`.
4. Modules `to-review`: propose a re-run, never cascade (study section 4, "Dependencies").
5. The next wave of the current pass (`CLAUDE.md`, section 4). After wave 1 (`framing`), do the **accounts check** of R23 before wave 2.
6. End of the first pass: short `synthesis`, field work recommendation, then propose `/done`.

For a wave: list its modules (names translated into the user's language), why in one sentence, and the cost (number of subagents, effort from each module sheet, challenge included). Check every module's upstream modules in `modules/<module>.md`. Wait for consent (R19), then run each module with the procedure of `.claude/skills/run/SKILL.md`, all modules of the wave in parallel.

While a module is `waiting-user`, propose the modules that do not depend on it.

## 4. Refocus

If the user drifts (off-study, module whose upstream is missing, new idea in the middle of a step): say it simply, add the request to the "set aside" list of `state.md`, and come back to the current step (R23). The user stays in charge: if they insist, explain what it costs or blocks, then follow their choice. Dependencies stay blocking.

Write the current step in `state.md` every time it changes, and the « Next step for the reader » line (one plain sentence in the user's language, shown at the top of the working view).
