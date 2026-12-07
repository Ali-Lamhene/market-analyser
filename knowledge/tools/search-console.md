# Tool sheet: Google Search Console

Used by `demand` and `visibility`, only if the user already has a website. Last check: 2026-12-07. **No real-life test was done with this tool.** Behaviour not taken from an official page is a *hypothesis*.

## What it brings

- The real searches that showed the user's site in Google, with clicks, impressions, click rate and average position.
- Pages indexed or not, and why.
- Links to the site ("Links" report).

What we lose without it:

- No real search data for the user's own site. `visibility` falls back on PageSpeed Insights, the HTML, `robots.txt` and the sitemap. `demand` uses Keyword Planner and Google Trends only.

## Account and cost facts

Verified (official pages, accessed 2026-12-07):

- "Google Search Console is a free service offered by Google". Source: "About Search Console", https://support.google.com/webmasters/answer/9128668
- A site is added as a "property": a domain property (all subdomains, needs DNS verification) or a URL-prefix property (several verification methods). Source: "Add a website or platform property to Search Console", https://support.google.com/webmasters/answer/34592
- Same page: "Adding a property does not affect your website or platform property on Google Search".

Hypothesis (model memory), to check:

- No card or payment details are asked.
- Data starts only after verification; there is no history before that day.

## Procedure for the user (the user does every step; the agent never types logins, passwords or codes)

Give one step at a time. Wait for "done" before the next one.

1. Open https://search.google.com/search-console and sign in with the Google account you chose for this study.
2. If the site is already there: tell the agent. Stop here.
3. Otherwise: property selector > "+ Add property". Choose "URL prefix" if you cannot edit your domain's DNS; choose "Domain" if you can.
4. Follow Google's verification steps. This changes your site or DNS: you do it yourself, or your web host does.
5. Wait for data (*hypothesis*: a few days). Then tell the agent.
6. Option without a borrowed session: export the Performance report yourself and drop the file in `inputs/`.

## How the user checks that nothing is charged

- The tool is free (source above). No billing page is expected. If anything asks for payment, stop and tell the agent.

## In a borrowed session (main session only)

Announce the risk first: "I will only read the reports. I will not change settings, users, or submit anything to Google."

Allowed:

- Reading reports: Performance, Pages (indexing), Links, Experience.
- Changing date range, filters (query, page, country, device), tabs, sorting.
- URL inspection only as reading the current status (*hypothesis* that viewing does not trigger anything).

Forbidden:

- Settings, Users and permissions, Ownership verification, Associations.
- "Request indexing", "Test live URL", sitemap submission, removals, "Validate fix", disavow, change of address. (All send something to Google: *hypothesis (model memory)* for each.)
- Adding or deleting a property.
- Exports are done by the user, not the agent.
- If a button could act, stop and ask the user in the chat first.

## Account check before reading

- Check the Google account (avatar, `authuser` in the URL) and the property selected.
- They must be the ones the user confirmed for this tool.
- If not, or you cannot tell: stop, read nothing more, ask the user to switch.

## What the data means and its limits

- The Performance report shows clicks, impressions, click rate (clicks / impressions) and average position. Source: "Performance report", https://support.google.com/webmasters/answer/7576553, accessed 2026-12-07.
- Same page: "The newest data can be preliminary, meaning it's still being collected and might change in the next few hours."
- Hypothesis (model memory), to check: rare queries are hidden for privacy; history is limited (about 16 months); totals in tables can differ from the chart.
- It shows only searches where the user's site appeared. It says nothing about searches where the site is absent: it is not a measure of total demand.
- Record: property, period, country filter, date of reading (R14).
