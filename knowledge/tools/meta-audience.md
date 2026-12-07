# Tool sheet: Meta audience size estimate

Used by `channels` (and `personas` to compare personas). Last check: 2026-12-07.

## What it brings

- An estimated number of Meta accounts (Facebook, Instagram) matching a country, age, gender and interests.
- A way to compare the reach of several personas on Meta.

What we lose without it:

- No order of magnitude of a persona's reach on Meta. `channels` marks Meta reach as *unknown*.
- Fallback without an account: Meta Ad Library (public). In the EU it shows, for each ad, targeted places, age and gender and an estimated reach (observed on 2026-12-07). It shows competitors' ads, not the size of a persona.

## Account and cost facts

Verified (observed on 2026-12-07 on a test account with no campaign):

- The estimate is shown in Ads Manager > Audiences > Create audience > Saved audience. (Observed in the French interface; English labels may differ slightly.)
- The "Estimated audience size" updates live while you change country, age or interests.
- No campaign, no draft, no payment method was needed.
- Nothing needs to be saved to see the number.

Hypothesis (model memory), to check:

- A Meta ad account is created from a personal Facebook profile through Meta Business tools; the exact path changes often.
- Opening Ads Manager may ask to accept terms or create an ad account. The user does it, or stops.

Official help page "About estimated audience size", https://www.facebook.com/business/help/1665333080167380: **not readable on 2026-12-07** (title only). Its content is *unknown*.

## Procedure for the user (the user does every step; the agent never types logins, passwords or codes)

Give one step at a time. Wait for "done" before the next one.

1. Sign in to Facebook with the account you chose for this study.
2. Open Ads Manager: https://adsmanager.facebook.com
3. If Meta asks to create an ad account or accept terms, decide yourself. The agent does not accept anything.
4. No payment method is needed for the estimate. If Meta asks for one, you can skip it (observed on 2026-12-07: not needed).
5. Open the menu > Audiences.
6. Tell the agent you are there. The agent then checks the account (see "Account check").

## How the user checks that nothing is charged

- In Ads Manager: no campaign, no ad, no amount spent.
- In Billing / Payment settings (the user opens it, never the agent): no payment method needed, no charge.
- Hypothesis (model memory): with no payment method, Meta cannot charge anything.

## In a borrowed session (main session only)

Announce the risk first: "I will only read the audience estimate. I will not save the audience, create a campaign or open Billing."

Allowed:

- Audiences > Create audience > Saved audience, to read the "Estimated audience size" live.
- Choosing country, age, gender, language, interests in that window (reading, nothing saved).
- Closing the window without saving.
- Reading Meta Ad Library (public, no session needed).

Forbidden:

- The "Save" or "Create audience" button. The audience must never be saved.
- Campaigns, ads, drafts, boosting a post, Billing, Payment settings, Business settings.
- Like, follow, comment, message, join a group, accept terms or cookies beyond what reading needs.
- If a button could act, stop and ask the user in the chat first.

## Account check before reading

- Before reading anything, check which Facebook account and which ad account are shown (account menu, ad account selector).
- They must be the ones the user confirmed for this tool.
- If not, or you cannot tell: stop, read nothing more, ask the user to switch.

## What the data means and its limits

- It is a range. Observed on 2026-12-07: one country, age 18 and over: 39,200,000 – 46,100,000 accounts.
- Meta notes on the screen (observed) that the estimate excludes Advantage+ options and "may vary considerably".
- It counts accounts, not people. One person can have several accounts. (*Hypothesis (model memory)*.)
- Use it as an order of magnitude to compare personas. Never as market size, never as a number of buyers.
- Record: country, age, interests used, the range, the date (R14).
