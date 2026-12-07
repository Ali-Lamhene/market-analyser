---
module: risks
sheet: validated
effort: pass 1 low to medium; pass 2 medium (high if regulated sector or several countries)
upstream:
  pass1: [framing]
  pass2: [framing, business-model (light), offer]   # plus the other first-pass registers, see rubric 3
---

# risks

## Identity

### 1. Purpose

What can stop the project, or make it illegal or too costly?

### 2. When it applies

Always. It is the only first-pass module that comes back in full in the second pass.

- First pass: blocking risks only.
- Second pass: full.

### 3. Upstream modules

`framing` (and extracts from `intake`). In the second pass, in addition: the first-pass registers, including light `business-model` and `offer`.

## Work

### 4. Inputs

- Claims in `brief.md` marked "to be checked by `risks`".
- Answers to the 9 special cases.
- Dated reference of advertising rules (`knowledge/advertising-rules.md`).

### 5. Mandatory sections

First pass:

- Check of each claim from `framing`: confirmed, contradicted or not checkable.
- Blocking risks, defined as:
  - activity forbidden or subject to a licence;
  - category refused by a planned platform (stores, Meta or Google ads, online payment);
  - target impossible with the declared budget and time.

Second pass, in addition:

- regulation (personal data, consumer law, sector rules);
- platform rules and commissions;
- payment;
- one block per special case ticked;
- dependence on a supplier or an API.

Each risk: severity, probability, source, and what would lift or reduce it.

Fixed statement: "this is not legal advice", with the type of professional to consult.

### 6. Conditional sections

One block per special case ticked. In the first pass, only what would be blocking.

- Physical product: product standards and safety, liability.
- Local service: local permits, insurance.
- B2B: personal data processed for the customer, security requirements.
- Marketplace: liability of the intermediary, seller reporting (DAC7).
- Regulated sector: approvals, time to obtain them.
- Generative AI: AI Act, variable cost per use.
- Minors: consent, forbidden ad targeting.
- User content: moderation obligations (DSA).
- Several countries: VAT, mandatory language, rules specific to each country.

### 7. Sources and read-only limits

- Primary: official texts and authority websites **of the target country** (not France by default); official platform rules (stores, Meta, Google Ads, payment providers), with reading date.
- Secondary: dated articles from law firms, professional federations.
- Weak: blogs, for leads only.

Limits, said simply:

- the agent reads the texts but does not interpret them like a lawyer;
- a text being adopted is flagged;
- platform rules can change without notice.

### 8. Know-how

- `knowledge/judging-a-source.md`.
- `knowledge/advertising-rules.md` (reference of advertising rules).
- `knowledge/risks-by-special-case.md` (new: the list in rubric 6, to be enriched).

### 9. Effort and split

- First pass: low to medium.
- Second pass: medium; high if regulated sector or several countries.

Split possible in the second pass: regulation / platforms and payment / special cases, or by country (3 researchers at most).

## Outputs

### 10. Register

`registers/risks/v<n>.md`:

- claims checked;
- risk table (severity, probability, source, reading date, lever);
- blocks per special case;
- "not legal advice" statement.

11 common sections. The second pass creates a new version, which takes over and completes the previous one.

### 11. YAML data and visuals

- Severity × probability matrix.
- Blocking risks as an alert at the top of the report.
- Number of blocking risks in the KPI banner.

### 12. User tasks

The main agent prepares the precise questions to ask.

- Consult a professional (lawyer, accountant) on a given risk.
- Ask a platform's support whether the category is accepted.
- Check an insurance or a local permit.

## Control

### 13. Checks

- `verifier`:
  - every claim from `framing` has a status;
  - every special case ticked has a block, or "nothing blocking" in the first pass;
  - every risk has a source and a reading date;
  - the "not legal advice" statement is present.
- Challenger:
  - sources from the target country;
  - no blocking risk backed only by a weak source;
  - risk minimised or exaggerated;
  - every platform planned in `brief.md` checked.

### 14. Ageing

Re-run proposed after 6 months; 3 months if a text being adopted is cited; also as soon as the reference of advertising rules changes.

### 15. Handoff to reddit-helper

- Forbidden claims.
- Audiences not to target.
