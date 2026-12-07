---
module: competitors
sheet: validated
effort: high
upstream:
  pass1: [framing]
---

# competitors

## Identity

### 1. Purpose

What does the customer use today instead of the product?

### 2. When it applies

Always, in the first pass only. In the second pass, `positioning` relies on this register (re-run if it is too old).

### 3. Upstream modules

`framing` (and extracts from `intake`, if any).

## Work

### 4. Inputs

- `brief.md` (known competitors, countries, languages).
- Extracts from `intake`.

### 5. Mandatory sections

- 3 circles:
  - direct;
  - indirect;
  - alternatives without a product: spreadsheet, hiring someone, doing nothing.
- A sheet per main competitor: offer, price in the currency of the target country, platforms, audience, launch date, signs of activity (last update, ads running, sourced strengths and weaknesses).
- Sweep log: every place searched and its result, even empty.
- Graveyard: competitors that disappeared, and why if known.
- Barriers to entry and platform power (store commissions, dependence on Google or Meta).
- Customer reviews collected, 1 to 3 stars included (analysed by `personas`).

### 6. Conditional sections

- Marketplace: competitors on both sides.
- Local service: competitors in the area (Google Maps).
- Several countries: one sweep per country.
- App: store listings of the country.

### 7. Sources and read-only limits

Mandatory sweep. Every place is logged, even when empty:

- the search engine of the target country, in each language of the market (search like the target market);
- queries by problem and by need, not only by known names;
- the app stores of the country, if it is an app;
- ad libraries (Meta Ad Library, Google Ads Transparency Center);
- Reddit and forums (reddit-reader);
- directories and comparison sites (Product Hunt; G2 or Capterra in B2B): weak sources, for leads only;
- snowball: "alternatives to X" for each competitor found.

**Stop rule**: stop when all mandatory places have been searched and 2 snowball rounds in a row bring no new relevant competitor. If the effort cap is reached before that, say so in "Method" and "Limits".

### 8. Know-how

- `knowledge/judging-a-source.md`.
- `knowledge/competitor-sweep-method.md`.

### 9. Effort and split

High. Can be split by country, or web / stores (3 researchers at most).

## Outputs

### 10. Register

`registers/competitors/v<n>.md`:

- 3 circles;
- sheets;
- sweep log;
- graveyard;
- barriers;
- raw reviews (link, rating, date, language).

11 common sections.

### 11. YAML data and visuals

- Comparison table: price, platforms, free trial, coverage, what only the project does.
- Diagram of the 3 circles.

The positioning map is in `positioning`.

### 12. User tasks

- VPN if prices or catalogue are from the wrong country (search like the target market).
- Test a competitor's free trial (account creation: the user only).
- Read a closed group.

## Control

### 13. Checks

- `verifier`:
  - every mandatory place is in the log;
  - every main competitor has a price with currency and date;
  - every review has a link and a date;
  - every competitor cited in `brief.md` is present, or its absence is explained.
- Challenger:
  - languages and countries;
  - snowball done;
  - no competitor backed only by a weak source.

### 14. Ageing

Re-run proposed after 6 months; 3 months for an app.

### 15. Handoff to reddit-helper

- Direct competitors.
- Comparison table.
- What only the project does.
