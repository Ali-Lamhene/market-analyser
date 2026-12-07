---
module: visibility
sheet: draft
effort: low to medium
upstream:
  pass2: [framing, demand, positioning, naming]
---

# visibility

## Identity

### 1. Purpose

Can the website and the app listing be found with the customers' words?

### 2. When it applies

- Second pass (wave 5, after `plan`).
- ASO (app store optimisation) with no condition, if an app exists or is planned.
- SEO audit only if the website is online.
- Otherwise `skipped`, with the reason.

### 3. Upstream modules

`demand`, `positioning`, `naming`.

## Work

### 4. Inputs

- Keywords from `demand`.
- Promise.
- Name.
- Website URL, store listing.

### 5. Mandatory sections

- Gap between the words of the website or listing and the keywords from `demand`.
- ASO: title, subtitle, description, screenshots, compared with the competitors in the store of the country.
- SEO (if online): speed (PageSpeed Insights), tags, `robots.txt`, `sitemap`, missing pages for the questions people ask.
- Actions ranked by effect and effort.

### 6. Conditional sections

- Several countries: one analysis per country and language.
- Local service: Google Business profile.

### 7. Sources and read-only limits

- Sources: website and store listing, read-only; PageSpeed Insights; Search Console through the user (see `knowledge/tools/search-console.md`).
- Limits: competitors' inbound links need paid tools; this is explained.

### 8. Know-how

`knowledge/basic-aso-seo-audit.md` (new).

### 9. Effort and split

- Effort: low to medium.
- One `researcher`. Possible split: ASO / SEO.

## Outputs

### 10. Register

`registers/visibility/v<n>.md`:

- gaps;
- audit;
- actions.

Plus the 11 common sections.

### 11. YAML data and visuals

- Table of gaps between keywords and pages.
- PageSpeed scores.

### 12. User tasks

- Search Console export.
- Apply the changes.

## Control

### 13. Checks

- `verifier`:
  - each priority keyword from `demand` has a page, or a noted gap;
  - scores dated.
- Challenger:
  - keywords from another country;
  - action with no expected effect.

### 14. Ageing

Re-run proposed after 6 months, or after a website redesign.

### 15. Handoff to reddit-helper

Nothing.
