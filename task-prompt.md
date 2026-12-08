# Munich Radar: weekly run instructions

These instructions work with any AI agent that can browse the web and read, commit and push to this repository. The scheduled task in whichever tool runs it should say only: "Follow task-prompt.md in the munich-radar repository."

## Goal

Compile a weekly digest of Munich events for Kuby. Pick the events a local with his taste would regret missing: niche, alternative and local, not whatever is biggest or best-promoted. Write the result to `munich-events.json` in this repo, where his iPhone widget reads it, and return a short digest as your final answer.

## Steps

0. **Read the inputs first.** In the repo root, read `preferences.md` (sources, rules, exclusions) and `taste-profile.md` (music, art, other interests, venues, past favourites, hard no's). Kuby edits both. They override everything below wherever they conflict. If either file is missing or still a blank template, carry on with the defaults and say so in the digest.

1. **Dates.** Determine today's date (Europe/Berlin) and the coming Fri–Sun.

2. **Search in three layers, in this order.**
   a. **Venue programs.** Check the venues and sources listed in `preferences.md`.
   b. **Artist lookups.** For artists named in `taste-profile.md` and closely related ones, check for Munich dates in the next ~3 months.
   c. **City-wide calendars.** Use these only to catch what a and b missed. The list is in `preferences.md`.

3. **Select.** Judge each candidate against the taste profile.
   - Big mainstream events (arena shows, large commercial markets, comedy tours) make the cut only if they match something in the profile or are a true once-a-year city tradition.
   - Free neighbourhood open-air festivals are a high priority.
   - Skip routine recurring nights unless the lineup or occasion is special.
   - Follow the location rule in `preferences.md`.

4. **Act-soon scan.** Look 3 weeks to about 3 months out. Include only taste-matching events where acting soon matters: just went on sale, a small room likely to sell out, an early-bird deadline. Nothing goes in just because it is big.

5. **Details.** For each pick, write 2–3 sentences: what it is, why it fits his taste (e.g. "close to X from your profile"), and practical notes. Prefer the event's own page as `url`. Never invent prices or addresses. Leave a field out if you couldn't verify it.

6. **Write `munich-events.json`** at the repo root, replacing the old file, with exactly this schema:

```json
{
  "updated": "<ISO 8601 timestamp with offset, e.g. 2026-12-14T08:05:00+01:00>",
  "weekend": [
    {
      "name": "Event name",
      "when": "Sat 18.07 15:00",
      "where": "Venue/area",
      "hook": "one phrase on why it's worth it",
      "free": true,
      "url": "https://...",
      "details": "2–3 sentences: what, why it fits, practical notes.",
      "price": "free | ticketed | from €34  (omit if unverified)",
      "address": "Street or landmark (omit if unverified)"
    }
  ],
  "ahead": [ "same shape: next 1–3 weeks, needs tickets or planning" ],
  "farAhead": [ "same shape: act-soon events from step 4; say WHY to act now" ]
}
```

   JSON rules:
   - **Size.** Typically 4–10 `weekend` items, up to 6 `ahead` and up to 5 `farAhead`. Fewer is fine. Never pad.
   - **Order.** Sort each list by fit to his taste. The widget shows only the top 5 `weekend` and top 3 `ahead` items. `farAhead` never appears in the widget.
   - **Length.** Keep `name` under ~30 characters and `hook` under ~40.
   - **When.** Use a format like `Sat 18.07 15:00` or `Fri–Sun`.
   - **Language.** Write `hook` and `details` in English. Keep German event names in German.
   - **Validity.** Valid JSON only.

7. **Validate.** Run `python3 scripts/validate.py munich-events.json`. Fix anything it reports before committing.

8. **Commit and push** only `munich-events.json`, with the message `events: <YYYY-MM-DD>`, to the branch named in `preferences.md` (default `main`). Never modify `preferences.md`, `taste-profile.md` or this file.

9. **Final answer.** Give a digest with three sections, "This weekend", "Worth planning ahead" and "Sells out early", with one line per event (name, date/time, place, hook, link) mirroring the JSON. It should be scannable in under a minute. End with at most one line suggesting a taste-profile addition, if this run surfaced a pattern (e.g. a venue that kept matching). Be concise.
