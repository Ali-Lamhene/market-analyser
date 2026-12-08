# Register: {{module}} v{{n}}

<!-- Written only by the main agent, in registers/<module>/v<n>.md, after reviewing the draft (R9, R16). Same 11 common sections as the draft, cleaned and checked. The draft's queries go to searches.md, its sources to sources.md, its tasks to user-tasks.md. -->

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
visuals: []       # the visuals of the module sheet (rubric 11). One entry each, with a type:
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
