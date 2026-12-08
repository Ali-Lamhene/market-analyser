---
module: offer
sheet: draft
effort: low if the product does not exist yet; medium if the product exists
upstream:
  pass1: [framing, competitors, personas, hypotheses]
---

# offer

## Identity

### 1. Purpose

Does the offer match the problem and the personas?

### 2. When it applies

- Always, in the first pass (wave 5, after `hypotheses`).
- Uses the stage from `framing`, with no extra question.
- Can be re-run after every change of the product.

### 3. Upstream modules

`competitors`, `personas`, `hypotheses` (minimum offer).

## Work

### 4. Inputs

- Stage and description of the product (`brief.md`).
- Validated problem.
- Priority personas, and the "starting assumption against real expectations" table of `personas`.
- Competitor sheets.
- Public pages, store listing, or screenshots and description in `inputs/`.

### 5. Mandatory sections

- Product does not exist yet: recommended minimum offer (taken from `hypotheses`), what it must prove, what is cut.
- Product exists: against the problem, the priority personas and the competitors, a "keep", "remove", "add" list, each point linked to a piece of evidence.
- In both cases:
  - displayed price and format compared with the competitors;
  - gap between what the personas ask for and what the offer gives;
  - how the offer and its message answer the real expectations found by `personas`, not only the starting assumption of the brief.

### 6. Conditional sections

- App or website: features, user journey, displayed prices.
- Physical product: prototype, packaging, price, manufacturing.
- Local service: range, prices, opening hours, location, tests with a stall, pop-up shop, pre-orders.
- Marketplace: an offer for each side.

### 7. Sources and read-only limits

- Sources: public pages of the product and store listing (read-only); everything else through `inputs/`; upstream registers.
- Limits: the agent creates no account to test the product. What it cannot see is marked "not seen".

### 8. Know-how

- `knowledge/judging-a-source.md`.
- `knowledge/offer-analysis.md` (new: keep / remove / add grid, by product type).

### 9. Effort and split

- Low for a product that does not exist yet (main agent).
- Medium for an existing product (one `researcher`).

## Outputs

### 10. Register

`registers/offer/v<n>.md`:

- minimum offer, or keep / remove / add grid;
- price and format comparison;
- gaps.

Plus the 11 common sections.

### 11. YAML data and visuals

- Keep / remove / add table.
- Table of the offer against the competitors (reuses the comparison from `competitors`).

### 12. User tasks

- Drop screenshots, a video or a description of the product.
- Test a user journey while signed in and note what they see.

## Control

### 13. Checks

- `verifier`:
  - each point linked to a piece of evidence;
  - prices with currency;
  - stage from `framing` respected.
- Challenger:
  - a feature kept without evidence of use;
  - an addition that contradicts the minimum offer;
  - comparison with competitors from another country.

### 14. Ageing

No delay. Re-run at every change of the product or of a competitor's price.

### 15. Handoff to reddit-helper

What the offer does and does not do (so as not to over-promise).
