---
module: framing
sheet: validated
effort: low
upstream:
  pass1: []
items:
  known_competitor:
    required: []
    optional: [note]
  claim:
    required: [topic]
    optional: [answer_key]
---

# framing

## Identity

### 1. Purpose

What is the project, as the user declares it? Step 1 of the path: questions, no research. Its answers become the project parameters in the base.

### 2. When it applies

Always. It follows `/new-project` and is never skipped.

### 3. Upstream modules

None.

## Work

### 4. Inputs

- Dialogue with the user. The idea given to `/new-project` is the first answer.
- The user's preferences (language, marketing level), from `user/preferences.md`.

### 5. Mandatory answers

No income target (decision D5): step 3 compares scenarios to objective benchmarks; the personal judgement comes at the end of step 3.

Core (parameters the user can change later in the page):
- Idea (`framing.idea`).
- Area (`framing.area`): where the customers are.
- Target customers (`framing.target`), as the user supposes them.
- Planned price (`framing.price`): amount, currency, unit (per sale, per month, per hour…).
- Hours available (`framing.hours`): hours per week.
- Budget (`framing.budget`): money for marketing and launch, currency and period.

Context (parameters too):
- Problem solved (`framing.problem`), product type (`framing.type`), planned revenue model (`framing.revenue_model`).
- Stage (`framing.stage`), skills and team (`framing.team`), founder's advantage (`framing.advantage`).

Lists and decisions:
- Competitors known to the user: items `known_competitor` (name only).
- Existing documents: a user task to drop them in `inputs/`.
- Decisions the study must inform: decisions `pending`, answered at the end of the study.

Special cases: one parameter per case (`case.<name>`, see `knowledge/special-cases.md`).

### 6. Conditional answers

Each special case answered "yes" adds the questions of `knowledge/special-cases.md`; their answers go in the text of the case parameter.

### 7. Sources and read-only limits

- No web search, no subagent.
- Everything is *declared by the user*; a hesitation is *unknown*, with what would make it known.
- Claims about the law, a licence, a tax or a platform rule are never answered here: they become items `claim`, checked by `risks`.

### 8. Know-how

- Main agent skill: `framing-interview`.
- `knowledge/special-cases.md`.

### 9. Effort and split

Low. Main agent only.

## Outputs

### 10. Register

In the base, through `scripts/db/store.py`: keys with labels in the project's language, parameter values (author `user`, level `declared` or `unknown`), items, pending decisions, a user task for documents, and one conclusion: the summary (5 sentences at most) validated by the user.

### 11. Visuals

The roadmap page shows the parameters and the summary.

### 12. User tasks

Drop their documents in `inputs/`.

## Control

### 13. Checks

- By the main agent, no challenger: contradictions (for example, hours too few for the area, "no competitor" for a common need), gaps (*unknown* answers), claims for `risks`. Given one at a time at the end, without flattery (R18).
- Every mandatory answer is recorded, or recorded as *unknown*.

### 14. Ageing

When the project is reopened after 6 months, ask whether the stage, area, target, price, hours or budget changed. A change of area or target marks the affected modules `to_review`.
