---
module: naming
sheet: draft
effort: medium
upstream:
  pass2: [framing, competitors, positioning, risks]
---

# naming

## Identity

### 1. Purpose

Which name to choose, or does the existing name cause a problem?

### 2. When it applies

- Second pass (wave 2).
- If a name already exists: conflicts only.

### 3. Upstream modules

`competitors`, `positioning`, `risks`.

## Work

### 4. Inputs

- Positioning and promise.
- Competitors' names.
- Countries and languages.

### 5. Mandatory sections

- Name proposals, with the reason (if there is no name yet).
- For each name kept:
  - **marketing opinion**: meaning in each language of the market, pronunciation, words to avoid, closeness to a competitor;
  - **separate legal opinion**: trademark databases listed in rubric 7, Nice classes; "possible conflicts found" or "no conflict found in these databases, on this date", never "the name is free";
  - domain and social accounts available (checked by reading, without reserving anything).

### 6. Conditional sections

- Several countries: meaning and trademarks in each country.
- App: names in the stores of the country.

### 7. Sources and read-only limits

- Sources:
  - trademark databases (TMview, EUIPO, INPI, WIPO, office of the target country);
  - domain registries (read-only);
  - social networks;
  - stores.
- Limits: this is not legal advice. A name can be taken between the search and the filing.

### 8. Know-how

- Main-agent skill: `naming-advice`.
- `knowledge/brand-name-origins.md` (how big brands found their names: techniques for creative proposals).
- `knowledge/name-checking.md` (new: databases, Nice classes, mandatory wording).

### 9. Effort and split

- Effort: medium.
- Proposals and advice by the main agent, in dialogue with the user.
- Each name checked by `researcher` subagents in parallel, at most 3 names checked per launch.

## Outputs

### 10. Register

`registers/naming/v<n>.md`:

- proposals;
- marketing opinion;
- legal opinion;
- domains and accounts.

Plus the 11 common sections.

### 11. YAML data and visuals

Table of names (marketing opinion, conflicts, domain, accounts).

### 12. User tasks

- Reserve the domain and the accounts themselves.
- Consult an industrial property attorney before filing.

## Control

### 13. Checks

- `verifier`:
  - each name has the two separate opinions;
  - exact legal wording;
  - date of each check.
- Challenger:
  - trademark database of the target country forgotten;
  - awkward meaning in a language of the market.

### 14. Ageing

Legal check redone before any filing, or after 1 month.

### 15. Handoff to reddit-helper

Name kept.
