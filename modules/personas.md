---
module: personas
sheet: validated
effort: medium (high for a marketplace or several countries)
upstream:
  pass1: [framing, competitors, demand]
---

# personas

## Identity

### 1. Purpose

Who has the problem, and does the problem really exist?

### 2. When it applies

Always, in the first pass (wave 3). Re-run proposed after field work.

### 3. Upstream modules

- `framing`.
- `competitors` (customer reviews collected, 1 to 3 stars included).
- `demand` (questions asked, customers' words).

## Work

### 4. Inputs

- `brief.md` (problem, countries, special cases).
- Raw reviews from `competitors`.
- Register of `demand`.
- Extracts from `intake`.

### 5. Mandatory sections

- **Problem validation**: evidence that the problem exists (reviews, forums, Reddit); frequency, intensity, what people already do or pay to solve it; verdict: proven, likely or not proven.
- **Starting assumption against real expectations**: a table with, for each claim of `brief.md` about the problem, the customer and why they would buy (word for word from the brief): what customers actually say or do (sourced quotes, with how many texts were read), the gap (confirmed, different, contradicted, not found in N texts), and the consequence for the offer and the message. "Not found" is never "disproved" (R3): say how many texts were read. Expectations found that the brief did not foresee are listed too (for example speed rather than lack of time).
- **Segment checklist** (against forgotten personas): all possible segments, each kept or set aside with the reason.
- **Personas found**: we find more and present them all. Up to 5, as a short sheet (situation, trigger, evidence of the problem, why priority or not).
- **Priority personas**: 2 (2 per side for a marketplace), as a full sheet (situation, trigger, current solution, frustrations in sourced quotes, choice criteria, acceptable price if found, where they get information, influencers).
- **Priority criteria**, scored and sourced:
  - strength of demand (evidence, intensity, money already spent);
  - accessibility (places where we find and reach them at low cost; *estimate* in the first pass, checked by `channels` in the second);
  - ability to pay.
- Buying behaviour: who decides, who pays, who uses.
- Segmentation: definition of each segment, quantified by `market`.

Each trait: *sourced* (quote, link, date) or *hypothesis*. No detail invented to look lively (first name, exact age, photo).

The user can change the priority personas; `plan` starts from their choice.

Cap of 5: it keeps the researcher from multiplying segments and the cost from rising.

### 6. Conditional sections

- B2B: separate roles (decision-maker, buyer, user), company size, length of the buying decision.
- Marketplace: personas and priority personas per side.
- Several countries: differences between countries noted, or "no difference found".
- Minors: parents as payers and influencers.
- Local service: area where the persona lives.
- Physical product: place of purchase (shop or online).

### 7. Sources and read-only limits

Sources:

- raw reviews from `competitors` (primary);
- Reddit (reddit-reader) and forums of the country, in the languages of the market;
- official statistics for quantified traits;
- closed groups and LinkedIn only through the user.

Limits, said simply:

- reviews come mostly from very happy or very unhappy people;
- Reddit does not represent the whole population;
- without interviews, everything stays "not tested";
- the acceptable price is rarely found online; field work gives it.

### 8. Know-how

- `knowledge/judging-a-source.md`.
- `knowledge/building-a-sourced-persona.md` (new: short and full sheets, priority criteria, no invented detail).
- `knowledge/running-a-customer-interview.md` (to prepare field work).

### 9. Effort and split

Medium; high for a marketplace or several countries. Can be split by side or by country (3 researchers at most).

## Outputs

### 10. Register

`registers/personas/v<n>.md`:

- problem validation;
- starting assumption against real expectations;
- segment checklist;
- short sheets (5 at most);
- full sheets of the priority personas;
- table of priority criteria;
- buying behaviour;
- raw quotes (link, date, language).

11 common sections.

### 11. YAML data and visuals

- Table of the personas found, with the priority scores.
- Map strength of demand × accessibility; dot size = ability to pay.
- Sheet of the priority personas in the report, with no photo and no invented first name.
- Problem validation verdict in the KPI banner.

### 12. User tasks

- Interviews with people of a priority persona (about 5 suggested, optional), with the guide provided (field work).
- Read a closed group.
- B2B: borrowed session on LinkedIn (see `knowledge/tools/linkedin.md`).

## Control

### 13. Checks

- `verifier`:
  - problem validation verdict present, with evidence;
  - starting assumption table present, each brief claim with a gap status and the number of texts read;
  - every segment of the checklist has a status and a reason;
  - 5 sheets at most;
  - 2 priority personas at most (2 per side for a marketplace);
  - every trait *sourced* or *hypothesis*;
  - every quote has a link and a date;
  - every priority score has its source.
- Challenger:
  - forgotten segment (for example: buyer different from the user);
  - problem proven only by a weak source;
  - quotes from the wrong country or the wrong language;
  - accessibility overestimated;
  - invented detail.

### 14. Ageing

Re-run proposed after 12 months, and always after field work.

### 15. Handoff to reddit-helper

- Priority personas.
- Their words and frustrations.
- Places where they are (subreddits, forums).
