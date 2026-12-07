---
module: channels
sheet: draft
effort: medium (high if several countries)
upstream:
  pass2: [framing, competitors, demand, personas, positioning, business-model (light)]
---

# channels

## Identity

### 1. Purpose

Where to find customers, for free and by paying?

### 2. When it applies

Always, in the second pass (wave 2).

### 3. Upstream modules

`competitors`, `demand`, `personas`, `positioning`, `business-model` (light). Two-way link with `business-model`.

## Work

### 4. Inputs

- Places where the priority personas are.
- Keywords from `demand`.
- Competitors' channels (ads, presence).
- Maximum acquisition cost.
- Ad rules reference (`knowledge/advertising-rules.md`).

### 5. Mandatory sections

- List of all channels examined, social networks and outside social networks (PR, influencers, partnerships, communities, marketplaces, search, word of mouth).
- For each channel: free side and paid side, each one sourced, otherwise *unknown* (rule 3).
- Ad rules of the sector and the country.
- Likely acquisition cost compared with the maximum from `business-model`.
- **2 to 3 channels chosen and justified**.
- Cost and duration of a test for each chosen channel, with an indicator and a threshold.
- Prescribers and influencers.
- Accessibility of the personas (estimated by `personas`) checked.

### 6. Conditional sections

- B2B: channels per role and sales cycle.
- Minors: forbidden targeting.
- Local service: local channels (Google Maps, local press).
- Several countries: channels per country.
- App: stores as a channel.

### 7. Sources and read-only limits

- Ad libraries.
- Reddit (reddit-reader).
- Official pages of the platforms.
- Public cost studies (CPC, CPM), dated and as ranges.
- Keyword Planner and Meta audience estimate through the user (see `knowledge/tools/keyword-planner.md` and `knowledge/tools/meta-audience.md`).

### 8. Know-how

- `knowledge/judging-a-source.md`.
- `knowledge/advertising-rules.md`.
- `knowledge/channel-evaluation.md` (new: free and paid sides, cost of a test, thresholds).

### 9. Effort and split

- Effort: medium; high if several countries.
- Possible split: social networks / outside social networks, or by country (3 `researcher` subagents at most).

## Outputs

### 10. Register

`registers/channels/v<n>.md`:

- one line per channel (free side, paid side, rules, cost);
- chosen channels and tests.

Plus the 11 common sections.

### 11. YAML data and visuals

- Table of channels.
- Likely acquisition cost of each channel against the maximum.

### 12. User tasks

- Keyword Planner or Meta audience estimate (borrowed session or export).
- Contact a partner or a prescriber.

## Control

### 13. Checks

- `verifier`:
  - each channel has its 2 sides, or *unknown*;
  - 2 to 3 channels chosen, each justified;
  - each test has a cost, an indicator and a threshold.
- Challenger:
  - channel chosen where no persona is present;
  - acquisition cost above the maximum;
  - ad rule forgotten.

### 14. Ageing

Re-run proposed after 6 months.

### 15. Handoff to reddit-helper

Chosen subreddits and communities, and the rules of each place.
