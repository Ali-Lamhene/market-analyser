---
module: intake
sheet: validated
effort: low (medium if many documents)
upstream:
  pass1: [framing]
---

# intake

## Identity

### 1. Purpose

What do the documents already provided by the user say?

### 2. When it applies

Only if `inputs/` contains files. Re-run at each new drop; it then reads only the new files.

### 3. Upstream modules

`framing`.

## Work

### 4. Inputs

- Files in `inputs/` (texts, PDFs, spreadsheets, screenshots).
- `brief.md`.

### 5. Mandatory sections

- Inventory of the files (name, type, date, read or unreadable).
- Extracts sorted by target module.
- Reliability level of each extract.
- Contradictions between documents, and with `brief.md`.

### 6. Conditional sections

- Tool export (Keyword Planner, Search Console): *sourced*, with the tool and the export date.
- Personal note: *declared by the user*.
- Document that cites a source: level *declared by the user*, with the flag "to be checked" for the researcher of the module concerned.

### 7. Sources and read-only limits

- No web search: only `inputs/`.
- An unreadable file (bad scan, unknown format) is reported.

### 8. Know-how

`knowledge/judging-a-source.md`.

### 9. Effort and split

Low; medium if there are many documents. Done by a researcher (a lot of reading). Can be split between 3 researchers at most.

## Outputs

### 10. Register

`registers/intake/v<n>.md`:

- inventory;
- extracts by target module (each with its file and location: page, cell);
- contradictions.

The 11 common sections apply. The extracts are given as input to the researcher of the target module when it starts (a register is written only by its own module).

### 11. YAML data and visuals

No chart. Table of the documents used, in the report appendix, with the number of extracts per module.

### 12. User tasks

- Drop an unreadable file again in another format.
- Settle a contradiction between documents.

## Control

### 13. Checks

- No challenge.
- `verifier`:
  - every file is in the inventory;
  - every extract cites its file and location;
  - the target module exists.

### 14. Ageing

No re-run linked to age. An extract from a document more than 12 months old is marked "old", to be checked again by the researcher of the module concerned.

### 15. Handoff to reddit-helper

Nothing.
