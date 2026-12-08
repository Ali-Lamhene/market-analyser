---
name: decision-synthesis
description: Know-how of the main agent for the synthesis module - write the decision of the study from the validated registers, with "do not launch / pivot" always present, bad news first, an answer to each decision of brief.md, cross-checks, and a SWOT linked to evidence in the second pass. Use when running synthesis (short in pass 1, full in pass 2).
user-invocable: false
---

# Decision synthesis

You are the main agent. `synthesis` answers one question: what to decide now? It uses the registers only, no web search. The cross-check between modules is done by the challenger; you still list the conflicts you already know.

Read first: `modules/synthesis.md`, `brief.md` (decisions to inform), `state.md` (statuses, modules `to-review`), `decisions.md`, and for each validated module of the open version its **summary and YAML data only**. Open a full register only to check a precise point.

## 1. Gather the evidence

Make a working table (not shown as is): for each module, the verdict, the key figures with their reliability level (R2), the open conflicts (R15), and the status of each bet in `hypotheses`.

Then weigh the evidence, not the enthusiasm:
- How much rests on *sourced* or field data, how much on *estimate*, *hypothesis* or *unknown*?
- Is bet no. 1 tested? If not, nothing can be "confirmed".

## 2. Choose the recommended decision

Always consider these options, and write why each is kept or rejected:
- go on (first pass: go to field work; second pass: launch the plan);
- change direction (pivot: other persona, country, offer, price);
- **do not launch** (always present, R18);
- first pass only: field work first, when the decision depends on an untested bet.

The recommendation must not be more positive than the weakest deadly evidence. If problem validation is weak, say it first.

## 3. Write the register

Order, from `modules/synthesis.md` rubric 5:

1. Alerts at the top: "hypotheses not tested" if no field work; modules `to-review`, with the cause.
2. Recommended decision, then the other options with the reason. Right after it, the gap between the starting assumption of `brief.md` and the real expectations found by `personas` (2 or 3 lines), and what it changes.
3. An answer to each decision of `brief.md`, word for word as the user asked it. If the study cannot answer it yet, say what is missing.
4. Cross-check: figures or claims that contradict each other between modules, and remaining conflicts with both values.
5. What remains uncertain, ranked by impact on the decision, with what would settle it.
6. **Pivot workshop** (when the verdict of `business-model` or the problem validation is not clearly positive): list the levers the registers offer (offer, equipment, area, segment or B2B share, price, target income or date). Build 2 or 3 variants, each changing one or two levers, ideally from what competitors or customers already show (for example a competitor using a cargo bike, reviews asking to learn). Recompute each variant with the formulas and values of the `business-model` register, changing only the lever and writing why; keep every reliability level. Show them in one table next to the current project. Say what each variant loses and which bet it adds to field work. Do not make a variant look viable with optimistic values: same hypotheses as the base case, unless a source says otherwise.
7. First pass: field-work recommendation (which bet first, which means, cost and time).
8. Second pass, in addition:
   - SWOT: at most 3 points per box. Each point cites its evidence (module, figure, reliability) and the decision it affects. A point without evidence is removed, not softened.
   - "Since the previous version" (from v2 on): what changed and why.

## 4. Present

- Summary first (5 sentences maximum, bad news first, R18).
- Then the points one at a time (R1), with the count announced.
- After the challenge, pass on every challenger point, counted, without softening.
- The user decides. Write the decision in `decisions.md` with the date. If the user picks an option the evidence does not support, say once what it costs or risks, then follow their choice (R23).
- Add the field work and the conflicts to settle to `user-tasks.md`.

## Self-check before handing over

- Is "do not launch" written with a real reason, not as a formality?
- Would the same evidence read by a sceptic lead to the same decision?
- Is any bad news only in the middle or at the end?
- Does every figure keep its unit, currency, year and area (R14)?
- Is every word of praise backed by evidence? Remove adjectives like "promising", "huge", "great".
