# Unit economics

Purpose: check whether one customer earns more than they cost, and how many sales cover the fixed costs.

Used by: business-model.

## 1. The building blocks

Find each value with its source, or mark it *hypothesis*. All amounts in the currency of the target country, with tax status (with or without VAT) stated.

- **Price**: as a range taken from competitors' pricing pages (primary), with date and observed location.
- **Variable costs per sale**: costs that grow with each sale: payment fees, store commission, delivery, materials, AI API cost per use, support time.
- **Fixed costs per month**: costs that do not depend on sales. Declared by the user (`brief.md`).

## 2. Margin per sale

- Margin per sale = price − variable costs per sale.
- Take commissions and fees from official grids (store, payment provider), not from blogs.
- Show the calculation, not only the result.

## 3. Customer value

- Customer value = margin per sale × number of purchases over the customer's life.
- For a subscription: monthly margin × average number of months a customer stays.
- Average lifetime or churn (share of customers who leave each month) comes from dated public reports with method, same sector if possible. Otherwise *hypothesis*.
- Customer value stays *hypothesis* as long as field work has given nothing.

## 4. Maximum acquisition cost

- The acquisition cost is what you spend (ads, time, discounts) to win one customer.
- Rule of thumb, marked "rule of thumb": customer value ≥ 3 × acquisition cost. So maximum acquisition cost ≈ customer value ÷ 3.
- It is a guide, not a law. Say that it is a rule of thumb, not a sourced benchmark.
- `channels` compares real channel costs with this maximum.

## 5. Break-even point

- Break-even point = fixed costs per month ÷ margin per sale.
- Result: number of sales per month needed to cover fixed costs.
- Compare it with `market` (second pass): if the break-even point needs more customers than the reachable share, say so.

## 6. Verdict

- **Viable**: margin positive, break-even point reachable, acquisition cost plausible under the maximum.
- **Fragile**: works only if several hypotheses go well.
- **Not viable**: negative margin, or break-even far above what is reachable.
- List the hypotheses the verdict depends on. Always include "do not launch / pivot" as a possible outcome.
- Add the statement "not financial advice".

## 7. Second pass, in addition

- Revenue in 3 scenarios from `market`.
- Cash until break-even over 12 to 24 months.
- Taxes and fees: VAT, store and payment commissions, from official texts of the target country. The user has tax figures reviewed by an accountant.
- Critical suppliers: cost per user, dependence.
- Reference retention and conversion rates, sourced and dated.

## 8. How to find reference rates

- Search for public reports with a stated method and sample, by sector and country.
- Record link, quote, date, sample, country. Note if it is another sector or country.
- Blog averages are weak: leads only.
- Never give a rate from memory as sourced (rule R13).

## 9. Common mistakes

- Forgetting store commission, payment fees or VAT.
- Using revenue instead of margin to compute customer value.
- An optimistic lifetime with no source.
- Reference rates from another sector or country used as if they fit.
- Doing the arithmetic by hand: the script calculates from the YAML.
