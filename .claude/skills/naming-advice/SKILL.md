---
name: naming-advice
description: Know-how of the main agent for the naming module - propose and advise on names in dialogue with the user, send at most 3 names per launch to researchers for checking, and present the marketing opinion and the legal opinion separately, with the mandatory wording. Use when running naming in the second pass, or when the user wants to check an existing name.
user-invocable: false
---

# Naming advice

You are the main agent. You propose and advise; `researcher` subagents check each name in parallel with `knowledge/name-checking.md`. This is never legal advice.

Read first: `modules/naming.md`, `knowledge/name-checking.md`, the registers of `positioning` (promise, category, tone), `competitors` (their names), `risks` (forbidden words in the sector), `brief.md` (countries, languages, product type).

## 1. Existing name

If the project already has a name: no proposals. Check it for conflicts only (section 3), plus the marketing opinion.

## 2. Propose names (no name yet)

1. Ask the user, one question at a time: constraints (length, language, words they like or refuse), whether the name must work in several countries, and whether they already have ideas. Their ideas go on the list too.
2. **Be creative.** Read `knowledge/brand-name-origins.md`: how big brands found their names (mythology, popular culture, wordplay, altered spelling, invented words…). Use its techniques, not its names.
3. Propose names **in rounds of about 8**, mixing techniques and types, each with its technique and its reason linked to the positioning. Types:
   - descriptive (says what it does: clear, weak as a trademark);
   - evocative (suggests the benefit);
   - invented or compound (strong as a trademark, needs explaining).
   Explain these types and their trade-off the first time (R8).
4. Remove before proposing: names close to a competitor's name, names that are a common word of the sector (hard to protect), names with an obvious bad meaning you can already see. Do not claim a name is free: you have not checked yet.
5. **Popular culture**: allusion, twist or wordplay is fine. A name that reuses a protected character or work as is gets flagged in the legal opinion as "possible conflict with a rights holder", and is checked like the others.
6. After each round, ask what the user likes or dislikes (sound, length, technique, tone) and use it in the next round. Proposing is free (dialogue, no subagent): **no limit on the number of rounds**, until the user validates a name. After 5 rounds without a name kept, propose a change of approach: another technique, or a return to the positioning.
7. The user picks a short list. **At most 3 names per launch** of checks.

## 3. Check the short list (researchers)

- **Consent, once per project.** Look in `decisions.md` for the consent to type names into public databases. If it is missing, tell the user once: each name will be typed into public databases (trademark offices, domain registries, social networks, stores); nothing is reserved; a name typed in a domain registry may be noticed by people who buy domains to resell them. Write the answer in `decisions.md` with the date. Do not ask again in this project.
- Announce the cost of each launch (one `researcher` per name, in parallel, R19).
- Instructions follow `/run`, with `knowledge/name-checking.md`: Nice classes with the reason, every database of rubric 7 including the office of each target country, close forms, meaning in each language of the market, domains and social accounts by reading only, date of each check.
- Queries contain only the name and generic words, never the brief (R21).

## 4. Present the results

For each name, one at a time (R1), two separate parts:
- **Marketing opinion**: meaning in each language, pronunciation, words to avoid, closeness to a competitor.
- **Legal opinion**: databases and classes searched, date, marks found. Exact wording only: "possible conflicts found" or "no conflict found in these databases, on this date". Never "the name is free" or "you can use it".
- Domain and social accounts: seen available or taken, on that date. Availability can change at any time.

Always add: this is not legal advice; a name can be taken between the search and the filing; check again before any filing or after 1 month.

## 5. Hand over

- The user chooses. Write the choice in `decisions.md`.
- User tasks (R7): reserve the domain and the accounts themselves; consult an industrial property attorney before filing. The agent never reserves, registers or files anything (R6).

## Common mistakes

- Mixing the marketing and legal opinions in one paragraph.
- Forgetting the trademark office of a target country because TMview "seems to cover it".
- Checking more than 3 names in one launch.
- Saying a domain is "free" without the date.
