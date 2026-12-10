# Special cases

Purpose: list the 9 special cases asked in `framing`, the extra questions each "yes" adds, and the modules that add sections because of it.

Used by: framing (questions), and every module whose sheet has a conditional section (rubric 6) for a special case.

## How to use this file

- In `framing`, do not ask the 9 cases one by one. From the earlier answers, guess which cases probably apply, then show the 9 cases as checkboxes (three multiple-choice questions, your guesses named as such) and let the user correct.
- For each "yes", ask the extra questions below, one at a time.
- Record one parameter per case, key `case.<key>` (keys below), author `user`: text "yes: <details>" or "no", level `declared`. A hesitation is level `unknown`, with what would make it known: never "no".
- Every answer is *declared by the user*. Do not search the web in `framing`.
- A claim that touches the law or a platform ("no licence needed", "ads allowed") becomes an item `claim` of `framing`, checked by `risks`.
- The module list below comes from rubric 6 (and rubric 2 for `operations`) of each module sheet. If a sheet changes, the sheet wins; update this file.

Keys: `case.physical_product`, `case.local_service`, `case.b2b`, `case.marketplace`, `case.regulated`, `case.generative_ai`, `case.minors`, `case.user_content`, `case.several_countries`.

## The 9 cases

### 1. Physical product
- Is it made by you, by a supplier, or bought for resale? In which country?
- Does a prototype exist? Is there a known unit cost?
- Where will customers buy it: online, shops, both?
- Will you ship it? To which countries?
- Modules that add sections: `operations` (applies only in this case or a local service), `offer`, `personas`, `hypotheses`, `business-model`, `risks`.

### 2. Local service
- Which town or area? How far will you travel, or how far will customers come?
- Do you have a place (shop, office, stall), or is it at the customer's home?
- Does the activity need a permit or insurance, as far as you know?
- Modules: `operations`, `competitors`, `demand`, `market`, `personas`, `offer`, `channels`, `plan`, `visibility`, `risks`.

### 3. B2B (selling to companies)
- Which kind of company, which size, which sector?
- Who decides, who pays, who uses it? Are they different people?
- Will you handle personal data of the customer's clients or staff?
- How long do you think a buying decision takes?
- Modules: `personas`, `demand`, `market`, `positioning`, `hypotheses`, `business-model`, `channels`, `creatives`, `risks`.

### 4. Marketplace (you connect two groups: sellers and buyers, hosts and guests...)
- What are the two sides? Who pays, and how (commission, subscription, listing fee)?
- Which side do you need first?
- Do you hold the money of the transaction, or does a payment provider?
- Modules: `competitors`, `demand`, `personas`, `market`, `hypotheses`, `offer`, `positioning`, `business-model`, `plan`, `risks`.

### 5. Regulated sector (health, food, finance, insurance, alcohol, betting, legal, energy, transport...)
- Which sector? Do you know of a licence, approval or diploma required?
- Do you already hold it? If not, how long do you think it takes?
- Modules: `hypotheses`, `environment`, `plan`, `creatives`, `risks`.

### 6. Generative AI (the product uses an AI model to produce text, images, sound...)
- Which part of the product uses AI? Your own model or a provider's?
- Do you know the cost per use? Who pays for it if usage grows?
- Is AI output shown to customers as is?
- Modules: `business-model`, `environment`, `risks`.

### 7. Minors (users or targets under the age of majority of the country)
- Which ages? Do minors use it, buy it, or only parents?
- Will you collect any data about minors?
- Modules: `personas`, `channels`, `creatives`, `risks`.

### 8. User-generated content (users post text, photos, reviews, messages)
- What can users post? Is it public or private?
- Who removes illegal or harmful content, and how fast?
- Modules: `risks`.

### 9. Several countries
- Which countries? In what order?
- Which languages in each country?
- Same offer and price everywhere, or adapted?
- Modules: `competitors`, `demand`, `personas`, `market`, `positioning`, `environment`, `operations`, `naming`, `channels`, `business-model`, `visibility`, `creatives`, `risks`.

## Cases that are not special cases

Some sheets also have conditions that are not among the 9: app, website, subscription, online sales. They come from the product type and revenue model of `framing` (`framing.type`, `framing.revenue_model`), not from a yes/no question. Do not add them to the table of special cases.

## Common mistakes

- Asking the 9 cases one by one: guess, then let the user correct the checkboxes.
- Ticking "no" when the user hesitates. Write *unknown* instead.
- Giving a legal answer in `framing` ("you don't need a licence"). Only `risks` checks, with sources.
- Assuming the rules of the user's home country. Rules are always those of the target country.
- Forgetting that a "yes" changes the effort of `risks` (high if regulated sector or several countries).

## Sources

None: this file gives method only. No page was used for a fact.
