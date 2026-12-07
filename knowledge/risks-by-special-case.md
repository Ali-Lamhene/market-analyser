# Risks by special case

Purpose: for each special case ticked in `framing`, the risk families to check and the kind of authority to look for in the target country.

Used by: risks (one block per special case ticked; in the first pass, only what would be blocking).

## How to use this file

- This file gives families and kinds of sources, never the law itself. It contains no legal claim about any country.
- For every family: find the official text or authority page **of the target country** (not the user's home country, not France by default), with page date and reading date.
- The `risks` sheet names some texts (DAC7, AI Act, DSA). They are European Union texts as written in the sheet: check on the official text whether and how they apply to the target country. Outside the EU, look for the local equivalent, or write *unknown*.
- Each risk gets: severity, probability, source, reading date, and what would lift or reduce it.
- First pass: keep only blocking risks (activity forbidden or under licence, category refused by a planned platform, target impossible with the budget and time). Otherwise write "nothing blocking found", with what was checked.
- Never conclude "no rule applies" without listing what was checked and what was not (rule R3).
- End with "this is not legal advice" and the type of professional to consult.

## Kinds of authority to look for (in the target country)

- Government portal for businesses (starting a business, licences, permits).
- Sector regulator or supervisory authority.
- Data protection authority.
- Consumer protection authority.
- Tax authority (VAT or sales tax, registration thresholds).
- Product safety or market surveillance authority; standards body.
- Local government (town, region) for local permits.
- Official journal or legislation database for the text itself.
- Platform rule pages (stores, ad platforms, payment providers), dated.
To find them: search "<country> official <topic> authority" in the country's language and check the domain is a government or regulator domain.

## Families per case

### Physical product
- Product standards and safety (mandatory marking, testing, labelling, language of the label).
- Liability for defective products; insurance.
- Import rules, customs, banned materials. Platform rules for the category.
- Authorities: product safety, standards body, customs, consumer protection.

### Local service
- Local permits, zoning, opening rules, use of public space (stall, market).
- Professional insurance; diploma or registration required for the trade.
- Authorities: town or region, trade chamber or equivalent, sector body.

### B2B
- Personal data processed on behalf of the customer (contract terms, security).
- Security requirements customers or the sector may impose.
- Payment terms and late payment rules.
- Authorities: data protection authority, sector regulator if any.

### Marketplace
- Liability of the intermediary for what sellers offer.
- Seller reporting duties to tax authorities (DAC7 in the EU, per the `risks` sheet).
- Holding money for others (payment licence or payment provider rules).
- Consumer information duties of the platform.
- Authorities: tax authority, consumer authority, financial regulator, payment providers' rule pages.

### Regulated sector
- Licence, approval or registration; time and cost to obtain it.
- Rules on advertising for the sector (claims, mandatory notices).
- Platform category restrictions (stores, ads, payment).
- Authorities: sector regulator, professional order, official journal.

### Generative AI
- AI rules (AI Act in the EU, per the `risks` sheet): transparency, risk category.
- Terms of the AI provider (allowed uses, data reuse, price changes).
- Variable cost per use; dependence on one provider.
- Copyright and personal data in inputs and outputs.
- Authorities: AI or digital regulator, data protection authority, provider's terms pages.

### Minors
- Consent for data of minors; age thresholds.
- Ad targeting of minors restricted by platforms and by law.
- Content and product rules for minors.
- Authorities: data protection authority, consumer or child protection authority, platform ad policies.

### User-generated content
- Moderation and notice-and-action duties (DSA in the EU, per the `risks` sheet).
- Liability for hosted content; reporting of illegal content.
- Copyright of uploaded content; terms of use.
- Authorities: digital services regulator, data protection authority.

### Several countries
- VAT or sales tax in each country; registration thresholds.
- Mandatory language for contracts, labels and ads.
- Consumer rules specific to each country (withdrawal, guarantees).
- One block per country; never copy one country's answer to another.

## Common mistakes

- Writing a rule from memory as *sourced*. It is *hypothesis (model memory)* until fetched (rule R13).
- Using a law firm blog as the only proof of a blocking risk. Weak or secondary sources give leads; find the official text.
- Missing a text being adopted: flag it and shorten the ageing to 3 months.
- Forgetting a platform listed in `brief.md`.
- Interpreting a text like a lawyer. Quote it, say what it seems to cover, and send the question to a professional.

## Sources

None: this file gives method only. No page was used for a fact.
