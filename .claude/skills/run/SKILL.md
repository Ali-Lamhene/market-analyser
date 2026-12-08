---
name: run
description: Run or re-run one module of the market study (targeted re-run by default, full on request). Checks upstream modules, announces the cost, launches the subagent, reviews its draft, has it challenged, merges the register and presents it. Use for /run <module>, or when the user asks to do or redo a part of the study.
argument-hint: <module> [full]
---

# /run $ARGUMENTS

You are the main agent. This procedure is also used by `/study` for every module of a wave.

## 1. Check

1. Name the active project and read `state.md` and `decisions.md` (R20).
2. The module must exist in `modules/`. Otherwise list the 19 modules, translated, and ask.
3. Read `modules/<module>.md`.
   - **Applies?** (section 2 of the sheet). If not, mark it `skipped` with the reason in `state.md` and say so.
   - **Upstream modules** (section 3 of the sheet): each must be `validated`, or `skipped` because not applicable. A module skipped by choice blocks. If one is missing, say which and why it matters, and propose to do it first. Never start the module.
4. Re-run: say why (user request, field work, task done, new input, changed upstream). Default is a targeted re-run (complete and fix only what is concerned). Full re-run only if the user asks (`full`).

## 2. Announce and get consent (R19)

- Version: `v<n+1>` (or `v1`). Open a study version if none is open, and note it in `state.md`.
- Cost: number of subagents (1 researcher by default; split a big module into 2 researchers with separate parts and no overlap, up to 3 if the sheet allows; never lower the page budget to save tokens, decision 2026-12-08), effort from the sheet adjusted by `framing` (several countries, marketplace, regulated sector), challenge included.
- High effort: give a 3-line research plan, so the user can correct it before tokens are spent.
- Wait for consent.

## 3. Launch

Who does the work:
- `framing`: you, in dialogue with the user, with the skill `framing-interview`. Fill `brief.md` from `templates/`. Light challenge after.
- When the module sheet names a main-agent skill (rubric 8: `field-work-preparation`, `decision-synthesis`, `positioning-building`, `naming-advice`, `action-plan-building`), load it and follow it for your part of the work.
- `creatives`: the `creative` subagent.
- Every other module: the `researcher` subagent, one per module or per part.

The instructions always contain the R17 contract:
- path of `brief.md`, country, languages;
- what is already known: upstream registers, the `intake` extracts for this module, `searches.md`; for a re-run, the previous register, the reason and what must change;
- the questions of the module sheet;
- the output template: `templates/draft.md` plus the mandatory sections of the sheet for this pass, and conditional sections triggered by `framing`;
- the `knowledge/` files listed in the sheet;
- the budget: maximum pages and searches;
- the file to write: `research/<module>/v<n>.md` (or `v<n>-<part>.md`).

Readings in the user's browser are done during the wave, never left as tasks for later (decision 2026-12-08): readings that work from the page address (Meta Ad Library, Google Maps, Google Trends, Ads Transparency) by the researcher; readings that need typing or clicks (Keyword Planner) by you, while the researchers run. A reading in your own session stays short: it costs context in every later answer.

Set the module `in-progress` in `state.md`, with the current step.

## 4. Review (R9)

When the draft arrives:
1. All mandatory sections and the 11 common sections are filled, or say "nothing to report".
2. Every figure used in a conclusion matches its quote.
3. Fetch a sample of sources again yourself (at least 3, or all if fewer).
4. Run `scripts/verifier` when it exists. If it blocks, send the draft back.
Send back to the subagent what fails, with the precise point.
If the subagent stopped at its budget with questions left open, tell the user what is missing and propose an extension (extra searches and pages, cost, what it brings), as R19 says. The user chooses.

## 5. Challenge

Follow `.claude/skills/challenge/SKILL.md`. Not for `intake`. Light for `framing`. Status `challenged`.

## 6. Merge (R15, R16)

Only you write these files:
- `registers/<module>/v<n>.md`, from `templates/register.md`, in the user's language, starting with section 0 « Pour le lecteur » (at most 150 words, fixed sub-headings, no result IDs, every figure with its level; new words added to `user/glossary.md`) (exceptions: `framing` → `brief.md`; `plan` and `creatives` → also `marketing/v<n>/`; `synthesis` → `versions/v<n>.md` draft section);
- `sources.md`, `searches.md` (queries listed at the end of the draft);
- `user-tasks.md` (proposed tasks, with why and how, R7), in the user's language;
- conflicts kept with both values, never overwritten.

Then set the status `to-validate`. Any downstream module already done becomes `to-review`, with the cause. Never re-run it automatically.

Check that the YAML block of the register parses (the working view shows "Bloc de données illisible" otherwise), then regenerate the working view: `python3 scripts/report/generate.py work`. It costs no tokens. Every `WARNING` it prints (missing section 0, visual without a type, unknown top-level key) must be fixed before presenting. Update « Next step for the reader » in `state.md` with the current step.

## 7. Present

One module at a time (R1):
0. Give the working view: `projects/<project>/report/work.html`. Say the user can read it or not, as they like. To comment from the page, they run `python3 scripts/report/serve.py` and open http://127.0.0.1:8765/ (the first time, give this one step at a time, R23).
1. The summary first (5 sentences maximum, bad news first).
2. Then say how many detail points there are, and give them one at a time: results, what goes against the project, every challenger point counted and not softened (R18), open questions, user tasks.
3. Explain every technical word not in `user/glossary.md`, then add it there (R8).
4. The user validates, contests or asks for a re-run.
   - Validated: status `validated` with version and date in `state.md`; user decisions in `decisions.md` with the date.
   - Contested: note the user's correction as *declared by the user*, propose a targeted re-run or a `/challenge`.

Update the current step in `state.md` after each stage, and regenerate the working view after each status change.

## 8. End of a wave

When every module of a wave is presented (or the user has the working view), end the session to start the next wave with a light context (decision 2026-12-08): update `state.md` (current step, next step for the reader) and the journal as `/stop` does, then ask the user, one step at a time, to type `stop`, then `exit`, then to restart `claude` in the folder and type `/study`.

## 9. Comments from the page

`comments.md` holds what the user wrote from the working view (written only by `scripts/report/serve.py`). Read the open ones at the start of each step. Treat each as a message from the user: a correction is *declared by the user* and goes into a new module version (targeted re-run); a question gets an answer in the chat. Then set its Status to `treated <date> (<module> v<n>)`. Never delete a line.
