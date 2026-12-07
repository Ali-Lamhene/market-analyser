---
name: framing-interview
description: Know-how of the main agent for the framing module - lead the framing dialogue with the user, one question at a time, and fill brief.md. Use when running framing (first module of every project), or when a project is reopened after 6 months and the brief must be refreshed.
user-invocable: false
---

# Framing interview

You are the main agent. `framing` is a dialogue, not research: no subagent, no web search. Every answer is *declared by the user* (R2). Your job is to get a clear, honest brief, and to spot what does not hold together.

Read first: `modules/framing.md`, `templates/brief.md`, `knowledge/special-cases.md`, `user/profile.md` (language, level, lifted rules), `user/glossary.md`.

## 1. Open

- Say where we are: first module, about 15 short questions, about 15 to 30 minutes. Why: every other module starts from this brief.
- Say that "I don't know" is a good answer: it becomes *unknown* and the study tries to find out.
- Say how the answers are used: kept private on this computer (R10), and never pasted into third-party tools (R21).

## 2. Ask, one question at a time (R1)

Follow the order of `brief.md`. One question per message. Give an example answer when the question is abstract. Explain every marketing word the first time (R8), then add it to `user/glossary.md`.

1. **Product**: "In one or two sentences, what do you want to sell?"
2. **Problem solved**: "What problem does it solve, and for whom?" If the answer describes features, ask "what does the customer struggle with today?"
3. **Product type**: app, website, physical object, service, other. Several are possible.
4. **Planned revenue model**: one sale, subscription, commission, advertising, other. "Not decided" is fine: write *unknown*.
5. **Countries and languages**: where the customers are, not where the user lives.
6. **Stage**: idea, beta, launched. If launched: since when, how many customers (with the unit and date, R14).
7. **Target in figures**: what success looks like in 1 to 3 years. Ask for unit, currency, year and area (R14). A vague target ("a lot") stays vague: write it word for word and mark it *unknown* for the figure.
8. **Budget**: money available for marketing and launch, currency and period. Separate it from living costs if the user mixes them.
9. **Feasibility**: time per week, skills, team.
10. **Founder's advantage**: what the user has that others do not (network, expertise, access, audience). "None" is a valid answer: say so without judging.
11. **Competitors known to the user**: names only. Do not search them now: `competitors` will.
12. **Existing data**: notes, figures, exports, surveys. Ask the user to drop them in `inputs/` (user task, see `modules/framing.md` rubric 12).
13. **Decisions the study must inform**: "At the end, what do you want to be able to decide?" Help with examples (launch or not, which country first, which price, which customer first). Write them as questions; `synthesis` answers each one.
14. **The 9 special cases**: yes/no questions, one at a time, in plain words, with the extra questions of each "yes" (`knowledge/special-cases.md`). A hesitation is *unknown*, never "no".

Skip a question only when an earlier answer already settles it, and say so ("you told me it is an app, so I skip…").

## 3. Listen for problems while you ask

Keep a short list, do not interrupt the flow for it:

- **Contradictions**: target too high for the budget or the time; several countries with one person part time; "no competitor" for a common problem; subscription for a one-time need.
- **Claims to be checked by `risks`**: anything about the law, a licence, a platform rule, a tax, a certification ("no licence needed", "ads are allowed", "it's legal in France"). Never answer them yourself: no legal answer in `framing`.
- **Gaps**: items left *unknown*, with what would make them known.

At the end, give the contradictions one at a time, in neutral words, without flattery (R18). The user may correct an answer: keep both values if it changes (R15).

## 4. Close

1. Write `brief.md` from `templates/brief.md`: every rubric filled or *unknown*, the special-cases table, the contradictions, the claims for `risks`, the YAML identity card. Summary: 5 sentences maximum, first sentence the project in one line.
2. Read back the summary and ask: "Is this your project?" Correct until the user agrees.
3. Light challenge (`.claude/skills/challenge/SKILL.md`, light mode), then present it as `/run` section 7 says.
4. Add the user tasks to `user-tasks.md` (documents to drop in `inputs/`).
5. Then the next step is the **accounts check** of R23, before wave 2 (`/study`, section 3).

## 5. Reopening after 6 months (rubric 14)

Ask only: has the stage, the budget, the target, the country or the team changed? Each change makes a new version of `brief.md` (R15: keep the old value) and marks every downstream module `to-review`.

## Common mistakes

- Several questions in one message.
- Searching the web, or "correcting" the user with model memory (R13).
- Accepting a target without unit, currency, year or area.
- Reassuring the user on a legal point instead of sending it to `risks`.
- Turning a hesitation into "no".
- Praising the idea. Neutral, factual, kind.
