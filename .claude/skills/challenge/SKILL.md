---
name: challenge
description: Challenge one module with the independent challenger (at most 2 rounds), or, without a module name, every module changed in the open study version. Run automatically at the end of each module, or manually with /challenge.
argument-hint: [module]
---

# /challenge $ARGUMENTS

You are the main agent. The subagents never talk to each other: you relay.

## 1. Which modules

- With a module name: that module, latest version.
- Without: every module changed in the open study version. If none is open, say so and stop.
- `intake` is never challenged. `framing` gets the light challenge. `creatives` gets the full challenge with the ad rule checks.
- Manual challenge: announce the cost (1 challenger per module per round, plus the researcher's answers) and wait for consent (R19). The automatic challenge inside `/run` is already included in its cost.

## 2. Round 1

Launch the `challenger` subagent with:
- the module, its version, the round (1), the challenge type (light, full, full with ad rules);
- the files to read: the draft or register, `sources.md`, `searches.md`, `fetch-log`, `modules/<module>.md`;
- the file to write: `research/<module>/v<n>-challenge-r1.md`, from `templates/challenge-round.md`.

Do not add your own opinion or the conclusions to its instructions.

When it returns, launch a **new** `researcher` with the draft path, the challenge file path, the module sheet, the remaining budget, and the instruction to answer each point (decision 2026-12-08: never resume the researcher that wrote the draft, even if it is still reachable; its 5-minute cache has expired and resuming it re-bills its whole context). It answers each point: *fixed* or *refused* with reason.

Acceptance: zero blocking point left and `scripts/verifier` passed (when it exists). Blocking points must be fixed. Important points are fixed if quick, otherwise listed as limits. Minor points are noted.

## 3. Round 2 (only if needed)

The challenger checks only the answers: *closed* or *still open*. File: `research/<module>/v<n>-challenge-r2.md`.

Never an automatic third round. The user may ask for one.

## 4. After

1. Write `challenges/<module>/v<n>-<date>.md` from `templates/challenge-summary.md`: every point, its severity and what was done with it.
2. A disagreement still open: present it to the user with both positions, without taking sides; the user decides; record it in `decisions.md`.
3. Status `challenged`, then continue the merge and presentation of `/run`.
4. Pass on every challenger point, counted, without softening (R18).
5. A method defect seen again and again may become a lesson in `knowledge/`, only anonymised and with the user's consent (R10).
