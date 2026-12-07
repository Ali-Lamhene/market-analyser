---
module: creatives
sheet: draft
effort: medium
upstream:
  pass2: [framing, personas, risks, hypotheses, offer, positioning, naming, channels]
---

# creatives

## Identity

### 1. Purpose

Which texts and visuals to show, without any false promise?

### 2. When it applies

- Only in the second pass (wave 5), when all the information is gathered: ad messages and visual prompts.
- The test page text of the first pass is written by `hypotheses`.

### 3. Upstream modules

`personas`, `risks`, `hypotheses`, `offer`, `positioning`, `naming`, `channels` (formats per network).

## Work

### 4. Inputs

- Customers' words (`personas`, `demand`).
- Offer.
- Bet no. 1 and its threshold.
- Forbidden claims (`risks`).
- Ad rules reference (`knowledge/advertising-rules.md`).
- Chosen promise, name and channels.
- Results of the first-pass test page.

### 5. Mandatory sections

- For each priority persona and each chosen channel: several message variants.
- Visual prompts (format and duration per network).
- For each message: check against the dated official rule, or "to be checked" (ad rules).
- Always:
  - no false promise and no fake testimonial;
  - no real person, no third-party brand, no "in the style of" a living artist;
  - required "AI-generated content" notices flagged;
  - no competitor text or visual used as a base (copyright).

### 6. Conditional sections

- Regulated sector: mandatory notices.
- Minors: targeting and content rules.
- Several countries: one version per language, written in that language, not translated word for word.
- B2B: messages per role (decision-maker, user).

### 7. Sources and read-only limits

- Upstream registers.
- Ad rules reference (`knowledge/advertising-rules.md`).
- Official pages of the platforms (dated).
- No other web search.

### 8. Know-how

- `knowledge/advertising-rules.md`.
- `knowledge/compliant-ad-writing.md` (new).
- `knowledge/visual-prompt-writing.md` (new: formats per network, what the ad rules forbid: real persons, third-party brands, "in the style of" a living artist).

### 9. Effort and split

- Effort: medium.
- Done by the `creative` subagent.

## Outputs

### 10. Register

`registers/creatives/v<n>.md`:

- texts;
- variants;
- prompts;
- compliance table.

Working copy in `marketing/v<n>/`. Plus the 11 common sections.

### 11. YAML data and visuals

Table of messages (persona, channel, variant, compliance).

### 12. User tasks

- Generate the visuals with the AI tool of their choice.
- Have a message marked "to be checked" checked.

## Control

### 13. Checks

- Rule 11 in full.
- `verifier`:
  - each message has a dated compliance line, or "to be checked";
  - no promise that is not in the offer;
  - no third-party name in the prompts.
- Challenger:
  - unproven promise;
  - claim forbidden by `risks`;
  - words that are not the customers' words.

### 14. Ageing

Re-run as soon as the ad rules reference changes, or after 6 months.

### 15. Handoff to reddit-helper

Validated promise and wording. Never the ad texts themselves (Reddit is not an ad).
