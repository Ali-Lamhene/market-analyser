# Tool sheet: LinkedIn

Used by `personas` (B2B) and `channels` (B2B). Last check: 2026-12-07. **No real-life test was done with this tool.** Behaviour not taken from an official page is a *hypothesis*.

**Audience size: not used until tested in real life.** The forecast may only show inside a campaign being configured, which could create a draft (forbidden by R6). Until the user has tested it on their own account, `personas` and `channels` do not use LinkedIn for audience size: they write *unknown*, with this reason. The test is done by the user, only when a B2B project needs it; the agent only reads.

## What it brings

- B2B only: who holds which job, in which companies, what they post and discuss.
- Through Campaign Manager: an estimated audience size for a job title, industry or company size in a country.

What we lose without it:

- B2B personas rest on public pages only (company sites, job ads, press). Roles and their words stay weaker (*estimate* or *hypothesis*).
- No LinkedIn audience size. `channels` marks LinkedIn reach as *unknown*.

## Account and cost facts

Verified (official pages, accessed 2026-12-07):

- Campaign Manager shows "forecasted results" while an ad set is configured, including a target audience size: the number of unique member accounts that match the targeting. Source: "Forecasted results for ad sets in Campaign Manager", https://www.linkedin.com/help/lms/answer/a427257
- Same page: "forecasted results are an estimate and don't guarantee the actual performance of your ad set."
- "The minimum audience size required for an ad set is 300 member accounts". Source: "Target audience size best practices", https://www.linkedin.com/help/lms/answer/a423690

Hypothesis (model memory), to check:

- A personal LinkedIn profile is free.
- A Campaign Manager ad account can be created without a payment method; payment is needed only to launch a campaign. (A LinkedIn help page says a missing payment method can put the account on hold: https://www.linkedin.com/help/linkedin/answer/a421456, accessed 2026-12-07. It does not say whether an account can be created without one.)
- **Important hypothesis:** the forecast appears inside an ad set being configured, so reading it may create a campaign draft. Under R6, the agent never creates a draft. If a draft is needed, the user creates it, and the agent only reads. To be checked in real life before first use.

## Procedure for the user (the user does every step; the agent never types logins, passwords or codes)

Give one step at a time. Wait for "done" before the next one.

1. Sign in to LinkedIn with the account you chose for this study.
2. For reading profiles, posts and company pages: nothing more is needed.
3. For audience size (optional): open Campaign Manager from the "Advertise" link, and decide yourself whether to create an ad account. Do not add a payment method for this study.
4. Tell the agent you are ready. The agent then checks the account (see "Account check").

## How the user checks that nothing is charged

- Hypothesis (model memory): with no payment method and no active campaign, nothing can be charged.
- In Campaign Manager, the user checks: no active campaign, no spend, no payment method. Only the user opens Billing.

## In a borrowed session (main session only)

Announce the risk first: "I will only read. I will not connect, follow, like, message, join a group, or save anything."

Allowed:

- Search for people, companies, posts, with filters.
- Reading public profiles, company pages, posts and comments.
- In Campaign Manager, if the user has set up a draft themselves: reading the forecast while changing targeting, without saving.

Forbidden:

- Connect, follow, like, comment, repost, message, InMail, join a group, endorse.
- Creating or saving anything: campaign, campaign group, ad set, draft, saved search, lead list.
- Billing, payment methods, account settings.
- Premium or Sales Navigator trials.
- If a button could act, stop and ask the user in the chat first.

Note (*hypothesis*): LinkedIn may show the profile owner that someone viewed their profile. Tell the user before reading many profiles.

## Account check before reading

- Check the signed-in profile (photo and name in the "Me" menu) and, in Campaign Manager, the ad account.
- They must be the ones the user confirmed for this tool.
- If not, or you cannot tell: stop, read nothing more, ask the user to switch.

## What the data means and its limits

- Audience size counts member accounts matching the targeting, not people who will see the ad. LinkedIn says actual reach is lower (source: a427257 above).
- Forecasts are estimates and may be missing when LinkedIn has too few similar campaigns (same source).
- Quotes from profiles or posts: short, anonymised in the register (R10), with date and URL.
- Record: country, targeting used, the figure, the date (R14).
