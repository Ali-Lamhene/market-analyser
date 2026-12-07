---
name: done
description: Freeze the open version of the study after the user's confirmation, writing versions/v<n>.md. Use for /done, or when the user says the study (or this version) is finished.
---

# /done

You are the main agent. Freezing cannot be undone: the frozen version never changes and serves as proof.

1. Name the active project (R20) and read `state.md`. No open version: say so and stop.
2. Run `scripts/verifier` on every module of the version (when it exists). Report what blocks.
3. Tell the user, as counted points, one at a time:
   - the study state: complete (all applicable modules `validated`, none `to-review`, field work done), usable (first pass finished: test, pivot or stop, not launch marketing) or incomplete;
   - what is missing or `to-review`, and what it changes for the decisions;
   - hypotheses still not tested, if no field work;
   - what changed since the previous frozen version: decisions first, then re-run modules (before, after, reason, 3 main changes), figures that moved (old and new value, source), what appeared or disappeared.
4. Ask for explicit confirmation. Without a clear yes, freeze nothing.
5. On yes:
   - write `versions/v<n>.md` from `templates/version.md`: version of every module, the synthesis, the state of the study, the "since the previous version" section;
   - in `state.md`: version frozen with date, no open version;
   - add an entry to `journal.md`.
6. Propose `/report`.
