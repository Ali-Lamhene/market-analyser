---
module: framing
sheet: validated
effort: low
upstream:
  pass1: []
---

# framing

## Identity

### 1. Purpose

What is the project, as the user declares it? This module fills `brief.md`.

### 2. When it applies

Always. It is the first module of every project and is never skipped.

### 3. Upstream modules

None. The welcome must be done first.

## Work

### 4. Inputs

- Dialogue with the user.
- The user's language and marketing level, known from the welcome.

### 5. Mandatory sections

- Product.
- Problem solved.
- Product type (app, website, physical object, service) and planned revenue model: they trigger the conditional sections that are not yes/no special cases (app, subscription, online sales).
- Countries and languages.
- Stage.
- Target in figures.
- Budget.
- Feasibility (time, skills, team).
- Founder's advantage.
- Competitors known to the user.
- Existing data.
- Decisions the study must inform.
- Yes/no answers to the 9 special cases.

### 6. Conditional sections

Each "yes" adds a few questions (for example: several countries: which ones, in what order).

### 7. Sources and read-only limits

- No web search.
- Everything is *declared by the user*.
- `risks` checks it later.

### 8. Know-how

- Main agent skill: `framing-interview`.
- `knowledge/special-cases.md` (list of the special cases).

### 9. Effort and split

Low. No researcher: this is a dialogue, done by the main agent.

## Outputs

### 10. Register

`brief.md`, with 4 common sections:

- summary;
- header;
- contradictions found (for example: target too high for the budget);
- claims to be checked by `risks`.

The other common sections: "not applicable".

### 11. YAML data and visuals

Project identity card at the top of the report (countries, stage, budget, target, special cases ticked). It feeds the KPI banner.

### 12. User tasks

Drop their documents in `inputs/` before `intake`.

## Control

### 13. Checks

- Light challenge: contradictions, gaps, claims to check.
- `verifier`: every rubric is filled or explicitly marked *unknown*.

### 14. Ageing

When the project is reopened after 6 months, the main agent asks whether the stage, budget or target has changed.

### 15. Handoff to reddit-helper

- Product.
- Problem.
- Country and language.
- Stage.
