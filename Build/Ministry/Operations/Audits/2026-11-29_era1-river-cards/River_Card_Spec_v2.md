# River card: whole-river template (v2, 2026-11-29)

Replaces `River_Card_Spec.md` (era-bound; superseded). Rule: Mark's 2026-11-29 rulings, as the Library session logged them in the Decision-Log change order "river cards draw on historians for the sweep" (branch `origin/library/river-historians`, last entry of `Build/Ministry/Features/Church-Family-Tree/Decision-Log.md`; read it), the River Card Outline (https://claude.ai/artifact/LZaQPJmyKJPkzcAgXu2oga), and `Build/Ministry/Operations/Audits/2026-11-26_era1-cards/Header.md` (card standard, date rule). The historians are on the candidates page (https://claude.ai/artifact/LwfkHT7M8b2u4oo3Bc9TxX); a saved copy of its HTML is at `/root/.claude/projects/-home-user/20ab8611-c5e9-5beb-93e1-d00c4215cd0f/tool-results/artifact-a17fad25-1795966682-b951.html` (read only the river's own section, the Cross-river table, and the flags).

## What a river card is

The whole river's story and timeline across all its centuries, not cut into eras, with the traditions and people that mattered most and when. No brief, no recording yet.

## Stored fields (census top-level `riverCards`)

```
{
 "id": "river-<slug>", "lane": <census laneOrder>, "title": "<the page's river name>",
 "dates": "<whole span, by the date rule>", "datesNote": "<optional: how reached>",
 "shortDescription": "<one or two sentences: what the river carries over its whole run; names how people know it only where the census backs it>",
 "timeline": [ { "when", "headline", "witness"?, "lines": [ { "when", "text", "reference", "note"?, "confidence"? } ] } ],
 "influential": { "traditions": [ { "id", "years", "why", "reference" } ], "people": [ { "id", "years", "why", "reference" } ] },
 "legacy": [ "<plain sentence>" ], "uncertain": [ "<plain sentence>" ],
 "briefSources": [ { "title", "author"?, "file"? } ],
 "modernWorks": [ { "title", "author", "year"?, "publisher"?, "url"?, "note"? } ]
}
```

The page derives: the direct line, "How it began" (origin record), every tradition and person on the lane by era, and the crossing links.

## Rules

1. **Timeline.** Periods follow the river's own turning points, not era boundaries; each has a date range, a one-line headline, a witness named once at its head where one witness carries it. Every dated point rests on an old source at its file and lines (opened and read). One plain fact per line, a reference after it. No narrative moves.
2. **The historians' sweep.** How the river changed, and which traditions and people shaped it and when, may rest on a historian's summary. Such a line says whose: "<Historian>, in <work>, summarizes ..." in `text`, carries `confidence` ("Dominant Modern Reconstruction" for a modern account; "Documented" or "Widely Accepted" only where an old source also holds it), and a `reference` with the work and, for an in-copyright work, the page. Use only historians on the approved candidates page, labelled inside, expert (where no clear inside voice) or critic (critics not used for the sweep). **Draft only from texts you can actually open:** public-domain files held in `cic/texts/` or scans you can read. An in-copyright book you cannot open is listed under `modernWorks` only, never quoted. In-copyright works are used only as a short credited quotation or a paraphrase with credit and a page, never mass text. No historian is called neutral. Where two historians differ, say so.
3. **Influential.** Option A: a tradition or person is listed only where a held source, a historian's summary on the approved list, or a census link (with its confidence) says it mattered; `why` names the reason; `reference` the source or the edge id. A short list is right for a thin river. Traditions first, then people, each in time order; `years` by the date rule.
4. **Dates** follow the 2026-11-26 date rule: a year the old sources fix, or Widely Accepted; or "about" a year worked out from the sources' own clues with the working in the note; otherwise "date unknown" or the source's own phrase. A year only modern reckoning gives is not stated unless it is a historian's line carrying its confidence. Census `start`/`end` only place a movement: never use them as dates.
5. **Unbuilt traditions** (bardaisanite-current, modalist-monarchianism; the Danubian card is released): where a river line needs one, cite only its census entry and held texts you open.
6. **Flags for Mark.** In `Card_Edits_<id>.md`, a section "Flags for Mark": every unnamed figure a held source names, every inference no held line supports, every modern view stated as fact, in the card or the census/origin texts it draws on. Quote the words, say where, give the held line. Never fix them in live files.
7. The standard: Brief Kit Part 1 and Part 3, short sentences, a church word glossed where first met, American spelling, no "world" in visitor-facing text, no audit named, no stock words or "not X but Y". Each text stands alone read once.
8. Write `<id>.layout.json` and `Card_Edits_<id>.md` (every field and line with its evidence: claim, work, file, line, short verbatim quote). Do not edit the census, the page or any live file. Do not commit.
