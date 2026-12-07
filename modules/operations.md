---
module: operations
sheet: draft
effort: medium
upstream:
  pass2: [framing, offer, market]
---

# operations

## Identity

### 1. Purpose

How to produce and deliver, at what cost and with what lead times?

### 2. When it applies

- Only for a physical product or a local service (from `framing`). Otherwise `skipped`, with the reason.
- Second pass (wave 1).

### 3. Upstream modules

`framing`, `offer`, `market`.

## Work

### 4. Inputs

- Offer.
- Volumes of the central scenario of `market`.
- Budget.

### 5. Mandatory sections

- Physical product:
  - possible suppliers (country, minimum order quantities, prices, lead times);
  - logistics;
  - stock;
  - returns;
  - standards (taken from `risks`);
  - resellers' margin.
- Local service:
  - area served;
  - location;
  - opening hours;
  - staff;
  - equipment.
- For each item: cost and lead time, with a source or "estimate".

### 6. Conditional sections

- Several countries: customs and delivery per country.
- Online sales: carriers and shipping prices.

### 7. Sources and read-only limits

- Primary: public pages of suppliers and carriers, official price lists.
- Secondary: professional federations.
- Limits: a real quote needs a contact, made by the user.

### 8. Know-how

`knowledge/judging-a-source.md`.

### 9. Effort and split

- Effort: medium.
- One `researcher`.

## Outputs

### 10. Register

`registers/operations/v<n>.md`: the blocks of rubric 5. Plus the 11 common sections.

Its costs feed the full `business-model`.

### 11. YAML data and visuals

Table of items (cost, lead time, reliability).

### 12. User tasks

- Ask for quotes.
- Visit a location.

## Control

### 13. Checks

- `verifier`:
  - each item has a cost, a lead time and a reliability level;
  - minimum order quantities compared with the volumes of `market`.
- Challenger:
  - supplier from another country without customs;
  - minimum order quantity incompatible with the budget.

### 14. Ageing

Re-run proposed after 6 months.

### 15. Handoff to reddit-helper

Nothing.
