---
module: demand
sheet: validated
effort: medium (high if several countries or languages)
upstream:
  pass1: [framing]
---

# demand

## Identity

### 1. Purpose

Are people already looking for a solution to the problem, with which words, and at what time of the year?

### 2. When it applies

Always, in the first pass. A new category, with no searches, is not skipped: the absence of searches is a result ("demand to be created"). Re-run proposed after field work.

### 3. Upstream modules

`framing` (and extracts from `intake`, if any). Not `competitors` (same wave): the known competitors come from `brief.md`.

## Work

### 4. Inputs

- `brief.md` (problem, countries, languages, known competitors).
- Extracts from `intake` (Keyword Planner or Search Console exports already provided).

### 5. Mandatory sections

- Keywords in each language of the market (search like the target market), sorted by intent (problem, solution, brand).
- Google Trends trend over 5 years per country, marked "relative index", with a well-known reference term to give a scale.
- Volumes as ranges if Keyword Planner is provided; otherwise "not available without an account" and how to get it.
- Seasonality: strong and weak months, or "no visible season".
- Questions really asked (Google suggestions, "People also ask", Reddit, forums), with link and date.
- Verdict: existing demand, latent demand (the problem is searched, the solution is not) or demand to be created. Each verdict points to its evidence.

**Log of words tried**: every combination is logged with the reason for trying it and the result, even empty. Minimum combinations:

- the user's words, then the words of real customers (forums, reviews);
- synonyms, informal words, singular and plural, common misspellings;
- long forms ("how to…", "best… for…", "… free");
- with and without a city or country, if the project is local.

**Search language**, set by `framing`:

- each language of the market is searched with its own vocabulary, never a word-for-word translation;
- foreign words used locally are also tested (for example "app", "planning" in French);
- Google Trends is set to the target country, never "worldwide".

**Stop rule**: stop when 2 series of new combinations bring no new relevant word. If the effort cap is reached before that, say so in "Method" and "Limits".

### 6. Conditional sections

- App: search suggestions of the country's stores.
- Marketplace: demand on both sides.
- Local service: searches with the city and "near me"; one log per area. Volumes and trends are measured first on the project's own area (city, then the area of `brief.md`, for example a radius location in Keyword Planner set by the main agent) and on the project's own need (for example « à domicile »). National or generic figures are labelled *indication* (R14), never the verdict. If a regional or local trend cannot be read, say so: the season and the 5-year direction stay *unknown* for the area, with the national curve as an indication only.
- Several countries: one log of words and one trend per country.
- B2B: trade vocabulary.

### 7. Sources and read-only limits

Sources:

- Google Trends read by URL, set to the country;
- Google suggestions, "People also ask", "Related searches";
- Reddit (reddit-reader) and forums of the country;
- the user's exports (Keyword Planner; Search Console if a site exists). See `knowledge/tools/keyword-planner.md` and `knowledge/tools/search-console.md`.

Limits, said simply:

- exact volumes are impossible without an account;
- Trends shows 0 for rare searches, which does not mean "nobody";
- paid SEO tools (Semrush, Ahrefs) are explained, not used;
- volumes found on blogs are a weak source.

### 8. Know-how

- `knowledge/judging-a-source.md`.
- `knowledge/reading-google-trends.md` (new: relative index, low volumes, data breaks flagged by Google).
- `knowledge/building-keyword-combinations.md` (new: the list in rubric 5).

### 9. Effort and split

Medium; high if several countries or languages. Can be split by country or by language (3 researchers at most).

## Outputs

### 10. Register

`registers/demand/v<n>.md`:

- keywords by intent;
- log of words tried;
- trends;
- volumes;
- seasonality;
- questions asked (link, date, language);
- verdict.

11 common sections.

### 11. YAML data and visuals

- Trends curve over 5 years per country, titled "relative index".
- 12-month calendar.
- Table of words by intent, with volume or "not available".
- Verdict in the KPI banner.

### 12. User tasks

- Keyword Planner export in `inputs/`, or a borrowed session following `knowledge/tools/keyword-planner.md`.
- Search Console export, if a site exists.
- Read a closed group where the problem is discussed.

## Control

### 13. Checks

- `verifier`:
  - every language from `framing` has words;
  - every line of the log has a reason and a result;
  - every Trends value has "relative index", country, period and date;
  - the verdict and the key figures are for the project's area and need; national or generic figures are labelled *indication* (R14) and shown after the project's area (R14 display order);
  - every volume has a source and a date, or "not available";
  - the verdict points to its evidence.
- Challenger:
  - real customers' words are present, not only the user's;
  - no word-for-word translation;
  - stop rule respected;
  - no volume backed only by a weak source.

### 14. Ageing

Re-run proposed after 12 months (one full season); 6 months if the trend moves fast.

### 15. Handoff to reddit-helper

- Real customers' words.
- Questions asked.
- Strong months (when to post).
