# Offer analysis

Purpose: judge whether the offer matches the problem and the priority personas, with a keep / remove / add grid linked to evidence.

Used by: offer.

## Step 1. Know the stage

- Read the stage in `brief.md`. Do not ask the user again.
- Product does not exist yet: take the minimum offer from `hypotheses`. Say what it must prove and what is cut. No grid on imaginary features.
- Product exists: build the keep / remove / add grid (step 3).

## Step 2. Gather what can be seen

- Public pages of the product, the store listing, displayed prices: read-only.
- Everything else comes from `inputs/` (screenshots, video, description).
- Never create an account to test the product. What you cannot see is marked "not seen", and a user task is proposed (test a journey while signed in, note what they see).
- Upstream: validated problem, priority personas (their words and needs), competitor sheets, minimum offer.

## Step 3. Keep / remove / add grid

One line per element of the offer:

| Element | Decision | Evidence | Reliability level |
|---|---|---|---|

- **Keep**: the element answers a need of a priority persona, with evidence (review, interview, demand data, usage figure).
- **Remove**: the element answers no need found, adds cost or confusion, or contradicts the minimum offer.
- **Add**: a need of a priority persona that the offer does not cover, and that competitors cover or customers ask for.
- No evidence: write *hypothesis*, never "keep" by default. A feature kept without evidence of use is a challenger point.
- Each line links to its evidence (register line or source).

## Step 4. Price and format

- Compare the displayed price and format with competitors **of the same country**.
- Every price: amount, currency, period, tax included or not, date seen, observed location (rule R14). Write every conversion.
- A price seen from another country is *not valid*; propose a user task (VPN).
- Compare like with like: same unit (per month, per item, per session).

## Step 5. Gap with the personas

- List what the priority personas ask for (their words, from `personas` and `demand`).
- Put next to it what the offer gives. Mark: covered, partly covered, not covered.

## What to look at, by product type (conditional sections)

- **App or website**: features, user journey (first screen to first value), displayed prices and plans, free trial or not, what needs an account.
- **Physical product**: prototype status, packaging, price, manufacturing (who, where, unit cost if known).
- **Local business**: range, prices, opening hours, location; light tests: stall, pop-up shop, pre-orders.
- **Marketplace**: one offer per side; what each side gets and pays.

## Checks before handing in

- Each point linked to a piece of evidence.
- Prices with currency.
- Stage from `framing` respected.
- No addition that contradicts the minimum offer.
- Competitors compared are from the target country.

## Common mistakes

- Judging the offer by taste instead of by evidence.
- Adding features because a competitor has them, without a persona need.
- Comparing a monthly price with a yearly one.
- Treating "not seen" as "does not exist" (rule R3).
- Copying a competitor's wording into the offer (copyright: short extracts only).

## Sources

None: this file gives method only. No page was used for a fact.
