# Visual prompt writing

Purpose: write prompts that the user can give to the AI image or video tool of their choice, safe for ad rules and copyright, with the right format per network.

Used by: creatives (the `creative` subagent).

The agent writes prompts only. The user generates the visuals and publishes them (rule R6).

## Step 1. Start from the message

- One prompt per message variant, or per group of variants that share a visual.
- The visual shows the promise of the message, nothing more. No visual promise that the offer cannot keep (for example a result the product does not give).
- Use the scenes, places and objects of the persona's daily life (`personas`).

## Step 2. What a prompt must never contain

- **No real person**: no name of a celebrity, influencer, politician, customer or employee; no "looks like" a real person. Describe generic people (age range, setting, action).
- **No third-party brand**: no brand name, logo, product design, character or packaging of another company. Check product names, places and objects too.
- **No "in the style of" a living artist**, photographer, illustrator or studio. Describe the style with neutral words instead: lighting, colours, composition, medium (photo, flat illustration, 3D).
- **No competitor visual as a base**, even described from memory.
- **No fake testimonial look**: no "customer photo" with a quote, no fake review screenshot, no fake before/after.
- Run a final check: read the prompt and list every proper noun. Each must be the user's own name or product, or be removed.

## Step 3. Format per network

- Formats, ratios, sizes, durations and text limits come only from `knowledge/advertising-rules.md`, the `channels` register, or the official page they cite, fetched now and dated.
- Never write a size or a duration from memory. If no source is listed, write "format: to be checked on the official page of <network>" and add it to the user tasks.
- For each prompt, give: network, placement, ratio, size, duration (video), source URL and access date.

## Step 4. AI-content labels

- For each network, look in `knowledge/advertising-rules.md` for the rule on AI-generated or AI-altered content (label, disclosure, setting to tick when publishing).
- Hypothesis (model memory), to check: several platforms ask advertisers to disclose realistic AI-generated or altered content, and some laws contain transparency duties for synthetic content. Do not state any specific rule without its fetched page.
- If no page is listed: write "AI label: to be checked" for that network.
- Write the label requirement next to each prompt, so the user sees it before publishing.

## Step 5. Prompt structure

Write each prompt in plain words, in this order:
1. Subject and action (generic people, the user's product).
2. Setting (place of the persona's life, country if relevant).
3. Mood and lighting; colours (the user's own colours if they exist).
4. Medium and composition (photo, illustration; close-up, wide shot; space left for text).
5. Format (ratio, from Step 3).
6. Negative list: "no text, no logo, no brand, no real person".
- Keep text out of the image when the network adds it, or when the text must be checked; add it in the ad tool instead.
- Several countries: adapt settings and people to each country, not only the language.

## Checks before handing in

- No real person, no third-party brand or name, no "in the style of" a living artist.
- Each prompt has a format with a source, or "to be checked".
- Each network has an AI-label line, sourced or "to be checked".
- The visual matches a message that passed the compliance check (`knowledge/compliant-ad-writing.md`).

## Common mistakes

- "Photo of a person like <famous name>".
- A logo or a branded object in the background.
- Image sizes from memory.
- A visual promise stronger than the text promise.

## Sources

None: this file gives method only. No page was used for a fact.
