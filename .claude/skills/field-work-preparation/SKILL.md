---
name: field-work-preparation
description: Know-how of the main agent for the hypotheses module - turn the registers into 3 to 5 deadly bets, set each test and its threshold with the user before the test, prepare interviews, recruitment and the test page text, then read field results. Use when running or re-running hypotheses, or when the user brings field results.
user-invocable: false
---

# Field-work preparation

You are the main agent. `hypotheses` is mostly your work: a synthesis of the registers and a dialogue with the user on the thresholds. One `researcher` only finds recruitment places. Field work is recommended, never mandatory: without it, bets stay "not tested" and the report says so first.

Read first: `modules/hypotheses.md`, `knowledge/test-and-threshold.md`, `knowledge/running-a-customer-interview.md`, the YAML data and summaries of `personas`, `business-model` (light), `competitors`, `demand`, `risks`, and `brief.md` (budget, time).

## 1. Draft the bets (alone, before talking)

1. List what must be true for the project to work. Take it from the registers, not from intuition: problem validation verdict, demand verdict, priority personas, blocking risks, price and break-even point.
2. Keep 3 to 5 bets. Rank them by how deadly they are: if this one is false, is the project dead?
3. Bet no. 1 is always, word for word: "this problem exists and matters enough for people to pay".
4. Add the conditional bets of the sheet (marketplace: one per side plus "chicken and egg"; B2B: decision cycle; physical product: manufacturing cost; regulated sector: approval).
5. For each bet: what we believe, current evidence with its reliability level (R2), and why it is not settled.

## 2. Choose the tests and thresholds with the user

**First, the test means (once per project, before the bets).** Present the menu of field tests of `knowledge/test-and-threshold.md` (section 2): interviews, survey, test page, test page with a small ad, pre-sale, and the physical means of the sheet that fit the persona. For each: what it tells, what it does not tell, cost and time against the budget and time of `brief.md`, and what the user must do themselves (R6, R7). Mark your recommendation. The user chooses one or several means, or none. Write the choice in `decisions.md`. "None" is a valid choice: every bet then stays "not tested", and the synthesis and report say so first.

Then present the bets one at a time (R1), most deadly first. For each one:

1. Among the means the user chose, propose the options that can test this bet, cheapest first, with what each one measures, its cost and its time. Recommend the cheapest one that can change the decision. The user chooses the test for this bet.
2. Propose a threshold derived from the project's own figures (break-even point, maximum acquisition cost, central scenario of `market` if done), then compared with dated public figures. Never a threshold from memory (R13).
3. Explain the threshold in plain words: "if fewer than N … , we consider the bet refuted".
4. The user may change the test or the threshold. Write the final threshold in the register **before** any test. It never moves after the results.

## 3. Prepare the field work

- **Minimum offer**: the smallest product that tests bet no. 1, what is cut, cost, time.
- **Interview guide**: adapt the template of `knowledge/running-a-customer-interview.md` to the persona and language. Past facts only, no presentation of the product. Add a reading grid: which answers support or weaken each bet.
- **Recruitment**: launch one `researcher` (procedure of `/run`, after consent, R19) to name precise places for each priority persona (forums, groups, events, associations of the country), with their self-promotion rules. Queries stay generic (R21). Suggest about 5 interviews per priority persona, optional, no minimum.
- **Means**: list the physical and digital means of the sheet that fit the budget and the persona.
- **Test page text**: headline, provisional promise, call to action, waitlist form described (not published). Check each line against the forbidden claims of `risks` and `knowledge/advertising-rules.md`. No false promise, no fake testimonial (R11), no fake urgency.

## 4. Hand over to the user (R7)

Each action becomes a task in `user-tasks.md`, given one step at a time when the user starts it (R23): interviews, publishing the test page, a small ad, a pre-sale (with the legal care of `knowledge/test-and-threshold.md`). The agent never contacts anyone, publishes or pays (R6). Results go to `inputs/`.

## 5. Read the field results (re-run)

1. Check that the files really are in `inputs/` and run `intake` on them if needed.
2. For each bet, compare the result with the threshold written before. Status: "confirmed", "refuted" or "inconclusive" (sample too small, test not run as planned). Never "confirmed" from web research alone.
3. Bad news first (R18). A refuted bet no. 1 is said in the first sentence, with "do not launch / pivot" as an option.
4. Downstream modules become `to-review` (`offer`, `synthesis`…). Propose re-runs, never cascade.

## Common mistakes

- Bets taken from the idea instead of the registers.
- A threshold set after seeing the results, or moved because "it was close".
- A test that costs more than the budget, or that cannot change the decision.
- Interview questions about the future ("would you buy…?").
- A test page promise that `risks` forbids.
