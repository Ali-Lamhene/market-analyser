# Test and threshold

Purpose: choose the cheapest test that is enough to decide a bet, and set its success threshold before the test.

Used by: hypotheses.

## 1. Principles

- One test per bet. Start with bet no. 1: "this problem exists and matters enough for people to pay".
- The user chooses the test means (once per project) and the test of each bet. You propose the options, cheapest first, and recommend the cheapest one that can change the decision. A test that cannot change the decision is a waste.
- **Set the threshold before the test**, as a number, and write it in the register. Never move it after seeing the results.
- Each test has: what it measures, the threshold, the minimum sample, the cost, the time.
- The agent never publishes, pays or contacts people (rule R6). The user runs every test; the agent prepares it and reads the results dropped in `inputs/`.

## 2. The tests, from cheapest to most committing

- **Interviews** (see `knowledge/running-a-customer-interview.md`): tests whether the problem is real and how it is solved today. Signal: past facts, money already spent.
- **Survey**: tests how widespread a known problem is. Weak on intent: what people say is not what they do. Use after interviews, not instead.
- **Test page** (landing page with a waitlist form): tests interest in a promise. Signal: visitors who leave their contact. Text written in `hypotheses`, checked against forbidden claims.
- **Small ad**: brings traffic to the test page, and tests a message or a channel. Signal: click rate, sign-up rate, cost per sign-up.
- **Pre-sale**: tests willingness to pay. Strongest signal: money or a firm commitment. Needs legal care (refunds, delivery promise); flag it as a user task with the reason.

## 3. Setting a threshold

Derive the threshold from the project's own numbers first:

- From the break-even point and the maximum acquisition cost of `business-model`: what sign-up rate or cost per sign-up keeps acquisition under the maximum?
- From `market`: what conversion is assumed in the central scenario? The test must at least reach it.
- From interviews: e.g. "at least N of the interviewed people already pay for a workaround".

Then compare with public reference rates:

- Search for dated public figures with a method, for the same type of test, sector and country.
- Record link, quote, date, sample. A reference from another sector or country is noted as such.
- If none is found, write "no reference found" and keep the threshold from the project's numbers.
- Never give a reference rate from memory as sourced (rule R13).

## 4. Sample size

- A threshold on a tiny sample means little. For a page test, a pre-sale or an ad, set a minimum sample (visitors, clicks) before calling the result. Interviews have no minimum: report how many were done.
- Below the minimum, the result is "inconclusive", not "confirmed".

## 5. Reading the result

- Above threshold: "confirmed" for this test, at this sample.
- Below threshold: "refuted". Say so first; do not explain it away.
- Ambiguous or too small: "inconclusive", with what would settle it.
- A bet becomes "confirmed" only with field work, never with web research alone.

## 6. Checks

- Every bet has a test, a numeric threshold, a cost and a time.
- The threshold is high enough to decide (the challenger checks this).
- The test fits the budget in `brief.md`.
- The test page and ad text make no false promise and respect the ad rules.

## 7. Common mistakes

- Choosing the test you like, not the cheapest one that decides.
- A threshold so low any result passes.
- Setting or changing the threshold after the results.
- Counting page visits or likes as demand.
- Using a survey to measure willingness to pay.
