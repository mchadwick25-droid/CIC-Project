# River card: what a hand writes (2026-11-29)

For the six rivers that start in era 1, and for the era 1 part of each. Rule: `Build/Ministry/Operations/Audits/2026-11-26_era1-cards/Header.md` (read "Proposed layout", "Correction: the full section set", "The card standard", "Dates from the sources' own clues", "Modern works on the cards") and `Build/Ministry/Features/Church-Family-Tree/Stage-Two-Kit/Kit.md` sections 1 to 3. The model is the Africa river card, `Build/Ministry/Operations/Audits/2026-11-26_era1-cards/river-africa.layout.json` with its `Card_Edits_river-africa.md` and the checker's findings on it (`Card_Check_B.md`, "river-africa"; changes R1 to R4 in `Applied.md`).

## The rivers

| Lane | River as the page names it (the `FAM` list in `cft-website/index.html`, line about 150086) | Census `laneLabel` | Card id |
|---|---|---|---|
| 0 | The First Churches | Origin — before the lanes divide | `river-first-churches` |
| 1 | Syriac East | Syriac East & Asia | `river-syriac-east` |
| 3 | Greek East | Greek East & Orthodoxy | `river-greek-east` |
| 4 | Africa | Africa | `river-africa` (written and checked on 2026-11-26) |
| 5 | Latin West | Latin West & Catholicism | `river-latin-west` |
| 80 | Non-Nicene | Non-Nicene Traditions | `river-non-nicene` |

Use the page's name as the title. (Mark calls lane 0 "Early Church". No record on `main` renames it; the Decision-Log of 2026-11-18, ruling "B", renamed "Origin" to "The First Churches". The title stays "The First Churches" until Mark rules.)

## What is stored, and what the page derives

The card is stored in the census under a new top-level list `riverCards`, one object per river. It holds only text that needs a writer and a checker:

```
{
 "id": "river-<slug>",
 "lane": <number, the census laneOrder>,
 "era": 1,
 "title": "<the page's river name>",
 "dates": "<the span it runs in this era, by the date rule>",
 "datesNote": "<how the dates are reached, one or two sentences; optional>",
 "shortDescription": "<one or two sentences: which churches it carries in this era>",
 "timeline": [ { "when", "headline", "witness"?, "lines": [ { "when", "text", "reference", "note"? } ] } ],
 "legacy": [ "<plain sentence>", ... ],
 "uncertain": [ "<plain sentence>", ... ],
 "briefSources": [ { "title", "author"?, "file"? } ],
 "modernWorks": [ { "title", "author", "year"?, "publisher"?, "url"?, "note"? } ]
}
```

Keys are exactly these (the census validator's `checkCardLayout` rules apply: `timeline` periods hold `when`, `headline`, optional `witness`, `lines`; a line holds `when`, `text`, `reference`, optional `note`; every string non-empty). There is no `text`: a river has no brief.

The page builds these from the census, so a hand does not write them: the direct line (the river it leaves and the rivers that leave it, from the page's `RIVER_ORIGINS` record), "The traditions and people in it this era" (every census entry on the lane in era 1, in start-year order), "How it began" (the origin record: basis, confidence, reason, sources), and the links that cross into and out of the river (census edges). The writer still reads the origin record and the edges, because the short description, the timeline and `uncertain` must agree with them, and any fault found in them goes under **Flags for Mark** in `Card_Edits.md`, never into a live file.

## How a hand writes it

1. Start from the census (`cic-website/data/world-census.json`): the entries on the lane in era 1 (movements with `laneOrder` = the lane and `era` 1), their `dates`, `shortDescription`, `timeline`, `uncertain`, `livingEvidence`, and the edges that cross the river. Use the released cards on `main` (their timelines were each checked line by line against the held texts) and the held texts in `cic/texts/` at the lines they cite. Where a line of a member's timeline serves the river, copy its words and reference exactly and re-read the cited lines. Add a line from a held text only after opening it at its lines.
2. **The timeline** is a map of the river's progress and events in this era, in time order, in periods with a date and a one-line headline. It follows the river: where its churches arose, who led them, what they argued, what they suffered, what they wrote, and where one church met another. One plain fact per line, with its date by the date rule and its reference. It holds the traditions' turning points and the people who changed the river, not each tradition's whole story: a line per turning point, not a copy of each member's timeline. Say where a witness is an opponent. No narrative moves.
3. **Dates** follow the 2026-11-26 date rule (Header, "Dates from the sources' own clues"): a year the old sources fix, or Widely Accepted; or "about" a year the old sources let it be worked out, with the working in the line's note; otherwise "date unknown" or the source's own phrase. A year only a modern reckoning gives is not stated; the work that reckons it may go under `modernWorks`. The census `start` and `end` years only place a tradition on the map: do not use them as dates.
4. **`dates`** for the card is the span the river runs in this era, in the same terms. The era ends in 312 (the map's end of the era, a placing year).
5. **Unbuilt traditions.** Danubian Latin Christianity, modalist Monarchianism and the Bardaisanite current have no card yet (another session is writing them): use none of their unreleased content as a source. Name them only through their census entries if a line needs them, and say in `Card_Edits.md` that their cards were not yet in.
6. **Flags for Mark.** In `Card_Edits.md`, under a heading "Flags for Mark", list every place where a source, an existing card or a census text (a member's `why`, `legacy`, `livingEvidence`, a RIVER_ORIGINS reason) shows (a) an unnamed figure (a "bishop", "teacher", "a writer", "some") that a held source names, (b) an inference no held line supports, or (c) a modern view, date or identification stated as fact. Quote the words, say where they are, and give the held line that names or contradicts them. Do not fix these in live files and do not carry them into the card.
7. The card text is held to Brief Kit Part 1 and Part 3: short sentences, one idea each, a church word glossed where first met, no stock words, no "not X but Y", no dash for drama, American spelling, no "world" in visitor-facing text (say "Christian Tradition"), no audit file, review or ruling named, no process note. Each text stands alone read once.
8. Write `{FOLDER}/<card id>.layout.json` and `{FOLDER}/Card_Edits_<card id>.md` (every field and line with its evidence: claim, work, file, line, short verbatim quote). Do not edit the census, the page or any live file, and do not commit. Keep any scratch in the scratchpad directory.
