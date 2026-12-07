---
module: plan
sheet: draft
effort: low to medium
upstream:
  pass2: [framing, demand, personas, risks, business-model, channels, synthesis]
---

# plan

## Identity

### 1. Purpose

What to do, in which order, with which budget?

### 2. When it applies

Always, in the second pass (wave 5).

### 3. Upstream modules

`demand`, `personas`, `risks`, `business-model`, `channels`, `synthesis`.

## Work

### 4. Inputs

- Priority persona.
- Chosen channels.
- Budget and calendar from `brief.md`.
- Seasonality.
- Risks.
- Decision from `synthesis`.

### 5. Mandatory sections

- 1 persona and the "before launch" stage first.
- **First 10 to 100 customers**: communities, people, named partners, contact by hand.
- Activation (activation indicator), retention, referral.
- Free actions (where to help without spam) and paid actions (network, allowed targeting, test budget).
- Budget and calendar per channel, aligned with the seasonality.
- Measurement plan: indicators and decision thresholds set in advance.
- "Launch" and "growth" stages in broad outline only.

### 6. Conditional sections

- Regulated sector: approval lead times in the calendar.
- Local service: local actions.
- Marketplace: launch order of the 2 sides.

### 7. Sources and read-only limits

Upstream registers. No new search, except to name precise communities or partners.

### 8. Know-how

- Main-agent skill: `action-plan-building`.
- `knowledge/first-customers.md` (new).

### 9. Effort and split

- Effort: low to medium.
- Main agent.
- One `researcher` only, to name the places and partners.

## Outputs

### 10. Register

`registers/plan/v<n>.md` and `marketing/v<n>/`: the blocks of rubric 5. Plus the 11 common sections.

### 11. YAML data and visuals

- Calendar (simple Gantt chart).
- Budget per channel.
- Table of indicators and thresholds.

### 12. User tasks

All the actions of the plan (the agent never publishes or pays).

## Control

### 13. Checks

- `verifier`:
  - total budget ≤ budget in `brief.md`, or an extension chosen by the user and written in `decisions.md`;
  - each action has an indicator;
  - thresholds set;
  - 1 persona at the start.
- Challenger:
  - plan too broad for the declared time;
  - action against a platform rule;
  - threshold impossible to measure.

### 14. Ageing

Reviewed at every version of the study.

### 15. Handoff to reddit-helper

Free actions planned on Reddit, and the calendar.
