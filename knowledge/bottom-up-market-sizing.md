# Bottom-up market sizing

Purpose: estimate how many customers can be reached in 12 months, and the possible revenue, step by step from countable facts.

Used by: market.

## 1. The chain (one per priority persona)

1. **Population**: number of people or companies in the country (or catchment area) that match the persona. Source: statistics institute, company register, with reference year.
2. **Share with the problem**: proportion of that population that has the problem. Source: survey, official statistic, or a named hypothesis.
3. **Share reachable in 12 months with the declared budget**: proposed by you from public rates (awareness, conversion), marked *estimate*. The user can change it.
4. **× Price**: price from `competitors` or the planned price range, in the currency of the target country. For a subscription, revenue over 12 months, not the monthly price.

Result: customers reachable in 12 months, and revenue.

Each step has a value, a source or "hypothesis", a date, and a reliability level. You find the figures; the script calculates from the YAML. Do not compute the final figures by hand in the register.

## 2. Finding the reachable share

- Start from the budget: how many people can the budget reach, then how many convert.
- Look for public conversion or awareness rates in serious sources (dated, with method, same sector and country if possible). Record link and quote.
- If no serious source exists, write the rate as *hypothesis* and say what would replace it (field test, Keyword Planner volumes, a small ad test by the user).
- Do not give a rate from memory as sourced (rule R13).

## 3. Three scenarios

- Low, central, high. Never a single figure.
- Change only the uncertain steps between scenarios, and say which ones.
- Check low ≤ central ≤ high.

## 4. Top-down check (check only)

- Find a total market size: studies, public revenue of competitors, trade federations.
- Divide your central revenue by that total: this is the market share you assume.
- If the share is implausible for a new entrant with this budget, say so and revisit the reachable share.
- The top-down figure never replaces the bottom-up figure. Headline figures from paid studies are weak: leads only.

## 5. TAM, SAM, SOM in simple words

Use these terms only if they help, and explain them in one line:

- **TAM** (total market): everyone who could ever buy this kind of solution.
- **SAM** (served market): the part you can serve with your offer, country and channels.
- **SOM** (obtainable market): the part you can really win in the near term with your means.

Your bottom-up figure is close to the SOM. TAM and SAM are a check of scale, not a goal.

## 6. Compare with the target

- Compare the central figure with the target from `framing`: reachable, tight, or out of reach. Say it plainly.

## 7. Special cases

- Several countries: one chain per country.
- Marketplace: count both sides; the smaller side limits the total.
- B2B: number of companies from the official register; yearly basket per customer.
- Local service: population of the catchment area only.
- App: competitors' download tiers as a check.
- Non-priority segments: order of magnitude only.

## 8. Checks

- Every step has a source or "hypothesis", and the year of each statistic.
- Amounts in the currency of the target country; every conversion written (rule R14).
- No double counting between personas (one person in two segments).
- Statistics from the right country.
- Reachable share realistic for the budget.

## 9. Common mistakes

- Starting from "1% of a huge market".
- Using a worldwide figure for one country.
- Forgetting that a monthly price is not a yearly revenue.
- Presenting an *estimate* as a fact on a chart.
