---
module: market
sheet: validated
effort: medium (high if several countries)
upstream:
  pass1: [framing, demand, personas]
---

# market

## Identity

### 1. Purpose

How many customers can be reached in 12 months, and for what possible revenue?

### 2. When it applies

Always, in the first pass (wave 4, because it quantifies the segments of `personas`). Re-run proposed if `personas` changes (for example after field work).

### 3. Upstream modules

- `framing`.
- `demand`.
- `personas`.

## Work

### 4. Inputs

- `brief.md` (countries, target in figures, budget).
- Segments and priority personas.
- Trend and volumes from `demand`.
- Prices found by `competitors` (already done, because it is upstream of `personas`).
- Extracts from `intake`.

### 5. Mandatory sections

- **Central figure, calculated bottom-up**, for each priority persona: number of people or companies in the country → share that has the problem → share reachable in 12 months with the declared budget → × price. Each step has a source or a named hypothesis. The reachable share is proposed by the agent from public rates (conversion, awareness) and marked *estimate*; the user can change it and the calculation updates.
- **3 scenarios** (low, central, high), never a single figure.
- **Top-down check**: total market size (studies, public revenue of competitors), only to check that the central figure is plausible (the market share it assumes).
- **Comparison with the target** from `framing`: reachable, tight or out of reach.
- Non-priority segments: order of magnitude only.
- Market trend (growing, stable, declining), with the trend from `demand`.
- The terms TAM/SAM/SOM are explained in one line if they are used.

### 6. Conditional sections

- Several countries: one calculation per country.
- Marketplace: both sides counted; the smaller side limits the total.
- B2B: number of companies (official registers of the country), yearly basket.
- Local service: population of the catchment area only.
- Subscription: revenue over 12 months, not the monthly price alone.
- App: download tiers of competitors as a check.

### 7. Sources and read-only limits

- Primary: statistics institutes of the country, company registers, annual reports and public accounts of competitors.
- Secondary: professional federations, dated press.
- Weak: headline figures from paid studies, announcements like "the market will be worth X billion in 2030", for leads only.

Limits, said simply:

- paid studies are not bought;
- the reachable share is an *estimate*;
- statistics are sometimes old; the year is always noted.

### 8. Know-how

- `knowledge/judging-a-source.md`.
- `knowledge/bottom-up-market-sizing.md` (new: steps, 3 scenarios, top-down check, TAM/SAM/SOM in simple words, public conversion rates).

### 9. Effort and split

Medium; high if several countries. Can be split by country (3 researchers at most).

The researcher finds the figures; a script does the calculation from the YAML. When the user changes a hypothesis, the script recalculates without re-running any research.

## Outputs

### 10. Register

`registers/market/v<n>.md`:

- step-by-step calculation per priority persona;
- named hypotheses;
- 3 scenarios;
- top-down check;
- comparison with the target;
- non-priority segments;
- trend.

11 common sections.

### 11. YAML data and visuals

- YAML with each step of the calculation (value, source or "hypothesis", date, reliability level), read by the script.
- Funnel per priority persona (population → has the problem → reachable → revenue).
- 3 scenarios as bars, with a line for the target from `framing`.
- Central revenue in the KPI banner.

### 12. User tasks

- Access to a study without buying it (library, chamber of commerce), dropped in `inputs/`.
- Correct the reachable share if they know their market better.
- B2B: drop their own figures (customer file, quotes) in `inputs/`.

## Control

### 13. Checks

- `verifier`:
  - every step has a source or "hypothesis";
  - 3 scenarios present, low ≤ central ≤ high;
  - figures in the register = output of the script;
  - year of each statistic noted;
  - amounts in the currency of the target country;
  - comparison with the target present.
- Challenger:
  - central figure backed only by a weak source;
  - reachable share unrealistic for the budget;
  - inconsistent top-down check (assumed market share too high);
  - double counting between personas;
  - statistic from the wrong country.

### 14. Ageing

Re-run proposed after 12 months.

### 15. Handoff to reddit-helper

Nothing.
