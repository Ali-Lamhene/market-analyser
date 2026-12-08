---
module: synthesis
sheet: draft
effort: low; medium
upstream:
  pass1: [framing, market, risks, hypotheses, offer]
  pass2: [framing, market, risks (full), hypotheses, offer, environment, business-model (full), positioning, channels]
---

# synthesis

## Identity

### 1. Purpose

What to decide now?

### 2. When it applies

- First pass, short (wave 6): field work, change direction, or stop.
- Second pass, full (wave 4).

### 3. Upstream modules

Separate for each pass:

- First pass: `market`, `risks`, `hypotheses`, `offer` (and all modules already done).
- Second pass, in addition: `environment`, `business-model` (full), `positioning`, `channels`.

## Work

### 4. Inputs

- Validated registers of the open version.
- Their YAML data.
- Decisions in `brief.md`.

### 5. Mandatory sections

- Recommended decision at the top, with the "do not launch / pivot" option always present (rule 18).
- If the problem validation is weak, say it first.
- Gap between the starting assumption and the real expectations (from `personas`), in 2 or 3 lines, and what it changes for the decision.
- An answer to each decision in `brief.md`.
- **Cross-check between modules**: figures and claims that contradict each other, remaining conflicts (rule 15).
- What remains uncertain.
- **Pivot workshop** (both passes, mandatory when the verdict of `business-model` or the problem validation is not clearly positive): 2 or 3 variants of the project, each changing one or two levers found in the registers (offer: for example repair plus teaching the customer; equipment: for example cargo bike instead of van; area; customer segment or B2B share; price; target income or date). For each variant: what changes, the figures recomputed with the same formulas and values as `business-model` (margin, break-even, hours per day, launch budget, income reached), each figure with its reliability level, what the variant loses, and which bet it adds for field work. No new web search, except one short targeted check announced to the user (R19) when a lever has no figure at all. Variants are proposals, never the recommendation by default; "do not launch" stays an option.
- First pass: field-work recommendation (what to test first, with which means).
- Second pass, in addition:
  - SWOT with at most 3 points per box, each linked to a piece of evidence and a decision;
  - "since the previous version", from v2 on.

### 6. Conditional sections

- Field work not done: "hypotheses not tested" at the top.
- Modules `to-review`: listed as an alert.

### 7. Sources and read-only limits

Registers only. No web search.

### 8. Know-how

Main-agent skill: `decision-synthesis` (SWOT linked to evidence, no flattery).

### 9. Effort and split

- Low in the first pass, medium in the second pass.
- Written by the main agent from the YAML data and the summaries (no full re-reading of the registers).
- The cross-check is done by the challenger.

## Outputs

### 10. Register

`registers/synthesis/v<n>.md`:

- decision;
- answers to the decisions;
- cross-check;
- uncertainties;
- pivot workshop (variants and recomputed figures);
- SWOT in the second pass.

Plus the 11 common sections.

### 11. YAML data and visuals

- Chapter 2 of the report (summary and decision).
- SWOT in 4 boxes.
- Table comparing the current project and the pivot variants (same rows: margin, break-even, hours per day, launch budget, income reached; reliability per cell).
- State of the study in the KPI banner.

### 12. User tasks

- Do the recommended field work.
- Settle the remaining conflicts.

## Control

### 13. Checks

- `verifier`:
  - "do not launch" option present;
  - each SWOT point refers to a piece of evidence and a decision;
  - at most 3 points per box;
  - each decision in `brief.md` has an answer;
  - pivot workshop present when required, each variant with recomputed figures and their levels.
- Challenger:
  - conclusion more positive than the evidence;
  - bad news buried;
  - contradiction between modules not raised;
  - pivot variant recomputed with values that differ from `business-model` without saying why, or made to look viable by optimistic hypotheses.

### 14. Ageing

Redone at every version of the study.

### 15. Handoff to reddit-helper

Nothing.
