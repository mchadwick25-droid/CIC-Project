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

## State at the handover line (2026-11-29, late), for a fresh session

Branch `claude/cft-era1-rivers-palestinian` (pushed; audit folders committed, the site code below is uncommitted in the working tree until checks are rerun). Mark told this session to work with the Library session (`session_01JMNsSDAFUP2ggLTb8evd25`, branch `library/river-historians`), which drafts river cards on the whole-river template (`River_Card_Spec_v2.md`); this session checks them with Opus hands, has Sonnet hands apply the checks word for word, and rechecks the changes.

| Card | Written by | Check | State |
|---|---|---|---|
| Palestinian church (tradition) | this session | `Check_palestinian-church-pre-constantinian.md`, 19 changes applied (`Applied_palestinian.md`) | Done; not yet in the census. Entry fields (`dates`, `modernWorks`) in `Card_Edits_palestinian-church-pre-constantinian.md`. |
| River: Africa | Library | `../2026-11-29_river-cards/Check_river-africa.new.md` (33), `.r2.md` (3), all applied by the Library hand | PASS. Layout: `../2026-11-29_river-cards/library/river-africa.new.layout.json`. |
| River: Syriac East | this session | `Check_river-syriac-east.v2.md` (62), `.v2.r2.md` (4), applied | Done. `river-syriac-east.v2.layout.json`. |
| River: Non-Nicene | this session | `Check_river-non-nicene.v2.md` (35), `.v2.r2.md` (5), applied | Done. `river-non-nicene.v2.layout.json`. Six unvendored archive.org scans: a person confirms each edition before release. |
| River: Early Church (lane 0) | Library | `../2026-11-29_river-cards/Check_river-early-church.new.md` | Check running or done: read it, have the Library hand apply it, recheck. |
| River: Greek East, Latin West | Library | not yet | Library is drafting; check each the same way. |

Site code (uncommitted; built by a Sonnet hand, all checks pass except two phone tests that already fail on main): `riverCards` in the census (seed: Africa placeholder), validator `checkRiverCards`, atlas-sync carriage, `openPanelRiver` (and `openPanelEdge`, also deleted 2026-11-23) redefined, `?river=<lane>` deep link, era card river names open the card; screenshots in the scratchpad `river-*.png`. The validator test files take about 40 minutes in sequence.

Still to do: (1) a release hand: merge the finished river layouts into the census `riverCards` (replacing the Africa seed), the Palestinian fields into its entry, apply the Africa origin-line wording to `RIVER_ORIGINS` lane 4 (in the Africa notes), rebuild (`atlas-sync`, tree build), write `Flags_For_Mark.md` from every check's "Flags for Mark" section and the Open-Gaps entries (next free number), `Release.md`; (2) run the local checks (census validator with a large heap, validate_census tests, atlas-check, tree build, worker and tree-page tests, live-commentary, spelling, Open-Gaps numbering, standard lock); (3) Mark's page (Artifact) of the finished cards with each card's check verdict; (4) one draft pull request, push once, ready, do not merge until Mark says; (5) rulings Mark owes: the lane 0 river name ("Early Church" or "The First Churches"), the Palestinian shown dates, the flags.

## Next: river briefs (Mark, 2026-11-29)

Mark: "the rivers look great, but they really need a brief don't they"; then "can you use the standard kit and adapt for this". Done: `Brief-Kit/kinds/river.md` (the river kind kit) and its Decision-Log entry. Next, for a fresh session: run Brief Kit Part 3 for the Africa river brief (Sonnet writes, Opus checks, three reviews, grade, blind comparison), with the finished river card (`../2026-11-29_river-cards/library/river-africa.new.layout.json`, in the census as `riverCards`) as the source sheet and `kinds/river.md` as the kind kit; stop once at the finished draft with a page for Mark (length and heart); then the other five. The river card page needs the brief block (Listen, Read along, sources) when the first brief passes. No recording until Mark approves a sample and a cap.
