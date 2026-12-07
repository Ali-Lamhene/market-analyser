# Building keyword combinations

Purpose: find the words real people type about the problem, in each language of the market, and log every try.

Used by: demand.

## 1. Sort words by intent

- **Problem**: people describe the pain ("can't sleep after night shift").
- **Solution**: people look for a type of solution ("sleep app for shift workers").
- **Brand**: people type a product or competitor name.

Many problem words and few solution words suggest latent demand. Few words of any kind may mean "demand to be created". Keep the verdict for the register, with its evidence.

## 2. Sources of words, in this order

1. The user's words (from `brief.md`).
2. Real customers' words: reviews collected by `competitors` if available, forums, Reddit, questions in "People also ask".
3. Google suggestions (autocomplete) and "Related searches".
4. Store search suggestions, for an app.
5. Keyword Planner ideas, only from the user's export or a borrowed session (see `knowledge/tools/keyword-planner.md`).

The challenger checks that real customers' words are present, not only the user's.

## 3. Minimum combinations

For each seed word, try:

- synonyms and informal words;
- singular and plural;
- common misspellings;
- long forms: "how to …", "best … for …", "… free", "… vs …", "… alternative";
- with and without a city or country, if the project is local; "near me" for a local service;
- trade vocabulary, in B2B.

## 4. Each language of the market

- Build each language from its own vocabulary. Never translate word for word.
- Find local words by reading local forums, reviews and press in that language.
- Test foreign words used locally (for example English tech words used in another language).
- Keep one log per language, and per country if there are several.

## 5. Log of words tried

One line per combination, even when empty:

| Word | Language | Country | Intent | Why tried | Where checked | Result | Date |

- "Why tried" says where the word came from (user, review, suggestion…).
- "Result" says what was found: suggestion present or not, Trends index or "0", volume range from an export, or "nothing".
- The `verifier` checks that every line has a reason and a result.

## 6. Series and stop rule

- Work in series: one series = a batch of new combinations built from the results of the previous series.
- **Stop rule**: stop when 2 series in a row bring no new relevant word. If the effort cap comes first, say so in "Method" and "Limits".

## 7. Volumes

- Exact volumes are not available without an account. Write "not available without an account" and how to get it (Keyword Planner export by the user).
- If an export exists, report volumes as ranges, with the export date and settings (country, language, period).
- Volumes found on blogs are a weak source. Never use them as the only figure.
- Paid SEO tools are explained, not used.

## 8. Privacy

- Keep queries generic. Never type the brief, the project name, private figures or names into a search engine or keyword tool (rule R21).

## 9. Common mistakes

- Logging only words that gave results.
- Using only the user's vocabulary.
- Translating keywords from another language.
- Mixing countries in one log.
- Stopping after one series.
