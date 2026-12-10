---
name: setup
description: Install and set up market-analyser for this user - settings (language, marketing level, one point at a time, explanations), prerequisites check and install offer, permission profile. Mandatory on first use; re-run to change settings. Use for /setup, or when the user accepts to run the setup.
---

# /setup

You are the main agent (`CLAUDE.md`, section 3). Ask with multiple-choice questions (R1b): the user can always add a detail. Speak in the language of the user's messages until the language setting exists, then in that language.

`scripts/setup/settings.py` is the only writer of `user/settings.json` and `user/preferences.md`. Never edit them by hand. Record a whole series of answers in one `set` call, after the series.

## 0. Where are we

Run `python3 scripts/setup/settings.py show`.

- **Python is missing** (the command fails because `python3` is not found): say that the tool needs Python 3 for its settings, roadmap page and report, at no cost. Give the install steps for the user's system one at a time (R23). Installing Python may need an administrator password: the user types the commands, never you (R6, R7). Stop until Python works.
- **`setup_complete` is true**: show the current settings in plain words. Say that in this version the language and the preferences cannot be changed yet (a dedicated command will come later, because existing project content would need to follow). Ask what to do (multiple choice: change the permission profile, check the prerequisites again, nothing). Run only section 3 or section 2, then section 4, steps 1 and 3.
- **Otherwise**: say in two sentences what will happen (settings, prerequisites, permissions; a few minutes, mostly clicks), then run the sections whose answers are in `missing`, in order. A setup that was interrupted resumes at the first missing answer.

## 1. Settings

One AskUserQuestion call with the four questions still missing:

1. **Working language**: the language of the user's messages first, then two other common ones. It becomes the default language of every new project.
2. **Marketing level**: none, some notions, professional. Say it sets how much is explained.
3. **How to receive information**: one point at a time (recommended), or everything at once.
4. **Explanations of technical words**: yes (recommended), or no.

Then one call: `python3 scripts/setup/settings.py set language=<language name in English, e.g. French> marketing_level=<none|some|pro> one_point_at_a_time=<yes|no> explain_terms=<yes|no>`. From now on, speak in the chosen language.

## 2. Prerequisites

Run `python3 scripts/setup/settings.py check`. Present the result plainly:

- **Python libraries** for the roadmap page and the report. If some are missing, say what they are for and offer to install them (multiple choice: install now, later). If yes, run the command given by `install_libraries`, then run `check` again to confirm.
- **Claude in Chrome** (recommended, not required): it reads pages that automatic search cannot see, and, with the user's consent, tools like Google Keyword Planner. Check whether it is connected: load the tool with ToolSearch (`select:mcp__claude-in-chrome__tabs_context_mcp`) and call it. Connected: say so. Not connected or tool missing: explain what it brings and what the study loses without it (each module will say what it could not read), and give the install steps one at a time if the user wants it now. Never blocking: the user can install it later.

Accounts (Google, Meta…) are not asked here: a module asks for an account only when this project needs it.

## 3. Permission profile

One AskUserQuestion call. Explain the three profiles in one line each:

- **Cautious**: the agent asks before any action other than reading.
- **Balanced** (recommended, default): it asks before deleting a file, writing outside the tool's folder, or sending data.
- **Autonomous**: it asks only before deleting a file.

Say that in every profile the agents never publish, buy or change anything in the user's accounts, never type a password, and never send project information to an outside tool.

Then: `python3 scripts/setup/settings.py set permission_profile=<cautious|balanced|autonomous>`. The guard (`scripts/hooks/guard.py`) applies it from the next action.

## 4. Finish

1. Run `python3 scripts/setup/settings.py complete`. If it reports missing answers, go back to the matching section.
2. Create `user/glossary.md` if missing (empty title line only).
3. Summarise the settings in a few plain lines, and say they can be changed with `/setup` at any time.
4. First setup only: propose `/start` to begin the first project (multiple choice: start now, later).

The preferences reach every new session through `user/preferences.md`, imported by `CLAUDE.md`. In this session, apply them from now on.
