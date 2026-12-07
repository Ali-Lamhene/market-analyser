---
module: business-model
sheet: draft
effort: pass 1 low; pass 2 medium
upstream:
  pass1: [framing, competitors]
  pass2: [framing, competitors, market, offer, risks (full), channels, operations]   # operations only if it applies
---

# business-model

## Identity

### 1. Purpose

Can the project make money?

### 2. When it applies

Always.

- First pass: light (wave 3).
- Second pass: full (wave 3).

Re-run proposed after field work.

### 3. Upstream modules

- First pass: `framing`, `competitors`.
- Second pass, in addition: `market`, `offer`, full `risks`, `channels`, `operations` if it applies.

## Work

### 4. Inputs

- `brief.md` (budget, declared fixed costs, target).
- Prices and models of competitors.
- In the second pass: upstream registers and field work results.

### 5. Mandatory sections

First pass, light:

- Revenue model (sale, subscription, commission, advertising…) compared with those of competitors.
- Planned price, as a range taken from competitors.
- Margin per sale (price minus estimated variable costs).
- **Maximum acquisition cost**: what we can pay to win a customer, based on their value (margin × number of purchases or subscription length). Benchmark "customer value ≥ 3 × acquisition cost", marked "rule of thumb".
- **Break-even point**: sales per month to cover the declared fixed costs.
- Verdict: viable, fragile or not viable, with these hypotheses.

Second pass, in addition:

- revenue in 3 scenarios (taken from `market`);
- full unit economics;
- reference retention;
- cash until break-even, with a pointer to funding bodies, without recommendation;
- taxes and fees (VAT, store and payment commissions);
- distribution (web or in-app payment, resellers), distinct from promotion;
- critical suppliers (for example an AI API: cost per user, dependence);
- acceptable price (field work);
- reference conversion rates, sourced.

Customer value is always marked *hypothesis* as long as field work has given nothing.

### 6. Conditional sections

- Subscription: reference lifetime and churn.
- Marketplace: commission and economics of both sides.
- Physical product: manufacturing cost, stock, returns (taken from `operations`).
- Generative AI: variable cost per use.
- Several countries: one calculation per country (VAT, local price).
- B2B: long sales cycle in the cash flow.

### 7. Sources and read-only limits

- Primary: competitors' pricing pages, official commission grids (stores, payment providers), tax texts of the target country.
- Secondary: public reference reports on retention and conversion, dated, with method.
- Weak: blog averages, for leads only.

Limits, said simply:

- without field work, acceptable price and customer value stay hypotheses;
- reference rates are averages, not the project;
- no financial or tax advice.

### 8. Know-how

- `knowledge/judging-a-source.md`.
- `knowledge/unit-economics.md` (new: margin, customer value, maximum acquisition cost, break-even point, 3× rule of thumb).

### 9. Effort and split

- First pass: low.
- Second pass: medium.

A researcher finds the figures; a script does the calculation from the YAML, as for `market` (changing a hypothesis re-runs no research). No split, except for several countries (by country, 3 researchers at most).

## Outputs

### 10. Register

`registers/business-model/v<n>.md`:

- revenue model;
- price;
- margin;
- maximum acquisition cost;
- break-even point;
- verdict;
- in the second pass, all the blocks of rubric 5.

The second pass creates a new version, which takes over and completes the previous one. 11 common sections.

### 11. YAML data and visuals

- YAML of each value (source or "hypothesis", date, reliability level), read by the script.
- Break-even chart (sales per month and costs).
- In the second pass: cash curve over 12 to 24 months, in 3 scenarios.
- Maximum acquisition cost and break-even point in the KPI banner.

### 12. User tasks

- Give their real fixed costs.
- Price questions during interviews (field work).
- Have the tax figures reviewed by an accountant.

## Control

### 13. Checks

- `verifier`:
  - every value has a source or "hypothesis";
  - figures in the register = output of the script;
  - currency of the target country;
  - verdict present;
  - "not financial advice" statement.
- Challenger:
  - customer value too optimistic;
  - commissions and taxes forgotten;
  - reference rates from another sector or country;
  - break-even point inconsistent with `market`.

### 14. Ageing

Re-run proposed after 6 months, and as soon as a competitor's price or a commission changes.

### 15. Handoff to reddit-helper

Nothing.
