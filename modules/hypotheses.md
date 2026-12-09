---
module: hypotheses
sheet: draft
effort: low
upstream:
  pass1: [framing, personas, business-model (light)]
---

# hypotheses

## Identity

### 1. Purpose

Which bets can kill the project, and how can they be tested fast and cheaply?

### 2. When it applies

- Always, in the first pass (wave 4).
- Re-run after field work: each bet becomes "confirmed", "refuted" or "inconclusive".
- This module drives the field work.

### 3. Upstream modules

- `personas`, `business-model` (light).
- Also uses `competitors`, `demand` and `risks` (already done, as upstream modules of `personas`).

## Work

### 4. Inputs

- Problem validation verdict.
- Priority personas.
- Demand verdict.
- Blocking risks.
- Price and break-even point.

### 5. Mandatory sections

- **3 to 5 bets**, ranked from the most deadly to the least deadly. Bet no. 1 is always "this problem exists and matters enough for people to pay".
- For each bet:
  - what we believe;
  - current evidence and its reliability;
  - test options among the means chosen by the user, cheapest first with a recommendation; the test chosen by the user;
  - **success threshold, set before the test**;
  - cost and time.
- **Minimum offer to test**: the smallest product that tests bet no. 1, what is cut, cost, time.
- **Interview method**: questions about past facts, without presenting the product; a reading grid.
- **Recruitment**: precise places to find people of each priority persona. Suggested: about 5 interviews per priority persona, optional; no minimum.
- **Menu of field-test means, chosen by the user** (once per project, before the bets): for each, what it tells, what it does not tell, cost, time, what the user must do; the user picks one, several or none (written in `decisions.md`). Means: physical (face to face, on-site observation, trade fairs, local events; digital: video call, phone, survey, test page, pre-sale, communities while respecting their rules, small test ad).
- **Test page text** (written here, because `creatives` only exists in the second pass):
  - headline, provisional promise, call to action;
  - waitlist form, described (not published);
  - checked against the forbidden claims of `risks` and the ad rules (no false promise);
  - it is not an ad message.

### 6. Conditional sections

- Marketplace: one bet per side, plus the "chicken and egg" bet.
- B2B: a bet on the decision cycle.
- Physical product: a bet on the manufacturing cost.
- Regulated sector: a bet on getting the approval.

### 7. Sources and read-only limits

- Sources: upstream registers only. No new web search, except to find recruitment places (forums, groups, events of the country).
- Limits: a bet becomes "confirmed" only with field work, never with web research alone.

### 8. Know-how

- Main-agent skill: `field-work-preparation`.
- `knowledge/running-a-customer-interview.md`.
- `knowledge/test-and-threshold.md` (new: test page, pre-sale, small ad, survey, thresholds derived from the project's own figures, then compared with dated public figures).

### 9. Effort and split

- Effort: low.
- Done by the main agent (synthesis of registers and dialogue on thresholds).
- One `researcher` only, for the recruitment places.

## Outputs

### 10. Register

`registers/hypotheses/v<n>.md`:

- table of bets;
- minimum offer;
- interview guide;
- recruitment plan;
- status of each bet after field work.

Plus the 11 common sections.

### 11. YAML data and visuals

- Table of bets (severity, current evidence, test, threshold, status).
- Simple mock-up of the test page.
- Status of bet no. 1 shown as an alert at the top of the report, as long as it is not tested.

### 12. User tasks

- Do the interviews.
- Publish the test page.
- Launch a small ad or a pre-sale (the agent never publishes or pays, rule 6).
- Drop the results in `inputs/`.

## Control

### 13. Checks

- `verifier`:
  - 3 to 5 bets;
  - bet no. 1 present word for word;
  - each bet has a test, a numeric threshold and a cost;
  - interview guide with no question about the future and no presentation of the product.
- Challenger:
  - a deadly bet forgotten;
  - threshold too low to decide;
  - test too expensive for the budget.

### 14. Ageing

No delay. Re-run as soon as field results arrive.

### 15. Handoff to reddit-helper

Questions to ask the community without selling (bet no. 1).
