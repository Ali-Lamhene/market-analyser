---
module: environment
sheet: draft
effort: low
upstream:
  pass2: [framing]
---

# environment

## Identity

### 1. Purpose

What is changing around the project (laws, economy, technology, society) that changes a decision?

### 2. When it applies

- Always, in the second pass (wave 1).
- Only what changes a decision. "Nothing that changes a decision" is a valid result.

### 3. Upstream modules

`framing`.

## Work

### 4. Inputs

- `brief.md` (countries, sector, decisions).
- Trend from `demand`.
- Risks from `risks`.

### 5. Mandatory sections

- Changes under way or announced, sorted into laws, economy, technology, society.
- For each change: date, source, likely effect, decision affected.
- What was searched for without finding anything.

### 6. Conditional sections

- Several countries: one block per country.
- Generative AI: changes in AI costs and AI rules.
- Regulated sector: texts in preparation.

### 7. Sources and read-only limits

- Primary: official websites (governments, regulators, statistics institutes).
- Secondary: recognised press, dated.
- Weak: previews of paid "trends" reports, for leads only.

### 8. Know-how

`knowledge/judging-a-source.md`.

### 9. Effort and split

- Effort: low.
- One `researcher`.

## Outputs

### 10. Register

`registers/environment/v<n>.md`: table of changes. Plus the 11 common sections.

### 11. YAML data and visuals

Timeline of the dated changes.

### 12. User tasks

- Usually nothing.
- If needed: access to a study through a library or a chamber of commerce (CCI).

## Control

### 13. Checks

- `verifier`: each change has a date, a source and a decision affected.
- Challenger:
  - generic trend with no effect on a decision;
  - weak source alone;
  - duplicate of `risks`.

### 14. Ageing

Re-run proposed after 12 months.

### 15. Handoff to reddit-helper

Nothing.
