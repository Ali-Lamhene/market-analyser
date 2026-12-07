# Basic ASO and SEO audit

Purpose: check, by reading public pages only, whether the app listing (ASO = app store optimisation) and the website (SEO = search engine optimisation) use the customers' words.

Used by: visibility.

## When

- ASO: if an app exists or is planned.
- SEO: only if the website is online. Otherwise the part is `skipped`, with the reason.

## Step 1. The words to match

- Take the priority keywords from `demand` (target country and language), the promise from `positioning` and the name from `naming`.
- Keywords from another country do not count (challenger point).

## Step 2. ASO (store listing)

- Read the listing in the store **of the target country**, and the listings of 3 to 5 competitors from `competitors` in the same store.
- Compare: title, subtitle or short description, full description (first lines first), screenshots (what each one says), ratings and number of reviews.
- Store limits come from the official pages (see Sources), never from memory:
  - Apple: name "up to 30 characters"; subtitle "up to 30 characters"; keywords "limited to 100 characters total"; "up to 10 screenshots".
  - Google Play: app name 30 characters; short description 80; full description 4,000. Google warns that "repetitive or irrelevant keyword usage" can "result in app suspension".
- Limits change: re-read the pages and note the access date.
- Search the priority keywords in the store search of the country: is the app shown? Competitors? Note store search suggestions.

## Step 3. SEO (public pages only)

- **Speed**: run PageSpeed Insights on the home page and one key page, mobile and desktop. Google says lab scores of "90 or above" are good, "50 to 89" need improvement and "below 50" are poor. Field data covers real users "over the previous 28-day collection period" and may be missing for small sites: say so. Date every score.
- **Tags**: read the page HTML: title tag, meta description, one main heading, image alt texts, language tag. Do they contain the keywords?
- **robots.txt**: open it at the root of the site, `<site>/robots.txt` (location: hypothesis (model memory), to check on Google's page). Google says it "tells search engine crawlers which URLs the crawler can access" and "is not a mechanism for keeping a web page out of Google". Check that important pages are not blocked.
- **Sitemap**: look for it in robots.txt and at `<site>/sitemap.xml` (usual places: hypothesis (model memory), to check). Google says sites with "about 500 pages or fewer" that are well linked may not need one: a missing sitemap is not always a problem.
- **Missing pages**: for each question people ask (`demand`), is there a page that answers it? If not, note the gap.

## Step 4. Search Console (through the user)

- Search Console data (real queries, clicks, indexing, "Links" report) needs the owner's account. Only the user gives it: export dropped in `inputs/`, or borrowed session. See `knowledge/tools/search-console.md`.
- In a borrowed session: read only; check the account first.

## Step 5. Limits to explain

- Competitors' inbound links (backlinks) need paid tools. Say so simply; do not estimate them from memory.
- Search positions depend on place and person: a check from the agent's location is a clue, marked with the observed location.

## Step 6. Actions

| Action | Page or listing | Keyword | Expected effect | Effort | Rank |
|---|---|---|---|---|---|

- Rank by effect and effort. An action with no expected effect is removed.
- The user applies the changes; the agent never edits a site or a listing.

## Conditional cases

- Several countries: one analysis per country and language.
- Local service: Google Business profile (read the public profile).

## Common mistakes

- Store limits or ranking factors from memory.
- An undated PageSpeed score.
- Treating a lab score as real-user data.
- Auditing the listing from another country's store.

## Sources (accessed 2026-12-07)

- Apple, "Creating your product page", https://developer.apple.com/app-store/product-page/
- Google Play Console Help, store listing, https://support.google.com/googleplay/android-developer/answer/9859152
- Google, "About PageSpeed Insights", https://developers.google.com/speed/docs/insights/v5/about
- Google Search Central, "Introduction to robots.txt", https://developers.google.com/search/docs/crawling-indexing/robots/intro
- Google Search Central, "Learn about sitemaps", https://developers.google.com/search/docs/crawling-indexing/sitemaps/overview
