# Era 1 river cards and the Palestinian card (2026-11-29)

Second card session, started by the project manager on Mark's word ("lets start a sonnet thread to complete all the remaining cards", 2026-11-29). Branch `claude/cft-era1-rivers-palestinian`, from `origin/main` at 4b1002a4. Repo `mchadwick25-droid/cic-project`. Church in Conversation, its `live` branch and the batch 15 files and branch are not touched.

## Scope, confirmed against main

| Item | State on main | This session |
|---|---|---|
| Valentinian card | Already in the new layout, timeline included (6 periods, 33 lines), checked line by line by an Opus hand (`2026-11-26_era1-cards/Card_Check_E.md`), 8 changes applied (`Applied.md`), released 2026-11-26 (part 1). | Dropped: done. Its live-text faults (`why`, `voices`, `legacy`, `relationsSummary`, `floorNote`, `teaser`, `people` years) are Mark's calls, listed in Open-Gaps. |
| Palestinian church card | Old layout: no `shortDescription`, `timeline`, `briefSources`, `uncertain`. | Written, checked, applied here. |
| Rivers (lanes 0, 1, 3, 4, 5, 80 begin in era 1) | Africa written, checked and shown 2026-11-26, never released. The other five not written. | Africa recheck and origin-record fix; five written, checked, applied. |
| Site code for river cards | None on main: no field home, no validator keys, no atlas-sync carriage; `openPanelRiver` is called at three places in `cft-website/index.html` and defined nowhere (removed in commit 910934302, 2026-11-23, so a click on a river name throws). | Built here. |

## River name

"Early Church": no record on main renames lane 0 to it. The only rename on record is the Decision-Log of 2026-11-18 (ruling "B"), "Origin" to "The First Churches", which is the name the page's river list carries. The census `laneLabel` for lane 0 still reads "Origin — before the lanes divide". The card title is "The First Churches" until Mark rules.

## Files

`River_Card_Spec.md` (what a hand writes); per card `<id>.layout.json` and `Card_Edits_<id>.md`; per check `Check_<id>.md`; `Applied.md`; `Flags_For_Mark.md`; `Release.md`.

## River work on hold (2026-11-29, project manager relaying Mark)

Mark: "the era runs through eras but there is not era section of a river. the template should tell the story and timeline of the river, what traditions and people are most influencial and when." So a river card is not scoped to era 1: it tells the whole river's story and timeline across eras, with its most influential traditions and people and when. Held until Mark approves a revised river template.

Stopped and set aside, all on the era-bound design and superseded: the five river writers (only `river-syriac-east.layout.json` and `river-non-nicene.layout.json`, with `Card_Edits_river-syriac-east.md`, were written; both era-bound), the Syriac check, and the site-code hand. Its unfinished diff is kept as `Site_Code_Partial_EraBound.patch` (with `validate_census_river_cards.test.mjs.partial`); the live files were put back to main. `Check_river-africa.md` (the Africa recheck and its origin-record wording, 13 findings, 14 flags) was finished before the hold and stands for the Africa material.

Fields a whole-river card would need in the census (`riverCards`): id, lane, title, dates (the whole span), datesNote, shortDescription, timeline (periods across all eras), an influence list (each tradition or person, the years it mattered, one sourced line on why), legacy, uncertain, briefSources, modernWorks. The page derives the direct line, the origin record, every tradition and person on the lane by era, and the crossing links.
