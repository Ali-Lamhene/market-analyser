# Register: {{module}} v{{n}}

<!-- Written only by the main agent, in registers/<module>/v<n>.md, after reviewing the draft (R9, R16), in the user's language (decision 2026-12-08: the registers are read by the user; the drafts, templates and tool files stay in English). Section 0 for the reader, then the same 11 common sections as the draft, cleaned and checked. The draft's queries go to searches.md, its sources to sources.md, its tasks to user-tasks.md. -->

## 0. Pour le lecteur
<!-- Written by the main agent at the merge, in the user's language (French headings shown here; use the same six sub-headings translated). At most 150 words in all. Plain words, no result IDs (R12b…), every figure with its reliability level in italics (*sourcé*, *estimation*…). Bad news before good news (R18). The working view shows this block first; everything else is folded under "Voir les preuves". -->

### Verdict
<!-- 2 or 3 sentences: the conclusion for the project, bad news first. -->

### Mauvaises nouvelles
<!-- 3 to 5 bullets, each with its level. -->

### Bonnes nouvelles
<!-- 0 to 3 bullets, each with its level. -->

### Chiffres clés
<!-- 3 to 5 bullets: label : value with unit *level*. Only figures for the project's own area and need (R14). National or generic figures, if useful, go in one last bullet starting « Indication, France entière : » (translated). In the results too, the project's area comes first and wider areas after, under « Indication: <area> » (R14 display order). -->

### Ce que vous devez faire
<!-- Task numbers from user-tasks.md, and the questions or choices to settle with the main agent. -->

### Mots expliqués
<!-- Each technical word used above that is not yet in user/glossary.md, one line each; then add them to the glossary (R8). -->

## 1. Summary

## 2. Header
- Module: {{module}}
- Version: v{{n}}
- Pass: {{pass}}
- Date: {{date}}
- Upstream versions used:
- Draft(s): research/{{module}}/v{{n}}.md
- Challenge: challenges/{{module}}/v{{n}}-<date>.md
- Status: to-validate

## 3. Results

## 4. Against the project

## 5. Not found / not verified

## 6. Limits and how to go further

## 7. Conflicts

## 8. User tasks

## 9. Questions for the user

## 10. Impact on `brief.md` decisions

## 11. Method

```yaml
# Read by scripts/report/generate.py. Must parse: quote any text that holds ": " or starts with a quote.
data: []          # one entry per figure, same fields as the draft (id, label, value, unit, currency, year, area, reliability, source, quote)
kpi: []           # KPI banner at the top: - {label: "...", value: "...", reliability: estimate}
alerts: []        # top alerts: - {level: blocking | warn | info, text: "..."}
visuals: []       # the visuals of the module sheet (rubric 11). One entry each, with a type (mandatory: a block without a type, or any other top-level key, is refused by the generator and listed under « À corriger »). Titles and columns in the user's language:
  # - {type: bar | line, title, labels: [..], series: [{name, values: [..], reliability}], target: {label, value}, unit, x_label, y_label}
  # - {type: scatter | bubble, title, x_label, y_label, points: [{label, x, y, size, reliability}]}
  # - {type: funnel, title, unit, steps: [{label, value, reliability}]}
  # - {type: gantt, title, tasks: [{label, start: "2027-01-01", end: "2027-02-15"}]}
  # - {type: table, title, columns: [..], rows: [[..], ..]}   (a cell "sourced", "estimate"... becomes a badge)
  # - {type: matrix, title, x_label, y_label, x_levels: [..], y_levels: [..], items: [{label, x, y}]}
  # - {type: circles, title, circles: [{name, items: [..]}, ..]}   (outer circle first)
  # - {type: swot, strengths: [..], weaknesses: [..], opportunities: [..], threats: [..]}
  # - {type: timeline, title, events: [{date, label, reliability}]}
  # Every visual may add reliability and note. Estimates and hypotheses are drawn light and dashed.
```
