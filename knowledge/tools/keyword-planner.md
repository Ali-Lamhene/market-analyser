# Tool sheet: Google Keyword Planner

Used by `demand` and `channels`. Last check: 2026-12-07.

## What it brings

- Monthly search volume of keywords in a country and a language (as a range without ad spend, see "What the data means").
- Keyword ideas from a word or a website.
- Competition level and "top of page bid" ranges: a first idea of the cost per click.

What we lose without it:

- No absolute search volume. Fallback: Google Trends, which gives only a relative index (0 to 100), not a number of searches.
- No cost-per-click range from Google. Fallback: public cost studies, dated, as ranges.
- `demand` and `channels` then mark volume and cost as *estimate* or *unknown*.

## Account and cost facts

Verified:

- Keyword Planner is inside Google Ads. Google asks to finish account setup, including billing information, to use basic features such as keyword ideas. Source: "Use Keyword Planner", https://support.google.com/google-ads/answer/7337243, accessed 2026-12-07.
- Observed on 2026-12-07 on a test account with no campaign (post-payment setting):
  - Keyword Planner opened with no campaign, once billing details were entered.
  - Nothing was charged: 0 campaign, 0 spend.
  - Each search created a "plan" in the account, at no cost.

Hypothesis (model memory), to check:

- Post-payment means Google charges only after ads have run. With no campaign, nothing runs, so nothing is charged.
- The billing step may differ by country and currency.

## Procedure for the user (the user does every step; the agent never types logins, passwords or codes)

Give one step at a time. Wait for "done" before the next one.

1. Open https://ads.google.com and sign in with the Google account you chose for this study.
2. If Google proposes to create a first campaign right away, look for the link to skip it. Observed on 2026-12-07 (French interface): "Vous n'êtes pas prêt à créer une campagne ?" ("Not ready to create a campaign?"). The old "Expert mode" link no longer existed. The exact English label is a *hypothesis*.
3. Enter the billing details when asked. Google asks for a card. Choose the post-payment (automatic payments) setting if offered.
4. Do not create a campaign. Do not accept any campaign draft.
5. Open Tools > Planning > Keyword Planner. (Menu names can move; the user tells the agent what they see.)
6. Tell the agent the account is ready. The agent then checks the account (see "Account check").

## How the user checks that nothing is charged

- Open the Billing Summary page: https://ads.google.com/aw/billing/summary (source: "About the Billing Summary page", https://support.google.com/google-ads/answer/11348111, accessed 2026-12-07). It shows the balance and the last 12 months of activity.
- Check: no campaign in the Campaigns list, balance at 0, no transaction.
- Only the user opens Billing. The agent never does.
- Optional: check the card statement after a month.

## In a borrowed session (main session only)

Announce the risk first: "I will only read Keyword Planner. I will not open Campaigns or Billing. Each search creates a plan, at no cost."

Allowed:

- Keyword Planner pages: "Discover new keywords", "Get search volume and forecasts".
- Typing generic keywords and running the search (counts as reading, R6). Queries stay generic (R21): no brief, no private name or figure.
- Changing location, language, date range, filters, sorting, columns.
- The "Save" button (French interface: « Enregistrer ») of the location or language dialog. Google offers no other way to apply the setting; it only stores a reading setting of the free plan (user decision, R6).
- Reading the results and the "Forecast" tab.

Observed side effect:

- Each search creates a plan (saved automatically by Google, at no cost). The agent does not rename, edit or delete plans.

Forbidden:

- Campaigns, Billing, Payments, Account settings, Access and security.
- Any other button that creates, adds, saves, applies or accepts: "Add to plan", "Create campaign", "Save" outside the location or language dialog, "Apply recommendation", "Accept", terms, invites.
- Any draft of a campaign or ad group.
- Downloading is not done by the agent. If an export is needed, the user downloads it and drops it in `inputs/`.
- If a button could act, stop and ask the user in the chat first.

## Account check before reading

- Before reading anything, look at the account shown (avatar button, account name, `authuser` in the URL).
- It must be the Google account and the Google Ads account the user confirmed for this tool.
- If it is not, or you cannot tell: stop, read nothing more, ask the user to switch.

## What the data means and its limits

- Search volume without ad spend is a range. Observed on 2026-12-07 on a test account with no campaign: a broad keyword in one country showed "10K – 100K". Google's message (French interface, translated): to get more detailed statistics, you must run a campaign.
- The 3-month and year-on-year changes were very coarse on that account (examples seen: 0 %, +900 %). Use them as a sign, not a measure.
- Google: "By default, the number of searches for the term (regardless of language) is averaged over a 12-month period." and "Your search volume statistics are rounded." Source: "About Keyword Planner forecasts", https://support.google.com/google-ads/answer/3022575, accessed 2026-12-07.
- The same page says: bid ranges cover about the middle of past bids (20th to 80th percentile) over the last 30 days; historical volume is for exact-match keywords; some keywords have too little data.
- Very low-volume or sensitive keywords may not appear (source: answer/7337243 above).
- In `demand`: record volume as a range, with country, language, period and access date (R14). Refine with Google Trends and the Forecast tab. Never turn a range into a single exact figure.
