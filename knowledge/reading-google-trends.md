# Reading Google Trends

Purpose: read Google Trends correctly, as a relative index and not as a number of searches.

Used by: demand.

## 1. What the number means

- The value is a **relative index from 0 to 100**, not a number of searches. Google divides each data point by all searches of that place and period, then scales the result from 0 to 100 (see Sources).
- 100 is the highest point of the chart you are looking at. It changes when you change the terms, country or period.
- Low-volume terms show **0**. A 0 means "too few searches to show", not "nobody searches" (see Sources).
- Trends uses a sample of searches. The same request on another day can give slightly different values (see Sources). Noise is strongest on small terms.
- Always write "relative index", the country, the period and the access date next to every value. The `verifier` checks this.

## 2. Settings

- Set the **country** of the market. Never "worldwide".
- Set the **period** to the past 5 years for the trend. Use a shorter period only to look at a season in detail.
- Category: "all categories" unless a word has several meanings.
- Search type: web search by default. Use YouTube or shopping search only if relevant, and say so.
- A **topic** groups terms with the same concept across languages; a **search term** matches the words in your language (see Sources). Say which one you used. Prefer search terms when comparing languages of the market.
- Read Trends by URL. Note the full URL so anyone can open the same chart.

## 3. Give a scale with a reference term

- Add a well-known reference term to the same chart (a common everyday search of the same country and language).
- The reference term gives an order of magnitude: "our term is about one tenth of <reference>".
- Choose a reference that is stable over time and not seasonal, if possible. Note why you chose it.
- Never turn the ratio into a number of searches unless a Keyword Planner volume exists for the reference term; then mark the result *estimate* and write the calculation.

## 4. Breaks in the data

- Google has changed its data collection several times. A research paper reports changes in 2011, 2016 and 2022, and that data after January 2022 is not directly comparable to earlier data (see Sources).
- When the chart shows a note or a sudden step at one date, do not read it as a change in demand. Note the date and say "possible data break".
- Do not compare a period before a break with a period after it as if they were the same scale.

## 5. Seasonality

- Use the 5-year chart. A season is real only if the same months rise or fall in most years.
- Name strong months and weak months, or write "no visible season".
- A single peak in one year is an event (news, a launch), not a season. Look for the cause and source it.

## 6. Trend over 5 years

- Say "rising", "stable", "falling" or "unclear", with the values at start and end of the period, in relative index.
- For a term often at 0, say "too low to read" rather than forcing a trend.
- One trend per country when there are several.

## 7. What Trends cannot tell

- How many people search (use Keyword Planner ranges through the user, or "not available").
- Whether searchers would pay.
- Searches outside Google (stores, social networks, marketplaces).

## 8. Common mistakes

- Writing "the term has 45 searches" when 45 is an index.
- Comparing two charts with different terms: each has its own 100.
- Leaving the region on "worldwide".
- Reading a 0 as "no demand". A new category with no searches is a result ("demand to be created"), with its evidence.
- Treating a data break as a market change.

## Sources

All accessed 2026-12-07.

- Google, "FAQ about Google Trends data", https://support.google.com/trends/answer/4365533?hl=en: "Each data point is divided by the total searches of the geography and time range it represents to compare relative popularity."; "The resulting numbers are then scaled on a range of 0 to 100 based on a topic's proportion to all searches on all topics."; "Trends only shows data for popular terms, so search terms with low volume appear as "0.""; "While only a sample of Google searches are used in Google Trends, this is sufficient because we handle billions of searches per day."; "Trends eliminates repeated searches from the same person over a short period of time."
- Google, "Compare Trends search terms", https://support.google.com/trends/answer/4359550?hl=en: "Topics are a group of terms that share the same concept in any language."; "When you enter a search term, you get matches for the terms in your chosen language."
- Djorno, Santillana, Yang, "Restoring the Forecasting Power of Google Trends with Statistical Preprocessing", arXiv:2504.07032v1, 2025-04-09, https://arxiv.org/html/2504.07032v1: "a new sample is drawn, leading to day-to-day variability across different downloads of search volumes for the same search"; "improvements to geographical assignment and data collection systems were implemented in 2011, 2016, and 2022"; "data after January 2022 is not directly comparable to prior periods." (serious secondary: preprint, not peer-reviewed at that date.)
