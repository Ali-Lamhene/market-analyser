---
module: positioning
sheet: draft
effort: medium
upstream:
  pass2: [framing, competitors, personas]
---

# positioning

## Identity

### 1. Purpose

Which place to take against the competitors, and with which promise?

### 2. When it applies

- Always, in the second pass (wave 1).
- Relies on `competitors`. A re-run of `competitors` is proposed if its register is more than 6 months old.

### 3. Upstream modules

`competitors`, `personas`.

## Work

### 4. Inputs

- The 3 circles and the sheets of the competitors.
- Priority personas and their words.
- Founder's advantage (`brief.md`).
- Field-work results.

### 5. Mandatory sections

- Priority segment: who to start with (taken from `personas` or from the user's choice).
- Category: the box in which the customer files the product.
- Reference alternative: what the customer would use otherwise.
- Provable difference: what only the project does, with evidence.
- Promise in the customers' words, verifiable.
- Barriers to entry and defensibility (platform power taken from `competitors`).
- Positioning map on 2 axes that matter to customers (axes justified by the reviews).
- Optional: tone and brand identity.

### 6. Conditional sections

- Marketplace: a promise for each side.
- Several countries: check that the category exists in each country.
- B2B: a promise per role.

### 7. Sources and read-only limits

- Sources: upstream registers; competitors' pages, to check their current promises.
- Limits: a difference that is not proven is marked *hypothesis* and becomes a bet.

### 8. Know-how

- Main-agent skill: `positioning-building`.
- `knowledge/judging-a-source.md`.

### 9. Effort and split

- Effort: medium.
- One `researcher` checks the competitors' promises.
- The main agent proposes the positioning and discusses it with the user.

## Outputs

### 10. Register

`registers/positioning/v<n>.md`: the blocks of rubric 5. Plus the 11 common sections.

### 11. YAML data and visuals

- Positioning map (2 axes, competitors placed with a source).
- Positioning sentence at the top of chapter 5 of the report.

### 12. User tasks

Test the promise with a few people from the priority segment.

## Control

### 13. Checks

- `verifier`:
  - each element of rubric 5 filled;
  - promise linked to a customer quote;
  - map axes justified.
- Challenger:
  - difference already offered by a competitor;
  - promise that cannot be verified;
  - axes chosen to flatter the project.

### 14. Ageing

Re-run proposed after 12 months, or as soon as `competitors` changes.

### 15. Handoff to reddit-helper

Positioning, promise, provable difference.
