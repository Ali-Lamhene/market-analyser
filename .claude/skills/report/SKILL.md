---
name: report
description: Produce the HTML report of the last frozen study version (report/v<n>.html), with the local script, not the AI. If a version is open, propose to freeze it first. Use for /report or when the user asks for the report.
---

# /report

1. Name the active project (R20) and read `state.md`.
2. A version is open: say so and propose `/done` first. If the user refuses, use the last frozen version and say which one.
3. No frozen version: say so and propose `/done`.
4. Generate the report with the local generator in `scripts/` (built at step D.20). It reads the registers and their YAML data; it costs no tokens. If the generator does not exist yet, say so plainly and stop: never write the HTML by hand.
5. Give the path `projects/<project>/report/v<n>.html` and say how to open it (double-click, or the browser). It works offline and prints to PDF.
6. Say in one sentence what the report puts first: state of the study and alerts.
7. Publishing online happens only if the user asks; never by default (R10).
